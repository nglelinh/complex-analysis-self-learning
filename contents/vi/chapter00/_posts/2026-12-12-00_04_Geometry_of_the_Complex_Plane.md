---
layout: post
title: "Hình học trên mặt phẳng phức"
chapter: '00'
order: 4
lang: vi
categories:
- chapter00
lesson_type: required
excerpt: "Viết đường thẳng và đường tròn bằng một phương trình phức, đường tròn Apollonius, phép đồng dạng, phép nghịch đảo qua đường tròn đơn vị và tỉ số kép."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- viết đường thẳng và đường tròn bằng phương trình theo $$z$$ và $$\bar z$$, đọc ra tâm và bán kính;
- mô tả các phép tịnh tiến, quay, vị tự, đối xứng và nghịch đảo $$z\mapsto1/\bar z$$ bằng công thức phức;
- chứng minh rằng phép nghịch đảo biến đường thẳng và đường tròn thành đường thẳng hoặc đường tròn;
- dùng tỉ số kép để kiểm tra bốn điểm có cùng nằm trên một đường tròn hoặc đường thẳng hay không.

</div>

## Khoảng cách và đường thẳng

Khoảng cách giữa hai điểm $$z,w$$ là $$\lvert z-w\rvert$$. Đường thẳng qua hai điểm phân biệt $$a,b$$ gồm các điểm $$z=a+t(b-a)$$ với $$t\in\mathbb{R}$$. Nói cách khác, $$z$$ nằm trên đường thẳng đó khi và chỉ khi tỉ số $$\dfrac{z-a}{b-a}$$ là số thực, tức $$\operatorname{Im}\dfrac{z-a}{b-a}=0$$. Đoạn $$[a,b]$$ ứng với $$t\in[0,1]$$ và trung điểm là $$(a+b)/2$$.

## Phương trình đường thẳng và đường tròn

Đường tròn tâm $$a$$ bán kính $$\rho$$ là tập $$\lvert z-a\rvert=\rho$$. Vì $$\lvert z-a\rvert^2=(z-a)(\bar z-\bar a)$$, phương trình này khai triển thành $$z\bar z-\bar az-a\bar z+\lvert a\rvert^2-\rho^2=0$$. Đường thẳng $$px+qy=r$$ viết được dưới dạng $$\bar\beta z+\beta\bar z=r$$ với $$\beta=(p+iq)/2$$, vì $$2\operatorname{Re}(\bar\beta z)=px+qy$$. Cả hai là trường hợp riêng của một dạng chung.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phương trình đường tròn suy rộng).** Cho $$A,D\in\mathbb{R}$$ và $$\beta\in\mathbb{C}$$. Phương trình

$$
A\,z\bar z+\bar\beta z+\beta\bar z+D=0\qquad(\ast)
$$

có tập nghiệm khác rỗng và không phải một điểm khi và chỉ khi $$\lvert\beta\rvert^2>AD$$; khi đó:

- nếu $$A=0$$ (và $$\beta\ne0$$), tập nghiệm là một đường thẳng;
- nếu $$A\ne0$$, tập nghiệm là đường tròn tâm $$-\beta/A$$, bán kính $$\sqrt{\lvert\beta\rvert^2-AD}\,/\lvert A\rvert$$.

Ngược lại, mọi đường thẳng và mọi đường tròn đều có phương trình dạng $$(\ast)$$. Ta gọi chung chúng là *đường tròn suy rộng*.
</div>

<div class="textbook-proof" markdown="1">
Mục "ngược lại" đã được chỉ ra ở đoạn trước: đường tròn $$\lvert z-a\rvert=\rho$$ ứng với $$A=1$$, $$\beta=-a$$, $$D=\lvert a\rvert^2-\rho^2$$ và khi đó $$\lvert\beta\rvert^2-AD=\rho^2>0$$; đường thẳng $$px+qy=r$$ ứng với $$A=0$$, $$\beta=(p+iq)/2$$, $$D=-r$$ và $$\lvert\beta\rvert^2=(p^2+q^2)/4>0=AD$$.

Cho $$A\ne0$$. Chia $$(\ast)$$ cho $$A$$ rồi cộng $$\lvert\beta\rvert^2/A^2$$ vào hai vế:

$$
\Big(z+\frac{\beta}{A}\Big)\Big(\bar z+\frac{\bar\beta}{A}\Big)=\frac{\lvert\beta\rvert^2-AD}{A^2},\qquad\text{tức}\qquad \Big\lvert z+\frac{\beta}{A}\Big\rvert^2=\frac{\lvert\beta\rvert^2-AD}{A^2}.
$$

