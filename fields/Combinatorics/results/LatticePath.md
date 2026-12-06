# Lattice Path

Area `PaperLib.Combinatorics.LatticePath` of DeepMind's PaperLib: 37 modules, 1,913 public theorems, 524 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Asymptotics` | 58 | Singular Series Asymptotics, Darboux Convolution Transfer, and Motzkin Asymptotics |
| `BalancedPath` | 142 | Balanced Lattice Paths, Flaws, and Mirror Symmetry |
| `Bizley` | 41 | Bizley's Formula for Rational-Slope Subdiagonal and Primitive Lattice Paths |
| `BoundedDeterminant` | 40 | Bounded Monotone Height Sequences, Krattenthaler's Determinant, and Fuss–Catalan Enumeration |
| `ChungFeller` | 68 | The Chung–Feller Theorem via Callan's and Chen's Bijections |
| `ContinuedFraction` | 57 | Formal Continued Fractions and Weighted Lattice-Path Generating Series |
| `CycleLemma` | 85 | Path Symmetries, Raney's Cycle Lemma, and Boundary-Distance Sums |
| `CyclicLemma` | 14 | 2D Cyclic Lemma and Generalized Łukasiewicz Excursions |
| `DispersedDyck` | 43 | Dispersed Dyck Paths and Central Binomial Generating Series |
| `ExcursionArea` | 90 | Motzkin and Dyck Excursion Area, First-Return Decomposition, and Enumerative Identifications |
| `FineDyck` | 38 | Dyck Unit Decompositions, Fine–Dyck Enumeration, and Deutsch's Determinant |
| `FlajoletFraction` | 49 | Multivariate Flajolet Continued Fractions for Weighted Motzkin Paths |
| `FreeMotzkin` | 56 | Free Motzkin Paths, Prefix/Suffix Restrictions, and Signed Binomial Counts |
| `GenDyck` | 80 | Generalized `m`-Dyck Paths |
| `GenDyckDescent` | 18 | Generalized `m`-Dyck Paths: Full-Path Closing and Descent Bounds |
| `GenDyckHeight` | 16 | Generalized `m`-Dyck Paths: Characteristic Roots and Height-Bounded Asymptotics |
| `GenDyckPoly` | 10 | Generalized `m`-Dyck Paths: Characteristic Polynomials and Height Generating Series |
| `IntegerSlope` | 38 | Integer-Slope Lattice Paths and Huq's Generalized Chung–Feller Theorem |
| `JFraction` | 30 | Jacobi Continued Fractions and Flajolet's Theorem |
| `Kreweras` | 28 | Kreweras's Nonlinear-Boundary Lattice-Path Determinant |
| `Motzkin` | 69 | Motzkin Paths, Dyck Paths, and the Flajolet–Viennot Moment Theorem |
| `MotzkinLevelDecomposition` | 70 | Level-Bounded Three-Weight Motzkin Paths and Univariate Flajolet Fractions |
| `NonIntersectingPair` | 43 | Non-Intersecting Pairs of East–North Lattice Paths |
| `Raney` | 22 | Cyclic Shifts and Raney's Cycle Lemma |
| `RationalDyck` | 19 | Rational-Slope Dyck Paths, Raney's Cycle Lemma, and Bizley's Formula |
| `RationalSlope` | 60 | Rational-Slope Lattice Paths and the Cycle Lemma |
| `Reflection` | 102 | Unrestricted Step Paths, Extrema Splittings, and André's Reflection Principle |
| `Reversal` | 22 | 180-Degree Lattice-Path Reversal and Diagonal Primitive Catalan Enumeration |
| `Schroder` | 16 | Schröder Lattice Paths, Closed Forms, Three-Term Recurrence, and Pascal Matrices |
| `SchroderWord` | 56 | Schröder Words, Unit Decompositions, and First-Return Enumerations |
| `SkewDyck/Basic` | 40 | Marked Ordered Trees, Decorated Dyck Paths, and Skew Dyck Paths |
| `SkewDyck/Bijection` | 35 | Bijection Between Marked Ordered Trees and Skew Dyck Paths |
| `SkewMotzkin/Basic` | 119 | Quarter-Plane Skew Motzkin Steps, Paths, Subclasses, and Equivalences |
| `SkewMotzkin/FirstReturn` | 48 | Five-Way First-Return Decomposition of Skew Motzkin Paths |
| `SkewMotzkin/PatternHeight` | 87 | Pattern Amplitude, Pattern Height, Path Height, and Reversed Complement |
| `StieltjesRogers` | 62 | Generalized Jacobi--Rogers and Stieltjes--Rogers Polynomials and Rogers' Addition |
| `Subdiagonal` | 42 | Subdiagonal Lattice Paths, Reflection Principle, and Ballot Triangles |

### Singular Series Asymptotics, Darboux Convolution Transfer, and Motzkin Asymptotics

`PaperLib.Combinatorics.LatticePath.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/Asymptotics.lean) · 58 public theorems · 3 definitions · 1,262 lines

Real-analytic coefficient asymptotics for singular algebraic power series in lattice-path enumeration, Darboux discrete-convolution transfer for polynomially bounded analytic factors, and exact leading asymptotics and consecutive ratio limits of the Motzkin numbers together with evaluations of $(1 + X)^{-b / 2}$ at $X = 1 / 3$.

**Main declarations**

- **Central binomial, Catalan, and Gamma limits**: `Nat.tendsto_centralBinom_mul_sqrt_div_four_pow`, `Nat.tendsto_catalan_mul_sqrt_pi_mul_rpow_div_four_pow`, `Nat.tendsto_four_pow_div_catalan_mul_rpow`, `Real.Gamma_neg_one_half`, `Real.Gamma_int_add_half_ne_zero`, `Real.Gamma_three_mul_sub_one_div_two_ne_zero`, `Real.Gamma_half_pos`.
- **Singular inverse square-root series $(1 - 4X)^{-1/2}$ and $(1 - 3X)^{-1/2}$**: `PowerSeries.invSqrtOneSubFourX`, `PowerSeries.invSqrtOneSubFourX_def`, `PowerSeries.coeff_invSqrtOneSubFourX`, `PowerSeries.constantCoeff_invSqrtOneSubFourX`, `PowerSeries.invSqrtOneSubFourX_eq_X_mul_derivative_add_catalanSeries`, `PowerSeries.one_sub_two_mul_X_mul_catalanSeries_mul_invSqrtOneSubFourX`, `PowerSeries.posSqrt_one_sub_four_mul_X_mul_invSqrtOneSubFourX`, `PowerSeries.one_sub_four_mul_X_mul_invSqrtOneSubFourX_sq`, `PowerSeries.invSqrtOneSubFourX_sq_eq_mk_four_pow`, `PowerSeries.coeff_invSqrtOneSubFourX_sq`, `PowerSeries.derivative_invSqrtOneSubFourX`, `PowerSeries.X_mul_derivative_invSqrtOneSubFourX`, `PowerSeries.invSqrtOneSubFourX_pow_add_two`, `PowerSeries.coeff_invSqrtOneSubFourX_pow_add_two`, `PowerSeries.tendsto_coeff_invSqrtOneSubFourX_pow`, `PowerSeries.invSqrtOneSubThreeX`, `PowerSeries.invSqrtOneSubThreeX_def`, `PowerSeries.coeff_invSqrtOneSubThreeX`, `PowerSeries.constantCoeff_invSqrtOneSubThreeX`, `PowerSeries.one_sub_three_mul_X_mul_invSqrtOneSubThreeX_sq`, `PowerSeries.posSqrt_one_sub_three_mul_X_mul_invSqrtOneSubThreeX`, `PowerSeries.tendsto_coeff_invSqrtOneSubThreeX_pow`.
- **Darboux discrete-convolution transfer**: `Real.summable_abs_div_pow_of_poly_bound`, `Real.summable_div_pow_of_poly_bound`, `Real.tendsto_convolution_div_pow_mul_rpow`.
- **Motzkin asymptotics and $(1 + X)^{-b/2}$ evaluations**: `PowerSeries.motzkinDiscriminant_eq_mul`, `PowerSeries.posSqrt_motzkinDiscriminant`, `PowerSeries.posSqrt_one_sub_two_mul_X_sub_three_mul_X_sq`, `PowerSeries.posSqrt_one_sub_three_mul_X_eq_rescale`, `PowerSeries.posSqrt_one_add_X_eq_rescale`, `PowerSeries.coeff_succ_posSqrt_one_sub_three_mul_X`, `PowerSeries.coeff_succ_posSqrt_one_add_X`, `PowerSeries.tendsto_coeff_posSqrt_one_sub_three_mul_X`, `PowerSeries.abs_coeff_posSqrt_one_add_X_le_one`, `PowerSeries.tsum_coeff_posSqrt_one_add_X_div_three_pow`, `PowerSeries.coeff_add_two_posSqrt_motzkinDiscriminant`, `PowerSeries.coeff_add_two_posSqrt_one_sub_two_mul_X_sub_three_mul_X_sq`, `PowerSeries.tendsto_coeff_posSqrt_one_sub_two_mul_X_sub_three_mul_X_sq`, `Nat.tendsto_motzkin_mul_rpow_div_three_pow`, `Nat.tendsto_three_pow_div_motzkin_mul_rpow`, `Nat.tendsto_motzkin_succ_div_motzkin`, `PowerSeries.invSqrtOneAddX`, `PowerSeries.invSqrtOneAddX_def`, `PowerSeries.coeff_invSqrtOneAddX`, `PowerSeries.constantCoeff_invSqrtOneAddX`, `PowerSeries.one_add_X_mul_invSqrtOneAddX_sq`, `PowerSeries.posSqrt_one_add_X_mul_invSqrtOneAddX`, `PowerSeries.X_mul_derivative_invSqrtOneAddX`, `PowerSeries.abs_coeff_invSqrtOneAddX_pow_le`, `PowerSeries.exists_poly_bound_coeff_invSqrtOneAddX_pow`, `PowerSeries.tsum_coeff_invSqrtOneAddX_pow_div_three_pow`, `PowerSeries.latticePath_asymptotics_witnesses`, `Real.not_summable_const_one_div_one_pow`, `Real.not_pos_Gamma_zero_div_two`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Singular power-series asymptotics, Darboux convolution transfer, and Catalan-Motzkin limits. (57 declarations; Banderier & Flajolet 2002; Donaghey & Shapiro 1977)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Banderier & Flajolet 2002](https://doi.org/10.1016/s0304-3975(02)00007-5), *Basic analytic combinatorics of directed lattice paths*; [Donaghey & Shapiro 1977](https://doi.org/10.1016/0097-3165(77)90020-6), *Motzkin numbers*


### Balanced Lattice Paths, Flaws, and Mirror Symmetry

`PaperLib.Combinatorics.LatticePath.BalancedPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/BalancedPath.lean) · 142 public theorems · 30 definitions · 1,201 lines

Lattice step paths in `ℤ^d`, signed height and directed step counts on `List DyckStep`, Dyck and negative Dyck list characterizations, staircase/mountain/balanced-word equivalences, flaw counts, mirror symmetry on every flaw slice, and binomial enumeration.

**Main declarations**

- `Combinatorics.LatticeStepPath`, `stepVec`, `ext_start_stepVec`, `staircaseStepSet`, `mountainStepSet`, `StaircaseGridPath`, `MountainGridPath`, `staircaseGridEquivLatticePath`.
- `Combinatorics.count_U_add_count_D`, `dyckHeight`, `mirrorList`, `posUpCount`, `posDownCount`, `negUpCount`, `negDownCount`, `IsDyckList`, `IsNegDyckList`.
- `Combinatorics.staircaseToDyckStep`, `dyckToStaircaseStep`, `BalancedStepList`, `latticePathEquivBalancedStepList`, `mountainGridEquivBalancedStepList`, `staircaseEquivMountain`, `staircaseFlaws`, `staircaseRightAbove`, `staircaseUpBelow`, `staircaseRightBelow`, `IsStaircaseDyck`, `staircaseDyckEquivDyckWord`, `mirrorPath`, `FlawSlice`, `mirrorSliceEquiv`, `card_latticePath_eq_choose`, `card_latticePath_diag`, `card_latticePath_diag_eq_centralBinom`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Balanced lattice step paths, signed Dyck heights, flaws, and mirror symmetries. (142 declarations; Chung & Feller 1949; Callan 1995)

**Sources**: [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Chung & Feller 1949](https://doi.org/10.1073/pnas.35.10.605), *On Fluctuations in Coin-Tossing*; [Callan 1995](https://doi.org/10.1080/07468342.1995.11973695), *Pair Them Up! A Visual Approach to the Chung-Feller Theorem*


### Bizley's Formula for Rational-Slope Subdiagonal and Primitive Lattice Paths

`PaperLib.Combinatorics.LatticePath.Bizley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/Bizley.lean) · 41 public theorems · 15 definitions · 1,481 lines

Generating-function proof of Bizley's (1954) enumeration formulas for subdiagonal, primitive subdiagonal, and maximum-flaw East–North lattice paths from `(0, 0)` to `(g * a, g * b)` when `Nat.Coprime a b` and `0 < a + b`.

**Main declarations**

- `Combinatorics.bizleyTerm`, `Combinatorics.bizleyPartitionWeight`, `Combinatorics.bizleyH`, `Combinatorics.bizleyE`, `Combinatorics.nat_mul_bizleyTerm_eq_nat`: rational Catalan weights `c_i`, partition weights `c_λ`, complete/elementary symmetric specializations `H_g` and `E_g`, and integrality of `i * c_i`.
- `Combinatorics.SubdiagonalPath`, `Combinatorics.PrimitiveSubdiagonalPath`, `Combinatorics.firstReturnEquiv`: first-return decomposition splitting every nonempty subdiagonal path into a primitive prefix and a subdiagonal suffix, tracking `nonTermBPCount`.
- `Combinatorics.subdiagSeries`, `Combinatorics.primSubdiagSeries`, `Combinatorics.bizleyCatSeries`, `Combinatorics.bizleyHSeries`, `Combinatorics.bizleyAltESeries`: generating series in `ℚ⟦X⟧`, finite-truncation logarithmic derivative `(1 - V) * d⁄dX C = d⁄dX V`, partition double-counting ODEs for `H` and `S`, and the symmetric-function orthogonality identity `∑ (-1)^i E_i H_{g - i} = 0`.
- `Combinatorics.card_subdiagonal_eq_bizleyH`, `Combinatorics.card_primitiveSubdiagonal_eq_bizleyE`, `Combinatorics.card_maxFlawCount_eq_bizleyE`, `Combinatorics.card_hasMaxFlaws_eq_bizleyE`, `Combinatorics.bizleyH_isInt`, `Combinatorics.bizleyE_isInt`: Bizley's theorems and integrality.
- `Combinatorics.bizleyH_three_two_two`, `Combinatorics.bizleyE_three_two_two`, `Combinatorics.bizleyH_three_two_three`, `Combinatorics.bizleyE_three_two_three`, `Combinatorics.card_subdiagonal_two_two_one_ne_bizleyH`: concrete `(3, 2)` evaluations and coprimality sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Formalized theorems, structural lemmas, and equivalences for Bizley rational-slope subdiagonal and primitive lattice-path generating-function formulas. (41 declarations; Bizley 1954; Krattenthaler 2015)

**Sources**: [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bizley 1954](https://doi.org/10.1017/s002026810005424x), *Derivation of a New Formula for the Number of Minimal Lattice Paths From (0,0) to (km,kn) Having Just t Contacts with the Line my=nx and Having No Points Above This Line; and a Proof of Grossman's Formula for the Number of Paths Which May Touch But Do Not Rise Above This Line*; [Krattenthaler 2015](https://doi.org/10.1201/b18255-16), *Lattice Path Enumeration*


### Bounded Monotone Height Sequences, Krattenthaler's Determinant, and Fuss–Catalan Enumeration

`PaperLib.Combinatorics.LatticePath.BoundedDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/BoundedDeterminant.lean) · 40 public theorems · 17 definitions · 975 lines

