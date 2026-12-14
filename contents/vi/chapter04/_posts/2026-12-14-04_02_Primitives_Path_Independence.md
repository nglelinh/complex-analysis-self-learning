---
layout: post
title: "Nguyên hàm và tính độc lập đường đi"
chapter: '04'
order: 2
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Định lý cơ bản của tích phân đường: hàm có nguyên hàm thì tích phân chỉ phụ thuộc hai đầu mút và bằng 0 trên mọi đường khép kín; điều ngược lại cũng đúng. Vì sao 1/z không có nguyên hàm trên ℂ ∖ {0}, dù có nguyên hàm Log z trên ℂ ∖ (−∞, 0]."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính tích phân đường bằng nguyên hàm, không cần tham số hoá;
- chứng minh ba điều kiện tương đương: có nguyên hàm, tích phân độc lập đường đi, tích phân trên mọi đường khép kín bằng $$0$$;
- giải thích vì sao $$1/z$$ không có nguyên hàm trên $$\mathbb{C}\setminus\{0\}$$ nhưng có nguyên hàm trên mặt phẳng bỏ một tia.

</div>

Ví dụ 2 của bài 04-01 cho thấy $$\int\bar z\,dz$$ từ $$1$$ tới $$-1$$ phụ thuộc đường đi, còn $$\int z^2\,dz$$ thì có vẻ không. Trong giải tích thực, $$\int_a^bF'(t)\,dt=F(b)-F(a)$$. Bài này chuyển công thức đó sang tích phân đường phức.

## Định lý cơ bản của tích phân đường

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Nguyên hàm).** Cho $$U\subset\mathbb{C}$$ mở và $$f:U\to\mathbb{C}$$ liên tục. Một *nguyên hàm* của $$f$$ trên $$U$$ là hàm chỉnh hình $$F:U\to\mathbb{C}$$ với $$F'=f$$ trên $$U$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $$f$$ liên tục trên $$U$$ và có nguyên hàm $$F$$ trên $$U$$, thì với mọi đường đi $$\gamma$$ trong $$U$$ từ $$z_1$$ tới $$z_2$$:

$$
\int_\gamma f(z)\,dz=F(z_2)-F(z_1).
$$

Đặc biệt $$\oint_\gamma f(z)\,dz=0$$ với mọi đường đi khép kín $$\gamma$$ trong $$U$$.
</div>

<div class="textbook-proof" markdown="1">
Trên mỗi khúc trơn $$[t_{j-1},t_j]$$, quy tắc dây chuyền (bài 02-01, áp cho hàm chỉnh hình hợp với đường cong khả vi) cho $$\dfrac{d}{dt}F(\gamma(t))=F'(\gamma(t))\gamma'(t)=f(\gamma(t))\gamma'(t)$$. Áp định lý cơ bản của giải tích cho phần thực và phần ảo:

$$
\int_{t_{j-1}}^{t_j}f(\gamma(t))\gamma'(t)\,dt=F(\gamma(t_j))-F(\gamma(t_{j-1})).
$$

Cộng theo $$j$$, các số hạng giữa triệt tiêu, còn lại $$F(\gamma(b))-F(\gamma(a))$$.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 2.** Nếu $$U$$ là miền (mở, liên thông) và $$F'=0$$ trên $$U$$ thì $$F$$ là hằng.
</div>

<div class="textbook-proof" markdown="1">
Hai điểm bất kỳ của một miền nối được bằng đường gấp khúc trong miền (bài 01-01). Theo Định lý 1 với $$f=0$$, $$F$$ có cùng giá trị tại hai điểm đó.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $$z^n$$ với $$n\ge0$$ có nguyên hàm $$\dfrac{z^{n+1}}{n+1}$$ trên $$\mathbb{C}$$; với $$n\le-2$$ cũng vậy trên $$\mathbb{C}\setminus\{0\}$$. Nên $$\int_\gamma z^3\,dz=\dfrac{(1+i)^4}{4}=-1$$ trên mọi đường từ $$0$$ tới $$1+i$$. Đây là cách khác để thấy Định lý 2 của bài 04-01 với $$n\ne-1$$.
- $$\int_\gamma e^z\,dz=e^{i\pi}-e^0=-2$$ trên mọi đường từ $$0$$ tới $$i\pi$$.
- $$\int_\gamma\cos z\,dz=\sin i=i\sinh1\approx1{,}1752i$$ trên mọi đường từ $$0$$ tới $$i$$.
- $$\displaystyle\int_\gamma\frac{dz}{z^2}=\Big[-\frac1z\Big]_1^{2i}=-\frac1{2i}+1=1+\frac i2$$ trên mọi đường từ $$1$$ tới $$2i$$ không qua $$0$$.
</div>

