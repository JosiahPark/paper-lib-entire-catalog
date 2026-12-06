# Jacobson

Area `PaperLib.RingTheory.Jacobson` of DeepMind's PaperLib: 18 modules, 935 public theorems, 104 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdicSeparated` | 45 | Adic Ideal and Module Separatedness and Krull's Intersection Theorem |
| `Amitsur` | 14 | Amitsur's Theorem for Countable-Dimensional Algebras over Uncountable Fields |
| `Commutativity` | 9 | Jacobson's Commutativity Theorem |
| `DeltaRadical/CleanHierarchy` | 90 | Hierarchy of $\Delta$-Clean, Uniquely Clean, and Quasipolar Rings |
| `DeltaRadical/Defs` | 100 | The $\Delta$-Radical, Double Commutants, Quasinilpotence, and Clean/Quasipolar Definitions |
| `DeltaRadical/Dorroh` | 122 | General Noncommutative Dorroh Extensions, Quasi-Regularity, and $\Delta$-Radicals |
| `DeltaRadical/Matrix` | 46 | Products, Corners, Matrix Rigidity, and Quasinilpotent Separation for $\Delta(R)$ |
| `DeltaSubring` | 68 | The Δ-Subring `Ring.deltaSubring` and ΔU-Rings |
| `FiltrationQuotient` | 71 | Jacobson Filtration Quotients, Local Centers, and J-Dimension |
| `IntersectionFlat` | 52 | Intersection Flatness, Ohm–Rush Modules, and Chevalley's Criterion |
| `NormalizingBasis` | 41 | Normalizing Bases and the Jacobson Radical (Passman's Theorems 16.3 and 16.5) |
| `PerfectClosure` | 29 | Canonical Algebra Structure and Finite Frobenius Stages of the Perfection |
| `Quasinilpotent/Basic` | 38 | Quasi-Nilpotent Elements, Rationally Closed Subrings, Corners, and Radical Quotients |
| `Quasinilpotent/Constructions` | 56 | Quasi-Nilpotent Elements in Ring Constructions |
| `Quasinilpotent/Polynomial` | 28 | Polynomial Units, Radical Collapse, and Quasi-Nilpotent Elements over `2`-Primal Rings |
| `Quotient` | 35 | Unit, Regularity, and Zero-Divisor Reflection Modulo the Jacobson Radical |
| `Semiregular` | 64 | Semiregular Rings, Quasi-Duo Rings, and Nilpotent-Kernel Retracts |
| `SqrtJacobson` | 27 | Radical of the Jacobson Radical and Upper-Triangular Criterion |

### Adic Ideal and Module Separatedness and Krull's Intersection Theorem

`PaperLib.RingTheory.Jacobson.AdicSeparated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/AdicSeparated.lean) · 45 public theorems · 2 definitions · 636 lines

This module develops $J$-adic ideal separatedness and $J$-adic module separatedness over a commutative ring $R$ in terms of Mathlib's $I$-adic Hausdorff predicate `IsHausdorff`:

1. **Filtration characterizations, split descent, and directed covers for `IsHausdorff`**:
- Equivalence between $\bigcap_{n \in \mathbb{N}} I^n M = \bot$, elementwise vanishing across all $I^n M$, and `IsHausdorff` (`Submodule.iInf_pow_smul_top_eq_bot_iff_isHausdorff`, `IsHausdorff.iff_forall_mem_pow_smul_top`, `IsHausdorff.eq_zero_of_forall_mem_pow_smul_top`).
- Action of linear maps on $I^n M$ (`LinearMap.map_mem_pow_smul_top`), descent along injective and left-invertible linear maps (`IsHausdorff.of_injective`, `IsHausdorff.submodule`, `IsHausdorff.of_leftInverse`), invariance under linear equivalences and tensor-product symmetry (`IsHausdorff.congr_linearEquiv`, `IsHausdorff.tensorProduct_comm_iff`), and split-cover / directed-supremum criteria (`IsHausdorff.of_forall_mem_range_leftInverse`, `IsHausdorff.of_iSup_eq_top_of_directed_of_leftInverse`).
2. **$J$-Adic Ideal Separatedness and $J$-Adic Module Separatedness**:
- `Module.IsAdicallyIdealSeparated` and `Module.IsAdicallyModuleSeparated`, definitional and `@[simp]` characterizations (`Module.isAdicallyIdealSeparated_def`, `Module.isAdicallyIdealSeparated_iff`, `Module.isAdicallyModuleSeparated_def`, `Module.isAdicallyModuleSeparated_iff`), and $\bot$-adic separatedness (`Module.isAdicallyIdealSeparated_bot`, `Module.isAdicallyModuleSeparated_bot`).
- The implication hierarchy (`Module.IsAdicallyModuleSeparated.isAdicallyIdealSeparated`, `Module.IsAdicallyModuleSeparated.isHausdorff`, `Module.IsAdicallyIdealSeparated.isHausdorff`, `Module.isAdicallyIdealSeparated_iff_forall_ideal`, `Module.IsAdicallyIdealSeparated.isHausdorff_tensorProduct`), ideal-power monotonicity (`Module.IsAdicallyIdealSeparated.of_pow_le`, `Module.IsAdicallyIdealSeparated.of_le`, `Module.IsAdicallyModuleSeparated.of_pow_le`, `Module.IsAdicallyModuleSeparated.of_le`), split descent and linear-equivalence invariance (`Module.IsAdicallyIdealSeparated.of_leftInverse`, `LinearEquiv.isAdicallyIdealSeparated_iff`, `Module.IsAdicallyModuleSeparated.of_leftInverse`, `LinearEquiv.isAdicallyModuleSeparated_iff`), finite-subset split covers (`Module.IsAdicallyIdealSeparated.of_forall_finset_subset_range_leftInverse`, `Module.IsAdicallyModuleSeparated.of_forall_finset_subset_range_leftInverse`), flat ideal separatedness (`IsHausdorff.ideal_tensorProduct_of_flat`, `Module.IsAdicallyIdealSeparated.of_flat_of_isHausdorff`), and Krull's Intersection Theorem over Noetherian and Noetherian local rings (`Module.IsAdicallyIdealSeparated.of_isNoetherianRing_of_le_jacobson`, `Module.IsAdicallyIdealSeparated.of_isNoetherianRing_of_isLocalRing`, `Module.IsAdicallyModuleSeparated.of_isNoetherianRing_of_le_jacobson`, `Module.IsAdicallyModuleSeparated.of_isNoetherianRing_of_isLocalRing`).
3. **Arithmetic Separation Witnesses**:
- Concrete positive and negative witnesses over $\mathbb{Z}$, $\mathbb{Z}/4\mathbb{Z}$, and $\mathbb{Z}/3\mathbb{Z}$, including separation of `Module.IsAdicallyIdealSeparated` from `Module.IsAdicallyModuleSeparated` on $\mathbb{Z}$ at $(2)$ (`IsHausdorff.int_span_two`, `IsHausdorff.not_zmod_three_span_two`, `Module.isAdicallyIdealSeparated_int_span_two`, `Module.not_isAdicallyModuleSeparated_int_span_two`, `Module.not_isAdicallyIdealSeparated_zmod_three_span_two`, `Module.isAdicallyModuleSeparated_zmod_four_span_two`, `Module.not_isAdicallyModuleSeparated_zmod_three_span_two`).

**Main declarations**

- `IsHausdorff.iff_forall_mem_pow_smul_top`, `IsHausdorff.eq_zero_of_forall_mem_pow_smul_top`, `Submodule.iInf_pow_smul_top_eq_bot_iff_isHausdorff`: elementwise and infimum characterizations of `IsHausdorff`.
- `LinearMap.map_mem_pow_smul_top`, `IsHausdorff.of_injective`, `IsHausdorff.submodule`, `IsHausdorff.of_leftInverse`, `IsHausdorff.congr_linearEquiv`, `IsHausdorff.of_forall_mem_range_leftInverse`, `IsHausdorff.of_iSup_eq_top_of_directed_of_leftInverse`, `IsHausdorff.tensorProduct_comm_iff`: descent, invariance, and directed split covers for `IsHausdorff`.
- `Module.IsAdicallyIdealSeparated`, `Module.isAdicallyIdealSeparated_def`, `Module.isAdicallyIdealSeparated_iff`, `Module.isAdicallyIdealSeparated_bot`, `Module.isAdicallyIdealSeparated_iff_forall_ideal`, `Module.IsAdicallyIdealSeparated.isHausdorff_tensorProduct`, `Module.IsAdicallyIdealSeparated.isHausdorff`, `Module.IsAdicallyIdealSeparated.of_pow_le`, `Module.IsAdicallyIdealSeparated.of_le`, `Module.IsAdicallyIdealSeparated.of_leftInverse`, `LinearEquiv.isAdicallyIdealSeparated_iff`, `Module.IsAdicallyIdealSeparated.of_isNoetherianRing_of_le_jacobson`, `Module.IsAdicallyIdealSeparated.of_isNoetherianRing_of_isLocalRing`, `Module.IsAdicallyIdealSeparated.of_forall_finset_subset_range_leftInverse`, `IsHausdorff.ideal_tensorProduct_of_flat`, `Module.IsAdicallyIdealSeparated.of_flat_of_isHausdorff`: $J$-adic ideal separatedness API.
- `Module.IsAdicallyModuleSeparated`, `Module.isAdicallyModuleSeparated_def`, `Module.isAdicallyModuleSeparated_iff`, `Module.isAdicallyModuleSeparated_bot`, `Module.IsAdicallyModuleSeparated.isAdicallyIdealSeparated`, `Module.IsAdicallyModuleSeparated.isHausdorff`, `Module.IsAdicallyModuleSeparated.of_pow_le`, `Module.IsAdicallyModuleSeparated.of_le`, `Module.IsAdicallyModuleSeparated.of_leftInverse`, `LinearEquiv.isAdicallyModuleSeparated_iff`, `Module.IsAdicallyModuleSeparated.of_isNoetherianRing_of_le_jacobson`, `Module.IsAdicallyModuleSeparated.of_isNoetherianRing_of_isLocalRing`, `Module.IsAdicallyModuleSeparated.of_forall_finset_subset_range_leftInverse`: $J$-adic module separatedness API.
- `IsHausdorff.int_span_two`, `IsHausdorff.not_zmod_three_span_two`, `Module.isAdicallyIdealSeparated_int_span_two`, `Module.not_isAdicallyModuleSeparated_int_span_two`, `Module.not_isAdicallyIdealSeparated_zmod_three_span_two`, `Module.isAdicallyModuleSeparated_zmod_four_span_two`, `Module.not_isAdicallyModuleSeparated_zmod_three_span_two`: explicit arithmetic witnesses.

**Sources**: [Krull 1938](https://doi.org/10.1515/crll.1938.179.204), *Dimensionstheorie in Stellenringen*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Amitsur's Theorem for Countable-Dimensional Algebras over Uncountable Fields

`PaperLib.RingTheory.Jacobson.Amitsur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/Amitsur.lean) · 14 public theorems · 0 definitions · 318 lines

This module proves Amitsur's theorem for countable-dimensional commutative algebras over uncountable fields (the uncountable-field Nullstellensatz) and its finite-type subalgebra corollaries:

1. **Transcendental inverse-shift independence and countable-dimensional field extensions**: if $t \in L$ is transcendental over a field $k$, the family $\{(t - c)^{-1} \mid c \in k\}$ is $k$-linearly independent (`Field.linearIndependent_sub_algebraMap_inv`). Consequently, when $k$ is uncountable, every field extension $L / k$ with $\dim_k(L) \le \aleph_0$ is algebraic (`Field.isAlgebraic_of_rank_le_aleph0_of_uncountable`), and when $k$ is also algebraically closed, the structure map $k \to L$ is bijective (`Field.algebraMap_bijective_of_rank_le_aleph0_of_uncountable`).
2. **Amitsur's theorem for Goldman domains, Jacobson rings, and residue fields**: over an uncountable field $k$, every countable-dimensional Goldman domain $R$ is already a field (`Ring.IsGoldmanDomain.isField_of_rank_le_aleph0_of_uncountable`). Combining this with Kaplansky's Goldman criterion (`isJacobsonRing_iff_forall_isGoldman_isMaximal` from `PaperLib.RingTheory.Spectrum.Goldman`) shows that every countable-dimensional commutative $k$-algebra $R$ is a Jacobson ring (`Ring.isJacobsonRing_of_rank_le_aleph0_of_uncountable`), and when $k$ is algebraically closed every maximal ideal $M$ of $R$ satisfies $R / M \cong k$ (`Ideal.IsMaximal.algebraMap_quotient_bijective_of_rank_le_aleph0`).
3. **Arbitrary subalgebras of finite-type algebras**: any subalgebra $R \subseteq S$ of a finite-type commutative $k$-algebra $S$ has countable $k$-rank (`Subalgebra.rank_le_aleph0_of_finiteType`) even when $R$ itself is not finitely generated. Over an uncountable field $k$, every such subalgebra $R$ is a Jacobson ring (`Subalgebra.isJacobsonRing_of_finiteType_of_uncountable`), and when $k$ is algebraically closed, $k \to R / M$ is bijective for every maximal ideal $M$ of $R$ (`Subalgebra.IsMaximal.algebraMap_quotient_bijective_of_finiteType`).
4. **Concrete witnesses and sharpness**: every $\mathbb{C}$-subalgebra $R \subseteq \mathbb{C}[X_0, X_1]$ is a Jacobson ring (`Complex.isJacobsonRing_subalgebra_mvPolynomial`), whereas over the countable field $\mathbb{Q}$ the localization $\mathbb{Q}[X]_{(X)}$ has countable $\mathbb{Q}$-rank (`Rat.rank_localization_atPrime_span_X_le_aleph0`) yet is not a Jacobson ring (`Rat.not_isJacobsonRing_localization_atPrime_span_X`).

