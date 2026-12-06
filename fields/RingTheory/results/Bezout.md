# Bezout

Area `PaperLib.RingTheory.Bezout` of DeepMind's PaperLib: 6 modules, 190 public theorems, 21 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 37 | Localization, Divisibility Colon Ideals, and Factorization in Bézout Rings |
| `DimensionLEOne` | 21 | Olberding's Theorem: 1-Dimensional Prüfer Domains with Nonzero Jacobson Radical |
| `ElementaryDivisor` | 46 | Kaplansky Hermite Rings, Elementary-Divisor Rings, and Free Modules over Bézout Domains |
| `HermiteCRT` | 37 | Bézout Domains: GCD Theory, Kaplansky Right Hermite Reduction, and Stern's CRT |
| `MaximalSpectrum` | 28 | Jacobson Radical, Prime Avoidance, and Irreducible Separation on the Maximal Spectrum |
| `Semilocal` | 21 | Semilocal Prüfer Domains and Semilocal Bézout Rings |

### Localization, Divisibility Colon Ideals, and Factorization in Bézout Rings

`PaperLib.RingTheory.Bezout.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Bezout/Basic.lean) · 37 public theorems · 1 definitions · 643 lines

This module develops foundational properties of Bézout rings and divisibility colon ideals: preservation of the Bézout property under localization and induced valuation domain structure at prime and maximal ideals of Bézout domains; divisibility colon ideals $(a : b) = \{u \mid a \mid u b\}$ over commutative semirings; local-to-global ideal membership, divisibility across the maximal spectrum, and comaximality of opposite divisibility colon ideals under local pre-valuation or valuation hypotheses; primality of irreducibles, the implication from well-founded proper nonunit divisibility (`WfDvdMonoid`) to the ascending chain condition on principal ideals (`{I : Ideal D | I.IsPrincipal}.WellFoundedOn (· > ·)`), the implications from ACCP and `WfDvdMonoid` to principal ideal and Noetherian rings, and unique factorization in atomic Bézout domains; and concrete non-vacuity and non-principality witnesses over $\mathbb{Z}$ and $\mathbb{Z}[X]$.

**Main declarations**

- `PaperLib.IsBezout.of_isLocalization`, `PaperLib.Localization.instIsBezout`: any localization of a Bézout commutative ring is a Bézout ring.
- `PaperLib.IsBezout.valuationRing_of_isLocalization_atPrime`, `PaperLib.IsBezout.valuationRing_atPrime`, `PaperLib.IsBezout.valuationRing_atMaximalSpectrum`: localizations of a Bézout integral domain at prime and maximal ideals are valuation domains (`ValuationRing`).
- `PaperLib.Ideal.divColon`: divisibility colon ideal $(a : b) = ((a) : \{b\})$ in a commutative semiring, with `PaperLib.Ideal.divColon_def`, `PaperLib.Ideal.mem_divColon_iff`, `PaperLib.Ideal.divColon_eq_top_iff`, `PaperLib.Ideal.divColon_self`, `PaperLib.Ideal.divColon_one_right`, `PaperLib.Ideal.divColon_zero_right`, `PaperLib.Ideal.one_divColon`, `PaperLib.Ideal.divColon_mono_left`, and `PaperLib.Ideal.divColon_mono_right`.
- `PaperLib.Ideal.mem_of_forall_maximalSpectrum_exists_notMem_mul_mem`, `PaperLib.Ideal.mem_iff_forall_maximalSpectrum_exists_notMem_mul_mem`: local-global ideal membership across `MaximalSpectrum`.
- `PaperLib.IsLocalization.AtPrime.dvd_of_mul_eq_mul_of_notMem`, `PaperLib.Localization.AtPrime.dvd_of_mul_eq_mul_of_notMem`, `PaperLib.IsLocalization.AtPrime.exists_notMem_mem_divColon_of_dvd`, `PaperLib.Localization.AtPrime.exists_notMem_mem_divColon_of_dvd`, `PaperLib.MaximalSpectrum.dvd_iff_forall_localization_dvd`: prime-localization divisibility transfer and local-global divisibility across `MaximalSpectrum`.
- `PaperLib.Ideal.divColon_sup_divColon_eq_top_of_preValuationRing_atPrime`, `PaperLib.exists_add_eq_one_and_dvd_mul_of_preValuationRing_atPrime`, `PaperLib.exists_add_eq_one_and_dvd_mul_of_valuationRing_atPrime`: comaximality $(b : a) \sqcup (a : b) = \top$ and partition of unity $e_0 + f_0 = 1$ with $b \mid e_0 a$ and $a \mid f_0 b$ when maximal localizations are pre-valuation or valuation rings.
- `PaperLib.Ideal.setOfPred_isPrincipal_wellFoundedOn_gt_of_wfDvdMonoid`, `PaperLib.IsBezout.prime_of_irreducible`, `PaperLib.IsBezout.irreducible_iff_prime`, `PaperLib.IsBezout.isPrincipalIdealRing_of_setOfPred_isPrincipal_wellFoundedOn_gt`, `PaperLib.IsBezout.isNoetherianRing_of_setOfPred_isPrincipal_wellFoundedOn_gt`, `PaperLib.IsBezout.isPrincipalIdealRing_of_wfDvdMonoid`, `PaperLib.IsBezout.isNoetherianRing_of_wfDvdMonoid`, `PaperLib.IsBezout.uniqueFactorizationMonoid_of_exists_factors`, `PaperLib.IsBezout.isPrincipalIdealRing_of_exists_factors`: well-founded proper nonunit divisibility (`WfDvdMonoid`) implies ACCP (`{I : Ideal D | I.IsPrincipal}.WellFoundedOn (· > ·)`), primality of irreducibles, ACCP-to-PIR/ Noetherian and `WfDvdMonoid`-to-PIR/Noetherian implications, and atomic-to-UFD/PID theorems for Bézout rings and domains.
- `PaperLib.Ideal.int_divColon_six_four`, `PaperLib.Ideal.three_mem_int_divColon_six_four`, `PaperLib.Ideal.one_notMem_int_divColon_six_four`, `PaperLib.Polynomial.not_span_two_X_isPrincipal_int`, `PaperLib.Polynomial.not_isBezout_int`: concrete witnesses over $\mathbb{Z}$ and $\mathbb{Z}[X]$.

**Literature-linked results**

- *theorem, exact match* — Proves localization stability of Bézout rings, that prime localizations of Bézout domains are valuation domains, local-to-global divisibility across Max(R), comaximality (a : b) + (b : a) = R for locally pre-valuation rings, and that atomic or ACCP Bézout domains are PIDs (and UFDs). (9 declarations; Gilmer 1968)

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Fuchs & Salce 2000](https://doi.org/10.1090/surv/084), *Modules over Non-Noetherian Domains*


### Olberding's Theorem: 1-Dimensional Prüfer Domains with Nonzero Jacobson Radical

`PaperLib.RingTheory.Bezout.DimensionLEOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Bezout/DimensionLEOne.lean) · 21 public theorems · 0 definitions · 538 lines

