# Bounded Cohomology

Area `PaperLib.GroupTheory.BoundedCohomology` of DeepMind's PaperLib: 16 modules, 834 public theorems, 180 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmenableQuotient` | 41 | Amenable-Quotient Bounded Cohomology and Conjugation-Invariant Defect Exactness |
| `BavardDuality` | 12 | Bavard's Duality Theorem, Comparison Kernel Vanishing, and Free-Group Extremals |
| `Brooks` | 24 | Brooks Subword-Counting Quasimorphisms on Free Groups |
| `Cochain` | 81 | Bounded Inhomogeneous Cochains, Bounded Group Cohomology, and Gromov Seminorms |
| `CommutatorLength` | 33 | Commutator Length, Stable Commutator Length, and Odd-Power Collection |
| `Comparison` | 83 | Comparison Homomorphism, Second-Degree Defect Exact Sequence, and Amenable Vanishing |
| `HammingQuasimorphism/AlmostZero` | 29 | Almost Homomorphisms into Torsion-Free Abelian Groups and Cyclic Sharpness |
| `HammingQuasimorphism/Basic` | 50 | Hamming Quasimorphisms, Diagonal Rank Isometries, and Torsion-Free Rational Separations |
| `NonExtendable` | 31 | Non-Extendable Homogeneous Quasimorphisms and Second Real Cohomology of Free Abelian Groups |
| `PartialQuasimorphism` | 75 | Conjugation-Invariant Norms and Partial Quasimorphisms |
| `Quasimorphism` | 83 | Quasimorphisms, Defect Seminorms, and Homogenization |
| `QuasimorphismHull` | 92 | Dynamical Hulls of Quasimorphisms, Antisymmetric Discretization, and Invariant Measures |
| `Rademacher` | 62 | The Rademacher Quasimorphism on the Modular Group `PSL(2, ℤ)` |
| `RelativeBavard` | 77 | Ambient Conjugation-Invariant Quasimorphisms and Relative Bavard Duality |
| `RolliFreeProduct` | 38 | Rolli's Free Product Quasimorphism Construction |
| `WordNorm` | 23 | Quasimorphism Word-Length Bounds, Fragmentation Unboundedness, and Central Descent |

### Amenable-Quotient Bounded Cohomology and Conjugation-Invariant Defect Exactness

`PaperLib.GroupTheory.BoundedCohomology.AmenableQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/AmenableQuotient.lean) · 41 public theorems · 23 definitions · 1,218 lines

Gromov's amenable-quotient theorem in bounded cohomology (via homogeneous prism homotopies and left-invariant means on `G ⧸ N`) and conjugation-invariant degree-`2` defect exact sequences for normal subgroups `N ◁ G`.

**Main declarations**

- `groupCohomology.boundedCohomologyPullback`, `groupCohomology.hqmConjAction`, `groupCohomology.conjInvariantHQM`, `groupCohomology.hqmRestrictionMap`, `groupCohomology.boundedCohomologyConjAct`, `groupCohomology.boundedCohomologyConjInvariants`, `groupCohomology.boundedCohomologyRestriction`, `groupCohomology.boundedCohomologyRestrictionToConjInvariants`, `groupCohomology.hqmDefectMapConjInvariants`, `groupCohomology.comparisonMapConjInvariants`.
- `groupCohomology.ker_hqmDefectMapConjInvariants`, `groupCohomology.hqmDefectMapConjInvariants_injective_of_subsingleton_addHom`, `groupCohomology.range_hqmDefectMapConjInvariants_eq_ker_comparisonMap_of_vanishing_H1`, `groupCohomology.range_hqmDefectMapConjInvariants_eq_ker_comparisonMap_of_subsingleton_addHom`.
- `groupCohomology.boundedCohomologyMap_subtype_injective_of_amenable_quotient`, `groupCohomology.boundedCohomologyRestrictionToConjInvariants_injective_of_amenable_quotient`, `groupCohomology.norm_le_norm_boundedD_one`, `groupCohomology.boundedCohomologyTwoEquivConjInvariantsOfAmenableQuotient`, `groupCohomology.boundedCohomologyRestrictionToConjInvariants_two_bijective_of_amenable_quotient`, `groupCohomology.nontrivial_boundedCohomologyConjInvariants_two_freeGroup`.

**Literature-linked results**

- *theorem, exact match* — Gromov's amenable-quotient theorem proving isometric injectivity in all degrees and degree-2 bijectivity onto conjugation-invariant bounded cohomology. (7 declarations; Gromov 1982)
- *theorem, close match* — Conjugation-invariance of bounded cohomology restriction and exactness of the conjugation-invariant defect sequence in degree 2. (34 declarations; Burger & Monod 2002)

**Sources**: [Burger & Monod 2002](https://doi.org/10.1007/s00039-002-8245-9), *Continuous bounded cohomology and applications to rigidity theory*; [Gromov 1982](https://doi.org/10.5802/pmihes.3), *Volume and bounded cohomology*; [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*


### Bavard's Duality Theorem, Comparison Kernel Vanishing, and Free-Group Extremals

`PaperLib.GroupTheory.BoundedCohomology.BavardDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/BavardDuality.lean) · 12 public theorems · 6 definitions · 669 lines

Bavard's 1991 Hahn–Banach duality theorem equating stable commutator length on `[G, G]` with the normalized supremum over homogeneous quasimorphisms, extremal attainment, equivalence of `scl_G ≡ 0` with bijectivity of `addHomToHQM G` and (for `G : Type`) `ker(comp^2) = ⊥`, vanishing on discrete amenable groups, and exact extremal computation `scl_{F(α)}([a, b]) = 1 / 2` on non-abelian free groups.

**Main declarations**

