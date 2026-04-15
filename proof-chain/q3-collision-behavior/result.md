# Result: Three-Body Q3 Preserved State

**Type**: result  
**Date**: 2026-04-03  
**Model**: GPT 5.4 Pro thread + Codex audit  
**Prior cast**: `three_body_q3_prior_cast.py`  
**Preserved state**: `three_body_q1_q2_result.md`  
**Chain**: preserves the corrected Q3 state after the fixed Q1/Q2 foundation

---

## 1. Fixed starting point

Work from the closed 5D system on
\[
M_5 = T(S^2 \setminus \Delta) \times \mathbb R_Y
\]
with the unit round sphere metric:
\[
D_\tau s' + \frac{1}{4} Y s' = 4 \nabla_{S^2} U(s),
\qquad
Y' = \frac{1}{4} Y^2 + \frac{1}{2} |s'|^2 - 2 U(s),
\qquad
I' = Y I.
\]

Also
\[
K = \frac{Y^2 + |s'|^2}{8} - U(s),
\qquad
K' = \frac{1}{2} Y K,
\qquad
h = I^{-1/2} K.
\]

A useful derived identity is
\[
Y' = 2K + \frac{1}{4} |s'|^2.
\]

Q1 and Q2 are fixed:
- exact physical energy does not descend to `M_5`
- the invariant 5D decomposition is `P_-`, `P_0`, `P_+`
- the 5D flow has exactly 10 hyperbolic equilibria

Q3 starts from that foundation and does not reopen it.

---

## 2. Q3.1 Binary collision near a puncture

Fix the puncture corresponding to `r_12 = 0`, namely
\[
s_* = (0,0,-1).
\]

Use geodesic polar coordinates around the puncture:
\[
s(\rho,\phi)
=
\bigl(\sin \rho \cos \phi,\ \sin \rho \sin \phi,\ -\cos \rho\bigr),
\qquad
0 < \rho \ll 1.
\]

The unit round metric is
\[
g = d\rho^2 + \sin^2 \rho \, d\phi^2,
\qquad
|s'|^2 = \rho'^2 + \sin^2 \rho \, \phi'^2.
\]

### 2.1 Local puncture asymptotics

The normalized side lengths give
\[
U(\rho,\phi)
=
\frac{1}{\sqrt{2}} \csc \frac{\rho}{2}
+
\Bigl(1+\frac{1}{2}\cos \rho-\frac{\sqrt{3}}{2}\sin \rho \cos \phi\Bigr)^{-1/2}
+
\Bigl(1+\frac{1}{2}\cos \rho+\frac{\sqrt{3}}{2}\sin \rho \cos \phi\Bigr)^{-1/2}.
\]

As `rho -> 0`,
\[
\boxed{
U(\rho,\phi)
=
\frac{\sqrt{2}}{\rho}
+
2 \sqrt{\frac{2}{3}}
+
O(\rho).
}
\]

Differentiating gives
\[
\boxed{
U_\rho = -\frac{\sqrt{2}}{\rho^2} + O(1),
\qquad
U_\phi = O(\rho).
}
\]

So the potential has a Kepler-type singularity with a radially dominant force.

### 2.2 Dominant local equations

In these coordinates the shape equations become
\[
\rho'' - \sin \rho \cos \rho \, \phi'^2 + \frac{1}{4} Y \rho' = 4 U_\rho,
\]
\[
\phi'' + 2 \cot \rho \, \rho' \phi' + \frac{1}{4} Y \phi'
=
\frac{4}{\sin^2 \rho} U_\phi.
\]

Equivalently,
\[
(\sin^2 \rho \, \phi')' + \frac{1}{4} Y \sin^2 \rho \, \phi' = 4 U_\phi.
\]

Using the puncture asymptotics,
\[
\boxed{
\rho'' - \rho \phi'^2 + \frac{1}{4} Y \rho'
=
-4 \sqrt{2} \, \rho^{-2} + O(1),
}
\]
\[
\boxed{
(\rho^2 \phi')' + \frac{1}{4} Y \rho^2 \phi' = O(\rho).
}
\]

The scalar equation becomes
\[
\boxed{
Y'
=
\frac{1}{4} Y^2
+
\frac{1}{2}(\rho'^2 + \rho^2 \phi'^2)
+
-2 \sqrt{2} \, \rho^{-1}
+
O(1).
}
\]

Thus the shape force is `O(rho^-2)` singular while `Y'` is only `O(rho^-1)` singular.

### 2.3 Consequence for genuine binary-collision lifts

For a genuine physical binary-collision lift with
\[
I(\tau) \to I_* \in (0,\infty),
\]
we have
\[
\frac{dt}{d\tau} = I^{3/4} \to I_*^{3/4} \in (0,\infty).
\]

So near such an event:
\[
\boxed{
\text{finite } \tau \iff \text{finite } t.
}
\]

The present clock does not slow the event down.

### 2.4 Strongest honest Q3.1 theorem

> **Q3.1.** Near a binary puncture, the 5D vector field has
> \[
> U(\rho,\phi)=\frac{\sqrt2}{\rho}+O(1),
> \qquad
> \rho''-\rho\phi'^2+\frac14Y\rho'=-4\sqrt2\,\rho^{-2}+O(1),
> \]
> \[
> (\rho^2\phi')' + \frac14Y\rho^2\phi' = O(\rho),
> \qquad
> Y'=\frac14Y^2+\frac12(\rho'^2+\rho^2\phi'^2)-2\sqrt2\,\rho^{-1}+O(1).
> \]
> Therefore binary collision is **not** regularized in `M_5`: the puncture remains a genuine force singularity.
>
> For genuine binary-collision lifts with `I -> I_* > 0`, the `tau`-clock and physical time are locally equivalent. What is **not** proved from the present 5D variables alone is the actual finite hitting law `rho(tau) -> 0`; that still requires one extra local binary estimate, namely the Levi-Civita-type control of the angular term.

---

## 3. Q3.2 Total collapse

Now take a physical lift with
\[
I(\tau) \to 0.
\]

This statement is about the lifted dynamics; `I` is not part of `M_5` itself.

### 3.1 First consequences

Since
\[
h = I^{-1/2} K,
\]
we have
\[
\boxed{
K = h I^{1/2} \to 0
\qquad \text{as } I \to 0.
}
\]

Hence
\[
\boxed{
Y' = \frac14 |s'|^2 + o(1)
\qquad \text{as } I \to 0.
}
\]

This immediately rules out finite-`tau` collapse: if `tau_* < infty`, then `Y` is bounded below on every finite tail interval, but
\[
\log I(\tau)-\log I(\tau_0)=\int_{\tau_0}^{\tau} Y(\sigma)\,d\sigma
\]
cannot then go to `-infty` on a finite interval.

So:
\[
\boxed{
I(\tau)\to0 \Longrightarrow \tau\to+\infty.
}
\]

### 3.2 Global lower bound for `U`

Write
\[
U(s)=\frac1a+\frac1b+\frac1c
\]
with
\[
a^2+b^2+c^2=3.
\]

Using
\[
a+b+c \le \sqrt{3(a^2+b^2+c^2)} = 3
\]
and
\[
\left(\frac1a+\frac1b+\frac1c\right)(a+b+c)\ge 9,
\]
one gets
\[
\boxed{
U(s)\ge 3
\qquad \text{for all } s \in S^2 \setminus \Delta.
}
\]

### 3.3 Exact `I`-equation

From
\[
\dot I = I^{1/4} Y
\]
and the `Y`-equation, one obtains
\[
\boxed{
\ddot I = 4h + 2 I^{-1/2} U(s).
}
\]

Using `U(s) >= 3`, for sufficiently small `I` we have
\[
\ddot I \ge 3 I^{-1/2}.
\]

On a collapse tail, this implies eventually `dot I < 0`, and then
\[
\frac{d}{dI}(\dot I^2)=2\ddot I \ge 6 I^{-1/2}.
\]

Integrating yields
\[
\boxed{
\dot I^2 \ge 12 I^{1/2}
\qquad \text{for } I \text{ sufficiently small}.
}
\]

Since `dot I < 0`,
\[
\boxed{
\dot I \le -2 \sqrt{3}\, I^{1/4}.
}
\]

Therefore
\[
\boxed{
Y = \frac{\dot I}{I^{1/4}} \le -2 \sqrt{3}
\qquad \text{eventually.}
}
\]

So
\[
\boxed{
I' = YI \le -2 \sqrt{3}\, I,
}
\]
and hence
\[
\boxed{
I(\tau) \le C e^{-2 \sqrt{3}\, \tau}
\qquad \text{for large } \tau.
}
\]

This is the forced one-sided exponential decay of size in the `tau`-clock.

### 3.4 Physical collapse time

From
\[
\dot I \le -2 \sqrt{3}\, I^{1/4},
}
\]
we get
\[
t_* - t
\le
\int_0^{I(t)} \frac{dJ}{2\sqrt3\,J^{1/4}}
=
\frac{2}{3\sqrt3} I(t)^{3/4}.
\]

So:
\[
\boxed{
t_* - t \le \frac{2}{3\sqrt3} I(t)^{3/4}.
}
\]

In particular, total collapse occurs in finite physical time.

Only the **finite vs infinite** character of physical collapse time is intrinsic at the quotient level. The exact numerical collapse time depends on the lift scale through `dt = I^{3/4} d tau`.

### 3.5 Strongest honest Q3.2 theorem

> **Q3.2.** For any physical lift of the 5D flow with `I(tau) -> 0`:
> 1. `K = h I^(1/2) -> 0`.
> 2. Total collapse cannot occur at finite `tau`; it can only occur as `tau -> +infty`.
> 3. Eventually
>    \[
>    Y \le -2 \sqrt3,
>    \qquad
>    I' \le -2 \sqrt3\, I,
>    \]
>    so
>    \[
>    I(\tau)\le Ce^{-2\sqrt3\,\tau}.
>    \]
> 4. The corresponding physical collapse time is finite:
>    \[
>    t_* - t \le \frac{2}{3\sqrt3} I(t)^{3/4}.
>    \]
>
> What is **not** proved here is the limiting shape. Convergence of `s(tau)` to one of the five central configurations requires an additional collapse theorem of McGehee/Sundman type.

---

## 4. Q3.3 Collision manifold status

Binary collision is `s -> Delta`, i.e. approach to one of the missing punctures of the shape base. Those punctures are not in `M_5`, and the vector field blows up there.

Triple collapse is `I -> 0`. But `I` is not a coordinate on `M_5`, so `I = 0` is not a subset of the 5D quotient either.

The negative-`Y` equilibria from Q2 are interior points of the projected flow. They encode scale-free collapse directions after quotienting out size; they are **not** a collision manifold.

So:

> **Q3.3.** There is **no collision manifold inside `M_5`** for either singularity class.
>
> - Binary collisions live only at the missing punctures `s -> Delta` and remain force-singular there.
> - Triple collapse lives in the omitted size direction `I -> 0`; it is not a subset of `M_5`.

---

## 5. Q3.4 Regularization verdict

The clock
\[
dt = I^{3/4} d\tau
\]
has different effects on the two singularity classes.

### 5.1 Binary collision

For a genuine binary-collision lift, `I -> I_* in (0,infty)`, so `dt/dtau -> I_*^(3/4) in (0,infty)`. The clocks are locally equivalent, the puncture remains singular, and there is no smooth extension through the event in the present state space.

So binary collision is **not regularized** by this clock.

### 5.2 Triple collapse

For total collapse:
- the physical event occurs at finite `t`
- but only at `tau = +infty`

So the clock gives a genuine time-stretching of total collapse. But it does **not**:
- create a smooth collision manifold inside `M_5`
- produce continuation through `I = 0`
- by itself prove convergence to a boundary set

So triple collapse is only **partially** regularized: finite physical collapse time is pushed to infinite `tau`, but the singularity is not turned into a smooth invariant manifold inside the present state space.

### 5.3 Strongest honest Q3.4 theorem

> **Q3.4.** The clock
> \[
> dt = I^{3/4} d\tau
> \]
> does **not** regularize binary collision. It gives only **partial time-desingularization** of triple collapse:
>
> - **Binary collision:** no regularization. The singularity remains at the missing punctures `s -> Delta`, the force still blows up, and for genuine binary-collision lifts the `tau`-clock is locally equivalent to the physical clock.
> - **Triple collapse:** partial time regularization only. Any collapse occurs at finite physical time `t` but only at infinite `tau`. This does not produce a smooth collision manifold inside `M_5`, and it does not give extension through the event.

---

## 6. Strongest honest theorem for Q3

For the closed 5D system
\[
D_\tau s' + \frac14 Y s' = 4\nabla U(s),
\qquad
Y'=\frac14Y^2+\frac12|s'|^2-2U(s),
\qquad
I'=YI,
\]
the two collision classes behave differently.

1. **Binary collision near a puncture** has local form
   \[
   U(\rho,\phi)=\frac{\sqrt2}{\rho}+O(1),
   \]
   \[
   \rho''-\rho\phi'^2+\frac14Y\rho'=-4\sqrt2\,\rho^{-2}+O(1),
   \]
   \[
   (\rho^2\phi')' + \frac14Y\rho^2\phi' = O(\rho),
   \]
   \[
   Y'=\frac14Y^2+\frac12(\rho'^2+\rho^2\phi'^2)-2\sqrt2\,\rho^{-1}+O(1).
   \]
   The puncture remains a genuine singularity. The present clock does not regularize it. For genuine binary-collision lifts with `I -> I_* > 0`, finite `tau` is equivalent to finite `t`. The actual finite-time hitting law still requires one additional local binary blow-up estimate.

2. **Total collapse** satisfies
   \[
   K=hI^{1/2}\to0,
   \]
   so
   \[
   Y'=\frac14|s'|^2+o(1).
   \]
   That already rules out finite-`tau` collapse. Using
   \[
   \ddot I = 4h + 2I^{-1/2}U(s),
   \qquad U(s)\ge3,
   \]
   one gets, for sufficiently small `I`,
   \[
   Y\le -2\sqrt3,
   \qquad
   I' \le -2\sqrt3\,I,
   \]
   hence
   \[
   I(\tau)\le Ce^{-2\sqrt3\,\tau}.
   \]
   Therefore total collapse can occur only as `tau -> +infty`, while the remaining physical time is finite:
   \[
   t_* - t \le \frac{2}{3\sqrt3} I(t)^{3/4}.
   \]

3. **Collision-manifold status:** neither singularity class is a genuine collision manifold inside `M_5`. Binary collision sits at the punctured boundary `s -> Delta`. Triple collapse sits in the omitted size direction `I -> 0`. The negative-`Y` equilibria are projected collapse directions, not a collision manifold.

So the 5D system is a useful reduction and a partial time-desingularization for total collapse, but it is **not** a full collision regularization framework.

---

## 7. What remains open after Q3

The unresolved pieces are now narrow.

### 7.1 Binary collision

The missing step is the local angular estimate that upgrades
\[
\rho''-\rho\phi'^2+\frac14Y\rho'=-4\sqrt2\,\rho^{-2}+O(1)
\]
to a genuine Kepler law
\[
\rho''=-4\sqrt2\,\rho^{-2}+o(\rho^{-2}).
\]

That is the Levi-Civita-style binary blow-up. It would settle finite-`tau` hitting and extension questions.

### 7.2 Total collapse

The present derivation does **not** prove that `s(tau)` converges, or that it must converge to one of the five central configurations. That limiting-shape theorem still requires the additional McGehee/Sundman collapse analysis.

### 7.3 Boundary geometry

Neither singularity class has yet been turned into a smooth boundary object. Binary needs a local puncture blow-up. Triple collapse needs the size variable restored and `I = 0` blown up.
