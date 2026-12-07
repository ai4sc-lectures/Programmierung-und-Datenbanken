"""Manim scene for the slide "Abfangen im Aufrufstapel" (07a_Exceptions.qmdx).

Same example as the slide "Exceptions steigen im Aufrufstapel auf": fakultaet_sicher(21) calls
factorial_recursiv(21) inside try. Every recursive call pushes a frame (depth 3 to 19 are collapsed
into one bar). In the 21st call depth > 20 holds and a RecursionError is raised. It leaves the
frames one by one (none of them has an except) until fakultaet_sicher() catches it and returns
"Abgefangen: Recursion zu tief". Layout as in call_frames.py (06a_Funktionen): code left with the
active line highlighted, call stack right, top = active frame.
Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css).

Render, from the lectures/ directory:

    manim/render.sh manim/exception_recursion.py ExceptionRecursion 1200,760 images/07a_Exceptions/manim_exception_recursion.mp4

Still for PDF/Typst (frame at 9.2 s, the raise with the full stack):

    ffmpeg -y -loglevel error -ss 9.2 -i images/07a_Exceptions/manim_exception_recursion.mp4 -frames:v 1 -update 1 images/07a_Exceptions/manim_exception_recursion_last.png
"""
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
BUBBLE = "#F1EEE4"    # surface-raised
ORANGE = "#E3A878"
RED = "#C58E89"
RED_LINE = "#B7726C"
GREEN = "#A9C5A0"
FONT = "Helvetica Neue"
MONO = "Menlo"


def T(text, size=24, color=INK, font=FONT, **kw):
    return Text(text, font=font, font_size=size * 2, color=color, **kw).scale(0.5)


CODE = [
    (0, "def factorial_recursiv(x, depth=1):"),
    (1, "if depth > 20:"),
    (2, 'raise RecursionError("Recursion zu tief")'),
    (1, "if x > 1:"),
    (2, "return x * factorial_recursiv(x-1, depth+1)"),
    (1, "else:"),
    (2, "return 1"),
    (0, ""),
    (0, "def fakultaet_sicher(x):"),
    (1, "try:"),
    (2, "return factorial_recursiv(x)"),
    (1, "except RecursionError as e:"),
    (2, 'return f"Abgefangen: {e}"'),
    (0, ""),
    (0, "fakultaet_sicher(21)"),
]
L_RAISE, L_CALL, L_TRY, L_TRYCALL, L_EXCEPT, L_RETURN, L_MAIN = 2, 4, 9, 10, 11, 12, 14
LINE_H = 0.355
CODE_X = -5.75
CODE_TOP = 2.75
CODE_SIZE = 15

SX, SW, BAR_H, STEP, BOTTOM = 3.3, 4.5, 0.54, 0.64, -2.35


def bar(label, fill, y, dashed=False, color=INK):
    if dashed:
        box = DashedVMobject(Rectangle(width=SW, height=BAR_H, color=MUTED, stroke_width=2.5), num_dashes=40)
        bg = Rectangle(width=SW, height=BAR_H, stroke_width=0, fill_color=fill, fill_opacity=1)
        box = VGroup(bg, box).move_to([SX, y, 0])
    else:
        box = Rectangle(width=SW, height=BAR_H, color=INK, stroke_width=3, fill_color=fill, fill_opacity=1).move_to([SX, y, 0])
    text = T(label, 16, color, font=MONO).move_to([SX - SW / 2 + 0.22, y, 0], aligned_edge=LEFT)
    return VGroup(box, text)


def fill(frame, color):
    box = frame[0]
    target = box[0] if isinstance(box, VGroup) else box
    return target.animate.set_fill(color, opacity=1)


def curved_arrow(y_from, y_to):
    x = SX + SW / 2 + 0.05
    return CurvedArrow([x, y_from, 0], [x, y_to, 0], angle=-PI * 0.9, color=RED_LINE, stroke_width=6, tip_length=0.2)


