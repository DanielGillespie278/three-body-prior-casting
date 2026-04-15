# Result: Three-Body Q10 Preserved State

**Type**: result  
**Date**: 2026-04-03  
**Model**: GPT 5.4 Pro thread + Codex audit  
**Prior cast**: `three_body_q10_prior_cast.py`  
**Preserved state**: `three_body_q1_q2_result.md`, `three_body_q3_result.md`, `three_body_q4_result.md`, `three_body_q5_result.md`, `three_body_q6_result.md`, `three_body_q7_result.md`, `three_body_q8_result.md`, `three_body_q9_result.md`  
**Chain**: preserves the corrected Q10 state after the fixed Q1-Q9 foundation

---

## 1. Fixed starting point

Work from the preserved Q1-Q9 state only.

The settled Q9 fact is:

- the smallest asymptotic target is the same-shape Lagrange pair
  \[
  p=(L^+,0,+2\sqrt6),
  \qquad
  q=(L^+,0,-2\sqrt6)
  \]
- the first nontrivial equilibrium-to-equilibrium frontier had been compressed to an annulus-splicing problem in `P_-`
- the first exact missing lemma had not yet been split beyond the broad section-splicing stage

Q10 attacks that splice directly and refines where it first breaks.

---

## 2. Frontier compression after Q9

The live ambient problem remains the same-shape pair
\[
p=(L^+,0,+2\sqrt6),
\qquad
q=(L^+,0,-2\sqrt6)
\]
inside `P_-`.

After a successful splice, the projected coding object would be a based loop class in
\[
\Pi_1(B)(L^+,L^+) \cong \pi_1(B,L^+),
\]
not yet a periodic conjugacy class.

The dead routes are now explicit:

1. another local puncture-collar winding theorem
2. another same-shape invariant-line heteroclinic
3. another isosceles `P_0` argument
4. a proof of mere annulus entry without control of the exact Q8 entrance section

The first failing implication is not
\[
\text{local annular winding exists}
\Rightarrow
\text{transported traces intersect},
\]
but earlier:
\[
\text{the same-shape unstable manifold reaches the chosen puncture annulus geometrically}
\;\not\Rightarrow\;
\text{it hits the exact Q8 entrance section.}
\]

So the first exact open sublemma is the incoming-hit statement
\[
U_{\mathrm{in}}^\varepsilon(p)
=
W^u(p)\cap\Sigma_{\mathrm{in}}^\varepsilon
\neq
\varnothing.
\]

This is the central Q10 compression.

---

## 3. Concrete Q10 annulus-splicing configuration

Fix the binary puncture from Q3,
\[
s_*=(0,0,-1),
\]
with geodesic polar coordinates
\[
s(\rho,\phi)
=
(\sin\rho\cos\phi,\ \sin\rho\sin\phi,\ -\cos\rho).
\]

Take the Q8 annulus
\[
A_\varepsilon
=
\left\{
\frac{3\varepsilon}{4}\le \rho\le \frac{5\varepsilon}{4}
\right\}
\subset B.
\]

Choose
\[
\beta=\frac{\pi}{6},
\qquad
c=2^{5/4}.
\]

Use the Q8 entrance state
\[
x_{\mathrm{in}}^\varepsilon
=
(\rho,\phi,\rho',\phi',Y)
=
(\varepsilon,0,0,c\varepsilon^{-3/2},0),
\]
and let `x_{\mathrm{out}}^{\varepsilon,\beta}` be the terminal point of the preserved Q8 winding segment with lifted angle change `2\pi+\beta`.

Let
\[
\Sigma_{\mathrm{in}}^\varepsilon\ni x_{\mathrm{in}}^\varepsilon,
\qquad
\Sigma_{\mathrm{out}}^{\varepsilon,\beta}\ni x_{\mathrm{out}}^{\varepsilon,\beta}
\]
be sufficiently small transverse 4-discs supporting the Q8 local transport map
\[
\Psi_{\varepsilon,\beta}:
\Sigma_{\mathrm{in}}^\varepsilon\supset \mathcal U_{\mathrm{in}}
\to
\mathcal U_{\mathrm{out}}\subset \Sigma_{\mathrm{out}}^{\varepsilon,\beta}.
\]

