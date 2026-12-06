"""Reel covariant-derivative-polar (Bài 12, chương 6: Liên kết và đạo hàm hiệp biến).

Kỹ thuật học từ một reel tham khảo về đạo hàm hiệp biến (màn chia đôi đa tạp / không gian tham số, khung cơ sở cưỡi
theo điểm, tam giác cộng vector với số hạng hiệu chỉnh, bảng công thức dựng dần và gạch số hạng 0, mặt cầu),
dựng lại hoàn toàn bằng hoạt cảnh riêng theo phong cách bút sáng của khoá. Mọi số trên màn hình tính bằng NumPy.

    export PATH=~/teaching/.venv-manim/bin:$PATH
    manim -qh --disable_caching covariant_derivative_polar.py Part1 ... Part8   (mỗi phần một media_dir riêng)
    rồi ghép bằng make_covariant_derivative_polar.sh
Lời dẫn và mốc giây: vo_scripts_covariant_derivative_polar.py (mốc lấy từ _parts/cdp<k>_beats.json).
"""
from dg_theme import *

PL = Polar()


def fmt(x, n=2):
    s = f"{x:.{n}f}".replace("-", "−")
    return "0.00" if s in ("−0.00",) else s


def deg(th):
    return f"{np.degrees(th) % 360:.0f}°"


# ---------------------------------------------------------------- Part 1: hook + hai cách nhìn
class Part1(DGScene):
    SLUG = "cdp1"
    PAD = {"h3": 1.5}

    def construct(self):
        th = ValueTracker(-0.4)
        R0 = 2.0
        Veuc = np.array([1.25, 0.0, 0.0])          # mũi tên cố định trong mặt phẳng
        grid = PL.grid()
        pos = lambda v: PL.P(R0, v)
        dot = glow_dot(pos(th.get_value()), ACC)
        dot.add_updater(lambda m: m.move_to(pos(th.get_value())))
        trail = comet_trail(pos, th, color=ACC, length=0.7)
        vec = redraw(lambda: varrow(pos(th.get_value()), pos(th.get_value()) + Veuc * PL.U, ACC, 7))

        self.say("h1", "Mang một mũi tên đi quanh vòng tròn, không xoay nó")
        self.play(Create(grid), run_time=1.6)
        self.add(trail, vec, dot)
        self.play(th.animate.set_value(1.2), run_time=4, rate_func=linear)

        def comps():
            t = th.get_value()
            vr = np.cos(t) * 1.25
            vt = -np.sin(t) * 1.25 / R0
            return f"Vʳ = {fmt(vr)}     Vᶿ = {fmt(vt)}"
        rd = live(comps, [0, -0.25, 0], 32, ACC)
        self.say("h2", "Mũi tên không hề đổi, nhưng hai thành phần cực lại đổi")
        self.add(rd)
        self.play(th.animate.set_value(2.9), run_time=5, rate_func=linear)
        q = T("Vậy đạo hàm của nó bằng 0 hay khác 0?", 34, LIME).move_to([0, -1.2, 0])
        self.say("h3", "Câu hỏi: đạo hàm của mũi tên này là gì?")
        self.play(FadeIn(q, shift=UP * 0.2), th.animate.set_value(3.9), run_time=4, rate_func=linear)
        self.wait(0.6)
        self.clear_stage()

        # --- màn chia đôi: đa tạp | không gian tham số
        L = Polar(C=(-2.15, 3.0, 0), U=0.62, R=3.0)
        th.set_value(0.0)
        lgrid = L.grid(op=0.3)
        lpos = lambda v: L.P(R0, v)
        ld = glow_dot(lpos(0), ACC); ld.add_updater(lambda m: m.move_to(lpos(th.get_value())))
        ltr = comet_trail(lpos, th, color=ACC, length=0.7)
        lvec = redraw(lambda: varrow(lpos(th.get_value()), lpos(th.get_value()) + Veuc * L.U, ACC, 6))
        # không gian tham số: trục ngang r (0..3), trục dọc θ (0..2π)
        O = np.array([0.55, 0.9, 0.0]); sx, sy = 1.15, 0.62
        Q = lambda r, t: O + np.array([sx * r, sy * t, 0.0])
        rg = VGroup()
        for k in range(4):
            rg.add(Line(Q(k, 0), Q(k, 2 * np.pi)).set_stroke(SOFT, 1.4, 0.3))
        for j in range(5):
            rg.add(Line(Q(0, j * np.pi / 2), Q(3, j * np.pi / 2)).set_stroke(SOFT, 1.4, 0.3))
        rg.add(T("r", 24, SOFT).next_to(Q(3, 0), DOWN, 0.12), T("θ", 24, SOFT).next_to(Q(0, 2 * np.pi), LEFT, 0.12))
        div = Line([0.25, 5.8, 0], [0.25, 0.1, 0]).set_stroke(DIMC, 2, 0.6)
        h_l = T("Đa tạp (mặt phẳng)", 24, TXT).move_to([-2.15, 5.55, 0])
        h_r = T("Không gian tham số (r, θ)", 24, TXT).move_to([2.35, 5.55, 0])
        ppos = lambda v: Q(R0, v)
        pd = glow_dot(ppos(0), SOFT); pd.add_updater(lambda m: m.move_to(ppos(th.get_value())))
        ptr = comet_trail(ppos, th, color=SOFT, length=0.7)

        def pvec():
            t = th.get_value()
            vr, vt = np.cos(t) * 1.25, -np.sin(t) * 1.25 / R0
            p = ppos(t)
            return varrow(p, p + np.array([sx * vr * 0.8, sy * vt * 0.8 * 2.4, 0]), SOFT, 6)
        pv = redraw(pvec)
        self.say("h4", "Cùng một chuyển động, nhìn bằng hai cách")
        self.play(FadeIn(lgrid), FadeIn(rg), Create(div), FadeIn(h_l), FadeIn(h_r), run_time=1.2)
        self.add(ltr, lvec, ld, ptr, pv, pd)
        self.play(th.animate.set_value(2.2), run_time=5.5, rate_func=linear)
        a1 = M(f"đạo hàm thật: {c('bằng 0', MINT)}", 26).move_to([-2.15, -0.3, 0])
        a2 = M(f"đạo hàm theo lưới: {c('khác 0', ROSE)}", 26).move_to([2.35, -0.3, 0])
        self.say("h5", "Bên trái mũi tên đứng yên, bên phải nó quay")
        self.play(FadeIn(a1), th.animate.set_value(3.6), run_time=3.5, rate_func=linear)
        self.play(FadeIn(a2), th.animate.set_value(5.0), run_time=3.5, rate_func=linear)
        box = Board()
        l1 = box.line("Đạo hàm hiệp biến = đạo hàm đo trên chính hình học,", 0, 26)
        l2 = box.line("không bị đánh lừa bởi lưới toạ độ cong", 1, 26)
        l3 = box.line(f"Thủ phạm: {c('khung cơ sở', MINT)} đổi từ điểm này sang điểm khác", 2, 26)
        self.say("h6", "Thứ ta cần là đạo hàm thật: đạo hàm hiệp biến")
        self.play(FadeIn(box), FadeIn(l1), th.animate.set_value(5.8), run_time=2.5, rate_func=linear)
        self.play(FadeIn(l2), th.animate.set_value(6.6), run_time=2.5, rate_func=linear)
        self.play(FadeIn(l3), th.animate.set_value(7.6), run_time=3, rate_func=linear)
        self.wait(1.0)
        self.finish()


