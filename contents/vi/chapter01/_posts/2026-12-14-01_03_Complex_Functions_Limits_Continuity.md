---
layout: post
title: "Hàm phức, giới hạn và liên tục"
chapter: '01'
order: 3
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Hàm từ C vào C, giới hạn theo ε–δ, hàm liên tục, ảnh liên tục của tập compact và tập liên thông, liên tục đều; cách hình dung hàm phức bằng tô màu miền và ảnh của lưới."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- viết một hàm phức dưới dạng $$f=u+iv$$ và tính giới hạn theo định nghĩa $$\varepsilon$$–$$\delta$$;
- chứng minh một giới hạn không tồn tại bằng cách tiến về điểm đó theo hai hướng khác nhau;
- chứng minh hàm liên tục trên tập compact bị chặn, đạt giá trị lớn nhất của $$\lvert f\rvert$$ và liên tục đều;
- đọc một ảnh tô màu miền: màu là argument, độ sáng là mô-đun.

</div>

Một hàm phức $$f:\mathbb{C}\to\mathbb{C}$$ có đồ thị nằm trong $$\mathbb{C}^2\cong\mathbb{R}^4$$, nên không vẽ được như hàm một biến. Bài này định nghĩa giới hạn và liên tục, vốn giống hệt trường hợp $$\mathbb{R}^2\to\mathbb{R}^2$$, và giới thiệu hai cách nhìn hàm phức sẽ dùng suốt khoá học.

## Hàm phức

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm phức).** Một hàm phức trên $$S\subset\mathbb{C}$$ là quy tắc $$f:S\to\mathbb{C}$$. Viết $$z=x+iy$$ và $$f(z)=u(x,y)+iv(x,y)$$ với $$u=\operatorname{Re}f$$, $$v=\operatorname{Im}f$$ là hai hàm thực hai biến.
</div>

Ví dụ: $$f(z)=z^2=(x^2-y^2)+i\,2xy$$; $$f(z)=1/z=\dfrac{x}{x^2+y^2}-i\dfrac{y}{x^2+y^2}$$ trên $$\mathbb{C}\setminus\{0\}$$; $$f(z)=\bar z=x-iy$$.

## Giới hạn

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Giới hạn).** Cho $$f:S\to\mathbb{C}$$ và $$z_0$$ là điểm tụ của $$S$$. Ta nói $$\lim_{z\to z_0}f(z)=L$$ nếu với mọi $$\varepsilon>0$$ có $$\delta>0$$ sao cho

$$
z\in S,\quad 0<\lvert z-z_0\rvert<\delta\ \Longrightarrow\ \lvert f(z)-L\rvert<\varepsilon .
$$

</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Các tính chất của giới hạn).**

1. Giới hạn, nếu có, là duy nhất.
2. $$\lim f=L$$ khi và chỉ khi $$\lim u=\operatorname{Re}L$$ và $$\lim v=\operatorname{Im}L$$.
3. $$\lim_{z\to z_0}f(z)=L$$ khi và chỉ khi $$f(z_n)\to L$$ với mọi dãy $$z_n\in S\setminus\{z_0\}$$, $$z_n\to z_0$$.
4. Nếu $$\lim f=L$$, $$\lim g=M$$ thì $$\lim(f\pm g)=L\pm M$$, $$\lim fg=LM$$, và $$\lim f/g=L/M$$ khi $$M\ne0$$.
</div>

<div class="textbook-proof" markdown="1">
(2) suy từ $$\max(\lvert\operatorname{Re}w\rvert,\lvert\operatorname{Im}w\rvert)\le\lvert w\rvert\le\lvert\operatorname{Re}w\rvert+\lvert\operatorname{Im}w\rvert$$. (3) Chiều thuận là định nghĩa. Chiều nghịch: nếu $$\lim f\ne L$$, có $$\varepsilon>0$$ sao cho với mỗi $$n$$ có $$z_n\in S$$, $$0<\lvert z_n-z_0\rvert<1/n$$ mà $$\lvert f(z_n)-L\rvert\ge\varepsilon$$; dãy này trái giả thiết. (1) và (4) suy từ (3) và các tính chất tương ứng của dãy; riêng tích: $$\lvert f g-LM\rvert\le\lvert f\rvert\lvert g-M\rvert+\lvert M\rvert\lvert f-L\rvert$$, còn thương: khi $$\lvert g-M\rvert<\lvert M\rvert/2$$ thì $$\lvert g\rvert>\lvert M\rvert/2$$ và $$\lvert1/g-1/M\rvert\le 2\lvert g-M\rvert/\lvert M\rvert^2$$.
</div>

