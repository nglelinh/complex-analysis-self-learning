---
layout: post
title: "Đạo hàm phức"
chapter: '02'
order: 1
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Định nghĩa đạo hàm phức, hàm chỉnh hình, các quy tắc tính và quy tắc dây chuyền; phản ví dụ z̄ và |z|² chỉ khả vi tại một điểm."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính đạo hàm phức theo định nghĩa và bằng các quy tắc tính;
- chứng minh quy tắc dây chuyền và công thức đạo hàm của hàm ngược;
- chứng minh $$\bar z$$ không khả vi tại điểm nào và $$\lvert z\rvert^2$$ chỉ khả vi tại $$0$$;
- chứng minh hàm có đạo hàm bằng $$0$$ trên một miền là hàm hằng.

</div>

Định nghĩa đạo hàm phức chép nguyên văn định nghĩa của giải tích một biến: giới hạn của tỉ số hiệu. Điểm khác duy nhất là số gia $$h$$ được phép tiến về $$0$$ theo mọi hướng trong mặt phẳng. Điều kiện nghe nhỏ này hoá ra rất chặt: các chương sau sẽ chứng minh hàm khả vi phức trên một tập mở thì khả vi vô hạn lần và bằng tổng chuỗi Taylor của nó, điều hoàn toàn sai với hàm thực.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đạo hàm phức, hàm chỉnh hình).** Cho $$\Omega\subset\mathbb{C}$$ mở, $$f:\Omega\to\mathbb{C}$$ và $$z_0\in\Omega$$. Hàm $$f$$ *khả vi phức* tại $$z_0$$ nếu giới hạn

$$
f'(z_0)=\lim_{h\to0}\frac{f(z_0+h)-f(z_0)}{h}\qquad(h\in\mathbb{C},\ h\ne0)
$$

tồn tại. $$f$$ *chỉnh hình* (holomorphic) trên $$\Omega$$ nếu $$f$$ khả vi phức tại mọi điểm của $$\Omega$$; $$f$$ chỉnh hình tại $$z_0$$ nếu nó chỉnh hình trên một đĩa quanh $$z_0$$. Hàm chỉnh hình trên cả $$\mathbb{C}$$ gọi là *hàm nguyên* (entire).
</div>

Chú ý: "chỉnh hình tại $$z_0$$" đòi hỏi khả vi trên cả một lân cận, mạnh hơn "khả vi tại $$z_0$$". Ví dụ ở dưới cho thấy hai khái niệm khác nhau.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Xấp xỉ tuyến tính).** $$f$$ khả vi phức tại $$z_0$$ với đạo hàm $$a$$ khi và chỉ khi

$$
f(z_0+h)=f(z_0)+ah+\varepsilon(h)h,\qquad \varepsilon(h)\to0\ \text{khi}\ h\to0 .
$$

Đặc biệt, hàm khả vi phức tại $$z_0$$ thì liên tục tại $$z_0$$.
</div>

<div class="textbook-proof" markdown="1">
Đặt $$\varepsilon(h)=\dfrac{f(z_0+h)-f(z_0)}{h}-a$$ với $$h\ne0$$ và $$\varepsilon(0)=0$$; hai phát biểu đều nói $$\varepsilon(h)\to0$$. Khi đó $$f(z_0+h)-f(z_0)=(a+\varepsilon(h))h\to0$$.
</div>

Mệnh đề 1 nói rằng gần $$z_0$$, $$f$$ xấp xỉ bởi ánh xạ $$h\mapsto ah$$: nhân với một số phức, tức là *quay góc $$\arg a$$ và co giãn $$\lvert a\rvert$$ lần*. Ý nghĩa hình học này là nội dung của bài 02-03.

## Các quy tắc tính

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Quy tắc tính).** Nếu $$f,g$$ khả vi phức tại $$z_0$$ thì $$f\pm g$$, $$fg$$ và (khi $$g(z_0)\ne0$$) $$f/g$$ khả vi phức tại $$z_0$$, với

$$
(fg)'=f'g+fg',\qquad \Big(\frac fg\Big)'=\frac{f'g-fg'}{g^2}.
$$

