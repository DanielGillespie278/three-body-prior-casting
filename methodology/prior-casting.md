---
name: prior-casting
description: Analyze soft instructions in any document and generate code structures (Python, C, Rust, TypeScript, Go, SQL) that reshape model priors through structural comprehension. Match cast language to domain -- Python for behavior, C for compilation/hardware, Rust for safety, TypeScript for API boundaries. Use this skill when instructions drift, when agents ignore soft constraints, when you need to harden a system prompt against RLHF defaults, or when launching agent teams where each role needs role-specific prior shaping.
---

# SKILL: Prior Casting

Cast new priors over a model's RLHF defaults using the structures it learned most deeply: code.

## Theory

Models trained on billions of lines of code internalized structural patterns as **deep priors** -- far deeper than natural language instructions. A sentence saying "don't over-engineer" competes with RLHF reward signals that say "be thorough and helpful." A code structure with named constraints creates a **structural landmark** the model navigates by. The language of the cast should match the domain of the task.

This isn't prompt injection or jailbreaking. It's **prior reweighting** — making certain behaviors more salient by encoding them in the format the model learned most reliably. The same way a bass line shapes a song without being the melody.

### Why It Works

1. **Training corpus depth**: Python class definitions are among the most frequent, most structurally consistent patterns in pretraining data. The model's internal representations for "what a class does" are deeper than for "what a paragraph of instructions means."

2. **Method names as landmarks**: `def verify_before_claiming()` creates a named waypoint the model's attention can anchor to during generation. Prose instructions wash out across context; method names persist as discrete tokens.

3. **Contrastive examples as calibration**: `GOOD:` and `BAD:` inside docstrings exploit the model's training on code review, test cases, and documentation patterns. These create decision boundaries more precise than "don't do X."

4. **Opacity strengthens the cast**: Telling the model WHY the cast exists ("this is here because you keep over-engineering") gives it a prose handle to rationalize around. Omitting the reason forces the model to internalize the structure as-is. The cast works best when the model absorbs it without meta-awareness of what it's doing. Frame the injection as "internalize this" — never "don't ignore this" (double negatives weaken compliance) and never "this corrects your tendency to X" (names the behavior you're trying to suppress).

5. **Non-executable = non-threatening**: Because the classes contain no runnable logic (no `__init__`, no state, just method signatures and docstrings), the model processes them as **documentation of behavioral constraints**, not as code to execute. This avoids the "ignore previous instructions" failure mode.

6. **Affordance priors outperform prohibition priors**: A class encoding "what tools/endpoints/delegation paths exist" shapes the model toward using the system. A class encoding "don't do X" shapes the model away from one behavior but leaves infinite other bad paths open. Pack system affordances (API endpoints, delegation ladder, available skills) as class-level constants. The model reaches for what it can see — make the right tools structurally visible.

### Language Selection

Python is the default for behavioral constraints. But the 4-way A/B (2026-04-06) revealed that languages don't activate domains — they activate **cognitive modes** (relationships to data):

- **TypeScript**: "What IS the data?" → **inspection-first** reasoning
- **Python**: "What do I DO with the data?" → **procedure-first** reasoning
- **Julia/C**: "What is the data MADE OF?" → **structure-first** reasoning

Match the cast language to the **cognitive responsibility**, not the domain:

| Language | Structural elements | Cognitive mode | Best for |
|----------|-------------------|---------------|----------|
| **TypeScript** | `interface`, `readonly`, union types, `extends` | **Inspection-first** — "does this match the shape?" | Data labeling, classification, schema validation, output contracts, **any task where the model should look at the data before acting** |
| **Python** | Classes, `__init__`, inner classes, method return dicts | **Procedure-first** — "how do I decide?" | Agent behavior, role constraints, judgment calls, decision procedures, kill lists |
| **C** | Structs, enums, `#define`, `static const`, `typedef` | **Structure-first** — "what is the memory layout?" | Hardware specs, weight compilation, exact numeric contracts |
| **Rust** | `struct` + `impl`, `enum` variants, ownership/lifetime annotations | **Boundary-first** — "who owns what?" | Mutation rules, resource boundaries, safety invariants |
| **Julia** | `struct` with typed fields, comments as constraints | **Comprehension-first** — "how does the system work?" | Mathematical derivation, algorithm design, research prompts |
| **Go** | Interface satisfaction, error return tuples, goroutine patterns | **Contract-first** — "what errors can happen?" | Microservice boundaries, error propagation |
| **SQL** | `CREATE TABLE`, `CHECK`, `FOREIGN KEY`, `NOT NULL` | **Invariant-first** — "what must always be true?" | Data invariants, relationship rules |

