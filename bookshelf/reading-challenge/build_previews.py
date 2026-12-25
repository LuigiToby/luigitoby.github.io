"""Build yearly reading pages and social images from the published JSON."""

import argparse
import json
import re
from datetime import date, timedelta
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


SOURCE = Path(__file__).resolve().parent
ROUTE = "/bookshelf/reading-challenge/"
SITE = "https://luisarodrigueza.com"


def draw_preview(year, data, destination):
    image = Image.new("RGB", (1200, 630), "#101724")
    draw = ImageDraw.Draw(image)
    font = "DejaVuSansMono-Bold.ttf"
    draw.text((88, 74), "BOOKSHELF", font=ImageFont.truetype(font, 25), fill="#bba0fb")
    draw.text((84, 133), "Reading Challenge", font=ImageFont.truetype(font, 64), fill="#f7f5ff")
    draw.text((83, 213), str(year), font=ImageFont.truetype(font, 92), fill="#bba0fb")

    start = date(year, 1, 1)
    end = date(year + 1, 1, 1)
    reading_days = set(data["readDays"])
    for offset in range((end - start).days):
        week, weekday = divmod(offset + start.weekday(), 7)
        day = start + timedelta(days=offset)
        x, y = 88 + week * 19, 366 + weekday * 19
        color = "#ad8afa" if day.isoformat() in reading_days else "#303b51"
        draw.rounded_rectangle((x, y, x + 14, y + 14), radius=3, fill=color)

    draw.text((88, 542), "Luis Alejandro Rodríguez Arenas", font=ImageFont.truetype(font, 23), fill="#aeb9cc")
    image.save(destination, quality=90, optimize=True)


def render_page(template, year, latest, available_years):
    title = "Reading Challenge" if year is None else f"Reading Challenge {year}"
    image_year = latest if year is None else year
    url = f"{SITE}{ROUTE}" + (f"{year}/" if year is not None else "")
    description = f"Books finished and reading days in {image_year}."
    tags = {
        "og:type": "website",
        "og:title": title,
        "og:description": description,
        "og:url": url,
        "og:image": f"{SITE}{ROUTE}{image_year}/share-preview.jpg",
        "og:image:alt": f"Reading Challenge {image_year} with a calendar heatmap of reading days.",
        "og:image:width": "1200",
        "og:image:height": "630",
    }
    metadata = "\n  ".join(f'<meta property="{key}" content="{value}" />' for key, value in tags.items())
    metadata += f'\n  <link rel="canonical" href="{url}" />\n  <meta name="twitter:card" content="summary_large_image" />'
    page = template.replace("<!-- reading challenge preview -->", metadata)
    page = page.replace("<title>Reading Challenge</title>", f"<title>{title}</title>")
    page = page.replace('class="page-title">Reading Challenge', f'class="page-title">{title}')
    if year is not None:
        return page.replace("<body>", f'<body data-year="{year}">')
    return page.replace(
        "<body>", f'<body data-latest-year="{latest}" data-years="{",".join(map(str, available_years))}">'
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site-dir", type=Path, required=True, help="Staged website root")
    site = parser.parse_args().site_dir.resolve()
    if site == SOURCE.parents[1] or not (site / "bookshelf/index.html").is_file():
        parser.error("--site-dir must be a staged copy of the website")

    years = {
        int(path.stem): json.loads(path.read_text(encoding="utf-8"))
        for path in (SOURCE / "data").glob("[0-9][0-9][0-9][0-9].json")
    }
    if not years:
        parser.error("No reading challenge data found")

    template = (SOURCE / "index.html").read_text(encoding="utf-8")
    challenge = site / "bookshelf/reading-challenge"
    latest = max(years)
    for year, data in years.items():
        destination = challenge / str(year)
        destination.mkdir(parents=True, exist_ok=True)
        draw_preview(year, data, destination / "share-preview.jpg")
        (destination / "index.html").write_text(render_page(template, year, latest, years), encoding="utf-8")
    (challenge / "index.html").write_text(render_page(template, None, latest, years), encoding="utf-8")

    cards = "\n\n".join(
        f'''      <a class="item-entry" href="reading-challenge/{year}/">
        <div>
          <div class="item-title">Reading Challenge {year}</div>
          <div class="item-desc">Books finished and reading days in {year}.</div>
        </div>
        <div class="item-meta">{year}</div>
      </a>'''
        for year in sorted(years, reverse=True)
    )
    bookshelf = site / "bookshelf/index.html"
    start, end = "<!-- reading challenges start -->", "<!-- reading challenges end -->"
    html, count = re.subn(
        f"{start}.*?{end}", f"{start}\n{cards}\n      {end}",
        bookshelf.read_text(encoding="utf-8"), flags=re.DOTALL,
    )
    if count != 1:
        raise SystemExit("Expected one reading challenge section in the Bookshelf index")
    bookshelf.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
