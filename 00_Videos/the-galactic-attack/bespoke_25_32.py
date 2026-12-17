"""Bespoke shots 25-32 for THE GALACTIC ATTACK.
Standard: approved shots 2/3/5 and batches 9-16, 17-24. Silkscreen,
black, white/cyan/gold (+red/green only where function requires),
pixel field, ease_out_back, protected zones, a nameable event every
1-2s. Durations: VO + 1.1-1.6s, verified with ffprobe after render.
VO: 25=22 26=11 27=25 28=20 29=21 30=20 31=28 32=25.
"""
import random

from manim import *

WHITE, MUTED, FAINT = "#E8F1FF", "#7C8DA6", "#1E2A3D"
CYAN, GOLD, RED, GREEN = "#00C2FF", "#FFD60A", "#FF5E5B", "#4DDD70"
FONT = "Silkscreen"


def ease_out_back(t):
    c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def txt(s, size=44, color=WHITE):
    m = Text(s, font=FONT, font_size=size * 4, color=color)
    m.scale(0.25)
    return m


def pixel_field(seed=3, count=70):
    random.seed(seed)
    g = VGroup()
    for _ in range(count):
        s = random.choice([0.05, 0.08, 0.12, 0.17])
        sq = Square(side_length=s, stroke_width=0,
                    fill_color=random.choice([WHITE, CYAN, GOLD]),
                    fill_opacity=random.uniform(0.06, 0.35))
        sq.move_to([round(random.uniform(-8, 8) * 4) / 4,
                    round(random.uniform(-4.5, 4.5) * 4) / 4, 0])
        g.add(sq)
    return g


def make_lock(cx, cy, s=1.0, body_color=FAINT, hole_color=GOLD):
    body = RoundedRectangle(corner_radius=0.08 * s, width=2.6 * s,
                            height=2.0 * s, stroke_width=0,
                            fill_color=body_color, fill_opacity=1)
    body.move_to([cx, cy, 0])
    shackle = Arc(radius=0.85 * s, start_angle=0, angle=PI, color=MUTED,
                  stroke_width=22 * s)
    shackle.move_arc_center_to([cx, cy + 1.0 * s, 0])
    shackle.set_fill(opacity=0)
    hole = Dot([cx, cy, 0], radius=0.24 * s, color=hole_color)
    return VGroup(shackle, body, hole)


def cross(cx, cy, r=0.42, color=RED):
    return VGroup(Line([cx - r, cy - r, 0], [cx + r, cy + r, 0],
                       color=color, stroke_width=12),
                  Line([cx - r, cy + r, 0], [cx + r, cy - r, 0],
                       color=color, stroke_width=12))


def check(cx, cy, color=GREEN):
    m = VMobject(color=color, stroke_width=14)
    m.set_points_as_corners([[cx - 0.45, cy, 0], [cx - 0.12, cy - 0.38, 0],
                             [cx + 0.55, cy + 0.42, 0]])
    return m


class MotionScene(Scene):
    time_scale = 1.0

    def play(self, *args, **kwargs):
        if "run_time" in kwargs:
            kwargs["run_time"] *= self.time_scale
        return super().play(*args, **kwargs)

    def field_with_drift(self, seed=3):
        field = pixel_field(seed)
        self.add(field)
        field.add_updater(lambda m, dt: m.shift(LEFT * dt * 0.14))
        return field

    def pulse_ring(self, centre, color=GOLD, r=0.5):
        ring = Circle(radius=r, color=color, stroke_width=6)
        ring.set_fill(opacity=0).move_to(centre)
        return ring


