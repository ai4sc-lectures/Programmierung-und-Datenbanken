# Lecture Review: 10a_Graphprobleme.qmdx

Reviewed at commit `425b68a1` (after PR #26).

## Summary
| Personality | Verdict |
|---|---|
| Fachlich | Minor issues (5 MODERATE, 8 MINOR) |
| Pädagogik | Minor issues (6 MODERATE, 7 MINOR) |
| Sprache | Minor issues (3 MODERATE, 18 MINOR) |
| Technik | Minor issues (4 MINOR) |
| Vollständigkeit | Minor issues (2 MINOR), coverage 22/22 both ways |
| Project | Minor issues (3 MODERATE, 6 MINOR) |

**Overall:** Needs minor fixes

---

## Fachlich Review
**Verdict:** Minor issues

All numbers were checked against `manim/graphen.py` and with networkx, and they are correct:
- Rostock network: 9 nodes, 12 edges, the Petribrücke is the only bridge.
- BFS layers, DFS order, the 8-step Dijkstra table (39 min over 5 edges vs. 47 min over 4).
- A\*: 205 nodes, 531 edges; 84 vs. 174 nodes examined; route ≈ 42 min, f starts at ≈ 16.
- Kruskal: 204 edges, 31 %, the bridge is the last and longest edge.
- Nearest neighbour: 8.6 vs. 7.5 km (+15 %), 2520 orders.
- Max flow: 90 = 50 + 40 behind the Petritor.
- 19!/2 ≈ 6.08·10¹⁶ ≈ 1.9 years at 10⁹/s.

The code for BFS, DFS, Dijkstra, Kruskal and max flow is correct, and the slide and book versions are identical.

### Findings
- [MODERATE] Slide „Rundreisen … NP-schwer“ L721–724, book L749: the trip visits 20 Baustellen and returns to the Bauhof, so it has 21 stops, yet the count used is (20−1)!/2. The heuristic example in the same deck does count the Bauhof (7 + Bauhof → 2520). → Use 20!/2 ≈ 1.2·10¹⁸ (≈ 38 years at 10⁹/s), or say „19 Baustellen + Bauhof“.
- [MODERATE] Slide L731 and quiz L1127–1128 define NP-schwer as „kein Verfahren in polynomialer Zeit bekannt“. That is a consequence, not the definition. Factoring and graph isomorphism have no known polynomial algorithm either, but are not known to be NP-hard, and the quiz rewards this misconception. → Define it as „jedes NP-Problem lässt sich darauf zurückführen; daher kein Verfahren in polynomialer Zeit bekannt (und keins, falls P ≠ NP)“, and adjust the quiz key.
- [MODERATE] Slide L733, bullet „2026: KI widerlegt die ETH …“: the source is a press article, the claim is still under review, and the bullet sits under the P = NP question. Refuting the ETH does not decide P vs NP (ETH ⇒ P ≠ NP, not the reverse). → Add „P vs NP bleibt offen“ and cite the preprint, or drop the clause.
- [MODERATE] Slide „Nearest-Neighbor-Heuristik“ L772 and book L790: heuristics are described as having „keine vollständig festgelegten Rechenschritte“ and as „Expertenschätzung“. The nearest-neighbour heuristic is a fully deterministic algorithm; what it lacks is a guarantee of optimality. This contradicts the code slide that follows. → „Heuristik: festgelegtes, schnelles Verfahren ohne Optimalitätsgarantie“.
- [MODERATE] Primary sources are missing for BFS (Moore 1959), DFS (Tarjan 1972), NP-completeness (Cook 1971; Karp 1972) and the nearest-neighbour heuristic (Rosenkrantz, Stearns, Lewis 1977), although Dijkstra, A\*, Kruskal and Ford–Fulkerson are cited. → Add them to `references.bib` and the slides.
- [MINOR] Slide L684: „untersucht weniger Orte als Dijkstra“ overstates the guarantee; A\* examines at most as many. The variant shown also needs a consistent heuristic (straight-line distance is consistent). → „höchstens so viele, meist deutlich weniger“.
- [MINOR] Book L702: the straight line „führt quer über die Unterwarnow und ist deshalb nie länger als der echte Weg“ gives the wrong reason. The straight line is never longer than any path because it is the shortest connection between two points, water or not. → Fix the justification.
- [MINOR] Book L981: „Die Kanten, die dann voll ausgelastet sind und Start und Ziel trennen, bilden den minimalen Schnitt“ is ambiguous, since other edges can be saturated too. → Use the wording from L1025 (nodes still reachable over free capacity).
- [MINOR] Book L979: the max-flow/min-cut theorem is credited only to Ford & Fulkerson. Elias, Feinstein & Shannon proved it independently in 1956. → Optionally cite them too.
- [MINOR] Book L753: the more precise reason the optimisation round trip is not in NP is that NP contains only yes/no problems. → Add „NP enthält nur Ja-Nein-Fragen“.
- [MINOR] Book L449 and slides L202/L214: DFS shows only connectivity, not pressure or capacity, so a connected consumer can still be undersupplied. → Add a half-sentence on this limit.
- [MINOR] The Hamburg map is credited inconsistently. The slides (L173, L196) say „W. Lindley … 1864“, the book (L216) says Lindley designed the network and G. J. Herbst made the 1864 map. → Use the book's attribution on the slides.
- [MINOR] Dijkstra code L585–600: if the target is unreachable, `knoten` stays `None` and `nachbarn[None]` raises a `KeyError`. → Add one sentence: the target must be reachable.

## Pädagogik Review
**Verdict:** Minor issues

The deck is well built. The Rostock network and the Petribrücke run through all the algorithms and pay off with the max-flow twist. Prior knowledge is linked to `09b_Algorithmen`. Each algorithm follows the same order: problem, algorithm, example, animation, code.

### Findings
- [MODERATE] Slide „Rundreisen gehören zu den schwer lösbaren Problemen (NP-schwer)“ introduces too much at once for the first semester: polynomial time, P, NP, NP-schwer, NP-vollständig, P = NP, the Millennium prize, the 2026 ETH news and heuristics. → Keep check vs. find plus P and NP-schwer on the slide; leave NP and NP-vollständig to the figure and the book.
- [MODERATE] Same slide: the ETH remark is a seductive detail. ETH is never introduced, so students cannot follow it, and it distracts from the takeaway „Rundreisen sind schwer, darum Heuristiken“. → Drop it or move it to the book.
- [MODERATE] One divider, „Graphalgorithmen anwenden“, covers about 20 slides with seven algorithms, complexity and the checklist, and there are no checkpoints. → Add sub-dividers following the overview table, e.g. „Wege und Erreichbarkeit“, „Rundreisen“, „Netze planen und auslasten“, each ending with a short „which algorithm for which question“ summary.
- [MODERATE] The code slides use `nachbarn[knoten]` (and `nachbarn[knoten][nachbar]` for weights), but the deck never shows how a graph becomes a Python data structure. → Show the Rostock graph as a dict of neighbours on „Knoten, Kanten, Gewichte“ or a short extra slide.
- [MODERATE] „Breitensuche als Schleife“ and „Tiefensuche als Schleife“ both only fill `besucht`, so the code gives the same result, while the concept slides promise different things (layer number vs. reachability). → Let BFS record the layer of each node and say on the slide what each program returns.
- [MODERATE] „Engpässe“ introduces capacity, max flow, min cut, the theorem and Ford-Fulkerson at once, and the code adds the reverse edge `frei[(v, u)] += engpass`, which only the book explains. → Add a sentence or a picture step for filling a path, and a bullet for the reverse edge.
- [MINOR] A\* (and Kruskal) switch without warning to the finer 205-node network, although the book says the 9-node network accompanies the whole chapter. → One line on each slide: „feineres Rostocker Netz mit 205 Kreuzungen“.
- [MINOR] Slide A\*: no link back to the Dijkstra code. → Add „Nur die Auswahlregel ändert sich: kleinstes g + h statt kleinstes g“.
- [MINOR] Slide Dijkstra: the example „Dierkow direkt 19 min …“ does not say where the search starts or ends. → „Gehlsdorf → Südstadt“.
- [MINOR] Slide Nearest-Neighbor: the generic heuristic bullets push out the actual result of the example (8.6 vs. 7.5 km, +15 %). → Replace the bullets with the comparison numbers.
- [MINOR] Slide „Knoten, Kanten, Gewichte“: the definition callout and the bullet list say the same thing twice. → Keep one of them.
- [MINOR] Slide „Gerichtete und ungerichtete Graphen“: „Falscher Typ: Wege, die es nicht gibt“ makes no sense on the slide alone. → „ungerichtetes Kanalnetz: Wasser fließt bergauf“.
- [MINOR] Slide „Checkliste für generierten Graphencode“: *generated* code appears here for the first time, so the slide feels cut off from the deck. → Name the goal earlier, or call it „Checkliste für Graphencode“.

## Sprache Review
**Verdict:** Minor issues

### Findings
- [MODERATE] L726 and L755: „Problemklassen“ is used for P/NP/NP-schwer, but L290/L303 already use it for kinds of graph questions. → Use „Komplexitätsklassen“ at L726, L751 and L755.
- [MODERATE] L544–549, L577, L608, L307, L519, L1083: Dijkstra's stored value is called „Distanz“, „Zeit“, „Gewichtssumme“, „Kosten“ and „Gesamtgewicht“. → Use „Gewichtssumme“ in general and „Gehzeit“/„Zeit“ for the Rostock example.
- [MODERATE] The „Problem:“ lines switch between noun phrases (L323, L417, L766, L858, L954 „Suche des …“) and imperatives (L519, L676, L719 „Suche den …“). → Pick one form for the whole deck.
- [MINOR] L770–776: the lead-in is singular („Das ist eine Heuristik:“), the bullets are plural („Beruhen …“, „Liefern …“) and mix noun phrases with verb phrases. → „Heuristiken:“ plus all bullets as verb phrases.
- [MINOR] L734: „ETH“ is never expanded (and reads like ETH Zürich); the parenthesis is overloaded. → Expand it, or drop it.
- [MINOR] L30 TL;DR: reads as if Kruskal also computed the maximum flow. → „… Kruskal für den minimalen Spannbaum und Ford-Fulkerson für den maximalen Fluss …“.
- [MINOR] „polynomialer Zeit“ on the slides and in the quiz vs. „polynomiell viele Schritte“ in the book. → Use one adjective.
- [MINOR] L768 vs. L792: the gloss is „(Nächster-Nachbar-Heuristik)“ on the slide and „(Heuristik des nächsten Nachbarn)“ in the book. → Use the same one.
- [MINOR] L295, L749, L766: „Traveling Salesman“ vs. „Traveling Salesman Problem“ vs. „Rundreise/Rundreiseproblem/Rundweg“. → „Rundreiseproblem (en. *Traveling Salesman Problem*)“ on first use, then „Rundreise“.
- [MINOR] „Hbf“ (L558–564, L639) is never introduced; the running text says „Hauptbahnhof“. → Add „(Hbf)“ once.
- [MINOR] L700: „Heuristik“ is defined here unmarked but used earlier (L295, L308) and bolded only at L770. → Mark the first definition.
- [MINOR] L201: „Ringnetz“ appears before it is explained (L890). → Add a short gloss.
- [MINOR] L884: „gierig“ without a gloss. → *gierig* (en. *greedy*).
- [MINOR] L1047: „Graphencode“ does not match Graphproblem/Graphtyp, and „generierten“ is never introduced. → „Checkliste für Code zu Graphproblemen“.
- [MINOR] L79: „mit Stadthafen, Neuer Markt“ needs the dative. → „Neuem Markt“.
- [MINOR] Genitive „des kürzesten Weges“ (L323) vs. „des Wegs“ elsewhere. → Use „Wegs“ throughout.
- [MINOR] L753: „nutzt man“ instead of the book's „wir“. → „nutzen wir“.
- [MINOR] L751, L753, L882: italics used for emphasis („*prüfen*“, „*finden*“, „*zwei*“, „*alle*“). → Remove them.
- [MINOR] Terminal punctuation on slides is inconsistent (L54, L100, L58, L528, L868 vs. L337), with trailing commas at L52–53 and L98–99. → No final period after fragments.
- [MINOR] The drainage end point is called „Einleitstelle“, „Vorfluter“ and „Ausläufe“ (L152, L259, L275). → Use „Einleitstelle“ and mention „Vorfluter“ once.
- [MINOR] L888 video caption: a hard-to-read chain of commas. → Split it with semicolons.
- [MINOR] L751: the link „[Algorithmen (S09)](…)“ differs from the usual `09b_Algorithmen`. → Use one notation.

## Technik Review
**Verdict:** Minor issues

The linter reports 0 errors and 0 warnings. The front matter, `resources:`, all 8 video bases (`.mp4`, `.webm`, `_last.png`), all SVGs and images, the six citekeys and the ligature styles in the SVGs are all in order.

### Findings
- [MINOR] L158–206, L220–267, L708–743: each of these `%%slides` blocks holds two slides (a Hörsaalfrage and the next content slide). → Close the block after each Hörsaalfrage. Note: the linter flags `%%/slides` followed directly by `%%slides` as `redundant-reopen`, which is why the blocks were merged.
- [MINOR] L163, L225: `%%col 40v 30 30` is not a house column width. → `34v 33 33`, or keep it as an intentional exception.
- [MINOR] L733: the literal `$` in „1 Mio. $;“ can be read as a math delimiter if another `$` follows in the block. → „1 Mio. Dollar“ or `\$`.
- [MINOR] The book cross-references mix code spans (L70, L303, L1085) and a real link (L751). → Make them consistent.

## Vollständigkeit Review
**Verdict:** Minor issues

**Slides→Book:** 22/22 sections covered | **Book→Slides:** 22/22 sections covered. The book follows the slide order in every section. Hörsaalfragen, TL;DR, the quiz, `%%references` and `%%final` are one-sided by design.

### Findings
- [MINOR] §15 Rundreise (L733): the ETH note is cited only on the slide, because the book paragraph was removed in 5c1547b8. The runtime estimate „rund 2 Jahre“ (L724) is also not in the book. → Add one sentence to the book, or keep the note on the slides only by decision.
- [MINOR] §22 Checkliste (L1079): the book text has no heading and reads as part of „### Engpässe“. → Add `### Checkliste`.

## Project Review
**Verdict:** Minor issues

**Rule files:** `/Users/jplonnigs/Documents/code/Lehre/ProgrammierUebung/lectures/AGENTS.md`; sources of truth `lectures/lectures_new_structure_plan.md` (§10a) and `lectures/tasks/10a_Graphprobleme_task.md`.

Passing:
- The numbers are consistent across TL;DR, slides, book and SVG.
- All bibliography keys exist, and every referenced file exists.
- No eyebrows, icons, `%%aside` or closing slide; the deck ends with `%%final`.
- There is one TL;DR; slides use „du“, the book uses „wir“.
- Both dividers are followed by `%%##`.
- The cross-references to 09b and 10b are present.
- Prerequisites are covered by 09a, 09b and 02b.

### Findings
- [MODERATE] Slide L733, the ETH bullet:
  - It adds an AI angle the task does not ask for (AGENTS.md:13).
  - It uses „ETH“ unexplained.
  - The book no longer explains it (AGENTS.md:86).
  - It rests on an unconfirmed press claim (AGENTS.md:52, :216).

  → Drop the parenthesis, or expand ETH and add a sourced sentence to the book.
- [MODERATE] Code slides L374–385, L470–484, L585–600, L813–825, L909–921, L1004–1017 and the book: these are real algorithm bodies but do not run as shown (`nachbarn`, `abstand`, `finde_weg`, … are undefined). Yet the book reports results „of the code“ (L833 „8,6 km“, L929 „204 Kanten“, L1025 „90“) (AGENTS.md:220, :89). → Either (a) add an executed `{python}` cell in the book that defines the 9-node network and run the loops, or (b) frame the blocks as sketches and remove the result claims from the book. Option (b) fits the algorithm focus.
- [MODERATE] The deck never shows how a graph is stored in Python, yet every loop relies on `nachbarn[knoten]` and, from Dijkstra on, `nachbarn[knoten][nachbar]`. The task's data-structure item is covered only at the G = (V, E) level (task:56, :66–67; plan:1503–1505). → Show the neighbour dictionary for a 3-node excerpt on „Knoten, Kanten, Gewichte“.
- [MINOR] Book headings (AGENTS.md:163): „Graphprobleme modellieren“ has only one child heading, and the checklist has no heading. → Add `### Knoten, Kanten und Richtungen`, `### Beispiele aus dem Ingenieurwesen` and `### Checkliste`.
- [MINOR] 26 slides with only 2 dividers; „Graphalgorithmen anwenden“ alone has 17 (AGENTS.md:59). → Add a third divider (round trip, spanning tree, flow) after the Hörsaalfrage at L711.
- [MINOR] „Problemklassen auf Graphen“ (L284–299) is a bare 6×3 table (AGENTS.md:50). → Acceptable as an overview; optionally use a `comparison-grid`.
- [MINOR] Slide L963: the capacities 150/90 appear without „angenommen“, which only the book states (AGENTS.md:218). → Add „(Kapazitäten angenommen)“.
- [MINOR] Slide L731 and quiz L1128 define NP-schwer differently from the book (L753, reduction) (AGENTS.md:219, :221). → Align slide and quiz with the book.
- [MINOR] The code slides use `%%col 45 55` for 10–14-line blocks; AGENTS.md:176 suggests `40 60` for long code (not a hard rule).

Informational, deliberate deviations decided by the lecturer:
- The `networkx` demo and the prompt-pattern slides were removed (task:50–51, :73–77, :84–85).
- The deck adds A\*, round trip / P–NP, nearest neighbour, Kruskal and max flow, and has about 26 slides instead of about 15.

## Resolved by course rules
- Vollständigkeit: the four Hörsaalfragen (L37, L161, L223, L711) without `%%book` coverage are covered by AGENTS.md:79–83 „Hörsaalfrage slides … Never document them in `%%book`“. The Vollständigkeit reviewer already treated them as slide-only, so no finding was dropped.
- No other generic finding was covered by a course override, so nothing was dropped.
