# Result: Three-Body Q5 Preserved State

**Type**: result  
**Date**: 2026-04-03  
**Model**: GPT 5.4 Pro thread + Codex audit  
**Prior cast**: `three_body_q5_prior_cast.py`  
**Preserved state**: `three_body_q1_q2_result.md`, `three_body_q3_result.md`, `three_body_q4_result.md`  
**Chain**: preserves the corrected Q5 state after the fixed Q1-Q4 foundation

---

## 1. Fixed starting point

Use the four endpoint families of full equilibria in `M_5`:

- `\mathcal L^\uparrow`: the two Lagrange equilibria with `Y>0`
- `\mathcal L^\downarrow`: the two Lagrange equilibria with `Y<0`
- `\mathcal E^\uparrow`: the three Euler equilibria with `Y>0`
- `\mathcal E^\downarrow`: the three Euler equilibria with `Y<0`

Their full stable/unstable dimensions in `M_5` are
\[
\begin{array}{c|cc}
\text{family} & \dim W^u & \dim W^s \\
\hline
\mathcal L^\uparrow & 3 & 2 \\
\mathcal L^\downarrow & 2 & 3 \\
\mathcal E^\uparrow & 2 & 3 \\
\mathcal E^\downarrow & 3 & 2
\end{array}
\]

The five projected equilibrium shapes in `B` are only
\[
\{L^+,L^-,E_1,E_2,E_3\}.
\]
So every Q5 transition filter lives on the **10 full endpoint labels in `M_5`**, not on the coarser 5 projected shapes.

Throughout, `(+ -> -)` refers to the signs of the endpoint `Y`-coordinates, not to the sign strata `P_-`, `P_0`, `P_+`.

Q1-Q4 are fixed:
- exact physical energy does not descend to `M_5`
- the invariant strata are `P_-`, `P_0`, `P_+`
- the 5D flow has exactly 10 hyperbolic equilibria
- Q4 gives only a topological coding theorem, not realized symbolic dynamics

---

## 2. Q5.1 Stage 1: sign forcing from \(K' = \frac12 YK\)

### 2.1 Exact object

Let `x(\tau)` be a heteroclinic candidate from a full equilibrium `p` to a full equilibrium `q`:
\[
x(\tau) \to p \quad (\tau\to-\infty),
\qquad
x(\tau) \to q \quad (\tau\to+\infty).
\]
Since every equilibrium lies on `P_0`, one has
\[
K(p)=K(q)=0.
\]
Along the orbit,
\[
K' = \frac12 YK,
\qquad
K(\tau)=K(\tau_0)\exp\!\left(\frac12\int_{\tau_0}^{\tau}Y(\sigma)\,d\sigma\right).
\]

### 2.2 Derivation

If `Y_p<0`, then along the backward tail `x(\tau)\to p`, continuity gives some `\eta>0` and `T` such that
\[
Y(\tau)\le -\eta<0 \qquad (\tau\le T).
\]
Fix `\tau_0\le T`. Then for `\tau<\tau_0`,
\[
\int_{\tau_0}^{\tau}Y(\sigma)\,d\sigma
\ge
\eta(\tau_0-\tau)
\to +\infty
\qquad (\tau\to-\infty).
\]
So if `K(\tau_0)\neq0`, then `|K(\tau)|\to\infty` as `\tau\to-\infty`, contradicting `K(x(\tau))\to K(p)=0`. Hence `K(\tau_0)=0`, and therefore `K\equiv0` on the whole orbit.

If `Y_q>0`, the forward-end argument is identical. For some `\eta>0` and all sufficiently large `\tau`,
\[
Y(\tau)\ge \eta>0,
\]
so
\[
\int_{\tau_0}^{\tau}Y(\sigma)\,d\sigma\to +\infty
\qquad (\tau\to+\infty).
\]
Any nonzero `K(\tau_0)` would force `|K(\tau)|\to\infty`, contradicting `K(x(\tau))\to K(q)=0`. Thus `K\equiv0`.

