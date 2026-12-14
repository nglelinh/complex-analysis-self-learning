---
layout: post
title: "Thư viện Minh hoạ"
chapter: '01'
order: 7
lang: vi
categories:
- chapter01
lesson_type: optional
excerpt: "Bảy Minh hoạ của Chương 01: tập mở và miền, tổng riêng của chuỗi, tô màu miền, ảnh của lưới, hội tụ đều, mặt cầu Riemann, đường cong; mỗi Minh hoạ kèm câu hỏi khám phá có đáp án."
---

Chương 01 toàn là định nghĩa: tập mở, compact, hội tụ đều, điểm vô cực. Những định nghĩa này dễ đọc lướt mà không thấy chúng loại trừ điều gì. Thư viện này gom bảy Minh hoạ của chương; mỗi Minh hoạ có vài câu hỏi để bạn thấy bằng mắt một giả thiết là cần, trước khi đọc lại chứng minh.

## Những điều cần quan sát

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** Sau khi thử các Minh hoạ dưới đây, bạn nên thấy được:

1. Trong tập mở, mọi điểm có một đĩa nằm gọn trong tập; trên biên của một đĩa đóng thì không.
2. Tổng riêng của $$\sum z^n/n$$ tại một điểm $$z\ne1$$ trên đường tròn đơn vị xoắn dần về giới hạn, chậm hơn nhiều so với khi $$\lvert z\rvert<1$$.
3. Trong ảnh tô màu miền, không điểm cấp $$m$$ là nơi bánh xe màu quay $$m$$ vòng; cực là nơi các vòng đồng mức dồn lại.
4. Hàm chỉnh hình biến lưới vuông thành các đường cong cắt nhau vuông góc; hàm có $$\bar z$$ thì không.
5. Chuỗi $$\sum z^n$$ hội tụ đều trên $$\lvert z\rvert\le r$$ với mọi $$r<1$$, nhưng số số hạng cần dùng tăng không giới hạn khi $$r\to1$$.
6. Phép chiếu nổi biến đường tròn thành đường tròn; đường tròn qua cực bắc ứng với đường thẳng.
7. Độ dài là của đường đi chứ không phải của vết; một xoắn ốc quấn vô số vòng vẫn có thể có độ dài hữu hạn.
</div>

## Minh hoạ 1: tập mở, biên và miền

