"""
Editorial Light-Studio 3D Reel: Mặt Riemann của Logarit Phức (Complex Logarithm).

Built on studio_light_3d.py (inspired by clean architectural 3D light-studio reels):
  - Pure white outer frame, warm stone-gray studio canvas (#F2F2EF)
  - Lambert-shaded periwinkle helicoid with central axis occlusion & soft ground shadow
  - Synchronized charcoal curve on base C-plane + burnt-orange curve on helicoid
    connected by a vertical burnt-orange plumb line
  - Bottom 2-column live tabular readout (turns around 0 | Im(log z))

Render:
  manim -qh --disable_caching complex_log_studio3d.py ComplexLogStudio3D
"""

from __future__ import annotations

import cmath
import math
import numpy as np
from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    RoundedRectangle,
    Scene,
    Text,
    VGroup,
    ValueTracker,
    linear,
    smooth,
)

from studio_light_3d import (
    FONT_SANS,
    PALETTE,
    PainterList,
    Studio3DCamera,
    add_segmented_curve_3d,
    add_segmented_pillar,
    add_shaded_surface,
    bind_clean_redraw,
    build_base_disk,
    make_metric_val,
    make_studio_chrome,
    make_subtitle,
)

# --- Verified mathematical parameters ---
R_INNER = 0.42
R_OUTER = 1.28
R_UNIT = 0.92          # radius of |z| = 1 circle on the helicoid & base disk
Z_BASE = 0.88          # height of sheet k=0 above the base C-plane
Z_PER_TURN = 1.06      # vertical rise per 2*pi turn (3 turns = 3.06 -> top ~ 4.1)
PITCH = Z_PER_TURN / (2.0 * math.pi)

# Off-origin loop (strictly misses z = 0 because CENTER_X > LOOP_R)
LOOP_CX = 0.78
LOOP_R = 0.34
assert LOOP_CX > LOOP_R > 0.0, "Off-origin loop must not enclose z = 0"
assert abs(cmath.phase(complex(LOOP_CX + LOOP_R, 0.0))) < 1e-12
assert abs(2.0 * math.pi * PITCH - Z_PER_TURN) < 1e-12


def helicoid_pt(r: float, theta: float) -> np.ndarray:
    return np.array([r * math.cos(theta), r * math.sin(theta), Z_BASE + PITCH * theta], dtype=float)


def fmt_height(theta: float) -> str:
    turns = theta / (2.0 * math.pi)
    if abs(turns) < 0.015:
        return "0"
    if abs(turns - 1.0) < 0.018:
        return "2π"
    if abs(turns - 2.0) < 0.018:
        return "4π"
    if abs(turns - 3.0) < 0.018:
        return "6π"
    return f"{theta:.2f}"


