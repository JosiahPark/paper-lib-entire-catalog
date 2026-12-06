# Subgroup Growth

Area `PaperLib.GroupTheory.SubgroupGrowth` of DeepMind's PaperLib: 9 modules, 469 public theorems, 88 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianZeta` | 32 | Sublattice Counting in Free Abelian Groups and Bushnell–Reiner–Solomon Identities |
| `Basic` | 77 | Marshall Hall's Theorem, Functoriality, and Two-Way Finite-Index Subgroup Transfer |
| `Defs` | 55 | Finite-Index Subgroup Slices, Subgroup Growth Sequences, and Cumulative Decompositions |
| `MaximalGrowth` | 78 | Maximal Subgroup Growth, Growth Exponent, and Probabilistic Generation |
| `MaximalGrowthBounds` | 38 | Maximal-Subgroup Growth Bounds and Generation-Threshold Comparison |
| `Polycyclic` | 35 | Polycyclic Groups, Cyclic-Quotient Subgroup Growth Bounds, and Hirsch's Theorem |
| `PolynomialGrowth` | 58 | Polynomial Subgroup Growth, Virtual Polycyclicity, and Growth Dichotomies |
| `VerbalEllipticity` | 30 | Verbal Widths and Verbal Ellipticity of Virtually Polycyclic Groups |
| `WohlfahrtFormula` | 66 | Transitive Permutation Actions, Wohlfahrt's Formula, and Hall's Free-Group Recurrence |

### Sublattice Counting in Free Abelian Groups and Bushnell–Reiner–Solomon Identities

`PaperLib.GroupTheory.SubgroupGrowth.AbelianZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SubgroupGrowth/AbelianZeta.lean) · 32 public theorems · 8 definitions · 818 lines

Subgroup growth of free abelian groups `Fin d → Multiplicative ℤ` (isomorphic to $\mathbb{Z}^d$), split short-exact coset-lift bijections over `Multiplicative ℤ`, the identity-twist endomorphism on `ArithmeticFunction ℕ`, Bushnell–Reiner–Solomon Dirichlet convolution factorizations, multiplicativity and prime-power formulas, polynomial growth bounds, and surjective abelianization lower bounds.

**Main declarations**

- `ArithmeticFunction.idTwistHom`, `ArithmeticFunction.idTwistHom_def`, `ArithmeticFunction.idTwistHom_apply`, `ArithmeticFunction.idTwistHom_zeta`, `ArithmeticFunction.idTwistHom_pow`, `ArithmeticFunction.IsMultiplicative.idTwistHom`.
- `Group.subgroupGrowth_of_subsingleton`, `Group.subgroupGrowth_freeAbelian_zero_of_two_le`, `Group.splitIntExtSubgroupsEquiv`, `Group.splitIntExtSubgroupsEquiv_comap`, `Group.splitIntExtSubgroupsEquiv_divisor_coe`, `Group.HasFiniteSubgroupGrowth.of_splitIntExt`, `Group.subgroupGrowth_eq_sum_divisors_of_splitIntExt`, `Group.subgroupGrowth_freeAbelian_succ`.
- `Group.subgroupGrowthArith`, `Group.subgroupGrowthArith_def`, `Group.subgroupGrowthArith_apply`, `Group.subgroupGrowthArith_congr`, `Group.subgroupGrowthArith_freeAbelian_zero`, `Group.subgroupGrowthArith_freeAbelian_succ_eq_idTwistHom_mul_zeta`, `Group.subgroupGrowthArith_freeAbelian_eq_prod_pow`, `Group.subgroupGrowthArith_freeAbelian_succ`, `Group.isMultiplicative_subgroupGrowthArith_freeAbelian`, `Group.subgroupGrowth_freeAbelian_mul_of_coprime`, `Group.subgroupGrowth_freeAbelian_eq_prod_primeFactors`, `Group.subgroupGrowth_freeAbelian_one`, `Group.subgroupGrowth_freeAbelian_two`, `Group.subgroupGrowth_freeAbelian_prime`, `Group.subgroupGrowth_freeAbelian_prime_pow_succ`.
- `Group.pow_pred_le_subgroupGrowth_freeAbelian`, `Group.subgroupGrowth_freeAbelian_le_pow`, `Group.cumulSubgroupGrowth_freeAbelian_le_pow`, `Group.subgroupGrowth_freeAbelian_le_normalSubgroupGrowth_of_surjective`, `Group.pow_pred_le_normalSubgroupGrowth_of_surjective_freeAbelian`, `Group.pow_pred_le_subgroupGrowth_of_surjective_freeAbelian`.

**Sources**: [Solomon 1977](https://doi.org/10.1016/0001-8708(77)90044-5), *Zeta functions and integral representation theory*; [Bushnell & Reiner 1980](https://doi.org/10.1007/bf01159955), *Zeta functions of arithmetic orders and Solomon's conjectures*; [Lubotzky & Segal 2003](https://doi.org/10.1007/978-3-0348-8965-0), *Subgroup Growth*; [du Sautoy & Grunewald 2000](https://doi.org/10.2307/2661355), *Analytic Properties of Zeta Functions and Subgroup Growth*


### Marshall Hall's Theorem, Functoriality, and Two-Way Finite-Index Subgroup Transfer

`PaperLib.GroupTheory.SubgroupGrowth.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SubgroupGrowth/Basic.lean) · 77 public theorems · 17 definitions · 948 lines

