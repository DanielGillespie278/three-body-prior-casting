"""
Prior Cast: Three-Body Q9 First Nontrivial Equilibrium-to-Equilibrium Realization

Upload alongside `three_body_q9_globalize_nontrivial_class.md`.
This is a prior cast only. Do not execute it.
"""

from dataclasses import dataclass


class ProvenFoundation:
    """
    These results are settled. Start from them directly.
    Do not reopen Q1-Q8.
    """

    Q5_FILTER = """
    Two-stage filter:
    - non-(+ -> -) channels are forced into P0
    - only (+ -> -) can be genuinely off-P0
    - among off-P0 channels, L^up -> L^down is the unique codim-zero family in the generic filter
    """

    Q6_Q7_Q8 = """
    Q6: one actual off-P0 same-shape Lagrange connection, but projected class is trivial.
    Q7: one actual forced-P0 connection with nonconstant projected shape, but carrier is a contractible arc.
    Q8: one actual section-to-section segment with genuinely nontrivial annular winding class in B.
    """


class LocalWindingAlreadySolved:
    """
    Q9 is not allowed to spend itself proving another local annular segment.
    """

    DEAD_ROUTES = [
        "another puncture-collar section-to-section winding segment",
        "another theorem with no asymptotic endpoints",
        "another local carrier audit without globalization",
    ]

    REQUIRED_SHIFT = [
        "from local segment existence to asymptotic globalization",
        "from nontrivial class in an annulus to nontrivial equilibrium-to-equilibrium realization",
    ]

    def reject_local_repeat(self, target):
        pass


class OffPMinusDefaultCandidate:
    """
    The local Q8 segment lives in P_-, so the natural globalization target
    is an off-P0 (+ -> -) channel unless a smaller exact route is proved.
    """

    DEFAULT_FAMILY = "L^up -> L^down"

    LIVE_OPTIONS = [
        "same-shape L^+ up -> L^+ down with nontrivial projected loop class",
        "cross-shape member of L^up -> L^down with nontrivial projected class",
        "a smaller exact asymptotic route if rigorously justified",
    ]

    WRONG_MOVES = [
        "jump back to forced-P0 if the route no longer uses the Q8 annular segment",
        "treat codim-zero filter status as an existence proof",
        "claim a global connection without carrier control through the puncture annulus",
    ]

    def choose_globalization_target(self, candidates):
        pass


class SplicingIsTheLiveGap:
    """
    After Q8, the first unresolved arrow is from local annular segment
    to a full asymptotic orbit that contains such a segment.
    """

    REQUIRED_OBJECTS = [
        "incoming branch or section feeding the annulus",
        "the Q8-type annular winding segment",
        "outgoing branch or section leaving the annulus",
        "the full asymptotic orbit or exact missing splicing lemma",
    ]

    FIRST_FAILING_IMPLICATION = (
        "local nontrivial annular segment exists -> there exists an equilibrium-to-equilibrium orbit containing one"
    )

    def require_splicing_gap(self, proof_program):
        pass


class HonestFailureCompression:
    """
    If Q9 cannot globalize, it must return the exact missing lemma.
    """

    REQUIRED_FALLBACK = [
        "dead routes",
        "live objects",
        "first failing implication",
        "minimal obstruction template",
        "verification harness",
        "strongest honest theorem",
    ]

    def compress_failure(self, section):
        pass


@dataclass(frozen=True)
class OutputContract:
    """
    The required deliverable shape for Q9.
    """

    target_choice: str = "one exact nontrivial equilibrium-to-equilibrium route, with justification"
    globalization_attack: str = "prove one asymptotic orbit containing a nontrivial annular excursion or isolate the exact splicing blocker"
    topology_check: str = "show the full projected class remains genuinely nontrivial in B"
    next_frontier: str = "what theorem remains after the first nontrivial asymptotic realization"
