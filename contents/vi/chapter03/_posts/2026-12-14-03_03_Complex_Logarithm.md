---
layout: post
title: "Logarit phức và nhánh chính"
chapter: '03'
order: 3
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Logarit đa trị log z = ln|z| + i arg z, nhánh chính Log z với lát cắt (−∞, 0], đạo hàm 1/z, các nhánh khác, không có nhánh liên tục trên ℂ ∖ {0}, và khi nào Log(zw) ≠ Log z + Log w."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- liệt kê mọi giá trị của $$\log z$$ và tính nhánh chính $$\operatorname{Log} z$$;
- chứng minh $$\operatorname{Log}$$ chỉnh hình trên $$\mathbb{C}\setminus(-\infty,0]$$ với đạo hàm $$1/z$$;
- chứng minh không có nhánh liên tục của $$\log$$ trên $$\mathbb{C}\setminus\{0\}$$;
- dựng nhánh với lát cắt theo một tia bất kỳ và biết khi nào $$\operatorname{Log}(zw)=\operatorname{Log} z+\operatorname{Log} w$$.

</div>

Theo bài 03-01, phương trình $$e^w=z$$ với $$z\ne0$$ có vô số nghiệm, cách nhau $$2\pi i$$. Muốn có một *hàm* logarit, ta phải chọn một nghiệm cho mỗi $$z$$, và chọn sao cho kết quả liên tục. Bài này cho thấy cách chọn đó luôn phải trả giá bằng một lát cắt.

## Logarit đa trị

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Logarit đa trị).** Với $$z\ne0$$, $$\log z$$ là tập mọi $$w$$ thoả $$e^w=z$$:

$$
\log z=\{\ln\lvert z\rvert+i(\operatorname{Arg} z+2\pi k): k\in\mathbb{Z}\}=\ln\lvert z\rvert+i\arg z .
$$

</div>

Công thức suy từ Định lý 2 và 3 của bài 03-01: $$e^{x+iy}=z$$ khi và chỉ khi $$e^x=\lvert z\rvert$$ và $$y$$ là một argument của $$z$$. Phần thực của mọi giá trị đều là $$\ln\lvert z\rvert$$; chỉ phần ảo là đa trị.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $$\log(-1)=\{(2k+1)\pi i\}$$, $$\log i=\{i(\tfrac\pi2+2\pi k)\}$$, $$\log1=\{2\pi ik\}$$. Như vậy ngay cả $$\log1$$ cũng có vô số giá trị, trong đó chỉ một giá trị bằng $$0$$.
</div>

## Nhánh của logarit, nhánh chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Nhánh, nhánh chính).** Cho $$U\subset\mathbb{C}\setminus\{0\}$$ mở. Một *nhánh của $$\log$$ trên $$U$$* là hàm liên tục $$L:U\to\mathbb{C}$$ với $$e^{L(z)}=z$$ cho mọi $$z\in U$$. *Nhánh chính* là

$$
\operatorname{Log} z=\ln\lvert z\rvert+i\operatorname{Arg} z,\qquad \operatorname{Arg} z\in(-\pi,\pi],
$$

xác định trên $$\mathbb{C}\setminus\{0\}$$ và là một nhánh trên $$\Omega_0=\mathbb{C}\setminus(-\infty,0]$$. Nửa trục $$(-\infty,0]$$ gọi là *lát cắt* của nhánh chính.
</div>

$$\operatorname{Log}$$ là nghịch đảo của $$\exp$$ trên dải cơ bản $$-\pi<\operatorname{Im} w\le\pi$$ (Định lý 4 của bài 03-01). Trên lát cắt, $$\operatorname{Log}$$ vẫn có giá trị nhưng không liên tục: với $$x<0$$,

$$
\lim_{\varepsilon\to0^+}\operatorname{Log}(x+i\varepsilon)=\ln\lvert x\rvert+i\pi,\qquad \lim_{\varepsilon\to0^+}\operatorname{Log}(x-i\varepsilon)=\ln\lvert x\rvert-i\pi .
$$