Structural and quantitative subgroup growth theory on groups `G` built upon `PaperLib.GroupTheory.SubgroupGrowth.Defs`: Marshall Hall's finiteness theorem and factorial rank bounds, isomorphism equivalences on all four exact and cumulative slices, surjective homomorphism pullback embeddings and monotonicity bounds, two-way quantitative finite-index subgroup transfer via subgroup inclusion and partial left-coset lifts, and `[Nontrivial]` witnesses on `Multiplicative ℤ` and `ℕ → Multiplicative (ZMod 2)`.

**Main declarations**

- `Group.natCard_perm_fixed_eq_factorial_pred`, `Group.card_hom_perm_le_factorial_pow_rank`, `Group.exists_injective_subgroupsOfIndex_prod_perm_hom`, `Group.instHasFiniteSubgroupGrowthOfFG`, `Group.factorial_pred_mul_subgroupGrowth_le_card_hom`, `Group.factorial_pred_mul_subgroupGrowth_le_pow_rank`, `Group.subgroupGrowth_le_mul_factorial_pow_rank_sub_one`.
- `MulEquiv.subgroupsOfIndexEquiv`, `MulEquiv.subgroupsOfIndexLeEquiv`, `MulEquiv.normalSubgroupsOfIndexEquiv`, `MulEquiv.normalSubgroupsOfIndexLeEquiv`, `Group.subgroupGrowth_congr`, `Group.cumulSubgroupGrowth_congr`, `Group.normalSubgroupGrowth_congr`, `Group.cumulNormalSubgroupGrowth_congr`, `Group.hasFiniteSubgroupGrowth_congr`.
- `Group.comapSubgroupsOfIndexEmb`, `Group.comapSubgroupsOfIndexLeEmb`, `Group.comapNormalSubgroupsOfIndexEmb`, `Group.comapNormalSubgroupsOfIndexLeEmb`, `Group.HasFiniteSubgroupGrowth.of_surjective`, `Group.subgroupGrowth_le_of_surjective`, `Group.cumulSubgroupGrowth_le_of_surjective`, `Group.normalSubgroupGrowth_le_of_surjective`, `Group.cumulNormalSubgroupGrowth_le_of_surjective`.
- `Group.mapSubtypeSubgroupsOfIndexEmb`, `Group.mapSubtypeSubgroupsOfIndexLeEmb`, `Group.subgroupOf_mem_subgroupsOfIndexLe`, `Group.restrictSubgroupOfIndexLe`, `Group.partialCosetLift`, `Group.partialCosetLift_eq_none_iff`, `Group.partialCosetLift_eq_some_of_mem`, `Group.mul_mem_iff_partialCosetLift_eq_some`, `Group.finiteIndexSubgroupLiftCode`, `Group.injective_finiteIndexSubgroupLiftCode`, `Group.hasFiniteSubgroupGrowth_iff_of_finiteIndex`, `Group.subgroupGrowth_subgroup_le`, `Group.cumulSubgroupGrowth_subgroup_le`, `Group.cumulSubgroupGrowth_le_mul_pow_of_finiteIndex`.
- `Group.eq_zmultiples_of_index_eq`, `Group.subgroupsOfIndex_multiplicative_int`, `Group.normalSubgroupsOfIndex_multiplicative_int`, `Group.subgroupGrowth_multiplicative_int`, `Group.normalSubgroupGrowth_multiplicative_int`, `Group.cumulSubgroupGrowth_multiplicative_int`, `Group.cumulNormalSubgroupGrowth_multiplicative_int`, `Group.infinite_subgroupsOfIndex_two_pi_nat_zmod_two`, `Group.not_hasFiniteSubgroupGrowth_pi_nat_zmod_two`.

