---
layout: post
title: "Phương trình Cauchy–Riemann"
chapter: '02'
order: 2
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Điều kiện cần Cauchy–Riemann, điều kiện đủ khi đạo hàm riêng liên tục, dạng cực, toán tử Wirtinger ∂/∂z và ∂/∂z̄, và các hệ quả: hàm chỉnh hình có mô-đun hằng là hằng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- dẫn ra phương trình Cauchy–Riemann từ định nghĩa đạo hàm phức;
- chứng minh điều kiện đủ: các đạo hàm riêng liên tục và thoả Cauchy–Riemann thì hàm chỉnh hình;
- viết phương trình Cauchy–Riemann ở dạng cực và bằng toán tử $$\partial/\partial\bar z$$;
- dùng Cauchy–Riemann chứng minh hàm chỉnh hình có mô-đun hằng, hoặc phần thực hằng, trên một miền là hằng.

</div>

Bài trước cho thấy khả vi phức chặt hơn khả vi thực, ví dụ $$\lvert z\rvert^2$$ là đa thức hai biến nhưng chỉ khả vi phức tại một điểm. Bài này tìm đúng điều kiện cần thêm: hai phương trình đạo hàm riêng giữa $$u=\operatorname{Re}f$$ và $$v=\operatorname{Im}f$$.

## Điều kiện cần

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Cauchy–Riemann, điều kiện cần).** Cho $$f=u+iv$$ khả vi phức tại $$z_0=x_0+iy_0$$. Khi đó các đạo hàm riêng $$u_x,u_y,v_x,v_y$$ tồn tại tại $$(x_0,y_0)$$ và

$$
u_x=v_y,\qquad u_y=-v_x .
$$

Hơn nữa $$f'(z_0)=u_x+iv_x=v_y-iu_y$$ (đạo hàm riêng lấy tại $$(x_0,y_0)$$).
</div>

<div class="textbook-proof" markdown="1">
Cho $$h=t\in\mathbb{R}$$ tiến về $$0$$:

$$
f'(z_0)=\lim_{t\to0}\frac{u(x_0+t,y_0)-u(x_0,y_0)}{t}+i\,\frac{v(x_0+t,y_0)-v(x_0,y_0)}{t}=u_x+iv_x ,
$$

vì giới hạn của một hàm phức tồn tại khi và chỉ khi giới hạn phần thực và phần ảo tồn tại. Cho $$h=it$$:

$$
f'(z_0)=\lim_{t\to0}\frac{u(x_0,y_0+t)-u(x_0,y_0)}{it}+i\,\frac{v(x_0,y_0+t)-v(x_0,y_0)}{it}=-iu_y+v_y .
$$

So sánh phần thực và phần ảo của hai biểu thức cho $$u_x=v_y$$ và $$v_x=-u_y$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $$f(z)=z^2$$: $$u=x^2-y^2$$, $$v=2xy$$, $$u_x=2x=v_y$$, $$u_y=-2y=-v_x$$, và $$f'=u_x+iv_x=2x+2iy=2z$$. Với $$f(z)=\bar z$$: $$u=x$$, $$v=-y$$, $$u_x=1\ne-1=v_y$$ tại mọi điểm, đúng với kết luận ở bài 02-01.
</div>

## Điều kiện đủ

