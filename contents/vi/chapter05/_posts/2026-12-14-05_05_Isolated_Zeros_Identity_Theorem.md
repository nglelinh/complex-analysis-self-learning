---
layout: post
title: "Không điểm cô lập và nguyên lý đồng nhất"
chapter: '05'
order: 5
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Cấp của không điểm; không điểm của hàm chỉnh hình khác 0 là cô lập; hai hàm chỉnh hình trùng nhau trên một tập có điểm tụ trong miền thì trùng nhau trên cả miền; đồng nhất thức đúng trên trục thực thì đúng trên mặt phẳng phức."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính cấp của một không điểm từ chuỗi Taylor hoặc từ các đạo hàm;
- chứng minh không điểm của hàm chỉnh hình khác $$0$$ trên một miền là cô lập;
- dùng nguyên lý đồng nhất để mở rộng đồng nhất thức từ $$\mathbb{R}$$ sang $$\mathbb{C}$$ và để chứng minh một hàm không tồn tại;
- chỉ ra vai trò của giả thiết "miền liên thông" và "điểm tụ nằm trong miền".

</div>

Một hàm trơn trên $$\mathbb{R}$$ có thể bằng $$0$$ trên cả nửa trục $$(-\infty,0]$$ mà vẫn khác $$0$$ trên $$(0,\infty)$$, ví dụ $$e^{-1/x}$$ khi $$x>0$$ và $$0$$ khi $$x\le0$$. Với hàm chỉnh hình, chỉ cần biết hàm bằng $$0$$ trên một dãy điểm hội tụ trong miền, ta biết nó bằng $$0$$ khắp nơi. Lý do là chuỗi Taylor: hàm chỉnh hình bị ràng buộc chặt hơn nhiều so với hàm trơn.

## Cấp của không điểm

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Cấu trúc địa phương của không điểm).** Cho $$f$$ chỉnh hình trên đĩa $$D(a,R)$$, $$f(a)=0$$, và $$f$$ không đồng nhất bằng $$0$$ trên $$D(a,R)$$. Khi đó có duy nhất số nguyên $$m\ge1$$ và hàm $$g$$ chỉnh hình trên $$D(a,R)$$ với

$$
f(z)=(z-a)^m g(z),\qquad g(a)\ne0 .
$$

Số $$m$$ là chỉ số nhỏ nhất với $$f^{(m)}(a)\ne0$$.
</div>

<div class="textbook-proof" markdown="1">
Theo bài 05-02, $$f(z)=\sum_{n\ge0}c_n(z-a)^n$$ trên $$D(a,R)$$. Nếu mọi $$c_n=0$$ thì $$f\equiv0$$ trên $$D(a,R)$$, trái giả thiết. Gọi $$m$$ là chỉ số nhỏ nhất với $$c_m\ne0$$; $$m\ge1$$ vì $$c_0=f(a)=0$$. Đặt $$g(z)=\sum_{n\ge m}c_n(z-a)^{n-m}$$: chuỗi này có cùng bán kính hội tụ, nên $$g$$ chỉnh hình trên $$D(a,R)$$, $$g(a)=c_m\ne0$$ và $$f=(z-a)^mg$$. Duy nhất: nếu $$(z-a)^mg=(z-a)^kh$$ với $$k<m$$ thì $$h(z)=(z-a)^{m-k}g(z)$$ khi $$z\ne a$$, cho $$z\to a$$ được $$h(a)=0$$, mâu thuẫn.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Cấp của không điểm).** Số $$m$$ trong Định lý 1 là *cấp* của không điểm $$a$$, ký hiệu $$\operatorname{ord}_a f$$. Không điểm cấp $$1$$ gọi là không điểm *đơn*.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Từ chuỗi Taylor tại $$0$$:

- $$\sin z-z=-\frac{z^3}{6}+\frac{z^5}{120}-\cdots$$: cấp $$3$$.
- $$1-\cos z=\frac{z^2}{2}-\frac{z^4}{24}+\cdots$$: cấp $$2$$.
- $$\sin z-z\cos z=\frac{z^3}{3}-\frac{z^5}{30}+\cdots$$: cấp $$3$$.
- $$(e^z-1)^2$$ tại $$2\pi i$$: $$e^z-1=e^{z-2\pi i}-1=(z-2\pi i)+\cdots$$ có không điểm đơn, nên bình phương có cấp $$2$$.

</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 2 (Không điểm cô lập).** Với $$f$$ và $$a$$ như Định lý 1, có $$\delta>0$$ sao cho $$f(z)\ne0$$ với $$0<\lvert z-a\rvert<\delta$$.
</div>

