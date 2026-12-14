---
layout: post
title: "Ứng dụng hiện đại"
chapter: '01'
order: 9
lang: vi
categories:
- chapter01
lesson_type: optional
excerpt: "Tô màu miền trong trực quan hoá khoa học, phép chiếu nổi trong bản đồ vùng cực và ống kính mắt cá, và sai số đều khi máy tính cắt chuỗi luỹ thừa."
---

Các khái niệm của Chương 01 trông thuần lý thuyết, nhưng ba trong số đó xuất hiện hằng ngày trong phần mềm và thiết bị: tô màu miền trong các thư viện vẽ hàm phức, phép chiếu nổi trên bản đồ vùng cực và trong ống kính mắt cá, và hội tụ đều trong cách máy tính tính hàm $$e^z$$ với sai số được bảo đảm. Mỗi mục dưới đây có một ví dụ số bạn có thể tự kiểm tra.

## Ba ứng dụng

<div class="textbook-statement" markdown="1">
**Ghi nhớ.**

1. **Tô màu miền** đọc được không điểm, cực và cấp của chúng từ một bức ảnh; các thư viện như mpmath (hàm cplot) và nhiều phần mềm trực quan hoá dùng đúng quy tắc ở bài 01-03.
2. **Phép chiếu nổi** biến đường tròn thành đường tròn và bảo toàn góc, nên được dùng cho bản đồ vùng cực (hệ toạ độ UPS) và cho một loại ống kính mắt cá.
3. **Hội tụ đều** cho phép cắt chuỗi luỹ thừa với một sai số chung cho cả miền, điều mà thư viện số cần khi bảo đảm độ chính xác.
</div>

## Tô màu miền trong trực quan hoá

Để đọc một hàm phức, nhà khoa học thường nhìn ảnh tô màu miền trước khi tính. Quy tắc đọc ảnh dựa trên một nhận xét: gần không điểm cấp $$m$$ tại $$z_0$$, $$f(z)\approx c(z-z_0)^m$$ nên $$\arg f$$ tăng $$2\pi m$$ khi $$z$$ đi một vòng quanh $$z_0$$ (điều này sẽ được chứng minh chính xác bằng nguyên lý argument ở Chương 08). Gần cực cấp $$m$$, $$\arg f$$ giảm $$2\pi m$$.

<div class="textbook-example" markdown="1">
**Đếm màu quanh một vòng.** Với $$f(z)=\dfrac{z^3-1}{z}$$, đi một vòng trên đường tròn $$\lvert z\rvert=2$$. Bên trong có ba không điểm đơn (căn bậc ba của đơn vị) và một cực đơn tại $$0$$, nên bánh xe màu quay $$3-1=2$$ vòng. Tính số: lấy 2000 điểm $$z_k=2e^{2\pi ik/2000}$$, cộng các bước nhảy của $$\arg f(z_k)$$ đã đưa về $$(-\pi,\pi]$$, rồi chia cho $$2\pi$$: kết quả là $$2{,}000$$.
</div>

<details markdown="1">
<summary>Kiểm tra bằng Python</summary>

    import numpy as np
    z = 2*np.exp(2j*np.pi*np.arange(2001)/2000)
    a = np.angle((z**3 - 1)/z)
    print(np.sum(np.angle(np.exp(1j*np.diff(a))))/(2*np.pi))   # 2.0

</details>

## Phép chiếu nổi: bản đồ vùng cực và ống kính mắt cá

Hệ toạ độ quân sự và hàng không UPS (Universal Polar Stereographic) dùng phép chiếu nổi cho vùng quanh hai cực, nơi phép chiếu UTM không dùng được. Lý do: phép chiếu nổi bảo toàn góc, nên hướng la bàn và hình dạng của các vùng nhỏ không bị méo; độ co giãn chỉ phụ thuộc khoảng cách tới tâm.

Với phép chiếu của bài 01-05, một đoạn nhỏ độ dài $$\lvert dz\rvert$$ trên mặt phẳng ứng với đoạn độ dài $$\dfrac{2\lvert dz\rvert}{1+\lvert z\rvert^2}$$ trên mặt cầu đơn vị (cho $$w\to z$$ trong công thức khoảng cách dây cung). Hệ số này giống nhau theo mọi hướng, đó chính là tính bảo toàn góc.

<div class="textbook-example" markdown="1">
**Hệ số tỉ lệ.** Chiếu từ cực bắc lên mặt phẳng xích đạo: tại cực nam ($$z=0$$) một đoạn dài $$1$$ trên mặt phẳng ứng với độ dài $$2$$ trên mặt cầu, tức bản đồ thu nhỏ một nửa; trên xích đạo ($$\lvert z\rvert=1$$) tỉ lệ là $$1$$. Bản đồ UPS dùng mặt phẳng cắt qua cầu và nhân thêm hệ số $$0{,}994$$ để sai số tỉ lệ nhỏ trên cả vùng sử dụng.
</div>

