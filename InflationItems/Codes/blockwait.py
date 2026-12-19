"""Gradual waiting when a site blocks us: shared by the scrapers under InflationItems/Codes/.

A block is HTTP 403 / 429 / 503 or a bot-check page ("Checking your browser", "Just a moment...").
The scraper then waits instead of giving up or retrying fast: 30 s, 1 min, 2 min, 5 min, 10 min,
15 min, 15 min ... (a site's Retry-After is honoured when it asks for longer). The step goes down one
level after DECAY_OK successful responses in a row, and pause() stretches the normal delay between
requests by (1 + level) while a block is recent, so the scraper slows down instead of hitting the
limit again. This never works around a block (no proxies, no IP or fingerprint rotation, no
challenge solving): it only waits and slows down.

Each process has a total waiting budget (BLOCK_WAIT_BUDGET_MIN, default 45 min). Once it is used up,
wait() returns False and the scraper fails the request as it did before, so a site that stays blocked
cannot hold a server queue forever. Environment overrides (e.g. in the server's .env):
  BLOCK_WAIT_STEPS="30,60,120,300,600,900"   seconds per level
  BLOCK_WAIT_BUDGET_MIN=45                   total minutes of block waiting per process
  BLOCK_WAIT_DECAY_OK=20                     successes in a row that lower the level by one

Use in a retry loop (a block does not use up one of the normal error retries):

    sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "Codes")))
    import blockwait

    r = session.get(url)
    if blockwait.blocked(r):
        if blockwait.wait(f"{url}: HTTP {r.status_code}", r.headers.get("Retry-After")):
            continue          # same request again
        return None           # budget used up: fail as before
    blockwait.ok()
    ...
    blockwait.pause(0.8, 1.6)  # instead of time.sleep(random.uniform(0.8, 1.6))
"""
import logging
import os
import random
import time

log = logging.getLogger("blockwait")

BLOCK_STATUSES = {403, 429, 503}
# Bot-check pages that some sites serve with HTTP 200. Kept specific: Cloudflare injects
# /cdn-cgi/challenge-platform scripts into normal pages too, so that string is not a block.
CHALLENGE_MARKERS = (
    "<title>just a moment",
    "checking your browser",
    "cf_chl_opt",
    "<title>attention required",
    "px-captcha",
    "_incapsula_resource",
    "geo.captcha-delivery.com",
)


def _env_steps():
    raw = os.environ.get("BLOCK_WAIT_STEPS", "30,60,120,300,600,900")
    try:
        steps = [max(1.0, float(x)) for x in raw.split(",") if x.strip()]
    except ValueError:
        steps = []
    return steps or [30.0, 60.0, 120.0, 300.0, 600.0, 900.0]


STEPS = _env_steps()
BUDGET = float(os.environ.get("BLOCK_WAIT_BUDGET_MIN", "45")) * 60
DECAY_OK = int(os.environ.get("BLOCK_WAIT_DECAY_OK", "20"))

_level = 0
_oks = 0
_waited = 0.0
_blocks = 0


def is_block(status, text=""):
    """True for a block status, or a bot-check page in the first 5 kB of the body."""
    if status in BLOCK_STATUSES:
        return True
    if text:
        head = text[:5000].lower()
        return any(m in head for m in CHALLENGE_MARKERS)
    return False


def blocked(response):
    """is_block() for a requests / curl_cffi / urllib-like response object."""
    status = getattr(response, "status_code", None) or getattr(response, "status", None)
    try:
        text = response.text if status == 200 else ""
    except Exception:
        text = ""
    return is_block(status, text if isinstance(text, str) else "")


def _retry_after(value):
    try:
        return max(0.0, float(value))
    except (TypeError, ValueError):
        return 0.0


def wait(reason="", retry_after=None):
    """Sleep for the current step and raise the level. False when the budget is used up (do not retry)."""
    global _level, _oks, _waited, _blocks
    _blocks += 1
    left = BUDGET - _waited
    if left <= 0:
        log.error("blocked (%s): block-wait budget of %.0f min used up, giving up", reason, BUDGET / 60)
        return False
    step = STEPS[min(_level, len(STEPS) - 1)]
    step = max(step, min(_retry_after(retry_after), STEPS[-1] * 2))
    secs = min(step * random.uniform(0.9, 1.1), left)
    log.warning("blocked (%s): waiting %.0f s (level %d, %.0f of %.0f min used)",
                reason, secs, _level + 1, _waited / 60, BUDGET / 60)
    time.sleep(secs)
    _waited += secs
    _level += 1
    _oks = 0
    return True


def ok():
    """Call after a successful response: enough of them in a row lower the level again."""
    global _level, _oks
    if _level == 0:
        return
    _oks += 1
    if _oks >= DECAY_OK:
        _level -= 1
        _oks = 0
        log.info("no block for %d requests: block level down to %d", DECAY_OK, _level)


def pause(lo, hi=None):
    """time.sleep(random.uniform(lo, hi)), stretched by (1 + level) while a block is recent."""
    base = lo if hi is None else random.uniform(lo, hi)
    time.sleep(base * (1 + _level))


def level():
    return _level


def summary():
    """One line for the end-of-run log, e.g. 'blocks: 3, waited 4 min'."""
    return f"blocks: {_blocks}, waited {_waited / 60:.0f} min"
