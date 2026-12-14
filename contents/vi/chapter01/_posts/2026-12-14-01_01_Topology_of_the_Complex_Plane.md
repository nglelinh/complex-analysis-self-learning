---
layout: post
title: "Tô-pô của mặt phẳng phức"
chapter: '01'
order: 1
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Tập mở, tập đóng, bao đóng, biên; tập compact và định lý Heine–Borel; tập liên thông, liên thông đường và miền."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- nhận biết tập mở, tập đóng, phần trong, bao đóng, biên của một tập con của $$\mathbb{C}$$;
- phát biểu và chứng minh định lý Heine–Borel trong $$\mathbb{C}$$, dùng định lý Bolzano–Weierstrass;
- chứng minh rằng một tập mở là liên thông khi và chỉ khi nối được hai điểm bất kỳ bằng một đường gấp khúc;
- kiểm tra một tập cho trước có phải là *miền* (tập mở, liên thông) hay không.

</div>

Các định lý chính của giải tích phức (định lý Cauchy, nguyên lý đồng nhất, nguyên lý mô-đun cực đại) đều phát biểu cho hàm xác định trên một *miền*. Giả thiết này không phải để trang trí: nguyên lý đồng nhất sai trên tập không liên thông, và định lý Cauchy sai trên miền có lỗ. Bài này đặt ra ngôn ngữ tô-pô để các giả thiết ấy có nghĩa chính xác.

## Khoảng cách và đĩa

Trên $$\mathbb{C}$$ ta dùng khoảng cách $$d(z,w)=\lvert z-w\rvert$$. Đây chính là khoảng cách Euclid của $$\mathbb{R}^2$$, nên mọi khái niệm dưới đây trùng với khái niệm quen thuộc trong mặt phẳng. Bất đẳng thức tam giác $$\lvert z-w\rvert\le\lvert z-u\rvert+\lvert u-w\rvert$$ đã chứng minh ở Chương 00.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đĩa, đường tròn).** Với $$a\in\mathbb{C}$$ và $$r>0$$:

- đĩa mở $$D(a,r)=\{z:\lvert z-a\rvert<r\}$$;
- đĩa đóng $$\overline{D}(a,r)=\{z:\lvert z-a\rvert\le r\}$$;
- đường tròn $$C(a,r)=\{z:\lvert z-a\rvert=r\}$$;
- đĩa thủng $$D'(a,r)=D(a,r)\setminus\{a\}$$.

Đĩa đơn vị là $$\mathbb{D}=D(0,1)$$.
</div>

## Tập mở và tập đóng

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Tập mở, tập đóng).** Cho $$S\subset\mathbb{C}$$.

- Điểm $$a$$ là *điểm trong* của $$S$$ nếu có $$r>0$$ với $$D(a,r)\subset S$$. Tập các điểm trong gọi là *phần trong* $$S^\circ$$.
- $$S$$ là *tập mở* nếu mọi điểm của $$S$$ đều là điểm trong, tức $$S=S^\circ$$.
- $$S$$ là *tập đóng* nếu phần bù $$\mathbb{C}\setminus S$$ là tập mở.
- Điểm $$a$$ là *điểm tụ* của $$S$$ nếu mọi đĩa thủng $$D'(a,r)$$ đều chứa ít nhất một điểm của $$S$$. Điểm của $$S$$ không phải điểm tụ gọi là *điểm cô lập*.
- *Bao đóng* $$\overline{S}$$ là hợp của $$S$$ với tập các điểm tụ của nó; *biên* là $$\partial S=\overline{S}\setminus S^\circ$$.
</div>

Ví dụ: $$D(a,r)$$ là tập mở. Thật vậy, nếu $$z\in D(a,r)$$, đặt $$\delta=r-\lvert z-a\rvert>0$$; với $$w\in D(z,\delta)$$ ta có $$\lvert w-a\rvert\le\lvert w-z\rvert+\lvert z-a\rvert<\delta+\lvert z-a\rvert=r$$. Tương tự, $$\overline{D}(a,r)$$ đóng và $$\partial D(a,r)=C(a,r)$$. Nửa mặt phẳng trên $$\mathbb{H}=\{\operatorname{Im}z>0\}$$ mở; trục thực $$\mathbb{R}$$ đóng và có phần trong rỗng. Tập $$\{1/n:n\ge1\}$$ không đóng: $$0$$ là điểm tụ duy nhất và không thuộc tập.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tính chất của họ tập mở).**

