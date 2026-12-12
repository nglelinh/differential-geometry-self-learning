"""Vertical 9:16 Manim reel: Second Fundamental Form, Shape Operator, Principal Curvatures, Pizza & Classification."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
from manim import *
from dg_reel_kit import (
    NAVY, CYAN, TEAL, GOLD, CORAL, VIOLET, MINT, SKY, SILVER,
    SANS, starfield, make_header, fit_lbl, act_chip, formula_pill, clear_stage,
)


def proj3d(pt, phi=0.52, theta=0.45):
    x, y, z = pt
    cp, sp = np.cos(phi), np.sin(phi)
    ct, st = np.cos(theta), np.sin(theta)
    x1 = x * cp - y * sp
    y1 = x * sp + y * cp
    z2 = y1 * st + z * ct
    return np.array([x1, z2, 0.0])


class SecondFundamentalForm(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        bg = starfield()
        header = make_header("HÌNH HỌC VI PHÂN · ĐỘ CONG BỀ MẶT", "Dạng Cơ Bản Thứ Hai & Độ Cong")
        self.play(FadeIn(bg), FadeIn(header), run_time=1.0)

        self.act1_shape_operator()
        self.act2_second_fundamental_form()
        self.act3_principal_curvatures()
        self.act4_gauss_pizza()
        self.act5_point_classification()

    def act1_shape_operator(self):
        c1 = act_chip("1 · Toán tử Hình dáng S: Tốc độ nghiêng của pháp tuyến n", SKY)
        p1 = formula_pill("S(v) = -∇_v n  (Đo độ nghiêng cột cờ pháp tuyến khi đi theo hướng v)", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=0.8)

        pos_tr = ValueTracker(-1.4)

        def build_shape():
            u = pos_tr.get_value()
            # Dome curve z = 1.1 - 0.38 * x^2
            xs = np.linspace(-2.2, 2.2, 48)
            curve_pts = [np.array([x, 0.45 - 0.35 * x ** 2, 0.0]) for x in xs]
            curve = VMobject().set_points_smoothly(curve_pts).set_stroke(SKY, 4.5)

            # Trail of normal arrows
            trail = []
            for tx in np.linspace(-1.6, u, 7):
                p = np.array([tx, 0.45 - 0.35 * tx ** 2, 0.0])
                slope = -0.70 * tx
                nrm = np.array([-slope, 1.0, 0.0])
                nrm = nrm / np.linalg.norm(nrm)
                trail.append(Arrow(p, p + 0.95 * nrm, buff=0, color=TEAL, stroke_width=2.6, stroke_opacity=0.45))

            p_cur = np.array([u, 0.45 - 0.35 * u ** 2, 0.0])
            slope = -0.70 * u
            nrm = np.array([-slope, 1.0, 0.0])
            nrm = nrm / np.linalg.norm(nrm)
            tan = np.array([1.0, slope, 0.0])
            tan = tan / np.linalg.norm(tan)

            n_arr = Arrow(p_cur, p_cur + 1.35 * nrm, buff=0, color=CORAL, stroke_width=5.5)
            v_arr = Arrow(p_cur, p_cur + 1.05 * tan, buff=0, color=GOLD, stroke_width=5.0)
            dot = Dot(p_cur, radius=0.09, color=WHITE)

            ang_deg = int(round(np.degrees(np.arctan2(-nrm[0], nrm[1]))))
            lbl = fit_lbl(
                f"Góc nghiêng pháp tuyến n: {ang_deg:+d}°  |  n càng nghiêng, độ cong càng lớn",
                size=23, color=GOLD, max_w=6.3,
            ).move_to([0, 2.35, 0])
            return VGroup(curve, *trail, n_arr, v_arr, dot, lbl)

        mob = always_redraw(build_shape)
        self.add(mob)
        self.play(pos_tr.animate.set_value(1.5), run_time=14.0, rate_func=smooth)
        self.wait(20.7)
        self.remove(mob)
        clear_stage(self, c1, p1)

    def act2_second_fundamental_form(self):
        c2 = act_chip("2 · Dạng Cơ bản Thứ hai II: Độ lệch khỏi mặt phẳng tiếp tuyến", MINT)
        p2 = formula_pill("II = L du² + 2M du dv + N dv²  |  Độ cao tách lệch: h ≈ ½ II(dr)", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=0.8)

        dr_tr = ValueTracker(0.15)

        def build_ii():
            d = dr_tr.get_value()
            # Paraboloid z = 0.45 * (x^2 + y^2) and tangent plane z = 0
            def spt(x, y, z):
                return proj3d([x, y, z], 0.50, 0.42) + np.array([0.0, -0.75, 0.0])

            lines = []
            for x in np.linspace(-1.5, 1.5, 7):
                pts = [spt(x, y, 0.38 * (x ** 2 + y ** 2)) for y in np.linspace(-1.5, 1.5, 20)]
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(SKY, 2.0, opacity=0.65))
            for y in np.linspace(-1.5, 1.5, 7):
                pts = [spt(x, y, 0.38 * (x ** 2 + y ** 2)) for x in np.linspace(-1.5, 1.5, 20)]
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(MINT, 2.0, opacity=0.65))

            # Tangent plane at (0,0,0)
            tp = Polygon(
                spt(-1.45, -1.45, 0), spt(1.45, -1.45, 0),
                spt(1.45, 1.45, 0), spt(-1.45, 1.45, 0),
                color=GOLD, fill_color=GOLD, fill_opacity=0.14, stroke_width=2.2,
            )
            p_base = spt(d, 0.4 * d, 0.0)
            p_surf = spt(d, 0.4 * d, 0.38 * (d ** 2 + (0.4 * d) ** 2))
            gap_line = Line(p_base, p_surf, color=CORAL, stroke_width=6.0)
            dot_b = Dot(p_base, radius=0.07, color=GOLD)
            dot_s = Dot(p_surf, radius=0.09, color=CORAL)

            h_val = 0.38 * (d ** 2 + (0.4 * d) ** 2)
            lbl = fit_lbl(
                f"Bước dr = {d:.2f}  |  Độ lệch bậc hai h ≈ ½ II(dr) = {h_val:.2f}",
                size=24, color=GOLD, max_w=6.3,
            ).move_to([0, 2.35, 0])
            return VGroup(*lines, tp, gap_line, dot_b, dot_s, lbl)

        mob = always_redraw(build_ii)
        self.add(mob)
        self.play(dr_tr.animate.set_value(1.35), run_time=14.0, rate_func=smooth)
        self.wait(21.7)
        self.remove(mob)
        clear_stage(self, c2, p2)

    def act3_principal_curvatures(self):
        c3 = act_chip("3 · Hai Độ cong Chính κ₁, κ₂: Trị riêng của S", GOLD)
        p3 = formula_pill("κ_max = κ₁, κ_min = κ₂ (vuông góc nhau)  |  K = κ₁·κ₂,  H = (κ₁ + κ₂)/2", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=0.8)

        ang_tr = ValueTracker(0.0)

        def build_principal():
            th = ang_tr.get_value()
            # Saddle z = x^2 - y^2: kappa_n(theta) = 2 cos^2(th) - 2 sin^2(th) = 2 cos(2*th)
            center = np.array([0.0, -0.35, 0.0])
            ring = Circle(radius=1.85, color=SKY, stroke_width=2.2, stroke_opacity=0.45).move_to(center)

            # Principal axes
            ax1 = Line(center + LEFT * 2.1, center + RIGHT * 2.1, color=MINT, stroke_width=2.5, stroke_opacity=0.55)
            ax2 = Line(center + DOWN * 2.1, center + UP * 2.1, color=CORAL, stroke_width=2.5, stroke_opacity=0.55)
            l1 = fit_lbl("κ₁ = +2 (lồi)", size=20, color=MINT, max_w=2.0).next_to(ax1, RIGHT, buff=0.12)
            l2 = fit_lbl("κ₂ = -2 (lõm)", size=20, color=CORAL, max_w=2.0).next_to(ax2, UP, buff=0.12)

            # Rotating direction vector
            dvec = np.array([np.cos(th), np.sin(th), 0.0])
            dir_arr = Arrow(center, center + 1.85 * dvec, buff=0, color=GOLD, stroke_width=5.5)

            # Polar rose of |kappa_n|
            rose_pts = []
            for a in np.linspace(0, 2 * np.pi, 90):
                kn = 2.0 * np.cos(2 * a)
                r = 0.55 + 0.45 * abs(kn)
                rose_pts.append(center + r * np.array([np.cos(a), np.sin(a), 0.0]))
            rose = VMobject().set_points_smoothly(rose_pts).set_stroke(VIOLET, 3.0, opacity=0.75)

            kn_cur = 2.0 * np.cos(2 * th)
            deg = int(round(np.degrees(th))) % 360
            lbl = fit_lbl(
                f"Góc xoay θ = {deg}°  |  Độ cong pháp tuyến κ_n = {kn_cur:+.2f}",
                size=24, color=GOLD, max_w=6.3,
            ).move_to([0, 2.45, 0])
            return VGroup(ring, ax1, ax2, l1, l2, rose, dir_arr, lbl)

        mob = always_redraw(build_principal)
        self.add(mob)
        self.play(ang_tr.animate.set_value(np.pi), run_time=14.0, rate_func=smooth)
        self.wait(20.7)
        self.remove(mob)
        clear_stage(self, c3, p3)

    def act4_gauss_pizza(self):
        c4 = act_chip("4 · Định lý Bánh Pizza: K = κ₁·κ₂ = 0 bảo toàn độ thẳng", VIOLET)
        p4 = formula_pill("Uốn cong ngang (κ₁ ≠ 0) mà không rách  ⇒  κ₂ buộc bằng 0 (Lát bánh đứng thẳng!)", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=0.8)

        curl = ValueTracker(0.0)

        def build_pizza():
            c = curl.get_value()
            # Slice extending along y_axis (depth s from 0 to 2.8), width w in [-1, 1]
            # When c=0: tip droops down (-z). When c=1: lateral curl keeps tip straight (z=0)!
            lines = []
            for w in np.linspace(-1.0, 1.0, 7):
                pts = []
                for s in np.linspace(0.0, 2.4, 20):
                    lat_w = w * (1.0 - 0.35 * s)  # tapered slice
                    z_curl = c * 0.48 * (lat_w ** 2)
                    z_droop = (1.0 - c) * (-0.32 * (s ** 2))
                    raw = np.array([lat_w * 1.35, s - 1.0, z_curl + z_droop])
                    pts.append(proj3d(raw, 0.55, 0.45) + np.array([0.0, -0.35, 0.0]))
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(GOLD, 2.6, opacity=0.82))

            for s in np.linspace(0.0, 2.4, 7):
                pts = []
                for w in np.linspace(-1.0, 1.0, 16):
                    lat_w = w * (1.0 - 0.35 * s)
                    z_curl = c * 0.48 * (lat_w ** 2)
                    z_droop = (1.0 - c) * (-0.32 * (s ** 2))
                    raw = np.array([lat_w * 1.35, s - 1.0, z_curl + z_droop])
                    pts.append(proj3d(raw, 0.55, 0.45) + np.array([0.0, -0.35, 0.0]))
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(CORAL, 2.4, opacity=0.72))

            pct = int(c * 100)
            status = "Rũ xuống!" if c < 0.5 else "Đứng thẳng tắp!"
            lbl = fit_lbl(
                f"Uốn cong ngang: {pct}%  |  Đầu bánh: {status} (K = 0)",
                size=24, color=MINT if c >= 0.5 else CORAL, max_w=6.3,
            ).move_to([0, 2.35, 0])
            return VGroup(*lines, lbl)

        mob = always_redraw(build_pizza)
        self.add(mob)
        self.play(curl.animate.set_value(1.0), run_time=14.0, rate_func=smooth)
        self.wait(21.7)
        self.remove(mob)
        clear_stage(self, c4, p4)

    def act5_point_classification(self):
        c5 = act_chip("5 · Phân loại 4 kiểu điểm & Màng xà phòng H = 0", CORAL)
        p5 = formula_pill("Elliptic (K>0) · Hyperbolic (K<0) · Parabolic (K=0, H≠0) · Planar (K=H=0)", CORAL)
        self.play(FadeIn(c5), FadeIn(p5), run_time=0.8)

        cards = [
            ("Elliptic: K > 0", "Cong lồi cùng phía (Mặt cầu, Đỉnh núi)", SKY, 1.45),
            ("Hyperbolic: K < 0", "Yên ngựa, Màng xà phòng cực tiểu (H = 0)", MINT, 0.15),
            ("Parabolic: K = 0, H ≠ 0", "Cong 1 phương, thẳng 1 phương (Mặt trụ)", GOLD, -1.15),
            ("Planar: K = 0, H = 0", "Phẳng cục bộ tới bậc hai (Mặt phẳng)", VIOLET, -2.45),
        ]
        mobs = []
        for title, desc, col, y in cards:
            box = RoundedRectangle(
                width=6.8, height=1.08, corner_radius=0.2,
                color=col, fill_color="#081c24", fill_opacity=0.90, stroke_width=2.2,
            ).move_to([0, y, 0])
            t1 = fit_lbl(title, size=24, color=col, max_w=6.2).move_to([0, y + 0.24, 0])
            t2 = fit_lbl(desc, size=20, color=WHITE, max_w=6.2).move_to([0, y - 0.22, 0])
            grp = VGroup(box, t1, t2)
            mobs.append(grp)
            self.play(FadeIn(grp, shift=UP * 0.15), run_time=1.2)

        self.wait(29.9)
        clear_stage(self, c5, p5, *mobs)
