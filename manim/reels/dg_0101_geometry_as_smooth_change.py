import sys
sys.path.insert(0, "manim/reels")
from manim import *
import numpy as np
from dg_reel_kit import (
    NAVY, SKY, GOLD, MINT, CORAL, VIOLET, SILVER, CYAN, PINK, TEAL,
    starfield, make_header, act_chip, formula_pill, fit_lbl, label, glow_curve, clear_stage,
)

config.background_color = NAVY


class GeometryAsSmoothChange(Scene):
    def construct(self):
        self.add(starfield())
        self.add(make_header("HÌNH HỌC VI PHÂN · KHỞI ĐẦU", "Biến Đổi Trơn & Độ Cong"))

        # ACT 1: Euclid phẳng vs Mặt cong (0 -> 37s)
        c1 = act_chip("1 · Từ Euclid phẳng đến Thế giới Cong", SKY)
        p1 = formula_pill("Phẳng: tổng góc = 180°  |  Mặt cầu: tổng góc > 180°", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=1.0)

        t = ValueTracker(0.0)

        def build_tri():
            k = t.get_value()  # 0 = flat, 1 = curved
            # Triangle vertices
            A = np.array([0.0, 1.4, 0.0])
            B = np.array([-1.6, -1.2, 0.0])
            C = np.array([1.6, -1.2, 0.0])
            # Bulge outward as k grows to mimic spherical triangle
            def arc_edge(p0, p1, outward):
                pts = []
                for s in np.linspace(0, 1, 24):
                    mid = (1 - s) * p0 + s * p1
                    bulge = k * 0.42 * np.sin(np.pi * s) * outward
                    pts.append(mid + bulge)
                m = VMobject(color=SKY if k < 0.5 else GOLD, stroke_width=3.5)
                m.set_points_smoothly(pts)
                return m

            center = (A + B + C) / 3.0
            e1 = arc_edge(A, B, (A + B) / 2 - center)
            e2 = arc_edge(B, C, (B + C) / 2 - center)
            e3 = arc_edge(C, A, (C + A) / 2 - center)
            ang = int(round(180 + 42 * k))
            lbl = fit_lbl(f"Tổng 3 góc tam giác = {ang}°", 24, GOLD if k > 0.3 else SKY, max_w=6.2).move_to([0, 2.35, 0])
            return VGroup(e1, e2, e3, lbl)

        tri = always_redraw(build_tri)
        self.play(FadeIn(tri), run_time=1.0)
        self.play(t.animate.set_value(1.0), run_time=16.0, rate_func=smooth)
        self.play(t.animate.set_value(0.0), run_time=12.0, rate_func=smooth)
        self.wait(6.0)
        clear_stage(self, c1, p1, tri)

        # ACT 2: Con kiến & Quả táo — Nội tại vs Ngoại tại (37 -> 74s)
        c2 = act_chip("2 · Con kiến & Hình trụ: Độ cong Nội tại vs Ngoại tại", MINT)
        p2 = formula_pill("Hình trụ nhìn từ 3D thì cong, nhưng trải phẳng K = 0", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=1.0)

        u = ValueTracker(0.0)  # 0 = rolled cylinder cross-section, 1 = unrolled flat

        def build_unroll():
            alpha = u.get_value()
            # Show a curved arc unrolling into a flat horizontal segment
            L = 4.2
            pts = []
            if alpha < 0.98:
                theta_max = (1.0 - alpha) * 1.45 * np.pi + 0.05
                R = L / theta_max
                for s in np.linspace(-0.5, 0.5, 40):
                    ang = s * theta_max
                    x = R * np.sin(ang)
                    y = -1.2 + R * (1.0 - np.cos(ang))
                    pts.append([x, y, 0.0])
            else:
                for s in np.linspace(-0.5, 0.5, 40):
                    pts.append([s * L, -1.2, 0.0])
            curve = VMobject(color=MINT, stroke_width=4.0)
            curve.set_points_smoothly(pts)
            ant = Dot(curve.point_from_proportion(0.65), color=GOLD, radius=0.11)
            status = "Đang uốn cong trong 3D" if alpha < 0.5 else "Trải phẳng hoàn toàn không giãn!"
            lbl = fit_lbl(f"Trải mặt trụ: {int(alpha*100)}% — {status}", 22, SILVER, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(glow_curve(curve, MINT), ant, lbl)

        unroll_mob = always_redraw(build_unroll)
        self.play(FadeIn(unroll_mob), run_time=1.0)
        self.play(u.animate.set_value(1.0), run_time=16.0, rate_func=smooth)
        self.play(u.animate.set_value(0.0), run_time=12.0, rate_func=smooth)
        self.wait(6.0)
        clear_stage(self, c2, p2, unroll_mob)

        # ACT 3: Phép tính Vi phân — Phóng to cục bộ (74 -> 111s)
        c3 = act_chip("3 · Phép tính Vi phân: Phóng to biến cong thành thẳng", GOLD)
        p3 = formula_pill("Càng phóng to gần điểm p, đường cong càng giống tiếp tuyến", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=1.0)

        z = ValueTracker(0.0)  # zoom 0 -> 1

        def build_zoom():
            zv = z.get_value()
            amp = 1.15 * (1.0 - 0.92 * zv)
            pts = [[x, 0.2 + amp * np.sin(0.9 * x), 0.0] for x in np.linspace(-3.0, 3.0, 50)]
            c = VMobject(color=SKY, stroke_width=3.5)
            c.set_points_smoothly(pts)
            pt = Dot([0.0, 0.2, 0.0], color=GOLD, radius=0.10)
            tan_slope = 0.9 * amp
            tan_line = Line([-2.3, 0.2 - 2.3 * tan_slope, 0], [2.3, 0.2 + 2.3 * tan_slope, 0], color=GOLD, stroke_width=2.5)
            mag = int(round(1 + 49 * zv))
            lbl = fit_lbl(f"Độ phóng đại: {mag}×  (tiếp tuyến xấp xỉ hoàn hảo)", 23, GOLD, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(glow_curve(c, SKY), tan_line, pt, lbl)

        zoom_mob = always_redraw(build_zoom)
        self.play(FadeIn(zoom_mob), run_time=1.0)
        self.play(z.animate.set_value(1.0), run_time=16.0, rate_func=smooth)
        self.play(z.animate.set_value(0.0), run_time=12.0, rate_func=smooth)
        self.wait(6.0)
        clear_stage(self, c3, p3, zoom_mob)

        # ACT 4: Đường cong tham số hóa & Vector vận tốc (111 -> 148s)
        c4 = act_chip("4 · Đường cong Tham số hóa γ(t) & Vận tốc γ'(t)", VIOLET)
        p4 = formula_pill("γ : I → M  |  Vector vận tốc v(t) = γ'(t) tiếp xúc đường cong", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=1.0)

        s_tr = ValueTracker(0.0)
        path_curve = ParametricFunction(
            lambda tau: np.array([2.2 * np.sin(tau), 1.45 * np.sin(2 * tau) * 0.85, 0.0]),
            t_range=[0, 2 * PI], color=VIOLET, stroke_width=3.5,
        )

        def build_particle():
            tau = s_tr.get_value()
            pos = np.array([2.2 * np.sin(tau), 1.45 * np.sin(2 * tau) * 0.85, 0.0])
            vel = np.array([2.2 * np.cos(tau), 1.45 * 2 * np.cos(2 * tau) * 0.85, 0.0])
            nrm = np.linalg.norm(vel)
            v_disp = (vel / max(nrm, 1e-6)) * min(1.5, 0.55 * nrm)
            dot = Dot(pos, color=GOLD, radius=0.11)
            arr = Arrow(pos, pos + v_disp, buff=0, color=MINT, stroke_width=4, max_tip_length_to_length_ratio=0.22)
            lbl = fit_lbl(f"t = {tau:.2f} rad  |  Tốc độ ||γ'(t)|| = {nrm:.2f}", 23, MINT, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(dot, arr, lbl)

        part_mob = always_redraw(build_particle)
        self.play(FadeIn(glow_curve(path_curve, VIOLET)), FadeIn(part_mob), run_time=1.0)
        self.play(s_tr.animate.set_value(2 * PI), run_time=28.0, rate_func=linear)
        self.wait(6.0)
        clear_stage(self, c4, p4, path_curve, part_mob)

        # ACT 5: Phân loại độ cong Gauss K > 0, K = 0, K < 0 (148 -> 185s)
        c5 = act_chip("5 · Ba Dáng Hình Học: Cầu (K>0), Phẳng (K=0), Yên ngựa (K<0)", CORAL)
        p5 = formula_pill("Độ cong nội tại K quyết định bản chất hình học không gian", CORAL)
        self.play(FadeIn(c5), FadeIn(p5), run_time=1.0)

        b1 = Circle(radius=0.85, color=SKY, stroke_width=3.2).move_to([-2.1, 0.1, 0])
        b2 = Square(side_length=1.5, color=MINT, stroke_width=3.2).move_to([0.0, 0.1, 0])
        # Saddle silhouette
        saddle = ParametricFunction(
            lambda x: np.array([2.1 + x, 0.1 + 0.55 * (x ** 2) - 0.25, 0.0]),
            t_range=[-0.85, 0.85], color=CORAL, stroke_width=3.5,
        )
        saddle2 = ParametricFunction(
            lambda x: np.array([2.1 + x, 0.1 - 0.55 * (x ** 2) + 0.25, 0.0]),
            t_range=[-0.85, 0.85], color=CORAL, stroke_width=3.5,
        )
        l1 = fit_lbl("K > 0 (Cầu)", 20, SKY, max_w=1.9).next_to(b1, DOWN, buff=0.35)
        l2 = fit_lbl("K = 0 (Phẳng)", 20, MINT, max_w=1.9).next_to(b2, DOWN, buff=0.35)
        l3 = fit_lbl("K < 0 (Yên ngựa)", 20, CORAL, max_w=2.0).move_to([2.1, -1.1, 0])

        self.play(
            FadeIn(b1), FadeIn(b2), FadeIn(saddle), FadeIn(saddle2),
            FadeIn(l1), FadeIn(l2), FadeIn(l3),
            run_time=1.5,
        )
        self.wait(34.5)