This module develops the enumerative combinatorics of integer and natural-number monotone height sequences constrained by lower and upper boundary profiles:

- **Combinatorial integer binomials**: `Combinatorics.intBinom` (`0` outside `0 ≤ m ∧ 0 ≤ k`), boundary evaluations, integer Pascal's identity `Combinatorics.intBinom_add_one_add_one`, and the matrix row-step identity `Combinatorics.intBinom_row_step`.
- **Bounded monotone height sequences and Krattenthaler's determinant**: `Combinatorics.BoundedHeightSeq`, translation `Combinatorics.BoundedHeightSeq.shiftEquiv`, the path matrix `Combinatorics.boundedPathMatrix`, and Krattenthaler's determinant formula `Combinatorics.card_boundedHeightSeq_eq_det`.
- **Galois box reflection and block-staircase duality**: `Combinatorics.boxReflect`, threshold equivalence `Combinatorics.le_boxReflect_iff`, involutivity `Combinatorics.boxReflect_boxReflect`, and block-staircase transposition `Combinatorics.staircaseBoundedHeightSeqEquiv`.
- **Slope-bounded sequences and Fuss–Catalan enumeration**: `Combinatorics.SlopeBoundedSeq`, step recurrences, `Combinatorics.card_slopeBoundedSeq_eq_coeff_fussCatalanSeries_pow`, Raney closed identity `Combinatorics.mul_card_slopeBoundedSeq_eq_mul_choose`, and Fuss–Catalan specializations `Combinatorics.card_slopeBoundedSeq_self` and `Combinatorics.card_staircaseBoundedHeightSeq_one`.

**Main declarations**

- `Combinatorics.intBinom`, `Combinatorics.intBinom_add_one_add_one`, `Combinatorics.intBinom_row_step`: combinatorial integer binomial coefficient and row-step Pascal relations.
- `Combinatorics.BoundedHeightSeq`, `Combinatorics.BoundedHeightSeq.shiftEquiv`, `Combinatorics.boundedPathMatrix`, `Combinatorics.card_boundedHeightSeq_eq_det`: bounded monotone height sequences and Krattenthaler's determinant formula.
- `Combinatorics.boxReflect`, `Combinatorics.le_boxReflect_iff`, `Combinatorics.boxReflect_le_iff`, `Combinatorics.boxReflect_boxReflect`, `Combinatorics.staircaseUpperBound`, `Combinatorics.staircaseBoundedHeightSeqEquiv`, `Combinatorics.card_staircaseBoundedHeightSeq_comm`: Galois box reflection and block-staircase duality.
- `Combinatorics.SlopeBoundedSeq`, `Combinatorics.SlopeBoundedSeq.toBoundedHeightSeqEquiv`, `Combinatorics.card_slopeBoundedSeq_zero`, `Combinatorics.card_slopeBoundedSeq_succ_zero`, `Combinatorics.card_slopeBoundedSeq_succ_succ`, `Combinatorics.card_slopeBoundedSeq_eq_coeff_fussCatalanSeries_pow`, `Combinatorics.mul_card_slopeBoundedSeq_eq_mul_choose`, `Combinatorics.card_slopeBoundedSeq_self`, `Combinatorics.staircaseBoundedHeightSeqOneEquiv`, `Combinatorics.card_staircaseBoundedHeightSeq_one`: slope-bounded Fuss–Catalan recurrences, generating series, and closed formulas.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Bounded monotone height sequences, Krattenthaler determinant formula, and Fuss-Catalan enumeration. (40 declarations; Krattenthaler 2015; Kreweras 1965; Gessel & Viennot 1985)

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Krattenthaler 2015](https://doi.org/10.1201/b18255-16), *Lattice Path Enumeration*; [Kreweras 1965](https://openalex.org/W621515157), *Sur une classe de problèmes de dénombrement liés au treillis des partitions des entiers*; [Gessel & Viennot 1985](https://doi.org/10.1016/0001-8708(85)90121-5), *Binomial determinants, paths, and hook length formulae*


### The Chung–Feller Theorem via Callan's and Chen's Bijections

`PaperLib.Combinatorics.LatticePath.ChungFeller` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/ChungFeller.lean) · 68 public theorems · 15 definitions · 979 lines

First positive excursion decomposition on `List DyckStep`, Callan's (1995) single-step and Chen's (2008) two-step path-swapping flaw-shift bijections, the Chung–Feller equi-distribution theorem for balanced lattice paths by flaw count (`Fintype.card (FlawSlice n k) = catalan n` for `k ≤ n`), equivalence with subdiagonal Dyck paths (`(2 * n).choose n / (n + 1)`), and witnesses.

**Main declarations**

- `Combinatorics.splitFirstAboveAux`, `Combinatorics.splitFirstReturnAux`, `Combinatorics.firstPosExcursion`, `Combinatorics.firstPosExcursion_spec`, `Combinatorics.firstPosExcursion_append`, `Combinatorics.firstPosExcursion_isNegDyckList`, `Combinatorics.firstPosExcursion_isDyckList`, `Combinatorics.firstPosExcursion_dyckHeight_thd`, `Combinatorics.posUpCount_of_firstPosExcursion`, `Combinatorics.negDownCount_of_firstPosExcursion`, `Combinatorics.firstPosExcursion_unique`.
- `Combinatorics.callanDownList`, `Combinatorics.callanUpList`, `Combinatorics.callanUpList_of_decomp`, `Combinatorics.count_U_callanDownList`, `Combinatorics.count_D_callanDownList`, `Combinatorics.count_U_callanUpList`, `Combinatorics.count_D_callanUpList`, `Combinatorics.posUpCount_callanDownList`, `Combinatorics.posUpCount_callanUpList`, `Combinatorics.callanDownList_callanUpList`, `Combinatorics.callanUpList_callanDownList`, `Combinatorics.callanBalancedEquiv`, `Combinatorics.callanEquiv`.
- `Combinatorics.MountainStepSlice`, `Combinatorics.MountainFlawSlice`, `Combinatorics.chenUpList`, `Combinatorics.chenDownList`, `Combinatorics.chenDownList_of_decomp`, `Combinatorics.count_U_chenUpList`, `Combinatorics.count_D_chenUpList`, `Combinatorics.count_U_chenDownList`, `Combinatorics.count_D_chenDownList`, `Combinatorics.negDownCount_chenUpList`, `Combinatorics.negDownCount_chenDownList`, `Combinatorics.posUpCount_chenUpList`, `Combinatorics.posUpCount_chenDownList`, `Combinatorics.chenDownList_chenUpList`, `Combinatorics.chenUpList_chenDownList`, `Combinatorics.chenMountainStepEquiv`, `Combinatorics.chenMountainEquiv`, `Combinatorics.mountainStepSliceEquivFlawSlice`, `Combinatorics.chenEquiv`.
- `Combinatorics.card_staircaseDyck`, `Combinatorics.card_staircaseDyck_eq_choose_div`, `Combinatorics.card_flawSlice_zero`, `Combinatorics.card_flawSlice`, `Combinatorics.card_flawSlice_eq_choose_div`, `Combinatorics.card_mountainStepSlice`, `Combinatorics.card_mountainFlawSlice`, `Combinatorics.isEmpty_flawSlice_of_lt`, `Combinatorics.exists_callanEquiv_ne_chenEquiv`, `Combinatorics.card_flawSlice_three_one`, `Combinatorics.card_mountainStepSlice_three_two`, `Combinatorics.isEmpty_flawSlice_three_four`.

**Literature-linked results**

- *theorem, exact match* — Formalized theorems, structural lemmas, and equivalences for Chung-Feller equidistribution theorem via Callan single-step and Chen two-step bijections. (68 declarations; Chung & Feller 1949; Callan 1995; Chen 2007)

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Chung & Feller 1949](https://doi.org/10.1073/pnas.35.10.605), *On Fluctuations in Coin-Tossing*; [Callan 1995](https://doi.org/10.1080/07468342.1995.11973695), *Pair Them Up! A Visual Approach to the Chung-Feller Theorem*; [Chen 2007](https://doi.org/10.1016/j.disc.2007.03.068), *The Chung-Feller theorem revisited*


### Formal Continued Fractions and Weighted Lattice-Path Generating Series

`PaperLib.Combinatorics.LatticePath.ContinuedFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/ContinuedFraction.lean) · 57 public theorems · 6 definitions · 1,294 lines

This module connects formal generalized continued fractions in `A⟦X⟧` (`PaperLib.RingTheory.PowerSeries.ContinuedFraction`) with weighted and labelled Motzkin, Dyck, and `0`-Schröder lattice paths (`PaperLib.Combinatorics.LatticePath.Motzkin`, `PaperLib.Combinatorics.Enumerative.WeightedLatticePath.WeightSum`) over an arbitrary commutative ring `A`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.PowerSeries.sFraction`, `PaperLib.PowerSeries.tFraction`, `PaperLib.PowerSeries.jFraction`: formal Stieltjes (`S`-), Thron (`T`-), and Jacobi (`J`-) continued fractions in `A⟦X⟧`.
- `PaperLib.Combinatorics.motzkinGeneratingSeries`, `PaperLib.Combinatorics.dyckGeneratingSeries`: weighted generating series of excursion Motzkin and Dyck paths in `A⟦X⟧`.

**Main results**

- `PaperLib.PowerSeries.sFraction_mul_one_sub`, `PaperLib.PowerSeries.tFraction_mul_one_sub`, `PaperLib.PowerSeries.jFraction_mul_one_sub`, `PaperLib.PowerSeries.sFraction_eq`, `PaperLib.PowerSeries.tFraction_eq`, `PaperLib.PowerSeries.jFraction_eq`: shift equations and direct inverse unfoldings for S-, T-, and J-fractions.
- `PaperLib.PowerSeries.jFraction_of_zero_zero`, `PaperLib.PowerSeries.jFraction_of_one_zero`, `PaperLib.PowerSeries.jFraction_of_two_zero`, `PaperLib.PowerSeries.sFraction_of_zero_zero`, `PaperLib.PowerSeries.sFraction_of_one_zero`, `PaperLib.PowerSeries.sFraction_of_two_zero`, `PaperLib.PowerSeries.sFraction_of_three_zero`, `PaperLib.PowerSeries.tFraction_of_zero_zero`, `PaperLib.PowerSeries.tFraction_of_one_zero`, `PaperLib.PowerSeries.tFraction_of_two_zero`, `PaperLib.PowerSeries.tFraction_of_two_zero_of_one_two_zero`, `PaperLib.PowerSeries.tFraction_ite_zero_of_two_zero`: finite-depth rational truncations when a partial numerator vanishes.
- `PaperLib.PowerSeries.eq_sFraction_of_shift`, `PaperLib.PowerSeries.eq_tFraction_of_shift`, `PaperLib.PowerSeries.eq_jFraction_of_shift`: tail-sequence uniqueness characterizations.
- `PaperLib.PowerSeries.map_sFraction`, `PaperLib.PowerSeries.map_tFraction`, `PaperLib.PowerSeries.map_jFraction`: functoriality under `PowerSeries.map`.
- `PaperLib.PowerSeries.tFraction_zero_eq_sFraction`, `PaperLib.PowerSeries.tFraction_eq_inv_sub_sFraction`, `PaperLib.PowerSeries.coeff_jFraction_zero_even`, `PaperLib.PowerSeries.coeff_jFraction_zero_odd`, `PaperLib.PowerSeries.tFraction_eq_jFraction_of_odd_zero`: T-to-S specialization, zero-diagonal J-fraction parity identification, and even contraction of T-fractions into J-fractions.
- `PaperLib.Combinatorics.motzkinGeneratingSeries_eq_jFraction`, `PaperLib.Combinatorics.dyckGeneratingSeries_eq_sFraction`, `PaperLib.Combinatorics.tFraction_eq_inv_sub_dyckGeneratingSeries`, `PaperLib.Combinatorics.eq_tFraction_of_mul_one_sub_dyckGeneratingSeries`: Flajolet's continued-fraction theorems for `Combinatorics.motzkinWeightSum`.
- `PaperLib.WeightedLatticePath.motzkinWeightSeries_eq_jFraction`, `PaperLib.WeightedLatticePath.dyckWeightSeries_eq_sFraction`, `PaperLib.WeightedLatticePath.zeroSchroderWeightSeries_eq_tFraction`: Flajolet's three-weight Motzkin, Dyck, and `0`-Schröder continued-fraction theorems.
- `PaperLib.WeightedLatticePath.labelledMotzkinWeightSeries_eq_jFraction`, `PaperLib.WeightedLatticePath.card_labelledMotzkinSeries_eq_jFraction`, `PaperLib.WeightedLatticePath.labelledDyckWeightSeries_eq_sFraction`, `PaperLib.WeightedLatticePath.card_labelledDyckSeries_eq_sFraction`, `PaperLib.WeightedLatticePath.labelledZeroSchroderWeightSeries_eq_tFraction`, `PaperLib.WeightedLatticePath.card_labelledZeroSchroderSeries_eq_tFraction`: labelled weighted and cardinality generating-series corollaries.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, finite-depth truncations, and combinatorial continued-fraction identities for formal S-, T-, and J-fractions and weighted/labelled lattice-path generating series. (57 declarations; Flajolet 1980; Rogers 1907; Françon & Viennot 1979)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Flajolet 1980](https://doi.org/10.1016/0012-365x(80)90050-3), *Combinatorial aspects of continued fractions*; [Rogers 1907](https://doi.org/10.1112/plms/s2-4.1.72), *On the Representation of Certain Asymptotic Series as Convergent Continued Fractions*; [Françon & Viennot 1979](https://doi.org/10.1016/0012-365x(79)90182-1), *Permutations selon leurs pics, creux, doubles montées et double descentes, nombres d'euler et nombres de Genocchi*


### Path Symmetries, Raney's Cycle Lemma, and Boundary-Distance Sums

`PaperLib.Combinatorics.LatticePath.CycleLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/CycleLemma.lean) · 85 public theorems · 25 definitions · 1,312 lines

Geometric involutions and cyclic shifts on East–North lattice paths, Raney's cycle lemma for upward-skip-free integer sequences, generalized ballot and Fuss–Catalan lattice path enumeration, and the Nakamigawa–Tokushige boundary-distance sum formulas.

**Main declarations**

- `PaperLib.CylindricPartition.LatticePath.reverseSteps`, `PaperLib.CylindricPartition.LatticePath.reverseStepsEquiv`, `PaperLib.CylindricPartition.LatticePath.rotatePrefix`, `PaperLib.CylindricPartition.LatticePath.rotatePrefixEquiv`, `PaperLib.CylindricPartition.LatticePath.cyclicShift`, `PaperLib.CylindricPartition.LatticePath.cyclicShiftEquiv`, `PaperLib.CylindricPartition.LatticePath.reflectDiag`, `PaperLib.CylindricPartition.LatticePath.reflectDiagEquiv`, `PaperLib.CylindricPartition.LatticePath.reflectDiagPrefix`, `PaperLib.CylindricPartition.LatticePath.reflectDiagPrefixEquiv`.
- `Combinatorics.HasPosPrefixSums`, `Combinatorics.periodicPrefixSum`, `Combinatorics.raneyLastPassage`, `Combinatorics.raneyCycleEquiv`, `Combinatorics.card_posPrefixSums_rotate_eq`, `Combinatorics.card_posPrefixSums_rotate_eq_sum`.
- `Combinatorics.IsSublinePath`, `Combinatorics.IsSuperlinePath`, `Combinatorics.SublineLatticePath`, `Combinatorics.SuperlineLatticePath`, `Combinatorics.mul_add_one_card_sublineLatticePath_eq`, `Combinatorics.mul_card_sublineLatticePath_eq`, `Combinatorics.card_sublineLatticePath_eq`, `Combinatorics.sublineEquivSuperline`, `Combinatorics.card_sublineLatticePath_eq_fussCatalan`, `Combinatorics.card_superlineLatticePath_eq_fussCatalan`.
- `Combinatorics.IsStrictlyAboveLine`, `Combinatorics.minVertDist`, `Combinatorics.minHorizDist`, `Combinatorics.minVertDist_pos_iff_isStrictlyAboveLine`, `Combinatorics.sum_max_zero_minVertDist_eq`, `Combinatorics.sum_minVertDist_strictlyAbove_eq`, `Combinatorics.sum_minHorizDist_strictlyAbove_eq`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Lattice path symmetries, Raney's cycle lemma, Fuss-Catalan counts, and Nakamigawa-Tokushige boundary sums. (85 declarations; Raney 1960; Spitzer 1956; Nakamigawa & Tokushige 2012; Krattenthaler 2015)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Raney 1960](https://doi.org/10.1090/s0002-9947-1960-0114765-9), *Functional Composition Patterns and Power Series Reversion*; [Spitzer 1956](https://doi.org/10.1090/s0002-9947-1956-0079851-x), *A Combinatorial Lemma and Its Application to Probability Theory*; [Nakamigawa & Tokushige 2012](https://doi.org/10.1137/100796431), *Counting Lattice Paths via a New Cycle Lemma*; [Krattenthaler 2015](https://doi.org/10.1201/b18255-16), *Lattice Path Enumeration*


### 2D Cyclic Lemma and Generalized Łukasiewicz Excursions

`PaperLib.Combinatorics.LatticePath.CyclicLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/CyclicLemma.lean) · 14 public theorems · 7 definitions · 857 lines

