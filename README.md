# luisarodrigueza.com

Personal website for projects, reading, and CVs. GitHub Actions publishes `main` to GitHub Pages.

## Updates

- **Projects** — Edit `projects/catalog.json`, run `python projects/build.py`, and commit the catalog with the generated pages. Keep published slugs stable. Standalone project sites share `style.css` and `projects/project-page.css`.
- **Reading challenge** — Run `bash bookshelf/reading-challenge/update-reading-challenge.sh --vault PATH` to refresh the data from Obsidian.
- **CVs** — Edit `cv/sections/` and run `python cv/batch.py` (requires Python, `latexmk`, pdfLaTeX, and Poppler's `pdfinfo`).

Previous versions and exports live in `legacy/`, outside the published site.

## Copyright

All rights reserved. No license is granted to use, reproduce, modify, or distribute the contents of this repository. Contact the copyright holder to request permission and agree on terms, including any compensation.
