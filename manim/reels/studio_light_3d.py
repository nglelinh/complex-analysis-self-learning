"""
Editorial Light-Studio 3D Engine for Complex Analysis Manim Reels (9:16, 1080x1920).

Design language:
  - Crisp white outer editorial frame (#FFFFFF) + warm stone-gray studio stage (#F2F2EF)
  - Bold clean Inter title + 1-line dynamic beat subtitle at top
  - True painter's-algorithm depth-sorted 3D shaded surfaces (Lambert directional lighting,
    translucent periwinkle-blue ramp, soft cast shadow on the base C-plane disk)
  - Synchronized base C-plane curve (charcoal) + lifted 3D curve (burnt-orange #D9531E)
    connected by a vertical burnt-orange plumb line
  - Bottom 2-column live tabular readout strip (charcoal left, burnt-orange right)
  - Manim 0.22 Cairo ghost-free redraw helper (clears old child points before removal)
"""

from __future__ import annotations

import math
import os
import struct
import wave
from typing import Callable, Iterable, List, Tuple

import numpy as np
from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Circle,
    DashedLine,
    Dot,
    Line,
    Polygon,
    RoundedRectangle,
    Scene,
    Text,
    VGroup,
    VMobject,
    config,
)

# 9:16 vertical HD studio config
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 30
config.background_color = "#FFFFFF"

FONT_SANS = os.environ.get("REEL_FONT", "Inter")

# Editorial Light-Studio Palette
PALETTE = {
    "page_bg": "#FFFFFF",
    "stage_bg": "#F2F2EF",
    "stage_border": "#E5E5E0",
    "disk_fill": "#FFFFFF",
    "disk_stroke": "#9CA3AF",
    "shadow": "#D8D8D2",
    "ink": "#111827",
    "muted": "#6B7280",
    "subtitle": "#4B5563",
    "pillar": "#1F2937",
    "accent": "#D9531E",       # burnt orange (lifted curve, plumb line, right metric)
    "accent_soft": "#F3A382",
    "start_dot": "#2563EB",
    "surf_light": (214, 228, 250),  # pale ice-periwinkle
    "surf_dark": (96, 136, 208),    # deep periwinkle blue
}


def rgb_to_hex(rgb: Tuple[float, float, float]) -> str:
    r, g, b = (max(0, min(255, int(round(c)))) for c in rgb)
    return f"#{r:02X}{g:02X}{b:02X}"


def lerp_rgb(c0: Tuple[int, int, int], c1: Tuple[int, int, int], t: float) -> str:
    t = max(0.0, min(1.0, float(t)))
    return rgb_to_hex((
        c0[0] + (c1[0] - c0[0]) * t,
        c0[1] + (c1[1] - c0[1]) * t,
        c0[2] + (c1[2] - c0[2]) * t,
    ))


def clear_vgroup_no_ghost(group: VGroup) -> None:
    """Manim 0.22 Cairo-safe clear: zero all descendant points before removing."""
    for sub in list(group.submobjects):
        for fam in sub.get_family():
            if hasattr(fam, "points"):
                fam.points = np.zeros((0, 3))
    group.remove(*list(group.submobjects))


def bind_clean_redraw(container: VGroup, builder: Callable[[], Iterable[VMobject]]) -> VGroup:
    """Attach a ghost-free updater to `container` that rebuilds its children each frame."""
    def _upd(mob: VGroup) -> None:
        clear_vgroup_no_ghost(mob)
        items = builder()
        if items:
            mob.add(*items)

    container.add_updater(_upd)
    _upd(container)
    return container


