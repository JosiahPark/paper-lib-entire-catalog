# Unimodular Row

Area `PaperLib.RingTheory.UnimodularRow` of DeepMind's PaperLib: 10 modules, 386 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbsoluteStableRange` | 15 | Absolute Stable Rank |
| `AlmostStableRange` | 28 | Almost Stable Range One, Stable Range $1.5$, and Quotient Generating Solutions |
| `AlmostStableRangeExt` | 14 | Almost Stable Range One and Quotients of Bézout Domains |
| `BassStableRange` | 43 | Bass Stable Range, Kaplansky Hermite Rings, and Transitive Elementary Actions |
| `KrullStableRank` | 51 | Bass Stable Rank, Surjective Lifting, $\mathrm{GE}_2$-Rings, and Bass's Krull Dimension Bound |
| `MonomialSubalgebra` | 30 | Monic Polynomial Height, Semilocal Module-Finite Extensions, and Monomial-Power Subalgebras |
| `RowCompletion` | 47 | Completable Unimodular Rows, Syzygy Bases, Hermite Rings, and the Sphere Obstruction |
| `SemisimpleStableRange` | 19 | Bass Stable Range One for Noncommutative Semisimple, Semilocal, and Artinian Rings |
| `SwanTowberSuslin` | 53 | Swan–Towber Completion of Squared-Entry Rows and Suslin Matrices |
| `TransvectionOrbit` | 86 | Elementary Row Orbits, Unit/Zero Reduction, and Mennicke `3 × 3` Cancellation |

### Absolute Stable Rank

`PaperLib.RingTheory.UnimodularRow.AbsoluteStableRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UnimodularRow/AbsoluteStableRange.lean) · 15 public theorems · 1 definitions · 552 lines

For a commutative ring $R$ and an integer $d \ge 0$, Estes and Ohm's **absolute stable rank** condition $\mathrm{ASR}_d$ (`Ring.HasASR d R`) strengthens Bass's stable range condition $\mathrm{sr}(R) \le d - 1$ by dropping unimodularity: for every tuple $(b_0, \dots, b_{d-1}) \in R^d$, there exist scalars $c_0, \dots, c_{d-2} \in R$ such that every maximal ideal of $R$ containing $b_0 + c_0 b_{d-1}, \dots, b_{d-2} + c_{d-2} b_{d-1}$ already contains $b_0, \dots, b_{d-1}$ (with $\mathrm{ASR}_0$ corresponding to `Subsingleton R`). All results in this module hold unconditionally under standard Lean axioms.

**Main declarations**

- `Ring.HasASR`, `Ring.hasASR_zero_iff`, `Ring.hasASR_succ_iff`, `Ring.hasASR_succ_iff_span`, `Ring.HasASR.exists_span_eq_top_of_span_eq_top`, `Ring.HasASR.hasStableRange`, `Ring.HasASR.of_surjective`, `Ring.HasASR.quotient`, `Ring.HasASR.mono`, `Ring.hasASR_congr`.
- `Ring.hasASR_of_noetherianSpace_maximalSpectrum`, `Ring.hasASR_of_isNoetherianRing`, `Ring.hasASR_quotient_of_noetherianSpace_maximalSpectrum`.
- `Ring.hasASR_two_field`, `Ring.hasASR_three_int`, `Ring.not_hasASR_two_int`.

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre’s Problem on Projective Modules*; [Chen 2011](https://doi.org/10.1142/8006), *Rings Related to Stable Range Conditions*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Estes & Ohm 1967](https://doi.org/10.1016/0021-8693(67)90075-0), *Stable range in commutative rings*; [Bass 1964](https://doi.org/10.1007/bf02684689), *K-theory and stable algebra*; [Vaserstein 1971](https://doi.org/10.1007/bf01076414), *Stable rank of rings and dimensionality of topological spaces*


### Almost Stable Range One, Stable Range $1.5$, and Quotient Generating Solutions

`PaperLib.RingTheory.UnimodularRow.AlmostStableRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UnimodularRow/AlmostStableRange.lean) · 28 public theorems · 4 definitions · 965 lines

Over a commutative ring $R$, Bass stable range $1.5$ — equivalently McGovern's **almost stable range $1$** (`Ring.HasStableRangeOneHalf R`) — requires that whenever $a, b, c \in R$ with $c \ne 0$ generate the unit ideal, there exists $r \in R$ such that $a + b r$ and $c$ generate the unit ideal. Equivalently, every proper nontrivial cyclic quotient $R / c R$ ($c \ne 0$), and every quotient $R / I$ by a nonzero ideal $I \ne 0$, has Bass stable range one.

**Main declarations**