Khác với giới hạn một biến thực, $$z$$ có thể tiến về $$z_0$$ theo vô số hướng và đường. Định lý 1(3) cho cách chứng minh giới hạn *không* tồn tại: tìm hai dãy (hay hai đường) cho hai giới hạn khác nhau.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (giới hạn tồn tại).** $$\displaystyle\lim_{z\to i}\frac{z^2+1}{z-i}=\lim_{z\to i}(z+i)=2i$$, vì với $$z\ne i$$ hai biểu thức bằng nhau và $$\lvert(z+i)-2i\rvert=\lvert z-i\rvert$$: lấy $$\delta=\varepsilon$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (giới hạn không tồn tại).** $$f(z)=\bar z/z$$ trên $$\mathbb{C}\setminus\{0\}$$. Trên trục thực, $$z=t>0$$, $$f=1$$; trên trục ảo, $$z=it$$, $$f=-it/(it)=-1$$. Tổng quát, với $$z=re^{i\theta}$$, $$f(z)=e^{-2i\theta}$$ chỉ phụ thuộc hướng tiến tới. Do đó $$\lim_{z\to0}f(z)$$ không tồn tại.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (cẩn thận với các đường thẳng).** $$f(z)=\dfrac{x^2y}{x^4+y^2}$$ ($$z\ne0$$, giá trị thực). Trên mọi đường thẳng qua $$0$$, $$f\to0$$: với $$y=mx$$, $$f=\dfrac{mx}{x^2+m^2}\to0$$, và trên trục ảo $$f=0$$. Nhưng trên parabol $$y=x^2$$, $$f=\tfrac12$$. Giới hạn không tồn tại: kiểm tra mọi đường thẳng là chưa đủ.
</div>

## Hàm liên tục

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Liên tục).** $$f:S\to\mathbb{C}$$ *liên tục tại* $$z_0\in S$$ nếu với mọi $$\varepsilon>0$$ có $$\delta>0$$ sao cho $$z\in S$$, $$\lvert z-z_0\rvert<\delta$$ kéo theo $$\lvert f(z)-f(z_0)\rvert<\varepsilon$$. $$f$$ *liên tục trên* $$S$$ nếu liên tục tại mọi điểm của $$S$$. $$f$$ *liên tục đều* trên $$S$$ nếu $$\delta$$ chọn được chỉ phụ thuộc $$\varepsilon$$, không phụ thuộc $$z_0$$.
</div>

Từ Định lý 1: tổng, tích, thương (khi mẫu khác $$0$$), hợp của các hàm liên tục là liên tục. Các hàm $$z\mapsto\operatorname{Re}z$$, $$\operatorname{Im}z$$, $$\bar z$$, $$\lvert z\rvert$$ liên tục (thậm chí $$\big\lvert\lvert z\rvert-\lvert w\rvert\big\rvert\le\lvert z-w\rvert$$). Do đó mọi đa thức liên tục trên $$\mathbb{C}$$, mọi hàm hữu tỉ $$P/Q$$ liên tục trên $$\{Q\ne0\}$$.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Liên tục và tập mở).** Cho $$\Omega$$ mở. Hàm $$f:\Omega\to\mathbb{C}$$ liên tục khi và chỉ khi với mọi tập mở $$V\subset\mathbb{C}$$, tạo ảnh $$f^{-1}(V)$$ là tập mở.
</div>

<div class="textbook-proof" markdown="1">
Giả sử $$f$$ liên tục, $$V$$ mở và $$z_0\in f^{-1}(V)$$. Có $$\varepsilon>0$$ với $$D(f(z_0),\varepsilon)\subset V$$; chọn $$\delta$$ ứng với $$\varepsilon$$ và sao cho $$D(z_0,\delta)\subset\Omega$$, thì $$D(z_0,\delta)\subset f^{-1}(V)$$. Ngược lại, áp dụng giả thiết với $$V=D(f(z_0),\varepsilon)$$: $$f^{-1}(V)$$ mở, chứa $$z_0$$, nên chứa một đĩa $$D(z_0,\delta)$$; đó là $$\delta$$ cần tìm.
</div>

Hệ quả: các tập như $$\{\lvert z^2-1\rvert<1\}$$, $$\{\operatorname{Re}(z^3)>0\}$$ là mở; $$\{\lvert z^2-1\rvert\le1\}$$ là đóng (tạo ảnh của tập đóng qua hàm liên tục trên $$\mathbb{C}$$ là đóng, bằng cách lấy phần bù).

