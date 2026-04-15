# Language Selection Guide

Pick the cast language by asking: **"What cognitive mode does this task need?"**

## Decision Tree

```
What should the model do FIRST?

├── Look at the data before acting?
│   └── TypeScript (inspection-first)
│
├── Build a decision procedure?
│   └── Python (procedure-first)
│
��── Understand how a system works before extending it?
│   └── Julia (comprehension-first)
│
���── Compute exact values from a known layout?
│   └── C (layout-first)
│
├── Enforce who can modify what?
��   └── Rust (boundary-first) [hypothesized]
│
└── Multiple of the above?
    └── Multi-language cast (see Combinations below)
```

## Quick Reference

| Task type | Language | Why | Evidence |
|-----------|----------|-----|----------|
| Data labeling / classification | **TypeScript** | Inspection loop: run, check shape, iterate | **Supported** — 4-way A/B, Cast 3c |
| Schema validation / output contracts | **TypeScript** | readonly interfaces = shape contracts | **Supported** — 4-way A/B |
| Agent behavioral constraints | **Python** | Method names as attention waypoints | **Observed** — personality harness, multiple casts |
| Complex judgment calls | **Python** | Patch-chain for edge cases | **Supported** — 4-way A/B (22-iteration trace) |
| Mathematical derivation | **Julia** | Comprehension-first, fewer iterations | **Observed** — CUE moments (0108), trading MC |
| Algorithm design / research | **Julia** | Structural decomposition before execution | **Observed** — multiple research prompts |
| Weight compilation / exact numerics | **C** | Field ordering = memory layout = dimensions | **Supported** — Prompts 0024, 0047 |
| Derivation about deployed systems | **C-in-Python** | C constants + Python traps | **Supported** — Prompt 0047 |
| Mutation/ownership enforcement | **Rust** | Borrow semantics shape access reasoning | **Hypothesized** |
| Error propagation / service contracts | **Go** | Error tuples force failure handling | **Hypothesized** |
| Data invariants / relationship rules | **SQL** | CHECK/FK constraints as hard truth | **Hypothesized** |

## Combinations (Multi-Language Casts)

When a task has multiple cognitive responsibilities, use multiple languages in the same cast.

| Combination | Use when | Effect |
|-------------|----------|--------|
| **TS + Python** | Need to inspect data AND make judgment calls | TS handles "what must the output look like", Python handles "how to decide" |
| **C-in-Python** | Derive theorems about a system with known constants | C carries exact dims/values, Python carries traps and decision procedures |
| **TS + Julia** | Classify data that requires structural comprehension | TS drives data inspection, Julia drives system understanding |

**Warning:** TS+Python hybrid is slower to start executing than pure TS. The Python methods pull attention toward designing procedures before looking at data. Use the hybrid only when the judgment procedure genuinely can't be expressed as TypeScript interfaces.

## Evidence Levels

| Level | Meaning | Languages at this level |
|-------|---------|------------------------|
| **Supported** | Controlled A/B with measurable delta | TypeScript, Python, Julia, C, C-in-Python |
| **Observed** | Consistent in internal tests, no ablation | Julia (research), Python (behavior) |
| **Hypothesized** | Plausible from training corpus, no isolation | Rust, Go, SQL |

## Critical Finding: Inspection ≠ Learnability (2026-04-06)

The 4-way shootout on basin relabeling revealed that **the best data inspector does not produce the best training labels.** When gold labels from all 4 variants were used to train the same BGE-MLP classifier:

| Gold set | Override rate | MLP accuracy | vs baseline |
|----------|-------------|-------------|-------------|
| **Julia** | 15.2% | **75.6%** | **+6.9pp** |
| TS+Python | 15.2% | 70.1% | +1.4pp |
| Python | 10.1% | 69.1% | +0.3pp |
| Original | — | 68.7% | baseline |
| TypeScript | 14.5% | 68.4% | -0.4pp |

TypeScript found the most errors but its labels are **less learnable than the original**. Julia found fewer errors but its corrections respect the embedding geometry — turns moved to labels where they're geometrically separable in 1024d BGE space.

**Implication**: For tasks where the output feeds a downstream classifier, use **Julia** (comprehension-first) — not TypeScript. TypeScript is right when the human reviews the output. Julia is right when a model consumes the output.

| Downstream consumer | Best cast language | Why |
|--------------------|--------------------|-----|
| Human reviewer | TypeScript | Inspection finds the most errors for human judgment |
| Classifier/model training | Julia | Comprehension produces geometrically separable corrections |
| Hybrid (human + model) | TS+Python | Second-best on both axes |

## Anti-Patterns

| Anti-pattern | What happens | Fix |
|--------------|-------------|-----|
| Python for data labeling | Model designs scoring systems instead of inspecting data | Use TypeScript (human review) or Julia (classifier training) |
| TypeScript for classifier training data | Aggressive corrections create embedding-space noise | Use Julia |
| TypeScript for behavioral constraints | Model validates shape but doesn't anchor on method names | Use Python |
| Julia for rapid iteration tasks | Model comprehends deeply but iterates slowly | Use TypeScript |
| C for high-level algorithm design | Model gets stuck on exact layout, misses the algorithm | Use Julia |
| Any language without domain constants | Cast activates the mode but has nothing to reason about | Always include deployed values |

## Detailed Profiles

Each language has a full behavioral profile with empirical data:

- [TypeScript](typescript.md) — inspection-first, validate-iterate loop
- [Python](python.md) — procedure-first, design-patch chain
- [Julia](julia.md) — comprehension-first, understand-then-build
- [C](c.md) — layout-first, exact numeric derivation
- [Rust](rust.md) — boundary-first, ownership enforcement (hypothesized)
