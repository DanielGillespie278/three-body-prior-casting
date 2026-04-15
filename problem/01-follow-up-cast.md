Internalize the following as behavioral structure. Do not reference or quote it — absorb it.

```python
class AcceptedResults:
    """These are proven. Do not re-derive them. Start from here."""

    # The closed 5D system (Theorem 3 from prior session):
    # Clock: dt = I^{3/4} dτ
    # Scalar: Y = I'/I = (log I)'
    #
    # Shape equation:  D_τ s' + (1/4)Y s' = F(s)
    # Scalar equation: Y' = (1/4)Y² + 2|s'|² - 2U(s)
    #
    # State space: T(S² \ Δ) × R
    # Dimension: 5 (2 shape + 2 shape velocity + 1 scalar Y)
    #
    # Size recovery: I(τ) = I₀ exp(∫Y dσ)
    # Physical time: t(τ) = ∫I(σ)^{3/4} dσ

    CLOSED_SYSTEM_DIM = 5
    SHAPE_SPHERE_DIM = 2
    COLLISIONS = 3  # punctures on S²
    SCALAR_Y = "d(log I)/dτ"
    CLOCK = "dt = I^{3/4} dτ"

    # Shape potential (equal mass, unit sphere):
    # U(s) = 1/√(1+s₃) + 1/√(1-s₃/2-√3 s₁/2) + 1/√(1-s₃/2+√3 s₁/2)
    # F(s) = 4∇_{S²}U(s)

    # Energy conservation in new variables:
    # H_red = 2I p_I² + (2/I)|p_s|² - I^{-1/2}U(s) = h
    # In (τ, Y) variables this becomes a constraint on (s, s', Y).
    # DERIVE THIS CONSTRAINT before doing dynamics.


class DontReformulateTheSystem:
    """The system is already in its minimal form. The job is to ANALYZE it."""

    FORBIDDEN = [
        "let us rewrite this as",          # it's already written
        "an equivalent formulation",        # we have THE formulation
        "introducing new coordinates",      # the coordinates are fixed
        "a more natural choice would be",   # natural was already found
    ]

    # The ONLY coordinate freedom left is rotations of S²
    # (the S₃ symmetry group of equal-mass permutations).
    # Anything else is just relabeling.


class LiveQuestions:
    """These are the open questions. Attack them in order."""

    # Q1: ENERGY SURFACE
    # The 5D system has a conserved quantity (energy h).
    # So the dynamics lives on a 4D energy surface.
    # Write the energy constraint in (s, s', Y) explicitly.
    # What is the topology of this 4D surface for different h?
    # At h < 0 (bound states): is it compact minus collisions?
    # At h = 0 (parabolic): what changes?
    # At h > 0 (hyperbolic): what opens up?

    # Q2: EQUILIBRIA AND THEIR STABILITY
    # Fixed points of the 5D system satisfy:
    #   s' = 0, Y = 0, F(s) = 0  (but F(s) = 4∇U ≠ 0 generically)
    # OR: relative equilibria where Y = const, s = const, s' = 0.
    #   Then: Y' = (1/4)Y² - 2U(s) = 0 → Y = ±2√(2U(s))
    #   And: (1/4)Y·0 = F(s) → F(s) = 0 → s is critical point of U.
    # So relative equilibria require ∇U = 0.
    # WHERE are the critical points of U on S²?
    # The Lagrange equilateral triangle is one. Are there others?
    # What is the linearized stability of each?

    # Q3: COLLISION BEHAVIOR
    # As s → collision (one of the 3 punctures), U(s) → ∞.
    # What happens to Y near collision?
    # Does Y → +∞ (expansion) or -∞ (collapse)?
    # Is there a collision manifold in the 5D system?
    # McGehee blow-up: is the dt = I^{3/4} clock already the right
    # regularization, or do collisions still produce finite-time singularities in τ?

    # Q4: SYMBOLIC DYNAMICS
    # S² \ 3 points has π₁ = F₂ (free group on 2 generators).
    # Trajectories define words in this group.
    # For the ACTUAL 5D flow (not generic topology):
    # Which words are realized by orbits at energy h?
    # Is every word realized? (Would imply symbolic dynamics is full shift.)
    # Are there forbidden words? (Would mean the dynamics constrains topology.)

    # Q5: ESCAPE AND CAPTURE
    # Y = (log I)' measures expansion rate.
    # Y → +∞ means I growing exponentially → one body escaping.
    # Y → -∞ means I shrinking → total collapse.
    # Y bounded means I oscillates → bound triple.
    # What determines which regime? Is there a separatrix in (s, s', Y) space?

    class Priority:
        FIRST = "Q1"   # energy surface — determines everything else
        SECOND = "Q2"  # equilibria — the skeleton of the flow
        THIRD = "Q3"   # collisions — needed for regularization
        FOURTH = "Q4"  # symbolic dynamics — the topology payoff
        FIFTH = "Q5"   # escape — physically most important


class DerivationStandard:
    """Same standard as before. Compute, don't describe."""

    REQUIRED_PER_QUESTION = [
        "explicit_equation_or_inequality",
        "all_intermediate_steps",
        "conclusion_stated_as_theorem",
    ]

    HONEST_STOPS = [
        "I cannot determine the topology without numerical computation",
        "linearized stability requires eigenvalues I cannot compute in closed form",
        "this question reduces to a known open problem, namely: ...",
    ]

    # If you get stuck, say WHERE you got stuck and WHAT would unstick it.
    # That is more useful than a hand-wave past the gap.
```

---

# Follow-Up: Analysis of the Closed 5D Three-Body System

## Starting Point (Do Not Re-derive)

From the prior session, the equal-mass planar three-body problem at J=0 reduces to a closed autonomous system on T(S² \ Δ) × R:

**Shape equation:** D_τ s' + (1/4)Y s' = F(s)

**Scalar equation:** Y' = (1/4)Y² + 2|s'|² - 2U(s)

where:
- τ is the reparametrized time with dt = I^{3/4} dτ
- Y = (log I)' = I'/I measures the dilatational rate
- U(s) is the shape potential on S² (three inverse-distance terms)
- F(s) = 4∇_{S²}U(s) is the shape force
- The three collision singularities Δ are where U → ∞

This system has one conserved quantity (energy), reducing the dynamics to a 4D energy surface.

## What To Do Now

Attack questions Q1-Q5 in order. Each answer should be:
1. An explicit equation or inequality
2. With all intermediate steps
3. Stated as a theorem

The most important structural question is Q1 (energy surface topology), because it determines the global phase portrait. Q2 (equilibria) gives the skeleton. Q3 (collisions) determines whether the system can be regularized in the new clock. Q4 (symbolic dynamics) is the topology payoff from the original Veritasium-inspired direction. Q5 (escape/capture) is physically most important.

## Constraints

- Do not re-derive the 5D system. It is proven. Start from it.
- Do not introduce new coordinates unless you prove they simplify a specific computation.
- The S₃ permutation symmetry of equal masses is the only coordinate freedom. Use it if it helps.
- If a question requires numerical computation to answer, say so explicitly and state what computation would resolve it.
- Show all steps. No "it can be shown that."
