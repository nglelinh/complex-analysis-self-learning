---
layout: post
title: "Thư viện Minh hoạ"
chapter: '05'
order: 7
lang: vi
categories:
- chapter05
lesson_type: optional
excerpt: "Năm Minh hoạ của Chương 05: công thức tích phân Cauchy như một tổng cộng dồn quanh đường tròn; tổng riêng Taylor và đĩa hội tụ; ước lượng Cauchy theo bán kính; tô màu miền quanh không điểm; đồ thị 3D của |f| với cực đại trên biên. Mỗi Minh hoạ kèm câu hỏi khám phá có gợi ý."
---

Chương 05 có một ý chính: giá trị của hàm chỉnh hình trên một đường tròn quyết định mọi thứ bên trong, từ giá trị, các đạo hàm, chuỗi Taylor cho tới chỗ $$\lvert f\rvert$$ lớn nhất. Năm Minh hoạ dưới đây cho bạn kiểm điều đó bằng số.

## Những điều cần quan sát

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** Sau khi thử các Minh hoạ dưới đây, bạn nên thấy được:

1. Tích phân $$\frac1{2\pi i}\oint\frac{f(w)}{w-z_0}dw$$ bằng $$f(z_0)$$ khi $$z_0$$ ở trong đường tròn, bằng $$0$$ khi $$z_0$$ ở ngoài, và sai khi $$f$$ có điểm kỳ dị trong đĩa.
2. Tổng riêng Taylor hội tụ trong đĩa có bán kính bằng khoảng cách tới điểm kỳ dị gần nhất, và không hội tụ ra ngoài đĩa đó.
3. Ước lượng Cauchy $$n!\,M(R)/R^n$$ luôn lớn hơn $$\lvert f^{(n)}(a)\rvert$$ và có một bán kính tốt nhất; với hàm nguyên khác hằng, cận không tiến về $$0$$ khi $$R\to\infty$$ (trừ khi $$n$$ vượt bậc của đa thức).
4. Quanh không điểm cấp $$m$$, màu của $$\arg f$$ quay đúng $$m$$ vòng.
5. Trên miền đóng, $$\lvert f\rvert$$ lớn nhất ở biên; một điểm kỳ dị bên trong phá vỡ điều đó.
</div>

## Minh hoạ 1: công thức Cauchy

