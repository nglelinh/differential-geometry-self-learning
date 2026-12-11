"""Satellite Math visual kit for 9:16 Manim reels (1080x1920, 24 fps, no LaTeX)."""
from manim import *
import numpy as np

config.frame_width = 9.0
config.frame_height = 16.0
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_rate = 24

SAT_BG = "#070D19"
SAT_GRID = "#1A2844"
SAT_ORBIT = "#223456"
SAT_CARD_BG = "#0E172A"
SAT_CARD_BORDER = "#243554"
SAT_ORANGE = "#FF7B47"
SAT_YELLOW = "#FACC15"
SAT_TEAL = "#2DD4BF"
SAT_BLUE = "#60A5FA"
SAT_MUTED = "#94A3B8"

SERIF = "Liberation Serif"
SANS = "Liberation Sans"


def fit_text(txt, size=24, color=WHITE, max_w=7.8, font=SANS, weight=NORMAL):
    m = Text(txt, font=font, font_size=size, color=color, weight=weight)
    if m.width > max_w:
        m.scale_to_fit_width(max_w)
    return m


def make_dotted_grid():
    dots = VGroup()
    for x in np.linspace(-4.1, 4.1, 13):
        for y in np.linspace(-7.4, 7.4, 23):
            dots.add(Dot([x, y, 0], radius=0.018, color=SAT_GRID, fill_opacity=0.65))
    return dots


def make_bottom_orbit(prog):
    a1 = Arc(radius=7.8, start_angle=PI * 0.34, angle=PI * 0.32, color=SAT_ORBIT, stroke_width=1.6).shift([0, -13.1, 0])
    a2 = Arc(radius=6.6, start_angle=PI * 0.36, angle=PI * 0.28, color=SAT_ORBIT, stroke_width=1.2).shift([0, -12.3, 0])
    orbits = VGroup(a1, a2)

    def _dot():
        t = np.clip(prog.get_value(), 0.0, 1.0)
        pos = a1.point_from_proportion(t)
        return VGroup(
            Dot(pos, radius=0.14, color=SAT_ORANGE, fill_opacity=0.28),
            Dot(pos, radius=0.055, color=SAT_ORANGE, fill_opacity=1.0),
        )

    return orbits, always_redraw(_dot)


def make_top_chrome(prog, brand_l="Tự học", brand_r="Toán", badge_txt="HÌNH HỌC VI PHÂN"):
    t_l = Text(brand_l, font=SANS, font_size=24, color=WHITE, weight=BOLD)
    t_r = Text(brand_r, font=SANS, font_size=24, color=SAT_ORANGE, weight=BOLD)
    brand = VGroup(t_l, t_r).arrange(RIGHT, buff=0.12).move_to([-2.75, 6.95, 0], aligned_edge=LEFT)
    brand.align_to([-4.05, 0, 0], LEFT)

    b_txt = Text(badge_txt, font=SANS, font_size=15, color=SAT_MUTED, weight=BOLD)
    b_box = RoundedRectangle(
        width=b_txt.width + 0.42, height=0.46, corner_radius=0.10,
        color=SAT_CARD_BORDER, fill_color=SAT_CARD_BG, fill_opacity=0.9, stroke_width=1.4,
    )
    badge = VGroup(b_box, b_txt.move_to(b_box)).align_to([4.05, 0, 0], RIGHT)
    badge.set_y(6.95)

    track = Line([-4.05, 6.45, 0], [4.05, 6.45, 0], color=SAT_ORBIT, stroke_width=2.5)
    chrome = VGroup(brand, badge, track)

    def _bar():
        t = max(0.005, min(1.0, prog.get_value()))
        x_end = -4.05 + 8.10 * t
        return Line([-4.05, 6.45, 0], [x_end, 6.45, 0], color=SAT_ORANGE, stroke_width=3.5)

    return chrome, always_redraw(_bar)


def make_stamp(text, color=SAT_TEAL):
    lbl = Text(text, font=SANS, font_size=14, color=color, weight=BOLD)
    box = RoundedRectangle(
        width=lbl.width + 0.30, height=0.34, corner_radius=0.08,
        color=color, fill_color=SAT_BG, fill_opacity=0.95, stroke_width=1.6,
    )
    st = VGroup(box, lbl.move_to(box))
    st.rotate(0.14)
    return st


def make_card(title, subtitle, accent=SAT_ORANGE, height=1.35, stamp_text=None):
    box = RoundedRectangle(
        width=7.7, height=height, corner_radius=0.20,
        color=SAT_CARD_BORDER, fill_color=SAT_CARD_BG, fill_opacity=0.94, stroke_width=1.8,
    )
    bar = RoundedRectangle(
        width=0.09, height=height - 0.36, corner_radius=0.04,
        color=accent, fill_color=accent, fill_opacity=1.0, stroke_width=0,
    ).align_to(box, LEFT).shift(RIGHT * 0.22)

    t1 = fit_text(title, size=24, color=accent, max_w=6.7, weight=BOLD)
    t2 = fit_text(subtitle, size=19, color=SAT_MUTED, max_w=6.7)
    txt_grp = VGroup(t1, t2).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    txt_grp.next_to(bar, RIGHT, buff=0.24)

    grp = VGroup(box, bar, txt_grp)
    if stamp_text:
        st = make_stamp(stamp_text, color=accent)
        st.move_to(box.get_corner(UR) + LEFT * 0.68 + DOWN * 0.04)
        grp.add(st)
    return grp