class Studio3DCamera:
    """Orthographic 3D-to-2D projector with camera depth for painter's-algorithm sorting."""

    def __init__(
        self,
        azimuth: float = -0.62,
        elevation: float = 0.44,
        scale: float = 1.55,
        origin_2d: Tuple[float, float] = (0.0, -1.85),
    ) -> None:
        self.azimuth = azimuth
        self.elevation = elevation
        self.scale = scale
        self.origin_2d = np.array([origin_2d[0], origin_2d[1], 0.0], dtype=float)
        self._update_basis()

    def set_view(self, azimuth: float, elevation: float, scale: float | None = None) -> None:
        self.azimuth = azimuth
        self.elevation = elevation
        if scale is not None:
            self.scale = scale
        self._update_basis()

    def _update_basis(self) -> None:
        ca, sa = math.cos(self.azimuth), math.sin(self.azimuth)
        ce, se = math.cos(self.elevation), math.sin(self.elevation)
        # Camera basis: right (u), screen-up (v), view-direction toward viewer (w)
        self.u = np.array([-sa, ca, 0.0], dtype=float)
        self.v = np.array([-ca * se, -sa * se, ce], dtype=float)
        self.w = np.array([ca * ce, sa * ce, se], dtype=float)

    def project(self, p: np.ndarray) -> Tuple[np.ndarray, float]:
        """Return (2D screen point as 3-vector [x, y, 0], depth along camera w)."""
        x2 = float(np.dot(p, self.u)) * self.scale + self.origin_2d[0]
        y2 = float(np.dot(p, self.v)) * self.scale + self.origin_2d[1]
        depth = float(np.dot(p, self.w))
        return np.array([x2, y2, 0.0], dtype=float), depth

    def project_pts(self, pts: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        x2 = (pts @ self.u) * self.scale + self.origin_2d[0]
        y2 = (pts @ self.v) * self.scale + self.origin_2d[1]
        z_cam = pts @ self.w
        out = np.column_stack([x2, y2, np.zeros(len(pts))])
        return out, z_cam


class PainterList:
    """Collects (depth, layer_bias, mobject) primitives and outputs them sorted back-to-front."""

    def __init__(self) -> None:
        self._items: List[Tuple[float, int, VMobject]] = []

    def add(self, depth: float, mob: VMobject, bias: int = 0) -> None:
        self._items.append((float(depth), int(bias), mob))

    def sorted_mobjects(self) -> List[VMobject]:
        self._items.sort(key=lambda t: (t[0], t[1]))
        return [t[2] for t in self._items]


def add_shaded_surface(
    painter: PainterList,
    cam: Studio3DCamera,
    u_vals: np.ndarray,
    v_vals: np.ndarray,
    surf_fn: Callable[[float, float], np.ndarray],
    light_dir: np.ndarray = np.array([0.45, -0.55, 0.70]),
    c_dark: Tuple[int, int, int] = PALETTE["surf_dark"],
    c_light: Tuple[int, int, int] = PALETTE["surf_light"],
    fill_opacity: float = 0.88,
    edge_opacity: float = 0.16,
    z_bias: int = 0,
) -> None:
    """Sample a parametric surface and enqueue Lambert-shaded quads into `painter`."""
    ldir = light_dir / (np.linalg.norm(light_dir) + 1e-12)
    nu, nv = len(u_vals), len(v_vals)
    grid = np.zeros((nu, nv, 3), dtype=float)
    for i, u in enumerate(u_vals):
        for j, v in enumerate(v_vals):
            grid[i, j] = surf_fn(float(u), float(v))

    for i in range(nu - 1):
        for j in range(nv - 1):
            p00 = grid[i, j]
            p10 = grid[i + 1, j]
            p11 = grid[i + 1, j + 1]
            p01 = grid[i, j + 1]

            e1 = p10 - p00
            e2 = p01 - p00
            n = np.cross(e1, e2)
            n_norm = np.linalg.norm(n)
            if n_norm < 1e-9:
                continue
            n = n / n_norm
            # Two-sided soft Lambert lighting
            ndotl = abs(float(np.dot(n, ldir)))
            # Subtle height tint so upper sheets read slightly richer blue
            z_mid = 0.25 * (p00[2] + p10[2] + p11[2] + p01[2])
            shade = 0.22 + 0.68 * ndotl - 0.05 * max(0.0, min(3.5, z_mid))
            color_hex = lerp_rgb(c_dark, c_light, shade)

            q00, d00 = cam.project(p00)
            q10, d10 = cam.project(p10)
            q11, d11 = cam.project(p11)
            q01, d01 = cam.project(p01)
            depth = 0.25 * (d00 + d10 + d11 + d01)

            poly = Polygon(
                q00, q10, q11, q01,
                fill_color=color_hex,
                fill_opacity=fill_opacity,
                stroke_color=color_hex,
                stroke_width=0.6 if edge_opacity > 0 else 0.0,
                stroke_opacity=edge_opacity,
            )
            painter.add(depth, poly, bias=z_bias)


def add_segmented_pillar(
    painter: PainterList,
    cam: Studio3DCamera,
    x: float,
    y: float,
    z0: float,
    z1: float,
    n_seg: int = 24,
    color: str = PALETTE["pillar"],
    stroke_width: float = 5.5,
) -> None:
    """Draw a vertical axis pillar as small segments so helicoid sheets occlude it naturally."""
    zs = np.linspace(z0, z1, n_seg + 1)
    for k in range(n_seg):
        a = np.array([x, y, float(zs[k])])
        b = np.array([x, y, float(zs[k + 1])])
        pa, da = cam.project(a)
        pb, db = cam.project(b)
        seg = Line(pa, pb, color=color, stroke_width=stroke_width)
        painter.add(0.5 * (da + db), seg, bias=1)


def add_segmented_curve_3d(
    painter: PainterList,
    cam: Studio3DCamera,
    pts_3d: np.ndarray,
    color: str = PALETTE["accent"],
    stroke_width: float = 5.0,
    depth_offset: float = 0.06,
    bias: int = 2,
) -> None:
    """Draw a 3D curve as depth-sorted segments slightly lifted toward the camera."""
    if len(pts_3d) < 2:
        return
    p2d, depths = cam.project_pts(pts_3d)
    for k in range(len(pts_3d) - 1):
        seg = Line(p2d[k], p2d[k + 1], color=color, stroke_width=stroke_width)
        d = 0.5 * (float(depths[k]) + float(depths[k + 1])) + depth_offset
        painter.add(d, seg, bias=bias)


def build_base_disk(
    cam: Studio3DCamera,
    radius: float = 1.65,
    z_plane: float = 0.0,
    n_pts: int = 72,
) -> VGroup:
    """Crisp white base C-plane disk with thin gray border and soft cast shadow."""
    angles = np.linspace(0.0, 2.0 * math.pi, n_pts, endpoint=False)
    pts = np.column_stack([radius * np.cos(angles), radius * np.sin(angles), np.full(n_pts, z_plane)])
    p2d, _ = cam.project_pts(pts)
    disk = Polygon(
        *p2d,
        fill_color=PALETTE["disk_fill"],
        fill_opacity=1.0,
        stroke_color=PALETTE["disk_stroke"],
        stroke_width=1.8,
    )
    # Soft cast shadow ellipse slightly offset on the base disk
    s_angles = np.linspace(0.0, 2.0 * math.pi, 48, endpoint=False)
    s_pts = np.column_stack([
        0.18 + 0.92 * np.cos(s_angles),
        -0.12 + 0.92 * np.sin(s_angles),
        np.full(48, z_plane),
    ])
    sp2d, _ = cam.project_pts(s_pts)
    shadow = Polygon(*sp2d, fill_color=PALETTE["shadow"], fill_opacity=0.55, stroke_width=0)
    return VGroup(disk, shadow)


def make_studio_chrome(title_text: str, left_label: str, right_label: str) -> dict:
    """Create the fixed editorial white frame, warm-gray studio card, title, and metric labels."""
    stage = RoundedRectangle(
        width=8.1,
        height=9.2,
        corner_radius=0.22,
        fill_color=PALETTE["stage_bg"],
        fill_opacity=1.0,
        stroke_color=PALETTE["stage_border"],
        stroke_width=1.5,
    ).move_to([0.0, 0.25, 0.0])

    title = Text(
        title_text,
        font=FONT_SANS,
        weight=BOLD,
        font_size=40,
        color=PALETTE["ink"],
    ).move_to([0.0, 6.45, 0.0])
    if title.width > 8.1:
        title.scale_to_fit_width(8.1)

    lbl_left = Text(
        left_label,
        font=FONT_SANS,
        font_size=22,
        color=PALETTE["muted"],
    ).move_to([-2.05, -5.25, 0.0])

    lbl_right = Text(
        right_label,
        font=FONT_SANS,
        font_size=22,
        color=PALETTE["muted"],
    ).move_to([2.05, -5.25, 0.0])

    return {
        "stage": stage,
        "title": title,
        "lbl_left": lbl_left,
        "lbl_right": lbl_right,
    }


def make_subtitle(text: str) -> Text:
    sub = Text(
        text,
        font=FONT_SANS,
        font_size=26,
        color=PALETTE["subtitle"],
    ).move_to([0.0, 5.55, 0.0])
    if sub.width > 8.2:
        sub.scale_to_fit_width(8.2)
    return sub


def make_metric_val(text: str, x: float, color: str, font_size: int = 44) -> Text:
    t = Text(
        text,
        font=FONT_SANS,
        weight=BOLD,
        font_size=font_size,
        color=color,
    ).move_to([x, -6.05, 0.0])
    if t.width > 3.7:
        t.scale_to_fit_width(3.7)
    return t


def synthesize_ambient_wav(wav_path: str, duration_sec: float, sr: int = 44100) -> None:
    """Synthesize a calm, airy editorial piano-pad stereo WAV bed (no external files needed)."""
    n = int(duration_sec * sr)
    t = np.linspace(0.0, duration_sec, n, endpoint=False)
    # Gentle Cmaj9 -> Am9 -> Fmaj7 -> G6 progression
    chords = [
        [261.63, 329.63, 392.00, 493.88, 587.33],
        [220.00, 261.63, 329.63, 392.00, 493.88],
        [174.61, 220.00, 261.63, 329.63, 392.00],
        [196.00, 246.94, 293.66, 329.63, 440.00],
    ]
    seg = max(4.0, duration_sec / 4.0)
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)

    for idx, freqs in enumerate(chords):
        t0 = idx * seg
        t1 = min(duration_sec, (idx + 1) * seg)
        if t0 >= duration_sec:
            break
        mask = (t >= t0) & (t < t1)
        lt = t[mask] - t0
        env = np.minimum(1.0, lt / 0.8) * np.minimum(1.0, np.maximum(0.0, (t1 - t[mask]) / 1.0))
        sig_l = np.zeros_like(lt)
        sig_r = np.zeros_like(lt)
        for k, f in enumerate(freqs):
            detune = 1.0 + (0.0018 if k % 2 == 0 else -0.0018)
            w = 0.22 / (1.0 + 0.25 * k)
            sig_l += w * np.sin(2.0 * math.pi * f * lt) + 0.06 * w * np.sin(4.0 * math.pi * f * lt)
            sig_r += w * np.sin(2.0 * math.pi * f * detune * lt + 0.35)
        left[mask] += env * sig_l
        right[mask] += env * sig_r

    # Global fade in/out and gentle level (-16 dBFS)
    fade = np.minimum(1.0, t / 1.2) * np.minimum(1.0, np.maximum(0.0, (duration_sec - t) / 1.8))
    left *= fade
    right *= fade
    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-6)
    gain = 0.16 / peak
    pcm_l = np.clip(left * gain * 32767.0, -32767, 32767).astype(np.int16)
    pcm_r = np.clip(right * gain * 32767.0, -32767, 32767).astype(np.int16)
    interleaved = np.empty(2 * n, dtype=np.int16)
    interleaved[0::2] = pcm_l
    interleaved[1::2] = pcm_r

    with wave.open(wav_path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(interleaved.tobytes())
