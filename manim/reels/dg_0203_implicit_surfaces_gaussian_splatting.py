"""Vertical 9:16 Manim reel: Implicit surfaces (SDF), Eikonal, NeuS, 3D Gaussian Splatting."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
from manim import *
from dg_reel_kit import (
    NAVY, CYAN, TEAL, GOLD, CORAL, VIOLET, MINT, SKY, SILVER,
    SANS, starfield, make_header, fit_lbl, act_chip, formula_pill, clear_stage,
)


class ImplicitSurfacesGaussianSplatting(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        bg = starfield()
        header = make_header("HÌNH HỌC VI PHÂN · HIỆN ĐẠI", "Bề Mặt Ẩn SDF & Gaussian Splatting")
        self.play(FadeIn(bg), FadeIn(header), run_time=1.0)

        self.act1_sdf()
        self.act2_eikonal()
        self.act3_neus()
        self.act4_gaussian_splats()
        self.act5_bridge()

    def act1_sdf(self):
        c1 = act_chip("1 · Hàm Khoảng cách Có dấu SDF: Bề mặt là tập mức f(x) = 0", SKY)
        p1 = formula_pill("SDF(x) < 0: bên trong | SDF = 0: bề mặt | SDF > 0: bên ngoài", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=0.8)

        r_tr = ValueTracker(0.55)
        center = np.array([0.0, -0.35, 0.0])
        R0 = 1.35

        def build_sdf():
            r_probe = r_tr.get_value()
            rings = []
            for rad, col, op in [(0.75, TEAL, 0.35), (1.35, SKY, 0.95), (1.95, VIOLET, 0.35), (2.55, VIOLET, 0.2)]:
                rings.append(Circle(radius=rad, color=col, stroke_width=4.0 if rad == 1.35 else 2.0, stroke_opacity=op).move_to(center))
            fill_in = Circle(radius=R0, color=SKY, fill_color=TEAL, fill_opacity=0.14, stroke_width=0).move_to(center)

            ang = 0.65
            p_pos = center + np.array([r_probe * np.cos(ang), r_probe * np.sin(ang), 0.0])
            p_surf = center + np.array([R0 * np.cos(ang), R0 * np.sin(ang), 0.0])
            dist_line = DashedLine(p_surf, p_pos, color=GOLD, stroke_width=3)
            dot = Dot(p_pos, radius=0.10, color=GOLD)
            sdf_val = r_probe - R0
            region = "Bên trong (< 0)" if sdf_val < -0.05 else ("Bề mặt (= 0)" if abs(sdf_val) <= 0.05 else "Bên ngoài (> 0)")
            lbl = fit_lbl(f"SDF(x) = {sdf_val:+.2f}  |  {region}", size=24, color=GOLD, max_w=6.3).move_to([0, 2.55, 0])
            return VGroup(fill_in, *rings, dist_line, dot, lbl)

        mob = always_redraw(build_sdf)
        self.add(mob)
        self.play(r_tr.animate.set_value(2.45), run_time=12.0, rate_func=linear)
        self.wait(23.1)
        self.remove(mob)
        clear_stage(self, c1, p1)

    def act2_eikonal(self):
        c2 = act_chip("2 · Phương trình Eikonal ||∇f|| = 1 & Pháp tuyến", MINT)
        p2 = formula_pill("||∇SDF(x)|| = 1  ⇒  Gradient ∇SDF chính là pháp tuyến n", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=0.8)

        ang_tr = ValueTracker(0.0)
        center = np.array([0.0, -0.35, 0.0])
        R0 = 1.45

        def build_eikonal():
            a0 = ang_tr.get_value()
            surf = Circle(radius=R0, color=MINT, stroke_width=4.0).move_to(center)
            halo = surf.copy().set_stroke(MINT, 11, opacity=0.18)
            arrows = []
            for k in range(8):
                a = a0 + k * (TAU / 8.0)
                u = np.array([np.cos(a), np.sin(a), 0.0])
                p0 = center + u * R0
                arrows.append(Arrow(p0, p0 + u * 0.85, buff=0, color=GOLD if k == 0 else CYAN, stroke_width=4.5, max_tip_length_to_length_ratio=0.26))
            lbl = fit_lbl("Độ dài mọi vector gradient ||∇f|| = 1.00", size=24, color=GOLD, max_w=6.3).move_to([0, 2.55, 0])
            return VGroup(halo, surf, *arrows, lbl)

        mob = always_redraw(build_eikonal)
        self.add(mob)
        self.play(ang_tr.animate.set_value(TAU / 2), run_time=12.0, rate_func=linear)
        self.wait(23.1)
        self.remove(mob)
        clear_stage(self, c2, p2)

    def act3_neus(self):
        c3 = act_chip("3 · NeuS: Biến SDF = 0 thành Đỉnh Mật độ Thể tích", GOLD)
        p3 = formula_pill("Tia nhìn xuyên qua SDF = 0 ⇒ Trọng số render đạt cực đại", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=0.8)

        t_tr = ValueTracker(0.05)

        def build_neus():
            t = t_tr.get_value()
            # Top: ray hitting surface at x = 0
            surf_line = Line([0, 0.25, 0], [0, 1.95, 0], color=SKY, stroke_width=5)
            ray = Arrow([-2.6, 1.1, 0], [-2.6 + 5.2 * t, 1.1, 0], buff=0, color=GOLD, stroke_width=4.5)
            hit_dot = Dot([0, 1.1, 0], radius=0.09, color=CORAL)
            lbl_s = fit_lbl("Bề mặt SDF = 0", size=21, color=SKY, max_w=2.8).move_to([1.3, 1.75, 0])

            # Bottom: bell-shaped weight graph centered at x = 0
            ax_x = Line([-2.8, -2.0, 0], [2.8, -2.0, 0], color=SILVER, stroke_width=2.0)
            xs = np.linspace(-2.5, -2.5 + 5.0 * t, max(10, int(120 * t)))
            pts = [np.array([x, -2.0 + 1.7 * np.exp(-2.8 * x ** 2), 0.0]) for x in xs]
            bell = VMobject().set_points_smoothly(pts).set_stroke(GOLD, 4.5)
            halo = bell.copy().set_stroke(GOLD, 11, opacity=0.2)
            lbl_b = fit_lbl("Đỉnh mật độ NeuS tại giao điểm SDF = 0", size=23, color=GOLD, max_w=6.3).move_to([0, 2.55, 0])
            return VGroup(surf_line, ray, hit_dot, lbl_s, ax_x, halo, bell, lbl_b)

        mob = always_redraw(build_neus)
        self.add(mob)
        self.play(t_tr.animate.set_value(1.0), run_time=12.0, rate_func=linear)
        self.wait(23.1)
        self.remove(mob)
        clear_stage(self, c3, p3)

    def act4_gaussian_splats(self):
        c4 = act_chip("4 · 3D Gaussian Splatting: Phủ bề mặt bằng Elipxôit dẹt", VIOLET)
        p4 = formula_pill("Mỗi Gaussian G(x) có tâm μ và hiệp phương sai Σ ép dẹt theo tiếp tuyến", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=0.8)

        n_tr = ValueTracker(0.1)
        center = np.array([0.0, -0.35, 0.0])
        R0 = 1.55

        def build_splats():
            prog = n_tr.get_value()
            count = max(3, int(28 * prog))
            ellipses = []
            for k in range(count):
                a = k * (TAU / 28.0)
                pos = center + np.array([R0 * np.cos(a), R0 * np.sin(a), 0.0])
                ell = Ellipse(width=0.58, height=0.20, color=VIOLET if k % 2 == 0 else CYAN, fill_color=VIOLET if k % 2 == 0 else SKY, fill_opacity=0.45, stroke_width=2.0)
                ell.rotate(a + PI / 2.0).move_to(pos)
                ellipses.append(ell)
            lbl = fit_lbl(f"Số lượng elipxôit Gaussian hội tụ: {count} / 28", size=24, color=GOLD, max_w=6.3).move_to([0, 2.55, 0])
            return VGroup(*ellipses, lbl)

        mob = always_redraw(build_splats)
        self.add(mob)
        self.play(n_tr.animate.set_value(1.0), run_time=12.0, rate_func=linear)
        self.wait(23.1)
        self.remove(mob)
        clear_stage(self, c4, p4)

    def act5_bridge(self):
        c5 = act_chip("5 · Cầu nối Cổ điển – Hiện đại: Tiếp tuyến & Pháp tuyến", CORAL)
        p5 = formula_pill("Từ Gauss đến AI 3D: Tiếp tuyến & Pháp tuyến vẫn là ngôn ngữ cốt lõi", CORAL)
        self.play(FadeIn(c5), FadeIn(p5), run_time=0.8)

        items = [
            ("1. Lưới (Mesh): Đa giác rời rạc xấp xỉ mặt phẳng tiếp tuyến", SKY, 1.35),
            ("2. Bề mặt ẩn (SDF / NeuS): Pháp tuyến tính trực tiếp từ ∇f", GOLD, -0.30),
            ("3. Gaussian Splatting: Ép dẹt elipxôit dọc theo tiếp tuyến", MINT, -1.95),
        ]
        cards = []
        for text, col, y in items:
            t = fit_lbl(text, size=23, color=WHITE, max_w=6.1)
            b = RoundedRectangle(width=6.6, height=1.1, corner_radius=0.22, color=col, fill_color="#071f24", fill_opacity=0.92, stroke_width=2.2).move_to([0, y, 0])
            t.move_to(b)
            cards.append(VGroup(b, t))

        for cd in cards:
            self.play(FadeIn(cd, shift=UP * 0.2), run_time=1.0)
            self.wait(2.5)
        self.wait(24.6)
        clear_stage(self, c5, p5, *cards)
