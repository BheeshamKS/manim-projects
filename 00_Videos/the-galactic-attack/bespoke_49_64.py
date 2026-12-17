"""Bespoke shots 49-55, 58-64 for THE GALACTIC ATTACK.
Standard: approved shots 2/3/5 and batches 9-48. 56/57 excluded
(existing zoom-timeline). Silkscreen, black, white/cyan/gold
(+red/green only where function requires), pixel field,
ease_out_back, protected zones, nameable event every 1-2s.
Durations: VO + 1.1-1.6s, verified with ffprobe.
VO: 49=30 50=19 51=29 52=21 53=19 54=18 55=12
    58=21 59=29 60=23 61=24 62=19 63=16 64=19.
"""
import random

import numpy as np
from manim import *

WHITE, MUTED, FAINT = "#E8F1FF", "#7C8DA6", "#1E2A3D"
CYAN, GOLD, RED, GREEN = "#00C2FF", "#FFD60A", "#FF5E5B", "#4DDD70"
FONT = "Silkscreen"


def ease_out_back(t):
    c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def txt(s, size=44, color=WHITE, maxw=None):
    m = Text(s, font=FONT, font_size=size * 4, color=color)
    m.scale(0.25)
    if maxw and m.width > maxw:
        m.scale(maxw / m.width)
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


def cross(cx, cy, r=0.42, color=RED):
    return VGroup(Line([cx - r, cy - r, 0], [cx + r, cy + r, 0],
                       color=color, stroke_width=12),
                  Line([cx - r, cy + r, 0], [cx + r, cy - r, 0],
                       color=color, stroke_width=12))


def check(cx, cy, color=GREEN, s=1.0):
    m = VMobject(color=color, stroke_width=14)
    m.set_points_as_corners([[cx - 0.45 * s, cy, 0],
                             [cx - 0.12 * s, cy - 0.38 * s, 0],
                             [cx + 0.55 * s, cy + 0.42 * s, 0]])
    return m


def lock_icon(cx, cy, color=GOLD, s=1.0):
    body = RoundedRectangle(corner_radius=0.08, width=0.95 * s,
                            height=0.78 * s, stroke_color=color,
                            stroke_width=6, fill_color="#0B1420",
                            fill_opacity=1).move_to([cx, cy - 0.28 * s, 0])
    shackle = Arc(radius=0.34 * s, start_angle=0, angle=PI,
                  color=color, stroke_width=8)
    shackle.move_arc_center_to([cx, cy + 0.1 * s, 0])
    shackle.set_fill(opacity=0)
    hole = Dot([cx, cy - 0.28 * s, 0], radius=0.13 * s, color=color)
    return VGroup(shackle, body, hole)


def paper(cx, cy, w, h, color=WHITE):
    return RoundedRectangle(corner_radius=0.08, width=w, height=h,
                            stroke_color=color, stroke_width=6,
                            fill_color="#0B1420", fill_opacity=1
                            ).move_to([cx, cy, 0])


def stamp(s, cx, cy, color, size=52, maxw=11.0):
    t = txt(s, size, color, maxw=maxw - 0.9)
    box = RoundedRectangle(corner_radius=0.08, width=t.width + 0.9,
                           height=t.height + 0.55, stroke_color=color,
                           stroke_width=7, fill_color="#000000",
                           fill_opacity=0.9).move_to([cx, cy, 0])
    t.move_to([cx, cy, 0])
    return VGroup(box, t)


def hero_pow(cx, cy, base_size=170, color=WHITE, exp_color=GOLD):
    base = txt("2", base_size, color)
    exp = txt("1000", int(base_size * 0.52), exp_color)
    base.move_to([cx - exp.width / 2 - 0.12, cy, 0])
    exp.move_to([cx + base.width / 2 + 0.12,
                 cy + base.height * 0.34, 0])
    return VGroup(base, exp)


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

    def ring_pulse(self, centre, color=GOLD, r=0.5, t=0.9):
        ring = self.pulse_ring(centre, color=color, r=r)
        self.play(Create(ring),
                  ring.animate.scale(2.4).set_stroke(opacity=0),
                  run_time=t, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)

    def swap_text(self, old, new, t_out=0.35, t_in=0.6):
        self.play(FadeOut(old), run_time=t_out,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(new, scale=1.3), run_time=t_in,
                  rate_func=ease_out_back)
        return new


