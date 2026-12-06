# Gaussian Comparison

Area `PaperLib.Probability.GaussianComparison` of DeepMind's PaperLib: 9 modules, 190 public theorems, 22 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CGMT` | 17 | The Convex Gaussian Min-Max Theorem and Nonconvex Sharpness |
| `Concentration` | 16 | Sub-Exponential Gaussian Poincaré Concentration for CGMT Programs |
| `FiniteGordon` | 9 | Finite-Index Gordon Min-Max Comparison and Slepian's Inequality |
| `Gordon` | 24 | Bilinear Matrix Gordon Min-Max Comparison and Sharpness Witnesses |
| `MatrixSmallBall` | 4 | Gaussian Operator-Norm Tails and Uniform $\ell_1$ Small-Ball Bounds |
| `SimplexConjectures` | 58 | Regular Simplex Covariance Matrices, Spherical Cap Conjectures, and Implication Network |
| `SimplexLowDim` | 27 | Unconditional Low-Dimensional Cases of the Regular Simplex Conjectures |
| `Slepian` | 16 | Correlation Matrices, Slepian's Inequality, and the Šidák–Khatri Inequality |
| `SmoothIndicator` | 19 | Smooth Min-Max Product Indicator for Gordon Comparison |

### The Convex Gaussian Min-Max Theorem and Nonconvex Sharpness

`PaperLib.Probability.GaussianComparison.CGMT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianComparison/CGMT.lean) · 17 public theorems · 0 definitions · 1,358 lines

This module establishes the Convex Gaussian Min-Max Theorem (CGMT) for `gordonPrimalVal` and `gordonAuxVal` on nonempty compact convex sets, global Lipschitz bounds and continuity, and a $1 \times 1$ nonconvex counterexample to upper-tail CGMT.

**Main declarations**

- `ProbabilityTheory.gordonMinMax_eq_minimaxValue`, `ProbabilityTheory.gordonMinMax_weak_swap`, `ProbabilityTheory.gordonMinMax_weak_swap_of_isCompact`, `ProbabilityTheory.gordonMinMax_eq_maximinValue_of_convexOn_concaveOn`, `ProbabilityTheory.gordonMinMax_eq_iSup_iInf_of_convexOn_concaveOn`, `ProbabilityTheory.neg_gordonMinMax_eq_swap_of_convexOn_concaveOn`: weak and convex--concave compact minimax duality for `gordonMinMax`.
- `ProbabilityTheory.abs_gordonPrimalVal_sub_le`, `ProbabilityTheory.lipschitzWith_gordonPrimalVal`, `ProbabilityTheory.abs_gordonAuxVal_sub_le`, `ProbabilityTheory.lipschitzWith_gordonAuxVal`, `ProbabilityTheory.continuous_gordonPrimalVal_of_isCompact`, `ProbabilityTheory.continuous_gordonAuxVal_of_isCompact`: global Frobenius and Euclidean Lipschitz bounds and continuity for `gordonPrimalVal` and `gordonAuxVal`.
- `ProbabilityTheory.cgmt_measureReal_gt_le`, `ProbabilityTheory.cgmt_measureReal_ge_le`, `ProbabilityTheory.cgmt_measureReal_abs_sub_gt_le`, `ProbabilityTheory.cgmt_measureReal_abs_sub_ge_le`: Convex Gaussian Min-Max Theorem for upper tails and two-sided concentration transfer.
- `ProbabilityTheory.cgmt_nonconvex_upper_tail_counterexample`: $1 \times 1$ nonconvex sharpness counterexample showing failure of the upper-tail CGMT bound when `Convex ℝ S_x` is dropped.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Thrampoulidis, Abbasi & Hassibi 2018](https://doi.org/10.1109/tit.2018.2840720), *Precise Error Analysis of Regularized M-Estimators in High Dimensions*; [Thrampoulidis, Oymak & Hassibi 2014](https://doi.org/10.1109/isit.2014.6875386), *Simple error bounds for regularized noisy linear inverse problems*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*


### Sub-Exponential Gaussian Poincaré Concentration for CGMT Programs

`PaperLib.Probability.GaussianComparison.Concentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianComparison/Concentration.lean) · 16 public theorems · 1 definitions · 504 lines