**Main declarations**

- `Field.linearIndependent_sub_algebraMap_inv`: linear independence of $\{(t - c)^{-1} \mid c \in k\}$ for a transcendental element $t$ over $k$.
- `Field.isAlgebraic_of_rank_le_aleph0_of_uncountable`: countable-dimensional field extensions over uncountable fields are algebraic.
- `Field.algebraMap_bijective_of_rank_le_aleph0_of_uncountable`: countable-dimensional field extensions over uncountable algebraically closed fields are trivial.
- `Ring.IsGoldmanDomain.isField_of_rank_le_aleph0_of_uncountable`: countable-dimensional Goldman domains over uncountable fields are fields.
- `Ring.isJacobsonRing_of_rank_le_aleph0_of_uncountable`: **Amitsur's Theorem** — every countable-dimensional commutative algebra over an uncountable field is a Jacobson ring.
- `Ideal.IsMaximal.algebraMap_quotient_bijective_of_rank_le_aleph0`: weak Nullstellensatz for countable-dimensional commutative algebras over uncountable algebraically closed fields.
- `Algebra.rank_le_aleph0_of_finiteType`, `Subalgebra.rank_le_aleph0_of_finiteType`: countable rank bound for finite-type commutative algebras and arbitrary subalgebras thereof.
- `Subalgebra.isJacobsonRing_of_finiteType_of_uncountable`, `Subalgebra.IsMaximal.algebraMap_quotient_bijective_of_finiteType`: Jacobson and Nullstellensatz properties for arbitrary subalgebras of finite-type algebras over uncountable fields.
- `Complex.isJacobsonRing_subalgebra_mvPolynomial`, `Complex.algebraMap_quotient_bijective_subalgebra_mvPolynomial`, `Rat.instIsMaximalSpanX`, `Rat.rank_localization_atPrime_span_X_le_aleph0`, `Rat.not_isJacobsonRing_localization_atPrime_span_X`: positive $\mathbb{C}$-subalgebra witnesses and countable-field sharpness counterexample $\mathbb{Q}[X]_{(X)}$.

**Sources**: [Amitsur 1956](https://doi.org/10.1090/s0002-9939-1956-0075933-2), *Algebras Over Infinite Fields*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Jacobson's Commutativity Theorem

`PaperLib.RingTheory.Jacobson.Commutativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/Commutativity.lean) · 9 public theorems · 2 definitions · 797 lines

This module proves Jacobson's Commutativity Theorem (1945) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): every associative unital ring `R` in which each element `x` satisfies `x ^ n = x` for some integer `n > 1` (depending on `x`) is commutative.

**Main definitions**

- `Ring.commRingOfForallExistsPowEq`: non-instance `CommRing R` constructor from Jacobson's power-reproduction hypothesis.

**Main results**

- `Ring.isReduced_of_forall_exists_pow_eq`: a monoid with zero in which every element satisfies `x ^ n = x` for some `n > 1` is reduced.
- `IsIdempotentElem.commute_of_isReduced`: every idempotent in a reduced ring commutes with every element of the ring.
- `DivisionRing.mul_comm_of_forall_exists_pow_eq`: Jacobson's Commutativity Theorem for division rings.
- `Ring.mul_comm_of_forall_exists_pow_eq`: Jacobson's Commutativity Theorem for associative unital rings.
- `Ring.mul_comm_of_pow_eq`: uniform-exponent specialization (`1 < n` and `∀ x, x ^ n = x`).
- `TwoSidedIdeal.quotient_mul_comm_of_forall_exists_pow_eq`, `TwoSidedIdeal.quotient_mul_comm_of_pow_sub_mem`: commutativity of two-sided ideal quotients satisfying `x ^ n - x ∈ A`.
- `Ring.zmod_six_pow_three_eq`, `Ring.not_forall_exists_pow_eq_matrix_fin_two_zmod_two`: concrete positive and sharpness witnesses over `ZMod 6` and `Matrix (Fin 2) (Fin 2) (ZMod 2)`.

**Sources**: [Jacobson 1945](https://doi.org/10.2307/1969205), *Structure Theory for Algebraic Algebras of Bounded Degree*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*


### Hierarchy of $\Delta$-Clean, Uniquely Clean, and Quasipolar Rings

`PaperLib.RingTheory.Jacobson.DeltaRadical.CleanHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/DeltaRadical/CleanHierarchy.lean) · 90 public theorems · 1 definitions · 1,460 lines

This module establishes the elementwise and ringwise implications, isomorphism invariance, uniquely clean and uniquely $\Delta$-clean rigidity theorems, polynomial and matrix obstructions, and triangular sharpness witnesses for the clean, $\Delta$-clean, uniquely clean, and quasipolar hierarchies over arbitrary associative unital rings:

1. **General implications and radical collapse**: $\Delta$-clean (resp. strongly $\Delta$-clean) elements are clean (resp. strongly clean), $J$-quasipolar elements are $\Delta$-quasipolar and quasipolar, $J$-quasipolar (resp. $\Delta$-quasipolar) rings are strongly $J$-clean (resp. strongly $\Delta$-clean), $\Delta$-spectral and $J$-spectral idempotents are unique, and on $\Delta$-clean rings `PaperLib.Ring.deltaRadical R` equals `Ring.jacobson R`, equating $\Delta$-clean with $J$-clean, strongly $\Delta$-clean with strongly $J$-clean, and $\Delta$-quasipolar with $J$-quasipolar rings.
2. **Uniquely clean structure (Nicholson–Zhou) and Cui–Chen local criterion**: uniquely clean rings are abelian, pass to corners, satisfy `2 ∈ Ring.jacobson R` and `u - 1 ∈ Ring.jacobson R` for units `u`, and are $J$-quasipolar; `Nonempty ((R ⧸ Ring.jacobson R) ≃+* ZMod 2)` holds iff `R` is local and uniquely clean (equivalently, local and $\Delta$-clean).
3. **Abelian equivalence and uniquely $\Delta$-clean rigidity**: over `[Ring.IsIdempotentCentral R]`, seven $\Delta$-clean/$J$-clean/uniquely clean/quasipolar classes coincide (`PaperLib.Ring.abelian_deltaClean_tfae`); unconditionally, `PaperLib.Ring.IsUniquelyDeltaCleanRing R ↔ PaperLib.Ring.IsUniqueCleanRing R`, and all nine ring classes are `RingEquiv`-invariant.
4. **Obstructions and `T_2(ZMod 2)` sharpness**: `x ^ 2 - x ∈ Ring.jacobson R` on $\Delta$-clean rings obstructs `PaperLib.Ring.IsDeltaCleanRing` on `Polynomial R` and `Matrix n n R` (`[Nontrivial n]`, `[Nontrivial R]`), while `Matrix.upperTriangularSubring (Fin 2) (ZMod 2)` is $J$-quasipolar yet neither abelian, uniquely clean, nor uniquely $\Delta$-clean.

**Main declarations**

- `PaperLib.Ring.IsStronglyJCleanElem.isJCleanElem`, `PaperLib.Ring.IsJCleanElem.isDeltaCleanElem`, `PaperLib.Ring.IsStronglyJCleanElem.isStronglyDeltaCleanElem`, `PaperLib.Ring.IsStronglyDeltaCleanElem.isDeltaCleanElem`, `PaperLib.Ring.IsDeltaCleanElem.isCleanElem`, `PaperLib.Ring.IsStronglyDeltaCleanElem.isStronglyCleanElem`, `PaperLib.Ring.IsDeltaSpectralIdempotent.eq`, `PaperLib.Ring.IsJSpectralIdempotent.eq`, `PaperLib.Ring.IsJSpectralIdempotent.isDeltaSpectralIdempotent`, `PaperLib.Ring.IsJSpectralIdempotent.isSpectralIdempotent_one_sub`, `PaperLib.Ring.IsJQuasipolarElem.isDeltaQuasipolarElem`, `PaperLib.Ring.IsJQuasipolarElem.isQuasipolarElem`.
- `PaperLib.Ring.IsStronglyJCleanRing.toIsJCleanRing`, `PaperLib.Ring.IsJCleanRing.toIsDeltaCleanRing`, `PaperLib.Ring.IsStronglyJCleanRing.toIsStronglyDeltaCleanRing`, `PaperLib.Ring.IsStronglyDeltaCleanRing.toIsDeltaCleanRing`, `PaperLib.Ring.IsDeltaCleanRing.toIsCleanRing`, `PaperLib.Ring.IsStronglyDeltaCleanRing.toIsStronglyCleanRing`, `PaperLib.Ring.IsJQuasipolarRing.toIsDeltaQuasipolarRing`, `PaperLib.Ring.IsJQuasipolarRing.toIsQuasipolarRing`, `PaperLib.Ring.IsJQuasipolarRing.toIsStronglyJCleanRing`, `PaperLib.Ring.IsDeltaQuasipolarRing.toIsStronglyDeltaCleanRing`, `PaperLib.Ring.deltaRadical_eq_jacobson_of_isDeltaCleanRing`, `PaperLib.Ring.isDeltaCleanRing_iff_isJCleanRing`, `PaperLib.Ring.isStronglyDeltaCleanRing_iff_isStronglyJCleanRing`, `PaperLib.Ring.isDeltaQuasipolarRing_iff_isJQuasipolarRing`.
- `PaperLib.Ring.IsUniqueCleanElem.isCleanElem`, `PaperLib.Ring.IsUniqueCleanRing.toIsCleanRing`, `PaperLib.Ring.IsUniqueCleanRing.isIdempotentCentral`, `PaperLib.IsIdempotentElem.isUniqueCleanRing_corner_of_mem_center`, `PaperLib.IsIdempotentElem.isUniqueCleanRing_corner`, `PaperLib.Ring.two_mem_jacobson_of_isUniqueCleanRing`, `PaperLib.Ring.sub_one_mem_jacobson_of_isUnit_of_isUniqueCleanRing`, `PaperLib.Ring.IsUniqueCleanRing.isJQuasipolarRing`, `PaperLib.Ring.nonempty_quotient_jacobson_equiv_zmod_two_iff`, `PaperLib.Ring.local_deltaClean_tfae`, `PaperLib.Ring.abelian_deltaClean_tfae`, `PaperLib.Ring.two_mem_deltaRadical_of_isDeltaCleanRing`, `PaperLib.Ring.commute_of_isUniquelyDeltaCleanElem_of_isUnit`, `PaperLib.Ring.mem_deltaRadical_of_sq_eq_zero_of_isUniquelyDeltaCleanRing`, `PaperLib.Ring.IsUniquelyDeltaCleanRing.isIdempotentCentral`, `PaperLib.Ring.isUniquelyDeltaCleanRing_iff_isUniqueCleanRing`.
- `PaperLib.RingEquiv.isJCleanRing_iff`, `PaperLib.RingEquiv.isStronglyJCleanRing_iff`, `PaperLib.RingEquiv.isDeltaCleanRing_iff`, `PaperLib.RingEquiv.isStronglyDeltaCleanRing_iff`, `PaperLib.RingEquiv.isUniqueCleanRing_iff`, `PaperLib.RingEquiv.isUniquelyDeltaCleanRing_iff`, `PaperLib.RingEquiv.isJQuasipolarRing_iff`, `PaperLib.RingEquiv.isDeltaQuasipolarRing_iff`, `PaperLib.RingEquiv.isQuasipolarRing_iff`.
- `PaperLib.Ring.sq_sub_self_mem_jacobson_of_isDeltaCleanRing`, `PaperLib.Polynomial.not_isDeltaCleanRing`, `PaperLib.Matrix.not_isDeltaCleanRing`, `PaperLib.Matrix.instIsJQuasipolarRingUpperTriangularFinTwoZModTwo`, `PaperLib.Matrix.not_isIdempotentCentral_upperTriangularSubring_fin_two_zmod_two`, `PaperLib.Matrix.not_isUniqueCleanRing_upperTriangularSubring_fin_two_zmod_two`, `PaperLib.Matrix.not_isUniquelyDeltaCleanRing_upperTriangularSubring_fin_two_zmod_two`, `PaperLib.Matrix.exists_ne_deltaClean_decomp_upperTriangularSubring_fin_two_zmod_two`.

