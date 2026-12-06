# Generalized Polygon

Area `PaperLib.Geometry.GeneralizedPolygon` of DeepMind's PaperLib: 12 modules, 335 public theorems, 308 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 100 | Thick Generalized Polygons, Low-Gonality Equivalences, and Even-Gonality Cardinalities |
| `ClassicalExistence` | 13 | Tits's Classical Generalized Hexagons, Ree–Tits Octagons, and Extremal Bipartite Levi Graphs |
| `FeitHigman` | 43 | Feit–Higman Square Conditions, Bose–Mesner Annihilation, and Base Realizations |
| `RankTwoBuilding` | 10 | Generalized Polygons from Rank-Two Spherical Tits Systems |
| `RankTwoSplit` | 17 | Split Rank-Two $(B, N)$-Pairs Over Arbitrary Fields |
| `ReeOctagonBruhat` | 3 | Rank-One Bruhat Decompositions for the Ree–Tits `²F₄` Octagon |
| `ReeOctagonRoots` | 37 | Ree–Tits `²F₄` Root Upper-Triangularity, Self-Conjugation, and Chevalley Commutators |
| `ReeOctagonWeyl` | 35 | Ree–Tits `²F₄` Weyl Generators, Torus, and Positive Root Maps |
| `ReeTitsOctagon` | 1 | Ree–Tits Generalized Octagons |
| `TwistedTriality` | 1 | Tits's Twisted Triality Generalized Hexagons |
| `TwistedTrialityRoots` | 23 | D₄ Triality Positive Root Subgroups and Chevalley Relations |
| `TwistedTrialityWeyl` | 52 | D₄ Triality Weyl Generators and Root Maps |

### Thick Generalized Polygons, Low-Gonality Equivalences, and Even-Gonality Cardinalities

`PaperLib.Geometry.GeneralizedPolygon.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeneralizedPolygon/Basic.lean) · 100 public theorems · 14 definitions · 1,435 lines

Bipartite Levi-graph theory of thick generalized `n`-gons (`Configuration.IsGeneralizedPolygon`, `3 ≤ n`) over arbitrary configurations `(P, L)` with `[Membership P L]`, equivalences at `n = 3` and `n = 4`, finite `[Nontrivial]` separating witnesses, and finiteness, distance-sphere counts, and closed point/line cardinalities for even gonality `n = 2 * m` (`Configuration.HasPolygonOrder`).

**Main declarations**

- `Configuration.IsGeneralizedPolygon`, `Configuration.isGeneralizedPolygon_iff`, `Configuration.IsGeneralizedHexagon`, `Configuration.IsGeneralizedOctagon`.
- `Configuration.colorable_two_leviGraph`, `Configuration.dualLeviGraphIso`, `Configuration.partialLinear_iff_four_lt_egirth_leviGraph`, `Configuration.partialLinear_iff_six_le_egirth_leviGraph`, `Configuration.IsGeneralizedPolygon.instPartialLinear`, `Configuration.IsGeneralizedPolygon.instNondegenerate`, `Configuration.Dual.instIsGeneralizedPolygon`, `Configuration.Iso.isGeneralizedPolygon_iff`.
- `Configuration.IsGeneralizedPolygon.toProjectivePlane`, `Configuration.ProjectivePlane.isGeneralizedPolygon_three`, `Configuration.isGeneralizedPolygon_three_iff`, `Configuration.IsGeneralizedPolygon.isGeneralizedQuadrangle`, `Configuration.IsGeneralizedQuadrangle.isGeneralizedPolygon_four`, `Configuration.isGeneralizedPolygon_four_iff`.
- `Configuration.CompleteThreeLine`, `Configuration.completeThree_separating_witness`, `Configuration.ThinTriangleLine`, `Configuration.thinTriangle_separating_witness`, `Configuration.DisjointTwoFano`, `Configuration.disjointTwoFano_separating_witness`.
- `Configuration.HasPolygonOrder`, `Configuration.leviSphere`, `Configuration.existsUnique_adj_mem_leviSphere_sub_one`, `Configuration.not_adj_of_mem_leviSphere`, `Configuration.ncard_leviSphere_odd`, `Configuration.ncard_leviSphere_even`, `Configuration.ncard_leviSphere_two_mul`, `Configuration.natCard_points_of_even`, `Configuration.natCard_lines_of_even`.

**Literature-linked results**

- *theorem, exact match* — Two-colorability, diameter-n and girth-2n Levi-graph equivalences, low-gonality projective/quadrangle characterizations, and closed point/line cardinalities for even gonality. (100 declarations; Feit & Higman 1964; Tits 1974; Tits 1959)

**Sources**: [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Feit & Higman 1964](https://doi.org/10.1016/0021-8693(64)90028-6), *The nonexistence of certain generalized polygons*; [Tits 1974](https://doi.org/10.1007/978-3-540-38349-9), *Buildings of Spherical Type and Finite BN-Pairs*; [Tits 1959](https://doi.org/10.1007/bf02684706), *Sur la trialité et certains groupes qui s'en déduisent*


### Tits's Classical Generalized Hexagons, Ree–Tits Octagons, and Extremal Bipartite Levi Graphs

`PaperLib.Geometry.GeneralizedPolygon.ClassicalExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeneralizedPolygon/ClassicalExistence.lean) · 13 public theorems · 0 definitions · 286 lines

