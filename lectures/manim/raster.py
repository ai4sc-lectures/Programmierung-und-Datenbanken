"""Manim scenes for 11a_Raster_Simulation.qmdx (Rasterprobleme).

All scenes use the small teaching DGM of the deck (8 x 10 cells, 25 m): river in column 0,
floodplain in columns 1-3, dike in column 4, depression in columns 5-7, slope in columns 8-9.
DGM, water level and all algorithms must stay identical to the {python} cells of the deck;
results (layers, arrows, blocks, temperatures) are computed here, not hard-coded.
Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css), as in graphen.py.

Render, from the lectures/ directory:

    manim/render.sh manim/raster.py Schwellenwert 1200,760 images/11a_Raster_Simulation/manim_schwellenwert.mp4
    manim/render.sh manim/raster.py FloodFill 1200,760 images/11a_Raster_Simulation/manim_floodfill.mp4
    manim/render.sh manim/raster.py Fliessrichtung 1200,760 images/11a_Raster_Simulation/manim_d8.mp4
    manim/render.sh manim/raster.py Waermeleitung 1200,760 images/11a_Raster_Simulation/manim_waerme.mp4
    manim/render.sh manim/raster.py QuadtreeRaster 1200,760 images/11a_Raster_Simulation/manim_quadtree_raster.mp4

Still for PDF/Typst (last frame), e.g.:

    uv run --with manim manim -s -qh --resolution 1200,760 --media_dir <scratch> manim/raster.py FloodFill
"""
import math
from collections import deque

from manim import *
from ai4sc_style.manim_ragged import RaggedScene

config.frame_height = 7.6
config.frame_width = 12
config.background_color = "#F8F7F2"

INK = "#302F2B"
MUTED = "#68665E"
RIM = "#B9B5A6"
SAGE = "#8B9E87"
BLUE = "#91B5CB"
AMBER = "#D6B65E"
ROSE = "#C58E89"
BUBBLE = "#F3F1E8"
LAND_LO = "#EFECE2"
LAND_HI = "#A89C84"
FONT = "Helvetica Neue"

# --- data, identical to the deck -----------------------------------------------------------------------
DGM = [
    [1.0, 2.6, 3.1, 3.6, 6.1, 3.5, 3.2, 3.6, 5.1, 6.8],
    [1.0, 2.5, 3.0, 3.5, 6.2, 3.1, 2.8, 3.3, 5.0, 6.6],
    [1.0, 2.4, 2.9, 3.4, 6.0, 2.8, 2.5, 3.1, 4.8, 6.5],
    [1.0, 2.5, 3.0, 3.6, 6.3, 2.9, 2.6, 3.2, 4.9, 6.7],
    [1.0, 2.7, 3.2, 3.7, 6.1, 3.2, 3.0, 3.4, 5.2, 6.9],
    [1.0, 2.8, 3.3, 3.9, 6.2, 3.6, 3.4, 3.8, 5.4, 7.1],
    [1.0, 3.0, 3.5, 4.2, 6.4, 3.9, 3.7, 4.1, 5.6, 7.3],
    [1.0, 3.2, 3.8, 4.4, 6.5, 4.3, 4.0, 4.4, 5.8, 7.5],
]
ROWS, COLS = len(DGM), len(DGM[0])
WASSERSTAND = 4.0
FLUSS = [(r, 0) for r in range(ROWS)]


def nachbarn(r, c, rows, cols):
    return [(nr, nc) for nr, nc in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
            if 0 <= nr < rows and 0 <= nc < cols]


def bfs_schichten(dgm, start, w):
    """Flood fill layer by layer: list of layers, each a list of cells."""
    gesehen = set(start)
    schicht, schichten = list(start), []
    while schicht:
        schichten.append(schicht)
        naechste = []
        for r, c in schicht:
            for nr, nc in nachbarn(r, c, ROWS, COLS):
                if (nr, nc) not in gesehen and dgm[nr][nc] < w:
                    gesehen.add((nr, nc))
                    naechste.append((nr, nc))
        schicht = naechste
    return schichten