- `Group.exists_extremal_homogeneousQuasimorphism_of_pos`, `Group.stableCommutatorLength_eq_sSup_defect_pos`, `Group.stableCommutatorLength_eq_half_sSup_defect_le_one`.
- `Group.IsHomogeneousQuasimorphism.forall_map_mul_iff_forall_commutator_eq_zero`, `Group.mem_range_addHomToHQM_iff_forall_commutator_eq_zero`, `Group.forall_stableCommutatorLength_eq_zero_iff`, `Group.forall_stableCommutatorLength_eq_zero_iff_bijective_addHomToHQM`, `Group.tfae_forall_stableCommutatorLength_eq_zero`, `Group.stableCommutatorLength_eq_zero_of_amenable`.
- `FreeGroup.isExtremal_quarter_homogenize_brooksCyclic`, `FreeGroup.stableCommutatorLength_commutatorElementSubgroup_of_ne`, `Group.exists_nontrivial_stableCommutatorLength_witnesses`.

**Literature-linked results**

- *theorem, exact match* — Bavard's Hahn–Banach duality formula for stable commutator length, extremal quasimorphism attainment, and equivalence of scl ≡ 0 with vanishing comparison kernel. (10 declarations; Bavard 1991)
- *theorem, exact match* — Extremality of homogenized cyclic Brooks quasimorphisms and exact evaluation scl([a, b]) = 1/2 in non-abelian free groups. (2 declarations; Calegari 2009)

**Sources**: [Bavard 1991](https://zbmath.org/?q=an:0810.20026), *Stable length of commutators*; [Calegari 2009](https://zbmath.org/?q=an:1187.20035), *scl*


### Brooks Subword-Counting Quasimorphisms on Free Groups

`PaperLib.GroupTheory.BoundedCohomology.Brooks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/Brooks.lean) · 24 public theorems · 9 definitions · 738 lines

Overlapping signed subword counts, Brooks counting quasimorphisms on arbitrary free groups, bounded defect estimates via longest-common-prefix free cancellation, and explicit homogenized and extremal four-corner Brooks quasimorphisms on non-abelian free groups.

**Main declarations**

- `FreeGroup.subwordCount`, `FreeGroup.brooksQuasimorphism`, `FreeGroup.isQuasimorphismWith_brooksQuasimorphism`, `FreeGroup.quasimorphismDefect_brooksQuasimorphism_le`.
- `FreeGroup.brooksPair`, `FreeGroup.quasimorphismDefect_brooksPair`, `FreeGroup.homogenize_brooksPair_mul`, `FreeGroup.homogenize_brooksPair_commutator`, `FreeGroup.not_forall_map_mul_homogenize_brooksPair`.
- `FreeGroup.brooksCyclic`, `FreeGroup.quasimorphismDefect_brooksCyclic`, `FreeGroup.homogenize_brooksCyclic_commutator`, `FreeGroup.quasimorphismDefect_homogenize_brooksCyclic`.

**Literature-linked results**

- *theorem, exact match* — Bounded defect estimates for Brooks counting quasimorphisms on free groups and non-triviality of homogenized Brooks pair quasimorphisms. (19 declarations; Brooks 1981)
- *theorem, close match* — Sharp defect formulas and commutator evaluations for symmetrized cyclic Brooks quasimorphisms on free groups. (5 declarations; Grigorchuk 1995)

**Sources**: [Brooks 1981](https://doi.org/10.1515/9781400881550-006), *Some Remarks on Bounded Cohomology*; [Grigorchuk 1995](https://doi.org/10.1017/cbo9780511566073.011), *Some results on bounded cohomology*; [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*


### Bounded Inhomogeneous Cochains, Bounded Group Cohomology, and Gromov Seminorms

`PaperLib.GroupTheory.BoundedCohomology.Cochain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/Cochain.lean) · 81 public theorems · 19 definitions · 963 lines

Flags: 1 formalization caveat

Bounded group cohomology in arbitrary degree `n ≥ 0` for isometric `k`-linear representations on normed modules, with its Gromov quotient seminorm, low-degree identifications, and functoriality.

**Main declarations**

- `Representation.IsIsometric`, `Representation.intUnitsSignRep`, `Representation.multiplicativeIntTwoPowRep`: isometric representations and separation witnesses.
- `groupCohomology.BoundedCochain`, `groupCohomology.BoundedCochain.ofBound`, `groupCohomology.boundedD`, `groupCohomology.boundedDCLM`: bounded cochains and differentials.
- `groupCohomology.boundedCocycles`, `groupCohomology.boundedCoboundaries`, `groupCohomology.boundedCoboundariesInCocycles`, `groupCohomology.BoundedCohomology`, `groupCohomology.boundedCohomologyπ`, `groupCohomology.gromovSeminorm`: cohomology and seminorm.
- `groupCohomology.boundedH0LinearEquiv`, `groupCohomology.boundedCocycles_one_trivial_eq_bot`, `groupCohomology.boundedCochainMap`, `groupCohomology.boundedCohomologyMap`: degrees `0`/`1` and functoriality.

**Literature-linked results**

- *theorem, close match* — Bounded differential norm bounds, d² = 0, degree-0 invariant identification, vanishing of H_b¹(G; ℝ), and contractive functoriality. (64 declarations; Ivanov 1987)
- *theorem, exact match* — Seminorm axioms, Banach-quotient closure criterion for vanishing Gromov seminorm, and norm-nonincreasing pullback functoriality. (17 declarations; Gromov 1982)