1. $$\varnothing$$ và $$\mathbb{C}$$ vừa mở vừa đóng.
2. Hợp của một họ tuỳ ý các tập mở là tập mở.
3. Giao của hữu hạn tập mở là tập mở.
4. Một tập là đóng khi và chỉ khi nó chứa mọi điểm tụ của nó, tức $$S=\overline{S}$$.
</div>

<div class="textbook-proof" markdown="1">
(1) và (2) suy trực tiếp từ định nghĩa. (3): nếu $$z\in U_1\cap\dots\cap U_n$$ và $$D(z,r_k)\subset U_k$$ thì $$D(z,\min_k r_k)$$ nằm trong giao.

(4) Giả sử $$S$$ đóng và $$a\notin S$$. Vì $$\mathbb{C}\setminus S$$ mở nên có $$r>0$$ với $$D(a,r)\cap S=\varnothing$$, do đó $$a$$ không phải điểm tụ. Vậy mọi điểm tụ thuộc $$S$$. Ngược lại, giả sử $$S$$ chứa mọi điểm tụ của nó và $$a\notin S$$. Khi đó $$a$$ không phải điểm tụ, nên có $$r>0$$ với $$D'(a,r)\cap S=\varnothing$$; vì $$a\notin S$$, cả $$D(a,r)$$ không giao $$S$$. Vậy $$\mathbb{C}\setminus S$$ mở.
</div>

Giao của vô hạn tập mở có thể không mở: $$\bigcap_{n\ge1}D(0,1/n)=\{0\}$$.

## Dãy hội tụ và tính đầy đủ

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Dãy hội tụ, dãy Cauchy).** Dãy $$(z_n)$$ *hội tụ* về $$z$$ nếu với mọi $$\varepsilon>0$$ có $$N$$ sao cho $$\lvert z_n-z\rvert<\varepsilon$$ với mọi $$n\ge N$$. Dãy là *dãy Cauchy* nếu với mọi $$\varepsilon>0$$ có $$N$$ sao cho $$\lvert z_n-z_m\rvert<\varepsilon$$ với mọi $$m,n\ge N$$.
</div>

Từ $$\max(\lvert x\rvert,\lvert y\rvert)\le\lvert x+iy\rvert\le\lvert x\rvert+\lvert y\rvert$$ suy ra: $$z_n\to z$$ khi và chỉ khi $$\operatorname{Re}z_n\to\operatorname{Re}z$$ và $$\operatorname{Im}z_n\to\operatorname{Im}z$$; $$(z_n)$$ là dãy Cauchy khi và chỉ khi phần thực và phần ảo là dãy Cauchy. Vì $$\mathbb{R}$$ đầy đủ, ta có:

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tính đầy đủ của $$\mathbb{C}$$).** Mọi dãy Cauchy trong $$\mathbb{C}$$ đều hội tụ. Hơn nữa, $$a\in\overline{S}$$ khi và chỉ khi có dãy $$(z_n)\subset S$$ hội tụ về $$a$$.
</div>

<div class="textbook-proof" markdown="1">
Phần đầu đã giải thích ở trên. Phần sau: nếu $$a\in S$$ lấy dãy hằng; nếu $$a$$ là điểm tụ, chọn $$z_n\in D'(a,1/n)\cap S$$, khi đó $$\lvert z_n-a\rvert<1/n$$. Ngược lại, nếu $$z_n\in S$$, $$z_n\to a$$ và $$a\notin S$$ thì mọi đĩa thủng $$D'(a,r)$$ chứa các $$z_n$$ với $$n$$ lớn, nên $$a$$ là điểm tụ.
</div>

## Tập compact và định lý Heine–Borel

