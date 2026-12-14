---
layout: post
title: "Định lý Cauchy trên miền hình sao"
chapter: '04'
order: 4
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Từ định lý Goursat dựng nguyên hàm của hàm chỉnh hình trên miền hình sao, suy ra định lý Cauchy cho đĩa và miền lồi, sự tồn tại nhánh logarit trên miền hình sao không chứa 0, và tính tích phân Gauss với cos bằng một hình chữ nhật."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- nhận biết miền hình sao, miền lồi;
- chứng minh mọi hàm chỉnh hình trên miền hình sao có nguyên hàm, và suy ra định lý Cauchy;
- dựng nhánh của $$\log z$$ trên miền hình sao không chứa $$0$$;
- dùng định lý Cauchy trên một hình chữ nhật hay hình quạt để tính tích phân thực.

</div>

Theo Định lý 3 của bài 04-02, muốn có nguyên hàm chỉ cần tích phân không phụ thuộc đường đi. Định lý Goursat mới cho điều này trên biên tam giác. Bài này dùng các tam giác có chung một đỉnh để định nghĩa nguyên hàm bằng tích phân dọc đoạn thẳng.

## Miền hình sao

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Miền hình sao).** Tập mở $$\Omega$$ là *hình sao đối với $$z_*\in\Omega$$* nếu với mọi $$z\in\Omega$$, đoạn thẳng $$[z_*,z]$$ nằm trong $$\Omega$$. $$\Omega$$ *lồi* nếu nó hình sao đối với mọi điểm của nó.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- Đĩa, nửa mặt phẳng, hình chữ nhật mở, hình quạt mở là các tập lồi.
- $$\mathbb{C}\setminus(-\infty,0]$$ hình sao đối với $$1$$ (và mọi điểm của $$(0,\infty)$$), nhưng không lồi: đoạn từ $$-1+i$$ tới $$-1-i$$ cắt lát cắt.
- Đĩa đơn vị bỏ đoạn $$[0,1)$$ hình sao đối với $$-\tfrac12$$.
- $$\mathbb{C}\setminus\{0\}$$ và vành khăn $$\{1<\lvert z\rvert<2\}$$ không hình sao đối với điểm nào: với mọi $$z_*$$, điểm $$-z_*$$ (hay $$-\tfrac32z_*/\lvert z_*\rvert$$ với vành khăn) không nối được với $$z_*$$ bằng đoạn thẳng trong tập.
</div>

## Nguyên hàm trên miền hình sao

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Cho $$\Omega$$ hình sao đối với $$z_*$$, $$p\in\Omega$$, và $$f$$ liên tục trên $$\Omega$$, chỉnh hình trên $$\Omega\setminus\{p\}$$ (trường hợp $$f$$ chỉnh hình trên cả $$\Omega$$ là trường hợp riêng). Khi đó

$$
F(z)=\int_{[z_*,z]}f(w)\,dw
$$

là một nguyên hàm của $$f$$ trên $$\Omega$$.
</div>

*Ý tưởng chứng minh.* Với $$z$$ và $$z+h$$ gần nhau, tam giác đỉnh $$z_*,z,z+h$$ nằm trong $$\Omega$$. Goursat cho tích phân trên biên của nó bằng $$0$$, nên $$F(z+h)-F(z)$$ là tích phân trên đoạn ngắn $$[z,z+h]$$, và phần còn lại giống hệt chứng minh Định lý 3 của bài 04-02.

<div class="textbook-proof" markdown="1">
Cố định $$z\in\Omega$$ và chọn $$r>0$$ với $$D(z,r)\subset\Omega$$. Cho $$0<\lvert h\rvert<r$$. Mọi điểm $$w$$ của đoạn $$[z,z+h]$$ nằm trong $$D(z,r)\subset\Omega$$, nên đoạn $$[z_*,w]\subset\Omega$$. Tam giác $$T$$ đỉnh $$z_*,z,z+h$$ là hợp các đoạn $$[z_*,w]$$, $$w\in[z,z+h]$$, nên $$T\subset\Omega$$. Theo Định lý 3 của bài 04-03,

