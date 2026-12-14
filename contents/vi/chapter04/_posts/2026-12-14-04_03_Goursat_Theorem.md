---
layout: post
title: "Định lý Goursat"
chapter: '04'
order: 3
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Tích phân của hàm chỉnh hình trên biên một tam giác bằng 0. Chứng minh bằng cách chia tam giác thành bốn phần liên tiếp, chỉ dùng sự tồn tại của f′ chứ không cần f′ liên tục; bản mở rộng cho hàm liên tục, chỉnh hình trừ một điểm."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phát biểu và chứng minh định lý Goursat cho tam giác;
- giải thích vì sao phép chia bốn tam giác ép tích phân về $$0$$;
- mở rộng kết quả cho hàm liên tục, chỉnh hình trừ một điểm;
- dùng $$\bar z$$ và $$1/z$$ để thấy giả thiết chỉnh hình là cần.

</div>

Bài 04-02 đưa câu hỏi "khi nào có nguyên hàm" về câu hỏi "khi nào tích phân trên đường khép kín bằng $$0$$". Nếu đã biết $$f'$$ liên tục, có thể trả lời nhanh bằng định lý Green: với $$f=u+iv$$, phần thực và phần ảo của $$\oint_{\partial T}f\,dz$$ là tích phân kép của $$-(v_x+u_y)$$ và $$u_x-v_y$$, đều bằng $$0$$ theo Cauchy–Riemann. Nhưng định nghĩa hàm chỉnh hình chỉ đòi $$f'$$ tồn tại. Goursat chứng minh rằng thế là đủ.

Trong bài này, *tam giác* $$T$$ là tam giác đóng (gồm cả phần trong), $$\partial T$$ là biên của nó, đi một vòng ngược chiều kim đồng hồ qua ba cạnh. Ký hiệu $$d(T)$$ là đường kính (cạnh dài nhất) và $$p(T)$$ là chu vi.

## Định lý Goursat

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Goursat).** Cho $$\Omega$$ mở, $$f$$ chỉnh hình trên $$\Omega$$, và $$T\subset\Omega$$ là một tam giác. Khi đó

$$
\oint_{\partial T}f(z)\,dz=0 .
$$

</div>

*Ý tưởng chứng minh.* Nối trung điểm ba cạnh, $$T$$ chia thành bốn tam giác đồng dạng, mỗi cái có kích thước bằng một nửa. Tích phân trên $$\partial T$$ là tổng bốn tích phân con, nên ít nhất một tam giác con có tích phân không nhỏ hơn một phần tư. Lặp lại, ta được dãy tam giác lồng nhau co về một điểm $$z_0$$. Gần $$z_0$$, $$f$$ gần như là hàm bậc nhất, mà hàm bậc nhất có tích phân $$0$$; phần sai lệch nhỏ hơn mọi bội của $$4^{-n}$$.

<div class="textbook-proof" markdown="1">
*Bước 1: chia nhỏ.* Đặt $$T^{(0)}=T$$ và $$I=\oint_{\partial T}f\,dz$$. Nối trung điểm các cạnh, ta có bốn tam giác $$T_1,\dots,T_4$$, mỗi cái định hướng ngược chiều kim đồng hồ. Các cạnh bên trong được đi hai lần theo hai hướng ngược nhau, nên triệt tiêu (Mệnh đề 1 của bài 04-01):

$$
I=\sum_{k=1}^4\oint_{\partial T_k}f\,dz .
$$

Chọn $$T^{(1)}$$ là một $$T_k$$ có $$\big\lvert\oint_{\partial T_k}f\,dz\big\rvert$$ lớn nhất; khi đó $$\lvert I\rvert\le4\big\lvert\oint_{\partial T^{(1)}}f\,dz\big\rvert$$. Lặp lại, ta được dãy $$T^{(0)}\supset T^{(1)}\supset\cdots$$ với

