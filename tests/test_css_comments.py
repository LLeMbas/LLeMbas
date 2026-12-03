"""CSS comments are set aside by searching, not by a lazy pattern
(`services/html_pages._without_comments`)."""

from __future__ import annotations

import random
import re
import time

from lembas.services import html_pages

LAZY = re.compile(r"/\*.*?\*/", re.S)


def test_it_does_exactly_what_the_pattern_did():
    pieces = ["/*", "*/", "a", "*", "/", " ", "url(", "@x", "\n"]
    rng = random.Random(7)
    for _ in range(3000):
        css = "".join(rng.choice(pieces) for _ in range(rng.randint(0, 14)))
        for replacement in (" ", ""):
            assert html_pages._without_comments(css, replacement) == LAZY.sub(
                replacement, css
            ), css


def test_many_unclosed_comments_take_no_time():
    css = "/*" * 50_000
    started = time.monotonic()
    assert html_pages.css_faults(css + "a{}") is not None
    assert time.monotonic() - started < 1.0
