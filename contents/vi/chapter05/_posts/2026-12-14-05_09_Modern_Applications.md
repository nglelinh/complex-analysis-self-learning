---
layout: post
title: "Ứng dụng hiện đại"
chapter: '05'
order: 9
lang: vi
categories:
- chapter05
lesson_type: optional
excerpt: "Đạo hàm số chính xác tới sai số làm tròn bằng bước phức (complex-step); đạo hàm cấp cao bằng quy tắc hình thang trên công thức Cauchy; đếm và tìm trị riêng của ma trận trong một vùng bằng tích phân đường của giải thức (phương pháp FEAST)."
---

Công thức tích phân Cauchy nói rằng giá trị và đạo hàm của hàm chỉnh hình được quyết định bởi giá trị trên một đường cong. Trong tính toán số, điều này biến thành một lợi thế lớn: thay vì lấy hiệu hai số gần nhau (mất chữ số), ta lấy trung bình các giá trị trên một đường tròn (ổn định). Bài này trình bày ba thuật toán dùng thật trong kỹ thuật và tính toán khoa học.

## Ba ứng dụng

<div class="textbook-statement" markdown="1">
**Tóm lược.**

1. **Đạo hàm bước phức:** với $$f$$ thực trên trục thực và chỉnh hình gần đó, $$f'(x)\approx\operatorname{Im} f(x+ih)/h$$ với sai số $$O(h^2)$$ và không có phép trừ, nên chọn được $$h=10^{-20}$$.
2. **Đạo hàm cấp cao:** quy tắc hình thang trên công thức $$f^{(n)}(a)=\frac{n!}{2\pi i}\oint\frac{f(w)}{(w-a)^{n+1}}dw$$ hội tụ theo cấp số nhân với số điểm.
3. **Trị riêng trong một vùng:** $$P=\frac1{2\pi i}\oint_\Gamma(zI-A)^{-1}dz$$ là phép chiếu lên không gian riêng ứng với các trị riêng bên trong $$\Gamma$$, và $$\operatorname{tr}P$$ đếm số trị riêng đó.
</div>

## Đạo hàm bước phức

Công thức sai phân tiến $$\frac{f(x+h)-f(x)}{h}$$ có sai số cắt cụt cỡ $$h$$, nhưng khi $$h$$ nhỏ, $$f(x+h)$$ và $$f(x)$$ gần bằng nhau và phép trừ làm mất chữ số: sai số làm tròn cỡ $$\varepsilon/h$$ với $$\varepsilon\approx10^{-16}$$. Tốt nhất chỉ đạt khoảng 8 chữ số đúng.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Đạo hàm bước phức).** Cho $$f$$ chỉnh hình trên một lân cận của $$x\in\mathbb{R}$$ và nhận giá trị thực trên trục thực. Khi đó

$$
f'(x)=\frac{\operatorname{Im} f(x+ih)}{h}+O(h^2)\qquad(h\to0,\ h>0).
$$

</div>

<div class="textbook-proof" markdown="1">
Theo bài 05-02, $$f(x+ih)=f(x)+ihf'(x)-\frac{h^2}2f''(x)-\frac{ih^3}6f'''(x)+\cdots$$ với các hệ số $$f^{(n)}(x)$$ thực (đạo hàm của hàm thực trên trục thực). Lấy phần ảo: $$\operatorname{Im} f(x+ih)=hf'(x)-\frac{h^3}{6}f'''(x)+O(h^5)$$.
</div>

Không có phép trừ hai số gần nhau, nên $$h$$ có thể nhỏ tuỳ ý. Phương pháp do Lyness và Moler đề xuất năm 1967, được Squire và Trapp phổ biến năm 1998, và ngày nay dùng trong tối ưu hình dạng cánh máy bay, mô phỏng kết cấu và kiểm tra mã đạo hàm tự động.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $$f(x)=\dfrac{e^x}{\sqrt{\sin^3x+\cos^3x}}$$ tại $$x=1{,}5$$ (ví dụ của Squire và Trapp), đạo hàm chính xác là $$f'(1{,}5)=4{,}05342789389862\ldots$$ Tính trong số thực dấu phẩy động 64 bit:

