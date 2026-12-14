# Kế hoạch khoá Giải tích phức tự học

Kho: `nglelinh/complex-analysis-self-learning`. Trang: <https://complex-analysis-self-learning.pages.dev> (Cloudflare Pages, đăng nhập Mezon). Khoá học song ngữ Việt – Anh, trình độ toán đại học chặt chẽ. Tệp này là kế hoạch; nội dung bài giảng viết dần theo các đợt ở mục 9.

## 1. Mục tiêu và đối tượng

**Đối tượng.** Sinh viên năm thứ hai, thứ ba ngành Toán, Toán ứng dụng, Vật lý, và sinh viên kỹ thuật, khoa học dữ liệu muốn học giải tích phức một cách nghiêm túc. Trình độ tương đương môn Giải tích phức (Hàm biến phức) bậc cử nhân ngành Toán: mọi định lý quan trọng đều có chứng minh đầy đủ.

**Tài liệu chuẩn.** Bài giảng bám theo mạch của:

- L. V. Ahlfors, *Complex Analysis* (3rd ed.): phần chính lý thuyết (tô-pô, định lý Cauchy dạng tổng quát, ánh xạ bảo giác, hàm điều hoà, thác triển).
- E. M. Stein, R. Shakarchi, *Complex Analysis* (Princeton Lectures in Analysis II): cách trình bày gọn, ứng dụng Fourier, Gamma, Zeta, định lý số nguyên tố.
- J. B. Conway, *Functions of One Complex Variable I*: chứng minh chi tiết (định lý Runge, họ chuẩn tắc, Perron).
- W. Rudin, *Real and Complex Analysis*: các chương 10–16 cho phần chặt chẽ nâng cao (hàm điều hoà, thác triển, định lý Hadamard).
- T. Needham, *Visual Complex Analysis*: trực giác hình học cho Minh hoạ và reel.
- Bổ trợ: E. B. Saff, A. D. Snider, *Fundamentals of Complex Analysis with Applications to Engineering and Science*; J. W. Brown, R. V. Churchill, *Complex Variables and Applications* (bài tập tính toán, ứng dụng kỹ thuật); D. J. Newman (1980) cho chứng minh ngắn định lý số nguyên tố.

**Sau khoá học, người học có thể:**

- làm việc thành thạo với số phức, dạng cực, căn bậc $n$, nhánh của logarit và luỹ thừa phức;
- chứng minh và dùng phương trình Cauchy–Riemann, định lý Cauchy, công thức tích phân Cauchy và các hệ quả (Liouville, Morera, nguyên lý đồng nhất, mô-đun cực đại);
- khai triển Taylor, Laurent, phân loại kỳ dị và tính tích phân thực, tổng chuỗi bằng định lý thặng dư;
- đếm nghiệm bằng nguyên lý argument và Rouché, dùng bổ đề Schwarz;
- dựng ánh xạ bảo giác cụ thể (Möbius, hàm sơ cấp, Schwarz–Christoffel), hiểu chứng minh định lý ánh xạ Riemann và áp dụng vào dòng chảy, tĩnh điện, truyền nhiệt;
- giải bài toán Dirichlet bằng tích phân Poisson, dùng nguyên lý phản xạ Schwarz;
- hiểu thác triển giải tích, mặt Riemann, tích vô hạn, hàm Gamma, hàm Zeta;
- dùng giải tích phức trong biến đổi Laplace, Fourier, Z, tiêu chuẩn Nyquist và theo dõi chứng minh định lý số nguyên tố.

## 2. Kiến thức cần có

- Giải tích một và nhiều biến: giới hạn, chuỗi, hội tụ đều, đạo hàm riêng, tích phân đường và định lý Green (khoá `calculus-self-learning`, chương 01, 07–08, 10–11, 14–15).
- Đại số tuyến tính cơ bản: ma trận $2\times2$, định thức, trị riêng phức (khoá `linear-algebra-self-learning`, bài 00-02, chương 09).
- Ngôn ngữ chứng minh: lượng từ, phản chứng, quy nạp, $\varepsilon$–$\delta$.
- Tô-pô mêtric cơ bản (tập mở, compact, liên thông) được ôn lại trong Chương 01; người học khoá `topology-self-learning` có thể đọc nhanh chương này.
- Phương trình vi phân không bắt buộc, nhưng giúp ích cho Chương 11 và 14 (khoá `differential-equation-self-learning`).

## 3. Quy ước viết bài

Theo `course-self-learning-template` và các khoá Phương trình vi phân, Đại số tuyến tính, Giải tích. Quy ước riêng của môn ở `.cursor/rules/complex-analysis-lessons.mdc`; bài Lịch sử theo `.cursor/rules/history-lessons-rule.mdc`.

- **Tệp bài:** `contents/{vi,en}/chapterCC/_posts/YYYY-MM-DD-CC_LL_Ten_Bai.md`; chương `CC` và bài `LL` hai chữ số. Front matter: `layout: post`, `title`, `chapter: 'CC'`, `order: LL`, `lang`, `categories: [chapterCC]`, `lesson_type: required|optional`, `excerpt`.
- **Song ngữ:** mỗi bài có đủ bản `vi` và `en`, cùng `chapter` và `order`, cùng cấu trúc mục, cùng ví dụ và đáp số. Không đẩy một chương lên khi mới có một ngôn ngữ.
- **Cấu trúc một bài lõi:** mục tiêu (`textbook-objectives`), động lực ngắn, định nghĩa, định lý, chứng minh, ví dụ tính tay từng bước, Minh hoạ, video ngắn (nếu có), bài tập có đáp án trong `<details>`, tóm tắt.
- **Khối đóng khung:** `textbook-definition`, `textbook-theorem` (dùng cả cho bổ đề, mệnh đề, hệ quả), `textbook-lemma`, `textbook-proof` (tự kết thúc bằng ∎), `textbook-statement` cho giả thuyết, bài toán mở, nguyên lý, quy tắc cần nhớ (ví dụ `**Giả thuyết Riemann.**`). Mọi phát biểu người học cần nhớ hoặc trích dẫn đều phải nằm trong khối.
- **Đánh số mục:** `##`, `###` tự đánh số 1., 1.1; không gõ số tay, không kèm số bài.
- **Công thức:** trong khối HTML (như `<p>`) dùng `$...$`; trong đoạn markdown và bảng dùng `$$...$$`. Không dùng `|` trần: viết `\lvert z\rvert`, `\mid`. Ký hiệu thống nhất: $\mathbb{C}$, $\mathbb{D}$, $\mathbb{H}$, $\hat{\mathbb{C}}$, $\operatorname{Re} z$, $\operatorname{Im} z$, $\operatorname{Arg} z$, $\operatorname{Log} z$, $\operatorname{Res}(f,z_0)$.
- **Kiểm tra số liệu:** mọi ví dụ, giá trị tích phân, thặng dư, đáp số bài tập đều kiểm bằng SymPy (hoặc mpmath, NumPy cho số gần đúng) trước khi đăng.
- **Kiểm tra LaTeX:** theo skill `course-latex-check`; trước khi push chạy `python3 tools/check_latex.py --root . --quiet` và kiểm bản build (`--site`), phải 0 lỗi.
- **Ba bài cuối mỗi chương (kiểu khoá Phương trình vi phân):**
  1. **Thư viện Minh hoạ / Interactive Illustrations Gallery:** gom các Minh hoạ của chương, mỗi Minh hoạ có câu hỏi khám phá.
  2. **Lịch sử / History:** kể chuyện có bối cảnh cụ thể (thời gian, nơi chốn, nhân vật, mâu thuẫn), nêu rõ Nguồn gốc → Bài toán → Khó khăn.
  3. **Ứng dụng hiện đại / Modern Applications:** ứng dụng thật trong khoa học, kỹ thuật, dữ liệu, có ví dụ số kiểm chứng được.
- **Minh hoạ:** luôn gọi là "Minh hoạ" (EN: interactive), HTML tự chứa trong `interactives/chapterCC/`, nhúng bằng `{% include interactive-frame.html %}`; chữ trong Minh hoạ bằng tiếng Việt tự nhiên. Khi dùng lại trang từ `interactive_math`, chép vào kho này, Việt hoá và bỏ thư viện ngoài không cần thiết.
- **Reel Manim:** dọc 9:16, từ 3 phút trở lên, khoảng 80% thời lượng là hình động, mô phỏng; công thức chỉ hiện ngắn ở cuối. Phong cách glow-pen (`fx_glow.py`): chấm sáng, vệt sao chổi, chuyển động mượt, nền tối; cảnh 3D (mặt cầu Riemann, đồ thị $\lvert f\rvert$, mặt Riemann) theo phong cách núi gradient (`surface3d_mountain.py` trong skill `course-manim-voice`). Chỉ dùng `Text`, không `MathTex`. Đẩy bản im lặng trước, lưu lời dẫn trong `manim/reels/vo_scripts_<tên>.py` (6–10 đoạn, có mốc thời gian); lồng tiếng chỉ làm khi được yêu cầu.
- **Không thông tin cá nhân:** không tên tác giả, email, liên hệ hay bản quyền đứng tên; khoá trình bày như một khoá tự học / bài giảng.
- **Không dữ liệu sinh viên** trong kho.

## 4. Tổng quan 15 chương

