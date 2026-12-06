# Interval Arithmetic

Area `PaperLib.NumericalAnalysis.IntervalArithmetic` of DeepMind's PaperLib: 28 modules, 2,102 public theorems, 464 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineErrorForm` | 48 | Symbolic Range–Error Pairs and Floating-Point Rounding Soundness |
| `AffineForm` | 65 | Symbolic Affine Forms and Enclosure Operations |
| `Basic` | 100 | Exact Interval Arithmetic, Rational Bridges, Norms, and Radii |
| `Box` | 46 | Interval Boxes, Interval Matrices, and Interval Extensions |
| `Box2D` | 99 | Interval Hausdorff Distance, Axis-Aligned 2D Boxes, and Exact Range Intervals |
| `BoxSearch` | 51 | Multi-Dimensional Closed Hyper-Rectangles, Bisection Branch-and-Bound, and Affine Box Integrals |
| `ComplexBox` | 77 | Complex Box Norms, Induced Matrix Norms, and Rectangular Interval Vectors/Matrices |
| `ComplexInterval` | 124 | Complex Rectangular and Midpoint-Radius Disc Interval Arithmetic |
| `ComplexRectEnclosure` | 128 | Nonnegative Width, Radius, Hausdorff Metric, and Centered-Form Bridges for Complex Rectangles |
| `Convergence` | 14 | Krawczyk Perturbation Bounds, Convergence, Rational Bridge, and Centered Form |
| `DyadicRounding` | 71 | Outward Dyadic Endpoint Rounding and Nested Dyadic Interval Enclosures |
| `FuzzyNumber` | 86 | Fuzzy Numbers, Horizontal Membership Functions, and the Granular Metric |
| `GeneralizedHukuhara` | 131 | Generalized Hukuhara Interval Calculus |
| `GranularCalculus` | 35 | Granular Continuity, Differentiability, and Integration of Fuzzy Functions |
| `Horner` | 87 | Horner Polynomial Evaluation and Interval Horner Enclosures |
| `IntervalBox` | 82 | Axis-Aligned Interval Boxes, Signed Affine Bounds, and Branch-and-Bound Covers |
| `IntervalEnclosure/Basic` | 212 | Multivariate Real Interval Enclosures and Matrix Infinity Norms |
| `IntervalEnclosure/Krawczyk` | 43 | Interval Enclosures and the Krawczyk Existence and Uniqueness Theorem |
| `IntervalMatrix/Basic` | 87 | Real Interval Matrices and Modified Midpoint–Radius Splittings |
| `IntervalMatrix/EigenvalueBounds` | 31 | Spectral Eigenvalue Lower Bounds for Symmetric Interval Matrices |
| `IntervalMatrix/GaussSeidel` | 83 | Interval Gauss-Seidel Method and Interval M-Matrices |
| `Krawczyk` | 30 | Interval Krawczyk Operator, Existence–Uniqueness, and Smooth Implicit Branches |
| `LinearRelaxation` | 57 | McCormick Bilinear Envelopes and Linear Relaxations of One-Dimensional Functions |
| `Poly` | 27 | Multivariate Polynomial Interval Extensions and Calculus Bridges |
| `RangeFunction` | 58 | Interval Range Functions, Convergence Orders, and the Cornelius–Lohner Framework |
| `RatEnclosure` | 62 | Rational Interval Enclosures and Algebraic Homomorphisms |
| `RealInterval` | 117 | Real Closed Interval Arithmetic |
| `TrigInterval` | 51 | Trigonometric Interval Arithmetic and Binary Divide-and-Conquer Iteration |

### Symbolic Range–Error Pairs and Floating-Point Rounding Soundness

`PaperLib.NumericalAnalysis.IntervalArithmetic.AffineErrorForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/AffineErrorForm.lean) · 48 public theorems · 13 definitions · 713 lines

Flags: 2 formalization caveats

Symbolic `(range, err)` pairs (`RangeErrorPair V n`) separating an exact symbolic range expression $r(v)$ from a symbolic affine error form $\hat{e}(v, \epsilon)$ with $n$ noise symbols, together with exact affine arithmetic operations (`ofConst`, `ofInput`, `add`, `neg`, `sub`, `embedSucc`), sound nonlinear operations (`mul`, `inv`, `div`), and IEEE-style floating-point rounding (`round`).

**Main declarations**

- `PaperLib.NumericalAnalysis.RangeErrorPair`, `PaperLib.NumericalAnalysis.RangeErrorPair.instNontrivialRangeErrorPair`.
- `PaperLib.NumericalAnalysis.RangeErrorPair.totalForm`, `PaperLib.NumericalAnalysis.RangeErrorPair.totalForm_def`, `PaperLib.NumericalAnalysis.RangeErrorPair.eval_totalForm`.
- `PaperLib.NumericalAnalysis.RangeErrorPair.Encloses`, `PaperLib.NumericalAnalysis.RangeErrorPair.encloses_def`, `PaperLib.NumericalAnalysis.RangeErrorPair.encloses_iff`, `PaperLib.NumericalAnalysis.RangeErrorPair.Encloses.exact_eq`, `PaperLib.NumericalAnalysis.RangeErrorPair.Encloses.fp_sub_exact`, `PaperLib.NumericalAnalysis.RangeErrorPair.Encloses.fp_eq`, `PaperLib.NumericalAnalysis.RangeErrorPair.Encloses.mem_totalForm_intervalAt`, `PaperLib.NumericalAnalysis.RangeErrorPair.Encloses.abs_fp_le`.
- `PaperLib.NumericalAnalysis.RangeErrorPair.ofConst`, `PaperLib.NumericalAnalysis.RangeErrorPair.encloses_ofConst`, `PaperLib.NumericalAnalysis.RangeErrorPair.ofInput`, `PaperLib.NumericalAnalysis.RangeErrorPair.encloses_ofInput`, `PaperLib.NumericalAnalysis.RangeErrorPair.add`, `PaperLib.NumericalAnalysis.RangeErrorPair.Encloses.add`, `PaperLib.NumericalAnalysis.RangeErrorPair.neg`, `PaperLib.NumericalAnalysis.RangeErrorPair.Encloses.neg`, `PaperLib.NumericalAnalysis.RangeErrorPair.sub`, `PaperLib.NumericalAnalysis.RangeErrorPair.Encloses.sub`, `PaperLib.NumericalAnalysis.RangeErrorPair.embedSucc`, `PaperLib.NumericalAnalysis.RangeErrorPair.Encloses.embedSucc`.
- `PaperLib.NumericalAnalysis.RangeErrorPair.mul`, `PaperLib.NumericalAnalysis.RangeErrorPair.mul_sound`, `PaperLib.NumericalAnalysis.RangeErrorPair.mul_sound_centered`, `PaperLib.NumericalAnalysis.RangeErrorPair.mul_sound_general`.
- `PaperLib.NumericalAnalysis.RangeErrorPair.inv`, `PaperLib.NumericalAnalysis.RangeErrorPair.inv_sound`, `PaperLib.NumericalAnalysis.RangeErrorPair.inv_sound_of_margin`.
- `PaperLib.NumericalAnalysis.RangeErrorPair.div`, `PaperLib.NumericalAnalysis.RangeErrorPair.div_sound`, `PaperLib.NumericalAnalysis.RangeErrorPair.div_sound_of_margin`.
- `PaperLib.NumericalAnalysis.RangeErrorPair.round`, `PaperLib.NumericalAnalysis.RangeErrorPair.round_sound`, `PaperLib.NumericalAnalysis.RangeErrorPair.round_sound_of_abs_le`.
- `PaperLib.NumericalAnalysis.RangeErrorPair.exists_encloses`, `PaperLib.NumericalAnalysis.RangeErrorPair.exists_not_encloses`.

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Darulova & Kuncak 2017](https://doi.org/10.1145/3014426), *Towards a Compiler for Reals*; [de Figueiredo & Stolfi 2004](https://doi.org/10.1023/b:numa.0000049462.70970.b6), *Affine Arithmetic: Concepts and Applications*; [Stolfi & De Figueiredo 2003](https://doi.org/10.5540/tema.2003.04.03.0297), *An Introduction to Affine Arithmetic*


### Symbolic Affine Forms and Enclosure Operations

`PaperLib.NumericalAnalysis.IntervalArithmetic.AffineForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/AffineForm.lean) · 65 public theorems · 17 definitions · 632 lines

Flags: 1 formalization caveat

Symbolic affine forms $\hat{x}(v, \epsilon) = x_0(v) + \sum_{i=0}^{n-1} x_i(v)\,\epsilon_i$ parameterized by symbolic input variables $v \in V$ and bounded noise symbols $\epsilon \in [-1, 1]^n$, together with standard real affine forms `AffineForm n`, exact affine combinators, noise-dimension extension (`embedSucc`, `appendNoise`), radius and interval enclosures (`radius`, `intervalAt`), supremum-norm bounds (`supAbsOn`), and a concrete correlation-cancellation witness against naive interval subtraction.

**Main declarations**

