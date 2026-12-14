---
layout: post
title: "Dạng đồng luân và dạng tổng quát của định lý Cauchy"
chapter: '04'
order: 6
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Hai đường khép kín đồng luân trong miền chỉnh hình cho cùng tích phân; miền đơn liên, nơi mọi hàm chỉnh hình có nguyên hàm và mọi hàm khác 0 có nhánh logarit; dạng chu trình (Dixon) của định lý Cauchy dùng chỉ số."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- định nghĩa đồng luân giữa hai đường khép kín và miền đơn liên;
- chứng minh hai đường đồng luân cho cùng tích phân của một hàm chỉnh hình;
- dời một đường lấy tích phân về đường tròn nhỏ quanh các điểm kỳ dị;
- phát biểu dạng chu trình của định lý Cauchy và kiểm điều kiện của nó bằng chỉ số.

</div>

Định lý Cauchy trên miền hình sao (bài 04-04) đủ cho đĩa, nhưng không cho vành khăn, mặt phẳng bỏ vài điểm, hay một miền hình chữ U. Hai câu hỏi tự nhiên: (1) trên miền bất kỳ, khi nào hai đường khép kín cho cùng tích phân với mọi hàm chỉnh hình? (2) Miền nào thì tích phân trên mọi đường khép kín bằng $$0$$? Câu trả lời thứ nhất dùng đồng luân, câu thứ hai dùng chỉ số.

## Đồng luân

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đồng luân của đường khép kín).** Hai đường khép kín $$\gamma_0,\gamma_1:[\alpha,\beta]\to\Omega$$ *đồng luân trong $$\Omega$$* nếu có ánh xạ liên tục $$H:[0,1]\times[\alpha,\beta]\to\Omega$$ với

$$
H(0,t)=\gamma_0(t),\qquad H(1,t)=\gamma_1(t),\qquad H(s,\alpha)=H(s,\beta)\ \ \forall s .
$$

Mỗi $$\gamma_s=H(s,\cdot)$$ là một đường khép kín trong $$\Omega$$; $$\gamma_0$$ biến dạng liên tục thành $$\gamma_1$$ mà không rời khỏi $$\Omega$$. Đường khép kín đồng luân với một đường hằng gọi là *co rút được*.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Trong $$\mathbb{C}\setminus\{0\}$$, biên hình vuông $$\gamma$$ đỉnh $$\pm1\pm i$$ đồng luân với $$C(0,1)$$ (tham số lại theo góc) qua $$H(s,t)=(1-s)\gamma(t)+s\dfrac{\gamma(t)}{\lvert\gamma(t)\rvert}$$: hai điểm $$\gamma(t)$$ và $$\gamma(t)/\lvert\gamma(t)\rvert$$ cùng nằm trên một tia từ gốc, nên mọi điểm giữa chúng khác $$0$$.
</div>

## Định lý Cauchy dạng đồng luân

Ta cần một bổ đề: hai đường khép kín đủ gần nhau cho cùng tích phân.

<div class="textbook-lemma" markdown="1">
**Bổ đề 1.** Cho $$f$$ chỉnh hình trên $$\Omega$$, $$\gamma_0,\gamma_1:[\alpha,\beta]\to\Omega$$ khép kín. Giả sử có phân hoạch $$\alpha=t_0<\dots<t_m=\beta$$ và các đĩa $$D_0,\dots,D_{m-1}\subset\Omega$$ sao cho $$\gamma_0([t_j,t_{j+1}])\cup\gamma_1([t_j,t_{j+1}])\subset D_j$$. Khi đó $$\oint_{\gamma_0}f\,dz=\oint_{\gamma_1}f\,dz$$.
</div>

<div class="textbook-proof" markdown="1">
Theo bài 04-04, $$f$$ có nguyên hàm $$F_j$$ trên mỗi đĩa $$D_j$$. Đặt $$z_j=\gamma_0(t_j)$$, $$w_j=\gamma_1(t_j)$$, và quy ước $$D_m=D_0$$, $$F_m=F_0$$. Với $$1\le j\le m$$, $$D_{j-1}\cap D_j$$ là giao hai tập lồi, nên lồi và liên thông, chứa $$z_j,w_j$$; trên đó $$F_j-F_{j-1}$$ có đạo hàm $$0$$ nên là hằng. Do đó

$$
F_{j-1}(w_j)-F_{j-1}(z_j)=F_j(w_j)-F_j(z_j).
$$

Theo Định lý 1 của bài 04-02,

$$
\oint_{\gamma_1}f\,dz-\oint_{\gamma_0}f\,dz=\sum_{j=0}^{m-1}\Big(\big[F_j(w_{j+1})-F_j(z_{j+1})\big]-\big[F_j(w_j)-F_j(z_j)\big]\Big).
$$