$$
\lvert I\rvert\le4^n\Big\lvert\oint_{\partial T^{(n)}}f\,dz\Big\rvert,\qquad d\big(T^{(n)}\big)=2^{-n}d,\qquad p\big(T^{(n)}\big)=2^{-n}p,
$$

trong đó $$d=d(T)$$, $$p=p(T)$$.

*Bước 2: điểm giới hạn.* Các $$T^{(n)}$$ là tập compact khác rỗng lồng nhau với đường kính tiến về $$0$$, nên giao của chúng là đúng một điểm $$z_0\in T\subset\Omega$$ (bài 01-01).

*Bước 3: xấp xỉ bậc nhất.* Vì $$f$$ khả vi phức tại $$z_0$$,

$$
f(z)=f(z_0)+f'(z_0)(z-z_0)+\psi(z)(z-z_0),\qquad \lim_{z\to z_0}\psi(z)=0 .
$$

Hàm $$f(z_0)+f'(z_0)(z-z_0)$$ có nguyên hàm (một đa thức bậc hai), nên tích phân của nó trên $$\partial T^{(n)}$$ bằng $$0$$ (Định lý 1 của bài 04-02). Cho $$\varepsilon>0$$, chọn $$\delta>0$$ với $$\lvert\psi(z)\rvert<\varepsilon$$ khi $$\lvert z-z_0\rvert<\delta$$. Khi $$n$$ đủ lớn để $$2^{-n}d<\delta$$, mọi $$z\in\partial T^{(n)}$$ thoả $$\lvert z-z_0\rvert\le d(T^{(n)})<\delta$$, và ước lượng $$ML$$ cho

$$
\Big\lvert\oint_{\partial T^{(n)}}f\,dz\Big\rvert=\Big\lvert\oint_{\partial T^{(n)}}\psi(z)(z-z_0)\,dz\Big\rvert\le\varepsilon\cdot2^{-n}d\cdot2^{-n}p .
$$

*Bước 4: kết luận.* $$\lvert I\rvert\le4^n\cdot\varepsilon\,4^{-n}dp=\varepsilon\,dp$$. Vì $$\varepsilon$$ tuỳ ý, $$I=0$$.
</div>

Trong chứng minh, $$f'$$ chỉ được dùng tại một điểm $$z_0$$, và không cần liên tục. Hai thừa số $$2^{-n}$$ (một từ kích thước, một từ chu vi) bù đúng thừa số $$4^n$$ do chia nhỏ; điều này chỉ được nhờ phần dư là $$o(\lvert z-z_0\rvert)$$, tức nhờ khả vi.

<div class="textbook-theorem" markdown="1">
**Hệ quả 2.** Kết luận của Định lý 1 cũng đúng cho biên của mọi hình chữ nhật, và mọi đa giác lồi, nằm trong $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
Chia đa giác lồi thành các tam giác bằng các đường chéo xuất phát từ một đỉnh. Các đường chéo được đi hai lần theo hai hướng ngược nhau, nên tích phân trên biên đa giác bằng tổng tích phân trên biên các tam giác, đều bằng $$0$$.
</div>

## Giả thiết chỉnh hình là cần

<div class="textbook-example" markdown="1">
**Ví dụ 1 ($$\bar z$$: tích phân tỉ lệ với diện tích).** Với tam giác $$T$$ đỉnh $$0,1,i$$, tính trên từng cạnh:

- $$[0,1]$$: $$z=t$$, $$\int_0^1t\,dt=\tfrac12$$;
- $$[1,i]$$: $$z=1+(i-1)t$$, $$\bar z=1-(1+i)t$$, $$\int_0^1\big(1-(1+i)t\big)(i-1)\,dt=(i-1)\big(1-\tfrac{1+i}2\big)=(i-1)\tfrac{1-i}{2}=i$$;
- $$[i,0]$$: $$z=i(1-t)$$, $$\bar z=-i(1-t)$$, $$dz=-i\,dt$$, $$\int_0^1-i(1-t)(-i)\,dt=-\tfrac12$$.