**Sources**: [Nicholson & Zhou 2004](https://doi.org/10.1017/s0017089504001727), *Rings in Which Elements Are Uniquely the Sum of an Idempotent and a Unit*; [Cui & Chen 2013](https://doi.org/10.1080/00927872.2012.660670), *Characterizations of Quasipolar Rings*; [Chen 2010](https://doi.org/10.1080/00927870903451959), *On Uniquely Clean Rings*; [Chen, Wang & Zhou 2008](https://doi.org/10.1016/j.jpaa.2008.06.004), *Rings in which elements are uniquely the sum of an idempotent and a unit that commute*; [Leroy & Matczuk 2019](https://doi.org/10.1090/conm/727/14640), *Remarks on the Jacobson radical*; [Wang & Chen 2004](https://doi.org/10.1017/s0004972700034493), *On two open problems about strongly clean rings*; [Chen, Yang & Zhou 2006](https://doi.org/10.1080/00927870600860791), *On Strongly Clean Matrix and Triangular Matrix Rings*; [Nicholson 1999](https://doi.org/10.1080/00927879908826649), *Strongly clean rings and Fitting's lemma*; [Ying & Chen 2012](https://doi.org/10.1142/s1005386712000557), *On Quasipolar Rings*; [Nicholson 1977](https://doi.org/10.1090/s0002-9947-1977-0439876-2), *Lifting Idempotents and Exchange Rings*


### The $\Delta$-Radical, Double Commutants, Quasinilpotence, and Clean/Quasipolar Definitions

`PaperLib.RingTheory.Jacobson.DeltaRadical.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/DeltaRadical/Defs.lean) · 100 public theorems · 27 definitions · 1,098 lines

For an arbitrary associative unital ring `R`, the *Leroy–Matczuk $\Delta$-radical* `PaperLib.Ring.deltaRadical R` consists of all elements `r : R` whose sum `r + u` with every unit `u : R` remains a unit. Unlike the Jacobson radical `Ring.jacobson R`, `PaperLib.Ring.deltaRadical R` need not be a left or right ideal of `R`; instead it forms the unique largest right-quasiregular `NonUnitalSubring R` closed under left or right multiplication by units, and is closed under multiplication by nilpotent elements and idempotents while containing no nonzero idempotents.

**Main declarations**

- `PaperLib.Ideal.asNonUnitalSubring`, `PaperLib.Ideal.mem_asNonUnitalSubring`, `PaperLib.Ideal.coe_asNonUnitalSubring`, `PaperLib.Ideal.isLeftIdeal_asNonUnitalSubring`, `PaperLib.Ideal.isRightIdeal_asNonUnitalSubring`, `PaperLib.Ideal.isTwoSidedIdeal_asNonUnitalSubring`.
- `PaperLib.Ring.deltaRadical`, `PaperLib.Ring.deltaRadical_def`, `PaperLib.Ring.mem_deltaRadical_iff`, `PaperLib.Ring.mem_deltaRadical_tfae`, `PaperLib.Ring.jacobson_le_deltaRadical`, `PaperLib.Ring.mem_deltaRadical_of_mem_jacobson`, `PaperLib.Ring.mem_deltaRadical_quotient_mk_iff_of_le_jacobson`, `PaperLib.Ring.comap_deltaRadical_quotient_mk_of_le_jacobson`.
- `PaperLib.Ring.isUnit_one_add_of_mem_deltaRadical`, `PaperLib.Ring.isUnit_add_one_of_mem_deltaRadical`, `PaperLib.Ring.isQuasiregular_of_mem_deltaRadical`, `PaperLib.Ring.exists_mem_deltaRadical_quasiregular`, `PaperLib.Ring.mul_mem_deltaRadical_of_isUnit_left`, `PaperLib.Ring.mul_mem_deltaRadical_of_isUnit_right`, `PaperLib.Ring.mul_mem_deltaRadical_of_isNilpotent_left`, `PaperLib.Ring.mul_mem_deltaRadical_of_isNilpotent_right`, `PaperLib.Ring.mul_mem_deltaRadical_of_isIdempotentElem_left`, `PaperLib.Ring.mul_mem_deltaRadical_of_isIdempotentElem_right`, `PaperLib.Ring.le_deltaRadical_of_quasiregular_of_mul_isUnit_right`, `PaperLib.Ring.le_deltaRadical_of_quasiregular_of_mul_isUnit_left`, `PaperLib.Ring.eq_zero_of_mem_deltaRadical_of_isIdempotentElem`, `PaperLib.Ring.not_one_mem_deltaRadical`, `PaperLib.Ring.deltaRadical_ideal_tfae`, `PaperLib.Ring.deltaRadical_eq_jacobson_of_isLocalRing`, `PaperLib.Ring.deltaRadical_eq_jacobson_of_isCleanRing`.
- `PaperLib.Ring.commutant`, `PaperLib.Ring.doubleCommutant`, `PaperLib.Ring.instCommRingDoubleCommutant`, `PaperLib.Ring.center_le_doubleCommutant`, `PaperLib.Ring.doubleCommutant_le_commutant`, `PaperLib.Ring.commutant_add_of_mem_center`, `PaperLib.Ring.doubleCommutant_add_of_mem_center`, `PaperLib.Ring.mem_commutant_conj_units_iff`, `PaperLib.Ring.mem_doubleCommutant_conj_units_iff`, `PaperLib.Ring.IsQuasinilpotent`, `PaperLib.Ring.quasinilpotentSet`, `PaperLib.Ring.isQuasinilpotent_of_isNilpotent`, `PaperLib.Ring.isQuasinilpotent_of_mem_jacobson`, `PaperLib.Ring.mem_deltaRadical_of_isQuasinilpotent_of_units_le_center`, `PaperLib.Ring.quasinilpotentSet_subset_deltaRadical_of_units_le_center`.
- `PaperLib.Ring.IsJCleanElem`, `PaperLib.Ring.IsJCleanRing`, `PaperLib.Ring.IsStronglyJCleanElem`, `PaperLib.Ring.IsStronglyJCleanRing`, `PaperLib.Ring.IsDeltaCleanElem`, `PaperLib.Ring.IsDeltaCleanRing`, `PaperLib.Ring.IsStronglyDeltaCleanElem`, `PaperLib.Ring.IsStronglyDeltaCleanRing`, `PaperLib.Ring.IsUniqueCleanElem`, `PaperLib.Ring.IsUniqueCleanRing`, `PaperLib.Ring.IsUniquelyDeltaCleanElem`, `PaperLib.Ring.IsUniquelyDeltaCleanRing`, `PaperLib.Ring.IsJSpectralIdempotent`, `PaperLib.Ring.IsJQuasipolarElem`, `PaperLib.Ring.IsJQuasipolarRing`, `PaperLib.Ring.IsDeltaSpectralIdempotent`, `PaperLib.Ring.IsDeltaQuasipolarElem`, `PaperLib.Ring.IsDeltaQuasipolarRing`, `PaperLib.Ring.IsSpectralIdempotent`, `PaperLib.Ring.IsQuasipolarElem`, `PaperLib.Ring.IsQuasipolarRing`.

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Leroy & Matczuk 2019](https://doi.org/10.1090/conm/727/14640), *Remarks on the Jacobson radical*; [Nicholson 1977](https://doi.org/10.1090/s0002-9947-1977-0439876-2), *Lifting Idempotents and Exchange Rings*; [Nicholson 1999](https://doi.org/10.1080/00927879908826649), *Strongly clean rings and Fitting's lemma*; [Nicholson & Zhou 2004](https://doi.org/10.1017/s0017089504001727), *Rings in Which Elements Are Uniquely the Sum of an Idempotent and a Unit*; [Ying & Chen 2012](https://doi.org/10.1142/s1005386712000557), *On Quasipolar Rings*


### General Noncommutative Dorroh Extensions, Quasi-Regularity, and $\Delta$-Radicals

`PaperLib.RingTheory.Jacobson.DeltaRadical.Dorroh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/DeltaRadical/Dorroh.lean) · 122 public theorems · 14 definitions · 1,383 lines

For an associative unital ring `R` and a non-unital associative ring `V` equipped with a compatible `(R, R)`-bimodule structure (`PaperLib.Ring.IsDorrohBimodule R V`), the *Dorroh extension* `PaperLib.Ring.DorrohExtension R V` ($D(R, V) = R \oplus V$) equips `R × V` with componentwise addition, identity `(1, 0)`, and multiplication `(r, v) * (s, w) = (r * s, r • w + MulOpposite.op s • v + v * w)`. Unlike Mathlib's `Unitization R A`, `PaperLib.Ring.DorrohExtension R V` forms an associative unital ring over an arbitrary noncommutative ring `R` and compatible `(R, R)`-bimodule non-unital ring `V`.

**Main declarations**

- `PaperLib.Ring.IsDorrohBimodule`, `PaperLib.Ring.isDorrohBimodule_iff`, `PaperLib.Ring.instIsDorrohBimoduleOfIsCentralScalar`, `PaperLib.Ring.existsUnique_quasiInverse_of_right_quasiregular`, `PaperLib.Ring.isQuasiregular_of_right_quasiregular`.
- `PaperLib.Ideal.instModuleToNonUnitalSubring`, `PaperLib.Ideal.instModuleOpToNonUnitalSubring`, `PaperLib.Ideal.instSMulCommClassToNonUnitalSubring`, `PaperLib.Ideal.instIsDorrohBimoduleToNonUnitalSubring`, `PaperLib.Ideal.exists_right_quasiInverse_asNonUnitalSubring`.
- `PaperLib.Ring.DorrohExtension`, `PaperLib.Ring.DorrohExtension.equiv`, `PaperLib.Ring.DorrohExtension.addEquiv`, `PaperLib.Ring.DorrohExtension.inl`, `PaperLib.Ring.DorrohExtension.inr`, `PaperLib.Ring.DorrohExtension.instSemiring`, `PaperLib.Ring.DorrohExtension.instRing`, `PaperLib.Ring.DorrohExtension.inlRingHom`, `PaperLib.Ring.DorrohExtension.fstRingHom`, `PaperLib.Ring.DorrohExtension.inrNonUnitalRingHom`, `PaperLib.Ring.DorrohExtension.kerFstNonUnitalRingEquiv`, `PaperLib.Ring.DorrohExtension.quotientKerFstRingEquiv`.
- `PaperLib.Ring.DorrohExtension.isUnit_fst_of_isUnit`, `PaperLib.Ring.DorrohExtension.isUnit_inl`, `PaperLib.Ring.DorrohExtension.fst_mem_deltaRadical_of_mem_deltaRadical`, `PaperLib.Ring.DorrohExtension.fst_mem_jacobson_of_mem_jacobson`, `PaperLib.Ring.DorrohExtension.existsUnique_mk_one_inv`, `PaperLib.Ring.DorrohExtension.isUnit_mk_one`, `PaperLib.Ring.DorrohExtension.isUnit_iff_isUnit_fst`, `PaperLib.Ring.DorrohExtension.unitsEquivProd`, `PaperLib.Ring.DorrohExtension.mem_deltaRadical_iff`, `PaperLib.Ring.DorrohExtension.mem_jacobson_iff`, `PaperLib.Ring.DorrohExtension.equiv_image_deltaRadical`, `PaperLib.Ring.DorrohExtension.equiv_image_jacobson`.
- `PaperLib.Ring.DorrohExtension.isDeltaQuasipolarRing_of_dorrohExtension`, `PaperLib.Ring.DorrohExtension.isJQuasipolarRing_of_dorrohExtension`, `PaperLib.Ring.DorrohExtension.isStronglyDeltaCleanRing_of_dorrohExtension`, `PaperLib.Ring.DorrohExtension.isDeltaQuasipolarRing_of_base`, `PaperLib.Ring.DorrohExtension.isJQuasipolarRing_of_base`, `PaperLib.Ring.DorrohExtension.isStronglyDeltaCleanRing_of_base`, `PaperLib.Ring.DorrohExtension.isDeltaQuasipolarRing_iff`, `PaperLib.Ring.DorrohExtension.isJQuasipolarRing_iff`, `PaperLib.Ring.DorrohExtension.isStronglyDeltaCleanRing_iff`.
- `PaperLib.Ring.DorrohExtension.IntAtTwo`, `PaperLib.Ring.DorrohExtension.TwoIntAtTwo`, `PaperLib.Ring.DorrohExtension.maximalIdeal_intAtTwo_eq_span_two`, `PaperLib.Ring.DorrohExtension.exists_right_quasiInverse_twoIntAtTwo`, `PaperLib.Ring.DorrohExtension.isUnit_intAtTwo_iff`, `PaperLib.Ring.DorrohExtension.mem_deltaRadical_intAtTwo_iff`, `PaperLib.Ring.DorrohExtension.mem_jacobson_intAtTwo_iff`, `PaperLib.Ring.DorrohExtension.deltaRadical_intAtTwo_eq_jacobson`, `PaperLib.Ring.DorrohExtension.isJQuasipolarRing_intAtTwo`, `PaperLib.Ring.DorrohExtension.isDeltaQuasipolarRing_intAtTwo`, `PaperLib.Ring.DorrohExtension.isJQuasipolarRing_dorroh_intAtTwo`, `PaperLib.Ring.DorrohExtension.isDeltaQuasipolarRing_dorroh_intAtTwo`, `PaperLib.Ring.DorrohExtension.isStronglyDeltaCleanRing_dorroh_intAtTwo`, `PaperLib.Ring.DorrohExtension.deltaRadical_poly_intAtTwo_ne_jacobson`.

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Rosa & Heyman 1984](https://doi.org/10.1007/bf01194047), *A note on radicals and the Dorroh extension*; [Leroy & Matczuk 2019](https://doi.org/10.1090/conm/727/14640), *Remarks on the Jacobson radical*; [Chen 2006](https://doi.org/10.1080/00927870600550202), *A Question on Strongly Clean Rings*; [Fields 1971](https://doi.org/10.1090/s0002-9939-1971-0271100-6), *Zero divisors and nilpotent elements in power series rings*; [Dorroh 1932](https://doi.org/10.1090/s0002-9904-1932-05333-2), *Concerning adjunctions to algebras*


### Products, Corners, Matrix Rigidity, and Quasinilpotent Separation for $\Delta(R)$

`PaperLib.RingTheory.Jacobson.DeltaRadical.Matrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/DeltaRadical/Matrix.lean) · 46 public theorems · 0 definitions · 967 lines

This module establishes the behavior of the Leroy–Matczuk $\Delta$-radical `PaperLib.Ring.deltaRadical`, the Jacobson radical `Ring.jacobson`, double commutants, and algebraic quasinilpotence across ring equivalences, direct products (`R × S`, `∀ i, R i`), idempotent corners (`he.Corner`), full matrix rings (`Matrix n n R`, transvection rigidity for `[Nontrivial n]`), upper-triangular matrix subrings (`Matrix.upperTriangularSubring n R`), quasinilpotent matrices over fields (Fitting kernel/range stabilization `A ^ Fintype.card n = 0`), polynomial rings over `NoZeroDivisors` rings, and separating/sharpness witnesses over `(Localization.AtPrime (Ideal.span {(2 : ℤ)}))[X]` and `ℚ`.

**Main declarations**

- `PaperLib.RingEquiv.mem_deltaRadical_iff`, `PaperLib.RingEquiv.mem_jacobson_iff`, `PaperLib.RingEquiv.mem_commutant_iff`, `PaperLib.RingEquiv.mem_doubleCommutant_iff`, `PaperLib.RingEquiv.isQuasinilpotent_iff`, `PaperLib.Ring.mem_deltaRadical_prod_iff`, `PaperLib.Ring.deltaRadical_prod`, `PaperLib.Ring.mem_deltaRadical_pi_iff`, `PaperLib.Ring.coe_deltaRadical_pi`.
- `PaperLib.Ring.mem_deltaRadical_corner_of_mem_deltaRadical`, `PaperLib.Ring.compress_mem_deltaRadical_corner`.
- `PaperLib.Ring.mem_jacobson_matrix_iff`, `PaperLib.Ring.mem_deltaRadical_matrix_iff`, `PaperLib.Ring.deltaRadical_matrix_eq_jacobson`, `PaperLib.Ring.mem_deltaRadical_matrix_fin_iff`, `PaperLib.Ring.deltaRadical_matrix_fin_eq_jacobson`.
- `PaperLib.Matrix.isUnit_upperTriangularSubring_iff_forall_diag`, `PaperLib.Ring.mem_deltaRadical_upperTriangularSubring_iff`, `PaperLib.Ring.mem_jacobson_upperTriangularSubring_iff_forall_diag`, `PaperLib.Ring.mem_jacobson_upperTriangularSubring_of_isStrictlyUpperTriangular`.
- `PaperLib.Matrix.pow_card_eq_zero_of_isQuasinilpotent`, `PaperLib.Matrix.isQuasinilpotent_iff_isNilpotent`, `PaperLib.Ring.quasinilpotentSet_matrix_eq_setOf_isNilpotent`.
- `PaperLib.Polynomial.mem_deltaRadical_iff`, `PaperLib.Polynomial.isQuasinilpotent_iff_eq_zero`, `PaperLib.Ring.quasinilpotentSet_polynomial_eq_singleton_zero`, `PaperLib.Ring.jacobson_polynomial_eq_bot`, `PaperLib.Polynomial.mem_deltaRadical_localizationAtPrime_two_iff`, `PaperLib.Ring.two_mem_deltaRadical_polynomial_localizationAtPrime_two`, `PaperLib.Ring.two_notMem_jacobson_polynomial_localizationAtPrime_two`, `PaperLib.Ring.not_isQuasinilpotent_two_polynomial_localizationAtPrime_two`, `PaperLib.Ring.deltaRadical_ne_jacobson_polynomial_localizationAtPrime_two`, `PaperLib.Matrix.isQuasinilpotent_and_notMem_deltaRadical_single_rat`, `PaperLib.Ring.compress_two_mem_deltaRadical_corner_matrix_fin_two`, `PaperLib.Ring.deltaRadical_corner_matrix_fin_two_ne_bot`, `PaperLib.Ring.deltaRadical_matrix_fin_one_ne_jacobson_polynomial_localizationAtPrime_two`.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Leroy & Matczuk 2019](https://doi.org/10.1090/conm/727/14640), *Remarks on the Jacobson radical*; [Chen, Yang & Zhou 2006](https://doi.org/10.1080/00927870600860791), *On Strongly Clean Matrix and Triangular Matrix Rings*; [Chen, Yang & Zhou 2005](https://doi.org/10.1016/j.jalgebra.2005.08.005), *When is the 2 x 2 matrix ring over a commutative local ring strongly clean?*; [Chin 2009](https://doi.org/10.1007/s12044-009-0014-3), *Clean elements in abelian rings*; [Fields 1971](https://doi.org/10.1090/s0002-9939-1971-0271100-6), *Zero divisors and nilpotent elements in power series rings*


### The Δ-Subring `Ring.deltaSubring` and ΔU-Rings

`PaperLib.RingTheory.Jacobson.DeltaSubring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/DeltaSubring.lean) · 68 public theorems · 3 definitions · 795 lines

