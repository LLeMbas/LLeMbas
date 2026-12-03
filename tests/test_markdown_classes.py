"""A class in model output is one the renderer wrote (`services/markdown.py`)."""

from __future__ import annotations

from lembas.services.markdown import render_markdown


def test_a_class_a_model_writes_is_dropped():
    html = render_markdown('<div class="modal btn btn--primary">Sign in again</div>\n\n'
                           '<span class="sidebar">x</span>')
    assert "modal" not in html and "btn" not in html and "sidebar" not in html
    assert "Sign in again" in html


def test_the_renderers_own_classes_stay():
    html = render_markdown("```python\nprint('hi')\n```")
    assert 'class="code-block"' in html and 'class="code-block__pre"' in html
    assert "pg-" in html


def test_a_mixed_class_keeps_only_the_renderers_part():
    html = render_markdown('<span class="pg-k overlay">x</span>')
    assert 'class="pg-k"' in html and "overlay" not in html
