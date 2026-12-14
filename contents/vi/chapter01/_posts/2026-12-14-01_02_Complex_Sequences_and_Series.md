---
layout: post
title: "Dãy và chuỗi số phức"
chapter: '01'
order: 2
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Chuỗi số phức, tiêu chuẩn Cauchy, hội tụ tuyệt đối, tiêu chuẩn tỉ số và căn, tiêu chuẩn Dirichlet, đổi thứ tự số hạng và tích Cauchy."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- dùng tiêu chuẩn Cauchy để chứng minh một chuỗi số phức hội tụ;
- áp dụng tiêu chuẩn so sánh, tỉ số, căn (dạng $$\limsup$$) và tiêu chuẩn Dirichlet;
- giải thích vì sao chuỗi hội tụ tuyệt đối có thể đổi thứ tự số hạng và nhân theo kiểu Cauchy;
- xét sự hội tụ của $$\sum z^n/n$$ tại từng điểm của đường tròn đơn vị.

</div>

Chuỗi luỹ thừa $$\sum a_n(z-z_0)^n$$ sẽ là công cụ chính từ Chương 02 trở đi: mọi hàm chỉnh hình đều khai triển được thành chuỗi luỹ thừa. Trước khi làm việc với chuỗi hàm, ta cần nắm chắc chuỗi số.

## Chuỗi số phức

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chuỗi hội tụ).** Cho dãy $$(a_n)_{n\ge0}$$ trong $$\mathbb{C}$$. Tổng riêng thứ $$N$$ là $$S_N=\sum_{n=0}^{N}a_n$$. Chuỗi $$\sum a_n$$ *hội tụ* về $$S$$ nếu $$S_N\to S$$; khi đó viết $$\sum_{n=0}^\infty a_n=S$$. Chuỗi *hội tụ tuyệt đối* nếu $$\sum\lvert a_n\rvert<\infty$$.
</div>

Vì $$S_N\to S$$ khi và chỉ khi phần thực và phần ảo hội tụ, chuỗi $$\sum a_n$$ hội tụ khi và chỉ khi cả $$\sum\operatorname{Re}a_n$$ và $$\sum\operatorname{Im}a_n$$ hội tụ.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tiêu chuẩn Cauchy cho chuỗi).** $$\sum a_n$$ hội tụ khi và chỉ khi với mọi $$\varepsilon>0$$ có $$N$$ sao cho $$\Big\lvert\sum_{n=m+1}^{p}a_n\Big\rvert<\varepsilon$$ với mọi $$p>m\ge N$$. Đặc biệt, nếu chuỗi hội tụ thì $$a_n\to0$$.
</div>

<div class="textbook-proof" markdown="1">
Biểu thức trong giá trị tuyệt đối là $$S_p-S_m$$; điều kiện nói rằng $$(S_N)$$ là dãy Cauchy. Theo tính đầy đủ của $$\mathbb{C}$$ (bài 01-01), điều này tương đương với $$(S_N)$$ hội tụ. Lấy $$p=m+1$$ được $$\lvert a_{m+1}\rvert<\varepsilon$$.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 2 (Hội tụ tuyệt đối kéo theo hội tụ).** Nếu $$\sum\lvert a_n\rvert<\infty$$ thì $$\sum a_n$$ hội tụ và $$\Big\lvert\sum a_n\Big\rvert\le\sum\lvert a_n\rvert$$.
</div>

<div class="textbook-proof" markdown="1">
Bất đẳng thức tam giác cho $$\big\lvert\sum_{m+1}^{p}a_n\big\rvert\le\sum_{m+1}^{p}\lvert a_n\rvert$$; vế phải nhỏ tuỳ ý khi $$m$$ lớn vì $$\sum\lvert a_n\rvert$$ hội tụ. Áp dụng Định lý 1. Bất đẳng thức cuối có được bằng cách cho $$N\to\infty$$ trong $$\lvert S_N\rvert\le\sum_{n\le N}\lvert a_n\rvert$$.
</div>

<div class="textbook-example" markdown="1">
**Chuỗi hình học.** Với $$z\ne1$$, $$\sum_{n=0}^{N}z^n=\dfrac{1-z^{N+1}}{1-z}$$. Nếu $$\lvert z\rvert<1$$ thì $$z^{N+1}\to0$$ và $$\sum_{n\ge0}z^n=\dfrac1{1-z}$$, hội tụ tuyệt đối. Nếu $$\lvert z\rvert\ge1$$ thì $$\lvert z^n\rvert\ge1$$ không tiến về $$0$$, chuỗi phân kỳ.
</div>

## Các tiêu chuẩn hội tụ tuyệt đối

