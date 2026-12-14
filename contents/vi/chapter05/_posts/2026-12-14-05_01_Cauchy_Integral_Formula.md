---
layout: post
title: "Công thức tích phân Cauchy"
chapter: '05'
order: 1
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Giá trị của hàm chỉnh hình bên trong một đường tròn được tính từ giá trị trên đường tròn; tính chất giá trị trung bình; công thức cho đạo hàm; chứng minh dạng chu trình của định lý Cauchy theo Dixon."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phát biểu và chứng minh công thức tích phân Cauchy cho đĩa;
- dùng công thức để tính tích phân đường của các hàm dạng $$f(z)/(z-a)$$;
- viết giá trị tại tâm đường tròn thành trung bình của giá trị trên đường tròn;
- chứng minh dạng chu trình của định lý Cauchy (bài 04-06) bằng lập luận của Dixon.

</div>

Bài 04-04 cho biết tích phân của hàm chỉnh hình trên một đường khép kín trong đĩa bằng $$0$$. Bài này hỏi tiếp: nếu chia $$f(w)$$ cho $$w-z$$, tức cố ý tạo ra một điểm kỳ dị tại $$z$$, thì tích phân bằng bao nhiêu? Câu trả lời là $$2\pi i\,f(z)$$. Hệ quả là giá trị của $$f$$ ở mọi điểm bên trong đường tròn được quyết định bởi giá trị trên đường tròn đó. Giải tích thực không có điều gì tương tự: một hàm khả vi trên $$\mathbb{R}$$ có thể thay đổi tuỳ ý bên trong một đoạn mà không đổi giá trị ở hai đầu mút.

## Công thức cho đĩa

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Công thức tích phân Cauchy cho đĩa).** Cho $$f$$ chỉnh hình trên tập mở $$\Omega$$ chứa đĩa đóng $$\overline{D}(a,r)$$. Với mọi $$z\in D(a,r)$$:

$$
f(z)=\frac{1}{2\pi i}\oint_{C(a,r)}\frac{f(w)}{w-z}\,dw .
$$

</div>

*Ý tưởng chứng minh.* Hàm thương sai phân $$\frac{f(w)-f(z)}{w-z}$$ liên tục tại $$w=z$$ (giá trị ở đó là $$f'(z)$$) và chỉnh hình ở mọi điểm khác, nên tích phân của nó bằng $$0$$ theo bài 04-04. Phần còn lại là $$f(z)\oint\frac{dw}{w-z}=2\pi i\,f(z)$$, dùng chỉ số ở bài 04-05.

<div class="textbook-proof" markdown="1">
Vì $$\overline{D}(a,r)$$ compact và nằm trong $$\Omega$$, có $$r'>r$$ với $$D(a,r')\subset\Omega$$. Cố định $$z\in D(a,r)$$ và đặt

$$
g(w)=\begin{cases}\dfrac{f(w)-f(z)}{w-z}, & w\ne z,\\[2mm] f'(z), & w=z.\end{cases}
$$

