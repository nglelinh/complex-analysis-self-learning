---
layout: post
title: "Lịch sử: từ căn bậc hai của số âm đến mặt phẳng phức"
chapter: '00'
order: 7
lang: vi
categories:
- chapter00
lesson_type: optional
excerpt: "Câu chuyện từ phương trình bậc ba ở Ý thế kỷ XVI, nơi căn bậc hai của số âm xuất hiện ngay cả khi nghiệm là số thực, đến mặt phẳng phức của Wessel, Argand và Gauss."
---

Có một phương trình bậc ba rất khiêm tốn, $$x^3=15x+4$$, mà một nghiệm của nó nhìn thấy ngay bằng mắt: $$x=4$$, vì $$4^3=64=60+4$$. Thế nhưng công thức giải bậc ba của thế kỷ XVI, khi áp dụng cho chính phương trình này, buộc người tính phải đi qua $$\sqrt{-121}$$ trước khi quay về đúng con số $$4$$. Câu chuyện của số phức bắt đầu từ chỗ ấy: không phải từ ham muốn "tưởng tượng thêm một con số", mà từ một công thức đã đúng, đã cho đáp số thực, nhưng không thể chạy nếu từ chối một căn bậc hai của số âm.

## Cảnh mở màn: Milan, mùa xuân 1539

Gerolamo Cardano, thầy thuốc và giáo sư toán ở Milan, đã sống mấy năm trong sự bứt rứt của một người biết rằng ai đó đã giải được phương trình bậc ba mà mình thì không. Phương trình dạng $$x^3+px=q$$ đã được Scipione del Ferro, giáo sư ở Bologna, giải khoảng năm 1515 và giữ kín; học trò của ông, Antonio Fior, mang bí mật ấy đến thách đấu Niccolò Tartaglia ở Venice năm 1535, nhưng Tartaglia tự tìm ra cách giải và thắng. Năm 1539, Cardano cầu xin và hứa giữ kín, Tartaglia mới chịu kể cho ông phương pháp. Cardano sau đó mở rộng nó, nhờ học trò Lodovico Ferrari giải luôn bậc bốn, và năm 1545 in tất cả trong cuốn *Ars Magna* ở Nuremberg, bất chấp lời hứa, dẫn đến một cuộc tranh chấp cay đắng về quyền ưu tiên.

Giữa cuộc tranh chấp ấy, bên trong cuốn sách, có một chỗ Cardano tự dừng lại. Khi thử chia $$10$$ thành hai phần có tích bằng $$40$$, ông thấy đáp số là $$5+\sqrt{-15}$$ và $$5-\sqrt{-15}$$, và tích của chúng quả thật bằng $$25+15=40$$. Ông thừa nhận phép tính đúng, nhưng gọi đó là một thứ tinh vi "vừa tinh tế vừa vô dụng", vì không thể gắn nó với một đại lượng nào có thật.

## Nguồn gốc, bài toán, khó khăn

**Nguồn gốc.** Số phức đến từ đại số, không phải từ hình học: từ cuộc đua giải phương trình bậc ba của các nhà toán học Ý thế kỷ XVI, vốn là bài toán tính toán rất thực tế trong các cuộc thi giải toán công khai, nơi chức vị và tiền công phụ thuộc vào việc ai có công thức.

**Bài toán.** Giải $$x^3=px+q$$ bằng căn thức. Công thức của del Ferro, Tartaglia và Cardano cho nghiệm

$$
x=\sqrt[3]{\frac q2+\sqrt{\frac{q^2}4-\frac{p^3}{27}}}+\sqrt[3]{\frac q2-\sqrt{\frac{q^2}4-\frac{p^3}{27}}}.
$$

**Khó khăn.** Khi $$\frac{q^2}4<\frac{p^3}{27}$$, biểu thức dưới căn bậc hai là số âm, dù phương trình có tới ba nghiệm thực. Với $$p=15$$ và $$q=4$$: $$\frac{q^2}4-\frac{p^3}{27}=4-125=-121$$. Công thức đòi hỏi tính $$\sqrt[3]{2+\sqrt{-121}}+\sqrt[3]{2-\sqrt{-121}}$$ để nhận về một số thực, $$4$$. Người ta chỉ có hai lựa chọn: bỏ công thức trong trường hợp này (nhưng đó lại là trường hợp ba nghiệm thực, tức trường hợp "đẹp" nhất), hoặc chấp nhận đi qua một đại lượng chưa ai biết là gì.

## Bước ngoặt: Bombelli dám tính

