"""Manim scene for the slide on sets and hash values in 09b_Algorithmen.qmdx.

HashKlein: the deck values 12 6 3 9 18 15 21 are stored in 5 buckets (Fächer). The bucket is the
value modulo 5, a simplified model of the hash function Python uses for sets. 18 collides with 3
(bucket 3) and 21 with 6 (bucket 1). Then the scene searches 15 (one comparison, found), 4 (one
comparison, not contained) and 18 (two comparisons).

Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css).

Render, from the lectures/ directory:

    manim/render.sh manim/hashing.py HashKlein 1200,760 images/09b_Algorithmen/manim_hash_klein.mp4
    manim/render.sh manim/hashing.py DictKlein 1200,760 images/09b_Algorithmen/manim_dict_klein.mp4

Still for PDF/Typst (last frame) DictKlein:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/hashing.py DictKlein
    cp <scratchpad>/images/hashing/DictKlein_ManimCE_*.png images/09b_Algorithmen/manim_dict_klein_last.png

Still for PDF/Typst (last frame) HashKlein:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/hashing.py HashKlein
    cp <scratchpad>/images/hashing/HashKlein_ManimCE_*.png images/09b_Algorithmen/manim_hash_klein_last.png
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
YELLOW = "#E7D6A8"
ROSE = "#C58E89"
SAGE = "#8B9E87"
SAGE_LINE = "#748A70"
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
                ring = Square(CELL + 0.16, color=SAGE_LINE, stroke_width=6).move_to(box)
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
# DictKlein: the dict from the slide, street names as keys
# --------------------------------------------------------------------------------------

# Rostock construction sites (opendata-hro.de, dataset "Baustellen", CC0, retrieved 2026-11-29):
# street -> duration in calendar days (Bauende - Baubeginn + 1). Same dict as the code on the slide.
STRASSE = {"Klopstockstr.": 335, "Luisenstr.": 88, "Katerweg": 8}


def text_hash(text):
    """Simplified hash function for the animation: sum of the character codes."""
    return sum(ord(c) for c in text)


def entry_box(key, val, key_fill=YELLOW, val_fill="#FFFFFF"):
    kb = Rectangle(width=2.9, height=0.72, stroke_width=0, fill_color=key_fill, fill_opacity=1)
    vb = Rectangle(width=0.95, height=0.72, stroke_width=0, fill_color=val_fill, fill_opacity=1)
    vb.next_to(kb, RIGHT, buff=0.04)
    return VGroup(VGroup(kb, T(f'"{key}"', 22, INK).move_to(kb)), VGroup(vb, T(str(val), 24, INK).move_to(vb)))


class DictKlein(RaggedScene):
    """The dict from the slide: every street name goes through hash(), the number decides the bucket.

    Render: manim/render.sh manim/hashing.py DictKlein 1200,760 images/09b_Algorithmen/manim_dict_klein.mp4
    """

    def construct(self):
        # pipeline on top:  "Text"  →  hash( )  →  Zahl  →  % 5  →  Fach
        p_y = 2.05
        hbox = RoundedRectangle(corner_radius=0.15, width=1.9, height=0.9, stroke_width=0, fill_color=SAGE, fill_opacity=1)
        hbox.move_to([-0.6, p_y, 0])
        hlab = T("hash( )", 26, INK, weight=BOLD).move_to(hbox)
        arrow_in = Arrow([-3.0, p_y, 0], hbox.get_left(), buff=0.1, color=MUTED, stroke_width=4,
                         tip_length=0.2, max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)
        arrow_out = Arrow(hbox.get_right(), [1.6, p_y, 0], buff=0.1, color=MUTED, stroke_width=4,
                          tip_length=0.2, max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)
        text_pos = np.array([-4.5, p_y, 0])
        num_pos = np.array([2.45, p_y, 0])
        mod_pos = np.array([4.4, p_y, 0])

        # buckets as rows
        row_y = [1.0 - 0.88 * k for k in range(M)]
        x_first, step = -2.0, 4.05
        rows = VGroup()
        for k in range(M):
            band = Rectangle(width=9.6, height=0.78, fill_color=BLUE, fill_opacity=0.18, stroke_width=0)
            band.move_to([0.5, row_y[k], 0])
            rows.add(VGroup(band, T(f"Fach {k}", 20, MUTED).move_to([-5.15, row_y[k], 0])))
        contents = {k: [] for k in range(M)}

        def slot(k, i):
            return np.array([x_first + step * i, row_y[k], 0])

        cap = None

        def caption(text):
            nonlocal cap
            new = T(text, 24, INK, weight=BOLD).move_to([0, 3.25, 0])
            anims = [FadeIn(new)] + ([FadeOut(cap)] if cap else [])
            cap = new
            return anims

        def through_hash(key, fill, slow):
            """Text box → hash( ) → number → % 5 → bucket; returns (text box, number, mod label, bucket)."""
            h = text_hash(key)
            k = h % M
            tb = VGroup(Rectangle(width=2.9, height=0.66, stroke_width=0, fill_color=fill, fill_opacity=1))
            tb.add(T(f'"{key}"', 22, INK).move_to(tb[0]))
            tb.move_to(text_pos)
            self.play(FadeIn(tb), run_time=0.4)
            ghost = tb.copy()
            self.play(ghost.animate.scale(0.3).move_to(hbox).set_opacity(0), Indicate(hbox, color=SAGE, scale_factor=1.12),
                      run_time=0.8 if slow else 0.5)
            num = T(str(h), 28, INK, weight=BOLD).move_to(num_pos)
            self.play(FadeIn(num, shift=RIGHT * 0.4), run_time=0.5 if slow else 0.3)
            mod = T(f"% 5 = {k}", 24, INK).move_to(mod_pos)
            self.play(FadeIn(mod), rows[k][0].animate.set_fill(opacity=0.55), run_time=0.5)
            self.remove(ghost)
            return tb, num, mod, k

        self.play(FadeIn(hbox), FadeIn(hlab), FadeIn(arrow_in), FadeIn(arrow_out), FadeIn(rows),
                  *caption("Auch Text hat einen Hashwert"), run_time=0.9)
        self.wait(0.8)

        for n, (key, val) in enumerate(STRASSE.items()):
            slow = n == 0
            self.play(*caption(f'strasse["{key}"] = {val}'), run_time=0.4)
            tb, num, mod, k = through_hash(key, YELLOW, slow)
            self.wait(1.2 if slow else 0.6)
            entry = entry_box(key, val).move_to(text_pos)
            self.remove(tb)
            self.add(entry)
            if contents[k]:
                other = contents[k][0][0]
                self.play(*caption(f'Fach {k} ist schon belegt von "{other}": Kollision'), run_time=0.5)
                self.wait(0.8)
            self.play(entry.animate.move_to(slot(k, len(contents[k]))), FadeOut(num), FadeOut(mod),
                      rows[k][0].animate.set_fill(opacity=0.18), run_time=0.9)
            self.play(entry[0][0].animate.set_fill(BLUE), run_time=0.25)
            contents[k].append([key, entry])
            self.wait(0.5)
        self.wait(0.6)

        # lookup
        key = "Luisenstr."
        self.play(*caption(f'strasse["{key}"]: Wie lange dauert die Baustelle?'), run_time=0.5)
        tb, num, mod, k = through_hash(key, ROSE, True)
        self.wait(1.0)
        self.play(*caption(f"Nur Fach {k} prüfen"), run_time=0.5)
        for i, (kk, entry) in enumerate(contents[k]):
            self.play(tb.animate.scale(0.8).move_to(slot(k, i) + UP * 0.72), run_time=0.7)
            ring = SurroundingRectangle(entry[0], color=SAGE_LINE, stroke_width=6, buff=0.05)
            if kk == key:
                self.play(Create(ring), *caption(f'"{kk}" gefunden: {STRASSE[key]} Tage'), run_time=0.6)
                self.play(entry[1][0].animate.set_fill(SAGE), FadeOut(ring), run_time=0.4)
                break
            self.play(Create(ring), *caption(f'"{kk}" ist es nicht, weiter'), run_time=0.6)
            self.play(FadeOut(ring), tb.animate.scale(1 / 0.8), run_time=0.3)
        self.wait(1.5)
        self.play(FadeOut(num), FadeOut(mod), FadeOut(tb), rows[k][0].animate.set_fill(opacity=0.18),
                  *caption("Text → hash( ) → Fach: nur dieses Fach wird durchsucht"), run_time=0.7)
        self.wait(3)