$$g$$ liên tục trên $$D(a,r')$$ (tại $$w=z$$ đây chính là định nghĩa của $$f'(z)$$) và chỉnh hình trên $$D(a,r')\setminus\{z\}$$. Đĩa là miền hình sao, nên Định lý 2 của bài 04-04 (bản có một điểm ngoại lệ) cho $$\oint_{C(a,r)}g(w)\,dw=0$$. Do đó

$$
\oint_{C(a,r)}\frac{f(w)}{w-z}\,dw=f(z)\oint_{C(a,r)}\frac{dw}{w-z}=f(z)\cdot2\pi i\,n\big(C(a,r),z\big)=2\pi i\,f(z),
$$

vì $$z$$ nằm trong đường tròn nên $$n(C(a,r),z)=n(C(a,r),a)=1$$ (Định lý 2 của bài 04-05).
</div>

Nếu $$z$$ nằm ngoài đĩa đóng thì $$w\mapsto f(w)/(w-z)$$ chỉnh hình trên một đĩa lớn hơn một chút không chứa $$z$$, và tích phân bằng $$0$$. Gộp lại: tích phân bằng $$2\pi i\,n(C(a,r),z)f(z)$$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $$\displaystyle\oint_{C(0,2)}\frac{e^z}{z-1}\,dz=2\pi i\,e^1\approx17{,}0795\,i$$. Ở đây $$f(z)=e^z$$, điểm $$1$$ nằm trong $$C(0,2)$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tính $$\oint_{C(i,1)}\frac{dz}{z^2+1}$$. Viết $$\frac{1}{z^2+1}=\frac{1/(z+i)}{z-i}$$. Hàm $$f(z)=\frac1{z+i}$$ chỉnh hình trên $$D(i,\tfrac32)$$, vì $$-i$$ cách $$i$$ một khoảng $$2$$. Định lý 1 cho

$$
\oint_{C(i,1)}\frac{dz}{z^2+1}=2\pi i\cdot\frac{1}{2i}=\pi .
$$

Với đường tròn lớn $$C(0,2)$$ chứa cả $$\pm i$$, tách $$\frac1{z^2+1}=\frac1{2i}\Big(\frac1{z-i}-\frac1{z+i}\Big)$$ và được $$\frac{2\pi i}{2i}(1-1)=0$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Tính $$\oint_{C(0,3)}\frac{e^z}{z(z-2)}\,dz$$. Tách $$\frac1{z(z-2)}=\frac12\Big(\frac1{z-2}-\frac1z\Big)$$ rồi áp dụng Định lý 1 cho từng số hạng:

$$
\oint_{C(0,3)}\frac{e^z}{z(z-2)}\,dz=\frac12\Big(2\pi i\,e^2-2\pi i\,e^0\Big)=\pi i\,(e^2-1)\approx20{,}0718\,i .
$$

</div>

**Phản ví dụ: cần tính chỉnh hình.** Lấy $$f(z)=\bar z$$, $$z=\tfrac12$$, $$r=1$$. Trên $$C(0,1)$$ ta có $$\bar w=1/w$$, nên

$$
\frac1{2\pi i}\oint_{C(0,1)}\frac{\bar w}{w-\frac12}\,dw=\frac1{2\pi i}\oint_{C(0,1)}\frac{dw}{w\,(w-\frac12)}=\frac1{2\pi i}\cdot2\pi i\,(-2+2)=0\ne\tfrac12=f(\tfrac12).
$$

Hàm $$\bar z$$ liên tục, thậm chí trơn theo nghĩa thực, nhưng không thoả Cauchy–Riemann, và công thức sai.

## Giá trị trung bình

Đặt $$w=a+re^{i\theta}$$, $$dw=ire^{i\theta}d\theta$$ trong Định lý 1 với $$z=a$$:

<div class="textbook-theorem" markdown="1">
**Hệ quả 2 (Tính chất giá trị trung bình).** Nếu $$f$$ chỉnh hình trên một tập mở chứa $$\overline{D}(a,r)$$ thì

$$
f(a)=\frac{1}{2\pi}\int_0^{2\pi}f\big(a+re^{i\theta}\big)\,d\theta .
$$

Lấy phần thực: hàm điều hoà $$u=\operatorname{Re} f$$ cũng có tính chất này.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Với $$f(z)=e^z$$, $$a=0$$, $$r=1$$: $$e^{e^{i\theta}}=e^{\cos\theta}\big(\cos(\sin\theta)+i\sin(\sin\theta)\big)$$. Hệ quả 2 cho

$$
\int_0^{2\pi}e^{\cos\theta}\cos(\sin\theta)\,d\theta=2\pi,\qquad \int_0^{2\pi}e^{\cos\theta}\sin(\sin\theta)\,d\theta=0 .
$$

Tích phân thực thứ nhất không có nguyên hàm sơ cấp, nhưng tính số cho $$6{,}283185\ldots=2\pi$$.
</div>

## Công thức cho đạo hàm

Ta đạo hàm hai vế của Định lý 1 theo $$z$$, đưa đạo hàm vào trong dấu tích phân. Bổ đề sau chứng minh việc đó hợp lệ.

<div class="textbook-lemma" markdown="1">
**Bổ đề 3.** Cho $$\gamma$$ là đường đi, $$\varphi$$ liên tục trên $$\gamma^*$$, và với $$m\ge1$$ đặt

$$
\Phi_m(z)=\oint_\gamma\frac{\varphi(w)}{(w-z)^m}\,dw,\qquad z\notin\gamma^* .
$$

Khi đó $$\Phi_m$$ chỉnh hình trên $$\mathbb{C}\setminus\gamma^*$$ và $$\Phi_m'=m\,\Phi_{m+1}$$.
</div>

<div class="textbook-proof" markdown="1">
Cố định $$z_0\notin\gamma^*$$, đặt $$\delta=\operatorname{dist}(z_0,\gamma^*)>0$$ và xét $$\lvert z-z_0\rvert<\delta/2$$. Với $$w\in\gamma^*$$, đặt $$A=w-z$$, $$B=w-z_0$$; khi đó $$\lvert A\rvert>\delta/2$$, $$\lvert B\rvert\ge\delta$$ và $$B-A=z-z_0$$. Đẳng thức $$A^{-m}-B^{-m}=(B-A)\sum_{k=1}^{m}A^{-k}B^{-(m+1-k)}$$ cho

$$
\frac{\Phi_m(z)-\Phi_m(z_0)}{z-z_0}=\oint_\gamma\varphi(w)\sum_{k=1}^{m}(w-z)^{-k}(w-z_0)^{-(m+1-k)}\,dw .
$$

Khi $$z\to z_0$$, mỗi số hạng $$(w-z)^{-k}$$ tiến về $$(w-z_0)^{-k}$$ đều theo $$w\in\gamma^*$$, vì $$\lvert(w-z)^{-k}-(w-z_0)^{-k}\rvert\le\lvert z-z_0\rvert\,k\,(2/\delta)^{k+1}$$ (cùng đẳng thức trên). Theo Hệ quả 4 của bài 04-01 (giới hạn đều đi qua tích phân), vế phải tiến về $$\oint_\gamma\varphi(w)\,m\,(w-z_0)^{-m-1}\,dw=m\,\Phi_{m+1}(z_0)$$.
</div>

Áp dụng Bổ đề 3 với $$\varphi=f/(2\pi i)$$ trên $$C(a,r)$$:

<div class="textbook-theorem" markdown="1">
**Hệ quả 4.** Với $$f$$ và $$a,r$$ như Định lý 1, trên $$D(a,r)$$ ta có

$$
f'(z)=\frac{1}{2\pi i}\oint_{C(a,r)}\frac{f(w)}{(w-z)^2}\,dw,
$$

và $$f'$$ lại chỉnh hình trên $$D(a,r)$$. Vì mọi điểm của $$\Omega$$ là tâm một đĩa như vậy, đạo hàm của một hàm chỉnh hình là hàm chỉnh hình, đặc biệt là liên tục.
</div>

Lặp lại ta được đạo hàm mọi cấp; bài 05-02 khai thác điều này. Ở đây ta chỉ cần Hệ quả 4 để chứng minh dạng chu trình.

## Chứng minh dạng chu trình của định lý Cauchy

Nhắc lại Định lý 4 của bài 04-06.

<div class="textbook-theorem" markdown="1">
**Định lý 5 (Cauchy, dạng chu trình).** Cho $$\Omega$$ mở và $$\Gamma$$ là chu trình trong $$\Omega$$ với $$n(\Gamma,a)=0$$ cho mọi $$a\notin\Omega$$. Với mọi $$f$$ chỉnh hình trên $$\Omega$$ và mọi $$z\in\Omega\setminus\Gamma^*$$:

$$
n(\Gamma,z)\,f(z)=\frac{1}{2\pi i}\oint_\Gamma\frac{f(w)}{w-z}\,dw,\qquad \oint_\Gamma f(w)\,dw=0 .
$$

</div>

*Ý tưởng chứng minh (J. D. Dixon, 1971).* Gộp hai vế thành một hàm $$h(z)$$ trên $$\Omega$$, cần chứng minh $$h\equiv0$$. Ngoài $$\Omega$$, tại những điểm có chỉ số bằng $$0$$, vế phải vẫn có nghĩa, và hai định nghĩa khớp nhau trên phần chung. Ta được một hàm nguyên tiến về $$0$$ ở vô cực, nên nó bằng $$0$$. Bước cuối là định lý Liouville (bài 05-03), ở đây chứng minh trực tiếp.

<div class="textbook-proof" markdown="1">
**Bước 1: hàm hai biến.** Đặt $$g(z,w)=\frac{f(w)-f(z)}{w-z}$$ khi $$w\ne z$$ và $$g(z,z)=f'(z)$$. Hàm $$g$$ liên tục trên $$\Omega\times\Omega$$: ngoài đường chéo thì hiển nhiên; gần một điểm $$(z_0,z_0)$$, với $$z,w$$ trong một đĩa $$D(z_0,\delta)\subset\Omega$$, $$f$$ là nguyên hàm của $$f'$$ dọc đoạn $$[z,w]$$ nên

$$
g(z,w)-f'(z_0)=\int_0^1\Big(f'\big(z+t(w-z)\big)-f'(z_0)\Big)\,dt,
$$

nhỏ tuỳ ý khi $$z,w$$ gần $$z_0$$, vì $$f'$$ liên tục (Hệ quả 4).

**Bước 2: $$h$$ chỉnh hình.** Đặt $$h(z)=\frac1{2\pi i}\oint_\Gamma g(z,w)\,dw$$ với $$z\in\Omega$$. Do $$g$$ liên tục đều trên tập compact $$\overline{D}\times\Gamma^*$$ với mỗi đĩa đóng $$\overline{D}\subset\Omega$$, $$h$$ liên tục. Lấy một tam giác $$T$$ nằm trong một đĩa $$D\subset\Omega$$. Với mỗi $$w$$ cố định, $$z\mapsto g(z,w)$$ liên tục trên $$\Omega$$ và chỉnh hình trừ tại $$z=w$$, nên $$\oint_{\partial T}g(z,w)\,dz=0$$ (Định lý 3 của bài 04-03). Đổi thứ tự hai tích phân (hàm dưới dấu tích phân liên tục trên tích hai đoạn tham số):

$$
\oint_{\partial T}h(z)\,dz=\frac1{2\pi i}\oint_\Gamma\Big(\oint_{\partial T}g(z,w)\,dz\Big)dw=0 .
$$

Như trong chứng minh Định lý 1 của bài 04-04, $$H(z)=\int_{[c,z]}h$$ ($$c$$ là tâm của $$D$$) là một nguyên hàm của $$h$$ trên $$D$$. $$H$$ chỉnh hình, nên theo Hệ quả 4, $$h=H'$$ chỉnh hình trên $$D$$. Vậy $$h$$ chỉnh hình trên $$\Omega$$. (Lập luận này chính là định lý Morera, bài 05-04.)

**Bước 3: thác triển ra toàn mặt phẳng.** Đặt $$\Omega_1=\{z\in\mathbb{C}\setminus\Gamma^*:n(\Gamma,z)=0\}$$. Đây là tập mở (chỉ số hằng trên từng thành phần liên thông của $$\mathbb{C}\setminus\Gamma^*$$), và theo giả thiết $$\mathbb{C}\setminus\Omega\subset\Omega_1$$, nên $$\Omega\cup\Omega_1=\mathbb{C}$$. Trên $$\Omega_1$$ đặt $$h_1(z)=\frac1{2\pi i}\oint_\Gamma\frac{f(w)}{w-z}\,dw$$, chỉnh hình theo Bổ đề 3. Với $$z\in\Omega\cap\Omega_1$$,

$$
h(z)=\frac1{2\pi i}\oint_\Gamma\frac{f(w)}{w-z}\,dw-f(z)\,n(\Gamma,z)=h_1(z).
$$

Vậy hàm $$\phi$$ bằng $$h$$ trên $$\Omega$$ và bằng $$h_1$$ trên $$\Omega_1$$ là một hàm nguyên.

**Bước 4: $$\phi\equiv0$$.** Chọn $$R$$ với $$\Gamma^*\subset D(0,R)$$. Tập $$\{\lvert z\rvert>R\}$$ nằm trong thành phần không bị chặn của $$\mathbb{C}\setminus\Gamma^*$$, nơi chỉ số bằng $$0$$, nên ở đó $$\phi=h_1$$ và

$$
\lvert\phi(z)\rvert\le\frac{L(\Gamma)\,\max_{\Gamma^*}\lvert f\rvert}{2\pi\,(\lvert z\rvert-R)}\longrightarrow0\quad(\lvert z\rvert\to\infty).
$$

Do đó $$\phi$$ bị chặn trên $$\mathbb{C}$$, chẳng hạn $$\lvert\phi\rvert\le M$$. Với mọi $$a$$ và mọi $$\rho>0$$, Hệ quả 4 trên $$C(a,\rho)$$ cho $$\lvert\phi'(a)\rvert\le\frac1{2\pi}\cdot\frac{M}{\rho^2}\cdot2\pi\rho=\frac M\rho$$. Cho $$\rho\to\infty$$: $$\phi'\equiv0$$, nên $$\phi$$ là hằng, và hằng đó bằng giới hạn $$0$$ ở vô cực.

**Kết luận.** Với $$z\in\Omega\setminus\Gamma^*$$: $$0=h(z)=\frac1{2\pi i}\oint_\Gamma\frac{f(w)}{w-z}dw-n(\Gamma,z)f(z)$$, đó là công thức thứ nhất. Áp dụng nó cho hàm chỉnh hình $$w\mapsto(w-z)f(w)$$ (với một $$z\in\Omega\setminus\Gamma^*$$ bất kỳ) được $$n(\Gamma,z)\cdot0=\frac1{2\pi i}\oint_\Gamma f(w)\,dw$$, đó là công thức thứ hai.
</div>

Bài 04-06 chỉ dùng phát biểu của Định lý 5; từ đây phát biểu đó đã có chứng minh đầy đủ. Lưu ý chứng minh không cần biết đường cong $$\Gamma$$ "bao" miền nào, chỉ cần tính chỉ số, và không dùng định lý đường cong Jordan.

<div class="textbook-example" markdown="1">
**Ví dụ 5.** Cho $$\Gamma=C(0,2)+C(0,1)$$ (đi hai đường tròn, cùng chiều dương) và $$z=\tfrac12$$. Ta có $$n(\Gamma,\tfrac12)=2$$. Với $$f(w)=e^w$$ chỉnh hình trên $$\mathbb{C}$$, Định lý 5 cho

$$
\oint_\Gamma\frac{e^w}{w-\frac12}\,dw=2\pi i\cdot2\,e^{1/2}=4\pi i\sqrt e\approx20{,}7184\,i .
$$

</div>

## Minh hoạ

Thẻ "Công thức Cauchy" cho một điểm sáng chạy quanh đường tròn $$C(a,r)$$ và cộng dồn tích phân $$\frac1{2\pi i}\oint\frac{f(w)}{w-z_0}\,dw$$. Kéo $$z_0$$ ra ngoài đường tròn để thấy giá trị nhảy về $$0$$.

{% include interactive-frame.html
  title="Công thức Cauchy"
  description="Điểm sáng chạy quanh đường tròn; tổng cộng dồn tiến về f(z₀) khi z₀ ở trong, về 0 khi z₀ ở ngoài."
  path="interactives/chapter05/cauchy.html?tab=formula"
  height="660px"
%}

## Bài tập

1. Tính $$\oint_{C(0,2)}\dfrac{z^2}{z+1}\,dz$$.
2. Tính $$\oint_{C(0,1)}\dfrac{\cos z}{z}\,dz$$.
3. Tính $$\oint_{C(2,2)}\dfrac{dz}{z^2-1}$$.
4. Dùng tính chất giá trị trung bình, tính $$\int_0^{2\pi}\cos(\cos\theta)\cosh(\sin\theta)\,d\theta$$.
5. Cho $$f$$ chỉnh hình trên một tập mở chứa $$\overline{\mathbb{D}}$$ và $$\lvert f\rvert\le M$$ trên $$C(0,1)$$. Chứng minh $$\lvert f(z)\rvert\le\dfrac{M}{1-\lvert z\rvert}$$ với mọi $$z\in\mathbb{D}$$.
6. Vì sao Định lý 1 không áp dụng được cho $$f(z)=1/z$$ trên $$C(1,2)$$ tại $$z=1$$? Tính trực tiếp $$\frac1{2\pi i}\oint_{C(1,2)}\frac{dw}{w(w-1)}$$ và so với $$f(1)=1$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$f(z)=z^2$$, điểm $$-1$$ ở trong: $$2\pi i\cdot(-1)^2=2\pi i$$.
2. $$2\pi i\cos0=2\pi i$$.
3. $$C(2,2)$$ chứa $$1$$ (cách tâm $$1$$) nhưng không chứa $$-1$$ (cách tâm $$3$$). Với $$f(z)=\frac1{z+1}$$: $$2\pi i\cdot\frac12=\pi i$$.
4. $$\cos(e^{i\theta})=\cos(\cos\theta)\cosh(\sin\theta)-i\sin(\cos\theta)\sinh(\sin\theta)$$. Phần thực của Hệ quả 2 với $$f=\cos$$, $$a=0$$, $$r=1$$ cho $$2\pi\cos0=2\pi$$.
5. Với $$\lvert z\rvert<1$$ và $$\lvert w\rvert=1$$: $$\lvert w-z\rvert\ge1-\lvert z\rvert$$. Định lý 1 cho $$\lvert f(z)\rvert\le\frac1{2\pi}\cdot\frac{M}{1-\lvert z\rvert}\cdot2\pi$$.
6. $$1/z$$ không chỉnh hình tại $$0\in\overline{D}(1,2)$$. Tách $$\frac1{w(w-1)}=\frac1{w-1}-\frac1w$$; cả $$0$$ và $$1$$ ở trong $$C(1,2)$$, nên tích phân bằng $$1-1=0\ne1$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Công thức Cauchy:** $$f(z)=\frac1{2\pi i}\oint_{C(a,r)}\frac{f(w)}{w-z}\,dw$$ với $$z\in D(a,r)$$; ngoài đĩa đóng tích phân bằng $$0$$.
- Giá trị tại tâm bằng trung bình trên đường tròn.
- Đạo hàm vào trong dấu tích phân (Bổ đề 3): $$f'$$ cũng chỉnh hình.
- Dạng chu trình (Dixon): $$n(\Gamma,z)f(z)=\frac1{2\pi i}\oint_\Gamma\frac{f(w)}{w-z}dw$$ khi $$\Gamma$$ không quấn quanh điểm nào ngoài $$\Omega$$.

</div>
