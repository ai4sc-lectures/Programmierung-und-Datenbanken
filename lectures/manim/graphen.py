"""Manim scenes for 10a_Graphprobleme.qmdx.

Style after the reference slides: outline circles as nodes, thin muted edges, the weight sits in a
gap of its edge, results are drawn dark and thick over the faint network.
Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css).

The town network (STADT) is the same graph as in the networkx cells of the deck: node names and
travel times ("zeit", minutes) must stay identical. BFS layers, DFS order and Dijkstra steps are
computed with networkx at build time, not hard-coded.

Render, from the lectures/ directory:

    manim/render.sh manim/graphen.py NetzGraph 1200,760 images/10a_Graphprobleme/manim_netz_graph.mp4
    manim/render.sh manim/graphen.py BFS 1200,760 images/10a_Graphprobleme/manim_bfs.mp4
    manim/render.sh manim/graphen.py DFS 1200,760 images/10a_Graphprobleme/manim_dfs.mp4
    manim/render.sh manim/graphen.py Dijkstra 1200,760 images/10a_Graphprobleme/manim_dijkstra.mp4

Still for PDF/Typst (last frame), e.g.:

    uv run --with manim manim -s -qh --resolution 1200,760 --media_dir <scratch> manim/graphen.py Dijkstra
"""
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
FONT = "Helvetica Neue"
MONO = "Menlo"
R = 0.3            # node radius


def T(text, size=24, color=INK, font=FONT, **kw):
    return Text(text, font=font, font_size=size * 2, color=color, **kw).scale(0.5)


# --- town network: evacuation from the school to the assembly point --------------------------------
STADT_POS = {
    "Schule": (-5.0, -0.05), "Markt": (-2.6, 1.65), "Park": (-2.8, -1.55), "Brücke": (0.0, 0.1),
    "Kirche": (-0.3, -2.2), "Hafen": (2.4, -1.5), "Bahnhof": (2.6, 1.65), "Sammelplatz": (4.75, 0.05),
}
STADT_KANTEN = [
    ("Schule", "Markt", 4), ("Schule", "Park", 2), ("Schule", "Brücke", 12), ("Markt", "Brücke", 5),
    ("Markt", "Bahnhof", 9), ("Park", "Brücke", 6), ("Park", "Kirche", 3), ("Kirche", "Hafen", 1),
    ("Brücke", "Bahnhof", 8), ("Brücke", "Hafen", 10), ("Brücke", "Sammelplatz", 13),
    ("Bahnhof", "Sammelplatz", 11), ("Hafen", "Sammelplatz", 14),
]
# where the node name sits, relative to the node
STADT_NAME = {"Markt": UP, "Bahnhof": UP, "Kirche": DOWN, "Hafen": DOWN, "Park": DOWN,
              "Schule": DOWN, "Brücke": UP, "Sammelplatz": DOWN}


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
            if k == "Sammelplatz":          # keep the name off the edge from Hafen
                self.names[k].shift(RIGHT * 0.35)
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
        streets = VGroup(*[Line(net.pos[u], net.pos[v], color=STREET, stroke_width=26)
                           for u, v, _ in STADT_KANTEN])
        plaza = VGroup(*[Dot(net.pos[k], radius=0.22, color=STREET) for k in net.pos])
        cap = caption(self, None, "Stadtplan", "Straßen verbinden Orte")
        self.play(FadeIn(streets), FadeIn(plaza), *[FadeIn(n) for n in net.names.values()], run_time=1.2)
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
        footer(self, None, "8 Knoten, 13 Kanten, jede Kante mit Gewicht")
        self.wait(3)


class BFS(RaggedScene):
    """Breadth-first search from the harbour: the flood reaches the town layer by layer."""

    def construct(self):
        G = stadt()
        net = Net(STADT_POS, STADT_KANTEN, STADT_NAME, weights=False)
        self.add(*net.segs.values(), *net.nodes.values(), *net.names.values())
        cap = caption(self, None, "Breitensuche ab „Hafen“", "Hochwasser breitet sich Abschnitt für Abschnitt aus")
        layers = list(nx.bfs_layers(G, "Hafen"))
        layer_of = {n: i for i, l in enumerate(layers) for n in l}
        tree = list(nx.bfs_edges(G, "Hafen"))
        shades = [0.95, 0.65, 0.4]
        foot = None
        for i, layer in enumerate(layers):
            anims = []
            for n in layer:
                anims.append(net.nodes[n].animate.set_fill(BLUE, opacity=shades[i]).set_stroke(INK, width=3))
                anims.append(FadeIn(T(str(i), 20, INK, weight=BOLD).move_to(net.nodes[n])))
            for u, v in tree:
                if layer_of[v] == i:
                    anims.append(net.seg(u, v).animate.set_stroke(BLUE, width=8))
            names = ", ".join(sorted(layer))
            foot = footer(self, foot, f"Schicht {i}: {names}")
            self.play(*anims, run_time=1.0)
            self.wait(1.2)
        foot = footer(self, foot, "Zahl im Knoten = Anzahl Abschnitte bis zum Hafen (ohne Gewichte)")
        self.wait(3)


# --- pipe network for DFS: a closed valve cuts off a section ---------------------------------------
ROHR_POS = {
    "Werk": (-5.0, 0.0), "K1": (-3.1, 1.5), "K2": (-3.1, -1.5), "K3": (-1.0, 1.5), "K4": (-1.0, -1.5),
    "K5": (1.0, 0.0), "K6": (3.0, 1.5), "K7": (5.0, 0.0), "K8": (3.0, -1.5),
}
ROHR_KANTEN = [("Werk", "K1"), ("Werk", "K2"), ("K1", "K3"), ("K2", "K4"), ("K1", "K2"), ("K3", "K5"),
               ("K4", "K5"), ("K5", "K6"), ("K6", "K7"), ("K7", "K8"), ("K6", "K8")]
