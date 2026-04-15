# Python — Procedure-First Cognitive Mode

**Core question the model asks:** "How do I decide what to do with this data?"

## Behavioral Signature

When a prior cast uses Python classes with methods, the model enters a **procedure design loop**:

1. Load data
2. Investigate distributions, frequencies, edge cases
3. Design a scoring/decision procedure
4. Patch the procedure for each failure mode discovered
5. Repeat patching until target metrics are hit

The `def method_name()` pattern is the active ingredient. It makes the model treat the task as **building a decision procedure** rather than validating a shape. Method names become named waypoints the model returns to when adjusting behavior. The model writes functions that wrap previous functions, accumulating patches.

## Empirical Profile (Cast 3c, 2026-04-06)

- **Task:** Semantic relabeling of 32,490 conversation turns across 7 basins
- **Think time:** 57m 46s (longest of all 4 variants)
- **Time to first full corpus run:** ~70% through thinking trace
- **Total classifier iterations:** 22 named prediction versions (preds1 → preds22)
- **Architecture:** Patch chain — each function wraps the previous predictions and applies targeted regex fixes
- **How it fixes errors:** Writes a new regex pattern for each specific failure case
- **Override rate achieved:** 15.9% (within target)
- **Lines of thinking:** 8,986

## Investigation Depth

Second-deepest of the 4 variants, but investigation served a different purpose than TypeScript's. Python investigated to **design better procedures**, not to validate output shape:

- Built n-gram frequency tables per basin (top 40 terms each)
- Computed confidence distributions by relabel_source
- Quantified 3,000+ confusion pairs with regex counters
- Sampled 15-20 records per basin for manual inspection
- Read the entire original labeler code (500+ lines) and understood every scoring weight
- Printed full conversations to understand context patterns
- Computed transition matrices and self-loop rates

## Patch Chain Pattern (Signature Behavior)

The Python model's defining characteristic: 22 incrementally accumulated prediction passes.

```
preds1:  initial rule-based pass
preds2-8:  P0/P2 confusion patches (can_you + no warm → P0)
preds9-13: P3/voltage Spud art patches (imagine + image → P0)
preds14-18: short turn + ingress patches
preds19-22: personality/autonomy edge case patches
```

Each patch is a standalone function:
```python
def patch_remaining_p2_no_tech(preds):
    out = dict(preds)
    for k, lab in list(out.items()):
        if lab != 'P5_technical': continue
        # ... targeted regex for this specific case
    return out
```

This is procedure-first reasoning: "I found a problem → I write a function to fix it → I compose it with the previous fixes." TypeScript would instead adjust the thresholds in the existing decision tree.

## Structural Elements and Their Effects

| Element | Effect on model cognition |
|---------|--------------------------|
| `class X:` with methods | "This is a system of decisions" → model designs decision procedures |
| `def method_name(self, ...)` | Named waypoint for attention — model returns to it when refining |
| `__init__` fields | Default state that constrains the procedure |
| Class-level constants (lists, dicts) | Lookup tables for the procedure — model uses these as kill lists |
| Method return dicts | Shapes the output of each decision step |
| Inner classes | Nested decision scopes — model treats as sub-procedures |

## When to Use

- Agent behavioral constraints (role definitions, kill lists)
- Complex judgment calls requiring named decision steps
- Tasks where the model needs to build **procedures that other code calls**
- Constraint enforcement where method names serve as attention anchors
- Any task where "how to decide" matters more than "what the data looks like"

## When NOT to Use

- Data labeling / classification (TypeScript is faster to actionable output)
- Schema validation (TypeScript readonly interfaces are stronger)
- Mathematical derivation (Julia/C is better)
- Tasks where the model should inspect before acting (Python pulls toward designing before looking)

## Key Finding

Python produces the most **nuanced edge-case handling** of all variants — the 22-iteration patch chain catches cases that a 3-iteration TS decision tree misses. But it takes 2x longer to reach a runnable state. The method-name-as-waypoint effect is real and valuable for behavioral constraints, but counterproductive for data tasks where the model should validate-iterate, not design-patch.

## Known Anti-Pattern

Python casts can activate **over-investigation**: the model spends extensive time building frequency tables, n-gram analyses, and distribution summaries before writing any classifier. For data tasks, this means the model understands the problem deeply but delays execution. TypeScript's shape-validation loop is faster because it runs first and investigates only what the output mismatch reveals.
