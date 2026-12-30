"""
Obsidian Reflective 3D Reel: Định lý Liouville & Định lý Cơ bản của Đại số (05-03).

Built on obsidian_studio_3d.py:
  - Act 1: 3D bowl height = sqrt(|p(z)|) touching the reflective floor at 4 glowing gold roots
  - Act 2: Morph to height = 1 / sqrt(|p(z)|) -> 4 roots erupt into luminous gold-tipped spires
  - Act 3: Suppose p(z) has NO roots -> smooth bounded blue dome without spikes (|f(z)| <= M)
  - Act 4: Mean-value property on two huge overlapping cyan disks centered at a and b
  - Act 5: Trap closes: |f(a) - f(b)| <= 4M|a-b|/(pi R) -> 0 -> surface flattens completely!
  - Act 6: Contradiction -> every non-constant polynomial must touch zero (snap back to 4 gold roots)
"""

from __future__ import annotations

import math
import numpy as np
from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    Scene,
    Text,
    VGroup,
    ValueTracker,
    smooth,
)

from obsidian_studio_3d import (
    FONT_SANS,
    FONT_SERIF,
    OBS,
    ObsidianCamera,
    Painter,
    add_curve_3d,
    add_gold_pearl,
    add_obsidian_mesh,
    add_reflective_floor_grid,
    bind_clean_redraw,
    make_math_tag,
    make_serif_caption,
)

# 4 roots of polynomial p(z) inside the unit disk
ROOTS = [
    complex(-0.78, 0.35),
    complex(0.68, 0.45),
    complex(-0.22, -0.72),
    complex(0.55, -0.58),
]

# Verify Mean-Value non-overlap math for R = 1000 |a - b|
NON_OVERLAP_PCT = (2.0 / (math.pi * 1000.0)) * 100.0
assert abs(NON_OVERLAP_PCT - 0.06366) < 0.001, "Expected ~0.064% non-shared area"
for rt in ROOTS:
    assert abs(rt) < 1.15


def eval_p(z: complex) -> complex:
    val = 1.0 + 0j
    for r in ROOTS:
        val *= (z - r)
    return val


def h_bowl(x: float, y: float) -> float:
    return min(2.85, 1.35 * math.sqrt(abs(eval_p(complex(x, y)))))


def h_spikes(x: float, y: float) -> float:
    mag = abs(eval_p(complex(x, y)))
    return min(4.2, 0.55 / math.sqrt(mag + 0.009))


def h_smooth_dome(x: float, y: float) -> float:
    r2 = x * x + y * y
    return 0.72 + 0.65 * math.exp(-1.25 * r2) + 0.12 * math.cos(1.4 * x) * math.sin(1.2 * y)


def h_flat(x: float, y: float) -> float:
    return 0.92