class Shot0025Bespoke(MotionScene):
    time_scale = 1.194
    """Solver fails: machine with turning gears chews dirty equations,
    spits wrong answers, error bars amplify. VO 22s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(25)
        random.seed(25)

        title = txt("THE SOLVER FAILS", 64, WHITE).move_to([0, 3.15, 0])
        # machine left
        machine = RoundedRectangle(corner_radius=0.1, width=3.5, height=3.3,
                                   stroke_color=MUTED, stroke_width=6,
                                   fill_color="#0B1420", fill_opacity=1)
        machine.move_to([-4.15, 0.15, 0])
        m_label = txt("SOLVER", 44, CYAN).move_to([-4.15, -1.95, 0])

        def gear(cx, cy, r, color):
            g = VGroup(Circle(radius=r, stroke_color=color, stroke_width=8,
                              fill_color=FAINT, fill_opacity=1).move_to([cx, cy, 0]))
            for i in range(8):
                a = i * TAU / 8
                g.add(Square(side_length=0.24, stroke_width=0, fill_color=color,
                             fill_opacity=0.95).move_to(
                                 [cx + (r + 0.1) * np.cos(a),
                                  cy + (r + 0.1) * np.sin(a), 0]).rotate(a))
            g.add(Dot([cx, cy, 0], radius=0.15, color=GOLD))
            return g

        gear1 = gear(-4.85, 0.75, 0.62, CYAN)
        gear2 = gear(-3.45, -0.55, 0.48, GOLD)
        # dirty equation rows right
        rows = []
        for r in range(3):
            y = 1.85 - r * 1.05
            row = VGroup()
            for c in range(5):
                row.add(Square(side_length=0.52, stroke_width=0,
                               fill_color=CYAN if (r + c) % 3 else WHITE,
                               fill_opacity=0.85).move_to([0.15 + c * 0.78, y, 0]))
            row.add(txt("+e", 52, RED).move_to([4.55, y, 0]))
            rows.append(row)
        answer = txt("s = ?", 64, GOLD).move_to([2.35, -1.15, 0])
        ans_cross = cross(4.35, -1.15, 0.4)
        payoff = txt("ERRORS AMPLIFY", 40, RED).move_to([-2.95, -3.05, 0])
        # error bars bottom right, growing
        axis = Line([-0.35, -3.45, 0], [5.9, -3.45, 0], color=MUTED, stroke_width=5)
        bar_x = [0.55, 1.95, 3.35, 4.75]
        bar_h = [0.35, 0.7, 1.25, 2.0]
        bar_lab = ["x1", "x2", "x4", "x8"]
        bars = [Rectangle(width=0.85, height=0.01, fill_color=RED,
                          fill_opacity=0.92, stroke_width=0).move_to([x, -3.45, 0])
                for x in bar_x]

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1, rate_func=ease_out_back)
        self.play(FadeIn(machine, shift=LEFT * 0.4), FadeIn(m_label),
                  run_time=1.4, rate_func=ease_out_back)
        self.play(FadeIn(gear1, scale=0.6), FadeIn(gear2, scale=0.6),
                  run_time=1.2, rate_func=ease_out_back)
        # gears turn, first dirty row feeds in
        self.play(Rotate(gear1, angle=-PI, about_point=[-4.85, 0.75, 0]),
                  Rotate(gear2, angle=PI * 1.3, about_point=[-3.45, -0.55, 0]),
                  LaggedStart(*[FadeIn(s, scale=0.3) for s in rows[0]],
                              lag_ratio=0.12),
                  run_time=1.6, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeIn(answer, shift=UP * 0.3), run_time=1.0, rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(l) for l in ans_cross], lag_ratio=0.3),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        # second row, gears faster, machine shakes
        self.play(Rotate(gear1, angle=-PI * 1.5, about_point=[-4.85, 0.75, 0]),
                  Rotate(gear2, angle=PI * 2, about_point=[-3.45, -0.55, 0]),
                  LaggedStart(*[FadeIn(s, scale=0.3) for s in rows[1]],
                              lag_ratio=0.12),
                  run_time=1.6, rate_func=rate_functions.ease_in_out_cubic)
        for dx in [0.1, -0.16, 0.08, 0]:
            self.play(VGroup(machine, gear1, gear2).animate.shift(RIGHT * dx),
                      run_time=0.3, rate_func=rate_functions.ease_in_out_sine)
        # third row
        self.play(Rotate(gear1, angle=-PI, about_point=[-4.85, 0.75, 0]),
                  LaggedStart(*[FadeIn(s, scale=0.3) for s in rows[2]],
                              lag_ratio=0.12),
                  run_time=1.5, rate_func=rate_functions.ease_in_out_cubic)
        # error bars amplify one by one (answer row clears first)
        self.play(FadeOut(answer), FadeOut(ans_cross), Create(axis),
                  FadeIn(payoff, shift=UP * 0.3),
                  run_time=1.2, rate_func=ease_out_back)
        for i, (x, h, lab) in enumerate(zip(bar_x, bar_h, bar_lab)):
            grown = Rectangle(width=0.85, height=h, fill_color=RED,
                              fill_opacity=0.92, stroke_width=0)
            grown.move_to([x, -3.45 + h / 2, 0])
            lab_o = txt(lab, 40, RED).move_to([x, -3.45 + h + 0.38, 0])
            self.play(Transform(bars[i], grown), FadeIn(lab_o, shift=UP * 0.2),
                      run_time=1.1, rate_func=ease_out_back)
        # smoke squares burst from machine
        smoke = VGroup(*[Square(side_length=random.choice([0.14, 0.2, 0.28]),
                                stroke_width=0, fill_color=MUTED,
                                fill_opacity=0.8).move_to([-4.15, 1.9, 0])
                         for _ in range(8)])
        self.add(smoke)
        self.play(LaggedStart(*[s.animate.move_to(
            [-4.15 + random.uniform(-1.3, 1.3), 2.45 + random.uniform(0, 0.35), 0])
            .set_fill(opacity=0.15) for s in smoke], lag_ratio=0.1),
            run_time=1.3, rate_func=rate_functions.ease_out_cubic)
        ring = self.pulse_ring([4.75, -2.3, 0], color=RED, r=0.4)
        self.play(Create(ring), ring.animate.scale(2.0).set_stroke(opacity=0),
                  run_time=0.95, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)


class Shot0026Bespoke(MotionScene):
    time_scale = 0.805
    """Learning With Errors: the name lands word by word, then the
    dirt equation assembles under it. VO 11s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(26)
        random.seed(26)

        w1 = txt("LEARNING", 92, WHITE).move_to([0, 1.85, 0])
        w2 = txt("WITH", 92, CYAN).move_to([0, 0.55, 0])
        w3 = txt("ERRORS", 92, RED).move_to([0, -0.75, 0])
        name = VGroup(w1, w2, w3)
        terms = [("t", WHITE, -3.6), ("=", MUTED, -2.3), ("A", CYAN, -1.0),
                 ("x", MUTED, 0.3), ("s", GOLD, 1.6)]
        term_objs = [txt(s, 104, c).move_to([x, 0.35, 0]) for s, c, x in terms]
        plus_e = VGroup(txt("+", 104, RED).move_to([2.95, 0.35, 0]),
                        txt("e", 104, RED).move_to([4.3, 0.35, 0]))
        dirt = VGroup()
        for _ in range(40):
            dirt.add(Square(side_length=random.choice([0.09, 0.13, 0.18]),
                            stroke_width=0,
                            fill_color=random.choice([RED, GOLD, MUTED]),
                            fill_opacity=random.uniform(0.5, 0.95)).move_to(
                                [random.uniform(-5.2, 5.2),
                                 random.uniform(1.35, 1.9), 0]))
        payoff = txt("EQUATIONS WITH DIRT", 56, GOLD).move_to([0, -2.4, 0])
        sub = txt("LWE", 64, CYAN).move_to([0, -3.3, 0])

        self.play(FadeIn(w1, scale=1.6), run_time=0.95, rate_func=ease_out_back)
        self.play(FadeIn(w2, scale=1.6), run_time=0.95, rate_func=ease_out_back)
        self.play(FadeIn(w3, scale=1.9), run_time=1.05, rate_func=ease_out_back)
        # name shrinks to the top as one line
        name_line = VGroup(txt("LEARNING", 54, WHITE), txt("WITH", 54, CYAN),
                           txt("ERRORS", 54, RED))
        name_line.arrange(RIGHT, buff=0.45).move_to([0, 3.0, 0])
        self.play(FadeOut(name), run_time=0.55,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(name_line, shift=DOWN * 0.3), run_time=0.9,
                  rate_func=ease_out_back)
        for t in term_objs:
            self.play(FadeIn(t, shift=UP * 0.3), run_time=0.72, rate_func=ease_out_back)
        # dirt rains onto the equation
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in dirt], lag_ratio=0.02),
                  run_time=0.9, rate_func=ease_out_back)
        self.play(*[d.animate.shift([random.uniform(-0.3, 0.3),
                                     random.uniform(-1.9, -1.2), 0]) for d in dirt],
                  run_time=1.15, rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(plus_e, scale=2.0), run_time=0.9, rate_func=ease_out_back)
        full = VGroup(*term_objs, plus_e)
        for dx in [0.12, -0.18, 0.1, 0]:
            self.play(full.animate.shift(RIGHT * dx), run_time=0.3,
                      rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeOut(dirt), FadeIn(payoff, shift=UP * 0.3),
                  run_time=1.1, rate_func=ease_out_back)
        self.play(FadeIn(sub, scale=1.7), run_time=0.95, rate_func=ease_out_back)
        ring = self.pulse_ring([4.3, 0.35, 0], color=RED, r=0.45)
        self.play(Create(ring), ring.animate.scale(2.0).set_stroke(opacity=0),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)


