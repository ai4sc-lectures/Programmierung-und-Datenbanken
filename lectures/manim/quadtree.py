"""Manim scene for the slide "Quadtree – rekursive Raumaufteilung" (11a_Raster_Simulation.qmdx; moved from 09a_Rekursion).

A square area with 14 sensor points is split recursively into four quadrants until a quadrant
holds at most one point (base case) or the depth limit 4 is reached. Next to the area a call
stack grows with every recursive call q(tiefe, n) and shrinks on every return, in the cell look
of the CallStack scene in stack_heap.py. Points and split rule are the same as in the
quadtree code of the deck (upper-left, upper-right, lower-left, lower-right).
Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css).

Render, from the lectures/ directory:

    manim/render.sh manim/quadtree.py Quadtree 1200,760 images/11a_Raster_Simulation/manim_quadtree.mp4

Still for PDF/Typst (last frame):

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/quadtree.py Quadtree
    cp <scratchpad>/images/quadtree/Quadtree_ManimCE_*.png images/11a_Raster_Simulation/manim_quadtree_last.png
"""
from manim import *
from ai4sc_style.manim_ragged import RaggedScene

config.frame_height = 7.6
config.frame_width = 12
config.background_color = "#F8F7F2"

INK = "#302F2B"
MUTED = "#68665E"
RIM = "#B9B5A6"
OTHER = "#DAD7CB"
BLUE = "#91B5CB"
GREEN = "#8B9E87"
YELLOW = "#D6B65E"
YELLOW_LINE = "#A08029"   # line tone: cursor and stack-pointer frames
BUBBLE = "#F1EEE4"    # surface-raised
FONT = "Helvetica Neue"
MONO = "Menlo"

PUNKTE = [(1.0, 7.0), (1.5, 5.2), (3.2, 6.6), (2.6, 7.4), (5.4, 6.1), (6.8, 7.2), (6.3, 5.4),
          (1.2, 1.3), (5.2, 2.8), (6.6, 3.5), (7.4, 1.0), (5.7, 1.4), (6.2, 0.6), (3.0, 3.1)]
MAX_TIEFE = 4

# area: world coordinates 0..8 mapped to a 6 x 6 square on the left
X0, Y0, S = -5.7, -3.3, 0.75


def T(text, size=24, color=INK, font=FONT, **kw):
    return Text(text, font=font, font_size=size * 2, color=color, **kw).scale(0.5)


def P(x, y):
    return [X0 + x * S, Y0 + y * S, 0]


def teile(grenzen, punkte):
    """Same split as quadtree() in the deck: upper-left, upper-right, lower-left, lower-right."""
    xmin, ymin, xmax, ymax = grenzen
    mx, my = (xmin + xmax) / 2, (ymin + ymax) / 2
    return [
        ((xmin, my, mx, ymax), [p for p in punkte if p[0] < mx and p[1] >= my]),
        ((mx, my, xmax, ymax), [p for p in punkte if p[0] >= mx and p[1] >= my]),
        ((xmin, ymin, mx, my), [p for p in punkte if p[0] < mx and p[1] < my]),
        ((mx, ymin, xmax, my), [p for p in punkte if p[0] >= mx and p[1] < my]),
    ]


