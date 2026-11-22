window.renderYearHeatmap = function(dv, container, CONFIG = {}) {
  const year = CONFIG.year ?? dv.date("now").year;
  const folder = CONFIG.folder ?? "msp/daily";
  const habit = CONFIG.habit ?? "reading";
  const size = CONFIG.cellSize ?? 12;
  const gap = CONFIG.gap ?? 3;
  const start = dv.date(`${year}-01-01`);
  const end = dv.date(`${year}-12-31`);
  const activeDays = new Set(dv.pages(`"${folder}"`)
    .where(p => p.file.day && p.file.day >= start && p.file.day <= end &&
      (p[habit] === true || p[habit] === "true" || p[habit] === 1))
    .map(p => p.file.day.toISODate()));

  container.replaceChildren();
  const title = container.createEl("div", {text: `${CONFIG.title ?? "Reading"} · ${year}`});
  title.style.marginBottom = "0.5rem";
  const grid = container.createEl("div");
  grid.style.cssText = `display:grid;grid-template-rows:repeat(7,${size}px);grid-auto-flow:column;grid-auto-columns:${size}px;gap:${gap}px;overflow-x:auto`;
  let day = start;
  while (day.weekday !== 1) day = day.minus({days: 1});
  let last = end;
  while (last.weekday !== 7) last = last.plus({days: 1});
  for (; day <= last; day = day.plus({days: 1})) {
    const iso = day.toISODate();
    const cell = grid.createEl("span");
    cell.title = iso;
    cell.style.cssText = `width:${size}px;height:${size}px;box-sizing:border-box;border:1px solid #111;background:${day.year === year && activeDays.has(iso) ? "#111" : "#fff"}`;
  }
};
