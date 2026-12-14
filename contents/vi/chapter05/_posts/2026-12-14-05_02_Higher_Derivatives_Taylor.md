---
layout: post
title: "Đạo hàm cấp cao và chuỗi Taylor"
chapter: '05'
order: 2
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Hàm chỉnh hình khả vi vô hạn lần và có công thức tích phân cho mọi đạo hàm; hàm chỉnh hình bằng chuỗi Taylor của nó trên mọi đĩa nằm trong miền; bán kính hội tụ bằng khoảng cách tới điểm kỳ dị gần nhất; ước lượng Cauchy."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- viết công thức tích phân Cauchy cho đạo hàm cấp $$n$$ và dùng nó để tính tích phân;
- chứng minh hàm chỉnh hình trên một đĩa bằng tổng chuỗi Taylor của nó trên cả đĩa đó;
- đoán bán kính hội tụ của chuỗi Taylor mà không cần tính hệ số;
- dùng ước lượng Cauchy để chặn các đạo hàm.

</div>

Ở Chương 02 ta định nghĩa hàm chỉnh hình chỉ bằng sự tồn tại của $$f'$$ tại mỗi điểm, và thấy (bài 02-05) mọi chuỗi luỹ thừa đều chỉnh hình trong đĩa hội tụ. Bài này chứng minh chiều ngược lại: mọi hàm chỉnh hình là tổng của một chuỗi luỹ thừa, quanh mỗi điểm. Vì vậy "chỉnh hình" và "giải tích" là cùng một lớp hàm.

## Đạo hàm mọi cấp

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Công thức Cauchy cho đạo hàm).** Cho $$f$$ chỉnh hình trên tập mở $$\Omega$$. Khi đó $$f$$ có đạo hàm mọi cấp trên $$\Omega$$, mỗi $$f^{(n)}$$ chỉnh hình, và nếu $$\overline{D}(a,r)\subset\Omega$$ thì với mọi $$z\in D(a,r)$$:

$$
f^{(n)}(z)=\frac{n!}{2\pi i}\oint_{C(a,r)}\frac{f(w)}{(w-z)^{n+1}}\,dw .
$$

</div>

<div class="textbook-proof" markdown="1">
Quy nạp theo $$n$$. Với $$n=0$$ đây là Định lý 1 của bài 05-01. Giả sử công thức đúng với $$n$$. Theo Bổ đề 3 của bài 05-01, áp dụng với $$\varphi=\frac{n!}{2\pi i}f$$ trên $$C(a,r)$$ và $$m=n+1$$, vế phải chỉnh hình trên $$D(a,r)$$ và có đạo hàm

$$
\frac{n!}{2\pi i}(n+1)\oint_{C(a,r)}\frac{f(w)}{(w-z)^{n+2}}\,dw=\frac{(n+1)!}{2\pi i}\oint_{C(a,r)}\frac{f(w)}{(w-z)^{n+2}}\,dw,
$$

đó là công thức với $$n+1$$.
</div>

Hệ quả bất ngờ: chỉ giả thiết $$f'$$ tồn tại tại mỗi điểm, ta được $$f'$$ liên tục, $$f''$$ tồn tại, và cứ thế mãi. Trong giải tích thực, $$x\lvert x\rvert$$ khả vi trên $$\mathbb{R}$$ nhưng đạo hàm $$2\lvert x\rvert$$ không khả vi tại $$0$$.

Cũng từ đây: nếu $$f=u+iv$$ chỉnh hình thì $$u,v$$ thuộc lớp $$C^\infty$$. Bài 02-04 đã phải giả thiết $$u,v\in C^2$$ để chứng minh chúng điều hoà; giả thiết đó giờ là thừa.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính $$\displaystyle\oint_{C(0,2)}\frac{e^z}{(z-1)^3}\,dz$$. Với $$f(z)=e^z$$, $$n=2$$, $$z=1$$:

