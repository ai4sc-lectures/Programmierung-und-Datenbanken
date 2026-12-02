# Lectures — Redesign Guide

Course "Programmierung und Datenbanken" (civil/environmental engineering, 1st semester, University of Rostock), redesigned around agentic coding. `tasks/CLAUDE.md` explains how to execute a single task file; this file holds the rules that apply to every deck.

## Sources of truth

- `lectures_new_structure_plan.md` is the master roadmap: conceptual thread, 6 blocks / 13 sessions, icon rules, and the Change Notes for every lecture. `tasks/*_task.md` are excerpts from it; if they disagree, the master wins.
- `_static/pdf/<lecture>.pdf` is the original PowerPoint export. Check it when a converted slide looks broken (empty paragraph runs, lost labels, missing URLs or QR codes) to see the intended layout.
- `.qmdx` authoring conventions live in the `AI4SC_Lecture_Slides` skill (`.claude/skills/AI4SC_Lecture_Slides/references/`).

## Course framing

- **KEINE VERDUMMUNG, KEIN KI SLOP. DAS IST EINE UNIVERSITÄRE VORLESUNG,** kein Schulvortrag. Never shorten source content to a simpler or partial version (e.g. 6 of 9 Codd requirements) without saying so; keep the full technical content of the source. No generic filler, no repeated trivialities, no recap slides that restate earlier slides.
- **This is a lecture about programming (and databases), not about AI.** The subject of every deck is the programming topic itself (operators, loops, functions, SQL, …). AI is a tool the course uses, not the topic. Not every slide is about AI: learning goals, headings, callouts and summaries name the programming concept first. Mention AI only where the task file asks for it or where it adds something specific, and never as a generic frame ("KI-generierte Ausdrücke lesen …") on slides that teach plain programming content.
- **The audience is civil *and* environmental engineering students.** Do not write „Bauingenieurwesen“ or „im Bauwesen“ as if the course were only for civil engineers. Use „Ingenieurwesen“ or „Bau- und Umweltingenieurwesen“, and pick examples from both fields: next to roads, bridges and buildings also water supply, drainage, flood spread, emissions, monitoring stations, ecosystems.
- Pedagogical shift: "write code from scratch" → Understand → Modify → Verify AI-generated code.
- The engineer is the architect and verifier. AI generates code; the engineer owns the requirement and the result.
- The agentic cycle is Prompt → Generieren → Verstehen → Verifizieren → Iterieren. It is iterative, not "recursive". It needs prior knowledge (prompts, generated code, verification), so it is introduced in `03d_AgentischesProgrammieren`, not in the S01 overview `01a_Ueberblick` (the task note "open with the cycle diagram" is superseded).
- Course structure (block names as used in the task files):

| Block | Sessions | Theme |
|-------|----------|-------|
| 1 | S01–S02 | Computational Foundations |
| 2 | S03–S04 | Computational Engineering |
| 3 | S05–S06 | Programming Foundations |
| 4 | S07–S08 | Verification & Quality |
| 5 | S09–S11 | Problem Classes |
| 6 | S12–S13 | Data Management |

## Course organization

- There is no homework. Remove Hausaufgaben, Nbgrader, Abgabe and Übungsvideo content from decks.
- The Übungsleitung introduces the Übung format and submission in the first Übung. Lecture decks only point to it.
- Prüfungszulassung still applies: at least 50% of the Übungen must be fulfilled.
- No exercises in the lecture. Übungsaufgaben ("Übung: …" slides, "Schritt 1/2/3" tasks, trace-table or test-writing tasks for the audience) belong to the Übung, not to the lecture deck. If a task file asks for an exercise, show it as a worked example with its solution, or drop it.

## S01 overview deck

`01a_Ueberblick` serves only as motivation and introduction. Do not put concepts there that need prior knowledge (agentic cycle, concept-icon legend); they belong in later decks.

## Concept icons

- NO Concept Icons! Do not use `%%div eyebrow` for it (see Look and feel).
- No icons in slide headings or eyebrows. Task "symbols to add" are planning metadata: put the icon inline at the first mention or drop it.
- A lecture's "primary symbols" are planning metadata, never a deck-wide label. If a task asks for a symbol on a slide the deck doesn't have, drop it.

## Look and feel

Most remaining work is layout and filling placeholders, not moving content between decks.

- Build every slide from a skill archetype: text:image columns, three-column comparison, `comparison-grid`, `stat-grid`/`stat-card`, Hörsaalfrage, or section divider. Avoid slides that are only bare bullets or plain tables when one of these fits.
- Never add a `## {.closing}` slide. The deck ends with `%%final`. A closing takeaway from a task file (for example "Closing callout") is a callout or `%%note` on an ordinary slide, not a closing archetype.
- No LLM slop. Every slide states something specific and checkable: a number with a source, a real example, a concrete engineering case. Generic filler ("KI kann falschen Code generieren"), inflated headlines that claim more than the source shows, and invented examples or statistics are not allowed. If a slide has nothing specific to say, cut it instead of padding it.
- New concept slides need a hook: a Hörsaalfrage, a concrete engineering example, or a diagram.
- Diagrams that still show the old three-part course (Grundlagen / Modellierung / Datenbanken) get redrawn for the 6 blocks in the existing visual style. Overwrite the files in place; git keeps the old versions.
- If a Midjourney image is missing, reuse an existing image and add `<!-- TODO MJ: <prompt> -->`. Don't leave the slide without an image.
- Never use `%%div eyebrow` or `%%aside`, in new or converted slides. Remove existing eyebrows when you touch a deck (the task converter leaves an icon-only block directly above an icon-plus-label block). Put sources in `%%slide_ref`, captions as plain text or figure captions, and short notes as normal text or a callout (`%%note`).
- Diagrams are SVG in the theme style, never ASCII or box-drawing art in code blocks (UML class boxes, flowcharts, trees, memory layouts). This applies to new and converted slides; see *Diagrams* below for colors, ligatures and include vs. image.
- This is a lecture, not a marketing deck. Headings name the topic or state the point ("Objekte als Entwurfseinheiten"). A heading phrased as a real question is fine when the slide answers it; avoid only rhetorical or marketing-style slogans ("Nicht X, sondern Y?", "X war gestern?"). In a review or check pass a question heading is not a defect: do not list it and do not rewrite it in bulk. Questions that the audience is meant to answer belong in a Hörsaalfrage (`txtL`).
- Don't overuse section dividers (`%%#`). A deck gets a few (about one per 8–10 slides, a 27-slide deck about 3); group related topics under one divider and let the slides carry the structure. Don't add a divider for a single topic or a two-slide block.
- Inside heading attributes (`txtL="…"`, `capR="…"`), use typographic quotes („…“). ASCII `"` breaks the attribute.