Đặc biệt, $$(z^n)'=nz^{n-1}$$ với mọi $$n\in\mathbb{Z}$$ ($$z\ne0$$ khi $$n<0$$); mọi đa thức là hàm nguyên và hàm hữu tỉ $$P/Q$$ chỉnh hình trên $$\{Q\ne0\}$$.
</div>

<div class="textbook-proof" markdown="1">
Chứng minh giống hệt trường hợp thực, vì chỉ dùng đại số của tỉ số hiệu và tính liên tục (Mệnh đề 1). Với tích:

$$
\frac{f(z_0+h)g(z_0+h)-f(z_0)g(z_0)}{h}=\frac{f(z_0+h)-f(z_0)}{h}\,g(z_0+h)+f(z_0)\,\frac{g(z_0+h)-g(z_0)}{h}\to f'(z_0)g(z_0)+f(z_0)g'(z_0).
$$

Với thương, áp dụng quy tắc tích cho $$f\cdot(1/g)$$ và tính $$(1/g)'$$: $$\dfrac{1}{h}\Big(\dfrac{1}{g(z_0+h)}-\dfrac{1}{g(z_0)}\Big)=-\dfrac{g(z_0+h)-g(z_0)}{h}\cdot\dfrac{1}{g(z_0+h)g(z_0)}\to-\dfrac{g'(z_0)}{g(z_0)^2}$$. Công thức $$(z^n)'=nz^{n-1}$$ với $$n\ge1$$ suy ra bằng quy nạp từ quy tắc tích và $$z'=1$$; với $$n<0$$ dùng quy tắc thương.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Quy tắc dây chuyền).** Nếu $$g$$ khả vi phức tại $$z_0$$ và $$f$$ khả vi phức tại $$g(z_0)$$ thì $$f\circ g$$ khả vi phức tại $$z_0$$ và $$(f\circ g)'(z_0)=f'(g(z_0))\,g'(z_0)$$.
</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng chứng minh.** Viết tỉ số hiệu thành tích hai tỉ số hiệu thì gặp khó khi $$g(z_0+h)=g(z_0)$$; dạng xấp xỉ tuyến tính tránh được việc chia cho $$0$$.

