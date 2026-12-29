"""
Editorial Light-Studio 3D Reel: Mặt Cầu Riemann & Phép Chiếu Nổi (Riemann Sphere).

Built on studio_light_3d.py:
  - Translucent Lambert-shaded unit sphere S^2 intersecting the white C-plane disk at the equator
  - Live burnt-orange stereographic projection ray from North Pole N = (0,0,1) through P(z) to z in C
  - Sweeps |z|: 0 (South Pole) -> 1 (Equator) -> 5.5 (climbing toward North Pole infinity)
  - Shows a straight line in C mapping to a circle passing through North Pole N
"""

from __future__ import annotations

import math
import numpy as np
from manim import (
    BOLD,
    RIGHT,
    UP,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    Polygon,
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
    make_metric_val,
    make_studio_chrome,
    make_subtitle,
)

R_SPHERE = 1.05
Z_CENTER = 1.25  # shift sphere center up so it sits cleanly above ground shadow
NORTH_POLE = np.array([0.0, 0.0, Z_CENTER + R_SPHERE], dtype=float)
SOUTH_POLE = np.array([0.0, 0.0, Z_CENTER - R_SPHERE], dtype=float)


def stereo_to_sphere(x: float, y: float) -> np.ndarray:
    """Inverse stereographic projection from C (plane z = Z_CENTER) to S^2(center=(0,0,Z_CENTER), R)."""
    u, v = x / R_SPHERE, y / R_SPHERE
    r2 = u * u + v * v
    sx = R_SPHERE * (2.0 * u) / (r2 + 1.0)
    sy = R_SPHERE * (2.0 * v) / (r2 + 1.0)
    sz = Z_CENTER + R_SPHERE * (r2 - 1.0) / (r2 + 1.0)
    return np.array([sx, sy, sz], dtype=float)


# Verify stereographic math
assert np.allclose(stereo_to_sphere(0.0, 0.0), SOUTH_POLE, atol=1e-9)
assert abs(stereo_to_sphere(R_SPHERE, 0.0)[2] - Z_CENTER) < 1e-9
assert stereo_to_sphere(100.0, 0.0)[2] > Z_CENTER + 0.99 * R_SPHERE


def sphere_pt(phi: float, theta: float) -> np.ndarray:
    return np.array([
        R_SPHERE * math.sin(phi) * math.cos(theta),
        R_SPHERE * math.sin(phi) * math.sin(theta),
        Z_CENTER + R_SPHERE * math.cos(phi),
    ], dtype=float)


