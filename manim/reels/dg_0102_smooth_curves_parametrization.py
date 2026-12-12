import sys
sys.path.insert(0, "manim/reels")
from manim import *
import numpy as np
from dg_reel_kit import (
    NAVY, SKY, GOLD, MINT, CORAL, VIOLET, SILVER, CYAN, PINK, TEAL,
    starfield, make_header, act_chip, formula_pill, fit_lbl, label, glow_curve, clear_stage,
)

config.background_color = NAVY


class SmoothCurvesParametrization(Scene):
    def construct(self):
        self.add(starfield())
        self.add(make_header("HÌNH HỌC VI PHÂN · ĐƯỜNG CONG", "Tham Số Hóa & Độ Dài Cung"))

        # ACT 1: Hai đồng hồ trên cùng một đường tròn (0 -> 37s)
        c1 = act_chip("1 · Hai Đồng hồ, Một Con đường: Quỹ đạo vs Tham số", SKY)
        p1 = formula_pill("γ₁(t) chạy đều  ≠  γ₂(t) tăng tốc, dù vẽ cùng đường tròn", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=1.0)

        t = ValueTracker(0.0)
        circ = Circle(radius=1.7, color=SKY, stroke_width=2.5, stroke_opacity=0.45).move_to([0, -0.35, 0])

        def build_two_clocks():
            tv = t.get_value()  # 0 -> 1
            th1 = 2 * PI * tv
            th2 = 2 * PI * (tv ** 2)
            p_a = np.array([1.7 * np.cos(th1), -0.35 + 1.7 * np.sin(th1), 0.0])
            p_b = np.array([1.7 * np.cos(th2), -0.35 + 1.7 * np.sin(th2), 0.0])
            d1 = Dot(p_a, color=MINT, radius=0.12)
            d2 = Dot(p_b, color=GOLD, radius=0.12)
            v1 = np.array([-np.sin(th1), np.cos(th1), 0.0]) * 0.9
            v2 = np.array([-np.sin(th2), np.cos(th2), 0.0]) * (1.8 * tv + 0.15)
            a1 = Arrow(p_a, p_a + v1, buff=0, color=MINT, stroke_width=3.5)
            a2 = Arrow(p_b, p_b + v2, buff=0, color=GOLD, stroke_width=3.5)
            lbl = fit_lbl(f"Tốc độ đều: 1.00  |  Tăng tốc: {2*tv:.2f}", 23, GOLD, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(d1, d2, a1, a2, lbl)

        clocks = always_redraw(build_two_clocks)
        self.play(FadeIn(circ), FadeIn(clocks), run_time=1.0)
        self.play(t.animate.set_value(1.0), run_time=28.0, rate_func=linear)
        self.wait(6.0)
        clear_stage(self, c1, p1, circ, clocks)

        # ACT 2: Độ dài cung — Thước đo nội tại (37 -> 74s)
        c2 = act_chip("2 · Độ dài cung s(t): Thước đo bất biến của Hình học", MINT)
        p2 = formula_pill("s(t) = ∫ ||γ'(u)|| du  (không phụ thuộc đồng hồ t)", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=1.0)

        u = ValueTracker(0.05)

        def build_arc():
            uv = u.get_value()
            pts = [[x, -0.3 + 1.1 * np.sin(0.8 * x), 0.0] for x in np.linspace(-2.5, -2.5 + 5.0 * uv, 45)]
            bg_pts = [[x, -0.3 + 1.1 * np.sin(0.8 * x), 0.0] for x in np.linspace(-2.5, 2.5, 45)]
            bg = VMobject(color=SILVER, stroke_width=2.0, stroke_opacity=0.3).set_points_smoothly(bg_pts)
            fg = VMobject(color=MINT, stroke_width=4.5).set_points_smoothly(pts)
            s_len = 6.24 * uv
            lbl = fit_lbl(f"Chiều dài dây đo được: s = {s_len:.2f} đơn vị", 24, MINT, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(bg, glow_curve(fg, MINT), lbl)

        arc_mob = always_redraw(build_arc)
        self.play(FadeIn(arc_mob), run_time=1.0)
        self.play(u.animate.set_value(1.0), run_time=16.0, rate_func=smooth)
        self.play(u.animate.set_value(0.25), run_time=12.0, rate_func=smooth)
        self.wait(6.0)
        clear_stage(self, c2, p2, arc_mob)

        # ACT 3: Tái tham số hóa theo độ dài cung (74 -> 111s)
        c3 = act_chip("3 · Tham số hóa tự nhiên: Tốc độ luôn bằng 1", GOLD)
        p3 = formula_pill("||γ'(s)|| = 1  ⇒  Vector tiếp tuyến đơn vị T(s)", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=1.0)

        w = ValueTracker(0.0)
        wave = ParametricFunction(lambda x: np.array([x, -0.4 + 0.95 * np.cos(1.1 * x), 0.0]), t_range=[-2.6, 2.6], color=SKY, stroke_width=3.2)

        def build_unit_t():
            xv = -2.4 + 4.8 * w.get_value()
            yv = -0.4 + 0.95 * np.cos(1.1 * xv)
            dy = -0.95 * 1.1 * np.sin(1.1 * xv)
            tang = np.array([1.0, dy, 0.0])
            tang = tang / np.linalg.norm(tang)
            p = np.array([xv, yv, 0.0])
            dot = Dot(p, color=GOLD, radius=0.11)
            arr = Arrow(p, p + 1.35 * tang, buff=0, color=GOLD, stroke_width=4.0)
            lbl = fit_lbl("Độ dài ||T(s)|| = 1.00 (luôn không đổi!)", 24, GOLD, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(dot, arr, lbl)

        t_mob = always_redraw(build_unit_t)
        self.play(FadeIn(glow_curve(wave, SKY)), FadeIn(t_mob), run_time=1.0)
        self.play(w.animate.set_value(1.0), run_time=16.0, rate_func=linear)
        self.play(w.animate.set_value(0.0), run_time=12.0, rate_func=linear)
        self.wait(6.0)
        clear_stage(self, c3, p3, wave, t_mob)

        # ACT 4: Bóc tách gia tốc ảo & T ⊥ T' (111 -> 148s)
        c4 = act_chip("4 · Không có gia tốc ảo: T · T = 1  ⇒  T ⊥ T'", VIOLET)
        p4 = formula_pill("Khi tốc độ bằng 1, gia tốc T' vuông góc hoàn toàn với T", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=1.0)

        ang = ValueTracker(0.3)
        c_ref = Circle(radius=1.65, color=VIOLET, stroke_width=2.5, stroke_opacity=0.45).move_to([0, -0.35, 0])

        def build_perp():
            th = ang.get_value()
            pos = np.array([1.65 * np.cos(th), -0.35 + 1.65 * np.sin(th), 0.0])
            T_vec = np.array([-np.sin(th), np.cos(th), 0.0])
            N_vec = np.array([-np.cos(th), -np.sin(th), 0.0])
            aT = Arrow(pos, pos + 1.25 * T_vec, buff=0, color=MINT, stroke_width=4.0)
            aN = Arrow(pos, pos + 1.25 * N_vec, buff=0, color=CORAL, stroke_width=4.0)
            dot = Dot(pos, color=GOLD, radius=0.10)
            lbl = fit_lbl("Góc giữa T (xanh) và T' (đỏ) luôn = 90°", 23, MINT, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(dot, aT, aN, lbl)

        perp_mob = always_redraw(build_perp)
        self.play(FadeIn(c_ref), FadeIn(perp_mob), run_time=1.0)
        self.play(ang.animate.set_value(0.3 + 2 * PI), run_time=28.0, rate_func=linear)
        self.wait(6.0)
        clear_stage(self, c4, p4, c_ref, perp_mob)

        # ACT 5: Đường cong chính quy vs Điểm kỳ dị Cusp (148 -> 185s)
        c5 = act_chip("5 · Tính Chính quy ||γ'(t)|| ≠ 0 vs Điểm Kỳ dị", CORAL)
        p5 = formula_pill("Cusp γ(t) = (t², t³): dừng hẳn tại t = 0 nên mất tiếp tuyến!", CORAL)
        self.play(FadeIn(c5), FadeIn(p5), run_time=1.0)

        reg = ParametricFunction(lambda x: np.array([-1.8 + 0.7 * x, 0.3 * np.sin(2 * x), 0.0]), t_range=[-1.4, 1.4], color=MINT, stroke_width=3.5)
        cusp = ParametricFunction(lambda x: np.array([1.0 + 1.4 * (x ** 2), 1.4 * (x ** 3), 0.0]), t_range=[-1.0, 1.0], color=CORAL, stroke_width=3.5)
        d_cusp = Dot([1.0, 0.0, 0.0], color=GOLD, radius=0.11)
        l_reg = fit_lbl("Chính quy (||γ'|| > 0)", 21, MINT, max_w=2.8).move_to([-1.8, -1.6, 0])
        l_cusp = fit_lbl("Kỳ dị tại t=0 (γ'=0)", 21, CORAL, max_w=2.8).move_to([1.7, -1.6, 0])

        self.play(FadeIn(glow_curve(reg, MINT)), FadeIn(glow_curve(cusp, CORAL)), FadeIn(d_cusp), FadeIn(l_reg), FadeIn(l_cusp), run_time=1.5)
        self.wait(34.5)