| Chương | Tên | Bài lõi | Bài cuối chương | Tổng |
|---|---|---|---|---|
| 00 | Chuẩn bị: số phức và mặt phẳng phức | 5 | 3 | 8 |
| 01 | Tô-pô, giới hạn và liên tục trong mặt phẳng phức | 6 | 3 | 9 |
| 02 | Hàm chỉnh hình và phương trình Cauchy–Riemann | 6 | 3 | 9 |
| 03 | Các hàm sơ cấp và nhánh đa trị | 5 | 3 | 8 |
| 04 | Tích phân đường và định lý Cauchy | 6 | 3 | 9 |
| 05 | Công thức tích phân Cauchy và hệ quả | 6 | 3 | 9 |
| 06 | Chuỗi Laurent và điểm kỳ dị | 6 | 3 | 9 |
| 07 | Định lý thặng dư và tính tích phân | 7 | 3 | 10 |
| 08 | Nguyên lý argument và các định lý ánh xạ | 6 | 3 | 9 |
| 09 | Ánh xạ bảo giác và biến đổi Möbius | 6 | 3 | 9 |
| 10 | Định lý ánh xạ Riemann và ứng dụng vật lý | 6 | 3 | 9 |
| 11 | Hàm điều hoà và bài toán Dirichlet | 6 | 3 | 9 |
| 12 | Thác triển giải tích và mặt Riemann | 5 | 3 | 8 |
| 13 | Hàm nguyên, hàm phân hình, Gamma và Zeta | 6 | 3 | 9 |
| 14 | Ứng dụng: biến đổi tích phân, tín hiệu và số nguyên tố | 7 | 3 | 10 |
| | **Tổng** | **89** | **45** | **134** |

Mỗi chương có 5–7 bài lõi và đúng 3 bài cuối chương (Thư viện Minh hoạ, Lịch sử, Ứng dụng hiện đại), tổng 134 bài mỗi ngôn ngữ. Dạy một học kỳ: Chương 00–08 và Chương 09 (bài 1–4); Chương 10–14 là phần tự học mở rộng.

## 5. Kế hoạch từng chương

Quy ước: `CC-LL` là mã bài; ba bài cuối chương có `order` liền sau bài lõi cuối cùng.

### Chương 00. Chuẩn bị: số phức và mặt phẳng phức

*Preliminaries: Complex Numbers and the Complex Plane*

Trường số phức, dạng cực, công thức Euler và de Moivre, căn bậc n và hình học của phép toán trên mặt phẳng phức.

**Các bài lõi**

- **00-01 Trường số phức**. Dựng $\mathbb{C}$ như $\mathbb{R}^2$ với phép nhân mới; kiểm tra tiên đề trường, liên hợp, mô-đun, bất đẳng thức tam giác; vì sao $\mathbb{C}$ không có thứ tự tương thích.
- **00-02 Dạng cực, công thức Euler và de Moivre**. Viết $z=re^{i\theta}$, phân biệt $\arg z$ (đa trị) với $\operatorname{Arg} z\in(-\pi,\pi]$; nhân là quay và co giãn.
- **00-03 Căn bậc n và phương trình đa thức**. Tìm căn bậc $n$, căn của đơn vị, giải phương trình bậc hai hệ số phức; tổng các căn của đơn vị.
- **00-04 Hình học trên mặt phẳng phức**. Phương trình đường thẳng, đường tròn dạng phức; phép tịnh tiến, quay, vị tự, nghịch đảo $z\mapsto 1/\bar z$; tỉ số kép (giới thiệu).
- **00-05 Ôn giải tích thực dùng trong khoá** *(tùy chọn)*. Sup/inf, tính đầy đủ, hội tụ đều, tích phân Riemann trên đoạn và định lý Green: những công cụ sẽ dùng lại ở các chương sau (tùy chọn).

**Ba bài cuối chương**

- **00-06 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **00-07 Lịch sử**. Cardano, Bombelli và công thức nghiệm bậc ba (Bologna, thế kỷ XVI): căn bậc hai của số âm xuất hiện ngay cả khi nghiệm là số thực; Wessel, Argand, Gauss và biểu diễn hình học.
- **00-08 Ứng dụng hiện đại**. Biểu diễn phasor trong mạch điện, số phức trong đồ hoạ 2D và trạng thái lượng tử một qubit.

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `complex-rotation`: Nhân số phức là quay và co giãn: lưới điểm được nhân với $re^{i\theta}$ khi $\theta$ chạy, vệt sao chổi vẽ đường xoắn ốc.
- `roots-of-unity`: Căn bậc $n$ của đơn vị bung ra thành đa giác đều khi $n$ tăng; tổng các căn co về gốc.

**Minh hoạ**

- complex-analysis/complex_numbers_fundamentals.html (bài 1–3)

**Bài tập mẫu.** Cơ bản: viết $(1+i)^{10}$ dạng đại số; giải $z^3=8i$. Vận dụng: chứng minh $\lvert z+w\rvert^2+\lvert z-w\rvert^2=2\lvert z\rvert^2+2\lvert w\rvert^2$. Chứng minh: không có thứ tự toàn phần nào trên $\mathbb{C}$ tương thích với phép toán.

**Liên kết sang khoá khác.** Đại số tuyến tính: bài 00-02 (số phức và trường số), 09-05 (trị riêng phức). Phương trình vi phân: bài 00-04 (số phức và hàm mũ).

### Chương 01. Tô-pô, giới hạn và liên tục trong mặt phẳng phức

*Topology, Limits and Continuity in the Complex Plane*

Tập mở, compact, liên thông, dãy và chuỗi số phức, hàm phức liên tục, hội tụ đều và mặt cầu Riemann.

**Các bài lõi**

- **01-01 Tô-pô của mặt phẳng phức**. Tập mở, đóng, biên, bao đóng; compact và định lý Heine–Borel; liên thông, liên thông đường, miền.
- **01-02 Dãy và chuỗi số phức**. Tiêu chuẩn Cauchy, hội tụ tuyệt đối, tiêu chuẩn tỉ số và căn, đổi thứ tự số hạng.
- **01-03 Hàm phức, giới hạn và liên tục**. Giới hạn theo $\varepsilon$–$\delta$, liên tục đều trên tập compact; cách hình dung hàm $\mathbb{C}\to\mathbb{C}$ bằng tô màu miền và ảnh của lưới.
- **01-04 Hội tụ đều và chuỗi hàm**. Hội tụ đều, tiêu chuẩn Weierstrass M, giới hạn đều của hàm liên tục, hội tụ đều trên từng compact.
- **01-05 Mặt cầu Riemann và mặt phẳng mở rộng**. Phép chiếu nổi, khoảng cách dây cung, lân cận của $\infty$; đường thẳng là đường tròn qua $\infty$.
- **01-06 Đường cong và đường đi**. Đường cong trơn từng khúc, tham số hoá, độ dài, đường cong Jordan (phát biểu định lý Jordan, không chứng minh).

**Ba bài cuối chương**

- **01-07 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **01-08 Lịch sử**. Weierstrass ở Berlin và cuộc cách mạng về tính chặt chẽ: từ trực giác của Cauchy đến định nghĩa $\varepsilon$–$\delta$ và hội tụ đều; Riemann với mặt cầu và điểm vô cực.
- **01-09 Ứng dụng hiện đại**. Tô màu miền trong trực quan hoá dữ liệu khoa học, phép chiếu nổi trong bản đồ học và camera mắt cá.

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `domain-coloring`: Tô màu miền: mỗi điểm $w=f(z)$ được tô theo argument và mô-đun; xem $z^2$, $1/z$, $e^z$ biến đổi bánh xe màu.
- `stereographic-sphere`: Phép chiếu nổi: tia từ cực bắc quét mặt cầu, đường tròn trên mặt cầu thành đường tròn hoặc đường thẳng trên mặt phẳng.

**Minh hoạ**

- complex-analysis/complex_functions_visualization.html (bài 3)
- Xây mới: mặt cầu Riemann xoay được (bài 5)

**Bài tập mẫu.** Cơ bản: xác định tập $\{z: \lvert z-1\rvert<\lvert z+1\rvert\}$ có mở, liên thông không. Vận dụng: chuỗi $\sum z^n/n$ hội tụ ở đâu trên đường tròn đơn vị. Chứng minh: ảnh liên tục của tập compact là compact.

**Liên kết sang khoá khác.** Giải tích: chương 01 (giới hạn, liên tục), chương 07–08 (chuỗi, hội tụ đều). Tô-pô: các chương về không gian mêtric, compact và liên thông.

### Chương 02. Hàm chỉnh hình và phương trình Cauchy–Riemann

*Holomorphic Functions and the Cauchy–Riemann Equations*

Đạo hàm phức, phương trình Cauchy–Riemann, tính bảo giác của đạo hàm, hàm điều hoà liên hợp và chuỗi luỹ thừa.

**Các bài lõi**

- **02-01 Đạo hàm phức**. Định nghĩa, quy tắc tính, ví dụ $z^n$, phản ví dụ $\bar z$ và $\lvert z\rvert^2$ (khả vi tại đúng một điểm).
- **02-02 Phương trình Cauchy–Riemann**. Điều kiện cần; điều kiện đủ khi các đạo hàm riêng liên tục; dạng cực; toán tử $\partial/\partial z$, $\partial/\partial\bar z$.
- **02-03 Ý nghĩa hình học: tính bảo giác**. Đạo hàm $f'(z_0)\ne 0$ là phép quay–co giãn; Jacobian bằng $\lvert f'\rvert^2$; bảo toàn góc giữa hai đường cong.
- **02-04 Hàm điều hoà và liên hợp điều hoà**. Phần thực, phần ảo của hàm chỉnh hình là hàm điều hoà; dựng liên hợp điều hoà trên miền đơn liên (tích phân đường) và phản ví dụ $\log\lvert z\rvert$ trên vành khăn.
- **02-05 Chuỗi luỹ thừa**. Bán kính hội tụ (công thức Cauchy–Hadamard), chuỗi luỹ thừa chỉnh hình trong đĩa hội tụ, đạo hàm từng số hạng.
- **02-06 Khả vi thực và khả vi phức**. So sánh ma trận Jacobi tổng quát với ma trận dạng $\begin{pmatrix}a&-b\\ b&a\end{pmatrix}$; khi nào một ánh xạ $\mathbb{R}^2\to\mathbb{R}^2$ là chỉnh hình.

**Ba bài cuối chương**