This module proves under standard Lean axioms the existence of Tits's classical finite thick twisted triality generalized hexagons (`T(q, q ^ 3)` of order `(q, q ^ 3)` for every prime power `q`) and Ree–Tits generalized octagons (`O(2 ^ (2 * e + 1))` of order `(2 ^ (2 * e + 1), 2 ^ (4 * e + 2))` for every `e : ℕ`), derives their duals, point/line cardinalities, the prime-power octagon `(q, q ^ 2)` existence criterion, and extremal biregular bipartite Levi incidence graphs of extended girths `12` and `16`, and records low-gonality base cases (`n = 3` Fano plane, `n = 4` symplectic quadrangle `W(2)`) and hypothesis-sharpness exclusions (`q < 2`).

**Main declarations**

- `Configuration.fano_exists_generalizedPolygon_three`, `Configuration.symplecticTwo_exists_generalizedPolygon_four`, `Configuration.not_exists_hasPolygonOrder_of_lt_two`: classical base cases (`n = 3` Fano plane, `n = 4` symplectic quadrangle `W(2)`) and sharpness of `IsPrimePow q` (`q < 2` exclusion).
- `Configuration.tits_exists_twistedTrialityHexagon`, `Configuration.tits_exists_reeTitsOctagon`: unconditional existence theorems for the twisted triality hexagons `T(q, q ^ 3)` and Ree–Tits octagons `O(2 ^ (2 * e + 1))` proved from `TwistedTriality` and `ReeTitsOctagon`.
- `Configuration.tits_exists_twistedTrialityHexagon_dual`, `Configuration.tits_exists_reeTitsOctagon_dual`, `Configuration.tits_exists_reeTitsOctagon_sq`, `Configuration.tits_exists_twistedTrialityHexagon_card`, `Configuration.tits_exists_reeTitsOctagon_card`: duals and closed point/line cardinality packages.
- `Configuration.exists_isGeneralizedPolygon_eight_sq_iff`, `Configuration.exists_bipartite_egirth_twelve_of_isPrimePow`, `Configuration.exists_bipartite_egirth_sixteen_two_pow`: prime-power `(q, q ^ 2)` octagon existence equivalence and extremal biregular bipartite Levi incidence graphs of extended girths `12` and `16`.

**Literature-linked results**

- *theorem, exact match* — Existence of Tits's twisted triality hexagons T(q, q^3) and Ree-Tits octagons O(2^{2e+1}), duality, point/line counts, prime-power octagon characterization, and extremal Levi graphs. (13 declarations; Tits 1959; Tits 1983; Ree 1961; Feit & Higman 1964)

