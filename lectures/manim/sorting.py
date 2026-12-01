"""Manim scenes for the sorting and search slides in 09b_Algorithmen.qmdx.

Every algorithm gets two videos: a small example (the list 15 21 9 12 18 3 6, with captions
for every comparison) that explains the steps, and a larger example (50 random values, or 100
sorted values for the search) that shows how the algorithm behaves on more data. The steps follow
the Python code in the deck (bubbleSort, insertion_sort, quickSort, binary_search); the counters
count the comparisons the code makes.

Colours: grey = not yet touched, blue = current range / sorted part, amber = compared,
rose = pivot or key, sage = final position. A rose triangle marks the current position.
Palette: light "pastello" theme (_extensions/ai4sc-style/themes/color/pastello.css).

Render, from the lectures/ directory (scene → file):

    manim/render.sh manim/sorting.py BubbleKlein    1200,760 images/09b_Algorithmen/manim_bubble_klein.mp4
    manim/render.sh manim/sorting.py BubbleGross    1200,760 images/09b_Algorithmen/manim_bubble_gross.mp4
    manim/render.sh manim/sorting.py QuickKlein     1200,760 images/09b_Algorithmen/manim_quick_klein.mp4
    manim/render.sh manim/sorting.py QuickGross     1200,760 images/09b_Algorithmen/manim_quick_gross.mp4
    manim/render.sh manim/sorting.py InsertionKlein 1200,760 images/09b_Algorithmen/manim_insertion_klein.mp4
    manim/render.sh manim/sorting.py InsertionGross 1200,760 images/09b_Algorithmen/manim_insertion_gross.mp4
    manim/render.sh manim/sorting.py SortedGross    1200,760 images/09b_Algorithmen/manim_sorted_gross.mp4
    manim/render.sh manim/sorting.py BinaerKlein    1200,760 images/09b_Algorithmen/manim_binaer_klein.mp4
    manim/render.sh manim/sorting.py BinaerGross    1200,760 images/09b_Algorithmen/manim_binaer_gross.mp4

Still for PDF/Typst (last frame) BinaerGross:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/sorting.py BinaerGross
    cp <scratchpad>/images/sorting/BinaerGross_ManimCE_*.png images/09b_Algorithmen/manim_binaer_gross_last.png

Still for PDF/Typst (last frame) BinaerKlein:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/sorting.py BinaerKlein
    cp <scratchpad>/images/sorting/BinaerKlein_ManimCE_*.png images/09b_Algorithmen/manim_binaer_klein_last.png

Still for PDF/Typst (last frame) BubbleGross:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/sorting.py BubbleGross
    cp <scratchpad>/images/sorting/BubbleGross_ManimCE_*.png images/09b_Algorithmen/manim_bubble_gross_last.png

Still for PDF/Typst (last frame) BubbleKlein:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/sorting.py BubbleKlein
    cp <scratchpad>/images/sorting/BubbleKlein_ManimCE_*.png images/09b_Algorithmen/manim_bubble_klein_last.png

Still for PDF/Typst (last frame) InsertionGross:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/sorting.py InsertionGross
    cp <scratchpad>/images/sorting/InsertionGross_ManimCE_*.png images/09b_Algorithmen/manim_insertion_gross_last.png

Still for PDF/Typst (last frame) InsertionKlein:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/sorting.py InsertionKlein
    cp <scratchpad>/images/sorting/InsertionKlein_ManimCE_*.png images/09b_Algorithmen/manim_insertion_klein_last.png

Still for PDF/Typst (last frame) QuickGross:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/sorting.py QuickGross
    cp <scratchpad>/images/sorting/QuickGross_ManimCE_*.png images/09b_Algorithmen/manim_quick_gross_last.png

Still for PDF/Typst (last frame) QuickKlein:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/sorting.py QuickKlein
    cp <scratchpad>/images/sorting/QuickKlein_ManimCE_*.png images/09b_Algorithmen/manim_quick_klein_last.png

Still for PDF/Typst (last frame) SortVergleich:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/sorting.py SortVergleich
    cp <scratchpad>/images/sorting/SortVergleich_ManimCE_*.png images/09b_Algorithmen/manim_sort_vergleich_last.png

Still for PDF/Typst (last frame) SortedGross:

    uv run --with manim manim -s --resolution 1200,760 --media_dir <scratchpad> manim/sorting.py SortedGross
    cp <scratchpad>/images/sorting/SortedGross_ManimCE_*.png images/09b_Algorithmen/manim_sorted_gross_last.png
"""
import random

