# Task: 09a_Rekursion

## Course Context

**Course**: "Programming and Databases" — civil/environmental engineering, 1st semester, University of Rostock.

**What we are doing**: Redesigning 13 sessions of lecture slides (`.qmdx` Quarto format with companion Jupyter notebooks) around agentic coding tools (Claude Code, GitHub Copilot, Cursor).

**Why**: AI tools are now standard in engineering practice. The course shifts its pedagogical model from "write code from scratch" to **Understand → Modify → Verify AI-generated code**. Students still need genuine Python competence, computational thinking, and engineering judgment — but they acquire it by reading, questioning, and verifying AI output rather than by typing code from a blank page.

**Goal**: Students leave able to (1) read and understand AI-generated Python, (2) verify it meets the engineering requirement, (3) debug and modify it confidently. The agentic cycle — **prompt → generate → understand → verify → iterate** — is woven into every session.


| Field | Value |
|-------|-------|
| **New file** | `../09a_Rekursion.qmdx` |
| **Source file** | `../oldx/04b_Rekursion.qmdx` |
| **Block** | Block 5 — Problem Classes |
| **Session** | S09 |
| **Status** | MOVED from Block 3 + REFRAMED |

## Instructions

1. Use `../lecture_skill/SKILL.md` for `.qmdx` authoring conventions. Do NOT open completed lectures in `lectures/` to check patterns — the skill has everything.
2. Open the source file listed in the metadata above. Use the **Change Notes** to transform it — the **Summary**, **Main topics**, and **Key takeaways** give context.
3. Apply every item in the **Change Notes** below:
   - ADD the specified content (new slides, callouts, sections).
   - REMOVE or REDUCE the specified content.
   - REFRAME the specified existing content with the new angle described.
   - Add the specified symbols at the indicated locations.
4. Write the result to:
   - `../09a_Rekursion.qmdx`

---

### 09a_Rekursion

**Block**: Block 5 — Problem Classes | **Session**: S09
**Status**: MOVED from Block 3 + REFRAMED | **Primary symbols**: 🔄
**Source file**: `oldx/04b_Rekursion.qmdx`

#### Summary: Recursive Functions

Moved to Block 5 and reframed as a divide-and-conquer strategy, not a Python
language feature. Receives the stack/heap slides with the Manim videos from
`01c_Computerhardware` (both use the recursion s(n)); the call stack itself is known
from `06a_Funktionen` (S06). Engineering examples from BIM hierarchy traversal replace
the canonical factorial; spatial subdivision (quadtree) moved to `11a_Raster_Simulation`.

#### Main topics

- Recursion as divide-and-conquer; recursive functions; base case and recursive case
- Preventing infinite recursion
- **[RECEIVED from 01c_Computerhardware]** Stack grows with every recursive call; stack
  overflow and `RecursionError` (Manim videos `manim_stack_heap`, `manim_call_stack`)
- **[ADDED]** BIM hierarchy traversal; recursion vs iteration (spatial subdivision moved to `11a_Raster_Simulation`)

#### Key takeaways

- Recursion is a strategy for problems that decompose into smaller same-type instances.
- BIM models and trees are natural recursive structures in civil engineering.
- Every recursive call adds a frame; without a base case the stack overflows.

#### Change Notes

**Content to ADD**:
- Divide-and-conquer framing (~2 slides): recursion is a strategy; problems that
  decompose into smaller same-type problems are candidates.
- BIM hierarchy traversal (~3 slides): Building → Floors → Rooms → Elements; each
  level delegates to the same function. AI generates; students verify base case and
  recursive step.
- **[MOVED to 11a_Raster_Simulation]** Spatial subdivision example (~2 slides): quadtree for
  geographic data; it fits the raster resolution topic there.
- Recursion vs iteration comparison (~2 slides): when each is appropriate; stack depth
  constraints.

**Content to REMOVE or REDUCE**:
- REPLACE the notes "Aus S02: Call-Stack … in Session 02 erklärt" with the two stack
  slides received from `01c` (at "Rekursion in Python" / "Achtung: Endlosrekursion");
  the call stack itself is recalled from `06a` (S06).
- REDUCE factorial example: keep as minimal intro; engineering examples are primary.

**Content to REFRAME**:
- "Recursion is how Python handles self-reference" → "Recursion is a divide-and-
  conquer strategy for hierarchical engineering data."

**Agentic workflow integration**:
- "When AI generates a recursive function: verify base case, trace first two recursive
  calls, check stack depth for expected input size."
- Callout (from `01c`): "When AI generates deep recursion, it may not know your
  system's stack size."

**Symbols to add**: 🔄 on divide-and-conquer diagram.

**Cross-references**:
- → `06a_Funktionen` (S06): call stack and frames — reference, don't repeat
- → `09b_Algorithmen` (S09): recursion as a divide-and-conquer algorithm strategy
- → `11a_Raster_Simulation` (S11): quadtree as a raster with adaptive resolution (moved there)
