"""Bespoke shots 41-48 for THE GALACTIC ATTACK.
Standard: approved shots 2/3/5 and batches 9-40.
Silkscreen, black, white/cyan/gold (+red/green only where function
requires), pixel field, ease_out_back, protected zones, a nameable
event every 1-2s. Durations: VO + 1.1-1.6s, verified with ffprobe.
VO: 41=23 42=23 43=14 44=18 45=28 46=6 47=28 48=24.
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

    def swap_text(self, old, new, t_out=0.35, t_in=0.6):
        self.play(FadeOut(old), run_time=t_out,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(new, scale=1.12), run_time=t_in,
                  rate_func=ease_out_back)
        return new


class Shot0041Bespoke(MotionScene):
    time_scale = 0.879
    """Signatures size tax: ML-DSA-44 key paper fills to exactly
    1,312 bytes, signature paper fills to exactly 2,420, extra
    signature copies stack behind it, TLS/certs payoff. VO 23s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(41)

        title = txt("ML-DSA-44", 72, GOLD).move_to([0, 3.25, 0])
        sub = txt("SIGNATURES ARE WORSE", 40, RED).move_to([0, 2.55, 0])

        def doc(cx, label, color, cols, rows):
            frame = paper(cx, 0.15, 3.9, 2.9, color)
            lab = txt(label, 44, color).move_to([cx, 2.05, 0])
            grid_rows = []
            for r in range(rows):
                row = VGroup()
                y = 1.15 - r * (2.0 / max(rows - 1, 1))
                for c in range(cols):
                    x = cx - 1.5 + c * (3.0 / (cols - 1))
                    row.add(Square(side_length=0.3, stroke_width=0,
                                   fill_color=color, fill_opacity=0.9)
                            .move_to([x, y, 0]))
                grid_rows.append(row)
            count = txt("0", 72, color).move_to([cx, -1.85, 0])
            unit = txt("BYTES", 38, color).move_to([cx, -2.52, 0])
            return frame, lab, grid_rows, count, unit

        k_frame, k_lab, k_rows, k_count, k_unit = doc(
            -3.55, "PUBLIC KEY", CYAN, 7, 4)
        s_frame, s_lab, s_rows, s_count, s_unit = doc(
            3.55, "SIGNATURE", GOLD, 7, 6)
        # extra signature copies that stack behind the main one
        copies = []
        for dx, dy in [(0.45, 0), (0.9, 0)]:
            copies.append(paper(3.55 + dx, 0.15 + dy, 3.9, 2.9, MUTED))
        several = txt("SEVERAL PER CONNECTION", 44, GOLD)
        several.move_to([0, -3.25, 0])
        payoff = txt("TLS + CERTS: REWORK", 50, RED).move_to([0, -3.25, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(sub, shift=UP * 0.25), run_time=0.95,
                  rate_func=ease_out_back)
        self.play(FadeIn(k_frame, shift=LEFT * 0.4), FadeIn(k_lab),
                  FadeIn(k_count), FadeIn(k_unit),
                  run_time=1.15, rate_func=ease_out_back)
        for i, row in enumerate(k_rows):
            self.play(LaggedStart(*[FadeIn(sq, scale=0.3) for sq in row],
                                  lag_ratio=0.08),
                      run_time=0.9, rate_func=ease_out_back)
            total = [328, 656, 984, 1312][i]
            label = f"{total:,}" if total >= 1000 else str(total)
            k_count = self.swap_text(
                k_count, txt(label, 72, CYAN).move_to([-3.55, -1.85, 0]),
                0.3, 0.5)
        self.play(Create(check(-0.95, 1.3, s=0.75)), run_time=0.8,
                  rate_func=ease_out_back)
        self.play(FadeIn(s_frame, shift=RIGHT * 0.4), FadeIn(s_lab),
                  FadeIn(s_count), FadeIn(s_unit),
                  run_time=1.15, rate_func=ease_out_back)
        # signature fills in four beats of six rows -> 605 each
        for i in range(4):
            rows_now = s_rows[i * 6 // 4:(i + 1) * 6 // 4] or [s_rows[i]]
            # rows split 1,2,1,2 -> use explicit pairs instead
            rows_now = [s_rows[2 * i - (1 if i else 0)]] if False else None
            pairs = [(0, 1), (2, 3), (4,), (5,)]
            rows_now = [s_rows[j] for j in pairs[i]]
            self.play(LaggedStart(
                *[FadeIn(sq, scale=0.3) for row in rows_now for sq in row],
                lag_ratio=0.05),
                run_time=0.9, rate_func=ease_out_back)
            total = 605 * (i + 1)
            label = f"{total:,}" if total >= 1000 else str(total)
            s_count = self.swap_text(
                s_count, txt(label, 72, GOLD).move_to([3.55, -1.85, 0]),
                0.3, 0.5)
        # signature paper visibly outgrows the key paper
        self.play(s_frame.animate.set_stroke(GOLD, width=11),
                  VGroup(k_frame, *k_rows).animate.scale(0.93),
                  run_time=1.05, rate_func=ease_out_back)
        # copies stack in behind, one at a time
        for cp in reversed(copies):
            cp.set_z_index(-1)
            self.add(cp)
            start = cp.get_center()
            cp.shift(LEFT * 1.6 + DOWN * 0.5).set_stroke(opacity=0)
            self.play(cp.animate.move_to(start).set_stroke(opacity=1),
                      run_time=0.95, rate_func=ease_out_back)
        self.play(FadeIn(several, shift=UP * 0.3), run_time=1.0,
                  rate_func=ease_out_back)
        self.play(FadeOut(several), run_time=0.45,
                  rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(payoff, scale=1.18), run_time=1.0,
                  rate_func=ease_out_back)
        ring = self.pulse_ring([3.55, -1.85, 0], color=GOLD, r=0.5)
        self.play(Create(ring), ring.animate.scale(1.8).set_stroke(opacity=0),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(title.animate.scale(1.1), run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(title.animate.scale(1 / 1.1),
                  VGroup(s_frame, *s_rows).animate.shift(UP * 0.09),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(s_frame, *s_rows).animate.shift(DOWN * 0.09),
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)


class Shot0042Bespoke(MotionScene):
    time_scale = 0.928
    """Structure attack surface: the structured grid runs fast
    (runner races the rows, FAST stamp), then cracks spread across
    its surface, cells redden, a bracket grabs it. VO 23s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(42)

        title = txt("ALL THAT STRUCTURE", 56, WHITE).move_to([0, 3.25, 0])
        gx, gy, cols, rows_n = -4.55, 1.55, 6, 4
        dx, dy = 1.08, 0.98
        panel = paper(-1.85, 0.1, 6.9, 4.1, MUTED)
        cells = []
        for r in range(rows_n):
            row = []
            for c in range(cols):
                sq = Square(side_length=0.82, stroke_color=CYAN,
                            stroke_width=4, fill_color="#0B1420",
                            fill_opacity=1)
                sq.move_to([gx + c * dx, gy - r * dy, 0])
                dot = Square(side_length=0.26, stroke_width=0,
                             fill_color=CYAN, fill_opacity=0.9)
                dot.move_to(sq.get_center())
                row.append(VGroup(sq, dot))
            cells.append(row)
        runner = Dot([gx, gy, 0], radius=0.24, color=WHITE)
        runner.set_stroke(GOLD, width=5)
        streaks = VGroup(*[Line([3.1, 2.05 - i * 0.5, 0],
                                [4.3 - (i % 2) * 0.5, 2.05 - i * 0.5, 0],
                                color=GREEN, stroke_width=8)
                           for i in range(3)])
        fast = txt("FAST", 76, GREEN).move_to([4.5, 0.35, 0])
        fast_sub = txt("SMALL + QUICK", 34, GREEN).move_to([4.5, -0.45, 0])
        # cracks across the surface
        crack1_pts = [[-4.9, 1.9, 0], [-3.9, 1.25, 0], [-3.35, 1.5, 0],
                      [-2.5, 0.75, 0], [-1.95, 1.0, 0], [-1.1, 0.35, 0]]
        crack2_pts = [[-2.5, 0.75, 0], [-2.15, -0.15, 0], [-2.6, -0.8, 0],
                      [-1.9, -1.55, 0]]
        crack1 = VMobject(color=RED, stroke_width=9)
        crack1.set_points_as_corners(crack1_pts)
        crack2 = VMobject(color=RED, stroke_width=9)
        crack2.set_points_as_corners(crack2_pts)
        attack = VGroup(txt("ATTACK", 58, RED).move_to([4.6, 0.75, 0]),
                        txt("SURFACE", 58, RED).move_to([4.6, -0.05, 0]))
        # grabbing bracket arms around the panel
        arm_l = VMobject(color=RED, stroke_width=10)
        arm_l.set_points_as_corners([[-5.95, 1.9, 0], [-5.55, 1.9, 0],
                                     [-5.55, -1.7, 0], [-5.95, -1.7, 0]])
        arm_r = VMobject(color=RED, stroke_width=10)
        arm_r.set_points_as_corners([[2.25, 1.9, 0], [1.85, 1.9, 0],
                                     [1.85, -1.7, 0], [2.25, -1.7, 0]])
        payoff = txt("SOMETHING TO GRAB?", 52, GOLD).move_to([0, -3.0, 0])

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(FadeIn(panel, shift=LEFT * 0.35), run_time=1.0,
                  rate_func=ease_out_back)
        for row in cells:
            self.play(LaggedStart(*[FadeIn(c, scale=0.4) for c in row],
                                  lag_ratio=0.09),
                      run_time=1.0, rate_func=ease_out_back)
        # runner races each row: structure = speed
        self.add(runner)
        for r in range(rows_n):
            y = gy - r * dy
            self.play(runner.animate.move_to([gx + 5 * dx, y, 0]),
                      *[cells[r][c][1].animate.set_fill(GREEN, opacity=1)
                        for c in range(cols)],
                      run_time=0.85, rate_func=rate_functions.ease_in_cubic)
            if r < rows_n - 1:
                self.play(runner.animate.move_to([gx, y - dy, 0]),
                          run_time=0.45,
                          rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeOut(runner),
                  LaggedStart(*[Create(s) for s in streaks], lag_ratio=0.2),
                  run_time=0.9, rate_func=ease_out_back)
        self.play(FadeIn(fast, scale=1.2), FadeIn(fast_sub),
                  run_time=1.0, rate_func=ease_out_back)
        fast_check = check(4.5, -1.35, s=0.85)
        self.play(Create(fast_check), run_time=0.85,
                  rate_func=ease_out_back)
        # turn: the same pattern is the weak point
        self.play(FadeOut(streaks), FadeOut(fast), FadeOut(fast_sub),
                  FadeOut(fast_check),
                  run_time=0.6, rate_func=rate_functions.ease_in_cubic)
        self.play(panel.animate.set_stroke(RED, width=7), run_time=0.8,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(Create(crack1), run_time=1.25,
                  rate_func=rate_functions.ease_in_cubic)
        hot = [(0, 1), (0, 3), (1, 2), (1, 4)]
        self.play(*[cells[r][c][0].animate.set_fill(RED, opacity=0.55)
                    for r, c in hot],
                  run_time=1.0, rate_func=ease_out_back)
        self.play(Create(crack2), run_time=1.1,
                  rate_func=rate_functions.ease_in_cubic)
        hot2 = [(2, 2), (3, 3), (2, 4)]
        self.play(*[cells[r][c][0].animate.set_fill(RED, opacity=0.55)
                    for r, c in hot2],
                  FadeIn(attack, scale=1.15),
                  run_time=1.1, rate_func=ease_out_back)
        # bracket arms close in and grab the panel
        arm_l.shift(LEFT * 0.7)
        arm_r.shift(RIGHT * 0.7)
        self.play(FadeIn(arm_l), FadeIn(arm_r), run_time=0.8,
                  rate_func=ease_out_back)
        self.play(arm_l.animate.shift(RIGHT * 0.7),
                  arm_r.animate.shift(LEFT * 0.7),
                  run_time=0.95, rate_func=ease_out_back)
        for dxs in [0.07, -0.11, 0.05, 0]:
            self.play(VGroup(panel, *[c for row in cells for c in row],
                             crack1, crack2).animate.shift(RIGHT * dxs),
                      run_time=0.3, rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeIn(payoff, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        ring = self.pulse_ring([-2.5, 0.75, 0], color=RED, r=0.45)
        self.play(Create(ring), ring.animate.scale(2.3).set_stroke(opacity=0),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(attack.animate.scale(1.07), run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(attack.animate.scale(1 / 1.07), run_time=0.65,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0043Bespoke(MotionScene):
    time_scale = 1.044
    """Structured vs unstructured: neat connected grid left, random
    cloud right, FrodoKEM tag, words lock in alternately. VO 14s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(43)
        random.seed(43)

        panel_l = paper(-3.45, 0.35, 5.7, 3.5, CYAN)
        panel_r = paper(3.45, 0.35, 5.7, 3.5, GOLD)
        lab_l = txt("STRUCTURED", 52, CYAN).move_to([-3.35, 2.65, 0])
        lab_r = txt("UNSTRUCTURED", 52, GOLD).move_to([3.3, 2.65, 0])
        sub_l = txt("MODULE LATTICE", 38, MUTED).move_to([-3.45, -1.85, 0])
        sub_r = txt("FrodoKEM USES IT", 38, MUTED).move_to([3.45, -1.85, 0])
        # left: perfect grid + connecting lines
        grid_pts = [[-5.35 + c * 0.95, 1.55 - r * 0.8, 0]
                    for r in range(4) for c in range(5)]
        grid_dots = [Dot(p, radius=0.17, color=CYAN) for p in grid_pts]
        grid_lines = VGroup()
        for r in range(4):
            grid_lines.add(Line(grid_pts[r * 5], grid_pts[r * 5 + 4],
                                color=CYAN, stroke_width=4
                                ).set_stroke(opacity=0.55))
        for c in range(5):
            grid_lines.add(Line(grid_pts[c], grid_pts[15 + c],
                                color=CYAN, stroke_width=4
                                ).set_stroke(opacity=0.55))
        # right: irregular cloud, skewed links
        cloud_pts = [[random.uniform(1.35, 5.55), random.uniform(-0.95, 1.7),
                      0] for _ in range(20)]
        cloud_dots = [Dot(p, radius=random.uniform(0.11, 0.2), color=GOLD)
                      for p in cloud_pts]
        cloud_lines = VGroup()
        for i in range(0, 18, 2):
            cloud_lines.add(Line(cloud_pts[i], cloud_pts[i + 1],
                                 color=GOLD, stroke_width=4
                                 ).set_stroke(opacity=0.5))
        payoff = txt("KEEP THOSE TWO WORDS", 50, WHITE).move_to([0, -3.05, 0])

        self.play(FadeIn(panel_l, shift=LEFT * 0.4),
                  FadeIn(panel_r, shift=RIGHT * 0.4),
                  run_time=1.1, rate_func=ease_out_back)
        self.play(FadeIn(lab_l, shift=UP * 0.3), run_time=0.95,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in grid_dots],
                              lag_ratio=0.04),
                  run_time=1.25, rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(l) for l in grid_lines],
                              lag_ratio=0.12),
                  FadeIn(sub_l),
                  run_time=1.2, rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(lab_r, shift=UP * 0.3), run_time=0.95,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in cloud_dots],
                              lag_ratio=0.05),
                  run_time=1.25, rate_func=ease_out_back)
        self.play(LaggedStart(*[Create(l) for l in cloud_lines],
                              lag_ratio=0.12),
                  FadeIn(sub_r),
                  run_time=1.2, rate_func=rate_functions.ease_out_cubic)
        # cloud drifts apart, grid holds its pattern
        self.play(*[d.animate.shift([random.uniform(-0.1, 0.1),
                                     random.uniform(-0.1, 0.1), 0])
                    for d in cloud_dots],
                  run_time=1.0, rate_func=rate_functions.ease_in_out_sine)
        # words lock in, alternating
        self.play(lab_l.animate.scale(1.05), panel_l.animate.set_stroke(
            CYAN, width=10), run_time=0.8, rate_func=ease_out_back)
        self.play(lab_l.animate.scale(1 / 1.05),
                  lab_r.animate.scale(1.05),
                  panel_r.animate.set_stroke(GOLD, width=10),
                  run_time=0.85, rate_func=ease_out_back)
        self.play(lab_r.animate.scale(1 / 1.05),
                  FadeIn(payoff, shift=UP * 0.3),
                  run_time=1.05, rate_func=ease_out_back)
        for cx, col in [(-3.45, CYAN), (3.45, GOLD)]:
            ring = self.pulse_ring([cx, 0.35, 0], color=col, r=0.6)
            self.play(Create(ring),
                      ring.animate.scale(2.6).set_stroke(opacity=0),
                      run_time=0.8, rate_func=rate_functions.ease_out_cubic)
            self.remove(ring)
        self.play(VGroup(*grid_dots).animate.shift(UP * 0.08),
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(*grid_dots).animate.shift(DOWN * 0.08),
                  run_time=0.6, rate_func=rate_functions.ease_in_out_sine)