Flags: 1 formalization caveat

General two-dimensional Cyclic Lemma (Dvoretzky–Motzkin / Spitzer / Raney) for finite lattice walks in `ℤ × ℤ` whose steps lie in an open half-plane and whose total displacement has coprime coordinates, together with its specialization to generalized Łukasiewicz walks ending at `(n, -1)`.

**Main declarations**

- `Combinatorics.walkTotalSum`, `Combinatorics.walkPartialSum`, `Combinatorics.latticeCross`, `Combinatorics.IsStrictlyAboveEndpoint`: total displacement, prefix sums, 2D cross product `y * n_x - x * n_y`, and strict half-plane positivity relative to the endpoint ray.
- `Combinatorics.existsUnique_rotate_isStrictlyAboveEndpoint`: the 2D Cyclic Lemma giving a unique cyclic rotation strictly above its endpoint vector.
- `Combinatorics.rotate_injective_of_coprime`, `Combinatorics.rotate_injective_of_map_coprime`: pairwise distinctness of all cyclic shifts of a walk (and of any list projecting to one).
- `Combinatorics.cycShiftIdx`, `Combinatorics.cycWalk`, `Combinatorics.cycList`, `Combinatorics.isStrictlyAboveEndpoint_cycWalk`, `Combinatorics.cycWalk_rotate`, `Combinatorics.cycList_rotate`, `Combinatorics.cycList_eq_self_of_isStrictlyAboveEndpoint`, `Combinatorics.card_cyclicFiber_eq_length`: canonical cyclic representative and fiber cardinality `t.length`.
- `Combinatorics.isCoprime_natCast_neg_one`, `Combinatorics.isStrictlyAboveEndpoint_iff_partialSum_snd_nonneg`, `Combinatorics.existsUnique_rotate_lukasiewiczExcursion`: specialization to generalized Łukasiewicz walks ending at `(n, -1)`.
- Sharpness witnesses: `Combinatorics.not_isStrictlyAboveEndpoint_rotate_of_not_coprime`, `Combinatorics.not_isStrictlyAboveEndpoint_rotate_of_not_halfPlane`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Two-dimensional cyclic lemma and generalized Lukasiewicz excursions. (33 declarations; Dvoretzky & Motzkin 1947; Spitzer 1956; Raney 1960; Dershowitz & Zaks 1990)

**Sources**: [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Dvoretzky & Motzkin 1947](https://doi.org/10.1215/s0012-7094-47-01423-3), *A problem of arrangements*; [Spitzer 1956](https://doi.org/10.1090/s0002-9947-1956-0079851-x), *A Combinatorial Lemma and Its Application to Probability Theory*; [Raney 1960](https://doi.org/10.1090/s0002-9947-1960-0114765-9), *Functional Composition Patterns and Power Series Reversion*; [Dershowitz & Zaks 1990](https://doi.org/10.1016/s0195-6698(13)80053-4), *The Cycle Lemma and Some Applications*


### Dispersed Dyck Paths and Central Binomial Generating Series

`PaperLib.Combinatorics.LatticePath.DispersedDyck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/DispersedDyck.lean) · 43 public theorems · 9 definitions · 716 lines

Combinatorial theory of dispersed Dyck paths and meanders (Motzkin paths whose level steps occur exclusively at height `0`), their right-endpoint recursive decompositions and Pascal-triangle enumeration, together with formal generating-series identities for central binomial coefficients, the inverse three-halves binomial series, and dispersed Dyck paths.

**Main declarations**

- `Combinatorics.MotzkinPath.IsDispersedDyck`, `Combinatorics.MotzkinPath.isDispersedDyck_iff`, `Combinatorics.MotzkinPath.instDecidableIsDispersedDyck`, `Combinatorics.MotzkinPath.isDispersedDyck_nil`, `Combinatorics.MotzkinPath.isDispersedDyck_cons`, `Combinatorics.MotzkinPath.isDispersedDyck_snoc`, `Combinatorics.MotzkinPath.isDispersedDyck_of_isDyck`, `Combinatorics.MotzkinPath.isDispersedDyck_reverse_iff`: dispersed Dyck predicate on `MotzkinPath` and its structural and reversal API.
- `Combinatorics.DispersedDyckMeander`, `Combinatorics.DispersedDyckPath`, `Combinatorics.DispersedDyckPath.reverseEquiv`, `Combinatorics.DispersedDyckMeander.equivSuccRightZero`, `Combinatorics.DispersedDyckMeander.equivSuccRightSucc`: dispersed Dyck meanders and paths, reversal equivalence, and right-endpoint recursive bijections.
- `Combinatorics.card_dispersedDyckMeander`, `Combinatorics.card_dispersedDyckPath`: exact Pascal-triangle enumeration `n.choose ((n - l) / 2)` (for `l ≤ n`) and `n.choose (n / 2)`.
- `PowerSeries.centralBinomSeries`, `PowerSeries.invThreeHalvesSeries`, `PowerSeries.dispersedDyckSeries`: generating series in `R⟦X⟧` over any semiring `R`.
- `PowerSeries.derivative_centralBinomSeries`, `PowerSeries.one_sub_four_mul_X_mul_centralBinomSeries_sq`, `PowerSeries.posSqrt_one_sub_four_mul_X_mul_centralBinomSeries`, `PowerSeries.one_sub_four_mul_X_mul_invThreeHalvesSeries`, `PowerSeries.posSqrt_one_sub_four_mul_X_pow_three_mul_invThreeHalvesSeries`, `PowerSeries.one_add_two_mul_X_mul_dispersedDyckSeries`, `PowerSeries.one_sub_two_mul_X_mul_one_add_two_mul_X_mul_dispersedDyckSeries`: formal algebraic and differential identities relating `centralBinomSeries`, `invThreeHalvesSeries`, `dispersedDyckSeries`, and `posSqrt`.
- `Combinatorics.exists_motzkinPath_height_one_not_isDispersedDyck`, `Combinatorics.card_dispersedDyckPath_four`, `Combinatorics.card_dispersedDyckMeander_three_one`, `Combinatorics.exists_dispersedDyckPath_one_not_isDyck`, `Combinatorics.coeff_two_invThreeHalvesSeries_int`, `Combinatorics.posSqrt_one_sub_four_mul_X_mul_centralBinomSeries_zmod_three`: concrete non-vacuity, positive-characteristic, and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Dispersed Dyck paths and meanders, recursive decompositions, and central binomial series. (43 declarations; Deutsch 1999; Banderier & Flajolet 2002; Donaghey & Shapiro 1977)

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Deutsch 1999](https://doi.org/10.1016/s0012-365x(98)00371-9), *Dyck path enumeration*; [Banderier & Flajolet 2002](https://doi.org/10.1016/s0304-3975(02)00007-5), *Basic analytic combinatorics of directed lattice paths*; [Donaghey & Shapiro 1977](https://doi.org/10.1016/0097-3165(77)90020-6), *Motzkin numbers*


### Motzkin and Dyck Excursion Area, First-Return Decomposition, and Enumerative Identifications

`PaperLib.Combinatorics.LatticePath.ExcursionArea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/ExcursionArea.lean) · 90 public theorems · 29 definitions · 1,196 lines

Step-displacement (`±1, 0`) sequence characterizations of Motzkin and Dyck excursions, canonical equivalence with Mathlib's `DyckWord`, path concatenation, height-lifting, elevation, first-return decompositions, exact Motzkin and Catalan factorial formulas, path area with its trapezoidal geometric identity, and first-return recurrences for `r`-th area power sums.

**Main declarations**

- `Combinatorics.MotzkinStep.delta`, `Combinatorics.MotzkinPath.height_succ_eq_add_delta`, `Combinatorics.MotzkinPath.height_eq_add_sum_delta`: signed step displacement `±1, 0` and prefix-sum height formula.
- `Combinatorics.IsMotzkinStepSeq`, `Combinatorics.MotzkinStepSeq`, `Combinatorics.motzkinPathEquivStepSeq`, `Combinatorics.IsDyckStepSeq`, `Combinatorics.DyckStepSeq`, `Combinatorics.dyckPathEquivStepSeq`: bijections between excursions and non-negative signed step sequences.
- `Combinatorics.dyckPathEquivDyckWord`, `Combinatorics.dyckPath_height_eq_count_U_sub_count_D`, `Combinatorics.card_dyckPath_zero`, `Combinatorics.catalan_mul_factorial_mul_factorial_succ`, `Combinatorics.catalan_cast_eq_factorial_div`: bijection between Dyck excursions and `DyckWord`, prefix-count height correspondence, and Catalan cardinality/factorial identities.
- `Combinatorics.MotzkinPath.cast`, `Combinatorics.MotzkinPath.append`, `Combinatorics.MotzkinPath.liftHeight`, `Combinatorics.MotzkinPath.elevate`, `Combinatorics.motzkinFirstReturnEquiv`, `Combinatorics.dyckFirstReturnEquiv`, `Combinatorics.card_motzkinPath_zero`, `Combinatorics.motzkin_cast_eq_sum_factorial_div`: path operations, first-return decompositions, and Motzkin cardinality/factorial identities.
- `Combinatorics.MotzkinPath.area`, `Combinatorics.MotzkinPath.sum_trapezoid_eq_area`, `Combinatorics.sum_dyckPath_area_pow_succ`, `Combinatorics.sum_motzkinPath_area_pow_succ`, `Combinatorics.exists_dyckPath_area_ne`, `Combinatorics.exists_motzkinPath_area_ne`: path area, trapezoidal geometric identity, area power-sum recurrences, and non-degeneracy witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Motzkin and Dyck excursion areas, first-return decompositions, and Dyck-word equivalences. (90 declarations; Deutsch 1999; Merlini, Rogers, Sprugnoli & Verri 1997; Donaghey & Shapiro 1977)

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Deutsch 1999](https://doi.org/10.1016/s0012-365x(98)00371-9), *Dyck path enumeration*; [Merlini, Rogers, Sprugnoli & Verri 1997](https://doi.org/10.4153/cjm-1997-015-x), *On Some Alternative Characterizations of Riordan Arrays*; [Donaghey & Shapiro 1977](https://doi.org/10.1016/0097-3165(77)90020-6), *Motzkin numbers*


### Dyck Unit Decompositions, Fine–Dyck Enumeration, and Deutsch's Determinant

`PaperLib.Combinatorics.LatticePath.FineDyck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/FineDyck.lean) · 38 public theorems · 15 definitions · 728 lines

Combinatorial and generating-function theory of Dyck-word unit decompositions, peak/valley statistics, Fine-number enumeration of height-`1`-peak-free Dyck paths, return-count generating series, and Deutsch's Fine–Catalan Hessenberg–Toeplitz determinant identity:

1. **Dyck unit decompositions, peaks, valleys, and return enumeration (`DyckWord.*`)**: Canonical unit decomposition `DyckWord.equivUnits`, primitivity `IsPrimitive`, height-`1` peaks (`HasShortUnit`, `hasShortUnit_iff_hasPeakOne`), height-`2` special peaks (`HasSpecialPeak`, `hasSpecialPeak_nest_iff`), height-`1` special valleys (`HasSpecialValley`), the Fine-number recurrence `two_mul_noShortDyckCount_add` and enumeration `card_noShortDyck_eq_fineNumber` for `noShortDyckCount`, and the return-count formal power series `powerSeries_dyckReturnCount` for `dyckReturnCount`.
2. **Deutsch's Fine–Catalan determinant (`Matrix.*`)**: `Matrix.det_unitHessenbergToeplitz_catalan_eq` and `Matrix.fineNumber_eq_det_unitHessenbergToeplitz_catalan` identifying the unit-superdiagonal Hessenberg–Toeplitz Catalan determinant with `(-1) ^ (n - 1) * PaperLib.Nat.fineNumber (n - 1)`.
3. **Concrete non-vacuity and sharpness witnesses**: Explicit `DyckWord` and `ℤ` matrix witnesses verifying `noShortDyckCount 3 = 2`, `dyckReturnCount 3 2 = 2`, `(-1) ^ 3 * det U_4(C) = 2`, and `(-1) ^ 1 * det U_2(C) = 0`.

**Main declarations**

- **Dyck units, peaks, valleys & return series (`DyckWord`)**: `fromUnits`, `equivUnits`, `semilength_fromUnits`, `IsPrimitive`, `isPrimitive_iff_exists_nest`, `HasShortUnit`, `hasShortUnit_iff_hasPeakOne`, `HasSpecialPeak`, `hasSpecialPeak_nest_iff`, `HasSpecialValley`, `noShortDyckCount`, `noShortDyckCount_zero`, `noShortDyckCount_one`, `two_mul_noShortDyckCount_add`, `card_noShortDyck_eq_fineNumber`, `dyckReturnCount`, `powerSeries_dyckReturnCount`.
- **Deutsch's Fine–Catalan determinant (`Matrix`)**: `det_unitHessenbergToeplitz_catalan_eq`, `fineNumber_eq_det_unitHessenbergToeplitz_catalan`.
- **Non-vacuity & sharpness witnesses**: `DyckWord.noShortDyckCount_two`, `DyckWord.noShortDyckCount_three`, `DyckWord.dyckReturnCount_three_two`, `DyckWord.exists_noShortDyck_three_witnesses`, `DyckWord.exists_specialPeak_and_specialValley_witnesses`, `DyckWord.exists_dyckReturn_three_two_witnesses`, `Matrix.det_unitHessenbergToeplitz_catalan_witness`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Dyck unit decompositions, Fine-number enumeration, and Hessenberg-Toeplitz determinants. (38 declarations; Deutsch & Shapiro 2001; Goy & Shattuck 2019; Goy & Shattuck 2023)

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Deutsch & Shapiro 2001](https://doi.org/10.1016/s0012-365x(01)00121-2), *A survey of the Fine numbers*; [Goy & Shattuck 2019](https://doi.org/10.1007/s12044-019-0513-9), *Determinant formulas of some Toeplitz-Hessenberg matrices with Catalan entries*; [Goy & Shattuck 2023](https://doi.org/10.15330/cmp.15.2.420-436), *Hessenberg-Toeplitz matrix determinants with Schröder and Fine number entries*


### Multivariate Flajolet Continued Fractions for Weighted Motzkin Paths

`PaperLib.Combinatorics.LatticePath.FlajoletFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/FlajoletFraction.lean) · 49 public theorems · 8 definitions · 1,100 lines