class ExceptionRecursion(RaggedScene):
    def construct(self):
        # code listing on the left
        lines = []
        for k, (indent, text) in enumerate(CODE):
            if not text:
                lines.append(None)
                continue
            t = T(text, CODE_SIZE, INK, font=MONO).move_to(
                [CODE_X + 0.36 * indent, CODE_TOP - LINE_H * k, 0], aligned_edge=LEFT)
            lines.append(t)
        code = VGroup(*[l for l in lines if l])
        width = code.width + 0.45
        panel = RoundedRectangle(corner_radius=0.05, width=width, height=LINE_H * len(CODE) + 0.3,
                                 color=RIM, stroke_width=1.5, fill_color=BUBBLE, fill_opacity=0.6)
        panel.move_to([CODE_X - 0.2 + width / 2, CODE_TOP - LINE_H * (len(CODE) - 1) / 2, 0])
        hl = Rectangle(width=width - 0.1, height=LINE_H, stroke_width=0, fill_color=BLUE, fill_opacity=0.45)
        hl.move_to([panel.get_center()[0], lines[L_MAIN].get_center()[1], 0])

        def go(k):
            return hl.animate.move_to([panel.get_center()[0], lines[k].get_center()[1], 0])

        stack_lab = T("Call Stack (oben = aktiver Frame)", 20, INK, weight=BOLD).move_to([SX, 3.25, 0])
        cap = None

        def caption(title, line=None):
            nonlocal cap
            g = VGroup(T(title, 21, INK, weight=BOLD), *([T(line, 18, MUTED)] if line else []))
            g.arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([CODE_X, -3.2, 0], aligned_edge=LEFT)
            anims = [FadeIn(g)] + ([FadeOut(cap)] if cap else [])
            cap = g
            return anims

        names = ["<module>", "fakultaet_sicher(21)",
                 "factorial_recursiv(21, depth=1)", "factorial_recursiv(20, depth=2)",
                 None,
                 "factorial_recursiv(2, depth=20)", "factorial_recursiv(1, depth=21)"]
        ys = [BOTTOM + STEP * i for i in range(len(names))]
        frames = [bar(n, BUBBLE, ys[i]) if n else bar("⋮  17 Frames: depth=3 … 19", BUBBLE, ys[i], dashed=True, color=MUTED)
                  for i, n in enumerate(names)]

        def push(i):
            return FadeIn(frames[i], shift=DOWN * 0.3)

        self.play(FadeIn(panel), FadeIn(code), FadeIn(stack_lab), run_time=0.8)
        self.play(push(0), *caption("Programmstart", "Der Frame <module> gehört zum Hauptprogramm"), run_time=0.7)
        self.wait(0.4)

        # fakultaet_sicher(21) and the try block
        self.play(FadeIn(hl), run_time=0.4)
        self.play(push(1), fill(frames[1], YELLOW), *caption("Aufruf fakultaet_sicher(21)", "Neuer Frame auf dem Stack"), run_time=0.7)
        self.play(go(L_TRY), run_time=0.4)
        self.play(go(L_TRYCALL), run_time=0.4)

        # the recursion fills the stack
        self.play(fill(frames[1], BUBBLE), push(2), fill(frames[2], YELLOW), go(L_CALL),
                  *caption("Aufruf factorial_recursiv(21) im try-Block", "Jeder rekursive Aufruf legt einen weiteren Frame an"), run_time=0.7)
        for i in range(3, len(frames)):
            self.play(fill(frames[i - 1], BUBBLE), push(i),
                      *([fill(frames[i], YELLOW)] if names[i] else []), run_time=0.45 if names[i] else 0.6)
        self.wait(0.3)

        # depth = 21: the guard clause raises
        self.play(go(1), run_time=0.4)
        self.play(go(L_RAISE), run_time=0.4)
        exc = bar("RecursionError", ORANGE, ys[-1] + STEP)
        self.play(FadeIn(exc, shift=DOWN * 0.3), *caption("depth = 21 > 20: raise RecursionError", "Der Programmablauf wird unterbrochen"), run_time=0.8)
        self.wait(0.8)

        # the exception leaves every frame without except
        self.play(go(L_CALL), run_time=0.4)
        for i in range(len(frames) - 1, 2, -1):
            arrow = curved_arrow(ys[i], ys[i - 1])
            if names[i]:
                head = f"{names[i].split('(')[0]}(…, depth={names[i].split('=')[1]} bricht ab"
            else:
                head = "17 weitere Frames brechen ab"
            self.play(Create(arrow), fill(frames[i], RED), run_time=0.4)
            self.play(FadeOut(frames[i], shift=UP * 0.2), exc.animate.move_to([SX, ys[i], 0]), FadeOut(arrow),
                      *caption(head, "Kein except: die Exception geht an den Aufrufer weiter"), run_time=0.55)
        arrow = curved_arrow(ys[2], ys[1])
        self.play(Create(arrow), fill(frames[2], RED), run_time=0.4)
        self.play(FadeOut(frames[2], shift=UP * 0.2), exc.animate.move_to([SX, ys[2], 0]), FadeOut(arrow), go(L_TRYCALL),
                  *caption("factorial_recursiv(…, depth=1) bricht ab", "Die Exception erreicht den try-Block in fakultaet_sicher()"), run_time=0.6)
        self.wait(0.4)

        # caught in fakultaet_sicher()
        arrow = curved_arrow(ys[2], ys[1])
        self.play(Create(arrow), go(L_EXCEPT), run_time=0.5)
        self.play(FadeOut(arrow), FadeOut(exc), fill(frames[1], GREEN),
                  *caption("except RecursionError fängt die Exception ab", "Der Frame von fakultaet_sicher() bleibt erhalten"), run_time=0.8)
        self.wait(0.8)
        self.play(go(L_RETURN), *caption("fakultaet_sicher(21) gibt zurück:", "'Abgefangen: Recursion zu tief', das Programm läuft weiter"), run_time=0.7)
        self.wait(3)
