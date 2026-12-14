---
layout: post
title: "Hàm lượng giác và hyperbolic phức"
chapter: '03'
order: 2
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Định nghĩa sin z, cos z, sinh z, cosh z qua hàm mũ; liên hệ cos(iz) = cosh z; công thức phần thực, phần ảo, mô-đun; không điểm chỉ nằm trên trục thực; sin z và cos z không bị chặn."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- định nghĩa $$\sin z$$, $$\cos z$$, $$\sinh z$$, $$\cosh z$$ và chuyển qua lại giữa lượng giác và hyperbolic;
- tách $$\sin(x+iy)$$, $$\cos(x+iy)$$ thành phần thực, phần ảo và tính mô-đun;
- chứng minh $$\sin z$$ chỉ có không điểm $$k\pi$$ và không bị chặn trên $$\mathbb{C}$$;
- giải phương trình $$\cos z=a$$, $$\sin z=a$$ bằng cách đặt $$t=e^{iz}$$.

</div>

Trên trục thực, $$\lvert\sin x\rvert\le1$$. Trong mặt phẳng phức, bất đẳng thức đó sai: $$\cos z=3$$ có nghiệm. Lý do nằm ở công thức Euler: $$\sin$$ và $$\cos$$ là tổ hợp của $$e^{iz}$$ và $$e^{-iz}$$, mà $$\lvert e^{\pm iz}\rvert=e^{\mp\operatorname{Im} z}$$ lớn tuỳ ý khi đi theo trục ảo.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm lượng giác và hyperbolic phức).** Với $$z\in\mathbb{C}$$,

$$
\cos z=\frac{e^{iz}+e^{-iz}}{2},\quad \sin z=\frac{e^{iz}-e^{-iz}}{2i},\quad \cosh z=\frac{e^{z}+e^{-z}}{2},\quad \sinh z=\frac{e^{z}-e^{-z}}{2}.
$$

Khi $$\cos z\ne0$$, đặt $$\tan z=\sin z/\cos z$$; tương tự $$\tanh z=\sinh z/\cosh z$$.
</div>

Với $$z=x$$ thực, công thức Euler (Định lý 2 của bài 03-01) cho $$\cos x$$, $$\sin x$$ quen thuộc. Bốn hàm này là hàm nguyên, và từ $$(e^{\pm iz})'=\pm ie^{\pm iz}$$:

$$
(\sin z)'=\cos z,\quad(\cos z)'=-\sin z,\quad(\sinh z)'=\cosh z,\quad(\cosh z)'=\sinh z .
$$

Thay $$e^z$$ bằng chuỗi luỹ thừa, ta được các chuỗi quen thuộc, hội tụ trên cả $$\mathbb{C}$$: $$\sin z=\sum_{m\ge0}(-1)^mz^{2m+1}/(2m+1)!$$, $$\cos z=\sum_{m\ge0}(-1)^mz^{2m}/(2m)!$$.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Liên hệ lượng giác và hyperbolic, các đồng nhất thức).** Với mọi $$z,w\in\mathbb{C}$$:

1. $$\cos(iz)=\cosh z$$, $$\sin(iz)=i\sinh z$$, $$\cosh(iz)=\cos z$$, $$\sinh(iz)=i\sin z$$;
2. $$\sin^2z+\cos^2z=1$$ và $$\cosh^2z-\sinh^2z=1$$;
3. $$\sin(z+w)=\sin z\cos w+\cos z\sin w$$, $$\cos(z+w)=\cos z\cos w-\sin z\sin w$$;
4. $$\sin$$, $$\cos$$ tuần hoàn chu kỳ $$2\pi$$; $$\sinh$$, $$\cosh$$ tuần hoàn chu kỳ $$2\pi i$$.
</div>