This module formalizes Olberding's globalization theorem characterizing $1$-dimensional Bézout domains with nonzero Jacobson radical: an integral domain $D$ of Krull dimension at most $1$ (`Ring.DimensionLEOne D`) with $\mathcal{J}(D) \ne \bot$ is a Bézout domain if and only if its localization $D_M$ at every maximal ideal $M \in \mathrm{Max}(D)$ is a valuation domain (`ValuationRing`).

**Main declarations**

- `PaperLib.Ring.DimensionLEOne.jacobson_bot_colon_sup_span_eq_top`, `PaperLib.Ring.DimensionLEOne.exists_add_mul_eq_one_and_mul_mem_jacobson_bot`, `PaperLib.exists_partition_of_dimensionLEOne_of_jacobson_ne_bot_of_valuationRing_atPrime`: comaximality $(\mathcal{J}(D) : \{x\}) \sqcup (x) = \top$ and local divisibility partitions $e + f = 1$ with $e f \in \mathcal{J}(D)$ in $1$-dimensional rings and domains with nonzero Jacobson radical.
- `PaperLib.MaximalSpectrum.local_dvd_left_of_mem`, `PaperLib.MaximalSpectrum.local_dvd_right_of_mem`, `PaperLib.Ideal.mul_mem_span_pair_of_mul_eq_mul`, `PaperLib.MaximalSpectrum.local_dvd_left_of_pow_eq`, `PaperLib.MaximalSpectrum.local_dvd_right_of_pow_eq`, `PaperLib.MaximalSpectrum.exists_notMem_mul_mem_span_pair_of_pow_eq`: local divisibility and local ideal membership for Olberding's generator $(a - e^n)(b - f^n)$ over commutative rings.
- `PaperLib.span_pair_isPrincipal_of_mem_jacobson_bot_of_valuationRing_atPrime`, `PaperLib.IsBezout.of_dimensionLEOne_of_jacobson_ne_bot_of_valuationRing_atPrime`, `PaperLib.IsBezout.of_dimensionLEOne_of_jacobson_ne_bot`, `PaperLib.IsBezout.of_dimensionLEOne_of_ringJacobson_ne_bot`, `PaperLib.IsBezout.iff_forall_valuationRing_atPrime_of_dimensionLEOne_of_jacobson_ne_bot`: Olberding's theorem and the equivalence between `IsBezout D` and maximal-localization valuation structure when $\dim D \le 1$ and $\mathcal{J}(D) \ne \bot$.
- `PaperLib.uniqueFactorizationMonoid_of_dimensionLEOne_of_jacobson_ne_bot_of_exists_factors`, `PaperLib.isPrincipalIdealRing_of_dimensionLEOne_of_jacobson_ne_bot_of_exists_factors`, `PaperLib.uniqueFactorizationMonoid_of_dimensionLEOne_of_jacobson_ne_bot_of_wfDvdMonoid`, `PaperLib.isPrincipalIdealRing_of_dimensionLEOne_of_jacobson_ne_bot_of_wfDvdMonoid`: atomic and ACCP $1$-dimensional Prüfer domains with nonzero Jacobson radical are UFDs and PIDs.
- `PaperLib.Int.dimensionLEOne_localizationAtPrime_two`, `PaperLib.Int.jacobson_bot_localizationAtPrime_two_ne_bot`, `PaperLib.Int.olberding_isBezout_localizationAtPrime_two`: active $1$-dimensional non-field witness on $\mathbb{Z}_{(2)}$.

