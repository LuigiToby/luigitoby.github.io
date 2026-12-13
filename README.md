# luisarodrigueza.com

A static personal website for projects, reading, and CVs. It is hosted on GitHub Pages.

## Contents

- `index.html` and `style.css`: home page and shared styles
- `projects/`: project index and project pages
- `bookshelf/`: bookshelf and reading challenge
- `assets/`: images, biography, and certificates
- `cv/`: LaTeX CV source and generated PDFs

## Edit the project catalog

Edit `projects/catalog.json` and run `python projects/build.py` from the repository root. Commit the catalog and generated HTML together. `python projects/build.py --check` verifies that the HTML is up to date.

Entries appear in catalog order on `/projects/` and `/projects/es/`. Each entry uses `slug`, `title`, `summary`, and `year`. Use an object with `en` and `es` keys for translated text or URLs.

Set `website` for a project published from its own repository. The index and CVs link directly to those sites. Without `website`, both indexes link to the existing page at `/projects/<slug>/`. Old portfolio entry URLs redirect to the project. Keep published slugs stable so shared links keep working.

## Standalone project layout

The standalone sites use `/style.css` for the site header, type, and theme, and `/projects/project-page.css` for project headings, galleries, and resource links. The project repositories own their HTML, images, videos, and documents.

Use a `project-page` main with an `article-header project-heading` for the title and metadata. Use the six fields from CCCD2025 in an `article-meta` description list and follow it with a divider. Use `project-section` for content blocks and `project-gallery` with `project-media` figures for images and videos. For documents and notebooks, use `project-resources` with `project-resource` rows and `project-link` actions. The [Mechanical Graphs page](https://github.com/LuigiToby/grafos-mecanicos/blob/main/index.html) shows the layout with a gallery and a resource list.

## Update the reading challenge

The reading challenge is generated from an Obsidian vault. Run:

```bash
bash bookshelf/reading-challenge/update-reading-challenge.sh --vault PATH
```

The command writes yearly data files to `bookshelf/reading-challenge/data/`. Use `--start-year YEAR` to choose the first year. See `--help` for the available options.

## Build the CVs

Edit the LaTeX files in `cv/sections/{en,es,fr}/` for content, `cv/profiles/` for section selection, and `cv/config/` for shared formatting and contact details.

From the repository root, run the batch build with Python, `latexmk`, pdfLaTeX (MiKTeX or TeX Live), and Poppler's `pdfinfo` on `PATH`.

```bash
python cv/batch.py
```

The script builds every profile and language combination and updates `cv/output/` once all PDFs pass the one-page check. To preview the English corporate CV in a LaTeX editor, open `cv/main.tex` and compile with pdfLaTeX.

## Deployment

In GitHub, set **Settings → Pages → Build and deployment → Source** to **GitHub Actions** once.

The [Pages workflow](.github/workflows/pages.yml) builds and checks the CVs on every branch push. A successful build on `main` publishes the static site with the freshly generated PDFs at `cv/output/`. The custom domain is managed in the Pages settings.

## Copyright

All rights reserved. No license is granted to use, reproduce, modify, or distribute the contents of this repository. Contact the copyright holder to request permission and agree on terms, including any compensation.
