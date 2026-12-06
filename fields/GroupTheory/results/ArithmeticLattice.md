# Arithmetic Lattice

Area `PaperLib.GroupTheory.ArithmeticLattice` of DeepMind's PaperLib: 8 modules, 445 public theorems, 58 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Arithmetic` | 74 | Arithmetic Subgroups, Borel's Rational Commensurator Theorem, and Normal Subgroup Dichotomy |
| `Cocompact` | 78 | Cocompact Subgroups, Weil's Compact-Transversal Criterion, and Uniform Lattices |
| `Congruence` | 81 | Congruence Subgroups, Residual Finiteness, and Minkowski's Torsion Theorem |
| `CongruenceTwo` | 37 | Level-Two Congruence Subgroups, Even Transvections, and Permutation Reductions |
| `EuclideanLattice` | 47 | Euclidean Lattices, Geometric Invariants, and Uniform Word-Length Bounds |
| `Lattice` | 56 | Lattices in Locally Compact Groups, Weil's Theorem, and Ambient Unimodularity |
| `SerreAmalgam` | 43 | Serre's Amalgam Decomposition for `SL_2` over a Discrete Valuation Ring and Abramenko's Bound |
| `SymplecticPerfect` | 29 | Elementary Generation and Perfectness of Symplectic Groups over Local Rings |

### Arithmetic Subgroups, Borel's Rational Commensurator Theorem, and Normal Subgroup Dichotomy

`PaperLib.GroupTheory.ArithmeticLattice.Arithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticLattice/Arithmetic.lean) · 74 public theorems · 5 definitions · 1,052 lines

Arithmetic subgroups of `GL(ι, R)` and `SL(ι, R)`, Borel's rational commensurator theorem over characteristic-zero fields `K` (`ℚ`, `ℝ`), and the Kazhdan--Margulis normal subgroup dichotomy criterion with infinite dihedral separation witnesses.

**Main declarations**

- `Matrix.GeneralLinearGroup.map_intCast_injective`, `Matrix.SpecialLinearGroup.mapGL_int_injective`, `Matrix.GeneralLinearGroup.IsArithmeticSubgroup`, `Matrix.SpecialLinearGroup.IsArithmeticSubgroup`, `Matrix.GeneralLinearGroup.sqrtTwoDiag`, `Matrix.SpecialLinearGroup.index_range_toGL_int_le_two`, `Matrix.GeneralLinearGroup.commensurable_range_map_intCast_range_mapGL`, `Matrix.GeneralLinearGroup.isArithmeticSubgroup_fin_two_real_iff`, `Matrix.GeneralLinearGroup.exists_normal_finiteIndex_isMulTorsionFree_of_isArithmeticSubgroup`, `Matrix.SpecialLinearGroup.exists_normal_finiteIndex_isMulTorsionFree_of_isArithmeticSubgroup`.
- `Matrix.GeneralLinearGroup.range_units_map_algebraMap_eq_range_scalar`, `Matrix.GeneralLinearGroup.commensurator_eq_of_isArithmeticSubgroup`, `Matrix.GeneralLinearGroup.coe_commensurator_eq_mul_of_isArithmeticSubgroup`, `Matrix.GeneralLinearGroup.commensurator_eq_top_rat`, `Matrix.GeneralLinearGroup.commensurator_range_map_intCast_rat`, `Matrix.SpecialLinearGroup.commensurator_eq_top_rat`, `Matrix.SpecialLinearGroup.commensurator_range_map_intCast_rat`, `Matrix.GeneralLinearGroup.dense_range_map_ratCast_real`, `Matrix.GeneralLinearGroup.dense_commensurator_of_isArithmeticSubgroup`, `Matrix.GeneralLinearGroup.sqrtTwoDiag_notMem_commensurator`, `Matrix.GeneralLinearGroup.commensurator_lt_top_of_isArithmeticSubgroup`.
- `Group.HasMargulisNormalDichotomy`, `Group.IsJustInfinite`, `DihedralGroup.instIsSolvable`, `TauCeti.Amenable.of_isSolvable`, `TauCeti.HasFoelnerSets.of_isSolvable`, `Subgroup.finite_quotient_of_relativePropertyT_top_of_hasFoelnerSets`, `Subgroup.finiteIndex_of_relativePropertyT_top_of_hasFoelnerSets`, `Subgroup.finite_quotient_of_relativePropertyT_top_of_amenable`, `Subgroup.finiteIndex_of_relativePropertyT_top_of_amenable`, `Subgroup.finite_quotient_of_relativePropertyT_top_of_isSolvable`, `Subgroup.finiteIndex_of_relativePropertyT_top_of_isSolvable`, `Subgroup.finite_abelianization_of_relativePropertyT_top`, `Subgroup.finite_quotient_commutator_of_relativePropertyT_top`, `Subgroup.finiteIndex_commutator_of_relativePropertyT_top`, `Subgroup.eq_one_of_relativePropertyT_top_of_isSolvable_of_isMulTorsionFree`, `Subgroup.eq_one_of_relativePropertyT_top_multiplicative_int`, `Subgroup.eq_zero_of_relativePropertyT_top_int`, `Group.hasMargulisNormalDichotomy_of_relativePropertyT_top_of_hasFoelnerSets`, `Group.HasMargulisNormalDichotomy.isJustInfinite_quotient_center`, `DihedralGroup.hasFoelnerSets`, `DihedralGroup.amenable`, `DihedralGroup.instIsJustInfiniteZero`, `DihedralGroup.not_relativePropertyT_top_zero`, `DihedralGroup.center_prod_zero_eq_bot`, `DihedralGroup.not_hasMargulisNormalDichotomy_prod_zero`.

**Sources**: [Margulis 1991](https://doi.org/10.1007/978-3-642-51445-6), *Discrete Subgroups of Semisimple Lie Groups*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic Subgroups of Algebraic Groups*; [Borel 1966](https://doi.org/10.1515/crll.1966.224.78), *Density and maximality of arithmetic subgroups*


### Cocompact Subgroups, Weil's Compact-Transversal Criterion, and Uniform Lattices

`PaperLib.GroupTheory.ArithmeticLattice.Cocompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticLattice/Cocompact.lean) · 78 public theorems · 11 definitions · 1,056 lines