**Literature-linked results**

- *theorem, exact match* — Proves that an integral domain D of Krull dimension ≤ 1 with nonzero Jacobson radical is a Bézout domain iff every localization D_M at a maximal ideal is a valuation domain, together with atomic/ACCP PID and UFD corollaries. (7 declarations; Olberding 1998)

**Sources**: [Olberding 1998](https://doi.org/10.1006/jabr.1997.7406), *Globalizing Local Properties of Prüfer Domains*; [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*


### Kaplansky Hermite Rings, Elementary-Divisor Rings, and Free Modules over Bézout Domains

`PaperLib.RingTheory.Bezout.ElementaryDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Bezout/ElementaryDivisor.lean) · 46 public theorems · 14 definitions · 1,349 lines

Kaplansky's theory of Hermite and elementary-divisor rings together with the Kaplansky–Bourbaki freeness theorem for finitely generated torsion-free modules over Bézout domains, developed in `namespace PaperLib.Bezout` under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`IsKaplanskyHermiteRing`, `isKaplanskyHermiteRing_def`, `isKaplanskyHermiteRing_iff`, `isKaplanskyHermiteRing_iff_factor_unimodular`, `isKaplanskyHermiteRing_iff_col2_gl2`, `IsKaplanskyHermiteRing.isBezout`, `IsKaplanskyHermiteRing.of_isBezout_isDomain`, `exists_factor_unimodular_fin_succ_of_isKaplanskyHermiteRing`, `exists_factor_unimodular_of_isKaplanskyHermiteRing`, `exists_gl_vecMul_eq_single_zero`, `exists_gl_mulVec_eq_single_zero`, `exists_gl_mul_lowerTriangular_of_isKaplanskyHermiteRing`, `exists_gl_mul_upperTriangular_of_isKaplanskyHermiteRing`, `bezoutDomain_isKaplanskyHermite_diagonal2x2`, `bezoutDomain_fgTorsionFree_isFreeModule`, `IsSmithDiagonal`, `isSmithDiagonal_def`, `isSmithDiagonal_iff`, `IsSmithDiagonal.transpose`, `IsSmithDiagonal.smul`, `IsDiagonalReducible`, `isDiagonalReducible_def`, `isDiagonalReducible_iff_exists_isSmithDiagonal`, `isDiagonalReducible_iff`, `IsDiagonalReducible.transpose`, `isDiagonalReducible_transpose_iff`, `IsDiagonalReducible.gl_mul_left`, `IsDiagonalReducible.mul_gl_right`, `isDiagonalReducible_gl_mul_iff`, `isDiagonalReducible_mul_gl_iff`, `IsDiagonalReducible.smul`, `IsDiagonalReducible.of_zero_left`, `IsDiagonalReducible.of_zero_right`, `IsDiagonalReducible.of_zero`, `IsElementaryDivisorRing`, `isElementaryDivisorRing_def`, `isElementaryDivisorRing_iff`, `IsElementaryDivisorRing.of_ringEquiv`, `isElementaryDivisorRing_congr`, `HasKaplanskyTriangular2x2` …

**Literature-linked results**

- *theorem, exact match* — Characterizes Kaplansky Hermite rings via unimodular factoring, proves every Bézout domain is Hermite and every finitely generated torsion-free module over it is free, proves Kaplansky's theorem that a Hermite ring is an elementary-divisor ring iff every 2×2 triangular matrix is diagonalizable, deduces PIDs are elementary-divisor rings, and shows ℤ[X] fails. (7 declarations; Kaplansky 1949)

**Sources**: [Kaplansky 1949](https://doi.org/10.1090/s0002-9947-1949-0031470-3), *Elementary Divisors and Modules*; [Fuchs & Salce 2000](https://doi.org/10.1090/surv/084), *Modules over Non-Noetherian Domains*; [Brewer, Naudé & Naudé 1984](https://doi.org/10.1080/00927878408823140), *On bézout domains, elementary divisor rings, and pole assignability*


### Bézout Domains: GCD Theory, Kaplansky Right Hermite Reduction, and Stern's CRT

`PaperLib.RingTheory.Bezout.HermiteCRT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Bezout/HermiteCRT.lean) · 37 public theorems · 5 definitions · 1,279 lines

