# GitHub Profile README Kit

![Gallery preview of four copyable profile README layouts](docs/preview.png)

Four ready-to-copy Markdown layouts for a GitHub profile that shows the work you want visitors to see.

[Live layout gallery](https://skdas20.github.io/github-profile-readme-kit/) · [Customization guide](docs/customization.md)

## How do I add a README to my GitHub profile?

Create a public repository with the same name as your GitHub username. Pick a layout from the gallery or copy a file from `layouts/`. Save it as `README.md` at the repository root, replace the uppercase placeholders and commit. GitHub displays it on your profile.

## Features

- [Minimal](layouts/minimal.md) for a short bio and selected work.
- [Open source](layouts/open-source.md) for upstream PRs and maintained projects.
- [Project led](layouts/project-led.md) for highlighting one project.
- [Research](layouts/research.md) for notebooks, assumptions and reproducibility.
- Copy buttons and direct downloads in the gallery. The Markdown needs no dependencies or external widgets.

## How do I customize a layout?

Replace the uppercase values with real links and descriptions, delete sections that do not apply and check GitHub's preview. See [the guide](docs/customization.md) for common choices.

## FAQ

**Why is my README missing?** Check that the repository name matches your username, it is public, and `README.md` is in the root of the default branch.

**How do I generate the gallery locally?** Install `pip install -r requirements.txt`, run `python scripts/build_demo.py`, then serve `out/` with a local static server.

**How do I remove the credit?** Generate clean copies with `python scripts/build_demo.py --no-credit` or delete the credit line from the README you copy. Please keep it if you can.

## Built with this template

- [Layout gallery](https://skdas20.github.io/github-profile-readme-kit/) renders the four included layouts.

Using one of the layouts? A PR adding your GitHub profile and its layout name is welcome.

[MIT](LICENSE)
