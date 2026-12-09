// Hand-ruled lines: a pencil line drawn against a ruler. Almost straight, a slight drift, ends that overshoot a hair.
// Seeded, so every render draws the same lines. Sets body[data-ready] when fonts are in and lines are drawn.
(function () {
  if (/theme=dark/.test(location.search)) document.documentElement.classList.add("dark");
  const NS = "http://www.w3.org/2000/svg";
  function rng(seed) {
    return function () {
      seed |= 0; seed = (seed + 0x6D2B79F5) | 0;
      let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  let n = 1;
  // A ruled path from (x1,y1) to (x2,y2): two gentle control points pushed a little off the straight line.
  function ruledPath(x1, y1, x2, y2, seed, overScale) {
    const r = rng(seed || n++ * 7919);
    const dx = x2 - x1, dy = y2 - y1, len = Math.hypot(dx, dy) || 1;
    const ux = dx / len, uy = dy / len, nx = -uy, ny = ux;
    const over = (1.5 + r() * 2) * (overScale === undefined ? 1 : overScale);   // overshoot at each end
    const drift = Math.min(2, len / 240);             // never more than 2px off true
    const a = { x: x1 - ux * over * r(), y: y1 - uy * over * r() };
    const b = { x: x2 + ux * over * r(), y: y2 + uy * over * r() };
    const c1 = { x: x1 + dx * 0.33 + nx * (r() - 0.5) * 2 * drift, y: y1 + dy * 0.33 + ny * (r() - 0.5) * 2 * drift };
    const c2 = { x: x1 + dx * 0.67 + nx * (r() - 0.5) * 2 * drift, y: y1 + dy * 0.67 + ny * (r() - 0.5) * 2 * drift };
    const f = (p) => p.x.toFixed(2) + " " + p.y.toFixed(2);
    return `M${f(a)} C${f(c1)} ${f(c2)} ${f(b)}`;
  }
  function el(tag, attrs, parent) {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function stroke(svg, d, opts) {
    opts = opts || {};
    return el("path", { d, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round",
      style: `stroke:${opts.color || "var(--rule)"};stroke-width:${opts.width || 1.6};stroke-dasharray:${opts.dash || "none"}` }, svg);
  }
  // An open arrowhead, two short ruled strokes.
  function head(svg, x, y, angle, opts) {
    const s = (opts && opts.size) || 11;
    for (const side of [-1, 1]) {
      const a = angle + Math.PI + side * 0.5;
      stroke(svg, ruledPath(x, y, x + Math.cos(a) * s, y + Math.sin(a) * s, n++ * 104729), opts);
    }
  }
  function drawRules() {
    document.querySelectorAll(".ruled").forEach((box, i) => {
      const w = box.clientWidth, h = box.clientHeight;
      const svg = el("svg", { width: w, height: h, style: "left:0;top:0" }, box);
      stroke(svg, ruledPath(0, h / 2, w, h / 2, (i + 3) * 15485863), { color: box.dataset.color, width: box.dataset.w });
    });
    document.querySelectorAll(".vruled").forEach((box, i) => {
      const w = box.clientWidth, h = box.clientHeight;
      const svg = el("svg", { width: w, height: h, style: "left:0;top:0" }, box);
      stroke(svg, ruledPath(w / 2, 0, w / 2, h, (i + 11) * 32452843), { color: box.dataset.color, width: box.dataset.w });
    });
  }
  // Checkboxes for the printed checklist: four ruled strokes, so no two boxes are quite the same.
  function drawBoxes() {
    document.querySelectorAll(".box").forEach((box, i) => {
      const w = box.clientWidth, h = box.clientHeight;
      const svg = el("svg", { width: w, height: h, style: "position:absolute;left:0;top:0;overflow:visible" }, box);
      const o = { color: box.dataset.color || "var(--ink)", width: box.dataset.w || 1 }, s = (i + 5) * 7727;
      const k = box.dataset.over ? +box.dataset.over : 0.3;
      stroke(svg, ruledPath(0, 0, w, 0, s, k), o); stroke(svg, ruledPath(w, 0, w, h, s + 1, k), o);
      stroke(svg, ruledPath(w, h, 0, h, s + 2, k), o); stroke(svg, ruledPath(0, h, 0, 0, s + 3, k), o);
    });
  }
  window.paper = { ruledPath, stroke, head, el };
  document.fonts.ready.then(() => {
    drawRules();
    drawBoxes();
    if (window.afterRules) window.afterRules();
    document.body.dataset.ready = "1";
  });
})();
