---
layout: post
title: "Thư viện Minh hoạ"
chapter: '02'
order: 7
lang: vi
categories:
- chapter02
lesson_type: optional
excerpt: "Bốn Minh hoạ của Chương 02: hình vuông nhỏ và ma trận Jacobi, góc giữa hai đường cong, đường mức của phần thực và phần ảo, bán kính hội tụ của chuỗi luỹ thừa; mỗi Minh hoạ kèm câu hỏi khám phá có đáp án."
---

Chương 02 xoay quanh một ý: gần một điểm, hàm chỉnh hình hành xử như phép nhân với một số phức $$f'(z_0)$$, tức một phép quay kèm co giãn đều. Bốn Minh hoạ dưới đây cho bạn thấy ý này bằng mắt, và thấy điều gì xảy ra khi hàm không chỉnh hình hoặc khi $$f'(z_0)=0$$.

## Những điều cần quan sát

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** Sau khi thử các Minh hoạ dưới đây, bạn nên thấy được:

1. Hàm chỉnh hình với $$f'(z_0)\neq0$$ biến hình vuông nhỏ thành hình vuông nhỏ; hàm không chỉnh hình biến nó thành hình bình hành méo.
2. Định thức Jacobi của hàm chỉnh hình bằng $$\lvert f'\rvert^2$$, luôn không âm; $$\bar z$$ có định thức âm.
3. Góc giữa hai đường được giữ nguyên nơi $$f'\neq0$$ và bị nhân lên nơi $$f'=0$$.
4. Đường mức của $$u$$ và của $$v$$ vuông góc nhau, trừ tại không điểm của $$f'$$.
5. Tổng riêng của chuỗi luỹ thừa xấp xỉ tốt bên trong đĩa hội tụ và tệ dần bên ngoài, dù tăng bao nhiêu số hạng.
</div>

## Minh hoạ 1: hình vuông nhỏ và ma trận Jacobi