Let $G$ be a topological group and $H \le G$ a subgroup. The subgroup $H$ is *cocompact* if the left coset space $G / H$ equipped with the quotient topology is compact, and $\Gamma \le G$ is a *uniform lattice* (or *cocompact lattice*) if $\Gamma$ is discrete in the subspace topology and cocompact in $G$. This module develops cocompact subgroups and uniform lattices in multiplicative (`Subgroup.IsCocompact`, `Subgroup.IsUniformLattice`) and additive (`AddSubgroup.IsCocompact`, `AddSubgroup.IsUniformLattice`) groups:

1. **Cocompact subgroups**: typeclass `Subgroup.IsCocompact`, instances on `⊤` and compact ambient groups, and `QuotientGroup.quotientBotContinuousMulEquiv : G ⧸ ⊥ ≃ₜ* G` identifying cocompactness of `⊥` with `CompactSpace G`.
2. **Weil's compact-transversal criterion**: coset-surjectivity equivalence `(QuotientGroup.mk : G → G ⧸ H) '' K = Set.univ ↔ K * (H : Set G) = Set.univ`, sufficiency of a compact left or right transversal in topological groups, and existence of compact left and right transversals in locally compact groups.
3. **Uniform lattices and permanence**: typeclass `Subgroup.IsUniformLattice`, upward monotonicity (`Subgroup.IsCocompact.mono`), finite-transversal and finite-relative-index compact-cover descent without local compactness (`Subgroup.isCompact_mul_and_mul_eq_univ_of_finite_mul_eq`, `Subgroup.IsCocompact.of_isCompact_mul_eq_univ_of_finite_mul_eq`, `Subgroup.exists_isCompact_mul_eq_univ_of_isFiniteRelIndex`), finite-index and commensurability invariance, transport along `ContinuousMulEquiv`, inner conjugation (`MulAut.conj`, `ConjAct`), direct products (`Subgroup.prod`), and equivalence with finiteness in compact `T₁` groups.
4. **Separation witnesses**: `ℤ ≤ ℝ` is a uniform lattice, `{0} ≤ ℝ` is discrete and not cocompact, and `ℚ ≤ ℝ` is cocompact and not discrete (with multiplicative counterparts on `Multiplicative ℝ`).

**Main declarations**

