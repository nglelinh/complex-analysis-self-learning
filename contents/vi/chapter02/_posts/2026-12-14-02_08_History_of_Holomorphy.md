---
layout: post
title: "Lịch sử: từ dòng chảy của d'Alembert đến luận án của Riemann"
chapter: '02'
order: 8
lang: vi
categories:
- chapter02
lesson_type: optional
excerpt: "Phương trình Cauchy–Riemann xuất hiện trong bài toán dòng chảy của d'Alembert và Euler, trong lý thuyết tích phân của Cauchy, rồi thành định nghĩa hàm phức trong luận án năm 1851 của Riemann."
---

Hai phương trình $$u_x=v_y$$, $$u_y=-v_x$$ mang tên Cauchy và Riemann, nhưng chúng xuất hiện lần đầu trong một bài toán về sức cản của chất lỏng, gần một trăm năm trước luận án của Riemann. Bài này kể con đường từ thuỷ động lực học sang định nghĩa hiện đại của hàm chỉnh hình.

## Cảnh mở màn: Göttingen, tháng Mười Hai năm 1851

Bernhard Riemann, 25 tuổi, nộp luận án tiến sĩ cho khoa Triết học của Đại học Göttingen vào tháng Mười Một năm 1851. Người chấm là Carl Friedrich Gauss, khi đó 74 tuổi, nổi tiếng là khó tính và ít khen ai. Luận án có tên "Cơ sở cho một lý thuyết tổng quát về hàm của một biến phức". Ngay đầu luận án, Riemann không định nghĩa hàm phức bằng công thức hay chuỗi luỹ thừa. Ông đòi một điều: tỉ số $$\dfrac{dw}{dz}$$ không phụ thuộc vào hướng của $$dz$$. Từ đòi hỏi đó, ông rút ra hai phương trình cho phần thực và phần ảo, và nhận xét rằng ánh xạ khi đó "đồng dạng trong những phần nhỏ nhất". Trong bản nhận xét, Gauss viết rằng luận án cho thấy một trí tuệ toán học sáng tạo và có óc độc lập. Buổi bảo vệ diễn ra giữa tháng Mười Hai năm đó.

## Nguồn gốc, bài toán, khó khăn

**Nguồn gốc.** Năm 1752, Jean le Rond d'Alembert công bố một tiểu luận về sức cản của chất lỏng. Khi viết điều kiện cho dòng chảy phẳng, không nén được và không xoáy, ông thu được hai phương trình liên hệ hai thành phần vận tốc, chính là dạng Cauchy–Riemann. Leonhard Euler, trong các công trình những năm 1750 về chất lỏng và trong các bài viết sau năm 1770 về tích phân, dùng hàm của biến phức để tính các tích phân thực, và hai phương trình này lại xuất hiện.

**Bài toán.** Từ cuối thế kỷ 18 có hai câu hỏi khác nhau: tính các tích phân xác định khó (Euler, Laplace, rồi Cauchy), và hiểu thế nào là một "hàm" của biến phức. Với các nhà toán học thế kỷ 18, hàm là một biểu thức giải tích; với biến phức, chưa rõ biểu thức nào được phép.

**Khó khăn.** Không có định nghĩa chặt chẽ của số phức như điểm trên mặt phẳng cho tới khoảng năm 1800 (Wessel, Argand, Gauss), nên khó nói đạo hàm theo "mọi hướng". Cauchy, trong bản thảo năm 1814 về tích phân xác định (in năm 1827), viết hai phương trình dưới dạng điều kiện để đổi thứ tự tích phân, chứ không phải như định nghĩa của một lớp hàm.

## Cauchy: tích phân và đạo hàm

Từ năm 1814 đến khoảng 1846, Cauchy xây dựng gần như toàn bộ lý thuyết tích phân phức: tích phân không phụ thuộc đường đi, thặng dư, công thức tích phân. Trong *Cours d'analyse* năm 1821, ông cũng đưa ra công thức bán kính hội tụ $$1/R=\limsup\lvert a_n\rvert^{1/n}$$, dưới dạng "giới hạn lớn nhất". Công thức này bị quên, và Jacques Hadamard tìm lại nó độc lập năm 1888, khi còn là sinh viên; vì vậy ngày nay nó mang tên cả hai người.

Tuy vậy Cauchy thường giả thiết thêm rằng đạo hàm liên tục, và trong nhiều năm ông dùng các hàm "đơn trị và liên tục" mà không nói rõ cần gì thêm. Định lý 2 của bài 02-02 (điều kiện đủ với đạo hàm riêng liên tục) phản ánh cách làm này.

