---
layout: post
title: "Khả vi thực và khả vi phức"
chapter: '02'
order: 6
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Khả vi phức là khả vi thực cộng với điều kiện đạo hàm là phép nhân với một số phức; ánh xạ bảo toàn góc có Jacobi khác không thì thoả Cauchy–Riemann."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- viết mọi ánh xạ $$\mathbb{R}$$-tuyến tính $$\mathbb{C}\to\mathbb{C}$$ dưới dạng $$\alpha h+\beta\bar h$$ và nhận ra khi nào nó $$\mathbb{C}$$-tuyến tính;
- chứng minh: $$f$$ khả vi phức tại $$z_0$$ khi và chỉ khi $$f$$ khả vi thực tại $$z_0$$ và $$\partial f/\partial\bar z=0$$ tại đó;
- chứng minh một ánh xạ khả vi thực, Jacobi khác không, bảo toàn góc có hướng tại $$z_0$$ thì khả vi phức tại $$z_0$$;
- tính tỉ số hai bán trục của elip ảnh của một đường tròn nhỏ.

</div>

Bài 02-02 cho thấy điều kiện Cauchy–Riemann tự nó chưa đủ (Ví dụ 2 của bài đó), còn Cauchy–Riemann cộng với đạo hàm riêng liên tục thì đủ. Bài này đặt mọi thứ vào khung chính xác của giải tích hai biến thực: khả vi phức chính là khả vi thực với đạo hàm thuộc một lớp ánh xạ tuyến tính đặc biệt.

## Ánh xạ $$\mathbb{R}$$-tuyến tính của $$\mathbb{C}$$

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Dạng $$\alpha h+\beta\bar h$$).** Mỗi ánh xạ $$\mathbb{R}$$-tuyến tính $$L:\mathbb{C}\to\mathbb{C}$$ viết duy nhất dưới dạng

$$
L(h)=\alpha h+\beta\bar h,\qquad \alpha=\frac{L(1)-iL(i)}{2},\quad \beta=\frac{L(1)+iL(i)}{2}.
$$

$$L$$ là $$\mathbb{C}$$-tuyến tính (tức $$L(h)=\alpha h$$) khi và chỉ khi $$\beta=0$$, khi và chỉ khi $$L(i)=iL(1)$$. Ma trận của $$L$$ trong cơ sở $$1,i$$ có định thức $$\lvert\alpha\rvert^2-\lvert\beta\rvert^2$$.
</div>

<div class="textbook-proof" markdown="1">
Với $$h=s+it$$: $$L(h)=sL(1)+tL(i)$$. Thay $$s=(h+\bar h)/2$$, $$t=(h-\bar h)/(2i)$$ được $$L(h)=\alpha h+\beta\bar h$$ với $$\alpha,\beta$$ như trên. Duy nhất: nếu $$\alpha h+\beta\bar h=0$$ với mọi $$h$$ thì $$h=1$$ cho $$\alpha+\beta=0$$, $$h=i$$ cho $$\alpha-\beta=0$$. $$\beta=0$$ tương đương $$L(1)=-iL(i)$$, tức $$L(i)=iL(1)$$. Cuối cùng, viết $$\alpha=a+ib$$, $$\beta=c+id$$, ma trận của $$h\mapsto\alpha h$$ là $$\begin{pmatrix}a&-b\\ b&a\end{pmatrix}$$, của $$h\mapsto\beta\bar h$$ là $$\begin{pmatrix}c&d\\ d&-c\end{pmatrix}$$; định thức của tổng là $$(a+c)(a-c)-(d-b)(b+d)=a^2+b^2-c^2-d^2$$.
</div>

Như vậy trong không gian bốn chiều các ma trận thực $$2\times2$$, các ánh xạ $$\mathbb{C}$$-tuyến tính tạo thành không gian con hai chiều $$\left\{\begin{pmatrix}a&-b\\ b&a\end{pmatrix}\right\}$$: phép quay kèm co giãn đều.

## Khả vi thực so với khả vi phức

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Khả vi thực).** $$f:\Omega\to\mathbb{C}$$ *khả vi thực* tại $$z_0\in\Omega$$ nếu có ánh xạ $$\mathbb{R}$$-tuyến tính $$L$$ sao cho

$$
f(z_0+h)=f(z_0)+L(h)+o(\lvert h\rvert)\qquad(h\to0).
$$