- `Subgroup.IsCocompact`, `AddSubgroup.IsCocompact`, `Subgroup.isCocompact_iff`, `QuotientGroup.quotientBotContinuousMulEquiv`, `Subgroup.isCocompact_bot_iff`.
- `QuotientGroup.image_mk_eq_univ_iff`, `Subgroup.IsCocompact.of_isCompact_mul_eq_univ`, `Subgroup.IsCocompact.of_isCompact_coe_mul_eq_univ`, `Subgroup.isCocompact_iff_exists_isCompact_mul_eq_univ`, `Subgroup.isCocompact_iff_exists_isCompact_coe_mul_eq_univ`.
- `Subgroup.IsUniformLattice`, `AddSubgroup.IsUniformLattice`, `Subgroup.isUniformLattice_iff`, `Subgroup.IsCocompact.mono`, `Subgroup.isCompact_mul_and_mul_eq_univ_of_finite_mul_eq`, `Subgroup.IsCocompact.of_isCompact_mul_eq_univ_of_finite_mul_eq`, `Subgroup.exists_isCompact_mul_eq_univ_of_isFiniteRelIndex`, `Subgroup.isCocompact_iff_of_isFiniteRelIndex`, `Subgroup.isUniformLattice_iff_of_isFiniteRelIndex`, `Subgroup.Commensurable.isCocompact_iff`, `Subgroup.Commensurable.isUniformLattice_iff`.
- `ContinuousMulEquiv.quotientHomeomorph`, `ContinuousMulEquiv.subgroupMapEquiv`, `Subgroup.isCocompact_map_continuousMulEquiv_iff`, `Subgroup.isUniformLattice_map_continuousMulEquiv_iff`, `Subgroup.isCocompact_mulAut_conj_smul_iff`, `Subgroup.isUniformLattice_mulAut_conj_smul_iff`, `QuotientGroup.prodHomeomorph`, `Subgroup.prodContinuousMulEquiv`, `Subgroup.isCocompact_prod_iff`, `Subgroup.isUniformLattice_prod_iff`, `Subgroup.discreteTopology_iff_finite_of_compactSpace`, `Subgroup.isUniformLattice_iff_finite_of_compactSpace`.
- `Subgroup.indiscreteTopology_quotient_of_dense`, `AddSubgroup.instIsUniformLatticeZMultiplesOneReal`, `AddSubgroup.not_isCocompact_bot_real`, `AddSubgroup.dense_range_ratCast_real`, `AddSubgroup.instIndiscreteTopologyQuotientRangeRatCastReal`, `AddSubgroup.instIsCocompactRangeRatCastReal`, `AddSubgroup.not_discreteTopology_range_ratCast_real`, `AddSubgroup.exists_isUniformLattice_real`, `AddSubgroup.exists_discrete_not_isCocompact_real`, `AddSubgroup.exists_isCocompact_not_discrete_real`.

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Margulis 1991](https://doi.org/10.1007/978-3-642-51445-6), *Discrete Subgroups of Semisimple Lie Groups*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Congruence Subgroups, Residual Finiteness, and Minkowski's Torsion Theorem

`PaperLib.GroupTheory.ArithmeticLattice.Congruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticLattice/Congruence.lean) · 81 public theorems · 6 definitions · 1,007 lines

For a finite index type `ι` and a commutative ring `R`, this module develops the theory of principal congruence subgroups and congruence subgroups of `GL(ι, R)` and `SL(ι, R)`, proves residual finiteness and Malcev Hopfianity for integral linear groups and their finitely generated subgroups, establishes Minkowski's torsion-freeness theorem (1887) at level `N ≥ 3` together with the sharp exponent-`2` classification at level `N = 2`, and derives finite-subgroup reduction injectivity, order divisibility bounds, and Selberg-type virtual torsion-freeness for subgroups of `GL(ι, ℤ)` and `SL(ι, ℤ)`.

**Main declarations**

- `Matrix.GeneralLinearGroup.principalCongruenceSubgroup`, `Matrix.SpecialLinearGroup.principalCongruenceSubgroup`, `Matrix.GeneralLinearGroup.principalCongruenceSubgroupZMod`, `Matrix.SpecialLinearGroup.principalCongruenceSubgroupZMod`: principal congruence subgroups of ideal level `I : Ideal R` and integer level `N : ℕ`, bridged to principal ideals, to `GL` via `SpecialLinearGroup.toGL`, and to `CongruenceSubgroup.Gamma` on `Fin 2`.
- Lattice, level, normality, and finite-index laws: `principalCongruenceSubgroup_mono`, `principalCongruenceSubgroup_top`, `principalCongruenceSubgroup_bot`, `principalCongruenceSubgroup_inf`, `principalCongruenceSubgroup_iInf`, `principalCongruenceSubgroupZMod_one`, `principalCongruenceSubgroupZMod_zero`, `principalCongruenceSubgroupZMod_anti_of_dvd`, `principalCongruenceSubgroupZMod_lcm`, and `FiniteIndex` instances for both `Matrix.GeneralLinearGroup` and `Matrix.SpecialLinearGroup`.
- `Matrix.GeneralLinearGroup.IsCongruenceSubgroup`, `Matrix.SpecialLinearGroup.IsCongruenceSubgroup`: congruence subgroup predicates on `GL(ι, ℤ)` and `SL(ι, ℤ)`, with closure under upward containment, binary intersection, and conjugation, finite-index corollaries, equivalence `Matrix.SpecialLinearGroup.isCongruenceSubgroup_fin_two_iff` with `CongruenceSubgroup.IsCongruenceSubgroup`, and `[Nontrivial]` non-congruence witnesses `Matrix.GeneralLinearGroup.not_isCongruenceSubgroup_bot_fin_two` and `Matrix.SpecialLinearGroup.not_isCongruenceSubgroup_bot_fin_two`.
- Residual finiteness and Malcev Hopfianity: `Matrix.GeneralLinearGroup.iInf_principalCongruenceSubgroupZMod_ne_zero`, `Matrix.SpecialLinearGroup.iInf_principalCongruenceSubgroupZMod_ne_zero`, global instances `Matrix.GeneralLinearGroup.instResiduallyFiniteInt` and `Matrix.SpecialLinearGroup.instResiduallyFiniteInt`, and Hopfian corollaries `Matrix.GeneralLinearGroup.injective_of_surjective_subgroup` and `Matrix.SpecialLinearGroup.injective_of_surjective_subgroup`.
- Minkowski's torsion theorem (`3 ≤ N`) and level-`2` sharpness: `isMulTorsionFree_principalCongruenceSubgroupZMod`, `eq_one_of_mem_principalCongruenceSubgroupZMod_of_isOfFinOrder`, `sq_eq_one_of_mem_principalCongruenceSubgroupZMod_two`, `neg_one_mem_and_orderOf_eq_two_principalCongruenceSubgroupZMod_two`, `Matrix.GeneralLinearGroup.not_isMulTorsionFree_principalCongruenceSubgroupZMod_two`, `neg_one_mem_and_orderOf_eq_two_principalCongruenceSubgroupZMod_fin_two_two`, and `Matrix.SpecialLinearGroup.not_isMulTorsionFree_principalCongruenceSubgroupZMod_fin_two_two`.
- Finite-subgroup injection, order divisibility, and Selberg-type virtual torsion-freeness: `injOn_map_intCast_zmod_of_isOfFinOrder_inv_mul`, `injOn_map_intCast_zmod_of_finite`, `injective_domRestrict_map_intCast_zmod_of_finite`, `card_subgroup_dvd_card_zmod`, `orderOf_dvd_card_zmod`, `normal_finiteIndex_isMulTorsionFree_inf_principalCongruenceSubgroupZMod`, and `exists_normal_finiteIndex_isMulTorsionFree_subgroup`.

**Sources**: [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Bass, Milnor & Serre 1967](https://doi.org/10.1007/bf02684586), *Solution of the congruence subgroup problem for SL_n (n >= 3) and Sp_{2n} (n >= 2)*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*


### Level-Two Congruence Subgroups, Even Transvections, and Permutation Reductions

`PaperLib.GroupTheory.ArithmeticLattice.CongruenceTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticLattice/CongruenceTwo.lean) · 37 public theorems · 9 definitions · 930 lines

