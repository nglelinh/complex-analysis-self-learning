---
layout: post
title: "Trường số phức"
chapter: '00'
order: 1
lang: vi
categories:
- chapter00
lesson_type: required
excerpt: "Dựng trường số phức từ các cặp số thực, kiểm tra các tiên đề trường, liên hợp, mô-đun, bất đẳng thức tam giác và lý do không thể sắp thứ tự tương thích."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- dựng trường số phức $$\mathbb{C}$$ từ $$\mathbb{R}^2$$ và chứng minh các tiên đề trường, kể cả phần tử nghịch đảo;
- tính thành thạo tổng, tích, thương, liên hợp, phần thực, phần ảo và mô-đun;
- chứng minh bất đẳng thức tam giác và các hệ quả, biết khi nào dấu bằng xảy ra;
- giải thích vì sao không thể sắp thứ tự $$\mathbb{C}$$ sao cho tương thích với phép toán.

</div>

## Vì sao cần số phức

Phương trình $$x^2+1=0$$ không có nghiệm thực, vì bình phương của mọi số thực đều không âm. Ta muốn một hệ số rộng hơn $$\mathbb{R}$$ vẫn giữ được các quy tắc quen thuộc của cộng và nhân, và trong đó phương trình này có nghiệm. Cách làm của thế kỷ XIX (Hamilton, 1837) là không "tưởng tượng" ra một số mới, mà xây dựng nó từ chính các cặp số thực. Cách xây dựng này cho thấy $$\mathbb{C}$$ nhất quán ngay khi $$\mathbb{R}$$ nhất quán, và biến "$$\sqrt{-1}$$" thành một đối tượng có định nghĩa chính xác.

## Định nghĩa $$\mathbb{C}$$ qua các cặp số thực

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Trường số phức).** Tập $$\mathbb{C}=\mathbb{R}^2=\{(a,b): a,b\in\mathbb{R}\}$$ với hai phép toán

$$
(a,b)+(c,d)=(a+c,\;b+d),\qquad (a,b)\cdot(c,d)=(ac-bd,\;ad+bc).
$$

Phần tử của $$\mathbb{C}$$ gọi là *số phức*. Ta đồng nhất số thực $$a$$ với cặp $$(a,0)$$ và đặt $$i=(0,1)$$. Khi đó mọi số phức viết duy nhất dưới dạng $$z=x+iy$$ với $$x,y\in\mathbb{R}$$.
</div>

Phép đồng nhất $$a\leftrightarrow(a,0)$$ tương thích với phép toán, vì $$(a,0)+(c,0)=(a+c,0)$$ và $$(a,0)(c,0)=(ac,0)$$. Với $$i=(0,1)$$ ta có

$$
i^2=(0,1)(0,1)=(0\cdot 0-1\cdot 1,\;0\cdot 1+1\cdot 0)=(-1,0)=-1,
$$

nên $$x^2+1=0$$ có nghiệm $$x=i$$ trong $$\mathbb{C}$$. Tích $$(x+iy)(u+iv)$$ khai triển theo luật phân phối và $$i^2=-1$$ cho đúng công thức trong định nghĩa, nên không cần nhớ công thức nhân của cặp số: chỉ cần nhân đa thức rồi thay $$i^2=-1$$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 ($$\mathbb{C}$$ là một trường).** Với hai phép toán trên, $$(\mathbb{C},+,\cdot)$$ là một trường: phép cộng và phép nhân đều giao hoán và kết hợp, có phần tử không $$0=(0,0)$$ và phần tử đơn vị $$1=(1,0)$$, mỗi $$z$$ có số đối $$-z$$, mỗi $$z\neq0$$ có nghịch đảo $$z^{-1}$$, và phép nhân phân phối đối với phép cộng. Cụ thể, với $$z=(a,b)\ne 0$$ nghịch đảo được cho bởi công thức sau:

$$
z^{-1}=\left(\frac{a}{a^2+b^2},\;\frac{-b}{a^2+b^2}\right),
$$

mẫu số khác $$0$$ vì $$z\ne0$$.

