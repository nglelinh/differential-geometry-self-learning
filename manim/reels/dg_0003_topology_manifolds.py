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


class TopologyManifolds(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        self.add(starfield())
        self.add(make_header("HÌNH HỌC VI PHÂN · TÔ-PÔ", "Tô-pô Đại Cương & Đa Tạp"))
        t = ValueTracker(0.0)

        # ACT 1: Phép đồng phôi — Biến dạng liên tục không xé rách (0 -> 42s)
        c1 = act_chip("1 · Tô-pô: Biến dạng liên tục không xé rách hay dán dính", SKY)
        p1 = formula_pill("Đồng phôi (Homeomorphism): song ánh liên tục, nghịch đảo liên tục", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=1.0)

        t.set_value(0.0)
        morph_shape = always_redraw(lambda: ParametricFunction(
            lambda s: np.array([
                (1 - t.get_value()) * (1.8 * np.cos(s)) + t.get_value() * (1.8 * np.sign(np.cos(s)) * abs(np.cos(s))**0.3),
                (1 - t.get_value()) * (1.8 * np.sin(s)) + t.get_value() * (1.8 * np.sign(np.sin(s)) * abs(np.sin(s))**0.3) - 0.3,
                0
            ]),
            t_range=[0, 2 * np.pi], color=SKY, stroke_width=4,
        ))
        lbl1 = always_redraw(lambda: fit_lbl(
            f"Biến dạng Hình tròn ↔ Hình vuông: {int(t.get_value()*100)}% (cùng 1 bất biến tô-pô!)",
            25, GOLD, max_w=6.3
        ).move_to([0, 2.3, 0]))
        self.play(FadeIn(morph_shape), FadeIn(lbl1), run_time=1.0)
        self.play(t.animate.set_value(1.0), run_time=15.0, rate_func=smooth)
        self.play(t.animate.set_value(0.0), run_time=15.0, rate_func=smooth)
        self.wait(8.0)
        clear_stage(self, c1, p1, morph_shape, lbl1)

        # ACT 2: Tập mở (Open Sets) & Lân cận (42 -> 80s)
        c2 = act_chip("2 · Tập mở: Định nghĩa tính gần gũi không cần thước đo", MINT)
        p2 = formula_pill("f liên tục  ⇔  Nghịch ảnh của mọi tập mở là một tập mở", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=1.0)

        t.set_value(0.6)
        open_ball = always_redraw(lambda: DashedVMobject(
            Circle(radius=t.get_value(), color=MINT, stroke_width=3.5).move_to([0, -0.3, 0]),
            num_dashes=28,
        ))
        center_pt = Dot([0, -0.3, 0], color=GOLD, radius=0.09)
        lbl2 = always_redraw(lambda: fit_lbl(
            f"Lân cận mở bán kính ε = {t.get_value():.2f}  (không chứa biên ⇒ luôn còn chỗ thở)",
            24, MINT, max_w=6.3
        ).move_to([0, 2.3, 0]))
        self.play(FadeIn(open_ball), FadeIn(center_pt), FadeIn(lbl2), run_time=1.0)
        self.play(t.animate.set_value(1.9), run_time=13.0, rate_func=smooth)
        self.play(t.animate.set_value(0.5), run_time=13.0, rate_func=smooth)
        self.wait(8.0)
        clear_stage(self, c2, p2, open_ball, center_pt, lbl2)

        # ACT 3: Bất biến Tô-pô: Số lỗ (Genus), Hausdorff, Compact (80 -> 118s)
        c3 = act_chip("3 · Bất biến Tô-pô: Số lỗ (Genus), Hausdorff & Compact", GOLD)
        p3 = formula_pill("Mặt cầu S² (0 lỗ) ≠ Mặt xuyến T² (1 lỗ) ≠ Hai vòng tròn (2 thành phần)", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=1.0)

        s2 = Circle(radius=1.0, color=SKY, stroke_width=4).move_to([-1.7, 0.0, 0])
        t2_out = Ellipse(width=2.4, height=1.5, color=GOLD, stroke_width=4).move_to([1.6, 0.0, 0])
        t2_in = Ellipse(width=0.8, height=0.4, color=GOLD, stroke_width=3.5).move_to([1.6, 0.0, 0])
        ls2 = label("S² (g = 0)", 24, SKY).next_to(s2, DOWN, buff=0.3)
        lt2 = label("T² (g = 1)", 24, GOLD).next_to(t2_out, DOWN, buff=0.55)
        l_haus = fit_lbl("Hausdorff: 2 điểm phân biệt luôn tách được bởi 2 tập mở rời nhau", 23, SILVER, max_w=6.2).move_to([0, -2.1, 0])
        self.play(FadeIn(s2), FadeIn(t2_out), FadeIn(t2_in), FadeIn(ls2), FadeIn(lt2), FadeIn(l_haus), run_time=1.5)
        self.wait(34.0)
        clear_stage(self, c3, p3, s2, t2_out, t2_in, ls2, lt2, l_haus)

        # ACT 4: Đa tạp (Manifold) & Tập bản đồ (Atlas) trên mặt cầu (118 -> 158s)
        c4 = act_chip("4 · Đa tạp M: Cục bộ giống ℝⁿ, toàn cục ghép từ nhiều bản đồ", VIOLET)
        p4 = formula_pill("Bản đồ φ_α : U_α → ℝⁿ  |  Chuyển bản đồ φ_β ∘ φ_α⁻¹ trơn C^∞", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=1.0)

        t.set_value(0.0)
        sphere = Circle(radius=1.5, color=SKY, stroke_width=4).move_to([0, 0.5, 0])
        plane_map = RoundedRectangle(width=4.6, height=1.6, corner_radius=0.2, color=MINT, stroke_width=3).move_to([0, -2.0, 0])
        proj_ray = always_redraw(lambda: Line(
            [0, 2.0, 0],
            [1.9 * np.cos(t.get_value()), -2.0 + 0.4 * np.sin(t.get_value()), 0],
            color=GOLD, stroke_width=2.5,
        ))
        lbl4 = fit_lbl("Chiếu nổi từ cực Bắc phủ S² \\ {N} lên mặt phẳng ℝ²", 24, GOLD, max_w=6.3).move_to([0, 2.4, 0])
        self.play(FadeIn(sphere), FadeIn(plane_map), FadeIn(proj_ray), FadeIn(lbl4), run_time=1.0)
        self.play(t.animate.set_value(2 * np.pi), run_time=24.0, rate_func=linear)
        self.wait(10.0)
        clear_stage(self, c4, p4, sphere, plane_map, proj_ray, lbl4)

        # ACT 5: Tổng kết — Trái Đất phẳng cục bộ (158 -> 185s)
        c5 = act_chip("5 · Ý nghĩa: Không gian cong nhưng cục bộ phẳng để làm Giải tích!", MINT)
        p5 = formula_pill("Đa tạp = Không gian Tô-pô Hausdorff + Atlas các bản đồ ℝⁿ", MINT)
        self.play(FadeIn(c5), FadeIn(p5), run_time=1.0)
        box = RoundedRectangle(width=5.9, height=2.2, corner_radius=0.25, color=MINT, stroke_width=3).move_to([0, -0.3, 0])
        txt = fit_lbl("Mỗi bản đồ biến vùng cong thành ℝⁿ\nđể lấy đạo hàm, tích phân và đo độ cong!", 27, GOLD, max_w=5.5).move_to(box)
        self.play(FadeIn(box), FadeIn(txt), run_time=1.5)
        self.wait(30.0)
