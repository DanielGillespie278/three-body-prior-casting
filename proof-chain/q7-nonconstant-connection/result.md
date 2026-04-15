# Result: Three-Body Q7 Preserved State

**Type**: result  
**Date**: 2026-04-03  
**Model**: GPT 5.4 Pro thread + Codex audit  
**Prior cast**: `three_body_q7_prior_cast.py`  
**Preserved state**: `three_body_q1_q2_result.md`, `three_body_q3_result.md`, `three_body_q4_result.md`, `three_body_q5_result.md`, `three_body_q6_result.md`  
**Chain**: preserves the corrected Q7 state after the fixed Q1-Q6 foundation

---

## 1. Fixed starting point

Work from the preserved Q1-Q6 state only.

The settled Q6 fact is:

- there is one actual off-`P_0` heteroclinic
  \[
  (L^+,0,+2\sqrt6)\to(L^+,0,-2\sqrt6)
  \]
  obtained from an invariant fixed-shape line
- its projected shape path is constant
- so it realizes only the trivial projected class in `B`

Q7 asks for the first actual connection whose projected shape path is genuinely nonconstant.

---

## 2. Q7.1 Chosen target

Choose the exact full-equilibrium pair
\[
p=(L^+,0,+2\sqrt6),
\qquad
q=(E_3,0,+\sqrt{20\sqrt2}).
\]

This is one concrete member of the isolated forced-`P_0` codimension-zero family
\[
\mathcal L^\uparrow \to \mathcal E^\uparrow.
\]

It is the best next target after Q6 because:

1. it is a forced-`P_0` codimension-zero channel, so it attacks the first genuinely global frontier left by Q6
2. the endpoint shapes `L^+` and `E_3` lie on the same reflection-fixed isosceles great circle
   \[
   C:=\{s_1=0\}\cap B
   \]
3. that symmetry reduces the problem to a 2D invariant surface inside `P_0`

The endpoint projections differ:
\[
\pi(p)=L^+,
\qquad
\pi(q)=E_3,
\qquad
L^+\neq E_3.
\]
So any connection `p -> q` has nonconstant projected shape path.

---

## 3. Q7.2 Exact reduced existence problem

The exact ambient invariant set is the positive-`Y` isosceles slice
\[
S_+ := P_0\cap T(C)\times \mathbb R_Y\cap\{Y>0\},
\qquad
C:=\{s_1=0\}\cap B.
\]

Because the potential is even in `s_1`, the reflection
\[
R:(s_1,s_2,s_3;v_1,v_2,v_3;Y)\mapsto(-s_1,s_2,s_3;-v_1,v_2,v_3;Y)
\]
preserves the full 5D flow, and its fixed set `T(C)\times \mathbb R_Y` is invariant.

Parameterize the great circle by arclength
\[
s(q)=(0,\sin q,\cos q),
\qquad q\in(-\pi,\pi),
\]
so that
\[
q=0 \leftrightarrow E_3,
\qquad q=\frac\pi2 \leftrightarrow L^+,
\qquad q=-\frac\pi2 \leftrightarrow L^-.
\]

Let `u=q'`. On `T(C)\times\mathbb R_Y`, the full system reduces to
\[
q'=u,
\]
\[
u' = 4U_C'(q)-\frac14Yu,
\]
\[
Y' = \frac14Y^2+\frac12u^2-2U_C(q),
\]
where
\[
U_C(q)=\frac1{\sqrt{1+\cos q}}+\frac2{\sqrt{1-\frac12\cos q}}.
\]

Inside `P_0`,
\[
u^2+Y^2=8U_C(q),
\]
so on `S_+`
\[
Y=\sqrt{8U_C(q)-u^2},
\qquad
Y'=\frac14u^2\ge 0.
\]

The local types on `S_+` are:

- at `p=(L^+,0,+2\sqrt6)`, `p` is a saddle
- at `q=(E_3,0,+\sqrt{20\sqrt2})`, `q` is a sink focus