<div class="textbook-definition" markdown="1">
**Định nghĩa 4 (Compact).** Tập $$K\subset\mathbb{C}$$ là *compact* nếu mọi phủ mở của $$K$$ (họ tập mở có hợp chứa $$K$$) đều có một phủ con hữu hạn. Tập $$K$$ là *compact theo dãy* nếu mọi dãy trong $$K$$ có một dãy con hội tụ về một điểm của $$K$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Bolzano–Weierstrass).** Mọi dãy bị chặn trong $$\mathbb{C}$$ có một dãy con hội tụ.
</div>

<div class="textbook-proof" markdown="1">
Nếu $$\lvert z_n\rvert\le M$$ thì $$(\operatorname{Re}z_n)$$ bị chặn trong $$\mathbb{R}$$, nên theo định lý Bolzano–Weierstrass trên $$\mathbb{R}$$ có dãy con $$(z_{n_k})$$ với phần thực hội tụ. Phần ảo của dãy con này vẫn bị chặn, nên lại có dãy con của nó với phần ảo hội tụ; phần thực của dãy con thứ hai vẫn hội tụ. Theo nhận xét sau Định nghĩa 3, dãy con thứ hai hội tụ.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 4 (Heine–Borel).** Với $$K\subset\mathbb{C}$$, ba điều sau tương đương:

1. $$K$$ đóng và bị chặn;
2. $$K$$ compact theo dãy;
3. $$K$$ compact.
</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng chứng minh.** (1)⇒(2) là Bolzano–Weierstrass cộng tính đóng. Để đi từ dãy sang phủ mở ta cần một "số Lebesgue": mỗi đĩa đủ nhỏ quanh một điểm của $$K$$ nằm gọn trong một tập của phủ. (3)⇒(1) dùng hai phủ cụ thể.

(1)⇒(2). Dãy trong $$K$$ bị chặn nên có dãy con hội tụ về $$a$$; theo Định lý 2, $$a\in\overline{K}=K$$.

(2)⇒(3). Cho $$\{U_\alpha\}$$ là phủ mở của $$K$$. *Bước 1: có $$\rho>0$$ sao cho với mọi $$z\in K$$, đĩa $$D(z,\rho)$$ nằm trong một $$U_\alpha$$.* Nếu không, với mỗi $$n$$ có $$z_n\in K$$ sao cho $$D(z_n,1/n)$$ không nằm trong $$U_\alpha$$ nào. Lấy dãy con $$z_{n_k}\to a\in K$$; $$a\in U_\beta$$ nào đó và $$D(a,r)\subset U_\beta$$. Với $$k$$ lớn, $$\lvert z_{n_k}-a\rvert<r/2$$ và $$1/n_k<r/2$$, nên $$D(z_{n_k},1/n_k)\subset D(a,r)\subset U_\beta$$, mâu thuẫn. *Bước 2.* Chọn $$w_1\in K$$; nếu $$D(w_1,\rho)\not\supset K$$ chọn $$w_2\in K\setminus D(w_1,\rho)$$, và cứ thế, $$w_{m+1}\in K\setminus\bigcup_{j\le m}D(w_j,\rho)$$. Các điểm chọn được cách nhau ít nhất $$\rho$$, nên không dãy con nào là dãy Cauchy; theo (2), quá trình phải dừng sau hữu hạn bước $$m$$. Khi đó $$K\subset\bigcup_{j\le m}D(w_j,\rho)$$, và mỗi $$D(w_j,\rho)$$ nằm trong một $$U_{\alpha_j}$$: ta được phủ con hữu hạn.

(3)⇒(1). Các đĩa $$D(0,n)$$, $$n\ge1$$, phủ $$K$$; một phủ con hữu hạn cho $$K\subset D(0,N)$$, tức $$K$$ bị chặn. Nếu $$a\notin K$$, các tập mở $$U_n=\{z:\lvert z-a\rvert>1/n\}$$ phủ $$K$$; phủ con hữu hạn cho $$K\subset U_N$$, tức $$D(a,1/N)\cap K=\varnothing$$. Vậy phần bù của $$K$$ mở, $$K$$ đóng.
</div>

