"""Bespoke fix shots 4 and 7 for THE GALACTIC ATTACK.
Base: variety/bespoke_opening.py Bespoke0004 / Bespoke0007, extended with
substantive beats (not held frames / drift) to clear voiceover.
Standard: approved shots 2/3/5, batches 9-64. Silkscreen, black,
white/cyan/gold (+red only for crosses), pixel field, ease_out_back,
protected zones (x within +-6.3, y within +-3.6), event every 1-2s.
Shot 4: VO 14s -> planned 15.10s. Shot 7: VO 22s -> planned 23.10s.
"""
import random

from manim import *

WHITE, MUTED, FAINT = "#E8F1FF", "#7C8DA6", "#1E2A3D"
CYAN, GOLD, RED = "#00C2FF", "#FFD60A", "#FF5E5B"
FONT = "Silkscreen"


def ease_out_back(t):
    c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def txt(s, size=44, color=WHITE):
    m = Text(s, font=FONT, font_size=size * 4, color=color)
    m.scale(0.25)
    return m


def fit(m, max_w):
    if m.width > max_w:
        m.scale(max_w / m.width)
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


class MotionScene(Scene):
    def field_with_drift(self, seed=3):
        field = pixel_field(seed)
        self.add(field)
        field.add_updater(lambda m, dt: m.shift(LEFT * dt * 0.14))
        return field

    def pulse_ring(self, centre, color=GOLD, r=0.5):
        ring = Circle(radius=r, color=color, stroke_width=6)
        ring.set_fill(opacity=0).move_to(centre)
        return ring


class Shot0004Bespoke(MotionScene):
    """Three questions stack, each with its own icon beat:
    racing chevrons (move now), calendar filling (2027),
    lock assembling + shaking (unbroken but nervous).
    VO 14s -> 15.10s planned."""

    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(4)

        title = txt("THREE QUESTIONS", 52, MUTED).move_to([-6.3, 3.3, 0],
                                                          aligned_edge=LEFT)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)                                   # 1.1

        rows = [("NSA: MOVE NOW?", WHITE, 2.2),
                ("CLOUDFLARE: 2027?", CYAN, 0.8),
                ("UNBROKEN, BUT\nNERVOUS?", GOLD, -0.95)]
        marks = []
        for i, (s, c, y) in enumerate(rows):
            t = fit(txt(s, 62, c), 8.3).move_to([-6.3, y, 0], aligned_edge=LEFT)
            self.play(FadeIn(t, shift=RIGHT * 0.4), run_time=1.3,
                      rate_func=ease_out_back)                               # +1.3
            if i == 0:
                # racing chevrons: urgency, staggered in then lunging right
                chevs = VGroup(*[txt(">", 84, RED).move_to([4.55 + k * 0.62, y, 0])
                                 for k in range(3)])
                self.play(LaggedStart(*[FadeIn(ch, shift=LEFT * 0.5)
                                        for ch in chevs], lag_ratio=0.3),
                          run_time=0.9, rate_func=ease_out_back)
                self.play(chevs.animate.shift(RIGHT * 0.28), run_time=0.6,
                          rate_func=rate_functions.ease_in_out_cubic)
            elif i == 1:
                # calendar builds: frame, header, day squares fill in
                cal = RoundedRectangle(corner_radius=0.06, width=1.7, height=1.35,
                                       stroke_color=CYAN, stroke_width=6,
                                       fill_color="#0B1420", fill_opacity=1)
                cal.move_to([5.35, y, 0])
                header = Rectangle(width=1.7, height=0.34, stroke_width=0,
                                   fill_color=CYAN, fill_opacity=0.9)
                header.move_to([5.35, y + 0.5, 0])
                days = VGroup()
                for r in range(2):
                    for col in range(4):
                        days.add(Square(side_length=0.22, stroke_width=0,
                                        fill_color=GOLD if (r * 4 + col) == 7 else WHITE,
                                        fill_opacity=0.95).move_to(
                                            [4.82 + col * 0.36, y + 0.08 - r * 0.4, 0]))
                self.play(FadeIn(cal, shift=UP * 0.3), FadeIn(header),
                          run_time=0.7, rate_func=ease_out_back)
                self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in days],
                                      lag_ratio=0.12),
                          run_time=0.8, rate_func=rate_functions.ease_out_cubic)
            else:
                # lock assembles, then shakes: unbroken, but nervous
                lock = make_lock(5.35, y - 0.18, s=0.52)
                self.play(LaggedStart(FadeIn(lock[0], shift=DOWN * 0.25),
                                      FadeIn(lock[1], shift=UP * 0.25),
                                      FadeIn(lock[2], scale=0.3), lag_ratio=0.25),
                          run_time=0.9, rate_func=ease_out_back)
                for dx in [0.09, -0.14, 0.05]:
                    self.play(lock.animate.shift(RIGHT * dx), run_time=0.2,
                              rate_func=rate_functions.ease_in_out_sine)
            m = txt("?", 84, c).move_to([3.25, y, 0])
            marks.append(m)
            self.play(FadeIn(m, scale=2.0), run_time=0.7,
                      rate_func=ease_out_back)                               # +0.7
        # cumulative: 1.1 + 3*(1.3+1.5+0.7) = 11.6

        beam = Line([-6.3, -2.2, 0], [-6.3, -2.2, 0], color=CYAN, stroke_width=10)
        self.add(beam)
        self.play(beam.animate.put_start_and_end_on([-6.3, -2.2, 0], [6.3, -2.2, 0]),
                  *[m.animate.scale(1.18) for m in marks], run_time=1.4,
                  rate_func=rate_functions.ease_in_out_cubic)                # 13.0
        verdict = txt("NO ANSWERS YET", 60, WHITE).move_to([0, -3.05, 0])
        self.play(FadeIn(verdict, shift=UP * 0.3),
                  *[m.animate.scale(1 / 1.18) for m in marks], run_time=1.1,
                  rate_func=ease_out_back)                                   # 14.3
        # final staggered bounce of the three question marks
        self.play(LaggedStart(*[m.animate.shift(UP * 0.16) for m in marks],
                              lag_ratio=0.25),
                  run_time=0.55, rate_func=rate_functions.ease_out_cubic)
        self.play(LaggedStart(*[m.animate.shift(DOWN * 0.16) for m in marks],
                              lag_ratio=0.25),
                  run_time=0.45, rate_func=rate_functions.ease_in_out_sine)  # 15.10 planned