- **02-07 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **02-08 Lịch sử**. d'Alembert và Euler với dòng chảy chất lỏng (thế kỷ XVIII), luận án của Riemann ở Göttingen năm 1851: hàm phức là ánh xạ hình học chứ không chỉ là biểu thức.
- **02-09 Ứng dụng hiện đại**. Thế phức trong khí động học, mạng nơ-ron có trọng số phức, đạo hàm Wirtinger trong tối ưu tín hiệu phức.

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `cauchy-riemann-grid`: Lưới vuông nhỏ qua hàm chỉnh hình vẫn là lưới vuông nhỏ (chỉ quay và co giãn), còn qua $z\mapsto\bar z+0.3z^2$ thì bị xô lệch.
- `radius-of-convergence`: Tổng riêng của chuỗi luỹ thừa bám sát hàm bên trong đĩa hội tụ và nổ tung bên ngoài, đĩa chạm đúng điểm kỳ dị gần nhất.

**Minh hoạ**

- complex-analysis/analytic_functions.html (bài 2–4)
- complex-analysis/power_series_laurent.html (bài 5)

**Bài tập mẫu.** Cơ bản: kiểm tra Cauchy–Riemann cho $e^x(\cos y+i\sin y)$. Vận dụng: tìm liên hợp điều hoà của $u=x^3-3xy^2$. Chứng minh: hàm chỉnh hình có mô-đun hằng trên miền là hàm hằng.

**Liên kết sang khoá khác.** Giải tích: chương 10–11 (đạo hàm riêng, ma trận Jacobi). Phương trình vi phân: chương 11 (phương trình Laplace).

### Chương 03. Các hàm sơ cấp và nhánh đa trị

*Elementary Functions and Branches*

Hàm mũ, lượng giác, hyperbolic, logarit phức, luỹ thừa phức, nhánh chính, lát cắt và điểm rẽ nhánh.

**Các bài lõi**

- **03-01 Hàm mũ phức**. Định nghĩa qua chuỗi luỹ thừa, $e^{z+w}=e^ze^w$, tuần hoàn $2\pi i$, ảnh của các dải ngang.
- **03-02 Hàm lượng giác và hyperbolic phức**. $\sin z$, $\cos z$ không bị chặn, không điểm, công thức liên hệ với $\sinh$, $\cosh$.
- **03-03 Logarit phức và nhánh chính**. $\log z$ đa trị, nhánh chính $\operatorname{Log} z=\ln\lvert z\rvert+i\operatorname{Arg} z$, lát cắt $(-\infty,0]$, khi nào $\operatorname{Log}(zw)\ne\operatorname{Log} z+\operatorname{Log} w$.
- **03-04 Luỹ thừa phức và điểm rẽ nhánh**. $z^\alpha=e^{\alpha\log z}$, giá trị của $i^i$, điểm rẽ nhánh, chọn lát cắt cho $\sqrt{z^2-1}$ và $\sqrt{z(1-z)}$.
- **03-05 Hàm lượng giác ngược và thực hành chọn nhánh**. Biểu diễn $\arcsin$, $\arctan$ qua logarit; quy tắc kiểm tra nhánh bằng SymPy và các lỗi thường gặp.

**Ba bài cuối chương**

- **03-06 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **03-07 Lịch sử**. Cuộc tranh luận Leibniz–Bernoulli về logarit của số âm và lời giải của Euler (1749): logarit có vô số giá trị.
- **03-08 Ứng dụng hiện đại**. Logarit phức trong xử lý pha (phase unwrapping) của radar SAR và MRI, luỹ thừa phức trong mô hình vật liệu bậc phân số.

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `exp-strip-map`: Hàm mũ cuộn các dải ngang thành mặt phẳng thủng: lưới chữ nhật biến thành tia và đường tròn, dải cao $2\pi$ phủ đúng một lần.
- `log-spiral-staircase`: Đi vòng quanh gốc, giá trị $\log z$ leo lên từng tầng $2\pi i$: mở đầu cho mặt Riemann.

**Minh hoạ**

- complex-analysis/complex_functions_visualization.html (bài 1–2)
- complex-analysis/riemann_surfaces.html (bài 3–4, chỉ phần nhánh)

**Bài tập mẫu.** Cơ bản: giải $e^z=-2$, $\cos z=3$. Vận dụng: tính mọi giá trị của $(1+i)^{i}$. Chứng minh: không tồn tại nhánh liên tục của $\log z$ trên $\mathbb{C}\setminus\{0\}$.

**Liên kết sang khoá khác.** Phương trình vi phân: chương 02 (nghiệm phức của phương trình đặc trưng), chương 03 (biến đổi Laplace).

### Chương 04. Tích phân đường và định lý Cauchy

*Contour Integrals and Cauchy's Theorem*

Tích phân đường phức, nguyên hàm, định lý Cauchy–Goursat, định lý Cauchy trên miền hình sao, chỉ số của đường cong và dạng đồng luân.

**Các bài lõi**

- **04-01 Tích phân đường phức**. Định nghĩa qua tham số hoá, tính độc lập với cách tham số, ước lượng $ML$, ví dụ $\oint z^n\,dz$.
- **04-02 Nguyên hàm và tính độc lập đường đi**. Hàm có nguyên hàm thì tích phân trên đường khép kín bằng 0; $1/z$ không có nguyên hàm trên $\mathbb{C}\setminus\{0\}$.
- **04-03 Định lý Goursat**. Chứng minh bằng chia nhỏ tam giác, không cần giả thiết $f'$ liên tục.
- **04-04 Định lý Cauchy trên miền hình sao**. Dựng nguyên hàm từ định lý Goursat; hệ quả cho đĩa và miền lồi.
- **04-05 Chỉ số của đường cong khép kín**. Định nghĩa $n(\gamma,a)=\frac{1}{2\pi i}\oint_\gamma\frac{dz}{z-a}$, nhận giá trị nguyên, hằng trên từng thành phần liên thông.
- **04-06 Dạng đồng luân và dạng tổng quát của định lý Cauchy**. Hai đường đồng luân cho cùng tích phân; miền đơn liên; phát biểu dạng chu trình (Dixon).

**Ba bài cuối chương**

- **04-07 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **04-08 Lịch sử**. Cauchy ở Paris (1814–1825) và bài báo về tích phân giữa các cận ảo; Goursat (1900) bỏ giả thiết đạo hàm liên tục.
- **04-09 Ứng dụng hiện đại**. Tích phân đường trong tính toán dòng chảy quanh cánh máy bay (định lý Kutta–Joukowski) và trong thuật toán tìm nghiệm đa thức theo chỉ số.

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `goursat-subdivision`: Tam giác chia bốn lần liên tiếp, tam giác 'xấu nhất' sáng lên và co về một điểm: cách Goursat ép tích phân về 0.
- `winding-number`: Một con kiến đi trên đường cong, kim chỉ hướng tới điểm $a$ quay và đếm số vòng; đổi vị trí $a$ để thấy chỉ số đổi theo miền.

**Minh hoạ**

- complex-analysis/contour_integration.html (bài 1, 5)
- Xây mới: kéo đường cong và điểm $a$ để tính chỉ số (bài 5)

**Bài tập mẫu.** Cơ bản: tính $\int_\gamma \bar z\,dz$ trên nửa đường tròn đơn vị. Vận dụng: ước lượng $\lvert\int_{C_R} \frac{dz}{z^2+1}\rvert$ khi $R\to\infty$. Chứng minh: chỉ số là số nguyên.

**Liên kết sang khoá khác.** Giải tích: chương 14–15 (tích phân đường, định lý Green). Tô-pô: đồng luân và nhóm cơ bản.

### Chương 05. Công thức tích phân Cauchy và hệ quả

*Cauchy's Integral Formula and Its Consequences*

Công thức tích phân Cauchy, chỉnh hình kéo theo giải tích, ước lượng Cauchy, Liouville, định lý cơ bản của đại số, Morera, nguyên lý đồng nhất và mô-đun cực đại.

**Các bài lõi**

- **05-01 Công thức tích phân Cauchy**. Chứng minh cho đĩa và cho chu trình; ví dụ tính tích phân bằng công thức.
- **05-02 Đạo hàm cấp cao và khai triển Taylor**. Hàm chỉnh hình khả vi vô hạn lần và bằng chuỗi Taylor của nó trên mọi đĩa nằm trong miền; ước lượng Cauchy.
- **05-03 Định lý Liouville và định lý cơ bản của đại số**. Hàm nguyên bị chặn là hằng; mọi đa thức bậc $n\ge1$ có đúng $n$ nghiệm phức.
- **05-04 Định lý Morera và giới hạn đều**. Điều kiện đủ để chỉnh hình; giới hạn đều trên compact của hàm chỉnh hình là chỉnh hình (Weierstrass), đạo hàm cũng hội tụ.
- **05-05 Không điểm cô lập và nguyên lý đồng nhất**. Cấp của không điểm, không điểm cô lập, hai hàm trùng nhau trên tập có điểm tụ thì trùng nhau trên cả miền.
- **05-06 Nguyên lý mô-đun cực đại**. Chứng minh bằng giá trị trung bình; nguyên lý mô-đun cực tiểu; ứng dụng ước lượng trên biên.

**Ba bài cuối chương**

- **05-07 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **05-08 Lịch sử**. Cauchy ở Turin năm 1831 viết công thức tích phân trong thời gian lưu vong; Liouville và cuộc tranh chấp về quyền tác giả; Gauss với bốn chứng minh định lý cơ bản của đại số.
- **05-09 Ứng dụng hiện đại**. Tính đạo hàm số chính xác bằng công thức Cauchy (complex-step, contour integral methods), ước lượng phổ ma trận bằng tích phân đường (phương pháp FEAST).

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `cauchy-formula-average`: Giá trị tại tâm hiện ra như trung bình có trọng số của các giá trị trên đường tròn: điểm sáng chạy quanh vòng tròn, tổng tích luỹ hội tụ về $f(z_0)$.
- `liouville-squeeze`: Đĩa bán kính $R$ phình ra, ước lượng Cauchy ép $\lvert f'(z_0)\rvert\le M/R$ về 0.

**Minh hoạ**

- complex-analysis/contour_integration.html (bài 1)
- Xây mới: đồ thị $\lvert f\rvert$ 3D chỉ có cực đại trên biên (bài 6)

