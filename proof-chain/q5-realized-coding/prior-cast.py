"""
Prior Cast: Three-Body Q5 Transition Geometry / Realization Gap

Upload alongside `three_body_q5_realized_coding.md`.
This is a prior cast only. Do not execute it.
"""

from dataclasses import dataclass


class ProvenFoundation:
    """
    These results are settled. Start from them directly.
    Do not reopen Q1-Q4.
    """

    STATE_SPACE = "M5 = T(B) x R_Y, with B = S^2 \\ Delta"

    SIGN_GEOMETRY = """
    exact physical energy h does not descend to M5
    invariant sign strata are P_-, P_0, P_+
    """

    STATIONARY_SKELETON = """
    Exactly 10 hyperbolic equilibria in M5.
    Lagrange +Y branch: dim Wu = 3, dim Ws = 2
    Lagrange -Y branch: dim Wu = 2, dim Ws = 3
    Euler +Y branch: dim Wu = 2, dim Ws = 3
    Euler -Y branch: dim Wu = 3, dim Ws = 2
    """

    Q3_SINGULARITIES = """
    Binary collision lives at punctures and remains singular
    Triple collapse lives in omitted size direction
    No collision manifold exists inside M5
    """

    Q4_CODE = """
    Honest code is topological only:
    open segments -> groupoid classes
    closed loops -> conjugacy classes in F2
    asymptotic segments -> groupoid classes between limiting shapes
    realization / forbidden words / full shift are not yet proved
    """


class LocalSkeletonVsGlobalTransitions:
    """
    The live frontier is no longer coding itself.
    It is the transition mechanism needed to realize codes dynamically.
    """

    LOCAL_OBJECTS = [
        "hyperbolic equilibria",
        "stable manifolds",
        "unstable manifolds",
        "endpoint shape labels",
    ]

    GLOBAL_OBJECTS = [
        "actual heteroclinic intersections",
        "transverse sections",
        "return maps",
        "horseshoes or Markov partitions",
    ]

    FORBIDDEN_CONFLATIONS = [
        "dimension count implies connection exists",
        "projected endpoint labels already define adjacency",
        "local hyperbolicity already gives a transition graph",
        "possible intersection = realized coding theorem",
    ]

    def check_claim(self, claim):
        pass


class DimensionCountIsOnlyAFilter:
    """
    Dimension counts can rule some transitions out generically or mark them
    as codimension-zero candidates, but they do not prove existence.
    """

    REQUIRED_COUNTS = [
        "dim Wu(p)",
        "dim Ws(q)",
        "expected intersection dimension dim Wu + dim Ws - 5 in M5",
        "what changes if one restricts to P_0 instead of full M5",
    ]

    HONEST_WORDING = [
        "dimensionally allowed",
        "dimensionally delicate",
        "not proved",
    ]

    def reject_overclaim(self, theorem):
        pass


class EndpointLabelsAreNotWords:
    """
    Equilibria can supply endpoint labels for asymptotic segments,
    but that is not yet symbolic dynamics.
    """

    REQUIRED_DISTINCTIONS = [
        "10 equilibria in M5 vs 5 equilibrium shapes in B",
        "full 5D endpoint labels vs projected shape labels",
        "transition graph vs word-realization theorem",
    ]

    def audit_endpoint_claim(self, section):
        pass


@dataclass(frozen=True)
class OutputContract:
    """
    The required deliverable shape for Q5.
    """

    transition_filter: str = "dimensionally allowed/delicate connection matrix"
    sharp_non_theorem: str = "what this still does not prove"
    minimal_upgrade: str = "smallest extra global ingredient needed for realized coding"
    next_frontier: str = "what concrete theorem to attack after Q5"
