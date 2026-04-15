# C — Structure-First (Memory Layout) Cognitive Mode

**Core question the model asks:** "What is the exact physical layout of this data?"

## Behavioral Signature

When a prior cast uses C structs with `#define` constants and `static const` arrays, the model enters a **layout-first** reasoning mode:

1. Treat struct fields as physical memory positions
2. Respect field ordering as meaningful (not just named slots)
3. Derive computations that respect the exact dimensionality of the fields
4. Produce exact numeric outputs, not approximations

The `struct` with explicit sizing and `#define` constants is the active ingredient. It makes the model treat every field as a **physical slot with an address**, not an abstract property. This activates the model's training on systems programming where field ordering = memory layout = correctness.

## Empirical Profile

### Weight Compilation (Prompt 0024, 2026-03-16)

- **Task:** Compile a transformer interpreter into exact attention weight matrices
- **Result:** GPT 5.4 Pro produced exact weight matrices. Struct field ordering mirrored embedding dimension assignment — the cast language matched the compilation target
- **Key behavior:** Model derived weights analytically from the struct layout, not iteratively

### Correction-to-Compilation Bridge (Prompt 0047, 2026-03-22)

- **Task:** Derive promotion theorem, capacity bounds, falsifier for correction compilation
- **Think time:** 30 minutes (GPT Pro)
- **Result:** Exact promotion theorem, stable-rank packing on correction Jacobians, plus a falsifier
- **Key behavior:** Constants and memory layout forced derivation on compiled dims instead of drifting into generic discussion. Eight numbered traps prevented bad shortcuts.

### Model Self-Report (0047)

> "It helped a lot as a specification language. It helped only a little as Python. If the same content had been written as a clean Rust/C header-style schema or even a formal IDL, it would have been almost as useful. If it had been written as loose prose, it would have been much less useful."

## Structural Elements and Their Effects

| Element | Effect on model cognition |
|---------|--------------------------|
| `struct X { int field; }` | "This is a physical slot" -> model computes exact values for it |
| `#define CONSTANT 16` | "This is fixed at compile time" -> model never varies it |
| `static const` arrays | Lookup tables baked into the binary -> model uses them as ground truth |
| `typedef` | Creates a named type the model tracks through transformations |
| `enum` | Exhaustive case list -> model checks all cases |
| Field ordering in struct | Model treats order as meaningful (memory layout) |
| `sizeof()` references | Activates exact-size reasoning |

## When to Use

- Weight compilation / exact numeric derivation
- Hardware specs, register allocation
- Any task where field ordering matters
- Exact contracts where approximation is failure
- Systems where "what is the memory layout?" is the right first question

## When NOT to Use

- Data labeling / classification (TypeScript is better)
- Behavioral constraints (Python method names are better waypoints)
- Tasks requiring rapid iteration (C's exactness slows exploratory passes)
- High-level algorithm design (Julia comprehension-first is better)

## C-in-Python Hybrid

The strongest validated cast for **derivation tasks about deployed systems**: C structs carry the deployed constants (dimensions, field counts, exact values), wrapped in Python classes that carry the traps and decision procedures. Validated on Prompt 0047 where it produced:

1. Fixed the problem geometry (constants forced derivation on correct dims)
2. Traps prevented 8 numbered bad shortcuts
3. Dataclass contracts forced derivation shape
4. Stopped 3 premature moves

Use C-in-Python when the task is "derive a theorem about a specific deployed system with known constants."

## Relationship to Julia

Both activate structure-first reasoning, but:
- **C**: "What is the memory layout?" -> exact numeric contracts, physical slots
- **Julia**: "What are the logical components?" -> algorithm design, mathematical objects

C structs feel like hardware registers. Julia structs feel like mathematical objects. For exact computation, C wins. For algorithmic reasoning, Julia wins.
