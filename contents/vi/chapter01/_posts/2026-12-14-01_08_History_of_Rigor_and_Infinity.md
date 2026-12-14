---
layout: post
title: "Lịch sử: Weierstrass, tính chặt chẽ và điểm vô cực"
chapter: '01'
order: 8
lang: vi
categories:
- chapter01
lesson_type: optional
excerpt: "Từ một định lý sai trong giáo trình của Cauchy đến hội tụ đều của Weierstrass ở Berlin, và từ phép chiếu của các nhà thiên văn cổ đến mặt cầu Riemann."
---

Năm 1821, Augustin-Louis Cauchy in cuốn *Cours d'analyse* cho sinh viên Trường Bách khoa Paris, cuốn sách đầu tiên cố gắng xây giải tích trên định nghĩa giới hạn thay vì trên trực giác về "đại lượng vô cùng bé". Trong đó có một định lý: tổng của một chuỗi hội tụ các hàm liên tục là hàm liên tục. Định lý này sai. Câu chuyện của Chương 01 là câu chuyện của việc tìm ra vì sao nó sai, và cần thêm giả thiết gì.

## Cảnh mở màn: Berlin, năm 1826 và một chú thích

Niels Henrik Abel, 24 tuổi, người Na Uy, đang ở Berlin với học bổng ít ỏi, viết bài cho số đầu tiên của tạp chí mới của August Leopold Crelle. Bài báo bàn về chuỗi nhị thức $$\sum\binom{m}{n}x^n$$ với số mũ $$m$$ bất kỳ, kể cả số phức. Abel muốn chứng minh mọi thứ "với độ chặt chẽ đầy đủ", và khi trích định lý của Cauchy, ông thêm một chú thích: định lý ấy "có những ngoại lệ". Ví dụ ông đưa ra là chuỗi

$$
\sin\varphi-\tfrac12\sin2\varphi+\tfrac13\sin3\varphi-\cdots
$$

Mỗi số hạng liên tục, chuỗi hội tụ tại mọi $$\varphi$$, tổng bằng $$\varphi/2$$ khi $$-\pi<\varphi<\pi$$ nhưng bằng $$0$$ tại $$\varphi=\pi$$. Tổng có bước nhảy, trong khi theo Cauchy nó phải liên tục.

## Nguồn gốc, bài toán, khó khăn

**Nguồn gốc.** Chuỗi lượng giác của Fourier (1807–1822) cho thấy một tổng vô hạn các hàm trơn có thể biểu diễn hàm có bước nhảy, ví dụ sóng vuông trong bài toán truyền nhiệt. Các nhà toán học cần biết khi nào được tính giới hạn, đạo hàm, tích phân từng số hạng.

**Bài toán.** Tìm điều kiện để tổng của chuỗi hàm liên tục là liên tục, và để được tích phân, đạo hàm từng số hạng.

**Khó khăn.** Ngôn ngữ thời đó không phân biệt được "với mỗi $$x$$, có $$N$$" với "có $$N$$ dùng chung cho mọi $$x$$". Chứng minh của Cauchy thực chất ngầm dùng điều kiện thứ hai. Không có ký hiệu lượng từ rõ ràng, lỗi này rất khó nhìn ra; nhiều người tin định lý trong hơn hai mươi năm.

## Người giáo viên ở Braunsberg

Karl Weierstrass sinh năm 1815 ở Westphalia. Cha ông muốn con làm công chức, nên gửi ông học luật và tài chính ở Bonn; ông bỏ dở sau bốn năm, không có bằng. Năm 1839 ông vào học khoá đào tạo giáo viên ở Münster, nơi Christoph Gudermann dạy về hàm elliptic bằng chuỗi luỹ thừa. Trong bài luận thi năm 1841, Weierstrass đã dùng khái niệm hội tụ "đều" (gleichmäßig) cho chuỗi luỹ thừa, nhưng bài luận không được in cho tới năm 1894.

Ông dạy trung học suốt mười bốn năm ở các thị trấn nhỏ Deutsch-Krone và Braunsberg, dạy cả toán, vật lý, thể dục và viết chữ đẹp. Buổi tối, ông tự nghiên cứu hàm Abel. Năm 1854, bài báo "Zur Theorie der Abelschen Functionen" của ông in trên tạp chí Crelle làm giới toán học bất ngờ: một giáo viên trung học vô danh đã giải quyết một phần bài toán mà Jacobi để lại. Đại học Königsberg trao cho ông bằng tiến sĩ danh dự, và năm 1856 ông về Berlin.

## Bước ngoặt: các bài giảng ở Berlin

Ở Berlin, Weierstrass giảng một chuỗi bài giảng kéo dài nhiều học kỳ, xây dựng giải tích từ số thực lên. Ông hầu như không in sách; nội dung lan ra qua vở ghi của học trò, trong đó có Hermann Amandus Schwarz, Gösta Mittag-Leffler và Sofia Kovalevskaya. Ba điều từ các bài giảng này nay có trong mọi giáo trình, và là nội dung chính của Chương 01:

- **Ngôn ngữ $$\varepsilon$$–$$\delta$$.** Thay cho "biến đổi vô cùng ít", ông viết các bất đẳng thức với lượng từ rõ ràng, như Định nghĩa 2 của bài 01-03.
- **Hội tụ đều.** Phân biệt rõ hội tụ điểm với hội tụ đều, chứng minh giới hạn đều của hàm liên tục là liên tục (bài 01-04), và tiêu chuẩn M mang tên ông. Philipp Ludwig von Seidel và George Stokes, độc lập với nhau, cũng đã nhận ra điều kiện này năm 1847 khi phân tích ví dụ của Abel.
- **Bolzano–Weierstrass.** Mọi dãy bị chặn có dãy con hội tụ (bài 01-01). Bernard Bolzano ở Praha đã có ý tưởng này từ năm 1817 nhưng ít người đọc.

Năm 1872, Weierstrass trình bày trước Viện Hàn lâm Berlin một hàm liên tục khắp nơi mà không có đạo hàm tại điểm nào, cho thấy trực giác hình học có thể sai đến đâu. Cùng năm đó Eduard Heine công bố khái niệm liên tục đều; năm 1895 Émile Borel chứng minh định lý phủ cho đoạn thẳng. Định lý Heine–Borel ở bài 01-01 ghép hai phần này lại.

## Điểm vô cực của Riemann

Câu chuyện thứ hai trong chương đi theo hướng ngược lại: không phải thêm chặt chẽ, mà thêm một điểm.

Phép chiếu nổi rất cũ. Ptolemy ở Alexandria, thế kỷ II, đã mô tả trong *Planisphaerium* cách chiếu thiên cầu lên một mặt phẳng từ một cực; các bàn xoay thiên văn (astrolabe) của thế giới Hồi giáo và châu Âu trung cổ dùng đúng phép chiếu này, vì nó biến các đường tròn trên thiên cầu thành đường tròn trên mặt kim loại, dễ khắc bằng compa. Đây là Định lý 4 của bài 01-05, được dùng hàng nghìn năm trước khi có số phức.

Năm 1851, trong luận án tiến sĩ ở Göttingen, Bernhard Riemann nhìn hàm phức như một ánh xạ giữa hai mặt. Để nói về hàm như $$1/z$$ hay hàm hữu tỉ một cách trọn vẹn, ông thêm một điểm $$\infty$$ duy nhất và xem $$\mathbb{C}\cup\{\infty\}$$ như một mặt cầu. Carl Neumann, trong cuốn sách năm 1865 giải thích lý thuyết của Riemann về tích phân Abel, vẽ mặt cầu này và phép chiếu nổi một cách tường minh; từ đó nó được gọi là mặt cầu Riemann (một số sách Đức gọi là mặt cầu Neumann).

## Di sản

<div class="textbook-statement" markdown="1">
**Những gì còn lại.**

1. Định lý sai của Cauchy dẫn tới khái niệm hội tụ đều; ở Chương 05, định lý Weierstrass sẽ nói giới hạn đều trên từng compact của hàm chỉnh hình là hàm chỉnh hình.
2. Ngôn ngữ $$\varepsilon$$–$$\delta$$ và tính compact cho phép chứng minh các định lý tồn tại (Bolzano–Weierstrass, giá trị lớn nhất) dùng xuyên suốt khoá học.
3. Mặt cầu Riemann biến $$\infty$$ thành một điểm bình thường; Chương 06 sẽ xét kỳ dị tại $$\infty$$, Chương 09 các biến đổi Möbius như những ánh xạ của mặt cầu.
</div>

## Câu hỏi suy ngẫm

1. Chứng minh ví dụ của Abel không hội tụ đều trên $$(-\pi,\pi)$$, dùng Định lý 2 của bài 01-04 (không cần tính tổng).
2. Vì sao một nhà thiên văn cần phép chiếu biến đường tròn thành đường tròn, chứ không chỉ cần một phép chiếu bất kỳ?
3. Ngày nay ta viết "với mọi $$\varepsilon>0$$ tồn tại $$N$$ sao cho với mọi $$z$$" và "với mọi $$z$$, với mọi $$\varepsilon>0$$ tồn tại $$N$$". Hãy chỉ ra thứ tự lượng từ nào ứng với hội tụ đều.

<details markdown="1">
<summary>Gợi ý</summary>

1. Nếu chuỗi hội tụ đều trên $$(-\pi,\pi)$$ thì nó cũng hội tụ đều trên $$[-\pi,\pi]$$ (các số hạng liên tục, nên tiêu chuẩn Cauchy đều chuyển qua bao đóng), và tổng sẽ liên tục trên $$[-\pi,\pi]$$. Nhưng tổng bằng $$\varphi/2\to\pi/2$$ khi $$\varphi\to\pi^-$$ và bằng $$0$$ tại $$\pi$$.
2. Các đường quan trọng trên thiên cầu (đường chân trời, xích đạo trời, vòng hoàng đạo, các vòng độ cao) đều là đường tròn; nếu ảnh của chúng là đường tròn thì người thợ chỉ cần compa để khắc.
3. Thứ tự thứ nhất: $$N$$ được chọn trước $$z$$, nên dùng chung cho mọi $$z$$.

</details>
