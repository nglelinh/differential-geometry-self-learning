"""Vertical 9:16 Manim reel: Space curves, Fenchel, Fáry-Milnor, Viviani."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
from manim import *
from dg_reel_kit import (
    NAVY, CYAN, TEAL, GOLD, CORAL, VIOLET, MINT, SKY, SILVER,
    SANS, starfield, make_header, fit_lbl, act_chip, formula_pill, glow_curve, clear_stage,
)


def proj3d(pt, phi, theta=0.45):
    x, y, z = pt
    cp, sp = np.cos(phi), np.sin(phi)
    ct, st = np.cos(theta), np.sin(theta)
    x1 = x * cp - y * sp
    y1 = x * sp + y * cp
    y2 = y1 * ct - z * st
    z2 = y1 * st + z * ct
    return np.array([x1, z2, 0.0])


class SpaceCurvesHelixKnots(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        bg = starfield()
        header = make_header("HÌNH HỌC VI PHÂN · ĐƯỜNG CONG 3D", "Đường Xoắn, Tổng Độ Cong & Nút Thắt")
        self.play(FadeIn(bg), FadeIn(header), run_time=1.0)

        self.act1_helix()
        self.act2_gauss_map()
        self.act3_fenchel()
        self.act4_fary_milnor()
        self.act5_viviani()

    def act1_helix(self):
        c1 = act_chip("1 · Đường xoắn ốc Helix: κ và τ đều là hằng số", SKY)
        p1 = formula_pill("γ(t) = (R cos t, R sin t, h t)  ⇒  κ, τ không đổi", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=0.8)

        phi_tr = ValueTracker(0.2)
        t_tr = ValueTracker(0.0)
        R, h = 1.35, 0.24

        def helix_pt(t, phi):
            raw = np.array([R * np.cos(t), R * np.sin(t), h * (t - 2.5 * PI)])
            return proj3d(raw, phi, 0.42) + np.array([0.0, -0.35, 0.0])

        def build_helix():
            phi = phi_tr.get_value()
            t_cur = t_tr.get_value()
            ts = np.linspace(0, 5.0 * PI, 180)
            pts = [helix_pt(t, phi) for t in ts]
            curve = VMobject().set_points_smoothly(pts).set_stroke(SKY, 4.0)
            halo = curve.copy().set_stroke(SKY, 11, opacity=0.18)

            cur_p = helix_pt(t_cur, phi)
            nxt_p = helix_pt(t_cur + 0.05, phi)
            d = nxt_p - cur_p
            norm = np.linalg.norm(d)
            d = d / norm if norm > 1e-5 else np.array([1.0, 0.0, 0.0])
            tan_arr = Arrow(cur_p, cur_p + d * 1.1, buff=0, color=MINT, stroke_width=5, max_tip_length_to_length_ratio=0.25)
            dot = Dot(cur_p, radius=0.10, color=GOLD)

            lbl = fit_lbl(f"t = {t_cur:.2f} rad  |  κ = 0.49  |  τ = 0.09", size=24, color=GOLD, max_w=6.3).move_to([0, 2.55, 0])
            return VGroup(halo, curve, tan_arr, dot, lbl)

        mob = always_redraw(build_helix)
        self.add(mob)
        self.play(t_tr.animate.set_value(4.5 * PI), phi_tr.animate.set_value(1.5), run_time=15.0, rate_func=linear)
        self.wait(20.1)
        self.remove(mob)
        clear_stage(self, c1, p1)

    def act2_gauss_map(self):
        c2 = act_chip("2 · Đường cong đóng & Ánh xạ tiếp tuyến T(s)", MINT)
        p2 = formula_pill("T(s) đi đủ một vòng trên đường tròn đơn vị S¹", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=0.8)

        s_tr = ValueTracker(0.0)

        def closed_pt(t):
            r = 1.45 + 0.35 * np.cos(2 * t)
            return np.array([-1.65 + r * np.cos(t), -0.35 + 0.9 * r * np.sin(t), 0.0])

        def build_gauss():
            t_cur = s_tr.get_value()
            ts = np.linspace(0, TAU, 160)
            pts = [closed_pt(t) for t in ts]
            curve = VMobject().set_points_smoothly(pts).set_stroke(MINT, 4.0)
            halo = curve.copy().set_stroke(MINT, 10, opacity=0.18)

            p0 = closed_pt(t_cur)
            p1_t = closed_pt(t_cur + 0.01)
            v = p1_t - p0
            v = v / max(np.linalg.norm(v), 1e-6)
            arr_curve = Arrow(p0, p0 + v * 1.0, buff=0, color=GOLD, stroke_width=5, max_tip_length_to_length_ratio=0.25)
            dot_c = Dot(p0, radius=0.09, color=GOLD)

            center_s1 = np.array([1.85, -0.35, 0.0])
            s1 = Circle(radius=1.15, color=SKY, stroke_width=3.0).move_to(center_s1)
            arc_ts = np.linspace(0, max(t_cur, 0.02), 80)
            arc_pts = []
            for ta in arc_ts:
                pa = closed_pt(ta)
                pb = closed_pt(ta + 0.01)
                va = pb - pa
                va = va / max(np.linalg.norm(va), 1e-6)
                arc_pts.append(center_s1 + va * 1.15)
            arc_trace = VMobject().set_points_as_corners(arc_pts).set_stroke(GOLD, 4.5)
            arr_s1 = Arrow(center_s1, center_s1 + v * 1.15, buff=0, color=GOLD, stroke_width=5, max_tip_length_to_length_ratio=0.24)
            dot_s1 = Dot(center_s1 + v * 1.15, radius=0.08, color=CORAL)

            lbl_l = fit_lbl("Đường cong γ(s)", size=22, color=MINT, max_w=3.0).move_to([-1.65, -2.55, 0])
            lbl_r = fit_lbl("Ảnh tiếp tuyến T(s)", size=22, color=SKY, max_w=3.0).move_to([1.85, -2.55, 0])
            deg = int(min(360, (t_cur / TAU) * 360))
            lbl_top = fit_lbl(f"Góc quét của T(s): {deg}° / 360°", size=24, color=GOLD, max_w=6.3).move_to([0, 2.45, 0])
            return VGroup(halo, curve, s1, arc_trace, arr_curve, arr_s1, dot_c, dot_s1, lbl_l, lbl_r, lbl_top)

        mob = always_redraw(build_gauss)
        self.add(mob)
        self.play(s_tr.animate.set_value(TAU), run_time=14.0, rate_func=linear)
        self.wait(21.1)
        self.remove(mob)
        clear_stage(self, c2, p2)

    def act3_fenchel(self):
        c3 = act_chip("3 · Định lý Fenchel: Tổng độ cong ∮ κ(s) ds ≥ 2π", GOLD)
        p3 = formula_pill("Đường cong đóng bất kỳ luôn có ∮ κ(s) ds ≥ 2π", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=0.8)

        deform = ValueTracker(0.0)

        def build_fenchel():
            a = deform.get_value()
            ts = np.linspace(0, TAU, 200)
            pts = []
            for t in ts:
                r = 1.65 + a * (0.45 * np.cos(3 * t) + 0.25 * np.sin(2 * t))
                pts.append(np.array([r * np.cos(t), -0.35 + r * np.sin(t), 0.0]))
            curve = VMobject().set_points_smoothly(pts).set_stroke(GOLD, 4.2)
            halo = curve.copy().set_stroke(GOLD, 11, opacity=0.18)

            # Numerical total curvature
            tot_k = 0.0
            for i in range(len(pts) - 2):
                v1 = pts[i + 1] - pts[i]
                v2 = pts[i + 2] - pts[i + 1]
                n1, n2 = np.linalg.norm(v1), np.linalg.norm(v2)
                if n1 > 1e-6 and n2 > 1e-6:
                    cos_ang = np.clip(np.dot(v1, v2) / (n1 * n2), -1.0, 1.0)
                    tot_k += np.arccos(cos_ang)
            tot_k = max(TAU, tot_k)
            ratio = tot_k / PI
            status = "Đường tròn phẳng (= 2π)" if a < 0.08 else "Uốn lượn (> 2π)"
            lbl = fit_lbl(f"∮ κ(s) ds ≈ {ratio:.2f}π  |  {status}", size=24, color=CYAN if a < 0.08 else CORAL, max_w=6.3).move_to([0, 2.55, 0])
            return VGroup(halo, curve, lbl)

        mob = always_redraw(build_fenchel)
        self.add(mob)
        self.play(deform.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(23.1)
        self.remove(mob)
        clear_stage(self, c3, p3)

    def act4_fary_milnor(self):
        c4 = act_chip("4 · Định lý Fáry–Milnor: Nút thắt luôn có ∮ κ ds > 4π", VIOLET)
        p4 = formula_pill("Nút thắt Trefoil (không thể tháo rời) ⇒ ∮ κ(s) ds > 4π", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=0.8)

        phi_tr = ValueTracker(0.0)
        prog_tr = ValueTracker(0.05)

        def trefoil_pt(t, phi):
            x = np.sin(t) + 2.0 * np.sin(2 * t)
            y = np.cos(t) - 2.0 * np.cos(2 * t)
            z = -np.sin(3 * t)
            return proj3d(np.array([x, y, z]) * 0.62, phi, 0.5) + np.array([0.0, -0.35, 0.0])

        def build_trefoil():
            phi = phi_tr.get_value()
            prog = prog_tr.get_value()
            ts_full = np.linspace(0, TAU, 200)
            pts_full = [trefoil_pt(t, phi) for t in ts_full]
            ghost = VMobject().set_points_smoothly(pts_full).set_stroke(SILVER, 2.2, opacity=0.25)

            ts_act = np.linspace(0, TAU * prog, max(12, int(200 * prog)))
            pts_act = [trefoil_pt(t, phi) for t in ts_act]
            curve = VMobject().set_points_smoothly(pts_act).set_stroke(VIOLET, 4.5)
            halo = curve.copy().set_stroke(VIOLET, 12, opacity=0.22)
            dot = Dot(pts_act[-1], radius=0.10, color=GOLD)

            k_val = 4.0 + 1.25 * prog
            lbl = fit_lbl(f"Nút ba lá Trefoil  |  ∮ κ ds ≈ {k_val:.2f}π > 4π", size=24, color=GOLD, max_w=6.3).move_to([0, 2.55, 0])
            return VGroup(ghost, halo, curve, dot, lbl)

        mob = always_redraw(build_trefoil)
        self.add(mob)
        self.play(prog_tr.animate.set_value(1.0), phi_tr.animate.set_value(1.4), run_time=14.0, rate_func=linear)
        self.wait(21.1)
        self.remove(mob)
        clear_stage(self, c4, p4)

    def act5_viviani(self):
        c5 = act_chip("5 · Đường cong Viviani: Giao tuyến Mặt cầu & Hình trụ", CORAL)
        p5 = formula_pill("γ(t) = (1 + cos t, sin t, 2 sin(t/2))  — Số 8 trên mặt cầu", CORAL)
        self.play(FadeIn(c5), FadeIn(p5), run_time=0.8)

        phi_tr = ValueTracker(0.35)
        prog_tr = ValueTracker(0.05)

        def viv_pt(t, phi):
            x = 1.0 + np.cos(t)
            y = np.sin(t)
            z = 2.0 * np.sin(t / 2.0)
            return proj3d(np.array([x, y, z]) * 0.95, phi, 0.42) + np.array([-0.3, -0.35, 0.0])

        def build_viviani():
            phi = phi_tr.get_value()
            prog = prog_tr.get_value()
            mobs = []
            # Sphere wireframe meridians
            for ang in np.linspace(0, PI, 6, endpoint=False):
                ts = np.linspace(0, TAU, 60)
                pts = [proj3d(np.array([2.0 * np.cos(ang) * np.cos(s), 2.0 * np.sin(ang) * np.cos(s), 2.0 * np.sin(s)]) * 0.95, phi, 0.42) + np.array([-0.3, -0.35, 0.0]) for s in ts]
                mobs.append(VMobject().set_points_smoothly(pts).set_stroke(SKY, 1.5, opacity=0.28))

            # Viviani curve
            ts_act = np.linspace(0, 2 * TAU * prog, max(16, int(200 * prog)))
            pts_act = [viv_pt(t, phi) for t in ts_act]
            curve = VMobject().set_points_smoothly(pts_act).set_stroke(CORAL, 4.5)
            halo = curve.copy().set_stroke(CORAL, 12, opacity=0.22)
            dot = Dot(pts_act[-1], radius=0.10, color=GOLD)
            lbl = fit_lbl("Giao tuyến hình số 8 trong không gian 3D", size=24, color=GOLD, max_w=6.3).move_to([0, 2.55, 0])
            mobs.extend([halo, curve, dot, lbl])
            return VGroup(*mobs)

        mob = always_redraw(build_viviani)
        self.add(mob)
        self.play(prog_tr.animate.set_value(1.0), phi_tr.animate.set_value(1.8), run_time=14.0, rate_func=linear)
        self.wait(21.1)
        self.remove(mob)
        clear_stage(self, c5, p5)
