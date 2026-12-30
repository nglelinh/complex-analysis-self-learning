"""
Obsidian Reflective 3D Studio Engine for Complex Analysis Manim Reels (9:16, 1080x1920).

Design language (inspired by high-craft dark glass/ceramic 3D math reels):
  - Deep obsidian canvas (#0D0E12) with subtle perspective floor grid (#1E2433)
  - Soft mirror reflection pass under the floor plane z = 0
  - Translucent cobalt-to-steel-blue Lambert-shaded 3D mesh with crisp wireframe gridlines,
    bright cyan rim, and smooth gold-tipped ignition on high poles/spikes (#FACC15 -> #FEF08A)
  - Editorial serif captions (DejaVu Serif Bold) with inline gold/cyan accent highlights
  - Manim 0.22 Cairo ghost-free redraw + warm dark-ambient stereo WAV synthesizer
"""

from __future__ import annotations

import math
import os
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
    Dot,
    Line,
    Polygon,
    Text,
    VGroup,
    VMobject,
    config,
)

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 30
config.background_color = "#0D0E12"

FONT_SERIF = os.environ.get("REEL_SERIF_FONT", "DejaVu Serif")
FONT_SANS = os.environ.get("REEL_FONT", "Inter")

OBS = {
    "bg": "#0D0E12",
    "grid": "#1E2536",
    "ink": "#F3F4F6",
    "muted": "#9CA3AF",
    "gold": "#FACC15",
    "gold_hot": "#FEF08A",
    "cyan": "#38BDF8",
    "rim": "#7DD3FC",
    "wire": "#93C5FD",
    "red": "#F87171",
    "blue_dark": (38, 72, 130),
    "blue_light": (106, 162, 232),
    "gold_rgb": (250, 214, 72),
    "hot_rgb": (255, 245, 165),
}


def rgb_hex(rgb: Tuple[float, float, float]) -> str:
    r, g, b = (max(0, min(255, int(round(c)))) for c in rgb)
    return f"#{r:02X}{g:02X}{b:02X}"


def mix_rgb(c0: Tuple[int, int, int], c1: Tuple[int, int, int], t: float) -> Tuple[float, float, float]:
    t = max(0.0, min(1.0, float(t)))
    return (
        c0[0] + (c1[0] - c0[0]) * t,
        c0[1] + (c1[1] - c0[1]) * t,
        c0[2] + (c1[2] - c0[2]) * t,
    )


def clear_vgroup_no_ghost(group: VGroup) -> None:
    for sub in list(group.submobjects):
        for fam in sub.get_family():
            if hasattr(fam, "points"):
                fam.points = np.zeros((0, 3))
    group.remove(*list(group.submobjects))


def bind_clean_redraw(container: VGroup, builder: Callable[[], Iterable[VMobject]]) -> VGroup:
    def _upd(mob: VGroup) -> None:
        clear_vgroup_no_ghost(mob)
        items = builder()
        if items:
            mob.add(*items)

    container.add_updater(_upd)
    _upd(container)
    return container


