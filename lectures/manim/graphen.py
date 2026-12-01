"""Manim scenes for 10a_Graphprobleme.qmdx.

Style after the reference slides: outline circles as nodes, thin muted edges, the weight sits in a
gap of its edge, results are drawn dark and thick over the faint network.
Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css).

The town network (STADT) is loosely based on Rostock: the Warnow separates the east bank (Gehlsdorf,
Toitenwinkel, Dierkow) from the Altstadt side, and the Petribrücke (Dierkow–Petritor) is the only
crossing, a bridge in the graph-theory sense. Ferry and Warnowtunnel are left out, walking times are
simplified. It is the same graph as in the networkx cells of the deck: node names and
travel times ("zeit", minutes) must stay identical. BFS layers, DFS order and Dijkstra steps are
computed at build time, not hard-coded.

Render, from the lectures/ directory:

    manim/render.sh manim/graphen.py NetzGraph 1200,760 images/10a_Graphprobleme/manim_netz_graph.mp4
    manim/render.sh manim/graphen.py BFS 1200,760 images/10a_Graphprobleme/manim_bfs.mp4
    manim/render.sh manim/graphen.py DFS 1200,760 images/10a_Graphprobleme/manim_dfs.mp4
    manim/render.sh manim/graphen.py Dijkstra 1200,760 images/10a_Graphprobleme/manim_dijkstra.mp4
    manim/render.sh manim/graphen.py AStern 1200,760 images/10a_Graphprobleme/manim_astar.mp4
    manim/render.sh manim/graphen.py Kruskal 1200,760 images/10a_Graphprobleme/manim_kruskal.mp4
    manim/render.sh manim/graphen.py Heuristik 1200,760 images/10a_Graphprobleme/manim_heuristik.mp4

Still for PDF/Typst (last frame) AStern:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/graphen.py AStern
    cp <scratchpad>/images/graphen/AStern_ManimCE_*.png images/10a_Graphprobleme/manim_astar_last.png

Still for PDF/Typst (last frame) BFS:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/graphen.py BFS
    cp <scratchpad>/images/graphen/BFS_ManimCE_*.png images/10a_Graphprobleme/manim_bfs_last.png

Still for PDF/Typst (last frame) DFS:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/graphen.py DFS
    cp <scratchpad>/images/graphen/DFS_ManimCE_*.png images/10a_Graphprobleme/manim_dfs_last.png

Still for PDF/Typst (last frame) Dijkstra:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/graphen.py Dijkstra
    cp <scratchpad>/images/graphen/Dijkstra_ManimCE_*.png images/10a_Graphprobleme/manim_dijkstra_last.png

Still for PDF/Typst (last frame) Heuristik:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/graphen.py Heuristik
    cp <scratchpad>/images/graphen/Heuristik_ManimCE_*.png images/10a_Graphprobleme/manim_heuristik_last.png

Still for PDF/Typst (last frame) Kruskal:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/graphen.py Kruskal
    cp <scratchpad>/images/graphen/Kruskal_ManimCE_*.png images/10a_Graphprobleme/manim_kruskal_last.png

Still for PDF/Typst (last frame) NetzGraph:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/graphen.py NetzGraph
    cp <scratchpad>/images/graphen/NetzGraph_ManimCE_*.png images/10a_Graphprobleme/manim_netz_graph_last.png
"""
import heapq

import networkx as nx
from manim import *
from ai4sc_style.manim_ragged import RaggedScene

config.frame_height = 7.6
config.frame_width = 12
config.background_color = "#F8F7F2"

INK = "#302F2B"
MUTED = "#68665E"
RIM = "#B9B5A6"
STREET = "#DAD7CB"
SAGE = "#8B9E87"
BLUE = "#91B5CB"
AMBER = "#D6B65E"
ROSE = "#C58E89"
SAGE_LINE = "#748A70"     # line tones (WCAG >= 3:1): edges, paths, markers
BLUE_LINE = "#528AAD"
AMBER_LINE = "#A08029"
ROSE_LINE = "#B7726C"
ROSE_TEXT = "#8E524C"     # text tone for coloured labels
BUBBLE = "#F1EEE4"    # surface-raised
WATER = "#D4E0E4"     # BLUE at 35 % on the background, opaque so basin and river do not darken where they overlap
FONT = "Helvetica Neue"
MONO = "Menlo"
R = 0.3            # node radius


def T(text, size=24, color=INK, font=FONT, **kw):
    return Text(text, font=font, font_size=size * 2, color=color, **kw).scale(0.5)


# --- town network, loosely based on Rostock: evacuation from Gehlsdorf to the Südstadt -----------------
STADT_POS = {
    "Gehlsdorf": (-1.6, 2.25), "Toitenwinkel": (2.0, 2.2), "Dierkow": (4.6, 1.3), "Petritor": (1.6, -0.3),
    "Stadthafen": (-2.4, 0.3), "Neuer Markt": (-0.6, -0.6), "KTV": (-4.8, -1.0), "Hbf": (-0.8, -2.2),
    "Südstadt": (-3.0, -2.55),
}
STADT_KANTEN = [
    ("Gehlsdorf", "Toitenwinkel", 6), ("Gehlsdorf", "Dierkow", 19), ("Toitenwinkel", "Dierkow", 5),
    ("Dierkow", "Petritor", 9), ("Petritor", "Neuer Markt", 7), ("Petritor", "Hbf", 15),
    ("Neuer Markt", "Stadthafen", 3), ("Neuer Markt", "Hbf", 13), ("Stadthafen", "KTV", 10),
    ("KTV", "Hbf", 11), ("Hbf", "Südstadt", 4), ("KTV", "Südstadt", 16),
]
BRUECKE = ("Dierkow", "Petritor")      # Petribrücke, the only crossing of the Warnow
# where the node name sits, relative to the node
STADT_NAME = {"Gehlsdorf": LEFT, "Toitenwinkel": UP, "Dierkow": DOWN, "Petritor": DOWN, "Stadthafen": LEFT,
              "Neuer Markt": UP, "KTV": DOWN, "Hbf": DOWN, "Südstadt": LEFT}