def abfluss(dgm, r, c):
    ziel, steilstes = None, 0
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            nr, nc = r + dr, c + dc
            if (dr, dc) != (0, 0) and 0 <= nr < len(dgm) and 0 <= nc < len(dgm[0]):
                g = (dgm[r][c] - dgm[nr][nc]) / math.sqrt(dr ** 2 + dc ** 2)
                if g > steilstes:
                    ziel, steilstes = (nr, nc), g
    return ziel


def endpunkt(dgm, r, c):
    while abfluss(dgm, r, c) is not None:
        r, c = abfluss(dgm, r, c)
    return (r, c)


def bloecke(maske, r0, r1, c0, c1, tiefe=0, liste=None):
    """Quadtree blocks (r0, r1, c0, c1, depth) of a mask; empty quarters are skipped."""
    if liste is None:
        liste = []
    if r0 >= r1 or c0 >= c1:
        return liste
    erster = maske[r0][c0]
    if all(maske[r][c] == erster for r in range(r0, r1) for c in range(c0, c1)):
        liste.append((r0, r1, c0, c1, tiefe))
        return liste
    rm, cm = (r0 + r1) // 2, (c0 + c1) // 2
    for t in [(r0, rm, c0, cm), (r0, rm, cm, c1), (rm, r1, c0, cm), (rm, r1, cm, c1)]:
        bloecke(maske, *t, tiefe + 1, liste)
    return liste


# --- drawing helpers -----------------------------------------------------------------------------------
def T(text, size=24, color=INK, **kw):
    return Text(text, font=FONT, font_size=size * 2, color=color, **kw).scale(0.5)


def caption(scene, old, title, sub=None, y=3.35):
    g = VGroup(T(title, 24, INK, weight=BOLD))
    if sub:
        g.add(T(sub, 19, MUTED))
    g.arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([-5.7, y, 0], aligned_edge=UL)
    scene.play(*([FadeOut(old)] if old else []), FadeIn(g), run_time=0.5)
    return g


def footer(scene, old, text, color=INK):
    t = T(text, 21, color).move_to([0, -3.35, 0])
    scene.play(*([FadeOut(old)] if old else []), FadeIn(t), run_time=0.4)
    return t


def land_farbe(h):
    return interpolate_color(ManimColor(LAND_LO), ManimColor(LAND_HI), min(max((h - 1.0) / 6.5, 0), 1))


class Gitter:
    """Cells of the teaching DGM with height labels; (r, c) → square."""

    def __init__(self, dgm=DGM, cell=0.56, center=(0, -0.15), werte=True, size=15):
        rows, cols = len(dgm), len(dgm[0])
        x0 = center[0] - cols * cell / 2
        y0 = center[1] + rows * cell / 2
        self.cell = cell
        self.zellen, self.texte = {}, {}
        for r in range(rows):
            for c in range(cols):
                p = np.array([x0 + (c + 0.5) * cell, y0 - (r + 0.5) * cell, 0])
                farbe = BLUE if c == 0 and dgm is DGM else land_farbe(dgm[r][c])
                q = Square(cell, stroke_color=RIM, stroke_width=1.5, fill_color=farbe, fill_opacity=1).move_to(p)
                self.zellen[(r, c)] = q
                if werte:
                    self.texte[(r, c)] = T(f"{dgm[r][c]:.1f}".replace(".", ","), size, MUTED).move_to(p)
        self.x0, self.y0 = x0, y0

    def mitte(self, r, c):
        return self.zellen[(r, c)].get_center()

    def ecke(self, r, c):        # top-left corner of cell (r, c)
        return np.array([self.x0 + c * self.cell, self.y0 - r * self.cell, 0])

    def alle(self):
        return VGroup(*self.zellen.values(), *self.texte.values())


