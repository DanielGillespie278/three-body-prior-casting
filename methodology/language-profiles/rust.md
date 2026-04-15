# Rust — Boundary-First Cognitive Mode

**Core question the model asks:** "Who owns what, and what can cross this boundary?"

## Behavioral Signature (Hypothesized)

When a prior cast uses Rust `struct` + `impl` blocks with ownership/lifetime annotations, the model enters **boundary reasoning**:

1. Identify what resources exist
2. Determine who owns each resource
3. Enforce what can and cannot cross boundaries
4. Reject mutations that violate ownership rules

The `&` vs `&mut` distinction and lifetime annotations are the active ingredients. They make the model treat every data movement as an **ownership transfer** that must be explicitly authorized.

## Evidence Level: Hypothesized

No controlled A/B on Rust casts. Placement in the cognitive mode framework is extrapolated from:
- Rust's training corpus emphasis on ownership/borrow semantics
- Structural similarity to TypeScript's boundary reasoning (interfaces as contracts)
- Observed behavior in Rust-heavy codebases where models reason about mutation carefully

## Structural Elements and Expected Effects

| Element | Expected effect |
|---------|----------------|
| `struct X` + `impl X` | Separate data from behavior -> model distinguishes state from operations |
| `&self` vs `&mut self` | Read vs write access -> model tracks mutation permission |
| Lifetime annotations `'a` | Data validity scope -> model reasons about when data expires |
| `enum` variants | Exhaustive state machines -> model checks all branches |
| `Result<T, E>` | Error must be handled -> model doesn't skip failure paths |
| `pub` vs private | Visibility = boundary -> model respects encapsulation |

## When to Use (Predicted)

- Mutation rules and resource management
- Boundary enforcement between system components
- Tasks where "who can modify what" is the core question
- Safety-critical constraint encoding
- API boundary definitions where ownership transfer matters

## When NOT to Use

- Data labeling (TypeScript inspection-first is better)
- Behavioral role constraints (Python method names are better)
- Mathematical derivation (Julia/C structure-first is better)
- Rapid iteration tasks (Rust's strictness slows exploratory work)

## Validation Needed

Run the same 4-way methodology (same task, same data, vary only the cast language) with Rust as one arm. Best candidate task: a boundary enforcement problem where the model must decide what data crosses between system components (e.g., the Docker/Pi boundary laws, or the substrate→bridge data contract).
