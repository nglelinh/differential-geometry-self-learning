"""Satellite Math 9:16 Manim reel for Geodesics (1080x1920, 24fps, >=180s, no LaTeX)."""
import sys
from pathlib import Path
from manim import *
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sat_math_kit import (
    SAT_BG, SAT_CARD_BG, SAT_CARD_BORDER, SAT_ORANGE, SAT_YELLOW,
    SAT_TEAL, SAT_BLUE, SAT_MUTED, SERIF, SANS,
    fit_text, make_dotted_grid, make_bottom_orbit, make_top_chrome, make_card,
)


class GeodesicsReel(Scene):
    def construct(self):
        self.camera.background_color = SAT_BG
        prog = ValueTracker(0.01)

        grid = make_dotted_grid()
        orbits, orbit_dot = make_bottom_orbit(prog)
        chrome, bar = make_top_chrome(prog, "Tự học", "Toán", "HÌNH HỌC VI PHÂN")
        self.add(grid, orbits, orbit_dot, chrome, bar)

        # =====================================================================
        # ACT 1 (0s -> 36s): Flight path paradox (Mercator vs Great Circle)
        # =====================================================================
        h1 = fit_text("Đường bay sang Mỹ sao vòng qua Alaska?", size=30, color=WHITE, max_w=7.9, font=SERIF, weight=BOLD).move_to([0, 5.45, 0])
        s1 = fit_text("Đường thẳng trên bản đồ phẳng lại không phải ngắn nhất", size=20, color=SAT_MUTED, max_w=7.8).move_to([0, 4.88, 0])

        # Flat map frame (top visual)
        map_box = RoundedRectangle(width=7.4, height=3.1, corner_radius=0.18, color=SAT_CARD_BORDER, fill_color=SAT_CARD_BG, fill_opacity=0.92, stroke_width=1.8).move_to([0, 2.55, 0])
        lat_lines = VGroup(*[
            DashedLine([-3.4, y, 0], [3.4, y, 0], color=SAT_ORBIT if "SAT_ORBIT" in globals() else "#223456", stroke_width=1.2)
            for y in [1.75, 2.55, 3.35]
        ])
        p_hcm = np.array([-2.65, 1.95, 0])
        p_us = np.array([2.65, 2.65, 0])
        flat_line = DashedLine(p_hcm, p_us, color=SAT_ORANGE, stroke_width=3.2, dash_length=0.14)
        gc_pts = [
            p_hcm,
            np.array([-1.3, 3.15, 0]),
            np.array([0.0, 3.62, 0]),
            np.array([1.4, 3.30, 0]),
            p_us,
        ]
        gc_curve = VMobject(color=SAT_TEAL, stroke_width=4.5).set_points_smoothly(gc_pts)
        dot_hcm = Dot(p_hcm, radius=0.09, color=SAT_YELLOW)
        dot_us = Dot(p_us, radius=0.09, color=SAT_YELLOW)
        lbl_hcm = fit_text("TP.HCM", size=17, color=SAT_YELLOW, max_w=1.4, weight=BOLD).next_to(dot_hcm, DOWN, buff=0.10)
        lbl_us = fit_text("Mỹ", size=17, color=SAT_YELLOW, max_w=1.0, weight=BOLD).next_to(dot_us, DOWN, buff=0.10)
        lbl_ak = fit_text("Gần Alaska (ngắn nhất!)", size=17, color=SAT_TEAL, max_w=3.2, weight=BOLD).move_to([0.0, 3.90, 0])
        lbl_flat = fit_text("Đường thẳng bản đồ (dài hơn)", size=16, color=SAT_ORANGE, max_w=3.8).move_to([0.0, 1.50, 0])

        # Sphere below map showing Great Circle
        sp_c = np.array([0.0, -1.25, 0.0])
        sp_r = 1.65
        sphere_bg = Circle(radius=sp_r, color=SAT_BLUE, fill_color="#0B182E", fill_opacity=0.85, stroke_width=2.2).move_to(sp_c)
        equator_e = Ellipse(width=sp_r * 2, height=sp_r * 0.52, color=SAT_CARD_BORDER, stroke_width=1.5).move_to(sp_c)
        meridian_e = Ellipse(width=sp_r * 0.72, height=sp_r * 2, color=SAT_CARD_BORDER, stroke_width=1.5).move_to(sp_c)
        gc_arc = ArcBetweenPoints(sp_c + [-1.15, -0.35, 0], sp_c + [1.15, 0.25, 0], angle=-1.15, color=SAT_TEAL, stroke_width=5.0)

        t_fly = ValueTracker(0.0)
        plane_map = always_redraw(lambda: Dot(gc_curve.point_from_proportion(t_fly.get_value() % 1.0), radius=0.11, color=WHITE))
        plane_glow = always_redraw(lambda: Dot(gc_curve.point_from_proportion(t_fly.get_value() % 1.0), radius=0.22, color=SAT_TEAL, fill_opacity=0.35))
        plane_sp = always_redraw(lambda: Dot(gc_arc.point_from_proportion(t_fly.get_value() % 1.0), radius=0.10, color=SAT_YELLOW))

        c1 = make_card("Đường tròn lớn (Great Circle)", "Cắt mặt cầu bằng mặt phẳng qua tâm cầu", accent=SAT_TEAL, height=1.30, stamp_text="NGẮN NHẤT").move_to([0, -4.45, 0])

        self.play(FadeIn(h1, shift=DOWN * 0.15), FadeIn(s1), FadeIn(map_box), FadeIn(lat_lines), run_time=1.4)
        self.play(Create(flat_line), FadeIn(dot_hcm, dot_us, lbl_hcm, lbl_us, lbl_flat), run_time=2.0)
        self.play(Create(gc_curve), FadeIn(lbl_ak), FadeIn(sphere_bg, equator_e, meridian_e), Create(gc_arc), run_time=2.6)
        self.add(plane_glow, plane_map, plane_sp)
        self.play(t_fly.animate.set_value(2.0), prog.animate.set_value(0.11), run_time=14.0, rate_func=linear)
        self.play(FadeIn(c1, shift=UP * 0.2), t_fly.animate.set_value(4.0), prog.animate.set_value(0.195), run_time=16.0, rate_func=linear)

        act1_grp = VGroup(h1, s1, map_box, lat_lines, flat_line, gc_curve, dot_hcm, dot_us, lbl_hcm, lbl_us, lbl_ak, lbl_flat, sphere_bg, equator_e, meridian_e, gc_arc, plane_glow, plane_map, plane_sp, c1)
        self.play(FadeOut(act1_grp), run_time=1.0)

        # =====================================================================
        # ACT 2 (37s -> 77s): Parallel Transport ("Hiệp sĩ cầm thương")
        # =====================================================================
        h2 = fit_text("Vận chuyển song song trên mặt cong", size=30, color=WHITE, max_w=7.9, font=SERIF, weight=BOLD).move_to([0, 5.45, 0])
        s2 = fit_text("Hiệp sĩ giữ nguyên hướng cây thương, không xoay trái phải", size=20, color=SAT_MUTED, max_w=7.8).move_to([0, 4.88, 0])

        # Curved ridge / dome visual
        dome_c = np.array([0.0, 0.8, 0.0])
        dome = Circle(radius=2.55, color=SAT_BLUE, fill_color="#0B182E", fill_opacity=0.88, stroke_width=2.2).move_to(dome_c)
        dome_rings = VGroup(*[
            Ellipse(width=5.1 * np.cos(a), height=1.25 * np.cos(a), color="#1D3358", stroke_width=1.3).move_to(dome_c + UP * 2.55 * np.sin(a))
            for a in [0.0, 0.45, -0.45]
        ])
        geo_path = ArcBetweenPoints(dome_c + [-2.05, -0.75, 0], dome_c + [2.05, 0.65, 0], angle=-0.95, color=SAT_TEAL, stroke_width=5.0)

        # Holonomy triangle on lower half of dome
        tri_pts = [dome_c + [0.0, 1.85, 0], dome_c + [-1.45, -0.95, 0], dome_c + [1.45, -0.95, 0]]
        holo_tri = VGroup(
            ArcBetweenPoints(tri_pts[0], tri_pts[1], angle=0.35, color=SAT_ORANGE, stroke_width=3.2),
            ArcBetweenPoints(tri_pts[1], tri_pts[2], angle=0.35, color=SAT_ORANGE, stroke_width=3.2),
            ArcBetweenPoints(tri_pts[2], tri_pts[0], angle=0.35, color=SAT_ORANGE, stroke_width=3.2),
        )

        t_k = ValueTracker(0.0)
        def _knight_spear():
            u = np.clip(t_k.get_value(), 0.0, 1.0)
            p0 = geo_path.point_from_proportion(u)
            p1 = geo_path.point_from_proportion(min(1.0, u + 0.02))
            p_prev = geo_path.point_from_proportion(max(0.0, u - 0.02))
            d = p1 - p_prev
            nrm = np.linalg.norm(d)
            d = d / nrm if nrm > 1e-6 else np.array([1.0, 0.0, 0.0])
            spear = Arrow(p0, p0 + d * 1.15, buff=0, color=SAT_YELLOW, stroke_width=5.0, max_tip_length_to_length_ratio=0.22)
            dot = Dot(p0, radius=0.11, color=WHITE)
            return VGroup(spear, dot)

        knight = always_redraw(_knight_spear)
        lbl_kg = fit_text("κ_g = 0  (Không bẻ lái)", size=22, color=SAT_TEAL, max_w=4.5, weight=BOLD).move_to([0, -2.35, 0])
        c2 = make_card("Định nghĩa Đường trắc địa", "Véc-tơ tiếp tuyến được vận chuyển song song dọc chính nó", accent=SAT_ORANGE, height=1.35, stamp_text="κ_g = 0").move_to([0, -4.45, 0])

        self.play(FadeIn(h2, shift=DOWN * 0.15), FadeIn(s2), FadeIn(dome, dome_rings), Create(geo_path), run_time=2.0)
        self.add(knight)
        self.play(t_k.animate.set_value(1.0), FadeIn(lbl_kg), prog.animate.set_value(0.28), run_time=12.0, rate_func=linear)
        self.play(FadeIn(c2, shift=UP * 0.2), Create(holo_tri), t_k.animate.set_value(0.0), prog.animate.set_value(0.35), run_time=12.0, rate_func=linear)
        self.play(t_k.animate.set_value(1.0), prog.animate.set_value(0.415), run_time=13.0, rate_func=linear)

        act2_grp = VGroup(h2, s2, dome, dome_rings, geo_path, holo_tri, knight, lbl_kg, c2)
        self.play(FadeOut(act2_grp), run_time=1.0)

        # =====================================================================
        # ACT 3 (78s -> 118s): Equator vs 45°N Latitude + Christoffel Equation
        # =====================================================================
        h3 = fit_text("Xích đạo vs. Vĩ tuyến 45° Bắc", size=30, color=WHITE, max_w=7.9, font=SERIF, weight=BOLD).move_to([0, 5.45, 0])
        s3 = fit_text("Khóa cứng bánh lái: xe trên vĩ tuyến 45° sẽ trôi xuống Xích đạo!", size=20, color=SAT_MUTED, max_w=7.8).move_to([0, 4.88, 0])

        g_c = np.array([0.0, 1.0, 0.0])
        g_r = 2.45
        globe = Circle(radius=g_r, color=SAT_BLUE, fill_color="#0B182E", fill_opacity=0.88, stroke_width=2.2).move_to(g_c)
        eq_ring = Ellipse(width=g_r * 2.0, height=0.68, color=SAT_TEAL, stroke_width=3.6).move_to(g_c)
        lat45_y = g_c[1] + g_r * np.sin(PI / 4)
        lat45_w = g_r * 2.0 * np.cos(PI / 4)
        lat45_ring = DashedEllipse(width=lat45_w, height=0.46, color=SAT_ORANGE, stroke_width=2.8).move_to([0, lat45_y, 0]) if "DashedEllipse" in globals() else Ellipse(width=lat45_w, height=0.46, color=SAT_ORANGE, stroke_width=2.6).move_to([0, lat45_y, 0])

        lbl_eq = fit_text("Xích đạo: κ_g = 0 (Trắc địa)", size=18, color=SAT_TEAL, max_w=3.5, weight=BOLD).move_to([-2.0, 0.15, 0])
        lbl_45 = fit_text("Vĩ tuyến 45°: κ_g = 1 (Trôi xuống!)", size=18, color=SAT_ORANGE, max_w=3.8, weight=BOLD).move_to([1.5, 3.25, 0])

        # Drifting geodesic from 45°N down to Equator
        drift_pts = [
            np.array([-1.4, lat45_y - 0.14, 0]),
            np.array([-0.5, lat45_y - 0.32, 0]),
            np.array([0.5, g_c[1] + 0.65, 0]),
            np.array([1.6, g_c[1] - 0.25, 0]),
        ]
        drift_path = VMobject(color=SAT_YELLOW, stroke_width=4.2).set_points_smoothly(drift_pts)
        t_car = ValueTracker(0.0)
        car_eq = always_redraw(lambda: Dot(eq_ring.point_from_proportion(t_car.get_value() % 1.0), radius=0.10, color=SAT_TEAL))
        car_drift = always_redraw(lambda: Dot(drift_path.point_from_proportion(np.clip(t_car.get_value() % 1.2, 0.0, 1.0)), radius=0.11, color=SAT_YELLOW))

        eq_card = make_card("Phương trình trắc địa:  u'' + Γ · u' · u' = 0", "Ký hiệu Christoffel Γ đo hoàn toàn từ metric nội tại g_ij", accent=SAT_YELLOW, height=1.38, stamp_text="NỘI TẠI").move_to([0, -4.45, 0])

        self.play(FadeIn(h3, shift=DOWN * 0.15), FadeIn(s3), FadeIn(globe, eq_ring, lat45_ring, lbl_eq, lbl_45), run_time=2.0)
        self.play(Create(drift_path), run_time=2.0)
        self.add(car_eq, car_drift)
        self.play(t_car.animate.set_value(2.0), prog.animate.set_value(0.52), run_time=17.0, rate_func=linear)
        self.play(FadeIn(eq_card, shift=UP * 0.2), t_car.animate.set_value(4.0), prog.animate.set_value(0.64), run_time=18.0, rate_func=linear)

        act3_grp = VGroup(h3, s3, globe, eq_ring, lat45_ring, lbl_eq, lbl_45, drift_path, car_eq, car_drift, eq_card)
        self.play(FadeOut(act3_grp), run_time=1.0)

        # =====================================================================
        # ACT 4 (119s -> 156s): Cylinder Helix Unrolling into a Straight Line
        # =====================================================================
        h4 = fit_text("Đường xoắn ốc trên ống trụ", size=30, color=WHITE, max_w=7.9, font=SERIF, weight=BOLD).move_to([0, 5.45, 0])
        s4 = fit_text("Trải phẳng ống trụ ra giấy: đường xoắn ốc thành đường thẳng tắp", size=20, color=SAT_MUTED, max_w=7.8).move_to([0, 4.88, 0])

        # Left/Top: Cylinder with helix; Right/Bottom: Unrolled flat rectangle with diagonal line
        cyl_c = np.array([-1.95, 1.1, 0])
        cyl_body = RoundedRectangle(width=2.3, height=3.6, corner_radius=0.25, color=SAT_BLUE, fill_color="#0B182E", fill_opacity=0.85, stroke_width=2.0).move_to(cyl_c)
        cyl_top = Ellipse(width=2.3, height=0.46, color=SAT_BLUE, fill_color="#112240", fill_opacity=0.9, stroke_width=2.0).move_to(cyl_c + UP * 1.8)
        helix_front = VMobject(color=SAT_TEAL, stroke_width=4.5).set_points_smoothly([
            cyl_c + [-1.1, -1.5, 0], cyl_c + [0.0, -0.8, 0], cyl_c + [1.1, -0.2, 0]
        ])
        helix_front2 = VMobject(color=SAT_TEAL, stroke_width=4.5).set_points_smoothly([
            cyl_c + [-1.1, 0.4, 0], cyl_c + [0.0, 1.1, 0], cyl_c + [1.1, 1.65, 0]
        ])
        helix_back = DashedLine(cyl_c + [1.1, -0.2, 0], cyl_c + [-1.1, 0.4, 0], color=SAT_TEAL, stroke_width=2.2)

        arrow_unroll = Arrow([-0.55, 1.1, 0], [0.55, 1.1, 0], color=SAT_ORANGE, stroke_width=4.5)
        lbl_unroll = fit_text("Trải phẳng", size=17, color=SAT_ORANGE, max_w=1.5, weight=BOLD).next_to(arrow_unroll, UP, buff=0.10)

        flat_rect = Rectangle(width=2.8, height=3.6, color=SAT_TEAL, fill_color="#0D1E34", fill_opacity=0.88, stroke_width=2.2).move_to([2.15, 1.1, 0])
        flat_diag = Line(flat_rect.get_corner(DL) + [0.1, 0.25, 0], flat_rect.get_corner(UR) + [-0.1, -0.25, 0], color=SAT_YELLOW, stroke_width=5.0)
        lbl_straight = fit_text("Đường thẳng!", size=18, color=SAT_YELLOW, max_w=2.4, weight=BOLD).next_to(flat_rect, DOWN, buff=0.18)

        t_hx = ValueTracker(0.0)
        dot_flat = always_redraw(lambda: Dot(flat_diag.point_from_proportion(t_hx.get_value() % 1.0), radius=0.10, color=WHITE))
        dot_cyl = always_redraw(lambda: Dot(
            helix_front.point_from_proportion((t_hx.get_value() * 2.0) % 1.0) if (t_hx.get_value() % 1.0) < 0.5
            else helix_front2.point_from_proportion(((t_hx.get_value() * 2.0) % 1.0)),
            radius=0.10, color=SAT_YELLOW,
        ))

        c4 = make_card("Ngắn nhất cục bộ vs. Toàn cục", "Mọi đường ngắn nhất là trắc địa, nhưng đi quá nửa vòng sẽ không còn ngắn nhất", accent=SAT_TEAL, height=1.38, stamp_text="ĐẲNG CỰ").move_to([0, -4.45, 0])

        self.play(FadeIn(h4, shift=DOWN * 0.15), FadeIn(s4), FadeIn(cyl_body, cyl_top), Create(helix_front), Create(helix_back), Create(helix_front2), run_time=2.5)
        self.play(GrowArrow(arrow_unroll), FadeIn(lbl_unroll, flat_rect), Create(flat_diag), FadeIn(lbl_straight), run_time=2.5)
        self.add(dot_flat, dot_cyl)
        self.play(t_hx.animate.set_value(2.0), prog.animate.set_value(0.74), run_time=15.0, rate_func=linear)
        self.play(FadeIn(c4, shift=UP * 0.2), t_hx.animate.set_value(4.0), prog.animate.set_value(0.84), run_time=16.0, rate_func=linear)

        act4_grp = VGroup(h4, s4, cyl_body, cyl_top, helix_front, helix_back, helix_front2, arrow_unroll, lbl_unroll, flat_rect, flat_diag, lbl_straight, dot_flat, dot_cyl, c4)
        self.play(FadeOut(act4_grp), run_time=1.0)

        # =====================================================================
        # ACT 5 (157s -> 184s): General Relativity Spacetime Well + CTA
        # =====================================================================
        h5 = fit_text("Từ Vũ trụ đến Trí tuệ nhân tạo", size=30, color=WHITE, max_w=7.9, font=SERIF, weight=BOLD).move_to([0, 5.45, 0])
        s5 = fit_text("Hành tinh và tia sáng đi theo đường trắc địa trong không-thời gian cong", size=20, color=SAT_MUTED, max_w=7.8).move_to([0, 4.88, 0])

        well_c = np.array([0.0, 0.95, 0.0])
        well_rings = VGroup(*[
            Ellipse(width=5.8 * r, height=2.2 * r, color=SAT_BLUE, stroke_width=1.4, stroke_opacity=0.65).move_to(well_c + DOWN * (1.0 - r) * 1.1)
            for r in [1.0, 0.78, 0.56, 0.34]
        ])
        star = VGroup(
            Dot(well_c + DOWN * 0.65, radius=0.42, color=SAT_ORANGE, fill_opacity=0.30),
            Dot(well_c + DOWN * 0.65, radius=0.22, color=SAT_YELLOW, fill_opacity=1.0),
        )
        photon_path = VMobject(color=SAT_TEAL, stroke_width=4.5).set_points_smoothly([
            [-3.4, 2.35, 0], [-1.3, 1.65, 0], [0.1, 1.15, 0], [1.6, 1.55, 0], [3.4, 2.25, 0]
        ])
        t_ph = ValueTracker(0.0)
        photon = always_redraw(lambda: VGroup(
            Dot(photon_path.point_from_proportion(t_ph.get_value() % 1.0), radius=0.22, color=SAT_TEAL, fill_opacity=0.35),
            Dot(photon_path.point_from_proportion(t_ph.get_value() % 1.0), radius=0.09, color=WHITE, fill_opacity=1.0),
        ))

        cta = make_card("Đọc bài giảng chi tiết bên dưới", "Tiếp theo: Độ cong đồ thị & Dòng chảy Ricci trong AI", accent=SAT_ORANGE, height=1.35, stamp_text="TỰ HỌC").move_to([0, -4.45, 0])

        self.play(FadeIn(h5, shift=DOWN * 0.15), FadeIn(s5), FadeIn(well_rings, star), Create(photon_path), run_time=2.5)
        self.add(photon)
        self.play(t_ph.animate.set_value(1.5), prog.animate.set_value(0.92), run_time=11.5, rate_func=linear)
        self.play(FadeIn(cta, shift=UP * 0.2), t_ph.animate.set_value(3.0), prog.animate.set_value(1.0), run_time=12.0, rate_func=linear)
        self.wait(0.5)
