# Three-Body Q5: Two-Stage Transition Filter and the Realization Gap

## Notation fixed from Q1-Q4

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
So every transition filter in Q5 lives on the **10 full endpoint labels in `M_5`**, not on the coarser 5 projected shapes.

Throughout, `(+ -> -)` means the signs of the endpoint `Y`-coordinates, not the sign of `K`.

---

## Q5.1 Stage 1: sign forcing from `K' = (1/2) Y K`

### Exact object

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

### Derivation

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

The forward-end argument is identical. If `Y_q>0`, then for some `\eta>0` and all sufficiently large `\tau`,
\[
Y(\tau)\ge \eta>0,
\]
so
\[
\int_{\tau_0}^{\tau}Y(\sigma)\,d\sigma\to +\infty
\qquad (\tau\to+\infty).
\]
Again any nonzero `K(\tau_0)` would force `|K(\tau)|\to\infty`, contradicting `K(x(\tau))\to K(q)=0`. Thus `K\equiv0`.

### Proposition

**Proposition Q5.1 (sign forcing).** Let `p,q` be equilibria and let `x(\tau)` be a heteroclinic orbit from `p` to `q`.

1. If `Y_p<0`, then every such orbit satisfies `K\equiv0`.
2. If `Y_q>0`, then every such orbit satisfies `K\equiv0`.

Equivalently:

- if `Y_p<0`, then `W^u(p)\subset P_0`;
- if `Y_q>0`, then `W^s(q)\subset P_0`.

Hence any heteroclinic connection whose endpoint `Y`-sign type is **not** `(+ -> -)` is forced to lie entirely in `P_0`.

### Where the argument stops

This is a **stratum-selection theorem**, not an existence theorem. It says which ambient invariant set a connection would have to live in. It does not prove that any heteroclinic connection exists in that set.

---

## Q5.2 Stage 2: dimension filter in the correct stratum

### Exact object

Stage 1 splits heteroclinic candidates into two kinds.

1. **Forced-`P_0` channels:** every endpoint-sign channel except `(+ -> -)`.
2. **Possibly off-`P_0` channels:** only `(+ -> -)`.

The correct dimension count depends on which case one is in.

### Derivation for forced-`P_0` channels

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

- `d_0=1`: codimension-zero isolated connections modulo time,
- `d_0=2`: one surplus dimension,
- `d_0=0`: delicate,
- `d_0<0`: generically ruled out in `P_0`.

### Derivation for possible off-`P_0` channels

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

- `\mathcal L^\uparrow \to \mathcal L^\downarrow` is codimension-zero,
- `\mathcal L^\uparrow \to \mathcal E^\downarrow` and `\mathcal E^\uparrow \to \mathcal L^\downarrow` are delicate,
- `\mathcal E^\uparrow \to \mathcal E^\downarrow` is generically ruled out.

### Proposition

**Proposition Q5.2 (two-stage dimension filter).**

1. For every endpoint-sign channel except `(+ -> -)`, any heteroclinic connection is forced into `P_0`, so the relevant filter is `d_0`.
2. Only the `(+ -> -)` channel can support a genuinely off-`P_0` connection, so only there does the full-space filter `d_M` apply to off-`P_0` candidates.
3. Among the `(+ -> -)` channels, the only codimension-zero off-`P_0` candidate family is
   \[
   \mathcal L^\uparrow \to \mathcal L^\downarrow.
   \]

### Where the argument stops

Again, these are only **filters**. They do not prove that any of the counted channels are realized by actual manifold intersections.

A `(+ -> -)` connection could still lie in `P_0`; the statement above identifies only which `(+ -> -)` channels can be genuinely off `P_0` without codimension penalty.

---

## Q5.3 The smallest honest upgrade from topological code to realized code

### Exact object

Q4 gives only the topological code:

- open collision-free projected segments -> groupoid classes in `\Pi_1(B)`
- closed collision-free projected orbits -> conjugacy classes in `F_2`
- asymptotic projected segments -> groupoid classes between limiting projected shapes

The missing object is still an **orbit-existence theorem**.

### Derivation

After Q5.1-Q5.2, the realization gap is sharper. The missing theorem must now work in the **correct invariant stratum** selected by Stage 1:

- inside `P_0` for all forced-`P_0` channels,
- and in either `P_-`, `P_0`, or `P_+` for the `(+ -> -)` channel.

The smallest live upgrade remains a **connecting-orbit theorem between transverse sections**, formulated in prescribed relative homotopy classes of projected paths. Stage 1 now tells us in which stratum the theorem must be applied.

A variational theorem would also suffice, but it is best viewed as one possible proof mechanism for that missing global connector. A verified heteroclinic network or a Poincare return map is stronger than needed for Q5.

### Proposition

**Proposition Q5.3 (minimal upgrade, now stratum-aware).**
The smallest honest extra ingredient is a global connecting-orbit theorem in prescribed relative homotopy classes, formulated in the invariant stratum selected by the Stage-1 sign forcing. Nothing in Q1-Q4 plus the present filters proves that theorem.

### Where the argument stops

No such global connecting theorem has been established. So Q4's code remains topological only.

---

## Q5.4 Strongest honest theorem now

### Exact object

Combine:

- Q4's topological coding theorem,
- Q5.1's sign-forcing proposition,
- and Q5.2's stratum-correct dimension filters.

### Theorem

**Theorem Q5.4 (two-stage transition filter, not realization).**
Let `p,q` be full equilibria of the 5D flow.

1. **Stage 1: sign forcing.**  
   If `Y_p<0` or `Y_q>0`, then every heteroclinic connection `p -> q` must lie entirely in `P_0`. Therefore only endpoint-sign type `(+ -> -)` can be genuinely off `P_0`.

2. **Stage 2A: forced-`P_0` filter.**  
   For every sign channel except `(+ -> -)`, the correct dimension count is
   \[
   d_0(p,q)=u_0(p)+s_0(q)-4.
   \]

3. **Stage 2B: off-`P_0` `(+ -> -)` filter.**  
   For genuinely off-`P_0` candidates with endpoint-sign type `(+ -> -)`, the correct count is
   \[
   d_M(p,q)=u(p)+s(q)-5.
   \]
   Among these, the only codimension-zero candidate family is
   \[
   \mathcal L^\uparrow \to \mathcal L^\downarrow.
   \]

This is the strongest honest transition statement now available. It is a **two-stage transition filter**. It is not a transition graph, not a realization theorem, and not symbolic dynamics.

### Where the argument stops

What is still missing is any proof that the relevant stable and unstable manifolds actually intersect, and any theorem that realizes prescribed groupoid or conjugacy classes by actual orbits.

---

## Strongest honest theorem for Q5

Q5 does not end with a full-space dimension table. It ends with a **two-stage transition filter**.

- **Stage 1** is forced by the exact scalar law
  \[
  K' = \frac12 YK.
  \]
  It implies that any heteroclinic candidate with source on a negative `Y`-branch or target on a positive `Y`-branch must satisfy `K\equiv0` and hence lie in `P_0`.

- Therefore only endpoint-sign channel `(+ -> -)` can be genuinely off `P_0`.

- **Stage 2** then depends on the selected stratum:
  - for forced-`P_0` channels, use the `P_0` count `d_0`;
  - for genuinely off-`P_0` `(+ -> -)` channels, use the full-space count `d_M`.

- Among the `(+ -> -)` channels, the only codimension-zero off-`P_0` candidate family is
  \[
  \mathcal L^\uparrow \to \mathcal L^\downarrow.
  \]

This is a theorem about **which stratum must carry a candidate connection** and **which dimension count applies there**. It does not prove the existence of any connection.

## What remains open after Q5

1. **Actual intersections.**  
   For every channel surviving the two-stage filter, it is still open whether `W^u(p) \cap W^s(q)` is nonempty in the exact three-body flow.

2. **Off-`P_0` realization of `(+ -> -)` channels.**  
   It remains open which `(+ -> -)` channels are realized in `P_-` or `P_+`, and which are realized only inside `P_0`.

3. **Orbit realization in prescribed topological classes.**  
   Q4's groupoid and conjugacy-class codes are still not realized by a theorem producing actual orbits in prescribed classes.

4. **Periodic classes and symbolic dynamics.**  
   There is still no proved transition graph, no transition matrix, no forbidden-word theorem, no horseshoe, and no full shift.
