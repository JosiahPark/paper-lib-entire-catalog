# Arithmetic Groups

Area `PaperLib.Algebra.ArithmeticGroups` of DeepMind's PaperLib: 11 modules, 419 public theorems, 127 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SiegelReductionDomain/ClassicalSiegelSet` | 33 | Classical Siegel Sets and Hermite–Borel Reduction in `SL(n, ℝ)` |
| `SiegelReductionDomain/SiegelFiniteness` | 31 | Siegel Domains, Mahler Compactness, and Borel–Harish-Chandra Finiteness on `SL(n, ℝ)` |
| `SiegelReductionDomain/SiegelReductionSynthesis` | 38 | Siegel Reduction Domains, Mahler Compactness, and Proper Discontinuity for `SL(n, ℤ)` |
| `SiegelReductionDomain/SpecialIwasawa` | 77 | Special Iwasawa Decomposition of the Real Special Linear Group |
| `WellRoundedRetract/ArithmeticGroupHomology` | 23 | Well-Rounded Spine and Integral Homology of Arithmetic Linear Groups `SL(n, ℤ)` |
| `WellRoundedRetract/EquivariantSpineHomology` | 28 | Equivariant Finite-Stabilizer Cellular Spines and Homological Finiteness |
| `WellRoundedRetract/MinimalVectors` | 75 | Arithmetic Minima, Minimal Integer Vectors, and Hermite's Bound |
| `WellRoundedRetract/SteinbergTransvections` | 33 | Elementary Transvections, Steinberg Perfectness, and Low-Degree Group Homology Finiteness |
| `WellRoundedRetract/VoronoiRetract` | 54 | Well-Rounded Positive-Definite Forms and the Soulé–Voronoi Step |
| `WellRoundedRetract/WellRoundedSpine` | 18 | The Ash–Voronoi Well-Rounded Spine and Equivariant Retraction |
| `WellRoundedRetract/WellRoundedSynthesis` | 9 | The Ash–Voronoi Well-Rounded Retract, Equivariant Spine, and Homology of `SL(n, ℤ)` |

### Classical Siegel Sets and Hermite–Borel Reduction in `SL(n, ℝ)`

`PaperLib.Algebra.ArithmeticGroups.SiegelReductionDomain.ClassicalSiegelSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ArithmeticGroups/SiegelReductionDomain/ClassicalSiegelSet.lean) · 33 public theorems · 12 definitions · 1,352 lines

This module formalizes split-torus Siegel cones, bounded unipotent upper-triangular boxes, classical closed Siegel sets `𝔖_{t,u}` in `SL(n, ℝ)`, Borel's root-conjugation boundedness lemma, and the unconditional Hermite–Borel reduction theorem `SL(n, ℝ) = 𝔖_{t,u} · SL(n, ℤ)` for all `n : ℕ`, `t ≥ 2 / √3`, and `u ≥ 1 / 2` (Hermite 1850; Borel 1969, Theorem 1.4 and §§1.2–1.6). It further establishes sharpness of the Hermite constant `2 / √3` at `n = 2` via the hexagonal lattice matrix and provides an explicit `SL(2, ℤ)` reduction witness on a concrete shear-swapped matrix in `SL(2, ℝ)`.

**Main declarations**

- `siegelDiagCone`, `mem_siegelDiagCone_iff`, `const_one_mem_siegelDiagCone`, `siegelDiagCone_mono`, `mem_siegelDiagCone_le_pow_mul`: split-torus Siegel cone `d_i > 0`, `∏_i d_i = 1`, `d_i ≤ t d_{i+1}`, monotonicity, and root-power bounds `d_i ≤ t^{j - i} d_j`.
- `boundedUnipotentMat`, `one_mem_boundedUnipotentMat`, `boundedUnipotentMat_mono`, `isCompact_boundedUnipotentMat`, `isClosed_boundedUnipotentMat`: bounded unipotent upper-triangular box `|Z_{i,j}| ≤ u` (`i < j`), monotonicity, compactness, and closedness.
- `diagonal_conj_apply`, `isUnipotentUpperTriangular_diagonal_conj`, `abs_diagonal_conj_apply_le_of_lt`, `abs_diagonal_conj_apply_le`, `exists_uniform_bound_diagonal_conj`: Borel's root-conjugation boundedness for `diagonal d * Z * (diagonal d)⁻¹`.
- `classicalSiegelSet`, `mem_classicalSiegelSet_iff_iwasawa`, `classicalSiegelSet_mono`, `one_mem_classicalSiegelSet`: classical closed Siegel sets in `SL(n, ℝ)` and equivalence with constructive Gram–Schmidt Iwasawa factors.
- `slIntToReal`, `exists_slInt_mulVec_eq_single_zero`, `exists_mul_slInt_mem_classicalSiegelSet`: arithmetic inclusion `SL(n, ℤ) →* SL(n, ℝ)`, Bézout row reduction in `SL(n + 1, ℤ)`, and Hermite–Borel reduction for all `n : ℕ`.
- `hexagonalSiegelCounterexample`, `hexagonalSiegelCounterexample_mul_notMem_classicalSiegelSet`, `forall_exists_mul_slInt_mem_classicalSiegelSet_two_iff`, `shearSwapExample`, `shearSwapReducer`, `shearSwapExample_mul_reducer_mem_classicalSiegelSet`: sharpness of `2 / √3` at `n = 2` and explicit `SL(2, ℝ)` reduction witness.

**Literature-linked results**

- *theorem, exact match* — Split-torus Siegel cone A_t, bounded upper-triangular unipotent box ω_u, classical closed Siegel set 𝔖_{t,u}, and sharp hexagonal-lattice witness. (5 declarations; Borel 1969; Borel & Harish-Chandra 1962)
- *theorem, exact match* — Borel's root-conjugation boundedness lemma, Hermite-Borel reduction SL(n, ℝ) = 𝔖_{t,u} · SL(n, ℤ) for t ≥ 2/√3, u ≥ 1/2, and sharp threshold at n = 2. (5 declarations; Borel 1969; Borel & Harish-Chandra 1962)

**Sources**: [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic Subgroups of Algebraic Groups*


### Siegel Domains, Mahler Compactness, and Borel–Harish-Chandra Finiteness on `SL(n, ℝ)`

`PaperLib.Algebra.ArithmeticGroups.SiegelReductionDomain.SiegelFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ArithmeticGroups/SiegelReductionDomain/SiegelFiniteness.lean) · 31 public theorems · 10 definitions · 1,412 lines