## Riemann: hàm là một ánh xạ

Riemann đưa ra một quan điểm khác. Hàm phức không phải là một công thức mà là một ánh xạ từ một miền (sau này là một mặt Riemann) vào mặt phẳng, thoả điều kiện khả vi phức. Từ Cauchy–Riemann, ông suy ra $$\Delta u=\Delta v=0$$, nên lý thuyết hàm phức gắn liền với lý thuyết thế của vật lý: nhiệt, điện, dòng chảy. Ông dùng nguyên lý Dirichlet (cực tiểu hoá tích phân năng lượng $$\iint\lvert\nabla u\rvert^2$$) để chứng minh sự tồn tại của hàm điều hoà với giá trị biên cho trước, và từ đó phát biểu định lý ánh xạ Riemann (Chương 12).

Năm 1870, Weierstrass chỉ ra rằng nguyên lý Dirichlet, như Riemann dùng, có thể sai: một phiếm hàm bị chặn dưới không nhất thiết đạt cực tiểu. Phải tới năm 1900 David Hilbert mới chứng minh được nguyên lý này dưới giả thiết phù hợp.

## Wirtinger và ký hiệu $$\partial/\partial\bar z$$

Năm 1927, Wilhelm Wirtinger viết một bài báo về hàm nhiều biến phức, trong đó đưa vào hai toán tử $$\dfrac{\partial}{\partial z}$$ và $$\dfrac{\partial}{\partial\bar z}$$ như ta dùng ở bài 02-02. Điều kiện Cauchy–Riemann gói lại thành một phương trình $$\partial f/\partial\bar z=0$$. Ký hiệu này ngày nay dùng nhiều trong xử lý tín hiệu và trong học máy với tham số phức (bài 02-09).

## Di sản

<div class="textbook-statement" markdown="1">
**Những gì còn lại.**

1. Định nghĩa hàm chỉnh hình bằng đạo hàm phức, không phải bằng công thức, là định nghĩa của Riemann.
2. Mối liên hệ hàm chỉnh hình với hàm điều hoà nối giải tích phức với vật lý toán; Chương 10 và 11 dùng nó cho dòng chảy và bài toán Dirichlet.
3. Công thức Cauchy–Hadamard cho bán kính hội tụ luôn dùng được, kể cả khi tiêu chuẩn tỉ số thất bại.
4. Câu hỏi "cần giả thiết gì" về đạo hàm được trả lời hẳn vào năm 1900 bởi Édouard Goursat: chỉ cần khả vi phức, không cần đạo hàm liên tục (Chương 04).
</div>

## Câu hỏi suy ngẫm

1. Dòng chảy phẳng có vận tốc $$(p,q)$$. Điều kiện không nén được là $$p_x+q_y=0$$, không xoáy là $$q_x-p_y=0$$. Chứng minh $$p-iq$$ thoả Cauchy–Riemann.
2. Vì sao định nghĩa "hàm là một biểu thức giải tích" gây khó khăn khi muốn nói tới $$\sqrt z$$ hay $$\log z$$?
3. Riemann nói ánh xạ chỉnh hình "đồng dạng trong những phần nhỏ nhất". Phát biểu điều này bằng ngôn ngữ của bài 02-03.

<details markdown="1">
<summary>Gợi ý</summary>

1. Đặt $$U=p$$, $$V=-q$$. Khi đó $$U_x=p_x=-q_y=V_y$$ và $$U_y=p_y=q_x=-V_x$$.
2. Hai biểu thức này cho nhiều giá trị: $$\sqrt z$$ có hai giá trị, $$\log z$$ có vô hạn giá trị sai khác $$2\pi i$$. Không có công thức đơn trị nào trên cả $$\mathbb{C}\setminus\{0\}$$; Riemann giải quyết bằng cách thay miền xác định bằng một mặt nhiều tầng (Chương 03).
3. Nếu $$f'(z_0)\neq0$$, thì $$f(z_0+h)=f(z_0)+f'(z_0)h+o(\lvert h\rvert)$$: gần $$z_0$$, $$f$$ là phép quay góc $$\arg f'(z_0)$$ kèm co giãn $$\lvert f'(z_0)\rvert$$, tức một phép đồng dạng thuận; hình vô cùng nhỏ giữ nguyên hình dạng.

</details>
