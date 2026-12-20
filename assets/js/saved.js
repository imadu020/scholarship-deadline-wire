/* Scholarship Deadline Wire — saved articles.
   Saves live in localStorage ONLY (this device, this browser). No accounts,
   nothing is sent anywhere. Each entry stores slug + title + url + category. */
(function () {
  var KEY = "sdw-saved-articles";

  function load() {
    try {
      var raw = localStorage.getItem(KEY);
      var list = raw ? JSON.parse(raw) : [];
      return Array.isArray(list) ? list.filter(function (x) { return x && x.slug && x.url; }) : [];
    } catch (e) { return []; }
  }
  function store(list) {
    try { localStorage.setItem(KEY, JSON.stringify(list)); } catch (e) {}
  }
  function isSaved(slug) {
    return load().some(function (x) { return x.slug === slug; });
  }
  function toggle(item) {
    var list = load();
    var idx = -1;
    list.forEach(function (x, i) { if (x.slug === item.slug) idx = i; });
    if (idx > -1) { list.splice(idx, 1); } else { list.push(item); }
    store(list);
    return idx === -1; /* true if now saved */
  }

  function refreshButtons() {
    document.querySelectorAll(".save-btn[data-save-slug]").forEach(function (btn) {
      var saved = isSaved(btn.getAttribute("data-save-slug"));
      var label = saved ? "Saved ✓" : "Save";
      if (btn.textContent !== label) btn.textContent = label;
      var pressed = saved ? "true" : "false";
      if (btn.getAttribute("aria-pressed") !== pressed) btn.setAttribute("aria-pressed", pressed);
      btn.classList.toggle("is-saved", saved);
    });
  }

  function renderSavedPage() {
    var listEl = document.getElementById("saved-list");
    if (!listEl) return;
    var emptyEl = document.getElementById("saved-empty");
    var items = load();
    listEl.innerHTML = "";
    if (emptyEl) emptyEl.hidden = items.length > 0;
    items.forEach(function (item) {
      var card = document.createElement("div");
      card.className = "post-card";
      var link = document.createElement("a");
      link.className = "post-card-link";
      link.href = item.url;
      var cat = document.createElement("span");
      cat.className = "card-cat";
      cat.textContent = item.category || "";
      var title = document.createElement("span");
      title.className = "card-title";
      title.textContent = item.title || item.slug;
      var go = document.createElement("span");
      go.className = "card-go";
      go.textContent = "Read the post →";
      link.appendChild(cat); link.appendChild(title); link.appendChild(go);
      var btn = document.createElement("button");
      btn.className = "save-btn";
      btn.type = "button";
      btn.setAttribute("data-save-slug", item.slug);
      btn.setAttribute("data-save-title", item.title || "");
      btn.setAttribute("data-save-url", item.url);
      btn.setAttribute("data-save-category", item.category || "");
      btn.setAttribute("aria-pressed", "true");
      btn.textContent = "Saved ✓";
      btn.classList.add("is-saved");
      card.appendChild(link); card.appendChild(btn);
      listEl.appendChild(card);
    });
  }

  document.addEventListener("click", function (ev) {
    var btn = ev.target.closest ? ev.target.closest(".save-btn[data-save-slug]") : null;
    if (!btn) return;
    ev.preventDefault();
    toggle({
      slug: btn.getAttribute("data-save-slug"),
      title: btn.getAttribute("data-save-title") || "",
      url: btn.getAttribute("data-save-url") || "",
      category: btn.getAttribute("data-save-category") || ""
    });
    refreshButtons();
    renderSavedPage();
  });

  function init() {
    refreshButtons(); renderSavedPage();
    /* Search results render cards dynamically — keep their buttons in sync. */
    if (window.MutationObserver && document.body) {
      new MutationObserver(function () { refreshButtons(); })
        .observe(document.body, { childList: true, subtree: true });
    }
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else { init(); }
})();

/* Deadline expiry guard (20 Dec 2026): the ticker is date-filtered at build
   time, but static HTML ages between rebuilds — a past deadline must never
   sit under "Nearest closings". On the visitor's own date, drop past ticker
   items (hide the ticker if none remain) and flip card verbs to Closed. */
(function () {
  function today() {
    var n = new Date();
    return n.getFullYear() + "-" + String(n.getMonth() + 1).padStart(2, "0") +
           "-" + String(n.getDate()).padStart(2, "0");
  }
  function expire() {
    var t = today();
    document.querySelectorAll(".ticker-item[data-deadline]").forEach(function (el) {
      if (el.getAttribute("data-deadline") < t) el.remove();
    });
    var ticker = document.querySelector(".ticker");
    if (ticker && !ticker.querySelector(".ticker-item")) ticker.remove();
    document.querySelectorAll(".card-deadline[data-deadline]").forEach(function (el) {
      if (el.getAttribute("data-deadline") < t) {
        el.textContent = el.textContent.replace(/^Closes\b/, "Closed");
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", expire);
  } else { expire(); }
})();
