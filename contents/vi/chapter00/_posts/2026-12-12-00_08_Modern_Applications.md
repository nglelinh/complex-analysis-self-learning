---
layout: post
title: "Ứng dụng hiện đại: phasor, đồ hoạ 2D, điều chế tín hiệu và qubit"
chapter: '00'
order: 8
lang: vi
categories:
- chapter00
lesson_type: optional
excerpt: "Bốn nơi số phức làm việc hằng ngày: phasor trong mạch điện xoay chiều, phép quay trong đồ hoạ 2D, điều chế IQ/QPSK trong truyền thông và biên độ phức của qubit, mỗi nơi có một ví dụ số kiểm chứng được."
---

Mỗi lần bạn xem một video qua Wi-Fi, mở một trò chơi 2D hay đọc về máy tính lượng tử, những con số có dạng $$a+bi$$ đang chạy phía sau. Điều đó không phải ngẫu nhiên: cả ba hiện tượng này đều có một thứ chung là *dao động* hoặc *phép quay*, và số phức là ngôn ngữ ngắn gọn nhất để nói về chúng. Bài này lấy bốn ứng dụng và mỗi cái một ví dụ số mà bạn có thể tự kiểm tra bằng Python.

## Bốn phần chính

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** Cùng một ý tưởng của Chương 00, "nhân với $$e^{i\theta}$$ là quay góc $$\theta$$", xuất hiện ở bốn nơi:

1. **Mạch xoay chiều:** điện áp, dòng điện hình sin được thay bằng một số phức (phasor), phương trình vi phân thành phương trình đại số $$V=ZI$$.
2. **Đồ hoạ 2D:** phép quay quanh một tâm là $$z\mapsto e^{i\alpha}(z-c)+c$$.
3. **Truyền thông:** một ký hiệu truyền đi là một số phức $$I+iQ$$, sóng mang là $$\operatorname{Re}\big((I+iQ)e^{i\omega_ct}\big)$$.
4. **Lượng tử:** trạng thái của một qubit là cặp biên độ phức $$(\alpha,\beta)$$, xác suất là bình phương mô-đun.
</div>

## Phasor và mạch điện xoay chiều

Một điện áp hình sin $$v(t)=V_m\cos(\omega t+\varphi)$$ bằng phần thực của $$V_me^{i\varphi}e^{i\omega t}$$. Số phức $$V=V_me^{i\varphi}$$, gọi là *phasor*, chứa biên độ và pha; nhân với $$e^{i\omega t}$$ cho phần quay theo thời gian. Vì $$\frac{d}{dt}e^{i\omega t}=i\omega e^{i\omega t}$$, lấy đạo hàm tương ứng với phép nhân với $$i\omega$$, và với phép tích phân là chia cho $$i\omega$$. Do đó mỗi linh kiện có một *trở kháng phức* ở tần số $$\omega$$:

$$
Z_R=R,\qquad Z_L=i\omega L,\qquad Z_C=\frac{1}{i\omega C}=-\frac{i}{\omega C},
$$

và định luật Ohm trở thành $$V=ZI$$ cho mạch nối tiếp với $$Z=Z_R+Z_L+Z_C$$.

<div class="textbook-example" markdown="1">
**Mạch RLC nối tiếp.** Cho $$R=10\,\Omega$$, $$L=50\,\text{mH}$$, $$C=100\,\mu\text{F}$$, nguồn $$220\,\text{V}$$ (hiệu dụng), $$f=50\,\text{Hz}$$, tức $$\omega=100\pi\approx314{,}16\,\text{rad/s}$$. Khi đó $$\omega L\approx15{,}708\,\Omega$$ và $$\dfrac1{\omega C}\approx31{,}831\,\Omega$$, nên

$$
Z=10+i(15{,}708-31{,}831)\approx10-16{,}123\,i\ \Omega,\qquad \lvert Z\rvert\approx18{,}972\,\Omega,\quad\arg Z\approx-58{,}19^\circ.
$$

Phasor dòng điện $$I=V/Z$$ có mô-đun $$220/18{,}972\approx11{,}60\,\text{A}$$ và argument $$+58{,}19^\circ$$: dòng điện *sớm pha* hơn điện áp, vì mạch mang tính dung kháng ($$\omega L<1/\omega C$$). Cộng hưởng xảy ra khi phần ảo triệt tiêu, tức $$\omega_0=1/\sqrt{LC}$$, $$f_0=\dfrac1{2\pi\sqrt{LC}}\approx71{,}18\,\text{Hz}$$; khi đó $$Z=R=10\,\Omega$$ và dòng đạt $$220/10=22\,\text{A}$$.
</div>

<details markdown="1">
<summary>Kiểm tra bằng Python</summary>

```python
import numpy as np
f, R, L, C, V = 50, 10, 50e-3, 100e-6, 220
w = 2*np.pi*f
Z = R + 1j*(w*L - 1/(w*C))
I = V / Z
print(abs(Z), np.degrees(np.angle(Z)))        # 18.972..., -58.19...
print(abs(I), np.degrees(np.angle(I)))        # 11.595..., 58.19...
print(1/(2*np.pi*np.sqrt(L*C)))               # 71.176...
```

