---
layout: post
title: "Dạng cực, công thức Euler và de Moivre"
chapter: '00'
order: 2
lang: vi
categories:
- chapter00
lesson_type: required
excerpt: "Viết số phức bằng mô-đun và argument, phân biệt argument đa trị với giá trị chính, chứng minh nhân là quay cộng co giãn và công thức de Moivre."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- viết số phức dưới dạng cực $$z=re^{i\theta}$$ và phân biệt $$\arg z$$ (đa trị) với $$\operatorname{Arg} z\in(-\pi,\pi]$$;
- chứng minh $$e^{i\alpha}e^{i\beta}=e^{i(\alpha+\beta)}$$ và giải thích phép nhân số phức như một phép quay kèm co giãn;
- phát biểu và chứng minh công thức de Moivre, dùng nó để biểu diễn $$\cos n\theta$$, $$\sin n\theta$$ và tính tổng lượng giác;
- nhận ra khi nào $$\operatorname{Arg}(zw)\neq\operatorname{Arg} z+\operatorname{Arg} w$$.

</div>

## Từ phép nhân đến phép quay

Số phức $$w=a+bi$$ tác động lên mặt phẳng bằng phép nhân $$z\mapsto wz$$. Với $$z=x+iy$$ ta có $$wz=(ax-by)+i(bx+ay)$$, tức là trong toạ độ $$(x,y)$$ phép này có ma trận

$$
\begin{pmatrix}a&-b\\ b&a\end{pmatrix}=\sqrt{a^2+b^2}\begin{pmatrix}\cos\varphi&-\sin\varphi\\ \sin\varphi&\cos\varphi\end{pmatrix},\qquad \cos\varphi=\frac{a}{\sqrt{a^2+b^2}},\;\sin\varphi=\frac{b}{\sqrt{a^2+b^2}}.
$$

Đó là phép quay góc $$\varphi$$ rồi co giãn $$\sqrt{a^2+b^2}$$ lần. Toạ độ cực làm cho điều này trở thành đại số: góc cộng lại, độ dài nhân lên.

## Mô-đun, argument và dạng cực

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Argument).** Cho $$z\ne0$$. Số thực $$\theta$$ là một *argument* của $$z$$ nếu $$z=\lvert z\rvert(\cos\theta+i\sin\theta)$$. Tập mọi argument của $$z$$ ký hiệu $$\arg z$$; nó là một lớp ghép $$\theta_0+2\pi\mathbb{Z}$$. Giá trị duy nhất nằm trong $$(-\pi,\pi]$$ gọi là *argument chính* và ký hiệu $$\operatorname{Arg} z$$. Số $$0$$ không có argument.

Với $$\theta\in\mathbb{R}$$ ta đặt $$e^{i\theta}=\cos\theta+i\sin\theta$$. Khi đó mọi $$z\ne0$$ viết được dưới *dạng cực* $$z=re^{i\theta}$$ với $$r=\lvert z\rvert$$ và $$\theta\in\arg z$$.
</div>

Ký hiệu $$e^{i\theta}$$ ở đây là một cách viết gọn; đến Chương 03 ta định nghĩa $$e^z$$ bằng chuỗi luỹ thừa và chứng minh hai định nghĩa trùng nhau, nên không có mâu thuẫn về sau. Biểu thức của $$\operatorname{Arg} z$$ theo toạ độ:

<div class="textbook-statement" markdown="1">
**Quy tắc tính $$\operatorname{Arg}$$.** Với $$z=x+iy\ne0$$:

$$
\operatorname{Arg} z=\begin{cases}
\arctan(y/x), & x>0,\\
\arctan(y/x)+\pi, & x<0,\ y\ge0,\\
\arctan(y/x)-\pi, & x<0,\ y<0,\\
\pi/2, & x=0,\ y>0,\\
-\pi/2, & x=0,\ y<0.
\end{cases}
$$

Luôn vẽ điểm $$z$$ để biết nó ở góc phần tư nào: $$\arctan$$ chỉ cho giá trị trong $$(-\pi/2,\pi/2)$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tính chất của $$e^{i\theta}$$).** Với mọi $$\alpha,\beta,\theta\in\mathbb{R}$$:

1. $$e^{i\alpha}e^{i\beta}=e^{i(\alpha+\beta)}$$;
2. $$\lvert e^{i\theta}\rvert=1$$, $$\overline{e^{i\theta}}=e^{-i\theta}=(e^{i\theta})^{-1}$$;
3. $$e^{i\theta}=1$$ khi và chỉ khi $$\theta\in2\pi\mathbb{Z}$$; do đó $$e^{i\alpha}=e^{i\beta}$$ khi và chỉ khi $$\alpha-\beta\in2\pi\mathbb{Z}$$.
</div>

<div class="textbook-proof" markdown="1">
1. Theo các công thức cộng góc,

$$
(\cos\alpha+i\sin\alpha)(\cos\beta+i\sin\beta)=(\cos\alpha\cos\beta-\sin\alpha\sin\beta)+i(\sin\alpha\cos\beta+\cos\alpha\sin\beta)=\cos(\alpha+\beta)+i\sin(\alpha+\beta).
$$

2. $$\lvert e^{i\theta}\rvert^2=\cos^2\theta+\sin^2\theta=1$$, và $$\overline{e^{i\theta}}=\cos\theta-i\sin\theta=e^{-i\theta}$$; vì $$\lvert e^{i\theta}\rvert=1$$ nên nghịch đảo bằng liên hợp.

3. $$e^{i\theta}=1$$ nghĩa là $$\cos\theta=1$$ và $$\sin\theta=0$$, tức $$\theta\in2\pi\mathbb{Z}$$. Phần sau áp dụng mục này cho $$e^{i(\alpha-\beta)}$$ nhờ mục 1 và 2.
</div>

Như vậy $$\theta\mapsto e^{i\theta}$$ là một đồng cấu từ nhóm cộng $$(\mathbb{R},+)$$ lên nhóm nhân của đường tròn đơn vị, với hạt nhân $$2\pi\mathbb{Z}$$.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Nhân là quay và co giãn).** Nếu $$z=re^{i\theta}$$ và $$w=se^{i\varphi}$$ với $$r,s>0$$ thì

$$
zw=rs\,e^{i(\theta+\varphi)},\qquad \frac{z}{w}=\frac{r}{s}\,e^{i(\theta-\varphi)},\qquad z^{-1}=\frac1r\,e^{-i\theta}.
$$

Do đó $$\lvert zw\rvert=\lvert z\rvert\lvert w\rvert$$ và, như các tập hợp, $$\arg(zw)=\arg z+\arg w$$, $$\arg(z/w)=\arg z-\arg w$$. Phép $$z\mapsto wz$$ là phép quay quanh $$0$$ một góc $$\arg w$$ kết hợp với phép vị tự tâm $$0$$ tỉ số $$\lvert w\rvert$$.
</div>

<div class="textbook-proof" markdown="1">
Các công thức là hệ quả trực tiếp của mục 1 và 2 trong Định lý 1: $$zw=rs\,e^{i\theta}e^{i\varphi}=rs\,e^{i(\theta+\varphi)}$$, và $$z/w=z\cdot w^{-1}$$ với $$w^{-1}=s^{-1}e^{-i\varphi}$$. Vì $$rs>0$$, góc $$\theta+\varphi$$ là một argument của $$zw$$. Mọi argument của $$zw$$ khác nó một bội của $$2\pi$$, nên $$\arg(zw)=\arg z+\arg w$$ với phép cộng tập hợp (lớp ghép). Phát biểu hình học theo từ định nghĩa phép nhân với $$w$$ trên các điểm $$re^{i\theta}$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Cảnh báo về argument chính.** Đẳng thức $$\operatorname{Arg}(zw)=\operatorname{Arg} z+\operatorname{Arg} w$$ nói chung *sai*; chỉ đúng sai khác một bội nguyên của $$2\pi$$, cụ thể $$\operatorname{Arg}(zw)=\operatorname{Arg} z+\operatorname{Arg} w+2\pi k$$ với $$k\in\{-1,0,1\}$$. Ví dụ $$z=w=e^{3\pi i/4}$$ có $$\operatorname{Arg} z+\operatorname{Arg} w=3\pi/2\notin(-\pi,\pi]$$, trong khi $$zw=e^{3\pi i/2}=-i$$ có $$\operatorname{Arg}(zw)=-\pi/2$$, tức $$k=-1$$. Tương tự $$z=w=-1$$ cho $$\operatorname{Arg} z+\operatorname{Arg} w=2\pi$$ nhưng $$\operatorname{Arg}(1)=0$$.
</div>

## Công thức de Moivre

<div class="textbook-theorem" markdown="1">
**Định lý 3 (de Moivre).** Với mọi $$\theta\in\mathbb{R}$$ và $$n\in\mathbb{Z}$$,