**Sources**: [Gromov 1982](https://doi.org/10.5802/pmihes.3), *Volume and bounded cohomology*; [Ivanov 1987](https://doi.org/10.1007/bf01086634), *Foundations of the theory of bounded cohomology*; [Monod 2001](https://doi.org/10.1007/b80626), *Continuous Bounded Cohomology of Locally Compact Groups*


### Commutator Length, Stable Commutator Length, and Odd-Power Collection

`PaperLib.GroupTheory.BoundedCohomology.CommutatorLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/CommutatorLength.lean) · 33 public theorems · 3 definitions · 415 lines

Commutator length and stable commutator length on the derived subgroup `[G, G]` (re-exported from `PaperLib.GroupTheory.Commutator.CommutatorLength`), Fekete convergence, functoriality, and universal odd-power commutator collection with homogeneous quasimorphism bounds.

**Main declarations**

- `Group.mem_commutator_iff_exists_list_commutator`, `Group.commutatorElementSubgroup`, `Group.mapCommutator`, `Group.tendsto_stableCommutatorLength` (building on `Group.conjCommutator`, `Group.commutatorLength`, and `Group.stableCommutatorLength` from `PaperLib.GroupTheory.Commutator.CommutatorLength`).
- `Group.oddPowCollect`, `Group.oddPowCollect_spec`, `Group.stableCommutatorLength_le_of_odd_pow_bound`, `Group.commutatorLength_commutatorElementSubgroup_odd_pow_le`, `Group.stableCommutatorLength_commutatorElementSubgroup_le`.
- `Group.IsHomogeneousQuasimorphism.abs_map_le_two_mul_commutatorLength_sub_one`, `Group.IsHomogeneousQuasimorphism.abs_map_le_two_mul_stableCommutatorLength`, `FreeGroup.commutatorLength_commutatorElementSubgroup_of_ne`.

**Literature-linked results**

- *theorem, close match* — Fekete subadditive convergence of commutator length to stable commutator length, functoriality, and elementary quasimorphism lower bounds. (26 declarations; Bavard 1991)
- *theorem, close match* — Universal odd-power commutator collection identities yielding scl([a, b]) ≤ 1/2 in arbitrary groups. (7 declarations; Calegari 2009)

**Sources**: [Calegari 2009](https://zbmath.org/?q=an:1187.20035), *scl*; [Bavard 1991](https://zbmath.org/?q=an:0810.20026), *Stable length of commutators*


### Comparison Homomorphism, Second-Degree Defect Exact Sequence, and Amenable Vanishing

`PaperLib.GroupTheory.BoundedCohomology.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/Comparison.lean) · 83 public theorems · 19 definitions · 1,048 lines

Inclusion of bounded inhomogeneous cochains into ordinary cochains induces the comparison homomorphism `H_b^n(G; V) →ₗ[k] H^n(G, V)`. In degree `2` with trivial real coefficients, its kernel is canonically `HQM(G) / Hom(G, ℝ)` with two-sided Gromov seminorm bounds. On discrete amenable groups, invariant means yield a bounded contracting homotopy in all positive degrees.

**Main declarations**

- `groupCohomology.comparisonMap`, `groupCohomology.comparisonMapZeroLinearEquiv`, `groupCohomology.hqmDefectMap`, `groupCohomology.hqmQuotientEquivKerComparison`, `groupCohomology.half_defect_le_gromovSeminorm_hqmDefectMap`, `groupCohomology.meanContractingHomotopy`, `groupCohomology.invMeanContractingHomotopy`, `groupCohomology.instSubsingletonBoundedCohomologySuccOfAmenable`, `Group.IsHomogeneousQuasimorphism.map_mul_of_amenable`, `Group.IsQuasimorphism.existsUnique_addMonoidHom_abs_sub_le_of_amenable`.

**Literature-linked results**

- *theorem, exact match* — Exactness of 0 → Hom(G, ℝ) → HQM(G) → H_b²(G; ℝ) → H²(G; ℝ), Gromov seminorm defect bounds, and nontriviality of H_b²(F₂; ℝ). (54 declarations; Bavard 1991)
- *theorem, exact match* — Johnson–Trauber–Gromov vanishing of positive-degree real bounded cohomology and triviality of homogeneous quasimorphisms on discrete amenable groups. (29 declarations; Gromov 1982)

**Sources**: [Ivanov 1987](https://doi.org/10.1007/bf01086634), *Foundations of the theory of bounded cohomology*; [Monod 2001](https://doi.org/10.1007/b80626), *Continuous Bounded Cohomology of Locally Compact Groups*; [Bavard 1991](https://zbmath.org/?q=an:0810.20026), *Stable length of commutators*; [Gromov 1982](https://doi.org/10.5802/pmihes.3), *Volume and bounded cohomology*; [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*


### Almost Homomorphisms into Torsion-Free Abelian Groups and Cyclic Sharpness

`PaperLib.GroupTheory.BoundedCohomology.HammingQuasimorphism.AlmostZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/HammingQuasimorphism/AlmostZero.lean) · 29 public theorems · 5 definitions · 954 lines

This module develops the quantitative stability theory of almost homomorphisms from finite abelian groups into torsion-free abelian groups: zero sets and (restricted) additive defect sets, the clamped-tail staircase inequality over arbitrary linear orders and finite index sets, the quadratic lower bound on additive defect sets avoiding a forbidden sum locus, and exact cyclic sharpness witnesses (along with a `ZMod 2` torsion counterexample showing torsion-freeness is necessary).

**Main declarations**

- `PaperLib.AddGroup.zeroSet`, `PaperLib.AddGroup.addDefectSet`, `PaperLib.AddGroup.addDefectSetAvoid`: the zero locus, additive defect set, and sum-avoiding restricted defect set of a map `f : A → H`, with `@[simp]` membership, negation invariance, functorial postcomposition, and monotonicity APIs.
- `PaperLib.Finset.half_max_mul_add_one_le_sum_clamped`, `PaperLib.AddCommGroup.clampedStaircase_fin_le`: the clamped-tail staircase inequality over finite subsets of a linear order and over `Fin k`.
- `PaperLib.AddCommGroup.ncard_addDefectSetAvoid_ge`, `PaperLib.AddCommGroup.ncard_addDefectSet_ge`: quadratic lower bounds on `|addDefectSetAvoid f S|` and `|addDefectSet f|` for maps from a finite abelian group `A` into a torsion-free abelian group `H`.
- `PaperLib.ZMod.centeredRep`, `PaperLib.ZMod.centeredRepEven`, `PaperLib.ZMod.ncard_addDefectSet_centeredRep`, `PaperLib.ZMod.ncard_addDefectSet_centeredRep_eq_bound`, `PaperLib.ZMod.ncard_addDefectSet_centeredRepEven`, `PaperLib.ZMod.ncard_addDefectSet_centeredRepEven_eq_ceil_bound`: odd and even cyclic sharpness witnesses matching the quadratic bound (up to integer ceiling in the even case).

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Kazhdan & Ziegler 2017](https://doi.org/10.1007/s00029-017-0335-5), *Approximate cohomology*; [Gowers & Hatami 2017](https://doi.org/10.1070/sm8872), *Inverse and stability theorems for approximate representations of finite groups*


### Hamming Quasimorphisms, Diagonal Rank Isometries, and Torsion-Free Rational Separations

`PaperLib.GroupTheory.BoundedCohomology.HammingQuasimorphism.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/HammingQuasimorphism/Basic.lean) · 50 public theorems · 4 definitions · 752 lines