This module establishes centered two-sided sub-gamma moment-generating control, $L^p$ and $L^1$ integrability, and sub-exponential Gaussian Poincaré tail concentration for `gordonPrimalVal` and `gordonAuxVal`, together with CGMT concentration transfer around the auxiliary expectation.

**Main declarations**

- `ProbabilityTheory.hasTwoSidedSubGammaMGF_gordonPrimalVal_sub_integral`, `ProbabilityTheory.hasTwoSidedSubGammaMGF_gordonAuxVal_sub_integral`: centered two-sided sub-gamma MGF control under `stdGaussianMatrix` and the decoupled product Gaussian law.
- `ProbabilityTheory.gordonPrimalVal_memLp`, `ProbabilityTheory.gordonAuxVal_memLp`, `ProbabilityTheory.integrable_gordonPrimalVal`, `ProbabilityTheory.integrable_gordonAuxVal`: $L^p$ and $L^1$ integrability on nonempty compact sets.
- `ProbabilityTheory.mgf_gordonPrimalVal_sub_integral_le`, `ProbabilityTheory.mgf_gordonAuxVal_sub_integral_le`, `ProbabilityTheory.measureReal_abs_gordonPrimalVal_sub_integral_ge_le`, `ProbabilityTheory.measureReal_abs_gordonPrimalVal_sub_integral_gt_le`, `ProbabilityTheory.measureReal_abs_gordonAuxVal_sub_integral_ge_le`, `ProbabilityTheory.measureReal_abs_gordonAuxVal_sub_integral_gt_le`: explicit MGF and Bernstein-type tail concentration around the mean.
- `ProbabilityTheory.gordonPrimalVal_eq_const_of_mul_eq_zero`, `ProbabilityTheory.gordonAuxVal_eq_const_of_mul_eq_zero`: constant-value collapse when `R_x * R_y = 0`.
- `ProbabilityTheory.cgmt_measureReal_abs_sub_integral_gt_le`, `ProbabilityTheory.cgmt_measureReal_abs_sub_integral_ge_le`: CGMT concentration transfer for `gordonPrimalVal` around the auxiliary expectation.

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Thrampoulidis, Abbasi & Hassibi 2018](https://doi.org/10.1109/tit.2018.2840720), *Precise Error Analysis of Regularized M-Estimators in High Dimensions*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*


### Finite-Index Gordon Min-Max Comparison and Slepian's Inequality

`PaperLib.Probability.GaussianComparison.FiniteGordon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianComparison/FiniteGordon.lean) · 9 public theorems · 0 definitions · 734 lines

This module establishes Gordon's finite-index Gaussian min-max comparison theorem for probability tails and expectations via trigonometric covariance interpolation and multivariate Gaussian integration by parts on `PaperLib.Probability.GaussianComparison.SmoothIndicator`, and specializes it to Slepian's comparison inequality (`|I| = 1`).

**Main declarations**

- `ProbabilityTheory.gordon_minmax_measureReal_ge_le`, `ProbabilityTheory.gordon_minmax_measureReal_lt_le`, `ProbabilityTheory.gordon_minmax_measureReal_le_le`, `ProbabilityTheory.gordon_minmax_integral_le`: finite-index Gordon min-max comparison for upper tails, strict/closed lower tails, and expectations of linearly parametrized Gaussian arrays.
- `ProbabilityTheory.slepian_sup'_measureReal_ge_le`, `ProbabilityTheory.slepian_sup'_measureReal_lt_le`, `ProbabilityTheory.slepian_sup'_measureReal_le_le`, `ProbabilityTheory.slepian_sup'_integral_le`: specialization to Slepian's inequality.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*; [Gordon 1988](https://doi.org/10.1007/bfb0081737), *On Milman's inequality and random subspaces which escape through a mesh in R^n*; [Kahane 1986](https://doi.org/10.1007/bf02772698), *Une inegalite du type de Slepian et Gordon sur les processus gaussiens*


### Bilinear Matrix Gordon Min-Max Comparison and Sharpness Witnesses

`PaperLib.Probability.GaussianComparison.Gordon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianComparison/Gordon.lean) · 24 public theorems · 5 definitions · 1,481 lines

