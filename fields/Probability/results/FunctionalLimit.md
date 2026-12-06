# Functional Limit

Area `PaperLib.Probability.FunctionalLimit` of DeepMind's PaperLib: 45 modules, 1,034 public theorems, 162 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AsymptoticEquivalence` | 102 | Asymptotic Equivalence in Probability and Matrix Multiplication Stability |
| `BrokenLine` | 68 | Broken-Line Polygonal Walks, Trapezoidal Area, and Wiener Finite-Dimensional Laws |
| `BrownianGluing` | 44 | Wiener Measures, Countable Path Gluing into Brownian Motion, and Unit-Interval Restriction |
| `ConfigBorel` | 8 | Borel and Cylindrical Measurability of Configuration-Valued Skorokhod Paths |
| `ConfigTimeReversal` | 8 | Càdlàg Time Reversal and Finite-Dimensional Law Uniqueness on Configuration Paths |
| `ContinuousMapping` | 14 | Almost-Sure Continuous Mapping and Prokhorov Subsequence Convergence |
| `ConvergenceModes` | 18 | Modes of Convergence, Tightness, Vague Convergence, and Portmanteau Equivalences |
| `Donsker` | 48 | Wiener Measure, Standard Brownian Motion, and Donsker's Invariance Principles |
| `DyadicInterleaving` | 3 | Dyadic Digit Interleaving of the Unit Interval |
| `EtemadiMaximal` | 16 | Etemadi Maximal Inequality for Independent Partial Sums and Right-Continuous Processes |
| `ExtendedContinuousMapping` | 17 | Extended Continuous Mapping Theorem on Borel Subspaces of Metric Spaces |
| `FiniteDimensional` | 27 | Finite-Dimensional Distribution Convergence on Index Subsets |
| `HalfLineDonsker` | 21 | Half-Line Step Paths and the i.i.d. $L^2$ Donsker Functional Central Limit Theorem |
| `HilbertTightness` | 13 | Tightness, Prokhorov–Bosq Weak Convergence, and Empirical Nuclear LLN in Hilbert Spaces |
| `L2Approx` | 16 | Truncation Weak Convergence and Infinite Weighted Chi-Square Sums |
| `LindebergDonsker` | 15 | Triangular-Array Prokhorov–Lindeberg Functional Central Limit Theorem |
| `MarginalConvergence` | 12 | Vertex Extrema of Broken-Line Paths and Marginal Convergence of Donsker Walks |
| `MartingaleFCLT/Basic` | 20 | Predictable Quadratic Variation, Bounded-Jump Quartic Inequality, and Gaussian Limit Realization |
| `MartingaleFCLT/Convergence` | 2 | Multivariate Martingale Functional Central Limit Theorem (Deterministic Covariance) |
| `MartingaleFCLT/Donsker` | 1 | Donsker's Invariance Principle for the Rademacher Random Walk |
| `MartingaleFCLT/FDD` | 1 | Finite-Dimensional Multivariate Gaussian Convergence for Rescaled Martingales |
| `MartingaleFCLT/Tightness` | 4 | Tightness and Continuous Grid Approximation for Rescaled Martingales |
| `MartingaleInvariance` | 11 | Multivariate Bounded-Increment Martingale Functional Central Limit Theorem |
| `MaximalInequality` | 16 | Ottaviani–Skorokhod Maximal Inequality and Innovation Negligibility |
| `MetricApproximation` | 11 | Metric Approximation Criteria and Unit Bounded-Lipschitz Testing for Weak Convergence |
| `MeyerZheng` | 65 | Meyer–Zheng Pseudopath Topology and Weak Convergence |
| `Modulus` | 28 | Uniform Modulus of Continuity, Grid Chaining, and Basepoint Tightness |
| `PathConvergence` | 21 | Finite-Dimensional Marginals and Prokhorov–Billingsley Path Convergence |
| `PathFunctionals` | 61 | Path Extrema, Time Integrals, and Lévy's Positive Occupation Functional |
| `PathSlutsky` | 27 | Standardized Donsker FCLT, Path-Space Slutsky Perturbations, and Quenched-to-Annealed Limits |
| `PoissonLimit` | 24 | Canonical Unit-Rate Poisson Counting Process, Law of Large Numbers, and Functional CLT |
| `PortmanteauInProb` | 7 | Portmanteau Continuity-Set Convergence in Probability |
| `ProductConvergence` | 20 | Tightness, Finite-Marginal Convergence, and Characteristic-Function Criteria on Countable Products |
| `RandomAnalytic/Convergence` | 40 | Random Holomorphic Functions on Open Disks: Polish Structure, Montel Tightness, and Hurwitz |
| `RandomAnalytic/ZeroProcess` | 18 | Zero Point Processes of Random Holomorphic Functions and Shirai's Convergence Theorem |
| `RangaRao` | 56 | Ranga Rao's Strong Law of Large Numbers on Skorokhod Spaces |
| `RealLinePaths` | 22 | Weak Convergence, Tightness, and Affine-Drift Slutsky on `C(ℝ, ℝ)` |
| `SkorohodRepresentation` | 7 | Skorohod Representation Theorem on the Unit Interval |
| `SkorokhodRepresentation` | 9 | Skorokhod Representation Theorem on Polish Spaces |
| `SkorokhodSpace/CylindricalBorel` | 5 | Cylindrical Generation and Measurability Criteria on Half-Line Skorokhod Space |
| `SkorokhodSpace/DualTightnessBound` | 1 | Uniform Seminorm Equiboundedness on Dual Skorokhod Paths from Coordinatewise Tightness |
| `SkorokhodSpace/IntervalCompactness` | 30 | Rescaling, Metric-Space Moduli, and Arzelà–Ascoli Compactness on `SkorokhodIcc` |
| `TimeChange` | 25 | Half-Line Brownian Scaling, Càdlàg Time Changes, and Skorokhod Stability |
| `WalkTightness` | 5 | Tightness of Normalized Broken-Line Random-Walk Laws |
| `WeightedRayMetric` | 47 | Exponentially Weighted Uniform Metric on Half-Line Continuous Paths |

### Asymptotic Equivalence in Probability and Matrix Multiplication Stability

`PaperLib.Probability.FunctionalLimit.AsymptoticEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/AsymptoticEquivalence.lean) · 102 public theorems · 5 definitions · 1,437 lines

This module develops an elementary Frobenius norm interface for real matrices and the theory of asymptotic equivalence in probability for sequences of random matrices with growing row dimension $N(n)$:

1. **Elementary Frobenius norm (`MeasureTheory.matrixFrobeniusSq`, `MeasureTheory.matrixFrobeniusNorm`)**: defined directly on `Matrix m n ℝ` without activating scoped matrix norm typeclasses, avoiding diamond clashes with `Matrix.linftyOpNormedAddCommGroup`. Includes triangle inequality, submultiplicativity (`‖A * B‖_F ≤ ‖A‖_F ‖B‖_F`), matrix-vector Euclidean compatibility (`‖A *ᵥ u‖_2 ≤ ‖A‖_F ‖u‖_2`), submatrix monotonicity, and a scoped equality bridge `MeasureTheory.matrixFrobeniusNorm_eq_norm` under `Matrix.Norms.Frobenius`.
2. **Stochastic boundedness in norm (`MeasureTheory.IsStochBoundedNorm`, `MeasureTheory.IsStochBoundedFrobNorm`)**: $O_P(1)$ control in normed groups over arbitrary measures, closure under addition, scaling, convergence in measure, and the fundamental $O_P(1) \cdot o_P(1) = o_P(1)$ product principle.
3. **Asymptotic equivalence in probability (`MeasureTheory.ApproxEquivInProb`)**: convergence to zero in probability of $N(n)^{-1/2} \|X_n - Y_n\|_F$, with equivalence to the squared-mean criterion $N(n)^{-1} \|X_n - Y_n\|_F^2 \xrightarrow{P} 0$, equivalence-relation and linear-space closure, column slicing, and stability under matrix and matrix-vector multiplication when the appropriate stochastic boundedness hypotheses hold.
4. **Sharpness counterexamples**: explicit probability-space witnesses showing that matrix and matrix-vector multiplication stability fail when either normalized Frobenius boundedness of the left factor or Frobenius boundedness of the right factor is omitted.

**Main declarations**

- `MeasureTheory.matrixFrobeniusSq`, `MeasureTheory.matrixFrobeniusNorm`, `MeasureTheory.matrixFrobeniusNorm_add_le`, `MeasureTheory.matrixFrobeniusNorm_mul_le`, `MeasureTheory.matrixFrobeniusNorm_mulVec_le`, `MeasureTheory.matrixFrobeniusNorm_eq_norm`: diamond-free Frobenius norm and algebraic/submatrix inequalities.
- `MeasureTheory.IsStochBoundedNorm`, `MeasureTheory.IsStochBoundedNorm.tendstoInMeasure_mul_zero`, `MeasureTheory.IsStochBoundedFrobNorm`: stochastic boundedness in normed groups and normalized Frobenius norm.
- `MeasureTheory.ApproxEquivInProb`, `MeasureTheory.approxEquivInProb_iff_sq`, `MeasureTheory.ApproxEquivInProb.refl`, `MeasureTheory.ApproxEquivInProb.symm`, `MeasureTheory.ApproxEquivInProb.trans`, `MeasureTheory.ApproxEquivInProb.add`, `MeasureTheory.ApproxEquivInProb.sub`, `MeasureTheory.ApproxEquivInProb.smul`, `MeasureTheory.ApproxEquivInProb.finset_sum`, `MeasureTheory.ApproxEquivInProb.submatrix_cols`, `MeasureTheory.ApproxEquivInProb.col_slice`: asymptotic equivalence in probability and closure properties.
- `MeasureTheory.ApproxEquivInProb.mul`, `MeasureTheory.ApproxEquivInProb.mul_tendsto_const`, `MeasureTheory.ApproxEquivInProb.mulVec`, `MeasureTheory.ApproxEquivInProb.mulVec_tendsto_const`: matrix and matrix-vector multiplication stability theorems.
- `MeasureTheory.exists_not_approxEquivInProb_mul_without_boundedness`, `MeasureTheory.exists_not_approxEquivInProb_mul_without_right_boundedness`, `MeasureTheory.exists_not_approxEquivInProb_mulVec_without_boundedness`: sharpness counterexamples without stochastic boundedness.

**Literature-linked results**

- *theorem, close match* — Proves submultiplicativity and trace identities for Frobenius norms, algebraic closure of stochastic boundedness, and matrix-product stability of asymptotic equivalence in probability with sharpness counterexamples. (102 declarations; Mann & Wald 1943; Prokhorov 1956)

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Mann & Wald 1943](https://doi.org/10.1214/aoms/1177731415), *On Stochastic Limit and Order Relationships*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


### Broken-Line Polygonal Walks, Trapezoidal Area, and Wiener Finite-Dimensional Laws

`PaperLib.Probability.FunctionalLimit.BrokenLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/BrokenLine.lean) · 68 public theorems · 5 definitions · 925 lines

Flags: 1 formalization caveat

This module constructs the continuous broken-line polygonal partial-sum path and normalized Donsker walk in a real normed space, proves deterministic subinterval, remainder, grid-chaining excursion, and trapezoidal-area identities, and develops the centered Gaussian finite-dimensional marginal family `wienerFDD` indexed by finite subsets of `unitInterval`:

1. **Broken-line polygonal paths (`ProbabilityTheory.brokenLine`)**: linear interpolation of partial sums `∑ j ∈ Finset.range k, x j` across nodes `k / n`, affine/convex subinterval formulas, linearity, innovation remainder bounds, and the `2 * ‖∑_{i ∈ [a, a + k)} x_i‖` grid excursion estimate for path-space tightness.
2. **Normalized Donsker walks (`ProbabilityTheory.donskerWalk`)**: `(√n)⁻¹ • brokenLine n (X · ω)` together with Borel and `μ`-almost everywhere measurability into `C(unitInterval, E)`.
3. **Deterministic trapezoidal area identities**: innovation-weight and partial-sum area formulas for `∫ t : unitInterval, brokenLine n x t`.
4. **Wiener finite-dimensional distributions (`ProbabilityTheory.wienerCovMatrix`, `ProbabilityTheory.wienerFDD`)**: positive semidefinite covariance `v * min s t`, centered Gaussian laws on `J → ℝ`, characteristic function, marginals, increments, projectivity, and agreement at `v = 1` with `ProbabilityTheory.BrownianReal.projectiveFamily`.

**Main declarations**

- `ProbabilityTheory.brokenLine`, `ProbabilityTheory.brokenLine_def`, `ProbabilityTheory.brokenLine_apply`, `ProbabilityTheory.brokenLine_zero_left`, `ProbabilityTheory.brokenLine_zero_right`, `ProbabilityTheory.brokenLine_apply_zero`, `ProbabilityTheory.brokenLine_apply_one`, `ProbabilityTheory.brokenLine_node`, `ProbabilityTheory.brokenLine_eq_affine_on_subinterval`, `ProbabilityTheory.brokenLine_eq_convex_on_subinterval`, `ProbabilityTheory.brokenLine_convex_on_subinterval`, `ProbabilityTheory.dist_brokenLine_le_max_on_subinterval`.
- `ProbabilityTheory.brokenLine_add`, `ProbabilityTheory.brokenLine_smul`, `ProbabilityTheory.brokenLine_neg`, `ProbabilityTheory.brokenLine_sub`, `ProbabilityTheory.brokenLine_sub_sum_range`, `ProbabilityTheory.norm_brokenLine_sub_sum_range_le`, `ProbabilityTheory.brokenLine_sub_sum_range_of_lt_one`, `ProbabilityTheory.brokenLine_sub_sum_range_eq_zero`, `ProbabilityTheory.brokenLine_grid_cell_bounds`, `ProbabilityTheory.exists_le_sub_dist_brokenLine_le_two_mul_norm_sum_Ico`.
- `ProbabilityTheory.donskerWalk`, `ProbabilityTheory.donskerWalk_def`, `ProbabilityTheory.donskerWalk_apply`, `ProbabilityTheory.donskerWalk_zero_left`, `ProbabilityTheory.donskerWalk_zero_right`, `ProbabilityTheory.donskerWalk_apply_zero`, `ProbabilityTheory.donskerWalk_apply_one`, `ProbabilityTheory.donskerWalk_node`, `ProbabilityTheory.measurable_donskerWalk`, `ProbabilityTheory.aemeasurable_donskerWalk`, `ProbabilityTheory.aemeasurable_evalFinset_comp_donskerWalk`.
- `ProbabilityTheory.integral_brokenLine_eq_sum_range`, `ProbabilityTheory.integral_brokenLine_eq_sum_Icc_sub`, `ProbabilityTheory.integral_donskerWalk_eq_sum_range`, `ProbabilityTheory.integral_donskerWalk_eq_sum_Icc_sub`.
- `ProbabilityTheory.wienerCovMatrix`, `ProbabilityTheory.posSemidef_wienerCovMatrix`, `ProbabilityTheory.wienerFDD`, `ProbabilityTheory.isGaussian_wienerFDD`, `ProbabilityTheory.isProbabilityMeasure_wienerFDD`, `ProbabilityTheory.wienerFDD_zero`, `ProbabilityTheory.charFun_map_toLp_wienerFDD`, `ProbabilityTheory.integral_eval_wienerFDD`, `ProbabilityTheory.covariance_eval_wienerFDD`, `ProbabilityTheory.map_eval_wienerFDD`, `ProbabilityTheory.map_sub_eval_wienerFDD`, `ProbabilityTheory.isProjectiveMeasureFamily_wienerFDD`, `ProbabilityTheory.wienerFDD_one_eq_map_projectiveFamily`, `ProbabilityTheory.exists_wienerFDD_ne_dirac_and_integral_brokenLine_pos`.

**Literature-linked results**