$$
\int_{[z_*,z]}f\,dw+\int_{[z,z+h]}f\,dw+\int_{[z+h,z_*]}f\,dw=0,
$$

tức $$F(z+h)-F(z)=\int_{[z,z+h]}f(w)\,dw$$. Như trong bài 04-02,

$$
\Big\lvert\frac{F(z+h)-F(z)}{h}-f(z)\Big\rvert=\Big\lvert\frac1h\int_{[z,z+h]}\big(f(w)-f(z)\big)\,dw\Big\rvert\le\max_{w\in[z,z+h]}\lvert f(w)-f(z)\rvert\to0 .
$$

Vậy $$F'(z)=f(z)$$. (Nếu tam giác suy biến, tức $$z_*,z,z+h$$ thẳng hàng, đẳng thức trên là cộng tính tích phân trên đoạn thẳng.)
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Cauchy trên miền hình sao).** Với $$\Omega$$, $$f$$ như Định lý 1 và mọi đường đi khép kín $$\gamma$$ trong $$\Omega$$:

$$
\oint_\gamma f(z)\,dz=0 .
$$

Đặc biệt điều này đúng cho mọi $$f$$ chỉnh hình trên một đĩa hay một miền lồi.
</div>

<div class="textbook-proof" markdown="1">
$$f$$ có nguyên hàm trên $$\Omega$$ (Định lý 1); áp Định lý 1 của bài 04-02.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (phản ví dụ).** $$1/z$$ chỉnh hình trên $$\mathbb{C}\setminus\{0\}$$ nhưng $$\oint_{C(0,1)}dz/z=2\pi i$$. Không mâu thuẫn: $$\mathbb{C}\setminus\{0\}$$ không hình sao. Trên $$\mathbb{C}\setminus(-\infty,0]$$, miền hình sao, Định lý 1 cho nguyên hàm $$\int_{[1,z]}dw/w$$, chính là $$\operatorname{Log} z$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $$\displaystyle\oint_{C(0,1)}\frac{e^z}{z-2}\,dz=0$$ và $$\displaystyle\oint_{C(0,1)}\frac{dz}{z^2+4}=0$$: cả hai hàm chỉnh hình trên đĩa lồi $$D(0,2)$$ chứa $$C(0,1)$$. Tương tự, $$\oint_{C(2,1)}\operatorname{Log} z\,dz=0$$ vì $$\operatorname{Log}$$ chỉnh hình trên $$D(2,2)\subset\mathbb{C}\setminus(-\infty,0]$$.
</div>

## Nhánh của logarit trên miền hình sao

<div class="textbook-theorem" markdown="1">
**Hệ quả 3.** Nếu $$\Omega$$ hình sao và $$0\notin\Omega$$ thì có nhánh $$L$$ của $$\log z$$ trên $$\Omega$$, tức $$L$$ chỉnh hình và $$e^{L(z)}=z$$. Khi đó $$e^{L/2}$$ là một nhánh của $$\sqrt z$$ trên $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
Gọi $$z_*$$ là tâm hình sao và chọn $$c$$ với $$e^c=z_*$$. Đặt $$L(z)=c+\int_{[z_*,z]}\dfrac{dw}{w}$$; theo Định lý 1, $$L'=1/z$$. Hàm $$h(z)=ze^{-L(z)}$$ có $$h'=e^{-L}-z\cdot\tfrac1z\,e^{-L}=0$$, nên $$h$$ hằng trên miền $$\Omega$$ (Hệ quả 2 của bài 04-02), và $$h(z_*)=z_*e^{-c}=1$$. Vậy $$e^{L}=z$$.
</div>

