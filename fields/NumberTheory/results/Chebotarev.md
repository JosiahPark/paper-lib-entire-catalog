# Chebotarev

Area `PaperLib.NumberTheory.Chebotarev` of DeepMind's PaperLib: 16 modules, 440 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ApproximateArtin` | 10 | Approximate Artin Holomorphy and Prime Counting in Families of Number Fields |
| `Bauer/ConjugateUnion` | 27 | Subgroup Conjugate Unions and Jordan's Counting Inequality |
| `Bauer/Density` | 29 | Splitting Prime Sets and the Kronecker–Jordan Degree-One Density Sandwich |
| `Bauer/Inclusion` | 14 | Bauer's Inclusion Theorem, Normal-Closure Classification, and Sharpness Witnesses |
| `ExtensionFamily` | 65 | Fixed-Degree Extension Families, Dyadic Discriminant Windows, and Relative Degree-One Primes |
| `GRHExplicitFormula` | 14 | Shifted Mellin Explicit Formula and GRH Zero Confinement |
| `GRHLeastPrime` | 2 | Conditional Chebotarev Least-Prime Theorem under GRH |
| `Gassmann/Basic` | 21 | Gassmann Triples, Splitting Types, and Arithmetic Equivalence Foundations |
| `Gassmann/DedekindZeta` | 12 | Perlis's Dedekind Zeta Characterization and Non-Vacuity Witnesses |
| `Gassmann/Equivalence` | 10 | The Gassmann--Perlis Theorem and Klein-Four Separation |
| `Polynomial/Defs` | 26 | Modular Factorization and Root Prime Sets for Integral Polynomials |
| `Polynomial/FrobeniusDensity` | 20 | Frobenius's Polynomial Density Theorem |
| `Polynomial/Kronecker` | 30 | Burnside Root Averages, Kronecker's Root-Density Theorem, and Modular Obstructions |
| `Polynomial/NonMonicDensity` | 52 | Modular Root Density for Non-Monic Integral Polynomials and Zero-Density Squeeze |
| `Representation` | 61 | Frobenius Generation of Galois Groups and Trace Rigidity of Galois Representations |
| `RestrictedDensity` | 47 | Restricted Natural Density, Ray-Class Quotient Equidistribution, and Split-Inert Transfers |

### Approximate Artin Holomorphy and Prime Counting in Families of Number Fields

`PaperLib.NumberTheory.Chebotarev.ApproximateArtin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/ApproximateArtin.lean) · 10 public theorems · 0 definitions · 519 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

Pointwise effective Chebotarev prime-counting lower bounds for a single extension `K / k` depend exponentially or subexponentially on `|d_K|` unless one assumes the generalized Riemann hypothesis. Across dyadic discriminant windows `dyadicDiscrWindow _ Q` of fixed-degree extension families, Lemke Oliver, Thorner, and Zaman (*Invent. Math.* 235 (2024), 893-971) established an approximate form of Artin's holomorphy conjecture and log-free zero-density estimates for Artin `L`-functions, yielding Chebyshev-order lower bounds `π_K(x) ≥ 2 c x / log x` down to polylogarithmic scales `x ≥ (log |d_K|)^{42 (d!)^2 / ε}` outside at most `O_ε(Q^ε)` exceptional fields for `0 < ε ≤ 1 / 2`.

**Megatheorems (literature results taken as axioms)**

- `lemkeOliverThornerZaman_primeCount` — Lemke Oliver-Thorner-Zaman prime-counting lower bound in degree-`d` families [Lemke Oliver, Thorner & Zaman 2023]

**Main declarations**

- `NumberField.lemkeOliverThornerZaman_primeCount`: megatheorem (Lemke Oliver-Thorner-Zaman, Theorem 2.4) giving the prime-counting lower bound on `galoisGroupFamily k Ω d G` when `G = ⊤` or `d.Prime ∧ MulAction.IsPretransitive G (Fin d)`, for `0 < ε ≤ 1 / 2`.
- `NumberField.lemkeOliverThornerZaman_primeCount_symmetric` and `NumberField.lemkeOliverThornerZaman_primeCount_prime_degree_group`: `@[megatheorem_corollary]` specializations to `S_n`-extensions (`2 ≤ n`) and transitive prime-degree extensions.
- `NumberField.lemkeOliverThornerZaman_primeCount_prime_degree`: `@[megatheorem_corollary]` union over all transitive subgroups of `S_p`, giving the prime-counting lower bound across all of `extFamily k Ω p` in arbitrary ambient fields `Ω / k`.
- `NumberField.lemkeOliverThornerZaman_relDegOnePrimeCount`, `NumberField.lemkeOliverThornerZaman_relDegOnePrimeCount_symmetric`, and `NumberField.lemkeOliverThornerZaman_relDegOnePrimeCount_prime_degree`: `@[megatheorem_corollary]` relative degree-one prime-counting lower bounds `π_{K/k}^{(1)}(x) ≥ c x / log x` across subfamilies `S ⊆ F` for `0 < ε ≤ 1 / 2`.
- `NumberField.dyadicDiscrWindow_extFamily_one_eq_empty_of_abs_discr_le`, `NumberField.dyadicDiscrWindow_extFamily_rat_one_eq_empty`, `NumberField.primeCount_dyadicDiscrWindow_rat_one`, and `NumberField.not_primeCount_lower_bound_bot_rat`: unconditional `d = 1` base-case and `2 ≤ d` sharpness witnesses under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Symmetric-group and prime-degree family specializations and relative degree-one prime counting lower bounds derived from approximate Artin holomorphy. (4 declarations; Lemke Oliver, Thorner & Zaman 2023)
- *theorem, exact match* — Axiomatized Lemke Oliver-Thorner-Zaman prime-counting lower bound across dyadic discriminant windows of fixed-degree number field extension families. (1 declaration; Lemke Oliver, Thorner & Zaman 2023)

**Sources**: [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Lemke Oliver, Thorner & Zaman 2023](https://doi.org/10.1007/s00222-023-01232-2), *An approximate form of Artin's holomorphy conjecture and non-vanishing of Artin L-functions*


### Subgroup Conjugate Unions and Jordan's Counting Inequality

`PaperLib.NumberTheory.Chebotarev.Bauer.ConjugateUnion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/Bauer/ConjugateUnion.lean) · 27 public theorems · 1 definitions · 433 lines

This module develops the pure group-theoretic calculus of conjugate unions $U_G(H) = \bigcup_{g \in G} g H g^{-1}$ for subgroups $H \le G$: basic functoriality and conjugacy-class characterizations, normality criteria with positive and negative proper witnesses in $\mathrm{Perm}(\mathrm{Fin}\;3)$, Jordan's normalizer and index counting inequalities (with sharpness equality for subgroups of prime order), and finite-group generation from conjugacy-class representatives.

**Main declarations**