Following Leroy–Matczuk (2019) and Karabacak–Koşan–Quynh–Tai (2021), for an associative unital ring `R` (not assumed commutative), the Δ-subring `Ring.deltaSubring R` (`Δ(R)`) consists of those elements `x : R` such that `x + u` is a unit for every unit `u : R`. It is a proper non-unital subring of `R` (when `Nontrivial R`) containing the Jacobson radical `Ring.jacobson R`, closed under left and right multiplication by units, and containing no nonzero idempotents. A ring `R` is a ΔU-ring (`Ring.IsDeltaURing R`) if `u - 1 ∈ Ring.deltaSubring R` for every unit `u : R`, equivalently `1 + Δ(R) = U(R)` or `U(R) + U(R) = Δ(R)`.

**Main declarations**

- `Ideal.toNonUnitalSubring`: canonical coercion of a left ideal `I : Ideal R` to `NonUnitalSubring R`, with `Ideal.mem_toNonUnitalSubring`, `Ideal.coe_toNonUnitalSubring`, and `Ideal.toAddSubgroup_toNonUnitalSubring`.
- `Ring.deltaSubring`, `Ring.deltaSubring_def`, `Ring.mem_deltaSubring_iff`, `Ring.mem_deltaSubring_iff_isUnit_one_sub_mul_left`, `Ring.mem_deltaSubring_iff_isUnit_one_sub_mul_right`, `Ring.mem_deltaSubring_iff_isUnit_one_add_mul_left`, `Ring.mem_deltaSubring_iff_isUnit_one_add_mul_right`, `Ring.isUnit_add_of_mem_deltaSubring`, `Ring.isUnit_one_add_of_mem_deltaSubring`, `Ring.isUnit_one_sub_of_mem_deltaSubring`, `Ring.mul_mem_deltaSubring_of_isUnit_left`, `Ring.mul_mem_deltaSubring_of_isUnit_right`: definition and elementwise characterizations of `Ring.deltaSubring R` as a `NonUnitalSubring R`.
- `Ring.mem_deltaSubring_of_mem_jacobson`, `Ring.jacobson_le_deltaSubring`, `Ring.jacobson_toAddSubgroup_le_deltaSubring`, `Ring.deltaSubring_eq_jacobson_iff_left_ideal`, `Ring.deltaSubring_eq_jacobson_iff_right_ideal`, `Ring.deltaSubring_eq_jacobson_iff_two_sided_ideal`, `IsIdempotentElem.eq_zero_of_mem_deltaSubring`, `Ring.not_isUnit_of_mem_deltaSubring`, `Ring.one_notMem_deltaSubring`, `Ring.deltaSubring_lt_top`: comparison with `Ring.jacobson`, ideal characterizations, idempotent vanishing, and non-unitality.
- `RingEquiv.mem_deltaSubring_iff`, `Ring.op_mem_deltaSubring_mulOpposite_iff`, `Ring.mem_deltaSubring_mulOpposite_iff`, `Prod.mem_deltaSubring_iff`, `Pi.mem_deltaSubring_iff`, `Ring.mem_deltaSubring_map_iff_of_surjective_of_isLocalHom`, `Ring.mem_deltaSubring_quotient_mk_iff_of_le_jacobson`, `Ring.mem_deltaSubring_quotient_jacobson_iff`, `IsIdempotentElem.mem_deltaSubring_corner_of_coe_mem`, `Ring.isLocalRing_iff_forall_isUnit_or_mem_deltaSubring`, `Ring.deltaSubring_eq_jacobson_of_isLocalRing`, `PowerSeries.mem_deltaSubring_iff`: isomorphism, opposite, product, surjective local homomorphism, quotient, corner, formal power series, and local-ring characterizations.
- `Ring.IsDeltaURing`, `Ring.isDeltaURing_def`, `Ring.isDeltaURing_iff`, `Ring.isDeltaURing_iff_forall_unit_add_unit_mem`, `Ring.exists_isUnit_add_of_mem_deltaSubring`, `Ring.deltaSubring_eq_set_add_units`, `Ring.isUnit_iff_sub_one_mem_deltaSubring`, `Ring.isDeltaURing_iff_of_surjective_of_isLocalHom`, `Ring.isDeltaURing_quotient_iff_of_le_jacobson`, `RingEquiv.isDeltaURing_iff`, `Prod.isDeltaURing_iff`, `Pi.isDeltaURing_iff`, `Ring.isDeltaURing_mulOpposite_iff`, `PowerSeries.isDeltaURing_iff`: ΔU-rings and their permanence properties.
- `Int.deltaSubring_eq_bot`, `Polynomial.C_powerSeries_X_mem_deltaSubring`, `Polynomial.C_powerSeries_X_notMem_jacobson`, `Polynomial.X_mul_C_powerSeries_X_notMem_deltaSubring`, `Polynomial.jacobson_lt_deltaSubring_powerSeries_rat`, `Polynomial.jacobson_toAddSubgroup_lt_deltaSubring_powerSeries_rat`, `Polynomial.not_forall_mul_mem_deltaSubring_left_powerSeries_rat`, `Polynomial.not_forall_mul_mem_deltaSubring_right_powerSeries_rat`, `ZMod.isDeltaURing_two`, `ZMod.isDeltaURing_four`, `ZMod.not_isDeltaURing_three`, `Int.not_isDeltaURing`: nontrivial positive and negative witnesses, including strict separation `J(ℚ⟦X⟧[Y]) < Δ(ℚ⟦X⟧[Y])`.

**Sources**: [Leroy & Matczuk 2019](https://doi.org/10.1090/conm/727/14640), *Remarks on the Jacobson radical*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*


### Jacobson Filtration Quotients, Local Centers, and J-Dimension

`PaperLib.RingTheory.Jacobson.FiltrationQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/FiltrationQuotient.lean) · 71 public theorems · 11 definitions · 1,291 lines

Flags: 1 formalization caveat

This module develops quotient and dimension theory for the Jacobson radical filtration `Ring.jacobson A ^ n` over (not necessarily commutative) rings and algebras:

- **Two-sided joins and radical powers in quotients**: the join `I ⊔ J` of two-sided ideals is two-sided (`Ideal.sup_isTwoSided`), surjective ring homomorphisms commute with ideal products and powers even in noncommutative rings (`Ideal.map_mul_of_surjective`, `Ideal.map_pow_of_surjective`), and for any two-sided ideal `I ≤ Ring.jacobson R` we obtain `Ring.jacobson (R ⧸ I) ^ n = Ideal.map (Ideal.Quotient.mk I) (Ring.jacobson R ^ n)` together with the canonical ring and algebra isomorphisms `(R ⧸ I) ⧸ Ring.jacobson (R ⧸ I) ^ n ≃+* R ⧸ (Ring.jacobson R ^ n ⊔ I)` (`Ring.quotientJacobsonPowEquiv`, `Algebra.quotientJacobsonPowAlgEquiv`, using the scoped instance `Ring.JacobsonFiltration` for `(I ⊔ J).IsTwoSided`).
- **Local-ring center under codimension-one Jacobson radical**: when a `K`-algebra `A` satisfies `∀ a : A, ∃ c : K, a - algebraMap K A c ∈ Ring.jacobson A`, the Jacobson radical of `Subalgebra.center K A` equals the pullback of `Ring.jacobson A` (`Ring.jacobson_center_eq_comap`). When `K` is a field and `A` is nontrivial, the center is a local ring (`Ring.isLocalRing_center_of_jacobson_codim_one`) with residue field isomorphic to `K`.
- **J-dimension**: for a `K`-algebra `A`, `Algebra.HasJPolyGrowth K A` holds when every filtration quotient `A ⧸ Ring.jacobson A ^ n` is finite-dimensional over `K` with polynomial dimension growth, and `Algebra.jdim K A : WithTop ℝ` is the infimum of admissible growth exponents (or `⊤`). We establish invariance under `K`-algebra isomorphism (`Algebra.jdim_congr`), upper and lower asymptotic bounds, vanishing for finite-dimensional algebras, the dichotomy `Algebra.jdim K A = 0 ∨ Algebra.jdim K A = 1` when `Algebra.jdim K A ≤ 1` under stabilization hypotheses (`Algebra.jdim_eq_zero_or_one_of_le_one`), and the characterization `Algebra.jdim K A = 0 ↔ FiniteDimensional K A`.
- **Concrete witnesses**: we compute `Algebra.jdim K K = 0`, `Algebra.jdim K K⟦X⟧ = 1` (together with the center/local-ring codimension-one check), `Algebra.jdim K (K[X] ⧸ Ideal.span {X ^ 3}) = 0` with nonvanishing Jacobson radical, and `Ring.jacobson K[X] = ⊥` yielding `Algebra.jdim K K[X] = ⊤`.

**Main declarations**

- `Ideal.sup_isTwoSided`, `Ideal.map_mul_of_surjective`, `Ideal.map_pow_of_surjective`, `Ring.jacobson_isTwoSided`, `Ring.jacobson_quotient_pow_eq`, `Ring.quotientJacobsonPowEquiv`, `Algebra.quotientJacobsonPowAlgEquiv`.
- `Ring.isUnit_center_iff`, `Ring.jacobson_center_eq_comap`, `Ring.isLocalRing_center_of_jacobson_codim_one`, `Algebra.quotientJacobsonAlgEquivOfCodimOne`, `Algebra.centerQuotientJacobsonAlgEquivOfCodimOne`, `Algebra.centerResidueAlgEquivOfCodimOne`.
- `Algebra.HasJPolyGrowth`, `Algebra.jdim`, `Algebra.jdim_congr`, `Algebra.jdim_le_of_eventually_finrank_bound`, `Algebra.jdim_le_of_finrank_bound`, `Algebra.jdim_ge_of_eventually_lower_bound`, `Algebra.jdim_ge_of_lower_bound`, `Algebra.jdim_eq_of_finrank_bounds`, `Algebra.jdim_eq_one_of_linear_growth`, `Algebra.jdim_eq_zero_of_finiteDimensional`, `Algebra.finrank_quotient_jacobson_pow_ge`, `Algebra.one_le_jdim_of_strictAnti_pow`, `Algebra.jdim_eq_zero_or_one_of_le_one`, `Algebra.jdim_eq_zero_or_one_of_le_one_of_stabilizes`, `Algebra.jdim_eq_zero_iff_finiteDimensional`, `Algebra.jdim_eq_zero_iff_finiteDimensional_of_pow_eq_bot`.
- `Algebra.jdim_field_self`, `Ring.jacobson_powerSeries`, `Ring.jacobson_powerSeries_pow`, `PowerSeries.quotientJacobsonPowLinearEquiv`, `Algebra.finrank_quotient_jacobson_pow_powerSeries`, `Algebra.jdim_powerSeries`, `Polynomial.quotientSpanXPowLinearEquiv`, `Algebra.jdim_quotient_span_X_pow_three`, `Ring.jacobson_quotient_span_X_pow_three_ne_bot`, `Ring.jacobson_polynomial`, `Algebra.jdim_polynomial`.

**Sources**: [Krause & Lenagan 1999](https://doi.org/10.1090/gsm/022), *Growth of Algebras and Gelfand-Kirillov Dimension*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Intersection Flatness, Ohm–Rush Modules, and Chevalley's Criterion

`PaperLib.RingTheory.Jacobson.IntersectionFlat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/IntersectionFlat.lean) · 52 public theorems · 4 definitions · 941 lines