The exact object to follow is the left unstable branch `\gamma_-^u` of `p` inside `S_+`.

So the reduced existence problem is:
\[
W^u_{S_+}(p)\cap W^s_{S_+}(q)\neq\varnothing.
\]
Equivalently, it is enough to prove
\[
\omega(\gamma_-^u)=\{q\}.
\]

---

## 4. Q7.3 One actual forced-\(P_0\) connection with nonconstant projected shape

Let `\gamma_-^u(\tau)` be the left unstable branch of `p` in `S_+`, so
\[
\alpha(\gamma_-^u)=\{p\}.
\]

The proof has four steps.

### 4.1 Barrier from monotone `Y`

Inside `P_0`,
\[
Y'=\frac14u^2\ge 0.
\]
Along the nontrivial unstable branch, one has the stronger integral identity
\[
Y(\tau)-2\sqrt6=\frac14\int_{-\infty}^{\tau}u(\sigma)^2\,d\sigma>0
\]
for every finite `\tau`, since the branch is not identically equilibrium and `u` is not identically zero on any forward interval after launch.

Hence every forward point of `\gamma_-^u` satisfies
\[
Y(\tau)>2\sqrt6.
\]

### 4.2 Exclusion of `q=\pm\pi/2`

At `q=\pm\pi/2`, one has `U_C=3`, so on `P_0`
\[
u^2+Y^2=24,
\]
hence
\[
Y\le 2\sqrt6.
\]
This contradicts the strict inequality above. Therefore the branch can never hit `q=\pm\pi/2` at positive time.

Since it starts with `q<\pi/2`, continuity gives
\[
-\frac\pi2<q(\tau)<\frac\pi2
\qquad\text{for all forward time.}
\]

### 4.3 Forward precompactness

Fix `\tau_1` on the forward branch and set `y_1:=Y(\tau_1)>2\sqrt6`.

Because `U_C(\pm\pi/2)=3<y_1^2/8`, continuity gives `\delta>0` such that
\[
8U_C(q)<y_1^2
\qquad\text{whenever }|q|\ge \frac\pi2-\delta.
\]

But on `P_0`,
\[
Y(\tau)^2\le 8U_C(q(\tau)),
\]
while `Y(\tau)\ge y_1` for all `\tau\ge\tau_1`. Hence
\[
|q(\tau)|\le \frac\pi2-\delta
\qquad(\tau\ge\tau_1).
\]

On that compact interval,
\[
U_C(q)\le U_C(0)=\frac5{\sqrt2},
\]
so
\[
u(\tau)^2+Y(\tau)^2\le 8U_C(0)=20\sqrt2.
\]
Thus the forward tail of `\gamma_-^u` is precompact in `S_+`.

### 4.4 Omega-limit identification

Let `\Omega:=\omega(\gamma_-^u)`. By precompactness, `\Omega` is nonempty, compact, and invariant.

Since `Y` is monotone increasing and bounded on the forward tail, `Y(\tau)\to Y_\infty`, so `Y` is constant on `\Omega`. But on `S_+`,
\[
Y'=\frac14u^2.
\]
Therefore every point of `\Omega` has `u=0`. Invariance then forces
\[
u'=4U_C'(q)=0,
\]
so every point of `\Omega` is an equilibrium of the reduced flow.

Inside the strip `|q|<\pi/2`, the only such equilibrium is
\[
(E_3,0,+\sqrt{20\sqrt2}).
\]
The positive Lagrange equilibria lie at `q=\pm\pi/2`, already excluded. Hence
\[
\Omega=\{(E_3,0,+\sqrt{20\sqrt2})\}.
\]

So `\gamma_-^u` is a genuine heteroclinic orbit from `p` to `q`.

