# Three-Body Q6: First Actual Connection After the Two-Stage Filter

**Type**: warm (prior cast + single-target frontier attack)  
**Date**: 2026-04-03  
**Model target**: GPT 5.4 Pro  
**Prior cast**: `docs/research/prompts/three_body_q6_prior_cast.py`  
**Preserved state**: `docs/research/prompts/three_body_q1_q2_result.md`, `docs/research/prompts/three_body_q3_result.md`, `docs/research/prompts/three_body_q4_result.md`, `docs/research/prompts/three_body_q5_result.md`  
**Chain**: starts after the corrected Q5 result; does not reopen Q1-Q5

---

## Starting point

Start from the preserved results in:
- `docs/research/prompts/three_body_q1_q2_result.md`
- `docs/research/prompts/three_body_q3_result.md`
- `docs/research/prompts/three_body_q4_result.md`
- `docs/research/prompts/three_body_q5_result.md`

The settled Q5 facts are:
- Stage 1: sign forcing from `K' = (1/2) Y K`
- if `Y_p < 0` or `Y_q > 0`, any `p -> q` connection is forced into `P_0`
- only endpoint-sign type `(+ -> -)` can be genuinely off `P_0`
- among genuinely off-`P_0` channels, only `\mathcal L^\uparrow -> \mathcal L^\downarrow` is codim-zero by the current filter
- among forced-`P_0` channels, the codim-zero candidates are
  - `\mathcal L^\uparrow -> \mathcal E^\uparrow`
  - `\mathcal L^\downarrow -> \mathcal E^\uparrow`
  - `\mathcal E^\downarrow -> \mathcal L^\uparrow`
  - `\mathcal E^\downarrow -> \mathcal L^\downarrow`
  - and `\mathcal E^\downarrow -> \mathcal E^\uparrow` has one surplus dimension

Do **not** re-derive any of that.

---

## Live target: Q6 only

Do **not** attack a full realization theorem yet.

The exact question is:

> What is the smallest live existence theorem after Q5, and can you prove one actual codim-zero connection in the correct stratum? If not, compress the failure to the exact missing lemma.

This is a first-connection problem, not a network theorem and not symbolic dynamics.

---

## Hard constraints

- Do not reopen Q1-Q5.
- Do not attack all codim-zero channels at once.
- Choose **one** target connection and justify why it is the smallest live candidate.
- State explicitly whether the target is:
  - forced inside `P_0`
  - or possibly off `P_0`
- Do not claim existence from dimension count alone.
- If the proof fails, do not hand-wave. State the exact missing compactness / transversality / variational / section argument.

---

## Required deliverables

Answer the following in order.

### Q6.1 Choose the first live target

From the Q5 filter, choose the single smallest theorem to attack next.

You must decide between:
1. the unique codim-zero off-`P_0` family `\mathcal L^\uparrow -> \mathcal L^\downarrow`
2. one forced-`P_0` codim-zero family

Give a short argument for why your chosen target is the best first connection to attempt.

### Q6.2 Set up the exact existence problem

For your chosen target, state:
1. the exact source and target equilibria
2. the exact ambient stratum (`P_0`, `P_-`, `P_+`, or full `M_5`)
3. the relevant local manifolds or transverse sections
4. the exact object whose nonemptiness you need to prove

Examples:
- `W^u(p) ∩ W^s(q) ≠ ∅`
- or a section-to-section orbit segment with specified asymptotic endpoint data

### Q6.3 Attack existence of one connection

Try to prove existence of that one connection.

If you can prove it, do so completely.

If you cannot, then:
1. prove the strongest conditional theorem available
2. isolate the smallest missing lemma
3. say whether the blocker is:
   - local manifold geometry
   - global compactness
   - transversality
   - variational realization
   - or something else

### Q6.4 Strongest honest theorem now

State the strongest theorem you can honestly defend after this attack.

The likely outcomes are:
- one actual connection theorem
- or one exact "first missing lemma" theorem

Either is acceptable if honestly earned.

---

## Output contract

For each subquestion, provide:
1. the exact object under discussion
2. the derivation / setup
3. a proposition / theorem statement
4. an explicit note where the argument stops, if it stops

End with two sections titled:

## Strongest honest theorem for Q6

and

## What remains open after Q6

---

## Why this is the right next frontier

Q5 already gave the sharp two-stage transition filter.

So the live bottleneck is no longer "which channels survive dimension counting?"

It is:
- can even **one** codim-zero channel be realized by an actual orbit?

That is the smallest global step beyond filtering, and the right next place to test whether this route keeps climbing.