# ---------------------------------------------------------------- Part 2: khung cơ sở cưỡi theo điểm
class Part2(DGScene):
    SLUG = "cdp2"
    PAD = {"f2": 2.0, "f3": 1.2, "f4": 0.6}

    def construct(self):
        grid = PL.grid()
        s = ValueTracker(0.0)        # 0..1: đi ra theo tia θ0; 1..2: đi vòng trên r = r1
        th0, r0, r1 = np.radians(35), 0.6, 2.3

        def rt(v):
            if v <= 1:
                return r0 + (r1 - r0) * v, th0
            return r1, th0 + (v - 1) * np.radians(170)
        pos = lambda v: PL.P(*rt(v))
        dot = glow_dot(pos(0), ACC); dot.add_updater(lambda m: m.move_to(pos(s.get_value())))
        trail = comet_trail(pos, s, color=ACC, length=0.25)

        def frame():
            r, t = rt(s.get_value())
            p = PL.P(r, t)
            return VGroup(varrow(p, p + PL.er(t) * PL.U, MINT, 7), varrow(p, p + PL.eth(r, t) * PL.U, SOFT, 7))
        fr = redraw(frame)

        def labels():
            r, t = rt(s.get_value())
            p = PL.P(r, t)
            a = M("e<sub>r</sub>", 30, MINT).move_to(p + PL.er(t) * (PL.U + 0.35))
            b = M("e<sub>θ</sub>", 30, SOFT).move_to(p + PL.eth(r, t) * PL.U + PL.eth(1, t) * 0.32)
            return VGroup(a, b)
        lb = redraw(labels)
        self.say("f1", "Lưới cực: đường tròn r = hằng và tia θ = hằng")
        self.play(Create(grid), run_time=1.6)
        self.add(trail, fr, lb, dot)
        self.wait(1.4)
        rd = live(lambda: f"|e<sub>r</sub>| = 1      |e<sub>θ</sub>| = r = {fmt(rt(s.get_value())[0])}",
                  [0, -0.25, 0], 30, ACC, markup=True)
        self.say("f2", "e<sub>r</sub> chỉ ra ngoài, dài đúng 1")
        r_, t_ = rt(0.0)
        self.play(flash(PL.P(r_, t_) + PL.er(t_) * PL.U, MINT), run_time=1.0)
        self.wait(2.2)
        self.say("f3", "e<sub>θ</sub> chỉ theo vòng tròn, dài đúng bằng r")
        self.add(rd)
        self.wait(2.5)
        self.say("f4", "Đi ra xa tâm: e<sub>θ</sub> dài ra")
        self.play(s.animate.set_value(1.0), run_time=5, rate_func=linear)
        self.wait(0.5)
        rd2 = live(lambda: f"θ = {deg(rt(s.get_value())[1])}", [0, -0.8, 0], 28, SOFT)
        self.say("f5", "Đi vòng quanh: cả khung quay theo")
        self.add(rd2)
        self.play(s.animate.set_value(2.0), run_time=7, rate_func=linear)
        box = Board()
        l1 = box.line(f"{c('e<sub>r</sub>', MINT)} = (cos θ, sin θ)", 0, 28)
        l2 = box.line(f"{c('e<sub>θ</sub>', SOFT)} = (−r sin θ, r cos θ)", 1, 28)
        l3 = box.line("Khung cơ sở là một hàm của điểm (r, θ)", 2, 26, LIME)
        self.say("f6", "Viết ra toạ độ Descartes, hai vector cơ sở là hàm của r và θ")
        self.play(FadeIn(box), FadeIn(l1), s.animate.set_value(1.6), run_time=3, rate_func=smooth)
        self.play(FadeIn(l2), run_time=0.8)
        self.wait(2.2)
        self.say("f7", "Lưới cong, nên khung đổi từ điểm này sang điểm khác")
        self.play(FadeIn(l3), s.animate.set_value(1.0), run_time=3, rate_func=smooth)
        self.play(s.animate.set_value(0.3), run_time=3, rate_func=smooth)
        self.wait(1.0)
        self.finish()