Flags: 1 formalization caveat

This module lifts finite-index Gaussian min-max comparison (`PaperLib.Probability.GaussianComparison.FiniteGordon`) to bilinear matrix forms `gordonPrimalVal` and `gordonAuxVal` on finite and arbitrary nonempty compact subsets of `EuclideanSpace ℝ (Fin n)` and `EuclideanSpace ℝ (Fin m)`, and records 1-dimensional sharpness witnesses for both the factor `2` in tail comparisons and the radius remainder in expectation comparisons.

**Main declarations**

- `ProbabilityTheory.gordonPrimalKernel`, `ProbabilityTheory.gordonAuxKernel`, `ProbabilityTheory.gordonMinMax`, `ProbabilityTheory.gordonPrimalVal`, `ProbabilityTheory.gordonAuxVal`: primal and auxiliary bilinear Gaussian min-max kernels and programs on `EuclideanSpace ℝ (Fin n)` and `EuclideanSpace ℝ (Fin m)`.
- `ProbabilityTheory.gordon_finset_measureReal_lt_le`, `ProbabilityTheory.gordon_finset_measureReal_le_le`, `ProbabilityTheory.gordon_finset_integral_le`, `ProbabilityTheory.gordon_finset_integral_le_of_const_norm`: bilinear matrix Gordon comparisons on finite subsets.
- `ProbabilityTheory.gordon_compact_measureReal_lt_le`, `ProbabilityTheory.gordon_compact_measureReal_le_le`, `ProbabilityTheory.gordon_compact_integral_le`, `ProbabilityTheory.gordon_compact_integral_le_of_const_norm`: bilinear matrix Gordon comparisons on arbitrary nonempty compact sets via $\delta$-net approximation.
- `ProbabilityTheory.gordon_one_one_expectation_witness`, `ProbabilityTheory.gordon_prob_factor_one_sharp_witness`: $1 \times 1$ sharpness witnesses.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*; [Gordon 1988](https://doi.org/10.1007/bfb0081737), *On Milman's inequality and random subspaces which escape through a mesh in R^n*; [Kahane 1986](https://doi.org/10.1007/bf02772698), *Une inegalite du type de Slepian et Gordon sur les processus gaussiens*


### Gaussian Operator-Norm Tails and Uniform $\ell_1$ Small-Ball Bounds

`PaperLib.Probability.GaussianComparison.MatrixSmallBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianComparison/MatrixSmallBall.lean) · 4 public theorems · 0 definitions · 971 lines

This module proves three unconditional high-probability bounds for standard Gaussian random matrices under standard Lean axioms:

1. `ProbabilityTheory.opNorm_stdGaussianMatrix_gt_three_tendsto`: when `p n / n → γ < 1`, the event `‖G‖_op > 3 √n` has vanishing probability as `n → ∞`, combining Gaussian Poincaré variance control for the 1-Lipschitz operator norm with the Gordon–Chevet expectation bound.
2. `ProbabilityTheory.gordon_ellOne_smallBall_tendsto`: when `m n → ∞` and `1 ≤ m n` with `p n ≤ θ * m n` (`0 ≤ θ < 1`), there exists `c₀ > 0` such that the event `∃ h ∈ sphere 0 1, (m n)⁻¹ ∑ i, |(G h)_i| < c₀` has probability tending to `0`, proved via compact Gordon min-max comparison, clipped Gaussian integration by parts, the weak law of large numbers, and Poincaré variance control on the auxiliary Gaussian norm.
3. `ProbabilityTheory.measureReal_stdGaussianMatrix_submatrix_ellOne_eq`: arbitrary `m`-row submatrices selected by an injection `ι : Fin m ↪ Fin k` have the exact same $\ell_1$ small-ball event probability as `stdGaussianMatrix m p`.
4. `ProbabilityTheory.ellOne_smallBall_zero_cols`: boundary case `p = 0`, where the unit sphere is empty and the small-ball event is empty with probability `0`.

**Public declarations** (extracted from source; the module docstring lists none)

`opNorm_stdGaussianMatrix_gt_three_tendsto`, `ellOne_smallBall_zero_cols`, `gordon_ellOne_smallBall_tendsto`, `measureReal_stdGaussianMatrix_submatrix_ellOne_eq`

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gordon 1988](https://doi.org/10.1007/bfb0081737), *On Milman's inequality and random subspaces which escape through a mesh in R^n*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*; [Li & Linde 1999](https://doi.org/10.1214/aop/1022677459), *Approximation, Metric Entropy and Small Ball Estimates for Gaussian Measures*


### Regular Simplex Covariance Matrices, Spherical Cap Conjectures, and Implication Network

`PaperLib.Probability.GaussianComparison.SimplexConjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianComparison/SimplexConjectures.lean) · 58 public theorems · 9 definitions · 1,481 lines