def warnow():
    """Unterwarnow as a wide harbour basin, narrowing in the east into the river under the Petribrücke."""
    bay = [(-6.4, 2.05), (-3.6, 2.0), (-1.6, 1.6), (0.5, 1.45), (1.8, 1.25), (2.45, 0.95), (2.5, 0.6),
           (1.0, 0.62), (-1.0, 0.75), (-2.0, 0.68), (-3.6, 0.78), (-6.4, 0.85)]
    basin = VMobject(fill_color=WATER, fill_opacity=1, stroke_width=0)
    basin.set_points_smoothly([p3(q) for q in bay + bay[:1]])
    river = VMobject(stroke_color=WATER, stroke_width=30, stroke_opacity=1)
    river.set_points_smoothly([p3(q) for q in [(2.4, 0.7), (2.9, -0.2), (3.2, -1.6), (3.5, -3.0)]])
    water = VGroup(basin, river)
    name = VGroup(T("Unterwarnow", 18, MUTED, slant=ITALIC).move_to([-4.6, 1.4, 0]),
                  T("Warnow", 16, MUTED, slant=ITALIC).move_to([3.95, -2.2, 0]))
    bridge = T("Petribrücke", 16, MUTED, slant=ITALIC).move_to([3.75, -0.25, 0])
    return water, name, bridge


def stadt():
    G = nx.Graph()
    G.add_weighted_edges_from(STADT_KANTEN, weight="zeit")
    return G


def p3(xy):
    return np.array([xy[0], xy[1], 0.0])


class Net:
    """Nodes, names and edges (each edge = two segments with a gap for the weight label)."""

    def __init__(self, pos, edges, names=None, weights=True, name_size=18, directed=False):
        self.pos = {k: p3(v) for k, v in pos.items()}
        self.nodes, self.names, self.segs, self.labels = {}, {}, {}, {}
        for k, c in self.pos.items():
            self.nodes[k] = Circle(R, color=RIM, stroke_width=3, fill_color=SAGE, fill_opacity=0).move_to(c)
            d = (names or {}).get(k, DOWN)
            self.names[k] = T(k, name_size, MUTED).next_to(self.nodes[k], d, buff=0.12)
        for u, v, w in edges:
            a, b = self.pos[u], self.pos[v]
            e = (b - a) / np.linalg.norm(b - a)
            s, t = a + e * R, b - e * R
            mid = (s + t) / 2
            gap = 0.24 if weights else 0
            if weights:
                self.labels[(u, v)] = T(str(w), 17, MUTED).move_to(mid)
            if directed:
                seg = Arrow(s, t, buff=0.02, color=RIM, stroke_width=3, tip_length=0.2,
                            max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)
                self.segs[(u, v)] = VGroup(seg)
            elif gap:
                self.segs[(u, v)] = VGroup(Line(s, mid - e * gap, color=RIM, stroke_width=3),
                                           Line(mid + e * gap, t, color=RIM, stroke_width=3))
            else:
                self.segs[(u, v)] = VGroup(Line(s, t, color=RIM, stroke_width=3))

    def seg(self, u, v):
        return self.segs.get((u, v)) or self.segs[(v, u)]

    def all(self):
        return VGroup(*self.segs.values(), *self.labels.values(), *self.nodes.values(), *self.names.values())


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


class NetzGraph(RaggedScene):
    """A street map becomes a graph: crossings → nodes, streets → edges, travel times → weights."""

    def construct(self):
        net = Net(STADT_POS, STADT_KANTEN, STADT_NAME)
        for n in net.nodes.values():        # opaque and darker than the pale streets, so the nodes stay visible
            n.set_fill(BUBBLE, 1).set_stroke(MUTED, width=4)
        streets = VGroup(*[Line(net.pos[u], net.pos[v], color=STREET, stroke_width=26)
                           for u, v, _ in STADT_KANTEN])
        plaza = VGroup(*[Dot(net.pos[k], radius=0.22, color=STREET) for k in net.pos])
        river, river_name, bridge_name = warnow()
        cap = caption(self, None, "Stadtplan", "Straßen verbinden Orte, die Unterwarnow trennt die Ufer")
        self.play(FadeIn(river), FadeIn(river_name), FadeIn(streets), FadeIn(plaza),
                  *[FadeIn(n) for n in net.names.values()], run_time=1.2)
        self.wait(1)

        cap = caption(self, cap, "Knoten", "Kreuzungen und Orte werden zu Knoten")
        self.play(*[GrowFromCenter(n) for n in net.nodes.values()], FadeOut(plaza), run_time=0.9)
        self.wait(1)

        cap = caption(self, cap, "Kanten", "Straßenabschnitte werden zu Kanten")
        def rim(u, v):              # line from circle edge to circle edge
            a, b = net.pos[u], net.pos[v]
            e = (b - a) / np.linalg.norm(b - a)
            return Line(a + e * R, b - e * R, color=RIM, stroke_width=3)
        thin = VGroup(*[rim(u, v) for u, v, _ in STADT_KANTEN])
        self.bring_to_front(*net.nodes.values())
        self.play(Transform(streets, thin), run_time=1.2)
        self.wait(1)

        cap = caption(self, cap, "Gewichte", "Gehzeit je Abschnitt in Minuten")
        self.remove(streets)
        self.add(*net.segs.values())
        self.bring_to_front(*net.nodes.values())
        self.play(*[FadeIn(l, scale=1.3) for l in net.labels.values()], run_time=0.9)
        self.wait(1.5)

        cap = caption(self, cap, "Nadelöhr", "Nur die Petribrücke verbindet die beiden Ufer")
        self.play(net.seg(*BRUECKE).animate.set_stroke(AMBER_LINE, width=9), FadeIn(bridge_name), run_time=0.8)
        footer(self, None, "9 Knoten, 12 Kanten: ohne die Brücke zerfällt das Netz in zwei Teile")
        self.wait(3)


