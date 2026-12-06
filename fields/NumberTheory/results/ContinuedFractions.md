# Continued Fractions

Area `PaperLib.NumberTheory.ContinuedFractions` of DeepMind's PaperLib: 38 modules, 1,796 public theorems, 290 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundedPartialQuotients/CantorSet` | 46 | Bounded Partial Quotient Cantor Sets, Canonical Bijection, and Finite Badness |
| `BoundedPartialQuotients/DimensionLimit` | 8 | Full-Dimension Limit of Bounded Partial Quotient Sets and Jarník's Theorem |
| `BoundedPartialQuotients/HensleyCount` | 14 | Stopping-Time Cutsets and Hensley's Dyadic Counting Theorem for Bounded Continuants |
| `BoundedPartialQuotients/PressureCutset` | 26 | Bowen Pressure Equation and Prefix-Free Cutset Bounds for Bounded Continuants |
| `BoundedPartialQuotients/TwoStepCifs` | 11 | Two-Step Gauss Conformal Iterated Function System |
| `BoundedPartialQuotients/WordContinuants` | 70 | Admissible Words, Continuants, and Inverse Gauss Branches |
| `CalkinWilf/Basic` | 35 | The Calkin–Wilf (Raney) Tree of Positive Rationals |
| `ContinuedFractionDimension/DigitCylinder` | 61 | Open-Interval Continued-Fraction Digit Cylinders, Limsup Growth, and `1 / 2` Dimension Bounds |
| `ContinuedFractionDimension/LuczakBound` | 26 | Ramharter's Exact Formula and Łuczak's Super-Exponential Hausdorff Dimension Theorem |
| `ContinuedFractionDimension/PrescribedInterval` | 9 | Prescribed-Interval Continued-Fraction Cantor Sets |
| `ContinuedFractionDimension/PressureExponent` | 88 | Wang--Wu Pressure Sums, Critical Exponents, and Exponential-Growth Dimension |
| `ContinuedFractionDimension/ScaledBlock` | 13 | Fang--Ma--Song--Wu Scaled-Block and Multiplicative-Block Continued-Fraction Dimensions |
| `ConvergentTranscendence/LagrangeContinuedFractions` | 53 | Lagrange's Continued Fractions, Diophantine Approximations, and Convergent Transcendence |
| `DiophantineConvergents/LegendreHurwitz` | 30 | Diophantine Convergents, Best Approximations, Legendre, Hurwitz, Lagrange, and Lévy |
| `GaussKuzminLevyKhinchin/GaussKuzminErgodic` | 20 | Gauss Measure Invariance, Kuzmin--Wirsing Decay, Serret Equivalence, and Borel--Bernstein |
| `GaussKuzminLevyKhinchin/SerretOrbitEquivalence` | 9 | Serret's Theorem on `GL₂(ℤ)` Equivalence and Continued-Fraction Tails |
| `GaussKuzminLevyKhinchin/WirsingContraction` | 13 | Wirsing Weighted Derivative Contraction for the Gauss--Kuzmin Transfer Operator |
| `MinkowskiQuestionMark/Basic` | 37 | Minkowski's Question Mark Function: Series, Functional Equations, Continuity, and Dyadic Bounds |
| `MinkowskiQuestionMark/Derivative` | 26 | Continuant Spectral Growth and the Dushistova–Moshchevitin Derivative Criterion |
| `MinkowskiQuestionMark/Folding` | 23 | Folding Lemmas and Interval Bracketing for Minkowski's Question Mark Function |
| `Padic/BalancedDigits` | 91 | Balanced $p$-adic Digits and Browkin Floor Functions |
| `Padic/Browkin` | 128 | Browkin I, Browkin II, and Browkin II* $p$-adic Continued Fraction Algorithms |
| `Padic/Convergents` | 54 | Sequence-Indexed Continued-Fraction Convergents and $p$-adic Ultrametric Convergence |
| `Padic/QuadraticIrrational` | 51 | Hensel Square-Root Lifting and $p$-adic Quadratic Irrationals |
| `QContinuedFraction/Basic` | 88 | $q$-Continued Fractions, Integer Continuants, and Regular–Negative Conversion |
| `QContinuedFraction/QRational` | 24 | Canonical $q$-Rational Power Series and Exact Pole-Radius Characterization |
| `QContinuedFraction/Stabilization` | 39 | Stabilization of $q$-Continued Fractions, Canonical $q$-Reals, and Metallic Quadratics |
| `SpecialLinearNat/Basic` | 86 | The Monoid $SL_2(\mathbb{N}_0)$ of Nonnegative Integral Unimodular $2 \times 2$ Matrices |
| `SpecialLinearNat/CalkinWilf` | 62 | The Calkin–Wilf Tree, Rational Enumeration, and Row Ratio Asymptotics |
| `SternBrocot/CalkinWilf` | 53 | The Calkin–Wilf Enumeration, Length-Lex Indexing, and $SL_2$-Monoid Realization |
| `SternBrocot/MediantInsert` | 32 | Recursive Farey Mediant Insertion and Equivalence with Classical Farey Sequences |
| `SternBrocot/Tree` | 85 | The Stern–Brocot Tree on Positive Rationals |
| `SternBrocot/UnitTree` | 88 | The Unit-Interval Farey–Stern–Brocot Tree |
| `SternDiatomic/Basic` | 54 | Stern's Diatomic Series and Dijkstra's `fusc` Function |
| `SternDiatomic/CalkinWilf` | 64 | Calkin–Wilf and Stern–Brocot Enumerations of the Positive Rationals |
| `SternDiatomic/CoprimePairs` | 11 | Coprime Pair Representations and Stern–Brocot Bijections for Dijkstra's `fusc` Function |
| `SternDiatomic/Matrix` | 62 | Stern–Brocot Matrices, Binary Words, and Row-Action Bridges |
| `SternDiatomic/Tree` | 106 | The Positive Rational Stern–Brocot Binary Tree and Euclidean Word Bijection |

### Bounded Partial Quotient Cantor Sets, Canonical Bijection, and Finite Badness

`PaperLib.NumberTheory.ContinuedFractions.BoundedPartialQuotients.CantorSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/BoundedPartialQuotients/CantorSet.lean) · 46 public theorems · 11 definitions · 1,381 lines

This module develops the metric, topological, and Diophantine API for real numbers whose regular continued-fraction partial quotients are bounded by `A : ℕ`:

1. **Bounded partial quotient sets and cylinders**: `boundedCFSetInf A` (`F_A^∞`), `boundedCFSetRat A`, `boundedCFSet A` (`F_A`), `boundedCFDim A` (`δ_A`), `boundedCFCylinder A w` (`F_A(w)`), `boundedCFRationals A q` (`M_A(q)`), and `boundedCFRationalsIn A q I` (`M_A(q; I)`), together with compactness, bad-approximability inclusion, Hausdorff-dimension stability, and two-sided cylinder diameter bounds.
2. **Canonical finite CF uniqueness and finite badness**: `eq_of_cfBranch_zero_eq`, `canonicalWord` bijection with `M_A(q)`, cylinder membership equivalence, and the uniform Diophantine lower bound `1 / (A + 2) ≤ n * Real.distInt (n * a / q)` for `a ∈ M_A(q)` and `1 ≤ n < q`.

**Main declarations**

- **Bounded CF sets & cylinders**: `PaperLib.GenContFract.boundedCFSetInf`, `PaperLib.GenContFract.boundedCFSetRat`, `PaperLib.GenContFract.boundedCFSet`, `PaperLib.GenContFract.boundedCFDim`, `PaperLib.GenContFract.boundedCFCylinder`, `PaperLib.GenContFract.boundedCFRationals`, `PaperLib.GenContFract.boundedCFRationalsIn`, `PaperLib.GenContFract.boundedCFSetInf_subset_badlyApproximable`, `PaperLib.GenContFract.boundedCFCylinder_eq`, `PaperLib.GenContFract.boundedCFSetInf_inter_boundedCFCylinder`, `PaperLib.GenContFract.isCompact_boundedCFSetInf`, `PaperLib.GenContFract.isCompact_boundedCFSet`, `PaperLib.GenContFract.isCompact_boundedCFCylinder`, `PaperLib.GenContFract.dimH_boundedCFSet_eq`, `PaperLib.GenContFract.diam_boundedCFCylinder_le`, `PaperLib.GenContFract.diam_boundedCFCylinder_ge`, `PaperLib.GenContFract.abs_sub_cfBranch_zero_le_of_mem_boundedCFCylinder`.
- **Canonical bijection & finite badness**: `PaperLib.GenContFract.eq_of_cfBranch_zero_eq`, `PaperLib.GenContFract.exists_unique_canonicalWord_of_mem_boundedCFRationals`, `PaperLib.GenContFract.canonicalWord`, `PaperLib.GenContFract.mem_boundedCFRationalsIn_cylinder_iff`, `PaperLib.GenContFract.finite_badness_of_mem_boundedCFRationals`.

**Literature-linked results**

- *theorem, close match* — Canonical bijection for finite admissible continued-fraction words, Diophantine badness bound, and the golden-ratio witness. (3 declarations; Hensley 1992)

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Hensley 1992](https://doi.org/10.1016/0022-314x(92)90006-b), *Continued fraction Cantor sets, Hausdorff dimension, and functional analysis*


### Full-Dimension Limit of Bounded Partial Quotient Sets and Jarník's Theorem

`PaperLib.NumberTheory.ContinuedFractions.BoundedPartialQuotients.DimensionLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/BoundedPartialQuotients/DimensionLimit.lean) · 8 public theorems · 3 definitions · 609 lines

This module proves that the Hausdorff dimension `δ_A = boundedCFDim A = dimH (boundedCFSetInf A)` converges to `1` at the explicit quantitative rate `O(1 / A)` as `A → ∞`, and deduces Jarník's theorem that the set of badly approximable real numbers has Hausdorff dimension `1` in every nonempty open interval.

**Main declarations**

- `PaperLib.GenContFract.boundedCFDim_mono`
- `PaperLib.GenContFract.one_sub_three_div_sub_two_le_boundedCFDim`
- `PaperLib.GenContFract.one_sub_six_div_le_boundedCFDim`
- `PaperLib.GenContFract.tendsto_boundedCFDim_one`
- `PaperLib.GenContFract.tendsto_dimH_boundedCFSetInf_one`
- `PaperLib.GenContFract.tendsto_dimH_boundedCFSet_one`
- `PaperLib.GenContFract.dimH_badlyApproximable_inter_Ioo`
- `PaperLib.GenContFract.dimH_badlyApproximable`

**Literature-linked results**

- *theorem, close match* — Quantitative O(1/A) convergence of delta_A to 1 and Jarnik's full Hausdorff dimension theorem for badly approximable real numbers. (5 declarations; Hensley 1992)

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Hensley 1992](https://doi.org/10.1016/0022-314x(92)90006-b), *Continued fraction Cantor sets, Hausdorff dimension, and functional analysis*


### Stopping-Time Cutsets and Hensley's Dyadic Counting Theorem for Bounded Continuants

`PaperLib.NumberTheory.ContinuedFractions.BoundedPartialQuotients.HensleyCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/BoundedPartialQuotients/HensleyCount.lean) · 14 public theorems · 3 definitions · 875 lines

This module develops the stopping-time cutset `stoppingWords A R` (`𝒮_R`) of `A`-admissible continued-fraction words whose continuant denominator first crosses a threshold `R > 1`, and applies the prefix-free cutset bounds from `PaperLib.NumberTheory.ContinuedFractions.BoundedPartialQuotients.PressureCutset` together with an elementary Fibonacci-padding injection `w ↦ w ++ (1)^k ++ [2]` to establish Hensley's dyadic and cumulative counting bounds for bounded-partial-quotient rational denominators with explicit constants:

- `stoppingWords A R` (`𝒮_R`), its membership characterization `mem_stoppingWords_iff`, prefix-freeness `isPrefixFreeWords_stoppingWords`, completeness `isCompleteWords_stoppingWords`, denominator bounds `R ≤ q(w) < (A + 1) R` (`wordDen_stoppingWords_bounds`), cardinality bounds `2^{-2 δ_A} R^{2 δ_A} ≤ |𝒮_R| ≤ (4 (A + 1))^{2 δ_A} R^{2 δ_A}` (`stoppingWords_card_bounds`), and geometric covering and interior disjointness properties (`boundedCFSetInf_subset_biUnion_stoppingWords`, `disjoint_cfBranch_Ioo_of_not_isPrefix`, `pairwiseDisjoint_stoppingWords_Ioo`).
- Hensley's dyadic counting bounds (`sum_card_boundedCFRationals_dyadic_le`, `le_sum_card_boundedCFRationals_dyadic`) for `∑_{T ≤ q < 2T} |M_A(q)|`.
- Hensley's cumulative counting bounds (`sum_card_boundedCFRationals_le`, `le_sum_card_boundedCFRationals`) for `∑_{1 ≤ q < X} |M_A(q)|`.

**Main declarations**

- `PaperLib.GenContFract.stoppingWords`, `PaperLib.GenContFract.stoppingWords_def`, `PaperLib.GenContFract.mem_stoppingWords_iff`, `PaperLib.GenContFract.isAdmissibleWord_of_mem_stoppingWords`, `PaperLib.GenContFract.isPrefixFreeWords_stoppingWords`, `PaperLib.GenContFract.isCompleteWords_stoppingWords`, `PaperLib.GenContFract.wordDen_stoppingWords_bounds`, `PaperLib.GenContFract.stoppingWords_card_bounds`, `PaperLib.GenContFract.boundedCFSetInf_subset_biUnion_stoppingWords`, `PaperLib.GenContFract.disjoint_cfBranch_Ioo_of_not_isPrefix`, `PaperLib.GenContFract.pairwiseDisjoint_stoppingWords_Ioo`, `PaperLib.GenContFract.sum_card_boundedCFRationals_dyadic_le`, `PaperLib.GenContFract.le_sum_card_boundedCFRationals_dyadic`, `PaperLib.GenContFract.sum_card_boundedCFRationals_le`, `PaperLib.GenContFract.le_sum_card_boundedCFRationals`.

**Literature-linked results**

- *theorem, close match* — Two-sided cardinality bounds for stopping-time cutsets and Hensley's dyadic and cumulative counting theorem for rationals with bounded partial quotients. (7 declarations; Hensley 1992)

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Hensley 1992](https://doi.org/10.1016/0022-314x(92)90006-b), *Continued fraction Cantor sets, Hausdorff dimension, and functional analysis*


### Bowen Pressure Equation and Prefix-Free Cutset Bounds for Bounded Continuants

`PaperLib.NumberTheory.ContinuedFractions.BoundedPartialQuotients.PressureCutset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/BoundedPartialQuotients/PressureCutset.lean) · 26 public theorems · 5 definitions · 1,072 lines

This module establishes the thermodynamic pressure `bpqPressure A t` (`P_A(t)`) of the bounded partial quotient continuant partition function `bpqPartitionSum A n t` (`Z_n(t)`), identifies `boundedCFDim A` (`δ_A = dimH F_A^∞`) as the unique root of Bowen's pressure equation `P_A(δ_A) = 0`, and derives uniform two-sided bounds for arbitrary prefix-free and finite complete cutsets of admissible words:

- `admissibleWordsOfLength A n`, `bpqPartitionSum A n t`, `bpqPressure A t`, Fekete convergence `tendsto_bpqPressure`, and uniform bounds `e^{n P_A(t)} ≤ Z_n(t) ≤ 2^{2t} e^{n P_A(t)}`.
- Lipschitz continuity and strict monotonicity (`bpqPressure_lipschitz_bounds`), boundary signs `P_A(0) = log A > 0` and `P_A(1) ≤ log (A / (A + 1)) < 0`.
- Bowen's dimension equation `P_A(δ_A) = 0` (`bpqPressure_boundedCFDim`) with `0 < δ_A < 1` and critical partition bounds `1 ≤ Z_n(δ_A) ≤ 2^{2 δ_A}`.
- Uniform cutset bounds `sum_wordDen_rpow_le_of_prefixFree` and `le_sum_wordDen_rpow_of_complete`.

**Main declarations**

- `PaperLib.GenContFract.admissibleWordsOfLength`, `PaperLib.GenContFract.bpqPartitionSum`, `PaperLib.GenContFract.bpqPressure`, `PaperLib.GenContFract.tendsto_bpqPressure`, `PaperLib.GenContFract.bpqPartitionSum_fekete_bounds`, `PaperLib.GenContFract.bpqPressure_lipschitz_bounds`, `PaperLib.GenContFract.bpqPressure_zero`, `PaperLib.GenContFract.bpqPressure_one_le`, `PaperLib.GenContFract.boundedCFDim_pos`, `PaperLib.GenContFract.boundedCFDim_lt_one`, `PaperLib.GenContFract.bpqPressure_boundedCFDim`, `PaperLib.GenContFract.one_le_bpqPartitionSum_dim`, `PaperLib.GenContFract.bpqPartitionSum_dim_le`, `PaperLib.GenContFract.IsPrefixFreeWords`, `PaperLib.GenContFract.IsCompleteWords`, `PaperLib.GenContFract.sum_wordDen_rpow_le_of_prefixFree`, `PaperLib.GenContFract.le_sum_wordDen_rpow_of_complete`.

**Literature-linked results**

- *theorem, close match* — Bowen's pressure equation P_A(delta_A) = 0 and uniform two-sided continuant sum bounds for prefix-free and complete cutsets. (4 declarations; Mauldin & Urbański 1996)

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Mauldin & Urbański 1996](https://doi.org/10.1112/plms/s3-73.1.105), *Dimensions and Measures in Infinite Iterated Function Systems*


### Two-Step Gauss Conformal Iterated Function System

`PaperLib.NumberTheory.ContinuedFractions.BoundedPartialQuotients.TwoStepCifs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/BoundedPartialQuotients/TwoStepCifs.lean) · 11 public theorems · 3 definitions · 585 lines

This module constructs the finite two-step Gauss conformal iterated function system (CIFS) associated with bounded partial quotient Cantor sets `boundedCFSetInf A` (`F_A^∞`) for integers `A ≥ 2`, establishing explicit contraction and distortion constants together with exact limit-set identification:

- Alphabet `TwoStepDigit A` (`{1, …, A}²`), inverse two-step branch `twoStepGaussBranch A`, and word flattening `flattenTwoStepWord`.
- Verification `isConformalIFS_twoStepGauss` on `X = [0, 1]` and `V = (-1/8, 9/8)` with contraction constant `1/2` and Bounded Distortion Property constant `6`.
- Two-sided derivative supremum norm bounds `q(W̄)^{-2} ≤ derivSupNorm ≤ (64 / 49) * q(W̄)^{-2}` (`derivSupNorm_twoStepGauss_bounds`).
- Limit set identification `(isConformalIFS_twoStepGauss hA).limitSet = boundedCFSetInf A` (`limitSet_twoStepGauss_eq`) and `dimH (boundedCFSetInf A) = ENNReal.ofReal (boundedCFDim A)`.

**Main declarations**

- `PaperLib.GenContFract.TwoStepDigit`, `PaperLib.GenContFract.twoStepGaussBranch`, `PaperLib.GenContFract.flattenTwoStepWord`, `PaperLib.GenContFract.isConformalIFS_twoStepGauss`, `PaperLib.GenContFract.derivSupNorm_twoStepGauss_bounds`, `PaperLib.GenContFract.limitSet_twoStepGauss_eq`, `PaperLib.GenContFract.dimH_boundedCFSetInf_eq_ofReal`.

**Literature-linked results**

- *theorem, close match* — Conformal IFS verification, uniform contraction bounds, and limit-set identification with the bounded partial quotient Cantor set. (4 declarations; Mauldin & Urbański 1996)

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Mauldin & Urbański 1996](https://doi.org/10.1112/plms/s3-73.1.105), *Dimensions and Measures in Infinite Iterated Function Systems*


### Admissible Words, Continuants, and Inverse Gauss Branches

`PaperLib.NumberTheory.ContinuedFractions.BoundedPartialQuotients.WordContinuants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/BoundedPartialQuotients/WordContinuants.lean) · 70 public theorems · 9 definitions · 619 lines

This module develops the finite-word, continuant, and Möbius inverse-branch calculus underlying regular continued fractions with bounded partial quotients:

1. **Admissible and canonical finite words**: `IsAdmissibleWord A w` (`1 ≤ a ≤ A` for every digit `a ∈ w`), `IsCanonicalWord w` (`w = u ++ [a]` with `2 ≤ a`), and `IsCanonicalAdmissible A w`.
2. **Word continuants and inverse Möbius branches**: `wordDen`, `wordDenPrev`, `wordNum`, `wordNumPrev` built directly on `GenContFract.continuant`, together with right-end recurrences, Khintchine concatenation bounds, Cassini's determinant law and coprimality, and the inverse branch `cfBranch w x = (p_s + p_{s-1} x) / (q_s + q_{s-1} x)` with its composition law, derivative, injectivity on `Ioi (-1/2)`, bi-Lipschitz estimates on `[0, 1]`, exact cylinder diameter, and bridge to `infEvalInt`.

**Main declarations**

- **Words**: `PaperLib.GenContFract.IsAdmissibleWord`, `PaperLib.GenContFract.IsCanonicalWord`, `PaperLib.GenContFract.IsCanonicalAdmissible`.
- **Word continuants & inverse branches**: `PaperLib.GenContFract.wordDen`, `PaperLib.GenContFract.wordDenPrev`, `PaperLib.GenContFract.wordNum`, `PaperLib.GenContFract.wordNumPrev`, `PaperLib.GenContFract.wordNumPrev_mul_wordDen_sub`, `PaperLib.GenContFract.coprime_wordNum_wordDen`, `PaperLib.GenContFract.cfBranch`, `PaperLib.GenContFract.cfBranch_append`, `PaperLib.GenContFract.hasDerivAt_cfBranch`, `PaperLib.GenContFract.cfBranch_injOn`, `PaperLib.GenContFract.abs_cfBranch_sub_le`, `PaperLib.GenContFract.abs_cfBranch_sub_ge`, `PaperLib.GenContFract.diam_cfBranch_Icc_eq`, `PaperLib.GenContFract.infEvalInt_prepend_eq_cfBranch`.

**Literature-linked results**

- *theorem, close match* — Injectivity, exact cylinder diameter formula, and prepend evaluation identity for inverse Gauss branches. (4 declarations; Hardy & Wright 2008)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### The Calkin–Wilf (Raney) Tree of Positive Rationals

`PaperLib.NumberTheory.ContinuedFractions.CalkinWilf.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/CalkinWilf/Basic.lean) · 35 public theorems · 9 definitions · 456 lines

This module develops the Calkin–Wilf (or Raney) complete binary tree of positive reduced rational numbers, proves its exact correspondence with the Stern–Brocot shear matrices and Dijkstra's `Nat.fusc` sequence, and establishes the Berstel–de Luca / Calkin–Wilf bijections identifying binary tree paths `List Bool` with coprime positive integer pairs and with `{q : ℚ // 0 < q}`.

**Main declarations**

- `PaperLib.CalkinWilf.step`, `PaperLib.CalkinWilf.pair`, `PaperLib.CalkinWilf.rat`: binary tree step `(a, b) ↦ (a, a + b)` (`false`) and `(a, b) ↦ (a + b, b)` (`true`), pair evaluation from root `(1, 1)`, and rational value `(a : ℚ) / b`.
- `PaperLib.CalkinWilf.pair_pos`, `PaperLib.CalkinWilf.pair_coprime`, `PaperLib.CalkinWilf.rat_pos`, `PaperLib.CalkinWilf.rat_num`, `PaperLib.CalkinWilf.rat_den`, `PaperLib.CalkinWilf.rat_append_false`, `PaperLib.CalkinWilf.rat_append_true`: positivity, coprimality, reduced fraction recovery, and fractional child rules $q / (q + 1)$ and $q + 1$.
- `PaperLib.CalkinWilf.pair_eq_vecMul_sternWordMatrix`, `PaperLib.CalkinWilf.pair_sternBinaryWord`, `PaperLib.CalkinWilf.rat_sternBinaryWord`: row-vector Stern matrix and `Nat.fusc` evaluation formulas.
- `PaperLib.CalkinWilf.pathPair`, `PaperLib.CalkinWilf.pairEquiv`, `PaperLib.CalkinWilf.ratEquiv`, `PaperLib.CalkinWilf.natEquiv`: Euclidean ancestor path recovery and exact bijections from `List Bool` and `{m : ℕ // 0 < m}` onto `{p : ℕ × ℕ // 0 < p.1 ∧ 0 < p.2 ∧ Nat.Coprime p.1 p.2}` and `{q : ℚ // 0 < q}`.

**Literature-linked results**

- *theorem, close match* — Path composition, bijection with positive rationals, and correspondence with Stern's diatomic sequence. (4 declarations; Calkin & Wilf 2000)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Calkin & Wilf 2000](https://doi.org/10.1080/00029890.2000.12005205), *Recounting the Rationals*


### Open-Interval Continued-Fraction Digit Cylinders, Limsup Growth, and `1 / 2` Dimension Bounds

`PaperLib.NumberTheory.ContinuedFractions.ContinuedFractionDimension.DigitCylinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/ContinuedFractionDimension/DigitCylinder.lean) · 61 public theorems · 10 definitions · 1,440 lines

Develops the combinatorial, metric, probabilistic, and fractal-geometric foundations for regular continued-fraction partial quotients `cfDigit x n` on the open unit interval `(0, 1)`:

1. **Bounded non-decreasing positive integer tuples (`PaperLib.Nat.nondecPosTuples`)**: finite set of tuples `a : Fin n → ℕ` satisfying `1 ≤ a₀ ≤ ⋯ ≤ a_{n-1} ≤ ℓ`, together with the stars-and-bars cardinality identities `#D(ℓ, n) = (n + ℓ - 1).choose n = (n + ℓ - 1)! / (n! (ℓ - 1)!)` (`1 ≤ ℓ`) proved via the strict-monotone index-shift bijection `i ↦ a i + i.1 - 1` onto `Finset.powersetCard n (Finset.range (n + ℓ - 1))`.
2. **Open-unit-interval digit cylinders (`PaperLib.GenContFract.digitCylinder`)**: level sets `I_n(a_1, …, a_n) = {x ∈ (0, 1) | ∀ k ∈ [1, n], cfDigit x k = a k}`, exact comparisons with `openCylinder`, `cylinder`, and `closedCylinder`, sharp endpoint characterizations (`a n ≥ 2` gives `cylinder a n`; `a n = 1` gives `openCylinder a n`), closure, measurability, Lebesgue volume, metric diameter `1 / (q_n (q_n + q_{n-1}))`, pairwise disjointness, Binet Fibonacci denominator lower bounds, golden-ratio exponential diameter decay, and two-sided continuant product enclosures `(2^n ∏ a_k)^{-2} ≤ diam ≤ (∏ a_k)^{-2}`.
3. **Almost-everywhere logarithmic limsup law**: deduces from the Borel–Bernstein zero–one law that `limsup_{n → ∞} (log (cfDigit x n) / log n) = 1` for Lebesgue-almost every `x ∈ (0, 1)`.
4. **Good's and Ramharter's `1 / 2` Hausdorff dimension upper bounds**: proves `dimH divergingDigitSet ≤ 1 / 2` for `{x ∈ (0, 1) | cfDigit x n → ∞}` (Good 1941) and `dimH nondecDigitSet ≤ 1 / 2` for `Λ = {x ∈ (0, 1) | ∀ n ≥ 1, cfDigit x n ≤ cfDigit x (n + 1)}` (Ramharter 1985) via leading-ones Khintchine splitting and Euler-product multiplicity bounds.

**Main declarations**

- **Combinatorics (`namespace PaperLib.Nat`)**: `PaperLib.Nat.nondecPosTuples`, `PaperLib.Nat.nondecPosTuples_def`, `PaperLib.Nat.mem_nondecPosTuples_iff`, `PaperLib.Nat.nondecPosTuples_zero_right`, `PaperLib.Nat.nondecPosTuples_zero_left_of_pos`, `PaperLib.Nat.nondecPosTuples_one_left`, `PaperLib.Nat.nondecPosTuples_mono_left`, `PaperLib.Nat.card_nondecPosTuples`, `PaperLib.Nat.card_nondecPosTuples_mul_factorial`, `PaperLib.Nat.card_nondecPosTuples_eq_div`, `PaperLib.Nat.card_nondecPosTuples_two_two`, `PaperLib.Nat.exists_mem_and_not_mem_nondecPosTuples`, `PaperLib.Nat.card_nondecPosTuples_factorial_zero_sharp`.
- **Digit cylinders & bounds (`namespace PaperLib.GenContFract`)**: `PaperLib.GenContFract.digitCylinder`, `PaperLib.GenContFract.digitCylinder_def`, `PaperLib.GenContFract.mem_digitCylinder_iff`, `PaperLib.GenContFract.digitCylinder_zero`, `PaperLib.GenContFract.digitCylinder_subset_Ioo`, `PaperLib.GenContFract.digitCylinder_congr`, `PaperLib.GenContFract.digitCylinder_mono_subset`, `PaperLib.GenContFract.openCylinder_subset_digitCylinder`, `PaperLib.GenContFract.digitCylinder_subset_cylinder`, `PaperLib.GenContFract.digitCylinder_subset_closedCylinder`, `PaperLib.GenContFract.digitCylinder_nonempty`, `PaperLib.GenContFract.digitCylinder_eq_cylinder_of_two_le`, `PaperLib.GenContFract.digitCylinder_eq_openCylinder_of_eq_one`, `PaperLib.GenContFract.closure_digitCylinder`, `PaperLib.GenContFract.interior_digitCylinder`, `PaperLib.GenContFract.measurableSet_digitCylinder`, `PaperLib.GenContFract.volume_digitCylinder`, `PaperLib.GenContFract.volume_digitCylinder_of_pos`, `PaperLib.GenContFract.toReal_volume_digitCylinder`, `PaperLib.GenContFract.ediam_digitCylinder`, `PaperLib.GenContFract.diam_digitCylinder`, `PaperLib.GenContFract.diam_digitCylinder_of_pos`, `PaperLib.GenContFract.disjoint_digitCylinder_of_exists_ne`, `PaperLib.GenContFract.binet_le_cfDenSeq`, `PaperLib.GenContFract.golden_pow_div_le_binet`, `PaperLib.GenContFract.golden_pow_div_le_cfDenSeq`, `PaperLib.GenContFract.diam_digitCylinder_le_one_div_sq`, `PaperLib.GenContFract.one_div_cfDenSeq_sq_le_twenty_mul_golden_rpow`, `PaperLib.GenContFract.diam_digitCylinder_le_twenty_mul_golden_rpow`, `PaperLib.GenContFract.prod_Icc_le_cfDenSeq`, `PaperLib.GenContFract.cfDenSeq_add_cfDenPrev_le_two_pow_mul_prod`, `PaperLib.GenContFract.cfDenSeq_add_pred_le_two_pow_mul_prod`, `PaperLib.GenContFract.two_pow_mul_prod_rpow_neg_two_le_diam_digitCylinder`, `PaperLib.GenContFract.diam_digitCylinder_le_prod_rpow_neg_two`.
- **Logarithmic limsup & `1 / 2` dimension bounds (`namespace PaperLib.GenContFract`)**: `PaperLib.GenContFract.ae_limsup_log_cfDigit_div_log_eq_one`, `PaperLib.GenContFract.divergingDigitSet`, `PaperLib.GenContFract.divergingDigitSet_def`, `PaperLib.GenContFract.mem_divergingDigitSet_iff`, `PaperLib.GenContFract.irrational_of_mem_divergingDigitSet`, `PaperLib.GenContFract.dimH_divergingDigitSet_le`, `PaperLib.GenContFract.nondecDigitSet`, `PaperLib.GenContFract.nondecDigitSet_def`, `PaperLib.GenContFract.mem_nondecDigitSet_iff`, `PaperLib.GenContFract.one_le_cfDigit_of_mem_nondecDigitSet`, `PaperLib.GenContFract.irrational_of_mem_nondecDigitSet`, `PaperLib.GenContFract.cfDigit_mono_of_mem_nondecDigitSet`, `PaperLib.GenContFract.dimH_nondecDigitSet_le`, `PaperLib.GenContFract.golden_conj_mem_nondecDigitSet`, `PaperLib.GenContFract.not_mem_nondecDigitSet_half`.

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Good 1941](https://doi.org/10.1017/s030500410002171x), *The fractional dimensional theory of continued fractions*; [Łuczak 1997](https://doi.org/10.1112/s0025579300011955), *On the fractional dimension of sets of continued fractions*; [Wang & Wu 2008](https://doi.org/10.1016/j.aim.2008.03.006), *Hausdorff dimension of certain sets arising in continued fraction expansions*


### Ramharter's Exact Formula and Łuczak's Super-Exponential Hausdorff Dimension Theorem

`PaperLib.NumberTheory.ContinuedFractions.ContinuedFractionDimension.LuczakBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/ContinuedFractionDimension/LuczakBound.lean) · 26 public theorems · 9 definitions · 1,483 lines

Determines the exact Hausdorff dimension of the set `nondecDigitSet` of numbers in `(0, 1)` with non-decreasing regular continued-fraction partial quotients (Ramharter 1985) and of all four super-exponential partial-quotient sets for bases `a > 1` and `b > 1` (Łuczak 1997):

1. **Super-exponential partial-quotient sets (`superExpLimsupSet`, `superExpSet`, `superExpNondecLimsupSet`, `superExpNondecSet`)**:
- `superExpLimsupSet a b = {x ∈ (0, 1) | ∃ᶠ n in atTop, a ^ (b ^ n) ≤ cfDigit x n}`,
- `superExpSet a b = {x ∈ (0, 1) | ∀ n ≥ 1, a ^ (b ^ n) ≤ cfDigit x n}`,
- `superExpNondecLimsupSet a b = superExpLimsupSet a b ∩ nondecDigitSet`,
- `superExpNondecSet a b = superExpSet a b ∩ nondecDigitSet`, together with inclusion lemmas and irrationality for `a > 1`, `b > 1`.
2. **Ramharter's exact formula (`dimH_nondecDigitSet`)**: pairs the dyadic scaled-block lower bound `dimH (scaledBlockSet (fun n ↦ 2 ^ n)) = 1 / 2` with `dimH_nondecDigitSet_le` to prove `dimH nondecDigitSet = 1 / 2`.
3. **Łuczak's super-exponential dimension theorem (`le_dimH_superExpNondecSet`, `dimH_superExpLimsupSet_le`, `dimH_superExpNondecSet`, `dimH_superExpSet`, `dimH_superExpNondecLimsupSet`, `dimH_superExpLimsupSet`)**: for all real `a > 1` and `b > 1`, all four sets have Hausdorff dimension `ENNReal.ofReal (1 / (b + 1))`, proved via the monotone scaled-block lower bound `t_n = max 2 ⌈a ^ (b ^ n)⌉₊` and Łuczak's bounded-product tail-cylinder dyadic shell covering.

**Main declarations**

- **Super-exponential sets**: `PaperLib.GenContFract.superExpLimsupSet`, `PaperLib.GenContFract.superExpLimsupSet_def`, `PaperLib.GenContFract.mem_superExpLimsupSet_iff`, `PaperLib.GenContFract.superExpSet`, `PaperLib.GenContFract.superExpSet_def`, `PaperLib.GenContFract.mem_superExpSet_iff`, `PaperLib.GenContFract.superExpNondecLimsupSet`, `PaperLib.GenContFract.superExpNondecLimsupSet_def`, `PaperLib.GenContFract.mem_superExpNondecLimsupSet_iff`, `PaperLib.GenContFract.superExpNondecSet`, `PaperLib.GenContFract.superExpNondecSet_def`, `PaperLib.GenContFract.mem_superExpNondecSet_iff`, `PaperLib.GenContFract.superExpLimsupSet_subset_Ioo`, `PaperLib.GenContFract.superExpSet_subset_Ioo`, `PaperLib.GenContFract.superExpNondecLimsupSet_subset_nondecDigitSet`, `PaperLib.GenContFract.superExpNondecSet_subset_nondecDigitSet`, `PaperLib.GenContFract.superExpSet_subset_superExpLimsupSet`, `PaperLib.GenContFract.superExpNondecSet_subset_superExpSet`, `PaperLib.GenContFract.superExpNondecSet_subset_superExpNondecLimsupSet`, `PaperLib.GenContFract.superExpNondecLimsupSet_subset_superExpLimsupSet`, `PaperLib.GenContFract.superExpNondecSet_subset_superExpLimsupSet`, `PaperLib.GenContFract.irrational_of_mem_superExpLimsupSet`.
- **Ramharter's exact theorem**: `PaperLib.GenContFract.dimH_nondecDigitSet`.
- **Łuczak's super-exponential theorem & witness**: `PaperLib.GenContFract.le_dimH_superExpNondecSet`, `PaperLib.GenContFract.dimH_superExpLimsupSet_le`, `PaperLib.GenContFract.dimH_superExpNondecSet`, `PaperLib.GenContFract.dimH_superExpSet`, `PaperLib.GenContFract.dimH_superExpNondecLimsupSet`, `PaperLib.GenContFract.dimH_superExpLimsupSet`, `PaperLib.GenContFract.infEvalInt_mem_superExpNondecSet`.

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Łuczak 1997](https://doi.org/10.1112/s0025579300011955), *On the fractional dimension of sets of continued fractions*; [Wang & Wu 2008](https://doi.org/10.1016/j.aim.2008.03.006), *Hausdorff dimension of certain sets arising in continued fraction expansions*; [Good 1941](https://doi.org/10.1017/s030500410002171x), *The fractional dimensional theory of continued fractions*


### Prescribed-Interval Continued-Fraction Cantor Sets

`PaperLib.NumberTheory.ContinuedFractions.ContinuedFractionDimension.PrescribedInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/ContinuedFractionDimension/PrescribedInterval.lean) · 9 public theorems · 9 definitions · 900 lines

Hausdorff dimension bounds for prescribed-interval continued-fraction Cantor sets `prescribedDigitSet u v = {x ∈ (0, 1) | ∀ n ≥ 1, u n ≤ cfDigit x n ≤ v n}`, supporting Fang--Ma--Song--Wu scaled-block and multiplicative-block dimension theorems in `PaperLib.NumberTheory.ContinuedFractions.ContinuedFractionDimension.ScaledBlock`.

**Main declarations**

