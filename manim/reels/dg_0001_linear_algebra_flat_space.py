import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manim import *
import numpy as np
from dg_reel_kit import (
    NAVY, SKY, MINT, GOLD, CORAL, VIOLET, SILVER,
    starfield, make_header, glow_curve, label,
    act_chip, formula_pill, fit_lbl, clear_stage,
)


class LinearAlgebraFlatSpace(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        self.add(starfield())
        self.add(make_header("HÌNH HỌC VI PHÂN · NỀN TẢNG", "Đại Số Tuyến Tính & Không Gian Phẳng"))
        t = ValueTracker(0.0)

        # ACT 1: Không gian vector & Không gian tiếp tuyến phẳng (0 -> 40s)
        c1 = act_chip("1 · Mặt phẳng tiếp tuyến tại một điểm trên mặt cong", SKY)
        p1 = formula_pill("V_p = T_p M  (mỗi điểm có một không gian vector phẳng)", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=1.0)

        t.set_value(0.0)
        arc = ParametricFunction(lambda x: np.array([x, 0.35 * x * x - 1.4, 0]), t_range=[-2.8, 2.8], color=SKY, stroke_width=4)
        glow_arc = glow_curve(arc, SKY)
        tang_line = always_redraw(lambda: Line(
            np.array([-2.6, 0.35 * t.get_value()**2 - 1.4 + 0.7 * t.get_value() * (-2.6 - t.get_value()), 0]),
            np.array([2.6, 0.35 * t.get_value()**2 - 1.4 + 0.7 * t.get_value() * (2.6 - t.get_value()), 0]),
            color=MINT, stroke_width=3,
        ))
        pt = always_redraw(lambda: Dot(np.array([t.get_value(), 0.35 * t.get_value()**2 - 1.4, 0]), color=GOLD, radius=0.10))
        vec_v = always_redraw(lambda: Arrow(
            np.array([t.get_value(), 0.35 * t.get_value()**2 - 1.4, 0]),
            np.array([t.get_value() + 1.2, 0.35 * t.get_value()**2 - 1.4 + 0.7 * t.get_value() * 1.2, 0]),
            color=CORAL, buff=0, stroke_width=5,
        ))
        lbl1 = always_redraw(lambda: fit_lbl(
            f"Tại p = {t.get_value():.2f}: độ dốc = {0.7 * t.get_value():.2f}", 28, GOLD, max_w=6.3
        ).move_to([0, 2.3, 0]))
        self.play(FadeIn(glow_arc), FadeIn(tang_line), FadeIn(pt), FadeIn(vec_v), FadeIn(lbl1), run_time=1.0)
        self.play(t.animate.set_value(1.8), run_time=12.0, rate_func=smooth)
        self.play(t.animate.set_value(-1.5), run_time=12.0, rate_func=smooth)
        self.play(t.animate.set_value(0.8), run_time=8.0, rate_func=smooth)
        self.wait(6.0)
        clear_stage(self, c1, p1, glow_arc, tang_line, pt, vec_v, lbl1)

        # ACT 2: Không gian đối ngẫu α(v) = số vô hướng (40 -> 80s)
        c2 = act_chip("2 · Không gian đối ngẫu V*: Covector đo vector", MINT)
        p2 = formula_pill("α(v) = α₁v₁ + α₂v₂  (bất biến khi đổi cơ sở!)", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=1.0)

        t.set_value(0.4)
        ax = NumberPlane(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=5.2, y_length=5.2,
                         background_line_style={"stroke_color": SKY, "stroke_opacity": 0.16}).move_to([0, -0.3, 0])
        contours = VGroup(*[
            Line(ax.c2p(-2.5, k - 0.5 * (-2.5)), ax.c2p(2.5, k - 0.5 * 2.5), color=MINT, stroke_width=2.2, stroke_opacity=0.65)
            for k in [-2, -1, 0, 1, 2]
        ])
        arrow_v = always_redraw(lambda: Arrow(
            ax.c2p(0, 0),
            ax.c2p(2.0 * np.cos(t.get_value()), 2.0 * np.sin(t.get_value())),
            color=CORAL, buff=0, stroke_width=5,
        ))
        lbl2 = always_redraw(lambda: fit_lbl(
            f"α(v) = v_x + 2v_y ≈ {2.0*np.cos(t.get_value()) + 4.0*np.sin(t.get_value()):.2f} vạch đồng mức",
            26, GOLD, max_w=6.3
        ).move_to([0, 2.5, 0]))
        self.play(FadeIn(ax), FadeIn(contours), FadeIn(arrow_v), FadeIn(lbl2), run_time=1.0)
        self.play(t.animate.set_value(2.8), run_time=16.0, rate_func=smooth)
        self.play(t.animate.set_value(5.5), run_time=16.0, rate_func=smooth)
        self.wait(5.0)
        clear_stage(self, c2, p2, ax, contours, arrow_v, lbl2)

        # ACT 3: Ánh xạ tuyến tính & Tích Tensor (80 -> 118s)
        c3 = act_chip("3 · Ánh xạ tuyến tính biến hình lưới & Tích Tensor", GOLD)
        p3 = formula_pill("T(au + bv) = aT(u) + bT(v)  |  (α ⊗ β)(u, v) = α(u)β(v)", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=1.0)

        t.set_value(0.0)
        grid_lines = always_redraw(lambda: VGroup(*[
            Line(
                np.array([i * 0.7 + t.get_value() * 0.45 * (-2), -1.6 + (-2) * 0.1 * t.get_value(), 0]) + np.array([0, -0.3, 0]),
                np.array([i * 0.7 + t.get_value() * 0.45 * 2, 1.6 + 2 * 0.1 * t.get_value(), 0]) + np.array([0, -0.3, 0]),
                color=SKY, stroke_width=2, stroke_opacity=0.6,
            )
            for i in range(-3, 4)
        ] + [
            Line(
                np.array([-2.1 + t.get_value() * 0.45 * j, j * 0.65 - 0.3, 0]),
                np.array([2.1 + t.get_value() * 0.45 * j, j * 0.65 - 0.3, 0]),
                color=VIOLET, stroke_width=2, stroke_opacity=0.6,
            )
            for j in range(-2, 3)
        ]))
        lbl3 = always_redraw(lambda: fit_lbl(
            f"Biến dạng tuyến tính: {int(t.get_value()*100)}%  (giữ thẳng & song song)",
            26, MINT, max_w=6.3
        ).move_to([0, 2.3, 0]))
        self.play(FadeIn(grid_lines), FadeIn(lbl3), run_time=1.0)
        self.play(t.animate.set_value(1.0), run_time=14.0, rate_func=smooth)
        self.play(t.animate.set_value(-0.8), run_time=14.0, rate_func=smooth)
        self.wait(7.0)
        clear_stage(self, c3, p3, grid_lines, lbl3)

        # ACT 4: Tích vô hướng & Metric đo độ dài, góc (118 -> 154s)
        c4 = act_chip("4 · Metric g_ij: Thước đo độ dài và góc trong không gian", VIOLET)
        p4 = formula_pill("‖v‖² = g(v, v) = Σ g_ij vⁱ vʲ  |  cos θ = g(u,v) / (‖u‖‖v‖)", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=1.0)

        t.set_value(1.0)
        u_vec = Arrow([-2.0, -1.2, 0], [0.5, -1.2, 0], color=SKY, buff=0, stroke_width=5)
        v_vec = always_redraw(lambda: Arrow(
            [-2.0, -1.2, 0],
            [-2.0 + 2.2 * np.cos(t.get_value()), -1.2 + 2.2 * np.sin(t.get_value()), 0],
            color=CORAL, buff=0, stroke_width=5,
        ))
        unit_ellipse = always_redraw(lambda: ParametricFunction(
            lambda th: np.array([1.6 * np.cos(th), 0.9 * np.sin(th) - 0.4, 0]),
            t_range=[0, 2 * np.pi], color=MINT, stroke_width=2.5,
        ))
        lbl4 = always_redraw(lambda: fit_lbl(
            f"Góc θ = {np.degrees(t.get_value()):.0f}°  ⇒  g(u, v) = {2.5*2.2*np.cos(t.get_value()):.2f}",
            28, GOLD, max_w=6.3
        ).move_to([0, 2.3, 0]))
        self.play(FadeIn(u_vec), FadeIn(v_vec), FadeIn(unit_ellipse), FadeIn(lbl4), run_time=1.0)
        self.play(t.animate.set_value(0.25), run_time=12.0, rate_func=smooth)
        self.play(t.animate.set_value(1.57), run_time=12.0, rate_func=smooth)
        self.wait(9.0)
        clear_stage(self, c4, p4, u_vec, v_vec, unit_ellipse, lbl4)

        # ACT 5: Trị riêng & Vector riêng — Phương chính của độ cong (154 -> 185s)
        c5 = act_chip("5 · Trị riêng & Vector riêng: Phương kéo dãn thuần túy", MINT)
        p5 = formula_pill("A v = λ v  ⇒  Tìm phương cong cực đại & cực tiểu!", MINT)
        self.play(FadeIn(c5), FadeIn(p5), run_time=1.0)

        t.set_value(0.0)
        eig1 = Arrow([0, -0.3, 0], [2.4, -0.3, 0], color=GOLD, buff=0, stroke_width=5)
        eig2 = Arrow([0, -0.3, 0], [0, 1.3, 0], color=SKY, buff=0, stroke_width=5)
        rot_vec = always_redraw(lambda: Arrow(
            [0, -0.3, 0],
            [2.2 * np.cos(t.get_value()), -0.3 + 1.1 * np.sin(t.get_value()), 0],
            color=CORAL, buff=0, stroke_width=4,
        ))
        l_e1 = label("λ₁ v₁ (kéo dãn)", 22, GOLD).next_to(eig1, DOWN, buff=0.2)
        l_e2 = label("λ₂ v₂ (co lại)", 22, SKY).next_to(eig2, UP, buff=0.2)
        self.play(FadeIn(eig1), FadeIn(eig2), FadeIn(rot_vec), FadeIn(l_e1), FadeIn(l_e2), run_time=1.0)
        self.play(t.animate.set_value(2 * np.pi), run_time=12.0, rate_func=linear)
        self.wait(25.0)
