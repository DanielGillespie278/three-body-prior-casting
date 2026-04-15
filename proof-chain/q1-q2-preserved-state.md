# Result: Three-Body Q1/Q2 Preserved State

**Type**: result  
**Date**: 2026-04-02  
**Model**: GPT 5.4 Pro thread + Codex audit  
**Prior casts**: `three_body_prior_cast.md`, `three_body_follow_up_cast.md`  
**Chain**: preserves the corrected Q1/Q2 state and supersedes the stale "fixed-h surface in 5D" premise inside `three_body_follow_up_cast.md`

---

## 1. Normalization lock

Work from the equal-mass planar `J = 0` problem in the **unit round shape-sphere convention**.

Let
\[
B := S^2 \setminus \Delta,
\]
where `Delta` is the set of three binary-collision punctures, and let
\[
M_5 := TB \times \mathbb R_Y.
\]

The shape potential is
\[
U(s) = A^{-1/2} + B^{-1/2} + C^{-1/2},
\]
with
\[
A = 1 + s_3,
\qquad
B = 1 - \frac{s_3}{2} - \frac{\sqrt{3}}{2} s_1,
\qquad
C = 1 - \frac{s_3}{2} + \frac{\sqrt{3}}{2} s_1.
\]

The closed 5D system is
\[
D_\tau s' + \frac{1}{4} Y s' = 4 \nabla_{S^2} U(s),
\]
\[
Y' = \frac{1}{4} Y^2 + \frac{1}{2} |s'|^2 - 2 U(s).
\]

