"""Bespoke opening shots matching approved samples 2/3/5 standard.
Each: build -> transform -> payoff, event every 1-2s, protected zones.
"""
import random
from manim import *
from impress_samples import MotionScene, txt, ease_out_back, WHITE, MUTED, FAINT, CYAN, GOLD, RED


class Bespoke0001(MotionScene):
    """2^1000 counts up, lattice assembles, cost bar fills to margin.
    All text left-aligned at x=-6.3 (hero 8.33 wide -> right 2.03,
    lattice starts 2.52); fade-swap hero, never Transform text.
    VO 15s -> ~16.3s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(1)
        hero = txt("2^1000", 150, WHITE).move_to([-6.3, 1.9, 0],
                                                 aligned_edge=LEFT)
        hold = txt("HOLD THAT NUMBER", 54, CYAN).move_to([-6.3, 0.55, 0],
                                                         aligned_edge=LEFT)
        below = txt("EVEN THIS IS FAR\nBELOW IT", 50, GOLD).move_to(
            [-6.3, -0.85, 0], aligned_edge=LEFT)
        # lattice of pixel points assembling right zone
        pts = VGroup()
        for i in range(5):
            for j in range(5):
                pts.add(Square(side_length=0.16, stroke_width=0,
                               fill_color=CYAN if (i+j) % 3 else GOLD,
                               fill_opacity=0.95).move_to(
                                   [2.6 + i*0.72, -1.2 + j*0.72, 0]))
        lines = VGroup(*[Line([2.6+i*0.72, -1.2, 0], [2.6+i*0.72, 1.68, 0],
                              color=FAINT, stroke_width=3) for i in range(5)])
        bar_bg = Line([-6.3, -2.95, 0], [6.3, -2.95, 0], color=FAINT, stroke_width=16)
        bar = Line([-6.3, -2.95, 0], [-6.29, -2.95, 0], color=RED, stroke_width=16)
        label = txt("ATTACK COST", 40, RED).move_to([-6.3, -2.3, 0], aligned_edge=LEFT)
        for s in ["2^10", "2^100", "2^500", "2^1000"]:
            h = txt(s, 150, WHITE).move_to([-6.3, 1.9, 0], aligned_edge=LEFT)
            if s == "2^10":
                self.play(FadeIn(h, shift=UP*0.3), run_time=1.0, rate_func=ease_out_back)
            else:
                # fade-swap: left-aligned prefix stays put, no morph garble
                self.play(FadeOut(hero, shift=0), FadeIn(h, shift=0),
                          run_time=0.95,
                          rate_func=rate_functions.ease_in_out_cubic)
            hero = h
        self.play(FadeIn(hold, shift=UP*0.25), run_time=0.95, rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(p, scale=0.3) for p in pts], lag_ratio=0.03),
                  Create(lines), run_time=2.2, rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(below, shift=UP*0.25), run_time=1.0, rate_func=ease_out_back)
        self.play(Create(bar_bg), FadeIn(label), run_time=0.8)
        for x in [-2.5, 0.8, 4.2, 6.3]:  # contained: ends at safe margin
            self.play(Transform(bar, Line([-6.3, -2.95, 0], [x, -2.95, 0],
                                          color=RED, stroke_width=16)),
                      pts.animate.shift(UP*0.07), run_time=1.15,
                      rate_func=rate_functions.ease_in_out_cubic)
            self.play(pts.animate.shift(DOWN*0.07), run_time=0.45,
                      rate_func=rate_functions.ease_in_out_sine)
        ring = self.pulse_ring([4.05, 0.25, 0], r=0.8)
        self.play(Create(ring), ring.animate.scale(2.4).set_stroke(opacity=0),
                  run_time=1.1, rate_func=rate_functions.ease_out_cubic)


class Bespoke0004(MotionScene):
    """Three questions stack, each with its own icon beat."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(4)
        qs = [("NSA: MOVE NOW?", WHITE, 2.45),
              ("CLOUDFLARE: 2027?", CYAN, 0.85),
              ("UNBROKEN, BUT NERVOUS?", GOLD, -0.75)]
        marks = []
        for i, (s, c, y) in enumerate(qs):
            t = txt(s, 72, c).move_to([-6.3, y, 0], aligned_edge=LEFT)
            if t.width > 9.5:
                t.scale(9.5/t.width)
            self.play(FadeIn(t, shift=RIGHT*0.4), run_time=1.2, rate_func=ease_out_back)
            m = txt("?", 90, c).move_to([5.6, y, 0])
            marks.append(m)
            self.play(FadeIn(m, scale=2.0), run_time=0.8, rate_func=ease_out_back)
            self.play(m.animate.shift(UP*0.12), run_time=0.7,
                      rate_func=rate_functions.ease_in_out_sine)
            self.play(m.animate.shift(DOWN*0.12), run_time=0.7,
                      rate_func=rate_functions.ease_in_out_sine)
        beam = Line([-6.3, -2.5, 0], [-6.3, -2.5, 0], color=CYAN, stroke_width=10)
        self.add(beam)
        self.play(beam.animate.put_start_and_end_on([-6.3, -2.5, 0], [6.3, -2.5, 0]),
                  *[m.animate.scale(1.15) for m in marks], run_time=1.8,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.play(*[m.animate.scale(1/1.15) for m in marks], run_time=1.0,
                  rate_func=rate_functions.ease_in_out_sine)


class Bespoke0005(MotionScene):
    """Approved swarm title, extended to full voiceover length."""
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
            s.move_to([random.uniform(-6.2, 6.2), random.uniform(-3.3, 3.3), 0])
            swarm.add(s)
        self.add(swarm)
        targets = []
        for i, sq in enumerate(swarm):
            if i < 45:
                a = PI * i / 44
                targets.append([4.9 + 0.95*np.cos(a), 0.9 + 0.95*np.sin(a), 0])
            else:
                targets.append([4.9 + random.uniform(-1.05, 1.05),
                                -0.7 + random.uniform(-0.85, 0.85), 0])
        self.play(*[sq.animate.move_to(t) for sq, t in zip(swarm, targets)],
                  run_time=2.8, rate_func=rate_functions.ease_in_out_cubic)
        words = [("A LOCK", WHITE), ("MADE OF NOISE", CYAN),
                 ("FASTER IS NOT BROKEN", CYAN), ("THE GALACTIC", GOLD),
                 ("ATTACK", GOLD)]
        for i, (w, c) in enumerate(words):
            t = txt(w, 68, c)
            if t.width > 8.4:
                t.scale(8.4/t.width)
            t.move_to([-6.3, 2.6 - i*1.08, 0], aligned_edge=LEFT)
            self.play(FadeIn(t, shift=RIGHT*0.4), run_time=1.1, rate_func=ease_out_back)
            self.play(swarm.animate.shift(UP*0.08), run_time=0.65,
                      rate_func=rate_functions.ease_in_out_sine)
            self.play(swarm.animate.shift(DOWN*0.08), run_time=0.65,
                      rate_func=rate_functions.ease_in_out_sine)
        beam = Line([-6.3, -3.15, 0], [-6.3, -3.15, 0], color=CYAN, stroke_width=10)
        self.add(beam)
        self.play(beam.animate.put_start_and_end_on([-6.3, -3.15, 0], [6.3, -3.15, 0]),
                  run_time=1.7, rate_func=rate_functions.ease_in_out_cubic)
        ring = self.pulse_ring([4.9, 0.1, 0], r=0.8)
        self.play(Create(ring), ring.animate.scale(2.25).set_stroke(opacity=0),
                  run_time=1.3, rate_func=rate_functions.ease_out_cubic)


class Bespoke0007(MotionScene):
    """Rumour vacuum: guesses appear, get crossed out, lock remains."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(7)
        title = txt("RUMOURS, NO FACTS", 72, WHITE).move_to([0, 2.75, 0])
        self.play(FadeIn(title, shift=UP*0.3), run_time=1.2, rate_func=ease_out_back)
        guesses = [("RSA?", -4.2), ("LATTICES?", 0), ("NOBODY KNEW", 4.2)]
        for s, x in guesses:
            t = txt(s, 60, CYAN if s != "NOBODY KNEW" else GOLD).move_to([x, 0.9, 0])
            if t.width > 3.8:
                t.scale(3.8/t.width)
            self.play(FadeIn(t, shift=UP*0.3), run_time=1.1, rate_func=ease_out_back)
            if s != "NOBODY KNEW":
                cross = Line([x-1.3, 0.45, 0], [x+1.3, 1.35, 0], color=RED, stroke_width=9)
                self.play(Create(cross), run_time=0.8,
                          rate_func=rate_functions.ease_out_cubic)
            self.play(t.animate.shift(UP*0.1), run_time=0.65,
                      rate_func=rate_functions.ease_in_out_sine)
            self.play(t.animate.shift(DOWN*0.1), run_time=0.65,
                      rate_func=rate_functions.ease_in_out_sine)
        # lock assembles below centre
        body = RoundedRectangle(corner_radius=0.08, width=2.4, height=1.9,
                                stroke_width=0, fill_color=FAINT,
                                fill_opacity=1).move_to([0, -1.9, 0])
        shackle = Arc(radius=0.78, start_angle=0, angle=PI, color=MUTED, stroke_width=20)
        shackle.move_arc_center_to([0, -0.95, 0]); shackle.set_fill(opacity=0)
        hole = Dot([0, -1.9, 0], radius=0.22, color=GOLD)
        self.play(LaggedStart(FadeIn(shackle, shift=DOWN*0.3),
                              FadeIn(body, shift=UP*0.3),
                              FadeIn(hole, scale=0.3), lag_ratio=0.25),
                  run_time=2.0, rate_func=ease_out_back)
        ring = self.pulse_ring([0, -1.9, 0], color=CYAN, r=0.7)
        self.play(Create(ring), ring.animate.scale(3.0).set_stroke(opacity=0),
                  run_time=1.3, rate_func=rate_functions.ease_out_cubic)
        for dx in [0.1, -0.16, 0.12, 0]:
            self.play(VGroup(shackle, body, hole).animate.shift(RIGHT*dx),
                      run_time=0.45, rate_func=rate_functions.ease_in_out_sine)