Nhắc lại: với dãy thực $$(t_n)$$, $$\limsup t_n=\lim_{N\to\infty}\sup_{n\ge N}t_n\in[-\infty,\infty]$$.

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Tiêu chuẩn căn và tỉ số).** Cho $$\sum a_n$$ và đặt $$\alpha=\limsup\lvert a_n\rvert^{1/n}$$.

1. Nếu $$\alpha<1$$ thì chuỗi hội tụ tuyệt đối; nếu $$\alpha>1$$ thì chuỗi phân kỳ.
2. Nếu $$a_n\ne0$$ và $$\limsup\dfrac{\lvert a_{n+1}\rvert}{\lvert a_n\rvert}<1$$ thì chuỗi hội tụ tuyệt đối; nếu $$\dfrac{\lvert a_{n+1}\rvert}{\lvert a_n\rvert}\ge1$$ với mọi $$n$$ lớn thì chuỗi phân kỳ.
</div>

<div class="textbook-proof" markdown="1">
(1) Nếu $$\alpha<q<1$$ thì $$\lvert a_n\rvert^{1/n}<q$$ với mọi $$n\ge N$$, tức $$\lvert a_n\rvert<q^n$$; so sánh với chuỗi hình học. Nếu $$\alpha>1$$ thì $$\lvert a_n\rvert>1$$ với vô hạn $$n$$, nên $$a_n\not\to0$$.

(2) Nếu $$\lvert a_{n+1}\rvert\le q\lvert a_n\rvert$$ với $$n\ge N$$ và $$q<1$$ thì $$\lvert a_n\rvert\le\lvert a_N\rvert q^{n-N}$$; so sánh với chuỗi hình học. Nếu $$\lvert a_{n+1}\rvert\ge\lvert a_n\rvert$$ từ một chỉ số $$N$$ thì $$\lvert a_n\rvert\ge\lvert a_N\rvert>0$$, nên $$a_n\not\to0$$.
</div>

Khi $$\alpha=1$$ tiêu chuẩn căn không kết luận được: $$\sum1/n$$ phân kỳ, $$\sum1/n^2$$ hội tụ, cả hai có $$\alpha=1$$. Tiêu chuẩn căn mạnh hơn tiêu chuẩn tỉ số: luôn có $$\limsup\lvert a_n\rvert^{1/n}\le\limsup\lvert a_{n+1}/a_n\rvert$$ (bài tập 5). Dạng $$\limsup$$ của tiêu chuẩn căn sẽ cho công thức Cauchy–Hadamard về bán kính hội tụ ở Chương 02.

## Hội tụ không tuyệt đối: tiêu chuẩn Dirichlet

<div class="textbook-lemma" markdown="1">
**Bổ đề 4 (Tổng Abel).** Với $$B_n=\sum_{k=0}^{n}b_k$$ (và $$B_{-1}=0$$),

$$
\sum_{n=m}^{p}a_nb_n=a_pB_p-a_mB_{m-1}-\sum_{n=m}^{p-1}(a_{n+1}-a_n)B_n .
$$

</div>

<div class="textbook-proof" markdown="1">
Thay $$b_n=B_n-B_{n-1}$$: $$\sum_{n=m}^{p}a_n(B_n-B_{n-1})=\sum_{n=m}^{p}a_nB_n-\sum_{n=m-1}^{p-1}a_{n+1}B_n$$, rồi gom các số hạng cùng $$B_n$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 5 (Tiêu chuẩn Dirichlet).** Cho $$(a_n)$$ là dãy số thực giảm về $$0$$ và $$(b_n)$$ là dãy phức có tổng riêng bị chặn: $$\lvert B_n\rvert\le M$$ với mọi $$n$$. Khi đó $$\sum a_nb_n$$ hội tụ.
</div>

<div class="textbook-proof" markdown="1">
Theo Bổ đề 4 và $$a_n-a_{n+1}\ge0$$:

$$
\Big\lvert\sum_{n=m}^{p}a_nb_n\Big\rvert\le Ma_p+Ma_m+M\sum_{n=m}^{p-1}(a_n-a_{n+1})=Ma_p+Ma_m+M(a_m-a_p)=2Ma_m .
$$

Vế phải nhỏ hơn $$\varepsilon$$ khi $$m$$ lớn, áp dụng Định lý 1.
</div>

<div class="textbook-example" markdown="1">
**Chuỗi $$\sum_{n\ge1}z^n/n$$.** Với $$\lvert z\rvert<1$$ chuỗi hội tụ tuyệt đối (so với $$\sum\lvert z\rvert^n$$); với $$\lvert z\rvert>1$$ số hạng không tiến về $$0$$. Trên đường tròn $$\lvert z\rvert=1$$:

- tại $$z=1$$ là chuỗi điều hoà, phân kỳ;
- tại $$z\ne1$$, $$\lvert z\rvert=1$$: lấy $$a_n=1/n$$, $$b_n=z^n$$. Tổng riêng $$\big\lvert\sum_{k=1}^{n}z^k\big\rvert=\Big\lvert\dfrac{z(1-z^n)}{1-z}\Big\rvert\le\dfrac{2}{\lvert1-z\rvert}$$ bị chặn, nên chuỗi hội tụ theo Định lý 5, nhưng không hội tụ tuyệt đối.

Ở Chương 03 ta sẽ thấy tổng bằng $$-\operatorname{Log}(1-z)$$. Chẳng hạn $$\sum_{n\ge1}i^n/n=-\operatorname{Log}(1-i)=-\tfrac12\ln2+i\tfrac{\pi}{4}\approx-0{,}34657+0{,}78540\,i$$; tách phần thực và phần ảo, đây là hai công thức quen thuộc $$\sum_{k\ge1}\tfrac{(-1)^k}{2k}=-\tfrac12\ln2$$ và $$1-\tfrac13+\tfrac15-\cdots=\tfrac\pi4$$.
</div>

## Đổi thứ tự và nhân chuỗi

<div class="textbook-theorem" markdown="1">
**Định lý 6 (Đổi thứ tự số hạng).** Nếu $$\sum a_n$$ hội tụ tuyệt đối về $$S$$ thì với mọi song ánh $$\sigma:\mathbb{N}\to\mathbb{N}$$, chuỗi $$\sum a_{\sigma(n)}$$ cũng hội tụ tuyệt đối về $$S$$.
</div>

<div class="textbook-proof" markdown="1">
Cho $$\varepsilon>0$$, chọn $$N$$ với $$\sum_{n>N}\lvert a_n\rvert<\varepsilon$$. Chọn $$M$$ đủ lớn để $$\{0,\dots,N\}\subset\{\sigma(0),\dots,\sigma(M)\}$$. Với $$p\ge M$$, hiệu $$\sum_{n\le p}a_{\sigma(n)}-\sum_{n\le N}a_n$$ chỉ gồm các $$a_k$$ với $$k>N$$, mỗi chỉ số nhiều nhất một lần, nên có mô-đun nhỏ hơn $$\varepsilon$$. Vì $$\big\lvert\sum_{n\le N}a_n-S\big\rvert\le\varepsilon$$, ta được $$\big\lvert\sum_{n\le p}a_{\sigma(n)}-S\big\rvert<2\varepsilon$$. Hội tụ tuyệt đối: tổng riêng của $$\sum\lvert a_{\sigma(n)}\rvert$$ bị chặn bởi $$\sum\lvert a_n\rvert$$.
</div>

Giả thiết tuyệt đối là cần: theo định lý Riemann, một chuỗi số thực hội tụ nhưng không tuyệt đối có thể đổi thứ tự để có tổng bất kỳ. Với chuỗi phức, tập các tổng có thể đạt được khi đổi thứ tự là một điểm, một đường thẳng hoặc cả mặt phẳng (định lý Lévy–Steinitz, không chứng minh trong khoá này).

<div class="textbook-theorem" markdown="1">
**Định lý 7 (Tích Cauchy).** Nếu $$\sum a_n=A$$ và $$\sum b_n=B$$ đều hội tụ tuyệt đối thì chuỗi $$\sum c_n$$ với $$c_n=\sum_{k=0}^{n}a_kb_{n-k}$$ hội tụ tuyệt đối về $$AB$$.
</div>

<div class="textbook-proof" markdown="1">
Họ số $$\{a_kb_l\}_{k,l\ge0}$$ có $$\sum_{k,l\le N}\lvert a_kb_l\rvert\le\big(\sum\lvert a_k\rvert\big)\big(\sum\lvert b_l\rvert\big)$$, nên mọi cách sắp xếp họ này thành dãy đều cho một chuỗi hội tụ tuyệt đối, và theo Định lý 6 cùng một tổng. Sắp theo các hình vuông $$\{k,l\le N\}$$ thì tổng riêng là $$A_NB_N\to AB$$. Sắp theo các đường chéo $$k+l=n$$ thì được $$\sum c_n$$. Vậy $$\sum c_n=AB$$, và $$\sum\lvert c_n\rvert\le\sum_{k,l}\lvert a_kb_l\rvert<\infty$$.
</div>

