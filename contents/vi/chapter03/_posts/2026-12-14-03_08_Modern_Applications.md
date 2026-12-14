---
layout: post
title: "Ứng dụng hiện đại"
chapter: '03'
order: 8
lang: vi
categories:
- chapter03
lesson_type: optional
excerpt: "Logarit phức trong xử lý pha: gỡ pha (phase unwrapping) cho radar giao thoa InSAR và bản đồ từ trường MRI; luỹ thừa phức (iω)^α trong mô hình vật liệu và điện hoá bậc phân số, nơi chọn sai nhánh cho kết quả sai hẳn."
---

Chương 03 cho hai công cụ: logarit phức với nhánh chính $$\operatorname{Arg}\in(-\pi,\pi]$$, và luỹ thừa phức $$z^\alpha=e^{\alpha\operatorname{Log} z}$$. Cả hai được dùng hằng ngày trong xử lý tín hiệu và mô hình vật liệu, và ở cả hai chỗ, lỗi chọn nhánh cho ra số sai chứ không chỉ sai về hình thức.

## Hai ứng dụng

<div class="textbook-statement" markdown="1">
**Tóm lược.**

1. **Xử lý pha:** máy đo chỉ cho $$\operatorname{Arg}$$ của tín hiệu phức, tức pha "bị cuộn" vào $$(-\pi,\pi]$$. Muốn biết pha thật (độ dịch chuyển mặt đất, độ lệch từ trường), phải gỡ cuộn, tức là chọn lại số nguyên $$k$$ trong $$\operatorname{Arg} z+2\pi k$$ sao cho pha liên tục.
2. **Mô hình bậc phân số:** trở kháng và mô-đun đàn hồi dạng $$(i\omega)^\alpha$$ dùng nhánh chính; nhánh khác cho pha sai một bội của $$2\pi\alpha$$.
</div>

## Gỡ pha: chọn nhánh dọc theo một dãy số

Radar giao thoa (InSAR) gửi sóng xuống mặt đất hai lần, cách nhau vài ngày, và so pha của hai tín hiệu phản xạ tại mỗi điểm ảnh. Máy cộng hưởng từ (MRI) đo pha của tín hiệu ở hai thời điểm vọng (echo). Cả hai đều chỉ đọc được $$\operatorname{Arg}$$ của một số phức, nên pha thật $$\varphi$$ và pha đo được $$\operatorname{Arg} e^{i\varphi}$$ sai khác $$2\pi k$$ chưa biết.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Gỡ pha một chiều).** Cho dãy pha thật $$\varphi_0,\varphi_1,\dots$$ với $$\lvert\varphi_{n+1}-\varphi_n\rvert<\pi$$ mọi $$n$$, và pha đo được $$w_n=\operatorname{Arg} e^{i\varphi_n}$$. Đặt $$u_0=w_0$$ và

$$
u_{n+1}=u_n+\operatorname{Arg}\big(e^{i(w_{n+1}-w_n)}\big).
$$

Khi đó $$u_n=\varphi_n-\varphi_0+w_0$$ với mọi $$n$$, tức $$u_n$$ là pha thật sai khác một hằng số $$2\pi k_0$$.
</div>

<div class="textbook-proof" markdown="1">
$$e^{i(w_{n+1}-w_n)}=e^{i(\varphi_{n+1}-\varphi_n)}$$, nên $$\operatorname{Arg}$$ của nó là số duy nhất trong $$(-\pi,\pi]$$ sai khác $$\varphi_{n+1}-\varphi_n$$ một bội của $$2\pi$$. Vì $$\varphi_{n+1}-\varphi_n$$ đã nằm trong $$(-\pi,\pi)$$, số đó chính là $$\varphi_{n+1}-\varphi_n$$. Cộng dồn ta được kết luận.
</div>

Điều kiện $$\lvert\varphi_{n+1}-\varphi_n\rvert<\pi$$ đóng vai trò như điều kiện Nyquist: lấy mẫu đủ dày để pha không nhảy quá nửa vòng giữa hai mẫu.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (gỡ pha thành công và thất bại).** Pha thật $$\varphi_n=0{,}9n$$, $$n=0,\dots,7$$. Pha đo được là