# ---------------------------------------------------------------- Part 3: quy tắc tích, tam giác dV
class Part3(DGScene):
    SLUG = "cdp3"
    PAD = {"d4": 1.0, "d6": 1.5}

    def construct(self):
        P3 = Polar(C=(-0.9, 1.15, 0), U=1.55, R=3.0)
        grid = P3.grid(op=0.28, rays=24)
        r = 2.4
        thA = np.radians(20)
        dth = ValueTracker(np.radians(28))
        VrA, VtA = 0.95, 0.16          # thành phần tại A
        dVt_rate = 0.45                # Vᶿ tăng theo θ (Vʳ giữ nguyên)

        def comps(t):
            return VrA, VtA + dVt_rate * (t - thA)

        def vec_at(t):
            vr, vt = comps(t)
            return vr * P3.er(t) + vt * P3.eth(r, t)
        A = P3.P(r, thA)
        thB = lambda: thA + dth.get_value()
        B = lambda: P3.P(r, thB())
        # khung + V tại A
        frA = VGroup(varrow(A, A + P3.er(thA) * P3.U * 0.6, MINT, 5, op=0.8),
                     varrow(A, A + P3.eth(r, thA) * P3.U * 0.6 / r * 1.0, SOFT, 5, op=0.8))
        VA = varrow(A, A + vec_at(thA) * P3.U, ACC, 7)
        labA = T("A", 26, TXT).next_to(A, DOWN + RIGHT, 0.08)
        self.say("d1", "Đặt vector V tại điểm A, viết theo khung tại đó")
        self.play(FadeIn(grid), run_time=1.0)
        self.play(GrowArrow(VA[1]) if False else FadeIn(VA), FadeIn(frA), FadeIn(labA), run_time=1.0)
        box = Board()
        b1 = box.line(f"V = V<sup>r</sup> {c('e<sub>r</sub>', MINT)} + V<sup>θ</sup> {c('e<sub>θ</sub>', SOFT)} = V<sup>k</sup> e<sub>k</sub>", 0, 28)
        self.play(FadeIn(box), FadeIn(b1), run_time=0.9)
        self.wait(2.0)
        b1b = box.line("(chỉ số k lặp trên và dưới: lấy tổng — quy ước Einstein)", 1, 22, DIMC)
        self.play(FadeIn(b1b), run_time=0.6)
        self.wait(2.0)

        # đi tới B
        sB = ValueTracker(0.0)
        pen = lambda v: P3.P(r, thA + v * dth.get_value())
        dot = glow_dot(A, ACC); dot.add_updater(lambda m: m.move_to(pen(sB.get_value())))
        tr = comet_trail(pen, sB, color=ACC, length=0.3)

        def moving():
            t = thA + sB.get_value() * dth.get_value()
            p = P3.P(r, t)
            return VGroup(varrow(p, p + P3.er(t) * P3.U * 0.6, MINT, 5, op=0.8),
                          varrow(p, p + P3.eth(r, t) * P3.U * 0.6 / r, SOFT, 5, op=0.8),
                          varrow(p, p + vec_at(t) * P3.U, ACC, 7))
        mv = redraw(moving)
        self.say("d2", "Dời sang B: chính V đổi, và khung bên dưới cũng đổi")
        self.add(tr, mv, dot)
        self.play(sB.animate.set_value(1.0), run_time=4, rate_func=smooth)
        labB = always_redraw(lambda: T("B", 26, TXT).next_to(B(), UP + RIGHT, 0.06))
        self.add(labB)
        self.wait(1.5)
        mv.clear_updaters()
        self.remove(tr)

        # tam giác: copy V_A tại B, dV, tách hai cạnh
        def tri():
            tB = thB(); pB = B()
            vA, vB = vec_at(thA), vec_at(tB)
            vrB, vtB = comps(tB)
            leg1 = (vtB - VtA) * P3.eth(r, thA)                       # dVᵏ eₖ (khung tại A)
            leg2 = VrA * (P3.er(tB) - P3.er(thA)) + vtB * (P3.eth(r, tB) - P3.eth(r, thA))   # Vᵏ deₖ
            tipA = pB + vA * P3.U
            g = VGroup(
                varrow(pB, tipA, ACC, 5, op=0.45),
                varrow(pB, pB + vB * P3.U, ACC, 7),
                varrow(tipA, pB + vB * P3.U, LIME, 5),
            )
            g2 = VGroup(varrow(tipA, tipA + leg1 * P3.U, SOFT, 5),
                        varrow(tipA + leg1 * P3.U, tipA + (leg1 + leg2) * P3.U, ROSE, 5))
            return g, g2
        self.say("d3", "Đặt bản sao của V tại A về B, hiệu là dV")
        tA = VGroup(*tri()[0])
        self.remove(mv)
        self.play(FadeIn(tA), run_time=1.2)
        self.wait(2.5)
        self.say("d4", "Tách dV làm hai cạnh của một tam giác")
        legs = tri()[1]
        self.play(Create(legs[0]), run_time=1.2)
        b2 = box.line(f"dV = {c('dV<sup>k</sup> e<sub>k</sub>', SOFT)} + {c('V<sup>k</sup> de<sub>k</sub>', ROSE)}", 1, 30)
        self.play(FadeOut(b1b), FadeIn(b2), run_time=0.8)
        self.wait(1.5)
        self.play(Create(legs[1]), run_time=1.2)
        self.wait(1.5)
        n1 = box.line(f"{c('thành phần đổi', SOFT)}            {c('lưới đổi hướng: số hạng hiệu chỉnh', ROSE)}", 2, 22)
        self.say("d5", "Cạnh xanh: thành phần đổi. Cạnh hồng: do khung đổi")
        self.play(FadeIn(n1), run_time=0.8)
        ring = Ellipse(width=b2[-5:].width + 0.5, height=0.75).move_to(b2[-5:]).set_stroke(ROSE, 3)
        self.play(Create(ring), flash(legs[1].get_center(), ROSE), run_time=1.0)
        self.wait(2.5)
        # thu nhỏ dθ: hình dạng ổn định, chia cho dθ ra giới hạn
        self.remove(tA, legs)
        live_tri = redraw(lambda: VGroup(*tri()[0], *tri()[1]))
        self.add(live_tri)

        def ratio():
            d = dth.get_value()
            tB = thB(); vrB, vtB = comps(tB)
            leg2 = VrA * (P3.er(tB) - P3.er(thA)) + vtB * (P3.eth(r, tB) - P3.eth(r, thA))
            return f"dθ = {np.degrees(d):.1f}°     |hồng| / dθ = {fmt(np.linalg.norm(leg2) / d)}"
        rr = live(ratio, [0, -0.25, 0], 28, ACC)
        lim = 0.55 + 0.10 * 2.4  # không dùng; giới hạn tính dưới đây
        g_lim = np.linalg.norm(VrA * P3.eth(1, thA) + VtA * (-r) * P3.er(thA))
        self.say("d6", "Thu nhỏ bước đi: tam giác co lại nhưng giữ dáng")
        self.add(rr)
        self.play(dth.animate.set_value(np.radians(3)), run_time=7, rate_func=smooth)
        b3 = box.line(f"chia cho dθ, cho dθ → 0: hồng/dθ → {fmt(g_lim)}", 3, 24, LIME)
        self.say("d7", "Chia cho bước đi rồi lấy giới hạn: ra đạo hàm")
        self.play(FadeIn(b3), run_time=0.8)
        self.wait(3.0)
        live_tri.clear_updaters()
        self.finish()