| Công thức | $$h$$ | Sai số tương đối |
|---|---|---|
| sai phân tiến | $$10^{-4}$$ | $$1{,}2\cdot10^{-4}$$ |
| sai phân tiến | $$10^{-8}$$ | $$2{,}6\cdot10^{-9}$$ |
| sai phân tiến | $$10^{-12}$$ | $$5{,}4\cdot10^{-5}$$ |
| sai phân trung tâm | $$10^{-4}$$ | $$1{,}3\cdot10^{-8}$$ |
| bước phức | $$10^{-8}$$ | $$2{,}2\cdot10^{-16}$$ |
| bước phức | $$10^{-20}$$ | $$0$$ (đúng mọi chữ số) |

Với sai phân tiến, giảm $$h$$ từ $$10^{-8}$$ xuống $$10^{-12}$$ làm kết quả tệ đi, vì phép trừ. Bước phức không có giới hạn đó.
</div>

<details markdown="1">
<summary>Mã kiểm tra (Python)</summary>

<pre><code>import cmath
f = lambda x: cmath.exp(x) / cmath.sqrt(cmath.sin(x)**3 + cmath.cos(x)**3)
print(f(complex(1.5, 1e-20)).imag / 1e-20)   # 4.053427893898621
print(((f(1.5 + 1e-8) - f(1.5)) / 1e-8).real) # 4.053427904437967
</code></pre>

</details>

## Đạo hàm cấp cao bằng quy tắc hình thang

Với đạo hàm cấp $$n$$, sai phân càng tệ hơn: sai số làm tròn cỡ $$\varepsilon/h^n$$. Công thức Cauchy trên $$C(a,r)$$, tham số hoá $$w=a+re^{i\theta}$$, cho

$$
f^{(n)}(a)=\frac{n!}{2\pi r^n}\int_0^{2\pi}f(a+re^{i\theta})e^{-in\theta}\,d\theta\approx\frac{n!}{N r^n}\sum_{k=0}^{N-1}f\big(a+r\omega^k\big)\omega^{-kn},\qquad\omega=e^{2\pi i/N}.
$$

Đây là một biến đổi Fourier rời rạc của các giá trị trên đường tròn. Với hàm tuần hoàn trơn, quy tắc hình thang hội tụ theo cấp số nhân: sai số giảm như $$(r/\rho)^N$$ với $$\rho$$ là khoảng cách tới điểm kỳ dị gần nhất (bài 05-02 giải thích vì sao: phần sai số là các hệ số Taylor bậc $$n+N,n+2N,\dots$$, bị chặn bởi ước lượng Cauchy).

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tính $$f^{(10)}(0)$$ với $$f=e^z$$ (đáp số $$1$$), $$r=1$$:

- $$N=8$$: kết quả $$\approx1{,}8\cdot10^6$$, sai hoàn toàn. Với $$N\le n$$, số hạng $$c_{n-N}$$ "chồng lên" $$c_n$$ (hiện tượng aliasing): ở đây $$10!\,(c_2+c_{10}+c_{18}+\cdots)\approx10!/2$$.
- $$N=16$$: $$0{,}9999999971$$, sai số $$2{,}9\cdot10^{-9}$$.
- $$N=32$$: sai số $$3{,}4\cdot10^{-9}$$, không giảm thêm: mỗi giá trị $$f$$ có sai số làm tròn cỡ $$10^{-16}$$, nhân với $$10!\approx3{,}6\cdot10^6$$ cho sai số cỡ $$10^{-10}$$ tới $$10^{-9}$$.

Một sai phân bậc 10 với bất kỳ $$h$$ nào trong số thực 64 bit không cho nổi một chữ số đúng. Fornberg (1981) và Bornemann (2011) phân tích cách chọn $$r$$ tối ưu cho phương pháp này.
</div>

## Đếm và tìm trị riêng bằng tích phân đường

Với ma trận $$A$$ cỡ $$m\times m$$, hàm $$z\mapsto(zI-A)^{-1}$$ (giải thức) có các phần tử là hàm hữu tỉ, kỳ dị tại các trị riêng. Nếu $$A$$ đối xứng, $$A=\sum_j\lambda_jq_jq_j^{T}$$ với $$q_j$$ trực chuẩn, nên

$$
(zI-A)^{-1}=\sum_{j=1}^m\frac{q_jq_j^{T}}{z-\lambda_j}.
$$

<div class="textbook-theorem" markdown="1">
**Mệnh đề 2.** Cho $$A$$ đối xứng thực, $$\Gamma$$ là đường cong khép kín đơn không đi qua trị riêng nào, với $$n(\Gamma,\lambda)\in\{0,1\}$$. Khi đó

$$
P=\frac1{2\pi i}\oint_\Gamma(zI-A)^{-1}dz=\sum_{n(\Gamma,\lambda_j)=1}q_jq_j^{T},
$$

