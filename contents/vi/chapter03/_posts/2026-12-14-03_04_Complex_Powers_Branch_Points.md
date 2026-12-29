---
layout: post
title: "Luỹ thừa phức và điểm rẽ nhánh"
chapter: '03'
order: 4
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Định nghĩa z^α = e^(α log z), số giá trị của z^α theo α, giá trị của i^i, đạo hàm của nhánh chính, điểm rẽ nhánh, và cách chọn lát cắt cho √(z² − 1) và √(z(1 − z))."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính mọi giá trị và giá trị chính của $$z^\alpha$$, ví dụ $$i^i$$ và $$(1+i)^i$$;
- đếm số giá trị của $$z^\alpha$$ theo $$\alpha$$ (nguyên, hữu tỷ, còn lại);
- giải thích điểm rẽ nhánh bằng việc đi vòng quanh một điểm và nhân giá trị với $$e^{2\pi i\alpha}$$;
- dựng nhánh liên tục của $$\sqrt{z^2-1}$$ và $$\sqrt{z(1-z)}$$ với lát cắt cho trước, và ghi giá trị trên hai bờ lát cắt.

</div>

Với $$x>0$$ và $$\alpha$$ thực, $$x^\alpha=e^{\alpha\ln x}$$. Trong mặt phẳng phức ta làm y như vậy, chỉ thay $$\ln$$ bằng $$\log$$. Vì $$\log$$ đa trị nên $$z^\alpha$$ cũng đa trị, và số giá trị phụ thuộc vào $$\alpha$$.

## Định nghĩa và số giá trị

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Luỹ thừa phức).** Với $$z\ne0$$ và $$\alpha\in\mathbb{C}$$,

$$
z^\alpha=e^{\alpha\log z}=\{e^{\alpha(\operatorname{Log} z+2\pi ik)}:k\in\mathbb{Z}\}.
$$

*Giá trị chính* là $$e^{\alpha\operatorname{Log} z}$$. Khi nói "hàm $$z^\alpha$$" mà không ghi gì thêm, ta hiểu là nhánh chính, xác định trên $$\mathbb{C}\setminus\{0\}$$ và chỉnh hình trên $$\mathbb{C}\setminus(-\infty,0]$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Số giá trị của $$z^\alpha$$).** Cho $$z\ne0$$.

1. Nếu $$\alpha\in\mathbb{Z}$$, $$z^\alpha$$ có đúng một giá trị, trùng với luỹ thừa thông thường.
2. Nếu $$\alpha=p/q$$ tối giản với $$q\ge2$$, $$z^\alpha$$ có đúng $$q$$ giá trị, ứng với $$k=0,1,\dots,q-1$$.
3. Nếu $$\alpha$$ vô tỷ hoặc không thực, $$z^\alpha$$ có vô số giá trị.
</div>

<div class="textbook-proof" markdown="1">
Các giá trị là $$e^{\alpha\operatorname{Log} z}\,e^{2\pi i\alpha k}$$. Hai chỉ số $$k,k'$$ cho cùng giá trị khi và chỉ khi $$e^{2\pi i\alpha(k-k')}=1$$, tức $$\alpha(k-k')\in\mathbb{Z}$$ (Định lý 3 của bài 03-01). (1) Với $$\alpha$$ nguyên điều này luôn đúng, nên mọi $$k$$ cho cùng giá trị $$e^{\alpha\operatorname{Log} z}=(e^{\operatorname{Log} z})^\alpha=z^\alpha$$ theo công thức cộng. (2) Với $$\alpha=p/q$$ tối giản, $$p(k-k')/q\in\mathbb{Z}$$ khi và chỉ khi $$q\mid k-k'$$, nên có đúng $$q$$ lớp. (3) Nếu $$\alpha$$ vô tỷ hoặc không thực, $$\alpha m\in\mathbb{Z}$$ với $$m$$ nguyên chỉ khi $$m=0$$, nên các giá trị đôi một khác nhau.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 ($$i^i$$ là số thực).** $$\log i=i\left(\tfrac\pi2+2\pi k\right)$$, nên

$$
i^i=e^{i\cdot i(\pi/2+2\pi k)}=e^{-\pi/2-2\pi k},\qquad k\in\mathbb{Z}.
$$

