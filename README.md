# luisarodrigueza.com

Personal website and CV system of Luis Alejandro Rodríguez Arenas.

The website is built around a simple philosophy:

> Document what I build and what I explore.

## Structure

```text
/
├── index.html
├── style.css
├── assets/
├── bookshelf/
└── cv/
```

### Website

The website contains:

* Bio
* CV downloads
* Technical projects
* Personal explorations
* External links

The site is fully static and hosted on GitHub Pages.

### Reading Challenge

Reading Challenge pages are generated from the Obsidian vault by running
`bash bookshelf/reading-challenge/update-reading-challenge.sh`. The script
reads book notes from `zettelkasten` and daily reading habits from
`msp/daily`, then writes one JSON data file per year. Pass `--vault PATH` to
override the default vault path or `--start-year YEAR` to change the first
year. The Bookshelf lists each year as its own entry.

### CV System

The CV is built in LaTeX and supports:

* Multiple profiles
* Multiple languages
* Automatic PDF generation

Current languages:

* English
* Spanish
* French

Current profiles:

* Academic
* Corporate

Generated PDFs are stored in:

```text
cv/output/
```

## Build

Generate all CVs:

```bash
python batch.py
```

Output:

```text
academic_en.pdf
academic_es.pdf
academic_fr.pdf

corporate_en.pdf
corporate_es.pdf
corporate_fr.pdf
```

## Design Principles

* KISS (Keep It Simple, Stupid)
* Static first
* No frameworks
* Long-term maintainability
* Single-source multilingual content
* Professional and personal content clearly separated

## TODO
### Website
* [x] Finish Projects section
* [x] Finish Booshelf section
* [x] My grilfriend says playground is not the right name for that section... maybe re-think that. Changed to Bookshelf
* [x] Add new domain (Well actually buy it lol)
* [x] Add individual project pages
* [x] Add individual bookshelf pages
* [x] Improve CV card interactions
* [x] Refine typography
* [x] Improve mobile layout
* [-] Add project thumbnails > Discarted because it's not KISS
### CV
* [ ] Complete corporate profile, rn is a copy of academy
* [ ] Add languajes hiperlinks for certifications > Waiting for IELTS
* [ ] Add L1 certification an in-general document certifications to the CV via links to website > Waiting for L1
* [ ] Add project hyperlinks > Waiting to finish project pages
* [ ] Add publication support > No publications still
* [x] Review French translations
* [x] Review Spanish translations
### Content
* [x] CCCD2025 page
	* [x] Change the references, the ones are from a boilerplate
	* [x] Update images
	* [x] Add support for video
	* [x] Add the videos!
* [x] Reading challenge 2026 page
* [ ] Reading challenge 2025 page
* [ ] Reading challenge 2024 page
* [ ] Reading challenge 2023 page
* [ ] Reading challenge 2022 page
* [ ] Add UNAL projects
* [ ] [[IMEC2700]] project
* [ ] [[IMEC3709]] project
* [ ] [[ActInSpace2026 Bordeaux]] and [[ActInSpace2026 Bogotá]]
* [ ] [[MundialCansat2026]]
* [ ] [[Rocketry L1 Certification]]
* [ ] [[ActInSpace2026 Bordeaux]] and [[ActInSpace2026 Bogotá]] page
* [ ] CCCD2026 
* [ ] [[PATACONERA]] 

## License

MIT License.