**Sources**: [Lubotzky & Segal 2003](https://doi.org/10.1007/978-3-0348-8965-0), *Subgroup Growth*; [Hall 1949](https://doi.org/10.4153/cjm-1949-017-2), *Subgroups of Finite Index in Free Groups*


### Finite-Index Subgroup Slices, Subgroup Growth Sequences, and Cumulative Decompositions

`PaperLib.GroupTheory.SubgroupGrowth.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SubgroupGrowth/Defs.lean) · 55 public theorems · 9 definitions · 441 lines

Flags: 4 formalization caveats

Foundational definitions and slice/count API for subgroup growth and normal subgroup growth on groups `G`: exact and cumulative finite-index subgroup slices (`Group.subgroupsOfIndex`, `Group.subgroupsOfIndexLe`, `Group.normalSubgroupsOfIndex`, `Group.normalSubgroupsOfIndexLe`), pointwise and cumulative subgroup counting functions (`Group.subgroupGrowth`, `Group.cumulSubgroupGrowth`, `Group.normalSubgroupGrowth`, `Group.cumulNormalSubgroupGrowth`, guarded at `n = 0`), the finitary subgroup growth class `Group.HasFiniteSubgroupGrowth`, boundary evaluations at indices `0` and `1`, interval-union and cumulative sum decompositions, monotonicity, and commutative-group slice coincidence.

**Main declarations**

- `Group.subgroupsOfIndex`, `Group.subgroupsOfIndexLe`, `Group.normalSubgroupsOfIndex`, `Group.normalSubgroupsOfIndexLe`, `Group.subgroupGrowth`, `Group.cumulSubgroupGrowth`, `Group.normalSubgroupGrowth`, `Group.cumulNormalSubgroupGrowth`.
- `Group.HasFiniteSubgroupGrowth`, `Group.hasFiniteSubgroupGrowth_iff`, `Group.hasFiniteSubgroupGrowth_iff_forall_subgroupsOfIndexLe`, `Group.instHasFiniteSubgroupGrowthOfFinite`.
- `Group.subgroupsOfIndex_one`, `Group.subgroupsOfIndexLe_zero`, `Group.subgroupsOfIndexLe_one`, `Group.subgroupsOfIndexLe_eq_biUnion_Icc`, `Group.pairwiseDisjoint_subgroupsOfIndex`, `Group.normalSubgroupsOfIndex_one`, `Group.normalSubgroupsOfIndexLe_zero`, `Group.normalSubgroupsOfIndexLe_one`, `Group.normalSubgroupsOfIndexLe_eq_biUnion_Icc`.
- `Group.normalSubgroupsOfIndex_eq_subgroupsOfIndex`, `Group.normalSubgroupsOfIndexLe_eq_subgroupsOfIndexLe`, `Group.normalSubgroupGrowth_eq_subgroupGrowth`, `Group.cumulNormalSubgroupGrowth_eq_cumulSubgroupGrowth`.
- `Group.cumulSubgroupGrowth_eq_sum_Icc`, `Group.cumulSubgroupGrowth_eq_sum_range`, `Group.cumulNormalSubgroupGrowth_eq_sum_Icc`, `Group.cumulNormalSubgroupGrowth_eq_sum_range`, `Group.subgroupGrowth_le_cumulSubgroupGrowth`, `Group.cumulSubgroupGrowth_mono`, `Group.normalSubgroupGrowth_le_subgroupGrowth`, `Group.cumulNormalSubgroupGrowth_le_cumulSubgroupGrowth`.

**Sources**: [Lubotzky & Segal 2003](https://doi.org/10.1007/978-3-0348-8965-0), *Subgroup Growth*; [Hall 1949](https://doi.org/10.4153/cjm-1949-017-2), *Subgroups of Finite Index in Free Groups*


### Maximal Subgroup Growth, Growth Exponent, and Probabilistic Generation

`PaperLib.GroupTheory.SubgroupGrowth.MaximalGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SubgroupGrowth/MaximalGrowth.lean) · 78 public theorems · 8 definitions · 1,216 lines

Flags: 5 formalization caveats

Maximal-subgroup index slices (`Group.maximalSubgroupsOfIndex`), the maximal-subgroup counting function $m_s(G)$ (`Group.maximalSubgroupGrowth`), the maximal-subgroup growth exponent $\mathcal{M}(G)$ (`Group.maxSubgroupGrowthExponent`), the $k$-tuple random generation probability $P_G(k)$ (`Group.probGen`), and the probabilistic generation thresholds $\nu_\eta(G)$ (`Group.probGenThreshold`) and $\nu(G) = \nu_e(G)$ (`Group.probGenThresholdExp`).

**Main declarations**