Điều kiện Cauchy–Riemann tại một điểm chưa đủ cho khả vi phức:

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cauchy–Riemann đúng nhưng không khả vi).** $$f(z)=\sqrt{\lvert xy\rvert}$$, tức $$u=\sqrt{\lvert xy\rvert}$$, $$v=0$$. Tại $$0$$: $$u(t,0)=u(0,t)=0$$ nên $$u_x=u_y=0=v_x=v_y$$, Cauchy–Riemann thoả. Nhưng theo hướng $$h=t(1+i)$$, $$t>0$$: $$\dfrac{f(h)-f(0)}{h}=\dfrac{t}{t(1+i)}=\dfrac{1-i}{2}$$, khác giá trị $$0$$ theo hướng thực. $$f$$ không khả vi tại $$0$$. Ở đây $$u$$ không khả vi theo nghĩa hai biến tại $$0$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Cauchy–Riemann, điều kiện đủ).** Cho $$\Omega$$ mở, $$u,v:\Omega\to\mathbb{R}$$ có các đạo hàm riêng cấp một liên tục trên $$\Omega$$ và thoả $$u_x=v_y$$, $$u_y=-v_x$$ tại mọi điểm. Khi đó $$f=u+iv$$ chỉnh hình trên $$\Omega$$ và $$f'=u_x+iv_x$$.
</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng chứng minh.** Đạo hàm riêng liên tục cho xấp xỉ tuyến tính thực của $$u$$ và $$v$$; Cauchy–Riemann làm cho ánh xạ tuyến tính thực đó trùng với phép nhân với một số phức.

Cố định $$(x,y)\in\Omega$$ và $$h=s+it$$ nhỏ. Viết $$u(x+s,y+t)-u(x,y)=[u(x+s,y+t)-u(x,y+t)]+[u(x,y+t)-u(x,y)]$$ và áp dụng định lý giá trị trung bình cho từng ngoặc:

$$
u(x+s,y+t)-u(x,y)=u_x(x+\theta_1s,y+t)\,s+u_y(x,y+\theta_2t)\,t
$$

với $$\theta_1,\theta_2\in(0,1)$$. Do $$u_x,u_y$$ liên tục, $$u(x+s,y+t)-u(x,y)=u_xs+u_yt+\varepsilon_1(h)\lvert h\rvert$$ với $$\varepsilon_1\to0$$ (đạo hàm riêng lấy tại $$(x,y)$$, và $$\lvert s\rvert,\lvert t\rvert\le\lvert h\rvert$$). Tương tự $$v(x+s,y+t)-v(x,y)=v_xs+v_yt+\varepsilon_2(h)\lvert h\rvert$$. Dùng $$v_y=u_x$$ và $$u_y=-v_x$$:

$$
f(z+h)-f(z)=(u_xs-v_xt)+i(v_xs+u_xt)+(\varepsilon_1+i\varepsilon_2)\lvert h\rvert=(u_x+iv_x)(s+it)+(\varepsilon_1+i\varepsilon_2)\lvert h\rvert .
$$

Chia cho $$h$$: $$\dfrac{f(z+h)-f(z)}{h}-(u_x+iv_x)$$ có mô-đun không quá $$\lvert\varepsilon_1\rvert+\lvert\varepsilon_2\rvert\to0$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $$f(x+iy)=e^x(\cos y+i\sin y)$$: $$u=e^x\cos y$$, $$v=e^x\sin y$$. Các đạo hàm riêng liên tục trên $$\mathbb{R}^2$$ và $$u_x=e^x\cos y=v_y$$, $$u_y=-e^x\sin y=-v_x$$. Theo Định lý 2, $$f$$ là hàm nguyên và $$f'=u_x+iv_x=f$$. Đây là hàm mũ $$e^z$$ của Chương 03.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (khả vi trên một đường thẳng).** $$f=x^2+iy^2$$: $$u_x=2x$$, $$v_y=2y$$, $$u_y=0=-v_x$$. Cauchy–Riemann đúng khi và chỉ khi $$y=x$$. Theo Định lý 1 và 2 (áp dụng dạng địa phương của chứng minh, vì các đạo hàm riêng liên tục), $$f$$ khả vi phức đúng tại các điểm của đường thẳng $$y=x$$, với $$f'=2x$$, nhưng không chỉnh hình tại điểm nào vì đường thẳng không chứa đĩa nào.
</div>

## Dạng cực

<div class="textbook-theorem" markdown="1">
**Mệnh đề 3 (Cauchy–Riemann dạng cực).** Trên miền không chứa $$0$$, viết $$z=re^{i\theta}$$ và $$f=u(r,\theta)+iv(r,\theta)$$ với $$u,v$$ có đạo hàm riêng liên tục. Khi đó $$f$$ chỉnh hình khi và chỉ khi

