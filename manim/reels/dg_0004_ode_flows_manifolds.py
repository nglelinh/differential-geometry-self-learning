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


class OdeFlowsManifolds(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        self.add(starfield())
        self.add(make_header("HÌNH HỌC VI PHÂN · ĐỘNG LỰC", "Phương Trình Vi Phân & Dòng Chảy"))
        t = ValueTracker(0.0)

        # ACT 1: Trường vector & Bài toán Cauchy (0 -> 42s)
        c1 = act_chip("1 · Bài toán Cauchy: Một điểm đầu + Trường vector ⇒ Quỹ đạo", SKY)
        p1 = formula_pill("dx/dt = f(t, x),   x(0) = x₀  (đi theo mũi tên vận tốc!)", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=1.0)

        t.set_value(0.0)
        arrows = VGroup(*[
            Arrow(
                [x, y - 0.3, 0],
                [x + 0.35 * (-y), y - 0.3 + 0.35 * x, 0],
                color=SKY, stroke_width=2.2, buff=0, max_tip_length_to_length_ratio=0.25,
            ).set_opacity(0.65)
            for x in np.linspace(-2.0, 2.0, 5)
            for y in np.linspace(-1.6, 1.6, 5)
            if abs(x) + abs(y) > 0.2
        ])
        trail = always_redraw(lambda: ParametricFunction(
            lambda th: np.array([1.7 * np.cos(th), 1.7 * np.sin(th) - 0.3, 0]),
            t_range=[0, max(0.05, t.get_value())], color=GOLD, stroke_width=4,
        ))
        dot_p = always_redraw(lambda: Dot(
            [1.7 * np.cos(t.get_value()), 1.7 * np.sin(t.get_value()) - 0.3, 0],
            color=CORAL, radius=0.11,
        ))
        lbl1 = always_redraw(lambda: fit_lbl(
            f"Thời gian t = {t.get_value():.2f} s  (đường cong tích phân quay đều)",
            26, GOLD, max_w=6.3
        ).move_to([0, 2.3, 0]))
        self.play(FadeIn(arrows), FadeIn(trail), FadeIn(dot_p), FadeIn(lbl1), run_time=1.0)
        self.play(t.animate.set_value(2 * np.pi), run_time=30.0, rate_func=linear)
        self.wait(8.0)
        clear_stage(self, c1, p1, arrows, trail, dot_p, lbl1)

        # ACT 2: Định lý Picard-Lindelöf & Điều kiện Lipschitz (42 -> 82s)
        c2 = act_chip("2 · Picard–Lindelöf: Điều kiện Lipschitz cấm quỹ đạo cắt nhau", MINT)
        p2 = formula_pill("‖f(x) − f(y)‖ ≤ L ‖x − y‖  ⇒  Nghiệm TỒN TẠI & DUY NHẤT!", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=1.0)

        t.set_value(0.0)
        c_ok = Circle(radius=1.5, color=MINT, stroke_width=3.5).move_to([0, -0.3, 0])
        c_in = Circle(radius=0.8, color=SKY, stroke_width=3.5).move_to([0, -0.3, 0])
        lbl2 = fit_lbl("Các quỹ đạo không bao giờ cắt nhau tại cùng một thời điểm!", 24, MINT, max_w=6.3).move_to([0, 2.3, 0])
        warn = fit_lbl("Nếu không có Lipschitz (như y' = 3y^(2/3)), nhiều nhánh tách ra từ 0!", 23, CORAL, max_w=6.3).move_to([0, -2.3, 0])
        self.play(FadeIn(c_ok), FadeIn(c_in), FadeIn(lbl2), FadeIn(warn), run_time=1.5)
        self.wait(36.0)
        clear_stage(self, c2, p2, c_ok, c_in, lbl2, warn)

        # ACT 3: Phương trình cấp 2 & Không gian pha (82 -> 120s)
        c3 = act_chip("3 · Phương trình cấp 2 → Hệ cấp 1 trên Mặt phẳng Pha", GOLD)
        p3 = formula_pill("x'' = −x  ⇔  (x' = v,  v' = −x)  (đưa về trường vector bậc nhất!)", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=1.0)

        t.set_value(0.0)
        phase_circle = always_redraw(lambda: ParametricFunction(
            lambda th: np.array([1.6 * np.exp(-0.08 * th) * np.cos(th), 1.6 * np.exp(-0.08 * th) * np.sin(th) - 0.3, 0]),
            t_range=[0, max(0.05, t.get_value())], color=GOLD, stroke_width=4,
        ))
        pt_ph = always_redraw(lambda: Dot(
            [1.6 * np.exp(-0.08 * t.get_value()) * np.cos(t.get_value()),
             1.6 * np.exp(-0.08 * t.get_value()) * np.sin(t.get_value()) - 0.3, 0],
            color=CORAL, radius=0.10,
        ))
        lbl3 = fit_lbl("Mặt phẳng pha (vị trí x, vận tốc v): xoáy dần về cân bằng", 24, GOLD, max_w=6.3).move_to([0, 2.3, 0])
        self.play(FadeIn(phase_circle), FadeIn(pt_ph), FadeIn(lbl3), run_time=1.0)
        self.play(t.animate.set_value(3.5 * np.pi), run_time=28.0, rate_func=linear)
        self.wait(6.0)
        clear_stage(self, c3, p3, phase_circle, pt_ph, lbl3)

        # ACT 4: Dòng chảy φ_t (Flow) của trường vector trên đa tạp (120 -> 158s)
        c4 = act_chip("4 · Dòng chảy φ_t: Trượt đồng loạt cả vùng không gian theo thời gian", VIOLET)
        p4 = formula_pill("φ_{t+s}(x) = φ_t(φ_s(x))  |  Nhóm đồng phôi 1 tham số!", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=1.0)

        t.set_value(0.0)
        swarm = always_redraw(lambda: VGroup(*[
            Dot(
                [
                    (1.1 + 0.35 * i) * np.cos(0.4 * j + t.get_value()),
                    (1.1 + 0.35 * i) * np.sin(0.4 * j + t.get_value()) - 0.3,
                    0,
                ],
                color=MINT if i == 1 else SKY, radius=0.08,
            )
            for i in range(3)
            for j in range(5)
        ]))
        lbl4 = always_redraw(lambda: fit_lbl(
            f"Thời gian trôi t = {t.get_value():.2f}  ⇒  Cả đám điểm cùng trôi mượt!",
            26, MINT, max_w=6.3
        ).move_to([0, 2.3, 0]))
        self.play(FadeIn(swarm), FadeIn(lbl4), run_time=1.0)
        self.play(t.animate.set_value(3.0), run_time=26.0, rate_func=linear)
        self.wait(8.0)
        clear_stage(self, c4, p4, swarm, lbl4)

        # ACT 5: Cầu nối tới Đường trắc địa & Đạo hàm Lie (158 -> 185s)
        c5 = act_chip("5 · Cầu nối Hình học Vi phân: Đường trắc địa & Đạo hàm Lie", MINT)
        p5 = formula_pill("Đường thẳng trên mặt cong (Geodesic) = Nghiệm của hệ PTVP cấp 2!", MINT)
        self.play(FadeIn(c5), FadeIn(p5), run_time=1.0)
        box = RoundedRectangle(width=5.9, height=2.1, corner_radius=0.25, color=MINT, stroke_width=3).move_to([0, -0.3, 0])
        txt = fit_lbl("Mọi đường trắc địa, dòng chảy đối xứng\nvà tiến hóa độ cong Ricci đều là PTVP!", 26, GOLD, max_w=5.5).move_to(box)
        self.play(FadeIn(box), FadeIn(txt), run_time=1.5)
        self.wait(25.0)
