# Reel Manim (video dọc 9:16)

Video dọc khoảng 3 phút (1080×1920, nền tối) minh hoạ bài học bằng [Manim Community](https://www.manim.community/).
Mỗi reel: kịch bản mô phỏng và chuyển động là chính, công thức chỉ xuất hiện ngắn ở cuối.

## Quy ước
- **Chỉ render trên máy dựng của giảng viên** (Mac, môi trường `~/teaching/.venv-manim`). Không render trên máy agent hay máy chủ.
- Máy dựng không có `dvisvgm`/LaTeX: mọi chữ dùng `Text` (Arial trên macOS, `REEL_FONT` để đổi). Không dùng `MathTex`, `Tex`, `Integer`, `DecimalNumber`.
- Khung 9×16 đơn vị (1 đơn vị = 120 px), vùng an toàn |x| ≤ 4, −6,5 ≤ y ≤ 6,8. Phụ đề ở `CAP_Y = 6.3` (`cap`, `swap_cap` trong `common.py`).
- Kiểu glow-pen (`fx_glow.py`): nền tối, bảng màu phổ, `glow_dot`, `comet_trail`, `lit_path`, một `ValueTracker` cho mọi chuyển động, tốc độ đều theo độ dài cung, `TimedPulse` ở các mốc đồng bộ.
- Kiểm tra mọi con số bằng `assert` ngay trong file reel trước khi dựng.
- Phát hành bản **không tiếng** trước. Lời dẫn viết sẵn trong `vo_scripts_<tên>.py` (6–10 đoạn, kèm mốc giây).
- Nhạc nền chỉ dùng bản miễn phí bản quyền và ghi nguồn.
- `media/` là thư mục render, không commit. Chỉ commit mp4 đã nén trong `public/videos/reels/`.

## Render và nén
```bash
cd manim/reels
manim -qh --disable_caching <ten_reel>.py <TenReel>      # -> media/videos/<ten_reel>/1920p60/<TenReel>.mp4
ffmpeg -i media/videos/<ten_reel>/1920p60/<TenReel>.mp4 -c:v libx264 -crf 22 -preset slow \
  -pix_fmt yuv420p -movflags +faststart -an ../../public/videos/reels/<ten-reel>.mp4
```
- Nền gradient bị sọc (banding): dùng gradient có dither, thêm grain nhẹ, nén crf 22–24.
- Bloom tuỳ chọn: thêm `-vf "$BLOOM_VF"` (chuỗi trong `fx_glow.py`). Chuỗi này bắt đầu bằng `format=gbrp,`. Bỏ phần đó thì blend chạy trên yuv420p và cả khung bị ám tím.

Nhúng vào bài: `{% include reel.html src="<ten-reel>.mp4" caption="..." %}`.

## Lồng tiếng (`vo/`)
ElevenLabs khi còn credit, sau đó Gemini TTS. Khoá API đọc từ `~/.config/gemini/tts.env` trên máy dựng: không in ra, không commit.

| Lệnh | Việc |
|---|---|
| `python vo/reel_vo.py probe <tên>` | dò mốc phụ đề, không render |
| `python vo/reel_vo.py plan <tên>` | xếp lịch các đoạn thu, báo đoạn bị tràn |
| `vo/gm.sh <tên>` | thu bằng Gemini (thoát mã 9 khi hết hạn mức) |
| `python vo/freeze.py <tên> <giây>:<dài>` | chèn khung dừng vào bản không tiếng, dịch mốc lời dẫn |
| `python vo/shift_beats.py <mod> <giây>:<dài>` | dịch mốc trong `vo_scripts_<mod>.py` sau khi chèn khung dừng |
| `vo/run_reel.sh <tên> <video.mp4> "<tên hiển thị>"` | ghép tiếng, kiểm tra, commit và push |

Lời dẫn cho pipeline nằm ở `vo/narration.py`. `vo/commit_reel.sh` chặn commit nếu diff có dạng khoá API.
`reel_vo.py` cần `vo_gemini.py` trong `~/teaching/skills/course-manim-voice/scripts`.

## Danh sách reel

| Reel | Script | Bài | Ghi chú |
|---|---|---|---|
| `liouville-fta-obsidian3d.mp4` | `liouville_fta_obsidian3d.py` + `obsidian_studio_3d.py` | 05-03 Định lý Liouville & ĐLCB Đại số | Chứng minh trực quan 3D phong cách **Obsidian Reflective 3D Studio** (nền tối `#0D0E12`, sàn lưới phản chiếu gương, mặt lưới xanh cobalt, 4 nghiệm vàng phát sáng, gai cực điểm đầu vàng rực, hai đĩa trung bình chồng lấn và bẫy Liouville làm phẳng mặt dưới trần M; 34 giây, 1080×1920 + nhạc nền). |
| `riemann-sphere-studio3d.mp4` | `riemann_sphere_studio3d.py` + `studio_light_3d.py` | 01-05 Mặt cầu Riemann | Phép chiếu nổi 3D phong cách Editorial Light-Studio: cực Nam 0, xích đạo |z|=1, cực Bắc ∞ và đường thẳng thành vòng tròn qua N (24 giây, 1080×1920 + nhạc nền). |
| `sqrt-riemann-studio3d.mp4` | `sqrt_riemann_studio3d.py` + `studio_light_3d.py` | 03-04 Điểm rẽ nhánh | Mặt Riemann 2 lá 3D của √z: 1 vòng quanh 0 đổi +1 → −1, 2 vòng khép kín về +1 (22 giây, 1080×1920 + nhạc nền). |
| `max-modulus-studio3d.mp4` | `max_modulus_studio3d.py` + `studio_light_3d.py` | 05-06 Mô-đun cực đại | Mặt |f(z)| 3D trên đĩa đơn vị: không có đỉnh bên trong, cực đại 1,90 luôn nằm trên biên |z|=1 (20 giây, 1080×1920 + nhạc nền). |
| `complex-log-studio3d.mp4` | `complex_log_studio3d.py` + `studio_light_3d.py` | 03-03 Logarit phức | Mặt xoắn Riemann 3D phong cách **Editorial Light-Studio** (nền trắng `#FFFFFF`, khung studio `#F2F2EF`, mặt Lambert xanh periwinkle, dây dọi & đường xoắn cam `#D9531E`, đồng hồ đếm 2 cột trực tiếp, 31 giây, 1080×1920 + nhạc nền). |
| `residue-3d.mp4` | `residue_3d.py` (7 phần P1–P7), `make_residue_3d.py`, lời dẫn `vo_scripts_residue_3d.py` | 04-05 Chỉ số | Định lý thặng dư nhìn bằng 3D, kiểu mặt lưới xanh phát sáng (không dùng kiểu gradient-mountain). Render: `python make_residue_3d.py render && python make_residue_3d.py concat && python make_residue_3d.py stamps`. |

Danh sách 30 reel dự kiến ở `PLAN.md` mục 7 (ví dụ `complex-rotation`, chương 00).
