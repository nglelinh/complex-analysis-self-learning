---
layout: post
title: "Định lý Morera và giới hạn đều"
chapter: '05'
order: 4
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Hàm liên tục có tích phân trên mọi tam giác bằng 0 là hàm chỉnh hình; giới hạn đều trên các tập compact của hàm chỉnh hình là hàm chỉnh hình và đạo hàm cũng hội tụ (Weierstrass); hàm định nghĩa bằng chuỗi và bằng tích phân phụ thuộc tham số."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- chứng minh và dùng định lý Morera để kiểm một hàm là chỉnh hình mà không cần tính đạo hàm;
- chứng minh giới hạn đều trên compact của dãy hàm chỉnh hình là chỉnh hình, và đạo hàm hội tụ theo;
- chứng minh hàm cho bởi chuỗi (như hàm zeta) hoặc bởi tích phân phụ thuộc tham số là chỉnh hình.

</div>

Cho đến giờ, để biết một hàm là chỉnh hình ta phải tính đạo hàm của nó. Nhưng nhiều hàm quan trọng được cho bằng giới hạn, bằng chuỗi hay bằng tích phân, và đạo hàm của chúng không tính trực tiếp được. Định lý Morera là chiều ngược của định lý Goursat: nó cho phép kiểm tính chỉnh hình bằng tích phân, mà tích phân thì đi qua giới hạn đều dễ dàng.

## Định lý Morera

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Morera).** Cho $$f$$ liên tục trên tập mở $$\Omega$$. Nếu $$\oint_{\partial T}f(z)\,dz=0$$ với mọi tam giác $$T\subset\Omega$$ thì $$f$$ chỉnh hình trên $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
Tính chỉnh hình là tính chất địa phương, nên chỉ cần xét $$f$$ trên một đĩa $$D=D(c,r)\subset\Omega$$. Đặt $$F(z)=\int_{[c,z]}f(w)\,dw$$ với $$z\in D$$. Như trong chứng minh Định lý 1 của bài 04-04 (chỉ dùng giả thiết tích phân trên tam giác bằng $$0$$ và tính liên tục của $$f$$), $$F$$ chỉnh hình trên $$D$$ và $$F'=f$$. Theo Định lý 1 của bài 05-02, đạo hàm của một hàm chỉnh hình là hàm chỉnh hình. Vậy $$f=F'$$ chỉnh hình trên $$D$$.
</div>

Kết hợp với Goursat: một hàm liên tục trên $$\Omega$$ là chỉnh hình khi và chỉ khi tích phân của nó trên mọi tam giác trong $$\Omega$$ bằng $$0$$. Giả thiết liên tục là cần: hàm $$f(z)=1/z^2$$ trên $$\mathbb{C}\setminus\{0\}$$, gán thêm $$f(0)=0$$, có tích phân bằng $$0$$ trên mọi tam giác mà biên không đi qua gốc (vì $$-1/z$$ là nguyên hàm trên $$\mathbb{C}\setminus\{0\}$$), nhưng không liên tục tại $$0$$, nên không chỉnh hình ở đó.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (hàm liên tục, chỉnh hình ngoài một đường thẳng).** Cho $$f$$ liên tục trên $$\Omega$$ và chỉnh hình trên $$\Omega\setminus L$$, với $$L$$ là một đường thẳng. Khi đó $$f$$ chỉnh hình trên $$\Omega$$. Lý do: với tam giác $$T$$ cắt $$L$$, chia $$T$$ thành các tam giác và tứ giác có một cạnh nằm trên $$L$$; dịch cạnh đó ra khỏi $$L$$ một khoảng $$\varepsilon$$, tích phân trên phần dịch bằng $$0$$ theo Goursat, và khi $$\varepsilon\to0$$ các tích phân hội tụ nhờ tính liên tục đều của $$f$$ trên $$T$$. Morera kết thúc. Kết quả này là bước chính của nguyên lý phản xạ Schwarz (bài 11-04).
</div>