<div class="textbook-example" markdown="1">
**Tích Cauchy của hai chuỗi hình học.** Với $$\lvert z\rvert<1$$: $$c_n=\sum_{k=0}^{n}z^kz^{n-k}=(n+1)z^n$$, nên $$\sum_{n\ge0}(n+1)z^n=\dfrac{1}{(1-z)^2}$$. Kiểm tra tại $$z=\tfrac12$$: $$\sum(n+1)2^{-n}=4=1/(1/2)^2$$.
</div>

## Minh hoạ

Thẻ "Dãy và chuỗi" vẽ đường gấp khúc nối các tổng riêng $$S_0,S_1,S_2,\dots$$ của $$\sum z^n/n$$ hoặc $$\sum z^n$$; kéo $$z$$ lên đường tròn đơn vị để thấy tổng riêng xoắn quanh giới hạn.

{% include interactive-frame.html
  title="Tổng riêng của chuỗi số phức"
  description="Kéo z; đường gấp khúc nối các tổng riêng, chấm vàng là tổng chính xác khi chuỗi hội tụ."
  path="interactives/chapter01/topology_sphere.html?tab=series"
  height="660px"
%}

## Bài tập

1. Tính $$\sum_{n\ge0}\Big(\dfrac{1+i}{2}\Big)^n$$.
2. Xét sự hội tụ của $$\sum_{n\ge1}\dfrac{i^n}{\sqrt n}$$ và $$\sum_{n\ge1}\dfrac{(3+4i)^n}{6^n}$$.
3. Với những $$z$$ nào thì $$\sum_{n\ge1}\dfrac{z^n}{n^2}$$ hội tụ? Hội tụ tuyệt đối?
4. Chứng minh rằng $$\sum_{n\ge0}\dfrac{z^n}{n!}$$ hội tụ tuyệt đối với mọi $$z$$, và dùng Định lý 7 suy ra $$E(z)E(w)=E(z+w)$$ với $$E(z)=\sum z^n/n!$$.
5. Chứng minh $$\limsup\lvert a_n\rvert^{1/n}\le\limsup\lvert a_{n+1}/a_n\rvert$$ khi mọi $$a_n\ne0$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$\big\lvert\tfrac{1+i}2\big\rvert=\tfrac{\sqrt2}2<1$$, tổng là $$\dfrac{1}{1-\frac{1+i}{2}}=\dfrac{2}{1-i}=1+i$$.
2. Chuỗi đầu: $$1/\sqrt n$$ giảm về $$0$$, tổng riêng của $$i^n$$ bị chặn (bằng $$i$$, $$i-1$$, $$-1$$ hoặc $$0$$), nên hội tụ theo Dirichlet; không hội tụ tuyệt đối. Chuỗi sau: $$\lvert(3+4i)/6\rvert=5/6<1$$, chuỗi hình học hội tụ tuyệt đối về $$\dfrac{(3+4i)/6}{1-(3+4i)/6}=\dfrac{3+4i}{3-4i}=\dfrac{-7+24i}{25}$$.
3. $$\lvert z\rvert\le1$$: hội tụ tuyệt đối vì $$\sum1/n^2<\infty$$. $$\lvert z\rvert>1$$: số hạng không tiến về $$0$$ (vì $$\lvert z\rvert^n/n^2\to\infty$$).
4. Tỉ số $$\lvert z\rvert/(n+1)\to0$$. Tích Cauchy: $$c_n=\sum_k\frac{z^kw^{n-k}}{k!(n-k)!}=\frac{(z+w)^n}{n!}$$ theo nhị thức Newton.
5. Nếu $$\beta=\limsup\lvert a_{n+1}/a_n\rvert<q$$ thì $$\lvert a_n\rvert\le Cq^n$$ với $$n\ge N$$ ($$C=\lvert a_N\rvert q^{-N}$$), nên $$\lvert a_n\rvert^{1/n}\le C^{1/n}q\to q$$. Cho $$q\downarrow\beta$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Chuỗi phức hội tụ khi và chỉ khi tổng riêng là dãy Cauchy; hội tụ tuyệt đối kéo theo hội tụ.
- Tiêu chuẩn căn dùng $$\alpha=\limsup\lvert a_n\rvert^{1/n}$$: hội tụ tuyệt đối nếu $$\alpha<1$$, phân kỳ nếu $$\alpha>1$$.
- Tiêu chuẩn Dirichlet xử lý hội tụ không tuyệt đối, ví dụ $$\sum z^n/n$$ trên $$\lvert z\rvert=1$$, $$z\ne1$$.
- Chuỗi hội tụ tuyệt đối được đổi thứ tự và nhân theo tích Cauchy mà không đổi tổng.

</div>

Bài sau chuyển từ dãy số sang hàm phức và khái niệm liên tục.
