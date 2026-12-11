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


class CovectorsDualSpace(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        self.add(starfield())
        self.add(make_header("HÌNH HỌC VI PHÂN · ĐỐI NGẪU", "Covector & Không Gian Đối Ngẫu"))
        t = ValueTracker(0.0)

        # ACT 1: Ba cách nhìn về Covector (0 -> 42s)
        c1 = act_chip("1 · Covector là thước đo theo từng vạch đồng mức", SKY)
        p1 = formula_pill("α : V → ℝ  (tuyến tính)  |  α(v) = số vạch bị xuyên qua", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=1.0)

        t.set_value(0.3)
        lines = VGroup(*[
            Line([-2.8, -0.3 + k * 0.55, 0], [2.8, -0.3 + k * 0.55, 0], color=SKY, stroke_width=2.0, stroke_opacity=0.6)
            for k in range(-3, 4)
        ])
        vec_v = always_redraw(lambda: Arrow(
            [0, -0.3, 0],
            [2.1 * np.cos(t.get_value()), -0.3 + 2.1 * np.sin(t.get_value()), 0],
            color=CORAL, buff=0, stroke_width=5,
        ))
        lbl1 = always_redraw(lambda: fit_lbl(
            f"Số vạch đồng mức xuyên qua: α(v) = {2.1 * np.sin(t.get_value()) / 0.55:.2f}",
            28, GOLD, max_w=6.3
        ).move_to([0, 2.3, 0]))
        self.play(FadeIn(lines), FadeIn(vec_v), FadeIn(lbl1), run_time=1.0)
        self.play(t.animate.set_value(1.57), run_time=13.0, rate_func=smooth)
        self.play(t.animate.set_value(-1.2), run_time=14.0, rate_func=smooth)
        self.wait(8.0)
        clear_stage(self, c1, p1, lines, vec_v, lbl1)

        # ACT 2: Cơ sở đối ngẫu δⁱ_j (42 -> 80s)
        c2 = act_chip("2 · Cơ sở đối ngẫu: mỗi eʲ chỉ đo đúng thành phần thứ j", MINT)
        p2 = formula_pill("eⁱ(e_j) = δⁱ_j  (bằng 1 nếu i = j, bằng 0 nếu i ≠ j)", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=1.0)

        t.set_value(0.0)
        e1 = Arrow([-1.8, -1.2, 0], [0.4, -1.2, 0], color=SKY, buff=0, stroke_width=5)
        e2 = Arrow([-1.8, -1.2, 0], [-1.8, 1.0, 0], color=VIOLET, buff=0, stroke_width=5)
        v_probe = always_redraw(lambda: Arrow(
            [-1.8, -1.2, 0],
            [-1.8 + 2.2 * np.cos(t.get_value()), -1.2 + 2.2 * np.sin(t.get_value()), 0],
            color=GOLD, buff=0, stroke_width=5,
        ))
        proj_x = always_redraw(lambda: DashedLine(
            [-1.8 + 2.2 * np.cos(t.get_value()), -1.2 + 2.2 * np.sin(t.get_value()), 0],
            [-1.8 + 2.2 * np.cos(t.get_value()), -1.2, 0],
            color=MINT, stroke_width=2.5,
        ))
        lbl2 = always_redraw(lambda: fit_lbl(
            f"e¹(v) = {2.2*np.cos(t.get_value()):.2f}   |   e²(v) = {2.2*np.sin(t.get_value()):.2f}",
            28, MINT, max_w=6.3
        ).move_to([0, 2.3, 0]))
        self.play(FadeIn(e1), FadeIn(e2), FadeIn(v_probe), FadeIn(proj_x), FadeIn(lbl2), run_time=1.0)
        self.play(t.animate.set_value(1.3), run_time=14.0, rate_func=smooth)
        self.play(t.animate.set_value(0.3), run_time=14.0, rate_func=smooth)
        self.wait(6.0)
        clear_stage(self, c2, p2, e1, e2, v_probe, proj_x, lbl2)

        # ACT 3: Hiệp biến vs Phản biến khi đổi đơn vị (80 -> 118s)
        c3 = act_chip("3 · Đổi đơn vị: Vector phản biến, Covector hiệp biến", GOLD)
        p3 = formula_pill("e' = λ e  ⇒  v' = v / λ (phản biến)  &  α' = λ α (hiệp biến)", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=1.0)

        t.set_value(1.0)
        ruler_bar = always_redraw(lambda: Line(
            [-2.5, -0.5, 0], [-2.5 + 2.0 * t.get_value(), -0.5, 0], color=SKY, stroke_width=6
        ))
        lbl_unit = always_redraw(lambda: fit_lbl(
            f"Độ dài đơn vị thước λ = {t.get_value():.2f}  ⇒  Tọa độ v' = {4.0 / t.get_value():.2f},  α' = {2.0 * t.get_value():.2f}",
            25, GOLD, max_w=6.3
        ).move_to([0, 2.2, 0]))
        inv_box = always_redraw(lambda: fit_lbl(
            f"Tích bất biến: α' · v' = {(2.0*t.get_value()) * (4.0/t.get_value()):.2f}  (KHÔNG ĐỔI!)",
            28, MINT, max_w=6.3
        ).move_to([0, -2.0, 0]))
        self.play(FadeIn(ruler_bar), FadeIn(lbl_unit), FadeIn(inv_box), run_time=1.0)
        self.play(t.animate.set_value(2.5), run_time=14.0, rate_func=smooth)
        self.play(t.animate.set_value(0.6), run_time=14.0, rate_func=smooth)
        self.wait(6.0)
        clear_stage(self, c3, p3, ruler_bar, lbl_unit, inv_box)

        # ACT 4: Vi phân df (Covector tự nhiên) vs Gradient ∇f (phụ thuộc metric) (118 -> 158s)
        c4 = act_chip("4 · Vi phân df không cần metric, Gradient ∇f cần metric", VIOLET)
        p4 = formula_pill("df(v) = v(f)  (tự nhiên)   |   ∇f = g⁻¹(df)  (cần metric g)", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=1.0)

        t.set_value(1.0)
        contours4 = VGroup(*[
            Line([-2.5, -1.6 + k * 0.65, 0], [2.5, -1.6 + k * 0.65, 0], color=SKY, stroke_width=2, stroke_opacity=0.55)
            for k in range(5)
        ])
        df_lbl = label("df: chồng đường đồng mức cố định", 24, MINT).move_to([0, 2.2, 0])
        grad_arrow = always_redraw(lambda: Arrow(
            [0, -0.3, 0],
            [0.9 * (t.get_value() - 1.0), -0.3 + 1.8 / t.get_value(), 0],
            color=CORAL, buff=0, stroke_width=5,
        ))
        grad_lbl = always_redraw(lambda: fit_lbl(
            f"Khi méo thước metric (g_yy = {t.get_value():.2f}), hướng ∇f bị lệch!",
            25, CORAL, max_w=6.3
        ).move_to([0, -2.2, 0]))
        self.play(FadeIn(contours4), FadeIn(df_lbl), FadeIn(grad_arrow), FadeIn(grad_lbl), run_time=1.0)
        self.play(t.animate.set_value(2.2), run_time=15.0, rate_func=smooth)
        self.play(t.animate.set_value(0.7), run_time=15.0, rate_func=smooth)
        self.wait(6.0)
        clear_stage(self, c4, p4, contours4, df_lbl, grad_arrow, grad_lbl)

        # ACT 5: Tổng kết (158 -> 185s)
        c5 = act_chip("5 · Phân thớ đối tiếp tuyến T*M — Sân chơi Cơ học & Hình học", MINT)
        p5 = formula_pill("Vận tốc nằm trong T_p M  |  Động lượng & Vi phân df nằm trong T*_p M", MINT)
        self.play(FadeIn(c5), FadeIn(p5), run_time=1.0)
        box_v = RoundedRectangle(width=5.8, height=1.2, corner_radius=0.2, color=SKY, stroke_width=2.5).move_to([0, 0.8, 0])
        txt_v = fit_lbl("Vector v ∈ T_p M  (phản biến, hướng chuyển động)", 24, SKY, max_w=5.5).move_to(box_v)
        box_c = RoundedRectangle(width=5.8, height=1.2, corner_radius=0.2, color=GOLD, stroke_width=2.5).move_to([0, -1.0, 0])
        txt_c = fit_lbl("Covector α ∈ T*_p M  (hiệp biến, vạch đồng mức đo)", 24, GOLD, max_w=5.5).move_to(box_c)
        self.play(FadeIn(box_v), FadeIn(txt_v), FadeIn(box_c), FadeIn(txt_c), run_time=1.5)
        self.wait(30.0)