- `PaperLib.NumericalAnalysis.SymAffineForm`, `PaperLib.NumericalAnalysis.AffineForm`, `PaperLib.NumericalAnalysis.SymAffineForm.instNontrivialSymAffineForm`.
- `PaperLib.NumericalAnalysis.SymAffineForm.IsNoise`, `PaperLib.NumericalAnalysis.SymAffineForm.isNoise_def`, `PaperLib.NumericalAnalysis.SymAffineForm.isNoise_iff`, `PaperLib.NumericalAnalysis.SymAffineForm.isNoise_zero`, `PaperLib.NumericalAnalysis.SymAffineForm.isNoise_neg`, `PaperLib.NumericalAnalysis.SymAffineForm.IsNoise.castSucc`, `PaperLib.NumericalAnalysis.SymAffineForm.exists_isNoise`, `PaperLib.NumericalAnalysis.SymAffineForm.exists_not_isNoise`.
- `PaperLib.NumericalAnalysis.SymAffineForm.eval`, `PaperLib.NumericalAnalysis.SymAffineForm.eval_def`, `PaperLib.NumericalAnalysis.SymAffineForm.eval_zero`.
- `PaperLib.NumericalAnalysis.SymAffineForm.const`, `PaperLib.NumericalAnalysis.SymAffineForm.var`, `PaperLib.NumericalAnalysis.SymAffineForm.add`, `PaperLib.NumericalAnalysis.SymAffineForm.neg`, `PaperLib.NumericalAnalysis.SymAffineForm.sub`, `PaperLib.NumericalAnalysis.SymAffineForm.smul`, `PaperLib.NumericalAnalysis.SymAffineForm.affineComb`, `PaperLib.NumericalAnalysis.SymAffineForm.embedSucc`, `PaperLib.NumericalAnalysis.SymAffineForm.appendNoise`, `PaperLib.NumericalAnalysis.SymAffineForm.extendNoise`, `PaperLib.NumericalAnalysis.SymAffineForm.exists_noise_mul_eq_of_abs_le`.
- `PaperLib.NumericalAnalysis.SymAffineForm.radius`, `PaperLib.NumericalAnalysis.SymAffineForm.radius_nonneg`, `PaperLib.NumericalAnalysis.SymAffineForm.radius_add_le`, `PaperLib.NumericalAnalysis.SymAffineForm.radius_smul`, `PaperLib.NumericalAnalysis.SymAffineForm.radius_appendNoise`.
- `PaperLib.NumericalAnalysis.SymAffineForm.intervalAt`, `PaperLib.NumericalAnalysis.SymAffineForm.abs_eval_sub_center_le_radius`, `PaperLib.NumericalAnalysis.SymAffineForm.abs_eval_le_abs_center_add_radius`, `PaperLib.NumericalAnalysis.SymAffineForm.mem_intervalAt`, `PaperLib.NumericalAnalysis.SymAffineForm.supAbsOn`, `PaperLib.NumericalAnalysis.SymAffineForm.bddAbove_abs_eval_on`, `PaperLib.NumericalAnalysis.SymAffineForm.abs_eval_le_supAbsOn`, `PaperLib.NumericalAnalysis.SymAffineForm.supAbsOn_le_of_forall`, `PaperLib.NumericalAnalysis.SymAffineForm.exists_cancellation_strictly_tighter_than_interval`.

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [de Figueiredo & Stolfi 2004](https://doi.org/10.1023/b:numa.0000049462.70970.b6), *Affine Arithmetic: Concepts and Applications*; [Stolfi & De Figueiredo 2003](https://doi.org/10.5540/tema.2003.04.03.0297), *An Introduction to Affine Arithmetic*; [Degrauwe, Lombaert & De Roeck 2009](https://doi.org/10.1016/j.compstruc.2009.11.003), *Improving interval analysis in finite element calculations by means of affine arithmetic*


### Exact Interval Arithmetic, Rational Bridges, Norms, and Radii

`PaperLib.NumericalAnalysis.IntervalArithmetic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/Basic.lean) · 100 public theorems · 11 definitions · 1,030 lines

This module develops scalar interval arithmetic on Mathlib's `NonemptyInterval α` over linearly ordered rings and fields (specializing to `ℚ` and `ℝ`), extending `PaperLib.Data.Rat.Interval`:

1. **Rational bridges and exact interval operations**: embeddings `ofRatInterval`, `ofRatIntervalReal`, and `castReal` from `RatInterval` and `NonemptyInterval ℚ` into `NonemptyInterval ℝ`; scalar multiplication `smul`, exact four-corner interval multiplication `mul`, powers `pow`, and finite `Finset` products `finProd`; exact set-image identities (`coe_add_eq_image2`, `coe_neg_eq_image`, `coe_sub_eq_image2`, `coe_smul_eq_image`, `coe_mul_eq_image2`) over any linearly ordered field; and inclusion isotonicity (`add_mono`, `neg_mono`, `sub_mono`, `smul_mono`, `mul_mono`, `pow_mono`, `finProd_mono`).
2. **Interval magnitude norms, midpoints, radii, and width bounds**: `intervalNorm`, `midpoint`, `radius`, `centeredInterval`, exact centered-ball containment characterizations (`intervalNorm_le_iff`, `intervalNorm_lt_iff`, `le_centeredInterval_zero_iff`), and interval width propagation bounds (`length_smul`, `length_mul_le`, `length_pow_le`, `length_finProd_le`).
3. **Non-vacuity and separation witnesses**: rational multiplication computation, the quadratic interval dependency gap on `[-1, 1]`, and separation between closed ball containment and strict norm inequality.

**Main declarations**

- `IntervalArithmetic.ofRatInterval`, `IntervalArithmetic.ofRatIntervalReal`, `IntervalArithmetic.castReal`, `IntervalArithmetic.mem_ofRatIntervalReal_iff`, `IntervalArithmetic.coe_add_eq_image2`, `IntervalArithmetic.coe_neg_eq_image`, `IntervalArithmetic.coe_sub_eq_image2`, `IntervalArithmetic.add_mono`, `IntervalArithmetic.neg_mono`, `IntervalArithmetic.sub_mono`, `IntervalArithmetic.sum_mem_sum`, `IntervalArithmetic.sum_mono`.
- `IntervalArithmetic.smul`, `IntervalArithmetic.mul`, `IntervalArithmetic.pow`, `IntervalArithmetic.finProd`, `IntervalArithmetic.coe_smul_eq_image`, `IntervalArithmetic.coe_mul_eq_image2`.
- `IntervalArithmetic.intervalNorm`, `IntervalArithmetic.midpoint`, `IntervalArithmetic.radius`, `IntervalArithmetic.centeredInterval`, `IntervalArithmetic.mem_centeredInterval_iff`, `IntervalArithmetic.intervalNorm_le_iff`, `IntervalArithmetic.intervalNorm_lt_iff`, `IntervalArithmetic.le_centeredInterval_zero_iff`, `IntervalArithmetic.length_smul`, `IntervalArithmetic.length_mul_le`, `IntervalArithmetic.length_pow_le`, `IntervalArithmetic.length_finProd_le`.
- `IntervalArithmetic.intervalMul_witness_rat`, `IntervalArithmetic.intervalMul_dependency_gap`, `IntervalArithmetic.noncentered_norm_vs_strict_witness`.

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Alefeld & Herzberger 1983](https://doi.org/10.1016/c2009-0-21898-8), *Introduction to Interval Computations*; [Moore 1979](https://doi.org/10.1137/1.9781611970906), *Methods and Applications of Interval Analysis*


### Interval Boxes, Interval Matrices, and Interval Extensions

`PaperLib.NumericalAnalysis.IntervalArithmetic.Box` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/Box.lean) · 46 public theorems · 18 definitions · 438 lines

This module develops coordinate interval boxes, interval matrices, and general interval extensions built on `IntervalArithmetic.Basic`:

1. **Interval boxes**: coordinatewise box membership `boxMem`, `boxSet`, strict interior `boxInterior`, max norm `boxMaxNorm`, max radius `boxMaxRadius`, midpoint vector `boxMidpoint`, centered hypercubes `centeredBox`, box arithmetic enclosure, and norm-to-cube characterizations.
2. **Interval matrices**: entrywise matrix enclosure `intervalMatMem`, mixed scalar-interval matrix products (`matMulIntervalVec`, `matMulIntervalMat`), interval-matrix-interval-vector products (`intervalMatMulVec`), soundness, monotonicity, and row-sum max-norm bounds (`boxMaxNorm_intervalMatMulVec_le`).
3. **General interval extensions**: enclosure, inclusion-isotone, and width-convergent predicates for scalar, vector, and matrix-valued maps (`IsIntervalExt`, `IsIsotoneIntervalExt`, `IsConvergentIntervalExt`, `IsVectorIntervalExt`, `IsConvergentVectorIntervalExt`, `IsMatrixIntervalExt`, `IsConvergentMatrixIntervalExt`), together with a non-convergent constant enclosure witness (`constantExt_not_isConvergent_witness`).

**Main declarations**

- `IntervalArithmetic.boxMem`, `IntervalArithmetic.boxSet`, `IntervalArithmetic.boxInterior`, `IntervalArithmetic.boxMaxNorm`, `IntervalArithmetic.boxMaxRadius`, `IntervalArithmetic.boxMidpoint`, `IntervalArithmetic.centeredBox`, `IntervalArithmetic.le_centeredBox_zero_iff`.
- `IntervalArithmetic.intervalMatMem`, `IntervalArithmetic.matMulIntervalVec`, `IntervalArithmetic.matMulIntervalMat`, `IntervalArithmetic.intervalMatMulVec`, `IntervalArithmetic.mulVec_mem_matMulIntervalVec`, `IntervalArithmetic.mulVec_mem_intervalMatMulVec`, `IntervalArithmetic.boxMaxNorm_intervalMatMulVec_le`.
- `IntervalArithmetic.IsIntervalExt`, `IntervalArithmetic.IsIsotoneIntervalExt`, `IntervalArithmetic.IsConvergentIntervalExt`, `IntervalArithmetic.IsVectorIntervalExt`, `IntervalArithmetic.IsConvergentVectorIntervalExt`, `IntervalArithmetic.IsMatrixIntervalExt`, `IntervalArithmetic.IsConvergentMatrixIntervalExt`, `IntervalArithmetic.constantExt_not_isConvergent_witness`.

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Neumaier 1990](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Moore 1979](https://doi.org/10.1137/1.9781611970906), *Methods and Applications of Interval Analysis*


### Interval Hausdorff Distance, Axis-Aligned 2D Boxes, and Exact Range Intervals

`PaperLib.NumericalAnalysis.IntervalArithmetic.Box2D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/Box2D.lean) · 99 public theorems · 18 definitions · 674 lines

Flags: 1 formalization caveat

Set-theoretic, metric, and exact-range extensions of `NumericalAnalysis.RealInterval`, together with two-dimensional closed axis-aligned boxes `NumericalAnalysis.Box2D` and the uniform supremum norm `NumericalAnalysis.supNormOn2D`, formalized under standard Lean axioms.

**Main declarations**

- `NumericalAnalysis.RealInterval.toSet`, `NumericalAnalysis.RealInterval.subset`, `NumericalAnalysis.RealInterval.mag`, `NumericalAnalysis.RealInterval.hausdorffDist`, `NumericalAnalysis.RealInterval.hausdorffDist_eq_metric`, `NumericalAnalysis.RealInterval.ofBddNonempty`, `NumericalAnalysis.RealInterval.toSet_ofBddNonempty_of_isConnected_isCompact`, `NumericalAnalysis.RealInterval.exactRange1D`.
- `NumericalAnalysis.Box2D`, `NumericalAnalysis.Box2D.toSet`, `NumericalAnalysis.Box2D.mem`, `NumericalAnalysis.Box2D.mid`, `NumericalAnalysis.Box2D.rad`, `NumericalAnalysis.Box2D.wid`, `NumericalAnalysis.Box2D.subset`, `NumericalAnalysis.Box2D.IsSquare`, `NumericalAnalysis.Box2D.ofSquare`, `NumericalAnalysis.Box2D.unitBox`, `NumericalAnalysis.RealInterval.exactRange2D`, `NumericalAnalysis.supNormOn2D`, `NumericalAnalysis.supNormOn2D_eq_exactRange2D_mag`.
- `NumericalAnalysis.exactRange1D_sq_unitInterval`, `NumericalAnalysis.exactRange2D_add_sq_unitBox`, `NumericalAnalysis.supNormOn2D_add_sq_unitBox`.

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Mayer 2017](https://doi.org/10.1515/9783110499469), *Interval Analysis and Automatic Result Verification*; [Alefeld & Herzberger 1983](https://doi.org/10.1016/c2009-0-21898-8), *Introduction to Interval Computations*


### Multi-Dimensional Closed Hyper-Rectangles, Bisection Branch-and-Bound, and Affine Box Integrals

`PaperLib.NumericalAnalysis.IntervalArithmetic.BoxSearch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/BoxSearch.lean) · 51 public theorems · 19 definitions · 932 lines

Exact closed coordinate hyper-rectangles (`PaperLib.NumericalAnalysis.RealBox`) in `Fin d → ℝ`, longest-edge coordinate bisection with dyadic width decay, depth-bounded interval branch-and-bound positivity verification (`PaperLib.NumericalAnalysis.RealBox.verifyGt`), and closed-form box integrals of affine functions (`PaperLib.NumericalAnalysis.AffineBound`).

**Main declarations**

- `PaperLib.NumericalAnalysis.RealBox`, `PaperLib.NumericalAnalysis.RealBox.mem`, `PaperLib.NumericalAnalysis.RealBox.mem_def`, `PaperLib.NumericalAnalysis.RealBox.mem_mk`, `PaperLib.NumericalAnalysis.RealBox.mem_iff_pi_Icc`, `PaperLib.NumericalAnalysis.RealBox.set`, `PaperLib.NumericalAnalysis.RealBox.mem_set_iff`, `PaperLib.NumericalAnalysis.RealBox.isCompact_set`, `PaperLib.NumericalAnalysis.RealBox.nonempty_set`, `PaperLib.NumericalAnalysis.RealBox.mid`, `PaperLib.NumericalAnalysis.RealBox.mid_apply`, `PaperLib.NumericalAnalysis.RealBox.mem_mid`, `PaperLib.NumericalAnalysis.RealBox.nonempty`, `PaperLib.NumericalAnalysis.RealBox.singleton`, `PaperLib.NumericalAnalysis.RealBox.mem_singleton_iff`, `PaperLib.NumericalAnalysis.RealBox.ofCenterRadius`, `PaperLib.NumericalAnalysis.RealBox.mem_ofCenterRadius_iff`, `PaperLib.NumericalAnalysis.RealBox.instPartialOrder`, `PaperLib.NumericalAnalysis.RealBox.le_def`, `PaperLib.NumericalAnalysis.RealBox.le_refl`, `PaperLib.NumericalAnalysis.RealBox.le_trans`, `PaperLib.NumericalAnalysis.RealBox.mem_of_le`, `PaperLib.NumericalAnalysis.RealBox.set_subset_of_le`, `PaperLib.NumericalAnalysis.RealBox.le_iff_set_subset`, `PaperLib.NumericalAnalysis.RealBox.volume`, `PaperLib.NumericalAnalysis.RealBox.volume_def`, `PaperLib.NumericalAnalysis.RealBox.volume_nonneg`, `PaperLib.NumericalAnalysis.RealBox.volume_pos_iff`, `PaperLib.NumericalAnalysis.RealBox.maxWidth`, `PaperLib.NumericalAnalysis.RealBox.maxWidth_def`, `PaperLib.NumericalAnalysis.RealBox.maxWidth_nonneg`, `PaperLib.NumericalAnalysis.RealBox.wid_le_maxWidth`, `PaperLib.NumericalAnalysis.RealBox.maxWidth_le_iff`, `PaperLib.NumericalAnalysis.RealBox.exists_wid_eq_maxWidth`, `PaperLib.NumericalAnalysis.RealBox.abs_sub_le_maxWidth`.
- `PaperLib.NumericalAnalysis.RealInterval.leftHalf`, `PaperLib.NumericalAnalysis.RealInterval.rightHalf`, `PaperLib.NumericalAnalysis.RealInterval.leftHalf_lo`, `PaperLib.NumericalAnalysis.RealInterval.leftHalf_hi`, `PaperLib.NumericalAnalysis.RealInterval.rightHalf_lo`, `PaperLib.NumericalAnalysis.RealInterval.rightHalf_hi`, `PaperLib.NumericalAnalysis.RealInterval.wid_leftHalf`, `PaperLib.NumericalAnalysis.RealInterval.wid_rightHalf`, `PaperLib.NumericalAnalysis.RealInterval.mem_leftHalf_or_rightHalf`.
- `PaperLib.NumericalAnalysis.RealBox.splitAt`, `PaperLib.NumericalAnalysis.RealBox.mem_splitAt_iff`, `PaperLib.NumericalAnalysis.RealBox.splitAt_fst_le`, `PaperLib.NumericalAnalysis.RealBox.splitAt_snd_le`, `PaperLib.NumericalAnalysis.RealBox.volume_splitAt_fst`, `PaperLib.NumericalAnalysis.RealBox.volume_splitAt_snd`, `PaperLib.NumericalAnalysis.RealBox.bisectStep`, `PaperLib.NumericalAnalysis.RealBox.mem_bisectStep_iff`, `PaperLib.NumericalAnalysis.RealBox.bisectStep_fst_le`, `PaperLib.NumericalAnalysis.RealBox.bisectStep_snd_le`, `PaperLib.NumericalAnalysis.RealBox.bisectChild`, `PaperLib.NumericalAnalysis.RealBox.iterBisectStep`, `PaperLib.NumericalAnalysis.RealBox.iterBisectStep_le`, `PaperLib.NumericalAnalysis.RealBox.maxWidth_iter_bisectStep_add_le`, `PaperLib.NumericalAnalysis.RealBox.maxWidth_iter_bisectStep_le`, `PaperLib.NumericalAnalysis.RealBox.verifyGt`, `PaperLib.NumericalAnalysis.RealBox.forall_lt_of_verifyGt`, `PaperLib.NumericalAnalysis.RealBox.exists_verifyGt_eq_true`.
- `PaperLib.NumericalAnalysis.AffineBound`, `PaperLib.NumericalAnalysis.AffineBound.eval`, `PaperLib.NumericalAnalysis.AffineBound.eval_def`, `PaperLib.NumericalAnalysis.AffineBound.eval_apply`, `PaperLib.NumericalAnalysis.AffineBound.boxIntegralFormula`, `PaperLib.NumericalAnalysis.AffineBound.boxIntegralSimplified`, `PaperLib.NumericalAnalysis.AffineBound.boxIntegralFormula_eq_simplified`, `PaperLib.NumericalAnalysis.AffineBound.integral_eval_set_eq_boxIntegralFormula`, `PaperLib.NumericalAnalysis.AffineBound.integral_eval_set_eq_simplified`.

**Literature-linked results**

- *theorem, exact match* — Closed coordinate hyper-rectangles, longest-edge coordinate bisection, depth-bounded interval branch-and-bound verifier, and closed-form box integrals of affine functions. (9 declarations; Moore, Kearfott & Cloud 2009)
- *theorem, exact match* — Compactness of coordinate boxes, dyadic width decay under longest-edge bisection, soundness and completeness of branch-and-bound positivity verification, and exact Lebesgue integrals of affine bounds. (6 declarations; Moore, Kearfott & Cloud 2009)

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*


### Complex Box Norms, Induced Matrix Norms, and Rectangular Interval Vectors/Matrices

`PaperLib.NumericalAnalysis.IntervalArithmetic.ComplexBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/ComplexBox.lean) · 77 public theorems · 23 definitions · 895 lines