Khi đó $$L=Df(z_0)$$ có ma trận Jacobi $$\begin{pmatrix}u_x&u_y\\ v_x&v_y\end{pmatrix}$$, và theo Mệnh đề 1, $$L(h)=\alpha h+\beta\bar h$$ với $$\alpha=\dfrac{\partial f}{\partial z}(z_0)$$, $$\beta=\dfrac{\partial f}{\partial\bar z}(z_0)$$ (toán tử Wirtinger của bài 02-02).
</div>

Thật vậy, $$L(1)=f_x$$ và $$L(i)=f_y$$, nên $$\alpha=\tfrac12(f_x-if_y)$$ và $$\beta=\tfrac12(f_x+if_y)$$, đúng là định nghĩa của $$\partial f/\partial z$$ và $$\partial f/\partial\bar z$$.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Đặc trưng khả vi phức).** $$f$$ khả vi phức tại $$z_0$$ khi và chỉ khi $$f$$ khả vi thực tại $$z_0$$ và $$\dfrac{\partial f}{\partial\bar z}(z_0)=0$$, tức $$u,v$$ thoả Cauchy–Riemann tại $$z_0$$. Khi đó $$f'(z_0)=\dfrac{\partial f}{\partial z}(z_0)$$.
</div>

<div class="textbook-proof" markdown="1">
($$\Rightarrow$$) Theo Mệnh đề 1 của bài 02-01, $$f(z_0+h)=f(z_0)+f'(z_0)h+o(\lvert h\rvert)$$. Ánh xạ $$h\mapsto f'(z_0)h$$ là $$\mathbb{R}$$-tuyến tính, nên $$f$$ khả vi thực với $$\alpha=f'(z_0)$$, $$\beta=0$$.

($$\Leftarrow$$) Nếu $$\beta=0$$ thì $$f(z_0+h)-f(z_0)=\alpha h+o(\lvert h\rvert)$$; chia cho $$h$$ được $$\dfrac{f(z_0+h)-f(z_0)}{h}=\alpha+\dfrac{o(\lvert h\rvert)}{h}\to\alpha$$.
</div>

Định lý 2 giải thích Ví dụ 2 của bài 02-02: hàm đó có đạo hàm riêng thoả Cauchy–Riemann tại $$0$$ nhưng không khả vi thực tại $$0$$. Còn Định lý 2 của bài 02-02 đúng vì đạo hàm riêng liên tục kéo theo khả vi thực.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $$f(z)=\lvert z\rvert^2z=z^2\bar z$$ khả vi thực khắp nơi (đa thức theo $$x,y$$). $$\dfrac{\partial f}{\partial\bar z}=z^2$$ chỉ bằng $$0$$ tại $$z=0$$. Vậy $$f$$ khả vi phức tại đúng một điểm và không chỉnh hình ở đâu cả, với $$f'(0)=\dfrac{\partial f}{\partial z}(0)=2z\bar z\big\rvert_{0}=0$$.
</div>

## Hình học của $$\alpha h+\beta\bar h$$

Ảnh của đường tròn $$\lvert h\rvert=\varepsilon$$ qua $$L(h)=\alpha h+\beta\bar h$$ là một elip. Viết $$h=\varepsilon e^{i\theta}$$, $$\alpha=\lvert\alpha\rvert e^{ia}$$, $$\beta=\lvert\beta\rvert e^{ib}$$:

$$
\lvert L(h)\rvert=\varepsilon\left\lvert\lvert\alpha\rvert+\lvert\beta\rvert e^{i(b-a-2\theta)}\right\rvert,
$$

nằm giữa $$\varepsilon(\lvert\alpha\rvert-\lvert\beta\rvert)$$ và $$\varepsilon(\lvert\alpha\rvert+\lvert\beta\rvert)$$, đạt cả hai giá trị.

<div class="textbook-statement" markdown="1">
**Đường tròn nhỏ thành elip.** Nếu $$f$$ khả vi thực tại $$z_0$$ với $$\lvert\partial f\rvert\neq\lvert\bar\partial f\rvert$$ thì đường tròn nhỏ quanh $$z_0$$ có ảnh xấp xỉ một elip với tỉ số bán trục

$$
K=\frac{\lvert\partial f\rvert+\lvert\bar\partial f\rvert}{\bigl\lvert\lvert\partial f\rvert-\lvert\bar\partial f\rvert\bigr\rvert}\ge1 .
$$