- *theorem, exact match* — Proves subinterval convexity, excursion and trapezoidal-area identities for broken-line paths, Borel measurability of Donsker walks, and projective consistency and Gaussian increment laws of Wiener marginals. (68 declarations; Prokhorov 1956; Skorokhod 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Wiener Measures, Countable Path Gluing into Brownian Motion, and Unit-Interval Restriction

`PaperLib.Probability.FunctionalLimit.BrownianGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/BrownianGluing.lean) · 44 public theorems · 4 definitions · 717 lines

This module characterizes centered Wiener Borel probability measures on `C(unitInterval, ℝ)`, constructs standard real Brownian motion on `[0, ∞)` by pathwise gluing of a countable product of unit-interval Wiener copies, and proves that restricting any pathwise-continuous pre-Brownian motion to `[0, 1]` induces standard Wiener measure:

1. **Wiener measures on `C(unitInterval, ℝ)` (`ProbabilityTheory.IsWienerMeasure`)**: finite-set marginal characterization `W.map (ContinuousMap.evalFinset J) = wienerFDD v J`, probability-law and finite-dimensional uniqueness, degenerate zero-variance characterization `W = Measure.dirac 0` with domain-authentic positive and negative witnesses on `C(unitInterval, ℝ)`, Gaussian evaluations, starting-at-zero `W {γ | γ 0 = 0} = 1`, Gaussian increments `γ t - γ s`, and independence of `γ t - γ s` from `ContinuousMap.evalFinset J` whenever `J ⊆ [0, s]`.
2. **Countable Wiener gluing (`ProbabilityTheory.gluedWienerProcess`)**: pathwise concatenation `∑ k < ⌊t⌋₊, (ω k 1 - ω k 0) + (ω ⌊t⌋₊ (t - ⌊t⌋₊) - ω ⌊t⌋₊ 0)` on `ℕ → C(unitInterval, ℝ)`, vanishing at `0`, integer-node partial sums, deterministic pathwise continuity on `ℝ≥0`, joint Gaussianity, zero expectation, covariance `v * min s t` under `Measure.infinitePi fun _ : ℕ ↦ W`, and deduction at `v = 1` of `IsPreBrownianReal`, `IsBrownianReal`, `HasIndepIncrements`, and Gaussian increment laws `gaussianReal 0 (t - s)`.
3. **Unit-interval restriction (`ProbabilityTheory.unitIntervalRestrict`)**: restricting a pathwise-continuous process `B : ℝ≥0 → Ω' → ℝ` to `C(unitInterval, ℝ)`, almost-everywhere measurability, and identification of `P'.map (unitIntervalRestrict B hcont)` as a standard Wiener measure whenever `IsPreBrownianReal B P'`.

**Main declarations**

- `ProbabilityTheory.IsWienerMeasure`, `ProbabilityTheory.isWienerMeasure_def`, `ProbabilityTheory.isWienerMeasure_iff`, `ProbabilityTheory.IsWienerMeasure.isProbabilityMeasure`, `ProbabilityTheory.IsWienerMeasure.eq_of_isWienerMeasure`, `ProbabilityTheory.isWienerMeasure_zero_iff`, `ProbabilityTheory.isWienerMeasure_zero_dirac`, `ProbabilityTheory.not_isWienerMeasure_zero_dirac_const_one`, `ProbabilityTheory.not_isWienerMeasure_one_dirac_zero`.
- `ProbabilityTheory.IsWienerMeasure.hasGaussianLaw_evalFinset`, `ProbabilityTheory.IsWienerMeasure.map_eval`, `ProbabilityTheory.IsWienerMeasure.hasLaw_eval`, `ProbabilityTheory.IsWienerMeasure.integral_eval`, `ProbabilityTheory.IsWienerMeasure.covariance_eval`, `ProbabilityTheory.IsWienerMeasure.eval_zero_eq_one`, `ProbabilityTheory.IsWienerMeasure.ae_eval_zero`, `ProbabilityTheory.IsWienerMeasure.hasLaw_sub_eval`, `ProbabilityTheory.IsWienerMeasure.indepFun_sub_eval_evalFinset`.
- `ProbabilityTheory.gluedWienerProcess`, `ProbabilityTheory.gluedWienerProcess_def`, `ProbabilityTheory.gluedWienerProcess_zero`, `ProbabilityTheory.gluedWienerProcess_natCast`, `ProbabilityTheory.gluedWienerProcess_eq_on_Icc`, `ProbabilityTheory.continuous_gluedWienerProcess`, `ProbabilityTheory.IsWienerMeasure.isGaussianProcess_eval_infinitePi`, `ProbabilityTheory.IsWienerMeasure.isGaussianProcess_gluedWienerProcess`, `ProbabilityTheory.IsWienerMeasure.integral_gluedWienerProcess`, `ProbabilityTheory.IsWienerMeasure.covariance_gluedWienerProcess_of_le`, `ProbabilityTheory.IsWienerMeasure.isPreBrownianReal_gluedWienerProcess`, `ProbabilityTheory.IsWienerMeasure.isBrownianReal_gluedWienerProcess`, `ProbabilityTheory.IsWienerMeasure.hasIndepIncrements_gluedWienerProcess`, `ProbabilityTheory.IsWienerMeasure.hasLaw_sub_gluedWienerProcess`.
- `ProbabilityTheory.unitIntervalRestrict`, `ProbabilityTheory.unitIntervalRestrict_def`, `ProbabilityTheory.unitIntervalRestrict_apply`, `ProbabilityTheory.aemeasurable_unitIntervalRestrict`, `ProbabilityTheory.IsPreBrownianReal.aemeasurable_unitIntervalRestrict`, `ProbabilityTheory.IsPreBrownianReal.isWienerMeasure_map_unitIntervalRestrict`, `ProbabilityTheory.IsPreBrownianReal.hasLaw_unitIntervalRestrict`.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness and independent-increment Gaussian properties of Wiener measures, continuity and Brownian law of the glued half-line process, and Wiener pushforward under unit-interval restriction. (44 declarations; Prokhorov 1956; Strassen 1964)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Strassen 1964](https://doi.org/10.1007/bf00534910), *An invariance principle for the law of the iterated logarithm*


### Borel and Cylindrical Measurability of Configuration-Valued Skorokhod Paths

`PaperLib.Probability.FunctionalLimit.ConfigBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/ConfigBorel.lean) · 8 public theorems · 1 definitions · 432 lines

Establishes the coordinatewise càdlàg characterization and the coincidence of the Skorokhod $J_1$ Borel $\sigma$-algebra with the cylindrical $\sigma$-algebra on `ProbabilityTheory.SkorokhodIcc T (S → Bool)` for any countable site type `S` and horizon `T > 0`, under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.cantorEmbedConfig`: ternary Cantor embedding of `S → Bool` into `ℝ` associated with an injection `e : S ↪ ℕ`.

**Main results**

- `PaperLib.ProbabilityTheory.isCadlag_config_iff`: a path `[0, T] → (S → Bool)` is càdlàg for the product topology if and only if each site coordinate `[0, T] → Bool` is càdlàg.
- `PaperLib.ProbabilityTheory.continuous_cantorEmbedConfig`, `PaperLib.ProbabilityTheory.injective_cantorEmbedConfig`, `PaperLib.ProbabilityTheory.isUniformInducing_cantorEmbedConfig`: topological and uniform embedding properties of `cantorEmbedConfig`.
- `PaperLib.ProbabilityTheory.SkorokhodIcc.isUniformInducing_map`: postcomposition by a uniformly inducing map induces a uniformly inducing pushforward on `SkorokhodIcc`.
- `PaperLib.ProbabilityTheory.SkorokhodIcc.borel_eq_cylindricalMeasurableSpace_config`, `PaperLib.ProbabilityTheory.SkorokhodIcc.instMeasurableSpace_eq_cylindricalMeasurableSpace_config` and `PaperLib.ProbabilityTheory.SkorokhodIcc.measurable_config_of_eval`: equality of the $J_1$ Borel and cylindrical $\sigma$-algebras on `SkorokhodIcc T (S → Bool)` for countable `S` and `T > 0`.

**Literature-linked results**

- *theorem, close match* — Proves uniform-inducing continuity of the Cantor embedding, coordinatewise cadlag characterization, and equality of the Skorokhod J1 Borel and cylindrical sigma-algebras for configuration paths. (8 declarations; Skorokhod 1956; Prokhorov 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


### Càdlàg Time Reversal and Finite-Dimensional Law Uniqueness on Configuration Paths

`PaperLib.Probability.FunctionalLimit.ConfigTimeReversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/ConfigTimeReversal.lean) · 8 public theorems · 5 definitions · 744 lines

Develops the càdlàg time-reversal operator on configuration-valued Skorokhod paths `ProbabilityTheory.SkorokhodIcc T (S → Bool)` together with its Borel measurability, Lebesgue interval-integral invariance, and finite-dimensional uniqueness theorems for probability measures on `SkorokhodIcc T (S → Bool)`, under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.SkorokhodIcc.timeRevConfig`: the càdlàg time-reversal operator sending $X \in D([0, T], S \to \mathrm{Bool})$ to $t \mapsto \lim_{s \uparrow T - t} X_s$ for $t < T$ and $X_0$ at $t = T$.

**Main results**

- `PaperLib.ProbabilityTheory.SkorokhodIcc.timeRevConfig_end`, `PaperLib.ProbabilityTheory.SkorokhodIcc.tendsto_nhdsLT_timeRevConfig`, `PaperLib.ProbabilityTheory.SkorokhodIcc.timeRevConfig_apply_of_tendsto_nhdsLT`, `PaperLib.ProbabilityTheory.SkorokhodIcc.timeRevConfig_apply_of_eq_leftLimit`: boundary and left-limit characterizations of `timeRevConfig`.
- `PaperLib.ProbabilityTheory.SkorokhodIcc.measurable_timeRevConfig`: Borel measurability of `timeRevConfig` for any countable site type `S` and horizon `T > 0`.
- `PaperLib.ProbabilityTheory.SkorokhodIcc.integral_timeRevConfig_eq`: time-reversal change of variables for interval integrals of continuous observables along `timeRevConfig`.
- `PaperLib.ProbabilityTheory.SkorokhodIcc.measure_ext_config_of_finDim`, `PaperLib.ProbabilityTheory.SkorokhodIcc.measure_ext_config_of_finDim_integral`: uniqueness of Borel probability measures on `SkorokhodIcc T (S → Bool)`.

**Literature-linked results**

- *theorem, close match* — Proves Borel measurability, Lebesgue interval-integral invariance, and finite-dimensional law uniqueness for configuration-valued Skorokhod measures. (8 declarations; Skorokhod 1956; Prokhorov 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


### Almost-Sure Continuous Mapping and Prokhorov Subsequence Convergence

`PaperLib.Probability.FunctionalLimit.ContinuousMapping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/ContinuousMapping.lean) · 14 public theorems · 0 definitions · 431 lines

This module develops two foundational pillars of weak convergence of probability measures and convergence in distribution on topological and Polish spaces:

1. **Topological preimage inclusions away from discontinuity sets**: for an arbitrary map `g : X → Y` between topological spaces, the preimage of an open set lies in the union of its interior and the discontinuity locus `{x | ¬ ContinuousAt g x}`, the closure of the preimage of a closed set lies in the union of that preimage and `{x | ¬ ContinuousAt g x}`, and the frontier of any preimage lies in the union of the preimage of the frontier and `{x | ¬ ContinuousAt g x}`.
2. **Mann–Wald–Rubin almost-sure continuous mapping theorem**: weak convergence of probability measures `μs → μ` along a countably generated filter is preserved under pushforward by a measurable (or a.e.-measurable) map `g : X → Y` whose discontinuity set has `μ`-measure zero, together with `TendstoInDistribution` formulations and a concrete non-continuous threshold indicator witness under the standard Gaussian measure `ProbabilityTheory.gaussianReal 0 1`.
3. **Prokhorov subsequence convergence criterion**: a tight sequence of Borel probability measures on a Hausdorff space with first-countable weak topology converges weakly to `μ` as soon as every weakly convergent subsequence has limit `μ`; on a Polish Borel space, weak convergence is equivalent to tightness together with subsequential limit uniqueness.

**Main declarations**

- `subset_interior_preimage_union_compl_continuousAt`, `closure_preimage_subset_preimage_union_compl_continuousAt`, `frontier_preimage_subset_preimage_frontier_union_compl_continuousAt`: topological preimage interior, closure, and frontier inclusions up to `{x | ¬ ContinuousAt g x}`.
- `MeasureTheory.ProbabilityMeasure.tendsto_map_of_tendsto_of_ae_continuousAt`, `MeasureTheory.ProbabilityMeasure.tendsto_map_of_tendsto_of_measurable_of_ae_continuousAt`: Mann–Wald–Rubin continuous mapping theorem for `MeasureTheory.ProbabilityMeasure`.
- `MeasureTheory.TendstoInDistribution.comp_of_ae_continuousAt`, `MeasureTheory.TendstoInDistribution.comp_of_ae_continuousAt_eval`: almost-sure continuous mapping theorems for `MeasureTheory.TendstoInDistribution`.
- `MeasureTheory.ProbabilityMeasure.not_continuous_indicator_Ici_zero_one`, `MeasureTheory.ProbabilityMeasure.ae_continuousAt_indicator_Ici_zero_one_gaussianReal`, `MeasureTheory.ProbabilityMeasure.exists_tendsto_map_indicator_Ici_zero_one`: discontinuous threshold indicator witness for the almost-sure continuous mapping theorem.
- `MeasureTheory.ProbabilityMeasure.tendsto_of_isTightMeasureSet_of_subseq_tendsto`, `MeasureTheory.ProbabilityMeasure.tendsto_iff_isTightMeasureSet_and_subseq_tendsto`, `MeasureTheory.tendstoInDistribution_of_isTightMeasureSet_of_subseq`, `MeasureTheory.tendstoInDistribution_iff_isTightMeasureSet_and_subseq`: Prokhorov tightness and subsequential uniqueness criteria for weak convergence and convergence in distribution.

**Literature-linked results**

- *theorem, exact match* — Proves topological boundary/discontinuity inclusions, almost-sure continuous mapping for weak convergence and convergence in distribution, and tightness-subsequence characterizations. (14 declarations; Mann & Wald 1943; Prokhorov 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Mann & Wald 1943](https://doi.org/10.1214/aoms/1177731415), *On Stochastic Limit and Order Relationships*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


### Modes of Convergence, Tightness, Vague Convergence, and Portmanteau Equivalences

`PaperLib.Probability.FunctionalLimit.ConvergenceModes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/ConvergenceModes.lean) · 18 public theorems · 1 definitions · 648 lines

This module develops the web of relationships among almost-sure convergence, convergence in probability (`MeasureTheory.TendstoInMeasure`), convergence in distribution (`MeasureTheory.TendstoInDistribution`), vague convergence (`MeasureTheory.TendstoVaguely`), and tightness (`MeasureTheory.IsTightMeasureSet`) for almost-everywhere measurable random variables taking values in a metric space and in a $\sigma$-compact locally compact metric space:

1. **Vague convergence (`MeasureTheory.TendstoVaguely`)**: convergence of integrals against all compactly supported continuous test functions $f \in C_c(E, \mathbb{R})$ for measures finite on compact sets (`IsFiniteMeasureOnCompacts`), with filter functoriality, compatibility with weak convergence of probability measures, and concrete positive and negative `[Nontrivial]` witnesses on `ℝ`.
2. **Portmanteau characterizations for `TendstoInDistribution`**: open-set `liminf` and closed-set `limsup` equivalences along any countably generated filter on a Borel metric space for `AEMeasurable` random variables, and the equivalence between convergence in probability and convergence in distribution when the limit is almost surely constant.
3. **Vague–weak equivalence and tightness on $\sigma$-compact locally compact metric spaces**:
- Weak convergence of probability measures (and `TendstoInDistribution`) along an **arbitrary** filter coincides with vague convergence of the laws (via direct Urysohn cutoff approximation).
- Any sequence converging in distribution has tight laws.
- Prokhorov sequential compactness extracts a subsequence converging in distribution from any tight sequence of `AEMeasurable` random variables.
- Tightness together with vague convergence to a Borel measure `ν` proves that `ν` is a probability measure and equals the weak limit (via Riesz–Markov uniqueness); conversely, whenever the target space is non-compact, a deterministic escaping sequence is not tight, converges vaguely to the zero measure, and admits no subsequence converging in distribution.
4. **Unified summary**: `MeasureTheory.modes_of_convergence_and_tightness` packages all nine classical implications and equivalences on Mathlib's canonical carriers.

**Main declarations**

- `MeasureTheory.TendstoVaguely`, `MeasureTheory.tendstoVaguely_def`, `MeasureTheory.tendstoVaguely_iff`, `MeasureTheory.tendstoVaguely_const`, `MeasureTheory.TendstoVaguely.comp_tendsto`, `MeasureTheory.TendstoVaguely.mono_left`, `MeasureTheory.TendstoVaguely.of_tendsto_probabilityMeasure`: vague convergence of locally compactly finite measures against compactly supported continuous functions.
- `MeasureTheory.exists_nontrivial_tendstoVaguely_witness`, `MeasureTheory.exists_nontrivial_not_tendstoVaguely_witness`: concrete positive and negative `[Nontrivial]` witnesses for `TendstoVaguely`.
- `MeasureTheory.tendstoInDistribution_iff_forall_isOpen_le_liminf`, `MeasureTheory.tendstoInDistribution_iff_forall_isClosed_limsup_le`: Portmanteau open-set and closed-set equivalences for `TendstoInDistribution`.
- `MeasureTheory.tendstoInMeasure_iff_tendstoInDistribution_of_ae_const`: equivalence of convergence in probability and convergence in distribution for an almost-surely constant limit.
- `MeasureTheory.tendsto_probabilityMeasure_iff_tendstoVaguely`, `MeasureTheory.tendstoInDistribution_iff_tendstoVaguely_map`: arbitrary-filter equivalence of weak and vague convergence for probability measures on $\sigma$-compact locally compact metric spaces.
- `MeasureTheory.TendstoInDistribution.isTightMeasureSet_range_map`, `MeasureTheory.exists_subseq_tendstoInDistribution_of_isTightMeasureSet`: tightness of convergent sequences and Prokhorov sequential compactness for `AEMeasurable` random variables.
- `MeasureTheory.tendstoInDistribution_of_isTightMeasureSet_of_tendstoVaguely`, `MeasureTheory.exists_tendstoVaguely_zero_not_tendstoInDistribution_of_not_compactSpace`: tightness plus vague convergence identifies the vague limit as a probability measure and weak limit, and failure of tightness and subsequence mass conservation on every non-compact $\sigma$-compact locally compact metric space.
- `MeasureTheory.modes_of_convergence_and_tightness`: unified nine-part summary of the modes of convergence and tightness equivalences.

**Literature-linked results**

- *theorem, exact match* — Proves open- and closed-set Portmanteau characterizations, equivalence of weak and vague convergence under tightness, constant-limit equivalence with convergence in probability, and mass-escape counterexamples. (18 declarations; Prokhorov 1956; Mann & Wald 1943)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Mann & Wald 1943](https://doi.org/10.1214/aoms/1177731415), *On Stochastic Limit and Order Relationships*


### Wiener Measure, Standard Brownian Motion, and Donsker's Invariance Principles

`PaperLib.Probability.FunctionalLimit.Donsker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/Donsker.lean) · 48 public theorems · 3 definitions · 841 lines

This module synthesizes path-space Prokhorov tightness, finite-dimensional central limit convergence, countable path gluing, and continuous/almost-sure continuous mapping to establish:

1. **Wiener measure (`ProbabilityTheory.wienerMeasure`, `ProbabilityTheory.stdWienerMeasure`)**: existence and uniqueness via Prokhorov compactness of Gaussian Donsker walks and finite-dimensional convergence, with Gaussian evaluations and independent increments.
2. **Standard Brownian motion on `[0, ∞)` (`ProbabilityTheory.stdWienerInfinitePi`, `ProbabilityTheory.exists_standard_brownian_motion`)**: countable product of `stdWienerMeasure` turning `gluedWienerProcess` into a pathwise-continuous standard Brownian motion starting at `0`.
3. **Donsker's Functional Central Limit Theorem (`ProbabilityTheory.tendsto_donskerWalk_sub_mean`, `ProbabilityTheory.tendstoInDistribution_donskerWalk_sub_mean_unitIntervalRestrict`)**: weak convergence of centered normalized polygonal walks for arbitrary i.i.d. `L²` innovations to `wienerMeasure Var[X 0; P].toNNReal` and convergence in distribution to `unitIntervalRestrict`.
4. **Invariance principles for extrema, integrated area, and positive occupation time**: weak limits for discrete partial-sum maxima, minima, ranges, and maximum absolute excursions; exact `gaussianReal 0 (v / 3)` law of `ContinuousMap.unitIntegral` under `wienerMeasure v` and discrete partial-sum area limits; and Wiener almost-sure continuity and weak convergence of `ContinuousMap.posOccupation`.

**Main declarations**

- `ProbabilityTheory.existsUnique_wienerMeasure`, `ProbabilityTheory.existsUnique_isWienerMeasure`, `ProbabilityTheory.wienerMeasure`, `ProbabilityTheory.stdWienerMeasure`, `ProbabilityTheory.isWienerMeasure_wienerMeasure`, `ProbabilityTheory.eq_wienerMeasure_of_isWienerMeasure`, `ProbabilityTheory.wienerMeasure_eq_iff`, `ProbabilityTheory.map_evalFinset_wienerMeasure`, `ProbabilityTheory.coe_wienerMeasure_zero`, `ProbabilityTheory.wienerMeasure_zero`, `ProbabilityTheory.wienerMeasure_eval_zero_eq_one`, `ProbabilityTheory.ae_eval_zero_wienerMeasure`, `ProbabilityTheory.map_eval_wienerMeasure`, `ProbabilityTheory.hasLaw_eval_wienerMeasure`, `ProbabilityTheory.hasLaw_sub_eval_wienerMeasure`, `ProbabilityTheory.indepFun_sub_eval_evalFinset_wienerMeasure`.
- `ProbabilityTheory.stdWienerInfinitePi`, `ProbabilityTheory.isPreBrownianReal_gluedWienerProcess`, `ProbabilityTheory.isBrownianReal_gluedWienerProcess`, `ProbabilityTheory.hasIndepIncrements_gluedWienerProcess`, `ProbabilityTheory.hasLaw_sub_gluedWienerProcess`, `ProbabilityTheory.exists_standard_brownian_motion`.
- `ProbabilityTheory.tendsto_donskerWalk_wienerMeasure`, `ProbabilityTheory.tendsto_donskerWalk_sub_mean`, `ProbabilityTheory.tendsto_donskerWalk_sub_mean_of_variance`, `ProbabilityTheory.hasLaw_unitIntervalRestrict_stdWienerMeasure`, `ProbabilityTheory.tendstoInDistribution_donskerWalk_sub_mean_unitIntervalRestrict`, `ProbabilityTheory.tendstoInDistribution_donskerWalk_unitIntervalRestrict`.
- `ProbabilityTheory.tendsto_sup'_sum_range_wienerMeasure`, `ProbabilityTheory.tendsto_inf'_sum_range_wienerMeasure`, `ProbabilityTheory.tendsto_osc_sum_range_wienerMeasure`, `ProbabilityTheory.tendsto_sup'_abs_sum_range_wienerMeasure`, `ProbabilityTheory.map_unitIntegral_wienerMeasure`, `ProbabilityTheory.map_unitIntegral_stdWienerMeasure`, `ProbabilityTheory.tendsto_unitIntegral_donskerWalk`, `ProbabilityTheory.tendsto_mul_sqrt_inv_sum_Icc_sum_range`, `ProbabilityTheory.tendsto_rpow_three_halves_inv_sum_Icc_sum_range`, `ProbabilityTheory.ae_volume_zero_set_wienerMeasure`, `ProbabilityTheory.ae_continuousAt_posOccupation_wienerMeasure`, `ProbabilityTheory.not_ae_continuousAt_posOccupation_wienerMeasure_zero`, `ProbabilityTheory.tendsto_posOccupation_donskerWalk`, `ProbabilityTheory.tendsto_posOccupation_donskerWalk_stdWienerMeasure`, `ProbabilityTheory.exists_iid_donsker_and_path_functionals_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves existence and uniqueness of Wiener measure, standard Brownian motion construction, Donsker's invariance principle, and weak convergence of supremum, oscillation, integral, and Levy positive-occupation functionals. (48 declarations; Prokhorov 1956; Skorokhod 1956; Lévy 1940)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Lévy 1940](https://openalex.org/W1137073061), *Sur certains processus stochastiques homogènes*


### Dyadic Digit Interleaving of the Unit Interval

`PaperLib.Probability.FunctionalLimit.DyadicInterleaving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/DyadicInterleaving.lean) · 3 public theorems · 6 definitions · 664 lines

This module constructs the canonical binary digit interleaving map `MeasureTheory.dyadicSplit` from `ℝ` into `[0, 1] × [0, 1]` and proves that it is Borel measurable and pushes forward Lebesgue measure on `(0, 1)` to the product Lebesgue measure on `(0, 1) × [0, 1)`.

**Main declarations**

- `MeasureTheory.dyadicSplit`: binary digit interleaving map `ℝ → ℝ × ℝ`.
- `MeasureTheory.dyadicSplit_mem_Icc`: image containment `dyadicSplit t ∈ Set.Icc (0 : ℝ) 1 ×ˢ Set.Icc (0 : ℝ) 1`.
- `MeasureTheory.measurable_dyadicSplit`: Borel measurability of `dyadicSplit`.
- `MeasureTheory.map_dyadicSplit_volume_Ioo`: pushforward identity `(volume.restrict (Set.Ioo (0 : ℝ) 1)).map dyadicSplit = (volume.restrict (Set.Ioo (0 : ℝ) 1)).prod (volume.restrict (Set.Ico (0 : ℝ) 1))`.

**Literature-linked results**

- *theorem, close match* — Proves Borel measurability of dyadic digit interleaving and measure preservation from Lebesgue measure on (0, 1) onto product Lebesgue measure on (0, 1) x [0, 1). (3 declarations; Skorokhod 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Etemadi Maximal Inequality for Independent Partial Sums and Right-Continuous Processes

`PaperLib.Probability.FunctionalLimit.EtemadiMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/EtemadiMaximal.lean) · 16 public theorems · 3 definitions · 1,397 lines

Without assuming moment bounds or tail-probability hypotheses (unlike the Ottaviani–Skorokhod maximal inequality), partitioning the first exceedance event of independent partial sums `∑ j ∈ Finset.range k, X j` into a second-countable Borel seminormed additive commutative group at threshold `3 * α` yields Etemadi's factor-of-three maximal inequality in both `≥` and `>` forms, for `ℝ≥0∞`-valued measures and `Measure.real`, under `AEMeasurable (X k) P` (`k < m`).

**Main declarations**

- `ProbabilityTheory.measure_exists_le_norm_sum_ge_three_mul_le`, `ProbabilityTheory.measure_exists_le_norm_sum_gt_three_mul_le`, `ProbabilityTheory.measureReal_exists_le_norm_sum_ge_three_mul_le`, `ProbabilityTheory.measureReal_exists_le_norm_sum_gt_three_mul_le`: discrete Etemadi maximal inequalities.
- `ProbabilityTheory.measure_exists_mem_Icc_three_mul_lt_norm_le`, `ProbabilityTheory.measure_exists_mem_Icc_three_mul_le_norm_le_of_lt`, `ProbabilityTheory.measure_sSup_Icc_gt_three_mul_le`, `ProbabilityTheory.measureReal_exists_mem_Icc_three_mul_lt_norm_le`, `ProbabilityTheory.measureReal_exists_mem_Icc_three_mul_le_norm_le_of_lt`, `ProbabilityTheory.measureReal_sSup_Icc_gt_three_mul_le`: continuous-time Etemadi maximal inequalities for right-continuous processes with independent increments.
- `ProbabilityTheory.measure_exists_mem_Icc_three_mul_lt_norm_le_of_isCadlag`, `ProbabilityTheory.measure_sSup_Icc_gt_three_mul_le_of_isCadlag`, `ProbabilityTheory.measureReal_sSup_Icc_gt_three_mul_le_of_isCadlag`: càdlàg conveniences.
- `ProbabilityTheory.exists_iid_rademacher_etemadi_and_sharpness`, `ProbabilityTheory.exists_nonindep_etemadi_failure`, `ProbabilityTheory.exists_cadlag_step_process_etemadi`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Etemadi's factor-three maximal tail inequality for independent partial sums in Borel seminormed groups and right-continuous processes on compact intervals, with Rademacher sharpness and non-independent counterexamples. (16 declarations; Etemadi 1981)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Etemadi 1981](https://doi.org/10.1007/bf01013465), *An elementary proof of the strong law of large numbers*


### Extended Continuous Mapping Theorem on Borel Subspaces of Metric Spaces

`PaperLib.Probability.FunctionalLimit.ExtendedContinuousMapping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/ExtendedContinuousMapping.lean) · 17 public theorems · 0 definitions · 810 lines

This module establishes the Borel-subspace Extended Continuous Mapping Theorem (adapting van der Vaart and Wellner, 1996, Theorem 1.11.1) via a direct closed-set Portmanteau diagonalization argument on pseudometric and metric spaces, together with positive Gaussian shift witnesses and a sharpness counterexample separating sequential convergence along convergent sequences from pointwise convergence everywhere.

**Main declarations**

- `PaperLib.Topology.continuousOn_of_tendsto_seq_apply`, `PaperLib.Topology.continuous_of_tendsto_seq_apply`: sequential convergence `u n → x ⟹ g_n n (u n) → g x` implies `ContinuousOn g s` and `Continuous g`.
- `PaperLib.MeasureTheory.exists_isCompact_seq_ae_mem_iUnion_of_isTightMeasureSet`, `PaperLib.MeasureTheory.exists_measurableSet_isSeparable_ae_mem_of_isTightMeasureSet`: tight Borel measures concentrate almost everywhere on countable unions of compact sets (hence separable Borel sets in metric spaces).
- `PaperLib.MeasureTheory.TendstoInDistribution.comp_seq_on_subset`, `PaperLib.MeasureTheory.TendstoInDistribution.comp_seq_on_subset_of_measurable_restrict`, `PaperLib.MeasureTheory.TendstoInDistribution.comp_seq`, `PaperLib.MeasureTheory.TendstoInDistribution.comp_seq_of_measurable`: ambient-domain Extended Continuous Mapping Theorems for `TendstoInDistribution`.
- `PaperLib.MeasureTheory.TendstoInDistribution.comp_seq_subtype`, `PaperLib.MeasureTheory.TendstoInDistribution.comp_seq_subtype_of_isTightMeasureSet`: subtype-domain and tight-limit Extended Continuous Mapping Theorems for measurable maps `I_n, I : ℋ₀ → 𝒦`.
- `PaperLib.MeasureTheory.ProbabilityMeasure.tendsto_map_seq_on_subset`, `PaperLib.MeasureTheory.ProbabilityMeasure.tendsto_map_seq_on_subset_of_measurable_restrict`, `PaperLib.MeasureTheory.ProbabilityMeasure.tendsto_map_seq`, `PaperLib.MeasureTheory.ProbabilityMeasure.tendsto_map_seq_of_measurable`: Extended Continuous Mapping Theorems for `ProbabilityMeasure` pushforwards.
- `PaperLib.MeasureTheory.ProbabilityMeasure.tendstoInDistribution_gaussianReal_add_inv_succ`, `PaperLib.MeasureTheory.ProbabilityMeasure.exists_tendsto_map_seq_gaussianReal_shift`, `PaperLib.MeasureTheory.ProbabilityMeasure.exists_pointwise_tendsto_not_tendsto_map_seq`: positive Gaussian shift witness and moving-spike sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Proves the sequential extended continuous mapping theorem for tight limits concentrated on measurable subsets where deterministic maps converge uniformly on compacta, together with Gaussian shift witnesses and pointwise-only counterexamples. (17 declarations; van der Vaart & Wellner 1996; Skorokhod 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Finite-Dimensional Distribution Convergence on Index Subsets

`PaperLib.Probability.FunctionalLimit.FiniteDimensional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/FiniteDimensional.lean) · 27 public theorems · 2 definitions · 592 lines