Flags: 1 formalization caveat · states conjecture(s)

Develops regular simplex correlation matrices (`regularSimplexCorrMatrix`), inscribed regular spherical simplices (`simplexRowMatrix`), maximal inner products on the unit sphere (`sphereMaxInner`), canonical open-conjecture `ℕ → Prop` predicates (`SphericalCapCoveringConjecture`, `SimplexSphericalOrderConjecture`, `SimplexSphericalOrderRigidityConjecture`, `OneSidedGaussianMaxConjecture`, `SimplexMeanWidthConjecture`, `WeakSimplexConjecture`), and the proved structural and implication theorems connecting them.

**Main declarations**

- `ProbabilityTheory.regularSimplexCorrMatrix`, `ProbabilityTheory.simplexRowMatrix`, `ProbabilityTheory.isCorrelationMatrix_regularSimplexCorrMatrix`, `ProbabilityTheory.det_regularSimplexCorrMatrix`, `ProbabilityTheory.rank_regularSimplexCorrMatrix`, `ProbabilityTheory.isRegularSphericalSimplex_iff_simplexRowMatrix`, `ProbabilityTheory.exists_regularSphericalSimplex_sphere`, `InnerProductGeometry.IsRegularSphericalSimplex.transpose_mul_simplexRowMatrix`
- `ProbabilityTheory.sphereMaxInner`, `ProbabilityTheory.map_sphereMaxInner_eq_of_isRegularSphericalSimplex`, `ProbabilityTheory.uniformSphereMeasure_iUnion_closedSphericalCap_eq_of_isRegularSphericalSimplex`
- `InnerProductGeometry.IsRegularSphericalSimplex.inv_sub_one_le_sphereMaxInner`, `InnerProductGeometry.IsRegularSphericalSimplex.iUnion_closedSphericalCap_eq_univ`
- `ProbabilityTheory.SphericalCapCoveringConjecture`, `ProbabilityTheory.SimplexSphericalOrderConjecture`, `ProbabilityTheory.SimplexSphericalOrderRigidityConjecture`, `ProbabilityTheory.OneSidedGaussianMaxConjecture`, `ProbabilityTheory.SimplexMeanWidthConjecture`, `ProbabilityTheory.WeakSimplexConjecture`
- `ProbabilityTheory.exists_singular_correlationMatrix_le`, `ProbabilityTheory.exists_simplexRowMatrix_eq_of_isCorrelationMatrix_det_eq_zero`, `ProbabilityTheory.multivariateGaussian_le_eq_lintegral_chiMeasure`, `ProbabilityTheory.multivariateGaussian_regularSimplexCorrMatrix_nonpos`, `ProbabilityTheory.sphericalCapCoveringConjecture_iff_simplexSphericalOrderConjecture`, `ProbabilityTheory.simplexSphericalOrderConjecture_iff_rigidity`, `ProbabilityTheory.integral_sphereMaxInner_mono_of_cdf_le`, `ProbabilityTheory.SimplexSphericalOrderConjecture.oneSidedGaussianMax`, `ProbabilityTheory.SimplexSphericalOrderConjecture.{simplexMeanWidth,weakSimplex}`

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Balitskiy, Karasev & Tsigler 2017](https://openalex.org/W2585524917), *Optimality of codes with respect to error probability in Gaussian noise*; [Litvak 2017](https://doi.org/10.1007/978-3-319-71834-7_5), *Around the Simplex Mean Width Conjecture*; [Barthe 1998](https://doi.org/10.1007/s002080050166), *An extremal property of the mean width of the simplex*; [Slepian 1962](https://doi.org/10.1002/j.1538-7305.1962.tb02419.x), *The One-Sided Barrier Problem for Gaussian Noise*


### Unconditional Low-Dimensional Cases of the Regular Simplex Conjectures

`PaperLib.Probability.GaussianComparison.SimplexLowDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianComparison/SimplexLowDim.lean) · 27 public theorems · 2 definitions · 849 lines

Proves the full rigidity form of the Simplex Spherical Order conjecture and all its consequences (Spherical Cap Covering, One-Sided Gaussian Maximum, Simplex Mean Width, and Weak Simplex conjectures) unconditionally in dimensions `n = 2` and `n = 3` under standard Lean axioms, together with the explicit non-regular triangle witness on the unit circle `S¹ ⊂ ℝ²`.

**Main declarations**

- Dimension `n = 2`: `ProbabilityTheory.isRegularSphericalSimplex_finTwo_iff`, `ProbabilityTheory.sphereMaxInner_finTwo_of_isRegular`, `ProbabilityTheory.sphereMaxInner_finTwo_of_not_isRegular`, `ProbabilityTheory.uniformSphereMeasure_sphereMaxInner_finTwo_of_isRegular`, `ProbabilityTheory.uniformSphereMeasure_sphereMaxInner_finTwo_of_not_isRegular`, `ProbabilityTheory.simplexSphericalOrderConjecture_two`, `ProbabilityTheory.simplexSphericalOrderRigidityConjecture_two`, `ProbabilityTheory.sphericalCapCoveringConjecture_two`, `ProbabilityTheory.oneSidedGaussianMaxConjecture_two`, `ProbabilityTheory.simplexMeanWidthConjecture_two`, `ProbabilityTheory.weakSimplexConjecture_two`
- Dimension `n = 3`: `ProbabilityTheory.uniformSphereMeasure_closedSphericalCap_finTwo`, `ProbabilityTheory.disjoint_closedSphericalCap_of_isRegularSphericalSimplex_finThree`, `ProbabilityTheory.sphericalCapCoveringConjecture_three`, `ProbabilityTheory.simplexSphericalOrderConjecture_three`, `ProbabilityTheory.simplexSphericalOrderRigidityConjecture_three`, `ProbabilityTheory.oneSidedGaussianMaxConjecture_three`, `ProbabilityTheory.simplexMeanWidthConjecture_three`, `ProbabilityTheory.weakSimplexConjecture_three`
- Concrete non-regular triangle witness on `S¹`: `ProbabilityTheory.nonregularTriangleVertices`, `ProbabilityTheory.nonregularTriangleVertices_def`, `ProbabilityTheory.coe_nonregularTriangleVertices_apply`, `ProbabilityTheory.not_isRegularSphericalSimplex_nonregularTriangleVertices`, `ProbabilityTheory.uniformSphereMeasure_sphereMaxInner_nonregularTriangleVertices_half`, `ProbabilityTheory.uniformSphereMeasure_sphereMaxInner_regular_finThree_half`, `ProbabilityTheory.integral_sphereMaxInner_nonregularTriangleVertices`, `ProbabilityTheory.integral_sphereMaxInner_regular_finThree`, `ProbabilityTheory.nonregular_triangle_witness`

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Balitskiy, Karasev & Tsigler 2017](https://openalex.org/W2585524917), *Optimality of codes with respect to error probability in Gaussian noise*; [Litvak 2017](https://doi.org/10.1007/978-3-319-71834-7_5), *Around the Simplex Mean Width Conjecture*; [Slepian 1962](https://doi.org/10.1002/j.1538-7305.1962.tb02419.x), *The One-Sided Barrier Problem for Gaussian Noise*


### Correlation Matrices, Slepian's Inequality, and the Šidák–Khatri Inequality

`PaperLib.Probability.GaussianComparison.Slepian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianComparison/Slepian.lean) · 16 public theorems · 2 definitions · 1,457 lines