This module develops intersection flatness, weak intersection flatness for ideals, Ohm–Rush content ideals and Ohm–Rush modules, bridges to `IsHausdorff` and `Module.IsAdicallyIdealSeparated`, Chevalley's topological approximation criterion for intersection flatness, automatic intersection flatness over commutative Artinian rings, and concrete separation witnesses, all proved unconditionally under standard Lean axioms:

1. **Intersection flatness, weak intersection flatness for ideals, and Ohm–Rush content**:
- `PaperLib.Module.IsIntersectionFlat`, `PaperLib.Module.IsWeaklyIntersectionFlatForIdeals`, `PaperLib.Module.ohmRushContent`, and `PaperLib.Module.IsOhmRush`, together with their characterizations (`PaperLib.Module.isIntersectionFlat_iff`, `PaperLib.Module.isWeaklyIntersectionFlatForIdeals_iff`, `PaperLib.Module.isOhmRush_iff`, `PaperLib.Module.ohmRushContent_def`, `PaperLib.Module.le_ohmRushContent_iff`, `PaperLib.Module.mem_ohmRushContent_iff`, `PaperLib.Module.ohmRushContent_zero`, `PaperLib.Module.ohmRushContent_le`).
- Invariance under $R$-linear equivalences (`PaperLib.LinearEquiv.ohmRushContent_apply`, `PaperLib.LinearEquiv.isIntersectionFlat_iff`, `PaperLib.LinearEquiv.isWeaklyIntersectionFlatForIdeals_iff`, `PaperLib.LinearEquiv.isOhmRush_iff`), identification of $\mathrm{im}(S \otimes_R I \to S \otimes_R R)$ with $I S$ under $\rho_S$ (`PaperLib.Module.map_rid_range_lTensor_subtype`), the non-flat elementwise characterization `PaperLib.Module.isWeaklyIntersectionFlatForIdeals_iff_forall_mem_ohmRushContent_smul_top`, the flat Ohm–Rush equivalence `PaperLib.Module.isWeaklyIntersectionFlatForIdeals_iff_isOhmRush`, and the implication hierarchy (`PaperLib.Module.IsIntersectionFlat.flat`, `PaperLib.Module.IsOhmRush.flat`, `PaperLib.Module.IsIntersectionFlat.isWeaklyIntersectionFlatForIdeals`, `PaperLib.Module.IsIntersectionFlat.isOhmRush`, `PaperLib.Module.IsWeaklyIntersectionFlatForIdeals.mem_ohmRushContent_smul_top`, `PaperLib.Module.IsWeaklyIntersectionFlatForIdeals.isOhmRush`, `PaperLib.Module.IsOhmRush.isWeaklyIntersectionFlatForIdeals`).
2. **Bridges to `IsHausdorff` and `Module.IsAdicallyIdealSeparated`**:
- Descent from `PaperLib.Module.IsWeaklyIntersectionFlatForIdeals` to `IsHausdorff` and `Module.IsAdicallyIdealSeparated` whenever $\bigcap_{n \in \mathbb{N}} I^n = \bot$, including Krull specializations over Noetherian rings at $I \le J(R)$ and Noetherian local rings at $I \neq \top$: see `PaperLib.IsHausdorff.of_isWeaklyIntersectionFlatForIdeals`, `PaperLib.IsHausdorff.of_isWeaklyIntersectionFlatForIdeals_of_le_jacobson`, `PaperLib.IsHausdorff.of_isWeaklyIntersectionFlatForIdeals_of_isLocalRing`, `PaperLib.Module.IsAdicallyIdealSeparated.of_forall_fg_isWeaklyIntersectionFlatForIdeals`, `PaperLib.Module.IsAdicallyIdealSeparated.of_isWeaklyIntersectionFlatForIdeals`, `PaperLib.Module.IsAdicallyIdealSeparated.of_isWeaklyIntersectionFlatForIdeals_of_le_jacobson`, and `PaperLib.Module.IsAdicallyIdealSeparated.of_isWeaklyIntersectionFlatForIdeals_of_isLocalRing`.
3. **Finite submodule intersections, Chevalley's criterion, and Artinian flatness**:
- Monotonicity (`PaperLib.Module.range_lTensor_subtype_mono`), commutation of flat base change with binary and finite submodule intersections (`PaperLib.Module.range_lTensor_subtype_inf`, `PaperLib.Module.range_lTensor_subtype_biInf_finset`, using Mathlib's `lTensor_mkQ` for the quotient-kernel description), Chevalley's criterion `PaperLib.Module.IsIntersectionFlat.of_flat_of_chevalley`, finite stabilization of arbitrary submodule intersections in finitely generated modules over commutative Artinian rings (`PaperLib.Submodule.exists_finset_biInf_eq_iInf_of_isArtinianRing`), and automatic intersection flatness over commutative Artinian rings (`PaperLib.Module.IsIntersectionFlat.of_flat_of_isArtinianRing`, `PaperLib.Module.IsOhmRush.of_flat_of_isArtinianRing`, `PaperLib.Module.IsWeaklyIntersectionFlatForIdeals.of_flat_of_isArtinianRing`).
4. **Concrete separation witnesses**:
- Self-witnesses on any commutative ring $R$ (`PaperLib.Module.map_lid_range_lTensor_subtype`, `PaperLib.Module.isIntersectionFlat_self`, `PaperLib.Module.isWeaklyIntersectionFlatForIdeals_self`, `PaperLib.Module.isOhmRush_self`), non-flat failure on $\mathbb{Z}/2\mathbb{Z}$ over $\mathbb{Z}$ (`PaperLib.Module.not_flat_zmod_two`, `PaperLib.Module.not_isWeaklyIntersectionFlatForIdeals_int_zmod_two`, `PaperLib.Module.not_isOhmRush_int_zmod_two`, `PaperLib.Module.not_isIntersectionFlat_int_zmod_two`), and flat non-Ohm–Rush separation on $\mathbb{Q}$ over $\mathbb{Z}$ (`PaperLib.Module.ohmRushContent_int_rat_eq_bot`, `PaperLib.Module.not_isWeaklyIntersectionFlatForIdeals_int_rat`, `PaperLib.Module.not_isOhmRush_int_rat`, `PaperLib.Module.not_isIntersectionFlat_int_rat`).

**Main definitions**

- `PaperLib.Module.IsIntersectionFlat`, `PaperLib.Module.isIntersectionFlat_iff`: commutation of flat base change $S \otimes_R -$ with arbitrary submodule intersections in finitely generated $R$-modules.
- `PaperLib.Module.IsWeaklyIntersectionFlatForIdeals`, `PaperLib.Module.isWeaklyIntersectionFlatForIdeals_iff`: commutation of ideal scalar multiplication on $S$ with arbitrary intersections of ideals of $R$.
- `PaperLib.Module.ohmRushContent`, `PaperLib.Module.ohmRushContent_def`, `PaperLib.Module.IsOhmRush`, `PaperLib.Module.isOhmRush_iff`: Ohm–Rush content ideal $c_S(x)$ and Ohm–Rush modules.

**Main results**

- `PaperLib.Module.le_ohmRushContent_iff`, `PaperLib.Module.mem_ohmRushContent_iff`, `PaperLib.Module.ohmRushContent_zero`, `PaperLib.Module.ohmRushContent_le`, `PaperLib.LinearEquiv.ohmRushContent_apply`, `PaperLib.LinearEquiv.isIntersectionFlat_iff`, `PaperLib.LinearEquiv.isWeaklyIntersectionFlatForIdeals_iff`, `PaperLib.LinearEquiv.isOhmRush_iff`: basic content lattice properties and linear-equivalence invariance.
- `PaperLib.Module.IsIntersectionFlat.flat`, `PaperLib.Module.IsIntersectionFlat.iInf_range_lTensor_subtype`, `PaperLib.Module.IsWeaklyIntersectionFlatForIdeals.iInf_smul_top`, `PaperLib.Module.IsOhmRush.flat`, `PaperLib.Module.IsOhmRush.mem_ohmRushContent_smul_top`, `PaperLib.Module.map_rid_range_lTensor_subtype`, `PaperLib.Module.IsIntersectionFlat.isWeaklyIntersectionFlatForIdeals`, `PaperLib.Module.IsIntersectionFlat.isOhmRush`, `PaperLib.Module.IsWeaklyIntersectionFlatForIdeals.mem_ohmRushContent_smul_top`, `PaperLib.Module.isWeaklyIntersectionFlatForIdeals_iff_forall_mem_ohmRushContent_smul_top`, `PaperLib.Module.IsWeaklyIntersectionFlatForIdeals.isOhmRush`, `PaperLib.Module.IsOhmRush.isWeaklyIntersectionFlatForIdeals`, `PaperLib.Module.isWeaklyIntersectionFlatForIdeals_iff_isOhmRush`: the Ohm–Rush equivalence and implication hierarchy.
- `PaperLib.IsHausdorff.of_isWeaklyIntersectionFlatForIdeals`, `PaperLib.IsHausdorff.of_isWeaklyIntersectionFlatForIdeals_of_le_jacobson`, `PaperLib.IsHausdorff.of_isWeaklyIntersectionFlatForIdeals_of_isLocalRing`, `PaperLib.Module.IsAdicallyIdealSeparated.of_forall_fg_isWeaklyIntersectionFlatForIdeals`, `PaperLib.Module.IsAdicallyIdealSeparated.of_isWeaklyIntersectionFlatForIdeals`, `PaperLib.Module.IsAdicallyIdealSeparated.of_isWeaklyIntersectionFlatForIdeals_of_le_jacobson`, `PaperLib.Module.IsAdicallyIdealSeparated.of_isWeaklyIntersectionFlatForIdeals_of_isLocalRing`: bridges to adic Hausdorffness and adic ideal separatedness.
- `PaperLib.Module.range_lTensor_subtype_mono`, `PaperLib.Module.range_lTensor_subtype_inf`, `PaperLib.Module.range_lTensor_subtype_biInf_finset`, `PaperLib.Module.IsIntersectionFlat.of_flat_of_chevalley`, `PaperLib.Submodule.exists_finset_biInf_eq_iInf_of_isArtinianRing`, `PaperLib.Module.IsIntersectionFlat.of_flat_of_isArtinianRing`, `PaperLib.Module.IsOhmRush.of_flat_of_isArtinianRing`, `PaperLib.Module.IsWeaklyIntersectionFlatForIdeals.of_flat_of_isArtinianRing`: finite submodule intersections, Chevalley's criterion, and automatic Artinian intersection flatness.
- `PaperLib.Module.map_lid_range_lTensor_subtype`, `PaperLib.Module.isIntersectionFlat_self`, `PaperLib.Module.isWeaklyIntersectionFlatForIdeals_self`, `PaperLib.Module.isOhmRush_self`, `PaperLib.Module.not_flat_zmod_two`, `PaperLib.Module.not_isWeaklyIntersectionFlatForIdeals_int_zmod_two`, `PaperLib.Module.not_isOhmRush_int_zmod_two`, `PaperLib.Module.not_isIntersectionFlat_int_zmod_two`, `PaperLib.Module.ohmRushContent_int_rat_eq_bot`, `PaperLib.Module.not_isWeaklyIntersectionFlatForIdeals_int_rat`, `PaperLib.Module.not_isOhmRush_int_rat`, `PaperLib.Module.not_isIntersectionFlat_int_rat`: concrete separation witnesses.

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Normalizing Bases and the Jacobson Radical (Passman's Theorems 16.3 and 16.5)

`PaperLib.RingTheory.Jacobson.NormalizingBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/NormalizingBasis.lean) · 41 public theorems · 14 definitions · 1,087 lines

This module develops finite normalizing bases and left-linear retractions for arbitrary (not necessarily commutative) associative unital rings and proves D. S. Passman's comparison theorems for the Jacobson radical of a ring extension $R \subseteq S$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Left retractions and Passman's Theorem 16.5**: `Subring.HasLeftRetraction` is equivalent to $R$ being a left $R$-module direct summand of $S$ (`Subring.hasLeftRetraction_iff_exists_isCompl`, `Subring.hasLeftRetraction_iff_exists_addSubgroup`), and implies $J(S) \cap R \subseteq J(R)$ (`Subring.jacobson_comap_le_of_hasLeftRetraction`).
2. **Normalizing bases**: `Subring.NormalizingBasis R n` packages a left $R$-basis $y_1, \dots, y_n \in S$ containing $1$ with automorphisms $\varphi_i \in \mathrm{Aut}(R)$ such that $y_i r = \varphi_i(r) y_i$, yielding coordinates `coord`, equivalence `coordLinearEquiv`, and retraction `retract`, whence $J(S) \cap R \subseteq J(R)$ (`jacobson_comap_le`).
3. **Passman's Theorem 16.3**: $J(R) S$ is two-sided (`isTwoSided_map_jacobson`), satisfies $J(R) S \subseteq J(S)$ (`map_jacobson_le`) and $J(S) \cap R = J(R)$ (`jacobson_comap_eq`), and obeys $J(S)^n \subseteq J(R) S$ (`jacobson_pow_le_map_jacobson`, `jacobson_pow_eq_bot`).
4. **Ore extension base change**: `Subring.oreCoeffSubring`, `Subring.NormalizingBasis.oreExtension`, and `Subalgebra.oreExtensionEquiv` lift a normalizing basis fixed by $(\sigma, \delta)$ to `TauCeti.OreExtension σ δ`.
5. **Concrete witnesses and sharpness**: `GaussianInt.intNormalizingBasis` for $\mathbb{Z} \subset \mathbb{Z}[i]$ and `TrivSqZeroExt.dualNormalizingBasis` for $\mathbb{Z} \subset \mathbb{Z}[\varepsilon]/(\varepsilon^2)$ (sharpness at $n = 2$).

**Main definitions**

- `Subring.HasLeftRetraction`: existence of an additive homomorphism $\pi : S \to R$ with $\pi(1) = 1$ and $\pi(r s) = r \pi(s)$.
- `Subring.NormalizingBasis`: finite left $R$-basis of size $n$ containing $1$ whose elements normalize $R$ via ring automorphisms $\varphi_i : R \simeq+* R$.
- `Subring.NormalizingBasis.coord`, `Subring.NormalizingBasis.oneIndex`, `Subring.NormalizingBasis.retract`, `Subring.NormalizingBasis.coordLinearEquiv`: coordinate map, identity basis index, canonical left retraction, and $R$-linear equivalence $S \simeq_R R^n$.
- `Subring.oreCoeffSubring`, `Subring.NormalizingBasis.oreExtension`, `Subalgebra.oreExtensionEquiv`: coefficient subring in an Ore extension, base change of a normalizing basis fixed by $(\sigma, \delta)$, and identification with the restricted Ore extension.
- `GaussianInt.intNormalizingBasis`, `TrivSqZeroExt.dualNormalizingBasis`: normalizing bases of size $2$ for $\mathbb{Z} \subset \mathbb{Z}[i]$ and $A \subset A[\varepsilon]/(\varepsilon^2)$.

**Main results**

- `Subring.hasLeftRetraction_iff_exists_isCompl`, `Subring.hasLeftRetraction_iff_exists_addSubgroup`: equivalence of left $R$-linear retractions with direct-sum complements $S = R \oplus U$.
- `Subring.jacobson_comap_le_of_hasLeftRetraction`, `Subring.NormalizingBasis.jacobson_comap_le`: Passman's Theorem 16.5 ($J(S) \cap R \subseteq J(R)$).
- `Subring.NormalizingBasis.mem_ideal_map_iff`, `Subring.NormalizingBasis.mem_map_jacobson_iff`, `Subring.NormalizingBasis.isTwoSided_map_jacobson`: coordinate descriptions of extended ideals $S K$ and two-sidedness of $J(R) S$.
- `Subring.NormalizingBasis.map_jacobson_le`, `Subring.NormalizingBasis.jacobson_comap_eq`, `Subring.NormalizingBasis.jacobson_pow_le_map_jacobson`, `Subring.NormalizingBasis.jacobson_pow_eq_bot`: Passman's Theorem 16.3 ($J(R) S \subseteq J(S)$, $J(S) \cap R = J(R)$, and $J(S)^n \subseteq J(R) S$).
- `GaussianInt.jacobson_comap_int_eq`, `GaussianInt.jacobson_pow_two_le_map_int`, `TrivSqZeroExt.jacobson_pow_two_le_map_inl`, `TrivSqZeroExt.inr_one_mem_jacobson_not_mem_map_int`: concrete radical equalities and sharpness witness at $n = 2$.

**Sources**: [Passman 1971](https://openalex.org/W620541137), *Infinite group rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Canonical Algebra Structure and Finite Frobenius Stages of the Perfection

`PaperLib.RingTheory.Jacobson.PerfectClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/PerfectClosure.lean) · 29 public theorems · 3 definitions · 400 lines

For any prime `p` and any commutative ring `R` in which `(p : R) = 0` (including the zero ring), this module equips `TauCeti.ColimitPerfection R p hR` with its canonical `R`-algebra structure induced by `TauCeti.ColimitPerfection.of R p hR`, proves the stage-image inclusion `Set.range (mk R p hR n) ⊆ Set.range (mk R p hR (n + m))`, characterizes nontriviality via `Nontrivial (TauCeti.ColimitPerfection R p hR) ↔ Nontrivial R` without reducedness hypotheses, and establishes finite Frobenius-stage covers for finite subsets, finite indexed families, and pairs. When `R` has prime characteristic `p` (`[CharP R p]`), it provides the parallel canonical `R`-algebra structure, unconditional `Nontrivial (PerfectClosure R p)` instance (without requiring `[IsReduced R]` or `[Nontrivial R]`), stage-image inclusion, and finite Frobenius-stage covers on Mathlib's `PerfectClosure R p`, and upgrades `TauCeti.ColimitPerfection.ringEquivPerfectClosure` to the canonical `R`-algebra equivalence `TauCeti.ColimitPerfection.algEquivPerfectClosure`.

**Main declarations**

- `TauCeti.ColimitPerfection.instAlgebra`: canonical `R`-algebra structure on `TauCeti.ColimitPerfection R p hR` for `(hR : (p : R) = 0)`, together with `TauCeti.ColimitPerfection.algebraMap_eq_of` and `TauCeti.ColimitPerfection.algebraMap_apply`.
- `TauCeti.ColimitPerfection.range_mk_subset_range_mk_add`: stage-image inclusion `Set.range (mk R p hR n) ⊆ Set.range (mk R p hR (n + m))`.
- `TauCeti.ColimitPerfection.nontrivial_iff`, `TauCeti.ColimitPerfection.instNontrivial`, `TauCeti.ColimitPerfection.subsingleton_iff`, `TauCeti.ColimitPerfection.instSubsingleton`, `TauCeti.ColimitPerfection.instCharP`, `TauCeti.ColimitPerfection.instNontrivialOfCharP`: nontriviality and characteristic-`p` API for `TauCeti.ColimitPerfection R p hR` without reducedness hypotheses.
- `TauCeti.ColimitPerfection.exists_stage_cover`, `TauCeti.ColimitPerfection.exists_stage_family`, `TauCeti.ColimitPerfection.stageExponent`, `TauCeti.ColimitPerfection.stageExponent_def`, `TauCeti.ColimitPerfection.stageExponent_spec`, `TauCeti.ColimitPerfection.exists_common_stage_pair`: common finite Frobenius-stage covers in `TauCeti.ColimitPerfection R p hR`.
- `TauCeti.ColimitPerfection.algEquivPerfectClosure`, `TauCeti.ColimitPerfection.toRingEquiv_algEquivPerfectClosure`, `TauCeti.ColimitPerfection.algEquivPerfectClosure_apply`, `TauCeti.ColimitPerfection.algEquivPerfectClosure_of`, `TauCeti.ColimitPerfection.ringEquivPerfectClosure_mk`, `TauCeti.ColimitPerfection.algEquivPerfectClosure_mk`, `TauCeti.ColimitPerfection.algEquivPerfectClosure_symm_mk`: canonical `R`-algebra equivalence `TauCeti.ColimitPerfection R p hR ≃ₐ[R] PerfectClosure R p` under `[CharP R p]`.
- `PerfectClosure.instAlgebra`, `PerfectClosure.algebraMap_eq_of`, `PerfectClosure.algebraMap_apply`, `PerfectClosure.mk_add_iterate_frobenius`, `PerfectClosure.range_mk_subset_range_mk_add`, `PerfectClosure.instNontrivial`: canonical `R`-algebra structure, stage-shift and stage-image inclusion, and unconditional nontriviality on `PerfectClosure R p` under `[CharP R p]`.
- `PerfectClosure.exists_stage_cover`, `PerfectClosure.exists_stage_family`, `PerfectClosure.stageExponent`, `PerfectClosure.stageExponent_def`, `PerfectClosure.stageExponent_spec`, `PerfectClosure.exists_common_stage_pair`: common finite Frobenius-stage covers in `PerfectClosure R p`.
- `TauCeti.ColimitPerfection.nontrivial_zmod_two`, `TauCeti.ColimitPerfection.exists_common_stage_zmod_two`, `PerfectClosure.nontrivial_zmod_two`, `PerfectClosure.exists_common_stage_zmod_two`: concrete nontriviality and common Frobenius-stage witnesses over `ZMod 2`.

**Sources**: [Bhatt & Scholze 2016](https://doi.org/10.1007/s00222-016-0710-4), *Projectivity of the Witt vector affine Grassmannian*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Quasi-Nilpotent Elements, Rationally Closed Subrings, Corners, and Radical Quotients

`PaperLib.RingTheory.Jacobson.Quasinilpotent.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/Quasinilpotent/Basic.lean) · 38 public theorems · 2 definitions · 591 lines

Over an associative unital ring `R` (not assumed commutative), an element `a : R` is *quasi-nilpotent* (`PaperLib.Ring.IsQuasinilpotent a`, imported from `PaperLib.RingTheory.Jacobson.DeltaRadical.Defs`) if `1 + a * x` (equivalently `1 - a * x`) is a unit in `R` for every `x : R` commuting with `a` (`Commute a x`). Over a commutative ring `C`, quasi-nilpotence coincides with membership in the Jacobson radical `Ring.jacobson C`, whereas over general noncommutative rings both the set of nilpotent elements and `Ring.jacobson R` are strictly contained in the set of quasi-nilpotent elements.

**Main definitions**

- `PaperLib.Subring.IsRationallyClosed`: inverse-closed unital subrings ($U(R) \cap S = U(S)$).

**Main results**

- `PaperLib.Ring.isQuasinilpotent_iff_commute`, `PaperLib.Ring.isQuasinilpotent_iff_commute_mul_left`, `PaperLib.Ring.isQuasinilpotent_iff_one_add`, `PaperLib.Ring.isQuasinilpotent_iff_one_add_mul_left`: `Commute`-based characterizations of `PaperLib.Ring.IsQuasinilpotent`.
- `PaperLib.Ring.IsQuasinilpotent.isUnit_one_sub`, `PaperLib.Ring.IsQuasinilpotent.isUnit_one_add`, `PaperLib.Ring.isQuasinilpotent_zero`, `PaperLib.Ring.isQuasinilpotent_of_subsingleton`, `PaperLib.Ring.IsQuasinilpotent.not_isUnit`, `PaperLib.Ring.not_isQuasinilpotent_of_isUnit`, `PaperLib.Ring.not_isQuasinilpotent_one`, `PaperLib.Ring.IsQuasinilpotent.neg`, `PaperLib.Ring.isQuasinilpotent_neg_iff`, `PaperLib.Ring.isQuasinilpotent_iff_mem_jacobson`: elementary properties and commutative radical characterization.
- `PaperLib.Ring.isQuasinilpotent_conj_iff`, `PaperLib.Ring.isQuasinilpotent_inv_conj_iff`, `PaperLib.Ring.isQuasinilpotent_op_iff`, `PaperLib.Ring.isQuasinilpotent_unop_iff`, `PaperLib.Prod.isQuasinilpotent_iff`, `PaperLib.Pi.isQuasinilpotent_iff`: invariance under conjugation, opposite rings, and products.
- `PaperLib.Subring.isRationallyClosed_def`, `PaperLib.Subring.isRationallyClosed_iff`, `PaperLib.Subring.IsRationallyClosed.isUnit_coe_iff`, `PaperLib.Subring.isRationallyClosed_top`, `PaperLib.Subring.IsRationallyClosed.trans`, `PaperLib.Subring.isRationallyClosed_range_of_leftInverse`, `PaperLib.Subring.isRationallyClosed_center`, `PaperLib.Subring.IsRationallyClosed.isQuasinilpotent_of_coe`, `PaperLib.Ring.mem_jacobson_center_of_isQuasinilpotent`: rationally closed subrings and descent of quasi-nilpotence.
- `PaperLib.IsIdempotentElem.isQuasinilpotent_corner_iff`, `PaperLib.Ring.isQuasinilpotent_of_quotient_of_le_jacobson`, `PaperLib.Ring.isQuasinilpotent_of_quotient_jacobson`: idempotent corner equivalence and lifting modulo two-sided ideals contained in `Ring.jacobson R`.
- `PaperLib.ZMod.isQuasinilpotent_two_four`, `PaperLib.ZMod.not_isQuasinilpotent_three_four`, `PaperLib.Matrix.isQuasinilpotent_single_zero_one_rat`, `PaperLib.Matrix.single_zero_one_notMem_jacobson_rat`, `PaperLib.PowerSeries.isQuasinilpotent_X_rat`, `PaperLib.PowerSeries.not_isNilpotent_X_rat`: concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Algebraic quasinilpotents (1 - ax ∈ Rˣ for all commuting x), invariance under rationally closed subrings and Peirce corners, and lifting across Jacobson quotients (8 declarations; Harte 1988)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Harte 1988](https://openalex.org/W1517447268), *Invertibility and Singularity for Bounded Linear Operators*


### Quasi-Nilpotent Elements in Ring Constructions

`PaperLib.RingTheory.Jacobson.Quasinilpotent.Constructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/Quasinilpotent/Constructions.lean) · 56 public theorems · 6 definitions · 1,453 lines

This module establishes unit criteria, rational closure of diagonal and constant subrings, and quasi-nilpotence criteria for standard ring constructions over arbitrary (possibly noncommutative) associative unital rings, proved under standard Lean axioms:

1. **Trivial square-zero extensions (`TrivSqZeroExt R M`)**: rational closure of `(TrivSqZeroExt.inlHom R M).range`, lifting of quasi-nilpotence from the diagonal projection `a.fst`, and the two-way equivalence `PaperLib.Ring.IsQuasinilpotent (TrivSqZeroExt.inl r) ↔ PaperLib.Ring.IsQuasinilpotent r` (noting that the converse fails for general elements `inl a.fst + inr m` with `m ≠ 0` when `R` is noncommutative).
2. **Formal triangular matrix rings (`FormalTriangular A B M`)**: rational closure of the diagonal section `(FormalTriangular.diagInl A B M).range`, lifting from diagonal entries `x.fst` and `x.snd`, and the exact diagonal equivalence `PaperLib.Ring.IsQuasinilpotent (FormalTriangular.diagInl A B M p)`.
3. **Upper-triangular matrix subrings (`Matrix.upperTriangularSubring n R`)**: diagonal projection `PaperLib.Matrix.upperTriangularDiagRingHom` and section `PaperLib.Matrix.piToUpperTriangularRingHom`, rational closure of the diagonal image, and quasi-nilpotence from diagonal entries (reusing the unit characterization `PaperLib.Matrix.isUnit_upperTriangularSubring_iff_forall_diag` from `PaperLib.RingTheory.Jacobson.DeltaRadical.Matrix`).
4. **Formal power series and truncated polynomial rings**: rational closure of `PowerSeries.C.range`, lifting of quasi-nilpotence from `PowerSeries.constantCoeff`, two-sidedness of `Ideal.span {(X ^ n : R[X])}` (`PaperLib.Polynomial.isTwoSided_span_singleton_X_pow` and scoped instance `PaperLib.Polynomial.instIsTwoSidedSpanSingletonXPow`), constant-coefficient homomorphism, and unit / quasi-nilpotence criteria on `R[X] ⧸ Ideal.span {X ^ n}` (for `1 ≤ n`) and `R[X] ⧸ TwoSidedIdeal.span {X ^ n}`.
5. **Centralizers, group rings, and the Connell--Zhou theorem**: rational closure of centralizers, rational closure of `MonoidAlgebra.singleOneRingHom.range` and subgroup embeddings `R[H] ↪ R[G]`, the finite-group right-regular representation `PaperLib.MonoidAlgebra.rightRegMatrixHom` with rational closure and coefficientwise radical lift (via `PaperLib.Ring.mem_jacobson_matrix_iff` from `PaperLib.RingTheory.Jacobson.DeltaRadical.Matrix`), persistence of `single 1 r` over locally finite groups (with an explicit counterexample over `Multiplicative ℤ` showing local finiteness cannot be dropped), modular augmentation ideal nilpotency for finite `p`-groups, and the Connell--Zhou radical/unit/quasi-nilpotence theorem for locally finite `p`-groups.

**Main definitions**

- `PaperLib.Matrix.upperTriangularDiagRingHom`, `PaperLib.Matrix.piToUpperTriangularRingHom`: diagonal projection and diagonal embedding for upper-triangular matrix subrings.
- `PaperLib.Polynomial.truncPolyConstantCoeffHom`, `PaperLib.Polynomial.twoSidedQuotientXPowRingEquiv`: constant-coefficient homomorphism and two-sided quotient isomorphism for truncated polynomial rings `R[X] ⧸ (X ^ n)`.
- `PaperLib.MonoidAlgebra.rightRegMatrixHom`: right-regular matrix representation of a finite group ring.

**Main results**

- `PaperLib.TrivSqZeroExt.isRationallyClosed_range_inlHom`, `PaperLib.TrivSqZeroExt.isQuasinilpotent_inl_iff`, `PaperLib.FormalTriangular.isRationallyClosed_range_diagInl`, `PaperLib.FormalTriangular.isQuasinilpotent_diagInl_iff`.
- `PaperLib.Matrix.isRationallyClosed_range_piToUpperTriangularRingHom`, `PaperLib.Matrix.isQuasinilpotent_of_forall_diag_upperTriangularSubring`, `PaperLib.Matrix.isQuasinilpotent_piToUpperTriangularRingHom_iff`.
- `PaperLib.PowerSeries.isRationallyClosed_range_C`, `PaperLib.PowerSeries.isQuasinilpotent_C_iff`, `PaperLib.Polynomial.isTwoSided_span_singleton_X_pow`, `PaperLib.Polynomial.instIsTwoSidedSpanSingletonXPow`, `PaperLib.Polynomial.isUnit_quotient_X_pow_mk_iff`, `PaperLib.Polynomial.isQuasinilpotent_quotient_X_pow_C_iff`, `PaperLib.Polynomial.isUnit_twoSidedQuotient_X_pow_mk_iff`, `PaperLib.Polynomial.isQuasinilpotent_twoSidedQuotient_X_pow_C_iff`.
- `PaperLib.Subring.isRationallyClosed_centralizer`, `PaperLib.MonoidAlgebra.isRationallyClosed_range_singleOneRingHom`, `PaperLib.MonoidAlgebra.isRationallyClosed_range_mapDomainRingHom_subtype`, `PaperLib.MonoidAlgebra.isUnit_iff_isUnit_rightRegMatrixHom`, `PaperLib.MonoidAlgebra.mem_jacobson_of_forall_coeff_mem_jacobson`, `PaperLib.MonoidAlgebra.isQuasinilpotent_singleOne_iff_of_isLocallyFinite`, `PaperLib.MonoidAlgebra.not_isQuasinilpotent_singleOne_X_multiplicativeInt`, `PaperLib.MonoidAlgebra.isNilpotent_ker_augmentation_of_finite_isPGroup`, `PaperLib.MonoidAlgebra.augmentation_ker_le_jacobson_of_isLocallyFinite_isPGroup`, `PaperLib.MonoidAlgebra.isUnit_iff_augmentation_of_isLocallyFinite_isPGroup`, `PaperLib.MonoidAlgebra.isQuasinilpotent_of_augmentation_of_isLocallyFinite_isPGroup`.

**Literature-linked results**

- *theorem, exact match* — Transfer of quasinilpotence across trivial extensions, formal triangular rings, upper triangular matrices, R[[X]], R[X]/(X^n), and locally finite group rings (6 declarations; Cui & Chen 2018)
- *theorem, close match* — Nilpotency of the augmentation ideal of a finite p-group over a ring where p is nilpotent and unit/Jacobson consequences for locally finite p-group rings (4 declarations; Connell 1963)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Harte 1988](https://openalex.org/W1517447268), *Invertibility and Singularity for Bounded Linear Operators*; [Cui & Chen 2018](https://doi.org/10.3906/mat-1706-79), *Quasinilpotents in rings and their applications*; [Connell 1963](https://doi.org/10.4153/cjm-1963-067-0), *On the Group Ring*


### Polynomial Units, Radical Collapse, and Quasi-Nilpotent Elements over `2`-Primal Rings

`PaperLib.RingTheory.Jacobson.Quasinilpotent.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/Quasinilpotent/Polynomial.lean) · 28 public theorems · 2 definitions · 688 lines

We develop the structure of nilpotent elements, units, the Jacobson radical `Ring.jacobson`, the Baer–McCoy prime radical `Ring.primeRadical`, and quasi-nilpotent elements `PaperLib.Ring.IsQuasinilpotent` in univariate polynomial rings `R[X]` over reduced and `2`-primal associative unital rings:

1. **Polynomials over reduced semirings (`IsReduced D`)**:
- `PaperLib.Polynomial.isUnit_iff_of_isReduced`: every unit of `D[X]` is a constant polynomial whose constant term is a unit of `D` (`IsUnit f ↔ IsUnit (f.coeff 0) ∧ ∀ i ≥ 1, f.coeff i = 0`) (reusing `PaperLib.Polynomial.isReduced_of_isReduced` from `PaperLib.RingTheory.Noncommutative.SkewSquareZero`).
2. **Contraction and extension of two-sided prime ideals**:
- `PaperLib.Polynomial.isTwoSidedPrime_comap_C`: the contraction `P.comap Polynomial.C` of any two-sided prime ideal `P` of `R[X]` is two-sided prime in `R`.
- `PaperLib.Polynomial.isTwoSidedPrime_ker_mapRingHom`: the extension `RingHom.ker (Polynomial.mapRingHom (Ideal.Quotient.mk Q))` of any two-sided prime ideal `Q` of `R` is two-sided prime in `R[X]`.
3. **Prime radical, nilpotents, and `2`-primal permanence on `R[X]`**:
- `PaperLib.Polynomial.mem_primeRadical_iff_forall_coeff` and `PaperLib.Polynomial.primeRadical_eq_ker_mapRingHom`: over any ring `R`, `Ring.primeRadical R[X]` consists of the polynomials all of whose coefficients lie in `Ring.primeRadical R`.
- `PaperLib.Polynomial.isNilpotent_iff_forall_coeff_of_isTwoPrimal`, `PaperLib.Polynomial.isTwoPrimal_of_isTwoPrimal`, and `PaperLib.Polynomial.isTwoPrimal_iff`: when `R` is `2`-primal, a polynomial in `R[X]` is nilpotent iff every coefficient is nilpotent, and `R[X]` is `2`-primal.
4. **Chen's Unit Theorem and Radical / Quasi-Nilpotent Collapse**:
- `PaperLib.Polynomial.isUnit_iff_of_isTwoPrimal` and `PaperLib.Polynomial.isUnit_iff_isNilpotent_of_isTwoPrimal`: over a `2`-primal ring `R`, `u : R[X]` is a unit iff `u.coeff 0` is a unit in `R` and `u.coeff i ∈ Ring.primeRadical R` (equivalently `IsNilpotent (u.coeff i)`) for all `i ≥ 1`.
- `PaperLib.Polynomial.radical_collapse_tfae_of_isTwoPrimal`, `PaperLib.Polynomial.mem_jacobson_iff_of_isTwoPrimal`, `PaperLib.Polynomial.isQuasinilpotent_iff_of_isTwoPrimal`, and `PaperLib.Polynomial.jacobson_eq_primeRadical_of_isTwoPrimal`: over a `2`-primal ring `R`, `Ring.jacobson R[X]`, `PaperLib.Ring.IsQuasinilpotent`, `IsNilpotent`, `Ring.primeRadical R[X]`, and coefficientwise membership in `Ring.primeRadical R` all coincide.
5. **Concrete nontrivial positive and sharpness witnesses**:
- Positive witnesses on the noncommutative `2`-primal upper-triangular matrix algebra `Matrix.blockTriangularSubalgebra ℚ ℚ (id : Fin 2 → Fin 2)`.
- Sharpness witnesses on the non-`2`-primal full matrix ring `Matrix (Fin 2) (Fin 2) ℚ`, separating coefficientwise nilpotence from polynomial nilpotence, showing unit coefficients outside `Ring.primeRadical`, and separating `PaperLib.Ring.IsQuasinilpotent` from `Ring.jacobson` and `Ring.primeRadical` on `(Matrix (Fin 2) (Fin 2) ℚ)[X]`.

**Main results**

- `PaperLib.Polynomial.isUnit_iff_of_isReduced`.
- `PaperLib.Polynomial.isTwoSidedPrime_comap_C`, `PaperLib.Polynomial.isTwoSidedPrime_ker_mapRingHom`.
- `PaperLib.Polynomial.mem_primeRadical_iff_forall_coeff`, `PaperLib.Polynomial.primeRadical_eq_ker_mapRingHom`, `PaperLib.Polynomial.isNilpotent_iff_forall_coeff_of_isTwoPrimal`, `PaperLib.Polynomial.isTwoPrimal_of_isTwoPrimal`, `PaperLib.Polynomial.isTwoPrimal_iff`.
- `PaperLib.Polynomial.isUnit_iff_of_isTwoPrimal`, `PaperLib.Polynomial.isUnit_iff_isNilpotent_of_isTwoPrimal`.
- `PaperLib.Polynomial.radical_collapse_tfae_of_isTwoPrimal`, `PaperLib.Polynomial.mem_jacobson_iff_of_isTwoPrimal`, `PaperLib.Polynomial.mem_jacobson_iff_isNilpotent_of_isTwoPrimal`, `PaperLib.Polynomial.isQuasinilpotent_iff_of_isTwoPrimal`, `PaperLib.Polynomial.isQuasinilpotent_iff_mem_jacobson_of_isTwoPrimal`, `PaperLib.Polynomial.isQuasinilpotent_iff_isNilpotent_of_isTwoPrimal`, `PaperLib.Polynomial.isQuasinilpotent_iff_mem_primeRadical_of_isTwoPrimal`, `PaperLib.Polynomial.jacobson_eq_primeRadical_of_isTwoPrimal`, `PaperLib.Polynomial.jacobson_eq_ker_mapRingHom_of_isTwoPrimal`.
- `PaperLib.Matrix.isTwoPrimal_polynomial_upperTri_rat`, `PaperLib.Matrix.isUnit_one_add_E01_mul_X_upperTri_rat`, `PaperLib.Matrix.not_isUnit_one_add_E00_mul_X_upperTri_rat`, `PaperLib.Matrix.C_E01_mem_jacobson_and_isQuasinilpotent_upperTri_rat`, `PaperLib.Matrix.not_isQuasinilpotent_X_upperTri_rat`, `PaperLib.Matrix.E01_notMem_primeRadical_rat`, `PaperLib.Matrix.C_E01_add_C_E10_mul_X_not_isNilpotent_rat`, `PaperLib.Matrix.isUnit_one_add_C_E01_mul_X_notMem_primeRadical_rat`, `PaperLib.Matrix.C_E01_isQuasinilpotent_notMem_jacobson_rat`.

**Literature-linked results**

- *theorem, exact match* — Characterization of 2-primal polynomial rings R[X], coefficientwise nilpotence, and units in R[X] over 2-primal rings (3 declarations; Marks 2001)
- *theorem, close match* — Collapse of quasinilpotents, Jacobson radical, nilpotents, and prime radical in R[X] over 2-primal rings, and non-2-primal matrix counterexamples (4 declarations; Marks 2003)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Marks 2001](https://doi.org/10.1081/agb-100002173), *On 2-primal Ore extensions*; [Marks 2003](https://doi.org/10.1016/s0021-8693(03)00301-6), *A taxonomy of 2-primal rings*


### Unit, Regularity, and Zero-Divisor Reflection Modulo the Jacobson Radical

`PaperLib.RingTheory.Jacobson.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/Quotient.lean) · 35 public theorems · 0 definitions · 450 lines