For `n : ℕ` (and general finite index types `ι`), this module develops the level-`2` reduction homomorphism `modTwoHom n : GL (Fin n) ℤ →* GL (Fin n) (ZMod 2)`, its kernel `principalCongruenceSubgroupZMod (Fin n) 2` (`Γ(2)`), the permutation-modulo-`2` congruence subgroup `permCongruenceSubgroup n` (`CA(n)`), explicit generating sets, and block-upper-triangular modulo-`2` lifting theorems.

**Main declarations**

- `Matrix.GeneralLinearGroup.modTwoHom`, `Matrix.GeneralLinearGroup.ker_modTwoHom`, `Matrix.GeneralLinearGroup.surjective_modTwoHom`: reduction modulo `2` from `GL (Fin n) ℤ` onto `GL (Fin n) (ZMod 2)` with kernel `principalCongruenceSubgroupZMod (Fin n) 2`.
- `Matrix.GeneralLinearGroup.evenTransvection`, `Matrix.GeneralLinearGroup.diagGL_mem_principalCongruenceSubgroupZMod_two`, `Matrix.GeneralLinearGroup.principalCongruenceSubgroupZMod_two_eq_closure`: even elementary transvections `I + 2 E_{ij}` (`i ≠ j`), `TauCeti.diagGL` sign-diagonal matrices, and generation of `Γ(2)`.
- `Matrix.GeneralLinearGroup.permMatrixSubgroup`, `Matrix.GeneralLinearGroup.permCongruenceSubgroup`, `Matrix.GeneralLinearGroup.principalCongruenceSubgroupZMod_two_le_permCongruenceSubgroup`, `Matrix.GeneralLinearGroup.mem_permCongruenceSubgroup_iff_exists_perm`, `Matrix.GeneralLinearGroup.transposeGL`, `Matrix.GeneralLinearGroup.transposeGL_mem_permCongruenceSubgroup_iff`, `Matrix.GeneralLinearGroup.permCongruenceSubgroup_eq_closure`, `Matrix.GeneralLinearGroup.surjective_modTwoHom_permCongruenceSubgroup`, `Matrix.GeneralLinearGroup.permCongruenceSubgroupQuotientEquiv`: structural properties, generators, and `S_n` quotient isomorphism for `CA(n)` via `TauCeti.permutationGL`.
- `Matrix.GeneralLinearGroup.exists_gl_lift_of_blockUpperTriangular`, `Matrix.GeneralLinearGroup.exists_mem_principalCongruenceSubgroupZMod_two_mulVec_eq`: block-upper-triangular modulo-`2` lifting and `Γ(2)`-vector transport.
- `Matrix.GeneralLinearGroup.evenTransvection_zero_one_mem_permCongruenceSubgroup`, `Matrix.GeneralLinearGroup.swap_permutationGL_mem_permCongruenceSubgroup_not_principal`, `Matrix.GeneralLinearGroup.exists_not_mem_permCongruenceSubgroup_fin_two`: nontriviality of `Γ(2)` and strict inclusions `Γ(2) < CA(2) < GL (Fin 2) ℤ`.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Bass, Milnor & Serre 1967](https://doi.org/10.1007/bf02684586), *Solution of the congruence subgroup problem for SL_n (n >= 3) and Sp_{2n} (n >= 2)*


### Euclidean Lattices, Geometric Invariants, and Uniform Word-Length Bounds

`PaperLib.GroupTheory.ArithmeticLattice.EuclideanLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticLattice/EuclideanLattice.lean) · 47 public theorems · 10 definitions · 1,059 lines

Flags: 2 formalization caveats

For a Euclidean lattice $L \le \mathbb{R}^k$ (`Submodule ℤ (EuclideanSpace ℝ (Fin k))` with `[DiscreteTopology L] [IsZLattice ℝ L]`), and more generally for additive subgroups `A` of a normed additive commutative group `E`, this module develops the isometric translation embedding into `E ≃ᵢ E` equipped with the pointwise/compact-open topology, cocompactness and uniform lattice inheritance in `E ≃ᵢ E`, the metric invariants of Euclidean lattices and their `ℤ`-bases (shortest vector, basis radius, shortest generating radius, codiameter bound, and basis word length), and a sequential compactness and Dirichlet pigeonhole proof under standard Lean axioms of the uniform basis word-length estimate across families of Euclidean lattices with uniformly bounded basis radius and uniformly positive shortest vector.

**Main declarations**

- **Translation action and subgroup**: `PaperLib.AddSubgroup.isUniformLattice_toAddSubgroup_of_isZLattice`, `PaperLib.EuclideanLattice.isClosedEmbedding_addLeft`, `PaperLib.EuclideanLattice.translationSubgroup`, `PaperLib.EuclideanLattice.translationSubgroupHomeomorph`, `PaperLib.EuclideanLattice.isClosed_translationSubgroup`, `PaperLib.EuclideanLattice.discreteTopology_translationSubgroup`, `PaperLib.EuclideanLattice.isCocompact_translationSubgroup`, `PaperLib.EuclideanLattice.isUniformLattice_translationSubgroup`, `PaperLib.EuclideanLattice.isUniformLattice_translationSubgroup_of_isZLattice`.
- **Euclidean lattice invariants, basis word length, and codiameter**: `PaperLib.EuclideanLattice.shortestVector`, `PaperLib.EuclideanLattice.shortestVector_pos`, `PaperLib.EuclideanLattice.le_shortestVector_iff`, `PaperLib.EuclideanLattice.shortestVector_zero_dim`, `PaperLib.EuclideanLattice.basisRadius`, `PaperLib.EuclideanLattice.basisRadius_le_iff`, `PaperLib.EuclideanLattice.shortestGenRadius`, `PaperLib.EuclideanLattice.shortestGenRadius_le_basisRadius`, `PaperLib.EuclideanLattice.shortestVector_le_shortestGenRadius`, `PaperLib.EuclideanLattice.shortestGenRadius_pos`, `PaperLib.EuclideanLattice.basisWordLength`, `PaperLib.EuclideanLattice.norm_le_basisWordLength_mul_basisRadius`, `PaperLib.EuclideanLattice.exists_dist_add_le_sqrt_mul_basisRadius`, `PaperLib.EuclideanLattice.exists_dist_translationSubgroup_le_sqrt_mul_basisRadius`.
- **Uniform basis word-length bound**: `PaperLib.EuclideanLattice.exists_basisWordLength_le`, `PaperLib.EuclideanLattice.exists_basisWordLength_le_of_shortestVector`.
- **Concrete witnesses**: `PaperLib.EuclideanLattice.stdIntLattice`, `PaperLib.EuclideanLattice.stdIntBasis`, `PaperLib.EuclideanLattice.shortestVector_stdIntLattice`, `PaperLib.EuclideanLattice.basisRadius_stdIntBasis`, `PaperLib.EuclideanLattice.shortestGenRadius_stdIntLattice`, `PaperLib.EuclideanLattice.unitCodiameterLattice`, `PaperLib.EuclideanLattice.exists_dist_add_le_one_unitCodiameterLattice`, `PaperLib.EuclideanLattice.exists_nontrivial_euclideanLattice_fin_two`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*


### Lattices in Locally Compact Groups, Weil's Theorem, and Ambient Unimodularity

`PaperLib.GroupTheory.ArithmeticLattice.Lattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticLattice/Lattice.lean) · 56 public theorems · 2 definitions · 1,043 lines