This module develops correlation matrices and the classical Gaussian comparison inequalities on `EuclideanSpace ℝ ι` and arbitrary probability spaces:

1. **Correlation matrices**: `ProbabilityTheory.IsCorrelationMatrix` characterizes real positive semidefinite matrices with unit diagonal, together with entrywise bounds (`|S i j| ≤ 1`, and strict inequality off the diagonal when positive definite) and stability under identity and principal submatrices.
2. **Slepian's inequality (1962)**: if `S₁` and `S₂` are positive-semidefinite matrices on a finite index type `ι` with matching diagonals `S₁ i i = S₂ i i` and entrywise order `S₁ i j ≤ S₂ i j`, then for every shared mean `m` and threshold vector `t : ι → ℝ`, $$ \mathcal{N}(m, S_1)(\{x : \forall i,\, x_i \le t_i\}) \le \mathcal{N}(m, S_2)(\{x : \forall i,\, x_i \le t_i\}). $$ The proof uses trigonometric interpolation $Z(\theta) = \cos\theta\, Y + \sin\theta\, X$ between independent Gaussian vectors realized via `CFC.sqrt`, coordinatewise Gaussian integration by parts, and smooth decreasing cutoffs built from `Real.smoothTransition` converging boundedly to the indicator of the lower orthant.
3. **Šidák–Khatri inequality (1967)**: derived cleanly from Royen's Gaussian correlation inequality (`PaperLib.Probability.GaussianCorrelation.Royen`), comparing the joint probability of an origin-symmetric coordinate rectangle against the product of its coordinate slab probabilities.
4. **Non-vacuity and sharpness witnesses**: positive $2 \times 2$ correlation comparison witness and a $2 \times 2$ positive-definite sharpness witness showing that the equal-diagonal assumption in Slepian's inequality is essential.