This module formalizes Flajolet's master continued-fraction theorem, the Goulden--Jackson--Viennot off-diagonal factorization, general substitution identities, and univariate power-series specializations in `MvPowerSeries FlajoletVar R` and `R⟦X⟧` over arbitrary commutative rings `R`.

**Main declarations**

- `Combinatorics.FlajoletVar`, `Combinatorics.MotzkinStep.flajoletDeg`, `Combinatorics.MotzkinPath.flajoletDeg`, `Combinatorics.MotzkinPath.weight3_X_eq_monomial`: indeterminate alphabet `(a_i, b_i, c_i)` and exact multi-index degree of weighted Motzkin paths.
- `Combinatorics.motzkinLevelMvSeries`, `Combinatorics.coeff_motzkinLevelMvSeries`, `Combinatorics.motzkinLevelMvSeries_self_mul_shift`, `Combinatorics.motzkinLevelMvSeries_self_eq_cfLimit`: multivariate generating series of level-`k → l` Motzkin paths and Flajolet's master continued-fraction theorem in `MvPowerSeries FlajoletVar R`.
- `Combinatorics.motzkinLevelMvSeries_recurrence_lt`, `Combinatorics.motzkinLevelMvSeries_recurrence_gt`, `Combinatorics.motzkinLevelMvSeries_eq_prod_of_le`, `Combinatorics.motzkinLevelMvSeries_eq_prod_of_ge`, `Combinatorics.motzkinLevelMvSeries_eq_prod`: multivariate off-diagonal recurrences and Goulden--Jackson--Viennot product formulas.
- `Combinatorics.flajoletSubst`, `Combinatorics.subst_motzkinLevelMvSeries_self`, `Combinatorics.subst_motzkinLevelMvSeries`, `Combinatorics.motzkinEvalSeries`, `Combinatorics.motzkinEvalSeries_self_eq_cfLimit`, `Combinatorics.motzkinEvalSeries_eq_prod`, `Combinatorics.coeff_inv_cfLimit_eq_sum_motzkinLevelWeightSum`, `Combinatorics.motzkinOneUpSeries`, `Combinatorics.motzkinOneUpSeries_self_eq_cfLimit`, `Combinatorics.motzkinOneUpSeries_eq_prod`, `Combinatorics.coeff_inv_cfLimit_eq_sum_motzkinWeightSum`: general multivariate substitution and univariate power-series specializations (both general `(A_i, B_i, C_i)` and `a_i = 1`).
- `Combinatorics.motzkinLevelWeightSum_catalan_witnesses`, `Combinatorics.motzkinLevelSeries_offdiag_witness`, `Combinatorics.motzkinLevelWeightSum_level_sharpness_witness`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Multivariate Flajolet continued fractions and off-diagonal factorization identities. (49 declarations; Flajolet 1980; Pétréolle, Sokal & Zhu 2023; Viennot 1985)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Flajolet 1980](https://doi.org/10.1016/0012-365x(80)90050-3), *Combinatorial aspects of continued fractions*; [Pétréolle, Sokal & Zhu 2023](https://doi.org/10.1090/memo/1450), *Lattice Paths and Branched Continued Fractions: An Infinite Sequence of Generalizations of the Stieltjes-Rogers and Thron-Rogers Polynomials, with Coefficientwise Hankel-Total Positivity*; [Viennot 1985](https://doi.org/10.1007/bfb0076539), *A combinatorial theory for general orthogonal polynomials with extensions and applications*


### Free Motzkin Paths, Prefix/Suffix Restrictions, and Signed Binomial Counts

`PaperLib.Combinatorics.LatticePath.FreeMotzkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/FreeMotzkin.lean) · 56 public theorems · 24 definitions · 1,429 lines

This module develops unconstrained ("free") Motzkin paths in $\mathbb{N} \times \mathbb{Z}$ built on `Combinatorics.MotzkinStep`, together with prefix/suffix restriction predicates, step-peeling and height-function bijections, totalized integer-indexed binomial and multinomial coefficients, and closed-form enumerations:

1. **Step height changes and free Motzkin paths**: `Combinatorics.MotzkinStep.dy`, `Combinatorics.MotzkinStep.ofDy?`, `Combinatorics.freeMotzkinEndHeight`, and `Combinatorics.FreeMotzkinPath` with constructive `DecidableEq`, `Fintype`, `height`, reversal involutions (`reverse`, `reverseNeg`), step-peeling (`consEquiv`, `snocEquiv`), and valid height-profile equivalence (`equivHeightFun`).
2. **Prefix/suffix restricted paths**: `Combinatorics.FreeMotzkinPath.IsRestricted` and `Combinatorics.FreeMotzkinPath.Restricted`, including reversal symmetry (`reverseEquiv`) and first/last step-peeling equivalences.
3. **Totalized signed binomial/multinomial coefficients and enumeration**: `Int.chooseZ` and `Int.multinomialZ`, the exact step-count fiber formula `Combinatorics.FreeMotzkinPath.card_filter_count_up_eq_multinomialZ`, full enumeration `Combinatorics.FreeMotzkinPath.card_eq_sum_multinomialZ`, and closed-form counts for prefix/suffix-restricted free Motzkin paths of type `(a + b, -b)`.

**Main declarations**

- `Combinatorics.MotzkinStep.dy`, `Combinatorics.MotzkinStep.ofDy?`, `Combinatorics.freeMotzkinEndHeight`, `Combinatorics.FreeMotzkinPath`, `Combinatorics.FreeMotzkinPath.height`, `Combinatorics.FreeMotzkinPath.equivHeightFun`.
- `Combinatorics.FreeMotzkinPath.IsRestricted`, `Combinatorics.FreeMotzkinPath.Restricted`, `Combinatorics.FreeMotzkinPath.Restricted.reverseEquiv`.
- `Int.chooseZ`, `Int.multinomialZ`, `Combinatorics.FreeMotzkinPath.card_eq_sum_multinomialZ`, `Combinatorics.FreeMotzkinPath.Restricted.card_prefix_up_eq_sum_multinomialZ`, `Combinatorics.FreeMotzkinPath.Restricted.card_prefix_up_suffix_down_eq_sum_chooseZ`, `Combinatorics.FreeMotzkinPath.Restricted.card_prefix_up_suffix_up_eq_sum_chooseZ`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Unconstrained free Motzkin paths, prefix/suffix restrictions, and signed trinomial counts. (57 declarations; Donaghey & Shapiro 1977; Banderier & Flajolet 2002)

**Sources**: [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Donaghey & Shapiro 1977](https://doi.org/10.1016/0097-3165(77)90020-6), *Motzkin numbers*; [Banderier & Flajolet 2002](https://doi.org/10.1016/s0304-3975(02)00007-5), *Basic analytic combinatorics of directed lattice paths*


### Generalized `m`-Dyck Paths

`PaperLib.Combinatorics.LatticePath.GenDyck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/GenDyck.lean) · 80 public theorems · 21 definitions · 950 lines

Foundational combinatorial theory of generalized `m`-Dyck lattice paths (`GenDyckPath m s j l`) of length `s` from starting height `j` to ending height `l`, taking rise steps `(+1)` and fall steps `(-m)` while keeping all intermediate prefix heights non-negative.

**Main declarations**

- `Combinatorics.GenDyckStep`, `Combinatorics.stepDelta`, `Combinatorics.stepDelta_rise`, `Combinatorics.stepDelta_fall`: two-element step alphabet `.rise` / `.fall` and signed height displacements `+1` and `-m`.
- `Combinatorics.GenDyckPath`, `Combinatorics.GenDyckPath.prefixSum`, `Combinatorics.GenDyckPath.height`, `Combinatorics.GenDyckPath.intCast_height`, `Combinatorics.GenDyckPath.height_succ`, `Combinatorics.GenDyckPath.height_succ_rise`, `Combinatorics.GenDyckPath.height_succ_fall`, `Combinatorics.GenDyckPath.le_height_of_step_fall`: path structure, decidable equality, finiteness, and exact height-profile API.
- `Combinatorics.GenDyckPath.empty`, `Combinatorics.GenDyckPath.singleRise`, `Combinatorics.GenDyckPath.singleFall`, `Combinatorics.GenDyckPath.cast`, `Combinatorics.GenDyckPath.append`, `Combinatorics.GenDyckPath.take`, `Combinatorics.GenDyckPath.drop`, `Combinatorics.GenDyckPath.repeatRise`, `Combinatorics.GenDyckPath.repeatFall`, `Combinatorics.GenDyckPath.shiftUp`, `Combinatorics.GenDyckPath.shiftDown`, `Combinatorics.GenDyckPath.append_injective_left`, `Combinatorics.GenDyckPath.append_injective_right`: structural path constructors and combinators.
- `Combinatorics.GenDyckPath.riseCount`, `Combinatorics.GenDyckPath.fallCount`, `Combinatorics.GenDyckPath.riseCount_add_fallCount`, `Combinatorics.GenDyckPath.intCast_riseCount_sub_mul_fallCount`, `Combinatorics.GenDyckPath.mul_add_one_fallCount_eq`, `Combinatorics.GenDyckPath.fallCount_le_div`: step-count balance identities and divisibility bounds.
- `Combinatorics.GenDyckPath.IsHeightBounded`, `Combinatorics.GenDyckPath.IsDescentBounded`, `Combinatorics.genDyckFinset`, `Combinatorics.mem_genDyckFinset_iff`, `Combinatorics.genDyckFinset_none_none`, `Combinatorics.card_genDyckFinset_mono_height`, `Combinatorics.card_genDyckFinset_mono_descent`, `Combinatorics.card_genDyckFinset_le_of_injOn`: height-bounded and descent-bounded path predicates and canonical finite sets.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Generalized m-Dyck step algebra, height bounds, and bounded path sets. (80 declarations; Rukavicka 2011; Mansour & Sun 2007; Hilton & Pedersen 1991)

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Rukavicka 2011](https://doi.org/10.37236/527), *On Generalized Dyck Paths*; [Mansour & Sun 2007](https://doi.org/10.1016/j.dam.2007.10.009), *Bell polynomials and k-generalized Dyck paths*; [Hilton & Pedersen 1991](https://doi.org/10.1007/bf03024089), *Catalan Numbers, Their Generalization, and Their Uses*


### Generalized `m`-Dyck Paths: Full-Path Closing and Descent Bounds

`PaperLib.Combinatorics.LatticePath.GenDyckDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/GenDyckDescent.lean) · 18 public theorems · 16 definitions · 1,338 lines

Flags: 1 formalization caveat

Full-path closing reductions for open height-bounded and descent-bounded generalized `m`-Dyck paths, explicit bijection between closed descent-bounded `m`-Dyck paths and bounded-step Łukasiewicz excursions, and the Lagrange–Bürmann saddle-point exponential bound separating descent-bounded paths from unconstrained `m`-Dyck paths.

**Main declarations**

- `Combinatorics.card_genDyckFinset_le_full`, `Combinatorics.card_genDyckFinset_le_full_unbounded`: full-path closing bounds reducing open height-bounded (and descent-bounded) generalized `m`-Dyck path counts to closed paths of length `t * (m + 1)` with `t ≤ (s + 4 * h) / (m + 1)`.
- `Combinatorics.phiPoly`, `Combinatorics.gammaConst`, `Combinatorics.existsUnique_saddle_phiPoly`, `Combinatorics.saddleTau`, `Combinatorics.alphaConst`: characteristic step polynomial $\phi_{m,d}(x) = \sum_{i=0}^d x^{mi}$, unconstrained growth base $\gamma_m = (m + 1)(1 + 1/m)^m$, unique positive saddle point $\tau_{m,d} \in (0, 1]$, and descent-bounded growth base $\alpha_{m,d} = (\phi'_{m,d}(\tau))^m$.
- `Combinatorics.card_genDyckFinset_closed_descent_le`, `Combinatorics.alphaConst_lt_gammaConst`, `Combinatorics.gammaConst_lt_mul_exp`: Lagrange–Bürmann saddle-point upper bound on closed descent-bounded `m`-Dyck paths and strict exponential growth-rate separation $\alpha_{m,d} < \gamma_m < (m + 1) e$.
- `Combinatorics.genDyckDescent_witness_one_two`, `Combinatorics.card_genDyckFinset_descent_lt_unbounded`: non-vacuity and separation witnesses at `m = 1, d = 2` and between descent-bounded and unconstrained closed paths.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Full-path closing reductions, descent-bounded Lukasiewicz excursions, and saddle-point bounds. (18 declarations; Banderier & Flajolet 2002; Mansour & Sun 2007; Rukavicka 2011)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Banderier & Flajolet 2002](https://doi.org/10.1016/s0304-3975(02)00007-5), *Basic analytic combinatorics of directed lattice paths*; [Mansour & Sun 2007](https://doi.org/10.1016/j.dam.2007.10.009), *Bell polynomials and k-generalized Dyck paths*; [Rukavicka 2011](https://doi.org/10.37236/527), *On Generalized Dyck Paths*


### Generalized `m`-Dyck Paths: Characteristic Roots and Height-Bounded Asymptotics

`PaperLib.Combinatorics.LatticePath.GenDyckHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/GenDyckHeight.lean) · 16 public theorems · 3 definitions · 1,076 lines

Flags: 1 formalization caveat

Smallest positive real roots `smallestCharPolyRoot m h` of `genDyckCharPoly m (h + 1)`, the corresponding exponential growth bases `betaConst m h = (smallestCharPolyRoot m h)⁻¹`, complex zero-freeness on the closed disc of radius `r_h`, the exponential upper bound `#(genDyckFinset m (t * (m + 1)) 0 0 (some h) none) ≤ c_b * (betaConst m h) ^ t`, uniform upper bounds `betaConst m h < (m + 1) * (1 + 1 / m) ^ m < (m + 1) * Real.exp 1`, and the Chebyshev closed form `betaConst 1 h = 4 * Real.cos (Real.pi / (h + 2)) ^ 2`.

**Main declarations**