### 2.3 Strongest honest Q5.1 theorem

> **Q5.1.** Let `p,q` be equilibria and let `x(\tau)` be a heteroclinic orbit from `p` to `q`.
>
> 1. If `Y_p<0`, then every such orbit satisfies `K\equiv0`.
> 2. If `Y_q>0`, then every such orbit satisfies `K\equiv0`.
>
> Equivalently:
> - if `Y_p<0`, then `W^u(p)\subset P_0`
> - if `Y_q>0`, then `W^s(q)\subset P_0`
>
> Therefore any heteroclinic connection whose endpoint `Y`-sign type is **not** `(+ -> -)` is forced to lie entirely in `P_0`.

This is a **stratum-selection theorem**, not an existence theorem. It says which invariant set a connection would have to live in. It does not prove that any heteroclinic connection exists in that set.

---

## 3. Q5.2 Stage 2: dimension filter in the correct stratum

### 3.1 Exact object

Stage 1 splits heteroclinic candidates into two kinds.

1. **Forced-`P_0` channels:** every endpoint-sign channel except `(+ -> -)`
2. **Possibly off-`P_0` channels:** only `(+ -> -)`

The correct dimension count depends on which case one is in.

### 3.2 Derivation for forced-`P_0` channels

Inside `P_0`, the transverse normal at an equilibrium is the decoupled `Y`-mode, so the restricted dimensions are
\[
\begin{array}{c|cc}
\text{family} & \dim W^u_{P_0} & \dim W^s_{P_0} \\
\hline
\mathcal L^\uparrow & 2 & 2 \\
\mathcal L^\downarrow & 2 & 2 \\
\mathcal E^\uparrow & 1 & 3 \\
\mathcal E^\downarrow & 3 & 1
\end{array}
\]

So for a forced-`P_0` channel, the correct expected intersection count is
\[
d_0(p,q):=\dim W^u_{P_0}(p)+\dim W^s_{P_0}(q)-4.
\]
The full table is
\[
\begin{array}{c|cccc}
 d_0(p,q) & \mathcal L^\uparrow & \mathcal L^\downarrow & \mathcal E^\uparrow & \mathcal E^\downarrow \\
\hline
\mathcal L^\uparrow & 0 & 0 & 1 & -1 \\
\mathcal L^\downarrow & 0 & 0 & 1 & -1 \\
\mathcal E^\uparrow & -1 & -1 & 0 & -2 \\
\mathcal E^\downarrow & 1 & 1 & 2 & 0
\end{array}
\]

Interpretation in `P_0`:
- `d_0=1`: codimension-zero isolated connections modulo time
- `d_0=2`: one surplus dimension
- `d_0=0`: delicate
- `d_0<0`: generically ruled out in `P_0`

### 3.3 Derivation for possible off-`P_0` channels

Only the endpoint-sign channel `(+ -> -)` can be genuinely off `P_0`. For those candidates the ambient problem is in full `M_5`, so the correct count is
\[
d_M(p,q):=\dim W^u(p)+\dim W^s(q)-5.
\]
Restricting to the `(+ -> -)` block gives
\[
\begin{array}{c|cc}
 d_M(p,q) & \mathcal L^\downarrow & \mathcal E^\downarrow \\
\hline
\mathcal L^\uparrow & 1 & 0 \\
\mathcal E^\uparrow & 0 & -1
\end{array}
\]

So among genuinely off-`P_0` candidates:
- `\mathcal L^\uparrow \to \mathcal L^\downarrow` is codimension-zero
- `\mathcal L^\uparrow \to \mathcal E^\downarrow` and `\mathcal E^\uparrow \to \mathcal L^\downarrow` are delicate
- `\mathcal E^\uparrow \to \mathcal E^\downarrow` is generically ruled out

### 3.4 Strongest honest Q5.2 theorem

