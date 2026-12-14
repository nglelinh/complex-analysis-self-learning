---
layout: post
title: "Ứng dụng hiện đại"
chapter: '04'
order: 9
lang: vi
categories:
- chapter04
lesson_type: optional
excerpt: "Tích phân đường phức trong khí động học: lưu số, công thức Blasius và định lý Kutta–Joukowski tính lực nâng chỉ bằng tích phân của z^n trên đường tròn; chỉ số trong thuật toán đếm và tìm nghiệm đa thức (phương pháp Delves–Lyness)."
---

Chương 04 cho hai công cụ tính toán: $$\oint_{C(a,r)}(z-a)^n\,dz$$ chỉ khác $$0$$ khi $$n=-1$$, và chỉ số $$n(\gamma,a)$$ đếm số vòng quấn. Bài này cho thấy hai công cụ đó được dùng thật trong tính lực nâng của cánh máy bay và trong thuật toán tìm nghiệm.

## Hai ứng dụng

<div class="textbook-statement" markdown="1">
**Tóm lược.**

1. **Khí động học:** với dòng chảy phẳng lý tưởng, lực tác dụng lên một vật được tính bằng một tích phân đường phức quanh vật (công thức Blasius). Chỉ hệ số của $$1/z$$ trong khai triển của vận tốc phức góp vào tích phân, và từ đó suy ra lực nâng $$\rho V\Gamma$$ (định lý Kutta–Joukowski).
2. **Tìm nghiệm:** số nghiệm của đa thức $$p$$ bên trong một đường cong bằng chỉ số của đường cong ảnh $$p\circ\gamma$$ quanh $$0$$; các tích phân $$\frac1{2\pi i}\oint z^k\frac{p'}{p}\,dz$$ cho tổng luỹ thừa các nghiệm, đủ để tìm chính các nghiệm đó.
</div>

## Lưu số và lực nâng

Xét dòng chảy hai chiều, không nén, không xoáy của chất lỏng (hay không khí ở tốc độ thấp) quanh một vật. Vận tốc $$(u,v)$$ là gradient của thế vận tốc $$\varphi$$, và có hàm dòng $$\psi$$ với $$\varphi+i\psi=W(z)$$ chỉnh hình, gọi là *thế phức*. Theo Cauchy–Riemann, $$W'(z)=\varphi_x+i\psi_x=u-iv$$: đạo hàm của thế phức là *vận tốc phức liên hợp*.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1.** Với đường khép kín $$\gamma$$ trong vùng chảy,

$$
\oint_\gamma W'(z)\,dz=\Gamma+iQ,\qquad \Gamma=\oint_\gamma(u\,dx+v\,dy),\quad Q=\oint_\gamma(u\,dy-v\,dx).
$$

$$\Gamma$$ là *lưu số* (circulation) quanh $$\gamma$$, $$Q$$ là lưu lượng đi ra qua $$\gamma$$.
</div>

<div class="textbook-proof" markdown="1">
$$(u-iv)(dx+i\,dy)=(u\,dx+v\,dy)+i(u\,dy-v\,dx)$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (dòng chảy quanh trụ tròn có lưu số).** Trụ bán kính $$a$$, dòng chảy xa có vận tốc $$V$$ theo chiều $$x$$, cộng một xoáy quanh trụ:

$$
W(z)=V\Big(z+\frac{a^2}{z}\Big)+\frac{i\Gamma}{2\pi}\log z,\qquad W'(z)=V\Big(1-\frac{a^2}{z^2}\Big)+\frac{i\Gamma}{2\pi z}.
$$

$$\log z$$ đa trị, nhưng $$W'$$ đơn trị và chỉnh hình ngoài trụ. Theo Định lý 2 của bài 04-01, trên mọi đường tròn $$C(0,R)$$, $$R>a$$, chỉ số hạng $$\frac{i\Gamma}{2\pi z}$$ góp vào tích phân:

$$
\oint_{C(0,R)}W'(z)\,dz=\frac{i\Gamma}{2\pi}\cdot2\pi i=-\Gamma .
$$

Vậy lưu số ngược chiều kim đồng hồ là $$-\Gamma$$: với $$\Gamma>0$$ không khí quay quanh trụ theo chiều kim đồng hồ, chảy nhanh hơn ở phía trên, chậm hơn ở phía dưới. Theo định lý Cauchy dạng chu trình (bài 04-06), mọi đường khép kín quấn một vòng quanh trụ đều cho cùng giá trị.
</div>

Lực tác dụng lên vật (trên một mét chiều dài theo phương vuông góc với mặt phẳng) được cho bởi công thức Blasius, suy từ định luật Bernoulli $$p+\tfrac12\rho\lvert W'\rvert^2=\text{const}$$ (ta nhận công thức, không chứng minh ở đây):

<div class="textbook-statement" markdown="1">
**Công thức Blasius.** Với $$\gamma$$ là đường khép kín quấn một vòng quanh vật, $$\rho$$ là khối lượng riêng của chất lưu, lực $$F=(F_x,F_y)$$ thoả

$$
F_x-iF_y=\frac{i\rho}{2}\oint_\gamma\big(W'(z)\big)^2\,dz .
$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (định lý Kutta–Joukowski cho trụ tròn).** Bình phương vận tốc phức ở Ví dụ 1 là một tổng hữu hạn các luỹ thừa của $$z$$:

$$
\big(W'\big)^2=V^2\Big(1-\frac{a^2}{z^2}\Big)^2+\frac{i\Gamma V}{\pi}\cdot\frac1z\Big(1-\frac{a^2}{z^2}\Big)-\frac{\Gamma^2}{4\pi^2z^2}.
$$

Chỉ số hạng $$\frac{i\Gamma V}{\pi z}$$ có luỹ thừa $$-1$$, nên $$\oint(W')^2\,dz=2\pi i\cdot\frac{i\Gamma V}{\pi}=-2\Gamma V$$ và

$$
F_x-iF_y=\frac{i\rho}2(-2\Gamma V)=-i\rho V\Gamma,\qquad F_x=0,\quad F_y=\rho V\Gamma .
$$

Lực hướng lên, độ lớn $$\rho V\Gamma$$, và không có lực cản. Với không khí $$\rho=1{,}225$$ kg/m³, $$V=50$$ m/s, $$\Gamma=100$$ m²/s, lực nâng là $$1{,}225\cdot50\cdot100=6125$$ N trên mỗi mét, bằng trọng lượng khoảng $$624$$ kg. Tính số tích phân trên $$C(0,2)$$ với $$a=1$$ cho đúng $$-10000$$ và $$-6125i$$.
</div>

Kết quả $$F_y=\rho V\Gamma$$ đúng cho mọi vật, không riêng trụ tròn: ở xa vật, $$W'(z)=V+\frac{c_{-1}}{z}+\frac{c_{-2}}{z^2}+\cdots$$ (khai triển Laurent, Chương 06), và lập luận như trên chỉ dùng hệ số $$c_{-1}=\frac{i\Gamma}{2\pi}$$ (với quy ước dấu của Ví dụ 1). Với một cánh máy bay, lưu số $$\Gamma$$ được chọn sao cho dòng chảy rời cạnh sau của cánh một cách trơn (điều kiện Kutta); Chương 09 dựng cánh bằng ánh xạ Joukowski và tính $$\Gamma$$ cụ thể. Việc dòng chảy lý tưởng không cho lực cản (nghịch lý d'Alembert) cũng hiện ra từ phép tính trên: $$F_x=0$$.

## Đếm và tìm nghiệm bằng chỉ số

<div class="textbook-theorem" markdown="1">
**Mệnh đề 2.** Cho đa thức $$p$$ bậc $$n\ge1$$ với các nghiệm $$z_1,\dots,z_n$$ (kể cả bội), và đường khép kín $$\gamma$$ không qua nghiệm nào. Khi đó với mọi số nguyên $$k\ge0$$:

$$
\frac1{2\pi i}\oint_\gamma z^k\frac{p'(z)}{p(z)}\,dz=\sum_{j=1}^nn(\gamma,z_j)\,z_j^k .
$$

Đặc biệt với $$k=0$$, vế trái bằng $$n(p\circ\gamma,0)$$, và nếu $$\gamma$$ là đường cong đơn có chỉ số $$1$$ quanh các điểm bên trong, nó bằng số nghiệm bên trong $$\gamma$$.
</div>

<div class="textbook-proof" markdown="1">
Từ $$p(z)=c\prod_j(z-z_j)$$, lấy đạo hàm logarit: $$\dfrac{p'}{p}=\sum_j\dfrac1{z-z_j}$$. Viết $$z^k=\big((z-z_j)+z_j\big)^k=z_j^k+(z-z_j)q_j(z)$$ với $$q_j$$ là đa thức. Khi đó $$\dfrac{z^k}{z-z_j}=\dfrac{z_j^k}{z-z_j}+q_j(z)$$; số hạng thứ nhất cho $$2\pi i\,n(\gamma,z_j)z_j^k$$, số hạng thứ hai có nguyên hàm nên cho $$0$$. Với $$k=0$$, đổi biến $$w=p(\gamma(t))$$: $$\oint_{p\circ\gamma}\frac{dw}{w}=\int\frac{p'(\gamma(t))\gamma'(t)}{p(\gamma(t))}dt$$.
</div>

Chương 08 mở rộng Mệnh đề 2 cho hàm chỉnh hình bất kỳ (nguyên lý argument). Với đa thức, nó đã đủ cho một thuật toán: tính số các tích phân $$s_k=\frac1{2\pi i}\oint_\gamma z^k\frac{p'}{p}\,dz$$ bằng quy tắc hình thang trên đường tròn (rất chính xác cho hàm tuần hoàn trơn), đọc $$s_0$$ để biết có bao nhiêu nghiệm bên trong, rồi dùng $$s_1,s_2,\dots$$ để dựng lại các nghiệm. L. M. Delves và J. N. Lyness đề xuất cách làm này năm 1967; nó vẫn được dùng để tìm nghiệm của hàm chỉnh hình trong một vùng cho trước, khi không có điểm xuất phát tốt cho phương pháp Newton.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $$p(z)=z^3-2z+2$$ có một nghiệm thực $$\approx-1{,}76929$$ và hai nghiệm phức $$\approx0{,}88465\pm0{,}58974i$$, mô-đun $$\approx1{,}06320$$. Tính số trên các đường tròn $$C(0,r)$$:

| $$r$$ | $$s_0$$ | $$s_1$$ | $$s_2$$ |
|---|---|---|---|
| $$1$$ | $$0$$ | $$0$$ | $$0$$ |
| $$1{,}5$$ | $$2$$ | $$1{,}76929$$ | $$0{,}86960$$ |
| $$2$$ | $$3$$ | $$0$$ | $$4$$ |

Với $$r=1{,}5$$: có $$2$$ nghiệm bên trong, tổng $$s_1=1{,}76929$$ và tích $$e_2=\frac{s_1^2-s_2}{2}=1{,}13040$$. Giải $$z^2-1{,}76929z+1{,}13040=0$$ được đúng $$0{,}88465\pm0{,}58974i$$. Với $$r=2$$: $$s_1=0$$ và $$s_2=4$$ khớp với hệ số của $$p$$ (tổng ba nghiệm bằng $$0$$, tổng bình phương bằng $$0^2-2\cdot(-2)=4$$).
</div>

## Câu hỏi suy ngẫm

1. Trong Ví dụ 2, nếu bỏ xoáy ($$\Gamma=0$$) thì lực bằng bao nhiêu? Điều đó có phù hợp với trực giác về một trụ tròn đặt trong gió không?
2. Vì sao lực nâng chỉ phụ thuộc hệ số của $$1/z$$, không phụ thuộc hình dạng chi tiết của vật?
3. Trong Ví dụ 3, chuyện gì xảy ra với phép tính số khi $$r$$ rất gần $$1{,}0632$$?

<details markdown="1">
<summary>Gợi ý</summary>

1. $$F=0$$: không lực nâng, không lực cản. Trong thực tế, một trụ tròn trong gió chịu lực cản do độ nhớt và sự tách dòng phía sau, mô hình lý tưởng bỏ qua. Lực nâng thì đúng là bằng $$0$$ khi dòng chảy đối xứng. Khi trụ quay, độ nhớt tạo ra lưu số và có lực nâng (hiệu ứng Magnus).
2. Theo định lý Cauchy dạng chu trình, tích phân Blasius có thể lấy trên một đường tròn rất lớn, nơi chỉ khai triển của $$W'$$ ở xa vật quan trọng. Trên đó, theo Định lý 2 của bài 04-01, mọi luỹ thừa trừ $$z^{-1}$$ cho tích phân $$0$$.
3. Đường tròn đi gần hai nghiệm, $$p'/p$$ rất lớn trên một đoạn ngắn và quy tắc hình thang cần rất nhiều điểm mới chính xác; khi $$r$$ đúng bằng mô-đun nghiệm, tích phân không xác định. Thuật toán thực tế chọn đường tròn tránh xa nghiệm hoặc chia nhỏ vùng.

</details>