# ---------------------------------------------------------------- Part 4: Christoffel
class Part4(DGScene):
    SLUG = "cdp4"
    PAD = {"g7": 0.5, "g9": 2.0}

    def construct(self):
        P4 = Polar(C=(-1.6, 1.4, 0), U=1.25, R=3.0)
        grid = P4.grid(op=0.28, rays=24)
        r, th = 2.2, np.radians(35)
        A = P4.P(r, th)
        self.say("g1", "Khung đổi bao nhiêu khi dời một chút? Đo từng hướng")
        self.play(FadeIn(grid), run_time=1.0)
        frA = VGroup(varrow(A, A + P4.er(th) * P4.U, MINT, 6), varrow(A, A + P4.eth(r, th) * P4.U * 0.5, SOFT, 6))
        self.play(FadeIn(frA), FadeIn(glow_dot(A, ACC)), run_time=0.8)
        nt = M("(e<sub>θ</sub> vẽ ½ độ dài)", 20, DIMC).move_to([2.3, 5.6, 0])
        self.add(nt)
        self.wait(1.5)
        box = Board()
        b0 = box.line(f"∂e<sub>j</sub>/∂x<sup>i</sup> = {c('Γ<sup>k</sup><sub>ij</sub>', ROSE)} e<sub>k</sub>", 0, 30)
        b0n = box.line("Γ: thành phần k của độ biến thiên của e<sub>j</sub> theo hướng i", 1, 22, DIMC)
        self.play(FadeIn(box), FadeIn(b0), FadeIn(b0n), run_time=0.9)
        self.wait(2.0)
        d = ValueTracker(0.0)
        scale_th = {"er": 1.0, "eth": 0.5}

        def demo(kind, direction, color_lbl, text, key, readfn):
            d.set_value(0.0)

            def pt():
                v = d.get_value()
                if direction == "th":
                    return r, th + v * np.radians(40)
                return r + v * 0.7, th
            def draw():
                rr, tt = pt()
                p = P4.P(rr, tt)
                if kind == "er":
                    e0, e1, sc = P4.er(th), P4.er(tt), 1.0
                else:
                    e0, e1, sc = P4.eth(r, th), P4.eth(rr, tt), 0.5
                col = MINT if kind == "er" else SOFT
                g = VGroup(glow_dot(p, ACC),
                           varrow(p, p + e0 * P4.U * sc, col, 5, op=0.4),
                           varrow(p, p + e1 * P4.U * sc, col, 6))
                diff = (e1 - e0) * P4.U * sc
                if np.linalg.norm(diff) > 0.02:
                    g.add(varrow(p + e0 * P4.U * sc, p + e1 * P4.U * sc, ROSE, 5))
                return g
            self.say(key, text)
            m = redraw(draw)
            self.add(m)
            rd = live(readfn(pt), [0, -0.2, 0], 28, ROSE, markup=True)
            self.add(rd)
            self.play(d.animate.set_value(1.0), run_time=3.5, rate_func=smooth)
            self.wait(2.2)
            m.clear_updaters(); rd.clear_updaters()
            self.play(FadeOut(m), FadeOut(rd), run_time=0.5)

        demo("er", "th", MINT, "Dời theo θ: e<sub>r</sub> quay, phần đổi chỉ theo e<sub>θ</sub>", "g2",
             lambda pt: (lambda: f"de<sub>r</sub>/dθ = (1/r) e<sub>θ</sub>"))
        demo("eth", "th", SOFT, "Dời theo θ: e<sub>θ</sub> quay vào trong, về phía tâm", "g3",
             lambda pt: (lambda: f"de<sub>θ</sub>/dθ = −r e<sub>r</sub>"))
        demo("er", "r", MINT, "Dời theo r: e<sub>r</sub> giữ nguyên", "g4",
             lambda pt: (lambda: f"de<sub>r</sub>/dr = 0"))
        demo("eth", "r", SOFT, "Dời theo r: e<sub>θ</sub> chỉ dài ra", "g5",
             lambda pt: (lambda: f"de<sub>θ</sub>/dr = (1/r) e<sub>θ</sub>"))
        # bảng 8 hệ số
        self.play(FadeOut(b0n), run_time=0.4)
        names = [("r", "rr"), ("r", "rθ"), ("r", "θr"), ("r", "θθ"), ("θ", "rr"), ("θ", "rθ"), ("θ", "θr"), ("θ", "θθ")]
        vals = ["0", "0", "0", "−r", "0", "1/r", "1/r", "0"]
        cells = VGroup()
        for i, ((k, ij), v) in enumerate(zip(names, vals)):
            m = M(f"Γ<sup>{k}</sup><sub>{ij}</sub> = {v}", 24, TXT)
            m.move_to([-3.05 + 2.03 * (i % 4), Board.ROWS[1 + i // 4] - 0.05, 0])
            cells.add(m)
        self.say("g6", "Toạ độ cực có 8 hệ số Christoffel")
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.1) for x in cells], lag_ratio=0.15), run_time=2.0)
        self.wait(1.5)
        zeros = [i for i, v in enumerate(vals) if v == "0"]
        self.say("g7", "Năm hệ số bằng 0, gạch đi")
        st = VGroup(*[strike(cells[i]) for i in zeros])
        self.play(LaggedStart(*[Create(x) for x in st], lag_ratio=0.2), run_time=1.6)
        self.play(*[cells[i].animate.set_opacity(0.25) for i in zeros], st.animate.set_opacity(0.3), run_time=0.6)
        self.say("g8", "Còn ba: Γ<sup>r</sup><sub>θθ</sub> = −r và Γ<sup>θ</sup><sub>rθ</sub> = Γ<sup>θ</sup><sub>θr</sub> = 1/r")
        for i in (3, 5, 6):
            self.play(cells[i].animate.set_color(ROSE).scale(1.12), run_time=0.5)
        self.wait(2.5)
        note = T("Γ là \"biển chỉ đường\": cho biết lưới cong ra sao tại mỗi điểm", 24, LIME).move_to([0, -0.25, 0])
        self.say("g9", "Γ cho biết lưới toạ độ cong thế nào tại từng điểm")
        self.play(FadeIn(note), run_time=0.8)
        self.wait(3.0)
        self.finish()


