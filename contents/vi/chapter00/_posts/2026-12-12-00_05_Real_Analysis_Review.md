---
layout: post
title: "Ôn giải tích thực dùng trong khoá"
chapter: '00'
order: 5
lang: vi
categories:
- chapter00
lesson_type: optional
excerpt: "Cận trên đúng và tính đầy đủ, tính đầy đủ của mặt phẳng phức, hội tụ đều, tích phân của hàm giá trị phức với bất đẳng thức mô-đun, và định lý Green."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phát biểu tiên đề đầy đủ của $$\mathbb{R}$$ và suy ra rằng mọi dãy Cauchy trong $$\mathbb{C}$$ hội tụ;
- phân biệt hội tụ điểm với hội tụ đều và chứng minh giới hạn đều của hàm liên tục là liên tục;
- tính tích phân Riemann của hàm giá trị phức và chứng minh $$\lvert\int f\rvert\le\int\lvert f\rvert$$;
- phát biểu định lý Green với đủ giả thiết và dùng nó để tính diện tích.

</div>

Bài này gom các công cụ của giải tích thực mà những chương sau dùng đến. Người đã học kỹ giải tích một và nhiều biến có thể đọc lướt; tài liệu đầy đủ nằm ở khoá Giải tích. Các kết quả có chứng minh ngắn được chứng minh ở đây; các kết quả dài được phát biểu rõ giả thiết.

## Cận trên đúng và tính đầy đủ

Cho $$S\subset\mathbb{R}$$ khác rỗng. Một số $$M$$ là cận trên của $$S$$ nếu $$s\le M$$ với mọi $$s\in S$$. *Cận trên đúng* $$\sup S$$ là cận trên nhỏ nhất; *cận dưới đúng* $$\inf S$$ là cận dưới lớn nhất. Khác với giá trị lớn nhất, $$\sup S$$ không nhất thiết thuộc $$S$$: $$\sup\{1-1/n:n\ge1\}=1$$ nhưng $$1$$ không thuộc tập.

<div class="textbook-statement" markdown="1">
**Tiên đề đầy đủ của $$\mathbb{R}$$.** Mọi tập con khác rỗng của $$\mathbb{R}$$ bị chặn trên đều có cận trên đúng trong $$\mathbb{R}$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Dãy đơn điệu bị chặn).** Mọi dãy thực không giảm và bị chặn trên hội tụ, và giới hạn của nó bằng cận trên đúng của tập các số hạng.
</div>

<div class="textbook-proof" markdown="1">
Gọi $$L=\sup\{a_n\}$$ (tồn tại theo tiên đề đầy đủ). Với $$\varepsilon>0$$, $$L-\varepsilon$$ không là cận trên nên có $$N$$ sao cho $$a_N>L-\varepsilon$$. Dãy không giảm nên với $$n\ge N$$: $$L-\varepsilon<a_N\le a_n\le L$$, tức $$\lvert a_n-L\rvert<\varepsilon$$.
</div>

## $$\mathbb{C}$$ là đầy đủ

Dãy $$(z_n)\subset\mathbb{C}$$ là *dãy Cauchy* nếu với mọi $$\varepsilon>0$$ có $$N$$ sao cho $$\lvert z_m-z_n\rvert<\varepsilon$$ khi $$m,n\ge N$$. Ta dùng kết quả của giải tích thực: mọi dãy thực Cauchy hội tụ, và mọi dãy thực bị chặn có dãy con hội tụ (Bolzano–Weierstrass).

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Đầy đủ và Bolzano–Weierstrass trong $$\mathbb{C}$$).**

1. Dãy $$z_n=x_n+iy_n$$ hội tụ về $$z=x+iy$$ khi và chỉ khi $$x_n\to x$$ và $$y_n\to y$$.
2. Mọi dãy Cauchy trong $$\mathbb{C}$$ hội tụ.
3. Mọi dãy bị chặn trong $$\mathbb{C}$$ có một dãy con hội tụ.
</div>

<div class="textbook-proof" markdown="1">
1. Theo Định lý 2 mục 5 của Bài 1: $$\max(\lvert x_n-x\rvert,\lvert y_n-y\rvert)\le\lvert z_n-z\rvert\le\lvert x_n-x\rvert+\lvert y_n-y\rvert$$. Vế phải về $$0$$ nếu cả hai toạ độ hội tụ; vế trái về $$0$$ nếu $$z_n\to z$$.