- `PaperLib.GenContFract.prescribedDigitSet`, `PaperLib.GenContFract.prescribedDigitSet_def`, `PaperLib.GenContFract.mem_prescribedDigitSet_iff`.
- `PaperLib.GenContFract.prescribedBranchCount`, `PaperLib.GenContFract.prescribedBranchCount_def`, `PaperLib.GenContFract.prescribedPathDigits`, `PaperLib.GenContFract.prescribedPathDigits_def`, `PaperLib.GenContFract.prescribedPathDigits_zero`, `PaperLib.GenContFract.prescribedPathDigits_succ`, `PaperLib.GenContFract.prescribedCantorLeft`, `PaperLib.GenContFract.prescribedCantorRight`, `PaperLib.GenContFract.prescribedCantorLevelSet`, `PaperLib.GenContFract.prescribedCantorGap`.
- `PaperLib.GenContFract.le_dimH_prescribedDigitSet`, `PaperLib.GenContFract.dimH_prescribedDigitSet_le`, `PaperLib.GenContFract.dimH_prescribedDigitSet_eq_liminf`.

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Wang & Wu 2008](https://doi.org/10.1016/j.aim.2008.03.006), *Hausdorff dimension of certain sets arising in continued fraction expansions*; [Łuczak 1997](https://doi.org/10.1112/s0025579300011955), *On the fractional dimension of sets of continued fractions*; [Good 1941](https://doi.org/10.1017/s030500410002171x), *The fractional dimensional theory of continued fractions*


### Wang--Wu Pressure Sums, Critical Exponents, and Exponential-Growth Dimension

`PaperLib.NumberTheory.ContinuedFractions.ContinuedFractionDimension.PressureExponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/ContinuedFractionDimension/PressureExponent.lean) · 88 public theorems · 17 definitions · 1,495 lines

Flags: 5 formalization caveats

Analytic and thermodynamic theory of full regular continued-fraction Wang--Wu pressure sums `∑_{a_1, …, a_n ∈ A} (1 / (B ^ n * q_n(a_1, …, a_n) ^ 2)) ^ ρ`, stage and asymptotic critical exponents `s_{n, B}(A)` and `s_B(A)`, and the Fang--Ma--Song exponential-growth dimension `S(α) = s_{\exp α}(ℕ_{≥ 1})`:

1. **Alphabets & tuples** (`cfAlphabet`, `cfTruncAlphabet`, `cfTupleSet`): positive partial-quotient alphabets, normalized `n`-tuple sets, concatenation equivalences, and countability/finiteness.
2. **Pressure sums & partition bounds** (`wangWuPressureTerm`, `wangWuPressureSum`): scaling, monotonicity, lower semicontinuity, truncated exhaustion, exact unit Lebesgue measure of the order-`n` cylinder partition, `1 ≤ ∑ 1 / q_n(σ) ^ 2 ≤ 2`, submultiplicativity, and `4 ^ (-ρ)` supermultiplicativity.
3. **Critical exponents & convergence** (`wangWuStageExp`, `wangWuExp`, `wangWuTruncExp`, `wangWuFullExp`): infimum attainment, exact finite-alphabet unit equations, subadditive-maximum bounds, convergence `s_{n, B}(A) → s_B(A)` with uniform rate `|s_{p, B}(A) - s_B(A)| ≤ 5 / p`, and finite-alphabet truncation convergence `s_B({1, …, M}) → s_B(ℕ_{≥ 1})`.
4. **Regularity, boundary values, `(1 / 2, 1)` bounds & limits** (`expGrowthDim`): continuity and antitonicity on `[1, ∞)` and `(0, ∞)`, `wangWuFullExp 1 = 1` and `expGrowthDim α → 1` as `α → 0⁺`, `expGrowthDim α ∈ (1 / 2, 1)` for `0 < α`, and `expGrowthDim α → 1 / 2` as `α → ∞`.

**Main declarations**

- `PaperLib.GenContFract.cfAlphabet`, `PaperLib.GenContFract.cfTruncAlphabet`, `PaperLib.GenContFract.cfTupleSet`, `PaperLib.GenContFract.cfTupleSetZeroEquiv`, `PaperLib.GenContFract.cfTupleSetOneEquiv`, `PaperLib.GenContFract.cfTupleSetAddEquiv`, `PaperLib.GenContFract.countable_cfTupleSet`, `PaperLib.GenContFract.finite_cfTupleSet`, `PaperLib.GenContFract.one_le_of_mem_cfTupleSet`.
- `PaperLib.GenContFract.wangWuPressureTerm`, `PaperLib.GenContFract.wangWuPressureSum`, `PaperLib.GenContFract.wangWuPressureSum_scale_B`, `PaperLib.GenContFract.lowerSemicontinuous_wangWuPressureSum`, `PaperLib.GenContFract.wangWuPressureSum_cfAlphabet_eq_iSup_trunc`, `PaperLib.GenContFract.tsum_volume_cylinder`, `PaperLib.GenContFract.tsum_one_div_cfDenSeq_sq_le_two`, `PaperLib.GenContFract.one_le_tsum_one_div_cfDenSeq_sq`, `PaperLib.GenContFract.wangWuPressureSum_add_le`, `PaperLib.GenContFract.wangWuPressureSum_add_ge_quarter`.
- `PaperLib.GenContFract.wangWuStageExp`, `PaperLib.GenContFract.wangWuExp`, `PaperLib.GenContFract.wangWuTruncExp`, `PaperLib.GenContFract.wangWuFullExp`, `PaperLib.GenContFract.expGrowthDim`, `PaperLib.GenContFract.wangWuPressureSum_wangWuStageExp_le_one`, `PaperLib.GenContFract.wangWuPressureSum_cfTruncAlphabet_eq_one`, `PaperLib.GenContFract.wangWuStageExp_add_le_max`, `PaperLib.GenContFract.tendsto_wangWuStageExp`, `PaperLib.GenContFract.abs_wangWuStageExp_sub_wangWuExp_le`, `PaperLib.GenContFract.tendsto_wangWuTruncExp`, `PaperLib.GenContFract.wangWuFullExp_eq_iSup_wangWuTruncExp`.
- `PaperLib.GenContFract.continuousOn_wangWuExp`, `PaperLib.GenContFract.continuousOn_wangWuFullExp`, `PaperLib.GenContFract.continuousOn_expGrowthDim`, `PaperLib.GenContFract.wangWuFullExp_one`, `PaperLib.GenContFract.tendsto_expGrowthDim_nhdsWithin_zero`, `PaperLib.GenContFract.one_half_lt_wangWuFullExp`, `PaperLib.GenContFract.wangWuFullExp_lt_one`, `PaperLib.GenContFract.expGrowthDim_mem_Ioo`, `PaperLib.GenContFract.tendsto_expGrowthDim_atTop`.

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Wang & Wu 2008](https://doi.org/10.1016/j.aim.2008.03.006), *Hausdorff dimension of certain sets arising in continued fraction expansions*; [Łuczak 1997](https://doi.org/10.1112/s0025579300011955), *On the fractional dimension of sets of continued fractions*; [Good 1941](https://doi.org/10.1017/s030500410002171x), *The fractional dimensional theory of continued fractions*


### Fang--Ma--Song--Wu Scaled-Block and Multiplicative-Block Continued-Fraction Dimensions

`PaperLib.NumberTheory.ContinuedFractions.ContinuedFractionDimension.ScaledBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/ContinuedFractionDimension/ScaledBlock.lean) · 13 public theorems · 4 definitions · 1,082 lines

Flags: 2 formalization caveats

Hausdorff dimension formulas for the Fang--Ma--Song--Wu scaled-block set `scaledBlockSet t = {x ∈ (0, 1) | ∀ n ≥ 1, n * t n ≤ cfDigit x n < (n + 1) * t n}` and the multiplicative-block companion `multBlockSet m = {x ∈ (0, 1) | ∀ n ≥ 1, m n ≤ cfDigit x n < 3 * m n}`.

**Main declarations**

- **Fang--Ma--Song--Wu scaled-block theorem**: `PaperLib.GenContFract.scaledBlockSet`, `PaperLib.GenContFract.scaledBlockSet_def`, `PaperLib.GenContFract.mem_scaledBlockSet_iff`, `PaperLib.GenContFract.scaledBlockExp`, `PaperLib.GenContFract.scaledBlockExp_def`, `PaperLib.GenContFract.dimH_scaledBlockSet`, `PaperLib.GenContFract.scaledBlockSet_subset_of_monotone`, `PaperLib.GenContFract.scaledBlockExp_two_pow`, `PaperLib.GenContFract.dimH_scaledBlockSet_two_pow`.
- **Multiplicative-block `[m n, 3 * m n)` theorem**: `PaperLib.GenContFract.multBlockSet`, `PaperLib.GenContFract.multBlockSet_def`, `PaperLib.GenContFract.mem_multBlockSet_iff`, `PaperLib.GenContFract.multBlockExp`, `PaperLib.GenContFract.multBlockExp_def`, `PaperLib.GenContFract.dimH_multBlockSet`, `PaperLib.GenContFract.multBlockExp_two_pow`, `PaperLib.GenContFract.dimH_multBlockSet_two_pow`.

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Wang & Wu 2008](https://doi.org/10.1016/j.aim.2008.03.006), *Hausdorff dimension of certain sets arising in continued fraction expansions*; [Łuczak 1997](https://doi.org/10.1112/s0025579300011955), *On the fractional dimension of sets of continued fractions*


### Lagrange's Continued Fractions, Diophantine Approximations, and Convergent Transcendence

`PaperLib.NumberTheory.ContinuedFractions.ConvergentTranscendence.LagrangeContinuedFractions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/ConvergentTranscendence/LagrangeContinuedFractions.lean) · 53 public theorems · 2 definitions · 1,002 lines

This module develops the classical regular continued-fraction theory underlying Diophantine approximation and transcendence via convergent growth:

1. **Cassini / continuant determinant identities** (`continuedFraction_determinant_identity`, `continuedFraction_determinant_identity_int`, `continuedFraction_abs_convergent_succ_sub`): unimodularity of consecutive regular continued-fraction convergents over arbitrary ordered fields and in reduced integer form over `ℝ`.
2. **Strict two-sided convergent approximation sandwiches** (`continuedFraction_bestApprox_sandwich`, `continuedFraction_partialQuotient_sandwich`): strict upper and lower bounds on `|x - p_n / q_n|` in terms of consecutive convergent denominators `q_n, q_{n+1}` and the partial quotient `a_{n+1}` for every irrational `x : ℝ`.
3. **Legendre's theorem and Borel--Hurwitz theorems** (`legendre_halfInvSq_isConvergent_real`, `legendre_halfInvSq_sharpness`, `hurwitz_threeConsecutive_one_div_sqrt5`, `hurwitz_infinite_convergents_one_div_sqrt5`, `hurwitz_goldenRatio_sharpness`) together with exact sharpness at `1 / 2` and `1 / √5`.
4. **Full bidirectional Euler--Lagrange theorem** (`HasEventuallyPeriodicCF`, `eulerLagrange_infEvalInt_iff_quadratic`, `eulerLagrange_eventuallyPeriodic_iff_quadratic`): a real number `x` is a quadratic irrational if and only if `x` is irrational and its continued-fraction digit sequence `cfDigit (Int.fract x)` is eventually periodic.
5. **Rapid partial-quotient growth and transcendence** (`HasRapidPartialQuotientGrowth`, `unboundedRapidPartialQuotients_transcendental`, `unboundedRapidPartialQuotients_elem_transcendental`): five-way equivalence between `limsup (log a_{n+1} / log q_n) = ⊤`, super-polynomial partial-quotient growth `∀ M, ∃ᶠ n, q_n ^ M < a_{n+1}`, `Liouville x`, and `TauCeti.irrationalityExponent x = ⊤`, yielding `Transcendental ℚ x` via Liouville's theorem together with `PGL₂(ℚ)` Möbius invariance and vanishing `limsup` for bounded partial quotients.

**Main definitions**

- `PaperLib.NumberTheory.ContinuedFractions.HasEventuallyPeriodicCF`: predicate that a real number is irrational with eventually periodic fractional-part continued-fraction digits.
- `PaperLib.NumberTheory.ContinuedFractions.HasRapidPartialQuotientGrowth`: predicate that a real number is irrational with `limsup (log a_{n+1} / log q_n) = ⊤` in `ℝ≥0∞`.

**Main results**

- Inside `PaperLib.NumberTheory.ContinuedFractions`:
- **Cassini determinant identities**: `continuedFraction_determinant_identity`, `continuedFraction_determinant_identity_succ`, `continuedFraction_determinant_identity_int`, `continuedFraction_determinant_identity_int_succ`, `continuedFraction_determinant_identity_irrational`, `continuedFraction_abs_convergent_succ_sub`.
- **Two-sided approximation sandwiches**: `continuedFraction_abs_sub_convergent_lt`, `continuedFraction_bestApprox_sandwich`, `continuedFraction_partialQuotient_sandwich`.
- **Legendre and Borel--Hurwitz theorems**: `legendre_halfInvSq_isConvergent_real`, `legendre_halfInvSq_sharpness`, `hurwitz_threeConsecutive_one_div_sqrt5`, `hurwitz_infinite_convergents_one_div_sqrt5`, `hurwitz_goldenRatio_sharpness`.
- **Bidirectional Euler--Lagrange theorem**: `eulerLagrange_infEvalInt_iff_quadratic`, `eulerLagrange_eventuallyPeriodic_iff_quadratic`, `eulerLagrange_hasEventuallyPeriodicCF_iff_quadratic`, `eulerLagrange_eventuallyPeriodicFrom_iff_quadratic`, `eulerLagrange_eventuallyPeriodicFrom_even_iff_quadratic`, `HasEventuallyPeriodicCF.hasBoundedPartialQuotients`.
- **Rapid partial-quotient growth and transcendence**: `unboundedRapidPartialQuotients_irrationalityExponent_eq_top`, `unboundedRapidPartialQuotients_liouville`, `unboundedRapidPartialQuotients_transcendental`, `unboundedRapidPartialQuotients_elem_liouville`, `unboundedRapidPartialQuotients_elem_transcendental`, `unboundedRapidPartialQuotients_frequently_transcendental`, `hasRapidPartialQuotientGrowth_iff_irrationalityExponent_eq_top`, `hasRapidPartialQuotientGrowth_iff_liouville`, `hasRapidPartialQuotientGrowth_iff_forall_frequently_den_pow_lt`, `hasRapidPartialQuotientGrowth_iff_forall_exists_den_pow_lt`, `hasRapidPartialQuotientGrowth_mobius_iff`, `hasBoundedPartialQuotients_limsup_log_partialQuotient_eq_zero`, `not_hasRapidPartialQuotientGrowth_of_hasBoundedPartialQuotients`, `not_hasRapidPartialQuotientGrowth_of_isQuadraticIrrational`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; Khinchin 1997, *Continued Fractions*


### Diophantine Convergents, Best Approximations, Legendre, Hurwitz, Lagrange, and Lévy

`PaperLib.NumberTheory.ContinuedFractions.DiophantineConvergents.LegendreHurwitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/DiophantineConvergents/LegendreHurwitz.lean) · 30 public theorems · 1 definitions · 633 lines

This module synthesizes the core theory of Diophantine approximation by regular continued-fraction convergents under `PaperLib.NumberTheory.ContinuedFractionPell`: unimodular continuant `GL (Fin 2) R` matrices and Cassini determinant identities, first- and second-kind best rational approximations (Lagrange--Khinchin characterization), Legendre's `1 / (2 q ^ 2)` theorem with Vahlen's two-consecutive bound and sharpness, Borel's three-convergent theorem, Hurwitz's `1 / (√5 q ^ 2)` theorem with golden-ratio and golden-conjugate sharpness, Lagrange's eventual periodicity and Galois's pure periodicity theorems for real quadratic irrationals, and the Khinchin--Lévy almost-everywhere logarithmic and root growth laws for convergent denominators.

**Main definitions**

- `PaperLib.NumberTheory.ContinuedFractionPell.continuantGL`: unimodular `2 × 2` continuant matrices in `GL (Fin 2) R` associated to `[a₀; a]`.

**Main results**

- `PaperLib.NumberTheory.ContinuedFractionPell.continuantGL_def`, `PaperLib.NumberTheory.ContinuedFractionPell.coe_continuantGL`, `PaperLib.NumberTheory.ContinuedFractionPell.det_continuantGL`, `PaperLib.NumberTheory.ContinuedFractionPell.continuantGL_nil`, `PaperLib.NumberTheory.ContinuedFractionPell.continuantGL_zero_one`, `PaperLib.NumberTheory.ContinuedFractionPell.continuantGL_one_one`, `PaperLib.NumberTheory.ContinuedFractionPell.continuantGL_append`: matrix and determinant API for `continuantGL`.
- `PaperLib.NumberTheory.ContinuedFractionPell.convergentContinuant_det`, `PaperLib.NumberTheory.ContinuedFractionPell.convergentContinuant_det_succ`, `PaperLib.NumberTheory.ContinuedFractionPell.convergent_isCoprime_num_den`, `PaperLib.NumberTheory.ContinuedFractionPell.convergent_num_mul_den_sub`: Cassini determinant and coprimality identities for regular continued fractions and real convergents.
- `PaperLib.NumberTheory.ContinuedFractionPell.bestApproxSecondKind_isConvergent`, `PaperLib.NumberTheory.ContinuedFractionPell.bestApproxSecondKind_real_convergent`, `PaperLib.NumberTheory.ContinuedFractionPell.convergent_isBestApproxSecondKind`, `PaperLib.NumberTheory.ContinuedFractionPell.bestApproxSecondKind_implies_firstKind`: Lagrange--Khinchin correspondence between second-kind best rational approximations and convergents.
- `PaperLib.NumberTheory.ContinuedFractionPell.legendre_coprime_nums_dens_eq`, `PaperLib.NumberTheory.ContinuedFractionPell.legendre_halfInvSq_isConvergent`, `PaperLib.NumberTheory.ContinuedFractionPell.legendre_real_convergent_eq`, `PaperLib.NumberTheory.ContinuedFractionPell.vahlen_twoConsecutive_halfInvSq`, `PaperLib.NumberTheory.ContinuedFractionPell.legendre_halfInvSq_sharpness`: Legendre's criterion, Vahlen's consecutive-convergent inequality, and sharpness of `1 / 2`.
- `PaperLib.NumberTheory.ContinuedFractionPell.borel_threeConsecutive_one_div_sqrt5`, `PaperLib.NumberTheory.ContinuedFractionPell.borel_threeConsecutive_genContFract`, `PaperLib.NumberTheory.ContinuedFractionPell.hurwitz_infinite_one_div_sqrt5`, `PaperLib.NumberTheory.ContinuedFractionPell.hurwitz_infinite_convergents_one_div_sqrt5`, `PaperLib.NumberTheory.ContinuedFractionPell.hurwitz_goldenRatio_sharpness`, `PaperLib.NumberTheory.ContinuedFractionPell.hurwitz_goldenConj_sharpness`: Borel's three-convergent theorem, Hurwitz's theorem, and sharpness of `1 / √5`.
- `PaperLib.NumberTheory.ContinuedFractionPell.lagrange_quadraticIrrational_eventuallyPeriodic`, `PaperLib.NumberTheory.ContinuedFractionPell.lagrange_purelyPeriodic_iff_reduced`: Lagrange's theorem on eventual periodicity of quadratic irrationals and Galois's characterization of purely periodic expansions.
- `PaperLib.NumberTheory.ContinuedFractionPell.levy_ae_tendsto_nthRoot_convergent_den`, `PaperLib.NumberTheory.ContinuedFractionPell.levy_ae_tendsto_log_convergent_den`: Khinchin--Lévy almost-everywhere denominator growth theorems.

**Sources**: [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Hurwitz 1891](https://doi.org/10.1007/bf01206656), *Ueber die angenäherte Darstellung der Irrationalzahlen durch rationale Brüche*; [Good 1941](https://doi.org/10.1017/s030500410002171x), *The fractional dimensional theory of continued fractions*


### Gauss Measure Invariance, Kuzmin--Wirsing Decay, Serret Equivalence, and Borel--Bernstein

`PaperLib.NumberTheory.ContinuedFractions.GaussKuzminLevyKhinchin.GaussKuzminErgodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/GaussKuzminLevyKhinchin/GaussKuzminErgodic.lean) · 20 public theorems · 0 definitions · 821 lines

This module develops four central pillars of the metric and algebraic theory of regular continued fractions under standard Lean axioms:

1. **Gauss Measure Invariance and Partial-Quotient Law**: invariance of `GenContFract.gaussMeasure` under `GenContFract.gaussMap` and all its iterates, explicit integral formula for `gaussMeasure.real`, and the Gauss--Kuzmin partial-quotient distribution `log₂(1 + 1 / (k(k+2)))`.
2. **Gauss--Kuzmin--Wirsing Contraction and Lebesgue CDF Decay**: geometric `(23 / 24)^n` Lipschitz and supremum-norm contraction of `GenContFract.gaussMarkovOp` (and `GenContFract.gaussTransferOp`), Wirsing's sharper `(1 / 3)^n` pointwise and `L¹([0, 1])` contraction `perronFrobeniusTransfer_wirsingContraction` for `GenContFract.gaussTransferOp` on `C¹([0, 1])` densities, and uniform geometric decay of the Lebesgue CDF to `GenContFract.gaussCDF`.
3. **Serret's Theorem (`GL₂(ℤ)` Equivalence ↔ Tail Equivalence)**: building on `SerretOrbitEquivalence`, `serretTheorem_gl2zOrbit_iff_sameContinuedTail` characterizes `GL (Fin 2) ℤ`-equivalence of two irrationals by eventual equality of their partial quotients.
4. **Borel--Bernstein 0--1 Dichotomy**: mutual absolute continuity between `gaussMeasure` and Lebesgue measure on `[0, 1)`, and the Borel--Bernstein convergence/divergence 0--1 law under both Lebesgue measure and Gauss measure.

**Main results**

- `PaperLib.NumberTheory.ContinuedFractions.gaussContinuedFractionMap_preserves_gaussMeas`, `PaperLib.NumberTheory.ContinuedFractions.gaussMeasure_partialQuotient_eq`: Gauss measure invariance and the Gauss--Kuzmin partial-quotient law.
- `PaperLib.NumberTheory.ContinuedFractions.kuzmin_gaussMarkovOp_sup_decay`, `PaperLib.NumberTheory.ContinuedFractions.kuzmin_lebesgue_cdf_uniform_decay`, `PaperLib.NumberTheory.ContinuedFractions.perronFrobeniusTransfer_wirsingContraction`: Kuzmin `(23 / 24)^n` and Wirsing `(1 / 3)^n` geometric contraction theorems.
- `PaperLib.NumberTheory.ContinuedFractions.serretTheorem_gl2zOrbit_iff_sameContinuedTail`: Serret's theorem for regular continued-fraction partial-quotient tails.
- `PaperLib.NumberTheory.ContinuedFractions.borelBernstein_growth_dichotomy`, `PaperLib.NumberTheory.ContinuedFractions.borelBernstein_gaussMeasure_dichotomy`: Borel--Bernstein 0--1 dichotomy under Lebesgue and Gauss measures.

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Wirsing 1974](https://doi.org/10.4064/aa-24-5-507-528), *On the theorem of Gauss-Kusmin-Lévy and a Frobenius-type theorem for function spaces*; [Kalpazidou 1986](https://doi.org/10.2140/pjm.1986.123.103), *On a problem of Gauss-Kuzmin type for continued fraction with odd partial quotients*


### Serret's Theorem on `GL₂(ℤ)` Equivalence and Continued-Fraction Tails

`PaperLib.NumberTheory.ContinuedFractions.GaussKuzminLevyKhinchin.SerretOrbitEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/GaussKuzminLevyKhinchin/SerretOrbitEquivalence.lean) · 9 public theorems · 4 definitions · 673 lines

