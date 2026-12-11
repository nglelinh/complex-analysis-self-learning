---
layout: post
title: "Căn bậc n và phương trình đa thức"
chapter: '00'
order: 3
lang: vi
categories:
- chapter00
lesson_type: required
excerpt: "Tìm mọi căn bậc n của một số phức, căn của đơn vị và tổng của chúng, giải phương trình bậc hai hệ số phức và phân tích z^n - 1 thành nhân tử."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tìm đủ $$n$$ căn bậc $$n$$ của một số phức khác $$0$$ và vẽ chúng như các đỉnh của $$n$$-giác đều;
- chứng minh các tính chất của căn của đơn vị, kể cả tổng $$\sum\omega^k=0$$ và sự phân tích $$z^n-1=\prod(z-\omega^k)$$;
- giải phương trình bậc hai hệ số phức, và tìm căn bậc hai của $$u+iv$$ bằng công thức tường minh;
- tránh các sai lầm do dùng ký hiệu căn như hàm một trị.

</div>

## Căn bậc $$n$$ của một số phức

Trong $$\mathbb{R}$$ số $$8$$ có đúng một căn bậc ba thực, còn $$-1$$ không có căn bậc hai. Trong $$\mathbb{C}$$ mọi số khác $$0$$ có đúng $$n$$ căn bậc $$n$$, và nhờ dạng cực việc tìm chúng là một phép tính mô tả hình học.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Căn bậc $$n$$).** Cho $$w=\rho e^{i\varphi}\neq0$$ và $$n\ge1$$ nguyên. Phương trình $$z^n=w$$ có đúng $$n$$ nghiệm phân biệt

$$
z_k=\rho^{1/n}\exp\!\Big(i\,\frac{\varphi+2\pi k}{n}\Big),\qquad k=0,1,\dots,n-1,
$$

trong đó $$\rho^{1/n}>0$$ là căn bậc $$n$$ thực dương. Chúng là các đỉnh của một $$n$$-giác đều nội tiếp đường tròn tâm $$0$$ bán kính $$\rho^{1/n}$$.
</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng chứng minh.** Viết nghiệm dưới dạng cực và so sánh mô-đun, argument ở hai vế.

**Chứng minh.** Nếu $$z=re^{i\theta}$$ với $$r>0$$ thì $$z^n=r^ne^{in\theta}$$ (de Moivre). Phương trình $$z^n=w$$ tương đương $$r^ne^{in\theta}=\rho e^{i\varphi}$$, tức $$r^n=\rho$$ và $$e^{i(n\theta-\varphi)}=1$$. Điều kiện thứ hai, theo Định lý 1 của bài trước, nghĩa là $$n\theta-\varphi\in2\pi\mathbb{Z}$$, hay $$\theta=(\varphi+2\pi k)/n$$ với $$k\in\mathbb{Z}$$. Hai giá trị $$k,k'$$ cho cùng một điểm khi và chỉ khi $$(k-k')/n\in\mathbb{Z}$$, nên $$k=0,\dots,n-1$$ cho đúng $$n$$ điểm phân biệt. Các góc cách đều nhau $$2\pi/n$$ trên cùng một đường tròn nên tạo thành $$n$$-giác đều.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Ký hiệu căn không phải hàm một trị.** Viết $$\sqrt[n]{w}$$ có thể có nghĩa là *tập* các căn, hoặc một *nhánh chính* $$\rho^{1/n}e^{i\operatorname{Arg}(w)/n}$$ (lát cắt dọc theo tia số thực âm). Với nhánh chính, các quy tắc quen thuộc có thể sai: $$\sqrt{zw}=\sqrt z\sqrt w$$ không đúng nói chung. Lấy $$z=w=-1$$: nhánh chính cho $$\sqrt{zw}=\sqrt1=1$$ nhưng $$\sqrt z\sqrt w=i\cdot i=-1$$. Từ đây trở đi ta luôn nói rõ nhánh khi dùng ký hiệu căn.
</div>

