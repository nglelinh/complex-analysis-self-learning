"""Reel dọc 1080x1920: Định lý thặng dư nhìn bằng 3D.

Phong cách theo một reel tham khảo: nền đen, bảng navy viền cyan, ô "Mặt phẳng z", chồng công thức có dòng
đang xét được tô (vạch vàng, xong thì xanh lá), huy hiệu kết quả xanh lá, mặt lưới xanh lam đến cyan bán
trong suốt có viền sáng, đường tròn vàng dưới đáy, đường nâng màu hồng với chấm sáng, cực điểm đỏ, đoạn nhảy
"+2π" nét đứt, camera xoay chậm, không cắt cảnh trong một phần.

3D chiếu tay (không dùng ThreeDScene, Cairo không sắp lớp được). Mặt lưới = Im F với F là nguyên hàm (đa trị)
của f, nên độ cao chênh lệch sau một vòng = Im ∮ f dz.
Chữ và công thức nằm ở lớp phủ cố định phía trên (khung 2D không đổi, z_index cao).

Render từng phần song song: manim -qh --disable_caching residue_3d.py P1 ... P7, rồi ghép bằng make_residue_3d.py.
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import *          # cấu hình khung 9x16, 1080x1920
from fx_glow import glow_dot
from vo_scripts_residue_3d import BEATS

config.background_color = "#000000"
config.frame_rate = int(os.environ.get("REEL_FPS", "30"))
if os.environ.get("REEL_TEST"):
    config.pixel_width = 540
    config.pixel_height = 960

FONT = os.environ.get("REEL_FONT", "Liberation Sans")
SERIF = "Liberation Serif"
CYAN = "#7fd8ff"; NAVY = "#0a1828"; NAVY2 = "#12304c"
YEL = "#ffe14d"; MAG = "#ff3fa4"; PRED = "#ff4d5a"; GRN = "#3ddc97"; LIL = "#d6a6ff"; GRAY = "#8a93a3"
NEAR = np.array(color_to_rgb("#b4ecff")); FAR = np.array(color_to_rgb("#1c4c96"))

EL = 0.50          # góc camera so với mặt ngang (rad)
SC = 1.45          # đơn vị thế giới -> đơn vị màn hình
CY = -1.55         # tâm khung 3D trên màn hình
ROT = 0.045        # tốc độ xoay camera (rad/s)

DUR_FILE = os.path.join(HERE, "vo_durations_residue_3d.json")
VO_DUR = json.load(open(DUR_FILE)) if os.path.exists(DUR_FILE) else {}


def beat_len(part, k):
    key = f"{part}_{k}"
    if key in VO_DUR:
        return VO_DUR[key] + 0.8
    return len(BEATS[part][k].split()) / 2.7 + 0.8


def P(x, y, h, phi):
    x = np.asarray(x, float); y = np.asarray(y, float); h = np.asarray(h, float) + 0 * x
    c, s = np.cos(phi), np.sin(phi)
    xr = x * c - y * s
    yr = x * s + y * c
    X = xr * SC
    Y = CY + (h * np.cos(EL) + yr * np.sin(EL)) * SC
    d = yr * np.cos(EL) - h * np.sin(EL)
    return np.stack([X, Y, np.zeros_like(X)], -1), d


def depth_col(d, alpha):
    t = float(np.clip((d + 1.8) / 3.6, 0, 1))
    return rgb_to_color(NEAR * (1 - t) + FAR * t), alpha * (0.8 - 0.45 * t)


class Pool(VGroup):
    """Số VMobject cố định, mỗi khung chỉ đặt lại điểm (tránh lỗi 'ghost' và họ mobject phình to)."""
    def __init__(self, n):
        super().__init__(*[VMobject(stroke_width=0) for _ in range(n)])
        for m in self.submobjects:
            m.set_points_as_corners([ORIGIN, ORIGIN + 1e-4 * RIGHT]); m.set_stroke(opacity=0); m._u = False
        self.k = 0

    def begin(self):
        self.k = 0

    def line(self, pts, color, width, opacity):
        if self.k >= len(self.submobjects) or len(pts) < 2 or opacity <= 0.003:
            return
        m = self.submobjects[self.k]; self.k += 1
        m.set_points_as_corners(pts)
        m.set_stroke(color=color, width=width, opacity=min(opacity, 1.0))
        m._u = True

    def end(self):
        for m in self.submobjects[self.k:]:
            if m._u:
                m.set_points_as_corners([ORIGIN, ORIGIN + 1e-4 * RIGHT]); m.set_stroke(opacity=0); m._u = False


def split_jumps(h, thr):
    idx = np.where(np.abs(np.diff(h)) > thr)[0]
    out, a = [], 0
    for i in idx:
        out.append((a, i + 1)); a = i + 1
    out.append((a, len(h)))
    return [(a, b) for a, b in out if b - a >= 2]


def depth_line(pool, pts, d, alpha, width=1.25, chunk=9):
    n = len(pts)
    for i in range(0, n - 1, chunk):
        j = min(i + chunk, n - 1)
        col, op = depth_col(d[i:j + 1].mean(), alpha)
        pool.line(pts[i:j + 1], col, width, op)


def glow_line(pool, pts, color, alpha, w=1.8, halo=0.14):
    pool.line(pts, color, w * 4.5, halo * alpha)
    pool.line(pts, color, w * 2.2, 0.25 * alpha)
    pool.line(pts, color, w, 0.95 * alpha)


def polar_surface(pool, Hf, phi, alpha, r0, R, th0, th1, nr=11, rad_per_turn=40, ppt=120, hmax=3.0, cut=False):
    turns = (th1 - th0) / TAU
    nth = max(int(ppt * turns), 24)
    th = np.linspace(th0, th1, nth)
    for r in np.linspace(r0, R, nr)[1:-1]:
        h = np.clip(Hf(r, th), -hmax, hmax)
        pts, d = P(r * np.cos(th), r * np.sin(th), h, phi)
        depth_line(pool, pts, d, alpha)
    nrad = max(int(rad_per_turn * turns), 4)
    rr = np.linspace(r0, R, 24)
    angles = np.linspace(th0, th1, nrad + 1)
    if not cut:
        angles = angles[:-1]
    for a in angles:
        h = np.clip(Hf(rr, a + 0 * rr), -hmax, hmax)
        pts, d = P(rr * np.cos(a), rr * np.sin(a), h, phi)
        depth_line(pool, pts, d, alpha, chunk=12)
    for r in (r0, R):
        h = np.clip(Hf(r, th), -hmax, hmax)
        pts, _ = P(r * np.cos(th), r * np.sin(th), h, phi)
        glow_line(pool, pts, CYAN, alpha, w=1.5)
    if cut:
        for a in (th0, th1):
            h = np.clip(Hf(rr, a + 0 * rr), -hmax, hmax)
            pts, _ = P(rr * np.cos(a), rr * np.sin(a), h, phi)
            glow_line(pool, pts, CYAN, alpha, w=1.5)


def rect_surface(pool, Hf, phi, alpha, xs=(-1.9, 1.9), ys=(-1.45, 1.45), n=15, m=110, thr=0.35):
    for k, y0 in enumerate(np.linspace(*ys, n)):
        x = np.linspace(*xs, m); y = np.full(m, y0); h = Hf(x, y)
        pts, d = P(x, y, h, phi)
        for a, b in split_jumps(h, thr):
            if k in (0, n - 1):
                glow_line(pool, pts[a:b], CYAN, alpha, w=1.5)
            else:
                depth_line(pool, pts[a:b], d[a:b], alpha)
    for k, x0 in enumerate(np.linspace(*xs, n + 4)):
        y = np.linspace(*ys, m); x = np.full(m, x0); h = Hf(x, y)
        pts, d = P(x, y, h, phi)
        for a, b in split_jumps(h, thr):
            if k in (0, n + 3):
                glow_line(pool, pts[a:b], CYAN, alpha, w=1.5)
            else:
                depth_line(pool, pts[a:b], d[a:b], alpha)


def mt(s, size=26, color=WHITE, font=None):
    return MarkupText(s, font=font or FONT, font_size=size, color=color)


def fitw(m, w):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


# Ô "Mặt phẳng z" và bảng công thức
IC = np.array([-2.72, 4.45, 0]); IS = 0.66; INSET_W = 2.95
FC = np.array([1.58, 4.45, 0]); FORM_W = 5.15; PANEL_H = 2.95
BADGE_Y = -5.75


def to_inset(z):
    z = np.asarray(z, complex)
    return np.stack([IC[0] + IS * z.real, IC[1] + IS * z.imag, 0 * z.real], -1)


class Base(Scene):
    PART = "P1"
    N_POOL = 900
    SCALE = 1.85
    CEN = -1.4

    # ---------- dựng khung cố định ----------
    def overlay(self):
        title = Text("Định lý thặng dư", font=SERIF, font_size=46, color="#9fe4ff").move_to([0, 7.25, 0])
        ln = Line([-3.9, 6.78, 0], [3.9, 6.78, 0], stroke_width=1.6, color="#3aa0d8")
        dot = Dot([0, 6.78, 0], radius=0.05, color="#4fc3f7")
        p1 = RoundedRectangle(width=INSET_W, height=PANEL_H, corner_radius=0.16).move_to(IC)
        p2 = RoundedRectangle(width=FORM_W, height=PANEL_H, corner_radius=0.16).move_to(FC)
        for p in (p1, p2):
            p.set_fill(NAVY, 0.92).set_stroke("#3aa0d8", 1.6, 0.9)
        lab = Text("Mặt phẳng z", font=FONT, font_size=15, color="#cfd8e6").move_to(
            p1.get_corner(UL) + np.array([0.66, -0.2, 0]))
        ax = VGroup(
            Arrow(IC + LEFT * 1.3, IC + RIGHT * 1.33, buff=0, stroke_width=1.3, tip_length=0.1, color=GRAY),
            Arrow(IC + DOWN * 1.3, IC + UP * 1.28, buff=0, stroke_width=1.3, tip_length=0.1, color=GRAY))
        re = Text("Re", font=FONT, font_size=14, color=GRAY).move_to(IC + np.array([1.22, 0.16, 0]))
        im = Text("Im", font=FONT, font_size=14, color=GRAY).move_to(IC + np.array([0.3, 1.18, 0]))
        g = VGroup(title, ln, dot, p1, p2, lab, ax, re, im)
        g.set_z_index(10)
        self.add(g)
        self.panel_box = p2

    # ---------- trạng thái thế giới ----------
    def construct(self):
        global SC, CY
        SC, CY = self.SCALE, self.CEN
        self.clk = 0.0
        self.phi0 = 0.35
        self.alpha = ValueTracker(0.0)       # độ đục mặt lưới
        self.pa = ValueTracker(0.0)          # độ đục đường đi
        self.prog = ValueTracker(0.0)        # tiến độ trên đường đi (0..1)
        self.jump = ValueTracker(0.0)        # đoạn nhảy nét đứt (0..1)
        self.surf = lambda pool, phi, a: None
        self.cz = None                       # mẫu điểm của đường đi (số phức)
        self.lift = None                     # hàm độ cao trên đường đi
        self.poles = []
        self.marks = []
        self.overlay()
        self.lines = VGroup(); self.hlbox = None; self.badge_m = None; self.sub_m = None; self.inset_m = VGroup()
        self.pool = Pool(self.N_POOL)
        self.fdot = glow_dot(color=YEL, radius=0.04, halo=0.14, core_color=WHITE)
        self.ldot = glow_dot(color=MAG, radius=0.05, halo=0.24, core_color=WHITE)
        self.idot = glow_dot(color=YEL, radius=0.035, halo=0.1, core_color=WHITE)
        self.pdots = [glow_dot(color=PRED, radius=0.08, halo=0.26, core_color="#ffb3b8", peak=0.7) for _ in range(2)]
        self.jlab = mt("+2π", 22, GRN)
        self.jbox = SurroundingRectangle(self.jlab, buff=0.08, corner_radius=0.06, color=GRN, stroke_width=1.4)
        self.jbox.set_fill("#06231a", 0.85)
        self.jgrp = VGroup(self.jbox, self.jlab)
        self.ctr_lab = None
        self.iline = VMobject().set_points_as_corners([IC, IC + 1e-4 * RIGHT]).set_stroke(YEL, 3.2, 0)
        self.iline.set_z_index(12); self.idot.set_z_index(13)
        self.world = VGroup(self.pool, *self.pdots, self.fdot, self.ldot, self.jgrp, self.iline, self.idot)
        self.world.add_updater(self.tick)
        self.add(self.world)
        self.draw()
        self.body()
        self.dump_marks()

    def tick(self, m, dt):
        self.clk += dt
        self.draw()

    def hide(self, m):
        m.move_to([0, -30, 0])

    def draw(self):
        phi = self.phi0 + ROT * self.clk
        a = self.alpha.get_value()
        pool = self.pool
        pool.begin()
        if a > 0.003:
            for p0, p1 in (((-2.1, 0, 0), (2.1, 0, 0)), ((0, -2.1, 0), (0, 2.1, 0)), ((0, 0, -0.6), (0, 0, 2.9))):
                xs = np.linspace(p0[0], p1[0], 12); ys = np.linspace(p0[1], p1[1], 12); hs = np.linspace(p0[2], p1[2], 12)
                pts, _ = P(xs, ys, hs, phi)
                pool.line(pts, GRAY, 1.1, 0.4 * a)
            for v in (-1.5, -0.75, 0.75, 1.5):
                for (xs, ys) in ((np.full(8, v), np.linspace(-1.9, 1.9, 8)), (np.linspace(-1.9, 1.9, 8), np.full(8, v))):
                    pts, _ = P(xs, ys, 0, phi)
                    pool.line(pts, GRAY, 0.8, 0.12 * a)
            self.surf(pool, phi, a)
        # cực điểm
        for i, dm in enumerate(self.pdots):
            if i < len(self.poles) and a > 0.05:
                pz = self.poles[i]
                pts, _ = P(pz.real, pz.imag, 0, phi)
                dm.move_to(pts)
                th = np.linspace(0, TAU, 40)
                rp, _ = P(pz.real + 0.17 * np.cos(th), pz.imag + 0.17 * np.sin(th), 0, phi)
                pool.line(rp, PRED, 1.6, 0.8 * a)
            else:
                self.hide(dm)
        pa = self.pa.get_value()
        if self.cz is not None and pa > 0.003:
            zz = self.cz
            N = len(zz)
            k = int(round(np.clip(self.prog.get_value(), 0, 1) * (N - 1)))
            fl, _ = P(zz.real, zz.imag, 0, phi)
            pool.line(fl, YEL, 1.6, 0.35 * pa)
            hh = self.lift(zz)
            lp, _ = P(zz.real, zz.imag, hh, phi)
            ins = to_inset(zz)
            if k >= 1:
                glow_line(pool, fl[:k + 1], YEL, pa, w=2.6)
                glow_line(pool, lp[:k + 1], MAG, pa, w=3.4, halo=0.18)
                self.iline.set_points_as_corners(ins[:k + 1]).set_stroke(YEL, 3.2, pa)
            else:
                self.iline.set_stroke(opacity=0)
            # dây nối mờ giữa điểm đáy và điểm nâng
            seg = np.linspace(fl[k], lp[k], 14)
            for i in range(0, 13, 2):
                pool.line(seg[i:i + 2], MAG, 1.4, 0.45 * pa)
            self.fdot.move_to(fl[k]); self.ldot.move_to(lp[k]); self.idot.move_to(ins[k])
            j = self.jump.get_value()
            if j > 0.003:
                h0, h1 = hh[0], hh[0] + (hh[-1] - hh[0]) * j
                hs = np.linspace(h0, h1, 26)
                jp, _ = P(np.full(26, zz[0].real), np.full(26, zz[0].imag), hs, phi)
                for i in range(0, 25, 2):
                    pool.line(jp[i:i + 2], GRN, 3.2, 0.95 * min(1, j * 3))
                mid = (jp[0] + jp[-1]) / 2
                self.jgrp.move_to(mid + RIGHT * 0.62)
            else:
                self.hide(self.jgrp)
        else:
            for dm in (self.fdot, self.ldot, self.idot):
                self.hide(dm)
            self.iline.set_stroke(opacity=0)
            self.hide(self.jgrp)
        pool.end()

    # ---------- tiện ích nhịp ----------
    def beat(self, k):
        self._bk = k; self._b0 = self.clk
        self.marks.append({"part": self.PART, "k": k, "t": round(self.clk, 3)})

    def fill(self):
        rest = beat_len(self.PART, self._bk) - (self.clk - self._b0)
        if rest > 0.02:
            self.wait(rest)

    def dump_marks(self):
        os.makedirs(os.path.join(HERE, "media"), exist_ok=True)
        with open(os.path.join(HERE, "media", f"marks_residue_3d_{self.PART}.json"), "w") as f:
            json.dump({"part": self.PART, "dur": round(self.clk, 3), "marks": self.marks}, f)

    def run(self, t, *anims, **kw):
        """Chạy các animation trong t giây (linear cho tracker)."""
        self.play(*anims, run_time=t, rate_func=kw.get("rate_func", linear))

    # ---------- lớp phủ ----------
    def sub(self, text, color=WHITE):
        new = fitw(mt(text, 24, color), 7.8).move_to([0, 6.35, 0]).set_z_index(10)
        if self.sub_m is None:
            self.play(FadeIn(new), run_time=0.5)
        else:
            self.play(FadeOut(self.sub_m), FadeIn(new), run_time=0.5)
        self.sub_m = new

    def set_lines(self, strs, rt=0.6):
        new = VGroup(*[fitw(mt(s, 25), FORM_W - 0.6) for s in strs])
        new.arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        if new.height > PANEL_H - 0.4:
            new.scale_to_fit_height(PANEL_H - 0.4)
        new.move_to(FC + RIGHT * 0.12).set_z_index(12)
        anims = [FadeIn(new)]
        if len(self.lines):
            anims.append(FadeOut(self.lines))
        if self.hlbox is not None:
            anims.append(FadeOut(self.hlbox)); self.hlbox = None
        self.play(*anims, run_time=rt)
        self.lines = new
        for l in new:
            l.set_opacity(0.55)

    def hl(self, i, color=YEL, rt=0.5):
        l = self.lines[i]
        box = RoundedRectangle(width=FORM_W - 0.3, height=l.height + 0.22, corner_radius=0.08)
        box.move_to([FC[0], l.get_center()[1], 0]).set_fill(NAVY2, 0.95).set_stroke("#2d5f8a", 1.0)
        bar = Line(box.get_corner(UL) + RIGHT * 0.12 + DOWN * 0.06, box.get_corner(DL) + RIGHT * 0.12 + UP * 0.06,
                   stroke_width=5, color=color)
        new = VGroup(box, bar).set_z_index(11)
        anims = [l.animate.set_opacity(1.0)]
        for j, o in enumerate(self.lines):
            if j != i:
                anims.append(o.animate.set_opacity(0.5))
        anims.append(FadeIn(new) if self.hlbox is None else Transform(self.hlbox, new))
        self.play(*anims, run_time=rt)
        if self.hlbox is None:
            self.hlbox = new

    def done(self, rt=0.4):
        self.play(self.hlbox[1].animate.set_color(GRN), run_time=rt)

    def badge(self, text, rt=0.6):
        t = mt(text, 36, WHITE)
        box = SurroundingRectangle(t, buff=0.2, corner_radius=0.14, color=GRN, stroke_width=2.2)
        box.set_fill("#05241b", 0.9)
        new = VGroup(box, t).move_to([0, BADGE_Y, 0]).set_z_index(12)
        if self.badge_m is None:
            self.play(FadeIn(new, scale=1.1), run_time=rt)
        else:
            self.play(FadeOut(self.badge_m), FadeIn(new, scale=1.1), run_time=rt)
        self.badge_m = new

    def unbadge(self, rt=0.4):
        if self.badge_m is not None:
            self.play(FadeOut(self.badge_m), run_time=rt); self.badge_m = None

    def set_inset(self, rt=0.6, poles=None):
        """Vẽ lại đường đi (nét đứt) và cực điểm trong ô mặt phẳng z."""
        g = VGroup()
        if self.cz is not None:
            pts = to_inset(self.cz)
            c = VMobject().set_points_as_corners(pts).set_stroke(YEL, 1.4, 0.6)
            g.add(DashedVMobject(c, num_dashes=40, dashed_ratio=0.55))
        for pz in (self.poles if poles is None else poles):
            g.add(Dot(to_inset(pz), radius=0.06, color=PRED))
            g.add(Circle(radius=0.11, color=PRED, stroke_width=1.2).move_to(to_inset(pz)))
        g.set_z_index(11)
        anims = [FadeIn(g)]
        if len(self.inset_m):
            anims.append(FadeOut(self.inset_m))
        self.play(*anims, run_time=rt)
        self.inset_m = g

    def set_jlab(self, text):
        new = mt(text, 22, GRN)
        box = SurroundingRectangle(new, buff=0.08, corner_radius=0.06, color=GRN, stroke_width=1.4).set_fill("#06231a", 0.85)
        c = self.jgrp.get_center()
        self.jbox.become(box); self.jlab.become(new)
        self.jgrp.move_to(c)

    def outro(self):
        anims = [self.alpha.animate.set_value(0), self.pa.animate.set_value(0), self.jump.animate.set_value(0)]
        for m in (self.lines, self.inset_m, self.badge_m, self.sub_m, self.hlbox):
            if m is not None and len(m.submobjects) + (1 if isinstance(m, Text) else 0) >= 0:
                anims.append(FadeOut(m))
        self.play(*anims, run_time=0.8)

    def path_go(self, t, to=1.0):
        self.run(t, self.prog.animate.set_value(to))


def circle(c, r, a0, turns=1.0, n=500):
    u = np.linspace(0, 1, n)
    return c + r * np.exp(1j * (a0 + TAU * turns * u))


def ang_cut(w, cut=-PI / 2):
    """arg(w) lấy trong [cut, cut + 2π)."""
    a = np.angle(w)
    return np.where(a < cut, a + TAU, a)


def unwrap_arg(w):
    return np.unwrap(np.angle(w))


# ======================= các phần =======================
H_Z2 = lambda r, th: 0.9 * r ** 3 * np.sin(3 * th) / 3
H_EXP = lambda r, th: 0.38 * np.exp(r * np.cos(th)) * np.sin(r * np.sin(th))
H_INV2 = lambda r, th: 0.55 * np.sin(th) / r
H_INV3 = lambda r, th: 0.4 * np.sin(2 * th) / (2 * r ** 2)


def polar_H(Hf):
    def lift(zz):
        return Hf(np.abs(zz), np.angle(zz))
    return lift


class P1(Base):
    PART = "P1"
    SCALE = 1.9
    CEN = -1.4

    def body(self):
        s = ValueTracker(0.0)
        Hf = lambda r, th: (1 - s.get_value()) * H_Z2(r, th) + s.get_value() * H_EXP(r, th)
        self.surf = lambda pool, phi, a: polar_surface(pool, Hf, phi, a, 0.12, 1.65, 0, TAU)
        self.cz = circle(0, 1.1, -0.6)
        self.lift = polar_H(Hf)
        self.beat(0)
        self.sub("Đi một vòng kín thì tích phân bằng bao nhiêu?")
        self.run(1.4, self.alpha.animate.set_value(1), rate_func=smooth)
        self.set_lines(["f(z) = z<sup>2</sup>", "mặt lưới: Im F, với F(z) = z<sup>3</sup>/3",
                        "∮<sub>C</sub> f dz = F(cuối) − F(đầu)"])
        self.set_inset()
        self.fill()
        self.beat(1)
        self.hl(1)
        self.run(0.5, self.pa.animate.set_value(1))
        self.path_go(7.0)
        self.fill()
        self.beat(2)
        self.hl(2)
        self.badge("∮<sub>C</sub> z<sup>2</sup> dz = 0")
        self.done()
        self.fill()
        self.beat(3)
        self.sub("e<sup>z</sup>: mặt uốn nhiều hơn nhưng vẫn liền")
        self.run(0.6, self.pa.animate.set_value(0))
        self.prog.set_value(0)
        self.unbadge()
        self.set_lines(["f(z) = e<sup>z</sup>", "mặt lưới: Im F, với F(z) = e<sup>z</sup>",
                        "∮<sub>C</sub> f dz = F(cuối) − F(đầu)"], rt=0.5)
        self.run(3.0, s.animate.set_value(1), rate_func=smooth)
        self.hl(1)
        self.pa.set_value(1)
        self.path_go(6.0)
        self.hl(2)
        self.badge("∮<sub>C</sub> e<sup>z</sup> dz = 0")
        self.done()
        self.fill()
        self.wait(0.5)
        self.outro()


class P2(Base):
    PART = "P2"
    SCALE = 1.85
    CEN = -1.4

    def body(self):
        s = ValueTracker(0.0)
        Hf = lambda r, th: (1 - s.get_value()) * H_INV2(r, th) + s.get_value() * H_INV3(r, th)
        self.surf = lambda pool, phi, a: polar_surface(pool, Hf, phi, a, 0.38, 1.65, 0, TAU)
        self.cz = circle(0, 1.05, -0.6)
        self.lift = polar_H(Hf)
        self.poles = [0j]
        self.beat(0)
        self.sub("Có cực điểm ở gốc: f(z) = 1/z<sup>2</sup>")
        self.run(1.4, self.alpha.animate.set_value(1), rate_func=smooth)
        self.set_lines(["f(z) = 1/z<sup>2</sup>", "F(z) = −1/z  (đơn trị)", "∮<sub>C</sub> f dz = F(cuối) − F(đầu)"])
        self.set_inset()
        self.fill()
        self.beat(1)
        self.hl(0)
        self.run(0.5, self.pa.animate.set_value(1))
        self.path_go(7.0)
        self.fill()
        self.beat(2)
        self.hl(1)
        self.hl(2)
        self.badge("∮<sub>C</sub> dz/z<sup>2</sup> = 0")
        self.done()
        self.fill()
        self.beat(3)
        self.sub("1/z<sup>3</sup>: bốn múi, tấm vẫn khép kín")
        self.run(0.6, self.pa.animate.set_value(0))
        self.prog.set_value(0)
        self.unbadge()
        self.set_lines(["f(z) = 1/z<sup>3</sup>", "F(z) = −1/(2z<sup>2</sup>)  (đơn trị)",
                        "∮<sub>C</sub> f dz = F(cuối) − F(đầu)"], rt=0.5)
        self.run(2.6, s.animate.set_value(1), rate_func=smooth)
        self.pa.set_value(1)
        self.hl(1)
        self.path_go(5.5)
        self.hl(2)
        self.badge("∮<sub>C</sub> dz/z<sup>3</sup> = 0")
        self.done()
        self.fill()
        self.wait(0.5)
        self.outro()


class P3(Base):
    PART = "P3"
    SCALE = 1.6
    CEN = -1.9
    HT = 0.2

    def body(self):
        s = ValueTracker(0.0)      # độ lớn số hạng Res/z (0 -> 1)
        res = ValueTracker(1.0)
        c = ValueTracker(0.0)      # thêm e^z
        th0 = -0.5
        HT = self.HT

        def Hf(r, th):
            return (H_INV2(r, th) + c.get_value() * H_EXP(r, th)
                    + HT * s.get_value() * res.get_value() * (th - th0))
        self.surf = lambda pool, phi, a: polar_surface(pool, Hf, phi, a, 0.38, 1.65, th0, th0 + TAU,
                                                       cut=s.get_value() > 0.01, hmax=3.4)
        self.cz = circle(0, 1.05, th0)

        def lift(zz):
            th = th0 + np.unwrap(np.angle(zz) - th0)
            th = th - (th[0] - th0)
            return Hf(np.abs(zz), th)
        self.lift = lift
        self.poles = [0j]
        self.beat(0)
        self.sub("Thêm số hạng Res/z")
        self.run(1.2, self.alpha.animate.set_value(1), rate_func=smooth)
        self.set_lines(["f(z) = 1/z<sup>2</sup> + <span foreground='%s'>Res</span>/z" % LIL,
                        "F(z) = −1/z + <span foreground='%s'>Res</span> · log z" % LIL,
                        "Im log z = góc θ: tăng 2π mỗi vòng"])
        self.set_inset()
        self.hl(0)
        self.run(3.5, s.animate.set_value(1), rate_func=smooth)
        self.fill()
        self.beat(1)
        self.sub("Tấm lưới rách thành bậc thang xoắn ốc")
        self.hl(1)
        self.fill()
        self.beat(2)
        self.run(0.5, self.pa.animate.set_value(1))
        self.path_go(7.0)
        self.fill()
        self.beat(3)
        self.hl(2)
        self.set_jlab("+2π · Res")
        self.run(1.5, self.jump.animate.set_value(1), rate_func=smooth)
        self.badge("∮<sub>C</sub> f dz = 2πi · <span foreground='%s'>Res</span>" % LIL)
        self.done()
        self.fill()
        self.beat(4)
        self.sub("Res = 2: bậc thang dốc gấp đôi")
        self.run(2.5, res.animate.set_value(2.0), rate_func=smooth)
        self.set_jlab("+4π")
        self.badge("Res = 2:  ∮<sub>C</sub> f dz = 4πi")
        self.fill()
        self.beat(5)
        self.sub("e<sup>z</sup> + 1/z<sup>2</sup> + Res/z: chỉ Res/z tạo bước nhảy")
        self.run(0.5, self.jump.animate.set_value(0), self.pa.animate.set_value(0))
        self.unbadge(rt=0.3)
        self.prog.set_value(0)
        self.set_lines(["f(z) = e<sup>z</sup> + 1/z<sup>2</sup> + <span foreground='%s'>Res</span>/z" % LIL,
                        "e<sup>z</sup> + z<sup>−2</sup>: tấm khép kín (0)",
                        "+ <span foreground='%s'>Res</span>/z: bậc thang 2πi · Res" % LIL], rt=0.5)
        self.run(2.5, res.animate.set_value(1.0), c.animate.set_value(1.0), rate_func=smooth)
        self.hl(1)
        self.pa.set_value(1)
        self.path_go(6.0)
        self.hl(2)
        self.set_jlab("+2π · Res")
        self.run(1.2, self.jump.animate.set_value(1))
        self.badge("= 2πi · <span foreground='%s'>Res</span>" % LIL)
        self.done()
        self.fill()
        self.wait(0.5)
        self.outro()


class P4(Base):
    PART = "P4"
    SCALE = 1.6
    CEN = -2.2

    def body(self):
        HT = 0.14
        th0 = -0.5
        L = ValueTracker(1.0)     # số tầng đang hiện
        Hf = lambda r, th: HT * (th - th0)
        self.surf = lambda pool, phi, a: polar_surface(pool, Hf, phi, a, 0.3, 1.6, th0, th0 + TAU * L.get_value(),
                                                       cut=True, nr=9, rad_per_turn=32, hmax=4)
        u = np.linspace(0, 1, 1200)
        rad = 1.0 + 0.1 * u
        self.cz = rad * np.exp(1j * (th0 + 3 * TAU * u))
        self.lift = lambda zz: HT * 3 * TAU * u
        self.poles = [0j]
        self.beat(0)
        self.sub("Mặt Riemann của log z")
        self.run(1.2, self.alpha.animate.set_value(1), rate_func=smooth)
        self.set_lines(["log z = ln|z| + i·θ", "mỗi vòng: θ tăng 2π, lên một tầng", "∮ dz/z = Δ log z"])
        self.set_inset()
        self.hl(0)
        self.run(3.0, L.animate.set_value(3.0), rate_func=smooth)
        self.fill()
        self.beat(1)
        self.hl(1)
        self.run(1.4, L.animate.set_value(1.0), rate_func=smooth)
        self.pa.set_value(1)
        cnt = None
        for n in range(1, 4):
            lab = mt(f"vòng {n}", 26, YEL).move_to([3.0, 2.45, 0]).set_z_index(12)
            self.play(FadeIn(lab) if cnt is None else ReplacementTransform(cnt, lab), run_time=0.3)
            cnt = lab
            self.run(4.2, self.prog.animate.set_value(n / 3), L.animate.set_value(min(3.0, n + 0.0) if n < 3 else 3.0))
        self.fill()
        self.beat(2)
        self.hl(2)
        self.set_jlab("+3 · 2π")
        self.run(1.4, self.jump.animate.set_value(1), rate_func=smooth)
        self.badge("∮ dz/z (3 vòng) = 3 · 2πi")
        self.done()
        self.fill()
        self.beat(3)
        self.sub("Đi theo chiều kim đồng hồ: xuống một tầng")
        self.run(0.5, self.jump.animate.set_value(0), self.pa.animate.set_value(0), FadeOut(cnt))
        self.cz = 1.05 * np.exp(1j * (th0 - TAU * u))
        self.lift = lambda zz: HT * (3 * TAU - TAU * u)
        self.prog.set_value(0)
        self.set_inset(rt=0.4)
        self.pa.set_value(1)
        self.path_go(5.0)
        self.set_jlab("−2π")
        self.run(1.0, self.jump.animate.set_value(1))
        self.badge("chiều ngược lại:  ∮ dz/z = −2πi")
        self.fill()
        self.wait(0.5)
        self.outro()


A1, A2 = -0.85 + 0j, 0.85 + 0j
R1, R2 = 1.0, 0.5


class P5(Base):
    PART = "P5"
    SCALE = 1.75
    CEN = -1.3
    HT = 0.26

    def body(self):
        HT = self.HT
        CUT = -PI / 2
        Hf = lambda x, y: HT * (R1 * ang_cut(x + 1j * y - A1, CUT) + R2 * ang_cut(x + 1j * y - A2, CUT))
        self.surf = lambda pool, phi, a: rect_surface(pool, Hf, phi, a)
        self.poles = [A1, A2]

        def mk_lift():
            def lift(zz):
                h0 = Hf(zz[0].real, zz[0].imag)
                w1 = np.unwrap(np.angle(zz - A1)); w2 = np.unwrap(np.angle(zz - A2))
                return h0 + HT * (R1 * (w1 - w1[0]) + R2 * (w2 - w2[0]))
            return lift
        self.lift = mk_lift()
        self.phi0 = 0.15
        self.beat(0)
        self.sub("Hai cực điểm, mỗi cực một đường cắt")
        self.run(1.4, self.alpha.animate.set_value(1), rate_func=smooth)
        self.set_lines(["Res(f, a<sub>1</sub>) = 1,  Res(f, a<sub>2</sub>) = 1/2",
                        "C<sub>1</sub>: chỉ bao a<sub>1</sub>",
                        "C<sub>2</sub>: bao a<sub>1</sub> và a<sub>2</sub>",
                        "C<sub>3</sub>: không bao cực nào"])
        self.set_inset()
        l1 = mt("a<sub>1</sub>", 18, PRED).move_to(to_inset(A1) + np.array([0, 0.24, 0])).set_z_index(12)
        l2 = mt("a<sub>2</sub>", 18, PRED).move_to(to_inset(A2) + np.array([0, 0.24, 0])).set_z_index(12)
        self.play(FadeIn(l1), FadeIn(l2), run_time=0.4)
        self.hl(0)
        self.fill()
        contours = [
            (A1 + 0.5 * np.exp(1j * (-PI / 2 + 0.25 + TAU * np.linspace(0, 1, 600))), "+2π · 1",
             "∮<sub>C₁</sub> f dz = 2πi · 1"),
            (1.45 * np.cos(-PI / 2 + TAU * np.linspace(0, 1, 900)) + 0.9j * np.sin(-PI / 2 + TAU * np.linspace(0, 1, 900)),
             "+2π · (1 + 1/2)", "∮<sub>C₂</sub> f dz = 2πi · (1 + 1/2) = 3πi"),
            (0.95j + 0.42 * np.exp(1j * (-PI / 2 + TAU * np.linspace(0, 1, 500))), "", "∮<sub>C₃</sub> f dz = 0"),
        ]
        for i, (cz, jl, bt) in enumerate(contours):
            self.beat(i + 1)
            if i > 0:
                self.run(0.5, self.pa.animate.set_value(0), self.jump.animate.set_value(0))
                self.unbadge(rt=0.3)
            self.cz = cz
            self.prog.set_value(0)
            self.set_inset(rt=0.4)
            self.hl(i + 1)
            self.pa.set_value(1)
            self.path_go(6.5)
            if jl:
                self.set_jlab(jl)
                self.run(1.2, self.jump.animate.set_value(1), rate_func=smooth)
            self.badge(bt)
            self.done()
            self.fill()
        self.beat(4)
        self.sub("Chỉ các cực bên trong đường đi được tính")
        self.set_lines(["∮<sub>C</sub> f dz = 2πi · Σ Res (các cực bên trong C)"], rt=0.5)
        self.hl(0, color=GRN)
        self.fill()
        self.wait(0.5)
        self.play(FadeOut(l1), FadeOut(l2), run_time=0.3)
        self.outro()


class P6(Base):
    PART = "P6"
    SCALE = 1.65
    CEN = -2.0

    def body(self):
        HT = 0.2
        th0 = -0.5
        Hf = lambda r, th: HT * (th - th0)
        self.surf = lambda pool, phi, a: polar_surface(pool, Hf, phi, a, 0.3, 1.6, th0, th0 + 2 * TAU,
                                                       cut=True, nr=9, rad_per_turn=32, hmax=4)
        u = np.linspace(0, 1, 1200)
        rad = 1.08 + 0.32 * np.sin(TAU * u)
        self.cz = rad * np.exp(1j * (th0 + 2 * TAU * u))
        self.lift = lambda zz: HT * 2 * TAU * u
        self.poles = [0j]
        self.beat(0)
        self.sub("Đường đi quấn quanh cực điểm hai lần")
        self.run(1.2, self.alpha.animate.set_value(1), rate_func=smooth)
        self.set_lines(["f(z) = <span foreground='%s'>Res</span>/z" % LIL, "chỉ số n(C, 0) = số vòng quấn",
                        "∮<sub>C</sub> f dz = 2πi · n(C, 0) · <span foreground='%s'>Res</span>" % LIL])
        self.set_inset()
        self.hl(0)
        self.fill()
        self.beat(1)
        self.hl(1)
        self.pa.set_value(1)
        cnt = None
        for n in (1, 2):
            lab = mt(f"n = {n}", 28, YEL).move_to([3.0, 2.45, 0]).set_z_index(12)
            self.play(FadeIn(lab) if cnt is None else ReplacementTransform(cnt, lab), run_time=0.3)
            cnt = lab
            self.run(5.0, self.prog.animate.set_value(n / 2))
        self.fill()
        self.beat(2)
        self.hl(2)
        self.set_jlab("+2 · 2π · Res")
        self.run(1.4, self.jump.animate.set_value(1), rate_func=smooth)
        self.badge("n = 2:  ∮<sub>C</sub> f dz = 2 · 2πi · <span foreground='%s'>Res</span>" % LIL)
        self.done()
        self.fill()
        self.wait(0.5)
        self.play(FadeOut(cnt), run_time=0.3)
        self.outro()


class P7(Base):
    PART = "P7"
    SCALE = 1.65
    CEN = -1.9

    def body(self):
        th0 = -0.5
        HT = 0.2
        Hf = lambda r, th: H_INV2(r, th) + H_EXP(r, th) + HT * (th - th0)
        self.surf = lambda pool, phi, a: polar_surface(pool, Hf, phi, a, 0.38, 1.65, th0, th0 + TAU, cut=True, hmax=3.4)
        self.cz = circle(0, 1.05, th0)

        def lift(zz):
            th = th0 + np.unwrap(np.angle(zz) - th0)
            th = th - (th[0] - th0)
            return Hf(np.abs(zz), th)
        self.lift = lift
        self.poles = [0j]
        self.beat(0)
        self.sub("Tóm tắt")
        self.run(1.2, self.alpha.animate.set_value(1), rate_func=smooth)
        self.set_lines(["phần chỉnh hình (z<sup>n</sup>, e<sup>z</sup>):  0",
                        "1/z<sup>n</sup>, n ≥ 2:  0",
                        "<span foreground='%s'>Res</span>/z:  2πi · <span foreground='%s'>Res</span>" % (LIL, LIL)])
        self.set_inset()
        self.hl(0)
        self.pa.set_value(1)
        self.path_go(4.0, 0.5)
        self.done()
        self.fill()
        self.beat(1)
        self.hl(1)
        self.path_go(4.0, 1.0)
        self.done()
        self.fill()
        self.beat(2)
        self.hl(2)
        self.set_jlab("+2π · Res")
        self.run(1.2, self.jump.animate.set_value(1), rate_func=smooth)
        self.done()
        self.badge("∮<sub>C</sub> f dz = 2πi · Σ Res(f, a<sub>k</sub>)")
        self.fill()
        self.wait(2.0)