Therefore there exists an actual forced-`P_0` heteroclinic
\[
(L^+,0,+2\sqrt6)\longrightarrow(E_3,0,+\sqrt{20\sqrt2})
\]
contained entirely in `P_0`, and
\[
W^u_{S_+}(L^+,0,+2\sqrt6)\cap W^s_{S_+}(E_3,0,+\sqrt{20\sqrt2})\neq\varnothing.
\]
Hence also
\[
W^u_{P_0}(L^+,0,+2\sqrt6)\cap W^s_{P_0}(E_3,0,+\sqrt{20\sqrt2})\neq\varnothing.
\]

---

## 5. Coding consequence

The projected shape path is nonconstant because the endpoint shapes differ.

Its canonical Q4 coding object is an asymptotic groupoid class in
\[
\Pi_1(B)(L^+,E_3).
\]

The orbit interior lies in the open collision-free isosceles interval
\[
I:=\{s(q): |q|<\pi/2\}\subset B.
\]
The completed asymptotic projected path lies in the closed collision-free arc
\[
A:=\{s(q):-\pi/2\le q\le \pi/2\}\subset B,
\]
which contains both endpoints `L^+` and `E_3`.

Since `A` is contractible, the realized projected class is the contractible isosceles-arc class between `L^+` and `E_3`, not a puncture-winding class.

After choosing the standard monotone arc in `A` as the reference connector, the associated free-group word representative is trivial. But canonically, the honest object remains a groupoid class, not a conjugacy class.

---

## 6. Strongest honest theorem now

Q6 proved one actual connection, but only by a fixed-shape invariant line, so its projected shape path was constant.

Q7 proves the first actual heteroclinic whose projected shape path genuinely moves on the shape sphere:

> **Q7.** In the forced-`P_0` codimension-zero channel
> \[
> \mathcal L^\uparrow \to \mathcal E^\uparrow,
> \]
> there is a concrete realized connection
> \[
> (L^+,0,+2\sqrt6)\longrightarrow(E_3,0,+\sqrt{20\sqrt2})
> \]
> contained in `P_0`.
>
> Its projected shape path is nonconstant, remains collision-free, and realizes the contractible isosceles-arc class between `L^+` and `E_3`.

This is still not a general realization theorem for prescribed groupoid classes, not a puncture-winding realization theorem, and not symbolic dynamics.

---

## 7. Strongest honest theorem for Q7

After Q6, the smallest theorem that can genuinely move the projected shape is the isolated forced-`P_0` codimension-zero pair
\[
(L^+,0,+2\sqrt6)\to(E_3,0,+\sqrt{20\sqrt2}).
\]

That pair lies in the reflection-fixed isosceles invariant surface `S_+ \subset P_0`. On that surface:

- `L^{+\uparrow}` is a saddle
- `E_3^\uparrow` is a sink focus
- `Y'=u^2/4\ge 0`
- the unstable branch launched from `L^{+\uparrow}` cannot leave the compact collision-free strip `|q|<\pi/2`

The forward orbit is therefore precompact, and its omega-limit must be an equilibrium. The only possible equilibrium in that strip is `E_3^\uparrow`. Hence there is a genuine heteroclinic
\[
(L^+,0,+2\sqrt6)\longrightarrow(E_3,0,+\sqrt{20\sqrt2})
\]
inside `P_0`.

This is the first realized connection in the chain whose projected shape path is nonconstant. Its topological class is still the simple contractible isosceles-arc class, not a puncture-winding class.

---

## 8. What remains open after Q7

1. **Other isolated forced-`P_0` channels.**  
   The argument is specific to one symmetry-reduced pair. It does not yet prove the analogous connections for the other isolated codimension-zero forced-`P_0` families.

2. **Nontrivial projected classes.**  
   The realized Q7 orbit stays in a contractible isosceles arc, so it does not realize a nontrivial winding class in `B`.

3. **Family-level realization.**  
   Nothing here yields a transition graph or a theorem that every codimension-zero filtered channel is realized.

4. **Symbolic dynamics.**  
   Even after Q7, there is still no theorem realizing arbitrary prescribed groupoid classes, no return map, no horseshoe, and no forbidden-word theorem.
