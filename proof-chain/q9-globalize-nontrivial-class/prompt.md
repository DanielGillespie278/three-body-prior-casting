# Three-Body Q9: First Nontrivial Equilibrium-to-Equilibrium Realization

**Type**: warm (prior cast + globalization attack)  
**Date**: 2026-04-03  
**Model target**: GPT 5.4 Pro  
**Prior cast**: `docs/research/prompts/three_body_q9_prior_cast.py`  
**Preserved state**: `docs/research/prompts/three_body_q1_q2_result.md`, `docs/research/prompts/three_body_q3_result.md`, `docs/research/prompts/three_body_q4_result.md`, `docs/research/prompts/three_body_q5_result.md`, `docs/research/prompts/three_body_q6_result.md`, `docs/research/prompts/three_body_q7_result.md`, `docs/research/prompts/three_body_q8_result.md`  
**Chain**: starts after the corrected Q8 result; does not reopen Q1-Q8

---

## Starting point

Start from the preserved results in:

- `docs/research/prompts/three_body_q1_q2_result.md`
- `docs/research/prompts/three_body_q3_result.md`
- `docs/research/prompts/three_body_q4_result.md`
- `docs/research/prompts/three_body_q5_result.md`
- `docs/research/prompts/three_body_q6_result.md`
- `docs/research/prompts/three_body_q7_result.md`
- `docs/research/prompts/three_body_q8_result.md`

The settled Q8 fact is:

- there exists an exact section-to-section orbit segment in `P_-`
- its projected path stays in a puncture annulus
- it winds once around a chosen binary puncture
- therefore it realizes a genuinely nontrivial groupoid class in `B`

Do **not** spend Q9 proving another local puncture-collar segment. That frontier is closed.

---

## Live target: Q9 only

The exact question is:

> Can one local nontrivial annular segment from Q8 be globalized to a genuine asymptotic orbit, giving the first equilibrium-to-equilibrium realization whose projected class in `B` is genuinely nontrivial? If not, compress the failure to the exact splicing blocker.

This is still **not** symbolic dynamics and **not** a family-level realization theorem.

---

## Hard constraints

- Do not reopen Q1-Q8.
- Do not prove another local annular winding segment.
- Do not conflate:
  - existence of a local nontrivial class
  - existence of a full asymptotic orbit containing such a segment
  - existence of a transition graph
- The default live family is the off-`P_0` `(+ -> -)` Lagrange family, because:
  - Q5 singles it out as the unique codim-zero off-`P_0` family in the generic filter
  - Q8’s annular winding segment already lives in `P_-`
- You may choose a different exact route only if you show it is strictly smaller
- Any proposed theorem must include **carrier control**:
  - prove the full orbit actually enters and exits a puncture annulus
  - not just that its projected class could be nontrivial in principle
- If the proof fails, compress to the first exact globalization or splicing lemma

---

## Required deliverables

Answer the following in order.

### Q9.1 Compress the frontier first

Provide:

1. **Dead routes**
   - which Q8-style local arguments no longer count as progress
2. **Live objects**
   - exact asymptotic object under attack
   - exact projected coding object
   - exact annular segment object available from Q8
3. **First failing implication**
   - where the route from "local nontrivial segment exists" to "nontrivial equilibrium-to-equilibrium realization exists" first breaks
4. **Minimal obstruction template**
   - the smallest way globalization can fail

Q9 begins with this compression, not with immediate proof search.

### Q9.2 Choose the smallest globalization target

Choose one exact asymptotic route.

By default, compare candidates inside `\mathcal L^\uparrow \to \mathcal L^\downarrow`, for example:

1. same-shape `L^+ up -> L^+ down` with nontrivial projected loop class
2. a cross-shape member of `\mathcal L^\uparrow \to \mathcal L^\downarrow`

If you choose a different family or a different formulation, justify why it is smaller than the default globalization route from Q8.

### Q9.3 Set up and attack the globalization problem

For the chosen target, state:

1. the exact asymptotic endpoint data
2. the exact invariant stratum
3. the exact nonemptiness or splicing statement
4. the exact carrier-control statement needed to certify nontriviality in `B`

Examples of acceptable exact targets:

- a full heteroclinic `x(\tau)` whose projected path contains a winding-one annular subsegment
- a theorem that an unstable branch from the source hits an entrance section of the annulus and a stable branch from the target hits an exit section, so the Q8 segment can be spliced in

Then try to prove one actual nontrivial equilibrium-to-equilibrium realization.

If you succeed, determine exactly which Q4 object is realized:

- a loop class in `\pi_1(B,c)`
- or a groupoid class in `\Pi_1(B)(c_-,c_+)`

If you fail, then:

1. isolate the first exact missing lemma
2. classify the blocker as:
   - global stable/unstable intersection
   - section-hitting / entrance-exit control
   - compactness away from punctures
   - splicing / shadowing
   - or another exact mechanism
3. give the smallest verification harness that directly targets that blocker

### Q9.4 Strongest honest theorem now

State the strongest theorem you can honestly defend after the Q9 attack.

Possible honest outcomes include:

- one first genuinely nontrivial equilibrium-to-equilibrium realization
- or one theorem reducing the entire frontier to a single exact globalization lemma

Either is acceptable if honestly earned.

---

## Output contract

For each subquestion, provide:

1. the exact object under discussion
2. the derivation / setup
3. a proposition / theorem statement
4. an explicit note where the argument stops, if it stops

End with two sections titled:

## Strongest honest theorem for Q9

and

## What remains open after Q9

---

## Why this is the right next frontier

Q8 proved that a genuinely nontrivial projected class in `B` can be realized locally by an exact reduced orbit segment.

So the live bottleneck is no longer topological realization at the local level.

It is the **globalization step**:

- can such a nontrivial annular excursion be attached to genuine asymptotic ends?

That is the smallest theorem that would upgrade the local nontrivial Q8 realization into the first genuinely nontrivial equilibrium-to-equilibrium realization.