This module develops foundational infrastructure for Hamming-metric quasimorphisms from additive groups into finite-support coordinate spaces `ι → Q`, connecting them to matrix rank metrics on diagonal matrices, positive-characteristic / finite-exponent bounds, the open Kazhdan–Ziegler rank-quasimorphism problem (`PaperLib.Matrix.KazhdanZieglerRankQuasimorphismAt`, `PaperLib.Matrix.KazhdanZieglerRankQuasimorphism`), and rational separation of finite nonzero subsets in torsion-free abelian groups via `ℚ ⊗[ℤ] Q`.

**Main declarations**

- `PaperLib.Hamming.hammingDist_add_left`, `PaperLib.Hamming.hammingDist_add_right`, `PaperLib.Hamming.hammingNorm_nsmul_le`, `PaperLib.Hamming.hammingNorm_zsmul_le`, `PaperLib.Hamming.hammingNorm_zsmul_of_isAddTorsionFree`, `PaperLib.Hamming.hammingNorm_le_card_of_support_subset`: translation invariance, scaling bounds, torsion-free scaling invariance, and coordinate-support bounds for Hamming weight and distance.
- `PaperLib.Matrix.rank_diagonal_eq_hammingNorm`, `PaperLib.Matrix.rank_diagonal_eq_ncard`, `PaperLib.Matrix.rank_diagonal_sub_eq_hammingDist`, `PaperLib.Matrix.rank_diagonal_sub_eq_ncard`: rank-metric isometry formulas for diagonal matrices over a field.
- `PaperLib.Matrix.KazhdanZieglerRankQuasimorphismAt`, `PaperLib.Matrix.KazhdanZieglerRankQuasimorphism`, `PaperLib.Matrix.kazhdanZieglerRankQuasimorphismAt_of_le`, `PaperLib.Matrix.rank_sub_zsmul_one_eq_zero_of_rank_defect_le_zero`, `PaperLib.Matrix.exists_kazhdanZieglerRankQuasimorphismAt_zero`, `PaperLib.Matrix.kazhdanZieglerRankQuasimorphismAt_zero`, `PaperLib.Matrix.le_of_forall_rank_defect_le`, `PaperLib.Matrix.le_of_kazhdanZieglerRankQuasimorphismAt`: canonical `Prop` predicates for the open Kazhdan–Ziegler rank-quasimorphism problem together with defect monotonicity, explicit `C = 0` base case, and `c ≤ C` lower bounds.
- `PaperLib.AddGroup.IsHammingQuasimorphismWith`, `PaperLib.AddGroup.IsHammingHomApprox`: predicates for `c`-Hamming-quasimorphisms and `C`-homomorphism approximations, with `ncard` and `hammingNorm` characterizations, closure properties, coboundary estimates, the arbitrary- homomorphism lower-bound witness `PaperLib.AddGroup.exists_isHammingQuasimorphismWith_ncard_sub_hom_eq`, uniform `c ≤ C` lower bounds `PaperLib.AddGroup.le_of_forall_isHammingQuasimorphismWith_exists_homApprox`, and finite-exponent / positive-characteristic bounds.
- `PaperLib.AddCommGroup.ratTensorMk_injective`, `PaperLib.AddCommGroup.exists_addMonoidHom_rat_ne_zero`, `PaperLib.AddCommGroup.exists_addMonoidHom_rat_ne_zero_set`: injectivity of `q ↦ (1 : ℚ) ⊗ₜ[ℤ] q` and existence of additive homomorphisms `Q →+ ℚ` separating finite sets of nonzero elements in a torsion-free abelian group.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Kazhdan & Ziegler 2017](https://doi.org/10.1007/s00029-017-0335-5), *Approximate cohomology*; [Gowers & Hatami 2017](https://doi.org/10.1070/sm8872), *Inverse and stability theorems for approximate representations of finite groups*


### Non-Extendable Homogeneous Quasimorphisms and Second Real Cohomology of Free Abelian Groups

`PaperLib.GroupTheory.BoundedCohomology.NonExtendable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/NonExtendable.lean) · 31 public theorems · 13 definitions · 700 lines

Degree-`2` ordinary inflation–restriction under `Subsingleton (Additive N →+ ℝ)`, the canonical cohomological embedding `HQM(N)^G / i*(HQM(G)) →ₗ[ℝ] H²(G ⧸ N, ℝ)` across discrete amenable quotients, and the explicit computation `H²(ℤⁿ, ℝ) ≃ₗ[ℝ] ℝ^{n(n-1)/2}`.

**Main declarations**

- `groupCohomology.restrictionTwoMap`, `groupCohomology.comparisonMap_boundedCohomologyRestriction_two`, `groupCohomology.inflationTwoMap`, `groupCohomology.inflationTwoMap_injective`, `groupCohomology.range_inflationTwoMap_eq_ker_restrictionTwoMap`, `groupCohomology.inflationTwoEquivKerRestriction`.
- `groupCohomology.nonExtendableHQMQuotient`, `groupCohomology.conjInvariantHQMToH2`, `groupCohomology.ker_conjInvariantHQMToH2`, `groupCohomology.range_conjInvariantHQMToH2`, `groupCohomology.nonExtendableHQMEquivInterRange`, `groupCohomology.nonExtendableHQMToH2Quotient`, `groupCohomology.nonExtendableHQMToH2Quotient_injective`, `groupCohomology.nonExtendableHQMToH2OfSurjective`, `groupCohomology.nonExtendableHQMToH2OfSurjective_injective`.
- `groupCohomology.freeAbelianGen`, `groupCohomology.freeAbelianBilinearCocycle`, `groupCohomology.h2FreeAbelianLinearEquiv`, `groupCohomology.instModuleFiniteH2FreeAbelian`, `groupCohomology.instModuleFreeH2FreeAbelian`, `groupCohomology.finrank_groupCohomology_two_freeAbelian`, `groupCohomology.nontrivial_groupCohomology_two_freeAbelian_two`.

**Literature-linked results**

- *theorem, close match* — Exactness of inflation-restriction in degree 2 and injectivity of transgression on non-extendable invariant homogeneous quasimorphisms under amenable quotients. (21 declarations; Burger & Monod 2002)
- *theorem, close match* — Computation dim_ℝ H²(ℤⁿ; ℝ) = n(n - 1)/2 via alternating bilinear forms on free abelian groups. (10 declarations; Weibel 1994)

**Sources**: [Burger & Monod 2002](https://doi.org/10.1007/s00039-002-8245-9), *Continuous bounded cohomology and applications to rigidity theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*


### Conjugation-Invariant Norms and Partial Quasimorphisms

`PaperLib.GroupTheory.BoundedCohomology.PartialQuasimorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/PartialQuasimorphism.lean) · 75 public theorems · 9 definitions · 940 lines