Đặt $$w_0=g(z_0)$$. Theo Mệnh đề 1, $$f(w_0+k)=f(w_0)+(f'(w_0)+\eta(k))k$$ với $$\eta(k)\to0$$, $$\eta(0)=0$$. Thay $$k=g(z_0+h)-w_0$$, đại lượng này tiến về $$0$$ khi $$h\to0$$:

$$
\frac{f(g(z_0+h))-f(g(z_0))}{h}=\big(f'(w_0)+\eta(k)\big)\,\frac{g(z_0+h)-g(z_0)}{h}\ \longrightarrow\ f'(w_0)\,g'(z_0),
$$

vì $$\eta(k)\to0$$ (do $$k\to0$$ và $$\eta$$ liên tục tại $$0$$).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 4 (Đạo hàm của hàm ngược).** Cho $$f$$ chỉnh hình trên tập mở $$\Omega$$, $$V$$ mở, $$g:V\to\Omega$$ liên tục với $$f(g(w))=w$$ trên $$V$$. Nếu $$f'(g(w_0))\ne0$$ thì $$g$$ khả vi phức tại $$w_0$$ và $$g'(w_0)=\dfrac{1}{f'(g(w_0))}$$.
</div>

<div class="textbook-proof" markdown="1">
Đặt $$z_0=g(w_0)$$, $$z=g(w)$$. Vì $$f(g(w))=w$$ nên $$g$$ đơn ánh, và $$z\ne z_0$$ khi $$w\ne w_0$$. Do $$g$$ liên tục, $$z\to z_0$$ khi $$w\to w_0$$. Vậy

$$
\frac{g(w)-g(w_0)}{w-w_0}=\frac{z-z_0}{f(z)-f(z_0)}=\Big(\frac{f(z)-f(z_0)}{z-z_0}\Big)^{-1}\to\frac{1}{f'(z_0)} .
$$

</div>

Định lý 4 sẽ cho đạo hàm của nhánh logarit và căn bậc $$n$$ ở Chương 03.

## Phản ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 1 ($$\bar z$$ không khả vi tại điểm nào).** Với $$f(z)=\bar z$$: $$\dfrac{f(z_0+h)-f(z_0)}{h}=\dfrac{\bar h}{h}$$. Khi $$h=t\in\mathbb{R}$$ tỉ số bằng $$1$$, khi $$h=it$$ tỉ số bằng $$-1$$. Giới hạn không tồn tại tại bất kỳ $$z_0$$ nào (bài 01-03, Ví dụ 2). Cũng vậy với $$\operatorname{Re}z$$ (tỉ số $$\operatorname{Re}h/h$$ bằng $$1$$ hoặc $$0$$) và $$\operatorname{Im}z$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 ($$\lvert z\rvert^2$$ chỉ khả vi tại $$0$$).** Với $$f(z)=z\bar z$$:

$$
\frac{f(z_0+h)-f(z_0)}{h}=\frac{(z_0+h)(\bar z_0+\bar h)-z_0\bar z_0}{h}=\bar z_0+\bar h+z_0\frac{\bar h}{h}.
$$

Khi $$h\to0$$, hai số hạng đầu tiến về $$\bar z_0$$, còn $$z_0\bar h/h$$ có giới hạn khi và chỉ khi $$z_0=0$$. Vậy $$\lvert z\rvert^2$$ khả vi phức đúng tại $$z_0=0$$ (với đạo hàm $$0$$) và không chỉnh hình tại điểm nào, kể cả tại $$0$$. Trong khi đó, như một hàm $$\mathbb{R}^2\to\mathbb{R}$$, $$x^2+y^2$$ là đa thức, khả vi vô hạn lần. Khả vi phức đòi hỏi nhiều hơn khả vi thực; bài 02-02 và 02-06 nói chính xác đòi hỏi thêm điều gì.
</div>

## Đạo hàm bằng không

<div class="textbook-theorem" markdown="1">
**Định lý 5 (Đạo hàm bằng không trên miền).** Nếu $$f$$ chỉnh hình trên miền $$\Omega$$ và $$f'\equiv0$$ thì $$f$$ là hằng.
</div>

<div class="textbook-proof" markdown="1">
Cố định $$z\in\Omega$$. Trên một đoạn nằm ngang $$t\mapsto z+t$$ trong $$\Omega$$, hàm $$\varphi(t)=f(z+t)$$ có $$\varphi'(t)=f'(z+t)\cdot1=0$$ (quy tắc dây chuyền với $$t$$ thực), nên phần thực và phần ảo của $$\varphi$$ là hằng theo định lý giá trị trung bình. Trên đoạn thẳng đứng $$t\mapsto z+it$$, $$\psi'(t)=if'(z+it)=0$$, cũng hằng. Theo Định lý 6 của bài 01-01, hai điểm bất kỳ của miền nối được bằng đường gấp khúc gồm các đoạn ngang và dọc, nên $$f$$ nhận cùng một giá trị.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 6.** Nếu $$f,g$$ chỉnh hình trên miền $$\Omega$$ và $$f'=g'$$ thì $$f-g$$ là hằng. Giả thiết miền là cần: trên $$D(0,1)\cup D(3,1)$$, hàm bằng $$0$$ trên đĩa thứ nhất và $$1$$ trên đĩa thứ hai có đạo hàm bằng $$0$$ nhưng không hằng.
</div>

## Ví dụ tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $$f(z)=\dfrac{2z+1}{z^2+1}$$ chỉnh hình trên $$\mathbb{C}\setminus\{\pm i\}$$ và

$$
f'(z)=\frac{2(z^2+1)-(2z+1)\cdot2z}{(z^2+1)^2}=\frac{-2z^2-2z+2}{(z^2+1)^2}.
$$

Tại $$z=1$$: $$f'(1)=\dfrac{-2}{4}=-\dfrac12$$, khớp với tính số $$\dfrac{f(1+h)-f(1)}{h}$$ với $$h=10^{-6}e^{i\pi/3}$$ (bất kỳ hướng nào).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (giới hạn dạng $$0/0$$).** Nếu $$f(z_0)=g(z_0)=0$$ và $$g'(z_0)\ne0$$ thì $$\lim_{z\to z_0}\dfrac{f(z)}{g(z)}=\dfrac{f'(z_0)}{g'(z_0)}$$, vì $$\dfrac{f(z)}{g(z)}=\dfrac{(f(z)-f(z_0))/(z-z_0)}{(g(z)-g(z_0))/(z-z_0)}$$. Chẳng hạn $$\lim_{z\to i}\dfrac{z^{10}+1}{z^6+1}=\dfrac{10i^9}{6i^5}=\dfrac{10i}{6i}=\dfrac53$$.
</div>

## Minh hoạ

Thẻ "Hình vuông nhỏ" vẽ một ô vuông nhỏ quanh $$z_0$$ và ảnh của nó qua $$f$$. Với hàm chỉnh hình, ảnh gần như là ô vuông đã quay và co giãn theo $$f'(z_0)$$; với $$\bar z$$ hay $$\lvert z\rvert^2$$ thì không.

{% include interactive-frame.html
  title="Đạo hàm phức và ảnh của ô vuông nhỏ"
  description="Chọn hàm, kéo z₀ và đổi cỡ ô; so sánh ảnh thật của ô vuông với ảnh qua phép nhân với f′(z₀)."
  path="interactives/chapter02/holomorphic.html?tab=square"
  height="660px"
%}

## Bài tập

1. Tính đạo hàm của $$(z^3-2z)^5$$ và $$\dfrac{z}{(z-1)^2}$$.
2. Chứng minh $$f(z)=z\operatorname{Re}z$$ khả vi phức chỉ tại $$z=0$$.
3. Chứng minh $$f(z)=\bar z^2$$ khả vi phức chỉ tại $$z=0$$.
4. Tính $$\lim_{z\to e^{i\pi/4}}\dfrac{z^4+1}{z-e^{i\pi/4}}$$.
5. Cho $$f$$ chỉnh hình trên miền $$\Omega$$ và $$f$$ chỉ nhận giá trị thực. Dùng định nghĩa đạo hàm theo hai hướng, chứng minh $$f'\equiv0$$ và suy ra $$f$$ hằng.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$5(z^3-2z)^4(3z^2-2)$$. $$\Big(\dfrac{z}{(z-1)^2}\Big)'=\dfrac{(z-1)^2-2z(z-1)}{(z-1)^4}=\dfrac{-z-1}{(z-1)^3}$$.
2. $$\dfrac{f(z_0+h)-f(z_0)}{h}=\operatorname{Re}z_0+\operatorname{Re}h+z_0\dfrac{\operatorname{Re}h}{h}$$. Số hạng cuối có giới hạn khi $$h\to0$$ chỉ khi $$z_0=0$$ (với $$h$$ thực bằng $$z_0$$, với $$h$$ thuần ảo bằng $$0$$).
3. $$\dfrac{(\bar z_0+\bar h)^2-\bar z_0^2}{h}=2\bar z_0\dfrac{\bar h}{h}+\dfrac{\bar h^2}{h}$$; số hạng thứ hai tiến về $$0$$, số hạng thứ nhất có giới hạn chỉ khi $$z_0=0$$.
4. $$z_0=e^{i\pi/4}$$ là nghiệm của $$z^4+1$$, nên giới hạn bằng đạo hàm $$4z_0^3=4e^{3i\pi/4}=-2\sqrt2+2\sqrt2\,i$$.
5. Tại $$z_0$$, lấy $$h=t$$ thực: $$f'(z_0)=\lim\frac{f(z_0+t)-f(z_0)}{t}\in\mathbb{R}$$. Lấy $$h=it$$: $$f'(z_0)=\lim\frac{f(z_0+it)-f(z_0)}{it}\in i\mathbb{R}$$. Một số vừa thực vừa thuần ảo bằng $$0$$. Áp dụng Định lý 5.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$f'(z_0)=\lim_{h\to0}\frac{f(z_0+h)-f(z_0)}{h}$$ với $$h$$ phức tiến về $$0$$ theo mọi hướng; chỉnh hình là khả vi phức trên một tập mở.
- Quy tắc tổng, tích, thương, dây chuyền và hàm ngược giống hệt trường hợp thực; đa thức là hàm nguyên.
- $$\bar z$$, $$\operatorname{Re}z$$ không khả vi tại điểm nào; $$\lvert z\rvert^2$$ chỉ khả vi tại $$0$$ và không chỉnh hình ở đâu.
- Trên miền, $$f'\equiv0$$ kéo theo $$f$$ hằng.

</div>

Bài sau tách điều kiện khả vi phức thành hai phương trình đạo hàm riêng: phương trình Cauchy–Riemann.