## Ba điều kiện tương đương

<div class="textbook-theorem" markdown="1">
**Định lý 3.** Cho $$f$$ liên tục trên miền $$U$$. Ba điều sau tương đương:

1. $$f$$ có nguyên hàm trên $$U$$;
2. $$\oint_\gamma f\,dz=0$$ với mọi đường đi khép kín $$\gamma$$ trong $$U$$;
3. $$\int_\gamma f\,dz$$ chỉ phụ thuộc điểm đầu và điểm cuối của $$\gamma$$.
</div>

*Ý tưởng chứng minh.* (1)⇒(2) là Định lý 1. (2)⇔(3) vì hai đường cùng đầu mút ghép với nhau (một đường đi ngược) thành một đường khép kín. Phần chính là (3)⇒(1): cố định $$z_0$$, đặt $$F(z)$$ là tích phân từ $$z_0$$ tới $$z$$, rồi chứng minh $$F'=f$$ bằng ước lượng $$ML$$.

<div class="textbook-proof" markdown="1">
(2)⇒(3): nếu $$\gamma_1,\gamma_2$$ cùng đi từ $$z_1$$ tới $$z_2$$ thì $$\gamma_1+\gamma_2^-$$ khép kín, nên $$0=\int_{\gamma_1}f\,dz-\int_{\gamma_2}f\,dz$$. (3)⇒(2): đường khép kín $$\gamma$$ từ $$z_1$$ về $$z_1$$ cho cùng tích phân với đường hằng, tức $$0$$.

(3)⇒(1): cố định $$z_0\in U$$, và với $$z\in U$$ đặt $$F(z)=\int_{\gamma_z}f\,dw$$, với $$\gamma_z$$ là một đường đi bất kỳ trong $$U$$ từ $$z_0$$ tới $$z$$ (tồn tại vì $$U$$ liên thông; giá trị không phụ thuộc cách chọn theo (3)). Cho $$z\in U$$, chọn $$r>0$$ với $$D(z,r)\subset U$$. Với $$0<\lvert h\rvert<r$$, ghép $$\gamma_z$$ với đoạn $$[z,z+h]$$ ta được một đường tới $$z+h$$, nên

$$
F(z+h)-F(z)=\int_{[z,z+h]}f(w)\,dw,\qquad \frac{F(z+h)-F(z)}{h}-f(z)=\frac1h\int_{[z,z+h]}\big(f(w)-f(z)\big)\,dw,
$$

vì $$\int_{[z,z+h]}dw=h$$. Theo ước lượng $$ML$$, mô-đun vế phải không quá $$\max_{w\in[z,z+h]}\lvert f(w)-f(z)\rvert$$, tiến về $$0$$ khi $$h\to0$$ do $$f$$ liên tục. Vậy $$F'(z)=f(z)$$.
</div>

## Trường hợp $$1/z$$

<div class="textbook-example" markdown="1">
**Ví dụ 2 ($$1/z$$ không có nguyên hàm trên $$\mathbb{C}\setminus\{0\}$$).** Theo Định lý 2 của bài 04-01, $$\oint_{C(0,1)}\dfrac{dz}{z}=2\pi i\ne0$$. Điều kiện (2) của Định lý 3 bị vi phạm, nên $$1/z$$ không có nguyên hàm trên $$\mathbb{C}\setminus\{0\}$$. Đây là cách chứng minh thứ hai cho kết luận đã gặp sau Định lý 3 của bài 03-03.
</div>