Mọi giá trị đều thực dương. Giá trị chính ($$k=0$$) là $$e^{-\pi/2}\approx0{,}20788$$; với $$k=-1$$ ta được $$e^{3\pi/2}\approx111{,}318$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.**

- $$(1+i)^i=e^{i(\ln\sqrt2+i(\pi/4+2\pi k))}=e^{-\pi/4-2\pi k}\big(\cos(\ln\sqrt2)+i\sin(\ln\sqrt2)\big)$$. Giá trị chính $$\approx0{,}42883+0{,}15487i$$.
- $$2^i=e^{i\ln2}=\cos(\ln2)+i\sin(\ln2)\approx0{,}76924+0{,}63896i$$ (giá trị chính, có mô-đun $$1$$).
- $$(-8)^{1/3}$$ có ba giá trị $$2e^{i\pi/3}$$, $$2e^{i\pi}=-2$$, $$2e^{5i\pi/3}$$. Giá trị chính là $$1+i\sqrt3$$, *không* phải căn bậc ba thực $$-2$$. Nhiều ngôn ngữ lập trình dùng giá trị chính: trong Python, $$(-8)^{1/3}$$ với số phức cho $$1+1{,}732i$$.
- $$i^{1/3}$$ có ba giá trị $$e^{i\pi/6}=\tfrac{\sqrt3}2+\tfrac i2$$, $$e^{5i\pi/6}$$ và $$e^{3i\pi/2}=-i$$.
</div>

## Đạo hàm và các đồng nhất thức

<div class="textbook-theorem" markdown="1">
**Mệnh đề 2.** Nhánh chính $$z^\alpha=e^{\alpha\operatorname{Log} z}$$ chỉnh hình trên $$\Omega_0=\mathbb{C}\setminus(-\infty,0]$$ và

$$
\frac{d}{dz}z^\alpha=\alpha z^{\alpha-1},
$$

trong đó cả hai vế lấy nhánh chính.

</div>

<div class="textbook-proof" markdown="1">
Theo quy tắc chuỗi và Định lý 1 của bài 03-03: $$\dfrac{d}{dz}e^{\alpha\operatorname{Log} z}=e^{\alpha\operatorname{Log} z}\cdot\dfrac{\alpha}{z}=\alpha e^{\alpha\operatorname{Log} z}e^{-\operatorname{Log} z}=\alpha e^{(\alpha-1)\operatorname{Log} z}$$.
</div>

Với cùng một $$z$$ và cùng nhánh chính, $$z^\alpha z^\beta=e^{(\alpha+\beta)\operatorname{Log} z}=z^{\alpha+\beta}$$ vẫn đúng. Hai đồng nhất thức sau thì sai nói chung:

<div class="textbook-example" markdown="1">
**Ví dụ 3 (đồng nhất thức sai với nhánh chính).**

- $$(zw)^\alpha\ne z^\alpha w^\alpha$$: với $$z=w=-1$$, $$\alpha=\tfrac12$$, ta có $$(zw)^{1/2}=1^{1/2}=1$$ nhưng $$(-1)^{1/2}(-1)^{1/2}=i\cdot i=-1$$. Tổng quát $$(zw)^\alpha=z^\alpha w^\alpha e^{2\pi i\alpha N}$$ với $$N$$ như trong Mệnh đề 4 của bài 03-03.
- $$(z^\alpha)^\beta\ne z^{\alpha\beta}$$: $$\big((-1)^2\big)^{1/2}=1$$, còn $$(-1)^{2\cdot\frac12}=-1$$.
</div>

## Đi vòng quanh gốc và điểm rẽ nhánh

Cho $$z$$ chạy trên đường tròn $$z(t)=re^{i(\theta_0+t)}$$, $$t\in[0,2\pi]$$, và theo dõi giá trị $$r^\alpha e^{i\alpha(\theta_0+t)}$$, liên tục theo $$t$$. Khi $$t$$ tăng từ $$0$$ đến $$2\pi$$, điểm quay về chỗ cũ nhưng giá trị bị nhân với

$$
e^{2\pi i\alpha}.
$$

