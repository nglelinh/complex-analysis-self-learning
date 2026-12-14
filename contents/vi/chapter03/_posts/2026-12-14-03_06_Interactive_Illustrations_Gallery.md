---
layout: post
title: "Thư viện Minh hoạ"
chapter: '03'
order: 6
lang: vi
categories:
- chapter03
lesson_type: optional
excerpt: "Bốn Minh hoạ của Chương 03: ảnh của lưới qua e^z, sin z, cosh z; nhánh và lát cắt của log, căn, Arcsin, Arctan; mặt Riemann của log; các tầng của z^a. Mỗi Minh hoạ kèm câu hỏi khám phá có gợi ý."
---

Chương 03 xoay quanh một ý: hàm mũ lặp lại sau mỗi bước $$2\pi i$$, nên các hàm ngược của nó (logarit, luỹ thừa, căn, hàm lượng giác ngược) chỉ trở thành hàm khi ta chọn nhánh và đặt lát cắt. Bốn Minh hoạ dưới đây cho bạn thấy điều đó bằng mắt và bằng số.

## Những điều cần quan sát

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** Sau khi thử các Minh hoạ dưới đây, bạn nên thấy được:

1. $$e^z$$ biến đường dọc thành đường tròn, đường ngang thành tia; một dải cao $$2\pi$$ phủ mặt phẳng thủng đúng một lần, dải cao hơn thì phủ lặp.
2. $$\sin z$$ biến đường ngang thành elip và đường dọc thành hyperbol, cùng tiêu điểm $$\pm1$$.
3. Màu của một nhánh chỉ đổi đột ngột trên lát cắt; bước nhảy của $$\log$$ là $$2\pi i$$, của $$\sqrt{\cdot}$$ là đổi dấu.
4. Đi một vòng quanh gốc, $$\log z$$ leo lên một tầng; tầng $$k$$ đổi khi điểm băng qua lát cắt, không phải khi nó quay về điểm xuất phát.
5. Với $$a=p/q$$, giá trị của $$z^a$$ quay về sau đúng $$q$$ vòng; với $$a$$ vô tỷ thì không bao giờ.
</div>

## Minh hoạ 1: ảnh của lưới