Trên $$\Omega_0=\mathbb{C}\setminus(-\infty,0]$$ thì $$1/z$$ có nguyên hàm $$\operatorname{Log} z$$ (Định lý 1 của bài 03-03). Vì vậy:

- Từ $$1$$ tới $$1+i$$ theo mọi đường trong $$\Omega_0$$: $$\int\dfrac{dz}{z}=\operatorname{Log}(1+i)=\ln\sqrt2+\dfrac{i\pi}4\approx0{,}3466+0{,}7854i$$.
- Từ $$-i$$ tới $$i$$ qua nửa mặt phẳng phải: $$\operatorname{Log} i-\operatorname{Log}(-i)=i\pi$$.
- Từ $$1$$ tới $$-1$$: nửa đường tròn trên cho $$i\pi$$, nửa đường tròn dưới cho $$-i\pi$$. Cả hai đường đều kết thúc tại $$-1$$, nằm trên lát cắt, nên phải dùng hai nhánh khác nhau (hay lấy giới hạn từ hai phía của lát cắt). Hiệu $$2\pi i$$ chính là tích phân trên cả đường tròn.

<div class="textbook-statement" markdown="1">
**Quy tắc.** Tích phân của $$1/(z-a)$$ trên một đường khép kín đo số lần đường đi quấn quanh $$a$$, nhân $$2\pi i$$. Bài 04-05 biến nhận xét này thành định nghĩa *chỉ số* của đường cong.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (tách phân thức).** Tính $$\oint_{C(0,1)}\dfrac{dz}{z(z-2)}$$. Ta có $$\dfrac1{z(z-2)}=-\dfrac1{2z}+\dfrac1{2(z-2)}$$. Số hạng đầu cho $$-\tfrac12\cdot2\pi i=-\pi i$$. Số hạng sau có nguyên hàm $$\tfrac12\operatorname{Log}(2-z)$$ trên $$D(0,2)$$: với $$\lvert z\rvert<2$$ thì $$\operatorname{Re}(2-z)>0$$, nên $$\operatorname{Log}(2-z)$$ chỉnh hình, đạo hàm $$\dfrac{-1}{2-z}=\dfrac1{z-2}$$. Tích phân của số hạng sau bằng $$0$$. Kết quả: $$-\pi i$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 ($$\bar z$$ không có nguyên hàm trên bất kỳ tập mở nào).** Nếu $$F'=\bar z$$ trên một đĩa $$D$$ thì $$\oint_{C}\bar z\,dz=0$$ với mọi đường tròn $$C$$ trong $$D$$. Nhưng với $$C=C(a,r)$$, $$\bar z=\bar a+r^2/(z-a)$$ trên $$C$$, nên tích phân bằng $$2\pi ir^2\ne0$$. Cách khác: nguyên hàm $$F$$ chỉnh hình thì $$F'$$ cũng chỉnh hình (Chương 05), mà $$\bar z$$ không thoả Cauchy–Riemann.
</div>

## Câu hỏi còn lại

Định lý 3 chuyển câu hỏi "khi nào có nguyên hàm" thành câu hỏi "khi nào tích phân trên mọi đường khép kín bằng $$0$$". Với $$z^n$$ ($$n\ne-1$$), $$e^z$$, $$\cos z$$, ta tìm được nguyên hàm bằng tay. Với một hàm chỉnh hình bất kỳ, như $$e^{z^2}$$ hay $$\dfrac{1}{1+z^4}$$ trên một đĩa, ta chưa có cách nào. Ba bài tiếp theo trả lời: trên đĩa, trên miền hình sao, và trên miền đơn liên, *mọi* hàm chỉnh hình đều có nguyên hàm.

## Minh hoạ

Trong thẻ "Tích phân đường", chọn $$f=1/z$$ và kéo độ cong để đường đi từ $$A$$ tới $$B$$ vượt qua gốc. Giá trị tích phân nhảy đúng $$2\pi i$$ đúng lúc đường đi quét qua $$0$$; với $$z^2$$ và $$e^z$$ giá trị không đổi.

