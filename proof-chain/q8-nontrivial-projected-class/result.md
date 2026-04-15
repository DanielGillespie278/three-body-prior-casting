# Result: Three-Body Q8 Preserved State

**Type**: result  
**Date**: 2026-04-03  
**Model**: GPT 5.4 Pro thread + Codex audit  
**Prior cast**: `three_body_q8_prior_cast.py`  
**Preserved state**: `three_body_q1_q2_result.md`, `three_body_q3_result.md`, `three_body_q4_result.md`, `three_body_q5_result.md`, `three_body_q6_result.md`, `three_body_q7_result.md`  
**Chain**: preserves the corrected Q8 state after the fixed Q1-Q7 foundation

---

## 1. Fixed starting point

Work from the preserved Q1-Q7 state only.

The settled Q7 fact is:

- there is one actual forced-`P_0` heteroclinic
  \[
  (L^+,0,+2\sqrt6)\to(E_3,0,+\sqrt{20\sqrt2})
  \]
  whose projected shape path is nonconstant
- but the completed projected path lies in a contractible collision-free isosceles arc
- so the realized class in `B` is still topologically simple

Q8 asks for the first actual orbit whose projected class in `B` is genuinely nontrivial.

---

## 2. Frontier compression after Q7

After Q7, the first failing implication is:
\[
\text{actual orbit exists}
\;\not\Rightarrow\;
\text{projected class in } B \text{ is nontrivial.}
\]

The failure occurs at the **carrier audit**:
if the projected image is trapped in a collision-free contractible carrier relative to its endpoints, then the realized class is topologically simple even if the orbit is dynamically genuine.

So the dead routes are:

1. same-shape invariant-line connections
2. nonconstant projected paths confined to a contractible isosceles arc
3. more generally, any proof whose projected image stays in a collision-free arc, line, or disk-like patch

The first live object is therefore a finite orbit segment whose projection stays in a **noncontractible** carrier.

---

## 3. Q8.1 Chosen target

The smallest live target after Q7 is not another equilibrium-to-equilibrium connection. It is a **section-to-section orbit segment** in a puncture collar, with projected class winding once around a binary puncture.

This is smaller than an equilibrium-to-equilibrium theorem because:

1. it drops the asymptotic `\tau\to\pm\infty` endpoint conditions
2. it uses only local puncture dynamics from Q3
3. it avoids the global stable/unstable intersection problem that still blocks nontrivial heteroclinic realization

So the route shifts from global asymptotic existence to local annular realization.

---

## 4. Q8.2 Exact realization problem

Fix the binary puncture
\[
s_*=(0,0,-1),
\]
corresponding to `r_{12}=0`.

Use the Q3 geodesic polar coordinates `(\rho,\phi)` around this puncture. For small `\varepsilon>0`, define the puncture annulus
\[
A_\varepsilon:=\left\{s(\rho,\phi):\frac{3\varepsilon}{4}\le \rho\le \frac{5\varepsilon}{4}\right\}\subset B.
\]

Its universal cover is a strip, so relative homotopy classes in `A_\varepsilon` are indexed by lift change in the angular variable `\phi`.

The ambient invariant flow is the reduced 5D flow on `P_-`.

Choose the initial reduced state
\[
x_\varepsilon(0):
\qquad
\rho=\varepsilon,\quad
\phi=0,\quad
\rho'=0,\quad
\phi'=2^{5/4}\varepsilon^{-3/2},\quad
Y=0.
\]

