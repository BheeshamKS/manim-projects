"""Zoom-timeline scenes for the date-beat shots.
Shot 6: full reveal, then zoom to 16 NOV.
Shots 8/10/56/57: already zoomed, pan to that day, detail above.
Silkscreen pixel font, pixel-stepped blocks, fitted centred labels.
Duration = voiceover estimate + 1.2s, never under, never still 2s+.
"""
import random

from manim import *

WHITE, MUTED, FAINT = "#E8F1FF", "#7C8DA6", "#1E2A3D"
CYAN, GOLD = "#00C2FF", "#FFD60A"
FONT = "Silkscreen"
DATES = ["16 NOV", "30 NOV", "2 DEC", "5 DEC", "2027"]
# ZOOM 1.7 (was 2.15): active + both neighbours fit inside +-6.3
# (3 segments = 7.2 * 1.7 = 12.24 wide), so no segment label is
# clipped at the frame edge in the settled zoomed framing.
SEG_W, GAP, ZOOM = 2.28, 0.18, 1.7


def ease_out_back(t):
    c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def txt(s, size=44, color=WHITE):
    m = Text(s, font=FONT, font_size=size * 4, color=color)
    m.scale(0.25)
    return m


def pixel_block(w, h, color, notch=0.13):
    hw, hh, n = w / 2, h / 2, notch
    pts = [(-hw + n, hh), (hw - n, hh), (hw - n, hh - n), (hw, hh - n),
           (hw, -hh + n), (hw - n, -hh + n), (hw - n, -hh),
           (-hw + n, -hh), (-hw + n, -hh + n), (-hw, -hh + n),
           (-hw, hh - n), (-hw + n, hh - n)]
    return Polygon(*[[x, y, 0] for x, y in pts], stroke_width=0,
                   fill_color=color, fill_opacity=1)