Flags: 1 formalization caveat

Formalizes Siegel domains `siegelDomain n t u` on `SL(n, ℝ)` via the Iwasawa (`KAN`) decomposition, the Euclidean lattice systole `latticeSystoleSL`, Borel–Mahler systole comparison bounds, compactness of systole-truncated Siegel domains, the unconditional Borel–Harish-Chandra finiteness theorem for `SL(n, ℤ)`-translates of Siegel domains, and cusp sharpness witnesses in `SL(2, ℝ)`.

**Main declarations**

- `Algebra.ArithmeticGroups.SiegelFiniteness.IsInSiegelDomain`, `Algebra.ArithmeticGroups.SiegelFiniteness.siegelDomain`: Siegel domain predicate and set.
- `Algebra.ArithmeticGroups.SiegelFiniteness.latticeSystoleSL`, `Algebra.ArithmeticGroups.SiegelFiniteness.latticeSystoleSL_pos`, `Algebra.ArithmeticGroups.SiegelFiniteness.latticeSystoleSL_mul_map_int`: Euclidean lattice systole on `SL(n, ℝ)`, strict positivity, and right `SL(n, ℤ)`-invariance.
- `Algebra.ArithmeticGroups.SiegelFiniteness.max_zpow_neg_mul_diag_zero_le_latticeSystoleSL`, `Algebra.ArithmeticGroups.SiegelFiniteness.isCompact_siegelDomain_inter_systole_ge`: Borel–Mahler systole comparison and compactness of truncated Siegel domains.
- `Algebra.ArithmeticGroups.SiegelFiniteness.orthogonal_apply_eq_zero_of_block_upper`, `Algebra.ArithmeticGroups.SiegelFiniteness.finite_siegelDomain_inter_translates`: block-diagonality of block upper-triangular orthogonal matrices and Borel–Harish-Chandra Siegel finiteness.
- `Algebra.ArithmeticGroups.SiegelFiniteness.modularS_mem_siegelDomain_inter_translates`, `Algebra.ArithmeticGroups.SiegelFiniteness.hyperbolicCuspSL2`, `Algebra.ArithmeticGroups.SiegelFiniteness.not_isCompact_siegelDomain_two`: `SL(2, ℤ)` witnesses and cusp non-compactness.

**Literature-linked results**

- *theorem, exact match* — Iwasawa-coordinate Siegel domains on SL(n, ℝ), Euclidean lattice systole, and hyperbolic cusp ray in SL(2, ℝ). (4 declarations; Borel 1969; Borel & Harish-Chandra 1962)
- *theorem, exact match* — Compactness of systole-truncated Siegel domains, Borel-Harish-Chandra finiteness of SL(n, ℤ)-translates intersecting a Siegel domain, and non-compactness via the cusp ray. (5 declarations; Borel 1969; Borel & Harish-Chandra 1962)

