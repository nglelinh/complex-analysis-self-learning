---
layout: post
title: "Hàm lượng giác ngược và thực hành chọn nhánh"
chapter: '03'
order: 5
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Biểu diễn arcsin, arccos, arctan qua logarit, nhánh chính và lát cắt của chúng, giá trị trên lát cắt theo từng thư viện, và quy trình kiểm tra nhánh bằng SymPy, mpmath cùng các lỗi thường gặp."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- rút ra $$\arcsin w=-i\log\big(iw+\sqrt{1-w^2}\big)$$ và $$\arctan w=\tfrac1{2i}\log\tfrac{1+iw}{1-iw}$$;
- xác định lát cắt của các nhánh chính $$\operatorname{Arcsin}$$, $$\operatorname{Arccos}$$, $$\operatorname{Arctan}$$ và chứng minh chúng chỉnh hình ngoài lát cắt;
- giải thích vì sao Python, SymPy, mpmath có thể cho kết quả khác nhau tại điểm nằm trên lát cắt;
- dùng một quy trình kiểm tra số để phát hiện lỗi chọn nhánh trong một công thức.

</div>

Hàm lượng giác phức là tổ hợp của $$e^{iz}$$, nên hàm ngược của chúng là tổ hợp của $$\log$$ và căn bậc hai. Mọi khó khăn về nhánh của hai bài trước xuất hiện cùng lúc ở đây. Nửa sau của bài là phần thực hành: kiểm tra một công thức có nhánh bằng máy tính.

## Arcsin qua logarit

Giải $$\sin z=w$$: với $$t=e^{iz}$$, phương trình $$\dfrac{t-t^{-1}}{2i}=w$$ thành $$t^2-2iwt-1=0$$, nên $$t=iw+\sqrt{1-w^2}$$, trong đó căn lấy cả hai giá trị. Từ $$e^{iz}=t$$:

$$
\arcsin w=-i\log\Big(iw+\sqrt{1-w^2}\Big).
$$

Hai nghiệm $$t_1,t_2$$ có tích $$-1$$, nên không nghiệm nào bằng $$0$$ và $$\log$$ luôn xác định. Theo bài tập 3 của bài 03-02, mọi giá trị của $$\arcsin w$$ có dạng $$z_0+2\pi k$$ hoặc $$\pi-z_0+2\pi k$$, với $$z_0$$ là một giá trị bất kỳ.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Nhánh chính của hàm lượng giác ngược).**

$$
\operatorname{Arcsin} w=-i\operatorname{Log}\Big(iw+\sqrt{1-w^2}\Big),\qquad \operatorname{Arccos} w=\frac\pi2-\operatorname{Arcsin} w,
$$

$$
\operatorname{Arctan} w=\frac1{2i}\Big(\operatorname{Log}(1+iw)-\operatorname{Log}(1-iw)\Big),
$$

với $$\sqrt{\cdot}$$ và $$\operatorname{Log}$$ là nhánh chính. Lát cắt của $$\operatorname{Arcsin}$$, $$\operatorname{Arccos}$$ là $$(-\infty,-1]\cup[1,\infty)$$; lát cắt của $$\operatorname{Arctan}$$ là $$\{iy:\lvert y\rvert\ge1\}$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** $$\operatorname{Arcsin}$$ chỉnh hình trên $$\Omega_s=\mathbb{C}\setminus\big((-\infty,-1]\cup[1,\infty)\big)$$, thoả $$\sin(\operatorname{Arcsin} w)=w$$, và

$$
\frac{d}{dw}\operatorname{Arcsin} w=\frac{1}{\sqrt{1-w^2}} .
$$

Với $$w\in(-1,1)$$, $$\operatorname{Arcsin} w$$ trùng với $$\arcsin$$ thực.
</div>

*Ý tưởng chứng minh.* Căn $$\sqrt{1-w^2}$$ chỉnh hình trên $$\Omega_s$$ (Ví dụ 6 của bài 03-04). Ta chỉ cần chứng minh $$t(w)=iw+\sqrt{1-w^2}$$ không bao giờ rơi vào lát cắt $$(-\infty,0]$$ của $$\operatorname{Log}$$.