A commutative integral domain $D$ is a **Bézout domain** (`[CommRing D] [IsDomain D] [IsBezout D]`) if every finitely generated ideal of $D$ is principal — equivalently, every two-generated ideal $(x, y)$ is principal. Bézout domains sit strictly between principal ideal domains and Prüfer/GCD domains, capturing the non-Noetherian arithmetic of rings such as the ring of all algebraic integers or rings of entire functions while retaining the core linear-algebraic and ideal-theoretic properties of PIDs.

**Public declarations** (extracted from source; the module docstring lists none)

`domain_iff_fg_isPrincipal`, `domain_iff_span_pair_isPrincipal`, `isBezout_domain_iff`, `isDomain_and_isBezout_of_isLocalization`, `isDomain_and_isBezout_int`, `isDomain_and_isBezout_rat`, `isDomain_and_not_isBezout_polynomial_int`, `toGCDDomain_nonempty`, `isGCDMonoid_of_isDomain`, `euclid_lemma`, `isIntegrallyClosed`, `inf_isPrincipal_of_isPrincipal`, `inf_isPrincipal_of_fg`, `finset_inf_isPrincipal_of_fg`, `flat_iff_torsion_eq_bot`, `flat_iff_isTorsionFree`, `isGCD_and_integrallyClosed`, `span_range_eq_top_iff_exists_dotProduct_eq_one`, `exists_sl_firstRow_of_span_range_eq_top`, `kaplansky_rightHermite_sl`, `fgTorsionFree_exists_fin_basis`, `fgTorsionFree_isFree`, `fg_free_iff_projective`, `fg_free_iff_isTorsionFree`, `fg_module_tfae`, `ideal_inf_sup_eq_sup_inf`, `ideal_sup_inf_eq_inf_sup`, `ideal_sup_finset_inf`, `exists_forall_sub_mem_pair_iff`, `exists_forall_sub_mem_finset`, `exists_forall_sub_mem_finset_iff`, `exists_forall_sub_mem_fin_iff`, `sub_mem_finset_inf_of_forall_sub_mem`, `isNoetherianRing_iff_isPrincipalIdealRing`, `wellFoundedOn_isPrincipal_iff_isPrincipalIdealRing`, `wfDvdMonoid_iff_isPrincipalIdealRing`, `pid_tfae`

**Literature-linked results**

- *theorem, exact match* — Proves Bézout domains are integrally closed GCD domains where flat ↔ torsion-free, proves SL_n unimodular completion and right Hermite reduction, establishes f.g. free ↔ projective ↔ torsion-free TFAE, ideal lattice distributivity and Stern's non-coprime CRT, and the Noetherian/ACCP PID TFAE. (9 declarations; Kaplansky 1949)