là phép chiếu trực giao lên không gian sinh bởi các vectơ riêng có trị riêng nằm trong $$\Gamma$$, và $$\operatorname{tr}P$$ là số trị riêng đó.
</div>

<div class="textbook-proof" markdown="1">
Tích phân từng số hạng: $$\frac1{2\pi i}\oint_\Gamma\frac{dz}{z-\lambda_j}=n(\Gamma,\lambda_j)$$ (bài 04-05, hay Định lý 1 của bài 05-01 với $$f\equiv1$$). $$\operatorname{tr}(q_jq_j^T)=\lvert q_j\rvert^2=1$$.
</div>

Thuật toán FEAST (Polizzi, 2009) dùng đúng ý này: xấp xỉ $$P$$ bằng quy tắc hình thang với vài điểm $$z_k$$ trên đường tròn, nhân với một khối vectơ ngẫu nhiên, mỗi điểm cần giải một hệ tuyến tính $$(z_kI-A)X=Y$$ (các hệ độc lập, chạy song song được), rồi tìm trị riêng trong không gian con thu được. Nó dùng cho bài toán trị riêng lớn trong cơ học lượng tử và phân tích dao động kết cấu, khi chỉ cần các trị riêng trong một khoảng.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Cho

$$
A=\begin{pmatrix}2&1&0&0\\1&3&1&0\\0&1&4&1\\0&0&1&5\end{pmatrix},
$$

với các trị riêng $$1{,}2547;\ 2{,}8227;\ 4{,}1773;\ 5{,}7453$$. Lấy $$\Gamma=C(2;1{,}3)$$, chứa hai trị riêng đầu. Quy tắc hình thang với $$N$$ điểm cho $$\operatorname{tr}P$$:

| $$N$$ | $$\operatorname{tr}P$$ | $$\max\lvert P^2-P\rvert$$ |
|---|---|---|
| 4 | $$1{,}8913$$ | $$9{,}8\cdot10^{-2}$$ |
| 8 | $$1{,}9795$$ | $$1{,}6\cdot10^{-2}$$ |
| 16 | $$1{,}99946$$ | $$3{,}3\cdot10^{-4}$$ |
| 32 | $$1{,}9999996$$ | $$1{,}9\cdot10^{-7}$$ |

Chỉ với 8 điểm, làm tròn $$\operatorname{tr}P$$ đã cho đúng số trị riêng là $$2$$. Sai số giảm theo cấp số nhân, nhanh hay chậm tuỳ trị riêng gần đường tròn nhất ($$2{,}8227$$, cách biên $$0{,}38$$).
</div>

## Câu hỏi suy ngẫm

1. Vì sao đạo hàm bước phức không dùng được cho $$f(x)=\lvert x\rvert$$ hay cho mã có lệnh lấy giá trị tuyệt đối?
2. Trong Ví dụ 2, nếu tăng $$r$$ lên $$10$$ thì sai số làm tròn thay đổi thế nào? Gợi ý: các số hạng $$f(r\omega^k)$$ có cỡ $$e^{10}$$, còn kết quả chia cho $$r^{10}$$.
3. Trong Ví dụ 3, nếu đường tròn đi rất gần trị riêng $$4{,}1773$$, điều gì xảy ra với số điểm cần dùng?

<details markdown="1">
<summary>Trả lời gợi ý</summary>

1. $$\lvert x\rvert$$ không có thác triển chỉnh hình quanh $$0$$; trên máy, hàm abs áp dụng cho số phức cho ra mô-đun, phá mất phần ảo mang đạo hàm. Mã cần được viết sao cho mọi phép toán là hàm chỉnh hình (thay abs bằng phép đổi dấu theo phần thực).
2. Sai số làm tròn tuyệt đối của tổng cỡ $$\varepsilon e^{10}$$, nhân với $$10!/10^{10}\approx3{,}6\cdot10^{-4}$$, cho khoảng $$10^{-16}\cdot2{,}2\cdot10^4\cdot3{,}6\cdot10^{-4}\approx8\cdot10^{-16}$$: tốt hơn $$r=1$$ nhiều. Bán kính tối ưu cân bằng giữa độ lớn của $$f$$ trên đường tròn và $$r^n$$.
3. Tốc độ hội tụ phụ thuộc tỉ số khoảng cách từ các trị riêng tới đường tròn; một trị riêng sát biên làm sai số giảm rất chậm, nên cần nhiều điểm hơn, hoặc nên dời đường tròn ra xa trị riêng đó.

</details>
