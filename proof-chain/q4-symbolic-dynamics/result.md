# Result: Three-Body Q4 Preserved State

**Type**: result  
**Date**: 2026-04-03  
**Model**: GPT 5.4 Pro thread + Codex audit  
**Prior cast**: `three_body_q4_prior_cast.py`  
**Preserved state**: `three_body_q1_q2_result.md`, `three_body_q3_result.md`  
**Chain**: preserves the corrected Q4 state after the fixed Q1-Q3 foundation

---

## 1. Fixed starting point

Work from the closed 5D system on
\[
M_5 = T(B) \times \mathbb R_Y,
\qquad
B = S^2 \setminus \Delta,
\qquad
|\Delta| = 3,
\]
with
\[
D_\tau s' + \frac{1}{4} Y s' = 4 \nabla_{S^2} U(s),
\qquad
Y' = \frac{1}{4} Y^2 + \frac{1}{2} |s'|^2 - 2 U(s),
\qquad
I' = YI.
\]

Q1-Q3 are fixed:
- exact physical energy does not descend to `M_5`
- the invariant 5D decomposition is `P_-`, `P_0`, `P_+`
- the 5D flow has exactly 10 hyperbolic equilibria
- binary collision sits at the punctures `s -> Delta` and remains force-singular
- triple collapse sits in the omitted size direction `I -> 0`
- there is no collision manifold inside `M_5`

Q4 starts from that foundation and does not reopen it.

---

## 2. Topological reduction of the coding problem

Let
\[
\pi : M_5 = T(B)\times \mathbb R_Y \to B,
\qquad
\pi(s,v,Y) = s.
\]

The homotopy
\[
H_r(s,v,Y) = (s,(1-r)v,(1-r)Y),
\qquad
0 \le r \le 1,
\]
is a deformation retraction of `M_5` onto the zero section `B`.

So:
\[
\boxed{
M_5 \simeq B.
}
\]

Hence any purely topological coding object for full 5D orbit segments is exactly the same object as for their projected shape paths in `B`. The `s'` and `Y` directions add dynamics, not new topology.

---

## 3. Q4.1 Honest coding objects on \(B\)

### 3.1 Exact topology of \(B\)

Remove one puncture and stereographically project:
\[
S^2 \setminus \{\delta_3\} \cong \mathbb R^2.
\]
Under this homeomorphism the remaining two punctures go to two points, so
\[
B = S^2 \setminus \Delta \cong \mathbb R^2 \setminus \{p_1,p_2\}.
\]

This deformation retracts onto a figure-eight, hence
\[
\boxed{
B \simeq S^1 \vee S^1.
}
\]

Therefore, for any basepoint `b_0 in B`,
\[
\boxed{
\pi_1(B,b_0) \cong F_2.
}
\]

If `a,b` are positive loops around two punctures and `c` is the loop around the third puncture, then on the sphere
\[
abc = 1,
\qquad
c = (ab)^{-1}.
\]

So the honest puncture-winding code is a **two-generator** code with inverses, not a free three-generator code.

### 3.2 Closed collision-free projected orbits

For a closed collision-free projected orbit
\[
\gamma : S^1 \to B,
\]
the canonical object is its **free homotopy class**
\[
[\gamma]_{\mathrm{free}}.
\]

After choosing a point `p = gamma(0)` and a connector `lambda : b_0 -> p`, this becomes
\[
[\lambda * \gamma * \lambda^{-1}] \in \pi_1(B,b_0) \cong F_2.
\]

Changing `lambda` conjugates the element. So the basepoint-free closed-loop code is a conjugacy class in `F_2`, equivalently a cyclically reduced word up to cyclic permutation.

### 3.3 Open collision-free projected segments

For an open collision-free projected segment
\[
\gamma : [0,1] \to B,
\qquad
\gamma(0)=p,\ \gamma(1)=q,
\]
the canonical object is the homotopy class relative endpoints:
\[
\boxed{
[\gamma] \in \Pi_1(B)(p,q),
}
\]
where `Pi_1(B)` is the fundamental groupoid.