Đĩa đóng, đường tròn, đoạn thẳng, tập hữu hạn đều compact. Đĩa mở $$\mathbb{D}$$ không compact: dãy $$1-1/n$$ không có dãy con hội tụ trong $$\mathbb{D}$$; $$\mathbb{R}$$ không compact vì không bị chặn.

<div class="textbook-theorem" markdown="1">
**Hệ quả 5 (Cantor, dãy compact lồng nhau).** Nếu $$K_1\supset K_2\supset\cdots$$ là các tập compact khác rỗng thì $$\bigcap_n K_n\ne\varnothing$$. Nếu thêm $$\operatorname{diam}K_n\to0$$ thì giao gồm đúng một điểm.
</div>

<div class="textbook-proof" markdown="1">
Chọn $$z_n\in K_n\subset K_1$$. Theo Định lý 4 có dãy con hội tụ về $$a\in K_1$$. Với mỗi $$m$$, các số hạng có chỉ số $$\ge m$$ nằm trong $$K_m$$ đóng, nên $$a\in K_m$$. Vậy $$a$$ thuộc giao. Nếu $$a,b$$ cùng thuộc giao thì $$\lvert a-b\rvert\le\operatorname{diam}K_n\to0$$.
</div>

Hệ quả này sẽ là một bước chính trong chứng minh định lý Cauchy–Goursat ở Chương 04 (chia tam giác thành bốn tam giác nhỏ liên tiếp).

## Liên thông và miền

<div class="textbook-definition" markdown="1">
**Định nghĩa 5 (Liên thông, liên thông đường, miền).**

- Tập $$S$$ là *không liên thông* nếu có hai tập mở $$U,V$$ sao cho $$S\subset U\cup V$$, $$S\cap U\ne\varnothing$$, $$S\cap V\ne\varnothing$$ và $$S\cap U\cap V=\varnothing$$. Ngược lại, $$S$$ là *liên thông*.
- $$S$$ là *liên thông đường* nếu với mọi $$z,w\in S$$ có ánh xạ liên tục $$\gamma:[0,1]\to S$$ với $$\gamma(0)=z$$, $$\gamma(1)=w$$.
- Một *miền* (domain) là tập mở, liên thông, khác rỗng.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 6 (Tập mở liên thông thì nối được bằng đường gấp khúc).** Cho $$\Omega\subset\mathbb{C}$$ mở, khác rỗng. Các điều sau tương đương:

1. $$\Omega$$ liên thông;
2. $$\Omega$$ liên thông đường;
3. hai điểm bất kỳ của $$\Omega$$ nối được bằng một đường gấp khúc nằm trong $$\Omega$$ có các cạnh song song với trục toạ độ.
</div>

<div class="textbook-proof" markdown="1">
(3)⇒(2) rõ ràng. (2)⇒(1): giả sử $$\Omega\subset U\cup V$$ như trong định nghĩa, lấy $$z\in\Omega\cap U$$, $$w\in\Omega\cap V$$ và đường $$\gamma$$ nối chúng. Đặt $$A=\{t\in[0,1]:\gamma(t)\in U\}$$, $$B=\{t:\gamma(t)\in V\}$$. Do $$\gamma$$ liên tục, $$A,B$$ mở trong $$[0,1]$$, rời nhau, khác rỗng, có hợp là $$[0,1]$$. Điều này trái với tính liên thông của đoạn $$[0,1]$$ (nếu $$0\in A$$, đặt $$s=\sup\{t:[0,t]\subset A\}$$; $$s$$ không thể thuộc $$A$$ vì $$A$$ mở, cũng không thể thuộc $$B$$ vì $$B$$ mở).

(1)⇒(3). Cố định $$z_0\in\Omega$$ và gọi $$U$$ là tập các điểm của $$\Omega$$ nối được với $$z_0$$ bằng đường gấp khúc như ở (3), $$V=\Omega\setminus U$$. Nếu $$z\in\Omega$$ và $$D(z,r)\subset\Omega$$, mọi điểm $$w$$ của đĩa nối được với $$z$$ bằng hai đoạn (ngang rồi dọc) nằm trong đĩa. Do đó: nếu $$z\in U$$ thì cả đĩa nằm trong $$U$$; nếu $$z\in V$$ thì cả đĩa nằm trong $$V$$. Vậy $$U,V$$ đều mở, rời nhau, có hợp $$\Omega$$, và $$z_0\in U$$. Vì $$\Omega$$ liên thông, $$V=\varnothing$$.
</div>

