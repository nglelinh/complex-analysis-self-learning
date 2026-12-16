---
layout: post
title: "Chỉ số của đường cong khép kín"
chapter: '04'
order: 5
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Chỉ số n(γ, a) = (1/2πi)∮ dz/(z − a) đếm số vòng đường cong quấn quanh a: nó là số nguyên, hằng trên mỗi thành phần liên thông của phần bù, bằng 0 trên thành phần không bị chặn, và bằng độ biến thiên của argument chia 2π."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- định nghĩa chỉ số $$n(\gamma,a)$$ và chứng minh nó là số nguyên;
- chứng minh chỉ số hằng trên từng thành phần liên thông của $$\mathbb{C}\setminus\gamma^*$$ và bằng $$0$$ trên thành phần không bị chặn;
- đọc chỉ số từ hình vẽ bằng cách đếm số vòng của argument;
- dùng chỉ số để tính tích phân của phân thức hữu tỉ trên đường khép kín.

</div>

Bài 04-01 tính $$\oint_{C(a,r)}\frac{dz}{z-a}=2\pi i$$, và bài 04-02 cho thấy tích phân của $$\frac1{z-a}$$ thay đổi đúng $$2\pi i$$ mỗi khi đường đi vòng thêm quanh $$a$$. Bài này biến nhận xét đó thành một khái niệm chính xác.

## Định nghĩa và tính nguyên

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chỉ số).** Cho $$\gamma$$ là đường đi khép kín và $$a\notin\gamma^*$$. *Chỉ số* (số vòng quấn) của $$\gamma$$ đối với $$a$$ là

$$
n(\gamma,a)=\frac{1}{2\pi i}\oint_\gamma\frac{dz}{z-a}.
$$

</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** $$n(\gamma,a)$$ là một số nguyên.
</div>

