---
layout: post
title: "Đường cong và đường đi"
chapter: '01'
order: 6
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Đường cong liên tục, trơn và trơn từng khúc, tham số hoá lại, đường ngược và nối đường, độ dài đường cong, đường cong Jordan và định lý Jordan."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phân biệt đường cong liên tục, trơn, trơn từng khúc (đường đi), khép kín, đơn;
- tham số hoá đoạn thẳng, đường tròn định hướng dương, cung, và nối các đường;
- tính độ dài đường cong và chứng minh độ dài không phụ thuộc cách tham số hoá;
- phát biểu định lý đường cong Jordan và biết khi nào một đường cong "định hướng dương".

</div>

Tích phân đường $$\int_\gamma f(z)\,dz$$ ở Chương 04 được lấy dọc theo một *đường đi*, và giá trị của nó phụ thuộc hướng đi. Bài này chuẩn bị các khái niệm và ký hiệu về đường cong.

## Đường cong

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đường cong).** Một *đường cong* là ánh xạ liên tục $$\gamma:[a,b]\to\mathbb{C}$$. Điểm đầu $$\gamma(a)$$, điểm cuối $$\gamma(b)$$; tập ảnh $$\gamma^*=\gamma([a,b])$$ gọi là *vết* của $$\gamma$$.

- $$\gamma$$ *khép kín* nếu $$\gamma(a)=\gamma(b)$$.
- $$\gamma$$ *đơn* nếu $$\gamma$$ đơn ánh trên $$[a,b)$$ và (khi không khép kín) cả trên $$[a,b]$$. Một đường cong đơn khép kín gọi là *đường cong Jordan*.
- $$\gamma$$ *trơn* nếu $$\gamma'(t)$$ tồn tại, liên tục trên $$[a,b]$$ (đạo hàm một phía tại hai đầu mút) và $$\gamma'(t)\ne0$$.
- $$\gamma$$ *trơn từng khúc* nếu có phân hoạch $$a=t_0<t_1<\dots<t_n=b$$ sao cho $$\gamma$$ trơn trên mỗi $$[t_{k-1},t_k]$$. Trong khoá này, một *đường đi* (path, contour) là đường cong trơn từng khúc.
</div>

Ở đây $$\gamma'(t)=x'(t)+iy'(t)$$ nếu $$\gamma=x+iy$$; điều kiện $$\gamma'\ne0$$ bảo đảm có tiếp tuyến tại mọi điểm. Vì $$\gamma^*$$ là ảnh liên tục của đoạn $$[a,b]$$ (compact, liên thông), theo bài 01-03 vết của mọi đường cong là tập compact và liên thông.

<div class="textbook-example" markdown="1">
**Các đường đi chuẩn.**

- Đoạn thẳng $$[z_1,z_2]$$: $$\gamma(t)=z_1+t(z_2-z_1)$$, $$t\in[0,1]$$, $$\gamma'=z_2-z_1$$.
- Đường tròn định hướng dương $$C(a,r)$$: $$\gamma(t)=a+re^{it}$$, $$t\in[0,2\pi]$$, $$\gamma'(t)=ire^{it}$$. Đi ngược chiều kim đồng hồ, miền $$D(a,r)$$ ở bên trái.
- Cung tròn từ góc $$\alpha$$ đến góc $$\beta$$: $$a+re^{it}$$, $$t\in[\alpha,\beta]$$.
- Đường gấp khúc $$[z_0,z_1,\dots,z_n]$$: nối liên tiếp các đoạn $$[z_{k-1},z_k]$$.
- Biên của hình vuông, tam giác, nửa đĩa: các đường gấp khúc hoặc đoạn nối cung, đều trơn từng khúc.
</div>

## Tham số hoá lại, đường ngược, nối đường

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Tham số hoá lại, đường ngược, nối đường).**