$$
u_r=\frac1r\,v_\theta,\qquad v_r=-\frac1r\,u_\theta,
$$

và khi đó $$f'(z)=e^{-i\theta}(u_r+iv_r)$$.
</div>

<div class="textbook-proof" markdown="1">
Với $$x=r\cos\theta$$, $$y=r\sin\theta$$, quy tắc dây chuyền cho $$u_r=u_x\cos\theta+u_y\sin\theta$$, $$u_\theta=-u_xr\sin\theta+u_yr\cos\theta$$, và tương tự cho $$v$$. Nếu Cauchy–Riemann đúng: $$\frac1rv_\theta=-v_x\sin\theta+v_y\cos\theta=u_y\sin\theta+u_x\cos\theta=u_r$$, và $$-\frac1ru_\theta=u_x\sin\theta-u_y\cos\theta=v_y\sin\theta+v_x\cos\theta=v_r$$. Ngược lại, hệ hai phương trình dạng cực, cùng hai công thức đổi biến khả nghịch (định thức Jacobi bằng $$r\ne0$$), cho lại $$u_x=v_y$$, $$u_y=-v_x$$. Cuối cùng $$u_r+iv_r=(u_x+iv_x)\cos\theta+(u_y+iv_y)\sin\theta=(u_x+iv_x)(\cos\theta+i\sin\theta)$$ vì $$u_y+iv_y=-v_x+iu_x=i(u_x+iv_x)$$; do đó $$f'=u_x+iv_x=e^{-i\theta}(u_r+iv_r)$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 5.** $$f(z)=z^n=r^ne^{in\theta}$$: $$u=r^n\cos n\theta$$, $$v=r^n\sin n\theta$$; $$u_r=nr^{n-1}\cos n\theta=\frac1rv_\theta$$, $$v_r=nr^{n-1}\sin n\theta=-\frac1ru_\theta$$. Và $$f'=e^{-i\theta}nr^{n-1}e^{in\theta}=nz^{n-1}$$.
</div>

## Toán tử Wirtinger

Coi $$z=x+iy$$ và $$\bar z=x-iy$$ như hai "biến độc lập", tức $$x=(z+\bar z)/2$$, $$y=(z-\bar z)/(2i)$$. Quy tắc dây chuyền hình thức gợi ý định nghĩa sau.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Toán tử Wirtinger).** Với $$f$$ có đạo hàm riêng theo $$x$$, $$y$$:

$$
\frac{\partial f}{\partial z}=\frac12\Big(\frac{\partial f}{\partial x}-i\frac{\partial f}{\partial y}\Big),\qquad \frac{\partial f}{\partial\bar z}=\frac12\Big(\frac{\partial f}{\partial x}+i\frac{\partial f}{\partial y}\Big).
$$

</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 4.** Với $$f=u+iv$$: $$\dfrac{\partial f}{\partial\bar z}=\dfrac12\big[(u_x-v_y)+i(v_x+u_y)\big]$$. Do đó Cauchy–Riemann tương đương với $$\dfrac{\partial f}{\partial\bar z}=0$$, và khi $$f$$ khả vi phức thì $$f'=\dfrac{\partial f}{\partial z}$$.
</div>

<div class="textbook-proof" markdown="1">
$$f_x+if_y=(u_x+iv_x)+i(u_y+iv_y)=(u_x-v_y)+i(v_x+u_y)$$. Khi Cauchy–Riemann đúng, $$\frac{\partial f}{\partial z}=\frac12(f_x-if_y)=\frac12\big[(u_x+v_y)+i(v_x-u_y)\big]=u_x+iv_x=f'$$.
</div>

