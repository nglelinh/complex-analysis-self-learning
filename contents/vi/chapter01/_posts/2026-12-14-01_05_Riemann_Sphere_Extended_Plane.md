---
layout: post
title: "Mặt cầu Riemann và mặt phẳng mở rộng"
chapter: '01'
order: 5
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Thêm điểm vô cực, phép chiếu nổi, khoảng cách dây cung, lân cận của ∞; đường tròn trên mặt cầu ứng với đường tròn hoặc đường thẳng trên mặt phẳng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- viết công thức phép chiếu nổi giữa mặt cầu đơn vị và $$\hat{\mathbb{C}}=\mathbb{C}\cup\{\infty\}$$ theo cả hai chiều;
- tính khoảng cách dây cung giữa hai điểm của $$\hat{\mathbb{C}}$$, kể cả $$\infty$$;
- chứng minh rằng đường tròn trên mặt cầu ứng với đường tròn hoặc đường thẳng trên mặt phẳng;
- nói chính xác $$\lim_{z\to\infty}f(z)=L$$ và $$\lim_{z\to z_0}f(z)=\infty$$, và mở rộng hàm hữu tỉ thành ánh xạ liên tục $$\hat{\mathbb{C}}\to\hat{\mathbb{C}}$$.

</div>

Ở Chương 00, phép nghịch đảo $$z\mapsto1/z$$ đổi chỗ $$0$$ với "một điểm ở vô cùng" chưa được định nghĩa. Riemann đề xuất thêm đúng *một* điểm $$\infty$$ và nhìn mặt phẳng mở rộng như một mặt cầu. Khi đó $$1/z$$ chỉ là một phép quay của mặt cầu, và đường thẳng là đường tròn đi qua $$\infty$$.

## Phép chiếu nổi

Gọi $$S^2=\{(x_1,x_2,x_3)\in\mathbb{R}^3:x_1^2+x_2^2+x_3^2=1\}$$ là mặt cầu đơn vị và $$N=(0,0,1)$$ là cực bắc. Đồng nhất $$\mathbb{C}$$ với mặt phẳng $$x_3=0$$ qua $$x+iy\leftrightarrow(x,y,0)$$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phép chiếu nổi).** Với $$P=(x_1,x_2,x_3)\in S^2\setminus\{N\}$$, đường thẳng qua $$N$$ và $$P$$ cắt mặt phẳng $$x_3=0$$ tại đúng một điểm $$z=\pi(P)$$. Ánh xạ $$\pi:S^2\setminus\{N\}\to\mathbb{C}$$ gọi là *phép chiếu nổi*. Đặt thêm $$\pi(N)=\infty$$ và $$\hat{\mathbb{C}}=\mathbb{C}\cup\{\infty\}$$, gọi là *mặt phẳng phức mở rộng* hay *mặt cầu Riemann*.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Công thức chiếu nổi).** Phép chiếu nổi là song ánh $$S^2\to\hat{\mathbb{C}}$$ với

$$
\pi(x_1,x_2,x_3)=\frac{x_1+ix_2}{1-x_3},\qquad \pi^{-1}(z)=\left(\frac{2\operatorname{Re}z}{\lvert z\rvert^2+1},\ \frac{2\operatorname{Im}z}{\lvert z\rvert^2+1},\ \frac{\lvert z\rvert^2-1}{\lvert z\rvert^2+1}\right).
$$

</div>

<div class="textbook-proof" markdown="1">
Đường thẳng qua $$N$$ và $$P$$: $$N+t(P-N)=(tx_1,tx_2,1+t(x_3-1))$$. Toạ độ thứ ba bằng $$0$$ khi $$t=1/(1-x_3)$$ (có nghĩa vì $$x_3<1$$), cho $$z=\dfrac{x_1+ix_2}{1-x_3}$$.