from manim import *
from ai4sc_style.manim_ragged import RaggedScene

config.frame_height = 7.6
config.frame_width = 12
config.background_color = "#F8F7F2"

INK = "#302F2B"
MUTED = "#68665E"
REST = "#CFCBBE"
BLUE = "#91B5CB"
AMBER = "#D6B65E"
ROSE = "#C58E89"
SAGE = "#8B9E87"
ROSE_LINE = "#B7726C"   # line tone: marker triangle, key line
FONT = "Helvetica Neue"

SMALL = [15, 21, 9, 12, 18, 3, 6]
N_LARGE = 50
SEED = 11


def T(text, size=24, color=INK, **kw):
    return Text(text, font=FONT, font_size=size * 2, color=color, **kw).scale(0.5)


def marker(x, y):
    return Triangle(fill_color=ROSE_LINE, fill_opacity=1, stroke_width=0).scale(0.13).move_to([x, y, 0])


def legend(items, y=-3.35):
    """items: list of (colour or 'marker', label)."""
    g = VGroup()
    for col, lab in items:
        sym = marker(0, 0) if col == "marker" else Square(0.22, fill_color=col, fill_opacity=1, stroke_width=0)
        g.add(VGroup(sym, T(lab, 17, MUTED)).arrange(RIGHT, buff=0.12))
    g.arrange(RIGHT, buff=0.45)
    if g.width > 11.4:  # six entries do not fit the frame width
        g.scale_to_fit_width(11.4)
    return g.move_to([0, y, 0])


# --------------------------------------------------------------------------------------
# algorithms as state sequences (ids = index into the value list)
# state: order (ids per slot), color {id: colour}, lift (ids raised), marker (slot or None),
#        caption, count (comparisons so far)
# --------------------------------------------------------------------------------------

def bubble_states(vals):
    a = list(range(len(vals)))
    n = len(a)
    done, cnt, wr = set(), 0, 0

    def st(m=None, cmp=(), cap=""):
        col = {i: (SAGE if i in done else REST) for i in a}
        for i in cmp:
            col[i] = AMBER
        return dict(order=a[:], color=col, lift=set(), marker=m, caption=cap, count=cnt, writes=wr)

    yield st(cap="Ausgangsliste")
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            cnt += 1
            x, y = vals[a[j]], vals[a[j + 1]]
            if x > y:
                yield st(j + 0.5, (a[j], a[j + 1]), f"{x} > {y} → tauschen")
                a[j], a[j + 1] = a[j + 1], a[j]
                wr += 2  # numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                yield st(j + 0.5, (a[j], a[j + 1]), f"{x} > {y} → tauschen")
            else:
                yield st(j + 0.5, (a[j], a[j + 1]), f"{x} ≤ {y} → bleibt")
        done.add(a[n - i - 1])
        yield st(cap=f"Durchlauf {i + 1} fertig: {vals[a[n - i - 1]]} steht am Ende")
    done.update(a)
    yield st(cap="Sortiert")