<div class="textbook-proof" markdown="1">
(1) Thay trực tiếp: $$\cos(iz)=\tfrac12(e^{-z}+e^{z})=\cosh z$$ và $$\sin(iz)=\tfrac1{2i}(e^{-z}-e^{z})=\tfrac{i}{2}(e^{z}-e^{-z})=i\sinh z$$; hai đẳng thức còn lại tương tự. (2) Đặt $$p=e^{iz}$$, $$q=e^{-iz}$$ với $$pq=1$$: $$\cos^2z+\sin^2z=\tfrac14(p+q)^2-\tfrac14(p-q)^2=pq=1$$. Đẳng thức hyperbolic suy ra từ (1). (3) Với $$p=e^{iz}$$, $$q=e^{-iz}$$, $$r=e^{iw}$$, $$s=e^{-iw}$$, vế phải của công thức sin bằng $$\tfrac1{4i}\big[(p-q)(r+s)+(p+q)(r-s)\big]=\tfrac1{4i}(2pr-2qs)=\tfrac{e^{i(z+w)}-e^{-i(z+w)}}{2i}$$, dùng Định lý 1 của bài 03-01. Công thức cos làm tương tự. (4) Suy ra từ chu kỳ $$2\pi i$$ của hàm mũ.
</div>

## Phần thực, phần ảo và mô-đun

<div class="textbook-theorem" markdown="1">
**Mệnh đề 2.** Với $$z=x+iy$$:

$$
\sin z=\sin x\cosh y+i\cos x\sinh y,\qquad \cos z=\cos x\cosh y-i\sin x\sinh y,
$$

$$
\lvert\sin z\rvert^2=\sin^2x+\sinh^2y,\qquad \lvert\cos z\rvert^2=\cos^2x+\sinh^2y .
$$

</div>

<div class="textbook-proof" markdown="1">
Theo công thức cộng và Mệnh đề 1, $$\sin(x+iy)=\sin x\cos(iy)+\cos x\sin(iy)=\sin x\cosh y+i\cos x\sinh y$$. Khi đó $$\lvert\sin z\rvert^2=\sin^2x\cosh^2y+\cos^2x\sinh^2y=\sin^2x(1+\sinh^2y)+\cos^2x\sinh^2y=\sin^2x+\sinh^2y$$. Với $$\cos z$$ làm tương tự.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $$\cos i=\cosh1\approx1{,}5431$$, lớn hơn $$1$$.
- $$\sin(1+i)=\sin1\cosh1+i\cos1\sinh1\approx1{,}2985+0{,}6350i$$.
- $$\lvert\sin(1+2i)\rvert=\sqrt{\sin^21+\sinh^22}\approx3{,}7232$$.
- $$\tan i=\dfrac{i\sinh1}{\cosh1}=i\tanh1\approx0{,}7616i$$.
</div>

## Không điểm và tính không bị chặn

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Không điểm của $$\sin$$ và $$\cos$$).** $$\sin z=0$$ khi và chỉ khi $$z=k\pi$$, $$k\in\mathbb{Z}$$. $$\cos z=0$$ khi và chỉ khi $$z=\tfrac\pi2+k\pi$$. Không có không điểm nào ngoài trục thực.
</div>

<div class="textbook-proof" markdown="1">
Theo Mệnh đề 2, $$\sin z=0$$ khi và chỉ khi $$\sin^2x+\sinh^2y=0$$, tức $$\sin x=0$$ và $$\sinh y=0$$. Điều kiện sau cho $$y=0$$ (vì $$\sinh$$ thực đơn ánh và $$\sinh0=0$$), điều kiện đầu cho $$x=k\pi$$. Với $$\cos$$ làm tương tự.
</div>

Do đó $$\tan z$$ xác định và chỉnh hình trên $$\mathbb{C}\setminus\{\tfrac\pi2+k\pi\}$$, không có "điểm xấu" nào ngoài những điểm đã biết trên trục thực.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 4 ($$\sin$$, $$\cos$$ không bị chặn).** Với $$z=x+iy$$: $$\lvert\sinh y\rvert\le\lvert\sin z\rvert\le\cosh y$$. Nói riêng $$\lvert\sin(iy)\rvert=\lvert\sinh y\rvert\to\infty$$ khi $$\lvert y\rvert\to\infty$$.
</div>

