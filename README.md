# luisarodrigueza.com

A static personal website for projects, reading, and CVs. It is hosted on GitHub Pages.

## Contents

- `index.html` and `style.css`: home page and shared styles
- `projects/`: project index and project pages
- `bookshelf/`: bookshelf and reading challenge
- `assets/`: images, biography, and certificates
- `cv/`: LaTeX CV source and generated PDFs

## Edit the project catalog

Edit `projects/catalog.json` and run `python projects/build.py` from the repository root. The command updates the projects index, the generated project pages, and the project links on the home page. Commit the catalog and the generated HTML together. `python projects/build.py --check` verifies that the HTML is up to date.

The order in the catalog determines the order on the website. For a new project page, copy an entry that has `sections` and `resources`. Set `home` to `true` to add a link on the home page. An entry with only a `slug`, `title`, `summary`, and `year` links to an existing project page.

Keep a published `slug` stable so links from the CV continue to work. `\cvprojectlink{slug}{Title}` in a CV section links to that portfolio page. A project can change where its technical materials live by updating its `resources` URLs.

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
