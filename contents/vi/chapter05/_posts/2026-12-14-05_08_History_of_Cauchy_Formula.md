---
layout: post
title: "Lịch sử: Cauchy ở Turin và những chuỗi trong thiên văn"
chapter: '05'
order: 8
lang: vi
categories:
- chapter05
lesson_type: optional
excerpt: "Năm 1831, Cauchy lưu vong ở Turin viết công thức tích phân và giải thích vì sao chuỗi của Lagrange cho phương trình Kepler chỉ hội tụ khi độ lệch tâm nhỏ hơn 0,6627; Liouville, Cauchy và một định lý mang tên người khác; Gauss và bốn chứng minh định lý cơ bản của đại số."
---

Công thức tích phân Cauchy trông như một kết quả thuần lý thuyết: giá trị bên trong đường tròn tính được từ giá trị trên đường tròn. Nhưng nó ra đời để trả lời một câu hỏi rất thực tế của thiên văn học thế kỷ 19: một chuỗi luỹ thừa mà các nhà thiên văn dùng hằng ngày hội tụ tới đâu, và vì sao?

## Cảnh mở màn: Turin, mùa thu năm 1831

Tháng Bảy năm 1830, cách mạng ở Paris đưa Louis-Philippe lên ngôi. Augustin-Louis Cauchy, người theo phe hoàng gia cũ, không chịu tuyên thệ trung thành với chế độ mới. Ông rời Paris, mất các ghế ở Bách khoa và Collège de France, sang Fribourg rồi tới Turin, thủ đô của vương quốc Sardinia. Vua Charles Albert lập riêng cho ông một ghế giảng dạy vật lý toán.

Ở Turin, Cauchy không có học trò quen, không có Viện Hàn lâm Paris để công bố nhanh. Nhưng ông có thời gian, và có một câu hỏi để lại từ Paris. Ngày 11 tháng Mười năm 1831, ông trình bày trước Viện Hàn lâm Khoa học Turin một bản báo cáo về cơ học thiên thể. Trong đó có công thức mà ta học ở bài 05-01, và một hệ quả: chuỗi luỹ thừa của một hàm hội tụ cho tới điểm kỳ dị gần nhất, kể cả điểm kỳ dị nằm ngoài trục thực. Bản báo cáo chỉ được in thạch bản với số lượng nhỏ, và mãi tới năm 1841 mới được in lại trong tập *Exercices d'analyse et de physique mathématique*.

## Nguồn gốc, bài toán, khó khăn

**Chủ đề đến từ đâu?** Từ thiên văn học. Để tính vị trí một hành tinh trên quỹ đạo elip, phải giải phương trình Kepler

$$
E-e\sin E=M,
$$

trong đó $$M$$ là "góc trung bình" tăng đều theo thời gian, $$e$$ là độ lệch tâm, và $$E$$ là góc cần tìm. Khoảng năm 1770, Lagrange viết nghiệm $$E$$ thành chuỗi luỹ thừa theo $$e$$. Với quỹ đạo gần tròn của các hành tinh lớn ($$e$$ của Trái Đất khoảng $$0{,}017$$), vài số hạng là đủ.

**Bài toán là gì?** Laplace nhận ra chuỗi của Lagrange chỉ hội tụ khi $$e<0{,}6627\ldots$$ (giá trị ngày nay gọi là giới hạn Laplace). Với sao chổi có quỹ đạo dẹt, chuỗi vô dụng. Vì sao lại là con số đó? Trên trục thực, không có gì đặc biệt xảy ra tại $$e=0{,}6627$$: phương trình Kepler vẫn có nghiệm duy nhất, trơn theo $$e$$.

**Khó khăn ở đâu?** Thế kỷ 18 xem chuỗi luỹ thừa như những đa thức dài vô hạn, và tiêu chuẩn hội tụ dùng hệ số. Muốn biết bán kính hội tụ phải biết công thức tổng quát của hệ số, mà với chuỗi Lagrange công thức ấy rất phức tạp. Không ai có cách đọc bán kính hội tụ từ chính hàm số.

