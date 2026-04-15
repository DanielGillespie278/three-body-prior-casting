# Three-Body Q7: First Nonconstant Projected-Shape Connection

**Type**: warm (prior cast + compressed frontier attack)  
**Date**: 2026-04-03  
**Model target**: GPT 5.4 Pro  
**Prior cast**: `docs/research/prompts/three_body_q7_prior_cast.py`  
**Preserved state**: `docs/research/prompts/three_body_q1_q2_result.md`, `docs/research/prompts/three_body_q3_result.md`, `docs/research/prompts/three_body_q4_result.md`, `docs/research/prompts/three_body_q5_result.md`, `docs/research/prompts/three_body_q6_result.md`  
**Chain**: starts after the corrected Q6 result; does not reopen Q1-Q6

---

## Starting point

Start from the preserved results in:

- `docs/research/prompts/three_body_q1_q2_result.md`
- `docs/research/prompts/three_body_q3_result.md`
- `docs/research/prompts/three_body_q4_result.md`
- `docs/research/prompts/three_body_q5_result.md`
- `docs/research/prompts/three_body_q6_result.md`

The settled Q6 fact is:

- there is one actual off-`P_0` heteroclinic
  \[
  (L^+,0,+2\sqrt6)\to(L^+,0,-2\sqrt6)
  \]
  obtained from an invariant fixed-shape line
- its projected shape path is constant, so it realizes only the trivial projected class in `B`

Do **not** spend Q7 on another same-shape invariant-line Riccati orbit. That mechanism is now understood and it does not advance the nontrivial coding frontier.

---

## Live target: Q7 only

The exact question is:

> What is the smallest live theorem after Q6 that can produce an actual connection with **nonconstant projected shape**? Can you prove one such connection? If not, compress the failure to the exact smallest missing lemma.

This is still **not** a full realization theorem and **not** symbolic dynamics.

---

## Hard constraints

- Do not reopen Q1-Q6.
- Do not attack another same-shape fixed critical-shape line.
- Do not conflate:
  - nonconstant projected shape
  - nontrivial projected class in `B`
  - and full symbolic realization
- Prefer an **isolated forced-`P_0` codimension-zero channel** over the family-sized channel `\mathcal E^\downarrow \to \mathcal E^\uparrow`.
- Choose **one exact pair** of full equilibria, not just a family label.
- State explicitly that the ambient stratum is `P_0` unless you give a reason otherwise.
- Do not claim existence from dimension counting or monotonicity alone.
- If the proof fails, compress to the exact missing lemma inside `P_0`.

---

## Recommended target class

The preferred Q7 targets are the isolated forced-`P_0` codimension-zero channels:

- `\mathcal E^\downarrow \to \mathcal L^\uparrow`
- `\mathcal E^\downarrow \to \mathcal L^\downarrow`
- `\mathcal L^\uparrow \to \mathcal E^\uparrow`
- `\mathcal L^\downarrow \to \mathcal E^\uparrow`

Only attack `\mathcal E^\downarrow \to \mathcal E^\uparrow` if you give a concrete reason that the family-sized case is easier or structurally more informative.

---

## Required deliverables

Answer the following in order.

### Q7.1 Choose the first nonconstant-shape target

Choose one exact full-equilibrium pair from the isolated forced-`P_0` codimension-zero channels.

You must:

1. give the exact source and target equilibria
2. explain why this is the best next target after Q6
3. explain why the projected shape path, if realized, would have to be nonconstant

### Q7.2 Set up the exact existence problem in the correct stratum

For your chosen target, state:

1. the exact ambient invariant set
2. the exact manifolds or sections involved
3. the exact nonemptiness statement to prove
4. every monotone or structural identity you are allowed to use inside `P_0`

In particular, if you use the preserved identity
\[
Y' = 2K + \frac14 |s'|^2,
\]
then on `P_0` you may specialize it to
\[
Y' = \frac14 |s'|^2.
\]

Examples:

- `W^u_{P_0}(p) \cap W^s_{P_0}(q) \neq \varnothing`
- or an equivalent section-to-section problem inside `P_0`

### Q7.3 Attack existence of one nonconstant-shape connection

Try to prove one actual connection.

If you can prove it, then also determine:

1. whether the projected shape path is indeed nonconstant
2. whether its resulting class in `B` is:
   - trivial
   - nontrivial
   - or still not computable from the proved information

If you cannot prove existence, then:

1. state the strongest conditional theorem available
2. isolate the smallest missing lemma
3. say whether the blocker is:
   - compactness away from punctures
   - global stable/unstable intersection in `P_0`
   - transversality
   - variational realization
   - or something else

### Q7.4 Strongest honest theorem now

State the strongest theorem you can honestly defend after this Q7 attack.

Possible honest outcomes include:

- one actual nonconstant-shape connection theorem
- one theorem that the first nonconstant-shape frontier has been reduced to one exact missing lemma

Either is acceptable if honestly earned.

---

## Output contract

For each subquestion, provide:

1. the exact object under discussion
2. the derivation / setup
3. a proposition / theorem statement
4. an explicit note where the argument stops, if it stops

End with two sections titled:

## Strongest honest theorem for Q7

and

## What remains open after Q7

---

## Why this is the right next frontier

Q6 proved that the transition machine is not empty, but it did so only through a constant-shape invariant-line orbit. That closes the first-existence question while leaving the Q4 realization gap essentially untouched.

So the next live bottleneck is no longer:

- "does any actual connection exist at all?"

It is:

- "can one actual connection be proved whose projected shape path is nonconstant?"

That is the smallest theorem that can begin to interact nontrivially with the Q4 coding object.
