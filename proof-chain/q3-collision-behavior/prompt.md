# Three-Body Q3: Collision Behavior in the Closed 5D System

**Type**: warm (prior cast + single-target frontier attack)  
**Date**: 2026-04-02  
**Model target**: GPT 5.4 Pro  
**Prior cast**: `docs/research/prompts/three_body_q3_prior_cast.py`  
**Preserved state**: `docs/research/prompts/three_body_q1_q2_result.md`  
**Chain**: starts after the corrected Q1/Q2 result; does not reopen energy geometry or equilibrium classification

---

## Starting point

Start from the preserved result in `three_body_q1_q2_result.md`.

The unit-round-sphere closed 5D system is fixed:
\[
D_\tau s' + \frac{1}{4} Y s' = 4 \nabla_{S^2} U(s),
\qquad
Y' = \frac{1}{4} Y^2 + \frac{1}{2} |s'|^2 - 2 U(s),
\]
on
\[
M_5 = T(S^2 \setminus \Delta) \times \mathbb R_Y,
\]
with
\[
\frac{I'}{I} = Y,
\qquad
dt = I^{3/4} d\tau,
\qquad
K = \frac{Y^2 + |s'|^2}{8} - U(s),
\qquad
K' = \frac{1}{2} Y K.
\]

The corrected Q1/Q2 facts are settled:
- exact physical energy `h` does not descend to `M_5`
- only the sign strata `P_-`, `P_0`, `P_+` are invariant in 5D
- the stationary skeleton is the ten hyperbolic equilibria recorded in `three_body_q1_q2_result.md`

Do **not** re-derive any of that.

---

## Live target: Q3 only

Analyze **collision behavior** in this same 5D system.

The exact question is:

> How do binary collision and total collapse appear in the `tau`-clocked `(s,s',Y)` dynamics, and does the clock
> \[
> dt = I^{3/4} d\tau
> \]
> regularize either singularity class?

---

## Hard constraints

- Do not reopen Q1.
- Do not reopen Q2.
- Do not introduce new coordinates unless a specific blow-up is necessary and you can show exactly what it buys.
- Do not use "collision" as a single undifferentiated object.
- Keep **binary collision** and **triple collapse** separate throughout.
- Every regularization claim must specify whether it is about `tau`, physical time `t`, or both.
- If some part reduces to a McGehee-style blow-up or another delicate known analysis, say so explicitly instead of bluffing past it.

---

## Required deliverables

Answer the following in order.

### Q3.1 Binary collision near a puncture

Take one puncture in `Delta` and work in a local chart near it.

Derive:
1. the leading asymptotic form of `U(s)` near that puncture,
2. the dominant form of the shape equation there,
3. the leading consequences for `Y'`,
4. whether the puncture can be reached in finite or infinite `tau`,
5. whether the corresponding physical time `t` is finite or infinite.

Be explicit about which conclusions are proved and which need additional estimates.

### Q3.2 Total collapse

Now analyze the regime `I -> 0`.

Derive:
1. what the equations force for `Y`,
2. the resulting asymptotics for `I`,
3. whether total collapse occurs in finite or infinite `tau`,
4. whether it occurs in finite or infinite physical time `t`,
5. whether the shape variable must approach one of the central configurations or whether that requires an extra theorem you do not yet have.

Again: keep proved statements separate from plausible but unproved asymptotics.

### Q3.3 Collision manifold or not

Decide the exact status of collisions in this formulation.

Is there already a collision manifold **inside** `M_5`?
Or do binary collisions live only at the punctured boundary `s -> Delta`, while triple collapse lives at `I -> 0` outside the 5D quotient and therefore requires an additional blow-up to become a boundary object?

State the strongest honest theorem here.

### Q3.4 Regularization verdict

Give the exact verdict on the clock
\[
dt = I^{3/4} d\tau.
\]

Does it regularize:
- binary collision,
- triple collapse,
- both,
- neither,
- or only one of them partially?

Your answer must distinguish:
- extension of trajectories through the event,
- finite versus infinite clock time,
- and whether the singularity has actually been turned into a smooth invariant manifold.

---

## Output contract

For each subquestion, provide:
1. the exact local equation or asymptotic balance,
2. the intermediate steps,
3. a theorem or proposition statement,
4. an explicit note if the argument stops short and what additional ingredient would close it.

End with one section titled:

## Strongest honest theorem for Q3

and one section titled:

## What remains open after Q3

---

## Why this is the right next frontier

Q1 gave the corrected invariant geometry.
Q2 gave the stationary skeleton.
Q3 now decides whether this 5D system is merely a clean reduction or a genuinely useful regularization framework.

That is the exact bottleneck before symbolic dynamics or global orbit classification.
