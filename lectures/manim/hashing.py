"""Manim scene for the slide on sets and hash values in 09b_Algorithmen.qmdx.

HashKlein: the deck values 12 6 3 9 18 15 21 are stored in 5 buckets (Fächer). The bucket is the
value modulo 5, a simplified model of the hash function Python uses for sets. 18 collides with 3
(bucket 3) and 21 with 6 (bucket 1). Then the scene searches 15 (one comparison, found), 4 (one
comparison, not contained) and 18 (two comparisons).

Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css).

Render, from the lectures/ directory:

    manim/render.sh manim/hashing.py HashKlein 1200,760 images/09b_Algorithmen/manim_hash_klein.mp4
    manim/render.sh manim/hashing.py DictKlein 1200,760 images/09b_Algorithmen/manim_dict_klein.mp4
"""
from manim import *
from ai4sc_style.manim_ragged import RaggedScene

config.frame_height = 7.6
config.frame_width = 12
config.background_color = "#F8F7F2"

INK = "#302F2B"
MUTED = "#68665E"
REST = "#CFCBBE"
BLUE = "#91B5CB"
YELLOW = "#FBE9A8"
ROSE = "#C58E89"
SAGE = "#8B9E87"
FONT = "Helvetica Neue"

VALUES = [12, 6, 3, 9, 18, 15, 21]
M = 5
CELL = 0.85


def T(text, size=24, color=INK, **kw):
    return Text(text, font=FONT, font_size=size * 2, color=color, **kw).scale(0.5)


def value_box(v, fill=YELLOW):
    box = Square(CELL, stroke_width=0, fill_color=fill, fill_opacity=1)
    return VGroup(box, T(str(v), 28, INK).move_to(box))


class HashKlein(RaggedScene):
    def construct(self):
        # buckets
        bx = [(-2.6 + 1.3 * k) for k in range(M)]
        b_y = 0.1
        buckets = VGroup()
        for k in range(M):
            frame = Rectangle(width=1.15, height=1.15, fill_color=BLUE, fill_opacity=0.35, stroke_width=0)
            frame.move_to([bx[k], b_y, 0])
            lab = T(f"Fach {k}", 20, MUTED).next_to(frame, UP, buff=0.14)
            buckets.add(VGroup(frame, lab))
        contents = {k: [] for k in range(M)}  # values stored per bucket, as mobjects

        def slot(k, i):
            # i-th value in bucket k: first one in the bucket, further ones below (chain)
            return np.array([bx[k], b_y - 1.25 * i, 0])

        cap = None

        def caption(text):
            nonlocal cap
            new = T(text, 26, INK, weight=BOLD).move_to([0, 3.1, 0])
            anims = [FadeIn(new)] + ([FadeOut(cap)] if cap else [])
            cap = new
            return anims

        cnt = None

        def counter(k):
            nonlocal cnt
            new = T(f"Vergleiche: {k}", 20, MUTED).move_to([-5.7, 2.45, 0], aligned_edge=LEFT)
            anims = [FadeIn(new)] + ([FadeOut(cnt)] if cnt else [])
            cnt = new
            return anims

        rule = T("Fach = Wert % 5", 22, MUTED).move_to([5.7, 2.45, 0], aligned_edge=RIGHT)
        self.play(FadeIn(buckets), FadeIn(rule), *caption("5 Fächer für die Werte eines Sets"), run_time=0.9)
        self.wait(0.8)

        def insert(v, fast=False):
            k = v % M
            box = value_box(v).move_to([0, 2.0, 0])
            if contents[k]:
                # collision: the bucket is already used, the new value goes below the existing one
                other = contents[k][0][0]
                self.play(FadeIn(box), *caption(f"Einfügen: {v} % 5 = {k} → Fach {k} ist schon belegt"), run_time=0.6)
                self.wait(0.8)
                self.play(box.animate.move_to(slot(k, len(contents[k]))),
                          *caption(f"Kollision: {v} kommt unter die {other} in Fach {k}"), run_time=0.9)
                self.play(box[0].animate.set_fill(BLUE), run_time=0.25)
                contents[k].append((v, box))
                self.wait(1.2)
                return
            self.play(FadeIn(box), *caption(f"Einfügen: {v} % 5 = {k} → Fach {k}"), run_time=0.3 if fast else 0.5)
            self.play(box.animate.move_to(slot(k, len(contents[k]))), run_time=0.5 if fast else 0.8)
            self.play(box[0].animate.set_fill(BLUE), run_time=0.25)
            contents[k].append((v, box))
            self.wait(0.15 if fast else 0.6)

        for i, v in enumerate(VALUES):
            insert(v, fast=i >= 3)
        self.wait(0.8)

        def search(v):
            k = v % M
            probe = value_box(v, ROSE).move_to([0, 2.0, 0])
            self.play(FadeIn(probe), *caption(f"Suche {v}: {v} % 5 = {k} → nur Fach {k} ansehen"),
                      *counter(0), run_time=0.6)
            self.wait(0.6)
            n = 0
            found = False
            for i, (w, box) in enumerate(contents[k]):
                n += 1
                # above the bucket for its first value, right of the chain for further values
                spot = slot(k, 0) + UP * 1.55 if i == 0 else slot(k, i) + RIGHT * 1.05
                self.play(probe.animate.move_to(spot), run_time=0.7)
                ring = Square(CELL + 0.16, color=SAGE, stroke_width=6).move_to(box)
                if w == v:
                    self.play(Create(ring), *caption(f"{v} = {w} → gefunden"), *counter(n), run_time=0.6)
                    self.play(box[0].animate.set_fill(SAGE), FadeOut(ring), run_time=0.4)
                    found = True
                    break
                self.play(Create(ring), *caption(f"{v} ≠ {w}"), *counter(n), run_time=0.6)
                self.play(FadeOut(ring), run_time=0.3)
            if not found:
                self.play(*caption(f"Fach {k} enthält keine {v} → nicht im Set"), run_time=0.6)
            self.wait(1.4)
            self.play(FadeOut(probe), *[b[0].animate.set_fill(BLUE) for _, b in contents[k]], run_time=0.4)

        search(15)
        search(4)
        search(18)
        self.play(*caption("Meist 1 Vergleich, bei Kollisionen wenige mehr"), run_time=0.6)
        self.wait(3)