A subgroup $\Gamma \le G$ of a topological measurable group $(G, \mu)$ is a *lattice* (`Subgroup.IsLattice`, additive counterpart `AddSubgroup.IsLattice`) if $\Gamma$ carries the discrete subspace topology, admits a measurable fundamental domain for left translation (`HasFundamentalDomain`), and has finite covolume (`covolume Γ G μ < ⊤`), guarding against Mathlib's fallback `covolume = 0` when no measurable fundamental domain exists.

**Main declarations**

- `Subgroup.IsLattice`, `AddSubgroup.IsLattice`, `Subgroup.isLattice_def`, `Subgroup.isLattice_iff`, `Subgroup.IsLattice.covolume_ne_top`, `Subgroup.IsLattice.covolume_pos`, `MeasureTheory.covolume_of_subsingleton`, `Subgroup.isLattice_bot_iff`.
- `Subgroup.smul_eq_self_iff`, `Subgroup.transporter_eq_preimage_mul_inv`, `Subgroup.discreteTopology_coe_inter_mul_inv`, `Subgroup.isCompact_coe_inter_mul_inv`, `Subgroup.isCompact_transporter`, `Subgroup.finite_transporter`, `Subgroup.finite_coe_inter_mul_inv`, `Subgroup.countable_of_discreteTopology`, `Subgroup.exists_borel_fundamentalDomain_of_discreteTopology`, `Subgroup.instHasFundamentalDomainOfDiscreteTopology`, `Subgroup.isLattice_iff_of_isHaarMeasure_of_regular`, `Subgroup.isLattice_iff_of_isHaarMeasure`.
- `Subgroup.measure_fundamentalDomain_le_of_coe_mul_eq_univ`, `Subgroup.covolume_le_of_coe_mul_eq_univ`, `Subgroup.IsUniformLattice.isLattice`, `Subgroup.IsUniformLattice.instIsLattice`.
- `MeasureTheory.Measure.modularCharacter_apply`, `MeasureTheory.Measure.map_right_mul_eq_modularCharacterFun_smul_of_regular`, `MeasureTheory.Measure.measure_mul_singleton_inv_eq_modularCharacterFun_smul`, `MeasureTheory.IsFundamentalDomain.mul_singleton_of_regular`, `MeasureTheory.IsFundamentalDomain.mul_singleton_of_innerRegular`, `MeasureTheory.IsFundamentalDomain.conj_smul_mul_singleton_inv_of_regular`, `Subgroup.covolume_mulAut_conj_smul`, `Subgroup.isLattice_mulAut_conj_smul_iff`, `Subgroup.covolume_mulAut_conj_smul_eq_modularCharacter_smul_of_regular`, `Subgroup.modularCharacter_eq_one_of_covolume_lt_top_of_regular`, `Subgroup.isMulRightInvariant_of_covolume_lt_top_of_regular`, `Subgroup.IsLattice.modularCharacter_eq_one`, `Subgroup.IsLattice.isMulRightInvariant`.
- `Subgroup.covolume_eq_relIndex_mul_covolume`, `Subgroup.Commensurable.inf_relIndex_mul_covolume`, `Subgroup.Commensurable.isLattice_iff_of_hasFundamentalDomain`, `Subgroup.Commensurable.isLattice_iff`, `Subgroup.isLattice_iff_of_isFiniteRelIndex`, `Subgroup.Commensurable.covolume_toReal_div_eq_commensurableIndex`, `Subgroup.IsLattice.commensuratorIndexHom_eq_one`, `Subgroup.IsLattice.commensurableIndex_mulAut_conj_smul_eq_one`, `Subgroup.IsLattice.commensuratorIndexHom_eq_one_of_secondCountable`, `AddSubgroup.addCovolume_zmultiples_abs_real`, `AddSubgroup.instIsLatticeZMultiplesOneReal`, `AddSubgroup.isLattice_and_addCovolume_zmultiples_one_real`, `AddSubgroup.isLattice_and_addCovolume_zmultiples_natCast_real`, `AddSubgroup.discrete_hasAddFundamentalDomain_addCovolume_bot_real`, `AddSubgroup.exists_isLattice_real`, `AddSubgroup.exists_not_isLattice_real`, `Subgroup.exists_isLattice_multiplicative_real`, `Subgroup.exists_not_isLattice_multiplicative_real`, `AddSubgroup.isLattice_of_isZLattice`, `AddSubgroup.toReal_addCovolume_eq_zLattice_covolume`.

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Margulis 1991](https://doi.org/10.1007/978-3-642-51445-6), *Discrete Subgroups of Semisimple Lie Groups*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*


### Serre's Amalgam Decomposition for `SL_2` over a Discrete Valuation Ring and Abramenko's Bound

`PaperLib.GroupTheory.ArithmeticLattice.SerreAmalgam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticLattice/SerreAmalgam.lean) · 43 public theorems · 12 definitions · 1,279 lines

For a discrete valuation ring `O` with fraction field `K` and uniformizer `π : O`, this module develops the standard integral subgroup `dvrIntegralSubgroup O K` (`SL_2(O) ≤ SL_2(K)`), its uniformizer-conjugated counterpart `dvrConjSubgroup O K hπ` (`d⁻¹ SL_2(O) d` for `d = diag(π, 1)`), the entrywise valuation and lift characterizations of both subgroups and their Iwahori intersection, Abramenko's elementary subgroup bound over localizations away from an element, Serre's amalgam decomposition `SL_2(K) ≃ SL_2(O) *_U SL_2(O)^d` via ping-pong on `(Fin 2 → K) \ {0}`, and concrete witnesses over `ℚ⟦X⟧ ↪ ℚ⸨X⸩` and `ℚ[X] ↪ ℚ[T;T⁻¹]`.

**Main declarations**

- `Matrix.SpecialLinearGroup.dvrIntegralSubgroup`, `Matrix.SpecialLinearGroup.mem_dvrIntegralSubgroup_iff`: the integral subgroup `SL_2(O) ≤ SL_2(K)` and its entrywise `v ≤ 1` valuation criterion.
- `Matrix.SpecialLinearGroup.uniformizerDiagGL`, `Matrix.SpecialLinearGroup.dvrConjSubgroup`, `Matrix.SpecialLinearGroup.mem_dvrConjSubgroup_iff_conjGL`, `Matrix.SpecialLinearGroup.mem_dvrConjSubgroup_iff`, `Matrix.SpecialLinearGroup.mem_dvrIntegral_inf_dvrConj_iff`: conjugation by `d = diag(π, 1) ∈ GL_2(K)` and valuation/congruence characterizations of `SL_2(O)^d` and the Iwahori intersection `SL_2(O) ⊓ SL_2(O)^d`.
- `Matrix.SpecialLinearGroup.elementaryGroup_le_sup_conjGL_elementaryGroup`, `Matrix.SpecialLinearGroup.elementaryGroup_le_sup_conjGL_of_even_pow_mul_mem`, `Matrix.SpecialLinearGroup.elementaryGroup_localizationAway_le_sup`, `Matrix.SpecialLinearGroup.map_elementaryGroup_le_sup_conjGL_of_even_pow_mul_mem`, `Matrix.SpecialLinearGroup.map_elementaryGroup_localizationAway_le_dvr_sup`, `Matrix.SpecialLinearGroup.elementaryGroup_le_sup_conj_diag`: Abramenko's elementary bound over commutative rings and localizations away from an element.
- `Matrix.SpecialLinearGroup.dvrIntegralSubgroup_sup_dvrConjSubgroup_eq_top`: generation of `SL_2(K)` by `SL_2(O)` and `SL_2(O)^d`.
- `Matrix.SpecialLinearGroup.serrePushoutMulEquiv`, `Matrix.SpecialLinearGroup.serre_isPushoutSquare_sl2_dvr`, `Matrix.SpecialLinearGroup.serre_conj_notMem_sup_inf`, `Matrix.SpecialLinearGroup.serre_conj_notMem_sup_inf_of_notMem_mul`: Serre's amalgamated free product isomorphism and universal pushout square for `SL_2(K)`, together with its amalgam exclusion specialization.
- `Matrix.SpecialLinearGroup.serre_isPushoutSquare_sl2_laurentSeries`, `Matrix.SpecialLinearGroup.serre_isPushoutSquare_sl2_laurentSeries_rat`, `Matrix.SpecialLinearGroup.elementaryGroup_laurentPolynomial_rat_le_sup`: concrete non-vacuity witnesses over `k⟦X⟧ ↪ k⸨X⸩` (`ℚ⟦X⟧ ↪ ℚ⸨X⸩`) and `ℚ[X] ↪ ℚ[T;T⁻¹]`.

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Abramenko 1996](https://doi.org/10.1007/bfb0094079), *Twin Buildings and Applications to S-Arithmetic Groups*


### Elementary Generation and Perfectness of Symplectic Groups over Local Rings

`PaperLib.GroupTheory.ArithmeticLattice.SymplecticPerfect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticLattice/SymplecticPerfect.lean) · 29 public theorems · 3 definitions · 682 lines