$$
(\cos\theta+i\sin\theta)^n=\cos n\theta+i\sin n\theta,\qquad\text{tức }(e^{i\theta})^n=e^{in\theta}.
$$

Do đó nếu $$z=re^{i\theta}$$ thì $$z^n=r^ne^{in\theta}$$ với mọi $$n\in\mathbb{Z}$$.
</div>

<div class="textbook-proof" markdown="1">
Với $$n\ge0$$ quy nạp: $$n=0$$ hiển nhiên; nếu đúng với $$n$$ thì $$(e^{i\theta})^{n+1}=e^{in\theta}e^{i\theta}=e^{i(n+1)\theta}$$ theo Định lý 1. Với $$n<0$$: $$(e^{i\theta})^{n}=\big((e^{i\theta})^{-1}\big)^{-n}=(e^{-i\theta})^{-n}=e^{i(-n)(-\theta)}=e^{in\theta}$$ nhờ trường hợp $$-n>0$$ vừa chứng minh.
</div>

## Ví dụ minh hoạ

<div class="textbook-example" markdown="1">
**Chuyển sang dạng cực.** Với $$z=-\sqrt3+i$$: $$r=\sqrt{3+1}=2$$; điểm nằm ở góc phần tư thứ hai ($$x<0$$, $$y>0$$) nên $$\operatorname{Arg} z=\arctan(-1/\sqrt3)+\pi=-\pi/6+\pi=5\pi/6$$. Vậy $$z=2e^{5\pi i/6}$$. Với $$z=-1-i$$: $$r=\sqrt2$$ và điểm ở góc phần tư thứ ba nên $$\operatorname{Arg} z=\arctan(1)-\pi=-3\pi/4$$.
</div>

<div class="textbook-example" markdown="1">
**Luỹ thừa lớn.** Tính $$(1+i)^{10}$$. Ta có $$1+i=\sqrt2\,e^{i\pi/4}$$, nên

$$
(1+i)^{10}=(\sqrt2)^{10}e^{10\pi i/4}=32\,e^{5\pi i/2}=32\,e^{i\pi/2}=32i.
$$

Kiểm tra bằng đại số: $$(1+i)^2=2i$$, do đó $$(1+i)^{10}=(2i)^5=32i^5=32i$$.
</div>

<div class="textbook-example" markdown="1">
**Biểu diễn $$\cos3\theta$$.** Khai triển $$(\cos\theta+i\sin\theta)^3$$ bằng nhị thức:

$$
\cos3\theta+i\sin3\theta=\cos^3\theta+3i\cos^2\theta\sin\theta-3\cos\theta\sin^2\theta-i\sin^3\theta.
$$

So sánh phần thực: $$\cos3\theta=\cos^3\theta-3\cos\theta\sin^2\theta=4\cos^3\theta-3\cos\theta$$ (dùng $$\sin^2\theta=1-\cos^2\theta$$). So sánh phần ảo: $$\sin3\theta=3\cos^2\theta\sin\theta-\sin^3\theta$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 4 (Tổng lượng giác).** Nếu $$\theta\notin2\pi\mathbb{Z}$$ và $$n\ge1$$ thì

$$
\sum_{k=1}^{n}e^{ik\theta}=e^{i(n+1)\theta/2}\,\frac{\sin(n\theta/2)}{\sin(\theta/2)}.
$$

Lấy phần thực và phần ảo:

$$
\sum_{k=1}^{n}\cos k\theta=\frac{\sin(n\theta/2)\cos((n+1)\theta/2)}{\sin(\theta/2)},\qquad
\sum_{k=1}^{n}\sin k\theta=\frac{\sin(n\theta/2)\sin((n+1)\theta/2)}{\sin(\theta/2)}.
$$

</div>

<div class="textbook-proof" markdown="1">
Vì $$q=e^{i\theta}\ne1$$, tổng cấp số nhân bằng $$q\dfrac{q^n-1}{q-1}$$. Dùng $$e^{i\gamma}-1=e^{i\gamma/2}(e^{i\gamma/2}-e^{-i\gamma/2})=2i\,e^{i\gamma/2}\sin(\gamma/2)$$ cho $$\gamma=n\theta$$ và $$\gamma=\theta$$:

$$
e^{i\theta}\frac{2i\,e^{in\theta/2}\sin(n\theta/2)}{2i\,e^{i\theta/2}\sin(\theta/2)}=e^{i(n+1)\theta/2}\frac{\sin(n\theta/2)}{\sin(\theta/2)}.
$$

