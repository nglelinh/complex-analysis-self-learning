---
layout: post
title: "Định lý Liouville và định lý cơ bản của đại số"
chapter: '05'
order: 3
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Hàm nguyên bị chặn là hằng; hàm nguyên tăng không nhanh hơn đa thức là đa thức; mọi đa thức bậc n ≥ 1 có đúng n nghiệm phức kể cả bội; chặn mô-đun nghiệm bằng hệ số."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- chứng minh định lý Liouville từ ước lượng Cauchy và dùng nó để chứng minh một hàm nguyên là hằng;
- chứng minh định lý cơ bản của đại số và phân tích đa thức thành nhân tử bậc nhất;
- nhận ra một hàm nguyên là đa thức từ tốc độ tăng của nó;
- chặn mô-đun các nghiệm của đa thức bằng các hệ số.

</div>

Hàm $$\sin x$$ bị chặn trên $$\mathbb{R}$$, khả vi vô hạn lần, và không phải hằng. Trong mặt phẳng phức điều đó không thể xảy ra: một hàm chỉnh hình trên toàn $$\mathbb{C}$$ mà bị chặn thì là hằng. Thật vậy, $$\sin(iy)=i\sinh y$$ có mô-đun $$\sinh y$$, chẳng hạn $$\sinh3\approx10{,}018$$, tăng như $$e^{y}/2$$. Hàm chỉnh hình trên toàn $$\mathbb{C}$$ gọi là *hàm nguyên* (entire).

## Định lý Liouville

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Liouville).** Mọi hàm nguyên bị chặn đều là hằng.
</div>

<div class="textbook-proof" markdown="1">
Giả sử $$\lvert f\rvert\le M$$ trên $$\mathbb{C}$$. Với mọi $$a\in\mathbb{C}$$ và mọi $$R>0$$, ước lượng Cauchy (Hệ quả 3 của bài 05-02) với $$n=1$$ cho $$\lvert f'(a)\rvert\le M/R$$. Cho $$R\to\infty$$: $$f'(a)=0$$. Vậy $$f'\equiv0$$ trên miền $$\mathbb{C}$$, và $$f$$ là hằng (Hệ quả 2 của bài 04-02).
</div>

Cùng lập luận với đạo hàm cấp cao cho một kết luận mạnh hơn.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Liouville mở rộng).** Nếu $$f$$ nguyên và có hằng số $$A,B\ge0$$, $$k\in\mathbb{N}$$ với $$\lvert f(z)\rvert\le A+B\lvert z\rvert^k$$ cho mọi $$z$$, thì $$f$$ là đa thức bậc không quá $$k$$.
</div>

<div class="textbook-proof" markdown="1">
Với $$n>k$$, ước lượng Cauchy trên $$C(0,R)$$ cho $$\lvert f^{(n)}(0)\rvert\le n!\,\frac{A+BR^k}{R^n}\to0$$ khi $$R\to\infty$$. Vậy mọi hệ số Taylor $$c_n$$ với $$n>k$$ bằng $$0$$, và theo Định lý 2 của bài 05-02 (với $$R=\infty$$), $$f(z)=\sum_{n=0}^kc_nz^n$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Nếu $$f$$ nguyên và $$\operatorname{Re} f\le M$$ thì $$f$$ là hằng. Xét $$g=e^{f}$$: $$\lvert g\rvert=e^{\operatorname{Re} f}\le e^M$$, nên $$g$$ hằng theo Định lý 1. Khi đó $$g'=f'e^f=0$$, mà $$e^f\ne0$$, nên $$f'\equiv0$$.
</div>

**Phản ví dụ: cần chỉnh hình trên cả $$\mathbb{C}$$.** $$f(z)=\frac1{1+z^2}$$ chỉnh hình trừ tại $$\pm i$$ và tiến về $$0$$ ở vô cực, nhưng không phải hằng. $$e^{-z^2}$$ nguyên và bị chặn trên trục thực, nhưng $$\lvert e^{-(iy)^2}\rvert=e^{y^2}$$ không bị chặn trên trục ảo. Hàm $$e^z$$ nguyên, không bao giờ bằng $$0$$, không bị chặn: Liouville không nói gì về nó.

## Định lý cơ bản của đại số

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Định lý cơ bản của đại số).** Mọi đa thức $$p(z)=a_nz^n+\dots+a_1z+a_0$$ với $$n\ge1$$, $$a_n\ne0$$, hệ số phức, có ít nhất một nghiệm trong $$\mathbb{C}$$. Do đó

