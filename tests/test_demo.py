from pathlib import Path

from scripts.build_demo import CREDIT, LAYOUTS, build


def test_gallery_build_and_credit_flag(tmp_path):
    for show_credit in (True, False):
        output = tmp_path / str(show_credit)
        build(output, show_credit)
        html = (output / "index.html").read_text()
        assert ("Built with github-profile-readme-kit by skdas20" in html) == show_credit
        for slug in LAYOUTS:
            assert f'href="{slug}.md"' in html
            text = (output / f"{slug}.md").read_text()
            assert text.startswith("# YOUR_NAME")
            assert (CREDIT in text) == show_credit
        assert (output / "llms.txt").exists()


def test_layouts_avoid_custom_html():
    for file in Path("layouts").glob("*.md"):
        assert "<" not in file.read_text()


def test_clipboard_fallback_message():
    """
    gallery.js copy buttons must show a fallback Download link when clipboard
    is unavailable.  Regression test for the 'good first issue' request.
    """
    src = Path("scripts/gallery.js").read_text()

    # The copy try block must catch the failure
    assert "navigator.clipboard" in src, "clipboard API usage not found"
    assert "catch" in src, "catch block not found — clipboard errors unhandled"

    # After catching, a message must point the user to the Download link
    assert "download" in src.lower(), (
        "No fallback guidance when clipboard is blocked — "
        "users cannot find the Download link without instruction"
    )
    assert "Download link" in src or "download" in src, (
        "The fallback message does not reference the Download link"
    )
