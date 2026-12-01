"""Manim scene for the slide "Orientierung: links, rechts oder auf der Linie" (10b_Geometrieprobleme.qmdx).

The line a -> b has the direction u = b - a. Rotating u by 90 degrees to the left gives the
normal n. The point c is described by v = c - a. The sign of the dot product n . v tells the
side: positive = left (where n points), negative = right, zero = on the line.

Example values: a = (1, 1), b = (5, 2), so u = (4, 1) and n = (-1, 4).
c = (2, 4) gives n . v = 11 (left), c = (4, 0) gives n . v = -7 (right).
Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css).
Needs LaTeX (latex, dvisvgm) for MathTex.

Render, from the lectures/ directory:

    manim/render.sh manim/orientierung_normale.py OrientierungNormale 1200,760 images/10b_Geometrieprobleme/manim_orientierung_normale.mp4

Still for PDF/Typst (last frame):

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/orientierung_normale.py OrientierungNormale
    cp <scratchpad>/images/orientierung_normale/OrientierungNormale_ManimCE_*.png images/10b_Geometrieprobleme/manim_orientierung_normale_last.png
"""
from manim import *
from ai4sc_style.manim_ragged import RaggedScene

config.frame_height = 7.6
config.frame_width = 12
config.background_color = "#F8F7F2"

INK = "#302F2B"
MUTED = "#68665E"
SAGE = "#8B9E87"
VIOLET = "#A398BC"
BLUE = "#91B5CB"
AMBER = "#D6B65E"
ROSE = "#C58E89"
VIOLET_LINE = "#8B7DAA"   # line tones: arrows
BLUE_LINE = "#528AAD"
AMBER_LINE = "#A08029"
SAGE_TEXT = "#52664D"     # text tones: labels and result formula
VIOLET_TEXT = "#726297"
BLUE_TEXT = "#42708C"
AMBER_TEXT = "#7F6310"
ROSE_TEXT = "#8E524C"

A, B = (1.0, 1.0), (5.0, 2.0)
U = (B[0] - A[0], B[1] - A[1])            # (4, 1)
N = (-U[1], U[0])                         # (-1, 4)
C_LINKS, C_RECHTS = (2.0, 4.0), (4.0, 0.0)

X0, Y0, S = -5.2, -3.3, 1.05              # world -> frame


def P(x, y):
    return np.array([X0 + x * S, Y0 + y * S, 0.0])


def M(tex, color=INK, size=1.0):
    return MathTex(tex, color=color).scale(size)


def pfeil(p, q, color):
    return Arrow(P(*p), P(*q), buff=0, color=color, stroke_width=7, tip_length=0.25,
                 max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)


def nv(c):
    return N[0] * (c[0] - A[0]) + N[1] * (c[1] - A[1])


class OrientierungNormale(RaggedScene):
    def construct(self):
        # line a -> b with direction u
        gerade = DashedLine(P(A[0] - 1.1 * U[0], A[1] - 1.1 * U[1]), P(A[0] + 1.45 * U[0], A[1] + 1.45 * U[1]),
                            color=MUTED, stroke_width=2)
        u_pfeil = pfeil(A, B, BLUE_LINE)
        punkte = VGroup(Dot(P(*A), radius=0.08, color=INK), Dot(P(*B), radius=0.08, color=INK))
        lab_a = M("a").next_to(punkte[0], DOWN + LEFT, buff=0.1)
        lab_b = M("b").next_to(punkte[1], DOWN + RIGHT, buff=0.1)
        lab_u = M(r"\vec u", BLUE_TEXT).move_to(P(3.2, 1.15))
        self.play(Create(gerade), GrowArrow(u_pfeil), FadeIn(punkte, lab_a, lab_b, lab_u), run_time=1.2)
        self.wait(0.5)

        # normal: rotate u by 90 degrees to the left
        kopie = u_pfeil.copy().set_color(VIOLET_LINE)
        self.add(kopie)
        self.play(Rotate(kopie, angle=PI / 2, about_point=P(*A)), run_time=1.4)
        n_pfeil = pfeil(A, (A[0] + N[0], A[1] + N[1]), VIOLET_LINE)
        self.remove(kopie)
        self.add(n_pfeil)
        winkel = RightAngle(Line(P(*A), P(*B)), Line(P(*A), P(A[0] + N[0], A[1] + N[1])),
                            length=0.3, color=MUTED, stroke_width=2)
        lab_n = M(r"\vec n", VIOLET_TEXT).move_to(P(-0.4, 4.6))
        hinweis = M(r"\vec n = \vec u \text{ um } 90^\circ \text{ nach links gedreht}", VIOLET_TEXT, 0.8)
        hinweis.move_to([2.9, 2.6, 0])
        self.play(Create(winkel), FadeIn(lab_n), FadeIn(hinweis), run_time=0.8)
        self.wait(0.8)

        # point c, vector v, sign of n . v
        cx, cy = ValueTracker(C_LINKS[0]), ValueTracker(C_LINKS[1])

        def c():
            return (cx.get_value(), cy.get_value())

        dot_c = always_redraw(lambda: Dot(P(*c()), radius=0.09, color=INK))
        lab_c = always_redraw(lambda: M("c").next_to(Dot(P(*c())), RIGHT, buff=0.1))
        v_pfeil = always_redraw(lambda: pfeil(A, c(), AMBER_LINE))
        lab_v = always_redraw(lambda: M(r"\vec v", AMBER_TEXT, 0.9).move_to(
            (P(*A) + P(*c())) / 2 + np.array([0.3, -0.05, 0])))

        def wert():
            d = round(nv(c()))
            if d > 0:
                tex, farbe = rf"\vec n \cdot \vec v = {d} > 0 \;\Rightarrow\; \text{{links}}", SAGE_TEXT
            elif d < 0:
                tex, farbe = rf"\vec n \cdot \vec v = {d} < 0 \;\Rightarrow\; \text{{rechts}}", ROSE_TEXT
            else:
                tex, farbe = r"\vec n \cdot \vec v = 0 \;\Rightarrow\; \text{auf der Linie}", MUTED
            return M(tex, farbe, 0.95).move_to([2.9, 1.6, 0])

        wert_txt = always_redraw(wert)
        v_start = pfeil(A, C_LINKS, AMBER_LINE)
        self.play(FadeIn(dot_c), FadeIn(lab_c), GrowArrow(v_start), run_time=0.8)
        self.remove(v_start)
        self.add(v_pfeil, lab_v)
        self.play(FadeIn(wert_txt), run_time=0.6)
        self.wait(1.5)

        self.play(cx.animate.set_value(C_RECHTS[0]), cy.animate.set_value(C_RECHTS[1]), run_time=3, rate_func=smooth)
        self.wait(1.5)
        self.play(cx.animate.set_value(C_LINKS[0]), cy.animate.set_value(C_LINKS[1]), run_time=2.4, rate_func=smooth)
        self.wait(3)