**Bài tập mẫu.** Cơ bản: tính $\oint_{\lvert z\rvert=2}\frac{e^z}{(z-1)^3}dz$. Vận dụng: hàm nguyên thoả $\lvert f(z)\rvert\le A+B\lvert z\rvert^k$ là đa thức. Chứng minh: nếu $f$ nguyên và $\operatorname{Re} f$ bị chặn trên thì $f$ hằng.

**Liên kết sang khoá khác.** Đại số tuyến tính: định lý cơ bản của đại số và đa thức đặc trưng (chương 09).

### Chương 06. Chuỗi Laurent và điểm kỳ dị

*Laurent Series and Singularities*

Khai triển Laurent trên vành khăn, phân loại kỳ dị cô lập, định lý Riemann về kỳ dị bỏ được, Casorati–Weierstrass, kỳ dị tại vô cực và hàm phân hình.

**Các bài lõi**

- **06-01 Chuỗi Laurent**. Tồn tại và duy nhất của khai triển trên vành khăn; công thức hệ số; vùng hội tụ.
- **06-02 Phân loại kỳ dị cô lập**. Kỳ dị bỏ được, cực cấp $m$, kỳ dị cốt yếu; nhận biết qua chuỗi Laurent và qua giới hạn; định lý Riemann về kỳ dị bỏ được.
- **06-03 Định lý Casorati–Weierstrass**. Gần kỳ dị cốt yếu, ảnh trù mật trong $\mathbb{C}$; phát biểu định lý Picard lớn (chứng minh để Chương 12–13).
- **06-04 Kỳ dị tại vô cực**. Hàm nguyên có cực tại $\infty$ là đa thức; hàm phân hình trên mặt cầu Riemann là hàm hữu tỉ.
- **06-05 Tính khai triển Laurent trong thực hành**. Kỹ thuật dùng chuỗi hình học, nhân chia chuỗi, khai triển trên nhiều vành khăn khác nhau của cùng một hàm; kiểm tra bằng SymPy.
- **06-06 Hàm phân hình và phân thức đơn giản**. Phần chính tại cực, phân tích hàm hữu tỉ thành phân thức đơn giản bằng phần chính.

**Ba bài cuối chương**

- **06-07 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **06-08 Lịch sử**. Laurent (1843) và bài báo bị Viện Hàn lâm Paris xếp xó; Weierstrass đã có kết quả từ 1841 nhưng không công bố.
- **06-09 Ứng dụng hiện đại**. Phân tích cực và không điểm của hàm truyền trong điều khiển, xấp xỉ Padé trong mô phỏng số.

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `laurent-annuli`: Cùng một hàm $\frac{1}{z(z-1)}$ có ba khai triển trên ba vành khăn; vành khăn sáng lên lần lượt và chuỗi tương ứng hiện ra.
- `essential-singularity`: Phóng to quanh $0$ với $e^{1/z}$: màu quay cuồng, mọi màu xuất hiện vô số lần (Casorati–Weierstrass và Picard).

**Minh hoạ**

- complex-analysis/power_series_laurent.html (bài 1, 5)
- complex-analysis/complex_functions_visualization.html (bài 2–3, tô màu kỳ dị)

**Bài tập mẫu.** Cơ bản: khai triển $\frac{1}{z^2-3z+2}$ trên $1<\lvert z\rvert<2$. Vận dụng: phân loại kỳ dị của $\frac{\sin z}{z^3}$, $z\sin\frac1z$. Chứng minh: hàm nguyên đơn ánh là hàm bậc nhất.

**Liên kết sang khoá khác.** Giải tích: chương 08 (chuỗi luỹ thừa, Taylor). Phương trình vi phân: chương 06 (nghiệm chuỗi, điểm kỳ dị chính quy).

### Chương 07. Định lý thặng dư và tính tích phân

*The Residue Theorem and Evaluation of Integrals*

Định lý thặng dư, kỹ thuật tính thặng dư, tích phân lượng giác, tích phân suy rộng, bổ đề Jordan, giá trị chính, đường lỗ khóa và tính tổng chuỗi.

**Các bài lõi**

- **07-01 Định lý thặng dư**. Thặng dư là hệ số $a_{-1}$; chứng minh định lý từ định lý Cauchy và chuỗi Laurent.
- **07-02 Kỹ thuật tính thặng dư**. Cực đơn, cực cấp $m$, dạng $g/h$ với $h$ có không điểm đơn, thặng dư tại $\infty$; kiểm tra bằng SymPy.
- **07-03 Tích phân lượng giác**. $\int_0^{2\pi}R(\cos\theta,\sin\theta)\,d\theta$ bằng phép thế $z=e^{i\theta}$.
- **07-04 Tích phân suy rộng và bổ đề Jordan**. Tích phân hàm hữu tỉ trên $\mathbb{R}$; tích phân dạng Fourier $\int f(x)e^{iax}dx$ và bổ đề Jordan.
- **07-05 Giá trị chính Cauchy và cực trên trục thực**. Đường vòng lõm, bổ đề nửa thặng dư, ví dụ $\int_0^\infty\frac{\sin x}{x}dx=\frac\pi2$.
- **07-06 Tích phân có nhánh: đường lỗ khóa**. $\int_0^\infty\frac{x^{\alpha-1}}{1+x}dx$, $\int_0^\infty\frac{\ln x}{(1+x)^2}dx$ với lát cắt và đường lỗ khóa.
- **07-07 Tính tổng chuỗi bằng thặng dư**. Dùng $\pi\cot\pi z$ và $\pi/\sin\pi z$ để tính $\sum 1/n^2$, $\sum (-1)^n/n^2$ và tổng của hàm hữu tỉ.

**Ba bài cuối chương**

- **07-08 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **07-09 Lịch sử**. Cauchy đặt tên 'résidu' (1826) khi tìm cách tính hàng loạt tích phân xác định; Euler đã tính $\zeta(2)$ bằng con đường khác từ 1735.
- **07-10 Ứng dụng hiện đại**. Tính hàm truyền ngược trong điều khiển, tích phân Feynman trong vật lý hạt, tính xác suất bằng hàm đặc trưng.

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `semicircle-contour`: Nửa đường tròn lớn phình ra, phần cung tắt dần còn đoạn thẳng thực sáng lên: tích phân thực bằng $2\pi i$ nhân tổng thặng dư phía trên.
- `keyhole-contour`: Đường lỗ khóa ôm lát cắt, hai bờ lát cắt mang hai giá trị khác nhau của $z^{\alpha}$, hiệu của chúng cho ra tích phân cần tìm.

**Minh hoạ**

- complex-analysis/contour_integration.html (bài 1–6)
- complex-analysis/complex_integration_applications.html (bài 4)
- fourier-analysis/fourier_square_wave.html, fourier_sawtooth.html, fourier_triagle.html (bài 7: tổng chuỗi Fourier)

**Bài tập mẫu.** Cơ bản: $\int_0^{2\pi}\frac{d\theta}{2+\cos\theta}$. Vận dụng: $\int_{-\infty}^\infty\frac{\cos x}{x^2+1}dx$, $\int_0^\infty\frac{dx}{1+x^n}$. Chứng minh: $\sum_{n\ge1}\frac{1}{n^2}=\frac{\pi^2}{6}$ bằng thặng dư.

**Liên kết sang khoá khác.** Phương trình vi phân: chương 03 (biến đổi Laplace ngược), chương 08 (chuỗi Fourier). Giải tích: chương 05 (tích phân suy rộng).

### Chương 08. Nguyên lý argument và các định lý ánh xạ

*The Argument Principle and Mapping Theorems*

Nguyên lý argument, định lý Rouché, định lý ánh xạ mở, hàm ngược địa phương, định lý Hurwitz, bổ đề Schwarz và tự đẳng cấu của đĩa.

**Các bài lõi**