- `Group.maximalSubgroupsOfIndex`, `Group.maximalSubgroupGrowth`, `Group.maximalSubgroupsOfIndex_subset_subgroupsOfIndex`, `Group.maximalSubgroupGrowth_le_subgroupGrowth`, `Group.maximalSubgroupsOfIndex_zero`, `Group.maximalSubgroupsOfIndex_one`, `Group.maximalSubgroupGrowth_zero`, `Group.maximalSubgroupGrowth_one`, `Group.maximalSubgroupGrowth_eq_zero_of_lt_minimalProperIndex`, `Group.exists_isCoatom_index_eq_minimalProperIndex`, `Group.maximalSubgroupGrowth_minimalProperIndex_pos`, `Group.minimalProperIndex_eq_sInf_maximalSubgroupGrowth_pos`, `MulEquiv.maximalSubgroupsOfIndexEquiv`, `MulEquiv.maximalSubgroupGrowth_eq`, `Group.comapMaximalSubgroupsOfIndexEmb`, `Group.maximalSubgroupGrowth_le_of_surjective`, `Group.maximalSubgroupGrowth_eq_zero_of_card_lt`, `Group.maximalSubgroupGrowth_isPGroup_ne`, `Group.maximalSubgroupGrowth_isPGroup_prime`.
- `Group.maxSubgroupGrowthExponent`, `Group.maxSubgroupGrowthExponent_nonneg`, `Group.le_maxSubgroupGrowthExponent_of_pos`, `Group.maximalSubgroupGrowth_le_rpow_maxSubgroupGrowthExponent`, `Group.maxSubgroupGrowthExponent_le_iff`, `Group.exists_index_eq_maxSubgroupGrowthExponent`, `MulEquiv.maxSubgroupGrowthExponent_eq`, `Group.maxSubgroupGrowthExponent_le_of_surjective`, `Group.maxSubgroupGrowthExponent_isPGroup`, `Group.rank_sub_one_le_maxSubgroupGrowthExponent_isPGroup`, `Group.maxSubgroupGrowthExponent_lt_rank_isPGroup`, `Group.maxSubgroupGrowthExponent_eq_zero_of_isCyclic`.
- `Group.probGen`, `Group.probGenThreshold`, `Group.probGenThresholdExp`, `Group.probGen_nonneg`, `Group.probGen_le_one`, `Group.probGen_mono`, `Group.probGen_pos_iff_rank_le`, `Group.probGen_eq_zero_iff_lt_rank`, `Group.probGen_eq_zero_of_lt_rank`, `Group.one_sub_probGen_le_sum_maximalSubgroupGrowth`, `Group.one_sub_probGen_le_of_maxSubgroupGrowthExponent`, `Group.exists_probGen_ge_of_lt_one`, `Group.exists_probGen_ge_one_div`, `Group.one_le_probGenThreshold`, `Group.one_div_le_probGen_probGenThreshold`, `Group.probGenThreshold_le_of_le`, `Group.rank_le_probGenThreshold`, `Group.probGenThreshold_anti_on`, `Group.probGenThreshold_le_ceil_maxSubgroupGrowthExponent`, `Group.probGenThreshold_le_maxSubgroupGrowthExponent_add`, `Group.one_le_probGenThresholdExp`, `Group.one_div_exp_le_probGen_probGenThresholdExp`, `Group.rank_le_probGenThresholdExp`, `Group.probGenThresholdExp_le_ceil_maxSubgroupGrowthExponent`, `Group.probGenThresholdExp_le_maxSubgroupGrowthExponent_add`, `MulEquiv.probGen_eq`, `MulEquiv.probGenThreshold_eq`, `MulEquiv.probGenThresholdExp_eq`, `Group.probGen_le_of_surjective`, `Group.probGenThreshold_le_of_surjective`, `Group.probGenThresholdExp_le_of_surjective`.
- `Group.maximalSubgroupGrowth_multiplicative_zmod_four_two`, `Group.maxSubgroupGrowthExponent_multiplicative_zmod_four`, `Group.probGen_multiplicative_zmod_four_one`, `Group.maximalSubgroupGrowth_multiplicative_zmod_two_prod_two`, `Group.maxSubgroupGrowthExponent_multiplicative_zmod_two_prod`, `Group.probGen_multiplicative_zmod_two_prod_one`.

