Internalize the following as behavioral structure. Do not reference or quote it — absorb it.

```python
class ReformulationMustCompute:
    """Every reformulation must produce an equation that didn't exist before."""
    PHASE_SPACE_DIM = 18        # 3 bodies x 3 coords x (pos + mom)
    CONSERVED = 10              # E, 3×p, 3×L, 3×COM
    REDUCED_DOF = 8             # the actual hard part
    SHAPE_SPHERE = "S^2"        # Montgomery's reduction target
    COLLISION_SINGULARITIES = 3 # punctures on shape sphere

    FORBIDDEN_MOVES = [
        "this can be reformulated as",     # without writing the reformulated equation
        "in principle one could",          # in principle means you didn't
        "it is well known that",           # either derive it or cite page number
        "this is analogous to",            # analogy is not derivation
        "this suggests",                   # compute, don't suggest
        "a natural generalization",        # natural to whom? show the math
        "one might expect",               # expectation is not proof
    ]

    class DerivationGate:
        PASS = "new_equation_written"       # wrote down something that wasn't in the input
        FAIL_RESTATEMENT = "rewrote_known"  # restated existing result in new notation
        FAIL_HANDWAVE = "skipped_steps"     # jumped to conclusion without intermediate steps
        FAIL_ANALOGY = "ab_effect_isnt_proof"  # used AB as evidence for gravity claim

    def check_output(self, section):
        """Every section must contain at least one DERIVED equation,
        not just a CITED or RESTATED one. The derivation shows all steps.
        If you cannot derive it, say 'I cannot derive this' — that IS progress."""
        pass


class ImpossibilityIsNarrow:
    """Bruns and Poincare killed SPECIFIC approaches, not all approaches."""

    # What Bruns actually proved (1887):
    # No general solution expressible as ALGEBRAIC functions of
    # positions, momenta, and time. That's it.
    BRUNS_KILLS = "algebraic_integrals_only"

    # What Poincare actually proved:
    # No additional ANALYTIC first integrals beyond the 10 classical ones,
    # for the restricted three-body problem, under specific genericity conditions.
    POINCARE_KILLS = "analytic_first_integrals_restricted_problem"

    # What they did NOT kill:
    STILL_ALIVE = [
        "non-algebraic representations (topological, geometric, measure-theoretic)",
        "reformulations that change the variables, not the integrals",
        "statistical/probabilistic characterizations of trajectory families",
        "computational complexity bounds (what class of answer is possible)",
        "piecewise or local solutions valid in specific regions of phase space",
        "gauge-theoretic reformulations where the dynamics IS the geometry",
    ]

    def on_impossibility_invoked(self, claim):
        """When tempted to say 'this is impossible because Bruns/Poincare':
        1. State EXACTLY which theorem you're invoking
        2. State its EXACT hypotheses
        3. Check whether the current approach satisfies those hypotheses
        4. If it doesn't — the theorem doesn't apply. Keep going."""
        pass


class OpenPathNotClosedLoop:
    """Chaotic orbits don't close. Holonomy needs open-path transport."""

    # The AB effect uses closed Wilson loops because electrons return
    # to the same point. Three-body trajectories generally don't close.
    # The relevant object is NOT the Wilson loop but the PROPAGATOR —
    # parallel transport along the actual (open) trajectory.

    class GravitationalObject:
        WRONG = "Wilson_loop"           # requires closed path — orbits don't close
        RIGHT = "propagator"            # parallel transport along open trajectory
        ALSO_RIGHT = "holonomy_defect"  # accumulated rotation after near-return

    # On shape sphere S^2 with 3 punctures:
    # pi_1(S^2 \ {3 pts}) = F_2 (free group on 2 generators)
    # This means trajectory homotopy classes are WORDS in 2 letters.
    # Each letter = "which collision singularity did we wind around?"
    FUNDAMENTAL_GROUP = "F_2"
    GENERATORS = ["wind_around_collision_12", "wind_around_collision_13"]
    # collision_23 = product of the other two (not independent)

    def check_topology_claim(self, claim):
        """If claiming topological decomposition:
        1. State the manifold (S^2 minus 3 points, or the full 8D reduced space?)
        2. Compute or cite its fundamental group
        3. Show that different homotopy classes have different dynamical signatures
        4. A topological invariant that doesn't correlate with dynamics is useless"""
        pass


class ScalarReductionIsThePayoff:
    """The whole point: can we reduce the 8D vector problem to scalar evolution?"""

    # Lagrange's insight: V is scalar, forces are vectors.
    # Adding scalars is trivial. Adding vectors is the bottleneck.
    # The AB insight: line integral of potential is gauge-invariant scalar.
    # THE QUESTION: is there a set of gauge-invariant scalars on the
    # reduced 8D phase space that (a) captures the full dynamics and
    # (b) evolves by equations simpler than Hamilton's equations?

    JACOBI_COORDS = {
        "r": "vector from m1 to m2",           # 3 components
        "rho": "vector from COM(m1,m2) to m3", # 3 components
        "mutual_distances": ["r12", "r13", "r23"],  # 3 SCALARS
    }

    # The mutual distances are gauge-invariant scalars.
    # Euler (1767) and Lagrange (1772) used them.
    # The problem: equations of motion in mutual distances involve
    # the TRIANGLE AREA as an additional variable (not determined by distances alone).
    # This is the Dziobek-style approach. It almost works but doesn't close.

    class ProgressCriterion:
        STRONG = "derived_closed_scalar_evolution_equations"
        MEDIUM = "proved_scalar_equations_simpler_than_hamiltonian"
        WEAK = "showed_scalar_reformulation_equivalent_to_known"
        ALSO_PROGRESS = "proved_no_scalar_reduction_exists_with_proof"

    def evaluate_attack(self, result):
        """The ONLY question: did we get SIMPLER equations?
        If the reformulated equations are equivalent complexity to
        Hamilton's equations in Jacobi coordinates, the reformulation
        didn't help. Say so explicitly."""
        pass
```

