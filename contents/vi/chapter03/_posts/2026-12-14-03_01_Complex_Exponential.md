---
layout: post
title: "Hàm mũ phức"
chapter: '03'
order: 1
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Định nghĩa e^z bằng chuỗi luỹ thừa, công thức cộng e^(z+w) = e^z·e^w, công thức Euler, tính tuần hoàn chu kỳ 2πi và ảnh của các dải ngang qua hàm mũ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- định nghĩa $$e^z$$ bằng chuỗi luỹ thừa và chứng minh công thức cộng $$e^{z+w}=e^ze^w$$;
- viết $$e^{x+iy}=e^x(\cos y+i\sin y)$$ và đọc ra mô-đun, argument của $$e^z$$;
- chứng minh $$e^z=1$$ khi và chỉ khi $$z\in2\pi i\mathbb{Z}$$, và giải các phương trình dạng $$e^z=w$$;
- mô tả ảnh của đường ngang, đường dọc và của dải ngang cao $$2\pi$$ qua hàm mũ.

</div>

Trên trục thực, $$e^x$$ tăng ngặt và có hàm ngược $$\ln x$$. Trong mặt phẳng phức, hàm mũ vẫn giữ công thức cộng và đạo hàm bằng chính nó, nhưng mất tính đơn ánh: nó lặp lại sau mỗi bước $$2\pi i$$. Toàn bộ chuyện "nhánh" của chương này bắt nguồn từ đó.

## Định nghĩa và công thức cộng

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm mũ phức).** Với $$z\in\mathbb{C}$$,

$$
e^z=\exp z=\sum_{n=0}^{\infty}\frac{z^n}{n!}=1+z+\frac{z^2}{2!}+\frac{z^3}{3!}+\cdots
$$

</div>

Theo tiêu chuẩn tỷ số, $$\lvert z\rvert^{n+1}/(n+1)!\,:\,\lvert z\rvert^n/n!=\lvert z\rvert/(n+1)\to0$$, nên chuỗi có bán kính hội tụ $$R=\infty$$. Theo bài 02-05, $$\exp$$ chỉnh hình trên $$\mathbb{C}$$ và đạo hàm từng số hạng cho

$$
(e^z)'=\sum_{n=1}^{\infty}\frac{nz^{n-1}}{n!}=\sum_{m=0}^{\infty}\frac{z^m}{m!}=e^z .
$$

Hàm chỉnh hình trên cả $$\mathbb{C}$$ gọi là *hàm nguyên* (entire). Với $$z=x$$ thực, chuỗi trùng chuỗi Taylor của $$e^x$$, nên định nghĩa mở rộng hàm mũ thực.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Công thức cộng).** Với mọi $$z,w\in\mathbb{C}$$: $$e^{z+w}=e^ze^w$$. Nói riêng $$e^ze^{-z}=1$$, nên $$e^z\ne0$$ với mọi $$z$$.
</div>

<div class="textbook-proof" markdown="1">
Cố định $$c\in\mathbb{C}$$ và đặt $$g(z)=e^ze^{c-z}$$. Theo quy tắc tích và quy tắc chuỗi (bài 02-01),

$$
g'(z)=e^ze^{c-z}-e^ze^{c-z}=0
$$

trên miền $$\mathbb{C}$$, nên $$g$$ là hằng (Định lý 5 của bài 02-01): $$g(z)=g(0)=e^c$$. Lấy $$c=z+w$$ ta được $$e^ze^{w}=e^{z+w}$$. Lấy $$w=-z$$ ta được $$e^ze^{-z}=e^0=1$$.
</div>

## Công thức Euler, mô-đun và argument

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Công thức Euler).** Với $$y\in\mathbb{R}$$: $$e^{iy}=\cos y+i\sin y$$. Do đó với $$z=x+iy$$,

$$
e^{z}=e^x(\cos y+i\sin y),\qquad \lvert e^z\rvert=e^{\operatorname{Re} z},\qquad \arg e^z=\operatorname{Im} z+2\pi k .
$$

</div>

<div class="textbook-proof" markdown="1">
Chuỗi của $$e^{iy}$$ hội tụ tuyệt đối nên được tách số hạng chẵn, lẻ. Vì $$i^{2m}=(-1)^m$$ và $$i^{2m+1}=i(-1)^m$$,

$$
e^{iy}=\sum_{m=0}^\infty\frac{(-1)^my^{2m}}{(2m)!}+i\sum_{m=0}^\infty\frac{(-1)^my^{2m+1}}{(2m+1)!}=\cos y+i\sin y .
$$