- `Ring.HasStableRangeOneHalf`, `Ring.hasStableRangeOneHalf_iff`, `Ring.HasStableRangeOneHalf.of_hasStableRangeOne`, `Ring.HasStableRangeOneHalf.of_subsingleton`, `Ring.HasStableRangeOneHalf.hasStableRangeOne_quotient_span`, `Ring.HasStableRangeOneHalf.hasStableRangeOne_quotient_of_ne_bot`, `Ring.hasStableRangeOneHalf_iff_forall_quotient_span`, `Ring.hasStableRangeOneHalf_iff_forall_quotient_ne_bot`, `Ring.HasStableRangeOneHalf.hasStableRange_two`, `Ring.HasStableRangeOneHalf.of_surjective`, `Ring.HasStableRangeOneHalf.of_ringEquiv`, `Ring.hasStableRangeOneHalf_congr`, `Ring.HasStableRangeOneHalf.of_isPrincipalIdealRing_isDomain`, `Ring.hasStableRangeOneHalf_int`, `Ring.hasStableRangeOneHalf_and_not_one_int`, `Ring.hasStableRangeOneHalf_polynomial_field`.
- `Ring.intAddXRatPoly`, `Ring.mem_intAddXRatPoly_iff`, `Ring.intAddXRatPolyConstZero`, `Ring.intAddXRatPolyConstZero_apply`, `Ring.X_mem_intAddXRatPoly`, `Ring.isBezout_intAddXRatPoly`, `Ring.not_hasStableRangeOneHalf_intAddXRatPoly`, `Ring.intAddXRatPoly_bezout_sr2_not_sr15`.
- `Ring.IsGeneratingSolution`, `Ring.isGeneratingSolution_iff`, `Ring.IsGeneratingSolution.eq`, `Ring.IsGeneratingSolution.dvd`, `Ring.exists_mul_eq_and_mk_eq_ideal_span`, `Ring.associated_quotient_iff_ideal_span_eq`, `Ring.exists_ideal_span_eq_and_isUnit_quotient_mul`, `Ring.associated_of_dvd_of_dvd_quotient_span`, `Ring.exists_annihilator_quotient_span_eq`, `Ring.exists_isGeneratingSolution_quotient_span`, `Ring.associated_of_isGeneratingSolution_quotient_span`.

**Sources**: [Chen 2011](https://doi.org/10.1142/8006), *Rings Related to Stable Range Conditions*; [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre’s Problem on Projective Modules*; [McGovern 2008](https://doi.org/10.1016/j.jpaa.2007.05.026), *Bézout rings with almost stable range 1*; [Bass 1964](https://doi.org/10.1007/bf02684689), *K-theory and stable algebra*


### Almost Stable Range One and Quotients of Bézout Domains

`PaperLib.RingTheory.UnimodularRow.AlmostStableRangeExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UnimodularRow/AlmostStableRangeExt.lean) · 14 public theorems · 1 definitions · 423 lines

A commutative ring $R$ has **almost stable range one** (`Ring.HasAlmostStableRangeOne R`, also known in the literature as stable range $1.5$ or almost Bass stable range one) if whenever $a, b, c \in R$ satisfy $c \neq 0$ and $(a, b, c) = R$, there exists $r \in R$ such that $a + b r$ is coprime to $c$. Equivalently, every proper quotient $R / (c)$ by a nonzero principal ideal has Bass stable range one (`Ring.HasStableRangeOne`).

**Main declarations**

- **Quotient unit and divisibility lemmas**: `Ideal.Quotient.isUnit_mk_span_singleton_iff`, `Ideal.Quotient.exists_dvd_of_dvd_mk`.
- **Almost stable range one (`Ring.HasAlmostStableRangeOne`)**: `Ring.HasAlmostStableRangeOne`, `Ring.hasAlmostStableRangeOne_iff`, `Ring.HasAlmostStableRangeOne.quotient_span`, `Ring.hasAlmostStableRangeOne_iff_forall_hasStableRangeOne_quotient`, `Ring.HasAlmostStableRangeOne.of_hasStableRangeOne`, `Ring.HasAlmostStableRangeOne.of_surjective`, `Ring.hasAlmostStableRangeOne_congr`, `Ring.HasAlmostStableRangeOne.hasStableRange_two`.
- **Principal ideal domains, witnesses, and stable-range-one association**: `Ring.HasAlmostStableRangeOne.of_isPrincipalIdealRing_isDomain`, `Ring.hasAlmostStableRangeOne_int`, `Ring.not_hasAlmostStableRangeOne_int_poly`, `Ring.HasStableRangeOne.associated_of_dvd_of_dvd`, `Ring.HasStableRangeOne.associated_iff_dvd_and_dvd`.
- **Unit-GCD factorization and annihilators in quotients of Bézout domains**: `IsBezout.exists_isUnit_quotient_gcd_mul`, `IsBezout.annihilator_mk_span_singleton_of_span_eq`, `IsBezout.annihilator_mk_span_singleton`.

**Sources**: [Chen 2011](https://doi.org/10.1142/8006), *Rings Related to Stable Range Conditions*; [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre’s Problem on Projective Modules*; [McGovern 2008](https://doi.org/10.1016/j.jpaa.2007.05.026), *Bézout rings with almost stable range 1*; [Anderson & Zafrullah 1991](https://doi.org/10.1016/0021-8693(91)90309-v), *Almost Bézout domains*


### Bass Stable Range, Kaplansky Hermite Rings, and Transitive Elementary Actions

`PaperLib.RingTheory.UnimodularRow.BassStableRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UnimodularRow/BassStableRange.lean) · 43 public theorems · 3 definitions · 905 lines