Ví dụ: trên $$\mathbb{C}\setminus[0,\infty)$$, hình sao đối với $$-1$$, nhánh với $$L(-1)=i\pi$$ có argument trong $$(0,2\pi)$$; nó cho $$L(i)=\tfrac{i\pi}2$$, $$L(-i)=\tfrac{3i\pi}2$$. Sau khi Chương 05 chứng minh đạo hàm của hàm chỉnh hình cũng chỉnh hình, cùng lập luận với $$g'/g$$ thay cho $$1/z$$ cho nhánh của $$\log g$$ với mọi $$g$$ chỉnh hình, khác $$0$$ trên miền hình sao. Bài 04-06 mở rộng cả hai kết quả cho miền đơn liên.

## Tính tích phân thực bằng một hình chữ nhật

<div class="textbook-example" markdown="1">
**Ví dụ 4 (tích phân Gauss với cos).** Chứng minh với $$b\in\mathbb{R}$$:

$$
\int_0^\infty e^{-x^2}\cos(2bx)\,dx=\frac{\sqrt\pi}{2}e^{-b^2}.
$$

Áp Định lý 2 cho hàm nguyên $$f(z)=e^{-z^2}$$ trên biên hình chữ nhật đỉnh $$-R$$, $$R$$, $$R+ib$$, $$-R+ib$$ (giả sử $$b>0$$):

- cạnh dưới cho $$\int_{-R}^Re^{-x^2}\,dx\to\sqrt\pi$$;
- cạnh trên, đi từ $$R+ib$$ về $$-R+ib$$, cho $$-\int_{-R}^Re^{-(x+ib)^2}\,dx=-e^{b^2}\int_{-R}^Re^{-x^2}e^{-2ibx}\,dx$$;
- trên hai cạnh đứng $$z=\pm R+iy$$, $$0\le y\le b$$: $$\lvert e^{-z^2}\rvert=e^{-R^2+y^2}\le e^{-R^2+b^2}$$, độ dài $$b$$, nên theo ước lượng $$ML$$ hai tích phân này tiến về $$0$$.

Cho $$R\to\infty$$: $$\int_{-\infty}^{\infty}e^{-x^2}e^{-2ibx}\,dx=\sqrt\pi\,e^{-b^2}$$. Lấy phần thực và dùng tính chẵn của $$e^{-x^2}\cos2bx$$ ta được kết quả. Với $$b=1$$: $$\dfrac{\sqrt\pi}{2e}\approx0{,}32602$$, khớp với tích phân số.
</div>

Ý của cách làm: thay vì tính một tích phân thực khó, ta dời đường lấy tích phân lên một đường song song, nơi hàm dễ tính hơn. Định lý Cauchy bảo đảm việc dời không đổi kết quả, chỉ cần kiểm các cạnh nối tiến về $$0$$.

## Minh hoạ

Thẻ "Biến dạng đường cong" ở bài 04-06 cho thấy cùng ý ở dạng tổng quát. Ở đây, trong thẻ "Tích phân đường", chọn $$e^z$$ hoặc $$z^2$$ và kéo độ cong: giá trị tích phân không đổi, vì cả mặt phẳng là tập lồi.

{% include interactive-frame.html
  title="Tích phân trên miền lồi"
  description="Hàm chỉnh hình trên cả mặt phẳng: kéo đường đi bao nhiêu, tích phân cũng không đổi."
  path="interactives/chapter04/contour.html?tab=integral"
  height="660px"
%}

## Bài tập

