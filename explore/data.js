window.EXPLORE_CHAPTERS = {
  "01": {
    "vi": "Hàm chỉnh hình & Cauchy–Riemann",
    "en": "Holomorphic Functions & C–R"
  },
  "02": {
    "vi": "Tích phân Cauchy & Chuỗi Laurent",
    "en": "Cauchy Integral & Laurent"
  },
  "03": {
    "vi": "Thặng dư & Ánh xạ bảo giác",
    "en": "Residues & Conformal Maps"
  }
};

window.EXPLORE_NODES = {
  "overview": {
    "id": "overview",
    "level": 1,
    "parent": null,
    "scene": "overview",
    "children": [
      "cauchy-riemann",
      "cauchy-laurent",
      "residues"
    ],
    "rel": [],
    "chapters": [
      "01",
      "02",
      "03"
    ],
    "title": {
      "vi": "Bản đồ Giải tích phức",
      "en": "Complex Analysis Concept Map"
    },
    "lead": {
      "vi": "Từ phương trình Cauchy–Riemann và ánh xạ bảo giác đến công thức tích phân Cauchy và định lý thặng dư.",
      "en": "From Cauchy–Riemann equations to Cauchy's integral formula and the residue theorem."
    },
    "what": {
      "vi": "Khả vi phức (chỉnh hình) là điều kiện cực mạnh: khả vi 1 lần kéo theo khả vi vô hạn lần và khai triển được thành chuỗi lũy thừa.",
      "en": "Complex differentiability is extraordinarily rigid: once differentiable implies infinitely differentiable and analytic."
    },
    "how": {
      "vi": "Định lý thặng dư Cauchy biến tích phân đường thành tổng đại số: $$\\oint_\\gamma f(z)\\, dz = 2\\pi i \\sum_k \\operatorname{Res}(f, z_k)$$",
      "en": "Cauchy's residue theorem reduces contour integrals to algebra: $$\\oint_\\gamma f(z)\\, dz = 2\\pi i \\sum_k \\operatorname{Res}(f, z_k)$$"
    },
    "why": {
      "vi": "Công cụ đỉnh cao để tính tích phân thực khó, chứng minh Định lý cơ bản Đại số và phân tích mạch/sóng.",
      "en": "Evaluates tough real integrals, proves the FTA, and powers signal/fluid analysis."
    },
    "specs": [
      [
        {
          "vi": "C–R equations",
          "en": "C–R"
        },
        "$u_x = v_y,\\ u_y = -v_x$"
      ],
      [
        {
          "vi": "Định lý Liouville",
          "en": "Liouville"
        },
        "Nguyên hàm bị chặn ⇒ hằng số"
      ]
    ],
    "fact": {
      "vi": "Ánh xạ bảo giác $f'(z) \\ne 0$ bảo toàn tuyệt đối góc giao giữa các đường cong trên mặt phẳng phức.",
      "en": "Conformal maps ($f'(z)\\ne 0$) preserve angles between intersecting curves."
    }
  },
  "cauchy-riemann": {
    "id": "cauchy-riemann",
    "level": 2,
    "parent": "overview",
    "scene": "cauchy-riemann",
    "children": [],
    "rel": [
      "cauchy-laurent",
      "residues"
    ],
    "chapters": [
      "01"
    ],
    "title": {
      "vi": "Cauchy–Riemann & Hàm điều hòa",
      "en": "Cauchy–Riemann & Harmonic"
    },
    "lead": {
      "vi": "Đạo hàm phức phải không phụ thuộc hướng tiến về $z_0$ trên toàn mặt phẳng 2D.",
      "en": "The complex derivative must match along every approach direction in the 2D plane."
    },
    "what": {
      "vi": "Hai thành phần thực/ảo $u, v$ phải thỏa hệ Cauchy–Riemann và tự động là nghiệm phương trình Laplace $\\Delta u = 0$.",
      "en": "Real and imaginary parts obey Cauchy–Riemann and are automatically harmonic ($\\Delta u = 0$)."
    },
    "how": {
      "vi": "Hệ Cauchy–Riemann: $$\\frac{\\partial u}{\\partial x} = \\frac{\\partial v}{\\partial y},\\quad \\frac{\\partial u}{\\partial y} = -\\frac{\\partial v}{\\partial x}$$",
      "en": "Cauchy–Riemann equations: $$\\frac{\\partial u}{\\partial x} = \\frac{\\partial v}{\\partial y},\\quad \\frac{\\partial u}{\\partial y} = -\\frac{\\partial v}{\\partial x}$$"
    },
    "why": {
      "vi": "Cho phép giải bài toán tĩnh điện và dòng chảy thế 2D bằng biến đổi bảo giác.",
      "en": "Solves 2D electrostatics and potential flow via conformal mappings."
    },
    "specs": [
      [
        {
          "vi": "Hàm nguyên",
          "en": "Entire"
        },
        "Chỉnh hình trên toàn $\\mathbb{C}$ ($e^z, \\sin z$)"
      ],
      [
        {
          "vi": "Möbius",
          "en": "Möbius"
        },
        "$(az+b)/(cz+d)$ biến đường tròn thành tròn/thẳng"
      ]
    ],
    "fact": {
      "vi": "Cực trị của $|f(z)|$ (nguyên lý mô-đun cực đại) chỉ đạt trên biên miền.",
      "en": "By the Maximum Modulus Principle, non-constant $|f(z)|$ peaks only on the boundary."
    }
  },
  "cauchy-laurent": {
    "id": "cauchy-laurent",
    "level": 2,
    "parent": "overview",
    "scene": "cauchy-laurent",
    "children": [],
    "rel": [
      "cauchy-riemann",
      "residues"
    ],
    "chapters": [
      "02"
    ],
    "title": {
      "vi": "Tích phân Cauchy & Laurent",
      "en": "Cauchy Integral & Laurent"
    },
    "lead": {
      "vi": "Nếu miền đơn liên không chứa kỳ dị, tích phân đường vòng của hàm chỉnh hình luôn bằng 0.",
      "en": "On a simply connected domain without singularities, contour integrals vanish identically."
    },
    "what": {
      "vi": "Công thức Cauchy cho phép lấy giá trị và mọi đạo hàm $f^{(n)}(z_0)$ chỉ từ tích phân trên biên.",
      "en": "Cauchy's formula recovers $f(z_0)$ and every derivative from boundary values alone."
    },
    "how": {
      "vi": "Khai triển Laurent quanh điểm cô lập $z_0$: $$f(z) = \\sum_{n=-\\infty}^{\\infty} a_n (z - z_0)^n$$",
      "en": "Laurent series around $z_0$: $$f(z) = \\sum_{n=-\\infty}^{\\infty} a_n (z - z_0)^n$$"
    },
    "why": {
      "vi": "Phân loại điểm kỳ dị (khử được, cực bậc $m$, cốt yếu) và chứng minh Định lý Liouville / FTA.",
      "en": "Classifies singularities (removable, pole, essential) and proves Liouville / FTA."
    },
    "specs": [
      [
        {
          "vi": "Điểm cực bậc m",
          "en": "Pole order m"
        },
        "Có hữu hạn lũy thừa âm $a_{-1}\\dots a_{-m}$"
      ],
      [
        {
          "vi": "Hệ số thặng dư",
          "en": "Residue"
        },
        "Chính là hệ số $a_{-1}$"
      ]
    ],
    "fact": {
      "vi": "Định lý cơ bản của Đại số (mọi đa thức bậc $\\ge 1$ có nghiệm phức) suy ra trực tiếp từ Liouville.",
      "en": "The Fundamental Theorem of Algebra follows in 3 lines from Liouville's theorem."
    }
  },
  "residues": {
    "id": "residues",
    "level": 2,
    "parent": "overview",
    "scene": "residues",
    "children": [],
    "rel": [
      "cauchy-riemann",
      "cauchy-laurent"
    ],
    "chapters": [
      "03"
    ],
    "title": {
      "vi": "Định lý Thặng dư & Ứng dụng",
      "en": "Residue Theorem & Integrals"
    },
    "lead": {
      "vi": "Chỉ cần tìm hệ số $a_{-1}$ ở các điểm cực nửa mặt phẳng trên là giải xong tích phân suy rộng khó.",
      "en": "Summing residues in the upper half-plane unlocks improper real integrals effortlessly."
    },
    "what": {
      "vi": "Định lý thặng dư gộp toàn bộ đóng góp cục bộ quanh các cực nằm bên trong contour đóng.",
      "en": "The residue theorem collects local $a_{-1}$ contributions from every enclosed pole."
    },
    "how": {
      "vi": "Cực đơn $z_0$: $$\\operatorname{Res}(f, z_0) = \\lim_{z \\to z_0} (z - z_0) f(z)$$",
      "en": "Simple pole residue: $$\\operatorname{Res}(f, z_0) = \\lim_{z \\to z_0} (z - z_0) f(z)$$"
    },
    "why": {
      "vi": "Giải nhanh tích phân Fourier, biến đổi Laplace ngược (Bromwich) và tính tổng chuỗi số.",
      "en": "Computes Fourier integrals, inverse Laplace transforms, and infinite series."
    },
    "specs": [
      [
        {
          "vi": "Bổ đề Jordan",
          "en": "Jordan lemma"
        },
        "Cung tròn vô cực triệt tiêu với $e^{iaz}$"
      ],
      [
        {
          "vi": "Nguyên lý đối số",
          "en": "Argument"
        },
        "$N - P = \\frac{1}{2\\pi i}\\oint f'/f\\,dz$"
      ]
    ],
    "fact": {
      "vi": "Tích phân $\\int_{-\\infty}^{\\infty} \\frac{dx}{1+x^2} = \\pi$ đến ngay từ $2\\pi i \\cdot \\operatorname{Res}(i) = 2\\pi i \\cdot \\frac{1}{2i}$.",
      "en": "$\\int_{-\\infty}^{\\infty} \\frac{dx}{1+x^2} = 2\\pi i \\cdot \\frac{1}{2i} = \\pi$ drops out in one line."
    }
  }
};