To turn this into a word, one must choose connectors
\[
\lambda_p : b_0 \to p,
\qquad
\lambda_q : b_0 \to q,
\]
and define
\[
w(\gamma;\lambda_p,\lambda_q)
=
[\lambda_p * \gamma * \lambda_q^{-1}]
\in \pi_1(B,b_0)\cong F_2.
\]

Changing connectors changes the word by left-right multiplication. So:
- the canonical object is a groupoid class
- a reduced free-group word exists only after extra basepoint/connector choices

### 3.4 Asymptotic projected orbits

If a full 5D orbit `x(tau)` has projected shape path satisfying
\[
s(\tau)\to c_- \quad (\tau\to-\infty),
\qquad
s(\tau)\to c_+ \quad (\tau\to+\infty),
\]
with
\[
c_\pm \in \{L^+,L^-,E_1,E_2,E_3\}\subset B,
\]
then the completed projected path defines a groupoid class
\[
\boxed{
[\bar\gamma]\in \Pi_1(B)(c_-,c_+).
}
\]

If `c_- = c_+`, this becomes a loop class in `pi_1(B,c_-)`.

One important loss of information remains: Q2 gave **10** hyperbolic equilibria in `M_5`, but only **5** equilibrium shapes in `B`. Pure `B`-coding does not distinguish the two `Y`-branches above the same shape.

### 3.5 Strongest honest Q4.1 theorem

> **Q4.1.** The collision-free shape space `B = S^2 \setminus \Delta` is homotopy equivalent to `S^1 \vee S^1`, so `pi_1(B,b_0) \cong F_2`. The honest coding objects are:
>
> - for closed collision-free projected orbits: free homotopy classes, equivalently conjugacy classes in `F_2`
> - for open collision-free projected segments: fundamental-groupoid classes
> - for asymptotic projected orbits: groupoid classes between limiting equilibrium shapes
>
> Any reduced word code depends on basepoint and connector choices except in the closed-loop case, where only conjugacy survives canonically.

---

## 4. Q4.2 What Q1-Q3 already imply

### 4.1 Collision-free projected segments are canonically coded

Every collision-free projected segment has an exact topological code, but the precise object depends on the segment type:
- open segment: groupoid element in `Pi_1(B)`
- closed segment: free homotopy class / conjugacy class in `F_2`
- asymptotic segment: groupoid element between limiting equilibrium shapes

What is **not** earned is any statement that every such class is realized by a genuine orbit of the 5D flow.

### 4.2 Binary-collision terminations

If
\[
s(\tau)\to \delta_i \in \Delta
\]
at terminal time, then the full segment has no endpoint in `B`, hence no completed groupoid element in the current collision-free flow. The canonical code stops at the last collision-free time.

So binary collision is a terminal puncture event for coding, not an interior symbol.

### 4.3 Total collapse after projecting away size

Q3 established that total collapse is `I -> 0` in the omitted size direction, not a boundary event in `B`. Therefore collapse has no necessary topological signature in the projected shape space.

At most, a `B`-code can record a limiting shape if one exists. It does **not** encode `I -> 0`, and it does not distinguish the sign of `Y` unless that extra label is added by hand.

So:
\[
\boxed{
\text{collapse is invisible to pure } B\text{-coding.}
}
\]

### 4.4 Sign strata add no immediate symbolic alphabet

From Q1,
\[
P_-=\{K<0\},
\qquad
P_0=\{K=0\},
\qquad
P_+=\{K>0\}
\]
are invariant in `M_5`.

But they add no new 1-dimensional coding data:
- `P_-` has contractible fibers
- `P_0` and `P_+` have simply connected `S^2`-type fibers

So they do not alter the fundamental-group data inherited from `B`. They are dynamical partitions, not symbolic alphabets.

### 4.5 The 10 equilibria do not yet give a transition graph

Q2 provides only a local hyperbolic skeleton:
- 10 equilibria in `M_5`
- stable and unstable manifolds with known local dimensions
- projected endpoint shapes among `{L^+,L^-,E_1,E_2,E_3}`

A transition graph would require actual global arrows, i.e. proved intersections
\[
W^u(p)\cap W^s(q)\neq\varnothing
\]
for specific pairs `(p,q)`.