def legende(eintraege, y=-2.75):
    items = VGroup()
    for farbe, text in eintraege:
        items.add(VGroup(Square(0.22, fill_color=farbe, fill_opacity=1, stroke_color=RIM, stroke_width=1),
                         T(text, 16, MUTED)).arrange(RIGHT, buff=0.12))
    return items.arrange(RIGHT, buff=0.5).move_to([0, y, 0])


def spalten_namen(g):
    namen = [(0, 0, "Fluss"), (1, 3, "Vorland"), (4, 4, "Deich"), (5, 7, "Senke"), (8, 9, "Hang")]
    out = VGroup()
    for c0, c1, name in namen:
        x = (g.mitte(0, c0)[0] + g.mitte(0, c1)[0]) / 2
        out.add(T(name, 16, MUTED).move_to([x, g.y0 + 0.22, 0]))
    return out


# --- scenes ----------------------------------------------------------------------------------------------
class Schwellenwert(RaggedScene):
    """Threshold: every cell on its own; the depression behind the dike is marked wet as well."""

    def construct(self):
        g = Gitter()
        self.add(g.alle(), spalten_namen(g))
        cap = caption(self, None, "Schwellenwert: jede Zelle für sich", "nass, wenn Höhe < 4 m")
        foot = None
        nass = 0
        for r in range(ROWS):
            anims = []
            for c in range(COLS):
                if DGM[r][c] < WASSERSTAND:
                    nass += 1
                    anims.append(g.zellen[(r, c)].animate.set_fill(BLUE, 0.9))
            foot = footer(self, foot, f"Zeile {r}: bisher {nass} nasse Zellen")
            self.play(*anims, run_time=0.45)
        foot = footer(self, foot, f"{nass} Zellen unter 4 m")
        self.wait(1)
        senke = [(r, c) for r in range(ROWS) for c in range(5, 8) if DGM[r][c] < WASSERSTAND]
        rahmen = VGroup(*[g.zellen[k].copy().set_fill(opacity=0).set_stroke(ROSE, 5) for k in senke])
        self.play(Create(rahmen), run_time=0.8)
        foot = footer(self, foot, f"Auch {len(senke)} Zellen der Senke hinter dem Deich: Dort kommt das Wasser nicht hin",
                      ROSE)
        self.wait(3)


class FloodFill(RaggedScene):
    """Flood fill from the river, layer by layer (breadth-first search), stopped by the dike."""

    def construct(self):
        g = Gitter()
        self.add(g.alle(), spalten_namen(g))
        cap = caption(self, None, "Flood Fill: Breitensuche vom Fluss aus",
                      "nur Nachbarn unter 4 m, Schicht für Schicht")
        schichten = bfs_schichten(DGM, FLUSS, WASSERSTAND)
        foot, gesamt = None, 0
        for i, schicht in enumerate(schichten):
            gesamt += len(schicht)
            anims = []
            for r, c in schicht:
                anims.append(g.zellen[(r, c)].animate.set_fill(BLUE, max(0.95 - 0.12 * i, 0.35)))
                anims.append(Transform(g.texte[(r, c)], T(str(i), 17, INK, weight=BOLD).move_to(g.mitte(r, c))))
            foot = footer(self, foot, f"Schicht {i}: {len(schicht)} Zellen, insgesamt {gesamt}")
            self.play(*anims, run_time=0.8)
            self.wait(0.6)
        deich = VGroup(*[g.zellen[(r, 4)].copy().set_fill(opacity=0).set_stroke(AMBER, 5) for r in range(ROWS)])
        self.play(Create(deich), run_time=0.8)
        foot = footer(self, foot, f"{gesamt} Zellen: Am Deich stoppt die Ausbreitung, die Senke bleibt trocken")
        self.wait(3)