**Sources**: [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Tits 1959](https://doi.org/10.1007/bf02684706), *Sur la trialité et certains groupes qui s'en déduisent*; [Tits 1983](https://doi.org/10.2307/2374268), *Moufang Octagons and the Ree Groups of Type 2 F 4*; [Ree 1961](https://doi.org/10.2307/2372886), *A Family of Simple Groups Associated with the Simple Lie Algebra of Type (F 4 )*; [Feit & Higman 1964](https://doi.org/10.1016/0021-8693(64)90028-6), *The nonexistence of certain generalized polygons*


### Feit–Higman Square Conditions, Bose–Mesner Annihilation, and Base Realizations

`PaperLib.Geometry.GeneralizedPolygon.FeitHigman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeneralizedPolygon/FeitHigman.lean) · 43 public theorems · 2 definitions · 1,456 lines

Bose–Mesner point distance matrices `Configuration.pointDistMatrix` and point-collinearity matrix `Configuration.pointCollinearityMatrix` for thick generalized `(2 * m)`-gons (`m ∈ {3, 4}`) of polygon order `(s, t)`, polynomial annihilation identities, Feit–Higman square conditions `IsSquare (s * t)` (`n = 6`) and `IsSquare (2 * s * t)` (`n = 8`) via idempotent projection trace integrality, odd-`2`-power restriction `q = 2 ^ (2 * e + 1)` for prime-power octagons of order `(q, q ^ 2)`, and standard Lean axioms finite base realizations at `n = 3` and `n = 4`.

**Main declarations**

- `Configuration.pointDistMatrix`, `Configuration.pointCollinearityMatrix`, `Configuration.sum_pointDistMatrix_eq_of`, `Configuration.trace_pointDistMatrix_of_pos`.
- `Configuration.pointCollinearityMatrix_mul_allOnes`, `Configuration.allOnes_mul_pointCollinearityMatrix`, `Configuration.sq_pointCollinearityMatrix`, `Configuration.pointCollinearityMatrix_mul_pointDistMatrix_two_of_six`, `Configuration.boseMesner_annihilation_of_six`, `Configuration.pointCollinearityMatrix_mul_pointDistMatrix_two_of_eight`, `Configuration.pointCollinearityMatrix_mul_pointDistMatrix_three_of_eight`, `Configuration.boseMesner_annihilation_of_eight`.
- `Configuration.IsGeneralizedPolygon.isSquare_mul_of_six`, `Configuration.IsGeneralizedPolygon.isSquare_two_mul_of_eight`, `Configuration.exists_odd_two_pow_of_isGeneralizedPolygon_eight`, `Configuration.not_exists_isGeneralizedPolygon_six_two_three`, `Configuration.not_exists_isGeneralizedPolygon_eight_three_nine`, `Configuration.not_exists_isGeneralizedPolygon_eight_four_sixteen`.
- `Configuration.exists_isGeneralizedPolygon_three_of_isPrimePow`, `Configuration.exists_isGeneralizedPolygon_four_two`, `Configuration.exists_isGeneralizedPolygon_four_of_odd_prime`.

**Literature-linked results**

- *theorem, exact match* — Bose-Mesner polynomial annihilation, idempotent trace integrality, Feit-Higman square conditions s*t = square (n = 6) and 2*s*t = square (n = 8), and odd-2-power octagon restriction. (43 declarations; Feit & Higman 1964; Tits 1974)

**Sources**: [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Feit & Higman 1964](https://doi.org/10.1016/0021-8693(64)90028-6), *The nonexistence of certain generalized polygons*; [Tits 1974](https://doi.org/10.1007/978-3-540-38349-9), *Buildings of Spherical Type and Finite BN-Pairs*


### Generalized Polygons from Rank-Two Spherical Tits Systems

`PaperLib.Geometry.GeneralizedPolygon.RankTwoBuilding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeneralizedPolygon/RankTwoBuilding.lean) · 10 public theorems · 11 definitions · 1,253 lines

Given a Tits system `T : TauCeti.TitsSystem G` of rank two (`s₁ ≠ s₂`, `∀ s, s = s₁ ∨ s = s₂`) with dihedral parameter `m = orderOf ((s₁ : T.WeylGroup) * s₂) ≥ 3`, the point-line incidence configuration `(RankTwoPoint T s₁, RankTwoLine T s₁ s₂)` of maximal parabolic cosets `G / P_{s₁}` and `G / P_{s₂}` connected through chambers `G / B` has polygon order `(T.rankOneParam s₂, T.rankOneParam s₁)` whenever both rank-one parameters are positive, and forms a thick generalized `m`-gon (`Configuration.IsGeneralizedPolygon`) whenever `2 ≤ T.rankOneParam s₁` and `2 ≤ T.rankOneParam s₂`.

**Main declarations**

- `Configuration.RankTwoPoint`, `Configuration.RankTwoLine`, `Configuration.instMembershipRankTwoPointRankTwoLine`: point and line coset carriers and chamber-incidence relation for a Tits system.
- `Configuration.RankTwoPoint.pointCount_eq`, `Configuration.RankTwoPoint.lineCount_eq`, `Configuration.RankTwoPoint.hasPolygonOrder`: exact point/line fiber counts and polygon order `(T.rankOneParam s₂, T.rankOneParam s₁)`.
- `Configuration.RankTwoPoint.connected_leviGraph`, `Configuration.RankTwoPoint.ediam_leviGraph`, `Configuration.RankTwoPoint.egirth_leviGraph`, `Configuration.RankTwoPoint.isGeneralizedPolygon`: Levi incidence graph connectedness, extended diameter `m`, extended girth `2 * m`, and thick generalized `m`-gon theorem.

**Literature-linked results**

- *theorem, exact match* — Derivation of polygon order (s, t) and thick generalized m-gon axioms from a spherical Tits (B, N)-pair with dihedral Weyl group of order 2m. (10 declarations; Tits 1974; Feit & Higman 1964)