- `Subgroup.conjUnion`, `Subgroup.conjUnion_def`, `Subgroup.mem_conjUnion_iff`, `Subgroup.one_mem_conjUnion`, `Subgroup.coe_subset_conjUnion`, `Subgroup.conjUnion_bot`, `Subgroup.conjUnion_top`, `Subgroup.conjUnion_mono`, `Subgroup.conjUnion_map_conj`, `Subgroup.conjUnion_conj_smul`, `Subgroup.mem_conjUnion_iff_exists_mem_carrier`, `Subgroup.carrier_subset_conjUnion_iff`, `Subgroup.mem_conjUnion_iff_exists_relIndex_zpowers_eq_one`, `Subgroup.conjUnion_eq_coe_iff_normal`, `Subgroup.ncard_conjUnion_eq_natCard_iff_normal`, `Subgroup.exists_proper_conjUnion_eq_coe_and_ne_coe_perm_fin_three`: conjugate unions $U_G(H)$, normality criteria, and proper positive/negative witnesses in $\mathrm{Perm}(\mathrm{Fin}\;3)$.
- `Subgroup.natCard_le_ncard_conjUnion`, `Subgroup.ncard_conjUnion_eq_sum_card_carrier`, `Subgroup.ncard_conjUnion_le_one_add_index_normalizer_mul`, `Subgroup.ncard_conjUnion_eq_one_add_index_normalizer_mul_of_prime`, `Subgroup.ncard_conjUnion_add_index_le`, `Subgroup.ncard_conjUnion_le_card_sub_index_add_one`, `Subgroup.conjUnion_eq_univ_iff`, `Subgroup.ncard_conjUnion_eq_card_group_iff`, `Subgroup.compl_conjUnion_nonempty_of_ne_top`, `Subgroup.index_sub_one_le_ncard_compl_conjUnion`, `Subgroup.closure_eq_top_of_forall_conjClasses_nonempty`, `Subgroup.closure_eq_top_of_forall_exists_isConj`: Jordan's counting inequalities, prime-order equality, and subgroup generation from conjugacy-class representatives.

**Literature-linked results**

- *theorem, close match* — Jordan's counting inequality proving that no proper subgroup of a finite group meets every conjugacy class. (4 declarations; Serre 1981)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*


### Splitting Prime Sets and the Kronecker–Jordan Degree-One Density Sandwich

`PaperLib.NumberTheory.Chebotarev.Bauer.Density` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/Bauer/Density.lean) · 29 public theorems · 2 definitions · 474 lines

This module defines `NumberField.Chebotarev.splitCompletelyPrimeSet` and `NumberField.Chebotarev.degreeOnePrimeSet` for extensions of number fields, establishes their tower, Galois, and `K`-algebra equivalence transport properties, and proves the Kronecker–Jordan degree-one density sandwich together with normality rigidity at the lower density bound and triviality rigidity at density `1`.

**Main declarations**

- `NumberField.Chebotarev.splitCompletelyPrimeSet`, `NumberField.Chebotarev.splitCompletelyPrimeSet_def`, `NumberField.Chebotarev.mem_splitCompletelyPrimeSet_iff`, `NumberField.Chebotarev.degreeOnePrimeSet`, `NumberField.Chebotarev.degreeOnePrimeSet_def`, `NumberField.Chebotarev.mem_degreeOnePrimeSet_iff`, `NumberField.Chebotarev.splitCompletelyPrimeSet_self`, `NumberField.Chebotarev.degreeOnePrimeSet_self`, `NumberField.Chebotarev.splitCompletelyPrimeSet_subset_degreeOnePrimeSet`, `NumberField.Chebotarev.splitCompletelyPrimeSet_anti_tower`, `NumberField.Chebotarev.degreeOnePrimeSet_anti_tower`, `NumberField.Chebotarev.splitCompletelyPrimeSet_eq_frobeniusPrimeSet_one`, `NumberField.Chebotarev.degreeOnePrimeSet_sdiff_ramifiedPrimes_eq`, `NumberField.Chebotarev.symmDiff_degreeOnePrimeSet_splitCompletelyPrimeSet_subset`, `NumberField.Chebotarev.finite_symmDiff_degreeOnePrimeSet_splitCompletelyPrimeSet`, `NumberField.Chebotarev.degreeOnePrimeSet_congr`, `NumberField.Chebotarev.degreeOnePrimeSet_map_algEquiv`: completely split and degree-one base prime sets, their tower and Galois comparison properties, and `K`-algebra isomorphism invariance.
- `NumberField.Chebotarev.hasNaturalDensity_degreeOnePrimeSet`, `NumberField.Chebotarev.hasDirichletDensity_degreeOnePrimeSet`, `NumberField.Chebotarev.inv_finrank_le_density_degreeOnePrimeSet`, `NumberField.Chebotarev.density_degreeOnePrimeSet_le_one_sub`, `NumberField.Chebotarev.density_degreeOnePrimeSet_eq_inv_finrank_tfae`, `NumberField.Chebotarev.hasDirichletDensity_degreeOnePrimeSet_inv_finrank_iff_normal`, `NumberField.Chebotarev.hasNaturalDensity_degreeOnePrimeSet_inv_finrank_iff_normal`, `NumberField.Chebotarev.density_degreeOnePrimeSet_eq_one_tfae`, `NumberField.Chebotarev.hasDirichletDensity_degreeOnePrimeSet_one_iff_eq_bot`, `NumberField.Chebotarev.hasNaturalDensity_degreeOnePrimeSet_one_iff_eq_bot`, `NumberField.Chebotarev.finite_compl_degreeOnePrimeSet_iff_eq_bot`, `NumberField.Chebotarev.hasNaturalDensity_compl_degreeOnePrimeSet_of_one_lt_finrank`, `NumberField.Chebotarev.hasDirichletDensity_compl_degreeOnePrimeSet_of_one_lt_finrank`, `NumberField.Chebotarev.infinite_compl_degreeOnePrimeSet_of_one_lt_finrank`: Kronecker–Jordan density sandwich and endpoint rigidity.

**Literature-linked results**