**Sources**: [Mann & Shalev 1996](https://doi.org/10.1007/bf02937317), *Simple groups, maximal subgroups, and probabilistic aspects of profinite groups*; [Kantor & Lubotzky 1990](https://doi.org/10.1007/bf00181465), *The probability of generating a finite classical group*; [Lubotzky & Segal 2003](https://doi.org/10.1007/978-3-0348-8965-0), *Subgroup Growth*; [Guralnick & Wilson 2000](https://doi.org/10.1112/s0024611500012569), *The Probability of Generating a Finite Soluble Group*


### Maximal-Subgroup Growth Bounds and Generation-Threshold Comparison

`PaperLib.GroupTheory.SubgroupGrowth.MaximalGrowthBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SubgroupGrowth/MaximalGrowthBounds.lean) · 38 public theorems · 6 definitions · 897 lines

Under standard Lean axioms, maximal-subgroup growth bound predicates, algebraic constant bounds, unconditional positive witnesses across cyclic groups, $p$-groups, and non-nilpotent solvable groups, and hypothesis sharpness counterexamples on elementary abelian $2$-groups and factorial direct powers of alternating groups.

**Main declarations**

- `Group.SatisfiesLucchiniMoscatielloBoundAt`, `Group.satisfiesLucchiniMoscatielloBoundAt_def`, `Group.satisfiesLucchiniMoscatielloBoundAt_iff`, `Group.SatisfiesLucchiniMoscatielloBound`, `Group.satisfiesLucchiniMoscatielloBound_def`, `Group.satisfiesLucchiniMoscatielloBound_iff`, `MulEquiv.satisfiesLucchiniMoscatielloBoundAt_iff`, `MulEquiv.satisfiesLucchiniMoscatielloBound_iff`, `Group.satisfiesLucchiniMoscatielloBound_of_isPGroup`, `Group.satisfiesLucchiniMoscatielloBound_of_isCyclic`, `Group.probGen_lt_one`, `Group.probGenThreshold_eq_zero_of_le_one`, `Group.probGen_multiplicative_zmod_two_prod_two`, `Group.probGen_multiplicative_zmod_two_prod_three`, `Group.probGenThreshold_multiplicative_zmod_two_prod_two`, `Group.not_satisfiesLucchiniMoscatielloBoundAt_multiplicative_zmod_two_prod_quarter`, `Group.lucchiniMoscatiello_additive_constant_sharpness_multiplicative_zmod_two_prod`.
- `Group.SatisfiesLubotzkyGrowthBound`, `Group.satisfiesLubotzkyGrowthBound_def`, `Group.satisfiesLubotzkyGrowthBound_iff`, `Group.SatisfiesLubotzkyGrowthBoundBaseTwo`, `Group.satisfiesLubotzkyGrowthBoundBaseTwo_def`, `Group.satisfiesLubotzkyGrowthBoundBaseTwo_iff`, `MulEquiv.satisfiesLubotzkyGrowthBound_iff`, `MulEquiv.satisfiesLubotzkyGrowthBoundBaseTwo_iff`, `Group.SatisfiesLubotzkyGrowthBound.to_satisfiesLubotzkyGrowthBoundBaseTwo_of_four_le_card`, `Group.satisfiesLubotzkyGrowthBound_of_isPGroup`, `Group.satisfiesLubotzkyGrowthBoundBaseTwo_of_isPGroup`, `Group.satisfiesLubotzkyGrowthBound_of_isCyclic`, `Group.satisfiesLubotzkyGrowthBoundBaseTwo_of_isCyclic`, `Group.lubotzky_linear_rank_term_sharpness_elemAbelian_nine`.
- `Group.solvableMaximalGrowthConst`, `Group.solvableMaximalGrowthConst_def`, `Group.three_lt_solvableMaximalGrowthConst`, `Group.solvableMaximalGrowthConst_lt_thirteen_div_four`, `Group.SatisfiesSolvableMaximalGrowthBound`, `Group.satisfiesSolvableMaximalGrowthBound_def`, `Group.satisfiesSolvableMaximalGrowthBound_iff`, `MulEquiv.satisfiesSolvableMaximalGrowthBound_iff`, `Group.SatisfiesSolvableMaximalGrowthBound.maxSubgroupGrowthExponent_le_thirteen_div_four`, `Group.satisfiesSolvableMaximalGrowthBound_of_isPGroup`, `Group.satisfiesSolvableMaximalGrowthBound_of_isCyclic`, `Group.satisfiesSolvableMaximalGrowthBound_perm_fin_three`, `Group.not_satisfiesSolvableMaximalGrowthBound_finPi_factorial_alternating_twenty`.

**Sources**: [Lubotzky 2002](https://doi.org/10.1016/s0021-8693(02)00528-8), *The expected number of random elements to generate a finite group*; [Mann & Shalev 1996](https://doi.org/10.1007/bf02937317), *Simple groups, maximal subgroups, and probabilistic aspects of profinite groups*; [Lubotzky & Segal 2003](https://doi.org/10.1007/978-3-0348-8965-0), *Subgroup Growth*; [Guralnick & Wilson 2000](https://doi.org/10.1112/s0024611500012569), *The Probability of Generating a Finite Soluble Group*


### Polycyclic Groups, Cyclic-Quotient Subgroup Growth Bounds, and Hirsch's Theorem

`PaperLib.GroupTheory.SubgroupGrowth.Polycyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SubgroupGrowth/Polycyclic.lean) · 35 public theorems · 9 definitions · 975 lines

Theory of polycyclic series and polycyclic groups, quantitative subgroup growth bounds along normal extensions with cyclic quotients, central commutator bilinearity and finite generation of lower central series quotients, closure properties of polycyclic groups (subgroups, quotients, extensions, finite products, finitely generated commutative groups, and finite solvable groups), Hirsch's theorem that every finitely generated nilpotent group is polycyclic, and `[Nontrivial]` positive and negative witnesses on `DihedralGroup 0` and `FreeGroup (Fin 2)`.

**Main declarations**