This module develops finite-dimensional distribution (FDD) convergence `PaperLib.MeasureTheory.TendstoFDDOn` for stochastic processes indexed by a linearly ordered time set `T` and taking values in a second-countable Borel topological space `E`, restricted to a prescribed time subset `S ⊆ T` (with `PaperLib.MeasureTheory.TendstoFDD` as the specialization `S = Set.univ`). All results are proved unconditionally under standard Lean axioms:

1. **Definition and boundary API**: `PaperLib.MeasureTheory.TendstoFDDOn` requires convergence in distribution of every strictly increasing finite-time vector `(X i (t 0), ..., X i (t (k - 1)))` with `Set.range t ⊆ S` to `(Z (t 0), ..., Z (t (k - 1)))` along `l`, with empty-set and singleton characterizations (`tendstoFDDOn_empty`, `tendstoFDDOn_singleton`).
2. **Coordinate extraction and arbitrary finite tuples**: `PaperLib.MeasureTheory.TendstoFDDOn.tendstoInDistribution_eval` extracts one-dimensional marginals at any `t₀ ∈ S`, `PaperLib.MeasureTheory.TendstoFDDOn.tendstoInDistribution_pair` extracts arbitrary pairs `(t₁, t₂) ∈ S × S` (even when `t₁ = t₂` or `t₂ < t₁`), `PaperLib.MeasureTheory.TendstoFDDOn.tendstoInDistribution_tuple` handles arbitrary unordered or repeated finite tuples `t : Fin k → T` with `Set.range t ⊆ S` via `Finset.orderIsoOfFin`, and `PaperLib.MeasureTheory.tendstoFDDOn_iff_forall_tuple` and `PaperLib.MeasureTheory.tendstoFDDOn_iff_forall_finset` characterize FDD convergence via all finite tuples and all finite subsets.
3. **Functoriality and continuous mapping**: constant and almost-sure criteria (`tendstoFDDOn_const`, `TendstoFDDOn.congr`, `tendstoFDDOn_of_ae_tendsto`), monotonicity in the time subset (`mono_set`), monotonicity in the index filter (`mono_filter`), index-filter pullback (`comp_tendsto`), continuous state-space post-composition (`comp_continuous`), Mann–Wald–Rubin almost-everywhere continuous state-space post-composition (`comp_of_ae_continuousAt` and `comp_of_ae_continuousAt_eval`), and time reindexing (`tendstoFDDOn_preimage_strictMono`, `tendstoFDDOn_preimage`).
4. **Boundary separation**: `PaperLib.MeasureTheory.tendstoFDDOn_Ioi_not_tendstoFDD_univ` exhibits a deterministic process converging in `TendstoFDDOn (Set.Ioi 0)` while failing `TendstoFDD` at `t = 0`.

**Main definitions**

- `PaperLib.MeasureTheory.TendstoFDDOn`: finite-dimensional distribution convergence on a subset `S ⊆ T` of a linearly ordered time index.
- `PaperLib.MeasureTheory.TendstoFDD`: finite-dimensional distribution convergence on all of `T`.

**Main results**

- `PaperLib.MeasureTheory.tendstoFDDOn_iff`, `PaperLib.MeasureTheory.tendstoFDD_iff`, `PaperLib.MeasureTheory.tendstoFDDOn_empty`, `PaperLib.MeasureTheory.tendstoFDDOn_singleton`: characterizations and boundary cases of `TendstoFDDOn` and `TendstoFDD`.
- `PaperLib.MeasureTheory.TendstoFDDOn.tendstoInDistribution`, `PaperLib.MeasureTheory.TendstoFDDOn.aemeasurable_eval`, `PaperLib.MeasureTheory.TendstoFDDOn.aemeasurable_limit_eval`, `PaperLib.MeasureTheory.TendstoFDDOn.tendstoInDistribution_eval`, `PaperLib.MeasureTheory.TendstoFDDOn.tendstoInDistribution_pair`, `PaperLib.MeasureTheory.TendstoFDDOn.tendstoInDistribution_tuple`, `PaperLib.MeasureTheory.TendstoFDDOn.tendstoInDistribution_finset`, `PaperLib.MeasureTheory.tendstoFDDOn_iff_forall_tuple`, `PaperLib.MeasureTheory.tendstoFDD_iff_forall_tuple`, `PaperLib.MeasureTheory.tendstoFDDOn_iff_forall_finset`, `PaperLib.MeasureTheory.tendstoFDD_iff_forall_finset`: extraction of marginals, measurability, and equivalence with arbitrary-tuple and finite-subset convergence.
- `PaperLib.MeasureTheory.tendstoFDDOn_const`, `PaperLib.MeasureTheory.TendstoFDDOn.congr`, `PaperLib.MeasureTheory.tendstoFDDOn_of_ae_tendsto`, `PaperLib.MeasureTheory.TendstoFDDOn.mono_set`, `PaperLib.MeasureTheory.TendstoFDDOn.mono_filter`, `PaperLib.MeasureTheory.TendstoFDDOn.comp_tendsto`, `PaperLib.MeasureTheory.TendstoFDDOn.comp_continuous`, `PaperLib.MeasureTheory.TendstoFDDOn.comp_of_ae_continuousAt`, `PaperLib.MeasureTheory.TendstoFDDOn.comp_of_ae_continuousAt_eval`, `PaperLib.MeasureTheory.tendstoFDDOn_preimage_strictMono`, `PaperLib.MeasureTheory.tendstoFDDOn_preimage`: invariance, functoriality, continuous and a.e.-continuous mapping theorems, and time reindexing.
- `PaperLib.MeasureTheory.tendstoFDDOn_Ioi_not_tendstoFDD_univ`: boundary separation between `TendstoFDDOn (Set.Ioi (0 : ℝ))` and `TendstoFDD` on `ℝ`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Half-Line Step Paths and the i.i.d. $L^2$ Donsker Functional Central Limit Theorem

`PaperLib.Probability.FunctionalLimit.HalfLineDonsker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/HalfLineDonsker.lean) · 21 public theorems · 3 definitions · 800 lines

This module builds half-line càdlàg partial-sum paths on $D([0, \infty), \mathbb{R})$ (`SkorokhodSpace ℝ`) and proves the half-line i.i.d. $L^2$ Donsker invariance principle together with active non-vacuity and sharpness witnesses:

1. **Half-line step paths and i.i.d. $L^2$ Donsker FCLT**: `isCadlag_nat_of_monotone_isRightContinuous`, `cadlagStepPath`, `cadlagFloorSumPath`, `cadlagFloorLinearDriftPath`, their measurability and a.e.-measurability properties, and convergence in distribution to `SkorokhodSpace.ofContinuous ∘ gluedWienerPath` in both centered floor-sum and linear-drift forms.
2. **Active non-vacuity and sharpness witnesses**: i.i.d. Rademacher Donsker FCLT and deterministic discontinuous step-path / time-change witness (`exists_halfLine_iid_donsker_witness`), together with non-convergence sharpness counterexamples for non-centered drift (`μ ≠ P[X 0]`) and degenerate variance (`σ = 0`) (`exists_halfLine_donsker_nonconvergence_witness`).

**Main declarations**

- `ProbabilityTheory.isCadlag_nat_of_monotone_isRightContinuous`, `ProbabilityTheory.isCadlag_cadlagStepPath`, `ProbabilityTheory.cadlagStepPath`, `ProbabilityTheory.measurable_cadlagStepPath_of_fun`, `ProbabilityTheory.measurable_cadlagStepPath`, `ProbabilityTheory.aemeasurable_cadlagStepPath`
- `ProbabilityTheory.cadlagFloorSumPath`, `ProbabilityTheory.cadlagFloorLinearDriftPath`, `ProbabilityTheory.tendstoInDistribution_cadlagFloorSumPath_of_iid`, `ProbabilityTheory.tendstoInDistribution_cadlagFloorLinearDriftPath_of_iid`
- `ProbabilityTheory.exists_halfLine_iid_donsker_witness`, `ProbabilityTheory.exists_halfLine_donsker_nonconvergence_witness`

**Literature-linked results**

- *theorem, exact match* — Proves Skorokhod Borel measurability of rescaled step paths and establishes the half-line i.i.d. L2 Donsker functional central limit theorem. (21 declarations; Skorokhod 1956; Prokhorov 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


### Tightness, Prokhorov–Bosq Weak Convergence, and Empirical Nuclear LLN in Hilbert Spaces

`PaperLib.Probability.FunctionalLimit.HilbertTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/HilbertTightness.lean) · 13 public theorems · 4 definitions · 1,201 lines

Flags: 1 formalization caveat

This module develops tightness characterizations, weak convergence via one-dimensional projections, Gaussian trace-class continuity, and the strong law of large numbers for empirical covariance operators in nuclear norm on separable real Hilbert spaces:

1. **Suquet–Bosq tightness characterization**: `MeasureTheory.isTightMeasureSet_hilbert_iff_of_hilbertBasis` and its `ℕ`-indexed specialization `MeasureTheory.isTightMeasureSet_hilbert_iff_nat`, together with the finite-projection Parseval identity `MeasureTheory.hilbertBasis_sub_proj_norm_sq` and an explicit incomplete-orthonormal counterexample `MeasureTheory.exists_incomplete_orthonormal_not_isTightMeasureSet_l2Nat`.
2. **Second-moment tightness criterion**: `MeasureTheory.isTightMeasureSet_hilbert_of_secondMoment_and_tail` reduces tightness to uniform bounds on `∫ ‖x‖ ^ 2 ∂μ` and tail projection second moments.
3. **Lévy and Prokhorov–Bosq weak convergence**: `MeasureTheory.tendsto_probabilityMeasure_hilbert_of_isTightMeasureSet_of_tendsto_charFun`, `MeasureTheory.tendsto_probabilityMeasure_hilbert_of_isTightMeasureSet_of_tendsto_inner`, and `MeasureTheory.tendstoInDistribution_hilbert_of_isTightMeasureSet`.
4. **Continuity of Hilbert-space Gaussian laws**: `ProbabilityTheory.tendsto_hilbertGaussian_of_tendsto_nuclear` proves weak convergence of `hilbertGaussian (m n) (C n).toContinuousLinearMap` from convergence of means in `H` and positive covariances in `TauCeti.NuclearOperator ℝ H H`.
5. **Empirical covariance strong law in nuclear norm**: `ProbabilityTheory.empiricalCovarianceNuclear` and `ProbabilityTheory.tendsto_empiricalCovariance_nuclear` establish almost-sure convergence of centered sample covariance operators in projective nuclear norm to `centeredCovarianceOperator (P.map (X 0))`.

**Main declarations**

- `MeasureTheory.hilbertBasis_sub_proj_norm_sq`, `MeasureTheory.isTightMeasureSet_hilbert_iff_of_hilbertBasis`, `MeasureTheory.isTightMeasureSet_hilbert_iff_nat`, `MeasureTheory.exists_incomplete_orthonormal_not_isTightMeasureSet_l2Nat`.
- `MeasureTheory.isTightMeasureSet_hilbert_of_secondMoment_and_tail`.
- `MeasureTheory.tendsto_probabilityMeasure_hilbert_of_isTightMeasureSet_of_tendsto_charFun`, `MeasureTheory.tendsto_probabilityMeasure_hilbert_of_isTightMeasureSet_of_tendsto_inner`, `MeasureTheory.tendstoInDistribution_hilbert_of_isTightMeasureSet`.
- `ProbabilityTheory.tendsto_hilbertGaussian_of_tendsto_nuclear`.
- `ProbabilityTheory.empiricalCovarianceNuclear`, `ProbabilityTheory.empiricalCovarianceNuclear_def`, `ProbabilityTheory.toContinuousLinearMap_empiricalCovarianceNuclear_apply`, `ProbabilityTheory.empiricalCovarianceNuclear_eq_sub`, `ProbabilityTheory.tendsto_empiricalCovariance_nuclear`.

**Literature-linked results**

- *theorem, exact match* — Proves orthonormal-tail tightness characterizations on separable Hilbert spaces, weak convergence via characteristic functions and scalar projections, nuclear-norm Gaussian continuity, and strong consistency of empirical covariance operators. (13 declarations; Prokhorov 1956; Dauxois, Pousse & Romain 1982)

**Sources**: [Bosq 2000](https://doi.org/10.1007/978-1-4612-1154-9), *Linear Processes in Function Spaces*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Dauxois, Pousse & Romain 1982](https://doi.org/10.1016/0047-259x(82)90088-4), *Asymptotic theory for the principal component analysis of a vector random function: Some applications to statistical inference*


### Truncation Weak Convergence and Infinite Weighted Chi-Square Sums

`PaperLib.Probability.FunctionalLimit.L2Approx` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/L2Approx.lean) · 16 public theorems · 3 definitions · 906 lines

This module develops two general $L^2$-approximation tools for weak convergence and infinite-dimensional Gaussian quadratic forms:

1. **Billingsley truncation weak convergence (`namespace MeasureTheory`)**:
- `MeasureTheory.tendstoInDistribution_of_truncation`: if approximating families `Y k i` converge in distribution along `l` to `W k` for every truncation parameter `k`, `W k` converges in distribution along a nontrivial filter `l'` to `Z`, and the metric tail probability `(P i).real {ω | δ ≤ dist (Y k i ω) (X i ω)}` becomes arbitrarily small eventually in `l'` and then eventually in `l`, then `X i` converges in distribution along `l` to `Z`.
- `MeasureTheory.tendstoInDistribution_of_integral_dist_sq_tendsto` and `MeasureTheory.tendstoInDistribution_of_eLpNorm_sq_tendsto`: $L^2$ mean-square and `eLpNorm` versions via Markov's inequality.
- `MeasureTheory.tendstoInDistribution_of_tendstoInMeasure_properSpace`: convergence in probability on a proper pseudometric space implies convergence in distribution along an arbitrary filter (without requiring countable generation of the index filter, such as `Finset ι`).
2. **Infinite weighted centered chi-square sums (`namespace ProbabilityTheory`)**:
- `ProbabilityTheory.gaussianWeightedChiSqSum`: the $L^2$ series `∑' i : ι, w i * ((ω i) ^ 2 - 1)` on the uncountable product probability space `Measure.infinitePi fun _ : ι ↦ gaussianReal 0 1` for an arbitrary index type `ι : Type*`.
- Zero mean, exact second moment `2 * ∑' i, w i ^ 2`, $L^2$ convergence of finite partial sums, convergence in distribution of finite partial sums along `atTop : Filter (Finset ι)`, and agreement with finite sums for finitely supported or finite-type weights.
3. **Concrete witnesses**:
- `ProbabilityTheory.gaussianWeightedChiSqSum_geom_witness`: geometric weights `w n = 2⁻¹ ^ n` yield mean `0` and second moment `8 / 3`.
- `ProbabilityTheory.not_summable_sq_divergent_gaussianChiSq_witness`: unit weights `w n = 1` fail $\ell^2$ summability with diverging partial-sum variance `2 * N`.

**Main declarations**

- `MeasureTheory.tendstoInDistribution_of_truncation`, `MeasureTheory.tendstoInDistribution_of_integral_dist_sq_tendsto`, `MeasureTheory.tendstoInDistribution_of_eLpNorm_sq_tendsto`, `MeasureTheory.tendstoInDistribution_of_tendstoInMeasure_properSpace`.
- `ProbabilityTheory.memLp_two_centeredGaussianSq`, `ProbabilityTheory.gaussianWeightedChiSqSum`, `ProbabilityTheory.gaussianWeightedChiSqSum_def`, `ProbabilityTheory.memLp_two_gaussianWeightedChiSqSum`, `ProbabilityTheory.integral_gaussianWeightedChiSqSum`, `ProbabilityTheory.integral_gaussianWeightedChiSqSum_sq`, `ProbabilityTheory.tendsto_finset_sum_gaussianWeightedChiSqSum_L2`, `ProbabilityTheory.integral_finset_sum_sub_gaussianWeightedChiSqSum_sq`, `ProbabilityTheory.tendstoInDistribution_finset_sum_gaussianWeightedChiSqSum`, `ProbabilityTheory.gaussianWeightedChiSqSum_trunc`, `ProbabilityTheory.gaussianWeightedChiSqSum_fintype`.
- `ProbabilityTheory.gaussianWeightedChiSqSum_geom_witness`, `ProbabilityTheory.not_summable_sq_divergent_gaussianChiSq_witness`.