The recovered size variable satisfies
\[
\frac{I'}{I} = Y,
\qquad
I(\tau) = I_0 \exp\!\left(\int_{\tau_0}^{\tau} Y(\sigma)\, d\sigma\right),
\qquad
dt = I^{3/4} d\tau.
\]

This is the fixed starting point for all later questions.

---

## 2. Q1: Correct energy geometry in the 5D quotient

### 2.1 Physical energy and descended quantity

The reduced physical energy is
\[
h = \frac{\dot I^2}{8I} + \frac{I}{8} |\dot s|^2 - I^{-1/2} U(s).
\]

Under
\[
\dot I = I^{1/4} Y,
\qquad
\dot s = I^{-3/4} s',
\]
this becomes
\[
h = I^{-1/2} \left( \frac{Y^2 + |s'|^2}{8} - U(s) \right).
\]

Define
\[
\boxed{
K(s,s',Y) := \frac{Y^2 + |s'|^2}{8} - U(s).
}
\]

Then
\[
\boxed{
h = I^{-1/2} K.
}
\]

### 2.2 Evolution of `K`

Along the 5D flow,
\[
\boxed{
K' = \frac{1}{2} Y K.
}
\]

So `K` is **not conserved** on `M_5`, but its sign is invariant.

### 2.3 Exact physical energy does not descend to `M_5`

Fix a 5D state `x = (s,v,Y)`. A 6D lift is obtained by choosing any `I > 0` and setting
\[
\dot s = I^{-3/4} v,
\qquad
\dot I = I^{1/4} Y.
\]

At that lift,
\[
h = I^{-1/2} K(x).
\]

So if `K(x) != 0`, changing `I` changes the exact physical energy while leaving the 5D state unchanged. Therefore:

> **Q1.1.** Exact physical energy `h` does **not** descend to a function on `M_5`.

Only `sign(h) = sign(K)` descends.

### 2.4 Invariant sign strata

Define
\[
P_- := \{ K < 0 \},
\qquad
P_0 := \{ K = 0 \},
\qquad
P_+ := \{ K > 0 \}.
\]

Because `K' = (1/2) Y K`, these are invariant under the 5D flow.

Moreover:
- `P_-` and `P_+` are open invariant 5D strata.
- `P_0` is a smooth invariant 4D hypersurface.

The smoothness of `P_0` follows because `0` is a regular value of `K`: if `dK = 0`, then `Y = 0`, `s' = 0`, and `\nabla U(s) = 0`, so
\[
K = -U(s) < 0,
\]
contradicting `K = 0`.

### 2.5 Relation to fixed-energy surfaces in the 6D lift

Let
\[
\widehat M := M_5 \times (0,\infty)_I.
\]

Then
\[
h = I^{-1/2} K.
\]

For `h != 0`, the fixed-energy surface is the graph
\[
\boxed{
I = \left(\frac{K}{h}\right)^2
}
\]
over the corresponding sign stratum `P_sign(h)`.

For `h = 0`,
\[
\boxed{
\Sigma_0 = P_0 \times (0,\infty).
}
\]

So the correct 5D invariant geometry is sign-stratified, not fixed-energy-stratified.

### 2.6 Fiberwise classification

For fixed `s in B`, the fiber of `M_5 -> B` is
\[
T_s B \times \mathbb R \cong \mathbb R^3.
\]

On that fiber,
\[
K_s(v,Y) = \frac{|v|^2 + Y^2}{8} - U(s).
\]

Hence:
- `P_-(s)` is the open 3-ball `|v|^2 + Y^2 < 8 U(s)`.
- `P_0(s)` is the 2-sphere `|v|^2 + Y^2 = 8 U(s)`.
- `P_+(s)` is the exterior `|v|^2 + Y^2 > 8 U(s)`.

After fiberwise radial rescaling by `sqrt(8 U(s))`, the three strata become the unit ball, unit sphere, and unit exterior bundles in `TB oplus epsilon^1`.

Since `TS^2 oplus epsilon^1` is trivial and this trivialization restricts to `B`, we get the non-canonical topological identifications
\[
P_- \cong B \times B^3,
\qquad
P_0 \cong B \times S^2,
\qquad
P_+ \cong B \times (\mathbb R^3 \setminus \overline{B^3}).
\]

This is a topological product statement only, not a dynamical product structure.

### 2.7 Strongest honest Q1 theorem

> **Q1.2.** In the 5D quotient `M_5 = TB x R`, exact physical energy does not descend. The descended quantity is
> \[
> K = \frac{Y^2 + |s'|^2}{8} - U(s),
> \]
> which satisfies
> \[
> K' = \frac{1}{2} Y K.
> \]
> Therefore the correct invariant decomposition is
> \[
> M_5 = P_- \sqcup P_0 \sqcup P_+,
> \]
> where `P_-` and `P_+` are open invariant 5D sign-strata and `P_0` is a smooth invariant 4D hypersurface.

---

## 3. Q2: Stationary skeleton of the 5D flow

### 3.1 Equilibrium equations

An equilibrium has the form
\[
(s_*, 0, Y_*),
\qquad s_* \in B.
\]

The equilibrium conditions are
\[
\nabla_{S^2} U(s_*) = 0,
\qquad
Y_*^2 = 8 U(s_*).
\]

So every critical point `s_*` of `U` produces two equilibria:
\[
\boxed{
(s_*, 0, \pm \sqrt{8 U(s_*)}).
}
\]

Every equilibrium lies on `P_0` because
\[
K = \frac{Y_*^2}{8} - U(s_*) = 0.
\]

### 3.2 Critical points of `U`

The critical set is exactly
\[
\boxed{
\mathrm{Crit}(U) = \{ L^+, L^-, E_1, E_2, E_3 \}.
}
\]

The two equilateral points are
\[
L^+ = (0,1,0),
\qquad
L^- = (0,-1,0),
\]
with
\[
U(L^\pm) = 3.
\]

The three collinear Euler points are
\[
E_1 = \left(\frac{\sqrt{3}}{2}, 0, -\frac{1}{2}\right),
\qquad
E_2 = \left(-\frac{\sqrt{3}}{2}, 0, -\frac{1}{2}\right),
\qquad
E_3 = (0,0,1),
\]
with
\[
U(E_i) = \frac{5}{\sqrt{2}}.
\]

The Euler-point uniqueness on each open equatorial arc follows from strict convexity of the restricted potential there.

### 3.3 Full equilibrium list

There are exactly ten equilibria:

- At the two Lagrange shapes:
\[
(L^\pm, 0, \pm 2 \sqrt{6}).
\]

- At the three Euler shapes:
\[
(E_i, 0, \pm \sqrt{20 \sqrt{2}}),
\qquad i = 1,2,3.
\]

So:

> **Q2.1.** The 5D flow has exactly `10` equilibria, all on `P_0`.

### 3.4 Linearization formula

At an equilibrium
\[
p_* = (s_*, 0, Y_*),
\]
let
\[
H_* := \mathrm{Hess}_{S^2} U(s_*) : T_{s_*} S^2 \to T_{s_*} S^2.
\]

For perturbations
\[
(\xi,\eta,\zeta) \in T_{s_*}S^2 \oplus T_{s_*}S^2 \oplus \mathbb R,
\]
the linearized system is
\[
\xi' = \eta,
\]
\[
\eta' = 4 H_* \xi - \frac{1}{4} Y_* \eta,
\]
\[
\zeta' = \frac{1}{2} Y_* \zeta.
\]

If `lambda` is an eigenvalue of `H_*`, then the corresponding shape-mode eigenvalues satisfy
\[
\mu^2 + \frac{1}{4} Y_* \mu - 4 \lambda = 0,
\]
so
\[
\boxed{
\mu_{\lambda,\pm}
=
-\frac{Y_*}{8}
\pm
\frac{1}{2} \sqrt{\frac{Y_*^2}{16} + 16 \lambda}.
}
\]

The decoupled `Y`-mode eigenvalue is
\[
\boxed{
\mu_Y = \frac{1}{2} Y_*.
}
\]

### 3.5 Hessian at the Lagrange points

At `L^\pm`,
\[
\boxed{
\mathrm{Hess}_{S^2} U = \frac{9}{8} \mathrm{Id}.
}
\]

So both tangent directions have
\[
\lambda_L = \frac{9}{8}.
\]

This yields a pure real saddle shape block in both tangent directions.

Stable/unstable dimensions:
- At `Y_* = +2 sqrt(6)`: `dim W^u = 3`, `dim W^s = 2`.
- At `Y_* = -2 sqrt(6)`: `dim W^u = 2`, `dim W^s = 3`.

Hence both Lagrange equilibria are hyperbolic.

### 3.6 Hessian at the Euler points

At each Euler point `E_i`,
\[
\boxed{
\mathrm{spec}\!\left(\mathrm{Hess}_{S^2} U\right)
=
\left\{
\frac{29 \sqrt{2}}{8},
-\frac{7 \sqrt{2}}{8}
\right\}.
}
\]

So one tangent direction is shape-unstable and the other shape-stable at the Hessian level.

For `Y_* = +sqrt(20 sqrt(2))`:
- the positive-Hessian direction gives one positive and one negative real eigenvalue,
- the negative-Hessian direction gives a complex pair with negative real part,
- the `Y`-mode gives one additional positive real eigenvalue.

Thus:
\[
\dim W^u = 2,
\qquad
\dim W^s = 3.
\]

For `Y_* = -sqrt(20 sqrt(2))`:
- the positive-Hessian direction again gives one positive and one negative real eigenvalue,
- the negative-Hessian direction gives a complex pair with positive real part,
- the `Y`-mode gives one additional negative real eigenvalue.

Thus:
\[
\dim W^u = 3,
\qquad
\dim W^s = 2.
\]

Each Euler equilibrium is hyperbolic. More precisely, the **full linearization** is of saddle-focus type: one real saddle pair, one spiral pair with nonzero real part, and one scalar `Y`-mode.

### 3.7 Strongest honest Q2 theorem

> **Q2.2.** For the corrected 5D equal-mass planar `J = 0` system, the equilibria are exactly
> \[
> (L^\pm, 0, \pm 2 \sqrt{6}),
> \qquad
> (E_i, 0, \pm \sqrt{20 \sqrt{2}}),
> \quad i = 1,2,3,
> \]
> where `L^\pm` are the two equilateral shapes and `E_i` are the three Euler collinear shapes.
>
> All ten equilibria lie on `P_0` and all ten are hyperbolic.

---

## 4. Preserved state for the next frontier

The current preserved state is:

- the closed 5D system in the unit-round-sphere normalization,
- the corrected Q1 sign-stratified geometry,
- the exact list of ten equilibria,
- the Hessian and stable/unstable structure at those equilibria.

The next live frontier is now strictly:

> **Q3.** Collision behavior in the same 5D system.

That question must distinguish:
- binary collision (`s -> Delta` with `I` possibly staying positive),
- total collapse (`I -> 0`),
- finite `tau` versus finite physical time `t`,
- and whether the `dt = I^{3/4} d\tau` clock regularizes either singularity class.