- `Subgroup.IsPolycyclicSeries`, `Subgroup.isPolycyclicSeries_def`, `Subgroup.isPolycyclicSeries_iff`, `Group.IsPolycyclic`, `Group.isPolycyclic_def`, `Group.isPolycyclic_iff`.
- `Group.eq_zpowers_pow_of_index_eq`, `Group.subgroupsOfIndex_subsingleton_of_isCyclic`, `Group.subgroupGrowth_le_one_of_isCyclic`, `Group.cumulSubgroupGrowth_le_of_isCyclic`, `Group.HasFiniteSubgroupGrowth.of_normal_quotient_isCyclic`, `Group.subgroupGrowth_le_sum_divisors_of_normal_quotient_isCyclic`, `Group.sum_divisors_mul_subgroupGrowth_le_sq_mul_cumulSubgroupGrowth`, `Group.subgroupGrowth_le_sq_mul_cumulSubgroupGrowth_of_normal_quotient_isCyclic`.
- `Group.commutatorElement_mem_lowerCentralSeries_succ`, `Group.LowerCentralSeriesQuotient`, `Group.LowerCentralQuotient`, `Group.map_lowerCentralSeries_le_center_quotient`, `Group.lowerCentralQuotientToQuotient`, `Group.instIsMulCommutativeLowerCentralQuotient`, `Group.instCommGroupLowerCentralQuotient`, `Group.lowerCentralQuotientToQuotient_injective`, `Group.lowerCentralCommutatorBihom`, `Group.lowerCentralCommutatorBihom_mk_mk`, `Group.instFGLowerCentralQuotient`.
- `Group.IsPolycyclic.fg`, `Group.IsPolycyclic.isSolvable`, `Group.isPolycyclic_congr`, `Group.instIsPolycyclicOfSubsingleton`, `Group.instIsPolycyclicOfIsCyclic`, `Group.IsPolycyclic.of_surjective`, `Group.instIsPolycyclicQuotient`, `Group.IsPolycyclic.subgroup`, `Group.IsPolycyclic.of_normal_of_quotient`, `Group.instIsPolycyclicProd`, `Group.instIsPolycyclicPi`, `Group.IsPolycyclic.of_commGroup_fg`, `Group.IsPolycyclic.of_finite_isSolvable`, `Group.IsPolycyclic.of_fg_isNilpotent`, `DihedralGroup.instIsPolycyclicZero`, `DihedralGroup.not_isMulCommutative_zero`, `Subgroup.isPolycyclicSeries_bot_top_multiplicative_int`, `Subgroup.not_isPolycyclicSeries_bot_top_dihedralGroup_zero`, `Group.not_isPolycyclic_freeGroup_two`.

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Lubotzky & Segal 2003](https://doi.org/10.1007/978-3-0348-8965-0), *Subgroup Growth*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Polynomial Subgroup Growth, Virtual Polycyclicity, and Growth Dichotomies

`PaperLib.GroupTheory.SubgroupGrowth.PolynomialGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SubgroupGrowth/PolynomialGrowth.lean) · 58 public theorems · 5 definitions · 887 lines

Asymptotic polynomial subgroup growth (`Group.HasPolynomialSubgroupGrowth`), virtual polycyclicity (`Group.IsVirtuallyPolycyclic`), virtual commutativity (`Group.IsVirtuallyCommutative`), and abstract commensurability (`Group.IsAbstractlyCommensurable`) across arbitrary groups. We establish the totalized-cardinality guard and normal-core factorial index bounds on `subgroupsOfIndex`, the equivalence between pointwise and cumulative polynomial subgroup growth, permanence under isomorphisms, surjective homomorphisms, cyclic-quotient normal extensions, finite-index subgroups, and abstract commensurability, the Schreier finite-generation equivalence across finite-index subgroups, Segal's theorem for polycyclic, virtually polycyclic, finitely generated commutative, finitely generated nilpotent, and finitely generated virtually nilpotent groups, Pride's superexponential obstruction for non-abelian free groups and large groups (`Group.IsLarge`), and the strict separation of all five structural and subgroup growth regimes on `Multiplicative ℤ`, `DihedralGroup 0`, `Multiplicative ℚ`, `FreeGroup (Fin 2)`, and `ℕ → Multiplicative (ZMod 2)`.

**Main declarations**

- `Subgroup.subgroupOfSymmMulEquiv`.
- `Group.subgroupGrowth_two_pi_nat_zmod_two`, `Group.index_normalCore_bounds_of_mem_subgroupsOfIndex`, `Group.normalCore_mem_normalSubgroupsOfIndexLe`.
- `Group.HasPolynomialSubgroupGrowth`, `Group.hasPolynomialSubgroupGrowth_iff`, `Group.instHasPolynomialSubgroupGrowthOfFinite`, `Group.hasPolynomialSubgroupGrowth_iff_exists_real`.
- `Group.IsVirtuallyPolycyclic`, `Group.isVirtuallyPolycyclic_iff`, `Group.instIsVirtuallyPolycyclicOfIsPolycyclic`, `Group.instIsVirtuallyPolycyclicOfFinite`, `Group.isVirtuallyPolycyclic_congr`, `Group.IsVirtuallyPolycyclic.subgroup`, `Group.isVirtuallyPolycyclic_iff_of_finiteIndex`.
- `Group.IsVirtuallyCommutative`, `Group.isVirtuallyCommutative_iff`, `Group.instIsVirtuallyCommutativeOfIsMulCommutative`, `Group.instIsVirtuallyCommutativeOfIsVirtuallyCyclic`, `Group.isVirtuallyCommutative_congr`, `Group.isVirtuallyCommutative_iff_of_finiteIndex`, `Group.IsVirtuallyCommutative.isVirtuallyNilpotent`.
- `Group.IsAbstractlyCommensurable`, `Group.isAbstractlyCommensurable_def`, `Group.isAbstractlyCommensurable_iff`, `Group.IsAbstractlyCommensurable.refl`, `Group.IsAbstractlyCommensurable.symm`, `Group.IsAbstractlyCommensurable.trans`, `Group.IsAbstractlyCommensurable.of_mulEquiv`, `Group.IsAbstractlyCommensurable.of_finiteIndex`.
- `Group.hasPolynomialSubgroupGrowth_iff_cumulSubgroupGrowth`, `Group.hasPolynomialSubgroupGrowth_congr`, `Group.HasPolynomialSubgroupGrowth.of_surjective`, `Group.HasPolynomialSubgroupGrowth.of_normal_quotient_isCyclic`, `Group.hasPolynomialSubgroupGrowth_iff_of_finiteIndex`, `Group.IsAbstractlyCommensurable.hasFiniteSubgroupGrowth_iff`, `Group.IsAbstractlyCommensurable.hasPolynomialSubgroupGrowth_iff`, `Group.IsAbstractlyCommensurable.isVirtuallyPolycyclic_iff`, `Group.IsAbstractlyCommensurable.isVirtuallyCommutative_iff`.
- `Group.fg_iff_fg_of_finiteIndex`, `Group.IsAbstractlyCommensurable.fg_iff`.
- `Group.instHasPolynomialSubgroupGrowthOfIsPolycyclic`, `Group.instHasPolynomialSubgroupGrowthOfIsVirtuallyPolycyclic`, `Group.HasPolynomialSubgroupGrowth.of_commGroup_fg`, `Group.HasPolynomialSubgroupGrowth.of_fg_isNilpotent`, `Group.IsVirtuallyPolycyclic.of_fg_isVirtuallyNilpotent`, `Group.HasPolynomialSubgroupGrowth.of_fg_isVirtuallyNilpotent`.
- `Group.not_hasPolynomialSubgroupGrowth_freeGroup`, `Group.not_hasPolynomialSubgroupGrowth_freeGroup_of_two_le_card`, `Group.IsLarge.not_hasPolynomialSubgroupGrowth`.
- `Group.unbounded_cumulSubgroupGrowth_multiplicative_int`, `Group.regime_multiplicative_int`, `DihedralGroup.instIsVirtuallyCommutative`, `DihedralGroup.not_isNilpotent_zero`, `Group.isAbstractlyCommensurable_multiplicative_int_dihedralGroup_zero`, `Group.regime_dihedralGroup_zero`, `Group.subgroupsOfIndex_multiplicative_rat_of_two_le`, `Group.subgroupGrowth_multiplicative_rat_of_two_le`, `Group.instHasPolynomialSubgroupGrowthMultiplicativeRat`, `Group.cumulSubgroupGrowth_multiplicative_rat`, `Group.not_fg_multiplicative_rat`, `Group.not_isPolycyclic_multiplicative_rat`, `Group.not_isVirtuallyPolycyclic_multiplicative_rat`, `Group.regime_multiplicative_rat`, `Group.not_isVirtuallyPolycyclic_freeGroup_two`, `Group.not_isVirtuallyCommutative_freeGroup_two`, `Group.not_isAbstractlyCommensurable_multiplicative_int_freeGroup_two`, `Group.regime_freeGroup_two`, `Group.not_hasPolynomialSubgroupGrowth_pi_nat_zmod_two`, `Group.regime_pi_nat_zmod_two`.

**Sources**: [Lubotzky, Mann & Segal 1993](https://doi.org/10.1007/bf02808118), *Finitely generated groups of polynomial subgroup growth*; [Lubotzky & Mann 1991](https://doi.org/10.1007/bf01245088), *On groups of polynomial subgroup growth*; [Lubotzky & Segal 2003](https://doi.org/10.1007/978-3-0348-8965-0), *Subgroup Growth*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*


### Verbal Widths and Verbal Ellipticity of Virtually Polycyclic Groups

`PaperLib.GroupTheory.SubgroupGrowth.VerbalEllipticity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SubgroupGrowth/VerbalEllipticity.lean) · 30 public theorems · 4 definitions · 529 lines

