---
layout: post
title: "Nguyên lý mô-đun cực đại"
chapter: '05'
order: 6
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Mô-đun của hàm chỉnh hình khác hằng không đạt cực đại địa phương trong miền; trên miền bị chặn, cực đại đạt trên biên; nguyên lý mô-đun cực tiểu cho hàm không có không điểm; ước lượng đa thức bên ngoài đĩa đơn vị."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- chứng minh nguyên lý mô-đun cực đại từ tính chất giá trị trung bình;
- tìm giá trị lớn nhất của $$\lvert f\rvert$$ trên một miền đóng bị chặn bằng cách chỉ xét biên;
- phát biểu nguyên lý mô-đun cực tiểu và chỉ ra vì sao cần giả thiết không có không điểm;
- dùng nguyên lý để ước lượng hàm bên trong từ giá trị trên biên.

</div>

Hàm thực $$1-x^2$$ đạt cực đại tại $$x=0$$, bên trong đoạn $$[-1,1]$$. Thử với biến phức: $$\lvert1-z^2\rvert$$ tại $$z=iy$$ bằng $$1+y^2>1$$. Theo hướng ảo, điểm $$0$$ là chỗ thấp nhất. Đồ thị của $$\lvert f\rvert$$ trên mặt phẳng không có đỉnh nhọn bên trong: mọi đỉnh nằm trên biên. Bài này chứng minh điều đó cho mọi hàm chỉnh hình.

## Nguyên lý mô-đun cực đại

Trước hết một bổ đề về hàm có mô-đun hằng.

<div class="textbook-lemma" markdown="1">
**Bổ đề 1.** Nếu $$f$$ chỉnh hình trên miền $$\Omega$$ và $$\lvert f\rvert$$ hằng trên $$\Omega$$ thì $$f$$ hằng.
</div>

<div class="textbook-proof" markdown="1">
Giả sử $$\lvert f\rvert=c$$. Nếu $$c=0$$ thì $$f\equiv0$$. Nếu $$c>0$$, từ $$f\bar f=c^2$$ ta có $$\bar f=c^2/f$$ chỉnh hình trên $$\Omega$$. Khi đó $$\operatorname{Re} f=\frac12(f+\bar f)$$ và $$\operatorname{Im} f=\frac1{2i}(f-\bar f)$$ là các hàm chỉnh hình chỉ nhận giá trị thực. Theo Cauchy–Riemann (bài 02-02), một hàm chỉnh hình giá trị thực có đạo hàm $$0$$, nên là hằng trên miền. Vậy $$f$$ hằng.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Nguyên lý mô-đun cực đại).** Cho $$f$$ chỉnh hình trên miền $$\Omega$$. Nếu có $$a\in\Omega$$ và $$r>0$$ với $$\lvert f(z)\rvert\le\lvert f(a)\rvert$$ cho mọi $$z\in D(a,r)\subset\Omega$$, thì $$f$$ hằng trên $$\Omega$$. Nói cách khác, $$\lvert f\rvert$$ của một hàm chỉnh hình khác hằng không có cực đại địa phương trong $$\Omega$$.
</div>

*Ý tưởng chứng minh.* $$f(a)$$ là trung bình của $$f$$ trên mỗi đường tròn quanh $$a$$. Một trung bình chỉ bằng giá trị lớn nhất khi mọi số hạng bằng giá trị lớn nhất đó.

<div class="textbook-proof" markdown="1">
Với $$0<\rho<r$$, tính chất giá trị trung bình (Hệ quả 2 của bài 05-01) cho

$$
\lvert f(a)\rvert=\Big\lvert\frac1{2\pi}\int_0^{2\pi}f(a+\rho e^{i\theta})\,d\theta\Big\rvert\le\frac1{2\pi}\int_0^{2\pi}\lvert f(a+\rho e^{i\theta})\rvert\,d\theta\le\lvert f(a)\rvert .
$$

