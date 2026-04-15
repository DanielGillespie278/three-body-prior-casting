# Result: Three-Body Q9 Preserved State

**Type**: result  
**Date**: 2026-04-03  
**Model**: GPT 5.4 Pro thread + Codex audit  
**Prior cast**: `three_body_q9_prior_cast.py`  
**Preserved state**: `three_body_q1_q2_result.md`, `three_body_q3_result.md`, `three_body_q4_result.md`, `three_body_q5_result.md`, `three_body_q6_result.md`, `three_body_q7_result.md`, `three_body_q8_result.md`  
**Chain**: preserves the corrected Q9 state after the fixed Q1-Q8 foundation

---

## 1. Fixed starting point

Work from the preserved Q1-Q8 state only.

The settled Q8 fact is:

- there exists an exact section-to-section orbit segment in `P_-`
- its projected path stays in a puncture annulus
- it winds once around a chosen binary puncture
- therefore it realizes a genuinely nontrivial groupoid class in `B`

Q9 does not reopen that local realization problem. It asks for the first asymptotic globalization compatible with it.

---

## 2. Frontier compression after Q8

After Q8, the first failing implication is:
\[
\text{there exists a local annular winding segment}
\;\not\Rightarrow\;
\text{there exists an equilibrium-to-equilibrium orbit containing one.}
\]

So the dead routes are:

1. another puncture-collar section-to-section theorem
2. another theorem with no asymptotic endpoints
3. a return to forced-`P_0` channels that no longer uses the Q8 annular excursion in `P_-`

The live object after Q8 is a full asymptotic orbit in the reduced flow on
\[
M_5 = TB \times \mathbb R_Y
\]
whose projected coding object is a class in `\Pi_1(B)`.

Because the Q8 local winding segment lives in `P_-`, the smallest compatible asymptotic family is the off-`P_0` `(+ -> -)` family singled out by Q5.

---

## 3. Chosen globalization target

The smallest exact Q9 target is the same-shape Lagrange pair
\[
p=(L^+,0,+2\sqrt6),
\qquad
q=(L^+,0,-2\sqrt6).
\]

This is smaller than a cross-shape `\mathcal L^\uparrow \to \mathcal L^\downarrow` target because:

1. Q5 singles out `\mathcal L^\uparrow \to \mathcal L^\downarrow` as the unique codimension-zero off-`P_0` family in the generic filter
2. Q6 already proves pair-level asymptotic existence for this exact same-shape pair
3. because the projected endpoints agree, a nontrivial realization for this pair would land in
   \[
   \Pi_1(B)(L^+,L^+) \cong \pi_1(B,L^+) \cong F_2
   \]
   so one gets a based loop class rather than only an open-endpoint groupoid class

So Q9 is not trying to prove the first same-shape heteroclinic. That is already settled by Q6. It is trying to globalize one Q8 annular winding segment into a nontrivial same-pair heteroclinic.

---

## 4. Exact missing splicing problem

Fix one Q8 annular winding segment near the puncture `r_{12}=0`, with puncture annulus
\[
A_\varepsilon
:=
\left\{
\frac{3\varepsilon}{4}\le \rho\le \frac{5\varepsilon}{4}
\right\}
\subset B,
\]
incoming and outgoing transverse sections
\[
\Sigma_{\mathrm{in}}^\varepsilon,
\qquad
\Sigma_{\mathrm{out}}^{\varepsilon,\beta}
\subset P_-,
\]
and local transport diffeomorphism
\[
\Psi_{\varepsilon,\beta}:
\Sigma_{\mathrm{in}}^\varepsilon \supset \mathcal U_{\mathrm{in}}
\to
\mathcal U_{\mathrm{out}}\subset \Sigma_{\mathrm{out}}^{\varepsilon,\beta}.
\]

For the chosen equilibria `p,q`, define the section traces
\[
U_{\mathrm{in}}^\varepsilon(p)
:=
W^u(p)\cap \Sigma_{\mathrm{in}}^\varepsilon,
\qquad
S_{\mathrm{out}}^{\varepsilon,\beta}(q)
:=
W^s(q)\cap \Sigma_{\mathrm{out}}^{\varepsilon,\beta}.
\]

Since `\dim W^u(p)=\dim W^s(q)=3`, each trace is expected to be a 2-surface inside a 4-dimensional section.

The exact splicing statement is
\[
\Psi_{\varepsilon,\beta}\bigl(U_{\mathrm{in}}^\varepsilon(p)\bigr)
\cap
S_{\mathrm{out}}^{\varepsilon,\beta}(q)
\neq
\varnothing.
\]

Any point in this intersection would give a full heteroclinic from `p` to `q` containing the Q8 annular segment.

There is one immediately downstream topology check as well: even if the annular subsegment has winding one, the incoming and outgoing projected branches could in principle unwind that class elsewhere. So one also needs endpoint-relative carrier control on the external pieces.

This gives the following conditional globalization theorem.

> **Conditional Q9 globalization theorem.** Assume for some `\varepsilon>0` and `\beta\in(0,\pi)` that:
> 1. `U_{\mathrm{in}}^\varepsilon(p)` and `S_{\mathrm{out}}^{\varepsilon,\beta}(q)` are nonempty,
> 2. `\Psi_{\varepsilon,\beta}(U_{\mathrm{in}}^\varepsilon(p)) \cap S_{\mathrm{out}}^{\varepsilon,\beta}(q) \neq \varnothing`,
> 3. the projected incoming and outgoing branches lie in collision-free contractible carriers disjoint from the chosen puncture.
>
> Then there exists a heteroclinic
> \[
> (L^+,0,+2\sqrt6)\longrightarrow(L^+,0,-2\sqrt6)
> \]
> contained in `P_-` whose projected class in
> \[
> \Pi_1(B)(L^+,L^+)\cong \pi_1(B,L^+)
> \]
> is genuinely nontrivial.