class RiemannSphereStudio3D(Scene):
    def construct(self) -> None:
        cam = Studio3DCamera(azimuth=-0.60, elevation=0.38, scale=1.45, origin_2d=(0.0, -1.65))

        chrome = make_studio_chrome(
            title_text="Mặt Cầu Riemann",
            left_label="mô-đun |z| trên ℂ",
            right_label="cao độ trên mặt cầu",
        )
        self.add(chrome["stage"], chrome["title"], chrome["lbl_left"], chrome["lbl_right"])

        # Trackers
        # mode: 0 = radial/spiral sweep (r_t, ang_t); 1 = straight line x = 0.72, y in [-3.2, 3.2]
        mode_t = ValueTracker(0.0)
        r_t = ValueTracker(0.0)
        ang_t = ValueTracker(0.35)
        line_t = ValueTracker(-2.8)
        az_t = ValueTracker(-0.60)

        world = VGroup()

        def build_world():
            cam.set_view(azimuth=float(az_t.get_value()), elevation=0.38, scale=1.45)
            painter = PainterList()

            # 1) Equatorial C-plane disk (at z = Z_CENTER) — drawn as translucent white disk
            angles = np.linspace(0.0, 2.0 * math.pi, 72, endpoint=False)
            disk_pts = np.column_stack([2.15 * np.cos(angles), 2.15 * np.sin(angles), np.full(72, Z_CENTER)])
            d2d, d_depths = cam.project_pts(disk_pts)
            disk_poly = Polygon(
                *d2d,
                fill_color="#FFFFFF",
                fill_opacity=0.72,
                stroke_color=PALETTE["disk_stroke"],
                stroke_width=1.6,
            )
            painter.add(-2.5, disk_poly, bias=-2)

            # Equator circle |z| = 1 on the C-plane
            eq_pts = np.column_stack([R_SPHERE * np.cos(angles), R_SPHERE * np.sin(angles), np.full(72, Z_CENTER)])
            add_segmented_curve_3d(painter, cam, np.vstack([eq_pts, eq_pts[0]]),
                                   color=PALETTE["disk_stroke"], stroke_width=2.0, depth_offset=0.01, bias=0)

            # 2) Lambert-shaded translucent unit sphere S^2
            phis = np.linspace(0.08, math.pi - 0.08, 16)
            thetas = np.linspace(0.0, 2.0 * math.pi, 32)
            add_shaded_surface(
                painter, cam, u_vals=phis, v_vals=thetas, surf_fn=sphere_pt,
                fill_opacity=0.76, edge_opacity=0.10, z_bias=0
            )

            # 3) Active trajectory + stereographic ray
            m = mode_t.get_value()
            if m < 0.5:
                r = float(r_t.get_value())
                ang = float(ang_t.get_value())
                x = r * R_SPHERE * math.cos(ang)
                y = r * R_SPHERE * math.sin(ang)
                z_plane_pt = np.array([x, y, Z_CENTER], dtype=float)
                p_sphere = stereo_to_sphere(x, y)

                # If tracing the equator (r ~ 1 and ang > 0.36), draw trail on equator
                if abs(r - 1.0) < 0.02 and ang > 0.38:
                    ts = np.linspace(0.35, ang, max(4, int((ang - 0.35) * 16)))
                    eq_trail = np.column_stack([R_SPHERE * np.cos(ts), R_SPHERE * np.sin(ts), np.full(len(ts), Z_CENTER)])
                    add_segmented_curve_3d(painter, cam, eq_trail, color=PALETTE["accent"], stroke_width=5.2, depth_offset=0.10, bias=3)
            else:
                # Straight line x = 0.72 * R_SPHERE, y from -2.8 to line_t
                lt = float(line_t.get_value())
                x0 = 0.72 * R_SPHERE
                ys = np.linspace(-2.8, lt, max(6, int((lt + 2.8) * 12)))
                plane_line = np.column_stack([np.full(len(ys), x0), ys * R_SPHERE * 0.65, np.full(len(ys), Z_CENTER)])
                sphere_curve = np.array([stereo_to_sphere(p[0], p[1]) for p in plane_line])
                add_segmented_curve_3d(painter, cam, plane_line, color=PALETTE["ink"], stroke_width=4.0, depth_offset=0.05, bias=2)
                add_segmented_curve_3d(painter, cam, sphere_curve, color=PALETTE["accent"], stroke_width=5.4, depth_offset=0.14, bias=4)
                z_plane_pt = plane_line[-1]
                p_sphere = sphere_curve[-1]

            # Stereographic ray from North Pole N through P(z) to z in C
            n2d, dn = cam.project(NORTH_POLE)
            p2d, dp = cam.project(p_sphere)
            z2d, dz = cam.project(z_plane_pt)

            # Determine outer endpoint of ray segment from N
            end_2d = z2d if np.linalg.norm(z_plane_pt - NORTH_POLE) >= np.linalg.norm(p_sphere - NORTH_POLE) else p2d
            ray = Line(n2d, end_2d, color=PALETTE["accent"], stroke_width=2.8, stroke_opacity=0.90)
            painter.add(max(dn, dp, dz) + 0.18, ray, bias=4)

            # North Pole N(∞) dot & label
            painter.add(dn + 0.25, Dot(n2d, radius=0.095, color=PALETTE["ink"]), bias=5)
            lbl_n = Text("N (∞)", font=FONT_SANS, weight=BOLD, font_size=22, color=PALETTE["ink"]).next_to(n2d, UP, buff=0.12)
            painter.add(dn + 0.26, lbl_n, bias=6)

            # Point z on C (charcoal) and P(z) on sphere (burnt-orange)
            painter.add(dz + 0.22, Dot(z2d, radius=0.095, color=PALETTE["ink"]), bias=5)
            painter.add(dp + 0.24, Dot(p2d, radius=0.105, color=PALETTE["accent"]), bias=5)

            return painter.sorted_mobjects()

        bind_clean_redraw(world, build_world)
        self.add(world)

        # Live 2-column telemetry
        readout = VGroup()

        def build_readout():
            m = mode_t.get_value()
            if m < 0.5:
                r = float(r_t.get_value())
                h = (r * r - 1.0) / (r * r + 1.0)
                left_str = "0.00" if r < 0.02 else (f"{r:.2f}" if r < 4.8 else "→ ∞")
                right_str = "−1.00 (Nam)" if h < -0.98 else ("0.00 (Xích đạo)" if abs(h) < 0.02 else (f"+{h:.2f}" if r < 4.8 else "+1.00 (Bắc)"))
                r_sz = 32 if len(right_str) > 6 else 42
            else:
                left_str = "đường thẳng"
                right_str = "vòng qua N"
                r_sz = 34
            return [
                make_metric_val(left_str, x=-2.05, color=PALETTE["ink"], font_size=36 if len(left_str) > 5 else 42),
                make_metric_val(right_str, x=2.05, color=PALETTE["accent"], font_size=r_sz),
            ]

        bind_clean_redraw(readout, build_readout)
        self.add(readout)

        cur_sub = make_subtitle("Nối cực Bắc N với mỗi điểm z trên mặt phẳng phức.")
        self.add(cur_sub)

        def swap_sub(new_text: str, run_time: float = 0.45) -> None:
            nonlocal cur_sub
            nxt = make_subtitle(new_text)
            self.play(FadeOut(cur_sub, run_time=run_time * 0.45), FadeIn(nxt, run_time=run_time * 0.55))
            cur_sub = nxt

        # Beat 1: r = 0 -> 1 (South Pole to Equator)
        self.wait(0.7)
        swap_sub("Gốc 0 nằm ở cực Nam; khi |z| tăng lên 1, điểm lên xích đạo.")
        self.play(r_t.animate.set_value(1.0), run_time=3.2, rate_func=smooth)
        self.wait(0.6)

        # Beat 2: Trace unit circle |z| = 1 around equator
        swap_sub("Đường tròn đơn vị |z| = 1 chính là đường xích đạo.")
        self.play(ang_t.animate.set_value(0.35 + 2.0 * math.pi), run_time=3.8, rate_func=smooth)

        # Beat 3: Push |z| -> infinity (climbs to North Pole N)
        swap_sub("Khi |z| tiến ra vô cực, ảnh trên cầu hội tụ về cực Bắc N.")
        self.play(r_t.animate.set_value(5.4), az_t.animate.set_value(-0.35), run_time=4.4, rate_func=smooth)
        self.wait(1.0)

        # Beat 4: Straight line in C maps to circle through North Pole
        swap_sub("Mọi đường thẳng trên ℂ trở thành đường tròn đi qua cực Bắc.")
        mode_t.set_value(1.0)
        line_t.set_value(-2.8)
        self.play(line_t.animate.set_value(2.8), az_t.animate.set_value(-0.85), run_time=5.4, rate_func=smooth)
        self.wait(1.0)

        # Beat 5: Closing formula
        formula_bg = RoundedRectangle(
            width=7.5, height=0.86, corner_radius=0.16,
            fill_color="#FFFFFF", fill_opacity=0.96,
            stroke_color=PALETTE["accent"], stroke_width=2.0,
        ).move_to([0.0, 4.10, 0.0])
        formula_txt = Text(
            "P(z) = (2x, 2y, |z|² − 1) / (|z|² + 1)   ·   ∞ ↔ N",
            font=FONT_SANS, weight=BOLD, font_size=23, color=PALETTE["ink"],
        ).move_to(formula_bg.get_center())
        self.play(FadeIn(formula_bg), FadeIn(formula_txt), run_time=0.6)
        self.wait(2.2)
