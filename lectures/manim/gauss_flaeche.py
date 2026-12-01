"""Manim scene for the slide "Fläche des Gebiets: Gaußsche Flächenformel" (10b_Geometrieprobleme.qmdx).

A pentagon P0 … P4 (counter-clockwise) lies away from the origin O. For every edge Pi -> Pi+1 the
triangle O, Pi, Pi+1 is drawn with its signed double area x_i*y_{i+1} - x_{i+1}*y_i: edges on the far
side of the polygon give positive triangles (sage), edges on the near side negative ones (rose).
The negative triangles remove exactly the region between the origin and the polygon, so the sum
is twice the polygon area.

Values (same as the scene): -4, 17, 26, 10, -7 -> sum 42 -> A = 21.
Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css).
Needs LaTeX (latex, dvisvgm) for MathTex.

Render, from the lectures/ directory:

    manim/render.sh manim/gauss_flaeche.py GaussFlaeche 1200,760 images/10b_Geometrieprobleme/manim_gauss_flaeche.mp4

Still for PDF/Typst (last frame):

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/gauss_flaeche.py GaussFlaeche
    cp <scratchpad>/images/gauss_flaeche/GaussFlaeche_ManimCE_*.png images/10b_Geometrieprobleme/manim_gauss_flaeche_last.png
"""
from manim import *
from ai4sc_style.manim_ragged import RaggedScene

config.frame_height = 7.6
config.frame_width = 12
config.background_color = "#F8F7F2"

INK = "#302F2B"
MUTED = "#68665E"
LIGHT = "#C9C5B8"
SAGE = "#8B9E87"
ROSE = "#C58E89"
SAGE_LINE = "#748A70"
ROSE_LINE = "#B7726C"
SAGE_TEXT = "#52664D"
ROSE_TEXT = "#8E524C"

PUNKTE = [(2, 1), (6, 1), (7, 4), (4, 6), (1, 4)]

X0, Y0, S = -5.2, -2.95, 0.72             # world -> frame


def P(p):
    return np.array([X0 + p[0] * S, Y0 + p[1] * S, 0.0])


def M(tex, color=INK, size=1.0):
    return MathTex(tex, color=color).scale(size)


class GaussFlaeche(RaggedScene):
    def construct(self):
        # axes, origin and polygon
        achsen = VGroup(Arrow(P((-0.3, 0)), P((8.2, 0)), buff=0, color=LIGHT, stroke_width=3, tip_length=0.2),
                        Arrow(P((0, -0.3)), P((0, 7.2)), buff=0, color=LIGHT, stroke_width=3, tip_length=0.2))
        ursprung = Dot(P((0, 0)), radius=0.08, color=INK)
        lab_o = M("O").next_to(ursprung, DOWN + LEFT, buff=0.08)
        n = len(PUNKTE)
        rand = Polygon(*[P(p) for p in PUNKTE], color=INK, stroke_width=4, fill_opacity=0)
        dots = VGroup(*[Dot(P(p), radius=0.07, color=INK) for p in PUNKTE])
        richtungen = [DOWN, DOWN + RIGHT, UP + RIGHT, UP, LEFT]
        labs = VGroup(*[M(f"P_{i}", MUTED, 0.8).next_to(dots[i], richtungen[i], buff=0.08) for i in range(n)])
        formel = M(r"2A = \sum_i \left(x_i\,y_{i+1} - x_{i+1}\,y_i\right)", INK, 0.8)
        formel.move_to([2.9, 3.0, 0])
        self.play(FadeIn(achsen, ursprung, lab_o), Create(rand), FadeIn(dots, labs), FadeIn(formel), run_time=1.4)
        self.wait(0.6)

        # one signed triangle per edge
        werte = []
        zeilen = VGroup()
        dreiecke = VGroup()
        for i in range(n):
            a, b = PUNKTE[i], PUNKTE[(i + 1) % n]
            w = a[0] * b[1] - b[0] * a[1]
            werte.append(w)
            farbe = SAGE if w > 0 else ROSE
            linie = SAGE_LINE if w > 0 else ROSE_LINE
            dreieck = Polygon(P((0, 0)), P(a), P(b), stroke_width=0, fill_color=farbe, fill_opacity=0.45)
            kante = Line(P(a), P(b), color=linie, stroke_width=8)
            vz = "+" if w > 0 else "-"
            zeile = M(rf"P_{i} \to P_{(i + 1) % n}:\; {vz}{abs(w)}", SAGE_TEXT if w > 0 else ROSE_TEXT, 0.85)
            zeile.move_to([1.2, 1.9 - 0.6 * i, 0], aligned_edge=LEFT)
            self.play(Create(kante), FadeIn(dreieck), FadeIn(zeile), run_time=0.8)
            self.play(FadeOut(kante), run_time=0.3)
            dreiecke.add(dreieck)
            zeilen.add(zeile)
            self.wait(0.5)

        # sum and result
        summe = sum(werte)
        ergebnis = M(rf"2A = {summe} \;\Rightarrow\; A = {summe // 2}", INK, 0.95)
        ergebnis.move_to([1.2, 1.9 - 0.6 * n - 0.2, 0], aligned_edge=LEFT)
        flaeche = Polygon(*[P(p) for p in PUNKTE], stroke_width=0, fill_color=SAGE, fill_opacity=0.7)
        hinweis = VGroup(M(r"\text{Negative Dreiecke heben}", ROSE_TEXT, 0.65),
                         M(r"\text{den Bereich zwischen } O", ROSE_TEXT, 0.65),
                         M(r"\text{und Polygon wieder auf.}", ROSE_TEXT, 0.65))
        hinweis.arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        hinweis.move_to([1.2, -2.6, 0], aligned_edge=LEFT)
        self.play(FadeIn(hinweis), run_time=0.6)
        self.wait(1.5)
        self.play(FadeIn(ergebnis), run_time=0.6)
        self.wait(0.8)
        self.play(FadeOut(dreiecke), FadeIn(flaeche), run_time=1.2)
        self.add(rand, dots)
        self.wait(3)