Hai bất đẳng thức là đẳng thức, nên $$\int_0^{2\pi}\big(\lvert f(a)\rvert-\lvert f(a+\rho e^{i\theta})\rvert\big)d\theta=0$$ với hàm dưới dấu tích phân liên tục và không âm. Vậy $$\lvert f\rvert=\lvert f(a)\rvert$$ trên $$C(a,\rho)$$, với mọi $$\rho<r$$, tức trên cả $$D(a,r)$$. Bổ đề 1 cho $$f$$ hằng trên $$D(a,r)$$, và nguyên lý đồng nhất (bài 05-05) cho $$f$$ hằng trên $$\Omega$$.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 3 (Cực đại trên biên).** Cho $$\Omega$$ là miền bị chặn, $$f$$ liên tục trên $$\overline{\Omega}$$ và chỉnh hình trên $$\Omega$$. Khi đó

$$
\max_{\overline{\Omega}}\lvert f\rvert=\max_{\partial\Omega}\lvert f\rvert .
$$

Nếu $$f$$ khác hằng, $$\lvert f(z)\rvert<\max_{\partial\Omega}\lvert f\rvert$$ với mọi $$z\in\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
$$\overline{\Omega}$$ compact, nên $$\lvert f\rvert$$ đạt giá trị lớn nhất tại một điểm $$z_0\in\overline{\Omega}$$. Nếu $$f$$ khác hằng, Định lý 2 loại trừ $$z_0\in\Omega$$, nên $$z_0\in\partial\Omega$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm $$\max\lvert\sin z\rvert$$ trên hình vuông $$Q=[0,2\pi]\times[0,2\pi]$$. Với $$z=x+iy$$:

$$
\lvert\sin z\rvert^2=\sin^2x\cosh^2y+\cos^2x\sinh^2y=\sin^2x+\sinh^2y .
$$

Theo Hệ quả 3 chỉ cần xét biên. Biểu thức tăng theo $$y\ge0$$, nên cực đại nằm trên cạnh $$y=2\pi$$, tại $$x=\frac\pi2$$ hoặc $$\frac{3\pi}2$$, và bằng $$\sqrt{1+\sinh^2 2\pi}=\cosh2\pi\approx267{,}747$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Trên $$\overline{\mathbb{D}}$$, $$\lvert z^2-1\rvert$$ đạt cực đại trên $$C(0,1)$$: $$\lvert e^{2i\theta}-1\rvert=2\lvert\sin\theta\rvert$$, lớn nhất bằng $$2$$ tại $$z=\pm i$$. Còn $$\lvert e^z\rvert=e^{\operatorname{Re} z}$$ lớn nhất bằng $$e$$ tại $$z=1$$.
</div>

**Phản ví dụ: cần miền bị chặn.** Trên nửa mặt phẳng phải $$\{\operatorname{Re} z>0\}$$, hàm $$e^z$$ có $$\lvert e^{iy}\rvert=1$$ trên biên, nhưng $$\lvert e^{2}\rvert=e^2>1$$ bên trong. Phiên bản cho miền không bị chặn cần thêm điều kiện về tốc độ tăng (nguyên lý Phragmén–Lindelöf).

### Video ngắn: Nguyên Lý Mô-đun Cực Đại 3D (20 giây)

Video 3D phong cách studio sáng dựng mặt cong mô-đun $$\lvert f(z) \rvert$$ của hàm chỉnh hình $$f(z) = z^2 + 0{,}55z + 0{,}35$$ trên đĩa đơn vị $$\lvert z \rvert \le 1$$: bên trong đĩa không tồn tại "đỉnh núi" cục bộ nào, và cực đại toàn cục $$\lvert f(1) \rvert = 1{,}90$$ luôn đạt được ngay trên biên $$\lvert z \rvert = 1$$.

{% include reel.html src="max-modulus-studio3d.mp4" caption="Nguyên lý Mô-đun Cực đại 3D (20 giây): |f(z)| không có đỉnh bên trong đĩa, cực đại 1,90 luôn nằm trên biên |z| = 1." %}