Ngược lại, cho $$z=x+iy$$, điểm trên đường thẳng từ $$N$$ tới $$(x,y,0)$$ là $$(sx,sy,1-s)$$. Điểm này nằm trên $$S^2$$ khi $$s^2\lvert z\rvert^2+(1-s)^2=1$$, tức $$s(s(\lvert z\rvert^2+1)-2)=0$$. Nghiệm $$s=0$$ là $$N$$; nghiệm còn lại $$s=2/(\lvert z\rvert^2+1)$$ cho công thức $$\pi^{-1}$$. Hai công thức là ngược của nhau, nên $$\pi$$ là song ánh từ $$S^2\setminus\{N\}$$ lên $$\mathbb{C}$$, và từ $$S^2$$ lên $$\hat{\mathbb{C}}$$.
</div>

Một vài điểm đáng nhớ: cực nam $$(0,0,-1)\mapsto0$$; xích đạo $$x_3=0$$ ứng với đường tròn đơn vị; bán cầu nam ứng với $$\mathbb{D}$$; $$\lvert z\rvert\to\infty$$ khi và chỉ khi $$\pi^{-1}(z)\to N$$.

### Video ngắn: Mặt Cầu Riemann và Phép Chiếu Nổi 3D (24 giây)

Video 3D phong cách studio sáng minh họa trực tiếp tia chiếu nổi từ cực Bắc $$N(\infty)$$ qua mặt cầu đơn vị xuống mặt phẳng phức $$\mathbb{C}$$: gốc $$0$$ ứng với cực Nam, đường tròn đơn vị là xích đạo, $$\lvert z \rvert \to \infty$$ hội tụ về cực Bắc, và mọi đường thẳng trên $$\mathbb{C}$$ biến thành đường tròn đi qua $$N$$.

{% include reel.html src="riemann-sphere-studio3d.mp4" caption="Mặt Cầu Riemann 3D (24 giây): phép chiếu nổi nối cực Bắc N(∞) với mặt phẳng phức ℂ." %}

## Khoảng cách dây cung

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Khoảng cách dây cung).** Với $$z,w\in\hat{\mathbb{C}}$$, $$\chi(z,w)$$ là khoảng cách Euclid trong $$\mathbb{R}^3$$ giữa $$\pi^{-1}(z)$$ và $$\pi^{-1}(w)$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Công thức khoảng cách dây cung).** Với $$z,w\in\mathbb{C}$$,

$$
\chi(z,w)=\frac{2\lvert z-w\rvert}{\sqrt{(1+\lvert z\rvert^2)(1+\lvert w\rvert^2)}},\qquad \chi(z,\infty)=\frac{2}{\sqrt{1+\lvert z\rvert^2}} .
$$

</div>

<div class="textbook-proof" markdown="1">
Với $$P,Q\in S^2$$: $$\lvert P-Q\rvert^2=2-2P\cdot Q$$. Đặt $$P=\pi^{-1}(z)$$, $$Q=\pi^{-1}(w)$$. Từ Định lý 1,

$$
P\cdot Q=\frac{4\operatorname{Re}(z\bar w)+(\lvert z\rvert^2-1)(\lvert w\rvert^2-1)}{(\lvert z\rvert^2+1)(\lvert w\rvert^2+1)} .
$$

Khi đó $$2-2P\cdot Q=\dfrac{2\big[(\lvert z\rvert^2+1)(\lvert w\rvert^2+1)-(\lvert z\rvert^2-1)(\lvert w\rvert^2-1)\big]-8\operatorname{Re}(z\bar w)}{(\lvert z\rvert^2+1)(\lvert w\rvert^2+1)}$$. Tử số bằng $$4\lvert z\rvert^2+4\lvert w\rvert^2-8\operatorname{Re}(z\bar w)=4\lvert z-w\rvert^2$$. Lấy căn được công thức thứ nhất. Với $$Q=N$$: $$P\cdot N=x_3=\dfrac{\lvert z\rvert^2-1}{\lvert z\rvert^2+1}$$, nên $$\lvert P-N\rvert^2=\dfrac{4}{\lvert z\rvert^2+1}$$.
</div>

