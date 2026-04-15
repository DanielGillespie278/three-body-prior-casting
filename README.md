# three-body-prior-casting

**A nine-step proof chain attacking the reduced planar equal-mass three-body problem using prior casting and frontier compression.**

Open-sourced methodology + raw working notes from a live research thread against one of the oldest open problems in celestial mechanics. Every prior cast, every GPT 5.4 Pro result, every frontier-compression pass — unedited, in sequence, exactly as it happened.

---

## What this repo is

Two things, tightly coupled:

1. **A methodology.** Prior casting (reshaping model priors with code-structured prompts) + frontier compression (turning diffuse open problems into the smallest live lemma). Both techniques live in `methodology/`, documented with the empirical evidence behind each claim.

2. **A real attack.** The reduced planar equal-mass `J=0` three-body problem. Nine steps (Q3→Q11) built on top of a preserved Q1/Q2 foundation. Each step is one GPT 5.4 Pro session with a fresh prior cast. Steps 1–8 are settled theorems. Step 9 (Q11) is the current live frontier as of 2026-04-03.

The repo is not a polished paper. It is the unedited record of a working proof program. The research may be wrong in places. The frontier compression may have missed a shorter route. The casts may be over-engineered. That's the point — if the methodology works, it should work under open conditions, not curated ones.

---

## Why I'm releasing this

I've been hiding work that I believe pushes the frontier of how humans collaborate with frontier models on hard math. Prior casting routinely takes GPT 5.4 Pro from "disciplined but blind" to "finds the structural insight" on problems that have resisted closed-form attack for over a century. That shouldn't be private.

The three-body problem was chosen because it is:

- Genuinely open (Bruns 1887 + Poincaré killed specific routes, not the problem)
- Well-known enough that progress is verifiable by any specialist
- Structurally rich enough to exercise the full methodology (frontier compression, multi-step proof chain, coordinate-level obstruction isolation)
- Not tied to any private substrate or proprietary system

Everything in this repo can be rerun by anyone with a GPT 5.4 Pro subscription. The casts are plain Python pseudocode. The prompts are plain markdown. The method is legible.

---

## Repo layout

```
three-body-prior-casting/
├── README.md                          ← you are here
├── methodology/
│   ├── prior-casting.md               ← the prior casting skill, full theory + empirical evidence
│   ├── frontier-compression.md        ← the frontier compression skill, the one question + the six deliverables
│   └── language-profiles/             ← cognitive-mode profiles for Julia / Python / C / Rust / TypeScript
│       ├── SELECTION_GUIDE.md         ← decision tree: which language activates which reasoning mode
│       ├── julia.md                   ← comprehension-first — best for math derivation
│       ├── python.md                  ← procedure-first — best for decision procedures
│       ├── c.md                       ← structure-first — best for memory/hardware contracts
│       ├── rust.md                    ← boundary-first — best for ownership/safety invariants
│       └── typescript.md              ← inspection-first — best for data labeling tasks
├── problem/
│   ├── 00-initial-prior-cast.md       ← the original cast + problem statement (potential-primacy attack angle)
│   └── 01-follow-up-cast.md           ← the refined follow-up that produced the closed 5D system
├── proof-chain/
│   ├── q1-q2-preserved-state.md       ← foundational state: corrected invariant geometry + 10 hyperbolic equilibria
│   ├── q3-collision-behavior/         ← binary vs triple collision analysis + regularization verdict
│   ├── q4-symbolic-dynamics/          ← projected shape paths in B = S² \ Δ as groupoid/conjugacy classes
│   ├── q5-realized-coding/            ← endpoint sign-type filter: only (+→−) can be genuinely off P_0
│   ├── q6-first-connection/           ← the one actual off-P_0 heteroclinic via invariant fixed-shape line
│   ├── q7-nonconstant-connection/     ← first heteroclinic with nonconstant projected path (still contractible)
│   ├── q8-nontrivial-projected-class/ ← section-to-section orbit in P_− winding a puncture (first nontrivial class)
│   ├── q9-globalize-nontrivial-class/ ← first asymptotic globalization compatible with Q8
│   ├── q10-annulus-splicing-lemma/    ← geometric annulus access proved; incoming-hit compressed out as new frontier
│   └── q11-first-arrival-map/         ← ACTIVE FRONTIER: incoming-hit lemma on the validated Q8 entrance window
```

Each step folder under `proof-chain/` contains three files:

- `prompt.md` — the research question sent to GPT 5.4 Pro, with hard constraints and required deliverables
- `prior-cast.py` — the Python-pseudocode cast that shapes the model's reasoning for this step
- `result.md` — the preserved state from the model's answer, audited and canonicalized