Using the Q3 puncture asymptotics and
\[
K=\frac{Y^2+|s'|^2}{8}-U(s),
\]
one gets
\[
K(x_\varepsilon(0))<0
\]
for sufficiently small `\varepsilon`, so the resulting orbit lies in `P_-`.

Rescale
\[
\rho=\varepsilon r,
\qquad
\tau=\varepsilon^{3/2}t,
\qquad
\phi=\theta,
\qquad
Y=\varepsilon^{1/2}y.
\]
Then on compact `r`-sets bounded away from `0`, the reduced equations become a perturbation of the circular Kepler system, and at `\varepsilon=0` there is the exact circular solution
\[
r\equiv1,
\qquad
\theta(t)=2^{5/4}t,
\qquad
y\equiv0.
\]

So the exact realization problem is a finite-time persistence problem for this circular puncture-collar orbit.

---

## 5. Q8.3 One realized genuinely nontrivial projected class

Fix `0<\beta<\pi` and let
\[
T:=\frac{2\pi+2\beta}{2^{5/4}}.
\]

By continuous dependence of smooth ODEs on finite time intervals, for sufficiently small `\varepsilon` the true scaled solution stays arbitrarily close to the circular `\varepsilon=0` solution on `[0,T]`.

Hence for small enough `\varepsilon`:

1. the projected orbit stays in the annulus `A_\varepsilon`
2. the lifted angular coordinate increases strictly
3. there exists a time `\tau_\beta>0` such that the lift change satisfies
   \[
   \widetilde\phi(\tau_\beta)-\widetilde\phi(0)=2\pi+\beta
   \]

Therefore the projected orbit segment
\[
\gamma_\varepsilon:=\pi\bigl(x_\varepsilon|_{[0,\tau_\beta]}\bigr)
\]
realizes the winding-one class in
\[
\Pi_1(B)(p_\varepsilon,q_\varepsilon),
\]
where
\[
p_\varepsilon=\pi(x_\varepsilon(0)),
\qquad
q_\varepsilon=\pi(x_\varepsilon(\tau_\beta)).
\]

This class is genuinely nontrivial because:

- the carrier `A_\varepsilon` is an annulus, not a contractible arc
- relative homotopy classes there are already separated by winding index
- the inclusion `A_\varepsilon\hookrightarrow B` preserves the nontriviality of a small puncture loop

So Q8 proves an exact section-to-section orbit segment in `P_-` whose canonical Q4 object is a genuinely nontrivial groupoid class in `B`.

The realized object is:
\[
[\gamma_\varepsilon]\in \Pi_1(B)(p_\varepsilon,q_\varepsilon).
\]
It is not canonically a conjugacy class in `F_2`, because the segment is open rather than periodic.

---

## 6. Strongest honest theorem now

The smallest provable realization of a genuinely nontrivial projected class after Q7 is a finite section-to-section orbit segment in a puncture annulus.

The exact theorem earned is:

> **Q8.** For any chosen binary puncture and any `0<\beta<\pi`, there exist sufficiently small `\varepsilon>0` and an exact reduced orbit segment
> \[
> x_\varepsilon:[0,\tau_\beta]\to P_-
> \]
> whose projected shape path stays collision-free in a puncture annulus, winds once around the puncture, and realizes a genuinely nontrivial groupoid class
> \[
> [\gamma_\varepsilon]\in \Pi_1(B)(p_\varepsilon,q_\varepsilon).
> \]

This is the first genuinely nontrivial projected-class realization in the chain.

It is still not:

- an equilibrium-to-equilibrium theorem
- a periodic-orbit realization
- a conjugacy-class theorem in `F_2`
- or symbolic dynamics

---

## 7. Strongest honest theorem for Q8

After Q7, the smallest route to a genuinely nontrivial projected class is not another heteroclinic. It is a local section-to-section segment in a puncture collar.

Using the Q3 puncture asymptotics and a finite-time perturbation of the circular Kepler solution in scaled puncture coordinates, one obtains an exact reduced orbit segment in `P_-` whose projection remains in a puncture annulus and whose lifted angular coordinate changes by `2\pi+\beta`.

Therefore its canonical Q4 coding object is a genuinely nontrivial groupoid class in `B`.

So Q8 crosses the first topologically nontrivial realization frontier.

---

## 8. What remains open after Q8

1. **Nontrivial equilibrium-to-equilibrium realization.**  
   The first genuinely nontrivial asymptotic realization is still open. The exact blocker is now a global stable/unstable intersection problem together with control that the connecting orbit actually enters and exits a puncture annulus rather than remaining in a contractible carrier.

2. **Arbitrary prescribed groupoid classes.**  
   Q8 realizes one annular winding class, not a general realization theorem for prescribed classes.

3. **Periodic or loop classes.**  
   Nothing here gives a periodic orbit, so there is still no canonical conjugacy-class realization in `F_2`.

4. **Transition graph and symbolic dynamics.**  
   There is still no family-level transition graph, no horseshoe, and no symbolic-dynamics theorem.
