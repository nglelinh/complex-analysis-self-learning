"""
Editorial Light-Studio 3D Reel: Nguyên lý Mô-đun Cực đại (Maximum Modulus Principle, 05-06).

Built on studio_light_3d.py:
  - Holomorphic function f(z) = z^2 + 0.55 z + 0.35 on the closed unit disk |z| <= 1
  - 3D modulus surface height = |f(z)| hovering over the white unit disk
  - Shows why no interior peak can exist: probing the interior always finds higher values nearby,
    and the global maximum |f(1)| = 1.90 MUST lie on the boundary |z| = 1.
"""

from __future__ import annotations

import math
import numpy as np
from manim import (
    BOLD,
    UP,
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
    add_shaded_surface,
    bind_clean_redraw,
    build_base_disk,
    make_metric_val,
    make_studio_chrome,
    make_subtitle,
)

R_DISK = 1.32
Z_OFFSET = 0.65
H_SCALE = 1.45


def f_holo(z: complex) -> complex:
    return z * z + 0.55 * z + 0.35


def mod_f(x: float, y: float) -> float:
    return abs(f_holo(complex(x, y)))


# Verify Maximum Modulus mathematically on |z| <= 1
MAX_VAL = mod_f(1.0, 0.0)
assert abs(MAX_VAL - 1.90) < 1e-12
_grid_max = max(
    mod_f(r * math.cos(a), r * math.sin(a))
    for r in np.linspace(0.0, 0.99, 25)
    for a in np.linspace(0.0, 2.0 * math.pi, 60)
)
assert _grid_max < MAX_VAL, "Interior maximum must be strictly less than boundary maximum"


def surf_pt(r: float, theta: float) -> np.ndarray:
    u, v = r * math.cos(theta), r * math.sin(theta)
    h = Z_OFFSET + H_SCALE * mod_f(u, v)
    return np.array([R_DISK * u, R_DISK * v, h], dtype=float)