Theo Định lý 1, $$e^{x+iy}=e^xe^{iy}$$. Vì $$\lvert\cos y+i\sin y\rvert=1$$ và $$e^x>0$$, ta đọc được mô-đun và argument.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $$e^{2+i\pi/3}=e^2\left(\tfrac12+i\tfrac{\sqrt3}{2}\right)\approx3{,}6945+6{,}3991i$$. Mô-đun là $$e^2\approx7{,}389$$, argument là $$\pi/3$$. Còn $$e^{i\pi}=-1$$ và $$e^{2\pi i}=1$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 ($$\lvert e^{z^2}\rvert$$).** Với $$z=x+iy$$, $$z^2=x^2-y^2+2ixy$$ nên $$\lvert e^{z^2}\rvert=e^{x^2-y^2}$$. Trên trục thực hàm này tăng rất nhanh, nhưng trên trục ảo nó bằng $$e^{-y^2}$$ và tiến về $$0$$. Một hàm nguyên có thể lớn theo hướng này và nhỏ theo hướng khác.
</div>

## Tính tuần hoàn

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Chu kỳ $$2\pi i$$).** $$e^z=1$$ khi và chỉ khi $$z=2\pi ik$$ với $$k\in\mathbb{Z}$$. Do đó $$e^z=e^w$$ khi và chỉ khi $$z-w\in2\pi i\mathbb{Z}$$.
</div>

<div class="textbook-proof" markdown="1">
Nếu $$z=2\pi ik$$ thì $$e^z=\cos2\pi k+i\sin2\pi k=1$$. Ngược lại, nếu $$e^{x+iy}=1$$ thì $$e^x=\lvert e^z\rvert=1$$, nên $$x=0$$. Khi đó $$\cos y=1$$ và $$\sin y=0$$, nên $$y=2\pi k$$. Phần sau: theo Định lý 1, $$e^z=e^w$$ tương đương $$e^{z-w}=1$$.
</div>

Hàm mũ thực đơn ánh; hàm mũ phức thì không. Mỗi giá trị $$w\ne0$$ được lấy tại vô số điểm, cách nhau $$2\pi i$$ theo phương dọc.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (giải $$e^z=w$$).**

- $$e^z=-2$$: viết $$-2=2e^{i\pi}$$, cần $$e^x=2$$ và $$y=\pi+2\pi k$$. Nghiệm: $$z=\ln2+i(2k+1)\pi$$, $$k\in\mathbb{Z}$$.
- $$e^z=1+i$$: $$\lvert1+i\rvert=\sqrt2$$, $$\arg(1+i)=\pi/4+2\pi k$$. Nghiệm: $$z=\ln\sqrt2+i\left(\tfrac\pi4+2\pi k\right)\approx0{,}3466+i(0{,}7854+6{,}2832k)$$.
- $$e^z=0$$: vô nghiệm theo Định lý 1.
</div>

## Ảnh của đường thẳng và dải ngang

Từ $$e^{x+iy}=e^xe^{iy}$$:

- đường ngang $$y=b$$ có ảnh là tia mở $$\{\rho e^{ib}:\rho>0\}$$, đi từ gần $$0$$ (khi $$x\to-\infty$$) ra vô cùng;
- đoạn dọc $$\{a+iy: y_0\le y\le y_0+2\pi\}$$ có ảnh là đường tròn bán kính $$e^a$$, đi đúng một vòng ngược chiều kim đồng hồ.

Tia và đường tròn tâm $$0$$ vuông góc, đúng như tính bảo giác của bài 02-03, vì $$(e^z)'=e^z\ne0$$.

<div class="textbook-theorem" markdown="1">
**Định lý 4 (Ảnh của dải ngang).** Với mỗi $$a\in\mathbb{R}$$, đặt $$S_a=\{z: a<\operatorname{Im} z\le a+2\pi\}$$. Hàm mũ là song ánh từ $$S_a$$ lên $$\mathbb{C}\setminus\{0\}$$. Dải mở $$\{a<\operatorname{Im} z<a+2\pi\}$$ được ánh xạ song ánh lên $$\mathbb{C}$$ bỏ đi tia đóng $$\{\rho e^{ia}:\rho\ge0\}$$.
</div>

<div class="textbook-proof" markdown="1">
Toàn ánh: cho $$w\ne0$$, viết $$w=\rho e^{i\varphi}$$ với $$\rho>0$$ và chọn $$\varphi\in(a,a+2\pi]$$ (luôn được, vì các argument của $$w$$ cách nhau $$2\pi$$). Khi đó $$z=\ln\rho+i\varphi\in S_a$$ và $$e^z=w$$. Đơn ánh: nếu $$z,w\in S_a$$ và $$e^z=e^w$$ thì $$z-w\in2\pi i\mathbb{Z}$$ theo Định lý 3, mà $$\lvert\operatorname{Im}(z-w)\rvert<2\pi$$, nên $$z=w$$. Với dải mở, $$\varphi$$ chạy trong khoảng mở $$(a,a+2\pi)$$, nên tia có argument $$a$$ không được phủ.
</div>

Dải $$S_{-\pi}=\{-\pi<\operatorname{Im} z\le\pi\}$$ gọi là *dải cơ bản*. Ở bài 03-03, nghịch đảo của $$\exp$$ trên dải này là nhánh chính của logarit.