## Căn của đơn vị

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Căn bậc $$n$$ của đơn vị).** Đặt $$\omega=e^{2\pi i/n}$$. Tập các nghiệm của $$z^n=1$$ là $$\mu_n=\{1,\omega,\omega^2,\dots,\omega^{n-1}\}$$. Số $$\omega$$ gọi là căn nguyên thuỷ bậc $$n$$ của đơn vị.
</div>

Theo Định lý 1 với $$w=1$$, $$\rho=1$$, $$\varphi=0$$, các nghiệm là $$e^{2\pi ik/n}=\omega^k$$. Tích và nghịch đảo của hai phần tử của $$\mu_n$$ vẫn thuộc $$\mu_n$$, nên $$\mu_n$$ là một nhóm nhân cấp $$n$$.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tính chất của căn của đơn vị).** Cho $$n\ge2$$ và $$\omega=e^{2\pi i/n}$$.

1. Với mọi $$j\in\mathbb{Z}$$: $$\displaystyle\sum_{k=0}^{n-1}\omega^{jk}=\begin{cases}n,& n\mid j,\\ 0,& n\nmid j.\end{cases}$$ Đặc biệt tổng của $$n$$ căn bậc $$n$$ của đơn vị bằng $$0$$.
2. $$z^n-1=\displaystyle\prod_{k=0}^{n-1}(z-\omega^k)$$ và $$1+z+\dots+z^{n-1}=\displaystyle\prod_{k=1}^{n-1}(z-\omega^k)$$.
3. $$\displaystyle\prod_{k=1}^{n-1}(1-\omega^k)=n$$ và $$\displaystyle\prod_{k=1}^{n-1}\sin\frac{k\pi}{n}=\frac{n}{2^{n-1}}$$.
</div>

<div class="textbook-proof" markdown="1">
1. Nếu $$n\mid j$$ thì $$\omega^{j}=1$$ và mỗi số hạng bằng $$1$$. Nếu $$n\nmid j$$ thì $$q=\omega^j\ne1$$ và tổng cấp số nhân bằng $$\dfrac{q^n-1}{q-1}=\dfrac{(\omega^n)^j-1}{q-1}=0$$.

2. $$z^n-1$$ là đa thức monic bậc $$n$$ có $$n$$ nghiệm phân biệt $$\omega^k$$. Mỗi nhân tử $$z-\omega^k$$ chia hết đa thức (định lý nhân tử), và vì các nhân tử đôi một nguyên tố cùng nhau, tích của chúng cũng chia hết; so sánh bậc và hệ số cao nhất cho đẳng thức. Chia hai vế cho $$z-1$$ được đẳng thức thứ hai.

3. Thay $$z=1$$ vào đẳng thức thứ hai của mục 2 ta được $$n=\prod_{k=1}^{n-1}(1-\omega^k)$$. Mỗi nhân tử có mô-đun $$\lvert1-e^{2\pi ik/n}\rvert=\lvert e^{i\pi k/n}\rvert\,\lvert e^{-i\pi k/n}-e^{i\pi k/n}\rvert=2\sin(k\pi/n)$$ (với $$0<k<n$$ thì $$\sin(k\pi/n)>0$$). Lấy mô-đun hai vế được $$2^{n-1}\prod\sin(k\pi/n)=n$$.
</div>

## Phương trình bậc hai hệ số phức

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Phương trình bậc hai).** Cho $$a,b,c\in\mathbb{C}$$, $$a\ne0$$, và $$\delta\in\mathbb{C}$$ là *một* số bất kỳ thoả $$\delta^2=b^2-4ac$$. Khi đó các nghiệm của $$az^2+bz+c=0$$ là

$$
z=\frac{-b\pm\delta}{2a}.
$$

Phương trình có hai nghiệm phân biệt nếu $$b^2-4ac\ne0$$ và một nghiệm kép nếu $$b^2-4ac=0$$. Hơn nữa, nếu $$w=u+iv$$ với $$v\ne0$$ thì hai căn bậc hai của $$w$$ là