Với tập không mở, liên thông không kéo theo liên thông đường: đường cong sin của nhà tô-pô $$\{x+i\sin(1/x):0<x\le1\}\cup\{iy:-1\le y\le1\}$$ liên thông nhưng không liên thông đường. Chúng ta sẽ hầu như chỉ làm việc với tập mở nên không gặp hiện tượng này.

<div class="textbook-theorem" markdown="1">
**Hệ quả 7 (Hàm có đạo hàm riêng bằng không trên miền là hằng).** Nếu $$u:\Omega\to\mathbb{R}$$ có $$u_x=u_y=0$$ khắp nơi trên miền $$\Omega$$ thì $$u$$ là hằng.
</div>

<div class="textbook-proof" markdown="1">
Trên một đoạn nằm ngang trong $$\Omega$$, $$u$$ là hàm một biến có đạo hàm $$u_x=0$$, nên hằng theo định lý giá trị trung bình; tương tự trên đoạn thẳng đứng. Theo Định lý 6, hai điểm bất kỳ nối được bằng đường gấp khúc gồm các đoạn như vậy, nên $$u$$ nhận cùng một giá trị.
</div>

Hệ quả này sẽ dùng ở Chương 02: hàm chỉnh hình có đạo hàm bằng $$0$$ trên miền là hằng. Trên tập không liên thông kết luận sai: hàm bằng $$0$$ trên $$D(0,1)$$ và bằng $$1$$ trên $$D(3,1)$$ có đạo hàm riêng bằng không nhưng không hằng.

<div class="textbook-definition" markdown="1">
**Định nghĩa 6 (Thành phần liên thông).** Thành phần liên thông của tập mở $$\Omega$$ chứa điểm $$z$$ là hợp của mọi tập con liên thông của $$\Omega$$ chứa $$z$$. Mỗi thành phần của tập mở là một miền, và một tập mở trong $$\mathbb{C}$$ có nhiều nhất đếm được thành phần (mỗi thành phần chứa một điểm có toạ độ hữu tỉ).
</div>

## Ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tập $$S=\{z:\lvert z-1\rvert<\lvert z+1\rvert\}$$. Với $$z=x+iy$$: $$(x-1)^2+y^2<(x+1)^2+y^2\iff x>0$$. Vậy $$S$$ là nửa mặt phẳng phải $$\{\operatorname{Re}z>0\}$$: mở (là ảnh ngược của khoảng mở qua hàm liên tục $$\operatorname{Re}$$), lồi nên liên thông. $$S$$ là một miền; $$\partial S$$ là trục ảo.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Vành khăn $$A=\{1<\lvert z\rvert<2\}$$ là miền: mở, và hai điểm $$r_1e^{i\theta_1}$$, $$r_2e^{i\theta_2}$$ nối được bằng cung tròn bán kính $$r_1$$ rồi đoạn trên tia $$\arg z=\theta_2$$. Biên của $$A$$ là $$C(0,1)\cup C(0,2)$$. Tập $$\{\lvert z\rvert\ne1\}$$ mở nhưng không liên thông: $$U=\mathbb{D}$$, $$V=\{\lvert z\rvert>1\}$$ tách nó.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Tập $$\mathbb{C}\setminus(-\infty,0]$$ (mặt phẳng cắt dọc nửa trục thực âm) là miền; tập này sẽ là miền xác định của nhánh chính $$\operatorname{Log}z$$ ở Chương 03. Mọi điểm $$z$$ của nó nối được với $$1$$ bằng đoạn thẳng $$[1,z]$$ (tập hình sao đối với $$1$$).
</div>

## Minh hoạ

Thẻ "Tập mở và miền" kiểm tra một điểm có là điểm trong hay không: kéo điểm $$z$$ và xem đĩa lớn nhất quanh $$z$$ còn nằm trong tập.