## Fonts

DINPro's fi/fl ligature glyphs are broken ("finden" renders as "(nden"). The theme turns ligatures off (`font-variant-ligatures: none`). Any text in generated SVGs needs the same style on every `<text>` element, because SVG images do not inherit the page CSS.

## Plotly

- Colors come from the theme colorway, not from hand-picked hex values: after `load_ai4sc_theme()` use `CW = pio.templates["ai4sc"].layout.colorway` and index it. Since `ai4sc-style` 0.6 the order is the same in every theme: `CW[0]` blue, `CW[1]` red, `CW[2]` yellow, `CW[3]` green, `CW[4]` violet, `CW[5]` gray, then the six tints in the same order (`CW[6]`–`CW[11]`). Charts written before 0.6 used the old pastello order (sage, violet, blue, amber, rose, gray), so their `CW[i]` now point to other hues: check the indices before you run such a cell again. For a single color use `C[...]` by role (see the palette bullet below). Don't use `C["text-2"]` or other grays for data bars.
- **Cached Plotly JSON and PNG hold hex values, never CSS variables.** `CW` and `C[...]` resolve to hex for the active theme, and that hex is what belongs in `data/<deck>/*.json`. A JSON with `"var(--green)"` was written by an outdated `ai4sc-style` (0.5.x reads the 0.6 CSS aliases such as `--pastello-sage: var(--green)` literally): Plotly cannot use these strings and the PNG falls back to its default blue and orange. Fix the environment (`uv sync`; `uv pip show ai4sc-style` must show the version in `uv.lock`), run the cell again, and in a merge conflict take the hex version. `var(--…, #hex)` is only for hand-drawn SVGs (see *Diagrams and media*).
- Set `automargin=True` on both axes. Otherwise long category labels and axis titles get cut off in the cached JSON and the Typst PNG.
- Keep one slide-wide look: `load_ai4sc_theme()` once per cell, no custom `template=` or font settings.
- The deck theme is `pastello`, not the default `mineral`. Load it with `load_ai4sc_theme("pastello")`. The installed `ai4sc-style` package (0.6.1 checked) ships `pastello`, so `themes_dir` is no longer needed. Older installs (0.5.20/0.5.21) do not and raise `FileNotFoundError`; there use `load_ai4sc_theme("pastello", themes_dir=Path("_extensions/ai4sc-style/themes"))`. Existing decks with `themes_dir` keep working. The Python package and the template extension (`_extensions/ai4sc-style`, version in `_extension.yml`) are versioned separately: features that live in the browser (`ragged`, see below) depend on the extension, not on the package.
- Always write the PNG fallback (`fig.write_image`) next to the `%%cache_plotly` JSON (same file stem, `.png`) and check the PNG after changing a chart.
- **Plotly in the book.** Put the chart in `%%book` with the same macro as on the slide, without `write`: `%%cache_plotly "data/<deck>/x.json" 600x430`. The macro works like `%%video`: the live chart shows in Reveal and in the HTML book, Typst/PDF gets the PNG with the same stem. Do not add a separate `![](x.png)` in the book. A caption goes into a plain line below the macro. This needs the template with the wrapped macro (extension 0.5.29 and an `ai4sc-style` package from that commit); with an older package the Typst PDF shows no chart. Older decks (for example 03d) still use `![](x.png)` in the book; convert them when you touch the deck.
- **Pastello palette and color roles.** Six hues `blue`, `red`, `yellow`, `green`, `violet`, `gray` (hex values in the table under *Diagrams and media*). Every hue has three tones, picked by role:
  - fill `C["<hue>"]` / `--<hue>` (and the lighter `--<hue>-tint`): bars, areas, boxes, badges;
  - line `C["<hue>-line"]` / `--<hue>-line`: lines, markers, symbols, arrows, borders (≥ 3.2 : 1 on `--surface` and `--surface-raised`, WCAG 2.2 SC 1.4.11);
  - text `C["<hue>-text"]` / `--<hue>-text`: colored text (≥ 4.6 : 1).

  Label and body text is `--text`, gray labels and captions `--text-2`. `--text-muted` (about 3.6 : 1) is not for text that must be read. Line and marker traces (`go.Scatter`, `px.line`) get the line tone automatically in the browser, also from cached `%%cache_plotly` JSON, so `CW[i]` as `line_color` is fine there. The PNG fallback does not: call `apply_line_colors(fig)` (`from ai4sc_style.plotly_loader import apply_line_colors`) before `fig.write_image`. Shapes (`add_hline`, `add_vline`, `add_shape`), marker outlines (`marker.line.color`) and axis lines are mapped nowhere, not even in the browser: give them `C["<hue>-line"]` explicitly.
- **`ragged` mode (watercolor edges), opt-in per chart.** Add `meta={"ai4sc_pastello": {"enabled": True, "ragged": True}}` to `fig.update_layout(...)`; it needs the template extension (`_extensions/ai4sc-style`) 0.5.27 or newer. Always set `"enabled": True` too: the pastello switch normally comes from the CSS variable `--ai4sc-pastello`, which `themes/color/pastello.css` defines only inside `.reveal`. The HTML book has no `.reveal` element, so without `enabled` the chart shows no pastello texture and no `ragged` there. It affects fills only (bars, areas): a soft wash instead of per-pixel grain, a gently wavy edge and a pale paper rim. Lines, markers and text stay sharp. It exists only in the browser (Reveal slides and the HTML book): the PNG from `fig.write_image` and the Typst PDF show the plain pastello look, so the PNG fallback needs no change. Leave it off where exact edges matter (thin bars, tight comparisons). The option is stored in the cached JSON: after adding it the cell must run again (`%%cache_plotly … write`). If the slide still shows the old chart, delete the JSON, save again and hard-reload the preview.