class BFS(RaggedScene):
    """Breadth-first search from the Stadthafen: layer by layer, the east bank only via the bridge."""

    def construct(self):
        G = stadt()
        net = Net(STADT_POS, STADT_KANTEN, STADT_NAME, weights=False)
        river, river_name, _ = warnow()
        self.add(river, river_name, *net.segs.values(), *net.nodes.values(), *net.names.values())
        cap = caption(self, None, "Breitensuche ab „Stadthafen“", "Schwertransport: wie viele Abschnitte sperren?")
        layers = list(nx.bfs_layers(G, "Stadthafen"))
        layer_of = {n: i for i, l in enumerate(layers) for n in l}
        tree = list(nx.bfs_edges(G, "Stadthafen"))
        shades = [0.95, 0.75, 0.55, 0.4, 0.25]
        foot = None
        for i, layer in enumerate(layers):
            anims = []
            for n in layer:
                anims.append(net.nodes[n].animate.set_fill(BLUE, opacity=shades[i]).set_stroke(INK, width=3))
                anims.append(FadeIn(T(str(i), 20, INK, weight=BOLD).move_to(net.nodes[n])))
            for u, v in tree:
                if layer_of[v] == i:
                    anims.append(net.seg(u, v).animate.set_stroke(BLUE_LINE, width=8))
            names = ", ".join(sorted(layer))
            foot = footer(self, foot, f"Schicht {i}: {names}")
            self.play(*anims, run_time=1.0)
            self.wait(1.2)
        foot = footer(self, foot, "Zahl im Knoten = zu sperrende Abschnitte; Ostufer nur über die Brücke")
        self.wait(3)


class DFS(RaggedScene):
    """Depth-first search in the Rostock network with the Petribrücke closed: from the Petritor right at the
    bridge, neighbours in alphabetical order; dead ends lead back; the east bank stays unreachable."""

    START = "Petritor"

    def construct(self):
        G = stadt()
        G.remove_edge(*BRUECKE)
        net = Net(STADT_POS, STADT_KANTEN, STADT_NAME, weights=False)
        river, river_name, bridge_name = warnow()
        self.add(river, river_name, *net.segs.values(), *net.nodes.values(), *net.names.values())
        # closed bridge: dashed rose line with a cross
        a, b = net.pos[BRUECKE[0]], net.pos[BRUECKE[1]]
        self.remove(net.seg(*BRUECKE))
        closed = DashedLine(a + (b - a) / np.linalg.norm(b - a) * R, b - (b - a) / np.linalg.norm(b - a) * R,
                            color=ROSE_LINE, stroke_width=4, dash_length=0.12)
        mark = Cross(scale_factor=0.14, stroke_color=ROSE_LINE, stroke_width=6).move_to((a + b) / 2)
        closed_lab = T("gesperrt", 16, ROSE_TEXT).next_to(mark, DOWN, buff=0.15).shift(RIGHT * 0.35)
        cap = caption(self, None, "Tiefensuche ab „Petritor“", "Petribrücke gesperrt: welche Knoten sind erreichbar?")
        self.play(Create(closed), FadeIn(mark), FadeIn(closed_lab), run_time=0.8)

        # depth-first search with an explicit stack, neighbours in alphabetical order
        seen, events = {self.START}, []
        stack = [(self.START, iter(sorted(G[self.START])))]
        while stack:
            u, it = stack[-1]
            for v in it:
                if v not in seen:
                    seen.add(v)
                    events.append(("go", u, v))
                    stack.append((v, iter(sorted(G[v]))))
                    break
            else:
                stack.pop()
                if stack:
                    events.append(("back", u, stack[-1][0]))
        assert seen == nx.node_connected_component(G, self.START)

        ring = Circle(R + 0.08, color=INK, stroke_width=5).move_to(net.pos[self.START])
        order = 1
        self.play(Create(ring), net.nodes[self.START].animate.set_fill(SAGE, opacity=0.85).set_stroke(INK),
                  FadeIn(T("1", 18, INK, weight=BOLD).move_to(net.nodes[self.START])), run_time=0.6)
        foot = footer(self, None, "Die Brücke ist gesperrt: Dierkow ist kein Nachbar mehr")
        self.play(Indicate(mark, color=ROSE_LINE, scale_factor=1.6), run_time=0.8)
        foot = footer(self, foot, "Folge einer Straße, solange es einen unbesuchten Nachbarn gibt")
        for kind, u, v in events:
            if kind == "go":
                order += 1
                self.play(net.seg(u, v).animate.set_stroke(SAGE_LINE, width=8), ring.animate.move_to(net.pos[v]), run_time=0.6)
                self.play(net.nodes[v].animate.set_fill(SAGE, opacity=0.85).set_stroke(INK),
                          FadeIn(T(str(order), 18, INK, weight=BOLD).move_to(net.nodes[v])), run_time=0.35)
                if "Neuer Zweig" not in foot.text and order > 2 and events.index((kind, u, v)) > 0 \
                        and events[events.index((kind, u, v)) - 1][0] == "back":
                    foot = footer(self, foot, f"Neuer Zweig ab {u}")
                    self.wait(0.6)
            else:
                if "Sackgasse" not in foot.text:
                    foot = footer(self, foot, f"Sackgasse in {u}: obersten Knoten wegnehmen, zurück zum vorigen")
                    self.wait(0.4)
                self.play(ring.animate.move_to(net.pos[v]), run_time=0.45)
        self.play(FadeOut(ring), run_time=0.3)
        lost = [n for n in STADT_POS if n not in seen]
        self.play(*[net.nodes[n].animate.set_stroke(ROSE_LINE, width=4) for n in lost], run_time=0.6)
        footer(self, foot, f"{len(seen)} Knoten erreicht, {', '.join(lost)} nicht: zwei Teile")
        self.wait(3)