Mẫu số $$\sin(\theta/2)\ne0$$ vì $$\theta\notin2\pi\mathbb{Z}$$. Phần thực và phần ảo của thừa số $$e^{i(n+1)\theta/2}$$ cho hai công thức còn lại.
</div>

## Minh hoạ

Nhập một số phức $$z$$, tăng số mũ $$k$$ và quan sát các luỹ thừa $$z,z^2,\dots,z^k$$: chúng nằm trên một đường xoắn ốc; khi $$\lvert z\rvert=1$$ chúng nằm trên đường tròn đơn vị.

{% include interactive-frame.html
  title="Dạng cực và các luỹ thừa của z"
  description="Kéo điểm z hoặc nhập số; chọn số mũ k bằng thanh trượt."
  path="interactives/chapter00/complex_plane.html?tab=polar"
  height="640px"
%}

## Bài tập

1. Viết $$1-\sqrt3\,i$$ dưới dạng cực.
2. Tính $$\dfrac{(1+i\sqrt3)^{12}}{(1-i)^{8}}$$.
3. Dùng công thức de Moivre biểu diễn $$\cos4\theta$$ và $$\sin4\theta$$ qua $$\cos\theta$$ và $$\sin\theta$$.
4. Với $$z=w=e^{3\pi i/4}$$, tìm số nguyên $$k$$ sao cho $$\operatorname{Arg}(zw)=\operatorname{Arg} z+\operatorname{Arg} w+2\pi k$$.
5. Chứng minh công thức tổng $$\sum_{k=1}^{n}\sin k\theta$$ trong Định lý 4 cho $$n=5$$, $$\theta=\pi/3$$ bằng cách tính trực tiếp hai vế.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$r=\sqrt{1+3}=2$$; điểm ở góc phần tư thứ tư, $$\operatorname{Arg}=\arctan(-\sqrt3)=-\pi/3$$. Vậy $$1-\sqrt3\,i=2e^{-i\pi/3}$$.
2. $$1+i\sqrt3=2e^{i\pi/3}$$ nên $$(1+i\sqrt3)^{12}=2^{12}e^{4\pi i}=4096$$. Còn $$1-i=\sqrt2e^{-i\pi/4}$$ nên $$(1-i)^8=16e^{-2\pi i}=16$$. Thương bằng $$4096/16=256$$.
3. Khai triển $$(c+is)^4=c^4+4ic^3s-6c^2s^2-4ics^3+s^4$$ với $$c=\cos\theta$$, $$s=\sin\theta$$. Phần thực: $$\cos4\theta=c^4-6c^2s^2+s^4=8c^4-8c^2+1$$. Phần ảo: $$\sin4\theta=4c^3s-4cs^3=\sin\theta\,(8c^3-4c)$$.
4. $$\operatorname{Arg} z=3\pi/4$$ nên $$\operatorname{Arg} z+\operatorname{Arg} w=3\pi/2$$; $$zw=e^{3\pi i/2}=-i$$ có $$\operatorname{Arg}(zw)=-\pi/2=3\pi/2-2\pi$$. Vậy $$k=-1$$.
5. Vế trái: $$\sin60^\circ+\sin120^\circ+\sin180^\circ+\sin240^\circ+\sin300^\circ=\tfrac{\sqrt3}2+\tfrac{\sqrt3}2+0-\tfrac{\sqrt3}2-\tfrac{\sqrt3}2=0$$. Vế phải có thừa số $$\sin((n+1)\theta/2)=\sin\pi=0$$, nên cũng bằng $$0$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$z=re^{i\theta}$$ với $$r=\lvert z\rvert$$; $$\arg z$$ là tập $$\theta_0+2\pi\mathbb{Z}$$, còn $$\operatorname{Arg} z\in(-\pi,\pi]$$ là giá trị chính.
- $$e^{i\alpha}e^{i\beta}=e^{i(\alpha+\beta)}$$: nhân hai số phức là nhân mô-đun và cộng argument, tức một phép quay cộng co giãn.
- $$(e^{i\theta})^n=e^{in\theta}$$ (de Moivre); $$\operatorname{Arg}$$ không cộng được, chỉ cộng được $$\arg$$ như các tập.

</div>

Bài sau dùng dạng cực để giải phương trình $$z^n=w$$ và tìm căn bậc $$n$$ của số phức.