- *theorem, close match* — Kronecker-Jordan degree-one density sandwich and characterization of trivial extensions via density-one splitting. (4 declarations; Neukirch 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Bauer's Inclusion Theorem, Normal-Closure Classification, and Sharpness Witnesses

`PaperLib.NumberTheory.Chebotarev.Bauer.Inclusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/Bauer/Inclusion.lean) · 14 public theorems · 0 definitions · 374 lines

This module establishes Bauer's field-inclusion theorem (`bauer_inclusion_tfae`) characterizing inclusions `F ≤ E` into an arbitrary intermediate field `E` from a normal intermediate field `F` via degree-one base prime sets, deduces the normal-closure classification via completely split prime sets (`normalClosure_le_tfae`) and Galois subextension uniqueness (`eq_of_normal_tfae`), and proves general non-normal and explicit cubic (`X ^ 3 - 2` over `ℚ`) sharpness witnesses showing the strict necessity of normality in Bauer's theorem.

**Main declarations**

- `NumberField.Chebotarev.bauer_inclusion_tfae`, `NumberField.Chebotarev.le_iff_finite_sdiff_degreeOnePrimeSet`, `NumberField.Chebotarev.le_iff_hasNaturalDensity_sdiff_degreeOnePrimeSet_zero`, `NumberField.Chebotarev.le_iff_hasDirichletDensity_sdiff_degreeOnePrimeSet_zero`: Bauer's inclusion theorem (`F ≤ E` for normal `F`).
- `NumberField.Chebotarev.normalClosure_le_tfae`, `NumberField.Chebotarev.normalClosure_le_iff_splitCompletelyPrimeSet_subset`, `NumberField.Chebotarev.normalClosure_le_iff_finite_sdiff_splitCompletelyPrimeSet`, `NumberField.Chebotarev.normalClosure_le_iff_hasDirichletDensity_sdiff_zero`: normal-closure inclusion via completely split primes.
- `NumberField.Chebotarev.eq_of_normal_tfae`, `NumberField.Chebotarev.eq_iff_splitCompletelyPrimeSet_eq`, `NumberField.Chebotarev.eq_iff_finite_symmDiff_splitCompletelyPrimeSet`, `NumberField.Chebotarev.eq_iff_hasDirichletDensity_symmDiff_zero`: uniqueness of Galois subextensions from their completely split prime sets.
- `NumberField.Chebotarev.exists_map_not_le_and_sdiff_degreeOnePrimeSet_eq_empty_of_not_normal`, `NumberField.Chebotarev.exists_cubic_splittingField_degreeOnePrimeSet_eq_not_le`: general non-normal and explicit cubic (`X ^ 3 - 2` over `ℚ`) sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Bauer's field-inclusion theorem, normal-closure classification, uniqueness of Galois subextensions from split prime sets, and non-normal cubic sharpness witness. (5 declarations; Neukirch 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Fixed-Degree Extension Families, Dyadic Discriminant Windows, and Relative Degree-One Primes

`PaperLib.NumberTheory.Chebotarev.ExtensionFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/ExtensionFamily.lean) · 65 public theorems · 9 definitions · 1,468 lines

For a number field `k` and an ambient field `Ω` extending `k`, the subtype `{F : IntermediateField k Ω // FiniteDimensional k F}` carries canonical `FiniteDimensional k K.1` and `NumberField K.1` instances, allowing discriminants `NumberField.discr K.1` and prime counts `TauCeti.primeCount K.1` to be evaluated uniformly across families of finite extensions of `k`.

**Main declarations**

- `NumberField.instFiniteDimensionalSubtypeVal`, `NumberField.instNumberFieldSubtypeVal`: canonical `FiniteDimensional k K.1` and `NumberField K.1` synthesis on finite intermediate fields.
- `NumberField.extFamily`, `NumberField.galoisGroupFamily`, `NumberField.dyadicDiscrWindow`, `NumberField.lowerCountExp`, `NumberField.upperCountExp`: fixed-degree families, Galois closure permutation families, dyadic discriminant windows, and logarithmic counting exponents.
- `NumberField.relDegOnePrimeSet`, `NumberField.relDegOnePrimeCount`: relative degree-one primes (`e = f = 1` over `𝓞 k`) and their counting function `π_{K/k}^{(1)}`.
- `NumberField.finite_dyadicDiscrWindow`, `NumberField.exists_ncard_dyadicDiscrWindow_le_pow`, `NumberField.three_le_abs_discr_of_mem_extFamily`, `NumberField.one_lt_log_abs_discr_of_mem_extFamily`: Hermite-Minkowski window bounds.
- `NumberField.mem_galoisGroupFamily_iff_permRange`, `NumberField.isPretransitive_of_mem_galoisGroupFamily`, `NumberField.extFamily_eq_biUnion_galoisGroupFamily`, `NumberField.galoisGroupFamily_two_top_eq_extFamily`: permutation action and decomposition.
- `NumberField.injOn_discr_extFamily_rat_two`, `NumberField.lowerCountExp_extFamily_rat_two`, `NumberField.upperCountExp_extFamily_rat_two`: quadratic counting over `ℚ` (`α = β = 1`).
- `NumberField.primeCount_univ_sub_relDegOnePrimeCount_le`: `π_K(x) - π_{K/k}^{(1)}(x)` bound.

**Literature-linked results**

- *theorem, close match* — Ramified prime count bound via the different ideal and comparison between total prime counts and relative degree-one prime counts. (3 declarations; Narkiewicz 2004)

**Sources**: [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*


### Shifted Mellin Explicit Formula and GRH Zero Confinement

`PaperLib.NumberTheory.Chebotarev.GRHExplicitFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/GRHExplicitFormula.lean) · 14 public theorems · 2 definitions · 948 lines

This module establishes, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), the analytic ingredients for the conditional Lagarias–Odlyzko effective Chebotarev bound:

1. **Analytic identification and GRH zero confinement**: `heckeL_one_eq_dedekindZetaC` identifies `heckeL (1 : PrimitiveRayClassCharacter K)` with `dedekindZetaC K` on `ℂ \ {0, 1}`, and `heckeZeroMult_eq_zero_of_ne_half_of_riemannHypothesis` confines all nontrivial zeros of `primitiveArtinCharacter E L χ` to `Re ρ = 1 / 2` under `NumberField.RiemannHypothesis L`.
2. **Shifted Mellin kernel and explicit formula**: translating `pairWeight 1 1 4 1` to `[t₀ + 5, t₀ + 10]` gives `shiftedWeight`, `chebShiftedKernel`, and `smoothedShiftedExplicitFormula` with contour error `74802 * logConductorHeight ψ 0 * exp (-(t₀ + 5))`.
3. **Non-degree-1 prime-power bound**: `sum_nonDegOne_norm_heckeVonMangoldt_mul_shiftedWeight_le` bounds the non-degree-1 prime-power contribution in `nonDegOneBox` by `691 * [E : ℚ] * exp (-t₀ / 2)`.

**Main declarations**

- `NumberField.Chebotarev.heckeL_one_eq_dedekindZetaC`
- `NumberField.Chebotarev.heckeZeroMult_one_eq_zero_of_ne_half_of_riemannHypothesis`
- `NumberField.Chebotarev.heckeZeroMult_eq_zero_of_ne_half_of_riemannHypothesis`
- `NumberField.Chebotarev.shiftedWeight`
- `NumberField.Chebotarev.shiftedWeight_def`
- `NumberField.Chebotarev.shiftedWeight_nonneg`
- `NumberField.Chebotarev.shiftedWeight_eq_zero_of_notMem`
- `NumberField.Chebotarev.shiftedWeight_le_exp_shift`
- `NumberField.Chebotarev.chebShiftedKernel`
- `NumberField.Chebotarev.chebShiftedKernel_def`
- `NumberField.Chebotarev.chebShiftedKernel_one`
- `NumberField.Chebotarev.norm_chebShiftedKernel_le_near`
- `NumberField.Chebotarev.summable_norm_heckeZeroMult_mul_chebShiftedKernel`
- `NumberField.Chebotarev.smoothedShiftedExplicitFormula`
- `NumberField.Chebotarev.tsum_heckeVonMangoldt_mul_shiftedWeight_eq_sum_normBox`
- `NumberField.Chebotarev.sum_nonDegOne_norm_heckeVonMangoldt_mul_shiftedWeight_le`

**Literature-linked results**

- *theorem, close match* — GRH critical-line confinement of Hecke L-function zeros, smoothed shifted explicit formula, and higher-degree prime-power tail bound. (4 declarations; Serre 1981)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*


### Conditional Chebotarev Least-Prime Theorem under GRH

`PaperLib.NumberTheory.Chebotarev.GRHLeastPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/GRHLeastPrime.lean) · 2 public theorems · 2 definitions · 640 lines

