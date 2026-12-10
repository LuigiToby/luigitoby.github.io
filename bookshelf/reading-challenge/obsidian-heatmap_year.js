window.renderYearHeatmap = function(dv, container, CONFIG) {

  /* ---------- CONFIG DEFAULTS ---------- */
  CONFIG = Object.assign({
    title: "",
    folder: "daily",
    habit: "",
    year: null,
    cellSize: 14,
    gap: 4,
    radius: "3px",
    color: "green",
    emptyColor: "#161b22"
  }, CONFIG);

  const now = dv.date("now");
  if (!CONFIG.year) CONFIG.year = now.year;

  const COLORS = {
    green: "#39d353", cyan: "#58a6ff", purple: "#bc8cff",
    orange: "#ffa657", red: "#ff7b72", yellow: "#f2cc60",
    pink: "#ff9bd2", blue: "#1f6feb", teal: "#2dd4bf",
    gray: "#8b949e", brown: "#964B00"
  };
  const ACTIVE = COLORS[CONFIG.color] ?? COLORS.green;

  const startYear = dv.date(`${CONFIG.year}-01-01`);
  const endYear = dv.date(`${CONFIG.year}-12-31`);
  const pages = dv.pages(`"${CONFIG.folder}"`).where(p =>
    p.file.day && p.file.day >= startYear && p.file.day <= endYear &&
    (p[CONFIG.habit] === true || p[CONFIG.habit] === "true" || p[CONFIG.habit] === 1)
  );
  const done = new Set(pages.map(p => p.file.day.toISODate()));

  container.innerHTML = "";
  if (CONFIG.title) {
    const title = document.createElement("div");
    title.textContent = `${CONFIG.title} - ${CONFIG.year}`;
    title.style.fontWeight = "600";
    title.style.marginBottom = "8px";
    container.appendChild(title);
  }

  const grid = document.createElement("div");
  grid.style.display = "grid";
  grid.style.gridTemplateRows = `repeat(7, ${CONFIG.cellSize}px)`;
  grid.style.gridAutoFlow = "column";
  grid.style.gap = `${CONFIG.gap}px`;
  const todayISO = dv.date("now").toISODate();

  let gridStart = startYear;
  while (gridStart.weekday !== 1) gridStart = gridStart.minus({ days: 1 });
  let gridEnd = endYear;
  while (gridEnd.weekday !== 7) gridEnd = gridEnd.plus({ days: 1 });

  for (let d = gridStart; d <= gridEnd; d = d.plus({ days: 1 })) {
    const iso = d.toISODate();
    const cell = document.createElement("div");
    cell.style.width = `${CONFIG.cellSize}px`;
    grid.style.gridAutoColumns = `${CONFIG.cellSize}px`;
    cell.style.height = `${CONFIG.cellSize}px`;
    cell.style.borderRadius = CONFIG.radius;
    if (d < startYear || d > endYear) {
      cell.style.background = CONFIG.emptyColor;
      cell.style.opacity = "0.25";
    } else {
      cell.title = iso;
      cell.style.background = done.has(iso) ? ACTIVE : CONFIG.emptyColor;
    }
    if (iso === todayISO) {
      cell.style.border = "2px solid white";
      cell.style.boxSizing = "border-box";
    }
    grid.appendChild(cell);
  }
  container.appendChild(grid);
};
