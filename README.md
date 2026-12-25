# luisarodrigueza.com

Personal website for projects, reading, and CVs. GitHub Actions publishes `main` to GitHub Pages.

## Updates

- **Projects** — Edit `projects/catalog.json`, run `python projects/build.py`, and commit the catalog with the generated pages. Keep published slugs stable. Standalone project sites share `style.css` and `projects/project-page.css`.
- **Reading challenge** — Run `bash bookshelf/reading-challenge/update-reading-challenge.sh --vault PATH` to refresh the data from Obsidian, then commit the JSON. Deployment builds the yearly links, pages, and share images automatically.
- **CVs** — Edit `cv/sections/` and run `python cv/batch.py` (requires Python, `latexmk`, pdfLaTeX, and Poppler's `pdfinfo`).

Previous versions and exports live in `legacy/`, outside the published site.

The portfolio links to each project's published URL. Most projects publish from their own repos. The CanSat 2026 site files are in `projects/cansat2026/`. The Pages workflow publishes them at `/cansat2026/` to preserve existing links. L1 is listed under Bookshelf. Deployment generates the old project redirects from the catalog and the L1 redirects from `redirects.json`.

## Copyright

All rights reserved. No license is granted to use, reproduce, modify, or distribute the contents of this repository. Contact the copyright holder to request permission and agree on terms, including any compensation.