</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng chứng minh.** Phép cộng là phép cộng véc-tơ của $$\mathbb{R}^2$$, nên các tiên đề về cộng đến từ $$\mathbb{R}$$. Với phép nhân, ta kiểm tra bằng khai triển trực tiếp.

**Chứng minh.** Phép cộng giao hoán, kết hợp, có phần tử không $$(0,0)$$ và số đối $$(-a,-b)$$ vì các tính chất này đúng theo từng toạ độ.

Giao hoán của phép nhân: công thức $$(ac-bd,\,ad+bc)$$ không đổi khi hoán đổi $$(a,b)$$ và $$(c,d)$$. Phần tử đơn vị: $$(a,b)(1,0)=(a\cdot1-b\cdot0,\;a\cdot0+b\cdot1)=(a,b)$$.

Kết hợp: ta có

$$
\big((a,b)(c,d)\big)(e,f)=(ac-bd,\,ad+bc)(e,f)=\big(ace-bde-adf-bcf,\;acf-bdf+ade+bce\big),
$$

và

$$
(a,b)\big((c,d)(e,f)\big)=(a,b)(ce-df,\,cf+de)=\big(ace-adf-bcf-bde,\;acf+ade+bce-bdf\big).
$$

Hai vế bằng nhau từng toạ độ. Phân phối: $$(a,b)\big((c,d)+(e,f)\big)=(a(c+e)-b(d+f),\,a(d+f)+b(c+e))$$, và khai triển cho đúng $$(a,b)(c,d)+(a,b)(e,f)$$.

Nghịch đảo: nếu $$(a,b)\neq(0,0)$$ thì $$a^2+b^2>0$$ và

$$
(a,b)\left(\frac{a}{a^2+b^2},\frac{-b}{a^2+b^2}\right)=\left(\frac{a^2+b^2}{a^2+b^2},\;\frac{-ab+ba}{a^2+b^2}\right)=(1,0).
$$

</div>

## Liên hợp và mô-đun

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Phần thực, phần ảo, liên hợp, mô-đun).** Với $$z=x+iy$$ ($$x,y\in\mathbb{R}$$):

- $$\operatorname{Re} z=x$$ và $$\operatorname{Im} z=y$$ (đều là số thực);
- số phức liên hợp $$\bar z=x-iy$$;
- mô-đun $$\lvert z\rvert=\sqrt{x^2+y^2}\ge 0$$, tức khoảng cách từ điểm $$(x,y)$$ đến gốc.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tính chất của liên hợp và mô-đun).** Với mọi $$z,w\in\mathbb{C}$$:

1. $$\overline{z+w}=\bar z+\bar w$$, $$\overline{zw}=\bar z\,\bar w$$, $$\overline{\bar z}=z$$, và $$\overline{z/w}=\bar z/\bar w$$ nếu $$w\ne0$$;
2. $$z\bar z=\lvert z\rvert^2$$, $$\operatorname{Re} z=\dfrac{z+\bar z}{2}$$, $$\operatorname{Im} z=\dfrac{z-\bar z}{2i}$$;
3. $$\lvert zw\rvert=\lvert z\rvert\,\lvert w\rvert$$ và $$\lvert z/w\rvert=\lvert z\rvert/\lvert w\rvert$$ nếu $$w\ne0$$; $$\lvert\bar z\rvert=\lvert z\rvert$$;
4. $$z\ne0\implies z^{-1}=\bar z/\lvert z\rvert^2$$;
5. $$\lvert\operatorname{Re} z\rvert\le\lvert z\rvert$$, $$\lvert\operatorname{Im} z\rvert\le\lvert z\rvert$$ và $$\lvert z\rvert\le\lvert\operatorname{Re} z\rvert+\lvert\operatorname{Im} z\rvert$$.
</div>