class Shot0044Bespoke(MotionScene):
    time_scale = 1.058
    """Paper title two words: four papers fan in, the main one takes
    centre, descriptor lines type in, QUASI-POLYNOMIAL and GALACTIC
    get highlighted huge. VO 18s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(44)

        minis = []
        for i, (cx, cy) in enumerate([(-4.9, 1.5), (4.9, 1.5),
                                      (-4.9, -1.9), (4.9, -1.9)]):
            m = paper(cx, cy, 2.9, 2.2, MUTED)
            lines = VGroup(*[Line([cx - 1.05, cy + 0.55 - j * 0.5, 0],
                                  [cx + 1.05 - (j % 2) * 0.55,
                                   cy + 0.55 - j * 0.5, 0],
                                  color=MUTED, stroke_width=6)
                             for j in range(3)])
            minis.append(VGroup(m, lines))
        main = paper(0, 0.15, 9.6, 4.7, WHITE)
        date = txt("NOV 30 - FOUR PAPERS", 40, MUTED).move_to([0, 3.25, 0])
        line1 = txt("A QUANTUM ALGORITHM", 46, WHITE).move_to([0, 1.6, 0])
        line2 = txt("FOR MODULE LATTICES", 46, WHITE).move_to([0, 0.85, 0])
        quasi = txt("QUASI-POLYNOMIAL", 52, CYAN).move_to([0, -0.05, 0])
        galactic = txt("GALACTIC", 84, GOLD).move_to([0, -1.3, 0])
        box_q = RoundedRectangle(corner_radius=0.08, width=8.9, height=0.95,
                                 stroke_color=CYAN, stroke_width=7,
                                 fill_opacity=0).move_to([0, -0.05, 0])
        box_g = RoundedRectangle(corner_radius=0.08, width=7.3, height=1.25,
                                 stroke_color=GOLD, stroke_width=7,
                                 fill_opacity=0).move_to([0, -1.3, 0])
        payoff = txt("TWO WORDS MATTER", 54, WHITE).move_to([0, -3.3, 0])

        self.play(FadeIn(date, shift=UP * 0.3), run_time=1.0,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(m, scale=0.5) for m in minis],
                              lag_ratio=0.22),
                  run_time=1.5, rate_func=ease_out_back)
        # main paper rises over them, minis shrink to the corners
        main.shift(DOWN * 0.6).set_stroke(opacity=0)
        self.add(main)
        self.play(main.animate.shift(UP * 0.6).set_stroke(opacity=1),
                  *[m.animate.scale(0.82) for m in minis],
                  run_time=1.25, rate_func=ease_out_back)
        self.play(FadeIn(line1, shift=UP * 0.25), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(FadeIn(line2, shift=UP * 0.25), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(FadeIn(payoff, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        # word one
        self.play(FadeIn(quasi, scale=1.08), run_time=1.15,
                  rate_func=ease_out_back)
        self.play(Create(box_q), run_time=1.0,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(VGroup(quasi, box_q).animate.scale(1.03), run_time=0.8,
                  rate_func=ease_out_back)
        self.play(VGroup(quasi, box_q).animate.scale(1 / 1.03),
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)
        # word two, bigger
        self.play(FadeIn(galactic, scale=1.15), run_time=1.2,
                  rate_func=ease_out_back)
        self.play(Create(box_g), run_time=1.0,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(VGroup(galactic, box_g).animate.scale(1.08), run_time=0.85,
                  rate_func=ease_out_back)
        self.play(VGroup(galactic, box_g).animate.scale(1 / 1.08),
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)
        # descriptor dims, the two words own the frame
        self.play(line1.animate.set_opacity(0.35),
                  line2.animate.set_opacity(0.35),
                  *[m.animate.set_opacity(0.35) for m in minis],
                  run_time=0.95, rate_func=rate_functions.ease_in_out_sine)
        for word, col, cy, f in [(quasi, CYAN, -0.05, 1.04),
                                 (galactic, GOLD, -1.3, 1.07)]:
            ring = self.pulse_ring([0, cy, 0], color=col, r=0.4)
            self.play(Create(ring),
                      ring.animate.scale(2.0).set_stroke(opacity=0),
                      word.animate.scale(f),
                      run_time=0.8, rate_func=rate_functions.ease_out_cubic)
            self.remove(ring)
            self.play(word.animate.scale(1 / f), run_time=0.6,
                      rate_func=rate_functions.ease_in_out_sine)


def curve_points(fn, x0=-5.2, x1=5.4, y0=-2.2, n=61):
    pts = []
    for i in range(n):
        t = i / (n - 1)
        pts.append([x0 + (x1 - x0) * t, y0 + fn(t), 0])
    return pts


def smooth_curve(pts, color, width=9):
    m = VMobject(color=color, stroke_width=width)
    m.set_points_smoothly([np.array(p) for p in pts])
    m.set_fill(opacity=0)
    return m


class Shot0045Bespoke(MotionScene):
    time_scale = 0.915
    """Growth curves: polynomial, exponential, quasi-polynomial draw
    in stages, labels ride the tips, doubling brackets, quasi ends
    highlighted as the headline. VO 28s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(45)

        title = txt("HOW ATTACK COST GROWS", 54, WHITE).move_to([0, 3.25, 0])
        ax_x = Arrow([-5.2, -2.2, 0], [5.85, -2.2, 0], color=MUTED,
                     stroke_width=7, buff=0)
        ax_y = Arrow([-5.2, -2.2, 0], [-5.2, 2.55, 0], color=MUTED,
                     stroke_width=7, buff=0)
        lab_x = txt("PROBLEM SIZE", 38, MUTED).move_to([4.35, -2.55, 0])
        lab_y = txt("ATTACK COST", 38, MUTED).move_to([-2.85, 2.35, 0])
        grid = VGroup()
        for gx in [-2.55, 0.1, 2.75]:
            grid.add(DashedLine([gx, -2.2, 0], [gx, 2.4, 0], color=FAINT,
                                stroke_width=4))
        for gy in [-0.65, 0.9]:
            grid.add(DashedLine([-5.2, gy, 0], [5.4, gy, 0], color=FAINT,
                                stroke_width=4))
        caption = txt("SOME GROW GENTLY", 44, CYAN).move_to([-1.65, -3.1, 0])

        curves = {
            "poly": (curve_points(lambda t: 1.5 * t ** 2), CYAN,
                     "POLYNOMIAL", [-0.6, 0.65, 0], [-0.2, 0.7, 0], 3.4),
            "exp": (curve_points(lambda t: 4.55 * t ** 7), RED,
                    "EXPONENTIAL", [1.85, 2.4, 0], [-1.0, 1.15, 0], 1.2),
            "quasi": (curve_points(lambda t: 3.15 * t ** 3.4), GOLD,
                      "QUASI-POLYNOMIAL", [0.7, 1.55, 0], [-1.3, 0.95, 0],
                      0.2),
        }

        def draw_curve(key, caption_text, caption_color):
            nonlocal caption
            pts, color, name, final_pos, off, clamp_x = curves[key]
            label = txt(name, 46 if len(name) < 13 else 42, color)
            label.move_to([min(max(pts[0][0] + off[0] + 1.6, -1.6),
                               clamp_x),
                           max(pts[0][1] + off[1], -1.0), 0])
            tip = Dot(pts[0], radius=0.2, color=color)
            tip.set_stroke(WHITE, width=4)
            self.play(FadeIn(label, scale=0.6), FadeIn(tip, scale=0.5),
                      run_time=0.8, rate_func=ease_out_back)
            chunks = 4
            per = (len(pts) - 1) // chunks
            for c in range(chunks):
                seg = pts[c * per:(c + 1) * per + 1]
                end = seg[-1]
                if c == chunks - 1:
                    lab_target = final_pos
                else:
                    lab_target = [min(max(end[0] + off[0], -1.6), clamp_x),
                                  max(end[1] + off[1], -1.0), 0]
                if c == chunks - 1 and key != "poly":
                    # fade-swap to the final label spot: riding there
                    # diagonally crosses the POLYNOMIAL label
                    self.play(Create(smooth_curve(seg, color)),
                              tip.animate.move_to(end),
                              FadeOut(label),
                              run_time=0.65,
                              rate_func=rate_functions.ease_in_out_cubic)
                    label.move_to(lab_target)
                    self.play(FadeIn(label, scale=1.05), run_time=0.4,
                              rate_func=ease_out_back)
                else:
                    self.play(Create(smooth_curve(seg, color)),
                              tip.animate.move_to(end),
                              label.animate.move_to(lab_target),
                              run_time=1.05,
                              rate_func=rate_functions.ease_in_out_cubic)
            new_cap = txt(caption_text, 44, caption_color)
            new_cap.move_to([-1.65, -3.1, 0])
            caption = self.swap_text(caption, new_cap, 0.35, 0.6)
            return label, tip

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(Create(ax_x), Create(ax_y), run_time=1.15,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(LaggedStart(*[Create(g) for g in grid], lag_ratio=0.15),
                  FadeIn(lab_x), FadeIn(lab_y),
                  run_time=1.25, rate_func=ease_out_back)
        self.play(FadeIn(caption, shift=UP * 0.25), run_time=0.9,
                  rate_func=ease_out_back)

        poly_lab, poly_tip = draw_curve("poly", "DOUBLE SIZE, FEW x",
                                        CYAN)
        # doubling bracket on the gentle curve: small cost step
        br1 = VGroup(Line([5.55, -2.2, 0], [5.55, -0.7, 0], color=CYAN,
                          stroke_width=7),
                     Line([5.35, -0.7, 0], [5.75, -0.7, 0], color=CYAN,
                          stroke_width=7),
                     Line([5.35, -2.2, 0], [5.75, -2.2, 0], color=CYAN,
                          stroke_width=7))
        self.play(Create(br1), poly_tip.animate.scale(1.5), run_time=0.95,
                  rate_func=ease_out_back)
        self.play(poly_tip.animate.scale(1 / 1.5), run_time=0.6,
                  rate_func=rate_functions.ease_in_out_sine)

        exp_lab, exp_tip = draw_curve("exp", "ADD ONE, DOUBLE COST",
                                      RED)
        ring = self.pulse_ring(exp_tip.get_center(), color=RED, r=0.4)
        self.play(Create(ring), ring.animate.scale(2.4).set_stroke(opacity=0),
                  run_time=0.85, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)

        quasi_lab, quasi_tip = draw_curve("quasi", "QUASI IN BETWEEN",
                                          GOLD)
        # headline highlight: quasi label + tip pulse, others dim
        self.play(poly_lab.animate.set_opacity(0.4),
                  exp_lab.animate.set_opacity(0.4),
                  quasi_lab.animate.scale(1.08),
                  run_time=1.0, rate_func=ease_out_back)
        new_cap = txt("THE ATTACK: QUASI", 44, GOLD)
        new_cap.move_to([-1.65, -3.1, 0])
        caption = self.swap_text(caption, new_cap, 0.35, 0.65)
        ring = self.pulse_ring(quasi_tip.get_center(), color=GOLD, r=0.42)
        self.play(Create(ring), ring.animate.scale(2.5).set_stroke(opacity=0),
                  quasi_tip.animate.scale(1.5),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(quasi_tip.animate.scale(1 / 1.5),
                  quasi_lab.animate.scale(1 / 1.08),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        # runner retraces the quasi curve end to end
        pts = curves["quasi"][0]
        runner = Dot(pts[0], radius=0.22, color=WHITE)
        runner.set_stroke(GOLD, width=5)
        self.add(runner)
        for i in [15, 30, 45, 60]:
            self.play(runner.animate.move_to(pts[i]), run_time=0.62,
                      rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeOut(runner), run_time=0.5,
                  rate_func=rate_functions.ease_in_cubic)


class Shot0046Bespoke(MotionScene):
    time_scale = 0.856
    """Which variable grows: n and k dials, needles sweep in turn,
    question marks pop, payoff lands. VO 6s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(46)

        title = txt("WHICH VARIABLE", 58, WHITE).move_to([0, 3.2, 0])
        payoff = txt("GROWS?", 84, GOLD).move_to([0, -2.85, 0])

        def dial(cx, letter, color):
            ring = Circle(radius=1.55, stroke_color=color, stroke_width=8,
                          fill_color="#0B1420", fill_opacity=1)
            ring.move_to([cx, 0.25, 0])
            ticks = VGroup()
            for i in range(9):
                a = PI * 0.85 - i * PI * 0.85 / 4
                p1 = [cx + 1.2 * np.cos(a), 0.25 + 1.2 * np.sin(a), 0]
                p2 = [cx + 1.43 * np.cos(a), 0.25 + 1.43 * np.sin(a), 0]
                ticks.add(Line(p1, p2, color=MUTED, stroke_width=6))
            needle = Line([cx, 0.25, 0], [cx - 0.85, 1.1, 0], color=color,
                          stroke_width=11)
            hub = Dot([cx, 0.25, 0], radius=0.17, color=WHITE)
            lab = txt(letter, 92, color).move_to([cx, -0.62, 0])
            q = txt("?", 72, GOLD).move_to([cx, 2.25, 0])
            return ring, ticks, needle, hub, lab, q

        n_ring, n_ticks, n_needle, n_hub, n_lab, n_q = dial(-3.1, "n", CYAN)
        k_ring, k_ticks, k_needle, k_hub, k_lab, k_q = dial(3.1, "k", GOLD)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=0.9,
                  rate_func=ease_out_back)
        self.play(FadeIn(n_ring, scale=0.6), FadeIn(k_ring, scale=0.6),
                  FadeIn(n_ticks), FadeIn(k_ticks),
                  run_time=1.0, rate_func=ease_out_back)
        self.play(FadeIn(n_lab, scale=1.3), FadeIn(n_needle), FadeIn(n_hub),
                  run_time=0.85, rate_func=ease_out_back)
        self.play(Rotate(n_needle, angle=-95 * DEGREES,
                         about_point=[-3.1, 0.25, 0]),
                  FadeIn(n_q, scale=1.2),
                  run_time=0.95, rate_func=ease_out_back)
        self.play(FadeIn(k_lab, scale=1.3), FadeIn(k_needle), FadeIn(k_hub),
                  run_time=0.85, rate_func=ease_out_back)
        self.play(Rotate(k_needle, angle=-95 * DEGREES,
                         about_point=[3.1, 0.25, 0]),
                  FadeIn(k_q, scale=1.2),
                  run_time=0.95, rate_func=ease_out_back)
        # needles seesaw: which one?
        self.play(Rotate(n_needle, angle=38 * DEGREES,
                         about_point=[-3.1, 0.25, 0]),
                  Rotate(k_needle, angle=-30 * DEGREES,
                         about_point=[3.1, 0.25, 0]),
                  run_time=0.8, rate_func=rate_functions.ease_in_out_sine)
        self.play(Rotate(n_needle, angle=-38 * DEGREES,
                         about_point=[-3.1, 0.25, 0]),
                  Rotate(k_needle, angle=30 * DEGREES,
                         about_point=[3.1, 0.25, 0]),
                  FadeIn(payoff, scale=1.3),
                  run_time=0.95, rate_func=ease_out_back)
        self.play(VGroup(n_q, k_q).animate.shift(UP * 0.14), run_time=0.6,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(n_q, k_q).animate.shift(DOWN * 0.14), run_time=0.55,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0047Bespoke(MotionScene):
    time_scale = 1.119
    """n fixed, k rises: the 256 strip stays locked while the grid
    grows 2x2 -> 3x3 -> 4x4, k counter steps, security bar and
    shield rise each time. VO 28s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(47)

        title = txt("RAISE k, NOT n", 60, WHITE).move_to([0, 3.25, 0])
        # n strip, left: segmented bar, locked
        strip_x, strip_bot, strip_h = -5.35, -1.95, 3.9
        segs = []
        for i in range(8):
            seg = Rectangle(width=1.15, height=strip_h / 8 - 0.06,
                            fill_color=CYAN, fill_opacity=0.85,
                            stroke_width=0)
            seg.move_to([strip_x,
                         strip_bot + strip_h / 16 + i * strip_h / 8, 0])
            segs.append(seg)
        n_lab = txt("n = 256", 46, CYAN).move_to([-4.95, 2.45, 0])
        fixed = txt("FIXED", 44, CYAN).move_to([-5.35, -2.6, 0])
        lock = lock_icon(-4.15, 1.55, GOLD, 0.95)
        # grid centre, bottom-left anchored
        gx, gy, cell = -2.75, -1.95, 0.92
        cells = {}
        for r in range(4):
            for c in range(4):
                sq = Square(side_length=cell - 0.1, stroke_color=GOLD,
                            stroke_width=5, fill_color="#0B1420",
                            fill_opacity=1)
                sq.move_to([gx + c * cell + cell / 2,
                            gy + r * cell + cell / 2, 0])
                dot = Square(side_length=0.26, stroke_width=0,
                             fill_color=GOLD, fill_opacity=0.9)
                dot.move_to(sq.get_center())
                cells[(r, c)] = VGroup(sq, dot)
        k_lab = txt("k = 2", 64, GOLD).move_to([-0.9, 2.5, 0])
        kem_tag = txt("ML-KEM-768: k = 3", 42, WHITE).move_to([-0.75, -2.85, 0])
        # security bar + shield, right
        bar_x, bar_bot = 4.55, -1.95
        bar_frame = Rectangle(width=1.35, height=3.9, stroke_color=MUTED,
                              stroke_width=5, fill_color="#0B1420",
                              fill_opacity=1).move_to([bar_x, 0.0, 0])
        bar = Rectangle(width=1.1, height=0.01, fill_color=GREEN,
                        fill_opacity=0.92, stroke_width=0)
        bar.move_to([bar_x, bar_bot, 0])
        sec_lab = txt("SECURITY", 42, GREEN).move_to([4.75, -2.6, 0])
        shield_pts = [[0, 0.62, 0], [0.52, 0.42, 0], [0.52, -0.12, 0],
                      [0, -0.62, 0], [-0.52, -0.12, 0], [-0.52, 0.42, 0]]
        shield = Polygon(*shield_pts, stroke_color=GREEN, stroke_width=7,
                         fill_color="#0B1420", fill_opacity=1)
        shield.move_to([bar_x, bar_bot + 0.75, 0])
        payoff = txt("SECURITY RISES", 50, GREEN).move_to([-1.2, -3.35, 0])

        def grow_bar(height):
            grown = Rectangle(width=1.1, height=height, fill_color=GREEN,
                              fill_opacity=0.92, stroke_width=0)
            grown.move_to([bar_x, bar_bot + height / 2, 0])
            return grown

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.1,
                  rate_func=ease_out_back)
        self.play(LaggedStart(*[FadeIn(s, scale=0.5) for s in segs],
                              lag_ratio=0.12),
                  FadeIn(n_lab, shift=UP * 0.25),
                  run_time=1.45, rate_func=ease_out_back)
        self.play(FadeIn(lock, scale=1.25), FadeIn(fixed),
                  run_time=1.0, rate_func=ease_out_back)
        self.play(Create(check(-5.35, -3.35, s=0.7)), run_time=0.8,
                  rate_func=ease_out_back)
        # 2x2 grid, k=2, bar step 1
        first = [cells[(r, c)] for r in range(2) for c in range(2)]
        self.play(LaggedStart(*[FadeIn(c, scale=0.4) for c in first],
                              lag_ratio=0.15),
                  FadeIn(k_lab, scale=1.2),
                  run_time=1.25, rate_func=ease_out_back)
        self.play(FadeIn(bar_frame), FadeIn(sec_lab), FadeIn(shield),
                  run_time=1.0, rate_func=ease_out_back)
        self.play(Transform(bar, grow_bar(1.3)),
                  shield.animate.move_to([bar_x, bar_bot + 1.3 + 0.75, 0]),
                  run_time=1.1, rate_func=ease_out_back)
        # grow to 3x3
        add3 = [cells[(2, 0)], cells[(2, 1)], cells[(2, 2)],
                cells[(0, 2)], cells[(1, 2)]]
        self.play(LaggedStart(*[FadeIn(c, scale=0.4) for c in add3],
                              lag_ratio=0.16),
                  run_time=1.35, rate_func=ease_out_back)
        k_lab = self.swap_text(k_lab, txt("k = 3", 64, GOLD)
                               .move_to([-0.9, 2.5, 0]), 0.32, 0.58)
        self.play(Transform(bar, grow_bar(2.55)),
                  shield.animate.move_to([bar_x, bar_bot + 2.55 + 0.75, 0]),
                  run_time=1.1, rate_func=ease_out_back)
        self.play(FadeIn(kem_tag, shift=UP * 0.25), run_time=1.0,
                  rate_func=ease_out_back)
        diag3 = [cells[(i, i)] for i in range(3)]
        self.play(*[c.animate.scale(1.06) for c in diag3], run_time=0.75,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(*[c.animate.scale(1 / 1.06) for c in diag3], run_time=0.65,
                  rate_func=rate_functions.ease_in_out_sine)
        # n has not moved: lock shakes, strip pulses, check again
        for dxs in [0.08, -0.12, 0.06, 0]:
            self.play(lock.animate.shift(RIGHT * dxs), run_time=0.28,
                      rate_func=rate_functions.ease_in_out_sine)
        self.play(n_lab.animate.scale(1.12),
                  VGroup(*segs).animate.shift(UP * 0.07),
                  run_time=0.75, rate_func=ease_out_back)
        self.play(n_lab.animate.scale(1 / 1.12),
                  VGroup(*segs).animate.shift(DOWN * 0.07),
                  FadeOut(kem_tag),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        # grow to 4x4
        add4 = [cells[(3, c)] for c in range(4)] + \
               [cells[(r, 3)] for r in range(3)]
        self.play(LaggedStart(*[FadeIn(c, scale=0.4) for c in add4],
                              lag_ratio=0.13),
                  run_time=1.45, rate_func=ease_out_back)
        k_lab = self.swap_text(k_lab, txt("k = 4", 64, GOLD)
                               .move_to([-0.9, 2.5, 0]), 0.32, 0.58)
        self.play(Transform(bar, grow_bar(3.75)),
                  shield.animate.move_to([bar_x, bar_bot + 3.75 + 0.75, 0]),
                  run_time=1.15, rate_func=ease_out_back)
        diag4 = [cells[(i, i)] for i in range(4)]
        self.play(*[c.animate.scale(1.06) for c in diag4], run_time=0.8,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(*[c.animate.scale(1 / 1.06) for c in diag4], run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeIn(payoff, shift=UP * 0.3), run_time=1.05,
                  rate_func=ease_out_back)
        self.play(Create(check(5.95, 2.5, s=0.8)), run_time=0.85,
                  rate_func=ease_out_back)
        ring = self.pulse_ring(shield.get_center(), color=GREEN, r=0.55)
        self.play(Create(ring), ring.animate.scale(2.2).set_stroke(opacity=0),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        self.play(k_lab.animate.scale(1.15), run_time=0.7,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(k_lab.animate.scale(1 / 1.15),
                  shield.animate.shift(UP * 0.1),
                  run_time=0.65, rate_func=rate_functions.ease_in_out_sine)
        self.play(shield.animate.shift(DOWN * 0.1), run_time=0.6,
                  rate_func=rate_functions.ease_in_out_sine)


class Shot0048Bespoke(MotionScene):
    time_scale = 1.045
    """Exponential in k: the gentle headline curve draws, the k axis
    gets highlighted, ticks land, the curve transforms steep red,
    cost dots climb it, WRONG AXIS stamp. VO 24s."""
    def construct(self):
        self.camera.background_color = "#000000"
        self.field_with_drift(48)

        ax_x = Arrow([-5.2, -2.2, 0], [5.85, -2.2, 0], color=MUTED,
                     stroke_width=7, buff=0)
        ax_y = Arrow([-5.2, -2.2, 0], [-5.2, 2.55, 0], color=MUTED,
                     stroke_width=7, buff=0)
        lab_y = txt("ATTACK COST", 38, MUTED).move_to([-2.85, 2.35, 0])
        lab_x = txt("SECURITY LEVEL (k)", 44, GOLD).move_to([2.45, -3.4, 0])
        axis_box = RoundedRectangle(corner_radius=0.08, width=11.3,
                                    height=0.62, stroke_color=GOLD,
                                    stroke_width=7, fill_opacity=0)
        axis_box.move_to([0.3, -2.2, 0])
        gentle_pts = curve_points(lambda t: 2.5 * t ** 2.6)
        steep_pts = curve_points(lambda t: 4.6 * t ** 6.5)
        gentle = smooth_curve(gentle_pts, CYAN)
        steep = smooth_curve(steep_pts, RED, width=10)
        quasi_lab = txt("QUASI-POLYNOMIAL?", 46, CYAN).move_to([1.15, 1.75, 0])
        exp_lab = txt("EXPONENTIAL IN k", 60, RED).move_to([0, 3.25, 0])
        # k ticks along the axis
        ticks = []
        for i, kv in enumerate([2, 3, 4, 5]):
            tx = -2.55 + i * 2.65
            tick = VGroup(Line([tx, -2.2, 0], [tx, -1.82, 0], color=GOLD,
                               stroke_width=7),
                          txt(f"k={kv}", 40, GOLD).move_to([tx, -2.8, 0]))
            ticks.append(tick)
        payoff_box = RoundedRectangle(corner_radius=0.08, width=7.6,
                                      height=1.1, stroke_color=RED,
                                      stroke_width=7, fill_color="#000000",
                                      fill_opacity=0.85).move_to([-0.7, -3.2, 0])
        payoff = txt("THE WRONG AXIS", 52, RED).move_to([-0.7, -3.2, 0])

        self.play(Create(ax_x), Create(ax_y), run_time=1.15,
                  rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(lab_y), FadeIn(lab_x, shift=UP * 0.25),
                  run_time=1.0, rate_func=ease_out_back)
        # headline curve draws gently
        per = (len(gentle_pts) - 1) // 4
        tip = Dot(gentle_pts[0], radius=0.2, color=CYAN)
        tip.set_stroke(WHITE, width=4)
        self.add(tip)
        seg_objs = []
        for c in range(4):
            seg = gentle_pts[c * per:(c + 1) * per + 1]
            seg_obj = smooth_curve(seg, CYAN)
            seg_objs.append(seg_obj)
            self.play(Create(seg_obj),
                      tip.animate.move_to(seg[-1]),
                      run_time=1.05,
                      rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeIn(quasi_lab, scale=1.18), run_time=1.0,
                  rate_func=ease_out_back)
        self.play(tip.animate.scale(1.5), run_time=0.65,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(tip.animate.scale(1 / 1.5), run_time=0.55,
                  rate_func=rate_functions.ease_in_out_sine)
        # but scale the way the standards scale: highlight the k axis
        self.play(Create(axis_box), lab_x.animate.scale(1.08),
                  run_time=1.1, rate_func=rate_functions.ease_out_cubic)
        for tick in ticks:
            self.play(FadeIn(tick, shift=UP * 0.25), run_time=0.72,
                      rate_func=ease_out_back)
        # the curve transforms: same start, brutal end. Rebuild the
        # gentle curve as one object under the segment copies, then
        # transform it; segment copies fade as the steep one lands.
        full_gentle = smooth_curve(gentle_pts, CYAN)
        self.add(full_gentle)
        self.play(Transform(full_gentle, steep),
                  FadeOut(VGroup(*seg_objs)),
                  FadeOut(quasi_lab),
                  tip.animate.move_to(steep_pts[-1]).set_fill(RED, opacity=1),
                  run_time=1.7, rate_func=rate_functions.ease_in_out_cubic)
        self.play(FadeIn(exp_lab, scale=1.15), run_time=1.1,
                  rate_func=ease_out_back)
        # cost dots climb the steep curve at each k tick
        for tx in [-2.55, 0.1, 2.75, 5.4]:
            t = (tx + 5.2) / 10.6
            y = -2.2 + 4.6 * t ** 6.5
            dot = Dot([tx, y, 0], radius=0.21, color=WHITE)
            dot.set_stroke(RED, width=5)
            self.play(FadeIn(dot, scale=0.4), run_time=0.72,
                      rate_func=ease_out_back)
        ring = self.pulse_ring(steep_pts[-1], color=RED, r=0.42)
        self.play(Create(ring), ring.animate.scale(2.5).set_stroke(opacity=0),
                  run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.remove(ring)
        # axis pulses again, stamp lands
        self.play(axis_box.animate.set_stroke(GOLD, width=12),
                  run_time=0.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(axis_box.animate.set_stroke(GOLD, width=7),
                  run_time=0.6, rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeOut(lab_x),
                  FadeOut(VGroup(*[t[1] for t in ticks])),
                  run_time=0.45, rate_func=rate_functions.ease_in_cubic)
        self.play(FadeIn(payoff_box, scale=1.1), FadeIn(payoff, scale=1.1),
                  run_time=1.0, rate_func=ease_out_back)
        self.play(VGroup(payoff_box, payoff).animate.scale(1.05),
                  run_time=0.6, rate_func=rate_functions.ease_in_out_sine)
        self.play(VGroup(payoff_box, payoff).animate.scale(1 / 1.05),
                  exp_lab.animate.scale(1.08),
                  run_time=0.6, rate_func=rate_functions.ease_in_out_sine)
        self.play(exp_lab.animate.scale(1 / 1.08), run_time=0.55,
                  rate_func=rate_functions.ease_in_out_sine)
