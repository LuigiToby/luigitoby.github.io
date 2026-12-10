"""Export the executed exo-sim notebook for browser reading and download."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from nbconvert import HTMLExporter


ROOT = Path(__file__).resolve().parent
notebook = ROOT / "exo-sim.ipynb"
body, _ = HTMLExporter(template_name="basic").from_filename(notebook)
(ROOT / "notebook.html").write_text(f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="description" content="Reproduce exo-sim's inverse dynamics and passive spring study in Python." />
  <title>exo-sim · Python notebook</title>
  <link rel="stylesheet" href="../../style.css" />
  <link rel="stylesheet" href="../portfolio.css" />
  <script src="../../theme.js" defer></script>
</head>
<body>
  <main class="page-content portfolio-notebook">
    <div class="portfolio-notebook-nav">
      <a class="page-back" href="./">← exo-sim</a>
      <button type="button" class="ctrl-btn" id="mode-toggle" aria-label="Light theme" aria-pressed="false" hidden>○</button>
    </div>
    <div class="article-body">
{body}
    </div>
    <a class="portfolio-action portfolio-action-primary" href="exo-sim-notebook.zip">Download notebook + data</a>
  </main>
</body>
</html>
""", encoding="utf-8", newline="\n")

with ZipFile(ROOT / "exo-sim-notebook.zip", "w", compression=ZIP_DEFLATED) as bundle:
    for path in (notebook, ROOT / "data/lift-angles.csv", ROOT / "LICENSE.txt"):
        bundle.write(path, path.relative_to(ROOT))