class TimelineShot(Scene):
    cfg = {"duration": 19, "active": 0, "reveal": True,
           "date": "16 NOV", "explain": "results shared privately"}

    def construct(self):
        cfg = self.cfg
        dur = cfg["duration"] + 1.2
        active = cfg["active"]
        self.camera.background_color = "#000000"
        random.seed(5)
        stars = VGroup()
        for _ in range(42):
            s = random.choice([0.05, 0.08, 0.11])
            sq = Square(side_length=s, stroke_width=0, fill_color=WHITE,
                        fill_opacity=random.uniform(0.08, 0.3))
            sq.move_to([round(random.uniform(-7, 7) * 4) / 4,
                        round(random.uniform(-4, 4) * 4) / 4, 0])
            stars.add(sq)
        self.add(stars)

        total = SEG_W * 5 + GAP * 4
        x0 = -total / 2 + SEG_W / 2
        seg_x = [x0 + i * (SEG_W + GAP) for i in range(5)]
        blocks, labels = [], []
        for i, d in enumerate(DATES):
            done = i < active
            block = pixel_block(SEG_W, 0.62, CYAN if done else FAINT)
            block.move_to([seg_x[i], -2.6, 0])
            lab = txt(d, 30, "#000000" if done else MUTED)
            if lab.width > SEG_W - 0.45:
                lab.scale((SEG_W - 0.45) / lab.width)
            lab.move_to([seg_x[i], -2.6, 0])
            blocks.append(block); labels.append(lab)
        for i in range(cfg.get("hide_before", 0)):
            blocks[i].set_opacity(0); labels[i].set_opacity(0)
        timeline = VGroup(*blocks, *labels)

        date = txt(cfg["date"], 150, WHITE)
        date.move_to([0, 2.05, 0])
        explain = txt(cfg["explain"], 44, CYAN)
        if explain.width > 12.4:
            explain.scale(12.4 / explain.width)
        explain.move_to([0, 0.15, 0])
        detail = VGroup(date, explain)

        zoom = cfg.get("zoom", ZOOM)
        elapsed = 0.0
        if cfg["reveal"]:
            title = txt("THE TIMELINE", 52, WHITE)
            title.move_to([0, 2.6, 0])
            self.play(FadeIn(title, shift=UP * 0.25), run_time=dur * 0.07,
                      rate_func=ease_out_back)
            self.play(LaggedStart(
                *[AnimationGroup(FadeIn(b, shift=UP * 0.2), FadeIn(l))
                  for b, l in zip(blocks, labels)], lag_ratio=0.12),
                run_time=dur * 0.14, rate_func=rate_functions.ease_out_cubic)
            self.play(blocks[active].animate.set_fill(GOLD, opacity=1),
                      labels[active].animate.set_color("#000000"),
                      run_time=dur * 0.05, rate_func=ease_out_back)
            # Far segments: detach from the group and animate them with
            # the same zoom transform while fading out. A plain FadeOut
            # on group members pins them in place while the zooming
            # neighbours grow into them (label overlap mid-zoom).
            far = [i for i in range(5) if abs(i - active) > 1]
            keep = [i for i in range(5) if i not in far]
            for i in far:
                timeline.remove(blocks[i], labels[i])
            centre = (seg_x[keep[0]] + seg_x[keep[-1]]) / 2
            anims = [FadeOut(title, shift=UP * 0.3),
                     timeline.animate.scale(zoom).move_to(
                         [-(seg_x[active] - centre) * zoom, -2.35, 0])]
            for i in far:
                fx = (seg_x[i] - seg_x[active]) * zoom
                anims.append(blocks[i].animate.scale(zoom)
                             .move_to([fx, -2.35, 0]).set_opacity(0))
                anims.append(labels[i].animate.scale(zoom)
                             .move_to([fx, -2.35, 0]).set_opacity(0))
            self.play(*anims, run_time=dur * 0.15,
                      rate_func=rate_functions.ease_in_out_cubic)
            self.remove(*[blocks[i] for i in far],
                        *[labels[i] for i in far])
            elapsed = dur * 0.41
        else:
            # start one segment back, pan into the active day;
            # segments beyond the right neighbour start hidden (they
            # would peek in as a clipped sliver), far-left fades on pan
            for i in range(5):
                if i > active or i < active - 1:
                    blocks[i].set_opacity(0)
                    labels[i].set_opacity(0)
            timeline.scale(zoom).move_to(
                [-seg_x[max(active - 1, 0)] * zoom, -2.35, 0])
            self.add(timeline)
            far_left = [i for i in range(5) if i < active - 1]
            self.play(timeline.animate.shift(
                          LEFT * (SEG_W + GAP) * zoom),
                      # shift matches the pan: a plain FadeOut would pin
                      # the far segment in place while neighbours pan into it
                      *[FadeOut(blocks[i], labels[i],
                                shift=LEFT * (SEG_W + GAP) * zoom,
                                rate_func=rate_functions.ease_in_cubic)
                        for i in far_left],
                      *([blocks[active + 1].animate.shift(
                              LEFT * (SEG_W + GAP) * zoom).set_opacity(1),
                         labels[active + 1].animate.shift(
                              LEFT * (SEG_W + GAP) * zoom).set_opacity(1)]
                        if active + 1 < 5 else []),
                      run_time=dur * 0.16,
                      rate_func=rate_functions.ease_in_out_cubic)
            self.play(blocks[active].animate.set_fill(GOLD, opacity=1),
                      labels[active].animate.set_color("#000000"),
                      run_time=dur * 0.06, rate_func=ease_out_back)
            elapsed = dur * 0.22

        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.3) for m in detail],
                              lag_ratio=0.2),
                  run_time=dur * 0.14, rate_func=ease_out_back)
        elapsed += dur * 0.14
        # breathing pulse + slow drift for the remainder, never still
        remaining = max(dur - elapsed, 1.6)
        cycles = max(int(remaining // 2.2), 1)
        per = remaining / (cycles * 2)
        for _ in range(cycles):
            self.play(blocks[active].animate.scale(1.04),
                      detail.animate.shift(UP * 0.05),
                      run_time=per, rate_func=rate_functions.ease_in_out_sine)
            self.play(blocks[active].animate.scale(1 / 1.04),
                      detail.animate.shift(DOWN * 0.05),
                      run_time=per, rate_func=rate_functions.ease_in_out_sine)


class Shot0006(TimelineShot):
    cfg = {"duration": 19, "active": 0, "reveal": True, "date": "16 NOV",
           "explain": "results shared privately\nwith several cryptographers"}


class Shot0008(TimelineShot):
    cfg = {"duration": 16, "active": 1, "reveal": False, "date": "30 NOV",
           "explain": "four papers published\nmachine-checked"}


class Shot0010(TimelineShot):
    cfg = {"duration": 23, "active": 2, "reveal": False, "date": "2 DEC",
           "explain": "move immediately\nno widespread threat"}


class Shot0056(TimelineShot):
    cfg = {"duration": 24, "active": 3, "reveal": False, "date": "5 DEC",
           "explain": "separate weaknesses\nalgorithm unnamed"}


class Shot0057(TimelineShot):
    cfg = {"duration": 29, "active": 4, "reveal": False, "date": "2027",
           "hide_before": 2, "fade_exit": 2,
           "explain": "2029 becomes 2027\n2030 / 2031 deadlines"}