class Shot0027Bespoke(MotionScene):
    time_scale = 1.025
    """Alice must open it: Bob locks a noisy message, it travels the
    wire, Alice's key opens it, leftover error remains. VO 25s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(27)
        random.seed(27)

        title = txt("ALICE MUST OPEN IT", 60, WHITE).move_to([0, 3.15, 0])
        bob_box = RoundedRectangle(corner_radius=0.1, width=3.3, height=3.6,
                                   stroke_color=CYAN, stroke_width=6,
                                   fill_color="#0B1420", fill_opacity=1).move_to([-4.55, 0.1, 0])
        alice_box = RoundedRectangle(corner_radius=0.1, width=3.3, height=3.6,
                                     stroke_color=GOLD, stroke_width=6,
                                     fill_color="#0B1420", fill_opacity=1).move_to([4.55, 0.1, 0])
        bob_lab = txt("BOB", 56, CYAN).move_to([-4.55, 2.25, 0])
        alice_lab = txt("ALICE", 56, GOLD).move_to([4.55, 2.25, 0])
        wire = DashedLine([-2.85, 0.1, 0], [2.85, 0.1, 0], color=MUTED, stroke_width=6)
        msg = Square(side_length=0.95, stroke_width=0, fill_color=GOLD,
                     fill_opacity=0.95).move_to([-4.55, 0.1, 0])
        msg_lab = txt("s", 56, "#000000").move_to([-4.55, 0.1, 0])
        noise = VGroup()
        for _ in range(16):
            noise.add(Square(side_length=random.choice([0.13, 0.18, 0.24]),
                             stroke_width=0, fill_color=RED,
                             fill_opacity=0.9).move_to(
                                 [-4.55 + random.uniform(-1.25, 1.25),
                                  0.1 + random.uniform(-1.35, 1.35), 0]))
        lock = make_lock(-4.55, 0.1, s=0.78)
        stage = txt("BOB LOCKS IT", 56, CYAN).move_to([0, -2.55, 0])
        # key at Alice
        key = VGroup(Circle(radius=0.5, stroke_color=GOLD, stroke_width=10,
                            fill_color=FAINT, fill_opacity=1).move_to([4.55, -1.05, 0]),
                     Line([4.55, -0.6, 0], [4.55, 0.22, 0], color=GOLD, stroke_width=12),
                     Line([4.55, -0.12, 0], [5.05, -0.12, 0], color=GOLD, stroke_width=10),
                     Line([4.55, 0.18, 0], [4.98, 0.18, 0], color=GOLD, stroke_width=10))
        payoff = txt("LEFTOVER ERROR", 64, RED).move_to([0, -3.2, 0])
        remainder = VGroup(*[Square(side_length=random.choice([0.16, 0.22, 0.3]),
                                    stroke_width=0, fill_color=RED,
                                    fill_opacity=0.95).move_to([4.55, 0.1, 0])
                             for _ in range(7)])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1, rate_func=ease_out_back)
        self.play(FadeIn(bob_box, shift=LEFT * 0.4), FadeIn(bob_lab),
                  run_time=1.25, rate_func=ease_out_back)
        self.play(FadeIn(alice_box, shift=RIGHT * 0.4), FadeIn(alice_lab),
                  Create(wire), run_time=1.35, rate_func=ease_out_back)
        self.play(FadeIn(msg, scale=0.4), FadeIn(msg_lab, scale=0.4),
                  run_time=1.0, rate_func=ease_out_back)
        # Bob adds noise around the message
        self.play(LaggedStart(*[FadeIn(n, scale=0.3) for n in noise], lag_ratio=0.08),
                  run_time=1.3, rate_func=ease_out_back)
        self.play(*[n.animate.move_to([-4.55 + random.uniform(-0.75, 0.75),
                                       0.1 + random.uniform(-0.8, 0.8), 0])
                    for n in noise],
                  FadeIn(stage, shift=UP * 0.3),
                  run_time=1.15, rate_func=rate_functions.ease_in_out_cubic)
        # lock forms over it
        self.play(LaggedStart(FadeIn(lock[0], shift=DOWN * 0.3),
                              FadeIn(lock[1], shift=UP * 0.3),
                              FadeIn(lock[2], scale=0.3), lag_ratio=0.25),
                  FadeOut(msg_lab), run_time=1.45, rate_func=ease_out_back)
        # locked bundle travels the wire to Alice
        bundle = VGroup(msg, noise, lock)
        self.play(bundle.animate.move_to([4.55, 0.1, 0]), run_time=1.9,
                  rate_func=rate_functions.ease_in_out_cubic)
        stage2 = txt("ALICE OPENS IT", 56, GOLD).move_to([0, -2.55, 0])
        self.play(FadeOut(stage), run_time=0.5, rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(stage2),
                  LaggedStart(*[FadeIn(k, scale=0.5) for k in key], lag_ratio=0.2),
                  run_time=1.25, rate_func=ease_out_back)
        # key rises into the lock, shackle swings open
        self.play(key.animate.shift(UP * 0.35), run_time=0.95,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.play(Rotate(lock[0], angle=42 * DEGREES,
                         about_point=[4.55 - 0.66, 0.1 + 0.78, 0]),
                  run_time=1.15, rate_func=ease_out_back)
        # message emerges clean-ish, lock + key fade
        self.play(msg.animate.move_to([4.55, 1.05, 0]).scale(1.15),
                  FadeOut(lock), FadeOut(key), FadeOut(noise),
                  run_time=1.3, rate_func=ease_out_back)
        msg_lab2 = txt("s", 56, "#000000").move_to([4.55, 1.05, 0])
        self.play(FadeIn(msg_lab2, scale=0.4),
                  LaggedStart(*[FadeIn(r, scale=0.3) for r in remainder], lag_ratio=0.12),
                  run_time=1.15, rate_func=ease_out_back)
        # leftover error separates and sits below the message
        spots = [(3.75, -0.65), (4.25, -0.95), (4.8, -0.7), (5.3, -1.0),
                 (4.0, -1.3), (4.65, -1.35), (5.2, -0.4)]
        self.play(*[r.animate.move_to([x, y, 0]) for r, (x, y) in zip(remainder, spots)],
                  run_time=1.35, rate_func=ease_out_back)
        self.play(FadeOut(stage2), run_time=0.45, rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(payoff, shift=UP * 0.3), Create(check(5.55, 1.05).scale(0.8, about_point=[5.55, 1.05, 0])),
                  run_time=0.95, rate_func=ease_out_back)
        # she tries to shrink it: it shrinks but will not vanish
        self.play(remainder.animate.scale(0.55).move_to([4.55, -1.05, 0]),
                  run_time=1.15, rate_func=rate_functions.ease_in_out_cubic)
        for dx in [0.09, -0.14, 0.07, 0]:
            self.play(remainder.animate.shift(RIGHT * dx), run_time=0.3,
                      rate_func=rate_functions.ease_in_out_sine)
        ring = self.pulse_ring([4.55, -1.05, 0], color=RED, r=0.5)
        self.play(Create(ring), ring.animate.scale(2.0).set_stroke(opacity=0),
                  run_time=0.95, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(remainder.animate.scale(1.5), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(remainder.animate.scale(1 / 1.5),
                  VGroup(msg, msg_lab2).animate.shift(UP * 0.09), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(msg, msg_lab2).animate.shift(DOWN * 0.09), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0028Bespoke(MotionScene):
    time_scale = 1.09
    """Bit zones clock: q=3329 ring, bit 0 zone near 0, bit 1 zone
    near half, noise dot jitters but stays in zone. VO 20s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(28)

        cx, cy, R = -2.7, -0.15, 2.05
        ring = Circle(radius=R, stroke_color=WHITE, stroke_width=7,
                      fill_color="#0B1420", fill_opacity=1).move_to([cx, cy, 0])
        ticks = VGroup()
        for i in range(24):
            a = i * TAU / 24
            ticks.add(Square(side_length=0.13, stroke_width=0, fill_color=MUTED,
                             fill_opacity=1).move_to(
                                 [cx + (R - 0.28) * np.cos(a),
                                  cy + (R - 0.28) * np.sin(a), 0]))
        # zones: top (bit 0, near 0) cyan, bottom (bit 1, near half) gold
        zone0 = AnnularSector(inner_radius=0.55, outer_radius=R - 0.12,
                              angle=80 * DEGREES, start_angle=50 * DEGREES,
                              fill_color=CYAN, fill_opacity=0.32, stroke_width=0)
        zone0.move_arc_center_to([cx, cy, 0])
        zone1 = AnnularSector(inner_radius=0.55, outer_radius=R - 0.12,
                              angle=80 * DEGREES, start_angle=230 * DEGREES,
                              fill_color=GOLD, fill_opacity=0.32, stroke_width=0)
        zone1.move_arc_center_to([cx, cy, 0])
        zero_lab = txt("0", 52, CYAN).move_to([cx, cy + R + 0.5, 0])
        half_lab = txt("HALF", 40, GOLD).move_to([cx, cy - R - 0.38, 0])
        hub = Dot([cx, cy, 0], radius=0.16, color=WHITE)
        # right panel
        q_lab = txt("q = 3329", 80, WHITE).move_to([3.65, 2.55, 0])
        bit0 = txt("BIT 0", 64, CYAN).move_to([3.9, 1.15, 0])
        bit0_sub = txt("NEAR 0", 40, MUTED).move_to([3.9, 0.45, 0])
        bit1 = txt("BIT 1", 64, GOLD).move_to([3.9, -0.75, 0])
        bit1_sub = txt("NEAR HALF", 40, MUTED).move_to([3.9, -1.45, 0])
        payoff = txt("NOISE STAYS IN ZONE", 52, GREEN).move_to([1.5, -3.35, 0])
        dot0 = Dot([cx, cy + 1.45, 0], radius=0.24, color=CYAN)
        dot1 = Dot([cx, cy - 1.45, 0], radius=0.24, color=GOLD)

        def polar(deg, r):
            a = deg * DEGREES
            return [cx + r * np.cos(a), cy + r * np.sin(a), 0]

        self.play(FadeIn(ring, scale=0.85), FadeIn(hub, scale=0.3),
                  run_time=1.35, rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(t, scale=0.3) for t in ticks], lag_ratio=0.04),
                  run_time=1.2, rate_func=ease_out_back)
        self.play(FadeIn(q_lab, scale=1.5), run_time=1.1, rate_func=ease_out_back)
        self.play(FadeIn(zone0), FadeIn(zero_lab), FadeIn(bit0), FadeIn(bit0_sub),
                  run_time=1.25, rate_func=ease_out_back)
        self.play(FadeIn(zone1), FadeIn(half_lab), FadeIn(bit1), FadeIn(bit1_sub),
                  run_time=1.25, rate_func=ease_out_back)
        # noise dot lands in bit-0 zone and jitters inside it
        self.play(FadeIn(dot0, scale=2.2), run_time=0.95, rate_func=ease_out_back)
        for deg, r in [(68, 1.55), (112, 1.35), (82, 1.7), (100, 1.25)]:
            self.play(dot0.animate.move_to(polar(deg, r)), run_time=0.85,
                      rate_func=rate_functions.ease_in_out_cubic)
        # it lunges at the zone edge and bounces back in
        self.play(dot0.animate.move_to(polar(48, 1.6)), run_time=0.75,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(dot0.animate.move_to(polar(88, 1.45)),
                  zone0.animate.set_fill(CYAN, opacity=0.55),
                  run_time=0.85, rate_func=ease_out_back)
        self.play(zone0.animate.set_fill(CYAN, opacity=0.32), run_time=0.6,
                  rate_func=rate_functions.ease_in_out_sine)
        # bit-1 dot jitters in its zone
        self.play(FadeIn(dot1, scale=2.2), run_time=0.95, rate_func=ease_out_back)
        for deg, r in [(248, 1.55), (292, 1.35), (262, 1.7)]:
            self.play(dot1.animate.move_to(polar(deg, r)), run_time=0.85,
                      rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeIn(payoff, shift=UP * 0.3), run_time=1.15, rate_func=ease_out_back)
        # both dots keep jittering, zones pulse once
        self.play(dot0.animate.move_to(polar(74, 1.5)),
                  dot1.animate.move_to(polar(278, 1.5)),
                  zone1.animate.set_fill(GOLD, opacity=0.55),
                  run_time=0.95, rate_func=rate_functions.ease_in_out_cubic)
        self.play(dot0.animate.move_to(polar(96, 1.4)),
                  dot1.animate.move_to(polar(266, 1.4)),
                  zone1.animate.set_fill(GOLD, opacity=0.32),
                  run_time=0.95, rate_func=rate_functions.ease_in_out_cubic)


class Shot0029Bespoke(MotionScene):
    time_scale = 1.154
    """Goldilocks band: slider sweeps too little (easy), too much
    (breaks), settles in the usable band. VO 21s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(29)
        random.seed(29)

        title = txt("THE GOLDILOCKS BAND", 58, WHITE).move_to([0, 3.15, 0])
        lock = make_lock(0, 0.28, s=0.95)
        noise = VGroup()
        for _ in range(42):
            noise.add(Square(side_length=random.choice([0.11, 0.15, 0.2]),
                             stroke_width=0, fill_color=RED,
                             fill_opacity=0.9).move_to(
                                 [random.uniform(-3.2, 3.2),
                                  0.28 + random.uniform(-1.05, 1.05), 0]))
        # slider track with three zones
        seg_l = Rectangle(width=3.4, height=0.42, fill_color=RED,
                          fill_opacity=0.55, stroke_width=0).move_to([-3.15, -2.15, 0])
        seg_m = Rectangle(width=2.9, height=0.42, fill_color=GREEN,
                          fill_opacity=0.55, stroke_width=0).move_to([0, -2.15, 0])
        seg_r = Rectangle(width=3.4, height=0.42, fill_color=RED,
                          fill_opacity=0.55, stroke_width=0).move_to([3.15, -2.15, 0])
        # track spans x -5.55..4.15; shift right segment label accordingly
        lab_l = txt("TOO LITTLE", 34, RED).move_to([-3.15, -2.95, 0])
        lab_m = txt("USABLE", 34, GREEN).move_to([0, -2.95, 0])
        lab_r = txt("TOO MUCH", 34, RED).move_to([3.15, -2.95, 0])
        knob = VGroup(Circle(radius=0.34, stroke_color=WHITE, stroke_width=6,
                             fill_color=GOLD, fill_opacity=1).move_to([-3.15, -2.15, 0]),
                      Dot([-3.15, -2.15, 0], radius=0.11, color="#000000"))
        state = txt("TOO LITTLE: EASY", 56, RED).move_to([0, -1.3, 0])
        lock_check = check(2.35, 0.28)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1, rate_func=ease_out_back)
        self.play(FadeIn(seg_l, shift=UP * 0.25), FadeIn(seg_m, shift=UP * 0.25),
                  FadeIn(seg_r, shift=UP * 0.25), run_time=1.25, rate_func=ease_out_back)
        self.play(FadeIn(lab_l), FadeIn(lab_m), FadeIn(lab_r),
                  FadeIn(knob, scale=0.4), run_time=1.1, rate_func=ease_out_back)
        # too little: clean lock, shackle swings open easily
        self.play(LaggedStart(FadeIn(lock[0], shift=DOWN * 0.3),
                              FadeIn(lock[1], shift=UP * 0.3),
                              FadeIn(lock[2], scale=0.3), lag_ratio=0.25),
                  FadeIn(state, shift=UP * 0.3), run_time=1.45, rate_func=ease_out_back)
        self.play(Rotate(lock[0], angle=44 * DEGREES,
                         about_point=[-0.81, 0.28 + 0.95, 0]),
                  run_time=1.15, rate_func=ease_out_back)
        ring = self.pulse_ring([0, 0.28, 0], color=RED, r=0.55)
        self.play(Create(ring), ring.animate.scale(2.2).set_stroke(opacity=0),
                  run_time=0.95, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        # sweep to too much: knob travels, noise floods in
        state2 = txt("TOO MUCH: IT BREAKS", 56, RED).move_to([0, -1.3, 0])
        self.play(FadeOut(state), run_time=0.45, rate_func=rate_functions.ease_in_cubic)
        self.play(knob.animate.shift(RIGHT * 6.3), FadeIn(state2),
                  Rotate(lock[0], angle=-44 * DEGREES,
                         about_point=[-0.81, 0.28 + 0.95, 0]),
                  run_time=1.7, rate_func=rate_functions.ease_in_out_cubic)
        self.play(LaggedStart(*[FadeIn(n, scale=0.3) for n in noise], lag_ratio=0.03),
                  run_time=1.35, rate_func=ease_out_back)
        for dx in [0.13, -0.2, 0.16, -0.08, 0]:
            self.play(lock.animate.shift(RIGHT * dx), run_time=0.3,
                      rate_func=rate_functions.ease_in_out_sine)
        big_cross = cross(0, 0.28, 1.05)
        self.play(LaggedStart(*[Create(l) for l in big_cross], lag_ratio=0.3),
                  run_time=0.95, rate_func=rate_functions.ease_out_cubic)
        # sweep back to the usable band: noise thins to a sprinkle
        state3 = txt("THE USABLE BAND", 56, GREEN).move_to([0, -1.3, 0])
        keep = noise[:12]
        drop = noise[12:]
        self.play(FadeOut(state2), run_time=0.45, rate_func=rate_functions.ease_in_cubic)
        self.play(knob.animate.shift(LEFT * 3.15), FadeIn(state3),
                  FadeOut(big_cross), FadeOut(drop),
                  seg_m.animate.set_fill(GREEN, opacity=0.95),
                  run_time=1.7, rate_func=rate_functions.ease_in_out_cubic)
        self.play(keep.animate.scale(0.8), Create(lock_check),
                  run_time=1.15, rate_func=ease_out_back)
        ring = self.pulse_ring([0, -2.15, 0], color=GREEN, r=0.45)
        self.play(Create(ring), ring.animate.scale(2.4).set_stroke(opacity=0),
                  run_time=0.95, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(lock.animate.shift(UP * 0.09), keep.animate.shift(UP * 0.09),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        self.play(lock.animate.shift(DOWN * 0.09), keep.animate.shift(DOWN * 0.09),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)


class Shot0030Bespoke(MotionScene):
    time_scale = 0.917
    """Lattice grid: one grid layer builds, basis arrows, layers stack
    into depth while the dimension counter climbs. VO 20s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(30)

        title = txt("A LATTICE", 76, WHITE).move_to([-2.3, 3.1, 0])
        payoff = txt("HUNDREDS OF DIMENSIONS", 46, GOLD).move_to([0, -3.2, 0])
        dim_lab = txt("DIMENSIONS", 40, MUTED).move_to([4.55, 2.35, 0])
        dim_val = txt("2", 96, CYAN).move_to([4.55, 1.25, 0])

        def layer(ox, oy, color, opacity=0.95):
            # skewed grid: basis vectors (0.95,0.18) and (0.35,0.72)
            pts = {}
            g = VGroup()
            for i in range(5):
                for j in range(4):
                    x = ox + i * 1.15 + j * 0.42
                    y = oy + i * 0.22 + j * 0.85
                    pts[(i, j)] = [x, y, 0]
            lines = VGroup()
            for i in range(5):
                for j in range(4):
                    if i < 4:
                        lines.add(Line(pts[(i, j)], pts[(i + 1, j)],
                                       color=MUTED, stroke_width=4)
                                  .set_stroke(opacity=0.55 * opacity))
                    if j < 3:
                        lines.add(Line(pts[(i, j)], pts[(i, j + 1)],
                                       color=MUTED, stroke_width=4)
                                  .set_stroke(opacity=0.55 * opacity))
            dots = VGroup(*[Dot(pts[(i, j)], radius=0.14, color=color)
                            .set_fill(opacity=opacity)
                            for j in range(4) for i in range(5)])
            return VGroup(lines, dots), pts

        layer1, pts1 = layer(-5.4, -2.0, CYAN)
        layer2, pts2 = layer(-4.75, -1.45, GOLD, 0.8)
        layer3, pts3 = layer(-4.1, -0.9, WHITE, 0.65)
        # basis arrows on layer 1
        v1 = Arrow(pts1[(0, 0)], pts1[(1, 0)], color=CYAN, stroke_width=8,
                   buff=0.05, max_tip_length_to_length_ratio=0.28)
        v2 = Arrow(pts1[(0, 0)], pts1[(0, 1)], color=GOLD, stroke_width=8,
                   buff=0.05, max_tip_length_to_length_ratio=0.3)
        v1_lab = txt("v1", 44, CYAN).move_to([-4.75, -2.55, 0])
        v2_lab = txt("v2", 44, GOLD).move_to([-5.95, -1.1, 0])
        connectors = VGroup(*[DashedLine(pts1[k], pts3[k], color=MUTED,
                                        stroke_width=3).set_stroke(opacity=0.6)
                              for k in [(0, 0), (4, 0), (0, 3), (4, 3), (2, 1)]])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1, rate_func=ease_out_back)
        # layer 1 builds row by row (dots grouped by row j)
        self.play(LaggedStart(*[Create(l) for l in layer1[0]], lag_ratio=0.03),
                  run_time=1.6, rate_func=rate_functions.ease_out_cubic)
        dots1 = layer1[1]
        for j in range(4):
            row = VGroup(*[dots1[j * 5 + i] for i in range(5)])
            self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in row], lag_ratio=0.14),
                      run_time=0.95, rate_func=ease_out_back)
        self.play(Create(v1), FadeIn(v1_lab), run_time=1.05,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(Create(v2), FadeIn(v2_lab), FadeIn(dim_lab), FadeIn(dim_val),
                  run_time=1.15, rate_func=ease_out_back)
        # layer 2 stacks, counter climbs
        self.play(FadeIn(layer2, shift=UP * 0.35), run_time=1.45, rate_func=ease_out_back)
        for val in ["10", "50"]:
            new_val = txt(val, 96, CYAN).move_to([4.55, 1.25, 0])
            self.play(FadeOut(dim_val), layer2.animate.shift(UP * 0.06),
                      run_time=0.45, rate_func=rate_functions.ease_in_cubic)
            self.play(FadeIn(new_val, scale=1.4), run_time=0.8, rate_func=ease_out_back)
            dim_val = new_val
        # layer 3 stacks, connectors tie the depth together
        self.play(FadeIn(layer3, shift=UP * 0.35), run_time=1.45, rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(c) for c in connectors], lag_ratio=0.18),
                  run_time=1.25, rate_func=rate_functions.ease_out_cubic)
        new_val = txt("100s", 88, GOLD).move_to([4.55, 1.25, 0])
        self.play(FadeOut(dim_val), run_time=0.45, rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(new_val, scale=1.5),
                  FadeIn(payoff, shift=UP * 0.3), run_time=1.1, rate_func=ease_out_back)
        # a wave of points lights across the top layer
        top_dots = layer3[1]
        for j in range(4):
            row = VGroup(*[top_dots[j * 5 + i] for i in range(5)])
            self.play(*[d.animate.scale(1.7) for d in row], run_time=0.55,
                      rate_func=rate_functions.ease_in_out_sine)
            self.play(*[d.animate.scale(1 / 1.7) for d in row], run_time=0.45,
                      rate_func=rate_functions.ease_in_out_sine)
        # layers breathe apart and back
        self.play(layer3.animate.shift([0.22, 0.22, 0]),
                  layer2.animate.shift([0.11, 0.11, 0]),
                  run_time=1.05, rate_func=rate_functions.ease_in_out_cubic)
        self.play(layer3.animate.shift([-0.22, -0.22, 0]),
                  layer2.animate.shift([-0.11, -0.11, 0]),
                  run_time=0.95, rate_func=rate_functions.ease_in_out_cubic)