{% include interactive-frame.html
  title="Ảnh của lưới qua e^z, sin z, cosh z"
  description="Lưới chữ nhật (trên) và ảnh của nó (dưới); kéo điểm vàng và đổi kích thước hình chữ nhật."
  path="interactives/chapter03/elementary.html?tab=grid"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với $$e^z$$ và hình chữ nhật mặc định $$[-1,1]\times[-\pi,\pi]$$, ảnh là hình gì? Đếm số điểm có cùng ảnh với $$z_0$$.
2. Kéo chiều cao $$h$$ lên khoảng $$3\pi\approx9{,}42$$. Số lớp phủ là bao nhiêu? Đặt $$z_0$$ gần $$0{,}5-2i$$ và đọc số điểm cùng ảnh. Vì sao đặt ở $$0{,}5+i$$ thì chỉ có một?
3. Chọn $$\sin z$$. Hình chữ nhật mặc định $$[-\tfrac\pi2,\tfrac\pi2]\times[0,2]$$ có ảnh là gì? Cạnh trên $$y=2$$ biến thành đường nào?
4. Vẫn với $$\sin z$$, đặt $$a=\pi$$, $$y_0=-2$$, $$h=4$$. Số điểm cùng ảnh với $$z_0=0{,}6+0{,}8i$$ là bao nhiêu, và đó là những điểm nào?

<details markdown="1">
<summary>Gợi ý</summary>

1. Vành khăn $$e^{-1}\le\lvert w\rvert\le e$$, phủ đúng một lần (Định lý 4 của bài 03-01). Minh hoạ ghi $$1$$ điểm.
2. $$h/2\pi\approx1{,}5$$ nên số lớp phủ tối đa là $$2$$. Tại $$0{,}5-2i$$ có thêm điểm $$0{,}5+(2\pi-2)i\approx0{,}5+4{,}28i$$ nằm trong hình chữ nhật $$[-\pi,2\pi]$$ theo phương dọc: Minh hoạ ghi $$2$$. Tại $$0{,}5+i$$, hai điểm $$0{,}5+(1\pm2\pi)i$$ đều nằm ngoài khoảng đó.
3. Nửa trên của miền elip $$\dfrac{u^2}{\cosh^22}+\dfrac{v^2}{\sinh^22}\le1$$; cạnh trên thành nửa trên của elip bán trục $$\cosh2\approx3{,}762$$ và $$\sinh2\approx3{,}627$$. Hai cạnh đứng $$x=\pm\tfrac\pi2$$ thành các đoạn $$[1;\cosh2]$$ và $$[-\cosh2;-1]$$ trên trục thực.
4. $$2$$ điểm: $$z_0$$ và $$\pi-z_0\approx2{,}542-0{,}8i$$, vì $$\sin(\pi-z)=\sin z$$ (bài tập 3 của bài 03-02).

</details>

## Minh hoạ 2: nhánh và lát cắt

{% include interactive-frame.html
  title="Nhánh và lát cắt"
  description="Tô màu theo giá trị của nhánh; kéo điểm dò, đọc giá trị ở hai bờ lát cắt."
  path="interactives/chapter03/elementary.html?tab=cut"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với $$\log z$$ và $$\alpha=-180^\circ$$ (nhánh chính), điểm dò ở $$-1{,}2+0{,}25i$$. Đọc hai bờ và bước nhảy. Đưa điểm dò xuống $$-1{,}2-0{,}25i$$, rồi đặt $$\alpha=90^\circ$$: giá trị đổi thế nào?
2. Chọn $$\sqrt z$$ rồi $$\sqrt[3]{z}$$, điểm dò gần $$-1{,}2$$. Hai bờ liên hệ với nhau thế nào?
3. Chọn $$\sqrt{z-1}\sqrt{z+1}$$. Đọc giá trị tại $$2i$$ và hai bờ gần $$0{,}5$$. Chuyển sang $$\sqrt{1-z^2}$$ và đọc lại tại $$2i$$.
4. Chọn $$\operatorname{Arcsin} z$$, điểm dò gần $$1{,}6+0{,}2i$$. Bờ nào khớp với giá trị SymPy cho $$\operatorname{Arcsin}1{,}6$$?
5. Chọn $$\operatorname{Arctan} z$$, điểm dò gần $$0{,}2+1{,}6i$$. Bước nhảy bằng bao nhiêu?

<details markdown="1">
<summary>Gợi ý</summary>

1. Bờ trên $$\ln1{,}2+i\pi\approx0{,}1823+3{,}1416i$$, bờ dưới $$0{,}1823-3{,}1416i$$, bước nhảy $$2\pi i\approx6{,}2832i$$. Tại $$-1{,}2-0{,}25i$$ nhánh chính cho $$0{,}2036-2{,}9362i$$; với $$\alpha=90^\circ$$ (argument trong $$(\tfrac\pi2,\tfrac{5\pi}2]$$) giá trị là $$0{,}2036+3{,}3470i$$, lớn hơn đúng $$2\pi i$$. Nửa trục âm không còn là lát cắt, nên bảng ghi "không có".
2. $$\sqrt z$$: hai bờ $$\pm1{,}0954i$$, đối nhau (thừa số $$e^{i\pi}=-1$$). $$\sqrt[3]z$$: hai bờ $$0{,}5313\pm0{,}9203i$$, bờ dưới bằng bờ trên nhân $$e^{-2\pi i/3}$$.
3. $$\sqrt{z-1}\sqrt{z+1}$$ tại $$2i$$ bằng $$2{,}2361i=i\sqrt5$$; hai bờ tại $$0{,}5$$ là $$\pm0{,}8660i$$ (Ví dụ 5 của bài 03-04). $$\sqrt{1-z^2}$$ tại $$2i$$ bằng $$\sqrt5\approx2{,}2361$$: trên nửa trên, nhánh thứ nhất bằng $$i$$ nhân nhánh thứ hai.
4. Bờ trên $$1{,}5708+1{,}0470i$$, bờ dưới $$1{,}5708-1{,}0470i$$. SymPy và mpmath trả về bờ dưới (giống $$\operatorname{Arcsin}2$$ ở Ví dụ 2 của bài 03-05); cmath với $$1{,}6+0i$$ trả về bờ trên.
5. Bờ phải $$1{,}5708+0{,}7332i$$, bờ trái $$-1{,}5708+0{,}7332i$$: bước nhảy $$\pi$$, phần ảo $$\tfrac12\ln\tfrac{2{,}6}{0{,}6}\approx0{,}7332$$ liên tục.

</details>

## Minh hoạ 3: mặt Riemann của log

{% include interactive-frame.html
  title="Mặt Riemann của log"
  description="Kéo góc đã đi; điểm vàng leo trên mặt xoắn ốc, hình chiếu của nó quay trên mặt phẳng z."
  path="interactives/chapter03/elementary.html?tab=surface"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Điểm xuất phát là $$e^{i\pi/6}$$. Đặt góc đã đi bằng $$360^\circ$$ rồi $$-360^\circ$$. Đọc giá trị $$\log$$ theo dõi liên tục, $$\operatorname{Log} z$$ và tầng $$k$$.
2. Đặt góc đã đi bằng $$150^\circ$$ rồi $$151^\circ$$. Tầng $$k$$ đổi ở đâu, và vì sao?
3. Vì sao không thể vẽ mặt này trong mặt phẳng mà không cắt?

<details markdown="1">
<summary>Gợi ý</summary>

1. Với $$360^\circ$$: $$z$$ quay về $$e^{i\pi/6}$$, giá trị theo dõi là $$i(\tfrac\pi6+2\pi)\approx6{,}8068i$$, $$\operatorname{Log} z=0{,}5236i$$, tầng $$k=1$$. Với $$-360^\circ$$: $$-5{,}7596i$$, tầng $$k=-1$$.
2. Tại $$150^\circ$$ điểm ở $$z=-1$$, giá trị $$i\pi$$ trùng nhánh chính, $$k=0$$. Tại $$151^\circ$$ điểm vừa băng qua nửa trục âm: giá trị theo dõi là $$3{,}1590i$$, còn $$\operatorname{Log} z=-3{,}1241i$$, nên $$k=1$$. Chỉ số tầng là quy ước của nhánh chính: nó đổi khi băng qua lát cắt.
3. Trên mặt phẳng $$z$$, điểm $$e^{i\pi/6}$$ ứng với vô số điểm trên mặt (một điểm mỗi tầng). Muốn biến $$\log$$ thành hàm đơn trị liên tục, ta phải hoặc cắt mặt phẳng (lát cắt), hoặc thay mặt phẳng bằng chính mặt xoắn ốc này: đó là ý của Riemann (Chương 12).

</details>

## Minh hoạ 4: các tầng của $$z^a$$

{% include interactive-frame.html
  title="Các tầng của z^a"
  description="Chọn số mũ a và kéo góc đã đi; theo dõi giá trị của z^a qua từng vòng."
  path="interactives/chapter03/elementary.html?tab=sheets"
  height="660px"
%}

**Câu hỏi khám phá.**

1. Với $$a=\tfrac12$$, đặt góc đã đi $$360^\circ$$ rồi $$720^\circ$$. So sánh giá trị theo dõi với giá trị chính.
2. Với $$a=\tfrac13$$ và $$a=\tfrac25$$, cần bao nhiêu vòng để quay về giá trị ban đầu? Đọc thừa số mỗi vòng.
3. Với $$a=\sqrt2-1$$, giá trị có bao giờ quay về không? Các chấm xám phân bố thế nào?

<details markdown="1">
<summary>Gợi ý</summary>

1. Ban đầu giá trị là $$e^{i\pi/12}\approx0{,}9659+0{,}2588i$$. Sau một vòng: $$-0{,}9659-0{,}2588i$$, đối của giá trị chính ($$k=1$$). Sau hai vòng: quay về ($$k=2$$, $$k\bmod2=0$$).
2. $$a=\tfrac13$$: thừa số $$e^{2\pi i/3}=-0{,}5+0{,}866i$$, quay về sau $$3$$ vòng. $$a=\tfrac25$$: thừa số $$e^{4\pi i/5}\approx-0{,}809+0{,}588i$$, quay về sau $$5$$ vòng (Định lý 1 của bài 03-04). Mỗi vòng điểm vàng quay thêm $$144^\circ$$ trên đường tròn, tức nhảy cách một chấm, và sau $$5$$ vòng đã đi qua cả năm chấm.
3. Không: $$e^{2\pi i(\sqrt2-1)m}=1$$ chỉ khi $$m=0$$. Minh hoạ vẽ $$40$$ giá trị đầu; chúng rải dần quanh đường tròn và không chấm nào trùng chấm nào.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Hàm mũ phủ mặt phẳng thủng một lần trên mỗi dải cao $$2\pi$$; $$\sin z$$ cho lưới elip và hyperbol cùng tiêu điểm.
- Một nhánh liên tục ở mọi nơi trừ lát cắt; bước nhảy qua lát cắt cho biết loại đa trị: $$2\pi i$$ với $$\log$$, nhân $$e^{2\pi ia}$$ với $$z^a$$, $$\pi$$ với $$\operatorname{Arctan}$$.
- Theo dõi liên tục quanh điểm rẽ nhánh đưa giá trị sang tầng khác; mặt Riemann gom mọi tầng thành một mặt.
- Số vòng để quay về giá trị ban đầu là mẫu số $$q$$ của $$a=p/q$$.

</div>