<div class="textbook-proof" markdown="1">
Mục 1 và 2 suy ra bằng cách viết $$z=x+iy$$, $$w=u+iv$$ rồi khai triển; ví dụ $$\overline{zw}=(xu-yv)-i(xv+yu)=(x-iy)(u-iv)=\bar z\,\bar w$$ và $$z\bar z=(x+iy)(x-iy)=x^2+y^2$$. Mục 3: $$\lvert zw\rvert^2=zw\,\overline{zw}=(z\bar z)(w\bar w)=\lvert z\rvert^2\lvert w\rvert^2$$, rồi lấy căn bậc hai không âm. Mục 4 là hệ quả của $$z\bar z=\lvert z\rvert^2$$. Mục 5: $$\lvert x\rvert\le\sqrt{x^2+y^2}$$, tương tự cho $$y$$, và $$\sqrt{x^2+y^2}\le\lvert x\rvert+\lvert y\rvert$$ vì bình phương hai vế cho $$x^2+y^2\le x^2+2\lvert xy\rvert+y^2$$.
</div>

Mục 5 sẽ dùng nhiều lần: nó cho biết một dãy số phức hội tụ khi và chỉ khi phần thực và phần ảo của nó cùng hội tụ.

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Bất đẳng thức tam giác).** Với mọi $$z,w\in\mathbb{C}$$,

$$
\lvert z+w\rvert\le\lvert z\rvert+\lvert w\rvert,\qquad \big\lvert\lvert z\rvert-\lvert w\rvert\big\rvert\le\lvert z-w\rvert.
$$

Dấu bằng trong bất đẳng thức thứ nhất xảy ra khi và chỉ khi $$z=0$$ hoặc $$w=tz$$ với một số thực $$t\ge0$$, nghĩa là $$z,w$$ nằm trên cùng một tia xuất phát từ $$0$$.
</div>

<div class="textbook-proof" markdown="1">
Ta có

$$
\lvert z+w\rvert^2=(z+w)(\bar z+\bar w)=\lvert z\rvert^2+\lvert w\rvert^2+2\operatorname{Re}(z\bar w).
$$

Theo mục 5 của Định lý 2 và mục 3, $$\operatorname{Re}(z\bar w)\le\lvert z\bar w\rvert=\lvert z\rvert\lvert w\rvert$$. Do đó $$\lvert z+w\rvert^2\le(\lvert z\rvert+\lvert w\rvert)^2$$, rồi lấy căn bậc hai.

Dấu bằng xảy ra khi và chỉ khi $$\operatorname{Re}(z\bar w)=\lvert z\bar w\rvert$$, tức $$z\bar w$$ là số thực không âm. Nếu $$w\neq 0$$ thì $$z\bar w\ge0$$ tương đương $$z/w=z\bar w/\lvert w\rvert^2\ge0$$, nghĩa là $$z=tw$$ với $$t\ge0$$.

Bất đẳng thức thứ hai: áp dụng bất đẳng thức đầu cho $$z=(z-w)+w$$ được $$\lvert z\rvert-\lvert w\rvert\le\lvert z-w\rvert$$; hoán đổi vai trò của $$z$$ và $$w$$ được chiều ngược lại.
</div>

## Không có thứ tự tương thích trên $$\mathbb{C}$$

Trên $$\mathbb{R}$$ ta có thứ tự toàn phần tương thích với phép toán: $$a<b\Rightarrow a+c<b+c$$, và $$a<b,\,c>0\Rightarrow ac<bc$$. Câu hỏi tự nhiên là có thể sắp xếp $$\mathbb{C}$$ như vậy không.

<div class="textbook-theorem" markdown="1">
**Định lý 4.** Không tồn tại quan hệ thứ tự toàn phần $$\le$$ trên $$\mathbb{C}$$ thoả mãn đồng thời: (i) $$z\le w\Rightarrow z+u\le w+u$$; (ii) $$0\le z,\;0\le w\Rightarrow 0\le zw$$.
</div>

<div class="textbook-proof" markdown="1">
Giả sử có thứ tự như vậy. Ta chứng minh bình phương của mọi phần tử đều $$\ge0$$: nếu $$z\ge0$$ thì $$z^2\ge0$$ theo (ii); nếu $$z\le0$$ thì $$-z\ge0$$ theo (i), nên $$z^2=(-z)(-z)\ge0$$. Vì thứ tự là toàn phần nên một trong hai trường hợp xảy ra.