This module develops finite verbal width (`Group.HasVerbalWidth`, `Group.HasFiniteVerbalWidth`) and verbal ellipticity (`Group.IsVerballyElliptic`) for arbitrary groups, finiteness of periodic virtually polycyclic groups (`Group.finite_of_isVirtuallyPolycyclic_of_periodic`), finite index of Burnside power verbal subgroups in virtually polycyclic groups (`Group.finiteIndex_verbalSubgroup_exponentWord_of_isVirtuallyPolycyclic`), normal-core exponent containment (`Group.verbalSubgroup_exponentWord_normalCore_le`), the Segal–Stroud verbal ellipticity theorem for virtually polycyclic groups (`Group.segal_isVerballyElliptic_of_isVirtuallyPolycyclic`, proved under standard Lean axioms via `PaperLib.GroupTheory.Subgroup.SubgroupGrowth.VerbalEllipticityProof`), its consequences for bounded power representations inside finite-index subgroups (`Group.exists_finiteIndex_pow_width_le_subgroup`), and base-case and sharpness witnesses on abelian groups and `FreeGroup ℕ`.

**Main declarations**

- `Group.HasVerbalWidth`, `Group.hasVerbalWidth_def`, `Group.hasVerbalWidth_iff`, `Group.hasVerbalWidth_iff_exists_fin`, `Group.HasVerbalWidth.mono`, `Group.HasVerbalWidth.of_surjective`, `Group.HasFiniteVerbalWidth`, `Group.hasFiniteVerbalWidth_def`, `Group.hasFiniteVerbalWidth_iff`, `Group.HasFiniteVerbalWidth.of_surjective`, `Group.IsVerballyElliptic`, `Group.isVerballyElliptic_def`, `Group.isVerballyElliptic_iff`, `Group.IsVerballyElliptic.of_surjective`, `MulEquiv.hasVerbalWidth_iff`, `MulEquiv.hasFiniteVerbalWidth_iff`, `MulEquiv.isVerballyElliptic_iff`, `Group.SegalVerballyElliptic`.
- `Group.IsVirtuallyPolycyclic.of_surjective`, `Group.finite_of_isPolycyclic_of_periodic`, `Group.finite_of_isVirtuallyPolycyclic_of_periodic`, `Group.finiteIndex_verbalSubgroup_exponentWord_of_isVirtuallyPolycyclic`, `Group.verbalSubgroup_exponentWord_normalCore_le`: proved under standard Lean axioms, virtually polycyclic finiteness and verbal-power subgroup lemmas.
- `Group.hasVerbalWidth_one_of_commGroup`, `Group.isVerballyElliptic_of_commGroup`, `Group.isVerballyElliptic_multiplicative_int`, `Group.isVerballyElliptic_multiplicative_zmod_two`, `Group.not_hasFiniteVerbalWidth_commutatorWord_freeGroup_nat`, `Group.not_isVerballyElliptic_freeGroup_nat`: proved under standard Lean axioms, positive base-case witnesses and hypothesis-sharpness counterexamples.
- `Group.segal_isVerballyElliptic_of_isVirtuallyPolycyclic`: Segal–Stroud verbal ellipticity theorem for virtually polycyclic groups (proved under standard Lean axioms).
- `Group.segalVerballyElliptic`, `Group.hasFiniteVerbalWidth_of_isVirtuallyPolycyclic`, `Group.exists_finiteIndex_pow_width_le_subgroup`: consequences of Segal–Stroud verbal ellipticity.