SCHIEBER = ("K5", "K6")          # closed valve


class DFS(RaggedScene):
    """Depth-first search from the waterworks: deep first, back on dead ends, unreachable part stays grey."""

    def construct(self):
        G = nx.Graph(ROHR_KANTEN)
        G.remove_edge(*SCHIEBER)
        net = Net(ROHR_POS, [(u, v, 0) for u, v in ROHR_KANTEN], {"Werk": DOWN}, weights=False)
        self.add(*net.segs.values(), *net.nodes.values(), *net.names.values())
        # closed valve: bow tie on the edge
        a, b = net.pos["K5"], net.pos["K6"]
        m = (a + b) / 2
        ang = np.arctan2(*(b - a)[1::-1])
        bow = VGroup(Triangle(fill_color=ROSE, fill_opacity=1, stroke_width=0).scale(0.17).rotate(-PI / 2),
                     Triangle(fill_color=ROSE, fill_opacity=1, stroke_width=0).scale(0.17).rotate(PI / 2))
        bow.arrange(RIGHT, buff=-0.04).rotate(ang).move_to(m)
        bow_lab = T("Schieber zu", 17, ROSE).next_to(bow, UL, buff=0.05)
        cap = caption(self, None, "Tiefensuche ab „Werk“", "Welche Knoten erreicht das Wasser?")
        self.play(FadeIn(bow), FadeIn(bow_lab), run_time=0.6)

        ring = Circle(R + 0.08, color=INK, stroke_width=5).move_to(net.pos["Werk"])
        order = 0
        foot = None
        for u, v, kind in nx.dfs_labeled_edges(G, "Werk"):
            if kind == "forward" and u == v:          # start node
                order += 1
                self.play(Create(ring), net.nodes[v].animate.set_fill(SAGE, opacity=0.85).set_stroke(INK),
                          FadeIn(T(str(order), 18, INK, weight=BOLD).move_to(net.nodes[v])), run_time=0.6)
                foot = footer(self, foot, "Folge einem Rohr, solange es unbesuchte Knoten gibt")
            elif kind == "forward":
                order += 1
                self.play(net.seg(u, v).animate.set_stroke(SAGE, width=8), ring.animate.move_to(net.pos[v]),
                          run_time=0.6)
                self.play(net.nodes[v].animate.set_fill(SAGE, opacity=0.85).set_stroke(INK),
                          FadeIn(T(str(order), 18, INK, weight=BOLD).move_to(net.nodes[v])), run_time=0.35)
            elif kind == "reverse" and u != v:
                if foot is not None and "Sackgasse" not in foot.text:
                    foot = footer(self, foot, "Sackgasse: zurück zum letzten Knoten mit offenem Rohr")
                self.play(ring.animate.move_to(net.pos[u]), run_time=0.4)
            # "nontree" edges lead to visited nodes: nothing to animate
        self.play(FadeOut(ring), run_time=0.3)
        lost = [n for n in ROHR_POS if n not in nx.node_connected_component(G, "Werk")]
        self.play(*[net.nodes[n].animate.set_stroke(ROSE, width=4) for n in lost], run_time=0.6)
        footer(self, foot, f"{order} Knoten erreicht, {', '.join(lost)} nicht versorgt: isolierter Abschnitt")
        self.wait(3)


class Dijkstra(RaggedScene):
    """Dijkstra from the school to the assembly point; at the end the fewest-steps (BFS) route for contrast."""

    TAG = {"Schule": UP * 0.62, "Markt": LEFT * 0.95, "Park": LEFT * 0.95, "Brücke": RIGHT * 0.62 + UP * 0.62,
           "Kirche": LEFT * 0.95, "Hafen": RIGHT * 0.95, "Bahnhof": RIGHT * 0.95, "Sammelplatz": UP * 0.62}

    def tag(self, k, text, color=MUTED):
        return T(text, 20, color, weight=BOLD).move_to(p3(STADT_POS[k]) + self.TAG[k])

    def construct(self):
        G = stadt()
        start, ziel = "Schule", "Sammelplatz"
        net = Net(STADT_POS, STADT_KANTEN, STADT_NAME)
        self.add(*net.segs.values(), *net.labels.values(), *net.nodes.values(), *net.names.values())
        cap = caption(self, None, "Dijkstra: Schule → Sammelplatz", "Zahl am Knoten = kürzeste bekannte Gehzeit")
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
                self.play(seg.animate.set_stroke(AMBER, width=7), run_time=0.3)
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    if v in pred:
                        self.play(net.seg(pred[v], v).animate.set_stroke(RIM, width=3), run_time=0.2)
                    pred[v] = u
                    new = self.tag(v, str(dist[v]), INK)
                    self.play(Transform(tags[v], new), seg.animate.set_stroke(BLUE, width=6), run_time=0.45)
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
        dashed = VGroup(*[DashedVMobject(s.copy().set_stroke(ROSE, width=6), num_dashes=7)
                          for a, b in zip(hops, hops[1:]) for s in net.seg(a, b)])
        t_bfs = nx.path_weight(G, hops, "zeit")
        self.play(Create(dashed), run_time=0.8)
        foot2 = T(f"BFS: {len(hops) - 1} Abschnitte, {t_bfs} min", 21, ROSE).move_to([2.8, -3.35, 0])
        self.play(foot.animate.move_to([-2.8, -3.35, 0]), FadeIn(foot2), run_time=0.5)
        self.wait(3)