Áp dụng cho $$1=1^2$$ và $$-1=i^2$$ ta được $$1\ge0$$ và $$-1\ge0$$. Cộng $$1$$ vào hai vế của $$-1\ge0$$ (theo (i)) cho $$0\ge1$$. Cùng với $$1\ge0$$ suy ra $$1=0$$, mâu thuẫn.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Phản ví dụ cho giả thiết.** Thứ tự từ điển trên $$\mathbb{R}^2$$ ($$(a,b)<(c,d)$$ nếu $$a<c$$, hoặc $$a=c$$ và $$b<d$$) là thứ tự toàn phần và thoả (i). Nó vi phạm (ii): $$i=(0,1)>0$$ nhưng $$i\cdot i=(-1,0)<0$$. Vì vậy trong giải tích phức không viết $$z<w$$ cho số phức không thực; chỉ so sánh các mô-đun $$\lvert z\rvert<\lvert w\rvert$$ hoặc phần thực, phần ảo.
</div>

Một sự thật quan trọng về $$\mathbb{C}$$ mà ta chưa chứng minh được ở đây:

<div class="textbook-theorem" markdown="1">
**Định lý 5 (Định lý cơ bản của đại số; chứng minh ở Chương 05).** Mọi đa thức $$p(z)=a_nz^n+\dots+a_0$$ hệ số phức, bậc $$n\ge1$$, có ít nhất một nghiệm trong $$\mathbb{C}$$, và do đó có đúng $$n$$ nghiệm tính cả bội.
</div>

Chứng minh sẽ dùng định lý Liouville ở Chương 05. Điều này giải thích vì sao việc thêm một nghiệm $$i$$ của $$x^2+1$$ là đủ để *mọi* đa thức đều giải được.

## Ví dụ minh hoạ

<div class="textbook-example" markdown="1">
**Tích và thương.** Với $$z=2+3i$$ và $$w=1-4i$$:

$$
zw=2-8i+3i-12i^2=14-5i.
$$

Để tính $$\dfrac{3+4i}{1-2i}$$, nhân tử và mẫu với liên hợp của mẫu, $$1+2i$$, vì $$(1-2i)(1+2i)=5$$:

$$
\frac{3+4i}{1-2i}=\frac{(3+4i)(1+2i)}{5}=\frac{3+6i+4i-8}{5}=\frac{-5+10i}{5}=-1+2i.
$$

Kiểm tra: $$(-1+2i)(1-2i)=-1+2i+2i-4i^2=3+4i$$.
</div>

<div class="textbook-example" markdown="1">
**Căn bậc hai của số phức.** Tìm $$z=x+iy$$ sao cho $$z^2=3+4i$$. So sánh phần thực và phần ảo của $$x^2-y^2+2ixy=3+4i$$ ta được $$x^2-y^2=3$$ và $$xy=2$$. Từ $$\lvert z\rvert^2=\lvert 3+4i\rvert=5$$ ta có $$x^2+y^2=5$$, suy ra $$x^2=4$$, $$y^2=1$$, và $$xy=2>0$$ nên $$z=\pm(2+i)$$. Thật vậy $$(2+i)^2=4+4i-1=3+4i$$.
</div>

<div class="textbook-example" markdown="1">
**Luỹ thừa của $$i$$.** Vì $$i^4=1$$, chỉ cần số dư của số mũ khi chia cho $$4$$: $$i^{2023}=i^{4\cdot505+3}=i^3=-i$$. Tổng $$1+i+i^2+\dots+i^{100}$$ là cấp số nhân có $$101$$ số hạng:

$$
\frac{i^{101}-1}{i-1}=\frac{i-1}{i-1}=1.
$$

</div>

## Minh hoạ

Kéo hai điểm $$z_1$$, $$z_2$$ trong mặt phẳng để xem tổng, hiệu, tích và thương; chú ý phép cộng là cộng véc-tơ còn phép nhân thay đổi cả độ dài lẫn góc.