class LiouvilleFTAObsidian3D(Scene):
    def construct(self) -> None:
        cam = ObsidianCamera(azimuth=-0.62, elevation=0.38, scale=1.68, origin_2d=(0.0, -0.15))

        # Mode morph weights:
        #   w_spikes: 0 (bowl sqrt|p|) -> 1 (spikes 1/sqrt|p|)
        #   w_dome:   0 -> 1 (smooth bounded dome, no spikes)
        #   w_flat:   0 -> 1 (flat constant disk)
        #   w_return: 0 -> 1 (snap back to bowl with 4 gold roots)
        w_spikes = ValueTracker(0.0)
        w_dome = ValueTracker(0.0)
        w_flat = ValueTracker(0.0)
        w_return = ValueTracker(0.0)

        az_t = ValueTracker(-0.62)
        el_t = ValueTracker(0.38)
        origin_y = ValueTracker(-0.15)
        show_roots = ValueTracker(1.0)
        show_circles = ValueTracker(0.0)   # 0 -> 1: two overlapping cyan circles around a, b
        circle_r = ValueTracker(0.55)      # grows from 0.55 -> 1.12
        show_ceiling = ValueTracker(0.0)   # ceiling ring M above flat disk

        def surface_height(x: float, y: float) -> float:
            ws = float(w_spikes.get_value())
            wd = float(w_dome.get_value())
            wf = float(w_flat.get_value())
            wr = float(w_return.get_value())

            h1 = (1.0 - ws) * h_bowl(x, y) + ws * h_spikes(x, y)
            h2 = (1.0 - wd) * h1 + wd * h_smooth_dome(x, y)
            h3 = (1.0 - wf) * h2 + wf * h_flat(x, y)
            return (1.0 - wr) * h3 + wr * h_bowl(x, y)

        R_DOM = 1.55
        u_vals = np.linspace(0.04, R_DOM, 16)
        v_vals = np.linspace(0.0, 2.0 * math.pi, 42)

        world = VGroup()

        def build_world():
            cam.set_view(
                azimuth=float(az_t.get_value()),
                elevation=float(el_t.get_value()),
                scale=1.68,
                origin_2d=(0.0, float(origin_y.get_value())),
            )
            painter = Painter()
            add_reflective_floor_grid(painter, cam, extent=2.5, step=0.50, z_floor=0.0)

            def surf_fn(r: float, th: float) -> np.ndarray:
                x, y = r * math.cos(th), r * math.sin(th)
                return np.array([x, y, surface_height(x, y)], dtype=float)

            # Determine if spikes are active so gold-tip threshold applies cleanly
            ws = float(w_spikes.get_value())
            wd = float(w_dome.get_value())
            spike_thr = 1.12 if (ws > 0.25 and wd < 0.65) else 9.0

            add_obsidian_mesh(
                painter, cam, u_vals=u_vals, v_vals=v_vals, surf_fn=surf_fn,
                spike_threshold=spike_thr, spike_max=2.55,
                fill_opacity=0.88, wire_opacity=0.22, reflect=True,
            )

            # Glowing gold pearls at the 4 roots on the floor
            sr = float(show_roots.get_value())
            if sr > 0.05:
                for rt in ROOTS:
                    add_gold_pearl(painter, cam, np.array([rt.real, rt.imag, 0.03]), radius=0.085 * sr)

            # Overlapping Mean-Value cyan circles around a and b
            sc = float(show_circles.get_value())
            if sc > 0.02:
                cr = float(circle_r.get_value())
                ax, ay = -0.26, 0.0
                bx, by = 0.26, 0.05
                angs = np.linspace(0.0, 2.0 * math.pi, 52)
                for cx, cy in ((ax, ay), (bx, by)):
                    pts = []
                    for a in angs:
                        px, py = cx + cr * math.cos(a), cy + cr * math.sin(a)
                        if px * px + py * py <= R_DOM * R_DOM * 1.02:
                            pts.append([px, py, surface_height(px, py) + 0.03])
                    if len(pts) >= 2:
                        add_curve_3d(painter, cam, np.array(pts), color=OBS["cyan"], stroke_width=3.2, depth_offset=0.14, opacity=sc)

                # Points a and b + dashed chord
                pa3 = np.array([ax, ay, surface_height(ax, ay) + 0.04])
                pb3 = np.array([bx, by, surface_height(bx, by) + 0.04])
                pa2, da = cam.project(pa3)
                pb2, db = cam.project(pb3)
                chord = DashedLine(pa2, pb2, dash_length=0.08, color="#FFFFFF", stroke_width=2.0).set_opacity(sc)
                painter.add(max(da, db) + 0.20, chord, bias=4)
                painter.add(da + 0.22, Dot(pa2, radius=0.07, color="#FFFFFF").set_opacity(sc), bias=5)
                painter.add(db + 0.22, Dot(pb2, radius=0.07, color="#FFFFFF").set_opacity(sc), bias=5)
                la = Text("a", font=FONT_SERIF, font_size=26, color="#FFFFFF").next_to(pa2, UP + LEFT, buff=0.06).set_opacity(sc)
                lb = Text("b", font=FONT_SERIF, font_size=26, color="#FFFFFF").next_to(pb2, UP + RIGHT, buff=0.06).set_opacity(sc)
                painter.add(da + 0.24, la, bias=6)
                painter.add(db + 0.24, lb, bias=6)

            # Ceiling bound ring M above the flattened disk
            cl = float(show_ceiling.get_value())
            if cl > 0.02:
                angs = np.linspace(0.0, 2.0 * math.pi, 64)
                c_pts = np.column_stack([1.75 * np.cos(angs), 1.75 * np.sin(angs), np.full(64, 1.82)])
                add_curve_3d(painter, cam, c_pts, color="#CBD5E1", stroke_width=2.1, depth_offset=0.05, opacity=0.72 * cl)
                c2d, cdep = cam.project_pts(c_pts)
                idx_r = int(np.argmax(c2d[:, 0]))
                tm = Text("M", font=FONT_SERIF, weight=BOLD, font_size=28, color="#CBD5E1").next_to(c2d[idx_r], RIGHT, buff=0.12).set_opacity(cl)
                painter.add(float(cdep[idx_r]) + 0.20, tm, bias=5)

            return painter.sorted_mobjects()

        bind_clean_redraw(world, build_world)
        self.add(world)

        # Dynamic math tag & serif caption
        cur_tag = make_math_tag("chiều cao  =  √|p(z)|", y=-3.45, color=OBS["gold"])
        cur_cap = make_serif_caption([
            ("Đa thức p(z) chạm sàn tại các ", OBS["ink"]),
            ("nghiệm.", OBS["gold"]),
        ], y=-4.65)
        self.add(cur_tag, cur_cap)

        def swap_text(new_cap_segs, new_tag_text: str | None = None, tag_color: str = OBS["ink"]):
            nonlocal cur_cap, cur_tag
            anims = []
            nxt_cap = make_serif_caption(new_cap_segs, y=-4.65)
            anims += [FadeOut(cur_cap, run_time=0.25), FadeIn(nxt_cap, run_time=0.30)]
            if new_tag_text is not None:
                nxt_tag = make_math_tag(new_tag_text, y=-3.45, color=tag_color) if new_tag_text else VGroup()
                anims += [FadeOut(cur_tag, run_time=0.25), FadeIn(nxt_tag, run_time=0.30)]
                self.play(*anims)
                cur_tag = nxt_tag
            else:
                self.play(*anims)
            cur_cap = nxt_cap

        # ==================== ACT 1: Bowl sqrt|p(z)| with 4 gold roots ====================
        self.play(az_t.animate.set_value(-0.25), run_time=3.6, rate_func=smooth)

        # ==================== ACT 2: Flip to 1/sqrt|p(z)| -> 4 gold spires ====================
        swap_text(
            [("Lật thành 1/p(z): mỗi nghiệm bắn ", OBS["ink"]), ("lên vô cực.", OBS["gold"])],
            "chiều cao  =  1 / √|p(z)|",
            tag_color=OBS["gold"],
        )
        self.play(
            w_spikes.animate.set_value(1.0),
            show_roots.animate.set_value(0.0),
            origin_y.animate.set_value(-0.95),
            az_t.animate.set_value(0.18),
            run_time=4.4,
            rate_func=smooth,
        )
        self.wait(0.8)

        # ==================== ACT 3: Suppose p(z) has NO roots -> smooth bounded dome ====================
        swap_text(
            [("Nếu p(z) không có nghiệm: mặt ", OBS["ink"]), ("không có gai.", OBS["gold"])],
            "f(z) = 1/p(z)  bị chặn:  |f(z)| ≤ M",
            tag_color=OBS["cyan"],
        )
        self.play(
            w_dome.animate.set_value(1.0),
            origin_y.animate.set_value(-0.20),
            el_t.animate.set_value(0.62),
            run_time=3.8,
            rate_func=smooth,
        )
        self.wait(0.6)

        # ==================== ACT 4: Mean-value overlapping cyan circles at a and b ====================
        swap_text(
            [("Lấy trung bình trên hai đĩa ", OBS["ink"]), ("chồng lấn.", OBS["cyan"])],
            "f(a) = trung bình của f trên đĩa quanh a",
            tag_color=OBS["cyan"],
        )
        self.play(
            el_t.animate.set_value(0.95),
            show_circles.animate.set_value(1.0),
            run_time=2.2,
            rate_func=smooth,
        )
        self.play(circle_r.animate.set_value(1.12), az_t.animate.set_value(0.55), run_time=3.4, rate_func=smooth)
        self.wait(0.6)

        # ==================== ACT 5: Trap closes -> Liouville flattens surface completely ====================
        swap_text(
            [("Cái bẫy khép lại: ", OBS["ink"]), ("f(a) = f(b).", OBS["cyan"])],
            "",
        )
        self.play(
            w_flat.animate.set_value(1.0),
            show_circles.animate.set_value(0.0),
            show_ceiling.animate.set_value(1.0),
            el_t.animate.set_value(0.45),
            origin_y.animate.set_value(1.35),
            run_time=3.2,
            rate_func=smooth,
        )

        # Clean proof card matching reference bottom layout
        proof_lines = VGroup(
            Text("f(z) = 1/p(z),    |f(z)| ≤ M", font=FONT_SERIF, font_size=26, color=OBS["ink"]),
            Text("|f(a) − f(b)| ≤ 4M|a − b| / (πR) → 0", font=FONT_SERIF, weight=BOLD, font_size=27, color=OBS["red"]),
            Text("Định lý Liouville: f là hằng số", font=FONT_SERIF, weight=BOLD, font_size=28, color=OBS["cyan"]),
            Text("R = 1000|a−b|: chỉ 0,064% diện tích không trùng", font=FONT_SANS, font_size=21, color=OBS["gold"]),
        ).arrange(DOWN, buff=0.28).move_to([0.0, -2.55, 0.0])
        self.play(FadeIn(proof_lines), run_time=0.8)
        self.wait(3.2)

        # ==================== ACT 6: Contradiction -> snap back to 4 gold roots ====================
        self.play(FadeOut(proof_lines), show_ceiling.animate.set_value(0.0), run_time=0.5)
        swap_text(
            [("Mâu thuẫn! Mọi đa thức khác hằng đều có ", OBS["ink"]), ("nghiệm.", OBS["gold"])],
            "Định lý Cơ bản của Đại số",
            tag_color=OBS["gold"],
        )
        self.play(
            w_return.animate.set_value(1.0),
            show_roots.animate.set_value(1.0),
            origin_y.animate.set_value(-0.15),
            el_t.animate.set_value(0.38),
            az_t.animate.set_value(-0.30),
            run_time=3.2,
            rate_func=smooth,
        )
        self.wait(1.8)