Flags: 2 formalization caveats

Conjugation-invariant norms in the sense of Burago–Ivanov–Polterovich, trivial and fragmentation norms, partial (`ν`-)quasimorphisms, semi-homogeneity, conjugation invariance of semi-homogeneous partial quasimorphisms, commutator vanishing under conjugate-commuting hypotheses, and criteria for non-extendability of partial and homogeneous quasimorphisms.

**Main declarations**

- `Group.IsConjInvariantNorm`, `Group.trivialConjInvariantNorm`, `Group.isConjInvariantNorm_trivialConjInvariantNorm`.
- `Group.IsFragmentationProd`, `Group.mem_normalClosure_iff_exists_isFragmentationProd`, `Group.fragmentationENorm`, `Group.fragmentationNorm`, `Group.isConjInvariantNorm_fragmentationNorm`, `Group.fragmentationNorm_top_eq_trivialConjInvariantNorm`.
- `Group.IsPartialQuasimorphismWith`, `Group.IsPartialQuasimorphism`, `Group.IsSemiHomogeneous`, `Group.IsQuasimorphism.isPartialQuasimorphism_trivialConjInvariantNorm_of_map_one`, `Group.IsHomogeneousQuasimorphism.isPartialQuasimorphism_trivialConjInvariantNorm`, `Group.IsPartialQuasimorphism.isQuasimorphism_of_trivialConjInvariantNorm`, `Group.not_exists_strict_partialQuasimorphism`, `Group.not_isPartialQuasimorphism_const_one`.
- `Group.IsExtendablePartialQuasimorphism`, `Group.IsPartialQuasimorphism.map_conj_of_isSemiHomogeneous`, `Group.commutator_pow_eq_of_commute_conj_inv`, `Group.commutator_pow_eq_of_commute_conj_right_inv`, `Group.commutatorLength_commutator_pow_le_one_of_commute_conj_inv`, `Group.stableCommutatorLength_commutator_eq_zero_of_commute_conj_inv`, `Group.IsPartialQuasimorphism.map_commutator_eq_zero_of_commute_conj_inv`, `Group.IsPartialQuasimorphism.map_commutator_eq_zero_of_commute_conj_right_inv`, `Group.not_isExtendablePartialQuasimorphism_of_commute_conj_inv`, `Group.not_exists_homogeneousQuasimorphism_extend_of_commute_conj_inv`.

**Literature-linked results**

- *theorem, close match* — Basic properties of conjugation-invariant and fragmentation norms and vanishing of stable commutator length on commutators supported with commuting conjugates. (45 declarations; Burago, Ivanov & Polterovich 2019)
- *theorem, close match* — Vector-space structure, conjugation invariance of semi-homogeneous partial quasimorphisms, and commutator criteria obstructing extension to homogeneous quasimorphisms. (30 declarations; Monzner, Vichery & Zapolsky 2012)

**Sources**: [Burago, Ivanov & Polterovich 2019](https://doi.org/10.2969/aspm/05210221), *Conjugation-invariant norms on groups of geometric origin*; [Monzner, Vichery & Zapolsky 2012](https://doi.org/10.3934/jmd.2012.6.205), *Partial quasimorphisms and quasistates on cotangent bundles, and symplectic homogenization*; [Calegari 2009](https://zbmath.org/?q=an:1187.20035), *scl*


### Quasimorphisms, Defect Seminorms, and Homogenization

`PaperLib.GroupTheory.BoundedCohomology.Quasimorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/Quasimorphism.lean) · 83 public theorems · 14 definitions · 866 lines

Flags: 2 formalization caveats

Real-valued quasimorphisms on groups, defect seminorms, asymptotic homogenization via Fekete's lemma, sharp defect bounds, and the canonical bounded/homogeneous direct-sum splitting.

**Main declarations**

- `Group.IsQuasimorphismWith`, `Group.IsQuasimorphism`, `Group.quasimorphismDefect`, `Group.IsPowerHomogeneous`, `Group.IsHomogeneousQuasimorphism`, `Group.quasimorphismSubmodule`, `Group.homogeneousQuasimorphismSubmodule`, `Group.homogenizeQuasimorphism`, `Group.homogenizeLinearMap`, `Group.quasimorphismDirectSumEquiv`, `Group.quasimorphismDefect_homogenizeQuasimorphism_le`.

**Literature-linked results**

- *theorem, close match* — Elementary defect inequalities, vector-space and pullback stability, and explicit non-homogeneous quasimorphism witnesses on ℤ. (56 declarations; Bavard 1991)
- *theorem, exact match* — Existence, uniqueness, defect bound D(φ̄) ≤ 2D(f), conjugation invariance, torsion vanishing, and direct-sum projection properties of homogenization. (27 declarations; Calegari 2009)

**Sources**: [Calegari 2009](https://zbmath.org/?q=an:1187.20035), *scl*; [Bavard 1991](https://zbmath.org/?q=an:0810.20026), *Stable length of commutators*; [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*


### Dynamical Hulls of Quasimorphisms, Antisymmetric Discretization, and Invariant Measures

`PaperLib.GroupTheory.BoundedCohomology.QuasimorphismHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/QuasimorphismHull.lean) · 92 public theorems · 21 definitions · 1,461 lines