1. Tập nào sau đây hình sao, đối với điểm nào: nửa mặt phẳng $$\operatorname{Re} z>0$$; $$\mathbb{C}\setminus[0,\infty)$$; $$\mathbb{C}\setminus\{0\}$$; hình chữ thập $$\{\lvert x\rvert<1\}\cup\{\lvert y\rvert<1\}$$?
2. Giải thích vì sao $$\oint_\gamma\dfrac{\sin z}{z^2+9}\,dz=0$$ với mọi đường khép kín $$\gamma$$ trong đĩa $$D(0,3)$$.
3. Tính $$\int_0^\infty e^{-x^2}\cos x\,dx$$.
4. (Tích phân Fresnel.) Áp Định lý 2 cho $$e^{iz^2}$$ trên biên hình quạt $$\{re^{i\theta}:0\le r\le R,\ 0\le\theta\le\pi/4\}$$. Dùng $$\sin2\theta\ge\tfrac{4\theta}{\pi}$$ trên $$[0,\tfrac\pi4]$$ để chứng minh tích phân trên cung tiến về $$0$$, rồi suy ra $$\int_0^\infty\cos(x^2)\,dx=\int_0^\infty\sin(x^2)\,dx=\sqrt{\pi/8}$$.
5. Tìm nhánh $$L$$ của $$\log z$$ trên $$\mathbb{C}\setminus[0,\infty)$$ với $$L(-1)=-i\pi$$. Tính $$L(i)$$.
6. Chỗ nào trong chứng minh Định lý 1 không dùng được cho vành khăn $$\{1<\lvert z\rvert<2\}$$?

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. Nửa mặt phẳng lồi. $$\mathbb{C}\setminus[0,\infty)$$ hình sao đối với mọi điểm của $$(-\infty,0)$$. $$\mathbb{C}\setminus\{0\}$$ không hình sao. Hình chữ thập hình sao đối với mọi điểm của hình vuông $$\{\lvert x\rvert<1,\lvert y\rvert<1\}$$, nhưng không lồi.
2. $$z^2+9=0$$ tại $$\pm3i$$, nằm ngoài $$D(0,3)$$; hàm chỉnh hình trên đĩa lồi này.
3. Ví dụ 4 với $$b=\tfrac12$$: $$\dfrac{\sqrt\pi}2e^{-1/4}\approx0{,}69019$$.
4. Trên cạnh $$[0,R]$$: $$\int_0^Re^{ix^2}dx$$. Trên cạnh $$z=re^{i\pi/4}$$: $$e^{iz^2}=e^{-r^2}$$, cho $$-e^{i\pi/4}\int_0^Re^{-r^2}dr$$. Trên cung: $$\lvert e^{iz^2}\rvert=e^{-R^2\sin2\theta}$$, nên mô-đun tích phân không quá $$\int_0^{\pi/4}e^{-4R^2\theta/\pi}R\,d\theta<\dfrac{\pi}{4R}\to0$$. Do đó $$\int_0^\infty e^{ix^2}dx=e^{i\pi/4}\dfrac{\sqrt\pi}2=\dfrac{\sqrt\pi}{2\sqrt2}(1+i)$$, và $$\dfrac{\sqrt\pi}{2\sqrt2}=\sqrt{\pi/8}\approx0{,}62666$$.
5. $$L$$ có argument trong $$(-2\pi,0)$$: $$L(i)=\tfrac{i\pi}2-2\pi i=-\tfrac{3i\pi}2$$.
6. Không có điểm $$z_*$$ nào để mọi đoạn $$[z_*,z]$$ nằm trong vành khăn, nên $$F$$ không định nghĩa được. Và kết luận thật sự sai: $$\oint_{C(0,3/2)}dz/z=2\pi i$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Trên miền hình sao, $$F(z)=\int_{[z_*,z]}f\,dw$$ là nguyên hàm của mọi $$f$$ chỉnh hình (cho phép một điểm chỉ liên tục).
- **Định lý Cauchy:** $$\oint_\gamma f\,dz=0$$ cho mọi đường khép kín trong miền hình sao, đặc biệt trong đĩa và miền lồi.
- Miền hình sao không chứa $$0$$ có nhánh của $$\log z$$ và $$\sqrt z$$.
- Dời đường lấy tích phân (hình chữ nhật, hình quạt) để tính tích phân thực như $$\int_0^\infty e^{-x^2}\cos2bx\,dx$$ và tích phân Fresnel.

</div>