- `Combinatorics.smallestCharPolyRoot`, `Combinatorics.smallestCharPolyRoot_def`, `Combinatorics.betaConst`, `Combinatorics.betaConst_def`, `Combinatorics.smallestCharPolyRoot_pos`, `Combinatorics.smallestCharPolyRoot_le_one`, `Combinatorics.eval_smallestCharPolyRoot`, `Combinatorics.pos_eval_of_lt_smallestCharPolyRoot`, `Combinatorics.one_le_betaConst`, `Combinatorics.betaConst_lt_gammaConst`, `Combinatorics.betaConst_lt_mul_exp`: smallest positive characteristic roots and growth bounds.
- `Combinatorics.exists_const_card_genDyckFinset_height_le`: exponential upper bound on closed `h`-height-bounded generalized `m`-Dyck paths.
- `Combinatorics.eval_genDyckCharPoly_one`, `Combinatorics.pos_eval_genDyckCharPoly_one_of_le_quarter`, `Combinatorics.betaConst_one`: Chebyshev trigonometric evaluation and `m = 1` closed form.
- `Combinatorics.genDyckCharPoly_one_two`, `Combinatorics.betaConst_one_one`, `Combinatorics.betaConst_one_two`: concrete non-vacuity and closed-form witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Smallest characteristic polynomial roots and exponential growth bounds for height-bounded m-Dyck paths. (16 declarations; Banderier & Flajolet 2002; Mansour & Sun 2007; Rukavicka 2011)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Banderier & Flajolet 2002](https://doi.org/10.1016/s0304-3975(02)00007-5), *Basic analytic combinatorics of directed lattice paths*; [Mansour & Sun 2007](https://doi.org/10.1016/j.dam.2007.10.009), *Bell polynomials and k-generalized Dyck paths*; [Rukavicka 2011](https://doi.org/10.37236/527), *On Generalized Dyck Paths*


### Generalized `m`-Dyck Paths: Characteristic Polynomials and Height Generating Series

`PaperLib.Combinatorics.LatticePath.GenDyckPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/GenDyckPoly.lean) · 10 public theorems · 10 definitions · 1,057 lines

Characteristic polynomials `genDyckCharPoly m h` and first-return generating series `genDyckHeightSeries m h` for height-bounded closed generalized `m`-Dyck paths, establishing the polynomial recurrence `genDyckCharPoly_succ`, the generating-series recurrence `genDyckHeightSeries_recurrence`, and the rational identity `P_{m, h + 1}(X) * R_h(X) = P_{m, h}(X)`.

**Main declarations**

- `Combinatorics.genDyckCharPoly`, `Combinatorics.genDyckCharPoly_eq_one_of_le`, `Combinatorics.coeff_zero_genDyckCharPoly`, `Combinatorics.constantCoeff_genDyckCharPoly`, `Combinatorics.genDyckCharPoly_succ`.
- `Combinatorics.genDyckHeightSeries`, `Combinatorics.genDyckHeightSeries_def`, `Combinatorics.instHasNonnegCoeffsGenDyckHeightSeries`, `Combinatorics.constantCoeff_genDyckHeightSeries`, `Combinatorics.genDyckHeightSeries_eq_one_of_lt`, `Combinatorics.genDyckHeightSeries_recurrence`, `Combinatorics.genDyckCharPoly_mul_genDyckHeightSeries`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Characteristic polynomials and first-return generating series for height-bounded m-Dyck paths. (10 declarations; Banderier & Flajolet 2002; Mansour & Sun 2007; Rukavicka 2011)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Banderier & Flajolet 2002](https://doi.org/10.1016/s0304-3975(02)00007-5), *Basic analytic combinatorics of directed lattice paths*; [Mansour & Sun 2007](https://doi.org/10.1016/j.dam.2007.10.009), *Bell polynomials and k-generalized Dyck paths*; [Rukavicka 2011](https://doi.org/10.37236/527), *On Generalized Dyck Paths*


### Integer-Slope Lattice Paths and Huq's Generalized Chung–Feller Theorem

`PaperLib.Combinatorics.LatticePath.IntegerSlope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/IntegerSlope.lean) · 38 public theorems · 13 definitions · 947 lines

Flags: 1 formalization caveat

Counting `(0, 1)`-step flaws with respect to the integer-slope boundary `y = b * x` on East–North lattice paths from `(0, 0)` to `(g, g * b)` (`b g : ℕ`), together with the cyclic-shift bijection proving Huq's generalized Chung–Feller equidistribution theorem: for every `k ≤ g * b`, the slice of paths with `k` step flaws has cardinality `(g * (b + 1)).choose g / (g * b + 1)`.

**Main declarations**

- `Combinatorics.isIntegerSlopeStepFlaw`, `Combinatorics.integerSlopeStepFlaws`, `Combinatorics.integerSlopeStepFlaws_nil`, `Combinatorics.integerSlopeStepFlaws_head_succ`, `Combinatorics.integerSlopeStepFlaws_append_singleton`, `Combinatorics.integerSlopeStepFlaws_le`, `Combinatorics.integerSlopeStepFlaws_le_mul`, `Combinatorics.integerSlopeStepFlaws_one_eq_staircaseFlaws`, `Combinatorics.IntegerSlopeFlawSlice`, `Combinatorics.integerSlopeFlawSliceOneEquivFlawSlice`.
- `Combinatorics.slopeElev`, `Combinatorics.shiftDropSteps`, `Combinatorics.shiftDrop`, `Combinatorics.insertTrueAt`, `Combinatorics.cyclicShiftEquiv`, `Combinatorics.ltSlope`, `Combinatorics.integerSlopeStepFlaws_shiftDrop`, `Combinatorics.rankShift`.
- `Combinatorics.mul_card_integerSlopeFlawSlice`, `Combinatorics.dvd_choose_of_integerSlope`, `Combinatorics.card_integerSlopeFlawSlice`, `Combinatorics.isEmpty_integerSlopeFlawSlice_of_lt`.
- `Combinatorics.exists_integerSlopeStepFlaws_eq_two_pointFlaws_ne`, `Combinatorics.card_integerSlopeFlawSlice_two_two_one`, `Combinatorics.isEmpty_integerSlopeFlawSlice_two_two_five`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Integer-slope step flaws and cyclic-shift bijections for generalized Chung-Feller equidistribution. (38 declarations; Eu, Fu & Yeh 2005; Ma & Yeh 2009; Woan 2001)

**Sources**: [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Eu, Fu & Yeh 2005](https://doi.org/10.1016/j.jcta.2004.11.016), *Refined Chung-Feller theorems for lattice paths*; [Ma & Yeh 2009](https://openalex.org/W3080542154), *Generalizations of Chung-Feller Theorems*; [Woan 2001](https://doi.org/10.1080/00029890.2001.11919785), *Uniform Partitions of Lattice Paths and Chung-Feller Generalizations*


### Jacobi Continued Fractions and Flajolet's Theorem

`PaperLib.Combinatorics.LatticePath.JFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/JFraction.lean) · 30 public theorems · 7 definitions · 705 lines

This module develops formal Jacobi-type continued fractions ($J$-fractions) in univariate formal power series rings `R⟦X⟧` over arbitrary commutative rings `R` and proves Flajolet's theorem identifying the ordinary generating series of weighted Motzkin paths from height `0` to height `0` with the formal $J$-fraction determined by the level- and down-step weights.

**Main declarations**

- `PowerSeries.jacobiFraction`, `PowerSeries.jacobiFraction_def`, `PowerSeries.constantCoeff_jacobiFraction`, `PowerSeries.isUnit_jacobiFraction`, `PowerSeries.jacobiFraction_congr`: formal Jacobi continued fraction `1 / (1 - γ 0 * X - lam 1 * X^2 / (1 - γ 1 * X - lam 2 * X^2 / ...))` built from `PowerSeries.cfLimit`, its unit/constant-term properties, and congruence for `k ≥ 1` down-weights.
- `PowerSeries.jacobiFraction_eq_inv`, `PowerSeries.mul_jacobiFraction_eq_one`, `PowerSeries.jacobiFraction_mul_eq_one`, `PowerSeries.eq_jacobiFraction_shift_of_recurrence`, `PowerSeries.eq_jacobiFraction_of_recurrence`, `PowerSeries.map_jacobiFraction`, `PowerSeries.jacobiFraction_eq_of_lam_eq_zero`, `PowerSeries.mul_jacobiFraction_eq_one_of_lam_eq_zero`, `PowerSeries.jacobiFraction_eq_of_lam_two_eq_zero`: shift-inverse recurrence, uniqueness for solutions of the $J$-fraction tail system, functoriality under `PowerSeries.map`, and explicit finite-depth truncation identities when `lam 1 = 0` or `lam 2 = 0`.
- `Combinatorics.motzkinSeries`, `Combinatorics.motzkinSeries_def`, `Combinatorics.coeff_motzkinSeries`, `Combinatorics.constantCoeff_motzkinSeries`, `Combinatorics.map_motzkinWeightSum`, `Combinatorics.map_motzkinSeries`: weighted Motzkin path generating series and ring-homomorphism functoriality.
- `Combinatorics.motzkinWeightSum_zero_zero_one`, `Combinatorics.motzkinWeightSum_zero_zero_succ_succ`, `Combinatorics.motzkinWeightSum_zero_zero_succ`, `Combinatorics.motzkinSeries_functional_eq`: first-return convolution recurrence for height-`0` to height-`0` weighted Motzkin paths and the resulting generating-series functional equation.
- `Combinatorics.motzkinSeries_eq_jacobiFraction`, `Combinatorics.coeff_jacobiFraction_eq_motzkinWeightSum`, `Combinatorics.coeff_jacobiFraction_zero`, `Combinatorics.coeff_jacobiFraction_one`, `Combinatorics.coeff_jacobiFraction_two`, `Combinatorics.coeff_jacobiFraction_three`, `Combinatorics.coeff_jacobiFraction_odd_of_forall_zero`, `Combinatorics.coeff_jacobiFraction_odd_of_gamma_zero`: Flajolet's $J$-fraction theorem, low-degree coefficient formulas, and Dyck odd-degree vanishing.

**Literature-linked results**

- *theorem, exact match* — Formalized theorems, structural lemmas, and equivalences for Formal Jacobi continued fractions and Flajolet's theorem for weighted Motzkin path series. (33 declarations; Flajolet 1980; Viennot 1985; Rogers 1907)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Flajolet 1980](https://doi.org/10.1016/0012-365x(80)90050-3), *Combinatorial aspects of continued fractions*; [Viennot 1985](https://doi.org/10.1007/bfb0076539), *A combinatorial theory for general orthogonal polynomials with extensions and applications*; [Rogers 1907](https://doi.org/10.1112/plms/s2-4.1.72), *On the Representation of Certain Asymptotic Series as Convergent Continued Fractions*


### Kreweras's Nonlinear-Boundary Lattice-Path Determinant

`PaperLib.Combinatorics.LatticePath.Kreweras` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/Kreweras.lean) · 28 public theorems · 8 definitions · 694 lines

Develops truncated integer binomial coefficients `Int.posChoose`, their Pascal difference and telescoping hockey-stick summation identities over `ℤ`, Kreweras's upper-Hessenberg matrix `Combinatorics.krewerasMatrix`, and Kreweras's (1965) determinant formula enumerating both bounded weakly increasing integer tuples and height-bounded East--North lattice paths on `ℤ × ℤ` between arbitrary weakly increasing lower and upper boundaries.

**Main declarations**

- `Int.posChoose`, `Int.posChoose_add_one_sub_posChoose`, `Int.sum_Icc_posChoose`, `Int.sum_Icc_posChoose_zero`: truncated integer binomial coefficients and their Pascal difference and interval hockey-stick identities.
- `Combinatorics.krewerasMatrix`, `Combinatorics.isUpperHessenberg_krewerasMatrix`, `Combinatorics.krewerasMatrix_subdiag_eq_one`, `Combinatorics.submatrix_castLE_krewerasMatrix`: Kreweras matrices, normalized upper-Hessenberg structure, and leading principal submatrices.
- `Combinatorics.BoundedMonotoneTuple`, `PaperLib.CylindricPartition.LatticePath.IsHeightBounded`, `Combinatorics.BoundedLatticePath`, `Combinatorics.boundedLatticePathEquivMonotone`: bounded monotone `n`-tuples, height-bounded East--North lattice paths, and their canonical bijection via East-step heights.
- `Combinatorics.card_boundedMonotoneTuple_eq_det_krewerasMatrix`, `Combinatorics.one_le_det_krewerasMatrix`, `Combinatorics.card_boundedLatticePath_eq_det_krewerasMatrix`: Kreweras's nonlinear-boundary lattice-path determinant theorem.
- `Combinatorics.det_krewerasMatrix_eq_zero_of_lt`, `Combinatorics.exists_kreweras_witness_fin_two`, `Combinatorics.exists_not_monotone_lower_det_ne_card`, `Combinatorics.exists_not_le_det_eq_zero`: non-vacuity and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Truncated integer binomials and Kreweras's nonlinear-boundary lattice-path determinant. (28 declarations; Kreweras 1965; Krattenthaler 2015; Gessel & Viennot 1985)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Kreweras 1965](https://openalex.org/W621515157), *Sur une classe de problèmes de dénombrement liés au treillis des partitions des entiers*; [Krattenthaler 2015](https://doi.org/10.1201/b18255-16), *Lattice Path Enumeration*; [Gessel & Viennot 1985](https://doi.org/10.1016/0001-8708(85)90121-5), *Binomial determinants, paths, and hook length formulae*


### Motzkin Paths, Dyck Paths, and the Flajolet–Viennot Moment Theorem

`PaperLib.Combinatorics.LatticePath.Motzkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/Motzkin.lean) · 69 public theorems · 20 definitions · 921 lines

General theory of weighted Motzkin and Dyck lattice paths in `ℕ × ℕ` over commutative semirings and the Flajolet–Viennot orthogonal polynomial moment theorem over commutative rings and fields.

**Main declarations**

- `Combinatorics.MotzkinStep`, `Combinatorics.MotzkinStep.nextHeight?`, `Combinatorics.MotzkinStep.prevHeight?`, `Combinatorics.MotzkinStep.reverse`, `Combinatorics.MotzkinStep.weight`: elementary lattice steps `(1, 1)`, `(1, 0)`, `(1, -1)`, height transitions, step reversal, and step weights.
- `Combinatorics.MotzkinPath`, `Combinatorics.MotzkinPath.step`, `Combinatorics.MotzkinPath.height`, `Combinatorics.MotzkinPath.weight`, `Combinatorics.MotzkinPath.IsDyck`, `Combinatorics.DyckPath`: length-`p` non-negative lattice paths from height `j` to `l` and level-step-free Dyck paths.
- `Combinatorics.motzkinWeightSum`, `Combinatorics.motzkinWeightSum_zero`, `Combinatorics.motzkinWeightSum_succ_left`, `Combinatorics.motzkinWeightSum_succ_right`, `Combinatorics.motzkinWeightSum_zero_left`, `Combinatorics.motzkinWeightSum_zero_left_of_odd`, `Combinatorics.motzkinWeightSum_symm`: weighted path sums, boundary/step recurrences, Dyck parity vanishing, and reversal symmetry.
- `Combinatorics.linearMap_X_pow_mul_poly_eq_motzkinWeightSum`, `Combinatorics.linearMap_X_pow_mul_sq_eq_motzkinWeightSum`, `Combinatorics.linearMap_X_pow_mul_sq_div_eq_motzkinWeightSum`, `Combinatorics.sum_linearMap_X_pow_mul_sq_div`: Flajolet–Viennot moment identities for monic orthogonal polynomials satisfying a three-term recurrence.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Weighted Motzkin and Dyck paths and the Flajolet-Viennot orthogonal polynomial moment theorem. (71 declarations; Flajolet 1980; Viennot 1985; Donaghey & Shapiro 1977)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Flajolet 1980](https://doi.org/10.1016/0012-365x(80)90050-3), *Combinatorial aspects of continued fractions*; [Viennot 1985](https://doi.org/10.1007/bfb0076539), *A combinatorial theory for general orthogonal polynomials with extensions and applications*; [Donaghey & Shapiro 1977](https://doi.org/10.1016/0097-3165(77)90020-6), *Motzkin numbers*


### Level-Bounded Three-Weight Motzkin Paths and Univariate Flajolet Fractions

`PaperLib.Combinatorics.LatticePath.MotzkinLevelDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/MotzkinLevelDecomposition.lean) · 70 public theorems · 16 definitions · 974 lines

Three-weight Motzkin paths `(a, b, c)` at level `k → l` on `Combinatorics.MotzkinPath`, Flajolet's continued-fraction master identity, and the Goulden--Jackson--Viennot off-diagonal factorization in univariate formal power series rings `R⟦X⟧`.

**Main declarations**

- `Combinatorics.MotzkinStep.weight3`, `Combinatorics.MotzkinPath.weight3`, `Combinatorics.MotzkinPath.IsLevelAt`, `Combinatorics.MotzkinLevelPath`, `Combinatorics.motzkinLevelPathEquiv`, `Combinatorics.MotzkinPath.IsIrredLevel`, `Combinatorics.irredLevelSuccSuccEquiv`: three-weight level paths, vertical shifts, and irreducible level-`k` decomposition.
- `Combinatorics.motzkinLevelAboveWeightSum`, `Combinatorics.motzkinLevelWeightSum`, `Combinatorics.motzkinIrredWeightSum`: level-bounded weighted sums, step recurrences, first-drop decomposition, and reversal symmetry.
- `Combinatorics.motzkinLevelSeries`, `Combinatorics.motzkinIrredSeries`, `Combinatorics.motzkinLevelSeries_self_eq_cfLimit`, `Combinatorics.motzkinLevelSeries_recurrence_lt`, `Combinatorics.motzkinLevelSeries_recurrence_gt`, `Combinatorics.motzkinLevelSeries_eq_prod`: generating series in `R⟦X⟧`, Flajolet's master theorem, and off-diagonal factorization.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Level-bounded three-weight Motzkin paths and univariate Flajolet continued-fraction decompositions. (70 declarations; Flajolet 1980; Pétréolle, Sokal & Zhu 2023; Viennot 1985)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Flajolet 1980](https://doi.org/10.1016/0012-365x(80)90050-3), *Combinatorial aspects of continued fractions*; [Pétréolle, Sokal & Zhu 2023](https://doi.org/10.1090/memo/1450), *Lattice Paths and Branched Continued Fractions: An Infinite Sequence of Generalizations of the Stieltjes-Rogers and Thron-Rogers Polynomials, with Coefficientwise Hankel-Total Positivity*; [Viennot 1985](https://doi.org/10.1007/bfb0076539), *A combinatorial theory for general orthogonal polynomials with extensions and applications*


### Non-Intersecting Pairs of East–North Lattice Paths

`PaperLib.Combinatorics.LatticePath.NonIntersectingPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/NonIntersectingPair.lean) · 43 public theorems · 18 definitions · 1,343 lines