$$
p(z)=a_n(z-z_1)(z-z_2)\cdots(z-z_n)
$$

với $$z_1,\dots,z_n\in\mathbb{C}$$ (có thể trùng nhau): $$p$$ có đúng $$n$$ nghiệm kể cả bội.
</div>

*Ý tưởng chứng minh.* Nếu $$p$$ không có nghiệm thì $$1/p$$ là hàm nguyên. Khi $$\lvert z\rvert$$ lớn, $$\lvert p(z)\rvert$$ lớn như $$\lvert a_n\rvert\lvert z\rvert^n$$, nên $$1/p$$ bị chặn, và Liouville nói nó là hằng.

<div class="textbook-proof" markdown="1">
Với $$z\ne0$$, $$\frac{p(z)}{z^n}=a_n+\frac{a_{n-1}}z+\dots+\frac{a_0}{z^n}\to a_n$$ khi $$\lvert z\rvert\to\infty$$. Có $$R$$ sao cho $$\lvert p(z)\rvert\ge\frac{\lvert a_n\rvert}2\lvert z\rvert^n\ge\frac{\lvert a_n\rvert}2R^n$$ khi $$\lvert z\rvert\ge R$$.

Giả sử $$p$$ không có nghiệm. Khi đó $$g=1/p$$ nguyên. Trên $$\lvert z\rvert\ge R$$: $$\lvert g\rvert\le\frac2{\lvert a_n\rvert R^n}$$. Trên đĩa đóng $$\overline{D}(0,R)$$, $$g$$ liên tục nên bị chặn. Vậy $$g$$ bị chặn trên $$\mathbb{C}$$, và là hằng theo Định lý 1. Khi đó $$p$$ là hằng, mâu thuẫn với $$n\ge1$$.

Phân tích nhân tử: nếu $$p(z_1)=0$$, chia đa thức cho $$z-z_1$$ được $$p(z)=(z-z_1)q(z)$$ với $$q$$ bậc $$n-1$$, hệ số cao nhất $$a_n$$. Quy nạp theo $$n$$.
</div>

Hệ quả cho đa thức hệ số thực: nếu $$p(z_1)=0$$ thì $$p(\bar z_1)=\overline{p(z_1)}=0$$, nên nghiệm không thực đi thành cặp liên hợp, và $$p$$ phân tích thành tích các nhân tử thực bậc một và bậc hai. Đa thức thực bậc lẻ luôn có nghiệm thực.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $$z^4+4=0$$ khi $$z^4=4e^{i\pi}$$, tức $$z=\sqrt2\,e^{i(\pi/4+k\pi/2)}$$, $$k=0,1,2,3$$, cho bốn nghiệm $$\pm1\pm i$$. Ghép cặp liên hợp:

$$
z^4+4=(z^2-2z+2)(z^2+2z+2).
$$

</div>

{% include reel.html src="liouville-fta-obsidian3d.mp4" caption="Chứng minh 3D Định lý Liouville & Định lý Cơ bản của Đại số (34 giây): lật mặt √|p(z)| thành 1/√|p(z)| — nếu p không có nghiệm, hai đĩa trung bình chồng lấn ép f = 1/p phẳng hoàn toàn dưới trần M, tạo mâu thuẫn." %}

## Nghiệm nằm ở đâu

Chứng minh trên còn cho một thông tin định lượng.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 4 (Cận Cauchy cho nghiệm).** Mọi nghiệm của $$p(z)=a_nz^n+\dots+a_0$$ ($$a_n\ne0$$) thoả

$$
\lvert z\rvert\le1+\max_{0\le k<n}\frac{\lvert a_k\rvert}{\lvert a_n\rvert}.
$$

</div>

<div class="textbook-proof" markdown="1">
Đặt $$m=\max_{k<n}\lvert a_k/a_n\rvert$$ và giả sử $$\lvert z\rvert>1+m$$, nên $$\lvert z\rvert>1$$. Khi đó

$$
\Big\lvert\frac{p(z)}{a_nz^n}\Big\rvert\ge1-m\Big(\frac1{\lvert z\rvert}+\dots+\frac1{\lvert z\rvert^n}\Big)>1-\frac{m}{\lvert z\rvert-1}>0,
$$