- Nếu $$\varphi:[c,d]\to[a,b]$$ là song ánh $$C^1$$ với $$\varphi'>0$$ thì $$\gamma\circ\varphi$$ là một *tham số hoá lại* của $$\gamma$$ (cùng hướng).
- *Đường ngược* của $$\gamma:[a,b]\to\mathbb{C}$$ là $$\gamma^-(t)=\gamma(a+b-t)$$, cùng vết nhưng đi theo chiều ngược lại.
- Nếu $$\gamma_1:[a,b]\to\mathbb{C}$$, $$\gamma_2:[b,c]\to\mathbb{C}$$ và $$\gamma_1(b)=\gamma_2(b)$$, *đường nối* $$\gamma_1+\gamma_2$$ là ánh xạ trên $$[a,c]$$ bằng $$\gamma_1$$ trên $$[a,b]$$ và $$\gamma_2$$ trên $$[b,c]$$. (Nếu miền tham số không khớp, tịnh tiến tham số của $$\gamma_2$$ trước.)
</div>

Nối hai đường đi được một đường đi; nhưng ở chỗ nối có thể có góc, vì vậy ta cần lớp "trơn từng khúc" chứ không chỉ "trơn".

## Độ dài

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Độ dài).** Độ dài của đường đi $$\gamma:[a,b]\to\mathbb{C}$$ là

$$
L(\gamma)=\int_a^b\lvert\gamma'(t)\rvert\,dt=\int_a^b\sqrt{x'(t)^2+y'(t)^2}\,dt,
$$

lấy tổng trên các khúc trơn.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tính chất của độ dài).**

1. $$L(\gamma\circ\varphi)=L(\gamma)$$ với mọi tham số hoá lại; $$L(\gamma^-)=L(\gamma)$$; $$L(\gamma_1+\gamma_2)=L(\gamma_1)+L(\gamma_2)$$.
2. $$\lvert\gamma(b)-\gamma(a)\rvert\le L(\gamma)$$: đoạn thẳng là đường ngắn nhất.
</div>

<div class="textbook-proof" markdown="1">
(1) Với $$\eta=\gamma\circ\varphi$$: $$\eta'(s)=\gamma'(\varphi(s))\varphi'(s)$$ và $$\varphi'>0$$, nên đổi biến $$t=\varphi(s)$$ cho $$\int_c^d\lvert\gamma'(\varphi(s))\rvert\varphi'(s)\,ds=\int_a^b\lvert\gamma'(t)\rvert\,dt$$. Với đường ngược, đổi biến $$s=a+b-t$$. Tính cộng là tính cộng của tích phân.

(2) Trên mỗi khúc trơn, $$\gamma(t_k)-\gamma(t_{k-1})=\int_{t_{k-1}}^{t_k}\gamma'(t)\,dt$$ (định lý cơ bản của giải tích cho phần thực và phần ảo). Bất đẳng thức $$\lvert\int h\rvert\le\int\lvert h\rvert$$ ở bài 01-04 cho $$\lvert\gamma(t_k)-\gamma(t_{k-1})\rvert\le\int_{t_{k-1}}^{t_k}\lvert\gamma'\rvert$$; cộng lại và dùng bất đẳng thức tam giác.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Đường tròn $$C(a,r)$$: $$\lvert\gamma'(t)\rvert=r$$, $$L=2\pi r$$. Đi hai vòng, $$\gamma(t)=a+re^{it}$$ với $$t\in[0,4\pi]$$, có cùng vết nhưng độ dài $$4\pi r$$: độ dài là của đường đi, không phải của vết.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (xoắn ốc có độ dài hữu hạn).** $$\gamma(t)=e^{(-0{,}1+i)t}$$, $$t\in[0,T]$$, quấn quanh $$0$$ khoảng $$T/(2\pi)$$ vòng. Vì $$\gamma'(t)=(-0{,}1+i)e^{(-0{,}1+i)t}$$, $$\lvert\gamma'(t)\rvert=\sqrt{1{,}01}\,e^{-0{,}1t}$$ và

$$
L=\sqrt{1{,}01}\int_0^T e^{-0{,}1t}\,dt=10\sqrt{1{,}01}\,(1-e^{-0{,}1T})\ \xrightarrow{T\to\infty}\ 10\sqrt{1{,}01}\approx10{,}0499 .
$$

Đường xoắn ốc này quấn vô số vòng quanh gốc nhưng có tổng độ dài chưa tới $$10{,}05$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (elip, tính số).** $$\gamma(t)=2\cos t+i\sin t$$, $$t\in[0,2\pi]$$: $$L=\int_0^{2\pi}\sqrt{4\sin^2t+\cos^2t}\,dt\approx9{,}68845$$. Tích phân này là một tích phân elliptic, không có công thức sơ cấp; giá trị trên được tính bằng phương pháp số.
</div>

