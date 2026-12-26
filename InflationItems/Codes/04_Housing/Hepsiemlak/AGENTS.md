# AGENTS.md — Hepsiemlak scraper

Context for coding agents (Antigravity, Codex, Cursor, Claude Code, …) working on the rental scraper that four
people run daily from their own machines; wider context in the root `AGENTS.md`,
`InflationItems/Codes/AGENTS.md` and `docs/TECH-STACK-SEARCH.md` §3.4.

## Layout

- `hepsiemlak_<name>.py` — one per person (zelal, dani, neslihan, ekin), calls `launcher.start("<name>")`, run from an IDE
- `launcher.py` — starts `scraper.py --shard <name>` hidden, installs `cloakbrowser` if missing, pid guard, auto `--resume`, skips a finished day
- `scraper.py` — the crawler: CloakBrowser (patched Chromium) via `launch_async`, one session by default
- `daily_files.py` — where a day's rows live on disk (see Data layout)
- `shards.json` — province → person map, balanced by listing count, shared by all four; `checkpoints/` is
  gitignored (logs, pid files, progress JSON, `blocked-<status>.html`)

## Data layout (since 2026-11-30)

One folder per province under `InflationItems/Datas/04_Housing/Hepsiemlak/`, named as the site writes the
province (`İstanbul/`, `Ankara/`, `İzmir/`, `Ağrı/`, …), each holding one file a day with **no person in the
name**: `<Province>/YYYY-MM-DD.csv`. The shards split the provinces, so only one person writes a given
folder. A row goes to the folder of the province on its own card, so a district route (`sile-kiralik`, part
of a split province) still writes to `İstanbul/`. Folders appear with the first row of that province.

`daily_files.py` (stdlib only, imported by both `scraper.py` and `launcher.py`) holds the layout:
`folder_name`, `shard_day_files` (a shard's files of a day = the day's file in the folders of its own
provinces, matched by `province_slug` against `shards.json`; `--resume` and the launcher's "already complete"
check use only these, since everyone's files share the name) and `migrate_legacy`, which moves today's
files of older versions (`<Province>/YYYY-MM-DD_<shard>.csv` from 2026-11-28, flat
`Hepsiemlak/YYYY-MM-DD_<shard>.csv` before that) into the current names before a crawl starts. All
earlier days were moved on 2026-11-30. The checkpoint keeps the shard: `checkpoints/YYYY-MM-DD_<shard>.json`.

## Inside `scraper.py`

- `/<province>-kiralik?page=N` — 24 `li.listingCard` per server-rendered page, hard-capped at `MAX_PAGES` (50;
  `page > 50` returns HTTP 403). Any route (except `kiralik`) above `SPLIT_PAGES` (50) pages is split
  recursively into its child routes from `.he-footer-links__group` (`SCOPE_JS`: `İlçeleri` → `Semtleri` →
  `Mahalleleri`, skipping `Komşu ...` sibling groups); an unsplittable leaf route is capped at 50 pages.
  Resuming a pre-fix checkpoint stuck at `page=50` re-fetches page 1 to split and de-duplicates by `ilanId`.
- `EXTRACT_JS` reads each card (id, link, price, date, location, specs) and `parse_card` writes the row; these
  two break when the markup moves.
- `Session.fetch` waits 45 s on a Cloudflare "Just a moment..." page (served as HTTP 429), which a real browser
  usually solves in place; a persistent 429 backs off 35 s → 30 min (`BACKOFF`, ~2.6 h overall) before retiring.
- `Crawler` queues routes, de-duplicates by `ilanId`, writes the CSV and checkpoints `done`, `progress`,
  `pages`, `queue`; a resumed route stops at its saved page count, since past the last page the site repeats
  listings instead of returning an empty one.

## Site facts (2026-10-23/24, verify before relying on them)

- Cloudflare limits **requests per IP**, not fingerprint: Camoufox, invisible_playwright and CloakBrowser all
  took 429 past the limit, curl_cffi and the JSON API (`/api/realty-list/...`) after ~10 requests; one session
  at a 2–4 s pause ran ~100 pages before a long block, five sessions on one IP went within ~1.5 min.
- **50-page cap (observed 2026-12-26):** `page > 50` returns HTTP 403 (`"Siteye erişiminiz engellenmiştir"`,
  not a Cloudflare challenge) on every listing route (e.g. `yenimahalle-kiralik` at 58 pages,
  `tepebasi-kiralik` at 57 pages, `istanbul-kiralik`). Routes > 50 pages are therefore split recursively into
  districts, semts, and neighborhoods.

## How work lands here

`git pull --rebase`, then one commit to `master` (no branches, no pull requests) naming what broke, what
changed and the live test result; `README.md` and `docs/TECH-STACK-SEARCH.md` §3.4 change with it. `COLUMNS`,
the output shape (`04_Housing/Hepsiemlak/<İl>/YYYY-MM-DD.csv`, no person in the name) and `shards.json` (the owner rebalances
it for all four) keep their shape; `checkpoints/`, logs, cookies, profiles and test CSVs stay out of git. A 429 in the
log is the per-IP limit above and clears by waiting, so it is answered by another run, not a code change.

## Diagnosing

Newest `checkpoints/hepsiemlak_<name>_*.log`, then the day's JSON, then `checkpoints/blocked-*.html`.

| Symptom | Likely cause | Where to look |
|---|---|---|
| `Timeout ... li.listingCard` on HTTP 200 | Card markup/classes changed | Listing page, `fetch`, `EXTRACT_JS` |
| Empty price/rooms/area or `could not parse` | Card fields changed | `EXTRACT_JS`, `parse_card` |
| Route > 50 pages without `split into N sub-routes` | Footer link groups changed | `SCOPE_JS` (`.he-footer-links__group`, `İlçeleri`/`Semtleri`/`Mahalleleri`) |
| `HTTP 403` on `page=51` | Old version before 50-page cap split | `git pull` (`MAX_PAGES = SPLIT_PAGES = 50`) |
| `HTTP 429` / `retired` / `challenge ... failed` | Per-IP rate limit | Site facts above |

## Verifying a change

Bounded live run only (no unit tests, mocks or saved fixtures here): `python hepsiemlak_<name>.py --max-listings
100 --output test_<name>.csv`, then the log (`wrote 100 rows`, no traceback) and the rows under
`Datas/04_Housing/Hepsiemlak/<İl>/test_<name>.csv`; delete those test files and the empty province folders after
(e.g. `rm -f Datas/04_Housing/Hepsiemlak/*/test_<name>.csv`, `checkpoints/test_<name>.json`).