**Sources**: [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic Subgroups of Algebraic Groups*


### Siegel Reduction Domains, Mahler Compactness, and Proper Discontinuity for `SL(n, ℤ)`

`PaperLib.Algebra.ArithmeticGroups.SiegelReductionDomain.SiegelReductionSynthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ArithmeticGroups/SiegelReductionDomain/SiegelReductionSynthesis.lean) · 38 public theorems · 4 definitions · 590 lines

Headline synthesis for the reduction theory of `SL(n, ℤ)` inside `SL(n, ℝ)`, unifying the special Iwasawa (`KAN`) decomposition (`SpecialIwasawa`), Hermite–Borel reduction into classical Siegel sets (`ClassicalSiegelSet`), and the Borel–Harish-Chandra Siegel finiteness and truncated compactness theorems (`SiegelFiniteness`) under standard Lean axioms.

**Main declarations**

- Unification of Siegel sets and special Iwasawa coordinates: `mem_siegelDomain_iff_classicalSiegelSet`, `classicalSiegelSet_eq_siegelDomain`, `mem_siegelDomain_iff_slIwasawa`, `mul_mem_siegelDomain_iff_of_mem_specialOrthogonalSubgroup`, `slIwasawaA_mul_slIwasawaN_mem_siegelDomain_iff`, `latticeSystoleSL_mul_left_of_mem_specialOrthogonalSubgroup`.
- Abstract Siegel reduction domains and canonical Borel package: `IsSiegelReductionDomain`, `canonicalSiegelDomain`, `isSiegelReductionDomain_siegelDomain`, `isSiegelReductionDomain_classicalSiegelSet`, `isSiegelReductionDomain_canonicalSiegelDomain`, `isSiegelReductionDomain_siegelDomain_two_one`, `isSiegelReductionDomain_univ_zero`, `isSiegelReductionDomain_univ_one`, `finite_orthogonal_stabilizer_slInt`.
- Inverse-entry `ℓ¹` systole bound, bidirectional Mahler compactness criterion, and proper discontinuity on compact sets: `unimodularSystoleLocus`, `invEntryL1Bound`, `inv_invEntryL1Bound_le_latticeSystoleSL`, `exists_pos_systole_lower_bound_of_isCompact`, `mahler_compactness_iff`, `finite_slInt_translates_of_isCompact`.
- Concrete modular witnesses and sharpness counterexamples: `modularS_mem_orthogonal_stabilizer_one`, `shearSwapExample_reduces_into_compact_core`, `not_isSiegelReductionDomain_siegelDomain_two_of_lt`, `isSiegelReductionDomain_siegelDomain_two_iff`, `not_exists_isCompact_mul_slInt_univ_two`.

**Literature-linked results**

- *theorem, exact match* — Siegel reduction-domain predicate, canonical domain 𝔖_{2/√3, 1/2}, unimodular systole locus, and inverse L¹ entry bound. (4 declarations; Borel 1969; Borel & Harish-Chandra 1962)
- *theorem, exact match* — Agreement of classical and Iwasawa Siegel domains, Mahler compactness equivalence, proper discontinuity of SL(n, ℤ) on SL(n, ℝ), and non-cocompactness of SL(2, ℤ). (6 declarations; Borel 1969; Borel & Harish-Chandra 1962)

**Sources**: [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic Subgroups of Algebraic Groups*


### Special Iwasawa Decomposition of the Real Special Linear Group

`PaperLib.Algebra.ArithmeticGroups.SiegelReductionDomain.SpecialIwasawa` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ArithmeticGroups/SiegelReductionDomain/SpecialIwasawa.lean) · 77 public theorems · 13 definitions · 853 lines

Following A. Borel (1969, *Introduction aux groupes arithmétiques*, §§1.2–1.5), this module formalizes the group-level Iwasawa (`KAN`) decomposition of `SL(n, ℝ)`. Every `g : SL(n, ℝ)` factors uniquely as `g = k * a * u` with `k ∈ specialOrthogonalSubgroup n`, `a ∈ specialPosDiagSubgroup n`, and `u ∈ specialUnipotentSubgroup n`. We establish subgroup structures and trivial pairwise intersections among `K`, `A`, and `N`, construct canonical projections `(slIwasawaK, slIwasawaDiag, slIwasawaA, slIwasawaN)` with left-`K` and right-`N` equivariance, prove leading Gram minor, first-column norm, and root-conjugation formulas, and exhibit explicit `SL(2, ℝ)` and `SL(3, ℝ)` witnesses alongside a `det = -1` sharpness example.

**Main declarations**

- `specialOrthogonalSubgroup`, `specialPosDiagSubgroup`, `specialUnipotentSubgroup`: subgroups `K = SO(n)`, `A`, and `N` of `SL(n, ℝ)`, with constructors `mkSpecialOrthogonalSL`, `mkPosDiagSL`, `mkUnipotentSL` and trivial intersections `K ⊓ A = ⊥`, `A ⊓ N = ⊥`, `K ⊓ N = ⊥`.
- `IsSLIwasawaDecomp`, `slIwasawaK`, `slIwasawaDiag`, `slIwasawaA`, `slIwasawaN`: `KAN` predicate and constructive Gram–Schmidt Iwasawa projections on `SL(n, ℝ)`.
- `isSLIwasawaDecomp_canonical`, `IsSLIwasawaDecomp.eq_of_isSLIwasawaDecomp`, `slIwasawaDiag_mul_left`, `slIwasawaK_mul_right`: existence, uniqueness, and equivariance.
- `gram_submatrix_det_eq_prod_sq`, `first_col_norm_eq_slIwasawaDiag`, `conj_mkPosDiagSL_mkUnipotentSL_apply`: Gram minors, first-column norm, and root conjugation.
- `slIwasawa_modularWitnessSL2`, `slIwasawa_witnessSL3`, `not_exists_specialOrthogonal_iwasawa_reflection`: explicit witnesses and `det > 0` sharpness.

**Literature-linked results**

- *theorem, exact match* — SO(n), positive determinant-1 diagonal subgroup A, unit upper-triangular subgroup N, and unique KAN factorization maps on SL(n, ℝ). (7 declarations; Borel 1969)
- *theorem, exact match* — Uniqueness and equivariance of the SL(n, ℝ) = K A N decomposition, diagonal conjugation bounds on unipotent matrices, and determinant-sign obstruction for reflections. (5 declarations; Borel 1969)

**Sources**: [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*


### Well-Rounded Spine and Integral Homology of Arithmetic Linear Groups `SL(n, ℤ)`

`PaperLib.Algebra.ArithmeticGroups.WellRoundedRetract.ArithmeticGroupHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ArithmeticGroups/WellRoundedRetract/ArithmeticGroupHomology.lean) · 23 public theorems · 22 definitions · 1,238 lines