Hai bờ lát cắt chênh nhau đúng $$2\pi i$$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 ($$\operatorname{Log}$$ chỉnh hình).** $$\operatorname{Log}$$ chỉnh hình trên $$\Omega_0=\mathbb{C}\setminus(-\infty,0]$$ và $$(\operatorname{Log} z)'=1/z$$.
</div>

*Ý tưởng chứng minh.* Trước hết chứng minh $$\operatorname{Arg}$$ liên tục trên $$\Omega_0$$ bằng một công thức tường minh. Sau đó dùng $$e^{\operatorname{Log} z}=z$$ và đạo hàm của hàm ngược.

<div class="textbook-proof" markdown="1">
*Liên tục.* Với $$z=x+iy\in\Omega_0$$ ta có $$\lvert z\rvert+x>0$$, và

$$
\operatorname{Arg} z=2\arctan\frac{y}{\lvert z\rvert+x}.
$$

Thật vậy, nếu $$z=re^{i\theta}$$ với $$\theta\in(-\pi,\pi)$$ thì $$\dfrac{y}{r+x}=\dfrac{\sin\theta}{1+\cos\theta}=\tan\dfrac\theta2$$ và $$\tfrac\theta2\in(-\tfrac\pi2,\tfrac\pi2)$$. Vế phải liên tục trên $$\Omega_0$$, nên $$\operatorname{Log}$$ liên tục trên $$\Omega_0$$.

*Khả vi.* Cố định $$z\in\Omega_0$$, đặt $$w=\operatorname{Log} z$$ và với $$h\ne0$$ nhỏ đặt $$w_h=\operatorname{Log}(z+h)$$. Vì $$\operatorname{Log}$$ đơn ánh nên $$w_h\ne w$$, và vì $$\operatorname{Log}$$ liên tục nên $$w_h\to w$$ khi $$h\to0$$. Do đó

$$
\frac{\operatorname{Log}(z+h)-\operatorname{Log} z}{h}=\frac{w_h-w}{e^{w_h}-e^{w}}\longrightarrow\frac{1}{(e^w)'}=\frac1{e^w}=\frac1z .
$$

</div>

## Mọi nhánh sai khác một hằng số $$2\pi ik$$

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Nếu $$L_1,L_2$$ là hai nhánh của $$\log$$ trên một miền $$U$$ (mở, liên thông) thì có $$k\in\mathbb{Z}$$ với $$L_1-L_2\equiv2\pi ik$$ trên $$U$$. Mọi nhánh đều chỉnh hình với đạo hàm $$1/z$$.
</div>

<div class="textbook-proof" markdown="1">
$$e^{L_1-L_2}=z/z=1$$ nên $$g=(L_1-L_2)/(2\pi i)$$ nhận giá trị nguyên (Định lý 3 của bài 03-01). $$g$$ liên tục, $$U$$ liên thông, và tập giá trị nguyên là rời rạc, nên $$g$$ là hằng (Chương 01: ảnh liên tục của tập liên thông là liên thông). Về đạo hàm: quanh mỗi $$z_0\in U$$, chọn tia $$\rho$$ từ gốc không đi qua $$z_0$$; nhánh $$\log_\alpha$$ dưới đây chỉnh hình trên $$\mathbb{C}\setminus\rho$$ với đạo hàm $$1/z$$, và trên một đĩa nhỏ quanh $$z_0$$, $$L$$ bằng $$\log_\alpha$$ cộng một hằng số.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Nhánh với lát cắt theo tia $$\alpha$$).** Với $$\alpha\in\mathbb{R}$$, gọi $$\arg_\alpha z$$ là argument duy nhất trong $$(\alpha,\alpha+2\pi]$$ và đặt $$\log_\alpha z=\ln\lvert z\rvert+i\arg_\alpha z$$. Lát cắt là tia đóng $$\{\rho e^{i\alpha}:\rho\ge0\}$$.
</div>