For an associative semiring or ring $R$ and an integer $d \ge 0$, Bass's stable range condition $\mathrm{sr}(R) \le d$ (`Ring.HasStableRange d R`) requires that whenever $\sum_{k=0}^{d-1} x_k a_k + z b = 1$ in $R$, there exist scalars $y_0, \dots, y_{d-1} \in R$ and $u_0, \dots, u_{d-1} \in R$ such that $\sum_{k=0}^{d-1} u_k (a_k + y_k b) = 1$. Over a commutative ring $R$ (or over any ring whose opposite ring $R^{\mathrm{op}}$ has stable range at most $d$ with $d \ge 1$), this condition governs elementary row reduction of unimodular rows of length $m \ge d + 1$ into the standard basis orbit and forces every commutative ring of stable range at most $2$ to be an Hermite ring.

**Main declarations**

- `Matrix.ElementaryRowEquiv.isCompletableRowAt_iff`, `Matrix.ElementaryRowEquiv.isCompletableRow_iff`, `Matrix.IsCompletableRowAt.of_elementaryRowEquiv_single`, `Matrix.IsCompletableRow.of_elementaryRowEquiv_single`.
- `Ring.elementaryRowEquiv_snoc_zero_sphereTwoRow`, `Ring.isCompletableRow_snoc_zero_sphereTwoRow`, `Ring.sphereTwoSqFirstRow`, `Ring.exists_sl3_sphereTwoSqFirstRow`, `Ring.isCompletableRow_sphereTwoSqFirstRow`, `Ring.nonempty_ker_sphereTwoSqFirstRow_equiv`.
- `Ring.HasStableRange`, `Ring.hasStableRange_iff`, `Ring.hasStableRange_zero_iff`, `Ring.IsKaplanskyHermiteRing`, `Ring.isKaplanskyHermiteRing_iff`.
- `Ring.hasStableRange_iff_normalized`, `Ring.HasStableRange.isDedekindFiniteMonoid_of_one`, `Ring.hasStableRange_one_iff_of_isDedekindFiniteMonoid`, `Ring.hasStableRange_one_iff`, `Ring.HasStableRange.of_hasStableRangeOne`, `Ring.HasStableRange.exists_unimodular_add_mul_of_le`, `Ring.HasStableRange.mono`, `Ring.HasStableRange.of_surjective`, `Ring.HasStableRange.of_ringEquiv`, `Ring.hasStableRange_congr`, `Ring.hasStableRange_prod_iff`, `Ring.instHasStableRangeProd`, `Ring.hasStableRange_pi_iff`, `Ring.instHasStableRangePi`, `Ring.hasStableRange_quotient_jacobson_iff`, `Ring.hasStableRange_mulOpposite_of_commSemiring`.
- `Ring.IsKaplanskyHermiteRing.of_isBezout_isDomain`, `Ring.IsKaplanskyHermiteRing.isBezout`, `Ring.IsKaplanskyHermiteRing.hasStableRange_two`, `Ring.hasStableRange_two_of_isBezout_isDomain`, `Ring.hasStableRange_two_of_isPrincipalIdealRing_isDomain`, `Ring.hasStableRange_two_int`, `Ring.hasStableRange_two_and_not_one_int`.
- `Matrix.elementaryRowEquiv_single_of_hasStableRange_mulOpposite`, `Matrix.elementaryRowEquiv_of_hasStableRange_mulOpposite`, `Matrix.elementaryRowEquiv_single_of_hasStableRange`, `Matrix.elementaryRowEquiv_of_hasStableRange`, `Ring.not_elementaryRowEquiv_sphereTwoRow`, `Ring.not_hasStableRange_two_sphereTwoCoordRing`, `Ring.not_isKaplanskyHermiteRing_sphereTwoCoordRing`.
- `Ring.IsHermiteRing.of_hasStableRange_two`, `Ring.IsHermiteRing.of_isKaplanskyHermiteRing`, `Ring.isHermiteRing_of_isBezout_isDomain`, `Ring.isHermiteRing_of_isPrincipalIdealRing_isDomain`, `Ring.isHermiteRing_int`.

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre’s Problem on Projective Modules*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Chen 2011](https://doi.org/10.1142/8006), *Rings Related to Stable Range Conditions*; [Bass 1964](https://doi.org/10.1007/bf02684689), *K-theory and stable algebra*; [Vaserstein 1971](https://doi.org/10.1007/bf01076414), *Stable rank of rings and dimensionality of topological spaces*


### Bass Stable Rank, Surjective Lifting, $\mathrm{GE}_2$-Rings, and Bass's Krull Dimension Bound

`PaperLib.RingTheory.UnimodularRow.KrullStableRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UnimodularRow/KrullStableRank.lean) · 51 public theorems · 5 definitions · 1,397 lines

Building on `Ring.HasStableRange d R` (`PaperLib.RingTheory.UnimodularRow.BassStableRange`) and the $\mathbb{N}_\infty$-valued invariant `Ring.bassStableRank R` (`PaperLib.Analysis.BanachAlgebra.StableRank`), this module establishes quotient and surjective-lifting characterizations on unimodular rows and special linear groups, develops Cohn's class `Ring.IsGE2Ring` of commutative $\mathrm{GE}_2$-rings together with McGovern's proper-quotient theorem for stable rank at most $2$, and proves Bass's Krull Dimension Stable Range Theorem for commutative Noetherian rings:

1. **Stable unimodular rows (`namespace Module` and `namespace Ring`)**: `Module.IsStableUnimodularRow R r` and `Ring.hasStableRange_iff_forall_isStableUnimodularRow`.
2. **Order, infimum, quotient, and Jacobson laws for `Ring.bassStableRank` (`namespace Ring`)**: `Ring.bassStableRank_le_natCast_iff`, `Ring.bassStableRank_eq_zero_iff`, `Ring.one_le_bassStableRank_of_nontrivial`, `Ring.bassStableRank_eq_one_iff_hasStableRange`, `Ring.bassStableRank_eq_natCast_iff_of_pos`, `Ring.bassStableRank_eq_sInf_range_natCast`, `Ring.bassStableRank_eq_sInf_pos`, quotient monotonicity (`Ring.bassStableRank_of_surjective`, `Ring.bassStableRank_quotient_le`), and Jacobson-radical invariance (`Ring.bassStableRank_quotient_eq_of_le_jacobson`, `Ring.bassStableRank_quotient_jacobson`).
3. **Unimodular row and $\mathrm{SL}_n$ surjective lifting characterizations**: `Ring.UnimodularRow`, `Ring.UnimodularRow.map`, `Ring.bassStableRank_le_iff_forall_surjective_unimodularRowMap`, `Ring.bassStableRank_le_one_iff_forall_surjective_unitsMap`, `Matrix.SpecialLinearGroup.isStableUnimodularRow_three_iff_forall_lift`, `Matrix.SpecialLinearGroup.map_surjective_of_hasStableRange_two`, and `Ring.bassStableRank_le_two_tfae`.
4. **$\mathrm{GE}_2$-rings and McGovern's theorem (`namespace Ring`)**: `Ring.IsGE2Ring`, `Ring.isGE2Ring_iff_generalElementarySubgroup_eq_top`, instances for `Ring.HasStableRange 1` and `EuclideanDomain`, surjective/quotient closure under `Ring.HasStableRange 2`, and McGovern's theorem `Ring.bassStableRank_le_two_of_proper_quotient_jacobson`.
5. **Bass's Krull Dimension Stable Range Theorem (`namespace Ring` and `namespace Polynomial`)**: `Ring.hasStableRange_succ_of_ringKrullDim_le`, `Ring.bassStableRank_le_of_ringKrullDim_le`, `Polynomial.ringKrullDim_int`, `Polynomial.hasStableRange_three_int`, and `Polynomial.bassStableRank_int_le_three` (alongside `Ring.bassStableRank_rat` and `Ring.bassStableRank_int` re-exported from `PaperLib.Analysis.BanachAlgebra.StableRank`).

**Main declarations**

- `Module.IsStableUnimodularRow`, `Module.isStableUnimodularRow_def`, `Module.isStableUnimodularRow_iff`, `Ring.hasStableRange_iff_forall_isStableUnimodularRow`.
- `Ring.bassStableRank_le_natCast_iff`, `Ring.bassStableRank_le_one_iff`, `Ring.bassStableRank_le_two_iff`, `Ring.bassStableRank_le_three_iff`, `Ring.bassStableRank_eq_zero_iff`, `Ring.one_le_bassStableRank_of_nontrivial`, `Ring.bassStableRank_eq_one_iff_hasStableRange`, `Ring.bassStableRank_eq_natCast_iff_of_pos`, `Ring.bassStableRank_eq_sInf_range_natCast`, `Ring.bassStableRank_eq_sInf_pos`, `Ring.bassStableRank_of_surjective`, `Ring.bassStableRank_quotient_le`, `Ring.bassStableRank_quotient_eq_of_le_jacobson`, `Ring.bassStableRank_quotient_jacobson`, `Ring.bassStableRank_congr`.
- `Ring.UnimodularRow`, `Ring.UnimodularRow.map`, `Ring.UnimodularRow.map_surjective_of_hasStableRange`, `Ring.hasStableRange_iff_forall_surjective_unimodularRowMap`, `Ring.hasStableRange_iff_forall_ideal_lift_isUnimodular`, `Ring.bassStableRank_le_iff_forall_surjective_unimodularRowMap`, `Ring.bassStableRank_le_iff_forall_ideal_lift_isUnimodular`, `Ring.bassStableRank_le_one_iff_forall_surjective_unitsMap`.
- `Matrix.SpecialLinearGroup.isStableUnimodularRow_three_iff_forall_lift`, `Matrix.SpecialLinearGroup.isStableUnimodularRow_three_iff_forall_lift_row`, `Matrix.SpecialLinearGroup.map_surjective_of_hasStableRange_two`, `Ring.bassStableRank_le_two_tfae`, `Ring.bassStableRank_le_two_iff_forall_surjective_sl2Map`, `Ring.bassStableRank_le_two_iff_forall_surjective_slnMap`, `Ring.hasStableRange_two_iff_forall_surjective_sl2Map`.
- `Ring.IsGE2Ring`, `Ring.isGE2Ring_iff`, `Ring.isGE2Ring_iff_generalElementarySubgroup_eq_top`, `Ring.IsGE2Ring.of_hasStableRange_one`, `Ring.IsGE2Ring.of_euclideanDomain`, `Ring.IsGE2Ring.of_surjective_of_hasStableRange_two`, `Ring.IsGE2Ring.quotient`, `Ring.isGE2Ring_rat`, `Ring.isGE2Ring_int`, `Ring.hasStableRange_two_of_forall_quotient_ne_bot_ne_top`, `Ring.bassStableRank_le_two_of_proper_quotient_jacobson`, `Ring.bassStableRank_le_two_of_proper_quotient_jacobson_eq_one`.
- `Ring.ringKrullDim_quotient_span_singleton_le_of_notMem_minimalPrimes`, `Ring.hasStableRange_succ_of_ringKrullDim_le`, `Ring.bassStableRank_le_of_ringKrullDim_le`, `Polynomial.ringKrullDim_int`, `Polynomial.hasStableRange_three_int`, `Polynomial.bassStableRank_int_le_three`.

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre’s Problem on Projective Modules*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Chen 2011](https://doi.org/10.1142/8006), *Rings Related to Stable Range Conditions*; [Bass 1964](https://doi.org/10.1007/bf02684689), *K-theory and stable algebra*; [Vaserstein 1971](https://doi.org/10.1007/bf01076414), *Stable rank of rings and dimensionality of topological spaces*; [McGovern 2008](https://doi.org/10.1016/j.jpaa.2007.05.026), *Bézout rings with almost stable range 1*


### Monic Polynomial Height, Semilocal Module-Finite Extensions, and Monomial-Power Subalgebras

`PaperLib.RingTheory.UnimodularRow.MonomialSubalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UnimodularRow/MonomialSubalgebra.lean) · 30 public theorems · 3 definitions · 528 lines