<div class="textbook-proof" markdown="1">
$$g$$ liên tục và $$g(a)\ne0$$, nên $$g\ne0$$ trên một đĩa $$D(a,\delta)$$. Trên đó $$f(z)=(z-a)^mg(z)=0$$ chỉ khi $$z=a$$.
</div>

## Nguyên lý đồng nhất

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Nguyên lý đồng nhất).** Cho $$\Omega$$ là miền (mở, liên thông) và $$f,g$$ chỉnh hình trên $$\Omega$$. Nếu tập $$\{z\in\Omega:f(z)=g(z)\}$$ có một điểm tụ thuộc $$\Omega$$, thì $$f\equiv g$$ trên $$\Omega$$.
</div>

*Ý tưởng chứng minh.* Xét $$h=f-g$$. Tập các điểm mà $$h$$ triệt tiêu cùng mọi đạo hàm là mở (nhờ chuỗi Taylor) và đóng (nhờ liên tục). Nó khác rỗng nhờ Hệ quả 2. Miền liên thông nên tập đó là cả $$\Omega$$.

<div class="textbook-proof" markdown="1">
Đặt $$h=f-g$$ và $$U=\{z\in\Omega:h^{(n)}(z)=0\ \forall n\ge0\}$$.

*$$U$$ đóng trong $$\Omega$$*: $$U=\bigcap_n\{h^{(n)}=0\}$$ là giao các tập đóng tương đối, vì mỗi $$h^{(n)}$$ liên tục.

*$$U$$ mở*: nếu $$a\in U$$ và $$D(a,r)\subset\Omega$$ thì chuỗi Taylor của $$h$$ tại $$a$$ có mọi hệ số bằng $$0$$, nên $$h\equiv0$$ trên $$D(a,r)$$ (bài 05-02), do đó $$D(a,r)\subset U$$.

*$$U\ne\varnothing$$*: gọi $$a\in\Omega$$ là điểm tụ của tập không điểm của $$h$$. Do liên tục, $$h(a)=0$$, và $$a$$ không phải không điểm cô lập. Nếu $$h$$ không đồng nhất bằng $$0$$ trên một đĩa $$D(a,r)\subset\Omega$$, Hệ quả 2 cho $$a$$ cô lập, mâu thuẫn. Vậy $$h\equiv0$$ trên $$D(a,r)$$ và $$a\in U$$.

$$\Omega$$ liên thông, $$U$$ vừa mở vừa đóng và khác rỗng, nên $$U=\Omega$$ (bài 01-01).
</div>

<div class="textbook-statement" markdown="1">
**Hệ quả thường dùng.**

1. Hàm chỉnh hình khác $$0$$ trên một miền có tập không điểm không có điểm tụ trong miền. Trên mỗi tập compact chỉ có hữu hạn không điểm, và tập không điểm đếm được.
2. Nếu $$h^{(n)}(a)=0$$ với mọi $$n$$ tại một điểm $$a$$ của miền thì $$h\equiv0$$.
3. Một hàm chỉnh hình trên miền chứa một đoạn của $$\mathbb{R}$$ được quyết định bởi giá trị trên đoạn đó.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (đồng nhất thức đi từ $$\mathbb{R}$$ sang $$\mathbb{C}$$).** Hàm $$h(z)=\sin^2z+\cos^2z-1$$ nguyên và bằng $$0$$ trên $$\mathbb{R}$$, nên $$h\equiv0$$ trên $$\mathbb{C}$$. Với công thức cộng $$e^{z+w}=e^ze^w$$: cố định $$w\in\mathbb{R}$$, hai vế là hàm nguyên theo $$z$$, trùng nhau khi $$z\in\mathbb{R}$$, nên trùng nhau với mọi $$z\in\mathbb{C}$$. Giờ cố định $$z\in\mathbb{C}$$ và xem hai vế là hàm của $$w$$: chúng trùng nhau khi $$w\in\mathbb{R}$$, nên trùng nhau với mọi $$w$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (một hàm không tồn tại).** Không có $$f$$ chỉnh hình trên $$\mathbb{D}$$ với $$f(\tfrac1n)=\frac{(-1)^n}{n}$$ cho mọi $$n\ge2$$. Thật vậy, với $$n$$ chẵn, $$f(\tfrac1n)=\tfrac1n$$, nên $$f$$ trùng với $$z$$ trên dãy $$\tfrac1{2k}\to0\in\mathbb{D}$$, kéo theo $$f(z)=z$$. Nhưng khi đó $$f(\tfrac13)=\tfrac13\ne-\tfrac13$$.
</div>

**Phản ví dụ 1: điểm tụ phải nằm trong miền.** $$\sin(1/z)$$ chỉnh hình trên $$\mathbb{C}\setminus\{0\}$$, có không điểm $$\frac{1}{k\pi}\to0$$, nhưng không đồng nhất bằng $$0$$. Không mâu thuẫn: điểm tụ $$0$$ không thuộc miền.

