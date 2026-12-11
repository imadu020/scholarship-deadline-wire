/* Scholarship Deadline Wire — ad loader. Adsterra wired 5 Dec 2026 (site 6255162).
   page-top = 728x90 banner · page-bottom = 300x250 banner + Native banner
   (below content). Empty slots remove themselves — nothing shows.
   Per-placement invoke keys wired 11 Dec 2026 (9 Dec harvest 32674800/02/03): Native key was wrongly reused for banners before. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'c8e393f535379c9951c62aec26344c98','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/c8e393f535379c9951c62aec26344c98/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'c55b44a4f03809a250d61da3aec609fc','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/c55b44a4f03809a250d61da3aec609fc/invoke.js\"></script><script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/075359a3a6f18f3fbacd23f1e675d827/invoke.js\"></script><div id=\"container-075359a3a6f18f3fbacd23f1e675d827\"></div>",
    "in-content": "<script>atOptions={'key':'c55b44a4f03809a250d61da3aec609fc','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/c55b44a4f03809a250d61da3aec609fc/invoke.js\"></script>"
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    /* Adsterra codes are script tags — re-run them so they execute */
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        /* No code yet: remove the empty slot so no blank box ever shows */
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