$$
\oint_{C(0,2)}\frac{e^z}{(z-1)^3}\,dz=\frac{2\pi i}{2!}f''(1)=\pi i\,e\approx8{,}5397\,i .
$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tính $$\oint_{C(0,1)}\frac{\sin z}{z^4}\,dz$$. Với $$f=\sin$$, $$n=3$$, $$z=0$$: $$f'''(0)=-\cos0=-1$$, nên tích phân bằng $$\frac{2\pi i}{3!}\cdot(-1)=-\frac{\pi i}{3}$$.
</div>

## Chuỗi Taylor

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Khai triển Taylor).** Cho $$f$$ chỉnh hình trên đĩa $$D(a,R)$$ (cho phép $$R=\infty$$). Khi đó với mọi $$z\in D(a,R)$$:

$$
f(z)=\sum_{n=0}^\infty c_n(z-a)^n,\qquad c_n=\frac{f^{(n)}(a)}{n!}=\frac1{2\pi i}\oint_{C(a,\rho)}\frac{f(w)}{(w-a)^{n+1}}\,dw\quad(0<\rho<R),
$$

và chuỗi hội tụ đều trên mọi đĩa đóng $$\overline{D}(a,\rho)$$, $$\rho<R$$.
</div>

*Ý tưởng chứng minh.* Khai triển nhân tử $$\frac1{w-z}$$ trong công thức Cauchy thành chuỗi hình học theo $$\frac{z-a}{w-a}$$, rồi tích phân từng số hạng.

<div class="textbook-proof" markdown="1">
Cố định $$z\in D(a,R)$$ và chọn $$\rho$$ với $$\lvert z-a\rvert<\rho<R$$. Với $$w\in C(a,\rho)$$, đặt $$q=\frac{\lvert z-a\rvert}{\rho}<1$$:

$$
\frac1{w-z}=\frac1{(w-a)\big(1-\frac{z-a}{w-a}\big)}=\sum_{n=0}^\infty\frac{(z-a)^n}{(w-a)^{n+1}},
$$

và số hạng thứ $$n$$ có mô-đun $$q^n/\rho$$, nên chuỗi hội tụ đều theo $$w\in C(a,\rho)$$ (tiêu chuẩn Weierstrass, bài 01-04). Nhân với $$\frac{f(w)}{2\pi i}$$, hàm bị chặn trên $$C(a,\rho)$$, và tích phân từng số hạng (Hệ quả 4 của bài 04-01):

$$
f(z)=\frac1{2\pi i}\oint_{C(a,\rho)}\frac{f(w)}{w-z}\,dw=\sum_{n=0}^\infty\Big(\frac1{2\pi i}\oint_{C(a,\rho)}\frac{f(w)}{(w-a)^{n+1}}\,dw\Big)(z-a)^n .
$$

Theo Định lý 1, hệ số trong ngoặc bằng $$f^{(n)}(a)/n!$$, không phụ thuộc $$\rho$$. Chuỗi luỹ thừa này hội tụ tại mọi điểm của $$D(a,R)$$, nên bán kính hội tụ $$\ge R$$, và hội tụ đều trên các đĩa đóng nhỏ hơn (bài 02-05).
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc đọc bán kính hội tụ.** Nếu $$f$$ chỉnh hình trên miền $$\Omega$$ và $$a\in\Omega$$, chuỗi Taylor của $$f$$ tại $$a$$ hội tụ về $$f$$ ít nhất trên đĩa lớn nhất tâm $$a$$ nằm trong $$\Omega$$. Với hàm hữu tỉ, hay thương của các hàm nguyên, bán kính hội tụ đúng bằng khoảng cách từ $$a$$ tới điểm kỳ dị gần nhất (tại đó $$\lvert f\rvert\to\infty$$ nên chuỗi không thể hội tụ xa hơn).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (một bí ẩn của giải tích thực).** Hàm $$\frac1{1+x^2}$$ trơn trên cả trục thực, nhưng chuỗi Taylor tại $$0$$, $$1-x^2+x^4-x^6+\dots$$, chỉ hội tụ khi $$\lvert x\rvert<1$$. Nhìn từ mặt phẳng phức, lý do hiện ra: $$\frac1{1+z^2}$$ có cực tại $$\pm i$$, cách $$0$$ đúng $$1$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** $$\tan z=\frac{\sin z}{\cos z}$$ chỉnh hình trừ tại các không điểm $$\frac\pi2+k\pi$$ của $$\cos$$. Chuỗi Taylor tại $$0$$,

$$
\tan z=z+\frac{z^3}{3}+\frac{2z^5}{15}+\frac{17z^7}{315}+\cdots,
$$

có bán kính hội tụ $$\frac\pi2$$, dù không ai phải tìm công thức tổng quát cho hệ số. Tương tự, $$\frac{z}{e^z-1}=1-\frac z2+\frac{z^2}{12}-\frac{z^4}{720}+\cdots$$ (hệ số liên quan tới số Bernoulli) có bán kính $$2\pi$$: tại $$z=0$$ điểm kỳ dị bỏ được, các điểm kỳ dị thật là $$\pm2\pi i,\pm4\pi i,\dots$$
</div>

**Phản ví dụ: giải tích thực không có định lý này.** Hàm $$\phi(x)=e^{-1/x^2}$$ ($$\phi(0)=0$$) thuộc $$C^\infty(\mathbb{R})$$ và mọi đạo hàm tại $$0$$ bằng $$0$$, nên chuỗi Taylor tại $$0$$ là chuỗi $$0$$, khác $$\phi$$ tại mọi $$x\ne0$$. Trên trục ảo, $$e^{-1/(iy)^2}=e^{1/y^2}\to\infty$$ khi $$y\to0$$: hàm phức $$e^{-1/z^2}$$ có kỳ dị cốt yếu tại $$0$$ (Chương 06), không chỉnh hình ở đó.

## Ước lượng Cauchy

<div class="textbook-theorem" markdown="1">
**Hệ quả 3 (Ước lượng Cauchy).** Nếu $$f$$ chỉnh hình trên một tập mở chứa $$\overline{D}(a,r)$$ và $$\lvert f\rvert\le M$$ trên $$C(a,r)$$ thì

$$
\lvert f^{(n)}(a)\rvert\le\frac{n!\,M}{r^n},\qquad n=0,1,2,\dots
$$

</div>

<div class="textbook-proof" markdown="1">
Định lý 1 với $$z=a$$ và bất đẳng thức $$ML$$: $$\lvert f^{(n)}(a)\rvert\le\frac{n!}{2\pi}\cdot\frac{M}{r^{n+1}}\cdot2\pi r$$.
</div>

Ước lượng nói một điều lạ: chỉ cần biết $$\lvert f\rvert$$ bị chặn trên một đường tròn, mọi đạo hàm tại tâm đều bị chặn. Đổi lại, các hệ số Taylor thoả $$\lvert c_n\rvert\le M/r^n$$.

<div class="textbook-example" markdown="1">
**Ví dụ 5.** Với $$f=e^z$$, $$a=0$$: $$M(r)=\max_{C(0,r)}\lvert e^z\rvert=e^r$$, nên $$1=\lvert f^{(n)}(0)\rvert\le n!\,e^r/r^n$$ với mọi $$r$$. Vế phải nhỏ nhất khi $$r=n$$, cho $$n!\,e^n/n^n$$: bằng $$e\approx2{,}718$$ với $$n=1$$, $$\approx5{,}699$$ với $$n=5$$, $$\approx7{,}993$$ với $$n=10$$. Theo công thức Stirling vế phải tăng như $$\sqrt{2\pi n}$$: ước lượng đúng về bậc độ lớn nhưng không sắc.
</div>

## Minh hoạ

Thẻ "Chuỗi Taylor" tô màu theo sai số $$\lvert f-S_N\rvert$$ của tổng riêng bậc $$N$$, kèm đường tròn hội tụ có bán kính bằng khoảng cách tới điểm kỳ dị gần nhất. Các hệ số được tính bằng tích phân Cauchy rời rạc trên một đường tròn nhỏ hơn.

{% include interactive-frame.html
  title="Chuỗi Taylor"
  description="Tổng riêng S_N quanh tâm a kéo được; vùng sai số nhỏ lấp dần đĩa hội tụ khi tăng N."
  path="interactives/chapter05/cauchy.html?tab=taylor"
  height="660px"
%}

## Bài tập

1. Tính $$\oint_{C(0,2)}\dfrac{e^{2z}}{(z-1)^4}\,dz$$.
2. Không tính hệ số, tìm bán kính hội tụ của chuỗi Taylor tại $$0$$ của $$\dfrac{1}{z^2-2z+2}$$.
3. Chứng minh hệ số Taylor tại $$0$$ của $$\dfrac1{1-z-z^2}$$ là các số Fibonacci $$1,1,2,3,5,8,\dots$$ và tìm bán kính hội tụ.
4. Cho $$f$$ nguyên với $$\lvert f(z)\rvert\le e^{\lvert z\rvert}$$. Chứng minh $$\lvert f^{(n)}(0)\rvert\le n!\,(e/n)^n$$.
5. Cho $$f$$ chỉnh hình trên $$\mathbb{D}$$ và $$\lvert f\rvert\le1$$. Chứng minh $$\lvert f'(0)\rvert\le1$$ và tìm một $$f$$ có dấu bằng.
6. Chuỗi Taylor của $$\operatorname{Log}(1+z)$$ tại $$0$$ có bán kính bao nhiêu? Còn chuỗi Taylor của $$\operatorname{Log} z$$ tại $$a=-1+i$$ (nhánh chính)?

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$f(z)=e^{2z}$$, $$n=3$$: $$f'''(1)=8e^2$$, tích phân $$\frac{2\pi i}{3!}8e^2=\frac{8\pi i\,e^2}{3}\approx61{,}9024\,i$$.
2. Nghiệm của mẫu là $$1\pm i$$, cách $$0$$ một khoảng $$\sqrt2$$.
3. Từ $$(1-z-z^2)\sum c_nz^n=1$$: $$c_0=1$$, $$c_1-c_0=0$$, $$c_n=c_{n-1}+c_{n-2}$$ với $$n\ge2$$. Nghiệm của $$1-z-z^2$$ là $$\frac{-1\pm\sqrt5}{2}$$; nghiệm gần $$0$$ nhất có mô-đun $$\frac{\sqrt5-1}{2}\approx0{,}618$$, đó là bán kính.
4. Hệ quả 3 với $$M=e^r$$ rồi chọn $$r=n$$.
5. Hệ quả 3 trên $$C(0,r)$$, $$r<1$$: $$\lvert f'(0)\rvert\le1/r$$; cho $$r\to1$$. Dấu bằng với $$f(z)=z$$.
6. $$\operatorname{Log}(1+z)$$ chỉnh hình trên $$\mathbb{C}\setminus(-\infty,-1]$$, đĩa lớn nhất tâm $$0$$ có bán kính $$1$$, và $$-1$$ là điểm rẽ nhánh: bán kính $$1$$. Với $$\operatorname{Log} z$$ tại $$-1+i$$: khoảng cách tới lát cắt $$(-\infty,0]$$ là $$1$$, nhưng chuỗi hội tụ tới một nhánh khác của $$\log$$ trên đĩa lớn hơn; bán kính đúng bằng khoảng cách tới điểm rẽ nhánh $$0$$, tức $$\sqrt2$$. Trên phần đĩa nằm dưới lát cắt, tổng chuỗi khác $$\operatorname{Log} z$$ một lượng $$2\pi i$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$f^{(n)}(z)=\frac{n!}{2\pi i}\oint\frac{f(w)}{(w-z)^{n+1}}dw$$: hàm chỉnh hình khả vi vô hạn lần.
- Hàm chỉnh hình trên $$D(a,R)$$ bằng chuỗi Taylor của nó trên cả đĩa; chỉnh hình và giải tích là một.
- Bán kính hội tụ ít nhất bằng khoảng cách từ tâm tới biên miền chỉnh hình.
- **Ước lượng Cauchy:** $$\lvert f^{(n)}(a)\rvert\le n!\,M/r^n$$.

</div>