class ComplexLogStudio3D(Scene):
    def construct(self) -> None:
        cam = Studio3DCamera(azimuth=-0.62, elevation=0.42, scale=1.54, origin_2d=(0.0, -2.85))

        # 1. Fixed editorial chrome (white page, warm gray studio card, title, labels)
        chrome = make_studio_chrome(
            title_text="Logarit Phức",
            left_label="số vòng quanh 0",
            right_label="độ cao trên mặt xoắn",
        )
        self.add(chrome["stage"], chrome["title"], chrome["lbl_left"], chrome["lbl_right"])

        # Base C-plane disk + origin label "0" + "1" label
        base_disk = build_base_disk(cam, radius=1.58, z_plane=0.0)
        self.add(base_disk)

        p0_2d, _ = cam.project(np.array([-0.26, -0.30, 0.0]))
        lbl_zero = Text("0", font=FONT_SANS, weight=BOLD, font_size=22, color=PALETTE["ink"]).move_to(p0_2d)
        p1_2d, _ = cam.project(np.array([R_UNIT + 0.20, -0.12, 0.0]))
        lbl_one = Text("1", font=FONT_SANS, weight=BOLD, font_size=20, color=PALETTE["start_dot"]).move_to(p1_2d)
        self.add(lbl_zero, lbl_one)

        # Trackers driving the whole scene
        # mode: 0 = winding around 0 (theta_t = angle in rad), 1 = loop missing 0 (loop_t in [0, 2pi])
        mode_flag = ValueTracker(0.0)
        theta_t = ValueTracker(0.0)
        loop_t = ValueTracker(0.0)
        n_sheets = ValueTracker(2.35)      # visible helicoid turns (expands smoothly to 3.35)
        show_levels = ValueTracker(0.0)    # 0..1 opacity for 0, 2pi i, 4pi i, 6pi i callouts
        show_jump = ValueTracker(0.0)      # 0..1 opacity for +2pi jump arrow
        custom_right_mode = ValueTracker(0.0)  # 1 => show "0, 2πi, 4πi, ..."

        # Precompute static helicoid surface meshes per sheet-count? Dynamic painter's build is fast
        # with moderate resolution (nu=6, nv=28 per turn) -> ~168 quads per turn, crisp and smooth!
        world = VGroup()

        def build_world():
            painter = PainterList()
            turns_vis = float(n_sheets.get_value())
            theta_min = -0.35 * math.pi
            theta_max = turns_vis * 2.0 * math.pi
            n_v = max(48, int(round(turns_vis * 26)))
            u_vals = np.linspace(R_INNER, R_OUTER, 5)
            v_vals = np.linspace(theta_min, theta_max, n_v)

            # 1) Shaded helicoid surface
            add_shaded_surface(
                painter,
                cam,
                u_vals=u_vals,
                v_vals=v_vals,
                surf_fn=helicoid_pt,
                fill_opacity=0.84,
                edge_opacity=0.14,
                z_bias=0,
            )

            # 2) Central vertical axis pillar at z = 0 (segmented for true sheet occlusion)
            z_top = Z_BASE + PITCH * theta_max + 0.35
            add_segmented_pillar(painter, cam, 0.0, 0.0, 0.0, z_top, n_seg=28, stroke_width=5.0)

            # 3) Active path (either winding around 0, or off-origin loop missing 0)
            m = mode_flag.get_value()
            if m < 0.5:
                th_cur = float(theta_t.get_value())
                # Base circle curve + lifted helicoid curve
                n_pts = max(2, int(abs(th_cur) * 14) + 2)
                ts = np.linspace(0.0, th_cur, n_pts)
                base_pts = np.column_stack([R_UNIT * np.cos(ts), R_UNIT * np.sin(ts), np.zeros(n_pts)])
                lift_pts = np.column_stack([
                    R_UNIT * np.cos(ts),
                    R_UNIT * np.sin(ts),
                    Z_BASE + PITCH * ts,
                ])
                cur_base = base_pts[-1]
                cur_lift = lift_pts[-1]
                start_base = base_pts[0]
                start_lift = lift_pts[0]
            else:
                lt = float(loop_t.get_value())
                n_pts = max(2, int(lt * 16) + 2)
                phis = np.linspace(0.0, lt, n_pts)
                xs = LOOP_CX + LOOP_R * np.cos(phis)
                ys = LOOP_R * np.sin(phis)
                angs = np.arctan2(ys, xs)  # continuous in (-pi/2, pi/2) because LOOP_CX > LOOP_R
                base_pts = np.column_stack([xs, ys, np.zeros(n_pts)])
                lift_pts = np.column_stack([xs, ys, Z_BASE + PITCH * angs])
                cur_base = base_pts[-1]
                cur_lift = lift_pts[-1]
                start_base = base_pts[0]
                start_lift = lift_pts[0]

            # Base curve (on disk, depth slightly behind helicoid)
            if len(base_pts) >= 2:
                add_segmented_curve_3d(
                    painter, cam, base_pts,
                    color=PALETTE["ink"], stroke_width=4.4, depth_offset=0.02, bias=1
                )

            # Lifted 3D curve (burnt orange on helicoid)
            if len(lift_pts) >= 2:
                add_segmented_curve_3d(
                    painter, cam, lift_pts,
                    color=PALETTE["accent"], stroke_width=5.4, depth_offset=0.14, bias=3
                )

            # Vertical plumb line dropping from lifted point to base point
            p_top_2d, d_top = cam.project(cur_lift)
            p_bot_2d, d_bot = cam.project(cur_base)
            plumb = Line(p_bot_2d, p_top_2d, color=PALETTE["accent"], stroke_width=2.6, stroke_opacity=0.88)
            painter.add(max(d_top, d_bot) + 0.16, plumb, bias=4)

            # Start markers
            sb_2d, d_sb = cam.project(start_base)
            sl_2d, d_sl = cam.project(start_lift)
            painter.add(d_sb + 0.05, Dot(sb_2d, radius=0.065, color=PALETTE["start_dot"]), bias=2)
            painter.add(d_sl + 0.17, Dot(sl_2d, radius=0.075, color=PALETTE["accent"]), bias=4)

            # Active walker beads (charcoal below, burnt-orange above)
            painter.add(d_bot + 0.18, Dot(p_bot_2d, radius=0.095, color=PALETTE["ink"]), bias=5)
            painter.add(d_top + 0.20, Dot(p_top_2d, radius=0.105, color=PALETTE["accent"]), bias=5)

            # Optional +2pi jump arrow (Beat 2)
            ja = float(show_jump.get_value())
            if ja > 0.02:
                q0, dj0 = cam.project(helicoid_pt(R_UNIT, 0.0))
                q1, dj1 = cam.project(helicoid_pt(R_UNIT, 2.0 * math.pi))
                off = RIGHT * 0.36
                arr = Arrow(
                    q0 + off, q1 + off, buff=0.06,
                    color=PALETTE["ink"], stroke_width=3.2, max_tip_length_to_length_ratio=0.18
                ).set_opacity(ja)
                lbl = Text("+2πi", font=FONT_SANS, weight=BOLD, font_size=26, color=PALETTE["accent"])
                lbl.next_to(arr, RIGHT, buff=0.12).set_opacity(ja)
                painter.add(max(dj0, dj1) + 0.35, arr, bias=6)
                painter.add(max(dj0, dj1) + 0.36, lbl, bias=6)

            # Optional multi-level callouts (Beat 5: 0, 2πi, 4πi, 6πi)
            la = float(show_levels.get_value())
            if la > 0.02:
                labels = ["0", "2πi", "4πi", "6πi"]
                for k, txt in enumerate(labels):
                    pt3 = helicoid_pt(R_UNIT, k * 2.0 * math.pi)
                    p2, dk = cam.project(pt3)
                    end2 = np.array([2.72, p2[1], 0.0])
                    dash = DashedLine(
                        p2 + RIGHT * 0.14, end2,
                        dash_length=0.09, color=PALETTE["accent_soft"], stroke_width=2.0
                    ).set_opacity(la)
                    bead = Dot(p2, radius=0.09, color=PALETTE["accent"]).set_opacity(la)
                    tag = Text(txt, font=FONT_SANS, weight=BOLD, font_size=26, color=PALETTE["accent"])
                    tag.next_to(end2, RIGHT, buff=0.12).set_opacity(la)
                    painter.add(dk + 0.35, bead, bias=6)
                    painter.add(dk + 0.34, dash, bias=6)
                    painter.add(dk + 0.36, tag, bias=6)

            return painter.sorted_mobjects()

        bind_clean_redraw(world, build_world)
        self.add(world)

        # Live bottom 2-column telemetry numbers
        readout = VGroup()

        def build_readout():
            m = mode_flag.get_value()
            if m < 0.5:
                th = float(theta_t.get_value())
                turns = th / (2.0 * math.pi)
                left_str = f"{turns:.2f}"
                if custom_right_mode.get_value() > 0.5:
                    right_str = "0, 2πi, 4πi, ..."
                    r_size = 30
                else:
                    right_str = fmt_height(th)
                    r_size = 44
            else:
                lt = float(loop_t.get_value())
                ang = math.atan2(LOOP_R * math.sin(lt), LOOP_CX + LOOP_R * math.cos(lt))
                left_str = "0.00"
                right_str = f"{ang:+.2f}" if abs(ang) > 0.02 else "0"
                r_size = 44

            v_left = make_metric_val(left_str, x=-2.05, color=PALETTE["ink"], font_size=44)
            v_right = make_metric_val(right_str, x=2.05, color=PALETTE["accent"], font_size=r_size)
            return [v_left, v_right]

        bind_clean_redraw(readout, build_readout)
        self.add(readout)

        # Dynamic beat subtitle helper
        cur_sub = make_subtitle("Một điểm đi quanh gốc 0 trên mặt phẳng phức.")
        self.add(cur_sub)

        def swap_sub(new_text: str, run_time: float = 0.45) -> None:
            nonlocal cur_sub
            nxt = make_subtitle(new_text)
            self.play(FadeOut(cur_sub, run_time=run_time * 0.45), FadeIn(nxt, run_time=run_time * 0.55))
            cur_sub = nxt

        # ==================== BEAT 1: 1 turn around zero (0 -> 2pi) ====================
        self.wait(0.6)
        self.play(theta_t.animate.set_value(0.55 * math.pi), run_time=1.8, rate_func=smooth)
        swap_sub("Phía trên, logarit của nó leo lên một mặt xoắn.")
        self.play(theta_t.animate.set_value(2.0 * math.pi), run_time=3.6, rate_func=smooth)

        # ==================== BEAT 2: Back home below, one floor up (+2pi i) ====================
        swap_sub("Về lại đúng điểm cũ ở dưới, nhưng cao hơn một tầng.")
        self.play(show_jump.animate.set_value(1.0), run_time=0.6)
        self.wait(1.8)
        self.play(show_jump.animate.set_value(0.0), run_time=0.45)

        # ==================== BEAT 3: Loop that misses zero ====================
        swap_sub("Còn một vòng kín không ôm gốc 0...")
        mode_flag.set_value(1.0)
        loop_t.set_value(0.0)
        self.play(loop_t.animate.set_value(math.pi), run_time=2.5, rate_func=smooth)
        swap_sub("...sẽ trở về đúng tầng ban đầu.")
        self.play(loop_t.animate.set_value(2.0 * math.pi), run_time=2.5, rate_func=smooth)
        self.wait(1.1)

        # ==================== BEAT 4: Every turn adds 2pi i (3 full turns) ====================
        mode_flag.set_value(0.0)
        theta_t.set_value(0.0)
        swap_sub("Mỗi vòng quanh 0 lại cộng thêm 2πi.")
        self.play(
            n_sheets.animate.set_value(3.30),
            theta_t.animate.set_value(6.0 * math.pi),
            run_time=5.4,
            rate_func=smooth,
        )

        # ==================== BEAT 5: All of these are log(1) ====================
        swap_sub("Tất cả các điểm này đều là giá trị của log(1).")
        custom_right_mode.set_value(1.0)
        self.play(show_levels.animate.set_value(1.0), run_time=0.7)
        self.wait(2.4)
        self.play(show_levels.animate.set_value(0.0), run_time=0.45)
        custom_right_mode.set_value(0.0)

        # ==================== BEAT 6: Unwind + brief closing formula ====================
        swap_sub("Đi ngược chiều, đường xoắn tự tháo về 0.")
        self.play(theta_t.animate.set_value(0.0), run_time=2.8, rate_func=smooth)

        formula_bg = RoundedRectangle(
            width=7.4, height=0.86, corner_radius=0.16,
            fill_color="#FFFFFF", fill_opacity=0.96,
            stroke_color=PALETTE["accent"], stroke_width=2.0,
        ).move_to([0.0, 4.10, 0.0])
        formula_txt = Text(
            "log z = ln|z| + i(Arg z + 2πk),   k ∈ ℤ",
            font=FONT_SANS, weight=BOLD, font_size=26, color=PALETTE["ink"],
        ).move_to(formula_bg.get_center())
        self.play(FadeIn(formula_bg), FadeIn(formula_txt), run_time=0.6)
        self.wait(2.2)