Với $$\alpha=\tfrac12$$, thừa số là $$-1$$: sau một vòng, $$\sqrt z$$ đổi dấu, sau hai vòng mới về giá trị cũ. Với $$\alpha=\tfrac13$$, thừa số là $$e^{2\pi i/3}$$, cần ba vòng. Với $$\log z$$, mỗi vòng cộng thêm $$2\pi i$$ và không bao giờ quay lại.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Điểm rẽ nhánh).** Cho một biểu thức đa trị $$F$$ (như $$\log$$, $$z^\alpha$$, $$\sqrt{p(z)}$$) có các nhánh chỉnh hình địa phương. Điểm $$z_0$$ là *điểm rẽ nhánh* của $$F$$ nếu với mọi đường tròn nhỏ $$C(z_0,r)$$, theo dõi liên tục một nhánh của $$F$$ dọc theo đường tròn một vòng không cho lại giá trị ban đầu. Điểm $$\infty$$ là điểm rẽ nhánh nếu $$0$$ là điểm rẽ nhánh của $$w\mapsto F(1/w)$$, tức là đi một vòng trên đường tròn rất lớn làm giá trị thay đổi.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** $$0$$ và $$\infty$$ là các điểm rẽ nhánh của $$\log z$$ và của $$z^\alpha$$ với $$\alpha\notin\mathbb{Z}$$. Không có điểm nào khác: quanh $$z_0\ne0$$, một đường tròn nhỏ không bao gốc, và trên đĩa chứa nó (không chứa $$0$$) có một nhánh chỉnh hình.
</div>

Một lát cắt hợp lệ phải ngăn mọi đường khép kín vòng quanh một điểm rẽ nhánh mà làm giá trị thay đổi. Với $$\log$$ và $$z^\alpha$$, lát cắt phải nối $$0$$ với $$\infty$$: một tia bất kỳ, hoặc một đường cong đi ra vô cùng.

### Video ngắn: Mặt Riemann 2 lá của $$\sqrt{z}$$ (22 giây)

Video 3D phong cách studio sáng cho thấy đi một vòng quanh điểm rẽ nhánh $$0$$ đưa $$\sqrt{1}$$ từ lá trên ($$+1$$) sang lá đối diện ($$-1$$), và cần đúng **2 vòng** quanh $$0$$ để đường đi khép kín trở lại lá ban đầu trên mặt Riemann 2 lá.

{% include reel.html src="sqrt-riemann-studio3d.mp4" caption="Mặt Riemann 2 lá của √z (22 giây): 1 vòng quanh 0 đổi dấu +1 → −1, 2 vòng khép kín trở về +1." %}

## Chọn lát cắt cho $$\sqrt{z^2-1}$$

Biểu thức $$\sqrt{z^2-1}=\sqrt{(z-1)(z+1)}$$ có điểm rẽ nhánh tại $$\pm1$$: đi một vòng nhỏ quanh $$1$$ chỉ làm $$\sqrt{z-1}$$ đổi dấu. Đi một vòng lớn bao cả hai điểm thì cả hai thừa số cùng đổi dấu, tích không đổi, nên $$\infty$$ *không* là điểm rẽ nhánh. Có hai cách cắt thông dụng.

<div class="textbook-example" markdown="1">
**Ví dụ 5 (lát cắt $$[-1,1]$$).** Đặt $$f(z)=\sqrt{z-1}\,\sqrt{z+1}$$, mỗi căn lấy nhánh chính. $$\sqrt{z-1}$$ có lát cắt $$(-\infty,1]$$, $$\sqrt{z+1}$$ có lát cắt $$(-\infty,-1]$$.

- Trên $$(-\infty,-1)$$ cả hai thừa số cùng đổi dấu khi băng qua trục thực, nên tích liên tục ở đó. Do đó $$f$$ chỉnh hình trên $$\mathbb{C}\setminus[-1,1]$$ và $$f^2=z^2-1$$.
- Trên $$(-1,1)$$ chỉ $$\sqrt{z-1}$$ nhảy: $$f(x\pm i0)=\pm i\sqrt{1-x^2}$$. Ví dụ $$f(0{,}5\pm i0)=\pm0{,}8660i$$.
- Một số giá trị: $$f(3)=\sqrt2\cdot2=2\sqrt2\approx2{,}8284$$, $$f(-3)=-2\sqrt2$$, $$f(2i)=i\sqrt5\approx2{,}2361i$$. Khi $$\lvert z\rvert$$ lớn, $$f(z)\approx z$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 6 (lát cắt $$(-\infty,-1]\cup[1,\infty)$$).** Đặt $$g(z)=\sqrt{1-z^2}$$ với căn chính. $$\sqrt{\,\cdot\,}$$ chính bị cắt khi $$1-z^2\in(-\infty,0]$$, tức $$z^2$$ thực và $$\ge1$$, tức $$z$$ thực với $$\lvert z\rvert\ge1$$. Vậy $$g$$ chỉnh hình trên $$\mathbb{C}\setminus\big((-\infty,-1]\cup[1,\infty)\big)$$, $$g(0)=1$$ và $$g(\pm2i)=\sqrt5$$. Trên bờ của $$[1,\infty)$$: $$g(3\pm i0)=\mp2\sqrt2\,i$$.
</div>