## Giới hạn đều của hàm chỉnh hình

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hội tụ đều trên compact).** Dãy $$f_n$$ *hội tụ đều trên compact* về $$f$$ trong $$\Omega$$ nếu $$f_n\to f$$ đều trên mỗi tập compact $$K\subset\Omega$$. Tương đương: mỗi điểm của $$\Omega$$ có một đĩa đóng chứa trong $$\Omega$$ mà trên đó hội tụ đều.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Weierstrass).** Cho $$f_n$$ chỉnh hình trên $$\Omega$$ và $$f_n\to f$$ đều trên compact trong $$\Omega$$. Khi đó $$f$$ chỉnh hình trên $$\Omega$$, và với mọi $$k\ge1$$, $$f_n^{(k)}\to f^{(k)}$$ đều trên compact trong $$\Omega$$.
</div>

*Ý tưởng chứng minh.* Tích phân trên tam giác đi qua giới hạn đều, nên $$f$$ thoả Morera. Với đạo hàm, công thức Cauchy biểu diễn $$f_n^{(k)}$$ qua giá trị của $$f_n$$ trên một đường tròn, nên hội tụ đều của $$f_n$$ trên đường tròn kéo theo hội tụ đều của $$f_n^{(k)}$$ bên trong.

<div class="textbook-proof" markdown="1">
$$f$$ liên tục, là giới hạn đều của hàm liên tục trên mỗi đĩa đóng (bài 01-04). Với tam giác $$T\subset\Omega$$, $$\partial T$$ compact nên $$\oint_{\partial T}f=\lim_n\oint_{\partial T}f_n=0$$ (Hệ quả 4 của bài 04-01 và Goursat). Theo Định lý 1, $$f$$ chỉnh hình.

Cho $$\overline{D}(a,2r)\subset\Omega$$. Với $$z\in\overline{D}(a,r)$$ và $$w\in C(a,2r)$$: $$\lvert w-z\rvert\ge r$$. Định lý 1 của bài 05-02 cho

$$
\big\lvert f_n^{(k)}(z)-f^{(k)}(z)\big\rvert=\Big\lvert\frac{k!}{2\pi i}\oint_{C(a,2r)}\frac{f_n(w)-f(w)}{(w-z)^{k+1}}\,dw\Big\rvert\le\frac{k!\,2r}{r^{k+1}}\max_{C(a,2r)}\lvert f_n-f\rvert\longrightarrow0
$$

đều theo $$z\in\overline{D}(a,r)$$. Mỗi tập compact được phủ bởi hữu hạn đĩa $$D(a,r)$$ như vậy.
</div>

**Phản ví dụ 1: giải tích thực không có định lý này.** Theo định lý xấp xỉ Weierstrass, có dãy đa thức hội tụ đều về $$\lvert x\rvert$$ trên $$[-1,1]$$, nhưng giới hạn không khả vi tại $$0$$. Trên $$\mathbb{C}$$, điều đó không thể: không có dãy đa thức nào hội tụ đều về $$\bar z$$ trên $$\overline{\mathbb{D}}$$, vì giới hạn sẽ phải chỉnh hình trên $$\mathbb{D}$$.

**Phản ví dụ 2: cần "trên compact".** $$f_n(z)=z^n/n$$ hội tụ đều về $$0$$ trên cả $$\mathbb{D}$$, nhưng $$f_n'(z)=z^{n-1}$$ không hội tụ đều trên $$\mathbb{D}$$ (vì $$\sup_{\mathbb{D}}\lvert z^{n-1}\rvert=1$$). Trên mỗi đĩa đóng $$\overline{D}(0,\rho)$$, $$\rho<1$$, thì $$\lvert f_n'\rvert\le\rho^{n-1}\to0$$, đúng như Định lý 2.

## Hàm cho bởi chuỗi và bởi tích phân