Một số ống kính mắt cá dùng *ánh xạ nổi*: tia sáng tới lệch góc $$\theta$$ so với trục quang học rơi xuống cảm biến ở khoảng cách $$r=2f\tan(\theta/2)$$ tính từ tâm, với $$f$$ là tiêu cự. Đây đúng là phép chiếu nổi từ cực đối diện, nên các đường tròn trong cảnh được giữ thành đường tròn và vật ở rìa ảnh ít bị dẹt hơn so với ánh xạ đều khoảng cách $$r=f\theta$$.

<div class="textbook-example" markdown="1">
**So sánh hai ánh xạ.** Với $$f=8$$ mm và tia ở rìa thị trường $$180^\circ$$ ($$\theta=90^\circ$$): ánh xạ nổi cho $$r=16\tan45^\circ=16$$ mm, ánh xạ đều khoảng cách cho $$r=8\cdot\pi/2\approx12{,}57$$ mm. Ánh xạ nổi dành nhiều diện tích cảm biến hơn cho vùng rìa, nên vật ở rìa ảnh trông bớt bị bóp.
</div>

## Hội tụ đều và việc tính $$e^z$$ trên máy

Một thư viện số muốn tính $$e^z$$ cho mọi $$z$$ trong đĩa $$\lvert z\rvert\le R$$ với sai số nhỏ hơn $$\varepsilon$$ *cho mọi* $$z$$. Đây chính là yêu cầu hội tụ đều. Với $$\lvert z\rvert\le R$$ và $$N+2>R$$, phần dư của chuỗi Taylor bị chặn bởi

$$
\Big\lvert e^z-\sum_{n=0}^{N}\frac{z^n}{n!}\Big\rvert\le\sum_{n>N}\frac{R^n}{n!}\le\frac{R^{N+1}}{(N+1)!}\cdot\frac{1}{1-\frac{R}{N+2}},
$$

vì tỉ số giữa hai số hạng liên tiếp $$R^{n+1}/(n+1)!$$ và $$R^n/n!$$ không quá $$R/(N+2)$$ khi $$n\ge N+1$$. Chặn này không phụ thuộc $$z$$ (đó là tiêu chuẩn M của bài 01-04).

<div class="textbook-example" markdown="1">
**Bao nhiêu số hạng?** Với $$R=2$$, $$\varepsilon=10^{-10}$$: $$N=16$$ cho chặn $$\approx4{,}1\cdot10^{-10}$$, chưa đủ; $$N=17$$ cho $$\approx4{,}6\cdot10^{-11}$$. Vậy $$18$$ số hạng $$z^0,\dots,z^{17}$$ đủ cho mọi $$z$$ trong đĩa. Trong thực tế các thư viện còn dùng $$e^z=(e^{z/2^k})^{2^k}$$ để đưa $$z$$ về đĩa nhỏ trước, khi đó cần ít số hạng hơn nhiều.
</div>

Với chuỗi $$\sum z^n$$ trên $$\mathbb{D}$$ không có chặn chung như vậy (Minh hoạ 5 của bài 01-07): gần $$z=1$$ cần số số hạng tuỳ ý lớn. Đó là lý do thư viện không tính $$1/(1-z)$$ bằng chuỗi hình học khi $$\lvert z\rvert$$ gần $$1$$.

## Câu hỏi suy ngẫm

1. Dùng hệ số $$2/(1+\lvert z\rvert^2)$$, tính tỉ lệ bản đồ tại điểm $$\lvert z\rvert=0{,}5$$, và cho biết điểm đó ở vĩ độ nào trên mặt cầu (coi cực nam là $$z=0$$).
2. Với $$R=1$$ và $$\varepsilon=10^{-10}$$, cần bao nhiêu số hạng của chuỗi $$e^z$$ theo chặn ở trên?
3. Trong ảnh tô màu miền của $$\dfrac{(z-1)^2}{z+1}$$, bánh xe màu quay mấy vòng và theo chiều nào khi đi quanh $$z=1$$, quanh $$z=-1$$, và quanh đường tròn $$\lvert z\rvert=3$$?

<details markdown="1">
<summary>Gợi ý</summary>

1. Hệ số $$2/1{,}25=1{,}6$$. Toạ độ thứ ba của $$\pi^{-1}(z)$$ là $$x_3=\dfrac{0{,}25-1}{1{,}25}=-0{,}6$$, tức vĩ độ $$\arcsin(-0{,}6)\approx-36{,}87^\circ$$ (bán cầu nam).
2. $$N=13$$: chặn $$\dfrac{1}{14!}\cdot\dfrac{1}{1-1/15}\approx1{,}2\cdot10^{-11}$$; với $$N=12$$ chặn là $$\approx1{,}7\cdot10^{-10}$$. Vậy $$14$$ số hạng.
3. Quanh $$1$$: hai vòng ngược chiều kim đồng hồ (không điểm cấp $$2$$). Quanh $$-1$$: một vòng theo chiều kim đồng hồ (cực đơn). Quanh $$\lvert z\rvert=3$$: $$2-1=1$$ vòng ngược chiều kim đồng hồ.

</details>
