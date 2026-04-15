"""
Prior Cast: Three-Body Q8 First Genuinely Nontrivial Projected Class

Upload alongside `three_body_q8_nontrivial_projected_class.md`.
This is a prior cast only. Do not execute it.
"""

from dataclasses import dataclass


class ProvenFoundation:
    """
    These results are settled. Start from them directly.
    Do not reopen Q1-Q7.
    """

    Q4_CODE = """
    Honest coding object:
    - open projected segments -> groupoid classes in Pi_1(B)
    - closed projected loops -> conjugacy classes in F2
    - asymptotic projected segments -> groupoid classes between limiting equilibrium shapes
    """

    Q5_FILTER = """
    Two-stage filter:
    - non-(+ -> -) channels are forced into P0
    - only (+ -> -) can be genuinely off-P0
    - isolated forced-P0 codim-zero families remain live
    """

    Q6_Q7_REALIZATIONS = """
    Q6: one actual connection, but projected shape is constant.
    Q7: one actual connection with nonconstant projected shape,
    but its completed projected path lies in a contractible isosceles arc,
    so the realized class in B is still topologically simple.
    """


class NontrivialClassMeansNontrivialClass:
    """
    Q8 is not allowed to confuse movement with topology.
    """

    FORBIDDEN_EQUIVALENCES = [
        "nonconstant projected shape implies nontrivial class",
        "different endpoints imply puncture winding",
        "symmetry-reduced arc motion implies a nontrivial word",
    ]

    REQUIRED_SEPARATION = [
        "exact orbit or segment",
        "its projected image in B",
        "the subset of B carrying that image",
        "the actual groupoid or conjugacy class it represents",
    ]

    def reject_topology_drift(self, claim):
        pass


class ContractibleTrapAudit:
    """
    Before attacking Q8, identify routes trapped in contractible carriers.
    """

    DEAD_ROUTES = [
        "same-shape invariant lines",
        "connections confined to a contractible isosceles arc",
        "any proof that produces only another simple interval class",
    ]

    LIVE_DECISION = [
        "decide whether the smallest live target is still a heteroclinic pair",
        "or whether it has shifted to a section-to-section segment in prescribed class",
    ]

    def audit_carrier(self, projected_subset):
        pass


class SectionChoiceMayBeSmaller:
    """
    After Q7, the first nontrivial class may be easier as a finite segment
    than as an equilibrium-to-equilibrium connection.
    """

    ALLOWED_TARGET_TYPES = [
        "one exact full-equilibrium pair whose projected class can be nontrivial",
        "one exact section-to-section orbit segment realizing a nontrivial groupoid class",
    ]

    WRONG_MOVES = [
        "assume another heteroclinic is automatically the smallest route",
        "jump straight to periodic words or symbolic dynamics",
        "treat connector-dependent words as canonical objects",
    ]

    def choose_smallest_route(self, candidates):
        pass


class HonestFailureCompression:
    """
    If Q8 cannot realize a nontrivial class, compress to the first exact blocker.
    """

    REQUIRED_FALLBACK = [
        "dead routes",
        "live object",
        "first failing implication",
        "smallest obstruction template",
        "verification harness",
        "strongest honest theorem",
    ]

    def compress_failure(self, section):
        pass


@dataclass(frozen=True)
class OutputContract:
    """
    The required deliverable shape for Q8.
    """

    target_choice: str = "one exact route to a genuinely nontrivial class in B, with justification"
    topology_check: str = "explicit proof that the projected carrier is not contractible in the relevant endpoint-relative sense"
    existence_attack: str = "prove one realized nontrivial class or isolate the first exact blocker"
    next_frontier: str = "what theorem remains after the first genuinely nontrivial projected realization"