<div class="textbook-theorem" markdown="1">
**Hệ quả 3.** Nếu $$f_n$$ chỉnh hình trên $$\Omega$$ và $$\sum f_n$$ hội tụ đều trên compact, thì tổng $$F=\sum f_n$$ chỉnh hình và $$F^{(k)}=\sum f_n^{(k)}$$ (đạo hàm từng số hạng).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (hàm zeta).** Với $$\operatorname{Re} s\ge\sigma>1$$: $$\lvert n^{-s}\rvert=n^{-\operatorname{Re} s}\le n^{-\sigma}$$ và $$\sum n^{-\sigma}<\infty$$. Theo tiêu chuẩn Weierstrass, $$\zeta(s)=\sum_{n\ge1}n^{-s}$$ hội tụ đều trên mỗi nửa mặt phẳng $$\operatorname{Re} s\ge\sigma$$, nên chỉnh hình trên $$\operatorname{Re} s>1$$, với

$$
\zeta'(s)=-\sum_{n=2}^\infty\frac{\ln n}{n^s} .
$$

Tính số: $$\zeta(2)=\frac{\pi^2}{6}\approx1{,}644934$$ và $$\zeta'(2)\approx-0{,}937548$$. Chương 13 thác triển $$\zeta$$ ra cả mặt phẳng trừ $$s=1$$.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 4 (Tích phân phụ thuộc tham số).** Cho $$\varphi(z,t)$$ liên tục trên $$\Omega\times[\alpha,\beta]$$ và chỉnh hình theo $$z$$ với mỗi $$t$$. Khi đó $$F(z)=\int_\alpha^\beta\varphi(z,t)\,dt$$ chỉnh hình trên $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
$$F$$ liên tục (liên tục đều trên $$\overline{D}\times[\alpha,\beta]$$ với mỗi đĩa đóng $$\overline{D}\subset\Omega$$). Với tam giác $$T$$ trong một đĩa đóng $$\overline{D}\subset\Omega$$, đổi thứ tự tích phân (hàm liên tục trên tập compact): $$\oint_{\partial T}F\,dz=\int_\alpha^\beta\Big(\oint_{\partial T}\varphi(z,t)\,dz\Big)dt=0$$ theo Goursat. Morera kết thúc. Áp dụng cho các đĩa, ta được $$F$$ chỉnh hình trên $$\Omega$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $$F(z)=\int_0^1e^{zt}\,dt$$ là hàm nguyên theo Hệ quả 4. Tính trực tiếp: $$F(z)=\frac{e^z-1}{z}$$ khi $$z\ne0$$ và $$F(0)=1$$. Ta được một chứng minh rằng điểm kỳ dị của $$\frac{e^z-1}z$$ tại $$0$$ là bỏ được, và $$F'(0)=\int_0^1t\,dt=\frac12$$, khớp với khai triển $$\frac{e^z-1}{z}=1+\frac z2+\frac{z^2}6+\cdots$$.
</div>

## Minh hoạ

Thẻ "Chuỗi Taylor" ở bài 05-02 cũng minh hoạ Định lý 2: các tổng riêng $$S_N$$ là đa thức, hội tụ đều trên mỗi đĩa đóng nhỏ hơn đĩa hội tụ, và vùng sai số nhỏ lấp dần đĩa đó, nhưng không bao giờ vượt qua đường tròn hội tụ.

{% include interactive-frame.html
  title="Chuỗi Taylor"
  description="Tổng riêng S_N hội tụ đều trên các đĩa đóng nằm trong đĩa hội tụ."
  path="interactives/chapter05/cauchy.html?tab=taylor"
  height="660px"
%}

## Bài tập