Explicit construction of the 1-dimensional Well-Rounded / Bass–Serre spine tree for `SL(2, ℤ)` with stabilizers `C₄`, `C₆`, and `C₂ = {±I₂}`, unconditional all-degree integral homology and cohomology finiteness for `SL(n, ℤ)` (`n ≤ 2`), Wall–Serre orbifold Euler characteristic `-1/12`, the explicit abelianization `SL(2, ℤ)ᵃᵇ ≃* Multiplicative (ZMod 12)` (`|H₁(SL(2, ℤ); ℤ)| = 12`), and the sharpness counterexample `Multiplicative (ℕ →₀ ZMod 2)` showing cocompactness is essential.

**Main declarations**

- Finite stabilizer subgroups and indices in `SL(2, ℤ)`: `sl2C2`, `sl2C4`, `sl2C6`, `sl2C2_le_sl2C4`, `sl2C2_le_sl2C6`, `card_sl2C2`, `card_sl2C4`, `card_sl2C6`, `relIndex_sl2C2_sl2C4`, `relIndex_sl2C2_sl2C6`.
- Well-rounded spine tree and all-degree homological finiteness for `SL(n, ℤ)` (`n ≤ 2`): `sl2Spine_shortExact`, `sl2WellRoundedSpine`, `sl2WellRoundedSpine_m₀`, `sl2WellRoundedSpine_m₁`, `orbifoldEulerChar_sl2WellRoundedSpine`, `slLeTwoFiniteSpine`, `slLeTwoFiniteSpine_zero`, `slLeTwoFiniteSpine_two`, `nonempty_equivariantFiniteSpine_sl_le_two`, `module_finite_groupHomology_sl_le_two`, `module_finite_groupCohomology_sl_le_two`, `module_finite_integralGroupCohomology_sl_le_two`.
- Explicit abelianization of `SL(2, ℤ)` and non-cocompact sharpness counterexample: `exists_sl2AbelianizationHom`, `sl2AbelianizationMulEquiv`, `sl2AbelianizationMulEquiv_mk_T`, `sl2AbelianizationMulEquiv_mk_S`, `card_abelianization_sl2`, `card_groupHomology_one_sl2`, `not_module_finite_groupHomology_one_infElemTwoGroup`.

**Literature-linked results**

