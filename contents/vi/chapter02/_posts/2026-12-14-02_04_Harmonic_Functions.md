---
layout: post
title: "Hàm điều hoà và liên hợp điều hoà"
chapter: '02'
order: 4
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Phần thực và phần ảo của hàm chỉnh hình là hàm điều hoà; dựng liên hợp điều hoà trên đĩa bằng tích phân; phản ví dụ log|z| trên mặt phẳng bỏ gốc."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- chứng minh phần thực và phần ảo của một hàm chỉnh hình (lớp $$C^2$$) thoả phương trình Laplace;
- tìm liên hợp điều hoà của một hàm điều hoà cho trước và viết hàm chỉnh hình tương ứng theo $$z$$;
- chứng minh mọi hàm điều hoà trên một đĩa có liên hợp điều hoà;
- giải thích vì sao $$\ln\lvert z\rvert$$ không có liên hợp điều hoà trên $$\mathbb{C}\setminus\{0\}$$.

</div>

Phương trình Laplace $$u_{xx}+u_{yy}=0$$ mô tả nhiệt độ ổn định trên một tấm phẳng, thế tĩnh điện trong vùng không có điện tích và thế vận tốc của dòng chảy lý tưởng. Bài này cho thấy mỗi hàm chỉnh hình sinh ra hai nghiệm của phương trình này, và ngược lại, trên một đĩa, mỗi nghiệm là phần thực của một hàm chỉnh hình. Chương 11 sẽ dùng điều này để giải bài toán Dirichlet.

## Hàm điều hoà

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm điều hoà).** Hàm $$u:\Omega\to\mathbb{R}$$ trên tập mở $$\Omega$$ là *điều hoà* nếu $$u$$ có các đạo hàm riêng cấp hai liên tục và

$$
\Delta u=u_{xx}+u_{yy}=0\quad\text{trên }\Omega .
$$

</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phần thực, phần ảo là điều hoà).** Nếu $$f=u+iv$$ chỉnh hình trên $$\Omega$$ và $$u,v$$ có đạo hàm riêng cấp hai liên tục thì $$u$$ và $$v$$ điều hoà trên $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
Từ $$u_x=v_y$$ và $$u_y=-v_x$$: $$u_{xx}=v_{yx}$$, $$u_{yy}=-v_{xy}$$. Vì đạo hàm riêng cấp hai liên tục, $$v_{xy}=v_{yx}$$ (định lý Schwarz–Clairaut), nên $$u_{xx}+u_{yy}=0$$. Tương tự $$v_{xx}=-u_{yx}$$, $$v_{yy}=u_{xy}$$, nên $$\Delta v=0$$.
</div>

Giả thiết $$C^2$$ sẽ được bỏ ở Chương 05: hàm chỉnh hình luôn khả vi vô hạn lần, nên phần thực và phần ảo của mọi hàm chỉnh hình đều điều hoà.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Liên hợp điều hoà).** Cho $$u$$ điều hoà trên $$\Omega$$. Hàm $$v$$ điều hoà trên $$\Omega$$ là một *liên hợp điều hoà* của $$u$$ nếu $$u+iv$$ chỉnh hình trên $$\Omega$$, tức $$u,v$$ thoả Cauchy–Riemann.
</div>

Chú ý thứ tự: nếu $$v$$ là liên hợp điều hoà của $$u$$ thì liên hợp điều hoà của $$v$$ là $$-u$$ (vì $$v-iu=-i(u+iv)$$), không phải $$u$$.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 2 (Duy nhất sai khác hằng số).** Trên một miền, hai liên hợp điều hoà của cùng một hàm $$u$$ sai khác nhau một hằng số thực.
</div>

<div class="textbook-proof" markdown="1">
Nếu $$u+iv_1$$ và $$u+iv_2$$ cùng chỉnh hình thì hiệu $$i(v_1-v_2)$$ chỉnh hình và có phần thực bằng $$0$$; theo Định lý 5 của bài 02-02 nó là hằng.
</div>

## Dựng liên hợp điều hoà trên đĩa

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Tồn tại liên hợp điều hoà trên đĩa).** Cho $$u$$ điều hoà trên đĩa $$D=D(z_0,R)$$, $$z_0=x_0+iy_0$$ (cho phép $$R=\infty$$). Hàm

$$
v(x,y)=\int_{y_0}^{y}u_x(x,t)\,dt-\int_{x_0}^{x}u_y(s,y_0)\,ds
$$

là một liên hợp điều hoà của $$u$$ trên $$D$$. Kết quả cũng đúng trên mọi hình chữ nhật mở.
</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng chứng minh.** Đi từ $$(x_0,y_0)$$ theo đường nằm ngang tới $$(x,y_0)$$ rồi thẳng đứng tới $$(x,y)$$, tích phân "đạo hàm mà $$v$$ phải có". Đường đi này nằm trong đĩa: mọi điểm $$(s,y_0)$$ và $$(x,t)$$ trên nó cách $$z_0$$ không xa hơn $$(x,y)$$.

