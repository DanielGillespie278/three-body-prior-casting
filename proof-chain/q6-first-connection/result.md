# Result: Three-Body Q6 Preserved State

**Type**: result  
**Date**: 2026-04-03  
**Model**: GPT 5.4 Pro thread + Codex audit  
**Prior cast**: `three_body_q6_prior_cast.py`  
**Preserved state**: `three_body_q1_q2_result.md`, `three_body_q3_result.md`, `three_body_q4_result.md`, `three_body_q5_result.md`  
**Chain**: preserves the corrected Q6 state after the fixed Q1-Q5 foundation

---

## 1. Fixed starting point

Work from the preserved Q1-Q5 state only.

The settled Q5 facts are:

- any heteroclinic whose endpoint-sign type is not `(+ -> -)` is forced to lie in `P_0`
- only `(+ -> -)` can be genuinely off `P_0`
- among genuinely off-`P_0` channels, the only codimension-zero family singled out by the filter is
  \[
  \mathcal L^\uparrow \to \mathcal L^\downarrow
  \]

Q4 is also fixed:

- the honest coding object lives on projected shape paths in `B = S^2 \setminus \Delta`
- open projected segments give groupoid classes
- closed projected loops give conjugacy classes in `F_2`
- no realized symbolic-dynamics theorem has been proved

Q6 asks only for the first actual connection theorem after the Q5 filter.

---

## 2. Q6.1 Choose the first live target

Choose the concrete full-equilibrium pair
\[
p=(L^+,0,+2\sqrt6),
\qquad
q=(L^+,0,-2\sqrt6).
\]

These are distinct equilibria in `M_5` although they project to the same shape `L^+ \in B`.

This pair lies in the family-level Q5 channel
\[
\mathcal L^\uparrow \to \mathcal L^\downarrow.
\]

It is the smallest live target because over a fixed critical shape `s_*`, the subset
\[
\Gamma_{s_*}:=\{(s_*,0,Y):Y\in\mathbb R\}\subset M_5
\]
is an exact invariant line. For `s_*=L^+`, the existence problem reduces immediately to a scalar ODE in `Y`.

So the first connection theorem to attack is the same-shape Lagrange branch
\[
(L^+,0,+2\sqrt6)\longrightarrow(L^+,0,-2\sqrt6).
\]

---

## 3. Q6.2 Invariant-line reduction

The ambient 5D flow is
\[
D_\tau s' + \frac14 Y s' = 4\nabla_{S^2}U(s),
\qquad
Y' = \frac14 Y^2 + \frac12 |s'|^2 - 2U(s).
\]

At the critical shape `L^+`, one has
\[
\nabla U(L^+)=0,
\qquad
U(L^+)=3.
\]

Hence the line
\[
\Gamma_{L^+}=\{(L^+,0,Y):Y\in\mathbb R\}
\]
is invariant: if initially `s=L^+` and `s'=0`, then the shape equation remains identically satisfied and only `Y` evolves.

Along `\Gamma_{L^+}`, the reduced scalar equation is
\[
Y'=\frac14 Y^2 - 2U(L^+)=\frac14(Y^2-24).
\]

The tangent direction of `\Gamma_{L^+}` at the endpoints is the decoupled `Y`-mode from Q2, with eigenvalue
\[
\mu_Y=\frac12 Y_*.
\]
So at `p` it is unstable and at `q` it is stable. Therefore any heteroclinic orbit on `\Gamma_{L^+}` automatically lies in
\[
W^u(p)\cap W^s(q).
\]

The relevant ambient stratum is `P_-`. Along `\Gamma_{L^+}`,
\[
K=\frac{Y^2}{8}-U(L^+)=\frac{Y^2}{8}-3,
\]
so for `|Y|<2\sqrt6` one has `K<0`.

Thus the exact existence problem reduces to the scalar heteroclinic problem
\[
Y'=\frac14(Y^2-24)
\]
with
\[
Y(\tau)\to +2\sqrt6 \quad (\tau\to-\infty),
\qquad
Y(\tau)\to -2\sqrt6 \quad (\tau\to+\infty).
\]

---

## 4. Q6.3 One actual connection

Write
\[
a:=2\sqrt6.
\]
Then the reduced equation is
\[
Y'=\frac14(Y^2-a^2).
\]

A direct computation shows that
\[
Y_*(\tau)=-a\tanh\!\left(\frac a4(\tau-\tau_0)\right)
=-2\sqrt6\,\tanh\!\left(\frac{\sqrt6}{2}(\tau-\tau_0)\right)
\]
solves this ODE for every time-shift `\tau_0`.

Define the full 5D orbit
\[
x_*(\tau):=(L^+,0,Y_*(\tau)).
\]
Then:

1. `x_*(\tau)` stays in `M_5` for all `\tau`
2. it satisfies the full 5D system
3. its endpoint limits are
   \[
   x_*(\tau)\to(L^+,0,+2\sqrt6)=p \quad (\tau\to-\infty),
   \]
   \[
   x_*(\tau)\to(L^+,0,-2\sqrt6)=q \quad (\tau\to+\infty)
   \]
