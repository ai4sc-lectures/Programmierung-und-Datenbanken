"""Manim scene for the slide "Grenze vereinfachen: Douglas-Peucker" (10b_Geometrieprobleme.qmdx).

A boundary line with 9 points P0 … P8 (metres) is simplified with tolerance 5 m. Every recursive
call draws the chord from its first to its last point with the tolerance band, measures the
distance of every intermediate point to the chord and marks the largest one. Larger than the
tolerance: the point is kept and both halves are simplified recursively. Otherwise all
intermediate points are dropped and the chord becomes part of the result.

Trace (same numbers as the scene):
    P0..P8: max 40.5 m at P3 -> keep
      P0..P3: max 4.3 m at P2 -> drop
      P3..P8: max 43.9 m at P6 -> keep
        P3..P6: max 1.0 m -> drop
        P6..P8: max 2.0 m -> drop
    result P0, P3, P6, P8
Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css).

Render, from the lectures/ directory:

    manim/render.sh manim/douglas_peucker.py DouglasPeucker 1200,760 images/10b_Geometrieprobleme/manim_douglas_peucker.mp4

Still for PDF/Typst (last frame):

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/douglas_peucker.py DouglasPeucker
    cp <scratchpad>/images/douglas_peucker/DouglasPeucker_ManimCE_*.png images/10b_Geometrieprobleme/manim_douglas_peucker_last.png
"""
import math

from manim import *
from ai4sc_style.manim_ragged import RaggedScene

config.frame_height = 7.6
config.frame_width = 12
config.background_color = "#F8F7F2"

INK = "#302F2B"
MUTED = "#68665E"
LIGHT = "#C9C5B8"
AMBER = "#D6B65E"
ROSE = "#C58E89"
AMBER_LINE = "#A08029"   # line tone: chord
ROSE_LINE = "#B7726C"    # line tone: max distance, kept points, result line
ROSE_TEXT = "#8E524C"    # text tone: status line
FONT = "Helvetica Neue"

PUNKTE = [(0, 0), (50, 4), (100, -3), (150, 2), (200, 40), (250, 82), (300, 120), (350, 121), (400, 118)]
TOL = 5

X0, Y0, S = -5.4, -2.6, 0.027          # metres -> frame


def P(p):
    return np.array([X0 + p[0] * S, Y0 + p[1] * S, 0.0])


def T(text, size=24, color=INK, **kw):
    return Text(text, font=FONT, font_size=size * 2, color=color, **kw).scale(0.5)


def fuss(p, a, b):
    abx, aby = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * abx + (p[1] - a[1]) * aby) / (abx ** 2 + aby ** 2)
    t = max(0, min(1, t))
    return (a[0] + t * abx, a[1] + t * aby)


class DouglasPeucker(RaggedScene):
    def construct(self):
        titel = T("Douglas-Peucker, Toleranz 5 m", 26, INK, weight=BOLD).to_edge(UP, buff=0.35)
        linie = VMobject(color=MUTED, stroke_width=4).set_points_as_corners([P(p) for p in PUNKTE])
        dots = [Dot(P(p), radius=0.07, color=INK) for p in PUNKTE]
        labs = [T(f"P{i}", 17, MUTED).next_to(dots[i], DOWN if i in (0, 2, 8) else UP, buff=0.12)
                for i in range(len(PUNKTE))]
        self.play(FadeIn(titel), Create(linie), *[FadeIn(d) for d in dots], *[FadeIn(l) for l in labs],
                  run_time=1.4)
        self.wait(0.5)

        ergebnis = VGroup()
        status = None

        def zeige_status(*zeilen, farbe=INK):
            nonlocal status
            g = VGroup(*[T(z, 21, farbe if k == len(zeilen) - 1 else INK) for k, z in enumerate(zeilen)])
            g.arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([-5.4, 2.55, 0], aligned_edge=UL)
            anims = [FadeOut(status)] if status is not None else []
            self.play(*anims, FadeIn(g), run_time=0.45)
            status = g

        def dp(i, j):
            a, b = PUNKTE[i], PUNKTE[j]
            # chord and tolerance band
            ux, uy = b[0] - a[0], b[1] - a[1]
            L = math.hypot(ux, uy)
            nx, ny = -uy / L * TOL, ux / L * TOL
            band = Polygon(P((a[0] + nx, a[1] + ny)), P((b[0] + nx, b[1] + ny)),
                           P((b[0] - nx, b[1] - ny)), P((a[0] - nx, a[1] - ny)),
                           stroke_width=0, fill_color=AMBER, fill_opacity=0.25)
            sehne = DashedLine(P(a), P(b), color=AMBER_LINE, stroke_width=4, dash_length=0.12)
            if j - i < 2:
                return [i, j]
            zeige_status(f"douglas_peucker(P{i} … P{j})", "Sehne vom ersten zum letzten Punkt")
            self.play(Create(sehne), FadeIn(band), run_time=0.7)

            abst = [(math.dist(PUNKTE[k], fuss(PUNKTE[k], a, b)), k) for k in range(i + 1, j)]
            lote = VGroup(*[Line(P(PUNKTE[k]), P(fuss(PUNKTE[k], a, b)), color=MUTED, stroke_width=2)
                            for _, k in abst])
            self.play(Create(lote), run_time=0.6)
            d_max, k_max = max(abst)
            idx = [k for _, k in abst].index(k_max)
            max_lot = Line(P(PUNKTE[k_max]), P(fuss(PUNKTE[k_max], a, b)), color=ROSE_LINE, stroke_width=6)
            wert = f"{d_max:.1f}".replace(".", ",")
            if d_max > TOL:
                zeige_status(f"douglas_peucker(P{i} … P{j})",
                             f"größter Abstand: {wert} m bei P{k_max} > 5 m → P{k_max} behalten", farbe=ROSE_TEXT)
                self.play(Transform(lote[idx], max_lot), dots[k_max].animate.set_color(ROSE_LINE).scale(1.5),
                          run_time=0.6)
                self.wait(0.8)
                self.play(FadeOut(sehne), FadeOut(band), FadeOut(lote), run_time=0.4)
                links = dp(i, k_max)
                rechts = dp(k_max, j)
                return links[:-1] + rechts
            zeige_status(f"douglas_peucker(P{i} … P{j})",
                         f"größter Abstand: {wert} m ≤ 5 m → Zwischenpunkte weglassen", farbe=MUTED)
            self.play(Transform(lote[idx], max_lot.set_color(MUTED)), run_time=0.5)
            self.wait(0.6)
            weg = [dots[k] for k in range(i + 1, j)] + [labs[k] for k in range(i + 1, j)]
            stueck = Line(P(a), P(b), color=ROSE_LINE,stroke_width=6)
            ergebnis.add(stueck)
            self.play(FadeOut(sehne), FadeOut(band), FadeOut(lote),
                      *[m.animate.set_opacity(0.25) for m in weg], Create(stueck), run_time=0.7)
            return [i, j]

        res = dp(0, len(PUNKTE) - 1)
        zeige_status("Ergebnis: " + ", ".join(f"P{k}" for k in res),
                     f"{len(PUNKTE)} → {len(res)} Punkte, Abweichung höchstens 5 m", farbe=ROSE_TEXT)
        self.wait(3)