*Ý tưởng chứng minh.* Hàm $$g(t)=\int_a^t\frac{\gamma'(s)}{\gamma(s)-a}\,ds$$ là một "logarit theo dõi liên tục" của $$\gamma(t)-a$$ dọc đường đi. Khi đi hết một vòng, $$\gamma$$ quay về điểm cũ, nên $$e^{g}$$ quay về giá trị cũ, buộc $$g$$ tăng một bội của $$2\pi i$$.

<div class="textbook-proof" markdown="1">
Cho $$\gamma:[\alpha,\beta]\to\mathbb{C}$$. Đặt $$g(t)=\int_\alpha^t\dfrac{\gamma'(s)}{\gamma(s)-a}\,ds$$, liên tục trên $$[\alpha,\beta]$$ và khả vi trừ hữu hạn điểm, với $$g'(t)=\dfrac{\gamma'(t)}{\gamma(t)-a}$$. Xét $$h(t)=e^{-g(t)}\big(\gamma(t)-a\big)$$. Tại các điểm khả vi,

$$
h'(t)=e^{-g(t)}\Big(-g'(t)\big(\gamma(t)-a\big)+\gamma'(t)\Big)=0,
$$

nên $$h$$ hằng trên mỗi khúc, và do liên tục, hằng trên $$[\alpha,\beta]$$. Vậy $$e^{-g(\beta)}(\gamma(\beta)-a)=e^{-g(\alpha)}(\gamma(\alpha)-a)=\gamma(\alpha)-a$$. Vì $$\gamma(\beta)=\gamma(\alpha)\ne a$$, ta được $$e^{g(\beta)}=1$$, tức $$g(\beta)=2\pi ik$$ với $$k\in\mathbb{Z}$$ (bài 03-01). Nhưng $$g(\beta)=\oint_\gamma\frac{dz}{z-a}$$, nên $$n(\gamma,a)=k$$.
</div>

Chứng minh cũng cho cách hiểu hình học. Viết $$\gamma(t)-a=r(t)e^{i\theta(t)}$$ với $$r>0$$ và $$\theta$$ liên tục (một argument theo dõi liên tục). Khi đó $$g(t)=\ln\frac{r(t)}{r(\alpha)}+i\big(\theta(t)-\theta(\alpha)\big)$$, và

<div class="textbook-statement" markdown="1">
**Quy tắc đọc chỉ số.** $$n(\gamma,a)=\dfrac{\theta(\beta)-\theta(\alpha)}{2\pi}$$: tổng góc quay (tính dấu) của vectơ từ $$a$$ tới điểm chạy trên $$\gamma$$, chia cho $$2\pi$$. Quay ngược chiều kim đồng hồ tính dương.
</div>

## Chỉ số hằng trên mỗi thành phần

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Hàm $$a\mapsto n(\gamma,a)$$ hằng trên mỗi thành phần liên thông của $$\mathbb{C}\setminus\gamma^*$$, và bằng $$0$$ trên thành phần không bị chặn.
</div>

<div class="textbook-proof" markdown="1">
$$\gamma^*$$ compact nên $$U=\mathbb{C}\setminus\gamma^*$$ mở. Cho $$a\in U$$, đặt $$\delta=\operatorname{dist}(a,\gamma^*)>0$$. Với $$\lvert b-a\rvert<\delta/2$$ và $$z\in\gamma^*$$, ta có $$\lvert z-b\rvert>\delta/2$$ và

$$
\lvert n(\gamma,b)-n(\gamma,a)\rvert=\frac1{2\pi}\Big\lvert\oint_\gamma\frac{(b-a)\,dz}{(z-a)(z-b)}\Big\rvert\le\frac{\lvert b-a\rvert\,L(\gamma)}{2\pi\cdot\delta\cdot\delta/2}.
$$

Vậy $$n(\gamma,\cdot)$$ liên tục trên $$U$$. Một hàm liên tục, giá trị nguyên trên một tập liên thông là hằng (bài 01-01), nên $$n(\gamma,\cdot)$$ hằng trên mỗi thành phần.

Chọn $$R$$ với $$\gamma^*\subset D(0,R)$$. Tập $$\{\lvert z\rvert>R\}$$ liên thông, không giao $$\gamma^*$$, nên nằm trong một thành phần, chính là thành phần không bị chặn duy nhất. Với $$\lvert a\rvert>R$$, $$\lvert z-a\rvert\ge\lvert a\rvert-R$$ trên $$\gamma^*$$, nên $$\lvert n(\gamma,a)\rvert\le\dfrac{L(\gamma)}{2\pi(\lvert a\rvert-R)}<1$$ khi $$\lvert a\rvert$$ đủ lớn. Là số nguyên, nó bằng $$0$$.
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 3.** $$n(\gamma^-,a)=-n(\gamma,a)$$. Nếu $$\gamma_1,\gamma_2$$ khép kín cùng điểm gốc thì $$n(\gamma_1+\gamma_2,a)=n(\gamma_1,a)+n(\gamma_2,a)$$.
</div>

<div class="textbook-proof" markdown="1">
Suy ngay từ Mệnh đề 1 của bài 04-01.
</div>

## Ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 1 (đường tròn đi nhiều vòng).** $$\gamma(t)=a+re^{ikt}$$, $$t\in[0,2\pi]$$, $$k\in\mathbb{Z}$$. Tích phân trực tiếp: $$\frac1{2\pi i}\int_0^{2\pi}\frac{ikre^{ikt}}{re^{ikt}}\,dt=k$$. Vậy $$n(\gamma,b)=k$$ với $$\lvert b-a\rvert<r$$, và $$=0$$ với $$\lvert b-a\rvert>r$$ (Định lý 2).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (elip cho một tích phân thực).** Cho $$\gamma(t)=2\cos t+i\sin t$$, $$t\in[0,2\pi]$$. So với đường tròn $$\gamma_0(t)=2e^{it}$$: $$\lvert\gamma(t)-\gamma_0(t)\rvert=\lvert\sin t\rvert<2=\lvert\gamma_0(t)\rvert$$, nên theo bài tập 6 dưới đây, $$n(\gamma,0)=n(\gamma_0,0)=1$$. Mặt khác:

$$
\frac{\gamma'(t)}{\gamma(t)}=\frac{(-2\sin t+i\cos t)(2\cos t-i\sin t)}{4\cos^2t+\sin^2t}=\frac{-3\sin t\cos t+2i}{4\cos^2t+\sin^2t}.
$$

Phần thực có tích phân $$0$$ trên $$[0,2\pi]$$ (đổi $$t\to2\pi-t$$). Từ $$n(\gamma,0)=1$$ suy ra

$$
\int_0^{2\pi}\frac{dt}{4\cos^2t+\sin^2t}=\pi .
$$

Cách lý luận "chỉ số là số nguyên" ở đây cho ta giá trị một tích phân thực mà không cần tìm nguyên hàm. Tổng quát, với $$a,b>0$$, $$\int_0^{2\pi}\frac{dt}{a^2\cos^2t+b^2\sin^2t}=\frac{2\pi}{ab}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (đường ốc sên Pascal).** $$\gamma(t)=(1+2\cos t)e^{it}$$, $$t\in[0,2\pi]$$, có một vòng lớn và một vòng nhỏ nằm bên trong (khi $$1+2\cos t<0$$, tức $$t\in(\tfrac{2\pi}3,\tfrac{4\pi}3)$$). Vòng nhỏ cắt trục thực tại $$0$$ và $$1$$. Đếm góc quay:

- $$a=0{,}5$$ (trong vòng nhỏ): $$n(\gamma,a)=2$$;
- $$a=2$$ (trong vòng lớn, ngoài vòng nhỏ): $$n(\gamma,a)=1$$;
- $$a=-0{,}5$$ và $$a=1{,}5i$$ (ngoài cả hai): $$n(\gamma,a)=0$$.

Các giá trị này được kiểm bằng tích phân số (mpmath).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (phân thức trên đường khép kín).** Với $$\gamma$$ khép kín không qua $$\pm1$$, tách $$\dfrac1{z^2-1}=\dfrac12\Big(\dfrac1{z-1}-\dfrac1{z+1}\Big)$$:

$$
\oint_\gamma\frac{dz}{z^2-1}=\pi i\big(n(\gamma,1)-n(\gamma,-1)\big).
$$

Với $$\gamma=C(1,1)$$: $$n(\gamma,1)=1$$, $$n(\gamma,-1)=0$$, tích phân bằng $$\pi i$$. Với $$\gamma=C(0,2)$$: hai chỉ số đều bằng $$1$$, tích phân bằng $$0$$.
</div>

## Băng qua đường cong

Định lý 2 nói chỉ số chỉ có thể thay đổi khi $$a$$ băng qua $$\gamma^*$$. Có thể chứng minh (dùng Định lý 2 của bài 04-01 cho một cung tròn nhỏ quanh điểm băng qua) rằng:

<div class="textbook-statement" markdown="1">
**Quy tắc băng qua.** Khi $$a$$ băng qua một cung trơn của $$\gamma$$ mà $$\gamma$$ đi qua đúng một lần, từ bên phải sang bên trái theo hướng đi của $$\gamma$$, chỉ số tăng đúng $$1$$.
</div>

Quy tắc này cho cách đọc nhanh: bắt đầu từ thành phần không bị chặn (chỉ số $$0$$), băng dần vào trong và cộng, trừ $$1$$ ở mỗi lần băng. Với đường ốc sên ở Ví dụ 3, từ ngoài vào vòng lớn được $$1$$, vào tiếp vòng nhỏ được $$2$$.

Ta không chứng minh định lý đường cong Jordan trong khoá này. Nó nói thêm rằng với đường cong khép kín đơn (không tự cắt), phần bù có đúng hai thành phần và chỉ số trên thành phần bị chặn là $$\pm1$$.

## Minh hoạ

Thẻ "Chỉ số" tô màu mặt phẳng theo $$n(\gamma,a)$$ cho vài đường cong (đường tròn đi nhiều vòng, elip, ốc sên, số tám, hình vuông). Kéo điểm $$a$$ và kéo tham số $$t$$: mũi tên từ $$a$$ tới $$\gamma(t)$$ quay và cộng dồn góc.

{% include interactive-frame.html
  title="Chỉ số của đường cong"
  description="Kéo điểm a; mũi tên từ a tới γ(t) quay, góc tích luỹ chia 2π là n(γ, a). Màu nền theo chỉ số."
  path="interactives/chapter04/contour.html?tab=winding"
  height="660px"
%}

Reel dưới đây nhìn chỉ số theo một cách khác: vẽ phần ảo của nguyên hàm thành một mặt lưới trong không gian. Với hàm chỉnh hình và với $$\frac{1}{z^2}$$ mặt lưới khép kín nên tích phân trên đường khép kín bằng $$0$$. Với $$\frac{1}{z}$$ mặt lưới là bậc thang xoắn ốc của $$\log z$$: mỗi vòng quanh gốc leo thêm $$2\pi$$, nên đường đi quấn $$n$$ vòng leo đúng $$n$$ tầng. Phần cuối reel xem trước định lý thặng dư của chương 07.

{% include reel.html src="residue-3d.mp4" caption="Định lý thặng dư nhìn bằng 3D: z mũ n, e mũ z và 1/z² cho tấm lưới khép kín (tích phân bằng 0); Res/z xé tấm lưới thành bậc thang xoắn ốc, mỗi vòng leo 2π·Res; mặt Riemann của log z; hai cực điểm với ba đường đi; đường cong quấn hai vòng; công thức ∮ f dz = 2πi Σ Res (video có lời dẫn tiếng Việt, khoảng 5 phút 6 giây)." %}

## Bài tập

1. Với $$\gamma(t)=e^{3it}$$, $$t\in[0,2\pi]$$, tính $$n(\gamma,0)$$, $$n(\gamma,\tfrac12i)$$ và $$n(\gamma,2)$$.
2. Tính $$\displaystyle\oint_{C(0,2)}\frac{3z-1}{z(z-1)}\,dz$$.
3. Dùng Ví dụ 2 với $$\gamma(t)=3\cos t+2i\sin t$$ để tính $$\int_0^{2\pi}\dfrac{dt}{9\cos^2t+4\sin^2t}$$.
4. Chứng minh: nếu $$\gamma^*$$ nằm trong một nửa mặt phẳng mở không chứa $$a$$ thì $$n(\gamma,a)=0$$.
5. Với đường ốc sên ở Ví dụ 3, tính $$\oint_\gamma\dfrac{dz}{z-\tfrac12}+\oint_\gamma\dfrac{dz}{z-2}$$.
6. Chứng minh rằng nếu $$\gamma_0,\gamma_1$$ khép kín cùng tham số trên $$[\alpha,\beta]$$ và $$\lvert\gamma_1(t)-\gamma_0(t)\rvert<\lvert\gamma_0(t)-a\rvert$$ với mọi $$t$$, thì $$n(\gamma_1,a)=n(\gamma_0,a)$$. Gợi ý: xét $$\sigma(t)=\dfrac{\gamma_1(t)-a}{\gamma_0(t)-a}$$, nằm trong đĩa $$D(1,1)$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$3$$, $$3$$, $$0$$ (Ví dụ 1).
2. $$\dfrac{3z-1}{z(z-1)}=\dfrac1z+\dfrac2{z-1}$$; cả $$0$$ và $$1$$ ở trong $$C(0,2)$$: $$2\pi i(1+2)=6\pi i$$.
3. $$\dfrac{2\pi}{3\cdot2}=\dfrac\pi3\approx1{,}0472$$.
4. Nửa mặt phẳng $$H$$ không chứa $$a$$ là tập lồi, và $$\frac1{z-a}$$ chỉnh hình trên $$H$$; theo Định lý 2 của bài 04-04, tích phân bằng $$0$$.
5. $$2\pi i(2+1)=6\pi i$$.
6. $$\sigma$$ khép kín, $$\sigma^*\subset D(1,1)$$ không chứa $$0$$, nên $$n(\sigma,0)=0$$ (bài 4). Mà $$\dfrac{\sigma'}{\sigma}=\dfrac{\gamma_1'}{\gamma_1-a}-\dfrac{\gamma_0'}{\gamma_0-a}$$, nên $$0=n(\sigma,0)=n(\gamma_1,a)-n(\gamma_0,a)$$. (Đây là "định lý người dắt chó" của Chương 08.)

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$n(\gamma,a)=\frac1{2\pi i}\oint_\gamma\frac{dz}{z-a}$$ là số nguyên: tổng góc quay của $$\gamma(t)-a$$ chia $$2\pi$$.
- Chỉ số hằng trên mỗi thành phần liên thông của $$\mathbb{C}\setminus\gamma^*$$, bằng $$0$$ trên thành phần không bị chặn, tăng $$1$$ khi băng qua đường cong từ phải sang trái.
- Tích phân phân thức đơn giản: $$\oint_\gamma\sum_k\frac{c_k}{z-a_k}\,dz=2\pi i\sum_kc_k\,n(\gamma,a_k)$$.

</div>

Bài sau dùng chỉ số để phát biểu định lý Cauchy ở dạng tổng quát nhất.

## Video tham khảo

- [Định lý thặng dư nhìn bằng 3D](https://www.facebook.com/reel/1636548565165235): chỉ số hạng Res/z làm mặt tách thành đường xoắn ốc.