Flags: 1 formalization caveat

This module formalizes J.-A. Serret's classical equivalence theorem for regular continued fractions under standard Lean axioms. Two irrational real numbers lie in the same projective `GL (Fin 2) ℤ`-orbit if and only if their regular continued-fraction expansions have eventually identical tails (equivalently, their Gauss complete-quotient orbits eventually collide).

**Main definitions**

- `PaperLib.NumberTheory.ContinuedFractions.gl2zAction`: the projective linear fractional action `(a x + b) / (c x + d)` of an integer `2 × 2` matrix on `ℝ`.

**Main results**

- `PaperLib.NumberTheory.ContinuedFractions.gl2zAction_denom_ne_zero`, `PaperLib.NumberTheory.ContinuedFractions.gl2zAction_mul`, `PaperLib.NumberTheory.ContinuedFractions.gl2zAction_irrational`, `PaperLib.NumberTheory.ContinuedFractions.gl2zAction_inv_eq_iff`: group action properties and preservation of irrationality for `gl2zAction` on `ℝ \ ℚ`.
- `PaperLib.NumberTheory.ContinuedFractions.sameContinuedTail_iff_sameCfIter`: eventual equality of partial-quotient tails is equivalent to collision of `Dynamics.cfIter` orbits.
- `PaperLib.NumberTheory.ContinuedFractions.serretTheorem_gl2zOrbit_iff_sameCfIter`: Serret's theorem characterizing `GL (Fin 2) ℤ`-orbit equivalence of irrationals via `Dynamics.cfIter` collision.

**Sources**: [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Hurwitz 1891](https://doi.org/10.1007/bf01206656), *Ueber die angenäherte Darstellung der Irrationalzahlen durch rationale Brüche*; [Wirsing 1974](https://doi.org/10.4064/aa-24-5-507-528), *On the theorem of Gauss-Kusmin-Lévy and a Frobenius-type theorem for function spaces*


### Wirsing Weighted Derivative Contraction for the Gauss--Kuzmin Transfer Operator

`PaperLib.NumberTheory.ContinuedFractions.GaussKuzminLevyKhinchin.WirsingContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/GaussKuzminLevyKhinchin/WirsingContraction.lean) · 13 public theorems · 15 definitions · 1,338 lines

This module proves Eduard Wirsing's `C¹` weighted derivative contraction theorem for the Gauss--Kuzmin Markov operator `GenContFract.gaussMarkovOp` and transfer operator `GenContFract.gaussTransferOp` on `[0, 1]` with explicit geometric contraction rate `1 / 3` (sharpening the Lipschitz rate `23 / 24`) under standard Lean axioms.

**Main definitions**

- `PaperLib.NumberTheory.ContinuedFractions.wirsingWeightShift`: Wirsing's shift parameter `a = 13 / 10`.
- `PaperLib.NumberTheory.ContinuedFractions.wirsingDerivWeight`: weight `x ↦ (a + x)²` on `[0, 1]`.
- `PaperLib.NumberTheory.ContinuedFractions.gaussMarkovOpDeriv`: formal termwise derivative series for `GenContFract.gaussMarkovOp u`.

**Main results**

- `PaperLib.NumberTheory.ContinuedFractions.hasDerivWithinAt_gaussMarkovOp`, `PaperLib.NumberTheory.ContinuedFractions.gaussMarkovOpDeriv_eq_abel`: termwise differentiation of `GenContFract.gaussMarkovOp u` on `[0, 1]` and Abel summation by parts.
- `PaperLib.NumberTheory.ContinuedFractions.wirsing_gaussMarkovOp_derivative_contraction`, `PaperLib.NumberTheory.ContinuedFractions.wirsing_gaussMarkovOp_iterate_derivative_contraction`: one-step and iterated `(1 / 3)^n` contraction of the weighted derivative seminorm.
- `PaperLib.NumberTheory.ContinuedFractions.wirsing_gaussMarkovOp_iterate_sup_decay`, `PaperLib.NumberTheory.ContinuedFractions.wirsing_gaussTransferOp_iterate_sup_decay`, `PaperLib.NumberTheory.ContinuedFractions.wirsing_lebesgue_cdf_geometric_decay`: geometric `(1 / 3)^n` convergence of Markov iterates, transfer operator iterates, and Lebesgue CDFs.

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Wirsing 1974](https://doi.org/10.4064/aa-24-5-507-528), *On the theorem of Gauss-Kusmin-Lévy and a Frobenius-type theorem for function spaces*; [Kalpazidou 1986](https://doi.org/10.2140/pjm.1986.123.103), *On a problem of Gauss-Kuzmin type for continued fraction with odd partial quotients*


### Minkowski's Question Mark Function: Series, Functional Equations, Continuity, and Dyadic Bounds

`PaperLib.NumberTheory.ContinuedFractions.MinkowskiQuestionMark.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/MinkowskiQuestionMark/Basic.lean) · 37 public theorems · 5 definitions · 1,482 lines

Flags: 1 formalization caveat

This module defines Minkowski's question mark function `PaperLib.Real.minkowskiQuestion` on `ℝ` via the Denjoy–Salem alternating series `PaperLib.Real.minkowskiSeries` over canonical Gauss partial quotients `GenContFract.cfDigit` and establishes its fundamental arithmetic, order-theoretic, topological, and approximation properties:

1. **Denjoy–Salem series and definition**: `PaperLib.Real.minkowskiTerm`, unconditional absolute summability `PaperLib.Real.summable_minkowskiTerm` (for all sequences `ℕ → ℕ`), `PaperLib.Real.minkowskiSeries`, and `PaperLib.Real.minkowskiQuestion x = ⌊x⌋ + minkowskiSeries (cfDigit (Int.fract x))`.
2. **Rational and infinite continued-fraction formulas**: integer translation equivariance `PaperLib.Real.minkowskiQuestion_add_intCast`, exact finite-list formula `PaperLib.Real.minkowskiQuestion_finEvalList` (covering `[]`, `[1]`, and non-canonical tails ending in `1`), exact infinite-expansion formula `PaperLib.Real.minkowskiQuestion_infEvalInt`, and concrete evaluations at `0`, `1`, `1 / 2`, `1 / 3`, and `2 / 3`.
3. **Functional equations and reflection symmetry**: the generalized Gauss-branch step `PaperLib.Real.minkowskiQuestion_one_div_natCast_add`, the unit-interval Stern–Brocot equations `PaperLib.Real.minkowskiQuestion_div_add_one` and `PaperLib.Real.minkowskiQuestion_inv_add_one`, and global reflection symmetry `PaperLib.Real.minkowskiQuestion_one_sub`.
4. **Order, continuity, and dyadic characterization**: `PaperLib.Real.strictMono_minkowskiQuestion`, `PaperLib.Real.monotone_minkowskiQuestion`, `PaperLib.Real.continuous_minkowskiQuestion`, unit-interval equivalences, odd-numerator dyadic values `PaperLib.Real.exists_odd_mul_div_two_pow_minkowskiQuestion`, and full dyadic rationality `PaperLib.Real.exists_int_div_two_pow_minkowskiQuestion`.
5. **Cylinder and alternating-tail difference bounds**: quantitative approximation bounds between infinite and finite evaluations, appended continued-fraction words, and points in the same closed continued-fraction cylinder.

**Main declarations**

- `PaperLib.Real.minkowskiTerm`, `PaperLib.Real.summable_minkowskiTerm`, `PaperLib.Real.minkowskiSeries`, `PaperLib.Real.minkowskiQuestion`: Denjoy–Salem term, unconditional summability, infinite series, and Minkowski's question mark function on `ℝ`.
- `PaperLib.Real.minkowskiQuestion_add_intCast`, `PaperLib.Real.minkowskiQuestion_finEvalList`, `PaperLib.Real.minkowskiQuestion_infEvalInt`: translation equivariance and exact continued-fraction series evaluations.
- `PaperLib.Real.minkowskiQuestion_one_div_natCast_add`, `PaperLib.Real.minkowskiQuestion_div_add_one`, `PaperLib.Real.minkowskiQuestion_inv_add_one`, `PaperLib.Real.minkowskiQuestion_one_sub`: Gauss-branch, Stern–Brocot, and reflection functional equations.
- `PaperLib.Real.strictMono_minkowskiQuestion`, `PaperLib.Real.monotone_minkowskiQuestion`, `PaperLib.Real.continuous_minkowskiQuestion`, `PaperLib.Real.minkowskiQuestion_mem_Icc_iff`, `PaperLib.Real.minkowskiQuestion_mem_Ioo_iff`, `PaperLib.Real.minkowskiQuestion_mem_Ico_iff`: strict monotonicity, continuity, and unit-interval characterizations.
- `PaperLib.Real.exists_odd_mul_div_two_pow_minkowskiQuestion`, `PaperLib.Real.exists_int_div_two_pow_minkowskiQuestion`: dyadic characterization of rational values.
- `PaperLib.Real.abs_minkowskiQuestion_infEvalInt_sub_finEvalList_le`, `PaperLib.Real.abs_minkowskiQuestion_infEvalInt_sub_finEvalList_le_one_div_two_pow`, `PaperLib.Real.abs_minkowskiQuestion_finEvalList_append_sub_le`, `PaperLib.Real.abs_minkowskiQuestion_sub_le_of_mem_closedCylinder`: tail and cylinder difference bounds.

**Sources**: [Salem 1943](https://doi.org/10.1090/s0002-9947-1943-0007929-6), *On Some Singular Monotonic Functions Which Are Strictly Increasing*; [Kesseböhmer & Stratmann 2008](https://doi.org/10.1016/j.jnt.2007.12.010), *Fractal analysis for sets of non-differentiability of Minkowski's question mark function*


### Continuant Spectral Growth and the Dushistova–Moshchevitin Derivative Criterion

`PaperLib.NumberTheory.ContinuedFractions.MinkowskiQuestionMark.Derivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/MinkowskiQuestionMark/Derivative.lean) · 26 public theorems · 5 definitions · 1,280 lines

Establishes the Euclidean step-matrix spectral bound for simple continued-fraction continuants, a general cylinder-ratio criterion ensuring `HasDerivAt PaperLib.Real.minkowskiQuestion 0 x`, and Theorem 2 of Dushistova and Moshchevitin (2010):

1. **Euclidean spectral norm bound (`PaperLib.Real.perronEigenvalue`, `PaperLib.GenContFract.continuant_le_prod_perronEigenvalue`)**: bounds the Euclidean norm of `[[j, 1], [1, 0]] * (u, v)^T` by the Perron eigenvalue `λ_j = (j + √(j^2 + 4)) / 2` and deduces `K(a) ≤ √(K(a)^2 + K(a.tail)^2) ≤ ∏_{d ∈ a} λ_d` for nonempty positive integer lists `a`.
2. **General cylinder-ratio criterion** **(`PaperLib.Real.hasDerivAt_minkowskiQuestion_zero_of_tendsto`)**: proves the uniform origin secant bound `?(u) / u ≤ 2` (`0 < u ≤ 1`), the local jump bound `|?(η) - ?(θ)| / |η - θ| ≤ 6` across a first-digit cylinder `(1 / (m + 1), 1 / m)`, cylinder localization around irrational points `x ∈ (0, 1)`, and `HasDerivAt PaperLib.Real.minkowskiQuestion 0 x` whenever `q_t(x)^2 / 2^(a_1(x) + ⋯ + a_t(x)) → 0`.
3. **Dushistova–Moshchevitin criterion** **(`PaperLib.Real.hasDerivAt_minkowskiQuestion_zero_of_kappa_lt_liminf`)**: proves strict concavity of `f(x) = log λ_x - (x / 2) log 2` on `[0, ∞)`, establishes rigorous bounds `0.057339 < L_4 < 0.057345`, `-0.085638 < L_5 < -0.085635`, and `κ_2 = (4 L_5 - 5 L_4) / (L_5 - L_4) ∈ (4.401, 4.402)`, bounds `L_j` by the secant line through `(4, L_4)` and `(5, L_5)` for all `j ≥ 1`, deduces `HasDerivAt PaperLib.Real.minkowskiQuestion 0 x` whenever `κ_2 < liminf_{t → ∞} (a_1(x) + ⋯ + a_t(x)) / t`, and verifies the quadratic irrational witness `[0; 4, 5, 4, 5, …] = (√30 - 5) / 2`.

**Main declarations**

- `PaperLib.Real.perronEigenvalue`, `PaperLib.Real.perronEigenvalue_def`, `PaperLib.Real.perronEigenvalue_zero`, `PaperLib.Real.one_le_perronEigenvalue`, `PaperLib.Real.perronEigenvalue_pos`, `PaperLib.Real.perronEigenvalue_sq`, `PaperLib.Real.simpStepMatrix_euclid_sq`, `PaperLib.Real.sqrt_simpStepMatrix_euclid_le`: Perron eigenvalue and Euclidean step-matrix norm bound.
- `PaperLib.GenContFract.sqrt_continuant_sq_add_tail_sq_le`, `PaperLib.GenContFract.continuant_le_prod_perronEigenvalue`: Euclidean and scalar spectral upper bounds for continuants of positive integer lists.
- `PaperLib.Real.minkowskiQuestion_div_le_two`, `PaperLib.Real.abs_minkowskiQuestion_sub_div_le_six`, `PaperLib.Real.abs_minkowskiQuestion_sub_div_le_of_mem_closedCylinder`, `PaperLib.Real.hasDerivAt_minkowskiQuestion_zero_of_tendsto`: origin secant bound, first-digit jump bound, cylinder localization ratio bound, and general zero-derivative criterion.
- `PaperLib.Real.dmLogGrowth`, `PaperLib.Real.dmLogGrowth_zero`, `PaperLib.Real.dmL`, `PaperLib.Real.dmL_zero`, `PaperLib.Real.dushistovaMoshchevitinKappa`, `PaperLib.Real.hasDerivAt_dmLogGrowth`, `PaperLib.Real.strictConcaveOn_dmLogGrowth`, `PaperLib.Real.dmL_four_bounds`, `PaperLib.Real.dmL_five_bounds`, `PaperLib.Real.dushistovaMoshchevitinKappa_bounds`, `PaperLib.Real.dmL_le_secant`, `PaperLib.Real.hasDerivAt_minkowskiQuestion_zero_of_kappa_lt_liminf`, `PaperLib.Real.hasDerivAt_minkowskiQuestion_zero_sqrt_thirty_sub_five_div_two`: Dushistova–Moshchevitin concave logarithmic potential, threshold constant `κ_2`, derivative criterion, and `[4, 5, …]` quadratic irrational witness.

**Sources**: [Dushistova, Kan & Moshchevitin 2013](https://doi.org/10.1016/j.jmaa.2012.12.058), *Differentiability of the Minkowski question mark function*; [Kesseböhmer & Stratmann 2008](https://doi.org/10.1016/j.jnt.2007.12.010), *Fractal analysis for sets of non-differentiability of Minkowski's question mark function*; [Salem 1943](https://doi.org/10.1090/s0002-9947-1943-0007929-6), *On Some Singular Monotonic Functions Which Are Strictly Increasing*


### Folding Lemmas and Interval Bracketing for Minkowski's Question Mark Function

`PaperLib.NumberTheory.ContinuedFractions.MinkowskiQuestionMark.Folding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/MinkowskiQuestionMark/Folding.lean) · 23 public theorems · 2 definitions · 1,471 lines

Develops the Euler–Muir continuant and Galois reversal calculus for trailing-`1` splitting, the Gayfulin–Shulga folding lemma in both parity cases, a general continued-fraction digit sandwich lemma on fundamental cylinders, and Shulga's interval-folding corollary for finite and infinite extensions of continued fractions with a large partial quotient:

1. **Trailing-1 splitting and folded transfer matrices**: exact formulas for `continuantMatrix (b' ++ [1])` and `continuantMatrix (1 :: b'.reverse)` over any ring / commutative ring (`b' := b.dropLast ++ [b.getLast hb - 1]`), plus exact entry evaluations of the folded transfer matrix `M(b' ++ [1, z] ++ b.reverse)`.
2. **Canonical rational continued fractions and reduced-fraction matching**: extraction of canonical finite simple continued fractions (`2 ≤ b.getLast`) for rationals in `(0, 1)` and coprime continuant denominator identification against dyadic rationals `u / 2 ^ M`.
3. **Continued-fraction digit sandwich lemma**: cylinder-interior bracketing for any real or rational `Z` strictly between `finEvalList 0 (p ++ x :: xs)` and `finEvalList 0 (p ++ y :: ys)`, pinning down the prefix digits of `Z` and bounding its next partial quotient between `min x y` and `max x y`.
4. **Gayfulin–Shulga folding and Shulga's interval-folding corollary**: exact folded continued fractions for `?(finEvalList 0 (a ++ [a.sum + s]))` in both parity cases `(a.length + 1) % 2 = b.length % 2` and `(a.length + 2) % 2 = b.length % 2`, extension to arbitrary finite suffixes `c` (`PaperLib.Real.shulga_interval_folding_fin`) and infinite sequences `seq` (`PaperLib.Real.shulga_interval_folding_inf`), dyadic surjectivity on `ℚ`, and concrete witnesses including the `[2, 2]` boundary case `?(√2 - 1) = 2 / 5`.

**Main declarations**

- `PaperLib.GenContFract.continuantMatrix_one_one_eq`, `PaperLib.GenContFract.continuantMatrix_trailing_one_eq_mul`, `PaperLib.GenContFract.continuantMatrix_trailing_one`, `PaperLib.GenContFract.continuantMatrix_one_cons_reverse_dropLast`, `PaperLib.GenContFract.continuant_trailing_one_concat`, `PaperLib.GenContFract.continuantMatrix_folded_entries`: trailing-`1` splitting and folded transfer-matrix entry identities.
- `PaperLib.GenContFract.finEvalList_zero_eq_div_continuant`, `PaperLib.GenContFract.isCoprime_continuant_tail_self`, `PaperLib.GenContFract.continuant_eq_of_finEvalList_eq_div`, `PaperLib.GenContFract.continuant_dvd_of_finEvalList_eq_div`, `PaperLib.GenContFract.exists_canonical_finEvalList_of_mem_Ioo_rat`: canonical rational continued-fraction extraction and coprime continuant matching.
- `PaperLib.GenContFract.finEvalList_append_mem_closedCylinder`, `PaperLib.GenContFract.finEvalList_append_mem_openCylinder`, `PaperLib.GenContFract.cfDigit_between_finEvalList`, `PaperLib.GenContFract.exists_finEvalList_between`: cylinder membership and continued-fraction digit sandwich lemmas.
- `PaperLib.Real.exists_rat_minkowskiQuestion_eq_div_two_pow`, `PaperLib.Real.not_exists_div_two_pow_minkowskiQuestion_of_irrational`: dyadic surjectivity on `ℚ` and non-dyadicity of irrational values of `minkowskiQuestion`.
- `PaperLib.Real.gayfulinShulga_folding_even`, `PaperLib.Real.gayfulinShulga_folding_odd`, `PaperLib.Real.gayfulinShulga_folding`: Gayfulin–Shulga folding lemma in both parity cases.
- `PaperLib.Real.shulga_interval_folding_fin`, `PaperLib.Real.shulga_interval_folding_strictBetween`, `PaperLib.Real.shulga_interval_folding_inf`: Shulga's interval-folding corollaries.

