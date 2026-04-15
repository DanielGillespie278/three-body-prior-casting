"""
Prior Cast: Three-Body Q6 First Actual Connection

Upload alongside `three_body_q6_first_connection.md`.
This is a prior cast only. Do not execute it.
"""

from dataclasses import dataclass


class ProvenFoundation:
    """
    These results are settled. Start from them directly.
    Do not reopen Q1-Q5.
    """

    STATE_SPACE = "M5 = T(B) x R_Y, with B = S^2 \\ Delta"

    Q4_CODE = """
    Honest coding object is topological only:
    open segments -> groupoid classes
    closed loops -> conjugacy classes in F2
    asymptotic segments -> groupoid classes between limiting shapes
    """

    Q5_FILTER = """
    Stage 1: sign forcing from K' = (1/2) Y K
    - if Y_p < 0 or Y_q > 0, any p -> q connection is forced into P0
    - only (+ -> -) can be genuinely off-P0

    Stage 2:
    - forced-P0 channels use d0
    - genuinely off-P0 (+ -> -) channels use dM
    - among off-P0 (+ -> -), only L^up -> L^down is codim-zero
    """

    CODIM_ZERO_CANDIDATES = """
    off-P0:
    L^up -> L^down

    forced-P0:
    L^up -> E^up
    L^down -> E^up
    E^down -> L^up
    E^down -> L^down
    E^down -> E^up  (family-sized, d0 = 2)
    """


class FirstExistenceBeforeNetworks:
    """
    The live frontier is no longer filtering.
    It is existence of one actual connection.
    """

    FORBIDDEN_OVERSHOOT = [
        "prove full realization theorem",
        "prove symbolic dynamics",
        "build a transition graph",
        "classify all codim-zero channels at once",
    ]

    REQUIRED_ORDER = [
        "choose the smallest live candidate channel",
        "state which stratum the connection must live in",
        "state the exact manifolds or sections involved",
        "attack existence of one connection only",
    ]

    def reject_overreach(self, claim):
        pass


class StratumChoiceIsLoadBearing:
    """
    After Q5, the first question is not just which endpoints,
    but which invariant stratum.
    """

    REQUIRED_DISTINCTIONS = [
        "forced-P0 codim-zero candidate vs off-P0 codim-zero candidate",
        "isolated codim-zero connection vs positive-dimensional family",
        "actual heteroclinic connection vs section-to-section orbit segment",
    ]

    WRONG_MOVES = [
        "treat all codim-zero candidates as equally accessible",
        "mix P0-contained and off-P0 candidates in one proof attempt",
    ]

    def require_stratum(self, statement):
        pass


class HonestFailureCompression:
    """
    If existence cannot be proved, the output must compress to the exact blocker.
    """

    REQUIRED_FALLBACK = [
        "strongest conditional theorem",
        "exact missing lemma or compactness/transversality input",
        "whether the blocker is local, variational, or global",
    ]

    def compress_failure(self, section):
        pass


@dataclass(frozen=True)
class OutputContract:
    """
    The required deliverable shape for Q6.
    """

    chosen_target: str = "one exact codim-zero candidate and why it is the smallest live target"
    existence_attack: str = "proof of one actual connection or strongest honest failure"
    blocker: str = "smallest missing lemma if proof fails"
    next_frontier: str = "what theorem to attack immediately after Q6"
