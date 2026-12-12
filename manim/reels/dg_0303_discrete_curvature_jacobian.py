"""Vertical 9:16 Manim reel: Discrete Curvature (Angle Defect), Near-Isometric Maps & Neural Jacobian Fields."""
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


class DiscreteCurvatureJacobian(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        bg = starfield()
        header = make_header("HÌNH HỌC VI PHÂN · HIỆN ĐẠI", "Độ Cong Rời Rạc & Neural Jacobian")
        self.play(FadeIn(bg), FadeIn(header), run_time=1.0)

        self.act1_smooth_to_mesh()
        self.act2_angle_defect()
        self.act3_near_isometric()
        self.act4_neural_jacobian_fields()
        self.act5_cylinder_jacobian_check()

    def act1_smooth_to_mesh(self):
        c1 = act_chip("1 · Từ Bề mặt Trơn sang Lưới Tam giác Rời rạc (DDG)", SKY)
        p1 = formula_pill("Mỗi tam giác đều phẳng  ⇒  Độ cong Gauss K tập trung tại các đỉnh lưới!", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=0.8)

        res_tr = ValueTracker(4.0)

        def build_mesh():
            n = int(round(res_tr.get_value()))
            center = np.array([0.0, -0.5, 0.0])
            R = 1.95
            lines = []
            # Build icosphere-like latitude-longitude triangle mesh
            rings = max(3, n)
            segs = max(6, n * 2)
            verts = []
            for i in range(rings + 1):
                ph = i / rings * np.pi
                row = []
                for j in range(segs):
                    th = j / segs * 2 * np.pi
                    raw = np.array([R * np.sin(ph) * np.cos(th), R * np.sin(ph) * np.sin(th), R * np.cos(ph)])
                    row.append(center + proj3d(raw, 0.45, 0.42))
                verts.append(row)

            for i in range(rings):
                for j in range(segs):
                    jn = (j + 1) % segs
                    p00, p01 = verts[i][j], verts[i][jn]
                    p10, p11 = verts[i + 1][j], verts[i + 1][jn]
                    lines.append(Line(p00, p01, color=SKY, stroke_width=1.6, stroke_opacity=0.55))
                    lines.append(Line(p00, p10, color=TEAL, stroke_width=1.6, stroke_opacity=0.55))
                    lines.append(Line(p00, p11, color=MINT, stroke_width=1.3, stroke_opacity=0.45))

            v_dot = Dot(verts[rings // 3][segs // 4], radius=0.11, color=GOLD)
            lbl = fit_lbl(
                f"Độ mịn lưới: {rings * segs * 2} tam giác  |  Độ cong dồn về đỉnh",
                size=24, color=GOLD, max_w=6.3,
            ).move_to([0, 2.35, 0])
            return VGroup(*lines, v_dot, lbl)

        mob = always_redraw(build_mesh)
        self.add(mob)
        self.play(res_tr.animate.set_value(10.0), run_time=14.0, rate_func=smooth)
        self.wait(20.7)
        self.remove(mob)
        clear_stage(self, c1, p1)

    def act2_angle_defect(self):
        c2 = act_chip("2 · Góc thiếu Θ(v) = 2π - Σθᵢ đo độ cong tại đỉnh", MINT)
        p2 = formula_pill("Đỉnh lập phương: 2π - 3(π/2) = +π/2 > 0  |  Lưới phẳng: 0  |  7 tam giác: -π/3 < 0", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=0.8)

        n_tr = ValueTracker(4.0)  # sweep from 4*60=240 deg (positive) -> 6*60=360 (flat) -> 7*60=420 (negative)

        def build_defect():
            k = n_tr.get_value()
            center = np.array([0.0, -0.45, 0.0])
            R = 1.95
            total_deg = k * 60.0
            total_rad = np.radians(total_deg)
            defect_deg = 360.0 - total_deg

            wedges = []
            n_full = int(np.floor(k))
            for i in range(n_full + 1):
                a0 = i * (np.pi / 3.0)
                span = np.pi / 3.0 if i < n_full else (k - n_full) * (np.pi / 3.0)
                if span < 0.03:
                    continue
                p1 = center + R * np.array([np.cos(a0), np.sin(a0), 0.0])
                p2 = center + R * np.array([np.cos(a0 + span), np.sin(a0 + span), 0.0])
                col = MINT if defect_deg > 5 else (GOLD if abs(defect_deg) <= 5 else CORAL)
                tri = Polygon(center, p1, p2, color=col, fill_color=col, fill_opacity=0.22, stroke_width=2.5)
                wedges.append(tri)

            v_dot = Dot(center, radius=0.10, color=WHITE)
            sign_txt = "Cong dương (K > 0)" if defect_deg > 5 else ("Phẳng (K = 0)" if abs(defect_deg) <= 5 else "Yên ngựa (K < 0)")
            lbl = fit_lbl(
                f"Tổng góc: {total_deg:.0f}°  |  Góc thiếu Θ = {defect_deg:+.0f}°  ({sign_txt})",
                size=23, color=GOLD, max_w=6.3,
            ).move_to([0, 2.35, 0])
            return VGroup(*wedges, v_dot, lbl)

        mob = always_redraw(build_defect)
        self.add(mob)
        self.play(n_tr.animate.set_value(7.0), run_time=14.0, rate_func=smooth)
        self.wait(21.7)
        self.remove(mob)
        clear_stage(self, c2, p2)

    def act3_near_isometric(self):
        c3 = act_chip("3 · Ánh xạ Gần Đẳng cự: Bảo toàn Metric I₁ ≈ F*I₂", GOLD)
        p3 = formula_pill("Tấm vải uốn cong trong 3D nhưng khoảng cách dọc thớ vải (Metric I) không đổi", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=0.8)

        bend = ValueTracker(0.0)

        def build_cloth():
            b = bend.get_value()
            lines = []
            for v in np.linspace(-1.2, 1.2, 7):
                pts = []
                for u in np.linspace(-1.8, 1.8, 28):
                    z = b * 0.65 * np.sin(1.8 * u)
                    raw = np.array([u, v, z])
                    pts.append(proj3d(raw, 0.45, 0.48) + np.array([0.0, -0.45, 0.0]))
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(SKY, 2.5, opacity=0.78))

            for u in np.linspace(-1.8, 1.8, 9):
                pts = []
                for v in np.linspace(-1.2, 1.2, 14):
                    z = b * 0.65 * np.sin(1.8 * u)
                    raw = np.array([u, v, z])
                    pts.append(proj3d(raw, 0.45, 0.48) + np.array([0.0, -0.45, 0.0]))
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(MINT, 2.2, opacity=0.72))

            lbl = fit_lbl(
                f"Biến dạng ngoại tại: {int(b * 100)}%  |  Thớ vải nội tại: KHÔNG GIÃN",
                size=24, color=GOLD, max_w=6.3,
            ).move_to([0, 2.35, 0])
            return VGroup(*lines, lbl)

        mob = always_redraw(build_cloth)
        self.add(mob)
        self.play(bend.animate.set_value(1.0), run_time=14.0, rate_func=smooth)
        self.wait(20.7)
        self.remove(mob)
        clear_stage(self, c3, p3)

    def act4_neural_jacobian_fields(self):
        c4 = act_chip("4 · Neural Jacobian Fields: Học vi phân dF rồi ghép Poisson", VIOLET)
        p4 = formula_pill("min_F Σ A_t ||dF_t - J_t||²  ⇒  Khái quát tốt trên mọi cấu trúc lưới bất kỳ", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=0.8)

        steps = [
            ("Bước 1: Nhập lưới tam giác nguồn M", "Mỗi tam giác t có mặt phẳng tiếp tuyến riêng", SKY, 1.2),
            ("Bước 2: Mạng nơ-ron dự đoán trường Jacobian J_t", "Học biến đổi tuyến tính dF_t thay vì tọa độ đỉnh", MINT, -0.2),
            ("Bước 3: Giải hệ tuyến tính Poisson toàn cục", "Ghép các ma trận J_t thành bề mặt 3D mượt mà", GOLD, -1.6),
        ]
        mobs = []
        for title, desc, col, y in steps:
            box = RoundedRectangle(
                width=6.8, height=1.15, corner_radius=0.22,
                color=col, fill_color="#081c24", fill_opacity=0.90, stroke_width=2.2,
            ).move_to([0, y, 0])
            t1 = fit_lbl(title, size=24, color=col, max_w=6.2).move_to([0, y + 0.25, 0])
            t2 = fit_lbl(desc, size=20, color=WHITE, max_w=6.2).move_to([0, y - 0.22, 0])
            grp = VGroup(box, t1, t2)
            mobs.append(grp)
            self.play(FadeIn(grp, shift=UP * 0.15), run_time=1.3)

        self.wait(31.0)
        clear_stage(self, c4, p4, *mobs)

    def act5_cylinder_jacobian_check(self):
        c5 = act_chip("5 · Kiểm chứng Jacobian JᵀJ = I₁ khi cuộn mặt trụ", CORAL)
        p5 = formula_pill("Hai cột của J trực chuẩn tại mọi điểm  ⇒  F*I₂ = JᵀJ = diag(1, 1) = I₁", CORAL)
        self.play(FadeIn(c5), FadeIn(p5), run_time=0.8)

        roll = ValueTracker(0.0)

        def build_jac():
            t = roll.get_value()
            theta_max = 0.05 + t * (1.75 * np.pi)
            R = 3.2 / theta_max

            def pt(u_n, v_n):
                ang = u_n * (theta_max / 2.0)
                if t < 0.02:
                    raw = np.array([u_n * 1.6, v_n * 1.2, 0.0])
                else:
                    raw = np.array([R * np.sin(ang), v_n * 1.2, R * (1.0 - np.cos(ang)) - 0.5])
                return proj3d(raw, 0.48, 0.50) + np.array([0.0, -0.5, 0.0])

            lines = []
            for u in np.linspace(-1, 1, 7):
                pts = [pt(u, v) for v in np.linspace(-1, 1, 14)]
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(SKY, 2.2, opacity=0.72))
            for v in np.linspace(-1, 1, 5):
                pts = [pt(u, v) for u in np.linspace(-1, 1, 20)]
                lines.append(VMobject().set_points_smoothly(pts).set_stroke(CORAL, 2.2, opacity=0.72))

            p0 = pt(0.0, 0.0)
            ju = Arrow(p0, pt(0.38, 0.0), buff=0, color=GOLD, stroke_width=5)
            jv = Arrow(p0, pt(0.0, 0.45), buff=0, color=MINT, stroke_width=5)
            lbl = fit_lbl(
                f"Độ cuộn: {int(t * 100)}%  |  JᵀJ = [[1.00, 0.00], [0.00, 1.00]]",
                size=24, color=GOLD, max_w=6.3,
            ).move_to([0, 2.35, 0])
            return VGroup(*lines, ju, jv, lbl)

        mob = always_redraw(build_jac)
        self.add(mob)
        self.play(roll.animate.set_value(1.0), run_time=14.0, rate_func=smooth)
        self.wait(20.7)
        self.remove(mob)
        clear_stage(self, c5, p5)