## Bước ngoặt: điểm kỳ dị nằm ngoài trục thực

Ý của Cauchy là xem $$e$$ như một biến phức. Nghiệm $$E(e)$$ của phương trình Kepler là hàm chỉnh hình của $$e$$, cho tới khi gặp một điểm mà phương trình suy biến: tại đó đạo hàm theo $$E$$, $$1-e\cos E$$, bằng $$0$$. Những điểm này không nằm trên trục thực dương nhỏ hơn $$1$$, nhưng nằm trong mặt phẳng phức, và với giá trị $$M$$ xấu nhất, điểm gần gốc nhất có mô-đun đúng $$0{,}6627\ldots$$. Công thức tích phân trên một đường tròn nhỏ hơn khoảng cách đó cho khai triển Taylor, giống như ta làm ở Định lý 2 của bài 05-02. Bán kính hội tụ không phải tính chất của hệ số, mà của hàm số trong mặt phẳng phức.

Một ví dụ nhỏ cho thấy cùng hiện tượng. Hàm $$\frac1{1+x^2}$$ trơn trên cả trục thực, nhưng chuỗi Taylor tại $$0$$ dừng hội tụ ở $$\lvert x\rvert=1$$. Nhìn trên trục thực thì vô lý; nhìn trong mặt phẳng phức thì rõ ràng: hai cực $$\pm i$$ nằm cách gốc đúng $$1$$.

Cùng bản báo cáo năm 1831 còn chứa một ý dùng mãi về sau: nếu $$\lvert f\rvert\le M$$ trên đường tròn bán kính $$r$$ thì hệ số Taylor thứ $$n$$ không vượt quá $$M/r^n$$. Cauchy gọi phương pháp so sánh chuỗi với một chuỗi hình học này là *calcul des limites*, và dùng nó để chứng minh phương trình vi phân có nghiệm dạng chuỗi luỹ thừa. Đó chính là ước lượng Cauchy (Hệ quả 3 của bài 05-02).

## Liouville, Cauchy và một cái tên

Tháng Mười Hai năm 1844, ở Paris, Joseph Liouville trình bày trước Viện Hàn lâm một kết quả về hàm elliptic, tức hàm phân hình có hai chu kỳ: một hàm như vậy mà bị chặn thì là hằng. Ông dùng nó để xây dựng lại lý thuyết hàm elliptic từ đầu. Cauchy, lúc này đã về Paris, gần như ngay lập tức chỉ ra trong *Comptes rendus* rằng có một phát biểu chung hơn suy ra từ các công thức của ông: mọi hàm chỉnh hình trên toàn mặt phẳng mà bị chặn đều là hằng.

Năm 1847, Carl Borchardt nghe Liouville giảng về hàm elliptic và ghi chép lại. Những ghi chép này chỉ được in năm 1880, và chính qua đó định lý mang tên Liouville lan rộng. Ngày nay ta gọi phát biểu tổng quát là định lý Liouville, dù chứng minh mà mọi giáo trình dùng (ước lượng Cauchy với $$n=1$$, cho $$R\to\infty$$, như bài 05-03) là của Cauchy. Lịch sử toán học có nhiều trường hợp như vậy: cái tên gắn với người làm cho kết quả được biết đến, không nhất thiết với người chứng minh trước.

## Gauss và bốn chứng minh

Định lý cơ bản của đại số có lịch sử lâu hơn nhiều. D'Alembert năm 1746, rồi Euler và Lagrange, đều đưa ra chứng minh, nhưng tất cả đều giả sử sẵn các nghiệm "tồn tại ở đâu đó" rồi chứng minh chúng có dạng $$a+bi$$. Năm 1799, trong luận án tiến sĩ ở Helmstedt, Carl Friedrich Gauss, 22 tuổi, chỉ ra lỗ hổng đó và đưa ra một chứng minh hình học: ông xét hai đường cong $$\operatorname{Re} p=0$$ và $$\operatorname{Im} p=0$$ và lập luận rằng chúng phải cắt nhau. Chứng minh này dùng một tính chất của đường cong đại số mà Gauss xem là hiển nhiên; phải đến năm 1920 Alexander Ostrowski mới lấp kín.