{% include interactive-frame.html
  title="Phép toán trên mặt phẳng phức"
  description="Kéo z₁, z₂ hoặc nhập số; chọn phép cộng, trừ, nhân, chia."
  path="interactives/chapter00/complex_plane.html?tab=arith"
  height="640px"
%}

## Bài tập

1. Tính $$(1+2i)(3-i)$$ và $$\dfrac{2-i}{1+3i}$$.
2. Chứng minh đẳng thức hình bình hành $$\lvert z+w\rvert^2+\lvert z-w\rvert^2=2\lvert z\rvert^2+2\lvert w\rvert^2$$ và kiểm tra với $$z=1+2i$$, $$w=3-i$$.
3. Tìm mọi số phức $$z$$ sao cho $$z^2=-5+12i$$.
4. Chứng minh rằng nếu $$\lvert a\rvert<1$$ và $$\lvert b\rvert<1$$ thì $$\left\lvert\dfrac{a-b}{1-\bar a b}\right\rvert<1$$. *Gợi ý:* tính $$\lvert1-\bar ab\rvert^2-\lvert a-b\rvert^2$$.
5. Tính $$i^{2023}$$ và $$\sum_{k=0}^{100}i^k$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$(1+2i)(3-i)=3-i+6i-2i^2=5+5i$$. Với phép chia: $$\dfrac{2-i}{1+3i}=\dfrac{(2-i)(1-3i)}{10}=\dfrac{2-6i-i+3i^2}{10}=\dfrac{-1-7i}{10}$$.
2. Khai triển $$\lvert z\pm w\rvert^2=\lvert z\rvert^2+\lvert w\rvert^2\pm2\operatorname{Re}(z\bar w)$$ rồi cộng lại. Số liệu: $$\lvert z\rvert^2=5$$, $$\lvert w\rvert^2=10$$, $$\lvert z+w\rvert^2=\lvert4+i\rvert^2=17$$, $$\lvert z-w\rvert^2=\lvert-2+3i\rvert^2=13$$, và $$17+13=30=2(5+10)$$.
3. Đặt $$z=x+iy$$: $$x^2-y^2=-5$$, $$xy=6$$, $$x^2+y^2=\lvert-5+12i\rvert=13$$. Suy ra $$x^2=4$$, $$y^2=9$$, $$xy>0$$, nên $$z=\pm(2+3i)$$. Kiểm tra $$(2+3i)^2=4+12i-9=-5+12i$$.
4. Khai triển $$\lvert1-\bar ab\rvert^2-\lvert a-b\rvert^2=1+\lvert a\rvert^2\lvert b\rvert^2-\lvert a\rvert^2-\lvert b\rvert^2=(1-\lvert a\rvert^2)(1-\lvert b\rvert^2)>0$$. Vậy $$\lvert a-b\rvert<\lvert1-\bar ab\rvert$$, và mẫu khác $$0$$.
5. $$i^{2023}=i^3=-i$$ (vì $$2023=4\cdot505+3$$). Tổng $$\sum_{k=0}^{100}i^k=\dfrac{i^{101}-1}{i-1}=1$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$\mathbb{C}=\mathbb{R}^2$$ với $$(a,b)(c,d)=(ac-bd,ad+bc)$$ là một trường; $$i=(0,1)$$ thoả $$i^2=-1$$ và $$z^{-1}=\bar z/\lvert z\rvert^2$$.
- $$\lvert zw\rvert=\lvert z\rvert\lvert w\rvert$$, $$z\bar z=\lvert z\rvert^2$$ và bất đẳng thức tam giác $$\lvert z+w\rvert\le\lvert z\rvert+\lvert w\rvert$$.
- Không có thứ tự toàn phần tương thích trên $$\mathbb{C}$$; mọi đa thức bậc $$n\ge1$$ có nghiệm phức (chứng minh ở Chương 05).

</div>

Bài sau biểu diễn số phức bằng toạ độ cực, nhờ đó phép nhân trở thành phép quay kèm co giãn.