def insertion_states(vals):
    a = list(range(len(vals)))
    n = len(a)
    cnt = wr = 0

    def st(sorted_upto, key=None, m=None, cmp=(), cap="", final=False):
        col = {}
        for s, i in enumerate(a):
            col[i] = SAGE if final else (BLUE if s <= sorted_upto else REST)
        for i in cmp:
            col[i] = AMBER
        lift = set()
        if key is not None:
            col[key] = ROSE
            lift = {key}
        return dict(order=a[:], color=col, lift=lift, marker=m, caption=cap, count=cnt, writes=wr)

    yield st(0, cap="Ausgangsliste: der erste Wert bildet den sortierten Teil")
    for i in range(1, n):
        key = a[i]
        kv = vals[key]
        j = i - 1
        yield st(i - 1, key, i, cap=f"Schlüssel {kv} herausnehmen")
        while j >= 0:
            cnt += 1
            other = vals[a[j]]
            if kv < other:
                yield st(i - 1, key, j, (a[j],), f"{kv} < {other} → {other} rückt nach rechts")
                a[j], a[j + 1] = a[j + 1], a[j]
                wr += 1  # arr[j+1] = arr[j]
                yield st(i - 1, key, j, (a[j + 1],), f"{kv} < {other} → {other} rückt nach rechts")
                j -= 1
            else:
                yield st(i - 1, key, j + 1, (a[j],), f"{kv} ≥ {other} → hier einfügen")
                break
        if j < 0:
            yield st(i - 1, key, 0, cap=f"{kv} ist der kleinste Wert → ganz vorne einfügen")
        wr += 1  # arr[j+1] = key
        yield st(i, None, None, cap=f"{kv} eingefügt")
    yield st(n - 1, cap="Sortiert", final=True)