## Nguyên lý mô-đun cực tiểu

<div class="textbook-theorem" markdown="1">
**Hệ quả 4 (Mô-đun cực tiểu).** Cho $$f$$ chỉnh hình, khác hằng, không có không điểm trên miền $$\Omega$$. Khi đó $$\lvert f\rvert$$ không có cực tiểu địa phương trong $$\Omega$$. Nếu thêm $$\Omega$$ bị chặn và $$f$$ liên tục, khác $$0$$ trên $$\overline{\Omega}$$, thì $$\min_{\overline{\Omega}}\lvert f\rvert=\min_{\partial\Omega}\lvert f\rvert$$.
</div>

<div class="textbook-proof" markdown="1">
Áp dụng Định lý 2 và Hệ quả 3 cho $$1/f$$, chỉnh hình trên $$\Omega$$.
</div>

Giả thiết không có không điểm là cần: $$f(z)=z$$ trên $$\overline{\mathbb{D}}$$ có $$\lvert f\rvert=1$$ trên biên nhưng $$\lvert f(0)\rvert=0$$. Nguyên lý mô-đun cực tiểu cho thêm một chứng minh định lý cơ bản của đại số: nếu đa thức $$p$$ không có nghiệm, $$\lvert p\rvert$$ đạt giá trị nhỏ nhất trên một đĩa lớn tại một điểm trong (vì $$\lvert p\rvert$$ lớn trên đường tròn biên), trái với Hệ quả 4.

## Ước lượng trên biên

<div class="textbook-example" markdown="1">
**Ví dụ 3 (đa thức ngoài đĩa đơn vị).** Cho $$p$$ là đa thức bậc $$n$$ với $$\lvert p\rvert\le M$$ trên $$C(0,1)$$. Khi đó $$\lvert p(z)\rvert\le M\lvert z\rvert^n$$ với $$\lvert z\rvert\ge1$$.

Đặt $$q(w)=w^np(1/w)$$, là đa thức (các luỹ thừa âm triệt tiêu). Trên $$C(0,1)$$: $$\lvert q(w)\rvert=\lvert p(1/w)\rvert\le M$$ vì $$1/w=\bar w$$ cũng nằm trên đường tròn. Theo Hệ quả 3, $$\lvert q\rvert\le M$$ trên $$\overline{\mathbb{D}}$$. Với $$\lvert z\rvert\ge1$$, đặt $$w=1/z\in\overline{\mathbb{D}}$$: $$\lvert p(z)\rvert=\lvert z\rvert^n\lvert q(1/z)\rvert\le M\lvert z\rvert^n$$.

Ví dụ $$p(z)=z^2+1$$: $$M=2$$, và $$\lvert p(2)\rvert=5\le2\cdot4=8$$.
</div>

Hàm điều hoà cũng thoả nguyên lý cực đại: nếu $$u=\operatorname{Re} f$$ đạt cực đại tại một điểm trong, thì $$\lvert e^f\rvert=e^u$$ cũng vậy, nên $$e^f$$ hằng, kéo theo $$f$$ hằng. Chương 11 dùng kết quả này để giải bài toán Dirichlet.

## Minh hoạ

Thẻ "Mô-đun cực đại" vẽ đồ thị 3D của $$\lvert f\rvert$$ trên đĩa hoặc hình vuông. Kéo để xoay. Điểm vàng là nơi $$\lvert f\rvert$$ lớn nhất trên lưới, luôn nằm trên biên. Với $$1/(z-b)$$, kéo $$b$$ vào trong miền để thấy giả thiết chỉnh hình bị vi phạm và "đỉnh" xuất hiện bên trong.

{% include interactive-frame.html
  title="Mô-đun cực đại"
  description="Đồ thị 3D của |f| trên miền đóng; cực đại luôn nằm trên biên khi f chỉnh hình."
  path="interactives/chapter05/cauchy.html?tab=maxmod"
  height="660px"
%}