{% include interactive-frame.html
  title="Tích phân độc lập đường đi"
  description="Với hàm có nguyên hàm, kéo độ cong không làm đổi tích phân; với 1/z, giá trị nhảy 2πi khi đường đi qua gốc."
  path="interactives/chapter04/contour.html?tab=integral"
  height="660px"
%}

## Bài tập

1. Tính $$\int_\gamma ze^{z^2}\,dz$$ trên một đường bất kỳ từ $$0$$ tới $$i\pi$$.
2. Tính $$\int_\gamma(3z^2-2z+1)\,dz$$ trên một đường bất kỳ từ $$i$$ tới $$1$$.
3. Tính $$\int_\gamma\dfrac{dz}{z}$$ trên đường từ $$1$$ tới $$e^{3i}$$ đi ngược chiều kim đồng hồ dọc $$C(0,1)$$ (góc tăng từ $$0$$ tới $$3$$), và trên đường đi cùng chiều kim đồng hồ (góc giảm từ $$0$$ tới $$3-2\pi$$).
4. Chứng minh $$\oint_\gamma\dfrac{dz}{(z-a)^k}=0$$ với mọi đường khép kín $$\gamma$$ không qua $$a$$ và mọi số nguyên $$k\ge2$$.
5. Hàm $$f(z)=\dfrac{1}{z^2-1}$$ có nguyên hàm trên $$\mathbb{C}\setminus\{-1,1\}$$ không? Gợi ý: tính $$\oint_{C(1,1)}f\,dz$$ bằng cách tách phân thức như Ví dụ 3.
6. Chứng minh: nếu $$f$$ liên tục trên miền $$U$$ và có hai nguyên hàm $$F_1,F_2$$ thì $$F_1-F_2$$ là hằng.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. Nguyên hàm $$\tfrac12e^{z^2}$$: $$\tfrac12\big(e^{(i\pi)^2}-1\big)=\tfrac12(e^{-\pi^2}-1)\approx-0{,}49997$$.
2. Nguyên hàm $$z^3-z^2+z$$: tại $$1$$ bằng $$1$$; tại $$i$$ bằng $$-i+1+i=1$$. Tích phân bằng $$0$$.
3. Ngược chiều: dọc đường đi $$\log z=it$$ theo dõi liên tục, nên tích phân bằng $$3i$$. Cùng chiều: $$(3-2\pi)i\approx-3{,}2832i$$. Hiệu $$2\pi i$$.
4. $$(z-a)^{-k}$$ có nguyên hàm $$\dfrac{(z-a)^{1-k}}{1-k}$$ trên $$\mathbb{C}\setminus\{a\}$$; áp Định lý 1.
5. Không. $$f=\tfrac12\big(\tfrac1{z-1}-\tfrac1{z+1}\big)$$. Trên $$C(1,1)$$, số hạng $$\tfrac1{z-1}$$ cho $$2\pi i$$; số hạng $$\tfrac1{z+1}$$ có nguyên hàm $$\operatorname{Log}(z+1)$$ trên $$\operatorname{Re} z>-1$$, chứa $$C(1,1)$$, nên cho $$0$$. Vậy $$\oint_{C(1,1)}f\,dz=\pi i\ne0$$.
6. $$(F_1-F_2)'=0$$ trên miền, áp Hệ quả 2.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Nếu $$F'=f$$ và $$\gamma$$ đi từ $$z_1$$ tới $$z_2$$ thì $$\int_\gamma f\,dz=F(z_2)-F(z_1)$$, và tích phân trên mọi đường khép kín bằng $$0$$.
- Trên một miền: có nguyên hàm ⇔ tích phân độc lập đường đi ⇔ tích phân trên mọi đường khép kín bằng $$0$$.
- $$1/z$$ không có nguyên hàm trên $$\mathbb{C}\setminus\{0\}$$ vì $$\oint_{C(0,1)}dz/z=2\pi i$$; trên mặt phẳng bỏ một tia thì có ($$\operatorname{Log} z$$ hoặc $$\log_\alpha z$$).
- Còn phải chứng minh: hàm chỉnh hình trên đĩa luôn có nguyên hàm (bài 04-03 và 04-04).

</div>
