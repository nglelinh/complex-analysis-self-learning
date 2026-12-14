---
layout: post
title: "Hội tụ đều và chuỗi hàm"
chapter: '01'
order: 4
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Hội tụ điểm và hội tụ đều, tiêu chuẩn Cauchy đều, giới hạn đều của hàm liên tục, tiêu chuẩn Weierstrass M và hội tụ đều trên từng tập compact."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phân biệt hội tụ điểm, hội tụ đều và hội tụ đều trên từng tập compact;
- chứng minh giới hạn đều của dãy hàm liên tục là hàm liên tục, và đổi thứ tự giới hạn với tích phân trên đoạn;
- dùng tiêu chuẩn Weierstrass M để chứng minh một chuỗi hàm hội tụ đều;
- chứng minh $$\sum_{n\ge1}n^{-z}$$ hội tụ đều trên mọi nửa mặt phẳng $$\operatorname{Re}z\ge\sigma_0>1$$.

</div>

Chuỗi luỹ thừa $$\sum z^n$$ hội tụ tại mọi điểm của $$\mathbb{D}$$ nhưng không hội tụ "cùng một tốc độ" trên cả đĩa: gần biên phải lấy rất nhiều số hạng. Định lý Weierstrass ở Chương 05 nói rằng giới hạn của dãy hàm chỉnh hình vẫn chỉnh hình, nhưng chỉ khi hội tụ đủ tốt. Bài này chính xác hoá "đủ tốt".

## Hội tụ điểm và hội tụ đều

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hội tụ điểm, hội tụ đều).** Cho các hàm $$f_n,f:S\to\mathbb{C}$$.

- $$f_n\to f$$ *theo điểm* trên $$S$$ nếu $$f_n(z)\to f(z)$$ với mọi $$z\in S$$.
- $$f_n\to f$$ *đều* trên $$S$$ nếu $$\lVert f_n-f\rVert_S:=\sup_{z\in S}\lvert f_n(z)-f(z)\rvert\to0$$; tức là với mọi $$\varepsilon>0$$ có $$N$$ (không phụ thuộc $$z$$) sao cho $$\lvert f_n(z)-f(z)\rvert<\varepsilon$$ với mọi $$n\ge N$$ và mọi $$z\in S$$.
- Trên tập mở $$\Omega$$, $$f_n\to f$$ *đều trên từng compact* nếu $$f_n\to f$$ đều trên mọi tập compact $$K\subset\Omega$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 ($$z^n$$ trên đĩa đơn vị).** $$f_n(z)=z^n\to0$$ theo điểm trên $$\mathbb{D}$$. Không đều: $$\sup_{\mathbb{D}}\lvert z^n\rvert=1$$ với mọi $$n$$. Nhưng trên $$\overline{D}(0,r)$$, $$r<1$$: $$\sup\lvert z^n\rvert=r^n\to0$$. Mọi tập compact $$K\subset\mathbb{D}$$ nằm trong một đĩa $$\overline{D}(0,r)$$ với $$r<1$$ (hàm $$\lvert z\rvert$$ đạt max trên $$K$$ tại một điểm của $$\mathbb{D}$$), nên $$z^n\to0$$ đều trên từng compact của $$\mathbb{D}$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tiêu chuẩn Cauchy đều).** Dãy $$(f_n)$$ hội tụ đều trên $$S$$ về một hàm nào đó khi và chỉ khi với mọi $$\varepsilon>0$$ có $$N$$ sao cho $$\lVert f_n-f_m\rVert_S<\varepsilon$$ với mọi $$m,n\ge N$$.
</div>

