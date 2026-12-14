---
layout: post
title: "Tích phân đường phức"
chapter: '04'
order: 1
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Định nghĩa tích phân của hàm phức dọc một đường cong trơn từng khúc, tính độc lập với cách tham số hoá, ước lượng ML, và kết quả quan trọng nhất của chương: tích phân của (z − a)^n trên đường tròn bằng 2πi khi n = −1 và bằng 0 khi n khác −1."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính $$\int_\gamma f(z)\,dz$$ bằng một tham số hoá của $$\gamma$$;
- chứng minh tích phân không phụ thuộc cách tham số hoá cùng hướng và đổi dấu khi đổi hướng;
- dùng ước lượng $$ML$$ để chặn một tích phân mà không cần tính nó;
- nhớ và dùng $$\oint_{C(a,r)}(z-a)^n\,dz$$ với mọi $$n\in\mathbb{Z}$$.

</div>

Chương 02 nghiên cứu hàm chỉnh hình qua đạo hàm. Chương này đi theo chiều ngược lại: lấy tích phân dọc đường cong. Kết quả sẽ rất khác giải tích thực. Với hàm chỉnh hình, tích phân trên một đường khép kín thường bằng $$0$$, và khi nó khác $$0$$ thì nó đo một thông tin hình học: đường cong quấn quanh điểm kỳ dị bao nhiêu vòng.

## Định nghĩa và cách tính

Nhắc lại từ bài 01-06: một *đường cong trơn từng khúc* là ánh xạ liên tục $$\gamma:[a,b]\to\mathbb{C}$$ sao cho có phân hoạch $$a=t_0<t_1<\dots<t_m=b$$ mà trên mỗi $$[t_{j-1},t_j]$$, $$\gamma$$ khả vi liên tục. Ta gọi tắt là *đường đi*; nếu $$\gamma(a)=\gamma(b)$$ thì đường đi *khép kín*. Tập ảnh $$\gamma([a,b])$$ ký hiệu $$\gamma^*$$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tích phân đường).** Cho $$\gamma:[a,b]\to\mathbb{C}$$ là đường đi và $$f$$ liên tục trên $$\gamma^*$$. Tích phân của $$f$$ dọc $$\gamma$$ là

$$
\int_\gamma f(z)\,dz=\int_a^b f(\gamma(t))\,\gamma'(t)\,dt=\sum_{j=1}^m\int_{t_{j-1}}^{t_j}f(\gamma(t))\,\gamma'(t)\,dt .
$$

Tích phân theo độ dài cung là $$\int_\gamma f(z)\,\lvert dz\rvert=\int_a^b f(\gamma(t))\,\lvert\gamma'(t)\rvert\,dt$$, và $$L(\gamma)=\int_\gamma\lvert dz\rvert$$ là độ dài của $$\gamma$$. Với đường khép kín ta cũng viết $$\oint_\gamma$$.
</div>

Vế phải là tích phân của một hàm giá trị phức trên đoạn thực, tức tích phân phần thực cộng $$i$$ lần tích phân phần ảo. Viết $$f=u+iv$$, $$dz=dx+i\,dy$$:

$$
\int_\gamma f\,dz=\int_\gamma(u\,dx-v\,dy)+i\int_\gamma(v\,dx+u\,dy),
$$

nên tích phân phức là một cặp tích phân đường loại hai của giải tích nhiều biến.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (đoạn thẳng).** Cho $$\gamma(t)=(1+i)t$$, $$t\in[0,1]$$, là đoạn từ $$0$$ tới $$1+i$$. Khi đó $$\gamma'(t)=1+i$$ và

$$
\int_\gamma z^2\,dz=\int_0^1(1+i)^2t^2(1+i)\,dt=\frac{(1+i)^3}{3}=\frac{-2+2i}{3}.
$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (tích phân phụ thuộc đường đi).** Tính $$\int_\gamma\bar z\,dz$$ từ $$1$$ tới $$-1$$ theo hai đường.