Tổng: $$\oint_{\partial T}\bar z\,dz=i$$. Tổng quát, gọi $$A(T)$$ là diện tích của $$T$$; định lý Green cho $$\oint_{\partial T}\bar z\,dz=2i\,A(T)$$. Ở đây $$A(T)=\tfrac12$$. Mỗi tam giác con có diện tích bằng một phần tư, nên tích phân trên $$T^{(n)}$$ đúng bằng $$4^{-n}I$$: bất đẳng thức ở Bước 1 thành đẳng thức và không có gì bị ép về $$0$$. Bước 3 thất bại vì $$\bar z$$ không có xấp xỉ dạng $$a+b(z-z_0)$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 ($$1/z$$: một điểm không chỉnh hình).** Lấy tam giác đỉnh $$-1-i$$, $$2-i$$, $$i$$, chứa $$0$$ ở phần trong. Tính số cho $$\oint_{\partial T}\frac{dz}{z}=2\pi i$$ (bài 04-05 sẽ giải thích: tam giác quấn quanh $$0$$ một vòng). Trong phép chia, tam giác được chọn luôn là tam giác chứa $$0$$, và tích phân trên nó vẫn là $$2\pi i$$ ở mọi bước. Giới hạn $$z_0=0$$ đúng là điểm $$f$$ không khả vi.
</div>

## Cho phép một điểm ngoại lệ

Chương 05 cần áp định lý Cauchy cho hàm $$g(z)=\dfrac{f(z)-f(a)}{z-a}$$, chỉ biết liên tục tại $$a$$. Bản sau đủ cho việc đó.

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Goursat với một điểm ngoại lệ).** Cho $$\Omega$$ mở, $$p\in\Omega$$, $$f$$ liên tục trên $$\Omega$$ và chỉnh hình trên $$\Omega\setminus\{p\}$$. Khi đó $$\oint_{\partial T}f\,dz=0$$ với mọi tam giác $$T\subset\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
Nếu $$p\notin T$$, đây là Định lý 1 (áp trên tập mở $$\Omega\setminus\{p\}$$). Giả sử $$p$$ là một đỉnh của $$T$$, chẳng hạn $$T$$ có đỉnh $$p,b,c$$. Chọn $$b'$$ trên cạnh $$[p,b]$$ và $$c'$$ trên cạnh $$[p,c]$$, gần $$p$$. Tam giác $$T$$ chia thành tam giác nhỏ $$p,b',c'$$ và hai tam giác $$b',b,c$$ và $$b',c,c'$$ không chứa $$p$$; hai tam giác sau cho tích phân $$0$$. Do đó

$$
\Big\lvert\oint_{\partial T}f\,dz\Big\rvert=\Big\lvert\oint_{\partial(p\,b'c')}f\,dz\Big\rvert\le\max_T\lvert f\rvert\cdot p(p\,b'c'),
$$

và chu vi tam giác nhỏ tiến về $$0$$ khi $$b',c'\to p$$. Nếu $$p$$ nằm trên cạnh hay trong phần trong của $$T$$, chia $$T$$ thành hai hoặc ba tam giác nhận $$p$$ làm đỉnh và áp trường hợp vừa xét.
</div>

Ví dụ 2 cho thấy giả thiết *liên tục* tại $$p$$ không bỏ được: $$1/z$$ không bị chặn gần $$0$$, nên ước lượng cuối không dùng được.

## Minh hoạ

Thẻ "Chia tam giác Goursat" vẽ các bước chia và tô sáng tam giác được chọn ở mỗi bước. Bảng bên cạnh ghi $$\lvert I(T^{(n)})\rvert$$ và $$4^n\lvert I(T^{(n)})\rvert$$ cho $$z^2$$, $$\bar z$$, $$\lvert z\rvert^2$$ và $$1/z$$.

