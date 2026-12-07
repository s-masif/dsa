// Step-through viewer for traces recorded by the tested Python code in src/dsa.
// It only draws recorded states; it never re-implements an algorithm.
// Usage in a lesson:  <div class="stepper" data-trace="NAME"></div>
// (loads ../../traces/NAME.json relative to the site root)
(function () {
  function siteRoot() {
    // Zensical/Material expose the site base in a <script id="__config"> block.
    try {
      const cfg = JSON.parse(document.getElementById("__config").textContent);
      return new URL(cfg.base, location.href).href.replace(/\/?$/, "/");
    } catch (e) {
      return "/dsa/";
    }
  }

  function cellRow(arr, step) {
    const ptrs = step.pointers || {};
    const hi = new Set((step.highlight && step.highlight[arr.name]) || []);
    const dim = new Set((step.dim && step.dim[arr.name]) || []);
    const win = step.window && step.window[arr.name];
    const values = (step.arrays && step.arrays[arr.name]) || arr.values;
    let labels = "",
      cells = "",
      idx = "";
    values.forEach((v, i) => {
      const names = Object.keys(ptrs).filter((p) => ptrs[p] && ptrs[p][0] === arr.name && ptrs[p][1] === i);
      const cls = ["cell"];
      if (hi.has(i)) cls.push("hl");
      if (dim.has(i)) cls.push("dim");
      if (win && i >= win[0] && i <= win[1]) cls.push("win");
      labels += `<span class="lab">${names.join(",")}</span>`;
      cells += `<span class="${cls.join(" ")}">${v === null ? "&nbsp;" : v}</span>`;
      idx += `<span class="idx">${arr.showIndex === false ? "" : i}</span>`;
    });
    return `<div class="arr"><div class="arr-name">${arr.name}</div><div class="grid" style="--n:${Math.max(values.length, 1)}">${labels}${cells}${idx}</div></div>`;
  }

  function tableView(data, step) {
    // compact grid: one row per array, optional column headers (used for DP tables)
    const head = data.columns ? `<tr><th></th>${data.columns.map((c) => `<th>${c}</th>`).join("")}</tr>` : "";
    const rows = data.arrays
      .map((a) => {
        const values = (step.arrays && step.arrays[a.name]) || a.values;
        const hi = new Set((step.highlight && step.highlight[a.name]) || []);
        return `<tr><th>${a.name}</th>${values
          .map((v, j) => `<td class="${hi.has(j) ? "hl" : ""}">${v === null ? "&nbsp;" : v}</td>`)
          .join("")}</tr>`;
      })
      .join("");
    return `<table class="dp-table">${head}${rows}</table>`;
  }

  function render(el, data, i) {
    const step = data.steps[i];
    const arrays = data.layout === "table" ? tableView(data, step) : data.arrays.map((a) => cellRow(a, step)).join("");
    const vars = step.vars
      ? `<table class="vars"><tbody>${Object.entries(step.vars)
          .map(([k, v]) => `<tr><th>${k}</th><td>${v}</td></tr>`)
          .join("")}</tbody></table>`
      : "";
    el.querySelector(".view").innerHTML = arrays + vars;
    el.querySelector(".note").textContent = `Step ${i + 1} of ${data.steps.length}. ${step.note || ""}`;
    el.querySelector("[data-a=prev]").disabled = i === 0;
    el.querySelector("[data-a=next]").disabled = i === data.steps.length - 1;
  }

  async function init(el) {
    if (el.dataset.ready) return;
    el.dataset.ready = "1";
    let data;
    try {
      const res = await fetch(siteRoot() + "traces/" + el.dataset.trace + ".json");
      data = await res.json();
    } catch (e) {
      el.textContent = "Could not load this visual.";
      return;
    }
    let i = 0;
    el.innerHTML =
      (data.caption ? `<p class="cap">${data.caption}</p>` : "") +
      `<div class="view"></div><p class="note" aria-live="polite"></p>` +
      `<div class="ctl"><button type="button" data-a="reset">Reset</button>` +
      `<button type="button" data-a="prev">Back</button><button type="button" data-a="next">Step</button></div>`;
    el.addEventListener("click", (ev) => {
      const a = ev.target.dataset && ev.target.dataset.a;
      if (!a) return;
      if (a === "next" && i < data.steps.length - 1) i++;
      if (a === "prev" && i > 0) i--;
      if (a === "reset") i = 0;
      render(el, data, i);
    });
    render(el, data, i);
  }

  function initAll() {
    document.querySelectorAll(".stepper[data-trace]").forEach(init);
  }
  if (window.document$) window.document$.subscribe(initAll);
  else document.addEventListener("DOMContentLoaded", initAll);
})();