Ta có $$\log_\alpha z=\operatorname{Log}\big(ze^{-i(\alpha+\pi)}\big)+i(\alpha+\pi)$$: phép quay $$z\mapsto ze^{-i(\alpha+\pi)}$$ đưa tia $$\alpha$$ về nửa trục âm. Do đó $$\log_\alpha$$ chỉnh hình ngoài tia $$\alpha$$, với đạo hàm $$1/z$$. Nhánh chính ứng với $$\alpha=-\pi$$.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Nhánh có lát cắt là nửa trục ảo âm ứng với $$\alpha=-\pi/2$$, argument trong $$(-\tfrac\pi2,\tfrac{3\pi}2]$$. Với nhánh này, $$\log_{-\pi/2}(-1)=i\pi$$ và $$\log_{-\pi/2}(-1-i)=\ln\sqrt2+\tfrac{5\pi}{4}i$$, trong khi $$\operatorname{Log}(-1-i)=\ln\sqrt2-\tfrac{3\pi}4i\approx0{,}3466-2{,}3562i$$. Hai giá trị sai khác $$2\pi i$$. Nhánh này liên tục trên cả nửa trục thực âm, nơi nhánh chính bị cắt.
</div>

## Không có logarit liên tục quanh gốc

<div class="textbook-theorem" markdown="1">
**Định lý 3.** Không có nhánh liên tục của $$\log$$ trên đường tròn đơn vị $$C(0,1)$$. Do đó không có nhánh nào trên $$\mathbb{C}\setminus\{0\}$$, cũng như trên bất kỳ tập mở nào chứa một đường tròn bao quanh gốc.
</div>

<div class="textbook-proof" markdown="1">
Giả sử $$L$$ liên tục trên $$C(0,1)$$ và $$e^{L(z)}=z$$. Cung $$A=C(0,1)\setminus\{-1\}$$ liên thông, và trên $$A$$ cả $$L$$ lẫn $$\operatorname{Log}$$ đều liên tục. Lập luận của Định lý 2 cho $$L-\operatorname{Log}\equiv2\pi ik$$ trên $$A$$. Cho $$\theta\to\pi^-$$ và $$\theta\to-\pi^+$$:

$$
L(-1)=\lim_{\theta\to\pi^-}\big(i\theta+2\pi ik\big)=i\pi+2\pi ik,\qquad L(-1)=\lim_{\theta\to-\pi^+}\big(i\theta+2\pi ik\big)=-i\pi+2\pi ik .
$$

Hai giá trị khác nhau $$2\pi i$$: mâu thuẫn.
</div>

Hệ quả: $$1/z$$ không có nguyên hàm trên $$\mathbb{C}\setminus\{0\}$$, vì một nguyên hàm $$F$$ của $$1/z$$ (chỉnh hình, nên liên tục) sẽ cho $$ze^{-F(z)}$$ có đạo hàm $$e^{-F}-z\cdot\tfrac1ze^{-F}=0$$, tức $$e^{F}=cz$$ với $$c\ne0$$, và $$F-\operatorname{Log} c$$ là một nhánh liên tục của $$\log$$. Chương 04 sẽ tính $$\oint_{C(0,1)}dz/z=2\pi i\ne0$$ và chứng minh: trên miền đơn liên không chứa $$0$$, nhánh của $$\log$$ luôn tồn tại.

### Video ngắn: Mặt Riemann 3D của Logarit Phức (31 giây)

Video 3D phong cách studio sáng minh họa trực tiếp vì sao đi một vòng quanh gốc $$0$$ đẩy giá trị của $$\log z$$ lên cao thêm một tầng $$2\pi i$$ trên mặt xoắn Riemann, trong khi một vòng kín không bao quanh gốc $$0$$ luôn quay về đúng tầng ban đầu.

{% include reel.html src="complex-log-studio3d.mp4" caption="Mặt xoắn Riemann 3D của Logarit Phức (31 giây): vòng quanh 0 cộng thêm 2πi mỗi lượt, vòng không ôm 0 trở về đúng tầng cũ." %}

## Đồng nhất thức nào còn đúng

<div class="textbook-theorem" markdown="1">
**Mệnh đề 4.** Với $$z,w\ne0$$:

