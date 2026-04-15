# Three-Body Q11: First-Arrival Map into the Validated Q8 Entrance Window

**Type**: warm (prior cast + exact entrance-hit attack)  
**Date**: 2026-04-03  
**Model target**: GPT 5.4 Pro  
**Prior cast**: `docs/research/prompts/three_body_q11_prior_cast.py`  
**Preserved state**: `docs/research/prompts/three_body_q1_q2_result.md`, `docs/research/prompts/three_body_q3_result.md`, `docs/research/prompts/three_body_q4_result.md`, `docs/research/prompts/three_body_q5_result.md`, `docs/research/prompts/three_body_q6_result.md`, `docs/research/prompts/three_body_q7_result.md`, `docs/research/prompts/three_body_q8_result.md`, `docs/research/prompts/three_body_q9_result.md`, `docs/research/prompts/three_body_q10_result.md`  
**Chain**: starts after the corrected Q10 result; does not reopen Q1-Q10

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
- `docs/research/prompts/three_body_q10_result.md`

The settled Q10 fact is:

- for the same-shape pair
  \[
  p=(L^+,0,+2\sqrt6),
  \qquad
  q=(L^+,0,-2\sqrt6),
  \]
  the unstable manifold already reaches the chosen puncture annulus geometrically in `P_-`
- every currently controlled branch misses the validated Q8 entrance section for structural reasons
- therefore the first exact unresolved sublemma is the incoming-hit statement
  \[
  W^u(p)\cap \Sigma_{\mathrm{in}}^\varepsilon \neq \varnothing
  \]

Do **not** spend Q11 proving another annulus-access theorem or moving downstream to outgoing-hit or transported-trace intersection before incoming-hit is resolved.

---

## Live target: Q11 only

The exact question is:

> For the chosen puncture annulus and the validated Q8 entrance window around
> \[
> x_{\mathrm{in}}^\varepsilon=(\varepsilon,0,0,c\varepsilon^{-3/2},0),
> \qquad c=2^{5/4},
> \]
> does some genuinely off-`P_0`, non-isosceles branch of `W^u(L^+,0,+2\sqrt6)` hit that entrance window on first arrival at `\rho=\varepsilon`? If not, what exact coordinate-level obstruction controls the miss?

This is still **not** a splice theorem and **not** symbolic dynamics.

---

## Hard constraints

- Do not reopen Q1-Q10.
- Do not re-prove geometric annulus access.
- Do not move to outgoing-hit, transported-trace intersection, or no-cancellation unless incoming-hit is actually proved.
- Work with the same same-shape pair
  \[
  (L^+,0,+2\sqrt6)\to(L^+,0,-2\sqrt6)
  \]
  and the same chosen puncture `(0,0,-1)`.
- Use the validated Q8 entrance state and a small entrance window around it.
- The exact live object is the first-arrival map onto `\rho=\varepsilon`.
- Keep the coordinate targets separate:
  - `\phi`
  - `\rho'`
  - `\phi'`
  - `Y`
- Treat controlled isosceles, invariant-line, and forced-`P_0` branches only as exclusion examples, not as candidate hitters.

---

## Required deliverables

Answer the following in order.

### Q11.1 Compress the first-arrival frontier

Provide:

1. **Dead routes**
   - which Q10-style arguments no longer count as progress
2. **Live objects**
   - exact 2-disk `D_p^u \subset W^u(p)`
   - exact first-arrival time `\tau_\varepsilon(z)` to `\rho=\varepsilon`
   - exact first-arrival map
     \[
     H_\varepsilon
     \]
   - exact validated entrance window in `(\phi,\rho',\phi',Y)` coordinates
3. **First failing implication**
   - where the route from geometric annulus access to exact entrance hit first breaks
4. **Smallest exact coordinate obstruction**
   - if you believe the hit still fails, identify the first coordinate that cannot be matched:
     - angle `\phi`
     - radial velocity `\rho'`
     - angular velocity `\phi'`
     - or `Y`

### Q11.2 Fix one exact first-arrival setup

Use the Q10 configuration:

1. puncture `(0,0,-1)`
2. annulus `A_\varepsilon`
3. validated entrance state
   \[
   x_{\mathrm{in}}^\varepsilon=(\varepsilon,0,0,c\varepsilon^{-3/2},0)
   \]
4. small entrance window
   \[
   \mathcal N_\delta(0,0,c\varepsilon^{-3/2},0)
   \]
5. small 2-disk `D_p^u \subset W^u(p)` near
   \[
   p=(L^+,0,+2\sqrt6)
   \]

Then define the first-arrival map
\[
H_\varepsilon:
D_p^u\dashrightarrow (\phi,\rho',\phi',Y)
\]
at the first crossing of `\rho=\varepsilon`, when that first crossing exists.

If you replace this setup, justify why the replacement is strictly smaller.

### Q11.3 Attack the exact incoming-hit lemma

Try to prove or refute
\[
H_\varepsilon(D_p^u)\cap \mathcal N_\delta(0,0,c\varepsilon^{-3/2},0)\neq\varnothing.
\]

Acceptable proof routes include:

- continuity and image topology of `H_\varepsilon`
- shooting arguments on `D_p^u`
- degree or intersection arguments
- coordinate monotonicity or barrier estimates
- asymptotic matching near the puncture
- or a contradiction argument showing one coordinate can never enter the validated window

If you succeed, state clearly that the incoming-hit lemma is proved and then state exactly what theorem becomes next.

If you fail, state:

1. the first exact coordinate-level obstruction
2. the smallest witness pattern showing the miss
3. the direct verification harness that targets that obstruction

### Q11.4 Strongest honest theorem now

State the strongest theorem you can honestly defend after the Q11 attack.

Possible honest outcomes include:

- the incoming-hit lemma for the validated Q8 entrance window
- a smaller exact theorem forcing one or more coordinates of the first-arrival map
- or a coordinate-level obstruction theorem showing why the validated entrance window cannot be hit by the currently chosen setup

Each is acceptable if honestly earned.

---

## Output contract

For each subquestion, provide:

1. the exact object under discussion
2. the derivation / setup
3. a proposition / theorem statement
4. an explicit note where the argument stops, if it stops

End with two sections titled:

## Strongest honest theorem for Q11

and

## What remains open after Q11

---

## Why this is the right next frontier

Q10 already separated:

1. geometric annulus access
2. hit of the exact validated entrance section
3. downstream splice geometry

and proved that the break is at stage 2.

So the live bottleneck is no longer "does the unstable manifold reach the collar?" It is:

\[
\boxed{
H_\varepsilon(D_p^u)\cap \mathcal N_\delta(0,0,c\varepsilon^{-3/2},0)\neq\varnothing\ ?
}
\]

That is the smallest exact theorem standing between Q10 and any downstream annulus splice.