## Hàm liên tục trên tập compact và tập liên thông

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Ảnh của tập compact).** Nếu $$K$$ compact và $$f:K\to\mathbb{C}$$ liên tục thì:

1. $$f(K)$$ compact;
2. $$\lvert f\rvert$$ đạt giá trị lớn nhất và nhỏ nhất trên $$K$$;
3. $$f$$ liên tục đều trên $$K$$.
</div>

<div class="textbook-proof" markdown="1">
(1) Lấy dãy $$w_n=f(z_n)$$ trong $$f(K)$$. Theo Heine–Borel (bài 01-01) có dãy con $$z_{n_k}\to z\in K$$, và $$w_{n_k}=f(z_{n_k})\to f(z)\in f(K)$$. Vậy $$f(K)$$ compact theo dãy.

(2) $$\lvert f\rvert(K)$$ là tập compact của $$\mathbb{R}$$, tức đóng và bị chặn, nên chứa sup và inf của nó.

(3) Giả sử ngược lại: có $$\varepsilon>0$$ và các điểm $$z_n,z'_n\in K$$ với $$\lvert z_n-z'_n\rvert<1/n$$ nhưng $$\lvert f(z_n)-f(z'_n)\rvert\ge\varepsilon$$. Lấy dãy con $$z_{n_k}\to z\in K$$; khi đó cả $$z'_{n_k}\to z$$, và do $$f$$ liên tục tại $$z$$, $$\lvert f(z_{n_k})-f(z'_{n_k})\rvert\to0$$, mâu thuẫn.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 4 (Ảnh của tập liên thông).** Nếu $$S$$ liên thông và $$f:S\to\mathbb{C}$$ liên tục thì $$f(S)$$ liên thông. Đặc biệt, hàm liên tục giá trị thực trên tập liên thông có tính chất giá trị trung gian.
</div>

<div class="textbook-proof" markdown="1">
Nếu $$U,V$$ mở tách $$f(S)$$ thì $$f^{-1}(U)$$, $$f^{-1}(V)$$ là các tập mở tương đối của $$S$$ tách $$S$$: cụ thể, theo định nghĩa liên tục, với mỗi $$z\in S\cap f^{-1}(U)$$ có đĩa $$D_z$$ với $$f(D_z\cap S)\subset U$$; đặt $$U'=\bigcup D_z$$, xây $$V'$$ tương tự, thì $$U',V'$$ mở và tách $$S$$, mâu thuẫn. Phần sau: tập liên thông của $$\mathbb{R}$$ là khoảng.
</div>

Giả thiết compact là cần trong Định lý 3: $$f(z)=1/(1-z)$$ liên tục trên $$\mathbb{D}$$ nhưng không bị chặn; $$f(z)=1/z$$ liên tục trên $$D'(0,1)$$ nhưng không liên tục đều.

## Hình dung hàm phức

<div class="textbook-statement" markdown="1">
**Hai cách nhìn một hàm $$f:\Omega\to\mathbb{C}$$.**

1. **Tô màu miền (domain coloring).** Tô điểm $$z$$ bằng màu có sắc độ (hue) là $$\arg f(z)$$ và độ sáng tăng theo $$\lvert f(z)\rvert$$ (thường có thêm các vòng đồng mức của $$\ln\lvert f\rvert$$). Không điểm là nơi mọi màu gặp nhau; quanh một không điểm cấp $$m$$ bánh xe màu quay $$m$$ vòng.
2. **Ảnh của lưới.** Vẽ ảnh qua $$f$$ của các đường $$x=\text{const}$$ và $$y=\text{const}$$ (hoặc tròn, tia). Nếu $$f$$ chỉ quay và co giãn từng mảnh nhỏ thì ô vuông nhỏ biến thành ô gần vuông, điều sẽ được giải thích ở Chương 02.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (ảnh của lưới qua $$z^2$$).** Đường $$x=a$$ ($$a\ne0$$): $$u=a^2-y^2$$, $$v=2ay$$, khử $$y$$ được parabol $$u=a^2-\dfrac{v^2}{4a^2}$$ mở sang trái. Đường $$y=b$$ ($$b\ne0$$) cho $$u=\dfrac{v^2}{4b^2}-b^2$$, parabol mở sang phải. Hai họ parabol này cắt nhau vuông góc: tại giao điểm của $$x=a$$, $$y=b$$, tiếp tuyến là $$(-2y,2a)$$ và $$(2x,2b)$$ với $$(x,y)=(a,b)$$, tích vô hướng bằng $$-4ab+4ab=0$$.
</div>

## Minh hoạ

Chọn hàm $$f$$ trong danh sách. Thẻ "Tô màu miền" tô màu theo $$\arg f$$; thẻ "Ảnh của lưới" vẽ ảnh của lưới vuông.

{% include interactive-frame.html
  title="Tô màu miền của hàm phức"
  description="Chọn hàm; sắc độ là argument của f(z), các vòng đồng mức là mô-đun. Rê chuột để đọc giá trị."
  path="interactives/chapter01/topology_sphere.html?tab=color"
  height="660px"
%}

{% include interactive-frame.html
  title="Ảnh của lưới qua hàm phức"
  description="Lưới vuông bên trái, ảnh của nó qua f bên phải; đổi hàm và cỡ lưới."
  path="interactives/chapter01/topology_sphere.html?tab=grid"
  height="660px"
%}

## Bài tập

1. Viết $$f(z)=z^3$$ và $$f(z)=\dfrac{z}{\bar z+1}$$ dưới dạng $$u+iv$$.
2. Tính hoặc chứng minh không tồn tại: (a) $$\lim_{z\to0}\dfrac{(\operatorname{Re}z)^2}{\lvert z\rvert}$$; (b) $$\lim_{z\to0}\dfrac{z\operatorname{Re}z}{\lvert z\rvert^2}$$; (c) $$\lim_{z\to1+i}\dfrac{z^2-2i}{z-1-i}$$.
3. Chứng minh $$f(z)=z^2$$ liên tục đều trên $$\overline{\mathbb{D}}$$ nhưng không liên tục đều trên $$\mathbb{C}$$.
4. Tìm giá trị lớn nhất của $$\lvert z^2-1\rvert$$ trên $$\overline{\mathbb{D}}$$ và các điểm đạt giá trị đó.
5. Cho $$f$$ liên tục trên miền $$\Omega$$ và $$\lvert f(z)\rvert=1$$ với mọi $$z$$. Chứng minh rằng nếu $$f$$ chỉ nhận giá trị $$\pm1$$ thì $$f$$ hằng.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$z^3=(x^3-3xy^2)+i(3x^2y-y^3)$$. $$\dfrac{z}{\bar z+1}=\dfrac{z(z+1)}{\lvert z+1\rvert^2}=\dfrac{(x^2-y^2+x)+i(2xy+y)}{(x+1)^2+y^2}$$ (với $$z\ne-1$$).
2. (a) $$0$$, vì $$\dfrac{x^2}{\lvert z\rvert}\le\lvert z\rvert$$. (b) Không tồn tại: trên trục thực bằng $$1$$, trên trục ảo bằng $$0$$. (c) $$2+2i$$: $$z^2-2i=(z-1-i)(z+1+i)$$ vì $$(1+i)^2=2i$$.
3. Trên $$\overline{\mathbb{D}}$$: $$\lvert z^2-w^2\rvert=\lvert z+w\rvert\lvert z-w\rvert\le2\lvert z-w\rvert$$. Trên $$\mathbb{C}$$: $$z_n=n+1/n$$, $$w_n=n$$ có $$\lvert z_n-w_n\rvert\to0$$ nhưng $$\lvert z_n^2-w_n^2\rvert=2+1/n^2\ge2$$.
4. $$\lvert z^2-1\rvert\le\lvert z\rvert^2+1\le2$$, dấu bằng khi $$\lvert z\rvert=1$$ và $$z^2=-1$$, tức $$z=\pm i$$. Giá trị lớn nhất là $$2$$.
5. $$f(\Omega)\subset\{1,-1\}$$ liên thông theo Định lý 4, nên là một điểm.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Giới hạn và liên tục của hàm phức được định nghĩa bằng $$\varepsilon$$–$$\delta$$ như trong $$\mathbb{R}^2$$; giới hạn phải giống nhau theo mọi cách tiến tới.
- Trên tập mở, $$f$$ liên tục khi và chỉ khi tạo ảnh của tập mở là tập mở.
- Trên tập compact: hàm liên tục bị chặn, $$\lvert f\rvert$$ đạt max/min, và liên tục đều. Ảnh liên tục của tập liên thông là liên thông.
- Tô màu miền và ảnh của lưới là hai cách nhìn hàm $$\mathbb{C}\to\mathbb{C}$$.

</div>

Bài sau xét dãy hàm và chuỗi hàm, với khái niệm hội tụ đều.
