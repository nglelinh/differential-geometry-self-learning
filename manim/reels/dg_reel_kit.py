"""Shared 9:16 neon-space reel kit for differential-geometry-self-learning."""
from manim import *
from topo_studio import (
    BG_DARK, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    SERIF, SANS, make_starfield, gradient_serif,
)

NAVY = BG_DARK
VIOLET = LAVENDER
SILVER = "#cbd5e1"


def starfield():
    return make_starfield(n=85, seed=2026)


def make_header(eyebrow_text, title_text):
    eyebrow = Text(eyebrow_text, font=SANS, font_size=22, color=GOLD).move_to([0, 6.75, 0])
    title = gradient_serif(title_text, size=48, colors=(CYAN, LAVENDER, PINK), y=5.65, w=8.0, glow=True)
    return VGroup(eyebrow, title)


def fit_lbl(text, size=26, color=WHITE, max_w=6.3):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t


def label(text, size=24, color=WHITE):
    return Text(text, font=SANS, font_size=size, color=color)


def act_chip(text, color=SKY):
    txt = fit_lbl(text, size=24, color=color, max_w=7.4)
    box = RoundedRectangle(
        width=max(7.8, txt.width + 0.5), height=0.72, corner_radius=0.22,
        color=color, fill_color="#071f24", fill_opacity=0.92, stroke_width=2.0,
    )
    txt.move_to(box)
    return VGroup(box, txt).move_to([0, 3.75, 0])


def formula_pill(text, color=SKY):
    txt = fit_lbl(text, size=23, color=WHITE, max_w=7.5)
    box = RoundedRectangle(
        width=max(7.9, txt.width + 0.5), height=0.82, corner_radius=0.24,
        color=color, fill_color="#071f24", fill_opacity=0.94, stroke_width=2.2,
    )
    txt.move_to(box)
    return VGroup(box, txt).move_to([0, -5.15, 0])


def glow_curve(curve, color=SKY):
    halo = curve.copy().set_stroke(color, width=10, opacity=0.20)
    return VGroup(halo, curve)


def clear_stage(scene, *mobs):
    valid = [m for m in mobs if m is not None]
    if valid:
        scene.play(*[FadeOut(m) for m in valid], run_time=0.6)
