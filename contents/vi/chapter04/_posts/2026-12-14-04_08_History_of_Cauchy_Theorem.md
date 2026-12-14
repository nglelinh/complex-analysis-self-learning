---
layout: post
title: "Lịch sử: Cauchy và tích phân giữa hai cận ảo"
chapter: '04'
order: 8
lang: vi
categories:
- chapter04
lesson_type: optional
excerpt: "Từ phép thế số ảo đầy nghi ngờ của Euler và Laplace, qua bản báo cáo năm 1814 và bài báo năm 1825 của Cauchy về tích phân giữa hai cận ảo, tới chứng minh của Goursat năm 1900 bỏ giả thiết đạo hàm liên tục."
---

Ngày nay ta học định lý Cauchy như một phát biểu gọn: tích phân của hàm chỉnh hình trên đường khép kín bằng $$0$$. Nhưng nó ra đời từ một câu hỏi rất thực tế đầu thế kỷ 19: có được phép thay một biến thực bằng một số ảo trong tích phân hay không, khi phép thay đó cho ra đáp số đúng mà không ai giải thích được vì sao.

## Cảnh mở màn: Paris, tháng Tám năm 1814

Ngày 22 tháng 8 năm 1814, Augustin-Louis Cauchy, 25 tuổi, nộp cho Viện Hàn lâm Khoa học Pháp (Institut de France) một bản báo cáo dài về tích phân xác định. Một năm trước, ông còn là kỹ sư cầu đường ở cảng Cherbourg, làm việc cho công trình quân cảng của Napoléon, và vừa xin về Paris vì sức khoẻ. Trong Viện, những người ông cần thuyết phục là Laplace và Legendre, hai nhà toán học đã dùng số ảo để tính tích phân thực suốt nhiều năm.

Phương pháp của họ hiệu quả đến khó tin. Laplace, trong các công trình về xác suất, muốn tính $$\int_0^\infty e^{-x^2}\cos(2bx)\,dx$$. Ông viết $$\cos2bx$$ thành phần thực của $$e^{-2ibx}$$, gộp số mũ thành $$-(x+ib)^2-b^2$$, rồi lập luận: "thay $$x+ib$$ bằng $$x$$", tích phân $$\int e^{-(x+ib)^2}dx$$ vẫn bằng $$\sqrt\pi$$. Đáp số $$\frac{\sqrt\pi}{2}e^{-b^2}$$ đúng, kiểm được bằng tính số. Nhưng bước "thay" là dời đường lấy tích phân từ trục thực lên đường thẳng $$\operatorname{Im} z=b$$, và không ai nói được vì sao việc dời không làm đổi kết quả. Laplace gọi đó là "sự chuyển từ thực sang ảo" và thừa nhận nó cần được chứng minh.

## Nguồn gốc, bài toán, khó khăn

**Nguồn gốc.** Thế kỷ 18, Euler và các nhà toán học sau ông tính hàng loạt tích phân xác định xuất hiện trong cơ học, thiên văn và lý thuyết xác suất. Thủ thuật quen thuộc là coi một hằng số thực trong biểu thức như một tham số có thể nhận giá trị ảo, rồi tính hình thức.

**Bài toán.** Cần một lý thuyết cho biết khi nào thủ thuật đó đúng, và khi đúng thì vì sao. Cụ thể: tích phân $$\int f(z)\,dz$$ giữa hai điểm của mặt phẳng phức có phụ thuộc đường đi hay không?

**Khó khăn.** Thời đó tích phân được hiểu như phép tính ngược của đạo hàm hoặc như diện tích. Chưa có định nghĩa tích phân dọc một đường cong trong mặt phẳng phức, chưa có khái niệm giới hạn chặt chẽ, và các phép đổi thứ tự tích phân đôi khi cho kết quả khác nhau mà không rõ lý do.

## Báo cáo năm 1814: đổi thứ tự tích phân