Đây là đường tròn khi vế phải dương. Cho $$A=0$$: $$\bar\beta z+\beta\bar z=2\operatorname{Re}(\bar\beta z)=-D$$ là một đường thẳng khi $$\beta\ne0$$ (và vô nghiệm hoặc là cả mặt phẳng nếu $$\beta=0$$).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Đường tròn Apollonius).** Cho $$a\ne b$$ và $$k>0$$. Tập $$\{z:\lvert z-a\rvert=k\lvert z-b\rvert\}$$ là đường trung trực của $$[a,b]$$ nếu $$k=1$$; nếu $$k\ne1$$ là đường tròn tâm $$\dfrac{a-k^2b}{1-k^2}$$ và bán kính $$\dfrac{k\lvert a-b\rvert}{\lvert1-k^2\rvert}$$.
</div>

<div class="textbook-proof" markdown="1">
Bình phương hai vế: $$(z-a)(\bar z-\bar a)=k^2(z-b)(\bar z-\bar b)$$, hay

$$
(1-k^2)z\bar z-(\bar a-k^2\bar b)z-(a-k^2b)\bar z+\lvert a\rvert^2-k^2\lvert b\rvert^2=0.
$$

Đây là $$(\ast)$$ với $$A=1-k^2$$, $$\beta=-(a-k^2b)$$, $$D=\lvert a\rvert^2-k^2\lvert b\rvert^2$$. Một phép tính trực tiếp cho $$\lvert\beta\rvert^2-AD=k^2\lvert a-b\rvert^2>0$$. Do đó Định lý 1 cho kết luận: với $$k=1$$ ($$A=0$$) là đường thẳng, với $$k\ne1$$ là đường tròn có tâm và bán kính như trên.
</div>

## Các phép biến hình cơ bản

Bảng sau liệt kê các phép biến hình của mặt phẳng được viết bằng công thức phức.

| Phép biến hình | Công thức | Ý nghĩa hình học |
|---|---|---|
| Tịnh tiến | $$z\mapsto z+b$$ | dịch chuyển theo véc-tơ $$b$$ |
| Quay | $$z\mapsto e^{i\alpha}z$$ | quay quanh $$0$$ góc $$\alpha$$ |
| Vị tự | $$z\mapsto\lambda z$$, $$\lambda>0$$ | co giãn tâm $$0$$ tỉ số $$\lambda$$ |
| Đồng dạng | $$z\mapsto az+b$$, $$a\ne0$$ | quay góc $$\arg a$$, vị tự tỉ số $$\lvert a\rvert$$, rồi tịnh tiến |
| Đối xứng trục thực | $$z\mapsto\bar z$$ | lấy đối xứng qua trục thực |
| Nghịch đảo | $$z\mapsto 1/\bar z$$ | điểm cùng tia với $$z$$ và có $$\lvert w\rvert\lvert z\rvert=1$$ |

Phép quay góc $$\alpha$$ quanh tâm $$c$$ là $$z\mapsto e^{i\alpha}(z-c)+c$$. Phép $$z\mapsto 1/z$$ là hợp của nghịch đảo $$z\mapsto1/\bar z$$ và đối xứng qua trục thực, vì $$1/z=\overline{1/\bar z}$$. Phép nghịch đảo cố định mọi điểm của đường tròn đơn vị, đưa phần trong ra ngoài và đổi chỗ $$0$$ với "điểm ở vô cùng" (khái niệm này sẽ được chính xác hoá ở Chương 01).

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Nghịch đảo biến đường tròn suy rộng thành đường tròn suy rộng).** Đặt $$J(z)=1/\bar z$$ cho $$z\ne0$$. Ảnh qua $$J$$ của một đường tròn suy rộng (không kể điểm $$0$$) là một đường tròn suy rộng. Cụ thể:

- đường tròn đi qua $$0$$ biến thành đường thẳng không đi qua $$0$$, và ngược lại;
- đường tròn không đi qua $$0$$ biến thành đường tròn không đi qua $$0$$;
- đường thẳng đi qua $$0$$ biến thành chính nó.

Vì $$1/z=\overline{J(z)}$$ và liên hợp biến đường tròn suy rộng thành đường tròn suy rộng, kết luận cũng đúng cho $$z\mapsto1/z$$.
</div>

<div class="textbook-proof" markdown="1">
Đặt $$w=1/\bar z$$, tức $$z=1/\bar w$$ và $$\bar z=1/w$$. Thay vào $$(\ast)$$:

$$
\frac{A}{w\bar w}+\frac{\bar\beta}{\bar w}+\frac{\beta}{w}+D=0.
$$

