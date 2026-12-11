---
layout: post
title: introduction
order: 1
chapter: home
---

# Giải tích phức tự học: khi đạo hàm theo một biến phức thay đổi tất cả

Chỉ cần đòi hỏi một hàm khả vi theo biến phức thay vì biến thực, ta nhận được một thế giới cứng cáp đến bất ngờ: hàm khả vi một lần thì khả vi vô hạn lần, giá trị bên trong một đường tròn được quyết định hoàn toàn bởi giá trị trên đường tròn, và một hàm nguyên bị chặn buộc phải là hằng. Từ đó, những tích phân thực khó như $$\int_{-\infty}^{\infty} \frac{\cos x}{1+x^2}\,dx = \frac{\pi}{e}$$ được tính trong vài dòng, các bài toán dòng chảy, tĩnh điện, truyền nhiệt được giải bằng ánh xạ bảo giác, và sự phân bố của các số nguyên tố được đọc ra từ không điểm của hàm zeta.

**Giải tích phức** nghiên cứu các **hàm chỉnh hình**: hàm $$f:\Omega\subset\mathbb{C}\to\mathbb{C}$$ có đạo hàm phức tại mọi điểm của một miền. Khoá học trình bày môn này ở trình độ toán đại học chặt chẽ, theo mạch của Ahlfors và Stein–Shakarchi, với trực giác hình học kiểu Needham.

<div class="content-box insight-box textbook-block" markdown="1">

**Mạch thống nhất của khoá học.** Gần như mọi kết quả đều quay về định lý Cauchy và công thức tích phân Cauchy:

$$f(z_0) = \frac{1}{2\pi i}\oint_{\gamma} \frac{f(z)}{z-z_0}\,dz.$$

Từ công thức này suy ra khai triển Taylor và Laurent, định lý thặng dư, nguyên lý argument, nguyên lý mô-đun cực đại và cả chứng minh định lý ánh xạ Riemann.

</div>

## Năm phần của khoá học

Khoá học gồm **15 chương (Chương 00–14)**, mỗi chương có 5–7 bài lõi và ba bài cuối chương, tổng cộng khoảng **134 bài** cho mỗi ngôn ngữ:

1. **Phần I · Chương 00–03 — Nền tảng:** số phức, tô-pô của mặt phẳng phức, hàm chỉnh hình, phương trình Cauchy–Riemann, hàm sơ cấp và nhánh đa trị.
2. **Phần II · Chương 04–08 — Lý thuyết Cauchy:** tích phân đường, định lý Cauchy, công thức tích phân Cauchy, chuỗi Laurent, định lý thặng dư, nguyên lý argument và Rouché.
3. **Phần III · Chương 09–11 — Hình học và hàm điều hoà:** ánh xạ bảo giác, biến đổi Möbius, định lý ánh xạ Riemann, Schwarz–Christoffel, bài toán Dirichlet và nguyên lý phản xạ.
4. **Phần IV · Chương 12–13 — Nâng cao:** thác triển giải tích, mặt Riemann, tích vô hạn, hàm Gamma và hàm Zeta.
5. **Phần V · Chương 14 — Ứng dụng:** biến đổi Laplace, Fourier, Z, tiêu chuẩn ổn định Nyquist, tín hiệu giải tích và định lý số nguyên tố.

## Mỗi chương có gì

- **Bài lõi** với định nghĩa, định lý và chứng minh đầy đủ trong các khối đóng khung, ví dụ tính tay từng bước (số liệu kiểm bằng SymPy), bài tập có đáp án.
- **Minh hoạ tương tác** để kéo thả điểm, đường cong và xem ảnh của hàm phức thay đổi trực tiếp.
- **Video ngắn** dạng dọc, hình động là chính.
- **Ba bài cuối chương:** *Thư viện Minh hoạ* (gom mọi Minh hoạ của chương), *Lịch sử* (câu chuyện các ý tưởng ra đời từ bài toán nào) và *Ứng dụng hiện đại* (giải tích phức trong khoa học và kỹ thuật ngày nay).

## Kiến thức cần có

Giải tích một và nhiều biến (giới hạn, chuỗi, đạo hàm riêng, tích phân đường, định lý Green), đại số tuyến tính cơ bản và làm quen với ngôn ngữ chứng minh. Các khái niệm tô-pô cần dùng được ôn lại trong Chương 01.

## Cách học

1. Đi theo thứ tự Chương 00 → 08: đây là phần lõi của một học kỳ Giải tích phức.
2. Với mỗi định lý, đọc phát biểu, thử tự chứng minh rồi mới mở chứng minh.
3. Làm bài tập trước khi xem đáp án; dùng Minh hoạ để kiểm tra trực giác.
4. Chương 09–14 có thể học theo nhu cầu: hình học và vật lý (09–11), lý thuyết hàm và số học (12–13), kỹ thuật và tín hiệu (14).

*English summary: **Complex Analysis Self-Learning** is a rigorous undergraduate course in 15 chapters (00–14) following Ahlfors and Stein–Shakarchi: holomorphic functions, Cauchy's theorem and integral formula, Laurent series and residues, the argument principle, conformal maps and the Riemann mapping theorem, harmonic functions, analytic continuation, Gamma and Zeta, and applications to integral transforms, signals and the prime number theorem. Every chapter ends with an Interactive Illustrations Gallery, a History lesson and a Modern Applications lesson.*
