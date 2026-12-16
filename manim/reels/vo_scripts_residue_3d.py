"""Lời dẫn tiếng Việt cho reel residue_3d.py (Định lý thặng dư nhìn bằng 3D).

BEATS[phần] = danh sách câu dẫn, mỗi câu ứng với đúng một thay đổi hình ảnh trong phần đó.
Reel đọc file này để đặt độ dài mỗi nhịp: nếu có vo_durations_residue_3d.json (độ dài audio thật,
giây) thì dùng số đó, nếu chưa có thì ước lượng theo số chữ.
TIMESTAMPS (giây tính từ đầu reel ghép) được ghi lại sau mỗi lần render, dùng để lồng tiếng.
Chỉ gửi phần chữ cho TTS, không kèm chỉ dẫn giọng đọc.
"""

PARTS = ["P1", "P2", "P3", "P4", "P5", "P6", "P7"]

TITLES = {
    "P1": "z mũ n và e mũ z: tấm lưới khép kín",
    "P2": "Một trên z bình phương: có múi nhưng vẫn khép kín",
    "P3": "Res trên z xé tấm lưới thành bậc thang",
    "P4": "Mặt Riemann của log z",
    "P5": "Nhiều cực điểm",
    "P6": "Đường cong quấn hai vòng",
    "P7": "Tóm tắt",
}

BEATS = {
    "P1": [
        "Lấy một đường tròn trong mặt phẳng phức, rồi đi một vòng trên nó. Tích phân của hàm số dọc đường đi đó bằng bao nhiêu?",
        "Mặt lưới xanh này là phần ảo của một nguyên hàm của z bình phương. Khi điểm vàng đi vòng dưới đáy, điểm hồng đi theo trên mặt.",
        "Đi hết một vòng, điểm hồng quay về đúng độ cao ban đầu. Hiệu độ cao bằng không, nên tích phân bằng không.",
        "Đổi sang e mũ z. Mặt lưới uốn nhiều hơn, nhưng vẫn là một tấm liền, không rách. Vòng đi lại khép kín, kết quả vẫn bằng không.",
    ],
    "P2": [
        "Bây giờ thử một hàm có cực điểm: một trên z bình phương. Chấm đỏ ở gốc là chỗ hàm số tiến ra vô cùng.",
        "Gần cực điểm, mặt lưới vồng lên một bên và lõm xuống bên kia. Nhưng đi hết một vòng, điểm hồng vẫn về chỗ cũ.",
        "Lý do là một trên z bình phương có nguyên hàm trừ một trên z, một hàm đơn trị. Nên tích phân vẫn bằng không.",
        "Một trên z mũ ba cũng vậy. Mặt lưới có bốn múi, nhưng tấm vẫn khép kín, và tích phân vẫn bằng không.",
    ],
    "P3": [
        "Giờ thêm số hạng Res trên z. Hãy nhìn mặt lưới khi số hạng này lớn dần.",
        "Tấm lưới bị xé ra ở một đường cắt, và trở thành một bậc thang xoắn ốc.",
        "Điểm hồng đi một vòng thì leo lên đúng một tầng. Nó không về chỗ cũ nữa.",
        "Khoảng hở giữa hai mép đúng bằng hai pi nhân Res. Vậy tích phân trên vòng tròn bằng hai pi i nhân Res.",
        "Res gấp đôi thì bậc thang dốc gấp đôi, và tích phân cũng gấp đôi.",
        "Ghép cả ba: e mũ z, cộng một trên z bình phương, cộng Res trên z. Hai số hạng đầu chỉ làm mặt nhấp nhô. Chỉ số hạng cuối tạo ra bước nhảy.",
    ],
    "P4": [
        "Bậc thang này chính là mặt Riemann của hàm log z. Phần ảo của log z là góc, và góc tăng thêm hai pi sau mỗi vòng.",
        "Cho điểm đi ba vòng liền. Mỗi vòng, điểm hồng lên thêm một tầng.",
        "Sau ba vòng, độ cao tăng ba lần hai pi. Tích phân của một trên z bằng ba lần hai pi i.",
        "Đi theo chiều kim đồng hồ thì ngược lại. Mỗi vòng điểm hồng xuống một tầng, và tích phân là trừ hai pi i.",
    ],
    "P5": [
        "Bây giờ có hai cực điểm. Cực bên trái có thặng dư bằng một, cực bên phải có thặng dư bằng một phần hai. Mỗi cực xé mặt lưới theo một đường cắt riêng.",
        "Vòng thứ nhất chỉ bao cực bên trái. Điểm hồng leo đúng một tầng của cực đó, tức là hai pi i nhân một.",
        "Vòng thứ hai bao cả hai cực. Độ cao tăng bằng tổng hai bước, tức là hai pi i nhân một cộng một phần hai.",
        "Vòng thứ ba không bao cực nào. Điểm hồng lên rồi xuống, quay về chỗ cũ, nên tích phân bằng không.",
        "Vậy chỉ những cực nằm bên trong đường đi mới được tính.",
    ],
    "P6": [
        "Nếu đường đi quấn quanh cực điểm hai lần thì sao? Đường cong vàng này phải đi hai vòng mới khép lại.",
        "Mỗi vòng quanh gốc, điểm hồng leo một tầng. Hai vòng là hai tầng.",
        "Số vòng quấn gọi là chỉ số của đường cong đối với cực điểm. Ở đây chỉ số bằng hai, nên tích phân bằng hai nhân hai pi i nhân Res.",
    ],
    "P7": [
        "Tóm lại, khi đi một vòng kín, phần chỉnh hình cho kết quả bằng không.",
        "Các số hạng một trên z mũ n, với n từ hai trở lên, cũng cho kết quả bằng không.",
        "Chỉ số hạng Res trên z tạo ra bước nhảy. Cộng bước nhảy của mọi cực nằm bên trong, ta có định lý thặng dư: tích phân bằng hai pi i nhân tổng các thặng dư.",
    ],
}