- *theorem, exact match* — Finite vertex/edge stabilizers C₄, C₆, C₂, the 1-dimensional Bass-Serre / well-rounded spine for SL(2, ℤ), and abelianization isomorphism SL(2, ℤ)^{ab} ≃ ℤ/12ℤ. (6 declarations; Serre 1980; Serre 1971; Borel & Serre 1973)
- *theorem, exact match* — Exactness of the SL(2, ℤ) spine chain complex, Wall-Serre orbifold Euler characteristic -1/12, all-degree integral homology/cohomology finiteness for n ≤ 2, and |H₁(SL(2, ℤ), ℤ)| = 12. (6 declarations; Serre 1980; Serre 1971; Borel & Serre 1973)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological Algebra*; [Serre 1971](https://doi.org/10.1007/bfb0058710), *Cohomologie des groupes discrets*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*


### Equivariant Finite-Stabilizer Cellular Spines and Homological Finiteness

`PaperLib.Algebra.ArithmeticGroups.WellRoundedRetract.EquivariantSpineHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ArithmeticGroups/WellRoundedRetract/EquivariantSpineHomology.lean) · 28 public theorems · 20 definitions · 1,265 lines

Flags: 1 formalization caveat

General homological and cohomological finiteness criterion for discrete groups acting cellularly with finite stabilizers and finitely many cell orbits on acyclic/contractible spines, proved via Shapiro's lemma, contragredient `ℤ`-linear duality on projective chain modules, the long exact homology and cohomology sequences, and Noetherianity of `ℤ`.

**Main declarations**

- Coset permutation modules and contragredient duality: `cosetPermRep`, `cosetPermRep_ρ_single`, `CosetChainCarrier`, `finiteOrbitChainRep`, `finiteOrbitChainRep_ρ_apply`, `mkFiniteOrbitHom`, `mkFiniteOrbitHom_apply`, `mkFiniteOrbitHom_zero`, `canonicalSpineAugmentation`, `canonicalSpineAugmentation_apply`, `surjective_canonicalSpineAugmentation`, `isIso_canonicalSpineAugmentation_top`, `dualIntRep`, `dualIntRep_ρ_apply`, `module_finite_groupHomology_cosetPermRep`, `module_finite_groupCohomology_dual_cosetPermRep`, `module_finite_groupHomology_finiteOrbitChainRep`, `module_finite_groupCohomology_dual_finiteOrbitChainRep`.
- Equivariant 1-dimensional and `d`-dimensional finite-stabilizer spines: `shortExact_of_injective_surjective_exact`, `EquivariantCell1Spine`, `EquivariantFiniteResolution`, `EquivariantFiniteSpine`, `finiteOrbitChainResolution`, `EquivariantCell1Spine.toFiniteSpine`, `nonempty_finiteSpine_of_cell1Spine`, `module_finite_groupHomology_of_finiteSpine`, `module_finite_groupCohomology_of_finiteSpine`, `module_finite_groupHomology_of_cell1Spine`, `module_finite_groupCohomology_of_cell1Spine`, `module_finite_integralGroupCohomology_of_cell1Spine`, `subsingleton_groupHomology_of_finiteSpine_of_isMulTorsionFree`, `subsingleton_groupCohomology_of_finiteSpine_of_isMulTorsionFree`, `subsingleton_integralGroupCohomology_of_finiteSpine_of_isMulTorsionFree`.
- General concrete spine witnesses and orbifold Euler characteristics: `finiteGroupFiniteSpine`, `nonempty_finiteGroupFiniteSpine`, `finiteGroupCell1Spine`, `intCell1Spine`, `intTrivialFiniteResolution`, `subsingleton_groupHomology_int_of_gt_one`, `subsingleton_groupCohomology_int_of_gt_one`, `orbifoldEulerChar`, `orbifoldEulerChar_eq`, `orbifoldEulerChar_finiteGroupCell1Spine`, `orbifoldEulerChar_intCell1Spine`.

**Literature-linked results**

- *theorem, exact match* — Finite-orbit coset permutation representations, equivariant finite-stabilizer cellular spines/resolutions, and Wall-Serre rational orbifold Euler characteristic. (6 declarations; Serre 1971; Borel & Serre 1973; Borel 1974)
- *theorem, exact match* — All-degree integral homology/cohomology finiteness from finite-stabilizer acyclic spines and cohomological dimension vanishing for torsion-free discrete groups. (5 declarations; Serre 1971; Borel & Serre 1973)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological Algebra*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Serre 1971](https://doi.org/10.1007/bfb0058710), *Cohomologie des groupes discrets*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*; [Borel 1974](https://doi.org/10.24033/asens.1269), *Stable real cohomology of arithmetic groups*


### Arithmetic Minima, Minimal Integer Vectors, and Hermite's Bound

`PaperLib.Algebra.ArithmeticGroups.WellRoundedRetract.MinimalVectors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ArithmeticGroups/WellRoundedRetract/MinimalVectors.lean) · 75 public theorems · 13 definitions · 1,380 lines

Flags: 1 formalization caveat

This module develops positive-definite real quadratic forms on `ℤ^n`, the unit-determinant positive-definite cone, and their right congruence actions by `SL(n, ℝ)` and `SL(n, ℤ)` (Ash 1984, §1–2; Borel 1969, §1–2).

**Main declarations**

- `unitDetPosDefCone`, `quadCongr`, `quadCongrSL`, `quadCongrSLZ`: unit-determinant positive-definite cone and right congruence actions `gᵀ Q g`, with transitivity (`mem_unitDetPosDefCone_iff_exists_sl`) and Iwasawa–Siegel coordinates (`exists_iwasawa_congr_of_mem_unitDetPosDefCone`).
- `intQuadVal`, `exists_pos_mul_sum_sq_le`, `finite_sublevel_intQuadVal`: integer quadratic evaluation, uniform Euclidean coercivity, and finiteness of integer sublevel sets.
- `arithMin`, `minimalIntVectors`, `minimalIntVectorsSLZEquiv`: arithmetic minimum and finite nonempty set of primitive minimal integer vectors.
- `arithMin_pow_le_hermite_mul_det`, `arithMin_sq_le_of_mem_unitDetPosDefCone`, `arithMin_le_rpow_of_mem_unitDetPosDefCone`, `arithMin_le_pow_of_mem_unitDetPosDefCone`, `finite_stabilizer_quadCongrSLZ`: Hermite's upper bound and finiteness of the arithmetic stabilizer in `SL(n, ℤ)`.
- `rot90SL2Z`, `hexForm2`, `degSemidefForm2`, `lowerShearSL2Z`: rank-`2` Euclidean and hexagonal Eisenstein witnesses and degenerate semidefinite counterexample.

**Literature-linked results**

- *theorem, exact match* — Unit-determinant SPD cone, SL(n, ℤ) congruence action, arithmetic minimum, minimal nonzero integer vectors, and hexagonal A₂ quadratic form. (7 declarations; Ash 1984; Borel 1969; Soulé 1978)
- *theorem, exact match* — Finiteness of sublevel sets and minimal integer vectors, SL(n, ℤ)-invariance and positivity of arithMin, Hermite reduction of the first diagonal entry, and A₂ minimum 2/√3. (6 declarations; Ash 1984; Borel 1969)

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; [Ash 1984](https://doi.org/10.1215/s0012-7094-84-05123-8), *Small-dimensional classifying spaces for arithmetic subgroups of general linear groups*; [Soulé 1978](https://doi.org/10.1016/0040-9383(78)90009-5), *The cohomology of SL3(Z)*


### Elementary Transvections, Steinberg Perfectness, and Low-Degree Group Homology Finiteness

`PaperLib.Algebra.ArithmeticGroups.WellRoundedRetract.SteinbergTransvections` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ArithmeticGroups/WellRoundedRetract/SteinbergTransvections.lean) · 33 public theorems · 8 definitions · 822 lines