Các toán tử này tuân theo quy tắc tổng, tích như đạo hàm thông thường, và $$\partial z/\partial z=1$$, $$\partial z/\partial\bar z=0$$, $$\partial\bar z/\partial z=0$$, $$\partial\bar z/\partial\bar z=1$$. Vì vậy có một quy tắc nhanh: một biểu thức theo $$x,y$$, viết lại theo $$z,\bar z$$, là chỉnh hình khi nó "không chứa $$\bar z$$".

<div class="textbook-example" markdown="1">
**Ví dụ 6.** $$\dfrac{\partial}{\partial\bar z}(z\bar z)=z$$, bằng $$0$$ chỉ tại $$z=0$$: khớp với Ví dụ 2 của bài 02-01. $$\dfrac{\partial}{\partial\bar z}(x^2+iy^2)$$: viết $$x^2+iy^2=\frac{(z+\bar z)^2}{4}-\frac{i(z-\bar z)^2}{4}$$, nên đạo hàm theo $$\bar z$$ là $$\frac{z+\bar z}{2}+\frac{i(z-\bar z)}{2}=x-y$$, triệt tiêu đúng trên đường $$y=x$$ như Ví dụ 4.
</div>

## Các hệ quả

<div class="textbook-theorem" markdown="1">
**Định lý 5 (Hàm chỉnh hình bị ràng buộc là hằng).** Cho $$f=u+iv$$ chỉnh hình trên miền $$\Omega$$, với $$u,v$$ có đạo hàm riêng liên tục. Nếu một trong các điều sau đúng thì $$f$$ hằng:

1. $$u$$ là hằng (hoặc $$v$$ là hằng);
2. $$\lvert f\rvert$$ là hằng;
3. $$f$$ chỉ nhận giá trị thực.
</div>

<div class="textbook-proof" markdown="1">
(1) Nếu $$u$$ hằng thì $$u_x=u_y=0$$, theo Cauchy–Riemann $$v_x=v_y=0$$, nên $$f'=u_x+iv_x=0$$ và $$f$$ hằng theo Định lý 5 của bài 02-01. (3) là trường hợp $$v\equiv0$$ của (1).

(2) Giả sử $$u^2+v^2=c$$. Nếu $$c=0$$ thì $$f\equiv0$$. Nếu $$c>0$$, lấy đạo hàm theo $$x$$ và $$y$$: $$uu_x+vv_x=0$$, $$uu_y+vv_y=0$$. Dùng Cauchy–Riemann thay $$v_x=-u_y$$, $$v_y=u_x$$:

$$
uu_x-vu_y=0,\qquad vu_x+uu_y=0 .
$$

Đây là hệ tuyến tính theo $$(u_x,u_y)$$ với định thức $$u^2+v^2=c\ne0$$, nên $$u_x=u_y=0$$. Theo (1), $$f$$ hằng.
</div>

Giả thiết đạo hàm riêng liên tục trong Định lý 5 thực ra luôn đúng với hàm chỉnh hình: ở Chương 05 ta sẽ chứng minh hàm chỉnh hình khả vi vô hạn lần. Từ đó trở đi ta không cần nhắc giả thiết này nữa.

## Minh hoạ

Thẻ "Hình vuông nhỏ" hiện ma trận Jacobi $$\begin{pmatrix}u_x&u_y\\ v_x&v_y\end{pmatrix}$$ tại điểm $$z_0$$ đang kéo, tính bằng sai phân, cùng hai đại lượng $$u_x-v_y$$ và $$u_y+v_x$$. Với hàm chỉnh hình hai đại lượng này bằng $$0$$ ở mọi nơi.

{% include interactive-frame.html
  title="Kiểm tra phương trình Cauchy–Riemann"
  description="Chọn hàm, kéo z₀; bảng bên là ma trận Jacobi và hai hiệu u_x − v_y, u_y + v_x."
  path="interactives/chapter02/holomorphic.html?tab=square"
  height="660px"
%}

## Bài tập

