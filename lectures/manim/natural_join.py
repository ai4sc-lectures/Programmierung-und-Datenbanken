"""Manim scene for the slides "Natürlicher Verbund" (13c_Datenbanken_SQL_Select.qmdx).

NaturalJoin: Bauwerke NATURAL JOIN Gemeinden. For every Bauwerk the foreign key GemeindeID is matched
with the primary key GemeindeID of Gemeinden; the two rows are combined into one result row in which
GemeindeID appears once. Sanitz (GemeindeID 3) has no Bauwerk and does not appear in the result.

Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css).

Render, from the lectures/ directory:

    manim/render.sh manim/natural_join.py NaturalJoin 1200,760 images/13c_Datenbanken_SQL_Select/manim_natural_join.mp4

Still for PDF/Typst (last frame):

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/natural_join.py NaturalJoin
    cp <scratchpad>/images/natural_join/NaturalJoin_ManimCE_*.png images/13c_Datenbanken_SQL_Select/manim_natural_join_last.png
"""
from manim import *
from ai4sc_style.manim_ragged import RaggedScene

config.frame_height = 7.6
config.frame_width = 12
config.background_color = "#F8F7F2"

INK = "#302F2B"
MUTED = "#68665E"
PK = "#8B9E87"          # green: primary key
FK = "#C58E89"          # red: foreign key / join column
COL = "#91B5CB"         # blue: other columns
ROW = ["#C4D6DE", "#F1EEE4"]
OFF = "#C8C6BF"         # gray tint: no partner
RED_LINE = "#B7726C"
RED_TEXT = "#8E524C"
FONT = "Helvetica Neue"

H = 0.46
GAP = 0.05

BAU = [(5000, "Tankstelle", 2), (5001, "Hotel", 1), (5002, "Kirche", 2)]
GEM = [(1, "Dummerstorf", "7.329"), (2, "Graal-Müritz", "4.278"), (3, "Sanitz", "5.831")]


def T(text, size=22, color=INK, **kw):
    return Text(str(text), font=FONT, font_size=size * 2, color=color, **kw).scale(0.5)


def cells(values, widths, fills, x0, y, bold=False):
    """One table row as a VGroup of (box, label) cells, left edge at x0."""
    row = VGroup()
    x = x0
    for v, w, f in zip(values, widths, fills):
        box = Rectangle(width=w, height=H, stroke_width=0, fill_color=f, fill_opacity=1)
        box.move_to([x + w / 2, y, 0])
        row.add(VGroup(box, T(v, 17 if bold else 20, INK, weight=BOLD if bold else NORMAL).move_to(box)))
        x += w + GAP
    return row


class NaturalJoin(RaggedScene):
    def construct(self):
        bw = [1.55, 1.65, 1.55]
        gw = [1.55, 1.75, 1.35]
        bx, gx = -5.85, 1.0
        top = 2.55

        # input tables
        b_title = T("Bauwerke", 24, INK, weight=BOLD).move_to([bx, top + 0.45, 0], aligned_edge=LEFT)
        g_title = T("Gemeinden", 24, INK, weight=BOLD).move_to([gx, top + 0.45, 0], aligned_edge=LEFT)
        b_head = cells(["BauwerksID", "Bauwerkstyp", "GemeindeID"], bw, [PK, COL, FK], bx, top, bold=True)
        g_head = cells(["GemeindeID", "Name", "Einwohner"], gw, [PK, COL, COL], gx, top, bold=True)
        b_rows = [cells(r, bw, [ROW[i % 2]] * 3, bx, top - (i + 1) * (H + GAP)) for i, r in enumerate(BAU)]
        g_rows = [cells(r, gw, [ROW[i % 2]] * 3, gx, top - (i + 1) * (H + GAP)) for i, r in enumerate(GEM)]
        b_lab = T("Fremdschlüssel", 19, RED_TEXT).next_to(b_rows[-1][2], DOWN, buff=0.12)
        g_lab = T("Primärschlüssel", 19, "#52664D").next_to(g_rows[-1][0], DOWN, buff=0.12)
        self.add(b_title, g_title, b_head, g_head, *b_rows, *g_rows)
        self.play(FadeIn(b_lab), FadeIn(g_lab), run_time=0.6)

        # result table
        rw = [1.55, 1.65, 1.55, 1.75, 1.35]
        rx = -sum(rw) / 2 - 2 * GAP
        rtop = -0.55
        r_title = T("Bauwerke NATURAL JOIN Gemeinden", 24, INK, weight=BOLD).move_to(
            [rx, rtop + 0.45, 0], aligned_edge=LEFT)
        r_head = cells(["BauwerksID", "Bauwerkstyp", "GemeindeID", "Name", "Einwohner"], rw,
                       [PK, COL, FK, COL, COL], rx, rtop, bold=True)
        self.play(FadeIn(r_title), FadeIn(r_head), run_time=0.7)

        gem_index = {g[0]: i for i, g in enumerate(GEM)}
        for i, b in enumerate(BAU):
            j = gem_index[b[2]]
            fk_cell, pk_cell = b_rows[i][2], g_rows[j][0]
            arrow = Arrow(fk_cell.get_right(), pk_cell.get_left(), buff=0.08, color=RED_LINE,
                          stroke_width=3, tip_length=0.16, max_tip_length_to_length_ratio=1,
                          max_stroke_width_to_length_ratio=100)
            self.play(Indicate(fk_cell, color=FK, scale_factor=1.12),
                      Indicate(pk_cell, color=PK, scale_factor=1.12), run_time=0.6)
            self.play(Create(arrow), run_time=0.6)
            y = rtop - (i + 1) * (H + GAP)
            target = cells([b[0], b[1], b[2], GEM[j][1], GEM[j][2]], rw, [ROW[i % 2]] * 5, rx, y)
            src = VGroup(b_rows[i][0].copy(), b_rows[i][1].copy(), b_rows[i][2].copy(),
                         g_rows[j][1].copy(), g_rows[j][2].copy())
            self.play(ReplacementTransform(src, target), FadeOut(arrow), run_time=1.0)

        # Sanitz has no Bauwerk
        sanitz = g_rows[2]
        self.play(*[c[0].animate.set_fill(OFF) for c in sanitz],
                  *[c[1].animate.set_color(MUTED) for c in sanitz], run_time=0.7)
        note = T("Sanitz hat kein Bauwerk und fehlt im Ergebnis.", 21, MUTED).move_to(
            [0, rtop - 4 * (H + GAP) - 0.35, 0])
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2)