**Sources**: [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Tits 1974](https://doi.org/10.1007/978-3-540-38349-9), *Buildings of Spherical Type and Finite BN-Pairs*; [Feit & Higman 1964](https://doi.org/10.1016/0021-8693(64)90028-6), *The nonexistence of certain generalized polygons*


### Split Rank-Two $(B, N)$-Pairs Over Arbitrary Fields

`PaperLib.Geometry.GeneralizedPolygon.RankTwoSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeneralizedPolygon/RankTwoSplit.lean) · 17 public theorems · 7 definitions · 1,265 lines

Constructs rank-two spherical Tits systems (`TauCeti.TitsSystem`) and thick generalized `m`-gons (`Configuration.IsGeneralizedPolygon`) from linear monomial-and-unipotent matrix subgroups inside `GL (Fin d) K` over any nontrivial commutative ring `K` (including `𝔽₂`, where `diagonalTorus` is trivial and its normalizer equals all of `GL`).

**Main declarations**

- `Matrix.GeneralLinearGroup.monomialGroup`, `Matrix.GeneralLinearGroup.mem_monomialGroup_iff`, `Matrix.GeneralLinearGroup.mem_monomialGroup_iff_forall_row`, `Matrix.GeneralLinearGroup.diagGL_mem_monomialGroup`, `Matrix.GeneralLinearGroup.permutationGL_mem_monomialGroup`, `Matrix.GeneralLinearGroup.diagonalTorus_le_monomialGroup`, `Matrix.GeneralLinearGroup.monomialPerm`, `Matrix.GeneralLinearGroup.monomialPerm_diagGL_mul_permutationGL`, `Matrix.GeneralLinearGroup.monomialPerm_permutationGL`, `Matrix.GeneralLinearGroup.monomialPerm_diagGL`, `Matrix.GeneralLinearGroup.mem_diagonalTorus_iff_monomialPerm_eq_one`, `Matrix.GeneralLinearGroup.mem_diagonalTorus_of_mem_monomialGroup`: the monomial subgroup of `GL ι K`, its permutation homomorphism `monomialPerm` without `[Nontrivial Kˣ]`, and the diagonal intersection property `monomialGroup ⊓ upperTriangularGroup = diagonalTorus`.
- `Configuration.alternatingLeft`, `Configuration.alternatingLeft_def`, `Configuration.alternatingLeft_zero`, `Configuration.alternatingLeft_succ`, `Configuration.rankTwoSplitSubgroup`, `Configuration.rankTwoSplitSubgroup_def`, `Configuration.rankTwoSplitTitsSystemOfBorel`, `Configuration.rankTwoSplitTitsSystemOfBorel_exists_simple_pair`, `Configuration.exists_isGeneralizedPolygon_of_rankTwoSplitOfBorel`, `Configuration.rankTwoSplitTitsSystem`, `Configuration.exists_isGeneralizedPolygon_of_rankTwoSplit`: construction of a rank-two spherical Tits system of Coxeter parameter `m ≥ 3` and thick generalized `m`-gon of polygon order `(Nat.card U₂, Nat.card U₁)` from explicit generators `n₁, n₂`, torus `H₀`, and unipotent root-factorization subgroups `(U₀, U₁, U₂, U₁', U₂')`.

**Literature-linked results**

- *theorem, close match* — Verification of Bruhat decomposition, Borel intersection, and thick generalized m-gon existence for split rank-two matrix subgroups over arbitrary fields including F_2. (17 declarations; Tits 1974; Steinberg 1959; Ree 1961)

**Sources**: [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Tits 1974](https://doi.org/10.1007/978-3-540-38349-9), *Buildings of Spherical Type and Finite BN-Pairs*; [Steinberg 1959](https://doi.org/10.2140/pjm.1959.9.875), *Variations on a theme of Chevalley*; [Ree 1961](https://doi.org/10.2307/2372886), *A Family of Simple Groups Associated with the Simple Lie Algebra of Type (F 4 )*


### Rank-One Bruhat Decompositions for the Ree–Tits `²F₄` Octagon

`PaperLib.Geometry.GeneralizedPolygon.ReeOctagonBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeneralizedPolygon/ReeOctagonBruhat.lean) · 3 public theorems · 63 definitions · 996 lines

Proves non-vanishing of the Suzuki norm `a ^ 2 * θ a + a * b + θ b` for `θ (θ z) = z ^ 2` in characteristic `2`, together with the rank-one Bruhat decompositions of `reeRootZero` and `reeRootSeven` under `reeWeylOne` and `reeWeylTwo` over any field `K` of characteristic `2`.

**Main declarations**

- `Configuration.reeSuzukiNorm_ne_zero`: non-vanishing of `a ^ 2 * θ a + a * b + θ b`.
- `Configuration.reeWeylOne_bruhat`: rank-one Bruhat decomposition of `reeRootZero` under `reeWeylOne`.
- `Configuration.reeWeylTwo_bruhat`: rank-one Bruhat decomposition of `reeRootSeven` under `reeWeylTwo`.

**Literature-linked results**

- *theorem, exact match* — Non-vanishing of the characteristic-2 Suzuki-Ree norm and explicit rank-one Bruhat decompositions of the extremal Ree root subgroups under the folded Weyl generators. (3 declarations; Ree 1961; Tits 1983)