**Sources**: [Gayfulin & Shulga 2020](https://doi.org/10.4064/aa181209-18-9), *Diophantine properties of fixed points of Minkowski question mark function*; [Salem 1943](https://doi.org/10.1090/s0002-9947-1943-0007929-6), *On Some Singular Monotonic Functions Which Are Strictly Increasing*; [Series 1985](https://doi.org/10.1112/jlms/s2-31.1.69), *The Modular Surface and Continued Fractions*


### Balanced $p$-adic Digits and Browkin Floor Functions

`PaperLib.NumberTheory.ContinuedFractions.Padic.BalancedDigits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/Padic/BalancedDigits.lean) · 91 public theorems · 9 definitions · 817 lines

This module develops balanced base-$p$ representatives and Browkin's rational floor functions $s, t, \tilde{t} : \mathbb{Q}_p \to \mathbb{Q}$ used in $p$-adic continued fraction algorithms.

**Main declarations**

- `PaperLib.Padic.balancedDigitSet`, `PaperLib.Padic.browkinSetJ`, `PaperLib.Padic.browkinSetK`: balanced integer digit set and Browkin rational sets $J_p$ and $K_p$.
- `PaperLib.Padic.eq_of_mem_browkinSetK_of_norm_sub_le_one`, `PaperLib.Padic.eq_of_mem_browkinSetJ_of_norm_sub_lt_one`: $p$-adic separation lemmas on $K_p$ and $J_p$ (Bedocchi's separation lemma).
- `PaperLib.PadicInt.balancedAppr`, `PaperLib.PadicInt.norm_sub_balancedAppr_le`, `PaperLib.PadicInt.abs_balancedAppr_lt_pow_div_two`: balanced approximations of $p$-adic integers modulo $p^n$.
- `PaperLib.Padic.poleOrder`, `PaperLib.Padic.shiftedInt`: pole order and shifted $p$-adic integer associated to $x \in \mathbb{Q}_p$.
- `PaperLib.Padic.browkinS`, `PaperLib.Padic.browkinT`, `PaperLib.Padic.browkinTMod`: Browkin's floor functions $s, t, \tilde{t} : \mathbb{Q}_p \to \mathbb{Q}$, their approximation bounds, ranges, uniqueness characterizations, odd-prime negation symmetries, and translation invariance.

**Literature-linked results**

- *theorem, exact match* — Existence, uniqueness, and ultrametric approximation bounds |x - s(x)|_p &lt; 1 and |x - t(x)|_p &lt;= 1 for Browkin floor functions. (91 declarations; Browkin 1978; Browkin 2000; Hirsh & Washington 2011)

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Schikhof 1985](https://doi.org/10.1017/cbo9780511623844), *Ultrametric Calculus*; [Browkin 1978](https://doi.org/10.1515/dema-1978-0108), *Continued fractions in local fields, I*; [Browkin 2000](https://doi.org/10.1090/s0025-5718-00-01296-5), *Continued fractions in local fields, II*; [Hirsh & Washington 2011](https://doi.org/10.1007/s11139-010-9266-x), *P-adic continued fractions*


### Browkin I, Browkin II, and Browkin II* $p$-adic Continued Fraction Algorithms

`PaperLib.NumberTheory.ContinuedFractions.Padic.Browkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/Padic/Browkin.lean) · 128 public theorems · 18 definitions · 1,451 lines

Flags: 1 formalization caveat

Develops Browkin's $p$-adic continued fraction algorithms on $\mathbb{Q}_p$:

- **Browkin I**: $b_n = s(\alpha_n)$, $\alpha_{n+1} = (\alpha_n - b_n)^{-1}$ ($0^{-1} = 0$ termination sentinel).
- **Browkin II**: alternates $s$ at even indices with $t$ / $\tilde{t}$ at odd indices, keeping $\|\alpha_{2k+1}\|_p > 1$ and $\|\alpha_{2k+2}\|_p = 1$.
- **Browkin II***: swaps the parity of Browkin II, giving one-step shift duality with Browkin II.
- **Periodicity and Vieta norm bridge**: canonical periodicity and minimal preperiod/period predicates, evenness of periods, limit-uniqueness complete-quotient periodicity, shift duality, odd-prime negation symmetry, quadratic irrationality, and Vieta norm product formulas.

**Main declarations**

- Browkin I: `PaperLib.Padic.browkinOneStep`, `PaperLib.Padic.browkinOneCQ`, `PaperLib.Padic.browkinOnePQ`, `PaperLib.Padic.browkinOne_terminates_rat`, `PaperLib.Padic.browkinOne_nonterminating_convergence`.
- Browkin II / II*: `PaperLib.Padic.browkinTwoOddFloor`, `PaperLib.Padic.browkinTwoCQ`, `PaperLib.Padic.browkinTwoPQ`, `PaperLib.Padic.browkinTwoStarCQ`, `PaperLib.Padic.browkinTwoStarPQ`, shift duality, convergent formulas, and convergence.
- Periodicity, termination & Vieta: `PaperLib.Padic.IsPurelyPeriodicBrowkinTwo`, `PaperLib.Padic.IsPeriodicBrowkinTwo`, `PaperLib.Padic.HasMinPreperiodBrowkinTwo`, `PaperLib.Padic.HasMinPeriodBrowkinTwo` (and `*Star` counterparts), `PaperLib.Padic.browkinTwo_terminates_of_ratCast`, `PaperLib.Padic.browkinTwoStar_terminates_of_ratCast`, `PaperLib.Padic.exists_quad_eq_zero_of_purelyPeriodic_cf`, `PaperLib.Padic.norm_mul_quadConj_of_purelyPeriodic_*`.
- Witnesses: `PaperLib.Padic.not_isPeriodicBrowkinTwo_zero`, `PaperLib.Padic.exists_purelyPeriodicBrowkinTwo_five`.

**Literature-linked results**

- *theorem, exact match* — Ultrametric convergence to the input p-adic number, rational termination of Browkin I, parity norm alternation of Browkin II, and shift duality. (128 declarations; Browkin 1978; Browkin 2000; Hirsh & Washington 2011)

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Schikhof 1985](https://doi.org/10.1017/cbo9780511623844), *Ultrametric Calculus*; [Browkin 1978](https://doi.org/10.1515/dema-1978-0108), *Continued fractions in local fields, I*; [Browkin 2000](https://doi.org/10.1090/s0025-5718-00-01296-5), *Continued fractions in local fields, II*; [Hirsh & Washington 2011](https://doi.org/10.1007/s11139-010-9266-x), *P-adic continued fractions*


### Sequence-Indexed Continued-Fraction Convergents and $p$-adic Ultrametric Convergence

`PaperLib.NumberTheory.ContinuedFractions.Padic.Convergents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/Padic/Convergents.lean) · 54 public theorems · 2 definitions · 817 lines

This module develops the algebraic and $p$-adic ultrametric theory of sequence-indexed simple continued-fraction convergents `A_n / B_n` for a partial-quotient sequence `b : ℕ → R`:

1. **Sequence-indexed convergents and continuant bridge**: `PaperLib.GenContFract.seqNum` (`A_n`) and `PaperLib.GenContFract.seqDen` (`B_n`) over any `Semiring`, linked directly to `GenContFract.continuant` (`seqNum_eq_continuant_reverse`, `seqDen_eq_continuant_reverse`, `seqNum_eq_continuant`, `seqDen_eq_continuant`), with homomorphism functoriality, prefix congruence, shift identities (`seqNum_eq_seqDen_pred`, `seqNum_zero_head`), negation parity, Euler–Wallis determinant `A_n B_{n+1} - A_{n+1} B_n = (-1) ^ (n + 1)`, and adjacent coprimality `IsCoprime A_n B_n`.
2. **Finite and global Möbius tail identities over fields**: product evaluation `α (n + 2) * B_{n+1} + B_n = ∏ i ∈ range (n + 2), α (i + 1)`, linear and fractional Möbius tail identities, finite termination `α 0 = A_N / B_N`, convergent remainders, and periodic quadratic equations for period `1` and period `m + 2`.
3. **Ultrametric ($p$-adic) norms, valuations, and convergence**: under the unified Browkin I / II / II* condition `∀ i ≥ 1, 1 ≤ ‖b i‖ ∧ 1 < ‖b i‖ * ‖b (i + 1)‖` in `ℚ_[p]`, exact norm and valuation formulas for `B_n`, for `A_n` (`1 ≤ ‖b 0‖`, `1 < ‖b 0‖ * ‖b 1‖`), and the shifted `b 0 = 0` formulas (`n ≥ 1`); exponential growth `(p : ℝ) ^ (n / 2) ≤ ‖B_n‖`; ultrametric Cauchy convergence of `A_n / B_n`; and exact limit identification `A_n / B_n → α 0`.

**Main declarations**

- `PaperLib.GenContFract.seqNum`, `PaperLib.GenContFract.seqDen`, `PaperLib.GenContFract.seqNum_eq_continuant_reverse`, `PaperLib.GenContFract.seqDen_eq_continuant_reverse`, `PaperLib.GenContFract.seqNum_eq_continuant`, `PaperLib.GenContFract.seqDen_eq_continuant`, `PaperLib.GenContFract.map_seqNum`, `PaperLib.GenContFract.map_seqDen`, `PaperLib.GenContFract.seqNum_congr`, `PaperLib.GenContFract.seqDen_congr`, `PaperLib.GenContFract.seqNum_eq_seqDen_pred`, `PaperLib.GenContFract.seqNum_zero_head`, `PaperLib.GenContFract.seqNum_neg`, `PaperLib.GenContFract.seqDen_neg`, `PaperLib.GenContFract.seqNum_mul_seqDen_succ_sub`, `PaperLib.GenContFract.isCoprime_seqNum_seqDen`.
- `PaperLib.GenContFract.seqNum_div_seqDen_succ_sub`, `PaperLib.GenContFract.cf_tail_den_eq_prod_of_le`, `PaperLib.GenContFract.cf_tail_den_ne_zero_of_le`, `PaperLib.GenContFract.cf_tail_linear_zero`, `PaperLib.GenContFract.cf_tail_linear_of_le`, `PaperLib.GenContFract.cf_tail_div_of_le`, `PaperLib.GenContFract.cf_tail_sub_conv_of_le`, `PaperLib.GenContFract.cf_eq_seqNum_div_seqDen_of_eq`, `PaperLib.GenContFract.cf_tail_linear`, `PaperLib.GenContFract.cf_tail_div`, `PaperLib.GenContFract.cf_tail_sub_conv`, `PaperLib.GenContFract.cf_periodic_quadratic_one`, `PaperLib.GenContFract.cf_periodic_quadratic`.
- `PaperLib.Padic.norm_seqDen_eq_prod`, `PaperLib.Padic.one_le_norm_seqDen`, `PaperLib.Padic.seqDen_ne_zero`, `PaperLib.Padic.norm_seqDen_lt_mul_seqDen_succ`, `PaperLib.Padic.valuation_mul_seqDen_succ_lt`, `PaperLib.Padic.valuation_seqDen_eq_sum`, `PaperLib.Padic.norm_seqNum_eq_prod`, `PaperLib.Padic.seqNum_ne_zero`, `PaperLib.Padic.valuation_seqNum_eq_sum`, `PaperLib.Padic.norm_seqNum_eq_prod_of_zero`, `PaperLib.Padic.seqNum_ne_zero_of_zero`, `PaperLib.Padic.valuation_seqNum_eq_sum_of_zero`.
- `PaperLib.Padic.p_pow_div_two_le_norm_seqDen`, `PaperLib.Padic.tendsto_norm_seqDen_atTop`, `PaperLib.Padic.norm_seqNum_div_seqDen_succ_sub`, `PaperLib.Padic.cauchySeq_seqNum_div_seqDen`, `PaperLib.Padic.exists_tendsto_seqNum_div_seqDen`, `PaperLib.Padic.norm_sub_seqNum_div_seqDen_succ`, `PaperLib.Padic.tendsto_seqNum_div_seqDen`.

**Literature-linked results**

- *theorem, close match* — Continuant reversal identities, determinant relation A_n B_{n-1} - A_{n-1} B_n = (-1)^{n-1}, and p-adic ultrametric convergence under growing partial-quotient norms. (54 declarations; Browkin 1978; Browkin 2000; Hirsh & Washington 2011)

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Schikhof 1985](https://doi.org/10.1017/cbo9780511623844), *Ultrametric Calculus*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Browkin 1978](https://doi.org/10.1515/dema-1978-0108), *Continued fractions in local fields, I*; [Browkin 2000](https://doi.org/10.1090/s0025-5718-00-01296-5), *Continued fractions in local fields, II*; [Hirsh & Washington 2011](https://doi.org/10.1007/s11139-010-9266-x), *P-adic continued fractions*


### Hensel Square-Root Lifting and $p$-adic Quadratic Irrationals

`PaperLib.NumberTheory.ContinuedFractions.Padic.QuadraticIrrational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/Padic/QuadraticIrrational.lean) · 51 public theorems · 2 definitions · 642 lines

Flags: 1 formalization caveat

This module develops Hensel square-root lifting in $\mathbb{Z}_p$ and $\mathbb{Q}_p$ for odd primes $p$, the theory of $p$-adic quadratic irrationals, and their Galois conjugation involution together with its equivariance under rational affine operations, inversion, continued fraction steps, and Möbius quadratic equations.

**Main declarations**

- `PaperLib.PadicInt.existsUnique_sq_eq_of_norm_sub_sq_lt_one`, `PaperLib.PadicInt.existsUnique_sq_eq_of_norm_sub_one_lt_one`, `PaperLib.Padic.existsUnique_sq_eq_of_norm_sub_sq_lt_one`, `PaperLib.Padic.existsUnique_sq_eq_of_norm_sub_one_lt_one`, `PaperLib.Padic.existsUnique_sq_eq_intCast_of_dvd`: Hensel square-root lifting and uniqueness in $\mathbb{Z}_p$ and $\mathbb{Q}_p$ for odd primes $p$.
- `PaperLib.Padic.IsQuadraticIrrational`, `PaperLib.Padic.isQuadraticIrrational_def`, `PaperLib.Padic.isQuadraticIrrational_iff_monic`, `PaperLib.Padic.IsQuadraticIrrational.unique_monic_quad`, `PaperLib.Padic.IsQuadraticIrrational.cfStep`, `PaperLib.Padic.isQuadraticIrrational_sqrt_of_not_isSquare`, `PaperLib.Padic.isQuadraticIrrational_add_mul_sqrt`, `PaperLib.Padic.isQuadraticIrrational_int_sqrt_of_not_isSquare`: $p$-adic quadratic irrationals, uniqueness of minimal monic quadratic equations over $\mathbb{Q}$, and closure under rational operations and continued fraction steps.
- `PaperLib.Padic.quadConj`, `PaperLib.Padic.quadConj_eq_of_quad`, `PaperLib.Padic.add_quadConj_eq_of_quad`, `PaperLib.Padic.mul_quadConj_eq_of_quad`, `PaperLib.Padic.quad_eq_zero_quadConj`, `PaperLib.Padic.quadConj_ne_self`, `PaperLib.Padic.isQuadraticIrrational_quadConj`, `PaperLib.Padic.quadConj_quadConj`, `PaperLib.Padic.quadConj_cfStep`, `PaperLib.Padic.quadConj_sqrt_of_not_isSquare`, `PaperLib.Padic.quadConj_add_mul_sqrt`, `PaperLib.Padic.mul_quadConj_of_mobius`, `PaperLib.Padic.norm_mul_quadConj_of_mobius`: Galois conjugation on $\mathbb{Q}_p$, Vieta formulas, involution and equivariance identities, and Möbius norm product formulas.
- `PaperLib.Padic.exists_sqrt_two_isQuadraticIrrational_seven`, `PaperLib.Padic.not_isQuadraticIrrational_ratCast`: concrete non-vacuity and non-tautology witnesses.

**Literature-linked results**

- *theorem, exact match* — Hensel square-root existence/uniqueness for odd primes, uniqueness of the minimal monic quadratic over Q, and equivariance of Galois conjugation under Möbius/CF steps. (51 declarations; Browkin 1978; Browkin 2000; Hirsh & Washington 2011)

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Browkin 1978](https://doi.org/10.1515/dema-1978-0108), *Continued fractions in local fields, I*; [Browkin 2000](https://doi.org/10.1090/s0025-5718-00-01296-5), *Continued fractions in local fields, II*; [Hirsh & Washington 2011](https://doi.org/10.1007/s11139-010-9266-x), *P-adic continued fractions*


### $q$-Continued Fractions, Integer Continuants, and Regular–Negative Conversion

`PaperLib.NumberTheory.ContinuedFractions.QContinuedFraction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/QContinuedFraction/Basic.lean) · 88 public theorems · 12 definitions · 1,468 lines

Flags: 2 formalization caveats

Foundational theory of Morier-Genoud--Ovsienko $q$-deformed regular and negative continued fractions, integer continuant polynomials, and regular-to-negative conversion.

**Main declarations**

- `PaperLib.QAnalogue.qInt_inv_mul`, `PaperLib.QAnalogue.qInt_inv_eq_zpow_mul`: $q$-integer inversion identities $q^n [n]_{q^{-1}} = q [n]_q$ and $[n]_{q^{-1}} = q^{1 - n} [n]_q$.
- `PaperLib.GenContFract.qRegCFValAux`, `PaperLib.GenContFract.qRegCFVal`, `PaperLib.GenContFract.qNegCFVal`, `PaperLib.GenContFract.regCFVal`, `PaperLib.GenContFract.negCFVal`: regular and negative $q$-continued fraction evaluations, field-homomorphism compatibility, and specializations at $q = 0$ and $q = 1$.
- `PaperLib.GenContFract.qNegCFPair`, `PaperLib.GenContFract.qNegCFNum`, `PaperLib.GenContFract.qNegCFDen`, `PaperLib.GenContFract.qNegCFNum_coeff_zero`, `PaperLib.GenContFract.qNegCFDen_coeff_zero`, `PaperLib.GenContFract.isCoprime_qNegCFNum_qNegCFDen`, `PaperLib.GenContFract.isCoprime_qNegCFNum_qNegCFDen_rat`, `PaperLib.GenContFract.not_aeval_qNegCFNum_and_qNegCFDen_eq_zero`, `PaperLib.GenContFract.qNegCFVal_eq_aeval_div`, `PaperLib.GenContFract.qNegCFVal_ratFunc_X`: exact integer continuant polynomials in `ℤ[X]`, constant-term unity, universal Bézout coprimality, and quotient agreement.
- `PaperLib.GenContFract.normalizeEven`, `PaperLib.GenContFract.incHead`, `PaperLib.GenContFract.toNegEven`, `PaperLib.GenContFract.regToNeg`, `PaperLib.GenContFract.qRegCFVal_eq_qNegCFVal_regToNeg`, `PaperLib.GenContFract.qRegCFVal_ratFunc_X_eq_qNegCFVal`, `PaperLib.GenContFract.qRegCFVal_real_nonneg_eq_qNegCFVal`, `PaperLib.GenContFract.exists_finite_bad_set_qRegCFVal_eq_qNegCFVal`, `PaperLib.GenContFract.negCFVal_injective`, `PaperLib.GenContFract.eq_regToNeg_of_regCFVal_eq_negCFVal`, `PaperLib.GenContFract.qRegCFVal_ratFunc_X_eq_qNegCFVal_of_eq`: regular-to-negative conversion, Morier-Genoud--Ovsienko Theorem 2.1, and uniqueness of negative continued fractions.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ContinuedFractions.QContinuedFraction.Basic (q-Continued Fractions, Integer Continuants, and Regular–Negative Conversion). (15 declarations; Morier-Genoud & Ovsienko 2020; Morier-Genoud & Ovsienko 2019)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ContinuedFractions.QContinuedFraction.Basic (q-Continued Fractions, Integer Continuants, and Regular–Negative Conversion). (15 declarations; Morier-Genoud & Ovsienko 2020; Morier-Genoud & Ovsienko 2019)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ContinuedFractions.QContinuedFraction.Basic (q-Continued Fractions, Integer Continuants, and Regular–Negative Conversion). (15 declarations; Morier-Genoud & Ovsienko 2020; Morier-Genoud & Ovsienko 2019)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ContinuedFractions.QContinuedFraction.Basic (q-Continued Fractions, Integer Continuants, and Regular–Negative Conversion). (15 declarations; Morier-Genoud & Ovsienko 2020; Morier-Genoud & Ovsienko 2019)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ContinuedFractions.QContinuedFraction.Basic (q-Continued Fractions, Integer Continuants, and Regular–Negative Conversion). (15 declarations; Morier-Genoud & Ovsienko 2020; Morier-Genoud & Ovsienko 2019)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ContinuedFractions.QContinuedFraction.Basic (q-Continued Fractions, Integer Continuants, and Regular–Negative Conversion). (13 declarations; Morier-Genoud & Ovsienko 2020; Morier-Genoud & Ovsienko 2019)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Morier-Genoud & Ovsienko 2020](https://doi.org/10.1017/fms.2020.9), *q-deformed rationals and q-continued fractions*; [Morier-Genoud & Ovsienko 2019](https://doi.org/10.1080/10586458.2019.1671922), *On q-Deformed Real Numbers*


### Canonical $q$-Rational Power Series and Exact Pole-Radius Characterization

`PaperLib.NumberTheory.ContinuedFractions.QContinuedFraction.QRational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/QContinuedFraction/QRational.lean) · 24 public theorems · 3 definitions · 787 lines