Bản báo cáo năm 1814 của Cauchy đi từ một câu hỏi cụ thể: khi nào $$\int\!\!\int$$ theo thứ tự $$dx\,dy$$ bằng tích phân theo thứ tự $$dy\,dx$$? Ông viết hàm phức $$f=P+iQ$$ và từ điều kiện để hai thứ tự tích phân cho cùng kết quả, rút ra hai phương trình

$$
\frac{\partial P}{\partial y}=\frac{\partial Q}{\partial x},\qquad \frac{\partial P}{\partial x}=-\frac{\partial Q}{\partial y},
$$

chính là phương trình Cauchy–Riemann viết theo kiểu khác (bài 02-02). Ông cũng thấy rằng khi hàm dưới dấu tích phân trở nên vô hạn tại một điểm trong miền, hai thứ tự tích phân cho hai đáp số khác nhau, và hiệu của chúng có thể tính được. Đó là mầm mống của thặng dư.

Hai người đánh giá báo cáo là Legendre và Lacroix khen ngợi, nhưng nó chỉ được in năm 1827. Trong khoảng thời gian đó, những người khác cũng chạm tới cùng hiện tượng. Năm 1811, Gauss viết cho Bessel rằng tích phân của một hàm giữa hai điểm của mặt phẳng phức có cùng giá trị trên hai đường đi, miễn là hàm không trở nên vô hạn ở vùng giữa hai đường. Nhưng Gauss không công bố.

## Bước ngoặt: tích phân giữa hai cận ảo (1825)

Năm 1825 Cauchy in bài "Mémoire sur les intégrales définies, prises entre des limites imaginaires" (Về các tích phân xác định lấy giữa hai cận ảo). Lần đầu tiên tích phân phức được định nghĩa rõ ràng như ta làm ở bài 04-01: chọn một đường từ $$z_0$$ tới $$z_1$$, tham số hoá bằng $$x=\varphi(t)$$, $$y=\chi(t)$$, và lấy tích phân thực theo $$t$$.

Cauchy phát biểu: nếu $$f$$ hữu hạn và liên tục trong vùng nằm giữa hai đường đi, thì hai đường cho cùng tích phân. Ông chứng minh bằng phép tính biến phân: biến dạng đường đi một chút, tính đạo hàm của tích phân theo biến dạng, và thấy nó bằng $$0$$ nhờ hai phương trình ở trên. Đây là dạng đồng luân của định lý Cauchy (bài 04-06), chứng minh với giả thiết đạo hàm liên tục.

Bài báo giải quyết luôn câu hỏi của Laplace. Hình chữ nhật đỉnh $$-R$$, $$R$$, $$R+ib$$, $$-R+ib$$ chứa không điểm nào nơi $$e^{-z^2}$$ vô hạn, nên tích phân trên đáy và trên cạnh trên bằng nhau khi hai cạnh đứng tiến về $$0$$ (Ví dụ 4 của bài 04-04). Phép "chuyển từ thực sang ảo" đúng vì đường lấy tích phân được dời qua một vùng không có điểm kỳ dị.

Cauchy cũng xét trường hợp ngược lại: khi giữa hai đường có một điểm $$a$$ nơi $$f$$ vô hạn, chẳng hạn $$f(z)=\frac1{z-a}$$, hai tích phân sai khác một lượng cố định. Với $$\frac1z$$ đi từ $$1$$ tới $$-1$$, nửa đường tròn trên cho $$i\pi$$, nửa dưới cho $$-i\pi$$, chênh nhau $$2\pi i$$. Năm sau, ông đặt tên cho lượng này là *résidu* (thặng dư), chủ đề của Chương 07.

## Goursat bỏ một giả thiết (1900)

Sau Cauchy, định lý được chứng minh lại nhiều lần, nhưng luôn với giả thiết $$f'$$ liên tục. Riemann, trong luận án năm 1851, dùng định lý Green, cũng cần đạo hàm riêng liên tục. Đến cuối thế kỷ 19, câu hỏi trở nên rõ: định nghĩa hàm chỉnh hình chỉ đòi $$f'$$ tồn tại tại mỗi điểm; giả thiết liên tục có cần không?