**Literature-linked results**

- *theorem, close match* — Proves Billingsley's truncation weak-convergence theorem, L2 approximation transfer to convergence in distribution, and L2 and distributional convergence of truncated Gaussian weighted chi-square series. (16 declarations; Prokhorov 1956; Mann & Wald 1943)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bosq 2000](https://doi.org/10.1007/978-1-4612-1154-9), *Linear Processes in Function Spaces*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Mann & Wald 1943](https://doi.org/10.1214/aoms/1177731415), *On Stochastic Limit and Order Relationships*


### Triangular-Array Prokhorov–Lindeberg Functional Central Limit Theorem

`PaperLib.Probability.FunctionalLimit.LindebergDonsker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/LindebergDonsker.lean) · 15 public theorems · 5 definitions · 926 lines

Extends Donsker's functional central limit theorem to equal-step broken-line paths of row-dependent real triangular arrays satisfying the Lindeberg condition: monotone uniform convergence on `unitInterval`, active-entry `brokenLine` API, `IsLindebergArray` closure, finite-dimensional convergence, path-space tightness, and convergence to `ProbabilityTheory.wienerMeasure v`.

**Main declarations**

- `Filter.tendstoUniformly_unitInterval_of_monotone`, `ProbabilityTheory.tendstoUniformly_sum_range_floor_integral_sq`, `ProbabilityTheory.brokenLine_congr`, `ProbabilityTheory.brokenLine_const`, `ProbabilityTheory.norm_brokenLine_const`, `ProbabilityTheory.measurable_brokenLine_of_lt`, `ProbabilityTheory.aemeasurable_brokenLine_of_lt`, `ProbabilityTheory.IsLindebergArray.bdd_mul`, `ProbabilityTheory.IsLindebergArray.shift`, `ProbabilityTheory.tendsto_map_evalFinset_brokenLine_of_isLindebergArray`, `ProbabilityTheory.tendstoInDistribution_evalFinset_of_isLindebergArray`, `ProbabilityTheory.forall_modulusOfContinuity_brokenLine_le_of_isLindebergArray`, `ProbabilityTheory.isTightMeasureSet_range_map_brokenLine_of_isLindebergArray`, `ProbabilityTheory.tendsto_brokenLine_wienerMeasure_of_isLindebergArray`, `ProbabilityTheory.tendstoInDistribution_brokenLine_of_isLindebergArray`.

**Literature-linked results**

- *theorem, exact match* — Proves uniform monotone convergence on [0, 1], Lindeberg-array stability, finite-dimensional Gaussian convergence, path-space tightness, and the triangular-array Lindeberg-Donsker invariance principle. (15 declarations; Prokhorov 1956; McLeish 1974)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [McLeish 1974](https://doi.org/10.1214/aop/1176996608), *Dependent Central Limit Theorems and Invariance Principles*


### Vertex Extrema of Broken-Line Paths and Marginal Convergence of Donsker Walks

`PaperLib.Probability.FunctionalLimit.MarginalConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/MarginalConvergence.lean) · 12 public theorems · 4 definitions · 858 lines

This module establishes two pillars connecting discrete partial sums to continuous-path functionals and finite-dimensional Gaussian marginals on `unitInterval`:

1. **Exact deterministic vertex-extrema identities (`supVal_brokenLine`, `infVal_brokenLine`, `norm_brokenLine_eq_sup'_abs`, `oscVal_brokenLine`)**: for every sequence `x : ℕ → ℝ` and step count `1 ≤ n`, piecewise affine convexity of `brokenLine n x` on `[k / n, (k + 1) / n]` together with exact node interpolation at `k / n` (`0 ≤ k ≤ n`) identifies the continuous-path maximum, minimum, uniform norm, and oscillation identically with the discrete partial-sum extrema over `k ∈ Finset.range (n + 1)`, together with scaled `donskerWalk` forms.
2. **Finite-dimensional convergence of normalized broken-line walks (`tendsto_map_evalFinset_donskerWalk`, `tendsto_map_evalFinset_donskerWalk_of_variance`, `tendstoInDistribution_evalFinset_donskerWalk`)**: for mutually independent, identically distributed centered `L²` real random variables `X : ℕ → Ω → ℝ`, the finite-dimensional marginal laws `P.map (ContinuousMap.evalFinset J ∘ donskerWalk n X)` converge weakly in `ProbabilityMeasure (J → ℝ)` to `wienerFDD Var[X 0; P].toNNReal J` for every `J : Finset unitInterval`. The proof combines fractional-step remainder negligibility via `tendstoInMeasure_maxNormDivSqrt`, Slutsky's theorem on `EuclideanSpace ℝ J`, summation by parts into disjoint index blocks, one-dimensional central limit convergence of scaled block sums, and Lévy's characteristic-function convergence theorem.

**Main declarations**

- `ProbabilityTheory.supVal_brokenLine`, `ProbabilityTheory.infVal_brokenLine`, `ProbabilityTheory.norm_brokenLine_eq_sup'_abs`, `ProbabilityTheory.oscVal_brokenLine`.
- `ProbabilityTheory.supVal_donskerWalk`, `ProbabilityTheory.infVal_donskerWalk`, `ProbabilityTheory.norm_donskerWalk_eq_mul_sup'_abs`, `ProbabilityTheory.oscVal_donskerWalk`.
- `ProbabilityTheory.tendsto_map_evalFinset_donskerWalk`, `ProbabilityTheory.tendsto_map_evalFinset_donskerWalk_of_variance`, `ProbabilityTheory.tendstoInDistribution_evalFinset_donskerWalk`, `ProbabilityTheory.exists_iid_tendsto_evalFinset_donskerWalk_and_brokenLine_extrema`.

**Literature-linked results**

- *theorem, exact match* — Proves exact identities equating pathwise supremum, infimum, norm, and oscillation of broken-line and Donsker walks to discrete partial-sum extrema, together with finite-dimensional Wiener convergence. (12 declarations; Prokhorov 1956; Skorokhod 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Predictable Quadratic Variation, Bounded-Jump Quartic Inequality, and Gaussian Limit Realization

`PaperLib.Probability.FunctionalLimit.MartingaleFCLT.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/MartingaleFCLT/Basic.lean) · 20 public theorems · 3 definitions · 1,478 lines

Foundational definitions and preliminary lemmas supporting Touati's multivariate martingale functional central limit theorem (Touati 1992, *Theory Probab. Appl.* 36(4), Theorem 1 part 2):

1. **Matrix predictable quadratic variation and conditional Lindeberg sum** (`PaperLib.ProbabilityTheory.predictableQuadVarMatrix`, `PaperLib.ProbabilityTheory.condLindebergSum`), with definitional unfoldings, zero/succ recursions, symmetry, and a.e. positive semidefiniteness of increments (`PaperLib.ProbabilityTheory.posSemidef_sub_predictableQuadVarMatrix_ae`).
2. **Càdlàg and measurable rescaled martingale paths** (`PaperLib.ProbabilityTheory.isCadlag_comp_monotone_rightContinuous`, `PaperLib.ProbabilityTheory.rescaledMartingalePath`, `PaperLib.ProbabilityTheory.measurable_rescaledMartingalePath`) in `SkorokhodSpace (EuclideanSpace ℝ (Fin d))`.
3. **Quartic maximal inequality for bounded-jump martingale differences** (`PaperLib.ProbabilityTheory.integral_sq_partialSups_sq_le_of_bdd_jump`, `PaperLib.ProbabilityTheory.measureReal_exists_le_abs_sum_ge_le_of_bdd_jump`).
4. **Continuous centered Gaussian limit process realization** (`PaperLib.ProbabilityTheory.exists_continuous_centered_gaussianProcess`) for covariance $V_{s \wedge t}$ with continuous covariance and positive semidefinite increments.

**Main declarations**

- `PaperLib.ProbabilityTheory.predictableQuadVarMatrix`: matrix predictable quadratic variation $\langle M \rangle_m$, with `_def`, `_apply`, `_zero`, `_succ`, symmetry, and a.e. positive semidefiniteness of increments.
- `PaperLib.ProbabilityTheory.condLindebergSum`: matrix-rescaled conditional Lindeberg sum, with `_def`, `_zero`, `_succ`, and a.e. nonnegativity.
- `PaperLib.ProbabilityTheory.isCadlag_comp_monotone_rightContinuous`, `PaperLib.ProbabilityTheory.isCadlag_comp_monotone_rightContinuous_mul`, `PaperLib.ProbabilityTheory.rescaledMartingalePath`, `PaperLib.ProbabilityTheory.measurable_rescaledMartingalePath`: càdlàg and measurable rescaled paths in `SkorokhodSpace (EuclideanSpace ℝ (Fin d))`.
- `PaperLib.ProbabilityTheory.integral_sq_partialSups_sq_le_of_bdd_jump`, `PaperLib.ProbabilityTheory.measureReal_exists_le_abs_sum_ge_le_of_bdd_jump`: quartic maximal inequality and Markov tail bound for bounded-jump martingale difference sequences.
- `PaperLib.ProbabilityTheory.posSemidef_sub_of_tendsto_predictableQuadVar`, `PaperLib.ProbabilityTheory.exists_continuous_centered_gaussianProcess`: positive semidefiniteness of limit increments and continuous centered Gaussian process realization for $V_{s \wedge t}$.

**Literature-linked results**

- *theorem, close match* — Proves positive-semidefiniteness of predictable quadratic variation increments, bounded-jump quartic maximal inequalities, and realization of continuous centered multivariate Gaussian limit processes. (20 declarations; McLeish 1974; Helland 1982)

**Sources**: [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [McLeish 1974](https://doi.org/10.1214/aop/1176996608), *Dependent Central Limit Theorems and Invariance Principles*; [Helland 1982](https://openalex.org/W2357029327), *Central Limit Theorems for Martingales with Discrete or Continuous Time*


### Multivariate Martingale Functional Central Limit Theorem (Deterministic Covariance)

`PaperLib.Probability.FunctionalLimit.MartingaleFCLT.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/MartingaleFCLT/Convergence.lean) · 2 public theorems · 1 definitions · 670 lines

Combines finite-dimensional Gaussian convergence (`FDD`), compact-interval grid-interpolation tightness (`Tightness`), Prokhorov–Billingsley convergence on compact intervals, and half-line truncation reduction (`AdditiveReduction`) to establish the deterministic continuous covariance specialization of **Touati's (1992) Multivariate Martingale Functional Central Limit Theorem** (Theorem 1 part 2, where Touati treats general random mixture-of-Brownian-motions limits) in the half-line Skorokhod space `SkorokhodSpace (EuclideanSpace ℝ (Fin d))` under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.tendstoInDistribution_rescaledMartingalePath_of_isGaussianProcess`: functional central limit theorem in `SkorokhodSpace (EuclideanSpace ℝ (Fin d))` under `(H1)`, `(H2)`, and `Continuous Vlim` toward a given continuous centered Gaussian process `G` with covariance `Vlim (min s t)`.
- `PaperLib.ProbabilityTheory.tendstoInDistribution_martingale_fclt`: deterministic continuous covariance specialization of Touati's (1992) multivariate martingale functional central limit theorem (deriving `Vlim 0 = 0` from `τ 0 = 0` and `(H1)` and constructing the continuous centered Gaussian limit process `G` from `Vlim`).

**Literature-linked results**

- *theorem, exact match* — Proves the deterministic continuous covariance specialization of Touati's multivariate martingale functional central limit theorem on half-line Skorokhod space from predictable quadratic variation convergence, the conditional Lindeberg condition, and continuous covariance. (2 declarations; Touati 1992; McLeish 1974; Helland 1982)