> **Q5.2.**
>
> 1. For every endpoint-sign channel except `(+ -> -)`, any heteroclinic connection is forced into `P_0`, so the relevant filter is `d_0`.
> 2. Only the `(+ -> -)` channel can support a genuinely off-`P_0` connection, so only there does the full-space filter `d_M` apply to off-`P_0` candidates.
> 3. Among the `(+ -> -)` channels, the only codimension-zero off-`P_0` candidate family is
>    \[
>    \mathcal L^\uparrow \to \mathcal L^\downarrow.
>    \]

Again, these are only **filters**. They do not prove that any of the counted channels are realized by actual manifold intersections.

A `(+ -> -)` connection could still lie in `P_0`; the statement above identifies only which `(+ -> -)` channels can be genuinely off `P_0` without codimension penalty.

---

## 4. Q5.3 The smallest honest upgrade from topological code to realized code

Q4 gives only the topological code:

- open collision-free projected segments -> groupoid classes in `\Pi_1(B)`
- closed collision-free projected orbits -> conjugacy classes in `F_2`
- asymptotic projected segments -> groupoid classes between limiting projected shapes

The missing object is still an **orbit-existence theorem**.

After Q5.1-Q5.2, the realization gap is sharper. The missing theorem must work in the **correct invariant stratum** selected by Stage 1:

- inside `P_0` for all forced-`P_0` channels
- and in either `P_-`, `P_0`, or `P_+` for the `(+ -> -)` channel

The smallest live upgrade remains a **connecting-orbit theorem between transverse sections**, formulated in prescribed relative homotopy classes of projected paths. Stage 1 now tells us in which stratum the theorem must be applied.

A variational theorem would also suffice, but it is best viewed as one possible proof mechanism for that missing global connector. A verified heteroclinic network or a Poincare return map is stronger than needed for Q5.

### 4.1 Strongest honest Q5.3 theorem

> **Q5.3.** The smallest honest extra ingredient is a global connecting-orbit theorem in prescribed relative homotopy classes, formulated in the invariant stratum selected by the Stage-1 sign forcing.
>
> Nothing in Q1-Q4 plus the present filters proves that theorem.

So Q4's code remains topological only.

---

## 5. Strongest honest theorem for Q5

Q5 does not end with a full-space dimension table. It ends with a **two-stage transition filter**.

- **Stage 1** is forced by the exact scalar law
  \[
  K' = \frac12 YK.
  \]
  It implies that any heteroclinic candidate with source on a negative `Y`-branch or target on a positive `Y`-branch must satisfy `K\equiv0` and hence lie in `P_0`.

- Therefore only endpoint-sign channel `(+ -> -)` can be genuinely off `P_0`.

- **Stage 2** then depends on the selected stratum:
  - for forced-`P_0` channels, use the `P_0` count `d_0`
  - for genuinely off-`P_0` `(+ -> -)` channels, use the full-space count `d_M`

- Among the `(+ -> -)` channels, the only codimension-zero off-`P_0` candidate family is
  \[
  \mathcal L^\uparrow \to \mathcal L^\downarrow.
  \]

This is a theorem about **which stratum must carry a candidate connection** and **which dimension count applies there**. It does not prove the existence of any connection.

---

## 6. What remains open after Q5

1. **Actual intersections.**  
   For every channel surviving the two-stage filter, it is still open whether `W^u(p) \cap W^s(q)` is nonempty in the exact three-body flow.

2. **Off-`P_0` realization of `(+ -> -)` channels.**  
   It remains open which `(+ -> -)` channels are realized in `P_-` or `P_+`, and which are realized only inside `P_0`.

3. **Orbit realization in prescribed topological classes.**  
   Q4's groupoid and conjugacy-class codes are still not realized by a theorem producing actual orbits in prescribed classes.

4. **Periodic classes and symbolic dynamics.**  
   There is still no proved transition graph, no transition matrix, no forbidden-word theorem, no horseshoe, and no full shift.