Self-contained development of elementary transvection generation for `SL(n, ℤ)` in all dimensions `n : ℕ`, Steinberg commutator perfectness for `n ≥ 3`, and integral homology and cohomology finiteness for finite groups in all degrees and for finitely generated groups in degrees `q ≤ 1`.

**Main declarations**

- Elementary transvections and finite generation of `SL(n, ℤ)`: `slTransvection`, `slTransvection_coe`, `slTransvection_zero`, `slTransvection_mul`, `slTransvection_inv`, `slTransvection_zpow`, `unitTransvectionFinset`, `mem_unitTransvectionFinset`, `closure_unitTransvections_eq_top`, `fg_specialLinearGroup_int`.
- Steinberg commutator relations and perfectness (`n ≥ 3`): `steinberg_commutator_slTransvection`, `steinberg_commutator_slTransvection_one`, `commutator_sl_eq_top`, `subsingleton_abelianization_sl`, `h1TrivialIntLinearEquiv`, `card_groupHomology_one_eq_card_abelianization`, `subsingleton_groupHomology_one_sl`, `subsingleton_groupCohomology_one_sl`.
- Integral homology and cohomology finiteness for finite and finitely generated groups: `integralGroupCohomology`, `integralGroupCohomology_eq`, `module_finite_of_injective_noetherian`, `module_finite_homology_of_finite_X`, `module_finite_of_exact_noetherian`, `module_finite_groupHomology_of_finite_commRing`, `module_finite_groupHomology_of_finite`, `module_finite_groupCohomology_of_finite_commRing`, `module_finite_groupCohomology_of_finite`, `module_finite_integralGroupCohomology_of_finite`, `module_finite_groupHomology_of_fg`, `module_finite_groupCohomology_of_fg`, `module_finite_groupHomology_sl_low_degree`, `module_finite_groupCohomology_sl_low_degree`, `module_finite_integralGroupCohomology_sl_low_degree`.

**Literature-linked results**

- *theorem, exact match* — Elementary transvections in SL(n, ℤ), finite generating set of unit transvections, H₁(G, ℤ) ≃ G^{ab}, and integral group cohomology. (4 declarations; Milnor 1971; Steinberg 2016)
- *theorem, exact match* — Finite generation of SL(n, ℤ) by elementary transvections, Steinberg commutator identity, perfectness and H₁(SL(n, ℤ), ℤ) = 0 for n ≥ 3, and low-degree homology/cohomology finiteness. (7 declarations; Milnor 1971; Steinberg 2016; Weibel 1994)