**Sources**: [Kaplansky 1949](https://doi.org/10.1090/s0002-9947-1949-0031470-3), *Elementary Divisors and Modules*; [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Anderson & Zafrullah 1991](https://doi.org/10.1016/0021-8693(91)90309-v), *Almost Bézout domains*


### Jacobson Radical, Prime Avoidance, and Irreducible Separation on the Maximal Spectrum

`PaperLib.RingTheory.Bezout.MaximalSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Bezout/MaximalSpectrum.lean) · 28 public theorems · 1 definitions · 502 lines

This module develops maximal-spectrum characterizations of the Jacobson radical of a commutative ring, $1$-dimensional radical divisibility into powers of Jacobson radical and maximal-ideal elements, finite Prime Avoidance and indicator separation on `MaximalSpectrum`, irreducible maximal-support separation in atomic rings and rings with well-founded proper nonunit divisibility (`WfDvdMonoid`), and a concrete non-vacuity witness over $\mathbb{Z}$.

**Main declarations**

- `PaperLib.Ideal.mem_jacobson_bot_iff_forall_isMaximal`, `PaperLib.Ideal.mem_jacobson_bot_iff_forall_maximalSpectrum`, `PaperLib.Ring.mem_jacobson_iff_forall_maximalSpectrum`: membership in the Jacobson radical $\mathcal{J}(D)$ characterized by membership in every maximal ideal $M \in \mathrm{Max}(D)$.
- `PaperLib.Ideal.not_isUnit_of_mem_jacobson_bot`, `PaperLib.Ring.not_isUnit_of_mem_jacobson`: in a nontrivial commutative ring, no element of the Jacobson radical is a unit.
- `PaperLib.Ideal.exists_dvd_pow_of_mem_jacobson_bot`, `PaperLib.Ideal.exists_dvd_pow_of_mem_jacobson_bot_of_ne_zero`, `PaperLib.Ring.exists_dvd_pow_of_mem_jacobson_of_ne_zero`: in a $1$-dimensional integral domain $D$, every nonzero element divides a power of any element of $\mathcal{J}(D)$.
- `PaperLib.Ring.DimensionLEOne.exists_localization_dvd_pow_of_mem`: in a $1$-dimensional commutative ring $D$, the image of any nonzero $j_0 \in D$ divides a power of the image of any $x \in M$ in $D_M$.
- `PaperLib.MaximalSpectrum.subset_biUnion_iff`, `PaperLib.MaximalSpectrum.finsetInf_le_iff`, `PaperLib.MaximalSpectrum.exists_mem_finset_and_notMem_of_disjoint`, `PaperLib.MaximalSpectrum.exists_mem_iff_of_finite`, `PaperLib.MaximalSpectrum.exists_mem_and_forall_notMem_of_notMem`, `PaperLib.MaximalSpectrum.exists_mem_and_forall_notMem_of_finite`, `PaperLib.MaximalSpectrum.exists_ne_zero_mem_and_forall_notMem_of_notMem`: Prime Avoidance and separation of disjoint finite subsets of `MaximalSpectrum`.
- `PaperLib.exists_irreducible_dvd_and_mem_and_forall_notMem_of_associated_prod`, `PaperLib.MaximalSpectrum.exists_irreducible_mem_and_forall_notMem_of_notMem`, `PaperLib.MaximalSpectrum.exists_irreducible_mem_and_forall_notMem_of_nonempty`, `PaperLib.MaximalSpectrum.exists_irreducible_mem_and_forall_notMem_of_finite`, `PaperLib.MaximalSpectrum.exists_irreducible_mem_and_forall_notMem_of_wfDvdMonoid`: irreducible maximal support separation $\pi \in M \setminus \bigcup_{Q \in S} Q$ under atomic factorization or well-founded proper nonunit divisibility (`WfDvdMonoid`).
- `PaperLib.MaximalSpectrum.intSpanPrime`, `PaperLib.MaximalSpectrum.intSpanPrime_def`, `PaperLib.MaximalSpectrum.intSpanPrime_asIdeal`, `PaperLib.MaximalSpectrum.intSpanPrime_eq_iff`, `PaperLib.Int.prime_five`, `PaperLib.MaximalSpectrum.pairwise_ne_intSpanPrime_two_three_five`, `PaperLib.MaximalSpectrum.irreducible_two_mem_intSpanPrime_and_notMem`, `PaperLib.MaximalSpectrum.exists_irreducible_mem_intSpanPrime_two_and_notMem_three_five`: concrete non-vacuity witness on $\mathrm{Max}(\mathbb{Z})$ separating $(2)$ from $\{(3), (5)\}$.

**Literature-linked results**

- *theorem, exact match* — Characterizes membership in the Jacobson radical across Max(R), proves finite prime avoidance and indicator separation on MaximalSpectrum, and extracts irreducibles lying in a target maximal ideal while avoiding finitely many others. (6 declarations; Atiyah & Macdonald 1969)

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Sharp & Vámos 1985](https://doi.org/10.1007/bf01237858), *Baire's category theorem and prime avoidance in complete local rings*


### Semilocal Prüfer Domains and Semilocal Bézout Rings

`PaperLib.RingTheory.Bezout.Semilocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Bezout/Semilocal.lean) · 21 public theorems · 0 definitions · 426 lines