This module develops ideal height contraction along integral algebra extensions, Suslin's monic polynomial height lemma over Noetherian commutative rings, preservation of finite maximal spectrum under module-finite ring extensions and monic polynomial quotients, and the module-finite, Noetherian, integral, and semilocal-quotient structure of $R$-subalgebras $B \le R[X]$ containing a positive monomial power $X^k$ ($k > 0$).

**Main declarations**

- `Ideal.height_le_height_under_of_isIntegral_monomial_subalgebra`, `Algebra.height_le_comap_of_isIntegral`: along any integral algebra extension $R \to S$, the height of an ideal $I \le S$ is bounded above by the height of its contraction $I \cap R$.
- `Polynomial.exists_monic_of_ringKrullDim_le_of_le_height`, `Ideal.exists_monic_and_natDegree_pos`, `Polynomial.Monic.add_pow_natDegree_succ`: over a Noetherian commutative ring $R$ with $\mathrm{ringKrullDim}\,R \le d$, every ideal $J \le R[X]$ of height at least $d + 1$ contains a monic polynomial (and over a nontrivial ring $R$ a monic polynomial of positive degree, whose high powers make arbitrary polynomials monic by addition).
- `Module.Finite.finite_maximalSpectrum`, `Polynomial.Monic.finite_maximalSpectrum_quotient_span`: any module-finite algebra over a commutative ring with finite maximal spectrum has finite maximal spectrum; in particular $R[X] \⧸ \mathrm{Ideal.span}\,\{g\}$ has finite maximal spectrum for every monic polynomial $g \in R[X]$.
- `Polynomial.expandRange`, `Polynomial.subalgebraExpandRangeAlgebra`, `Polynomial.subalgebraExpandAlgebra`, `Polynomial.span_pow_image_Iio_expandRange`, `Polynomial.span_image_pow_expandRange`, `Polynomial.moduleFinite_expandRange`, `Polynomial.expandRange_le_of_X_pow_mem`, `Polynomial.span_pow_image_Iio_subalgebra_of_X_pow_mem`, `Polynomial.span_image_pow_subalgebra_of_X_pow_mem`, `Polynomial.moduleFinite_of_X_pow_mem_subalgebra`, `Polynomial.instIsNoetherianRingExpandRange`, `Polynomial.moduleFinite_expandRange_of_X_pow_mem`, `Polynomial.moduleFinite_subalgebra_of_X_pow_mem`, `Polynomial.isNoetherianRing_subalgebra_of_X_pow_mem`, `Polynomial.isIntegral_of_X_pow_mem_subalgebra`, `Polynomial.finite_maximalSpectrum_quotient_subalgebra_of_monic`, `Polynomial.X_sq_mem_expandRange_two_int`, `Polynomial.X_notMem_expandRange_two_int`: monomial-power subalgebras $R[X^k] \le B \le R[X]$, explicit monomial spanning sets, module-finiteness, Noetherianity, integrality, finiteness of the maximal spectrum of monic quotients $B \⧸ \mathrm{Ideal.span}\,\{g\}$, and concrete separation witnesses over $\mathbb{Z}$.

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre’s Problem on Projective Modules*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Suslin 1977](https://doi.org/10.1070/im1977v011n02abeh001709), *On the structure of the special linear group over polynomial rings*


### Completable Unimodular Rows, Syzygy Bases, Hermite Rings, and the Sphere Obstruction

`PaperLib.RingTheory.UnimodularRow.RowCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UnimodularRow/RowCompletion.lean) · 47 public theorems · 9 definitions · 918 lines

Given a row $v : \iota \to R$ over a commutative ring $R$ and a finite index type $\iota$, the $R$-linear functional $\varphi_v : (\iota \to R) \to R$ sending $u \mapsto u \cdot v$ is surjective precisely when $v$ is unimodular. In that case the syzygy module $\ker(\varphi_v)$ is finitely generated and stably free, and $\ker(\varphi_v)$ is free of rank $|\iota| - 1$ precisely when $v$ occurs as a row of an invertible matrix in $\mathrm{GL}_\iota(R)$.

**Main declarations**

- `Matrix.rowLinearMap`, `Matrix.isUnimodular_iff_exists_dotProduct_eq_one`, `Matrix.isUnimodular_iff_surjective_rowLinearMap`.
- `Matrix.IsCompletableRowAt`, `Matrix.IsCompletableRow`, `Ring.IsHermiteRing`, `Ring.IsHermiteRing.free_of_isStablyFree`.
- `Matrix.isCompletableRowAt_tfae`, `Matrix.isCompletableRowAt_iff_exists_vecMul_gl`, `Matrix.isCompletableRowAt_iff_isUnimodular_and_ker_equiv`, `Matrix.isCompletableRowAt_iff_exists_basis_repr`, `Matrix.IsCompletableRowAt.isUnimodular`, `Matrix.isCompletableRowAt_tfae_of_nontrivial`, `Matrix.isCompletableRowAt_iff_exists_sl`, `Matrix.isCompletableRowAt_iff_exists_vecMul_sl`, `Matrix.isCompletableRow_iff_exists_sl`.
- `Matrix.IsCompletableRowAt.map`, `Matrix.IsCompletableRowAt.reindex`, `Matrix.isCompletableRowAt_vecMul_gl_iff`, `Matrix.isCompletableRowAt_units_smul_iff`, `Matrix.isCompletableRowAt_prod_iff`, `Matrix.isCompletableRow_fin_one_of_isUnimodular`, `Matrix.exists_sl_fin_one_iff`, `Matrix.isCompletableRow_fin_one_neg_one_int`, `Matrix.not_exists_sl_fin_one_neg_one_int`, `Matrix.exists_sl_fin_two_of_isUnimodular`, `Matrix.isCompletableRow_fin_two_of_isUnimodular`, `Matrix.isCompletableRow_two_three_int`.
- `Ring.isHermiteRing_iff_forall_isCompletableRow`, `Ring.isHermiteRing_congr`, `Ring.isHermiteRing_prod_iff`, `Ring.instIsHermiteRingProd`, `Ring.IsHermiteRing.of_hasStableRangeOne`, `Ring.IsHermiteRing.of_isLocalRing`, `Ring.IsHermiteRing.of_isArtinianRing`, `Ring.isHermiteRing_rat`.
- `Ring.SphereTwoCoordRing`, `Ring.sphereTwoRow`, `Ring.sphereTwoEval`, `Ring.instNontrivialSphereTwoCoordRing`, `Ring.sum_sq_sphereTwoRow`, `Ring.isUnimodular_sphereTwoRow`, `Ring.not_isCompletableRow_sphereTwoRow`, `Ring.nontrivial_ker_sphereTwoRow`, `Ring.finite_ker_sphereTwoRow`, `Ring.isStablyFree_ker_sphereTwoRow`, `Ring.not_free_ker_sphereTwoRow`, `Ring.not_isHermiteRing_sphereTwoCoordRing`.

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre’s Problem on Projective Modules*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Bass 1964](https://doi.org/10.1007/bf02684689), *K-theory and stable algebra*; [Suslin 1977](https://doi.org/10.1070/im1977v011n02abeh001709), *On the structure of the special linear group over polynomial rings*


### Bass Stable Range One for Noncommutative Semisimple, Semilocal, and Artinian Rings

`PaperLib.RingTheory.UnimodularRow.SemisimpleStableRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UnimodularRow/SemisimpleStableRange.lean) · 19 public theorems · 0 definitions · 378 lines