<div class="textbook-proof" markdown="1">
Chiều thuận: $$\lVert f_n-f_m\rVert_S\le\lVert f_n-f\rVert_S+\lVert f-f_m\rVert_S$$. Chiều nghịch: với mỗi $$z$$, $$(f_n(z))$$ là dãy Cauchy nên có giới hạn, gọi là $$f(z)$$. Cho $$m\to\infty$$ trong $$\lvert f_n(z)-f_m(z)\rvert<\varepsilon$$ được $$\lvert f_n(z)-f(z)\rvert\le\varepsilon$$ với mọi $$z\in S$$, $$n\ge N$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Giới hạn đều của hàm liên tục).** Nếu mọi $$f_n$$ liên tục trên $$S$$ và $$f_n\to f$$ đều trên $$S$$ thì $$f$$ liên tục trên $$S$$. Nếu $$\Omega$$ mở và $$f_n\to f$$ đều trên từng compact của $$\Omega$$ thì $$f$$ liên tục trên $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng chứng minh.** Đánh giá "ba lần $$\varepsilon/3$$": đi từ $$f(z)$$ sang $$f_N(z)$$, rồi $$f_N(z_0)$$, rồi $$f(z_0)$$.

Cho $$z_0\in S$$ và $$\varepsilon>0$$. Chọn $$N$$ với $$\lVert f_N-f\rVert_S<\varepsilon/3$$, rồi $$\delta$$ với $$\lvert f_N(z)-f_N(z_0)\rvert<\varepsilon/3$$ khi $$\lvert z-z_0\rvert<\delta$$, $$z\in S$$. Khi đó

$$
\lvert f(z)-f(z_0)\rvert\le\lvert f(z)-f_N(z)\rvert+\lvert f_N(z)-f_N(z_0)\rvert+\lvert f_N(z_0)-f(z_0)\rvert<\varepsilon .
$$

Phần sau: mỗi $$z_0\in\Omega$$ có một đĩa đóng $$\overline{D}(z_0,r)\subset\Omega$$, là tập compact; áp dụng phần đầu trên đĩa đó (liên tục là tính chất địa phương).
</div>

Hội tụ điểm là không đủ: $$f_n(x)=x^n$$ trên $$[0,1]$$ liên tục, hội tụ theo điểm về hàm bằng $$0$$ trên $$[0,1)$$ và bằng $$1$$ tại $$1$$, không liên tục.

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Đổi thứ tự giới hạn và tích phân).** Nếu $$g_n:[a,b]\to\mathbb{C}$$ liên tục và $$g_n\to g$$ đều trên $$[a,b]$$ thì $$\displaystyle\int_a^b g_n(t)\,dt\to\int_a^b g(t)\,dt$$.
</div>

<div class="textbook-proof" markdown="1">
Tích phân của hàm giá trị phức là $$\int g=\int\operatorname{Re}g+i\int\operatorname{Im}g$$, và $$\lvert\int_a^b h\rvert\le\int_a^b\lvert h\rvert$$ (chứng minh: đặt $$\int h=Re^{i\theta}$$, khi đó $$R=\int\operatorname{Re}(e^{-i\theta}h)\le\int\lvert h\rvert$$). Do đó $$\big\lvert\int g_n-\int g\big\rvert\le(b-a)\lVert g_n-g\rVert_{[a,b]}\to0$$.
</div>

Định lý này sẽ dùng ở Chương 04 để đổi thứ tự giữa tổng chuỗi và tích phân đường.

## Chuỗi hàm và tiêu chuẩn Weierstrass M

Chuỗi hàm $$\sum f_n$$ hội tụ đều nếu dãy tổng riêng $$S_N=\sum_{n\le N}f_n$$ hội tụ đều.

<div class="textbook-theorem" markdown="1">
**Định lý 4 (Tiêu chuẩn Weierstrass M).** Nếu $$\lvert f_n(z)\rvert\le M_n$$ với mọi $$z\in S$$ và $$\sum M_n<\infty$$ thì $$\sum f_n$$ hội tụ tuyệt đối và đều trên $$S$$.
</div>

