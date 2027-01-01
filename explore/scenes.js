window.EXPLORE_SCENES = {};
(function () {
  const K = window.ExploreKit;

  window.EXPLORE_SCENES["overview"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Complex Analysis \u2014 Rigidity of Holomorphic Maps" : "Gi\u1ea3i t\u00edch ph\u1ee9c \u2014 S\u1ef1 k\u1ef3 di\u1ec7u c\u1ee7a H\u00e0m ch\u1ec9nh h\u00ecnh", L === "en" ? "Click each pillar (\u2197) to inspect Cauchy\u2013Riemann and residues" : "B\u1ea5m t\u1eebng tr\u1ee5 c\u1ed9t (\u2197) \u0111\u1ec3 xem ph\u01b0\u01a1ng tr\u00ecnh Cauchy\u2013Riemann & th\u1eb7ng d\u01b0");
    const c1 = K.card(svg, 42, 102, 274, 466, {
      accent: "#10b981",
      badge: L === "en" ? "PILLAR 1 \u00b7 HOLOMORPHIC" : "TR\u1ee4 C\u1ed8T 1 \u00b7 CH\u1ec8NH H\u00ccNH",
      title: L === "en" ? "Cauchy\u2013Riemann & Harmonic" : "Cauchy\u2013Riemann & H\u00e0m \u0111i\u1ec1u h\u00f2a",
      sub: "u_x = v_y \u00b7 u_y = -v_x",
      formula: "\u0394u = u_{xx} + u_{yy} = 0",
      targetId: "cauchy-riemann", go: go
    });
    K.block(svg, "complex-plane", 66, 212, 104, 92, { label: "\u2102 Plane", targetId: "cauchy-riemann", go: go });
    K.block(svg, "vector-field", 188, 212, 104, 92, { label: "Conformal", targetId: "cauchy-riemann", go: go });
    K.block(svg, "derivative-tangent", 94, 344, 170, 108, { label: "f'(z)", targetId: "cauchy-riemann", go: go });
    K.mathPill(svg, 179, 498, 224, "Angle-preserving (f'(z) \u2260 0)", { accent: "#10b981" });
    const c2 = K.card(svg, 343, 102, 274, 466, {
      accent: "#2563eb",
      badge: L === "en" ? "PILLAR 2 \u00b7 INTEGRALS" : "TR\u1ee4 C\u1ed8T 2 \u00b7 T\u00cdCH PH\u00c2N",
      title: L === "en" ? "Cauchy Integral & Laurent" : "T\u00edch ph\u00e2n Cauchy & Laurent",
      sub: "\u222e f(z)dz = 0 \u00b7 Power Series",
      formula: "f(z\u2080) = (1/2\u03c0i) \u222e f(z)/(z-z\u2080) dz",
      targetId: "cauchy-laurent", go: go
    });
    K.block(svg, "stokes-boundary", 367, 212, 104, 92, { label: "Contour \u222e", targetId: "cauchy-laurent", go: go });
    K.block(svg, "taylor-series", 489, 212, 104, 92, { label: "Laurent", targetId: "cauchy-laurent", go: go });
    K.block(svg, "complex-plane", 395, 344, 170, 108, { label: "Poles", targetId: "cauchy-laurent", go: go });
    K.mathPill(svg, 480, 498, 224, "Liouville \u2192 FTA", { accent: "#2563eb" });
    const c3 = K.card(svg, 644, 102, 274, 466, {
      accent: "#7c3aed",
      badge: L === "en" ? "PILLAR 3 \u00b7 RESIDUES" : "TR\u1ee4 C\u1ed8T 3 \u00b7 TH\u1eb6NG D\u01af",
      title: L === "en" ? "Residue Theorem & Integrals" : "\u0110\u1ecbnh l\u00fd Th\u1eb7ng d\u01b0 & \u1ee8ng d\u1ee5ng",
      sub: "2\u03c0i \u2211 Res \u00b7 Real Integrals",
      formula: "\u222e f(z)dz = 2\u03c0i \u2211 Res(f, z_k)",
      targetId: "residues", go: go
    });
    K.block(svg, "integral-riemann", 668, 212, 104, 92, { label: "Real \u222b", targetId: "residues", go: go });
    K.block(svg, "stokes-boundary", 790, 212, 104, 92, { label: "Half-Circle", targetId: "residues", go: go });
    K.block(svg, "complex-plane", 696, 344, 170, 108, { label: "Sum Res", targetId: "residues", go: go });
    K.mathPill(svg, 781, 498, 224, "Closes half-circle contours", { accent: "#7c3aed" });
    K.connector(svg, [[316, 330], [343, 330]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[617, 330], [644, 330]], { arrow: true, flow: true, color: "#2563eb" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Chỉnh hình",
                  "en": "Holomorphic"
            },
            "desc": {
                  "vi": "Phép nhân phức kết hợp co giãn và xoay — bảo toàn góc.",
                  "en": "Complex multiplication scales and rotates, preserving angles."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Cauchy & Laurent",
                  "en": "Cauchy & Laurent"
            },
            "desc": {
                  "vi": "Giá trị bên trong đường cong được quyết định hoàn toàn bởi biên.",
                  "en": "Interior values are completely determined by the boundary."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Thặng dư",
                  "en": "Residues"
            },
            "desc": {
                  "vi": "Tích phân vòng chỉ phụ thuộc vào các điểm cực nằm bên trong.",
                  "en": "Contour integrals depend solely on enclosed singularities."
            }
      }
];
    const groups = [c1, c2, c3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["cauchy-riemann"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Cauchy\u2013Riemann & Harmonic" : "Cauchy\u2013Riemann & H\u00e0m \u0111i\u1ec1u h\u00f2a", L === "en" ? "Complex differentiability and harmonic conjugate pairs" : "\u0110i\u1ec1u ki\u1ec7n kh\u1ea3 vi ph\u1ee9c v\u00e0 m\u1ed1i li\u00ean h\u1ec7 v\u1edbi h\u00e0m \u0111i\u1ec1u h\u00f2a Laplace");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "\u2102 Geometry" : "S\u1ed1 ph\u1ee9c & Xoay",
      sub: "z = re^{i\u03b8}",
      formula: "e^{i\u03c0} + 1 = 0"
    });
    K.block(svg, "complex-plane", 102, 256, 140, 118, { label: "z = re^{i\u03b8}" });
    K.mathPill(svg, 172, 428, 208, "Scale & rotate", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Cauchy\u2013Riemann" : "H\u1ec7 C\u2013R",
      sub: "u_x=v_y, u_y=-v_x",
      formula: "\u2202f/\u2202z\u0304 = 0"
    });
    K.block(svg, "derivative-tangent", 410, 256, 140, 118, { label: "C\u2013R Eq" });
    K.mathPill(svg, 480, 428, 208, "Direction-free f'", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Conformal Map" : "\u00c1nh x\u1ea1 b\u1ea3o gi\u00e1c",
      sub: "B\u1ea3o to\u00e0n g\u00f3c",
      formula: "\u0394u = \u0394v = 0"
    });
    K.block(svg, "vector-field", 718, 256, 140, 118, { label: "Harmonic" });
    K.mathPill(svg, 788, 428, 208, "Fluid / Fields", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Holomorphic \u21d2 C^\u221e and analytic", { accent: "#10b981" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Hình học",
                  "en": "Geometry"
            },
            "desc": {
                  "vi": "Nhân với $f'(z_0)$ xoay và co giãn đều quanh $z_0$.",
                  "en": "Multiplying by $f'(z_0)$ acts as a local similarity transform."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "C–R",
                  "en": "C–R"
            },
            "desc": {
                  "vi": "Ràng buộc chặt đạo hàm riêng giữa phần thực $u$ và phần ảo $v$.",
                  "en": "Couples partial derivatives of real part $u$ and imaginary part $v$."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Bảo giác",
                  "en": "Conformal"
            },
            "desc": {
                  "vi": "Lưới đường mức $u=c$ và $v=d$ luôn cắt nhau vuông góc.",
                  "en": "Level curves $u=c$ and $v=d$ always intersect orthogonally."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["cauchy-laurent"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Cauchy Integral & Laurent" : "T\u00edch ph\u00e2n Cauchy & Laurent", L === "en" ? "Homotopy-invariant contours and Laurent expansions around poles" : "T\u00edch ph\u00e2n \u0111\u01b0\u1eddng b\u1ea5t bi\u1ebfn bi\u1ebfn d\u1ea1ng v\u00e0 khai tri\u1ec3n quanh \u0111i\u1ec3m k\u1ef3 d\u1ecb");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Cauchy Theorem" : "Bi\u00ean \u0111\u00f3ng",
      sub: "Co gi\u00e3n contour",
      formula: "\u222e f(z)dz = 0"
    });
    K.block(svg, "stokes-boundary", 102, 256, 140, 118, { label: "Contour" });
    K.mathPill(svg, 172, 428, 208, "Path independent", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Laurent Series" : "Khai tri\u1ec3n Laurent",
      sub: "C\u1ea3 l\u0169y th\u1eeba \u00e2m",
      formula: "\u2211 a\u2099 (z-z\u2080)\u207f"
    });
    K.block(svg, "taylor-series", 410, 256, 140, 118, { label: "Laurent" });
    K.mathPill(svg, 480, 428, 208, "a_{-1} = Res", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Poles & Liouville" : "C\u1ef1c & Liouville",
      sub: "Spire / Trench",
      formula: "Bounded \u21d2 Const"
    });
    K.block(svg, "complex-plane", 718, 256, 140, 118, { label: "Singularities" });
    K.mathPill(svg, 788, 428, 208, "FTA proof", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Taylor (analytic) vs Laurent (has negative powers)", { accent: "#2563eb" });
    const steps = [
      {
            "ch": "02",
            "title": {
                  "vi": "Biến dạng",
                  "en": "Deform"
            },
            "desc": {
                  "vi": "Co rút đường tích phân quanh các điểm kỳ dị mà không đổi kết quả.",
                  "en": "Deforms contours freely without crossing singularities."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Laurent",
                  "en": "Laurent"
            },
            "desc": {
                  "vi": "Phân tích phần chính (lũy thừa âm) quyết định hành vi sát cực.",
                  "en": "The principal part captures singular behavior."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Liouville",
                  "en": "Liouville"
            },
            "desc": {
                  "vi": "Không có hàm nguyên khác hằng nào bị chặn trên toàn $\\mathbb{C}$.",
                  "en": "No non-constant entire function stays bounded on $\\mathbb{C}$."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["residues"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Residue Theorem & Integrals" : "\u0110\u1ecbnh l\u00fd Th\u1eb7ng d\u01b0 & \u1ee8ng d\u1ee5ng", L === "en" ? "Closing contours in the upper half-plane to evaluate real integrals" : "D\u00f9ng \u0111\u01b0\u1eddng cong n\u1eeda tr\u00f2n tr\u00ean m\u1eb7t ph\u1eb3ng ph\u1ee9c \u0111\u1ec3 t\u00ednh t\u00edch ph\u00e2n th\u1ef1c");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Close Contour" : "Ch\u1ecdn contour",
      sub: "N\u1eeda \u0111\u01b0\u1eddng tr\u00f2n",
      formula: "[-R, R] \u222a C_R"
    });
    K.block(svg, "stokes-boundary", 102, 256, 140, 118, { label: "Contour" });
    K.mathPill(svg, 172, 428, 208, "Arc \u2192 0 as R\u2192\u221e", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Compute Res" : "T\u00ednh th\u1eb7ng d\u01b0",
      sub: "C\u1ef1c trong n\u1eeda tr\u00ean",
      formula: "2\u03c0i \u2211 Res"
    });
    K.block(svg, "complex-plane", 410, 256, 140, 118, { label: "Poles" });
    K.mathPill(svg, 480, 428, 208, "a_{-1} coeff", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Real Integral" : "K\u1ebft qu\u1ea3 th\u1ef1c",
      sub: "Suy r\u1ed9ng / Chu\u1ed7i",
      formula: "\u222b_{-\u221e}^\u221e f(x)dx"
    });
    K.block(svg, "integral-riemann", 718, 256, 140, 118, { label: "Result" });
    K.mathPill(svg, 788, 428, 208, "Exact closed form", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Simple pole: Res = lim (z - z\u2080) f(z)", { accent: "#7c3aed" });
    const steps = [
      {
            "ch": "03",
            "title": {
                  "vi": "Đóng vòng",
                  "en": "Close Loop"
            },
            "desc": {
                  "vi": "Mở rộng trục thực thành biên kín ở nửa mặt phẳng trên.",
                  "en": "Extends the real axis into a closed upper-plane contour."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Cộng thặng dư",
                  "en": "Sum Residues"
            },
            "desc": {
                  "vi": "Lọc các điểm cực nằm bên trong vòng kín và lấy hệ số $a_{-1}$.",
                  "en": "Finds enclosed poles and extracts their $a_{-1}$ residues."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Suy ra kết quả",
                  "en": "Evaluate"
            },
            "desc": {
                  "vi": "Cho $R \\to \\infty$, phần cung biến mất để lại đúng tích phân cần tính.",
                  "en": "As $R\\to\\infty$, the arc vanishes leaving the exact real integral."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.CourseExplorer.init({
    storageKey: "ca-math-explore-lang",
    brand: { vi: "Kh\u00e1m ph\u00e1 Gi\u1ea3i t\u00edch ph\u1ee9c", en: "Complex Analysis Explorer" },
    docTitle: { vi: "Kh\u00e1m ph\u00e1 Gi\u1ea3i t\u00edch ph\u1ee9c \u2014 Interactive Explorer", en: "Complex Analysis Explorer \u2014 Interactive Concept Map" },
    rootId: "overview"
  });
})();