class Fliessrichtung(RaggedScene):
    """D8: each cell drains to its steepest neighbour; following the arrows gives the catchment of the depression."""

    def construct(self):
        g = Gitter(werte=True, size=13)
        self.add(g.alle(), spalten_namen(g))
        cap = caption(self, None, "Fließrichtung (D8)", "jede Zelle entwässert zum steilsten der 8 Nachbarn")
        pfeile, senken = {}, {}
        for r in range(ROWS):
            for c in range(COLS):
                z = abfluss(DGM, r, c)
                a = g.mitte(r, c)
                if z is None:
                    senken[(r, c)] = Dot(a, radius=0.09, color=INK)
                else:
                    b = g.mitte(*z)
                    e = (b - a) / np.linalg.norm(b - a)
                    pfeile[(r, c)] = Arrow(a - e * 0.08, a + e * 0.42 * np.linalg.norm(b - a) / g.cell * g.cell,
                                           buff=0, color=INK, stroke_width=3, tip_length=0.12,
                                           max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)
        self.play(*[FadeOut(t) for t in g.texte.values()], run_time=0.4)
        for c in range(COLS):
            self.play(*[GrowArrow(pfeile[(r, c)]) for r in range(ROWS) if (r, c) in pfeile],
                      *[FadeIn(senken[(r, c)]) for r in range(ROWS) if (r, c) in senken], run_time=0.35)
        foot = footer(self, None, "Punkte: Senken ohne tieferen Nachbarn (Flusszellen und die Senke)")
        self.wait(1.5)

        start = (7, 9)
        weg = [start]
        while abfluss(DGM, *weg[-1]) is not None:
            weg.append(abfluss(DGM, *weg[-1]))
        cap = caption(self, cap, "Den Pfeilen folgen", "vom Hang bis in die Senke")
        linie = VMobject(stroke_color=AMBER, stroke_width=8).set_points_as_corners([g.mitte(*k) for k in weg])
        self.play(Create(linie), run_time=1.5)
        self.wait(1)

        senke = (2, 6)
        gebiet = [(r, c) for r in range(ROWS) for c in range(COLS) if endpunkt(DGM, r, c) == senke]
        cap = caption(self, cap, "Einzugsgebiet der Senke", "alle Zellen, deren Weg dort endet")
        self.play(*[g.zellen[k].animate.set_fill(SAGE, 0.85) for k in gebiet], FadeOut(linie), run_time=1.0)
        foot = footer(self, foot, f"{len(gebiet)} Zellen = {len(gebiet) * 625:,} m²; 30 mm Regen → "
                                  f"{len(gebiet) * 625 * 0.03:.0f} m³ in die Senke".replace(",", "."))
        self.wait(3)


