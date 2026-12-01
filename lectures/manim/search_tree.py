"""Manim scenes for the search-tree slides in 09b_Algorithmen.qmdx.

BstInsert: the list 12 6 18 15 3 21 9 is inserted into a binary search tree one value at a
time. Each value starts at the root, is compared with every node on its way down
(smaller: left, larger: right) and becomes a new leaf.

BstRandom: the same 50 random values as in the large sorting videos are inserted into a search\ntree; the input values are shown as bars above the tree. The counters (German labels) show
the number of nodes (Knoten), the depth of the deepest node (max. Tiefe), the mean depth of
all nodes (Ø Tiefe) and the mean depth of a perfectly balanced tree with as many nodes
(Ø balanciert). Depth counts comparisons: the root
has depth 1.

Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css).

Render, from the lectures/ directory:

    manim/render.sh manim/search_tree.py BstInsert 1200,760 images/09b_Algorithmen/manim_bst_insert.mp4
    manim/render.sh manim/search_tree.py BstRandom 1200,760 images/09b_Algorithmen/manim_bst_random.mp4

Still for PDF/Typst (last frame) BstInsert:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/search_tree.py BstInsert
    cp <scratchpad>/images/search_tree/BstInsert_ManimCE_*.png images/09b_Algorithmen/manim_bst_insert_last.png

Still for PDF/Typst (last frame) BstRandom:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/search_tree.py BstRandom
    cp <scratchpad>/images/search_tree/BstRandom_ManimCE_*.png images/09b_Algorithmen/manim_bst_random_last.png
"""
import math
import random

from manim import *
from ai4sc_style.manim_ragged import RaggedScene

config.frame_height = 7.6
config.frame_width = 12
config.background_color = "#F8F7F2"

INK = "#302F2B"
MUTED = "#68665E"
RIM = "#B9B5A6"
BLUE = "#91B5CB"
YELLOW = "#E7D6A8"
ROSE = "#C58E89"
SAGE = "#8B9E87"
REST = "#CFCBBE"
AMBER = "#D6B65E"
SAGE_LINE = "#748A70"   # line tones: comparison ring, tree dots
ROSE_LINE = "#B7726C"
AMBER_LINE = "#A08029"
FONT = "Helvetica Neue"


def T(text, size=24, color=INK, **kw):
    return Text(text, font=FONT, font_size=size * 2, color=color, **kw).scale(0.5)


def insert(tree, value):
    """Insert value into tree {value: (left, right)} with root tree["root"]; return the path."""
    path = []
    node = tree.get("root")
    if node is None:
        tree["root"] = value
        tree[value] = [None, None]
        return path
    while True:
        path.append(node)
        side = 0 if value < node else 1
        child = tree[node][side]
        if child is None:
            tree[node][side] = value
            tree[value] = [None, None]
            return path
        node = child


# --------------------------------------------------------------------------------------
# BstInsert: small labeled example
# --------------------------------------------------------------------------------------

VALUES = [12, 6, 18, 15, 3, 21, 9]
R = 0.36
LEVEL_Y = [1.2, -0.2, -1.6]
X_STEP = 1.45


class BstInsert(RaggedScene):
    def construct(self):
        ranks = {v: i for i, v in enumerate(sorted(VALUES))}
        mid = (len(VALUES) - 1) / 2

        def pos(v, depth):
            return np.array([(ranks[v] - mid) * X_STEP, LEVEL_Y[depth], 0])

        # input list at the top
        lab = T("Ausgangsliste:", 22, MUTED).move_to([-5.6, 3.05, 0], aligned_edge=LEFT)
        cells = VGroup()
        for i, v in enumerate(VALUES):
            box = Square(0.62, stroke_width=0, fill_color=YELLOW, fill_opacity=1)
            box.move_to([-2.9 + 0.75 * i, 3.05, 0])
            cells.add(VGroup(box, T(str(v), 22, INK).move_to(box)))
        self.play(FadeIn(lab), FadeIn(cells), run_time=0.8)

        cap = None

        def caption(text):
            nonlocal cap
            new = T(text, 24, INK, weight=BOLD).move_to([0, -3.05, 0])
            anims = [FadeIn(new)] + ([FadeOut(cap)] if cap else [])
            cap = new
            return anims

        tree = {}
        depth_of = {}
        nodes = {}
        for step, v in enumerate(VALUES, start=1):
            path = insert(tree, v)
            depth = len(path)
            depth_of[v] = depth
            target = pos(v, depth)

            # the value is marked in the list and appears above the root (not on top of the list)
            src = cells[step - 1]
            hover = UP * 0.8  # the new value floats just above the node it is compared with
            root = path[0] if path else v
            node = VGroup(Circle(R, stroke_width=0, fill_color=ROSE, fill_opacity=1), T(str(v), 24, INK))
            node.move_to(pos(root, 0) + hover)
            self.play(src[0].animate.set_fill(RIM), FadeIn(node), run_time=0.5)

            if not path:
                self.play(node.animate.move_to(target), *caption(f"Schritt {step}: {v} als Wurzel setzen"), run_time=0.9)
            else:
                parts = []
                for d, p in enumerate(path):
                    if d > 0:
                        # follow the edge down to the next node that is compared
                        self.play(node.animate.move_to(pos(p, d) + hover), run_time=0.6)
                    parts.append(f"{v} {'<' if v < p else '>'} {p}")
                    ring = Circle(R + 0.08, color=SAGE_LINE, stroke_width=6).move_to(pos(p, d))
                    side_txt = "links" if v < p else "rechts"
                    self.play(Create(ring), *caption(f"Schritt {step}: " + ", ".join(parts) + f" → {side_txt}"),
                              run_time=0.6)
                    self.play(FadeOut(ring), run_time=0.25)
                parent = path[-1]
                edge = Line(pos(parent, depth - 1), target, color=MUTED, stroke_width=4)
                edge.set_length(edge.get_length() - 2 * R)
                edge.move_to((pos(parent, depth - 1) + target) / 2)
                self.play(node.animate.move_to(target), Create(edge), run_time=0.7)
                self.bring_to_back(edge)
            self.play(node[0].animate.set_fill(BLUE), run_time=0.3)
            nodes[v] = node
            self.wait(0.5)

        self.play(*caption("Fertiger Suchbaum"), run_time=0.6)
        self.wait(3)