Binomial enumeration, integer-indexed binomial coefficients, `180°` path reversal, the two-path Lindström–Gessel–Viennot determinant on `PaperLib.CylindricPartition.LatticePath`, and the Gessel–Goddard–Shur–Wilf–Yen (1996, Theorem 2) exact formulas for pairs of East–North lattice paths meeting only at a shared start, only at a shared end, or only at both endpoints.

**Main declarations**

- `Combinatorics.chooseZ`, `Combinatorics.chooseZ_def`, `Combinatorics.chooseZ_of_nonneg`, `Combinatorics.chooseZ_of_neg`, `Combinatorics.chooseZ_natCast`, `Combinatorics.chooseZ_eq_zero_of_gt`: integer-indexed binomial helper vanishing for negative or out-of-range indices.
- `Combinatorics.card_latticePath`, `Combinatorics.card_latticePath_of_le`, `Combinatorics.card_latticePath_eq_chooseZ`: exact binomial count of East–North lattice paths between arbitrary grid points `A, E : ℤ × ℤ`.
- `Combinatorics.rotatePath180Equiv`, `Combinatorics.rotatePath180Equiv_steps`, `Combinatorics.rotatePath180Equiv_symm_steps`, `Combinatorics.rotatePath180Equiv_vertex`, `Combinatorics.mem_rotatePath180Equiv_vertices`: `180°` path-reversal equivalence `LatticePath A E ≃ LatticePath (-E) (-A)`.
- `Combinatorics.disjointLatticePathPairs`, `Combinatorics.card_disjointLatticePathPairs_add`, `Combinatorics.card_latticePath_cross_le`, `Combinatorics.card_disjointLatticePathPairs_eq_sub`: the two-path Lindström–Gessel–Viennot determinant proved by a canonical first-intersection tail-swapping involution.
- `Combinatorics.outMeetingPairs`, `Combinatorics.outMeetingPairCount`, `Combinatorics.inMeetingPairs`, `Combinatorics.inMeetingPairCount`, `Combinatorics.endpointOnlyPairs`, `Combinatorics.endpointOnlyPairCount`, `Combinatorics.mul_outMeetingPairCount_eq`, `Combinatorics.dvd_mul_choose_outMeeting`, `Combinatorics.outMeetingPairCount_eq_rat`, `Combinatorics.mul_inMeetingPairCount_eq`, `Combinatorics.inMeetingPairCount_eq_rat`, `Combinatorics.mul_endpointOnlyPairCount_eq`, `Combinatorics.endpointOnlyPairCount_eq_rat`, `Combinatorics.endpointOnlyPairCount_eq_zero_of_edge`: exact enumeration of lattice-path pairs meeting only at a shared start, shared end, or both endpoints.
- `Combinatorics.outMeetingPairCount_origin_example`, `Combinatorics.inMeetingPairCount_example`, `Combinatorics.endpointOnlyPairCount_example`: concrete small-grid witnesses.

**Literature-linked results**

- *theorem, exact match* — Formalized theorems, structural lemmas, and equivalences for Two-path Lindstrom-Gessel-Viennot determinant and Gessel-Goddard-Shur-Wilf-Yen pair-intersection formulas. (43 declarations; Gessel, Goddard, Shur et al. 1996; Gessel & Viennot 1985; Lindström 1973)

**Sources**: [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Gessel, Goddard, Shur et al. 1996](https://doi.org/10.1006/jcta.1996.0047), *Counting Pairs of Lattice Paths by Intersections*; [Gessel & Viennot 1985](https://doi.org/10.1016/0001-8708(85)90121-5), *Binomial determinants, paths, and hook length formulae*; [Lindström 1973](https://doi.org/10.1112/blms/5.1.85), *On the Vector Representations of Induced Matroids*


### Cyclic Shifts and Raney's Cycle Lemma

`PaperLib.Combinatorics.LatticePath.Raney` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/Raney.lean) · 22 public theorems · 4 definitions · 608 lines

Cyclic index shifts via `finCycle : Fin m → Equiv.Perm (Fin m)` and inclusive prefix sums `finPrefixSum`, Raney's Cycle Lemma (`existsUnique_finCycle_finPrefixSum_pos`, `raneyShift`, and `existsUnique_rotate_sum_take_pos`) characterizing the unique cyclic shift with strictly positive partial sums for integer tuples of total sum `1` (Graham–Knuth–Patashnik, *Concrete Mathematics*, §7.5, p. 359), the orbit-enumeration bijection `raneyActionEquiv` and `Finset` cardinality formula `mul_card_filter_finPrefixSum_pos`, and concrete non-vacuity and hypothesis-sharpness witnesses.

**Main declarations**

- `Combinatorics.val_finCycle_apply`, `Combinatorics.finCycle_zero`, `Combinatorics.finCycle_trans`, `Combinatorics.finCycle_symm`, `Combinatorics.finCycle_injective`, `Combinatorics.ofFn_comp_finCycle`: explicit coordinate formula, group laws, injectivity, and `List.rotate` bridge for `finCycle`.
- `Combinatorics.finPrefixSum`, `Combinatorics.finPrefixSum_def`, `Combinatorics.finPrefixSum_zero`, `Combinatorics.finPrefixSum_castSucc_succ`, `Combinatorics.finPrefixSum_last`, `Combinatorics.sum_take_ofFn_succ`: inclusive prefix sums on `Fin m → M`, boundary/step recurrences, and `List.take` bridge.
- `Combinatorics.existsUnique_finCycle_finPrefixSum_pos`, `Combinatorics.raneyShift`, `Combinatorics.raneyShift_spec`, `Combinatorics.eq_raneyShift_iff`, `Combinatorics.raneyShift_comp_finCycle`, `Combinatorics.existsUnique_rotate_sum_take_pos`: Raney's Cycle Lemma on `Fin m → ℤ` and `List ℤ`, together with the computable canonical shift `raneyShift` and its equivariance law.
- `Combinatorics.raneyActionEquiv`, `Combinatorics.raneyActionEquiv_apply`, `Combinatorics.raneyActionEquiv_symm_apply_fst_val`, `Combinatorics.raneyActionEquiv_symm_apply_snd`, `Combinatorics.mul_card_filter_finPrefixSum_pos`: cyclic shift orbit decomposition and `Finset` quotient enumeration corollary.
- `Combinatorics.raneyShift_vec_four`, `Combinatorics.finPrefixSum_vec_four_comp_finCycle`, `Combinatorics.exists_ne_finCycle_finPrefixSum_pos_of_sum_eq_two`, `Combinatorics.exists_ne_finCycle_finPrefixSum_pos_rat`: concrete `m = 4` witness and sharpness of the unit-sum and integrality hypotheses.

**Literature-linked results**

- *theorem, exact match* — Formalized theorems, structural lemmas, and equivalences for Cyclic index shifts and Raney's cycle lemma for integer sequences summing to one. (24 declarations; Raney 1960; Dershowitz & Zaks 1990)