Flags: 2 formalization caveats

Constructs the canonical even-length regular continued fraction `PaperLib.GenContFract.regCFList r`, the canonical $q$-rational formal power series `PaperLib.QAnalogue.qRatSeries r : ℤ⟦X⟧`, and its complex radius of convergence `PaperLib.QAnalogue.qRatRadius r : ℝ≥0∞` for every rational number $r \ge 1$, establishing parity uniqueness, expansion-independence across all regular and negative continued fraction representations, analytic agreement with `[a₁, \ldots, a_{2m}]_q$ on the disc of convergence, and the exact pole-radius characterization identifying `qRatRadius r` with the minimum modulus among complex zeros of the continuant denominator polynomial `PaperLib.GenContFract.qNegCFDen`.

**Main declarations**

- `PaperLib.GenContFract.regCFList`, `PaperLib.GenContFract.regCFList_def`, `PaperLib.GenContFract.regCFList_one`, `PaperLib.GenContFract.regCFList_ne_nil`, `PaperLib.GenContFract.one_le_of_mem_regCFList`, `PaperLib.GenContFract.regCFVal_regCFList`, `PaperLib.GenContFract.regCFList_even`, `PaperLib.GenContFract.regCFVal_injective_of_same_parity`, `PaperLib.GenContFract.regCFList_unique`, `PaperLib.GenContFract.regCFList_eq_iff`: canonical even-length regular continued fraction of $r \ge 1$ and parity uniqueness.
- `PaperLib.QAnalogue.qRatSeries`, `PaperLib.QAnalogue.qRatSeries_def`, `PaperLib.QAnalogue.qRatSeries_one`, `PaperLib.QAnalogue.isUnit_coe_qNegCFDen`, `PaperLib.QAnalogue.qRatSeries_mul_qNegCFDen`, `PaperLib.QAnalogue.qRatSeries_eq_div_of_regCF`, `PaperLib.QAnalogue.qRatSeries_eq_div_of_negCF`: canonical $q$-rational power series in `ℤ⟦X⟧` and well-definedness across regular and negative expansions.
- `PaperLib.QAnalogue.qRatRadius`, `PaperLib.QAnalogue.qRatRadius_def`, `PaperLib.QAnalogue.qRatRadius_one`, `PaperLib.QAnalogue.qRatRadius_pos`: complex radius of convergence and strict positivity for $r \ge 1$.
- `PaperLib.QAnalogue.qRatRadius_le_of_aeval_eq_zero`, `PaperLib.QAnalogue.qRatSeries_evalAt_eq_div`, `PaperLib.QAnalogue.qRatSeries_evalAt_real_nonneg_eq_qRegCFVal`, `PaperLib.QAnalogue.qRatSeries_evalAt_eq_qRegCFVal`, `PaperLib.QAnalogue.le_qRatRadius_of_aeval_ne_zero`, `PaperLib.QAnalogue.qRatRadius_eq_iInf_roots`: upper/lower pole bounds, analytic evaluation identities, and exact root-modulus infimum characterization.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ContinuedFractions.QContinuedFraction.QRational (Canonical q-Rational Power Series and Exact Pole-Radius Characterization). (15 declarations; Morier-Genoud & Ovsienko 2020; Leclere, Morier-Genoud, Ovsienko & Veselov 2024)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ContinuedFractions.QContinuedFraction.QRational (Canonical q-Rational Power Series and Exact Pole-Radius Characterization). (9 declarations; Morier-Genoud & Ovsienko 2020; Leclere, Morier-Genoud, Ovsienko & Veselov 2024)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Morier-Genoud & Ovsienko 2020](https://doi.org/10.1017/fms.2020.9), *q-deformed rationals and q-continued fractions*; [Leclere, Morier-Genoud, Ovsienko & Veselov 2024](https://doi.org/10.17323/1609-4514-2024-24-1-1-19), *On Radius of Convergence of q-Deformed Real Numbers*


### Stabilization of $q$-Continued Fractions, Canonical $q$-Reals, and Metallic Quadratics

`PaperLib.NumberTheory.ContinuedFractions.QContinuedFraction.Stabilization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/QContinuedFraction/Stabilization.lean) · 39 public theorems · 16 definitions · 1,494 lines

Flags: 1 formalization caveat · states conjecture(s)

Develops the $q$-deformed Stern--Brocot matrices $R_q, L_q \in M_2(\mathbb{Z}[X])$, establishes Morier-Genoud--Ovsienko coefficient stabilization of $q$-rational power series along rational approximations to irrational numbers $x \ge 1$, defines the canonical $q$-real formal power series `PaperLib.QAnalogue.qRealSeries x : ℤ⟦X⟧` and its complex radius of convergence `PaperLib.QAnalogue.qRealRadius x : ℝ≥0∞`, states the Leclere--Morier-Genoud--Ovsienko--Veselov radius conjecture `PaperLib.QAnalogue.lmovRadiusConjecture`, and proves the exact quadratic algebraic equation satisfied by periodic metallic $q$-continued fractions.

**Main declarations**

- `PaperLib.GenContFract.qMatR`, `PaperLib.GenContFract.qMatL`, `PaperLib.GenContFract.det_qMatR`, `PaperLib.GenContFract.det_qMatL`, `PaperLib.GenContFract.qMatR_pow`, `PaperLib.GenContFract.qMatL_pow`, `PaperLib.GenContFract.qWordMat`, `PaperLib.GenContFract.det_qWordMat`, `PaperLib.GenContFract.qWordMat_append_of_even`, `PaperLib.GenContFract.qWordMat_zero_zero_eq_mul_qNegCFNum`, `PaperLib.GenContFract.qWordMat_one_zero_eq_mul_qNegCFDen`, `PaperLib.GenContFract.qWordMat_coeff_zero`: $q$-deformed Stern--Brocot elementary and word matrices over `ℤ[X]`, determinants, continuant identities, and specialization at $X = 0$.
- `PaperLib.QAnalogue.qRatSeries_add_one`, `PaperLib.QAnalogue.constantCoeff_qRatSeries`, `PaperLib.QAnalogue.qWordMat_mul_qRatSeries`: shift identity, constant-term unity, and Möbius word action on canonical $q$-rational power series.
- `PaperLib.QAnalogue.qRealSeries`, `PaperLib.QAnalogue.qRealSeries_def`, `PaperLib.QAnalogue.qRealSeries_of_lt_one`, `PaperLib.QAnalogue.qRealSeries_rat`, `PaperLib.QAnalogue.qRealSeries_one`, `PaperLib.QAnalogue.coeff_qRealSeries_eventually_eq`, `PaperLib.QAnalogue.qRatSeries_stabilizes_of_irrational`, `PaperLib.QAnalogue.constantCoeff_qRealSeries`: Morier-Genoud--Ovsienko stabilization and canonical $q$-real formal power series under standard Lean axioms.
- `PaperLib.QAnalogue.qRealRadius`, `PaperLib.QAnalogue.qRealRadius_def`, `PaperLib.QAnalogue.qRealRadius_rat`, `PaperLib.QAnalogue.qRealRadius_one`, `PaperLib.QAnalogue.lmovRadiusConjecture`, `PaperLib.QAnalogue.lmovRadiusConjecture_def`, `PaperLib.QAnalogue.lmovRadiusConjecture_iff`: $q$-real radius of convergence and the canonical lower-bound conjecture $(3 - \sqrt{5}) / 2 \le R(x)$.
- `PaperLib.QAnalogue.qRealSeries_metallic_quad_eq`: exact quadratic functional equation in `ℤ⟦X⟧` for metallic numbers $\alpha_n = (n + \sqrt{n^2 + 4}) / 2$.

**Literature-linked results**