<div class="textbook-proof" markdown="1">
Từ $$\lvert\sin z\rvert^2=\sin^2x+\sinh^2y$$ và $$0\le\sin^2x\le1$$, ta có $$\sinh^2y\le\lvert\sin z\rvert^2\le1+\sinh^2y=\cosh^2y$$.
</div>

Ở Chương 05, định lý Liouville cho biết hàm nguyên bị chặn phải là hằng. Mệnh đề 4 phù hợp với điều đó: $$\sin$$ không hằng nên không thể bị chặn trên $$\mathbb{C}$$, dù nó bị chặn trên trục thực.

## Giải phương trình lượng giác phức

Đặt $$t=e^{iz}$$ (luôn khác $$0$$). Phương trình $$\cos z=a$$ thành $$t+1/t=2a$$, tức $$t^2-2at+1=0$$.

<div class="textbook-example" markdown="1">
**Ví dụ 2 ($$\cos z=3$$).** $$t^2-6t+1=0$$ cho $$t=3\pm2\sqrt2$$, hai số dương có tích bằng $$1$$. Từ $$e^{iz}=t$$: $$iz=\ln t+2\pi ik$$, nên $$z=2\pi k-i\ln(3\pm2\sqrt2)$$. Vì $$\ln(3-2\sqrt2)=-\ln(3+2\sqrt2)$$, nghiệm là

$$
z=2\pi k\pm i\ln(3+2\sqrt2)\approx2\pi k\pm1{,}7627\,i,\qquad k\in\mathbb{Z}.
$$

Kiểm tra: $$\cos(1{,}7627\,i)=\cosh1{,}7627\approx3{,}0000$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 ($$\sin z=2$$).** $$\dfrac{t-1/t}{2i}=2$$ cho $$t^2-4it-1=0$$, tức $$t=i(2\pm\sqrt3)$$. Khi đó $$iz=\ln(2\pm\sqrt3)+i\left(\tfrac\pi2+2\pi k\right)$$ và

$$
z=\frac\pi2+2\pi k\mp i\ln(2+\sqrt3)\approx\frac\pi2+2\pi k\mp1{,}3170\,i .
$$

Kiểm tra bằng Mệnh đề 2: $$\sin\left(\tfrac\pi2+iy\right)=\cosh y$$, và $$\cosh1{,}3170\approx2$$.
</div>

## Ảnh của lưới qua $$\sin z$$

Theo Mệnh đề 2, với $$w=u+iv=\sin z$$:

- đường ngang $$y=c\ne0$$ có ảnh là elip $$\dfrac{u^2}{\cosh^2c}+\dfrac{v^2}{\sinh^2c}=1$$;
- đường dọc $$x=c$$ (với $$\sin c,\cos c\ne0$$) có ảnh nằm trên hyperbol $$\dfrac{u^2}{\sin^2c}-\dfrac{v^2}{\cos^2c}=1$$.

Vì $$\cosh^2c-\sinh^2c=1$$ và $$\sin^2c+\cos^2c=1$$, mọi elip và hyperbol này có chung hai tiêu điểm $$\pm1$$. Hai họ đường cong cắt nhau vuông góc trừ tại $$\pm1$$, là ảnh của các không điểm $$\tfrac\pi2+k\pi$$ của $$(\sin z)'=\cos z$$.

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Ảnh của đường $$y=1$$ là elip bán trục $$\cosh1\approx1{,}5431$$ (ngang) và $$\sinh1\approx1{,}1752$$ (dọc), tiêu điểm tại $$\pm\sqrt{\cosh^21-\sinh^21}=\pm1$$. Khi $$x$$ chạy hết một chu kỳ $$[0,2\pi)$$, ảnh đi đúng một vòng elip.
</div>

{% include interactive-frame.html
  title="Ảnh của lưới qua sin z"
  description="Chọn sin z: đường ngang thành elip, đường dọc thành hyperbol cùng tiêu điểm ±1."
  path="interactives/chapter03/elementary.html?tab=grid&fn=sin"
  height="660px"
%}