# ---------------------------------------------------------------- Part 5: công thức + ví dụ V = θ e_θ
class Part5(DGScene):
    SLUG = "cdp5"
    PAD = {"e7": 2.3, "e8": 0.6}

    def construct(self):
        box = Board()
        self.say("e1", "Ghép lại: de<sub>j</sub> = Γ<sup>k</sup><sub>ij</sub> dx<sup>i</sup> e<sub>k</sub>")
        self.play(FadeIn(box), run_time=0.6)
        l1 = box.line(f"dV = dV<sup>k</sup> e<sub>k</sub> + V<sup>j</sup> de<sub>j</sub>", 0, 28)
        l2 = box.line(f"de<sub>j</sub> = {c('Γ<sup>k</sup><sub>ij</sub>', ROSE)} dx<sup>i</sup> e<sub>k</sub>", 1, 28)
        l3 = box.line(f"DV/dλ = ( dV<sup>k</sup>/dλ + {c('Γ<sup>k</sup><sub>ij</sub> V<sup>j</sup> dx<sup>i</sup>/dλ', ROSE)} ) e<sub>k</sub>", 2, 30, ACC)
        self.play(FadeIn(l1), run_time=0.7)
        self.wait(1.5)
        self.play(FadeIn(l2), run_time=0.7)
        self.wait(2.5)
        self.say("e2", "Chia cho dλ: công thức đạo hàm hiệp biến")
        self.play(FadeIn(l3, shift=UP * 0.1), run_time=0.9)
        fr = SurroundingRectangle(l3, color=ACC, buff=0.12, corner_radius=0.1)
        self.play(Create(fr), run_time=0.8)
        self.wait(3.0)
        # ghim thẻ công thức lên góc
        card = VGroup(l3.copy(), fr.copy())
        self.play(card.animate.scale(0.62).move_to([0, 5.6, 0]), FadeOut(l1), FadeOut(l2), FadeOut(l3), FadeOut(fr), run_time=1.0)

        P5 = Polar(C=(0, 2.3, 0), U=0.68, R=3.0)
        grid = P5.grid(op=0.26)
        R0 = 2.0
        th = ValueTracker(0.0)
        pos = lambda v: P5.P(R0, v)
        V = lambda v: v * P5.eth(R0, v)
        dot = glow_dot(pos(0), ACC); dot.add_updater(lambda m: m.move_to(pos(th.get_value())))
        trail = comet_trail(pos, th, color=ACC, length=0.6)
        lit = redraw(lambda: VMobject().set_points_as_corners([pos(x) for x in np.linspace(0, max(th.get_value(), 1e-3), 40)]).set_stroke(ACC, 2.5, 0.7))
        vec = redraw(lambda: varrow(pos(th.get_value()), pos(th.get_value()) + V(th.get_value()) * P5.U * 0.5, ACC, 7))
        self.say("e3", "Ví dụ: V = θ e<sub>θ</sub>, đi trên vòng r = 2, tham số là θ")
        self.play(FadeIn(grid), run_time=0.8)
        b1 = box.line(f"V<sup>r</sup> = 0,  V<sup>θ</sup> = θ,   đường đi r = 2,   λ = θ", 0, 26)
        self.play(FadeIn(b1), run_time=0.6)
        self.add(lit, trail, vec, dot)
        self.play(th.animate.set_value(1.0), run_time=4.5, rate_func=linear)
        nt = T("(vẽ ½ độ dài)", 20, DIMC).move_to([3.1, 0.15, 0])
        self.add(nt)
        self.say("e4", "Mũi tên luôn tiếp xúc vòng tròn và dài dần")
        self.play(th.animate.set_value(1.6), run_time=3, rate_func=linear)
        b2 = box.line(f"Trong lưới: dV/dθ = (0, 1) = {c('e<sub>θ</sub>', SOFT)}", 1, 26)
        self.say("e5", "Nhìn trong lưới: đạo hàm chỉ là (0, 1), tức e<sub>θ</sub>")
        self.play(FadeIn(b2), th.animate.set_value(1.0), run_time=2.5, rate_func=smooth)
        self.wait(2.0)
        b3 = box.line(f"8 số hạng Γ:  V<sup>r</sup> = 0 ⇒ bỏ j = r;   dr/dθ = 0 ⇒ bỏ i = r", 2, 22)
        self.say("e6", "Số hạng Γ: V<sup>r</sup> = 0 và dr/dθ = 0 loại gần hết")
        self.play(FadeIn(b3), run_time=0.7)
        self.wait(3.0)
        b4 = box.line(f"còn {c('Γ<sup>r</sup><sub>θθ</sub> V<sup>θ</sup> = (−r)·θ', ROSE)}   ⇒   DV/dθ = e<sub>θ</sub> − rθ e<sub>r</sub>", 3, 26, ACC)
        self.say("e7", "Chỉ còn Γ<sup>r</sup><sub>θθ</sub> nhân θ: DV/dθ = e<sub>θ</sub> − rθ e<sub>r</sub>")
        self.play(FadeIn(b4), run_time=0.8)
        self.wait(3.0)

        def deriv():
            t = th.get_value(); p = pos(t)
            a = P5.eth(R0, t) * P5.U * 0.5
            b = -R0 * t * P5.er(t) * P5.U * 0.5
            return VGroup(varrow(p, p + a, SOFT, 6), varrow(p + a, p + a + b, ROSE, 6), varrow(p, p + a + b, LIME, 4, op=0.9))
        dv = redraw(deriv)
        self.say("e8", "Trên hình: ngoài e<sub>θ</sub> còn một phần hướng vào tâm")
        self.play(FadeOut(nt), run_time=0.3)
        self.add(dv)
        rd = live(lambda: f"θ = {fmt(th.get_value())}:   DV/dθ = e<sub>θ</sub> − {fmt(R0 * th.get_value())} e<sub>r</sub>", [0, 0.12, 0], 26, ACC, markup=True)
        self.add(rd)
        self.play(th.animate.set_value(1.6), run_time=5, rate_func=linear)

        def check():
            t = th.get_value()
            h = 1e-4
            Ve = lambda x: x * R0 * np.array([-np.sin(x), np.cos(x)])
            fd = (Ve(t + h) - Ve(t - h)) / (2 * h)
            fo = R0 * np.array([-np.sin(t), np.cos(t)]) - R0 * t * np.array([np.cos(t), np.sin(t)])
            return f"đạo hàm số (Descartes) = ({fmt(fd[0])}; {fmt(fd[1])})   công thức = ({fmt(fo[0])}; {fmt(fo[1])})"
        ck = live(check, [0, -0.3, 0], 21, MINT)
        self.say("e9", "Kiểm tra bằng đạo hàm số trong toạ độ Descartes: khớp")
        self.add(ck)
        self.play(th.animate.set_value(2.6), run_time=6, rate_func=linear)
        self.wait(1.0)
        self.say("e10", "Phần −rθ e<sub>r</sub> chính là độ cong của đường θ")
        self.play(th.animate.set_value(3.2), run_time=4, rate_func=linear)
        self.wait(1.0)
        self.finish()