Hàm $$v$$ xác định trên $$D$$ theo nhận xét trên. Đạo hàm theo $$y$$ chỉ tác động lên tích phân thứ nhất: $$v_y(x,y)=u_x(x,y)$$. Đạo hàm theo $$x$$: tích phân thứ nhất được đạo hàm dưới dấu tích phân (hợp lệ vì $$u_{xx}$$ liên tục trên đoạn compact), tích phân thứ hai theo định lý cơ bản của giải tích:

$$
v_x(x,y)=\int_{y_0}^{y}u_{xx}(x,t)\,dt-u_y(x,y_0)=-\int_{y_0}^{y}u_{yy}(x,t)\,dt-u_y(x,y_0)=-u_y(x,y).
$$

Vậy $$u_x=v_y$$, $$u_y=-v_x$$, các đạo hàm riêng này liên tục, nên $$u+iv$$ chỉnh hình theo Định lý 2 của bài 02-02; $$v$$ có đạo hàm riêng cấp hai liên tục vì $$v_x=-u_y$$, $$v_y=u_x$$.
</div>

Trên một miền tổng quát, Định lý 3 có thể sai. Chương 04 sẽ cho thấy nó đúng trên mọi miền *đơn liên* (không có lỗ), và phản ví dụ sau cho thấy lỗ là nguyên nhân.

<div class="textbook-example" markdown="1">
**Ví dụ 1 ($$\ln\lvert z\rvert$$ không có liên hợp trên $$\mathbb{C}\setminus\{0\}$$).** $$u=\ln\lvert z\rvert=\tfrac12\ln(x^2+y^2)$$ có $$u_x=\dfrac{x}{x^2+y^2}$$, $$u_{xx}=\dfrac{y^2-x^2}{(x^2+y^2)^2}$$ và tương tự $$u_{yy}=\dfrac{x^2-y^2}{(x^2+y^2)^2}$$, nên $$u$$ điều hoà trên $$\mathbb{C}\setminus\{0\}$$. Giả sử có liên hợp $$v$$. Ở toạ độ cực, $$u=\ln r$$ nên $$u_r=1/r$$, và Cauchy–Riemann dạng cực (bài 02-02) cho $$v_\theta=ru_r=1$$. Vậy trên đường tròn đơn vị, $$\varphi(\theta)=v(\cos\theta,\sin\theta)$$ có $$\varphi'(\theta)=1$$, tức $$\varphi(\theta)=\theta+c$$. Nhưng $$\varphi(2\pi)=\varphi(0)$$ vì cùng một điểm, mâu thuẫn. Trên mỗi đĩa không chứa $$0$$, hoặc trên mặt phẳng cắt $$\mathbb{C}\setminus(-\infty,0]$$, liên hợp tồn tại và là một nhánh của $$\arg z$$ (Chương 03).
</div>

## Ví dụ tính liên hợp

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $$u=x^3-3xy^2$$. $$u_{xx}=6x$$, $$u_{yy}=-6x$$, điều hoà trên $$\mathbb{C}$$. Từ $$v_y=u_x=3x^2-3y^2$$: $$v=3x^2y-y^3+\varphi(x)$$. Từ $$v_x=-u_y=6xy$$: $$6xy+\varphi'(x)=6xy$$, nên $$\varphi$$ là hằng. Vậy $$v=3x^2y-y^3+c$$ và $$u+iv=z^3+ic$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $$u=e^x\cos y$$. $$u_{xx}=e^x\cos y=-u_{yy}$$. $$v_y=e^x\cos y$$ cho $$v=e^x\sin y+\varphi(x)$$; $$v_x=-u_y=e^x\sin y$$ cho $$\varphi'=0$$. Vậy $$u+iv=e^x(\cos y+i\sin y)$$, hàm mũ ở Ví dụ 3 của bài 02-02.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (công thức Định lý 3).** Với $$u=x^2-y^2+2x$$ và $$z_0=0$$: $$u_x=2x+2$$, $$u_y=-2y$$. Công thức cho $$v=\int_0^y(2x+2)\,dt-\int_0^x0\,ds=2xy+2y$$. Vậy $$u+iv=z^2+2z$$.
</div>

## Ý nghĩa vật lý

<div class="textbook-statement" markdown="1">
**Thế phức.** Nếu $$u$$ là nhiệt độ ổn định (hay thế tĩnh điện) trên một miền phẳng thì $$u$$ điều hoà; dòng nhiệt chảy theo $$-\nabla u$$, vuông góc với đường đẳng nhiệt $$u=\text{const}$$. Theo Mệnh đề 4 của bài 02-03, đường mức của liên hợp điều hoà $$v$$ vuông góc với đường đẳng nhiệt, nên chúng chính là *đường dòng nhiệt*. Hàm chỉnh hình $$F=u+iv$$ gọi là *thế phức*; nó chứa cả hai họ đường trong một công thức.
</div>