2. Cũng từ bất đẳng thức đó, $$(x_n)$$ và $$(y_n)$$ là các dãy Cauchy thực, nên hội tụ về $$x$$ và $$y$$; theo mục 1, $$z_n\to x+iy$$.

3. Nếu $$\lvert z_n\rvert\le M$$ thì $$(x_n)$$ bị chặn, nên có dãy con $$x_{n_k}\to x$$. Dãy $$(y_{n_k})$$ cũng bị chặn nên có dãy con $$y_{n_{k_j}}\to y$$, trong khi $$x_{n_{k_j}}\to x$$. Theo mục 1, $$z_{n_{k_j}}\to x+iy$$.
</div>

## Hội tụ đều

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hội tụ điểm và hội tụ đều).** Cho $$f_n,f:E\to\mathbb{C}$$. Dãy $$f_n$$ *hội tụ điểm* về $$f$$ trên $$E$$ nếu $$f_n(x)\to f(x)$$ với mỗi $$x\in E$$. Nó *hội tụ đều* nếu với mọi $$\varepsilon>0$$ tồn tại $$N$$ (không phụ thuộc $$x$$) sao cho $$\lvert f_n(x)-f(x)\rvert<\varepsilon$$ với mọi $$x\in E$$ và $$n\ge N$$; tương đương $$\sup_{x\in E}\lvert f_n(x)-f(x)\rvert\to0$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Giới hạn đều của hàm liên tục).** Nếu $$f_n:E\to\mathbb{C}$$ liên tục và $$f_n\to f$$ đều trên $$E$$ thì $$f$$ liên tục.
</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng.** Kỹ thuật $$\varepsilon/3$$: sai khác giữa $$f$$ và $$f_n$$ nhỏ đều, còn $$f_n$$ liên tục tại điểm đang xét.

Lấy $$x_0\in E$$ và $$\varepsilon>0$$. Chọn $$n$$ sao cho $$\sup_E\lvert f_n-f\rvert<\varepsilon/3$$, rồi chọn $$\delta>0$$ sao cho $$\lvert f_n(x)-f_n(x_0)\rvert<\varepsilon/3$$ khi $$\lvert x-x_0\rvert<\delta$$. Khi đó

$$
\lvert f(x)-f(x_0)\rvert\le\lvert f(x)-f_n(x)\rvert+\lvert f_n(x)-f_n(x_0)\rvert+\lvert f_n(x_0)-f(x_0)\rvert<\varepsilon.
$$

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Phản ví dụ cho giả thiết "đều".** Dãy $$f_n(x)=x^n$$ trên $$[0,1]$$ hội tụ điểm về hàm $$f$$ với $$f(x)=0$$ ($$x<1$$) và $$f(1)=1$$, không liên tục, dù mọi $$f_n$$ liên tục. Sự hội tụ không đều vì $$\sup_{[0,1)}\lvert x^n-0\rvert=1$$ với mọi $$n$$.
</div>

**Tiêu chuẩn M của Weierstrass** (chứng minh ở Chương 01): nếu $$\lvert f_n(x)\rvert\le M_n$$ trên $$E$$ và $$\sum M_n<\infty$$ thì $$\sum f_n$$ hội tụ đều trên $$E$$. Đây là cách thường dùng nhất để chứng tỏ chuỗi luỹ thừa hội tụ đều.

## Tích phân của hàm giá trị phức

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Tích phân hàm giá trị phức).** Cho $$f=u+iv:[a,b]\to\mathbb{C}$$ với $$u,v$$ khả tích Riemann. Ta đặt

$$
\int_a^bf(t)\,dt=\int_a^bu(t)\,dt+i\int_a^bv(t)\,dt.
$$

</div>

Phép tích phân tuyến tính theo hệ số *phức*: $$\int cf=c\int f$$ với $$c\in\mathbb{C}$$ (khai triển $$c=\alpha+i\beta$$ và dùng tính tuyến tính thực). Nếu $$F:[a,b]\to\mathbb{C}$$ khả vi liên tục (nghĩa là phần thực và phần ảo khả vi liên tục) với $$F'=f$$, định lý cơ bản của giải tích áp dụng cho từng phần cho

$$
\int_a^bF'(t)\,dt=F(b)-F(a).
$$

<div class="textbook-theorem" markdown="1">
**Định lý 4 (Đánh giá mô-đun của tích phân).** Nếu $$f:[a,b]\to\mathbb{C}$$ liên tục thì

$$
\Big\lvert\int_a^bf(t)\,dt\Big\rvert\le\int_a^b\lvert f(t)\rvert\,dt.
$$

