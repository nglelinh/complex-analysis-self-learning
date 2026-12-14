---
layout: post
title: "Lịch sử: logarit của số âm, từ Leibniz và Bernoulli đến Euler"
chapter: '03'
order: 7
lang: vi
categories:
- chapter03
lesson_type: optional
excerpt: "Cuộc tranh luận thư từ giữa Leibniz và Johann Bernoulli (1712–1713) về log(−1), lặp lại giữa d'Alembert và Euler (1747), và lời giải của Euler: mỗi số khác 0 có vô số logarit cách nhau 2πi."
---

Ngày nay ta viết $$\log(-1)=(2k+1)\pi i$$ mà không suy nghĩ nhiều. Nhưng câu hỏi "logarit của $$-1$$ bằng bao nhiêu" đã làm những nhà toán học giỏi nhất đầu thế kỷ 18 bất đồng suốt hơn ba mươi năm. Bài này kể vì sao câu hỏi khó, và vì sao câu trả lời buộc người ta chấp nhận một "hàm" có vô số giá trị.

## Cảnh mở màn: Berlin, năm 1747

Leonhard Euler, 40 tuổi, làm việc ở Viện Hàn lâm Khoa học Berlin, nơi vua Friedrich II mời ông về từ năm 1741. Từ Paris, Jean le Rond d'Alembert gửi thư sang. D'Alembert khẳng định $$\log(-1)=0$$, và ông có một lập luận nghe rất chắc: $$(-1)^2=1$$, nên $$2\log(-1)=\log1=0$$, do đó $$\log(-1)=0$$. Euler biết lập luận này. Hơn ba mươi năm trước, thầy của ông là Johann Bernoulli cũng đã bảo vệ đúng quan điểm ấy trong các lá thư gửi Gottfried Wilhelm Leibniz. Euler không đồng ý, nhưng ông phải chỉ ra lập luận sai ở chỗ nào, trong khi mọi bước trông đều đúng.

## Nguồn gốc, bài toán, khó khăn

**Nguồn gốc.** Logarit ra đời từ tính toán thiên văn và hàng hải đầu thế kỷ 17 (Napier, Briggs): biến phép nhân thành phép cộng. Đến cuối thế kỷ 17, nó trở thành một đối tượng giải tích: $$\log x$$ là diện tích dưới hyperbol $$1/t$$ từ $$1$$ đến $$x$$, với đạo hàm $$1/x$$ và chuỗi $$\log(1+x)=x-\tfrac{x^2}2+\tfrac{x^3}3-\cdots$$.

**Bài toán.** Khi phép tính vi tích phân được dùng cho mọi loại biểu thức, người ta cần biết $$\log$$ của số âm và số ảo để tính các tích phân như $$\int\frac{dx}{1+x^2}$$ bằng phân thức đơn giản, nơi các logarit của số phức xuất hiện.

**Khó khăn.** Mọi quy tắc quen thuộc ($$\log(ab)=\log a+\log b$$, $$d\log x=dx/x$$) đều được chứng minh cho số dương. Áp chúng cho số âm cho ra các kết luận mâu thuẫn, và chưa ai có khái niệm hàm đa trị để giải thích mâu thuẫn đó.

## Leibniz và Bernoulli: hai lập luận cùng hợp lý

Trong thư từ năm 1712–1713, Johann Bernoulli lập luận: $$d\log(-x)=\dfrac{d(-x)}{-x}=\dfrac{dx}{x}=d\log x$$, nên $$\log(-x)$$ và $$\log x$$ có cùng vi phân, và ông kết luận $$\log(-x)=\log x$$. Đường cong logarit theo ông có hai nhánh đối xứng qua trục tung.

Leibniz phản đối. Theo ông, logarit của số âm không thể là số thực: nếu $$\log(-1)$$ là số thực thì $$\log\sqrt{-1}=\tfrac12\log(-1)$$ cũng là số thực, và một số "ảo" lại có logarit thực, điều ông thấy vô lý. Ông gọi logarit của số âm là "ảo". Hai người không thuyết phục được nhau.

Lập luận của Bernoulli có một chỗ hở nhỏ: hai hàm có cùng đạo hàm chỉ sai khác một *hằng số*. Theo cách viết của bài 03-03, đạo hàm của $$\operatorname{Log}(-x)$$ và $$\operatorname{Log} x$$ trên $$x>0$$ đều là $$1/x$$, và hiệu của chúng là hằng số $$\operatorname{Log}(-1)=i\pi$$, không phải $$0$$.

Năm 1714, Roger Cotes ở Cambridge công bố một hệ thức tương đương với $$ix=\log(\cos x+i\sin x)$$, khi tính diện tích mặt elipxoit. Hệ thức này chứa sẵn câu trả lời: đặt $$x=\pi$$, ta được $$i\pi$$ là một logarit của $$-1$$. Nhưng vì $$\cos$$ và $$\sin$$ tuần hoàn, $$x=3\pi$$ cũng cho $$\cos x+i\sin x=-1$$. Cotes không đi tiếp theo hướng này.

## Bước ngoặt: Euler chấp nhận vô số giá trị

