"""
Editorial Light-Studio 3D Reel: Mặt Riemann 2 lá của căn bậc hai √z (03-04).

Built on studio_light_3d.py:
  - 2-sheet Riemann surface (r cos θ, r sin θ, Z_MID + A √r cos(θ/2)) for θ in [0, 4π]
  - Sheet 1 (periwinkle blue) & Sheet 2 (slate-indigo) crossing smoothly along the branch cut
  - 1 full turn around 0 flips +1 -> -1 (opposite sheet!)
  - 2 full turns around 0 returns smoothly back to +1 on the starting sheet
"""

from __future__ import annotations

import math
import numpy as np
from manim import (
    BOLD,
    RIGHT,
    Arrow,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    RoundedRectangle,
    Scene,
    Text,
    VGroup,
    ValueTracker,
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

R_INNER = 0.20
R_OUTER = 1.25
R_UNIT = 0.96
Z_MID = 2.05
AMP = 0.92

# Verify 2-sheet periodicity: θ -> θ + 2π negates Re(√z); θ -> θ + 4π restores it
assert abs(math.cos(0.0) - 1.0) < 1e-12
assert abs(math.cos(math.pi) - (-1.0)) < 1e-12
assert abs(math.cos(2.0 * math.pi) - 1.0) < 1e-12


def sqrt_surface_pt(r: float, theta: float) -> np.ndarray:
    return np.array([
        r * math.cos(theta),
        r * math.sin(theta),
        Z_MID + AMP * math.sqrt(max(0.0, r)) * math.cos(0.5 * theta),
    ], dtype=float)


class SqrtRiemannStudio3D(Scene):
    def construct(self) -> None:
        cam = Studio3DCamera(azimuth=-0.65, elevation=0.40, scale=1.52, origin_2d=(0.0, -2.55))

        chrome = make_studio_chrome(
            title_text="Mặt Riemann của √z",
            left_label="số vòng quanh 0",
            right_label="phần thực Re(√z)",
        )
        self.add(chrome["stage"], chrome["title"], chrome["lbl_left"], chrome["lbl_right"])

        base_disk = build_base_disk(cam, radius=1.55, z_plane=0.0)
        self.add(base_disk)

        p0_2d, _ = cam.project(np.array([-0.24, -0.28, 0.0]))
        lbl_zero = Text("0", font=FONT_SANS, weight=BOLD, font_size=22, color=PALETTE["ink"]).move_to(p0_2d)
        p1_2d, _ = cam.project(np.array([R_UNIT + 0.20, -0.10, 0.0]))
        lbl_one = Text("1", font=FONT_SANS, weight=BOLD, font_size=20, color=PALETTE["start_dot"]).move_to(p1_2d)
        self.add(lbl_zero, lbl_one)

        theta_t = ValueTracker(0.0)
        az_t = ValueTracker(-0.65)
        show_flip = ValueTracker(0.0)

        world = VGroup()

        def build_world():
            cam.set_view(azimuth=float(az_t.get_value()), elevation=0.40, scale=1.52)
            painter = PainterList()

            u_vals = np.linspace(R_INNER, R_OUTER, 6)
            # Sheet 1: θ in [0, 2π] (periwinkle blue)
            add_shaded_surface(
                painter, cam, u_vals=u_vals, v_vals=np.linspace(0.0, 2.0 * math.pi, 36),
                surf_fn=sqrt_surface_pt,
                c_dark=(96, 136, 208), c_light=(214, 228, 250),
                fill_opacity=0.80, edge_opacity=0.12, z_bias=0
            )
            # Sheet 2: θ in [2π, 4π] (cool indigo-blue tint so sheets stay distinguishable)
            add_shaded_surface(
                painter, cam, u_vals=u_vals, v_vals=np.linspace(2.0 * math.pi, 4.0 * math.pi, 36),
                surf_fn=sqrt_surface_pt,
                c_dark=(124, 118, 198), c_light=(224, 220, 248),
                fill_opacity=0.78, edge_opacity=0.12, z_bias=0
            )

            # Central branch-point axis at z = 0
            add_segmented_pillar(painter, cam, 0.0, 0.0, 0.0, Z_MID + AMP + 0.55, n_seg=22, stroke_width=4.8)

            # Active path from 0 -> theta_t
            th = float(theta_t.get_value())
            n_pts = max(2, int(th * 16) + 2)
            ts = np.linspace(0.0, th, n_pts)
            base_pts = np.column_stack([R_UNIT * np.cos(ts), R_UNIT * np.sin(ts), np.zeros(n_pts)])
            lift_pts = np.array([sqrt_surface_pt(R_UNIT, float(a)) for a in ts])

            add_segmented_curve_3d(painter, cam, base_pts, color=PALETTE["ink"], stroke_width=4.4, depth_offset=0.02, bias=1)
            add_segmented_curve_3d(painter, cam, lift_pts, color=PALETTE["accent"], stroke_width=5.4, depth_offset=0.14, bias=3)

            cur_base, cur_lift = base_pts[-1], lift_pts[-1]
            p_top, d_top = cam.project(cur_lift)
            p_bot, d_bot = cam.project(cur_base)
            plumb = Line(p_bot, p_top, color=PALETTE["accent"], stroke_width=2.6, stroke_opacity=0.88)
            painter.add(max(d_top, d_bot) + 0.16, plumb, bias=4)

            # Start dot at z=1 (+1 sheet)
            sb2, dsb = cam.project(base_pts[0])
            sl2, dsl = cam.project(lift_pts[0])
            painter.add(dsb + 0.05, Dot(sb2, radius=0.065, color=PALETTE["start_dot"]), bias=2)
            painter.add(dsl + 0.17, Dot(sl2, radius=0.08, color=PALETTE["accent"]), bias=4)

            # Moving beads
            painter.add(d_bot + 0.18, Dot(p_bot, radius=0.095, color=PALETTE["ink"]), bias=5)
            painter.add(d_top + 0.20, Dot(p_top, radius=0.105, color=PALETTE["accent"]), bias=5)

            # Flip callout (+1 <-> -1 after 1 full turn)
            fa = float(show_flip.get_value())
            if fa > 0.02:
                q_plus, d1 = cam.project(sqrt_surface_pt(R_UNIT, 0.0))
                q_minus, d2 = cam.project(sqrt_surface_pt(R_UNIT, 2.0 * math.pi))
                off = RIGHT * 0.36
                arr = Arrow(q_plus + off, q_minus + off, buff=0.06, color=PALETTE["ink"], stroke_width=3.2).set_opacity(fa)
                t_top = Text("+1", font=FONT_SANS, weight=BOLD, font_size=24, color=PALETTE["accent"]).next_to(q_plus + off, RIGHT, buff=0.10).set_opacity(fa)
                t_bot = Text("−1", font=FONT_SANS, weight=BOLD, font_size=24, color=PALETTE["accent"]).next_to(q_minus + off, RIGHT, buff=0.10).set_opacity(fa)
                painter.add(max(d1, d2) + 0.35, arr, bias=6)
                painter.add(max(d1, d2) + 0.36, t_top, bias=6)
                painter.add(max(d1, d2) + 0.36, t_bot, bias=6)

            return painter.sorted_mobjects()

        bind_clean_redraw(world, build_world)
        self.add(world)

        readout = VGroup()

        def build_readout():
            th = float(theta_t.get_value())
            turns = th / (2.0 * math.pi)
            re_val = math.cos(0.5 * th)
            right_str = "+1.00" if re_val > 0.99 else ("−1.00" if re_val < -0.99 else f"{re_val:+.2f}")
            return [
                make_metric_val(f"{turns:.2f}", x=-2.05, color=PALETTE["ink"], font_size=44),
                make_metric_val(right_str, x=2.05, color=PALETTE["accent"], font_size=44),
            ]

        bind_clean_redraw(readout, build_readout)
        self.add(readout)

        cur_sub = make_subtitle("Bắt đầu tại z = 1 trên lá trên với giá trị √1 = +1.")
        self.add(cur_sub)

        def swap_sub(new_text: str, run_time: float = 0.45) -> None:
            nonlocal cur_sub
            nxt = make_subtitle(new_text)
            self.play(FadeOut(cur_sub, run_time=run_time * 0.45), FadeIn(nxt, run_time=run_time * 0.55))
            cur_sub = nxt

        # Beat 1: First full turn around 0 (0 -> 2pi): +1 -> -1
        self.wait(0.8)
        swap_sub("Đi 1 vòng quanh điểm rẽ nhánh 0...")
        self.play(theta_t.animate.set_value(2.0 * math.pi), run_time=5.0, rate_func=smooth)

        # Beat 2: Landed on opposite sheet (-1)
        swap_sub("Về lại z = 1, nhưng đã sang lá đối diện: √1 = −1!")
        self.play(show_flip.animate.set_value(1.0), run_time=0.6)
        self.wait(2.0)
        self.play(show_flip.animate.set_value(0.0), run_time=0.45)

        # Beat 3: Second full turn around 0 (2pi -> 4pi): -1 -> +1
        swap_sub("Đi tiếp vòng thứ 2 quanh 0 để trở về đúng lá ban đầu.")
        self.play(theta_t.animate.set_value(4.0 * math.pi), run_time=5.2, rate_func=smooth)
        self.wait(0.8)

        # Beat 4: Gentle camera orbit showing the 2-sheet crossing + formula
        swap_sub("Hai lá giao nhau mượt mà tạo thành mặt Riemann 2 lá.")
        self.play(az_t.animate.set_value(-0.65 + 0.55), run_time=3.5, rate_func=smooth)

        formula_bg = RoundedRectangle(
            width=7.5, height=0.86, corner_radius=0.16,
            fill_color="#FFFFFF", fill_opacity=0.96,
            stroke_color=PALETTE["accent"], stroke_width=2.0,
        ).move_to([0.0, 4.10, 0.0])
        formula_txt = Text(
            "√z = √|z| · e^(i(θ + 2πk)/2),   k ∈ {0, 1}",
            font=FONT_SANS, weight=BOLD, font_size=25, color=PALETTE["ink"],
        ).move_to(formula_bg.get_center())
        self.play(FadeIn(formula_bg), FadeIn(formula_txt), run_time=0.6)
        self.wait(2.2)