Q11 has no `result.md` because that's where the live frontier currently sits.

---

## The method in one paragraph

**Prior casting** is injecting a small block of Python pseudocode (3–5 classes) into a prompt to reshape the model's default behavior. Not prompt injection, not jailbreaking — structural prior reweighting. Models trained on billions of lines of code internalized class definitions, method signatures, `FORBIDDEN` lists, and nested enums as deep structural landmarks. A sentence saying "don't hand-wave" competes with RLHF reward for helpfulness. A class called `ReformulationMustCompute` with a `FORBIDDEN_MOVES` list and a `DerivationGate` inner class creates a waypoint the model's attention anchors to. The language of the cast matters: Julia activates comprehension-first reasoning for math derivation, Python activates procedure-first for decision procedures, C activates structure-first for memory layout. See `methodology/prior-casting.md` for the full theory and the 4-way A/B evidence that validated it.

**Frontier compression** is the discipline of collapsing a huge open problem into the smallest live lemma or counterexample gap still controlling the program. One question: *what is the first genuinely unresolved implication or the smallest obstruction template now controlling the whole line?* Six deliverables per pass: dead routes, live objects, first failing implication, minimal obstruction template, verification harness, strongest honest theorem. Every step in this repo passes through a frontier compression before the next prior cast is written. See `methodology/frontier-compression.md`.

Together they form the Frontier Protocol: warm up the model on the problem structure, then apply the cast + frontier-compressed question to an upgraded model for the solve attempt. Prior casting alone is disciplined but blind on frontier problems; frontier compression alone is insightful but sloppy. Both together: knows the territory and won't take shortcuts through it.

---

## The nine-step proof chain

The target is the **reduced planar equal-mass three-body problem** with zero angular momentum, in its unit-round-sphere normalization. After reduction, the state space is

```
M_5 = T(S² \ Δ) × ℝ_Y
```

where `S² \ Δ` is the shape sphere with three collision punctures, `Y = (log I)' = I'/I` is the dilatational rate, and the dynamics is the closed 5D system

```
D_τ s' + (1/4) Y s' = 4 ∇_{S²} U(s)
Y'                   = (1/4) Y² + (1/2) |s'|² − 2 U(s)
```

with clock `dt = I^(3/4) dτ`.

Q1/Q2 are preserved state — they establish the correct invariant geometry and the stationary skeleton. The nine steps (Q3–Q11) are a single connected proof program building toward the first exact symbolic-dynamics realization theorem on this system.

| Step | Target | Settled result | Status |
|------|--------|----------------|--------|
| **Q1/Q2** | Preserved foundation | Corrected descended quantity `K = (Y² + \|s'\|²)/8 − U(s)`, sign-stratified decomposition `M_5 = P_− ⊔ P_0 ⊔ P_+`. Exactly 10 hyperbolic equilibria: 2 Lagrange `L^±` and 3 Euler `E_i`, each at `Y_* = ±√(8 U(s_*))`. | ✅ settled |
| **Q3** | Collision behavior | Local puncture asymptotics `U(ρ,φ) = √2/ρ + O(1)`. Binary collision **not** regularized by the clock. Triple collapse only **partially** regularized: occurs at finite physical time but only at `τ → +∞`, with forced exponential decay `I(τ) ≤ C e^(−2√3 τ)`. No collision manifold inside `M_5`. | ✅ settled |
| **Q4** | Symbolic dynamics object | Honest coding object lives on **projected shape paths** in `B = S² \ Δ`. Open projected segments → groupoid classes. Closed projected loops → conjugacy classes in `F_2 = π_1(B)`. No realized symbolic-dynamics theorem yet — just the correct object. | ✅ settled |
| **Q5** | Realized coding filter | Endpoint sign-type filter on `(Y_+, Y_−)` heteroclinics. Only the `(+ → −)` sign type can be genuinely off `P_0`. The only codimension-zero off-`P_0` family is `𝓛^↑ → 𝓛^↓` (Lagrange high to Lagrange low). | ✅ settled |
| **Q6** | First actual connection | Exactly one actual off-`P_0` heteroclinic `(L^+, 0, +2√6) → (L^+, 0, −2√6)` via the invariant fixed-shape line. Projected shape path is **constant** → realizes only the trivial projected class. | ✅ settled |
| **Q7** | First nonconstant connection | First heteroclinic with **nonconstant** projected path: `(L^+, 0, +2√6) → (E_3, 0, +√(20√2))`. But the completed projected path lies in a contractible collision-free isosceles arc → realized class in `B` is still topologically simple. | ✅ settled |
| **Q8** | First nontrivial projected class | Exact section-to-section orbit segment in `P_−` whose projected path stays in a **puncture annulus** and winds once around a chosen binary puncture → realizes a genuinely nontrivial groupoid class in `B`. One validated entrance state `x_in^ε = (ε, 0, 0, c ε^(−3/2), 0)` with `c = 2^(5/4)`. | ✅ settled |
| **Q9** | First asymptotic globalization | First asymptotic globalization compatible with Q8. The live target compresses to an annulus-splicing problem in `P_−` around the same-shape Lagrange pair. | ✅ settled |
| **Q10** | Annulus splicing lemma | Unstable manifold `W^u(p)` already reaches the chosen puncture annulus geometrically in `P_−`. Every currently controlled branch misses the validated Q8 entrance section for structural reasons. **Frontier compresses to the incoming-hit lemma:** `W^u(p) ∩ Σ_in^ε ≠ ∅`. | ✅ settled |
| **Q11** | First-arrival map into validated entrance window | **Live.** Does some genuinely off-`P_0`, non-isosceles branch of `W^u(L^+, 0, +2√6)` hit the validated Q8 entrance window on first arrival at `ρ = ε`? If not, what exact coordinate-level obstruction (`φ`, `ρ'`, `φ'`, or `Y`) controls the miss? | 🔴 **active frontier** |