---

# Prior Cast: Three-Body Problem — Potential-First Attack

## The Problem

The gravitational three-body problem: given three masses with known initial positions and velocities, find their motion under mutual gravitational attraction for all time.

## What Is Known (Do Not Re-derive)

**Dead routes — do not attempt:**
- Closed-form Newtonian solution. Bruns (1887) proved no general algebraic solution exists in terms of known integrals.
- New algebraic integrals of motion. Poincare proved non-integrability — there are not enough conserved quantities for a general solution.
- Perturbation theory alone. Breaks down when masses are comparable. Only works for restricted cases (one mass negligible).
- Sundman-style power series. Sundman (1912) found a convergent series solution via regularizing the singularities with a time transformation. It converges — but so slowly it's computationally useless (10^8,000,000 terms for modest accuracy). Wang Qiudong (1991) generalized to n bodies. The existence proof is complete. The utility is zero. Do not re-derive Sundman.

**Known partial solutions:**
- Lagrange points (1772): 5 equilibrium points for restricted three-body. Elegant but only works when one mass is negligible.
- Euler's collinear solutions (1767): Three bodies remain on a line.
- Figure-eight orbit (Chenciner & Montgomery, 2000): Three equal masses chase each other on a figure-eight. Found via variational methods minimizing action. Beautiful but requires equal masses and specific initial conditions.
- KAM theory: For near-integrable systems, quasi-periodic orbits persist. Proves stability in some regimes but doesn't give general trajectories.
- Numerical integration: The current practical "solution." Compute potentials moment-to-moment. Works but gives no structural insight and fails near close encounters.

**The actual bottleneck:**
The vector forces between three bodies create a 18-dimensional phase space (3 bodies x 3 position components x 2 for position+momentum). The system has 10 conserved quantities (energy, 3 linear momentum, 3 angular momentum, 3 center of mass). This reduces it to 8 degrees of freedom. Poincare showed you can't reduce further with algebraic integrals. The remaining 8 dimensions are genuinely chaotic for general initial conditions.

## The Attack Angle: Potential Primacy

The Aharonov-Bohm effect (1959, confirmed Tonomura 1986) demonstrated that electromagnetic potentials have direct physical significance — they can influence quantum systems even in regions where all fields vanish. The 2022 Stanford experiment (Overstreet et al.) showed the same for gravitational potentials.

**The core insight to exploit:**

Lagrange's original approach to the three-body problem was to replace vectors (forces) with scalars (potentials). This simplified individual calculations but didn't solve the general problem because the *dynamics* were still formulated in terms of how bodies move through a force field.

But the AB effect teaches us something deeper: the physically meaningful quantity is not the potential at a point, but the **line integral of the potential along a path** — the holonomy. This is gauge-invariant (the arbitrary constant cancels) and captures all measurable physics.

**What if the three-body problem's "unsolvability" is an artifact of formulating it in terms of positions and momenta, when the natural variables are holonomies (path integrals of the gravitational potential)?**

## Specific Attack Surfaces

### 1. Holonomy reformulation of gravitational dynamics

In gauge theory, the Wilson loop (the path-ordered exponential of the gauge connection around a closed loop) captures all gauge-invariant physics. The gravitational analog: the holonomy of the Levi-Civita connection around a closed path in the configuration space of three bodies.

**Question**: Can the three-body dynamics be reformulated entirely in terms of holonomies on the shape space (the space of triangles formed by three bodies, modulo translation, rotation, and scale)? Montgomery's shape sphere work already reduces the configuration space to a 2-sphere with three collision singularities. The holonomy around paths on this sphere encodes the gravitational interaction.