<div class="textbook-proof" markdown="1">
Với $$p>m$$: $$\lVert S_p-S_m\rVert_S\le\sum_{n=m+1}^{p}M_n$$, nhỏ tuỳ ý khi $$m$$ lớn. Áp dụng Định lý 1. Hội tụ tuyệt đối tại từng điểm do so sánh với $$\sum M_n$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $$\sum_{n\ge1}\dfrac{z^n}{n^2}$$ hội tụ đều trên $$\overline{\mathbb{D}}$$ với $$M_n=1/n^2$$. Tổng của nó liên tục trên $$\overline{\mathbb{D}}$$ theo Định lý 2. Tại $$z=1$$ tổng là $$\pi^2/6\approx1{,}644934$$ (sẽ chứng minh bằng thặng dư ở Chương 07).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (chuỗi Dirichlet của hàm zeta).** Với $$n\ge1$$ và $$z=x+iy$$ đặt $$n^{-z}=e^{-z\ln n}=n^{-x}e^{-iy\ln n}$$, nên $$\lvert n^{-z}\rvert=n^{-x}$$. Trên nửa mặt phẳng $$\{\operatorname{Re}z\ge\sigma_0\}$$ với $$\sigma_0>1$$: $$\lvert n^{-z}\rvert\le n^{-\sigma_0}$$ và $$\sum n^{-\sigma_0}<\infty$$. Vậy $$\zeta(z)=\sum_{n\ge1}n^{-z}$$ hội tụ đều trên $$\{\operatorname{Re}z\ge\sigma_0\}$$, do đó hội tụ đều trên từng compact của $$\{\operatorname{Re}z>1\}$$ và $$\zeta$$ liên tục ở đó. Hàm này sẽ trở lại ở Chương 13.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (hội tụ đều nhưng không áp dụng được M).** $$\sum_{n\ge1}\dfrac{(-1)^n}{n+\lvert z\rvert}$$ trên $$\mathbb{C}$$. Không có $$M_n$$ khả tổng vì $$\sup_z\frac{1}{n+\lvert z\rvert}=\frac1n$$. Nhưng với mỗi $$z$$, đây là chuỗi đan dấu với số hạng giảm, nên phần dư thứ $$N$$ có mô-đun không quá $$\frac{1}{N+1+\lvert z\rvert}\le\frac{1}{N+1}$$: hội tụ đều trên $$\mathbb{C}$$.
</div>

## Hội tụ đều trên từng compact

<div class="textbook-theorem" markdown="1">
**Định lý 5 (Hội tụ địa phương đều).** Cho $$\Omega$$ mở. $$f_n\to f$$ đều trên từng compact của $$\Omega$$ khi và chỉ khi mỗi điểm $$z_0\in\Omega$$ có một đĩa $$D(z_0,r)\subset\Omega$$ trên đó $$f_n\to f$$ đều.
</div>

<div class="textbook-proof" markdown="1">
Chiều thuận: chọn $$r$$ với $$\overline{D}(z_0,r)\subset\Omega$$, đây là tập compact. Chiều nghịch: cho $$K\subset\Omega$$ compact. Các đĩa $$D(z_0,r_{z_0})$$, $$z_0\in K$$, phủ $$K$$; lấy phủ con hữu hạn $$D_1,\dots,D_m$$. Trên mỗi $$D_j$$ có $$N_j$$ với $$\lVert f_n-f\rVert_{D_j}<\varepsilon$$ khi $$n\ge N_j$$; lấy $$N=\max N_j$$.
</div>

<div class="textbook-statement" markdown="1">
**Quy ước dùng trong khoá.** Khi nói một dãy hay chuỗi hàm "hội tụ đều trên $$\Omega$$" cho tập mở $$\Omega$$, nếu không nói gì thêm, ta cần ít nhất hội tụ đều trên từng compact. Đây là kiểu hội tụ tự nhiên cho chuỗi luỹ thừa (Chương 02), định lý Weierstrass (Chương 05) và tích vô hạn (Chương 13).
</div>

## Minh hoạ

Thẻ "Hội tụ đều" vẽ đồ thị của $$\sup_{\lvert z\rvert\le r}\lvert S_N(z)-f(z)\rvert$$ theo $$N$$ cho chuỗi hình học: kéo $$r$$ tiến về $$1$$ để thấy số số hạng cần dùng tăng vọt.