{% include interactive-frame.html
  title="Tập mở, biên và miền"
  description="Chọn một tập, kéo điểm z; đĩa vàng là đĩa lớn nhất tâm z nằm trong tập."
  path="interactives/chapter01/topology_sphere.html?tab=sets"
  height="660px"
%}

## Bài tập

1. Tìm phần trong, bao đóng, biên của $$S=\{z:0<\lvert z\rvert\le1\}\cup\{2\}$$. Điểm nào của $$S$$ là điểm cô lập?
2. Chứng minh rằng $$\{z:\operatorname{Re}z\cdot\operatorname{Im}z>1\}$$ mở nhưng không liên thông.
3. Chứng minh rằng hợp của hai tập compact là compact và giao của một họ tập compact là compact.
4. Cho $$K$$ compact, $$F$$ đóng, $$K\cap F=\varnothing$$. Chứng minh $$\inf\{\lvert z-w\rvert:z\in K,w\in F\}>0$$. Cho phản ví dụ khi cả hai chỉ đóng.
5. Chứng minh rằng nếu $$S$$ liên thông và $$S\subset T\subset\overline{S}$$ thì $$T$$ liên thông.
6. Một tập $$\Omega$$ mở, khác rỗng, vừa mở vừa đóng trong $$\mathbb{C}$$ thì bằng $$\mathbb{C}$$. Vì sao?

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$S^\circ=D'(0,1)$$; $$\overline{S}=\overline{D}(0,1)\cup\{2\}$$; $$\partial S=\{0\}\cup C(0,1)\cup\{2\}$$. Điểm cô lập duy nhất là $$2$$.
2. Tập là ảnh ngược của $$(1,\infty)$$ qua hàm liên tục $$xy$$ nên mở. Nó nằm trong $$\{xy>0\}$$, hợp của góc phần tư thứ nhất và thứ ba; $$U=\{x>0,y>0\}$$ và $$V=\{x<0,y<0\}$$ tách nó, và cả hai phần đều khác rỗng (chứa $$2+2i$$ và $$-2-2i$$).
3. Dùng Định lý 4: hợp hai tập đóng bị chặn là đóng bị chặn; giao các tập đóng là đóng, và bị chặn vì nằm trong một tập compact.
4. Hàm $$d(z)=\inf_{w\in F}\lvert z-w\rvert$$ liên tục (thậm chí $$\lvert d(z)-d(z')\rvert\le\lvert z-z'\rvert$$) và dương trên $$K$$ vì $$F$$ đóng; một hàm liên tục trên tập compact đạt giá trị nhỏ nhất (sẽ chứng minh ở bài 01-03), giá trị này dương. Phản ví dụ: $$F_1=\mathbb{R}$$ và $$F_2=\{x+i/x:x>0\}$$ đóng, rời nhau, khoảng cách bằng $$0$$.
5. Nếu $$U,V$$ tách $$T$$ thì chúng tách $$S$$, trừ khi $$S$$ nằm hẳn trong một tập, chẳng hạn $$U$$. Khi đó $$S\cap V=\varnothing$$, $$V$$ mở nên $$\overline{S}\cap V=\varnothing$$, kéo theo $$T\cap V=\varnothing$$, mâu thuẫn.
6. $$\mathbb{C}$$ liên thông (lồi, nên liên thông đường). Nếu $$\Omega\ne\mathbb{C}$$ thì $$\Omega$$ và $$\mathbb{C}\setminus\Omega$$ là hai tập mở khác rỗng rời nhau phủ $$\mathbb{C}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Tập mở: mọi điểm có một đĩa nằm trong tập. Tập đóng: chứa mọi điểm tụ, tương đương với chứa giới hạn của mọi dãy hội tụ trong tập.
- Heine–Borel: trong $$\mathbb{C}$$, compact ⇔ compact theo dãy ⇔ đóng và bị chặn. Dãy compact lồng nhau có giao khác rỗng.
- Với tập mở: liên thông ⇔ liên thông đường ⇔ nối được bằng đường gấp khúc. Miền là tập mở liên thông.

</div>

Bài sau dùng tính đầy đủ của $$\mathbb{C}$$ để nghiên cứu dãy và chuỗi số phức.