class Shot0031Bespoke(MotionScene):
    time_scale = 1.132
    """Close or random: three panels - on grid, slightly off, random -
    each point measured against the grid. VO 28s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(31)
        random.seed(31)

        title = txt("CLOSE OR RANDOM?", 64, WHITE).move_to([0, 3.2, 0])
        payoff = txt("CLOSE, NOT RANDOM", 60, GOLD).move_to([0, -3.25, 0])
        panels = []
        specs = [
            (-4.45, "ON GRID", CYAN, (0, 0), "DISTANCE 0", CYAN),
            (0.0, "SLIGHTLY OFF", GOLD, (0.34, 0.26), "CLOSE", GOLD),
            (4.45, "RANDOM", RED, (0.52, -0.44), "FAR", RED),
        ]
        for cx, name, color, off, verdict, vcolor in specs:
            frame = RoundedRectangle(corner_radius=0.08, width=3.7, height=3.5,
                                     stroke_color=MUTED, stroke_width=5,
                                     fill_color="#0B1420", fill_opacity=1)
            frame.move_to([cx, 0.15, 0])
            name_o = txt(name, 44, color).move_to([cx, 2.3, 0])
            grid = VGroup()
            for i in range(4):
                for j in range(4):
                    grid.add(Dot([cx - 1.2 + i * 0.8, -1.05 + j * 0.8, 0],
                                 radius=0.1, color=WHITE).set_fill(opacity=0.75))
            # target grid point: centre-ish intersection
            gx, gy = cx - 0.4, 0.55
            target_ring = Circle(radius=0.3, stroke_color=color, stroke_width=5)
            target_ring.set_fill(opacity=0).move_to([gx, gy, 0])
            point = Dot([gx + off[0], gy + off[1], 0], radius=0.21, color=color)
            dist = DashedLine([gx, gy, 0], [gx + off[0], gy + off[1], 0],
                              color=color, stroke_width=6) if off != (0, 0) else None
            verdict_o = txt(verdict, 48, vcolor).move_to([cx, -2.15, 0])
            panels.append((frame, name_o, grid, target_ring, point, dist, verdict_o))

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1, rate_func=ease_out_back)
        for frame, name_o, grid, tring, point, dist, verdict_o in panels:
            self.play(FadeIn(frame, shift=UP * 0.3), FadeIn(name_o),
                      run_time=1.1, rate_func=ease_out_back)
            self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in grid], lag_ratio=0.05),
                      run_time=1.25, rate_func=ease_out_back)
            self.play(Create(tring), run_time=0.85,
                      rate_func=rate_functions.ease_out_cubic)
            # point drops in from above the panel
            start = point.get_center() + UP * 0.72
            point.move_to(start)
            self.play(point.animate.shift(DOWN * 0.72), run_time=1.0,
                      rate_func=rate_functions.ease_in_cubic)
            if dist is not None:
                self.play(Create(dist), run_time=1.05,
                          rate_func=rate_functions.ease_out_cubic)
            else:
                ring = self.pulse_ring(point.get_center(), color=CYAN, r=0.35)
                self.play(Create(ring), ring.animate.scale(2.0).set_stroke(opacity=0),
                          run_time=0.95, rate_func=rate_functions.ease_out_cubic)
                self.remove(ring)
            self.play(FadeIn(verdict_o, scale=1.6), run_time=0.95, rate_func=ease_out_back)
        # compare pass: each verdict pulses in turn
        for frame, name_o, grid, tring, point, dist, verdict_o in panels:
            self.play(point.animate.scale(1.45), verdict_o.animate.scale(1.18),
                      run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
            self.play(point.animate.scale(1 / 1.45), verdict_o.animate.scale(1 / 1.18),
                      run_time=0.6, rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeIn(payoff, shift=UP * 0.3), run_time=1.15, rate_func=ease_out_back)
        ring = self.pulse_ring([0, 0.15, 0], color=GOLD, r=0.6)
        self.play(Create(ring), ring.animate.scale(2.6).set_stroke(opacity=0),
                  run_time=0.95, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)


class Shot0032Bespoke(MotionScene):
    time_scale = 1.056
    """Estimator baseline: best-known attack bars climb to 2^174 and
    2^182, baseline line drawn, probes bounce off. VO 25s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(32)

        title = txt("BEST KNOWN ATTACKS", 60, WHITE).move_to([0, 3.15, 0])
        axis = Line([-5.6, -2.5, 0], [5.6, -2.5, 0], color=MUTED, stroke_width=6)
        base_y = -2.5
        # heights proportional to exponent: 174 -> 3.48, 182 -> 3.64 (x0.02)
        h1, h2 = 174 * 0.02, 182 * 0.02
        bar1 = Rectangle(width=2.3, height=0.01, fill_color=CYAN,
                         fill_opacity=0.92, stroke_width=0).move_to([-2.9, base_y, 0])
        bar2 = Rectangle(width=2.3, height=0.01, fill_color=GOLD,
                         fill_opacity=0.92, stroke_width=0).move_to([2.9, base_y, 0])
        lab1 = txt("LOW END", 42, CYAN).move_to([-2.9, -3.2, 0])
        lab2 = txt("HIGH END", 42, GOLD).move_to([2.9, -3.2, 0])
        count1 = txt("2^0", 72, CYAN).move_to([-2.9, 2.3, 0])
        count2 = txt("2^0", 72, GOLD).move_to([2.9, 2.3, 0])
        baseline = DashedLine([-5.6, base_y + h1, 0], [5.6, base_y + h1, 0],
                              color=GREEN, stroke_width=6)
        base_lab = txt("THE BASELINE", 40, GREEN).move_to([0, base_y + h1 + 0.55, 0])
        bracket = VGroup(
            Line([4.55, base_y + h1, 0], [5.05, base_y + h1, 0], color=WHITE, stroke_width=5),
            Line([4.8, base_y + h1, 0], [4.8, base_y + h2, 0], color=WHITE, stroke_width=5),
            Line([4.55, base_y + h2, 0], [5.05, base_y + h2, 0], color=WHITE, stroke_width=5))
        payoff = txt("THAT IS THE BASELINE", 52, GREEN).move_to([0, -3.25, 0])

        def grown(cx, h, color):
            b = Rectangle(width=2.3, height=h, fill_color=color,
                          fill_opacity=0.92, stroke_width=0)
            return b.move_to([cx, base_y + h / 2, 0])

        self.play(FadeIn(title, shift=UP * 0.3), Create(axis),
                  run_time=1.2, rate_func=ease_out_back)
        self.play(FadeIn(lab1), FadeIn(count1), run_time=0.95, rate_func=ease_out_back)
        for exp in [50, 110, 160, 174]:
            new_c = txt(f"2^{exp}", 72, CYAN).move_to([-2.9, 2.3, 0])
            self.play(Transform(bar1, grown(-2.9, exp * 0.02, CYAN)),
                      FadeOut(count1),
                      run_time=0.7, rate_func=rate_functions.ease_in_out_cubic)
            self.play(FadeIn(new_c, scale=1.25), run_time=0.55, rate_func=ease_out_back)
            count1 = new_c
        self.play(FadeIn(lab2), FadeIn(count2), run_time=0.95, rate_func=ease_out_back)
        for exp in [60, 120, 170, 182]:
            new_c = txt(f"2^{exp}", 72, GOLD).move_to([2.9, 2.3, 0])
            self.play(Transform(bar2, grown(2.9, exp * 0.02, GOLD)),
                      FadeOut(count2),
                      run_time=0.7, rate_func=rate_functions.ease_in_out_cubic)
            self.play(FadeIn(new_c, scale=1.25), run_time=0.55, rate_func=ease_out_back)
            count2 = new_c
        # bracket the range, draw the baseline
        self.play(LaggedStart(*[Create(l) for l in bracket], lag_ratio=0.25),
                  run_time=1.2, rate_func=ease_out_back)
        self.play(Create(baseline), FadeIn(base_lab, shift=UP * 0.25),
                  run_time=1.35, rate_func=rate_functions.ease_out_cubic)
        # attack probes dive at the baseline and bounce off
        for px in [-4.85, 0.0, 4.85]:
            probe = Square(side_length=0.34, stroke_width=0, fill_color=RED,
                           fill_opacity=0.95).move_to([px, 2.55, 0])
            self.add(probe)
            self.play(probe.animate.move_to([px, base_y + h1 + 0.28, 0]),
                      run_time=0.8, rate_func=rate_functions.ease_in_cubic)
            bounce_dx = -0.45 if px < 0 else (0.7 if px == 0 else 0.45)
            self.play(probe.animate.move_to([px + bounce_dx, 2.35, 0]).set_fill(opacity=0.25),
                      run_time=0.75, rate_func=rate_functions.ease_out_cubic)
            self.remove(probe)
        self.play(FadeOut(lab1), FadeOut(lab2), run_time=0.5,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(payoff, shift=UP * 0.3), run_time=0.95, rate_func=ease_out_back)
        ring = self.pulse_ring([0, base_y + h1, 0], color=GREEN, r=0.5)
        self.play(Create(ring), ring.animate.scale(2.4).set_stroke(opacity=0),
                  run_time=0.95, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(VGroup(bar1, bar2).animate.shift(UP * 0.07), run_time=0.8,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(bar1, bar2).animate.shift(DOWN * 0.07), run_time=0.8,
                  rate_func=rate_functions.ease_in_out_sine)