class Dijkstra(RaggedScene):
    """Dijkstra from Gehlsdorf to the Südstadt; at the end the fewest-steps (BFS) route for contrast."""

    TAG = {"Gehlsdorf": DOWN * 0.6, "Toitenwinkel": RIGHT * 0.85, "Dierkow": UP * 0.6, "Petritor": UL * 0.55,
           "Stadthafen": UP * 0.6, "Neuer Markt": RIGHT * 0.75 + DOWN * 0.15, "KTV": UP * 0.6,
           "Hbf": RIGHT * 0.75, "Südstadt": UP * 0.6}

    def tag(self, k, text, color=MUTED):
        return T(text, 20, color, weight=BOLD).move_to(p3(STADT_POS[k]) + self.TAG[k])

    def construct(self):
        G = stadt()
        start, ziel = "Gehlsdorf", "Südstadt"
        net = Net(STADT_POS, STADT_KANTEN, STADT_NAME)
        river, river_name, _ = warnow()
        self.add(river, river_name, *net.segs.values(), *net.labels.values(), *net.nodes.values(),
                 *net.names.values())
        cap = caption(self, None, "Dijkstra: Gehlsdorf → Südstadt", "Zahl am Knoten = kürzeste bekannte Gehzeit")
        dist = {k: float("inf") for k in G}
        dist[start] = 0
        tags = {k: self.tag(k, "∞") for k in G}
        tags[start] = self.tag(start, "0", INK)
        self.play(*[FadeIn(t) for t in tags.values()], run_time=0.6)

        pred, done = {}, set()
        foot = None
        while len(done) < len(G):
            u = min((k for k in G if k not in done), key=lambda k: dist[k])
            done.add(u)
            foot = footer(self, foot, f"Wähle {u} ({dist[u]} min): kleinste Zeit, jetzt endgültig")
            self.play(net.nodes[u].animate.set_fill(SAGE, opacity=0.85).set_stroke(INK, width=4),
                      tags[u].animate.set_color(INK), run_time=0.5)
            if u == ziel:
                break
            for v in sorted(G[u], key=lambda k: G[u][k]["zeit"]):
                if v in done:
                    continue
                w = G[u][v]["zeit"]
                seg = net.seg(u, v)
                self.play(seg.animate.set_stroke(AMBER_LINE, width=7), run_time=0.3)
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    if v in pred:
                        self.play(net.seg(pred[v], v).animate.set_stroke(RIM, width=3), run_time=0.2)
                    pred[v] = u
                    new = self.tag(v, str(dist[v]), INK)
                    self.play(Transform(tags[v], new), seg.animate.set_stroke(BLUE_LINE, width=6), run_time=0.45)
                else:
                    self.play(seg.animate.set_stroke(RIM, width=3), run_time=0.25)
        # result: the shortest path dark, other tree edges back to grey
        path = nx.shortest_path(G, start, ziel, weight="zeit")
        on_path = {frozenset(e) for e in zip(path, path[1:])}
        self.play(*[net.seg(pred[v], v).animate.set_stroke(RIM, width=3)
                    for v in pred if frozenset((pred[v], v)) not in on_path], run_time=0.4)
        self.play(*[net.seg(a, b).animate.set_stroke(INK, width=9) for a, b in zip(path, path[1:])], run_time=0.8)
        t_dij = nx.path_weight(G, path, "zeit")
        foot = footer(self, foot, f"Dijkstra: {len(path) - 1} Abschnitte, {t_dij} min")
        self.wait(1.5)
        # contrast: route with the fewest sections (BFS)
        hops = nx.shortest_path(G, start, ziel)
        dashed = VGroup(*[DashedVMobject(s.copy().set_stroke(ROSE_LINE, width=6), num_dashes=7)
                          for a, b in zip(hops, hops[1:]) for s in net.seg(a, b)])
        t_bfs = nx.path_weight(G, hops, "zeit")
        self.play(Create(dashed), run_time=0.8)
        foot2 = T(f"BFS: {len(hops) - 1} Abschnitte, {t_bfs} min", 21, ROSE_TEXT).move_to([2.8, -3.35, 0])
        self.play(foot.animate.move_to([-2.8, -3.35, 0]), FadeIn(foot2), run_time=0.5)
        self.wait(3)


# --- A* on a finer street network: no crossings in Unterwarnow, Warnow or Stadthafen ------------------
BAY = [(-6.4, 2.05), (-3.6, 2.0), (-1.6, 1.6), (0.5, 1.45), (1.8, 1.25), (2.45, 0.95), (2.5, 0.6),
       (1.0, 0.62), (-1.0, 0.75), (-2.0, 0.68), (-3.6, 0.78), (-6.4, 0.85)]