This module proves, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), the conditional Lagarias–Odlyzko $O((\log |d_L|)^2)$ effective Chebotarev least-prime bound assuming the Generalized Riemann Hypothesis (`NumberField.RiemannHypothesis L`) for the Dedekind zeta function of the Galois closure `L`.

**Main declarations**

- `NumberField.Chebotarev.lagariasOdlyzko_grh_least_prime_of_one_lt_finrank`
- `NumberField.Chebotarev.lagariasOdlyzko_grh_least_prime`

**Literature-linked results**

- *theorem, close match* — Conditional Lagarias-Odlyzko O((log |d_L|)^2) least-prime bound in the Chebotarev density theorem under GRH. (2 declarations; Serre 1981)

**Sources**: [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*


### Gassmann Triples, Splitting Types, and Arithmetic Equivalence Foundations

`PaperLib.NumberTheory.Chebotarev.Gassmann.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/Gassmann/Basic.lean) · 21 public theorems · 2 definitions · 479 lines

This module develops the group-theoretic and arithmetic foundations of Gassmann equivalence (`Subgroup.AlmostConjugate`) and arithmetic equivalence of number fields (`NumberField.Chebotarev.AreArithmeticallyEquivalent`), including divisor-weighted multiset uniqueness, permutation full-cycle-type recovery from power fixed-point counts, normal-core invariance and normal rigidity of almost-conjugate subgroups, prime splitting-type multisets, and basic invariance properties of arithmetic equivalence.

**Main declarations**

- `Multiset.eq_of_zero_notMem_of_forall_sum_divisors_mul_count_eq`: finite multisets of positive natural numbers are uniquely determined by their divisor-weighted multiplicity sums.
- `Equiv.Perm.natCard_fixedBy_pow_eq_sum_divisors_fullCycleType`, `Equiv.Perm.fullCycleType_eq_iff_forall_natCard_fixedBy_pow_eq`: fixed-point counts of positive powers of a permutation expand as divisor sums of full cycle-type multiplicities and uniquely determine the full cycle type.
- `Subgroup.AlmostConjugate.normalCore_eq`, `Subgroup.AlmostConjugate.setOf_exists_conj_mem_eq`, `Subgroup.almostConjugate_iff_eq_of_normal`: almost-conjugate subgroups of a finite group have identical normal cores and conjugate unions, and a normal subgroup is almost conjugate only to itself.
- `NumberField.Chebotarev.splittingType`, `NumberField.Chebotarev.AreArithmeticallyEquivalent`: prime splitting-type multisets and arithmetic equivalence of number-field extensions, together with positivity, unramified sum, equivalence-relation, $K$-algebra isomorphism, degree, and splitting-type density invariance APIs.

**Literature-linked results**

- *theorem, close match* — Recovery of cycle types from power fixed-point counts, equality of normal cores for Gassmann-equivalent subgroups, and degree/splitting-density invariance. (4 declarations; Perlis 1977)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Perlis 1977](https://doi.org/10.1016/0022-314x(77)90070-1), *On the equation ζ_K(s) = ζ_{K'}(s)*


### Perlis's Dedekind Zeta Characterization and Non-Vacuity Witnesses

`PaperLib.NumberTheory.Chebotarev.Gassmann.DedekindZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/Gassmann/DedekindZeta.lean) · 12 public theorems · 2 definitions · 566 lines

This module proves Perlis's Dedekind zeta characterization of arithmetic equivalence: over an arbitrary base number field $K$, arithmetic equivalence induces an absolute-norm-preserving bijection on height-one prime spectra, equality of integral ideal norm counts, equality of Dedekind zeta functions $\zeta_{E_1} = \zeta_{E_2}$, and equality of residues at $s = 1$; over $\mathbb{Q}$, arithmetic equivalence is equivalent to agreement of Dedekind zeta functions on $\{s \in \mathbb{C} \mid \mathrm{Re}(s) > 1\}$ or on all of $\mathbb{C}$, yielding Dedekind zeta rigidity for Galois subextensions. It also supplies `[Nontrivial]` positive and negative witnesses in the $S_3$-splitting field of $X^3 - 2$ over $\mathbb{Q}$.

**Main declarations**

- `NumberField.Chebotarev.AreArithmeticallyEquivalent.exists_equiv_heightOneSpectrum`, `NumberField.Chebotarev.AreArithmeticallyEquivalent.natCard_ideal_absNorm_eq`, `NumberField.Chebotarev.AreArithmeticallyEquivalent.dedekindZeta_eq`, `NumberField.Chebotarev.AreArithmeticallyEquivalent.dedekindZeta_residue_eq`: prime-spectrum, ideal-norm-count, Dedekind zeta, and residue invariance under arithmetic equivalence over arbitrary base number fields.
- `NumberField.Chebotarev.areArithmeticallyEquivalent_rat_of_eqOn_dedekindZeta`, `NumberField.Chebotarev.areArithmeticallyEquivalent_rat_tfae`, `NumberField.Chebotarev.areArithmeticallyEquivalent_rat_iff_eqOn_dedekindZeta`, `NumberField.Chebotarev.areArithmeticallyEquivalent_rat_iff_dedekindZeta_eq`: Perlis's 3-way Dedekind zeta characterization of arithmetic equivalence over $\mathbb{Q}$.
- `NumberField.Chebotarev.dedekindZeta_eq_iff_eq_of_normal_rat`, `NumberField.Chebotarev.eqOn_dedekindZeta_iff_eq_of_normal_rat`: Dedekind zeta rigidity for Galois subextensions over $\mathbb{Q}$.
- `NumberField.Chebotarev.exists_ne_areArithmeticallyEquivalent_rat`, `NumberField.Chebotarev.not_areArithmeticallyEquivalent_rat_splittingField_cubic`: positive and negative `[Nontrivial]` witnesses for arithmetic equivalence and Dedekind zeta equality over $\mathbb{Q}$.

**Literature-linked results**

- *theorem, close match* — Perlis's theorem characterizing arithmetic equivalence of number fields over Q by equality of their Dedekind zeta functions and residues at s = 1. (5 declarations; Perlis 1977)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Perlis 1977](https://doi.org/10.1016/0022-314x(77)90070-1), *On the equation ζ_K(s) = ζ_{K'}(s)*