- Nửa đường tròn trên $$\gamma_1(t)=e^{it}$$, $$t\in[0,\pi]$$: $$\bar z\,dz=e^{-it}\cdot ie^{it}\,dt=i\,dt$$, nên tích phân bằng $$i\pi$$.
- Đoạn thẳng $$\gamma_2(t)=1-2t$$, $$t\in[0,1]$$: $$\bar z=z$$ là số thực, $$\int_0^1(1-2t)(-2)\,dt=0$$.

Hai đường cùng điểm đầu, điểm cuối nhưng cho hai giá trị khác nhau. Bài 04-02 sẽ giải thích: $$\bar z$$ không có nguyên hàm.
</div>

## Tham số hoá và hướng

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Đổi tham số, đổi hướng).** Cho $$\gamma:[a,b]\to\mathbb{C}$$ là đường đi và $$f$$ liên tục trên $$\gamma^*$$.

1. Nếu $$\varphi:[c,d]\to[a,b]$$ khả vi liên tục, tăng, $$\varphi(c)=a$$, $$\varphi(d)=b$$, thì $$\int_{\gamma\circ\varphi}f\,dz=\int_\gamma f\,dz$$.
2. Đường ngược $$\gamma^-(t)=\gamma(a+b-t)$$ cho $$\int_{\gamma^-}f\,dz=-\int_\gamma f\,dz$$.
3. Nếu $$\gamma=\gamma_1+\gamma_2$$ (đi hết $$\gamma_1$$ rồi đi tiếp $$\gamma_2$$) thì $$\int_\gamma f\,dz=\int_{\gamma_1}f\,dz+\int_{\gamma_2}f\,dz$$.
</div>

<div class="textbook-proof" markdown="1">
(1) Trên mỗi khúc trơn, đổi biến $$t=\varphi(s)$$, $$dt=\varphi'(s)\,ds$$: $$\int_c^d f(\gamma(\varphi(s)))\gamma'(\varphi(s))\varphi'(s)\,ds=\int_a^b f(\gamma(t))\gamma'(t)\,dt$$. (2) Với $$t=a+b-s$$, $$(\gamma^-)'(s)=-\gamma'(a+b-s)$$; đổi biến cho dấu trừ. (3) Tích phân trên đoạn $$[a,b]$$ cộng tính theo các đoạn con.
</div>

Như vậy tích phân chỉ phụ thuộc tập ảnh và hướng đi, không phụ thuộc tốc độ đi. Quy ước: đường tròn $$C(a,r)$$ luôn được tham số hoá $$a+re^{it}$$, $$t\in[0,2\pi]$$, tức đi ngược chiều kim đồng hồ đúng một vòng.

## Tích phân của luỹ thừa trên đường tròn

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Với $$a\in\mathbb{C}$$, $$r>0$$ và $$n\in\mathbb{Z}$$:

$$
\oint_{C(a,r)}(z-a)^n\,dz=\begin{cases}2\pi i, & n=-1,\\ 0, & n\ne-1.\end{cases}
$$

</div>

<div class="textbook-proof" markdown="1">
Với $$z=a+re^{it}$$, $$dz=ire^{it}\,dt$$, nên

$$
\oint_{C(a,r)}(z-a)^n\,dz=\int_0^{2\pi}r^ne^{int}\,ire^{it}\,dt=ir^{n+1}\int_0^{2\pi}e^{i(n+1)t}\,dt .
$$

Nếu $$n=-1$$, tích phân cuối bằng $$2\pi$$, kết quả là $$2\pi i$$. Nếu $$n\ne-1$$, $$\int_0^{2\pi}e^{i(n+1)t}\,dt=\Big[\dfrac{e^{i(n+1)t}}{i(n+1)}\Big]_0^{2\pi}=0$$.
</div>

Kết quả không phụ thuộc bán kính $$r$$. Đây là phép tính được dùng nhiều nhất trong cả khoá: Chương 05 và 06 đưa mọi tích phân của hàm chỉnh hình quanh một điểm về một chuỗi các luỹ thừa $$(z-a)^n$$, và chỉ số hạng $$n=-1$$ còn lại.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $$\displaystyle\oint_{C(0,2)}\Big(z^2+\frac3z+\frac1{z^2}\Big)dz=0+3\cdot2\pi i+0=6\pi i$$. Với $$\bar z$$ trên $$C(0,R)$$: $$\bar z=R^2/z$$ trên đường tròn, nên $$\oint_{C(0,R)}\bar z\,dz=R^2\cdot2\pi i$$. Với $$R=2$$ ta được $$8\pi i\approx25{,}133i$$.
</div>