HAFEN = [(-3.7, 0.8), (-1.3, 0.75), (-1.3, 0.25), (-3.7, 0.25)]       # harbour basins at the south shore
RIVER = [(2.4, 0.7), (2.9, -0.2), (3.2, -1.6), (3.5, -3.1)]
RIVER_HW = 0.22
PETRI = ((2.35, -0.05), (3.45, 0.15))                                  # bridge end points (west, east)


def _inpoly(p, poly):
    x, y = p
    inside = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            inside = not inside
    return inside


def _segdist(p, a, b):
    a, b, p = np.array(a), np.array(b), np.array(p)
    t = np.clip(np.dot(p - a, b - a) / np.dot(b - a, b - a), 0, 1)
    return float(np.linalg.norm(p - (a + t * (b - a))))


def _wet(p, margin=0.0):
    if _inpoly(p, BAY) or _inpoly(p, HAFEN):
        return True
    return min(_segdist(p, a, b) for a, b in zip(RIVER, RIVER[1:])) < RIVER_HW + margin


def strassennetz(seed=3, step=0.5, radius=0.78):
    """Jittered crossings on land, edges between neighbours that do not cross water; the bridge is added."""
    import random
    rnd = random.Random(seed)
    pts, y = [], 2.2
    while y > -2.95:
        x = -5.6 + (0.25 if round((2.2 - y) / step) % 2 else 0)
        while x < 5.65:
            q = (x + rnd.uniform(-0.13, 0.13), y + rnd.uniform(-0.13, 0.13))
            if not _wet(q, 0.12):
                pts.append(q)
            x += step
        y -= step
    pts += list(PETRI)
    bw, be = len(pts) - 2, len(pts) - 1
    G = nx.Graph()
    for i, q in enumerate(pts):
        G.add_node(i, pos=q)
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            d = float(np.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]))
            if d > radius or (i, j) == (bw, be):
                continue
            if any(_wet((pts[i][0] + t * (pts[j][0] - pts[i][0]), pts[i][1] + t * (pts[j][1] - pts[i][1])))
                   for t in np.linspace(0, 1, 13)):
                continue
            G.add_edge(i, j, laenge=d)
    G.add_edge(bw, be, laenge=float(np.hypot(PETRI[1][0] - PETRI[0][0], PETRI[1][1] - PETRI[0][1])))
    return G, pts, (bw, be)


def search_order(G, pts, s, z, heuristic=True):
    """Order in which A* (h = straight-line distance) or Dijkstra (h = 0) finalises the nodes, and the path."""
    h = (lambda i: float(np.hypot(pts[i][0] - pts[z][0], pts[i][1] - pts[z][1]))) if heuristic else (lambda i: 0.0)
    g, prev, done, order = {s: 0.0}, {}, set(), []
    heap = [(h(s), s)]
    while heap:
        _, u = heapq.heappop(heap)
        if u in done:
            continue
        done.add(u)
        order.append(u)
        if u == z:
            break
        for v in G[u]:
            if v in done:
                continue
            nd = g[u] + G[u][v]["laenge"]
            if nd < g.get(v, 1e9):
                g[v], prev[v] = nd, u
                heapq.heappush(heap, (nd + h(v), v))
    path = [z]
    while path[-1] != s:
        path.append(prev[path[-1]])
    return order, path[::-1], g[z]


def wasser_fein():
    """Water of the finer street network: bay, harbour basins, river (polygon around its centre line), names."""
    bay = VMobject(fill_color=WATER, fill_opacity=1, stroke_width=0)
    bay.set_points_smoothly([p3(q) for q in BAY + BAY[:1]])
    hafen = Polygon(*[p3(q) for q in HAFEN], fill_color=WATER, fill_opacity=1, stroke_width=0)
    c = np.array(RIVER)
    nrm = []
    for k in range(len(c)):
        t = c[min(k + 1, len(c) - 1)] - c[max(k - 1, 0)]
        nrm.append(np.array([-t[1], t[0]]) / np.linalg.norm(t) * RIVER_HW)
    river = Polygon(*[p3(c[k] + nrm[k]) for k in range(len(c))] + [p3(c[k] - nrm[k]) for k in reversed(range(len(c)))],
                    fill_color=WATER, fill_opacity=1, stroke_width=0)
    names = VGroup(T("Unterwarnow", 17, MUTED, slant=ITALIC).move_to([-4.9, 1.45, 0]),
                   T("Stadthafen", 15, MUTED, slant=ITALIC).move_to([-2.5, 0.5, 0]),
                   T("Warnow", 15, MUTED, slant=ITALIC).move_to([4.0, -2.4, 0]),
                   T("Petribrücke", 15, MUTED, slant=ITALIC).move_to([3.3, -0.4, 0]))
    return bay, hafen, river, names


MIN_PRO_LAENGE = 3          # walking minutes per length unit of the drawing (path ≈ 42 min, like the 9-node example)


def astar_trace(G, pts, s, z):
    """A* step by step: (node, g, h, prev-dict snapshot is not needed: the path is rebuilt from prev)."""
    h = lambda i: float(np.hypot(pts[i][0] - pts[z][0], pts[i][1] - pts[z][1]))
    g, prev, done, steps = {s: 0.0}, {}, set(), []
    heap = [(h(s), s)]
    while heap:
        _, u = heapq.heappop(heap)
        if u in done:
            continue
        done.add(u)
        steps.append((u, g[u], h(u)))
        if u == z:
            break
        for v in G[u]:
            if v in done:
                continue
            nd = g[u] + G[u][v]["laenge"]
            if nd < g.get(v, 1e9):
                g[v], prev[v] = nd, u
                heapq.heappush(heap, (nd + h(v), v))
    return steps, prev


