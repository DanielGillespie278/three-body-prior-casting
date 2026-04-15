# TypeScript — Inspection-First Cognitive Mode

**Core question the model asks:** "Does this data match this shape?"

## Behavioral Signature

When a prior cast uses TypeScript interfaces with `readonly` fields, the model enters an **inspection loop**:

1. Load data
2. Check if data matches the interface contract
3. If mismatch → inspect specific records to understand why
4. Adjust rules → re-run → check shape again

The `readonly` constraint on typed fields is the active ingredient. It makes the model treat the task as **shape validation** rather than procedure design. The model builds a classifier, runs it, checks the output distribution against the interface contract, and iterates. Three iterations is typical.

## Empirical Profile (Cast 3c, 2026-04-06)

- **Task:** Semantic relabeling of 32,490 conversation turns across 7 basins
- **Think time:** 10m 11s (pure TS), 11m 48s (TS+Python hybrid)
- **Time to first full corpus run:** ~30% through thinking trace
- **Total classifier iterations:** 3 (v1 → v2 → conservative3)
- **Architecture:** Hierarchical decision tree with helper functions (`strong_p0_request()`, `technical_investigation()`, etc.)
- **How it fixes errors:** Adjusts if/elif thresholds in the decision tree
- **Override rate achieved:** 12.4% first pass → iterated toward 15-25% target
- **Lines of thinking:** 4,935 at 11min mark

## Inspection Depth

Strongest of all 4 variants tested. Pure TS found:
- Duplicate text distributions across basins
- P6_mapping misclassifications with specific examples
- Phrase cross-tabs per basin
- Checked for available ML models in the sandbox
- Sampled all confusion pairs with surrounding conversation context
- Validated 40 random samples from override candidates before committing

## Structural Elements and Their Effects

| Element | Effect on model cognition |
|---------|--------------------------|
| `interface X { readonly field: Type }` | "This field exists and is immutable — does the data have it?" → drives data inspection |
| `extends` relationships | "GoldTurnRecord extends TurnRecord" → the model checks parent fields before adding gold fields |
| Union types (`Basin = "P0" \| "P1" \| ...`) | "These are the only valid values" → model checks for values outside the union |
| `readonly` arrays | "This list is fixed" → model treats constraint lists as lookup tables, not mutable state |
| Numeric literal types | `sample_size: 100` → model treats as hard gate, not suggestion |

## When to Use

- Data labeling / classification tasks
- Schema validation
- Output contract enforcement
- Any task where the model should **look at the data before acting**
- Quality audit passes (the model inspects rather than assumes)

## When NOT to Use

- Tasks requiring complex judgment procedures (Python is better)
- Mathematical derivation (Julia/C is better)
- Behavioral constraint enforcement where methods need named waypoints

## Key Finding

The `readonly interface` pattern produces a validate-iterate loop that reaches actionable output faster than Python's design-then-run approach. For labeling tasks with target distributions, this is the decisive advantage — the model runs, checks output against the contract, and adjusts. Python models design more elaborate scoring systems but take 2x longer to reach a runnable state.

## Combinability

TS+Python hybrid produced the strongest **output contract reasoning** — TypeScript handled "what must the output look like" while Python handled "how to make judgment calls." But the hybrid was slower to start executing because the Python methods pulled attention toward decision procedures before data examination. Use hybrid only when the judgment procedure is genuinely complex enough to warrant it.