1. Kiểm tra Cauchy–Riemann cho $$f(z)=z^3$$ và $$f(z)=1/z$$ ($$z\ne0$$), và tìm $$f'$$ từ $$u_x+iv_x$$.
2. Tìm các điểm tại đó $$f(x+iy)=x^3+i(1-y)^3$$ khả vi phức. Hàm có chỉnh hình ở đâu không?
3. Tìm các hằng số thực $$a,b,c$$ để $$f=x^2+axy+by^2+i(cx^2+2xy+y^2)$$ là hàm nguyên, và viết $$f$$ theo $$z$$.
4. Cho $$f$$ chỉnh hình trên miền $$\Omega$$ và $$\operatorname{Re}f=(\operatorname{Im}f)^2$$. Chứng minh $$f$$ hằng.
5. Tính $$\partial f/\partial\bar z$$ cho $$f=\lvert z\rvert^4$$ và $$f=z^2\bar z$$. Hàm nào khả vi phức tại điểm nào?

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$z^3$$: $$u=x^3-3xy^2$$, $$v=3x^2y-y^3$$; $$u_x=3x^2-3y^2=v_y$$, $$u_y=-6xy=-v_x$$; $$f'=3x^2-3y^2+6ixy=3z^2$$. $$1/z$$: $$u=\frac{x}{x^2+y^2}$$, $$v=\frac{-y}{x^2+y^2}$$; $$u_x=\frac{y^2-x^2}{(x^2+y^2)^2}=v_y$$, $$u_y=\frac{-2xy}{(x^2+y^2)^2}=-v_x$$; $$f'=u_x+iv_x=\frac{y^2-x^2+2ixy}{(x^2+y^2)^2}=-\frac{\bar z^2}{\lvert z\rvert^4}=-\frac1{z^2}$$.
2. $$u_x=3x^2$$, $$v_y=-3(1-y)^2$$; $$u_y=0=-v_x$$. Cần $$3x^2=-3(1-y)^2$$, tức $$x=0$$, $$y=1$$. Khả vi phức chỉ tại $$z=i$$, không chỉnh hình ở đâu.
3. $$u_x=2x+ay$$, $$v_y=2x+2y$$ nên $$a=2$$; $$u_y=ax+2by$$, $$-v_x=-2cx-2y$$ nên $$a=-2c$$, $$2b=-2$$, tức $$c=-1$$, $$b=-1$$. Khi đó $$f=(x^2+2xy-y^2)+i(-x^2+2xy+y^2)=(1-i)(x+iy)^2=(1-i)z^2$$.
4. $$u=v^2$$. Cauchy–Riemann: $$u_x=2vv_x=v_y$$ và $$u_y=2vv_y=-v_x$$. Suy ra $$v_y=2v(-2vv_y)$$, tức $$v_y(1+4v^2)=0$$, nên $$v_y=0$$, rồi $$v_x=0$$. Vậy $$v$$ hằng, $$f$$ hằng theo Định lý 5.
5. $$\lvert z\rvert^4=z^2\bar z^2$$: $$\partial/\partial\bar z=2z^2\bar z$$, bằng $$0$$ chỉ tại $$0$$. $$z^2\bar z$$: $$\partial/\partial\bar z=z^2$$, bằng $$0$$ chỉ tại $$0$$. Cả hai có đạo hàm riêng liên tục, nên khả vi phức đúng tại $$z=0$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Khả vi phức tại một điểm kéo theo Cauchy–Riemann $$u_x=v_y$$, $$u_y=-v_x$$ và $$f'=u_x+iv_x$$.
- Đạo hàm riêng liên tục cộng Cauchy–Riemann kéo theo chỉnh hình. Cauchy–Riemann tại một điểm thôi thì chưa đủ.
- Dạng cực: $$u_r=v_\theta/r$$, $$v_r=-u_\theta/r$$. Dạng Wirtinger: $$\partial f/\partial\bar z=0$$.
- Hàm chỉnh hình trên miền có phần thực hằng, mô-đun hằng hay giá trị thực là hàm hằng.

</div>

Bài sau giải thích ý nghĩa hình học: hàm chỉnh hình với $$f'\ne0$$ bảo toàn góc.