**Sources**: [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Ree 1961](https://doi.org/10.2307/2372886), *A Family of Simple Groups Associated with the Simple Lie Algebra of Type (F 4 )*; [Tits 1983](https://doi.org/10.2307/2374268), *Moufang Octagons and the Ree Groups of Type 2 F 4*


### Ree–Tits `²F₄` Root Upper-Triangularity, Self-Conjugation, and Chevalley Commutators

`PaperLib.Geometry.GeneralizedPolygon.ReeOctagonRoots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeneralizedPolygon/ReeOctagonRoots.lean) · 37 public theorems · 63 definitions · 1,378 lines

Establishes upper-triangularity for the six intermediate positive Ree root maps `reeRootOne` through `reeRootSix`, the two middle-root self-conjugation identities `n₁ R₄ n₁ = R₄` and `n₂ R₃ n₂ = R₃`, and all 29 Chevalley commutator relations (15 trivial commutations and 14 nontrivial commutator formulas) between `R₀` and `R₁..R₇` and between `R₁..R₆` and `R₇`, over any commutative `ZMod 2`-algebra `A` with Frobenius square-root endomorphism `θ : A →+* A` satisfying `∀ z, θ (θ z) = z ^ 2`.

**Main declarations**

- `Configuration.isUpperTriangular_reeRootOne`, `Configuration.isUpperTriangular_reeRootTwo`, `Configuration.isUpperTriangular_reeRootThree`, `Configuration.isUpperTriangular_reeRootFour`, `Configuration.isUpperTriangular_reeRootFive`, `Configuration.isUpperTriangular_reeRootSix`: upper-triangularity of all six intermediate positive Ree root maps.
- `Configuration.reeWeylOne_conj_reeRootFour`, `Configuration.reeWeylTwo_conj_reeRootThree`: middle-root self-conjugation identities `n₁ R₄ n₁ = R₄` and `n₂ R₃ n₂ = R₃`.
- `Configuration.reeRootZero_a_comm_reeRootOne`, `Configuration.reeRootZero_b_comm_reeRootOne`, `Configuration.reeRootZero_a_comm_reeRootTwo_b`, `Configuration.reeRootZero_b_comm_reeRootTwo_a`, `Configuration.reeRootZero_b_comm_reeRootTwo_b`, `Configuration.reeRootZero_b_comm_reeRootThree`, `Configuration.reeRootZero_a_comm_reeRootFour_a`, `Configuration.reeRootZero_a_comm_reeRootFour_b`, `Configuration.reeRootZero_b_comm_reeRootFour_a`, `Configuration.reeRootZero_b_comm_reeRootFour_b`, `Configuration.reeRootThree_comm_reeRootSeven`, `Configuration.reeRootFour_b_comm_reeRootSeven`, `Configuration.reeRootFive_comm_reeRootSeven`, `Configuration.reeRootSix_a_comm_reeRootSeven`, `Configuration.reeRootSix_b_comm_reeRootSeven`: the 15 trivial Chevalley commutations.
- `Configuration.reeRootZero_a_mul_reeRootTwo_a`, `Configuration.reeRootZero_a_mul_reeRootThree`, `Configuration.reeRootZero_b_mul_reeRootFive`, `Configuration.reeRootZero_a_mul_reeRootFive`, `Configuration.reeRootZero_b_mul_reeRootSix_b`, `Configuration.reeRootZero_b_mul_reeRootSix_a`, `Configuration.reeRootZero_a_mul_reeRootSix_b`, `Configuration.reeRootZero_a_mul_reeRootSix_a`, `Configuration.reeRootZero_b_mul_reeRootSeven`, `Configuration.reeRootZero_a_mul_reeRootSeven`, `Configuration.reeRootOne_mul_reeRootSeven`, `Configuration.reeRootTwo_b_mul_reeRootSeven`, `Configuration.reeRootTwo_a_mul_reeRootSeven`, `Configuration.reeRootFour_a_mul_reeRootSeven`: the 14 nontrivial Chevalley commutator relations.

**Literature-linked results**

- *theorem, close match* — Upper-triangularity, middle-root Weyl self-conjugation, and all 29 explicit Chevalley commutator relations for the eight positive Ree root groups in characteristic 2. (37 declarations; Ree 1961; Tits 1983)

**Sources**: [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Ree 1961](https://doi.org/10.2307/2372886), *A Family of Simple Groups Associated with the Simple Lie Algebra of Type (F 4 )*; [Tits 1983](https://doi.org/10.2307/2374268), *Moufang Octagons and the Ree Groups of Type 2 F 4*


### Ree–Tits `²F₄` Weyl Generators, Torus, and Positive Root Maps

`PaperLib.Geometry.GeneralizedPolygon.ReeOctagonWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeneralizedPolygon/ReeOctagonWeyl.lean) · 35 public theorems · 52 definitions · 1,464 lines

Constructs the folded Weyl generators `reeWeylOne` (`w₁ w₂ w₁ w₂`), `reeWeylTwo` (`w₀ w₃`), the diagonal torus `reeTorus`, and the eight positive Ree root maps `reeRootZero` through `reeRootSeven` inside `TauCeti.F4ShortRoot.PrimeField.points A` over any commutative `ZMod 2`-algebra `A`, together with the dihedral `D₁₆` relations, lower-triangular non-Borel witnesses, torus normalizations, fundamental root group laws, and torus conjugations.

