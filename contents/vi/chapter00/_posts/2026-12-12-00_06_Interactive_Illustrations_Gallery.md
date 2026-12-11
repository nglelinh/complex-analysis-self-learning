---
layout: post
title: "Thư viện Minh hoạ"
chapter: '00'
order: 6
lang: vi
categories:
- chapter00
lesson_type: optional
excerpt: "Bốn Minh hoạ của Chương 00: phép toán, dạng cực và luỹ thừa, căn bậc n, nghịch đảo 1/z; mỗi Minh hoạ kèm câu hỏi khám phá có đáp án."
---

Chương 00 chỉ dùng đại số và hình học phẳng, nên mọi kết quả đều có thể *nhìn thấy*: phép cộng là phép cộng véc-tơ, phép nhân là quay cộng co giãn, căn bậc $$n$$ là đa giác đều, và phép nghịch đảo uốn đường tròn thành đường tròn. Thư viện này gom bốn Minh hoạ của chương vào một chỗ, mỗi Minh hoạ có câu hỏi khám phá để bạn tự kiểm tra một khẳng định bằng thí nghiệm trước khi chứng minh nó.

## Bốn hiện tượng cần quan sát

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** Bốn điều nên *thấy* bằng mắt sau khi chơi với các Minh hoạ dưới đây:

1. Phép cộng $$z_1+z_2$$ là đường chéo của hình bình hành dựng trên hai mũi tên; phép nhân $$z_1z_2$$ nhân mô-đun và cộng argument.
2. Các luỹ thừa $$z,z^2,z^3,\dots$$ nằm trên một đường xoắn ốc, thu vào trong nếu $$\lvert z\rvert<1$$, mở ra ngoài nếu $$\lvert z\rvert>1$$, và đi vòng quanh đường tròn nếu $$\lvert z\rvert=1$$.
3. Các căn bậc $$n$$ của $$w$$ là các đỉnh của $$n$$-giác đều, tổng của chúng bằng $$0$$.
4. Qua $$w=1/z$$, đường tròn không đi qua $$0$$ biến thành đường tròn; đường tròn đi qua $$0$$ biến thành đường thẳng.
</div>

## Minh hoạ 1: phép toán trên mặt phẳng phức

{% include interactive-frame.html
  title="Phép toán trên mặt phẳng phức"
  description="Kéo z₁, z₂ hoặc nhập số; chọn phép cộng, trừ, nhân, chia."
  path="interactives/chapter00/complex_plane.html?tab=arith"
  height="640px"
%}

**Câu hỏi khám phá.**

1. Đặt $$z_1=3+2i$$ và $$z_2=i$$, chọn phép nhân. Mũi tên $$z_1$$ quay đi bao nhiêu độ, và kết quả là số nào?
2. Với $$z_1=3+2i$$, $$z_2=1-i$$, phép chia cho kết quả nào? So sánh góc của thương với hiệu hai góc.
3. Nếu $$\lvert z_2\rvert=1$$, mô-đun của $$z_1z_2$$ thay đổi thế nào so với $$\lvert z_1\rvert$$?

<details markdown="1">
<summary>Gợi ý</summary>

1. Nhân với $$i$$ quay $$90^\circ$$ ngược chiều kim đồng hồ: $$(3+2i)i=-2+3i$$.
2. $$\dfrac{3+2i}{1-i}=\dfrac{(3+2i)(1+i)}{2}=\dfrac{1+5i}{2}=0{,}5+2{,}5i$$. Góc của thương bằng góc của $$z_1$$ trừ góc của $$z_2$$ (khoảng $$33{,}69^\circ-(-45^\circ)=78{,}69^\circ$$).
3. Không đổi: $$\lvert z_1z_2\rvert=\lvert z_1\rvert\lvert z_2\rvert=\lvert z_1\rvert$$, và phép nhân chỉ là phép quay.

</details>

## Minh hoạ 2: dạng cực và các luỹ thừa

{% include interactive-frame.html
  title="Dạng cực và các luỹ thừa của z"
  description="Kéo điểm z hoặc nhập số; chọn số mũ k bằng thanh trượt."
  path="interactives/chapter00/complex_plane.html?tab=polar"
  height="640px"
%}

**Câu hỏi khám phá.**

1. Với $$z=1+i$$ và $$k=8$$, các luỹ thừa đi đâu và $$z^8$$ bằng bao nhiêu?
2. Với $$z=0{,}5+0{,}5i$$ và $$k=8$$ thì sao?
3. Với $$z=0{,}8+0{,}6i$$ ($$\lvert z\rvert=1$$), các luỹ thừa có quay về đúng điểm $$1$$ không?

<details markdown="1">
<summary>Gợi ý</summary>