{% include interactive-frame.html
  title="Chia tam giác Goursat"
  description="Tăng số bước chia; theo dõi tam giác được chọn và tích phân trên biên của nó với các hàm khác nhau."
  path="interactives/chapter04/contour.html?tab=goursat"
  height="660px"
%}

## Bài tập

1. Tính $$\oint\bar z\,dz$$ trên biên hình vuông đỉnh $$0,1,1+i,i$$ (ngược chiều kim đồng hồ).
2. Tính $$\oint_{\partial T}\operatorname{Re} z\,dz$$ với $$T$$ là tam giác đỉnh $$0,2,2i$$. Gợi ý: $$\operatorname{Re} z=\tfrac12(z+\bar z)$$.
3. Tam giác $$T$$ đỉnh $$0,4,4i$$. Tính chu vi của $$T^{(3)}$$ trong chứng minh Goursat.
4. Cho $$f(z)=\dfrac1{z-3}$$ và $$T$$ đỉnh $$0,1,i$$. Không tính, cho biết $$\oint_{\partial T}f\,dz$$.
5. Chứng minh trường hợp "$$p$$ nằm trong phần trong của $$T$$" của Định lý 3 bằng cách chia $$T$$ thành ba tam giác.
6. Với $$f(z)=\lvert z\rvert^2$$, chứng minh $$\oint_{\partial T}f\,dz=2i\iint_Tz\,dx\,dy$$ (dùng định lý Green), rồi tính với $$T$$ đỉnh $$0,1,i$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$2i\,A=2i$$ với $$A=1$$ là diện tích hình vuông (kiểm bằng tham số hoá bốn cạnh, hoặc tính số).
2. $$\tfrac12\oint z\,dz+\tfrac12\oint\bar z\,dz=0+\tfrac12\cdot2i\cdot2=2i$$.
3. $$p(T)=8+4\sqrt2$$, nên $$p(T^{(3)})=\dfrac{8+4\sqrt2}{8}=1+\dfrac{\sqrt2}2\approx1{,}7071$$.
4. $$f$$ chỉnh hình trên $$\mathbb{C}\setminus\{3\}$$, chứa $$T$$; tích phân bằng $$0$$.
5. Nối $$p$$ với ba đỉnh; mỗi tam giác con nhận $$p$$ làm đỉnh. Các cạnh nối $$p$$ được đi hai lần ngược hướng, nên tích phân trên $$\partial T$$ là tổng ba tích phân, đều bằng $$0$$.
6. Với $$f=u+iv$$, Green cho $$\oint f\,dz=\iint_T\big(i f_x-f_y\big)\,dx\,dy=2i\iint_T\frac{\partial f}{\partial\bar z}\,dx\,dy$$. Với $$f=z\bar z$$, $$\partial f/\partial\bar z=z$$, nên kết quả là $$2i\iint_Tz\,dx\,dy$$. Với $$T$$ đỉnh $$0,1,i$$: $$\iint_T z\,dx\,dy=\tfrac16+\tfrac i6$$, nên tích phân bằng $$2i\cdot\tfrac{1+i}6=\dfrac{-1+i}3$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Goursat:** $$f$$ chỉnh hình trên $$\Omega\supset T$$ thì $$\oint_{\partial T}f\,dz=0$$; không cần $$f'$$ liên tục.
- Chứng minh: chia bốn, giữ tam giác có tích phân lớn nhất, $$\lvert I\rvert\le4^n\lvert I(T^{(n)})\rvert\le\varepsilon\,d\,p$$.
- Kết luận vẫn đúng nếu $$f$$ chỉ liên tục tại một điểm $$p$$ và chỉnh hình ở các điểm khác.
- $$\bar z$$ cho tích phân $$2i$$ nhân diện tích tam giác; $$1/z$$ cho $$2\pi i$$ trên tam giác chứa $$0$$.

</div>

Bài sau dùng định lý Goursat để dựng nguyên hàm trên miền hình sao.