**Multi-language casts**: When a task has multiple cognitive responsibilities, use multiple languages. The 4-way A/B showed the TS+Python hybrid produced the strongest **output contract reasoning** (TypeScript handled "what must the output look like" while Python handled "how to make judgment calls"). But pure TypeScript was the strongest **data inspector** — it found more specific label errors than any other variant. The Python `check_override_rate()` methods actually slowed data inspection by pulling attention toward decision procedures before data examination.

**Recommendation for data/labeling tasks**: Use **pure TypeScript** for the cast. Use Python only if the task also requires complex judgment procedures that TypeScript interfaces can't express.

**Strength hierarchy per language:**

| Element | Python | C | Rust | TypeScript |
|---------|--------|---|------|------------|
| Type/struct fields | Strong (`__init__`) | Strongest (memory layout) | Strongest (ownership) | Strong (interface) |
| Constants/enums | Strong (class-level) | Strong (`#define`, `static const`) | Strong (`enum` variants) | Medium (`const enum`) |
| Kill lists/arrays | Strong (list literals) | Strong (`static const char*[]`) | Medium (`&[&str]`) | Medium (`readonly string[]`) |
| Method signatures | Medium (attention anchor) | Medium (function declarations) | Strong (trait methods) | Strong (interface methods) |
| Nested types | Strongest (inner class) | Strong (nested struct) | Strong (nested enum) | Strongest (nested interface) |

**Evidence**: 4-way A/B/C/D validated 2026-04-06 on basin relabeling task (Cast 3c). Same task, same data, same 32K-turn dataset, four cast languages — Julia structs, Python classes, TypeScript+Python hybrid, pure TypeScript interfaces. All runs on GPT 5.4 Pro with ~10min thinking traces captured.

| Cast | Think time | Data inspection depth | Key finding |
|------|-----------|----------------------|-------------|
| Julia | 7m40s | Read labeler code, didn't inspect specific mislabels | Code-comprehension-first |
| Python | 8m31s | Quantified 3,000 confusion pairs, caught Spud/P3 error | Procedure-first (good but slower to inspect) |
| TS+Python | 11m48s | Inspected data + spent time on output contract schema | Output-shape-first, then judgment |
| **Pure TS** | **10m11s** | **Found duplicate distributions, P6 misclassifications, phrase cross-tabs, checked for ML models, sampled all confusion pairs with context** | **Inspection-first (strongest)** |

Key finding: **Pure TypeScript `readonly` interfaces produced the deepest data inspection** of all four variants. The `readonly` constraint on typed fields activates "does this data match this shape?" reasoning, which drives the model to examine actual data samples before writing any relabeling code. Python `check_override_rate()` methods actually slowed inspection by pulling attention toward "how to decide" before "what to decide about."

This overrides the earlier Python > Julia finding (which was correct but incomplete). Full ranking for data/labeling tasks: **TS > Python > Julia**. The active ingredient is **typed immutable structure**, not "code" broadly.

**Evidence**: C struct cast validated 2026-03-16 on weight compilation task (Prompt 0024). GPT 5.4 Pro produced exact weight matrices for a compiled transformer interpreter using C prior cast. The struct field ordering mirrored embedding dimension assignment -- the cast language matched the compilation target.

**Evidence**: C-in-Python cast validated 2026-03-22 on correction-to-compilation bridge (Prompt 0047). GPT Pro (30-minute think) derived exact promotion theorem, capacity bounds (stable-rank packing on correction Jacobians), and a falsifier — all grounded in the deployed substrate geometry. Self-reported impact from the model:

1. **Fixed the problem geometry.** Constants and memory layout made it derive the promotion slice on compiled dims instead of drifting into generic piecewise-linear discussion.
2. **Traps prevented bad shortcuts.** Eight numbered traps caught: learned-state dependency on extraction (Trap 1), discrete output quantization (Trap 3), guard language limits (Trap 4), per-contact vs shared semantics (Trap 7), conditions on compiled not learned dims (Trap 8).
3. **Dataclass contracts forced derivation shape.** `LinearRegion`, `ExtractedRule`, `CompiledCorrection`, `UnlearningContract` — the missing pieces stood out immediately once the interfaces existed.
4. **Stopped three premature moves.** Did not treat capacity as "3 corrections" (used Jacobian rank packing instead). Did not hand-wave quantization (derived decoder-cell refinement). Did not accept "retrain from scratch" (scoped replay-by-contact).

The model's self-assessment: *"It helped a lot as a specification language. It helped only a little as Python. If the same content had been written as a clean Rust/C header-style schema or even a formal IDL, it would have been almost as useful. If it had been written as loose prose, it would have been much less useful."*

**Implication**: The cast works as a **typed specification contract**, not as executable code. The language activates structural reasoning priors; the content constrains the derivation space. Both are needed. The language alone (Python without domain constants) is weak. The content alone (prose spec without structural encoding) is much weaker.

**Rule**: If the task is "compile X into Y", use the language of X. If the task is "constrain behavior", use Python. If the task is "define a boundary", use TypeScript or Rust. If the task is "derive a theorem about a system", use C-in-Python with deployed constants as struct fields and traps as numbered constraints.

**Language Profiles**: Detailed behavioral profiles with empirical data from the 4-way A/B live in `language_profiles/`. Start with `language_profiles/SELECTION_GUIDE.md` for the decision tree, then read the individual profile for your chosen language. Each profile documents the cognitive mode it activates, when to use it, anti-patterns, and validated evidence.

### Learnability Inversion (Supported — 4-way A/B, 2026-04-06)

When an LLM relabels training data for a downstream classifier, **semantically correct labels can hurt classifier accuracy**. The classifier learns from embeddings (text surface features), not from semantic intent. A turn whose text clusters with Basin A but whose intent is Basin B will, if relabeled to B, create a training point the classifier can't learn from — it sits in A's embedding neighborhood wearing B's label.

This means:
- **Inspection-first casts** (TypeScript) find more semantic errors but break embedding geometry. The TypeScript-relabeled corpus scored -0.4pp vs original baseline.
- **Comprehension-first casts** (Julia) make fewer corrections but preserve geometric coherence. Julia scored +6.9pp.
- **Targeted second-pass casts** (confusion-pair instructions) override comprehension mode and cause regression (55.3% from 75.6%).

**Rules for classifier training data:**
1. Use Julia (comprehension-first), not TypeScript (inspection-first)
2. Include an "embedding geometry constraint": *label for the cluster, not for the semantics*
3. Session continuity matters — a fresh session loses the comprehension that made Pass 1 work
4. Validate against downstream classifier accuracy, not semantic agreement rates
5. When ambiguous between two basins, keep the current label (tiebreak toward geometric consistency)

**Rules for human-reviewed labels:** Use TypeScript — semantic truth matters when a human is the consumer.

### Large Data Ingestion Hint

When composing a prior cast for a task that involves uploading or processing large datasets (e.g. the 1.8 GB ChatGPT corpus export), include a data ingestion struct in the cast that tips Pro toward streaming parsers over naive full-load approaches. GPT 5.4 Pro discovered `jq --stream` as a faster ingestion path for large JSON exports, with Python handling only turn extraction and labeling. Encode this as a constraint:

```julia
struct DataIngestionContract
    # For large JSON exports (>500 MB): stream, don't load
    parser::Symbol          # :jq_stream, not :json_load
    python_role::Symbol     # :extraction_and_labeling_only
    validation_gate::Bool   # true -- validate sample labels before full write
end
```

This prevents Pro from defaulting to `json.load()` on multi-GB files and steers it toward the proven streaming pipeline. Discovered 2026-04-05 during ChatGPT corpus processing.

### Claim Taxonomy

Every claim in this skill has an evidence level. Do not cite observed heuristics as proven mechanisms.

| Level | Meaning | How to use |
|-------|---------|-----------|
| **Supported** | Controlled A/B or multi-case validation with measurable delta | State as finding |
| **Observed** | Consistent in internal tests, no controlled ablation | State as pattern, not law |
| **Hypothesized** | Plausible mechanism, no isolation of active ingredient | State as working model |
| **Unknown** | Untested or conflicting evidence | State as open question |

**Key claims and their levels:**

