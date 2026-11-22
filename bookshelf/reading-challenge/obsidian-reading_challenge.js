window.renderReadingChallenge = function(dv, container, CONFIG = {}) {
  const year = CONFIG.year ?? dv.date("now").year;
  const query = CONFIG.query ?? "#book and -#book/paper and -#book/textbook and -#book/manga";
  const books = dv.pages(query)
    .where(p => p.status === "read" && p.final && dv.date(p.final).year === year)
    .array();
  const pages = books.reduce((sum, book) => sum + (typeof book.paginas === "number" ? book.paginas : 0), 0);
  const avg = books.length ? Math.round(pages / books.length) : 0;
  const done = year < dv.date("now").year;

  container.replaceChildren();
  const card = container.createEl("section");
  card.style.cssText = "border:1px solid var(--background-modifier-border);padding:1rem;margin:1rem 0";
  const heading = card.createEl("h3", {text: `${year} · ${done ? "Final summary" : "Year to date"}`});
  heading.style.margin = "0 0 1rem";
  const grid = card.createEl("div");
  grid.style.cssText = "display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));gap:1rem";
  for (const [value, label] of [[books.length, "Books finished"], [pages.toLocaleString(), "Pages"], [avg.toLocaleString(), "Average pages/book"]]) {
    const metric = grid.createEl("div");
    metric.createEl("strong", {text: String(value)});
    metric.createEl("div", {text: label});
  }
  if (CONFIG.showTable !== false && books.length) {
    dv.table(["Book", "Author", "Finished", "Rating", "Pages"], books
      .sort((a, b) => dv.date(b.final) - dv.date(a.final))
      .map(book => [book.file.link, book.autor, book.final, book.rating, book.paginas]));
  }
};
