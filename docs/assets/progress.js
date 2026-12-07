// "Mark as done" for lessons, stored only in this browser (localStorage).
// Usage: <div class="done-box" data-lesson="unit-04-arrays"></div>
//        <ul class="progress-list"></ul>  (lists completed lessons on the path page)
(function () {
  const KEY = "dsa-handbook-done";
  function load() {
    try {
      return JSON.parse(localStorage.getItem(KEY)) || {};
    } catch (e) {
      return {};
    }
  }
  function save(d) {
    try {
      localStorage.setItem(KEY, JSON.stringify(d));
    } catch (e) {
      /* storage unavailable: progress simply is not kept */
    }
  }
  function initAll() {
    const done = load();
    document.querySelectorAll(".done-box[data-lesson]").forEach((el) => {
      const id = el.dataset.lesson;
      el.innerHTML = `<label><input type="checkbox"> I have finished this lesson</label>`;
      const cb = el.querySelector("input");
      cb.checked = !!done[id];
      cb.addEventListener("change", () => {
        const d = load();
        if (cb.checked) d[id] = new Date().toISOString().slice(0, 10);
        else delete d[id];
        save(d);
      });
    });
    document.querySelectorAll("[data-progress-of]").forEach((el) => {
      el.textContent = done[el.dataset.progressOf] ? "done " + done[el.dataset.progressOf] : "";
    });
  }
  if (window.document$) window.document$.subscribe(initAll);
  else document.addEventListener("DOMContentLoaded", initAll);
})();