class Shot0007Bespoke(MotionScene):
    """Rumour vacuum: guesses pile up and get crossed out, a vacuum
    hole sucks the guesses and the fact cards in, then the lock
    assembles and shakes. VO 22s -> 23.10s planned."""

    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(7)

        title = txt("RUMOURS, NO FACTS", 72, WHITE).move_to([0, 3.15, 0])
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.2,
                  rate_func=ease_out_back)                                   # 1.2

        guesses = [("RSA?", -3.2, 1.95, CYAN), ("LATTICES?", 3.2, 1.95, CYAN),
                   ("ML-KEM?", -3.2, 0.95, CYAN), ("ALL OF IT?", 3.2, 0.95, CYAN)]
        guess_objs = []
        for s, x, y, c in guesses:
            t = fit(txt(s, 64, c), 5.4).move_to([x, y, 0])
            guess_objs.append(t)
            self.play(FadeIn(t, shift=UP * 0.3), run_time=1.0,
                      rate_func=ease_out_back)
            cross = Line([x - t.width / 2, y - 0.3, 0],
                         [x + t.width / 2, y + 0.3, 0],
                         color=RED, stroke_width=9)
            guess_objs.append(cross)
            self.play(Create(cross), t.animate.set_opacity(0.78), run_time=0.6,
                      rate_func=rate_functions.ease_out_cubic)
        # cumulative: 1.2 + 4*1.6 = 7.6; crossed guesses shudder together
        self.play(*[o.animate.shift(UP * 0.07) for o in guess_objs],
                  run_time=0.4, rate_func=rate_functions.ease_in_out_sine)
        self.play(*[o.animate.shift(DOWN * 0.07) for o in guess_objs],
                  run_time=0.4, rate_func=rate_functions.ease_in_out_sine)  # 8.4
        nobody = fit(txt("NOBODY KNEW", 72, GOLD), 7.5).move_to([0, 0.0, 0])
        self.play(FadeIn(nobody, scale=1.6), run_time=1.0,
                  rate_func=ease_out_back)                                   # 9.4
        self.play(nobody.animate.scale(1.12), run_time=0.4,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(nobody.animate.scale(1 / 1.12), run_time=0.4,
                  rate_func=rate_functions.ease_in_out_sine)                # 10.2

        # vacuum hole opens below centre: concentric rings + orbiting pixels
        hole_c = np.array([0, -1.85, 0])
        rings = VGroup(*[Circle(radius=r, color=CYAN, stroke_width=5)
                         .set_fill(opacity=0).move_to(hole_c)
                         for r in (0.32, 0.58, 0.86)])
        core = Dot(hole_c, radius=0.2, color=WHITE)
        orbit = VGroup()
        for k in range(10):
            a = k * TAU / 10
            orbit.add(Square(side_length=0.13, stroke_width=0, fill_color=GOLD,
                             fill_opacity=0.95).move_to(
                                 hole_c + [0.98 * np.cos(a), 0.98 * np.sin(a), 0]))
        vacuum = VGroup(rings, core, orbit)
        self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.25),
                  FadeIn(core, scale=0.3), FadeIn(orbit), run_time=1.2,
                  rate_func=rate_functions.ease_out_cubic)                   # 11.4
        # guesses + nobody-knew get sucked into the hole
        suck = guess_objs + [nobody]
        self.play(LaggedStart(
            *[o.animate.move_to(hole_c).scale(0.12).set_opacity(0)
              for o in suck], lag_ratio=0.07),
            orbit.animate.rotate(PI * 1.5, about_point=hole_c),
            run_time=2.0, rate_func=rate_functions.ease_in_cubic)            # 13.4
        self.remove(*suck)

        # fact cards appear at the edges, then get sucked in too
        cards = []
        # bottom card lowered + slimmed so its top clears the vacuum rings
        for x, y in [(-5.1, -1.85), (5.1, -1.85), (0, -3.28)]:
            card = VGroup(
                RoundedRectangle(corner_radius=0.06, width=1.9, height=0.85,
                                 stroke_color=WHITE, stroke_width=5,
                                 fill_color="#0B1420", fill_opacity=1).move_to([x, y, 0]),
                txt("FACT", 42, WHITE).move_to([x, y, 0]))
            cards.append(card)
        self.play(LaggedStart(*[FadeIn(cd, shift=UP * 0.3) for cd in cards],
                              lag_ratio=0.3),
                  orbit.animate.rotate(PI, about_point=hole_c),
                  run_time=1.4, rate_func=ease_out_back)                     # 15.0
        self.play(LaggedStart(
            *[cd.animate.move_to(hole_c).scale(0.12).set_opacity(0)
              for cd in cards], lag_ratio=0.18),
            orbit.animate.rotate(PI * 1.5, about_point=hole_c),
            rings.animate.scale(0.75),
            run_time=1.8, rate_func=rate_functions.ease_in_cubic)            # 16.8
        self.remove(*cards)
        # hole implodes to a point
        self.play(vacuum.animate.scale(0.08).set_opacity(0), run_time=1.0,
                  rate_func=rate_functions.ease_in_cubic)                    # 17.8
        self.remove(vacuum)

        # lock assembles where the vacuum was
        lock = make_lock(0, -1.85, s=0.9)
        self.play(LaggedStart(FadeIn(lock[0], shift=DOWN * 0.35),
                              FadeIn(lock[1], shift=UP * 0.35),
                              FadeIn(lock[2], scale=0.3), lag_ratio=0.25),
                  run_time=1.85, rate_func=ease_out_back)                    # 19.45
        side_qs = [txt("?", 76, GOLD).move_to([x, -1.45, 0]) for x in (-2.5, 2.5)]
        for i, dx in enumerate([0.1, -0.18, 0.14, -0.06]):
            anims = [lock.animate.shift(RIGHT * dx)]
            if i < 2:
                anims.append(FadeIn(side_qs[i], scale=1.8))
            else:
                anims += [q.animate.shift(UP * 0.12) for q in side_qs]
            self.play(*anims, run_time=0.4,
                      rate_func=rate_functions.ease_in_out_sine)             # 21.05
        ring = self.pulse_ring([0, -1.85, 0], color=CYAN, r=0.7)
        # scale 2.55: ring bottom -3.64, clear of frame edge
        self.play(Create(ring), ring.animate.scale(2.55).set_stroke(opacity=0),
                  run_time=1.0, rate_func=rate_functions.ease_out_cubic)     # 22.3
        self.remove(ring)
        payoff = txt("NO FACTS. STILL LOCKED.", 52, GOLD).move_to([0, -3.35, 0])
        self.play(FadeIn(payoff, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)                                   # 23.35
