"""Bespoke shots 17-24 for THE GALACTIC ATTACK.
Standard: approved shots 2/3/5 and batch 9-16. Silkscreen, black,
white/cyan/gold (+red/green only where function requires), pixel field,
ease_out_back, protected zones, a nameable event every 1-2s.
Durations: VO + 1.1-1.6s, verified with ffprobe after render.
"""
import random

from manim import *

WHITE, MUTED, FAINT = "#E8F1FF", "#7C8DA6", "#1E2A3D"
CYAN, GOLD, RED, GREEN = "#00C2FF", "#FFD60A", "#FF5E5B", "#4DDD70"
FONT = "Silkscreen"


def ease_out_back(t):
    c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def fade_out_first(t):
    """Complete by 60% of a swap; overlap stays under ~8% opacity."""
    u = min(1.0, t / 0.6)
    return u * u * (3 - 2 * u)


def fade_in_second(t):
    """Start at 40% of a swap; overlap stays under ~8% opacity."""
    u = max(0.0, (t - 0.4) / 0.6)
    return u * u * (3 - 2 * u)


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


class Shot0017Bespoke(MotionScene):
    time_scale = 0.82
    """Harvest now, decrypt later: packets scooped into a vault while a
    quantum machine grows row by row to a threshold, then vault opens.
    Zones: title top, machine left, vault right, payoff bottom. VO 11s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(17)

        title = txt("HARVEST NOW", 76, WHITE).move_to([0, 3.05, 0])
        # quantum machine: frame + qubit rows that grow (left zone)
        frame = RoundedRectangle(corner_radius=0.08, width=3.6, height=3.4,
                                 stroke_color=MUTED, stroke_width=5,
                                 fill_color="#0B1420", fill_opacity=1)
        frame.move_to([-4.1, -0.15, 0])
        machine_label = txt("QUANTUM MACHINE", 28, MUTED).move_to([-4.1, -2.25, 0])
        threshold = DashedLine([-5.75, 1.05, 0], [-2.45, 1.05, 0],
                               color=RED, stroke_width=6)
        thresh_label = txt("BIG ENOUGH", 38, RED).move_to([-4.1, 1.95, 0])
        rows = []
        for r in range(4):
            row = VGroup()
            for c in range(5):
                row.add(Square(side_length=0.3, stroke_width=0,
                               fill_color=CYAN if (r + c) % 3 else GOLD,
                               fill_opacity=0.95).move_to(
                                   [-5.35 + c * 0.62, -1.35 + r * 0.62, 0]))
            rows.append(row)
        # vault (right zone)
        vault = RoundedRectangle(corner_radius=0.08, width=3.4, height=3.4,
                                 stroke_color=GOLD, stroke_width=6,
                                 fill_color="#0B1420", fill_opacity=1)
        vault.move_to([4.2, -0.15, 0])
        door = Circle(radius=1.05, stroke_color=GOLD, stroke_width=7,
                      fill_color=FAINT, fill_opacity=1).move_to([4.2, -0.15, 0])
        hub = Dot([4.2, -0.15, 0], radius=0.24, color=GOLD)
        spokes = VGroup(*[Line([4.2, -0.15, 0],
                               [4.2 + 0.95 * np.cos(a), -0.15 + 0.95 * np.sin(a), 0],
                               color=MUTED, stroke_width=6)
                          for a in [0, PI / 2, PI, 3 * PI / 2]])
        vault_label = txt("RECORDED", 38, GOLD).move_to([4.2, -2.25, 0])
        payoff = txt("DECRYPT LATER", 76, GOLD).move_to([0, -3.1, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1, rate_func=ease_out_back)
        self.play(FadeIn(vault, shift=RIGHT * 0.4), FadeIn(door), FadeIn(spokes),
                  FadeIn(hub, scale=0.3), FadeIn(vault_label),
                  run_time=1.4, rate_func=ease_out_back)
        # packets harvested: stream from centre into the vault door
        packets = VGroup(*[Square(side_length=0.34, stroke_width=0,
                                  fill_color=CYAN, fill_opacity=0.95).move_to(
                                      [-0.9 + i * 0.15, 1.55 - i * 0.28, 0])
                           for i in range(5)])
        self.play(LaggedStart(*[FadeIn(p, scale=0.3) for p in packets],
                              lag_ratio=0.15), run_time=1.0, rate_func=ease_out_back)
        self.play(LaggedStart(*[p.animate.move_to([4.2, -0.15, 0]).scale(0.4)
                                for p in packets], lag_ratio=0.18),
                  run_time=1.5, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeOut(packets), door.animate.set_fill(GOLD, opacity=0.25),
                  run_time=0.7, rate_func=rate_functions.ease_out_cubic)
        # machine grows to threshold
        self.play(FadeIn(frame, shift=LEFT * 0.4), FadeIn(machine_label),
                  Create(threshold), run_time=1.2, rate_func=ease_out_back)
        for i, row in enumerate(rows):
            self.play(LaggedStart(*[FadeIn(s, scale=0.3) for s in row],
                                  lag_ratio=0.1),
                      run_time=0.95, rate_func=ease_out_back)
            if i == 2:
                self.play(FadeIn(thresh_label, shift=DOWN * 0.25),
                          run_time=0.8, rate_func=ease_out_back)
        ring = self.pulse_ring([-4.1, 0.55, 0], color=RED, r=0.6)
        self.play(Create(ring), ring.animate.scale(2.4).set_stroke(opacity=0),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        # vault opens, packets come back out gold
        self.play(Rotate(VGroup(door, spokes, hub), angle=PI / 2,
                         about_point=[4.2, -0.15, 0]),
                  FadeIn(payoff, shift=UP * 0.3),
                  run_time=1.3, rate_func=rate_functions.ease_in_out_cubic)
        out_packets = VGroup(*[Square(side_length=0.34, stroke_width=0,
                                      fill_color=GOLD, fill_opacity=0.95).move_to(
                                          [4.2, -0.15, 0]) for _ in range(4)])
        self.add(out_packets)
        self.play(LaggedStart(*[p.animate.move_to([0.7 + i * 0.5, 1.35, 0])
                                for i, p in enumerate(out_packets)],
                              lag_ratio=0.15),
                  run_time=1.2, rate_func=ease_out_back)


class Shot0018Bespoke(MotionScene):
    time_scale = 0.85
    """Recorded traffic clock: packets recorded into a vault, clock hands
    spin through years, migration bar crawls. VO 20s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(18)

        title = txt("RECORDED TRAFFIC", 68, WHITE).move_to([0, 3.1, 0])
        question = txt("SECRET FOR HOW LONG?", 52, CYAN).move_to([0, 2.3, 0])
        # vault left
        vault = RoundedRectangle(corner_radius=0.08, width=2.7, height=2.9,
                                 stroke_color=GOLD, stroke_width=6,
                                 fill_color="#0B1420", fill_opacity=1)
        vault.move_to([-4.9, -0.35, 0])
        door = Circle(radius=0.8, stroke_color=GOLD, stroke_width=6,
                      fill_color=FAINT, fill_opacity=1).move_to([-4.9, -0.35, 0])
        hub = Dot([-4.9, -0.35, 0], radius=0.18, color=GOLD)
        vault_label = txt("VAULT", 34, GOLD).move_to([-4.9, -1.52, 0])
        # clock centre
        clock = Circle(radius=1.65, stroke_color=WHITE, stroke_width=7,
                       fill_color="#0B1420", fill_opacity=1).move_to([0.2, -0.35, 0])
        ticks = VGroup()
        for i in range(12):
            a = i * TAU / 12
            ticks.add(Square(side_length=0.14, stroke_width=0, fill_color=MUTED,
                             fill_opacity=1).move_to(
                                 [0.2 + 1.38 * np.cos(a), -0.35 + 1.38 * np.sin(a), 0]))
        hour = Line([0.2, -0.35, 0], [0.2, 0.55, 0], color=WHITE, stroke_width=10)
        minute = Line([0.2, -0.35, 0], [1.15, -0.35, 0], color=CYAN, stroke_width=7)
        pin = Dot([0.2, -0.35, 0], radius=0.14, color=GOLD)
        year = txt("2026", 76, GOLD).move_to([4.3, 0.55, 0])
        year_label = txt("YEARS PASS", 38, MUTED).move_to([4.3, -0.35, 0])
        # migration bar bottom
        bar_label = txt("MIGRATION TAKES YEARS", 44, CYAN).move_to([-0.55, -2.55, 0])
        bar_bg = Line([-6.0, -3.2, 0], [6.0, -3.2, 0], color=FAINT, stroke_width=18)
        bar = Line([-6.0, -3.2, 0], [-5.99, -3.2, 0], color=CYAN, stroke_width=18)
        pct = txt("0%", 48, CYAN).move_to([5.3, -2.55, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1, rate_func=ease_out_back)
        self.play(FadeIn(vault, shift=LEFT * 0.4), FadeIn(door), FadeIn(hub, scale=0.3),
                  FadeIn(vault_label), run_time=1.3, rate_func=ease_out_back)
        # two waves of packets recorded
        for wave in range(2):
            packets = VGroup(*[Square(side_length=0.3, stroke_width=0,
                                      fill_color=CYAN, fill_opacity=0.95).move_to(
                                          [-2.2 + i * 0.1, 1.35 - i * 0.3, 0])
                               for i in range(4)])
            self.play(LaggedStart(*[FadeIn(p, scale=0.3) for p in packets],
                                  lag_ratio=0.15),
                      run_time=0.9, rate_func=ease_out_back)
            self.play(LaggedStart(*[p.animate.move_to([-4.9, -0.35, 0]).scale(0.4)
                                    for p in packets], lag_ratio=0.18),
                      run_time=1.3, rate_func=rate_functions.ease_in_out_cubic)
            self.play(FadeOut(packets), run_time=0.5)
        self.play(FadeIn(question, shift=UP * 0.25), run_time=1.1, rate_func=ease_out_back)
        self.play(FadeIn(clock, scale=0.85),
                  LaggedStart(*[FadeIn(t, scale=0.3) for t in ticks], lag_ratio=0.05),
                  FadeIn(hour), FadeIn(minute), FadeIn(pin, scale=0.3),
                  FadeIn(year), FadeIn(year_label),
                  run_time=1.8, rate_func=ease_out_back)
        self.play(Create(bar_bg), FadeIn(bar_label), FadeIn(pct),
                  run_time=1.0, rate_func=rate_functions.ease_out_cubic)
        # years spin, bar crawls: paired beats
        stages = [("2028", -3.0, "25%"), ("2030", 0.0, "50%"),
                  ("2032", 3.0, "75%"), ("2035", 4.8, "90%")]
        for y, x, p in stages:
            new_year = txt(y, 76, GOLD).move_to([4.3, 0.55, 0])
            new_pct = txt(p, 48, CYAN).move_to([5.3, -2.55, 0])
            new_bar = Line([-6.0, -3.2, 0], [x, -3.2, 0], color=CYAN, stroke_width=18)
            self.play(Rotate(minute, angle=-TAU, about_point=[0.2, -0.35, 0],
                             rate_func=rate_functions.ease_in_out_cubic),
                      Rotate(hour, angle=-TAU / 6, about_point=[0.2, -0.35, 0],
                             rate_func=rate_functions.ease_in_out_cubic),
                      FadeOut(year, rate_func=fade_out_first),
                      FadeIn(new_year, rate_func=fade_in_second),
                      FadeOut(pct, rate_func=fade_out_first),
                      FadeIn(new_pct, rate_func=fade_in_second),
                      Transform(bar, new_bar,
                                rate_func=rate_functions.ease_in_out_cubic),
                      run_time=1.7)
            year, pct = new_year, new_pct
            clock_grp = VGroup(clock, ticks, hour, minute, pin)
            self.play(clock_grp.animate.shift(UP * 0.07),
                      run_time=0.65, rate_func=rate_functions.ease_in_out_sine)
            self.play(clock_grp.animate.shift(DOWN * 0.07),
                      run_time=0.65, rate_func=rate_functions.ease_in_out_sine)
        ring = self.pulse_ring([-4.9, -0.35, 0], r=0.55)
        self.play(Create(ring), ring.animate.scale(2.2).set_stroke(opacity=0),
                  run_time=1.0, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)


class Shot0019Bespoke(MotionScene):
    time_scale = 1.08
    """Cloudflare bars: 2025 over 35% vs Dec 2026 73% post-quantum
    traffic, counters climb, lock payoff. VO 14s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(19)

        title = txt("POST-QUANTUM TRAFFIC", 60, WHITE).move_to([0, 3.1, 0])
        axis = Line([-5.6, -2.55, 0], [5.6, -2.55, 0], color=MUTED, stroke_width=6)
        # bar 1: 35% height 1.9 ; bar 2: 73% height 3.95 (top 1.4, clear of title)
        bar1 = Rectangle(width=2.2, height=0.01, fill_color=CYAN,
                         fill_opacity=0.92, stroke_width=0).move_to([-2.9, -2.55, 0])
        bar2 = Rectangle(width=2.2, height=0.01, fill_color=GOLD,
                         fill_opacity=0.92, stroke_width=0).move_to([2.9, -2.55, 0])
        label1 = txt("2025", 52, CYAN).move_to([-2.9, -3.2, 0])
        label2 = txt("DEC 2026", 52, GOLD).move_to([2.9, -3.2, 0])
        count1 = txt("0%", 72, CYAN).move_to([-2.9, -0.08, 0])
        count2 = txt("0%", 72, GOLD).move_to([2.9, 1.95, 0])
        lock = make_lock(0, -0.9, s=0.72)

        def grown(cx, h, color):
            b = Rectangle(width=2.2, height=h, fill_color=color,
                          fill_opacity=0.92, stroke_width=0)
            return b.move_to([cx, -2.55 + h / 2, 0])

        self.play(FadeIn(title, shift=UP * 0.3), Create(axis),
                  run_time=1.2, rate_func=ease_out_back)
        self.play(FadeIn(label1, shift=UP * 0.25), FadeIn(count1),
                  run_time=0.9, rate_func=ease_out_back)
        for pct, h in [("12%", 0.65), ("24%", 1.3), ("35%+", 1.9)]:
            new_c1 = txt(pct, 72, CYAN).move_to([-2.9, -0.08, 0])
            self.play(Transform(bar1, grown(-2.9, h, CYAN),
                                rate_func=rate_functions.ease_in_out_cubic),
                      FadeOut(count1, rate_func=fade_out_first),
                      FadeIn(new_c1, rate_func=fade_in_second),
                      run_time=1.15)
            count1 = new_c1
        self.play(FadeIn(label2, shift=UP * 0.25), FadeIn(count2),
                  run_time=0.9, rate_func=ease_out_back)
        for pct, h in [("25%", 1.35), ("49%", 2.65), ("73%", 3.95)]:
            new_c2 = txt(pct, 72, GOLD).move_to([2.9, 1.95, 0])
            self.play(Transform(bar2, grown(2.9, h, GOLD),
                                rate_func=rate_functions.ease_in_out_cubic),
                      FadeOut(count2, rate_func=fade_out_first),
                      FadeIn(new_c2, rate_func=fade_in_second),
                      run_time=1.25)
            count2 = new_c2
        self.play(LaggedStart(FadeIn(lock[0], shift=DOWN * 0.3),
                              FadeIn(lock[1], shift=UP * 0.3),
                              FadeIn(lock[2], scale=0.3), lag_ratio=0.25),
                  run_time=1.5, rate_func=ease_out_back)
        ring = self.pulse_ring([0, -0.9, 0], r=0.45)
        self.play(Create(ring), ring.animate.scale(2.0).set_stroke(opacity=0),
                  run_time=0.95, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(lock.animate.shift(UP * 0.1), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(lock.animate.shift(DOWN * 0.1), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0020Bespoke(MotionScene):
    time_scale = 1.04
    """Two names, two jobs: ML-KEM handshake builds left, ML-DSA
    signature builds right, divider between. VO 23s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(20)

        divider = DashedLine([0, 3.3, 0], [0, -2.2, 0], color=MUTED, stroke_width=4)
        # left: ML-KEM handshake
        kem_name = txt("ML-KEM", 84, CYAN).move_to([-3.55, 2.85, 0])
        kem_sub = txt("HANDSHAKE", 48, WHITE).move_to([-3.55, 1.95, 0])
        box_a = RoundedRectangle(corner_radius=0.08, width=1.9, height=2.3,
                                 stroke_color=CYAN, stroke_width=5,
                                 fill_color="#0B1420", fill_opacity=1).move_to([-5.15, -0.55, 0])
        box_b = RoundedRectangle(corner_radius=0.08, width=1.9, height=2.3,
                                 stroke_color=GOLD, stroke_width=5,
                                 fill_color="#0B1420", fill_opacity=1).move_to([-1.95, -0.55, 0])
        wire = Line([-4.2, -0.55, 0], [-2.9, -0.55, 0], color=MUTED, stroke_width=7)
        clasp = VGroup(
            Arc(radius=0.42, start_angle=PI / 2, angle=PI, color=CYAN, stroke_width=10)
            .move_arc_center_to([-3.72, -0.55, 0]),
            Arc(radius=0.42, start_angle=-PI / 2, angle=PI, color=GOLD, stroke_width=10)
            .move_arc_center_to([-3.38, -0.55, 0]))
        for arc in clasp:
            arc.set_fill(opacity=0)
        packet = Square(side_length=0.34, stroke_width=0, fill_color=GOLD,
                        fill_opacity=0.95).move_to([-5.15, -0.55, 0])
        kem_lock = make_lock(-3.55, -2.4, s=0.55)
        # right: ML-DSA signature
        dsa_name = txt("ML-DSA", 84, GOLD).move_to([3.55, 2.85, 0])
        dsa_sub = txt("SIGNATURES", 48, WHITE).move_to([3.55, 1.95, 0])
        paper = RoundedRectangle(corner_radius=0.06, width=3.3, height=3.1,
                                 stroke_color=MUTED, stroke_width=5,
                                 fill_color="#0B1420", fill_opacity=1).move_to([3.55, -0.55, 0])
        doc_lines = VGroup(*[Line([2.35, 0.65 - j * 0.48, 0],
                                  [4.75 - (0.5 if j == 2 else 0), 0.65 - j * 0.48, 0],
                                  color=CYAN if j % 2 else MUTED, stroke_width=6)
                             for j in range(3)])
        signature = ParametricFunction(
            lambda t: np.array([2.45 + t * 0.55, -1.6 + 0.3 * np.sin(t * 2.6), 0]),
            t_range=[0, 4], color=GOLD, stroke_width=9)
        signature.set_fill(opacity=0)
        stamp = txt("SIGNED", 34, GREEN).rotate(-12 * DEGREES).move_to([4.15, -0.85, 0])
        payoff = txt("TWO NAMES. TWO JOBS.", 56, WHITE).move_to([0, -3.3, 0])

        self.play(Create(divider), run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        # left builds
        self.play(FadeIn(kem_name, shift=UP * 0.3), run_time=1.2, rate_func=ease_out_back)
        self.play(FadeIn(box_a, shift=LEFT * 0.4), FadeIn(box_b, shift=RIGHT * 0.4),
                  run_time=1.3, rate_func=ease_out_back)
        self.play(Create(wire), run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.play(LaggedStart(*[Create(a) for a in clasp], lag_ratio=0.3),
                  FadeIn(kem_sub, shift=UP * 0.25),
                  run_time=1.4, rate_func=ease_out_back)
        self.add(packet)
        for x in [-3.55, -1.95, -5.15, -1.95]:
            self.play(packet.animate.move_to([x, -0.55, 0]), run_time=1.05,
                      rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeOut(packet),
                  LaggedStart(FadeIn(kem_lock[0], shift=DOWN * 0.25),
                              FadeIn(kem_lock[1], shift=UP * 0.25),
                              FadeIn(kem_lock[2], scale=0.3), lag_ratio=0.25),
                  run_time=1.5, rate_func=ease_out_back)
        ring = self.pulse_ring([-3.55, -0.55, 0], color=CYAN, r=0.5)
        self.play(Create(ring), ring.animate.scale(2.0).set_stroke(opacity=0),
                  run_time=0.95, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        # right builds
        self.play(FadeIn(dsa_name, shift=UP * 0.3), run_time=1.2, rate_func=ease_out_back)
        self.play(FadeIn(paper, shift=RIGHT * 0.4), run_time=1.2, rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(l) for l in doc_lines], lag_ratio=0.2),
                  FadeIn(dsa_sub, shift=UP * 0.25),
                  run_time=1.6, rate_func=rate_functions.ease_out_cubic)
        self.play(Create(signature), run_time=1.8, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeIn(stamp, scale=1.6), run_time=0.8, rate_func=ease_out_back)
        ring = self.pulse_ring([4.15, -0.85, 0], color=GREEN, r=0.45)
        self.play(Create(ring), ring.animate.scale(2.0).set_stroke(opacity=0),
                  run_time=0.95, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(FadeIn(payoff, shift=UP * 0.3),
                  kem_name.animate.scale(1.08), dsa_name.animate.scale(1.08),
                  run_time=1.3, rate_func=ease_out_back)
        self.play(kem_name.animate.scale(1 / 1.08), dsa_name.animate.scale(1 / 1.08),
                  VGroup(box_a, box_b, wire, clasp, paper, doc_lines, signature, stamp).animate.shift(UP * 0.08),
                  run_time=0.9, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(box_a, box_b, wire, clasp, paper, doc_lines, signature, stamp).animate.shift(DOWN * 0.08),
                  run_time=0.9, rate_func=rate_functions.ease_in_out_sine)


class Shot0021Bespoke(MotionScene):
    time_scale = 1.03
    """Lock made of noise: centred swarm converges into a lock, shackle
    closes, text lands top and bottom. VO 10s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(21)
        random.seed(21)
        swarm = VGroup()
        for _ in range(190):
            s = Square(side_length=random.choice([0.08, 0.11, 0.15]),
                       stroke_width=0,
                       fill_color=random.choice([CYAN, WHITE, GOLD]),
                       fill_opacity=random.uniform(0.4, 0.95))
            s.move_to([random.uniform(-6.15, 6.15), random.uniform(-2.85, 2.5), 0])
            swarm.add(s)
        self.add(swarm)
        targets = []
        for i, sq in enumerate(swarm):
            if i < 70:  # shackle: two concentric arcs
                a = PI * (i % 35) / 34
                r = 1.45 if i < 35 else 1.18
                targets.append([r * np.cos(a), 0.45 + r * np.sin(a), 0])
            else:  # body: jittered grid, keep keyhole clear
                gx = -1.8 + (i % 13) * 0.3 + random.uniform(-0.06, 0.06)
                gy = 0.3 - ((i - 70) // 13) * 0.3 + random.uniform(-0.06, 0.06)
                if gx * gx + (gy + 0.7) ** 2 < 0.3:
                    gy -= 0.55
                targets.append([gx, gy, 0])
        top = txt("THE LOCK IS", 72, WHITE).move_to([0, 3.1, 0])
        bottom = txt("MADE OF NOISE", 76, CYAN).move_to([0, -3.05, 0])
        hole = Dot([0, -0.7, 0], radius=0.26, color=GOLD)

        self.play(FadeIn(top, shift=UP * 0.3), run_time=1.1, rate_func=ease_out_back)
        self.play(*[sq.animate.move_to(t) for sq, t in zip(swarm, targets)],
                  run_time=3.0, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeIn(hole, scale=2.0), FadeIn(bottom, shift=UP * 0.3),
                  run_time=1.3, rate_func=ease_out_back)
        # noise jitter: the lock never sits perfectly still
        for dx, dy in [(0.07, 0.05), (-0.1, -0.04), (0.05, -0.06), (0, 0.05)]:
            self.play(swarm.animate.shift([dx, dy, 0]), run_time=0.7,
                      rate_func=rate_functions.ease_in_out_sine)
        ring = self.pulse_ring([0, -0.35, 0], r=0.7)
        self.play(Create(ring), ring.animate.scale(2.8).set_stroke(opacity=0),
                  run_time=1.1, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(swarm.animate.shift(UP * 0.09), hole.animate.shift(UP * 0.09),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        self.play(swarm.animate.shift(DOWN * 0.09), hole.animate.shift(DOWN * 0.09),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)


class Shot0022Bespoke(MotionScene):
    """Build matrix A: grid fills cell by cell, equation assembles term
    by term, easy payoff. VO 17s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(22)

        # matrix left: 4x4 pixel cells inside brackets
        cells = []
        for r in range(4):
            row = VGroup()
            for c in range(4):
                row.add(Square(side_length=0.62, stroke_width=0,
                               fill_color=CYAN if (r + c) % 3 else GOLD,
                               fill_opacity=0.35 + 0.18 * ((r * 4 + c) % 4)).move_to(
                                   [-5.35 + c * 0.85, 1.55 - r * 0.85, 0]))
            cells.append(row)
        bracket_l = VGroup(
            Line([-5.95, 2.15, 0], [-5.95, -1.55, 0], color=WHITE, stroke_width=8),
            Line([-5.95, 2.15, 0], [-5.6, 2.15, 0], color=WHITE, stroke_width=8),
            Line([-5.95, -1.55, 0], [-5.6, -1.55, 0], color=WHITE, stroke_width=8))
        bracket_r = VGroup(
            Line([-2.2, 2.15, 0], [-2.2, -1.55, 0], color=WHITE, stroke_width=8),
            Line([-2.55, 2.15, 0], [-2.2, 2.15, 0], color=WHITE, stroke_width=8),
            Line([-2.55, -1.55, 0], [-2.2, -1.55, 0], color=WHITE, stroke_width=8))
        a_label = txt("A", 84, CYAN).move_to([-4.05, 2.85, 0])
        # equation right, term by term
        terms = [("t", WHITE, 0.6), ("=", MUTED, 1.7), ("A", CYAN, 2.8),
                 ("x", MUTED, 3.9), ("s", GOLD, 5.0)]
        term_objs = [txt(s, 96, c).move_to([x, 0.9, 0]) for s, c, x in terms]
        secret = VGroup(*[Square(side_length=0.5, stroke_width=0, fill_color=GOLD,
                                 fill_opacity=0.95).move_to([5.0, -0.35 - j * 0.72, 0])
                          for j in range(3)])
        t_vec = VGroup(*[Square(side_length=0.5, stroke_width=0, fill_color=WHITE,
                                fill_opacity=0.95).move_to([0.6, -0.35 - j * 0.72, 0])
                         for j in range(3)])
        clean = txt("CLEAN EQUATIONS", 56, WHITE).move_to([0, -2.75, 0])
        easy = txt("EASY TO SOLVE", 64, GREEN).move_to([0, -2.75, 0])
        check = VMobject(color=GREEN, stroke_width=14)
        check.set_points_as_corners([[4.35, -2.75, 0], [4.8, -3.15, 0], [5.6, -2.3, 0]])

        self.play(FadeIn(a_label, shift=UP * 0.3),
                  LaggedStart(*[Create(l) for l in bracket_l], lag_ratio=0.2),
                  LaggedStart(*[Create(l) for l in bracket_r], lag_ratio=0.2),
                  run_time=1.5, rate_func=ease_out_back)
        for row in cells:
            self.play(LaggedStart(*[FadeIn(s, scale=0.3) for s in row],
                                  lag_ratio=0.14),
                      run_time=1.35, rate_func=ease_out_back)
        for t in term_objs:
            self.play(FadeIn(t, shift=UP * 0.3), run_time=0.95, rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(s, scale=0.3) for s in t_vec], lag_ratio=0.18),
                  LaggedStart(*[FadeIn(s, scale=0.3) for s in secret], lag_ratio=0.18),
                  run_time=1.4, rate_func=ease_out_back)
        self.play(FadeIn(clean, shift=UP * 0.3), run_time=1.1, rate_func=ease_out_back)
        self.play(FadeOut(clean, rate_func=fade_out_first),
                  FadeIn(easy, rate_func=fade_in_second),
                  Create(check, rate_func=fade_in_second),
                  run_time=1.3)
        ring = self.pulse_ring([-4.05, 0.3, 0], color=CYAN, r=0.6)
        self.play(Create(ring), ring.animate.scale(2.6).set_stroke(opacity=0),
                  run_time=1.0, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(VGroup(*cells).animate.shift(UP * 0.08),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(*cells).animate.shift(DOWN * 0.08),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)


class Shot0023Bespoke(MotionScene):
    time_scale = 0.785
    """Gaussian elimination opens it: row swap, scale, eliminate steps
    turn the matrix into identity, secret revealed, lock opens. VO 27s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(23)

        title = txt("GAUSSIAN ELIMINATION", 56, WHITE).move_to([0, 3.15, 0])
        op_label = txt("SWAP ROWS", 48, CYAN).move_to([-3.3, 2.35, 0])
        # 4 rows x 4 cells, left-centre zone
        random.seed(23)
        rows = []
        for r in range(4):
            row = VGroup()
            for c in range(4):
                row.add(Square(side_length=0.6, stroke_width=0,
                               fill_color=CYAN if (r + c) % 3 else GOLD,
                               fill_opacity=0.4 + 0.15 * ((r + c) % 4)).move_to(
                                   [-5.15 + c * 0.82, 1.35 - r * 0.82, 0]))
            rows.append(row)
        bracket_l = Line([-5.95, 1.95, 0], [-5.95, -1.75, 0], color=WHITE, stroke_width=8)
        bracket_r = Line([-1.95, 1.95, 0], [-1.95, -1.75, 0], color=WHITE, stroke_width=8)
        # secret panel right
        s_label = txt("s = ?", 72, GOLD).move_to([3.6, 2.35, 0])
        secret_cells = VGroup(*[Square(side_length=0.62, stroke_width=0,
                                       fill_color=FAINT, fill_opacity=1).move_to(
                                           [3.6, 1.47 - j * 0.82, 0])
                                for j in range(4)])
        secret_vals = VGroup(*[txt(v, 56, GOLD).move_to([3.6, 1.47 - j * 0.82, 0])
                               for j, v in enumerate(["3", "1", "4", "1"])])
        lock = make_lock(3.6, -2.92, s=0.62)
        payoff = txt("SECRET REVEALED", 50, GOLD).move_to([-2.7, -2.85, 0])
        payoff2 = txt("THE LOCK OPENS", 50, GREEN).move_to([-2.7, -2.85, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.2, rate_func=ease_out_back)
        self.play(Create(bracket_l), Create(bracket_r), FadeIn(s_label),
                  run_time=1.1, rate_func=rate_functions.ease_out_cubic)
        for row in rows:
            self.play(LaggedStart(*[FadeIn(s, scale=0.3) for s in row],
                                  lag_ratio=0.12),
                      run_time=1.25, rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(s, scale=0.3) for s in secret_cells],
                              lag_ratio=0.15),
                  run_time=1.1, rate_func=ease_out_back)
        # SWAP rows 1 and 3 (visible travel)
        self.play(FadeIn(op_label, shift=UP * 0.25), run_time=0.9, rate_func=ease_out_back)
        self.play(rows[0].animate.shift(RIGHT * 0.35), rows[2].animate.shift(LEFT * 0.35),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_cubic)
        self.play(rows[0].animate.move_to([-3.95, 1.35 - 2 * 0.82, 0]),
                  rows[2].animate.move_to([-3.95, 1.35, 0]),
                  run_time=1.3, rate_func=rate_functions.ease_in_out_cubic)
        rows[0], rows[2] = rows[2], rows[0]
        # SCALE row 2
        new_op = txt("SCALE A ROW", 48, CYAN).move_to([-3.3, 2.35, 0])
        self.play(FadeOut(op_label, rate_func=fade_out_first),
                  FadeIn(new_op, rate_func=fade_in_second),
                  run_time=0.9)
        self.play(*[s.animate.set_fill(GOLD, opacity=1).scale(1.18) for s in rows[1]],
                  run_time=1.1, rate_func=ease_out_back)
        self.play(*[s.animate.scale(1 / 1.18) for s in rows[1]],
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        # ELIMINATE: below-diagonal cells zero out row by row
        op_label = new_op
        new_op = txt("ELIMINATE", 48, CYAN).move_to([-3.3, 2.35, 0])
        self.play(FadeOut(op_label, rate_func=fade_out_first),
                  FadeIn(new_op, rate_func=fade_in_second),
                  run_time=0.9)
        for r in range(4):
            zeroed = []
            for c in range(4):
                if c == r:
                    continue
                cell = rows[r][c]
                zeroed.append(cell.animate.set_fill(FAINT, opacity=0.35).scale(0.55))
            self.play(*zeroed, run_time=1.15,
                      rate_func=rate_functions.ease_in_out_cubic)
            self.play(rows[r][r].animate.scale(1.18), run_time=0.65,
                      rate_func=rate_functions.ease_in_out_sine)
            self.play(rows[r][r].animate.scale(1 / 1.18), run_time=0.55,
                      rate_func=rate_functions.ease_in_out_sine)
        # diagonal lights up: identity
        op_label = new_op
        new_op = txt("IDENTITY", 48, GREEN).move_to([-3.3, 2.35, 0])
        self.play(FadeOut(op_label, rate_func=fade_out_first),
                  FadeIn(new_op, rate_func=fade_in_second),
                  *[rows[r][r].animate(rate_func=ease_out_back)
                    .set_fill(GREEN, opacity=1).scale(1.25)
                    for r in range(4)],
                  run_time=1.3)
        self.play(*[rows[r][r].animate.scale(1 / 1.25) for r in range(4)],
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        # secret revealed cell by cell
        new_s = txt("s =", 72, GOLD).move_to([3.6, 2.35, 0])
        self.play(FadeOut(s_label, rate_func=fade_out_first),
                  FadeIn(new_s, rate_func=fade_in_second),
                  FadeIn(payoff, shift=UP * 0.3, rate_func=ease_out_back),
                  run_time=1.1)
        for v in secret_vals:
            self.play(FadeIn(v, scale=1.25), run_time=0.85, rate_func=ease_out_back)
        # lock appears and opens
        self.play(LaggedStart(FadeIn(lock[0], shift=DOWN * 0.3),
                              FadeIn(lock[1], shift=UP * 0.3),
                              FadeIn(lock[2], scale=0.3), lag_ratio=0.25),
                  run_time=1.5, rate_func=ease_out_back)
        self.play(Rotate(lock[0], angle=34 * DEGREES,
                         about_point=[3.6 - 0.53, -2.92 + 0.62, 0],
                         rate_func=ease_out_back),
                  FadeOut(payoff, rate_func=fade_out_first),
                  FadeIn(payoff2, rate_func=fade_in_second),
                  run_time=1.3)
        ring = self.pulse_ring([3.6, -2.92, 0], color=GREEN, r=0.45)
        self.play(Create(ring), ring.animate.scale(1.8).set_stroke(opacity=0),
                  run_time=0.95, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)


class Shot0024Bespoke(MotionScene):
    time_scale = 0.88
    """Add dirt: clean equation, noise rains onto it, + e lands, the
    equation shakes and the solver check fails. VO 15s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(24)
        random.seed(24)

        title = txt("ADD DIRT", 80, WHITE).move_to([0, 3.05, 0])
        terms = [("t", WHITE, -3.6), ("=", MUTED, -2.3), ("A", CYAN, -1.0),
                 ("x", MUTED, 0.3), ("s", GOLD, 1.6)]
        term_objs = [txt(s, 110, c).move_to([x, 0.85, 0]) for s, c, x in terms]
        plus_e = VGroup(txt("+", 110, RED).move_to([2.95, 0.85, 0]),
                        txt("e", 110, RED).move_to([4.3, 0.85, 0]))
        equation = VGroup(*term_objs)
        dirt = VGroup()
        for _ in range(70):
            dirt.add(Square(side_length=random.choice([0.09, 0.13, 0.18]),
                            stroke_width=0,
                            fill_color=random.choice([RED, GOLD, MUTED]),
                            fill_opacity=random.uniform(0.5, 0.95)).move_to(
                                [random.uniform(-5.6, 5.6), random.uniform(1.85, 2.45), 0]))
        pile = VGroup()
        for _ in range(46):
            pile.add(Square(side_length=random.choice([0.1, 0.14, 0.2]),
                            stroke_width=0,
                            fill_color=random.choice([RED, GOLD, MUTED]),
                            fill_opacity=random.uniform(0.5, 0.95)).move_to(
                                [random.uniform(-4.6, 4.6),
                                 -2.35 + random.uniform(0, 0.55) *
                                 (1 - abs(random.uniform(-1, 1))), 0]))
        solver = txt("SOLVER:", 52, MUTED).move_to([-3.4, -3.15, 0])
        fail = txt("?", 96, RED).move_to([-1.15, -3.15, 0])
        cross = VGroup(Line([0.4, -2.75, 0], [1.25, -3.55, 0], color=RED, stroke_width=12),
                       Line([0.4, -3.55, 0], [1.25, -2.75, 0], color=RED, stroke_width=12))

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1, rate_func=ease_out_back)
        for t in term_objs:
            self.play(FadeIn(t, shift=UP * 0.3), run_time=0.85, rate_func=ease_out_back)
        self.play(equation.animate.shift(UP * 0.08), run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(equation.animate.shift(DOWN * 0.08), run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)
        # dirt rains in two waves
        half = len(dirt) // 2
        for wave in [dirt[:half], dirt[half:]]:
            self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in wave],
                                  lag_ratio=0.03),
                      run_time=0.9, rate_func=ease_out_back)
            self.play(*[d.animate.shift([random.uniform(-0.25, 0.25),
                                         random.uniform(-2.6, -1.7), 0])
                        for d in wave],
                      run_time=1.25, rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(plus_e, scale=1.5), run_time=0.9, rate_func=ease_out_back)
        # equation shakes under the dirt
        full_eq = VGroup(equation, plus_e)
        for dx in [0.14, -0.22, 0.18, -0.1, 0]:
            self.play(full_eq.animate.shift(RIGHT * dx), run_time=0.32,
                      rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeOut(dirt), LaggedStart(*[FadeIn(p, scale=0.3) for p in pile],
                                             lag_ratio=0.03),
                  run_time=1.2, rate_func=ease_out_back)
        self.play(FadeIn(solver, shift=UP * 0.25), FadeIn(fail, scale=1.6),
                  run_time=1.1, rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(l) for l in cross], lag_ratio=0.3),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.play(full_eq.animate.shift(UP * 0.08), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(full_eq.animate.shift(DOWN * 0.08), run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