Over an arbitrary (not necessarily commutative) ring `R`, `Ring.jacobson R` denotes the Jacobson radical. Building on the elementwise characterization and local quotient map `TauCeti.Ring.isLocalHom_mk_jacobson` from `TauCeti.RingTheory.Jacobson.Basic`, this module establishes three families of quotient-reflection results:

- **Coset sum non-invertibility**: over any ring `R` and two-sided ideal `I`, if `2 + I` is not a unit in `R ⧸ I` and `x - y ∈ I`, then `x + y` is not a unit in `R` (`Ideal.not_isUnit_add_of_sub_mem_of_not_isUnit_two`).
- **Local homomorphisms, unit reflection, and nontriviality**: a ring homomorphism `g : R →+* S` that reflects units (`IsLocalHom g`) has kernel contained in `Ring.jacobson R`, and for surjective homomorphisms this condition is both necessary and sufficient (`Ring.isLocalHom_iff_ker_le_jacobson`). In particular, for any two-sided ideal `I ≤ Ring.jacobson R`, the quotient map `Ideal.Quotient.mk I : R →+* R ⧸ I` is a local homomorphism and reflects and preserves units and coset sums/products of units, while for any left ideal `I ≤ Ring.jacobson R` the quotient `R ⧸ I` reflects and preserves both `Nontrivial` and `Subsingleton`.
- **Regularity and zero-divisor reflection in left Artinian and finite rings**: when `R` is left Artinian (`[IsArtinianRing R]`) or finite (`[Finite R]`), `R ⧸ I` inherits the same finiteness condition, so units coincide with regular elements (`IsRegular`) and two-sided non-zero-divisors (`nonZeroDivisors`). Consequently, `Ideal.Quotient.mk I` reflects and preserves regularity, membership in `nonZeroDivisors`, and zero-divisor status (`∉ nonZeroDivisors`), and concrete witnesses over `ZMod 4` and `ZMod 6` confirm both non-vacuity and sharpness of the hypothesis `I ≤ Ring.jacobson R`.

