"""Vertical 9:16 Manim reel: Surfaces, tangent plane, normal vector, Möbius strip."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
from manim import *
from dg_reel_kit import (
    NAVY, CYAN, TEAL, GOLD, CORAL, VIOLET, MINT, SKY, SILVER,
    SANS, starfield, make_header, fit_lbl, act_chip, formula_pill, clear_stage,
)


def proj3d(pt, phi=0.55, theta=0.45):
    x, y, z = pt
    cp, sp = np.cos(phi), np.sin(phi)
    ct, st = np.cos(theta), np.sin(theta)
    x1 = x * cp - y * sp
    y1 = x * sp + y * cp
    z2 = (y1 * st + z * ct)
    return np.array([x1, z2, 0.0])


class SurfacesTangentNormal(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        bg = starfield()
        header = make_header("HÌNH HỌC VI PHÂN · BỀ MẶT", "Bề Mặt, Bản Đồ & Pháp Tuyến")
        self.play(FadeIn(bg), FadeIn(header), run_time=1.0)

        self.act1_parametrization()
        self.act2_regularity()
        self.act3_tangent_normal()
        self.act4_parametric_vs_implicit()
        self.act5_mobius()

    def act1_parametrization(self):
        c1 = act_chip("1 · Tham số hóa: Ánh xạ bản đồ phẳng (u, v) lên mặt cong", SKY)
        p1 = formula_pill("r(u, v) = (x(u,v), y(u,v), z(u,v)) uốn lưới 2D thành mặt 3D", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=0.8)

        bend = ValueTracker(0.0)

        def surf_pt(u, v, b):
            raw = np.array([u * 1.4, v * 1.4, b * 0.55 * (u ** 2 - v ** 2)])
            return proj3d(raw, 0.55, 0.45 + 0.25 * b) + np.array([0.0, -0.35, 0.0])

        def build_map():
            b = bend.get_value()
            lines = []
            grid_vals = np.linspace(-1.2, 1.2, 7)
            for u in grid_vals:
                pts = [surf_pt(u, v, b) for v in np.linspace(-1.2, 1.2, 24)]
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(SKY, 2.4, opacity=0.75))
            for v in grid_vals:
                pts = [surf_pt(u, v, b) for u in np.linspace(-1.2, 1.2, 24)]
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(MINT, 2.4, opacity=0.75))
            pt_p = surf_pt(0.4, 0.4, b)
            dot = Dot(pt_p, radius=0.10, color=GOLD)
            pct = int(b * 100)
            lbl = fit_lbl(f"Độ uốn mặt yên ngựa: {pct}%", size=24, color=GOLD, max_w=6.3).move_to([0, 2.55, 0])
            return VGroup(*lines, dot, lbl)

        mob = always_redraw(build_map)
        self.add(mob)
        self.play(bend.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(23.1)
        self.remove(mob)
        clear_stage(self, c1, p1)

    def act2_regularity(self):
        c2 = act_chip("2 · Điều kiện Chính quy: r_u × r_v ≠ 0 (Không kỳ dị)", MINT)
        p2 = formula_pill("r_u và r_v độc lập tuyến tính ⇒ mặt trơn, không có đỉnh nhọn", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=0.8)

        pulse = ValueTracker(0.0)

        def build_reg():
            t = pulse.get_value()
            # Left: Smooth patch with r_u, r_v
            l_center = np.array([-1.65, -0.45, 0.0])
            patch = Polygon(
                l_center + np.array([-1.1, -0.7, 0]),
                l_center + np.array([1.1, -0.5, 0]),
                l_center + np.array([1.3, 0.9, 0]),
                l_center + np.array([-0.9, 0.7, 0]),
                color=MINT, fill_color=MINT, fill_opacity=0.14, stroke_width=3,
            )
            ru = Arrow(l_center, l_center + np.array([0.95, 0.15, 0]), buff=0, color=GOLD, stroke_width=5)
            rv = Arrow(l_center, l_center + np.array([0.2, 0.9, 0]), buff=0, color=SKY, stroke_width=5)
            lbl_l = fit_lbl("Chính quy: r_u × r_v ≠ 0", size=21, color=MINT, max_w=3.1).move_to([-1.65, -2.35, 0])

            # Right: Cone with singular apex
            r_center = np.array([1.65, -0.45, 0.0])
            apex = r_center + np.array([0, 0.85, 0])
            cone_l = Line(apex, r_center + np.array([-1.0, -0.95, 0]), color=CORAL, stroke_width=3.5)
            cone_r = Line(apex, r_center + np.array([1.0, -0.95, 0]), color=CORAL, stroke_width=3.5)
            ell = Ellipse(width=2.0, height=0.55, color=CORAL, stroke_width=3).move_to(r_center + np.array([0, -0.95, 0]))
            ring_r = 0.14 + 0.12 * abs(np.sin(t * PI))
            sing_ring = Circle(radius=ring_r, color=CORAL, stroke_width=3).move_to(apex)
            sing_dot = Dot(apex, radius=0.09, color=GOLD)
            lbl_r = fit_lbl("Kỳ dị tại đỉnh: r_u × r_v = 0", size=21, color=CORAL, max_w=3.1).move_to([1.65, -2.35, 0])
            lbl_top = fit_lbl("So sánh điểm trơn và đỉnh nón kỳ dị", size=24, color=GOLD, max_w=6.3).move_to([0, 2.55, 0])
            return VGroup(patch, ru, rv, cone_l, cone_r, ell, sing_ring, sing_dot, lbl_l, lbl_r, lbl_top)

        mob = always_redraw(build_reg)
        self.add(mob)
        self.play(pulse.animate.set_value(4.0), run_time=12.0, rate_func=linear)
        self.wait(23.1)
        self.remove(mob)
        clear_stage(self, c2, p2)

    def act3_tangent_normal(self):
        c3 = act_chip("3 · Mặt phẳng Tiếp tuyến T_p S & Vector Pháp tuyến n", GOLD)
        p3 = formula_pill("T_p S = span{r_u, r_v}  |  n = (r_u × r_v) / ||r_u × r_v||", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=0.8)

        u_tr = ValueTracker(-0.5)

        def surf_p(u, v):
            z = -0.35 * (u ** 2 + v ** 2) + 0.85
            return proj3d(np.array([u * 1.4, v * 1.4, z]), 0.5, 0.45) + np.array([0.0, -0.45, 0.0])

        def build_tan_norm():
            uc = u_tr.get_value()
            vc = 0.25 * np.sin(uc * 2.5)
            lines = []
            for ug in np.linspace(-1.2, 1.2, 7):
                pts = [surf_p(ug, vg) for vg in np.linspace(-1.2, 1.2, 20)]
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(SKY, 2.0, opacity=0.45))
            for vg in np.linspace(-1.2, 1.2, 7):
                pts = [surf_p(ug, vg) for ug in np.linspace(-1.2, 1.2, 20)]
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(SKY, 2.0, opacity=0.45))

            p0 = surf_p(uc, vc)
            du = (surf_p(uc + 0.02, vc) - p0) / 0.02
            dv = (surf_p(uc, vc + 0.02) - p0) / 0.02
            du_u = du / max(np.linalg.norm(du), 1e-6) * 0.95
            dv_u = dv / max(np.linalg.norm(dv), 1e-6) * 0.95

            plane = Polygon(
                p0 - du_u - dv_u, p0 + du_u - dv_u, p0 + du_u + dv_u, p0 - du_u + dv_u,
                color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=2.5,
            )
            arr_u = Arrow(p0, p0 + du_u, buff=0, color=MINT, stroke_width=5)
            arr_v = Arrow(p0, p0 + dv_u, buff=0, color=CYAN, stroke_width=5)

            # 3D normal vector projected
            raw_du = np.array([1.4, 0.0, -0.7 * uc * 1.4])
            raw_dv = np.array([0.0, 1.4, -0.7 * vc * 1.4])
            n3 = np.cross(raw_du, raw_dv)
            n3 = n3 / max(np.linalg.norm(n3), 1e-6)
            p_n = proj3d(np.array([uc * 1.4, vc * 1.4, -0.35 * (uc ** 2 + vc ** 2) + 0.85]) + n3 * 1.25, 0.5, 0.45) + np.array([0.0, -0.45, 0.0])
            arr_n = Arrow(p0, p_n, buff=0, color=CORAL, stroke_width=6)
            dot = Dot(p0, radius=0.09, color=WHITE)
            lbl = fit_lbl("Xanh: r_u, r_v (Tiếp tuyến)  |  Đỏ: n (Pháp tuyến)", size=23, color=GOLD, max_w=6.3).move_to([0, 2.55, 0])
            return VGroup(*lines, plane, arr_u, arr_v, arr_n, dot, lbl)

        mob = always_redraw(build_tan_norm)
        self.add(mob)
        self.play(u_tr.animate.set_value(0.65), run_time=13.0, rate_func=smooth)
        self.wait(22.1)
        self.remove(mob)
        clear_stage(self, c3, p3)

    def act4_parametric_vs_implicit(self):
        c4 = act_chip("4 · Hai cách biểu diễn: Tham số r(u, v) vs Ẩn F(x, y, z) = 0", VIOLET)
        p4 = formula_pill("Tham số dễ sinh điểm | Phương trình ẩn cho ngay pháp tuyến ∇F", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=0.8)

        card1 = RoundedRectangle(width=6.6, height=1.85, corner_radius=0.25, color=SKY, fill_color="#071f24", fill_opacity=0.92, stroke_width=2.5).move_to([0, 0.85, 0])
        t1a = fit_lbl("Cách 1: Tham số hóa r(u, v)", size=26, color=SKY, max_w=6.0).move_to([0, 1.35, 0])
        t1b = fit_lbl("Sinh điểm trực tiếp trên lưới (u, v)  ⇒  Tiếp tuyến: r_u, r_v", size=22, color=WHITE, max_w=6.1).move_to([0, 0.55, 0])

        card2 = RoundedRectangle(width=6.6, height=1.85, corner_radius=0.25, color=VIOLET, fill_color="#071f24", fill_opacity=0.92, stroke_width=2.5).move_to([0, -1.65, 0])
        t2a = fit_lbl("Cách 2: Phương trình ẩn F(x, y, z) = 0", size=26, color=VIOLET, max_w=6.0).move_to([0, -1.15, 0])
        t2b = fit_lbl("Kiểm tra điểm thuộc mặt tức thì  ⇒  Pháp tuyến: ∇F", size=22, color=WHITE, max_w=6.1).move_to([0, -1.95, 0])

        self.play(FadeIn(card1), FadeIn(t1a), FadeIn(t1b), run_time=1.0)
        self.wait(6.0)
        self.play(FadeIn(card2), FadeIn(t2a), FadeIn(t2b), run_time=1.0)
        self.wait(27.1)
        clear_stage(self, c4, p4, card1, t1a, t1b, card2, t2a, t2b)

    def act5_mobius(self):
        c5 = act_chip("5 · Định hướng Bề mặt: Mặt hai phía vs Dải Möbius", CORAL)
        p5 = formula_pill("Dải Möbius chỉ có 1 phía: đi 1 vòng thì pháp tuyến n → -n", CORAL)
        self.play(FadeIn(c5), FadeIn(p5), run_time=0.8)

        u_tr = ValueTracker(0.0)

        def mobius_pt(u, v, phi):
            R = 1.65
            x = (R + v * np.cos(u / 2.0)) * np.cos(u)
            y = (R + v * np.cos(u / 2.0)) * np.sin(u)
            z = v * np.sin(u / 2.0)
            return proj3d(np.array([x, y, z]), phi, 0.55) + np.array([0.0, -0.35, 0.0])

        def build_mobius():
            uc = u_tr.get_value()
            phi = 0.45 + 0.18 * uc
            lines = []
            for v in np.linspace(-0.42, 0.42, 5):
                pts = [mobius_pt(u, v, phi) for u in np.linspace(0, TAU, 90)]
                col = CORAL if abs(v) > 0.35 else VIOLET
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(col, 2.8, opacity=0.75))
            for u in np.linspace(0, TAU, 24, endpoint=False):
                pts = [mobius_pt(u, v, phi) for v in np.linspace(-0.42, 0.42, 6)]
                lines.append(VMobject().set_points_as_corners(pts).set_stroke(SILVER, 1.5, opacity=0.35))

            p0 = mobius_pt(uc, 0.0, phi)
            # Normal twists by u/2
            R = 1.65
            du = np.array([-R * np.sin(uc), R * np.cos(uc), 0.0])
            dv = np.array([np.cos(uc / 2.0) * np.cos(uc), np.cos(uc / 2.0) * np.sin(uc), np.sin(uc / 2.0)])
            n3 = np.cross(du, dv)
            n3 = n3 / max(np.linalg.norm(n3), 1e-6) * 0.95
            base3 = np.array([R * np.cos(uc), R * np.sin(uc), 0.0])
            pn = proj3d(base3 + n3, phi, 0.55) + np.array([0.0, -0.35, 0.0])
            arr = Arrow(p0, pn, buff=0, color=GOLD, stroke_width=6)
            dot = Dot(p0, radius=0.09, color=WHITE)
            deg = int((uc / TAU) * 360)
            lbl = fit_lbl(f"Góc vòng: {deg}°  |  Pháp tuyến xoay {deg // 2}° (lật ngược ở 360°!)", size=23, color=GOLD, max_w=6.3).move_to([0, 2.55, 0])
            return VGroup(*lines, arr, dot, lbl)

        mob = always_redraw(build_mobius)
        self.add(mob)
        self.play(u_tr.animate.set_value(TAU), run_time=14.0, rate_func=linear)
        self.wait(21.1)
        self.remove(mob)
        clear_stage(self, c5, p5)