Foundational normed-space and interval-arithmetic infrastructure on $\mathbb{C}^n \cong \mathbb{R}^{2n}$ with the rectangular ($\ell_\infty$ on $\mathbb{R}^{2n}$) box norm. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `NumericalAnalysis.complexBoxNorm`, `NumericalAnalysis.complexVecBoxNorm`.
- `NumericalAnalysis.ComplexBoxSpace`, `NumericalAnalysis.ComplexBoxSpace.linearEquivPi`, `NumericalAnalysis.ComplexBoxSpace.continuousLinearEquivPi`.
- `NumericalAnalysis.toComplexBoxCLM`, `NumericalAnalysis.complexMatrixBoxNorm`.
- `NumericalAnalysis.ComplexIntervalVec`, `NumericalAnalysis.ComplexIntervalMat`, `NumericalAnalysis.memComplexIntervalVec`, `NumericalAnalysis.memComplexIntervalMat`, `NumericalAnalysis.complexRectNorm`, `NumericalAnalysis.complexIntervalVecNorm`, `NumericalAnalysis.closedComplexBox`, `NumericalAnalysis.unitComplexBox`, `NumericalAnalysis.scaleComplexBox`, `NumericalAnalysis.centerComplexBox`.
- `NumericalAnalysis.complexIntervalVecAdd`, `NumericalAnalysis.complexIntervalMatSub`, `NumericalAnalysis.complexIntervalMatId`, `NumericalAnalysis.finComplexRectSum`, `NumericalAnalysis.matComplexIntervalMatMul`, `NumericalAnalysis.complexIntervalMatMulVec`.

**Main results**

- `NumericalAnalysis.complexVecBoxNorm_le_norm`, `NumericalAnalysis.norm_le_two_mul_complexVecBoxNorm`, `NumericalAnalysis.ComplexBoxSpace.instCompleteSpace`.
- `NumericalAnalysis.complexVecBoxNorm_mulVec_entry_bound`, `NumericalAnalysis.complexVecBoxNorm_mulVec_le`, `NumericalAnalysis.complexMatrixBoxNorm_mul_le`.
- `NumericalAnalysis.closedComplexBox_convex`, `NumericalAnalysis.closedComplexBox_isCompact`, `NumericalAnalysis.memComplexIntervalVec_centerComplexBox_iff`, `NumericalAnalysis.mem_complexIntervalVecAdd`, `NumericalAnalysis.mem_complexIntervalMatSub`, `NumericalAnalysis.mem_matComplexIntervalMatMul`, `NumericalAnalysis.mem_complexIntervalMatMulVec`.

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Neumaier 1990](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Tucker 2011](https://doi.org/10.1515/9781400838974), *Validated Numerics: A Short Introduction to Rigorous Computations*


### Complex Rectangular and Midpoint-Radius Disc Interval Arithmetic

`PaperLib.NumericalAnalysis.IntervalArithmetic.ComplexInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/ComplexInterval.lean) · 124 public theorems · 37 definitions · 905 lines

Canonical models of complex interval arithmetic enclosing `ℂ`:

1. **Complex rectangular intervals (`ComplexRectInterval`)**: axis-aligned boxes `re × im ⊆ ℂ` over `RealInterval`, with embeddings of points (`singleton`) and real intervals (`ofRealInterval`), component projections (`rePart`, `imPart`), and sound interval operations (`add`, `neg`, `sub`, `conj`, `mul`, `smulReal`).
2. **Complex midpoint-radius disc intervals (`ComplexDiscInterval`)**: closed Euclidean discs `{z ∈ ℂ : ‖z - mid‖ ≤ rad}` with `0 ≤ rad` (Rump's midpoint-radius arithmetic), with embeddings (`singleton`, `ofRealInterval`), component projections (`rePart`, `imPart`), operations (`add`, `neg`, `sub`, `conj`, `mul`), and mutual enclosure bridges (`ComplexRectInterval.toComplexDisc`, `ComplexDiscInterval.toComplexRect`).
3. **Computable rational complex rectangles (`RatComplexRect`)**: axis-aligned rectangles over `RatInterval` supporting kernel-reducible arithmetic (`by decide`) and lifting via `toComplexRectInterval`.

**Main declarations**

- `NumericalAnalysis.ComplexRectInterval`, `NumericalAnalysis.ComplexRectInterval.mem`, `NumericalAnalysis.ComplexRectInterval.nonempty`, `NumericalAnalysis.ComplexRectInterval.exists_not_mem`, `NumericalAnalysis.ComplexRectInterval.instNontrivial`, `NumericalAnalysis.ComplexRectInterval.mem_of_le`, `NumericalAnalysis.ComplexRectInterval.singleton`, `NumericalAnalysis.ComplexRectInterval.ofRealInterval`, `NumericalAnalysis.ComplexRectInterval.rePart`, `NumericalAnalysis.ComplexRectInterval.imPart`, `NumericalAnalysis.ComplexRectInterval.add`, `NumericalAnalysis.ComplexRectInterval.neg`, `NumericalAnalysis.ComplexRectInterval.sub`, `NumericalAnalysis.ComplexRectInterval.conj`, `NumericalAnalysis.ComplexRectInterval.mul`, `NumericalAnalysis.ComplexRectInterval.smulReal`, `NumericalAnalysis.ComplexRectInterval.toComplexDisc`.
- `NumericalAnalysis.ComplexDiscInterval`, `NumericalAnalysis.ComplexDiscInterval.mem`, `NumericalAnalysis.ComplexDiscInterval.mem_mid`, `NumericalAnalysis.ComplexDiscInterval.mem_closedBall_iff`, `NumericalAnalysis.ComplexDiscInterval.nonempty`, `NumericalAnalysis.ComplexDiscInterval.exists_not_mem`, `NumericalAnalysis.ComplexDiscInterval.instNontrivial`, `NumericalAnalysis.ComplexDiscInterval.mem_of_le`, `NumericalAnalysis.ComplexDiscInterval.singleton`, `NumericalAnalysis.ComplexDiscInterval.ofRealInterval`, `NumericalAnalysis.ComplexDiscInterval.rePart`, `NumericalAnalysis.ComplexDiscInterval.imPart`, `NumericalAnalysis.ComplexDiscInterval.add`, `NumericalAnalysis.ComplexDiscInterval.neg`, `NumericalAnalysis.ComplexDiscInterval.sub`, `NumericalAnalysis.ComplexDiscInterval.conj`, `NumericalAnalysis.ComplexDiscInterval.mul`, `NumericalAnalysis.ComplexDiscInterval.toComplexRect`.
- `NumericalAnalysis.RatComplexRect`, `NumericalAnalysis.RatComplexRect.mem`, `NumericalAnalysis.RatComplexRect.nonempty`, `NumericalAnalysis.RatComplexRect.exists_not_mem`, `NumericalAnalysis.RatComplexRect.instNontrivial`, `NumericalAnalysis.RatComplexRect.mem_of_le`, `NumericalAnalysis.RatComplexRect.singleton`, `NumericalAnalysis.RatComplexRect.ofRatInterval`, `NumericalAnalysis.RatComplexRect.rePart`, `NumericalAnalysis.RatComplexRect.imPart`, `NumericalAnalysis.RatComplexRect.add`, `NumericalAnalysis.RatComplexRect.neg`, `NumericalAnalysis.RatComplexRect.sub`, `NumericalAnalysis.RatComplexRect.conj`, `NumericalAnalysis.RatComplexRect.mul`, `NumericalAnalysis.RatComplexRect.toComplexRectInterval`.

**Sources**: [Alefeld & Herzberger 1983](https://doi.org/10.1016/c2009-0-21898-8), *Introduction to Interval Computations*; [Mayer 2017](https://doi.org/10.1515/9783110499469), *Interval Analysis and Automatic Result Verification*; [Gargantini & Henrici 1971](https://doi.org/10.1007/bf01404681), *Circular arithmetic and the determination of polynomial zeros*; [Rump 1999](https://doi.org/10.1007/978-94-017-1247-7_7), *INTLAB — INTerval LABoratory*


### Nonnegative Width, Radius, Hausdorff Metric, and Centered-Form Bridges for Complex Rectangles

`PaperLib.NumericalAnalysis.IntervalArithmetic.ComplexRectEnclosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/ComplexRectEnclosure.lean) · 128 public theorems · 21 definitions · 1,256 lines

`NNReal`-valued (`ℝ≥0`) width, radius, magnitude, mignitude, Hausdorff metric, midpoint-radius equivalence, disc-conversion, and quadratic `O(w²)` centered-form polynomial enclosure bridges for `NumericalAnalysis.RealInterval`, `NumericalAnalysis.ComplexRectInterval`, and `NumericalAnalysis.ComplexDiscInterval`. All results are proved under standard Lean axioms.

**Main declarations**

- **Real-axis section**: `ofRealInterval_mem_iff_reMem_imZero`, `ofRealInterval_injective`, `ofRealInterval_mem_ofReal_iff`, `ofRealInterval_{singleton,add,neg,sub,conj,mul}`.
- **Real `ℝ≥0` invariants & Hausdorff metric**: `realNNWid`, `realNNRad`, `realNNMag`, `realNNMig`, `realNNHausdorff`, `exists_mem_abs_eq_realNNMig`, `realNNHausdorff_coe_eq_mid_rad`.
- **Complex `ℝ≥0` invariants, Hausdorff metric & disc bridge**: `complexRectMid`, `complexRectNNWid`, `complexRectNNRad`, `complexRectNNMag`, `complexRectNNMig`, `complexRectNNHausdorff`, `complexDiscNNRad`, `complexDiscNNMag`, `complexRect_width_subadditive_mulBound`, `complexRectNNMag_mul_le`, `complexRectNNMig_le_norm_and_norm_le_mag`, `complexDiscNNRad_toComplexDisc_le`, `complexDiscNNRad_mul_le`.
- **Midpoint-radius equivalence**: `complexRectMidpointRadiusNNRealEquiv` with membership, width, and operation-transport APIs.
- **Centered forms & `O(w²)` polynomial convergence**: `centeredDelta`, `centeredMul`, `evalComplexPoly`, `taylorLinearAndRem`, `complexRectLinearPoly`, `complexRectCenteredPoly`, `mem_complexRectCenteredPoly`, `complexRectCenteredPoly_wid_le`, `complexRectCenteredPoly_hausdorff_le`, `complexRectCenteredPoly_uniform_quad_bound`.