**Main declarations**

- `ProbabilityTheory.IsCorrelationMatrix`, `ProbabilityTheory.isCorrelationMatrix_def`, `ProbabilityTheory.isCorrelationMatrix_iff`, `ProbabilityTheory.IsCorrelationMatrix.posSemidef`, `ProbabilityTheory.IsCorrelationMatrix.diag_eq_one`, `ProbabilityTheory.IsCorrelationMatrix.isSymm`, `ProbabilityTheory.IsCorrelationMatrix.abs_le_one`, `ProbabilityTheory.IsCorrelationMatrix.abs_lt_one_of_posDef`, `ProbabilityTheory.isCorrelationMatrix_one`, `ProbabilityTheory.IsCorrelationMatrix.submatrix`: correlation matrix predicate and basic API.
- `ProbabilityTheory.multivariateGaussian_le_of_entrywise_le`, `ProbabilityTheory.multivariateGaussian_real_le_of_entrywise_le`, `ProbabilityTheory.HasGaussianLaw.measure_forall_le_of_cov_le`, `ProbabilityTheory.IsCorrelationMatrix.multivariateGaussian_one_le_of_nonneg`: Slepian's inequality for multivariate Gaussians, jointly Gaussian random vectors, and nonnegative correlation matrices.
- `ProbabilityTheory.multivariateGaussian_prod_abs_le_inter`, `ProbabilityTheory.HasGaussianLaw.prod_abs_le_measure_forall_abs_le`: the Šidák–Khatri inequality.
- `ProbabilityTheory.slepian_fin2_witness` and `ProbabilityTheory.slepian_not_equal_diag_witness`: positive and equal-diagonal sharpness witnesses on `Fin 2`.