Năm 1748 Euler in cuốn *Introductio in analysin infinitorum*, trong đó có công thức $$e^{ix}=\cos x+i\sin x$$. Cùng thời gian đó ông viết bài "Về cuộc tranh luận giữa Leibniz và Bernoulli về logarit của số âm và số ảo", in trong kỷ yếu năm 1749 của Viện Hàn lâm Berlin (phát hành năm 1751).

Ý của Euler rất đơn giản khi đã nói ra: nếu $$y$$ là một logarit của $$x$$, thì $$y+2k\pi i$$ cũng vậy, vì $$e^{2k\pi i}=1$$. Mỗi số khác $$0$$ có vô số logarit. Số dương có đúng một logarit thực; số âm không có logarit thực nào, và

$$
\log(-1)=\pm\pi i,\ \pm3\pi i,\ \pm5\pi i,\ \dots
$$

Lập luận của d'Alembert giờ sai ở chỗ rõ ràng. $$\log1$$ là cả tập $$\{2m\pi i\}$$, và $$2\log(-1)=\{2(2k+1)\pi i\}$$ chỉ là một phần của tập đó: các bội lẻ của $$2\pi i$$. Đẳng thức $$2\log(-1)=\log1$$ không đúng như một đẳng thức giữa hai tập, nên không thể suy ra $$\log(-1)=0$$. Đó chính là Ví dụ 3 của bài 03-03: $$\operatorname{Log}((-1)(-1))\ne\operatorname{Log}(-1)+\operatorname{Log}(-1)$$.

D'Alembert không hoàn toàn chấp nhận, và cuộc tranh luận còn kéo dài trong thư từ. Nhưng câu trả lời của Euler là câu trả lời ta dùng ngày nay.

## Sau Euler: từ nhiều giá trị đến nhánh và mặt

Euler giải quyết câu hỏi "bao nhiêu giá trị", nhưng chưa trả lời câu hỏi "giá trị nào, ở đâu". Cauchy, khi tính tích phân phức những năm 1820, thấy rằng giá trị của tích phân $$\int dz/z$$ phụ thuộc vào việc đường đi vòng quanh gốc bao nhiêu lần, tức là logarit "nhớ" đường đi. Năm 1850 Victor Puiseux nghiên cứu các nghiệm $$w$$ của phương trình đại số $$F(z,w)=0$$ và chỉ ra rằng khi $$z$$ đi vòng quanh một số điểm đặc biệt, các nghiệm đổi chỗ cho nhau: đó là điểm rẽ nhánh của bài 03-04. Năm 1851 Riemann đề xuất thay mặt phẳng bằng một mặt nhiều tầng, trên đó $$\log z$$ hay $$\sqrt z$$ là hàm đơn trị (Minh hoạ "Mặt Riemann của log" và Chương 12).

## Câu hỏi thảo luận

1. Chỉ ra chính xác bước sai trong lập luận "$$d\log(-x)=d\log x$$ nên $$\log(-x)=\log x$$".
2. Vì sao Leibniz thấy khó chấp nhận một logarit thực cho $$\sqrt{-1}$$? Theo Euler, $$\log i$$ gồm những giá trị nào?
3. Phép tính nào trong bài 03-04 cho thấy $$i^i$$ là số thực, và Euler có thể đã tính nó ra sao từ $$\log i$$?

## Trả lời gợi ý

1. Từ cùng vi phân chỉ suy ra $$\log(-x)=\log x+C$$. Bernoulli ngầm cho $$C=0$$. Thay $$x=1$$: $$C$$ chính là một giá trị của $$\log(-1)$$, và Euler cho thấy không giá trị nào bằng $$0$$; với nhánh chính, $$C=i\pi$$.
2. Với Leibniz, logarit thực đi kèm số dương; một số "ảo" có logarit thực phá vỡ sự tương ứng đó. Theo Euler, $$\log i=i(\tfrac\pi2+2k\pi)$$: không giá trị nào thực, đúng như trực giác của Leibniz, nhưng cũng không phải "không tồn tại".
3. $$i^i=e^{i\log i}=e^{i\cdot i(\pi/2+2k\pi)}=e^{-\pi/2-2k\pi}$$ (Ví dụ 1 của bài 03-04). Trong một lá thư gửi Christian Goldbach năm 1746, Euler đã ghi giá trị $$e^{-\pi/2}\approx0{,}2079$$ cho $$i^i$$: một luỹ thừa ảo của một số ảo lại là số thực.

## Tóm tắt kiến thức toán học

<div class="content-box summary-box textbook-block" markdown="1">

- **Ý tưởng:** logarit của số phức khác $$0$$ có vô số giá trị, cách nhau $$2\pi i$$, vì $$e^{2\pi i}=1$$.
- **Bài toán nó giải quyết:** gỡ mâu thuẫn khi áp các quy tắc logarit của số dương cho số âm, như $$2\log(-1)=\log1$$.
- **Ví dụ trong câu chuyện:** $$\log(-1)=(2k+1)\pi i$$; đẳng thức $$\log(zw)=\log z+\log w$$ chỉ đúng giữa các tập giá trị, còn với nhánh chính thì có thể lệch $$2\pi i$$.
- **Hệ quả về sau:** cần chọn nhánh, đặt lát cắt, và cuối cùng là mặt Riemann để biến logarit thành hàm đơn trị.

</div>