{% include interactive-frame.html
  title="Tập mở, biên và miền"
  description="Chọn một tập, kéo điểm z; đĩa vàng là đĩa lớn nhất tâm z nằm trong tập."
  path="interactives/chapter01/topology_sphere.html?tab=sets"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Chọn đĩa đóng $$\lvert z\rvert\le1{,}5$$ và kéo $$z$$ tới đúng đường tròn biên. Bán kính đĩa vàng là bao nhiêu? Điều đó nói gì về tính mở?
2. Chọn đĩa thủng. Điểm $$0$$ có thuộc tập không? Kéo $$z$$ lại gần $$0$$: đĩa vàng thay đổi thế nào?
3. Với "Hai đĩa rời nhau", tập có mở không, có là miền không? Vì sao?

<details markdown="1">
<summary>Gợi ý</summary>

1. Bán kính bằng $$0$$: điểm biên thuộc tập nhưng không là điểm trong, nên đĩa đóng không mở.
2. Không. Bán kính đĩa vàng bằng $$\min(\lvert z\rvert,1{,}5-\lvert z\rvert)$$, tiến về $$0$$ khi $$z\to0$$; tập vẫn mở vì mỗi điểm của tập có bán kính dương.
3. Mở nhưng không liên thông (hai tập mở $$D(-1{,}4;1)$$ và $$D(1{,}4;1)$$ tách nó), nên không là miền.

</details>

## Minh hoạ 2: tổng riêng của chuỗi số phức

{% include interactive-frame.html
  title="Tổng riêng của chuỗi số phức"
  description="Kéo z; đường gấp khúc nối các tổng riêng, chấm vàng là tổng chính xác khi chuỗi hội tụ."
  path="interactives/chapter01/topology_sphere.html?tab=series"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với $$\sum z^n$$, kéo $$z$$ ra ngoài đĩa đơn vị. Đường gấp khúc trông thế nào?
2. Với $$\sum z^n/n$$, đặt $$z=i$$ (kéo tới điểm $$(0;1)$$). Tổng riêng $$S_{200}$$ gần giá trị nào?
3. Với $$\sum z^n/n^2$$, chuỗi có hội tụ tại $$z=1$$ không? Tổng gần bao nhiêu?

<details markdown="1">
<summary>Gợi ý</summary>

1. Các tổng riêng chạy ra xa theo hình xoắn ốc mở rộng: số hạng không tiến về $$0$$.
2. $$-\operatorname{Log}(1-i)=-\tfrac12\ln2+i\tfrac\pi4\approx-0{,}347+0{,}785\,i$$ (bài 01-02).
3. Có, hội tụ tuyệt đối; tổng $$\pi^2/6\approx1{,}645$$.

</details>

## Minh hoạ 3: tô màu miền

{% include interactive-frame.html
  title="Tô màu miền của hàm phức"
  description="Chọn hàm; sắc độ là argument của f(z), các vòng đồng mức là mô-đun."
  path="interactives/chapter01/topology_sphere.html?tab=color"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với $$f(z)=z^2$$, đi một vòng quanh gốc, bạn gặp màu đỏ mấy lần? Với $$z^3-1$$ thì có mấy điểm mà mọi màu gặp nhau, nằm ở đâu?
2. So sánh $$z$$ với $$1/z$$: thứ tự màu khi đi ngược chiều kim đồng hồ quanh gốc có giống nhau không?
3. Với $$e^z$$, các vòng đồng mức là những đường gì? Vì sao?

<details markdown="1">
<summary>Gợi ý</summary>

1. Hai lần, vì $$\arg z^2=2\arg z$$. Hàm $$z^3-1$$ có ba không điểm $$1,e^{\pm2\pi i/3}$$, ba đỉnh của tam giác đều.
2. Ngược nhau: $$\arg(1/z)=-\arg z$$. Không điểm và cực phân biệt được bằng chiều quay của màu.
3. Đường thẳng đứng, vì $$\lvert e^z\rvert=e^{\operatorname{Re}z}$$ chỉ phụ thuộc phần thực.

</details>

## Minh hoạ 4: ảnh của lưới

{% include interactive-frame.html
  title="Ảnh của lưới qua hàm phức"
  description="Lưới vuông mờ và ảnh sáng của nó qua f; đổi hàm và cỡ lưới."
  path="interactives/chapter01/topology_sphere.html?tab=grid"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với $$z^2$$, ảnh của các đường thẳng đứng và nằm ngang là những đường gì? Chúng cắt nhau dưới góc nào?
2. Chọn $$f(z)=\bar z+0{,}3z^2$$. Các ô của lưới ảnh còn gần vuông không?
3. Với $$1/z$$, ảnh của một đường thẳng không qua gốc là gì?

<details markdown="1">
<summary>Gợi ý</summary>

1. Hai họ parabol (bài 01-03, Ví dụ 4), cắt nhau vuông góc.
2. Không: các ô bị xô lệch thành hình bình hành. Hàm này không chỉnh hình; Chương 02 giải thích vì sao điều kiện Cauchy–Riemann tương đương với việc ô vuông nhỏ chỉ bị quay và co giãn.
3. Một đường tròn đi qua gốc (bài 00-04).

</details>

## Minh hoạ 5: hội tụ đều

{% include interactive-frame.html
  title="Hội tụ đều của chuỗi hình học"
  description="Kéo bán kính r và số số hạng N; đồ thị là sai số lớn nhất trên đĩa |z| ≤ r."
  path="interactives/chapter01/topology_sphere.html?tab=uniform"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với $$r=0{,}5$$, cần bao nhiêu số hạng để sai số nhỏ hơn $$10^{-3}$$? Với $$r=0{,}9$$ và $$r=0{,}99$$?
2. Giữ $$N=20$$ và kéo $$r$$ tiến về $$1$$. Vùng sáng (sai số lớn) nằm ở đâu trên đĩa?
3. Kết luận gì về hội tụ đều trên toàn đĩa $$\mathbb{D}$$?

<details markdown="1">
<summary>Gợi ý</summary>

1. Sai số lớn nhất là $$r^{N+1}/(1-r)$$. Với $$r=0{,}5$$: $$N\ge10$$. Với $$r=0{,}9$$: $$N\ge87$$. Với $$r=0{,}99$$: $$N\ge1145$$.
2. Gần điểm $$z=1$$, nơi $$1/(1-z)$$ không bị chặn.
3. Không hội tụ đều trên $$\mathbb{D}$$, nhưng hội tụ đều trên từng compact (bài 01-04).

</details>

## Minh hoạ 6: mặt cầu Riemann

{% include interactive-frame.html
  title="Mặt cầu Riemann và phép chiếu nổi"
  description="Kéo để xoay mặt cầu; đổi tâm, bán kính của đường tròn trên mặt phẳng và điểm z."
  path="interactives/chapter01/topology_sphere.html?tab=sphere"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Đặt $$z=1+i$$. Điểm trên mặt cầu có toạ độ nào? So với bài tập 1 của bài 01-05.
2. Cho $$z$$ ra rất xa gốc (ví dụ $$2{,}5+2{,}5i$$). Điểm $$P$$ ở đâu trên mặt cầu, và $$\chi(z,\infty)$$ bằng bao nhiêu?
3. Chỉnh tâm và bán kính sao cho $$\lvert c\rvert=r$$. Ảnh trên mặt cầu có đi qua cực nam (ảnh của $$0$$) không?

<details markdown="1">
<summary>Gợi ý</summary>

1. $$\big(\tfrac23;\tfrac23;\tfrac13\big)$$.
2. Gần cực bắc $$N$$. $$\lvert z\rvert^2=12{,}5$$, $$\chi(z,\infty)=2/\sqrt{13{,}5}\approx0{,}544$$.
3. Có: đường tròn đi qua $$0$$ nên ảnh đi qua cực nam. Ảnh của nó qua $$1/z$$ (phép quay đổi chỗ hai cực) đi qua $$N$$, tức là một đường thẳng.

</details>

## Minh hoạ 7: đường cong và độ dài

{% include interactive-frame.html
  title="Đường cong, tiếp tuyến và độ dài"
  description="Chọn đường cong, kéo thanh t; mũi tên là γ′(t), bảng bên là độ dài đã đi."
  path="interactives/chapter01/topology_sphere.html?tab=curves"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Tổng độ dài của elip $$2\cos t+i\sin t$$ là bao nhiêu? So với bài 01-06.
2. Xoắn ốc trong Minh hoạ là $$2{,}5\,e^{(-0{,}1+i)t}$$ với $$t\in[0,8\pi]$$. Tính tổng độ dài bằng công thức và so với số trên màn hình.
3. Với cycloid, mũi tên tiếp tuyến làm gì tại $$t=0$$ và $$t=2\pi$$? Cycloid có trơn trên $$[0,2\pi]$$ không?

<details markdown="1">
<summary>Gợi ý</summary>

1. Khoảng $$9{,}6884$$.
2. $$L=2{,}5\sqrt{1{,}01}\cdot10\,(1-e^{-0{,}8\pi})\approx23{,}09$$.
3. $$\gamma'(t)=(1-\cos t)+i\sin t$$ bằng $$0$$ tại hai đầu: cycloid có điểm lùi (cusp), không trơn theo định nghĩa (cần $$\gamma'\ne0$$), dù độ dài vẫn hữu hạn và bằng $$8$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Tập mở, miền, compact được kiểm tra bằng đĩa quanh từng điểm; Minh hoạ 1 cho thấy chỗ khác nhau giữa đĩa mở và đĩa đóng.
- Hội tụ của chuỗi số và hội tụ đều của chuỗi hàm thấy được qua tổng riêng và sai số lớn nhất.
- Tô màu miền, ảnh của lưới và mặt cầu Riemann là ba cách nhìn hàm phức sẽ dùng lại ở mọi chương sau.

</div>