class Quadtree(RaggedScene):
    def construct(self):
        # area with sensor points
        area = Polygon(P(0, 0), P(8, 0), P(8, 8), P(0, 8), color=RIM, stroke_width=2,
                       fill_color=BUBBLE, fill_opacity=1)
        dots = VGroup(*[Dot(P(x, y), radius=0.075, color=INK) for x, y in PUNKTE])
        title = T("Quadtree: Gebiet rekursiv aufteilen", 24, INK, weight=BOLD).move_to([0, 3.5, 0])

        # call stack on the right
        cw, ch, cells_n = 3.6, 0.55, 6
        sx, sy = 3.75, -3.3                       # centre x, bottom edge
        cells = [Rectangle(width=cw, height=ch, color=RIM, stroke_width=1.5, fill_color=BUBBLE,
                           fill_opacity=1).move_to([sx, sy + ch * (i + 0.5), 0]) for i in range(cells_n)]
        stack_lab = T("Call Stack", 24, INK, weight=BOLD).move_to([sx - cw / 2, sy + ch * cells_n + 0.35, 0],
                                                                   aligned_edge=LEFT)
        sig = T("q(tiefe, n), n = Punkte im Gebiet", 17, MUTED).move_to(
            [sx - cw / 2, sy + ch * cells_n + 0.3, 0], aligned_edge=LEFT)
        stack_lab.shift(UP * 0.4)
        self.play(FadeIn(area), FadeIn(dots), FadeIn(title), *[FadeIn(c) for c in cells],
                  FadeIn(stack_lab), FadeIn(sig), run_time=1.2)

        sp = Rectangle(width=cw, height=ch, color=YELLOW_LINE, stroke_width=5).move_to(cells[0])
        self.add(sp)

        cap = None

        def caption(head, *lines):
            nonlocal cap
            g = VGroup(T(head, 21, INK, weight=BOLD), *[T(l, 18, MUTED) for l in lines])
            g.arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([1.85, 2.75, 0], aligned_edge=UL)
            self.play(*([FadeOut(cap)] if cap else []), FadeIn(g), run_time=0.4)
            cap = g

        texts = {}
        state = {"k": 0, "leaves": 0, "shown_base": False, "shown_rec": False}
        cursor = Polygon(P(0, 0), P(8, 0), P(8, 8), P(0, 8), color=YELLOW_LINE, stroke_width=6, fill_opacity=0)

        def rect_of(g):
            xmin, ymin, xmax, ymax = g
            return Polygon(P(xmin, ymin), P(xmax, ymin), P(xmax, ymax), P(xmin, ymax))

        def speed():
            return max(0.7 * (0.9 ** state["k"]), 0.14)

        def push(tiefe, n, grenzen):
            t = speed()
            cell = cells[tiefe]
            txt = T(f"q(tiefe={tiefe}, n={n})", 18, INK, font=MONO).move_to(cell)
            texts[tiefe] = txt
            shade = 0.8 if tiefe % 2 == 0 else 0.5
            target = rect_of(grenzen).set_stroke(YELLOW_LINE, 6).set_fill(opacity=0)
            anims = [cell.animate.set_fill(BLUE, opacity=shade), FadeIn(txt),
                     sp.animate.move_to(cells[tiefe + 1]), Transform(cursor, target)]
            if state["k"] == 0:
                anims[-1] = Create(cursor)
            self.play(*anims, run_time=t)
            state["k"] += 1

        def pop(tiefe):
            t = speed()
            self.play(cells[tiefe].animate.set_fill(BUBBLE, opacity=1), FadeOut(texts.pop(tiefe)),
                      sp.animate.move_to(cells[tiefe]), run_time=t * 0.8)

        def q(grenzen, punkte, tiefe=0):
            push(tiefe, len(punkte), grenzen)
            if tiefe >= MAX_TIEFE or len(punkte) <= 1:          # base case
                if not state["shown_base"]:
                    caption("Basisfall", "höchstens 1 Punkt im Gebiet:", "Ergebnis direkt, kein Aufruf")
                    state["shown_base"] = True
                leaf = rect_of(grenzen).set_stroke(width=0).set_fill(GREEN if punkte else OTHER,
                                                                      opacity=0.55 if punkte else 0.6)
                self.bring_to_back(leaf)
                self.bring_to_back(area)
                self.play(FadeIn(leaf), run_time=speed() * 0.6)
                state["leaves"] += 1
            else:                                                # recursive case
                if not state["shown_rec"]:
                    caption("Rekursiver Fall", "mehr als 1 Punkt:", "in 4 Quadranten teilen,", "jeden Quadranten mit q()")
                    state["shown_rec"] = True
                xmin, ymin, xmax, ymax = grenzen
                mx, my = (xmin + xmax) / 2, (ymin + ymax) / 2
                cross = VGroup(Line(P(mx, ymin), P(mx, ymax), color=INK, stroke_width=2.5),
                               Line(P(xmin, my), P(xmax, my), color=INK, stroke_width=2.5))
                self.play(Create(cross), run_time=speed())
                for g, p in teile(grenzen, punkte):
                    q(g, p, tiefe + 1)
                self.play(Transform(cursor, rect_of(grenzen).set_stroke(YELLOW_LINE, 6).set_fill(opacity=0)),
                          run_time=speed() * 0.5)
            pop(tiefe)

        self.wait(0.5)
        q((0, 0, 8, 8), PUNKTE)
        self.play(FadeOut(cursor), run_time=0.4)
        self.bring_to_front(dots)
        caption("Stack wieder leer", f"Ergebnis: {state['leaves']} Teilgebiete,", "maximale Tiefe 3")
        self.wait(3)