**Sources**: [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [Slepian 1962](https://doi.org/10.1002/j.1538-7305.1962.tb02419.x), *The One-Sided Barrier Problem for Gaussian Noise*; [Kahane 1986](https://doi.org/10.1007/bf02772698), *Une inegalite du type de Slepian et Gordon sur les processus gaussiens*


### Smooth Min-Max Product Indicator for Gordon Comparison

`PaperLib.Probability.GaussianComparison.SmoothIndicator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianComparison/SmoothIndicator.lean) · 19 public theorems · 3 definitions · 399 lines

This module constructs the $C^2$ smooth indicator `ProbabilityTheory.gordonSmoothIndicator` of the min-max event $\min_{i \in I} \max_{j \in J} z_{ij} \ge c$ from the clamped quintic Hermite step `ProbabilityTheory.quinticStepScaled`, and establishes its uniform derivative bounds, continuity, directional derivatives, and signed mixed second partial derivatives.

**Main declarations**

- `ProbabilityTheory.gordonSmoothIndicator`, `ProbabilityTheory.gordonSmoothIndicator_def`, `ProbabilityTheory.gordonSmoothIndicator_nonneg`, `ProbabilityTheory.gordonSmoothIndicator_le_one`, `ProbabilityTheory.gordonSmoothIndicator_eq_one_of`, `ProbabilityTheory.gordonSmoothIndicator_eq_zero_of`, `ProbabilityTheory.continuous_gordonSmoothIndicator`: smooth product indicator and its pointwise indicator bounds.
- `ProbabilityTheory.gordonSmoothIndicatorPartial`, `ProbabilityTheory.gordonSmoothIndicatorPartial_def`, `ProbabilityTheory.gordonSmoothIndicatorPartial_nonneg`, `ProbabilityTheory.abs_gordonSmoothIndicatorPartial_le`, `ProbabilityTheory.continuous_gordonSmoothIndicatorPartial`, `ProbabilityTheory.hasDerivAt_gordonSmoothIndicator_comp`: first partial derivatives, nonnegativity, uniform bound, and chain rule.
- `ProbabilityTheory.gordonSmoothIndicatorPartial2`, `ProbabilityTheory.gordonSmoothIndicatorPartial2_def`, `ProbabilityTheory.gordonSmoothIndicatorPartial2_nonneg_of_ne`, `ProbabilityTheory.gordonSmoothIndicatorPartial2_nonpos_of_eq_ne`, `ProbabilityTheory.abs_gordonSmoothIndicatorPartial2_le`, `ProbabilityTheory.continuous_gordonSmoothIndicatorPartial2`, `ProbabilityTheory.hasDerivAt_gordonSmoothIndicatorPartial_comp`: second partial derivatives, opposite off-diagonal signs within and across rows, uniform bound, and chain rule.

**Sources**: [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*; [Kahane 1986](https://doi.org/10.1007/bf02772698), *Une inegalite du type de Slepian et Gordon sur les processus gaussiens*; [Chernozhukov, Chetverikov & Kato 2014](https://doi.org/10.1007/s00440-014-0565-9), *Comparison and anti-concentration bounds for maxima of Gaussian random vectors*