## Ước lượng ML

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Ước lượng ML).** Nếu $$f$$ liên tục trên $$\gamma^*$$ thì

$$
\Big\lvert\int_\gamma f(z)\,dz\Big\rvert\le\int_\gamma\lvert f(z)\rvert\,\lvert dz\rvert\le M\,L(\gamma),\qquad M=\max_{z\in\gamma^*}\lvert f(z)\rvert .
$$

</div>

*Ý tưởng chứng minh.* Bất đẳng thức tam giác cho tích phân giá trị phức không hiển nhiên như cho tích phân thực. Ta quay số $$\int_\gamma f\,dz$$ về nửa trục dương rồi chỉ làm việc với phần thực.

<div class="textbook-proof" markdown="1">
Đặt $$I=\int_\gamma f\,dz$$. Nếu $$I=0$$ thì xong. Nếu không, chọn $$\theta$$ với $$e^{-i\theta}I=\lvert I\rvert$$. Khi đó

$$
\lvert I\rvert=\operatorname{Re}\big(e^{-i\theta}I\big)=\int_a^b\operatorname{Re}\big(e^{-i\theta}f(\gamma(t))\gamma'(t)\big)\,dt\le\int_a^b\lvert f(\gamma(t))\rvert\,\lvert\gamma'(t)\rvert\,dt .
$$

Vế phải là $$\int_\gamma\lvert f\rvert\,\lvert dz\rvert\le M\int_a^b\lvert\gamma'(t)\rvert\,dt=ML(\gamma)$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (cung lớn biến mất).** Gọi $$C_R^+$$ là nửa đường tròn trên $$Re^{it}$$, $$t\in[0,\pi]$$, với $$R>1$$. Trên $$C_R^+$$, $$\lvert z^2+1\rvert\ge\lvert z\rvert^2-1=R^2-1$$, và $$L(C_R^+)=\pi R$$. Do đó

$$
\Big\lvert\int_{C_R^+}\frac{dz}{z^2+1}\Big\rvert\le\frac{\pi R}{R^2-1}\xrightarrow[R\to\infty]{}0 .
$$

Với $$R=10$$, cận trên là $$0{,}3173$$, còn giá trị thật (tính số) có mô-đun $$0{,}1993$$. Chương 07 dùng đúng lập luận này để tính $$\int_{-\infty}^{\infty}\frac{dx}{1+x^2}=\pi$$.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 4 (Đổi chỗ giới hạn và tích phân).** Nếu $$f_n\to f$$ đều trên $$\gamma^*$$ và các $$f_n$$ liên tục, thì $$\int_\gamma f_n\,dz\to\int_\gamma f\,dz$$. Đặc biệt, một chuỗi hội tụ đều trên $$\gamma^*$$ được tích phân từng số hạng.
</div>

<div class="textbook-proof" markdown="1">
$$f$$ liên tục (bài 01-04) và $$\big\lvert\int_\gamma(f_n-f)\,dz\big\rvert\le L(\gamma)\max_{\gamma^*}\lvert f_n-f\rvert\to0$$.
</div>

Phản ví dụ cho giả thiết hội tụ đều sẽ có trong bài tập. Hệ quả 4 cho phép tích phân từng số hạng một chuỗi luỹ thừa trên một đường tròn nằm trong đĩa hội tụ (bài 02-05).

## Minh hoạ

Thẻ "Tích phân đường" vẽ một họ đường đi nối hai điểm, có thanh trượt làm cong đường. Chọn $$f$$ và xem giá trị tích phân cùng cận $$ML$$ thay đổi ra sao khi đường cong dần.

{% include interactive-frame.html
  title="Tích phân đường phụ thuộc đường đi"
  description="Kéo độ cong của đường đi từ A tới B; so sánh tích phân của z², eᶻ, z̄, 1/z và cận ML."
  path="interactives/chapter04/contour.html?tab=integral"
  height="660px"
%}

## Bài tập

1. Tính $$\oint_{C(0,1)}\bar z\,dz$$ và $$\oint_{C(0,1)}\lvert z\rvert\,dz$$.
2. Tính $$\int_\gamma\operatorname{Re} z\,dz$$ với $$\gamma$$ là đoạn từ $$0$$ tới $$1+i$$, rồi với đường gấp khúc $$0\to1\to1+i$$.
3. Tính $$\oint_{C(1,3)}\Big(\dfrac{2}{z-1}-\dfrac{5}{(z-1)^3}+(z-1)^4\Big)dz$$.
4. Dùng ước lượng $$ML$$ chứng minh $$\Big\lvert\oint_{C(0,2)}\dfrac{e^z}{z^2+1}\,dz\Big\rvert\le\dfrac{4\pi e^2}{3}$$.
5. Chứng minh $$\Big\lvert\int_{C_R^+}\dfrac{e^{iz}}{z^2+4}\,dz\Big\rvert\to0$$ khi $$R\to\infty$$ (cùng ký hiệu Ví dụ 4).
6. Cho $$f_n(z)=nz^{n-1}$$ trên đoạn $$[0,1]$$. Tính $$\int_{[0,1]}f_n\,dz$$ và giới hạn điểm của $$f_n$$ trên $$[0,1)$$. Vì sao không mâu thuẫn với Hệ quả 4?

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. Trên $$C(0,1)$$, $$\bar z=1/z$$, nên tích phân thứ nhất bằng $$2\pi i$$. Tích phân thứ hai: $$\lvert z\rvert=1$$, $$\oint dz=0$$.
2. Đoạn thẳng: $$\int_0^1t(1+i)\,dt=\tfrac{1+i}2$$. Đường gấp khúc: $$\int_0^1x\,dx+\int_0^1 1\cdot i\,dt=\tfrac12+i$$. Hai kết quả khác nhau.
3. Theo Định lý 2 với $$a=1$$: $$2\cdot2\pi i=4\pi i$$.
4. Trên $$C(0,2)$$: $$\lvert e^z\rvert=e^{\operatorname{Re} z}\le e^2$$, $$\lvert z^2+1\rvert\ge4-1=3$$, $$L=4\pi$$. Giá trị thật có mô-đun khoảng $$5{,}287$$, nhỏ hơn nhiều so với cận $$30{,}95$$.
5. Trên $$C_R^+$$, $$\lvert e^{iz}\rvert=e^{-\operatorname{Im} z}\le1$$, $$\lvert z^2+4\rvert\ge R^2-4$$; cận $$\pi R/(R^2-4)\to0$$.
6. $$\int_0^1nt^{n-1}\,dt=1$$ với mọi $$n$$, trong khi $$f_n(t)\to0$$ với mỗi $$t\in[0,1)$$. Hội tụ không đều (thậm chí $$f_n(1)=n\to\infty$$), nên Hệ quả 4 không áp dụng.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$\int_\gamma f\,dz=\int_a^bf(\gamma(t))\gamma'(t)\,dt$$; không phụ thuộc cách tham số hoá cùng hướng, đổi dấu khi đổi hướng.
- $$\oint_{C(a,r)}(z-a)^n\,dz=2\pi i$$ nếu $$n=-1$$, bằng $$0$$ nếu $$n\ne-1$$.
- Ước lượng $$ML$$: $$\lvert\int_\gamma f\,dz\rvert\le\max_{\gamma^*}\lvert f\rvert\cdot L(\gamma)$$; dùng để chứng minh tích phân trên cung lớn tiến về $$0$$.
- Tích phân nói chung phụ thuộc đường đi ($$\bar z$$, $$\operatorname{Re} z$$).

</div>

Bài sau tìm điều kiện để tích phân chỉ phụ thuộc hai đầu mút: hàm phải có nguyên hàm.