{% include interactive-frame.html
  title="Hội tụ đều của chuỗi hình học"
  description="Kéo bán kính r; bên trái là đĩa tô theo sai số của tổng riêng S_N, bên phải là sai số lớn nhất theo N."
  path="interactives/chapter01/topology_sphere.html?tab=uniform"
  height="660px"
%}

## Bài tập

1. Chứng minh $$f_n(z)=\dfrac{z}{n}$$ hội tụ đều trên mọi tập bị chặn nhưng không đều trên $$\mathbb{C}$$.
2. Chuỗi $$\sum_{n\ge0}\dfrac{z^n}{n!}$$ có hội tụ đều trên $$\mathbb{C}$$ không? Trên từng compact?
3. Với $$\lvert z\rvert\le r<1$$, chứng minh $$\Big\lvert\dfrac{1}{1-z}-\sum_{n=0}^{N}z^n\Big\rvert\le\dfrac{r^{N+1}}{1-r}$$. Cần bao nhiêu số hạng để sai số nhỏ hơn $$10^{-6}$$ trên $$\lvert z\rvert\le0{,}9$$?
4. Chứng minh $$\sum_{n\ge1}\dfrac{1}{n^2+z}$$ hội tụ đều trên từng compact của $$\mathbb{C}\setminus\{-1,-4,-9,\dots\}$$.
5. Cho $$f_n\to f$$ đều trên $$S$$ và mọi $$f_n$$ bị chặn. Chứng minh $$f$$ bị chặn và dãy $$(f_n)$$ bị chặn đều.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. Trên $$\lvert z\rvert\le R$$: $$\lvert z/n\rvert\le R/n\to0$$. Trên $$\mathbb{C}$$: $$\sup\lvert z/n\rvert=\infty$$.
2. Không đều trên $$\mathbb{C}$$: phần dư thứ $$N$$ tại $$z=x>0$$ lớn hơn $$x^{N+1}/(N+1)!$$, không bị chặn theo $$x$$. Đều trên $$\overline{D}(0,R)$$ với $$M_n=R^n/n!$$, nên đều trên từng compact.
3. Phần dư là $$\dfrac{z^{N+1}}{1-z}$$ và $$\lvert1-z\rvert\ge1-r$$. Với $$r=0{,}9$$: cần $$0{,}9^{N+1}/0{,}1<10^{-6}$$, tức $$N+1>\dfrac{\ln10^{-7}}{\ln0{,}9}\approx152{,}98$$, nên $$N\ge152$$ (tức $$153$$ số hạng $$z^0,\dots,z^{152}$$).
4. Cho $$K$$ compact trong tập đó, $$K\subset\overline{D}(0,R)$$. Với $$n^2\ge2R$$: $$\lvert n^2+z\rvert\ge n^2-R\ge n^2/2$$, nên $$M_n=2/n^2$$. Hữu hạn số hạng đầu liên tục trên $$K$$ (mẫu khác $$0$$), không ảnh hưởng tính hội tụ đều.
5. Chọn $$N$$ với $$\lVert f_n-f\rVert_S<1$$ khi $$n\ge N$$. Khi đó $$\lvert f\rvert\le\lVert f_N\rVert_S+1$$, và $$\lVert f_n\rVert_S\le\lVert f\rVert_S+1$$ với $$n\ge N$$; hữu hạn hàm còn lại bị chặn.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Hội tụ đều: $$\sup_S\lvert f_n-f\rvert\to0$$. Giới hạn đều của hàm liên tục là liên tục, và tích phân trên đoạn đổi chỗ được với giới hạn đều.
- Tiêu chuẩn Weierstrass M: $$\lvert f_n\rvert\le M_n$$, $$\sum M_n<\infty$$ kéo theo hội tụ tuyệt đối và đều.
- Trên tập mở, kiểu hội tụ cần dùng là hội tụ đều trên từng compact, tương đương với hội tụ đều trên một đĩa quanh mỗi điểm.

</div>

Bài sau thêm điểm vô cực vào mặt phẳng và dựng mặt cầu Riemann.