class AStern(Scene):
    """A* from Gehlsdorf to the Südstadt on a finer street network, step by step: it follows the straight
    line, hits the water, f grows, it searches along the shore, finds the bridge; then Dijkstra for comparison.

    Plain Scene, not RaggedScene: the watercolour filter smears the many small nodes and thin edges."""

    def construct(self):
        G, pts, bridge = strassennetz()
        P = {i: p3(q) for i, q in enumerate(pts)}
        nearest = lambda q: min(P, key=lambda i: np.hypot(pts[i][0] - q[0], pts[i][1] - q[1]))
        s, z = nearest(STADT_POS["Gehlsdorf"]), nearest(STADT_POS["Südstadt"])
        steps, prev = astar_trace(G, pts, s, z)
        order_d, path_d, len_d = search_order(G, pts, s, z, False)
        order_a, path, len_a = search_order(G, pts, s, z, True)
        assert [u for u, _, _ in steps] == order_a and abs(len_a - len_d) < 1e-9
        assert bridge[0] in path and bridge[1] in path
        k_bridge = max(order_a.index(bridge[0]), order_a.index(bridge[1]))     # step that crosses the bridge
        k_shore = next(k for k, (u, g, h) in enumerate(steps) if (g + h) - steps[0][2] > 0.5)  # f starts to grow

        bay, hafen, river, names = wasser_fein()
        edges = VGroup(*[Line(P[u], P[v], color=RIM, stroke_width=1.5) for u, v in G.edges if (u, v) != bridge])
        brline = Line(P[bridge[0]], P[bridge[1]], color=AMBER_LINE, stroke_width=6)
        dots = {i: Dot(P[i], radius=0.045, color=MUTED) for i in P}
        cap = caption(self, None, "Feineres Straßennetz",
                      f"{G.number_of_nodes()} Kreuzungen, Gewicht = Länge; im Wasser keine Kanten")
        self.play(FadeIn(VGroup(bay, hafen, river)), FadeIn(names), FadeIn(edges), FadeIn(brline),
                  *[FadeIn(d) for d in dots.values()], run_time=1.2)
        s_dot, z_dot = Dot(P[s], radius=0.12, color=INK), Dot(P[z], radius=0.12, color=ROSE_LINE)
        s_lab = T("Gehlsdorf", 18, INK, weight=BOLD).next_to(s_dot, UP, buff=0.1)
        z_lab = T("Südstadt", 18, INK, weight=BOLD).next_to(z_dot, LEFT, buff=0.12)
        self.play(FadeIn(s_dot), FadeIn(z_dot), FadeIn(s_lab), FadeIn(z_lab), run_time=0.5)
        self.wait(0.6)

        cap = caption(self, cap, "A*: kleinstes f = g + h zuerst",
                      "g: bisheriger Weg (schwarz), h: Luftlinie zum Ziel (rot), beides in Minuten")

        def tentative(u):
            chain = [u]
            while chain[-1] != s:
                chain.append(prev[chain[-1]])
            return VMobject(stroke_color=INK, stroke_width=5).set_points_as_corners([P[i] for i in reversed(chain)])

        def panel(g, h):
            g, h = round(MIN_PRO_LAENGE * g), round(MIN_PRO_LAENGE * h)
            return T(f"g {g} + h {h} = f {g + h} min", 22, INK, weight=BOLD).move_to([5.75, 3.35, 0], aligned_edge=RIGHT)

        ring = Circle(0.16, color=INK, stroke_width=4).move_to(P[s])
        hline = Line(P[s], P[z], color=ROSE_LINE, stroke_width=3)
        gline = VMobject(stroke_color=INK, stroke_width=5).set_points_as_corners([P[s], P[s]])
        num = panel(0.0, steps[0][2])
        self.play(Create(ring), Create(hline), FadeIn(num), run_time=0.8)
        self.add(gline)
        foot = footer(self, None, "Am Anfang zeigt die Luftlinie nach Südwesten: A* läuft Richtung Ufer")
        phases = {k_shore: "Wasser im Weg: f steigt, A* tastet das Ufer in beide Richtungen ab",
                  k_shore + 17: "Im Westen kein Durchkommen: die Suche wandert nach Osten",
                  k_bridge: "Über die Petribrücke: ab hier passt die Luftlinie wieder",
                  k_bridge + 3: "Bis zum Ziel prüft A* noch alle Knoten mit f unter der echten Weglänge"}
        for k, (u, g, h) in enumerate(steps):
            if k in phases:
                foot = footer(self, foot, phases[k])
            rt = 0.6 if k < k_shore else (0.3 if k <= k_bridge else 0.12)
            anims = [ring.animate.move_to(P[u]), Transform(hline, Line(P[u], P[z], color=ROSE_LINE, stroke_width=3)),
                     Transform(num, panel(g, h))]
            if u != s:
                anims += [Transform(gline, tentative(u)), dots[u].animate.set_color(SAGE_LINE).scale(1.9)]
            self.play(*anims, run_time=rt)
            if k in (k_shore - 1, k_bridge):
                self.wait(1.0)
        self.play(FadeOut(ring), FadeOut(hline), run_time=0.3)
        trail = VGroup(*[Line(P[a], P[b], color=INK, stroke_width=7) for a, b in zip(path, path[1:])])
        self.play(FadeOut(gline), Create(trail), run_time=1.0)
        self.bring_to_front(s_dot, z_dot)
        foot = footer(self, foot, f"A*: {len(order_a)} Knoten untersucht, Weg über die Petribrücke")
        self.wait(1.5)

        extra = [i for i in order_d if i not in set(order_a)]
        cap = caption(self, cap, "Dijkstra: dieselbe Suche mit h = 0",
                      "Grün: von A* untersucht, gelb: zusätzlich von Dijkstra")
        self.play(FadeOut(num), *[dots[i].animate.set_color(AMBER_LINE).scale(1.9) for i in extra], run_time=1.2)
        self.bring_to_front(trail, s_dot, z_dot, s_lab, z_lab)
        footer(self, foot, f"Gleicher kürzester Weg: A* {len(order_a)} Knoten, Dijkstra {len(order_d)} Knoten")
        self.wait(3)


