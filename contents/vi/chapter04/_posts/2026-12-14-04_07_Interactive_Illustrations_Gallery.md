---
layout: post
title: "Thư viện Minh hoạ"
chapter: '04'
order: 7
lang: vi
categories:
- chapter04
lesson_type: optional
excerpt: "Bốn Minh hoạ của Chương 04: tích phân đường phụ thuộc hay không phụ thuộc đường đi; các bước chia tam giác trong chứng minh Goursat; chỉ số của đường cong với điểm a kéo được; biến dạng đường cong qua điểm kỳ dị. Mỗi Minh hoạ kèm câu hỏi khám phá có gợi ý."
---

Chương 04 có một ý chính: với hàm chỉnh hình, tích phân trên một đường khép kín chỉ phụ thuộc việc đường đó quấn quanh các điểm kỳ dị bao nhiêu vòng. Bốn Minh hoạ dưới đây cho bạn kiểm điều đó bằng số.

## Những điều cần quan sát

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** Sau khi thử các Minh hoạ dưới đây, bạn nên thấy được:

1. Hàm có nguyên hàm ($$z^2$$, $$e^z$$) cho tích phân không đổi khi đường đi thay đổi; $$\bar z$$ và $$\operatorname{Re} z$$ thì không.
2. Với $$1/z$$, tích phân từ $$A$$ tới $$B$$ chỉ nhận vài giá trị rời rạc, cách nhau $$2\pi i$$.
3. Trong chứng minh Goursat, $$4^n\lvert I(T^{(n)})\rvert$$ không đổi với $$\bar z$$, còn với $$1/z$$ nó tăng như $$4^n$$ vì tam giác được chọn luôn chứa điểm kỳ dị.
4. Chỉ số là số vòng quay của mũi tên từ $$a$$ tới $$\gamma(t)$$, hằng trên mỗi miền màu và đổi $$\pm1$$ khi băng qua đường cong.
5. Biến dạng đường cong không làm đổi tích phân cho tới khi đường cong chạm một điểm kỳ dị.
</div>

## Minh hoạ 1: tích phân đường