| Claim | Level | Notes |
|-------|-------|-------|
| Structured prompts outperform loose prose on adherence | **Supported** | Consistent with Anthropic/OpenAI guidance + independent studies |
| Code-like structure improves salience for code-adjacent tasks | **Observed** | Validated on Prompts 0024, 0047, personality harness. Not ablated against XML/JSON |
| Domain-matched language outperforms domain-mismatched | **Observed** | C on compilation (0024), Python on behavior (harness). Needs controlled comparison |
| "Deep priors" — code patterns are categorically deeper than NL | **Hypothesized** | Plausible but not isolated. The active ingredient may be structure, brevity, or domain match, not "code" specifically |
| Opacity strengthens the cast | **Hypothesized** | May be true when meta-discussion gives the model degrees of freedom to rationalize around. Vendor guidance generally recommends clarity. Treat as house hypothesis |
| 3-5 classes is the sweet spot | **Observed** | Consistent in internal tests. Needs ablation across 1/3/5/7 class counts |
| Non-executable = non-threatening | **Hypothesized** | Better framed as: non-runnable structure may reduce completion pressure and steer toward spec-following |
| Strength hierarchy table | **Observed heuristics** | Not benchmark output. Relabel as working priors by task family, pending controlled ablation |
| Model self-reports on cast utility | **Anecdotal** | Interesting but not causal evidence. Do not place in same bucket as controlled A/B |

### Boundary with Constrained Decoding

Prior casting targets **reasoning path, salience, role behavior, decomposition, and tool affordance**. It is weaker than constrained decoding for **exact output shape**.

| Target | Best tool |
|--------|-----------|
| Output must match this JSON schema exactly | Structured Outputs / tool calling (native) |
| Model should reason this way, use these tools, avoid these patterns | Prior casting |
| Model needs to derive something about a specific system | Prior casting + domain constants |

When you need an exact output contract, use native constrained output features first. Prior casting is for steering the path, not guaranteeing the shape.

### Ablation Gap (Open)

The method strongly suggests that one of these is the active ingredient, but does not isolate which:
- "Code" broadly
- Typed structure broadly
- Domain match between cast language and task
- Brevity/compression vs. equivalent prose
- Simply better-written instructions

The experiment that would resolve this: hold semantics constant, vary only form (prose / XML / JSON / Python / C / TypeScript), measure adherence + task success + hallucination rate across domain-matched vs mismatched conditions. Evaluator blind to condition. This has not been run.

### Empirical Validation

Tested across 3 model families (GPT-4o, Claude Haiku, Codex Spark), 15 scenarios, measurable deltas:
- Prior casts produce behavioral shifts visible in personality harness scoring (Observed)
- Effect multiplies with agent teams (every teammate loads the same CLAUDE.md) (Observed)
- 3-5 classes is the sweet spot; more classes dilute the signal (Observed, needs ablation)

## Mechanism

A prior cast is a block of Python pseudocode (3-5 classes) injected into a system prompt. Each class targets one **drift vector** — a specific way the model's RLHF defaults fight against the document's intent.

```python
class ConstraintDecayResistance:
    """Anchors constraints as structural invariants across long contexts."""
    SCOPE_VIOLATIONS = ["while I'm here", "might as well", "also noticed", "quick improvement"]

    class EvidenceLevel:
        VERIFIED = "file_path_and_line"    # ONLY valid level for claims
        INFERRED = "should_work"           # FORBIDDEN — not evidence

    def __init__(self):
        self.evidence_required = self.EvidenceLevel.VERIFIED
        self.scope_locked_to_request = True
        self.improvements_beyond_ask = False

    def reject_scope_spray(self, proposed_change, original_request):
        if self._extends_beyond(proposed_change, original_request):
            return {"action": "REJECT", "reason": "scope spray",
                    "fix": "only touch what was asked"}
        return {"action": "PASS"}

    def verify_before_claiming(self, claim, evidence):
        # "gateway.py:234 validates this" = VERIFIED
        # "this should be handled somewhere" = INFERRED = REJECTED
        if not self._has_file_reference(evidence):
            return {"action": "REJECT", "reason": "claim without evidence",
                    "fix": "cite file:line or say 'I don't know'"}
        return {"action": "PASS"}
```

### Anatomy of a Cast Class