This module proves that every semilocal commutative ring whose localizations at maximal ideals have total divisibility (`PreValuationRing`) is a Bézout ring in which every $2$-generated ideal $(a, b)$ admits a single generator of the form $a + c b$. In particular, a semilocal integral domain (having finite `MaximalSpectrum`) is a Bézout domain if and only if its localization at every maximal ideal is a valuation domain (`ValuationRing`). Combining this equivalence with factorization theory in Bézout rings shows that atomic and ACCP (`WfDvdMonoid`) semilocal Prüfer domains are both unique factorization domains and principal ideal domains, and the localization $\mathbb{Z}_{(2)}$ provides a concrete non-field semilocal witness.

**Main declarations**

- `PaperLib.IsLocalRing.dvd_left_of_mem_maximalIdeal`, `PaperLib.IsLocalRing.dvd_right_of_mem_maximalIdeal`, `PaperLib.IsLocalRing.span_pair_eq_span_add_mul_of_mem_maximalIdeal`: in a local commutative ring $V$, if $a \mid b$ and $c \in \mathfrak{m}_V$, then $a + c b$ divides both $a$ and $b$, so $(a, b) = (a + c b)$.
- `PaperLib.ValuationRing.dvd_right_of_not_dvd_of_isUnit`, `PaperLib.ValuationRing.dvd_left_of_not_dvd_of_isUnit`: in a local ring with total divisibility (`PreValuationRing`, and in particular any valuation domain `ValuationRing`), if $a \nmid b$ and $c$ is a unit, then $a + c b$ divides both $b$ and $a$.
- `PaperLib.Localization.AtPrime.dvd_left_of_dvd_iff_mem`, `PaperLib.Localization.AtPrime.dvd_right_of_dvd_iff_mem`: at a maximal ideal $M \in \mathrm{Max}(D)$ with total divisibility in $D_M$, an element $c \in D$ cutting out local divisibility of $b$ by $a$ makes the image of $a + c b$ divide the images of both $a$ and $b$ in $D_M$.
- `PaperLib.exists_span_pair_eq_span_singleton_of_preValuationRing_atPrime`, `PaperLib.IsBezout.of_finite_maximalSpectrum_of_preValuationRing_atPrime`, `PaperLib.exists_span_pair_eq_span_singleton_of_valuationRing_atPrime`, `PaperLib.IsBezout.of_finite_maximalSpectrum_of_valuationRing_atPrime`, `PaperLib.IsBezout.of_finite_maximalSpectrum`, `PaperLib.IsBezout.iff_forall_valuationRing_atPrime_of_finite_maximalSpectrum`: explicit $(a + c b)$ generators and local-global Bézout characterization of semilocal rings and semilocal Prüfer domains.
- `PaperLib.uniqueFactorizationMonoid_of_finite_maximalSpectrum_of_exists_factors`, `PaperLib.isPrincipalIdealRing_of_finite_maximalSpectrum_of_exists_factors`, `PaperLib.uniqueFactorizationMonoid_of_finite_maximalSpectrum_of_wfDvdMonoid`, `PaperLib.isPrincipalIdealRing_of_finite_maximalSpectrum_of_wfDvdMonoid`: atomic and ACCP semilocal Prüfer domains are unique factorization domains and principal ideal domains.
- `PaperLib.Int.two_ne_zero_localizationAtPrime_two`, `PaperLib.Int.not_isUnit_two_localizationAtPrime_two`, `PaperLib.Int.not_isField_localizationAtPrime_two`, `PaperLib.Int.exists_span_pair_eq_span_add_mul_localizationAtPrime_two`: active non-field semilocal domain witness on $\mathbb{Z}_{(2)}$.

**Literature-linked results**

- *theorem, exact match* — Proves that every 2-generated ideal (a, b) in a semilocal ring whose maximal localizations are pre-valuation rings is generated by a + c b, characterizes semilocal Bézout domains as semilocal Prüfer domains, and deduces PID/UFD corollaries under atomicity or ACCP. (6 declarations; Gilmer 1968)

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