# Ghi tự động sau khi render (tools: python make_residue_3d.py stamps). Dạng: [(giây, phần, chỉ số nhịp, câu)].
TIMESTAMPS = [
    (0.3, 'P1', 0, 'Lấy một đường tròn trong mặt phẳng phức, rồi đi một vòng trên nó. Tích phân của hàm số dọc đường đi đó bằng bao nhiêu?'),
    (10.89, 'P1', 1, 'Mặt lưới xanh này là phần ảo của một nguyên hàm của z bình phương. Khi điểm vàng đi vòng dưới đáy, điểm hồng đi theo trên mặt.'),
    (22.27, 'P1', 2, 'Đi hết một vòng, điểm hồng quay về đúng độ cao ban đầu. Hiệu độ cao bằng không, nên tích phân bằng không.'),
    (31.74, 'P1', 3, 'Đổi sang e mũ z. Mặt lưới uốn nhiều hơn, nhưng vẫn là một tấm liền, không rách. Vòng đi lại khép kín, kết quả vẫn bằng không.'),
    (45.9, 'P2', 0, 'Bây giờ thử một hàm có cực điểm: một trên z bình phương. Chấm đỏ ở gốc là chỗ hàm số tiến ra vô cùng.'),
    (56.13, 'P2', 1, 'Gần cực điểm, mặt lưới vồng lên một bên và lõm xuống bên kia. Nhưng đi hết một vòng, điểm hồng vẫn về chỗ cũ.'),
    (66.37, 'P2', 2, 'Lý do là một trên z bình phương có nguyên hàm trừ một trên z, một hàm đơn trị. Nên tích phân vẫn bằng không.'),
    (76.61, 'P2', 3, 'Một trên z mũ ba cũng vậy. Mặt lưới có bốn múi, nhưng tấm vẫn khép kín, và tích phân vẫn bằng không.'),
    (89.87, 'P3', 0, 'Giờ thêm số hạng Res trên z. Hãy nhìn mặt lưới khi số hạng này lớn dần.'),
    (97.09, 'P3', 1, 'Tấm lưới bị xé ra ở một đường cắt, và trở thành một bậc thang xoắn ốc.'),
    (104.31, 'P3', 2, 'Điểm hồng đi một vòng thì leo lên đúng một tầng. Nó không về chỗ cũ nữa.'),
    (111.91, 'P3', 3, 'Khoảng hở giữa hai mép đúng bằng hai pi nhân Res. Vậy tích phân trên vòng tròn bằng hai pi i nhân Res.'),
    (121.41, 'P3', 4, 'Res gấp đôi thì bậc thang dốc gấp đôi, và tích phân cũng gấp đôi.'),
    (127.88, 'P3', 5, 'Ghép cả ba: e mũ z, cộng một trên z bình phương, cộng Res trên z. Hai số hạng đầu chỉ làm mặt nhấp nhô. Chỉ số hạng cuối tạo ra bước nhảy.'),
    (142.57, 'P4', 0, 'Bậc thang này chính là mặt Riemann của hàm log z. Phần ảo của log z là góc, và góc tăng thêm hai pi sau mỗi vòng.'),
    (153.59, 'P4', 1, 'Cho điểm đi ba vòng liền. Mỗi vòng, điểm hồng lên thêm một tầng.'),
    (169.05, 'P4', 2, 'Sau ba vòng, độ cao tăng ba lần hai pi. Tích phân của một trên z bằng ba lần hai pi i.'),
    (178.17, 'P4', 3, 'Đi theo chiều kim đồng hồ thì ngược lại. Mỗi vòng điểm hồng xuống một tầng, và tích phân là trừ hai pi i.'),
    (189.3, 'P5', 0, 'Bây giờ có hai cực điểm. Cực bên trái có thặng dư bằng một, cực bên phải có thặng dư bằng một phần hai. Mỗi cực xé mặt lưới theo một đường cắt riêng.'),
    (203.0, 'P5', 1, 'Vòng thứ nhất chỉ bao cực bên trái. Điểm hồng leo đúng một tầng của cực đó, tức là hai pi i nhân một.'),
    (212.9, 'P5', 2, 'Vòng thứ hai bao cả hai cực. Độ cao tăng bằng tổng hai bước, tức là hai pi i nhân một cộng một phần hai.'),
    (223.28, 'P5', 3, 'Vòng thứ ba không bao cực nào. Điểm hồng lên rồi xuống, quay về chỗ cũ, nên tích phân bằng không.'),
    (232.47, 'P5', 4, 'Vậy chỉ những cực nằm bên trong đường đi mới được tính.'),
    (239.37, 'P6', 0, 'Nếu đường đi quấn quanh cực điểm hai lần thì sao? Đường cong vàng này phải đi hai vòng mới khép lại.'),
    (248.47, 'P6', 1, 'Mỗi vòng quanh gốc, điểm hồng leo một tầng. Hai vòng là hai tầng.'),
    (259.61, 'P6', 2, 'Số vòng quấn gọi là chỉ số của đường cong đối với cực điểm. Ở đây chỉ số bằng hai, nên tích phân bằng hai nhân hai pi i nhân Res.'),
    (273.63, 'P7', 0, 'Tóm lại, khi đi một vòng kín, phần chỉnh hình cho kết quả bằng không.'),
    (281.34, 'P7', 1, 'Các số hạng một trên z mũ n, với n từ hai trở lên, cũng cho kết quả bằng không.'),
    (289.68, 'P7', 2, 'Chỉ số hạng Res trên z tạo ra bước nhảy. Cộng bước nhảy của mọi cực nằm bên trong, ta có định lý thặng dư: tích phân bằng hai pi i nhân tổng các thặng dư.'),
]
# Tổng thời lượng: 305.73 giây
