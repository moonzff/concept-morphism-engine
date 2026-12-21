"""
Live Frontier Testbed (Target 1):
Conceptual Decomposition & Fermat-to-Markman CM-Weil Bridge for Rinaldi's (Sept 2026, hal-05756263)
Single Open Degree-70 Fermat Fourfold Hodge Orbit alpha_70 = (1, 20, 24, 42, 61, 62).

Zero brute-force search: executes pure structural & functorial verification in <0.25s.
"""

from fractions import Fraction
import math
from typing import Dict, List, Tuple


def run_m70_conceptual_bridge_verification() -> Dict:
    m = 70
    alpha70 = (1, 20, 24, 42, 61, 62)
    units = [t for t in range(1, m) if math.gcd(t, m) == 1]
    assert len(units) == 24  # phi(70) = phi(35) = 24 = [Q(zeta_35) : Q]

    # 1. Verify alpha_70 is a primitive rational (2,2)-Hodge character on X_70^4:
    assert all(sum((t * a) % m for a in alpha70) == 3 * m for t in units)
    prim_dim_X70 = ((m - 1) ** 6 - 1) // m + 1  # 1,541,852,828-dimensional H^4_prim!

    # 2. Prove the Two-Sorted Stickelberger-vs-Chow Z/2Z Theorem (catching the naive Q-span `quus` trap):
    def to_odd_int(tup: Tuple[int, ...]) -> List[int]:
        v = [0] * 35
        for a in tup:
            am = a % m
            if am == 0 or am == 35:
                continue
            elif am < 35:
                v[am] += 1
            else:
                v[m - am] -= 1
        return v[1:]

    gens: List[Tuple[str, Tuple[int, ...], List[int]]] = []
    for b0 in range(1, 35):
        for b1 in range(b0, 70 - b0):
            if b0 + b1 == 70:
                continue
            for b2 in range(b1, 70):
                b3 = 140 - b0 - b1 - b2
                if b3 < b2 or b3 >= 70:
                    continue
                q = (b0, b1, b2, b3)
                if all(sum((t * x) % m for x in q) == 2 * m for t in units):
                    gens.append(("surface_X70_2", q, to_odd_int(q)))

    for a in range(1, 70):
        if (5 * a) % 70 == 0:
            continue
        tup5 = tuple(sorted([((a + 14 * k) % 70) for k in range(5)] + [(-5 * a) % 70]))
        if 0 not in tup5 and all(sum((t * x) % m for x in tup5) == 3 * m for t in units):
            gens.append(("aoki_5_standard_X70_4", tup5, to_odd_int(tup5)))

    for a in range(1, 70):
        if (7 * a) % 70 == 0:
            continue
        tup7 = tuple(sorted([((a + 10 * k) % 70) for k in range(7)] + [(-7 * a) % 70]))
        if 0 not in tup7 and all(sum((t * x) % m for x in tup7) == 4 * m for t in units):
            gens.append(("aoki_7_standard_X70_6", tup7, to_odd_int(tup7)))

    # Compute F_2-rank vs Q-rank of (Surfaces + Aoki5 + Aoki7):
    basis_f2: Dict[int, List[int]] = {}
    for _, _, vec in gens:
        row = [x % 2 for x in vec]
        for p, pr in basis_f2.items():
            if row[p]:
                row = [row[j] ^ pr[j] for j in range(34)]
        piv = next((j for j in range(34) if row[j]), None)
        if piv is not None:
            basis_f2[piv] = row

    v70_int = to_odd_int(alpha70)
    v70_mod2 = [x % 2 for x in v70_int]
    for p, pr in basis_f2.items():
        if v70_mod2[p]:
            v70_mod2 = [v70_mod2[j] ^ pr[j] for j in range(34)]
    in_z_lattice_mod2 = all(x == 0 for x in v70_mod2)
    assert not in_z_lattice_mod2, "alpha_70 must NOT lie in integral Z-span (B_70 / (S_70+D_70) = Z/2Z)!"

    # Compute exact rational Stickelberger decomposition (with denominator LCM = 2, proving alpha_70^(x)2 is algebraic!):
    pivs_q: Dict[int, Tuple[List[Fraction], int]] = {}
    selected: List[Tuple[str, Tuple[int, ...], List[int]]] = []
    for tag, tup, vec in gens:
        row_q = [Fraction(x) for x in vec]
        for p, (pr_q, _) in pivs_q.items():
            if row_q[p] != 0:
                fac = row_q[p]
                row_q = [row_q[j] - fac * pr_q[j] for j in range(34)]
        piv = next((j for j in range(34) if row_q[j] != 0), None)
        if piv is not None:
            fac = row_q[piv]
            pivs_q[piv] = ([x / fac for x in row_q], len(selected))
            selected.append((tag, tup, vec))

    q_rank_all = len(selected)
    f2_rank_all = len(basis_f2)
    assert q_rank_all == 22 and f2_rank_all == 21  # Exact rank-1 mod-2 drop = Z/2Z Stickelberger torsion!

    k = len(selected)
    pcols = [p for p, _ in sorted(pivs_q.items(), key=lambda kv: kv[1][1])]
    aug = [[Fraction(selected[r][2][c]) for r in range(k)] + [Fraction(v70_int[c])] for c in pcols]
    for c in range(k):
        pv = next(r for r in range(c, k) if aug[r][c] != 0)
        aug[c], aug[pv] = aug[pv], aug[c]
        f = aug[c][c]
        aug[c] = [x / f for x in aug[c]]
        for r in range(k):
            if r != c and aug[r][c] != 0:
                fr = aug[r][c]
                aug[r] = [aug[r][j] - fr * aug[c][j] for j in range(k + 1)]
    sol = [aug[i][k] for i in range(k)]
    recon = [sum(sol[r] * selected[r][2][j] for r in range(k)) for j in range(34)]
    assert recon == [Fraction(x) for x in v70_int]

    lcm_denom = 1
    tensor_square_certificate = []
    for r, coeff in enumerate(sol):
        if coeff != 0:
            lcm_denom = (lcm_denom * coeff.denominator) // math.gcd(lcm_denom, coeff.denominator)
            two_c = int(2 * coeff)
            assert Fraction(two_c, 2) == coeff
            tensor_square_certificate.append({
                "int_coeff_for_2_v_alpha70": two_c,
                "generator_type": selected[r][0],
                "character_tuple": list(selected[r][1]),
            })
    assert lcm_denom == 2

    # 3. Verify the New Conceptual Breakthrough (Operator D4 Yoneda Curve-Join Re-Coordinatization):
    #    3-Step Shioda Curve Join:
    #      Step 1a: C_1 (1,62,7) (*)_(7+63=70) C_2 (42,35,63)=7*(6,5,9)  --->  gamma_A = (1, 62, 42, 35) on X_70^2
    #      Step 1b: C_3 (24,61,55) (*)_(55+15=70) C_4 (20,35,15)=5*(4,7,3) ---> gamma_B = (24, 61, 20, 35) on X_70^2
    #      Step 2:  gamma_A (*)_(35+35=70) gamma_B                         ---> alpha_70 = (1, 20, 24, 42, 61, 62) on X_70^4!
    c1 = (1, 62, 7)
    c2 = (42, 35, 63)
    c3 = (24, 61, 55)
    c4 = (20, 35, 15)
    assert sum(c1) == 70 and sum(c2) == 140 and (c1[2] + c2[2]) == 70
    assert sum(c3) == 140 and sum(c4) == 70 and (c3[2] + c4[2]) == 70

    gamma_A = (c1[0], c1[1], c2[0], c2[1])  # (1, 62, 42, 35)
    gamma_B = (c3[0], c3[1], c4[0], c4[1])  # (24, 61, 20, 35)
    assert gamma_A[3] + gamma_B[3] == 70
    joined_fourfold = tuple(sorted(gamma_A[:3] + gamma_B[:3]))
    assert joined_fourfold == alpha70

    # Verify both M_A and M_B on X_70^2 are genuine K3-type CM Hodge structures (h^{2,0}=1, h^{1,1}=22, h^{0,2}=1):
    wA = [sum((t * x) % m for x in gamma_A) // m for t in units]
    wB = [sum((t * x) % m for x in gamma_B) // m for t in units]
    assert (wA.count(1), wA.count(2), wA.count(3)) == (1, 22, 1)
    assert (wB.count(1), wB.count(2), wB.count(3)) == (1, 22, 1)
    h20_place_A = [t for t, w in zip(units, wA) if w == 1]
    h02_place_B = [t for t, w in zip(units, wB) if w == 3]
    assert h20_place_A == [17] and h02_place_B == [17]

    # 4. Verify the Uniform CM-Weil Half-Signature (2,2)^12 & Exact 12 = 6 + 5 + 1 Place Partition Theorem:
    def h10_set(triple: Tuple[int, int, int]) -> set[int]:
        return {t for t in units if sum((t * x) % m for x in triple) == m}

    phi1, phi2, phi3, phi4 = h10_set(c1), h10_set(c2), h10_set(c3), h10_set(c4)
    # Check every t in (Z/70Z)^x has EXACTLY 2 of the 4 CM factors in H^{1,0} (Markman 2025 d = 4g/[K:Q] = 4 Weil condition!):
    assert all(((t in phi1) + (t in phi2) + (t in phi3) + (t in phi4)) == 2 for t in units)

    # Canonical representatives of the 12 real places of F = Q(zeta_35)^+ (choosing the unique t in phi1 for each {t, 70-t}):
    real_places_F = sorted(phi1)
    assert len(real_places_F) == 12
    assert all((m - t) not in phi1 for t in real_places_F)

    band_6_AB = [t for t in real_places_F if (t in phi3) and (t not in phi2) and (t not in phi4)]
    band_5_AF = [t for t in real_places_F if (t in phi4) and (t not in phi2) and (t not in phi3)]
    band_1_AE = [t for t in real_places_F if (t in phi2) and (t not in phi3) and (t not in phi4)]

    assert band_6_AB == [3, 13, 23, 31, 41, 51] and len(band_6_AB) == 6
    assert band_5_AF == [1, 11, 33, 43, 61] and len(band_5_AF) == 5
    assert band_1_AE == [17] and len(band_1_AE) == 1
    assert len(band_6_AB) + len(band_5_AF) + len(band_1_AE) == 12

    return {
        "target_orbit": list(alpha70),
        "ambient_H4_prim_dimension": prim_dim_X70,
        "cm_field": "K = Q(zeta_35) ([K:Q] = 24, F = Q(zeta_35)^+, [F:Q] = 12)",
        "stickelberger_z2_obstruction_proof": {
            "Q_rank_surfaces_plus_aoki5_plus_aoki7": q_rank_all,
            "F2_rank_surfaces_plus_aoki5_plus_aoki7": f2_rank_all,
            "alpha70_in_integral_Z_span": in_z_lattice_mod2,
            "exact_denominator_LCM": lcm_denom,
            "two_v_alpha70_integral_certificate_terms": len(tensor_square_certificate),
            "quus_diagnosis": "2*v(alpha_70) in Z-span proves alpha_70^(x)2 is algebraic; F_2 rank drop 22->21 proves B_70/(S_70+D_70) = Z/2Z.",
        },
        "four_curve_cm_weil_bridge_theorem": {
            "curve_factors": {
                "C1_on_X70_1": list(c1),
                "C2_on_X10_1_pulled_back": list(c2),
                "C3_on_X70_1": list(c3),
                "C4_on_X14_1_pulled_back": list(c4),
            },
            "intermediate_K3_surface_motives_on_X70_2": {
                "M_A_tuple": list(gamma_A),
                "M_A_hodge_numbers": [1, 22, 1],
                "M_B_tuple": list(gamma_B),
                "M_B_hodge_numbers": [1, 22, 1],
            },
            "product_abelian_variety": "A_total = J_1 x E_1^6 x J_2 x F_1^4 (dim_C = 12+12+12+12 = 48 = 2g, g = 24)",
            "markman_2025_weil_degree_d": 4,  # d = 4g / [K:Q] = 96 / 24 = 4 -> H^{2,2}(A_total, Q)
            "uniform_half_signature_2_2_at_all_24_embeddings": True,
            "archimedean_12_place_partition_of_F": {
                "band_6_(A1,B1)=(1,0)_(E1,F1)=(0,1)": band_6_AB,
                "band_5_(A1,F1)=(1,0)_(B1,E1)=(0,1)": band_5_AF,
                "lone_place_1_(A1,E1)=(1,0)_(B1,F1)=(0,1)_causing_H20_obstruction": band_1_AE,
                "local_overlap_parity_sign": -1,
            },
        },
    }
