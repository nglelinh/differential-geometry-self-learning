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


class MultivariableCalculusJacobian(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        self.add(starfield())
        self.add(make_header("HÌNH HỌC VI PHÂN · ĐẠO HÀM", "Giải Tích Đa Biến & Ma Trận Jacobian"))
        t = ValueTracker(0.0)

        # ACT 1: Xấp xỉ tuyến tính cục bộ (0 -> 42s)
        c1 = act_chip("1 · Đạo hàm đa biến = Ánh xạ tuyến tính xấp xỉ cục bộ", SKY)
        p1 = formula_pill("f(p + h) ≈ f(p) + J_f(p) · h", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=1.0)

        t.set_value(0.0)
        grid_curved = always_redraw(lambda: VGroup(*[
            ParametricFunction(
                lambda s, i=i: np.array([
                    s + 0.12 * t.get_value() * (s**2 - (i*0.6)**2),
                    i*0.6 + 0.12 * t.get_value() * (2 * s * i * 0.6) - 0.3,
                    0
                ]),
                t_range=[-2.0, 2.0], color=SKY, stroke_width=2.2, stroke_opacity=0.75,
            )
            for i in range(-2, 3)
        ] + [
            ParametricFunction(
                lambda s, i=i: np.array([
                    i*0.6 + 0.12 * t.get_value() * ((i*0.6)**2 - s**2),
                    s + 0.12 * t.get_value() * (2 * i * 0.6 * s) - 0.3,
                    0
                ]),
                t_range=[-1.5, 1.5], color=VIOLET, stroke_width=2.2, stroke_opacity=0.75,
            )
            for i in range(-2, 3)
        ]))
        lbl1 = always_redraw(lambda: fit_lbl(
            f"Độ cong ánh xạ: {int(t.get_value()*100)}%  (phóng to gần điểm p → lưới phẳng!)",
            25, GOLD, max_w=6.3
        ).move_to([0, 2.3, 0]))
        self.play(FadeIn(grid_curved), FadeIn(lbl1), run_time=1.0)
        self.play(t.animate.set_value(1.0), run_time=15.0, rate_func=smooth)
        self.play(t.animate.set_value(0.1), run_time=15.0, rate_func=smooth)
        self.wait(8.0)
        clear_stage(self, c1, p1, grid_curved, lbl1)

        # ACT 2: Định thức Jacobian = Hệ số co giãn diện tích (42 -> 82s)
        c2 = act_chip("2 · Định thức Jacobian det(J_f): Tỉ lệ phồng/co diện tích", MINT)
        p2 = formula_pill("dA' = |det J_f| dA   (tọa độ cực: det J = r)", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=1.0)

        t.set_value(1.0)
        sq = always_redraw(lambda: Polygon(
            [-1.2, -1.3, 0],
            [-1.2 + 1.4 * t.get_value(), -1.3 + 0.3 * (t.get_value() - 1.0), 0],
            [-1.2 + 1.4 * t.get_value() + 0.4 * (t.get_value() - 1.0), -1.3 + 1.4 * (0.7 + 0.4 * t.get_value()), 0],
            [-1.2 + 0.4 * (t.get_value() - 1.0), -1.3 + 1.4 * (0.7 + 0.4 * t.get_value()) - 0.3 * (t.get_value() - 1.0), 0],
            color=MINT, fill_color=MINT, fill_opacity=0.28, stroke_width=3,
        ))
        lbl2 = always_redraw(lambda: fit_lbl(
            f"Hệ số Jacobian |det J| = {1.0 * t.get_value() * (0.7 + 0.4 * t.get_value()):.2f}×",
            28, GOLD, max_w=6.3
        ).move_to([0, 2.3, 0]))
        self.play(FadeIn(sq), FadeIn(lbl2), run_time=1.0)
        self.play(t.animate.set_value(2.0), run_time=14.0, rate_func=smooth)
        self.play(t.animate.set_value(0.6), run_time=14.0, rate_func=smooth)
        self.wait(8.0)
        clear_stage(self, c2, p2, sq, lbl2)

        # ACT 3: Định lý Hàm Ngược (det J ≠ 0 ⇒ khả nghịch cục bộ) (82 -> 120s)
        c3 = act_chip("3 · Định lý Hàm Ngược: det J_f(p) ≠ 0 ⇒ Khả nghịch cục bộ", GOLD)
        p3 = formula_pill("det J_f(p) ≠ 0  ⇔  Đổi tọa độ trơn hai chiều tại lân cận p", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=1.0)

        t.set_value(1.0)
        loop_curve = always_redraw(lambda: ParametricFunction(
            lambda s: np.array([1.8 * np.cos(s), 1.3 * t.get_value() * np.sin(s) - 0.4, 0]),
            t_range=[0, 2 * np.pi], color=GOLD, stroke_width=4,
        ))
        lbl3 = always_redraw(lambda: fit_lbl(
            f"Hệ số det J = {t.get_value():.2f}  " + ("(Khả nghịch 1-1!)" if abs(t.get_value()) > 0.15 else "(SUY BIẾN: gập dính!)"),
            26, MINT if abs(t.get_value()) > 0.15 else CORAL, max_w=6.3
        ).move_to([0, 2.3, 0]))
        self.play(FadeIn(loop_curve), FadeIn(lbl3), run_time=1.0)
        self.play(t.animate.set_value(0.02), run_time=14.0, rate_func=smooth)
        self.play(t.animate.set_value(1.1), run_time=14.0, rate_func=smooth)
        self.wait(7.0)
        clear_stage(self, c3, p3, loop_curve, lbl3)

        # ACT 4: Định lý Hàm Ẩn — Cắt lát mặt mức thành đồ thị hàm số (120 -> 156s)
        c4 = act_chip("4 · Định lý Hàm Ẩn: Phương trình F(x, y) = 0 vẽ đường cong", VIOLET)
        p4 = formula_pill("∂F/∂y ≠ 0  ⇒  Giải được y = g(x) với g'(x) = −(∂F/∂x)/(∂F/∂y)", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=1.0)

        t.set_value(-1.3)
        circle = Circle(radius=1.7, color=SKY, stroke_width=4).move_to([0, -0.3, 0])
        pt_c = always_redraw(lambda: Dot(
            [1.7 * np.cos(t.get_value()), -0.3 + 1.7 * np.sin(t.get_value()), 0],
            color=GOLD, radius=0.10,
        ))
        lbl4 = always_redraw(lambda: fit_lbl(
            f"sin θ = {np.sin(t.get_value()):.2f}  " + ("⇒ Viết được y = g(x)" if abs(np.sin(t.get_value())) > 0.2 else "⇒ Tiếp tuyến đứng (∂F/∂y = 0)!"),
            25, MINT if abs(np.sin(t.get_value())) > 0.2 else CORAL, max_w=6.3
        ).move_to([0, 2.3, 0]))
        self.play(FadeIn(circle), FadeIn(pt_c), FadeIn(lbl4), run_time=1.0)
        self.play(t.animate.set_value(0.0), run_time=14.0, rate_func=smooth)
        self.play(t.animate.set_value(1.2), run_time=12.0, rate_func=smooth)
        self.wait(6.0)
        clear_stage(self, c4, p4, circle, pt_c, lbl4)

        # ACT 5: Quy tắc Chuỗi = Nhân ma trận Jacobian (156 -> 185s)
        c5 = act_chip("5 · Quy tắc Chuỗi: Hợp hàm = Nhân ma trận Jacobian", MINT)
        p5 = formula_pill("J_{g ∘ f}(p) = J_g(f(p)) · J_f(p)", MINT)
        self.play(FadeIn(c5), FadeIn(p5), run_time=1.0)

        b1 = RoundedRectangle(width=1.7, height=1.1, corner_radius=0.18, color=SKY, stroke_width=2.5).move_to([-2.1, -0.2, 0])
        b2 = RoundedRectangle(width=1.7, height=1.1, corner_radius=0.18, color=GOLD, stroke_width=2.5).move_to([0.0, -0.2, 0])
        b3 = RoundedRectangle(width=1.7, height=1.1, corner_radius=0.18, color=MINT, stroke_width=2.5).move_to([2.1, -0.2, 0])
        t1 = label("Miền U", 22, SKY).move_to(b1)
        t2 = label("Miền V", 22, GOLD).move_to(b2)
        t3 = label("Miền W", 22, MINT).move_to(b3)
        a1 = Arrow(b1.get_right(), b2.get_left(), buff=0.08, color=SILVER)
        a2 = Arrow(b2.get_right(), b3.get_left(), buff=0.08, color=SILVER)
        l_j1 = label("J_f", 22, GOLD).move_to([a1.get_center()[0], 0.72, 0])
        l_j2 = label("J_g", 22, MINT).move_to([a2.get_center()[0], 0.72, 0])
        self.play(FadeIn(b1), FadeIn(b2), FadeIn(b3), FadeIn(t1), FadeIn(t2), FadeIn(t3),
                  FadeIn(a1), FadeIn(a2), FadeIn(l_j1), FadeIn(l_j2), run_time=1.5)
        self.wait(30.0)