**Sources**: [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Raney 1960](https://doi.org/10.1090/s0002-9947-1960-0114765-9), *Functional Composition Patterns and Power Series Reversion*; [Dershowitz & Zaks 1990](https://doi.org/10.1016/s0195-6698(13)80053-4), *The Cycle Lemma and Some Applications*


### Rational-Slope Dyck Paths, Raney's Cycle Lemma, and Bizley's Formula

`PaperLib.Combinatorics.LatticePath.RationalDyck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/RationalDyck.lean) · 19 public theorems · 15 definitions · 1,087 lines

Develops East--North lattice paths on `ℤ × ℤ` staying weakly below a rational line `y = (r / m) x`, their Kreweras determinant formula, Raney's cycle lemma for integral slopes `m = 1` (yielding Fuss--Catalan and Catalan enumeration), and Bizley's (1954) partition-sum formula for coprime rational slopes `(m, r)`.

**Main declarations and source correspondence**

- tex`, Section `\label{rdyck:sec-rational-dyck}`:
- `\label{rdyck:def-stays-below-slope}`: `PaperLib.CylindricPartition.LatticePath.StaysBelowSlope`, `staysBelowSlope_iff_rat`, `staysBelowSlope_iff_eastHeight`.
- `\label{rdyck:def-rational-dyck-path}`: `Combinatorics.RationalSlopePath`, `Combinatorics.RationalDyckPath`, `Combinatorics.rationalDyckPathEquivMonotone`, `Combinatorics.card_rationalDyckPath_zero`, `Combinatorics.card_rationalDyckPath_eq_det_krewerasMatrix`.
- `\label{rdyck:thm-raney-fuss-catalan}`: `Combinatorics.mul_card_rationalDyckPath_one_eq_choose`, `Combinatorics.card_rationalDyckPath_one_eq_fussCatalan`, `Combinatorics.card_rationalDyckPath_one_one_eq_catalan`.
- `\label{rdyck:def-bizley-sum}`: `Combinatorics.bizleyTerm`, `Combinatorics.bizleySum`, `Combinatorics.bizleySum_zero`, `Combinatorics.bizleySum_one`, `Combinatorics.bizleySum_eq_weightedFinsuppAntidiag`.
- `\label{rdyck:thm-bizley-recurrence}`: `Combinatorics.mul_card_rationalDyckPath_eq_sum`.
- `\label{rdyck:thm-bizley-formula}`: `Combinatorics.card_rationalDyckPath_eq_bizleySum`.
- `\label{rdyck:prop-rational-dyck-witnesses}`: `Combinatorics.card_rationalDyckPath_two_three_two`, `Combinatorics.exists_not_coprime_bizleySum_ne_card`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Rational-slope Dyck paths, Kreweras determinants, Fuss-Catalan enumeration, and Bizley's formula. (19 declarations; Bizley 1954; Raney 1960; Kreweras 1965)

**Sources**: [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Bizley 1954](https://doi.org/10.1017/s002026810005424x), *Derivation of a New Formula for the Number of Minimal Lattice Paths From (0,0) to (km,kn) Having Just t Contacts with the Line my=nx and Having No Points Above This Line; and a Proof of Grossman's Formula for the Number of Paths Which May Touch But Do Not Rise Above This Line*; [Raney 1960](https://doi.org/10.1090/s0002-9947-1960-0114765-9), *Functional Composition Patterns and Power Series Reversion*; [Kreweras 1965](https://openalex.org/W621515157), *Sur une classe de problèmes de dénombrement liés au treillis des partitions des entiers*


### Rational-Slope Lattice Paths and the Cycle Lemma

`PaperLib.Combinatorics.LatticePath.RationalSlope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/RationalSlope.lean) · 60 public theorems · 12 definitions · 1,008 lines

Elevation geometry, flaw counts, non-terminal and interior boundary point counts, subdiagonal and primitive subdiagonal lattice paths from `(0, 0)` to `(g * a, g * b)`, and the cyclic-shift weighted identity (rational-slope cycle lemma) yielding the rational Catalan count in the coprime case.

**Main declarations**

- `Combinatorics.pointElevation`, `Combinatorics.pointElevation_def`, `Combinatorics.pointElevation_eq_zero_iff_of_coprime`, `Combinatorics.pointElevation_eq_zero_iff_nat_of_coprime`, `Combinatorics.pointElevation_eq_zero_iff_nat_of_nonneg`, `Combinatorics.pointElevation_vertex_eq_zero_iff_of_coprime`: signed rational-slope elevation `v.2 * a - v.1 * b` and coprime boundary lattice-point characterization.
- `Combinatorics.flawIndices`, `Combinatorics.flawCount`, `Combinatorics.boundaryIndices`, `Combinatorics.nonTermBPCount`, `Combinatorics.interiorBPCount`, `Combinatorics.IsSubdiagonal`, `Combinatorics.IsPrimitiveSubdiagonal`, `Combinatorics.HasMaxFlaws`: flaw/boundary indices, decidable subdiagonal/primitive/max-flaw predicates, and exact boundary/flaw characterizations.
- `Combinatorics.rotatePath`, `Combinatorics.rotateEquiv`, `Combinatorics.maxElevationIndices`, `Combinatorics.pointElevation_vertex_rotatePath`, `Combinatorics.isSubdiagonal_rotatePath_iff`, `Combinatorics.nonTermBPCount_rotatePath_of_mem_max`, `Combinatorics.sum_inv_nonTermBPCount_subdiagonal`, `Combinatorics.card_subdiagonal_coprime_rat`, `Combinatorics.dvd_choose_of_coprime`, `Combinatorics.card_subdiagonal_coprime`: cyclic shift bijection, argmax characterization, rational-slope cycle identity, and coprime rational Catalan count.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Rational-slope elevation geometry, boundary lattice points, and the rational-slope cycle lemma. (60 declarations; Bizley 1954; Dershowitz & Zaks 1990; Dvoretzky & Motzkin 1947)

**Sources**: [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bizley 1954](https://doi.org/10.1017/s002026810005424x), *Derivation of a New Formula for the Number of Minimal Lattice Paths From (0,0) to (km,kn) Having Just t Contacts with the Line my=nx and Having No Points Above This Line; and a Proof of Grossman's Formula for the Number of Paths Which May Touch But Do Not Rise Above This Line*; [Dershowitz & Zaks 1990](https://doi.org/10.1016/s0195-6698(13)80053-4), *The Cycle Lemma and Some Applications*; [Dvoretzky & Motzkin 1947](https://doi.org/10.1215/s0012-7094-47-01423-3), *A problem of arrangements*


### Unrestricted Step Paths, Extrema Splittings, and André's Reflection Principle

`PaperLib.Combinatorics.LatticePath.Reflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/Reflection.lean) · 102 public theorems · 16 definitions · 1,257 lines

Prefix height extrema (`minPrefixHeight` and `maxPrefixHeight`) on `List DyckStep`, unrestricted `{U, D}` step paths `StepPath a b` and their binomial enumeration, canonical leftmost and rightmost minimum-height splittings with master mirror-factor decomposition equivalences on marked Dyck lists, André's lower and upper reflection equivalences with strict ballot-type subtraction identities, and concrete non-vacuity and sharpness witnesses.

**Main declarations**

- `Combinatorics.minPrefixHeight`, `Combinatorics.maxPrefixHeight`, `Combinatorics.minPrefixHeight_append`, `Combinatorics.maxPrefixHeight_append`, `Combinatorics.le_minPrefixHeight_iff`, `Combinatorics.maxPrefixHeight_le_iff`, `Combinatorics.minPrefixHeight_le_iff_exists`, `Combinatorics.le_maxPrefixHeight_iff_exists`, `Combinatorics.minPrefixHeight_mirrorList`, `Combinatorics.maxPrefixHeight_mirrorList`, `Combinatorics.isDyckList_iff_minPrefixHeight`, `Combinatorics.isNegDyckList_iff_maxPrefixHeight`.
- `Combinatorics.StepPath`, `Combinatorics.instFintypeStepPath`, `Combinatorics.stepPathEquivMountainLatticePath`, `Combinatorics.card_stepPath_of_add_eq`, `Combinatorics.card_stepPath_of_add_eq_down`, `Combinatorics.card_stepPath`, `Combinatorics.card_stepPath_eq_choose_down`, `Combinatorics.card_stepPath_eq_choose_up`, `Combinatorics.mirrorStepPathEquiv`, `Combinatorics.flipStepPathEquiv`, `Combinatorics.dyckWordSemilengthEquivStepPath`.
- `Combinatorics.splitLeftmostMin`, `Combinatorics.splitLeftmostMin_eq_of_spec`, `Combinatorics.exists_eq_append_D_of_minPrefixHeight_lt_zero`, `Combinatorics.splitRightmostMin`, `Combinatorics.splitRightmostMin_eq_of_spec`, `Combinatorics.markedFactorLeftmostMinEquiv`, `Combinatorics.markedFactorRightmostMinEquiv`.
- `Combinatorics.reflectFrom`, `Combinatorics.reflectAfterHit`, `Combinatorics.reflectBelowEquiv`, `Combinatorics.reflectAboveEquiv`, `Combinatorics.card_stepPath_minPrefixHeight_le`, `Combinatorics.card_stepPath_lt_minPrefixHeight`, `Combinatorics.card_stepPath_le_minPrefixHeight`, `Combinatorics.card_stepPath_le_maxPrefixHeight`, `Combinatorics.card_stepPath_maxPrefixHeight_lt`, `Combinatorics.card_stepPath_maxPrefixHeight_le`.
- `Combinatorics.card_stepPath_four_two_minPrefixHeight_le_neg_one`, `Combinatorics.card_stepPath_four_zero_neg_one_le_minPrefixHeight`, `Combinatorics.exists_stepPath_four_two_minPrefixHeight_le_neg_one`, `Combinatorics.isEmpty_stepPath_four_one`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Prefix height extrema splittings and Andre's reflection principle on step paths. (102 declarations; Renault 2007; Callan 1995)

**Sources**: [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Renault 2007](https://doi.org/10.1080/0025570x.2007.11953509), *Four Proofs of the Ballot Theorem*; [Callan 1995](https://doi.org/10.1080/07468342.1995.11973695), *Pair Them Up! A Visual Approach to the Chung-Feller Theorem*


### 180-Degree Lattice-Path Reversal and Diagonal Primitive Catalan Enumeration

`PaperLib.Combinatorics.LatticePath.Reversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/Reversal.lean) · 22 public theorems · 4 definitions · 440 lines

180-degree step reversal around the midpoint of `(A, E)`, negating vertex elevations for paths from `(0, 0)` to `E` and giving an explicit bijection between primitive subdiagonal paths and maximum-flaw paths, together with the `a = b = 1` Catalan specialization `catalan (g - 1)`.

**Main declarations**

- `Combinatorics.reversePath`, `Combinatorics.reverseEquiv`, `Combinatorics.vertex_reversePath`, `Combinatorics.pointElevation_vertex_reversePath`, `Combinatorics.isPrimitiveSubdiagonal_iff_hasMaxFlaws_reversePath`, `Combinatorics.isPrimitiveSubdiagonal_iff_flawCount_reversePath`, `Combinatorics.primitiveReverseEquiv`, `Combinatorics.card_primitiveSubdiagonal_eq_card_hasMaxFlaws`, `Combinatorics.card_primitiveSubdiagonal_eq_card_maxFlawCount`.
- `Combinatorics.primitiveSubdiagonalDiagEquiv`, `Combinatorics.card_primitiveSubdiagonal_diag`, `Combinatorics.card_primitiveSubdiagonal_mul_one`, `Combinatorics.card_hasMaxFlaws_diag`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Step reversal duality between primitive subdiagonal and maximal-flaw lattice paths. (29 declarations; Bizley 1954; Eu, Fu & Yeh 2005)

**Sources**: [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Bizley 1954](https://doi.org/10.1017/s002026810005424x), *Derivation of a New Formula for the Number of Minimal Lattice Paths From (0,0) to (km,kn) Having Just t Contacts with the Line my=nx and Having No Points Above This Line; and a Proof of Grossman's Formula for the Number of Paths Which May Touch But Do Not Rise Above This Line*; [Eu, Fu & Yeh 2005](https://doi.org/10.1016/j.jcta.2004.11.016), *Refined Chung-Feller theorems for lattice paths*


### Schröder Lattice Paths, Closed Forms, Three-Term Recurrence, and Pascal Matrices

`PaperLib.Combinatorics.LatticePath.Schroder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/Schroder.lean) · 16 public theorems · 6 definitions · 934 lines

This module builds on `PaperLib.Combinatorics.LatticePath.Subdiagonal` to establish:

1. **Diagonal-insertion expansion and Schröder path identification**:
- `Combinatorics.card_subdiagDelannoyPaths_eq_sum_choose_mul_subdiagRect`: `R(p, q) = ∑ r ≤ q, (p + q - r).choose r * C(p - r, q - r)` for `q ≤ p`.
- `Combinatorics.cast_card_subdiagDelannoyPaths_eq_sum_trinomial`: `R(p, q) = ∑ r ≤ q, ((p - q + 1) / (p - r + 1)) *` `PaperLib.Nat.trinomial (p + q - r) (p - r) (q - r)`.
- `Combinatorics.card_subdiagDelannoyPaths_diag_eq_largeSchroder`: first-return bijection proving `(subdiagDelannoyPaths n n).card = Nat.largeSchroder n`.
2. **Closed forms and three-term P-recurrence for `Nat.largeSchroder`**:
- `Nat.largeSchroder_eq_sum_trinomial_div` and `Nat.largeSchroder_eq_two_pow_add_sum`.
- `Nat.largeSchroder_three_term_recurrence`: `(n + 3) * S_{n + 2} + n * S_n = 3 * (2 * n + 3) * S_{n + 1}` (and `ℤ` subtraction form `Nat.largeSchroder_three_term_recurrence_int`).
3. **Lower-triangular Pascal matrix factorizations**:
- `Matrix.pascal`, `Matrix.pascal_mul_transpose`, and `Matrix.pascal_mul_diagonal_mul_transpose`.

**Main declarations**

- `Combinatorics.card_subdiagDelannoyPaths_eq_sum_choose_mul_subdiagRect`, `Combinatorics.cast_card_subdiagDelannoyPaths_eq_sum_trinomial`, `Combinatorics.card_subdiagDelannoyPaths_diag_eq_largeSchroder`
- `Nat.largeSchroder_eq_sum_trinomial_div`, `Nat.largeSchroder_eq_two_pow_add_sum`, `Nat.largeSchroder_three_term_recurrence`, `Nat.largeSchroder_three_term_recurrence_int`
- `Matrix.pascal`, `Matrix.pascal_def`, `Matrix.pascal_apply`, `Matrix.pascal_apply_eq_zero_of_lt`, `Matrix.pascal_diag`, `Matrix.pascal_map`, `Matrix.pascal_mul_transpose`, `Matrix.pascal_mul_diagonal_mul_transpose`
- `Combinatorics.subdiag_path_witnesses`, `Matrix.pascal_matrix_witness_int`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Subdiagonal Delannoy paths, large Schroder closed forms, three-term recurrences, and Pascal matrices. (16 declarations; Banderier & Schwer 2005; Yang, Zheng, Yuan & He 2013; Sulanke 1998)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Banderier & Schwer 2005](https://doi.org/10.1016/j.jspi.2005.02.004), *Why Delannoy numbers?*; [Yang, Zheng, Yuan & He 2013](https://doi.org/10.1016/j.laa.2013.09.044), *Schröder matrix as inverse of Delannoy matrix*; [Sulanke 1998](https://doi.org/10.37236/1385), *Bijective Recurrences concerning Schröder Paths*


### Schröder Words, Unit Decompositions, and First-Return Enumerations

`PaperLib.Combinatorics.LatticePath.SchroderWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/SchroderWord.lean) · 56 public theorems · 24 definitions · 917 lines

Flags: 3 formalization caveats

Combinatorial theory of Schröder lattice paths:

1. **Schröder words (`Combinatorics.SchroderStep`, `Combinatorics.SchroderWord`)**: Elementary steps (`up`, `flat`, `down`), balanced nonnegative-prefix words `SchroderWord` with `AddCancelMonoid` structure, `semilength`, `flatStep`, `nest`, prefix `height`, low-flat-free words `IsRestricted`, canonical unit decomposition `equivUnits`, primitivity `IsPrimitive`, and bijective enumerations by `Nat.largeSchroder n` and `Nat.smallSchroder (n + 1)`.
2. **Concrete non-vacuity and sharpness witnesses**: Explicit `SchroderWord` witnesses verifying `S_2 = 6` and `s_2 = 3`.

**Main declarations**

- `Combinatorics.SchroderStep`, `Combinatorics.SchroderWord`, `Combinatorics.SchroderWord.semilength`, `Combinatorics.SchroderWord.flatStep`, `Combinatorics.SchroderWord.nest`, `Combinatorics.SchroderWord.height`, `Combinatorics.SchroderWord.IsRestricted`, `Combinatorics.SchroderWord.fromUnits`, `Combinatorics.SchroderWord.equivUnits`, `Combinatorics.SchroderWord.semilength_fromUnits`, `Combinatorics.SchroderWord.isRestricted_fromUnits_iff`, `Combinatorics.SchroderWord.IsPrimitive`, `Combinatorics.SchroderWord.isPrimitive_iff_eq_flatStep_or_nest`, `Combinatorics.schroderWordFirstReturnEquiv`, `Combinatorics.card_schroderWord_semilength`, `Combinatorics.unrestrictedVsRestrictedSchroderEquiv`, `Combinatorics.card_restrictedSchroderWord_semilength`.
- `Combinatorics.card_schroderWord_semilength_two`, `Combinatorics.card_restrictedSchroderWord_semilength_two`, `Combinatorics.exists_restricted_and_unrestricted_schroder_two`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Balanced Schroder words, unit decompositions, and restricted first-return enumerations. (56 declarations; Sulanke 1998; Pergola & Sulanke 1998; Deutsch 1999)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Sulanke 1998](https://doi.org/10.37236/1385), *Bijective Recurrences concerning Schröder Paths*; [Pergola & Sulanke 1998](https://openalex.org/W3049485457), *Schröder Triangles, Paths, and Parallelogram Polyominoes*; [Deutsch 1999](https://doi.org/10.1016/s0012-365x(98)00371-9), *Dyck path enumeration*


### Marked Ordered Trees, Decorated Dyck Paths, and Skew Dyck Paths

`PaperLib.Combinatorics.LatticePath.SkewDyck.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/SkewDyck/Basic.lean) · 40 public theorems · 22 definitions · 821 lines

Core types, structural invariants, and step correspondences for marked ordered trees, decorated Dyck paths, and skew Dyck paths (Deutsch–Munarini–Rinaldi 2010; Kemp 1990).

**Main declarations**

- `Combinatorics.MarkedOrderedTree`, `Combinatorics.NonLeafMarkedTree`: mutual inductive types for marked ordered trees and non-leaf marked ordered trees, with structural `DecidableEq`.
- `size`, `height`, `levelCount`, `sum_levelCount_eq_size`, `deepestNodes`: basic tree invariants.
- `Combinatorics.DecoratedDyckStep`, `Combinatorics.DecoratedDyckPath`: balanced `{up, downBlack, downRed}` lattice paths staying nonnegative and avoiding adjacent `[up, downRed]` and `[downRed, up]` pairs.
- `Combinatorics.SkewDyckStep`, `Combinatorics.SkewDyckPath`: balanced `{up, downRight, downLeft}` lattice paths staying nonnegative and avoiding adjacent `[up, downLeft]` and `[downLeft, up]` pairs.
- `semilength`, `heightAt`, `maxHeight`, `IsPeak`, `peakCountAt`, `Combinatorics.decoratedDyckPathEquivSkewDyckPath`: canonical equivalence and metric transport.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Foundational marked ordered trees, decorated Dyck paths, and skew Dyck path structures. (40 declarations; Deutsch, Munarini & Rinaldi 2010; de Bruijn, Knuth & Rice 1972; Deutsch 1999)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Deutsch, Munarini & Rinaldi 2010](https://doi.org/10.1016/j.jspi.2010.01.015), *Skew Dyck paths*; [de Bruijn, Knuth & Rice 1972](https://doi.org/10.1016/b978-1-4832-3187-7.50007-6), *The Average Height of Planted Plane Trees*; [Deutsch 1999](https://doi.org/10.1016/s0012-365x(98)00371-9), *Dyck path enumeration*


### Bijection Between Marked Ordered Trees and Skew Dyck Paths

`PaperLib.Combinatorics.LatticePath.SkewDyck.Bijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/SkewDyck/Bijection.lean) · 35 public theorems · 21 definitions · 1,360 lines

Canonical bijections between marked ordered trees, decorated Dyck paths, and skew Dyck paths (Deutsch–Munarini–Rinaldi 2010; Kemp 1990), together with metric-preservation theorems, computable finite size slices, and low-order benchmarks.

**Main declarations**

- `Combinatorics.MarkedOrderedTree.toDecoratedDyckPath`, `Combinatorics.MarkedOrderedTree.toSkewPath` (with backward-compatibility alias `Combinatorics.MarkedOrderedTree.toSkewDyckPath`), `Combinatorics.DecoratedDyckPath.toMarkedOrderedTree`, `Combinatorics.markedOrderedTreeEquivDecoratedDyckPath`, `Combinatorics.markedOrderedTreeEquivSkewDyckPath`.
- `Combinatorics.MarkedOrderedTree.size_eq_semilength_add_one`, `Combinatorics.MarkedOrderedTree.size_eq_skewPath_semilength_add_one` (`Combinatorics.MarkedOrderedTree.size_eq_skew_semilength_add_one`), `Combinatorics.MarkedOrderedTree.height_eq_maxHeight_add_one`, `Combinatorics.MarkedOrderedTree.height_eq_skewPath_maxHeight_add_one` (`Combinatorics.MarkedOrderedTree.height_eq_skew_maxHeight_add_one`), `Combinatorics.MarkedOrderedTree.levelCount_eq_peakCountAt`, `Combinatorics.MarkedOrderedTree.levelCount_eq_skewPath_peakCountAt` (`Combinatorics.MarkedOrderedTree.levelCount_eq_skew_peakCountAt`), `Combinatorics.MarkedOrderedTree.deepestNodes_eq_peakCountAt_maxHeight`, `Combinatorics.MarkedOrderedTree.deepestNodes_eq_skewPath_peakCountAt_maxHeight` (`Combinatorics.MarkedOrderedTree.deepestNodes_eq_skew_peakCountAt_maxHeight`).
- `Combinatorics.treesOfSize`, `Combinatorics.nonLeafTreesOfSize`, `Combinatorics.mem_treesOfSize_iff`, `Combinatorics.mem_nonLeafTreesOfSize_iff`, `Combinatorics.instFintypeSubtypeSize`, `Combinatorics.instFintypeSubtypeSkewSemilength`, `Combinatorics.card_subtype_skewSemilength_eq`, and low-order benchmarks `Combinatorics.card_treesOfSize_one`..`four` and `Combinatorics.sum_deepestNodes_treesOfSize_four`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Contour bijection between marked ordered trees and skew Dyck paths with height and node statistics. (35 declarations; Deutsch, Munarini & Rinaldi 2010; Kemp 1990; de Bruijn, Knuth & Rice 1972)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Deutsch, Munarini & Rinaldi 2010](https://doi.org/10.1016/j.jspi.2010.01.015), *Skew Dyck paths*; [Kemp 1990](https://doi.org/10.1016/0012-365x(90)90064-o), *On the number of deepest nodes in ordered trees*; [de Bruijn, Knuth & Rice 1972](https://doi.org/10.1016/b978-1-4832-3187-7.50007-6), *The Average Height of Planted Plane Trees*


### Quarter-Plane Skew Motzkin Steps, Paths, Subclasses, and Equivalences

`PaperLib.Combinatorics.LatticePath.SkewMotzkin.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/SkewMotzkin/Basic.lean) · 119 public theorems · 23 definitions · 1,050 lines