- *conjecture, exact match* — Leclere-Morier-Genoud-Ovsienko-Veselov conjecture lower-bounding the complex convergence radius of canonical q-real power series by the golden-ratio value. (1 declaration; Leclere, Morier-Genoud, Ovsienko & Veselov 2024; Morier-Genoud & Ovsienko 2019)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ContinuedFractions.QContinuedFraction.Stabilization (Stabilization of q-Continued Fractions, Canonical q-Reals, and Metallic Quadratics). (15 declarations; Morier-Genoud & Ovsienko 2019; Leclere, Morier-Genoud, Ovsienko & Veselov 2024)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ContinuedFractions.QContinuedFraction.Stabilization (Stabilization of q-Continued Fractions, Canonical q-Reals, and Metallic Quadratics). (15 declarations; Morier-Genoud & Ovsienko 2019; Leclere, Morier-Genoud, Ovsienko & Veselov 2024)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ContinuedFractions.QContinuedFraction.Stabilization (Stabilization of q-Continued Fractions, Canonical q-Reals, and Metallic Quadratics). (9 declarations; Morier-Genoud & Ovsienko 2019; Leclere, Morier-Genoud, Ovsienko & Veselov 2024)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Leclere, Morier-Genoud, Ovsienko & Veselov 2024](https://doi.org/10.17323/1609-4514-2024-24-1-1-19), *On Radius of Convergence of q-Deformed Real Numbers*; [Morier-Genoud & Ovsienko 2019](https://doi.org/10.1080/10586458.2019.1671922), *On q-Deformed Real Numbers*; [Morier-Genoud & Ovsienko 2020](https://doi.org/10.1017/fms.2020.9), *q-deformed rationals and q-continued fractions*


### The Monoid $SL_2(\mathbb{N}_0)$ of Nonnegative Integral Unimodular $2 \times 2$ Matrices

`PaperLib.NumberTheory.ContinuedFractions.SpecialLinearNat.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/SpecialLinearNat/Basic.lean) · 86 public theorems · 15 definitions · 1,013 lines

This module develops the submonoid `PaperLib.Matrix.SpecialLinearNat` ($SL_2(\mathbb{N}_0)$) of `Matrix.SpecialLinearGroup (Fin 2) ℤ` consisting of $2 \times 2$ unimodular matrices with nonnegative integer entries: basic entrywise/determinant API (`toNatMatrix`, `det_nat_eq`, `ofEntries`), shear generators `genS` and `genT` (matching `PaperLib.sternMatrixR` and `PaperLib.sternMatrixL` from `PaperLib.NumberTheory.ContinuedFractions.SternDiatomic.Matrix`), the outer involution `comp` (conjugation by `[[0, 1], [1, 0]]`), Nathanson's Free Monoid Theorem (`freeMonoidEquiv : FreeMonoid Bool ≃* SpecialLinearNat`), the interior semigroup `IsInterior`, and the breadth-first binary tree enumeration `treeEnum : {k : ℕ // 1 ≤ k} ≃ SpecialLinearNat`.

**Main declarations**

- `PaperLib.Matrix.SpecialLinearNat`, `PaperLib.Matrix.mem_specialLinearNat_iff`, `PaperLib.Matrix.SpecialLinearNat.ext`, `PaperLib.Matrix.SpecialLinearNat.ext_iff`, `PaperLib.Matrix.SpecialLinearNat.toNatMatrix`, `PaperLib.Matrix.SpecialLinearNat.det_nat_eq`, `PaperLib.Matrix.SpecialLinearNat.ofEntries`.
- `PaperLib.Matrix.SpecialLinearNat.genS`, `PaperLib.Matrix.SpecialLinearNat.genT`, `PaperLib.Matrix.SpecialLinearNat.coe_genS_eq_sternMatrixR`, `PaperLib.Matrix.SpecialLinearNat.coe_genT_eq_sternMatrixL`, `PaperLib.Matrix.SpecialLinearNat.genS_pow`, `PaperLib.Matrix.SpecialLinearNat.genT_pow`.
- `PaperLib.Matrix.SpecialLinearNat.comp`, `PaperLib.Matrix.SpecialLinearNat.coe_comp_eq_conj`, `PaperLib.Matrix.SpecialLinearNat.comp_comp`, `PaperLib.Matrix.SpecialLinearNat.comp_genS`, `PaperLib.Matrix.SpecialLinearNat.comp_genT`, `PaperLib.Matrix.SpecialLinearNat.genT_mul_eq_comp_genS_comp`, `PaperLib.Matrix.SpecialLinearNat.genS_mul_eq_comp_genT_comp`.
- `PaperLib.Matrix.SpecialLinearNat.left_factor_uniqueness`, `PaperLib.Matrix.SpecialLinearNat.left_factor_uniqueness_comp`, `PaperLib.Matrix.SpecialLinearNat.freeMonoidEquiv`, `PaperLib.Matrix.SpecialLinearNat.freeMonoidEquiv_of_false`, `PaperLib.Matrix.SpecialLinearNat.freeMonoidEquiv_of_true`, `PaperLib.Matrix.SpecialLinearNat.freeMonoidEquiv_symm_one`, `PaperLib.Matrix.SpecialLinearNat.freeMonoidEquiv_symm_genS_mul`, `PaperLib.Matrix.SpecialLinearNat.freeMonoidEquiv_symm_genT_mul`, `PaperLib.Matrix.SpecialLinearNat.comp_freeMonoidEquiv`.
- `PaperLib.Matrix.SpecialLinearNat.IsInterior`, `PaperLib.Matrix.SpecialLinearNat.isInterior_def`, `PaperLib.Matrix.SpecialLinearNat.isInterior_iff`, `PaperLib.Matrix.SpecialLinearNat.isInterior_iff_ne_pow`, `PaperLib.Matrix.SpecialLinearNat.isInterior_genS_mul_genT`, `PaperLib.Matrix.SpecialLinearNat.isInterior_genT_mul_genS`, `PaperLib.Matrix.SpecialLinearNat.IsInterior.mul_left`, `PaperLib.Matrix.SpecialLinearNat.IsInterior.mul_right`.
- `PaperLib.Matrix.SpecialLinearNat.treeEnum`, `PaperLib.Matrix.SpecialLinearNat.treeEnum_one`, `PaperLib.Matrix.SpecialLinearNat.treeEnum_two_mul`, `PaperLib.Matrix.SpecialLinearNat.treeEnum_two_mul_add_one`, `PaperLib.Matrix.SpecialLinearNat.treeEnum_two_pow`, `PaperLib.Matrix.SpecialLinearNat.treeEnum_two_pow_succ_sub_one`.

**Literature-linked results**

- *theorem, close match* — Proves that SL_2(N_0) is freely generated as a monoid by the two elementary nonnegative shears and establishes Euclidean descent and Fibonacci norm bounds. (86 declarations; Calkin & Wilf 2000; Kesseböhmer & Stratmann 2007; Bates, Bunder & Tognetti 2010)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Calkin & Wilf 2000](https://doi.org/10.1080/00029890.2000.12005205), *Recounting the Rationals*; [Kesseböhmer & Stratmann 2007](https://doi.org/10.1515/crelle.2007.029), *A multifractal analysis for Stern-Brocot intervals, continued fractions and diophantine growth rates*; [Bates, Bunder & Tognetti 2010](https://doi.org/10.1016/j.ejc.2010.04.002), *Linking the Calkin–Wilf and Stern–Brocot trees*


### The Calkin–Wilf Tree, Rational Enumeration, and Row Ratio Asymptotics

`PaperLib.NumberTheory.ContinuedFractions.SpecialLinearNat.CalkinWilf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/SpecialLinearNat/CalkinWilf.lean) · 62 public theorems · 9 definitions · 848 lines

Flags: 1 formalization caveat

This module develops the Calkin–Wilf binary tree of positive coprime natural-number pairs, its identifications with Dijkstra's `PaperLib.Nat.fusc` sequence and the breadth-first tree enumeration `PaperLib.Matrix.SpecialLinearNat.treeEnum` of $SL_2(\mathbb{N}_0)$, Calkin and Wilf's explicit bijection between positive integers and positive rational numbers $\mathbb{Q}_{>0}$, and the Han–Masuda–Singh–Thiel closed-form formula $(3 \cdot 2^k - 1) / 2$ and limiting average $3 / 2$ for the $k$-th row ratio sum of the Calkin–Wilf tree.

**Main declarations**

- `PaperLib.Nat.cwLeft`, `PaperLib.Nat.cwRight`, `PaperLib.Nat.calkinWilfPair`, `PaperLib.Nat.calkinWilfPair_eq_fusc`: Calkin–Wilf left/right child maps, breadth-first pair enumeration indexed by `{k : ℕ // 1 ≤ k}`, and identification `calkinWilfPair k = (PaperLib.Nat.fusc k.1, PaperLib.Nat.fusc (k.1 + 1))`.
- `PaperLib.Matrix.SpecialLinearNat.mulVec_toNatMatrix_treeEnum_one_one`, `PaperLib.Matrix.SpecialLinearNat.mulVec_toNatMatrix_treeEnum_one_one_eq_fusc`, `PaperLib.Matrix.SpecialLinearNat.vecMul_one_one_transpose_toNatMatrix_treeEnum`, `PaperLib.Matrix.SpecialLinearNat.transpose_toNatMatrix_treeEnum_two_pow_add`: matrix-action bridges connecting `PaperLib.Matrix.SpecialLinearNat.treeEnum` to `PaperLib.Nat.calkinWilfPair`, `PaperLib.Nat.fusc`, and `PaperLib.sternBinaryMatrix`.
- `PaperLib.Nat.calkinWilfRow`, `PaperLib.Nat.length_calkinWilfRow`, `PaperLib.Nat.calkinWilfRow_eq_map_range`, `PaperLib.Nat.calkinWilfRow_reverse`: level-$k$ rows of the Calkin–Wilf tree, dyadic `PaperLib.Nat.fusc` indexing, and reversal-swap symmetry.
- `PaperLib.Nat.cwPairDecode`, `PaperLib.Nat.calkinWilfPairEquiv`, `PaperLib.Nat.calkinWilfRat`, `PaperLib.Nat.calkinWilfRat_bijective`, `PaperLib.Nat.calkinWilfRatEquiv`: Euclidean-descent decoder, bijection onto reduced positive natural pairs, and the Calkin–Wilf bijection `{k : ℕ // 1 ≤ k} ≃ {q : ℚ // 0 < q}`.
- `PaperLib.Nat.cwRowRatioSum`, `PaperLib.Nat.cwRowRatioSum_succ`, `PaperLib.Nat.cwRowRatioSum_eq`, `PaperLib.Nat.tendsto_cwRowRatioSum_div_two_pow`: exact $k$-th Calkin–Wilf row ratio sum $(3 \cdot 2^k - 1) / 2$ and asymptotic row average $3 / 2$.

**Literature-linked results**

- *theorem, exact match* — Proves Calkin and Wilf's explicit bijection between positive integers and positive rationals via fusc ratios and evaluates the k-th row ratio sum (3 * 2^k - 1) / 2. (62 declarations; Calkin & Wilf 2000; Northshield 2010; Bates, Bunder & Tognetti 2010)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Calkin & Wilf 2000](https://doi.org/10.1080/00029890.2000.12005205), *Recounting the Rationals*; [Northshield 2010](https://doi.org/10.4169/000298910x496714), *Stern's Diatomic Sequence 0, 1, 1, 2, 1, 3, 2, 3, 1, 4, ...*; [Bates, Bunder & Tognetti 2010](https://doi.org/10.1016/j.ejc.2010.04.002), *Linking the Calkin–Wilf and Stern–Brocot trees*


### The Calkin–Wilf Enumeration, Length-Lex Indexing, and $SL_2$-Monoid Realization

`PaperLib.NumberTheory.ContinuedFractions.SternBrocot.CalkinWilf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/SternBrocot/CalkinWilf.lean) · 53 public theorems · 12 definitions · 942 lines

This module develops the Calkin–Wilf enumeration of the positive rationals `ℚ_{>0}`, its equivalence with Dijkstra's `PaperLib.Nat.fusc` sequence, the length-lex bijection between finite binary words `List Bool` (`false < true`) and `ℕ`, the free-monoid realization in `SL(2, R)` via the shear generators $L = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ and $R = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, and Fibonacci depth bounds.

**Main definitions**

- **Length-lex indexing (`PaperLib.Nat`)**: `PaperLib.Nat.lengthLexRank`, `PaperLib.Nat.ofLengthLexRank`, `PaperLib.Nat.lengthLexEquiv`.
- **Calkin–Wilf enumeration (`PaperLib.Rat`)**: `PaperLib.Rat.calkinWilfEnum`, `PaperLib.Rat.calkinWilfEquiv`, `PaperLib.Rat.calkinWilfVal`, `PaperLib.Rat.calkinWilfWordEquiv`.
- **$SL_2$ free-monoid realization (`PaperLib.Matrix.SpecialLinearGroup`)**: `PaperLib.Matrix.SpecialLinearGroup.cwGenL`, `PaperLib.Matrix.SpecialLinearGroup.cwGenR`, `PaperLib.Matrix.SpecialLinearGroup.cwWordHom`.

**Main results**

- **Length-lex indexing (`PaperLib.Nat`)**: `PaperLib.Nat.lengthLexRank_lt_iff_shortlex`, `PaperLib.Nat.lengthLexRank_eq_two_pow_sub_one_add`, `PaperLib.Nat.lengthLexRank_false_cons_le`, `PaperLib.Nat.ofLengthLexRank_lengthLexRank`, `PaperLib.Nat.lengthLexRank_ofLengthLexRank`.
- **Fibonacci & `fusc` bounds (`PaperLib.Nat`)**: `PaperLib.Nat.fusc_two_pow_add_one`, `PaperLib.Nat.fusc_le_fib_of_lt_two_pow`, `PaperLib.Nat.exists_fusc_eq_fib_of_left_half`, `PaperLib.Nat.existsUnique_fusc_succ_pair`.
- **Calkin–Wilf bijection & bounds (`PaperLib.Rat`)**: `PaperLib.Rat.calkinWilfVal_eq_calkinWilfEnum`, `PaperLib.Rat.calkinWilfEnum_bijective`, `PaperLib.Rat.calkinWilfVal_bijective`, `PaperLib.Rat.calkinWilfEnum_two_pow_sub_one`, `PaperLib.Rat.exists_calkinWilfEnum_den_eq`, `PaperLib.Rat.den_calkinWilfEnum_le_fib`, `PaperLib.Rat.exists_calkinWilfEnum_den_eq_fib_lt`.
- **$SL_2$ free-monoid realization (`PaperLib.Matrix.SpecialLinearGroup`)**: `PaperLib.Matrix.SpecialLinearGroup.mulVec_one_one_cwWordHom_reverse`, `PaperLib.Matrix.SpecialLinearGroup.cwWordHom_injective`.

**Literature-linked results**

- *theorem, exact match* — Proves length-lex rank bijectivity, equivalence between Calkin-Wilf enumeration and fusc ratios, SL_2 matrix word identities, and Fibonacci depth bounds. (53 declarations; Calkin & Wilf 2000; Bates, Bunder & Tognetti 2010; Northshield 2010)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Calkin & Wilf 2000](https://doi.org/10.1080/00029890.2000.12005205), *Recounting the Rationals*; [Bates, Bunder & Tognetti 2010](https://doi.org/10.1016/j.ejc.2010.04.002), *Linking the Calkin–Wilf and Stern–Brocot trees*; [Northshield 2010](https://doi.org/10.4169/000298910x496714), *Stern's Diatomic Sequence 0, 1, 1, 2, 1, 3, 2, 3, 1, 4, ...*


### Recursive Farey Mediant Insertion and Equivalence with Classical Farey Sequences

`PaperLib.NumberTheory.ContinuedFractions.SternBrocot.MediantInsert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/SternBrocot/MediantInsert.lean) · 32 public theorems · 2 definitions · 510 lines

This module formalizes the recursive mediant-insertion construction of the classical Farey sequences $\mathcal{F}(n)$ on $[0, 1]$ directly on `List ℚ` and `ℕ`:

- **Order-$m$ Farey mediant-insertion step (`PaperLib.Rat.fareyInsertStep`)**: inserts `Rat.mediant a b` between each adjacent pair `(a, b)` of a list `l : List ℚ` whenever `a.den + b.den ≤ m`, preserving `head?`, `getLast?`, nonemptiness, and strict monotonicity `List.SortedLT`, with exact elementwise characterization `PaperLib.Rat.mem_fareyInsertStep_iff`;
- **Recursive Farey lists (`PaperLib.Rat.fareyRecList`)**: starts from `PaperLib.Rat.fareyRecList 1 = [0, 1]` and iterates `PaperLib.Rat.fareyRecList (n + 1) = PaperLib.Rat.fareyInsertStep (n + 1) ...` (explicitly `PaperLib.Rat.fareyInsertStep (n + 1) (PaperLib.Rat.fareyRecList n)`) for `n ≥ 1` (with `PaperLib.Rat.fareyRecList 0 = []`);
- **Identification with `Rat.fareyList` and concrete evaluations**: proves strict sorting (`PaperLib.Rat.sortedLT_fareyRecList`), underlying-set equality with `Rat.fareyFinset n` (`PaperLib.Rat.mem_fareyRecList_iff`) via Cauchy--Haros denominator minimality, list identity `PaperLib.Rat.fareyRecList n = Rat.fareyList n` (`PaperLib.Rat.fareyRecList_eq_fareyList`) for all `n ≥ 1`, adjacent-pair correspondence with `Rat.IsConsecutiveFarey`, and concrete evaluations up to order $4$.

**Main definitions**

- `PaperLib.Rat.fareyInsertStep`: order-$m$ Farey mediant-insertion operator on `List ℚ`.
- `PaperLib.Rat.fareyRecList`: recursive Farey mediant-insertion sequence indexed by `ℕ`.

**Main results**

- `PaperLib.Rat.fareyInsertStep_def`, `PaperLib.Rat.fareyInsertStep_nil`, `PaperLib.Rat.fareyInsertStep_singleton`, `PaperLib.Rat.fareyInsertStep_cons_cons`, `PaperLib.Rat.fareyInsertStep_cons_cons_of_le`, `PaperLib.Rat.fareyInsertStep_cons_cons_of_gt`
- `PaperLib.Rat.head?_fareyInsertStep`, `PaperLib.Rat.fareyInsertStep_eq_nil_iff`, `PaperLib.Rat.fareyInsertStep_ne_nil`, `PaperLib.Rat.getLast?_fareyInsertStep`, `PaperLib.Rat.mem_fareyInsertStep_iff`, `PaperLib.Rat.sortedLT_fareyInsertStep`
- `PaperLib.Rat.fareyRecList_def`, `PaperLib.Rat.fareyRecList_zero`, `PaperLib.Rat.fareyRecList_one`, `PaperLib.Rat.fareyRecList_succ_succ`, `PaperLib.Rat.fareyRecList_succ`, `PaperLib.Rat.sortedLT_fareyRecList`, `PaperLib.Rat.mem_fareyRecList_iff`, `PaperLib.Rat.fareyRecList_eq_fareyList`
- `PaperLib.Rat.length_fareyRecList`, `PaperLib.Rat.head?_fareyRecList`, `PaperLib.Rat.getLast?_fareyRecList`, `PaperLib.Rat.isConsecutiveFarey_fareyRecList_getElem`, `PaperLib.Rat.isConsecutiveFarey_iff_exists_fareyRecList_getElem`
- `PaperLib.Rat.fareyRecList_two`, `PaperLib.Rat.fareyRecList_three`, `PaperLib.Rat.fareyRecList_four`, `PaperLib.Rat.fareyList_one`, `PaperLib.Rat.fareyList_two`, `PaperLib.Rat.fareyList_three`, `PaperLib.Rat.fareyList_four`

**Literature-linked results**

- *theorem, close match* — Proves strict monotonicity, unimodular neighbor preservation, and exact agreement between recursive mediant-insertion lists and classical Farey sequences. (28 declarations; Kesseböhmer & Stratmann 2007; Bates, Bunder & Tognetti 2010; Northshield 2010)

**Sources**: [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Kesseböhmer & Stratmann 2007](https://doi.org/10.1515/crelle.2007.029), *A multifractal analysis for Stern-Brocot intervals, continued fractions and diophantine growth rates*; [Bates, Bunder & Tognetti 2010](https://doi.org/10.1016/j.ejc.2010.04.002), *Linking the Calkin–Wilf and Stern–Brocot trees*; [Northshield 2010](https://doi.org/10.4169/000298910x496714), *Stern's Diatomic Sequence 0, 1, 1, 2, 1, 3, 2, 3, 1, 4, ...*


### The Stern–Brocot Tree on Positive Rationals

`PaperLib.NumberTheory.ContinuedFractions.SternBrocot.Tree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/SternBrocot/Tree.lean) · 85 public theorems · 13 definitions · 1,021 lines

This module develops the Stern–Brocot tree as a bijection `PaperLib.Rat.sternBrocotEquiv` between binary words `List Bool` and positive rationals `{q : ℚ // 0 < q}`, together with its graph `PaperLib.Rat.sternBrocotGraph` isomorphic to `SimpleGraph.binaryTreeGraph`, its mediant child maps, and its ancestor-bracket ordering theory.

**Main definitions**

- **Positive-rational Farey brackets (`PaperLib.Int`)**: `PaperLib.Int.posRatFareyInterval`, `PaperLib.Int.IsPosRatBracket`, `PaperLib.Int.sternBrocotInterval`, `PaperLib.Int.sternBrocotPair`.
- **Binary indexing (`PaperLib.Nat`)**: `PaperLib.Nat.sternWordIdx`.
- **Stern–Brocot bijection and rooted tree (`PaperLib.Rat`)**: `PaperLib.Rat.sternBrocotVal`, `PaperLib.Rat.sternBrocotEquiv`, `PaperLib.Rat.sternBrocotGraph`, `PaperLib.Rat.sternBrocotGraphIso`, `PaperLib.Rat.sternBrocotLeftChild`, `PaperLib.Rat.sternBrocotRightChild`.

**Main results**

- **Bracket invariants (`PaperLib.Int`)**: `PaperLib.Int.isPosRatBracket_sternBrocotInterval`, `PaperLib.Int.gcd_sternBrocotPair_eq_one`, `PaperLib.Int.areFareyNeighbors_sternBrocotInterval`, `PaperLib.Int.exists_bezout_sternBrocotPair`.
- **Generalized Stern row bridge (`PaperLib.Nat`)**: `PaperLib.Nat.sternWordIdx_lt_two_pow`, `PaperLib.Nat.sternBrocotInterval_eq_sternRowGen`, `PaperLib.Nat.sternBrocotPair_eq_sternRowGen`, `PaperLib.Nat.sternBrocotPair_eq_fusc`.
- **Bijection and depth bound (`PaperLib.Rat`)**: `PaperLib.Rat.reducedPair_sternBrocotVal`, `PaperLib.Rat.sternBrocotVal_injective`, `PaperLib.Rat.exists_sternBrocotVal_eq`, `PaperLib.Rat.length_sternBrocotEquiv_symm_add_two_le`.
- **Treehood, children, and ancestor brackets (`PaperLib.Rat`)**: `PaperLib.Rat.isTree_sternBrocotGraph`, `PaperLib.Rat.sternBrocotGraph_neighborSet_finite`, `PaperLib.Rat.sternBrocotLeftChild_lt`, `PaperLib.Rat.lt_sternBrocotRightChild`, `PaperLib.Rat.sternBrocotGraph_adj_iff_child`, `PaperLib.Rat.isChild_sternBrocotLeftChild`, `PaperLib.Rat.isChild_sternBrocotRightChild`, `PaperLib.Rat.isChild_sternBrocotGraph_iff`, `PaperLib.Rat.isAncestor_sternBrocotGraph_iff_suffix`, `PaperLib.Rat.sternBrocotLeftChild_eq_mediant_leftBracket`, `PaperLib.Rat.sternBrocotRightChild_eq_mediant_rightBracket`, `PaperLib.Rat.isAncestor_leftBracket_closest`, `PaperLib.Rat.isAncestor_rightBracket_closest`.

**Literature-linked results**

- *theorem, exact match* — Proves that Stern-Brocot word evaluation is an order-compatible bijection from binary words onto positive rationals and constructs its binary-tree graph isomorphism. (85 declarations; Kesseböhmer & Stratmann 2007; Bates, Bunder & Tognetti 2010; Calkin & Wilf 2000)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Kesseböhmer & Stratmann 2007](https://doi.org/10.1515/crelle.2007.029), *A multifractal analysis for Stern-Brocot intervals, continued fractions and diophantine growth rates*; [Bates, Bunder & Tognetti 2010](https://doi.org/10.1016/j.ejc.2010.04.002), *Linking the Calkin–Wilf and Stern–Brocot trees*; [Calkin & Wilf 2000](https://doi.org/10.1080/00029890.2000.12005205), *Recounting the Rationals*


### The Unit-Interval Farey–Stern–Brocot Tree

`PaperLib.NumberTheory.ContinuedFractions.SternBrocot.UnitTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/SternBrocot/UnitTree.lean) · 88 public theorems · 14 definitions · 1,038 lines

This module develops the restriction of the Stern–Brocot tree to $(0, 1) \cap \mathbb{Q}$, generated recursively from the unit Farey bracket $((0, 1), (1, 1))$ and transported from the positive-rational Stern–Brocot tree via the Cayley/Möbius shear map $(a, b) \mapsto (a, a + b)$ and $q \mapsto q / (1 + q)$.

**Main definitions**

- **Cayley shear & unit brackets (`PaperLib.Int`)**: `PaperLib.Int.sternUnitMap`, `PaperLib.Int.unitSternBrocotInterval`, `PaperLib.Int.unitSternBrocotPair`.
- **Cayley isomorphism & unit bijection (`PaperLib.Rat`)**: `PaperLib.Rat.cayleyUnitEquiv`, `PaperLib.Rat.unitSternBrocotVal`, `PaperLib.Rat.unitSternBrocotEquiv`.
- **Level sets & unit tree (`PaperLib.Rat`)**: `PaperLib.Rat.unitSternBrocotLevel`, `PaperLib.Rat.unitSternBrocotSet`, `PaperLib.Rat.unitSternBrocotNewSet`, `PaperLib.Rat.unitSternBrocotGraph`, `PaperLib.Rat.unitSternBrocotGraphIso`, `PaperLib.Rat.unitSternBrocotLeftChild`, `PaperLib.Rat.unitSternBrocotRightChild`.

**Main results**

- **Cayley shear & unit brackets (`PaperLib.Int`)**: `PaperLib.Int.sternUnitMap_injective`, `PaperLib.Int.areFareyNeighbors_sternUnitMap_iff`, `PaperLib.Int.unitSternBrocotInterval_eq_map_sternBrocotInterval`, `PaperLib.Int.unitSternBrocotInterval_eq_sternBrocotInterval_false`, `PaperLib.Int.unitSternBrocotInterval_eq_fareyIntervalAt`, `PaperLib.Int.isStandardFareyInterval_unitSternBrocotInterval`, `PaperLib.Int.unitSternBrocotPair_eq_sternUnitMap_sternBrocotPair`, `PaperLib.Int.isUnitReducedPair_unitSternBrocotPair`.
- **Stern row & `fusc` bridges (`PaperLib.Nat`)**: `PaperLib.Nat.unitSternBrocotInterval_eq_sternRowGen`, `PaperLib.Nat.unitSternBrocotPair_eq_sternRowGen`, `PaperLib.Nat.unitSternBrocotPair_eq_fusc`.
- **Unit bijection & depth bound (`PaperLib.Rat`)**: `PaperLib.Rat.unitSternBrocotVal_eq_cayleyUnitEquiv`, `PaperLib.Rat.reducedPair_unitSternBrocotVal`, `PaperLib.Rat.unitSternBrocotVal_injective`, `PaperLib.Rat.length_unitSternBrocotEquiv_symm_add_two_le`.
- **Level sets & Farey exhaustion (`PaperLib.Rat`)**: `PaperLib.Rat.areFareyNeighbors_unitSternBrocotLevel`, `PaperLib.Rat.isUnitReducedPair_unitSternBrocotLevel`, `PaperLib.Rat.unitSternBrocotSet_zero`, `PaperLib.Rat.unitSternBrocotSet_succ`, `PaperLib.Rat.disjoint_unitSternBrocotSet_newSet`, `PaperLib.Rat.card_unitSternBrocotNewSet`, `PaperLib.Rat.card_unitSternBrocotSet`, `PaperLib.Rat.mem_unitSternBrocotSet_iff`, `PaperLib.Rat.fareyFinset_subset_unitSternBrocotSet`, `PaperLib.Rat.iUnion_unitSternBrocotSet`.
- **Unit tree, children & closest ancestors (`PaperLib.Rat`)**: `PaperLib.Rat.isTree_unitSternBrocotGraph`, `PaperLib.Rat.unitSternBrocotGraph_adj_iff`, `PaperLib.Rat.isChild_unitSternBrocotLeftChild`, `PaperLib.Rat.isChild_unitSternBrocotRightChild`, `PaperLib.Rat.isAncestor_unitSternBrocotGraph_iff_suffix`, `PaperLib.Rat.unitSternBrocotLeftChild_eq_mediant_leftBracket`, `PaperLib.Rat.unitSternBrocotRightChild_eq_mediant_rightBracket`, `PaperLib.Rat.isAncestor_unitLeftBracket_closest`, `PaperLib.Rat.isAncestor_unitRightBracket_closest`, `PaperLib.Rat.unitSternBrocotGraph_adj_one_half_one_third`, `PaperLib.Rat.not_unitSternBrocotGraph_adj_one_half_one_fourth`.

**Literature-linked results**

- *theorem, close match* — Establishes Farey-neighbor preservation under the Cayley shear map and proves bijectivity and order properties of the unit-interval Stern-Brocot tree. (88 declarations; Kesseböhmer & Stratmann 2007; Bates, Bunder & Tognetti 2010)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Kesseböhmer & Stratmann 2007](https://doi.org/10.1515/crelle.2007.029), *A multifractal analysis for Stern-Brocot intervals, continued fractions and diophantine growth rates*; [Bates, Bunder & Tognetti 2010](https://doi.org/10.1016/j.ejc.2010.04.002), *Linking the Calkin–Wilf and Stern–Brocot trees*


### Stern's Diatomic Series and Dijkstra's `fusc` Function

`PaperLib.NumberTheory.ContinuedFractions.SternDiatomic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/SternDiatomic/Basic.lean) · 54 public theorems · 4 definitions · 638 lines

This module develops Dijkstra's `fusc` function (`PaperLib.Nat.fusc`, OEIS A002487) and the algebraic mediant-insertion rows `PaperLib.sternMediantStep`, `PaperLib.sternRowGen`, and `PaperLib.sternRow` over arbitrary additive commutative monoids and over $\mathbb{N}$.

**Main declarations**

- `PaperLib.Nat.fusc`: Dijkstra's fusc (Stern diatomic) sequence satisfying `fusc 0 = 0`, `fusc 1 = 1`, `fusc (2 * n) = fusc n`, and `fusc (2 * n + 1) = fusc n + fusc (n + 1)`.
- `PaperLib.Nat.fusc_pos`, `PaperLib.Nat.fusc_eq_zero_iff`, `PaperLib.Nat.fusc_two_pow`, `PaperLib.Nat.fusc_coprime_succ`, `PaperLib.Nat.fusc_two_pow_add_eq`, `PaperLib.Nat.fusc_two_pow_succ_sub`, `PaperLib.Nat.fusc_two_pow_sub`: positivity, zero characterization, dyadic values, consecutive coprimality, and dyadic reflection identities.
- `PaperLib.sternMediantStep`: one-step mediant insertion between adjacent list entries in any `AddCommMonoid`.
- `PaperLib.sternRowGen`: the $n$-th generalized Stern row generated from endpoints $a, b$ in any `AddCommMonoid`, with length $2^n + 1$, endpoints $a, b$, even/odd index recursion, dyadic subdivision invariance, additive-homomorphism naturality, and reversal symmetry.
- `PaperLib.sternRow`: the canonical Stern diatomic row `PaperLib.sternRowGen (1 : ℕ) 1 n` (with `sternRow 0 = [1, 1]`, `sternRow 1 = [1, 2, 1]`, `sternRow 2 = [1, 3, 2, 3, 1]`, ...), positivity, adjacent coprimality, palindrome symmetry, and the `PaperLib.Nat.fusc` bridge `(PaperLib.sternRow n)[k] = PaperLib.Nat.fusc (2 ^ n + k)`.
- `PaperLib.sternRowGen_zero_one_getElem_eq_fusc`, `PaperLib.sternRowGen_zero_one_take_succ`: identification of `PaperLib.sternRowGen (0 : ℕ) 1 n` with `(PaperLib.Nat.fusc 0, ..., PaperLib.Nat.fusc (2 ^ n))` and prefix stabilization.

**Literature-linked results**

- *theorem, exact match* — Proves parity recurrences, consecutive coprimality, dyadic palindromic symmetries, row-sum formulas, and Fibonacci extremal bounds for Stern's diatomic sequence. (54 declarations; Northshield 2010; Lehmer 1929; Lind 1969; Calkin & Wilf 2000)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Northshield 2010](https://doi.org/10.4169/000298910x496714), *Stern's Diatomic Sequence 0, 1, 1, 2, 1, 3, 2, 3, 1, 4, ...*; [Lehmer 1929](https://doi.org/10.1080/00029890.1929.11986912), *On Stern's Diatomic Series*; [Lind 1969](https://doi.org/10.1215/s0012-7094-69-03608-4), *An extension of Stern's diatomic series*; [Calkin & Wilf 2000](https://doi.org/10.1080/00029890.2000.12005205), *Recounting the Rationals*


### Calkin–Wilf and Stern–Brocot Enumerations of the Positive Rationals

`PaperLib.NumberTheory.ContinuedFractions.SternDiatomic.CalkinWilf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/SternDiatomic/CalkinWilf.lean) · 64 public theorems · 12 definitions · 1,189 lines

This module develops the Calkin–Wilf enumeration and Calkin–Wilf tree alongside the Stern–Brocot mediant rows and breadth-first Stern–Brocot enumeration of $\mathbb{Q}_{>0}$ directly on canonical `Nat`, `Rat`, `PaperLib.sternRow`, and `Rat.AreFareyNeighbors` / `Rat.mediant` infrastructure:

- `PaperLib.Nat.calkinWilf`: the Calkin–Wilf enumeration $q(n) = \mathrm{fusc}(n + 1) / \mathrm{fusc}(n + 2)$ ($n \in \mathbb{N}$), so $q(0) = 1$, $q(1) = 1/2$, $q(2) = 2$, $q(3) = 1/3$, $q(4) = 3/2$, ...
- `PaperLib.Rat.calkinWilfLeft`, `PaperLib.Rat.calkinWilfRight`, `PaperLib.Rat.calkinWilfRow`: Calkin–Wilf child maps $q \mapsto q / (q + 1)$ and $q \mapsto q + 1$, child-recurrence laws $q(2n + 1) = q(n) / (q(n) + 1)$ and $q(2n + 2) = q(n) + 1$, and level-$k$ rows of length $2^k$.
- `PaperLib.Rat.calkinWilfSeqEquiv`: explicit equivalence $\mathbb{N} \simeq \{q : \mathbb{Q} // 0 < q\}$ via binary-parent Euclidean descent (`PaperLib.Nat.calkinWilf_injective`, `PaperLib.Nat.calkinWilf_surjective`).
- `PaperLib.Rat.sternBrocotPairRow`, `PaperLib.Rat.sternBrocotLevel`, `PaperLib.Rat.sternBrocotRow`: level-$k$ Stern–Brocot pair and rational rows backed by `PaperLib.sternRowGen (0, 1) (1, 0)` in $\mathbb{N} \times \mathbb{N}$, proving unimodular Farey adjacency along `PaperLib.Rat.sternBrocotLevel`, strict monotonicity `PaperLib.Rat.sortedLT_sternBrocotLevel`, and exact new-mediant recursion for `PaperLib.Rat.sternBrocotRow`.
- `PaperLib.Nat.revBits`, `PaperLib.Nat.sternBrocot`: $k$-bit bit-reversal involution, levelwise bit-reversal duality between `PaperLib.Rat.calkinWilfRow` and `PaperLib.Rat.sternBrocotRow`, the breadth-first Stern–Brocot enumeration `PaperLib.Nat.sternBrocot`, and `PaperLib.Rat.sternBrocotSeqEquiv : ℕ ≃ {q : ℚ // 0 < q}`.

**Main declarations**

- `PaperLib.Nat.calkinWilf`, `PaperLib.Nat.calkinWilf_def`, `PaperLib.Nat.calkinWilf_pos`, `PaperLib.Nat.calkinWilf_num`, `PaperLib.Nat.calkinWilf_den`, `PaperLib.Nat.calkinWilf_zero`, `PaperLib.Nat.calkinWilf_one`, `PaperLib.Nat.calkinWilf_two`, `PaperLib.Nat.calkinWilf_two_mul_add_one`, `PaperLib.Nat.calkinWilf_two_mul_add_two`, `PaperLib.Nat.calkinWilf_succ_eq_inv_floor_sub`
- `PaperLib.Rat.calkinWilfLeft`, `PaperLib.Rat.calkinWilfRight`, `PaperLib.Rat.calkinWilfRow`, `PaperLib.Rat.calkinWilfRow_getElem`, `PaperLib.Nat.calkinWilf_injective`, `PaperLib.Nat.calkinWilf_surjective`, `PaperLib.Nat.calkinWilf_bijective`, `PaperLib.Rat.calkinWilfSeqEquiv`
- `PaperLib.Nat.revBits`, `PaperLib.Nat.revBits_lt_two_pow`, `PaperLib.Nat.revBits_revBits`, `PaperLib.Nat.revBits_bijOn`
- `PaperLib.Rat.sternBrocotPairRow`, `PaperLib.Rat.sternBrocotLevel`, `PaperLib.Rat.sternBrocotRow`, `PaperLib.Rat.areFareyNeighbors_sternBrocotLevel`, `PaperLib.Rat.sortedLT_sternBrocotLevel`, `PaperLib.Rat.sternBrocotRow_getElem_eq_calkinWilf_revBits`, `PaperLib.Nat.sternBrocot`, `PaperLib.Nat.calkinWilf_eq_sternBrocot_revBits`, `PaperLib.Nat.sternBrocot_bijective`, `PaperLib.Rat.sternBrocotSeqEquiv`

**Literature-linked results**

- *theorem, exact match* — Proves bijectivity of both the Calkin-Wilf and breadth-first Stern-Brocot enumerations of positive rationals and relates them by bit-reversal within dyadic levels. (64 declarations; Calkin & Wilf 2000; Northshield 2010; Bates, Bunder & Tognetti 2010)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Calkin & Wilf 2000](https://doi.org/10.1080/00029890.2000.12005205), *Recounting the Rationals*; [Northshield 2010](https://doi.org/10.4169/000298910x496714), *Stern's Diatomic Sequence 0, 1, 1, 2, 1, 3, 2, 3, 1, 4, ...*; [Bates, Bunder & Tognetti 2010](https://doi.org/10.1016/j.ejc.2010.04.002), *Linking the Calkin–Wilf and Stern–Brocot trees*


### Coprime Pair Representations and Stern–Brocot Bijections for Dijkstra's `fusc` Function

`PaperLib.NumberTheory.ContinuedFractions.SternDiatomic.CoprimePairs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/SternDiatomic/CoprimePairs.lean) · 11 public theorems · 0 definitions · 402 lines

This module develops dyadic block-shift identities, dyadic coprimality, surjectivity, unit-value characterization, strict monotonicity across dyadic intervals, and the canonical Stern–Brocot bijection parametrizing all positive coprime pairs of natural numbers via Dijkstra's `PaperLib.Nat.fusc` sequence.

**Main declarations**

- `PaperLib.Nat.fusc_two_pow_sub_one`: evaluation at Mersenne numbers, $\mathrm{fusc}(2^r - 1) = r$.
- `PaperLib.Nat.fusc_two_pow_mul_add`: dyadic block linear combination identity $\mathrm{fusc}(2^r n + k) = \mathrm{fusc}(2^r - k)\mathrm{fusc}(n) + \mathrm{fusc}(k)\mathrm{fusc}(n + 1)$ for $k \le 2^r$.
- `PaperLib.Nat.fusc_coprime_two_pow_sub`, `PaperLib.Nat.fusc_coprime_two_pow_add`: dyadic coprimality of $\mathrm{fusc}(k)$ with $\mathrm{fusc}(2^r - k)$ and $\mathrm{fusc}(2^r + k)$ for $k \le 2^r$.
- `PaperLib.Nat.surjective_fusc`: surjectivity of `PaperLib.Nat.fusc` onto $\mathbb{N}$.
- `PaperLib.Nat.fusc_eq_one_iff`: characterization $\mathrm{fusc}(n) = 1 \iff \exists k,\, n = 2^k$.
- `PaperLib.Nat.fusc_lt_two_pow_add`: strict increase $\mathrm{fusc}(k) < \mathrm{fusc}(2^r + k)$ for $0 < k < 2^r$.
- `PaperLib.Nat.existsUnique_fusc_coprime_pair`: unique representation of every positive coprime pair $(x, y)$ as $(\mathrm{fusc}(2^r - k), \mathrm{fusc}(k))$ with $r \ge 1$, $k$ odd, and $k < 2^r$.
- `PaperLib.Nat.existsUnique_fusc_pair_of_lt_of_coprime`: unique representation of every positive ordered coprime pair $0 < a < b$ as $(\mathrm{fusc}(k), \mathrm{fusc}(2^r + k))$ with $r \ge 1$, $k$ odd, and $k < 2^r$.
- `PaperLib.Nat.not_exists_fusc_pair_zero_one`, `PaperLib.Nat.not_exists_fusc_pair_lt_two_one`: boundary and sharpness results for the positivity and ordering hypotheses.

**Literature-linked results**

- *theorem, exact match* — Proves dyadic block linear-combination identities, surjectivity, and unique representation of every positive coprime pair as consecutive values of Dijkstra's fusc sequence. (11 declarations; Northshield 2010; Calkin & Wilf 2000; Lehmer 1929)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Northshield 2010](https://doi.org/10.4169/000298910x496714), *Stern's Diatomic Sequence 0, 1, 1, 2, 1, 3, 2, 3, 1, 4, ...*; [Calkin & Wilf 2000](https://doi.org/10.1080/00029890.2000.12005205), *Recounting the Rationals*; [Lehmer 1929](https://doi.org/10.1080/00029890.1929.11986912), *On Stern's Diatomic Series*


### Stern–Brocot Matrices, Binary Words, and Row-Action Bridges

`PaperLib.NumberTheory.ContinuedFractions.SternDiatomic.Matrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/SternDiatomic/Matrix.lean) · 62 public theorems · 8 definitions · 536 lines

This module develops the $2 \times 2$ Stern–Brocot shear matrices $L = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and $R = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$, matrix word products over arbitrary semirings, explicit determinants, inverses, and characteristic-$p$ periods over rings and commutative rings, big-endian $n$-bit binary words `PaperLib.sternBinaryWord`, and the row-vector action bridge identifying `Matrix.vecMul ![a, b] (PaperLib.sternBinaryMatrix R n k)` with adjacent pairs of `PaperLib.sternRowGen a b n` and consecutive `PaperLib.Nat.fusc` values.

**Main declarations**

- `PaperLib.sternMatrixL`, `PaperLib.sternMatrixR`: the elementary $2 \times 2$ Stern shear matrices $L$ and $R$ over any `Semiring R`.
- `PaperLib.sternLetterMatrix`, `PaperLib.sternWordMatrix`: single-bit matrix assignment and left-to-right matrix word product over any `Semiring R`.
- `PaperLib.sternBinaryWord`, `PaperLib.sternBinaryMatrix`: big-endian $n$-bit binary word of $k \bmod 2^n$ and the associated $2 \times 2$ Stern matrix product over any `Semiring R`.
- `PaperLib.sternMatrixL_pow`, `PaperLib.sternMatrixR_pow`, `PaperLib.sternMatrixL_pow_charP`, `PaperLib.sternMatrixR_pow_charP`: explicit power formulas over any `Semiring R` and periodicity $L^p = R^p = I_2$ under `CharP R p`.
- `PaperLib.sternMatrixLInv`, `PaperLib.sternMatrixRInv`, `PaperLib.det_sternMatrixL`, `PaperLib.det_sternMatrixR`, `PaperLib.det_sternWordMatrix`, `PaperLib.det_sternBinaryMatrix`, `PaperLib.isUnit_sternMatrixL`, `PaperLib.isUnit_sternMatrixR`, `PaperLib.isUnit_sternWordMatrix`, `PaperLib.isUnit_sternBinaryMatrix`: explicit inverses over any `Ring R` and unimodularity / invertibility over any `CommRing R`.
- `PaperLib.vecMul_sternMatrixL`, `PaperLib.vecMul_sternMatrixR`, `PaperLib.vecMul_sternBinaryMatrix_eq_sternRowGen`, `PaperLib.vecMul_zero_one_sternBinaryMatrix_nat`, `PaperLib.vecMul_one_one_sternBinaryMatrix_nat`, `PaperLib.vecMul_zero_one_sternBinaryMatrix`, `PaperLib.vecMul_one_one_sternBinaryMatrix`: row-vector action identities connecting Stern binary matrices directly to `PaperLib.sternRowGen` and `PaperLib.Nat.fusc`.

**Literature-linked results**

- *theorem, exact match* — Establishes determinant, inverse, and modular period laws for Stern-Brocot shear matrices and identifies their row-vector action with consecutive fusc values. (62 declarations; Northshield 2010; Bates, Bunder & Tognetti 2010; Kesseböhmer & Stratmann 2007)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Northshield 2010](https://doi.org/10.4169/000298910x496714), *Stern's Diatomic Sequence 0, 1, 1, 2, 1, 3, 2, 3, 1, 4, ...*; [Bates, Bunder & Tognetti 2010](https://doi.org/10.1016/j.ejc.2010.04.002), *Linking the Calkin–Wilf and Stern–Brocot trees*; [Kesseböhmer & Stratmann 2007](https://doi.org/10.1515/crelle.2007.029), *A multifractal analysis for Stern-Brocot intervals, continued fractions and diophantine growth rates*


### The Positive Rational Stern–Brocot Binary Tree and Euclidean Word Bijection

`PaperLib.NumberTheory.ContinuedFractions.SternDiatomic.Tree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ContinuedFractions/SternDiatomic/Tree.lean) · 106 public theorems · 13 definitions · 1,125 lines

This module constructs the child and parent maps on the positive rational numbers $\mathbb{Q}_{>0} = \{q \in \mathbb{Q} \mid 0 < q\}$, establishes their exact reduced numerator and denominator formulas and Euclidean parent descent to the root $1$, builds the explicit binary word bijection `PaperLib.Rat.sternDiatomicEquiv : List Bool ≃ {q : ℚ // 0 < q}` and its $2 \times 2$ matrix bridge to `PaperLib.sternWordMatrix` and `PaperLib.Nat.fusc`, and constructs the rooted binary tree graph isomorphism `PaperLib.SimpleGraph.sternBrocotGraphIso :` `PaperLib.SimpleGraph.binaryWordGraph ≃g PaperLib.SimpleGraph.sternBrocotGraph`.

**Main declarations**

- `PaperLib.Rat.sternBrocotLeft`, `PaperLib.Rat.sternBrocotRight`, `PaperLib.Rat.sternBrocotStep`, `PaperLib.Rat.sternBrocotParent`: left child $L(q) = q / (q + 1)$, right child $R(q) = q + 1$, single-bit child step, and Euclidean parent map $P(q)$ on `{q : ℚ // 0 < q}`, with exact reduced fraction formulas, image trichotomy, injectivity, branch surjectivity, strict weight descent `PaperLib.Rat.sternBrocotParent_num_add_den_lt`, and root accessibility `PaperLib.Rat.exists_sternBrocotParent_iterate_eq_one`.
- `PaperLib.Rat.sternBrocotEval`, `PaperLib.Rat.sternBrocotCode`, `PaperLib.Rat.sternDiatomicEquiv`: binary word evaluation, well-founded Euclidean coding, and the bundled equivalence `List Bool ≃ {q : ℚ // 0 < q}`.
- `PaperLib.Rat.vecMul_one_one_sternWordMatrix_nat`, `PaperLib.Rat.coprime_vecMul_one_one_sternWordMatrix_nat`, `PaperLib.Rat.num_sternDiatomicEquiv_eq_vecMul`, `PaperLib.Rat.den_sternDiatomicEquiv_eq_vecMul`, `PaperLib.Rat.coe_sternDiatomicEquiv_sternBinaryWord`: exact row-vector matrix representation of numerators and denominators via `PaperLib.sternWordMatrix ℕ` and specialization to consecutive `PaperLib.Nat.fusc` ratios.
- `PaperLib.SimpleGraph.binaryWordGraph`, `PaperLib.SimpleGraph.sternBrocotGraph`, `PaperLib.SimpleGraph.sternBrocotGraphIso`, `PaperLib.SimpleGraph.isTree_binaryWordGraph`, `PaperLib.SimpleGraph.instLocallyFiniteBinaryWordGraph`, `PaperLib.SimpleGraph.isTree_sternBrocotGraph`, `PaperLib.SimpleGraph.instLocallyFiniteSternBrocotGraph`: locally finite rooted binary tree graphs on `List Bool` and `{q : ℚ // 0 < q}` and their explicit graph isomorphism.

**Literature-linked results**

- *theorem, exact match* — Proves Euclidean parent descent to 1, bijectivity of the binary-word Stern-Brocot map via 2x2 matrix products, and rooted binary-tree graph isomorphism. (106 declarations; Bates, Bunder & Tognetti 2010; Kesseböhmer & Stratmann 2007; Calkin & Wilf 2000; Northshield 2010)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Bates, Bunder & Tognetti 2010](https://doi.org/10.1016/j.ejc.2010.04.002), *Linking the Calkin–Wilf and Stern–Brocot trees*; [Kesseböhmer & Stratmann 2007](https://doi.org/10.1515/crelle.2007.029), *A multifractal analysis for Stern-Brocot intervals, continued fractions and diophantine growth rates*; [Calkin & Wilf 2000](https://doi.org/10.1080/00029890.2000.12005205), *Recounting the Rationals*; [Northshield 2010](https://doi.org/10.4169/000298910x496714), *Stern's Diatomic Sequence 0, 1, 1, 2, 1, 3, 2, 3, 1, 4, ...*


