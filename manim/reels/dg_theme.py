"""dg_theme.py - bố cục và hiệu ứng chung cho reel Hình học vi phân (1080x1920, khung 9x16 đơn vị).

Bố cục cố định: tiêu đề serif (Georgia trên macOS) ở y=7.2, chú thích một dòng ở y=6.35, hình chính ở giữa
(y từ khoảng 5.8 xuống 0), bảng công thức ("Bảng") từ y=-0.5 xuống -2.65. Một phần ba dưới (y < -2.7) để trống.
Nền navy dạng gradient tròn + vignette. Mọi chữ dùng Text / MarkupText (chỉ số trên/dưới bằng <sup>/<sub>), không MathTex.
Đặt DRAFT=1 để dựng nháp 540x960.
"""
import json
import os
import sys
import numpy as np
from manim import *
from common import FONT  # noqa: F401  (đặt config 1080x1920, khung 9x16)
from fx_glow import glow_dot, comet_trail, spectral, smooth, flash  # noqa: F401

if os.environ.get("DRAFT"):
    config.pixel_width, config.pixel_height, config.frame_rate = 540, 960, 15

# Không tạm dừng updater của ValueTracker khi animate nó (tránh "nhảy cóc" về giá trị cuối).
_anim_init = Animation.__init__


def _anim_init_vt(self, mobject=None, *args, suspend_mobject_updating=True, **kwargs):
    if isinstance(mobject, ValueTracker):
        suspend_mobject_updating = False
    _anim_init(self, mobject, *args, suspend_mobject_updating=suspend_mobject_updating, **kwargs)


Animation.__init__ = _anim_init_vt
_anim_update_mobjects = Animation.update_mobjects
_anim_interpolate = Animation.interpolate


def _anim_update_mobjects_vt(self, dt):
    if isinstance(self.mobject, ValueTracker):
        return
    _anim_update_mobjects(self, dt)


def _anim_interpolate_vt(self, alpha):
    _anim_interpolate(self, alpha)
    if isinstance(self.mobject, ValueTracker):
        self.mobject.update(0)


Animation.update_mobjects = _anim_update_mobjects_vt
Animation.interpolate = _anim_interpolate_vt

SERIF = os.environ.get("REEL_SERIF", "Georgia" if sys.platform == "darwin" else "Liberation Serif")
ACC = "#f5c542"     # vàng: vector V / kết quả
SOFT = "#8fc4ff"    # xanh nhạt: e_θ, phần "đổi thành phần"
MINT = "#8dffbd"    # bạc hà: e_r
ROSE = "#ec738f"    # hồng: số hạng hiệu chỉnh (Christoffel)
LIME = "#dbff9a"
WARN = "#ff6b6b"
TXT = "#e8ecf6"
DIMC = "#7d8bb0"
TITLE_Y, CAP_Y = 7.2, 6.35


def background():
    h, w = 960, 540
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = w / 2, h * 0.40
    r = np.sqrt(((xx - cx) / w) ** 2 + ((yy - cy) / h * 1.2) ** 2)
    t = np.clip(r / 0.75, 0, 1)
    c0, c1 = np.array([24, 36, 78]), np.array([5, 8, 22])
    img = c0[None, None, :] * (1 - t[..., None]) + c1[None, None, :] * t[..., None]
    vig = 1 - 0.55 * np.clip((np.abs(xx - w / 2) / (w / 2)) ** 3 + (np.abs(yy - h / 2) / (h / 2)) ** 3, 0, 1)
    img = (img * vig[..., None]).astype(np.uint8)
    m = ImageMobject(np.dstack([img, np.full((h, w), 255, np.uint8)]))
    m.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
    m.height, m.width = config.frame_height, config.frame_width
    return m


def fit(m, w=8.3):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def T(s, size=30, color=TXT, font=None, **kw):
    return Text(s, font=font or FONT, font_size=size, color=color, **kw)


def M(s, size=30, color=TXT):
    """MarkupText: chỉ số bằng <sup>/<sub>, màu bằng <span foreground='#...'>."""
    return MarkupText(s, font=FONT, font_size=size, color=color)


def c(s, col):
    return f'<span foreground="{col}">{s}</span>'


def title(text, size=50):
    return fit(Text(text, font=SERIF, font_size=size, weight=BOLD, color=TXT)).move_to([0, TITLE_Y, 0])


def caption(text, size=30, color=SOFT):
    return fit(M(text, size, color), 8.4).move_to([0, CAP_Y, 0])


def redraw(func):
    """Như always_redraw nhưng thay hẳn danh sách con mỗi khung; con cũ bị xoá điểm (Cairo, Manim 0.22)."""
    m = VGroup()

    def upd(mm):
        r = func()
        new = list(r.submobjects) if type(r) is VGroup else [r]
        old = list(mm.submobjects)
        for o in old:
            for q in o.get_family():
                q.points = np.zeros((0, 3))
        mm.remove(*old)
        mm.add(*new)
    m.add_updater(upd)
    upd(m)
    return m