Luôn có $$\chi(z,w)\le2$$ và $$\chi(z,w)\le2\lvert z-w\rvert$$. Trên mỗi tập bị chặn, $$\chi$$ và $$\lvert z-w\rvert$$ so sánh được với nhau (bài tập 4), nên chúng cho cùng các tập mở trong $$\mathbb{C}$$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $$\chi(0,\infty)=2$$ (hai cực đối nhau). $$\chi(1,i)=\dfrac{2\lvert1-i\rvert}{\sqrt{2\cdot2}}=\sqrt2$$, đúng là khoảng cách giữa $$(1,0,0)$$ và $$(0,1,0)$$. $$\chi(1,-1)=\dfrac{2\cdot2}{2}=2$$: $$1$$ và $$-1$$ là hai điểm đối tâm trên xích đạo.
</div>

## Lân cận của vô cực và giới hạn

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Lân cận của $$\infty$$, giới hạn vô cực).**

- Lân cận của $$\infty$$ là tập $$\{z:\lvert z\rvert>R\}\cup\{\infty\}$$ với $$R>0$$; nó ứng với một chỏm cầu quanh $$N$$. Tập $$U\subset\hat{\mathbb{C}}$$ mở nếu $$U\cap\mathbb{C}$$ mở và, khi $$\infty\in U$$, $$U$$ chứa một lân cận của $$\infty$$.
- $$\lim_{z\to\infty}f(z)=L$$ nghĩa là $$\lim_{w\to0}f(1/w)=L$$.
- $$\lim_{z\to z_0}f(z)=\infty$$ nghĩa là $$\lim_{z\to z_0}1/f(z)=0$$, tức $$\lvert f(z)\rvert\to\infty$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Mặt cầu Riemann compact).** $$\hat{\mathbb{C}}$$ với khoảng cách $$\chi$$ là không gian mêtric compact: mọi dãy trong $$\hat{\mathbb{C}}$$ có một dãy con hội tụ về một điểm của $$\hat{\mathbb{C}}$$. Các tập mở theo $$\chi$$ đúng là các tập mở ở Định nghĩa 3.
</div>

<div class="textbook-proof" markdown="1">
$$\pi^{-1}$$ là một phép đẳng cự từ $$(\hat{\mathbb{C}},\chi)$$ lên $$S^2$$ với khoảng cách Euclid, và $$S^2$$ đóng, bị chặn trong $$\mathbb{R}^3$$ nên compact theo dãy (Bolzano–Weierstrass trong $$\mathbb{R}^3$$, chứng minh như bài 01-01). Về tập mở: $$\chi(z,\infty)<\varepsilon$$ khi và chỉ khi $$\lvert z\rvert^2>4/\varepsilon^2-1$$, nên các $$\chi$$-đĩa quanh $$\infty$$ chính là các lân cận $$\{\lvert z\rvert>R\}\cup\{\infty\}$$; trên $$\mathbb{C}$$ hai khoảng cách cho cùng các tập mở.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (hàm hữu tỉ trên $$\hat{\mathbb{C}}$$).** Cho $$R=P/Q$$ với $$P,Q$$ không có nghiệm chung, $$\deg P=m$$, $$\deg Q=n$$. Đặt $$R(z_0)=\infty$$ tại nghiệm của $$Q$$, và $$R(\infty)=\lim_{z\to\infty}R(z)$$, bằng $$0$$ nếu $$m<n$$, bằng $$\infty$$ nếu $$m>n$$, bằng tỉ số hai hệ số cao nhất nếu $$m=n$$. Khi đó $$R:\hat{\mathbb{C}}\to\hat{\mathbb{C}}$$ liên tục theo $$\chi$$. Ví dụ $$\dfrac{2z+1}{z-3}$$: $$3\mapsto\infty$$, $$\infty\mapsto2$$.
</div>

## Đường tròn trên mặt cầu