Năm 1900, trong tập đầu tiên của *Transactions of the American Mathematical Society*, Édouard Goursat ở Paris công bố chứng minh không cần giả thiết đó. Ý của ông là chia một hình vuông thành bốn hình vuông nhỏ, giữ hình có tích phân lớn nhất, và lặp lại, như ta làm với tam giác ở bài 04-03. Năm 1901, Alfred Pringsheim thay hình vuông bằng tam giác, để chứng minh dùng được cho miền bất kỳ qua phép chia thành tam giác. Từ đó, một hệ quả bất ngờ hiện ra: chỉ cần $$f'$$ tồn tại thì $$f'$$ tự động liên tục, và còn khả vi vô hạn lần (Chương 05). Một giả thiết yếu cho một kết luận rất mạnh: đây là chỗ giải tích phức khác hẳn giải tích thực.

## Câu hỏi thảo luận

1. Vì sao phép "thay $$x+ib$$ bằng $$x$$" của Laplace là đúng với $$e^{-x^2}$$, nhưng có thể sai với một hàm như $$\frac1{1+x^2}$$ khi $$b>1$$?
2. Gauss biết định lý từ năm 1811 nhưng không công bố. Theo bạn, điều gì trong cách Cauchy viết năm 1825 làm cho định lý dùng được, ngoài bản thân phát biểu?
3. Vì sao việc bỏ giả thiết "$$f'$$ liên tục" lại quan trọng, khi mọi hàm cụ thể ta gặp đều có đạo hàm liên tục?

## Trả lời gợi ý

1. Dời đường từ trục thực lên đường $$\operatorname{Im} z=b$$ chỉ không đổi tích phân khi hình chữ nhật giữa hai đường không chứa điểm kỳ dị và các cạnh đứng tiến về $$0$$. $$e^{-z^2}$$ là hàm nguyên nên luôn được. $$\frac1{1+z^2}$$ có cực tại $$i$$; khi $$b>1$$, hình chữ nhật chứa $$i$$ và hai tích phân sai khác $$2\pi i$$ nhân thặng dư tại $$i$$, đúng hiện tượng Cauchy mô tả năm 1825.
2. Cauchy định nghĩa tích phân dọc một đường cụ thể bằng tham số hoá, tức biến một ý trực giác thành một phép tính kiểm được. Ông cũng chỉ ra ngay cách dùng: tính tích phân thực, và đo phần chênh lệch khi đường đi vượt qua điểm kỳ dị. Một định lý có định nghĩa rõ và có ví dụ áp dụng thì người khác mới dùng lại được.
3. Không phải vì các hàm cụ thể, mà vì các định lý tổng quát. Khi muốn chứng minh một hàm định nghĩa bằng giới hạn hay bằng tích phân là chỉnh hình, ta thường chỉ kiểm được sự tồn tại của đạo hàm (hoặc chỉ kiểm được tích phân trên tam giác bằng $$0$$, như định lý Morera ở Chương 05). Goursat cho phép đi từ thông tin yếu đó tới toàn bộ lý thuyết.

## Tóm tắt kiến thức toán học

<div class="content-box summary-box textbook-block" markdown="1">

- **Ý tưởng:** tích phân của hàm chỉnh hình giữa hai điểm không phụ thuộc đường đi, miễn là giữa các đường không có điểm kỳ dị; khi có, phần chênh lệch là một bội của $$2\pi i$$.
- **Bài toán nó giải quyết:** giải thích phép "chuyển từ thực sang ảo" trong tính tích phân thực của Euler và Laplace.
- **Ví dụ trong câu chuyện:** $$\int_0^\infty e^{-x^2}\cos2bx\,dx=\frac{\sqrt\pi}2e^{-b^2}$$ bằng cách dời đường lên $$\operatorname{Im} z=b$$; $$\frac1z$$ từ $$1$$ tới $$-1$$ cho $$\pm i\pi$$ tuỳ đường đi.
- **Bước sau:** Goursat (1900) chứng minh định lý chỉ với sự tồn tại của $$f'$$, mở đường cho Chương 05.

</div>