{% include interactive-frame.html
  title="Công thức Cauchy"
  description="Điểm sáng chạy quanh C(0, r); khung nhỏ vẽ tổng cộng dồn của tích phân Cauchy."
  path="interactives/chapter05/cauchy.html?tab=formula"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với $$f=e^z$$, $$r=1{,}2$$, $$z_0=0{,}4+0{,}3i$$, đọc giá trị tích phân và so với $$e^{z_0}$$ tính tay.
2. Kéo $$z_0$$ ra ngoài đường tròn. Giá trị tích phân là bao nhiêu? Vì sao?
3. Chọn $$f=\frac1{z-1{,}5}$$. So sánh tích phân với $$f(z_0)$$ khi $$r=1{,}2$$ và khi $$r=2$$.

<details markdown="1">
<summary>Gợi ý</summary>

1. $$1{,}4252+0{,}4409i$$. Tính tay: $$e^{0{,}4}(\cos0{,}3+i\sin0{,}3)=1{,}49182\,(0{,}95534+0{,}29552i)$$.
2. $$0$$: khi $$z_0$$ ở ngoài, $$w\mapsto f(w)/(w-z_0)$$ chỉnh hình trên một đĩa chứa đường tròn, và định lý Cauchy cho tích phân bằng $$0$$.
3. Với $$r=1{,}2$$: tích phân bằng $$f(z_0)=-0{,}8462-0{,}2308i$$. Với $$r=2$$ điểm kỳ dị $$1{,}5$$ nằm trong đĩa; tách $$\frac{1}{(w-1{,}5)(w-z_0)}$$ thành phân thức đơn giản, hai số hạng triệt tiêu nhau và tích phân bằng $$0$$, khác $$f(z_0)$$.

</details>

## Minh hoạ 2: chuỗi Taylor

{% include interactive-frame.html
  title="Chuỗi Taylor"
  description="Màu theo log₁₀|f − S_N|; đường tròn trắng là đường tròn hội tụ."
  path="interactives/chapter05/cauchy.html?tab=taylor"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với $$\frac1{1+z^2}$$, $$a=0$$, $$N=8$$: đọc sai số tại $$a+R/2$$ và kiểm bằng công thức phần dư của chuỗi hình học.
2. Kéo $$a$$ tới $$1$$. Bán kính hội tụ mới là bao nhiêu?
3. Chọn $$\frac1{1-z-z^2}$$ và đọc các hệ số $$c_0,\dots,c_5$$.
4. Chọn $$\tan z$$. Vì sao $$\lvert c_N\rvert^{-1/N}$$ hiện "—" khi $$N$$ chẵn?

<details markdown="1">
<summary>Gợi ý</summary>

1. $$7{,}81\cdot10^{-4}$$. Với $$x=\tfrac12$$: phần dư sau số hạng $$x^8$$ là $$\frac{x^{10}}{1+x^2}=\frac{1/1024}{5/4}\approx7{,}81\cdot10^{-4}$$.
2. $$\lvert1-i\rvert=\sqrt2\approx1{,}4142$$.
3. $$1,1,2,3,5,8$$; bán kính $$0{,}6180$$.
4. $$\tan$$ là hàm lẻ, mọi hệ số chẵn bằng $$0$$.

</details>

## Minh hoạ 3: ước lượng Cauchy

{% include interactive-frame.html
  title="Ước lượng Cauchy"
  description="Đồ thị của n!·M(R)/Rⁿ theo R so với |f⁽ⁿ⁾(a)|."
  path="interactives/chapter05/cauchy.html?tab=estimate"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với $$e^z$$, $$a=0$$, $$n=3$$: bán kính nào cho cận nhỏ nhất, và cận đó bằng bao nhiêu?
2. Với $$z^3-2z+2$$ và $$n=3$$, cận thay đổi thế nào khi $$R$$ lớn dần? Với $$n=4$$?
3. Với $$\sin z$$, vì sao cận không tiến về $$0$$ khi $$R\to\infty$$?

<details markdown="1">
<summary>Gợi ý</summary>

1. $$R=3$$, cận $$3!\,e^3/3^3\approx4{,}4635$$, trong khi $$\lvert f'''(0)\rvert=1$$ (Ví dụ 5 của bài 05-02).
2. Với $$n=3$$: $$M(R)/R^3\to1$$ nên cận giảm về $$6=\lvert f'''(a)\rvert$$. Với $$n=4$$: cận giảm như $$24/R\to0$$, đúng với $$f^{(4)}=0$$. Đây là lập luận của Định lý 2 của bài 05-03.
3. $$M(R)$$ tăng như $$e^R/2$$, nhanh hơn mọi luỹ thừa $$R^n$$: $$\sin$$ không bị chặn, nên Liouville không áp dụng.

</details>

## Minh hoạ 4: không điểm và cấp

{% include interactive-frame.html
  title="Không điểm và cấp"
  description="Tô màu miền theo arg f; số vòng màu quanh một không điểm bằng cấp của nó."
  path="interactives/chapter05/cauchy.html?tab=zeros"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với $$\sin z-z$$, $$1-\cos z$$, $$z^2(z-1)$$: bấm vào $$0$$ và đọc số vòng màu. So với Ví dụ 1 của bài 05-05.
2. Với $$z^3-2z+2$$, bấm vào gần từng không điểm. Mỗi không điểm có cấp bao nhiêu?
3. Với $$\sin(1/z)$$, kéo thanh thu phóng. Điều gì xảy ra gần $$0$$? Vì sao không mâu thuẫn với nguyên lý đồng nhất?

<details markdown="1">
<summary>Gợi ý</summary>

1. $$3$$, $$2$$, $$2$$ (tại $$1$$ của $$z^2(z-1)$$ là $$1$$).
2. Ba không điểm đơn, mỗi không điểm $$1$$ vòng; tổng $$3$$ đúng bằng bậc.
3. Các không điểm $$\pm\frac1{k\pi}$$ dồn về $$0$$. Điểm tụ $$0$$ không thuộc miền chỉnh hình $$\mathbb{C}\setminus\{0\}$$.

</details>

## Minh hoạ 5: mô-đun cực đại

{% include interactive-frame.html
  title="Mô-đun cực đại"
  description="Đồ thị 3D của |f|; kéo để xoay; chấm vàng là điểm có |f| lớn nhất."
  path="interactives/chapter05/cauchy.html?tab=maxmod"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với $$e^z$$, $$z^2-1$$, $$z^2+2z$$ trên đĩa: đọc giá trị lớn nhất và vị trí.
2. Với $$\sin z$$ trên hình vuông $$[0,2\pi]^2$$: giá trị lớn nhất trên lưới là bao nhiêu? So với $$\cosh2\pi$$.
3. Với $$\frac1{z-b}$$, đặt $$b=1{,}5$$ rồi $$b=0{,}3$$. Chấm vàng ở đâu?

<details markdown="1">
<summary>Gợi ý</summary>

1. $$e\approx2{,}7183$$ tại $$1$$; $$2$$ tại $$\pm i$$; $$3$$ tại $$1$$. Cả ba trên biên, như Ví dụ 2 và Bài tập 1 của bài 05-06.
2. $$267{,}7467$$, trên cạnh $$y=2\pi$$; $$\cosh2\pi\approx267{,}7468$$ (Ví dụ 1 của bài 05-06). Lưới không đi qua đúng $$x=\frac{3\pi}{2}$$ nên lệch rất ít.
3. $$b=1{,}5$$: cực đại $$2$$ tại $$z=1$$, trên biên. $$b=0{,}3$$: $$f$$ có cực trong đĩa, đồ thị mọc một đỉnh bên trong, giả thiết chỉnh hình bị vi phạm.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Công thức Cauchy là một trung bình quanh đường tròn; nó cho $$f(z_0)$$, hoặc $$0$$ khi $$z_0$$ ở ngoài.
- Chuỗi Taylor hội tụ đúng trên đĩa lớn nhất không chứa điểm kỳ dị.
- Ước lượng Cauchy chặn đạo hàm từ giá trị trên đường tròn, và dẫn tới Liouville.
- Cấp không điểm đọc được bằng số vòng màu; $$\lvert f\rvert$$ lớn nhất trên biên.

</div>