**Main declarations**

- `Configuration.reeWeylOne`, `Configuration.reeWeylOne_def`, `Configuration.reeWeylTwo`, `Configuration.reeWeylTwo_def`, `Configuration.reeTorus`, `Configuration.reeTorus_def`: folded Weyl generators and diagonal torus in `TauCeti.F4ShortRoot.PrimeField.points A`.
- `Configuration.reeWeylOne_mul_self`, `Configuration.reeWeylOne_inv`, `Configuration.reeWeylTwo_mul_self`, `Configuration.reeWeylTwo_inv`, `Configuration.reeWeylOne_mul_two_pow_eight`, `Configuration.not_isUpperTriangular_reeWeyl_pow`, `Configuration.not_isUpperTriangular_reeWeyl_pow_mul_one`, `Configuration.isUpperTriangular_reeTorus`, `Configuration.reeWeylOne_conj_reeTorus`, `Configuration.reeWeylTwo_conj_reeTorus`: dihedral `D₁₆` relations, lower-triangular witnesses for all 15 non-identity Weyl elements, and torus normalizations.
- `Configuration.reeRootZero`, `Configuration.reeRootZero_def`, `Configuration.reeRootSeven`, `Configuration.reeRootSeven_def`, `Configuration.reeRootOne` through `Configuration.reeRootSix` (with `_def` lemmas), `Configuration.reeRootZero_zero`, `Configuration.reeRootZero_eq_mul_zero`, `Configuration.reeRootZero_mul`, `Configuration.reeRootZero_inv`, `Configuration.reeRootZero_entry_one_two`, `Configuration.reeRootZero_entry_one_three`, `Configuration.isUpperTriangular_reeRootZero`, `Configuration.reeTorus_conj_reeRootZero`, `Configuration.reeRootSeven_zero`, `Configuration.reeRootSeven_mul`, `Configuration.reeRootSeven_inv`, `Configuration.reeRootSeven_entry_zero_one`, `Configuration.isUpperTriangular_reeRootSeven`, `Configuration.reeTorus_conj_reeRootSeven`: the eight positive Ree root maps, fundamental group laws, entry projections, and torus actions.

**Literature-linked results**

- *theorem, close match* — Dihedral D16 presentation, torus normalizations, non-Borel lower-triangular witnesses, and fundamental root-group homomorphisms and torus conjugations. (35 declarations; Ree 1961; Tits 1983)

**Sources**: [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Ree 1961](https://doi.org/10.2307/2372886), *A Family of Simple Groups Associated with the Simple Lie Algebra of Type (F 4 )*; [Tits 1983](https://doi.org/10.2307/2374268), *Moufang Octagons and the Ree Groups of Type 2 F 4*


### Ree–Tits Generalized Octagons

`PaperLib.Geometry.GeneralizedPolygon.ReeTitsOctagon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeneralizedPolygon/ReeTitsOctagon.lean) · 1 public theorems · 17 definitions · 1,364 lines

Constructs Tits's classical finite thick generalized `8`-gons `O(2 ^ (2 * e + 1))` of polygon order `(2 ^ (2 * e + 1), 2 ^ (4 * e + 2))` for every `e : ℕ` via the Ree group `²F₄(2 ^ (2 * e + 1))` inside `TauCeti.F4ShortRoot.PrimeField.points (GaloisField 2 (2 * e + 1))` and `Configuration.exists_isGeneralizedPolygon_of_rankTwoSplitOfBorel`.

**Main declarations**

- `Configuration.exists_reeTitsOctagon`: for every `e : ℕ`, there exist finite types `P` and `L` with `[Membership P L]` forming a thick generalized `8`-gon of polygon order `(2 ^ (2 * e + 1), 2 ^ (4 * e + 2))`.

**Literature-linked results**

- *theorem, exact match* — Existence of Tits's classical finite thick generalized octagons O(2^{2e+1}) of order (2^{2e+1}, 2^{4e+2}) via the split rank-two (B, N)-pair of 2F4(2^{2e+1}). (1 declaration; Tits 1983; Ree 1961; Tits 1974)

**Sources**: [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Tits 1983](https://doi.org/10.2307/2374268), *Moufang Octagons and the Ree Groups of Type 2 F 4*; [Ree 1961](https://doi.org/10.2307/2372886), *A Family of Simple Groups Associated with the Simple Lie Algebra of Type (F 4 )*; [Tits 1974](https://doi.org/10.1007/978-3-540-38349-9), *Buildings of Spherical Type and Finite BN-Pairs*


### Tits's Twisted Triality Generalized Hexagons

`PaperLib.Geometry.GeneralizedPolygon.TwistedTriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeneralizedPolygon/TwistedTriality.lean) · 1 public theorems · 17 definitions · 1,407 lines