**Main declarations**

- `Ideal.not_isUnit_add_of_sub_mem_of_not_isUnit_two`: coset-sum non-invertibility when the residue class of `2` modulo a two-sided ideal `I` is not a unit.
- `Ring.ker_le_jacobson_of_isLocalHom`, `Ring.isLocalHom_of_surjective_of_ker_le_jacobson`, `Ring.isLocalHom_iff_ker_le_jacobson`, `Ring.isLocalHom_quotient_mk_of_le_jacobson`: noncommutative characterization of surjective local ring homomorphisms via `Ring.jacobson`.
- `Ring.isUnit_quotient_mk_iff_of_le_jacobson`, `Ring.isUnit_quotient_jacobson_iff`, `Ring.isUnit_add_iff_quotient_mk_of_le_jacobson`, `Ring.isUnit_mul_iff_quotient_mk_of_le_jacobson`, `Ring.isUnit_add_iff_quotient_jacobson_of_sub_mem`, `Ring.isUnit_mul_iff_quotient_jacobson_of_sub_mem`: unit reflection and coset-congruence invariance of unit sums and products modulo two-sided ideals in `Ring.jacobson`.
- `Ring.nontrivial_quotient_of_le_jacobson`, `Ring.subsingleton_of_quotient_of_le_jacobson`, `Ring.nontrivial_quotient_iff_of_le_jacobson`, `Ring.subsingleton_quotient_iff_of_le_jacobson`: nontriviality and subsingleton reflection across quotients by left ideals in `Ring.jacobson`.
- `Ring.isRegular_quotient_mk_iff_of_le_jacobson`, `Ring.isRegular_quotient_jacobson_iff`, `Ring.mem_nonZeroDivisors_quotient_mk_iff_of_le_jacobson`, `Ring.mem_nonZeroDivisors_quotient_jacobson_iff`, `Ring.notMem_nonZeroDivisors_quotient_mk_iff_of_le_jacobson`, `Ring.notMem_nonZeroDivisors_quotient_jacobson_iff`, `Ring.mem_nonZeroDivisors_mul_iff_quotient_jacobson_of_sub_mem`, `Ring.notMem_nonZeroDivisors_mul_iff_quotient_jacobson_of_sub_mem`: regularity, non-zero-divisor, and zero-divisor reflection over left Artinian rings.
- `Ring.mem_nonZeroDivisors_quotient_mk_iff_of_le_jacobson_of_finite`, `Ring.notMem_nonZeroDivisors_quotient_mk_iff_of_le_jacobson_of_finite`, `Ring.mem_nonZeroDivisors_quotient_jacobson_iff_of_finite`, `Ring.notMem_nonZeroDivisors_quotient_jacobson_iff_of_finite`, `Ring.mem_nonZeroDivisors_mul_iff_quotient_jacobson_of_sub_mem_of_finite`, `Ring.notMem_nonZeroDivisors_mul_iff_quotient_jacobson_of_sub_mem_of_finite`: specializations to finite (not necessarily commutative) rings.
- `Ring.jacobson_zmod_four`, `Ring.two_mem_jacobson_zmod_four`, `Ring.mem_nonZeroDivisors_zmod_four_jacobson_witness`, `Ring.jacobson_zmod_six`, `Ring.not_span_two_le_jacobson_zmod_six`, `Ring.isUnit_quotient_span_two_three_zmod_six`: concrete Jacobson radical computations and non-vacuity/sharpness witnesses over `ZMod 4` and `ZMod 6`.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Semiregular Rings, Quasi-Duo Rings, and Nilpotent-Kernel Retracts