**Sources**: [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Touati 1992](https://doi.org/10.1137/1136090), *On the Functional Convergence in Distribution of Sequences of Semimartingales to a Mixture of Brownian Motions*; [McLeish 1974](https://doi.org/10.1214/aop/1176996608), *Dependent Central Limit Theorems and Invariance Principles*; [Helland 1982](https://openalex.org/W2357029327), *Central Limit Theorems for Martingales with Discrete or Continuous Time*


### Donsker's Invariance Principle for the Rademacher Random Walk

`PaperLib.Probability.FunctionalLimit.MartingaleFCLT.Donsker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/MartingaleFCLT/Donsker.lean) · 1 public theorems · 0 definitions · 306 lines

Specializes Touati's multivariate martingale functional central limit theorem (`PaperLib.ProbabilityTheory.tendstoInDistribution_martingale_fclt`) to the one-dimensional symmetric Rademacher random walk on `(ℕ → ℝ, Measure.infinitePi fun _ : ℕ ↦ rademacherMeasure)`, establishing Donsker's invariance principle in `SkorokhodSpace (EuclideanSpace ℝ (Fin 1))` under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.tendstoInDistribution_rademacherWalk_martingaleFCLT`: Donsker's invariance principle for the rescaled 1D i.i.d. Rademacher random walk.

**Literature-linked results**

- *theorem, exact match* — Specializes Touati's multivariate martingale functional central limit theorem to the 1D i.i.d. Rademacher random walk to obtain Donsker's invariance principle in half-line Skorokhod space. (1 declaration; Touati 1992)

**Sources**: [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Touati 1992](https://doi.org/10.1137/1136090), *On the Functional Convergence in Distribution of Sequences of Semimartingales to a Mixture of Brownian Motions*


### Finite-Dimensional Multivariate Gaussian Convergence for Rescaled Martingales

`PaperLib.Probability.FunctionalLimit.MartingaleFCLT.FDD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/MartingaleFCLT/FDD.lean) · 1 public theorems · 0 definitions · 905 lines

Proves finite-dimensional convergence (`PaperLib.ProbabilityTheory.tendstoInDistribution_evalFinset_rescaledMartingale`) of `rescaledMartingalePath (V n) M τ` to any centered Gaussian process `G` with covariance `E[G_s a * G_t b] = Vlim (min s t) a b` under Touati's hypotheses (H1) and (H2), via the Cramér–Wold device and the univariate conditional Lindeberg martingale difference array CLT.

**Main declarations**

- `PaperLib.ProbabilityTheory.tendstoInDistribution_evalFinset_rescaledMartingale`: convergence in distribution of all finite-dimensional marginals of `rescaledMartingalePath (V n) M τ` to `G`.

**Literature-linked results**

- *theorem, exact match* — Proves finite-dimensional convergence in distribution of rescaled multivariate martingale paths to centered Gaussian processes with prescribed covariance. (1 declaration; Touati 1992; McLeish 1974)

**Sources**: [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Touati 1992](https://doi.org/10.1137/1136090), *On the Functional Convergence in Distribution of Sequences of Semimartingales to a Mixture of Brownian Motions*; [McLeish 1974](https://doi.org/10.1214/aop/1176996608), *Dependent Central Limit Theorems and Invariance Principles*


### Tightness and Continuous Grid Approximation for Rescaled Martingales

`PaperLib.Probability.FunctionalLimit.MartingaleFCLT.Tightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/MartingaleFCLT/Tightness.lean) · 4 public theorems · 1 definitions · 1,267 lines

Flags: 1 formalization caveat

Establishes compact-interval path tightness (`PaperLib.ProbabilityTheory.tightness_rescaledMartingale_Icc`) and continuous piecewise-linear grid interpolation estimates (`PaperLib.ProbabilityTheory.gridInterpIcc`) for rescaled discrete-time martingales via truncated martingale differences and the stopped-QV bounded-jump quartic maximal inequality.

**Main declarations**

- `PaperLib.ProbabilityTheory.gridInterpIcc`, `PaperLib.ProbabilityTheory.gridInterpIcc_apply_zero`, `PaperLib.ProbabilityTheory.dist_gridInterpIcc_le`: piecewise-linear grid interpolation on `[0, N]` and uniform cell-excursion bound.
- `PaperLib.ProbabilityTheory.tightness_rescaledMartingale_Icc`: uniform modulus-of-continuity tail bound on `[0, N]` (`1 ≤ N`) for `rescaledMartingalePath (V n) M τ`.

**Literature-linked results**

- *theorem, exact match* — Proves uniform grid-interpolation error bounds and compact-interval path tightness for rescaled discrete-time martingales. (4 declarations; Touati 1992; McLeish 1974; Helland 1982)

**Sources**: [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Touati 1992](https://doi.org/10.1137/1136090), *On the Functional Convergence in Distribution of Sequences of Semimartingales to a Mixture of Brownian Motions*; [McLeish 1974](https://doi.org/10.1214/aop/1176996608), *Dependent Central Limit Theorems and Invariance Principles*; [Helland 1982](https://openalex.org/W2357029327), *Central Limit Theorems for Martingales with Discrete or Continuous Time*


### Multivariate Bounded-Increment Martingale Functional Central Limit Theorem

`PaperLib.Probability.FunctionalLimit.MartingaleInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/MartingaleInvariance.lean) · 11 public theorems · 2 definitions · 1,203 lines

This module proves the multivariate bounded-increment martingale functional central limit theorem (Brown 1971; Helland 1982) together with single-time and finite-dimensional floor-indexed partial-sum invariance principles on `C(unitInterval, EuclideanSpace ℝ (Fin d))` in `namespace PaperLib.ProbabilityTheory`:

1. **Single-time floor-indexed partial-sum convergence (`tendsto_floorSum_multivariateGaussian_of_martingaleDiff`, `tendsto_floorSum_multivariateGaussian_of_ae_cesaro_cov`, `tendsto_floorSum_sub_multivariateGaussian_of_ae_cesaro_cov`)**: under uniformly almost-surely bounded adapted martingale differences whose Cesàro conditional covariances converge in probability (or almost surely) to `S`, normalized floor-indexed partial sums `(√n)⁻¹ • ∑_{j < ⌊n * t⌋₊} Δ_j` converge weakly to `multivariateGaussian 0 (t • S)` for `t ≥ 0` and remain invariant under `O(1 / √n)` almost-surely bounded remainder perturbations.
2. **Finite-dimensional floor-indexed convergence (`tendsto_evalFinset_floorSum_multivariateWienerMeasure_of_martingaleDiff`, `tendsto_evalFinset_floorSum_multivariateWienerMeasure_of_ae_cesaro_cov`, `tendsto_evalFinset_floorSum_sub_multivariateWienerMeasure_of_martingaleDiff`, `tendsto_evalFinset_floorSum_sub_multivariateWienerMeasure_of_ae_cesaro_cov`)**: joint convergence over any finite `I : Finset unitInterval` to the finite-dimensional marginal of `PaperLib.ProbabilityTheory.multivariateWienerMeasure S hS`.
3. **Path-space tightness and invariance principle (`isTightMeasureSet_range_map_donskerWalk_of_martingaleDiff`, `tendsto_donskerWalk_multivariateWienerMeasure_of_martingaleDiff`, `tendsto_donskerWalk_multivariateWienerMeasure_of_ae_cesaro_cov`)**: combining Doob–Burkholder fourth-moment modulus tightness on grid blocks with Cramér–Wold finite-dimensional convergence yields weak convergence of `donskerWalk n Δ` to `PaperLib.ProbabilityTheory.multivariateWienerMeasure S hS`, complemented by sharpness counterexamples.

**Main results**

- `PaperLib.ProbabilityTheory.tendsto_floorSum_multivariateGaussian_of_martingaleDiff`, `PaperLib.ProbabilityTheory.tendsto_floorSum_multivariateGaussian_of_ae_cesaro_cov`, `PaperLib.ProbabilityTheory.tendsto_floorSum_sub_multivariateGaussian_of_ae_cesaro_cov`.
- In `PaperLib.ProbabilityTheory`: `tendsto_evalFinset_floorSum_multivariateWienerMeasure_of_martingaleDiff`, `tendsto_evalFinset_floorSum_multivariateWienerMeasure_of_ae_cesaro_cov`, `tendsto_evalFinset_floorSum_sub_multivariateWienerMeasure_of_martingaleDiff`, `tendsto_evalFinset_floorSum_sub_multivariateWienerMeasure_of_ae_cesaro_cov`.
- `PaperLib.ProbabilityTheory.isTightMeasureSet_range_map_donskerWalk_of_martingaleDiff`, `PaperLib.ProbabilityTheory.tendsto_donskerWalk_multivariateWienerMeasure_of_martingaleDiff`, `PaperLib.ProbabilityTheory.tendsto_donskerWalk_multivariateWienerMeasure_of_ae_cesaro_cov`, `PaperLib.ProbabilityTheory.not_posDef_zero_smul_and_exists_not_tight_without_condExp_zero`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for multivariate bounded-increment martingale functional central limit theorems on Skorokhod and Wiener path spaces. (11 declarations; Brown 1971; Helland 1982; Kipnis & Varadhan 1986)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Brown 1971](https://doi.org/10.1214/aoms/1177693494), *Martingale Central Limit Theorems*; [Helland 1982](https://openalex.org/W2357029327), *Central Limit Theorems for Martingales with Discrete or Continuous Time*; [Kipnis & Varadhan 1986](https://doi.org/10.1007/bf01210789), *Central limit theorem for additive functionals of reversible Markov processes and applications to simple exclusions*


### Ottaviani–Skorokhod Maximal Inequality and Innovation Negligibility

`PaperLib.Probability.FunctionalLimit.MaximalInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/MaximalInequality.lean) · 16 public theorems · 1 definitions · 524 lines

Flags: 1 formalization caveat

Partitioning the maximal exceedance event of independent random elements `X : ℕ → Ω → G` into a second-countable Borel seminormed additive commutative group by first passage time yields the two-threshold Ottaviani–Skorokhod maximal inequality in multiplicative `ℝ≥0∞`, divided `Measure.real`, and symmetric `2 * α` forms under `AEMeasurable (X k) P` (`k < m`). Specializing to centered `L²` real random variables via Chebyshev's inequality gives the Chebyshev–Ottaviani variance maximal bound. We also define `ProbabilityTheory.maxNormDivSqrt` and prove its convergence to `0` in probability for identically distributed `L²` innovations without independence, together with a standard Gaussian i.i.d. witness on `ℕ → ℝ`.

**Main declarations**

- `ProbabilityTheory.mul_measure_exists_le_norm_sum_ge_le_ottaviani`, `ProbabilityTheory.measureReal_exists_le_norm_sum_ge_le_ottaviani`, `ProbabilityTheory.measure_exists_le_norm_sum_ge_two_mul_le`, `ProbabilityTheory.measureReal_exists_le_norm_sum_ge_two_mul_le`: Ottaviani–Skorokhod maximal inequalities.
- `ProbabilityTheory.measure_exists_le_abs_sum_ge_le_two_mul_of_variance`, `ProbabilityTheory.measureReal_exists_le_abs_sum_ge_le_two_mul_of_variance`: Chebyshev–Ottaviani variance maximal inequalities.
- `ProbabilityTheory.maxNormDivSqrt`, `ProbabilityTheory.tendsto_measure_exists_lt_norm_ge_mul_sqrt`, `ProbabilityTheory.tendstoInMeasure_maxNormDivSqrt`, `ProbabilityTheory.exists_iid_unit_variance_ottaviani_and_tendstoInMeasure`.

**Literature-linked results**

- *theorem, exact match* — Proves two-threshold and variance-controlled Ottaviani-Skorokhod maximal inequalities for independent sums and convergence in probability of the scaled maximum innovation under finite second moments. (16 declarations; Skorokhod 1956; Prokhorov 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


### Metric Approximation Criteria and Unit Bounded-Lipschitz Testing for Weak Convergence

`PaperLib.Probability.FunctionalLimit.MetricApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/MetricApproximation.lean) · 11 public theorems · 2 definitions · 701 lines

This module establishes two reusable metric criteria for weak convergence of probability measures and convergence in distribution (`MeasureTheory.TendstoInDistribution`) on Borel metric and pseudometric spaces:

1. **Billingsley's Uniform Metric Approximation Criterion (Varying Probability Spaces)**: if $X_n : \Omega_n \to E$ and $X : \Omega \to E$ can be approximated for every $\varepsilon > 0$ by random variables $X_n^\varepsilon : \Omega_n \to E$ and $X^\varepsilon : \Omega \to E$ such that $d(X_n, X_n^\varepsilon) \le \varepsilon$ almost surely (eventually in $n$), $d(X, X^\varepsilon) \le \varepsilon$ almost surely, and $X_n^\varepsilon \Rightarrow X^\varepsilon$, then $X_n \Rightarrow X$. Both the varying-probability-space and single-space forms are provided (`MeasureTheory.tendstoInDistribution_of_forall_pos_approx`, `MeasureTheory.tendstoInDistribution_of_forall_pos_approx_same`).
2. **Unit Bounded-Lipschitz ($\mathrm{BL}_1$) Testing Equivalence and Product Factorization**: defining `MeasureTheory.IsBoundedLipschitzOne` ($\|f\|_\infty \le 1$ and $\mathrm{Lip}_1(f)$), weak convergence of probability measures along any countably generated filter on a Borel pseudometric space is equivalent to convergence of integrals against all $f \in \mathrm{BL}_1(E)$ (`MeasureTheory.tendsto_probabilityMeasure_iff_forall_isBoundedLipschitzOne`). Moreover, on any Borel pseudometric space (`[OpensMeasurableSpace E]`), convergence of product expectations $\mathbb{E}[f_1(Y_n) f_2(Z_n)] \to \mathbb{E}[f_1(Y)] \mathbb{E}[f_2(Z)]$ holds for all $f_1, f_2 \in C_b(E)$ if and only if it holds for all $f_1, f_2 \in \mathrm{BL}_1(E)$ (`MeasureTheory.forall_tendsto_integral_mul_bcf_iff_isBoundedLipschitzOne`).

**Main declarations**

- `MeasureTheory.IsBoundedLipschitzOne`, `MeasureTheory.isBoundedLipschitzOne_def`, `MeasureTheory.isBoundedLipschitzOne_iff`, `MeasureTheory.IsBoundedLipschitzOne.toBoundedContinuousFunction`: unit bounded-Lipschitz test functions ($\|f\|_\infty \le 1$ and $1$-Lipschitz).
- `MeasureTheory.tendsto_probabilityMeasure_iff_forall_isBoundedLipschitzOne`, `MeasureTheory.tendstoInDistribution_iff_forall_isBoundedLipschitzOne`: unit bounded-Lipschitz characterization of weak convergence and `TendstoInDistribution`.
- `MeasureTheory.forall_tendsto_integral_mul_bcf_iff_isBoundedLipschitzOne`: equivalence between $C_b(E)$ and $\mathrm{BL}_1(E)$ product-expectation factorization on Borel pseudometric spaces.
- `MeasureTheory.tendstoInDistribution_of_forall_pos_approx`, `MeasureTheory.tendstoInDistribution_of_forall_pos_approx_same`: Billingsley's uniform metric approximation criterion for convergence in distribution.
- `MeasureTheory.exists_nontrivial_metricApproximation_witness`, `MeasureTheory.exists_not_tendstoInDistribution_fixed_eps_witness`: `[Nontrivial]` positive and sharpness witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence of weak convergence with testing against BL_1(E) and establishes Billingsley's uniform metric approximation criterion for convergence in distribution. (11 declarations; Dudley 1968; Prokhorov 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Dudley 1968](https://doi.org/10.1214/aoms/1177698137), *Distances of Probability Measures and Random Variables*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


### Meyer–Zheng Pseudopath Topology and Weak Convergence

`PaperLib.Probability.FunctionalLimit.MeyerZheng` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/MeyerZheng.lean) · 65 public theorems · 11 definitions · 1,392 lines

Flags: 1 formalization caveat

Reusable Meyer–Zheng pseudopath representation of measurable paths `w : ℝ≥0 → E` as probability measures on `ℝ≥0 × E` with unit-rate exponential time marginal `λ(dt) = e⁻ᵗ dt`, together with Lévy–Prokhorov perturbation bounds, Meyer–Zheng Slutsky transfer, Prokhorov compactness of the fixed-time-marginal space on compact metric targets, finite-dimensional convergence to weak convergence of pseudopaths, $L^2(\lambda)$ convergence from weak pseudopath convergence, a Borel left-inverse for right-continuous `[0, 1]`-valued paths, and examples and counterexamples.

**Main declarations**

- **Exponential time measure**: `ProbabilityTheory.expNNRealMeasure`, `ProbabilityTheory.expNNRealMeasure_def`, `ProbabilityTheory.instIsProbabilityMeasureExpNNRealMeasure`, `ProbabilityTheory.expNNRealMeasure_map_coe`, `ProbabilityTheory.instNullSingletonClassExpNNRealMeasure`, `ProbabilityTheory.ae_pos_expNNRealMeasure`, `ProbabilityTheory.integral_expNNRealMeasure`, `ProbabilityTheory.expNNRealMeasure_Ioi`, `ProbabilityTheory.expNNRealMeasure_Ici`, `ProbabilityTheory.expNNRealMeasure_Ico`, `ProbabilityTheory.expNNRealMeasure_real_Ico`, `ProbabilityTheory.integrable_of_bounded_expNNRealMeasure`.
- **Pseudopath map & measurability**: `ProbabilityTheory.pseudopathMeasure`, `ProbabilityTheory.pseudopathMeasure_def`, `ProbabilityTheory.pseudopathMeasure_apply`, `ProbabilityTheory.integral_pseudopathMeasure`, `ProbabilityTheory.pseudopathMeasure_map_fst`, `ProbabilityTheory.pseudopathMeasure_comp`, `ProbabilityTheory.pseudopath`, `ProbabilityTheory.pseudopath_def`, `ProbabilityTheory.pseudopath_toMeasure`, `ProbabilityTheory.pseudopath_congr_ae`, `ProbabilityTheory.pseudopathOfMeasurable`, `ProbabilityTheory.pseudopathOfMeasurable_eq`, `ProbabilityTheory.integral_pseudopath`, `ProbabilityTheory.pseudopath_map_fst`, `ProbabilityTheory.pseudopath_comp`, `ProbabilityTheory.continuous_map_prodMap_id`, `ProbabilityTheory.tendstoInDistribution_pseudopath_comp`, `ProbabilityTheory.measurable_pseudopathMeasure_of_uncurry`, `ProbabilityTheory.measurable_pseudopath_of_uncurry`.
- **Lévy–Prokhorov bounds & Slutsky transfer**: `ProbabilityTheory.levyProkhorovEDist_pseudopathMeasure_le`, `ProbabilityTheory.levyProkhorovEDist_pseudopathMeasure_le_sqrt_integral`, `ProbabilityTheory.levyProkhorovDist_pseudopathMeasure_le_sqrt_integral`, `ProbabilityTheory.tendstoInDistribution_pseudopath_of_integral_dist_tendsto_zero`, `ProbabilityTheory.tendsto_integral_expNNRealMeasure_of_ae_tendsto`, `ProbabilityTheory.tendsto_integral_expNNRealMeasure_of_tendstoUniformlyOn_Icc`.
- **Compactness & fidi convergence**: `ProbabilityTheory.timeMarginalSet`, `ProbabilityTheory.timeMarginalSet_def`, `ProbabilityTheory.mem_timeMarginalSet_iff`, `ProbabilityTheory.pseudopath_mem_timeMarginalSet`, `ProbabilityTheory.isClosed_timeMarginalSet`, `ProbabilityTheory.isTightMeasureSet_timeMarginalSet`, `ProbabilityTheory.isCompact_timeMarginalSet`, `ProbabilityTheory.tendstoInDistribution_pseudopath_of_fidi`.
- **$L^2(\lambda)$ convergence & Borel left-inverse**: `ProbabilityTheory.tendsto_integral_sq_sub_of_tendsto_pseudopath`, `ProbabilityTheory.evalFromPseudopathApprox`, `ProbabilityTheory.evalFromPseudopathApprox_def`, `ProbabilityTheory.evalFromPseudopath`, `ProbabilityTheory.evalFromPseudopath_def`, `ProbabilityTheory.evalFromPseudopath_mem_Icc`, `ProbabilityTheory.evalFromPseudopathIcc`, `ProbabilityTheory.evalFromPseudopathIcc_def`, `ProbabilityTheory.coe_evalFromPseudopathIcc`, `ProbabilityTheory.measurable_evalFromPseudopath`, `ProbabilityTheory.measurable_evalFromPseudopathIcc`, `ProbabilityTheory.evalFromPseudopath_pseudopath`, `ProbabilityTheory.evalFromPseudopathIcc_pseudopath`, `ProbabilityTheory.evalFromPseudopathIcc_eq_of_eq_pseudopath`, `ProbabilityTheory.pseudopath_evalFromPseudopathIcc`.
- **Examples & counterexamples**: `ProbabilityTheory.pseudopathMeasure_const`, `ProbabilityTheory.pseudopath_const_mem_timeMarginalSet`, `ProbabilityTheory.evalFromPseudopathIcc_pseudopath_const`, `ProbabilityTheory.spikePathReal`, `ProbabilityTheory.spikePathReal_def`, `ProbabilityTheory.spikePathReal_zero`, `ProbabilityTheory.measurable_spikePathReal`, `ProbabilityTheory.tendsto_pseudopath_spikePathReal`, `ProbabilityTheory.not_tendsto_spikePathReal_zero`, `ProbabilityTheory.spikePathIcc`, `ProbabilityTheory.spikePathIcc_def`, `ProbabilityTheory.coe_spikePathIcc`, `ProbabilityTheory.measurable_spikePathIcc`, `ProbabilityTheory.isRightContinuous_spikePathIcc`, `ProbabilityTheory.tendsto_pseudopath_spikePathIcc`, `ProbabilityTheory.evalFromPseudopathIcc_spikePathIcc_zero`, `ProbabilityTheory.not_continuous_evalFromPseudopathIcc_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves Levy-Prokhorov perturbation bounds, Prokhorov compactness of fixed-time-marginal pseudopaths, finite-dimensional pseudopath convergence, Borel left-invertibility on right-continuous paths, and spike-path convergence. (65 declarations; Meyer & Zheng 1984; Kurtz 1991)

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Meyer & Zheng 1984](https://openalex.org/W164858608), *Tightness criteria for laws of semimartingales*; [Kurtz 1991](https://doi.org/10.1214/aop/1176990333), *Random Time Changes and Convergence in Distribution Under the Meyer-Zheng Conditions*


### Uniform Modulus of Continuity, Grid Chaining, and Basepoint Tightness

`PaperLib.Probability.FunctionalLimit.Modulus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/Modulus.lean) · 28 public theorems · 1 definitions · 633 lines

Flags: 1 formalization caveat

Pathwise uniform modulus of continuity `ContinuousMap.modulusOfContinuity`, interval subadditivity and Billingsley's `3 * M` uniform grid-chaining estimate on compact intervals, the single-basepoint Arzelà–Ascoli tightness characterization on `C([a, b], E)` and `C([0, 1], E)` for proper metric targets, and sharpness counterexamples showing that neither connectedness of the compact domain nor properness of the Polish target can be omitted.

**Main declarations**

- `ContinuousMap.modulusOfContinuity`, `ContinuousMap.modulusOfContinuity_def`: pathwise modulus `ω(γ, δ) = sup { dist (γ s) (γ t) : dist s t ≤ max 0 δ }` on `C(T, E)`.
- `ContinuousMap.modulusOfContinuity_of_nonpos`, `ContinuousMap.modulusOfContinuity_const`, `ContinuousMap.modulusOfContinuity_of_isEmpty`, `ContinuousMap.modulusOfContinuity_nonneg`, `ContinuousMap.dist_le_modulusOfContinuity`, `ContinuousMap.modulusOfContinuity_le_iff`, `ContinuousMap.exists_dist_eq_modulusOfContinuity`, `ContinuousMap.modulusOfContinuity_mono`, `ContinuousMap.modulusOfContinuity_le_of_lipschitzWith`, `ContinuousMap.modulusOfContinuity_id_unitInterval`.
- `ContinuousMap.abs_modulusOfContinuity_sub_le`, `ContinuousMap.lipschitzWith_two_modulusOfContinuity`, `ContinuousMap.continuous_modulusOfContinuity`, `ContinuousMap.measurable_modulusOfContinuity`, `ContinuousMap.tendsto_modulusOfContinuity_zero`, `ContinuousMap.tendsto_modulusOfContinuity_nhdsWithin_zero`.
- `ContinuousMap.modulusOfContinuity_add_le`, `ContinuousMap.modulusOfContinuity_nsmul_le`, `ContinuousMap.dist_apply_sub_left_le_mul_modulusOfContinuity`, `ContinuousMap.modulusOfContinuity_le_three_mul_of_grid`, `ContinuousMap.setOf_modulusOfContinuity_ge_subset_iUnion_unitInterval`, `MeasureTheory.measure_modulusOfContinuity_ge_le_sum_unitInterval`.
- `MeasureTheory.forall_modulusOfContinuity_le_iff_continuity_modulus`, `MeasureTheory.isTightMeasureSet_continuousMap_Icc_iff_eval_left_and_modulus`, `MeasureTheory.isTightMeasureSet_continuousMap_unitInterval_iff_eval_zero_and_modulus`, `MeasureTheory.exists_tight_eval_false_and_modulus_not_isTightMeasureSet_bool`, `MeasureTheory.exists_tight_eval_zero_and_modulus_not_isTightMeasureSet_lp`.

**Literature-linked results**

- *theorem, exact match* — Proves Lipschitz Continuity, subadditivity, Billingsley's factor-three dyadic/grid chaining bound, and the basepoint-plus-modulus Arzela-Ascoli tightness characterization on C([a, b], E) and C([0, 1], E). (28 declarations; Prokhorov 1956; Skorokhod 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Finite-Dimensional Marginals and Prokhorov–Billingsley Path Convergence

`PaperLib.Probability.FunctionalLimit.PathConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/PathConvergence.lean) · 21 public theorems · 1 definitions · 471 lines

This module develops finite-dimensional evaluation maps, dense finite-dimensional uniqueness of path-space laws, and the Prokhorov–Billingsley weak convergence criterion on `C(T, E)` equipped with the compact-open topology and Borel σ-algebra:

1. **Finite-dimensional path evaluation (`ContinuousMap.evalFinset`)**: for `I : Finset T`, `ContinuousMap.evalFinset I : C(T, E) → (I → E)` evaluates a continuous path on `I`, is continuous and Borel-measurable, and commutes with `Finset.restrict₂`.
2. **Dense evaluation generation and measurability**: building on `ContinuousMap.borel_eq_iSup_comap_eval_of_dense` from `TauCeti.MeasureTheory.Constructions.BorelSpace.ContinuousMap`, we identify the Borel `MeasurableSpace C(T, E)` with the pullback of the product σ-algebra along `Set.domRestrict D` for any dense `D ⊆ T`, and characterize `Measurable` and `AEMeasurable` path-valued maps by evaluations on `D`.
3. **Dense finite-dimensional uniqueness**: two finite (or probability) Borel measures on `C(T, E)` coincide iff their pushforwards under `ContinuousMap.evalFinset I` agree for all `I ⊆ D`.
4. **Prokhorov–Billingsley path convergence theorem**: for compact pseudometrizable `T` and Polish Borel `E`, weak convergence and `TendstoInDistribution` on `C(T, E)` are equivalent to tightness plus finite-dimensional convergence over any dense `D ⊆ T`, illustrated on `C(unitInterval, ℝ)`.

**Main declarations**

- `ContinuousMap.evalFinset`, `ContinuousMap.evalFinset_def`, `ContinuousMap.evalFinset_apply`, `ContinuousMap.continuous_evalFinset`, `ContinuousMap.measurable_evalFinset`, `ContinuousMap.restrict₂_comp_evalFinset`, `ContinuousMap.restrict₂_evalFinset`.
- `ContinuousMap.borel_eq_iSup_subtype_comap_eval_of_dense`, `ContinuousMap.measurableSpace_eq_iSup_comap_eval_of_dense`, `ContinuousMap.measurableSpace_eq_comap_domRestrict_of_dense`, `ContinuousMap.measurable_iff_eval_of_dense`, `ContinuousMap.aemeasurable_iff_eval_of_dense`.
- `MeasureTheory.Measure.eq_of_forall_finset_subset_dense_map_evalFinset_eq`, `MeasureTheory.Measure.eq_iff_forall_finset_subset_dense_map_evalFinset_eq`, `MeasureTheory.Measure.eq_iff_forall_finset_map_evalFinset_eq`, `MeasureTheory.ProbabilityMeasure.eq_iff_forall_finset_subset_dense_map_evalFinset_eq`, `MeasureTheory.ProbabilityMeasure.eq_iff_forall_finset_map_evalFinset_eq`.
- `ContinuousMap.instPolishSpace`, `MeasureTheory.ProbabilityMeasure.tendsto_continuousMap_iff_isTightMeasureSet_and_fdd`, `MeasureTheory.ProbabilityMeasure.tendsto_continuousMap_iff_isTightMeasureSet_and_forall_finset`, `MeasureTheory.tendstoInDistribution_continuousMap_iff_isTightMeasureSet_and_fdd`, `MeasureTheory.tendstoInDistribution_continuousMap_iff_isTightMeasureSet_and_forall_finset`, `MeasureTheory.exists_tendstoInDistribution_continuousMap_unitInterval`.

**Literature-linked results**

- *theorem, exact match* — Proves dense-subset cylinder generation of the Borel sigma-algebra, finite-dimensional uniqueness of path-space laws, and equivalence of weak convergence with tightness plus finite-dimensional convergence. (21 declarations; Prokhorov 1956; Skorokhod 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Path Extrema, Time Integrals, and Lévy's Positive Occupation Functional

`PaperLib.Probability.FunctionalLimit.PathFunctionals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/PathFunctionals.lean) · 61 public theorems · 6 definitions · 729 lines

Flags: 2 formalization caveats

This module develops deterministic and measure-theoretic regularity for canonical pathwise functionals on `C(T, ℝ)` and `C(unitInterval, ℝ)` together with the Gaussian trapezoidal area limit and Tonelli almost-sure continuity machinery underlying functional limit theorems:

1. **Path extrema, oscillation, and time integral**: for compact nonempty `T`, `supVal`, `infVal`, and `oscVal` on `C(T, ℝ)` are attained, characterized by pointwise bounds (`supVal_le_iff`, `le_infVal_iff`), positively homogeneous, `1`- or `2`-Lipschitz, and satisfy `max γ.supVal (-γ.infVal) = ‖γ‖`; on `C(unitInterval, ℝ)`, `unitIntegral` is a `1`-Lipschitz continuous linear functional (`unitIntegralCLM`).
2. **Gaussian trapezoidal area limit engine**: exact evaluation of `∑_{j < n} (n - j - 1/2)^2 = n (4 n^2 - 1) / 12`, convergence of the trapezoidal variance to `v / 3`, and exact Gaussian law and weak convergence to `gaussianReal 0 (v / 3)` of the scaled Gaussian trapezoidal linear combination under `Measure.infinitePi`.
3. **Lévy positive occupation functional (`posOccupation`)**: Borel measurability on `C(unitInterval, ℝ)`, discontinuity at `0`, continuity at every path whose zero locus has Lebesgue measure `0`, Tonelli's theorem deducing almost-everywhere continuity from vanishing pointwise zero-hit probabilities for `t > 0` (specialized to centered Gaussian marginals), and weak pushforward convergence via the Mann–Wald–Rubin continuous mapping theorem.

**Main declarations**

- `ContinuousMap.supVal`, `ContinuousMap.infVal`, `ContinuousMap.oscVal`, `ContinuousMap.unitIntegral`, `ContinuousMap.unitIntegralCLM`, `ContinuousMap.posOccupation`.
- `ContinuousMap.supVal_le_iff`, `ContinuousMap.le_infVal_iff`, `ContinuousMap.lipschitzWith_one_supVal`, `ContinuousMap.lipschitzWith_one_infVal`, `ContinuousMap.lipschitzWith_two_oscVal`, `ContinuousMap.lipschitzWith_one_unitIntegral`, `ContinuousMap.max_supVal_neg_infVal_eq_norm`.
- `ProbabilityTheory.sum_range_sub_half_sq`, `ProbabilityTheory.tendsto_trapezoidal_variance`, `ProbabilityTheory.hasLaw_gaussian_trapezoidal_sum`, `ProbabilityTheory.tendsto_gaussian_trapezoidal_sum`.
- `ContinuousMap.measurable_posOccupation`, `ContinuousMap.not_continuousAt_posOccupation_zero`, `ContinuousMap.continuousAt_posOccupation_of_volume_zero`, `MeasureTheory.ae_volume_zero_set_eq_zero_of_eval_null`, `MeasureTheory.ae_continuousAt_posOccupation_of_eval_null`, `ProbabilityTheory.ae_continuousAt_posOccupation_of_map_eval_gaussianReal`, `ProbabilityTheory.tendsto_map_posOccupation_of_tendsto`.

**Literature-linked results**

- *theorem, exact match* — Proves Lipschitz continuity of path extrema and integrals, Gaussian trapezoidal-sum convergence, discontinuity of positive occupation at zero, and almost-sure continuity under Gaussian marginals. (61 declarations; Lévy 1940; Prokhorov 1956; Skorokhod 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Lévy 1940](https://openalex.org/W1137073061), *Sur certains processus stochastiques homogènes*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Standardized Donsker FCLT, Path-Space Slutsky Perturbations, and Quenched-to-Annealed Limits

`PaperLib.Probability.FunctionalLimit.PathSlutsky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/PathSlutsky.lean) · 27 public theorems · 0 definitions · 941 lines

Builds on `PaperLib.Probability.FunctionalLimit.LindebergDonsker`: Wiener scale invariance, path-space scale/drift Slutsky perturbations, standardized/Lyapunov/drifted row-wise i.i.d. `brokenLine` Donsker corollaries, continuous-mapping corollaries (`supVal`, `‖·‖`, `unitIntegral`), kernel-mixture and deterministic-limit quenched-to-annealed weak convergence on product probability spaces, and concrete `[Nontrivial]` Rademacher/spike witnesses.

**Main declarations**

- `ProbabilityTheory.isWienerMeasure_map_smul`, `ProbabilityTheory.map_smul_wienerMeasure`, `ProbabilityTheory.coe_map_smul_wienerMeasure`, `MeasureTheory.TendstoInDistribution.smul_of_tendsto_measure_abs_sub_ge`, `MeasureTheory.ProbabilityMeasure.tendsto_smul_of_tendsto_measure_abs_sub_ge`, `MeasureTheory.TendstoInDistribution.add_of_tendsto_measure_norm_ge`, `MeasureTheory.ProbabilityMeasure.tendsto_add_of_tendsto_measure_norm_ge`, `MeasureTheory.TendstoInDistribution.smul_add_of_tendsto_measure_ge`, `MeasureTheory.ProbabilityMeasure.tendsto_smul_add_of_tendsto_measure_ge`, `ProbabilityTheory.tendsto_brokenLine_sub_mean_stdWienerMeasure_of_iid`, `ProbabilityTheory.tendstoInDistribution_brokenLine_sub_mean_of_iid`, `ProbabilityTheory.tendsto_brokenLine_sub_mean_stdWienerMeasure_of_lyapunov`, `ProbabilityTheory.tendsto_brokenLine_sub_mean_wienerMeasure_of_iid_tendsto_var`, `ProbabilityTheory.tendsto_brokenLine_sub_const_of_tendsto_sub_seq`, `ProbabilityTheory.tendsto_brokenLine_sub_const_wienerMeasure_of_iid`, `ProbabilityTheory.tendsto_supVal_of_tendsto_wienerMeasure`, `ProbabilityTheory.tendsto_norm_of_tendsto_wienerMeasure`, `ProbabilityTheory.tendsto_unitIntegral_of_tendsto_wienerMeasure`, `ProbabilityTheory.tendsto_supVal_brokenLine_of_isLindebergArray`, `ProbabilityTheory.tendsto_norm_brokenLine_of_isLindebergArray`, `ProbabilityTheory.tendsto_unitIntegral_brokenLine_of_isLindebergArray`, `MeasureTheory.tendsto_prod_map_bind_of_ae_tendsto`, `MeasureTheory.tendsto_prod_map_bind_of_ae_tendsto_countable`, `MeasureTheory.tendsto_prod_map_of_ae_tendsto_cond`, `MeasureTheory.tendsto_prod_map_of_ae_tendsto_cond'`, `MeasureTheory.tendstoInDistribution_prod_of_ae_tendsto`, `ProbabilityTheory.exists_rademacher_brokenLine_and_spike_witness`

**Literature-linked results**

- *theorem, close match* — Proves Wiener scaling, path-space scale/drift Slutsky lemmas, standardized and Lyapunov broken-line Donsker corollaries, extremum and integral limit laws, and quenched-to-annealed product weak convergence. (27 declarations; Prokhorov 1956; Mann & Wald 1943)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Mann & Wald 1943](https://doi.org/10.1214/aoms/1177731415), *On Stochastic Limit and Order Relationships*


### Canonical Unit-Rate Poisson Counting Process, Law of Large Numbers, and Functional CLT

`PaperLib.Probability.FunctionalLimit.PoissonLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/PoissonLimit.lean) · 24 public theorems · 4 definitions · 650 lines

Flags: 2 formalization caveats

This module constructs the canonical unit-rate Poisson counting process on the infinite product exponential space `(ℕ → ℝ, Measure.infinitePi (fun _ ↦ expMeasure 1))` and proves its distributional properties, laws of large numbers, and functional central limit theorem in `SkorokhodSpace ℝ`:

1. **Canonical exponential space and unit-rate Poisson process**: `stdExpSpace`, `stdPoissonInterarrival`, `stdPoissonProcess`, Poisson one-dimensional and increment laws (`hasLaw_stdPoissonProcess`, `hasLaw_sub_stdPoissonProcess`), and independent increments (`hasIndepIncrements_stdPoissonProcess`, `indepFun_stdPoissonProcess_increments`).
2. **Strong and compact-uniform laws of large numbers**: `ae_tendsto_stdPoissonProcess_div` and `tendstoInMeasure_sup_abs_stdPoissonProcess_div`.
3. **Poisson functional central limit theorem**: `stdPoissonScaledCadlag` and `tendstoInDistribution_stdPoissonScaledCadlag` proving weak convergence in `SkorokhodSpace ℝ` to `SkorokhodSpace.ofContinuous ∘ gluedWienerPath`, together with the active witness `exists_stdPoisson_fclt_and_lln_witness`.

**Main declarations**

- `ProbabilityTheory.stdExpSpace`, `ProbabilityTheory.isProbabilityMeasure_stdExpSpace`, `ProbabilityTheory.stdPoissonInterarrival`, `ProbabilityTheory.stdPoissonProcess`
- `ProbabilityTheory.hasLaw_stdPoissonProcess`, `ProbabilityTheory.hasLaw_sub_stdPoissonProcess`, `ProbabilityTheory.hasIndepIncrements_stdPoissonProcess`, `ProbabilityTheory.indepFun_stdPoissonProcess_increments`
- `ProbabilityTheory.ae_tendsto_stdPoissonProcess_div`, `ProbabilityTheory.tendstoInMeasure_sup_abs_stdPoissonProcess_div`
- `ProbabilityTheory.isCadlag_stdPoissonScaledCadlag`, `ProbabilityTheory.stdPoissonScaledCadlag`, `ProbabilityTheory.measurable_stdPoissonScaledCadlag`, `ProbabilityTheory.tendstoInDistribution_stdPoissonScaledCadlag`, `ProbabilityTheory.exists_stdPoisson_fclt_and_lln_witness`

**Literature-linked results**

- *theorem, exact match* — Proves independent exponential interarrivals, stationary independent Poisson increments, almost-sure and uniform laws of large numbers, and Skorokhod Brownian convergence of scaled Poisson processes. (24 declarations; Skorokhod 1956; Prokhorov 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


### Portmanteau Continuity-Set Convergence in Probability

`PaperLib.Probability.FunctionalLimit.PortmanteauInProb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/PortmanteauInProb.lean) · 7 public theorems · 3 definitions · 495 lines

