"""
Prior Cast: Three-Body Q11 First-Arrival Map and Entrance-Window Hit

Upload alongside `three_body_q11_first_arrival_map.md`.
This is a prior cast only. Do not execute it.
"""

from dataclasses import dataclass


class ProvenFoundation:
    """
    These results are settled. Q11 starts from them directly.
    """

    Q8 = """
    There is one validated puncture-annulus entrance state and one local
    section-to-section transport segment in P_- with winding-one projected class.
    """

    Q10 = """
    For the same-shape Lagrange pair
    (L^+,0,+2sqrt6) -> (L^+,0,-2sqrt6),
    the unstable manifold already reaches the chosen puncture annulus geometrically.
    The first exact unresolved sublemma is the incoming-hit lemma
    W^u(p) intersects Sigma_in^eps nontrivially.
    """


class NonGoals:
    """
    Q11 must stay on the first-arrival map frontier.
    """

    DEAD_ROUTES = [
        "another proof of mere geometric annulus access",
        "another Q8 local annular transport theorem",
        "jumping to outgoing-hit or transported-trace intersection before incoming-hit is resolved",
        "using only controlled isosceles or P0 branches as candidate hitters",
        "broad globalization talk without analyzing the first-arrival map onto rho=eps",
    ]

    def reject(self, route):
        pass


class ArrivalMapDiscipline:
    """
    The exact live object is the first-arrival map onto the validated Q8 entrance window.
    """

    LIVE_OBJECTS = [
        "a small 2-disk D_p^u inside W^u(p) near p",
        "the first-arrival time tau_eps(z) to rho=eps, when defined",
        "the first-arrival map H_eps into phase coordinates on rho=eps",
        "the validated entrance window N_delta around (phi,rho',phi',Y)=(0,0,c eps^{-3/2},0)",
    ]

    FIRST_FAILING_IMPLICATION = (
        "geometric annulus access of W^u(p) in P_- -> H_eps(D_p^u) meets the validated Q8 entrance window"
    )

    def keep_exact_target(self, proof_program):
        pass


class AllowedOutcomes:
    """
    Q11 may succeed or sharpen the obstruction, but it must stay exact.
    """

    SUCCESS = [
        "prove H_eps(D_p^u) intersects the validated entrance window",
        "or prove a smaller exact sublemma that implies such an intersection",
    ]

    FAILURE = [
        "identify the first exact coordinate-level obstruction",
        "show which coordinate mismatch controls the miss: phi, rho', phi', or Y",
        "return a direct verification harness on H_eps",
    ]

    def classify(self, outcome):
        pass


class HonestFailureCompression:
    """
    If Q11 still cannot prove the incoming hit, it must return the smallest
    coordinate-level obstruction template.
    """

    REQUIRED_FALLBACK = [
        "dead routes",
        "live objects",
        "first failing implication",
        "smallest exact coordinate obstruction",
        "verification harness",
        "strongest honest theorem",
    ]

    def compress(self, failure):
        pass


@dataclass(frozen=True)
class OutputContract:
    """
    The required deliverable shape for Q11.
    """

    exact_goal: str = "prove or refute intersection of the first-arrival map image with the validated Q8 entrance window"
    coordinate_discipline: str = "track phi, rho', phi', and Y separately on the first-arrival surface rho=eps"
    downstream_boundary: str = "do not move to outgoing-hit or splice intersection unless incoming-hit is actually proved"
    next_frontier: str = "what exact theorem remains after the first-arrival hit is settled or blocked"