</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng.** Xoay tích phân về trục thực dương rồi so sánh phần thực với mô-đun.

Đặt $$I=\int_a^bf\,dt$$. Nếu $$I=0$$ thì hiển nhiên. Nếu không, viết $$I=\lvert I\rvert e^{i\alpha}$$. Theo tính tuyến tính phức,

$$
\lvert I\rvert=e^{-i\alpha}I=\int_a^be^{-i\alpha}f(t)\,dt.
$$

Vế trái là số thực nên bằng phần thực của vế phải: $$\lvert I\rvert=\int_a^b\operatorname{Re}\big(e^{-i\alpha}f(t)\big)\,dt\le\int_a^b\big\lvert e^{-i\alpha}f(t)\big\rvert\,dt=\int_a^b\lvert f(t)\rvert\,dt$$.
</div>

Đây là bất đẳng thức ML của Chương 04: nếu $$\lvert f\rvert\le M$$ trên một đường cong độ dài $$L$$ thì tích phân có mô-đun $$\le ML$$.

## Định lý Green

<div class="textbook-theorem" markdown="1">
**Định lý 5 (Green; không chứng minh trong bài này).** Cho $$\Omega\subset\mathbb{R}^2$$ là miền bị chặn mà biên $$\partial\Omega$$ là một đường cong đóng đơn, trơn từng khúc, định hướng dương (miền nằm bên trái khi đi dọc biên). Nếu $$P,Q$$ là các hàm $$C^1$$ trên một tập mở chứa $$\overline\Omega$$ thì

$$
\oint_{\partial\Omega}P\,dx+Q\,dy=\iint_\Omega\Big(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\Big)\,dx\,dy.
$$

</div>

Chứng minh định lý Green có trong khoá Giải tích (tích phân đường và tích phân bội). Một hệ quả tiện lợi là công thức diện tích: chọn $$P=-y/2$$, $$Q=x/2$$ thì $$Q_x-P_y=1$$ và

$$
\operatorname{Area}(\Omega)=\frac12\oint_{\partial\Omega}(x\,dy-y\,dx)=\frac1{2i}\oint_{\partial\Omega}\bar z\,dz,
$$

vì $$\bar z\,dz=(x-iy)(dx+i\,dy)=(x\,dx+y\,dy)+i(x\,dy-y\,dx)$$ và $$\oint(x\,dx+y\,dy)=\oint d\big(\tfrac{x^2+y^2}2\big)=0$$ trên đường cong đóng.

<div class="content-box warning-box textbook-block" markdown="1">
**Phản ví dụ: giả thiết $$C^1$$ trên cả miền là cần thiết.** Lấy $$P=\dfrac{-y}{x^2+y^2}$$, $$Q=\dfrac{x}{x^2+y^2}$$, là $$C^1$$ trên $$\mathbb{R}^2\setminus\{0\}$$ và $$Q_x-P_y=0$$ ở đó. Tuy nhiên trên đường tròn đơn vị $$x=\cos t$$, $$y=\sin t$$: $$P\,dx+Q\,dy=(\sin^2t+\cos^2t)\,dt$$, nên $$\oint P\,dx+Q\,dy=2\pi\ne0=\iint0$$. Định lý Green không áp dụng được vì $$P,Q$$ không xác định tại gốc, điểm nằm trong đĩa. Chính hiện tượng này sinh ra khái niệm thặng dư ở Chương 07.
</div>

## Ví dụ minh hoạ

<div class="textbook-example" markdown="1">
**Tích phân của hàm mũ phức.** Với $$n\in\mathbb{Z}\setminus\{0\}$$, hàm $$F(t)=\dfrac{e^{int}}{in}$$ có $$F'(t)=e^{int}$$, nên

$$
\int_0^{2\pi}e^{int}\,dt=\frac{e^{2\pi in}-1}{in}=0,\qquad\text{còn}\qquad\int_0^{2\pi}e^{i0t}\,dt=2\pi.
$$

Đây là quan hệ trực giao của hệ $$\{e^{int}\}$$, nền tảng của chuỗi Fourier.
</div>

<div class="textbook-example" markdown="1">
**Đánh giá mô-đun.** Với $$f(t)=e^{it^2}$$ trên $$[0,1]$$ có $$\lvert f\rvert=1$$, nên $$\big\lvert\int_0^1e^{it^2}dt\big\rvert\le1$$. Giá trị số: tích phân bằng $$0{,}9045\dots+0{,}3103\dots\,i$$ (tích phân Fresnel) có mô-đun $$\approx0{,}9563<1$$.
</div>