Nhân hai vế với $$w\bar w>0$$ được $$D\,w\bar w+\bar\beta w+\beta\bar w+A=0$$. Đó là phương trình dạng $$(\ast)$$ với $$(A,\beta,D)$$ thay bằng $$(D,\beta,A)$$, và điều kiện $$\lvert\beta\rvert^2>AD$$ không đổi. Thay $$z=0$$ vào $$(\ast)$$ thấy đường cong ban đầu đi qua $$0$$ khi và chỉ khi $$D=0$$. Ảnh có hệ số của $$w\bar w$$ bằng $$D$$, nên ảnh là đường thẳng khi và chỉ khi $$D=0$$; và ảnh đi qua $$0$$ khi và chỉ khi hệ số tự do mới $$A=0$$, tức đường cong ban đầu là đường thẳng. Từ đó suy ra ba trường hợp đã nêu.
</div>

## Tỉ số kép

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tỉ số kép).** Với bốn số phức phân biệt $$z_1,z_2,z_3,z_4$$,

$$
(z_1,z_2;z_3,z_4)=\frac{(z_1-z_3)(z_2-z_4)}{(z_1-z_4)(z_2-z_3)}.
$$

</div>

<div class="textbook-theorem" markdown="1">
**Định lý 4 (Điều kiện cùng đường tròn).** Bốn điểm phân biệt $$z_1,z_2,z_3,z_4$$ cùng nằm trên một đường tròn hoặc một đường thẳng khi và chỉ khi $$(z_1,z_2;z_3,z_4)\in\mathbb{R}$$.
</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng chứng minh.** Argument của tỉ số kép là hiệu của hai góc định hướng; hai góc này bằng nhau (mod $$\pi$$) đúng khi hai điểm nhìn đoạn $$z_3z_4$$ dưới cùng một góc.

Ta có $$\arg(z_1,z_2;z_3,z_4)=\arg\dfrac{z_1-z_3}{z_1-z_4}-\arg\dfrac{z_2-z_3}{z_2-z_4}$$. Số $$\arg\dfrac{z_j-z_3}{z_j-z_4}$$ là góc định hướng tại đỉnh $$z_j$$ từ tia $$z_jz_4$$ đến tia $$z_jz_3$$. Tỉ số kép thực khi và chỉ khi argument của nó thuộc $$\pi\mathbb{Z}$$, tức hai góc định hướng này bằng nhau modulo $$\pi$$. Theo định lý góc nội tiếp (dạng góc định hướng modulo $$\pi$$) điều đó xảy ra đúng khi $$z_1,z_2,z_3,z_4$$ cùng nằm trên một đường tròn hoặc đường thẳng.
</div>

Tỉ số kép sẽ là bất biến trung tâm của các biến đổi Möbius ở Chương 09; ở đây ta chỉ dùng nó như một phép kiểm tra.

## Ví dụ minh hoạ

<div class="textbook-example" markdown="1">
**Đường tròn Apollonius.** Tập $$\lvert z-1\rvert=2\lvert z+1\rvert$$ ứng với $$a=1$$, $$b=-1$$, $$k=2$$. Tâm: $$\dfrac{1-4(-1)}{1-4}=-\dfrac53$$; bán kính: $$\dfrac{2\cdot2}{\lvert1-4\rvert}=\dfrac43$$. Kiểm tra bằng toạ độ: $$(x-1)^2+y^2=4[(x+1)^2+y^2]$$ cho $$3x^2+3y^2+10x+3=0$$, tức $$(x+\tfrac53)^2+y^2=\tfrac{16}9$$.
</div>

