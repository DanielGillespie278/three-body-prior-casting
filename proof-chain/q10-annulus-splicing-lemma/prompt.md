# Three-Body Q10: Annulus Splicing Lemma for the Same-Shape Lagrange Pair

**Type**: warm (prior cast + exact lemma attack)  
**Date**: 2026-04-03  
**Model target**: GPT 5.4 Pro  
**Prior cast**: `docs/research/prompts/three_body_q10_prior_cast.py`  
**Preserved state**: `docs/research/prompts/three_body_q1_q2_result.md`, `docs/research/prompts/three_body_q3_result.md`, `docs/research/prompts/three_body_q4_result.md`, `docs/research/prompts/three_body_q5_result.md`, `docs/research/prompts/three_body_q6_result.md`, `docs/research/prompts/three_body_q7_result.md`, `docs/research/prompts/three_body_q8_result.md`, `docs/research/prompts/three_body_q9_result.md`  
**Chain**: starts after the corrected Q9 result; does not reopen Q1-Q9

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
- `docs/research/prompts/three_body_q9_result.md`

The settled Q9 fact is:

- the first nontrivial equilibrium-to-equilibrium frontier has been reduced to one exact missing globalization step
- the smallest target is the same-shape Lagrange pair
  \[
  (L^+,0,+2\sqrt6)\to(L^+,0,-2\sqrt6)
  \]
- the exact missing step is the annulus splicing lemma on one chosen Q8 puncture-annulus section pair
- the known Q6 trivial same-shape heteroclinic is transverse, so local transversality at the already-realized trivial orbit is not the first blocker

Do **not** spend Q10 proving another local annular segment, another same-shape invariant-line connection, or another pure frontier compression with no exact lemma attack.

---

## Live target: Q10 only

The exact question is:

> For one chosen Q8 puncture annulus and one chosen entrance/exit section pair in `P_-`, can the same-shape Lagrange unstable trace be spliced to the same-shape Lagrange stable trace through the annulus transport map, thereby producing the first genuinely nontrivial equilibrium-to-equilibrium realization? If not, what is the first exact sublemma where this splice fails or remains open?

This is still **not** a family-level theorem and **not** symbolic dynamics.

---

## Hard constraints

- Do not reopen Q1-Q9.
- Do not prove another local puncture-collar section theorem.
- Do not re-prove the Q6 trivial same-shape connection.
- Do not treat section-dimension counts as if they already implied a global intersection.
- Keep the exact live target on the same-shape pair
  \[
  (L^+,0,+2\sqrt6)\to(L^+,0,-2\sqrt6)
  \]
  unless you prove a strictly smaller exact route.
- Work with one exact puncture annulus and one exact Q8 transport map.
- Keep the stages separate:
  1. section hitting
  2. transported-trace intersection
  3. endpoint-relative no-cancellation carrier control
- If the full splice is too large, split it into the first exact open sublemma. Do not stop at vague statements like "globalization remains hard."

---

## Required deliverables

Answer the following in order.

### Q10.1 Compress the splicing frontier precisely

Provide:

1. **Dead routes**
   - which Q8/Q9-style arguments no longer count as progress
2. **Live objects**
   - exact annulus
   - exact section pair
   - exact unstable/stable trace objects
   - exact projected coding object after a successful splice
3. **First failing implication**
   - where the route from local annular winding segment to nontrivial same-pair heteroclinic first breaks
4. **Smallest open sublemma**
   - choose exactly one of:
     - incoming-hit lemma
     - outgoing-hit lemma
     - transported-trace intersection lemma
     - no-cancellation carrier-control lemma
   - and justify why it is the first unresolved one

Q10 begins with this split, not with a broad globalization essay.

### Q10.2 Choose one exact annulus-splicing configuration

Fix:

1. one binary puncture
2. one small Q8 annulus `A_\varepsilon`
3. one exact entrance section `\Sigma_{\mathrm{in}}^\varepsilon`
4. one exact exit section `\Sigma_{\mathrm{out}}^{\varepsilon,\beta}`
5. the local transport map
   \[
   \Psi_{\varepsilon,\beta}
   \]
6. the same-shape Lagrange pair
   \[
   p=(L^+,0,+2\sqrt6),
   \qquad
   q=(L^+,0,-2\sqrt6)
   \]

Then define exactly:
\[
U_{\mathrm{in}}^\varepsilon(p)=W^u(p)\cap\Sigma_{\mathrm{in}}^\varepsilon,
\qquad
S_{\mathrm{out}}^{\varepsilon,\beta}(q)=W^s(q)\cap\Sigma_{\mathrm{out}}^{\varepsilon,\beta}.
\]

If you replace this configuration, justify why the replacement is strictly smaller.

### Q10.3 Attack the exact live lemma

For the chosen configuration, do one of the following:

1. **Prove the full splice**
   \[
   \Psi_{\varepsilon,\beta}\bigl(U_{\mathrm{in}}^\varepsilon(p)\bigr)
   \cap
   S_{\mathrm{out}}^{\varepsilon,\beta}(q)
   \neq
   \varnothing
   \]
   and then address the no-cancellation carrier-control step needed to certify a genuinely nontrivial loop class in
   \[
   \Pi_1(B)(L^+,L^+)\cong\pi_1(B,L^+).
   \]

2. **Or prove the first exact open sublemma**
   - incoming hit
   - outgoing hit
   - transported intersection
   - or no-cancellation control

If you prove only a sublemma, make explicit why every earlier step is already settled.

Acceptable proof mechanisms include:

- invariant-manifold analysis
- monotonicity or barrier arguments
- section topology
- intersection number / degree / linking
- exchange or shooting arguments
- or a rigorous contradiction argument that falsifies the candidate splice

If the exact live lemma fails, provide the smallest obstruction template:

- what exact witness pattern would block the splice?
- what exact search or verification harness targets that pattern?

### Q10.4 Strongest honest theorem now

State the strongest theorem you can honestly defend after the Q10 attack.

Possible honest outcomes include:

- one first genuinely nontrivial equilibrium-to-equilibrium realization for the same-shape Lagrange pair
- one theorem proving the first exact section-hitting sublemma
- one theorem proving the first exact transported-intersection sublemma
- or one theorem reducing the whole problem to a single still-smaller exact blocker

Each is acceptable if honestly earned.

---

## Output contract

For each subquestion, provide:

1. the exact object under discussion
2. the derivation / setup
3. a proposition / theorem statement
4. an explicit note where the argument stops, if it stops

End with two sections titled:

## Strongest honest theorem for Q10

and

## What remains open after Q10

---

## Why this is the right next frontier

Q8 solved the first genuinely nontrivial local projected-class realization.

Q9 then compressed the first asymptotic globalization frontier to one exact missing lemma for the same-shape Lagrange pair:

- hit the annulus from the unstable side
- cross it through the Q8 transport
- exit it into the stable side
- and keep enough carrier control to preserve nontriviality of the full loop

So the live bottleneck is no longer "can nontrivial projected classes occur locally?" and not yet "does symbolic dynamics exist?"

It is the exact annulus-splicing problem for one specific equilibrium pair in `P_-`.