**Sources**: [Milnor 1971](https://openalex.org/W1600092771), *Introduction to Algebraic K-Theory*; [Steinberg 2016](https://doi.org/10.1090/ulect/066), *Lectures on Chevalley Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Well-Rounded Positive-Definite Forms and the Soulé–Voronoi Step

`PaperLib.Algebra.ArithmeticGroups.WellRoundedRetract.VoronoiRetract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ArithmeticGroups/WellRoundedRetract/VoronoiRetract.lean) · 54 public theorems · 16 definitions · 1,376 lines

Flags: 1 formalization caveat

This module formalizes integer quadratic evaluation, minimal nonzero integer vectors, the arithmetic minimum, and the minimal-vector real span of positive-definite `n × n` real matrices, together with `Q`-orthogonal projections and the canonical 1-parameter determinant-preserving Soulé–Voronoi rank-increasing scaling step (`souleScaleFlow`, `souleCriticalTime`, `souleCriticalStep`). Iterating `souleCriticalStep` `n` times maps every positive-definite matrix equivariantly under `SL(n, ℤ)` to a well-rounded positive-definite matrix of the same determinant.

**Main declarations**

- `Algebra.ArithmeticGroups.VoronoiRetract.spineQuadVal`, `Algebra.ArithmeticGroups.VoronoiRetract.spineMinVectors`, `Algebra.ArithmeticGroups.VoronoiRetract.spineArithMin`, `Algebra.ArithmeticGroups.VoronoiRetract.minimalVectorSpan`, `Algebra.ArithmeticGroups.VoronoiRetract.IsWellRoundedForm`: integer quadratic evaluation, minimal integer vectors, arithmetic minimum, minimal-vector subspace, and well-roundedness.
- `Algebra.ArithmeticGroups.VoronoiRetract.nonempty_spineMinVectors_of_posDef`, `Algebra.ArithmeticGroups.VoronoiRetract.spineMinVectors_eq_setOf_eq_spineArithMin`, `Algebra.ArithmeticGroups.VoronoiRetract.isWellRoundedForm_conj_sl_iff`, `Algebra.ArithmeticGroups.VoronoiRetract.isWellRoundedForm_one`: existence of minimal vectors, agreement with `spineArithMin`, `SL(n, ℤ)`-invariance, and well-roundedness of `1`.
- `Algebra.ArithmeticGroups.VoronoiRetract.qOrthCompl`, `Algebra.ArithmeticGroups.VoronoiRetract.qOrthProj`, `Algebra.ArithmeticGroups.VoronoiRetract.souleScaleLin`, `Algebra.ArithmeticGroups.VoronoiRetract.souleScaleFlow`: `Q`-orthogonal complement and projection, unit-determinant scaling endomorphism, and determinant-preserving flow.
- `Algebra.ArithmeticGroups.VoronoiRetract.souleCriticalTime`, `Algebra.ArithmeticGroups.VoronoiRetract.souleCriticalStep`, `Algebra.ArithmeticGroups.VoronoiRetract.lt_finrank_minimalVectorSpan_souleCriticalStep`, `Algebra.ArithmeticGroups.VoronoiRetract.souleCriticalStep_conj_sl`, `Algebra.ArithmeticGroups.VoronoiRetract.isWellRoundedForm_iterate_souleCriticalStep`: critical time, rank increase, strict `SL(n, ℤ)`-equivariance, and `n`-step termination.

**Literature-linked results**

- *theorem, exact match* — Well-rounded positive-definite forms, Q-orthogonal projection onto the minimal-vector span, and the determinant-preserving Soulé-Voronoi rank-increasing scaling step. (9 declarations; Ash 1984; Soulé 1978)
- *theorem, exact match* — Determinant preservation, SL(n, ℤ)-equivariance, strict increase of minimal-vector span dimension at the critical time, and finite-step termination at a well-rounded form. (6 declarations; Ash 1984; Soulé 1978)

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; [Ash 1984](https://doi.org/10.1215/s0012-7094-84-05123-8), *Small-dimensional classifying spaces for arithmetic subgroups of general linear groups*; [Soulé 1978](https://doi.org/10.1016/0040-9383(78)90009-5), *The cohomology of SL3(Z)*


### The Ash–Voronoi Well-Rounded Spine and Equivariant Retraction

`PaperLib.Algebra.ArithmeticGroups.WellRoundedRetract.WellRoundedSpine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ArithmeticGroups/WellRoundedRetract/WellRoundedSpine.lean) · 18 public theorems · 7 definitions · 1,350 lines

This module formalizes the unit-determinant Ash–Voronoi well-rounded spine `wellRoundedSpine n` inside positive-definite real symmetric `n × n` matrices, proves Hadamard's systole floor (`1 ≤ spineArithMin Q`), topological closedness (`IsClosed (wellRoundedSpine n)`), and unconditional `SL(n, ℤ)`-cocompactness (`exists_compact_fundamental_set_wellRoundedSpine`) via inductive Hermite–Siegel reduction, packages the `SL(n, ℤ)`-equivariant Soulé–Ash retraction `souleAshRetract`, and establishes rank-`2` hexagonal and stretched-diagonal witnesses.

**Main declarations**

- `Algebra.ArithmeticGroups.WellRoundedSpine.wellRoundedSpine`, `Algebra.ArithmeticGroups.WellRoundedSpine.mem_wellRoundedSpine_conj_sl_iff`, `Algebra.ArithmeticGroups.WellRoundedSpine.one_mem_wellRoundedSpine`: the unit-determinant well-rounded spine, `SL(n, ℤ)`-invariance, and membership of the identity matrix.
- `Algebra.ArithmeticGroups.WellRoundedSpine.one_le_spineArithMin_of_mem_wellRoundedSpine`, `Algebra.ArithmeticGroups.WellRoundedSpine.isClosed_wellRoundedSpine`: Hadamard systole floor `1 ≤ spineArithMin Q` and closedness in `Matrix (Fin n) (Fin n) ℝ`.
- `Algebra.ArithmeticGroups.WellRoundedSpine.exists_compact_fundamental_set_wellRoundedSpine`: compact fundamental set `K ⊆ wellRoundedSpine n` meeting every `SL(n, ℤ)`-orbit for all `n : ℕ`.
- `Algebra.ArithmeticGroups.WellRoundedSpine.souleAshRetract`, `Algebra.ArithmeticGroups.WellRoundedSpine.souleAshRetract_eq_self_of_mem`, `Algebra.ArithmeticGroups.WellRoundedSpine.souleAshRetract_conj_sl`: the `SL(n, ℤ)`-equivariant retraction onto `wellRoundedSpine n` and its retraction and equivariance identities.
- `Algebra.ArithmeticGroups.WellRoundedSpine.hexSpine2`, `Algebra.ArithmeticGroups.WellRoundedSpine.hexSpine2_mem_wellRoundedSpine`, `Algebra.ArithmeticGroups.WellRoundedSpine.spineArithMin_diagonal_pair`, `Algebra.ArithmeticGroups.WellRoundedSpine.notMem_wellRoundedSpine_diagonal_pair`, `Algebra.ArithmeticGroups.WellRoundedSpine.souleAshRetract_diagonal_pair`: rank-`2` hexagonal witness and stretched-diagonal sharpness and retraction evaluation.

**Literature-linked results**