Elementary steps `{up = (1, 1), down = (1, -1), flat = (1, 0), left = (-1, -1)}`, trajectories `scanPoints` / `endPoint`, diagonal segment sets `upSegments` / `leftSegments`, quarter-plane skew Motzkin paths `SkewMotzkinPath`, subclass predicates (`IsMotzkin`, `IsSkewDyck`, `IsDyck`), finiteness, and canonical equivalences with `DyckWord` and `MotzkinPath`.

**Main declarations**

- `Combinatorics.SkewMotzkinStep`, `Combinatorics.SkewMotzkinStep.scanPoints`, `Combinatorics.SkewMotzkinStep.endPoint`, `Combinatorics.SkewMotzkinStep.upSegments`, `Combinatorics.SkewMotzkinStep.leftSegments`: elementary steps, trajectories, and undirected diagonal segments with translation invariance.
- `Combinatorics.IsSkewMotzkinWord`, `Combinatorics.SkewMotzkinPath`, `Combinatorics.SkewMotzkinPath.IsMotzkin`, `Combinatorics.SkewMotzkinPath.IsSkewDyck`, `Combinatorics.SkewMotzkinPath.IsDyck`: quarter-plane skew Motzkin paths and subclasses.
- `Combinatorics.SkewMotzkinPath.dyckEquiv`, `Combinatorics.SkewMotzkinPath.motzkinLengthEquiv`: canonical equivalences to `DyckWord` and `MotzkinPath n 0 0`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Foundational quarter-plane skew Motzkin steps, trajectories, diagonal segments, and subclass predicates. (119 declarations; Deutsch, Munarini & Rinaldi 2010; Donaghey & Shapiro 1977; Deutsch 1999)

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Deutsch, Munarini & Rinaldi 2010](https://doi.org/10.1016/j.jspi.2010.01.015), *Skew Dyck paths*; [Donaghey & Shapiro 1977](https://doi.org/10.1016/0097-3165(77)90020-6), *Motzkin numbers*; [Deutsch 1999](https://doi.org/10.1016/s0012-365x(98)00371-9), *Dyck path enumeration*


### Five-Way First-Return Decomposition of Skew Motzkin Paths

`PaperLib.Combinatorics.LatticePath.SkewMotzkin.FirstReturn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/SkewMotzkin/FirstReturn.lean) · 48 public theorems · 10 definitions · 988 lines

Arch constructors (`flatCons`, `archUD`, `archUL`, `archULF`), the five-way first-return equivalence `firstReturnEquiv` (Lu 2017), structural induction `firstReturnInduction`, and restricted first-return characterizations for `IsSkewDyck`, `IsMotzkin`, and `IsDyck`.

**Main declarations**

- `Combinatorics.SkewMotzkinPath.flatCons`, `Combinatorics.SkewMotzkinPath.archUD`, `Combinatorics.SkewMotzkinPath.archUL`, `Combinatorics.SkewMotzkinPath.archULF`: first-return reassembly constructors on `SkewMotzkinPath`.
- `Combinatorics.SkewMotzkinPath.firstReturnEquiv`, `Combinatorics.SkewMotzkinPath.firstReturnCases`, `Combinatorics.SkewMotzkinPath.firstReturnInduction`: exact five-way first-return equivalence, case analysis, and well-founded induction along path length.
- `Combinatorics.SkewMotzkinPath.isSkewDyck_iff_firstReturn`, `Combinatorics.SkewMotzkinPath.isMotzkin_iff_firstReturn`, `Combinatorics.SkewMotzkinPath.isDyck_iff_firstReturn`: first-return subclass characterizations.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Five-way first-return arch decomposition and structural induction for skew Motzkin paths. (48 declarations; Lu 2016; Deutsch, Munarini & Rinaldi 2010)

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Lu 2016](https://doi.org/10.1007/s10114-016-5292-y), *Skew Motzkin paths*; [Deutsch, Munarini & Rinaldi 2010](https://doi.org/10.1016/j.jspi.2010.01.015), *Skew Dyck paths*


### Pattern Amplitude, Pattern Height, Path Height, and Reversed Complement

`PaperLib.Combinatorics.LatticePath.SkewMotzkin.PatternHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/SkewMotzkin/PatternHeight.lean) · 87 public theorems · 14 definitions · 1,247 lines

Flags: 2 formalization caveats

Pattern amplitude `patternAmplitude` ($r_\pi$), word and skew-Motzkin pattern height `wordPatternHeight` / `SkewMotzkinPath.patternHeight` ($h_\pi$), path height `SkewMotzkinPath.pathHeight` ($h$), and reversed complement `reverseComplementWord` / `SkewMotzkinPath.reverseComplement` ($\mathcal{C}$), together with amplitude lower bounds, ground-touching occurrence formulas, high-height and ground-level arch decompositions, and reversed-complement invariance on Motzkin paths (Baril–Kirgizov 2021).

**Main declarations**

- `Combinatorics.SkewMotzkinStep.maxOrdinate`, `Combinatorics.SkewMotzkinStep.minOrdinate`, `Combinatorics.patternAmplitude`: trajectory ordinate extrema and vertical span $r_\pi$.
- `Combinatorics.occIndices`, `Combinatorics.wordOccHeight`, `Combinatorics.wordPatternHeight`, `Combinatorics.SkewMotzkinPath.occHeight`, `Combinatorics.SkewMotzkinPath.patternHeight`, `Combinatorics.SkewMotzkinPath.pathHeight`: occurrence clouds, occurrence heights, pattern height $h_\pi$, and path height $h = h_U$.
- `Combinatorics.SkewMotzkinPath.occHeight_eq_occMinHeight_add_patternAmplitude`, `Combinatorics.SkewMotzkinPath.patternAmplitude_le_patternHeight`, `Combinatorics.SkewMotzkinPath.patternHeight_archUD_zero_eq_iff`, `Combinatorics.SkewMotzkinPath.patternHeight_archUD_eq_and_le_iff`, `Combinatorics.SkewMotzkinPath.patternHeight_archUL_eq_iff`, `Combinatorics.SkewMotzkinPath.patternHeight_archULF_eq_iff`: amplitude bounds and high-height first-return decompositions.
- `Combinatorics.SkewMotzkinStep.complement`, `Combinatorics.reverseComplementWord`, `Combinatorics.SkewMotzkinPath.reverseComplement`, `Combinatorics.SkewMotzkinPath.patternHeight_reverseComplement`: reversed complement involution on Motzkin paths and pattern-height invariance for `L`-free patterns.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Pattern amplitude, pattern height, path height, and reversed complements on skew Motzkin paths. (87 declarations; Lu 2016; Deutsch, Munarini & Rinaldi 2010; Deutsch 1999)

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Lu 2016](https://doi.org/10.1007/s10114-016-5292-y), *Skew Motzkin paths*; [Deutsch, Munarini & Rinaldi 2010](https://doi.org/10.1016/j.jspi.2010.01.015), *Skew Dyck paths*; [Deutsch 1999](https://doi.org/10.1016/s0012-365x(98)00371-9), *Dyck path enumeration*


### Generalized Jacobi--Rogers and Stieltjes--Rogers Polynomials and Rogers' Addition

`PaperLib.Combinatorics.LatticePath.StieltjesRogers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/StieltjesRogers.lean) · 62 public theorems · 9 definitions · 1,002 lines

Combinatorial, matrix-algebraic, and exponential-generating-function theory of generalized Jacobi--Rogers and Stieltjes--Rogers arrays over commutative semirings, rings, and `ℚ`-algebras:

1. Arrays (`jacobiRogersPoly`, `stieltjesRogersPoly`, `stieltjesRogersSecondPoly`), recurrences, contractions, `k = 0` J- and S-fractions, and column OGFs (`motzkinLevelSeries`).
2. Path-splitting convolution (`motzkinWeightSum_add`), `LDL^T` Hankel factorizations (`hankel_*_eq_infMul`), and ring-theoretic Hankel converse (`exists_jacobiRogers_of_hankel_eq_infMul`).
3. Rogers' addition formula (`rogers_addition_forward`, `rogers_addition_converse`).

**Public declarations** (extracted from source; the module docstring lists none)

`jacobiRogersPoly`, `jacobiRogersPoly_def`, `stieltjesRogersPoly`, `stieltjesRogersPoly_def`, `stieltjesRogersSecondPoly`, `stieltjesRogersSecondPoly_def`, `jacobiRogersPoly_zero`, `stieltjesRogersPoly_zero`, `stieltjesRogersSecondPoly_zero`, `jacobiRogersPoly_eq_zero_of_lt`, `stieltjesRogersPoly_eq_zero_of_lt`, `stieltjesRogersSecondPoly_eq_zero_of_lt`, `jacobiRogersPoly_self`, `stieltjesRogersPoly_self`, `stieltjesRogersSecondPoly_self`, `jacobiRogersPoly_succ_zero`, `jacobiRogersPoly_succ_succ`, `stieltjesRogersSecondPoly_eq`, `stieltjesRogersPoly_succ_zero`, `stieltjesRogersPoly_succ_succ`, `stieltjesRogersPoly_succ_eq`, `stieltjesRogersSecondPoly_succ_eq`, `stieltjesRogersPoly_eq_jacobiRogersPoly`, `stieltjesRogersSecondPoly_eq_jacobiRogersPoly`, `jacobiRogersPoly_succ_self`, `stieltjesRogersPoly_succ_self`, `stieltjesRogersSecondPoly_succ_self`, `motzkinGeneratingSeries_coeff_eq_jacobiRogersPoly`, `dyckGeneratingSeries_coeff_eq_stieltjesRogersPoly`, `jFraction_eq_mk_jacobiRogersPoly`, `sFraction_eq_mk_stieltjesRogersPoly`, `jacobiRogersColSeries_eq_motzkinLevelSeries`, `jacobiRogersColSeries_eq_jFraction`, `stieltjesRogersColSeries_eq_motzkinLevelSeries`, `stieltjesRogersSecondColSeries_eq_motzkinLevelSeries`, `stieltjesRogersColSeries_eq_sFraction`, `stieltjesRogersSecondColSeries_eq_sFraction`, `jacobiRogersMatrix`, `jacobiRogersMatrix_def`, `jacobiRogersMatrix_apply` …

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Generalized Jacobi-Rogers and Stieltjes-Rogers polynomials, exponential generating series, and Rogers addition. (62 declarations; Pétréolle, Sokal & Zhu 2023; Rogers 1907; Flajolet 1980)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pétréolle, Sokal & Zhu 2023](https://doi.org/10.1090/memo/1450), *Lattice Paths and Branched Continued Fractions: An Infinite Sequence of Generalizations of the Stieltjes-Rogers and Thron-Rogers Polynomials, with Coefficientwise Hankel-Total Positivity*; [Rogers 1907](https://doi.org/10.1112/plms/s2-4.1.72), *On the Representation of Certain Asymptotic Series as Convergent Continued Fractions*; [Flajolet 1980](https://doi.org/10.1016/0012-365x(80)90050-3), *Combinatorial aspects of continued fractions*


### Subdiagonal Lattice Paths, Reflection Principle, and Ballot Triangles

`PaperLib.Combinatorics.LatticePath.Subdiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePath/Subdiagonal.lean) · 42 public theorems · 9 definitions · 864 lines

This module develops rectangular lattice paths and subdiagonal rectangular and Delannoy (HVD) lattice paths in `ℕ × ℕ`:

1. **Grid coordinates and rectangular lattice paths**: `Combinatorics.delannoyPathCoord` tracks the `(x, y)` grid vertex reached along a `List DelannoyStep` path; `Combinatorics.rectPaths` restricts `PaperLib.Combinatorics.delannoyPaths p q` to diagonal-free paths (steps `.north` `(1, 0)` and `.east` `(0, 1)`), proving `(rectPaths p q).card = (p + q).choose q`.
2. **Subdiagonal lattice paths and the reflection principle**: `Combinatorics.IsSubdiagonalPath` requires every prefix to satisfy `y ≤ x` (`count .east ≤ count .north`). An explicit prefix reflection involution `reflectUntil` establishes the reflection identities on both `Combinatorics.subdiagRectPaths` and `Combinatorics.subdiagDelannoyPaths`, yielding the ballot formula `(p + 1) * (subdiagRectPaths p q).card = (p - q + 1) * (p + q).choose q`, the Catalan specialization `(subdiagRectPaths n n).card = catalan n`, and Pascal/hockey-stick recurrences.
3. **Subdiagonal Delannoy recurrences**: `card_subdiagDelannoyPaths_succ_succ`, `card_subdiagDelannoyPaths_diag_succ`, `card_subdiagDelannoyPaths_eq_two_mul_sum_add`, and `card_subdiagDelannoyPaths_diag_eq_two_mul_sum`.

**Main declarations**

- `Combinatorics.delannoyPathCoord`, `Combinatorics.rectPaths`, `Combinatorics.card_rectPaths_eq_choose`
- `Combinatorics.IsSubdiagonalPath`, `Combinatorics.subdiagRectPaths`, `Combinatorics.subdiagDelannoyPaths`, `Combinatorics.delannoyNumber_add_one_sub_one_le`, `Combinatorics.card_subdiagDelannoyPaths_eq_sub`, `Combinatorics.card_subdiagRectPaths_eq_sub`, `Combinatorics.succ_mul_card_subdiagRectPaths`, `Combinatorics.cast_card_subdiagRectPaths_eq`, `Combinatorics.card_subdiagRectPaths_diag`, `Combinatorics.card_subdiagRectPaths_succ_succ`, `Combinatorics.card_subdiagRectPaths_succ_left`
- `Combinatorics.card_subdiagDelannoyPaths_succ_succ`, `Combinatorics.card_subdiagDelannoyPaths_diag_succ`, `Combinatorics.card_subdiagDelannoyPaths_eq_two_mul_sum_add`, `Combinatorics.card_subdiagDelannoyPaths_diag_eq_two_mul_sum`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and equivalences for Subdiagonal rectangular and Delannoy lattice paths, reflection principle, and ballot triangles. (42 declarations; Banderier & Schwer 2005; Renault 2007; Autebert & Schwer 2003)

**Sources**: [Mohanty 1979](https://doi.org/10.1016/c2013-0-07442-7), *Lattice Path Counting and Applications*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Banderier & Schwer 2005](https://doi.org/10.1016/j.jspi.2005.02.004), *Why Delannoy numbers?*; [Renault 2007](https://doi.org/10.1080/0025570x.2007.11953509), *Four Proofs of the Ballot Theorem*; [Autebert & Schwer 2003](https://doi.org/10.1137/s0895480101387406), *On Generalized Delannoy Paths*