class Kruskal(Scene):
    """Kruskal on the finer street network (a heating network that connects every crossing): shortest edges
    first, an edge that closes a cycle is rejected; the two banks grow separate trees until the Petribrücke,
    the longest edge, joins them. At the end one broken edge cuts off a whole district: a tree has no reserve.

    Plain Scene, not RaggedScene, like AStern."""

    def construct(self):
        G, pts, bridge = strassennetz()
        P = {i: p3(q) for i, q in enumerate(pts)}
        bay, hafen, river, names = wasser_fein()
        lines = {frozenset((u, v)): Line(P[u], P[v], color=RIM, stroke_width=1.5) for u, v in G.edges}
        dots = VGroup(*[Dot(P[i], radius=0.045, color=MUTED) for i in P])
        cap = caption(self, None, "Fernwärmenetz: alle Kreuzungen verbinden",
                      f"{G.number_of_edges()} mögliche Trassen, Gewicht = Länge")
        self.play(FadeIn(VGroup(bay, hafen, river)), FadeIn(names), FadeIn(VGroup(*lines.values())), FadeIn(dots),
                  run_time=1.2)
        self.wait(0.6)

        # Kruskal with union-find
        root = {i: i for i in G}

        def find(x):
            while root[x] != x:
                root[x] = root[root[x]]
                x = root[x]
            return x

        n_need = G.number_of_nodes() - 1
        steps = []
        for u, v, w in sorted(G.edges(data="laenge"), key=lambda e: e[2]):
            a, b = find(u), find(v)
            ok = a != b
            if ok:
                root[a] = b
            steps.append((u, v, ok))
            if sum(1 for *_, o in steps if o) == n_need:
                break
        assert frozenset(steps[-1][:2]) == frozenset(bridge)              # the bridge comes last

        cap = caption(self, cap, "Kruskal: kürzeste Kanten zuerst",
                      "Nimm die Kante, wenn sie keinen Kreis schließt, sonst verwirf sie")

        def counter(acc, rej):
            return T(f"angenommen {acc} · verworfen {rej}", 20, INK, weight=BOLD).move_to([5.75, 3.35, 0], aligned_edge=RIGHT)

        acc = rej = 0
        num = counter(0, 0)
        self.play(FadeIn(num), run_time=0.3)
        foot = footer(self, None, "Kurze Kanten verbinden zuerst nahe Kreuzungen zu kleinen Bäumen")
        first_rej = True
        body = steps[:-1]
        k = 0
        while k < len(body):
            size = 1 if k < 30 else 14
            chunk = body[k:k + size]
            k += size
            good = [lines[frozenset((u, v))] for u, v, ok in chunk if ok]
            bad = [lines[frozenset((u, v))] for u, v, ok in chunk if not ok]
            acc += len(good)
            rej += len(bad)
            if bad and first_rej:
                foot = footer(self, foot, "Diese Kante würde einen Kreis schließen: verworfen")
            rt = 0.25 if size == 1 else 0.12
            self.play(*[l.animate.set_stroke(INK, width=4) for l in good],
                      *[l.animate.set_stroke(ROSE_LINE, width=4) for l in bad], Transform(num, counter(acc, rej)), run_time=rt)
            if bad:
                self.play(*[l.animate.set_stroke(STREET, width=1.2) for l in bad], run_time=0.1 if size > 1 else 0.3)
            if bad and first_rej:
                self.wait(0.8)
                first_rej = False
                foot = footer(self, foot, "Die Bäume wachsen und verschmelzen, Kreise werden verworfen")
        foot = footer(self, foot, "Zwei Bäume, getrennt durch das Wasser: es fehlt noch eine Kante")
        self.wait(1.2)
        bl = lines[frozenset(bridge)]
        self.play(bl.animate.set_stroke(AMBER_LINE, width=8), Transform(num, counter(acc + 1, rej)), run_time=0.8)
        foot = footer(self, foot, "Die Petribrücke kommt als letzte und längste Kante in den Baum")
        self.wait(1.2)
        tree = nx.Graph([(u, v) for u, v, ok in steps if ok])
        share = round(100 * sum(G[u][v]["laenge"] for u, v in tree.edges) / G.size(weight="laenge"))
        foot = footer(self, foot, f"Spannbaum: {tree.number_of_edges()} Kanten, {share} % der gesamten Trassenlänge")
        self.wait(1.5)

        # no reserve: one broken edge in the KTV cuts off a whole district
        def cut_off(e):
            H = tree.copy()
            H.remove_edge(*e)
            return min(nx.connected_components(H), key=len)

        cand = [e for e in tree.edges if 20 <= len(cut_off(e)) <= 30 and (pts[e[0]][0] + pts[e[1]][0]) / 2 < -4.0]
        e = min(cand, key=lambda e: len(cut_off(e)))
        lost = cut_off(e)
        cap = caption(self, cap, "Kein Ring, keine Reserve", "Im Baum ist jede Kante eine Brücke")
        broken = lines[frozenset(e)]
        mark = Cross(scale_factor=0.14, stroke_color=ROSE_LINE, stroke_width=6).move_to(broken.get_center())
        self.play(broken.animate.set_stroke(ROSE_LINE, width=7), FadeIn(mark), run_time=0.6)
        sub = [lines[frozenset((u, v))] for u, v in tree.edges if u in lost and v in lost]
        self.play(*[l.animate.set_stroke(ROSE_LINE, width=4) for l in sub],
                  *[dots[i].animate.set_color(ROSE_LINE).scale(1.6) for i in lost], run_time=0.8)
        footer(self, foot, f"Ein Leitungsbruch in der KTV trennt {len(lost)} Kreuzungen ab: Ringnetze haben Reserve")
        self.wait(3)