So sánh $$f$$ và $$g$$ trên phần chung của hai miền, tức $$\mathbb{C}\setminus\mathbb{R}$$: $$f(2i)=i\sqrt5=i\,g(2i)$$ còn $$f(-2i)=-i\sqrt5=-i\,g(-2i)$$. Cả $$f$$ và $$\pm ig$$ đều là căn của $$z^2-1$$, nên trên mỗi thành phần liên thông chúng trùng nhau hoặc đối nhau. Ở đây $$f=ig$$ trên nửa trên và $$f=-ig$$ trên nửa dưới. Đây là lý do mỗi lần dùng căn phải nói rõ nhánh nào.

## Chọn lát cắt cho $$\sqrt{z(1-z)}$$

<div class="textbook-example" markdown="1">
**Ví dụ 7.** Điểm rẽ nhánh là $$0$$ và $$1$$; như trên, $$\infty$$ không là điểm rẽ nhánh, nên lát cắt $$[0,1]$$ đủ dùng. Đặt

$$
h(z)=-i\sqrt z\,\sqrt{z-1},
$$

với cả hai căn lấy nhánh chính.

Khi đó $$h^2=-z(z-1)=z(1-z)$$. Như trong Ví dụ 5, $$\sqrt z\sqrt{z-1}$$ liên tục qua $$(-\infty,0)$$, nên $$h$$ chỉnh hình trên $$\mathbb{C}\setminus[0,1]$$. Trên bờ trên của $$(0,1)$$: $$\sqrt{x}>0$$, $$\sqrt{x-1+i0}=i\sqrt{1-x}$$, nên $$h(x+i0)=\sqrt{x(1-x)}>0$$; trên bờ dưới, $$h(x-i0)=-\sqrt{x(1-x)}$$. Ví dụ $$h(0{,}5\pm i0)=\pm0{,}5$$, $$h(2)=-i\sqrt2$$, $$h(-1)=i\sqrt2$$, và $$h(z)\approx-iz$$ khi $$\lvert z\rvert$$ lớn. Nhánh này dùng ở bài 07-06 để tính tích phân như $$\int_0^1\sqrt{x(1-x)}\,dx$$ bằng một đường bao quanh lát cắt.
</div>

## Minh hoạ

Thẻ "Các tầng của $$z^a$$" cho điểm $$z$$ đi vòng quanh gốc và vẽ giá trị được theo dõi liên tục của $$z^a$$ trong mặt phẳng ảnh. Các chấm xám là mọi giá trị; điểm vàng nhảy sang chấm kế tiếp sau mỗi vòng. Thẻ "Nhánh và lát cắt" có thêm $$\sqrt{z^2-1}$$ với hai cách cắt ở trên và $$\sqrt{z(1-z)}$$.

{% include interactive-frame.html
  title="Các tầng của z^a"
  description="Kéo góc đã đi; sau mỗi vòng giá trị nhân với e^(2πia). Với a = p/q, sau q vòng mới quay lại."
  path="interactives/chapter03/elementary.html?tab=sheets"
  height="660px"
%}

{% include interactive-frame.html
  title="Lát cắt của √(z² − 1)"
  description="So sánh hai nhánh: lát cắt [−1, 1] và lát cắt (−∞, −1] ∪ [1, ∞)."
  path="interactives/chapter03/elementary.html?tab=cut&fn=sq21"
  height="660px"
%}

## Bài tập