**Sources**: [Alefeld & Herzberger 1983](https://doi.org/10.1016/c2009-0-21898-8), *Introduction to Interval Computations*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*


### Krawczyk Perturbation Bounds, Convergence, Rational Bridge, and Centered Form

`PaperLib.NumericalAnalysis.IntervalArithmetic.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/Convergence.lean) · 14 public theorems · 3 definitions · 770 lines

This module establishes quantitative perturbation bounds, regular-zero convergence, rational-to-real certification, and centered-form polynomial interval evaluation for the interval Krawczyk operator developed in `IntervalArithmetic.Krawczyk`.

**Main definitions**

- `IntervalArithmetic.ratKrawczykBox`: rational interval Krawczyk box in `NonemptyInterval ℚ`.
- `IntervalArithmetic.ratKrawczykTest`: rational Krawczyk contraction predicate `boxMaxNorm K < r₂ * ρ`.
- `IntervalArithmetic.centeredPolyIntervalEval`: mean-value centered polynomial interval evaluation around `c` over a box `B`.

**Main results**

- `IntervalArithmetic.boxMaxNorm_krawczykBox_le`, `IntervalArithmetic.mvPolyIntervalEval_length_le_of_intervalNorm_le`, `IntervalArithmetic.krawczykOp_boxMaxNorm_le_of_bounds`, `IntervalArithmetic.krawczyk_poly_converges_of_isUnit`: deterministic perturbation bounds and convergence near every regular zero `zStar` of a multivariate polynomial system.
- `IntervalArithmetic.ratKrawczykBox_def`, `IntervalArithmetic.ratKrawczykTest_iff`, `IntervalArithmetic.castReal_centeredInterval`, `IntervalArithmetic.castReal_mvPolyIntervalEval`, `IntervalArithmetic.ratKrawczykTest_sound`: rational-to-real commutation and certification bridge.
- `IntervalArithmetic.centeredPolyIntervalEval_def`, `IntervalArithmetic.centeredPolyIntervalEval_C`, `IntervalArithmetic.castReal_centeredPolyIntervalEval`, `IntervalArithmetic.mvPoly_eval_mem_centeredPolyIntervalEval`, `IntervalArithmetic.intervalNorm_centeredPolyIntervalEval_le`: centered-form enclosure, rational lift, and norm bound.

**Sources**: [Neumaier 1990](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Krawczyk 1969](https://doi.org/10.1007/bf02234767), *Newton-Algorithmen zur Bestimmung von Nullstellen mit Fehlerschranken*; [Moore 1977](https://doi.org/10.1137/0714040), *A Test for Existence of Solutions to Nonlinear Systems*


### Outward Dyadic Endpoint Rounding and Nested Dyadic Interval Enclosures

`PaperLib.NumericalAnalysis.IntervalArithmetic.DyadicRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/DyadicRounding.lean) · 71 public theorems · 8 definitions · 685 lines

Flags: 1 formalization caveat

This module develops outward rounding of rational intervals onto the dyadic grid `2^{-k} ℤ`, canonical real dyadic brackets, and nested prefix interval enclosures for finite dyadic expansions in `(0, 1)`. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.dyadicFloorRat`, `PaperLib.dyadicCeilRat`, `PaperLib.dyadicOutwardRound`: directed dyadic endpoint rounding with containment, monotonicity, antitone precision nesting, exactness on dyadic grids, width inflation bounds `≤ 2 / 2^k` (and `≤ 1 / 2^k` at step `k + 1`), and strict inflation sharpness `PaperLib.exists_length_lt_dyadicOutwardRound`.
- `PaperLib.dyadicRealBracket`: canonical width-`2^{-k}` dyadic rational brackets enclosing any `x : ℝ` with antitone precision nesting.
- `PaperLib.dyadicPrefixSum`, `PaperLib.dyadicPrefixInterval`, `PaperLib.dyadicSeqPrefix`, `PaperLib.dyadicLeadInterval`: nested dyadic prefix and leading-exponent enclosures for dyadic rationals in `(0, 1)` with exact lower-endpoint stabilization past `dyadicLastIdx`.

**Literature-linked results**

- *theorem, related* — Soundness, antitone precision nesting, bounded width inflation ≤ 2 · 2^(-k), and prefix stabilization for dyadic interval enclosures. (7 declarations; Neumaier 1990; Hardy, Wright, Heath-Brown & Silverman 2008)

**Sources**: [Neumaier 1990](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Fuzzy Numbers, Horizontal Membership Functions, and the Granular Metric

`PaperLib.NumericalAnalysis.IntervalArithmetic.FuzzyNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/FuzzyNumber.lean) · 86 public theorems · 7 definitions · 761 lines

Canonical representation of fuzzy numbers `NumericalAnalysis.FuzzyNumber` via `α`-level cut endpoint functions `(lower, upper) : ℝ → ℝ` (clamped outside `[0, 1]`), horizontal membership functions (HMFs), finite summation, the granular metric `grDist`, the granular partial order, and strict positivity, proved under standard Lean axioms.

**Main declarations**

- `NumericalAnalysis.FuzzyNumber`, `NumericalAnalysis.FuzzyNumber.ext_Icc`, `NumericalAnalysis.FuzzyNumber.levelSet`, `NumericalAnalysis.FuzzyNumber.mem_levelSet_iff`, `NumericalAnalysis.FuzzyNumber.ofReal`, `NumericalAnalysis.FuzzyNumber.triangular`.
- `NumericalAnalysis.FuzzyNumber.lower_sum`, `NumericalAnalysis.FuzzyNumber.upper_sum`, `NumericalAnalysis.FuzzyNumber.hmf`, `NumericalAnalysis.FuzzyNumber.hmf_sum`, `NumericalAnalysis.FuzzyNumber.sInf_hmf_eq_lower`, `NumericalAnalysis.FuzzyNumber.sSup_hmf_eq_upper`, `NumericalAnalysis.FuzzyNumber.ext_hmf`, `NumericalAnalysis.FuzzyNumber.not_exists_fuzzyNumber_hmf_sq`.
- `NumericalAnalysis.FuzzyNumber.grDist`, `NumericalAnalysis.FuzzyNumber.grDist_eq_sSup_max`, `NumericalAnalysis.FuzzyNumber.instMetricSpace`, `NumericalAnalysis.FuzzyNumber.grDist_ofReal`, `NumericalAnalysis.FuzzyNumber.grDist_add_add_left`, `NumericalAnalysis.FuzzyNumber.grDist_smul_of_nonneg`, `NumericalAnalysis.FuzzyNumber.decoupledRDM_self_pos`.
- `NumericalAnalysis.FuzzyNumber.le_iff_hmf`, `NumericalAnalysis.FuzzyNumber.le_iff_lower_upper`, `NumericalAnalysis.FuzzyNumber.lt_iff_hmf`, `NumericalAnalysis.FuzzyNumber.IsPositive`, `NumericalAnalysis.FuzzyNumber.IsPositive.hmf_pos`, `NumericalAnalysis.FuzzyNumber.isPositive_ofReal_iff`, `NumericalAnalysis.FuzzyNumber.isPositive_triangular_iff`.

**Sources**: [Lakshmikantham & Mohapatra 2004](https://doi.org/10.1201/9780203011386), *Theory of Fuzzy Differential Equations and Inclusions*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Piegat & Landowski 2015](https://doi.org/10.1007/s40815-015-0013-8), *Horizontal Membership Function and Examples of its Applications*; [Mazandarani, Pariz & Kamyad 2018](https://doi.org/10.1109/tfuzz.2017.2659731), *Granular Differentiability of Fuzzy-Number-Valued Functions*


### Generalized Hukuhara Interval Calculus

`PaperLib.NumericalAnalysis.IntervalArithmetic.GeneralizedHukuhara` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/GeneralizedHukuhara.lean) · 131 public theorems · 24 definitions · 1,468 lines

Generalized Hukuhara ($gH$) difference, $LU$-orders, interval and vector norms, interval inner products, $gH$-continuity, $gH$-Lipschitz continuity, $gH$-differentiability on normed spaces and `EuclideanSpace ℝ (Fin n)`, and extended interval functions (`E → WithTop RealInterval`), including convexity, lower semicontinuity, interior local $gH$-Lipschitz regularity, and existence of finite forward directional $gH$-derivatives in the interior of the effective domain.

**Main declarations**

- `NumericalAnalysis.RealInterval.gHSub`, `NumericalAnalysis.RealInterval.leLU`, `NumericalAnalysis.RealInterval.ltLU`, `NumericalAnalysis.RealInterval.strictLtLU`, `NumericalAnalysis.RealInterval.ivfNorm`, `NumericalAnalysis.RealInterval.add_gHSub_add_eq`, `NumericalAnalysis.RealInterval.exists_add_gHSub_add_ne`.
- `NumericalAnalysis.ivfVecNorm`, `NumericalAnalysis.ivfDot`, `NumericalAnalysis.ivfDot_lo_eq`, `NumericalAnalysis.ivfDot_hi_eq`, `NumericalAnalysis.abs_ivfDot_hi_sub_le`.
- `NumericalAnalysis.GHContinuousAt`, `NumericalAnalysis.GHLipschitzOn`, `NumericalAnalysis.HasGHDerivAt`, `NumericalAnalysis.HasGHDirDerivAt`, `NumericalAnalysis.HasGHGradAt`, `NumericalAnalysis.IsGHLinear`, `NumericalAnalysis.HasGHDiffAt`, `NumericalAnalysis.HasGHDiffAt.eq_ivfDot`.
- `NumericalAnalysis.extLo`, `NumericalAnalysis.extHi`, `NumericalAnalysis.extAdd`, `NumericalAnalysis.extLeLU`, `NumericalAnalysis.extLtLU`, `NumericalAnalysis.extDom`, `NumericalAnalysis.extVal`, `NumericalAnalysis.IsProperExtIVF`, `NumericalAnalysis.IsConvexExtIVF`, `NumericalAnalysis.IsGHLowerSemicontinuousAt`, `NumericalAnalysis.convex_extIVF_locally_gHLipschitzOn_interior`, `NumericalAnalysis.convex_extIVF_exists_ghDirDeriv_le`, `NumericalAnalysis.not_exists_ghDirDeriv_at_boundary_sqrt`.

**Sources**: [Lakshmikantham & Mohapatra 2004](https://doi.org/10.1201/9780203011386), *Theory of Fuzzy Differential Equations and Inclusions*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Stefanini 2010](https://doi.org/10.1016/j.fss.2009.06.009), *A generalization of Hukuhara difference and division for interval and fuzzy arithmetic*; [Stefanini & Bede 2009](https://doi.org/10.1016/j.na.2008.12.005), *Generalized Hukuhara differentiability of interval-valued functions and interval differential equations*


### Granular Continuity, Differentiability, and Integration of Fuzzy Functions

`PaperLib.NumericalAnalysis.IntervalArithmetic.GranularCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/GranularCalculus.lean) · 35 public theorems · 6 definitions · 722 lines

Flags: 1 formalization caveat

Granular calculus for fuzzy-number-valued functions `g : ℝ → NumericalAnalysis.FuzzyNumber` with respect to the granular metric `grDist` and horizontal membership functions (HMFs): granular continuity `GrContinuousOn` and algebraic closure laws, the granular modulus of continuity `grModulus`, granular differentiability `HasGrDerivAt` and `HasGrDerivWithinAt` together with the level-cut nestedness counterexample, and granular interval integration `grIntegral` with HMF commutation and metric bounds, proved under standard Lean axioms.

**Main declarations**

- `NumericalAnalysis.GrContinuousOn`, `NumericalAnalysis.grContinuousOn_def`, `NumericalAnalysis.grContinuousOn_iff`, `NumericalAnalysis.continuousOn_hmf_of_grContinuousOn`, `NumericalAnalysis.grContinuousOn_const`, `NumericalAnalysis.grContinuousOn_ofReal`, `NumericalAnalysis.GrContinuousOn.add`, `NumericalAnalysis.GrContinuousOn.smul_nonneg`, `NumericalAnalysis.GrContinuousOn.finset_sum`.
- `NumericalAnalysis.grModulus`, `NumericalAnalysis.grModulus_def`, `NumericalAnalysis.grModulus_nonneg`, `NumericalAnalysis.grDist_le_grModulus`, `NumericalAnalysis.tendsto_grModulus_zero_of_grContinuousOn`.
- `NumericalAnalysis.HasGrDerivAt`, `NumericalAnalysis.HasGrDerivWithinAt`, `NumericalAnalysis.hasGrDerivAt_iff`, `NumericalAnalysis.hasDerivAt_hmf_of_hasGrDerivAt`, `NumericalAnalysis.hasGrDerivAt_of_uniform_hmf_deriv`, `NumericalAnalysis.hasDerivWithinAt_counterexample_hmf`, `NumericalAnalysis.not_exists_fuzzyNumber_deriv_counterexample`, `NumericalAnalysis.not_exists_fuzzyNumber_derivAt_counterexample`.
- `NumericalAnalysis.GrIntegrableOn`, `NumericalAnalysis.GrContinuousOn.grIntegrableOn`, `NumericalAnalysis.grIntegral`, `NumericalAnalysis.grIntegral_hmf`, `NumericalAnalysis.grIntegral_ofReal`, `NumericalAnalysis.grIntegral_add`, `NumericalAnalysis.grIntegral_smul_nonneg`, `NumericalAnalysis.grDist_grIntegral_le`, `NumericalAnalysis.grDist_grIntegral_le_integral`, `NumericalAnalysis.grDist_grIntegral_weighted_le`.

**Sources**: [Lakshmikantham & Mohapatra 2004](https://doi.org/10.1201/9780203011386), *Theory of Fuzzy Differential Equations and Inclusions*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Mazandarani, Pariz & Kamyad 2018](https://doi.org/10.1109/tfuzz.2017.2659731), *Granular Differentiability of Fuzzy-Number-Valued Functions*; [Kaleva 1987](https://doi.org/10.1016/0165-0114(87)90029-7), *Fuzzy differential equations*


### Horner Polynomial Evaluation and Interval Horner Enclosures

`PaperLib.NumericalAnalysis.IntervalArithmetic.Horner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/Horner.lean) · 87 public theorems · 24 definitions · 1,003 lines

Generic tail-recursive Horner polynomial evaluation, algebraic exactness over arbitrary commutative semirings, inclusion soundness for interval arithmetic carriers, linear arithmetic operation complexity, concrete interval Horner evaluators (`RealInterval`, `RatInterval`, `ComplexRectInterval`, `ComplexDiscInterval`, `RatComplexRect`, and computable fixed-point `ScaledComplexRect`), and midpoint-radius growth bounds on `ComplexDiscInterval` including zero degree amplification on the unit circle.