The section traces remain
\[
U_{\mathrm{in}}^\varepsilon(p)=W^u(p)\cap\Sigma_{\mathrm{in}}^\varepsilon,
\qquad
S_{\mathrm{out}}^{\varepsilon,\beta}(q)=W^s(q)\cap\Sigma_{\mathrm{out}}^{\varepsilon,\beta}.
\]

Nothing in Q1-Q9 proved `U_{\mathrm{in}}^\varepsilon(p)\neq\varnothing` for this exact section.

---

## 4. Geometric annulus access is already proved

Let
\[
C=\{s_1=0\}\cap B,
\qquad
s(q)=(0,\sin q,\cos q),
\qquad
q\in(-\pi,\pi),
\]
and let
\[
F:=T(C)\times \mathbb R_Y.
\]

By the Q7 reflection symmetry, `F` is invariant, and on `F` the full system reduces to
\[
q'=u,
\qquad
u'=4U_C'(q)-\frac14Yu,
\qquad
Y'=\frac14Y^2+\frac12u^2-2U_C(q),
\]
with
\[
U_C(q)=\frac1{\sqrt{1+\cos q}}+\frac2{\sqrt{1-\frac12\cos q}}.
\]

Inside
\[
S_+=P_0\cap F\cap\{Y>0\},
\]
the equilibrium `p` is a saddle, so its 1-dimensional unstable manifold in `S_+` has two local branches. Let `\gamma_+^{u,0}` denote the right branch with `q>\pi/2` for small forward time.

On `(\pi/2,\pi)`, one has
\[
U_C'(q)>0.
\]
Hence if `u` vanished at some first time on that interval, then
\[
u'=4U_C'(q)>0,
\]
contradicting first vanishing after `u>0`. So `u>0` while `q<\pi`, and therefore `q` is strictly increasing.

If `\gamma_+^{u,0}` never reached `q=\pi-\varepsilon`, then its forward orbit would remain in a compact strip and be precompact. Any `\omega`-limit point would satisfy `u=0`, and then invariance would force `U_C'(q_\infty)=0`, impossible on `(\pi/2,\pi)`.

So `\gamma_+^{u,0}` reaches `q=\pi-\varepsilon` in finite time.

Because `W_F^u(p)` is 2-dimensional and `P_0` is a smooth hypersurface transverse to the decoupled `Y`-mode at `p`, there are points of
\[
W_F^u(p)\cap P_-
\]
arbitrarily close to `\gamma_+^{u,0}` near `p`. By continuous dependence, for `\varepsilon` fixed and points chosen close enough, their forward orbits also reach `q=\pi-\varepsilon` in finite time.

On the isosceles slice, `q=\pi-\rho`, so this is genuine entry into the chosen puncture annulus `A_\varepsilon`.

Therefore:

> **Q10 geometric-access theorem.** For every sufficiently small `\varepsilon>0`, the same-shape unstable manifold `W^u(p)\cap P_-` reaches the chosen puncture annulus `A_\varepsilon` geometrically.

This is a real gain beyond Q9.

---

## 5. Why the exact incoming-hit lemma is still open

The chosen Q8 entrance section is centered at
\[
x_{\mathrm{in}}^\varepsilon
=
(\varepsilon,0,0,c\varepsilon^{-3/2},0),
\qquad
c=2^{5/4}.
\]

Shrink `\Sigma_{\mathrm{in}}^\varepsilon` so that every point in it satisfies
\[
|\phi|<\delta,
\qquad
|\phi'-c\varepsilon^{-3/2}|<\delta\varepsilon^{-3/2}
\]
for some small `\delta>0`.

Every orbit in the isosceles fixed set `F` has `s_1=0`. Near the puncture this means
\[
\cos\phi=0,
\qquad
\phi\equiv \frac{\pi}{2}\ \text{or}\ \frac{3\pi}{2},
\qquad
\phi'\equiv 0.
\]
So for small `\delta`,
\[
F\cap \Sigma_{\mathrm{in}}^\varepsilon = \varnothing.
\]

Thus the geometric annulus-entry orbit just proved cannot hit the chosen entrance section.

The other already-controlled branches miss for structural reasons as well:

- the Q6 invariant-line heteroclinic keeps `s(\tau)\equiv L^+`, so it never enters the puncture annulus
- any orbit in `P_0` misses `\Sigma_{\mathrm{in}}^\varepsilon\subset P_-`
- the Q7 realized nonconstant branch is exactly of that forced-`P_0` type