Rafael Bombelli, kỹ sư thuỷ lợi gốc Bologna, đọc *Ars Magna* và không chấp nhận chọn bỏ. Trong cuốn *L'Algebra* (1572) ông đặt ra những quy tắc tính toán cho các đại lượng *più di meno* ("cộng của trừ", tức $$+\sqrt{-1}$$) như cho số thường, rồi tự hỏi liệu có thể tìm lại số thực bằng cách tính một cách đàng hoàng. Với $$x^3=15x+4$$, ông *đoán* rằng $$\sqrt[3]{2+11i}$$ có dạng $$a+bi$$ và $$\sqrt[3]{2-11i}$$ có dạng $$a-bi$$. Nhân hai căn: $$(a+bi)(a-bi)=a^2+b^2=\sqrt[3]{(2+11i)(2-11i)}=\sqrt[3]{125}=5$$. Thử $$a=2$$, $$b=1$$: đúng $$4+1=5$$, và

$$
(2+i)^3=8+12i+6i^2+i^3=8+12i-6-i=2+11i.
$$

Vậy $$\sqrt[3]{2\pm11i}=2\pm i$$, và nghiệm của công thức là $$(2+i)+(2-i)=4$$. Hai căn bậc hai của số âm triệt tiêu nhau và để lại đúng nghiệm thực mà ta đã thấy từ đầu. Hai nghiệm còn lại của phương trình, $$-2\pm\sqrt3$$, cũng đến từ công thức bằng cách chọn các căn bậc ba khác, tức nhân với các căn bậc ba của đơn vị mà bài 3 của chương này đã khảo sát.

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** Bombelli cho thấy rằng việc tính toán với $$\sqrt{-1}$$ theo các quy tắc đại số thông thường *không mâu thuẫn* và dẫn đến kết quả thực đúng: $$\sqrt[3]{2+11i}+\sqrt[3]{2-11i}=(2+i)+(2-i)=4$$. Đây là lúc số phức trở thành công cụ, trước khi ai biết nó là gì.
</div>

## Hai thế kỷ ngờ vực

Biết dùng không có nghĩa là hết nghi ngờ. René Descartes, năm 1637, đặt cho chúng cái tên *imaginaire* (ảo) với hàm ý chê, và cái tên ấy mắc kẹt đến ngày nay. Năm 1702 Leibniz gọi $$\sqrt{-1}$$ là "một lưỡng cư giữa tồn tại và không tồn tại". Nhưng cũng chính thế kỷ XVIII đưa số phức vào trung tâm của giải tích: Leonhard Euler, trong *Introductio* (1748), dùng những tính toán mạo hiểm với $$e^{i\theta}$$ để suy ra $$e^{i\theta}=\cos\theta+i\sin\theta$$, tức công thức mà ở bài 2 ta chứng minh được chỉ bằng các công thức cộng góc; ông còn cho thấy $$i^i=e^{-\pi/2}\approx0{,}2079$$ là một số thực, một kết quả nghe như phép thuật. Ký hiệu $$i$$ cũng do Euler đề xuất năm 1777. Người ta dùng chúng ngày càng nhiều, nhưng vẫn chưa ai trả lời được câu hỏi "chúng nằm ở đâu".

## Một mặt phẳng cho những con số bị nghi ngờ

Câu trả lời đến từ những người ở rìa giới toán học. Caspar Wessel, một người đo đạc bản đồ Na Uy sống ở Copenhagen, năm 1797 trình bày trước Viện Hàn lâm Đan Mạch một cách biểu diễn hướng và độ dài trong mặt phẳng bằng các đại lượng có thể cộng và nhân với nhau; bài của ông xuất bản năm 1799 bằng tiếng Đan Mạch và gần như không ai đọc, mãi đến cuối thế kỷ XIX mới được tái phát hiện. Năm 1806 ở Paris, Jean-Robert Argand, một người giữ sổ sách và là nhà toán học nghiệp dư, tự xuất bản cùng ý tưởng: $$i$$ là phép quay một góc vuông, vì quay hai lần cho $$-1$$. Carl Friedrich Gauss đã dùng mặt phẳng ấy một cách thầm lặng trong luận án tiến sĩ năm 1799 về định lý cơ bản của đại số, và đến năm 1831 mới công khai viết $$a+bi$$ là điểm $$(a,b)$$, gọi chúng là *số phức*. Cách dựng $$\mathbb{C}$$ như các cặp số thực có phép nhân $$(a,b)(c,d)=(ac-bd,ad+bc)$$, cách làm của Bài 1, thuộc về William Rowan Hamilton (1837). Sau Hamilton, câu hỏi "chúng là gì" đã có câu trả lời chặt chẽ: một cặp số thực, và mọi mâu thuẫn tiềm tàng quy về mâu thuẫn của $$\mathbb{R}$$.

