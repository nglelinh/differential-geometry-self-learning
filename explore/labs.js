(function () {
  "use strict";
  const STORAGE_KEY = "dg-explore-lang";
  const GROUPS = [
  {
    "title": {
      "vi": "Open-Source Visualizers",
      "en": "Open-Source Visualizers"
    },
    "items": [
      {
        "vi": "pdelfino/differential-geometry",
        "en": "pdelfino/differential-geometry",
        "url": "https://github.com/pdelfino/differential-geometry"
      }
    ]
  }
];
  const btn = document.getElementById("btn-labs");
  const dialog = document.getElementById("labs-dialog");
  const closeBtn = document.getElementById("labs-close");
  const search = document.getElementById("labs-search");
  const tree = document.getElementById("labs-tree");
  const titleEl = document.getElementById("labs-title");
  const subEl = document.getElementById("labs-sub");
  const btnLang = document.getElementById("btn-lang");
  if (!btn || !dialog || !tree) return;

  function getLang() {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved === "en" || saved === "vi") return saved;
    } catch (_) {}
    if (btnLang && btnLang.textContent.trim() === "VI") return "en";
    return "vi";
  }

  function render() {
    const lang = getLang();
    const q = (search && search.value || "").trim().toLowerCase();
    if (titleEl) titleEl.textContent = lang === "en" ? "Interactive Labs & Visualizers" : "Phòng thí nghiệm & Mô phỏng tương tác";
    if (subEl) subEl.textContent = lang === "en" ? "Visual constructions for curves, surfaces, and curvature." : "B\u1ed9 m\u00f4 ph\u1ecfng \u0111\u01b0\u1eddng cong, m\u1eb7t cong v\u00e0 \u0111\u1ed9 cong Gauss.";
    if (closeBtn) {
      closeBtn.textContent = lang === "en" ? "✕ Close" : "✕ Đóng";
      closeBtn.setAttribute("aria-label", lang === "en" ? "Close" : "Đóng");
    }
    if (search) search.placeholder = lang === "en" ? "Filter simulations..." : "Tìm nhanh mô phỏng...";

    let html = "";
    let count = 0;
    for (const g of GROUPS) {
      const filtered = g.items.filter((it) => {
        if (!q) return true;
        return it.vi.toLowerCase().includes(q) || it.en.toLowerCase().includes(q) || it.url.toLowerCase().includes(q);
      });
      if (!filtered.length) continue;
      count += filtered.length;
      html += '<div class="ov-group"><h3 class="ov-group-title">' + g.title[lang] + '</h3><div class="csvis-grid">';
      for (const it of filtered) {
        html += '<a class="csvis-card" href="' + it.url + '" target="_blank" rel="noopener noreferrer">' +
          '<span>' + it[lang] + '</span><span class="csvis-card-arrow" aria-hidden="true">↗</span></a>';
      }
      html += "</div></div>";
    }
    tree.innerHTML = count ? html : '<p class="csvis-empty">' + (lang === "en" ? "No matching labs." : "Không tìm thấy mô phỏng phù hợp.") + "</p>";
  }

  btn.addEventListener("click", () => {
    render();
    if (typeof dialog.showModal === "function") dialog.showModal();
    else dialog.setAttribute("open", "open");
    if (search) search.focus();
  });
  if (closeBtn) closeBtn.addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (e) => { if (e.target === dialog) dialog.close(); });
  if (search) search.addEventListener("input", render);
  if (btnLang) btnLang.addEventListener("click", () => setTimeout(render, 0));
})();