$$
\pm\left(\sqrt{\frac{\lvert w\rvert+u}{2}}+i\,\operatorname{sgn}(v)\sqrt{\frac{\lvert w\rvert-u}{2}}\right),
$$

trong đó các căn ở vế phải là căn thực không âm.
</div>

<div class="textbook-proof" markdown="1">
Hoàn thiện bình phương: $$az^2+bz+c=a\big[(z+\tfrac{b}{2a})^2-\tfrac{b^2-4ac}{4a^2}\big]$$. Phương trình đúng khi $$(z+\tfrac{b}{2a})^2=\delta^2/(4a^2)$$, nghĩa là $$z+\tfrac b{2a}=\pm\tfrac\delta{2a}$$ (trường không có ước của không). Với căn bậc hai tường minh: đặt $$\alpha=\sqrt{(\lvert w\rvert+u)/2}$$, $$\beta=\sqrt{(\lvert w\rvert-u)/2}$$. Khi đó $$\alpha^2-\beta^2=u$$ và $$(\alpha\beta)^2=(\lvert w\rvert^2-u^2)/4=v^2/4$$, nên $$2\alpha\beta=\lvert v\rvert$$. Do đó $$(\alpha+i\operatorname{sgn}(v)\beta)^2=\alpha^2-\beta^2+2i\operatorname{sgn}(v)\alpha\beta=u+iv$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Phản ví dụ cho nghiệm liên hợp.** Với hệ số *thực*, các nghiệm không thực đi theo cặp liên hợp. Điều này sai khi có hệ số phức: $$z^2-(1+i)z+i=0$$ có hai nghiệm $$1$$ và $$i$$ (tổng $$1+i$$, tích $$i$$), không liên hợp của nhau.
</div>

## Ví dụ minh hoạ

<div class="textbook-example" markdown="1">
**Căn bậc ba của $$8i$$.** $$8i=8e^{i\pi/2}$$, nên $$z_k=2\exp\big(i(\pi/2+2\pi k)/3\big)$$:

$$
z_0=2e^{i\pi/6}=\sqrt3+i,\qquad z_1=2e^{5i\pi/6}=-\sqrt3+i,\qquad z_2=2e^{3i\pi/2}=-2i.
$$

Kiểm tra: $$(-2i)^3=-8i^3=8i$$.
</div>

<div class="textbook-example" markdown="1">
**Căn bậc bốn của $$-16$$.** $$-16=16e^{i\pi}$$ nên $$z_k=2e^{i(\pi+2\pi k)/4}$$ với $$k=0,\dots,3$$, tức $$\sqrt2(\pm1\pm i)$$. Kiểm tra $$(\sqrt2(1+i))^4=4(1+i)^4=4(2i)^2=-16$$.
</div>

<div class="textbook-example" markdown="1">
**Phương trình bậc hai hệ số phức.** Giải $$z^2-(3+i)z+(4+3i)=0$$. Biệt thức: $$(3+i)^2-4(4+3i)=8+6i-16-12i=-8-6i$$ (dùng $$(3+i)^2=8+6i$$). Căn bậc hai của $$-8-6i$$: $$\lvert w\rvert=10$$, $$u=-8$$, $$v=-6<0$$ cho $$\alpha=\sqrt{(10-8)/2}=1$$, $$\beta=\sqrt{(10+8)/2}=3$$, nên $$\delta=1-3i$$. Thật vậy $$(1-3i)^2=1-6i-9=-8-6i$$. Nghiệm: $$z=\dfrac{(3+i)\pm(1-3i)}{2}$$, tức $$z=2-i$$ hoặc $$z=1+2i$$. Kiểm tra: tổng $$3+i$$ và tích $$(2-i)(1+2i)=4+3i$$.
</div>

## Minh hoạ

Chọn mô-đun $$\rho$$, góc $$\varphi$$ của $$w$$ và bậc $$n$$: các căn tạo thành $$n$$-giác đều và tổng của chúng luôn bằng $$0$$.