Over a commutative local ring `R`, the standard symplectic group `TauCeti.GLSymplecticFin m R` is generated by its elementary root subgroups (`symplecticElementarySubgroup m R = ⊤`). Combining this with the commutator identities for root subgroups over an arbitrary commutative ring (`TauCeti.GLSymplecticFin.rootSubgroup_mem_commutator_of_three_le` and `rootSubgroup_mem_commutator_of_isUnit_two`), we prove that `Sp(2m, R)` is perfect whenever `3 ≤ m` (and also when `2 ≤ m` and `2` is a unit in `R`). In particular, `Sp(2m, ℤ_[p])` is perfect for every prime `p` and `3 ≤ m`, so every homomorphism from `Sp(2m, ℤ_[p])` into an abelian group (such as `Multiplicative (ZMod 2)`) is trivial.

**Main declarations**

- `TauCeti.gl_eq_top_of_transvection_of_diagonal_of_isLocalRing`: over a commutative local ring, `GL (Fin m) R` is generated by elementary transvections and diagonal unit matrices.
- `TauCeti.GLSymplecticFin.symplecticElementarySubgroup`: the subgroup of `GLSymplecticFin m R` generated by all long- and short-root one-parameter subgroups.
- `TauCeti.GLSymplecticFin.eq_top_of_root_subgroups_of_isLocalRing` and `TauCeti.GLSymplecticFin.symplecticElementarySubgroup_eq_top_of_isLocalRing`: every symplectic matrix over a commutative local ring is a product of root-subgroup elements.
- `TauCeti.GLSymplecticFin.commutator_eq_top_of_isLocalRing` and `TauCeti.GLSymplecticFin.commutator_eq_top_of_isLocalRing_of_isUnit_two`: perfectness of `GLSymplecticFin m R` over any commutative local ring for `3 ≤ m` (or `2 ≤ m` with `2 ∈ Rˣ`).
- `TauCeti.GLSymplecticFin.commutator_glSymplecticFin_padicInt_eq_top`, `TauCeti.GLSymplecticFin.hom_abelian_eq_one_of_glSymplecticFin_padicInt`, and `TauCeti.GLSymplecticFin.subsingleton_hom_abelian_of_glSymplecticFin_padicInt`: specialization to `ℤ_[p]` and vanishing of homomorphisms to abelian groups (in particular `𝔽₂`).
- `TauCeti.GLSymplecticFin.nontrivial_glSymplecticFin_of_pos`, `TauCeti.GLSymplecticFin.exists_nontrivial_hom_zmod_two_glSymplecticFin_one_zmod_two`, and `TauCeti.GLSymplecticFin.commutator_glSymplecticFin_one_zmod_two_ne_top`: nontriviality and sharpness witnesses (`Sp(2, 𝔽₂) ≃ S₃` is not perfect).

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Klingenberg 1963](https://doi.org/10.2307/2373212), *Symplectic Groups Over Local Rings*


