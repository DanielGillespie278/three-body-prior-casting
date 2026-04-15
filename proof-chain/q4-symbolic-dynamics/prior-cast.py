"""
Prior Cast: Three-Body Q4 Symbolic Dynamics / Coding Frontier

Upload alongside `three_body_q4_symbolic_dynamics.md`.
This is a prior cast only. Do not execute it.
"""

from dataclasses import dataclass


class ProvenFoundation:
    """
    These results are settled. Start from them directly.
    Do not reopen Q1-Q3.
    """

    STATE_SPACE = "M5 = T(B) x R_Y, with B = S^2 \\ Delta"

    CLOSED_SYSTEM = """
    D_tau s' + (1/4) Y s' = 4 grad_{S^2} U(s)
    Y' = (1/4) Y^2 + (1/2) |s'|^2 - 2 U(s)
    I' = Y I
    """

    SIGN_GEOMETRY = """
    K = (Y^2 + |s'|^2)/8 - U(s)
    K' = (1/2) Y K
    exact physical energy h does not descend to M5
    only sign strata P_-, P_0, P_+ are invariant in 5D
    """

    STATIONARY_SKELETON = """
    Exactly 10 hyperbolic equilibria:
    two Lagrange branches and three Euler branches, each with +/- Y
    all lie on P_0
    """

    Q3_SINGULARITY_VERDICT = """
    Binary collision lives at punctures s -> Delta and remains force-singular
    Total collapse is I -> 0 in the omitted size direction
    No collision manifold exists inside M5
    dt = I^(3/4) d tau gives no binary regularization and only partial
    time-desingularization of triple collapse
    """


class SymbolicObjectsMustBeSeparated:
    """
    The next frontier is not 'prove full shift'.
    It is: define the honest coding object, then separate topology from dynamics.
    """

    TOPOLOGICAL_CODE = "homotopy / free-homotopy / relative-homotopy class of the projected shape path in B"
    DYNAMICAL_REALIZATION = "existence of an actual orbit segment of the 5D flow with the prescribed code"
    FULL_SHIFT = "all reduced words realized with concatenation freedom on an invariant set"
    FORBIDDEN_WORDS = "nontrivial dynamical exclusions, not merely topological impossibilities"

    FORBIDDEN_CONFLATIONS = [
        "pi_1(B) = F2 therefore the flow is a full shift",
        "a topological loop class is already a dynamical orbit class",
        "puncture hits are ordinary symbols rather than singular terminations",
        "local hyperbolicity of equilibria already gives a Markov partition",
    ]

    def check_claim(self, claim):
        pass


class CodingScopeDiscipline:
    """
    The code depends on what object is being coded.
    Closed loops, open segments, and asymptotic orbits are different objects.
    """

    REQUIRED_DISTINCTIONS = [
        "closed loop in B vs open orbit segment in B",
        "based word in pi_1(B) vs free-homotopy class",
        "finite collision-free segment vs asymptotic itinerary",
        "projected shape path vs full 5D orbit",
    ]

    WRONG_MOVES = [
        "canonical word" ,
        "the word of the orbit",
        "all words occur",
    ]

    def require_scope(self, statement):
        """
        No symbolic claim without saying exactly which object is coded
        and how endpoint / basepoint dependence is handled.
        """
        pass


class HyperbolicityIsLocalNotGlobal:
    """
    Q2 gives local skeleton only.
    Full symbolic dynamics would need a global transition mechanism.
    """

    LOCAL_DATA = [
        "hyperbolic equilibria",
        "stable and unstable dimensions",
        "punctures as singular boundaries",
    ]

    MISSING_FOR_FULL_SHIFT = [
        "a return section",
        "a well-defined return map",
        "transverse heteroclinic or homoclinic intersections",
        "a Markov partition or equivalent symbolic coding theorem",
    ]

    def reject_overreach(self, theorem):
        pass


class PunctureBoundaryDiscipline:
    """
    Q3 changed the symbolic picture.
    Binary punctures are singular boundary events, not ordinary interior markers.
    """

    REQUIRED_HANDLING = [
        "state whether coding stops at binary collision",
        "state how total collapse appears after projecting away size",
        "keep projected collapse directions separate from actual collision boundaries",
    ]

    def audit_boundary_claim(self, section):
        pass


@dataclass(frozen=True)
class OutputContract:
    """
    The required deliverable shape for Q4.
    """

    coding_object: str = "exact symbolic/topological object that is well-defined now"
    strongest_theorem: str = "what is proved about coding from Q1-Q3 alone"
    realization_gap: str = "what remains missing for realization / full shift / forbidden-word theorems"
    next_frontier: str = "smallest additional dynamical ingredient that would move Q4 forward"