### The Gassmann--Perlis Theorem and Klein-Four Separation

`PaperLib.NumberTheory.Chebotarev.Gassmann.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/Gassmann/Equivalence.lean) · 10 public theorems · 0 definitions · 472 lines

This module establishes the 5-way Gassmann--Perlis characterization of arithmetic equivalence for intermediate fields of a finite Galois extension of number fields (including ramified primes via inertia-orbit descent), derives normal-closure invariance and Galois rigidity, and constructs the Klein-four separation showing that global cycle-type distributions alone do not force almost-conjugacy.

**Main declarations**

- `NumberField.Chebotarev.areArithmeticallyEquivalent_of_almostConjugate`, `NumberField.Chebotarev.almostConjugate_of_hasDirichletDensity_disagreement_zero`: the ramified/unramified local-global and Chebotarev density bridges between almost-conjugacy and arithmetic equivalence.
- `NumberField.Chebotarev.almostConjugate_tfae`, `NumberField.Chebotarev.areArithmeticallyEquivalent_iff_almostConjugate`, `NumberField.Chebotarev.areArithmeticallyEquivalent_iff_finite_disagreement`, `NumberField.Chebotarev.areArithmeticallyEquivalent_iff_hasNaturalDensity_zero`, `NumberField.Chebotarev.areArithmeticallyEquivalent_iff_hasDirichletDensity_zero`: the 5-way Gassmann--Perlis equivalence for intermediate fields of a finite Galois extension.
- `NumberField.Chebotarev.AreArithmeticallyEquivalent.normalClosure_eq`, `NumberField.Chebotarev.areArithmeticallyEquivalent_iff_eq_of_normal`: normal-closure invariance and Galois rigidity under arithmetic equivalence.
- `NumberField.Chebotarev.exists_kleinFour_not_almostConjugate_same_fullCycleType_dist`: Klein-four separation of global cycle-type distributions from almost-conjugacy.

**Literature-linked results**

- *theorem, close match* — Gassmann-Perlis equivalence between arithmetic equivalence, almost-conjugacy of Galois subgroups, and zero-density splitting disagreement, plus Klein-four counterexample. (5 declarations; Perlis 1977)

**Sources**: [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Perlis 1977](https://doi.org/10.1016/0022-314x(77)90070-1), *On the equation ζ_K(s) = ζ_{K'}(s)*


### Modular Factorization and Root Prime Sets for Integral Polynomials

`PaperLib.NumberTheory.Chebotarev.Polynomial.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/Polynomial/Defs.lean) · 26 public theorems · 3 definitions · 297 lines

For an integral polynomial $f \in \mathbb{Z}[X]$ and a height-one prime ideal $\mathfrak{p} \in \mathrm{Spec}_{\neq 0}(\mathcal{O}_{\mathbb{Q}})$ with rational prime $p = \mathrm{N}(\mathfrak{p})$, this module defines the modular factorization prime sets $\mathcal{F}_f(\mu)$, the modular root prime set $\mathcal{R}_f$, and the finite set $\mathcal{M}_d$ of positive integer partitions of $d$, together with their foundational partition and root-membership APIs.

**Main declarations**

- `Rat.HeightOneSpectrum.instFactPrimeNatGenerator`, `Rat.HeightOneSpectrum.instFactPrimeAbsNormAsIdeal`: `Fact` primality instances for the rational generator and absolute norm of a height-one prime of `𝓞 ℚ`.
- `Polynomial.factorDegreesPrimeSet`, `Polynomial.factorDegreesPrimeSet_def`, `Polynomial.mem_factorDegreesPrimeSet_iff`, `Polynomial.mem_factorDegreesPrimeSet_iff_natGenerator`, `Polynomial.disjoint_factorDegreesPrimeSet`, `Polynomial.pairwise_disjoint_factorDegreesPrimeSet`, `Polynomial.factorDegreesPrimeSet_zero_zero`, `Polynomial.factorDegreesPrimeSet_one_zero`, `Polynomial.setOf_irreducible_map_zmod_eq_factorDegreesPrimeSet`: the modular factorization prime set $\mathcal{F}_f(\mu)$ and its disjointness and irreducibility characterizations.
- `Polynomial.modRootPrimeSet`, `Polynomial.modRootPrimeSet_def`, `Polynomial.mem_modRootPrimeSet_iff`, `Polynomial.mem_modRootPrimeSet_iff_eval_eq_zero`, `Polynomial.mem_modRootPrimeSet_iff_eval₂_eq_zero`, `Polynomial.mem_modRootPrimeSet_iff_natGenerator`, `Polynomial.mem_modRootPrimeSet_iff_one_mem_factorDegrees`, `Polynomial.modRootPrimeSet_one`, `Polynomial.modRootPrimeSet_X_sub_intCast`, `Polynomial.modRootPrimeSet_eq_univ_of_exists_eval_eq_zero`, `Polynomial.exists_mem_and_notMem_modRootPrimeSet_X_sq_add_one`: the modular root prime set $\mathcal{R}_f$, evaluation characterizations, and the `X ^ 2 + 1` non-vacuity witness.
- `Polynomial.posSumMultisets`, `Polynomial.posSumMultisets_def`, `Polynomial.mem_posSumMultisets_iff`, `Polynomial.posSumMultisets_zero`, `Polynomial.posSumMultisets_one`, `Polynomial.factorDegrees_mem_posSumMultisets`, `Polynomial.factorDegreesPrimeSet_eq_empty_of_notMem_posSumMultisets`, `Polynomial.biUnion_factorDegreesPrimeSet_posSumMultisets`, `Polynomial.modRootPrimeSet_eq_biUnion_posSumMultisets`: the finite partition set $\mathcal{M}_d$ and the covering decompositions of $\mathrm{Spec}_{\neq 0}(\mathcal{O}_{\mathbb{Q}})$ and $\mathcal{R}_f$ for monic integral polynomials.

**Literature-linked results**

- *theorem, close match* — Disjoint partition of primes by modular factor-degree multisets and decomposition of the modular root prime set. (3 declarations; Serre 1981)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*


### Frobenius's Polynomial Density Theorem