<div class="textbook-theorem" markdown="1">
**Định lý 4 (Đường tròn ứng với đường tròn suy rộng).** Qua phép chiếu nổi, các đường tròn trên $$S^2$$ ứng đúng với các đường tròn suy rộng của $$\mathbb{C}$$: đường tròn không qua $$N$$ ứng với một đường tròn của $$\mathbb{C}$$, đường tròn qua $$N$$ ứng với một đường thẳng (cộng thêm điểm $$\infty$$).
</div>

<div class="textbook-proof" markdown="1">
Mỗi đường tròn trên $$S^2$$ là giao của $$S^2$$ với một mặt phẳng $$a_1x_1+a_2x_2+a_3x_3=a_0$$ có khoảng cách tới gốc nhỏ hơn $$1$$, tức $$a_1^2+a_2^2+a_3^2>a_0^2$$. Thay công thức $$\pi^{-1}(z)$$ với $$z=x+iy$$ và nhân với $$\lvert z\rvert^2+1$$:

$$
(a_3-a_0)(x^2+y^2)+2a_1x+2a_2y-(a_3+a_0)=0 .
$$

Đây là phương trình $$A z\bar z+\bar\beta z+\beta\bar z+D=0$$ của Chương 00 với $$A=a_3-a_0$$, $$\beta=a_1+ia_2$$, $$D=-(a_3+a_0)$$, và $$\lvert\beta\rvert^2-AD=a_1^2+a_2^2+a_3^2-a_0^2>0$$. Theo định lý về đường tròn suy rộng ở bài 00-04, đó là đường tròn khi $$A\ne0$$ và đường thẳng khi $$A=0$$. Mà $$A=0\iff a_3=a_0\iff N$$ nằm trên mặt phẳng. Ngược lại, mọi phương trình $$(A,\beta,D)$$ với $$\lvert\beta\rvert^2>AD$$ ứng với $$a_1=\operatorname{Re}\beta$$, $$a_2=\operatorname{Im}\beta$$, $$a_3=(A-D)/2$$, $$a_0=-(A+D)/2$$.
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 5 ($$1/z$$ là một phép quay của mặt cầu).** Qua phép chiếu nổi, ánh xạ $$z\mapsto1/z$$ (với $$0\mapsto\infty$$, $$\infty\mapsto0$$) ứng với phép quay góc $$\pi$$ quanh trục $$x_1$$: $$(x_1,x_2,x_3)\mapsto(x_1,-x_2,-x_3)$$.
</div>

<div class="textbook-proof" markdown="1">
Với $$z\ne0$$, $$1/z=\bar z/\lvert z\rvert^2$$. Thay vào công thức $$\pi^{-1}$$: toạ độ đầu là $$\dfrac{2x/\lvert z\rvert^2}{1/\lvert z\rvert^2+1}=\dfrac{2x}{1+\lvert z\rvert^2}=x_1$$; toạ độ thứ hai là $$\dfrac{-2y}{1+\lvert z\rvert^2}=-x_2$$; toạ độ thứ ba là $$\dfrac{1/\lvert z\rvert^2-1}{1/\lvert z\rvert^2+1}=\dfrac{1-\lvert z\rvert^2}{1+\lvert z\rvert^2}=-x_3$$. Các điểm $$0,\infty$$ là hai cực, đổi chỗ cho nhau.
</div>

Mệnh đề 5 cho một chứng minh khác của định lý ở bài 00-04 rằng $$1/z$$ biến đường tròn suy rộng thành đường tròn suy rộng: phép quay biến đường tròn trên mặt cầu thành đường tròn. Phép chiếu nổi còn *bảo toàn góc* giữa hai đường cong; ta sẽ chứng minh điều này ở Chương 09 khi nghiên cứu ánh xạ bảo giác.

## Minh hoạ

Kéo để xoay mặt cầu. Chọn một điểm $$z$$ trên mặt phẳng (hoặc vẽ đường tròn $$\lvert z-c\rvert=r$$): tia từ cực bắc cho điểm tương ứng trên mặt cầu, và khoảng cách dây cung hiện ở bảng bên.