This module extends Bass stable range one (`Ring.HasStableRangeOne` from `PaperLib.RingTheory.KrullSchmidt.PowerCancellation`, equivalently `Ring.HasStableRange 1` from `PaperLib.RingTheory.UnimodularRow.BassStableRange`) beyond commutative rings to arbitrary noncommutative semisimple rings, rings with semisimple Jacobson quotient (noncommutative semilocal rings), semiperfect rings, semiprimary rings, left and right Artinian rings, and finite rings.

**Main declarations**

- **Left and right ideal characterizations of Bass stable range one**: `Ring.HasStableRangeOne.exists_mem_isUnit_add_of_span_sup_eq_top`, `Ring.hasStableRangeOne_iff_forall_span_sup_eq_top`, `Ring.HasStableRangeOne.exists_op_mem_isUnit_add_of_span_sup_eq_top`, `Ring.hasStableRangeOne_iff_forall_op_span_sup_eq_top`.
- **Bass stable range one for noncommutative semisimple rings**: `Ring.exists_mem_isUnit_add_of_isSemisimpleRing`, `Ring.HasStableRangeOne.of_isSemisimpleRing`.
- **Extension to semilocal, semiperfect, semiprimary, Artinian, and finite rings**: `Ring.HasStableRangeOne.of_isSemisimpleRing_quotient_jacobson`, `Ring.HasStableRangeOne.of_isSemiperfectRing`, `Ring.HasStableRangeOne.of_isSemiprimaryRing`, `Ring.HasStableRangeOne.of_isArtinianRing_noncomm`, `Ring.HasStableRangeOne.of_isArtinianRing_mulOpposite`, `Ring.HasStableRangeOne.of_finite`, `Ring.HasStableRange.one_of_isSemisimpleRing_quotient_jacobson`, `Ring.HasStableRange.one_of_isArtinianRing_noncomm`, `Ring.HasStableRange.one_of_finite`.
- **Concrete `[Nontrivial]` noncommutative positive and negative witnesses**: `Ring.hasStableRangeOne_matrix_fin_two_rat`, `Ring.exists_mul_ne_mul_matrix_fin_two_rat`, `Ring.hasStableRangeOne_matrix_fin_two_zmod_two`, `Ring.not_hasStableRangeOne_matrix_fin_two_int`.

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre’s Problem on Projective Modules*; [Chen 2011](https://doi.org/10.1142/8006), *Rings Related to Stable Range Conditions*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Bass 1964](https://doi.org/10.1007/bf02684689), *K-theory and stable algebra*; [Vaserstein 1971](https://doi.org/10.1007/bf01076414), *Stable rank of rings and dimensionality of topological spaces*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Swan–Towber Completion of Squared-Entry Rows and Suslin Matrices

`PaperLib.RingTheory.UnimodularRow.SwanTowberSuslin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UnimodularRow/SwanTowberSuslin.lean) · 53 public theorems · 9 definitions · 803 lines

This module develops two explicit characteristic-free matrix constructions over arbitrary commutative rings governing completion of squared-entry unimodular rows and quadratic orthogonality of higher-dimensional Suslin matrices:

1. **Swan–Towber $3 \times 3$ matrix and $\mathrm{SL}_3$-completion of squared-entry rows**: For any six elements $a, b, c, x, y, z \in R$, the universal Swan–Towber matrix `Matrix.swanTowberMatrix` has zeroth row $(a^2, b, c)$ and determinant $(a x + b y + c z)^2$ (`Matrix.det_swanTowberMatrix`). Whenever $a x + b y + c z = 1$, `Matrix.swanTowberSL3` packages this matrix in $\mathrm{SL}_3(R)$, yielding unconditional $\mathrm{SL}_3(R)$-completions for $(a^2, b, c)$, $(a, b^2, c)$, $(a, b, c^2)$, and $(a^2, b^2, c^2)$ whenever $(a, b, c) \in R^3$ is unimodular (`Matrix.exists_sl3_row_zero_sq_first`, `Matrix.exists_sl3_row_zero_sq_second`, `Matrix.exists_sl3_row_zero_sq_third`, `Matrix.exists_sl3_row_zero_sq_all`), explicit rank-$2$ free syzygy isomorphisms $R^2 \simeq_R \ker(\varphi_v)$ (`Matrix.syzygyEquivOfSL3`, `Matrix.swanTowberSyzygyEquiv`, `Matrix.exists_syzygyEquiv_sq_first`), and completion of $(x^2, y, z)$ for any unit-sphere triple satisfying $x^2 + y^2 + z^2 = 1$ (`Matrix.swanTowberSL3OfSqSumEqOne`).
2. **Suslin $2^r \times 2^r$ matrices, quadratic orthogonality, and determinant formula**: Indexed cleanly by $k : \mathbb{N}$ for $r = k + 1 \ge 1$, `Matrix.suslinMatrix` constructs Suslin's recursive $2^{k + 1} \times 2^{k + 1}$ matrix $S_{k + 1}(v, w)$ attached to two rows $v, w : \mathrm{Fin}(k + 2) \to R$ via block induction along `Matrix.finTwoPowSuccEquiv`. We establish functoriality along ring homomorphisms (`Matrix.map_suslinMatrix`), the universal quadratic orthogonality identities $S_{k + 1}(v, w) S_{k + 1}(w, v)^{\mathsf{T}} = (v \cdot w) I_{2^{k + 1}}$ and $S_{k + 1}(w, v)^{\mathsf{T}} S_{k + 1}(v, w) = (v \cdot w) I_{2^{k + 1}}$ (`Matrix.suslinMatrix_mul_transpose_swap`, `Matrix.transpose_swap_mul_suslinMatrix`), the unconditional determinant formula $\det S_{k + 1}(v, w) = (v \cdot w)^{2^k}$ over every commutative ring via universal polynomial lifting (`Matrix.det_suslinMatrix`), and explicit $\mathrm{GL}_{2^{k + 1}}(R)$ and $\mathrm{SL}_{2^{k + 1}}(R)$ packaging when $v \cdot w = 1$ (`Matrix.suslinGL`, `Matrix.suslinSL`).

**Main declarations**

- `Matrix.swanTowberMatrix`, `Matrix.det_swanTowberMatrix`, `Matrix.map_swanTowberMatrix`
- `Matrix.swanTowberSL3`, `Matrix.swanTowberSL3OfSqSumEqOne`
- `Matrix.syzygyEquivOfSL3`, `Matrix.swanTowberSyzygyEquiv`
- `Matrix.exists_sl3_row_zero_sq_first`, `Matrix.exists_sl3_row_zero_sq_second`, `Matrix.exists_sl3_row_zero_sq_third`, `Matrix.exists_sl3_row_zero_sq_all`, `Matrix.exists_syzygyEquiv_sq_first`
- `Matrix.finTwoPowSuccEquiv`, `Matrix.suslinMatrix`, `Matrix.suslinMatrix_zero`, `Matrix.suslinMatrix_succ`, `Matrix.suslinMatrix_zero_zero`, `Matrix.map_suslinMatrix`
- `Matrix.suslinMatrix_mul_transpose_swap`, `Matrix.transpose_swap_mul_suslinMatrix`, `Matrix.det_suslinMatrix`
- `Matrix.suslinGL`, `Matrix.inv_suslinGL`, `Matrix.val_inv_suslinGL`, `Matrix.inv_suslinMatrix_of_dotProduct_eq_one`, `Matrix.suslinSL`, `Matrix.inv_suslinSL`

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre’s Problem on Projective Modules*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Suslin 1977](https://doi.org/10.1070/im1977v011n02abeh001709), *On the structure of the special linear group over polynomial rings*


### Elementary Row Orbits, Unit/Zero Reduction, and Mennicke `3 × 3` Cancellation

`PaperLib.RingTheory.UnimodularRow.TransvectionOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UnimodularRow/TransvectionOrbit.lean) · 86 public theorems · 11 definitions · 939 lines

