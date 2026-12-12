"""Satellite Math 9:16 Manim reel for Graph Ollivier-Ricci Curvature & Ricci Flow (1080x1920, 24fps, >=180s, no LaTeX)."""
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


class GraphRicciFlowReel(Scene):
    def construct(self):
        self.camera.background_color = SAT_BG
        prog = ValueTracker(0.01)

        grid = make_dotted_grid()
        orbits, orbit_dot = make_bottom_orbit(prog)
        chrome, bar = make_top_chrome(prog, "Tự học", "Toán", "HÌNH HỌC VI PHÂN")
        self.add(grid, orbits, orbit_dot, chrome, bar)

        # =====================================================================
        # ACT 1 (0s -> 36s): Graphs without (x,y,z) coordinates
        # =====================================================================
        h1 = fit_text("Đồ thị không có tọa độ (x, y, z)", size=30, color=WHITE, max_w=7.9, font=SERIF, weight=BOLD).move_to([0, 5.45, 0])
        s1 = fit_text("Làm sao đo độ cong khi không có mặt phẳng tiếp tuyến?", size=20, color=SAT_MUTED, max_w=7.8).move_to([0, 4.88, 0])

        node_coords = [
            [-2.4, 2.2, 0], [-0.9, 3.1, 0], [0.9, 2.9, 0], [2.4, 2.0, 0],
            [-1.7, 0.4, 0], [0.0, 1.1, 0], [1.8, 0.2, 0], [0.1, -0.9, 0],
        ]
        edge_pairs = [(0, 1), (1, 2), (2, 3), (0, 4), (1, 5), (2, 5), (3, 6), (4, 5), (5, 6), (4, 7), (5, 7), (6, 7)]
        g_edges = VGroup(*[Line(node_coords[a], node_coords[b], color=SAT_BLUE, stroke_width=2.5) for a, b in edge_pairs])
        g_nodes = VGroup(*[
            VGroup(
                Dot(p, radius=0.22, color=SAT_TEAL, fill_opacity=0.22),
                Dot(p, radius=0.11, color=SAT_TEAL, fill_opacity=1.0),
            )
            for p in node_coords
        ])

        t_pkt = ValueTracker(0.0)
        pkts = always_redraw(lambda: VGroup(*[
            Dot(
                Line(node_coords[a], node_coords[b]).point_from_proportion((t_pkt.get_value() + k * 0.23) % 1.0),
                radius=0.07, color=SAT_YELLOW,
            )
            for k, (a, b) in enumerate(edge_pairs[:6])
        ]))

        badge_no = fit_text("Không có tọa độ R³  →  Chỉ có bước nhảy d(i, j)", size=20, color=SAT_ORANGE, max_w=7.4, weight=BOLD).move_to([0, -2.15, 0])
        c1 = make_card("Độ cong nội tại trên mạng lưới", "Chi phối trực tiếp dòng chảy thông tin trong mạng nơ-ron đồ thị (GNN)", accent=SAT_TEAL, height=1.35, stamp_text="NỘI TẠI").move_to([0, -4.45, 0])

        self.play(FadeIn(h1, shift=DOWN * 0.15), FadeIn(s1), Create(g_edges), FadeIn(g_nodes), run_time=2.5)
        self.add(pkts)
        self.play(t_pkt.animate.set_value(2.0), FadeIn(badge_no), prog.animate.set_value(0.11), run_time=15.0, rate_func=linear)
        self.play(FadeIn(c1, shift=UP * 0.2), t_pkt.animate.set_value(4.0), prog.animate.set_value(0.195), run_time=17.5, rate_func=linear)

        act1_grp = VGroup(h1, s1, g_edges, g_nodes, pkts, badge_no, c1)
        self.play(FadeOut(act1_grp), run_time=1.0)

        # =====================================================================
        # ACT 2 (37s -> 77s): Ollivier-Ricci Curvature & Optimal Transport W1
        # =====================================================================
        h2 = fit_text("Độ cong Ollivier–Ricci", size=30, color=WHITE, max_w=7.9, font=SERIF, weight=BOLD).move_to([0, 5.45, 0])
        s2 = fit_text("So sánh hai đám mây xác suất láng giềng quanh cạnh (i, j)", size=20, color=SAT_MUTED, max_w=7.8).move_to([0, 4.88, 0])

        pi = np.array([-1.55, 1.0, 0.0])
        pj = np.array([1.55, 1.0, 0.0])
        edge_ij = Line(pi, pj, color=WHITE, stroke_width=4.5)
        cloud_i = Circle(radius=1.55, color=SAT_TEAL, fill_color=SAT_TEAL, fill_opacity=0.14, stroke_width=2.2).move_to(pi)
        cloud_j = Circle(radius=1.55, color=SAT_ORANGE, fill_color=SAT_ORANGE, fill_opacity=0.14, stroke_width=2.2).move_to(pj)
        dot_i = Dot(pi, radius=0.16, color=SAT_TEAL)
        dot_j = Dot(pj, radius=0.16, color=SAT_ORANGE)
        lbl_i = fit_text("i", size=24, color=WHITE, max_w=0.6, weight=BOLD).next_to(dot_i, DOWN, buff=0.15)
        lbl_j = fit_text("j", size=24, color=WHITE, max_w=0.6, weight=BOLD).next_to(dot_j, DOWN, buff=0.15)
        lbl_mu_i = fit_text("Đám mây μ_i", size=19, color=SAT_TEAL, max_w=2.4, weight=BOLD).move_to(pi + UP * 1.95)
        lbl_mu_j = fit_text("Đám mây μ_j", size=19, color=SAT_ORANGE, max_w=2.4, weight=BOLD).move_to(pj + UP * 1.95)

        t_ot = ValueTracker(0.0)
        ot_dots = always_redraw(lambda: VGroup(*[
            Dot(
                interpolate(pi + np.array([-0.7, y_off, 0]), pj + np.array([0.7, y_off, 0]), t_ot.get_value() % 1.0),
                radius=0.085, color=SAT_YELLOW,
            )
            for y_off in [-0.75, 0.0, 0.75]
        ]))

        lbl_w1 = fit_text("Khoảng cách vận chuyển tối ưu W₁(μ_i, μ_j)", size=20, color=SAT_YELLOW, max_w=7.2, weight=BOLD).move_to([0, -1.65, 0])
        c2 = make_card("κ(i, j) = 1 − W₁(μ_i, μ_j) / d(i, j)", "Hai đám mây gần nhau → κ > 0  |  Tách xa nhau → κ < 0", accent=SAT_YELLOW, height=1.38, stamp_text="WASSERSTEIN").move_to([0, -4.45, 0])

        self.play(FadeIn(h2, shift=DOWN * 0.15), FadeIn(s2), FadeIn(cloud_i, cloud_j), Create(edge_ij), FadeIn(dot_i, dot_j, lbl_i, lbl_j, lbl_mu_i, lbl_mu_j), run_time=2.5)
        self.add(ot_dots)
        self.play(t_ot.animate.set_value(2.0), FadeIn(lbl_w1), prog.animate.set_value(0.30), run_time=17.5, rate_func=linear)
        self.play(FadeIn(c2, shift=UP * 0.2), t_ot.animate.set_value(4.0), prog.animate.set_value(0.415), run_time=19.0, rate_func=linear)

        act2_grp = VGroup(h2, s2, cloud_i, cloud_j, edge_ij, dot_i, dot_j, lbl_i, lbl_j, lbl_mu_i, lbl_mu_j, ot_dots, lbl_w1, c2)
        self.play(FadeOut(act2_grp), run_time=1.0)

        # =====================================================================
        # ACT 3 (78s -> 115s): Triangle K3 (kappa = +1/2) & Over-smoothing
        # =====================================================================
        h3 = fit_text("Độ cong dương: Làm mượt quá mức", size=30, color=WHITE, max_w=7.9, font=SERIF, weight=BOLD).move_to([0, 5.45, 0])
        s3 = fit_text("Tam giác K₃ chung hàng xóm khiến mọi nút hòa trộn giống hệt nhau", size=20, color=SAT_MUTED, max_w=7.8).move_to([0, 4.88, 0])

        tri_a = np.array([-1.85, -0.35, 0.0])
        tri_b = np.array([1.85, -0.35, 0.0])
        tri_c = np.array([0.0, 2.55, 0.0])
        tri_edges = VGroup(
            Line(tri_a, tri_b, color=SAT_TEAL, stroke_width=4.5),
            Line(tri_b, tri_c, color=SAT_TEAL, stroke_width=4.5),
            Line(tri_c, tri_a, color=SAT_TEAL, stroke_width=4.5),
        )
        t_sm = ValueTracker(0.0)
        tri_nodes = always_redraw(lambda: VGroup(
            Dot(tri_a, radius=0.26, color=interpolate_color(ManimColor(SAT_ORANGE), ManimColor(SAT_MUTED), t_sm.get_value())),
            Dot(tri_b, radius=0.26, color=interpolate_color(ManimColor(SAT_TEAL), ManimColor(SAT_MUTED), t_sm.get_value())),
            Dot(tri_c, radius=0.26, color=interpolate_color(ManimColor(SAT_YELLOW), ManimColor(SAT_MUTED), t_sm.get_value())),
        ))
        lbl_tri = VGroup(
            fit_text("i", size=22, color=WHITE, max_w=0.6, weight=BOLD).next_to(tri_a, DOWN, buff=0.28),
            fit_text("j", size=22, color=WHITE, max_w=0.6, weight=BOLD).next_to(tri_b, DOWN, buff=0.28),
            fit_text("k (chung)", size=20, color=SAT_TEAL, max_w=2.0, weight=BOLD).next_to(tri_c, UP, buff=0.25),
        )
        lbl_kp = fit_text("W₁ = 1/2   ⇒   κ(i, j) = +1/2", size=24, color=SAT_TEAL, max_w=6.8, weight=BOLD).move_to([0, -2.05, 0])
        c3 = make_card("Over-smoothing (Làm mượt quá mức)", "Nhiều tam giác làm đặc trưng các nút hòa tan thành một màu giống nhau", accent=SAT_TEAL, height=1.35, stamp_text="κ = +1/2").move_to([0, -4.45, 0])

        self.play(FadeIn(h3, shift=DOWN * 0.15), FadeIn(s3), Create(tri_edges), FadeIn(lbl_tri), run_time=2.5)
        self.add(tri_nodes)
        self.play(t_sm.animate.set_value(0.55), FadeIn(lbl_kp), prog.animate.set_value(0.52), run_time=16.0, rate_func=linear)
        self.play(FadeIn(c3, shift=UP * 0.2), t_sm.animate.set_value(1.0), prog.animate.set_value(0.62), run_time=17.5, rate_func=linear)

        act3_grp = VGroup(h3, s3, tri_edges, tri_nodes, lbl_tri, lbl_kp, c3)
        self.play(FadeOut(act3_grp), run_time=1.0)

        # =====================================================================
        # ACT 4 (116s -> 150s): Bridge between 2 stars (kappa = -2/3) & Over-squashing
        # =====================================================================
        h4 = fit_text("Độ cong âm: Cổ chai thông tin", size=30, color=WHITE, max_w=7.9, font=SERIF, weight=BOLD).move_to([0, 5.45, 0])
        s4 = fit_text("Dữ liệu từ các nhánh xa bị dồn nén qua một cạnh cầu hẹp", size=20, color=SAT_MUTED, max_w=7.8).move_to([0, 4.88, 0])

        bi = np.array([-1.25, 1.05, 0.0])
        bj = np.array([1.25, 1.05, 0.0])
        a1 = np.array([-3.0, 2.25, 0.0])
        a2 = np.array([-3.0, -0.15, 0.0])
        b1 = np.array([3.0, 2.25, 0.0])
        b2 = np.array([3.0, -0.15, 0.0])

        bridge_e = Line(bi, bj, color=SAT_ORANGE, stroke_width=6.0)
        star_edges = VGroup(Line(a1, bi, color=SAT_BLUE, stroke_width=2.8), Line(a2, bi, color=SAT_BLUE, stroke_width=2.8),
                            Line(bj, b1, color=SAT_BLUE, stroke_width=2.8), Line(bj, b2, color=SAT_BLUE, stroke_width=2.8))
        star_nodes = VGroup(
            Dot(bi, radius=0.18, color=SAT_ORANGE), Dot(bj, radius=0.18, color=SAT_ORANGE),
            Dot(a1, radius=0.14, color=SAT_TEAL), Dot(a2, radius=0.14, color=SAT_TEAL),
            Dot(b1, radius=0.14, color=SAT_YELLOW), Dot(b2, radius=0.14, color=SAT_YELLOW),
        )
        star_lbls = VGroup(
            fit_text("a₁", size=18, color=SAT_TEAL, max_w=0.6).next_to(a1, LEFT, buff=0.12),
            fit_text("a₂", size=18, color=SAT_TEAL, max_w=0.6).next_to(a2, LEFT, buff=0.12),
            fit_text("b₁", size=18, color=SAT_YELLOW, max_w=0.6).next_to(b1, RIGHT, buff=0.12),
            fit_text("b₂", size=18, color=SAT_YELLOW, max_w=0.6).next_to(b2, RIGHT, buff=0.12),
        )

        t_sq = ValueTracker(0.0)
        sq_pkts = always_redraw(lambda: VGroup(
            Dot(interpolate(a1, bi, t_sq.get_value() % 1.0), radius=0.08, color=SAT_TEAL),
            Dot(interpolate(a2, bi, t_sq.get_value() % 1.0), radius=0.08, color=SAT_TEAL),
            Dot(interpolate(bi, bj, (t_sq.get_value() * 0.7) % 1.0), radius=0.11, color=SAT_ORANGE),
        ))
        lbl_kn = fit_text("W₁ = 5/3   ⇒   κ(i, j) = −2/3", size=24, color=SAT_ORANGE, max_w=6.8, weight=BOLD).move_to([0, -1.85, 0])
        c4 = make_card("Over-squashing (Nén quá mức)", "Cạnh cầu có độ cong âm sâu bóp nghẹt luồng thông tin từ xa", accent=SAT_ORANGE, height=1.35, stamp_text="κ = −2/3").move_to([0, -4.45, 0])

        self.play(FadeIn(h4, shift=DOWN * 0.15), FadeIn(s4), Create(star_edges), Create(bridge_e), FadeIn(star_nodes, star_lbls), run_time=2.5)
        self.add(sq_pkts)
        self.play(t_sq.animate.set_value(2.0), FadeIn(lbl_kn), prog.animate.set_value(0.73), run_time=15.0, rate_func=linear)
        self.play(FadeIn(c4, shift=UP * 0.2), t_sq.animate.set_value(4.0), prog.animate.set_value(0.815), run_time=15.5, rate_func=linear)

        act4_grp = VGroup(h4, s4, star_edges, bridge_e, star_nodes, star_lbls, sq_pkts, lbl_kn, c4)
        self.play(FadeOut(act4_grp), run_time=1.0)

        # =====================================================================
        # ACT 5 (151s -> 184s): Discrete Ricci Flow Rewiring (SDRF / BORF) + CTA
        # =====================================================================
        h5 = fit_text("Dòng chảy Ricci rời rạc (SDRF, BORF)", size=30, color=WHITE, max_w=7.9, font=SERIF, weight=BOLD).move_to([0, 5.45, 0])
        s5 = fit_text("Thêm cạnh tắt băng qua cổ chai để giải tỏa luồng thông tin", size=20, color=SAT_MUTED, max_w=7.8).move_to([0, 4.88, 0])

        r_edges = VGroup(
            Line(a1, bi, color=SAT_BLUE, stroke_width=2.8), Line(a2, bi, color=SAT_BLUE, stroke_width=2.8),
            Line(bi, bj, color=SAT_BLUE, stroke_width=3.2),
            Line(bj, b1, color=SAT_BLUE, stroke_width=2.8), Line(bj, b2, color=SAT_BLUE, stroke_width=2.8),
        )
        shortcut = Line(a2, b2, color=SAT_TEAL, stroke_width=5.5)
        r_nodes = VGroup(
            Dot(bi, radius=0.16, color=SAT_BLUE), Dot(bj, radius=0.16, color=SAT_BLUE),
            Dot(a1, radius=0.14, color=SAT_TEAL), Dot(a2, radius=0.18, color=SAT_TEAL),
            Dot(b1, radius=0.14, color=SAT_YELLOW), Dot(b2, radius=0.18, color=SAT_YELLOW),
        )
        lbl_sc = fit_text("Cạnh tắt mới a₂ — b₂  (κ tăng về 0!)", size=20, color=SAT_TEAL, max_w=6.5, weight=BOLD).move_to([0, -1.65, 0])

        t_rf = ValueTracker(0.0)
        flow_pkts = always_redraw(lambda: VGroup(
            Dot(interpolate(a2, b2, t_rf.get_value() % 1.0), radius=0.10, color=WHITE),
            Dot(interpolate(b2, a2, (t_rf.get_value() + 0.5) % 1.0), radius=0.10, color=SAT_YELLOW),
        ))
        cta = make_card("Từ Gauss 1827 đến AI hiện đại", "Đọc bài đọc thêm chi tiết bên dưới để tự tay tính κ(i, j)", accent=SAT_TEAL, height=1.35, stamp_text="TỰ HỌC").move_to([0, -4.45, 0])

        self.play(FadeIn(h5, shift=DOWN * 0.15), FadeIn(s5), FadeIn(r_edges, r_nodes), run_time=2.0)
        self.play(Create(shortcut), FadeIn(lbl_sc), run_time=2.5)
        self.add(flow_pkts)
        self.play(t_rf.animate.set_value(2.0), prog.animate.set_value(0.91), run_time=14.0, rate_func=linear)
        self.play(FadeIn(cta, shift=UP * 0.2), t_rf.animate.set_value(4.0), prog.animate.set_value(1.0), run_time=14.0, rate_func=linear)
        self.wait(0.5)