class Shot0049Bespoke(MotionScene):
    time_scale = 1.042
    """Galactic crossing: hero 2^1000 builds over a lattice, the
    attack-cost bar steps up, breaks its bracket and escapes right;
    FAR BELOW stamp. VO 30s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(49)
        random.seed(49)

        title = txt("GALACTIC", 76, GOLD).move_to([0, 3.3, 0])
        hero = hero_pow(-2.6, 1.15, 190)
        # lattice panel, right of hero
        panel = paper(3.6, 1.15, 5.4, 3.1, CYAN)
        lat_pts = [[1.75 + c * 0.74, 0.05 + r * 0.74, 0]
                   for r in range(4) for c in range(6)]
        lat_dots = [Dot(p, radius=0.14, color=CYAN) for p in lat_pts]
        lat_lines = VGroup()
        for r in range(4):
            lat_lines.add(Line(lat_pts[r * 6], lat_pts[r * 6 + 5],
                               color=CYAN, stroke_width=4
                               ).set_stroke(opacity=0.5))
        for c in range(6):
            lat_lines.add(Line(lat_pts[c], lat_pts[18 + c],
                               color=CYAN, stroke_width=4
                               ).set_stroke(opacity=0.5))
        lat_lab = txt("LATTICE", 42, CYAN).move_to([3.6, -0.82, 0])
        # cost bar along the bottom
        bar_lab = txt("ATTACK COST", 42, WHITE, maxw=4.2).move_to([-4.2, -1.42, 0])
        track = Rectangle(width=11.6, height=0.72, stroke_color=MUTED,
                          stroke_width=5, fill_color="#0B1420",
                          fill_opacity=1).move_to([0, -2.3, 0])
        bracket = VGroup(
            Line([2.2, -1.7, 0], [2.2, -2.9, 0], color=RED,
                 stroke_width=9),
            Line([1.9, -1.7, 0], [2.5, -1.7, 0], color=RED,
                 stroke_width=9),
            Line([1.9, -2.9, 0], [2.5, -2.9, 0], color=RED,
                 stroke_width=9))
        counter = txt("2^10", 58, GOLD).move_to([4.75, -1.42, 0])

        def bar_to(right_x, color=GOLD):
            w = right_x - (-5.75)
            b = Rectangle(width=w, height=0.5, fill_color=color,
                          fill_opacity=0.95, stroke_width=0)
            b.move_to([-5.75 + w / 2, -2.3, 0])
            return b

        bar = bar_to(-4.6, CYAN)
        payoff = stamp("FAR BELOW ATTACK COST", 0, -3.36, GOLD, 44)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(hero[0], scale=1.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(hero[1], scale=1.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.ring_pulse([-2.6, 1.15, 0], GOLD, 0.8, 0.95)
        self.play(FadeIn(panel, shift=RIGHT * 0.4), FadeIn(lat_lab),
                  run_time=1.05, rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in lat_dots],
                              lag_ratio=0.035),
                  run_time=1.4, rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(l) for l in lat_lines],
                              lag_ratio=0.1),
                  run_time=1.25, rate_func=rate_functions.ease_out_cubic)
        # a runner crosses the lattice diagonally
        runner = Dot(lat_pts[0], radius=0.2, color=WHITE)
        runner.set_stroke(GOLD, width=5)
        self.add(runner)
        for idx in [7, 14, 23]:
            self.play(runner.animate.move_to(lat_pts[idx]), run_time=0.8,
                      rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeOut(runner), hero.animate.scale(1.08),
                  run_time=0.8, rate_func=ease_out_back)
        self.play(hero.animate.scale(1 / 1.08), FadeIn(bar_lab),
                  FadeIn(track), run_time=0.95, rate_func=ease_out_back)
        self.play(FadeIn(bar), FadeIn(counter, scale=1.4),
                  run_time=0.95, rate_func=ease_out_back)
        self.play(Create(bracket), run_time=1.0,
                  rate_func=rate_functions.ease_out_cubic)
        # bar steps up: 2^100, 2^500, hits the bracket
        for right_x, lab in [(-2.4, "2^100"), (0.2, "2^500"),
                             (2.05, "2^900")]:
            self.play(Transform(bar, bar_to(right_x, CYAN)), run_time=1.15,
                      rate_func=ease_out_back)
            counter = self.swap_text(
                counter, txt(lab, 58, GOLD).move_to([4.75, -1.42, 0]),
                0.3, 0.55)
        # bracket shakes, cracks, bar escapes through it
        for dxs in [0.08, -0.12, 0.06, 0]:
            self.play(bracket.animate.shift(RIGHT * dxs), run_time=0.3,
                      rate_func=rate_functions.ease_in_out_sine)
        self.play(Transform(bar, bar_to(5.5, GOLD)),
                  bracket.animate.set_stroke(RED, width=4).set_opacity(0.35),
                  run_time=1.5, rate_func=ease_out_back)
        counter = self.swap_text(
            counter, txt("2^1000", 64, GOLD).move_to([4.7, -1.42, 0]),
            0.3, 0.6)
        arrow = Arrow([5.6, -2.3, 0], [6.35, -2.3, 0], color=GOLD,
                      stroke_width=10, buff=0)
        self.play(Create(arrow), run_time=0.85,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(payoff, scale=1.12), run_time=1.05,
                  rate_func=ease_out_back)
        self.ring_pulse([5.5, -2.3, 0], GOLD, 0.45, 0.9)
        self.play(hero.animate.scale(1.1), title.animate.scale(1.06),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        self.play(hero.animate.scale(1 / 1.1),
                  title.animate.scale(1 / 1.06),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(*lat_dots).animate.shift(UP * 0.08),
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(*lat_dots).animate.shift(DOWN * 0.08),
                  run_time=0.6, rate_func=rate_functions.ease_in_out_sine)


class Shot0050Bespoke(MotionScene):
    time_scale = 0.960
    """Galaxy resources: a small qubit grid multiplies into a galaxy
    field of squares; thousands today vs billions needed. VO 19s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(50)
        random.seed(50)

        title = txt("QUBITS TODAY", 60, WHITE).move_to([0, 3.3, 0])
        # starting 4x3 qubit grid, left
        cells = []
        for r in range(3):
            for c in range(4):
                sq = Square(side_length=0.62, stroke_color=CYAN,
                            stroke_width=5, fill_color="#0B1420",
                            fill_opacity=1)
                sq.move_to([-5.3 + c * 0.85, 1.35 - r * 0.85, 0])
                dot = Square(side_length=0.22, stroke_width=0,
                             fill_color=CYAN, fill_opacity=0.95)
                dot.move_to(sq.get_center())
                cells.append(VGroup(sq, dot))
        today = txt("THOUSANDS", 58, CYAN, maxw=5.2).move_to([-3.8, -1.55, 0])
        need_lab = txt("NEEDED", 44, GOLD).move_to([3.8, 2.55, 0])
        billions = txt("BILLIONS", 76, GOLD).move_to([3.8, 1.75, 0])
        # galaxy spiral of pixel squares, right/bottom
        galaxy = VGroup()
        for i in range(90):
            t = i / 90
            ang = t * 5.2 * PI
            rad = 0.25 + 2.5 * t
            x = 3.55 + rad * np.cos(ang) * 1.25
            y = -0.85 + rad * np.sin(ang) * 0.62
            if x > 6.85 or y < -3.6:
                continue
            s = random.choice([0.09, 0.13, 0.18])
            galaxy.add(Square(side_length=s, stroke_width=0,
                              fill_color=random.choice([WHITE, CYAN, GOLD]),
                              fill_opacity=random.uniform(0.5, 1.0))
                       .move_to([x, y, 0]))
        core = Dot([3.55, -0.85, 0], radius=0.3, color=GOLD)
        payoff = stamp("GALAXY RESOURCES", -2.4, -3.2, GOLD, 52,
                       maxw=8.4)
        vs = txt("vs", 56, MUTED).move_to([-0.85, 0.5, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(c, scale=0.4) for c in cells],
                              lag_ratio=0.09),
                  run_time=1.4, rate_func=ease_out_back)
        self.play(FadeIn(today, scale=1.35), run_time=1.0,
                  rate_func=ease_out_back)
        # grid pulses as one small machine
        self.play(VGroup(*cells).animate.scale(1.07), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(*cells).animate.scale(1 / 1.07), FadeIn(vs),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeIn(need_lab, shift=UP * 0.25), run_time=0.9,
                  rate_func=ease_out_back)
        self.play(FadeIn(billions, scale=1.22), run_time=1.1,
                  rate_func=ease_out_back)
        # galaxy builds in three waves
        sqs = list(galaxy)
        third = len(sqs) // 3
        for w in range(3):
            wave = sqs[w * third:(w + 1) * third] if w < 2 else sqs[2 * third:]
            self.play(LaggedStart(*[FadeIn(s, scale=0.3) for s in wave],
                                  lag_ratio=0.04),
                      run_time=1.3, rate_func=ease_out_back)
        self.play(FadeIn(core, scale=1.8), run_time=0.9,
                  rate_func=ease_out_back)
        self.ring_pulse([3.55, -0.85, 0], GOLD, 0.6, 0.95)
        # the today grid shrinks by comparison
        self.play(VGroup(*cells).animate.scale(0.82),
                  today.animate.scale(0.92),
                  run_time=1.0, rate_func=ease_out_back)
        self.play(FadeIn(payoff, scale=1.12), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(galaxy.animate.rotate(6 * DEGREES,
                                        about_point=[3.55, -0.85, 0]),
                  run_time=1.1, rate_func=rate_functions.ease_in_out_sine)
        self.play(galaxy.animate.rotate(-6 * DEGREES,
                                        about_point=[3.55, -0.85, 0]),
                  billions.animate.scale(1.1),
                  run_time=1.0, rate_func=rate_functions.ease_in_out_sine)
        self.play(billions.animate.scale(1 / 1.1), run_time=0.65,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(galaxy.animate.rotate(10 * DEGREES,
                                        about_point=[3.55, -0.85, 0]),
                  VGroup(*cells).animate.scale(0.88),
                  run_time=1.15, rate_func=rate_functions.ease_in_out_sine)
        self.ring_pulse([3.55, -0.85, 0], GOLD, 0.85, 0.95)
        self.play(today.animate.scale(1.12), run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(today.animate.scale(1 / 1.12), run_time=0.6,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0051Bespoke(MotionScene):
    time_scale = 1.062
    """RSA falls first ladder: rungs build diagonally, a climber
    reaches RSA and it breaks/falls; the lattice rung sits far
    beyond a long bracket. VO 29s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(51)

        title = txt("WHO FALLS FIRST?", 60, WHITE).move_to([0, 3.35, 0])
        # ladder rails diagonal from bottom-left to top-right
        rail_a = Line([-6.1, -2.9, 0], [4.6, 1.9, 0], color=MUTED,
                      stroke_width=10)
        rail_b = Line([-5.15, -3.35, 0], [5.55, 1.45, 0], color=MUTED,
                      stroke_width=10)
        # rung centres along the ladder
        rung_pts = []
        for i in range(8):
            t = i / 7
            rung_pts.append([-5.62 + 10.7 * t, -3.12 + 4.8 * t, 0])
        rungs = []
        for p in rung_pts:
            r = Line([p[0] - 0.42, p[1] + 0.22, 0],
                     [p[0] + 0.42, p[1] - 0.22, 0],
                     color=WHITE, stroke_width=12)
            rungs.append(r)
        rsa_lab = txt("RSA", 72, RED).move_to([-4.3, -0.85, 0])
        rsa_lock = lock_icon(-5.62, -2.15, RED, 1.15)
        lat_lab = txt("LATTICES", 56, CYAN, maxw=4.2).move_to([4.4, 2.45, 0])
        lat_lock = lock_icon(5.08, 1.15, CYAN, 1.25)
        climber = Dot(rung_pts[0], radius=0.24, color=GOLD)
        climber.set_stroke(WHITE, width=5)
        falls = stamp("RSA FALLS FIRST", -3.0, 1.15, RED, 48, maxw=7.0)
        far = txt("FAR LATER", 64, CYAN).move_to([2.1, -2.95, 0])
        # distance bracket from RSA rung to lattice rung, below ladder
        bracket = VGroup(
            Line([-4.1, -2.35, 0], [3.9, 0.35, 0], color=CYAN,
                 stroke_width=6),
            Line([-4.1, -2.35, 0], [-3.95, -2.05, 0], color=CYAN,
                 stroke_width=6),
            Line([3.9, 0.35, 0], [3.75, 0.65, 0], color=CYAN,
                 stroke_width=6))

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(Create(rail_a), Create(rail_b), run_time=1.4,
                  rate_func=rate_functions.ease_out_cubic)
        for i, r in enumerate(rungs):
            self.play(FadeIn(r, scale=0.5), run_time=0.62,
                      rate_func=ease_out_back)
        self.play(FadeIn(rsa_lock, scale=1.5), FadeIn(rsa_lab),
                  run_time=1.05, rate_func=ease_out_back)
        self.play(FadeIn(lat_lock, scale=1.5), FadeIn(lat_lab),
                  run_time=1.05, rate_func=ease_out_back)
        # climber steps up the first rungs
        self.add(climber)
        for i in [1, 2]:
            self.play(climber.animate.move_to(rung_pts[i]), run_time=0.95,
                      rate_func=rate_functions.ease_in_out_cubic)
        # back down to RSA: that is the one in reach
        self.play(climber.animate.move_to(rung_pts[0]), run_time=1.1,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.ring_pulse(rung_pts[0], RED, 0.45, 0.9)
        # RSA rung cracks: halves split and fall
        half_l = Line([rung_pts[0][0] - 0.42, rung_pts[0][1] + 0.22, 0],
                      [rung_pts[0][0], rung_pts[0][1], 0],
                      color=RED, stroke_width=10)
        half_r = Line([rung_pts[0][0], rung_pts[0][1], 0],
                      [rung_pts[0][0] + 0.42, rung_pts[0][1] - 0.22, 0],
                      color=RED, stroke_width=10)
        self.remove(rungs[0])
        self.add(half_l, half_r)
        self.play(half_l.animate.shift(LEFT * 0.3 + DOWN * 0.32)
                  .rotate(-28 * DEGREES),
                  half_r.animate.shift(RIGHT * 0.3 + DOWN * 0.32)
                  .rotate(28 * DEGREES),
                  climber.animate.shift(DOWN * 0.35),
                  run_time=1.25, rate_func=ease_out_back)
        self.play(Create(cross(-5.62, -2.15, 0.55)), run_time=0.9,
                  rate_func=ease_out_back)
        self.play(FadeIn(falls, scale=1.12), run_time=1.05,
                  rate_func=ease_out_back)
        # climber looks up the long ladder, tries two more rungs, stops
        self.play(climber.animate.move_to(rung_pts[1]), run_time=0.95,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.play(climber.animate.move_to(rung_pts[2]), run_time=0.95,
                  rate_func=rate_functions.ease_in_out_cubic)
        for dxs in [0.07, -0.1, 0.05, 0]:
            self.play(climber.animate.shift(RIGHT * dxs), run_time=0.3,
                      rate_func=rate_functions.ease_in_out_sine)
        # distance bracket draws the whole way to lattices
        self.play(Create(bracket), run_time=1.5,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(far, scale=1.4), run_time=1.05,
                  rate_func=ease_out_back)
        self.ring_pulse([5.08, 1.15, 0], CYAN, 0.55, 0.95)
        self.play(lat_lock.animate.scale(1.12), lat_lab.animate.scale(1.08),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        self.play(lat_lock.animate.scale(1 / 1.12),
                  lat_lab.animate.scale(1 / 1.08),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(climber.animate.move_to(rung_pts[3]), run_time=1.0,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.play(climber.animate.move_to(rung_pts[2]), run_time=0.9,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.play(far.animate.scale(1.12), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(far.animate.scale(1 / 1.12), run_time=0.65,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0052Bespoke(MotionScene):
    time_scale = 0.980
    """Confidence lowered: gauge needle starts near max, drops in
    steps but stays in the high zone; LOWERED stamp. VO 21s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(52)

        title = txt("CONFIDENCE", 68, WHITE).move_to([0, 3.35, 0])
        cx, cy, rad = -2.35, -0.35, 2.9
        # gauge zones: red low, gold mid, green high (left to right)
        zones = []
        for start, sweep, col in [(180, 55, RED), (125, 50, GOLD),
                                  (75, 75, GREEN)]:
            arc = Arc(radius=rad, start_angle=start * DEGREES,
                      angle=-sweep * DEGREES, color=col, stroke_width=26)
            arc.move_arc_center_to([cx, cy, 0])
            arc.set_fill(opacity=0)
            zones.append(arc)
        hub = Dot([cx, cy, 0], radius=0.24, color=WHITE)
        needle = Line([cx, cy, 0],
                       [cx + 2.45 * np.cos(18 * DEGREES),
                        cy + 2.45 * np.sin(18 * DEGREES), 0],
                       color=WHITE, stroke_width=12)
        low_lab = txt("LOW", 42, RED).move_to([cx - 3.15, cy - 0.55, 0])
        high_lab = txt("HIGH", 42, GREEN).move_to([cx + 3.15, cy - 0.55, 0])
        lock = lock_icon(4.4, 0.95, CYAN, 2.2)
        strong = txt("STILL AMONG", 48, CYAN, maxw=4.35).move_to([4.3, -0.85, 0])
        strong2 = txt("THE STRONGEST", 48, CYAN, maxw=4.35).move_to(
            [4.3, -1.6, 0])
        payoff = stamp("CONFIDENCE LOWERED", -1.9, -3.25, GOLD, 48,
                       maxw=9.6)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        for z in zones:
            self.play(Create(z), run_time=0.95,
                      rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(low_lab), FadeIn(high_lab), FadeIn(hub),
                  run_time=0.9, rate_func=ease_out_back)
        self.play(FadeIn(needle, scale=0.6), run_time=1.0,
                  rate_func=ease_out_back)
        self.ring_pulse([cx + 2.45 * np.cos(18 * DEGREES),
                         cy + 2.45 * np.sin(18 * DEGREES), 0],
                        GREEN, 0.4, 0.9)
        self.play(FadeIn(lock, scale=1.5), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(FadeIn(strong, shift=UP * 0.25), run_time=0.95,
                  rate_func=ease_out_back)
        self.play(FadeIn(strong2, shift=UP * 0.25), run_time=0.95,
                  rate_func=ease_out_back)
        # needle drops in three steps, stays in green
        for ang in [16, 15, 17]:
            self.play(Rotate(needle, angle=ang * DEGREES,
                             about_point=[cx, cy, 0]),
                      run_time=1.05, rate_func=ease_out_back)
            self.play(Rotate(needle, angle=-4 * DEGREES,
                             about_point=[cx, cy, 0]),
                      run_time=0.55, rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeIn(payoff, scale=1.12), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(Create(check(4.4, -2.6, s=0.9)), run_time=0.9,
                  rate_func=ease_out_back)
        self.play(lock.animate.scale(1.1), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(lock.animate.scale(1 / 1.1),
                  Rotate(needle, angle=6 * DEGREES,
                         about_point=[cx, cy, 0]),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(Rotate(needle, angle=-6 * DEGREES,
                         about_point=[cx, cy, 0]),
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)
        self.play(strong.animate.scale(1.12), strong2.animate.scale(1.12),
                  run_time=0.85, rate_func=ease_out_back)
        self.play(strong.animate.scale(1 / 1.12),
                  strong2.animate.scale(1 / 1.12),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.ring_pulse([4.4, 0.95, 0], CYAN, 0.75, 0.9)
        self.play(Rotate(needle, angle=5 * DEGREES,
                         about_point=[cx, cy, 0]),
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)
        self.play(Rotate(needle, angle=-5 * DEGREES,
                         about_point=[cx, cy, 0]),
                  run_time=0.6, rate_func=rate_functions.ease_in_out_sine)


class Shot0053Bespoke(MotionScene):
    time_scale = 1.047
    """Attack will improve: cost curve creeps down in ghost steps
    toward a question-mark horizon; how far is unknown. VO 19s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(53)

        title = txt("THE ATTACK WILL IMPROVE", 54, WHITE, maxw=12.6)
        title.move_to([0, 3.35, 0])
        ax_x = Arrow([-6.0, -2.5, 0], [6.55, -2.5, 0], color=MUTED,
                     stroke_width=7, buff=0)
        ax_y = Arrow([-6.0, -2.5, 0], [-6.0, 2.45, 0], color=MUTED,
                     stroke_width=7, buff=0)
        lab_x = txt("TIME", 40, MUTED).move_to([5.75, -3.05, 0])

        def curve(drop, color, opacity=1.0, width=9):
            pts = []
            for i in range(41):
                t = i / 40
                pts.append([-5.6 + 8.6 * t,
                            1.75 - drop - 2.6 * t ** 1.6, 0])
            m = VMobject(color=color, stroke_width=width)
            m.set_points_smoothly([np.array(p) for p in pts])
            m.set_fill(opacity=0).set_stroke(opacity=opacity)
            return m, pts

        curves = [curve(0, RED), curve(0.55, GOLD), curve(1.1, CYAN)]
        step_labs = ["TODAY", "BETTER", "BETTER STILL"]
        # dashed projection into fog of question marks
        proj = DashedLine([3.0, -1.95, 0], [6.1, -2.35, 0], color=MUTED,
                          stroke_width=7)
        qs = [txt("?", s, GOLD).move_to([x, y, 0])
              for s, x, y in [(80, 4.2, -0.15), (105, 5.15, -0.85),
                              (130, 6.0, 0.2), (90, 4.6, -1.55)]]
        payoff = stamp("HOW FAR? UNKNOWN", -2.35, -3.32, GOLD, 48,
                       maxw=8.8)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(Create(ax_x), Create(ax_y), FadeIn(lab_x),
                  run_time=1.15, rate_func=rate_functions.ease_out_cubic)
        for i, ((c, pts), lab) in enumerate(zip(curves, step_labs)):
            self.play(Create(c), run_time=1.35,
                      rate_func=rate_functions.ease_in_out_cubic)
            tag = txt(lab, 40, [RED, GOLD, CYAN][i], maxw=3.5)
            tag.move_to([4.75, 2.35 - i * 0.62, 0])
            tip = Dot(pts[-1], radius=0.2, color=[RED, GOLD, CYAN][i])
            tip.set_stroke(WHITE, width=4)
            self.play(FadeIn(tag, shift=RIGHT * 0.3), FadeIn(tip, scale=0.5),
                      run_time=0.9, rate_func=ease_out_back)
            if i:
                prev = curves[i - 1][0]
                self.play(prev.animate.set_stroke(opacity=0.35),
                          run_time=0.6,
                          rate_func=rate_functions.ease_in_out_sine)
        # creeping arrow along the newest curve
        creep = Arrow([1.2, -1.15, 0], [2.75, -1.8, 0], color=CYAN,
                      stroke_width=10, buff=0)
        self.play(Create(creep), run_time=0.95,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(Create(proj), run_time=1.05,
                  rate_func=rate_functions.ease_out_cubic)
        for q in qs:
            self.play(FadeIn(q, scale=1.35), run_time=0.72,
                      rate_func=ease_out_back)
        self.play(FadeIn(payoff, scale=1.12), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(VGroup(*qs).animate.shift(UP * 0.14), run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(*qs).animate.shift(DOWN * 0.14),
                  creep.animate.shift(RIGHT * 0.22 + DOWN * 0.08),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(creep.animate.shift(LEFT * 0.22 + UP * 0.08),
                  run_time=0.6, rate_func=rate_functions.ease_in_out_sine)
        self.ring_pulse([3.0, -1.95, 0], CYAN, 0.45, 0.9)


class Shot0054Bespoke(MotionScene):
    time_scale = 1.039
    """Unstructured reinforced: random cloud wobbles, an attack
    arrow bounces off, shield arcs and braces build around it;
    STRENGTHENED stamp. VO 18s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(54)
        random.seed(54)

        title = txt("UNSTRUCTURED", 68, GOLD).move_to([0, 3.35, 0])
        cx, cy = -1.6, -0.38
        cloud_pts = []
        while len(cloud_pts) < 26:
            x = cx + random.uniform(-2.5, 2.5)
            y = cy + random.uniform(-1.75, 1.75)
            if ((x - cx) / 2.6) ** 2 + ((y - cy) / 1.85) ** 2 < 1:
                cloud_pts.append([x, y, 0])
        cloud_dots = [Dot(p, radius=random.uniform(0.13, 0.23), color=GOLD)
                      for p in cloud_pts]
        cloud_lines = VGroup()
        for i in range(0, 24, 2):
            cloud_lines.add(Line(cloud_pts[i], cloud_pts[i + 1],
                                 color=GOLD, stroke_width=4
                                 ).set_stroke(opacity=0.45))
        frodo = txt("FrodoKEM", 52, WHITE).move_to([4.65, 1.85, 0])
        frodo_sub = txt("NO NEAT PATTERN", 38, MUTED, maxw=4.2)
        frodo_sub.move_to([4.55, 1.05, 0])
        attack = Arrow([6.0, -1.7, 0], [2.35, -0.95, 0], color=RED,
                       stroke_width=11, buff=0)
        attack_lab = txt("ATTACK", 44, RED).move_to([5.0, -2.3, 0])
        # shield: two arcs + brace struts around the cloud
        shield_r = Arc(radius=3.05, start_angle=-62 * DEGREES,
                       angle=124 * DEGREES, color=GREEN, stroke_width=13)
        shield_r.move_arc_center_to([cx, cy, 0]).set_fill(opacity=0)
        shield_l = Arc(radius=3.05, start_angle=118 * DEGREES,
                       angle=124 * DEGREES, color=GREEN, stroke_width=13)
        shield_l.move_arc_center_to([cx, cy, 0]).set_fill(opacity=0)
        struts = VGroup()
        for ang in [40, 90, 140, 220, 270, 320]:
            a = ang * DEGREES
            struts.add(Line([cx + 2.55 * np.cos(a), cy + 2.55 * np.sin(a), 0],
                            [cx + 3.05 * np.cos(a), cy + 3.05 * np.sin(a), 0],
                            color=GREEN, stroke_width=9))
        payoff = stamp("STRENGTHENED", 3.5, -3.28, GREEN, 50, maxw=6.2)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in cloud_dots],
                              lag_ratio=0.045),
                  run_time=1.35, rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(l) for l in cloud_lines],
                              lag_ratio=0.1),
                  run_time=1.2, rate_func=rate_functions.ease_out_cubic)
        # cloud wobbles irregularly: no pattern to grab
        self.play(*[d.animate.shift([random.uniform(-0.18, 0.18),
                                     random.uniform(-0.18, 0.18), 0])
                    for d in cloud_dots],
                  run_time=1.0, rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeIn(frodo, shift=UP * 0.25), run_time=0.95,
                  rate_func=ease_out_back)
        self.play(FadeIn(frodo_sub), run_time=0.85,
                  rate_func=ease_out_back)
        # attack arrow lunges and bounces off the cloud edge
        self.play(Create(attack), FadeIn(attack_lab), run_time=1.0,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(attack.animate.shift(LEFT * 0.55 + UP * 0.14),
                  run_time=0.7, rate_func=rate_functions.ease_in_cubic)
        self.play(attack.animate.shift(RIGHT * 0.8 - UP * 0.3)
                  .set_opacity(0.45),
                  run_time=0.95, rate_func=ease_out_back)
        self.play(Create(cross(5.0, -1.15, 0.42)), run_time=0.85,
                  rate_func=ease_out_back)
        # shield builds around it
        self.play(Create(shield_r), run_time=1.2,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(Create(shield_l), run_time=1.2,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(LaggedStart(*[Create(s) for s in struts], lag_ratio=0.16),
                  run_time=1.25, rate_func=ease_out_back)
        self.play(FadeIn(payoff, scale=1.12), run_time=1.05,
                  rate_func=ease_out_back)
        self.ring_pulse([cx, cy, 0], GREEN, 0.7, 0.95)
        self.play(VGroup(*cloud_dots).animate.scale(1.06,
                                                     about_point=[cx, cy, 0]),
                  run_time=0.75, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(*cloud_dots).animate.scale(1 / 1.06,
                                                     about_point=[cx, cy, 0]),
                  title.animate.scale(1.06),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(title.animate.scale(1 / 1.06),
                  VGroup(shield_r, shield_l).animate.scale(
                      1.04, about_point=[cx, cy, 0]),
                  run_time=0.75, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(shield_r, shield_l).animate.scale(
                      1 / 1.04, about_point=[cx, cy, 0]),
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)


class Shot0055Bespoke(MotionScene):
    time_scale = 0.942
    """Back to the blank: WHICH ALGORITHM? over an empty answer box;
    cursor blinks, dots type and erase, box stays blank. VO 12s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(55)

        title = txt("WHICH ALGORITHM?", 64, WHITE, maxw=12.4)
        title.move_to([0, 2.95, 0])
        box = paper(0, 0.35, 9.2, 2.7, GOLD)
        cursor = Rectangle(width=0.16, height=1.15, fill_color=GOLD,
                           fill_opacity=1, stroke_width=0)
        cursor.move_to([-3.9, 0.35, 0])
        dots = [Dot([-2.9 + i * 0.85, 0.35, 0], radius=0.21, color=MUTED)
                for i in range(3)]
        qs = [txt("?", s, GOLD).move_to([x, y, 0])
              for s, x, y in [(120, -5.7, 1.55), (95, 5.65, 1.7),
                              (80, 5.95, -0.75)]]
        payoff = stamp("STILL BLANK", 0, -2.75, GOLD, 56)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(FadeIn(box, scale=0.85), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(cursor), run_time=0.7, rate_func=ease_out_back)
        for _ in range(2):
            self.play(cursor.animate.set_opacity(0), run_time=0.5,
                      rate_func=rate_functions.ease_in_out_sine)
            self.play(cursor.animate.set_opacity(1), run_time=0.5,
                      rate_func=rate_functions.ease_in_out_sine)
        # something almost gets typed, then erased
        for d in dots:
            self.play(FadeIn(d, scale=1.7), run_time=0.62,
                      rate_func=ease_out_back)
        self.play(cursor.animate.shift(RIGHT * 2.9), run_time=0.8,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.play(*[FadeOut(d) for d in dots],
                  cursor.animate.shift(LEFT * 2.9),
                  run_time=0.9, rate_func=rate_functions.ease_in_cubic)
        for q in qs:
            self.play(FadeIn(q, scale=1.8), run_time=0.68,
                      rate_func=ease_out_back)
        self.play(FadeIn(payoff, scale=1.4), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(cursor.animate.set_opacity(0), run_time=0.5,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(cursor.animate.set_opacity(1),
                  box.animate.set_stroke(GOLD, width=11),
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)
        self.play(box.animate.set_stroke(GOLD, width=6),
                  VGroup(*qs).animate.shift(UP * 0.12),
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(*qs).animate.shift(DOWN * 0.12), run_time=0.55,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0058Bespoke(MotionScene):
    time_scale = 1.037
    """Why theoretical moves the schedule: migration bar fills over
    years while the arrival marker jitters, unknown, above it.
    VO 21s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(58)

        title = txt("WHY MOVE THE SCHEDULE?", 56, WHITE, maxw=12.6)
        title.move_to([0, 3.35, 0])
        # arrival track (top)
        arr_lab = txt("ARRIVAL", 44, RED, maxw=3.5).move_to([-5.15, 1.95, 0])
        arr_track = DashedLine([-3.9, 1.95, 0], [6.2, 1.95, 0],
                               color=MUTED, stroke_width=6)
        marker = VGroup(
            Polygon([-0.42, 0.42, 0], [0.42, 0.42, 0], [0, -0.42, 0],
                    stroke_color=RED, stroke_width=6, fill_color=RED,
                    fill_opacity=0.9),
            txt("?", 72, RED).move_to([0, 0.78, 0]))
        marker.move_to([3.4, 1.95, 0])
        unknown = txt("UNKNOWN", 46, RED).move_to([5.15, 0.85, 0])
        # migration track (bottom): segmented years bar
        mig_lab = txt("MIGRATION", 44, CYAN, maxw=3.9).move_to([-4.7, -0.35, 0])
        segs = []
        for i in range(10):
            seg = Rectangle(width=0.92, height=0.85, stroke_color=MUTED,
                            stroke_width=4, fill_color="#0B1420",
                            fill_opacity=1)
            seg.move_to([-3.55 + i * 1.03, -1.55, 0])
            segs.append(seg)
        years = txt("TAKES YEARS", 52, CYAN).move_to([0.9, -2.75, 0])
        flag = VGroup(Line([6.2, -2.15, 0], [6.2, -0.75, 0], color=GREEN,
                           stroke_width=8),
                      Polygon([6.2, -0.75, 0], [6.2, -1.3, 0],
                              [5.55, -1.02, 0], stroke_color=GREEN,
                              stroke_width=5, fill_color=GREEN,
                              fill_opacity=0.95))
        payoff = stamp("START BEFORE IT LANDS", 0.4, -3.3, GOLD, 44,
                       maxw=10.4)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(FadeIn(mig_lab, shift=LEFT * 0.3),
                  LaggedStart(*[FadeIn(s, scale=0.5) for s in segs],
                              lag_ratio=0.1),
                  run_time=1.45, rate_func=ease_out_back)
        self.play(FadeIn(flag, shift=UP * 0.3), run_time=0.9,
                  rate_func=ease_out_back)
        # migration fills slowly, two segments at a time
        for pair in [(0, 1), (2, 3), (4, 5)]:
            self.play(*[segs[i].animate.set_fill(CYAN, opacity=0.9)
                        for i in pair],
                      run_time=1.05, rate_func=ease_out_back)
        self.play(FadeIn(years, shift=UP * 0.25), run_time=0.95,
                  rate_func=ease_out_back)
        # arrival track appears above, marker drops in unknown
        self.play(FadeIn(arr_lab, shift=LEFT * 0.3), Create(arr_track),
                  run_time=1.1, rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(marker, shift=DOWN * 0.6), run_time=1.0,
                  rate_func=ease_out_back)
        self.play(FadeIn(unknown, scale=1.35), run_time=0.95,
                  rate_func=ease_out_back)
        # marker jitters: could land anywhere, even early
        for x in [0.6, 4.9, 1.8, 3.4]:
            self.play(marker.animate.move_to([x, 1.95, 0]),
                      unknown.animate.move_to([min(x + 1.75, 5.25), 0.85, 0]),
                      run_time=0.95,
                      rate_func=rate_functions.ease_in_out_cubic)
        # migration keeps filling under the uncertainty
        for pair in [(6, 7), (8, 9)]:
            self.play(*[segs[i].animate.set_fill(CYAN, opacity=0.9)
                        for i in pair],
                      run_time=1.0, rate_func=ease_out_back)
        self.play(Create(check(6.0, -2.8, s=0.8)), run_time=0.85,
                  rate_func=ease_out_back)
        self.play(FadeOut(years), run_time=0.4,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(payoff, scale=1.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(marker.animate.move_to([2.2, 1.95, 0]),
                  unknown.animate.move_to([3.95, 0.85, 0]),
                  run_time=0.9, rate_func=rate_functions.ease_in_out_cubic)
        self.play(marker.animate.move_to([3.4, 1.95, 0]),
                  unknown.animate.move_to([5.15, 0.85, 0]),
                  run_time=0.85, rate_func=rate_functions.ease_in_out_cubic)
        self.play(marker.animate.move_to([1.4, 1.95, 0]),
                  unknown.animate.move_to([3.15, 0.85, 0]),
                  run_time=0.85, rate_func=rate_functions.ease_in_out_cubic)


class Shot0059Bespoke(MotionScene):
    time_scale = 1.040
    """Secure means tested: NOT PROVEN crossed, a hammer tests the
    lock with sparks, then its module swaps; three statements.
    VO 29s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(59)

        lock = lock_icon(-3.6, 0.35, GOLD, 3.1)
        line1 = txt("SECURE IS", 56, WHITE).move_to([3.15, 2.55, 0])
        proven = txt("NOT PROVEN", 72, RED, maxw=6.2).move_to([3.15, 1.6, 0])
        tested = txt("TESTED", 88, GREEN, maxw=5.1).move_to([3.15, 0.35, 0])
        change = txt("BE ABLE TO CHANGE", 52, CYAN, maxw=6.0)
        change.move_to([3.15, -1.15, 0])
        payoff = stamp("SECURE = TESTED + CHANGEABLE", 0, -3.35, GOLD, 40,
                       maxw=12.2)
        # hammer: head + handle, pivot at grip end
        hammer = VGroup(
            Rectangle(width=1.5, height=0.62, stroke_color=WHITE,
                       stroke_width=6, fill_color="#0B1420",
                       fill_opacity=1).move_to([-2.15, 2.3, 0]),
            Line([-1.75, 2.15, 0], [-0.55, 1.0, 0], color=GOLD,
                 stroke_width=13))
        sparks = VGroup()
        for ang in [35, 80, 125, 170]:
            a = ang * DEGREES
            sparks.add(Line([-3.6 + 1.35 * np.cos(a),
                             0.75 + 1.35 * np.sin(a), 0],
                            [-3.6 + 1.85 * np.cos(a),
                             0.75 + 1.85 * np.sin(a), 0],
                            color=GOLD, stroke_width=8))
        swap_mod = paper(-3.6, -2.35, 3.0, 0.85, CYAN)
        swap_lab = txt("NEW MODULE", 36, CYAN, maxw=2.7).move_to([-3.6, -2.35, 0])
        old_mod = paper(-3.6, -2.35, 3.0, 0.85, MUTED)
        old_lab = txt("OLD MODULE", 36, MUTED, maxw=2.7).move_to([-3.6, -2.35, 0])

        self.play(FadeIn(lock, scale=1.4), run_time=1.15,
                  rate_func=ease_out_back)
        self.play(FadeIn(line1, shift=UP * 0.25), run_time=0.95,
                  rate_func=ease_out_back)
        self.play(FadeIn(proven, scale=1.4), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(Create(cross(3.15, 1.6, 0.62)), run_time=0.9,
                  rate_func=ease_out_back)
        # lock shakes: no proof stamp exists
        for dxs in [0.09, -0.13, 0.07, 0]:
            self.play(lock.animate.shift(RIGHT * dxs), run_time=0.32,
                      rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeIn(hammer, scale=0.7), run_time=0.95,
                  rate_func=ease_out_back)
        # hammer strikes three times, sparks each time
        for i in range(3):
            self.play(Rotate(hammer, angle=26 * DEGREES,
                             about_point=[-0.55, 1.0, 0]),
                      run_time=0.62,
                      rate_func=rate_functions.ease_in_cubic)
            self.play(LaggedStart(*[Create(s) for s in sparks],
                                  lag_ratio=0.12),
                      lock.animate.shift(DOWN * 0.07),
                      run_time=0.62, rate_func=ease_out_back)
            self.play(FadeOut(sparks),
                      Rotate(hammer, angle=-26 * DEGREES,
                             about_point=[-0.55, 1.0, 0]),
                      lock.animate.shift(UP * 0.07),
                      run_time=0.68,
                      rate_func=rate_functions.ease_in_out_sine)
            sparks = sparks.copy()
        self.play(FadeIn(tested, scale=1.45), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(Create(check(6.15, 0.35, s=0.8)), run_time=0.85,
                  rate_func=ease_out_back)
        self.play(FadeOut(hammer), FadeIn(old_mod), FadeIn(old_lab),
                  run_time=0.95, rate_func=ease_out_back)
        # module swaps out, new one in
        self.play(VGroup(old_mod, old_lab).animate
                  .shift(LEFT * 1.4).set_opacity(0),
                  run_time=0.95, rate_func=rate_functions.ease_in_cubic)
        swap_mod.shift(RIGHT * 1.4).set_opacity(0)
        swap_lab.shift(RIGHT * 1.4).set_opacity(0)
        self.add(swap_mod, swap_lab)
        self.play(swap_mod.animate.shift(LEFT * 1.4).set_opacity(1),
                  swap_lab.animate.shift(LEFT * 1.4).set_opacity(1),
                  run_time=0.95, rate_func=ease_out_back)
        self.play(FadeIn(change, scale=1.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.ring_pulse([-3.6, 0.35, 0], CYAN, 0.8, 0.95)
        self.play(FadeIn(payoff, scale=1.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(lock.animate.scale(1.08), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(lock.animate.scale(1 / 1.08), tested.animate.scale(1.1),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(tested.animate.scale(1 / 1.1), run_time=0.6,
                  rate_func=rate_functions.ease_in_out_sine)
        # statements re-highlight in turn; swap arrows cycle by the lock
        for word in [proven, tested, change]:
            self.play(word.animate.scale(1.1), run_time=0.8,
                      rate_func=ease_out_back)
            self.play(word.animate.scale(1 / 1.1), run_time=0.6,
                      rate_func=rate_functions.ease_in_out_sine)
        cyc = VGroup(
            Arrow([-1.55, -1.55, 0], [-0.35, -1.55, 0], color=CYAN,
                  stroke_width=10, buff=0),
            Arrow([-0.35, -2.1, 0], [-1.55, -2.1, 0], color=CYAN,
                  stroke_width=10, buff=0))
        self.play(Create(cyc[0]), Create(cyc[1]), run_time=0.95,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(cyc.animate.shift(RIGHT * 0.3), run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(cyc.animate.shift(LEFT * 0.3), run_time=0.9,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0060Bespoke(MotionScene):
    time_scale = 1.125
    """Agility and hybrid: lock modules swap fast against a spinning
    clock, then two locks link as a hybrid. VO 23s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(60)

        title = txt("CRYPTO AGILITY", 64, WHITE, maxw=12.4)
        title.move_to([0, 3.35, 0])
        slot = paper(-2.9, 0.35, 4.6, 3.6, MUTED)
        slot_lab = txt("SWAP FAST", 48, CYAN).move_to([-2.9, -2.35, 0])
        def make_mod(letter, col):
            return VGroup(lock_icon(-2.9, 0.85, col, 1.7),
                          txt(letter, 64, col).move_to([-2.9, -0.82, 0]))
        # clock, right
        clock_c = [3.6, 0.75, 0]
        clock = Circle(radius=1.55, stroke_color=WHITE, stroke_width=8,
                       fill_color="#0B1420", fill_opacity=1)
        clock.move_to(clock_c)
        ticks = VGroup()
        for i in range(12):
            a = i * PI / 6
            ticks.add(Line([3.6 + 1.28 * np.cos(a), 0.75 + 1.28 * np.sin(a), 0],
                           [3.6 + 1.45 * np.cos(a), 0.75 + 1.45 * np.sin(a), 0],
                           color=MUTED, stroke_width=6))
        hand = Line(clock_c, [3.6, 1.95, 0], color=GOLD, stroke_width=11)
        hub = Dot(clock_c, radius=0.16, color=WHITE)
        fast_lab = txt("MINUTES, NOT YEARS", 42, GOLD, maxw=5.6)
        fast_lab.move_to([3.45, -1.45, 0])
        hybrid = stamp("RUN HYBRIDS", 0, -3.28, GOLD, 48)
        link = VGroup()
        for i in range(5):
            link.add(Circle(radius=0.21, stroke_color=WHITE,
                            stroke_width=6, fill_opacity=0)
                     .move_to([-0.85 + i * 0.43, 0.35, 0]))

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(FadeIn(slot, scale=0.85), FadeIn(slot_lab),
                  run_time=1.05, rate_func=ease_out_back)
        current = make_mod("A", CYAN)
        self.play(FadeIn(current, scale=1.35), run_time=1.0,
                  rate_func=ease_out_back)
        self.play(FadeIn(clock, scale=0.7), FadeIn(ticks), FadeIn(hand),
                  FadeIn(hub), run_time=1.05, rate_func=ease_out_back)
        # swaps get faster, clock hand spins with each
        for letter, col, t, spin in [("B", GOLD, 0.95, 120),
                                     ("C", GREEN, 0.8, 180),
                                     ("D", WHITE, 0.7, 240),
                                     ("A", CYAN, 0.62, 300)]:
            nxt2 = make_mod(letter, col)
            self.play(FadeOut(current, shift=LEFT * 2.6),
                      FadeIn(nxt2, shift=LEFT * 2.6),
                      Rotate(hand, angle=-spin * DEGREES,
                             about_point=clock_c),
                      run_time=t, rate_func=ease_out_back)
            self.remove(current)
            current = nxt2
        self.play(FadeIn(fast_lab, shift=UP * 0.25), run_time=0.95,
                  rate_func=ease_out_back)
        self.ring_pulse(clock_c, GOLD, 0.7, 0.9)
        self.play(Rotate(hand, angle=-360 * DEGREES, about_point=clock_c),
                  fast_lab.animate.scale(1.12),
                  run_time=1.1, rate_func=rate_functions.ease_in_out_cubic)
        self.play(fast_lab.animate.scale(1 / 1.12), run_time=0.65,
                  rate_func=rate_functions.ease_in_out_sine)
        # hybrid: two locks side by side, chained
        self.play(FadeOut(clock), FadeOut(ticks), FadeOut(hand),
                  FadeOut(hub), FadeOut(fast_lab), FadeOut(slot),
                  FadeOut(slot_lab),
                  run_time=0.75, rate_func=rate_functions.ease_in_cubic)
        lock_l = lock_icon(-2.6, 0.35, CYAN, 2.2)
        lock_r = lock_icon(2.6, 0.35, GOLD, 2.2)
        lab_l = txt("OLD + NEW", 44, WHITE).move_to([-2.6, -1.75, 0])
        lab_r = txt("TOGETHER", 44, WHITE).move_to([2.6, -1.75, 0])
        self.play(current.animate.move_to([-2.6, 0.35, 0]).scale(0.9),
                  run_time=0.9, rate_func=ease_out_back)
        self.play(FadeOut(current), FadeIn(lock_l, scale=1.3),
                  FadeIn(lock_r, scale=1.3),
                  run_time=1.0, rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(c, scale=0.4) for c in link],
                              lag_ratio=0.18),
                  FadeIn(lab_l), FadeIn(lab_r),
                  run_time=1.15, rate_func=ease_out_back)
        self.play(FadeIn(hybrid, scale=1.35), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(VGroup(lock_l, lock_r, link).animate.shift(UP * 0.12),
                  run_time=0.75, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(lock_l, lock_r, link).animate.shift(DOWN * 0.12),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.ring_pulse([0, 0.35, 0], GOLD, 0.55, 0.9)
        # hybrid locks bob alternately, labels highlight
        self.play(lock_l.animate.shift(UP * 0.16),
                  lock_r.animate.shift(DOWN * 0.1),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        self.play(lock_l.animate.shift(DOWN * 0.16),
                  lock_r.animate.shift(UP * 0.26),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        self.play(lock_r.animate.shift(DOWN * 0.16),
                  lab_l.animate.scale(1.14), lab_r.animate.scale(1.14),
                  run_time=0.8, rate_func=ease_out_back)
        self.play(lab_l.animate.scale(1 / 1.14),
                  lab_r.animate.scale(1 / 1.14),
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)


class Shot0061Bespoke(MotionScene):
    time_scale = 1.025
    """Advice checklist: clipboard builds, three rows land with
    icons and ticks, then each row re-highlights. VO 24s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(61)

        title = txt("THE ADVICE", 64, WHITE).move_to([0, 3.3, 0])
        board = paper(0, -0.25, 12.0, 5.0, MUTED)
        clip = RoundedRectangle(corner_radius=0.1, width=2.4, height=0.7,
                                stroke_color=GOLD, stroke_width=7,
                                fill_color="#0B1420", fill_opacity=1)
        clip.move_to([0, 2.25, 0])
        rows = [
            ("KEEP MIGRATING", CYAN, 1.15),
            ("RUN HYBRIDS", GOLD, -0.45),
            ("STAY ABLE TO SWAP", GREEN, -2.05),
        ]
        row_objs = []
        for text_s, col, y in rows:
            box = Square(side_length=0.78, stroke_color=col,
                         stroke_width=7, fill_color="#0B1420",
                         fill_opacity=1).move_to([-4.55, y, 0])
            lab = txt(text_s, 56, col, maxw=7.2).move_to([0.2, y, 0])
            row_objs.append((box, lab, y, col))
        payoff = stamp("DO ALL THREE", 3.85, -3.32, GOLD, 46, maxw=5.6)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(FadeIn(board, scale=0.88), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(clip, scale=1.4), run_time=0.9,
                  rate_func=ease_out_back)
        for box, lab, y, col in row_objs:
            self.play(FadeIn(box, scale=0.5), run_time=0.8,
                      rate_func=ease_out_back)
            self.play(FadeIn(lab, shift=RIGHT * 0.35), run_time=1.0,
                      rate_func=ease_out_back)
            self.play(Create(check(-4.55, y, s=0.72)), run_time=0.85,
                      rate_func=ease_out_back)
        # mini icons appear at the right of each row
        arrow = Arrow([4.15, 1.15, 0], [5.35, 1.15, 0], color=CYAN,
                      stroke_width=11, buff=0)
        locks = VGroup(lock_icon(4.45, -0.45, CYAN, 0.85),
                       lock_icon(5.35, -0.45, GOLD, 0.85))
        swap_ar = VGroup(
            Arrow([4.15, -1.8, 0], [5.4, -1.8, 0], color=GREEN,
                  stroke_width=9, buff=0),
            Arrow([5.4, -2.35, 0], [4.15, -2.35, 0], color=GREEN,
                  stroke_width=9, buff=0))
        self.play(Create(arrow), run_time=0.9,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(locks, scale=1.4), run_time=0.95,
                  rate_func=ease_out_back)
        self.play(Create(swap_ar[0]), Create(swap_ar[1]), run_time=0.95,
                  rate_func=rate_functions.ease_out_cubic)
        # second pass: each row highlights in turn
        for box, lab, y, col in row_objs:
            self.play(lab.animate.scale(1.05),
                      box.animate.set_stroke(col, width=12),
                      run_time=0.85, rate_func=ease_out_back)
            self.play(lab.animate.scale(1 / 1.05),
                      box.animate.set_stroke(col, width=7),
                      run_time=0.65, rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeIn(payoff, scale=1.35), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(clip.animate.scale(1.12), run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(clip.animate.scale(1 / 1.12), run_time=0.6,
                  rate_func=rate_functions.ease_in_out_sine)
        self.ring_pulse([-4.55, -0.45, 0], GOLD, 0.5, 0.9)
        self.play(arrow.animate.shift(RIGHT * 0.3),
                  locks.animate.shift(UP * 0.14),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        self.play(arrow.animate.shift(LEFT * 0.3),
                  locks.animate.shift(DOWN * 0.14),
                  swap_ar.animate.shift(RIGHT * 0.22),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        self.play(swap_ar.animate.shift(LEFT * 0.22),
                  payoff.animate.scale(1.1),
                  run_time=0.75, rate_func=ease_out_back)
        self.play(payoff.animate.scale(1 / 1.1), run_time=0.6,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0062Bespoke(MotionScene):
    time_scale = 1.093
    """Testing got faster: magnifier sweeps a lock three times,
    faster each pass, ticks land where it inspected. VO 19s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(62)

        title = txt("NOT PROVEN. TESTED.", 56, WHITE, maxw=12.6)
        title.move_to([0, 3.35, 0])
        lock = lock_icon(-2.7, -0.15, GOLD, 3.4)
        # magnifier group built at origin, moved as a whole
        mag = VGroup(
            Circle(radius=1.05, stroke_color=CYAN, stroke_width=11,
                   fill_color=CYAN, fill_opacity=0.08),
            Line([0.75, -0.75, 0], [1.65, -1.65, 0], color=CYAN,
                 stroke_width=15))
        mag.move_to([-4.6, 0.85, 0])
        speed = VGroup(*[Line([-6.3, 1.95 - i * 0.5, 0],
                              [-5.15 - (i % 2) * 0.45, 1.95 - i * 0.5, 0],
                              color=CYAN, stroke_width=8)
                         for i in range(3)])
        ticks_at = [(-5.05, 0.35), (-0.35, 0.35), (-5.05, -1.85),
                    (-0.35, -1.85)]
        payoff = txt("LOOKING", 64, CYAN, maxw=5.6).move_to([3.45, 1.55, 0])
        payoff2 = txt("GOT FASTER", 64, CYAN, maxw=5.7).move_to(
            [3.45, 0.65, 0])
        faster = stamp("FASTER EVERY PASS", 3.35, -1.15, GOLD, 42,
                       maxw=5.9)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(FadeIn(lock, scale=1.35), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(mag, scale=0.7), run_time=0.95,
                  rate_func=ease_out_back)
        # three passes, faster each time, tick after each
        passes = [([-1.0, 0.85, 0], 1.5), ([-4.6, -0.55, 0], 1.15),
                  ([-1.0, -0.55, 0], 0.85)]
        for i, (target, t) in enumerate(passes):
            if i == 2:
                self.play(mag.animate.move_to(target),
                          LaggedStart(*[Create(s) for s in speed],
                                      lag_ratio=0.15),
                          run_time=t,
                          rate_func=rate_functions.ease_in_out_cubic)
            else:
                self.play(mag.animate.move_to(target), run_time=t,
                          rate_func=rate_functions.ease_in_out_cubic)
            tx, ty = ticks_at[i]
            self.play(Create(check(tx, ty, s=0.62)), run_time=0.75,
                      rate_func=ease_out_back)
        self.play(mag.animate.move_to([-2.7, -0.15, 0]).scale(1.12),
                  run_time=0.95, rate_func=ease_out_back)
        self.ring_pulse([-2.7, -0.15, 0], CYAN, 0.9, 0.9)
        tx, ty = ticks_at[3]
        self.play(Create(check(tx, ty, s=0.62)),
                  FadeIn(payoff, shift=UP * 0.25),
                  run_time=0.95, rate_func=ease_out_back)
        self.play(FadeIn(payoff2, shift=UP * 0.25), run_time=0.95,
                  rate_func=ease_out_back)
        self.play(FadeIn(faster, scale=1.35), run_time=1.0,
                  rate_func=ease_out_back)
        self.play(mag.animate.shift(RIGHT * 0.35 + UP * 0.2),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(mag.animate.shift(LEFT * 0.35 + DOWN * 0.2),
                  payoff2.animate.scale(1.1),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(payoff2.animate.scale(1 / 1.1), run_time=0.6,
                  rate_func=rate_functions.ease_in_out_sine)
        # one more fast pass across the lock and back
        self.play(mag.animate.move_to([-4.7, -0.15, 0]), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.play(mag.animate.move_to([-0.7, -0.15, 0]), run_time=0.65,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.play(mag.animate.move_to([-2.7, -0.15, 0]),
                  faster.animate.scale(1.1),
                  run_time=0.75, rate_func=ease_out_back)
        self.play(faster.animate.scale(1 / 1.1), run_time=0.6,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0063Bespoke(MotionScene):
    time_scale = 0.974
    """Close: hero 2^1000 returns over a mini segmented timeline;
    the schedule block slides earlier. VO 16s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(63)

        hero = hero_pow(0, 1.75, 170)
        still = txt("STILL GALACTIC", 48, GOLD).move_to([0, 0.55, 0])
        # mini timeline: segmented blocks
        blocks = []
        labels = ["2026", "2027", "2029", "2030", "2031"]
        cols = [MUTED, GOLD, RED, CYAN, CYAN]
        for i, (lab, col) in enumerate(zip(labels, cols)):
            x = -4.9 + i * 2.45
            blk = RoundedRectangle(corner_radius=0.08, width=2.15,
                                   height=1.05, stroke_color=col,
                                   stroke_width=6, fill_color="#0B1420",
                                   fill_opacity=1).move_to([x, -1.55, 0])
            t = txt(lab, 46, col).move_to([x, -1.55, 0])
            blocks.append(VGroup(blk, t))
        track = Line([-6.15, -2.45, 0], [6.35, -2.45, 0], color=MUTED,
                     stroke_width=7)
        arrow = Arrow([2.45, -2.78, 0], [-0.1, -2.78, 0], color=GOLD,
                      stroke_width=11, buff=0)
        payoff = stamp("THE SCHEDULE MOVED", 0, -3.32, GOLD, 42)

        self.play(FadeIn(hero[0], scale=1.6), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(FadeIn(hero[1], scale=1.8), run_time=1.05,
                  rate_func=ease_out_back)
        self.ring_pulse([0, 1.75, 0], GOLD, 0.85, 0.95)
        self.play(FadeIn(still, shift=UP * 0.25), run_time=0.95,
                  rate_func=ease_out_back)
        self.play(Create(track), run_time=0.95,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(LaggedStart(*[FadeIn(b, scale=0.55) for b in blocks],
                              lag_ratio=0.18),
                  run_time=1.5, rate_func=ease_out_back)
        for b in [blocks[0], blocks[3], blocks[4]]:
            self.play(b.animate.scale(1.12), run_time=0.62,
                      rate_func=ease_out_back)
            self.play(b.animate.scale(1 / 1.12), run_time=0.5,
                      rate_func=rate_functions.ease_in_out_sine)
        # the 2029 block pulses, then slides to the 2027 slot
        self.play(blocks[2].animate.scale(1.13), run_time=0.8,
                  rate_func=ease_out_back)
        self.play(blocks[2].animate.scale(1 / 1.13), run_time=0.65,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(blocks[1].animate.shift(UP * 1.24).set_opacity(0.35),
                  run_time=0.85, rate_func=ease_out_back)
        self.play(blocks[2].animate.move_to([-2.45, -1.55, 0]),
                  run_time=1.25, rate_func=ease_out_back)
        self.play(Create(arrow), run_time=0.95,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(payoff, scale=1.35), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(hero.animate.scale(1.09), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(hero.animate.scale(1 / 1.09),
                  blocks[2].animate.shift(UP * 0.1),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(blocks[2].animate.shift(DOWN * 0.1), run_time=0.6,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0064Bespoke(MotionScene):
    time_scale = 1.062
    """End card: modular blocks build a structure on the right, one
    block swaps; sources listed readable on the left. VO 19s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(64)

        title = txt("BUILD SOMETHING", 60, WHITE, maxw=12.6)
        title.move_to([0, 3.32, 0])
        title2 = txt("YOU CAN CHANGE", 60, GOLD, maxw=12.6)
        title2.move_to([0, 2.5, 0])
        # sources, left half
        src_lab = txt("SOURCES", 44, MUTED).move_to([-4.55, 1.35, 0])
        sources = ["CIRG", "Anthropic", "Cloudflare", "IBM", "NIST"]
        src_objs = []
        for i, s in enumerate(sources):
            t = txt(s, 44, WHITE, maxw=4.0)
            t.move_to([-4.55, 0.55 - i * 0.78, 0])
            src_objs.append(t)
        divider = Line([-2.35, 1.75, 0], [-2.35, -3.15, 0], color=FAINT,
                       stroke_width=6)
        # modular blocks build a tower/structure, right
        block_defs = [
            (0.1, -2.55, 2.2, 1.0, CYAN), (2.55, -2.55, 2.2, 1.0, GOLD),
            (5.0, -2.55, 2.2, 1.0, CYAN),
            (1.3, -1.45, 2.2, 1.0, GOLD), (3.8, -1.45, 2.2, 1.0, WHITE),
            (2.55, -0.35, 2.2, 1.0, CYAN),
            (2.55, 0.75, 1.5, 1.0, GOLD),
        ]
        blocks = []
        for x, y, w, h, col in block_defs:
            b = RoundedRectangle(corner_radius=0.08, width=w, height=h,
                                 stroke_color=col, stroke_width=7,
                                 fill_color="#0B1420", fill_opacity=1)
            b.move_to([x, y, 0])
            dot = Square(side_length=0.3, stroke_width=0, fill_color=col,
                         fill_opacity=0.95).move_to([x, y, 0])
            blocks.append(VGroup(b, dot))
        swap_new = VGroup(
            RoundedRectangle(corner_radius=0.08, width=2.2, height=1.0,
                             stroke_color=GREEN, stroke_width=7,
                             fill_color="#0B1420", fill_opacity=1
                             ).move_to([3.8, -1.45, 0]),
            txt("NEW", 40, GREEN).move_to([3.8, -1.45, 0]))
        end = txt("tracr", 52, GOLD).move_to([-4.55, -3.38, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(FadeIn(title2, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        for b in blocks:
            self.play(FadeIn(b, shift=DOWN * 0.45), run_time=0.78,
                      rate_func=ease_out_back)
        self.play(Create(divider), FadeIn(src_lab), run_time=0.95,
                  rate_func=rate_functions.ease_out_cubic)
        for s in src_objs:
            self.play(FadeIn(s, shift=RIGHT * 0.3), run_time=0.72,
                      rate_func=ease_out_back)
        # one module swaps out for a new one: changeable
        self.play(blocks[4].animate.shift(RIGHT * 1.6).set_opacity(0),
                  run_time=0.95, rate_func=rate_functions.ease_in_cubic)
        swap_new.shift(RIGHT * 1.6).set_opacity(0)
        self.add(swap_new)
        self.play(swap_new.animate.shift(LEFT * 1.6).set_opacity(1),
                  run_time=0.95, rate_func=ease_out_back)
        self.play(Create(check(5.85, 0.75, s=0.8)), run_time=0.85,
                  rate_func=ease_out_back)
        self.play(FadeIn(end, scale=1.4), run_time=0.95,
                  rate_func=ease_out_back)
        self.ring_pulse([2.55, 0.75, 0], GOLD, 0.6, 0.9)
        self.play(title2.animate.scale(1.09), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(title2.animate.scale(1 / 1.09),
                  VGroup(*blocks[:4], blocks[5], blocks[6], swap_new)
                  .animate.shift(UP * 0.08),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(*blocks[:4], blocks[5], blocks[6], swap_new)
                  .animate.shift(DOWN * 0.08),
                  run_time=0.6, rate_func=rate_functions.ease_in_out_sine)