Dùng đẳng thức trên để thay $$F_j$$ bằng $$F_{j+1}$$ trong ngoặc thứ nhất, tổng trở thành tổng lồng nhau, còn lại $$\big[F_m(w_m)-F_m(z_m)\big]-\big[F_0(w_0)-F_0(z_0)\big]=0$$ vì $$w_m=w_0$$, $$z_m=z_0$$, $$F_m=F_0$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Cauchy, dạng đồng luân).** Cho $$f$$ chỉnh hình trên $$\Omega$$. Nếu $$\gamma_0,\gamma_1$$ là hai đường đi khép kín đồng luân trong $$\Omega$$ thì

$$
\oint_{\gamma_0}f(z)\,dz=\oint_{\gamma_1}f(z)\,dz .
$$

Đặc biệt, nếu $$\gamma$$ co rút được trong $$\Omega$$ thì $$\oint_\gamma f\,dz=0$$.
</div>

*Ý tưởng chứng minh.* Ảnh của đồng luân là một tập compact, cách biên của $$\Omega$$ một khoảng dương. Do liên tục đều, hai đường $$\gamma_s,\gamma_{s'}$$ với $$s,s'$$ gần nhau thoả Bổ đề 1. Chia $$[0,1]$$ thành hữu hạn bước nhỏ.

<div class="textbook-proof" markdown="1">
Gọi $$K=H([0,1]\times[\alpha,\beta])$$, compact. Chọn $$\varepsilon>0$$ với $$D(z,3\varepsilon)\subset\Omega$$ mọi $$z\in K$$ (nếu $$\Omega\ne\mathbb{C}$$, lấy $$3\varepsilon<\operatorname{dist}(K,\mathbb{C}\setminus\Omega)$$, dương vì $$K$$ compact). $$H$$ liên tục đều, nên có $$\delta>0$$: $$\lvert s-s'\rvert<\delta$$, $$\lvert t-t'\rvert<\delta$$ kéo theo $$\lvert H(s,t)-H(s',t')\rvert<\varepsilon$$. Chọn phân hoạch $$t_j$$ của $$[\alpha,\beta]$$ có bước nhỏ hơn $$\delta$$. Với $$\lvert s-s'\rvert<\delta$$, đặt $$D_j=D(H(s,t_j),2\varepsilon)\subset\Omega$$; mọi điểm $$\gamma_s(t)$$ và $$\gamma_{s'}(t)$$ với $$t\in[t_j,t_{j+1}]$$ cách $$H(s,t_j)$$ ít hơn $$2\varepsilon$$. Bổ đề 1 cho $$\oint_{\gamma_s}f=\oint_{\gamma_{s'}}f$$. Chia $$[0,1]$$ bởi $$0=s_0<\dots<s_N=1$$ với bước nhỏ hơn $$\delta$$ và nối các đẳng thức lại.

Ở đây ta giả sử mỗi $$\gamma_s$$ trơn từng khúc. Trường hợp tổng quát, khi $$\gamma_s$$ chỉ liên tục, chỉ cần thay mỗi $$\gamma_s$$ trung gian bằng đường gấp khúc nối các điểm $$\gamma_s(t_j)$$, vẫn thoả Bổ đề 1 với cùng các đĩa.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Theo Ví dụ 1 và Định lý 2, tích phân của $$1/z$$ trên biên hình vuông đỉnh $$\pm1\pm i$$ bằng $$\oint_{C(0,1)}dz/z=2\pi i$$ (tính số trên bốn cạnh cũng cho $$6{,}28319i$$). Tương tự, biên hình vuông đỉnh $$\pm2\pm2i$$ cho $$\oint\frac{dz}{z-1}=2\pi i$$.
</div>

## Miền đơn liên

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Miền đơn liên).** Miền $$\Omega$$ là *đơn liên* nếu mọi đường khép kín trong $$\Omega$$ co rút được trong $$\Omega$$.
</div>

Miền hình sao đối với $$z_*$$ là đơn liên: $$H(s,t)=z_*+(1-s)\big(\gamma(t)-z_*\big)$$ co $$\gamma$$ về $$z_*$$ dọc các đoạn thẳng. $$\mathbb{C}\setminus\{0\}$$ và vành khăn không đơn liên: nếu $$C(0,r)$$ co rút được thì $$\oint_{C(0,r)}dz/z=0$$, mâu thuẫn.

<div class="textbook-theorem" markdown="1">
**Hệ quả 3.** Cho $$\Omega$$ đơn liên và $$f$$ chỉnh hình trên $$\Omega$$.

1. $$\oint_\gamma f\,dz=0$$ với mọi đường đi khép kín $$\gamma$$ trong $$\Omega$$, và $$f$$ có nguyên hàm trên $$\Omega$$.
2. Nếu $$0\notin\Omega$$, có nhánh của $$\log z$$ trên $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
(1) Định lý 2 và Định lý 3 của bài 04-02. (2) Lặp lại chứng minh Hệ quả 3 của bài 04-04 với nguyên hàm $$F$$ của $$1/z$$ thay cho tích phân trên đoạn thẳng: $$L=F-F(z_*)+c$$ với $$e^c=z_*$$.
</div>

Đây là lời hứa ở bài 03-03: trên miền đơn liên không chứa $$0$$, nhánh của $$\log$$ luôn tồn tại. Ví dụ, mặt phẳng bỏ một đường xoắn ốc từ $$0$$ ra vô cực là đơn liên, dù không hình sao.

## Dạng chu trình của định lý Cauchy

Đồng luân không dễ kiểm trong thực hành, và không áp dụng được cho tích phân trên nhiều đường cùng lúc (như hai đường tròn biên của một vành khăn). Dạng sau chỉ cần tính chỉ số.

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Chu trình).** Một *chu trình* $$\Gamma=\gamma_1+\dots+\gamma_k$$ là một tổng hình thức các đường đi khép kín (có thể có hệ số nguyên, như $$-\gamma$$ để chỉ đường đi ngược). Định nghĩa $$\oint_\Gamma f\,dz=\sum_j\oint_{\gamma_j}f\,dz$$ và $$n(\Gamma,a)=\sum_jn(\gamma_j,a)$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 4 (Cauchy, dạng chu trình).** Cho $$\Omega$$ mở và $$\Gamma$$ là chu trình trong $$\Omega$$ với $$n(\Gamma,a)=0$$ cho mọi $$a\notin\Omega$$. Khi đó với mọi $$f$$ chỉnh hình trên $$\Omega$$:

$$
\oint_\Gamma f(z)\,dz=0,
$$

và với mọi $$z\in\Omega\setminus\Gamma^*$$:

$$
n(\Gamma,z)f(z)=\frac1{2\pi i}\oint_\Gamma\frac{f(w)}{w-z}\,dw .
$$

</div>

Chứng minh (theo J. D. Dixon, 1971) dùng công thức tích phân Cauchy cho đĩa và định lý Liouville, nên được trình bày ở bài 05-01. Điều kiện "$$n(\Gamma,a)=0$$ với mọi $$a\notin\Omega$$" nói rằng $$\Gamma$$ không quấn quanh lỗ nào của $$\Omega$$. Phản ví dụ $$1/z$$ trên $$C(0,1)$$ vi phạm đúng điều kiện này tại $$a=0$$.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (vành khăn).** Cho $$A=\{\tfrac12<\lvert z\rvert<3\}$$ và $$\Gamma=C(0,2)-C(0,1)$$. Với $$\lvert a\rvert\le\tfrac12$$: $$n(\Gamma,a)=1-1=0$$; với $$\lvert a\rvert\ge3$$: $$0-0=0$$. Định lý 4 cho $$\oint_{C(0,2)}f\,dz=\oint_{C(0,1)}f\,dz$$ với mọi $$f$$ chỉnh hình trên $$A$$. Chẳng hạn $$f(z)=e^{1/z}=\sum_{n\ge0}\frac{z^{-n}}{n!}$$ hội tụ đều trên mỗi đường tròn $$C(0,r)$$; tích phân từng số hạng (Hệ quả 4 và Định lý 2 của bài 04-01) chỉ giữ số hạng $$n=1$$, nên $$\oint_{C(0,r)}e^{1/z}\,dz=2\pi i$$ với mọi $$r>0$$, đúng như Định lý 4 dự báo.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (dời về các đường tròn nhỏ).** Cho $$f(z)=\dfrac1{z(z-1)(z-2)}=\dfrac1{2z}-\dfrac1{z-1}+\dfrac1{2(z-2)}$$. Với $$\gamma$$ khép kín không qua $$0,1,2$$, theo bài 04-05,

$$
\oint_\gamma f\,dz=2\pi i\Big(\tfrac12n(\gamma,0)-n(\gamma,1)+\tfrac12n(\gamma,2)\Big).
$$

$$C(0,3)$$ cho $$2\pi i(\tfrac12-1+\tfrac12)=0$$; $$C(0,\tfrac32)$$ cho $$2\pi i(\tfrac12-1)=-\pi i$$. Tổng quát hơn, nếu $$\gamma$$ quấn quanh mỗi điểm kỳ dị $$a_k$$ đúng $$n_k$$ vòng, chu trình $$\gamma-\sum_kn_kC(a_k,r)$$ (với $$r$$ nhỏ) thoả điều kiện của Định lý 4 trên $$\mathbb{C}\setminus\{a_k\}$$, nên tích phân trên $$\gamma$$ bằng tổng các tích phân trên các đường tròn nhỏ. Đây là khung của định lý thặng dư ở Chương 07.
</div>