</details>

Bước kiểm tra đáng làm: nghiệm phasor có thật sự thoả phương trình vi phân $$L\dot i+Ri+\frac1C\int i\,dt=v(t)$$ trong miền thời gian hay không? Thay $$i(t)=\sqrt2\,\lvert I\rvert\cos(\omega t+\arg I)$$ và $$v(t)=\sqrt2\cdot220\cos\omega t$$ vào vế trái và so với vế phải trên lưới 2001 điểm trong $$40\,\text{ms}$$: độ lệch lớn nhất chỉ cỡ $$2\times10^{-3}\,\text{V}$$ so với biên độ $$311\,\text{V}$$, và đó chỉ là sai số của đạo hàm số.

## Đồ hoạ 2D: quay quanh một điểm

Quay điểm $$z$$ một góc $$\alpha$$ quanh tâm $$c$$ là $$w=e^{i\alpha}(z-c)+c$$: tịnh tiến $$c$$ về gốc, nhân với $$e^{i\alpha}$$, rồi tịnh tiến lại. Mọi phép đồng dạng giữ hướng đều có dạng $$z\mapsto az+b$$, nên một sprite lưu hai số phức $$(a,b)$$; hợp hai phép là $$a_2(a_1z+b_1)+b_2=(a_2a_1)z+(a_2b_1+b_2)$$, vẫn hai số phức.

<div class="textbook-example" markdown="1">
**Quay $$(3,1)$$ quanh $$(1,1)$$ góc $$30^\circ$$.** Với $$z=3+i$$, $$c=1+i$$: $$z-c=2$$, nên $$w=2e^{i\pi/6}+1+i=(\sqrt3+i)+1+i=(1+\sqrt3)+2i\approx2{,}732+2i$$. Cách dùng ma trận $$\begin{pmatrix}\cos30^\circ&-\sin30^\circ\\ \sin30^\circ&\cos30^\circ\end{pmatrix}$$ cho cùng kết quả. Khi quay liên tục, ta nhân với cùng một $$e^{i\,\delta\alpha}$$ ở mỗi khung hình và định kỳ chuẩn hoá $$z\leftarrow z/\lvert z\rvert$$ để sai số làm tròn không làm mô-đun trôi dần.
</div>

## Điều chế tín hiệu: IQ và QPSK

Máy phát vô tuyến không gửi một số phức mà gửi sóng thực. Một ký hiệu $$s=I+iQ$$ được điều chế lên sóng mang tần số $$f_c$$ bằng

$$
x(t)=\operatorname{Re}\big(s\,e^{2\pi if_ct}\big)=I\cos(2\pi f_ct)-Q\sin(2\pi f_ct).
$$

Với QPSK, bốn ký hiệu là $$\tfrac1{\sqrt2}(\pm1\pm i)$$, nằm trên các góc $$45^\circ,135^\circ,225^\circ,315^\circ$$ của đường tròn đơn vị; mỗi ký hiệu mang hai bit. Bộ thu giải điều chế để lấy lại số phức $$\hat s$$ rồi quyết định theo góc phần tư. Nếu bộ dao động của bộ thu lệch pha một góc $$\theta$$, mọi ký hiệu bị nhân với $$e^{i\theta}$$, tức cả chòm sao bị *quay* $$\theta$$.

<div class="textbook-example" markdown="1">
**Sai pha $$10^\circ$$.** Ký hiệu $$s=\frac{1+i}{\sqrt2}$$ (góc $$45^\circ$$) nhận về $$\hat s=se^{i\cdot10^\circ}\approx0{,}574+0{,}819i$$, có góc $$55^\circ$$, vẫn trong góc phần tư thứ nhất nên quyết định vẫn đúng: ranh giới quyết định ở $$0^\circ$$ và $$90^\circ$$ cách ký hiệu đúng $$45^\circ$$, nên lỗi pha chỉ gây sai khi vượt quá $$45^\circ$$. Để bù, bộ thu ước lượng $$\hat\theta$$ rồi nhân $$\hat s$$ với $$e^{-i\hat\theta}$$, ở đây cho lại $$0{,}707+0{,}707i$$.
</div>

## Qubit và biên độ phức

Trạng thái một qubit là $$\lvert\psi\rangle=\alpha\lvert0\rangle+\beta\lvert1\rangle$$ với $$\alpha,\beta\in\mathbb{C}$$ và $$\lvert\alpha\rvert^2+\lvert\beta\rvert^2=1$$. Khi đo trong cơ sở $$\{\lvert0\rangle,\lvert1\rangle\}$$, kết quả $$0$$ có xác suất $$\lvert\alpha\rvert^2$$ và kết quả $$1$$ có xác suất $$\lvert\beta\rvert^2$$. Nhân cả trạng thái với $$e^{i\gamma}$$ (pha toàn cục) không đổi mọi xác suất. Nhưng pha *tương đối* giữa $$\alpha$$ và $$\beta$$ có tác dụng thật, như định lý sau cho thấy.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Pha tương đối trở thành xác suất).** Cho $$\lvert\psi_\varphi\rangle=\dfrac{1}{\sqrt2}\big(\lvert0\rangle+e^{i\varphi}\lvert1\rangle\big)$$. Áp dụng cổng Hadamard $$H=\dfrac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$$ rồi đo trong cơ sở chuẩn, xác suất nhận kết quả $$0$$ là $$\cos^2(\varphi/2)$$.
</div>

