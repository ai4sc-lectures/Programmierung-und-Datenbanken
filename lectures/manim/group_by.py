"""Manim scene for the slide "Bedingte Aggregation in SQL" (13c_Datenbanken_SQL_Select.qmdx).

GroupByAvg: the table Mitarbeiter holds one row per fee payment (Honorar). GROUP BY MitarbeiterID, Name
sorts the rows into one group per employee, AVG(Honorar) is computed per group, and every group collapses
into one result row: Meier (400 + 600 + 500) / 3 = 500, Schulz (300 + 500) / 2 = 400, Weber 500 / 1 = 500.

Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css).

Render, from the lectures/ directory:

    manim/render.sh manim/group_by.py GroupByAvg 1200,760 images/13c_Datenbanken_SQL_Select/manim_group_by.mp4

Still for PDF/Typst (last frame):

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/group_by.py GroupByAvg
    cp <scratchpad>/images/group_by/GroupByAvg_ManimCE_*.png images/13c_Datenbanken_SQL_Select/manim_group_by_last.png
"""
from manim import *
from ai4sc_style.manim_ragged import RaggedScene

config.frame_height = 7.6
config.frame_width = 12
config.background_color = "#F8F7F2"

INK = "#302F2B"
MUTED = "#68665E"
HEAD = "#91B5CB"       # blue: header
NEUTRAL = "#F1EEE4"    # surface-raised: ungrouped rows
GROUP = {1: "#C4D6DE", 2: "#E7D6A8", 3: "#C2CBBC"}   # blue / yellow / green tint per employee
GROUP_TEXT = {1: "#42708C", 2: "#7F6310", 3: "#52664D"}   # matching -text tones for the group labels
FONT = "Helvetica Neue"
MONO = "Menlo"

ROWS = [(1, "Meier", 400), (2, "Schulz", 300), (1, "Meier", 600),
        (3, "Weber", 500), (2, "Schulz", 500), (1, "Meier", 500)]
WIDTHS = [0.85, 1.45, 1.45]
H = 0.56
GAP = 0.05


def T(text, size=24, color=INK, font=FONT, **kw):
    return Text(text, font=font, font_size=size * 2, color=color, **kw).scale(0.5)


def row(values, widths, fill, bold=False):
    cells = VGroup()
    x = 0
    for v, w in zip(values, widths):
        box = Rectangle(width=w, height=H, stroke_width=0, fill_color=fill, fill_opacity=1)
        box.move_to([x + w / 2, 0, 0])
        cells.add(VGroup(box, T(str(v), 22 if bold else 26, INK, weight=BOLD if bold else NORMAL).move_to(box)))
        x += w + GAP
    return cells


class GroupByAvg(RaggedScene):
    def construct(self):
        left = -5.75
        top = 2.75
        head = row(["ID", "Name", "Honorar"], WIDTHS, HEAD, bold=True)
        head.move_to([left + head.width / 2, top, 0])
        title = T("Mitarbeiter", 28, INK, weight=BOLD).next_to(head, UP, buff=0.14, aligned_edge=LEFT)
        rows = []
        for i, r in enumerate(ROWS):
            rr = row(r, WIDTHS, NEUTRAL)
            rr.move_to([left + rr.width / 2, top - (i + 1) * (H + GAP), 0])
            rows.append(rr)
        self.play(FadeIn(title), FadeIn(head), *[FadeIn(r) for r in rows], run_time=1)

        cap = T("1. Gruppen bilden: gleiche MitarbeiterID und gleicher Name", 28, MUTED).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(cap))
        self.play(*[c[0].animate.set_fill(GROUP[ROWS[i][0]]) for i, r in enumerate(rows) for c in r], run_time=1)

        # sort rows into groups with a gap between groups
        order = sorted(range(len(ROWS)), key=lambda i: (ROWS[i][0], i))
        y = top - (H + GAP)
        targets, group_rows, prev = {}, {}, None
        for i in order:
            g = ROWS[i][0]
            if prev is not None and g != prev:
                y -= 0.28
            targets[i] = y
            group_rows.setdefault(g, []).append(i)
            y -= H + GAP
            prev = g
        self.play(*[rows[i].animate.move_to([rows[i].get_x(), targets[i], 0]) for i in range(len(rows))],
                  run_time=1.4)
        labels = {}
        for g, idx in group_rows.items():
            yc = sum(targets[i] for i in idx) / len(idx)
            labels[g] = T(f"Gruppe {ROWS[idx[0]][1]}", 24, GROUP_TEXT[g], weight=BOLD).move_to(
                [-1.6, yc + 0.22, 0], aligned_edge=LEFT)
        self.play(*[FadeIn(l, shift=RIGHT * 0.2) for l in labels.values()], run_time=0.8)
        self.wait(0.4)

        cap2 = T("2. AVG(Honorar) je Gruppe berechnen", 28, MUTED).move_to(cap)
        self.play(FadeOut(cap), FadeIn(cap2))
        formulas = {}
        for g, idx in group_rows.items():
            vals = [ROWS[i][2] for i in idx]
            text = f"({' + '.join(map(str, vals))}) / {len(vals)}" if len(vals) > 1 else f"{vals[0]} / 1"
            yc = sum(targets[i] for i in idx) / len(idx)
            f = T(text, 23, INK).move_to([-1.6, yc - 0.2, 0], aligned_edge=LEFT)
            formulas[g] = f
            self.play(FadeIn(f, shift=RIGHT * 0.2), run_time=0.6)
        self.wait(0.3)

        cap3 = T("3. Eine Ergebniszeile je Gruppe", 28, MUTED).move_to(cap)
        self.play(FadeOut(cap2), FadeIn(cap3))
        rw = [0.55, 1.25, 1.85]
        rx = 6.0 - 0.15 - (sum(rw) + 2 * GAP)
        rhead = row(["ID", "Name", "AVG(Honorar)"], rw, HEAD, bold=True)
        rhead.move_to([rx + rhead.width / 2, top, 0])
        rtitle = T("Ergebnis", 28, INK, weight=BOLD).next_to(rhead, UP, buff=0.14, aligned_edge=LEFT)
        self.play(FadeIn(rtitle), FadeIn(rhead), run_time=0.6)
        for g, idx in group_rows.items():
            vals = [ROWS[i][2] for i in idx]
            avg = sum(vals) // len(vals)
            first = ROWS[idx[0]]
            res = row([first[0], first[1], avg], rw, GROUP[g])
            res.move_to([rx + res.width / 2, (labels[g].get_y() + formulas[g].get_y()) / 2, 0])
            arrow = Arrow(formulas[g].get_right() + RIGHT * 0.1, res.get_left() + LEFT * 0.1, buff=0,
                          color=MUTED, stroke_width=3, tip_length=0.16,
                          max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)
            self.play(GrowArrow(arrow), FadeIn(res, shift=RIGHT * 0.2), run_time=0.7)
        self.wait(2)