## Bài tập

1. Tính $$\cos\left(\tfrac\pi2+i\right)$$ và $$\sinh(1+i)$$.
2. Giải $$\cosh z=-1$$.
3. Chứng minh $$\sin z=\sin w$$ khi và chỉ khi $$w=z+2\pi k$$ hoặc $$w=\pi-z+2\pi k$$.
4. Chứng minh $$\tan z$$ không bao giờ nhận giá trị $$i$$ hay $$-i$$.
5. Chứng minh $$\lvert\cos z\rvert\ge\lvert\sinh y\rvert$$ và suy ra $$\lvert\tan z\rvert\to1$$ khi $$\lvert y\rvert\to\infty$$, đều theo $$x$$.
6. Giải $$\sin z=i$$.

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$\cos\left(\tfrac\pi2+i\right)=\cos\tfrac\pi2\cosh1-i\sin\tfrac\pi2\sinh1=-i\sinh1\approx-1{,}1752i$$. $$\sinh(1+i)=-i\sin(i(1+i))=-i\sin(-1+i)$$; tính trực tiếp: $$\sinh(1+i)=\sinh1\cos1+i\cosh1\sin1\approx0{,}6350+1{,}2985i$$.
2. $$\cosh z=-1\iff e^z+e^{-z}+2=0\iff(e^z+1)^2=0\iff e^z=-1$$, nên $$z=(2k+1)\pi i$$. Mỗi nghiệm là nghiệm kép: $$(\cosh z)'=\sinh z$$ cũng bằng $$0$$ tại đó.
3. $$\sin z-\sin w=2\cos\tfrac{z+w}{2}\sin\tfrac{z-w}{2}$$ (suy ra từ công thức cộng). Bằng $$0$$ khi $$\tfrac{z-w}2=k\pi$$ hoặc $$\tfrac{z+w}2=\tfrac\pi2+k\pi$$, theo Định lý 3.
4. $$\tan z=i$$ cho $$e^{iz}-e^{-iz}=-(e^{iz}+e^{-iz})$$, tức $$2e^{iz}=0$$: vô lý. Với $$-i$$ ta được $$2e^{-iz}=0$$.
5. $$\lvert\cos z\rvert^2=\cos^2x+\sinh^2y\ge\sinh^2y$$. Khi đó $$\lvert\tan z\rvert^2=\dfrac{\sin^2x+\sinh^2y}{\cos^2x+\sinh^2y}$$, tử và mẫu sai khác không quá $$1$$, mẫu $$\ge\sinh^2y\to\infty$$.
6. $$t^2+2t-1=0$$ với $$t=e^{iz}$$ cho $$t=-1\pm\sqrt2$$. Với $$t=\sqrt2-1>0$$: $$z=2\pi k-i\ln(\sqrt2-1)=2\pi k+i\ln(1+\sqrt2)$$. Với $$t=-(1+\sqrt2)<0$$: $$z=(2k+1)\pi-i\ln(1+\sqrt2)$$. Số $$\ln(1+\sqrt2)\approx0{,}8814$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $$\cos z$$, $$\sin z$$, $$\cosh z$$, $$\sinh z$$ là tổ hợp của hàm mũ, là hàm nguyên, và $$\cos(iz)=\cosh z$$, $$\sin(iz)=i\sinh z$$.
- Các đồng nhất thức đại số ($$\sin^2+\cos^2=1$$, công thức cộng) vẫn đúng.
- $$\lvert\sin z\rvert^2=\sin^2x+\sinh^2y$$: không điểm chỉ là $$k\pi$$, và $$\sin$$ không bị chặn theo phương dọc.
- Phương trình $$\cos z=a$$, $$\sin z=a$$ luôn có nghiệm, tìm bằng cách đặt $$t=e^{iz}$$.

</div>

Bài sau đảo ngược hàm mũ: logarit phức, có vô số giá trị.