Chương này tái hiện đúng con đường ấy theo thứ tự ngược: Bài 1 dựng $$\mathbb{C}$$ của Hamilton, Bài 2 cho phép quay của Wessel và Argand, Bài 3 trả lời bài toán của Bombelli và Cardano (căn bậc $$n$$), Bài 4 là hình học của mặt phẳng ấy.

## Vì sao câu chuyện này làm môn học thú vị hơn

Khi biết rằng $$i$$ ra đời từ một công thức đúng nhưng bị bí, bạn sẽ không hỏi "$$\sqrt{-1}$$ có thật không" nữa mà hỏi "nó giúp giải được gì". Cũng nhờ vậy, những chương sau, nơi số phức làm cho tích phân thực, dao động và dòng chảy hiện ra như những phép tính trên mặt phẳng, sẽ giống phần tiếp theo của cùng câu chuyện hơn là một lý thuyết xa lạ.

## Câu hỏi thảo luận

1. Vì sao trường hợp phương trình bậc ba có ba nghiệm thực lại là trường hợp buộc người ta phải đối mặt với số phức, chứ không phải trường hợp chỉ có một nghiệm thực?
2. Bombelli đã làm gì mà Cardano chưa làm? Việc "tính toán đúng" có thay thế được việc "hiểu là gì" không?
3. Cách của Wessel và Argand khác cách của Hamilton ở điểm nào? Mỗi cách trả lời nỗi nghi ngờ nào của người cùng thời?

## Gợi ý trả lời

1. Với một nghiệm thực duy nhất, biểu thức dưới căn bậc hai là số dương nên công thức chạy hoàn toàn trong $$\mathbb{R}$$. Khi có ba nghiệm thực, thực sự có ba đáp số "đẹp" để tìm, nhưng công thức vẫn chuyển qua căn bậc hai của số âm; người ta không thể nói "phương trình này vô nghiệm", vì nghiệm thực hiện hữu rõ ràng, như $$x=4$$. Mâu thuẫn ấy buộc phải xử lý.
2. Cardano ghi nhận phép tính là đúng nhưng dừng ở đó, coi nó vô dụng. Bombelli chủ động *dùng* nó như một công cụ và kiểm chứng bằng đáp số thực. Tính toán đúng cho thấy hệ quy tắc không tự mâu thuẫn và có ích, nhưng "hiểu nó là gì" cần thêm một mô hình: mặt phẳng của Wessel, Argand, Gauss, hay cặp số của Hamilton.
3. Wessel và Argand đưa ra một *mô hình hình học* (điểm và phép quay) làm cho $$i$$ hữu hình; Hamilton đưa ra một *cách xây dựng đại số* (cặp số thực) chứng tỏ số phức nhất quán nếu số thực nhất quán. Cách thứ nhất xoá nỗi nghi ngờ "chúng ở đâu", cách thứ hai xoá nỗi nghi ngờ "chúng có thể mâu thuẫn không".

## Tóm tắt kiến thức toán học

<div class="content-box summary-box textbook-block" markdown="1">

- **Ý tưởng:** số phức là các số $$a+bi$$ với $$i^2=-1$$, được thừa nhận vì công thức nghiệm bậc ba cho nghiệm thực khi và chỉ khi tính đúng qua căn bậc hai của số âm; về sau chúng được hiện thực hoá thành điểm của mặt phẳng và thành cặp số thực.
- **Bài toán nó giải được:** tìm nghiệm thực của $$x^3=15x+4$$ từ công thức Cardano.
- **Ví dụ từ câu chuyện:** $$(2+i)^3=2+11i$$, nên $$\sqrt[3]{2+11i}+\sqrt[3]{2-11i}=(2+i)+(2-i)=4$$.

</div>

## Tài liệu tham khảo

- G. Cardano, *Ars Magna* (1545), chương về bậc ba và chương 37.
- R. Bombelli, *L'Algebra* (1572).
- L. Euler, *Introductio in analysin infinitorum* (1748).
- C. Wessel (1799), J.-R. Argand (1806), C. F. Gauss (1831), W. R. Hamilton (1837): các bài báo gốc về biểu diễn hình học và dựng số phức.
- T. Needham, *Visual Complex Analysis*, Chương 1; P. J. Nahin, *An Imaginary Tale: The Story of $$\sqrt{-1}$$*.