<div class="textbook-example" markdown="1">
**Ví dụ 4 (dải cao hơn $$2\pi$$).** Hình chữ nhật $$[0,1]\times[0,3\pi]$$ có ảnh là vành khăn $$1\le\lvert w\rvert\le e$$, nhưng phần có argument trong $$[0,\pi]$$ bị phủ hai lần: điểm $$z$$ và $$z+2\pi i$$ cho cùng ảnh. Minh hoạ dưới đây đếm số lần phủ khi bạn kéo dài dải.
</div>

## Phản ví dụ: $$e^{\bar z}$$

<div class="textbook-example" markdown="1">
**Ví dụ 5.** $$f(z)=e^{\bar z}=e^x(\cos y-i\sin y)$$, tức $$f=\overline{e^z}$$. Ta có $$u=e^x\cos y$$, $$v=-e^x\sin y$$, nên $$u_x=e^x\cos y$$ và $$v_y=-e^x\cos y$$. Phương trình $$u_x=v_y$$ đòi $$\cos y=0$$; phương trình $$u_y=-v_x$$ đòi $$-e^x\sin y=e^x\sin y$$, tức $$\sin y=0$$. Hai điều kiện không đồng thời xảy ra, nên $$e^{\bar z}$$ không khả vi phức tại điểm nào, dù nó trơn theo nghĩa thực.
</div>

## Minh hoạ

Thẻ "Ảnh của lưới" vẽ lưới chữ nhật trong một dải ngang và ảnh của nó qua $$e^z$$. Kéo chiều cao dải vượt $$2\pi$$ để thấy các đường tròn bị phủ lặp; kéo điểm vàng để thấy mọi điểm cùng ảnh cách nhau $$2\pi i$$.

{% include interactive-frame.html
  title="Hàm mũ biến dải ngang thành mặt phẳng thủng"
  description="Lưới chữ nhật (trên) và ảnh qua e^z (dưới); đổi chiều cao dải và kéo điểm vàng."
  path="interactives/chapter03/elementary.html?tab=grid"
  height="660px"
%}

## Bài tập

1. Tính $$e^{1-i\pi/2}$$ và $$e^{-i\pi/4}\cdot e^{3i\pi/4}$$.
2. Giải $$e^z=-i$$ và $$e^{2z}=-1$$.
3. Chứng minh $$\lvert e^{iz}\rvert\le1$$ khi và chỉ khi $$\operatorname{Im} z\ge0$$.
4. Tìm ảnh qua $$e^z$$ của nửa dải $$\{x<0,\ 0<y<\pi\}$$.
5. Chứng minh $$\overline{e^z}=e^{\bar z}$$ bằng chuỗi luỹ thừa.
6. Chứng minh rằng nếu $$f$$ nguyên, $$f'=f$$ và $$f(0)=1$$ thì $$f=e^z$$. (Gợi ý: xét $$f(z)e^{-z}$$.)

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$e^{1-i\pi/2}=e\cdot(-i)=-ei\approx-2{,}7183i$$. Tích thứ hai bằng $$e^{i\pi/2}=i$$.
2. $$-i=e^{-i\pi/2}$$, nên $$z=i\left(-\tfrac\pi2+2\pi k\right)$$. Với $$e^{2z}=-1$$: $$2z=i(\pi+2\pi k)$$, nên $$z=i\left(\tfrac\pi2+\pi k\right)$$.
3. $$iz=-y+ix$$ nên $$\lvert e^{iz}\rvert=e^{-y}$$, và $$e^{-y}\le1\iff y\ge0$$.
4. Đường ngang $$y=b\in(0,\pi)$$ với $$x<0$$ có ảnh là đoạn $$\{\rho e^{ib}:0<\rho<1\}$$. Hợp lại: nửa trên của đĩa đơn vị, $$\{\lvert w\rvert<1,\ \operatorname{Im} w>0\}$$.
5. $$\overline{\sum z^n/n!}=\sum\bar z^n/n!$$ vì liên hợp liên tục và giao hoán với phép cộng, phép nhân.
6. $$g=fe^{-z}$$ có $$g'=f'e^{-z}-fe^{-z}=0$$, nên $$g\equiv g(0)=1$$, tức $$f=e^z$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$e^z=\sum z^n/n!$$ là hàm nguyên, $$(e^z)'=e^z$$, $$e^{z+w}=e^ze^w$$, và $$e^z\ne0$$.
- $$e^{x+iy}=e^x(\cos y+i\sin y)$$: mô-đun $$e^x$$, argument $$y$$.
- $$e^z=e^w\iff z-w\in2\pi i\mathbb{Z}$$: hàm mũ tuần hoàn chu kỳ $$2\pi i$$.
- Mỗi dải $$a<\operatorname{Im} z\le a+2\pi$$ được ánh xạ song ánh lên $$\mathbb{C}\setminus\{0\}$$; đường ngang thành tia, đường dọc thành đường tròn.

</div>

Bài sau dùng $$e^{iz}$$ để định nghĩa $$\sin z$$, $$\cos z$$ và thấy chúng không còn bị chặn.