# ---------------------------------------------------------------- Part 6: vận chuyển song song + đường thẳng
class Part6(DGScene):
    SLUG = "cdp6"
    PAD = {"p6": 1.5}

    def construct(self):
        P6 = Polar(C=(0, 3.15, 0), U=0.85, R=3.0)
        grid = P6.grid(op=0.26)
        R0 = 2.0
        th = ValueTracker(0.0)
        Ve = np.array([1.1, 0.0, 0.0])
        pos = lambda v: P6.P(R0, v)
        dot = glow_dot(pos(0), ACC); dot.add_updater(lambda m: m.move_to(pos(th.get_value())))
        trail = comet_trail(pos, th, color=ACC, length=0.7)
        vec = redraw(lambda: varrow(pos(th.get_value()), pos(th.get_value()) + Ve * P6.U, ACC, 7))
        self.say("p1", "Quay lại mũi tên không xoay lúc đầu")
        self.play(FadeIn(grid), run_time=0.8)
        self.add(trail, vec, dot)
        self.play(th.animate.set_value(1.0), run_time=3.5, rate_func=linear)
        # thanh số: hai phần của từng thành phần
        box = Board()
        self.play(FadeIn(box), run_time=0.5)
        a = 1.1
        X0, W = -1.0, 1.25

        def bars():
            t = th.get_value()
            Vr, Vt = a * np.cos(t), -a * np.sin(t) / R0
            dVr, dVt = -a * np.sin(t), -a * np.cos(t) / R0
            cr = -R0 * Vt            # Γʳ_θθ Vᶿ
            ct = Vr / R0             # Γᶿ_θr Vʳ
            g = VGroup()
            for row, (d, cc, nm) in enumerate([(dVr, cr, "r"), (dVt, ct, "θ")]):
                y = Board.ROWS[row] - 0.1
                g.add(Line([X0, y + 0.22, 0], [X0, y - 0.22, 0]).set_stroke(TXT, 2, 0.6))
                g.add(Rectangle(width=max(abs(d) * W, 1e-3), height=0.16).set_fill(SOFT, 0.9).set_stroke(width=0)
                      .move_to([X0 + d * W / 2, y + 0.1, 0]))
                g.add(Rectangle(width=max(abs(cc) * W, 1e-3), height=0.16).set_fill(ROSE, 0.9).set_stroke(width=0)
                      .move_to([X0 + cc * W / 2, y - 0.1, 0]))
                g.add(glow_dot([X0 + (d + cc) * W, y, 0], ACC, radius=0.03, halo=0.12))
            return g
        lab = VGroup(M(f"thành phần r: {c('dV<sup>r</sup>/dθ', SOFT)} + {c('Γ<sup>r</sup><sub>θθ</sub>V<sup>θ</sup>', ROSE)}", 26).move_to([-3.95, Board.ROWS[0] - 0.1, 0], aligned_edge=LEFT).shift(RIGHT * 0),
                     M(f"thành phần θ: {c('dV<sup>θ</sup>/dθ', SOFT)} + {c('Γ<sup>θ</sup><sub>θr</sub>V<sup>r</sup>', ROSE)}", 26).move_to([-3.95, Board.ROWS[1] - 0.1, 0], aligned_edge=LEFT))
        for m in lab:
            m.scale_to_fit_width(min(m.width, 3.6))
        lab[0].move_to([-3.95, Board.ROWS[0] - 0.1, 0], aligned_edge=LEFT); lab[1].move_to([-3.95, Board.ROWS[1] - 0.1, 0], aligned_edge=LEFT)
        X0, W = 1.75, 1.0
        br = redraw(bars)
        self.say("p2", "Mỗi thành phần có hai phần: phần đổi số và phần Γ")
        self.play(FadeIn(lab), run_time=0.6)
        self.add(br)
        self.play(th.animate.set_value(2.4), run_time=5, rate_func=linear)
        sm = box.line(f"tổng (chấm vàng) luôn = 0  ⇒  {c('DV/dθ = 0', ACC)}", 2, 24)
        self.say("p3", "Hai phần luôn triệt tiêu: chấm vàng đứng yên ở 0")
        self.play(FadeIn(sm), th.animate.set_value(3.8), run_time=4.5, rate_func=linear)
        self.play(th.animate.set_value(5.2), run_time=4, rate_func=linear)
        dn = box.line("DV/dλ = 0 dọc đường: V được vận chuyển song song", 3, 24, LIME)
        self.say("p4", "Đạo hàm hiệp biến bằng 0: vận chuyển song song")
        self.play(FadeIn(dn), th.animate.set_value(2 * np.pi), run_time=3.5, rate_func=linear)
        self.play(flash(pos(2 * np.pi), ACC), run_time=0.9)
        self.wait(1.0)
        br.clear_updaters()
        self.clear_stage()

        # đường thẳng = vận tốc tự vận chuyển song song
        grid2 = P6.grid(op=0.26)
        s = ValueTracker(-2.6)
        lp = lambda v: P6.E(1.0, v)
        dot2 = glow_dot(lp(-2.6), ACC); dot2.add_updater(lambda m: m.move_to(lp(s.get_value())))
        tr2 = comet_trail(lp, s, color=ACC, length=0.8)
        vel = redraw(lambda: varrow(lp(s.get_value()), lp(s.get_value()) + np.array([0, 0.9, 0]), LIME, 6))
        frm = redraw(lambda: VGroup(
            varrow(lp(s.get_value()), lp(s.get_value()) + P6.er(np.arctan2(s.get_value(), 1.0)) * P6.U * 0.8, MINT, 4, op=0.8)))
        self.say("p5", "Đường thẳng: vận tốc tự vận chuyển song song dọc chính nó")
        self.play(FadeIn(grid2), run_time=0.7)
        self.add(tr2, frm, vel, dot2)
        box2 = Board()
        q1 = box2.line(f"∇<sub>γ′</sub> γ′ = 0   ⇔   ẍ<sup>k</sup> + Γ<sup>k</sup><sub>ij</sub> ẋ<sup>i</sup> ẋ<sup>j</sup> = 0", 0, 28, ACC)
        self.play(FadeIn(box2), FadeIn(q1), s.animate.set_value(-1.2), run_time=3.5, rate_func=linear)
        q2 = box2.line(f"toạ độ cực:  r̈ {c('− r θ̇²', ROSE)} = 0", 1, 26)

        def lr():
            t = s.get_value()
            rdd = (1 + t * t) ** -1.5
            rtd = np.sqrt(1 + t * t) * (1 / (1 + t * t)) ** 2
            return f"trên đường x = 1:   r̈ = {fmt(rdd, 3)}     r θ̇² = {fmt(rtd, 3)}"
        self.say("p6", "Trong toạ độ cực, r vẫn tăng tốc dù không có lực")
        self.play(FadeIn(q2), run_time=0.6)
        rl = live(lr, [0, Board.ROWS[2], 0], 24, MINT)
        self.add(rl)
        self.play(s.animate.set_value(0.6), run_time=5, rate_func=linear)
        q3 = box2.line("−rθ̇² là \"lực ly tâm\" giả, sinh ra từ lưới cong", 3, 24, LIME)
        self.say("p7", "Số hạng Γ ở đây chính là lực ly tâm giả")
        self.play(FadeIn(q3), s.animate.set_value(2.6), run_time=5, rate_func=linear)
        self.wait(1.0)
        self.finish()