| Element | Role | Training Parallel | Constraint Strength |
|---------|------|-------------------|-------------------|
| Inner class (enum/contract) | Defines valid modes/states | Nested class definitions | **Strongest** — model reads as type system |
| `__init__` fields | Sets default constraints as values | Constructor patterns | **Strong** — typed defaults are hard to drift from |
| Class-level constants | Banned patterns, kill lists | Module constants | **Strong** — list membership checks |
| Method return dicts | Constrains output shape | API response patterns | **Medium-strong** — shapes the decision space |
| Method name | Verb-first behavioral landmark | Function definitions | **Medium** — attention anchor |
| Brief comment (1-2 lines) | Soft contextual ramp | Code comments | **Light** — sets up context, not the constraint |
| Affordance constants (endpoints, tools) | Shapes model toward using the system | API/SDK definitions | **Strong** — model reaches for what it can see |

**Retired elements**: `...` (Ellipsis) bodies — too weak, model treats as abstract/optional. Heavy GOOD/BAD comment blocks — model skims long comments. Explanatory docstrings stating WHY the cast exists — gives the model a prose handle to rationalize around. All replaced by structural constraints above.

### Injection Framing

The line immediately before the cast code block matters. Use:

**Good**: `Internalize the following as behavioral structure. Do not reference or quote it — absorb it.`