{% include interactive-frame.html
  title="Hình vuông nhỏ và ma trận Jacobi"
  description="Kéo z₀; nửa dưới là ảnh của hình vuông qua f và qua phần tuyến tính Df(z₀)."
  path="interactives/chapter02/holomorphic.html?tab=square"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Chọn $$f=z^2$$, đặt $$z_0=1$$ và cạnh hình vuông nhỏ (khoảng $$0{,}1$$). Đọc $$f'(z_0)$$ và $$\det J$$. Kéo $$z_0$$ tới $$i$$: ảnh thay đổi thế nào?
2. Chọn $$x+2iy$$. Hai đại lượng $$u_x-v_y$$, $$u_y+v_x$$ bằng bao nhiêu? Đọc tỉ số $$K$$ và giải thích bằng bài 02-06.
3. Chọn $$\bar z$$. Định thức bằng bao nhiêu? Ảnh còn là hình vuông không, và điều gì khác so với $$z^2$$?
4. Chọn $$\lvert z\rvert^2$$ và đặt $$z_0=1+0{,}5i$$. Ảnh của hình vuông trông thế nào? Vì sao?

<details markdown="1">
<summary>Gợi ý</summary>

1. $$f'(1)=2$$, $$\det J=4=\lvert f'\rvert^2$$: ảnh là hình vuông cạnh gấp đôi, không quay. Tại $$z_0=i$$: $$f'(i)=2i$$, ảnh vẫn là hình vuông cạnh gấp đôi nhưng quay $$90^\circ$$.
2. $$u_x-v_y=1-2=-1$$, $$u_y+v_x=0$$: Cauchy–Riemann không thoả. $$K=2$$: $$f=\tfrac32z-\tfrac12\bar z$$, nên $$K=\dfrac{3/2+1/2}{3/2-1/2}=2$$; hình vuông thành hình chữ nhật cao gấp đôi rộng.
3. $$\det J=-1$$. Ảnh vẫn là hình vuông cùng kích thước nhưng bị lật: đi vòng theo các cạnh của ảnh ngược chiều với đi vòng theo hình vuông gốc. Đó là $$\bar\partial f=1$$, $$\partial f=0$$, và $$K=1$$ (đường tròn vẫn thành đường tròn) nhưng hướng bị đảo.
4. Ảnh là một đoạn thẳng trên trục thực: $$v=0$$ nên mọi giá trị đều thực, $$J=\begin{pmatrix}2&1\\0&0\end{pmatrix}$$ có định thức $$0$$.

</details>

## Minh hoạ 2: góc giữa hai đường

{% include interactive-frame.html
  title="Góc giữa hai đường"
  description="Hai đoạn thẳng qua z₀ và ảnh của chúng; góc ảnh đo bằng dây cung ngắn."
  path="interactives/chapter02/holomorphic.html?tab=angles"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Chọn $$f=z^2$$, $$z_0=0$$, hướng 1 là $$0^\circ$$, hướng 2 là $$60^\circ$$. Góc giữa hai ảnh bằng bao nhiêu? Đổi hướng 2 thành $$100^\circ$$: số đọc được là bao nhiêu và vì sao lại âm?
2. Giữ $$f=z^2$$ nhưng kéo $$z_0$$ tới $$1$$. Góc ảnh bây giờ bằng bao nhiêu?
3. Chọn $$\bar z$$ với hai hướng $$0^\circ$$ và $$60^\circ$$. Góc ảnh bằng bao nhiêu?
4. Chọn $$x+2iy$$ với hai hướng $$0^\circ$$ và $$45^\circ$$. Góc ảnh bằng bao nhiêu?

<details markdown="1">
<summary>Gợi ý</summary>

1. $$120^\circ$$: tại $$0$$, $$f'(0)=0$$ và $$z^2$$ nhân đôi góc (Ví dụ 3 của bài 02-03). Với $$100^\circ$$, góc ảnh là $$200^\circ$$, Minh hoạ ghi theo khoảng $$(-180^\circ;180^\circ]$$ nên hiện $$-160^\circ$$.
2. $$60^\circ$$: $$f'(1)=2\neq0$$ nên $$z^2$$ bảo giác tại $$1$$.
3. $$-60^\circ$$: độ lớn giữ nguyên, hướng đảo.
4. Khoảng $$63{,}4^\circ=\arctan 2$$: hướng $$45^\circ$$ đi tới hướng của $$1+2i$$, còn hướng $$0^\circ$$ giữ nguyên.

</details>

## Minh hoạ 3: đường mức của phần thực và phần ảo

{% include interactive-frame.html
  title="Đường mức của u và v"
  description="Đường u = const (xanh) và v = const (cam); chúng vuông góc nơi f′ ≠ 0."
  path="interactives/chapter02/holomorphic.html?tab=levels"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Chọn $$z^2$$. Hai họ đường mức là những đường gì? Tại gốc, chúng có còn vuông góc không?
2. Chọn $$\operatorname{Log}z$$. Đường xanh và đường cam là gì? Nét đỏ cho biết điều gì?
3. Chọn $$z+1/z$$. Đường tròn đơn vị nằm trên đường mức nào? Ở xa gốc, đường cam trông thế nào? Đọc $$\nabla u\cdot\nabla v$$ tại vài điểm.

<details markdown="1">
<summary>Gợi ý</summary>

1. $$u=x^2-y^2$$: các hyperbol có tiệm cận $$y=\pm x$$; $$v=2xy$$: các hyperbol có tiệm cận là hai trục. Tại gốc, $$f'(0)=0$$: đường $$u=0$$ là hai đường chéo, đường $$v=0$$ là hai trục, chúng cắt nhau dưới góc $$45^\circ$$, không vuông góc.
2. Đường xanh $$\ln\lvert z\rvert=c$$ là các đường tròn tâm $$0$$; đường cam $$\operatorname{Arg}z=c$$ là các tia. Nét đỏ là nửa trục âm, nơi $$\operatorname{Arg}$$ nhảy từ gần $$\pi$$ xuống gần $$-\pi$$: đúng là chỗ Ví dụ 1 của bài 02-04 cho thấy không có liên hợp liên tục trên cả $$\mathbb{C}\setminus\{0\}$$.
3. $$v=y-\dfrac{y}{x^2+y^2}$$ bằng $$0$$ trên đường tròn đơn vị và trên trục thực. Ở xa gốc, $$v\approx y$$ nên đường cam gần như nằm ngang: dòng chảy đều đi qua một hình trụ (bài 02-09). $$\nabla u\cdot\nabla v=0$$ tại mọi điểm.

</details>

## Minh hoạ 4: bán kính hội tụ

{% include interactive-frame.html
  title="Bán kính hội tụ"
  description="Màu là log₁₀ của sai số giữa tổng riêng S_N và tổng đúng; đường tròn trắng là biên đĩa hội tụ."
  path="interactives/chapter02/holomorphic.html?tab=radius"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Chọn $$\sum(-1)^kz^{2k}$$. Đặt điểm gần $$0{,}5$$ với $$N=12$$, rồi gần $$0{,}9$$ với $$N=12$$ và $$N=60$$, rồi gần $$1{,}1$$ với $$N=12$$ và $$N=60$$. Sai số thay đổi thế nào?
2. Cũng chuỗi đó: hàm $$1/(1+x^2)$$ trơn trên cả trục thực, vậy vì sao vùng xấp xỉ tốt dừng ở $$\lvert z\rvert=1$$? Nhìn vào màu gần $$\pm i$$.
3. Chọn $$\sum2^kz^{2k}$$. Bán kính hội tụ hiển thị là bao nhiêu? So sai số gần $$0{,}6$$ và gần $$0{,}75$$ với $$N=40$$.
4. Chọn $$\sum z^n/n!$$. Đặt điểm gần $$2+2i$$ và tăng $$N$$ từ $$5$$ lên $$10$$ rồi $$20$$.

<details markdown="1">
<summary>Gợi ý</summary>

1. Tại $$0{,}5$$, $$N=12$$: khoảng $$5\cdot10^{-5}$$. Tại $$0{,}9$$: khoảng $$0{,}13$$ với $$N=12$$ và $$8\cdot10^{-4}$$ với $$N=60$$, giảm dần. Tại $$1{,}1$$: khoảng $$1{,}7$$ với $$N=12$$ và khoảng $$170$$ với $$N=60$$, *tăng* theo $$N$$: điểm này nằm ngoài đĩa hội tụ.
2. $$1/(1+z^2)$$ không xác định tại $$\pm i$$, cách gốc $$1$$ (Ví dụ 6 của bài 02-05). Bán kính hội tụ là khoảng cách tới điểm kỳ dị gần nhất, kể cả khi điểm đó không nằm trên trục thực.
3. $$R=1/\sqrt2\approx0{,}7071$$. Với $$N=40$$: gần $$0{,}6$$ sai số khoảng $$4\cdot10^{-3}$$; gần $$0{,}75$$ (đã ra ngoài đĩa) sai số khoảng $$95$$.
4. Sai số khoảng $$0{,}94$$, $$3\cdot10^{-3}$$ và $$7\cdot10^{-11}$$. $$R=\infty$$ nên không có đường tròn trắng; tổng riêng hội tụ ở mọi điểm, nhanh dần khi $$N$$ vượt $$\lvert z\rvert$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Hình vuông nhỏ cho thấy ngay hàm có chỉnh hình tại điểm đó hay không: hình vuông hay hình bình hành méo.
- $$\det J=\lvert f'\rvert^2$$ cho hàm chỉnh hình; dấu âm nghĩa là đảo hướng.
- Góc được giữ nơi $$f'\neq0$$, bị nhân lên tại không điểm của $$f'$$.
- Đường mức của $$u$$ và $$v$$ tạo lưới vuông góc; đó là đường đẳng thế và đường dòng của bài toán vật lý.
- Bán kính hội tụ là khoảng cách tới điểm kỳ dị phức gần nhất.

</div>