Thus the Q9 frontier is controlled by one exact missing splicing lemma plus endpoint-relative carrier control.

---

## 5. Local transversality is not the blocker

Q9 also shows that local manifold geometry at the already-realized Q6 trivial connection is not the first blocker.

The known Q6 same-shape orbit is
\[
x_*(\tau)
=
\left(
L^+,
0,
-2\sqrt6\,\tanh\!\left(\frac{\sqrt6}{2}(\tau-\tau_0)\right)
\right).
\]

At `L^\pm`, Q2 gives
\[
\mathrm{Hess}_{S^2}U(L^\pm)=\frac98\,\mathrm{Id}.
\]

Along `x_*`, the two shape directions decouple and satisfy
\[
\xi''+\frac14 Y_*(\tau)\xi' - \frac92 \xi = 0.
\]

With
\[
z=\frac{\sqrt6}{2}(\tau-\tau_0),
\qquad
\xi(\tau)=\cosh(z)^{1/2}u(z),
\]
this becomes
\[
u''+\left(-\frac{13}{4}+\frac34\operatorname{sech}^2 z\right)u=0.
\]

If there were a common tangent direction in
\[
T_{x_*}W^u(p)\cap T_{x_*}W^s(q)
\]
beyond the flow direction, its shape part would give a nonzero solution decaying at both ends. Multiplying by `u` and integrating over `\mathbb R` gives
\[
0
=
-\int_{\mathbb R}|u'|^2\,dz
-\int_{\mathbb R}\left(\frac{13}{4}-\frac34\operatorname{sech}^2 z\right)u^2\,dz.
\]

Since
\[
\frac{13}{4}-\frac34\operatorname{sech}^2 z \ge \frac52,
\]
both terms are nonpositive and both vanish only for `u\equiv0`. So the only common tangent direction is the flow direction itself.

Therefore the known Q6 intersection is transverse.

This matters only negatively: it removes failure of local transversality at the already-realized trivial orbit as the first obvious blocker. It does **not** prove the annulus-splicing lemma.

---

## 6. Strongest honest theorem now

Q8 solved the first local nontrivial-class realization problem. Q9 therefore shifts back to a genuinely asymptotic target.

The strongest exact theorem earned is:

> **Q9.** The first nontrivial equilibrium-to-equilibrium frontier reduces to one exact missing lemma: for some Q8 annular section pair
> \[
> \Sigma_{\mathrm{in}}^\varepsilon,\Sigma_{\mathrm{out}}^{\varepsilon,\beta}\subset P_-,
> \]
> prove
> \[
> \Psi_{\varepsilon,\beta}\bigl(W^u(L^+,0,+2\sqrt6)\cap \Sigma_{\mathrm{in}}^\varepsilon\bigr)
> \cap
> \bigl(W^s(L^+,0,-2\sqrt6)\cap \Sigma_{\mathrm{out}}^{\varepsilon,\beta}\bigr)
> \neq
> \varnothing,
> \]
> with enough endpoint-relative carrier control to prevent cancellation of the annular winding in the full projected loop.

What is proved unconditionally is narrower but useful:

- the Q8 local annular winding segment exists
- the same-shape Lagrange pair is the smallest asymptotic globalization target after Q8
- the known Q6 same-shape heteroclinic is transverse, so local transversality of the trivial orbit is not the first blocker

What is **not** proved is the splicing lemma itself.

---

## 7. Strongest honest theorem for Q9

After Q8, the smallest live theorem is genuinely an equilibrium-to-equilibrium theorem, not another local section theorem.

The smallest exact target is
\[
(L^+,0,+2\sqrt6)\to(L^+,0,-2\sqrt6)
\]
inside `P_-`.

A nontrivial realization for this pair would produce a based loop class at `L^+`, i.e. an element of
\[
\Pi_1(B)(L^+,L^+) \cong \pi_1(B,L^+) \cong F_2.
\]

The strongest theorem now honestly supported is conditional:

- if the unstable manifold of `(L^+,0,+2\sqrt6)` reaches the incoming Q8 annulus section
- if the stable manifold of `(L^+,0,-2\sqrt6)` reaches the outgoing one
- if those two transported section traces intersect
- and if the external carriers do not cancel the annular winding

then one gets the first genuinely nontrivial equilibrium-to-equilibrium projected class.

Unconditionally, Q9 narrows the program to that exact splicing/intersection theorem and removes local transversality of the already-known Q6 trivial orbit as the first blocker.

---

## 8. What remains open after Q9

1. **The splicing lemma itself.**  
   One still needs a theorem that the transported unstable trace of `(L^+,0,+2\sqrt6)` meets the stable trace of `(L^+,0,-2\sqrt6)` on a Q8 outgoing annulus section.

2. **No-cancellation topology control.**  
   Even after inserting an annulus crossing into a full orbit, one still has to prove the incoming and outgoing projected branches do not unwind that local annular class elsewhere in `B`.

3. **Cross-shape globalization.**  
   Nothing here proves a nontrivial equilibrium-to-equilibrium realization for cross-shape members of `\mathcal L^\uparrow \to \mathcal L^\downarrow`.

4. **Periodic classes and symbolic dynamics.**  
   Nothing here produces periodic classes, conjugacy-class realization, a transition graph, or symbolic dynamics.