**Main declarations**

- `NumericalAnalysis.hornerAux`, `NumericalAnalysis.hornerEval`, `NumericalAnalysis.hornerAux_zero`, `NumericalAnalysis.hornerAux_succ`, `NumericalAnalysis.hornerEval_def`, `NumericalAnalysis.hornerEval_zero`.
- `NumericalAnalysis.hornerAux_eq_sum`, `NumericalAnalysis.hornerEval_eq_sum`, `NumericalAnalysis.hornerEval_eq_poly_eval`, `NumericalAnalysis.hornerAux_mem_of_sound`, `NumericalAnalysis.hornerEval_mem_of_sound`.
- `NumericalAnalysis.hornerAuxOpCount`, `NumericalAnalysis.hornerOpCount`, `NumericalAnalysis.hornerOpCount_def`, `NumericalAnalysis.hornerOpCount_eq`, `NumericalAnalysis.hornerOpCount_isBigO`.
- `NumericalAnalysis.ScaledComplexRect`, `NumericalAnalysis.ScaledComplexRect.mem`, `NumericalAnalysis.ScaledComplexRect.instNontrivial`, `NumericalAnalysis.ScaledComplexRect.exists_not_mem`, `NumericalAnalysis.ScaledComplexRect.mem_of_le`, `NumericalAnalysis.ScaledComplexRect.ofRealScaled`, `NumericalAnalysis.ScaledComplexRect.ofScaledInterval` (compat alias), `NumericalAnalysis.ScaledComplexRect.ofInt`, `NumericalAnalysis.ScaledComplexRect.ofRat`, `NumericalAnalysis.ScaledComplexRect.rePart`, `NumericalAnalysis.ScaledComplexRect.imPart`, `NumericalAnalysis.ScaledComplexRect.add`, `NumericalAnalysis.ScaledComplexRect.neg`, `NumericalAnalysis.ScaledComplexRect.sub`, `NumericalAnalysis.ScaledComplexRect.conj`, `NumericalAnalysis.ScaledComplexRect.mul`, `NumericalAnalysis.ScaledComplexRect.horner`, `NumericalAnalysis.ScaledComplexRect.mem_add`, `NumericalAnalysis.ScaledComplexRect.mem_mul`, `NumericalAnalysis.ScaledComplexRect.mem_horner`, `NumericalAnalysis.ScaledComplexRect.mem_rePart`, `NumericalAnalysis.ScaledComplexRect.toComplexRectAtScale`, `NumericalAnalysis.ScaledComplexRect.mem_toComplexRectAtScale`, `NumericalAnalysis.ScaledComplexRect.toComplexRectAtScale_ofRealScaled`, `NumericalAnalysis.ScaledComplexRect.ofRealScaled_unordered_not_mem`.
- `NumericalAnalysis.RatInterval.horner`, `NumericalAnalysis.RatInterval.mem_horner`, `NumericalAnalysis.RatComplexRect.horner`, `NumericalAnalysis.RatComplexRect.mem_horner`, `NumericalAnalysis.RealInterval.horner`, `NumericalAnalysis.RealInterval.mem_horner`, `NumericalAnalysis.ComplexRectInterval.horner`, `NumericalAnalysis.ComplexRectInterval.mem_horner`, `NumericalAnalysis.ComplexDiscInterval.horner`, `NumericalAnalysis.ComplexDiscInterval.mem_horner`.
- `NumericalAnalysis.ComplexDiscInterval.hornerAux_rad_of_rad_zero`, `NumericalAnalysis.ComplexDiscInterval.horner_rad_of_rad_zero`, `NumericalAnalysis.ComplexDiscInterval.norm_hornerAux_mid_le`, `NumericalAnalysis.ComplexDiscInterval.hornerAux_rad_le`, `NumericalAnalysis.ComplexDiscInterval.horner_rad_le_sum`, `NumericalAnalysis.ComplexDiscInterval.horner_rad_le`, `NumericalAnalysis.ComplexDiscInterval.horner_rad_le_of_rad_zero`, `NumericalAnalysis.ComplexDiscInterval.horner_unit_circle_witness`.

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Rump 2010](https://doi.org/10.1017/s096249291000005x), *Verification methods: Rigorous results using floating-point arithmetic*; [Gargantini & Henrici 1971](https://doi.org/10.1007/bf01404681), *Circular arithmetic and the determination of polynomial zeros*


### Axis-Aligned Interval Boxes, Signed Affine Bounds, and Branch-and-Bound Covers

`PaperLib.NumericalAnalysis.IntervalArithmetic.IntervalBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/IntervalBox.lean) · 82 public theorems · 23 definitions · 672 lines

Reusable mathematical foundations under standard Lean axioms for signed linear bound propagation, axis-aligned closed boxes in `Fin d → ℝ`, closed-form affine extrema, coordinate bisection, and finite branch-and-bound box covers:

1. **Positive/negative scalar, vector, and matrix decompositions**: `NumericalAnalysis.posPart`, `NumericalAnalysis.negPart`, `NumericalAnalysis.vecPos`, `NumericalAnalysis.vecNeg`, `NumericalAnalysis.matPos`, and `NumericalAnalysis.matNeg`, with signed interval-product bounds (`mul_le_of_mem_Icc`, `mulVec_le_of_bounds`, `affine_mulVec_bounds`).
2. **Axis-aligned `IntervalBox (d : ℕ)`, closed-form affine extrema, and branch-and-bound covers**: `NumericalAnalysis.IntervalBox`, bridges to `NumericalAnalysis.RealInterval`, midpoint/radius APIs, exact affine maximization/minimization (`affineBoxMax`, `affineBoxMin`) with attainment witnesses (`maxWitness`, `minWitness`, `isGreatest_affineBoxMax`, `isLeast_affineBoxMin`), all-coordinate bisection (`splitAll`, `mem_iff_exists_splitAll`, `rad_splitAll`), and finite box-cover bound soundness (`BoxCover`, `cover_bounds_sound`).
3. **Non-vacuity and sharpness witness**: `NumericalAnalysis.exists_affineBox_strict_witness`.

**Main declarations**

- Positive/negative decomposition: `NumericalAnalysis.posPart`, `NumericalAnalysis.negPart`, `NumericalAnalysis.posPart_add_negPart`, `NumericalAnalysis.mul_le_of_mem_Icc`, `NumericalAnalysis.le_mul_of_mem_Icc`, `NumericalAnalysis.vecPos`, `NumericalAnalysis.vecNeg`, `NumericalAnalysis.matPos`, `NumericalAnalysis.matNeg`, `NumericalAnalysis.mulVec_le_of_bounds`, `NumericalAnalysis.le_mulVec_of_bounds`, `NumericalAnalysis.affine_mulVec_bounds`.
- `IntervalBox` and covers: `NumericalAnalysis.IntervalBox`, `NumericalAnalysis.IntervalBox.mem`, `NumericalAnalysis.IntervalBox.toInterval`, `NumericalAnalysis.IntervalBox.mid`, `NumericalAnalysis.IntervalBox.rad`, `NumericalAnalysis.IntervalBox.mem_set_eq_pi`, `NumericalAnalysis.IntervalBox.affineBoxMax`, `NumericalAnalysis.IntervalBox.affineBoxMin`, `NumericalAnalysis.IntervalBox.maxWitness`, `NumericalAnalysis.IntervalBox.minWitness`, `NumericalAnalysis.IntervalBox.isGreatest_affineBoxMax`, `NumericalAnalysis.IntervalBox.isLeast_affineBoxMin`, `NumericalAnalysis.IntervalBox.splitAll`, `NumericalAnalysis.IntervalBox.splitAll_sub`, `NumericalAnalysis.IntervalBox.mem_iff_exists_splitAll`, `NumericalAnalysis.IntervalBox.rad_splitAll`, `NumericalAnalysis.BoxCover`, `NumericalAnalysis.cover_bounds_sound`, `NumericalAnalysis.exists_affineBox_strict_witness`.

**Sources**: [Kearfott 1996](https://doi.org/10.1007/978-1-4757-2495-0), *Rigorous Global Search: Continuous Problems*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Hansen & Walster 2003](https://doi.org/10.1201/9780203026922), *Global Optimization Using Interval Analysis*


### Multivariate Real Interval Enclosures and Matrix Infinity Norms

`PaperLib.NumericalAnalysis.IntervalArithmetic.IntervalEnclosure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/IntervalEnclosure/Basic.lean) · 212 public theorems · 32 definitions · 1,336 lines

Flags: 1 formalization caveat

This module provides foundational infrastructure for real interval arithmetic, multivariate interval boxes, interval matrices, and the exact interval matrix infinity norm needed for certified multivariate root-finding methods such as Krawczyk's method.

**Main definitions**

- `PaperLib.IntervalEnclosure.RealInterval`, `PaperLib.IntervalEnclosure.RealInterval.mem`, `PaperLib.IntervalEnclosure.RealInterval.toSet`, `PaperLib.IntervalEnclosure.RealInterval.Subset`, `PaperLib.IntervalEnclosure.RealInterval.singleton`, `PaperLib.IntervalEnclosure.RealInterval.add`, `PaperLib.IntervalEnclosure.RealInterval.neg`, `PaperLib.IntervalEnclosure.RealInterval.sub`, `PaperLib.IntervalEnclosure.RealInterval.smul`, `PaperLib.IntervalEnclosure.RealInterval.mul`, `PaperLib.IntervalEnclosure.RealInterval.width`, `PaperLib.IntervalEnclosure.RealInterval.midpoint`, `PaperLib.IntervalEnclosure.RealInterval.absMax`, `PaperLib.IntervalEnclosure.RealInterval.instAddCommMonoid`.
- `PaperLib.IntervalEnclosure.IntervalBox`, `PaperLib.IntervalEnclosure.IntervalBox.mem`, `PaperLib.IntervalEnclosure.IntervalBox.toSet`, `PaperLib.IntervalEnclosure.IntervalBox.Subset`, `PaperLib.IntervalEnclosure.IntervalBox.point`, `PaperLib.IntervalEnclosure.IntervalBox.add`, `PaperLib.IntervalEnclosure.IntervalBox.neg`, `PaperLib.IntervalEnclosure.IntervalBox.sub`, `PaperLib.IntervalEnclosure.IntervalBox.midpoint`, `PaperLib.IntervalEnclosure.IntervalBox.matMulBox`, `PaperLib.IntervalEnclosure.IntervalBox.instAddCommMonoid`.
- `PaperLib.IntervalEnclosure.IntervalMatrix`, `PaperLib.IntervalEnclosure.IntervalMatrix.mem`, `PaperLib.IntervalEnclosure.IntervalMatrix.toSet`, `PaperLib.IntervalEnclosure.IntervalMatrix.mulVecBox`, `PaperLib.IntervalEnclosure.IntervalMatrix.leftMul`, `PaperLib.IntervalEnclosure.IntervalMatrix.idSubLeftMul`, `PaperLib.IntervalEnclosure.IntervalMatrix.infNorm`.

**Main results**