`PaperLib.NumberTheory.Chebotarev.Polynomial.FrobeniusDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/Polynomial/FrobeniusDensity.lean) · 20 public theorems · 0 definitions · 525 lines

For a monic integral polynomial $f \in \mathbb{Z}[X]$ with nonzero discriminant $\mathrm{disc}(f) \neq 0$, Dedekind's cycle-type theorem identifies the modular factor-degree multiset of $f \bmod p$ at every prime unramified in the splitting field of $f_{\mathbb{Q}}$ and not dividing $\mathrm{disc}(f)$ with the full cycle type of arithmetic Frobenius acting on the roots of $f_{\mathbb{Q}}$. Combining this with the natural-density and Dirichlet-density Chebotarev theorems yields Frobenius's polynomial density theorem together with its modular complete-splitting, modular irreducibility, and modular root-density corollaries.

**Main declarations**

- `Polynomial.hasNaturalDensity_factorDegreesPrimeSet_of_splits`, `Polynomial.hasNaturalDensity_factorDegreesPrimeSet`, `Polynomial.hasDirichletDensity_factorDegreesPrimeSet`, `Polynomial.dirichletDensity_factorDegreesPrimeSet`, `Polynomial.hasNaturalDensity_factorDegreesPrimeSet_splittingField`, `Polynomial.hasDirichletDensity_factorDegreesPrimeSet_splittingField`: Frobenius's polynomial density theorem in general splitting-extension, complex-root, and splitting-field-root forms.
- `Polynomial.hasNaturalDensity_factorDegreesPrimeSet_replicate_one`, `Polynomial.hasDirichletDensity_factorDegreesPrimeSet_replicate_one`: natural and Dirichlet density $1 / |G_f|$ of primes modulo which $f$ splits completely into linear factors.
- `Polynomial.hasNaturalDensity_setOf_irreducible_map_zmod`, `Polynomial.hasDirichletDensity_setOf_irreducible_map_zmod`, `Polynomial.hasNaturalDensity_setOf_irreducible_map_zmod_splittingField`, `Polynomial.hasDirichletDensity_setOf_irreducible_map_zmod_splittingField`, `Polynomial.hasNaturalDensity_setOf_irreducible_map_zmod_isCycle`, `Polynomial.hasDirichletDensity_setOf_irreducible_map_zmod_isCycle`: natural and Dirichlet density of primes modulo which $f$ remains irreducible (proportion of $d$-cycles).
- `Polynomial.hasNaturalDensity_modRootPrimeSet_of_splits`, `Polynomial.hasNaturalDensity_modRootPrimeSet`, `Polynomial.hasDirichletDensity_modRootPrimeSet`, `Polynomial.dirichletDensity_modRootPrimeSet`, `Polynomial.hasNaturalDensity_modRootPrimeSet_splittingField`, `Polynomial.hasDirichletDensity_modRootPrimeSet_splittingField`: natural and Dirichlet density of `f.modRootPrimeSet` as the proportion of Galois elements fixing at least one root.

**Literature-linked results**

- *theorem, close match* — Frobenius's polynomial density theorem equating natural and Dirichlet densities of modular factor-degree and root prime sets with Galois cycle-type proportions. (4 declarations; Serre 1981)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*


### Burnside Root Averages, Kronecker's Root-Density Theorem, and Modular Obstructions

`PaperLib.NumberTheory.Chebotarev.Polynomial.Kronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/Polynomial/Kronecker.lean) · 30 public theorems · 1 definitions · 552 lines

Building on Frobenius's polynomial density theorem (`PaperLib.NumberTheory.Chebotarev.Polynomial.FrobeniusDensity`), this module establishes Burnside's weighted modular root-multiplicity formula, Kronecker's root-density sandwich bounds and five-way linear characterization for irreducible integral polynomials, positive-density modular root obstructions in degree $> 1$, and the reducible degree-six Legendre--Steinitz counterexample $(X^2 + 1)(X^2 - 2)(X^2 + 2)$.

**Main declarations**

- `Polynomial.sum_count_one_mul_fullCycleType_div_eq_natCard_factors`, `Polynomial.sum_count_one_mul_fullCycleType_splittingField_div`, `Polynomial.sum_count_one_mul_dirichletDensity_factorDegreesPrimeSet`, `Polynomial.sum_count_one_mul_of_hasDirichletDensity_factorDegreesPrimeSet`, `Polynomial.sum_count_one_mul_of_hasNaturalDensity_factorDegreesPrimeSet`, `Polynomial.sum_count_one_mul_dirichletDensity_of_irreducible`: Burnside's weighted modular root-multiplicity formula $\sum_{\mu \in \mathcal{M}_d} \mathrm{mult}_\mu(1)\,\delta_f(\mu) = k(f)$.
- `Polynomial.dirichletDensity_modRootPrimeSet_bounds_of_irreducible`, `Polynomial.modRootPrimeSet_density_bounds_of_hasDirichletDensity`, `Polynomial.modRootPrimeSet_density_bounds_of_hasNaturalDensity`: Kronecker--Jordan density sandwich $1 / d \le \delta(\mathcal{R}_f) \le 1 - (d - 1) / |G_f|$ for irreducible $f$.
- `Polynomial.kronecker_modRootPrimeSet_tfae`, `Polynomial.natDegree_eq_one_iff_exists_int_eval_eq_zero`, `Polynomial.natDegree_eq_one_iff_compl_modRootPrimeSet_finite`, `Polynomial.natDegree_eq_one_iff_hasNaturalDensity_modRootPrimeSet_one`, `Polynomial.natDegree_eq_one_iff_hasDirichletDensity_modRootPrimeSet_one`, `Polynomial.exists_int_eval_eq_zero_iff_hasNaturalDensity_modRootPrimeSet_one`, `Polynomial.exists_int_eval_eq_zero_iff_hasDirichletDensity_modRootPrimeSet_one`, `Polynomial.exists_hasNaturalDensity_compl_modRootPrimeSet_of_one_lt`, `Polynomial.infinite_compl_modRootPrimeSet_of_one_lt_natDegree`: Kronecker's five-way equivalence for $\delta(\mathcal{R}_f) = 1$ and positive-density modular obstruction for $d > 1$.
- `Polynomial.legendreSteinitzPoly`, `Polynomial.legendreSteinitzPoly_def`, `Polynomial.monic_legendreSteinitzPoly`, `Polynomial.natDegree_legendreSteinitzPoly`, `Polynomial.discr_legendreSteinitzPoly_ne_zero`, `Polynomial.not_irreducible_map_rat_legendreSteinitzPoly`, `Polynomial.eval₂_rat_legendreSteinitzPoly_ne_zero`, `Polynomial.eval_map_rat_legendreSteinitzPoly_ne_zero`, `Polynomial.eval_legendreSteinitzPoly_ne_zero`, `Polynomial.modRootPrimeSet_legendreSteinitzPoly`, `Polynomial.hasNaturalDensity_modRootPrimeSet_legendreSteinitzPoly`, `Polynomial.hasDirichletDensity_modRootPrimeSet_legendreSteinitzPoly`, `Polynomial.dirichletDensity_modRootPrimeSet_legendreSteinitzPoly`: the reducible degree-six polynomial $(X^2 + 1)(X^2 - 2)(X^2 + 2)$ having no rational root yet a root modulo every prime.

**Literature-linked results**

- *theorem, close match* — Burnside average modular root count, Kronecker's root-density bounds for irreducible polynomials, and local-global counterexample witness. (4 declarations; Serre 1981)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*


### Modular Root Density for Non-Monic Integral Polynomials and Zero-Density Squeeze