class MaxModulusStudio3D(Scene):
    def construct(self) -> None:
        cam = Studio3DCamera(azimuth=-0.72, elevation=0.42, scale=1.42, origin_2d=(0.0, -2.55))

        chrome = make_studio_chrome(
            title_text="Nguyên Lý Mô-đun Cực Đại",
            left_label="vị trí |z| trong đĩa",
            right_label="mô-đun |f(z)|",
        )
        self.add(chrome["stage"], chrome["title"], chrome["lbl_left"], chrome["lbl_right"])

        base_disk = build_base_disk(cam, radius=R_DISK + 0.12, z_plane=0.0)
        self.add(base_disk)

        # mode 0: interior spiral probe (t in [0, 1]); mode 1: boundary rim sweep (ang in [0, 2pi])
        mode_t = ValueTracker(0.0)
        probe_t = ValueTracker(0.0)
        rim_t = ValueTracker(0.0)
        az_t = ValueTracker(-0.72)
        show_max_tag = ValueTracker(0.0)

        world = VGroup()

        def interior_uv(s: float):
            # Smooth spiral from z=0 out to r=0.78 inside |z|<1
            r = 0.78 * s
            ang = 2.4 * math.pi * s
            return r * math.cos(ang), r * math.sin(ang)

        def build_world():
            cam.set_view(azimuth=float(az_t.get_value()), elevation=0.42, scale=1.42)
            painter = PainterList()

            # 1) Shaded 3D modulus surface |f(z)| over unit disk
            rs = np.linspace(0.04, 1.0, 12)
            ths = np.linspace(0.0, 2.0 * math.pi, 40)
            add_shaded_surface(
                painter, cam, u_vals=rs, v_vals=ths, surf_fn=surf_pt,
                fill_opacity=0.84, edge_opacity=0.14, z_bias=0
            )

            # Subtle unit circle rim on base disk
            ang_rim = np.linspace(0.0, 2.0 * math.pi, 65)
            rim_base = np.column_stack([R_DISK * np.cos(ang_rim), R_DISK * np.sin(ang_rim), np.zeros(65)])
            add_segmented_curve_3d(painter, cam, rim_base, color=PALETTE["disk_stroke"], stroke_width=2.2, depth_offset=0.01, bias=0)

            m = mode_t.get_value()
            if m < 0.5:
                s = float(probe_t.get_value())
                n_pts = max(2, int(s * 60) + 2)
                ss = np.linspace(0.0, s, n_pts)
                uvs = [interior_uv(float(k)) for k in ss]
                base_pts = np.array([[R_DISK * u, R_DISK * v, 0.0] for u, v in uvs])
                lift_pts = np.array([[R_DISK * u, R_DISK * v, Z_OFFSET + H_SCALE * mod_f(u, v)] for u, v in uvs])
            else:
                a_cur = float(rim_t.get_value())
                n_pts = max(2, int(a_cur * 16) + 2)
                aa = np.linspace(0.0, a_cur, n_pts)
                base_pts = np.column_stack([R_DISK * np.cos(aa), R_DISK * np.sin(aa), np.zeros(n_pts)])
                lift_pts = np.array([surf_pt(1.0, float(a)) for a in aa])

            add_segmented_curve_3d(painter, cam, base_pts, color=PALETTE["ink"], stroke_width=4.2, depth_offset=0.03, bias=1)
            add_segmented_curve_3d(painter, cam, lift_pts, color=PALETTE["accent"], stroke_width=5.4, depth_offset=0.14, bias=3)

            cur_base, cur_lift = base_pts[-1], lift_pts[-1]
            p_top, d_top = cam.project(cur_lift)
            p_bot, d_bot = cam.project(cur_base)
            plumb = Line(p_bot, p_top, color=PALETTE["accent"], stroke_width=2.6, stroke_opacity=0.88)
            painter.add(max(d_top, d_bot) + 0.16, plumb, bias=4)

            painter.add(d_bot + 0.18, Dot(p_bot, radius=0.095, color=PALETTE["ink"]), bias=5)
            painter.add(d_top + 0.20, Dot(p_top, radius=0.105, color=PALETTE["accent"]), bias=5)

            # Peak callout on boundary at z = 1 (|f(1)| = 1.90)
            mt = float(show_max_tag.get_value())
            if mt > 0.02:
                pk_3d = surf_pt(1.0, 0.0)
                pk_2d, dpk = cam.project(pk_3d)
                painter.add(dpk + 0.30, Dot(pk_2d, radius=0.115, color=PALETTE["accent"]).set_opacity(mt), bias=6)
                tag = Text("MAX = 1.90 (trên biên)", font=FONT_SANS, weight=BOLD, font_size=22, color=PALETTE["accent"])
                tag.next_to(pk_2d, UP, buff=0.16).set_opacity(mt)
                painter.add(dpk + 0.32, tag, bias=6)

            return painter.sorted_mobjects()

        bind_clean_redraw(world, build_world)
        self.add(world)

        readout = VGroup()

        def build_readout():
            m = mode_t.get_value()
            if m < 0.5:
                u, v = interior_uv(float(probe_t.get_value()))
                r = math.hypot(u, v)
                val = mod_f(u, v)
                left_str = f"{r:.2f}"
                right_str = f"{val:.2f}"
            else:
                a = float(rim_t.get_value())
                val = mod_f(math.cos(a), math.sin(a))
                left_str = "1.00 (biên)"
                right_str = "1.90 MAX" if abs(val - MAX_VAL) < 0.02 else f"{val:.2f}"
            return [
                make_metric_val(left_str, x=-2.05, color=PALETTE["ink"], font_size=34 if len(left_str) > 5 else 44),
                make_metric_val(right_str, x=2.05, color=PALETTE["accent"], font_size=36 if len(right_str) > 5 else 44),
            ]

        bind_clean_redraw(readout, build_readout)
        self.add(readout)

        cur_sub = make_subtitle("Mặt cong 3D biểu diễn mô-đun |f(z)| của hàm chỉnh hình.")
        self.add(cur_sub)

        def swap_sub(new_text: str, run_time: float = 0.45) -> None:
            nonlocal cur_sub
            nxt = make_subtitle(new_text)
            self.play(FadeOut(cur_sub, run_time=run_time * 0.45), FadeIn(nxt, run_time=run_time * 0.55))
            cur_sub = nxt

        # Beat 1: Interior spiral probe
        self.wait(0.8)
        swap_sub("Bên trong đĩa |z| < 1, mặt |f(z)| không bao giờ có đỉnh núi.")
        self.play(probe_t.animate.set_value(1.0), run_time=5.2, rate_func=smooth)
        self.wait(0.8)

        # Beat 2: Move to boundary |z| = 1 and sweep around the rim
        swap_sub("Đi dọc theo biên |z| = 1 để tìm giá trị lớn nhất.")
        mode_t.set_value(1.0)
        rim_t.set_value(0.0)
        self.play(rim_t.animate.set_value(2.0 * math.pi), run_time=5.4, rate_func=smooth)

        # Beat 3: Highlight boundary maximum at z = 1 (|f(1)| = 1.90)
        swap_sub("Cực đại toàn cục luôn đạt được ngay trên biên |z| = 1.")
        self.play(show_max_tag.animate.set_value(1.0), az_t.animate.set_value(-0.32), run_time=2.8, rate_func=smooth)
        self.wait(1.0)

        # Beat 4: Closing formula
        formula_bg = RoundedRectangle(
            width=7.5, height=0.86, corner_radius=0.16,
            fill_color="#FFFFFF", fill_opacity=0.96,
            stroke_color=PALETTE["accent"], stroke_width=2.0,
        ).move_to([0.0, 4.10, 0.0])
        formula_txt = Text(
            "max_{|z| ≤ 1} |f(z)|  =  max_{|z| = 1} |f(z)|",
            font=FONT_SANS, weight=BOLD, font_size=26, color=PALETTE["ink"],
        ).move_to(formula_bg.get_center())
        self.play(FadeIn(formula_bg), FadeIn(formula_txt), run_time=0.6)
        self.wait(2.2)