## Minh hoạ

Thẻ "Biến dạng đường cong" co giãn một đường khép kín từ đường tròn nhỏ quanh $$0$$ tới một đường hình hoa lớn. Có hai điểm kỳ dị: $$0$$ và điểm $$b$$ kéo được. Giá trị $$\frac1{2\pi i}\oint f\,dz$$ chỉ đổi khi đường cong quét qua $$b$$.

{% include interactive-frame.html
  title="Biến dạng đường cong"
  description="Kéo thanh s để biến dạng đường cong; tích phân giữ nguyên cho tới khi đường cong quét qua điểm kỳ dị b."
  path="interactives/chapter04/contour.html?tab=homotopy"
  height="660px"
%}

## Bài tập

1. Chứng minh mọi miền lồi là đơn liên. $$\mathbb{C}\setminus[-1,1]$$ có đơn liên không?
2. Tính tích phân của $$\dfrac{1}{z-1}$$ trên biên hình vuông đỉnh $$\pm2\pm2i$$ bằng một đồng luân về $$C(1,1)$$.
3. Tính $$\oint_{C(0,r)}z^2e^{1/z}\,dz$$ với $$r>0$$.
4. Cho chu trình $$\Gamma=C(1,\tfrac12)-C(-1,\tfrac12)$$. Tính $$n(\Gamma,1)$$, $$n(\Gamma,-1)$$ và $$\oint_\Gamma\dfrac{dz}{z^2-1}$$.
5. Với $$\Omega=\mathbb{C}\setminus\{0,1,2\}$$ và $$f$$ ở Ví dụ 4, tìm một đường khép kín $$\gamma$$ trong $$\Omega$$ quấn quanh cả ba điểm mà $$\oint_\gamma f\,dz=0$$. Điều đó có nghĩa $$\gamma$$ co rút được không?
6. Chứng minh: nếu $$\Omega$$ đơn liên và $$\gamma$$ là đường khép kín trong $$\Omega$$ thì $$n(\gamma,a)=0$$ với mọi $$a\notin\Omega$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. Miền lồi là hình sao đối với mọi điểm, nên đơn liên. $$\mathbb{C}\setminus[-1,1]$$ không đơn liên: $$C(0,2)$$ nằm trong nó và $$\oint_{C(0,2)}dz/z=2\pi i\ne0$$, trong khi $$1/z$$ chỉnh hình trên miền này.
2. $$H(s,t)=(1-s)\gamma(t)+s\Big(1+\dfrac{\gamma(t)-1}{\lvert\gamma(t)-1\rvert}\Big)$$ không qua $$1$$ (cùng lý do như Ví dụ 1). Kết quả $$2\pi i$$.
3. $$z^2e^{1/z}=\sum_n\frac{z^{2-n}}{n!}$$; số hạng $$z^{-1}$$ ứng với $$n=3$$, hệ số $$\tfrac16$$. Tích phân bằng $$\tfrac{2\pi i}{6}=\tfrac{\pi i}3$$.
4. $$n(\Gamma,1)=1$$, $$n(\Gamma,-1)=-1$$. Theo Ví dụ 4 của bài 04-05: $$\pi i\big(1-(-1)\big)=2\pi i$$.
5. $$\gamma=C(0,3)$$ cho $$0$$. Không: $$\oint_{C(0,3)}\frac{dz}{z}=2\pi i\ne0$$ nên $$C(0,3)$$ không co rút được trong $$\Omega$$. Một tích phân bằng $$0$$ cho một hàm cụ thể không suy ra đồng luân.
6. Với $$a\notin\Omega$$, $$\frac1{z-a}$$ chỉnh hình trên $$\Omega$$; theo Hệ quả 3, $$\oint_\gamma\frac{dz}{z-a}=0$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Hai đường khép kín đồng luân trong $$\Omega$$ cho cùng tích phân của mọi hàm chỉnh hình trên $$\Omega$$.
- Miền đơn liên: mọi đường khép kín co rút được; ở đó mọi hàm chỉnh hình có nguyên hàm và (khi $$0\notin\Omega$$) $$\log z$$ có nhánh.
- **Dạng chu trình:** nếu $$n(\Gamma,a)=0$$ với mọi $$a\notin\Omega$$ thì $$\oint_\Gamma f\,dz=0$$ (chứng minh ở bài 05-01).
- Dời đường lấy tích phân về các đường tròn nhỏ quanh điểm kỳ dị, đếm mỗi đường bằng chỉ số.

</div>
