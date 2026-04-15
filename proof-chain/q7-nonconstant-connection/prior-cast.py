"""
Prior Cast: Three-Body Q7 First Nonconstant Projected-Shape Connection

Upload alongside `three_body_q7_nonconstant_connection.md`.
This is a prior cast only. Do not execute it.
"""

from dataclasses import dataclass


class ProvenFoundation:
    """
    These results are settled. Start from them directly.
    Do not reopen Q1-Q6.
    """

    STATE_SPACE = "M5 = T(B) x R_Y, with B = S^2 \\ Delta"

    Q5_FILTER = """
    Stage 1: sign forcing from K' = (1/2) Y K
    - if Y_p < 0 or Y_q > 0, any p -> q connection is forced into P0
    - only (+ -> -) can be genuinely off-P0

    Stage 2:
    - forced-P0 channels use d0
    - only (+ -> -) off-P0 channels use dM
    - isolated forced-P0 codim-zero channels:
      E^down -> L^up, E^down -> L^down, L^up -> E^up, L^down -> E^up
    - E^down -> E^up is family-sized, not isolated
    """

    Q6_CONNECTION = """
    One actual off-P0 connection is proved:
    (L^+,0,+2sqrt6) -> (L^+,0,-2sqrt6)
    by an invariant fixed-shape line.

    Its projected shape path is constant.
    So it realizes only the trivial projected class in B.
    """


class NonconstantShapeOrNothing:
    """
    Q7 is not allowed to spend itself on another trivial fixed-shape Riccati line.
    """

    FORBIDDEN_TARGETS = [
        "another same-shape invariant-line connection",
        "another proof with s(tau) constant",
        "equating nonconstant shape with nontrivial word without computation",
    ]

    REQUIRED_TEST = [
        "state explicitly whether s(tau) is constant or nonconstant",
        "if nonconstant, separately determine whether the projected class in B is trivial, nontrivial, or still undetermined",
    ]

    def reject_trivial_repeat(self, candidate):
        pass


class PreferIsolatedForcedP0Channels:
    """
    The next valuable target should move on the shape sphere
    and avoid the family-sized P0 channel unless forced.
    """

    PRIORITY_CHANNELS = [
        "E^down -> L^up",
        "E^down -> L^down",
        "L^up -> E^up",
        "L^down -> E^up",
    ]

    DEPRIORITIZED_CHANNEL = "E^down -> E^up"

    WRONG_MOVES = [
        "attack family-sized E^down -> E^up before an isolated channel",
        "treat codim-zero on P0 as an existence proof",
        "replace the exact pair-level problem with only a family label",
    ]

    def choose_target(self, channels):
        pass


class HonestFailureCompression:
    """
    If Q7 cannot prove one nonconstant-shape connection, it must return
    the smallest missing lemma inside P0 rather than drifting upward.
    """

    REQUIRED_FALLBACK = [
        "exact pair chosen",
        "exact object W^u_P0(p) intersect W^s_P0(q) or equivalent section problem",
        "smallest missing compactness / intersection / variational lemma",
        "whether the blocker is local, global, or topological",
    ]

    def compress_failure(self, section):
        pass


@dataclass(frozen=True)
class OutputContract:
    """
    The required deliverable shape for Q7.
    """

    chosen_target: str = "one exact isolated forced-P0 codim-zero pair, unless there is a stronger reason otherwise"
    existence_attack: str = "proof of one connection with nonconstant projected shape or strongest honest blocker"
    projected_code: str = "separate computation of whether the realized projected path is topologically trivial or nontrivial in B"
    next_frontier: str = "what theorem remains after the first nonconstant-shape realization"
