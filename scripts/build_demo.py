"""Render the included Markdown layouts and build the preview gallery."""

import argparse
from html import escape
from pathlib import Path
from shutil import copyfile

from markdown import markdown

ROOT = Path(__file__).resolve().parents[1]
CREDIT = "Built with [github-profile-readme-kit by skdas20](https://github.com/skdas20/github-profile-readme-kit)."
LAYOUTS = {
    "minimal": ("Minimal", "A short introduction and two links to work you can explain."),
    "open-source": ("Open source", "A table of upstream contributions and a place for your own projects."),
    "project-led": ("Project led", "One project up front, with space for the decisions behind it."),
    "research": ("Research", "Questions, notebooks and steps to reproduce your work."),
}


def source(text: str, show_credit: bool) -> str:
    return text if show_credit else text.replace(f"\n{CREDIT}\n", "\n")


def build(output: Path, show_credit: bool = True) -> None:
    output.mkdir(parents=True, exist_ok=True)
    copyfile(ROOT / "llms.txt", output / "llms.txt")
    copyfile(ROOT / "scripts/gallery.js", output / "gallery.js")
    cards = []
    for slug, (name, description) in LAYOUTS.items():
        content = source((ROOT / f"layouts/{slug}.md").read_text(encoding="utf-8"), show_credit)
        (output / f"{slug}.md").write_text(content, encoding="utf-8")
        rendered = markdown(content, extensions=["tables"])
        cards.append(f"""<article><h2>{name}</h2><p>{description}</p>
<div class="actions"><button type="button" data-copy="{slug}">Copy Markdown</button>
<a href="{slug}.md" download>Download</a></div><details><summary>Preview layout</summary>
<div class="preview">{rendered}</div></details></article>""")
    credit = ""
    if show_credit:
        credit = ('<footer><a href="https://github.com/skdas20/github-profile-readme-kit">'
                  'Built with github-profile-readme-kit by skdas20</a></footer>')
    title = escape("GitHub Profile README Kit")
    (output / "index.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Four ready-to-copy GitHub profile README templates.">
<title>{title}</title><script src="./gallery.js" defer></script>
<style>
* {{ box-sizing:border-box }} body {{ margin:0; color:#211b2e; background:#f5f0fa; font:1rem/1.55 system-ui,sans-serif }}
main {{ max-width:64rem; margin:auto; padding:clamp(2rem,7vw,5rem) 1.2rem }}
header h1 {{ font:normal clamp(2.8rem,8vw,5.9rem)/1 Georgia,serif; margin:.35rem 0 1rem; letter-spacing:-.045em }}
header p {{ max-width:40rem }} header {{ padding-bottom:1.55rem }}
.eyebrow {{ color:#64399b; font-weight:700; font-size:.85rem; letter-spacing:.09em; text-transform:uppercase }}
.grid {{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:1rem }}
article {{ border:1px solid #d5c6e5; border-radius:.6rem; padding:1.1rem; background:#fff; overflow-wrap:anywhere }}
article > h2 {{ font:normal 1.85rem/1.15 Georgia,serif; margin:0 }}
a {{ color:#58358b }} button {{ background:#482870; color:white; border:0; border-radius:.35rem; padding:.5rem .7rem; font:inherit; cursor:pointer }}
.actions {{ display:flex; align-items:center; flex-wrap:wrap; gap:.75rem; margin:1rem 0 }}
summary {{ cursor:pointer }} .preview {{ border-top:1px solid #d5c6e5; margin-top:.65rem; overflow:auto }}
table {{ border-collapse:collapse }} td,th {{ border:1px solid #d5c6e5; padding:.35rem }}
footer {{ margin-top:2rem }} #status {{ min-height:1.6rem }}
:focus-visible {{ outline:2px solid #64399b; outline-offset:3px }}
@media(max-width:40rem) {{ .grid {{ grid-template-columns:1fr }} }}
</style></head><body><main><header>
<p class="eyebrow">Copyable Markdown</p><h1>{title}</h1>
<p>Choose a layout, copy the file, and replace the placeholders with work you want people to see.</p>
<a href="https://github.com/skdas20/github-profile-readme-kit">View quick start on GitHub</a>
</header><section class="grid" aria-label="README layouts">{''.join(cards)}</section>
<p id="status" role="status"></p>{credit}</main></body></html>""", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-credit", action="store_true")
    args = parser.parse_args()
    build(ROOT / "out", show_credit=not args.no_credit)