1. Cho $$f$$ liên tục trên $$\mathbb{C}$$ và chỉnh hình trên $$\mathbb{C}\setminus\mathbb{R}$$. Chứng minh $$f$$ nguyên.
2. Có dãy đa thức $$p_n$$ nào hội tụ đều về $$1/z$$ trên đường tròn $$C(0,1)$$ không?
3. Chứng minh $$F(z)=\sum_{n\ge1}\dfrac{z^n}{n^2}$$ hội tụ đều trên $$\overline{\mathbb{D}}$$, chỉnh hình trên $$\mathbb{D}$$, nhưng $$F'$$ không bị chặn trên $$\mathbb{D}$$.
4. Chứng minh $$G(z)=\sum_{n\in\mathbb{Z}}\dfrac{1}{(z-n)^2}$$ chỉnh hình trên $$\mathbb{C}\setminus\mathbb{Z}$$. Biết $$G(z)=\dfrac{\pi^2}{\sin^2\pi z}$$ (bài 13-03), tính $$\sum_{n\in\mathbb{Z}}\frac{1}{(2n-1)^2}$$.
5. Chứng minh $$\Gamma(z)=\int_0^\infty t^{z-1}e^{-t}\,dt$$ chỉnh hình trên $$\operatorname{Re} z>0$$. (Gợi ý: $$\Gamma=\lim_n\int_{1/n}^nt^{z-1}e^{-t}dt$$, đều trên các dải $$a\le\operatorname{Re} z\le b$$ với $$0<a<b$$.)
6. Cho $$f_n(z)=\big(1+\frac zn\big)^n$$. Biết $$f_n\to e^z$$ đều trên compact, suy ra $$\big(1+\frac zn\big)^{n-1}\to e^z$$ đều trên compact.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. Ví dụ 1 với $$L=\mathbb{R}$$.
2. Không. Nếu có, $$\oint_{C(0,1)}p_n\,dz=0$$ sẽ hội tụ về $$\oint_{C(0,1)}\frac{dz}z=2\pi i$$.
3. $$\lvert z^n/n^2\rvert\le1/n^2$$ trên $$\overline{\mathbb{D}}$$. Trên $$\mathbb{D}$$: $$F'(z)=\sum_{n\ge1}\frac{z^{n-1}}n=-\frac{\operatorname{Log}(1-z)}{z}$$, và $$F'(x)\to+\infty$$ khi $$x\to1^-$$.
4. Trên một đĩa đóng $$\overline{D}(a,r)$$ không chứa số nguyên, với $$\lvert n\rvert$$ lớn $$\lvert z-n\rvert\ge\lvert n\rvert/2$$, nên chuỗi bị trội bởi $$\sum4/n^2$$. Tại $$z=\frac12$$: $$\sum_n\frac1{(\frac12-n)^2}=4\sum_n\frac1{(2n-1)^2}=\pi^2$$, nên tổng bằng $$\frac{\pi^2}4$$ (tổng trên mọi $$n\in\mathbb{Z}$$; tổng trên $$n\ge1$$ là $$\frac{\pi^2}8$$).
5. Mỗi $$\int_{1/n}^n$$ là hàm nguyên theo Hệ quả 4. Với $$a\le\operatorname{Re} z\le b$$: $$\lvert t^{z-1}e^{-t}\rvert\le t^{a-1}e^{-t}$$ khi $$t\le1$$ và $$\le t^{b-1}e^{-t}$$ khi $$t\ge1$$, cả hai khả tích, nên phần đuôi tiến về $$0$$ đều. Áp dụng Định lý 2.
6. $$f_n'(z)=\big(1+\frac zn\big)^{n-1}$$, và Định lý 2 cho $$f_n'\to(e^z)'=e^z$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Morera:** hàm liên tục có tích phân trên mọi tam giác bằng $$0$$ là chỉnh hình.
- **Weierstrass:** giới hạn đều trên compact của hàm chỉnh hình là chỉnh hình; mọi đạo hàm hội tụ theo.
- Chuỗi hàm chỉnh hình hội tụ đều trên compact được đạo hàm từng số hạng; tích phân phụ thuộc tham số của hàm chỉnh hình là chỉnh hình.
- Trên $$\mathbb{R}$$, giới hạn đều của đa thức có thể không khả vi; trên $$\mathbb{C}$$ thì không.

</div>
