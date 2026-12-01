"""Manim scenes for 11a_Raster_Simulation.qmdx (Rasterprobleme).

All scenes except QuadtreeRaster use the small teaching DGM of the deck (8 x 10 cells, 25 m): river in column 0,
floodplain in columns 1-3, dike in column 4, depression in columns 5-7, slope in columns 8-9.
DGM, water level and all algorithms must stay identical to the {python} cells of the deck;
results (layers, arrows, blocks, temperatures) are computed here, not hard-coded.
Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css), as in graphen.py.

Render, from the lectures/ directory:

    manim/render.sh manim/raster.py Schwellenwert 1200,760 images/11a_Raster_Simulation/manim_schwellenwert.mp4
    manim/render.sh manim/raster.py FloodFill 1200,760 images/11a_Raster_Simulation/manim_floodfill.mp4
    manim/render.sh manim/raster.py Hangneigung 1200,760 images/11a_Raster_Simulation/manim_hangneigung.mp4
    manim/render.sh manim/raster.py Fliessrichtung 1200,760 images/11a_Raster_Simulation/manim_d8.mp4
    manim/render.sh manim/raster.py Waermeleitung 1200,760 images/11a_Raster_Simulation/manim_waerme.mp4
    manim/render.sh manim/raster.py QuadtreeRaster 1200,760 images/11a_Raster_Simulation/manim_quadtree_raster.mp4  # needs data/11a_Raster_Simulation

Still for PDF/Typst (last frame) Fliessrichtung:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/raster.py Fliessrichtung
    cp <scratchpad>/images/raster/Fliessrichtung_ManimCE_*.png images/11a_Raster_Simulation/manim_d8_last.png

Still for PDF/Typst (last frame) FloodFill:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/raster.py FloodFill
    cp <scratchpad>/images/raster/FloodFill_ManimCE_*.png images/11a_Raster_Simulation/manim_floodfill_last.png

Still for PDF/Typst (last frame) Hangneigung:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/raster.py Hangneigung
    cp <scratchpad>/images/raster/Hangneigung_ManimCE_*.png images/11a_Raster_Simulation/manim_hangneigung_last.png

Still for PDF/Typst (last frame) QuadtreeRaster:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/raster.py QuadtreeRaster
    cp <scratchpad>/images/raster/QuadtreeRaster_ManimCE_*.png images/11a_Raster_Simulation/manim_quadtree_raster_last.png

Still for PDF/Typst (last frame) Schwellenwert:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/raster.py Schwellenwert
    cp <scratchpad>/images/raster/Schwellenwert_ManimCE_*.png images/11a_Raster_Simulation/manim_schwellenwert_last.png

Still for PDF/Typst (last frame) Waermeleitung:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/raster.py Waermeleitung
    cp <scratchpad>/images/raster/Waermeleitung_ManimCE_*.png images/11a_Raster_Simulation/manim_waerme_last.png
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
BLUE_LINE = "#528AAD"
AMBER_LINE = "#A08029"
ROSE_LINE = "#B7726C"
ROSE_TEXT = "#8E524C"
BUBBLE = "#F1EEE4"    # surface-raised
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


def bloecke(dgm, r0, r1, c0, c1, toleranz, tiefe=0, liste=None):
    """Quadtree blocks (r0, r1, c0, c1, depth) of a DGM: a block is done when its heights differ by at most toleranz."""
    if liste is None:
        liste = []
    if r0 >= r1 or c0 >= c1:
        return liste
    werte = [dgm[r][c] for r in range(r0, r1) for c in range(c0, c1)]
    if max(werte) - min(werte) <= toleranz:
        liste.append((r0, r1, c0, c1, tiefe))
        return liste
    rm, cm = (r0 + r1) // 2, (c0 + c1) // 2
    for t in [(r0, rm, c0, cm), (r0, rm, cm, c1), (rm, r1, c0, cm), (rm, r1, cm, c1)]:
        bloecke(dgm, *t, toleranz, tiefe + 1, liste)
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
        cap = caption(self, None, "Schwellenwertverfahren: jede Zelle für sich", "nass, wenn Höhe < 4 m")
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
        rahmen = VGroup(*[g.zellen[k].copy().set_fill(opacity=0).set_stroke(ROSE_LINE, 5) for k in senke])
        self.play(Create(rahmen), run_time=0.8)
        foot = footer(self, foot, f"Auch {len(senke)} Zellen der Senke hinter dem Deich: Dort kommt das Wasser nicht hin",
                      ROSE_TEXT)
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
        deich = VGroup(*[g.zellen[(r, 4)].copy().set_fill(opacity=0).set_stroke(AMBER_LINE, 5) for r in range(ROWS)])
        self.play(Create(deich), run_time=0.8)
        foot = footer(self, foot, f"{gesamt} Zellen: Am Deich stoppt die Ausbreitung, die Senke bleibt trocken")
        self.wait(3)


def neigung_prozent(dgm, r, c, cell_size=25):
    """Slope in % by central differences, 0 on the border (as in the deck)."""
    rows, cols = len(dgm), len(dgm[0])
    if r in (0, rows - 1) or c in (0, cols - 1):
        return 0.0
    dz_dy = (dgm[r + 1][c] - dgm[r - 1][c]) / (2 * cell_size)
    dz_dx = (dgm[r][c + 1] - dgm[r][c - 1]) / (2 * cell_size)
    return math.sqrt(dz_dx ** 2 + dz_dy ** 2) * 100


def de(x, nach=1):
    return f"{x:.{nach}f}".replace(".", ",").replace("-", "−")


class Hangneigung(RaggedScene):
    """Slope by central differences: worked example at the steepest cell and a flat one, then all cells."""

    def construct(self):
        g = Gitter(center=(-2.3, -0.15), size=13)
        self.add(g.alle(), spalten_namen(g))
        cap = caption(self, None, "Hangneigung: Differenzenquotient",
                      "Höhenänderung zu den Nachbarn, geteilt durch den Abstand")
        panel = None
        for (r, c) in [(3, 5), (2, 2)]:
            h = DGM
            mitte = g.zellen[(r, c)].copy().set_fill(opacity=0).set_stroke(INK, 5)
            x_nb = VGroup(*[g.zellen[k].copy().set_fill(opacity=0).set_stroke(ROSE_LINE, 5) for k in [(r, c - 1), (r, c + 1)]])
            y_nb = VGroup(*[g.zellen[k].copy().set_fill(opacity=0).set_stroke(BLUE_LINE, 5) for k in [(r - 1, c), (r + 1, c)]])
            dx = (h[r][c + 1] - h[r][c - 1]) / 50
            dy = (h[r + 1][c] - h[r - 1][c]) / 50
            n = neigung_prozent(h, r, c)
            zeilen = VGroup(
                T(f"Zelle ({r}, {c})", 22, INK, weight=BOLD),
                T(f"dz/dx = ({de(h[r][c + 1])} − {de(h[r][c - 1])}) / 50 m = {de(dx, 3)}", 19, ROSE_TEXT),
                T(f"dz/dy = ({de(h[r + 1][c])} − {de(h[r - 1][c])}) / 50 m = {de(dy, 3)}", 19, MUTED),
                T(f"Neigung = √(dx² + dy²) · 100 = {de(n)} %", 21, INK, weight=BOLD),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([3.4, 0.4, 0])
            alt = [FadeOut(panel)] if panel else []
            self.play(*alt, Create(mitte), run_time=0.6)
            self.play(Create(x_nb), FadeIn(zeilen[0]), FadeIn(zeilen[1]), run_time=0.9)
            self.wait(0.6)
            self.play(Create(y_nb), FadeIn(zeilen[2]), run_time=0.9)
            self.wait(0.6)
            self.play(FadeIn(zeilen[3]), run_time=0.7)
            self.wait(1.5)
            panel = VGroup(zeilen, mitte, x_nb, y_nb)

        cap = caption(self, cap, "Für alle inneren Zellen", "der Rand hat keine Nachbarn auf beiden Seiten: 0")
        self.play(FadeOut(panel), run_time=0.4)
        werte = {(r, c): neigung_prozent(DGM, r, c) for r in range(ROWS) for c in range(COLS)}
        hoechst = max(werte.values())
        for c in range(COLS):
            anims = []
            for r in range(ROWS):
                v = werte[(r, c)]
                farbe = interpolate_color(ManimColor(BUBBLE), ManimColor(ROSE), v / hoechst)
                anims.append(g.zellen[(r, c)].animate.set_fill(farbe, 1))
                anims.append(Transform(g.texte[(r, c)], T(de(v), 13, INK).move_to(g.mitte(r, c))))
            self.play(*anims, run_time=0.3)
        steil = max(werte, key=werte.get)
        ring = g.zellen[steil].copy().set_fill(opacity=0).set_stroke(INK, 6)
        self.play(Create(ring), run_time=0.6)
        legende_t = T("Neigung in %", 18, MUTED).move_to([3.4, 0.6, 0])
        self.play(FadeIn(legende_t), run_time=0.3)
        footer(self, None, f"Am steilsten direkt neben dem Deich: {de(hoechst)} %")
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
        foot = footer(self, None, "Punkte: Tiefpunkte ohne tieferen Nachbarn (Flusszellen und die Senke)")
        self.wait(1.5)

        start = (7, 9)
        weg = [start]
        while abfluss(DGM, *weg[-1]) is not None:
            weg.append(abfluss(DGM, *weg[-1]))
        cap = caption(self, cap, "Den Pfeilen folgen", "vom Hang bis in die Senke")
        linie = VMobject(stroke_color=AMBER_LINE, stroke_width=8).set_points_as_corners([g.mitte(*k) for k in weg])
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

        KALT, WARM = "#5E8DB3", "#B5625B"     # deeper ends of BLUE / ROSE, so the gradient reads clearly

        def farbe(t):
            x = min(max((t - aussen) / (innen - aussen), 0), 1)
            if x < 0.5:
                return interpolate_color(ManimColor(KALT), ManimColor(BUBBLE), x * 2)
            return interpolate_color(ManimColor(BUBBLE), ManimColor(WARM), (x - 0.5) * 2)

        cell = 0.245
        x0, y0 = -2.2 - n * cell / 2, -0.4 + n * cell / 2
        quads = {}
        for r in range(n):
            for c in range(n):
                q = Square(cell, stroke_width=0, fill_color=farbe(T0[r][c]), fill_opacity=1)
                q.move_to([x0 + (c + 0.5) * cell, y0 - (r + 0.5) * cell, 0])
                quads[(r, c)] = q

        def pkt(r, c):            # grid corner (r, c) in scene coordinates
            return np.array([x0 + c * cell, y0 - r * cell, 0])

        # L-shaped wall: rows 2-7 across, columns 2-7 down; stays visible the whole time
        wand_umriss = Polygon(pkt(2, 2), pkt(2, n), pkt(8, n), pkt(8, 8), pkt(n, 8), pkt(n, 2),
                              stroke_color=INK, stroke_width=4, fill_opacity=0)
        labels = VGroup(
            T("außen −5 °C", 16, BUBBLE, weight=BOLD).move_to((pkt(0, 12) + pkt(2, 14)) / 2),
            T("Wand", 18, INK, weight=BOLD).move_to((pkt(2, 13) + pkt(8, 15)) / 2),
            T("Raum 20 °C", 18, BUBBLE, weight=BOLD).move_to((pkt(10, 10) + pkt(n, n)) / 2),
        )
        # floor plan of a room, then zoom into the outer corner that the grid covers
        m = 0.75                                   # scene units per metre
        innen_b, innen_h, dicke = 5.0, 3.5, 0.3
        mitte = np.array([-1.2, -0.45, 0])
        aussen_b, aussen_h = (innen_b + 2 * dicke) * m, (innen_h + 2 * dicke) * m
        ecke = mitte + np.array([-aussen_b / 2, aussen_h / 2, 0])      # outer corner, top left
        luft = Rectangle(width=aussen_b + 1.4, height=aussen_h + 1.2, stroke_width=0,
                         fill_color=KALT, fill_opacity=0.55).move_to(mitte)
        mauer = Rectangle(width=aussen_b, height=aussen_h, stroke_width=0, fill_color=RIM,
                          fill_opacity=1).move_to(mitte)
        raum = Rectangle(width=innen_b * m, height=innen_h * m, stroke_width=0, fill_color=WARM,
                         fill_opacity=0.75).move_to(mitte)
        plan_text = VGroup(T("Raum 20 °C", 20, BUBBLE, weight=BOLD).move_to(mitte),
                           T("außen −5 °C", 18, INK).next_to(mauer, UP, buff=0.12),
                           T("Außenwand 30 cm", 16, INK).next_to(mauer, DOWN, buff=0.1))
        ausschnitt = Square(1.0 * m, stroke_color=INK, stroke_width=4, fill_opacity=0)
        ausschnitt.move_to(ecke + np.array([-0.1 * m + 0.5 * m, 0.1 * m - 0.5 * m, 0]))
        plan = VGroup(luft, mauer, raum, ausschnitt)

        cap = caption(self, None, "Grundriss: ein Raum mit Außenwänden", "innen 20 °C, außen −5 °C")
        self.play(FadeIn(VGroup(luft, mauer, raum, plan_text)), run_time=1.0)
        self.wait(1.2)
        cap = caption(self, cap, "Ausschnitt: eine Außenecke", "1 m × 1 m, Raster aus Zellen à 5 cm")
        self.play(Create(ausschnitt), run_time=0.8)
        self.wait(0.8)
        a = ausschnitt.get_corner(UL)
        k = n * cell / (1.0 * m)
        self.play(FadeOut(plan_text), run_time=0.3)
        self.add_foreground_mobjects(cap)
        self.play(plan.animate.scale(k, about_point=a).shift(pkt(0, 0) - a), run_time=2.0)
        for (r, c), q in quads.items():            # wall first in the plan's grey, so the cut is seamless
            if wand[r][c]:
                q.set_fill(RIM)
        self.play(FadeIn(VGroup(*quads.values())), FadeOut(plan), run_time=0.8)
        self.remove_foreground_mobjects(cap)
        cap = caption(self, cap, "Raster: Zellen à 5 cm", "Luft fest: außen −5 °C, Raum 20 °C")
        self.play(Create(wand_umriss), FadeIn(labels), run_time=1.0)
        self.wait(0.8)
        cap = caption(self, cap, "Simulation: Wärmeleitung in der Ecke",
                      "Start: Wand so kalt wie außen; dann wird jede Wandzelle zum Mittel ihrer Nachbarn")
        self.play(*[q.animate.set_fill(farbe(aussen)) for (r, c), q in quads.items() if wand[r][c]], run_time=0.8)
        self.bring_to_front(wand_umriss, labels)

        # colour scale
        skala = VGroup()
        stufen = 25
        for i in range(stufen):
            t_i = aussen + (innen - aussen) * i / (stufen - 1)
            skala.add(Rectangle(width=0.3, height=4.0 / stufen, stroke_width=0, fill_color=farbe(t_i),
                                fill_opacity=1).move_to([0.9, -2.3 + (i + 0.5) * 4.0 / stufen, 0]))
        striche = VGroup(*[T(f"{v} °C".replace("-", "−"), 15, MUTED).move_to([1.55, -2.3 + 4.0 * (v - aussen) / (innen - aussen), 0])
                           for v in (-5, 0, 5, 10, 15, 20)])
        self.play(FadeIn(skala), FadeIn(striche), run_time=0.5)

        zaehler = T("Schritt 0", 22, INK, weight=BOLD).move_to([3.9, 1.2, 0])
        self.add(zaehler)
        t, k = T0, 0
        for ziel in [1, 2, 5, 10, 20, 40, 80, 150, 300]:
            while k < ziel:
                t = schritt(t)
                k += 1
            neu_z = T(f"Schritt {k}", 22, INK, weight=BOLD).move_to(zaehler)
            self.play(*[quads[(r, c)].animate.set_fill(farbe(t[r][c])) for r in range(n) for c in range(n)
                        if wand[r][c]], Transform(zaehler, neu_z), run_time=0.6)
            self.bring_to_front(wand_umriss, labels)
        ecke, gerade = quads[(7, 7)], quads[(7, 19)]
        m1 = Circle(0.2, color=INK, stroke_width=4).move_to(ecke)
        m2 = Circle(0.2, color=INK, stroke_width=4).move_to(gerade)
        w1 = T(f"Ecke: {t[7][7]:.1f} °C".replace(".", ","), 22, INK).move_to([3.9, 0.2, 0])
        w2 = T(f"gerade Wand: {t[7][19]:.1f} °C".replace(".", ","), 22, INK).next_to(w1, DOWN, buff=0.25)
        self.play(Create(m1), Create(m2), FadeIn(w1), FadeIn(w2), run_time=0.8)
        footer(self, None, "Stationär: Innen ist die Ecke gut 5 K kälter, eine Wärmebrücke")
        self.wait(3)


class QuadtreeRaster(RaggedScene):
    """Quadtree on the Warnow DGM of the deck (32 x 32 cells of 20 m at the south bank, deck: ufer):
    blocks are split only where heights differ by more than 1 m, so fine on the slope, coarse on the water."""

    def construct(self):
        import json
        with open("data/11a_Raster_Simulation/warnow_dgm20.json") as f:
            warnow = json.load(f)
        kueste = [zeile[112:144] for zeile in warnow[106:138]]
        n = len(kueste)
        zelle = 0.17
        x0, y0 = -n * zelle / 2 - 0.6, n * zelle / 2 - 0.25

        def farbe(h):
            if h <= 0.3:
                return ManimColor(BLUE)
            return interpolate_color(ManimColor(LAND_LO), ManimColor(LAND_HI), min(max(h / 15, 0), 1))

        def rechteck(r0, r1, c0, c1, **kw):
            return Rectangle(width=(c1 - c0) * zelle, height=(r1 - r0) * zelle, **kw).move_to(
                [x0 + (c0 + c1) / 2 * zelle, y0 - (r0 + r1) / 2 * zelle, 0])

        zellen = VGroup(*[rechteck(r, r + 1, c, c + 1, stroke_width=0, fill_color=farbe(kueste[r][c]), fill_opacity=1)
                          for r in range(n) for c in range(n)])
        self.add(zellen)
        rand = rechteck(0, n, 0, n, stroke_color=INK, stroke_width=4, fill_opacity=0)
        self.add(rand)
        xr = x0 + n * zelle + 0.35
        self.add(T("Warnow", 18, MUTED).move_to([xr, y0 - 5 * zelle, 0], aligned_edge=LEFT),
                 T("Ufer", 18, MUTED).move_to([xr, y0 - 9 * zelle, 0], aligned_edge=LEFT),
                 T("Hang", 18, MUTED).move_to([xr, y0 - 24 * zelle, 0], aligned_edge=LEFT))
        cap = caption(self, None, "Quadtree an der Warnow",
                      f"{n} × {n} Zellen à 20 m, ein Block hat höchstens 1 m Höhenunterschied")
        self.add_foreground_mobjects(cap)
        liste = bloecke(kueste, 0, n, 0, n, 1.0)
        foot = None
        for tiefe in range(max(b[4] for b in liste) + 1):
            neu = [b for b in liste if b[4] == tiefe]
            if not neu:              # on this level every block is still too uneven and gets split
                continue
            flaechen = []
            for r0, r1, c0, c1, _ in neu:
                werte = [kueste[r][c] for r in range(r0, r1) for c in range(c0, c1)]
                flaechen.append(rechteck(r0, r1, c0, c1, stroke_color=INK, stroke_width=1.5,
                                         fill_color=farbe(sum(werte) / len(werte)), fill_opacity=1))
            fertig = sum(1 for b in liste if b[4] <= tiefe)
            foot = footer(self, foot, f"Ebene {tiefe}: {len(neu)} Blöcke fertig, insgesamt {fertig}")
            self.play(*[FadeIn(x) for x in flaechen], run_time=0.8)
            self.wait(0.6)
        self.bring_to_front(rand)
        foot = footer(self, foot, f"{n * n:,} Zellen".replace(",", " ") + f" → {len(liste)} Blöcke: fein am Hang, grob auf dem Wasser")
        self.wait(3)
