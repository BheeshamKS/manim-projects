"""Motion-dense samples: something visibly changes every 1-2 seconds.
Layered: drifting pixel field, kinetic text, building diagram,
travelling accents, camera push. Uncluttered: max 3 text lines.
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


class MotionScene(Scene):
    def field_with_drift(self, seed=3):
        field = pixel_field(seed)
        self.add(field)
        field.add_updater(lambda m, dt: m.shift(LEFT * dt * 0.14))
        return field

    def pulse_ring(self, centre, color=GOLD, r=0.5):
        ring = Circle(radius=r, color=color, stroke_width=6)
        ring.set_fill(opacity=0)
        ring.move_to(centre)
        return ring


class Shot0002Motion(MotionScene):
    """Real on paper / unrunnable at real sizes: a paper slab builds,
    a scale bar grows past the frame, numbers count, ring pulses."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(2)
        dur = 18.2

        title = txt("REAL ON PAPER", 76, WHITE)
        if title.width > 8.9:  # keep clear of paper left edge (3.1)
            title.scale(8.9 / title.width)
        title.move_to([-6.3, 2.45, 0], aligned_edge=LEFT)
        sub = txt("UNRUNNABLE AT\nREAL SIZES", 64, CYAN)
        sub.move_to([-6.3, 0.9, 0], aligned_edge=LEFT)

        # paper: pixel-stepped slab that assembles line by line
        paper = RoundedRectangle(corner_radius=0.06, width=3.2, height=3.7,
                                 stroke_color=MUTED, stroke_width=4,
                                 fill_color="#0B1420", fill_opacity=1)
        paper.move_to([4.7, 0.55, 0])
        lines = VGroup()
        for i in range(6):
            w = random.Random(i).uniform(1.6, 2.7)
            ln = Line([4.7 - 1.25, 1.95 - i * 0.42, 0],
                      [4.7 - 1.25 + w * 0.9, 1.95 - i * 0.42, 0],
                      color=CYAN if i % 3 else GOLD, stroke_width=7)
            lines.add(ln)
        stamp = txt("REAL", 42, GOLD).rotate(-10 * DEGREES)
        stamp.move_to([4.7, -0.82, 0])

        # scale bar under everything: grows, breaks the frame
        bar_bg = Line([-6.3, -2.9, 0], [6.3, -2.9, 0], color=FAINT,
                      stroke_width=16)
        bar = Line([-6.3, -2.9, 0], [-6.29, -2.9, 0], color=RED,
                   stroke_width=16)
        bar_label = txt("ATTACK COST", 40, RED).move_to([-6.3, -2.25, 0],
                                                        aligned_edge=LEFT)
        counter = txt("2^10", 56, GOLD).move_to([6.3, -2.25, 0], aligned_edge=RIGHT)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(paper, shift=RIGHT * 0.4), run_time=1.0,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.14),
                  run_time=2.2, rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(sub, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        # scale 1.35 max: stamp entrance stays inside paper margins
        self.play(FadeIn(stamp, scale=1.35), run_time=0.6,
                  rate_func=ease_out_back)
        ring = self.pulse_ring([4.7, -0.82, 0], r=0.18)
        self.play(Create(ring), ring.animate.scale(2.2).set_stroke(opacity=0),
                  run_time=1.0, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(Create(bar_bg), FadeIn(bar_label), FadeIn(counter),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        # bar grows in stages, counter jumps: visual change every beat
        stages = [("2^100", -2.5), ("2^400", 0.6), ("2^1000", 3.8),
                  ("2^1000+", 6.3)]
        for label, x in stages:
            new_bar = Line([-6.3, -2.9, 0], [x, -2.9, 0], color=RED,
                           stroke_width=16)
            new_counter = txt(label, 56, GOLD).move_to([6.3, -2.25, 0], aligned_edge=RIGHT)
            # fade-swap counter (no Transform between different strings);
            # bar contained at x<=6.3
            self.play(Transform(bar, new_bar),
                      FadeOut(counter, shift=0),
                      paper.animate.shift(UP * 0.07),
                      run_time=1.4, rate_func=rate_functions.ease_in_out_cubic)
            self.play(FadeIn(new_counter, shift=UP * 0.15),
                      paper.animate.shift(DOWN * 0.07), run_time=0.8,
                      rate_func=ease_out_back)
            counter = new_counter
        # final push: everything scales slightly, stamp pulses
        self.play(stamp.animate.scale(1.12), run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(stamp.animate.scale(1 / 1.12), run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0003Motion(MotionScene):
    """Did the lock break? Lock assembles, shakes, question marks rain,
    answer stamp lands: NO. Then why did everyone move?"""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(3)

        # left-aligned at safe margin (width 8.75 -> right 2.45)
        q1 = txt("DID THE LOCK\nBREAK?", 84, WHITE).move_to(
            [-6.3, 2.25, 0], aligned_edge=LEFT)
        # lock built from pixel blocks
        body = RoundedRectangle(corner_radius=0.08, width=2.6, height=2.1,
                                stroke_width=0, fill_color=FAINT,
                                fill_opacity=1).move_to([0, -1.15, 0])
        shackle = Arc(radius=0.85, start_angle=0, angle=PI, color=MUTED,
                      stroke_width=22).move_arc_center_to([0, -0.1, 0])
        shackle.set_fill(opacity=0)
        hole = Dot([0, -1.15, 0], radius=0.24, color=GOLD)
        lock = VGroup(shackle, body, hole)

        marks = VGroup()
        # fixed zones: left column and lower-right only, so nothing can
        # land on the title, the lock, or the NO. stamp at [4.35, 0.9]
        mark_spots = [(-5.85, 0.5, 110), (-4.6, -0.7, 84), (-5.85, -1.9, 96),
                      (-3.8, 0.7, 76), (4.0, -1.0, 96), (5.5, -2.0, 110),
                      (5.85, -0.7, 76), (3.8, -2.2, 76)]
        for i, (mx, my, ms) in enumerate(mark_spots):
            m = txt("?", ms, [CYAN, GOLD, MUTED][i % 3])
            m.move_to([mx, my, 0])
            marks.add(m)

        self.play(FadeIn(q1, shift=UP * 0.35), run_time=1.2,
                  rate_func=ease_out_back)
        self.play(LaggedStart(FadeIn(shackle, shift=DOWN * 0.3),
                              FadeIn(body, shift=UP * 0.3),
                              FadeIn(hole, scale=0.3), lag_ratio=0.25),
                  run_time=1.8, rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.5) for m in marks],
                              lag_ratio=0.1),
                  run_time=1.8, rate_func=rate_functions.ease_out_cubic)
        # lock shakes: trying to break it
        for dx in [0.14, -0.22, 0.18, -0.1, 0]:
            self.play(lock.animate.shift(RIGHT * dx), run_time=0.32,
                      rate_func=rate_functions.ease_in_out_sine)
        ring = self.pulse_ring([0, -1.15, 0], color=CYAN, r=0.7)
        self.play(Create(ring), ring.animate.scale(3.2).set_stroke(opacity=0),
                  run_time=1.1, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(FadeOut(marks, shift=UP * 0.4), run_time=0.6,
                  rate_func=rate_functions.ease_out_cubic)
        # centre 4.35, entrance scale 1.3: right edge max ~6.25, no clip
        no = txt("NO.", 120, GOLD).move_to([4.35, 0.9, 0])
        self.play(FadeIn(no, scale=1.3), run_time=0.7, rate_func=ease_out_back)
        q2 = txt("WHY DID EVERYONE MOVE?", 56, CYAN).move_to([0, -3.25, 0])
        self.play(FadeIn(q2, shift=UP * 0.3),
                  run_time=1.4, rate_func=ease_out_back)
        self.play(lock.animate.shift(UP * 0.12), run_time=0.9,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(lock.animate.shift(DOWN * 0.12), run_time=0.9,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0005Motion(MotionScene):
    """Title shot: lock made of noise. Noise particles swarm into a
    lock shape, title builds word by word, beam sweeps."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(5)
        random.seed(11)
        swarm = VGroup()
        for _ in range(90):
            s = Square(side_length=random.choice([0.07, 0.1, 0.14]),
                       stroke_width=0,
                       fill_color=random.choice([CYAN, WHITE, GOLD]),
                       fill_opacity=random.uniform(0.35, 0.95))
            s.move_to([random.uniform(-6.5, 6.5), random.uniform(-3.5, 3.5), 0])
            swarm.add(s)
        self.add(swarm)
        # swarm converges to a ring (the lock's shackle) + block
        targets = []
        for i, sq in enumerate(swarm):
            if i < 45:
                a = PI * i / 44
                targets.append([4.9 + 0.9 * np.cos(a), 0.2 + 0.9 * np.sin(a), 0])
            else:
                j = i - 45
                targets.append([4.9 + (j % 9 - 4) * 0.24,
                                -0.3 - (j // 9) * 0.34, 0])
        self.play(*[sq.animate.move_to(t) for sq, t in zip(swarm, targets)],
                  run_time=2.6, rate_func=rate_functions.ease_in_out_cubic)

        words = ["A LOCK", "MADE OF NOISE", "THE GALACTIC", "ATTACK"]
        cols = [WHITE, CYAN, GOLD, GOLD]
        group = VGroup()
        for i, (w, c) in enumerate(zip(words, cols)):
            t = txt(w, 72 if i < 2 else 80, c)
            if t.width > 8.6:
                t.scale(8.6 / t.width)
            t.move_to([-6.3, 2.5 - i * 1.25, 0], aligned_edge=LEFT)
            group.add(t)
        for t in group:
            self.play(FadeIn(t, shift=RIGHT * 0.4), run_time=0.95,
                      rate_func=ease_out_back)
            self.play(swarm.animate.shift(UP * 0.06), run_time=0.45,
                      rate_func=rate_functions.ease_in_out_sine)
        beam = Line([-6.3, -3.1, 0], [-6.3, -3.1, 0], color=CYAN, stroke_width=10)
        self.add(beam)
        self.play(beam.animate.put_start_and_end_on([-6.3, -3.1, 0],
                                                    [6.3, -3.1, 0]),
                  run_time=1.6, rate_func=rate_functions.ease_in_out_cubic)
        self.play(swarm.animate.shift(DOWN * 0.1), run_time=0.9,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(swarm.animate.shift(UP * 0.1), run_time=0.9,
                  rate_func=rate_functions.ease_in_out_sine)