nên $$p(z)\ne0$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Với $$p(z)=z^3-2z+2$$, cận cho $$\lvert z\rvert\le3$$. Tính số: một nghiệm thực $$z_1\approx-1{,}7693$$ và cặp liên hợp $$z_{2,3}\approx0{,}8846\pm0{,}5897i$$ (mô-đun $$\approx1{,}0632$$). Kiểm tra: tổng ba nghiệm bằng $$0$$ (hệ số của $$z^2$$) và tích bằng $$-2$$.
</div>

Định lý cơ bản của đại số chỉ nói nghiệm tồn tại, không cho cách tìm. Chương 08 sẽ đếm số nghiệm trong một đĩa bằng nguyên lý argument, và bài 04-09 đã cho cách tìm nghiệm bằng tích phân đường.

## Minh hoạ

Thẻ "Ước lượng Cauchy" so sánh $$\lvert f^{(n)}(a)\rvert$$ với cận $$n!\,M(R)/R^n$$ khi bán kính $$R$$ thay đổi. Với một hàm nguyên khác hằng như $$e^z$$ hay $$\sin z$$, $$M(R)$$ tăng nhanh nên cận cho $$n=1$$ không tiến về $$0$$ khi $$R\to\infty$$; nếu $$f$$ bị chặn bởi $$M$$ thì cận $$M/R$$ tiến về $$0$$, và đó chính là chứng minh Định lý 1.

{% include interactive-frame.html
  title="Ước lượng Cauchy"
  description="Kéo bán kính R; so sánh |f⁽ⁿ⁾(a)| với n!·M(R)/Rⁿ và tìm R cho cận tốt nhất."
  path="interactives/chapter05/cauchy.html?tab=estimate"
  height="660px"
%}

## Bài tập

1. Cho $$f$$ nguyên và $$\lvert f(z)\rvert\ge1$$ với mọi $$z$$. Chứng minh $$f$$ là hằng.
2. Cho $$f$$ nguyên với $$\lvert f(z)\rvert\le A+B\lvert z\rvert^{3/2}$$. Chứng minh $$f$$ là đa thức bậc không quá $$1$$.
3. Cho $$f$$ nguyên thoả $$f(z+1)=f(z)$$ và $$f(z+i)=f(z)$$ với mọi $$z$$. Chứng minh $$f$$ là hằng.
4. Cho $$f$$ nguyên và ảnh $$f(\mathbb{C})$$ không giao một đĩa $$D(w_0,\varepsilon)$$. Chứng minh $$f$$ là hằng.
5. Phân tích $$z^4+1$$ thành tích hai đa thức bậc hai hệ số thực.
6. Dùng Mệnh đề 4, chứng minh mọi nghiệm của $$z^5+z+1$$ nằm trong $$\overline{D}(0,2)$$. Kiểm tra rằng $$z^2+z+1$$ là một nhân tử.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$1/f$$ nguyên và $$\lvert1/f\rvert\le1$$.
2. Định lý 2 với ước lượng Cauchy: với $$n\ge2$$, $$\lvert f^{(n)}(0)\rvert\le n!\,(A+BR^{3/2})/R^n\to0$$.
3. $$f$$ được quyết định bởi giá trị trên hình vuông đóng $$[0,1]\times[0,1]$$, là tập compact, nên $$f$$ bị chặn.
4. $$g=\frac1{f-w_0}$$ nguyên và $$\lvert g\rvert\le1/\varepsilon$$, nên $$g$$ hằng, kéo theo $$f$$ hằng.
5. Nghiệm $$e^{\pm i\pi/4}$$, $$e^{\pm3i\pi/4}$$; ghép cặp: $$z^4+1=(z^2-\sqrt2z+1)(z^2+\sqrt2z+1)$$.
6. $$m=1$$ nên $$\lvert z\rvert\le2$$. Chia đa thức: $$z^5+z+1=(z^2+z+1)(z^3-z^2+1)$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Liouville:** hàm nguyên bị chặn là hằng; hàm nguyên với $$\lvert f\rvert\le A+B\lvert z\rvert^k$$ là đa thức bậc $$\le k$$.
- **Định lý cơ bản của đại số:** đa thức bậc $$n\ge1$$ có đúng $$n$$ nghiệm phức kể cả bội.
- Nghiệm của $$p$$ nằm trong đĩa bán kính $$1+\max_k\lvert a_k/a_n\rvert$$.
- Trên $$\mathbb{R}$$ không có bản tương tự: $$\sin x$$ bị chặn nhưng $$\sin z$$ thì không.

</div>
