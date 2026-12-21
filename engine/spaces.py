"""
Core Data Structures for the Triadic Concept-Morphism Architecture:
  - Space L: Linguistic & Philosophical Epistemic Space (Wittgenstein / Frege / Grothendieck operators)
  - Space A: Abstract Meta-Structural Pivot Space (Forgetful Functors, Kernel Blind Spots, Typed Signatures)
  - Space M: Concrete Mathematical Domain Space (Algebraic Geometry, Number Theory, Arithmetic Geometry)
"""

from dataclasses import asdict, dataclass, field
from typing import Dict, List, Tuple


@dataclass(frozen=True)
class EpistemicOperator:
    """An operator in Space L translating grammatical/philosophical diagnosis into structural transformation."""
    code: str
    name_zh: str
    name_en: str
    philosophical_origin: str
    grammatical_pathology_detected: str
    structural_action_in_space_A: str


EPISTEMIC_OPERATORS: Dict[str, EpistemicOperator] = {
    "D1": EpistemicOperator(
        code="D1",
        name_zh="同词异义解耦算子",
        name_en="Conflation Splitting",
        philosophical_origin="Wittgenstein (Philosophical Investigations: one symbol playing two incompatible language-games)",
        grammatical_pathology_detected="A single symbol (+, =, or label) secretly denotes two non-commuting operations across levels.",
        structural_action_in_space_A="Split the conflated carrier into a typed fiber product / two-sorted signature and measure the commutator.",
    ),
    "D2": EpistemicOperator(
        code="D2",
        name_zh="反遗忘升维算子",
        name_en="Anti-Amnesia Quotient Recovery",
        philosophical_origin="Homotopy Type Theory / Galois-Clifford Phase Memory (equality '=' forgets the path of identification)",
        grammatical_pathology_detected="A premature quotient or projection erased a Z/2 sign, torsion phase, or higher-dimensional bridge.",
        structural_action_in_space_A="Lift from the quotient D_i back to a pre-quotient cover, higher-dimensional ambient space, or stack.",
    ),
    "D3": EpistemicOperator(
        code="D3",
        name_zh="阻碍实体化算子",
        name_en="Obstruction Reification",
        philosophical_origin="Grothendieck (Rising Sea: turn the gluing failure residue into the primary mathematical object)",
        grammatical_pathology_detected="Local solutions exist everywhere, but a stubborn non-zero invariant blocks global assembly.",
        structural_action_in_space_A="Promote the obstruction class O itself into a typed functorial invariant and classify its splitting locus.",
    ),
    "D4": EpistemicOperator(
        code="D4",
        name_zh="米田语境重构算子",
        name_en="Yoneda Contextual Dualization",
        philosophical_origin="Frege Context Principle & Yoneda Lemma (meaning is determined by morphisms from/to all test probes)",
        grammatical_pathology_detected="Internal equations of X are too high-dimensional or rigid under diagonal coordinates.",
        structural_action_in_space_A="Replace X by Hom(T, X) using low-dimensional test probes T (quadrics, curves, CM factors) with non-diagonal maps.",
    ),
    "D5": EpistemicOperator(
        code="D5",
        name_zh="维特根斯坦反 quus 剃刀",
        name_en="Wittgenstein Anti-quus Semantic Razor",
        philosophical_origin="Wittgenstein-Kripke Rule-Following Paradox & Anti-Idling-Wheel Criterion",
        grammatical_pathology_detected="Invented terminology relabels the difficulty without compressing known theorems or separating counterfeits.",
        structural_action_in_space_A="Reject any new definition whose toy-world compression ratio CR <= 1.0 or that conflates operations.",
    ),
}


@dataclass(frozen=True)
class ForgetfulFunctorSpec:
    """Models an existing mathematical method as a forgetful functor F_i : C_true -> D_i in Space A."""
    functor_id: str
    domain_problem: str
    method_name: str
    source_category: str
    target_shadow_category: str
    preserved_structure: str
    erased_kernel_blind_spot: str
    canonical_counterfeit: str


@dataclass(frozen=True)
class BlindSpotTomographyResult:
    """Output of Tool 1: intersection of blind spots across all existing methods for a frontier problem."""
    problem_id: str
    problem_title: str
    existing_functors: List[ForgetfulFunctorSpec]
    joint_blind_spot_intersection: str
    required_new_concept_axioms: List[str]
    triggered_operators: List[str]


@dataclass(frozen=True)
class ConceptProposal:
    """Output of Tool 2: a typed new mathematical concept synthesized via L <-> A <-> M."""
    concept_id: str
    title_zh: str
    title_en: str
    target_problem_id: str
    operators_used: List[str]
    space_L_intuition: str
    space_A_functorial_signature: str
    lean4_structure_name: str
    lean4_file_anchor: str
    transportable_domains: Tuple[str, str]


@dataclass
class RazorVerdict:
    """Output of Tool 3: Wittgenstein Razor evaluation on <0.1s micro toy worlds."""
    concept_id: str
    is_genuine_concept: bool
    quus_trap_caught: str
    counterfeit_separated_on_toy_world: bool
    prior_rule_complexity_tokens: int
    new_concept_complexity_tokens: int
    compression_ratio: float
    transportable_domain_count: int
    verdict_summary: str
    details: Dict = field(default_factory=dict)

    def to_dict(self) -> Dict:
        return asdict(self)
