"""Bespoke shots 9,11-16 for THE GALACTIC ATTACK.
Standard: approved shots 2/3/5 (impress_samples.py). Silkscreen, black,
white/cyan/gold (+red/green only where function requires), pixel field,
ease_out_back, protected zones, a nameable event every 1-2s.
Shot 10 is the approved timeline scene, rendered separately.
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
    """Lock with body centre (cx,cy). Returns VGroup(shackle, body, hole)."""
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


def make_eye(cx, cy, w=2.6, color=RED):
    eye = Ellipse(width=w, height=w * 0.46, color=color, stroke_width=6)
    eye.set_fill(opacity=0).move_to([cx, cy, 0])
    iris = Circle(radius=w * 0.16, color=color, stroke_width=5)
    iris.set_fill(opacity=0).move_to([cx, cy, 0])
    pupil = Dot([cx, cy, 0], radius=w * 0.07, color=color)
    return VGroup(eye, iris, pupil)


def make_gear(cx, cy, r, color, teeth=8):
    g = VGroup()
    disc = Circle(radius=r, stroke_color=color, stroke_width=7,
                  fill_color="#0B1420", fill_opacity=1).move_to([cx, cy, 0])
    g.add(disc)
    for i in range(teeth):
        a = i * TAU / teeth
        tooth = Square(side_length=r * 0.34, stroke_width=0,
                       fill_color=color, fill_opacity=1)
        tooth.move_to([cx + (r + r * 0.13) * np.cos(a),
                       cy + (r + r * 0.13) * np.sin(a), 0])
        tooth.rotate(a)
        g.add(tooth)
    hub = Dot([cx, cy, 0], radius=r * 0.2, color=GOLD)
    g.add(hub)
    return g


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


class Shot0009Bespoke(MotionScene):
    time_scale = 0.91
    """NOT RSA: RSA lock crossed, cracks, shatters; lattice lock
    assembles dot by dot under the four papers. Target 15.5s (VO 13.79)."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(9)

        title = txt("NOT RSA.", 72, WHITE).move_to([-3.4, 2.9, 0])
        rsa_label = txt("RSA", 52, MUTED).move_to([-3.4, -2.15, 0])
        rsa = make_lock(-3.4, -0.35, s=1.22)
        cross = VGroup(
            Line([-5.15, 1.05, 0], [-1.65, -1.75, 0], color=RED, stroke_width=12),
            Line([-5.15, -1.75, 0], [-1.65, 1.05, 0], color=RED, stroke_width=12))
        crack = VMobject(color=WHITE, stroke_width=5)
        crack.set_points_as_corners([[-4.0, 0.65, 0], [-3.6, 0.05, 0],
                                     [-3.95, -0.45, 0], [-3.45, -1.0, 0],
                                     [-3.7, -1.5, 0]])
        papers = VGroup()
        for i in range(4):
            p = RoundedRectangle(corner_radius=0.05, width=0.95, height=1.2,
                                 stroke_color=MUTED, stroke_width=4,
                                 fill_color="#0B1420", fill_opacity=1)
            p.move_to([1.35 + i * 1.35, 2.85, 0])
            papers.add(p)
        paper_lines = VGroup()
        for i, p in enumerate(papers):
            for j in range(3):
                paper_lines.add(Line(
                    [p.get_center()[0] - 0.3, 3.18 - j * 0.32, 0],
                    [p.get_center()[0] + 0.3, 3.18 - j * 0.32, 0],
                    color=CYAN if j else GOLD, stroke_width=5))

        lat_label = txt("LATTICE", 52, CYAN).move_to([3.4, -2.15, 0])
        lattice = make_lock(3.4, -0.35, s=1.22)
        dots = VGroup()
        for ix in range(5):
            for iy in range(4):
                if ix == 2 and iy in (1, 2):
                    continue  # keep the keyhole clear
                d = Dot([3.4 + (ix - 2) * 0.54, -0.35 + (iy - 1.5) * 0.54, 0],
                        radius=0.11, color=CYAN)
                dots.add(d)
        sub = txt("BUILT TO SURVIVE QUANTUM", 40, GOLD).move_to([0, -2.95, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(LaggedStart(FadeIn(rsa[0], shift=DOWN * 0.3),
                              FadeIn(rsa[1], shift=UP * 0.3),
                              FadeIn(rsa[2], scale=0.3),
                              FadeIn(rsa_label), lag_ratio=0.25),
                  run_time=1.7, rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.45) for p in papers],
                              lag_ratio=0.16),
                  run_time=1.3, rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(l) for l in paper_lines], lag_ratio=0.05),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.play(LaggedStart(*[Create(l) for l in cross], lag_ratio=0.35),
                  run_time=1.0, rate_func=rate_functions.ease_out_cubic)
        for dx in [0.13, -0.2, 0.16, -0.09]:
            self.play(VGroup(rsa, cross).animate.shift(RIGHT * dx),
                      run_time=0.3, rate_func=rate_functions.ease_in_out_sine)
        self.play(Create(crack), run_time=0.8,
                  rate_func=rate_functions.ease_out_cubic)
        # shatter: lock breaks into pixel pieces that fall and fade
        random.seed(9)
        pieces = VGroup()
        for _ in range(16):
            sq = Square(side_length=random.choice([0.14, 0.2, 0.28]),
                        stroke_width=0, fill_color=random.choice([FAINT, MUTED, RED]),
                        fill_opacity=0.95)
            sq.move_to([-3.4 + random.uniform(-1.35, 1.35),
                        -0.35 + random.uniform(-1.0, 1.0), 0])
            pieces.add(sq)
        self.play(FadeOut(VGroup(rsa, cross, crack)), FadeIn(pieces),
                  run_time=0.55, rate_func=rate_functions.ease_out_cubic)
        self.play(*[p.animate.shift([random.uniform(-0.7, 0.7),
                                     random.uniform(-1.3, -0.6), 0])
                    .set_opacity(0) for p in pieces],
                  rsa_label.animate.set_opacity(0),
                  run_time=0.85, rate_func=rate_functions.ease_in_cubic)
        self.remove(pieces)
        self.play(LaggedStart(FadeIn(lattice[0], shift=DOWN * 0.3),
                              FadeIn(lattice[1], shift=UP * 0.3),
                              FadeIn(lat_label), lag_ratio=0.25),
                  run_time=1.5, rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(d, scale=0.2) for d in dots],
                              lag_ratio=0.06),
                  run_time=1.8, rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(lattice[2], scale=2.0), FadeIn(sub, shift=UP * 0.3),
                  run_time=1.3, rate_func=ease_out_back)
        ring = self.pulse_ring([3.4, -0.35, 0], r=0.4)
        self.play(Create(ring), ring.animate.scale(1.9).set_stroke(opacity=0),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(VGroup(lattice, dots, papers, paper_lines).animate.shift(UP * 0.09),
                  run_time=0.75, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(lattice, dots, papers, paper_lines).animate.shift(DOWN * 0.09),
                  run_time=0.75, rate_func=rate_functions.ease_in_out_sine)


class Shot0011Bespoke(MotionScene):
    time_scale = 0.94
    """Missing piece: HURRY block (spinning clock) vs CALM block (flame
    crossed), arrows converge on an empty gap, CONTRADICTION? gives way
    to a dashed missing piece with a pulsing ?. Target 15.0s (VO 13.79)."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(11)

        title = txt("READ THEM TOGETHER", 48, WHITE).move_to([0, 2.95, 0])

        def block(cx, color):
            b = RoundedRectangle(corner_radius=0.08, width=3.8, height=2.9,
                                 stroke_color=color, stroke_width=6,
                                 fill_color="#0B1420", fill_opacity=1)
            return b.move_to([cx, 0.35, 0])

        hurry_b = block(-4.35, RED)
        hurry_t = txt("HURRY", 54, RED).move_to([-4.35, 1.18, 0])
        hurry_s = txt("MOVE NOW", 36, WHITE).move_to([-4.35, 0.52, 0])
        clock = Circle(radius=0.42, color=WHITE, stroke_width=6)
        clock.set_fill(opacity=0).move_to([-4.35, -0.5, 0])
        hand = Line([-4.35, -0.5, 0], [-4.35, -0.16, 0], color=GOLD,
                    stroke_width=7)
        hand2 = Line([-4.35, -0.5, 0], [-4.08, -0.5, 0], color=GOLD,
                     stroke_width=7)

        calm_b = block(4.35, CYAN)
        calm_t = txt("CALM", 54, CYAN).move_to([4.35, 1.18, 0])
        calm_s = txt("NOTHING\nON FIRE", 36, WHITE).move_to([4.35, 0.42, 0])
        flame = VGroup(
            Triangle(color=RED, fill_color=RED, fill_opacity=0.9)
            .scale(0.34).move_to([4.35, -0.48, 0]),
            Dot([4.35, -0.62, 0], radius=0.16, color=GOLD))
        flame_cross = VGroup(
            Line([3.95, -0.12, 0], [4.75, -0.88, 0], color=WHITE, stroke_width=8),
            Line([3.95, -0.88, 0], [4.75, -0.12, 0], color=WHITE, stroke_width=8))

        arrow_l = Arrow([-2.3, 0.35, 0], [-1.3, 0.35, 0], color=RED,
                        stroke_width=8, buff=0)
        arrow_r = Arrow([2.3, 0.35, 0], [1.3, 0.35, 0], color=CYAN,
                        stroke_width=8, buff=0)
        contra = txt("CONTRADICTION?", 56, GOLD).move_to([0, -2.05, 0])
        piece = DashedVMobject(
            RoundedRectangle(corner_radius=0.08, width=2.0, height=2.7)
            .move_to([0, 0.35, 0]), num_dashes=28, color=GOLD, stroke_width=6)
        qmark = txt("?", 150, GOLD).move_to([0, 0.35, 0])
        bottom = txt("A MESSAGE WITH A MISSING PIECE", 40, WHITE)
        bottom.move_to([0, -2.95, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(hurry_b, shift=RIGHT * 0.4),
                  FadeIn(hurry_t, shift=UP * 0.25), FadeIn(hurry_s),
                  run_time=1.5, rate_func=ease_out_back)
        self.play(Create(clock), FadeIn(hand), FadeIn(hand2), run_time=0.7,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(Rotate(hand, angle=-TAU * 1.5, about_point=[-4.35, -0.5, 0]),
                  Rotate(hand2, angle=-TAU * 0.5, about_point=[-4.35, -0.5, 0]),
                  run_time=1.3, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeIn(calm_b, shift=LEFT * 0.4),
                  FadeIn(calm_t, shift=UP * 0.25), FadeIn(calm_s),
                  run_time=1.5, rate_func=ease_out_back)
        self.play(FadeIn(flame, scale=0.4), run_time=0.6,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(l) for l in flame_cross], lag_ratio=0.3),
                  run_time=0.8, rate_func=rate_functions.ease_out_cubic)
        self.play(Create(arrow_l), Create(arrow_r), run_time=1.1,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(contra, scale=1.7), run_time=0.8,
                  rate_func=ease_out_back)
        for dx in [0.1, -0.16, 0.06]:
            self.play(VGroup(hurry_b, hurry_t, hurry_s, clock, hand, hand2)
                      .animate.shift(RIGHT * dx),
                      VGroup(calm_b, calm_t, calm_s, flame, flame_cross)
                      .animate.shift(LEFT * dx),
                      run_time=0.3, rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeOut(contra, shift=DOWN * 0.3), Create(piece),
                  run_time=1.5, rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(qmark, scale=2.0), run_time=0.8,
                  rate_func=ease_out_back)
        self.play(qmark.animate.scale(1.18), piece.animate.set_stroke(width=9),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(qmark.animate.scale(1 / 1.18), piece.animate.set_stroke(width=6),
                  FadeIn(bottom, shift=UP * 0.3),
                  run_time=1.1, rate_func=ease_out_back)
        self.play(qmark.animate.scale(1.14), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(qmark.animate.scale(1 / 1.14), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0012Bespoke(MotionScene):
    time_scale = 0.95
    """Mechanism not rumors: RUMOR chips dissolve into pixels that form
    two interlocking gears; gears turn, a matrix grid lights up, the
    question lands. Target 15.8s (VO 14.58)."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(12)

        title = txt("NOT RUMORS.", 68, WHITE).move_to([0, 2.9, 0])
        title2 = txt("THE MECHANISM.", 68, CYAN).move_to([0, 2.9, 0])
        chip_pos = [(-4.4, 0.95), (-1.2, 1.35), (2.2, 0.95),
                    (-2.9, -0.55), (0.6, -0.35)]
        chips = VGroup()
        for (cx, cy) in chip_pos:
            box = RoundedRectangle(corner_radius=0.3, width=3.0, height=0.95,
                                   stroke_color=MUTED, stroke_width=5,
                                   fill_color="#0B1420", fill_opacity=1)
            box.move_to([cx, cy, 0])
            lab = txt("RUMOR", 44, MUTED).move_to([cx, cy, 0])
            chips.add(VGroup(box, lab))

        gear1 = make_gear(-2.05, -0.5, 1.42, CYAN, teeth=9)
        gear2 = make_gear(0.75, -0.5, 1.05, GOLD, teeth=8)
        grid = VGroup()
        for ix in range(4):
            for iy in range(4):
                grid.add(Dot([3.85 + ix * 0.62, -1.45 + iy * 0.62, 0],
                             radius=0.13, color=CYAN if (ix + iy) % 3 else GOLD))
        question = txt("WHAT DOES THE LOCK PROTECT?", 40, GOLD)
        question.move_to([0, -2.9, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.4) for c in chips],
                              lag_ratio=0.18),
                  run_time=1.9, rate_func=ease_out_back)
        for dx in [0.09, -0.14, 0.05]:
            self.play(chips.animate.shift(RIGHT * dx), run_time=0.3,
                      rate_func=rate_functions.ease_in_out_sine)
        # chips dissolve into pixels that fly to the gear outlines
        random.seed(12)
        pixels = VGroup()
        targets = []
        for i in range(40):
            sq = Square(side_length=random.choice([0.1, 0.14, 0.18]),
                        stroke_width=0,
                        fill_color=random.choice([CYAN, GOLD, WHITE]),
                        fill_opacity=0.9)
            cx, cy = chip_pos[i % len(chip_pos)]
            sq.move_to([cx + random.uniform(-1.1, 1.1),
                        cy + random.uniform(-0.3, 0.3), 0])
            if i < 24:
                a = TAU * i / 24
                targets.append([-2.05 + 1.42 * np.cos(a),
                                -0.5 + 1.42 * np.sin(a), 0])
            else:
                a = TAU * (i - 24) / 16
                targets.append([0.75 + 1.05 * np.cos(a),
                                -0.5 + 1.05 * np.sin(a), 0])
            pixels.add(sq)
        self.play(FadeOut(chips), FadeIn(pixels), run_time=0.6,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(*[p.animate.move_to(t) for p, t in zip(pixels, targets)],
                  run_time=2.0, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeOut(pixels), FadeIn(gear1, scale=0.85),
                  FadeIn(gear2, scale=0.85),
                  run_time=1.3, rate_func=ease_out_back)
        self.play(Rotate(gear1, angle=-80 * DEGREES, about_point=[-2.05, -0.5, 0]),
                  Rotate(gear2, angle=105 * DEGREES, about_point=[0.75, -0.5, 0]),
                  run_time=1.9, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeOut(title, shift=UP * 0.25), run_time=0.55,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(title2, shift=UP * 0.25), run_time=0.65,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(LaggedStart(*[FadeIn(d, scale=0.2) for d in grid],
                              lag_ratio=0.07),
                  run_time=1.7, rate_func=rate_functions.ease_out_cubic)
        self.play(Rotate(gear1, angle=55 * DEGREES, about_point=[-2.05, -0.5, 0]),
                  Rotate(gear2, angle=-72 * DEGREES, about_point=[0.75, -0.5, 0]),
                  FadeIn(question, shift=UP * 0.3),
                  run_time=1.7, rate_func=rate_functions.ease_in_out_cubic)
        ring = self.pulse_ring([-2.05, -0.5, 0], r=0.34)
        self.play(Create(ring), ring.animate.scale(2.0).set_stroke(opacity=0),
                  run_time=0.95, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(Rotate(gear1, angle=-40 * DEGREES, about_point=[-2.05, -0.5, 0]),
                  Rotate(gear2, angle=52 * DEGREES, about_point=[0.75, -0.5, 0]),
                  run_time=1.45, rate_func=rate_functions.ease_in_out_sine)


class Shot0013Bespoke(MotionScene):
    time_scale = 0.98
    """Two strangers: browser window and server rack build, a wire draws,
    packets cross while an eye opens and tracks them, both sides light
    with the same secret, KEY EXCHANGE stamps. Target 15.8s (VO 14.21)."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(13)

        title = txt("TWO STRANGERS", 64, WHITE).move_to([0, 2.95, 0])
        # browser window
        win = RoundedRectangle(corner_radius=0.08, width=3.2, height=2.5,
                               stroke_color=CYAN, stroke_width=6,
                               fill_color="#0B1420", fill_opacity=1)
        win.move_to([-4.4, -0.35, 0])
        win_bar = Line([-6.0, 0.45, 0], [-2.8, 0.45, 0], color=CYAN,
                       stroke_width=5)
        win_dots = VGroup(*[Dot([-5.7 + i * 0.42, 0.68, 0], radius=0.09,
                                color=c)
                            for i, c in enumerate([RED, GOLD, GREEN])])
        win_lines = VGroup()
        for i, w in enumerate([2.3, 1.7, 2.0]):
            win_lines.add(Line([-5.75, -0.05 - i * 0.48, 0],
                               [-5.75 + w, -0.05 - i * 0.48, 0],
                               color=MUTED, stroke_width=7))
        browser_lab = txt("BROWSER", 36, CYAN).move_to([-4.4, -1.98, 0])
        # server rack
        rack = RoundedRectangle(corner_radius=0.08, width=2.4, height=2.9,
                                stroke_color=GOLD, stroke_width=6,
                                fill_color="#0B1420", fill_opacity=1)
        rack.move_to([4.4, -0.35, 0])
        slots = VGroup()
        for i in range(3):
            y = 0.55 - i * 0.85
            slots.add(Line([3.55, y, 0], [4.85, y, 0], color=MUTED,
                           stroke_width=7))
            slots.add(Dot([5.15, y, 0], radius=0.1, color=GREEN))
        server_lab = txt("SERVER", 36, GOLD).move_to([4.4, -2.14, 0])

        wire = Line([-2.8, -0.35, 0], [3.2, -0.35, 0], color=MUTED,
                    stroke_width=6)
        packet = Dot([-2.8, -0.35, 0], radius=0.19, color=GOLD)
        eye = make_eye(0, 1.62, w=2.5)
        anyone = txt("ANYONE CAN READ", 34, RED).move_to([0, 0.62, 0])
        secret_l = Dot([-4.4, -2.66, 0], radius=0.22, color=GREEN)
        secret_r = Dot([4.4, -2.66, 0], radius=0.22, color=GREEN)
        term = txt("KEY EXCHANGE", 60, GOLD).move_to([0, -2.92, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(win, shift=RIGHT * 0.4), Create(win_bar),
                  FadeIn(win_dots), FadeIn(browser_lab),
                  run_time=1.5, rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(l) for l in win_lines], lag_ratio=0.25),
                  run_time=1.1, rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(rack, shift=LEFT * 0.4), FadeIn(server_lab),
                  run_time=1.3, rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(s) for s in slots], lag_ratio=0.15),
                  run_time=1.1, rate_func=rate_functions.ease_out_cubic)
        self.play(Create(wire), FadeIn(packet, scale=0.3), run_time=1.1,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(packet.animate.move_to([3.2, -0.35, 0]), run_time=1.6,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeIn(eye, scale=0.5), FadeIn(anyone, shift=UP * 0.25),
                  run_time=1.2, rate_func=ease_out_back)
        self.play(packet.animate.set_color(CYAN).move_to([-2.8, -0.35, 0]),
                  VGroup(eye[1], eye[2]).animate.shift(LEFT * 0.42),
                  run_time=1.6, rate_func=rate_functions.ease_in_out_cubic)
        self.play(VGroup(eye[1], eye[2]).animate.shift(RIGHT * 0.42),
                  FadeOut(packet),
                  FadeIn(secret_l, scale=2.0), FadeIn(secret_r, scale=2.0),
                  run_time=1.3, rate_func=ease_out_back)
        self.play(FadeIn(term, scale=1.8), run_time=1.2, rate_func=ease_out_back)
        ring = self.pulse_ring([0, -2.92, 0], r=0.4)
        ring.scale([6.5, 1.0, 1.0])
        self.play(secret_l.animate.scale(1.35), secret_r.animate.scale(1.35),
                  run_time=0.75, rate_func=rate_functions.ease_in_out_sine)
        self.play(secret_l.animate.scale(1 / 1.35),
                  secret_r.animate.scale(1 / 1.35),
                  run_time=0.75, rate_func=rate_functions.ease_in_out_sine)


class Shot0014Bespoke(MotionScene):
    time_scale = 0.93
    """Public shares, private numbers: private chips stay locked in
    boxes, public shares cross on arcs, each side mixes to the same
    green secret, the eavesdropper fails, elliptic curve draws.
    Target 20.4s (VO 19.0)."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(14)

        def station(cx, letter, color):
            node = Circle(radius=0.55, stroke_color=color, stroke_width=6,
                          fill_color="#0B1420", fill_opacity=1)
            node.move_to([cx, 2.3, 0])
            lab = txt(letter, 48, color).move_to([cx, 2.3, 0])
            return VGroup(node, lab)

        left = station(-4.7, "A", CYAN)
        right = station(4.7, "B", GOLD)
        share_lab = txt("PUBLIC SHARE", 36, WHITE).move_to([0, 2.95, 0])
        share_a = VGroup(Circle(radius=0.45, stroke_width=0, fill_color=CYAN,
                                fill_opacity=1).move_to([-4.7, 1.1, 0]),
                         txt("A", 40, "#000000").move_to([-4.7, 1.1, 0]))
        share_b = VGroup(Circle(radius=0.45, stroke_width=0, fill_color=GOLD,
                                fill_opacity=1).move_to([4.7, 1.1, 0]),
                         txt("B", 40, "#000000").move_to([4.7, 1.1, 0]))

        def private_box(cx, color):
            box = RoundedRectangle(corner_radius=0.08, width=3.0, height=1.6,
                                   stroke_color=color, stroke_width=5,
                                   fill_color="#0B1420", fill_opacity=1)
            box.move_to([cx, -0.35, 0])
            lab = txt("PRIVATE", 34, color).move_to([cx, 0.05, 0])
            chip = Dot([cx, -0.65, 0], radius=0.34, color=color)
            return VGroup(box, lab, chip)

        priv_a = private_box(-4.7, CYAN)
        priv_b = private_box(4.7, GOLD)
        eye = make_eye(0, 1.85, w=2.2)
        secret_a = Dot([-4.7, -1.95, 0], radius=0.34, color=GREEN)
        secret_b = Dot([4.7, -1.95, 0], radius=0.34, color=GREEN)
        link = DashedLine([-4.25, -1.95, 0], [4.25, -1.95, 0], color=GREEN,
                          stroke_width=5)
        fail_dot = VGroup(Circle(radius=0.4, stroke_width=0, fill_color=MUTED,
                                 fill_opacity=1).move_to([0, 0.75, 0]),
                          txt("?", 40, "#000000").move_to([0, 0.75, 0]))
        fail_cross = VGroup(
            Line([-0.42, 1.17, 0], [0.42, 0.33, 0], color=RED, stroke_width=8),
            Line([-0.42, 0.33, 0], [0.42, 1.17, 0], color=RED, stroke_width=8))
        same = txt("SAME SECRET", 56, GREEN).move_to([0, -3.0, 0])
        ec_text = txt("ELLIPTIC CURVES TODAY", 44, CYAN).move_to([0, -3.08, 0])
        ellipse = Ellipse(width=3.4, height=1.25, color=CYAN, stroke_width=6)
        ellipse.set_fill(opacity=0).move_to([0, -1.95, 0])

        self.play(FadeIn(left, shift=RIGHT * 0.4), run_time=1.3,
                  rate_func=ease_out_back)
        self.play(FadeIn(right, shift=LEFT * 0.4), run_time=1.3,
                  rate_func=ease_out_back)
        self.play(FadeIn(priv_a, shift=UP * 0.35), FadeIn(priv_b, shift=UP * 0.35),
                  run_time=1.6, rate_func=ease_out_back)
        self.play(priv_a[2].animate.scale(1.3), priv_b[2].animate.scale(1.3),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(priv_a[2].animate.scale(1 / 1.3),
                  priv_b[2].animate.scale(1 / 1.3),
                  FadeIn(share_lab, shift=UP * 0.25),
                  FadeIn(share_a, scale=0.3), FadeIn(share_b, scale=0.3),
                  run_time=1.2, rate_func=ease_out_back)
        # shares cross: A arcs over the top, B arcs underneath
        path_a = ArcBetweenPoints([-4.7, 1.1, 0], [4.7, 1.1, 0], angle=-0.68)
        path_b = ArcBetweenPoints([4.7, 1.1, 0], [-4.7, 1.1, 0], angle=-0.22)
        self.play(MoveAlongPath(share_a, path_a), MoveAlongPath(share_b, path_b),
                  run_time=2.1, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeIn(eye, scale=0.5), run_time=1.1, rate_func=ease_out_back)
        # mix on the left: B's share drops and turns into the secret
        route_b = VMobject()
        route_b.set_points_as_corners([[-4.7, 1.1, 0], [-2.55, 1.1, 0],
                                       [-2.55, -1.95, 0], [-4.7, -1.95, 0]])
        self.play(MoveAlongPath(share_b, route_b),
                  priv_a[0].animate.set_stroke(width=9),
                  run_time=1.7, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeOut(share_b, scale=0.6), FadeIn(secret_a, scale=0.6),
                  priv_a[0].animate.set_stroke(width=5),
                  run_time=0.9, rate_func=ease_out_back)
        # mix on the right
        route_a = VMobject()
        route_a.set_points_as_corners([[4.7, 1.1, 0], [2.55, 1.1, 0],
                                       [2.55, -1.95, 0], [4.7, -1.95, 0]])
        self.play(MoveAlongPath(share_a, route_a),
                  priv_b[0].animate.set_stroke(width=9),
                  run_time=1.7, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeOut(share_a, scale=0.6), FadeIn(secret_b, scale=0.6),
                  priv_b[0].animate.set_stroke(width=5),
                  run_time=0.9, rate_func=ease_out_back)
        self.play(Create(link), FadeIn(same, scale=1.6), run_time=1.4,
                  rate_func=ease_out_back)
        self.play(FadeIn(fail_dot, scale=0.4), run_time=0.8,
                  rate_func=ease_out_back)
        for dx in [0.1, -0.16, 0.06]:
            self.play(fail_dot.animate.shift(RIGHT * dx), run_time=0.28,
                      rate_func=rate_functions.ease_in_out_sine)
        self.play(LaggedStart(*[Create(l) for l in fail_cross], lag_ratio=0.3),
                  run_time=0.8, rate_func=rate_functions.ease_out_cubic)
        self.play(FadeOut(link), FadeOut(same, shift=DOWN * 0.2),
                  run_time=0.7, rate_func=rate_functions.ease_in_cubic)
        self.play(Create(ellipse), FadeIn(ec_text, shift=UP * 0.2),
                  run_time=1.0, rate_func=rate_functions.ease_out_cubic)
        self.play(secret_a.animate.scale(1.3), secret_b.animate.scale(1.3),
                  ellipse.animate.scale(1.06),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        self.play(secret_a.animate.scale(1 / 1.3),
                  secret_b.animate.scale(1 / 1.3),
                  ellipse.animate.scale(1 / 1.06),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)


class Shot0015Bespoke(MotionScene):
    time_scale = 0.97
    """Handshake exposed: left handshake clasp flickers and cracks under
    an eye; right conversation bubbles stream steadily behind a lock
    with a SAFE stamp. Target 18.8s (VO 17.42)."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(15)

        lab_l = txt("HANDSHAKE", 48, RED).move_to([-3.4, 2.7, 0])
        lab_r = txt("CONVERSATION", 48, GREEN).move_to([3.4, 2.7, 0])
        divider = DashedLine([0, 2.1, 0], [0, -2.1, 0], color=FAINT,
                             stroke_width=5)
        # handshake: two angled blocks meeting at a gold contact point
        block_l = RoundedRectangle(corner_radius=0.12, width=2.2, height=0.95,
                                   stroke_width=0, fill_color=CYAN,
                                   fill_opacity=1)
        block_l.move_to([-4.55, 0.72, 0]).rotate(-24 * DEGREES)
        block_r = RoundedRectangle(corner_radius=0.12, width=2.2, height=0.95,
                                   stroke_width=0, fill_color=GOLD,
                                   fill_opacity=1)
        block_r.move_to([-2.25, 0.72, 0]).rotate(24 * DEGREES)
        contact = Dot([-3.4, 0.32, 0], radius=0.2, color=WHITE)
        handshake = VGroup(block_l, block_r, contact)
        crack = VMobject(color=RED, stroke_width=6)
        crack.set_points_as_corners([[-3.4, 1.1, 0], [-3.15, 0.72, 0],
                                     [-3.55, 0.38, 0], [-3.3, -0.05, 0]])
        eye = make_eye(-3.4, 1.92, w=1.8)
        exposed = txt("EXPOSED", 44, RED).move_to([-3.4, -1.85, 0])

        bubbles = VGroup()
        for i, (bx, by, bw) in enumerate([(2.5, 1.6, 2.6), (4.3, 0.85, 2.6),
                                          (2.5, 0.1, 2.6)]):
            bub = RoundedRectangle(corner_radius=0.28, width=bw, height=0.68,
                                   stroke_color=GREEN, stroke_width=5,
                                   fill_color="#0B1420", fill_opacity=1)
            bub.move_to([bx, by, 0])
            dots = VGroup(*[Dot([bx - 0.55 + j * 0.55, by, 0], radius=0.1,
                                color=GREEN) for j in range(3)])
            bubbles.add(VGroup(bub, dots))
        wire_l = Line([-6.2, -0.95, 0], [0, -0.95, 0], color=MUTED,
                      stroke_width=7)
        wire_r = Line([0, -0.95, 0], [6.2, -0.95, 0], color=GREEN,
                      stroke_width=7)
        lock = make_lock(4.7, -0.95, s=0.52, body_color=GREEN,
                         hole_color="#000000")
        safe = txt("SAFE", 44, GREEN).move_to([4.7, -1.95, 0])
        bottom = txt("THE HANDSHAKE IS EXPOSED", 44, WHITE)
        bottom.move_to([0, -3.0, 0])
        packets = VGroup(*[Dot([0.5 + i * 1.15, -0.95, 0], radius=0.13,
                               color=WHITE) for i in range(4)])
        packets.set_z_index(-1)

        self.play(FadeIn(lab_l, shift=UP * 0.3), FadeIn(lab_r, shift=UP * 0.3),
                  Create(divider), run_time=1.3, rate_func=ease_out_back)
        self.play(Create(wire_l), Create(wire_r), run_time=1.3,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(block_l, shift=RIGHT * 0.7),
                  FadeIn(block_r, shift=LEFT * 0.7), run_time=1.5,
                  rate_func=ease_out_back)
        self.play(FadeIn(contact, scale=2.2), run_time=0.7,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.3) for b in bubbles],
                              lag_ratio=0.3),
                  run_time=1.9, rate_func=ease_out_back)
        self.play(FadeIn(packets), run_time=0.5,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(packets.animate.shift(RIGHT * 1.15), run_time=1.3,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.play(packets.animate.shift(LEFT * 1.15), FadeOut(packets),
                  LaggedStart(FadeIn(lock[0], shift=DOWN * 0.25),
                              FadeIn(lock[1], shift=UP * 0.25),
                              FadeIn(lock[2], scale=0.3), lag_ratio=0.25),
                  run_time=1.5, rate_func=ease_out_back)
        self.play(FadeIn(safe, scale=1.8), run_time=0.9, rate_func=ease_out_back)
        # handshake flickers, cracks, eye opens over it
        for op in [0.25, 1.0, 0.35, 1.0]:
            self.play(handshake.animate.set_opacity(op), run_time=0.32,
                      rate_func=rate_functions.ease_in_out_sine)
        self.play(Create(crack), wire_l.animate.set_color(RED), run_time=1.0,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(eye, scale=0.5), FadeIn(exposed, scale=1.8),
                  run_time=1.2, rate_func=ease_out_back)
        self.play(FadeIn(bottom, shift=UP * 0.3), run_time=1.3,
                  rate_func=ease_out_back)
        # conversation keeps streaming while handshake flickers again
        packets2 = VGroup(*[Dot([0.5 + i * 1.15, -0.95, 0], radius=0.13,
                                color=WHITE) for i in range(4)])
        packets2.set_z_index(-1)
        self.play(FadeIn(packets2), handshake.animate.set_opacity(0.3),
                  run_time=0.6, rate_func=rate_functions.ease_in_out_sine)
        self.play(packets2.animate.shift(RIGHT * 1.15),
                  handshake.animate.set_opacity(1.0),
                  run_time=1.3, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeOut(packets2), safe.animate.scale(1.15),
                  exposed.animate.scale(1.12),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        self.play(safe.animate.scale(1 / 1.15),
                  exposed.animate.scale(1 / 1.12),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)


class Shot0016Bespoke(MotionScene):
    time_scale = 0.885
    """Shor 1994: year counts up, quantum cube assembles with an orbiting
    electron, exponential vs polynomial curves race, then factoring and
    discrete-log branches crack the RSA and elliptic-curve locks.
    Target 27.8s (VO 26.58)."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(16)

        years = [txt(str(y), 100, WHITE).move_to([0, 2.65, 0])
                 for y in (1990, 1991, 1992, 1993, 1994)]
        shor = txt("PETER SHOR", 56, GOLD).move_to([0, -2.35, 0])
        # wireframe cube
        front = Square(side_length=2.0, color=CYAN, stroke_width=6)
        front.set_fill(opacity=0).move_to([-0.38, -0.3, 0])
        back = Square(side_length=2.0, color=CYAN, stroke_width=6)
        back.set_fill(opacity=0).move_to([0.38, 0.42, 0])
        conns = VGroup()
        for fx, fy in [(-1.38, -1.3), (0.62, -1.3), (0.62, 0.7), (-1.38, 0.7)]:
            conns.add(Line([fx, fy, 0], [fx + 0.76, fy + 0.72, 0],
                           color=MUTED, stroke_width=5))
        cube_dots = VGroup()
        for ix in range(3):
            for iy in range(3):
                cube_dots.add(Dot([-0.95 + ix * 0.57, -0.87 + iy * 0.57, 0],
                                  radius=0.09, color=GOLD))
        orbit = Circle(radius=1.85, color=FAINT, stroke_width=4)
        orbit.set_fill(opacity=0).move_to([0, 0.06, 0])
        electron = Dot([1.85, 0.06, 0], radius=0.16, color=GOLD)

        self.play(FadeIn(years[0], shift=UP * 0.3), run_time=0.9,
                  rate_func=ease_out_back)
        for a, b in zip(years, years[1:]):
            self.play(FadeOut(a), run_time=0.18,
                      rate_func=rate_functions.ease_in_cubic)
            self.play(FadeIn(b), run_time=0.24,
                      rate_func=rate_functions.ease_out_cubic)
        year = years[-1]
        self.play(Create(front), Create(back), run_time=1.4,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(LaggedStart(*[Create(c) for c in conns], lag_ratio=0.2),
                  LaggedStart(*[FadeIn(d, scale=0.2) for d in cube_dots],
                              lag_ratio=0.08),
                  run_time=1.6, rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(shor, shift=UP * 0.3), Create(orbit),
                  FadeIn(electron, scale=0.3), run_time=1.2,
                  rate_func=ease_out_back)
        self.play(MoveAlongPath(electron, orbit), run_time=2.0,
                  rate_func=rate_functions.ease_in_out_cubic)
        # year shrinks to a header, cube clears, curves race
        small_year = txt("1994", 44, MUTED).move_to([0, 3.05, 0])
        self.play(FadeOut(year),
                  FadeOut(VGroup(front, back, conns, cube_dots, orbit,
                                 electron, shor)),
                  run_time=0.6, rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(small_year), run_time=0.7,
                  rate_func=rate_functions.ease_out_cubic)

        axis_x = Arrow([-4.6, -2.2, 0], [5.6, -2.2, 0], color=MUTED,
                       stroke_width=6, buff=0)
        axis_y = Arrow([-4.6, -2.2, 0], [-4.6, 2.3, 0], color=MUTED,
                       stroke_width=6, buff=0)
        exp_pts = [[-4.6 + 9.2 * t,
                    -2.2 + 4.3 * (np.exp(3.2 * t) - 1) / (np.exp(3.2) - 1), 0]
                   for t in np.linspace(0, 1, 40)]
        exp_curve = VMobject(color=RED, stroke_width=8)
        exp_curve.set_points_smoothly(exp_pts)
        poly_pts = [[-4.6 + 9.8 * t, -2.2 + 1.9 * t ** 1.7, 0]
                    for t in np.linspace(0, 1, 40)]
        poly_curve = VMobject(color=CYAN, stroke_width=8)
        poly_curve.set_points_smoothly(poly_pts)
        exp_lab = txt("EXPONENTIAL", 38, RED).move_to([2.45, 2.45, 0])
        poly_lab = txt("POLYNOMIAL", 38, CYAN).move_to([3.55, -1.62, 0])
        gap = DoubleArrow([5.0, -0.35, 0], [5.0, 1.95, 0], color=GOLD,
                          stroke_width=6, buff=0)

        self.play(Create(axis_x), Create(axis_y), run_time=1.2,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(Create(exp_curve), FadeIn(exp_lab, shift=UP * 0.25),
                  run_time=1.8, rate_func=rate_functions.ease_in_out_cubic)
        self.play(Create(poly_curve), FadeIn(poly_lab, shift=UP * 0.25),
                  run_time=1.8, rate_func=rate_functions.ease_in_out_cubic)
        self.play(Create(gap), run_time=1.0,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(gap.animate.scale(1.08), run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeOut(VGroup(axis_x, axis_y, exp_curve, poly_curve,
                                 exp_lab, poly_lab, gap)),
                  run_time=1.0, rate_func=rate_functions.ease_in_out_cubic)

        # two branches crack two locks
        fact = txt("FACTORING", 48, CYAN).move_to([-3.4, 2.35, 0])
        dlog = txt("DISCRETE LOGS", 48, GOLD).move_to([3.4, 2.35, 0])
        arrow_a = Arrow([-3.4, 1.98, 0], [-3.4, 1.85, 0], color=CYAN,
                        stroke_width=8, buff=0)
        arrow_b = Arrow([3.4, 1.98, 0], [3.4, 1.48, 0], color=GOLD,
                        stroke_width=8, buff=0)
        rsa = make_lock(-3.4, 0.05, s=0.92)
        rsa_lab = txt("RSA", 44, WHITE).move_to([-3.4, -1.5, 0])
        ellipse = Ellipse(width=3.8, height=2.6, color=GOLD, stroke_width=6)
        ellipse.set_fill(opacity=0).move_to([3.4, 0.05, 0])
        ec_lock = make_lock(3.4, 0.05, s=0.68)
        ec_lab = txt("ELLIPTIC CURVES", 38, WHITE).move_to([3.4, -1.68, 0])
        crack_a = VMobject(color=RED, stroke_width=6)
        crack_a.set_points_as_corners([[-3.85, 0.75, 0], [-3.5, 0.3, 0],
                                       [-3.8, -0.15, 0], [-3.35, -0.7, 0]])
        crack_b = VMobject(color=RED, stroke_width=6)
        crack_b.set_points_as_corners([[3.05, 0.62, 0], [3.35, 0.2, 0],
                                       [3.1, -0.25, 0], [3.5, -0.62, 0]])
        bottom = txt("BREAKS TODAY'S HANDSHAKE", 44, RED).move_to([0, -2.9, 0])

        self.play(FadeIn(fact, shift=UP * 0.3), Create(arrow_a), run_time=1.3,
                  rate_func=ease_out_back)
        self.play(LaggedStart(FadeIn(rsa[0], shift=DOWN * 0.3),
                              FadeIn(rsa[1], shift=UP * 0.3),
                              FadeIn(rsa[2], scale=0.3), FadeIn(rsa_lab),
                              lag_ratio=0.25),
                  run_time=1.6, rate_func=ease_out_back)
        for dx in [0.12, -0.18, 0.08]:
            self.play(rsa.animate.shift(RIGHT * dx), run_time=0.3,
                      rate_func=rate_functions.ease_in_out_sine)
        self.play(Create(crack_a), run_time=0.9,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(dlog, shift=UP * 0.3), Create(arrow_b), run_time=1.3,
                  rate_func=ease_out_back)
        self.play(Create(ellipse), run_time=1.2,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.play(LaggedStart(FadeIn(ec_lock[0], shift=DOWN * 0.3),
                              FadeIn(ec_lock[1], shift=UP * 0.3),
                              FadeIn(ec_lock[2], scale=0.3), FadeIn(ec_lab),
                              lag_ratio=0.25),
                  run_time=1.6, rate_func=ease_out_back)
        for dx in [0.12, -0.18, 0.08]:
            self.play(VGroup(ec_lock, ellipse).animate.shift(RIGHT * dx),
                      run_time=0.3, rate_func=rate_functions.ease_in_out_sine)
        self.play(Create(crack_b), run_time=0.9,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(bottom, scale=1.6), run_time=1.2,
                  rate_func=ease_out_back)
        self.play(VGroup(rsa, crack_a).animate.shift(DOWN * 0.14),
                  VGroup(ec_lock, crack_b).animate.shift(DOWN * 0.14),
                  run_time=0.85, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(rsa, crack_a).animate.shift(UP * 0.14),
                  VGroup(ec_lock, crack_b).animate.shift(UP * 0.14),
                  bottom.animate.scale(1.06),
                  run_time=0.85, rate_func=rate_functions.ease_in_out_sine)