**Sources**: [Segal 2009](https://openalex.org/W624974117), *Words: Notes on Verbal Width in Groups*; [Roman'kov 1982](https://doi.org/10.1007/bf01987820), *Width of verbal subgroups in solvable groups*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*


### Transitive Permutation Actions, Wohlfahrt's Formula, and Hall's Free-Group Recurrence

`PaperLib.GroupTheory.SubgroupGrowth.WohlfahrtFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SubgroupGrowth/WohlfahrtFormula.lean) · 66 public theorems · 22 definitions · 990 lines

Flags: 2 formalization caveats

Enumerative theory of finite-index subgroups via permutation homomorphisms `G →* Equiv.Perm (Fin n)` and transitive permutation representations: permutation homomorphism counts (`Group.permHomCount`), transitive permutation homomorphisms (`MonoidHom.IsTransitivePerm`, `Group.transitivePermHoms`, `Group.transitivePermHomCount`), formal power-series generating functions (`Group.permHomExpSeries`, `Group.subgroupGrowthShiftSeries`), the unconditional Dey–Hall pointed-coset bijection (`Group.deyHallEquiv`), Wohlfahrt's orbit-decomposition convolution formula, Dey's differential and logarithmic-derivative power-series identities, and Marshall Hall's recurrence, two-sided factorial bounds, and low-index values for finite-rank free groups.

**Main declarations**

- `MonoidHom.IsTransitivePerm`, `MonoidHom.isTransitivePerm_iff`, `MonoidHom.isTransitivePerm_iff_forall_exists_apply_eq`, `MonoidHom.isTransitivePerm_comp_mulEquiv_iff`, `MonoidHom.isTransitivePerm_permCongrHom_comp_iff`, `MonoidHom.isTransitivePerm_conj_comp_iff`, `MonoidHom.exists_isTransitivePerm_multiplicative_int_fin_two`, `MonoidHom.exists_not_isTransitivePerm_multiplicative_int_fin_two`.
- `Group.permHomCount`, `Group.transitivePermHoms`, `MulEquiv.transitivePermHomsEquiv`, `Group.transitivePermHomCount`, `Group.permHomExpSeries`, `Group.subgroupGrowthShiftSeries`.
- `Group.deyHallEquiv`, `Group.coe_fst_deyHallEquiv`, `Group.mem_fst_deyHallEquiv_iff`, `Group.transitivePermHomCount_eq_factorial_pred_mul_subgroupGrowth`.
- `Group.permHomCount_eq_sum_choose_mul_transitivePermHomCount`, `Group.permHomCount_eq_sum_choose_factorial_mul_subgroupGrowth`, `Group.permHomCount_div_factorial_pred_eq_sum`, `Group.isUnit_permHomExpSeries`, `Group.derivative_permHomExpSeries`, `Group.subgroupGrowthShiftSeries_eq_inv_mul_derivative`.
- `Group.permHomCount_freeGroup`, `Group.permHomCount_freeGroup_fin`, `Group.sum_factorial_pow_mul_subgroupGrowth_freeGroup`, `Group.subgroupGrowth_freeGroup_eq_sub_sum`, `Group.factorial_pow_pred_le_subgroupGrowth_freeGroup`, `Group.subgroupGrowth_freeGroup_le_mul_factorial_pow_pred`, `Group.subgroupGrowth_freeGroup_two_one`, `Group.subgroupGrowth_freeGroup_two_two`, `Group.subgroupGrowth_freeGroup_two_three`, `Group.subgroupGrowth_freeGroup_two_four`.

**Sources**: [Hall 1949](https://doi.org/10.4153/cjm-1949-017-2), *Subgroups of Finite Index in Free Groups*; [Dey 1965](https://doi.org/10.1017/s204061850003522x), *Schreier systems in free products*; [Wohlfahrt 1977](https://doi.org/10.1007/bf01220437), *Über einen Satz von Dey und die Modulgruppe*; [Lubotzky & Segal 2003](https://doi.org/10.1007/978-3-0348-8965-0), *Subgroup Growth*


