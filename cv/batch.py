"""Build and validate every LaTeX CV variant."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parent


def build_variant(language, profile, work_dir):
    name = f"{profile}_{language}"
    variant_dir = work_dir / name
    variant_dir.mkdir()
    source = variant_dir / f"{name}.tex"
    source.write_text(
        f"\\def\\lang{{{language}}}\n"
        f"\\def\\profile{{{profile}}}\n"
        "\\input{main.tex}\n",
        encoding="utf-8",
    )

    print(f"Building {name}.pdf", flush=True)
    subprocess.run(
        [
            "latexmk",
            "-pdf",
            "-halt-on-error",
            "-interaction=nonstopmode",
            "-file-line-error",
            f"-outdir={variant_dir.as_posix()}",
            source.as_posix(),
        ],
        cwd=ROOT,
        check=True,
    )

    pdf = source.with_suffix(".pdf")
    info = subprocess.check_output(
        ["pdfinfo", str(pdf)], text=True, env={**os.environ, "LC_ALL": "C"}
    )
    pages = re.search(r"^Pages:\s+(\d+)$", info, re.MULTILINE)
    if not pages:
        raise ValueError(f"Could not read the page count of {pdf.name}.")
    if pages[1] != "1":
        raise ValueError(f"{pdf.name} has {pages[1]} pages. The CV must fit on one page.")
    return pdf


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "output")
    output_dir = parser.parse_args().output_dir.resolve()

    languages = sorted(path.stem for path in (ROOT / "locales").glob("*.tex"))
    profiles = sorted(path.stem for path in (ROOT / "profiles").glob("*.tex"))
    if not languages or not profiles:
        parser.error("The CV requires at least one locale and one profile.")

    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=".cv-build-", dir=output_dir) as temp:
            pdfs = [
                build_variant(language, profile, Path(temp))
                for profile in profiles
                for language in languages
            ]
            for pdf in pdfs:
                pdf.replace(output_dir / pdf.name)
    except (OSError, subprocess.CalledProcessError, ValueError) as error:
        parser.exit(1, f"CV build failed. {error}\n")

    print(f"Wrote {len(pdfs)} one-page CVs to {output_dir}")


if __name__ == "__main__":
    main()