# --------------------------------------------------------------------------------------
# BstRandom: 150 random keys, growth statistics
# --------------------------------------------------------------------------------------

N_KEYS = 50
SEED = 11  # same 50 values as the large sorting videos (manim/sorting.py)


def opt_depth(n):
    """Mean depth (root = 1) of a perfectly balanced binary tree with n nodes."""
    total, level, left = 0, 1, n
    while left > 0:
        k = min(left, 2 ** (level - 1))
        total += k * level
        left -= k
        level += 1
    return total / n


class BstRandom(Scene):  # thin bars and dots: no ragged filter (AGENTS.md)
    def construct(self):
        keys = random.Random(SEED).sample(range(5, 200), N_KEYS)
        ranks = {v: i for i, v in enumerate(sorted(keys))}

        # first pass: depths, to scale the drawing
        probe = {}
        depths = {}
        for v in keys:
            depths[v] = len(insert(probe, v)) + 1
        max_d = max(depths.values())

        # queue of input values on top (insertion order), tree in the middle, and below the tree
        # every inserted value lands as a bar at the x position of its node: reading the tree
        # from left to right gives the sorted order
        x0, x1 = -5.3, 5.3
        sp = (x1 - x0) / (N_KEYS - 1)
        q_base, q_h = 2.45, 0.75          # queue
        s_base, s_h = -2.95, 1.15         # sorted row under the tree
        vmax = max(keys)
        bars = []
        for i, v in enumerate(keys):
            h = q_h * v / vmax
            bars.append(Rectangle(width=sp * 0.62, height=h, fill_color=REST, fill_opacity=1, stroke_width=0)
                        .move_to([x0 + i * sp, q_base + h / 2, 0]))
        self.add(*bars)

        y_top, y_bot = 1.85, -1.5
        dy = (y_top - y_bot) / (max_d - 1)

        def pos(v):
            return np.array([x0 + (x1 - x0) * ranks[v] / (N_KEYS - 1), y_top - (depths[v] - 1) * dy, 0])

        def sorted_bar_target(bar, v):
            h = s_h * v / vmax
            t = bar.copy()
            t.stretch_to_fit_height(h)
            t.move_to([pos(v)[0], s_base + h / 2, 0])
            t.set_fill(SAGE)
            return t

        n_t = ValueTracker(0)
        stats = {"max": 0, "sum": 0, "cmp": 0}

        def counters():
            n = int(round(n_t.get_value()))
            de = lambda x: f"{x:.1f}".replace(".", ",")  # German decimal comma
            parts = [f"Knoten: {n}", f"max. Tiefe: {stats['max']}",
                     f"Ø Tiefe: {de(stats['sum'] / n)}" if n else "Ø Tiefe: –",
                     f"Ø balanciert: {de(opt_depth(n))}" if n else "Ø balanciert: –",
                     f"Vergleiche: {stats['cmp']}"]
            return T("    ".join(parts), 22, INK).move_to([-5.7, 3.45, 0], aligned_edge=LEFT)

        self.add(always_redraw(counters))
        items = [(REST, "noch einzufügen"), (ROSE, "wird eingefügt"), (SAGE, "im Baum, an seiner sortierten Stelle")]
        leg = VGroup(*[VGroup(Square(0.22, fill_color=c, fill_opacity=1, stroke_width=0), T(l, 17, MUTED))
                       .arrange(RIGHT, buff=0.12) for c, l in items]).arrange(RIGHT, buff=0.45).move_to([0, -3.45, 0])
        self.add(leg)
        self.wait(1)

        tree = {}
        dots = {}
        last = None
        for i, v in enumerate(keys):
            path = insert(tree, v)
            d = len(path) + 1
            slow = i < 8
            rt = 0.45 if slow else (0.2 if i < 25 else 0.12)
            self.play(bars[i].animate.set_fill(ROSE), *( [last.animate.set_color(INK)] if last else []),
                      run_time=rt * 0.6)
            if slow and path:
                # comparisons on the way down
                self.play(*[dots[p].animate.set_color(AMBER_LINE).scale(1.6) for p in path], run_time=0.35)
                self.play(*[dots[p].animate.set_color(INK).scale(1 / 1.6) for p in path], run_time=0.25)
            stats["max"] = max(stats["max"], d)
            stats["sum"] += d
            stats["cmp"] += len(path)
            dot = Dot(pos(v), radius=0.08, color=ROSE_LINE)
            anims = [FadeIn(dot), n_t.animate.set_value(i + 1), Transform(bars[i], sorted_bar_target(bars[i], v))]
            if path:
                edge = Line(pos(path[-1]), pos(v), color=INK, stroke_width=2.5)
                anims.append(Create(edge))
            self.play(*anims, run_time=rt)
            if path:
                self.bring_to_back(edge)
            dots[v] = dot
            last = dot
        self.play(last.animate.set_color(INK), run_time=0.3)
        self.wait(3)
