---
layout: post
title: "Ứng dụng hiện đại"
chapter: '02'
order: 9
lang: vi
categories:
- chapter02
lesson_type: optional
excerpt: "Thế phức của dòng chảy quanh hình trụ, đạo hàm Wirtinger trong tối ưu và học máy với tham số phức, bán kính hội tụ khi tính toán bằng chuỗi Taylor."
---

Chương 02 cho ba công cụ: hàm chỉnh hình như phép quay kèm co giãn cục bộ, hàm điều hoà như phần thực của hàm chỉnh hình, và chuỗi luỹ thừa với bán kính hội tụ. Bài này cho thấy mỗi công cụ được dùng ở đâu ngày nay.

## Ba ứng dụng

<div class="textbook-statement" markdown="1">
**Tóm lược.**

1. **Khí động học:** dòng chảy phẳng lý tưởng được mô tả bằng một hàm chỉnh hình duy nhất, thế phức $$F=\phi+i\psi$$; vận tốc đọc ra từ $$F'$$.
2. **Tối ưu với tham số phức:** hàm mất mát thực không thể chỉnh hình, nên gradient được tính bằng đạo hàm Wirtinger $$\partial/\partial\bar z$$; các thư viện học máy dùng đúng quy ước này.
3. **Tính toán bằng chuỗi:** bán kính hội tụ, do điểm kỳ dị phức quyết định, cho biết cần bao nhiêu số hạng và nên khai triển quanh điểm nào.
</div>

## Thế phức và dòng chảy quanh hình trụ

Với dòng chảy phẳng, không nén được và không xoáy, vận tốc $$(p,q)$$ thoả $$p_x+q_y=0$$ và $$q_x-p_y=0$$. Câu hỏi suy ngẫm 1 của bài 02-08 cho thấy $$p-iq$$ thoả Cauchy–Riemann. Trên một đĩa, $$p-iq$$ có nguyên hàm (Chương 04), tức $$p-iq=F'$$ với một hàm chỉnh hình $$F=\phi+i\psi$$, gọi là *thế phức*: $$\phi$$ là thế vận tốc, $$\psi$$ là hàm dòng, và đường dòng là các đường $$\psi=\text{const}$$ (bài 02-04).

<div class="textbook-example" markdown="1">
**Ví dụ 1 (dòng chảy quanh hình trụ).** Thế phức

$$
F(z)=U\left(z+\frac{a^2}{z}\right),\qquad \lvert z\rvert\ge a,
$$

mô tả dòng chảy đều tốc độ $$U$$ theo phương ngang đi qua một hình trụ bán kính $$a$$. Hàm dòng $$\psi=U\left(y-\dfrac{a^2y}{x^2+y^2}\right)$$ bằng $$0$$ trên đường tròn $$\lvert z\rvert=a$$, nên chất lỏng không xuyên qua thành trụ. Vận tốc phức là

$$
F'(z)=U\left(1-\frac{a^2}{z^2}\right).
$$

Trên thành trụ $$z=ae^{i\theta}$$: $$\lvert F'\rvert=U\lvert1-e^{-2i\theta}\rvert=2U\lvert\sin\theta\rvert$$. Vận tốc bằng $$0$$ tại hai *điểm dừng* $$\theta=0,\pi$$ và lớn nhất bằng $$2U$$ ở đỉnh và đáy trụ. Với $$U=10$$ m/s, tốc độ ở đỉnh trụ là $$20$$ m/s. Theo định luật Bernoulli, hệ số áp suất $$C_p=1-\lvert F'\rvert^2/U^2=1-4\sin^2\theta$$ bằng $$-3$$ ở đỉnh trụ.
</div>

Thêm một số hạng xoáy $$\dfrac{\Gamma}{2\pi i}\log z$$ vào $$F$$ làm dòng chảy bất đối xứng, và định lý Kutta–Joukowski cho lực nâng trên mỗi mét chiều dài là $$L=\rho U\Gamma$$. Với không khí $$\rho=1{,}225$$ kg/m³, $$U=50$$ m/s, $$\Gamma=20$$ m²/s: $$L=1225$$ N/m. Ánh xạ bảo giác Joukowski $$w=z+1/z$$ biến đường tròn thành mặt cắt cánh máy bay, và chuyển kết quả trên hình trụ sang cánh (Chương 10). Minh hoạ "Đường mức" với $$z+1/z$$ vẽ đúng dòng chảy của Ví dụ 1 với $$U=a=1$$.

## Đạo hàm Wirtinger trong tối ưu và học máy

Trong xử lý tín hiệu, ảnh cộng hưởng từ (MRI), radar và truyền thông, dữ liệu và tham số thường là số phức. Hàm mất mát $$\mathcal L(z)$$ luôn có giá trị thực. Theo Định lý 5 của bài 02-02, một hàm chỉnh hình chỉ nhận giá trị thực trên một miền là hằng, nên $$\mathcal L$$ không có đạo hàm phức theo nghĩa của Chương 02. Cách làm là xem $$\mathcal L$$ như hàm của $$(x,y)$$ và dùng gradient thực, viết gọn bằng Wirtinger:

<div class="textbook-statement" markdown="1">
**Gradient của hàm thực theo biến phức.** Nếu $$\mathcal L$$ khả vi thực thì gradient $$(\mathcal L_x,\mathcal L_y)$$, viết như số phức, là

$$
\mathcal L_x+i\mathcal L_y=2\,\frac{\partial\mathcal L}{\partial\bar z}.
$$

Bước giảm gradient là $$z\leftarrow z-2\eta\,\dfrac{\partial\mathcal L}{\partial\bar z}$$.
</div>

Điều này đúng ngay từ định nghĩa $$\dfrac{\partial}{\partial\bar z}=\dfrac12\left(\dfrac{\partial}{\partial x}+i\dfrac{\partial}{\partial y}\right)$$.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $$\mathcal L(z)=\lvert z-c\rvert^2=(z-c)(\bar z-\bar c)$$ với $$c=1+2i$$. Coi $$z,\bar z$$ như hai biến độc lập: $$\dfrac{\partial\mathcal L}{\partial\bar z}=z-c$$. Với $$\eta=0{,}25$$, bước lặp là $$z\leftarrow z-\tfrac12(z-c)$$, nên sai số $$z-c$$ giảm một nửa mỗi bước. Từ $$z_0=0$$: $$z_1=0{,}5+i$$, $$z_2=0{,}75+1{,}5i$$, $$z_3=0{,}875+1{,}75i$$.
</div>

Thư viện PyTorch, khi tính gradient theo tham số phức, trả về đúng liên hợp của đạo hàm Wirtinger (tương đương $$\partial\mathcal L/\partial\bar z$$ với $$\mathcal L$$ thực), để người dùng viết bước giảm gradient như với số thực. Một hạn chế khác cũng đến từ giải tích phức: Chương 05 sẽ chứng minh hàm nguyên bị chặn là hằng (định lý Liouville), nên hàm kích hoạt của mạng nơ-ron phức không thể vừa chỉnh hình trên cả $$\mathbb{C}$$ vừa bị chặn. Vì vậy người ta thường dùng hàm kích hoạt không chỉnh hình như $$z\mapsto\operatorname{ReLU}(\lvert z\rvert+b)\,z/\lvert z\rvert$$, và lại cần đạo hàm Wirtinger.

## Bán kính hội tụ khi tính bằng chuỗi Taylor

Nhiều phương pháp số khai triển nghiệm thành chuỗi luỹ thừa: phương pháp chuỗi Taylor cho phương trình vi phân, khai triển nhiễu loạn trong vật lý, xấp xỉ hàm đặc biệt. Bán kính hội tụ cho biết chuỗi dùng được tới đâu.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Tính $$\dfrac1{1+x^2}$$ tại $$x=0{,}9$$ bằng chuỗi Taylor quanh $$0$$, với sai số dưới $$10^{-6}$$. Chuỗi $$\sum(-1)^kx^{2k}$$ có $$R=1$$ (do điểm kỳ dị $$\pm i$$), tỉ số hội tụ $$0{,}81$$ mỗi số hạng, và cần tới $$k=62$$, tức đa thức bậc $$124$$. Khai triển quanh $$c=0{,}5$$: bán kính bây giờ là khoảng cách từ $$0{,}5$$ tới $$\pm i$$, bằng $$\sqrt{1{,}25}\approx1{,}118$$, và $$\lvert0{,}9-0{,}5\rvert/1{,}118\approx0{,}36$$. Chỉ cần các số hạng tới bậc $$12$$.
</div>

Nhìn từ trục thực, hàm $$1/(1+x^2)$$ không có gì đặc biệt tại $$x=1$$; nguyên nhân của sự hội tụ chậm nằm ở mặt phẳng phức. Đây cũng là lý do hiện tượng Runge (nội suy đa thức trên điểm cách đều dao động mạnh gần đầu mút) xảy ra với hàm này: điểm kỳ dị phức gần trục thực.

## Câu hỏi suy ngẫm

1. Trong Ví dụ 1, tìm vận tốc tại điểm $$z=2a$$ trên trục thực, phía trước trụ.
2. Với $$\mathcal L(z)=\lvert z\rvert^4$$, tính $$\partial\mathcal L/\partial\bar z$$ và viết bước giảm gradient.
3. Bán kính hội tụ của chuỗi Taylor của $$\dfrac{1}{1+x^2}$$ quanh $$c=2$$ là bao nhiêu?

<details markdown="1">
<summary>Gợi ý</summary>

1. $$F'(2a)=U\left(1-\tfrac14\right)=\tfrac34U$$: chất lỏng chậm lại khi tới gần điểm dừng $$z=a$$.
2. $$\mathcal L=z^2\bar z^2$$, $$\partial\mathcal L/\partial\bar z=2z^2\bar z=2\lvert z\rvert^2z$$. Bước lặp: $$z\leftarrow z-4\eta\lvert z\rvert^2z$$.
3. Khoảng cách từ $$2$$ tới $$\pm i$$: $$\sqrt5\approx2{,}236$$.

</details>
