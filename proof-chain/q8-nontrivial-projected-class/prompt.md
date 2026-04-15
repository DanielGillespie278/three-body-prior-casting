# Three-Body Q8: First Genuinely Nontrivial Projected Class

**Type**: warm (prior cast + frontier-compressed attack)  
**Date**: 2026-04-03  
**Model target**: GPT 5.4 Pro  
**Prior cast**: `docs/research/prompts/three_body_q8_prior_cast.py`  
**Preserved state**: `docs/research/prompts/three_body_q1_q2_result.md`, `docs/research/prompts/three_body_q3_result.md`, `docs/research/prompts/three_body_q4_result.md`, `docs/research/prompts/three_body_q5_result.md`, `docs/research/prompts/three_body_q6_result.md`, `docs/research/prompts/three_body_q7_result.md`  
**Chain**: starts after the corrected Q7 result; does not reopen Q1-Q7

---

## Starting point

Start from the preserved results in:

- `docs/research/prompts/three_body_q1_q2_result.md`
- `docs/research/prompts/three_body_q3_result.md`
- `docs/research/prompts/three_body_q4_result.md`
- `docs/research/prompts/three_body_q5_result.md`
- `docs/research/prompts/three_body_q6_result.md`
- `docs/research/prompts/three_body_q7_result.md`

The settled Q7 fact is:

- there is one actual forced-`P_0` heteroclinic
  \[
  (L^+,0,+2\sqrt6)\to(E_3,0,+\sqrt{20\sqrt2})
  \]
  whose projected shape path is nonconstant
- but the completed projected path lies in a contractible collision-free isosceles arc
- so the realized class is still topologically simple, not a puncture-winding or otherwise genuinely nontrivial class in `B`

Do **not** spend Q8 on another connection whose projected image is trapped in an obviously contractible arc or line.

---

## Live target: Q8 only

The exact question is:

> What is the smallest live theorem after Q7 that can realize a **genuinely nontrivial projected class in** `B`? Is the smallest route still an equilibrium-to-equilibrium connection, or has it shifted to a section-to-section orbit segment? Prove one if possible; otherwise compress the failure to the exact first blocker.

This is still **not** symbolic dynamics and **not** a full realization theorem for all words.

---

## Hard constraints

- Do not reopen Q1-Q7.
- Do not conflate:
  - nonconstant projected shape
  - nontrivial projected class in `B`
  - puncture winding
  - connector-dependent free-group words
- Audit candidate projected carriers first:
  - if the projected image is confined to a contractible collision-free arc, line, or disk-like patch, that route is topologically trivial for Q8 purposes
- Do not assume another heteroclinic is automatically the smallest route
- You are allowed to choose between:
  - one exact full-equilibrium pair
  - or one exact section-to-section segment in a prescribed groupoid class
- Do not jump to periodic loops, forbidden words, or horseshoes
- If the proof fails, compress to the first exact obstruction and give a verification harness

---

## Required deliverables

Answer the following in order.

### Q8.1 Compress the frontier first

Before choosing a target, provide:

1. **Dead routes**
   - which natural continuations from Q6/Q7 are automatically topologically trivial
2. **Live objects**
   - exact ambient object
   - exact projected coding object
3. **First failing implication**
   - where the route from "actual connection exists" to "nontrivial projected class exists" first fails
4. **Minimal obstruction template**
   - the smallest pattern that still blocks nontriviality

Do this explicitly. Q8 begins with frontier compression, not with a blind theorem attack.

### Q8.2 Choose the smallest live target

Choose one exact target after the compression step.

You must decide between:

1. an exact equilibrium-to-equilibrium connection whose projected class can be nontrivial
2. an exact section-to-section orbit segment in a prescribed nontrivial groupoid class

State why your chosen route is smaller than the alternative.

### Q8.3 Set up and attack the exact realization problem

For the chosen target, state:

1. the exact ambient invariant set or section pair
2. the exact nonemptiness or realization statement
3. the exact projected carrier in `B`
4. why that carrier is not obviously contractible in the relevant endpoint-relative sense

Then try to prove one realized nontrivial class.

If you succeed, determine exactly which canonical Q4 object is realized:

- a groupoid class in `\Pi_1(B)(p,q)`
- or a conjugacy class in `F_2`

If you fail, then:

1. isolate the first exact missing lemma
2. say whether it is:
   - a compactness problem
   - a global intersection problem
   - a section construction problem
   - a variational realization problem
   - or a topology-of-carrier obstruction
3. give the smallest verification harness that directly targets that blocker

### Q8.4 Strongest honest theorem now

State the strongest theorem you can honestly defend after the Q8 attack.

Possible honest outcomes include:

- one first realized genuinely nontrivial projected class
- or one theorem that the first nontrivial-class frontier has been reduced to one exact blocker

Either is acceptable if honestly earned.

---

## Output contract

For each subquestion, provide:

1. the exact object under discussion
2. the derivation / setup
3. a proposition / theorem statement
4. an explicit note where the argument stops, if it stops

End with two sections titled:

## Strongest honest theorem for Q8

and

## What remains open after Q8

---

## Why this is the right next frontier

Q6 proved that the transition machine is not empty.

Q7 proved that the machine can move nontrivially in the geometric sense: the projected shape path need not be constant.

But Q7 also showed that geometric motion alone is not enough. The realized projected class can still be topologically simple if the orbit is trapped in a contractible collision-free carrier.

So the next live bottleneck is now exactly:

- "can one actual orbit realize a projected class in `B` that is genuinely nontrivial?"

That is the smallest theorem that would start to close the real Q4 realization gap.
