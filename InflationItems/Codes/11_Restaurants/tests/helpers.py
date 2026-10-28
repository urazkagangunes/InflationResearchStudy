"""Shared test helpers: a fake client, contexts and provider modules."""
from datetime import date
import json
from pathlib import Path

from scraper_common.paths import CODES_ROOT
from scraper_common.providers import Context, discover

RUN_DATE = date(2026, 10, 16)
FIXTURES = Path(__file__).parent / "fixtures"


class FakeClient:
    """Answers GETs from a dict of pages and POSTs from a list of JSON answers."""

    def __init__(self, pages=None, answers=None):
        self.pages, self.answers = pages or {}, list(answers or [])
        self.posts, self.gets = [], []

    def get(self, url):
        self.gets.append(url)
        page = self.pages[url]
        if isinstance(page, Exception):
            raise page
        return page

    def post_json(self, url, payload, headers=None):
        self.posts.append((url, payload))
        answer = self.answers.pop(0)
        if isinstance(answer, Exception):
            raise answer
        return json.dumps(answer)


def context(client, run_date=RUN_DATE, quick=False):
    return Context(client, run_date, log=lambda message: None, quick=quick, provider="test")


def provider_module(name):
    """The scraper.py module of the provider folder called ``name``."""
    return next(p for p in discover(CODES_ROOT) if p.name == name).load()
