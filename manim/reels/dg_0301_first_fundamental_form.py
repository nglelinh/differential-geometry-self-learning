"""Vertical 9:16 Manim reel: First Fundamental Form, Metric Tensor, Polar, Area & Intrinsic Geometry."""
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
    z2 = y1 * st + z * ct
    return np.array([x1, z2, 0.0])


class FirstFundamentalForm(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        bg = starfield()
        header = make_header("HÌNH HỌC VI PHÂN · THƯỚC ĐO NỘI TẠI", "Dạng Cơ Bản Thứ Nhất & Metric")
        self.play(FadeIn(bg), FadeIn(header), run_time=1.0)

        self.act1_mercator_sphere()
        self.act2_metric_tensor()
        self.act3_polar_coordinates()
        self.act4_area_and_angle()
        self.act5_intrinsic_isometry()

    def act1_mercator_sphere(self):
        c1 = act_chip("1 · Bản đồ phẳng vs Mặt cầu: Tỷ lệ co giãn theo vĩ độ", SKY)
        p1 = formula_pill("ds² = R² dφ² + R² sin²(φ) dθ²  (càng gần cực, vòng vĩ tuyến càng nhỏ)", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=0.8)

        phi_tr = ValueTracker(np.pi / 2)  # from equator (pi/2) up toward pole (0.35)

        def sphere_pt(ph, th, R=1.95):
            raw = np.array([R * np.sin(ph) * np.cos(th), R * np.sin(ph) * np.sin(th), R * np.cos(ph)])
            return proj3d(raw, 0.45, 0.38) + np.array([0.0, -0.55, 0.0])

        def build_sphere():
            ph_cur = phi_tr.get_value()
            lines = []
            # meridians
            for th in np.linspace(0, 2 * np.pi, 10, endpoint=False):
                pts = [sphere_pt(p, th) for p in np.linspace(0.08, np.pi - 0.08, 28)]
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(SKY, 1.8, opacity=0.45))
            # parallels
            for ph in np.linspace(0.35, np.pi - 0.35, 6):
                pts = [sphere_pt(ph, t) for t in np.linspace(0, 2 * np.pi, 36)]
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(TEAL, 1.6, opacity=0.35))

            # Highlighted 15x15 deg patch moving from equator to high latitude
            dph, dth = 0.24, 0.34
            patch_pts = (
                [sphere_pt(ph_cur - dph / 2, t) for t in np.linspace(-dth / 2, dth / 2, 10)]
                + [sphere_pt(p, dth / 2) for p in np.linspace(ph_cur - dph / 2, ph_cur + dph / 2, 10)]
                + [sphere_pt(ph_cur + dph / 2, t) for t in np.linspace(dth / 2, -dth / 2, 10)]
                + [sphere_pt(p, -dth / 2) for p in np.linspace(ph_cur + dph / 2, ph_cur - dph / 2, 10)]
            )
            patch = Polygon(*patch_pts, color=GOLD, fill_color=GOLD, fill_opacity=0.38, stroke_width=3.2)

            # Active parallel ring
            ring_pts = [sphere_pt(ph_cur, t) for t in np.linspace(0, 2 * np.pi, 40)]
            ring = VMobject().set_points_smoothly(ring_pts).set_stroke(GOLD, 3.0, opacity=0.85)

            lat_deg = int(round(90 - np.degrees(ph_cur)))
            scale_pct = int(round(np.sin(ph_cur) * 100))
            lbl = fit_lbl(
                f"Vĩ độ: {lat_deg}° Bắc  |  Hệ số rộng sin(φ) = {scale_pct}%",
                size=24, color=GOLD, max_w=6.3,
            ).move_to([0, 2.35, 0])
            return VGroup(*lines, ring, patch, lbl)

        mob = always_redraw(build_sphere)
        self.add(mob)
        self.play(phi_tr.animate.set_value(0.35), run_time=14.0, rate_func=smooth)
        self.wait(20.7)
        self.remove(mob)
        clear_stage(self, c1, p1)

    def act2_metric_tensor(self):
        c2 = act_chip("2 · Tensor Metric g: Đo độ dài bước nhỏ (du, dv)", MINT)
        p2 = formula_pill("I = ds² = E du² + 2F du dv + G dv²   |   E = r_u·r_u, F = r_u·r_v, G = r_v·r_v", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=0.8)

        step = ValueTracker(0.0)

        def build_metric():
            s = step.get_value()
            origin = np.array([-1.35, -1.25, 0.0])
            ru = np.array([2.4, 0.55, 0.0])
            rv = np.array([0.85, 2.15, 0.0])

            # Grid lines on curved-like tangent parallelogram
            grid = []
            for a in np.linspace(0, 1, 5):
                grid.append(Line(origin + a * rv, origin + ru + a * rv, color=SKY, stroke_width=1.6, stroke_opacity=0.38))
                grid.append(Line(origin + a * ru, origin + a * ru + rv, color=TEAL, stroke_width=1.6, stroke_opacity=0.38))

            du = 0.35 + 0.55 * s
            dv = 0.25 + 0.60 * (0.5 + 0.5 * np.sin(s * np.pi))
            vec_u = Arrow(origin, origin + du * ru, buff=0, color=GOLD, stroke_width=5)
            vec_v = Arrow(origin, origin + dv * rv, buff=0, color=MINT, stroke_width=5)
            vec_dr = Arrow(origin, origin + du * ru + dv * rv, buff=0, color=CORAL, stroke_width=6)

            lu = fit_lbl("r_u du", size=22, color=GOLD, max_w=1.8).next_to(origin + du * ru * 0.55, DOWN, buff=0.18)
            lv = fit_lbl("r_v dv", size=22, color=MINT, max_w=1.8).next_to(origin + dv * rv * 0.55, LEFT, buff=0.18)
            ldr = fit_lbl("dr", size=24, color=CORAL, max_w=1.2).next_to(origin + 0.55 * (du * ru + dv * rv), UP, buff=0.15)

            ds_val = np.linalg.norm(du * ru + dv * rv)
            top_lbl = fit_lbl(
                f"Độ dài thực ds = {ds_val:.2f}  |  Ma trận g = [[E, F], [F, G]]",
                size=24, color=GOLD, max_w=6.3,
            ).move_to([0, 2.35, 0])
            return VGroup(*grid, vec_u, vec_v, vec_dr, lu, lv, ldr, top_lbl)

        mob = always_redraw(build_metric)
        self.add(mob)
        self.play(step.animate.set_value(1.0), run_time=14.0, rate_func=smooth)
        self.wait(21.7)
        self.remove(mob)
        clear_stage(self, c2, p2)

    def act3_polar_coordinates(self):
        c3 = act_chip("3 · Ví dụ Tọa độ Cực: ds² = dr² + r² dθ²", GOLD)
        p3 = formula_pill("E = 1, F = 0, G = r²  ⇒  Càng xa tâm, cung tròn r dθ càng dài", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=0.8)

        r_tr = ValueTracker(0.65)

        def build_polar():
            r_cur = r_tr.get_value()
            center = np.array([0.0, -0.75, 0.0])
            rings = [Circle(radius=rr, color=SKY, stroke_width=1.5, stroke_opacity=0.30).move_to(center) for rr in (0.7, 1.4, 2.1, 2.8)]
            rays = [
                Line(center, center + 2.9 * np.array([np.cos(a), np.sin(a), 0.0]), color=TEAL, stroke_width=1.4, stroke_opacity=0.28)
                for a in np.linspace(0, 2 * np.pi, 12, endpoint=False)
            ]
            dth = 0.65
            a0 = 0.45
            arc = Arc(radius=r_cur, start_angle=a0, angle=dth, arc_center=center, color=GOLD, stroke_width=6.0)
            radial = Arrow(
                center + r_cur * np.array([np.cos(a0), np.sin(a0), 0.0]),
                center + (r_cur + 0.55) * np.array([np.cos(a0), np.sin(a0), 0.0]),
                buff=0, color=MINT, stroke_width=5,
            )
            dot = Dot(center + r_cur * np.array([np.cos(a0), np.sin(a0), 0.0]), radius=0.09, color=WHITE)
            arc_len = r_cur * dth
            lbl = fit_lbl(
                f"Bán kính r = {r_cur:.2f}  |  Cung r·dθ = {arc_len:.2f}  |  Bước dr = 1.00",
                size=24, color=GOLD, max_w=6.3,
            ).move_to([0, 2.45, 0])
            return VGroup(*rings, *rays, arc, radial, dot, lbl)

        mob = always_redraw(build_polar)
        self.add(mob)
        self.play(r_tr.animate.set_value(2.45), run_time=14.0, rate_func=smooth)
        self.wait(20.7)
        self.remove(mob)
        clear_stage(self, c3, p3)

    def act4_area_and_angle(self):
        c4 = act_chip("4 · Diện tích dA = √(EG - F²) du dv & Mặt cầu 4πR²", VIOLET)
        p4 = formula_pill("A = ∫∫ √(det g) du dv  |  Trên mặt cầu: ∫₀²π ∫₀π R² sin(φ) dφ dθ = 4πR²", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=0.8)

        prog = ValueTracker(0.05)

        def build_area():
            p = prog.get_value()
            # Left: flat (phi, theta) rectangle filling up
            rect_bg = Rectangle(width=2.5, height=2.6, color=SKY, stroke_width=2.5, fill_color=SKY, fill_opacity=0.08).move_to([-1.85, -0.5, 0])
            fill_h = 2.6 * p
            rect_fill = Rectangle(width=2.5, height=max(0.05, fill_h), color=VIOLET, stroke_width=0, fill_color=VIOLET, fill_opacity=0.45)
            rect_fill.align_to(rect_bg, DOWN).set_x(rect_bg.get_x())
            l_txt = fit_lbl("Bản đồ (φ, θ)", size=22, color=SKY, max_w=2.5).next_to(rect_bg, DOWN, buff=0.25)

            # Right: sphere cap filling from north pole down to phi = p * pi
            sc = np.array([1.75, -0.5, 0.0])
            R = 1.45
            sphere_outline = Circle(radius=R, color=TEAL, stroke_width=2.5, stroke_opacity=0.55).move_to(sc)
            n_bands = max(2, int(p * 16))
            bands = []
            for k in range(n_bands):
                ph = (k + 0.5) / 16 * np.pi
                pts = [sc + proj3d([R * np.sin(ph) * np.cos(t), R * np.sin(ph) * np.sin(t), R * np.cos(ph)], 0.35, 0.35) for t in np.linspace(0, 2 * np.pi, 32)]
                bands.append(VMobject().set_points_smoothly(pts).set_stroke(GOLD, 2.8, opacity=0.78))
            r_txt = fit_lbl("Mặt cầu 3D", size=22, color=GOLD, max_w=2.5).next_to(sphere_outline, DOWN, buff=0.25)

            area_frac = 0.5 * (1 - np.cos(p * np.pi))
            top_lbl = fit_lbl(
                f"Diện tích tích lũy: {area_frac * 4:.2f} πR²  ({int(area_frac * 100)}% mặt cầu)",
                size=24, color=GOLD, max_w=6.3,
            ).move_to([0, 2.35, 0])
            return VGroup(rect_bg, rect_fill, l_txt, sphere_outline, *bands, r_txt, top_lbl)

        mob = always_redraw(build_area)
        self.add(mob)
        self.play(prog.animate.set_value(1.0), run_time=14.0, rate_func=smooth)
        self.wait(21.7)
        self.remove(mob)
        clear_stage(self, c4, p4)

    def act5_intrinsic_isometry(self):
        c5 = act_chip("5 · Hình học Nội tại: Cuộn tờ giấy thành ống trụ (Đẳng cự)", CORAL)
        p5 = formula_pill("ds² = dU² + dv² không đổi khi cuộn  ⇒  Con kiến không phân biệt phẳng với trụ!", CORAL)
        self.play(FadeIn(c5), FadeIn(p5), run_time=0.8)

        roll = ValueTracker(0.0)

        def build_roll():
            t = roll.get_value()
            # Interpolate flat strip u in [-1.8, 1.8], v in [-1.4, 1.4] into cylinder arc
            # Max angle = 1.75 * pi so we see the wrap clearly
            theta_max = 0.05 + t * (1.85 * np.pi)
            R = 3.6 / theta_max

            def pt_map(u_norm, v_norm):
                ang = u_norm * (theta_max / 2.0)
                if t < 0.02:
                    raw = np.array([u_norm * 1.8, v_norm * 1.4, 0.0])
                else:
                    x = R * np.sin(ang)
                    z = R * (1.0 - np.cos(ang)) - 0.65 * t
                    y = v_norm * 1.4
                    raw = np.array([x, y, z])
                return proj3d(raw, 0.48, 0.52) + np.array([0.0, -0.45, 0.0])

            lines = []
            for u in np.linspace(-1, 1, 9):
                pts = [pt_map(u, v) for v in np.linspace(-1, 1, 16)]
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(SKY, 2.2, opacity=0.72))
            for v in np.linspace(-1, 1, 7):
                pts = [pt_map(u, v) for u in np.linspace(-1, 1, 24)]
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(MINT, 2.4, opacity=0.78))

            # Geodesic diagonal path on the sheet (stays exact same intrinsic length!)
            geo_pts = [pt_map(s, 0.65 * s) for s in np.linspace(-0.85, 0.85, 24)]
            geo = VMobject().set_points_smoothly(geo_pts).set_stroke(GOLD, 5.0)
            dot = Dot(geo_pts[-1], radius=0.09, color=CORAL)

            pct = int(t * 100)
            lbl = fit_lbl(
                f"Độ cuộn ống trụ: {pct}%  |  Độ dài đường đi nội tại: KHÔNG ĐỔI",
                size=23, color=GOLD, max_w=6.3,
            ).move_to([0, 2.35, 0])
            return VGroup(*lines, geo, dot, lbl)

        mob = always_redraw(build_roll)
        self.add(mob)
        self.play(roll.animate.set_value(1.0), run_time=14.0, rate_func=smooth)
        self.wait(20.7)
        self.remove(mob)
        clear_stage(self, c5, p5)