# ---------------------------------------------------------------- Part 7: mặt cầu
class Part7(DGScene):
    SLUG = "cdp7"

    def construct(self):
        az = ValueTracker(np.radians(-160))
        el = ValueTracker(np.radians(18))
        Rs, C = 2.55, np.array([0, 2.65, 0])
        s = ValueTracker(0.0)

        def rot(p):
            a, e = az.get_value(), el.get_value()
            x, y, z = p
            x1 = x * np.cos(a) - y * np.sin(a)
            y1 = x * np.sin(a) + y * np.cos(a)
            depth = -y1 * np.cos(e) + z * np.sin(e)
            return np.array([x1, y1 * np.sin(e) + z * np.cos(e)]), depth

        def pr(p):
            v, _ = rot(p)
            return C + Rs * np.array([v[0], v[1], 0.0])

        def curve_runs(pts, col, w, op_front, op_back):
            g = VGroup()
            P = [pr(p) for p in pts]
            D = [rot(p)[1] for p in pts]
            run, front = [P[0]], D[0] >= 0
            for k in range(1, len(P)):
                f = D[k] >= 0
                run.append(P[k])
                if f != front or k == len(P) - 1:
                    if len(run) >= 2:
                        g.add(VMobject().set_points_as_corners(run).set_stroke(col, w if front else w * 0.7,
                                                                                op_front if front else op_back))
                    run, front = [P[k]], f
            return g

        def sphere():
            g = VGroup(Circle(radius=Rs).move_to(C).set_stroke(SOFT, 2.2, 0.55).set_fill("#0b1640", 0.35))
            for lat in np.radians([-60, -30, 0, 30, 60]):
                ts = np.linspace(0, 2 * np.pi, 73)
                pts = [np.array([np.cos(lat) * np.cos(t), np.cos(lat) * np.sin(t), np.sin(lat)]) for t in ts]
                g.add(curve_runs(pts, SOFT, 1.6, 0.42, 0.08))
            for lon in np.radians(np.arange(0, 180, 30)):
                ts = np.linspace(0, 2 * np.pi, 73)
                pts = [np.array([np.cos(t) * np.cos(lon), np.cos(t) * np.sin(lon), np.sin(t)]) for t in ts]
                g.add(curve_runs(pts, SOFT, 1.6, 0.42, 0.08))
            return g

        def state(v):
            if v <= 1:
                cth = v * np.pi / 2
                return np.array([np.sin(cth), 0, np.cos(cth)]), np.array([np.cos(cth), 0, -np.sin(cth)])
            if v <= 2:
                lam = (v - 1) * np.pi / 2
                return np.array([np.cos(lam), np.sin(lam), 0]), np.array([0, 0, -1.0])
            cth = (3 - v) * np.pi / 2
            return np.array([0, np.sin(cth), np.cos(cth)]), np.array([0, np.cos(cth), -np.sin(cth)])

        def path_lit():
            v = s.get_value()
            if v < 1e-3:
                return VGroup()
            pts = [state(x)[0] for x in np.linspace(0, v, max(2, int(v * 60)))]
            return curve_runs(pts, ACC, 3.2, 0.95, 0.3)

        def vec():
            p, w = state(s.get_value())
            g = VGroup(varrow(pr(p), pr(p + 0.42 * w), ACC, 7), glow_dot(pr(p), ACC))
            return g

        sph = redraw(sphere)
        lit = redraw(path_lit)
        vv = redraw(vec)
        self.say("s1", "Giờ lên mặt cầu, nơi độ cong là thật")
        self.add(sph)
        self.play(az.animate.set_value(np.radians(-150)), run_time=2.5, rate_func=smooth)
        self.add(lit, vv)
        ghost = redraw(lambda: varrow(pr(np.array([0, 0, 1.0])), pr(np.array([0.42, 0, 1.0])), ACC, 5, op=0.35)
                       if s.get_value() > 0.05 else VGroup())
        self.add(ghost)
        self.wait(1.5)
        self.say("s2", "Từ Bắc Cực, đi thẳng xuống Xích đạo, mũi tên chỉ theo đường đi")
        self.play(s.animate.set_value(1.0), az.animate.set_value(np.radians(-140)), run_time=6, rate_func=linear)
        self.say("s3", "Dọc Xích đạo một phần tư vòng, mũi tên vẫn chỉ về phía Nam")
        self.play(s.animate.set_value(2.0), az.animate.set_value(np.radians(-125)), el.animate.set_value(np.radians(26)),
                  run_time=6, rate_func=linear)
        self.say("s4", "Đi thẳng về Bắc Cực, không xoay mũi tên lần nào")
        self.play(s.animate.set_value(3.0), az.animate.set_value(np.radians(-120)), el.animate.set_value(np.radians(40)),
                  run_time=6, rate_func=linear)
        arc = redraw(lambda: VMobject().set_points_as_corners(
            [pr(np.array([0.3 * np.cos(t), 0.3 * np.sin(t), 1.0])) for t in np.linspace(0, np.pi / 2, 30)]).set_stroke(ROSE, 4))
        self.add(arc)
        self.play(flash(pr(np.array([0, 0, 1.0])), ROSE), run_time=0.9)
        box = Board()
        l1 = box.line(f"Về chỗ cũ, mũi tên đã quay {c('90°', ROSE)}", 0, 30)
        self.say("s5", "Về đúng chỗ cũ, mũi tên đã quay 90 độ")
        self.play(FadeIn(box), FadeIn(l1), az.animate.set_value(np.radians(-110)), run_time=3, rate_func=smooth)
        self.wait(1.5)
        l2 = box.line(f"góc quay = diện tích tam giác / R² = (4πR²/8) / R² = π/2", 1, 24)
        self.say("s6", "Góc quay bằng diện tích tam giác chia R bình phương: đúng π/2")
        self.play(FadeIn(l2), az.animate.set_value(np.radians(-100)), run_time=3.5, rate_func=smooth)
        self.wait(2.0)
        l3 = box.line("Trên mặt phẳng, đi vòng kín thì mũi tên không quay", 2, 24, DIMC)
        l4 = box.line("Độ lệch khi đi vòng kín = dấu hiệu của độ cong", 3, 26, LIME)
        self.say("s7", "Trên mặt phẳng thì không quay. Độ lệch này chính là độ cong")
        self.play(FadeIn(l3), az.animate.set_value(np.radians(-90)), run_time=3, rate_func=smooth)
        self.play(FadeIn(l4), az.animate.set_value(np.radians(-80)), el.animate.set_value(np.radians(30)), run_time=3.5, rate_func=smooth)
        self.wait(1.5)
        for m in (sph, lit, vv, ghost, arc):
            m.clear_updaters()
        self.finish()