`PaperLib.RingTheory.Jacobson.Semiregular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/Semiregular.lean) · 64 public theorems · 12 definitions · 1,027 lines

Nicholson's semiregular rings (`Ring.IsSemiregularRing`), left/right/two-sided quasi-duo semirings (`Ring.IsLeftQuasiDuo`, `Ring.IsRightQuasiDuo`, `Ring.IsQuasiDuo`), hierarchy bridges, central idempotent decompositions and nilpotent-power sandwich cancellation, quasi-duo primality and comaximal span descent, nilpotent-kernel split retracts, and concrete `[Nontrivial]` witnesses.

**Main declarations**

- `Ring.IsSemiregularRing`, `Ring.IsLeftQuasiDuo`, `Ring.IsRightQuasiDuo`, `Ring.IsQuasiDuo`.
- `Ring.IsVonNeumannRegular.instIsSemiregularRing`, `TauCeti.IsSemiperfectRing.instIsSemiregularRing`, `IsSemiprimaryRing.isSemiregularRing`, `Ring.IsVonNeumannRegular.instIsExchangeRing`, `Ring.IsSemiregularRing.instIsExchangeRing`, `RingEquiv.quotientJacobsonRingEquiv`, `Ring.IsSemiregularRing.exists_central_idempotent_decomp`, `Ring.IsSemiregularRing.mul_mem_jacobson_pow_eq_zero_of_sandwich_left`, `Ring.IsSemiregularRing.mul_mem_jacobson_pow_eq_zero_of_sandwich_right`.
- `Ring.IsSemiregularRing.instIsQuasiDuo`, `Ideal.Quotient.divisionRingOfIsLeftQuasiDuo`, `Ideal.mul_mem_iff_of_isMaximal_of_isLeftQuasiDuo`, `Ideal.isTwoSidedPrime_of_isMaximal_of_isLeftQuasiDuo`, `Submodule.opIdeal`, `Submodule.opIdealOrderIso`, `Submodule.toIdealOfIsRightQuasiDuo`, `Submodule.divisionRingQuotientOfIsRightQuasiDuo`, `Ideal.iSup_span_singleton_eq_top_of_twoSided_eq_top`, `Submodule.iSup_span_singleton_right_eq_top_of_twoSided_eq_top`.
- `RingHom.ker_le_jacobson_of_isNilpotent_ker`, `RingHom.comap_jacobson_of_retract_of_isNilpotent_ker`, `RingHom.quotientJacobsonRingEquivOfRetract`, `RingHom.isSemiregularRing_iff_of_retract_of_isNilpotent_ker`, `RingHom.isSemiperfectRing_iff_of_retract_of_isNilpotent_ker`, `RingHom.isNilpotent_jacobson_iff_of_retract_of_isNilpotent_ker`, `RingHom.isSemiprimaryRing_iff_of_retract_of_isNilpotent_ker`, `RingHom.isIdempotentCentral_iff_of_retract_of_isNilpotent_ker`.

**Sources**: [Nicholson 1976](https://doi.org/10.4153/cjm-1976-109-2), *Semiregular Modules and Rings*; [Zhou 2000](https://doi.org/10.1007/s10011-000-0305-9), *Generalizations of Perfect, Semiperfect, and Semiregular Rings*; [Yu 1995](https://doi.org/10.1017/s0017089500030342), *On quasi-duo rings*; [Lam & Dugas 2004](https://doi.org/10.1016/j.jpaa.2004.08.011), *Quasi-duo rings and stable range descent*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*


### Radical of the Jacobson Radical and Upper-Triangular Criterion

`PaperLib.RingTheory.Jacobson.SqrtJacobson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobson/SqrtJacobson.lean) · 27 public theorems · 1 definitions · 313 lines

This module develops the ring-theoretic calculus of the radical of the Jacobson radical (`Ring.sqrtJacobson`) over arbitrary (possibly noncommutative) unital rings, its inclusion into algebraically quasinilpotent elements (`PaperLib.Ring.quasinilpotentSet`), and the upper-triangular `Ring.sqrtJacobson` diagonal criterion, proved under standard Lean axioms.

**Main declarations**

- `Ring.sqrtJacobson`, `Ring.sqrtJacobson_def`, `Ring.mem_sqrtJacobson_iff`, `Ring.mem_sqrtJacobson_iff_isNilpotent_mk`: radical of the Jacobson radical and quotient-nilpotence equivalence modulo `Ring.jacobson`.
- `Ring.zero_mem_sqrtJacobson`, `Ring.not_one_mem_sqrtJacobson`, `IsNilpotent.mem_sqrtJacobson`, `Ring.mem_sqrtJacobson_of_mem_jacobson`, `Ring.neg_mem_sqrtJacobson_iff`, `IsIdempotentElem.eq_zero_of_mem_sqrtJacobson`, `Commute.mul_mem_sqrtJacobson_left`, `Commute.mul_mem_sqrtJacobson_right`, `Commute.add_mem_sqrtJacobson`, `Commute.sub_mem_sqrtJacobson`, `Ring.isUnit_one_add_of_mem_sqrtJacobson`, `Ring.isUnit_one_sub_of_mem_sqrtJacobson`, `Commute.isUnit_add_of_mem_sqrtJacobson`, `Ring.mem_sqrtJacobson_mul_unit_iff`, `Ring.mem_sqrtJacobson_pow_iff`, `Ring.mem_sqrtJacobson_add_of_mem_jacobson`, `Ring.mem_sqrtJacobson_sub_of_mem_jacobson`, `Ring.sqrtJacobson_subset_quasinilpotentSet`, `Ring.mem_sqrtJacobson_op_iff`, `RingEquiv.mem_sqrtJacobson_iff`, `IsIdempotentElem.mem_sqrtJacobson_corner_iff`, `IsLocalRing.sqrtJacobson_eq_jacobson`, `Ring.sqrtJacobson_eq_nilpotents_of_forall_isNilpotent_jacobson`: algebraic closure, radical perturbation, opposite/isomorphism/corner/local bridges, and quasinilpotence inclusion.
- `Matrix.mem_sqrtJacobson_upperTriangularSubring_iff`: upper-triangular `Ring.sqrtJacobson` diagonal criterion.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; Jacobson 1974, *Basic algebra. I*; Jacobson 1989, *Basic algebra. II*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*