1. $$e^{\operatorname{Log} z}=z$$ luôn đúng; $$\operatorname{Log}(e^z)=z$$ khi và chỉ khi $$-\pi<\operatorname{Im} z\le\pi$$.
2. $$\operatorname{Log}(zw)=\operatorname{Log} z+\operatorname{Log} w+2\pi iN$$ với $$N\in\{-1,0,1\}$$, và $$N=0$$ khi và chỉ khi $$\operatorname{Arg} z+\operatorname{Arg} w\in(-\pi,\pi]$$.
3. Dạng đa trị $$\log(zw)=\log z+\log w$$ (đẳng thức giữa hai tập) luôn đúng.
</div>

<div class="textbook-proof" markdown="1">
(1) Theo định nghĩa và Định lý 4 của bài 03-01. (2) Phần thực hai vế bằng $$\ln\lvert z\rvert+\ln\lvert w\rvert$$. Phần ảo: $$\operatorname{Arg} z+\operatorname{Arg} w\in(-2\pi,2\pi]$$ là một argument của $$zw$$, nên hiệu $$\operatorname{Arg} z+\operatorname{Arg} w-\operatorname{Arg}(zw)$$ là bội của $$2\pi$$. Hiệu này nằm trong $$(-3\pi,3\pi)$$, nên bằng $$-2\pi N$$ với $$N\in\{-1,0,1\}$$, và $$N=0$$ đúng khi tổng nằm trong $$(-\pi,\pi]$$. (3) $$e^{a+b}=e^ae^b$$, và mọi phần tử của $$\log(zw)$$ có dạng $$\operatorname{Log} z+\operatorname{Log} w+2\pi im$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (đồng nhất thức sai khi đổi nhánh).**

- $$z=w=-1$$: $$\operatorname{Log}(1)=0$$ nhưng $$\operatorname{Log}(-1)+\operatorname{Log}(-1)=2\pi i$$. Ở đây $$\operatorname{Arg} z+\operatorname{Arg} w=2\pi$$, nên $$N=-1$$.
- $$z=-1+i$$: $$\operatorname{Log}(z^2)=\operatorname{Log}(-2i)=\ln2-\tfrac{\pi}{2}i$$, còn $$2\operatorname{Log} z=\ln2+\tfrac{3\pi}2i$$.
- $$\operatorname{Log}(1/z)=-\operatorname{Log} z$$ đúng ngoài nửa trục âm, nhưng $$\operatorname{Log}\big(1/(-1)\big)=i\pi\ne-i\pi$$.
</div>

## Chuỗi luỹ thừa của $$\operatorname{Log}(1+z)$$

<div class="textbook-theorem" markdown="1">
**Mệnh đề 5.** Với $$\lvert z\rvert<1$$: $$\displaystyle\operatorname{Log}(1+z)=\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n}z^n$$.
</div>

<div class="textbook-proof" markdown="1">
Nếu $$\lvert z\rvert<1$$ thì $$\operatorname{Re}(1+z)>0$$, nên $$1+z\in\Omega_0$$ và vế trái chỉnh hình trên $$\mathbb{D}$$ với đạo hàm $$\dfrac1{1+z}$$. Chuỗi bên phải có bán kính hội tụ $$1$$, đạo hàm từng số hạng cho $$\sum_{n\ge1}(-1)^{n+1}z^{n-1}=\dfrac1{1+z}$$. Hiệu hai vế có đạo hàm $$0$$ trên đĩa và bằng $$0$$ tại $$z=0$$, nên bằng $$0$$.
</div>

## Minh hoạ

Thẻ "Nhánh và lát cắt" tô màu theo phần ảo của nhánh đã chọn; xoay góc $$\alpha$$ để lát cắt quay theo, và đọc giá trị ở hai bờ. Thẻ "Mặt Riemann của log" cho một điểm đi vòng quanh gốc: giá trị $$\log z$$ được theo dõi liên tục leo lên mỗi vòng $$2\pi i$$.

{% include interactive-frame.html
  title="Nhánh của logarit và lát cắt"
  description="Màu theo Im log_α z; xoay lát cắt và đọc bước nhảy 2πi giữa hai bờ."
  path="interactives/chapter03/elementary.html?tab=cut"
  height="660px"
%}