Normalized real-valued maps on groups equipped with the pointwise product topology and cocycle shift action, the canonical continuous normalized evaluation cocycle, antisymmetric integer and `3ℤ`-valued quasimorphism approximations, cohomological triviality and its failure for Brooks counting quasimorphisms on non-abelian free groups, compact metrizable dynamical hulls `Group.QuasimorphismHull`, non-existence of invariant Borel probability measures on hulls of cohomologically non-trivial quasimorphisms, and equivariant joint-hull splitting homeomorphisms.

**Main declarations**

- `Group.NormalizedMap`, `Group.evalCocycle`, `Group.evalCocycle_mul`, `Group.evalCocycle_one`, `Group.continuous_evalCocycle`: normalized real-valued functions on a group with pointwise topology, `ℝ`-module structure, left group action `(g • φ) h = φ (h * g) - φ g`, and the canonical continuous normalized cocycle.
- `Group.IsAntisymmetricMap`, `Group.antisymmetricIntQuasimorphism`, `Group.antisymmetricThreeIntQuasimorphism`: antisymmetric `ℤ`-valued and `3ℤ`-valued discretizations of quasimorphisms with uniform supremum bounds.
- `Group.IsCohomologicallyTrivial`, `Group.IsQuasimorphism.isCohomologicallyTrivial_iff_forall_homogenizeQuasimorphism_mul`, `FreeGroup.not_isCohomologicallyTrivial_brooksPair`, `FreeGroup.not_isCohomologicallyTrivial_brooksQuasimorphism`: cohomological triviality (bounded distance to an additive homomorphism) and non-triviality of Brooks counting quasimorphisms.
- `Group.quasimorphismHull`, `Group.QuasimorphismHull`, `Group.compactSpace_quasimorphismHull`, `Group.abs_sub_le_of_mem_quasimorphismHull`, `Group.isQuasimorphismWith_two_mul_of_mem_quasimorphismHull`, `Group.not_exists_smulInvariant_probabilityMeasure_quasimorphismHull`: compact metrizable orbit-closure hulls of quasimorphisms and non-existence of invariant Borel probability measures when the base quasimorphism is cohomologically non-trivial.
- `Group.jointQuasimorphismHull`, `Group.JointQuasimorphismHull`, `Group.jointQuasimorphismHullHomeomorph`, `Group.jointQuasimorphismHullHomeomorphFiveInt`, `Group.jointQuasimorphismHullHomeomorphThreeIntZeroOne`, `Group.jointQuasimorphismHullHomeomorphThreeIntOfOscLeOne`, `Group.jointQuasimorphismHullHomeomorphThreeIntCoboundary`, `Group.exists_not_injective_add_jointQuasimorphismHull_three_int`: `G`-equivariant joint-hull homeomorphism under discrete-separation bounds and sharpness witness for `3ℤ` with `{-1, 0, 1}`.

**Literature-linked results**

- *theorem, broader than source* — Topological vector-space structure of normalized maps, defect bounds for antisymmetric floor quasimorphisms, and non-triviality criteria via homogenization. (64 declarations; Frigerio 2017)
- *theorem, broader than source* — Compactness and metrizability of quasimorphism orbit-closure hulls, absence of G-invariant probability measures for non-trivial quasimorphisms, and joint-hull homeomorphism criteria. (28 declarations; Burger & Monod 2002)

**Sources**: [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Burger & Monod 2002](https://doi.org/10.1007/s00039-002-8245-9), *Continuous bounded cohomology and applications to rigidity theory*; [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*


### The Rademacher Quasimorphism on the Modular Group `PSL(2, ℤ)`

`PaperLib.GroupTheory.BoundedCohomology.Rademacher` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/Rademacher.lean) · 62 public theorems · 12 definitions · 653 lines

This module constructs the classical Rademacher pre-quasimorphism and homogeneous Rademacher quasimorphism on the projective modular group `PSL(2, ℤ)` via Rolli's free product construction on `(ℤ/2ℤ) * (ℤ/3ℤ) ≃* PSL(2, ℤ)`, establishes exact evaluation formulas on positive words in the parabolic generators `L = [T]` and `R = [S T⁻¹ S]`, proves the cyclically reduced conjugacy classification for infinite-order elements of `PSL(2, ℤ)`, and verifies nontriviality and non-additivity.

**Main declarations**

- `ModularGroup.psl2zCoprodEquivSU`, `ModularGroup.psl2zCoprodEquivSU_def`, `ModularGroup.psl2zCoprodEquivSU_inl`, `ModularGroup.psl2zCoprodEquivSU_inr`, `ModularGroup.psl2zCoprodEquivSU_symm_coe_S`, `ModularGroup.psl2zCoprodEquivSU_symm_coe_S_mul_coe_T`.
- `ModularGroup.rademacherL`, `ModularGroup.rademacherR`, `ModularGroup.rademacherL_eq_coe_S_mul_coe_S_mul_coe_T`, `ModularGroup.rademacherR_eq_coe_S_mul_coe_S_mul_coe_T_inv`, `ModularGroup.rademacherR_eq_coe_tPrime`.
- `ModularGroup.rademacherPre`, `ModularGroup.rademacherPre_def`, `ModularGroup.isQuasimorphismWith_rademacherPre`, `ModularGroup.isQuasimorphism_rademacherPre`, `ModularGroup.rademacherPre_one`, `ModularGroup.rademacherPre_inv`, `ModularGroup.rademacherPre_coe_S`, `ModularGroup.rademacherPre_rademacherL`, `ModularGroup.rademacherPre_rademacherR`.
- `ModularGroup.rademacher`, `ModularGroup.rademacher_def`, `ModularGroup.isHomogeneousQuasimorphism_rademacher`, `ModularGroup.rademacher_conj`, `ModularGroup.rademacher_pow`, `ModularGroup.rademacher_zpow`, `ModularGroup.rademacher_eq_zero_of_isOfFinOrder`.
- `ModularGroup.lrWord`, `ModularGroup.lrExponentDiff`, `ModularGroup.lrPairWord`, `ModularGroup.lrPairExponentDiff`, `ModularGroup.rademacherPre_lrWord`, `ModularGroup.rademacherPre_lrWord_pow`, `ModularGroup.rademacher_lrWord`, `ModularGroup.rademacher_lrPairWord`.
- `ModularGroup.exists_isConj_lrWord_of_not_isOfFinOrder`, `ModularGroup.exists_isConj_lrPairWord_of_not_isOfFinOrder`, `ModularGroup.rademacher_dichotomy`, `ModularGroup.rademacher_rademacherL`, `ModularGroup.rademacher_rademacherR`, `ModularGroup.rademacher_coe_S`, `ModularGroup.rademacher_coe_S_mul_rademacherL`, `ModularGroup.not_forall_rademacher_mul`.