Gauss quay lại định lý ba lần nữa: hai chứng minh năm 1815 và 1816, và chứng minh thứ tư năm 1849, nhân kỷ niệm 50 năm luận án, lần này cho đa thức hệ số phức. Năm 1806, Jean-Robert Argand, một người giữ sổ sách ở Paris không thuộc giới hàn lâm, đưa ra một chứng minh rất ngắn: nếu $$\lvert p(z_0)\rvert>0$$ thì luôn có hướng đi từ $$z_0$$ làm $$\lvert p\rvert$$ nhỏ đi, nên giá trị nhỏ nhất của $$\lvert p\rvert$$ phải bằng $$0$$. Đó chính là nguyên lý mô-đun cực tiểu ở bài 05-06. Lỗ hổng của Argand (vì sao $$\lvert p\rvert$$ đạt giá trị nhỏ nhất) được lấp khi Weierstrass làm rõ tính compact vài chục năm sau. Chứng minh qua định lý Liouville trong bài 05-03 chỉ dài vài dòng, vì toàn bộ công sức đã nằm trong công thức tích phân.

## Câu hỏi thảo luận

1. Vì sao chuỗi Taylor của $$\frac1{1+x^2}$$ tại $$0$$ không hội tụ tại $$x=2$$, dù hàm hoàn toàn bình thường ở đó?
2. Cauchy viết công thức tích phân khi đang lưu vong, xa trung tâm toán học châu Âu. Theo bạn, điều đó ảnh hưởng thế nào tới việc công thức được biết đến?
3. Chứng minh của Argand và chứng minh qua Liouville đều dùng "giá trị trên biên" để nói về giá trị bên trong. Chúng giống và khác nhau ở đâu?

## Trả lời gợi ý

1. Bán kính hội tụ là khoảng cách từ $$0$$ tới điểm kỳ dị gần nhất trong mặt phẳng phức, tức $$\pm i$$, bằng $$1$$. Chuỗi luỹ thừa hội tụ trên đĩa, nên nếu hội tụ tại $$x=2$$ nó phải hội tụ trên cả đĩa bán kính $$2$$, chứa $$\pm i$$, nơi hàm không xác định.
2. Bản in thạch bản năm 1831 có rất ít bản, và nhiều nhà toán học chỉ biết tới kết quả qua các bài sau năm 1840 của Cauchy và qua Puiseux, Briot, Bouquet ở Paris những năm 1850. Một kết quả cần cả ý tưởng lẫn kênh công bố để thay đổi cách người khác làm toán.
3. Cả hai đều dùng việc $$\lvert p\rvert$$ lớn trên một đường tròn lớn. Argand đi tìm điểm cực tiểu và chỉ ra nó không thể khác $$0$$ (một lập luận địa phương, cần tính compact). Chứng minh qua Liouville dùng công thức tích phân để chặn đạo hàm của $$1/p$$ trên toàn mặt phẳng (một lập luận toàn cục).

## Tóm tắt kiến thức toán học

<div class="content-box summary-box textbook-block" markdown="1">

- **Ý tưởng:** giá trị của hàm chỉnh hình trên một đường tròn quyết định giá trị, đạo hàm và chuỗi Taylor bên trong.
- **Bài toán nó giải quyết:** giải thích bán kính hội tụ của chuỗi Lagrange cho phương trình Kepler ($$e<0{,}6627$$) bằng điểm kỳ dị phức.
- **Ví dụ trong câu chuyện:** $$\frac1{1+x^2}$$ có chuỗi Taylor bán kính $$1$$ vì hai cực $$\pm i$$.
- **Hệ quả:** ước lượng Cauchy, định lý Liouville (Cauchy 1844), và chứng minh ngắn của định lý cơ bản của đại số mà Gauss đã chứng minh theo bốn cách.

</div>
