(function () {
  "use strict";
  const STORAGE_KEY = "ca-math-explore-lang";
  const GROUPS = [
{
  "title": {
    "vi": "Phòng thí nghiệm tích hợp (8)",
    "en": "Built-in Interactive Labs (8)"
  },
  "items": [
    {
      "vi": "Số phức & Mặt phẳng Argand",
      "en": "Complex Numbers & Argand Plane",
      "url": "./labs/complex-numbers-fundamentals.html"
    },
    {
      "vi": "Hàm giải tích & Cauchy–Riemann",
      "en": "Analytic Functions & Cauchy-Riemann",
      "url": "./labs/analytic-functions.html"
    },
    {
      "vi": "Tô màu miền (Domain Coloring)",
      "en": "Complex Functions Domain Coloring",
      "url": "./labs/complex-functions-visualization.html"
    },
    {
      "vi": "Ánh xạ bảo giác (Conformal Mappings)",
      "en": "Conformal Mappings",
      "url": "./labs/conformal-mappings.html"
    },
    {
      "vi": "Tích phân đường & Định lý Cauchy",
      "en": "Contour Integration & Cauchy Theorem",
      "url": "./labs/contour-integration.html"
    },
    {
      "vi": "Định lý Thặng dư & Ứng dụng",
      "en": "Residue Theorem & Applications",
      "url": "./labs/complex-integration-applications.html"
    },
    {
      "vi": "Chuỗi lũy thừa & Chuỗi Laurent",
      "en": "Power Series & Laurent Series",
      "url": "./labs/power-series-laurent.html"
    },
    {
      "vi": "Mặt Riemann & Hàm đa trị",
      "en": "Riemann Surfaces & Branch Cuts",
      "url": "./labs/riemann-surfaces.html"
    }
  ]
},

  {
    "title": {
      "vi": "Interactive Math",
      "en": "Interactive Math"
    },
    "items": [
      {
        "vi": "Interactive Math — Complex Analysis",
        "en": "Interactive Math — Complex Analysis",
        "url": "https://github.com/nglelinh/interactive_math/tree/main/complex-analysis"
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
    if (subEl) subEl.textContent = lang === "en" ? "Interactive complex-plane and conformal-mapping demos." : "Minh h\u1ecda m\u1eb7t ph\u1eb3ng ph\u1ee9c, \u00e1nh x\u1ea1 b\u1ea3o gi\u00e1c v\u00e0 \u0111\u1ecbnh l\u00fd th\u1eb7ng d\u01b0.";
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