For a finite index type `ι` and a (not necessarily commutative) ring `R`, the elementary subgroup `TauCeti.elementarySubgroup ι R ≤ GL ι R` generated by elementary transvections `TauCeti.transvectionUnit hij c = 1 + c E_{i, j}` (`i ≠ j`) acts on the right of row vectors `u : ι → R` via `Matrix.vecMul u (g : Matrix ι ι R)`. This module develops:

- right-unimodularity `Matrix.IsRightUnimodularRow R v` (`∃ w, v ⬝ᵥ w = 1`) over any semiring `R` and its agreement with `Module.IsUnimodular R v` over commutative semirings;
- the elementary row-orbit relation `Matrix.ElementaryRowEquiv R u v` (`Matrix.elementaryRowSetoid`) over any ring `R`, its functoriality under ring homomorphisms (`TauCeti.map_elementarySubgroup_le`, `Matrix.ElementaryRowEquiv.map`) and index equivalences (`Matrix.ElementaryRowEquiv.reindex`), and its orbit invariance for right-unimodularity, unimodularity, and `GL ι R`-row completion;
- complementary right-ideal shearing (`Matrix.elementaryRowEquiv_update_add_sum`), reduction of any row with a two-sided unit coordinate to a standard basis vector `Pi.single i 1` when `[Nontrivial ι]` (`Matrix.elementaryRowEquiv_single_of_isUnit`), reduction of any right-unimodular row with a zero coordinate (`Matrix.elementaryRowEquiv_single_of_eq_zero`), and stable elementary completion of zero-padded unimodular rows `(v₀, …, v_{n-1}, 0)` (`Matrix.elementaryRowEquiv_snoc_zero_single`);
- the Mennicke–Suslin `3 × 3` elementary product theorem (`Matrix.mennickeBlock01`, `Matrix.mennickeBlock12`, `Matrix.mennickeProductGL_eq_transvection_word`, `Matrix.mennickeProductGL_mem_elementarySubgroup`) over any commutative ring `R`, expressing the product of the `{0, 1}` and `{1, 2}` special linear blocks attached to `a * x + b * y = 1` as an explicit `10`-transvection word in `TauCeti.elementarySubgroup (Fin 3) R`.