$$K=1$$ (elip là đường tròn) đúng khi $$\bar\partial f=0$$ hoặc $$\partial f=0$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (phép co giãn một phương).** $$f(x+iy)=x+2iy$$. Ở đây $$x=\tfrac{z+\bar z}2$$, $$y=\tfrac{z-\bar z}{2i}$$, nên $$f=\tfrac32z-\tfrac12\bar z$$: $$\alpha=\tfrac32$$, $$\beta=-\tfrac12$$. Định thức $$\tfrac94-\tfrac14=2$$, đúng bằng $$\det\begin{pmatrix}1&0\\0&2\end{pmatrix}$$. Tỉ số $$K=\dfrac{2}{1}=2$$: đường tròn đơn vị thành elip bán trục $$1$$ và $$2$$. Hướng $$h=1$$ giữ nguyên, hướng $$h=e^{i\pi/4}$$ đi tới $$1+2i$$, có góc $$\arctan2\approx63{,}43^\circ$$: góc $$45^\circ$$ giữa trục thực và đường chéo không được bảo toàn.
</div>

## Bảo toàn góc kéo theo Cauchy–Riemann

Bài 02-03 chứng minh hàm chỉnh hình có $$f'\neq0$$ thì bảo giác. Chiều ngược lại cũng đúng, dưới giả thiết khả vi thực.

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Bảo toàn góc có hướng thì khả vi phức).** Cho $$f$$ khả vi thực tại $$z_0$$ với $$\det Df(z_0)\neq0$$. Nếu $$L=Df(z_0)$$ bảo toàn góc có hướng, tức $$\arg L(w_2)-\arg L(w_1)=\arg w_2-\arg w_1\pmod{2\pi}$$ với mọi $$w_1,w_2\neq0$$, thì $$\dfrac{\partial f}{\partial\bar z}(z_0)=0$$; do đó $$f$$ khả vi phức tại $$z_0$$ và $$f'(z_0)\neq0$$.
</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng chứng minh.** Bảo toàn góc có hướng nghĩa là $$L(w)/w$$ có argument không đổi. Nhưng khi $$w$$ chạy trên đường tròn đơn vị, $$L(w)/w$$ chạy trên một đường tròn tâm $$\alpha$$ bán kính $$\lvert\beta\rvert$$; đường tròn nằm gọn trên một tia chỉ khi bán kính bằng $$0$$.

Vì $$\det L\neq0$$, $$L(w)\neq0$$ với $$w\neq0$$. Lấy $$w_1=1$$: giả thiết cho $$\arg\dfrac{L(w)}{w}=\arg L(1)$$ với mọi $$w\neq0$$, tức $$\dfrac{L(w)}{w}$$ nằm trên tia mở $$\{tL(1):t>0\}$$. Với $$w=e^{i\theta}$$:

$$
\frac{L(e^{i\theta})}{e^{i\theta}}=\alpha+\beta e^{-2i\theta}.
$$

Khi $$\theta$$ chạy trên $$[0,\pi]$$, điểm này chạy hết đường tròn tâm $$\alpha$$ bán kính $$\lvert\beta\rvert$$. Nếu $$\beta\neq0$$, đây là đường tròn bán kính dương; nó không nằm trên một đường thẳng nào, nên càng không nằm trên một tia. Vậy $$\beta=0$$, và $$\alpha\neq0$$ vì $$\det L=\lvert\alpha\rvert^2\neq0$$. Định lý 2 cho kết luận.
</div>

Hai giả thiết đều cần. Phản ví dụ:

<div class="textbook-example" markdown="1">
**Ví dụ 3.** (a) $$f(z)=\bar z$$ bảo toàn độ lớn góc nhưng đảo dấu: $$\alpha=0$$, $$\beta=1$$, $$\det=-1$$; không khả vi phức ở đâu. Định lý 3 cần góc *có hướng*. (b) $$f(x+iy)=x$$ (chiếu lên trục thực) có $$\det Df=0$$; mọi hướng không nằm ngang bị đưa về cùng phương, góc không xác định được.
</div>

<div class="textbook-statement" markdown="1">
**Ghi chú: ánh xạ tựa bảo giác.** Tỉ số $$\mu=\bar\partial f/\partial f$$ gọi là *hệ số Beltrami*. Ánh xạ với $$\lvert\mu\rvert\le k<1$$ khắp nơi biến đường tròn vô cùng nhỏ thành elip với tỉ số bán trục bị chặn bởi $$\dfrac{1+k}{1-k}$$; đó là các ánh xạ *tựa bảo giác*, dùng trong lý thuyết Teichmüller và trong tạo lưới tính toán. Hàm chỉnh hình ứng với $$\mu=0$$.
</div>

