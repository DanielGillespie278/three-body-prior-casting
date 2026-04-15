# Three-Body Q4: Honest Symbolic Dynamics After Q3

**Type**: warm (prior cast + single-target frontier attack)  
**Date**: 2026-04-03  
**Model target**: GPT 5.4 Pro  
**Prior cast**: `docs/research/prompts/three_body_q4_prior_cast.py`  
**Preserved state**: `docs/research/prompts/three_body_q1_q2_result.md`, `docs/research/prompts/three_body_q3_result.md`  
**Chain**: starts after the corrected Q3 result; does not reopen Q1-Q3

---

## Starting point

Start from the preserved results in:
- `docs/research/prompts/three_body_q1_q2_result.md`
- `docs/research/prompts/three_body_q3_result.md`

The fixed 5D system is
\[
D_\tau s' + \frac{1}{4} Y s' = 4 \nabla_{S^2} U(s),
\qquad
Y' = \frac{1}{4} Y^2 + \frac{1}{2} |s'|^2 - 2 U(s),
\qquad
I' = Y I,
\]
on
\[
M_5 = T(B) \times \mathbb R_Y,
\qquad
B = S^2 \setminus \Delta.
\]

The settled Q1-Q3 facts are:
- exact physical energy `h` does not descend to `M_5`
- the invariant 5D decomposition is `P_-`, `P_0`, `P_+`
- the stationary skeleton is the ten hyperbolic equilibria recorded in `three_body_q1_q2_result.md`
- binary collision sits at the punctures `s -> Delta` and remains force-singular
- total collapse sits in the omitted size direction `I -> 0`
- there is no collision manifold inside `M_5`
- the clock `dt = I^(3/4) d tau` gives no binary regularization and only partial time-desingularization of triple collapse

Do **not** re-derive any of that.

---

## Live target: Q4 only

The next question is **not** "prove full symbolic dynamics."

The exact question is:

> What symbolic or topological coding object is honestly available now from the post-Q3 state, and what extra dynamical ingredient would be required to upgrade that to actual realization, forbidden-word theorems, or full-shift claims?

This is a separation problem:
- topology of `B = S^2 \setminus \Delta`
- versus dynamical realization by the actual 5D flow

---

## Hard constraints

- Do not reopen Q1, Q2, or Q3.
- Do not assert `pi_1(B) = F_2` implies full symbolic dynamics.
- Do not treat puncture hits as ordinary symbols; they are singular boundary events.
- Distinguish clearly:
  - closed loops in `B`
  - open orbit segments in `B`
  - asymptotic orbits
  - projected shape paths versus full 5D orbits
- If you choose a word code, specify exactly:
  - the alphabet
  - whether the code is based or free
  - how endpoint dependence is handled
  - whether the object being coded is a loop, an arc, or an itinerary
- Do not claim forbidden words unless you derive a genuine dynamical obstruction.
- Do not claim full shift unless you derive a return map / horseshoe / Markov-type mechanism.

---

## Required deliverables

Answer the following in order.

### Q4.1 The honest coding object

Work first at the topological level.

Derive:
1. the exact topology of `B = S^2 \setminus \Delta`,
2. the correct statement of `pi_1(B)`,
3. what symbolic object is naturally attached to:
   - a closed collision-free projected orbit,
   - an open collision-free projected orbit segment,
   - an orbit asymptotic to one of the Q2 equilibria.

If a word code is only defined after choosing a basepoint / closing arcs / adding reference connectors, say that explicitly.

### Q4.2 What Q1-Q3 already imply

Using only the settled Q1-Q3 structure, determine the strongest symbolic statement already earned.

For example:
1. does every collision-free projected segment determine a homotopy or free-homotopy class?
2. how do binary-collision terminations affect the code?
3. how does total collapse appear after projecting away size?
4. do the sign strata `P_-`, `P_0`, `P_+` add any immediate symbolic obstruction?
5. do the 10 hyperbolic equilibria already give a transition graph, or only a local skeleton?

State exactly what is proved and what is not.

### Q4.3 What would be needed for genuine symbolic dynamics

Now isolate the missing ingredient.

Answer:
1. what additional dynamical structure would be needed to prove actual word realization?
2. what additional structure would be needed to prove a full shift?
3. what additional structure would be needed to prove forbidden words?

Be concrete: return maps, transverse heteroclinics, horseshoes, Markov partitions, or another exact mechanism.

### Q4.4 Strongest honest theorem now

State the strongest theorem you can honestly defend from Q1-Q3 alone.

The likely shape is:
- a topological coding theorem for collision-free projected orbit segments,
- plus an explicit non-theorem:
  realization / forbidden words / full shift are not yet proved from the current structure.

If you can sharpen that, do so.

---

## Output contract

For each subquestion, provide:
1. the exact object under discussion,
2. the derivation or argument,
3. a theorem / proposition statement,
4. an explicit note where the argument stops and what extra ingredient would close it.

End with two sections titled:

## Strongest honest theorem for Q4

and

## What remains open after Q4

---

## Why this is the right next frontier

Q1 gave the invariant 5D geometry.  
Q2 gave the stationary skeleton.  
Q3 separated binary punctures from total collapse and ruled out naive collision-manifold claims.

So the next honest move is to decide what symbolic object the current structure really supports, before any claim about full shift, word realization, or global orbit classification.