Constructs Tits's classical finite thick generalized `6`-gons `T(q, q ^ 3)` of polygon order `(q, q ^ 3)` for every prime power `q` via Steinberg's twisted triality group `³D₄(q)` inside `TauCeti.D4Tripled.points (GaloisField p (3 * k))` and `Configuration.exists_isGeneralizedPolygon_of_rankTwoSplit`.

**Main declarations**

- `Configuration.exists_twistedTrialityHexagon`: for every prime power `q`, there exist finite types `P` and `L` with `[Membership P L]` forming a thick generalized `6`-gon of polygon order `(q, q ^ 3)`.

**Literature-linked results**

- *theorem, exact match* — Existence of Tits's classical finite thick twisted triality generalized hexagons T(q, q^3) of order (q, q^3) for every prime power q via Steinberg's group 3D4(q). (1 declaration; Tits 1959; Steinberg 1959; Tits 1974)

**Sources**: [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Tits 1959](https://doi.org/10.1007/bf02684706), *Sur la trialité et certains groupes qui s'en déduisent*; [Steinberg 1959](https://doi.org/10.2140/pjm.1959.9.875), *Variations on a theme of Chevalley*; [Tits 1974](https://doi.org/10.1007/978-3-540-38349-9), *Buildings of Spherical Type and Finite BN-Pairs*


### D₄ Triality Positive Root Subgroups and Chevalley Relations

`PaperLib.Geometry.GeneralizedPolygon.TwistedTrialityRoots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeneralizedPolygon/TwistedTrialityRoots.lean) · 23 public theorems · 39 definitions · 1,389 lines

Develops upper-unitriangularity under `weightOrderEquiv`, explicit Weyl conjugations, and Chevalley commutator identities for the six positive root families `d4TripleRoot₀`, `d4RootX₂`, `d4TripleRoot₃`, `d4TripleRoot₄`, `d4RootX₅`, `d4RootX₆` inside `TauCeti.D4Tripled.points A` over any commutative ring `A`.

**Main declarations**

- `Configuration.d4TripleRoot₃_mem_upperUnitriangularGroup`, `Configuration.d4TripleRoot₄_mem_upperUnitriangularGroup`, `Configuration.d4RootX₅_mem_upperUnitriangularGroup`, `Configuration.d4RootX₆_mem_upperUnitriangularGroup`: upper-unitriangularity of the height `2`–`5` positive root families after reindexing by `TauCeti.D4Tripled.Generated.Positive.weightOrderEquiv`.
- `Configuration.d4TrialityWeylShort_inv_conj_d4TripleRoot₀`, `Configuration.d4TrialityWeylShort_inv_conj_d4TripleRoot₃`, `Configuration.d4TrialityWeylShort_inv_conj_d4TripleRoot₄`, `Configuration.d4TrialityWeylShort_inv_conj_d4RootX₅`, `Configuration.d4TrialityWeylShort_inv_conj_d4RootX₆`, `Configuration.d4TrialityWeylLong_inv_conj_d4RootX₂`, `Configuration.d4TrialityWeylLong_inv_conj_d4TripleRoot₃`, `Configuration.d4TrialityWeylLong_inv_conj_d4TripleRoot₄`, `Configuration.d4TrialityWeylLong_inv_conj_d4RootX₅`, `Configuration.d4TrialityWeylLong_inv_conj_d4RootX₆`: explicit conjugation actions of `d4TrialityWeylShort` and `d4TrialityWeylLong` on the six positive root families.
- `Configuration.d4TripleRoot₀_comm_d4RootX₅`, `Configuration.d4TripleRoot₀_comm_d4RootX₆`, `Configuration.d4RootX₂_comm_d4TripleRoot₃`, `Configuration.d4RootX₂_comm_d4TripleRoot₄`, `Configuration.d4RootX₂_comm_d4RootX₆`, `Configuration.d4RootX₂_mul_d4RootX₅_mul_neg`, `Configuration.d4TripleRoot₀_mul_d4TripleRoot₄_mul_neg`, `Configuration.d4TripleRoot₀_mul_d4TripleRoot₃_mul_neg`, `Configuration.d4TripleRoot₀_mul_d4RootX₂_mul_neg`: exact Chevalley commutation and commutator formulas for the `³D₄` folding.

**Literature-linked results**

- *theorem, close match* — Upper-unitriangularity, Weyl conjugation identities, and explicit Chevalley commutator relations for the six triality-folded positive root subgroups of 3D4. (23 declarations; Steinberg 1959; Tits 1959)

**Sources**: [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Steinberg 1959](https://doi.org/10.2140/pjm.1959.9.875), *Variations on a theme of Chevalley*; [Tits 1959](https://doi.org/10.1007/bf02684706), *Sur la trialité et certains groupes qui s'en déduisent*


### D₄ Triality Weyl Generators and Root Maps

`PaperLib.Geometry.GeneralizedPolygon.TwistedTrialityWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeneralizedPolygon/TwistedTrialityWeyl.lean) · 52 public theorems · 23 definitions · 1,233 lines