1. $$\lvert z\rvert=\sqrt2>1$$ nên đường xoắn ốc mở ra ngoài; $$(1+i)^8=(2i)^4=16$$.
2. $$\lvert z\rvert=\tfrac1{\sqrt2}<1$$ nên xoắn ốc thu vào trong, $$\lvert z^8\rvert=\tfrac1{16}$$.
3. Các luỹ thừa nằm trên đường tròn đơn vị nhưng không bao giờ trở về $$1$$: $$z$$ là nghiệm của $$5z^2-8z+5=0$$, đa thức không monic và bất khả quy trên $$\mathbb{Q}$$, trong khi mọi căn của đơn vị là nghiệm của một đa thức monic hệ số nguyên. Vậy $$z$$ không phải căn của đơn vị, dù $$\lvert z\rvert=1$$. Đây là minh hoạ cho việc góc $$\arctan(3/4)$$ không là bội hữu tỉ của $$\pi$$.

</details>

## Minh hoạ 3: căn bậc $$n$$

{% include interactive-frame.html
  title="Các căn bậc n của một số phức"
  description="Thay đổi ρ, φ và n; quan sát n-giác đều và tổng các căn."
  path="interactives/chapter00/complex_plane.html?tab=roots"
  height="640px"
%}

**Câu hỏi khám phá.**

1. Đặt $$\rho=64$$, $$\varphi=0$$, $$n=6$$. Bán kính của lục giác là bao nhiêu?
2. Đặt $$\rho=8$$, $$\varphi=90^\circ$$, $$n=3$$. Đọc ra ba căn và đối chiếu với bài 3.
3. Kéo $$\varphi$$ từ $$-180^\circ$$ đến $$180^\circ$$ (điểm $$w$$ đi hết một vòng và trở về chỗ cũ). Tập các căn có thay đổi không, và căn $$z_0$$ (màu vàng) đã đi đến vị trí nào?

<details markdown="1">
<summary>Gợi ý</summary>

1. $$64^{1/6}=2$$, lục giác đều nội tiếp đường tròn bán kính $$2$$.
2. $$\sqrt3+i$$, $$-\sqrt3+i$$ và $$-2i$$, đúng như ví dụ căn bậc ba của $$8i$$.
3. Tập các căn không đổi, nhưng từng căn dịch sang vị trí của căn kế tiếp: $$z_k$$ đến chỗ của $$z_{k+1}$$ (cộng góc $$2\pi/n$$), nên $$z_0$$ đứng ở vị trí cũ của $$z_1$$. Quan sát này là điểm khởi đầu của khái niệm nhánh và mặt Riemann ở Chương 03 và Chương 12.

</details>

## Minh hoạ 4: nghịch đảo $$1/z$$

{% include interactive-frame.html
  title="Ảnh của đường tròn qua phép nghịch đảo 1/z"
  description="Kéo tâm c, đổi bán kính r; so sánh điểm vẽ được với công thức đóng."
  path="interactives/chapter00/complex_plane.html?tab=geom"
  height="640px"
%}

**Câu hỏi khám phá.**

1. Đặt tâm $$c=2+i$$ và $$r=1{,}2$$. Đọc ra tâm và bán kính của ảnh.
2. Đặt $$c=1$$, $$r=1$$ (đường tròn đi qua $$0$$). Ảnh là gì?
3. Đặt $$c=0$$. Ảnh của đường tròn bán kính $$r$$ là gì?

<details markdown="1">
<summary>Gợi ý</summary>

1. Ảnh là đường tròn tâm $$\dfrac{\bar c}{\lvert c\rvert^2-r^2}=\dfrac{2-i}{3{,}56}\approx0{,}562-0{,}281i$$ và bán kính $$\dfrac{r}{\lvert\lvert c\rvert^2-r^2\rvert}=\dfrac{1{,}2}{3{,}56}\approx0{,}337$$.
2. Ảnh là đường thẳng $$\operatorname{Re}w=\tfrac12$$ (đường tròn đi qua gốc biến thành đường thẳng).
3. Ảnh là đường tròn tâm $$0$$ bán kính $$1/r$$: nghịch đảo đổi các đường tròn đồng tâm tại gốc trong và ngoài đường tròn đơn vị.

</details>

## Câu hỏi gợi ý khi học

1. Minh hoạ nào cho thấy rõ nhất rằng $$\operatorname{Arg}$$ không cộng được, còn $$\arg$$ thì cộng được như các tập?
2. Vì sao tổng các căn bậc $$n$$ bằng $$0$$ có thể "nhìn" thấy từ tính đối xứng của đa giác đều?
3. Phép nghịch đảo cho bạn dự đoán gì về cách hình dung hàm $$1/z$$ ở Chương 01 (mặt cầu Riemann)?

## Liên kết tới các bài chính

- [00.01 Trường số phức]({{ site.baseurl }}/contents/vi/chapter00/00_01_Complex_Number_Field/)
- [00.02 Dạng cực, công thức Euler và de Moivre]({{ site.baseurl }}/contents/vi/chapter00/00_02_Polar_Form_Euler_de_Moivre/)
- [00.03 Căn bậc n và phương trình đa thức]({{ site.baseurl }}/contents/vi/chapter00/00_03_Roots_and_Polynomial_Equations/)
- [00.04 Hình học trên mặt phẳng phức]({{ site.baseurl }}/contents/vi/chapter00/00_04_Geometry_of_the_Complex_Plane/)