# ---------------------------------------------------------------- Part 8: tóm tắt + câu đố
class Part8(DGScene):
    SLUG = "cdp8"
    PAD = {"z2": 1.2}

    def construct(self):
        az = ValueTracker(np.radians(-120))
        el = ValueTracker(np.radians(28))
        Rs, C = 1.75, np.array([0, 3.55, 0])
        u = ValueTracker(0.0)
        lat = np.radians(60)

        def pr(p):
            a, e = az.get_value(), el.get_value()
            x, y, z = p
            x1 = x * np.cos(a) - y * np.sin(a); y1 = x * np.sin(a) + y * np.cos(a)
            return C + Rs * np.array([x1, y1 * np.sin(e) + z * np.cos(e), 0.0]), -y1 * np.cos(e) + z * np.sin(e)

        def sphere():
            g = VGroup(Circle(radius=Rs).move_to(C).set_stroke(SOFT, 2, 0.5).set_fill("#0b1640", 0.35))
            for la in np.radians([-60, -30, 0, 30, 60]):
                for k in range(72):
                    t0, t1 = 2 * np.pi * k / 72, 2 * np.pi * (k + 1) / 72
                    p0 = np.array([np.cos(la) * np.cos(t0), np.cos(la) * np.sin(t0), np.sin(la)])
                    p1 = np.array([np.cos(la) * np.cos(t1), np.cos(la) * np.sin(t1), np.sin(la)])
                    (a, d0), (b, d1) = pr(p0), pr(p1)
                    front = d0 + d1 >= 0
                    is_loop = abs(la - lat) < 1e-6
                    col = ACC if is_loop else SOFT
                    g.add(Line(a, b).set_stroke(col, 3 if is_loop else 1.5, (0.9 if is_loop else 0.4) if front else 0.08))
            return g
        sph = redraw(sphere)
        pos = lambda v: pr(np.array([np.cos(lat) * np.cos(v), np.cos(lat) * np.sin(v), np.sin(lat)]))[0]
        dot = glow_dot(pos(0), ACC); dot.add_updater(lambda m: m.move_to(pos(u.get_value())))
        tr = comet_trail(pos, u, color=ACC, length=0.9)
        self.say("z1", "Tóm lại")
        box = Board()
        l1 = box.line(f"DV/dλ = ( dV<sup>k</sup>/dλ + {c('Γ<sup>k</sup><sub>ij</sub> V<sup>j</sup> dx<sup>i</sup>/dλ', ROSE)} ) e<sub>k</sub>", 0, 28, ACC)
        l2 = box.line(f"{c('Γ', ROSE)}: lưới toạ độ cong bao nhiêu;   cực: Γ<sup>r</sup><sub>θθ</sub> = −r,  Γ<sup>θ</sup><sub>rθ</sub> = 1/r", 1, 22)
        l3 = box.line("DV/dλ = 0: vận chuyển song song;   ∇γ′ γ′ = 0: đường trắc địa", 2, 22)
        self.play(FadeIn(box), FadeIn(l1), run_time=0.8)
        self.wait(2.0)
        self.say("z2", "Γ đo độ cong của lưới; DV = 0 là vận chuyển song song")
        self.play(FadeIn(l2), run_time=0.6)
        self.wait(1.5)
        self.play(FadeIn(l3), run_time=0.6)
        self.wait(2.5)
        self.say("z3", "Câu đố: đi một vòng quanh vĩ tuyến 60° Bắc")
        self.add(sph, tr, dot)
        self.play(u.animate.set_value(2 * np.pi), az.animate.set_value(np.radians(-90)), run_time=6, rate_func=linear)
        q = T("Mũi tên lệch bao nhiêu độ? Gợi ý: diện tích chỏm cầu", 26, LIME).move_to([0, -0.25, 0])
        q2 = box.line("Viết đáp án của bạn ở phần bình luận", 3, 26, ACC)
        self.say("z4", "Mũi tên lệch bao nhiêu độ? Viết đáp án ở bình luận nhé")
        self.play(FadeIn(q), FadeIn(q2), u.animate.set_value(4 * np.pi), az.animate.set_value(np.radians(-60)), run_time=6, rate_func=linear)
        self.wait(1.5)
        sph.clear_updaters()
        self.finish()