## Bài tập

1. Tìm $$\max\lvert z^2+2z\rvert$$ trên $$\overline{\mathbb{D}}$$ và điểm đạt cực đại.
2. Tìm $$\max\lvert e^{z^2}\rvert$$ trên $$\overline{\mathbb{D}}$$.
3. Tìm $$\min\lvert e^z\rvert$$ trên $$\overline{\mathbb{D}}$$. Vì sao không mâu thuẫn với Hệ quả 4?
4. Cho $$f$$ nguyên và $$\lvert f(z)\rvert=1$$ khi $$\lvert z\rvert=1$$, $$f$$ không có không điểm trong $$\mathbb{D}$$. Chứng minh $$f$$ hằng trên $$\mathbb{D}$$.
5. Cho $$f$$ chỉnh hình trên $$\mathbb{D}$$, liên tục trên $$\overline{\mathbb{D}}$$, $$\lvert f\rvert\le1$$ trên $$\overline{\mathbb{D}}$$, $$f(0)=0$$. Chứng minh $$\lvert f(z)\rvert\le\lvert z\rvert$$. (Gợi ý: xét $$f(z)/z$$ trên $$\overline{D}(0,r)$$.)
6. Cho $$u$$ điều hoà trên miền bị chặn $$\Omega$$, liên tục trên $$\overline{\Omega}$$, $$u=0$$ trên $$\partial\Omega$$. Chứng minh $$u\equiv0$$, giả sử $$u=\operatorname{Re} f$$ với $$f$$ chỉnh hình trên $$\Omega$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$\lvert z\rvert\lvert z+2\rvert\le1\cdot3=3$$ trên $$\overline{\mathbb{D}}$$, dấu bằng tại $$z=1$$. Cực đại $$3$$.
2. $$\lvert e^{z^2}\rvert=e^{x^2-y^2}$$; trên $$C(0,1)$$ đây là $$e^{\cos2\theta}$$, lớn nhất bằng $$e$$ tại $$z=\pm1$$.
3. $$e^{\operatorname{Re} z}$$ nhỏ nhất bằng $$e^{-1}$$ tại $$z=-1$$, trên biên. Đúng như Hệ quả 4, vì $$e^z$$ không có không điểm.
4. Hệ quả 3 cho $$\lvert f\rvert\le1$$ trên $$\overline{\mathbb{D}}$$; Hệ quả 4 cho $$\lvert f\rvert\ge1$$. Vậy $$\lvert f\rvert=1$$ trên $$\mathbb{D}$$, và Bổ đề 1 cho $$f$$ hằng.
5. $$g(z)=f(z)/z$$ (với $$g(0)=f'(0)$$) chỉnh hình trên $$\mathbb{D}$$ theo Định lý 1 của bài 05-05. Trên $$C(0,r)$$: $$\lvert g\rvert\le1/r$$, nên $$\lvert g\rvert\le1/r$$ trên $$\overline{D}(0,r)$$. Cho $$r\to1$$: $$\lvert g\rvert\le1$$. Đây là bổ đề Schwarz, học kỹ ở bài 08-05.
6. $$e^f$$ và $$e^{-f}$$ có mô-đun $$e^{\pm u}$$, bằng $$1$$ trên biên, nên $$e^{u}\le1$$ và $$e^{-u}\le1$$ bên trong. Vậy $$u\equiv0$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$\lvert f\rvert$$ của hàm chỉnh hình khác hằng không có cực đại địa phương trong miền.
- Trên miền bị chặn: $$\max_{\overline{\Omega}}\lvert f\rvert=\max_{\partial\Omega}\lvert f\rvert$$.
- Không có không điểm thì cực tiểu cũng nằm trên biên; $$f(z)=z$$ cho thấy giả thiết này cần.
- Miền không bị chặn thì nguyên lý có thể sai ($$e^z$$ trên nửa mặt phẳng phải).

</div>