{% include interactive-frame.html
  title="Tích phân đường"
  description="Đường đi từ A = 1,5 tới B = −1,5 với độ cong h; so sánh tích phân của z², eᶻ, z̄, 1/z, Re z và cận ML."
  path="interactives/chapter04/contour.html?tab=integral"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Chọn $$z^2$$, rồi $$e^z$$. Kéo $$h$$ từ $$-2{,}5$$ tới $$2{,}5$$. Giá trị tích phân là bao nhiêu, có đổi không?
2. Chọn $$\bar z$$. Đọc tích phân tại $$h=0{,}5$$ và $$h=2{,}5$$. Tích phân phụ thuộc $$h$$ theo quy luật nào? So với $$\operatorname{Re} z$$.
3. Chọn $$1/z$$. Đọc tích phân với $$h>0$$ và $$h<0$$. Điều gì xảy ra tại $$h=0$$?
4. Với $$1/z$$ và $$h=0{,}5$$, so sánh cận $$ML$$ với mô-đun của tích phân.

<details markdown="1">
<summary>Gợi ý</summary>

1. $$z^2$$: $$\dfrac{B^3-A^3}{3}=\dfrac{-3{,}375-3{,}375}{3}=-2{,}25$$. $$e^z$$: $$e^{-1{,}5}-e^{1{,}5}\approx-4{,}2586$$. Không đổi với mọi $$h$$ (Định lý 1 của bài 04-02).
2. $$h=0{,}5$$: $$1{,}9099i$$; $$h=2{,}5$$: $$9{,}5493i$$. Tích phân bằng $$\tfrac{12}{\pi}h\,i$$, tức $$2i$$ nhân diện tích (có dấu) giữa đường đi và đoạn $$[B,A]$$, đúng như công thức $$\oint\bar z\,dz=2i\,A(T)$$ ở bài 04-03. Với $$\operatorname{Re} z=\tfrac12(z+\bar z)$$ tích phân bằng một nửa, vì $$\int z\,dz$$ không phụ thuộc đường đi và bằng $$0$$ ở đây ($$A^2=B^2$$).
3. $$h>0$$: $$i\pi$$; $$h<0$$: $$-i\pi$$. Tại $$h=0$$ đường đi qua $$0$$ và tích phân không xác định. Hiệu $$2\pi i=\oint_{C(0,1)}dz/z$$.
4. $$M=2$$ (điểm gần gốc nhất là $$0{,}5i$$), $$L\approx3{,}1961$$, cận $$\approx6{,}39$$, lớn hơn $$\pi\approx3{,}14$$.

</details>

## Minh hoạ 2: chia tam giác Goursat

{% include interactive-frame.html
  title="Chia tam giác Goursat"
  description="Tăng số bước chia; bảng ghi |I(Tₙ)|, 4ⁿ|I(Tₙ)| và dₙ·pₙ."
  path="interactives/chapter04/contour.html?tab=goursat"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Chọn $$\bar z$$. Đọc tích phân trên $$\partial T$$ và cột $$4^n\lvert I(T_n)\rvert$$. Vì sao cột này không đổi?
2. Chọn $$z^2$$. Các giá trị trong bảng có độ lớn cỡ nào? Vì sao không đúng bằng $$0$$?
3. Chọn $$1/z$$. Theo dõi tam giác được chọn và cột $$\lvert I(T_n)\rvert$$. Bước nào của chứng minh Goursat không còn đúng?
4. Chọn $$\lvert z\rvert^2$$ và đặt $$n=7$$. Cột $$4^n\lvert I(T_n)\rvert$$ có vẻ tiến tới đâu?

<details markdown="1">
<summary>Gợi ý</summary>

1. $$10{,}64i$$: tam giác có diện tích $$5{,}32$$, và $$\oint\bar z\,dz=2i\cdot5{,}32$$. Mỗi tam giác con có diện tích bằng một phần tư, nên $$\lvert I(T_n)\rvert=10{,}64/4^n$$ và $$4^n\lvert I(T_n)\rvert=10{,}64$$ ở mọi bước.
2. Khoảng $$10^{-15}$$ đến $$10^{-17}$$: sai số làm tròn của số thực dấu phẩy động. Về lý thuyết mọi tích phân đều bằng $$0$$.
3. Tam giác được chọn luôn là tam giác chứa $$0$$, và $$\lvert I(T_n)\rvert=2\pi\approx6{,}2832$$ ở mọi bước. Bước 3 (xấp xỉ bậc nhất tại $$z_0$$) cần $$f$$ khả vi tại điểm giới hạn $$z_0=0$$, mà $$1/z$$ không xác định ở đó.
4. Khoảng $$22{,}6$$ và còn tăng chậm. Theo bài tập 6 của bài 04-03, $$I(T)=2i\iint_Tz\,dx\,dy\approx2i\,z_0A(T)$$ với tam giác nhỏ, nên giới hạn là $$2\lvert z_0\rvert\cdot5{,}32$$, với $$z_0$$ là điểm giới hạn (ở đây là đỉnh $$-1{,}7-1{,}3i$$, cho $$\approx22{,}77$$). Với hàm không chỉnh hình, $$I(T_n)$$ chỉ nhỏ cỡ diện tích $$4^{-n}$$, không nhỏ hơn, nên chứng minh không ép được về $$0$$.

</details>

## Minh hoạ 3: chỉ số

{% include interactive-frame.html
  title="Chỉ số của đường cong"
  description="Kéo điểm a; mũi tên từ a tới γ(t) quay; màu nền theo n(γ, a)."
  path="interactives/chapter04/contour.html?tab=winding"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với đường ốc sên Pascal và $$a=0{,}5$$, kéo $$t$$ từ $$0$$ tới $$1$$. Góc đã quay ở $$t=0{,}5$$ và $$t=1$$ là bao nhiêu?
2. Kéo $$a$$ ra vùng giữa hai vòng, rồi ra ngoài. Chỉ số đổi thế nào?
3. Chọn "Số tám". Chỉ số ở hai thuỳ là bao nhiêu? Vì sao khác dấu?
4. Chọn "Đường tròn đi 2 vòng". Vì sao có một dải hẹp chỉ số $$1$$ nằm giữa vùng chỉ số $$2$$ và vùng chỉ số $$0$$?

<details markdown="1">
<summary>Gợi ý</summary>

1. $$360^\circ$$ ở $$t=0{,}5$$ và $$720^\circ$$ ở $$t=1$$: chỉ số $$2$$ (Ví dụ 3 của bài 04-05). Tích phân số cho khoảng $$2{,}0001$$.
2. Giữa hai vòng: $$1$$; bên ngoài: $$0$$. Mỗi lần băng qua đường cong, chỉ số đổi đúng $$1$$.
3. Thuỳ trái $$1$$, thuỳ phải $$-1$$: đường cong đi thuỳ trái ngược chiều kim đồng hồ và thuỳ phải cùng chiều kim đồng hồ.
4. Đường vẽ bán kính tăng từ $$1{,}3$$ tới $$1{,}65$$ trong hai vòng rồi nối thẳng về điểm đầu. Điểm có mô-đun nhỏ hơn $$1{,}3$$ được quấn hai lần; điểm giữa vòng trong và vòng ngoài chỉ được quấn một lần.

</details>

## Minh hoạ 4: biến dạng đường cong

{% include interactive-frame.html
  title="Biến dạng đường cong"
  description="Kéo s để biến dạng; kéo điểm kỳ dị b; theo dõi (1/2πi)∮ f dz."
  path="interactives/chapter04/contour.html?tab=homotopy"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với $$f=\dfrac1z+\dfrac1{z-b}$$ và $$b=1{,}2+0{,}3i$$ (mặc định), kéo $$s$$ từ $$0$$ tới $$1$$. Giá trị $$\frac1{2\pi i}\oint f\,dz$$ đổi ở khoảng $$s$$ nào?
2. Chọn $$f=\dfrac1{z(z-b)}$$ và lặp lại. Giá trị trước và sau khi đường cong quét qua $$b$$ là bao nhiêu?
3. Kéo $$b$$ ra xa (chẳng hạn $$b=2{,}8$$). Giá trị còn đổi không?

<details markdown="1">
<summary>Gợi ý</summary>

1. Bằng $$1$$ khi $$s<0{,}441$$ và bằng $$2$$ khi $$s>0{,}441$$. Theo hướng của $$b$$ (góc $$\approx0{,}245$$ rad), bán kính của đường cong là $$0{,}5+1{,}6696\,s$$, bằng $$\lvert b\rvert\approx1{,}2369$$ tại $$s\approx0{,}4414$$.
2. $$f=\dfrac1b\Big(\dfrac1{z-b}-\dfrac1z\Big)$$, nên giá trị là $$\dfrac{n(\gamma_s,b)-n(\gamma_s,0)}{b}$$: trước là $$-\dfrac1b\approx-0{,}7843+0{,}1961i$$, sau là $$0$$. Đường cong quấn quanh cả hai điểm kỳ dị mà tích phân vẫn bằng $$0$$.
3. Không: bán kính lớn nhất của đường cong là $$2{,}5$$, nên với $$\lvert b\rvert>2{,}5$$ đường cong không bao giờ chạm $$b$$, và $$n(\gamma_s,b)=0$$ với mọi $$s$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Hàm có nguyên hàm: tích phân chỉ phụ thuộc hai đầu mút; $$1/z$$ cho các giá trị cách nhau $$2\pi i$$.
- Chứng minh Goursat ép tích phân về $$0$$ nhờ khả vi; với $$\bar z$$ hay $$1/z$$ phép chia không ép được.
- Chỉ số là số vòng quay của $$\gamma(t)-a$$, hằng trên mỗi thành phần của phần bù.
- Biến dạng liên tục tránh điểm kỳ dị giữ nguyên tích phân; với $$f=\sum_k\frac{c_k}{z-a_k}$$, $$\oint_\gamma f\,dz=2\pi i\sum_kc_k\,n(\gamma,a_k)$$.

</div>
