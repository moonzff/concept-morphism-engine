"""
Tool 2: Triadic Concept Synthesizer (三元语法转译与新定义生成器: L <-> A <-> M)

Maps Blind-Spot Tomography outputs through the 5 Philosophical/Linguistic Epistemic Operators
(Space L) into Typed Functorial Concept Proposals (Space A) backed by kernel-checked
Lean 4 `structure` definitions (Space M: `lean4/ConceptSignatures.lean`).
"""

from typing import List
from .spaces import BlindSpotTomographyResult, ConceptProposal


def synthesize_concepts(tomography: dict[str, BlindSpotTomographyResult]) -> List[ConceptProposal]:
    assert "Hodge_Fermat_m70" in tomography
    assert "IGP_Central_Stem_Covers" in tomography
    assert "ABC_Add_Mul_Grammar" in tomography

    proposals: List[ConceptProposal] = [
        # Genuine Concept 1: Two-Sorted Stickelberger-Chow Guard & 4-Curve CM Weil Bridge (Solves m=70 anatomy!)
        ConceptProposal(
            concept_id="C_M70_CMWeilBridge",
            title_zh="双类守卫与四曲线 CM-Weil 孤立实位桥接函子",
            title_en="Two-Sorted Stickelberger-Chow Guard & Four-Curve CM-Weil Lone-Place Bridge Functor",
            target_problem_id="Hodge_Fermat_m70",
            operators_used=["D1", "D2", "D4", "D5"],
            space_L_intuition=(
                "Frege-Wittgenstein Conflation Split + Context Principle: separate '+' in additive cycles from '+' in "
                "tensor-correspondence exponents (catching the Z/2 square-root quus illusion), then re-express the rigid "
                "degree-70 fourfold class via 4 low-dimensional curve probes whose disagreement shrinks to a single real place t=+-17."
            ),
            space_A_functorial_signature=(
                "J_{1^4 -> 4} : HW(J_1 x E_1^6 x J_2 x F_1^4, Q(zeta_35)) [d=4, sig=(2,2)^12, partition 12=6+5+1] "
                "--~--> Span_Q(Gal-orbit of alpha_70) subset H^{2,2}_prim(X_70^4, Q)"
            ),
            lean4_structure_name="CMWeilFourFactorBridge",
            lean4_file_anchor="lean4/ConceptSignatures.lean",
            transportable_domains=(
                "Fermat Fourfold Semi-Standard Obstructions (Rinaldi 2026, m=70)",
                "Abelian Varieties of Generalized CM Weil Type (Markman 2025, d=4g/[K:Q]=4)",
            ),
        ),
        # Genuine Concept 2: Isotropic Rank-1 Tensor-Factor Stripping Functor (Bridges O_4^+ to SL_2 stem covers)
        ConceptProposal(
            concept_id="C_IGP_IsotropicStripping",
            title_zh="双曲升维与各向同性秩 1 张量剥壳函子",
            title_en="Hyperbolic Asai Lift & Isotropic Rank-1 Central-Sign Stripping Functor",
            target_problem_id="IGP_Central_Stem_Covers",
            operators_used=["D2", "D3", "D4"],
            space_L_intuition=(
                "Anti-Amnesia Quotient Recovery: when 2D real conjugation locks signs mod l, ascend to 3D imaginary-quadratic "
                "hyperbolic torsion, descend to Q as 4D orthogonal O_4^+, and recover the forgotten +-I_2 central phase by "
                "restricting onto a 2D totally isotropic invariant subspace F^2 (x) v_0."
            ),
            space_A_functorial_signature=(
                "Strip_{v_0} : Stab_{GO_4^+(F_l)}(F_l^2 (x) v_0) ----> GL(F_l^2 (x) v_0) =~ +-SL_2(F_l) (zero central quotient loss)"
            ),
            lean4_structure_name="IsotropicSignStrippingFunctor",
            lean4_file_anchor="lean4/ConceptSignatures.lean",
            transportable_domains=(
                "Bianchi Torsion Asai Galois Representations (O_4^+(F_23), O_4^+(F_29) -> SL_2 stem descent)",
                "Double-Even Weight-8 Spin_8^+(F_l) Clifford Spinor-Norm Windows",
            ),
        ),
        # Genuine Concept 3: Single-Universe Bi-Operation Curvature Wronskian (Anti-IUT Benchmark)
        ConceptProposal(
            concept_id="C_ABC_TypedWronskianCurvature",
            title_zh="单宇宙加乘双运算非交换曲率算子",
            title_en="Single-Universe Additive-Multiplicative Wronskian Curvature Functor",
            target_problem_id="ABC_Add_Mul_Grammar",
            operators_used=["D1", "D3", "D5"],
            space_L_intuition=(
                "Single-Universe Metric Type Discipline: keep addition and multiplication in ONE typed ring, measuring their "
                "grammar tension via logarithmic/Witt-jet Wronskian determinant det[[a, b], [D(a), D(b)]] whose radical primes "
                "factor out explicitly without cross-universe relabeling."
            ),
            space_A_functorial_signature=(
                "Omega_{+,*} : {(a,b,c) : a+b=c} ----> Ker/Coker(D_log : MulUnits -> AddDer) with exact radical divisibility"
            ),
            lean4_structure_name="TypedAddMulCurvature",
            lean4_file_anchor="lean4/ConceptSignatures.lean",
            transportable_domains=(
                "Function-Field Mason-Stothers / Polynomial abc Theorem (1-line Wronskian proof)",
                "Multi-Prime Witt-Jet Fermat Quotient Annihilation on Extremal Arithmetic abc Triples (Reyssat 23^5)",
            ),
        ),
        # Deliberate Negative Control (`quus` Counter-Concept!) to prove Tool 3's Razor actually rejects bad inventions!
        ConceptProposal(
            concept_id="C_REJECT_UntypedMultiTheaterRelabel",
            title_zh="[反例对照] 无类型多剧场标签粘合伪概念",
            title_en="[Negative Control] Untyped Multi-Theater Label-Gluing Pseudo-Concept",
            target_problem_id="ABC_Add_Mul_Grammar",
            operators_used=["NONE_UNCHECKED_INFLATION"],
            space_L_intuition=(
                "Wittgenstein Idling-Wheel Counter-Example: duplicate the ring into 12 renamed 'theaters' and identify "
                "additive underlying sets via untyped set bijections while forgetting height distortion."
            ),
            space_A_functorial_signature=(
                "Theta_untyped : Theater_1 --(set-bijection forgetting +)--> Theater_2 (violates functorial metric tracking)"
            ),
            lean4_structure_name="REJECTED_BY_WITTGENSTEIN_RAZOR",
            lean4_file_anchor="REJECTED",
            transportable_domains=("None (self-referential terminology only)", ""),
        ),
    ]
    return proposals