4. along the orbit,
   \[
   K(x_*(\tau))=\frac{Y_*(\tau)^2}{8}-3
   =-3\,\operatorname{sech}^2\!\left(\frac{\sqrt6}{2}(\tau-\tau_0)\right)<0
   \]

Hence the open curve
\[
\gamma_{L^+}:=\{(L^+,0,Y):-2\sqrt6<Y<2\sqrt6\}
\]
is a genuine heteroclinic orbit from `p` to `q`, and
\[
\gamma_{L^+}\subset W^u(p)\cap W^s(q)\cap P_-.
\]

So there is an actual off-`P_0` heteroclinic connection
\[
(L^+,0,+2\sqrt6)\longrightarrow(L^+,0,-2\sqrt6).
\]

---

## 5. Q6.4 Strongest honest theorem now

Q5 gave only a two-stage transition filter. Q6 upgrades that filter by proving one concrete member is dynamically realized.

The exact theorem earned is:

> **Q6.** The full 5D equal-mass planar `J=0` flow has an actual heteroclinic connection
> \[
> (L^+,0,+2\sqrt6)\longrightarrow(L^+,0,-2\sqrt6).
> \]
> It is given explicitly by the invariant-line orbit
> \[
> x_*(\tau)=\left(L^+,0,-2\sqrt6\,\tanh\!\left(\frac{\sqrt6}{2}(\tau-\tau_0)\right)\right),
> \]
> and its image lies entirely in `P_-` away from the endpoints. In particular,
> \[
> W^u(L^+,0,+2\sqrt6)\cap W^s(L^+,0,-2\sqrt6)\cap P_-\neq\varnothing.
> \]

This theorem is pair-level, not family-level. It proves one exact same-shape Lagrange arrow, not every member of `\mathcal L^\uparrow \to \mathcal L^\downarrow`.

It is also not yet a Q4 realization theorem. The projected shape path is constant:
\[
s(\tau)\equiv L^+.
\]
So the orbit realizes only the trivial projected class in `B`.

---

## 6. Caveat on nongeneric invariant-line connections

The fixed-shape invariant-line reduction is not unique to `L^+`. The same construction exists over any critical shape `s_*`, including the Euler critical shapes, because every critical shape gives an invariant line
\[
\Gamma_{s_*}=\{(s_*,0,Y):Y\in\mathbb R\}.
\]

So Q6 should **not** be read as saying that `\mathcal L^\uparrow \to \mathcal L^\downarrow` is the only exact off-`P_0` family where a same-shape connection can occur in the symmetric flow.

The correct reading is narrower:

- Q5 singles out `\mathcal L^\uparrow \to \mathcal L^\downarrow` as the unique **codimension-zero off-`P_0` family in the generic transition filter**
- Q6 proves one actual connection in that family
- this does not rule out nongeneric exact symmetric invariant-line connections in other off-`P_0` families

So Q6 is genuine progress beyond the filter, but it does not globalize to an impossibility statement for the other off-`P_0` channels.

---

## 7. Strongest honest theorem for Q6

The Q5 two-stage filter now has at least one realized member.

The smallest live existence theorem after Q5 is the same-shape Lagrange connection
\[
(L^+,0,+2\sqrt6)\to(L^+,0,-2\sqrt6).
\]
It sits on the invariant line
\[
\Gamma_{L^+}=\{(L^+,0,Y):Y\in\mathbb R\},
\]
so existence reduces to the scalar equation
\[
Y'=\frac14Y^2-6.
\]
That scalar equation has the explicit heteroclinic solution
\[
Y(\tau)=-2\sqrt6\,\tanh\!\left(\frac{\sqrt6}{2}(\tau-\tau_0)\right).
\]
Therefore the full 5D flow has a genuine heteroclinic orbit
\[
(L^+,0,+2\sqrt6)\longrightarrow(L^+,0,-2\sqrt6),
\]
and this orbit lies in `P_-` except at its endpoint limits on `P_0`.

So Q6 crosses the first existence threshold beyond filtering.

---

## 8. What remains open after Q6

1. **Forced-`P_0` codimension-zero channels.**  
   No isolated forced-`P_0` codimension-zero connection has yet been proved. Those still need a genuinely global existence mechanism inside the 4D invariant hypersurface `P_0`.

2. **Cross-shape off-`P_0` channels.**  
   The present proof uses a fixed-shape invariant line. It does not address cross-shape `(+ -> -)` channels.

3. **Transversality.**  
   The theorem proves nonemptiness of `W^u(p)\cap W^s(q)` for one pair, but it does not prove that the intersection is transverse in the ambient 5D flow.

4. **Nonconstant projected-shape realization.**  
   The realized orbit projects to the constant path at `L^+`, so it does not realize a nontrivial groupoid class or a nontrivial conjugacy class in `F_2`.

5. **Transition graph and symbolic dynamics.**  
   There is still no proved transition graph, no verified heteroclinic network, no return map, and no symbolic-dynamics theorem.
