---
name: frontier-compression
description: Compress open or messy research problems into the smallest live lemma or counterexample gap. Use when proof programs drift, definitions are being conflated, a counterexample kills only part of a route, or when the real question is "what must be proven next?" rather than "solve the whole thing."
---

# Frontier Compression

Turn "huge open problem" into "exact smallest statement still controlling the program."

## The One Question

**What is the first genuinely unresolved implication or the smallest obstruction template now controlling the whole line?**

## When It Triggers

- Open math or theory sessions with multiple competing proof routes
- Research threads where objects are getting conflated
- A counterexample kills one route, but not the whole conjecture
- The user asks:
  - "what must be proven next?"
  - "what is the exact gap?"
  - "write a nudge"
  - "what does this imply?"
- Search or computation is broad, but the real bottleneck seems local
- A model is proving nearby theorems instead of the live one

## Deliverables

Every frontier-compression pass should try to produce these six artifacts:

1. **Dead routes**
   Proof programs or implications that are now falsified or irrelevant.
2. **Live objects**
   Exact definitions and notation for the entities that still matter.
3. **First failing implication**
   The earliest unproved step in the current proof program.
4. **Minimal obstruction template**
   The smallest witness pattern that would falsify the live implication.
5. **Verification harness**
   The exact search/test/procedure that targets that template.
6. **Strongest honest theorem**
   The narrowest true claim currently supported by proof or evidence.

If you cannot name all six, the frontier is probably still too diffuse.

## Workflow

### 1. Reset the objects

Write the core objects explicitly. Do not assume the current thread has kept them straight.

- Name each graph, hypergraph, matrix, or reduced object
- State what its vertices/rows/edges are
- Separate "witness object" from "ambient object"
- Separate submatrix/subgraph appearance from minor or obstruction significance

If two objects have been conflated, correct that before doing anything else.

### 2. Separate status by claim type

For each important claim, mark it as exactly one of:

- **Verified**
- **Conditional**
- **False**
- **Open**

Do not leave claims in the blurry state of "seems right" or "probably false."

### 3. Draw the proof-program chain

Write the current route as implications:

`A -> B -> C -> D`

Then find the **first** missing or false arrow. That arrow is the live gap. Do not reason downstream of a broken step unless you restate it conditionally.

### 4. Compress globally until the gap becomes local

Keep shrinking:

- global theorem
- restricted theorem
- local lemma
- smallest triple / cycle / witness pattern

Good compression often sounds like:

- not "prove bridge-kill"
- but "classify ear-triangle realization"

or

- not "classify all LP gaps"
- but "find the first nonrealizable triangle."

### 5. Build the obstruction template

If the live lemma is false, what is the smallest possible witness?

Spell it out as a pattern, not a vague counterexample request.

Examples of good templates:

- three pairwise adjacent reduced rows with no common rectangle
- projected odd cycle with no distance-2 ear chord
- state transition with exact threshold pass but no admitted action

If you cannot describe the obstruction template in one short block, the frontier is still too large.

### 6. Aim computation at the live template only

Do not brute-force the whole world.

Write or ask for the exact search that targets the compressed obstruction:

- `find_triangle_nonrealizable`
- `find_ear_chord_free_projected_cycle`
- `find_first_generation_shadow_conflict`

Broad search is acceptable only after the target pattern is explicit.

### 7. Emit the next theorem or the next nudge

After compression, produce one of:

- the next theorem statement to prove,
- the next counterexample template to search for,
- or a nudge that re-anchors another model onto the exact live gap.

## Nudge Pattern

When rescuing a drifting research thread, the nudge should usually contain:

1. **Accepted status**
   What is already settled.
2. **Critical correction**
   The exact object/implication currently being confused.
3. **Live target**
   The smallest statement still worth attacking.
4. **Hard constraints**
   Which dead routes not to revive.
5. **Required output**
   What the next answer must contain.

Good nudges do not add lots of new mathematics. They narrow the rail.

## Anti-Patterns

### 1. Proving the wrong theorem

The model solves a nearby problem and mistakes it for progress on the live frontier.

### 2. Object drift

Reduced rows become literal rows. Witness graph becomes ambient graph. Submatrix becomes minor.

### 3. Globalizing local evidence

"No small witness found" becomes "the theorem is true."

### 4. Downstream reasoning after an upstream break

If `A -> B` is broken, you cannot keep using `B` unconditionally.

### 5. Broad brute force before local formulation

If you cannot name the exact obstruction, enumeration is probably premature.

### 6. Overclaiming from computation

Search through `n=10` supports:

- "no witness found through n=10"

It does not support:

- "witness impossible."

## Output Template

Use this shape when the session needs compression:

### Dead Routes
- ...

### Live Objects
- ...

### First Failing Implication
- ...

### Minimal Obstruction Template
- ...

### Verification Harness
- ...

### Strongest Honest Theorem
- ...

### What Must Be Proven Next
- ...

## Polyomino Example

Compressed from:

- "Are hole-free polyomino rectangle-cover LPs integral?"

to:

- reduced rows vs literal rows
- `H_P` vs exact-2 witness graph `G_U`
- support-tree route false
- clique realization possibly true
- local triangle realization closed
- live frontier: distance-2 ear-chord existence on projected odd cycles

That is frontier compression. The unknown did not disappear; it got squeezed into one narrow door.

Worked result note:

- `docs/research/prompts/0061-clique-realization-ear-chord-frontier-result.md`
  records the transition from local triangle realization to global clique
  realization, and then compresses the remaining frontier to ear-chord
  existence on projected odd cycles.

## Rule

Do not leave a research thread at the level of "interesting." Compress it until the next unresolved statement is short enough to fit in one theorem line or one counterexample template.