## Prose

- Every slide gets a `%%book` block (the `AI4SC_Book_Generator` skill audits this), with two exceptions that are slide-only:
  - "Lesson Learned" slides (the divider with the background video and the slides after it). Never document them in `%%book`.
  - Hörsaalfrage slides and the "Wiederholung: …" slides that belong to them (Hörsaalfrage + recap of an earlier session, see *Slide layout and content*). Never document them in `%%book`: no prose, no heading, and no `%%##` heading, which would put the recap into the book (directly under the TL;DR). Exception: a Hörsaalfrage that is didactically relevant to the content, e.g. an opening question that frames the problem the deck then solves. Its question is picked up in the `%%book` prose.

  Do not count slide-only slides as missing book coverage in the reviewer or the Book Generator.
- In `%%book`, use bold only for sub-headings or first-mention defined terms, never for emphasis in running text.
- Open the `%%book` of every deck with exactly one `### TL;DR` sub-heading and 2–4 sentences, once per deck and not per section. It lives only inside `%%book`, never on a slide.
- The book (`<deck>.page.html` and `.page.pdf`, as opposed to the slides) is a readable chapter that explains the slide content in the order of the slides. The book order is the order of the `%%book` blocks in the file, independent of where the `%%slides` blocks sit, so keep both in the same topic order. Examples and code shown on slides are explained in prose, not only repeated.
- **THE BOOK IS NOT A DUMPING GROUND.** Never move slides, examples or code that were cut from the slides into `%%book`, and never add examples to the book that the slides do not have. Content removed from the slides is removed from the book too. Book-only material comes only from the source (the `oldx/` notebook or the original PDF) or from an explicit request by the user.
- Book and slides prose says „wir“ or uses impersonal forms.
- No em dashes (—) in slide or book text unless one really fits: dashes used as general-purpose punctuation are typical of AI-written text. Use a comma, colon, full stop, semicolon or parentheses instead („Die Idee: Dann liegt das Innere links der Kanten.“, not „Dann liegt das Innere links der Kanten — so die Idee.“). Names and compounds take a plain hyphen („Douglas-Peucker“, „Punkt-Strecke“). Exceptions: the source line under a quote („— Plato“) and the slide-title pattern „Beispiel – …“.
- Show code results as cell output (in `%%book` and on slides), not as `print` calls: put the definition in one `{python}` cell and every call in its own cell, as a bare expression (`mittelwert([9.5, 10.2, 8.9])`), all with `#| echo: true`, so the value is echoed. No `print`, no assignment just to show a value, and never a tuple of several results; nobody reads `(12.825, 9.5333)`. Templates and pseudocode that only show a signature or syntax (`def funktionsname(arg1): ...`, `calculate_area(length: float, ...) -> float: ...`) stay static ```` ```python ```` blocks; do not invent bodies or calls for them. Show error messages by running the cell with `#| error: true`, never by describing the error in a sentence. The `strip-ansi.lua` filter removes the color escapes from tracebacks in the Typst PDF.


## Pipeline per lecture

**Agents never render.** The user keeps a live preview running (for example `http://127.0.0.1:4200/<deck>.slide.html#/<slide-id>`) that re-renders on every `.qmdx` save. Do not run `invoke render`, `render`, `build`, `preview`, `quarto render` or `quarto preview`, and do not start or kill servers on the preview port: a render deletes the preview's intermediates and breaks it. Edit the `.qmdx`, lint with node (`node _extensions/ai4sc-style/scripts/lint.js <deck>.qmdx`) and tell the user which slide to look at. Steps 3, 4 and 7 below (build, look at the result) are the user's job; the render commands in this file are for the user.

This is the only workflow. The sections below are lookup rules by problem type.

1. Edit `<lecture>.qmdx`.
2. Lint: `node _extensions/ai4sc-style/scripts/lint.js <deck>.qmdx` (no render) and fix every error. Fix the warnings in the lines you touched; a deck-wide warning cleanup only when the user asks.
3. Build and check: `uv run invoke render <deck> --to all`. Done when it exits with 0 and the summary shows 0 errors and 0 Quarto warnings.
4. Look at the real result: the contact sheets in `_build/render/<deck>/sheet-*.png`, then the densest slides at full size (see *Finding defects*). Exit 0 does not mean the slides are fine: tiny diagrams, clipped titles and overflowing slides give no warning.
5. Run `AI4SC_Lecture_Reviewer` → `<lecture>.review.md` and fix the CRITICAL and MODERATE findings.
6. Refresh `<lecture>.summary.md`. `.review.md` and `.summary.md` go stale after layout changes; re-run the reviewer before declaring a deck finished.
7. After every batch of edits repeat steps 2–4.

### Single-deck build shortcuts

All commands run from the repo root and work the same in a git worktree. They build only the named deck, never the whole site, and never touch `_build/html_quarto` or the stamps of the full build (that stays `uv run invoke build`, which the user runs).

- `uv run render …` and `uv run preview …` are short forms of `uv run invoke render …` and `uv run invoke preview …` (same arguments; `build`, `serve`, `publish`, `update` exist as well). Both use the `tasks.py` of the checkout you run them in, also in a worktree.
- `<deck>` is the lecture name or a unique prefix: `02b`, `02b_Datentypen`, `02b_Datentypen.qmdx`. An ambiguous prefix exits with 2 and lists the candidates.
- `uv run invoke render <deck> --to <targets>` takes a comma list, default `html,slides`:

| Target | What it does | Output |
|--------|--------------|--------|
| `lint` | `lint.js` on the `.qmdx` (same rules as the VS Code extension) | `_build/render/<deck>/lint.txt` |
| `html` | `quarto render --to ai4sc-style-html` | `lectures/_site/<deck>.page.html` |
| `slides` | `quarto render --to ai4sc-style-revealjs`, always after `html` (the html render deletes the slide file) | `lectures/_site/<deck>.slide.html` |
| `pdf` | slide PDF via headless Chrome; adds `slides` if they are missing or stale | `lectures/_site/<deck>.slide.pdf` |
| `shots` | 3x4 contact sheets of the slide PDF, numbered; adds `pdf` if needed | `_build/render/<deck>/sheet-*.png` |
| `check` | report of preprocessor diagnostics, lint errors, Quarto `WARNING` lines, stray `:::` in the HTML, missing referenced files (`![](…)`, `imgR=`, `include`, `resources:`) | `_build/render/<deck>/check.txt` |
| `typst` | document PDF; only on demand, not part of `all` | `lectures/_site/` |

- `--to all` = `lint,html,slides,pdf,shots,check`.
- A `slides` render removes `_site/<deck>.page.html` and `.page.pdf`. Render `html` or `typst` again on its own when you need the page afterwards. The headless-Chrome `pdf` target sometimes returns a one-page PDF; run it again before you look for a layout defect.
- Every run preprocesses the deck first (no separate `ai4sc-preprocess` call needed) and prints a summary with one line per target. Exit 0 = everything ok, 1 = something failed, 2 = bad arguments.
- Failure rules: preprocessor and lint errors always fail the run; warnings only with `--strict`. Quarto logs are in `_build/render/<deck>/quarto-<target>.log`.
- `--no-execute` skips code cells (faster, but Plotly output from executed cells is missing). The default executes; `_freeze` and `.jupyter_cache` are shared between worktrees, so reruns are cheap. Two agents must not render the same deck at the same time.
- `--keep` leaves `lectures/<deck>.qmd` in place for inspection; otherwise the deck's intermediates are removed.
- A worktree without `lectures/_site` gets a copy of the main checkout's `_build/html_quarto` first, so links to other decks work.
- `uv run invoke preview <deck>` (`--to html` for the book page) starts `quarto preview` on a free port from 4200, prints the URL and re-preprocesses on every `.qmdx` save. Use it for interactive work, `render` for checks. Stop it with Ctrl-C so it removes its intermediates.
- `uv run invoke serve` serves the full built site on 8081 or the next free port.
- `uv run invoke build` is the quick build and renders with `--no-execute`: code cells do not run, so `_build/html_quarto` shows code without any output, for every deck. Use `uv run invoke build --all` when cell output must appear; `freeze: auto` keeps unchanged decks cheap.

### Linting and preprocessor diagnostics

- Linter alone: `node _extensions/ai4sc-style/scripts/lint.js <deck>.qmdx` (from `lectures/`, needs only Node). The `lint` target runs exactly this.
- The preprocessor reports macro structure errors itself (unclosed or crossed `%%slides`/`%%book`/`%%col`/`%%div`/callouts, stray closers, unknown shortcuts, wrong column counts, `"` in a `%%note` title). Both use `file:line:col severity [code] message` with the same codes; `check` drops a lint message when the preprocessor reported the same line and code.
- Typical agent mistake: `%%/book` + blank + `%%book` (`redundant-reopen`). Merge the blocks instead of closing and reopening.
- Known issue: `lint.js` currently prints line numbers one too low (the message text, "opened at line N", is right). Trust the preprocessor's line number.

Temp files, scripts and screenshots go to the scratchpad directory, not `/tmp` and not the repo. Only the final SVGs and images belong in the repo.

## Finding defects

- **Compare with the original.** Tile `pdftoppm -r 30` pages of `_static/pdf/<lecture>.pdf` and of the current `_build/html_quarto/<lecture>.slide.pdf` into two contact sheets (PIL). The PDF shows the intended layout: one idea per slide, a diagram alone or with 3 bullets. Differences in slide count and order show the breakage faster than reading the source.
- **Check the plan.** Count the slides (`grep -oE '<section [^>]*>' _site/<lecture>.slide.html | grep -oE ' id="[^"]+"'`; the id is not always the first attribute) and compare with the plan. About twice the planned count usually means one empty slide per divider.
- **Look at the rendered slides.** Serve `_site/` on a fresh port (`python3 -m http.server <port> &`, later `kill %1`, or `lsof -ti :<port> | xargs kill`; never `pkill -f "http.server <port>"` from the same command line, it matches your own shell and kills it). Run headless Chrome with `</dev/null`.
  - All slides: `--print-to-pdf=…` with `?print-pdf`, then `pdftoppm -r 40` and tile 3x4.
  - If that gives a one-page PDF or only some shots: one screenshot per slide with `--window-size=1280,720 --virtual-time-budget=4000 --screenshot=… "…#/<id>"`, ids from `grep -oE '<section id="[^"]+"' _site/<lecture>.slide.html`. A duplicate heading gets a `-1` suffix. Run long loops in the background.
  - A contact sheet finds problems; small text is hidden there. Open at least the densest slide per layout at full size before calling a layout fixed.
- **Locate a fenced-div warning in the output.** It prints only the stray string (`:::`). Search the rendered `_site/<lecture>.slide.html` for `:::+` and read the surrounding 200 characters to find the slide.
- **Check every referenced file exists.** A missing `imgR` image, `![](…)` or `{{< include >}}` gives no warning, only a slide without picture (or a 404; grep the render for them). This includes front matter (`data-background-video`, `resources:`) and `data/`.
- **Editor lint.** The `.qmdx` diagnostics want two blank lines before a heading or section marker (`missing-blanks-before-heading`); `render --to lint` shows the same list.
- **Hand off what you cannot fix.** Template problems (a clipped long section title, slides that use only the upper half of the page) show up in the screenshot, not in the warning count. Name them in the hand-off.

## Macros and structure