**Literature-linked results**

- *theorem, exact match* — Quasimorphism defect bounds, homogenization, conjugation invariance, and elliptic vanishing for the Rademacher quasimorphism on PSL(2, ℤ). (40 declarations; Barge & Ghys 1992)
- *theorem, exact match* — Positive (L, R)-word conjugacy normal form for non-elliptic modular elements and exact evaluation of the Rademacher quasimorphism as L-minus-R exponent difference. (22 declarations; Ghys 2007)

**Sources**: [Barge & Ghys 1992](https://doi.org/10.1007/bf01934324), *Cocycles d'Euler et de Maslov*; [Ghys 2007](https://doi.org/10.4171/022-1/11), *Knots and dynamics*; [Calegari 2009](https://zbmath.org/?q=an:1187.20035), *scl*


### Ambient Conjugation-Invariant Quasimorphisms and Relative Bavard Duality

`PaperLib.GroupTheory.BoundedCohomology.RelativeBavard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/RelativeBavard.lean) · 77 public theorems · 15 definitions · 1,471 lines

Flags: 2 formalization caveats

This module develops Kawasaki–Kimura's theory of `G`-conjugation-invariant quasimorphisms on a normal subgroup `N ⊴ G`, relative `(G, N)`-commutator length `cl_{G,N}` and stable relative commutator length `scl_{G,N}` on `⁅⊤, N⁆`, the `G`-invariant Bavard duality theorem, and the section-extension comparison theorem relating `scl_G` and `scl_{G,N}`.

**Main declarations**

- `Group.IsConjInvariant`, `Group.invHomogeneousQuasimorphismSubmodule`, `Group.restrictHQMToInv`: ambient conjugation invariance on `N ⊴ G`, the real subspace `Q(N)^G` of `G`-invariant homogeneous quasimorphisms, and the restriction linear map `Q(G) →ₗ[ℝ] Q(N)^G`.
- `Group.instNormalRelCommutator`, `Group.relCommutator_le`, `Group.commutator_le_relCommutator`, `Group.relCommutator_le_commutator`, `Group.relCommutator_eq_of_perfect`, `Group.mem_relCommutator_iff_exists_list`, `Group.IsRelCommutatorProduct`, `Group.relCommutatorElement`, `Group.conjRelCommutator`, `Group.relCommutatorLength`, `Group.stableRelCommutatorLength`: relative `(G, N)`-commutator subgroup `⁅⊤, N⁆`, relative commutator length `cl_{G,N}`, and stable relative commutator length `scl_{G,N}`.
- `Group.IsHomogeneousQuasimorphism.abs_map_relCommutator_le`, `Group.IsHomogeneousQuasimorphism.abs_map_relCommutatorElement_le`, `Group.IsHomogeneousQuasimorphism.abs_map_le_two_mul_stableRelCommutatorLength`, `Group.IsHomogeneousQuasimorphism.div_two_mul_defect_le_stableRelCommutatorLength`: relative Bavard lower bound for `G`-invariant homogeneous quasimorphisms.
- `Group.exists_invHomogeneousQuasimorphism_of_pos`, `Group.stableRelCommutatorLength_eq_zero_of_forall_invHomogeneousQuasimorphism_eq_zero`, `Group.stableRelCommutatorLength_le_sSup_defect_pos_ennreal`, `Group.exists_extremal_invHomogeneousQuasimorphism_of_pos`, `Group.exists_extremal_invHomogeneousQuasimorphism_relCommutator_of_pos`, `Group.stableRelCommutatorLength_le_sSup_defect_pos`, `Group.stableRelCommutatorLength_eq_sSup_defect_pos`, `Group.stableRelCommutatorLength_eq_half_sSup_defect_le_one`: Hahn–Banach relative Bavard duality on `⁅⊤, N⁆` and exact duality on `N` when `⁅⊤, N⁆ = N`.
- `Group.exists_extend_homogeneousQuasimorphism_of_section`, `Group.stableCommutatorLength_le_stableRelCommutatorLength_and_le_two_mul`: extension of `G`-invariant homogeneous quasimorphisms along a section of `G → G ⧸ N` with defect factor at most `2`, and the resulting equivalence `scl_G ≤ scl_{G,N} ≤ 2 * scl_G`.

**Literature-linked results**

- *theorem, close match* — Subadditivity, Fekete limit convergence, conjugation invariance, and invariant homogeneous quasimorphism lower bounds for relative commutator length. (67 declarations; Bavard 1991)
- *theorem, close match* — Relative Hahn–Banach Bavard duality equating stable relative commutator length on [G, N] with the normalized supremum over G-invariant homogeneous quasimorphisms on N. (10 declarations; Calegari 2009)

**Sources**: [Calegari 2009](https://zbmath.org/?q=an:1187.20035), *scl*; [Bavard 1991](https://zbmath.org/?q=an:0810.20026), *Stable length of commutators*; [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*


### Rolli's Free Product Quasimorphism Construction

`PaperLib.GroupTheory.BoundedCohomology.RolliFreeProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/RolliFreeProduct.lean) · 38 public theorems · 7 definitions · 752 lines