- *theorem, exact match* — Ash-Voronoi unit-determinant well-rounded spine W_n and canonical SL(n, ℤ)-equivariant retraction onto W_n. (3 declarations; Ash 1984; Soulé 1978)
- *theorem, exact match* — Hadamard systole floor 1 ≤ m(Q), topological closedness, unconditional SL(n, ℤ)-cocompactness of the well-rounded spine, and equivariance/idempotence of the Soulé-Ash retraction. (6 declarations; Ash 1984; Soulé 1978)

**Sources**: [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Ash 1984](https://doi.org/10.1215/s0012-7094-84-05123-8), *Small-dimensional classifying spaces for arithmetic subgroups of general linear groups*; [Soulé 1978](https://doi.org/10.1016/0040-9383(78)90009-5), *The cohomology of SL3(Z)*


### The Ash–Voronoi Well-Rounded Retract, Equivariant Spine, and Homology of `SL(n, ℤ)`

`PaperLib.Algebra.ArithmeticGroups.WellRoundedRetract.WellRoundedSynthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ArithmeticGroups/WellRoundedRetract/WellRoundedSynthesis.lean) · 9 public theorems · 2 definitions · 531 lines

Synthesis unifying the geometry of positive-definite quadratic forms and minimal integer vectors (`MinimalVectors`), the Soulé–Voronoi rank-increasing scaling retraction (`VoronoiRetract`) onto the cocompact Ash–Voronoi well-rounded spine (`WellRoundedSpine`), the metric projection from Borel–Siegel reduction domains (`SiegelReductionDomain`), Steinberg transvection generation and perfectness (`SteinbergTransvections`), Shapiro–Borel–Serre equivariant spine homology (`EquivariantSpineHomology`), and explicit `SL(2, ℤ)` spine homology, Wall–Serre rational Euler characteristic `-1 / 12`, and sharpness counterexamples (`ArithmeticGroupHomology`).

**Main declarations**

- Unification of minimal-vector invariants and two-sided Hadamard–Hermite bounds: `intQuadVal_eq_spineQuadVal`, `arithMin_eq_spineArithMin`, `minimalIntVectors_eq_spineMinVectors`, `finite_spineMinVectors_of_posDef`, `wellRoundedSpine_subset_unitDetPosDefCone`, `quadCongrSLZ_mem_wellRoundedSpine_iff`, `spineArithMin_sandwich_on_wellRoundedSpine`, `finite_stabilizer_of_mem_wellRoundedSpine`, `hexForm2_eq_hexSpine2`.
- Metric projection `SL(n, ℝ) → unitDetPosDefCone n` and Siegel–Voronoi bridge: `gramFormSL`, `gramFormSL_surjective`, `gramFormSL_mul_left_of_mem_specialOrthogonalSubgroup`, `gramFormSL_mul_slIntToReal`, `spineQuadVal_gramFormSL_eq_norm_sq`, `spineArithMin_gramFormSL_eq_latticeSystoleSL_sq`, `mem_unimodularSystoleLocus_one_of_gramFormSL_mem_wellRoundedSpine`, `exists_canonicalSiegelDomain_lift_of_mem_wellRoundedSpine`.
- Set-theoretic `SL(n, ℤ)`-equivariant retraction predicate and `SL(n, ℤ)` homological dichotomy: `IsWellRoundedRetraction`, `isWellRoundedRetraction_souleAshRetract`, `isWellRoundedRetraction_souleAshRetract_zero`, `isWellRoundedRetraction_souleAshRetract_one`, `isWellRoundedRetraction_souleAshRetract_two`, `not_isWellRoundedRetraction_const_one_two`, `slInt_finitelyGenerated_and_lowDegree_homology_finite`, `slInt_allDegree_homology_and_cohomology_finite_le_two`, `slInt_abelianization_dichotomy`.
- Rank-`2` spine vertices, Wall–Serre Euler characteristic `-1 / 12`, and cusp/cocompactness sharpness counterexamples: `sl2_wellRoundedSpine_vertices`, `sl2_spine_stabilizers_and_orbifold_euler_char`, `hyperbolicCuspSL2_gramForm_notMem_wellRoundedSpine`, `stretchedDiagonal_retract_eq_one`, `positiveDefiniteness_and_cocompactness_indispensable`.

**Literature-linked results**

- *theorem, exact match* — Gram quadratic-form projection SL(n, ℝ) → Sym⁺₁(n) and equivariant well-rounded retraction predicate. (2 declarations; Ash 1984; Soulé 1978; Borel & Serre 1973)
- *theorem, exact match* — Uniform systole sandwich and finite stabilizers on the well-rounded spine, Siegel-domain lift, retraction synthesis, and homology/abelianization summary for SL(n, ℤ). (7 declarations; Ash 1984; Soulé 1978; Borel & Serre 1973; Serre 1971)

**Sources**: [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Ash 1984](https://doi.org/10.1215/s0012-7094-84-05123-8), *Small-dimensional classifying spaces for arithmetic subgroups of general linear groups*; [Soulé 1978](https://doi.org/10.1016/0040-9383(78)90009-5), *The cohomology of SL3(Z)*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*; [Serre 1971](https://doi.org/10.1007/bfb0058710), *Cohomologie des groupes discrets*


