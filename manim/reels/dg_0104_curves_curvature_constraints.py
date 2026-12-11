import sys
sys.path.insert(0, "manim/reels")
from manim import *
import numpy as np
from dg_reel_kit import (
    NAVY, SKY, GOLD, MINT, CORAL, VIOLET, SILVER, CYAN, PINK, TEAL,
    starfield, make_header, act_chip, formula_pill, fit_lbl, label, glow_curve, clear_stage,
)

config.background_color = NAVY


class CurvesCurvatureConstraints(Scene):
    def construct(self):
        self.add(starfield())
        self.add(make_header("HÌNH HỌC VI PHÂN · ROBOTICS", "Quỹ Đạo Ràng Buộc Độ Cong"))

        # ACT 1: Ràng buộc độ cong của xe tự hành (0 -> 37s)
        c1 = act_chip("1 · Ràng buộc độ cong κ(s) ≤ κ_max của Xe tự hành", SKY)
        p1 = formula_pill("Bán kính quay tối thiểu R_min = 1 / κ_max (giới hạn vô-lăng)", SKY)
        self.play(FadeIn(c1), FadeIn(p1), run_time=1.0)

        r_tr = ValueTracker(2.1)

        def build_turn():
            R = r_tr.get_value()
            circ = Circle(radius=R, color=SKY, stroke_width=3.0).move_to([0, -0.35, 0])
            min_circ = DashedVMobject(Circle(radius=1.05, color=CORAL, stroke_width=2.5), num_dashes=28).move_to([0, -0.35, 0])
            car = Dot([R, -0.35, 0], color=GOLD, radius=0.13)
            ok = R >= 1.05
            lbl = fit_lbl(f"R = {R:.2f}  |  R_min = 1.05  ({'An toàn' if ok else 'Vượt giới hạn!'})", 22, MINT if ok else CORAL, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(circ, min_circ, car, lbl)

        turn_mob = always_redraw(build_turn)
        self.play(FadeIn(turn_mob), run_time=1.0)
        self.play(r_tr.animate.set_value(0.85), run_time=16.0, rate_func=smooth)
        self.play(r_tr.animate.set_value(1.45), run_time=12.0, rate_func=smooth)
        self.wait(6.0)
        clear_stage(self, c1, p1, turn_mob)

        # ACT 2: Đường Dubins (37 -> 74s)
        c2 = act_chip("2 · Đường Dubins: Ghép cung tròn R_min & đoạn thẳng", MINT)
        p2 = formula_pill("Ngắn nhất với κ ≤ κ_max, nhưng độ cong nhảy bậc tại điểm nối", MINT)
        self.play(FadeIn(c2), FadeIn(p2), run_time=1.0)

        t_d = ValueTracker(0.0)
        arc1 = Arc(radius=1.1, start_angle=-PI / 2, angle=PI / 2, color=MINT, stroke_width=4.0).shift([-1.5, -0.2, 0])
        seg = Line([-0.4, -0.2, 0], [1.2, 1.0, 0], color=SKY, stroke_width=4.0)
        arc2 = Arc(radius=1.1, start_angle=PI / 2, angle=-PI / 2, color=MINT, stroke_width=4.0).shift([1.2, -0.1, 0])
        dubins_grp = VGroup(arc1, seg, arc2)

        def build_dubins_dot():
            tv = t_d.get_value()
            if tv < 0.35:
                p = arc1.point_from_proportion(tv / 0.35)
                k_txt = "κ = κ_max (cung tròn)"
            elif tv < 0.65:
                p = seg.point_from_proportion((tv - 0.35) / 0.30)
                k_txt = "κ = 0 (đoạn thẳng — nhảy bậc!)"
            else:
                p = arc2.point_from_proportion((tv - 0.65) / 0.35)
                k_txt = "κ = −κ_max (cung tròn)"
            d = Dot(p, color=GOLD, radius=0.12)
            lbl = fit_lbl(k_txt, 23, GOLD, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(d, lbl)

        dub_dot = always_redraw(build_dubins_dot)
        self.play(FadeIn(dubins_grp), FadeIn(dub_dot), run_time=1.0)
        self.play(t_d.animate.set_value(1.0), run_time=28.0, rate_func=linear)
        self.wait(6.0)
        clear_stage(self, c2, p2, dubins_grp, dub_dot)

        # ACT 3: Đường xoắn Clothoid (74 -> 111s)
        c3 = act_chip("3 · Đường xoắn Clothoid: Độ cong tăng tuyến tính κ(s) = α·s", GOLD)
        p3 = formula_pill("Đường cong mượt: vô-lăng xoay đều, không giật gia tốc ngang", GOLD)
        self.play(FadeIn(c3), FadeIn(p3), run_time=1.0)

        cl_tr = ValueTracker(0.1)

        def build_clothoid():
            smax = cl_tr.get_value() * 2.6
            ts = np.linspace(0, smax, 60)
            xs = [np.sum(np.cos(0.45 * ts[:i + 1] ** 2)) * (smax / 60) * 1.4 - 1.6 for i in range(len(ts))]
            ys = [np.sum(np.sin(0.45 * ts[:i + 1] ** 2)) * (smax / 60) * 1.4 - 0.9 for i in range(len(ts))]
            pts = [[x, y, 0.0] for x, y in zip(xs, ys)]
            c = VMobject(color=GOLD, stroke_width=4.0).set_points_smoothly(pts)
            lbl = fit_lbl(f"Chiều dài s = {smax:.2f}  ⇒  κ(s) tăng đều từ 0", 23, GOLD, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(glow_curve(c, GOLD), lbl)

        cl_mob = always_redraw(build_clothoid)
        self.play(FadeIn(cl_mob), run_time=1.0)
        self.play(cl_tr.animate.set_value(1.0), run_time=16.0, rate_func=smooth)
        self.play(cl_tr.animate.set_value(0.25), run_time=12.0, rate_func=smooth)
        self.wait(6.0)
        clear_stage(self, c3, p3, cl_mob)

        # ACT 4: Hệ Bishop vs Hệ Frenet tại điểm uốn κ = 0 (111 -> 148s)
        c4 = act_chip("4 · Hệ Bishop: Tránh lật khung tại điểm uốn κ = 0", VIOLET)
        p4 = formula_pill("Frenet bị đảo 180° khi κ = 0  |  Bishop vận chuyển mượt", VIOLET)
        self.play(FadeIn(c4), FadeIn(p4), run_time=1.0)

        b_tr = ValueTracker(-1.8)
        inflect = ParametricFunction(lambda x: np.array([x, 0.25 * (x ** 3) - 0.2, 0.0]), t_range=[-2.0, 2.0], color=VIOLET, stroke_width=3.5)

        def build_bishop():
            xv = b_tr.get_value()
            yv = 0.25 * (xv ** 3) - 0.2
            dy = 0.75 * (xv ** 2)
            T = np.array([1.0, dy, 0.0])
            T /= np.linalg.norm(T)
            # Bishop normal never flips sign at x=0
            N_bish = np.array([-T[1], T[0], 0.0])
            # Frenet normal flips sign across x=0
            N_fren = N_bish if xv >= 0 else -N_bish
            p = np.array([xv, yv, 0.0])
            aB = Arrow(p, p + 1.05 * N_bish, buff=0, color=MINT, stroke_width=4.0)
            aF = Arrow(p, p + 0.85 * N_fren, buff=0, color=CORAL, stroke_width=3.5)
            d = Dot(p, color=GOLD, radius=0.10)
            lbl = fit_lbl("Xanh: Bishop (mượt)  |  Đỏ: Frenet (lật tại x = 0)", 22, MINT, max_w=6.3).move_to([0, 2.3, 0])
            return VGroup(d, aB, aF, lbl)

        bish_mob = always_redraw(build_bishop)
        self.play(FadeIn(glow_curve(inflect, VIOLET)), FadeIn(bish_mob), run_time=1.0)
        self.play(b_tr.animate.set_value(1.8), run_time=28.0, rate_func=linear)
        self.wait(6.0)
        clear_stage(self, c4, p4, inflect, bish_mob)

        # ACT 5: Ứng dụng Robotics & Đồ họa 3D (148 -> 185s)
        c5 = act_chip("5 · Ứng dụng: Xe tự hành, Đường ray & Thị giác 3D", CORAL)
        p5 = formula_pill("Hình học vi phân biến ràng buộc vật lý thành quỹ đạo tối ưu", CORAL)
        self.play(FadeIn(c5), FadeIn(p5), run_time=1.0)

        cards = VGroup(
            RoundedRectangle(width=6.0, height=1.1, corner_radius=0.2, color=SKY, stroke_width=2.2, fill_color="#071f24", fill_opacity=0.85),
            RoundedRectangle(width=6.0, height=1.1, corner_radius=0.2, color=GOLD, stroke_width=2.2, fill_color="#071f24", fill_opacity=0.85),
            RoundedRectangle(width=6.0, height=1.1, corner_radius=0.2, color=MINT, stroke_width=2.2, fill_color="#071f24", fill_opacity=0.85),
        ).arrange(DOWN, buff=0.45).move_to([0, -0.1, 0])
        txts = VGroup(
            fit_lbl("1. Xe tự hành & UAV: Đường Dubins / Clothoid", 22, SKY, max_w=5.6).move_to(cards[0]),
            fit_lbl("2. Đường cao tốc & Đường sắt: Chuyển tiếp êm", 22, GOLD, max_w=5.6).move_to(cards[1]),
            fit_lbl("3. Đồ họa & Camera 3D: Khung Bishop không lật", 22, MINT, max_w=5.6).move_to(cards[2]),
        )
        self.play(FadeIn(cards), FadeIn(txts), run_time=1.5)
        self.wait(34.5)