Odd bounded functions on factor groups, Rolli's word-sum quasimorphism construction on arbitrary indexed and binary free products `Monoid.CoprodI G` and `Monoid.Coprod G₀ G₁`, and the cyclically reduced alternating-word conjugacy normal form in binary free products.

**Main declarations**

- `Group.IsOddBounded`, `Group.isOddBounded_def`, `Group.isOddBounded_iff`, `Group.IsOddBounded.map_one`, `Group.IsOddBounded.isQuasimorphismWith`, `Group.zmod3Sign`, `Group.isOddBounded_zmod3Sign`, `Group.not_isOddBounded_const_one`.
- `Monoid.CoprodI.rolliQuasimorphism`, `Monoid.CoprodI.rolliQuasimorphism_def`, `Monoid.CoprodI.rolliQuasimorphism_word_prod`, `Monoid.CoprodI.rolliQuasimorphism_neWord_prod`, `Monoid.CoprodI.rolliQuasimorphism_one`, `Monoid.CoprodI.rolliQuasimorphism_of`, `Monoid.CoprodI.rolliQuasimorphism_inv`, `Monoid.CoprodI.isQuasimorphismWith_rolliQuasimorphism`, `Monoid.CoprodI.quasimorphismDefect_rolliQuasimorphism_le`.
- `Monoid.Coprod.rolliQuasimorphism`, `Monoid.Coprod.rolliQuasimorphism_def`, `Monoid.Coprod.rolliQuasimorphism_one`, `Monoid.Coprod.rolliQuasimorphism_inl`, `Monoid.Coprod.rolliQuasimorphism_inr`, `Monoid.Coprod.rolliQuasimorphism_inv`, `Monoid.Coprod.rolliQuasimorphism_alternating_prod`, `Monoid.Coprod.isQuasimorphismWith_rolliQuasimorphism`, `Monoid.Coprod.quasimorphismDefect_rolliQuasimorphism_le`, `Monoid.Coprod.exists_isConj_inl_or_inr_or_alternating_prod`.

**Literature-linked results**

- *theorem, exact match* — Antisymmetry, factor vanishing, uniform defect bound 3 sup C_i, and cyclically reduced alternating-product evaluation for Rolli quasimorphisms on free products. (38 declarations; Rolli 2009)

**Sources**: [Rolli 2009](https://arxiv.org/abs/0911.4234), *Quasi-morphisms on Free Groups*; [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*


### Quasimorphism Word-Length Bounds, Fragmentation Unboundedness, and Central Descent

`PaperLib.GroupTheory.BoundedCohomology.WordNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedCohomology/WordNorm.lean) · 23 public theorems · 1 definitions · 614 lines

Quantitative lower bounds on monoid subset word lengths, symmetric group word lengths, and fragmentation norms via quasimorphisms and homogeneous quasimorphisms; unboundedness criteria derived from vanishing homogeneous quasimorphisms; and descent of Entov–Polterovich spectral homogenization across central torsion-kernel extensions, together with `[Nontrivial]` witnesses.

**Main declarations**

- `Group.IsQuasimorphismWith.abs_map_le_of_isWordOver`, `Group.IsHomogeneousQuasimorphism.abs_map_le_mul_setWordLength`, `Group.IsHomogeneousQuasimorphism.abs_map_le_mul_setWordLength_of_vanish`, `Group.IsHomogeneousQuasimorphism.abs_map_le_mul_wordLength`, `Group.IsHomogeneousQuasimorphism.abs_map_le_mul_wordLength_of_vanish`, `Group.IsHomogeneousQuasimorphism.abs_map_le_mul_fragmentationNorm`, `Group.IsHomogeneousQuasimorphism.abs_map_le_mul_fragmentationNorm_of_vanish`.
- `Group.exists_lt_setWordLength_of_exists_hqm_vanish`, `Group.not_bddAbove_setWordLength_of_exists_hqm_vanish`, `Group.exists_lt_fragmentationNorm_of_exists_hqm_vanish`, `Group.not_bddAbove_fragmentationNorm_of_exists_hqm_vanish`, `Group.exists_nontrivial_fragmentationNorm_unbounded_witness`.
- `TauCeti.Floer.spectralHomogenization_eq_zero_of_isOfFinOrder`, `TauCeti.Floer.spectralHomogenization_mul_eq_left_of_commute_of_isOfFinOrder`, `TauCeti.Floer.spectralHomogenization_eq_of_map_eq_of_ker_torsion_central`, `TauCeti.Floer.descendedSpectralHomogenization`, `TauCeti.Floer.descendedSpectralHomogenization_def`, `TauCeti.Floer.descendedSpectralHomogenization_comp`, `TauCeti.Floer.descendedSpectralHomogenization_comp_of_finite`, `TauCeti.Floer.descendedSpectralHomogenization_isHomogeneousQuasimorphism_of_torsion_central`, `TauCeti.Floer.descendedSpectralHomogenization_isHomogeneousQuasimorphism`, `TauCeti.Floer.abs_sub_spectralHomogenization_le`, `TauCeti.Floer.abs_sub_descendedSpectralHomogenization_le`, `TauCeti.Floer.exists_nontrivial_central_descent_witness`.

**Literature-linked results**

- *theorem, exact match* — Lipschitz lower bounds on generating word length and fragmentation norms via homogeneous quasimorphisms and criteria for infinite norm diameter. (12 declarations; Burago, Ivanov & Polterovich 2019)
- *theorem, close match* — Vanishing of spectral homogenization on central torsion elements and descent of homogeneous quasimorphisms to quotient groups. (11 declarations; Entov 2004)

**Sources**: [Entov & Polterovich 2003](https://arxiv.org/abs/math/0205247), *Calabi quasimorphism and quantum homology*; [Burago, Ivanov & Polterovich 2019](https://doi.org/10.2969/aspm/05210221), *Conjugation-invariant norms on groups of geometric origin*; [Entov 2004](https://doi.org/10.1142/s0219199704001525), *Calabi quasimorphisms for the symplectic ball*; [Calegari 2009](https://zbmath.org/?q=an:1187.20035), *scl*


