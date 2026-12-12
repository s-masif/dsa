// Revision tracker for lesson 38.3 (sabaq, sabqi, manzil).
// Everything is stored only in this browser (localStorage). Export and import move it between computers.
// The scheduling rules are plain functions, exported for tests when this file runs under Node.
(function () {
  "use strict";

  const LADDER = [1, 3, 7, 14, 30, 60, 120]; // days until the next review, one entry per step
  const RECENT_STEPS = 2; // steps 0..2 (gaps up to 7 days) count as sabqi; later steps are manzil
  const KEY = "dsa-handbook-revision";

  function pad(n) {
    return String(n).padStart(2, "0");
  }

  function todayStr(d) {
    d = d || new Date();
    return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`; // local date, not UTC
  }

  function addDays(dateStr, n) {
    const [y, m, d] = dateStr.split("-").map(Number);
    const t = new Date(Date.UTC(y, m - 1, d + n)); // UTC arithmetic: no daylight-saving surprises
    return `${t.getUTCFullYear()}-${pad(t.getUTCMonth() + 1)}-${pad(t.getUTCDate())}`;
  }

  function newItem(kind, ref, today) {
    return { kind, ref, level: 0, due: addDays(today, LADDER[0]), added: today, log: [[today, "new"]] };
  }

  function review(item, fromMemory, today) {
    const level = fromMemory ? Math.min(item.level + 1, LADDER.length - 1) : 0;
    return {
      ...item,
      level,
      due: addDays(today, LADDER[level]),
      log: item.log.concat([[today, fromMemory ? "ok" : "help"]]),
    };
  }

  function bucket(item) {
    return item.level <= RECENT_STEPS ? "sabqi" : "manzil";
  }

  function dueItems(state, today) {
    return Object.entries(state.items)
      .filter(([, it]) => it.due <= today)
      .sort((a, b) => (a[1].due < b[1].due ? -1 : a[1].due > b[1].due ? 1 : 0))
      .map(([key, it]) => ({ key, ...it }));
  }

  function lastSeen(item) {
    return item.log.length ? item.log[item.log.length - 1][0] : "";
  }

  function merge(mine, theirs) {
    // For each item keep the copy that was reviewed most recently; items found in only one copy are kept.
    const items = { ...mine.items };
    for (const [key, it] of Object.entries(theirs.items || {})) {
      if (!items[key] || lastSeen(it) > lastSeen(items[key]) ||
          (lastSeen(it) === lastSeen(items[key]) && it.log.length > items[key].log.length)) {
        items[key] = it;
      }
    }
    return { version: 1, items };
  }

  function isValidState(s) {
    return !!s && typeof s === "object" && s.items && typeof s.items === "object" &&
      Object.values(s.items).every((it) => it && typeof it.level === "number" && typeof it.due === "string" &&
        Array.isArray(it.log));
  }

  const rules = { LADDER, RECENT_STEPS, todayStr, addDays, newItem, review, bucket, dueItems, merge, isValidState };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = rules;
    return;
  }

  // ---------------- browser part ----------------

  function load() {
    try {
      const s = JSON.parse(localStorage.getItem(KEY));
      return isValidState(s) ? s : { version: 1, items: {} };
    } catch (e) {
      return { version: 1, items: {} };
    }
  }

  function save(s) {
    try {
      localStorage.setItem(KEY, JSON.stringify(s));
      return true;
    } catch (e) {
      return false;
    }
  }

  function el(tag, attrs, ...children) {
    const node = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (k === "class") node.className = v;
      else if (k.startsWith("on")) node.addEventListener(k.slice(2), v);
      else node.setAttribute(k, v);
    }
    for (const c of children) node.append(c);
    return node;
  }

  function init() {
    const app = document.getElementById("revision-app");
    const dataTag = document.getElementById("revision-data");
    if (!app || !dataTag) return;
    const data = JSON.parse(dataTag.textContent);
    const problems = Object.fromEntries(data.problems.map((p) => [String(p.id), p]));
    const templates = Object.fromEntries(data.templates.map((t) => [t.id, t]));
    let state = load();
    const storageWorks = save(state);
    const openSections = new Set(); // keeps <details> sections open when the tracker redraws
    let backupNotice = "";

    function label(item) {
      if (item.kind === "p") {
        const p = problems[item.ref];
        if (!p) return el("span", {}, `Problem ${item.ref}`);
        return el("span", {}, el("a", { href: p.url, target: "_blank", rel: "noopener" }, `${p.id} · ${p.title}`),
          ` (lesson ${p.lesson})`);
      }
      const t = templates[item.ref];
      if (!t) return el("span", {}, `Template ${item.ref}`);
      return el("span", {}, "Template: ", el("a", { href: `../templates/#${t.id}` }, t.name));
    }

    function update(key, fromMemory) {
      state.items[key] = review(state.items[key], fromMemory, todayStr());
      save(state);
      render();
    }

    function addItem(kind, ref) {
      const key = `${kind}:${ref}`;
      if (state.items[key]) return `Already in your list (next review ${state.items[key].due}).`;
      state.items[key] = newItem(kind, ref, todayStr());
      save(state);
      render();
      return "";
    }

    function row(it) {
      return el("li", { class: "rev-row" }, label(it),
        el("span", { class: "rev-meta" }, ` · step ${it.level + 1} of ${LADDER.length} · last seen ${lastSeen(it)}`),
        el("span", { class: "rev-buttons" },
          el("button", { type: "button", onclick: () => update(it.key, true) }, "Solved from memory"),
          el("button", { type: "button", onclick: () => update(it.key, false) }, "Needed help")));
    }

    function section(id, title, ...content) {
      const d = el("details", {}, el("summary", {}, title), ...content);
      if (openSections.has(id)) d.open = true;
      d.addEventListener("toggle", () => (d.open ? openSections.add(id) : openSections.delete(id)));
      return d;
    }

    function render() {
      const today = todayStr();
      const due = dueItems(state, today);
      const sabqi = due.filter((it) => bucket(it) === "sabqi");
      const manzil = due.filter((it) => bucket(it) === "manzil");
      const total = Object.keys(state.items).length;
      app.replaceChildren();

      if (!storageWorks) {
        app.append(el("p", { class: "rev-warning" },
          "This browser does not allow the page to save data, so your progress will be lost when you leave. " +
          "Use Export before you close the page."));
      }

      app.append(el("p", { class: "rev-summary" },
        `Today is ${today}. You have ${due.length} item(s) to revise: ${sabqi.length} sabqi and ` +
        `${manzil.length} manzil. ${total} item(s) in your list.`));

      app.append(el("h3", {}, "1. Sabqi: recent items due today"));
      app.append(sabqi.length ? el("ul", {}, ...sabqi.map(row)) : el("p", {}, "Nothing due."));
      app.append(el("h3", {}, "2. Manzil: older items due today"));
      app.append(manzil.length ? el("ul", {}, ...manzil.map(row)) : el("p", {}, "Nothing due."));

      // Sabaq: add new items.
      app.append(el("h3", {}, "3. Sabaq: add what you learned today"));
      const msg = el("p", { class: "rev-message" });
      const listId = "rev-problem-list";
      const input = el("input", { type: "text", list: listId, placeholder: "Problem number or title", size: "40" });
      const datalist = el("datalist", { id: listId },
        ...data.problems.map((p) => el("option", { value: `${p.id} · ${p.title}` })));
      const addProblem = () => {
        const m = input.value.trim().match(/^(\d+)/);
        const byTitle = data.problems.find((p) => p.title.toLowerCase() === input.value.trim().toLowerCase());
        const id = m ? m[1] : byTitle ? String(byTitle.id) : null;
        if (!id || !problems[id]) {
          msg.textContent = "Choose a problem from the list (type its number or title).";
          return;
        }
        msg.textContent = addItem("p", id) || "";
      };
      app.append(el("p", {}, input, datalist, " ",
        el("button", { type: "button", onclick: addProblem }, "Add problem")));
      const notAdded = data.templates.filter((t) => !state.items[`t:${t.id}`]);
      if (notAdded.length) {
        const select = el("select", {}, ...notAdded.map((t) =>
          el("option", { value: t.id }, `${t.name}${t.tier === "advanced" ? " (advanced)" : ""}`)));
        app.append(el("p", {}, select, " ",
          el("button", { type: "button", onclick: () => { msg.textContent = addItem("t", select.value) || ""; } },
            "Add template")));
      } else {
        app.append(el("p", {}, "Every template is in your list."));
      }
      app.append(msg);

      // The coming week.
      const week = [];
      for (let d = 1; d <= 7; d++) {
        const day = addDays(today, d);
        const n = Object.values(state.items).filter((it) => it.due === day).length;
        week.push(`${day}: ${n}`);
      }
      app.append(el("p", { class: "rev-meta" }, "Coming week: " + week.join(" · ")));

      // Everything, with remove.
      const all = Object.entries(state.items).sort((a, b) => (a[1].due < b[1].due ? -1 : 1));
      const table = el("table", {},
        el("thead", {}, el("tr", {}, el("th", {}, "Item"), el("th", {}, "Step"), el("th", {}, "Next review"),
          el("th", {}, ""))),
        el("tbody", {}, ...all.map(([key, it]) => el("tr", {},
          el("td", {}, label({ key, ...it })), el("td", {}, String(it.level + 1)), el("td", {}, it.due),
          el("td", {}, el("button", {
            type: "button",
            onclick: () => { delete state.items[key]; save(state); render(); },
          }, "Remove"))))));
      app.append(section("all", `All items (${total})`, table));

      // Backup and moving between computers.
      const box = el("textarea", { rows: "4", cols: "60", placeholder: "Paste an exported backup here" });
      const exportIt = () => {
        const text = JSON.stringify(state);
        box.value = text;
        const blob = new Blob([text], { type: "application/json" });
        const a = el("a", { href: URL.createObjectURL(blob), download: `dsa-revision-${today}.json` });
        document.body.append(a);
        a.click();
        a.remove();
        msg2.textContent = "Exported. The backup is also shown in the box, so you can copy it.";
      };
      const importIt = () => {
        let theirs;
        try {
          theirs = JSON.parse(box.value);
        } catch (e) {
          msg2.textContent = "That is not a valid backup.";
          return;
        }
        if (!isValidState(theirs)) {
          msg2.textContent = "That is not a valid backup.";
          return;
        }
        const before = Object.keys(state.items).length;
        state = merge(state, theirs);
        save(state);
        const after = Object.keys(state.items).length;
        backupNotice = `Merged. Your list now has ${after} item(s) (${after - before} new).`;
        render();
      };
      const msg2 = el("p", { class: "rev-message" }, backupNotice);
      backupNotice = "";
      app.append(section("backup", "Backup, or move to another computer",
        el("p", {}, "Export on one computer, then paste the backup here on the other and press Merge. " +
          "Merging keeps, for each item, the copy you reviewed most recently."),
        el("p", {}, el("button", { type: "button", onclick: exportIt }, "Export"), " ",
          el("button", { type: "button", onclick: importIt }, "Merge pasted backup")),
        box, msg2));
    }

    render();
  }

  if (window.document$) window.document$.subscribe(init);
  else document.addEventListener("DOMContentLoaded", init);
})();