{% include interactive-frame.html
  title="Mặt Riemann của log"
  description="Mặt xoắn ốc (x, y, arg); kéo góc đã đi để thấy giá trị log leo từng tầng 2πi."
  path="interactives/chapter03/elementary.html?tab=surface"
  height="660px"
%}

## Bài tập

1. Tính $$\operatorname{Log}(-3)$$, $$\operatorname{Log}(1-i\sqrt3)$$ và mọi giá trị của $$\log(-e)$$.
2. Giải $$\operatorname{Log} z=2-\tfrac{i\pi}2$$ và $$\operatorname{Log} z=1+4i$$.
3. Tìm tập các $$z\ne0$$ để $$\operatorname{Log}(z^2)=2\operatorname{Log} z$$.
4. Với nhánh $$\log_{\pi/2}$$ (lát cắt là nửa trục ảo dương), tính $$\log_{\pi/2}(1)$$, $$\log_{\pi/2}(-1)$$ và $$\log_{\pi/2}(-i)$$.
5. Chứng minh rằng $$\operatorname{Log}$$ không liên tục tại mọi điểm của $$(-\infty,0)$$.
6. Tìm nhánh $$L$$ của $$\log$$ trên $$\mathbb{C}\setminus(-\infty,0]$$ thoả $$L(1)=2\pi i$$, và tính $$L(i)$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$\operatorname{Log}(-3)=\ln3+i\pi$$. $$1-i\sqrt3=2e^{-i\pi/3}$$ nên $$\operatorname{Log}=\ln2-\tfrac{i\pi}3$$. $$\log(-e)=\{1+(2k+1)\pi i\}$$.
2. $$z=e^2e^{-i\pi/2}=-e^2i$$, hợp lệ vì $$-\tfrac\pi2\in(-\pi,\pi]$$. Phương trình thứ hai vô nghiệm: $$\operatorname{Im}\operatorname{Log} z\in(-\pi,\pi]$$ mà $$4>\pi$$.
3. Theo Mệnh đề 4, cần $$2\operatorname{Arg} z\in(-\pi,\pi]$$, tức $$\operatorname{Arg} z\in(-\tfrac\pi2,\tfrac\pi2]$$: nửa mặt phẳng phải mở $$\operatorname{Re} z>0$$ cộng nửa trục ảo dương.
4. Argument trong $$(\tfrac\pi2,\tfrac{5\pi}2]$$: $$\log_{\pi/2}(1)=2\pi i$$, $$\log_{\pi/2}(-1)=\pi i$$, $$\log_{\pi/2}(-i)=\tfrac{3\pi}2i$$.
5. Tại $$x<0$$, giới hạn của $$\operatorname{Log}$$ từ nửa trên là $$\ln\lvert x\rvert+i\pi$$, từ nửa dưới là $$\ln\lvert x\rvert-i\pi$$.
6. Theo Định lý 2, $$L=\operatorname{Log}+2\pi ik$$; $$L(1)=2\pi i$$ cho $$k=1$$. Vậy $$L(i)=\tfrac{i\pi}2+2\pi i=\tfrac{5\pi}2i$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$\log z=\ln\lvert z\rvert+i\arg z$$ có vô số giá trị cách nhau $$2\pi i$$.
- $$\operatorname{Log} z=\ln\lvert z\rvert+i\operatorname{Arg} z$$ chỉnh hình trên $$\mathbb{C}\setminus(-\infty,0]$$, đạo hàm $$1/z$$; hai bờ lát cắt chênh $$2\pi i$$.
- Trên một miền, hai nhánh sai khác hằng số $$2\pi ik$$; nhánh $$\log_\alpha$$ có lát cắt theo tia góc $$\alpha$$.
- Không có nhánh liên tục trên một đường tròn quanh gốc; $$\operatorname{Log}(zw)=\operatorname{Log} z+\operatorname{Log} w$$ chỉ đúng khi $$\operatorname{Arg} z+\operatorname{Arg} w\in(-\pi,\pi]$$.

</div>

Bài sau dùng $$\log$$ để định nghĩa $$z^\alpha$$ và tìm hiểu điểm rẽ nhánh.