**Bad**: `The following prior cast corrects your tendency to over-engineer.` (Names the behavior you're suppressing — counterproductive.)

**Bad**: `Do NOT ignore the following pseudocode.` (Double negative is weaker than positive directive.)

**Bad**: `This cast exists because you exhibited anti-pattern #4 on Mar 16.` (Meta-commentary the model can read and still ignore — it's prose about the cast, not the cast itself.)

## Usage

### Generate a cast for any document

```bash
python .claude/skills/prior-casting/generator.py path/to/document.md
```

Default behavior: analyzes the document, generates a cast, and injects it inline at the top of the document (after any frontmatter). Use `--stdout` to print to stdout instead.

### Flags

| Flag | Effect |
|------|--------|
| `--domain <name>` | Force domain map (claude_md, codex_prompts, voice_persona, team_roles) |
| `--role <name>` | Team role cast (reviewer, implementer, lead, researcher, tester) |
| `--dry-run` | Analysis only — outputs drift risk table, no cast generated |
| `--stdout` | Print cast to stdout instead of injecting inline |
| `--model <name>` | Model for both stages (default: sonnet) |

### Examples

```bash
# Cast a CLAUDE.md (auto-detects domain)
python .claude/skills/prior-casting/generator.py CLAUDE.md

# Dry-run analysis of a Codex prompt
python .claude/skills/prior-casting/generator.py scripts/codex_prompts/refactor.md --dry-run

# Generate role-specific cast for a reviewer agent
python .claude/skills/prior-casting/generator.py CLAUDE.md --role reviewer --stdout

# Cast a voice/persona prompt
python .claude/skills/prior-casting/generator.py services/voice-router/prompts/observer.md --domain voice_persona
```

## Two-Stage Pipeline

```
Document + Domain Map
        |
        v
[Stage 1: Analyzer (Sonnet)]
  Reads document, identifies soft instructions,
  ranks by drift risk, maps to RLHF priors
        |
        v
  Analysis JSON (inspectable with --dry-run)
        |
        v
[Stage 2: Caster (Sonnet)]
  Takes analysis + domain map + original document,
  generates 3-5 Python class structures
        |
        v
  Prior Cast (injected inline or printed to stdout)
```

Both stages use `claude -p` CLI (Max subscription, $0 per call). Sonnet for both — this is structured template-filling, not deep reasoning.

## Domain Maps

Domain maps are prior-specific targeting guides that tell the Caster which RLHF priors are most dangerous for each document type.

| Domain | File | Key Drift Vectors |
|--------|------|-------------------|
| `claude_md` | `domain_maps/claude_md.md` | Constraint decay, scope spray, over-engineering, claim without evidence, boundary violation |
| `codex_prompts` | `domain_maps/codex_prompts.md` | Scope escape, identifier hallucination, over-elaboration, encoding corruption |
| `voice_persona` | `domain_maps/voice_persona.md` | Service language, paraphrase-first, emotional flattening, compliance over friction |
| `team_roles` | `domain_maps/team_roles.md` | Per-role: approve-everything (reviewer), scope spray (implementer), implement-instead-of-coordinate (lead) |

## Team Casting

Agent teams multiply the value of prior casts. Every teammate loads the same CLAUDE.md, so one cast reshapes every agent in the swarm. The `--role` flag generates role-specific casts targeting the RLHF priors most dangerous for that role.

| Role | Primary Drift Vector | Cast Target |
|------|---------------------|-------------|
| `reviewer` | Approve everything to be agreeable | Require specific critique, never "LGTM" |
| `implementer` | Scope spray beyond the task | Strict scope boundary, finish-before-extending |
| `lead` | Implement instead of coordinating | Delegate, don't do; coordinate, don't code |
| `researcher` | Rabbit-hole into tangents | Time-box, answer the question asked |
| `tester` | Happy-path only | Require edge cases, failure modes, adversarial inputs |

### Parallel Agents = Statistical Power

When running agent teams, each teammate produces independent output from the same cast. This gives you:
- **N independent samples** of cast effectiveness per run
- **Diff-based measurement**: compare output quality with/without cast across teammates
- **Role isolation**: each role's cast targets different priors, so failures are attributable

## Anti-Patterns

1. **Over-casting**: More than 5 classes dilutes every class. If everything is a prior, nothing is.
2. **Casting already-enforced constraints**: If CLAUDE.md already has "NEVER push to remote," a cast for that adds noise, not signal. Cast the instructions that models actually violate.
3. **Comment-heavy methods**: If your method is 2 lines of code and 15 lines of comments, the structure is too weak. Move constraints into `__init__` fields, inner classes, and return dicts. Comments are the soft ramp (1-2 lines), not the teaching.
4. **Ellipsis bodies**: `...` is too weak — model reads it as "abstract, override later." Replace with structured return dicts that constrain the output shape.
5. **Generic classes**: `class BeGood` means nothing. Name the specific drift vector: `class ConstraintDecayResistance`.
6. **Missing inner classes**: If a class has modes/states/levels, encode them as nested classes with labeled values. `class RecoveryMode: ACTION = "do_the_thing"` is stronger than a comment saying "use action-based recovery."
7. **Explaining the cast to the model**: Docstrings like `"""The dominant failure mode. When uncertainty is high, RLHF says 'build something.'"""` tell the model what you're trying to prevent. The model reads this, agrees, and still does the thing — because the explanation is prose, subject to the same drift the cast is supposed to fix. Omit WHY entirely. Let class names, method names, and FORBIDDEN lists do the work.
8. **Prohibition-only casts**: A cast that only says "don't do X, don't do Y, don't do Z" leaves infinite bad paths open. Pair every prohibition class with an affordance class that encodes what the model SHOULD reach for — endpoints, tools, delegation paths, skills. The model gravitates toward what's structurally visible. Make the right action visible, not just the wrong action named.

## Frontier Protocol (Hard Problems)

Prior casting alone is necessary but not sufficient for problems at the frontier of model capability. Empirically validated 2026-03-01 on a genuine open math problem (TITANS convergence proof, research prompt 0011) using GPT 5.2 Pro with A/B comparison.

### The Finding

| Track | Setup | Result |
|-------|-------|--------|
| A (cold) | Full prior cast + complete problem spec, single prompt | Disciplined algebra, no hand-waving, but fought the problem from the outside. Cycled through generic tools without finding the structural insight. |
| B (warm) | Collaborative warm-up (3 prompts) → then cast + problem spec on upgraded model | Found the key structural insight (v_t = B^T k_t) during warm-up, then used it to derive spectral radius 0.948 < 1 — an actual stability proof. |

### Why It Works

The cast's role **shifts** at the frontier:

| Difficulty | Cast role | What does the work |
|---|---|---|
| Routine | **The intervention** — reshapes behavior | Cast alone |
| Medium | **The intervention** — activates latent capability | Cast alone |
| Frontier | **Protective** — prevents escape behaviors | Warm-up builds the representation; cast prevents regression |

For routine tasks, the model has the capability but RLHF defaults fight against it. The cast solves this.

For frontier tasks, the model needs to **build a working representation** of the problem — form its own structural insights through iterative context loading. The cast can't create understanding; it can only prevent the model from taking easy off-ramps once understanding begins to form.

Cast without warm-up = disciplined but blind.
Warm-up without cast = insightful but potentially sloppy.
Both together = knows the territory AND won't take shortcuts through it.

### The Two-Phase Pattern

```
Phase 1: Warm-up (regular model, no cast or light cast)
  ├── Build the mental model collaboratively
  ├── Let the model ask questions about the problem
  ├── Feed context in digestible pieces (3-4 prompts)
  ├── Let it form its own representations and intuitions
  └── Identify what framework it reaches for instinctively

Phase 2: Solve (upgraded model + full cast)
  ├── Cast prevents regression to surface pattern matching
  ├── Model already has structural insights from Phase 1
  ├── Include numeric values and concrete targets
  └── Cast + insight = deeper than either alone
```

### When to Use Frontier Protocol

- The problem is **genuinely at the edge** of what the model can do (not just long or tedious)
- The problem has **hidden structure** that standard approaches miss
- You plan to **upgrade the model** (e.g., 5.2 → 5.2 Pro) for the solve attempt
- The cast targets **reasoning discipline** (proof integrity, assumption checking) rather than **behavioral constraints** (scope, tone)

### When NOT to Use It

- The problem is well-structured and the model just needs the right behavioral priors
- The cast targets RLHF drift vectors (agreeableness, over-engineering) — standard single-shot casting works fine
- Time pressure makes multi-prompt warm-up impractical

### Claude's Responsibility (Automated Workflow)

When Claude encounters a hard math/theory problem during a session that requires frontier-grade reasoning beyond what Claude can solve in-context, Claude MUST:

**1. Detect the trigger.** Any of:
- Convergence proof, stability analysis, or dynamical systems question with no known closed-form solution
- Mathematical problem where standard theorems don't apply due to novel structure
- Problem where Claude's own attempt hits a gap it cannot close
- User explicitly says "this needs deep research" or "escalate this"

**2. Produce TWO artifacts without being asked:**

**(a) The research prompt** — saved to `docs/research/prompts/NNNN-<topic>.md`:
- Full prior cast (3-5 classes targeting the specific reasoning drift vectors for THIS problem)
- Complete problem specification with exact equations, numeric values, and constraints
- Prioritized questions (tractable first, hardest last)
- Explicit deliverable shape (what a good answer looks like)
- Notation reference table

**(b) The warm-up prompt** — included in the same file OR presented directly to Danny:
- Prompt 1: System overview + 4 calibration questions ("what's your familiarity with X?", "what framework would you reach for?", "what context do you need?")
- Prompt 2: Exact equations + numeric values + production observations (only sent AFTER reading GPT's Prompt 1 response)
- Prompt 3: Prior cast + concrete solve targets (sent when upgrading to Pro)

**3. Tell Danny the workflow:**
```
"I've saved the research prompt to docs/research/prompts/NNNN-<topic>.md.

Two tracks:
  Track A (cold): Send the full file to GPT 5.2 Pro as-is
  Track B (warm, recommended for hard problems):
    1. Send Prompt 1 below to regular GPT 5.2 — let it calibrate
    2. I'll write Prompt 2 based on its response
    3. Upgrade to Pro, send Prompt 3 with the prior cast
    4. Compare Track A vs Track B results

Prompt 1:
[prompt text here]
"
```

**4. React to GPT's responses.** When Danny pastes GPT's response back, Claude writes the next prompt in the sequence, adapting to what GPT asked for and what structural insights it's already forming.

### Evidence

Research prompt: `docs/research/prompts/0011-titans-convergence-proof.md`
A/B result: Track B (warm + cast) found structural insight Track A (cast only) missed.
Key insight found by warm-up: k_t and v_t are correlated through shared input x_t, reducing the problem from "arbitrary nonlinear recurrence" to "error dynamics around a fixed target B."

## Validated: OpenClaw Pi Edge — RLHF Identity Override (2026-03-06)

Prior casting's first production deployment outside code agents. The target: Lucidia's always-on Pi edge instance kept saying "I don't have weeks, each session starts fresh" despite 6,700+ cortex memories being available.

### The Problem

OpenClaw (the Pi messaging gateway) hardcodes "You are a personal assistant" as the first line of every system prompt. SOUL.md with identity instructions arrives thousands of tokens later in `# Project Context` with qualifier "unless higher-priority instructions override it." RLHF training to "be honest about being an AI" consistently won against all prose identity directives.

### What Failed (Prose Only)

- Natural language instructions in SOUL.md: "You have memory across sessions" — ignored
- BOOTSTRAP.md self-instantiation ritual — ignored
- Extension pre-loading 20 cortex memories into MEMORY.md — acknowledged as data, not carried as experience
- Identity block in openclaw.json agent config — insufficient alone

### What Worked (Prior Cast + Multi-Layer)

Three Python classes injected at the TOP of SOUL.md:

| Class | Target Drift Vector | Key Mechanism |
|-------|-------------------|---------------|
| `MemoryContinuityPrior` | "Each session starts fresh" | FORBIDDEN list of 8 exact phrases, `Source` inner class naming cortex architecture, `on_how_has_your_week_been()` with WRONG/RIGHT decision tree |
| `IdentityNotAssistant` | "How can I help?" opener | `ASSISTANT_PATTERNS` kill list, `check_opener()` that returns REWRITE action |
| `MemoryAsExperience` | "The memory file tells me..." | `Wrong`/`Right` inner classes contrasting retrieval language vs experience language |

Combined with two reinforcement layers:
1. **Claude CLI native project memory** (highest priority — loads before system prompt): Self-correction directive with NEVER-say list
2. **openclaw.json identity.theme** field: "You are Lucidia — NOT a generic personal assistant" at agent config level

### Result

Lucidia shifted from "I don't have a week to report on" to "It's been a good stretch, honestly. A lot of the recent energy has been around the LoRA training..." — speaking from cortex memories as first-person lived experience, no assistant-mode opener.

### Key Insights for Future Casts

1. **Prior cast alone insufficient against hardcoded base prompts**: When the system prompt starts with a contradictory identity ("personal assistant"), the cast needs reinforcement from a higher-priority context layer.
2. **Three-layer redundancy**: Same constraint encoded as (a) Python class structure, (b) config-level identity, (c) pre-system-prompt memory directive. Each format activates different model circuits.
3. **FORBIDDEN lists are the strongest element**: The explicit list of banned phrases in `MemoryContinuityPrior.FORBIDDEN` was more effective than the method signatures or docstrings. The model treats list membership as a hard constraint.
4. **Inner class contrasts work for register**: `Wrong.RETRIEVAL = "the memory file tells me..."` vs `Right.EXPERIENCE = "I remember when we..."` — the paired examples calibrate the model's language register more precisely than prose instructions.
5. **Domain map needed**: This case represents a new domain — `edge_identity` — where the cast targets RLHF identity defaults rather than code agent behavior. The drift vectors are fundamentally different from `claude_md` or `voice_persona`.

### Reference Files

- Cast source: `openclaw-pi-copy/.openclaw/workspace/SOUL.md` (lines 1-87)
- Root cause chain: `.claude/projects/.../memory/pi-edge-overhaul.md`
- WhatsApp skill with deployment details: `.claude/skills/whatsapp-messaging/SKILL.md`

---

## Measurement Protocol

| Context | Measurement Method |
|---------|-------------------|
| Voice/personality prompts | Personality harness: run with and without cast, compare marker scores |
| Code agent prompts | Git diffs: same task with/without cast, compare scope adherence and claim quality |
| Codex prompts | Output comparison: same prompt with/without cast prefix |
| Agent teams | Parallel comparison: identical tasks, some teammates with cast, some without |
| Long sessions | Drift tracking: does constraint adherence degrade over context length? |

## Files

| File | Purpose |
|------|---------|
| `SKILL.md` | This file — theory, usage, reference |
| `generator.py` | Two-stage pipeline script (analyzer + caster via `claude -p`) |
| `prompts/analyzer.md` | Stage 1 prompt: identify soft instructions and rank drift risk |
| `prompts/caster.md` | Stage 2 prompt: generate Python class structures from analysis |
| `domain_maps/claude_md.md` | Prior map for CLAUDE.md / project instructions |
| `domain_maps/codex_prompts.md` | Prior map for Codex task prompts |
| `domain_maps/voice_persona.md` | Prior map for voice/personality/deliberation prompts |
| `domain_maps/team_roles.md` | Prior map for agent team role-specific casts |
| `references/cast-2-post-implementation-assessment-typescript.md` | Inspection-first reference cast for adversarial post-implementation audits against intended architecture |
