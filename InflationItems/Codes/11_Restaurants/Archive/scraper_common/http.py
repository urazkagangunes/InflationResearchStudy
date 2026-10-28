"""Polite, sequential access to public web pages and APIs.

The collector uses one transparent User-Agent, waits between requests and
never rotates identities, solves CAPTCHAs or works around access controls.
HTTP 403/429 or a visible access check raises ``SourceBlockedError`` so the
caller stops that source for the rest of the run.
"""
from __future__ import annotations

import re
import time
from typing import Callable
from urllib.parse import urlsplit

import requests

USER_AGENT = "Mozilla/5.0 (compatible; FiyatToplayici/1.0; public price research)"

_CHALLENGE_TITLE = re.compile(
    r"<title[^>]*>\s*(?:just a moment|attention required|access denied|access to this page has been denied|"
    r"security verification|robot check|verify you are human)",
    re.I,
)


class SourceBlockedError(RuntimeError):
    """The source refused access (HTTP 403/429 or an access check); stop it."""


class AccessChallengeError(SourceBlockedError):
    """The source returned an access/challenge page instead of public data."""


class FetchError(RuntimeError):
    """A request failed for a reason other than an access refusal."""

    def __init__(self, message: str, *, status_code: int | None = None, network: bool = False):
        super().__init__(message)
        self.status_code = status_code
        # True for timeouts, connection failures and 5xx responses that also
        # failed their single retry: repeated ones suggest the network is down.
        self.network = network


def _looks_like_challenge(body: str) -> bool:
    # Cloudflare also adds "/cdn-cgi/challenge-platform/scripts/jsd/main.js" to
    # ordinary pages; only its challenge pages load ".../challenge-platform/h/".
    lower = body.lower()
    return (bool(_CHALLENGE_TITLE.search(lower)) or "cf-chl-" in lower or "_cf_chl_opt" in lower
            or "/cdn-cgi/challenge-platform/h/" in lower)


class PoliteClient:
    """Fetch text with a minimum delay between requests and one bounded retry.

    Timeouts, connection errors and 5xx responses are retried once after
    ``retry_wait`` seconds. Other HTTP errors (404, 410, ...) are returned to
    the caller as ``FetchError`` without retrying.
    """

    def __init__(self, delay: float = 5.0, timeout: float = 30.0, retry_wait: float = 30.0, *,
                 session: requests.Session | None = None,
                 sleep: Callable[[float], None] = time.sleep,
                 monotonic: Callable[[], float] = time.monotonic):
        if delay < 0 or timeout <= 0 or retry_wait < 0:
            raise ValueError("delay/retry_wait must be >= 0 and timeout > 0")
        self.delay = delay
        self.timeout = timeout
        self.retry_wait = retry_wait
        self._sleep = sleep
        self._monotonic = monotonic
        self._last_request: float | None = None
        self.request_count = 0
        if session is None:
            session = requests.Session()
            session.headers.update({
                "User-Agent": USER_AGENT,
                "Accept": "text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.5",
                "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.5",
            })
        self._session = session

    def _wait_turn(self) -> None:
        if self._last_request is None:
            return
        remaining = self.delay - (self._monotonic() - self._last_request)
        if remaining > 0:
            self._sleep(remaining)

    def _request(self, url: str, payload=None, headers: dict[str, str] | None = None) -> str:
        self._wait_turn()
        try:
            if payload is None:
                call = self._session.get(url, timeout=self.timeout, headers=headers)
            else:
                call = self._session.post(url, json=payload, timeout=self.timeout, headers=headers)
            with call as response:
                status = response.status_code
                if status in (403, 429):
                    raise SourceBlockedError(f"HTTP {status} from {urlsplit(url).hostname}; source stopped: {url}")
                response.raise_for_status()
                content_type = response.headers.get("Content-Type", "")
                if "charset=" not in content_type.lower().replace(" ", ""):
                    # Requests' ISO-8859-1 fallback corrupts Turkish UTF-8 pages.
                    response.encoding = response.apparent_encoding or "utf-8"
                body = response.text
        finally:
            # Spacing is measured from the end of the previous request.
            self._last_request = self._monotonic()
            self.request_count += 1
        if _looks_like_challenge(body):
            raise AccessChallengeError(f"Access check page from {urlsplit(url).hostname}; not bypassed: {url}")
        return body

    def get(self, url: str) -> str:
        return self._fetch(url)

    def post_json(self, url: str, payload, headers: dict[str, str] | None = None) -> str:
        """POST ``payload`` as JSON, as a site's own search page does; same
        spacing, stop and retry rules as ``get``. Returns the response text."""
        return self._fetch(url, payload, headers)

    def _fetch(self, url: str, payload=None, headers: dict[str, str] | None = None) -> str:
        if urlsplit(url).scheme not in {"http", "https"}:
            raise ValueError(f"Only http(s) URLs are supported: {url}")
        for attempt in range(2):
            try:
                return self._request(url, payload, headers)
            except SourceBlockedError:
                raise
            except requests.HTTPError as error:
                status = error.response.status_code if error.response is not None else None
                if status is None or status < 500:
                    raise FetchError(f"HTTP {status}: {url}", status_code=status) from error
                failure, failure_status = f"HTTP {status}", status
            except (requests.Timeout, requests.ConnectionError) as error:
                failure, failure_status = type(error).__name__, None
            if attempt == 1:
                raise FetchError(f"{failure} (after one retry): {url}", status_code=failure_status, network=True)
            self._sleep(self.retry_wait)
        raise AssertionError("unreachable")