- `PaperLib.IntervalEnclosure.IntervalBox.isCompact_toSet`, `PaperLib.IntervalEnclosure.IntervalBox.convex_toSet`, `PaperLib.IntervalEnclosure.IntervalBox.isClosed_toSet`, `PaperLib.IntervalEnclosure.IntervalBox.nonempty_toSet`, `PaperLib.IntervalEnclosure.IntervalBox.subset_iff_toSet_subset`, `PaperLib.IntervalEnclosure.IntervalBox.mem_matMulBox`.
- `PaperLib.IntervalEnclosure.IntervalMatrix.nonempty_toSet`, `PaperLib.IntervalEnclosure.IntervalMatrix.rowMix`, `PaperLib.IntervalEnclosure.IntervalMatrix.infNorm_nonneg`, `PaperLib.IntervalEnclosure.IntervalMatrix.norm_mulVec_le_infNorm`, `PaperLib.IntervalEnclosure.IntervalMatrix.exists_mem_norm_mulVec_eq_infNorm`, `PaperLib.IntervalEnclosure.IntervalMatrix.isGreatest_infNorm`, `PaperLib.IntervalEnclosure.IntervalMatrix.sSup_norm_div_eq_infNorm`.

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Tucker 2011](https://doi.org/10.1515/9781400838974), *Validated Numerics: A Short Introduction to Rigorous Computations*; [Neumaier 1990](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*


### Interval Enclosures and the Krawczyk Existence and Uniqueness Theorem

`PaperLib.NumericalAnalysis.IntervalArithmetic.IntervalEnclosure.Krawczyk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/IntervalEnclosure/Krawczyk.lean) · 43 public theorems · 9 definitions · 1,123 lines

This module builds certified root-finding theory on top of `PaperLib.NumericalAnalysis.IntervalArithmetic.IntervalEnclosure.Basic`:

1. **Map and Jacobian interval enclosures**: `IsIntervalEnclosure`, `jacobianMatrix`, `IsJacobianEnclosureOn`, and `IsJacobianEnclosure`.
2. **The Krawczyk operator (`krawczyk`)**: `K_{x₀, Y}(I) = [x₀] - Y ⬝ BoxF([x₀]) + (1 - Y * BoxJ(I)) * (I - [x₀])`, with coordinatewise evaluation (`krawczyk_coord`), containment characterization (`krawczyk_subset_iff`), and enclosure soundness (`mem_krawczyk`).
3. **Krawczyk existence and uniqueness theorems**:
- `exists_root_of_krawczyk_subset_of_mem` / `exists_root_of_krawczyk_subset`: existence of a root `xStar ∈ I.toSet` when `krawczyk BoxF BoxJ x₀ Y I ⊆ I` and `Y.det ≠ 0`, proved via coordinatewise mean value theorem, `IntervalMatrix.rowMix`, and Brouwer's fixed-point theorem (`TauCeti.brouwerFixedPoint_compactConvex_continuousOn`).
- `subsingleton_root_of_idSubLeftMul_eig` and `subsingleton_root_of_idSubLeftMul_infNorm_lt_one`: root uniqueness in `I.toSet` when no matrix in `1 - Y * BoxJ(I)` has `1` as an eigenvalue, and in particular when `(IntervalMatrix.idSubLeftMul Y (BoxJ I)).infNorm < 1`.
- `existsUnique_root_of_krawczyk`: combined existence and uniqueness (`∃! xStar, ...`).
4. **EuclideanSpace bridge**: `euclideanToFun`, `euclideanJacobianMatrix`, `exists_root_of_krawczyk_euclidean`, `subsingleton_root_of_krawczyk_euclidean`, and `existsUnique_root_of_krawczyk_euclidean`, lifting Krawczyk certification directly to maps on `EuclideanSpace ℝ (Fin n)`.

**Main definitions**

- `PaperLib.IntervalEnclosure.IsIntervalEnclosure`, `PaperLib.IntervalEnclosure.jacobianMatrix`, `PaperLib.IntervalEnclosure.IsJacobianEnclosureOn`, `PaperLib.IntervalEnclosure.IsJacobianEnclosure`.
- `PaperLib.IntervalEnclosure.krawczyk`, `PaperLib.IntervalEnclosure.euclideanToFun`, `PaperLib.IntervalEnclosure.euclideanJacobianMatrix`.

**Main results**

- `PaperLib.IntervalEnclosure.krawczyk_coord`, `PaperLib.IntervalEnclosure.krawczyk_subset_iff`, `PaperLib.IntervalEnclosure.mem_krawczyk`.
- `PaperLib.IntervalEnclosure.exists_root_of_krawczyk_subset_of_mem`, `PaperLib.IntervalEnclosure.exists_root_of_krawczyk_subset`, `PaperLib.IntervalEnclosure.mem_krawczyk_of_root_of_mem`, `PaperLib.IntervalEnclosure.mem_krawczyk_of_root`, `PaperLib.IntervalEnclosure.exists_root_mem_krawczyk_of_subset_of_mem`, `PaperLib.IntervalEnclosure.exists_root_mem_krawczyk_of_subset`, `PaperLib.IntervalEnclosure.subsingleton_root_of_idSubLeftMul_eig`, `PaperLib.IntervalEnclosure.subsingleton_root_of_idSubLeftMul_infNorm_lt_one`, `PaperLib.IntervalEnclosure.existsUnique_root_of_krawczyk_of_mem`, `PaperLib.IntervalEnclosure.existsUnique_root_of_krawczyk`.
- `PaperLib.IntervalEnclosure.exists_root_of_krawczyk_euclidean`, `PaperLib.IntervalEnclosure.mem_krawczyk_euclidean_of_root`, `PaperLib.IntervalEnclosure.exists_root_mem_krawczyk_euclidean_of_subset`, `PaperLib.IntervalEnclosure.subsingleton_root_of_krawczyk_euclidean`, `PaperLib.IntervalEnclosure.existsUnique_root_of_krawczyk_euclidean`.

**Sources**: [Neumaier 1990](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Tucker 2011](https://doi.org/10.1515/9781400838974), *Validated Numerics: A Short Introduction to Rigorous Computations*; [Krawczyk 1969](https://doi.org/10.1007/bf02234767), *Newton-Algorithmen zur Bestimmung von Nullstellen mit Fehlerschranken*; [Moore 1977](https://doi.org/10.1137/0714040), *A Test for Existence of Solutions to Nonlinear Systems*


### Real Interval Matrices and Modified Midpoint–Radius Splittings

`PaperLib.NumericalAnalysis.IntervalArithmetic.IntervalMatrix.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/IntervalMatrix/Basic.lean) · 87 public theorems · 12 definitions · 629 lines

Entrywise real closed interval matrices `IntervalMatrix m n` with lower bound matrix `lo`, upper bound matrix `hi`, and entrywise invariant `∀ i j, lo i j ≤ hi i j`, together with elementwise membership, midpoint–radius–width representations, the Deif–Rohn modified midpoint–radius splitting `modMid` and `modRad`, and symmetric interval matrices `IsSymmetric`.

**Main declarations**

- `NumericalAnalysis.IntervalMatrix`, `NumericalAnalysis.IntervalMatrix.entry`, `NumericalAnalysis.IntervalMatrix.ofEntry`, `NumericalAnalysis.IntervalMatrix.singleton`, `NumericalAnalysis.IntervalMatrix.mem`, `NumericalAnalysis.IntervalMatrix.mem_lo`, `NumericalAnalysis.IntervalMatrix.mem_hi`, `NumericalAnalysis.IntervalMatrix.nonempty`, `NumericalAnalysis.IntervalMatrix.exists_not_mem`, `NumericalAnalysis.IntervalMatrix.instNontrivial`, `NumericalAnalysis.IntervalMatrix.mem_of_le`, `NumericalAnalysis.IntervalMatrix.abs_le_max_abs_of_mem`.
- `NumericalAnalysis.IntervalMatrix.mid`, `NumericalAnalysis.IntervalMatrix.rad`, `NumericalAnalysis.IntervalMatrix.wid`, `NumericalAnalysis.IntervalMatrix.mem_mid`, `NumericalAnalysis.IntervalMatrix.abs_sub_mid_le_rad`, `NumericalAnalysis.IntervalMatrix.mem_iff_abs_sub_mid_le_rad`, `NumericalAnalysis.IntervalMatrix.ofMidRad`.
- `NumericalAnalysis.IntervalMatrix.modMid`, `NumericalAnalysis.IntervalMatrix.modRad`, `NumericalAnalysis.IntervalMatrix.modMid_add_diagonal_rad`, `NumericalAnalysis.IntervalMatrix.modRad_add_diagonal_rad`, `NumericalAnalysis.IntervalMatrix.modRad_add_map_abs_diagonal_rad`.
- `NumericalAnalysis.IntervalMatrix.IsSymmetric`, and symmetry / Hermiticity inheritance for `lo`, `hi`, `mid`, `rad`, `wid`, `modMid`, `modRad`, and `hi - lo`.

**Sources**: [Neumaier 1990](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Mayer 2017](https://doi.org/10.1515/9783110499469), *Interval Analysis and Automatic Result Verification*; [Rohn 1994](https://doi.org/10.1137/s0895479891219216), *Positive Definiteness and Stability of Interval Matrices*


### Spectral Eigenvalue Lower Bounds for Symmetric Interval Matrices

`PaperLib.NumericalAnalysis.IntervalArithmetic.IntervalMatrix.EigenvalueBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/IntervalMatrix/EigenvalueBounds.lean) · 31 public theorems · 2 definitions · 775 lines

Certified lower bounds on the real eigenvalues and minimum Hermitian eigenvalue `hS.minEigenvalue` for matrices `S ∈ A` in a real interval matrix `A : NumericalAnalysis.IntervalMatrix n n`. This module develops entrywise monotonicity of the real spectral radius, symmetric Euclidean operator norm bounds, the interval Gershgorin lower bound (GGN), the Deif–Rohn modified-midpoint bound (EM) and its standard shift specializations, the Mori–Kokame lower bound (MK), positive (semi)definiteness certificates, and diagonal sharpness and strict `2 × 2` separation witnesses. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `NumericalAnalysis.IntervalMatrix.gershgorinRowLower`: the `i`-th interval Gershgorin row lower bound `A.lo i i - ∑ j ∈ Finset.univ.erase i, max |A.lo i j| |A.hi i j|`.
- `NumericalAnalysis.IntervalMatrix.gershgorinLowerBound`: the global interval Gershgorin lower bound `min_{i : n} A.gershgorinRowLower i` on a nonempty finite index type.

**Main results**

- `Matrix.realSpectralRadius_eq_perronRoot`, `Matrix.realSpectralRadius_le_of_abs_le`, `Matrix.IsHermitian.l2_opNorm_le_realSpectralRadius`, `Matrix.IsHermitian.neg_realSpectralRadius_le_minEigenvalue`, `Matrix.IsHermitian.minEigenvalue_diagonal`: spectral radius monotonicity and symmetric bounds.
- `NumericalAnalysis.IntervalMatrix.exists_gershgorinRowLower_le_of_mulVec_eq_smul`, `NumericalAnalysis.IntervalMatrix.gershgorinLowerBound_le_of_mulVec_eq_smul`, `NumericalAnalysis.IntervalMatrix.gershgorinLowerBound_le_minEigenvalue`, `NumericalAnalysis.IntervalMatrix.posDef_of_gershgorinLowerBound_pos`, `NumericalAnalysis.IntervalMatrix.posSemidef_of_gershgorinLowerBound_nonneg`: interval Gershgorin lower bound (GGN) and definiteness certificates.
- `NumericalAnalysis.IntervalMatrix.minEigenvalue_ge_deifRohn`, `NumericalAnalysis.IntervalMatrix.minEigenvalue_ge_deifRohn_rad`, `NumericalAnalysis.IntervalMatrix.minEigenvalue_ge_deifRohn_diag`, `NumericalAnalysis.IntervalMatrix.minEigenvalue_ge_deifRohn_zero`, `NumericalAnalysis.IntervalMatrix.posDef_of_deifRohn_pos`, `NumericalAnalysis.IntervalMatrix.posSemidef_of_deifRohn_nonneg`, `NumericalAnalysis.IntervalMatrix.posDef_of_deifRohn_diag_pos`, `NumericalAnalysis.IntervalMatrix.posSemidef_of_deifRohn_diag_nonneg`: Deif–Rohn modified-midpoint lower bound (EM) and definiteness certificates.
- `NumericalAnalysis.IntervalMatrix.minEigenvalue_ge_moriKokame_of_isHermitian_lo`, `NumericalAnalysis.IntervalMatrix.minEigenvalue_ge_moriKokame`, `NumericalAnalysis.IntervalMatrix.posDef_of_moriKokame_pos`, `NumericalAnalysis.IntervalMatrix.posSemidef_of_moriKokame_nonneg`: Mori–Kokame lower bound (MK) and definiteness certificates.
- `NumericalAnalysis.IntervalMatrix.gershgorinLowerBound_diagonal_eq`, `NumericalAnalysis.IntervalMatrix.deifRohn_zero_diagonal_eq`, `NumericalAnalysis.IntervalMatrix.intervalMatrix_bounds_separation_witness_fin_two`, `NumericalAnalysis.IntervalMatrix.intervalMatrix_diagonal_sharpness_witness_fin_two`: general diagonal sharpness and concrete `Fin 2` separation and sharpness witnesses.

**Sources**: [Neumaier 1990](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Mayer 2017](https://doi.org/10.1515/9783110499469), *Interval Analysis and Automatic Result Verification*; [Hladík, Daney & Tsigaridas 2010](https://doi.org/10.1137/090753991), *Bounds on Real Eigenvalues and Singular Values of Interval Matrices*; [Deif 1991](https://doi.org/10.1002/zamm.19910710117), *The Interval Eigenvalue Problem*; [Rohn 1994](https://doi.org/10.1137/s0895479891219216), *Positive Definiteness and Stability of Interval Matrices*


### Interval Gauss-Seidel Method and Interval M-Matrices

`PaperLib.NumericalAnalysis.IntervalArithmetic.IntervalMatrix.GaussSeidel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/IntervalMatrix/GaussSeidel.lean) · 83 public theorems · 19 definitions · 1,424 lines

Linear interval systems `A x = b` over `NumericalAnalysis.IntervalMatrix`, rectangular solution enclosures and exact hulls, the totalized interval Gauss-Seidel operator (`gaussSeidelRawUpdate`, `gaussSeidelCoordUpdate`, `gaussSeidelSweep`, `gaussSeidelIter`), spectral characterizations of weak and nonsingular interval M-matrices, exact hull attainment for nonsingular interval M-matrix systems `(I - [N_lo, N_hi]) x = b` with `0 ≤ N_lo`, `ρ(N_hi) < 1`, and `0 ≤ b_lo`, monotone convergence of the interval Gauss-Seidel iterates to the exact solution hull, and non-vacuity and separation witnesses on `Fin 2`. All results are proved under standard Lean axioms.

**Main declarations**

