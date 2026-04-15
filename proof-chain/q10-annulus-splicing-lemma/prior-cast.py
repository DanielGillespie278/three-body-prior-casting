"""
Prior Cast: Three-Body Q10 Annulus Splicing Lemma

Upload alongside `three_body_q10_annulus_splicing_lemma.md`.
This is a prior cast only. Do not execute it.
"""

from dataclasses import dataclass


class ProvenFoundation:
    """
    These results are settled. Q10 starts from them directly.
    """

    Q6 = """
    There is one actual same-shape Lagrange heteroclinic in P_-:
    (L^+,0,+2sqrt6) -> (L^+,0,-2sqrt6).
    Its projected class is trivial because the shape is constant.
    """

    Q8 = """
    There is one exact local puncture-annulus section-to-section segment in P_-.
    Its projected path winds once around a chosen binary puncture and realizes
    a genuinely nontrivial groupoid class in B.
    """

    Q9 = """
    The first exact missing globalization step is the annulus splicing lemma
    for the same-shape Lagrange pair, plus endpoint-relative no-cancellation control.
    The known Q6 trivial same-shape heteroclinic is transverse, so local
    transversality at the already-realized orbit is not the first blocker.
    """


class NonGoals:
    """
    Q10 must not drift backward or sideways.
    """

    DEAD_ROUTES = [
        "another local puncture-collar section theorem",
        "another frontier compression that does not split the splicing lemma",
        "re-proving Q6 same-shape existence",
        "re-proving Q8 annular winding realization",
        "jumping to cross-shape or family-level globalization before the same-shape pair is resolved",
    ]

    def reject(self, route):
        pass


class SplitTheLiveLemma:
    """
    If the full annulus splicing lemma is too large, Q10 must split it into the
    first exact sublemma rather than talking vaguely about globalization.
    """

    FULL_LEMMA = """
    Psi_{eps,beta}(U_in^eps(p)) intersects S_out^{eps,beta}(q)
    for p=(L^+,0,+2sqrt6), q=(L^+,0,-2sqrt6),
    together with enough endpoint-relative carrier control to preserve
    the annular winding in the full loop class.
    """

    ALLOWED_FIRST_SUBLEMMAS = [
        "incoming-hit lemma: W^u(p) reaches a chosen annulus entrance section",
        "outgoing-hit lemma: W^s(q) reaches a chosen annulus exit section",
        "transported-trace intersection lemma on the outgoing section",
        "no-cancellation carrier-control lemma after a successful splice",
    ]

    WRONG_MOVES = [
        "treating any one hit theorem as if it already implied intersection",
        "treating local section dimensions as if they forced a global intersection",
        "proving a theorem on the wrong section pair",
    ]

    def choose_smallest_open_sublemma(self, state):
        pass


class SectionGeometryDiscipline:
    """
    Keep exact ambient and witness objects separate.
    """

    AMBIENT = [
        "P_- is the ambient invariant 5-manifold for the splicing problem",
        "Sigma_in and Sigma_out are 4-dimensional transverse sections in P_-",
        "W^u(p) and W^s(q) are 3-manifolds",
        "their section traces are expected 2-surfaces",
    ]

    WITNESS_OBJECTS = [
        "one chosen puncture annulus A_eps",
        "one chosen local transport map Psi_{eps,beta}",
        "one exact unstable trace U_in^eps(p)",
        "one exact stable trace S_out^{eps,beta}(q)",
    ]

    def separate(self, ambient, witness):
        pass


class HonestFailureCompression:
    """
    If Q10 still cannot prove the splice, it must return the smallest exact
    open sublemma and a direct verification harness.
    """

    REQUIRED_FALLBACK = [
        "dead routes",
        "live objects",
        "first failing implication",
        "smallest open sublemma",
        "minimal obstruction template",
        "verification harness",
        "strongest honest theorem",
    ]

    def compress(self, failure):
        pass


@dataclass(frozen=True)
class OutputContract:
    """
    The required deliverable shape for Q10.
    """

    exact_goal: str = "prove or refute the same-shape annulus splicing lemma, or split it to the first exact open sublemma"
    object_discipline: str = "keep ambient section geometry separate from witness traces and carrier-control objects"
    topology_stage: str = "treat no-cancellation control only after a splice or as the first surviving downstream blocker"
    next_frontier: str = "what exact theorem remains after the first successful splice or after the smallest failed sublemma"