**Main declarations**

- `Matrix.IsRightUnimodularRow`, `Matrix.isRightUnimodularRow_iff_isUnimodular`: right-unimodular row predicate over semirings and equivalence with `Module.IsUnimodular` over commutative semirings.
- `Matrix.ElementaryRowEquiv`, `Matrix.elementaryRowSetoid`: elementary row-equivalence relation and setoid under right multiplication by `TauCeti.elementarySubgroup ι R`.
- `Matrix.vecMul_transvectionUnit_same`, `Matrix.vecMul_transvectionUnit_of_ne`: coordinate formulas for right multiplication of a row by an elementary transvection.
- `TauCeti.map_elementarySubgroup_le`, `Matrix.ElementaryRowEquiv.map`, `Matrix.ElementaryRowEquiv.reindex`: functoriality of the elementary subgroup and elementary row equivalence along ring homomorphisms and coordinate bijections.
- `Matrix.ElementaryRowEquiv.isRightUnimodularRow_iff`, `Matrix.ElementaryRowEquiv.isUnimodular_iff`, `Matrix.ElementaryRowEquiv.exists_gl_row_eq_iff`, `Matrix.ElementaryRowEquiv.exists_elementary_row_eq`: elementary orbit invariance of unimodularity and row completion.
- `Matrix.elementaryRowEquiv_update_add_sum`, `Matrix.elementaryRowEquiv_single_of_isUnit`, `Matrix.elementaryRowEquiv_single_of_eq_zero`, `Matrix.elementaryRowEquiv_snoc_zero_single`: complementary right-ideal shearing and unit/zero coordinate reduction.
- `Matrix.mennickeBlock01`, `Matrix.mennickeBlock12`, `Matrix.mennickeProduct`, `Matrix.mennickeBlock01SL`, `Matrix.mennickeBlock12SL`, `Matrix.mennickeBlock01GL`, `Matrix.mennickeBlock12GL`, `Matrix.mennickeProductGL`, `Matrix.mennickeProductGL_eq_transvection_word`, `Matrix.mennickeProductGL_mem_elementarySubgroup`: Mennicke–Suslin `3 × 3` cancellation blocks and their `10`-transvection factorization in `TauCeti.elementarySubgroup (Fin 3) R`.

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre’s Problem on Projective Modules*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Bass 1964](https://doi.org/10.1007/bf02684689), *K-theory and stable algebra*; [Suslin 1977](https://doi.org/10.1070/im1977v011n02abeh001709), *On the structure of the special linear group over polynomial rings*