This module develops weak convergence in probability for sequences of random probability measures on a pseudometric measurable space `(X, d)`, together with Portmanteau lower-semicontinuity on open sets, continuity-set convergence in probability on sets with null frontier, convergence of expectations for bounded sequences converging in probability, and a two-scale squeeze criterion in probability.

**Main declarations**

- `MeasureTheory.TendstoWeakInProb`: convergence in probability of `∫ x, f x ∂(μs n ω)` to `∫ x, f x ∂μ` for every bounded continuous test function `f : X →ᵇ ℝ`, with API lemmas `MeasureTheory.tendstoWeakInProb_def`, `MeasureTheory.tendstoWeakInProb_iff`, and `MeasureTheory.tendstoWeakInProb_const`.
- `MeasureTheory.TendstoWeakInProb.tendsto_measure_real_of_isOpen_lower`: Portmanteau lower bound in probability on open sets: `(P n).real {ω | (μ : Measure X).real U - ε ≥ (μs n ω).real U} → 0` for every open set `U` and `ε > 0`.
- `MeasureTheory.TendstoWeakInProb.tendsto_measure_real_of_null_frontier`: Portmanteau continuity-set convergence in probability: `(P n).real {ω | ε ≤ |(μs n ω).real A - (μ : Measure X).real A|} → 0` for every measurable set `A` with `(μ : Measure X) (frontier A) = 0` and `ε > 0`.
- `MeasureTheory.tendsto_real_integral_of_tendsto_in_prob_bounded`: convergence of expectations `∫ ω, X n ω ∂(P n) → c` for uniformly bounded nonnegative measurable real random variables converging to `c` in probability.
- `MeasureTheory.tendsto_real_of_liminf_limsup_prob`: two-scale (`R → ∞`, `n → ∞`) squeeze criterion for convergence in probability.

**Literature-linked results**