**Phản ví dụ 2: miền phải liên thông.** Trên $$\Omega=\mathbb{D}\cup D(3,1)$$, hàm bằng $$0$$ trên $$\mathbb{D}$$ và bằng $$1$$ trên $$D(3,1)$$ là chỉnh hình, có vô số không điểm tích tụ trong $$\Omega$$, nhưng không đồng nhất bằng $$0$$.

## Minh hoạ

Thẻ "Không điểm" tô màu miền: mỗi màu là một giá trị của $$\arg f$$. Quanh không điểm cấp $$m$$, bánh xe màu quay đúng $$m$$ vòng. Với $$\sin(1/z)$$, phóng to gần $$0$$ để thấy các không điểm dồn về gốc.

{% include interactive-frame.html
  title="Không điểm và cấp"
  description="Tô màu miền theo arg f; đếm số vòng màu quanh mỗi không điểm để đọc cấp."
  path="interactives/chapter05/cauchy.html?tab=zeros"
  height="660px"
%}

## Bài tập

1. Tìm cấp của không điểm tại $$0$$ của $$z^2(e^z-1-z)$$ và của $$\sin(z^2)$$.
2. Tìm hàm $$f$$ chỉnh hình trên $$\mathbb{D}$$ với $$f(\tfrac1n)=\frac{1}{n+1}$$ cho mọi $$n\ge2$$. Hàm đó có duy nhất không?
3. Có hàm $$f$$ chỉnh hình trên $$\mathbb{D}$$ với $$f(\tfrac1n)=f(-\tfrac1n)=\frac1{n^3}$$ không?
4. Chứng minh $$\cos(z+w)=\cos z\cos w-\sin z\sin w$$ với mọi $$z,w\in\mathbb{C}$$.
5. Cho $$f$$ nguyên và $$f(x)=0$$ với mọi $$x\in[0,1]$$. Chứng minh $$f\equiv0$$. Điều đó còn đúng không nếu chỉ biết $$f(\frac1n)=0$$ với mọi $$n\ge1$$? Nếu chỉ biết $$f(n)=0$$ với mọi $$n\in\mathbb{Z}$$?
6. Cho $$f,g$$ chỉnh hình trên miền $$\Omega$$ và $$fg\equiv0$$. Chứng minh $$f\equiv0$$ hoặc $$g\equiv0$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$e^z-1-z=\frac{z^2}{2}+\cdots$$ có cấp $$2$$, nên tích có cấp $$2+2=4$$. $$\sin(z^2)=z^2-\frac{z^6}6+\cdots$$: cấp $$2$$.
2. $$f(z)=\frac{z}{1+z}$$: $$\frac{1/n}{1+1/n}=\frac1{n+1}$$. Duy nhất theo nguyên lý đồng nhất (dãy $$\frac1n\to0\in\mathbb{D}$$).
3. Không. Từ $$f(\frac1n)=\frac1{n^3}$$ suy ra $$f(z)=z^3$$; nhưng $$(-\frac1n)^3=-\frac1{n^3}\ne\frac1{n^3}$$.
4. Như Ví dụ 2: cố định $$w\in\mathbb{R}$$, hai vế là hàm nguyên theo $$z$$, trùng nhau trên $$\mathbb{R}$$; sau đó cố định $$z\in\mathbb{C}$$ và xét theo $$w$$.
5. $$[0,1]$$ có điểm tụ trong $$\mathbb{C}$$, nên $$f\equiv0$$. Với $$f(\frac1n)=0$$: vẫn đúng, vì $$\frac1n\to0\in\mathbb{C}$$. Với $$f(n)=0$$: sai, $$\sin(\pi z)$$ là phản ví dụ, vì tập $$\mathbb{Z}$$ không có điểm tụ trong $$\mathbb{C}$$.
6. Nếu $$f$$ không đồng nhất bằng $$0$$, có đĩa $$D\subset\Omega$$ trên đó $$f\ne0$$ (do $$f$$ liên tục tại một điểm mà $$f\ne0$$), nên $$g=0$$ trên $$D$$, và nguyên lý đồng nhất cho $$g\equiv0$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Quanh không điểm $$a$$: $$f=(z-a)^mg$$ với $$g(a)\ne0$$; $$m=\operatorname{ord}_af$$ là chỉ số nhỏ nhất với $$f^{(m)}(a)\ne0$$.
- Không điểm của hàm chỉnh hình khác $$0$$ là cô lập.
- **Nguyên lý đồng nhất:** trên một miền, hai hàm chỉnh hình trùng nhau trên tập có điểm tụ trong miền thì trùng nhau khắp nơi.
- Hai giả thiết đều cần: điểm tụ nằm trong miền, và miền liên thông.

</div>