## Đường cong Jordan

<div class="textbook-statement" markdown="1">
**Định lý đường cong Jordan** (không chứng minh trong khoá này). Nếu $$\gamma$$ là đường cong Jordan thì $$\mathbb{C}\setminus\gamma^*$$ có đúng hai thành phần liên thông: một thành phần bị chặn (*phần trong*) và một thành phần không bị chặn (*phần ngoài*), và $$\gamma^*$$ là biên chung của cả hai.
</div>

Phát biểu nghe hiển nhiên nhưng chứng minh khó, vì đường cong Jordan có thể rất phức tạp (ví dụ đường bông tuyết Koch không có độ dài hữu hạn). Với đường gấp khúc và các đường đi cụ thể của khoá này (đường tròn, biên tam giác, biên hình chữ nhật, đường lỗ khóa), phần trong và phần ngoài luôn thấy rõ. Ở Chương 04 ta sẽ định nghĩa *chỉ số* $$n(\gamma,a)$$ cho một đường đi khép kín bất kỳ bằng tích phân, và chứng minh nó bằng $$0$$ ở phần ngoài, nhờ vậy các định lý chính không cần đến định lý Jordan.

<div class="textbook-definition" markdown="1">
**Định nghĩa 4 (Định hướng dương).** Một đường cong Jordan trơn từng khúc được gọi là *định hướng dương* nếu khi đi dọc theo nó, phần trong luôn nằm bên trái; với tiếp tuyến $$\gamma'(t)$$, véc-tơ $$i\gamma'(t)$$ (quay $$90^\circ$$ ngược chiều kim đồng hồ) chỉ vào phần trong. Ở Chương 04 điều này được nói chính xác bằng chỉ số: $$n(\gamma,a)=1$$ với mọi $$a$$ ở phần trong.
</div>

## Đường đi trong tập mở