Ví dụ: $$F(z)=z$$ là dòng đều theo phương ngang; $$F(z)=z^2$$ là dòng chảy quanh một góc vuông, với đường dòng $$2xy=\text{const}$$; $$F(z)=\ln\lvert z\rvert$$ (phần thực của $$\operatorname{Log}z$$) là thế của một nguồn điểm tại gốc. Chương 10 và 11 phát triển các ứng dụng này.

## Minh hoạ

Thẻ "Đường mức" vẽ đường mức của $$u$$ (xanh) và của liên hợp $$v$$ (cam). Chọn $$\operatorname{Log}z$$ (phần thực $$\ln\lvert z\rvert$$) để thấy đường mức của $$v=\arg z$$ là các tia, và tia $$\theta=\pi$$ là nơi $$v$$ nhảy.

{% include interactive-frame.html
  title="Hàm điều hoà và liên hợp điều hoà"
  description="Đường mức u = const (xanh) và v = const (cam); chúng vuông góc nơi f′ ≠ 0."
  path="interactives/chapter02/holomorphic.html?tab=levels"
  height="660px"
%}

## Bài tập

1. Với giá trị nào của $$a$$ thì $$u=ax^2+y^2$$ điều hoà? Tìm liên hợp điều hoà và hàm chỉnh hình tương ứng.
2. Chứng minh $$u=\sinh x\sin y$$ điều hoà và tìm liên hợp điều hoà.
3. Chứng minh $$u=\dfrac{y}{x^2+y^2}$$ điều hoà trên $$\mathbb{C}\setminus\{0\}$$ và tìm liên hợp điều hoà. Liên hợp có tồn tại trên cả $$\mathbb{C}\setminus\{0\}$$ không?
4. Cho $$u$$ điều hoà trên miền $$\Omega$$ và $$u^2$$ cũng điều hoà. Chứng minh $$u$$ hằng.
5. Cho $$v$$ là liên hợp điều hoà của $$u$$. Chứng minh $$uv$$ điều hoà và $$u^2-v^2$$ điều hoà.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$\Delta u=2a+2=0$$ khi $$a=-1$$. $$u=y^2-x^2$$, $$v_y=u_x=-2x$$ cho $$v=-2xy+\varphi(x)$$, $$v_x=-u_y=-2y$$ cho $$\varphi$$ hằng. $$u+iv=-(x^2-y^2+2ixy)=-z^2$$.
2. $$u_{xx}=\sinh x\sin y$$, $$u_{yy}=-\sinh x\sin y$$. $$v_y=\cosh x\sin y$$ cho $$v=-\cosh x\cos y+\varphi(x)$$, và $$v_x=-\sinh x\cos y+\varphi'=-u_y=-\sinh x\cos y$$ nên $$\varphi$$ hằng. Hàm chỉnh hình là $$u+iv=-i\cosh z$$ (Chương 03).
3. $$u=\operatorname{Re}(i/z)$$ vì $$\dfrac{i}{z}=\dfrac{i\bar z}{\lvert z\rvert^2}=\dfrac{y+ix}{x^2+y^2}$$. Liên hợp $$v=\dfrac{x}{x^2+y^2}$$, xác định trên cả $$\mathbb{C}\setminus\{0\}$$: miền có lỗ không phải lúc nào cũng cản trở.
4. $$\Delta(u^2)=2u\Delta u+2\lvert\nabla u\rvert^2=2\lvert\nabla u\rvert^2$$. Nếu bằng $$0$$ thì $$u_x=u_y=0$$ và $$u$$ hằng trên miền.
5. $$(u+iv)^2=(u^2-v^2)+2iuv$$ chỉnh hình, nên phần thực $$u^2-v^2$$ và phần ảo $$2uv$$ điều hoà.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Phần thực và phần ảo của hàm chỉnh hình là hàm điều hoà: $$\Delta u=\Delta v=0$$.
- Trên một đĩa (hay hình chữ nhật), mọi hàm điều hoà $$u$$ có liên hợp điều hoà $$v$$, duy nhất sai khác hằng số, dựng bằng tích phân $$u_x$$ và $$-u_y$$.
- Trên miền có lỗ có thể không có liên hợp: $$\ln\lvert z\rvert$$ trên $$\mathbb{C}\setminus\{0\}$$ cần $$v=\arg z$$, không liên tục được.
- Thế phức $$u+iv$$ gói đường đẳng thế và đường dòng trong một hàm chỉnh hình.

</div>

Bài sau xét lớp hàm chỉnh hình quan trọng nhất: tổng của chuỗi luỹ thừa.
