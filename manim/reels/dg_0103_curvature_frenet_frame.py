import sys
sys.path.insert(0, "manim/reels")
from manim import *
import numpy as np
from dg_reel_kit import (
    NAVY, SKY, GOLD, MINT, CORAL, VIOLET, SILVER, CYAN, PINK, TEAL,
    starfield, make_header, act_chip, formula_pill, fit_lbl, label, glow_curve, clear_stage,
)

config.background_color = NAVY


class CurvatureFrenetFrame(Scene):
    def construct(self):
        self.add(starfield())
        self.add(make_header("HÌNH HỌC VI PHÂN · FRENET", "Hệ Frenet, Độ Cong & Độ Xoắn"))

        # ACT 1: Độ cong κ & Đường tròn mật tiếp (0 -> 37s)
        c1 = act_chip("1 · Độ cong κ = ||T'(s)|| & Đường tròn Mật tiếp", SKY)
        p1 = formula_pill("κ lớn ⇔ bán kính R = 1/κ nhỏ (khúc cua gắt)", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=1.0)

        x_tr = ValueTracker(-1.8)
        parab = ParametricFunction(lambda x: np.array([x, -1.2 + 0.55 * (x ** 2), 0.0]), t_range=[-2.2, 2.2], color=SKY, stroke_width=3.5)

        def build_osculating():
            xv = x_tr.get_value()
            yv = -1.2 + 0.55 * (xv ** 2)
            dy = 1.1 * xv
            d2y = 1.1
            denom = (1.0 + dy ** 2) ** 1.5
            kappa = d2y / denom
            R = min(1.65, 1.0 / max(kappa, 0.08))
            # Normal pointing inward
            tang = np.array([1.0, dy, 0.0])
            tang /= np.linalg.norm(tang)
            norm = np.array([-tang[1], tang[0], 0.0])
            center = np.array([xv, yv, 0.0]) + R * norm
            circ = Circle(radius=R, color=GOLD, stroke_width=2.5, stroke_opacity=0.8).move_to(center)
            dot = Dot([xv, yv, 0.0], color=GOLD, radius=0.11)
            lbl = fit_lbl(f"κ = {kappa:.2f}  |  Bán kính cong R = {1.0/kappa:.2f}", 23, GOLD, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(circ, dot, lbl)

        osc = always_redraw(build_osculating)
        self.play(FadeIn(glow_curve(parab, SKY)), FadeIn(osc), run_time=1.0)
        self.play(x_tr.animate.set_value(1.8), run_time=16.0, rate_func=smooth)
        self.play(x_tr.animate.set_value(0.0), run_time=12.0, rate_func=smooth)
        self.wait(6.0)
        clear_stage(self, c1, p1, parab, osc)

        # ACT 2: Hệ khung chuyển động Frenet {T, N, B} (37 -> 74s)
        c2 = act_chip("2 · Hệ Frenet {T, N, B}: Gắn chặt vào chuyển động", MINT)
        p2 = formula_pill("T: Tiếp tuyến  |  N: Pháp tuyến chính  |  B = T × N", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=1.0)

        t_tr = ValueTracker(0.0)
        # 2D projection of 3D helix
        helix_pts = [[2.0 * np.cos(u), -1.6 + 0.25 * u + 0.35 * np.sin(u), 0.0] for u in np.linspace(0, 3.8 * PI, 90)]
        helix = VMobject(color=SKY, stroke_width=3.2).set_points_smoothly(helix_pts)

        def build_frenet():
            u = t_tr.get_value()
            pos = np.array([2.0 * np.cos(u), -1.6 + 0.25 * u + 0.35 * np.sin(u), 0.0])
            T_v = np.array([-2.0 * np.sin(u), 0.25 + 0.35 * np.cos(u), 0.0])
            T_v /= np.linalg.norm(T_v)
            N_v = np.array([-np.cos(u), -0.35 * np.sin(u), 0.0])
            N_v /= np.linalg.norm(N_v)
            B_v = np.array([0.25 * np.sin(u), 0.9, 0.0])
            B_v /= np.linalg.norm(B_v)
            aT = Arrow(pos, pos + 1.15 * T_v, buff=0, color=MINT, stroke_width=4.0)
            aN = Arrow(pos, pos + 1.05 * N_v, buff=0, color=GOLD, stroke_width=4.0)
            aB = Arrow(pos, pos + 0.95 * B_v, buff=0, color=CORAL, stroke_width=4.0)
            dot = Dot(pos, color=WHITE, radius=0.10)
            lbl = fit_lbl("T (xanh) · N (vàng) · B (đỏ) xoay theo đường xoắn", 22, MINT, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(dot, aT, aN, aB, lbl)

        frenet_mob = always_redraw(build_frenet)
        self.play(FadeIn(glow_curve(helix, SKY)), FadeIn(frenet_mob), run_time=1.0)
        self.play(t_tr.animate.set_value(3.5 * PI), run_time=28.0, rate_func=linear)
        self.wait(6.0)
        clear_stage(self, c2, p2, helix, frenet_mob)

        # ACT 3: Độ xoắn τ — Thoát khỏi mặt phẳng (74 -> 111s)
        c3 = act_chip("3 · Độ xoắn τ: Tốc độ đường cong rời khỏi mặt phẳng", GOLD)
        p3 = formula_pill("τ = 0 ⇔ đường cong phẳng  |  τ ≠ 0 ⇔ xoắn vào không gian 3D", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=1.0)

        tau_tr = ValueTracker(0.0)

        def build_torsion():
            tv = tau_tr.get_value()  # 0 = flat circle, 1 = twisted helix
            pts = [[1.75 * np.cos(u), -0.8 + 0.45 * np.sin(u) + tv * 0.22 * u, 0.0] for u in np.linspace(0, 2.8 * PI, 70)]
            c = VMobject(color=GOLD if tv > 0.2 else SKY, stroke_width=3.8).set_points_smoothly(pts)
            lbl = fit_lbl(f"Độ xoắn τ = {tv*0.45:.2f}  ({'Phẳng!' if tv < 0.05 else 'Vặn khỏi mặt phẳng'})", 23, GOLD, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(glow_curve(c, GOLD if tv > 0.2 else SKY), lbl)

        tor_mob = always_redraw(build_torsion)
        self.play(FadeIn(tor_mob), run_time=1.0)
        self.play(tau_tr.animate.set_value(1.0), run_time=16.0, rate_func=smooth)
        self.play(tau_tr.animate.set_value(0.0), run_time=12.0, rate_func=smooth)
        self.wait(6.0)
        clear_stage(self, c3, p3, tor_mob)

        # ACT 4: Công thức Frenet-Serret & Ma trận phản đối xứng (111 -> 148s)
        c4 = act_chip("4 · Công thức Frenet-Serret: Ma trận Phản đối xứng", VIOLET)
        p4 = formula_pill("T' = κN   |   N' = −κT + τB   |   B' = −τN", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=1.0)

        rows = VGroup(
            fit_lbl("dT/ds =         κ N", 27, MINT, max_w=6.0),
            fit_lbl("dN/ds = −κ T        + τ B", 27, GOLD, max_w=6.0),
            fit_lbl("dB/ds =       −τ N", 27, CORAL, max_w=6.0),
        ).arrange(DOWN, buff=0.55).move_to([0, 0.15, 0])
        box = RoundedRectangle(width=6.4, height=3.3, corner_radius=0.25, color=VIOLET, stroke_width=2.5, fill_color="#071f24", fill_opacity=0.8).move_to([0, 0.15, 0])
        sub = fit_lbl("Ma trận hệ số phản đối xứng ⇒ bảo toàn trực chuẩn {T, N, B}", 21, SILVER, max_w=6.3).move_to([0, -2.15, 0])
        self.play(FadeIn(box), FadeIn(rows), FadeIn(sub), run_time=1.5)
        self.wait(33.5)
        clear_stage(self, c4, p4, box, rows, sub)

        # ACT 5: Định lý Cơ bản Đường cong Không gian (148 -> 185s)
        c5 = act_chip("5 · Định lý Cơ bản: (κ(s), τ(s)) là Mã DNA Đường cong", CORAL)
        p5 = formula_pill("Biết κ(s) > 0 và τ(s) ⇒ xác định duy nhất đường cong 3D!", CORAL)
        self.play(FadeIn(c5), FadeIn(p5), run_time=1.0)

        b_left = RoundedRectangle(width=2.7, height=1.5, corner_radius=0.2, color=GOLD, stroke_width=2.5).move_to([-1.8, 0.0, 0])
        b_right = RoundedRectangle(width=2.7, height=1.5, corner_radius=0.2, color=MINT, stroke_width=2.5).move_to([1.8, 0.0, 0])
        t_left = fit_lbl("Cặp hàm\nκ(s), τ(s)", 23, GOLD, max_w=2.4).move_to(b_left)
        t_right = fit_lbl("Đường cong\nγ(s) duy nhất", 23, MINT, max_w=2.4).move_to(b_right)
        arr_dna = Arrow(b_left.get_right(), b_right.get_left(), buff=0.12, color=CORAL, stroke_width=4.0)
        note_dna = fit_lbl("Xê dịch phép quay & tịnh tiến trong R³", 22, SILVER, max_w=6.2).move_to([0, -1.65, 0])
        self.play(FadeIn(b_left), FadeIn(b_right), FadeIn(t_left), FadeIn(t_right), FadeIn(arr_dna), FadeIn(note_dna), run_time=1.5)
        self.wait(34.5)