- **Fix broken macros, don't work around them.** Typical legacy bugs: unclosed `%%slides`, `%%scol` nested in `%%scol`, `%%book` or `%%scol` inside `%%book`/`%%slides` (the preprocessor warns "opened inside unclosed"; for a two-part comparison inside a `%%col` use stacked bold-lead lines or lists), stray `%%/book`.
- **Heading and content together in one `%%slides` block; consecutive slides may share a block.** A `%%slides` block can hold several slides, each starting with its own `##` heading. Do not close and reopen between consecutive slides (`redundant-reopen`, see *Linting and preprocessor diagnostics*); open a new block only where something outside the slides sits in between (a `%%book` block, a `%%#` divider, a `%%col` layout that spans slide and book). A heading in its own block with the content outside gives an empty slide followed by the content. A `###` example heading is appended to the previous slide, which then overflows; give every slide its own `##` heading. A converted list that stayed on the previous slide belongs on the slide that carries its title.
- **Blank lines.** Put a blank line between a heading and `%%book`, between a paragraph and `%%warning`/`%%note`, and before and after every `%%def`/`%%note`. Otherwise you get fenced-div warnings or the book text leaks into the slide (visible `:::`).
- **Section dividers.** `%%# Title` must be followed directly by `%%## First slide` (heading outside `%%slides`, content in the block after it). A TL;DR `%%book`, another `%%slides` block or a heading with attributes in between leaves an empty slide. `%%##` takes no heading attributes (a Hörsaalfrage `## … {background=… txtL=… imgR=…}` printed them as text); put such slides before the divider or after the section's first slide. The book order stays the same.
- **Dividers and heading levels in the book.** `%%#` becomes `h2` in the book and `%%##` `h3`, because the deck title is `h1`. The heading of the first slide after a divider comes from `%%##` and also appears in the book, so the book prose below it must not repeat it as its own heading. Every other book heading inside that part starts at `###`, otherwise it lands next to the divider instead of below it. Use `###` for these topic headings, not `####`: they are siblings of the `%%##` heading, not its children. With `####`, the first slide's heading (`### Problemklasse: Sortieren`) becomes the parent of the whole part, and the page table of contents shows the divider with a single entry. A heading level must not have exactly one child heading; `####` is only for a real subdivision of one `###` topic. Reordering a deck means rebuilding the slide and book blocks together; compare the non-empty lines before and after, a slide is easy to drop.
- **Closing `## Quiz`.** The quiz at the end of a deck is a `## Quiz` heading inside the last `%%book` block, at the same level as a divider (`%%#` is h2 in the book). This is intended: the quiz is a closing chapter of its own, not a sub-heading of the last divider part. The same applies to a book-only `## Zusammenfassung` before it.
- **Divider titles.** Pick three to four words of normal length ("Funktionen im Speicher") instead of one long compound ("Speichermanagement" breaks mid-word). A divider and a slide must not share the same title.
- **`%%note` title.** The first line becomes `title="…"`. No `{{< ai4sc-icon >}}` shortcode and no ASCII `"` there; keep it plain and put any icon in the body.
- **Single-line `:::{info} … :::` is a fenced-div warning.** Use `%%note … %%/note`.
- **`%%slide_ref` needs a bibliography key** (`%%slide_ref @key text`). Without a key it renders literally. For a plain cross-reference write a normal sentence or an italic line.
- **Blockquote with a bold lead line and a numbered list needs a `>` line between them,** otherwise the list collapses into one paragraph.
- **Heading attributes.** Use typographic quotes („…“) inside `txtL="…"` and `capR="…"` (see Look and feel). `txtL` text comes from the installed preprocessor (`ai4sc_style/preprocess.py` in `.venv`, outside the repo): change its look with CSS on the generated markup, for example `section[data-background="#FFD966" i] .columns > .column.vcent`, not by editing the package.
- **No `%%| …` option lines inside a `{mermaid}` block.** Mermaid reads `%%` as a directive and the whole diagram disappears without a warning.

## Slide layout and content