{% include interactive-frame.html
  title="Mặt cầu Riemann và phép chiếu nổi"
  description="Kéo để xoay mặt cầu; đổi tâm và bán kính của đường tròn trên mặt phẳng để thấy ảnh của nó trên mặt cầu."
  path="interactives/chapter01/topology_sphere.html?tab=sphere"
  height="660px"
%}

## Bài tập

1. Tìm $$\pi^{-1}(z)$$ với $$z=1+i$$, và kiểm tra điểm tìm được nằm trên $$S^2$$.
2. Tìm ảnh trên mặt cầu của nửa mặt phẳng trên $$\mathbb{H}$$ và của đường thẳng $$\operatorname{Re}z=1$$.
3. Chứng minh rằng hai điểm $$z,w\in\mathbb{C}$$ có ảnh đối tâm trên mặt cầu khi và chỉ khi $$w=-1/\bar z$$.
4. Chứng minh rằng với $$\lvert z\rvert,\lvert w\rvert\le R$$: $$\dfrac{2\lvert z-w\rvert}{1+R^2}\le\chi(z,w)\le2\lvert z-w\rvert$$.
5. Tính $$\lim_{z\to\infty}\dfrac{iz^2+1}{(1+i)z^2-z}$$ và $$\lim_{z\to-i}\dfrac{z}{z^2+1}$$ trên $$\hat{\mathbb{C}}$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$\lvert z\rvert^2=2$$, $$\pi^{-1}(1+i)=\big(\tfrac23,\tfrac23,\tfrac13\big)$$, và $$\tfrac49+\tfrac49+\tfrac19=1$$.
2. $$\operatorname{Im}z>0\iff x_2>0$$: nửa mặt cầu $$x_2>0$$. $$\operatorname{Re}z=1$$ là đường thẳng $$z+\bar z=2$$, tức $$A=0$$, $$\beta=1$$, $$D=-2$$; theo chứng minh Định lý 4, mặt phẳng $$x_1+x_3=1$$ (đi qua $$N$$ và $$(1,0,0)$$).
3. Điểm đối tâm của $$P=\pi^{-1}(z)$$ là $$-P$$, và $$\pi(-P)=\dfrac{-x_1-ix_2}{1+x_3}$$. Với $$P=\pi^{-1}(z)$$ có $$1+x_3=\dfrac{2\lvert z\rvert^2}{\lvert z\rvert^2+1}$$, nên $$\pi(-P)=\dfrac{-2z}{2\lvert z\rvert^2}=-\dfrac{1}{\bar z}$$.
4. Mẫu số $$\sqrt{(1+\lvert z\rvert^2)(1+\lvert w\rvert^2)}$$ nằm giữa $$1$$ và $$1+R^2$$.
5. Giới hạn thứ nhất bằng $$\dfrac{i}{1+i}=\dfrac{1+i}{2}$$. Giới hạn thứ hai: $$z^2+1=(z-i)(z+i)$$ có không điểm đơn tại $$-i$$ còn tử khác $$0$$, nên giới hạn là $$\infty$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$\hat{\mathbb{C}}=\mathbb{C}\cup\{\infty\}$$ đồng nhất với mặt cầu đơn vị qua phép chiếu nổi $$\pi(x_1,x_2,x_3)=(x_1+ix_2)/(1-x_3)$$.
- Khoảng cách dây cung $$\chi(z,w)=2\lvert z-w\rvert/\sqrt{(1+\lvert z\rvert^2)(1+\lvert w\rvert^2)}$$ làm $$\hat{\mathbb{C}}$$ thành không gian compact; lân cận của $$\infty$$ là $$\{\lvert z\rvert>R\}\cup\{\infty\}$$.
- Đường tròn trên mặt cầu ứng với đường tròn hoặc đường thẳng của $$\mathbb{C}$$; $$1/z$$ là phép quay $$180^\circ$$ của mặt cầu.

</div>

Bài sau định nghĩa đường cong và đường đi, chuẩn bị cho tích phân đường ở Chương 04.