<div class="textbook-proof" markdown="1">
Ta có $$H\lvert\psi_\varphi\rangle=\Big(\dfrac{1+e^{i\varphi}}{2},\ \dfrac{1-e^{i\varphi}}{2}\Big)$$. Xác suất nhận $$0$$ là $$\dfrac{\lvert1+e^{i\varphi}\rvert^2}{4}=\dfrac{2+2\cos\varphi}{4}=\cos^2\dfrac\varphi2$$, vì $$\lvert1+e^{i\varphi}\rvert^2=(1+e^{i\varphi})(1+e^{-i\varphi})=2+2\cos\varphi$$.
</div>

Số liệu: $$\varphi=0$$ cho xác suất $$1$$; $$\varphi=\pi/3$$ cho $$\cos^2(\pi/6)=0{,}75$$; $$\varphi=\pi/2$$ cho $$0{,}5$$; $$\varphi=\pi$$ cho $$0$$. Cách tham số hoá chuẩn của một trạng thái là $$\alpha=\cos(\vartheta/2)$$, $$\beta=e^{i\varphi}\sin(\vartheta/2)$$ (điểm trên mặt cầu Bloch); với $$\vartheta=60^\circ$$ và $$\varphi=90^\circ$$ ta có $$\alpha\approx0{,}866$$, $$\beta=0{,}5i$$ và xác suất $$0{,}75$$ và $$0{,}25$$. Mặt cầu Bloch tương ứng với mặt cầu Riemann của Chương 01 qua tỉ số $$\beta/\alpha$$.

## Bài tập

1. Một mạch nối tiếp có $$Z=3+4i\ \Omega$$, điện áp phasor $$V=10\angle0^\circ\ \text{V}$$. Tính phasor dòng điện.
2. Quay điểm $$(0,2)$$ quanh $$(1,1)$$ góc $$90^\circ$$ ngược chiều kim đồng hồ.
3. Một ký hiệu QPSK $$\frac{1-i}{\sqrt2}$$ bị lệch pha $$20^\circ$$ rồi $$50^\circ$$. Quyết định có còn đúng không?
4. Với $$\varphi=2\pi/3$$, xác suất kết quả $$0$$ trong Định lý 1 là bao nhiêu?

<details markdown="1">
<summary>Đáp án và hướng dẫn</summary>

1. $$\lvert Z\rvert=5$$, $$\arg Z=\arctan(4/3)\approx53{,}13^\circ$$. Vậy $$I=V/Z=2\angle-53{,}13^\circ\ \text{A}$$: dòng chậm pha $$53{,}13^\circ$$ vì mạch có tính cảm kháng.
2. $$z-c=(0+2i)-(1+i)=-1+i$$, nhân với $$i$$ được $$-i-1$$, cộng $$c$$: $$-1-i+1+i=0$$. Kết quả là gốc $$(0,0)$$.
3. Ký hiệu nằm ở góc $$-45^\circ$$ (góc phần tư thứ tư). Lệch $$20^\circ$$ cho $$-25^\circ$$, vẫn trong góc phần tư thứ tư: đúng. Lệch $$50^\circ$$ cho $$+5^\circ$$, rơi sang góc phần tư thứ nhất: sai.
4. $$\cos^2(\pi/3)=\left(\tfrac12\right)^2=\tfrac14$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Phasor biến đạo hàm theo thời gian thành phép nhân $$i\omega$$ và mạch xoay chiều thành đại số phức $$V=ZI$$; ví dụ RLC cho $$\lvert Z\rvert\approx18{,}97\,\Omega$$ và cộng hưởng ở $$f_0\approx71{,}18\,\text{Hz}$$.
- Phép quay trong đồ hoạ 2D là $$z\mapsto e^{i\alpha}(z-c)+c$$; phép đồng dạng lưu bằng hai số phức.
- Tín hiệu IQ là phần thực của $$(I+iQ)e^{i\omega_ct}$$; lỗi pha là một phép quay chòm sao.
- Qubit là cặp biên độ phức; pha tương đối trở thành xác suất qua $$\cos^2(\varphi/2)$$.

</div>

## Tài liệu

- J. W. Brown, R. V. Churchill, *Complex Variables and Applications*, phần ứng dụng kỹ thuật.
- J. G. Proakis, M. Salehi, *Digital Communications*, chương về điều chế tín hiệu.
- M. A. Nielsen, I. L. Chuang, *Quantum Computation and Quantum Information*, Chương 1.
- T. Needham, *Visual Complex Analysis*, Chương 1.