<div class="textbook-proof" markdown="1">
Giả sử $$t(w)=-s$$ với $$s>0$$ và $$w\in\Omega_s$$. Vì $$t$$ là nghiệm của $$t^2-2iwt-1=0$$, ta có $$w=\dfrac{t-t^{-1}}{2i}=\dfrac{i}{2}\big(s-s^{-1}\big)$$, tức $$w=iv$$ với $$v$$ thực. Khi đó $$1-w^2=1+v^2>0$$, $$\sqrt{1-w^2}=\sqrt{1+v^2}$$ và

$$
t=iw+\sqrt{1-w^2}=-v+\sqrt{1+v^2}>0,
$$

mâu thuẫn. Vậy $$\operatorname{Log}\circ t$$ chỉnh hình trên $$\Omega_s$$. Vì $$e^{i\operatorname{Arcsin} w}=t$$ và $$t$$ là nghiệm của phương trình bậc hai trên, $$\sin(\operatorname{Arcsin} w)=\dfrac{t-t^{-1}}{2i}=w$$. Về đạo hàm, $$t'=i-\dfrac{w}{\sqrt{1-w^2}}=\dfrac{i\big(\sqrt{1-w^2}+iw\big)}{\sqrt{1-w^2}}=\dfrac{it}{\sqrt{1-w^2}}$$, nên $$\big(-i\operatorname{Log} t\big)'=-i\dfrac{t'}{t}=\dfrac{1}{\sqrt{1-w^2}}$$. Với $$w\in(-1,1)$$, $$\lvert t\rvert^2=w^2+(1-w^2)=1$$ nên $$\operatorname{Arcsin} w=\operatorname{Arg} t$$ là số thực có $$\sin$$ bằng $$w$$, và $$\cos(\operatorname{Arg} t)=\operatorname{Re} t=\sqrt{1-w^2}>0$$, nên nó nằm trong $$(-\tfrac\pi2,\tfrac\pi2)$$.
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 2.** $$\operatorname{Arctan}$$ chỉnh hình trên $$\mathbb{C}\setminus\{iy:\lvert y\rvert\ge1\}$$, thoả $$\tan(\operatorname{Arctan} w)=w$$ và $$(\operatorname{Arctan} w)'=\dfrac1{1+w^2}$$.
</div>

<div class="textbook-proof" markdown="1">
$$\operatorname{Log}(1+iw)$$ bị cắt khi $$1+iw\in(-\infty,0]$$, tức $$w=iy$$ với $$y\ge1$$; $$\operatorname{Log}(1-iw)$$ bị cắt khi $$w=iy$$ với $$y\le-1$$. Ngoài hai tia này, đạo hàm bằng $$\dfrac1{2i}\Big(\dfrac{i}{1+iw}+\dfrac{i}{1-iw}\Big)=\dfrac{1}{2}\cdot\dfrac{2}{1+w^2}=\dfrac{1}{1+w^2}$$. Đặt $$z=\operatorname{Arctan} w$$: $$e^{2iz}=\dfrac{1+iw}{1-iw}$$, và $$\tan z=\dfrac{1}{i}\cdot\dfrac{e^{2iz}-1}{e^{2iz}+1}=\dfrac1i\cdot\dfrac{2iw}{2}=w$$.
</div>

Dạng $$\tfrac1{2i}\operatorname{Log}\tfrac{1+iw}{1-iw}$$ có cùng lát cắt (tỷ số rơi vào $$(-\infty,0]$$ đúng khi $$w=iy$$, $$\lvert y\rvert\ge1$$), và trên miền liên thông còn lại nó sai khác $$\operatorname{Arctan}$$ một hằng số $$\pi k$$ (Định lý 2 của bài 03-03); tại $$w=0$$ cả hai bằng $$0$$, nên chúng trùng nhau. Với các hàm khác, đổi dạng như vậy có thể đổi lát cắt, nên luôn phải kiểm tra lại.

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $$\operatorname{Arcsin}\tfrac12=-i\operatorname{Log}\big(\tfrac i2+\tfrac{\sqrt3}2\big)=-i\cdot\tfrac{i\pi}6=\tfrac\pi6$$.
- $$\operatorname{Arcsin} i=-i\operatorname{Log}(-1+\sqrt2)=-i\ln(\sqrt2-1)=i\ln(1+\sqrt2)\approx0{,}8814i$$. Kiểm tra: $$\sin(0{,}8814i)=i\sinh0{,}8814=i$$.
- $$\operatorname{Arcsin}(0{,}5+0{,}5i)\approx0{,}45228+0{,}53064i$$.
- $$\operatorname{Arctan}(1+i)\approx1{,}01722+0{,}40236i$$, và $$\operatorname{Arctan}\tfrac i2=\tfrac1{2i}\big(\ln\tfrac12-\ln\tfrac32\big)=\tfrac i2\ln3\approx0{,}5493i$$.
</div>

## Giá trị trên lát cắt: mỗi thư viện một quy ước

Trên lát cắt, công thức vẫn cho một giá trị, nhưng hai bờ có giới hạn khác nhau và mỗi phần mềm chọn một bờ.

<div class="textbook-example" markdown="1">
**Ví dụ 2 ($$\operatorname{Arcsin}2$$).** Theo Định nghĩa 1, $$1-4=-3$$ có $$\operatorname{Arg}=\pi$$, nên $$\sqrt{-3}=i\sqrt3$$ và

$$
\operatorname{Arcsin}2=-i\operatorname{Log}\big(i(2+\sqrt3)\big)=\frac\pi2-i\ln(2+\sqrt3)\approx1{,}5708-1{,}3170i .
$$

Đây là giới hạn từ nửa *dưới*: với $$w=2+i\varepsilon$$, $$1-w^2\approx-3-4i\varepsilon$$ nằm ngay dưới nửa trục âm, căn của nó gần $$-i\sqrt3$$, và giá trị tiến tới $$\tfrac\pi2+1{,}3170i$$. Các thư viện cho:

| Lời gọi | Kết quả |
|---|---|
| SymPy: asin(2).evalf() | $$1{,}5708-1{,}3170i$$ |
| mpmath: asin(2) | $$1{,}5708-1{,}3170i$$ |
| Python cmath: asin(2) | $$1{,}5708+1{,}3170i$$ |
| Python cmath: asin(complex(2, -0.0)) | $$1{,}5708-1{,}3170i$$ |

cmath đọc dấu của số không ở phần ảo: $$2$$ được hiểu là $$2+0i$$, tức điểm ở bờ trên. Tương tự, $$\operatorname{Arccos}2$$ cho $$+1{,}3170i$$ trong SymPy và $$-1{,}3170i$$ trong cmath. Cả hai đều là nghiệm của $$\sin z=2$$ (Ví dụ 3 của bài 03-02); chúng chỉ khác quy ước.
</div>

## Quy trình kiểm tra nhánh

<div class="textbook-statement" markdown="1">
**Quy tắc kiểm tra nhánh.** Trước khi dùng một công thức có $$\log$$, $$z^\alpha$$, $$\sqrt{\cdot}$$ hay hàm ngược:

1. Ghi rõ nhánh và lát cắt của từng thành phần ngay tại chỗ dùng.
2. Tìm tập các điểm mà đối số của mỗi $$\operatorname{Log}$$ hoặc $$\sqrt{\cdot}$$ rơi vào $$(-\infty,0]$$: đó là lát cắt thật của công thức, có thể khác lát cắt bạn mong muốn.
3. Kiểm tra tại một điểm dễ (ví dụ $$w=0$$, hoặc $$w$$ thực trong khoảng mà hàm thực đã biết).
4. Tính tại $$w+i\varepsilon$$ và $$w-i\varepsilon$$ với $$\varepsilon\approx10^{-12}$$ ở vài điểm của lát cắt dự kiến, và ở vài điểm ngoài nó. Bước nhảy chỉ được xuất hiện trên lát cắt dự kiến.
5. Kiểm tra $$f(f^{-1}(w))=w$$ tại các điểm ngẫu nhiên, và nhớ rằng $$f^{-1}(f(z))=z$$ chỉ đúng trong miền giá trị của nhánh.
6. Không tin các phép rút gọn ký hiệu giả thiết biến dương, như $$\sqrt{z^2}=z$$ hay $$\log(z^2)=2\log z$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (lỗi thường gặp).**

- $$\sqrt{z^2}=z$$ chỉ khi $$\operatorname{Arg} z\in(-\tfrac\pi2,\tfrac\pi2]$$. Với $$z=-1+i$$: $$z^2=-2i$$ và $$\sqrt{-2i}=1-i=-z$$.
- $$\operatorname{Arcsin}(\sin z)=z$$ chỉ khi $$-\tfrac\pi2<\operatorname{Re} z<\tfrac\pi2$$ (cộng thêm một số điểm biên). $$\operatorname{Arcsin}(\sin2)=\pi-2\approx1{,}1416$$ và $$\operatorname{Arcsin}(\sin(2+i))=\pi-2-i$$, vì $$\sin(\pi-z)=\sin z$$.
- Tính argument bằng $$\arctan(y/x)$$ sai góc phần tư: với $$-1-i$$, $$\arctan(1)=\tfrac\pi4$$ trong khi $$\operatorname{Arg}(-1-i)=-\tfrac{3\pi}4$$. Dùng hàm atan2(y, x).
- $$\sqrt{z-1}\sqrt{z+1}\ne\sqrt{z^2-1}$$ (căn chính) khi $$\operatorname{Re} z<0$$ trên trục thực: tại $$z=-3$$ vế trái bằng $$-2\sqrt2$$, vế phải bằng $$2\sqrt2$$.
</div>

<details markdown="1">
<summary>Đoạn mã kiểm tra bằng mpmath và SymPy</summary>

```python
import mpmath as mp
import sympy as sp

# Arcsin theo Dinh nghia 1, so voi mpmath.asin
f = lambda w: -1j*mp.log(1j*w + mp.sqrt(1 - w**2))
for w in [0.3, 0.5+0.5j, 1j, 2+1e-12j, 2, 2-1e-12j]:
    print(w, mp.nstr(f(w), 6), mp.nstr(mp.asin(w), 6))
# 2+1e-12j -> 1.5708 + 1.31696j ; 2 va 2-1e-12j -> 1.5708 - 1.31696j

z = sp.symbols('z')
print(sp.sqrt(z**2))                               # sqrt(z**2): khong rut gon
print(sp.expand_log(sp.log(z**2), force=True))     # 2*log(z): sai neu Arg z ngoai (-pi/2, pi/2]
x = sp.symbols('x', positive=True)
print(sp.sqrt(x**2))                               # x: dung vi x > 0
print(sp.asin(2).evalf(6), sp.acos(2).evalf(6))    # 1.5708 - 1.31696*I, 1.31696*I
```

</details>

## Minh hoạ

Thẻ "Nhánh và lát cắt" có $$\operatorname{Arcsin} w$$: màu đổi đột ngột trên hai tia $$(-\infty,-1]$$ và $$[1,\infty)$$; đặt điểm dò gần $$2$$ để đọc giá trị hai bờ.

{% include interactive-frame.html
  title="Lát cắt của Arcsin"
  description="Tô màu theo Arcsin w; bảng bên ghi giá trị ở hai bờ lát cắt gần điểm dò."
  path="interactives/chapter03/elementary.html?tab=cut&fn=asin"
  height="660px"
%}

## Bài tập

1. Tính $$\operatorname{Arcsin}3$$ và liệt kê mọi nghiệm của $$\sin z=3$$.
2. Chứng minh $$\operatorname{Arccos}$$ có đạo hàm $$-1/\sqrt{1-w^2}$$ và tính $$\operatorname{Arccos}2$$ theo Định nghĩa 1.
3. Giải thích vì sao công thức $$\operatorname{Arctan}$$ không xác định tại $$w=\pm i$$, và liên hệ với bài tập 4 của bài 03-02.
4. Tính $$\operatorname{Arctan}(2i+\varepsilon)$$ và $$\operatorname{Arctan}(2i-\varepsilon)$$ khi $$\varepsilon\to0^+$$ ($$\varepsilon$$ thực). Bước nhảy bằng bao nhiêu?
5. Một bạn thay $$\sqrt{1-w^2}$$ bằng $$i\sqrt{w^2-1}$$ (vì bình phương hai biểu thức bằng nhau) và viết $$F(w)=-i\operatorname{Log}\big(iw+i\sqrt{w^2-1}\big)$$. Tính $$F(\tfrac12)$$ và tìm lát cắt của $$\sqrt{w^2-1}$$ trong công thức này.
6. Theo quy tắc kiểm tra nhánh, tìm lát cắt thật của $$F(z)=\operatorname{Log}(z^2)$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$\sqrt{1-9}=i\sqrt8$$, nên $$\operatorname{Arcsin}3=-i\operatorname{Log}\big(i(3+2\sqrt2)\big)=\tfrac\pi2-i\ln(3+2\sqrt2)\approx1{,}5708-1{,}7627i$$. Mọi nghiệm: $$\tfrac\pi2+2\pi k\pm i\ln(3+2\sqrt2)$$.
2. Đạo hàm của $$\tfrac\pi2-\operatorname{Arcsin}$$. $$\operatorname{Arccos}2=\tfrac\pi2-\operatorname{Arcsin}2=i\ln(2+\sqrt3)\approx1{,}3170i$$ (trùng SymPy).
3. Tại $$w=i$$, $$1+iw=0$$ và $$\operatorname{Log}0$$ không xác định. Đúng như bài 03-02: $$\tan z$$ không bao giờ bằng $$\pm i$$.
4. Với $$w=2i\pm\varepsilon$$: $$1+iw=-1\pm i\varepsilon$$, nên $$\operatorname{Log}(1+iw)\to\pm i\pi$$; $$\operatorname{Log}(1-iw)=\operatorname{Log}3$$ liên tục. Do đó $$\operatorname{Arctan}(2i\pm\varepsilon)\to\tfrac1{2i}(\pm i\pi-\ln3)=\pm\tfrac\pi2+\tfrac i2\ln3$$. Bước nhảy bằng $$\pi$$.
5. $$\sqrt{-0{,}75}=0{,}866i$$, nên $$iw+i\sqrt{w^2-1}=-0{,}866+0{,}5i=e^{5i\pi/6}$$ và $$F(\tfrac12)=\tfrac{5\pi}6$$: một giá trị khác của $$\arcsin\tfrac12$$, không phải $$\tfrac\pi6$$. Căn chính $$\sqrt{w^2-1}$$ bị cắt khi $$w^2-1\in(-\infty,0]$$, tức $$w\in[-1,1]$$ hoặc $$w$$ thuần ảo. Lát cắt mới cắt ngang chính khoảng $$(-1,1)$$ nơi ta muốn hàm trùng $$\arcsin$$ thực.
6. $$z^2\in(-\infty,0]$$ khi và chỉ khi $$z$$ nằm trên trục ảo. Lát cắt thật là cả trục ảo, không phải $$(-\infty,0]$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$\arcsin w=-i\log(iw+\sqrt{1-w^2})$$, $$\arctan w=\tfrac1{2i}\log\tfrac{1+iw}{1-iw}$$, $$\arccos=\tfrac\pi2-\arcsin$$.
- $$\operatorname{Arcsin}$$ chỉnh hình ngoài $$(-\infty,-1]\cup[1,\infty)$$ với đạo hàm $$1/\sqrt{1-w^2}$$; $$\operatorname{Arctan}$$ chỉnh hình ngoài $$\{iy:\lvert y\rvert\ge1\}$$ với đạo hàm $$1/(1+w^2)$$.
- Trên lát cắt, mỗi thư viện chọn một bờ: SymPy, mpmath cho $$\operatorname{Arcsin}2=\tfrac\pi2-1{,}3170i$$, cmath cho $$\tfrac\pi2+1{,}3170i$$.
- Kiểm tra nhánh bằng số: điểm dễ, hai bờ $$w\pm i\varepsilon$$, điểm ngẫu nhiên, và không tin rút gọn ký hiệu giả thiết biến dương.

</div>

Ba bài cuối chương gồm Thư viện Minh hoạ, câu chuyện lịch sử về logarit của số âm, và ứng dụng của logarit phức trong xử lý pha.