Each result file is the audited, canonicalized preserved state after Codex audit. Every `Chain:` line at the top names the preserved state the next step depends on. You can read the chain forward or backward — the dependency structure is explicit.

---

## How to read this repo

**If you want the methodology:**
Start with `methodology/prior-casting.md`. Skip to the "Frontier Protocol (Hard Problems)" section. Then read `methodology/frontier-compression.md` end-to-end. Then read `methodology/language-profiles/SELECTION_GUIDE.md` for the decision tree.

**If you want to understand the attack:**
Read `problem/00-initial-prior-cast.md` — the original cast + the potential-primacy attack angle. Then `problem/01-follow-up-cast.md` for the refinement that closed the 5D system. Then walk the proof chain in order: `q1-q2-preserved-state.md` → `q3/result.md` → `q4/result.md` → ... → `q10/result.md` → `q11/prompt.md`.

**If you want to rerun a step:**
Each `prompt.md` file in `proof-chain/q*/` is self-contained — it names its preserved state, its hard constraints, its required deliverables. Paste the `prior-cast.py` block at the top of a fresh GPT 5.4 Pro session, then send the prompt. The `result.md` file shows what the model produced in the original run, after Codex audit. Your result may differ — that's useful data.

**If you want to attack Q11:**
Read `q11-first-arrival-map/prompt.md` and `q11-first-arrival-map/prior-cast.py`. The live target is the incoming-hit lemma. The frontier is compressed enough that a genuinely new attack should fit in one session. If you resolve it or find a coordinate-level obstruction, that's the next preserved result — open a PR or fork the repo.

---

## What this is not

- **Not a peer-reviewed paper.** It's a working research log. Claims are audited but not refereed. The honest-stops are honest — places where the argument explicitly stops short and names what would close it.
- **Not a general-purpose prompting guide.** Prior casting works best on hard, structured problems where RLHF defaults actively fight the task. For casual use, structured prompting is already well-documented by Anthropic and OpenAI.
- **Not a claim that the three-body problem is solved.** The proof chain is incomplete. Q11 is live. Even if Q11 closes, the full symbolic-dynamics realization theorem requires additional steps. What's claimed is that this methodology got further than naive prompting on this specific open problem, in a reproducible way.
- **Not a replacement for mathematical rigor.** Every claim in the proof chain still needs to be checked by someone who actually knows celestial mechanics. The value of the repo is the sequence and the method, not a finished theorem.

---

## Attribution

- Prior casting methodology, frontier compression protocol, three-body attack sequence: Daniel Gillespie, 2026
- Proof derivations: GPT 5.4 Pro, audited by Codex xhigh and Claude Opus 4.6, shaped by the prior casts in this repo
- License: free to use, fork, adapt, and rerun. Attribution appreciated but not required.

If you find a mistake in any proof step, or you have a shorter frontier compression, or Q11 cracks — the repo is alive.

---

## Contact

Questions, collaborations, or "you're wrong about X in Q7" welcome via GitHub issues. The repo lives on the desktop at `three-body-prior-casting/`. Public push pending.

*Last updated: 2026-04-15. Eight of nine steps settled (Q3–Q10). One step live (Q11). Q1/Q2 is preserved foundation, not part of the nine-step count.*