def quick_states(vals):
    a = list(range(len(vals)))
    done = set()
    cnt = [0]
    wr = [0]
    stack = []  # (lo, hi) of the active quickSort calls, outermost first

    def st(lo=0, hi=0, pivot=None, m=None, cmp=(), cap=""):
        col = {}
        for s, i in enumerate(a):
            col[i] = SAGE if i in done else (BLUE if lo <= s < hi else REST)
        for i in cmp:
            col[i] = AMBER
        if pivot is not None and pivot not in done:
            col[pivot] = ROSE
        return dict(order=a[:], color=col, lift=set(), marker=m, caption=cap, count=cnt[0], writes=wr[0],
                    ranges=stack[-2:])

    def rec(lo, hi):
        if hi - lo <= 1:
            done.update(a[lo:hi])
            return
        sub = a[lo:hi]
        p = sub[len(sub) // 2]
        pv = vals[p]
        stack.append((lo, hi))
        yield st(lo, hi, p, lo + len(sub) // 2, cap=f"Pivot {pv} (mittleres Element)")
        less, eq, gr = [], [], []
        rest = sub[:]  # not yet compared, in their original order
        for x in sub:
            rest.remove(x)
            xv = vals[x]
            if xv < pv:
                cnt[0] += 1
                less.append(x)
                word = "kleiner"
            elif xv == pv:
                cnt[0] += 2
                eq.append(x)
                word = "gleich"
            else:
                cnt[0] += 3
                gr.append(x)
                word = "größer"
            wr[0] += 1  # less/equal/greater.append(x)
            # the compared element moves straight into its group:
            # kleiner | gleich | noch nicht verglichen | größer
            a[lo:hi] = less + eq + rest + gr
            if x != p:
                yield st(lo, hi, p, a.index(x), (x,), f"{xv} ist {word} als {pv}")
        a[lo:hi] = less + eq + gr
        done.update(eq)
        yield st(lo, hi, None, None,
                 cap=f"kleiner {[vals[i] for i in less]} | gleich {[vals[i] for i in eq]} | größer {[vals[i] for i in gr]}")
        yield from rec(lo, lo + len(less))
        yield from rec(hi - len(gr), hi)
        # return quickSort(less) + equal + quickSort(greater): the first + copies less and equal
        # into a new list, the second + copies everything into the result list
        wr[0] += len(less) + len(eq) + len(sub)
        yield st(lo, hi, None, None, cap="Teillisten wieder zusammenfügen")
        stack.pop()

    yield st(cap="Ausgangsliste")
    yield from rec(0, len(a))
    done.update(a)
    yield st(cap="Sortiert")


def timsort_states(vals):
    """sorted() in CPython (Timsort) for fewer than 64 elements: find the initial ascending or
    descending run, then binary insertion sort. Makes the same comparisons as sorted()
    (checked against a counting __lt__ with Python 3.12)."""
    a = list(range(len(vals)))
    n = len(a)
    cnt = wr = 0

    def st(sorted_upto, key=None, m=None, cmp=(), final=False):
        col = {}
        for s_, i in enumerate(a):
            col[i] = SAGE if final else (BLUE if s_ < sorted_upto else REST)
        for i in cmp:
            col[i] = AMBER
        lift = set()
        if key is not None:
            col[key] = ROSE
            lift = {key}
        return dict(order=a[:], color=col, lift=lift, marker=m, caption="", count=cnt, writes=wr)

    yield st(0)
    # initial run
    cnt += 1
    if vals[a[1]] < vals[a[0]]:
        r = 2
        while r < n:
            cnt += 1
            yield st(r, m=r, cmp=(a[r], a[r - 1]))
            if not vals[a[r]] < vals[a[r - 1]]:
                break
            r += 1
        a[:r] = a[:r][::-1]
        wr += 2 * (r // 2)  # reverse_slice swaps in place
    else:
        r = 2
        while r < n:
            cnt += 1
            yield st(r, m=r, cmp=(a[r], a[r - 1]))
            if vals[a[r]] < vals[a[r - 1]]:
                break
            r += 1
    yield st(r)
    # binary insertion sort
    for i in range(r, n):
        key = a[i]
        yield st(i, key, i)
        lo, hi = 0, i
        while lo < hi:
            mid = (lo + hi) // 2
            cnt += 1
            yield st(i, key, mid, (a[mid],))
            if vals[key] < vals[a[mid]]:
                hi = mid
            else:
                lo = mid + 1
        a[lo + 1:i + 1] = a[lo:i]
        a[lo] = key
        wr += (i - lo) + 1  # for (p = start; p > l; --p) *p = *(p-1);  *l = pivot;
        yield st(i + 1, None, lo)
    yield st(n, final=True)


def bracket(xl, xr, y, color, width=3, tick=0.12, opacity=1.0):
    """Square bracket under a range of bars: horizontal line with two ticks pointing up."""
    return VGroup(Line([xl, y, 0], [xr, y, 0]), Line([xl, y, 0], [xl, y + tick, 0]),
                  Line([xr, y, 0], [xr, y + tick, 0])).set_stroke(color, width, opacity)


def range_brackets(ranges, xpos, half, y0, dy):
    """Brackets for the current (last) and the parent range; always two, invisible if missing."""
    out = VGroup()
    rs = list(ranges)[-2:]
    rs = [None] * (2 - len(rs)) + rs  # [parent, current]
    for k, r in enumerate(rs):
        current = k == 1
        y = y0 if current else y0 - dy
        if r is None:
            out.add(bracket(0, 0.001, y, MUTED, opacity=0))
        else:
            lo, hi = r
            out.add(bracket(xpos(lo) - half, xpos(hi - 1) + half, y, INK if current else MUTED,
                            width=3 if current else 2))
    return out


# --------------------------------------------------------------------------------------
# small example: labelled bars that move
# --------------------------------------------------------------------------------------

class SmallBars:
    def __init__(self, vals, spacing=1.25, width=0.85, base=-2.3, hmax=3.4):
        self.vals = vals
        self.n = len(vals)
        self.spacing, self.base, self.hmax = spacing, base, hmax
        vmax = max(vals)
        self.bars = []
        for v in vals:
            h = hmax * v / vmax
            rect = Rectangle(width=width, height=h, fill_color=REST, fill_opacity=1, stroke_width=0)
            lab = T(str(v), 24, INK)
            self.bars.append(VGroup(rect, lab))
        self.mark = marker(0, base - 0.3)

    def x(self, slot):
        return (slot - (self.n - 1) / 2) * self.spacing

    def place(self, bar, slot, lift):
        rect, lab = bar
        y = self.base + rect.height / 2 + (0.8 if lift else 0)
        rect.move_to([self.x(slot), y, 0])
        lab.next_to(rect, UP, buff=0.12)

    def init(self, state):
        for slot, i in enumerate(state["order"]):
            self.place(self.bars[i], slot, i in state["lift"])
            self.bars[i][0].set_fill(state["color"][i])
        return VGroup(*self.bars)

    def go(self, state):
        anims = []
        for slot, i in enumerate(state["order"]):
            bar = self.bars[i]
            bar.generate_target()
            self.place(bar.target, slot, i in state["lift"])
            bar.target[0].set_fill(state["color"][i])
            anims.append(MoveToTarget(bar))
        return anims


class SmallScene(RaggedScene):
    states = None
    items = None
    step = 0.55

    def construct(self):
        states = list(self.states(SMALL))
        bars = SmallBars(SMALL)
        self.add(bars.init(states[0]))
        cap = T(states[0]["caption"], 26, INK, weight=BOLD).move_to([0, 3.1, 0])
        cnt = T("Vergleiche: 0    Schreibzugriffe: 0", 20, MUTED).move_to([-5.7, 2.5, 0], aligned_edge=LEFT)
        self.add(cap, cnt, legend(self.items))
        brk = None
        if "ranges" in states[0]:
            def make_brk(st_):
                return range_brackets(st_["ranges"], bars.x, 0.48, bars.base - 0.68, 0.18)
            brk = make_brk(states[0])
            self.add(brk)
        self.wait(1.0)
        mark_on = False
        for s in states[1:]:
            anims = bars.go(s)
            new_cap = T(s["caption"], 26, INK, weight=BOLD).move_to([0, 3.1, 0])
            new_cnt = T(f"Vergleiche: {s['count']}    Schreibzugriffe: {s['writes']}", 20, MUTED).move_to([-5.7, 2.5, 0], aligned_edge=LEFT)
            anims += [FadeOut(cap), FadeIn(new_cap), FadeOut(cnt), FadeIn(new_cnt)]
            if brk is not None:
                anims.append(Transform(brk, make_brk(s)))
            if s["marker"] is not None:
                target = [bars.x(s["marker"]), bars.base - 0.3, 0]
                if mark_on:
                    anims.append(bars.mark.animate.move_to(target))
                else:
                    bars.mark.move_to(target)
                    anims.append(FadeIn(bars.mark))
                    mark_on = True
            elif mark_on:
                anims.append(FadeOut(bars.mark))
                mark_on = False
            self.play(*anims, run_time=self.step)
            cap, cnt = new_cap, new_cnt
            self.wait(0.35)
        self.wait(3)


# --------------------------------------------------------------------------------------
# large example: many bars, redrawn per state
# --------------------------------------------------------------------------------------

class LargeScene(Scene):  # thin bars: no ragged filter (AGENTS.md)
    states = None
    items = None
    title = f"{N_LARGE} Zufallswerte"
    max_time = 36
    per_state = 1 / 50

    def construct(self):
        rng = random.Random(SEED)
        vals = rng.sample(range(5, 200), N_LARGE)
        states = list(self.states(vals))
        n = len(vals)
        x0, x1, base, hmax = -5.3, 5.3, -2.5, 5.0
        sp = (x1 - x0) / (n - 1)
        w = sp * 0.62
        vmax = max(vals)
        t = ValueTracker(0)

        def draw():
            s = states[min(int(t.get_value()), len(states) - 1)]
            g = VGroup()
            for slot, i in enumerate(s["order"]):
                h = hmax * vals[i] / vmax
                g.add(Rectangle(width=w, height=h, fill_color=s["color"][i], fill_opacity=1, stroke_width=0)
                      .move_to([x0 + slot * sp, base + h / 2 + (0.35 if i in s["lift"] else 0), 0]))
            if s["marker"] is not None:
                g.add(marker(x0 + s["marker"] * sp, base - 0.25))
            if "ranges" in s:
                g.add(range_brackets(s["ranges"], lambda k: x0 + k * sp, w * 0.8, base - 0.45, 0.16))
            g.add(T(f"Vergleiche: {s['count']}    Schreibzugriffe: {s['writes']}", 22, INK).move_to([-5.7, 3.3, 0], aligned_edge=LEFT))
            return g

        self.add(T(self.title, 22, MUTED, weight=BOLD).move_to([5.7, 3.3, 0], aligned_edge=RIGHT))
        self.add(legend(self.items))
        self.add(always_redraw(draw))
        self.wait(1.0)
        run = min(self.max_time, max(8, len(states) * self.per_state))
        self.play(t.animate.set_value(len(states) - 1), run_time=run, rate_func=linear)
        self.wait(3)


BUBBLE_ITEMS = [("marker", "aktuelle Position"), (AMBER, "verglichen"), (SAGE, "fertig sortiert"), (REST, "übrige")]
INSERTION_ITEMS = [("marker", "Einfügeposition"), (ROSE, "Schlüssel"), (AMBER, "verglichen"),
                   (BLUE, "sortierter Teil"), (SAGE, "fertig sortiert"), (REST, "übrige")]
QUICK_ITEMS = [("marker", "aktuelle Position"), (ROSE, "Pivot"), (AMBER, "verglichen"), (BLUE, "aktuelle Teilliste"),
               (SAGE, "fertig sortiert"), (REST, "noch zu sortieren")]


class BubbleKlein(SmallScene):
    states = staticmethod(bubble_states)
    items = BUBBLE_ITEMS
    step = 0.45


class BubbleGross(LargeScene):
    states = staticmethod(bubble_states)
    items = BUBBLE_ITEMS


class InsertionKlein(SmallScene):
    states = staticmethod(insertion_states)
    items = INSERTION_ITEMS


class InsertionGross(LargeScene):
    states = staticmethod(insertion_states)
    items = INSERTION_ITEMS


class QuickKlein(SmallScene):
    states = staticmethod(quick_states)
    items = QUICK_ITEMS


class QuickGross(LargeScene):
    states = staticmethod(quick_states)
    items = QUICK_ITEMS
    per_state = 1 / 18


class SortedGross(LargeScene):
    """sorted() on the same 50 values: binary insertion sort, 222 comparisons."""
    states = staticmethod(timsort_states)
    items = [("marker", "Vergleichsposition"), (ROSE, "Schlüssel"), (AMBER, "verglichen"),
             (BLUE, "sortierter Teil"), (SAGE, "fertig sortiert"), (REST, "noch zu sortieren")]
    per_state = 1 / 12
    title = f"sorted(): {N_LARGE} Zufallswerte"


# --------------------------------------------------------------------------------------
# binary search
# --------------------------------------------------------------------------------------

SEARCH = [3, 6, 9, 12, 15, 18, 21]  # the deck values, sorted
KEY = 15


def binary_steps(vals, key):
    """(low, mid, high, result) per comparison, as in binary_search from the deck."""
    low, high = 0, len(vals) - 1
    out = []
    while low <= high:
        mid = low + (high - low) // 2
        v = vals[mid]
        if v == key:
            out.append((low, mid, high, "gefunden"))
            return out
        elif v > key:
            out.append((low, mid, high, "links"))
            high = mid - 1
        else:
            out.append((low, mid, high, "rechts"))
            low = mid + 1
    return out


class BinaerKlein(RaggedScene):
    def construct(self):
        bars = SmallBars(SEARCH, hmax=3.4)
        n = len(SEARCH)
        state = dict(order=list(range(n)), color={i: BLUE for i in range(n)}, lift=set())
        self.add(bars.init(state))
        yk = bars.base + bars.hmax * KEY / max(SEARCH)
        line = DashedLine([bars.x(-0.6), yk, 0], [bars.x(n - 0.4), yk, 0], color=ROSE_LINE, stroke_width=3)
        klab = T(f"Suche {KEY}", 20, INK).next_to(line, UP, buff=0.08, aligned_edge=LEFT)
        cap = T("Sortierte Liste, gesucht wird 15", 26, INK, weight=BOLD).move_to([0, 3.1, 0])
        cnt = T("Vergleiche: 0", 20, MUTED).move_to([-5.7, 2.5, 0], aligned_edge=LEFT)
        items = [("marker", "Mitte"), (AMBER, "verglichen"), (BLUE, "Suchbereich"), (SAGE, "gefunden"), (REST, "ausgeschlossen")]
        self.add(cap, cnt, legend(items))
        self.play(Create(line), FadeIn(klab), run_time=0.8)
        self.wait(0.8)
        first = True
        for k, (lo, mid, hi, res) in enumerate(binary_steps(SEARCH, KEY), start=1):
            v = SEARCH[mid]
            col = {i: (BLUE if lo <= i <= hi else REST) for i in range(n)}
            col[mid] = AMBER
            s = dict(order=list(range(n)), color=col, lift=set())
            if res == "gefunden":
                text = f"{KEY} = {v} → gefunden"
            elif res == "links":
                text = f"{KEY} < {v} → links weiter"
            else:
                text = f"{KEY} > {v} → rechts weiter"
            new_cap = T(f"Bereich {SEARCH[lo]} … {SEARCH[hi]}, Mitte {v}", 26, INK, weight=BOLD).move_to([0, 3.1, 0])
            new_cnt = T(f"Vergleiche: {k}", 20, MUTED).move_to([-5.7, 2.5, 0], aligned_edge=LEFT)
            target = [bars.x(mid), bars.base - 0.3, 0]
            anims = bars.go(s) + [FadeOut(cap), FadeIn(new_cap), FadeOut(cnt), FadeIn(new_cnt)]
            if first:
                bars.mark.move_to(target)
                anims.append(FadeIn(bars.mark))
                first = False
            else:
                anims.append(bars.mark.animate.move_to(target))
            self.play(*anims, run_time=0.7)
            cap, cnt = new_cap, new_cnt
            self.wait(0.8)
            res_cap = T(text, 26, INK, weight=BOLD).move_to([0, 3.1, 0])
            self.play(FadeOut(cap), FadeIn(res_cap), run_time=0.4)
            cap = res_cap
            if res == "gefunden":
                col = {i: REST for i in range(n)}
                col[mid] = SAGE
                self.play(*bars.go(dict(order=list(range(n)), color=col, lift=set())), run_time=0.6)
            self.wait(0.9)
        self.wait(3)


class BinaerGross(Scene):  # thin bars: no ragged filter (AGENTS.md)
    """Linear search, binary search and a set (hash) on the same 100 sorted values, one comparison per step."""

    def construct(self):
        rng = random.Random(SEED)
        vals = sorted(rng.sample(range(5, 1000), 100))
        target_idx = 73
        key = vals[target_idx]
        n = len(vals)
        bsteps = binary_steps(vals, key)
        lin_total = target_idx + 1
        total = max(lin_total, len(bsteps))
        x0, x1, hmax = -4.2, 5.6, 1.3
        sp = (x1 - x0) / (n - 1)
        w = sp * 0.6
        vmax = max(vals)
        rows = {"lin": 1.35, "bin": -0.75, "hash": -2.85}
        t = ValueTracker(0)

        def bars(base, colors, mark):
            g = VGroup()
            for i, v in enumerate(vals):
                h = hmax * v / vmax
                g.add(Rectangle(width=w, height=h, fill_color=colors[i], fill_opacity=1, stroke_width=0)
                      .move_to([x0 + i * sp, base + h / 2, 0]))
            yk = base + hmax * key / vmax
            g.add(DashedLine([x0 - 0.1, yk, 0], [x1 + 0.1, yk, 0], color=ROSE_LINE, stroke_width=2))
            if mark is not None:
                g.add(marker(x0 + mark * sp, base - 0.2))
            return g

        def draw():
            k = int(t.get_value())  # comparisons done
            # linear search
            kl = min(k, lin_total)
            col = [REST if i < kl - 1 else BLUE for i in range(n)]
            mark_l = None
            if kl >= 1:
                mark_l = kl - 1
                col[kl - 1] = SAGE if kl == lin_total else AMBER
            g = bars(rows["lin"], col, mark_l)
            g.add(T(f"Lineare Suche – Vergleiche: {kl}", 22, INK).move_to([x0 - 0.2, rows["lin"] + hmax + 0.45, 0], aligned_edge=LEFT))
            # binary search
            kb = min(k, len(bsteps))
            col = [BLUE] * n
            mark_b = None
            if kb >= 1:
                lo, mid, hi, res = bsteps[kb - 1]
                col = [BLUE if lo <= i <= hi else REST for i in range(n)]
                col[mid] = SAGE if res == "gefunden" else AMBER
                mark_b = mid
            g.add(bars(rows["bin"], col, mark_b))
            g.add(T(f"Binäre Suche – Vergleiche: {kb}", 22, INK).move_to([x0 - 0.2, rows["bin"] + hmax + 0.45, 0], aligned_edge=LEFT))
            # set: the hash value leads straight to the value, one comparison
            kh = min(k, 1)
            col = [BLUE] * n
            mark_h = None
            if kh >= 1:
                col = [REST] * n
                col[target_idx] = SAGE
                mark_h = target_idx
            g.add(bars(rows["hash"], col, mark_h))
            g.add(T(f"Set (Hashwert) – Vergleiche: {kh}", 22, INK).move_to([x0 - 0.2, rows["hash"] + hmax + 0.45, 0], aligned_edge=LEFT))
            return g

        self.add(T(f"100 sortierte Werte, gesucht: {key}", 22, MUTED, weight=BOLD).move_to([5.7, 3.55, 0], aligned_edge=RIGHT))
        self.add(legend([("marker", "aktuelle Position"), (AMBER, "verglichen"), (BLUE, "noch möglich"),
                         (SAGE, "gefunden"), (REST, "ausgeschlossen")], y=-3.45))
        self.add(always_redraw(draw))
        self.wait(1.0)
        # one comparison every 0.25 s
        self.play(t.animate.set_value(total), run_time=total * 0.25, rate_func=linear)
        self.wait(3)


# --------------------------------------------------------------------------------------
# SortVergleich: all sorting algorithms on the same 50 values, side by side
# --------------------------------------------------------------------------------------

class SortVergleich(Scene):  # thin bars: no ragged filter (AGENTS.md)
    """Bubble Sort, Insertion Sort, Quick Sort and sorted() on the same 50 random values; all rows
    advance by the same number of comparisons per time step, so the faster algorithms finish first.

    Render: manim/render.sh manim/sorting.py SortVergleich 1200,760 images/09b_Algorithmen/manim_sort_vergleich.mp4
    """

    def construct(self):
        import bisect
        rng = random.Random(SEED)
        vals = rng.sample(range(5, 200), N_LARGE)
        algos = [("Bubble Sort", bubble_states), ("Insertion Sort", insertion_states),
                 ("Quick Sort", quick_states), ("sorted()", timsort_states)]
        runs = []
        for name, gen in algos:
            st = list(gen(vals))
            runs.append((name, st, [x["count"] for x in st]))
        total = max(r[2][-1] for r in runs)
        n = len(vals)
        x0, x1, hmax = -4.0, 5.6, 0.82
        sp = (x1 - x0) / (n - 1)
        w = sp * 0.62
        vmax = max(vals)
        bases = [2.05, 0.6, -0.85, -2.3]
        t = ValueTracker(0)

        def draw():
            k = int(t.get_value())
            g = VGroup()
            for (name, st, counts), base in zip(runs, bases):
                # latest state whose comparison count does not exceed k
                idx = bisect.bisect_right(counts, k) - 1
                s = st[max(idx, 0)]
                done = idx == len(st) - 1
                for slot, i in enumerate(s["order"]):
                    h = hmax * vals[i] / vmax
                    col = SAGE if done else s["color"][i]
                    g.add(Rectangle(width=w, height=h, fill_color=col, fill_opacity=1, stroke_width=0)
                          .move_to([x0 + slot * sp, base + h / 2, 0]))
                lab = f"{name}: {s['count']} Vergleiche, {s['writes']} Schreibzugriffe" + ("  ✓" if done else "")
                g.add(T(lab, 20, INK).move_to([x0 - 0.2, base + hmax + 0.3, 0], aligned_edge=LEFT))
            return g

        self.add(T(f"{N_LARGE} Zufallswerte", 22, MUTED, weight=BOLD).move_to([5.7, 3.45, 0], aligned_edge=RIGHT))
        self.add(legend([(AMBER, "verglichen"), (ROSE, "Pivot / Schlüssel"), (BLUE, "Teilliste / sortierter Teil"),
                         (SAGE, "fertig sortiert"), (REST, "noch zu sortieren")], y=-3.45))
        self.add(always_redraw(draw))
        self.wait(1.0)
        self.play(t.animate.set_value(total), run_time=26, rate_func=linear)
        self.wait(3)