# --- nearest-neighbour heuristic for a round trip: Bauhof → 7 construction sites → Bauhof ------------
KM_PRO_EINHEIT = 0.5          # 12 units of the drawing ≈ 6 km


def baustellen(seed=360, n=8):
    """Bauhof (index 0) and n-1 construction sites on the Altstadt side, at least 1 unit apart."""
    import random
    rnd = random.Random(seed)
    pts = [(-4.6, -1.4)]
    while len(pts) < n:
        q = (rnd.uniform(-5.4, 2.2), rnd.uniform(-2.7, 0.2))
        if all(np.hypot(q[0] - p[0], q[1] - p[1]) > 1.0 for p in pts):
            pts.append(q)
    return pts


def tour_len(t, pts):
    return sum(np.hypot(pts[t[i]][0] - pts[t[(i + 1) % len(t)]][0], pts[t[i]][1] - pts[t[(i + 1) % len(t)]][1])
               for i in range(len(t)))


def km(x):
    return f"{KM_PRO_EINHEIT * x:.1f}".replace(".", ",")


class Heuristik(RaggedScene):
    """Nearest neighbour builds a round trip fast but without planning ahead; the optimal trip (all orders
    tried) is shorter. Straight-line distances, sites on the Altstadt side of the Unterwarnow."""

    def construct(self):
        import itertools
        pts = baustellen()
        P = [p3(q) for q in pts]
        n = len(pts)
        river, river_name, _ = warnow()
        self.add(river, river_name)
        hof = Square(0.32, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P[0])
        hof_lab = T("Bauhof", 18, INK, weight=BOLD).next_to(hof, DOWN, buff=0.12)
        sites = [Triangle(fill_color=AMBER_LINE, fill_opacity=1, stroke_width=0).scale(0.17).move_to(P[i]) for i in range(1, n)]
        cap = caption(self, None, "Kontrollfahrt: Bauhof → 7 Baustellen → Bauhof",
                      "Gesucht: die kürzeste Rundreise (Luftlinie)")
        self.play(FadeIn(hof), FadeIn(hof_lab), *[FadeIn(t, scale=1.4) for t in sites], run_time=0.8)
        self.wait(0.6)

        # nearest neighbour
        cap = caption(self, cap, "Nearest-Neighbor-Heuristik", "Immer zur nächsten Baustelle: schnell, aber ohne Plan für später")
        tour, left = [0], set(range(1, n))
        length, foot = 0.0, None
        segs = VGroup()
        while left:
            u = tour[-1]
            cand = VGroup(*[DashedLine(P[u], P[v], color=RIM, stroke_width=2, dash_length=0.08) for v in left])
            v = min(left, key=lambda k: np.hypot(pts[u][0] - pts[k][0], pts[u][1] - pts[k][1]))
            seg = Line(P[u], P[v], color=INK, stroke_width=5)
            length += np.hypot(pts[u][0] - pts[v][0], pts[u][1] - pts[v][1])
            self.play(FadeIn(cand), run_time=0.35)
            self.play(FadeOut(cand), Create(seg), run_time=0.5)
            segs.add(seg)
            foot = footer(self, foot, f"bisher {km(length)} km")
            tour.append(v)
            left.remove(v)
        back = Line(P[tour[-1]], P[0], color=ROSE_LINE, stroke_width=5)
        length += np.hypot(pts[tour[-1]][0] - pts[0][0], pts[tour[-1]][1] - pts[0][1])
        self.play(Create(back), run_time=0.8)
        foot = footer(self, foot, f"Rückweg zum Bauhof: lang, weil die Heuristik nicht vorausplant ({km(length)} km)")
        self.wait(1.8)

        # optimal by trying every order (fixed start, each direction once)
        best = min(((0,) + p for p in itertools.permutations(range(1, n)) if p[0] < p[-1]),
                   key=lambda t: tour_len(t, pts))
        n_orders = sum(1 for p in itertools.permutations(range(1, n)) if p[0] < p[-1])
        assert abs(tour_len(tour, pts) - length) < 1e-9 and tour_len(best, pts) < length
        cap = caption(self, cap, "Zum Vergleich: die optimale Rundreise",
                      f"Alle {n_orders} Reihenfolgen durchprobiert")
        opt = VGroup(*[Line(P[best[i]], P[best[(i + 1) % n]], color=SAGE_LINE, stroke_width=7) for i in range(n)])
        self.play(segs.animate.set_stroke(opacity=0.25), back.animate.set_stroke(opacity=0.25), Create(opt), run_time=1.5)
        self.bring_to_front(hof, *sites)
        extra = round(100 * (length / tour_len(best, pts) - 1))
        footer(self, foot, f"Heuristik {km(length)} km, optimal {km(tour_len(best, pts))} km: {extra} % länger, aber sofort fertig")
        self.wait(3)
