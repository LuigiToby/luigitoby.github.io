# luisarodrigueza.com

A static personal website for projects, reading, and CVs. It is hosted on GitHub Pages.

## Contents

- `index.html` and `style.css`: home page and shared styles
- `projects/`: project index and project pages
- `bookshelf/`: bookshelf and reading challenge
- `assets/`: images, biography, and certificates
- `cv/`: LaTeX CV source and generated PDFs

## Update the reading challenge

The reading challenge is generated from an Obsidian vault. Run:

```bash
bash bookshelf/reading-challenge/update-reading-challenge.sh --vault PATH
```

The command writes yearly data files to `bookshelf/reading-challenge/data/`. Use `--start-year YEAR` to choose the first year. See `--help` for the available options.

## Build the CVs

From the `cv/` directory, run:

```bash
python batch.py
```

The script builds every profile and language found in `cv/profiles/` and `cv/locales/`, then saves the PDFs in `cv/output/`. It requires Python and `latexmk` with a LaTeX distribution.

## Deployment

GitHub Pages serves the static files from the repository. No framework or site build step is required.

## Copyright

All rights reserved. No license is granted to use, reproduce, modify, or distribute the contents of this repository. Contact the copyright holder to request permission and agree on terms, including any compensation.