def live(fn, pos, size=28, color=ACC, markup=False, align=None):
    """Chữ cập nhật theo fn(); chỉ dựng lại khi chuỗi đổi."""
    st = {"s": None}
    mk = (lambda s: M(s, size, color)) if markup else (lambda s: T(s, size, color))
    holder = VGroup()

    def upd(m):
        s = fn()
        if s != st["s"]:
            st["s"] = s
            new = fit(mk(s or " "), 8.4)
            if align == "left":
                new.move_to(pos, aligned_edge=LEFT)
            else:
                new.move_to(pos)
            for o in list(m.submobjects):
                for q in o.get_family():
                    q.points = np.zeros((0, 3))
            m.remove(*m.submobjects)
            m.add(new)
    holder.add_updater(upd)
    upd(holder)
    return holder


def varrow(p, q, color, w=6, tip=0.22, op=1.0, glow=True):
    """Mũi tên gọn (thân + đầu tam giác), có quầng mờ; rẻ khi dựng lại mỗi khung."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    L = np.linalg.norm(d)
    g = VGroup()
    if L < 1e-3:
        return g
    u = d / L
    n = np.array([-u[1], u[0], 0.0])
    t = min(tip, 0.45 * L)
    base = q - u * t
    if glow:
        g.add(Line(p, q).set_stroke(color, w * 3.2, 0.12 * op))
    g.add(Line(p, base).set_stroke(color, w, op))
    g.add(Polygon(q, base + n * t * 0.55, base - n * t * 0.55).set_fill(color, op).set_stroke(width=0))
    return g


def dashed(p, q, color=TXT, op=0.5, w=2.5):
    return DashedLine(np.asarray(p, float), np.asarray(q, float), dash_length=0.09).set_stroke(color, w, op)


class Board(VGroup):
    """Bảng công thức cố định dưới hình (y -0.5 .. -2.65), 4 dòng."""
    ROWS = [-0.95, -1.5, -2.05, -2.55]

    def __init__(self):
        super().__init__()
        self.box = RoundedRectangle(corner_radius=0.18, width=8.5, height=2.25).move_to([0, -1.6, 0])
        self.box.set_fill("#0a1230", 0.72).set_stroke(SOFT, 1.5, 0.45)
        self.tag = T("Bảng", 20, DIMC).move_to([-3.85, -0.67, 0], aligned_edge=LEFT)
        self.add(self.box, self.tag)

    def line(self, s, row, size=28, color=TXT, x=None):
        m = fit(M(s, size, color), 8.0)
        m.move_to([0 if x is None else x, self.ROWS[row], 0])
        return m


def strike(m, color=WARN):
    return Line(m.get_corner(DL) + LEFT * 0.05, m.get_corner(UR) + RIGHT * 0.05).set_stroke(color, 4, 0.9)


class Polar:
    """Mặt phẳng với lưới toạ độ cực, tâm C, đơn vị U."""

    def __init__(self, C=(0, 2.75, 0), U=0.95, R=3.0):
        self.C, self.U, self.R = np.array(C, float), U, R

    def P(self, r, th):
        return self.C + self.U * r * np.array([np.cos(th), np.sin(th), 0.0])

    def E(self, x, y):
        return self.C + self.U * np.array([x, y, 0.0])

    def er(self, th):
        return np.array([np.cos(th), np.sin(th), 0.0])

    def eth(self, r, th):
        return r * np.array([-np.sin(th), np.cos(th), 0.0])

    def grid(self, op=0.32, rays=12):
        g = VGroup()
        for k in range(1, int(self.R) + 1):
            g.add(Circle(radius=k * self.U).move_to(self.C).set_stroke(SOFT, 1.6, op))
        for j in range(rays):
            th = 2 * np.pi * j / rays
            g.add(Line(self.C, self.P(self.R + 0.15, th)).set_stroke(SOFT, 1.4, op * 0.85))
        g.add(glow_dot(self.C, SOFT, radius=0.025, halo=0.1))
        return g


class Beats:
    def __init__(self, scene, slug):
        self.scene, self.slug, self.items = scene, slug, []

    def mark(self, key):
        t = round(self.scene.renderer.time, 2)
        self.items.append((key, t))
        print(f"BEAT {self.slug} {key} {t}", flush=True)

    def save(self):
        d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_parts")
        os.makedirs(d, exist_ok=True)
        self.items.append(("end", round(self.scene.renderer.time, 2)))
        with open(os.path.join(d, f"{self.slug}_beats.json"), "w") as f:
            json.dump(self.items, f, ensure_ascii=False, indent=1)


class DGScene(Scene):
    SLUG = "part"
    TITLE = "Đạo hàm hiệp biến"

    def setup(self):
        self.add(background())
        self.ttl = title(self.TITLE)
        self.cap = caption(" ")
        self.add(self.ttl, self.cap)
        self.beats = Beats(self, self.SLUG)

    PAD = {}

    def say(self, key, text=None, rt=0.5):
        if key in self.PAD:          # chờ thêm cho lời dẫn của nhịp trước
            self.wait(self.PAD[key])
        self.beats.mark(key)
        if text is not None:
            new = caption(text)
            self.play(FadeOut(self.cap, shift=UP * 0.12), FadeIn(new, shift=UP * 0.12), run_time=rt)
            self.cap = new

    def clear_stage(self, keep=(), rt=0.7):
        base = [m for m in self.mobjects if isinstance(m, ImageMobject)] + [self.ttl, self.cap] + list(keep)
        mobs = [m for m in self.mobjects if m not in base]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=rt)
        for m in mobs:
            m.clear_updaters()

    def finish(self):
        self.clear_stage(rt=0.8)
        self.beats.save()
