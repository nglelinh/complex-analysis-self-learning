# Giải tích phức tự học / Complex Analysis Self-Learning

Khoá tự học Giải tích phức song ngữ Việt – Anh, trình độ toán đại học chặt chẽ (theo mạch Ahlfors và Stein–Shakarchi).
Trang khoá học: <https://complex-analysis-self-learning.pages.dev>

## Nội dung

15 chương (`00`–`14`) chia năm phần:

| Phần | Chương | Chủ đề |
|---|---|---|
| I — Nền tảng | 00–03 | Số phức, tô-pô mặt phẳng phức, hàm chỉnh hình và Cauchy–Riemann, hàm sơ cấp và nhánh |
| II — Lý thuyết Cauchy | 04–08 | Định lý Cauchy, công thức tích phân Cauchy, chuỗi Laurent, thặng dư, nguyên lý argument |
| III — Hình học và hàm điều hoà | 09–11 | Ánh xạ bảo giác, Möbius, định lý ánh xạ Riemann, bài toán Dirichlet |
| IV — Nâng cao | 12–13 | Thác triển giải tích, mặt Riemann, Weierstrass, Mittag-Leffler, Gamma, Zeta |
| V — Ứng dụng | 14 | Laplace, Fourier, Z, Nyquist, tín hiệu giải tích, định lý số nguyên tố |

Mỗi chương có 5–7 bài lõi và ba bài cuối chương: Thư viện Minh hoạ, Lịch sử, Ứng dụng hiện đại.
Kế hoạch chi tiết: [`PLAN.md`](PLAN.md). Hướng dẫn cho người viết và agent: [`AGENTS.md`](AGENTS.md).

## Chạy thử

```bash
bundle install
bundle exec jekyll build -d /tmp/complex-analysis-self-learning-site
bundle exec jekyll serve --port 4002        # cổng 4000/4001 để dành cho việc khác
python3 tools/check_latex.py --root . --quiet
```

## Triển khai

Mỗi lần push lên `main`, workflow `.github/workflows/cloudflare-pages.yml` build (cấu hình `_config.yml,_config.cloudflare.yml`),
kiểm tra LaTeX, kích thước tệp, hàm đăng nhập rồi deploy lên Cloudflare Pages khi có secret `CLOUDFLARE_API_TOKEN`
và `CLOUDFLARE_ACCOUNT_ID`. Đăng nhập Mezon: xem [`MEZON_LOGIN.md`](MEZON_LOGIN.md).

## Cấu trúc

```
_config.yml, _config.cloudflare.yml   tên khoá, đường dẫn, chuỗi giao diện vi/en, Mezon
_data/course_parts.yml                năm phần trên thanh bên
contents/{vi,en}/chapterCC/           index.html + _posts/ (bài học)
interactives/chapterCC/               Minh hoạ HTML tự chứa
manim/reels/                          mã nguồn reel; video nén ở public/videos/reels/
functions/                            hàm Cloudflare Pages cho đăng nhập Mezon
tools/check_latex.py                  kiểm tra LaTeX
```

## Giấy phép

MIT, xem `LICENSE.md`. Bố cục gốc dựa trên Lanyon/Poole và site của nhóm convex-optimization-for-all.