`PaperLib.NumberTheory.Chebotarev.Polynomial.NonMonicDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/Polynomial/NonMonicDensity.lean) · 52 public theorems · 5 definitions · 837 lines

This module extends the modular root-density theorems of `PaperLib.NumberTheory.Chebotarev.Polynomial.FrobeniusDensity` from monic polynomials to arbitrary integral polynomials $f \in \mathbb{Z}[X]$ of positive degree whose image over $\mathbb{Q}$ is separable, and records natural-density zero squeeze criteria for prime sets in arbitrary number fields.

**Main declarations**

- `Polynomial.monicRescale`, `Polynomial.monicRescale_def`, `Polynomial.monicRescale_monic`, `Polynomial.natDegree_monicRescale`, `Polynomial.monicRescale_eq_integralNormalization`, `Polynomial.C_leadingCoeff_mul_monicRescale`, `Polynomial.monicRescale_of_monic`, `Polynomial.map_monicRescale`, `Polynomial.eval₂_monicRescale_mul`, `Polynomial.eval_monicRescale_mul`, `Polynomial.aeval_monicRescale_mul`, `Polynomial.discr_monicRescale`, `Polynomial.separable_monicRescale_iff`, `Polynomial.separable_monicRescale_map_rat`, `Polynomial.discr_monicRescale_ne_zero_of_separable`: monic rescaling API.
- `Polynomial.rootSetMonicRescaleEquiv`, `Polynomial.splittingFieldMonicRescaleAlgEquiv`, `Polynomial.galMonicRescaleMulEquiv`, `Polynomial.rootSetSplittingFieldMonicRescaleEquiv`, `Polynomial.fullCycleType_toPermHom_galMonicRescaleMulEquiv`, `Polynomial.fullCycleType_galActionHom_galMonicRescaleMulEquiv`: splitting-field isomorphism and Galois-equivariant root bijection preserving full cycle types and fixed-point existence.
- `Polynomial.mem_modRootPrimeSet_iff_monicRescale`, `Polynomial.finite_symmDiff_modRootPrimeSet_monicRescale`, `Polynomial.hasNaturalDensity_modRootPrimeSet_of_splits_of_separable`, `Polynomial.hasNaturalDensity_modRootPrimeSet_of_separable`, `Polynomial.hasDirichletDensity_modRootPrimeSet_of_separable`, `Polynomial.hasNaturalDensity_modRootPrimeSet_splittingField_of_separable`, `Polynomial.hasDirichletDensity_modRootPrimeSet_splittingField_of_separable`: unconditional natural and Dirichlet modular root-density theorems for separable integral polynomials.
- `Polynomial.monicRescale_two_mul_X_sq_add_one`, `Polynomial.not_monic_two_mul_X_sq_add_one`, `Polynomial.modRootPrimeSet_two_mul_X_sq_add_one_ne_monicRescale`, `Polynomial.hasNaturalDensity_modRootPrimeSet_two_mul_X_sq_add_one`, `Polynomial.hasDirichletDensity_modRootPrimeSet_two_mul_X_sq_add_one`: concrete non-monic witness of exact density $1 / 2$.
- `NumberField.Set.hasNaturalDensity_zero_of_subset_union_finite`, `NumberField.Set.hasNaturalDensity_zero_of_subset_union_finite_tendsto`: zero-density squeeze theorems for prime-ideal sets in arbitrary number fields.

**Literature-linked results**

- *theorem, close match* — Extension of modular root densities to arbitrary non-monic separable integral polynomials via monic rescaling and zero-density squeeze criteria. (4 declarations; Serre 1981)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*


### Frobenius Generation of Galois Groups and Trace Rigidity of Galois Representations

`PaperLib.NumberTheory.Chebotarev.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/Representation.lean) · 61 public theorems · 7 definitions · 940 lines

This module develops quantitative Frobenius hitting and single-choice Frobenius generation of finite Galois groups over number fields, conjugacy-invariant traces and characteristic polynomials of linear group representations, Frobenius traces and Frobenius characteristic polynomials attached to Galois representations at unramified primes, Brauer–Nesbitt–Chebotarev density rigidity, and Serre's one-half density rigidity theorem for abelian Galois characters with quadratic sharpness.

**Main declarations**

- `NumberField.Chebotarev.nonempty_frobeniusPrimeSet_sdiff_of_isUpperDirichletDensityBound`, `NumberField.Chebotarev.hasDirichletDensity_frobeniusPrimeSet_sdiff_of_zero`, `NumberField.Chebotarev.infinite_frobeniusPrimeSet_sdiff_of_zero`, `NumberField.Chebotarev.closure_frobenius_eq_top_of_isUpperDirichletDensityBound`, `NumberField.Chebotarev.iSup_zpowers_frobenius_eq_top_of_isUpperDirichletDensityBound`: quantitative Frobenius hitting of conjugacy classes and single-choice generation of `Gal(L / K)`.
- `Representation.conjTrace`, `Representation.conjCharpoly`, `NumberField.Chebotarev.frobeniusTrace`, `NumberField.Chebotarev.frobeniusCharpoly`: conjugacy-class and arithmetic Frobenius traces and characteristic polynomials of representations.
- `NumberField.Chebotarev.frobeniusTraceEqSet`, `NumberField.Chebotarev.hasNaturalDensity_frobeniusTraceEqSet`, `NumberField.Chebotarev.hasDirichletDensity_frobeniusTraceEqSet`, `NumberField.Chebotarev.nonempty_equiv_of_isUpperDirichletDensityBound`, `NumberField.Chebotarev.frobeniusCharpoly_eq_of_isUpperDirichletDensityBound`, `NumberField.Chebotarev.brauer_nesbitt_rigidity_tfae`: Brauer–Nesbitt–Chebotarev density and isomorphism rigidity of Galois representations over characteristic-zero fields.
- `MonoidHom.conjLift`, `NumberField.Chebotarev.characterEqPrimeSet`, `NumberField.Chebotarev.hasNaturalDensity_characterEqPrimeSet`, `NumberField.Chebotarev.hasDirichletDensity_characterEqPrimeSet`, `NumberField.Chebotarev.eq_of_isLowerDirichletDensityBound_gt_half`, `NumberField.Chebotarev.exists_cyclotomic_four_characters_ne_and_density_half`: Serre's `1 / 2` density rigidity for abelian Galois characters and quadratic sharpness over `ℚ(ζ_4) / ℚ`.

**Literature-linked results**

- *theorem, close match* — Frobenius generation of finite Galois groups outside zero-density prime sets and sharp density > 1/2 rigidity for distinct characters. (4 declarations; Serre 1981)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*


### Restricted Natural Density, Ray-Class Quotient Equidistribution, and Split-Inert Transfers

