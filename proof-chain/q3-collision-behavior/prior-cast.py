"""
Prior Cast: Three-Body Q3 Collision Behavior

Upload alongside `three_body_q3_collision_behavior.md`.
This is a prior cast only. Do not execute it.
"""

from dataclasses import dataclass


class ProvenFoundation:
    """
    These results are settled. Start from them directly.
    Do not reopen Q1 or Q2.
    """

    STATE_SPACE = "M5 = T(S^2 \\ Delta) x R_Y"
    CLOCK = "dt = I^(3/4) d tau"
    SIZE_RECOVERY = "I' = Y I"

    CLOSED_SYSTEM = """
    D_tau s' + (1/4) Y s' = 4 grad_{S^2} U(s)
    Y' = (1/4) Y^2 + (1/2) |s'|^2 - 2 U(s)
    """

    ENERGY_GEOMETRY = """
    K(s,s',Y) = (Y^2 + |s'|^2)/8 - U(s)
    K' = (1/2) Y K
    exact physical energy h does not descend to M5
    sign(K) is invariant
    """

    STATIONARY_SKELETON = """
    Exactly 10 hyperbolic equilibria:
    (L^+,0,+2 sqrt(6)), (L^+,0,-2 sqrt(6)),
    (L^-,0,+2 sqrt(6)), (L^-,0,-2 sqrt(6)),
    (E_i,0,+sqrt(20 sqrt(2))), (E_i,0,-sqrt(20 sqrt(2))) for i=1,2,3
    """


class CollisionObjectsMustBeSeparated:
    """
    Binary collision and total collapse are not the same object.
    Keep them separate.
    """

    BINARY_COLLISION = "s approaches one puncture in Delta; U(s) -> infinity; I may stay positive"
    TRIPLE_COLLAPSE = "I -> 0; shape may approach a central configuration or oscillate if proved"

    FORBIDDEN_CONFLATIONS = [
        "U -> infinity therefore I -> 0",
        "collision means total collapse",
        "puncture approach already gives a collision manifold inside M5",
        "finite tau and finite physical time are the same question",
    ]

    def check_claim(self, claim):
        pass


class ClockSpecificityIsLoadBearing:
    """
    Every singularity claim must say which clock it uses.
    """

    REQUIRED_DISTINCTIONS = [
        "finite tau vs infinite tau",
        "finite physical time t vs infinite physical time t",
        "regular in M5 vs regular only after an additional blow-up",
    ]

    WRONG_MOVES = [
        "regularized",
        "not regularized",
        "collision manifold exists",
    ]

    def require_clock(self, statement):
        """
        No naked regularization claims.
        Every statement must specify tau, t, or both.
        """
        pass


class AsymptoticsBeforeNarrative:
    """
    Q3 is an asymptotics problem, not a metaphor problem.
    """

    REQUIRED_LOCAL_OBJECTS = [
        "local expansion of U near a puncture",
        "dominant balance in the Y equation",
        "dominant balance in I' = Y I",
        "integrability test for dt = I^(3/4) d tau",
    ]

    HONEST_STOPS = [
        "I can classify binary collision only up to a reduced asymptotic normal form",
        "triple-collapse behavior needs a blow-up not yet derived here",
        "this part reduces to a known open or delicate McGehee-type analysis",
    ]

    def reject_handwave(self, section):
        pass


@dataclass(frozen=True)
class OutputContract:
    """
    The required deliverable shape for Q3.
    """

    binary_collision: str = "finite/infinite tau, finite/infinite t, Y asymptotics, K behavior"
    triple_collapse: str = "finite/infinite tau, finite/infinite t, Y asymptotics, I asymptotics"
    boundary_status: str = "whether collisions live inside M5, on a boundary of M5, or only after blow-up"
    strongest_theorem: str = "state exactly what is proved and what remains open"