**Why this might work**: The "curse" of the three-body problem is the vector coupling. But holonomies are scalars (or more precisely, group elements). If the dynamics can be expressed as evolution of holonomies on the shape sphere, the vector complexity is absorbed into the geometry of the space rather than the equations of motion.

### 2. Path integral formulation of classical three-body

Feynman's path integral: sum over all paths, weighted by e^(iS/hbar) where S is the classical action. In the classical limit, the dominant path is the one that extremizes the action — this recovers Lagrangian mechanics.

**But**: The path integral formulation naturally handles the three-body problem's topology. The configuration space has singularities (collisions) that create nontrivial topology. In the path integral, you sum over all paths including those that wind around these singularities. The winding number is a topological invariant.

**Question**: Does the three-body configuration space have nontrivial fundamental group (after removing collision singularities), and if so, do the different homotopy classes of paths correspond to qualitatively different trajectory types? Can the path integral be decomposed into a sum over homotopy classes, each of which might be individually tractable?

This is directly analogous to how the AB effect decomposes into paths that wind different numbers of times around the solenoid.

### 3. Gauge-theoretic structure of the reduced problem

The reduction from 18 dimensions to 8 via conserved quantities is a gauge reduction — the conserved quantities generate gauge symmetries (translations, rotations). The reduced dynamics lives on a symplectic quotient.

**Question**: After reduction, does the remaining 8-dimensional system have a natural gauge structure (a fiber bundle) where the "gauge" degrees of freedom correspond to the relative orientations and the "physical" degrees of freedom correspond to the shape? If so, is there a connection (like the electromagnetic vector potential A) whose curvature (the analog of the magnetic field B) encodes the three-body dynamics?

If the dynamics can be expressed as parallel transport on a fiber bundle over shape space, then the "forces" become "curvature" and the problem becomes geometric rather than dynamical.

### 4. Action-angle variables on the shape sphere

For integrable systems, action-angle variables give the complete solution: the action variables are conserved and the angle variables evolve linearly in time. The three-body problem is non-integrable, so global action-angle variables don't exist.

**But**: KAM theory says that for nearly-integrable systems, most tori (defined by action-angle variables) survive. What if, on the shape sphere, there's a natural set of "almost-action-angle" variables where the dynamics is integrable everywhere except on a set of measure zero (the collision singularities and their neighborhoods)?

**Connection to AB**: The AB effect shows that the potential (not the field) determines the phase evolution along a path. In action-angle language, the action is the integral of the potential along the orbit. If the gravitational potential's line integral along closed orbits on the shape sphere defines a natural "action" variable, and if this action is approximately conserved even in the chaotic regime...

### 5. Information-theoretic bound: separating predictability from solvability

Bruns and Poincare proved the problem can't be solved *algebraically*. Sundman proved it CAN be solved *analytically* (convergent series). The gap between these — problems that have analytic solutions but no useful closed form — might have a characterization in terms of information theory.

**Question**: What is the Kolmogorov complexity of a three-body trajectory? Is there a proof that the trajectory's algorithmic information content grows faster than any polynomial in time (which would explain why series converge slowly) but not faster than exponential (which would make even numerical integration eventually fail)?

This doesn't solve the problem, but it would tell us what KIND of answer is possible. If the complexity grows polynomially, a useful solution might exist in a representation we haven't tried. If it grows exponentially, then no reformulation will help and the best we can do is characterize the statistical behavior.

## What Counts as Progress

1. **A reformulation of the three-body dynamics in terms of gauge-invariant quantities (holonomies, Wilson loops, or their classical analogs) on the shape sphere.** Even if it doesn't solve the problem, demonstrating that the equations of motion have a simpler form in these variables would be significant.

2. **A topological decomposition of the trajectory space.** Showing that trajectories fall into homotopy classes with distinct dynamical properties, analogous to how AB paths fall into winding number classes.

3. **An information-theoretic bound on the computational complexity of three-body trajectories.** This would tell us whether "solve" means "find a short formula" (impossible per Bruns), "find a useful series" (maybe), or "only numerical" (possibly provable).

4. **A proof that any of the above approaches is equivalent to the standard formulation** — this would mean the reformulation doesn't actually help, which is also progress (a dead route marked).

## Constraints

- Do not use quantum mechanics to solve a classical problem unless you can take the classical limit rigorously and show the quantum result survives.
- Do not invoke "emergence" or "complexity" as explanations. These are descriptions, not mechanisms.
- If you find that a reformulation reduces to something already known, state that explicitly rather than dressing it up as novel.
- The figure-eight orbit and Lagrange points are known special solutions. Finding more special solutions is nice but doesn't count as progress on the general problem.
- Show all mathematical steps. No "it can be shown that" without showing it.