{% include interactive-frame.html
  title="Các căn bậc n của một số phức"
  description="Thay đổi ρ, φ và n; quan sát n-giác đều và tổng các căn."
  path="interactives/chapter00/complex_plane.html?tab=roots"
  height="640px"
%}

## Bài tập

1. Tìm sáu căn bậc sáu của $$1$$ ở dạng đại số và tính tổng của chúng.
2. Giải $$z^4+4=0$$.
3. Giải $$z^2-(4-i)z+(5+i)=0$$.
4. Dùng $$1+\omega+\omega^2+\omega^3+\omega^4=0$$ với $$\omega=e^{2\pi i/5}$$ để chứng minh $$\cos\dfrac{2\pi}{5}=\dfrac{\sqrt5-1}{4}$$.
5. Tính $$\displaystyle\prod_{k=1}^{4}\sin\frac{k\pi}{5}$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$\omega=e^{i\pi/3}$$ cho $$1,\ \tfrac{1+i\sqrt3}{2},\ \tfrac{-1+i\sqrt3}{2},\ -1,\ \tfrac{-1-i\sqrt3}{2},\ \tfrac{1-i\sqrt3}{2}$$. Phần thực: $$1+\tfrac12-\tfrac12-1-\tfrac12+\tfrac12=0$$; phần ảo triệt tiêu theo từng cặp, nên tổng bằng $$0$$ (đúng như Định lý 2).
2. $$z^4=-4=4e^{i\pi}$$ nên $$z_k=\sqrt2e^{i(\pi+2\pi k)/4}$$, tức $$z=\pm1\pm i$$. Kiểm tra $$(1+i)^4=(2i)^2=-4$$.
3. Biệt thức $$(4-i)^2-4(5+i)=15-8i-20-4i=-5-12i$$; căn bậc hai: $$\lvert w\rvert=13$$, $$\alpha=\sqrt{(13-5)/2}=2$$, $$\beta=\sqrt{(13+5)/2}=3$$, $$v<0$$ nên $$\delta=2-3i$$ (kiểm tra $$(2-3i)^2=4-12i-9=-5-12i$$). Nghiệm: $$\dfrac{(4-i)\pm(2-3i)}{2}$$, tức $$3-2i$$ và $$1+i$$.
4. Đặt $$c=\omega+\omega^4=2\cos72^\circ$$ và $$d=\omega^2+\omega^3=2\cos144^\circ$$. Khi đó $$c+d=-1$$ và $$cd=\omega^3+\omega^4+\omega^6+\omega^7=\omega^3+\omega^4+\omega+\omega^2=-1$$. Vậy $$c,d$$ là nghiệm của $$t^2+t-1=0$$, tức $$\frac{-1\pm\sqrt5}{2}$$; vì $$c>0$$ nên $$c=\frac{\sqrt5-1}{2}$$ và $$\cos\frac{2\pi}{5}=c/2=\frac{\sqrt5-1}{4}$$.
5. Theo Định lý 2 mục 3 với $$n=5$$: $$\prod_{k=1}^4\sin\frac{k\pi}{5}=\dfrac{5}{2^4}=\dfrac5{16}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Số $$w=\rho e^{i\varphi}\ne0$$ có đúng $$n$$ căn bậc $$n$$: $$\rho^{1/n}e^{i(\varphi+2\pi k)/n}$$, các đỉnh của một $$n$$-giác đều.
- Căn của đơn vị lập thành nhóm cấp $$n$$; $$\sum_{k=0}^{n-1}\omega^{jk}=0$$ khi $$n\nmid j$$ và $$z^n-1=\prod(z-\omega^k)$$.
- Phương trình bậc hai hệ số phức giải bằng công thức quen thuộc với $$\delta$$ là một căn bậc hai tuỳ ý của biệt thức; ký hiệu căn không phải hàm một trị.

</div>

Bài sau nghiên cứu hình học của mặt phẳng phức: đường thẳng, đường tròn và các phép biến hình.