<div class="textbook-example" markdown="1">
**Diện tích của elip và astroid.** Với elip $$x=a\cos t$$, $$y=b\sin t$$, $$t\in[0,2\pi]$$:

$$
A=\frac12\int_0^{2\pi}\big(a\cos t\cdot b\cos t+b\sin t\cdot a\sin t\big)\,dt=\frac{ab}2\int_0^{2\pi}dt=\pi ab.
$$

Với astroid $$x=\cos^3t$$, $$y=\sin^3t$$: $$x\,y'-y\,x'=3\cos^2t\sin^2t$$, nên $$A=\frac32\int_0^{2\pi}\sin^2t\cos^2t\,dt=\frac32\cdot\frac\pi4=\frac{3\pi}8$$.
</div>

## Bài tập

1. Tìm $$\sup$$ và $$\inf$$ của $$\{1-1/n:n\ge1\}$$ và cho biết chúng có thuộc tập hay không.
2. Tính $$\int_0^{2\pi}e^{int}\,dt$$ cho $$n\in\mathbb{Z}$$ và suy ra $$\int_0^{2\pi}\cos^2t\,dt$$.
3. Chứng minh $$f_n(x)=\dfrac{x}{1+nx^2}$$ hội tụ đều về $$0$$ trên $$\mathbb{R}$$.
4. Chứng minh $$\Big\lvert\displaystyle\int_0^1e^{it^2}dt\Big\rvert\le1$$ và nêu một hàm $$f$$ để dấu bằng $$\lvert\int f\rvert=\int\lvert f\rvert$$ xảy ra.
5. Dùng công thức diện tích Green để tính diện tích của hình tròn bán kính $$R$$ và kiểm tra bằng $$\frac1{2i}\oint\bar z\,dz$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$\sup=1$$, không thuộc tập (vì $$1-1/n<1$$ với mọi $$n$$, và với $$\varepsilon>0$$ chọn $$n>1/\varepsilon$$ được $$1-1/n>1-\varepsilon$$). $$\inf=0$$ thuộc tập (ứng với $$n=1$$).
2. $$\int_0^{2\pi}e^{int}dt=2\pi$$ nếu $$n=0$$ và $$0$$ nếu $$n\ne0$$. Vì $$\cos^2t=\tfrac12+\tfrac14(e^{2it}+e^{-2it})$$, tích phân bằng $$\tfrac12\cdot2\pi+0=\pi$$.
3. Hàm $$g(x)=x/(1+nx^2)$$ lẻ và đạt cực đại trên $$[0,\infty)$$ tại $$x=1/\sqrt n$$ với giá trị $$\tfrac1{2\sqrt n}$$. Vậy $$\sup_{\mathbb{R}}\lvert f_n\rvert=\tfrac1{2\sqrt n}\to0$$: hội tụ đều.
4. Vì $$\lvert e^{it^2}\rvert=1$$, theo Định lý 4 mô-đun không vượt quá $$\int_0^11\,dt=1$$. Dấu bằng xảy ra với mọi hàm không đổi pha: $$f(t)=c\,g(t)$$ với $$g\ge0$$ và $$c$$ là hằng số phức, ví dụ $$f(t)=e^{i\pi/3}$$.
5. Với $$x=R\cos t$$, $$y=R\sin t$$: $$A=\tfrac12\int_0^{2\pi}(R^2\cos^2t+R^2\sin^2t)\,dt=\pi R^2$$. Với $$z=Re^{it}$$: $$\bar z\,dz=Re^{-it}\cdot iRe^{it}\,dt=iR^2\,dt$$, nên $$\frac1{2i}\oint\bar z\,dz=\frac1{2i}\cdot2\pi iR^2=\pi R^2$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$\mathbb{R}$$ đầy đủ (mọi tập bị chặn trên có $$\sup$$); suy ra $$\mathbb{C}$$ đầy đủ và mọi dãy bị chặn trong $$\mathbb{C}$$ có dãy con hội tụ.
- Giới hạn đều của hàm liên tục là liên tục; hội tụ điểm thì chưa đủ ($$x^n$$ trên $$[0,1]$$).
- $$\lvert\int f\rvert\le\int\lvert f\rvert$$ cho hàm giá trị phức; định lý Green cần $$P,Q$$ thuộc $$C^1$$ trên cả miền và biên.

</div>

Đến đây ta đã có đủ công cụ để chuyển sang Chương 01: tô-pô của mặt phẳng phức.