class Waermeleitung(RaggedScene):
    """Heat conduction in an outer wall corner: every wall cell becomes the mean of its neighbours."""

    def construct(self):
        n, innen, aussen = 20, 20.0, -5.0
        wand = [[(r >= 2 and c >= 2) and (r < 8 or c < 8) for c in range(n)] for r in range(n)]
        T0 = [[innen if (r >= 2 and c >= 2 and not wand[r][c]) else aussen for c in range(n)] for r in range(n)]

        def schritt(t):
            neu = [z.copy() for z in t]
            for r in range(n):
                for c in range(n):
                    if wand[r][c]:
                        nb = nachbarn(r, c, n, n)
                        neu[r][c] = sum(t[a][b] for a, b in nb) / len(nb)
            return neu

        def farbe(t):
            x = (t - aussen) / (innen - aussen)
            if x < 0.5:
                return interpolate_color(ManimColor(BLUE), ManimColor(BUBBLE), x * 2)
            return interpolate_color(ManimColor(BUBBLE), ManimColor(ROSE), (x - 0.5) * 2)

        cell = 0.245
        x0, y0 = -1.4 - n * cell / 2, -0.4 + n * cell / 2
        quads = {}
        for r in range(n):
            for c in range(n):
                q = Square(cell, stroke_width=0, fill_color=farbe(T0[r][c]), fill_opacity=1)
                q.move_to([x0 + (c + 0.5) * cell, y0 - (r + 0.5) * cell, 0])
                quads[(r, c)] = q
        rand = VGroup(*[Square(cell, stroke_color=INK, stroke_width=1.2, fill_opacity=0).move_to(quads[(r, c)])
                        for r in range(n) for c in range(n) if wand[r][c]])
        self.add(*quads.values())
        labels = VGroup(T("außen −5 °C", 16, INK).move_to((quads[(0, 13)].get_center() + quads[(1, 13)].get_center()) / 2),
                        T("Raum 20 °C", 18, INK).move_to(quads[(14, 14)]),
                        T("Wand 30 cm", 16, INK).move_to((quads[(4, 14)].get_center() + quads[(5, 14)].get_center()) / 2))
        self.add(labels)
        cap = caption(self, None, "Simulation: Wärmeleitung in einer Außenecke",
                      "jede Wandzelle wird zum Mittel ihrer Nachbarn")
        self.play(FadeIn(rand), run_time=0.5)
        self.play(FadeOut(rand), run_time=0.5)

        zaehler = T("Schritt 0", 22, INK, weight=BOLD).move_to([3.6, 1.2, 0])
        self.add(zaehler)
        t, k = T0, 0
        for ziel in [1, 2, 5, 10, 20, 40, 80, 150, 300]:
            while k < ziel:
                t = schritt(t)
                k += 1
            neu_z = T(f"Schritt {k}", 22, INK, weight=BOLD).move_to(zaehler)
            self.play(*[quads[(r, c)].animate.set_fill(farbe(t[r][c])) for r in range(n) for c in range(n)
                        if wand[r][c]], Transform(zaehler, neu_z), run_time=0.6)
        ecke, gerade = quads[(7, 7)], quads[(7, 19)]
        m1 = Circle(0.2, color=INK, stroke_width=4).move_to(ecke)
        m2 = Circle(0.2, color=INK, stroke_width=4).move_to(gerade)
        w1 = T(f"Ecke: {t[7][7]:.1f} °C".replace(".", ","), 22, INK).move_to([3.6, 0.2, 0])
        w2 = T(f"gerade Wand: {t[7][19]:.1f} °C".replace(".", ","), 22, INK).next_to(w1, DOWN, buff=0.25)
        self.play(Create(m1), Create(m2), FadeIn(w1), FadeIn(w2), run_time=0.8)
        footer(self, None, "Stationär: Innen ist die Ecke gut 5 K kälter, eine Wärmebrücke")
        self.wait(3)


class QuadtreeRaster(RaggedScene):
    """Quadtree on the flood map: blocks are split only where wet and dry cells mix."""

    def construct(self):
        geflutet = [[False] * COLS for _ in range(ROWS)]
        for schicht in bfs_schichten(DGM, FLUSS, WASSERSTAND):
            for r, c in schicht:
                geflutet[r][c] = True
        g = Gitter(werte=False)
        for (r, c), q in g.zellen.items():
            q.set_fill(BLUE if geflutet[r][c] else LAND_LO, 1)
        self.add(*g.zellen.values())
        cap = caption(self, None, "Quadtree der Überflutungskarte", f"{ROWS * COLS} Zellen, gespeichert als Blöcke")
        liste = bloecke(geflutet, 0, ROWS, 0, COLS)
        foot = None
        for tiefe in range(max(b[4] for b in liste) + 1):
            neu = [b for b in liste if b[4] == tiefe]
            if not neu:              # on this level every block is still mixed and gets split
                continue
            rahmen = []
            for r0, r1, c0, c1, _ in neu:
                a, b = g.ecke(r0, c0), g.ecke(r1, c1)
                rahmen.append(Rectangle(width=b[0] - a[0], height=a[1] - b[1], stroke_color=INK,
                                        stroke_width=4, fill_opacity=0).move_to((a + b) / 2))
            fertig = sum(1 for b in liste if b[4] <= tiefe)
            foot = footer(self, foot, f"Ebene {tiefe}: {len(neu)} Blöcke fertig, insgesamt {fertig}")
            self.play(*[Create(x) for x in rahmen], run_time=0.8)
            self.wait(0.6)
        foot = footer(self, foot, f"{ROWS * COLS} Zellen → {len(liste)} Blöcke: fein nur an der Wasserlinie")
        self.wait(3)