Defines the triality-invariant Weyl generators `d4TrialityWeylLong` (`w₀ * w₂ * w₃`) and `d4TrialityWeylShort` (`w₁`) and the six positive root families `d4TripleRoot₀`, `d4RootX₂`, `d4TripleRoot₃`, `d4TripleRoot₄`, `d4RootX₅`, `d4RootX₆` inside `TauCeti.D4Tripled.points A` over any commutative ring `A` (and field `F` for Bruhat identities).

**Main declarations**

- `Configuration.d4TrialityWeylLong`, `Configuration.d4TrialityWeylLong_def`, `Configuration.d4TrialityWeylShort`, `Configuration.d4TrialityWeylShort_def`, `Configuration.d4TrialityWeylLong_mul_short_pow_six`, `Configuration.d4TrialityWeylLong_sq_eq`, `Configuration.d4TrialityWeylShort_sq_eq`, `Configuration.d4TrialityWeylLong_mem_normalizer_weightTorusPoints`, `Configuration.d4TrialityWeylShort_mem_normalizer_weightTorusPoints`, `Configuration.map_d4TrialityWeylLong`, `Configuration.map_d4TrialityWeylShort`, `Configuration.trialityPoints_d4TrialityWeylLong`, `Configuration.trialityPoints_d4TrialityWeylShort`, `Configuration.d4TrialityWeylLong_mem_monomialGroup`, `Configuration.d4TrialityWeylShort_mem_monomialGroup`, `Configuration.orderOf_monomialPerm_d4TrialityWeyl`: the two triality-invariant Weyl generators, their order-`6` dihedral relation, monomial permutations, squares, and torus normalization.
- `Configuration.d4TripleRoot₀`, `Configuration.d4TripleRoot₀_def`, `Configuration.d4TripleRoot₀_zero`, `Configuration.d4TripleRoot₀_add`, `Configuration.d4TripleRoot₀_neg`, `Configuration.d4TripleRoot₀_injective`, `Configuration.d4TripleRoot₀_mem_upperUnitriangularGroup`, `Configuration.map_d4TripleRoot₀`, `Configuration.trialityPoints_d4TripleRoot₀`, `Configuration.weightTorusPoints_conj_d4TripleRoot₀`, `Configuration.d4RootX₂`, `Configuration.d4RootX₂_def`, `Configuration.d4RootX₂_zero`, `Configuration.d4RootX₂_add`, `Configuration.d4RootX₂_neg`, `Configuration.d4RootX₂_injective`, `Configuration.d4RootX₂_mem_upperUnitriangularGroup`, `Configuration.map_d4RootX₂`, `Configuration.trialityPoints_d4RootX₂`, `Configuration.weightTorusPoints_conj_d4RootX₂`, `Configuration.d4TripleRoot₃`, `Configuration.d4TripleRoot₃_def`, `Configuration.d4TripleRoot₃_zero`, `Configuration.d4TripleRoot₃_add`, `Configuration.d4TripleRoot₃_neg`, `Configuration.d4TripleRoot₄`, `Configuration.d4TripleRoot₄_def`, `Configuration.d4TripleRoot₄_zero`, `Configuration.d4TripleRoot₄_add`, `Configuration.d4TripleRoot₄_neg`, `Configuration.d4RootX₅`, `Configuration.d4RootX₅_def`, `Configuration.d4RootX₅_zero`, `Configuration.d4RootX₅_add`, `Configuration.d4RootX₅_neg`, `Configuration.d4RootX₆`, `Configuration.d4RootX₆_def`, `Configuration.d4RootX₆_zero`, `Configuration.d4RootX₆_add`, `Configuration.d4RootX₆_neg`: the six positive root families of the `D₄` triality folding and their algebraic laws.
- `Configuration.commute_d4TrialityWeylLong_sq_d4TripleRoot₀`, `Configuration.commute_d4TrialityWeylShort_sq_d4RootX₂`, `Configuration.d4TrialityWeylLong_bruhat`, `Configuration.d4TrialityWeylShort_bruhat`: commutation with Weyl squares and rank-one Bruhat identities over any field.

**Literature-linked results**

- *theorem, close match* — Dihedral order-12 Weyl relations, additive/norm group laws of the folded D4 root maps, torus normalizations, and rank-one Bruhat decompositions over fields. (52 declarations; Steinberg 1959; Tits 1959; Tits 1974)

**Sources**: [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Steinberg 1959](https://doi.org/10.2140/pjm.1959.9.875), *Variations on a theme of Chevalley*; [Tits 1959](https://doi.org/10.1007/bf02684706), *Sur la trialité et certains groupes qui s'en déduisent*; [Tits 1974](https://doi.org/10.1007/978-3-540-38349-9), *Buildings of Spherical Type and Finite BN-Pairs*