class ObsidianCamera:
    """Orthographic 3D camera with subtle foreshortening and depth sorting."""

    def __init__(
        self,
        azimuth: float = -0.68,
        elevation: float = 0.42,
        scale: float = 1.65,
        origin_2d: Tuple[float, float] = (0.0, -0.35),
    ) -> None:
        self.azimuth = azimuth
        self.elevation = elevation
        self.scale = scale
        self.origin_2d = np.array([origin_2d[0], origin_2d[1], 0.0], dtype=float)
        self._update()

    def set_view(
        self,
        azimuth: float,
        elevation: float,
        scale: float | None = None,
        origin_2d: Tuple[float, float] | None = None,
    ) -> None:
        self.azimuth = azimuth
        self.elevation = elevation
        if scale is not None:
            self.scale = scale
        if origin_2d is not None:
            self.origin_2d = np.array([origin_2d[0], origin_2d[1], 0.0], dtype=float)
        self._update()

    def _update(self) -> None:
        ca, sa = math.cos(self.azimuth), math.sin(self.azimuth)
        ce, se = math.cos(self.elevation), math.sin(self.elevation)
        self.u = np.array([-sa, ca, 0.0], dtype=float)
        self.v = np.array([-ca * se, -sa * se, ce], dtype=float)
        self.w = np.array([ca * ce, sa * ce, se], dtype=float)

    def project(self, p: np.ndarray) -> Tuple[np.ndarray, float]:
        x2 = float(np.dot(p, self.u)) * self.scale + self.origin_2d[0]
        y2 = float(np.dot(p, self.v)) * self.scale + self.origin_2d[1]
        return np.array([x2, y2, 0.0], dtype=float), float(np.dot(p, self.w))

    def project_pts(self, pts: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        x2 = (pts @ self.u) * self.scale + self.origin_2d[0]
        y2 = (pts @ self.v) * self.scale + self.origin_2d[1]
        z_cam = pts @ self.w
        return np.column_stack([x2, y2, np.zeros(len(pts))]), z_cam


class Painter:
    def __init__(self) -> None:
        self._items: List[Tuple[float, int, VMobject]] = []

    def add(self, depth: float, mob: VMobject, bias: int = 0) -> None:
        self._items.append((float(depth), int(bias), mob))

    def sorted_mobjects(self) -> List[VMobject]:
        self._items.sort(key=lambda t: (t[0], t[1]))
        return [t[2] for t in self._items]


def add_reflective_floor_grid(
    painter: Painter,
    cam: ObsidianCamera,
    extent: float = 2.6,
    step: float = 0.52,
    z_floor: float = 0.0,
) -> None:
    """Draw a subtle dark perspective floor grid at z = z_floor."""
    vals = np.arange(-extent, extent + 1e-6, step)
    for v in vals:
        a1, _ = cam.project(np.array([-extent, float(v), z_floor]))
        b1, _ = cam.project(np.array([extent, float(v), z_floor]))
        a2, _ = cam.project(np.array([float(v), -extent, z_floor]))
        b2, _ = cam.project(np.array([float(v), extent, z_floor]))
        painter.add(-90.0, Line(a1, b1, color=OBS["grid"], stroke_width=1.2, stroke_opacity=0.55), bias=-5)
        painter.add(-90.0, Line(a2, b2, color=OBS["grid"], stroke_width=1.2, stroke_opacity=0.55), bias=-5)


def add_obsidian_mesh(
    painter: Painter,
    cam: ObsidianCamera,
    u_vals: np.ndarray,
    v_vals: np.ndarray,
    surf_fn: Callable[[float, float], np.ndarray],
    spike_threshold: float = 1.45,
    spike_max: float = 3.6,
    fill_opacity: float = 0.88,
    wire_opacity: float = 0.24,
    reflect: bool = True,
    rim_color: str = OBS["rim"],
) -> None:
    """Render a cobalt-blue glass/ceramic 3D surface with wireframe, gold-tipped spikes, and mirror reflection."""
    ldir = np.array([0.38, -0.52, 0.76], dtype=float)
    ldir /= np.linalg.norm(ldir)

    nu, nv = len(u_vals), len(v_vals)
    grid = np.zeros((nu, nv, 3), dtype=float)
    for i, u in enumerate(u_vals):
        for j, v in enumerate(v_vals):
            grid[i, j] = surf_fn(float(u), float(v))

    # Optional faint mirror reflection below z = 0
    if reflect:
        r_grid = grid.copy()
        r_grid[:, :, 2] = -0.55 * np.clip(r_grid[:, :, 2], 0.0, 2.2)
        for i in range(0, nu - 1, 2):
            i2 = min(nu - 1, i + 2)
            for j in range(0, nv - 1, 2):
                j2 = min(nv - 1, j + 2)
                q00, _ = cam.project(r_grid[i, j])
                q10, _ = cam.project(r_grid[i2, j])
                q11, _ = cam.project(r_grid[i2, j2])
                q01, _ = cam.project(r_grid[i, j2])
                poly = Polygon(
                    q00, q10, q11, q01,
                    fill_color="#2A4678",
                    fill_opacity=0.11,
                    stroke_width=0.0,
                )
                painter.add(-50.0, poly, bias=-3)

    # Main depth-sorted shaded mesh
    for i in range(nu - 1):
        for j in range(nv - 1):
            p00 = grid[i, j]
            p10 = grid[i + 1, j]
            p11 = grid[i + 1, j + 1]
            p01 = grid[i, j + 1]

            n = np.cross(p10 - p00, p01 - p00)
            nn = np.linalg.norm(n)
            if nn < 1e-9:
                continue
            n /= nn
            ndotl = abs(float(np.dot(n, ldir)))
            shade = 0.25 + 0.72 * ndotl
            base_rgb = mix_rgb(OBS["blue_dark"], OBS["blue_light"], shade)

            # Gold ignition on tall pole spires
            z_mid = 0.25 * (p00[2] + p10[2] + p11[2] + p01[2])
            if z_mid > spike_threshold:
                t_gold = min(1.0, (z_mid - spike_threshold) / max(0.3, spike_max - spike_threshold))
                if t_gold < 0.65:
                    col = rgb_hex(mix_rgb(base_rgb, OBS["gold_rgb"], t_gold / 0.65))
                else:
                    col = rgb_hex(mix_rgb(OBS["gold_rgb"], OBS["hot_rgb"], (t_gold - 0.65) / 0.35))
                w_col = OBS["gold_hot"]
                w_op = wire_opacity * 0.6
            else:
                col = rgb_hex(base_rgb)
                w_col = OBS["wire"]
                w_op = wire_opacity

            q00, d00 = cam.project(p00)
            q10, d10 = cam.project(p10)
            q11, d11 = cam.project(p11)
            q01, d01 = cam.project(p01)
            depth = 0.25 * (d00 + d10 + d11 + d01)

            poly = Polygon(
                q00, q10, q11, q01,
                fill_color=col,
                fill_opacity=fill_opacity,
                stroke_color=w_col,
                stroke_width=0.75,
                stroke_opacity=w_op,
            )
            painter.add(depth, poly, bias=0)

    # Bright rim outline along the outer boundary u = u_vals[-1]
    rim_pts = grid[-1, :, :]
    p2d, depths = cam.project_pts(rim_pts)
    for j in range(nv - 1):
        seg = Line(p2d[j], p2d[j + 1], color=rim_color, stroke_width=2.2, stroke_opacity=0.88)
        painter.add(0.5 * (float(depths[j]) + float(depths[j + 1])) + 0.08, seg, bias=2)


def add_gold_pearl(painter: Painter, cam: ObsidianCamera, pt_3d: np.ndarray, radius: float = 0.085) -> None:
    p2d, d = cam.project(pt_3d)
    halo = Circle(radius=radius * 1.9, fill_color=OBS["gold"], fill_opacity=0.28, stroke_width=0).move_to(p2d)
    core = Dot(p2d, radius=radius, color=OBS["gold_hot"])
    painter.add(d + 0.18, halo, bias=4)
    painter.add(d + 0.20, core, bias=5)


def add_curve_3d(
    painter: Painter,
    cam: ObsidianCamera,
    pts_3d: np.ndarray,
    color: str = OBS["cyan"],
    stroke_width: float = 3.2,
    depth_offset: float = 0.12,
    opacity: float = 0.95,
) -> None:
    if len(pts_3d) < 2:
        return
    p2d, depths = cam.project_pts(pts_3d)
    for k in range(len(pts_3d) - 1):
        seg = Line(p2d[k], p2d[k + 1], color=color, stroke_width=stroke_width, stroke_opacity=opacity)
        painter.add(0.5 * (float(depths[k]) + float(depths[k + 1])) + depth_offset, seg, bias=3)


def make_serif_caption(segments: List[Tuple[str, str]], y: float = -4.95, font_size: int = 32) -> VGroup:
    """Build a centered horizontal serif caption with per-segment color highlights."""
    grp = VGroup()
    for txt, col in segments:
        t = Text(txt, font=FONT_SERIF, weight=BOLD, font_size=font_size, color=col)
        grp.add(t)
    grp.arrange(RIGHT, buff=0.16, aligned_edge=DOWN)
    grp.move_to([0.0, y, 0.0])
    if grp.width > 8.1:
        grp.scale_to_fit_width(8.1)
    return grp


def make_math_tag(text: str, y: float = -3.65, color: str = OBS["ink"], font_size: int = 26) -> Text:
    t = Text(text, font=FONT_SERIF, font_size=font_size, color=color).move_to([0.0, y, 0.0])
    if t.width > 8.0:
        t.scale_to_fit_width(8.0)
    return t


def synthesize_dark_ambient_wav(wav_path: str, duration_sec: float, sr: int = 44100) -> None:
    """Synthesize a deep, atmospheric dark-studio stereo ambient pad (D minor 9 -> Bb maj7 -> Gm9 -> A7sus4)."""
    n = int(duration_sec * sr)
    t = np.linspace(0.0, duration_sec, n, endpoint=False)
    chords = [
        [146.83, 220.00, 261.63, 329.63, 349.23],  # Dm9
        [116.54, 174.61, 220.00, 293.66, 349.23],  # Bbmaj7
        [196.00, 233.08, 293.66, 349.23, 440.00],  # Gm9
        [110.00, 164.81, 220.00, 293.66, 329.63],  # A7sus4
    ]
    seg = max(4.5, duration_sec / 4.0)
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)

    for idx, freqs in enumerate(chords):
        t0 = idx * seg
        t1 = min(duration_sec, (idx + 1) * seg)
        if t0 >= duration_sec:
            break
        mask = (t >= t0) & (t < t1)
        lt = t[mask] - t0
        env = np.minimum(1.0, lt / 1.1) * np.minimum(1.0, np.maximum(0.0, (t1 - t[mask]) / 1.2))
        sl = np.zeros_like(lt)
        sr_s = np.zeros_like(lt)
        for k, f in enumerate(freqs):
            det = 1.0 + (0.002 if k % 2 == 0 else -0.002)
            w = 0.24 / (1.0 + 0.28 * k)
            sl += w * np.sin(2.0 * math.pi * f * lt)
            sr_s += w * np.sin(2.0 * math.pi * f * det * lt + 0.4)
        left[mask] += env * sl
        right[mask] += env * sr_s

    fade = np.minimum(1.0, t / 1.4) * np.minimum(1.0, np.maximum(0.0, (duration_sec - t) / 2.0))
    left *= fade
    right *= fade
    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-6)
    gain = 0.16 / peak
    pcm_l = np.clip(left * gain * 32767.0, -32767, 32767).astype(np.int16)
    pcm_r = np.clip(right * gain * 32767.0, -32767, 32767).astype(np.int16)
    inter = np.empty(2 * n, dtype=np.int16)
    inter[0::2] = pcm_l
    inter[1::2] = pcm_r

    with wave.open(wav_path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(inter.tobytes())