- *theorem, close match* — Proves open-set lower-semicontinuity in probability, continuity-set convergence in probability on sets with null boundary, and expectation convergence for bounded measurable integrands. (9 declarations; Prokhorov 1956; Dudley 1968)

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Dudley 1968](https://doi.org/10.1214/aoms/1177698137), *Distances of Probability Measures and Random Variables*


### Tightness, Finite-Marginal Convergence, and Characteristic-Function Criteria on Countable Products

`PaperLib.Probability.FunctionalLimit.ProductConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/ProductConvergence.lean) · 20 public theorems · 0 definitions · 640 lines

This module develops weak convergence of probability measures and convergence in distribution on countable product spaces `∀ i : ι, X i` and `ι → E`:

1. **Coordinatewise tightness on countable products**: for a countable index type `ι`, any family of measures on `∀ i, X i` whose single-coordinate pushforwards are tight is itself tight on the product topology via Tychonoff's theorem and geometric tail allocation; when each factor `X i` is a second-countable Hausdorff Borel space (in particular, a Polish Borel space), tightness on the product space is equivalent to tightness of every single-coordinate marginal family.
2. **Projective uniqueness and weak convergence via finite-dimensional marginals**: two finite (or probability) measures on an arbitrary product `∀ i, X i` coincide iff all `Finset.restrict` pushforwards coincide; when `ι` is countable and each `X i` is a Polish Borel space, weak convergence `μ n → μ₀` in `ProbabilityMeasure (∀ i, X i)` (and `TendstoInDistribution`) holds iff all finite-coordinate marginals `(μ n).map J.restrict` converge weakly, with tightness deduced automatically from the singleton marginals `{i}`.
3. **Characteristic-function criteria on `ι → E` and convergence to `Measure.infinitePi`**: for a countable index type `ι` and a finite-dimensional real inner product Borel space `E`, transporting each finite product `J → E` through `WithLp.toLp 2` to `PiLp 2 (fun _ : J ↦ E)` and applying Lévy's continuity theorem characterizes weak convergence on `ι → E` by convergence of joint characteristic integrals `∫ x, exp ((∑ j : J, ⟪x j.1, t j⟫_ℝ) * I) ∂μ n`, with specialized criteria for weak and distributional convergence to `Measure.infinitePi ν`.
4. **Domain-authentic `[Nontrivial]` witnesses on `ℕ → ℝ`**: deterministic product Dirac laws at `k ↦ k / (n + 1)` converge weakly on `ℕ → ℝ` to the Dirac law at `0` despite unbounded growth in the coordinate index `k`, whereas `Measure.infinitePi (fun _ : ℕ ↦ Measure.dirac (n : ℝ))` fails coordinatewise tightness and has no weak limit in `ProbabilityMeasure (ℕ → ℝ)`.

**Main declarations**

- `MeasureTheory.isTightMeasureSet_pi_of_coord`, `MeasureTheory.isTightMeasureSet_pi_iff`, `MeasureTheory.isTightMeasureSet_pi_iff_coord`, `MeasureTheory.ProbabilityMeasure.isTightMeasureSet_pi_iff_coord`: coordinatewise tightness sufficiency and equivalence on countable product spaces.
- `MeasureTheory.Measure.eq_of_forall_finset_map_restrict_eq`, `MeasureTheory.Measure.eq_iff_forall_finset_map_restrict_eq`, `MeasureTheory.ProbabilityMeasure.eq_iff_forall_finset_map_restrict_eq`: projective uniqueness of finite and probability measures on product spaces from `Finset.restrict` marginals.
- `MeasureTheory.ProbabilityMeasure.tendsto_pi_iff_forall_finset_restrict`, `MeasureTheory.tendstoInDistribution_pi_iff_forall_finset_restrict`, `MeasureTheory.tendstoInDistribution_pi_of_forall_finset_restrict_tendsto`: weak convergence and convergence in distribution on countable Polish Borel products iff all finite-set marginals converge.
- `MeasureTheory.Measure.integral_exp_sum_inner_infinitePi`, `MeasureTheory.ProbabilityMeasure.tendsto_pi_iff_tendsto_charFun_finset`, `MeasureTheory.ProbabilityMeasure.tendsto_infinitePi_iff_tendsto_charFun_finset`, `MeasureTheory.ProbabilityMeasure.tendsto_infinitePi_of_tendsto_charFun_finset`, `MeasureTheory.tendstoInDistribution_infinitePi_of_tendsto_charFun_finset`, `MeasureTheory.tendstoInDistribution_hasLaw_infinitePi_of_tendsto_charFun`: finite-dimensional characteristic-function criteria on `ι → E` and convergence to `Measure.infinitePi`.
- `MeasureTheory.ProbabilityMeasure.tendsto_infinitePi_dirac_div_succ`, `MeasureTheory.ProbabilityMeasure.exists_tendsto_infinitePi_unbounded_coord`, `MeasureTheory.not_isTightMeasureSet_infinitePi_dirac_nat`, `MeasureTheory.ProbabilityMeasure.not_tendsto_infinitePi_dirac_nat`: positive and negative `[Nontrivial]` witnesses on `ℕ → ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves coordinatewise characterization of tightness on countable products, weak-convergence equivalence with finite-marginal convergence, and Levy-Cramer characteristic-function convergence to product laws. (20 declarations; Prokhorov 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


### Random Holomorphic Functions on Open Disks: Polish Structure, Montel Tightness, and Hurwitz

`PaperLib.Probability.FunctionalLimit.RandomAnalytic.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/RandomAnalytic/Convergence.lean) · 40 public theorems · 6 definitions · 1,480 lines

This module develops general probability infrastructure for random holomorphic functions on open complex disks `PaperLib.ProbabilityTheory.openDisk r`, modeled on TauCeti's canonical carrier `TauCeti.holomorphicFunctions (PaperLib.ProbabilityTheory.openDisk r)` with the compact-open topology and its Borel σ-algebra:

1. **Open disks and Polish space structure**: `PaperLib.ProbabilityTheory.openDisk` and the `PolishSpace` instance on `TauCeti.holomorphicFunctions U` for every open subset `U : TopologicalSpace.Opens ℂ`, obtained from the closedness of `TauCeti.holomorphicFunctions U` in `C(U, ℂ)`.
2. **Closed-subdisk supremum norms and Montel tightness**: `PaperLib.ProbabilityTheory.supNormClosedBall`, continuity of `supNormClosedBall`, Montel compactness of exhaustion-bounded sets (`PaperLib.ProbabilityTheory.isCompact_setOf_forall_supNormClosedBall_le`), and tail-tightness and moment-bound criteria (`PaperLib.ProbabilityTheory.isTightMeasureSet_holomorphic_of_forall_supNorm_tight`, `PaperLib.ProbabilityTheory.isTightMeasureSet_holomorphic_of_moment_bound`) for `MeasureTheory.IsTightMeasureSet`.
3. **Taylor coefficients and finite-dimensional convergence**: `PaperLib.ProbabilityTheory.taylorCoeff`, Cauchy estimates, continuity of `taylorCoeff` and `PaperLib.ProbabilityTheory.taylorPartialSum`, locally uniform convergence of Taylor partial sums, uniqueness of Borel probability laws from finite-dimensional Taylor marginals (`PaperLib.MeasureTheory.ProbabilityMeasure.ext_of_map_taylorCoeff`), Prokhorov–Taylor convergence in distribution via `PaperLib.ProbabilityTheory.tendstoInDistribution_holomorphic_of_isTight_of_tendsto_taylorCoeff` and almost-sure power-series convergence from tight Taylor marginals (`PaperLib.ProbabilityTheory.ae_summable_taylorCoeff_of_isTight_of_tendsto`).
4. **Hurwitz / Shirai zero-stability theorems**: Portmanteau zero-free stability on closed subdisks (`PaperLib.ProbabilityTheory.tendsto_measureReal_exists_zero_closedBall`), the open-disk zero-count functional `PaperLib.ProbabilityTheory.zeroCountBall` with continuity away from boundary zeros and global Borel measurability, and convergence in distribution of zero counts (`PaperLib.ProbabilityTheory.tendstoInDistribution_zeroCountBall`).
5. **Sharpness counterexample**: a boundary-zero counterexample showing that non-vanishing on the boundary circle cannot be dropped (`PaperLib.ProbabilityTheory.exists_boundary_zero_not_tendstoInDistribution_zeroCountBall`).

**Main declarations**

- `PaperLib.ProbabilityTheory.openDisk`, `PaperLib.ProbabilityTheory.openDisk_def`, `PaperLib.ProbabilityTheory.coe_openDisk`, `PaperLib.ProbabilityTheory.mem_openDisk`, `PaperLib.ProbabilityTheory.instPolishSpaceHolomorphicFunctions`
- `PaperLib.ProbabilityTheory.supNormClosedBall`, `PaperLib.ProbabilityTheory.supNormClosedBall_def`, `PaperLib.ProbabilityTheory.continuous_supNormClosedBall`, `PaperLib.ProbabilityTheory.isCompact_setOf_forall_supNormClosedBall_le`, `PaperLib.ProbabilityTheory.isTightMeasureSet_holomorphic_of_forall_supNorm_tight`, `PaperLib.ProbabilityTheory.isTightMeasureSet_holomorphic_of_moment_bound`
- `PaperLib.ProbabilityTheory.taylorCoeff`, `PaperLib.ProbabilityTheory.continuous_taylorCoeff`, `PaperLib.ProbabilityTheory.taylorPartialSum`, `PaperLib.ProbabilityTheory.tendsto_taylorPartialSum`, `PaperLib.MeasureTheory.ProbabilityMeasure.ext_of_map_taylorCoeff`, `PaperLib.ProbabilityTheory.tendstoInDistribution_holomorphic_of_isTight_of_tendsto_taylorCoeff`, `PaperLib.ProbabilityTheory.ae_summable_taylorCoeff_of_isTight_of_tendsto`
- `PaperLib.ProbabilityTheory.tendsto_measureReal_exists_zero_closedBall`, `PaperLib.ProbabilityTheory.zeroCountBall`, `PaperLib.ProbabilityTheory.continuousAt_zeroCountBall`, `PaperLib.ProbabilityTheory.measurable_zeroCountBall`, `PaperLib.ProbabilityTheory.tendstoInDistribution_zeroCountBall`
- `PaperLib.ProbabilityTheory.exists_boundary_zero_not_tendstoInDistribution_zeroCountBall`

**Literature-linked results**

- *theorem, close match* — Proves Polish-space structure on holomorphicFunctions U, Montel compactness and moment-based tightness criteria, uniqueness of laws from Taylor marginals, and Hurwitz local zero-count stability. (41 declarations; Sodin & Tsirelson 2004; Peres & Virág 2005; Krishnapur 2009)

**Sources**: [Hough, Krishnapur, Peres & Virág 2009](https://doi.org/10.1090/ulect/051), *Zeros of Gaussian Analytic Functions and Determinantal Point Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Sodin & Tsirelson 2004](https://doi.org/10.1007/bf02984409), *Random complex zeroes, I. Asymptotic normality*; [Peres & Virág 2005](https://doi.org/10.1007/bf02392515), *Zeros of the i.i.d. Gaussian power series: a conformally invariant determinantal process*; [Krishnapur 2009](https://doi.org/10.1214/08-aop404), *From random matrices to random analytic functions*


### Zero Point Processes of Random Holomorphic Functions and Shirai's Convergence Theorem

`PaperLib.Probability.FunctionalLimit.RandomAnalytic.ZeroProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/RandomAnalytic/ZeroProcess.lean) · 18 public theorems · 2 definitions · 931 lines

Flags: 1 formalization caveat

This module constructs the canonical zero Radon measure of a holomorphic function on an open complex disk `PaperLib.ProbabilityTheory.openDisk r` inside the vague-topology space `MeasureTheory.LocallyFiniteMeasure (PaperLib.ProbabilityTheory.openDisk r)` and establishes Shirai's weak convergence theorem for zero point processes without any boundary-circle assumption:

1. **Zero Radon measure**: `PaperLib.ProbabilityTheory.zeroMeasureRaw`, `PaperLib.ProbabilityTheory.isLocallyFiniteMeasure_zeroMeasureRaw`, and `PaperLib.ProbabilityTheory.zeroMeasure`, together with evaluation API (`zeroMeasure_def`, `zeroMeasure_zero`, `toMeasure_zeroMeasure`, `zeroMeasure_apply`, `zeroMeasure_singleton`, `zeroMeasure_singleton_pos_iff`, `zeroMeasure_apply_eq_zero_iff`, `integral_zeroMeasure_eq_sum`, and `zeroMeasure_ball_eq_zeroCountBall`).
2. **Deterministic Hurwitz vague continuity and Borel measurability**: `PaperLib.ProbabilityTheory.continuousAt_zeroMeasure` shows that `zeroMeasure` is vaguely continuous at every nonzero holomorphic function `f ≠ 0`, and `PaperLib.ProbabilityTheory.measurable_zeroMeasure` establishes global Borel measurability into `MeasureTheory.LocallyFiniteMeasure (openDisk r)`.
3. **Shirai's zero point-process convergence theorem**: `PaperLib.ProbabilityTheory.tendstoInDistribution_zeroMeasure` upgrades convergence in distribution of random holomorphic functions `F n → G` with `G ≠ 0` almost surely to convergence in distribution of the zero Radon measures `zeroMeasure (F n) → zeroMeasure G`, with linear statistics corollaries `PaperLib.ProbabilityTheory.tendstoInDistribution_integral_zeroMeasure` and `PaperLib.ProbabilityTheory.tendstoInDistribution_pi_integral_zeroMeasure`.
4. **Sharpness at zero and boundary-zero stability**: `PaperLib.ProbabilityTheory.not_continuousAt_zeroMeasure_zero` shows that continuity fails at `0` (so the almost-sure non-vanishing hypothesis cannot be omitted), complemented by a private non-vacuity witness on `openDisk 2` whose limit has a zero on the unit circle where `zeroCountBall` fails yet `zeroMeasure` converges in distribution.

**Main declarations**

- `PaperLib.ProbabilityTheory.zeroMeasureRaw`, `PaperLib.ProbabilityTheory.zeroMeasureRaw_def`, `PaperLib.ProbabilityTheory.zeroMeasureRaw_zero`, `PaperLib.ProbabilityTheory.isLocallyFiniteMeasure_zeroMeasureRaw`, `PaperLib.ProbabilityTheory.zeroMeasure`, `PaperLib.ProbabilityTheory.zeroMeasure_def`, `PaperLib.ProbabilityTheory.zeroMeasure_zero`, `PaperLib.ProbabilityTheory.toMeasure_zeroMeasure`, `PaperLib.ProbabilityTheory.zeroMeasure_apply`, `PaperLib.ProbabilityTheory.zeroMeasure_singleton`, `PaperLib.ProbabilityTheory.zeroMeasure_singleton_pos_iff`, `PaperLib.ProbabilityTheory.zeroMeasure_apply_eq_zero_iff`, `PaperLib.ProbabilityTheory.integral_zeroMeasure_eq_sum`, `PaperLib.ProbabilityTheory.zeroMeasure_ball_eq_zeroCountBall`
- `PaperLib.ProbabilityTheory.continuousAt_zeroMeasure`, `PaperLib.ProbabilityTheory.measurable_zeroMeasure`
- `PaperLib.ProbabilityTheory.tendstoInDistribution_zeroMeasure`, `PaperLib.ProbabilityTheory.tendstoInDistribution_integral_zeroMeasure`, `PaperLib.ProbabilityTheory.tendstoInDistribution_pi_integral_zeroMeasure`
- `PaperLib.ProbabilityTheory.not_continuousAt_zeroMeasure_zero`

**Literature-linked results**

- *theorem, close match* — Proves vague continuity of zeroMeasure at every nonzero holomorphic function via Hurwitz theorem, global Borel measurability, and weak convergence of zero Radon point processes for converging random holomorphic functions. (18 declarations; Krishnapur 2009; Kabluchko & Zaporozhets 2014; Sodin & Tsirelson 2004)

**Sources**: [Hough, Krishnapur, Peres & Virág 2009](https://doi.org/10.1090/ulect/051), *Zeros of Gaussian Analytic Functions and Determinantal Point Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Krishnapur 2009](https://doi.org/10.1214/08-aop404), *From random matrices to random analytic functions*; [Kabluchko & Zaporozhets 2014](https://doi.org/10.1214/13-aop847), *Asymptotic distribution of complex zeros of random analytic functions*; [Peres & Virág 2005](https://doi.org/10.1007/bf02392515), *Zeros of the i.i.d. Gaussian power series: a conformally invariant determinantal process*; [Sodin & Tsirelson 2004](https://doi.org/10.1007/bf02984409), *Random complex zeroes, I. Asymptotic normality*


### Ranga Rao's Strong Law of Large Numbers on Skorokhod Spaces

`PaperLib.Probability.FunctionalLimit.RangaRao` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/RangaRao.lean) · 56 public theorems · 7 definitions · 1,249 lines

Formalizes R. Ranga Rao's (1963) uniform and $J_1$ strong law of large numbers for random elements in `ProbabilityTheory.SkorokhodD01` ($\mathcal{D}[0, 1]$) and `ProbabilityTheory.SkorokhodSpace ℝ` ($D([0, \infty), \mathbb{R})$), $D^2$ product/paired extensions, converse first-moment necessity under mutual independence, a non-degenerate jump-plus-drift witness, and heavy-tailed sharpness.

**Main definitions**

- `PaperLib.FunctionalLimit.empiricalMeanD01`: sample empirical mean in `SkorokhodD01`.
- `PaperLib.FunctionalLimit.meanD01`: pointwise expectation path in `SkorokhodD01` (totalized to `0` when measurability or uniform-norm integrability fails).
- `PaperLib.FunctionalLimit.rightOscD01`: rational right-oscillation functional on `SkorokhodD01`.
- `PaperLib.FunctionalLimit.empiricalMeanPath`: sample empirical mean path in `SkorokhodSpace ℝ`.
- `PaperLib.FunctionalLimit.meanPath`: pointwise expectation path in `SkorokhodSpace ℝ`.

**Main results**

- `PaperLib.FunctionalLimit.measurable_skorokhodD01_leftLim`, `PaperLib.FunctionalLimit.leftLim_meanD01`, `PaperLib.FunctionalLimit.measurable_empiricalMeanD01`, `PaperLib.FunctionalLimit.exists_rightOscD01_integral_lt`: measurability, left-limit commutation, and vanishing right-oscillation expectation on `SkorokhodD01`.
- `PaperLib.FunctionalLimit.ae_tendsto_supAbsFunctional_empiricalMeanD01_sub`, `PaperLib.FunctionalLimit.ae_tendsto_empiricalMeanD01`, `PaperLib.FunctionalLimit.tendstoInMeasure_empiricalMeanD01`, `PaperLib.FunctionalLimit.tendstoInDistribution_empiricalMeanD01`: Ranga Rao's uniform and $J_1$ strong law on $\mathcal{D}[0, 1]$ under pairwise independence.
- `PaperLib.FunctionalLimit.integrable_supAbsFunctional_of_ae_tendsto_empiricalMeanD01`, `PaperLib.FunctionalLimit.exists_ae_tendsto_supAbsFunctional_empiricalMeanD01_iff`: converse first-moment necessity under mutual independence.
- `PaperLib.FunctionalLimit.supAbsFunctional_toSkorokhodD01`, `PaperLib.FunctionalLimit.leftLim_meanPath`, `PaperLib.FunctionalLimit.toSkorokhodD01_meanPath`, `PaperLib.FunctionalLimit.ae_tendsto_supNormAt_empiricalMeanPath_sub`, `PaperLib.FunctionalLimit.ae_tendsto_empiricalMeanPath`, `PaperLib.FunctionalLimit.ae_tendsto_empiricalMeanPath_of_ae_le`, `PaperLib.FunctionalLimit.tendsto_measureReal_supNormAt_empiricalMeanPath_sub`, `PaperLib.FunctionalLimit.tendsto_measureReal_notMem_nhds_empiricalMeanPath`, `PaperLib.FunctionalLimit.tendstoInDistribution_empiricalMeanPath`: half-line Ranga Rao SLLN on `SkorokhodSpace ℝ`.
- `PaperLib.FunctionalLimit.ae_tendsto_empiricalMeanPath_pair`, `PaperLib.FunctionalLimit.tendsto_measureReal_notMem_nhds_empiricalMeanPath_pair`, `PaperLib.FunctionalLimit.ae_tendsto_empiricalMeanPath_prod`, `PaperLib.FunctionalLimit.tendsto_measureReal_notMem_nhds_empiricalMeanPath_prod`: joint $D^2$ and product $D \times D$ Ranga Rao strong laws.
- `PaperLib.FunctionalLimit.exists_nondegenerate_jump_drift_rangaRao`, `PaperLib.FunctionalLimit.exists_heavy_tailed_not_tendsto_empiricalMeanD01`: jump-plus-drift witness and heavy-tailed Pareto counterexample.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Weak Convergence, Tightness, and Affine-Drift Slutsky on `C(ℝ, ℝ)`

`PaperLib.Probability.FunctionalLimit.RealLinePaths` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/RealLinePaths.lean) · 22 public theorems · 2 definitions · 1,107 lines

This module develops reusable path-space weak convergence, tightness, multivariate Gaussian convergence, affine-drift continuous mapping, and conditional-independence product tools on the Polish Fréchet space `C(ℝ, ℝ)` of continuous real-valued functions on the real line equipped with the compact-open topology:

1. **Polish structure and compact-interval restrictions on `C(ℝ, ℝ)`**: `ContinuousMap.instPolishSpaceReal` equips `C(ℝ, ℝ)` with `PolishSpace`; `ContinuousMap.restrictIcc a b : C(ℝ, ℝ) → C(Set.Icc a b, ℝ)` restricts paths to `[a, b]` continuously and Borel-measurably; and `ContinuousMap.tendsto_iff_forall_tendstoUniformlyOn_Icc` characterizes convergence in `C(ℝ, ℝ)` as uniform convergence on every symmetric compact interval `[-M, M]`.
2. **Compact-exhaustion tightness on `C(ℝ, ℝ)`**: `MeasureTheory.isTightMeasureSet_continuousMap_real_iff_forall_restrictIcc` characterizes tightness of a family of Borel measures on `C(ℝ, ℝ)` by tightness of its restrictions to `C(Set.Icc (-(M : ℝ)) M, ℝ)` for every `M : ℕ`.
3. **Kolmogorov–Chentsov tightness criteria**: `MeasureTheory.isTightMeasureSet_continuousMap_Icc_of_moment_bound` (with arbitrary-basepoint and Bochner-integral variants) proves tightness on `C(Set.Icc a b, ℝ)` for arbitrary measures `P i : Measure (Ω i)` (not restricted to probability measures) from basepoint tightness and uniform power-moment increment bounds `∫ |W_i(s) - W_i(t)|^β ∂P_i ≤ K |s - t|^γ` (`β > 0`, `γ > 1`), lifting via compact exhaustion to `MeasureTheory.isTightMeasureSet_continuousMap_real_of_moment_bound` and `MeasureTheory.isTightMeasureSet_continuousMap_real_image_of_moment_bound` on `C(ℝ, ℝ)`.
4. **Prokhorov–Billingsley weak convergence on `C(ℝ, ℝ)` along countably generated filters**: `MeasureTheory.ProbabilityMeasure.tendsto_continuousMap_real_of_isTight_of_fdd` deduces weak convergence along any countably generated filter `l` (including `atTop : Filter ℝ`) from tightness on an `l`-eventually large set `S ∈ l` and finite-dimensional convergence.
5. **Multivariate centered Gaussian FDD convergence**: `ProbabilityTheory.tendsto_gaussian_finset_of_tendsto_covariance` proves weak convergence of centered finite-dimensional Gaussian vectors along any countably generated filter from entrywise convergence of covariances.
6. **Continuous affine-drift composition and conditional independence factorization**: `ContinuousMap.continuous_affineDrift` and `MeasureTheory.ProbabilityMeasure.tendsto_affineDrift_continuousMap_real` prove weak stability of `(x, w) ↦ w + x • g_i + d_i` on `C(ℝ, ℝ)`; `ProbabilityTheory.map_prod_cond_of_indepFun` (and its `ProbabilityMeasure` form) factorizes the joint conditional law of independent random variables `(U, V)` given `U ∈ A`.
7. **Examples and counterexamples**: a concrete convergent Gaussian family on `C(ℝ, ℝ)` verified via `tendsto_continuousMap_real_of_isTight_of_fdd`, and an escaping constant-path example showing that unbounded paths are not tight in `C(ℝ, ℝ)`.

**Main declarations**

- `ContinuousMap.instPolishSpaceReal`, `ContinuousMap.restrictIcc`, `ContinuousMap.restrictIcc_def`, `ContinuousMap.restrictIcc_apply`, `ContinuousMap.continuous_restrictIcc`, `ContinuousMap.measurable_restrictIcc`, `ContinuousMap.tendsto_iff_forall_tendstoUniformlyOn_Icc`.
- `MeasureTheory.isTightMeasureSet_continuousMap_real_iff_forall_restrictIcc`.
- `MeasureTheory.isTightMeasureSet_continuousMap_Icc_of_moment_bound`, `MeasureTheory.isTightMeasureSet_continuousMap_Icc_of_moment_bound_at`, `MeasureTheory.isTightMeasureSet_continuousMap_Icc_of_integral_moment_bound`, `MeasureTheory.isTightMeasureSet_continuousMap_real_image_of_moment_bound`, `MeasureTheory.isTightMeasureSet_continuousMap_real_of_moment_bound`, `MeasureTheory.isTightMeasureSet_continuousMap_real_image_of_integral_moment_bound`, `MeasureTheory.isTightMeasureSet_continuousMap_real_of_integral_moment_bound`.
- `MeasureTheory.ProbabilityMeasure.tendsto_continuousMap_real_of_isTight_of_fdd`.
- `ProbabilityTheory.tendsto_gaussian_finset_of_tendsto_covariance`, `ProbabilityTheory.tendsto_gaussian_finset_of_eventually_tendsto_covariance`.
- `ContinuousMap.continuous_affineDrift`, `MeasureTheory.ProbabilityMeasure.tendsto_affineDrift_continuousMap_real`.
- `ProbabilityTheory.map_prod_cond_of_indepFun`, `ProbabilityTheory.map_prod_cond_toProbabilityMeasure_of_indepFun`.
- `MeasureTheory.ProbabilityMeasure.exists_tendsto_gaussian_continuousMap_real`, `MeasureTheory.not_isTightMeasureSet_dirac_const_real`.

**Literature-linked results**

- *theorem, exact match* — Proves compact-restriction characterization of tightness on C(R, R), Kolmogorov power-moment tightness bounds, covariance-driven Gaussian convergence, and affine-drift continuous mapping. (22 declarations; Prokhorov 1956; Whitt 1970)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Whitt 1970](https://doi.org/10.1214/aoms/1177696970), *Weak Convergence of Probability Measures on the Function Space C[0, infty)*


### Skorohod Representation Theorem on the Unit Interval

`PaperLib.Probability.FunctionalLimit.SkorohodRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/SkorohodRepresentation.lean) · 7 public theorems · 16 definitions · 1,249 lines

This module proves Skorohod's representation theorem on `(0, 1)` and `[0, 1]` endowed with Lebesgue measure for Borel probability measures on a Polish space `X`:

1. **Canonical realization (`MeasureTheory.ProbabilityMeasure.skorohodRep`)**: for every Borel probability measure `μ` on a complete separable metric space `X`, we construct a Borel measurable map `μ.skorohodRep : ℝ → X` whose pushforward under `volume.restrict (Set.Ioo 0 1)` equals `(μ : Measure X)`.
2. **Almost-sure convergence (`MeasureTheory.ProbabilityMeasure.ae_tendsto_skorohodRep_of_tendsto`)**: whenever `μs n → μ` weakly in `ProbabilityMeasure X`, we have `(μs n).skorohodRep t → μ.skorohodRep t` for Lebesgue-almost every `t ∈ (0, 1)`.
3. **Closed unit-interval formulation (`MeasureTheory.exists_skorohodRepresentation_unitInterval`)**: every weakly convergent sequence `μs n → μ` in `ProbabilityMeasure X` admits Borel measurable representatives `ξ n, ξ₀ : ℝ → X` on `Set.Icc (0 : ℝ) 1` with laws `μs n` and `μ` under `volume.restrict (Set.Icc 0 1)` such that `ξ n t → ξ₀ t` almost everywhere on `[0, 1]`.
4. **Dirac witnesses**: for a point mass `⟨Measure.dirac c, Measure.dirac.isProbabilityMeasure⟩`, `skorohodRep` is identically equal to `c`, yielding an explicit witness for `dirac (1 / (n + 1 : ℝ))` converging to `dirac (0 : ℝ)` on `ℝ`.

**Main declarations**

- `MeasureTheory.ProbabilityMeasure.skorohodRep`: canonical unit-interval Skorohod representative of a Borel probability measure on a Polish space.
- `MeasureTheory.ProbabilityMeasure.measurable_skorohodRep`: Borel measurability of `skorohodRep μ`.
- `MeasureTheory.ProbabilityMeasure.map_skorohodRep_volume_Ioo`: pushforward identity `(volume.restrict (Set.Ioo (0 : ℝ) 1)).map (skorohodRep μ) = (μ : Measure X)`.
- `MeasureTheory.ProbabilityMeasure.ae_tendsto_skorohodRep_of_tendsto`: almost-sure convergence `skorohodRep (μs n) t → skorohodRep μ t` on `(0, 1)` from weak convergence `μs n → μ`.
- `MeasureTheory.exists_skorohodRepresentation_unitInterval`: existential Skorohod representation on `Set.Icc (0 : ℝ) 1`.
- `MeasureTheory.ProbabilityMeasure.skorohodRep_dirac`, `MeasureTheory.ProbabilityMeasure.skorohodRep_dirac_ae_eq`, `MeasureTheory.ProbabilityMeasure.ae_tendsto_skorohodRep_dirac_inv_nat`: concrete Dirac witnesses on general Polish spaces and on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves Borel measurability, exact law pushforward under Lebesgue measure on (0, 1), and almost-sure convergence of canonical representatives for weakly convergent sequences. (7 declarations; Skorokhod 1956; Dudley 1968)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Dudley 1968](https://doi.org/10.1214/aoms/1177698137), *Distances of Probability Measures and Random Variables*


### Skorokhod Representation Theorem on Polish Spaces

`PaperLib.Probability.FunctionalLimit.SkorokhodRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/SkorokhodRepresentation.lean) · 9 public theorems · 12 definitions · 1,021 lines

This module proves Skorokhod's representation theorem on Polish Borel spaces under standard Lean axioms via Billingsley's hierarchical continuity-set quantization on the half-open unit interval `[0, 1)`:

1. **Hierarchical continuity-set coding and single-law quantization**: given a Polish space `X` endowed with its Borel σ-algebra, Lebesgue measure restricted to `[0, 1) ⊆ ℝ` is a probability measure, and every Borel probability measure `P` on `X` is the pushforward law of a Borel-measurable map `Y : ℝ → X` under `volume.restrict (Set.Ico 0 1)`.
2. **Skorokhod's representation theorem**: for any sequence `Ps : ℕ → ProbabilityMeasure X` converging weakly to `P : ProbabilityMeasure X` on a Polish Borel space `X`, there exist Borel-measurable maps `Ys : ℕ → ℝ → X` and `Y : ℝ → X` whose pushforward laws under `volume.restrict (Set.Ico 0 1)` are `Ps n` and `P` and which satisfy `Ys n ω → Y ω` for `volume.restrict (Set.Ico 0 1)`-almost every `ω`, yielding in particular an abstract common probability space representation.
3. **Converse and equivalence characterization**: almost-sure convergence of coupled random elements along any countably generated filter implies weak convergence of their laws, making weak convergence of sequences of Borel probability measures on a Polish space equivalent to the existence of an almost-surely convergent coupling.
4. **Concrete Dirac witnesses**: explicit convergent and non-convergent point-mass sequences on `ℝ` illustrating non-degenerate applicability and sharpness of weak convergence.

**Main declarations**

- `MeasureTheory.ProbabilityMeasure.isProbabilityMeasure_volume_restrict_Ico_zero_one`: `volume.restrict (Set.Ico (0 : ℝ) 1)` is a probability measure.
- `MeasureTheory.ProbabilityMeasure.exists_measurable_map_volume_restrict_Ico_eq`: every Borel probability measure on a Polish space is a measurable pushforward of `volume.restrict (Set.Ico (0 : ℝ) 1)`.
- `MeasureTheory.ProbabilityMeasure.exists_ae_tendsto_of_tendsto`: Skorokhod's representation theorem realized concretely on `(ℝ, volume.restrict (Set.Ico (0 : ℝ) 1))`.
- `MeasureTheory.ProbabilityMeasure.exists_skorokhod_representation`: Skorokhod's representation theorem on an abstract probability space `(Ω, μ)`.
- `MeasureTheory.ProbabilityMeasure.tendsto_of_ae_tendsto_map`: almost-sure convergence of coupled random elements along a countably generated filter implies weak convergence of their laws.
- `MeasureTheory.ProbabilityMeasure.tendsto_iff_exists_ae_tendsto_Ico`, `MeasureTheory.ProbabilityMeasure.tendsto_iff_exists_skorokhod_representation`: equivalence between sequential weak convergence and almost-surely convergent couplings on Polish Borel spaces.
- `MeasureTheory.ProbabilityMeasure.exists_ae_tendsto_dirac_inv_succ`, `MeasureTheory.ProbabilityMeasure.not_exists_skorokhod_representation_alternating`: concrete convergent and non-convergent Dirac sequence witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves single-law Borel realization and Skorokhod's almost-sure representation equivalence for weak convergence of probability measures on Polish spaces. (9 declarations; Skorokhod 1956; Dudley 1968)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Dudley 1968](https://doi.org/10.1214/aoms/1177698137), *Distances of Probability Measures and Random Variables*


### Cylindrical Generation and Measurability Criteria on Half-Line Skorokhod Space

`PaperLib.Probability.FunctionalLimit.SkorokhodSpace.CylindricalBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/SkorokhodSpace/CylindricalBorel.lean) · 5 public theorems · 3 definitions · 434 lines

This module supplements `PaperLib.Probability.SkorokhodSpace.SeparableMetric` by providing:

- finite-dimensional monotone rectangular cylinders forming a π-system generating the coordinate cylindrical σ-algebra `cylindricalSigmaAlgebra`;
- uniform-grid piecewise-constant $J_1$-approximation `tendsto_natStepPath_self` of every càdlàg path on $[0, \infty)$;
- the coordinatewise measurability criterion `measurable_iff_forall_eval` into `SkorokhodSpace K` on any separable pseudometric Borel space `K`.

**Main declarations**

- `PaperLib.ProbabilityTheory.SkorokhodSpace.finDimRectCylinders`: finite-dimensional monotone rectangular cylinders on a path space.
- `PaperLib.ProbabilityTheory.SkorokhodSpace.isPiSystem_finDimRectCylinders`: π-system property.
- `PaperLib.ProbabilityTheory.SkorokhodSpace.generateFrom_finDimRectCylinders_eq_iSup`: generation of the coordinate cylindrical σ-algebra.
- `PaperLib.ProbabilityTheory.SkorokhodSpace.tendsto_natStepPath_self`: piecewise-constant uniform-grid approximation of every càdlàg path in the Skorokhod $J_1$ topology.
- `PaperLib.ProbabilityTheory.SkorokhodSpace.measurable_iff_forall_eval`: Borel measurability into `SkorokhodSpace K` is equivalent to measurability of every coordinate evaluation.

**Literature-linked results**

- *theorem, exact match* — Proves pi-system generation of the cylindrical sigma-algebra, J1 convergence of uniform-grid step approximations, and coordinatewise evaluation measurability on SkorokhodSpace. (5 declarations; Skorokhod 1956; Prokhorov 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


### Uniform Seminorm Equiboundedness on Dual Skorokhod Paths from Coordinatewise Tightness

`PaperLib.Probability.FunctionalLimit.SkorokhodSpace.DualTightnessBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/SkorokhodSpace/DualTightnessBound.lean) · 1 public theorems · 2 definitions · 1,031 lines

Establishes the foundational Rademacher Paley–Zygmund concentration bound, Hilbert–Schmidt nuclear basis square-sum estimate, Baire category seminorm continuity bound, and the resulting high-probability uniform seminorm boundedness theorem (`PaperLib.ProbabilityTheory.exists_uniform_seminorm_bound_of_tight_evalDual`) for coordinatewise tight sequences of Borel probability measures on `SkorokhodIcc T (StrongDual ℝ N)` over a real nuclear Fréchet space `N` and horizon `T > 0`.

**Main results**

- `PaperLib.ProbabilityTheory.exists_uniform_seminorm_bound_of_tight_evalDual`: given a real nuclear Fréchet space `N`, `T > 0`, a monotone Hilbert–nuclear seminorm sequence `h : ℕ → Seminorm ℝ N` generating the topology of `N`, and a sequence `μ` of Borel probability measures on `SkorokhodIcc T (StrongDual ℝ N)` whose coordinatewise pushforwards along every `SkorokhodIcc.evalDual x` are tight on `SkorokhodIcc T ℝ`, for any `η₀ > 0` there exist `k₀ : ℕ`, `R > 0`, and a measurable set `A₁` with `μ n A₁ᶜ ≤ 108 * η₀` for all `n` on which `|X t x| ≤ R * h (k₀ + 1) x` uniformly in `t ∈ [0, T]` and `x ∈ N`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Uniform Seminorm Equiboundedness on Dual Skorokhod Paths from Coordinatewise Tightness. (1 declaration; Ledoux & Talagrand 1991)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*


### Rescaling, Metric-Space Moduli, and Arzelà–Ascoli Compactness on `SkorokhodIcc`

`PaperLib.Probability.FunctionalLimit.SkorokhodSpace.IntervalCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/SkorokhodSpace/IntervalCompactness.lean) · 30 public theorems · 9 definitions · 1,401 lines

Establishes compactness, modulus, tightness-extraction, path-lifting, and compact-exhaustion results for `ProbabilityTheory.SkorokhodIcc T E` ($D([0, T], E)$) under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.skorokhodIccUniformEquivIccOne`, `PaperLib.ProbabilityTheory.skorokhodIccEquivIccOne`: uniform and topological linear time-rescaling equivalences $D([0, T], E) \simeq D([0, 1], E)$ for $T > 0$.
- `PaperLib.ProbabilityTheory.SkorokhodIcc.modulus3`, `PaperLib.ProbabilityTheory.SkorokhodIcc.stepModulus`: metric-space three-point modulus $w''$ and $\delta$-sparse step-partition modulus $w'$ on $D([0, 1], E)$.

**Main results**

- **Tightness extraction and 1D modulus bounds**: `PaperLib.ProbabilityTheory.SkorokhodD01.tendsto_skorokhodStepModulus_nhdsGT_zero`, `PaperLib.ProbabilityTheory.SkorokhodD01.isCompact_bddAbove_supAbsFunctional`, `PaperLib.ProbabilityTheory.SkorokhodD01.isCompact_exists_skorokhodStepModulus_lt`, `PaperLib.ProbabilityTheory.skorokhodModulus3_le_of_skorokhodStepModulus_lt`, `PaperLib.ProbabilityTheory.abs_sub_zero_lt_of_skorokhodStepModulus_lt`, `PaperLib.ProbabilityTheory.abs_sub_one_sub_lt_of_skorokhodStepModulus_lt`, `PaperLib.MeasureTheory.IsTightMeasureSet.exists_supAbs_le_of_skorokhodIcc`, and `PaperLib.MeasureTheory.IsTightMeasureSet.exists_skorokhodStepModulus_lt_of_skorokhodIcc`.
- **Coordinate three-point modulus algebra**: `PaperLib.ProbabilityTheory.SkorokhodIcc.min_sup_abs_le_two_mul_of_pair` and `PaperLib.ProbabilityTheory.SkorokhodIcc.min_sum_sq_le_of_pair`.
- **Metric-space moduli and Arzelà–Ascoli compactness**: `PaperLib.ProbabilityTheory.SkorokhodIcc.exists_osc_partition`, `PaperLib.ProbabilityTheory.SkorokhodIcc.stepModulus_le_of_modulus3`, `PaperLib.ProbabilityTheory.SkorokhodIcc.stepModulus_le_of_entourage`, and `PaperLib.ProbabilityTheory.SkorokhodIcc.isCompact_closure_of_compact_eval_and_stepModulus`.
- **Path lifting and measure-exhaustion uniqueness**: `PaperLib.ProbabilityTheory.SkorokhodIcc.exists_lift_of_isCompact_range` and `PaperLib.MeasureTheory.eq_of_map_eq_of_isCompact_exhaustion`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Rescaling, Metric-Space Moduli, and Arzelà–Ascoli Compactness on `SkorokhodIcc`. (30 declarations; Billingsley 1999; Ethier & Kurtz 1987; Jakubowski 1986)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Ethier & Kurtz 1987](https://doi.org/10.2307/2531839), *Markov Processes: Characterization and Convergence.*; [Jakubowski 1986](https://openalex.org/W2245441455), *On the Skorokhod topology*


### Half-Line Brownian Scaling, Càdlàg Time Changes, and Skorokhod Stability

`PaperLib.Probability.FunctionalLimit.TimeChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/TimeChange.lean) · 25 public theorems · 6 definitions · 702 lines

Flags: 1 formalization caveat

This module develops half-line Brownian path clamping and scaling on $C(\mathbb{R}_{\ge 0}, \mathbb{R})$ together with càdlàg time-change, measurability, and weak-convergence transfer tools on $D([0, \infty), \mathbb{R})$ (`SkorokhodSpace ℝ`):

1. **Glued Brownian path clamping and scaling**: `clampRayPath`, `scaleUnitIntervalToRay`, convergence in distribution of clamped `gluedWienerPath` trajectories as $K \to \infty$, and Brownian scaling on $[0, K]$.
2. **Càdlàg time changes and extended continuous mapping on `SkorokhodSpace ℝ`**: preservation of `IsCadlag` under monotone right-continuous time changes, `SkorokhodSpace.compTimeChange`, coordinatewise measurability and a.e.-measurability characterizations, Borel measurability of `{x : SkorokhodSpace ℝ | Continuous (x : ℝ≥0 → ℝ)}`, deterministic time-change plus continuous drift transfer, compact-horizon uniform-in-probability perturbation, and random time-change modulus transfer.

**Main declarations**

- `ProbabilityTheory.clampRayPath`, `ProbabilityTheory.continuous_clampRayPath`, `ProbabilityTheory.tendsto_clampRayPath`, `ProbabilityTheory.tendstoInDistribution_clampRayPath_gluedWienerPath`
- `ProbabilityTheory.scaleUnitIntervalToRay`, `ProbabilityTheory.continuous_scaleUnitIntervalToRay`, `ProbabilityTheory.isPreBrownianReal_scale_gluedWienerProcess`, `ProbabilityTheory.isWienerMeasure_map_scale_gluedWienerProcess`, `ProbabilityTheory.map_clampRayPath_gluedWienerPath_of_ne_zero`, `ProbabilityTheory.map_clampRayPath_gluedWienerPath`
- `ProbabilityTheory.isCadlag_comp_monotone_isRightContinuous`
- `ProbabilityTheory.SkorokhodSpace.compTimeChange`, `ProbabilityTheory.SkorokhodSpace.measurable_iff_eval`, `ProbabilityTheory.SkorokhodSpace.aemeasurable_iff_eval`, `ProbabilityTheory.SkorokhodSpace.measurable_compTimeChange`, `ProbabilityTheory.SkorokhodSpace.measurableSet_continuous`, `ProbabilityTheory.SkorokhodSpace.tendstoInDistribution_comp_timeChange_add`, `ProbabilityTheory.SkorokhodSpace.tendstoInDistribution_of_uniform_approx_on_Iic`, `ProbabilityTheory.SkorokhodSpace.tendstoInMeasure_sup_abs_compTimeChange_sub`

**Literature-linked results**

- *theorem, exact match* — Proves half-line Brownian scaling invariance, Borel measurability of cadlag time-change composition, and random time-change transfer for convergence in distribution on SkorokhodSpace R. (25 declarations; Whitt 1970; Skorokhod 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Whitt 1970](https://doi.org/10.1214/aoms/1177696970), *Weak Convergence of Probability Measures on the Function Space C[0, infty)*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Tightness of Normalized Broken-Line Random-Walk Laws

`PaperLib.Probability.FunctionalLimit.WalkTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/WalkTightness.lean) · 5 public theorems · 1 definitions · 631 lines

For an independent and identically distributed sequence `X : ℕ → Ω → ℝ` of centered `L²(P)` real random variables on a probability space `(Ω, P)`, this module proves that the pushforward laws `P.map (donskerWalk n X)` of the normalized polygonal Donsker walks form a tight family of Borel probability measures on `C(unitInterval, ℝ)`:

1. **Uniform modulus-of-continuity tail control**: combining Billingsley's grid-chaining inclusion on `unitInterval`, piecewise-affine excursion bounds for `brokenLine`, block-increment stationarity, the Chebyshev–Ottaviani variance maximal inequality, the one-dimensional central limit theorem with Slutsky rescaling, closed-set Portmanteau upper bounds, fourth-moment Gaussian Markov bounds, and continuity from above on finite prefixes yields uniform modulus control over all `n : ℕ`.
2. **Path-space tightness**: combining Dirac time-`0` marginals (`donskerWalk n X ω 0 = 0`) with the single-basepoint Arzelà–Ascoli tightness criterion on `C(unitInterval, ℝ)` yields tightness of `{P.map (donskerWalk n X) : n ∈ ℕ}`, together with positive and negative witnesses on `ℕ → ℝ`.

**Main declarations**

- `ProbabilityTheory.forall_modulusOfContinuity_donskerWalk_le`: uniform modulus-of-continuity tail bound for `P.map (donskerWalk n X)` over all `n : ℕ`.
- `ProbabilityTheory.isTightMeasureSet_range_map_donskerWalk`: tightness of `Set.range fun n : ℕ ↦ P.map (donskerWalk n X)` on `C(unitInterval, ℝ)`.
- `ProbabilityTheory.isTightMeasureSet_donskerWalk_probabilityMeasure`: `ProbabilityMeasure` coercion form of `ProbabilityTheory.isTightMeasureSet_range_map_donskerWalk`.
- `ProbabilityTheory.exists_iid_gaussian_isTightMeasureSet_donskerWalk`: non-vacuity witness on the nontrivial sequence space `ℕ → ℝ` with unit-variance Gaussian innovations.
- `ProbabilityTheory.exists_iid_memLp_two_not_isTightMeasureSet_donskerWalk`: sharpness witness on `ℕ → ℝ` showing failure of tightness when `P[X 0] = 0` is omitted.

**Literature-linked results**

- *theorem, exact match* — Proves uniform modulus-of-continuity tail bounds and Prokhorov tightness of normalized i.i.d. L2 Donsker walk laws, together with non-centered L2 non-tightness counterexamples. (5 declarations; Prokhorov 1956; Skorokhod 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Exponentially Weighted Uniform Metric on Half-Line Continuous Paths

`PaperLib.Probability.FunctionalLimit.WeightedRayMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FunctionalLimit/WeightedRayMetric.lean) · 47 public theorems · 6 definitions · 887 lines

Flags: 1 formalization caveat

This module develops the exponentially weighted uniform metric on the space `C(ℝ≥0, E)` of continuous paths on the nonnegative real half-line $[0, \infty)$ taking values in a pseudometric (or metric) space `E`:

1. **Truncated compact-interval uniform distance (`ContinuousMap.supDistOnIic`)**: for `x, y : C(ℝ≥0, E)` and `T : ℝ`, `ContinuousMap.supDistOnIic x y T` is the supremum of `dist (x s) (y s)` over the compact interval `Set.Iic T.toNNReal`, satisfying nonnegativity, attainment on `Set.Iic T.toNNReal`, monotonicity in `T`, symmetry, and the triangle inequality.
2. **Exponentially weighted uniform metric (`ContinuousMap.weightedRayDist`)**: integrating the truncated quantity `min 1 (supDistOnIic x y t)` against `Real.exp (-t)` on `(0, ∞)` yields a bounded `[0, 1]`-valued metric on `C(ℝ≥0, E)` (for `[MetricSpace E]`), together with explicit two-sided quantitative comparison bounds against `supDistOnIic x y T`.
3. **Metric wrapper and compact-open compatibility (`ContinuousMap.WeightedRay`)**: equips the type synonym `ContinuousMap.WeightedRay E` with `PseudoMetricSpace` / `MetricSpace` and Borel `MeasurableSpace`, proves that `weightedRayDist` metrizes uniform convergence on compact subsets of `ℝ≥0`, and constructs the canonical homeomorphism `WeightedRay E ≃ₜ C(ℝ≥0, E)` (and Borel measurable equivalence `WeightedRay E ≃ᵐ C(ℝ≥0, E)`).
4. **Probabilistic convergence bridge**: proves that uniform convergence in probability on every compact horizon `[0, T]` implies `MeasureTheory.TendstoInMeasure` in `WeightedRay E`, and deduces via `MeasureTheory.tendstoInMeasure_iff_tendstoInDistribution_of_ae_const` both `MeasureTheory.TendstoInDistribution` and convergence of expectations for bounded continuous functionals, illustrated with `[Nontrivial]` positive and negative witnesses on `C(ℝ≥0, ℝ)`.

**Main declarations**

- `ContinuousMap.supDistOnIic`, `ContinuousMap.supDistOnIic_def`, `ContinuousMap.supDistOnIic_nonneg`, `ContinuousMap.supDistOnIic_self`, `ContinuousMap.supDistOnIic_symm`, `ContinuousMap.dist_le_supDistOnIic`, `ContinuousMap.exists_mem_Iic_dist_eq_supDistOnIic`, `ContinuousMap.supDistOnIic_le_iff`, `ContinuousMap.supDistOnIic_mono`, `ContinuousMap.supDistOnIic_triangle`.
- `ContinuousMap.weightedRayDist`, `ContinuousMap.weightedRayDist_def`, `ContinuousMap.weightedRayDist_nonneg`, `ContinuousMap.weightedRayDist_self`, `ContinuousMap.weightedRayDist_symm`, `ContinuousMap.weightedRayDist_triangle`, `ContinuousMap.weightedRayDist_le_one`, `ContinuousMap.weightedRayDist_eq_zero_iff`.
- `ContinuousMap.weightedRayDist_le_min_one_supDistOnIic_add_exp`, `ContinuousMap.exp_mul_le_weightedRayDist_of_le_supDistOnIic`.
- `ContinuousMap.WeightedRay`, `ContinuousMap.WeightedRay.ofContinuousMap`, `ContinuousMap.WeightedRay.toContinuousMap`, `ContinuousMap.WeightedRay.instPseudoMetricSpace`, `ContinuousMap.WeightedRay.instMetricSpace`, `ContinuousMap.weightedRayDist_tendsto_zero_iff_compact_uniform`, `ContinuousMap.WeightedRay.toContinuousMapHomeomorph`, `ContinuousMap.WeightedRay.toContinuousMapMeasurableEquiv`.
- `MeasureTheory.tendstoInMeasure_weightedRay_of_forall_compact_uniform`, `MeasureTheory.tendstoInDistribution_weightedRay_of_forall_compact_uniform`, `MeasureTheory.tendsto_integral_weightedRay_of_forall_compact_uniform`, `MeasureTheory.tendsto_integral_bounded_continuous_weightedRay_of_forall_compact_uniform`, `MeasureTheory.tendsto_integral_continuousMap_of_forall_compact_uniform`, `MeasureTheory.tendstoInDistribution_continuousMap_of_forall_compact_uniform`.
- `ContinuousMap.exists_nontrivial_weightedRayDist_tendsto_zero_sup_one_witness`, `ContinuousMap.exists_nontrivial_weightedRayDist_not_tendsto_zero_witness`, `MeasureTheory.exists_nontrivial_tendstoInDistribution_weightedRay_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves bounded metric axioms, equivalence between weighted-ray metric convergence and uniform convergence on compact intervals, homeomorphic and Borel-isomorphic transfer to C(R>=0, E), and weak-convergence criteria. (47 declarations; Whitt 1970; Prokhorov 1956)

**Sources**: [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Whitt 1970](https://doi.org/10.1214/aoms/1177696970), *Weak Convergence of Probability Measures on the Function Space C[0, infty)*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