- **Order.** Concept → worked example → next concept. No Übungsaufgabe slides in lecture decks (see Course organization); a task-file exercise becomes a worked example with the solution shown. New task slides go after the concepts they use; task files list ADDED slides without a position.
- **Concept and example are separate slides.** A concept slide (for example `## Funktionen in Python`) shows the syntax as a static template or pseudocode: a plain ```` ```python ```` block with placeholder names, `...` bodies and no output. The real code follows on its own example slide (`## Beispiel – Mittelwert einer Messreihe`) as executed `{python}` cells with `#| echo: true`, so the output is real. A template never gets invented bodies or calls. Some older decks still put syntax and example on one slide; that is an inconsistency to fix when you restructure that deck, not a pattern to copy, and no reason to split slides in a deck you are only editing for something else. A slide that is only one code line in a tiny box is a layout defect.
- **Text left, code right (where it applies; not a hard rule).** A slide that explains something with a code example uses `%%col` with the explanation and bullets (including pro/con lists) in the left column and the code block after `%%sep` in the right column (`%%col 40 60` for long code, `%%col 55 45` for short code). Don't stack a long code block above the text. Slides without code, diagrams (see *Diagrams and media*) and slides where another archetype fits better are exempt.
- **Column headings are `###`, not bold.** In two- and three-column slides (`%%col 50 50`, `%%col 33 33 33`) and in stacked rows on one slide, the label of a column or row is a `### Heading` line, not a bold paragraph (`**Text**`). The same holds for a sub-heading above a block inside a column. Bold stays for a first-mention term inside a sentence.
- **Tables.** 16-row and 6-column tables do not fit a 60% column. Split into two tables with `%%col`, cut columns, or use a compact sample (for example operator and result on the left, a code example plus a `%%note` question on the right). The full table stays in `%%book`.
- **Numbers in `stat-card` and `stat-grid`.** `stat-value` is large and uppercase, so units become "NS" and "µS". Put the name in `stat-value` and the number or sentence in `stat-delta`; add `.large` to `.stat-grid` for readable `stat-delta` text. Keep only numbers a source or the task states.
- **Wiederholung slides are verbatim copies.** A recap of an earlier session (Hörsaalfrage + "Wiederholung: …") reuses title, text and image of the source slide, with the image referenced from the source deck's `images/<deck>/` folder. Do not reword them. If the source deck has no equivalent slide, take it from `oldx/` unchanged. Drop only session-specific additions such as a Lernziel line.
- **Code and prompt blocks** get a readable size from the theme (`$code-block-font-size` in the template's `ai4sc.scss`). Don't wrap them in `::: {style="zoom:…"}`; that now doubles the size. If a block overflows, split it or use a `%%col` layout instead of shortening the code.
- **`%%references`** can stay in every deck. The template filter `drop-empty-refs.lua` removes the heading and the empty slide when a deck cites nothing.
- **Deck titles carry no deck number.** Deck numbers (`13a`, `12c`, …) are internal: they live in the file name, never in visible text. The front matter `title:` is the topic only: `title: "Relationale Datenbanken"`, not `title: "13a Relationale Datenbanken"`. The same holds for headings, slides and book text (see the cross-reference bullet below); where the place in the course matters, give the session („(S13)“).
- **Chapter titles.** They must not break mid-word ("AUSFÜHRUNGSM / ODELL"). Do not shorten the title; widen the chapter-slide box in the template.
- **DINPro display caps.** "ARCHITEKTUR" in chapter titles looks like "ARCHIITEKTUR" because of the font's "H" glyph; the original PDF shows the same. It is not a defect.
- **Cross-references to other decks are links, used sparingly.** Write them as a Markdown link with the target deck's title and session: `[Objektorientierung (S04)](04c_Objects.page.html)`, never as a bare file name in backticks (`` `04c_Objects` ``) or an arrow ("→ `02a_Wissenspyramide`"). Students do not know the internal deck names: `03c_Softwareentwurf`, `03c`, `12c` or `Block 6` must never appear in visible slide or book text, only in the link URL. The visible text is the deck's `title:` (front matter) plus the session („Softwareentwurf (S03)“). Put them in `%%book` prose where the reader needs the other topic, at most once per target deck. Not on slides, not in headings or column labels, no "Wie in …" / "Weiter in …" bullets, and no separate cross-reference slide. A task file's cross-reference list is planning metadata, not a list of sentences to add.

## Diagrams and media

- **SVG, always.** Draw every diagram as SVG in the theme style (see Look and feel). A drawn marker stays a shape, never the character `□`.
- **Colors.** Role tokens with the pastello hex as fallback: `fill="var(--green, #8B9E87)"`, `stroke="var(--green-line, #748A70)"`, label text `fill="var(--text, #302F2B)"`. Surfaces: `--surface` `#F8F7F2` (slide), `--surface-raised` `#F1EEE4` (cards, panels). Text: `--text` `#302F2B`, `--text-2` `#68665E` (gray labels, captions), `--text-muted` `#807D73` (not for text that must be read). Rules: `--border-strong` `#68665E`, `--border` `#DAD7CB`, `--border-subtle` `#ECEADF`. In an `![](x.svg)` image the CSS variables do not resolve, so the hex fallback is what the audience sees: it must be the tone of the right role, too.
- **Pastello palette in SVG.** Roles as in the Plotly section: large areas (boxes, cards, bars, panels) take the fill tone; everything thin or small takes the `-line` tone: every `stroke`, arrows and the arrowheads in their `<marker>`, divider lines, status circles, warning triangles, check marks, map and scatter dots. Colored text takes the `-text` tone, gray labels and captions `--text-2`. Label text on a filled box stays `--text`. No borders: filled boxes get a `fill` and no `stroke`; only arrows and divider lines carry strokes.

  | Hue (old name) | Fill `--<hue>` | Line `--<hue>-line` | Text `--<hue>-text` | Tint `--<hue>-tint` |
  |---|---|---|---|---|
  | `green` (sage) | `#8B9E87` | `#748A70` | `#52664D` | `#C2CBBC` |
  | `red` (rose) | `#C58E89` | `#B7726C` | `#8E524C` | `#DEC2BE` |
  | `yellow` (amber) | `#D6B65E` | `#A08029` | `#7F6310` | `#E7D6A8` |
  | `blue` | `#91B5CB` | `#528AAD` | `#42708C` | `#C4D6DE` |
  | `violet` | `#A398BC` | `#8B7DAA` | `#726297` | `#CEC8D7` |
  | `gray` | `#99958C` | `#89847A` | `#6E6A62` | `#C8C6BF` |

  The values come from the template's generated block in `_extensions/ai4sc-style/themes/color/pastello.css` (`python -m ai4sc_style.palette`); check there if they look off. Old names (`--pastello-*`, `--signal-*`, `--ink`, `--paper`, `--bone`, `--carbon`, `--concrete`, `--rebar`, `--plaster`, `--moss-*`, and the same keys in `C`) are aliases: existing files keep working, but do not use them in new work. Moss is retired. `--bone` now resolves to `--surface-raised` `#F1EEE4` (was `#F3F1E8`).
- **`.ragged` for diagrams.** `![](x.svg){.ragged}` (add it to the existing attributes, for example `{.ragged .nostretch fig-align="center" width="100%"}`) applies the watercolor wash and torn edges in the browser; it needs the template extension (`_extensions/ai4sc-style`) 0.5.27 or newer. Use it on slides and in the HTML book: in `%%book` write `![](x.svg){.ragged}`, so both outputs look the same. The filter adds no color: a diagram with white or outlined boxes stays white, so recolor the SVG first (bullet above). It works on the whole image including its text, so check that labels stay readable. Do not use it on screenshots, photos or images with fine detail. It has no effect in the Typst/PDF output.
- **Ligatures.** Every `<text>` needs `style="font-variant-ligatures:none"` (see Fonts), old files included. Add it with a script; `grep -c` on a one-line SVG is misleading, check with `grep -o 'font-variant-ligatures'`. Run `xmllint --noout` on the file.
- **Including SVGs.**
  - `{{< include x.svg >}}` follows the active theme but goes through Markdown, and blank lines inside the SVG end the HTML block (loose text only). Remove all blank lines from the SVG.
  - `![](x.svg){.nostretch fig-align="center" width="100%"}` has no blank-line problem but cannot use theme CSS variables. Standalone images that render with 0 height or blank (also SVGs with `width="100%"`) need `.nostretch`.
  - On slides use the include or the image, in `%%book` the plain image `![](x.svg)`, plus `{.ragged}` where the slide uses it (see below).
- **Labels.** Labels that are too long overlap the frames; split them into two `<text>` lines instead of shrinking the font. Put rotated edge labels and labels next to boxes outside the frames and check the render.
- **Size and layout.** A wide one-row diagram gets scaled down to unreadable: use a 2x2 layout or a vertical chain. Diagram slides are text left and diagram right: `%%col 40 60` with 1–2 short sentences, then `%%sep`, then the image (use `%%col 50 50` for a compact diagram); a task's takeaway goes in a `%%note` below the columns. The same order holds for videos and for code next to explanation (see *Text left, code right*).
- **UML.** Mermaid `classDiagram` stays at 16px on a slide and an init `fontSize` has no effect. Generate UML boxes and arrows (class box with name, attributes and methods; association, aggregation, composition, inheritance, dashed instance-of arrow) with a small Python script: 22px labels, theme hex colors. The same SVGs work in `%%book`.
- **Mermaid** is tiny on slides. Raising `themeVariables.fontSize` makes labels overflow because node boxes are measured with a fallback font. Wrap the diagram instead: `::: {style="zoom:1.7"}` around the `{mermaid}` block (about 1.3 for tall `graph TD`, 1.7 for short `graph LR`). After any Mermaid change screenshot every diagram slide.
- **Variant pairs.** A PowerPoint deck often has a solution slide and a "Probleme …" slide per stage (same diagram, problem layers recolored orange `#ED7D31` / yellow `#FFC000`). Restore the pair and derive the variant SVG from the original by swapping `fill` on the affected `<rect>` or arrow path with a small script. Check with `rsvg-convert -w 700 -b white x.svg -o x.png`.
- **Prefer a Manim video over a still image** when a problem is complex or sequential: a step sequence that changes state (bit-wise addition, instruction pointer, data over the bus, stack and heap filling up, a call stack growing and shrinking, data moving through a pipeline). A still shows only the result; the video shows how it comes about. A static structure stays an SVG, a short click-through sequence an animated SVG. Reference: `01c_Computerhardware.qmdx` with its scenes in `manim/*.py`.
  - Scene: `manim/<topic>.py`, light `pastello` palette, one `Scene` per video. The docstring holds the render command. Render from `lectures/` with `manim/render.sh <file.py> <Scene> <w,h> images/<deck>/manim_<name>.mp4` (gives `.webm` with alpha plus `.mp4`; never use the raw Manim mp4). Details in `.claude/skills/AI4SC_Lecture_Slides/references/manim-animation-patterns.md`.
  - Embed with the `%%video` macro, not with raw `<video>` HTML: `%%video images/<deck>/manim_<name>` (path without extension). Options: `loop=false`, `controls`, `width=60%`, `poster=PATH`; remaining words are the alt text. Deck-wide defaults go under `video:` in the front matter. On a slide it usually sits in a `%%col` (text left, video right after `%%sep`). Full syntax: `%%video` in the skill's `references/quarto-authoring-and-shortcuts.md`.
  - The macro plays the video on the slides and in the HTML book and shows the still `images/<deck>/manim_<name>_last.png` in PDF and Typst. No separate `%%book` image is needed, so the still must carry the message on its own. Render it lossless from the scene (`uv run --with manim manim -s --resolution <w,h> --media_dir <scratchpad> <file.py> <Scene>`, then copy the PNG to `manim_<name>_last.png`). If the scene fades out or resets at the end, the last frame is not the most telling one: cut another frame from the mp4 (`ffmpeg -y -loglevel error -ss <t> -i manim_<name>.mp4 -frames:v 1 -update 1 manim_<name>_last.png`) or point `poster=` at a better still.
  - Write the poster recipe into the scene's docstring, next to its render command, so the poster can be rebuilt after every re-render: `Still for PDF/Typst (last frame):` with the `manim -s` and `cp` commands, or `Still for PDF/Typst (frame at <t> s):` with the `ffmpeg` command. One line per scene when a file has several scenes. A scene without a recipe has no defined poster; add one whenever you render or change it.
  - List `images/<deck>/manim_*_last.png` under `resources:` in the front matter so Quarto copies the posters.
  - Older decks (01c, 02c, 03d, 09b) still have raw `{=html}` `<video>` blocks. Convert them to `%%video` when you work on that deck anyway. Raw HTML stays only for cases the macro cannot express (fixed pixel width with centering as in `03d`, clips inside `r-stack` fragments).
- **Animated SVGs** (`binary_addition.svg`) show the final state without JS; faded elements in a screenshot are the animation start state, not a bug.
- **Restore lost visuals from the original PDF.** `pdfimages -list _static/pdf/<old>.pdf` shows the embedded pictures per page, `pdfimages -png` extracts them. Copy the ones the new deck needs to `images/<deck>/` with a descriptive credit. Vector drawings (warning signs, icons) do not extract.
- **Asset paths after task conversion.** The converter copies the old deck's paths. Grep the new `.qmdx` for the old deck name (front matter, `resources:`, `imgR=`, `![](…)`, `{{< include … >}}`, `data/`). Every path must resolve under `images/<deck>/` or `data/<deck>/` of the new deck: copy or `git mv` the file and fix the path. An old-deck path stays only when the reuse is intended (for example a Wiederholung slide).
- **Midjourney.** The credit is descriptive, not just "Midjourney". The figure needs the `midjourney` class (`{class="midjourney"}`) so the caption sits on the image corner; `midjourneyXX` is a real theme class, not a typo, do not delete it. Keep captions short (a source name, not a URL). For a missing image see Look and feel; a wide banner on a 40x60 Hörsaalfrage looks squat, so say so in the hand-off.
- **Video title slides** have no picture in PDF or headless export. Make a poster with `ffmpeg -ss 1 -i mj_title.mp4 -frames:v 1 -q:v 2 mj_title_poster.jpg`, add `data-background-video-poster` under `title-slide-attributes`, and list the file under `resources:` so Quarto copies it to `_site/`.

## Correctness

- **Check the numbers.** Statistics, market figures, dates and quotes must match a source in `references.bib`. Delete anything you cannot verify instead of keeping a plausible-looking value. Do not invent examples, questions or business cases the course never treated. Exception: the opening quote of a deck (the blockquote under the title band in the first `%%book`) is the lecturer's choice: keep it verbatim, it needs no `references.bib` entry, and reviewers do not flag it.
- **References are scientific references only.** `references.bib`, `[@key]` and `%%slide_ref` are for scholarly sources: papers, books, standards, and official data or statistics that back a specific claim. Never cite manuals, product documentation (sqlite.org, docs.python.org, pandas docs), tutorials, blog posts or web pages for textbook facts, language or tool behaviour, syntax or version numbers. Check such facts by running the code (see *Run every claim*) and state them without a citation. A reviewer finding "no sources" for this kind of content is not a defect.
- **Standards.** The scope of every DIN/ISO number must match the topic (DIN EN 13791 is concrete strength assessment, not sensor monitoring). Drop it rather than keep a plausible-looking one.
- **Example numbers need a reason.** Values in a requirements example (availability percentages, crash rates) read as statistics. Use values that follow from the scenario (60 s interval, 2 s response) or phrase the criterion without a number.
- **Run every claim.** Operator precedence, results, error messages, numerical solutions (IEEE 754 with `struct.pack`, mean = sum / n) are checked in `python3 -c` before they go on a slide; recompute, don't copy. The same goes for quiz answer keys: converted quizzes contained wrong keys (`AND, OR, NOT` instead of `and, or, not`), questions from other sessions and garbled answer rows.
- **Slide code is consistent with book code, but may be shorter.** A slide shows the shortened core of the book example (fewer lines, no tracing or helper code), with the same names and the same result. Snippets run as shown (no missing `import`, same output lines as the `%%book` cell where both show an output).
- **Examples stay consistent** across slides and `%%book`: attributes in the diagram, prompt, generated code and check table must match.
- **Prerequisites.** Check them against `lectures_new_structure_plan.md` before writing slides. A deck must not use concepts that a later session introduces (functions, exceptions or recursion in S02). Name the conflict to the user instead of silently keeping or removing it.

## Scope, moving and renaming

- **Do not cut, merge or rewrite slides unless the user asked for it.** When a deck looks too long or out of order, list the options and ask first. A rewrite from memory is not a restore; the committed version in git is the only exact original (`git checkout -- <file>`).
- **Moved content.** If two task files disagree (both 02a and 02c get stack/heap), the master plan and the deck that already contains the material win. Add a short version in the earlier deck and a back-reference in the later one. Ask the user when the choice is not obvious. After moving content, fix every cross-reference link (for example `[Speicher (S02)](02c_Speicher.page.html)`) and the quiz.
- **A deck consists of:** `.qmdx`, `.summary.md`, `.review.md`, `.ipynb`, `images/<deck>/`, `data/<deck>/`, `tasks/<deck>_task.md`, both lists in `_quarto.yaml` (render and sidebar, in session order), `manim/*.py` output paths, and every cross-reference in other decks, the master plan and the task files (update the session label too, "(S01)").
- **Renaming.** Use `git mv`. For swaps and chains replace through placeholders (`a→@@0@@→b`), otherwise names get replaced twice. Leave `oldx/` alone.
- **iCloud.** The project lives in iCloud (`.git` is a symlink to `.git.nosync`). Another device can bring old names back as untracked copies. After a rename check `git status` for them, compare with the new files and delete them. Long `grep`/`diff` runs over `images/` can exceed the shell timeout; start them in the background.
- **Git hangs.** Look for a stale zero-byte `.git/index.lock` and check with `pgrep -fl git` that no git process holds it before removing it.
- **Commits and PRs.** No Claude attribution: no "Generated with Claude Code" line in PR descriptions and no `Co-Authored-By: Claude` trailer in commit messages, even if a tool default asks for them.
- **macOS.** `sed -i ''`.

## Template and theme

- `lectures/_extensions` is a symlink to the template repo (`uv run invoke link-extensions`). Style fixes belong in the template, not in a local copy. SCSS edits there are not tracked in this repo: commit them in the template repo, or later decks lose the fix. The template repo may be on a non-`main` branch; check `git branch` there when a style disappears.
- Prefer an opt-in modifier class (`.stat-grid.large`) over changing a shared default; other decks keep their look.
- Language: slides address students with „du“ (imperative: „Schreibe …“, „Prüfe …“), not „Sie“.

## Repairing an implementation deck (lessons from `06b_Objects`)

- **`%%scol` inside `%%slides` is the usual cause of "opened inside unclosed %%slides" warnings** in task-converted decks. Use `%%col` there (`%%scol 33v 33 33` becomes `%%col 33 33 33`).
- **Ending a section with a Hörsaalfrage or opening one with a heading attribute:** put the Hörsaalfrage before the next `%%#` divider, never right after it (see the `04c_Objects` divider rule).
- **Check the technical claims in the task's "common AI mistakes".** A plain `def f(cls)` works like `self` (the name is only a convention); the failure appears with `@classmethod`, where `cls` is the class and instance attributes raise `AttributeError`. Run the snippet before writing the slide.
- **Diagram and code must show the same members.** After redrawing UML as SVG, compare attributes and methods with the code on the same slide (a method in the diagram needs to exist in the code, and vice versa).
- **`tasks/CLAUDE.md` still mentions eyebrow labels**; the rules in this file win.
- **Don't invent takeaway lines.** The original deck has one factual "Problem:" paragraph per stage. A conversion step had added "Architekturlektion" lines; they were unsourced claims and were removed. Put new claims only where the task note asks (here: the intro and the agentic-era closing), and take everything else verbatim from `oldx/` or the original PDF.
