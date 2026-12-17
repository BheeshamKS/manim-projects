"""Bespoke shots 33-40 for THE GALACTIC ATTACK.
Standard: approved shots 2/3/5 and batches 9-16, 17-24, 25-32.
Silkscreen, black, white/cyan/gold (+red/green only where function
requires), pixel field, ease_out_back, protected zones, a nameable
event every 1-2s. Durations: VO + 1.1-1.6s, verified with ffprobe.
VO: 33=7 34=20 35=23 36=17 37=16 38=27 39=21 40=11.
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

    def swap_text(self, old, new, t_out=0.4, t_in=0.65):
        self.play(FadeOut(old), run_time=t_out,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(new, scale=1.3), run_time=t_in,
                  rate_func=ease_out_back)
        return new


class Shot0033Bespoke(MotionScene):
    time_scale = 0.99
    """Baseline remember it: the shot-32 baseline line returns over
    ghost bars, a pin drops onto it, REMEMBER stamps. VO 7s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(33)

        base_y = 0.15
        title = txt("THE BASELINE", 68, GREEN).move_to([0, 3.3, 0])
        baseline = DashedLine([-5.9, base_y, 0], [5.9, base_y, 0],
                              color=GREEN, stroke_width=7)
        # ghost bars from shot 32, tops on the baseline
        bars = []
        for cx, color in [(-3.1, CYAN), (3.1, GOLD)]:
            b = Rectangle(width=1.7, height=0.01, fill_color=color,
                          fill_opacity=0.85, stroke_width=0)
            b.move_to([cx, -2.05, 0])
            bars.append(b)
        lab1 = txt("2^174", 62, CYAN).move_to([-3.1, 0.95, 0])
        lab2 = txt("2^182", 62, GOLD).move_to([3.1, 0.95, 0])
        # pin: gold head + needle, drops onto the line centre
        pin = VGroup(
            Circle(radius=0.42, stroke_color=WHITE, stroke_width=6,
                   fill_color=GOLD, fill_opacity=1).move_to([0, 2.15, 0]),
            Line([0, 1.78, 0], [0, base_y + 0.05, 0], color=WHITE,
                 stroke_width=7),
            Dot([0, 2.15, 0], radius=0.13, color="#000000"))
        stamp_box = RoundedRectangle(corner_radius=0.08, width=6.9,
                                     height=1.15, stroke_color=GOLD,
                                     stroke_width=7, fill_color="#000000",
                                     fill_opacity=0.85).move_to([0, -3.0, 0])
        stamp = txt("REMEMBER IT", 60, GOLD).move_to([0, -3.0, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=0.95,
                  rate_func=ease_out_back)
        self.play(Create(baseline), run_time=1.05,
                  rate_func=rate_functions.ease_out_cubic)
        grown = []
        for (cx, color), b in zip([(-3.1, CYAN), (3.1, GOLD)], bars):
            g = Rectangle(width=1.7, height=2.2, fill_color=color,
                          fill_opacity=0.85, stroke_width=0)
            g.move_to([cx, -2.05 + 1.1, 0])
            grown.append(g)
        self.play(Transform(bars[0], grown[0]), Transform(bars[1], grown[1]),
                  run_time=1.1, rate_func=ease_out_back)
        self.play(FadeIn(lab1, scale=1.5), FadeIn(lab2, scale=1.5),
                  run_time=0.95, rate_func=ease_out_back)
        # pin drops in from above and sticks into the line
        pin.shift(UP * 0.2)
        self.play(pin.animate.shift(DOWN * 0.2), run_time=0.85,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(pin.animate.shift(UP * 0.14), run_time=0.4,
                  rate_func=ease_out_back)
        self.play(pin.animate.shift(DOWN * 0.14), run_time=0.4,
                  rate_func=rate_functions.ease_in_out_sine)
        ring = self.pulse_ring([0, base_y, 0], color=GREEN, r=0.4)
        self.play(Create(ring), ring.animate.scale(2.4).set_stroke(opacity=0),
                  run_time=0.8, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        # stamp slams
        self.play(FadeIn(stamp_box, scale=1.7), FadeIn(stamp, scale=1.7),
                  run_time=0.85, rate_func=ease_out_back)
        self.play(VGroup(stamp_box, stamp).animate.scale(1.07),
                  run_time=0.45, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(stamp_box, stamp).animate.scale(1 / 1.07),
                  pin.animate.shift(UP * 0.08), run_time=0.45,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0034Bespoke(MotionScene):
    time_scale = 0.87
    """No proof sentence: a proof document gets crossed out, then
    shortcut paths on a map hit barriers; only the long way exists.
    VO 20s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(34)

        title = txt("NO PROOF OF HARDNESS", 58, WHITE).move_to([0, 3.2, 0])
        # proof document, left
        doc = RoundedRectangle(corner_radius=0.08, width=3.3, height=4.3,
                               stroke_color=WHITE, stroke_width=6,
                               fill_color="#0B1420", fill_opacity=1)
        doc.move_to([-4.35, -0.15, 0])
        doc_head = txt("PROOF", 58, WHITE).move_to([-4.35, 1.45, 0])
        doc_lines = VGroup()
        for i in range(4):
            y = 0.65 - i * 0.62
            doc_lines.add(Line([-5.55, y, 0], [-3.15 - (i % 2) * 0.7, y, 0],
                               color=MUTED, stroke_width=7))
        doc_q = txt("?", 96, GOLD).move_to([-4.35, -1.75, 0])
        doc_cross = cross(-4.35, -0.15, 1.55)
        # map, right: start bottom-left, goal top-right
        map_frame = RoundedRectangle(corner_radius=0.08, width=6.4,
                                     height=4.3, stroke_color=MUTED,
                                     stroke_width=5, fill_color="#0B1420",
                                     fill_opacity=1).move_to([2.85, -0.15, 0])
        start = Dot([0.35, -1.75, 0], radius=0.22, color=CYAN)
        start_lab = txt("START", 30, CYAN).move_to([0.62, -0.92, 0])
        goal = VGroup(Line([5.1, 0.8, 0], [5.1, 1.8, 0], color=GOLD,
                           stroke_width=7),
                      Polygon([5.1, 1.8, 0], [5.78, 1.58, 0],
                              [5.1, 1.36, 0], fill_color=GOLD,
                              fill_opacity=1, stroke_width=0))
        # barriers the shortcuts hit
        barriers = []
        for bx, by in [(2.5, -0.55), (3.9, 0.45)]:
            bar = Rectangle(width=0.32, height=1.7, fill_color=RED,
                            fill_opacity=0.9, stroke_width=0)
            bar.move_to([bx, by, 0])
            barriers.append(bar)
        # shortcut attempts (dashed red diagonals into the barriers)
        cut1 = DashedLine([0.35, -1.75, 0], [2.28, -0.72, 0], color=RED,
                          stroke_width=6)
        cut2 = DashedLine([0.35, -1.75, 0], [3.68, 0.32, 0], color=RED,
                          stroke_width=6)
        cut_lab = txt("SHORTCUT?", 42, RED).move_to([1.75, 1.55, 0])
        # the long way: winding cyan route around both barriers
        long_pts = [[0.35, -1.75, 0], [1.55, -1.75, 0], [1.55, 0.75, 0],
                    [3.1, 0.75, 0], [3.1, -1.35, 0], [4.75, -1.35, 0],
                    [4.75, 1.15, 0], [5.1, 1.15, 0]]
        long_way = VMobject(color=CYAN, stroke_width=7)
        long_way.set_points_as_corners(long_pts)
        runner = Dot([0.35, -1.75, 0], radius=0.19, color=WHITE)
        payoff = txt("ONLY: NO KNOWN SHORTCUT", 52, GOLD).move_to([0, -3.25, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(doc, shift=LEFT * 0.4), FadeIn(doc_head),
                  run_time=1.2, rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(l) for l in doc_lines], lag_ratio=0.25),
                  run_time=1.35, rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(doc_q, scale=2.0), run_time=0.95,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(l) for l in doc_cross], lag_ratio=0.3),
                  run_time=1.0, rate_func=rate_functions.ease_out_cubic)
        for dx in [0.09, -0.14, 0.07, 0]:
            self.play(doc.animate.shift(RIGHT * dx),
                      doc_head.animate.shift(RIGHT * dx),
                      doc_lines.animate.shift(RIGHT * dx),
                      doc_q.animate.shift(RIGHT * dx),
                      doc_cross.animate.shift(RIGHT * dx),
                      run_time=0.3, rate_func=rate_functions.ease_in_out_sine)
        # map builds
        self.play(FadeIn(map_frame, shift=RIGHT * 0.4), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(start, scale=0.4), FadeIn(start_lab),
                  FadeIn(goal, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(barriers[0], scale=0.5), FadeIn(barriers[1], scale=0.5),
                  FadeIn(cut_lab, shift=UP * 0.25), run_time=1.1,
                  rate_func=ease_out_back)
        # shortcut 1 dives at barrier 1 and bounces off
        self.play(Create(cut1), run_time=1.0,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(cross(2.5, -0.55, 0.42).animate.set_stroke(opacity=1)
                  if False else FadeIn(cross(2.5, -0.55, 0.36, color=WHITE), scale=1.8),
                  run_time=0.8, rate_func=ease_out_back)
        self.play(FadeOut(cut1), run_time=0.55,
                  rate_func=rate_functions.ease_in_cubic)
        # shortcut 2, higher, same result
        self.play(Create(cut2), run_time=1.05,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(cross(3.9, 0.45, 0.36, color=WHITE), scale=1.8), run_time=0.8,
                  rate_func=ease_out_back)
        self.play(FadeOut(cut2), FadeOut(cut_lab), run_time=0.55,
                  rate_func=rate_functions.ease_in_cubic)
        # the long way draws itself, runner travels it
        self.play(Create(long_way), run_time=1.9,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.add(runner)
        for p in long_pts[1:]:
            self.play(runner.animate.move_to(p), run_time=0.62,
                      rate_func=rate_functions.ease_in_out_cubic)
        self.play(Create(check(5.5, 0.25, s=0.8)), run_time=0.85,
                  rate_func=ease_out_back)
        self.play(FadeIn(payoff, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        ring = self.pulse_ring([5.35, 1.45, 0], color=GOLD, r=0.45)
        self.play(Create(ring), ring.animate.scale(2.2).set_stroke(opacity=0),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)


class Shot0035Bespoke(MotionScene):
    time_scale = 0.97
    """Huge integers to polynomials: a wall of integer cells overflows,
    squeezes down into one compact polynomial strip. VO 23s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(35)
        random.seed(35)

        title = txt("PLAIN INTEGERS: HUGE", 58, RED).move_to([0, 3.2, 0])
        # 8x4 wall of integer cells
        rows = []
        for r in range(4):
            row = VGroup()
            y = 1.95 - r * 1.18
            for c in range(8):
                x = -5.25 + c * 1.5
                cell = Rectangle(width=1.32, height=0.98, stroke_color=MUTED,
                                 stroke_width=4, fill_color="#0B1420",
                                 fill_opacity=1).move_to([x, y, 0])
                val = txt(str(random.randint(1000, 3328)), 27,
                          CYAN if (r + c) % 3 else WHITE).move_to([x, y, 0])
                row.add(VGroup(cell, val))
            rows.append(row)
        wall = VGroup(*rows)
        overflow = VGroup(
            Arrow([-6.85, 0.2, 0], [-6.4, 0.2, 0], color=RED,
                  stroke_width=8, buff=0),
            Arrow([6.85, 0.2, 0], [6.4, 0.2, 0], color=RED,
                  stroke_width=8, buff=0))
        squeeze_lab = txt("TOO BIG TO SHIP", 48, RED).move_to([0, -2.95, 0])
        # compact polynomial strip
        strip = RoundedRectangle(corner_radius=0.08, width=11.6, height=1.5,
                                 stroke_color=GREEN, stroke_width=6,
                                 fill_color="#0B1420",
                                 fill_opacity=1).move_to([0, 0.35, 0])
        terms = ["a0", "+", "a1x", "+", "a2x^2", "+", "...", "+",
                 "a255x^255"]
        term_objs = []
        xs = [-5.1, -4.3, -3.4, -2.5, -1.25, 0.1, 0.9, 1.6, 3.7]
        for s, x in zip(terms, xs):
            col = MUTED if s in ("+", "...") else GOLD
            term_objs.append(txt(s, 38, col).move_to([x, 0.35, 0]))
        poly_title = txt("POLYNOMIALS: COMPACT", 58, GREEN).move_to([0, 2.6, 0])
        coeff_lab = txt("256 COEFFICIENTS, ONE STRIP", 46, WHITE)
        coeff_lab.move_to([0, -1.15, 0])
        # size bars: huge vs compact
        bar_big = Rectangle(width=0.01, height=0.5, fill_color=RED,
                            fill_opacity=0.92, stroke_width=0)
        bar_big.move_to([-5.8, -2.35, 0])
        bar_small = Rectangle(width=0.01, height=0.5, fill_color=GREEN,
                              fill_opacity=0.92, stroke_width=0)
        bar_small.move_to([-5.8, -3.15, 0])
        bar_big_lab = txt("INTEGERS", 36, RED).move_to([5.2, -2.35, 0])
        bar_small_lab = txt("POLYNOMIAL", 36, GREEN).move_to([4.8, -3.15, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        for row in rows:
            self.play(LaggedStart(*[FadeIn(cell, scale=0.4) for cell in row],
                                  lag_ratio=0.09),
                      run_time=1.35, rate_func=ease_out_back)
        # wall strains: grows, arrows push in, label lands
        self.play(wall.animate.scale(1.06), run_time=1.0,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeIn(overflow[0], shift=LEFT * 0.3),
                  FadeIn(overflow[1], shift=RIGHT * 0.3),
                  FadeIn(squeeze_lab, shift=UP * 0.3),
                  run_time=1.05, rate_func=ease_out_back)
        for dx in [0.08, -0.12, 0.06, 0]:
            self.play(wall.animate.shift(RIGHT * dx), run_time=0.3,
                      rate_func=rate_functions.ease_in_out_sine)
        # squeeze: wall compresses vertically into the strip zone
        self.play(wall.animate.scale([1, 0.22, 1]).move_to([0, 0.35, 0]),
                  FadeOut(title), FadeOut(overflow), FadeOut(squeeze_lab),
                  run_time=1.6, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeOut(wall), FadeIn(strip), run_time=0.8,
                  rate_func=ease_out_back)
        self.play(FadeIn(poly_title, shift=UP * 0.3), run_time=1.0,
                  rate_func=ease_out_back)
        for t in term_objs:
            self.play(FadeIn(t, shift=UP * 0.25), run_time=0.62,
                      rate_func=ease_out_back)
        self.play(FadeIn(coeff_lab, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        # size bars grow: integers huge, polynomial short
        big_grown = Rectangle(width=9.2, height=0.5, fill_color=RED,
                              fill_opacity=0.92, stroke_width=0)
        big_grown.move_to([-5.8 + 4.6, -2.35, 0])
        small_grown = Rectangle(width=2.6, height=0.5, fill_color=GREEN,
                                fill_opacity=0.92, stroke_width=0)
        small_grown.move_to([-5.8 + 1.3, -3.15, 0])
        self.play(Transform(bar_big, big_grown), FadeIn(bar_big_lab),
                  run_time=1.25, rate_func=rate_functions.ease_out_cubic)
        self.play(Transform(bar_small, small_grown), FadeIn(bar_small_lab),
                  run_time=1.1, rate_func=rate_functions.ease_out_cubic)
        ring = self.pulse_ring([3.75, 0.35, 0], color=GOLD, r=0.5)
        self.play(Create(ring), ring.animate.scale(2.2).set_stroke(opacity=0),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(strip.animate.shift(UP * 0.08),
                  VGroup(*term_objs).animate.shift(UP * 0.08),
                  run_time=0.75, rate_func=rate_functions.ease_in_out_sine)
        self.play(strip.animate.shift(DOWN * 0.08),
                  VGroup(*term_objs).animate.shift(DOWN * 0.08),
                  run_time=0.75, rate_func=rate_functions.ease_in_out_sine)


class Shot0036Bespoke(MotionScene):
    time_scale = 0.87
    """Polynomial coefficients wrap: coefficient dots light around a
    ring, counter climbs to 256, marker steps past the end and wraps
    back to the start. VO 17s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(36)

        cx, cy, R = -2.85, -0.38, 2.15
        title = txt("256 COEFFICIENTS", 58, WHITE).move_to([0, 3.2, 0])
        ring = Circle(radius=R, stroke_color=MUTED, stroke_width=6,
                      fill_color="#0B1420", fill_opacity=1).move_to([cx, cy, 0])
        n_dots = 32
        dots = []
        for i in range(n_dots):
            a = PI / 2 - i * TAU / n_dots  # clockwise from top
            d = Dot([cx + R * np.cos(a), cy + R * np.sin(a), 0],
                    radius=0.17, color=FAINT)
            d.set_fill(FAINT, opacity=1)
            dots.append(d)
        a0_lab = txt("a0", 44, CYAN).move_to([cx, cy + R + 0.7, 0])
        a255_lab = txt("a255", 44, GOLD)
        a_end = PI / 2 + TAU / n_dots
        a255_lab.move_to([cx - 0.62, cy + 1.28, 0])
        count_lab = txt("COEFFICIENTS", 40, MUTED).move_to([3.9, 2.2, 0])
        count = txt("0", 110, CYAN).move_to([3.9, 1.05, 0])
        payoff = txt("THEY WRAP AROUND", 44, GOLD).move_to([3.05, -1.15, 0])
        mod_lab = txt("MOD x^256+1", 30, MUTED).move_to([cx, cy - 0.15, 0])
        wrap_arrow = Arc(radius=R + 0.45, start_angle=78 * DEGREES,
                         angle=42 * DEGREES, color=GOLD, stroke_width=8)
        wrap_arrow.move_arc_center_to([cx, cy, 0])
        wrap_arrow.set_fill(opacity=0)
        marker = Dot([cx, cy + R, 0], radius=0.3, color=GOLD)
        marker.set_stroke(WHITE, width=5)

        def dot_pos(i):
            a = PI / 2 - (i % n_dots) * TAU / n_dots
            return [cx + R * np.cos(a), cy + R * np.sin(a), 0]

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(ring, scale=0.85), run_time=1.15,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in dots],
                              lag_ratio=0.03),
                  FadeIn(count_lab), FadeIn(count),
                  run_time=1.5, rate_func=ease_out_back)
        self.play(FadeIn(a0_lab, scale=1.4), FadeIn(marker, scale=0.4),
                  run_time=1.0, rate_func=ease_out_back)
        # dots light in quarters, counter climbs 64 at a time
        for q in range(4):
            quarter = dots[q * 8:(q + 1) * 8]
            self.play(*[d.animate.set_fill(CYAN, opacity=1) for d in quarter],
                      marker.animate.move_to(dot_pos((q + 1) * 8 - 1)),
                      run_time=1.15, rate_func=rate_functions.ease_in_out_cubic)
            new_count = txt(str((q + 1) * 64), 110, CYAN).move_to([3.9, 1.05, 0])
            count = self.swap_text(count, new_count, 0.35, 0.6)
        self.play(FadeIn(a255_lab, scale=1.4), FadeIn(mod_lab), run_time=0.95,
                  rate_func=ease_out_back)
        # marker steps past the end... and wraps to a0
        self.play(marker.animate.move_to(dot_pos(31)), run_time=0.8,
                  rate_func=rate_functions.ease_in_out_cubic)
        self.play(marker.animate.move_to([cx - 0.55, cy + R + 0.12, 0])
                  .set_fill(RED, opacity=1),
                  run_time=0.75, rate_func=rate_functions.ease_in_cubic)
        self.play(a0_lab.animate.scale(1.35), run_time=0.85,
                  rate_func=ease_out_back)
        self.play(marker.animate.move_to(dot_pos(0)).set_fill(GOLD, opacity=1),
                  FadeIn(payoff, shift=UP * 0.3),
                  a0_lab.animate.scale(1 / 1.35),
                  run_time=1.05, rate_func=ease_out_back)
        ring_p = self.pulse_ring(dot_pos(0), color=GOLD, r=0.42)
        self.play(Create(ring_p), ring_p.animate.scale(2.2).set_stroke(opacity=0),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring_p)
        # one more lap start: marker hops three slots
        for i in [2, 5, 8]:
            self.play(marker.animate.move_to(dot_pos(i)), run_time=0.7,
                      rate_func=rate_functions.ease_in_out_cubic)


class Shot0037Bespoke(MotionScene):
    time_scale = 0.91
    """Polynomial ring job: a 16x16 coefficient grid fills with bits,
    a message packet arrives empty and leaves carrying 256 bits.
    VO 16s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(37)
        random.seed(37)

        title = txt("ONE MESSAGE", 62, WHITE).move_to([0, 3.2, 0])
        # 16x16 grid, left
        gx, gy, cell = -5.55, 1.95, 0.27
        frame = Rectangle(width=16 * cell + 0.3, height=16 * cell + 0.3,
                          stroke_color=MUTED, stroke_width=5,
                          fill_color="#0B1420", fill_opacity=1)
        frame.move_to([gx + 8 * cell - cell / 2, gy - 8 * cell + cell / 2, 0])
        grid_rows = []
        for r in range(16):
            row = VGroup()
            for c in range(16):
                bit = random.randint(0, 1)
                sq = Square(side_length=cell - 0.045, stroke_width=0,
                            fill_color=CYAN if bit else GOLD,
                            fill_opacity=0.95)
                sq.move_to([gx + c * cell, gy - r * cell, 0])
                row.add(sq)
            grid_rows.append(row)
        legend0 = VGroup(Square(side_length=0.34, stroke_width=0,
                                fill_color=GOLD, fill_opacity=0.95)
                         .move_to([-5.35, -2.8, 0]),
                         txt("BIT 0", 40, GOLD).move_to([-4.1, -2.8, 0]))
        legend1 = VGroup(Square(side_length=0.34, stroke_width=0,
                                fill_color=CYAN, fill_opacity=0.95)
                         .move_to([-2.55, -2.8, 0]),
                         txt("BIT 1", 40, CYAN).move_to([-1.3, -2.8, 0]))
        # packet, right: arrives empty, leaves full
        packet = RoundedRectangle(corner_radius=0.1, width=4.4, height=2.6,
                                  stroke_color=GOLD, stroke_width=7,
                                  fill_color="#0B1420", fill_opacity=1)
        packet.move_to([3.75, 0.55, 0])
        packet_lab = txt("MESSAGE", 46, GOLD).move_to([3.75, 1.3, 0])
        packet_bits = txt("0 BITS", 52, MUTED).move_to([3.75, 0.2, 0])
        count_lab = txt("BITS FILLED", 40, MUTED).move_to([3.9, -1.85, 0])
        payoff = txt("256 BITS PER MESSAGE", 40, GREEN).move_to([2.55, -3.35, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(FadeIn(frame, shift=LEFT * 0.35), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(packet, shift=RIGHT * 0.4), FadeIn(packet_lab),
                  FadeIn(packet_bits), run_time=1.2, rate_func=ease_out_back)
        self.play(FadeIn(legend0), FadeIn(legend1),
                  run_time=1.0, rate_func=ease_out_back)
        # grid fills four rows at a time; packet counter climbs
        bits_now = packet_bits
        for q in range(4):
            rows_q = grid_rows[q * 4:(q + 1) * 4]
            self.play(LaggedStart(
                *[FadeIn(sq, scale=0.3) for row in rows_q for sq in row],
                lag_ratio=0.012),
                run_time=1.45, rate_func=ease_out_back)
            new_bits = txt(f"{(q + 1) * 64} BITS", 52,
                           CYAN if q < 3 else GREEN).move_to([3.75, 0.2, 0])
            bits_now = self.swap_text(bits_now, new_bits, 0.32, 0.58)
        # packet is full: stamp check, packet hops
        self.play(Create(check(6.4, 2.3, s=0.75)), run_time=0.9,
                  rate_func=ease_out_back)
        self.play(VGroup(packet, packet_lab, bits_now).animate.shift(UP * 0.22),
                  run_time=0.7, rate_func=ease_out_back)
        self.play(VGroup(packet, packet_lab, bits_now).animate.shift(DOWN * 0.22),
                  FadeIn(payoff, shift=UP * 0.3),
                  run_time=0.95, rate_func=ease_out_back)
        ring = self.pulse_ring([3.75, 0.55, 0], color=GREEN, r=0.6)
        self.play(Create(ring), ring.animate.scale(2.6).set_stroke(opacity=0),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        # a wave lights the grid diagonal
        diag = [grid_rows[i][i] for i in range(16)]
        self.play(*[sq.animate.scale(1.45) for sq in diag], run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(*[sq.animate.scale(1 / 1.45) for sq in diag], run_time=0.65,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0038Bespoke(MotionScene):
    time_scale = 0.85
    """768 name and NTT: three blocks of 256 stack into 768, the name
    ML-KEM-768 lands, then an NTT butterfly makes multiplication fast.
    VO 27s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(38)

        title = txt("THREE BLOCKS", 60, WHITE).move_to([0, 3.2, 0])
        blocks = []
        colors = [CYAN, GOLD, WHITE]
        for i in range(3):
            cx = -4.3 + i * 4.3
            frame = RoundedRectangle(corner_radius=0.08, width=3.5,
                                     height=3.1, stroke_color=colors[i],
                                     stroke_width=6, fill_color="#0B1420",
                                     fill_opacity=1).move_to([cx, 0.35, 0])
            dots = VGroup()
            for r in range(4):
                for c in range(6):
                    dots.add(Square(side_length=0.3, stroke_width=0,
                                    fill_color=colors[i], fill_opacity=0.85)
                             .move_to([cx - 1.25 + c * 0.5,
                                       1.35 - r * 0.52, 0]))
            num = txt("256", 62, colors[i]).move_to([cx, -0.8, 0])
            blocks.append(VGroup(frame, dots, num))
        eq_parts = [("3", WHITE), ("x", MUTED), ("256", CYAN),
                    ("=", MUTED), ("768", GOLD)]
        eq_objs = []
        for (s, col), x in zip(eq_parts, [-3.6, -2.55, -0.9, 0.95, 2.6]):
            eq_objs.append(txt(s, 84, col).move_to([x, -2.35, 0]))
        name = txt("ML-KEM-768", 104, GOLD).move_to([0, 0.35, 0])
        name_sub = txt("THAT IS THE NAME", 48, WHITE).move_to([0, -1.15, 0])
        # NTT butterfly, second half
        ntt_title = txt("NTT: FAST MULTIPLICATION", 54, CYAN)
        ntt_title.move_to([0, 3.15, 0])
        left_nodes = [Dot([-4.6, 1.8 - i * 1.05, 0], radius=0.24, color=CYAN)
                      for i in range(4)]
        right_nodes = [Dot([4.6, 1.8 - i * 1.05, 0], radius=0.24, color=GOLD)
                       for i in range(4)]
        in_lab = txt("IN", 44, CYAN).move_to([-5.65, 0.25, 0])
        out_lab = txt("OUT", 44, GOLD).move_to([5.75, 0.25, 0])
        # butterfly wiring: straight + crossed pairs, two stages via mid nodes
        mid_nodes = [Dot([0, 1.8 - i * 1.05, 0], radius=0.2, color=WHITE)
                     for i in range(4)]
        stage1_pairs = [(0, 0), (0, 2), (1, 1), (1, 3),
                        (2, 0), (2, 2), (3, 1), (3, 3)]
        stage2_pairs = [(0, 0), (0, 1), (1, 0), (1, 1),
                        (2, 2), (2, 3), (3, 2), (3, 3)]
        wires1 = [Line(left_nodes[a].get_center(), mid_nodes[b].get_center(),
                       color=CYAN, stroke_width=5).set_stroke(opacity=0.8)
                  for a, b in stage1_pairs]
        wires2 = [Line(mid_nodes[a].get_center(), right_nodes[b].get_center(),
                       color=GOLD, stroke_width=5).set_stroke(opacity=0.8)
                  for a, b in stage2_pairs]
        mult_lab = txt("MULTIPLY, FAST", 56, GREEN).move_to([0, -2.6, 0])
        slow_lab = txt("SLOW WAY: EVERY PAIR", 44, RED).move_to([0, -2.6, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        for blk in blocks:
            self.play(FadeIn(blk[0], shift=UP * 0.35), run_time=0.95,
                      rate_func=ease_out_back)
            self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in blk[1]],
                                  lag_ratio=0.05),
                      run_time=1.2, rate_func=ease_out_back)
            self.play(FadeIn(blk[2], scale=1.6), run_time=0.85,
                      rate_func=ease_out_back)
        for e in eq_objs:
            self.play(FadeIn(e, shift=UP * 0.3), run_time=0.72,
                      rate_func=ease_out_back)
        # blocks merge toward centre and give way to the name
        self.play(blocks[0].animate.scale(0.72).shift(RIGHT * 1.55),
                  blocks[1].animate.scale(0.72),
                  blocks[2].animate.scale(0.72).shift(LEFT * 1.55),
                  FadeOut(title), FadeOut(VGroup(*eq_objs)),
                  run_time=1.25, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeOut(VGroup(*blocks)), run_time=0.6,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(name, scale=1.8), run_time=1.15,
                  rate_func=ease_out_back)
        self.play(FadeIn(name_sub, shift=UP * 0.3), run_time=1.0,
                  rate_func=ease_out_back)
        ring = self.pulse_ring([0, 0.35, 0], color=GOLD, r=0.7)
        self.play(Create(ring), ring.animate.scale(3.0).set_stroke(opacity=0),
                  run_time=0.95, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        # name clears, NTT builds
        self.play(FadeOut(name), FadeOut(name_sub), run_time=0.6,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(ntt_title, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(n, scale=0.4) for n in left_nodes],
                              lag_ratio=0.18),
                  FadeIn(in_lab), run_time=1.15, rate_func=ease_out_back)
        self.play(FadeIn(slow_lab, shift=UP * 0.25), run_time=0.95,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(w) for w in wires1], lag_ratio=0.14),
                  run_time=1.6, rate_func=rate_functions.ease_out_cubic)
        self.play(LaggedStart(*[FadeIn(n, scale=0.4) for n in mid_nodes],
                              lag_ratio=0.18),
                  run_time=1.05, rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(w) for w in wires2], lag_ratio=0.14),
                  run_time=1.6, rate_func=rate_functions.ease_out_cubic)
        self.play(LaggedStart(*[FadeIn(n, scale=0.4) for n in right_nodes],
                              lag_ratio=0.18),
                  FadeIn(out_lab), run_time=1.15, rate_func=ease_out_back)
        # signal pulses travel both stages
        pulses = VGroup(*[Dot(left_nodes[i].get_center(), radius=0.17,
                              color=WHITE) for i in range(4)])
        self.add(pulses)
        targets1 = [mid_nodes[b].get_center()
                    for b in [2, 3, 0, 1]]
        self.play(*[p.animate.move_to(t) for p, t in zip(pulses, targets1)],
                  run_time=0.9, rate_func=rate_functions.ease_in_out_cubic)
        targets2 = [right_nodes[b].get_center() for b in [1, 0, 3, 2]]
        self.play(*[p.animate.move_to(t) for p, t in zip(pulses, targets2)],
                  run_time=0.9, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeOut(pulses), FadeOut(slow_lab), run_time=0.55,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(mult_lab, scale=1.5), run_time=1.0,
                  rate_func=ease_out_back)
        self.play(*[n.animate.scale(1.5) for n in right_nodes],
                  run_time=0.75, rate_func=rate_functions.ease_in_out_sine)
        self.play(*[n.animate.scale(1 / 1.5) for n in right_nodes],
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)


class Shot0039Bespoke(MotionScene):
    time_scale = 1.02
    """Size tax bytes: a tiny 64-byte packet versus a train of packets
    totalling 2,272 bytes; scale bars and the tax stamp. VO 21s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(39)

        title = txt("THE SIZE TAX", 64, WHITE).move_to([0, 3.2, 0])
        # tiny packet, left
        tiny = RoundedRectangle(corner_radius=0.08, width=1.85, height=1.25,
                                stroke_color=CYAN, stroke_width=6,
                                fill_color="#0B1420",
                                fill_opacity=1).move_to([-4.9, 0.9, 0])
        tiny_lab = txt("64", 60, CYAN).move_to([-4.9, 0.9, 0])
        tiny_sub = txt("BYTES", 40, CYAN).move_to([-4.9, -0.05, 0])
        tiny_who = txt("BEFORE", 42, MUTED).move_to([-4.9, 1.95, 0])
        vs = txt("VS", 64, MUTED).move_to([-2.75, 0.9, 0])
        # packet train: 4 rows x 6 cars, right
        rows = []
        for r in range(4):
            row = VGroup()
            y = 1.95 - r * 0.92
            for c in range(6):
                x = -0.55 + c * 1.18
                car = RoundedRectangle(corner_radius=0.06, width=1.02,
                                       height=0.74, stroke_color=GOLD,
                                       stroke_width=4, fill_color="#0B1420",
                                       fill_opacity=1).move_to([x, y, 0])
                dot = Square(side_length=0.24, stroke_width=0,
                             fill_color=GOLD, fill_opacity=0.9)
                dot.move_to([x, y, 0])
                row.add(VGroup(car, dot))
            rows.append(row)
        train_who = txt("AFTER", 42, MUTED).move_to([5.0, 2.72, 0])
        count = txt("0", 76, GOLD).move_to([2.4, -1.75, 0])
        count_sub = txt("BYTES", 40, GOLD).move_to([2.4, -2.5, 0])
        # scale bars along the bottom
        bar64 = Rectangle(width=0.01, height=0.42, fill_color=CYAN,
                          fill_opacity=0.92, stroke_width=0)
        bar64.move_to([-5.9, -3.25, 0])
        bar64_lab = txt("64", 40, CYAN).move_to([-4.85, -3.25, 0])
        bar_big = Rectangle(width=0.01, height=0.42, fill_color=GOLD,
                            fill_opacity=0.92, stroke_width=0)
        bar_big.move_to([-3.9, -3.25, 0])
        bar_big_lab = txt("2,272", 40, GOLD).move_to([4.6, -3.25, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(tiny_who), FadeIn(tiny, scale=0.4),
                  run_time=1.05, rate_func=ease_out_back)
        self.play(FadeIn(tiny_lab, scale=1.6), FadeIn(tiny_sub),
                  run_time=0.95, rate_func=ease_out_back)
        self.play(FadeIn(vs, scale=1.6), FadeIn(train_who),
                  run_time=0.95, rate_func=ease_out_back)
        self.play(FadeIn(count), FadeIn(count_sub), run_time=0.9,
                  rate_func=ease_out_back)
        # train arrives row by row, counter climbs 568 per row
        for r, row in enumerate(rows):
            self.play(LaggedStart(*[FadeIn(car, shift=RIGHT * 0.35)
                                    for car in row], lag_ratio=0.13),
                      run_time=1.4, rate_func=ease_out_back)
            total = 568 * (r + 1)
            label = f"{total:,}" if total >= 1000 else str(total)
            new_count = txt(label, 76, GOLD).move_to([2.4, -1.75, 0])
            count = self.swap_text(count, new_count, 0.32, 0.58)
        # tiny packet shrinks by comparison, hops away from the train
        self.play(VGroup(tiny, tiny_lab).animate.scale(0.8).shift(LEFT * 0.25),
                  run_time=0.95, rate_func=ease_out_back)
        # scale bars: 64 is a stub, 2,272 runs the width
        grown64 = Rectangle(width=0.55, height=0.42, fill_color=CYAN,
                            fill_opacity=0.92, stroke_width=0)
        grown64.move_to([-5.9 + 0.275, -3.25, 0])
        grown_big = Rectangle(width=7.4, height=0.42, fill_color=GOLD,
                              fill_opacity=0.92, stroke_width=0)
        grown_big.move_to([-3.9 + 3.7, -3.25, 0])
        self.play(Transform(bar64, grown64), FadeIn(bar64_lab),
                  run_time=1.0, rate_func=ease_out_back)
        self.play(Transform(bar_big, grown_big), run_time=1.45,
                  rate_func=ease_out_back)
        self.play(FadeIn(bar_big_lab, scale=1.5), run_time=0.85,
                  rate_func=ease_out_back)
        ring = self.pulse_ring([2.4, -1.75, 0], color=GOLD, r=0.55)
        self.play(Create(ring), ring.animate.scale(2.3).set_stroke(opacity=0),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(title.animate.scale(1.12), run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(title.animate.scale(1 / 1.12),
                  VGroup(tiny, tiny_lab).animate.shift(UP * 0.1),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(tiny, tiny_lab).animate.shift(DOWN * 0.1),
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)


class Shot0040Bespoke(MotionScene):
    time_scale = 0.84
    """Packet fragmentation: a big packet hits the packet-limit wall,
    splits into four fragments, squeezes through one by one and
    reassembles slowly. VO 11s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(40)

        title = txt("PACKET LIMIT", 62, RED).move_to([0, 3.2, 0])
        # wall with a small opening at centre height
        wall_top = Rectangle(width=0.42, height=2.2, fill_color=RED,
                             fill_opacity=0.9, stroke_width=0)
        wall_top.move_to([0, 1.4, 0])
        wall_bot = Rectangle(width=0.42, height=2.5, fill_color=RED,
                             fill_opacity=0.9, stroke_width=0)
        wall_bot.move_to([0, -1.85, 0])
        # opening spans y -0.6..0.3
        limit_lab = txt("LIMIT", 40, RED).move_to([1.45, 2.2, 0])
        # big packet
        packet = RoundedRectangle(corner_radius=0.1, width=3.1, height=2.1,
                                  stroke_color=GOLD, stroke_width=7,
                                  fill_color="#0B1420", fill_opacity=1)
        packet.move_to([-4.6, -0.15, 0])
        packet_lab = txt("2,272", 56, GOLD).move_to([-4.6, 0.25, 0])
        packet_sub = txt("BYTES", 40, GOLD).move_to([-4.6, -0.65, 0])
        frag_lab = txt("FRAGMENTED", 56, GOLD).move_to([-3.4, -2.95, 0])
        payoff = txt("SLOWER HANDSHAKE", 40, RED).move_to([3.55, -2.95, 0])
        # fragments
        frags = []
        for i in range(4):
            f = RoundedRectangle(corner_radius=0.07, width=1.15, height=0.72,
                                 stroke_color=CYAN, stroke_width=5,
                                 fill_color="#0B1420", fill_opacity=1)
            f.move_to([-4.6, -0.15, 0])
            lab = txt(str(i + 1), 44, CYAN).move_to([-4.6, -0.15, 0])
            frags.append(VGroup(f, lab))
        queue_pos = [(-2.7, 1.5), (-2.7, 0.6), (-2.7, -0.3),
                     (-2.7, -1.2)]
        # clock, top right: hands sweep while fragments pass
        clock_c = [5.35, 2.45, 0]
        clock = Circle(radius=0.72, stroke_color=WHITE, stroke_width=6,
                       fill_color="#0B1420", fill_opacity=1).move_to(clock_c)
        hand = Line(clock_c, [5.35, 3.02, 0], color=GOLD, stroke_width=8)
        hub = Dot(clock_c, radius=0.11, color=WHITE)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=0.8,
                  rate_func=ease_out_back)
        self.play(FadeIn(wall_top, shift=DOWN * 0.35),
                  FadeIn(wall_bot, shift=UP * 0.35), FadeIn(limit_lab),
                  run_time=0.85, rate_func=ease_out_back)
        self.play(FadeIn(packet, shift=LEFT * 0.4), FadeIn(packet_lab),
                  FadeIn(packet_sub), run_time=0.85, rate_func=ease_out_back)
        # packet charges the wall and bounces off
        self.play(VGroup(packet, packet_lab, packet_sub).animate
                  .shift(RIGHT * 2.8),
                  run_time=0.8, rate_func=rate_functions.ease_in_cubic)
        self.play(VGroup(packet, packet_lab, packet_sub).animate
                  .shift(LEFT * 0.85),
                  run_time=0.55, rate_func=ease_out_back)
        # it splits into four numbered fragments
        self.play(FadeOut(VGroup(packet, packet_lab, packet_sub)),
                  run_time=0.4, rate_func=rate_functions.ease_in_cubic)
        for frag, pos in zip(frags, queue_pos):
            frag.move_to([-2.5, -0.15, 0])
        self.play(LaggedStart(*[FadeIn(f, scale=0.4) for f in frags],
                              lag_ratio=0.18),
                  FadeIn(frag_lab, shift=UP * 0.3),
                  run_time=0.9, rate_func=ease_out_back)
        self.play(*[f.animate.move_to([x, y, 0])
                    for f, (x, y) in zip(frags, queue_pos)],
                  run_time=0.8, rate_func=ease_out_back)
        self.play(FadeIn(clock, scale=0.5), FadeIn(hand), FadeIn(hub),
                  run_time=0.7, rate_func=ease_out_back)
        # fragments squeeze through the opening as a convoy, clock sweeps
        slots = [(2.35, 0.95), (3.95, 0.95), (2.35, -0.05), (3.95, -0.05)]
        stages = [
            [(-1.15, -0.15), (-2.7, 1.5), (-2.7, 0.6), (-2.7, -0.3)],
            [(1.15, -0.15), (-1.15, -0.15), (-2.7, 0.6), (-2.7, -0.3)],
            [slots[0], (1.15, -0.15), (-1.15, -0.15), (-2.7, -0.3)],
            [slots[0], slots[1], (1.15, -0.15), (-1.15, -0.15)],
            [slots[0], slots[1], slots[2], (1.15, -0.15)],
            [slots[0], slots[1], slots[2], slots[3]],
        ]
        for stage in stages:
            self.play(LaggedStart(*[f.animate.move_to([x, y, 0])
                                    for f, (x, y) in zip(frags, stage)],
                                  lag_ratio=0.3),
                      Rotate(hand, angle=-55 * DEGREES, about_point=clock_c),
                      run_time=0.72,
                      rate_func=rate_functions.ease_in_out_cubic)
        # reassembled: frame draws around the four fragments
        frame = RoundedRectangle(corner_radius=0.1, width=3.35, height=2.15,
                                 stroke_color=GREEN, stroke_width=6,
                                 fill_opacity=0)
        frame.move_to([3.15, 0.45, 0])
        self.play(Create(frame), Create(check(5.55, 0.45, s=0.9)),
                  run_time=1.0, rate_func=ease_out_back)
        self.play(FadeOut(frag_lab), run_time=0.45,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(payoff, shift=UP * 0.3), run_time=0.95,
                  rate_func=ease_out_back)
        ring = self.pulse_ring([3.15, 0.45, 0], color=GREEN, r=0.6)
        self.play(Create(ring), ring.animate.scale(2.4).set_stroke(opacity=0),
                  run_time=0.85, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
