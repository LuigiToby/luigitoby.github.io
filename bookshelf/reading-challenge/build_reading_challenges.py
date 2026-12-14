#!/usr/bin/env python3
"""Build static reading challenge data directly from the Obsidian vault."""
from __future__ import annotations

import argparse
import json
import re
from datetime import date
from pathlib import Path

OUTPUT = Path(__file__).resolve().parent / "data"
DEFAULT_VAULT = Path(r"C:\Users\aleja\LuigiToby\library")


def frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    if not match:
        return {}
    result = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            result[key.strip()] = value.strip().strip('"\'')
    return result


def is_reading_book(text: str, meta: dict[str, str]) -> bool:
    """Accept Obsidian inline tags, YAML tags, and legacy `Tags:` lines."""
    tags = " ".join((meta.get("tags", ""), text))
    tags = re.sub(r"(?m)^Tags:\s*", "", tags, flags=re.I)
    normalized = {tag.lower().lstrip("#") for tag in re.findall(r"#[\w/-]+", tags)}
    if not normalized.intersection({"book", "book/read"}):
        yaml_tags = meta.get("tags", "").lower().replace("[", " ").replace("]", " ").replace(",", " ")
        normalized.update(x.strip(" #'\"") for x in yaml_tags.split())
    excluded = {"book/paper", "book/textbook", "book/manga", "paper", "textbook", "manga"}
    return "book" in normalized and not normalized.intersection(excluded)


def format_authors(raw: str) -> str:
    """Render either one author or a YAML list of Obsidian author links."""
    links = re.findall(r"\[\[([^\]]+)\]\]", raw)
    if links:
        names = [item.split("|")[-1].strip() for item in links]
    elif raw.strip().startswith("["):
        names = [a or b for a, b in re.findall(r'"([^"]*)"|\'([^\']*)\'', raw)]
    else:
        names = [raw]
    return ", ".join(name.strip().strip("[]\"'") for name in names if name.strip())


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--vault", type=Path, default=DEFAULT_VAULT)
    parser.add_argument("--start-year", type=int, default=2022)
    args = parser.parse_args()
    books_dir = args.vault / "zettelkasten"
    daily_dir = args.vault / "msp" / "daily"
    if not books_dir.is_dir() or not daily_dir.is_dir():
        raise SystemExit(f"Vault folders not found under {args.vault}")

    books_by_year: dict[int, list[dict]] = {}
    for path in books_dir.glob("*.md"):
        text = path.read_text(encoding="utf-8-sig")
        meta = frontmatter(text)
        if not is_reading_book(text, meta):
            continue
        if meta.get("status", "").lower() != "read" or not meta.get("final"):
            continue
        try:
            year = date.fromisoformat(meta["final"]).year
            pages = int(meta["paginas"]) if meta.get("paginas", "").isdigit() else None
        except (ValueError, TypeError):
            continue
        if year < args.start_year:
            continue
        books_by_year.setdefault(year, []).append({
            "title": path.stem,
            "author": format_authors(meta.get("autor", "")),
            "final": meta["final"],
            "rating": meta.get("rating", ""),
            "pages": pages,
        })

    read_days: set[str] = set()
    for path in daily_dir.glob("*.md"):
        match = re.search(r"(?m)^reading:\s*(.+?)\s*$", path.read_text(encoding="utf-8-sig"))
        day = re.search(r"\d{4}-\d{2}-\d{2}", path.stem)
        if match and day and match.group(1).strip().lower() in {"true", "yes", "1"}:
            read_days.add(day.group(0))

    OUTPUT.mkdir(exist_ok=True)
    expected_output = Path(__file__).resolve().parent / "data"
    if OUTPUT.resolve() != expected_output or OUTPUT.is_symlink():
        raise SystemExit(f"Refusing to write outside generated data directory: {OUTPUT}")
    through = date.today().year
    for year in range(args.start_year, through + 1):
        books = sorted(books_by_year.get(year, []), key=lambda b: b["final"], reverse=True)
        total = sum(b["pages"] or 0 for b in books)
        data = {
            "year": year, "books": books,
            "totalPages": total, "bookCount": len(books),
            "avgPages": round(total / len(books)) if books else 0,
            "readDays": sorted(d for d in read_days if d.startswith(f"{year}-")),
            "completed": year < through,
        }
        output_file = OUTPUT / f"{year}.json"
        if output_file.is_symlink():
            raise SystemExit(f"Refusing to overwrite symlink: {output_file}")
        output_file.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated reading challenge data: {args.start_year}–{through} in {OUTPUT}")


if __name__ == "__main__":
    main()