So every currently controlled route misses `\Sigma_{\mathrm{in}}^\varepsilon`.

Any successful hit must come from a genuinely off-`P_0`, non-isosceles branch of `W^u(p)`.

This yields the sharpened frontier statement:

> **Q10 incoming-hit compression theorem.** For the chosen Q10 configuration, the first exact unresolved sublemma is
> \[
> U_{\mathrm{in}}^\varepsilon(p)
> =
> W^u(p)\cap\Sigma_{\mathrm{in}}^\varepsilon
> \neq
> \varnothing.
> \]

Neither outgoing hit, nor transported-trace intersection, nor no-cancellation carrier control has been reached yet.

---

## 6. Smallest obstruction template and verification harness

Let `D_p^u\subset W^u(p)` be a small 2-disk transverse to the flow near `p`, with the invariant-line and isosceles branches treated as explicit boundary pieces.

For each `z\in D_p^u`, let `\tau_\varepsilon(z)` be the first time, if it exists, that the orbit enters the chosen puncture collar and crosses the auxiliary surface `\rho=\varepsilon`.

This gives a first-arrival map
\[
H_\varepsilon:
D_p^u \dashrightarrow (\phi,\rho',\phi',Y).
\]

The chosen Q8 entrance window is a small neighborhood of
\[
(0,0,c\varepsilon^{-3/2},0).
\]

So the exact witness pattern blocking the splice is:

- every genuinely off-`P_0`, non-isosceles orbit in `W^u(p)` either
  1. never reaches the chosen puncture collar, or
  2. reaches `\rho=\varepsilon` only outside the Q8 entrance window

Equivalently, the splice fails at its first step exactly when
\[
H_\varepsilon(D_p^u)
\cap
\mathcal N_\delta(0,0,c\varepsilon^{-3/2},0)
=
\varnothing
\]
for the chosen validated entrance neighborhood `\mathcal N_\delta`.

This gives the correct verification harness for the next prompt: study the first-arrival map onto `\rho=\varepsilon` and determine whether its image meets the validated Q8 entrance window.

---

## 7. Strongest honest theorem now

Q10 does not prove the full same-pair splice.

What it proves is sharper than Q9:

> **Q10.** For one exact Q8 annulus and one exact Q8 entrance section, the same-shape unstable manifold already reaches the chosen puncture annulus geometrically in `P_-`. But every currently controlled branch misses the exact Q8 entrance section for structural reasons. Therefore the first exact unresolved sublemma is the phase-space incoming-hit lemma
> \[
> W^u(L^+,0,+2\sqrt6)\cap\Sigma_{\mathrm{in}}^\varepsilon\neq\varnothing.
> \]

So Q10 compresses the same-pair annulus splice to a smaller and more testable blocker than Q9 had isolated.

---

## 8. Strongest honest theorem for Q10

The full same-pair annulus splice is not proved.

What is proved is:

1. the same-shape unstable manifold reaches the chosen puncture annulus geometrically in `P_-`
2. the already-controlled invariant-line, forced-`P_0`, and isosceles branches all miss the exact Q8 entrance section for structural reasons
3. therefore the first exact open step is the incoming-hit lemma
   \[
   W^u(L^+,0,+2\sqrt6)\cap\Sigma_{\mathrm{in}}^\varepsilon\neq\varnothing
   \]

This is the sharpest honest Q10 result.

---

## 9. What remains open after Q10

1. **Incoming-hit for the chosen Q8 entrance section.**  
   One still has to prove or refute
   \[
   W^u(L^+,0,+2\sqrt6)\cap\Sigma_{\mathrm{in}}^\varepsilon\neq\varnothing.
   \]

2. **Outgoing hit.**  
   After a successful incoming hit, one still needs the stable trace on the chosen Q8 outgoing section.

3. **Transported-trace intersection.**  
   Even with incoming and outgoing hits, one still needs intersection after transport across the annulus.

4. **No-cancellation carrier control.**  
   Only after a successful splice can one certify that the full projected loop retains the annular winding as a genuinely nontrivial based-loop class in
   \[
   \Pi_1(B)(L^+,L^+) \cong \pi_1(B,L^+).
   \]