# --------------------------------------------------------------------------------------
# DictKlein: a dict stores key and value in the bucket of the key
# --------------------------------------------------------------------------------------

# Rostock construction sites (opendata-hro.de, dataset "Baustellen", CC0, retrieved 2026-11-29):
# key = record _id, value = duration in calendar days (Bauende - Baubeginn + 1)
DAUER = {12: 335, 6: 1, 3: 125, 9: 88, 18: 19, 15: 1, 21: 8}


def pair_box(k, v, key_fill=YELLOW, val_fill="#FFFFFF"):
    kb = Square(CELL, stroke_width=0, fill_color=key_fill, fill_opacity=1)
    vb = Square(CELL, stroke_width=0, fill_color=val_fill, fill_opacity=1).next_to(kb, RIGHT, buff=0.04)
    return VGroup(VGroup(kb, T(str(k), 28, INK).move_to(kb)), VGroup(vb, T(str(v), 28, INK).move_to(vb)))


class DictKlein(RaggedScene):
    """Render: manim/render.sh manim/hashing.py DictKlein 1200,760 images/09b_Algorithmen/manim_dict_klein.mp4"""

    def construct(self):
        bx = [(-4.0 + 2.0 * k) for k in range(M)]
        b_y = 0.1
        buckets = VGroup()
        for k in range(M):
            frame = Rectangle(width=1.95, height=1.15, fill_color=BLUE, fill_opacity=0.35, stroke_width=0)
            frame.move_to([bx[k], b_y, 0])
            lab = T(f"Fach {k}", 20, MUTED).next_to(frame, UP, buff=0.14)
            buckets.add(VGroup(frame, lab))
        contents = {k: [] for k in range(M)}

        def slot(k, i):
            return np.array([bx[k], b_y - 1.25 * i, 0])

        cap = None

        def caption(text):
            nonlocal cap
            new = T(text, 26, INK, weight=BOLD).move_to([0, 3.1, 0])
            anims = [FadeIn(new)] + ([FadeOut(cap)] if cap else [])
            cap = new
            return anims

        cnt = None

        def counter(n):
            nonlocal cnt
            new = T(f"Vergleiche: {n}", 20, MUTED).move_to([-5.7, 2.45, 0], aligned_edge=LEFT)
            anims = [FadeIn(new)] + ([FadeOut(cnt)] if cnt else [])
            cnt = new
            return anims

        rule = T("Fach = Schlüssel % 5", 22, MUTED).move_to([5.7, 2.45, 0], aligned_edge=RIGHT)
        head = VGroup(*[VGroup(Square(0.3, stroke_width=0, fill_color=c, fill_opacity=1), T(t, 18, MUTED)).arrange(RIGHT, buff=0.1)
                        for c, t in [(BLUE, "Schlüssel: Baustellen-Nr."), ("#FFFFFF", "Wert: Dauer in Tagen")]]).arrange(RIGHT, buff=0.5)
        head.move_to([0, -3.3, 0])
        self.play(FadeIn(buckets), FadeIn(rule), FadeIn(head), *caption("Dictionary: Baustelle → Dauer in Tagen"), run_time=0.9)
        self.wait(0.8)

        for i, (key, val) in enumerate(DAUER.items()):
            fast = i >= 3
            k = key % M
            box = pair_box(key, val).move_to([0, 2.0, 0])
            if contents[k]:
                other = contents[k][0][0]
                self.play(FadeIn(box), *caption(f"Baustelle {key} ({val} Tage): {key} % 5 = {k} → Fach {k} ist schon belegt"), run_time=0.6)
                self.wait(0.6)
                self.play(box.animate.move_to(slot(k, len(contents[k]))),
                          *caption(f"Kollision: Baustelle {key} kommt unter Baustelle {other}"), run_time=0.9)
                wait = 1.0
            else:
                self.play(FadeIn(box), *caption(f"Baustelle {key} dauert {val} Tage: {key} % 5 = {k} → Fach {k}"),
                          run_time=0.3 if fast else 0.5)
                self.play(box.animate.move_to(slot(k, len(contents[k]))), run_time=0.5 if fast else 0.8)
                wait = 0.15 if fast else 0.5
            self.play(box[0][0].animate.set_fill(BLUE), run_time=0.25)
            contents[k].append([key, box])
            self.wait(wait)
        self.wait(0.8)

        # lookup dauer[18]
        key = 18
        k = key % M
        probe = value_box(key, ROSE).move_to([0, 2.0, 0])
        self.play(FadeIn(probe), *caption(f"Wie lange dauert Baustelle {key}? {key} % 5 = {k} → nur Fach {k} prüfen"), *counter(0), run_time=0.6)
        self.wait(0.6)
        n = 0
        for i, (kk, box) in enumerate(contents[k]):
            n += 1
            spot = slot(k, 0) + UP * 1.55 if i == 0 else slot(k, i) + RIGHT * 1.45
            self.play(probe.animate.move_to(spot), run_time=0.7)
            ring = Square(CELL + 0.16, color=SAGE, stroke_width=6).move_to(box[0])
            if kk == key:
                self.play(Create(ring), *caption(f"Baustelle {key} gefunden → {DAUER[key]} Tage"), *counter(n), run_time=0.6)
                self.play(box[1][0].animate.set_fill(SAGE), FadeOut(ring), run_time=0.4)
                break
            self.play(Create(ring), *caption(f"Baustelle {kk}, nicht {key} → weiter"), *counter(n), run_time=0.6)
            self.play(FadeOut(ring), run_time=0.3)
        self.wait(1.6)
        self.play(FadeOut(probe), box[1][0].animate.set_fill("#FFFFFF"), run_time=0.4)

        # update dauer[15] = 12: key exists, only the value changes
        key, new_val = 15, 2  # example: the site is extended by one day
        k = key % M
        probe = value_box(key, ROSE).move_to([0, 2.0, 0])
        self.play(FadeIn(probe), *caption(f"Baustelle {key} wird verlängert auf {new_val} Tage: {key} % 5 = {k} → Fach {k}"), *counter(0), run_time=0.6)
        self.play(probe.animate.move_to(slot(k, 0) + UP * 1.55), run_time=0.7)
        kk, box = contents[k][0]
        ring = Square(CELL + 0.16, color=SAGE, stroke_width=6).move_to(box[0])
        self.play(Create(ring), *caption(f"Baustelle {key} gibt es schon → nur die Dauer wird ersetzt"), *counter(1), run_time=0.6)
        new_v = VGroup(box[1][0].copy().set_fill(SAGE), T(str(new_val), 28, INK).move_to(box[1][0]))
        self.play(Transform(box[1], new_v), FadeOut(ring), run_time=0.8)
        self.wait(1.6)
        self.play(FadeOut(probe), box[1][0].animate.set_fill("#FFFFFF"),
                  *caption("Schlüssel suchen wie im Set, der Wert steht direkt daneben"), run_time=0.6)
        self.wait(3)