1. Tìm mọi giá trị của $$(-1)^i$$ và của $$1^{\sqrt2}$$. Tập giá trị thứ hai nằm ở đâu?
2. Tính giá trị chính của $$\sqrt{1+i}$$ và của $$8^{2/3}$$, rồi liệt kê mọi giá trị của $$8^{2/3}$$.
3. Với nhánh chính, chứng minh $$z^\alpha z^\beta=z^{\alpha+\beta}$$ và tìm một ví dụ $$z,w$$ để $$(zw)^{1/3}\ne z^{1/3}w^{1/3}$$.
4. $$\infty$$ có là điểm rẽ nhánh của $$\sqrt{z(z-1)(z+1)}$$ không? Của $$\sqrt[3]{z(z-1)}$$ thì sao?
5. Tìm nhánh của $$\sqrt z$$ trên $$\mathbb{C}\setminus[0,+\infty)$$ thoả $$\sqrt{-1}=i$$, và tính giá trị của nó tại $$-i$$.
6. Với $$f$$ trong Ví dụ 5, chứng minh $$f(-z)=-f(z)$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$(-1)^i=e^{i\cdot i(2k+1)\pi}=e^{-(2k+1)\pi}$$, giá trị chính $$e^{-\pi}\approx0{,}04321$$. $$1^{\sqrt2}=e^{2\pi i\sqrt2k}$$: vô số điểm trên đường tròn đơn vị, ví dụ $$k=1$$ cho $$\approx-0{,}8582+0{,}5133i$$. Vì $$\sqrt2$$ vô tỷ, tập này trù mật trên đường tròn (định lý Kronecker, không chứng minh ở đây).
2. $$\sqrt{1+i}=2^{1/4}e^{i\pi/8}\approx1{,}0987+0{,}4551i$$. $$8^{2/3}$$ chính bằng $$e^{\frac23\ln8}=4$$; ba giá trị là $$4$$, $$4e^{4\pi i/3}=-2-2\sqrt3i$$ và $$4e^{8\pi i/3}=-2+2\sqrt3i$$.
3. $$e^{\alpha\operatorname{Log} z}e^{\beta\operatorname{Log} z}=e^{(\alpha+\beta)\operatorname{Log} z}$$. Ví dụ $$z=w=-1$$: $$1^{1/3}=1$$ nhưng $$(-1)^{1/3}(-1)^{1/3}=e^{2\pi i/3}\ne1$$.
4. Đi một vòng lớn, $$\sqrt{z(z-1)(z+1)}$$ bị nhân $$(-1)^3=-1$$: $$\infty$$ là điểm rẽ nhánh. Với $$\sqrt[3]{z(z-1)}$$ thừa số là $$(e^{2\pi i/3})^2\ne1$$: cũng là điểm rẽ nhánh.
5. Dùng $$\log_0$$ (argument trong $$(0,2\pi]$$): $$\sqrt z=e^{\frac12\log_0 z}$$. Tại $$-1$$: $$e^{i\pi/2}=i$$. Tại $$-i$$: $$e^{\frac12\cdot\frac{3\pi}{2}i}=e^{3\pi i/4}=\tfrac{-1+i}{\sqrt2}$$.
6. $$f(-z)$$ và $$-f(z)$$ đều là căn của $$z^2-1$$, liên tục trên miền liên thông $$\mathbb{C}\setminus[-1,1]$$, nên trùng nhau hoặc đối nhau trên cả miền. Tại $$z=3$$: $$f(-3)=-2\sqrt2=-f(3)$$, nên chúng trùng nhau.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$z^\alpha=e^{\alpha\log z}$$; giá trị chính $$e^{\alpha\operatorname{Log} z}$$ chỉnh hình ngoài $$(-\infty,0]$$ với đạo hàm $$\alpha z^{\alpha-1}$$.
- Số giá trị: $$1$$ nếu $$\alpha$$ nguyên, $$q$$ nếu $$\alpha=p/q$$ tối giản, vô hạn trong các trường hợp còn lại; $$i^i=e^{-\pi/2-2\pi k}$$.
- Đi một vòng quanh gốc nhân giá trị với $$e^{2\pi i\alpha}$$; điểm rẽ nhánh là điểm mà vòng nhỏ quanh nó làm giá trị thay đổi.
- Lát cắt phải chặn mọi vòng làm thay đổi giá trị: $$[-1,1]$$ hoặc $$(-\infty,-1]\cup[1,\infty)$$ cho $$\sqrt{z^2-1}$$, $$[0,1]$$ cho $$\sqrt{z(1-z)}$$.

</div>

Bài sau biểu diễn $$\arcsin$$, $$\arctan$$ qua logarit và luyện cách kiểm tra nhánh khi tính bằng máy.