$$
0;\ 0{,}9;\ 1{,}8;\ 2{,}7;\ -2{,}6832;\ -1{,}7832;\ -0{,}8832;\ 0{,}0168,
$$

với bước nhảy $$-2\pi$$ giữa $$n=3$$ và $$n=4$$. Mệnh đề 1 cho lại $$0;\ 0{,}9;\ \dots;\ 6{,}3$$. Nếu pha thật là $$\varphi_n=3{,}5n$$ (bước lớn hơn $$\pi$$), thuật toán cho $$u_n=-2{,}7832n$$: mỗi bước bị hiểu thành $$3{,}5-2\pi\approx-2{,}7832$$, và pha gỡ ra đi ngược chiều.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (độ lún mặt đất bằng InSAR).** Với sóng radar băng C, bước sóng $$\lambda\approx5{,}6$$ cm, độ dịch chuyển theo hướng nhìn là $$d=\dfrac{\lambda\,\Delta\varphi}{4\pi}$$: mỗi vòng pha $$2\pi$$ ứng với $$2{,}8$$ cm. Nếu pha thật tại một điểm là $$14$$ rad thì $$d\approx6{,}24$$ cm. Pha đo được chỉ là $$\operatorname{Arg}e^{14i}\approx1{,}4336$$ rad, ứng với $$0{,}64$$ cm. Thiếu bước gỡ pha, ta báo sai độ lún gần mười lần.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (bản đồ từ trường MRI).** Tại một điểm ảnh, tín hiệu ở hai thời điểm vọng cách nhau $$\Delta TE=2{,}46$$ ms có pha $$\varphi_1=3{,}0$$ và $$\varphi_2=-2{,}9$$ rad. Hiệu thô $$\varphi_2-\varphi_1=-5{,}9$$ rad là sai. Cách đúng là lấy $$\operatorname{Arg}$$ của tỷ số, tức $$\operatorname{Arg}(z_2\bar z_1)$$:

$$
\Delta\varphi=\operatorname{Arg}\big(e^{-2{,}9i}e^{-3{,}0i}\big)=-5{,}9+2\pi\approx0{,}3832\ \text{rad},
$$

nên độ lệch tần số là $$\Delta f=\dfrac{\Delta\varphi}{2\pi\,\Delta TE}\approx24{,}79$$ Hz. Đây là Mệnh đề 4 của bài 03-03: $$\operatorname{Arg}(z_2\bar z_1)$$ và $$\operatorname{Arg} z_2-\operatorname{Arg} z_1$$ lệch nhau $$2\pi$$ khi hiệu ra khỏi $$(-\pi,\pi]$$.
</div>

<details markdown="1">
<summary>Đoạn mã gỡ pha</summary>

```python
import cmath, math

def unwrap(w):
    u = [w[0]]
    for a, b in zip(w, w[1:]):
        d = cmath.phase(cmath.exp(1j*(b - a)))   # Arg cua e^{i(b-a)}, nam trong (-pi, pi]
        u.append(u[-1] + d)
    return u

w = [cmath.phase(cmath.exp(1j*0.9*n)) for n in range(8)]
print([round(x, 4) for x in w])           # pha do duoc
print([round(x, 4) for x in unwrap(w)])   # 0.0, 0.9, ..., 6.3
```

</details>

Trong ảnh hai chiều, việc gỡ pha khó hơn nhiều: đi theo hai đường khác nhau giữa hai điểm ảnh có thể cho hai kết quả khác nhau, khi giữa hai đường có một điểm mà pha "xoay một vòng" quanh nó. Điểm như vậy đóng vai trò điểm rẽ nhánh của bài 03-04, và các thuật toán gỡ pha hai chiều (ví dụ của Goldstein, Zebker và Werner, 1988) đặt "lát cắt" nối các điểm này để cấm đường đi băng qua.

## Luỹ thừa phức trong mô hình bậc phân số

Nhiều vật liệu (polyme, mô sinh học) và nhiều điện cực không hành xử như lò xo, giảm chấn hay tụ điện lý tưởng, mà như một phần tử "nằm giữa". Mô hình phổ biến là luỹ thừa bậc phân số của $$i\omega$$:

- phần tử pha không đổi (CPE) trong điện hoá: $$Z(\omega)=\dfrac{1}{Q\,(i\omega)^n}$$, $$0<n<1$$;
- phần tử spring-pot trong lưu biến học: $$G^*(\omega)=c\,(i\omega)^\alpha$$.

Với $$\omega>0$$, nhánh chính cho $$(i\omega)^\alpha=\omega^\alpha e^{i\pi\alpha/2}$$: pha không đổi $$\pi\alpha/2$$ ở mọi tần số. Với spring-pot, hệ số tổn hao $$\tan\delta=\tan(\pi\alpha/2)$$ không phụ thuộc $$\omega$$; ví dụ $$\alpha=0{,}5$$ cho $$\tan\delta=1$$, pha $$45^\circ$$.

<div class="textbook-example" markdown="1">
**Ví dụ 4 (trở kháng CPE và lỗi chọn nhánh).** Với $$Q=10^{-5}$$, $$n=0{,}8$$, $$\omega=1000$$ rad/s: $$\omega^n=1000^{0{,}8}\approx251{,}19$$ và

$$
Z=\frac{1}{10^{-5}\cdot251{,}19\cdot e^{0{,}4\pi i}}\approx398{,}11\,e^{-0{,}4\pi i}\approx123{,}02-378{,}62i\ \Omega,
$$

pha $$-72^\circ$$. Nếu một chương trình tính $$(i\omega)^n$$ với argument $$\tfrac\pi2+2\pi$$ thay cho $$\tfrac\pi2$$ (một nhánh khác của $$\log(i\omega)$$), pha bị cộng thêm $$2\pi n=1{,}6\pi$$, tức $$-72^\circ-288^\circ=-360^\circ$$, và kết quả là $$Z\approx398{,}11\ \Omega$$ thuần thực: một điện trở. Một phần tử có tính tụ điện bị báo thành điện trở, chỉ vì chọn sai nhánh.
</div>

Khi khớp mô hình với dữ liệu đo, các thư viện tính $$(i\omega)^n$$ bằng hàm luỹ thừa phức chính (ví dụ toán tử luỹ thừa của Python với số phức), nên kết quả đúng. Lỗi thường xảy ra khi tự viết $$(i\omega)^n$$ thành $$\exp(n\log(\cdot))$$ với một hàm log tự cài, hoặc tách $$(i\omega)^n=i^n\omega^n$$ với $$\omega$$ âm (Ví dụ 3 của bài 03-04).

## Câu hỏi suy ngẫm

1. Trong Ví dụ 1, vì sao bước $$3{,}5$$ rad bị hiểu thành $$-2{,}7832$$ rad, chứ không phải $$3{,}5$$?
2. Một điện cực có $$n=0{,}5$$. Pha của trở kháng CPE là bao nhiêu độ? Nó có phụ thuộc $$\omega$$ không?
3. Trong Ví dụ 3, nếu $$\Delta TE$$ gấp đôi mà từ trường giữ nguyên, điều gì có thể xảy ra với phép tính $$\operatorname{Arg}(z_2\bar z_1)$$?

<details markdown="1">
<summary>Gợi ý</summary>

1. Thuật toán chỉ thấy $$e^{3{,}5i}$$, và $$\operatorname{Arg}e^{3{,}5i}=3{,}5-2\pi$$ vì $$3{,}5>\pi$$. Không có cách nào phân biệt hai dãy pha khi chỉ có các mẫu này: điều kiện $$\lvert\Delta\varphi\rvert<\pi$$ là cần.
2. $$-\tfrac{\pi\cdot0{,}5}{2}=-45^\circ$$ ở mọi tần số (phần tử Warburg trong điện hoá).
3. Hiệu pha thật thành $$2\cdot2\pi\cdot24{,}79\cdot0{,}00246\approx0{,}766$$ rad, vẫn nhỏ hơn $$\pi$$, nên vẫn đúng. Nhưng nếu độ lệch tần số lớn hơn $$\tfrac{1}{2\Delta TE}$$ (khoảng $$101$$ Hz với $$\Delta TE=4{,}92$$ ms), hiệu pha vượt $$\pi$$ và $$\operatorname{Arg}$$ cho kết quả cuộn sai: chọn $$\Delta TE$$ là cân bằng giữa độ nhạy và vùng đo không cuộn.

</details>