- `NumericalAnalysis.IntervalMatrix.vecMem`, `NumericalAnalysis.IntervalMatrix.loVec`, `NumericalAnalysis.IntervalMatrix.hiVec`, `NumericalAnalysis.IntervalMatrix.Subbox`, `NumericalAnalysis.IntervalMatrix.linearSolutionSet`, `NumericalAnalysis.IntervalMatrix.IsSolutionEnclosure`, `NumericalAnalysis.IntervalMatrix.IsSolutionHull`.
- `NumericalAnalysis.IntervalMatrix.intervalSum`, `NumericalAnalysis.IntervalMatrix.invOfPosLo`, `NumericalAnalysis.IntervalMatrix.divOfPosLo`, `NumericalAnalysis.IntervalMatrix.clampInterval`, `NumericalAnalysis.IntervalMatrix.gaussSeidelRawUpdate`, `NumericalAnalysis.IntervalMatrix.gaussSeidelCoordUpdate`, `NumericalAnalysis.IntervalMatrix.gaussSeidelSweep`, `NumericalAnalysis.IntervalMatrix.gaussSeidelIter`.
- `NumericalAnalysis.IntervalMatrix.perronRoot_smul_of_nonneg`, `NumericalAnalysis.IntervalMatrix.perronRoot_mono_of_nonneg`, `NumericalAnalysis.IntervalMatrix.diag_le_perronRoot_of_nonneg`, `NumericalAnalysis.IntervalMatrix.isNonsingularMMatrix_one_sub_iff_perronRoot_lt_one`, `NumericalAnalysis.IntervalMatrix.isMMatrix_one_sub_iff_perronRoot_le_one`, `NumericalAnalysis.IntervalMatrix.inv_one_sub_mono_of_perronRoot_lt_one`, `NumericalAnalysis.IntervalMatrix.IsIntervalMMatrix`, `NumericalAnalysis.IntervalMatrix.IsWeakIntervalMMatrix`, `NumericalAnalysis.IntervalMatrix.oneSub`, `NumericalAnalysis.IntervalMatrix.isWeakIntervalMMatrix_oneSub_iff`, `NumericalAnalysis.IntervalMatrix.isIntervalMMatrix_oneSub_iff`, `NumericalAnalysis.IntervalMatrix.diag_lo_pos_oneSub_of_perronRoot_lt_one`, `NumericalAnalysis.IntervalMatrix.intervalMMatrixHullBox`, `NumericalAnalysis.IntervalMatrix.isSolutionHull_oneSub`, `NumericalAnalysis.IntervalMatrix.tendsto_gaussSeidelIter_lo_intervalMMatrixHullBox`, `NumericalAnalysis.IntervalMatrix.tendsto_gaussSeidelIter_hi_intervalMMatrixHullBox`.
- `NumericalAnalysis.IntervalMatrix.exists_isIntervalMMatrix_hull_tendsto_fin_two`, `NumericalAnalysis.IntervalMatrix.exists_isWeakIntervalMMatrix_not_isIntervalMMatrix_fin_two`.

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Mayer 2017](https://doi.org/10.1515/9783110499469), *Interval Analysis and Automatic Result Verification*; [Neumaier 1990](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Shary 2001](https://doi.org/10.1023/a:1011422215157), *Interval Gauss-Seidel Method for Generalized Solution Sets to Interval Linear Systems*


### Interval Krawczyk Operator, Existence–Uniqueness, and Smooth Implicit Branches

`PaperLib.NumericalAnalysis.IntervalArithmetic.Krawczyk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/Krawczyk.lean) · 30 public theorems · 5 definitions · 873 lines

This module develops the general and parameterized interval Krawczyk theory built on `IntervalArithmetic.Basic`, `IntervalArithmetic.Box`, and `IntervalArithmetic.Poly`:

1. **Box/matrix utilities and operator norm bounds**: point embeddings `pureBox` and `pureMat`, `boxSet`/`boxInterior` convexity and closedness, `Sum.elim` coordinate-splitting bridges, row-sum $\ell_\infty$ operator-norm bounds `norm_mulVec_le_of_rowSum` and `opNorm_mulVecLin_le`, and diagonal-dominance nonsingularity `isUnit_of_one_sub_rowSum_lt_one`.
2. **Interval Krawczyk operator**: `krawczykBox`, parameterized `krawczykOp`, inclusion isotonicity `krawczykBox_mono`, residual containment `krawczykBox_mem`, rowwise contraction extraction `abs_neg_mulVec_add_mul_rowNorm_le_krawczyk` / `rowNorm_le_of_krawczyk`, invertibility `isUnit_of_krawczyk`, and box-scaling equivalence `krawczyk_le_smul_iff`.
3. **Existence–uniqueness and smooth implicit branches**:
- Square Krawczyk theorem `krawczyk_square_existsUnique` via contraction mapping on `boxSet J`;
- Parameterized Krawczyk theorem `krawczyk_existsUnique` over split coordinates `ι₁ ⊕ ι₂`;
- Regularity of the Krawczyk implicit branch `krawczyk_contDiffOn_implicitBranch` (`ContinuousOn` on `boxSet I` and `ContDiffOn ℝ n` on `boxInterior I`);
- Polynomial specializations `krawczyk_poly_existsUnique` and `krawczyk_poly_contDiffOn_implicitBranch`.

**Main declarations**

- `IntervalArithmetic.pureBox`, `IntervalArithmetic.pureMat`, `IntervalArithmetic.krawczykBox`, `IntervalArithmetic.krawczykOp`, `IntervalArithmetic.krawczykBox_mono`, `IntervalArithmetic.krawczykBox_mem`, `IntervalArithmetic.rowNorm_le_of_krawczyk`, `IntervalArithmetic.isUnit_of_krawczyk`, `IntervalArithmetic.krawczyk_le_smul_iff`.
- `IntervalArithmetic.krawczyk_square_existsUnique`, `IntervalArithmetic.krawczyk_existsUnique`, `IntervalArithmetic.krawczyk_contDiffOn_implicitBranch`, `IntervalArithmetic.krawczyk_poly_existsUnique`, `IntervalArithmetic.krawczyk_poly_contDiffOn_implicitBranch`.

**Sources**: [Neumaier 1990](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Tucker 2011](https://doi.org/10.1515/9781400838974), *Validated Numerics: A Short Introduction to Rigorous Computations*; [Krawczyk 1969](https://doi.org/10.1007/bf02234767), *Newton-Algorithmen zur Bestimmung von Nullstellen mit Fehlerschranken*; [Moore 1977](https://doi.org/10.1137/0714040), *A Test for Existence of Solutions to Nonlinear Systems*; [Neumaier & Shen 1990](https://doi.org/10.1016/0022-247x(90)90053-i), *The Krawczyk operator and Kantorovich's theorem*


### McCormick Bilinear Envelopes and Linear Relaxations of One-Dimensional Functions

`PaperLib.NumericalAnalysis.IntervalArithmetic.LinearRelaxation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/LinearRelaxation.lean) · 57 public theorems · 27 definitions · 802 lines

Reusable mathematical foundations under standard Lean axioms for McCormick bilinear envelopes, signed affine-bound substitution, and one-dimensional convex, concave, and two-regime S-shaped linear relaxations:

1. **General box McCormick bilinear envelopes**: `mcUpperA`, `mcUpperB`, `mcUpperC`, `mcLowerA`, `mcLowerB`, `mcLowerC` (`η, ζ ∈ [0, 1]`), `mul_le_mcUpper`, `mcLower_le_mul`, and signed affine substitution (`affine_mccormick_bounds`).
2. **One-dimensional affine functions and linear relaxations**: `AffineFun`, `LinearRelaxation`, `secantLine`, `tangentLine`, `LinearRelaxation.ofConvexOn`, `LinearRelaxation.ofConcaveOn`, `LinearRelaxation.reflectEven`, `LinearRelaxation.reflectOdd`, `LinearRelaxation.convexComb`, `linearRelaxation_of_convex_concave`, and `linearRelaxation_of_concave_convex`.
3. **Non-vacuity and sharpness witnesses**: `exists_mccormick_gap_witness` and `exists_linearRelaxation_cubic`.

**Public declarations** (extracted from source; the module docstring lists none)

`mcUpperA`, `mcUpperB`, `mcUpperC`, `mcLowerA`, `mcLowerB`, `mcLowerC`, `mcUpperA_def`, `mcUpperB_def`, `mcUpperC_def`, `mcLowerA_def`, `mcLowerB_def`, `mcLowerC_def`, `mul_le_mcUpper`, `mcLower_le_mul`, `mcSubstUpperVec`, `mcSubstUpperConst`, `mcSubstLowerVec`, `mcSubstLowerConst`, `mcSubstUpperVec_def`, `mcSubstUpperConst_def`, `mcSubstLowerVec_def`, `mcSubstLowerConst_def`, `le_mcSubstUpper`, `mcSubstLower_le`, `mul_le_mcUpper_affine`, `mcLower_affine_le_mul`, `affine_mccormick_bounds`, `AffineFun`, `eval`, `eval_def`, `add`, `smul`, `convexComb`, `negInput`, `negOut`, `negBoth`, `eval_add`, `eval_smul`, `eval_convexComb`, `eval_negInput` …

**Sources**: [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*


### Multivariate Polynomial Interval Extensions and Calculus Bridges

`PaperLib.NumericalAnalysis.IntervalArithmetic.Poly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/Poly.lean) · 27 public theorems · 5 definitions · 400 lines

This module develops term-by-term interval evaluation, width convergence, and Fréchet derivative / analyticity bridges for multivariate polynomials over `ℝ` (and ordered commutative rings):

1. **Polynomial interval extensions**: term-by-term natural interval evaluation `mvPolyIntervalEval`, vector evaluation `mvPolyVecEval` / `mvPolyVecIntervalEval`, algebraic Jacobian matrices `mvPolyJacobian` / `mvPolyJacobianIntervalEval`, soundness, inclusion isotonicity, linear-in-radius width bounds `mvPolyIntervalEval_length_le`, and width convergence (`isConvergentIntervalExt_mvPolyIntervalEval`, `isConvergentVectorIntervalExt_mvPolyVecIntervalEval`, `isConvergentMatrixIntervalExt_mvPolyJacobianIntervalEval`).
2. **Differential calculus bridge**: exact Fréchet derivative formula `hasFDerivAt_mvPolyEval` for `fun x : ι → ℝ ↦ MvPolynomial.eval x p`, identification of the Fréchet derivative with the algebraic Jacobian matrix `mvPolyJacobian`, and `ContDiff` / `AnalyticOnNhd` regularity of multivariate polynomial maps.
3. **Non-vacuity witnesses**: quadratic polynomial interval evaluation over a concrete rational box.

**Main declarations**

- `IntervalArithmetic.mvPolyIntervalEval`, `IntervalArithmetic.mvPoly_eval_mem_mvPolyIntervalEval`, `IntervalArithmetic.mvPolyIntervalEval_mono`, `IntervalArithmetic.isIsotoneIntervalExt_mvPolyIntervalEval`, `IntervalArithmetic.mvPolyIntervalEval_length_le`, `IntervalArithmetic.isConvergentIntervalExt_mvPolyIntervalEval`.
- `IntervalArithmetic.mvPolyVecEval`, `IntervalArithmetic.mvPolyVecIntervalEval`, `IntervalArithmetic.mvPolyVec_eval_mem_intervalEval`, `IntervalArithmetic.isConvergentVectorIntervalExt_mvPolyVecIntervalEval`.
- `IntervalArithmetic.mvPolyJacobian`, `IntervalArithmetic.mvPolyJacobianIntervalEval`, `IntervalArithmetic.mvPolyJacobian_mem_intervalEval`, `IntervalArithmetic.isConvergentMatrixIntervalExt_mvPolyJacobianIntervalEval`.
- `IntervalArithmetic.hasFDerivAt_mvPolyEval`, `IntervalArithmetic.fderiv_mvPolyEval_eq`, `IntervalArithmetic.hasFDerivAt_mvPolyVecEval`, `IntervalArithmetic.mvPolyJacobian_mulVec_eq`, `IntervalArithmetic.contDiff_mvPolyEval`, `IntervalArithmetic.contDiff_mvPolyVecEval`.
- `IntervalArithmetic.mvPolyIntervalEval_quadratic_witness`.

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Alefeld & Herzberger 1983](https://doi.org/10.1016/c2009-0-21898-8), *Introduction to Interval Computations*; [Moore 1979](https://doi.org/10.1137/1.9781611970906), *Methods and Applications of Interval Analysis*


### Interval Range Functions, Convergence Orders, and the Cornelius–Lohner Framework

`PaperLib.NumericalAnalysis.IntervalArithmetic.RangeFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/RangeFunction.lean) · 58 public theorems · 14 definitions · 744 lines

Definitions of global, localized, bounded, and square-restricted interval range functions in one and two dimensions, root-exclusion certification, Hausdorff order-`m` convergence, and the Cornelius–Lohner and generalized Cornelius–Lohner enclosure theorems on compact connected domains, formalized under standard Lean axioms.

**Main declarations**