## Minh hoạ

Thẻ "Hình vuông nhỏ" cho phép chọn cả hàm không chỉnh hình như $$x+2iy$$ hoặc $$\bar z$$: ảnh của hình vuông nhỏ là hình bình hành méo, và các đại lượng $$u_x-v_y$$, $$u_y+v_x$$ khác không.

{% include interactive-frame.html
  title="Khả vi thực và khả vi phức"
  description="Ảnh của hình vuông nhỏ: hình vuông quay và co giãn khi f chỉnh hình, hình bình hành méo khi không."
  path="interactives/chapter02/holomorphic.html?tab=square"
  height="660px"
%}

## Bài tập

1. Với $$f(x+iy)=2x+iy$$, tính $$\alpha,\beta$$, định thức và tỉ số $$K$$.
2. Tìm tập điểm $$f(x+iy)=x^2+y^2+2ixy$$ khả vi phức. $$f$$ có chỉnh hình trên tập mở nào không?
3. Cho $$L$$ là ánh xạ $$\mathbb{R}$$-tuyến tính của $$\mathbb{C}$$ bảo toàn độ dài: $$\lvert L(h)\rvert=\lvert h\rvert$$. Chứng minh $$L(h)=\alpha h$$ hoặc $$L(h)=\beta\bar h$$ với $$\lvert\alpha\rvert=1$$ hoặc $$\lvert\beta\rvert=1$$.
4. Chứng minh: nếu $$f$$ khả vi thực tại $$z_0$$ thì $$\det Df(z_0)=\lvert\partial f(z_0)\rvert^2-\lvert\bar\partial f(z_0)\rvert^2$$, và suy ra hàm chỉnh hình có $$\det Df=\lvert f'\rvert^2\ge0$$.
5. Cho $$f=u+iv$$ khả vi thực tại $$z_0$$ và $$\bar f$$ cũng vậy. Chứng minh $$f$$ và $$\bar f$$ cùng khả vi phức tại $$z_0$$ khi và chỉ khi $$Df(z_0)=0$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$f=\tfrac32z+\tfrac12\bar z$$: $$\alpha=\tfrac32$$, $$\beta=\tfrac12$$, $$\det=2$$, $$K=\dfrac{2}{1}=2$$.
2. $$u_x=2x=v_y$$ luôn đúng; $$u_y=2y$$, $$-v_x=-2y$$, bằng nhau khi $$y=0$$. Các đạo hàm riêng liên tục nên $$f$$ khả vi phức đúng trên trục thực. Đường thẳng không chứa tập mở nào, nên $$f$$ không chỉnh hình ở đâu.
3. $$\lvert\alpha+\beta e^{-2i\theta}\rvert=1$$ với mọi $$\theta$$: một đường tròn tâm $$\alpha$$ bán kính $$\lvert\beta\rvert$$ nằm trên đường tròn đơn vị, nên hoặc $$\beta=0$$, $$\lvert\alpha\rvert=1$$, hoặc $$\alpha=0$$, $$\lvert\beta\rvert=1$$.
4. Mệnh đề 1 với $$L=Df(z_0)$$. Với $$f$$ chỉnh hình, $$\bar\partial f=0$$ và $$\partial f=f'$$.
5. $$\bar\partial\bar f=\overline{\partial f}$$. Cả hai khả vi phức khi $$\bar\partial f=0$$ và $$\partial f=0$$, tức $$\alpha=\beta=0$$, tức $$Df(z_0)=0$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Mọi ánh xạ $$\mathbb{R}$$-tuyến tính của $$\mathbb{C}$$ có dạng $$\alpha h+\beta\bar h$$; nó $$\mathbb{C}$$-tuyến tính khi $$\beta=0$$.
- Khả vi phức = khả vi thực + $$\partial f/\partial\bar z=0$$; khi đó $$f'=\partial f/\partial z$$.
- Đường tròn nhỏ biến thành elip với tỉ số bán trục $$(\lvert\partial f\rvert+\lvert\bar\partial f\rvert)/\bigl\lvert\lvert\partial f\rvert-\lvert\bar\partial f\rvert\bigr\rvert$$; tỉ số bằng $$1$$ cho hàm chỉnh hình.
- Khả vi thực, Jacobi khác không và bảo toàn góc có hướng kéo theo khả vi phức.

</div>

Ba bài tiếp theo là Thư viện Minh hoạ, lịch sử và ứng dụng của Chương 02.