`PaperLib.NumberTheory.Chebotarev.RestrictedDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/RestrictedDensity.lean) · 47 public theorems · 4 definitions · 1,270 lines

Let `K` be an algebraic number field. This module develops four interlocking density tools built directly on `TauCeti.primeCount`, `NumberField.Set.HasNaturalDensity`, `TauCeti.ClassFieldTheory.hasNaturalDensity_rayClassPrimeSet`, and `NumberField.Chebotarev.hasNaturalDensity_frobeniusPrimeSet`:

1. **Restricted (conditional) natural density (`NumberField.Set.HasRestrictedNaturalDensity`)**: measures the asymptotic proportion of primes of `R ∩ S` inside a reference prime set `S`, together with the strict-natural-cutoff bridge `absNorm 𝔭 < N`, ratio conversion from absolute natural density, density-`1` reference simplification, Boolean and finite-symmetric-difference calculus, and the law of total restricted density over disjoint partitions.
2. **Ray-class quotient equidistribution (`TauCeti.ClassFieldTheory.rayClassHomFiber`)**: for any modulus `𝔪` of `K` and surjective group homomorphism `φ : RayClassGroup 𝔪 →* M`, proves that each prime fiber `rayClassHomFiber 𝔪 φ α` has natural density `1 / Nat.card M`, and the same restricted natural density inside any prime set of natural density `1`.
3. **Degree-one density `1` and exact `n`-to-`1` split-prime fiber transfer**: shows that primes of inertia degree `1` over `ℚ` (and, when `K/ℚ` is Galois, unramified primes of inertia degree `1`, equivalently primes lying over `splitCompletelyPrimeSet ℚ K`) have natural density `1` in `K`, and proves the exact counting identity `primeCount E {𝔓 | 𝔓.under (𝓞 K) ∈ R} x = [E : K] * primeCount K R x` and restricted-density transfer for subsets of `splitCompletelyPrimeSet K E`.
4. **Inert-prime and mod-`4` Chebotarev density for odd prime-degree Galois fields**: introduces `NumberField.Chebotarev.inertPrimes K`, characterizes inertness via full inertia degree `f = [K : ℚ]`, computes the natural density `([K : ℚ] - 1) / [K : ℚ]` of inert rational primes in a prime-degree Galois field `K/ℚ`, and using the `4`-th cyclotomic compositum `K(ζ₄)/ℚ` when `[K : ℚ]` is an odd prime proves that `{p ∈ inertPrimes K | N(p) % 4 = a}` has natural density `([K : ℚ] - 1) / (2 * [K : ℚ])` and restricted density `1 / 2` inside `inertPrimes K` for each `a ∈ {1, 3}`.

**Main declarations**

- `NumberField.Set.HasRestrictedNaturalDensity`, `NumberField.Set.hasRestrictedNaturalDensity_def`, `NumberField.Set.HasRestrictedNaturalDensity.unique`, `NumberField.Set.primeCount_natCast_sub_one_eq_ncard_lt`, `NumberField.Set.hasRestrictedNaturalDensity_iff_tendsto_nat_lt`, `NumberField.Set.hasRestrictedNaturalDensity_iff_tendsto_ncard_lt`, `NumberField.Set.tendsto_primeCount_atTop_of_infinite`, `NumberField.Set.HasRestrictedNaturalDensity.of_hasNaturalDensity`, `NumberField.Set.hasRestrictedNaturalDensity_univ_iff`, `NumberField.Set.hasRestrictedNaturalDensity_iff_hasNaturalDensity_inter_of_one`, `NumberField.Set.hasRestrictedNaturalDensity_iff_of_hasNaturalDensity_one`, `NumberField.Set.HasRestrictedNaturalDensity.empty`, `NumberField.Set.HasRestrictedNaturalDensity.self`, `NumberField.Set.HasRestrictedNaturalDensity.nonneg`, `NumberField.Set.HasRestrictedNaturalDensity.le_one`, `NumberField.Set.HasRestrictedNaturalDensity.mono`, `NumberField.Set.HasRestrictedNaturalDensity.union`, `NumberField.Set.hasRestrictedNaturalDensity_biUnion_finset`, `NumberField.Set.HasRestrictedNaturalDensity.compl`, `NumberField.Set.HasRestrictedNaturalDensity.of_finite_symmDiff_left`, `NumberField.Set.hasRestrictedNaturalDensity_iff_of_finite_symmDiff_left`, `NumberField.Set.HasRestrictedNaturalDensity.of_finite_symmDiff_right`, `NumberField.Set.hasRestrictedNaturalDensity_iff_of_finite_symmDiff_right`, `NumberField.Set.HasRestrictedNaturalDensity.of_partition`: restricted natural density API and law of total restricted density.
- `TauCeti.ClassFieldTheory.rayClassHomFiber`, `TauCeti.ClassFieldTheory.rayClassHomFiber_def`, `TauCeti.ClassFieldTheory.mem_rayClassHomFiber_iff`, `TauCeti.ClassFieldTheory.disjoint_rayClassHomFiber`, `TauCeti.ClassFieldTheory.pairwiseDisjoint_rayClassHomFiber`, `TauCeti.ClassFieldTheory.hasNaturalDensity_rayClassHomFiber`, `TauCeti.ClassFieldTheory.hasRestrictedNaturalDensity_rayClassHomFiber_of_hasNaturalDensity_one`: ray-class quotient prime fibers and equidistribution.
- `NumberField.Set.hasNaturalDensity_higher_inertiaDeg_zero`, `NumberField.Set.hasNaturalDensity_inertiaDeg_eq_one`, `NumberField.Set.setOf_isUnramifiedAt_and_inertiaDeg_eq_one_eq_preimage_splitCompletely`, `NumberField.Set.hasNaturalDensity_isUnramifiedAt_and_inertiaDeg_eq_one`, `NumberField.Set.hasNaturalDensity_preimage_splitCompletely`, `NumberField.Set.primeCount_preimage_under_eq_finrank_mul`, `NumberField.Set.hasRestrictedNaturalDensity_preimage_under_iff`: degree-one density `1` and exact `n`-to-`1` split-prime fiber transfer.
- `NumberField.Chebotarev.inertPrimes`, `NumberField.Chebotarev.inertPrimes_def`, `NumberField.Chebotarev.mem_inertPrimes_iff`, `NumberField.Chebotarev.mem_inertPrimes_iff_exists_inertiaDeg_eq_finrank`, `NumberField.Chebotarev.hasNaturalDensity_splitCompletelyPrimeSet`, `NumberField.Chebotarev.hasNaturalDensity_inertPrimes`, `NumberField.Chebotarev.hasNaturalDensity_inertPrimes_mod_four`, `NumberField.Chebotarev.hasRestrictedNaturalDensity_mod_four_inertPrimes`: inert rational primes and joint inert + mod-`4` Chebotarev density.
- `NumberField.Set.hasNaturalDensity_oddPrimes_rat`, `NumberField.Set.hasRestrictedNaturalDensity_mod_four_oddPrimes_rat`, `NumberField.Set.exists_restrictedNaturalDensity_witness_rat`, `TauCeti.ClassFieldTheory.exists_rayClassHomFiber_witness_rat`: concrete `[Nontrivial]` witnesses over `ℚ`.

**Literature-linked results**

- *theorem, close match* — Restricted natural density relative to infinite prime subsets, inert-prime densities, and ray-class quotient equidistribution witnesses. (4 declarations; Neukirch 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*