<div class="textbook-example" markdown="1">
**Ảnh của đường thẳng $$\operatorname{Re}z=1$$ qua $$z\mapsto1/z$$.** Đường thẳng $$z+\bar z=2$$ có $$A=0$$, $$\beta=1$$, $$D=-2$$. Ảnh qua $$J$$ có $$(A',\beta',D')=(-2,1,0)$$, tức $$-2w\bar w+w+\bar w=0$$, hay $$\lvert w\rvert^2=\operatorname{Re}w$$, hay $$\lvert w-\tfrac12\rvert=\tfrac12$$. Đường tròn này đối xứng qua trục thực nên $$1/z$$ cho cùng một ảnh. Kiểm tra: $$z=1+it$$ cho $$1/z=\dfrac{1-it}{1+t^2}$$, và $$(\tfrac1{1+t^2}-\tfrac12)^2+\tfrac{t^2}{(1+t^2)^2}=\tfrac14$$.
</div>

<div class="textbook-example" markdown="1">
**Tỉ số kép.** Với $$1,i,-1,-i$$: $$(1,i;-1,-i)=\dfrac{(1+1)(i+i)}{(1+i)(i+1)}=\dfrac{4i}{2i}=2\in\mathbb{R}$$, đúng vì bốn điểm nằm trên đường tròn đơn vị. Với $$1,2,3,4$$: $$\dfrac{(1-3)(2-4)}{(1-4)(2-3)}=\dfrac43\in\mathbb{R}$$, vì bốn điểm thẳng hàng.
</div>

## Minh hoạ

Kéo tâm $$c$$ và thay đổi bán kính $$r$$ của đường tròn $$\lvert z-c\rvert=r$$; ảnh của nó qua $$w=1/z$$ luôn là đường tròn, trừ khi đường tròn đi qua gốc, khi đó ảnh là đường thẳng.

{% include interactive-frame.html
  title="Ảnh của đường tròn qua phép nghịch đảo 1/z"
  description="Kéo tâm c, đổi bán kính r; so sánh điểm vẽ được với công thức đóng."
  path="interactives/chapter00/complex_plane.html?tab=geom"
  height="640px"
%}

## Bài tập

1. Chứng minh rằng $$\lvert z\rvert^2-2\operatorname{Re}z+4\operatorname{Im}z-4=0$$ là một đường tròn và tìm tâm, bán kính.
2. Tìm ảnh của đường tròn $$\lvert z-1\rvert=1$$ qua $$w=1/z$$.
3. Tìm tâm và bán kính của tập $$\lvert z\rvert=2\lvert z-3\rvert$$.
4. Chứng minh $$z_1,z_2,z_3$$ là ba đỉnh của một tam giác đều (không suy biến) khi và chỉ khi $$z_1^2+z_2^2+z_3^2=z_1z_2+z_2z_3+z_3z_1$$.
5. Dùng tỉ số kép chứng minh bốn điểm $$0,1,i,1+i$$ cùng nằm trên một đường tròn.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. Với $$z=x+iy$$: $$x^2+y^2-2x+4y-4=0\iff(x-1)^2+(y+2)^2=9$$. Đó là đường tròn tâm $$1-2i$$, bán kính $$3$$.
2. Đường tròn $$\lvert z-1\rvert=1$$ có $$A=1$$, $$\beta=-1$$, $$D=0$$ (đi qua $$0$$). Ảnh qua $$J$$ có $$(A',\beta',D')=(0,-1,1)$$: $$-w-\bar w+1=0$$, tức $$\operatorname{Re}w=\tfrac12$$. Đường thẳng này đối xứng qua trục thực nên ảnh qua $$1/z$$ cũng là $$\operatorname{Re}w=\tfrac12$$. Kiểm tra: $$z=2\mapsto\tfrac12$$ và $$z=1+i\mapsto\tfrac{1-i}{2}$$.
3. Áp dụng Định lý 2 với $$a=0$$, $$b=3$$, $$k=2$$: tâm $$\dfrac{0-4\cdot3}{1-4}=4$$, bán kính $$\dfrac{2\cdot3}{3}=2$$. Tức $$(x-4)^2+y^2=4$$.
4. Đặt $$u=z_2-z_1$$, $$v=z_3-z_1$$. Tam giác đều khi và chỉ khi $$v=e^{\pm i\pi/3}u$$, tức $$t=v/u$$ thoả $$t^2-t+1=0$$ (hai nghiệm của phương trình này đúng là $$e^{\pm i\pi/3}$$). Nhân với $$u^2$$: $$v^2-uv+u^2=0$$. Khai triển $$(z_3-z_1)^2-(z_3-z_1)(z_2-z_1)+(z_2-z_1)^2=z_1^2+z_2^2+z_3^2-z_1z_2-z_2z_3-z_3z_1$$, nên điều kiện đã cho tương đương với tam giác đều.
5. $$(0,1;i,1+i)=\dfrac{(0-i)(1-1-i)}{(0-1-i)(1-i)}=\dfrac{(-i)(-i)}{-(1+i)(1-i)}=\dfrac{-1}{-2}=\dfrac12\in\mathbb{R}$$, nên bốn điểm đồng viền (đó là bốn đỉnh của hình vuông đơn vị).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Đường thẳng và đường tròn cùng có phương trình $$A z\bar z+\bar\beta z+\beta\bar z+D=0$$ với $$A,D$$ thực; đường tròn khi $$A\ne0$$, đường thẳng khi $$A=0$$.
- Nghịch đảo $$z\mapsto1/\bar z$$ đổi $$(A,\beta,D)\to(D,\beta,A)$$ nên biến đường tròn suy rộng thành đường tròn suy rộng; $$z\mapsto 1/z$$ cũng vậy.
- Bốn điểm đồng viền hoặc thẳng hàng khi và chỉ khi tỉ số kép của chúng là số thực.

</div>

Bài sau ôn lại các công cụ giải tích thực sẽ dùng xuyên suốt khoá học.