- **08-01 Nguyên lý argument**. $\frac{1}{2\pi i}\oint\frac{f'}{f}dz=Z-P$; diễn giải bằng chỉ số của đường cong ảnh.
- **08-02 Định lý Rouché**. Chứng minh và ứng dụng đếm nghiệm của đa thức, của $z=e^{z}+a$; chứng minh khác của định lý cơ bản của đại số.
- **08-03 Định lý ánh xạ mở và hàm ngược địa phương**. Hàm chỉnh hình khác hằng là ánh xạ mở; gần không điểm cấp $m$ của $f-w_0$, $f$ là ánh xạ $m$ tờ; định lý hàm ngược.
- **08-04 Định lý Hurwitz**. Không điểm của giới hạn đều; giới hạn đều của hàm đơn ánh là đơn ánh hoặc hằng.
- **08-05 Bổ đề Schwarz**. Chứng minh, trường hợp dấu bằng; mô tả mọi tự đẳng cấu của đĩa đơn vị.
- **08-06 Bổ đề Schwarz–Pick và mêtric hyperbolic** *(tùy chọn)*. Ánh xạ chỉnh hình của đĩa vào chính nó không làm tăng khoảng cách hyperbolic (tùy chọn).

**Ba bài cuối chương**

- **08-07 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **08-08 Lịch sử**. Rouché (1862) và bài toán đếm nghiệm; Schwarz và Carathéodory, bổ đề Schwarz trở thành công cụ trung tâm của hình học hàm.
- **08-09 Ứng dụng hiện đại**. Tiêu chuẩn ổn định Nyquist trong điều khiển, thuật toán tìm mọi nghiệm phức của hàm bằng đếm số vòng (Delves–Lyness).

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `argument-principle-dog`: Một người dắt chó đi quanh đường tròn: ảnh $f(\gamma)$ quấn quanh gốc đúng bằng số nghiệm bên trong; Rouché là 'dây xích đủ ngắn'.
- `schwarz-lemma-disc`: Đĩa đơn vị qua các ánh xạ của đĩa vào chính nó: điểm gốc giữ nguyên thì không điểm nào bị đẩy ra xa hơn.

**Minh hoạ**

- Xây mới: nhập đa thức, kéo bán kính đường tròn, đếm số vòng quấn của ảnh (bài 1–2)
- complex-analysis/conformal_mappings.html (bài 5, tự đẳng cấu của đĩa)

**Bài tập mẫu.** Cơ bản: số nghiệm của $z^5+3z^2+1$ trong $\lvert z\rvert<1$. Vận dụng: chứng minh $z e^{\lambda-z}=1$ ($\lambda>1$) có đúng một nghiệm trong đĩa đơn vị. Chứng minh: hàm chỉnh hình $f:\mathbb{D}\to\mathbb{D}$ có hai điểm bất động là đồng nhất.

**Liên kết sang khoá khác.** Phương trình vi phân: chương 05 (ổn định), chương 03 (hàm truyền).

### Chương 09. Ánh xạ bảo giác và biến đổi Möbius

*Conformal Maps and Möbius Transformations*

Ánh xạ bảo giác, biến đổi Möbius, tỉ số kép, đối xứng qua đường tròn, tự đẳng cấu của đĩa và nửa mặt phẳng, ánh xạ bởi hàm sơ cấp và Joukowski.

**Các bài lõi**

- **09-01 Ánh xạ bảo giác**. Định nghĩa, chỉnh hình với đạo hàm khác 0 thì bảo giác và ngược lại; ánh xạ song chỉnh hình.
- **09-02 Biến đổi Möbius**. Nhóm Möbius và ma trận $2\times2$; phân tích thành tịnh tiến, quay, vị tự, nghịch đảo; bảo toàn đường tròn suy rộng.
- **09-03 Tỉ số kép và đối xứng qua đường tròn**. Möbius được quyết định bởi ảnh của ba điểm; tỉ số kép bất biến; điểm đối xứng và nguyên lý đối xứng.
- **09-04 Tự đẳng cấu của đĩa, nửa mặt phẳng và mặt phẳng**. Biến đổi Cayley; mô tả $\operatorname{Aut}(\mathbb{D})$, $\operatorname{Aut}(\mathbb{H})$, $\operatorname{Aut}(\mathbb{C})$.
- **09-05 Ánh xạ bởi hàm sơ cấp**. $z^n$, $e^z$, $\operatorname{Log} z$, $\sin z$ trên dải và góc; ánh xạ Joukowski $z+1/z$ và biên dạng cánh.
- **09-06 Mô hình đĩa Poincaré** *(tùy chọn)*. Đường trắc địa, khoảng cách hyperbolic, Möbius là đẳng cự (tùy chọn).

**Ba bài cuối chương**

- **09-07 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **09-08 Lịch sử**. Möbius, Riemann và giấc mơ ánh xạ mọi miền lên đĩa; Joukowski ở Moskva (1906) và cánh máy bay đầu tiên được tính bằng giải tích phức.
- **09-09 Ứng dụng hiện đại**. Ánh xạ bảo giác trong xử lý ảnh y tế (làm phẳng bề mặt não), đồ hoạ máy tính (tham số hoá lưới) và hình học hyperbolic trong học biểu diễn đồ thị.

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `mobius-sphere`: Möbius là chuyển động của mặt cầu Riemann: quả cầu xoay và trượt, bóng chiếu xuống mặt phẳng là biến đổi Möbius (theo phong cách 'Möbius Transformations Revealed').
- `joukowski-airfoil`: Đường tròn lệch tâm qua ánh xạ Joukowski thành biên dạng cánh máy bay; dòng chảy quanh hình tròn thành dòng chảy quanh cánh.

**Minh hoạ**

- complex-analysis/conformal_mappings.html (bài 1–5)

**Bài tập mẫu.** Cơ bản: tìm Möbius đưa $0,1,\infty$ tới $1,i,-1$. Vận dụng: ánh xạ dải $0<\operatorname{Im} z<\pi$ lên đĩa đơn vị. Chứng minh: Möbius bảo toàn tỉ số kép.

**Liên kết sang khoá khác.** Hình học vi phân: đẳng cự và mêtric. Đại số tuyến tính: nhóm ma trận $2\times2$.

### Chương 10. Định lý ánh xạ Riemann và ứng dụng vật lý

*The Riemann Mapping Theorem and Physical Applications*

Họ chuẩn tắc, định lý Montel, chứng minh định lý ánh xạ Riemann, hành vi trên biên, công thức Schwarz–Christoffel và ứng dụng vào dòng chảy, tĩnh điện, truyền nhiệt.

**Các bài lõi**

- **10-01 Họ chuẩn tắc và định lý Montel**. Bị chặn đều trên compact kéo theo đồng liên tục (qua ước lượng Cauchy) và chuẩn tắc; định lý Arzelà–Ascoli.
- **10-02 Định lý ánh xạ Riemann**. Chứng minh đầy đủ: căn bậc hai trên miền đơn liên, bài toán cực trị $\lvert f'(z_0)\rvert$, dùng Montel và Hurwitz.
- **10-03 Hành vi trên biên**. Phát biểu định lý Carathéodory về thác triển lên biên Jordan; ví dụ miền có biên xấu.
- **10-04 Công thức Schwarz–Christoffel**. Ánh xạ nửa mặt phẳng lên đa giác; ví dụ hình chữ nhật, dải, tam giác; tính số bằng tích phân.
- **10-05 Thế phức và dòng chảy lý tưởng**. Dòng chảy không xoáy không nén, hàm dòng, dòng quanh trụ, định lý Blasius và Kutta–Joukowski.
- **10-06 Tĩnh điện và truyền nhiệt dừng**. Thế điện và nhiệt độ là hàm điều hoà; giải bài toán biên bằng ánh xạ bảo giác.

**Ba bài cuối chương**

- **10-07 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **10-08 Lịch sử**. Riemann phát biểu định lý (1851) với chứng minh dựa vào nguyên lý Dirichlet; Weierstrass chỉ ra lỗ hổng; Koebe và Carathéodory hoàn thiện đầu thế kỷ XX.
- **10-09 Ứng dụng hiện đại**. Sinh lưới bảo giác trong động lực học chất lưu tính toán, thiết kế ống dẫn sóng và tụ điện, thuật toán ánh xạ bảo giác số (circle packing).

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `riemann-mapping-flow`: Một miền hình dạng lạ co giãn dần thành đĩa tròn trong khi lưới tọa độ cực uốn theo, điểm $z_0$ giữ ở tâm.
- `potential-flow-cylinder`: Hạt chất lỏng chảy quanh trụ tròn và quanh cánh: đường dòng là đường mức của phần ảo thế phức, thêm xoáy để thấy lực nâng.

**Minh hoạ**

- complex-analysis/conformal_mappings.html (bài 4)
- complex-analysis/complex_integration_applications.html (bài 5–6)

**Bài tập mẫu.** Cơ bản: tìm thế phức của dòng đều quanh trụ bán kính $a$. Vận dụng: dùng Schwarz–Christoffel ánh xạ nửa mặt phẳng lên dải nửa vô hạn. Chứng minh: $\mathbb{C}$ không tương đương bảo giác với $\mathbb{D}$.

**Liên kết sang khoá khác.** Phương trình vi phân: chương 11 (phương trình Laplace và Poisson). Tô-pô: tính đơn liên.

### Chương 11. Hàm điều hoà và bài toán Dirichlet

*Harmonic Functions and the Dirichlet Problem*

Tính chất giá trị trung bình, nguyên lý cực đại, tích phân Poisson, bài toán Dirichlet trên đĩa, Harnack, nguyên lý phản xạ Schwarz, hàm điều hoà dưới, Perron và hàm Green.

**Các bài lõi**

- **11-01 Tính chất giá trị trung bình và nguyên lý cực đại**. Hàm điều hoà bằng trung bình trên đường tròn; nguyên lý cực đại mạnh và yếu; tính duy nhất nghiệm.
- **11-02 Tích phân Poisson và bài toán Dirichlet trên đĩa**. Nhân Poisson, chứng minh nghiệm liên tục lên biên, khai triển Fourier của nghiệm.
- **11-03 Bất đẳng thức Harnack và hội tụ**. Bất đẳng thức Harnack, nguyên lý Harnack cho dãy đơn điệu.
- **11-04 Nguyên lý phản xạ Schwarz**. Phản xạ hàm điều hoà và hàm chỉnh hình qua đoạn thẳng, qua cung tròn; ứng dụng thác triển.
- **11-05 Hàm điều hoà dưới và phương pháp Perron**. Hàm điều hoà dưới, phương pháp Perron, hàm rào và biên chính quy.
- **11-06 Hàm Green và ánh xạ bảo giác**. Hàm Green của miền, liên hệ với ánh xạ Riemann, công thức nghiệm bài toán Dirichlet trên miền đơn liên.

**Ba bài cuối chương**

- **11-07 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **11-08 Lịch sử**. Nguyên lý Dirichlet, phản bác của Weierstrass (1870) và lời giải của Schwarz, Poincaré (phương pháp quét), Perron (1923).
- **11-09 Ứng dụng hiện đại**. Phương pháp phần tử biên, chụp cắt lớp trở kháng điện (EIT), xử lý ảnh bằng nội suy điều hoà.

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `poisson-kernel-heat`: Giá trị biên tô màu trên đường tròn, nhiệt độ bên trong lan dần tới cân bằng; nhân Poisson nhọn dần khi điểm tiến ra biên.
- `schwarz-reflection`: Hàm chỉnh hình trên nửa đĩa được phản xạ qua trục thực như soi gương, ghép thành hàm trên cả đĩa.

**Minh hoạ**

- Xây mới: vẽ giá trị biên trên đường tròn và xem nghiệm Poisson bên trong (bài 2)
- Dùng lại Minh hoạ bài toán Laplace của khoá Phương trình vi phân (chương 11) nếu có

**Bài tập mẫu.** Cơ bản: giải bài toán Dirichlet trên đĩa với $u=\cos 3\theta$ trên biên. Vận dụng: tìm nhiệt độ dừng trong nửa mặt phẳng với biên bậc thang. Chứng minh: hàm điều hoà bị chặn trên $\mathbb{C}$ là hằng.

**Liên kết sang khoá khác.** Phương trình vi phân: chương 11 (bài 11_05 về giá trị trung bình, biên chính quy, phản xạ Schwarz) và chương 09 (phương trình truyền nhiệt).

### Chương 12. Thác triển giải tích và mặt Riemann

*Analytic Continuation and Riemann Surfaces*

Phần tử hàm, thác triển dọc đường, định lý đơn đạo, biên tự nhiên, mặt Riemann của căn và logarit, mặt Riemann trừu tượng.

**Các bài lõi**

- **12-01 Phần tử hàm và thác triển dọc đường**. Định nghĩa, tính duy nhất của thác triển, ví dụ $\sqrt z$ và $\log z$ dọc đường vòng.
- **12-02 Định lý đơn đạo**. Hai đường đồng luân cho cùng thác triển; hệ quả trên miền đơn liên.
- **12-03 Biên tự nhiên**. Chuỗi khoảng trống $\sum z^{2^n}$ không thác triển được qua đường tròn đơn vị.
- **12-04 Mặt Riemann của căn và logarit**. Dán các tờ dọc lát cắt; mặt Riemann của $\sqrt{z}$, $\log z$, $\sqrt{(z-a)(z-b)}$.
- **12-05 Mặt Riemann trừu tượng** *(tùy chọn)*. Bản đồ chỉnh hình, ví dụ mặt cầu Riemann và xuyến $\mathbb{C}/\Lambda$; hàm đại số và giống (giới thiệu, có phần tùy chọn).

**Ba bài cuối chương**

- **12-06 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **12-07 Lịch sử**. Riemann (1851, 1857) với các tờ giấy dán lại; Weyl, cuốn 'Die Idee der Riemannschen Fläche' (1913) xây dựng cơ sở chặt chẽ.
- **12-08 Ứng dụng hiện đại**. Mặt Riemann trong lý thuyết dây, đường cong elliptic trong mật mã, thác triển giải tích trong vật lý (biên độ tán xạ).

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `riemann-surface-sqrt`: Hai tờ của mặt Riemann $\sqrt z$ xoắn vào nhau trong 3D, một điểm đi hai vòng mới trở về chỗ cũ.
- `monodromy-paths`: Hai đường đi từ cùng một điểm vòng hai phía của điểm rẽ nhánh và tới cùng đích với hai giá trị khác nhau.

**Minh hoạ**

- complex-analysis/riemann_surfaces.html (bài 4–5)

**Bài tập mẫu.** Cơ bản: thác triển $\sum z^n$ ra ngoài đĩa đơn vị. Vận dụng: mô tả mặt Riemann của $\sqrt{z^3-z}$. Chứng minh: chuỗi $\sum z^{n!}$ có biên tự nhiên là đường tròn đơn vị.

**Liên kết sang khoá khác.** Tô-pô: không gian phủ, nhóm cơ bản. Hình học vi phân: đa tạp hai chiều.

### Chương 13. Hàm nguyên, hàm phân hình, Gamma và Zeta

*Entire and Meromorphic Functions, Gamma and Zeta*

Tích vô hạn, định lý phân tích Weierstrass, Mittag-Leffler, hàm Gamma, cấp của hàm nguyên và định lý Hadamard, hàm zeta Riemann.

**Các bài lõi**

- **13-01 Tích vô hạn**. Hội tụ của tích vô hạn, liên hệ với chuỗi logarit, tích vô hạn hàm chỉnh hình.
- **13-02 Định lý phân tích Weierstrass**. Thừa số sơ cấp, dựng hàm nguyên có không điểm cho trước; tích Euler của $\sin\pi z$.
- **13-03 Định lý Mittag-Leffler**. Dựng hàm phân hình có phần chính cho trước; khai triển $\pi\cot\pi z$ và $\pi^2/\sin^2\pi z$.
- **13-04 Hàm Gamma**. Định nghĩa tích phân, thác triển phân hình, công thức phản xạ, công thức nhân đôi, công thức Stirling.
- **13-05 Cấp của hàm nguyên và định lý Hadamard**. Cấp tăng trưởng, công thức Jensen, định lý phân tích Hadamard.
- **13-06 Hàm zeta Riemann**. Tích Euler, thác triển phân hình, phương trình hàm, không điểm tầm thường; giả thuyết Riemann.

**Ba bài cuối chương**

- **13-07 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **13-08 Lịch sử**. Euler giải bài toán Basel (1735) bằng tích vô hạn của $\sin$; Riemann với bài báo 8 trang năm 1859 về số nguyên tố mở ra giả thuyết Riemann.
- **13-09 Ứng dụng hiện đại**. Hàm Gamma trong thống kê (phân phối Gamma, Beta), hàm zeta trong vật lý (chính quy hoá zeta, hiệu ứng Casimir) và trong ma trận ngẫu nhiên.

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `sine-product`: Tích riêng $\pi z\prod(1-z^2/n^2)$ ôm dần đồ thị $\sin\pi z$, mỗi thừa số mới thêm một cặp nghiệm.
- `zeta-critical-line`: Đi dọc đường tới hạn $\operatorname{Re} s=\frac12$, ảnh $\zeta(s)$ vẽ đường xoắn đi qua gốc tại mỗi không điểm.

**Minh hoạ**

- Xây mới: tô màu miền của $\Gamma(s)$ và $\zeta(s)$, vẽ $\zeta(\frac12+it)$ (bài 4, 6)

**Bài tập mẫu.** Cơ bản: chứng minh $\prod(1-1/n^2)=1/2$. Vận dụng: tính $\Gamma(\frac12)$ bằng công thức phản xạ. Chứng minh: hàm nguyên cấp hữu hạn không có không điểm có dạng $e^{P(z)}$.

**Liên kết sang khoá khác.** Xác suất và Thống kê: hàm Gamma và phân phối Gamma. Phương trình vi phân: chương 06 (hàm đặc biệt).

### Chương 14. Ứng dụng: biến đổi tích phân, tín hiệu và số nguyên tố

*Applications: Integral Transforms, Signals and Primes*

Biến đổi Laplace ngược và tích phân Bromwich, biến đổi Fourier, biến đổi Z và ổn định, tiêu chuẩn Nyquist, phương pháp điểm yên ngựa, tín hiệu giải tích, Kramers–Kronig và định lý số nguyên tố.

**Các bài lõi**

- **14-01 Biến đổi Laplace ngược và tích phân Bromwich**. Công thức ngược, tính bằng thặng dư, ứng dụng giải phương trình vi phân và phương trình truyền nhiệt.
- **14-02 Biến đổi Fourier bằng tích phân đường**. Tính biến đổi Fourier bằng thặng dư, định lý Paley–Wiener (giới thiệu), Fourier của hàm Gauss.
- **14-03 Biến đổi Z và hệ rời rạc**. Biến đổi Z như chuỗi Laurent, miền hội tụ, hàm truyền, ổn định khi cực nằm trong đĩa đơn vị.
- **14-04 Tiêu chuẩn ổn định Nyquist**. Nguyên lý argument áp dụng cho hàm truyền vòng kín; giản đồ Nyquist và Bode.
- **14-05 Phương pháp điểm yên ngựa**. Đường dốc nhất, ước lượng tiệm cận tích phân, chứng minh công thức Stirling.
- **14-06 Tín hiệu giải tích và quan hệ Kramers–Kronig**. Biến đổi Hilbert, tín hiệu giải tích, tính nhân quả và quan hệ giữa phần thực, phần ảo của hàm đáp ứng.
- **14-07 Định lý số nguyên tố**. Chứng minh của Newman: $\zeta$ không có không điểm trên $\operatorname{Re} s=1$, định lý Tauber giải tích, suy ra $\pi(x)\sim x/\ln x$.

**Ba bài cuối chương**

- **14-08 Thư viện Minh hoạ**. Gom mọi Minh hoạ của chương, mỗi Minh hoạ kèm câu hỏi khám phá ngắn.
- **14-09 Lịch sử**. Heaviside và phép tính toán tử bị giới toán học nghi ngờ; Nyquist ở Bell Labs (1932); Hadamard và de la Vallée Poussin chứng minh định lý số nguyên tố (1896), Newman rút gọn (1980).
- **14-10 Ứng dụng hiện đại**. Xử lý âm thanh và viễn thông (FFT, bộ lọc số), điều khiển robot, mật mã và kiểm thử nguyên tố, ma trận ngẫu nhiên và không điểm zeta.

**Reel Manim đề xuất** (dọc 9:16, từ 3 phút trở lên, hình động là chính)

- `bromwich-contour`: Đường Bromwich thẳng đứng uốn sang trái ôm các cực, mỗi cực góp một dao động tắt dần vào nghiệm theo thời gian.
- `prime-counting`: Đồ thị bậc thang $\pi(x)$ chạy đua với $x/\ln x$ và $\operatorname{Li}(x)$; các không điểm của zeta cộng dồn thành 'sóng' sửa sai.

**Minh hoạ**

- complex-analysis/complex_integration_applications.html (bài 1–4)
- complex-analysis/complex_numbers_audio_fundamentals.html và complex_numbers_audio_advanced.html (bài 6)
- fourier-analysis/fourier_transform_lesson.html, fourier_series_vs_transform.html, fourier_mathematical_foundation.html (bài 2)
- fourier-analysis/fast_fourier_transform.html (bài 3)
- fourier-analysis/noise_cancellation_spectral_subtraction.html (Thư viện Minh hoạ)

**Bài tập mẫu.** Cơ bản: tìm Laplace ngược của $\frac{1}{(s+1)(s^2+4)}$ bằng thặng dư. Vận dụng: xét ổn định hệ có hàm truyền $\frac{K}{s(s+1)(s+2)}$ bằng Nyquist. Chứng minh: $\zeta(1+it)\ne0$.

**Liên kết sang khoá khác.** Phương trình vi phân: chương 03 (Laplace), chương 08–09 (Fourier, truyền nhiệt). Xử lý âm thanh: audio-processing-self-learning. Robotics: điều khiển và ổn định.

## 6. Minh hoạ có thể dùng lại từ `interactive_math`

Kho `nglelinh/interactive_math` (`~/teaching/interactive_math`) có 12 trang trong `complex-analysis/` và các trang Fourier trong `fourier-analysis/`. Khi dùng: chép vào `interactives/chapterCC/`, Việt hoá giao diện, kiểm tra công thức và bỏ các thư viện ngoài không cần thiết.

| Trang | Nội dung | Chương, bài dùng |
|---|---|---|
| `complex-analysis/complex_numbers_fundamentals.html` | Mặt phẳng Argand, phép toán, dạng cực | 00 (bài 1–3, Thư viện Minh hoạ) |
| `complex-analysis/complex_functions_visualization.html` | Tô màu miền, ảnh của lưới | 01 (bài 3), 03 (bài 1–2), 06 (kỳ dị) |
| `complex-analysis/analytic_functions.html` | Hàm giải tích, Cauchy–Riemann | 02 (bài 2–4) |
| `complex-analysis/power_series_laurent.html` | Chuỗi luỹ thừa, chuỗi Laurent | 02 (bài 5), 06 (bài 1, 5) |
| `complex-analysis/contour_integration.html` | Tích phân đường, thặng dư | 04 (bài 1, 5), 05 (bài 1), 07 (bài 1–6) |
| `complex-analysis/complex_integration_applications.html` | Ứng dụng kỹ thuật của tích phân phức | 07 (bài 4), 10 (bài 5–6), 14 (bài 1–4) |
| `complex-analysis/conformal_mappings.html` | Ánh xạ bảo giác, Möbius | 08 (bài 5), 09 (bài 1–5), 10 (bài 4) |
| `complex-analysis/riemann_surfaces.html` | Mặt Riemann | 03 (bài 3–4), 12 (bài 4–5) |
| `complex-analysis/complex_numbers_audio_fundamentals.html` | Số phức trong xử lý âm thanh, cơ bản | 00 (Ứng dụng hiện đại), 14 (bài 6) |
| `complex-analysis/complex_numbers_audio_advanced.html` | Số phức trong xử lý âm thanh, nâng cao | 14 (bài 6, Ứng dụng hiện đại) |
| `complex-analysis/complex_numbers_audio_processing_original.html` | Bản gốc gộp của hai trang trên (121 KB) | Chỉ tham khảo, không nhúng (trùng nội dung) |
| `complex-analysis/index.html` | Mục lục chủ đề | Không nhúng; dùng làm danh mục khi chép |
| `fourier-analysis/fourier_transform_lesson.html`, `fourier_series_vs_transform.html`, `fourier_mathematical_foundation.html` | Biến đổi Fourier | 14 (bài 2) |
| `fourier-analysis/fast_fourier_transform.html` | FFT | 14 (bài 3, Ứng dụng hiện đại) |
| `fourier-analysis/fourier_square_wave.html`, `fourier_sawtooth.html`, `fourier_triagle.html`, `fourier.html`, `fourier_enhanced.html` | Chuỗi Fourier các sóng cơ bản | 07 (bài 7: tổng chuỗi), 11 (bài 2: khai triển nghiệm Poisson) |
| `fourier-analysis/noise_cancellation_spectral_subtraction.html` | Khử nhiễu phổ | 14 (Thư viện Minh hoạ) |

**Minh hoạ cần xây mới** (ưu tiên): mặt cầu Riemann xoay được (01), chỉ số của đường cong kéo thả (04), đồ thị $\lvert f\rvert$ 3D và nguyên lý mô-đun cực đại (05), đếm nghiệm bằng nguyên lý argument (08), bài toán Dirichlet trên đĩa bằng tích phân Poisson (11), tô màu miền của $\Gamma$ và $\zeta$ (13).

## 7. Danh sách reel (30 reel, hai reel mỗi chương)

| Reel | Chương | Nội dung |
|---|---|---|
| `complex-rotation` | 00 | Nhân số phức là quay và co giãn: lưới điểm được nhân với $re^{i\theta}$ khi $\theta$ chạy, vệt sao chổi vẽ đường xoắn ốc. |
| `roots-of-unity` | 00 | Căn bậc $n$ của đơn vị bung ra thành đa giác đều khi $n$ tăng; tổng các căn co về gốc. |
| `domain-coloring` | 01 | Tô màu miền: mỗi điểm $w=f(z)$ được tô theo argument và mô-đun; xem $z^2$, $1/z$, $e^z$ biến đổi bánh xe màu. |
| `stereographic-sphere` | 01 | Phép chiếu nổi: tia từ cực bắc quét mặt cầu, đường tròn trên mặt cầu thành đường tròn hoặc đường thẳng trên mặt phẳng. |
| `cauchy-riemann-grid` | 02 | Lưới vuông nhỏ qua hàm chỉnh hình vẫn là lưới vuông nhỏ (chỉ quay và co giãn), còn qua $z\mapsto\bar z+0.3z^2$ thì bị xô lệch. |
| `radius-of-convergence` | 02 | Tổng riêng của chuỗi luỹ thừa bám sát hàm bên trong đĩa hội tụ và nổ tung bên ngoài, đĩa chạm đúng điểm kỳ dị gần nhất. |
| `exp-strip-map` | 03 | Hàm mũ cuộn các dải ngang thành mặt phẳng thủng: lưới chữ nhật biến thành tia và đường tròn, dải cao $2\pi$ phủ đúng một lần. |
| `log-spiral-staircase` | 03 | Đi vòng quanh gốc, giá trị $\log z$ leo lên từng tầng $2\pi i$: mở đầu cho mặt Riemann. |
| `goursat-subdivision` | 04 | Tam giác chia bốn lần liên tiếp, tam giác 'xấu nhất' sáng lên và co về một điểm: cách Goursat ép tích phân về 0. |
| `winding-number` | 04 | Một con kiến đi trên đường cong, kim chỉ hướng tới điểm $a$ quay và đếm số vòng; đổi vị trí $a$ để thấy chỉ số đổi theo miền. |
| `cauchy-formula-average` | 05 | Giá trị tại tâm hiện ra như trung bình có trọng số của các giá trị trên đường tròn: điểm sáng chạy quanh vòng tròn, tổng tích luỹ hội tụ về $f(z_0)$. |
| `liouville-squeeze` | 05 | Đĩa bán kính $R$ phình ra, ước lượng Cauchy ép $\lvert f'(z_0)\rvert\le M/R$ về 0. |
| `laurent-annuli` | 06 | Cùng một hàm $\frac{1}{z(z-1)}$ có ba khai triển trên ba vành khăn; vành khăn sáng lên lần lượt và chuỗi tương ứng hiện ra. |
| `essential-singularity` | 06 | Phóng to quanh $0$ với $e^{1/z}$: màu quay cuồng, mọi màu xuất hiện vô số lần (Casorati–Weierstrass và Picard). |
| `semicircle-contour` | 07 | Nửa đường tròn lớn phình ra, phần cung tắt dần còn đoạn thẳng thực sáng lên: tích phân thực bằng $2\pi i$ nhân tổng thặng dư phía trên. |
| `keyhole-contour` | 07 | Đường lỗ khóa ôm lát cắt, hai bờ lát cắt mang hai giá trị khác nhau của $z^{\alpha}$, hiệu của chúng cho ra tích phân cần tìm. |
| `argument-principle-dog` | 08 | Một người dắt chó đi quanh đường tròn: ảnh $f(\gamma)$ quấn quanh gốc đúng bằng số nghiệm bên trong; Rouché là 'dây xích đủ ngắn'. |
| `schwarz-lemma-disc` | 08 | Đĩa đơn vị qua các ánh xạ của đĩa vào chính nó: điểm gốc giữ nguyên thì không điểm nào bị đẩy ra xa hơn. |
| `mobius-sphere` | 09 | Möbius là chuyển động của mặt cầu Riemann: quả cầu xoay và trượt, bóng chiếu xuống mặt phẳng là biến đổi Möbius (theo phong cách 'Möbius Transformations Revealed'). |
| `joukowski-airfoil` | 09 | Đường tròn lệch tâm qua ánh xạ Joukowski thành biên dạng cánh máy bay; dòng chảy quanh hình tròn thành dòng chảy quanh cánh. |
| `riemann-mapping-flow` | 10 | Một miền hình dạng lạ co giãn dần thành đĩa tròn trong khi lưới tọa độ cực uốn theo, điểm $z_0$ giữ ở tâm. |
| `potential-flow-cylinder` | 10 | Hạt chất lỏng chảy quanh trụ tròn và quanh cánh: đường dòng là đường mức của phần ảo thế phức, thêm xoáy để thấy lực nâng. |
| `poisson-kernel-heat` | 11 | Giá trị biên tô màu trên đường tròn, nhiệt độ bên trong lan dần tới cân bằng; nhân Poisson nhọn dần khi điểm tiến ra biên. |
| `schwarz-reflection` | 11 | Hàm chỉnh hình trên nửa đĩa được phản xạ qua trục thực như soi gương, ghép thành hàm trên cả đĩa. |
| `riemann-surface-sqrt` | 12 | Hai tờ của mặt Riemann $\sqrt z$ xoắn vào nhau trong 3D, một điểm đi hai vòng mới trở về chỗ cũ. |
| `monodromy-paths` | 12 | Hai đường đi từ cùng một điểm vòng hai phía của điểm rẽ nhánh và tới cùng đích với hai giá trị khác nhau. |
| `sine-product` | 13 | Tích riêng $\pi z\prod(1-z^2/n^2)$ ôm dần đồ thị $\sin\pi z$, mỗi thừa số mới thêm một cặp nghiệm. |
| `zeta-critical-line` | 13 | Đi dọc đường tới hạn $\operatorname{Re} s=\frac12$, ảnh $\zeta(s)$ vẽ đường xoắn đi qua gốc tại mỗi không điểm. |
| `bromwich-contour` | 14 | Đường Bromwich thẳng đứng uốn sang trái ôm các cực, mỗi cực góp một dao động tắt dần vào nghiệm theo thời gian. |
| `prime-counting` | 14 | Đồ thị bậc thang $\pi(x)$ chạy đua với $x/\ln x$ và $\operatorname{Li}(x)$; các không điểm của zeta cộng dồn thành 'sóng' sửa sai. |

## 8. Liên kết sang các khoá khác

| Khoá | Chỗ liên quan trong Giải tích phức | Gợi ý liên kết |
|---|---|---|
| Giải tích (`calculus-self-learning`) | Chương 01, 02, 04, 05 | Giới hạn, chuỗi, hội tụ đều (chương 01, 07–08), ma trận Jacobi (10–11), tích phân đường và định lý Green (14–15) |
| Đại số tuyến tính (`linear-algebra-self-learning`) | Chương 00, 02, 05, 09 | Bài 00-02 (số phức và trường số), chương 09 (trị riêng phức, ma trận quay), nhóm ma trận $2\times2$ cho Möbius |
| Phương trình vi phân (`differential-equation-self-learning`) | Chương 03, 06, 07, 11, 14 | Bài 00-04 (số phức và hàm mũ), chương 03 (Laplace), 06 (nghiệm chuỗi, hàm đặc biệt), 08 (chuỗi Fourier phức), 11 (Laplace và Poisson, bài 11_05) |
| Tô-pô (`topology-self-learning`) | Chương 01, 04, 12 | Không gian mêtric, compact, liên thông; đồng luân, nhóm cơ bản, không gian phủ |
| Hình học vi phân (`differential-geometry-self-learning`) | Chương 09, 12 | Mêtric, đẳng cự, mặt hai chiều |
| Xác suất và Thống kê (`probability-and-statistics-self-learning`) | Chương 13 | Hàm Gamma, Beta, hàm đặc trưng |
| Xử lý âm thanh (`audio-processing-self-learning`) | Chương 14 | Biến đổi Fourier, biến đổi Z, bộ lọc số |

Sang kho khác dùng URL đầy đủ `https://<kho>.pages.dev/...`; trong cùng kho dùng `{{ site.baseurl }}/...`. Trước khi dẫn link phải mở bài đích kiểm tra nội dung.

## 9. Thứ tự xây dựng

Mỗi bài đi theo một vòng: (1) bài tiếng Việt, (2) Minh hoạ, (3) bài tập có đáp số đã kiểm bằng SymPy, (4) bản tiếng Anh, (5) reel im lặng và `vo_scripts`, (6) lồng tiếng khi được yêu cầu. Làm xong chương nào đẩy chương đó (không gom). Luôn `git pull` trước khi làm.

- **Đợt 0 (xong, 11/12/2026).** Cấu hình `_config.yml`, `_config.cloudflare.yml` (beacon Web Analytics dùng chung token của `math-lover` vì tài khoản đã chạm giới hạn 10 site), xoá phần mẫu của template, trang chủ, 15 trang chương (vi/en), `_data/course_parts.yml` năm phần, `PLAN.md`, quy ước riêng `.cursor/rules/complex-analysis-lessons.mdc` và `history-lessons-rule.mdc`.
- **Đợt 0b. Hạ tầng (cần giảng viên duyệt từng bước).** Tạo project Cloudflare Pages `complex-analysis-self-learning`; đặt repo secret `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`; đặt Pages secret `MEZON_CLIENT_ID`, `MEZON_CLIENT_SECRET`, `SESSION_SECRET` (mới); đăng ký callback `https://complex-analysis-self-learning.pages.dev/auth/callback` trên Mezon; thêm kho vào `~/teaching/_analytics/repos.txt`; khi có chỗ trống RUM thì tạo token riêng thay cho token dùng chung.
- **Đợt 1. Phần I — Nền tảng (Chương 00–03).** Dùng lại `complex_numbers_fundamentals`, `complex_functions_visualization`, `analytic_functions`, `power_series_laurent` (bài 02-05), một phần `riemann_surfaces`. Xây mới mặt cầu Riemann. Reel: `complex-rotation`, `roots-of-unity`, `domain-coloring`, `stereographic-sphere`, `cauchy-riemann-grid`, `radius-of-convergence`, `exp-strip-map`, `log-spiral-staircase`.
  - Tiến độ: Chương 00 xong (12/12/2026). Chương 01 xong (14/12/2026): 6 bài lõi, Thư viện Minh hoạ, Lịch sử, Ứng dụng hiện đại (vi, en); Minh hoạ tự xây `interactives/chapter01/topology_sphere.html` (7 thẻ: tập mở, chuỗi, tô màu miền, ảnh của lưới, hội tụ đều, mặt cầu Riemann, đường cong). Chương 02 xong (14/12/2026): 6 bài lõi (đạo hàm phức, Cauchy–Riemann, tính bảo giác, hàm điều hoà, chuỗi luỹ thừa, khả vi thực và khả vi phức), Thư viện Minh hoạ, Lịch sử, Ứng dụng hiện đại (vi, en); Minh hoạ tự xây `interactives/chapter02/holomorphic.html` (4 thẻ: hình vuông nhỏ, góc giữa hai đường, đường mức, bán kính hội tụ). Chương 03 xong (14/12/2026): 5 bài lõi (hàm mũ phức, hàm lượng giác và hyperbolic, logarit và nhánh chính, luỹ thừa phức và điểm rẽ nhánh, hàm lượng giác ngược và thực hành chọn nhánh), Thư viện Minh hoạ (03-06), Lịch sử (03-07), Ứng dụng hiện đại (03-08) (vi, en); Minh hoạ tự xây `interactives/chapter03/elementary.html` (4 thẻ: ảnh của lưới, nhánh và lát cắt, mặt Riemann của log, các tầng của zᵃ). Chương 04 xong (14/12/2026): 6 bài lõi (tích phân đường phức, nguyên hàm và tính độc lập đường đi, định lý Goursat, định lý Cauchy trên miền hình sao, chỉ số của đường cong, dạng đồng luân và dạng chu trình), Thư viện Minh hoạ (04-07), Lịch sử (04-08), Ứng dụng hiện đại (04-09) (vi, en); Minh hoạ tự xây `interactives/chapter04/contour.html` (4 thẻ: tích phân đường, chia tam giác Goursat, chỉ số, biến dạng đường cong). Chương 05 xong (14/12/2026): 6 bài lõi (công thức tích phân Cauchy và chứng minh dạng chu trình theo Dixon, đạo hàm cấp cao và chuỗi Taylor, Liouville và định lý cơ bản của đại số, Morera và giới hạn đều, không điểm cô lập và nguyên lý đồng nhất, nguyên lý mô-đun cực đại), Thư viện Minh hoạ (05-07), Lịch sử (05-08), Ứng dụng hiện đại (05-09) (vi, en); Minh hoạ tự xây `interactives/chapter05/cauchy.html` (5 thẻ: công thức Cauchy, chuỗi Taylor, ước lượng Cauchy, không điểm, mô-đun cực đại với đồ thị 3D của |f|). Reel của Chương 00–05 chưa làm.
- **Đợt 2. Chương 04–06** (định lý Cauchy, công thức tích phân, Laurent). Dùng lại `contour_integration`, `power_series_laurent`. Xây mới chỉ số đường cong và đồ thị $\lvert f\rvert$. Reel: `goursat-subdivision`, `winding-number`, `cauchy-formula-average`, `liouville-squeeze`, `laurent-annuli`, `essential-singularity`.
- **Đợt 3. Chương 07–08** (thặng dư, nguyên lý argument). Dùng lại `contour_integration`, `complex_integration_applications`, các trang chuỗi Fourier. Xây mới đếm nghiệm. Reel: `semicircle-contour`, `keyhole-contour`, `argument-principle-dog`, `schwarz-lemma-disc`.
- **Đợt 4. Phần III (Chương 09–11)** (bảo giác, ánh xạ Riemann, hàm điều hoà). Dùng lại `conformal_mappings`, `complex_integration_applications`. Xây mới Poisson trên đĩa. Reel: `mobius-sphere`, `joukowski-airfoil`, `riemann-mapping-flow`, `potential-flow-cylinder`, `poisson-kernel-heat`, `schwarz-reflection`.
- **Đợt 5. Phần IV–V (Chương 12–14)** (thác triển, Gamma, Zeta, ứng dụng). Dùng lại `riemann_surfaces`, các trang âm thanh và Fourier. Xây mới tô màu $\Gamma$, $\zeta$. Reel: `riemann-surface-sqrt`, `monodromy-paths`, `sine-product`, `zeta-critical-line`, `bromwich-contour`, `prime-counting`.

## 10. Câu hỏi còn mở

- Bài 00-05 (ôn giải tích thực), 08-06 (Schwarz–Pick), 09-06 (đĩa Poincaré) và phần hàm đại số của 12-05 để tùy chọn; có cần thêm bài tùy chọn về định lý Runge và định lý Picard (chứng minh đầy đủ) không?
- Bài Ứng dụng hiện đại của Chương 14 (vốn đã là chương ứng dụng) nên tập trung vào học máy và vật lý lượng tử để không trùng bảy bài lõi.

## 11. Tài liệu tham khảo

- L. V. Ahlfors, *Complex Analysis*, 3rd ed., McGraw-Hill, 1979.
- E. M. Stein, R. Shakarchi, *Complex Analysis*, Princeton University Press, 2003.
- J. B. Conway, *Functions of One Complex Variable I*, 2nd ed., Springer, 1978.
- W. Rudin, *Real and Complex Analysis*, 3rd ed., McGraw-Hill, 1987.
- T. Needham, *Visual Complex Analysis*, 25th anniversary ed., Oxford University Press, 2023.
- E. B. Saff, A. D. Snider, *Fundamentals of Complex Analysis with Applications to Engineering and Science*, 3rd ed., Pearson, 2003.
- J. W. Brown, R. V. Churchill, *Complex Variables and Applications*, 9th ed., McGraw-Hill, 2014.
- D. J. Newman, "Simple analytic proof of the prime number theorem", *Amer. Math. Monthly* 87 (1980), 693–696.