Q2 does not provide that. It gives local manifolds, not their global intersections.

### 4.6 Strongest honest Q4.2 theorem

> **Q4.2.** From Q1-Q3 alone, every collision-free projected orbit segment has a canonical topological code in the groupoid/fundamental-group data of `B`. Binary collision terminates that code at a puncture; total collapse is invisible to pure `B`-coding; the sign strata and the 10 hyperbolic equilibria provide auxiliary dynamical labels and a local skeleton, but not a realized symbolic transition system.

---

## 5. Q4.3 What is needed for genuine symbolic dynamics

Topology alone does not give word realization, forbidden words, or full shift.

### 5.1 Actual word realization

To realize a prescribed reduced word by an actual orbit segment, one needs an orbit-existence mechanism that upgrades a topological class to a genuine flow segment. Concrete sufficient structures would include:
- transverse entrance/exit sections plus a connecting-orbit theorem
- or a variational theorem realizing prescribed relative homotopy classes

None of that has been established by Q1-Q3.

### 5.2 Full shift

A full shift would require:
- a compact invariant set `Lambda subset M_5` avoiding singularities
- a transverse Poincare section
- a return map
- and either a Markov partition or a horseshoe / transverse homoclinic-heteroclinic mechanism

Hyperbolic equilibria by themselves are not enough. They are local data, not a global symbolic machine.

### 5.3 Forbidden words

Topology gives only free reduction in `F_2`. Any nontrivial forbidden-word theorem would require a genuine dynamical obstruction such as:
- a transition matrix from a Markov partition
- proved absence of specific stable/unstable intersections
- isolating blocks or covering relations

So:
\[
\boxed{
\text{free-group reduction is topological; forbidden words are dynamical.}
}
\]

### 5.4 Strongest honest Q4.3 theorem

> **Q4.3.** To upgrade the current topological code to genuine symbolic dynamics, one needs:
>
> 1. orbit realization in prescribed groupoid classes for finite words
> 2. a return map with a horseshoe or Markov structure for a full shift
> 3. a transition matrix or another global dynamical obstruction for forbidden words
>
> None of these ingredients has been established by Q1-Q3.

---

## 6. Strongest honest theorem for Q4

Let
\[
x:J\to M_5,
\qquad
\gamma=\pi\circ x:J\to B
\]
be a 5D orbit segment whose projected shape path stays collision-free.

Then:

> **Q4.4.** Because `M_5 = T(B) x R` deformation retracts onto `B`, the canonical topological code of a collision-free 5D orbit segment is exactly the canonical topological code of its projected shape path in `B`.
>
> That code is:
> - a fundamental-groupoid class for an open segment
> - a free homotopy class, equivalently a conjugacy class in `F_2`, for a closed segment
> - a groupoid class between limiting equilibrium shapes for an asymptotic segment whose projected path converges at one or both ends
>
> After choosing a basepoint and endpoint connectors, these classes can be represented by reduced words in the alphabet `{a^(±1), b^(±1)}`. For open segments the word depends on connector choices up to left-right multiplication; for closed loops, up to conjugacy.
>
> From Q1-Q3 alone this is only a topological coding theorem. It does **not** imply:
> - that every such class is realized by an actual orbit of the 5D flow
> - that any nontrivial word is forbidden
> - that the flow contains a full shift
> - or that puncture hits can be used as ordinary symbols

---

## 7. What remains open after Q4

The next missing ingredients are now explicit.

### 7.1 Finite-word realization

To move beyond pure topological coding, one needs a proved orbit-existence mechanism in prescribed groupoid classes.

### 7.2 Full shift

To get a full shift, one needs a compact invariant set and a return map with horseshoe or Markov structure.

### 7.3 Forbidden words

To get forbidden words, one needs an actual transition matrix or another global dynamical obstruction.

### 7.4 Collision itineraries

If one wants symbolic coding that includes collision events rather than only collision-free motion, Q3 already says what is missing:
- puncture blow-up for binary collisions
- size blow-up for triple collapse

Without those, the present code is honest only for collision-free projected motion.