<div class="textbook-theorem" markdown="1">
**Mệnh đề 2 (Đường đi cách xa biên).** Nếu $$\gamma$$ là đường cong có vết nằm trong tập mở $$\Omega\ne\mathbb{C}$$ thì $$\rho=\operatorname{dist}(\gamma^*,\mathbb{C}\setminus\Omega)>0$$, và mọi đĩa $$D(\gamma(t),\rho)$$ nằm trong $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
Hàm $$t\mapsto d(\gamma(t))$$ với $$d(z)=\inf_{w\notin\Omega}\lvert z-w\rvert$$ liên tục trên $$[a,b]$$ (vì $$\lvert d(z)-d(z')\rvert\le\lvert z-z'\rvert$$), và dương tại mỗi điểm vì $$\Omega$$ mở. Theo bài 01-03 nó đạt giá trị nhỏ nhất $$\rho>0$$.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 3 (Xấp xỉ bằng đường gấp khúc).** Với đường cong $$\gamma$$ trong tập mở $$\Omega$$, có đường gấp khúc $$[\gamma(t_0),\gamma(t_1),\dots,\gamma(t_n)]$$ nằm trong $$\Omega$$, cùng điểm đầu và điểm cuối, và mỗi đoạn $$[\gamma(t_{k-1}),\gamma(t_k)]$$ cùng với cung $$\gamma\vert_{[t_{k-1},t_k]}$$ nằm trong một đĩa $$D(\gamma(t_{k-1}),\rho)\subset\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
$$\gamma$$ liên tục đều trên $$[a,b]$$ (bài 01-03), nên có $$\delta$$ với $$\lvert\gamma(s)-\gamma(t)\rvert<\rho$$ khi $$\lvert s-t\rvert<\delta$$. Chọn phân hoạch có bước nhỏ hơn $$\delta$$. Khi đó cung trên $$[t_{k-1},t_k]$$ nằm trong đĩa $$D(\gamma(t_{k-1}),\rho)$$, đĩa này lồi nên chứa luôn đoạn $$[\gamma(t_{k-1}),\gamma(t_k)]$$, và nằm trong $$\Omega$$ theo Mệnh đề 2.
</div>

Hệ quả này sẽ cho phép ở Chương 04 thay một đường đi bất kỳ bằng đường gấp khúc khi chứng minh định lý Cauchy.

## Minh hoạ

Thẻ "Đường cong" vẽ một đường cong tham số đã chọn (đường tròn, elip, xoắn ốc, hình tim), chạy một chấm sáng theo tham số và hiện véc-tơ tiếp tuyến cùng độ dài đã đi được.

{% include interactive-frame.html
  title="Đường cong, tiếp tuyến và độ dài"
  description="Chọn đường cong, kéo thanh t; mũi tên là γ'(t), bảng bên là độ dài đã đi tính bằng tích phân số."
  path="interactives/chapter01/topology_sphere.html?tab=curves"
  height="660px"
%}

## Bài tập

1. Tham số hoá biên của hình vuông có đỉnh $$0,1,1+i,i$$, định hướng dương, như một đường gấp khúc trên $$[0,4]$$.
2. Tham số hoá biên của nửa đĩa trên $$\{\lvert z\rvert\le R,\operatorname{Im}z\ge0\}$$, định hướng dương, và tính độ dài.
3. Tính độ dài của cycloid $$\gamma(t)=(t-\sin t)+i(1-\cos t)$$, $$t\in[0,2\pi]$$.
4. Đường cong $$\gamma(t)=t+it\sin(1/t)$$ ($$t\in(0,1]$$), $$\gamma(0)=0$$ có liên tục không? Có độ dài hữu hạn không?
5. Chứng minh rằng nếu $$\gamma$$ là đường đi và $$\varphi:[c,d]\to[a,b]$$ là song ánh $$C^1$$ với $$\varphi'<0$$ thì $$\gamma\circ\varphi$$ có cùng độ dài nhưng điểm đầu và điểm cuối đổi chỗ.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$\gamma(t)=t$$ trên $$[0,1]$$; $$1+i(t-1)$$ trên $$[1,2]$$; $$1+i-(t-2)$$ trên $$[2,3]$$; $$i-i(t-3)$$ trên $$[3,4]$$.
2. Đoạn $$[-R,R]$$ rồi cung $$Re^{it}$$, $$t\in[0,\pi]$$. Độ dài $$2R+\pi R$$.
3. $$\lvert\gamma'\rvert^2=(1-\cos t)^2+\sin^2t=2-2\cos t=4\sin^2(t/2)$$, $$L=\int_0^{2\pi}2\sin(t/2)\,dt=8$$.
4. Liên tục tại $$0$$ vì $$\lvert t\sin(1/t)\rvert\le t$$. Độ dài vô hạn: tại các điểm $$t_k=\dfrac{1}{\pi/2+k\pi}$$ phần ảo bằng $$\pm t_k$$ đổi dấu xen kẽ, nên độ dài lớn hơn $$\sum_k(t_k+t_{k+1})$$ và chuỗi này phân kỳ như chuỗi điều hoà. (Đường cong này không trơn từng khúc trên $$[0,1]$$, vì $$\gamma'$$ không bị chặn gần $$0$$.)
5. Đổi biến với $$\varphi'<0$$: $$\int_c^d\lvert\gamma'(\varphi(s))\rvert\lvert\varphi'(s)\rvert ds=\int_a^b\lvert\gamma'\rvert dt$$; $$\varphi(c)=b$$, $$\varphi(d)=a$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Đường đi là đường cong trơn từng khúc $$\gamma:[a,b]\to\mathbb{C}$$; vết của nó compact và liên thông.
- Độ dài $$L(\gamma)=\int\lvert\gamma'\rvert$$ không đổi khi tham số hoá lại, cộng được khi nối đường, và không nhỏ hơn khoảng cách hai đầu mút.
- Định lý Jordan chia mặt phẳng thành phần trong và phần ngoài của một đường cong Jordan; khoá này không chứng minh nó và ở Chương 04 sẽ dùng chỉ số thay thế.
- Một đường đi trong tập mở luôn cách biên một khoảng dương và xấp xỉ được bằng đường gấp khúc trong tập đó.

</div>

Ba bài cuối chương gom các Minh hoạ, kể lịch sử và giới thiệu các ứng dụng hiện đại của những khái niệm vừa học.