- `NumericalAnalysis.IsRangeFunctionOn1D`, `NumericalAnalysis.IsRangeFunction1D`, `NumericalAnalysis.IsBoundedRangeFunctionOn1D`, `NumericalAnalysis.HasConvergenceOrder1D`, `NumericalAnalysis.IsRangeFunctionOn2D`, `NumericalAnalysis.IsRangeFunction2D`, `NumericalAnalysis.IsBoundedRangeFunctionOn2D`, `NumericalAnalysis.HasConvergenceOrder2D`, `NumericalAnalysis.IsSquareRangeFunctionOn2D`, `NumericalAnalysis.HasSquareConvergenceOrder2D`, `NumericalAnalysis.ne_zero_of_not_mem_zero_1D`, `NumericalAnalysis.ne_zero_of_not_mem_zero_2D`.
- `NumericalAnalysis.add_range_subset`, `NumericalAnalysis.hausdorffDist_image_add_toSet_le`, `NumericalAnalysis.hausdorffDist_add_range_on`, `NumericalAnalysis.hausdorffDist_ofBddNonempty_add_range_on`, `NumericalAnalysis.RealInterval.hullRange1D`, `NumericalAnalysis.RealInterval.hullRange2D`, `NumericalAnalysis.hausdorffDist_add_range1D`, `NumericalAnalysis.hausdorffDist_exact_add_range1D`, `NumericalAnalysis.hausdorffDist_hull_add_range1D`, `NumericalAnalysis.hausdorffDist_add_range2D`, `NumericalAnalysis.hausdorffDist_exact_add_range2D`, `NumericalAnalysis.hausdorffDist_hull_add_range2D`, `NumericalAnalysis.hausdorffDist_add_squareRange2D`, `NumericalAnalysis.hasConvergenceOrder1D_of_generalizedCL`, `NumericalAnalysis.hasConvergenceOrder2D_of_generalizedCL`, `NumericalAnalysis.hasSquareConvergenceOrder2D_of_generalizedCL`.
- `NumericalAnalysis.quadTaylorRange1D`, `NumericalAnalysis.hasConvergenceOrder1D_quadTaylorRange1D`, `NumericalAnalysis.hausdorffDist_quad_sharp_unitInterval`, `NumericalAnalysis.bivTaylorRange2D`, `NumericalAnalysis.hasConvergenceOrder2D_bivTaylorRange2D`, `NumericalAnalysis.hasSquareConvergenceOrder2D_bivTaylorRange2D`.

**Sources**: [Neumaier 1990](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Mayer 2017](https://doi.org/10.1515/9783110499469), *Interval Analysis and Automatic Result Verification*; [Cornelius & Lohner 1984](https://doi.org/10.1007/bf02242276), *Computing the range of values of real functions with accuracy higher than second order*


### Rational Interval Enclosures and Algebraic Homomorphisms

`PaperLib.NumericalAnalysis.IntervalArithmetic.RatEnclosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/RatEnclosure.lean) · 62 public theorems · 3 definitions · 377 lines

This module establishes the equivalence between computable rational intervals `RatInterval` and Mathlib's `NonemptyInterval ℚ`, together with algebraic homomorphisms, metric invariant transport (width, midpoint, radius, and magnitude norm), inclusion monotonicity, and pointwise set-image identities for real-interval embeddings. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.toRatInterval`, `PaperLib.ratIntervalEquivNonemptyInterval`: equivalence between `RatInterval` and `NonemptyInterval ℚ`, compatible with `castReal` and `ofRatIntervalReal`.
- `PaperLib.ratIntervalSmul`: exact rational scalar multiplication on `RatInterval`, with real-membership soundness `PaperLib.mem_ratIntervalSmul`.
- `PaperLib.ofRatInterval_add`, `PaperLib.ofRatInterval_neg`, `PaperLib.ofRatInterval_sub`, `PaperLib.ofRatInterval_smul`, `PaperLib.ofRatInterval_mul`, `PaperLib.ofRatInterval_pow`: exact algebraic homomorphisms into `NonemptyInterval ℚ` (and `ofRatIntervalReal_*` into `NonemptyInterval ℝ`).
- `PaperLib.length_castReal`, `PaperLib.midpoint_castReal`, `PaperLib.radius_castReal`, `PaperLib.intervalNorm_castReal`: metric invariant preservation under rational-to-real coercion.
- `PaperLib.setOf_mem_add_eq_image2`, `PaperLib.setOf_mem_neg_eq_image`, `PaperLib.setOf_mem_sub_eq_image2`, `PaperLib.setOf_mem_smul_eq_image`, `PaperLib.setOf_mem_mul_eq_image2`: exact Minkowski and pointwise set-image identities.

**Literature-linked results**

- *theorem, close match* — Inclusion isotonicity of rational and real-embedded interval addition, negation, subtraction, scalar multiplication, multiplication, and natural powers. (7 declarations; Moore, Kearfott & Cloud 2009)
- *theorem, close match* — Exact set-image characterizations X ∘ Y = {x ∘ y : x ∈ X, y ∈ Y} for real enclosures of rational interval operations. (5 declarations; Moore, Kearfott & Cloud 2009)

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*


### Real Closed Interval Arithmetic

`PaperLib.NumericalAnalysis.IntervalArithmetic.RealInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/RealInterval.lean) · 117 public theorems · 23 definitions · 876 lines

Exact real closed intervals `[lo, hi]` with invariant `lo ≤ hi`, enclosing real numbers via `NumericalAnalysis.RealInterval.mem`, together with center–radius representations, bridges from computable rational and integer-scaled intervals (`RatInterval` and `ScaledInterval`), and sound interval operations (`add`, `neg`, `sub`, `smul`, `mul`, `sq`, `inv?`, `div?`, `sqrt?`, `sqrtOfNonneg`, `intersect?`, `hull`, `abs`).

**Main declarations**

- `NumericalAnalysis.RealInterval`, `NumericalAnalysis.RealInterval.mem`, `NumericalAnalysis.RealInterval.mem_lo`, `NumericalAnalysis.RealInterval.mem_hi`, `NumericalAnalysis.RealInterval.nonempty`, `NumericalAnalysis.RealInterval.exists_not_mem`, `NumericalAnalysis.RealInterval.instNontrivial`, `NumericalAnalysis.RealInterval.mem_of_le`, `NumericalAnalysis.RealInterval.mem_Icc_iff`.
- `NumericalAnalysis.RealInterval.mid`, `NumericalAnalysis.RealInterval.rad`, `NumericalAnalysis.RealInterval.wid`, `NumericalAnalysis.RealInterval.rad_nonneg`, `NumericalAnalysis.RealInterval.wid_nonneg`, `NumericalAnalysis.RealInterval.wid_eq_two_mul_rad`, `NumericalAnalysis.RealInterval.abs_sub_mid_le_rad`, `NumericalAnalysis.RealInterval.mem_iff_abs_sub_mid_le_rad`.
- `NumericalAnalysis.RealInterval.singleton`, `NumericalAnalysis.RealInterval.ofMidRad`, `NumericalAnalysis.RealInterval.ofRatInterval`, `NumericalAnalysis.RealInterval.ofScaledInterval`, `NumericalAnalysis.RealInterval.unitInterval`.
- `NumericalAnalysis.RealInterval.add`, `NumericalAnalysis.RealInterval.neg`, `NumericalAnalysis.RealInterval.sub`, `NumericalAnalysis.RealInterval.smul`, `NumericalAnalysis.RealInterval.mul`, `NumericalAnalysis.RealInterval.sq`, `NumericalAnalysis.RealInterval.inv?`, `NumericalAnalysis.RealInterval.div?`, `NumericalAnalysis.RealInterval.sqrtOfNonneg`, `NumericalAnalysis.RealInterval.sqrt?`, `NumericalAnalysis.RealInterval.intersect?`, `NumericalAnalysis.RealInterval.hull`, `NumericalAnalysis.RealInterval.abs`.

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Tucker 2011](https://doi.org/10.1515/9781400838974), *Validated Numerics: A Short Introduction to Rigorous Computations*; [Alefeld & Herzberger 1983](https://doi.org/10.1016/c2009-0-21898-8), *Introduction to Interval Computations*


### Trigonometric Interval Arithmetic and Binary Divide-and-Conquer Iteration

`PaperLib.NumericalAnalysis.IntervalArithmetic.TrigInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/IntervalArithmetic/TrigInterval.lean) · 51 public theorems · 41 definitions · 1,142 lines

Analytic Taylor polynomial remainder bounds for `Real.sin` and `Real.cos`, quadrant reduction, 20-decimal-digit bounds on `Real.pi / 2`, computable fixed-point trigonometric and angle-normalization evaluators (`ScaledInterval.sin`, `ScaledInterval.cos`, `ScaledInterval.angleNorm`), lifted `RatInterval` and `RealInterval` trigonometric operations, and binary divide-and-conquer iteration and range-verification combinators (`strictIterProdAux`, `iterProdAux`, `checkRangeAux`) for fast kernel reduction (`by decide`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `NumericalAnalysis.sinTaylor13`, `NumericalAnalysis.cosTaylor14`: degree-13 odd and degree-14 even Maclaurin polynomials for `Real.sin` and `Real.cos`.
- `NumericalAnalysis.pi2Scale52Lo`, `NumericalAnalysis.pi2Scale52Hi`, `NumericalAnalysis.piDivTwoScale52`: tight `2 ^ 52`-scaled enclosure of `Real.pi / 2`.
- `ScaledInterval.hull`, `ScaledInterval.scaleInt`, `ScaledInterval.rescale`, `ScaledInterval.liftScale`, `ScaledInterval.projScale`, `ScaledInterval.clampBounds`, `ScaledInterval.forceInt`, `ScaledInterval.force`, `ScaledInterval.bindStrict`, `ScaledInterval.invNatScaled`, `ScaledInterval.hornerStepPos`, `ScaledInterval.hornerStepNeg`, `ScaledInterval.sinTaylor13Scaled`, `ScaledInterval.cosTaylor14Scaled`, `ScaledInterval.finishTrig`, `ScaledInterval.quadrantIndex`, `ScaledInterval.evalQuad`, `ScaledInterval.sin`, `ScaledInterval.cos`, `ScaledInterval.angleNorm`: computable fixed-point trigonometric and principal-angle evaluators on `ScaledInterval`.
- `RatInterval.toScaled`, `RatInterval.ofScaled`, `RatInterval.sin`, `RatInterval.cos`, `RatInterval.angleNorm`, `NumericalAnalysis.RealInterval.sin`, `NumericalAnalysis.RealInterval.cos`, `NumericalAnalysis.RealInterval.angleNorm`: lifted trigonometric enclosures on `RatInterval` and `RealInterval`.
- `NumericalAnalysis.strictIterProdAux`, `NumericalAnalysis.iterProdAux`, `NumericalAnalysis.strictIterProd`, `NumericalAnalysis.iterProd`, `NumericalAnalysis.checkRangeAux`, `NumericalAnalysis.checkRange`, `ScaledInterval.iterProdAux`, `ScaledInterval.iterProd`: binary divide-and-conquer iteration and range-verification combinators.

**Main results**

- `NumericalAnalysis.norm_iteratedDeriv_sin_le`, `NumericalAnalysis.norm_iteratedDeriv_cos_le`, `NumericalAnalysis.sinTaylor13_eq_horner`, `NumericalAnalysis.cosTaylor14_eq_horner`, `NumericalAnalysis.abs_sin_sub_sinTaylor13_le`, `NumericalAnalysis.abs_cos_sub_cosTaylor14_le`, `NumericalAnalysis.abs_sin_sub_sinTaylor13_le_of_abs_le_one`, `NumericalAnalysis.abs_cos_sub_cosTaylor14_le_of_abs_le_one`: uniform derivative bounds, Horner factorizations, and Lagrange remainder bounds.
- `NumericalAnalysis.sin_add_int_mul_pi_div_two`, `NumericalAnalysis.cos_add_int_mul_pi_div_two`, `NumericalAnalysis.mem_piDivTwoScale52`: quadrant-reduction identities and `2 ^ 52`-scaled `Real.pi / 2` soundness.
- `ScaledInterval.mem_hull`, `ScaledInterval.mem_scaleInt`, `ScaledInterval.mem_rescale`, `ScaledInterval.mem_liftScale`, `ScaledInterval.mem_projScale`, `ScaledInterval.mem_clampBounds`, `ScaledInterval.forceInt_eq`, `ScaledInterval.force_eq`, `ScaledInterval.bindStrict_eq`, `ScaledInterval.mem_invNatScaled`, `ScaledInterval.mem_hornerStepPos`, `ScaledInterval.mem_hornerStepNeg`, `ScaledInterval.mem_sinTaylor13Scaled`, `ScaledInterval.mem_cosTaylor14Scaled`, `ScaledInterval.mem_finishTrig`, `ScaledInterval.mem_evalQuad`, `ScaledInterval.mem_sin`, `ScaledInterval.mem_cos`, `ScaledInterval.mem_angleNorm`: soundness of fixed-point interval helpers and trigonometric evaluators.
- `RatInterval.mem_toScaled`, `RatInterval.mem_ofScaled`, `RatInterval.mem_sin`, `RatInterval.mem_cos`, `RatInterval.mem_angleNorm`, `NumericalAnalysis.RealInterval.mem_sin`, `NumericalAnalysis.RealInterval.mem_cos`, `NumericalAnalysis.RealInterval.mem_angleNorm`: soundness of lifted `RatInterval` and `RealInterval` operations.
- `NumericalAnalysis.strictIterProdAux_eq_iterate`, `NumericalAnalysis.iterProdAux_eq_iterate`, `NumericalAnalysis.strictIterProd_eq_iterate`, `NumericalAnalysis.iterProd_eq_iterate`, `NumericalAnalysis.strictIterProdAux_invariant`, `NumericalAnalysis.forall_lt_of_checkRangeAux`, `NumericalAnalysis.forall_lt_of_checkRange`, `ScaledInterval.iterProdAux_eq_iterate`, `ScaledInterval.iterProd_eq_iterate`, `ScaledInterval.mem_iterProdAux`, `ScaledInterval.mem_iterProd`: correctness of binary divide-and-conquer iteration and range checking.

**Sources**: [Brent & Zimmermann 2010](https://doi.org/10.1017/cbo9780511921698), *Modern Computer Arithmetic*; [Muller 2016](https://doi.org/10.1007/978-1-4899-7983-4), *Elementary Functions: Algorithms and Implementation*; [Rump 2010](https://doi.org/10.1017/s096249291000005x), *Verification methods: Rigorous results using floating-point arithmetic*


