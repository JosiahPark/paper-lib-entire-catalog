# Variational Analysis — StochasticEpiLower – WeakTangentCone

Area `PaperLib.Optimization.VariationalAnalysis` of DeepMind's PaperLib: 265 modules, 8,716 public theorems, 884 definitions. This file is part 5 of 5 (35 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `StochasticEpiLower` | 22 | Guarded Setwise Lower Approximation in Probability and Epi-Convergence |
| `StrictProtoDiff` | 64 | Paratingent Cones, Clarke Regular Tangent Cones, and Strict Protodifferentiability |
| `StrongConvexityDuality` | 96 | Strong Convexity, Smoothness Duality, and the Scalar Resolvent Average |
| `StrongEpsSubdifferential` | 69 | Strong Convexity Modulus, Quadratic Regularization of `ε`-Subdifferentials, and DC Descent |
| `StronglyConvexSet` | 41 | Strongly Convex Sets, Relative Strong Convexity, and Normal-Cone Lipschitz Bounds |
| `SubanalyticKL` | 17 | Subanalytic Sets and Nonsmooth Subanalytic Łojasiewicz Inequalities |
| `Subderivative` | 45 | Rockafellar Lower Subderivatives, Directional Derivatives, and Clarke Regularity |
| `SubdifferentialSum` | 14 | Thibault--Rockafellar Sum Theorem and Metric Slope Identification |
| `SubregularityCalculus` | 18 | Normal-Cone Calculus under Metric Subregularity and Polyhedral Error Bounds |
| `SubsmoothDistance` | 37 | Subsmooth Sets, Distance Subdifferential Geometry, and Weak Upper Hemicontinuity |
| `SubspaceContainingDeriv` | 34 | Subspace Containing (SC) Derivative and Polyhedral Normal-Cone Calculus |
| `SupportIntersection` | 29 | Support-Function Intersections, Infimal Convolution Attainment, and Tangency Sharpness |
| `SurjectiveChainRule` | 13 | Surjective Nonsmooth Chain Rules and Lipschitz-Jacobian Taylor Bounds |
| `SymmetricSubdifferential` | 60 | Primal $\varepsilon$-Normals, Hypographs, Upper and Symmetric Subdifferentials |
| `SymmetricTaylor` | 52 | $C^{1,1}$ Calculus, Second-Order Symmetric Subdifferentials, and Nonsmooth Taylor's Formula |
| `TangentConeCalculus` | 44 | Positive (Bouligand) Tangent Cone Calculus |
| `TangentSetProducts` | 19 | Tangent-Set Little-$o$, Distance, and Product Bridges |
| `ThermodynamicBarrier` | 45 | Thermodynamic Barrier, Minimizer Sets, and Inverse Minimum Eigenvalue |
| `ThresholdedLosses` | 25 | Thresholded Logarithmic and Huber Losses for Legendre Regularizers |
| `TikhonovRegularization` | 61 | Variational Tikhonov Regularization, Path Monotonicity, and Minimal-Norm Selection |
| `TikhonovTrajectory` | 52 | Nonlinear Convex Tikhonov Regularization: Regularity, Convergence, and Differentiability |
| `TiltStability` | 19 | Tilt-Stable Local Minimizers and Second-Order Subdifferential Characterization |
| `TraceRayleighKKT` | 26 | Generalized Trace Optimization, KKT Stationarity, and Affine Quadratic Minimization |
| `TwiceEpiDifferentiability` | 47 | Proximal Subdifferentials, Second Subderivatives, and Twice Epi-Differentiability |
| `TwoSidedKL` | 48 | Elementary Power-Norm Inequalities, Quasi-Additive Desingularizers, and Two-Sided KL Theory |
| `UnboundedKL` | 41 | Unbounded O-Minimal Kurdyka–Łojasiewicz Inequality |
| `UniformConvexity` | 99 | Uniform Monotonicity, Uniform Firm Nonexpansiveness, Uniform Convexity, and Uniform Smoothness |
| `UnionUsc` | 66 | Union Upper Semicontinuous Set-Valued Operators and Calmness |
| `UpperSubdiff` | 58 | Subdifferential Regularity, Upper Subdifferentials, and Lower/Upper-$C^1$/$C^2$ Functions |
| `VariationalPrinciple` | 32 | Quantitative Ekeland Principles, Smooth Palais–Smale Sequences, and Metric Slope Error Bounds |
| `VectorFieldProj` | 38 | Directional Vector-Field Projection onto Tangent Cones of Convex Sets |
| `WalkupWets` | 4 | Walkup–Wets Global Lipschitz Theorem for Convex Polyhedral Graphs |
| `WeakStarCone` | 81 | Weak-* Cones, Carathéodory Closedness, and Linear Infinite Farkas Lemmas |
| `WeakSubdifferential` | 35 | Weak Subdifferentials and Conic Support Functions |
| `WeakTangentCone` | 42 | Weak Sequential Tangent Cones, Dual Polar Cones, and Reflexive Polarity |

### Guarded Setwise Lower Approximation in Probability and Epi-Convergence

`PaperLib.Optimization.VariationalAnalysis.StochasticEpiLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/StochasticEpiLower.lean) · 22 public theorems · 1 definitions · 566 lines

This module develops a guarded setwise lower approximation in probability predicate `PaperLib.EpiConvergence.TendstoLowerInProbOn` for stochastic variational analysis and epi-convergence on topological and pseudometric spaces, avoiding unguarded totalized `sInf` defaults when the limit objective `Φ` is not bounded below on compact subsets. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.EpiConvergence.TendstoLowerInProbOn`: guarded setwise lower approximation in probability on `S`, quantifying over compact nonempty `C ⊆ S` and all finite lower bounds `b` of `Φ` on `C`.

**Main results**

- **Equivalent characterizations**: `PaperLib.EpiConvergence.tendstoLowerInProbOn_iff`, `PaperLib.EpiConvergence.tendstoLowerInProbOn_iff_bddBelow`, `PaperLib.EpiConvergence.tendstoLowerInProbOn_iff_strict_lt`, and `PaperLib.EpiConvergence.tendstoLowerInProbOn_iff_csInf`.
- **Structural properties and unconditional criteria**: `PaperLib.EpiConvergence.TendstoLowerInProbOn.mono_subset`, `PaperLib.EpiConvergence.TendstoLowerInProbOn.mono_ae`, `PaperLib.EpiConvergence.TendstoLowerInProbOn.anti_limit`, `PaperLib.EpiConvergence.tendstoLowerInProbOn_const`, and `PaperLib.EpiConvergence.tendstoLowerInProbOn_of_ae_le`.
- **Bridges to `VariationalAnalysis`**: `PaperLib.EpiConvergence.tendstoLowerInProbOn_of_legacy`, `PaperLib.EpiConvergence.tendstoLowerInProbOn_iff_legacy_of_bddBelow`, `PaperLib.EpiConvergence.tendstoLowerInProbOn_iff_legacy_of_lowerSemicontinuousOn`, `PaperLib.EpiConvergence.tendstoLowerInProbOn_of_forall_at`, `PaperLib.EpiConvergence.tendstoLowerInProb_sInf_of_tendstoLowerInProbOn`, `PaperLib.EpiConvergence.tendstoLowerInProbOn_of_uniform_tendstoLowerInProb`, and `PaperLib.EpiConvergence.tendstoLowerInProbOn_of_uniform_tendstoInMeasure`.
- **Argmin consistency and optimal-value convergence**: `PaperLib.EpiConvergence.tendsto_measure_infDist_argminOn_gt_zero_of_approx`, `PaperLib.EpiConvergence.tendsto_measure_infDist_argminOn_gt_zero`, `PaperLib.EpiConvergence.tendsto_measure_infDist_argminOn_gt_zero_of_tendstoInMeasure`, `PaperLib.EpiConvergence.tendsto_measureReal_infDist_argminOn_gt_zero`, `PaperLib.EpiConvergence.tendstoInMeasure_sInf_of_tendstoLowerInProbOn`, and `PaperLib.EpiConvergence.tendstoInMeasure_sInf_of_tendstoInMeasure`.

**Literature-linked results**

- *theorem, close match* — Pointwise-to-setwise lifting, lower convergence of infima, convergence in measure of optimal values, and consistency of empirical minimizers. (4 declarations; Vogel & Lachout 2003; Vogel & Lachout 2003)

**Sources**: [Vogel & Lachout 2003](https://openalex.org/W2295117481), *On continuous convergence and epi-convergence of random functions. Part I: Theory and relations*; [Vogel & Lachout 2003](https://openalex.org/W2185289098), *On continuous convergence and epi-convergence of random functions. Part II: Sufficient conditions and applications*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Paratingent Cones, Clarke Regular Tangent Cones, and Strict Protodifferentiability

`PaperLib.Optimization.VariationalAnalysis.StrictProtoDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/StrictProtoDiff.lean) · 64 public theorems · 7 definitions · 1,485 lines

This module develops strict first-order variational geometry in real topological vector spaces and normed spaces: Painlevé–Kuratowski upper and lower set limits (`pkLimsup`, `pkLiminf`), paratingent and Clarke regular tangent cones (`paratingentConeAt`, `clarkeRegularTangentConeAt`), strict graphical derivatives (`strictGraphicalDeriv`), strict protodifferentiability (`IsStrictlyProtodifferentiableAt`), the linear-subspace and tangent-cone coincidence chain along `𝓝[graph F] (x, y)`, and the finite-dimensional equivalence with strict Fréchet differentiability `HasStrictFDerivAt F L x` for locally Lipschitz single-valued maps.

**Main declarations**

- `VariationalAnalysis.pkLimsup`, `VariationalAnalysis.pkLiminf`, `VariationalAnalysis.isClosed_pkLimsup`, `VariationalAnalysis.isClosed_pkLiminf`, `VariationalAnalysis.mem_pkLimsup_nhdsWithin_iff_exists_seq`, `VariationalAnalysis.mem_pkLiminf_nhdsWithin_iff_forall_seq`, `VariationalAnalysis.paratingentConeAt`, `VariationalAnalysis.clarkeRegularTangentConeAt`, `VariationalAnalysis.pkLimsup_diffQuot_eq_paratingentConeAt`, `VariationalAnalysis.pkLiminf_diffQuot_eq_clarkeRegularTangentConeAt`, `VariationalAnalysis.isClosed_paratingentConeAt`, `VariationalAnalysis.isClosed_clarkeRegularTangentConeAt`, `VariationalAnalysis.neg_mem_paratingentConeAt`, `VariationalAnalysis.clarkeRegularTangentConeAt_subset_posTangentConeAt`, `VariationalAnalysis.posTangentConeAt_subset_paratingentConeAt`, `VariationalAnalysis.convex_clarkeRegularTangentConeAt`.
- `VariationalAnalysis.strictGraphicalDeriv`, `VariationalAnalysis.IsStrictlyProtodifferentiableAt`, `VariationalAnalysis.isStrictlyProtodifferentiableAt_iff_seq`, `VariationalAnalysis.isStrictlyProtodifferentiableAt_iff_paratingent_eq_clarkeRegular`, `VariationalAnalysis.posTangentConeSubmodule`, `VariationalAnalysis.tangentCone_chain_of_isStrictlyProtodifferentiableAt`, `VariationalAnalysis.isStrictlyProtodifferentiableAt_singleton_of_hasStrictFDerivAt`, `VariationalAnalysis.isStrictlyProtodifferentiableAt_singleton_iff_hasStrictFDerivAt`, `VariationalAnalysis.isStrictlyProtodifferentiableAt_sq_zero`, `VariationalAnalysis.not_isStrictlyProtodifferentiableAt_abs_zero`, `VariationalAnalysis.not_isStrictlyProtodifferentiableAt_Ici_zero`, `VariationalAnalysis.isStrictlyProtodifferentiableAt_diag_prod_zero`.

**Literature-linked results**

- *theorem, exact match* — Convexity of the Clarke tangent cone, closedness of strict graphical derivatives, and equivalence of strict protodifferentiability with paratingent-Clarke coincidence. (4 declarations; Rockafellar & Wets 1998; Aubin & Frankowska 2009)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Poliquin & Rockafellar 1996](https://doi.org/10.1090/s0002-9947-96-01544-9), *Prox-regular functions in variational analysis*; [Mordukhovich 2024](https://doi.org/10.1007/978-3-031-53476-8), *Second-Order Variational Analysis in Optimization, Variational Stability, and Control*; [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*


### Strong Convexity, Smoothness Duality, and the Scalar Resolvent Average

`PaperLib.Optimization.VariationalAnalysis.StrongConvexityDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/StrongConvexityDuality.lean) · 96 public theorems · 6 definitions · 1,445 lines

Extended-real strong convexity (`IsStronglyConvexWith`, `IsEpsConvex`), strong smoothness (`IsStronglySmoothWith`, `IsEpsSmooth`), extended-real set-valued strong monotonicity (`IsSetEpsMonotone`), the scalar resolvent average `scalarResolventAverage` $r_\mu(\boldsymbol{\alpha}, w) = \bigl(\sum_{i \in s} w_i (\alpha_i + \mu^{-1})^{-1}\bigr)^{-1} - \mu^{-1}$ over `[0, ∞]`, and Zălinescu's conjugate duality characterization across `0`, `(0, ∞)`, and `∞` (including the affine `L = 0` boundary case).

**Main declarations**

- Scalar resolvent average: `scalarResolventAverage`, `scalarResolventAverage_inv`, `scalarResolventAverage_mul`, `scalarResolventAverage_pos_iff`, `scalarResolventAverage_eq_top_iff`, `scalarResolventAverage_le_arithmetic_mean`, `harmonic_mean_le_scalarResolventAverage`.
- Strong convexity, smoothness, and extended monotonicity: `IsStronglyConvexWith`, `IsEpsConvex`, `IsStronglySmoothWith`, `IsEpsSmooth`, `IsSetEpsMonotone`, `opInv_subdifferential_fenchelConjugate`, `tfae_isStronglyConvexWith_pos`, `tfae_isEpsConvex_top`, `tfae_isEpsConvex`, `tfae_isStronglySmoothWith_nonneg`, plus nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Harmonic-arithmetic sandwich bounds for the scalar resolvent average and equivalence of extended-real strong convexity with StrongConvexOn. (4 declarations; Zalinescu 2002; Bauschke & Combettes 2017; Bauschke, Goebel, Lucet & Wang 2008)

**Sources**: [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Bauschke, Goebel, Lucet & Wang 2008](https://doi.org/10.1137/070687542), *The Proximal Average: Basic Theory*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Strong Convexity Modulus, Quadratic Regularization of `ε`-Subdifferentials, and DC Descent

`PaperLib.Optimization.VariationalAnalysis.StrongEpsSubdifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/StrongEpsSubdifferential.lean) · 69 public theorems · 5 definitions · 1,416 lines

Flags: 2 formalization caveats

On a real inner product space `E`, an extended-real functional `Φ : E → EReal` is `ρ`-strongly convex (`Optimization.IsStronglyConvexEReal Φ ρ`) when `0 ≤ ρ` and the quadratically shifted functional `x ↦ Φ x - (ρ / 2 * ‖x‖ ^ 2 : EReal)` has a convex real epigraph. Its supremal modulus `Optimization.strongConvexityModulus Φ` is unconditionally attained whenever `Φ` has convex real epigraph, and is finite whenever the effective domain contains two distinct points. Combining strong convexity with approximate subdifferentials gives the parametric `ε`-subgradient inequality, exact and bounded-domain quadratic regularization transfer bounds for `∂_ε(Φ + ρ/2 * ‖·‖^2)`, and the one-step descent, telescoping, and strong criticality calculus for DC optimization.

**Main declarations**

- **Extended-real strong convexity & modulus**: `Optimization.IsStronglyConvexEReal`, `Optimization.isStronglyConvexEReal_def`, `Optimization.isStronglyConvexEReal_iff`, `Optimization.IsStronglyConvexEReal.nonneg`, `Optimization.IsStronglyConvexEReal.convex_sub_half_norm_sq`, `Optimization.IsStronglyConvexEReal.convex_epigraph`, `Optimization.isStronglyConvexEReal_zero_iff`, `Optimization.IsStronglyConvexEReal.mono`, `Optimization.isStronglyConvexEReal_add_half_sq`, `Optimization.isStronglyConvexEReal_coe_iff`, `Optimization.isStronglyConvexEReal_coe_iff_of_nonneg`, `Optimization.IsStronglyConvexEReal.strongConvexOn_toReal`, `Optimization.IsStronglyConvexEReal.le_coe_sub_mul_norm_sq`, `Optimization.IsStronglyConvexEReal.toReal_le_sub_mul_norm_sq`, `Optimization.strongConvexityModulus`, `Optimization.strongConvexityModulus_def`, `Optimization.strongConvexityModulus_nonneg`, `Optimization.isStronglyConvexEReal_strongConvexityModulus`, `Optimization.bddAbove_isStronglyConvexEReal_of_exists_ne`, `Optimization.le_strongConvexityModulus_of_exists_ne`.
- **Strongly convex `ε`-subgradient inequality**: `Optimization.epsSubdifferential_stronglyConvex_ineq`, `Optimization.toReal_add_le_toReal_of_mem_epsSubdifferential_stronglyConvex`, `Optimization.epsSubdifferential_stronglyConvexModulus_ineq`, `Optimization.toReal_add_le_toReal_of_mem_epsSubdifferential_stronglyConvexModulus`, `Optimization.subdifferential_stronglyConvex_ineq`, `Optimization.toReal_add_le_toReal_of_mem_subdifferential_stronglyConvex`.
- **Quadratic regularization `ε`-subdifferential transfer**: `Optimization.epsSubdifferential_add_half_sq`, `Optimization.epsSubdifferential_sub_smul_of_add_half_sq`, `Optimization.subdifferential_add_half_sq_iff`.
- **DC criticality, local optimality, and step calculus**: `Optimization.IsCriticalPoint`, `Optimization.isCriticalPoint_def`, `Optimization.isCriticalPoint_iff`, `Optimization.IsCriticalPoint.mono`, `Optimization.IsStrongCriticalPoint`, `Optimization.isStrongCriticalPoint_def`, `Optimization.isStrongCriticalPoint_iff`, `Optimization.IsStrongCriticalPoint.mono`, `Optimization.IsStrongCriticalPoint.isCriticalPoint`, `Optimization.IsStrongCriticalPoint.isCriticalPoint_of_nonneg`, `Optimization.toReal_sub_le_of_mem_epsSubdifferential_inter`, `Optimization.IsStrongCriticalPoint.toReal_sub_le_of_inter_subdifferential`, `Optimization.dcStepGap`, `Optimization.dcStepGap_def`, `Optimization.dcStepGap_apply`, `Optimization.dcStepGap_sub_dcStepGap`, `Optimization.le_dcStepGap_of_mem_epsSubdifferential_stronglyConvex`, `Optimization.neg_le_dcStepGap_of_mem_epsSubdifferential`, `Optimization.dcStepGap_le_of_mem_epsSubdifferential_stronglyConvex`, `Optimization.dcStepGap_le_of_mem_epsSubdifferential`, `Optimization.dcStepGap_le_of_mem_epsSubdifferential_fenchelConjugate`, `Optimization.dcStepGap_le_of_mem_epsSubdifferential_fenchelConjugate_of_inGamma0`, `Optimization.neg_le_dcStepGap_of_mem_epsSubdifferential_next`, `Optimization.dcStep_descent_stronglyConvex`, `Optimization.dcStep_descent_stronglyConvex_exact`, `Optimization.mem_epsSubdifferential_of_dcStepGap_le`, `Optimization.mem_epsSubdifferential_of_neg_le_dcStepGap`, `Optimization.isCriticalPoint_of_dcStep_descent_le`, `Optimization.norm_sub_sq_le_of_dcStep_descent_le`, `Optimization.dcStep_sum_norm_sub_sq_le`, `Optimization.dcStep_min'_norm_sub_sq_le`, `Optimization.exists_lt_dcStep_norm_sub_sq_le`, `Optimization.dcStep_sum_norm_sub_sq_le_exact`, `Optimization.exists_lt_dcStep_norm_sub_sq_le_exact`, `Optimization.exists_lt_isCriticalPoint_of_dcStep`, `Optimization.isStrongCriticalPoint_of_mem_epsSubdifferential_fenchelConjugate`, `Optimization.mem_epsSubdifferential_fenchelConjugate_of_isStrongCriticalPoint`, `Optimization.isStrongCriticalPoint_iff_mem_epsSubdifferential_fenchelConjugate_of_isMinOn`, `Optimization.exists_mem_subdifferential_fenchelConjugate_of_isStrongCriticalPoint`, `Optimization.isStrongCriticalPoint_iff_exists_mem_epsSubdifferential_fenchelConjugate`.
- **Witnesses**: `Optimization.strongConvexityModulus_mul_half_norm_sq`, `Optimization.strongConvexityModulus_half_norm_sq_eq_one`, `Optimization.not_isStronglyConvexEReal_half_norm_sq_of_gt`, `Optimization.epsSubdifferential_sub_smul_sharpness_euclideanTwo`, `Optimization.exists_isCriticalPoint_not_isStrongCriticalPoint_euclideanTwo`.

**Literature-linked results**

- *theorem, exact match* — Quadratic lower bounds for epsilon-subgradients of strongly convex functions and exact shift formulas under half-squared-norm regularization. (4 declarations; Hiriart-Urruty & Lemaréchal 2001; Zalinescu 2002)

**Sources**: [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*


### Strongly Convex Sets, Relative Strong Convexity, and Normal-Cone Lipschitz Bounds

`PaperLib.Optimization.VariationalAnalysis.StronglyConvexSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/StronglyConvexSet.lean) · 41 public theorems · 3 definitions · 817 lines

Geometric theory of strongly convex sets and relatively strongly convex sets in real inner product spaces following Vial (*J. Math. Econom.* 9 (1982), 187–205), together with normalized-vector Lipschitz bounds, normal-cone hypomonotonicity and Lipschitz inverse-mapping inequalities, unique attainment and Lipschitz stability of linear support-function maximizers, and exact ball/slice sharpness witnesses.

**Main declarations**

- **Normalized vector Lipschitz bound**: `Optimization.norm_normalize_sub_normalize_le`, `Optimization.norm_normalize_sub_normalize_le_of_norm_ge`.
- **Strongly convex sets and Vial's normal-cone inequality**: `Optimization.IsRadiusStronglyConvexSet`, `Optimization.IsRadiusStronglyConvexSet.convex`, `Optimization.IsRadiusStronglyConvexSet.mono`, `Optimization.IsRadiusStronglyConvexSet.norm_sub_sq_div_le_inner_of_mem_normalCone`, `Optimization.IsRadiusStronglyConvexSet.norm_sub_le_of_mem_normalCone`, `Optimization.IsRadiusStronglyConvexSet.norm_sub_le_of_isMaxOn_inner`, `Optimization.IsRadiusStronglyConvexSet.existsUnique_isMaxOn_inner`.
- **Relatively strongly convex sets and relative normal cone**: `Optimization.IsRelStronglyConvexSet`, `Optimization.IsRelStronglyConvexSet.convex`, `Optimization.IsRadiusStronglyConvexSet.isRelStronglyConvexSet`, `Optimization.isRadiusStronglyConvexSet_iff_isRelStronglyConvexSet_of_affineSpan_eq_top`, `Optimization.relNormalCone`, `Optimization.IsRelStronglyConvexSet.norm_sub_sq_div_le_inner_of_mem_relNormalCone`, `Optimization.IsRelStronglyConvexSet.norm_sub_le_of_mem_relNormalCone`, `Optimization.IsRelStronglyConvexSet.norm_sub_le_of_isMaxOn_inner`, `Optimization.IsRelStronglyConvexSet.eq_of_isMaxOn_inner`, `Optimization.IsRelStronglyConvexSet.existsUnique_isMaxOn_inner`.
- **Closed-ball witnesses, affine slices, and sharpness**: `Optimization.isRadiusStronglyConvexSet_closedBall`, `Optimization.not_isRadiusStronglyConvexSet_closedBall_of_lt`, `Optimization.closedBall_vial_equality_of_norm_eq_one`, `Optimization.IsRelStronglyConvexSet.inter_affineSubspace`, `Optimization.isRelStronglyConvexSet_inter_affineSubspace`, `Optimization.exists_isRelStronglyConvexSet_not_isRadiusStronglyConvexSet_euclideanSpace`.

**Literature-linked results**

- *theorem, exact match* — Quadratic normal-cone inequality and Lipschitz stability of linear maximization over relatively strongly convex sets. (4 declarations; Vial 1982)

**Sources**: [Vial 1982](https://doi.org/10.1016/0304-4068(82)90026-x), *Strong convexity of sets and functions*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Poliquin, Rockafellar & Thibault 2000](https://doi.org/10.1090/s0002-9947-00-02550-2), *Local differentiability of distance functions*


### Subanalytic Sets and Nonsmooth Subanalytic Łojasiewicz Inequalities

`PaperLib.Optimization.VariationalAnalysis.SubanalyticKL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/SubanalyticKL.lean) · 17 public theorems · 4 definitions · 1,100 lines

Defines subanalytic sets (`PaperLib.Optimization.VariationalAnalysis.SubanalyticAt` and `PaperLib.Optimization.VariationalAnalysis.IsSubanalytic`) as local coordinate projections of bounded `TauCeti.IsSemianalytic` sets, proves that bounded subanalytic sets pull back to sets definable in $\mathbb{R}_{\mathrm{an}}$, and deduces the Bierstone–Milman compact comparison Łojasiewicz inequality and the Bolte–Daniilidis–Lewis nonsmooth subanalytic limiting-subdifferential Łojasiewicz inequality under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.VariationalAnalysis.SubanalyticAt`: local subanalyticity of `s ⊆ E` at `x : E` via bounded `TauCeti.IsSemianalytic` lifts in `E × (Fin m → ℝ)`.
- `PaperLib.Optimization.VariationalAnalysis.IsSubanalytic`: global subanalyticity (`∀ x, ...`).

**Main results**

- Inside `PaperLib.Optimization.VariationalAnalysis`:
- `subanalyticAt_iff`, `isSubanalytic_iff`, `IsSubanalytic.subanalyticAt`, `SubanalyticAt.congr_nhds`, `subanalyticAt_empty`, `isSubanalytic_empty`, `SubanalyticAt.inter`, `IsSubanalytic.inter`, `IsSubanalytic.of_isSemianalytic`, `isSubanalytic_graphOn_closedBall_of_analyticOn`, `isSubanalytic_closedBall_indicator_graph_of_analyticOn`, `isDefinable_restrictedAnalytic_of_isBounded_isSubanalytic`: closure properties, analytic closed-ball graphs, and the bounded $\mathbb{R}_{\mathrm{an}}$ definability bridge.
- `exists_abs_rpow_le_of_isCompact_isSubanalytic_graph`, `exists_rpow_le_of_isCompact_isSubanalytic_graph`: Bierstone–Milman compact subanalytic comparison Łojasiewicz inequalities.
- `exists_subdiff_lojasiewiczAt_of_ne_top_of_isSubanalytic_graph`, `exists_subdiff_lojasiewiczAt_of_isSubanalytic_graph`: Bolte–Daniilidis–Lewis nonsmooth subanalytic limiting-subdifferential Łojasiewicz inequalities.
- `exists_nontrivial_subanalytic_nonsmooth_kl`: non-differentiable transcendental subanalytic KL witness `ι_{[-1, 1]} + |sin x|`.

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Rockafellar Lower Subderivatives, Directional Derivatives, and Clarke Regularity

`PaperLib.Optimization.VariationalAnalysis.Subderivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/Subderivative.lean) · 45 public theorems · 3 definitions · 1,316 lines

Flags: 1 formalization caveat

This module develops Rockafellar's lower subderivative, one-sided directional derivatives, Clarke regularity, convex Clarke regularity, and the Rockafellar–Wets regularity criterion for functions on real topological, seminormed, and finite-dimensional normed vector spaces:

1. **Rockafellar's lower subderivative (`VariationalAnalysis.rockafellarSubderiv`)**: domain-guarded lower subderivative `df(x₀; h)` in `EReal`, real-valued specialization, positive homogeneity, vanishing at zero when finite, lower semicontinuity in direction, and the lower-Lipschitz bound from finiteness at `0`.
2. **One-sided directional derivatives (`VariationalAnalysis.HasDirDerivAt`, `VariationalAnalysis.dirDeriv`)**: filter limit predicate and `limUnder` value along `𝓝[>] (0 : ℝ)`, uniqueness, positive homogeneity, and the chain `rockafellarSubderiv ≤ dirDeriv ≤ clarkeDirDeriv`.
3. **Clarke regularity characterizations** (extending `VariationalAnalysis.IsClarkeRegularAt` from `PaperLib.Optimization.VariationalAnalysis.ClarkeRegularity`): characterizations in terms of finite directional derivatives (`VariationalAnalysis.isClarkeRegularAt_of_forall_hasDirDerivAt_eq`, `VariationalAnalysis.isClarkeRegularAt_iff_of_isLocallyLipschitzAt`, `VariationalAnalysis.IsClarkeRegularAt.hasDirDerivAt`), together with regularity of globally convex locally Lipschitz functions.
4. **Rockafellar–Wets regularity criterion (`VariationalAnalysis.rockafellarWets_regularity_iff`)**: characterization on open subsets of finite-dimensional real normed spaces via existence and upper semicontinuity of directional derivatives, joint upper semicontinuity on `O ×ˢ Set.univ`, and agreement of the joint limit, Rockafellar subderivative, directional derivative, and Clarke directional derivative.
5. **Non-vacuity and sharpness witnesses**: exact computation for `t ↦ |t|` at `0`, smooth quadratic `t ↦ t ^ 2`, and non-regularity of `t ↦ -|t|` at `0`.

**Main declarations**

- `VariationalAnalysis.rockafellarSubderiv`, `VariationalAnalysis.rockafellarSubderiv_def`, `VariationalAnalysis.rockafellarSubderiv_coe`, `VariationalAnalysis.rockafellarSubderiv_zero_right`, `VariationalAnalysis.rockafellarSubderiv_smul_of_pos`, `VariationalAnalysis.lowerSemicontinuous_rockafellarSubderiv`, `VariationalAnalysis.exists_pos_lowerBound_rockafellarSubderiv`.
- `VariationalAnalysis.HasDirDerivAt`, `VariationalAnalysis.dirDeriv`, `VariationalAnalysis.hasDirDerivAt_def`, `VariationalAnalysis.hasDirDerivAt_iff`, `VariationalAnalysis.HasDirDerivAt.dirDeriv_eq`, `VariationalAnalysis.HasDirDerivAt.unique`, `VariationalAnalysis.HasDirDerivAt.smul_right_of_pos`, `VariationalAnalysis.HasDirDerivAt.rockafellarSubderiv_le`, `VariationalAnalysis.HasDirDerivAt.le_clarkeDirDeriv`.
- `VariationalAnalysis.isClarkeRegularAt_of_forall_hasDirDerivAt_eq`, `VariationalAnalysis.isClarkeRegularAt_iff_of_isLocallyLipschitzAt`, `VariationalAnalysis.IsClarkeRegularAt.hasDirDerivAt`, `VariationalAnalysis.isClarkeRegularAt_of_hasStrictFDerivAt`, `VariationalAnalysis.isClarkeRegularAt_of_convexOn_of_isLocallyLipschitzAt`.
- `VariationalAnalysis.rockafellarWets_regularity_iff`, `VariationalAnalysis.upperSemicontinuousOn_toReal_clarkeDirDeriv`, `VariationalAnalysis.upperSemicontinuousOn_dirDeriv_prod_of_isClarkeRegularAt`, `VariationalAnalysis.tendsto_dirDeriv_prod_of_hasDirDerivAt_of_isLocallyLipschitzAt`, `VariationalAnalysis.rockafellarSubderiv_eq_dirDeriv_of_hasDirDerivAt_of_isLocallyLipschitzAt`, `VariationalAnalysis.clarkeDirDeriv_eq_dirDeriv_of_isClarkeRegularAt`, `VariationalAnalysis.rockafellarWets_regularity_moreover`, `VariationalAnalysis.rockafellarWets_regularity_moreover_of_upperSemicontinuousOn`.
- `VariationalAnalysis.isClarkeRegularAt_norm_real_zero`, `VariationalAnalysis.isClarkeRegularAt_sq`, `VariationalAnalysis.not_isClarkeRegularAt_neg_abs_zero_rw`, `VariationalAnalysis.not_upperSemicontinuousAt_dirDeriv_neg_abs_zero`.

**Literature-linked results**

- *theorem, exact match* — Coincidence of Clarke and one-sided directional derivatives under Clarke regularity, regularity of locally Lipschitz convex functions, and subderivative equality. (4 declarations; Rockafellar & Wets 1998; Rockafellar 1980; Clarke 1990)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Rockafellar 1980](https://doi.org/10.4153/cjm-1980-020-7), *Generalized Directional Derivatives and Subgradients of Nonconvex Functions*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*


### Thibault--Rockafellar Sum Theorem and Metric Slope Identification

`PaperLib.Optimization.VariationalAnalysis.SubdifferentialSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/SubdifferentialSum.lean) · 14 public theorems · 0 definitions · 574 lines

Thibault--Rockafellar subdifferential sum rule, $F$-regularity sum theorem, minimal-norm subgradient attainment via weak-$*$ compactness, and coincidence of the local metric slope with the minimal dual norm of Clarke--Rockafellar subgradients on real normed spaces, all proved under standard Lean axioms.

**Main results**

- **Sum rules & $F$-regularity preservation**: `PaperLib.VariationalAnalysis.clarkeRockafellarSubdiff_add_coe_subset`, `PaperLib.VariationalAnalysis.IsFrechetRegularAt.add_coe`, `PaperLib.VariationalAnalysis.clarkeRockafellarSubdiff_add_coe_of_isFrechetRegularAt`, `PaperLib.VariationalAnalysis.IsFrechetRegular.add_coe`, `PaperLib.VariationalAnalysis.clarkeRockafellarSubdiff_add_coe`.
- **Minimal-norm attainment & slope identification**: `PaperLib.VariationalAnalysis.isClosed_preimage_toStrongDual_clarkeRockafellarSubdiff`, `PaperLib.VariationalAnalysis.convex_clarkeRockafellarSubdiff`, `PaperLib.VariationalAnalysis.exists_isLeast_norm_clarkeRockafellarSubdiff`, `PaperLib.VariationalAnalysis.effDomSlope_subset_effDomSubdiff_and_exists_norm_le`, `PaperLib.VariationalAnalysis.IsFrechetRegularAt.mem_effDomSlope_iff_mem_effDomSubdiff`, `PaperLib.VariationalAnalysis.IsFrechetRegularAt.exists_isLeast_norm_eq_localSlope`, `PaperLib.VariationalAnalysis.IsFrechetRegular.effDomSlope_eq_effDomSubdiff`.
- **Concrete `[Nontrivial]` witnesses**: `PaperLib.VariationalAnalysis.exists_nontrivial_isFrechetRegular`, `PaperLib.VariationalAnalysis.exists_nontrivial_not_isFrechetRegular`.

**Literature-linked results**

- *theorem, exact match* — Sum rule, convexity, minimal-norm element attainment, and equality between minimal dual subgradient norm and local metric slope under Frechet regularity. (5 declarations; Rockafellar 1980; Thibault 1991; Aussel, Corvellec & Lassonde 1995)

**Sources**: [Rockafellar 1980](https://doi.org/10.4153/cjm-1980-020-7), *Generalized Directional Derivatives and Subgradients of Nonconvex Functions*; [Thibault 1991](https://doi.org/10.1137/0329056), *On Subdifferentials of Optimal Value Functions*; [Aussel, Corvellec & Lassonde 1995](https://doi.org/10.1090/s0002-9947-1995-1307998-0), *Mean Value Property and Subdifferential Criteria for Lower Semicontinuous Functions*; [Penot 2012](https://doi.org/10.1007/978-1-4614-4538-8), *Calculus Without Derivatives*


### Normal-Cone Calculus under Metric Subregularity and Polyhedral Error Bounds

`PaperLib.Optimization.VariationalAnalysis.SubregularityCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/SubregularityCalculus.lean) · 18 public theorems · 1 definitions · 1,459 lines

First-order Fréchet and Mordukhovich limiting normal-cone preimage chain rules under metric subregularity (Ioffe–Outrata calculus), sequential graph closure of limiting normal cones, norm-map limiting subdifferential chain rules, Hoffman polyhedral metric subregularity for affine non-positive orthant systems, and non-vacuity and $C^1$-sharpness witnesses:

1. **Fréchet normal-cone preimage chain rule**: pullback of Fréchet normals along Fréchet differentiable mappings in normed spaces (`comp_fderiv_mem_frechetNormalCone_preimage`) and inner-product adjoint form (`adjoint_mem_innerFrechetNormalCone_preimage`).
2. **Sequential graph closure and norm-composition chain rule**: sequential graph closure of `limitingNormalCone` and `innerLimitingNormalCone` (`mem_limitingNormalCone_of_tendsto`, `mem_innerLimitingNormalCone_of_tendsto`), and the subdifferential chain rule for `‖H ·‖` (`innerLimitingSubdiff_norm_comp_subset`) via range orthogonal projections and compactness.
3. **Ioffe–Outrata limiting normal-cone chain rule under metric subregularity**: `innerLimitingNormalCone_preimage_subset_of_isMetricallySubregularAt` and its dual form `limitingNormalCone_preimage_subset_of_isMetricallySubregularAt` for $C^1$ maps with closed codomain targets under metric subregularity of `x ↦ (F x - ·) '' D` at `(xBar, 0)`, together with normal regularity and exact equality when `D` is convex (`innerNormalCone_preimage_eq_of_convex_isMetricallySubregularAt`, `innerFrechetNormalCone_preimage_eq_of_convex_isMetricallySubregularAt`, `isNormallyRegularAt_preimage_of_convex_isMetricallySubregularAt`).
4. **Hoffman polyhedral metric subregularity and non-positive orthant normal cones**: explicit characterization of `innerLimitingNormalCone` on the non-positive orthant (`mem_innerLimitingNormalCone_nonposOrthant_iff`), global Hoffman metric subregularity for affine orthant constraints (`isMetricallySubregularAt_affine_sub_nonposOrthant`), and exact adjoint normal-cone representation (`mem_innerLimitingNormalCone_affine_nonposOrthant_iff`).
5. **Non-vacuity and $C^1$-regularity sharpness witnesses**: a nonlinear non-surjective metrically subregular witness on `EuclideanSpace ℝ (Fin 2)` (`exists_nontrivial_subregularity_normalCone_chain`) and a differentiable but non-$C^1$ oscillating counterexample on `EuclideanSpace ℝ (Fin 1)` (`not_innerLimitingNormalCone_preimage_subset_of_not_contDiffAt`).

**Main declarations**

- `VariationalAnalysis.comp_fderiv_mem_frechetNormalCone_preimage`, `VariationalAnalysis.adjoint_mem_innerFrechetNormalCone_preimage`, `VariationalAnalysis.adjoint_fderiv_mem_innerFrechetNormalCone_preimage`.
- `VariationalAnalysis.mem_limitingNormalCone_of_tendsto`, `VariationalAnalysis.mem_innerLimitingNormalCone_of_tendsto`, `VariationalAnalysis.mem_of_isClosed_of_mem_innerLimitingNormalCone`, `VariationalAnalysis.innerLimitingSubdiff_norm_comp_subset`.
- `VariationalAnalysis.innerLimitingNormalCone_preimage_subset_of_isMetricallySubregularAt`, `VariationalAnalysis.limitingNormalCone_preimage_subset_of_isMetricallySubregularAt`, `VariationalAnalysis.innerNormalCone_preimage_eq_of_convex_isMetricallySubregularAt`, `VariationalAnalysis.innerFrechetNormalCone_preimage_eq_of_convex_isMetricallySubregularAt`, `VariationalAnalysis.isNormallyRegularAt_preimage_of_convex_isMetricallySubregularAt`.
- `VariationalAnalysis.mem_innerLimitingNormalCone_nonposOrthant_iff`, `VariationalAnalysis.isMetricallySubregularAt_affine_sub_nonposOrthant`, `VariationalAnalysis.mem_innerLimitingNormalCone_affine_nonposOrthant_iff`, `VariationalAnalysis.mem_innerLimitingNormalCone_affine_nonposOrthant_iff'`.
- `VariationalAnalysis.exists_nontrivial_subregularity_normalCone_chain`, `VariationalAnalysis.not_innerLimitingNormalCone_preimage_subset_of_not_contDiffAt`.

**Literature-linked results**

- *theorem, exact match* — Preimage limiting normal-cone calculus under metric subregularity and exact normal-cone formula for affine inequality systems via Hoffman subregularity. (5 declarations; Ioffe & Outrata 2008; Hoffman 1952; Ioffe 2017)

**Sources**: [Ioffe & Outrata 2008](https://doi.org/10.1007/s11228-008-0076-x), *On Metric and Calmness Qualification Conditions in Subdifferential Calculus*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*; [Ioffe 2017](https://doi.org/10.1007/978-3-319-64277-2), *Variational Analysis of Regular Mappings*; [Hoffman 1952](https://doi.org/10.6028/jres.049.027), *On approximate solutions of systems of linear inequalities*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*


### Subsmooth Sets, Distance Subdifferential Geometry, and Weak Upper Hemicontinuity

`PaperLib.Optimization.VariationalAnalysis.SubsmoothDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/SubsmoothDistance.lean) · 37 public theorems · 5 definitions · 1,462 lines

Hilbert-space nonsmooth distance geometry for uniformly and equi-uniformly subsmooth sets and positively $\alpha$-far sets:

1. **Norm-to-weak closed graph and upper hemicontinuity**: weak closed-graph transfer (`mem_clarkeGradSubdiff_of_tendsto_toWeakSpace`), weak compactness (`isCompact_toWeakSpace_clarkeGradSubdiff`), norm-to-weak upper hemicontinuity (`upperHemicontinuous_clarkeGradSubdiff_toWeakSpace`), and a weak-compact sum rule (`upperHemicontinuousAt_add_toWeakSpace`).
2. **Distance normal-cone representation**: Clarke tangent cone equivalence via `clarkeDirDeriv (infDist · S)`, Fréchet and Mordukhovich normal-cone inclusions into `clarkeNormalCone`, and the conic-closure representation `clarkeNormalCone_eq_closure_nonneg_smul_clarkeGradSubdiff_infDist`.
3. **Positively $\alpha$-far and equi-uniformly subsmooth sets**: `openTube`, `IsPositivelyAlphaFar`, `IsPositivelyAlphaFarFamily`, `IsUniformlySubsmooth`, `IsEquiUniformlySubsmooth`, proximal-to-Clarke normal approximation via Ekeland's variational principle and the Asplund sum rule, and the unconditional Jourani–Vilches lower bound (`exists_pos_isPositivelyAlphaFarFamily_of_isEquiUniformlySubsmooth`).

**Main declarations**

- `VariationalAnalysis.mem_clarkeGradSubdiff_of_tendsto_toWeakSpace`, `VariationalAnalysis.isCompact_toWeakSpace_clarkeGradSubdiff`, `VariationalAnalysis.upperHemicontinuousAt_clarkeGradSubdiff_toWeakSpace`, `VariationalAnalysis.upperHemicontinuous_clarkeGradSubdiff_toWeakSpace`, `VariationalAnalysis.upperHemicontinuousAt_add_toWeakSpace`, `VariationalAnalysis.isClosed_add_of_isClosed_convex_isBounded`.
- `VariationalAnalysis.clarkeDirDeriv_infDist_le_zero_iff_mem_clarkeTangentCone`, `VariationalAnalysis.clarkeTangentCone_eq_polarCone_clarkeGradSubdiff_infDist`, `VariationalAnalysis.innerFrechetNormalCone_subset_clarkeNormalCone`, `VariationalAnalysis.mordukhovichNormalCone_subset_clarkeNormalCone`, `VariationalAnalysis.clarkeNormalCone_eq_closure_nonneg_smul_clarkeGradSubdiff_infDist`, `VariationalAnalysis.toWeakSpace_clarkeNormalCone_eq_closure`.
- `VariationalAnalysis.openTube`, `VariationalAnalysis.IsPositivelyAlphaFar`, `VariationalAnalysis.IsPositivelyAlphaFarFamily`, `VariationalAnalysis.IsUniformlySubsmooth`, `VariationalAnalysis.IsEquiUniformlySubsmooth`, `VariationalAnalysis.exists_mem_clarkeNormalCone_near_infDist`, `VariationalAnalysis.clarkeGradSubdiff_infDist_eq_clarkeNormalCone_inter_closedBall`, `VariationalAnalysis.exists_pos_isPositivelyAlphaFarFamily_of_isEquiUniformlySubsmooth`, `VariationalAnalysis.exists_pos_isPositivelyAlphaFar_of_isUniformlySubsmooth`, `VariationalAnalysis.exists_pos_isPositivelyAlphaFarFamily_of_sqrt_lt`.

**Literature-linked results**

- *theorem, exact match* — Distance-subgradient lower norm bounds for positively alpha-far sets and characterization of uniform subsmoothness. (4 declarations; Aussel, Daniilidis & Thibault 2004)

**Sources**: [Aussel, Daniilidis & Thibault 2004](https://doi.org/10.1090/s0002-9947-04-03718-3), *Subsmooth sets: Functional characterizations and related concepts*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Penot 2012](https://doi.org/10.1007/978-1-4614-4538-8), *Calculus Without Derivatives*


### Subspace Containing (SC) Derivative and Polyhedral Normal-Cone Calculus

`PaperLib.Optimization.VariationalAnalysis.SubspaceContainingDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/SubspaceContainingDeriv.lean) · 34 public theorems · 6 definitions · 1,349 lines

This module develops graphical smoothness, the Gfrerer–Outrata Subspace Containing (SC) derivative for set-valued mappings on finite-dimensional real inner product spaces, graph-inversion symmetry for both SC derivatives and primal limiting normal cones, and the Poliquin–Rockafellar / Gfrerer–Outrata polyhedral normal-cone calculus:

1. **Euclidean product-space subspace constructors**: `prodSubmoduleL2` and `swapSubmoduleL2` on `WithLp 2 (H × H)`, together with their membership characterizations, `finrank` formulas, orthogonality laws, and involution identities.
2. **Graphical smoothness, SC derivative, and graph inversion**: `IsGraphicallySmoothAt` and `scDerivative` (Gfrerer–Outrata 2022, Definitions 3.1 and 3.3), connection to `VariationalAnalysis.graphicalDeriv`, local neighborhood and translation invariance, and exact graph-inversion symmetries `mem_scDerivative_inv_iff` and `mem_innerLimitingNormalCone_graph_inv_iff`.
3. **Polyhedral cone exposed-face local affine structure**: for any polyhedral cone `K = {x | ∀ i : Fin m, ⟪a i, x⟫_ℝ ≤ 0}` and exposed face `F = K ∩ {d | ⟪v, d⟫_ℝ = 0}` with `v ∈ Optimization.polarCone K`, existence of a strict relative-interior pair `(x₀, v₀)` and a local neighborhood on which `SetValuedMap.graph (Optimization.normalCone K)` coincides with the affine subspace `(x₀, v₀) + (L_F × L_Fᗮ)` where `L_F = Submodule.span ℝ F`.
4. **Limiting normal cone and SC derivative formulas for polyhedral normal-cone mappings**: scaling the local affine structure yields `(prodSubmoduleL2 L_Fᗮ L_F) ⊆ N_{gph N_K}(0, 0)` and `prodSubmoduleL2 L_F L_Fᗮ ∈ scDerivative (Optimization.normalCone K) 0 0`, which lift via local reduction to the critical cone to any convex polyhedron `C` at `(xBar, zBar) ∈ gph N_C` (Poliquin–Rockafellar 1998, Proposition 4.4; Gfrerer–Outrata 2022, Example 3.29).
5. **Concrete witnesses**: positive and negative SC-derivative and limiting-normal-cone witnesses for `C = Set.Iic (0 : ℝ)` at `(0, 0)`.

**Main declarations**

- `VariationalAnalysis.prodSubmoduleL2`, `VariationalAnalysis.swapSubmoduleL2`, `VariationalAnalysis.finrank_prodSubmoduleL2`, `VariationalAnalysis.orthogonal_prodSubmoduleL2`, `VariationalAnalysis.swapSubmoduleL2_prodSubmoduleL2`, `VariationalAnalysis.finrank_swapSubmoduleL2`.
- `VariationalAnalysis.IsGraphicallySmoothAt`, `VariationalAnalysis.scDerivative`, `VariationalAnalysis.mem_scDerivative_of_isGraphicallySmoothAt`, `VariationalAnalysis.scDerivative_congr_nhds`, `VariationalAnalysis.scDerivative_translate`, `VariationalAnalysis.mem_scDerivative_inv_iff`, `VariationalAnalysis.mem_innerLimitingNormalCone_graph_inv_iff`.
- `VariationalAnalysis.exists_polyhedralCone_exposedFace_strictWitness`, `VariationalAnalysis.exists_polyhedralCone_exposedFace_local_normalCone_iff`, `VariationalAnalysis.prodSubmoduleL2_orthogonal_subset_innerLimitingNormalCone_normalCone_cone`, `VariationalAnalysis.prodSubmoduleL2_mem_scDerivative_normalCone_cone`.
- `VariationalAnalysis.prodSubmoduleL2_orthogonal_subset_innerLimitingNormalCone_normalCone`, `VariationalAnalysis.prodSubmoduleL2_mem_scDerivative_normalCone`.
- `VariationalAnalysis.prodSubmoduleL2_top_bot_mem_scDerivative_normalCone_Iic_zero`, `VariationalAnalysis.prodSubmoduleL2_bot_top_mem_scDerivative_normalCone_Iic_zero`, `VariationalAnalysis.prodSubmoduleL2_top_top_notMem_scDerivative_normalCone_Iic_zero`.

**Literature-linked results**

- *theorem, exact match* — Inverse-graph symmetry of SC derivatives and explicit SC derivative membership for normal-cone mappings of polyhedral sets. (4 declarations; Gfrerer & Outrata 2021; Mordukhovich 2024)

**Sources**: [Gfrerer & Outrata 2021](https://doi.org/10.1137/19m1257408), *On a Semismooth* Newton Method for Solving Generalized Equations*; [Mordukhovich 2024](https://doi.org/10.1007/978-3-031-53476-8), *Second-Order Variational Analysis in Optimization, Variational Stability, and Control*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Support-Function Intersections, Infimal Convolution Attainment, and Tangency Sharpness

`PaperLib.Optimization.VariationalAnalysis.SupportIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/SupportIntersection.lean) · 29 public theorems · 2 definitions · 699 lines

Relative-interior calculus for finite convex intersections, infimal-convolution decomposition of the extended-real support function of intersected convex uncertainty sets, and 2D tangency sharpness when Rockafellar's relative-interior qualification fails:

1. **Relative interior of finite convex intersections**: `Optimization.intrinsicInterior_biInter` and `Optimization.intrinsicInterior_iInter` extend `TauCeti.intrinsicInterior_inter` to finite families of convex sets with nonempty relative-interior intersection.
2. **Intersected support functions and robust counterpart decomposition**: weak subadditivity (`Optimization.supportFun_inter_le_add`, `Optimization.supportFun_biInter_le_sum`, `Optimization.supportFun_iInter_le_sum`, `Optimization.supportFun_iInter_summand_ne_bot`), exact attainment (`Optimization.exists_add_eq_and_supportFun_inter_eq`, `Optimization.exists_sum_eq_and_supportFun_biInter_eq`, `Optimization.exists_sum_eq_and_supportFun_iInter_eq`, `Optimization.isLeast_sum_supportFun_of_iInter`), and Ben-Tal–den Hertog–Vial robust linear inequality decomposition (`Optimization.forall_mem_inter_add_inner_le_of_exists`, `Optimization.forall_mem_inter_add_inner_le_iff`, `Optimization.forall_mem_iInter_add_inner_le_of_exists`, `Optimization.forall_mem_iInter_add_inner_le_iff`).
3. **2D tangency counterexample**: `Optimization.tangentUpperDisk` and `Optimization.lowerHalfPlane` meet only at `0` with disjoint relative interiors, and `Optimization.not_exists_supportFun_inter_attainment_tangentDisk` proves strict failure of infimal-convolution attainment at `(1, 0)`.

**Main declarations**

- `Optimization.intrinsicInterior_biInter`, `Optimization.intrinsicInterior_iInter`, `Optimization.supportFun_inter_le_add`, `Optimization.supportFun_biInter_le_sum`, `Optimization.supportFun_iInter_le_sum`, `Optimization.supportFun_iInter_summand_ne_bot`, `Optimization.exists_add_eq_and_supportFun_inter_eq`, `Optimization.exists_sum_eq_and_supportFun_biInter_eq`, `Optimization.exists_sum_eq_and_supportFun_iInter_eq`, `Optimization.isLeast_sum_supportFun_of_iInter`, `Optimization.forall_mem_inter_add_inner_le_of_exists`, `Optimization.forall_mem_inter_add_inner_le_iff`, `Optimization.forall_mem_iInter_add_inner_le_of_exists`, `Optimization.forall_mem_iInter_add_inner_le_iff`, `Optimization.tangentUpperDisk`, `Optimization.lowerHalfPlane`, `Optimization.not_exists_supportFun_inter_attainment_tangentDisk`.

**Literature-linked results**

- *theorem, close match* — Non-attainment sharpness witness for the support function of a tangent convex intersection without relative-interior qualification. (3 declarations; Rockafellar 1970; Hiriart-Urruty & Lemaréchal 2001)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Surjective Nonsmooth Chain Rules and Lipschitz-Jacobian Taylor Bounds

`PaperLib.Optimization.VariationalAnalysis.SurjectiveChainRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/SurjectiveChainRule.lean) · 13 public theorems · 2 definitions · 1,397 lines

Reusable variational calculus for compositions with strictly differentiable or $C^1$ surjective maps on real Hilbert and finite-dimensional inner product spaces, together with quantitative quadratic Taylor error estimates over arbitrary `RCLike` scalar fields:

1. **Lipschitz-Jacobian quadratic Taylor error bounds (`RCLike 𝕜`)**: `VariationalAnalysis.norm_sub_add_fderiv_le_half_mul_sq_on` and `VariationalAnalysis.norm_sub_add_fderiv_le_half_mul_sq`.
2. **Product-projection lifting and limiting-to-Clarke inclusion**: `VariationalAnalysis.innerLimitingSubdiff_subset_clarkeGradSubdiff` and `VariationalAnalysis.mem_innerLimitingSubdiff_fst_prodLp`.
3. **Surjective strict-Fréchet and $C^1$ nonsmooth chain rules**: `VariationalAnalysis.clarkeGradSubdiff_comp_subset_of_hasStrictFDerivAt`, `VariationalAnalysis.innerLimitingSubdiff_comp_eq_of_hasStrictFDerivAt_surjective`, `VariationalAnalysis.clarkeGradSubdiff_comp_eq_of_hasStrictFDerivAt_surjective`, `VariationalAnalysis.innerLimitingSubdiff_comp_eq_of_contDiffAt_surjective`, and `VariationalAnalysis.clarkeGradSubdiff_comp_eq_of_contDiffAt_surjective`.
4. **Non-vacuity and sharpness witnesses**: `VariationalAnalysis.exists_surjective_strictFDeriv_chain_witness`, `VariationalAnalysis.exists_nonSurjective_strictFDeriv_chain_strict_of_orthonormal`, `VariationalAnalysis.exists_nonSurjective_strictFDeriv_chain_strict_innerProduct`, and `VariationalAnalysis.exists_nonSurjective_strictFDeriv_chain_strict`.

**Main declarations**

- `VariationalAnalysis.norm_sub_add_fderiv_le_half_mul_sq_on`, `VariationalAnalysis.norm_sub_add_fderiv_le_half_mul_sq`.
- `VariationalAnalysis.innerLimitingSubdiff_subset_clarkeGradSubdiff`, `VariationalAnalysis.mem_innerLimitingSubdiff_fst_prodLp`.
- `VariationalAnalysis.clarkeGradSubdiff_comp_subset_of_hasStrictFDerivAt`, `VariationalAnalysis.innerLimitingSubdiff_comp_eq_of_hasStrictFDerivAt_surjective`, `VariationalAnalysis.clarkeGradSubdiff_comp_eq_of_hasStrictFDerivAt_surjective`, `VariationalAnalysis.innerLimitingSubdiff_comp_eq_of_contDiffAt_surjective`, `VariationalAnalysis.clarkeGradSubdiff_comp_eq_of_contDiffAt_surjective`.
- `VariationalAnalysis.exists_surjective_strictFDeriv_chain_witness`, `VariationalAnalysis.exists_nonSurjective_strictFDeriv_chain_strict_of_orthonormal`, `VariationalAnalysis.exists_nonSurjective_strictFDeriv_chain_strict_innerProduct`, `VariationalAnalysis.exists_nonSurjective_strictFDeriv_chain_strict`.

**Literature-linked results**

- *theorem, exact match* — Exact adjoint chain rules for Mordukhovich limiting and Clarke subdifferentials under surjective strict/C^1 differentiation. (5 declarations; Mordukhovich 2006; Rockafellar & Wets 1998; Clarke 1990)

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*


### Primal $\varepsilon$-Normals, Hypographs, Upper and Symmetric Subdifferentials

`PaperLib.Optimization.VariationalAnalysis.SymmetricSubdifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/SymmetricSubdifferential.lean) · 60 public theorems · 9 definitions · 1,224 lines

This module establishes the first-order variational foundations for symmetric subdifferentiation:

1. **Primal $\varepsilon$-normals & finite-dimensional limiting normal cone equivalence**: `innerEpsNormalSet`, `innerEpsNormalSet_zero_eq`, `innerEpsNormalSet_mono`, `mem_innerLimitingNormalCone_iff_exists_epsNormalSet_seq`, and `mem_innerLimitingNormalCone_iff_exists_strictAnti_epsNormalSet_seq` for locally closed and closed sets in finite-dimensional real inner product spaces.
2. **Hypograph, upper subdifferential, and symmetric subdifferential**: `hypograph`, `hypographLinear`, `upperSubdiff`, `symmetricSubdiff`, `innerUpperSubdiff`, `innerSymmetricSubdiff`, epigraph/hypograph normal-cone identifications, sign reflection $\partial_S(-\varphi) = -\partial_S \varphi$, full scalar homogeneity, and Clarke convexification identities (`convexHull_innerSymmetricSubdiff_coe_eq_clarkeGradSubdiff`).
3. **Strict-inclusion witnesses**: concrete witnesses on `ℝ` (`t ↦ -|t|`) and `EuclideanSpace ℝ (Fin 2)` (`saddleCusp x = |x 0| - |x 1|`).

**Main declarations**

- `VariationalAnalysis.innerEpsNormalSet`, `VariationalAnalysis.innerEpsNormalSet_zero_eq`, `VariationalAnalysis.mem_innerLimitingNormalCone_iff_exists_epsNormalSet_seq`, `VariationalAnalysis.mem_innerLimitingNormalCone_iff_exists_strictAnti_epsNormalSet_seq`.
- `VariationalAnalysis.hypograph`, `VariationalAnalysis.hypographLinear`, `VariationalAnalysis.upperSubdiff`, `VariationalAnalysis.symmetricSubdiff`, `VariationalAnalysis.innerUpperSubdiff`, `VariationalAnalysis.innerSymmetricSubdiff`, `VariationalAnalysis.mem_upperSubdiff_iff_hypographLinear_mem_limitingNormalCone`, `VariationalAnalysis.innerSymmetricSubdiff_neg`, `VariationalAnalysis.innerSymmetricSubdiff_coe_smul`, `VariationalAnalysis.convexHull_innerSymmetricSubdiff_coe_eq_clarkeGradSubdiff`.
- `VariationalAnalysis.innerFrechetSubdiff_neg_abs_zero`, `VariationalAnalysis.innerLimitingSubdiff_neg_abs_zero`, `VariationalAnalysis.innerUpperSubdiff_neg_abs_zero`, `VariationalAnalysis.innerSymmetricSubdiff_neg_abs_zero`, `VariationalAnalysis.saddleCusp`, `VariationalAnalysis.innerSymmetricSubdiff_saddleCusp_zero_strict_and_nonconvex`.

**Literature-linked results**

- *theorem, exact match* — Closedness, hypograph normal-cone characterization, negation duality with lower limiting subdifferentials, and inclusion into symmetric subdifferentials. (5 declarations; Mordukhovich 2006; Huy & Tuyen 2016)

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Huy & Tuyen 2016](https://doi.org/10.1007/s10957-016-0980-4), *New Second-Order Optimality Conditions for a Class of Differentiable Optimization Problems*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### $C^{1,1}$ Calculus, Second-Order Symmetric Subdifferentials, and Nonsmooth Taylor's Formula

`PaperLib.Optimization.VariationalAnalysis.SymmetricTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/SymmetricTaylor.lean) · 52 public theorems · 6 definitions · 1,247 lines

This module develops Huy–Tuyen's second-order symmetric subdifferential and nonsmooth second-order Taylor calculus for $C^{1,1}$ functions on real Hilbert and Euclidean spaces:

1. **Class $C^{1,1}$**: `IsC11On`, `IsC11`, algebraic closure under negation, addition, subtraction, real scalar multiplication, and embedding of $C^2$ functions (`IsC11On.of_contDiffOn`).
2. **Second-order symmetric subdifferential & directional support**: `secondOrderSymmetricSubdiff`, right and left scalar homogeneity, nonemptiness, compactness, local boundedness, sequential graph closedness (`mem_secondOrderSymmetricSubdiff_of_tendsto`), $C^2$ Hessian collapse onto `TauCeti.hessianOperator`, and `secondOrderSymmMax` with its coincidence with `TauCeti.clarkeDirDeriv` (`clarkeDirDeriv_inner_gradient_eq_secondOrderSymmMax`).
3. **Nonsmooth second-order Taylor's formula & parabolic limit**: `IsC11On.exists_mem_openSegment_secondOrderSymmetricSubdiff_taylor`, `IsC11.exists_mem_openSegment_secondOrderSymmetricSubdiff_taylor`, `IsC11On.exists_subseq_tendsto_parabolic_secondOrderSymmetricSubdiff`, and `IsC11On.eventually_lt_of_parabolic_lt_zero`.
4. **$C^{1,1} \setminus C^2$ and nonconvex witnesses**: `asymQuad` (`t ↦ (max 0 t)^2 + (1/2)(max 0 (-t))^2`), `saddleC11`, and exact strict-inclusion theorems for `saddleCusp`.

**Main declarations**

- `VariationalAnalysis.IsC11On`, `VariationalAnalysis.IsC11`, `VariationalAnalysis.secondOrderSymmetricSubdiff`, `VariationalAnalysis.secondOrderSymmMax`, `VariationalAnalysis.secondOrderSymmetricSubdiff_smul_right`, `VariationalAnalysis.secondOrderSymmetricSubdiff_smul_left`, `VariationalAnalysis.nonempty_secondOrderSymmetricSubdiff`, `VariationalAnalysis.isCompact_secondOrderSymmetricSubdiff`, `VariationalAnalysis.mem_secondOrderSymmetricSubdiff_of_tendsto`, `VariationalAnalysis.secondOrderSymmetricSubdiff_eq_singleton_hessianOperator_of_contDiffAt`, `VariationalAnalysis.clarkeDirDeriv_inner_gradient_eq_secondOrderSymmMax`.
- `VariationalAnalysis.IsC11On.exists_mem_openSegment_secondOrderSymmetricSubdiff_taylor`, `VariationalAnalysis.IsC11.exists_mem_openSegment_secondOrderSymmetricSubdiff_taylor`, `VariationalAnalysis.IsC11On.exists_subseq_tendsto_parabolic_secondOrderSymmetricSubdiff`, `VariationalAnalysis.IsC11On.eventually_lt_of_parabolic_lt_zero`.
- `VariationalAnalysis.asymQuad`, `VariationalAnalysis.isC11_asymQuad`, `VariationalAnalysis.saddleC11`.

**Literature-linked results**

- *theorem, exact match* — Nonemptiness, compactness, local boundedness, and reduction to the classical Hessian operator at C^2 points for second-order symmetric subdifferentials. (4 declarations; Huy & Tuyen 2016)

**Sources**: [Huy & Tuyen 2016](https://doi.org/10.1007/s10957-016-0980-4), *New Second-Order Optimality Conditions for a Class of Differentiable Optimization Problems*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Mordukhovich 2024](https://doi.org/10.1007/978-3-031-53476-8), *Second-Order Variational Analysis in Optimization, Variational Stability, and Control*


### Positive (Bouligand) Tangent Cone Calculus

`PaperLib.Optimization.VariationalAnalysis.TangentConeCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/TangentConeCalculus.lean) · 44 public theorems · 0 definitions · 896 lines

This module develops calculus rules for Mathlib's canonical positive (Bouligand / contingent) tangent cone `posTangentConeAt` (`tangentConeAt ℝ≥0`) in real topological and seminormed vector spaces, finite product boxes `ι → ℝ`, and convex sets:

1. **Sequential positive-step characterizations and cone structure**: equivalence with vanishing strictly positive step sequences `(h_n > 0, h_n → 0, w_n → v, x + h_n • w_n ∈ S)` (both eventually and for all `n`), right-hand curve secant criterion along `𝓝[>] 0`, closedness, positive homogeneity, origin membership, translation invariance, and exactness on closed positively homogeneous cones.
2. **Set-operation calculus**: exact finite union formula, vanishing outside the closure, absorption of sets whose closure misses `x`, intersection and binary product upper bounds, continuous linear image inclusion, continuous linear equivalence preimage invariance, and exactness on closed linear subspaces.
3. **Closed intervals and finite product boxes**: exact 1D formulas on `Set.Icc a b` (interior, endpoints, singleton), exact coordinatewise decomposition on finite boxes `Set.univ.pi (fun i ↦ Set.Icc (a i) (b i))`, finite-step ray feasibility equivalence, lattice closure under `⊓` and `⊔`, box interior and tangent-cone interior formulas, full-space characterization, and order-preserving lower/upper boundary clipping lemmas.
4. **Convex tangent cone calculus**: Rockafellar–Wets / Aubin–Frankowska formulas expressing the tangent cone of a convex set as the closure of the radial cone, the closure formula for continuous linear images, and the exact intersection rule with a closed linear subspace meeting the interior of a convex set.
5. **Nontrivial witnesses**: positive and negative membership, interior, and convex-subspace intersection witnesses on `ℝ` and `Fin 2 → ℝ`.

**Main declarations**

- `VariationalAnalysis.mem_posTangentConeAt_iff_exists_seq_pos_eventually`, `VariationalAnalysis.mem_posTangentConeAt_iff_exists_seq_pos`, `VariationalAnalysis.mem_posTangentConeAt_of_tendsto_nhdsWithin_Ioi`, `VariationalAnalysis.isClosed_posTangentConeAt`, `VariationalAnalysis.smul_mem_posTangentConeAt`, `VariationalAnalysis.posTangentConeAt_translate`, `VariationalAnalysis.posTangentConeAt_cone_eq`.
- `VariationalAnalysis.posTangentConeAt_union`, `VariationalAnalysis.posTangentConeAt_of_notMem_closure`, `VariationalAnalysis.posTangentConeAt_inter_subset`, `VariationalAnalysis.posTangentConeAt_prod_subset`, `VariationalAnalysis.image_posTangentConeAt_subset`, `VariationalAnalysis.posTangentConeAt_preimage_continuousLinearEquiv`, `VariationalAnalysis.posTangentConeAt_submodule_of_isClosed`.
- `VariationalAnalysis.mem_posTangentConeAt_Icc_iff`, `VariationalAnalysis.posTangentConeAt_pi_Icc`, `VariationalAnalysis.mem_posTangentConeAt_pi_Icc_iff`, `VariationalAnalysis.mem_posTangentConeAt_pi_Icc_iff_eventually_add_smul_mem`, `VariationalAnalysis.inf_mem_posTangentConeAt_pi_Icc`, `VariationalAnalysis.sup_mem_posTangentConeAt_pi_Icc`, `VariationalAnalysis.mem_interior_pi_Icc_iff`, `VariationalAnalysis.mem_interior_posTangentConeAt_pi_Icc_iff`, `VariationalAnalysis.posTangentConeAt_pi_Icc_eq_univ_iff`, `VariationalAnalysis.mem_posTangentConeAt_pi_Icc_clip_lower`, `VariationalAnalysis.mem_posTangentConeAt_pi_Icc_clip_upper`.
- `VariationalAnalysis.sub_mem_posTangentConeAt_of_convex`, `VariationalAnalysis.posTangentConeAt_eq_closure_cone_of_convex`, `VariationalAnalysis.posTangentConeAt_image_linear_of_convex`, `VariationalAnalysis.posTangentConeAt_inter_submodule_of_convex`.

**Literature-linked results**

- *theorem, exact match* — Exact Bouligand tangent-cone evaluations for closed intervals and finite box constraints together with interior characterization. (5 declarations; Rockafellar & Wets 1998; Aubin & Frankowska 2009)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*


### Tangent-Set Little-$o$, Distance, and Product Bridges

`PaperLib.Optimization.VariationalAnalysis.TangentSetProducts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/TangentSetProducts.lean) · 19 public theorems · 0 definitions · 476 lines

This module connects PaperLib's canonical first- and second-order tangent sets (`VariationalAnalysis.innerTangentCone`, `posTangentConeAt`, `VariationalAnalysis.innerSecondOrderTangentSet`, `VariationalAnalysis.secondOrderTangentSet`) to `Asymptotics.IsLittleO` and `Metric.infDist` formulations, and establishes Cartesian, zero-singleton factor, continuous linear equivalence, and `WithLp 2` Hilbert product rules:

1. **Little-$o$ and distance equivalences**: `VariationalAnalysis.mem_innerTangentCone_iff_isLittleO`, `VariationalAnalysis.mem_innerSecondOrderTangentSet_iff_isLittleO`, `VariationalAnalysis.mem_secondOrderTangentSet_iff_exists_seq_infDist`.
2. **Cartesian products and continuous linear equivalences**: `VariationalAnalysis.infDist_prod_eq_max`, `VariationalAnalysis.mem_innerTangentCone_prod_iff`, `VariationalAnalysis.mem_innerSecondOrderTangentSet_prod_iff`, `VariationalAnalysis.innerTangentCone_preimage_continuousLinearEquiv`, `VariationalAnalysis.innerSecondOrderTangentSet_preimage_continuousLinearEquiv`, `VariationalAnalysis.posTangentConeAt_prod_eq_of_innerTangentCone_eq`.
3. **Zero-singleton factors and `WithLp 2` product rules**: `VariationalAnalysis.innerTangentCone_singleton_zero`, `VariationalAnalysis.innerSecondOrderTangentSet_singleton_zero`, `VariationalAnalysis.mem_innerSecondOrderTangentSet_singleton_zero_iff`, `VariationalAnalysis.posTangentConeAt_singleton_zero`, `VariationalAnalysis.innerTangentCone_singleton_zero_prod`, `VariationalAnalysis.innerSecondOrderTangentSet_singleton_zero_prod`, `VariationalAnalysis.posTangentConeAt_singleton_zero_prod`, `VariationalAnalysis.mem_innerTangentCone_prodLp_iff`, `VariationalAnalysis.mem_innerSecondOrderTangentSet_prodLp_iff`, `VariationalAnalysis.mem_posTangentConeAt_prodLp_iff_of_innerTangentCone_eq`.

**Public declarations** (extracted from source; the module docstring lists none)

`mem_innerTangentCone_iff_isLittleO`, `mem_innerSecondOrderTangentSet_iff_isLittleO`, `mem_secondOrderTangentSet_iff_exists_seq_infDist`, `infDist_prod_eq_max`, `mem_innerTangentCone_prod_iff`, `mem_innerSecondOrderTangentSet_prod_iff`, `innerTangentCone_preimage_continuousLinearEquiv`, `innerSecondOrderTangentSet_preimage_continuousLinearEquiv`, `posTangentConeAt_prod_eq_of_innerTangentCone_eq`, `innerTangentCone_singleton_zero`, `innerSecondOrderTangentSet_singleton_zero`, `mem_innerSecondOrderTangentSet_singleton_zero_iff`, `posTangentConeAt_singleton_zero`, `innerTangentCone_singleton_zero_prod`, `innerSecondOrderTangentSet_singleton_zero_prod`, `posTangentConeAt_singleton_zero_prod`, `mem_innerTangentCone_prodLp_iff`, `mem_innerSecondOrderTangentSet_prodLp_iff`, `mem_posTangentConeAt_prodLp_iff_of_innerTangentCone_eq`

**Literature-linked results**

- *theorem, exact match* — Product rules for inner tangent cones, inner second-order tangent sets, and Bouligand tangent cones under regularity. (5 declarations; Rockafellar & Wets 1998; Bonnans & Shapiro 2000)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Cominetti 1990](https://doi.org/10.1007/bf01445166), *Metric regularity, tangent sets, and second-order optimality conditions*


### Thermodynamic Barrier, Minimizer Sets, and Inverse Minimum Eigenvalue

`PaperLib.Optimization.VariationalAnalysis.ThermodynamicBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ThermodynamicBarrier.lean) · 45 public theorems · 7 definitions · 720 lines

Flags: 1 formalization caveat

This module develops a reusable, universe-polymorphic variational-analysis framework for non-convex potentials and second-order curvature quantities:

- Global minimizers, local minimizers, and strict local non-global minimizers of a real-valued function on a topological space, together with closedness, compactness, and existence under coercivity (`Filter.Tendsto f (Filter.cocompact X) Filter.atTop`).
- The extended-real thermodynamic barrier $$\Delta(f) = \inf_{x \in \mathrm{SLM}(f)} \bigl(f(x) - \inf_y f(y)\bigr)$$ in $\overline{\mathbb{R}}$, measuring the lowest excess height of a non-global local minimum above the global infimum, together with the real-valued exponential decay weight $\exp(-c / \varepsilon) \in [0, \infty)$ for extended-real $c \in \overline{\mathbb{R}}$.
- The inverse minimum eigenvalue $\lambda_{\min}(P)^{-1} \in [0, \infty]$ of a real symmetric matrix, extending `PaperLib.Optimization.minEigenvalue`, its characterization of positive definiteness, and the determinant lower bound $\lambda_{\min}(P)^{|n|} \le \det(P)$ for positive semidefinite matrices.
- Non-degenerate concrete witnesses: an asymmetric quartic double-well potential on $\mathbb{R}$ with unique global minimum, unique non-global local minimum, and exact barrier $9$, and an explicit positive-definite $2 \times 2$ diagonal matrix.

**Main declarations**

- `Optimization.globalMinimizers`, `Optimization.localMinimizers`, `Optimization.strictLocalNonGlobalMinimizers`: global, local, and non-global local minimizer sets with membership characterizations, closedness, compactness, and coercive existence.
- `Optimization.thermodynamicBarrier`, `Optimization.expNegDiv`: extended-real thermodynamic barrier $\Delta(f) \in \overline{\mathbb{R}}$ and real-valued exponential decay weight $\exp(-c / \varepsilon) \in [0, \infty)$.
- `Optimization.invMinEigenvalue`: inverse minimum eigenvalue $\lambda_{\min}(P)^{-1} \in [0, \infty]$ of a symmetric matrix, positive-definiteness equivalence, and the determinant lower bound $\lambda_{\min}(P)^{|n|} \le \det(P)$.
- `Optimization.asymmetricDoubleWell`, `Optimization.thermodynamicBarrier_asymmetricDoubleWell`, `Optimization.expNegDiv_thermodynamicBarrier_asymmetricDoubleWell`, `Optimization.exists_posDef_invMinEigenvalue_fin2`: concrete double-well and positive-definite matrix witnesses.

**Literature-linked results**

- *theorem, close match* — Nonnegativity, upper bound, and finiteness characterization of the thermodynamic barrier, and antitonicity of expNegDiv. (4 declarations; Rockafellar & Wets 1998)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Thresholded Logarithmic and Huber Losses for Legendre Regularizers

`PaperLib.Optimization.VariationalAnalysis.ThresholdedLosses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ThresholdedLosses.lean) · 25 public theorems · 2 definitions · 548 lines

This module analyzes two concrete thresholded scalar losses under difference-of-convex half-quadratic Legendre--Fenchel conjugation under standard Lean axioms:

1. **Smooth thresholded logarithmic loss** (`PaperLib.Optimization.VariationalAnalysis.logThresholdLoss`): a $C^1(\mathbb{R})$, even loss that is quadratic on $[-1, 1]$, strictly concave on $(1, \infty)$, and has globally convex half-quadratic residual and bounded conjugate suprema, generating a nonconvex real regularizer `Optimization.legendreRegReal logThresholdLoss 1` whose Moreau objective $y \mapsto \frac{1}{2}(x - y)^2 + R_1(y)$ is nonetheless globally convex with strict shrinkage bias $< 1$ on $(1, \infty)$ (`PaperLib.Optimization.VariationalAnalysis.exists_nonconvex_legendreReg_logThresholdLoss`).
2. **Unit-threshold Huber loss (`VariationalAnalysis.huberLoss 1`)**: the classical $C^1$ Huber loss from `PaperLib.Optimization.VariationalAnalysis.InfimalConvolution` has convex half-quadratic residual yet fails strict concavity on $(1, \infty)$ and exhibits constant unit shrinkage bias $x - P(x) = 1$ on $(1, \infty)$, demonstrating sharpness of the strict-concavity hypothesis in `Optimization.sub_deriv_halfQuadResidual_lt_of_strictConcaveOn`.

**Main definitions**

- `PaperLib.Optimization.VariationalAnalysis.logThresholdLoss`: smooth thresholded logarithmic loss matching $\frac{1}{2} x^2$ on $[-1, 1]$ and $\log(1 + x^2) + \frac{1}{2} - \log 2$ for $|x| > 1$.

**Main results**

- **Basic API and $C^1$ calculus for `logThresholdLoss`**: `PaperLib.Optimization.VariationalAnalysis.logThresholdLoss_def`, `PaperLib.Optimization.VariationalAnalysis.eq_half_sq_logThresholdLoss`, `PaperLib.Optimization.VariationalAnalysis.logThresholdLoss_of_one_le_abs`, `PaperLib.Optimization.VariationalAnalysis.logThresholdLoss_zero`, `PaperLib.Optimization.VariationalAnalysis.logThresholdLoss_one`, `PaperLib.Optimization.VariationalAnalysis.even_logThresholdLoss`, `PaperLib.Optimization.VariationalAnalysis.logThresholdLoss_abs`, `PaperLib.Optimization.VariationalAnalysis.logThresholdLoss_nonneg`, `PaperLib.Optimization.VariationalAnalysis.contDiff_one_logThresholdLoss`, `PaperLib.Optimization.VariationalAnalysis.differentiable_logThresholdLoss`, `PaperLib.Optimization.VariationalAnalysis.continuous_logThresholdLoss`, `PaperLib.Optimization.VariationalAnalysis.deriv_logThresholdLoss_of_abs_le`, `PaperLib.Optimization.VariationalAnalysis.deriv_logThresholdLoss_of_one_le_abs`.
- **Half-quadratic convexity, strict concavity, and nonconvex generated regularizer**: `PaperLib.Optimization.VariationalAnalysis.convexOn_halfQuadResidual_logThresholdLoss`, `PaperLib.Optimization.VariationalAnalysis.strictConcaveOn_Ioi_one_logThresholdLoss`, `PaperLib.Optimization.VariationalAnalysis.bddAbove_logThresholdLoss`, `PaperLib.Optimization.VariationalAnalysis.not_convexOn_legendreRegReal_logThresholdLoss`, `PaperLib.Optimization.VariationalAnalysis.convexOn_moreauObj_logThresholdLoss`, `PaperLib.Optimization.VariationalAnalysis.sub_deriv_halfQuadResidual_logThresholdLoss_lt_one`, `PaperLib.Optimization.VariationalAnalysis.exists_nonconvex_legendreReg_logThresholdLoss`.
- **Huber tail-bias sharpness**: `PaperLib.Optimization.VariationalAnalysis.contDiff_one_huberLoss`, `PaperLib.Optimization.VariationalAnalysis.convexOn_halfQuadResidual_huberLoss`, `PaperLib.Optimization.VariationalAnalysis.eq_half_sq_huberLoss`, `PaperLib.Optimization.VariationalAnalysis.not_strictConcaveOn_Ioi_one_huberLoss`, `PaperLib.Optimization.VariationalAnalysis.sub_deriv_halfQuadResidual_huberLoss_eq_one`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Variational Tikhonov Regularization, Path Monotonicity, and Minimal-Norm Selection

`PaperLib.Optimization.VariationalAnalysis.TikhonovRegularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/TikhonovRegularization.lean) · 61 public theorems · 5 definitions · 1,045 lines

Hilbert-space variational Tikhonov regularization for proper, convex, lower-semicontinuous extended-real potentials $f : H \to \overline{\mathbb{R}}$, filter-based weak lower semicontinuity and the inner-product Radon–Riesz property, Attouch–Cominetti path inequalities, and strong convergence of the regularized minimizer path $p_\varepsilon = \mathrm{prox}_{\varepsilon^{-1} f}(0)$ as $\varepsilon \to 0^+$ to the unique minimal-norm minimizer $x^* \in \arg\min_H f$:

1. **Filter weak lower semicontinuity and Radon–Riesz in inner product spaces**: `VariationalAnalysis.le_liminf_of_tendsto_toWeakSpace`, `VariationalAnalysis.le_of_tendsto_toWeakSpace_of_forall_le`, `VariationalAnalysis.le_of_tendsto_toWeakSpace`, `VariationalAnalysis.norm_le_of_tendsto_toWeakSpace_of_forall_norm_le`, `VariationalAnalysis.norm_le_liminf_of_tendsto_toWeakSpace_filter`, and `VariationalAnalysis.tendsto_of_tendsto_toWeakSpace_of_tendsto_norm`.
2. **Tikhonov regularization objective and unique minimizer**: `VariationalAnalysis.tikhonovFunc` ($f_\varepsilon(x) = f(x) + \frac{\varepsilon}{2}\|x\|^2$), `VariationalAnalysis.isStronglyConvexWith_tikhonovFunc`, `VariationalAnalysis.tikhonovMin` ($p_\varepsilon = \mathrm{prox}_{\varepsilon^{-1} f}(0)$), Euler–Lagrange subdifferential inclusion `- (ε • tikhonovMin f ε) ∈ ∂f (tikhonovMin f ε)`, global optimality, uniqueness, finiteness, and quadratic growth `VariationalAnalysis.tikhonovFunc_tikhonovMin_add_sq_le`.
3. **Minimal-norm minimizer and Tikhonov path properties (Attouch–Cominetti)**: unique minimal-norm selection `VariationalAnalysis.existsUnique_minNorm_isMinOn_ereal`, radial domination `VariationalAnalysis.norm_tikhonovMin_le_of_isMinOn`, monotone-path inner-product and squared-norm estimates (`VariationalAnalysis.mul_inner_tikhonovMin_sub_ge_right`, `VariationalAnalysis.mul_inner_tikhonovMin_sub_ge_left`, `VariationalAnalysis.norm_tikhonovMin_le_of_le`, `VariationalAnalysis.norm_sq_sub_ge_of_tikhonovMin`, `VariationalAnalysis.inner_tikhonovMin_bounds`, `VariationalAnalysis.norm_tikhonovMin_sub_le`), and strong convergence `VariationalAnalysis.tendsto_tikhonovMin`.
4. **Benchmark and sharpness witnesses**: exact evaluations for the half-line indicator of $[1, \infty)$ (non-singleton minimizer set with minimal-norm selector $1$) and $x \mapsto |x - 1|$ (explicit moving path $\min(1, \varepsilon^{-1})$ converging to $1$), alongside a nonconvex two-point indicator demonstrating failure of strong convexity, Tikhonov uniqueness, and minimal-norm uniqueness.

**Main declarations**

- `VariationalAnalysis.le_liminf_of_tendsto_toWeakSpace`, `VariationalAnalysis.le_of_tendsto_toWeakSpace_of_forall_le`, `VariationalAnalysis.le_of_tendsto_toWeakSpace`, `VariationalAnalysis.norm_le_of_tendsto_toWeakSpace_of_forall_norm_le`, `VariationalAnalysis.norm_le_liminf_of_tendsto_toWeakSpace_filter`, `VariationalAnalysis.tendsto_of_tendsto_toWeakSpace_of_tendsto_norm`.
- `VariationalAnalysis.tikhonovFunc`, `VariationalAnalysis.isStronglyConvexWith_tikhonovFunc`, `VariationalAnalysis.tikhonovMin`, `VariationalAnalysis.neg_smul_tikhonovMin_mem_subdifferential`, `VariationalAnalysis.isMinOn_tikhonovFunc_tikhonovMin`, `VariationalAnalysis.eq_tikhonovMin_of_isMinOn`, `VariationalAnalysis.apply_tikhonovMin_ne_top`, `VariationalAnalysis.tikhonovFunc_tikhonovMin_add_sq_le`.
- `VariationalAnalysis.existsUnique_minNorm_isMinOn_ereal`, `VariationalAnalysis.norm_tikhonovMin_le_of_isMinOn`, `VariationalAnalysis.mul_inner_tikhonovMin_sub_ge_right`, `VariationalAnalysis.mul_inner_tikhonovMin_sub_ge_left`, `VariationalAnalysis.norm_tikhonovMin_le_of_le`, `VariationalAnalysis.inner_tikhonovMin_nonneg`, `VariationalAnalysis.norm_sq_sub_ge_of_tikhonovMin`, `VariationalAnalysis.inner_tikhonovMin_bounds`, `VariationalAnalysis.norm_tikhonovMin_sub_le`, `VariationalAnalysis.tendsto_tikhonovMin`.
- `VariationalAnalysis.tikhonovMin_indicator_Ici_one`, `VariationalAnalysis.tikhonovMin_abs_sub_one`, `VariationalAnalysis.two_tikhonovFunc_minimizers_twoPointIndicator`.

**Literature-linked results**

- *theorem, exact match* — Unique optimality characterization of Tikhonov minimizers, existence of the minimal-norm solution, and uniform norm bound. (4 declarations; Attouch & Cominetti 1996; Bauschke & Combettes 2017; Browder 1967)

**Sources**: [Attouch & Cominetti 1996](https://doi.org/10.1006/jdeq.1996.0104), *A Dynamical Approach to Convex Minimization Coupling Approximation with the Steepest Descent Method*; [Browder 1967](https://doi.org/10.1007/bf00251595), *Convergence of approximants to fixed points of nonexpansive nonlinear mappings in banach spaces*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*


### Nonlinear Convex Tikhonov Regularization: Regularity, Convergence, and Differentiability

`PaperLib.Optimization.VariationalAnalysis.TikhonovTrajectory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/TikhonovTrajectory.lean) · 52 public theorems · 0 definitions · 1,059 lines

Regularity, strong Browder–Tikhonov convergence, envelope differentiability, and sharpness witnesses for Hilbert-space nonlinear convex Tikhonov regularization:

1. **Monotonicity, local Lipschitz regularity, and uniform bounds**: monotonicity of `ε ↦ φ (tikhonovPoint φ ε)` and `ε ↦ tikhonovValue φ ε` and antitonicity of `ε ↦ ‖tikhonovPoint φ ε‖` on `Set.Ioi 0` (`ConvexTikhonov.norm_tikhonovPoint_anti`, `ConvexTikhonov.apply_tikhonovPoint_mono_of_le`, `ConvexTikhonov.monotoneOn_tikhonovValue`); the subdifferential monotonicity estimate `ConvexTikhonov.mul_norm_tikhonovPoint_sub_sq_le_inner` yielding local Lipschitz continuity and continuity on `Set.Ioi 0` (`ConvexTikhonov.norm_tikhonovPoint_sub_le`, `ConvexTikhonov.norm_tikhonovPoint_sub_le_min`, `ConvexTikhonov.lipschitzOnWith_tikhonovPoint_Icc`, `ConvexTikhonov.locallyLipschitzOn_tikhonovPoint`, `ConvexTikhonov.continuousOn_tikhonovPoint`); orthogonal norm domination by arbitrary global minimizers (`ConvexTikhonov.norm_tikhonovPoint_sq_add_norm_sub_sq_le`, `ConvexTikhonov.norm_tikhonovPoint_le_of_mem_argminSet`); and uniform `O(ε)` value convergence against `ConvexTikhonov.minNormArgmin φ` (`ConvexTikhonov.norm_tikhonovPoint_le_norm_minNormArgmin`, `ConvexTikhonov.toReal_tikhonovPoint_sub_le`, `ConvexTikhonov.tikhonovValue_sub_le_half_mul_norm_sq`).
2. **Strong Browder–Tikhonov convergence**: whenever `(argminSet φ).Nonempty`, `tikhonovPoint φ ε → minNormArgmin φ` strongly in `H` as `ε → 0⁺` (`ConvexTikhonov.tendsto_tikhonovPoint_minNormArgmin`, `ConvexTikhonov.tendsto_tikhonovPoint_comp`); conversely, `(argminSet φ).Nonempty` holds if and only if `ε ↦ ‖tikhonovPoint φ ε‖` is bounded on `Set.Ioc 0 1`, and `‖tikhonovPoint φ ε‖ → +∞` as `ε → 0⁺` when `argminSet φ = ∅` (`ConvexTikhonov.tendsto_norm_tikhonovPoint_atTop_of_empty`, `ConvexTikhonov.argminSet_nonempty_iff_bddAbove_norm_tikhonovPoint`).
3. **Value differentiability and curve derivative bounds**: concavity and continuous differentiability of `tikhonovValue φ` on `Set.Ioi 0` with exact derivative `(1 / 2 : ℝ) * ‖tikhonovPoint φ ε‖ ^ 2` (`ConvexTikhonov.concaveOn_tikhonovValue`, `ConvexTikhonov.hasDerivAt_tikhonovValue`, `ConvexTikhonov.contDiffOn_one_tikhonovValue`, `ConvexTikhonov.hasDerivWithinAt_tikhonovValue_comp`), together with the differential inequality and norm bound along any differentiable reparametrization of the Tikhonov curve (`ConvexTikhonov.norm_deriv_tikhonovPoint_sq_le_inner`, `ConvexTikhonov.norm_deriv_tikhonovPoint_le`, `ConvexTikhonov.norm_deriv_tikhonovPoint_comp_sq_le_inner`, `ConvexTikhonov.norm_deriv_tikhonovPoint_comp_le`).
4. **Convergence and sharpness witnesses**: strong convergence on the Hilbert quadratic witness and the 2D non-unique minimizer witness (`ConvexTikhonov.tendsto_tikhonovPoint_half_norm_sub_sq`, `ConvexTikhonov.tendsto_tikhonovPoint_twoDimSumSubOneSq`), the nonsmooth corner witness `|x - 1|` on `ℝ` (`ConvexTikhonov.tikhonovPoint_abs_sub_one`, `ConvexTikhonov.not_differentiableAt_tikhonovPoint_abs_sub_one`, `ConvexTikhonov.tikhonovValue_abs_sub_one`, `ConvexTikhonov.hasDerivAt_tikhonovValue_abs_sub_one_one`, `ConvexTikhonov.contDiffOn_one_tikhonovValue_abs_sub_one`), and the empty-argmin blow-up witness `x ↦ x` on `ℝ` (`ConvexTikhonov.argminSet_id_real`, `ConvexTikhonov.tikhonovPoint_id_real`, `ConvexTikhonov.tendsto_norm_tikhonovPoint_id_real`).

**Main declarations**

- `ConvexTikhonov.norm_tikhonovPoint_le_of_le`, `ConvexTikhonov.norm_tikhonovPoint_anti`, `ConvexTikhonov.toReal_apply_tikhonovPoint_mono_of_le`, `ConvexTikhonov.apply_tikhonovPoint_mono_of_le`, `ConvexTikhonov.tikhonovValue_le_of_le`, `ConvexTikhonov.monotoneOn_tikhonovValue`, `ConvexTikhonov.mul_norm_tikhonovPoint_sub_sq_le_inner`, `ConvexTikhonov.norm_tikhonovPoint_sub_le`, `ConvexTikhonov.norm_tikhonovPoint_sub_le_min`, `ConvexTikhonov.lipschitzOnWith_tikhonovPoint_Icc`, `ConvexTikhonov.locallyLipschitzOn_tikhonovPoint`, `ConvexTikhonov.continuousOn_tikhonovPoint`, `ConvexTikhonov.continuousAt_tikhonovPoint`, `ConvexTikhonov.norm_tikhonovPoint_sq_add_norm_sub_sq_le`, `ConvexTikhonov.norm_tikhonovPoint_le_of_mem_argminSet`, `ConvexTikhonov.norm_tikhonovPoint_sq_add_norm_sub_minNormArgmin_sq_le`, `ConvexTikhonov.norm_tikhonovPoint_le_norm_minNormArgmin`, `ConvexTikhonov.toReal_minNormArgmin_le_toReal_tikhonovPoint`, `ConvexTikhonov.toReal_tikhonovPoint_le_tikhonovValue`, `ConvexTikhonov.toReal_tikhonovPoint_sub_le`, `ConvexTikhonov.tikhonovValue_sub_le_half_mul_norm_sq`.
- `ConvexTikhonov.tendsto_tikhonovPoint_minNormArgmin`, `ConvexTikhonov.tendsto_tikhonovPoint_comp`, `ConvexTikhonov.tendsto_norm_tikhonovPoint_atTop_of_empty`, `ConvexTikhonov.argminSet_nonempty_iff_bddAbove_norm_tikhonovPoint`.
- `ConvexTikhonov.concaveOn_tikhonovValue`, `ConvexTikhonov.hasDerivAt_tikhonovValue`, `ConvexTikhonov.deriv_tikhonovValue`, `ConvexTikhonov.contDiffOn_one_tikhonovValue`, `ConvexTikhonov.hasDerivWithinAt_tikhonovValue_comp`, `ConvexTikhonov.hasDerivAt_tikhonovValue_comp`, `ConvexTikhonov.norm_deriv_tikhonovPoint_comp_sq_le_inner`, `ConvexTikhonov.norm_deriv_tikhonovPoint_comp_le`, `ConvexTikhonov.norm_deriv_tikhonovPoint_sq_le_inner`, `ConvexTikhonov.norm_deriv_tikhonovPoint_le`, `ConvexTikhonov.norm_deriv_tikhonovPoint_sq_le_inner_of_hasDerivAt`, `ConvexTikhonov.norm_deriv_tikhonovPoint_le_of_hasDerivAt`, `ConvexTikhonov.norm_deriv_tikhonovPoint_comp_sq_le_inner_of_hasDerivAt`, `ConvexTikhonov.norm_deriv_tikhonovPoint_comp_le_of_hasDerivAt`.
- `ConvexTikhonov.tendsto_tikhonovPoint_half_norm_sub_sq`, `ConvexTikhonov.tendsto_tikhonovPoint_twoDimSumSubOneSq`, `ConvexTikhonov.tikhonovPoint_abs_sub_one`, `ConvexTikhonov.not_differentiableAt_tikhonovPoint_abs_sub_one`, `ConvexTikhonov.tikhonovValue_abs_sub_one`, `ConvexTikhonov.tikhonovValue_abs_sub_one_of_le_one`, `ConvexTikhonov.tikhonovValue_abs_sub_one_of_one_le`, `ConvexTikhonov.hasDerivAt_tikhonovValue_abs_sub_one_one`, `ConvexTikhonov.contDiffOn_one_tikhonovValue_abs_sub_one`, `ConvexTikhonov.tikhonovValue_abs_sub_one_ne_min_at_half`, `ConvexTikhonov.argminSet_id_real`, `ConvexTikhonov.tikhonovPoint_id_real`, `ConvexTikhonov.tendsto_norm_tikhonovPoint_id_real`.

**Literature-linked results**

- *theorem, exact match* — Strong convergence of the Tikhonov trajectory to the minimal-norm argmin, boundedness criterion for nonemptiness of argmin, concavity, and envelope derivative of the Tikhonov value function. (5 declarations; Attouch & Cominetti 1996; Browder 1967; Bauschke & Combettes 2017)

**Sources**: [Attouch & Cominetti 1996](https://doi.org/10.1006/jdeq.1996.0104), *A Dynamical Approach to Convex Minimization Coupling Approximation with the Steepest Descent Method*; [Browder 1967](https://doi.org/10.1007/bf00251595), *Convergence of approximants to fixed points of nonexpansive nonlinear mappings in banach spaces*; [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Tilt-Stable Local Minimizers and Second-Order Subdifferential Characterization

`PaperLib.Optimization.VariationalAnalysis.TiltStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/TiltStability.lean) · 19 public theorems · 2 definitions · 1,130 lines

This module develops Poliquin–Rockafellar tilt stability of local minimizers on real inner product and Hilbert spaces together with its exact second-order subdifferential calculus:

1. **Convex subdifferential agreement**: for any extended-real functional `φ : H → EReal` with convex real epigraph on a real inner product space `H`, `innerFrechetSubdiff φ x` and `innerLimitingSubdiff φ x` coincide with `TauCeti.subdifferential (innerₗ H) φ x`.
2. **Tilt-stable local minimizers**: `VariationalAnalysis.IsTiltStableMin`, unfolding API, local optimality, and Fermat subdifferential conditions.
3. **Moreau–Yosida second-order transformation and convex positive semidefiniteness**: exact equivalence between `innerSecondOrderSubdiff φ x v w` and `innerSecondOrderSubdiff (moreauEnvelope φ τ) (x + τ • v) v (w + τ • z)` for proper lower semicontinuous convex functionals (`τ > 0`), yielding positive semidefiniteness `0 ≤ ⟪z, w⟫_ℝ` for every `z ∈ innerSecondOrderSubdiff φ x v w`.
4. **$C^2$-perturbation sum rule**: for `f : H → ℝ` of class `C²` at `x` and arbitrary `g : H → EReal`, `u ∈ ∂²(f + g)(x, ∇f(x) + z)(w) ↔ u - ∇²f(x) w ∈ ∂²g(x, z)(w)`.
5. **Generalized Hessian characterization of tilt stability**: local lower-definiteness of `innerSecondOrderSubdiff φ` is necessary for tilt stability in any real Hilbert space and, in finite dimensions, both pointwise lower-definiteness at `(xBar, 0)` and local uniform lower-definiteness around `(xBar, 0)` characterize `IsTiltStableMin φ xBar`.
6. **Non-degenerate and sharpness witnesses**: quadratic smooth witness `(1 / 2) * ‖x‖ ^ 2`, nonsmooth convex witness `(1 / 2) * t ^ 2 + |t|` on `ℝ`, and flat-objective failure witness `fun _ ↦ 0` on nontrivial spaces.

**Main declarations**

- `VariationalAnalysis.innerFrechetSubdiff_eq_subdifferential_of_convex`, `VariationalAnalysis.innerLimitingSubdiff_eq_subdifferential_of_convex`.
- `VariationalAnalysis.IsTiltStableMin`, `VariationalAnalysis.isTiltStableMin_def`, `VariationalAnalysis.isTiltStableMin_iff`, `VariationalAnalysis.IsTiltStableMin.ne_bot`, `VariationalAnalysis.IsTiltStableMin.ne_top`, `VariationalAnalysis.IsTiltStableMin.isLocalMin`, `VariationalAnalysis.IsTiltStableMin.zero_mem_innerLimitingSubdiff`, `VariationalAnalysis.IsTiltStableMin.zero_mem_subdifferential`.
- `VariationalAnalysis.mem_innerSecondOrderSubdiff_moreauEnvelope_iff`, `VariationalAnalysis.zero_le_inner_of_mem_innerSecondOrderSubdiff_of_convex`.
- `VariationalAnalysis.mem_innerSecondOrderSubdiff_add_coe_iff`.
- `VariationalAnalysis.exists_locally_lowerDefinite_of_isTiltStableMin`, `VariationalAnalysis.isTiltStableMin_of_lowerDefinite_innerSecondOrderSubdiff_at`, `VariationalAnalysis.isTiltStableMin_iff_locally_lowerDefinite_innerSecondOrderSubdiff`, `VariationalAnalysis.isTiltStableMin_iff_exists_lowerDefinite_innerSecondOrderSubdiff`.
- `VariationalAnalysis.isTiltStableMin_half_norm_sq`, `VariationalAnalysis.isTiltStableMin_half_norm_sq_add_abs_zero`, `VariationalAnalysis.not_isTiltStableMin_zero`.

**Literature-linked results**

- *theorem, exact match* — Second-order subdifferential formula for the Moreau envelope and necessary-and-sufficient characterization of tilt stability via lower-definiteness. (4 declarations; Poliquin & Rockafellar 1998; Mordukhovich & Nghia 2013)

**Sources**: [Poliquin & Rockafellar 1998](https://doi.org/10.1137/s1052623496309296), *Tilt Stability of a Local Minimum*; [Mordukhovich & Nghia 2013](https://doi.org/10.1016/j.na.2013.03.014), *Second-order variational analysis and characterizations of tilt-stable optimal solutions in infinite-dimensional spaces*; [Mordukhovich 2024](https://doi.org/10.1007/978-3-031-53476-8), *Second-Order Variational Analysis in Optimization, Variational Stability, and Control*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Generalized Trace Optimization, KKT Stationarity, and Affine Quadratic Minimization

`PaperLib.Optimization.VariationalAnalysis.TraceRayleighKKT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/TraceRayleighKKT.lean) · 26 public theorems · 3 definitions · 650 lines

This module develops real matrix generalized trace optimization, orthogonal-rotation KKT stationarity equivalences, and positive-definite affine-hyperplane quadratic minimization inside `namespace Matrix` under standard Lean axioms, building directly on `PaperLib.Analysis.Matrix` (`DeflatedKyFan`, `Interlacing`, `KyFan`) and `PaperLib.LinearAlgebra.Matrix.GeneralizedRayleigh`.

**Main declarations**

- `Matrix.sum_genEigenvaluesInc_le_trace_transpose_mul`, `Matrix.exists_genOrthonormalCols_trace_eq_sum_genEigenvaluesInc`, `Matrix.trace_transpose_mul_le_sum_genEigenvalues₀`, `Matrix.exists_genOrthonormalCols_trace_eq_sum_genEigenvalues₀`: generalized Ky Fan trace minimization and maximization bounds and attainment under `Pᵀ * B * P = 1` for real Hermitian `A` and positive-definite `B`, expressed via the whitened Hermitian matrix `(CFC.sqrt B)⁻¹ * A * (CFC.sqrt B)⁻¹`.
- `Matrix.genOrthonormalCols_mul_unitary`, `Matrix.trace_transpose_mul_unitary`, `Matrix.genTrace_kkt_iff_exists_unitary_genEigen`, `Matrix.genTrace_feasible_kkt_iff_exists_unitary_genEigen`: unitary right-invariance and exact KKT stationarity equivalence `(∃ Λ, 2 • (A * P) = B * P * (Λ + Λᵀ))` modulo orthogonal rotation into a generalized eigenvector frame.
- `Matrix.PosDef.dotProduct_inv_mulVec_pos`, `Matrix.affineQuadMinimizer`, `Matrix.affineQuadMinimizer_def`, `Matrix.dotProduct_affineQuadMinimizer`, `Matrix.mulVec_affineQuadMinimizer`, `Matrix.affineQuadMinimizer_le`, `Matrix.affineQuadMinimizer_eq_iff`, `Matrix.affineQuadMinimizer_kkt_iff`, `Matrix.PosSemidef.add_smul_one_posDef`: closed-form quadratic minimization on the affine hyperplane `u ⬝ᵥ w = 1` (`u ≠ 0`) for positive-definite `G`, plus ridge regularization.
- `Matrix.symmTwoWitness`, `Matrix.symmTwoWitness_def`, `Matrix.symmTwoWitness_apply`, `Matrix.posDef_symmTwoWitness`, `Matrix.affineQuadMinimizer_symmTwoWitness`, `Matrix.symmTwoWitness_quad_lower_bound`, `Matrix.symmTwoAntiWitness`, `Matrix.symmTwoAntiWitness_def`, `Matrix.symmTwoAntiWitness_apply`, `Matrix.isHermitian_symmTwoAntiWitness`, `Matrix.genEigenvaluesInc_symmTwoAntiWitness_symmTwoWitness_zero`, `Matrix.genTrace_min_symmTwoAntiWitness_symmTwoWitness`: concrete non-diagonal `2 × 2` symmetric positive-definite witnesses instantiating affine quadratic minimization and generalized trace minimization.

**Literature-linked results**

- *theorem, close match* — Concrete 2x2 witnesses for affine quadratic minimization and generalized eigenvalue trace minimization. (4 declarations; Fan 1949; Horn & Johnson 2012)

**Sources**: [Fan 1949](https://doi.org/10.1073/pnas.35.11.652), *On a Theorem of Weyl Concerning Eigenvalues of Linear Transformations I*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Proximal Subdifferentials, Second Subderivatives, and Twice Epi-Differentiability

`PaperLib.Optimization.VariationalAnalysis.TwiceEpiDifferentiability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/TwiceEpiDifferentiability.lean) · 47 public theorems · 7 definitions · 1,350 lines

Flags: 1 formalization caveat

Second-order variational analysis of extended-real functions on real inner product spaces, following Rockafellar–Wets (Chapter 13) and Chieu–Hien–Nghia–Tuan:

1. **Proximal subdifferentials (`proximalSubdiff`)**: quadratic lower-support definition, equivalent lower-limit characterization, inclusions into Fréchet and limiting subdifferentials, local congruence, extraction from prox-regularity, and inclusion of the convex subdifferential.
2. **Subdifferential continuity (`IsSubdifferentiallyContinuousAtFor`) and hypomonotonicity**: continuity along the limiting subdifferential graph, sufficient conditions from continuity or Lipschitz continuity on the finite domain, removal of the value bound from prox-regularity, and local hypomonotonicity of the limiting subdifferential (Rockafellar–Wets Theorem 13.36).
3. **Second subderivatives (`secondSubderiv`), twice epi-differentiability (`IsTwiceEpiDiffAtFor`), and critical cones (`criticalCone`)**: second-order difference quotients, local congruence, sequential lower bound, positive homogeneity of degree two, lower semicontinuity, quadratic lower bounds, infinity outside the critical cone, and nonnegativity at local minima.
4. **Second-order calculus and optimality**: Euler's identity for positively homogeneous degree-two functions (`inner_eq_two_mul_of_posHomTwo`), inclusion of the graphical derivative of the limiting subdifferential in the proximal and limiting subdifferentials of the half second subderivative (Rockafellar–Wets Theorem 13.40 inclusion), and the finite-dimensional characterization of quadratic growth (Rockafellar–Wets Theorem 13.24).
5. **Witnesses**: explicit evaluation and twice epi-differentiability of `x ↦ (1 / 2) * ‖x‖ ^ 2`, and emptiness of `proximalSubdiff (fun x : ℝ ↦ (-|x| : EReal)) 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`proximalSubdiff`, `proximalSubdiff_def`, `mem_proximalSubdiff_iff`, `mem_proximalSubdiff_iff_bot_lt_liminf`, `proximalSubdiff_subset_innerFrechetSubdiff`, `proximalSubdiff_subset_innerLimitingSubdiff`, `proximalSubdiff_congr_nhds`, `mem_proximalSubdiff_of_isProxRegularAtFor`, `convex_subdiff_subset_proximalSubdiff`, `IsSubdifferentiallyContinuousAtFor`, `isSubdifferentiallyContinuousAtFor_def`, `isSubdifferentiallyContinuousAtFor_iff`, `isSubdifferentiallyContinuousAtFor_of_continuousAt`, `isSubdifferentiallyContinuousAtFor_of_continuousWithinAt_dom`, `isSubdifferentiallyContinuousAtFor_of_lipschitzOn_dom`, `IsProxRegularAtFor.without_value_bound`, `hypomonotone_of_isProxRegularAtFor`, `secondDiffQuotient`, `secondDiffQuotient_def`, `secondDiffQuotient_apply`, `secondSubderiv_eq_liminf_secondDiffQuotient`, `IsTwiceEpiDiffAtFor`, `isTwiceEpiDiffAtFor_def`, `isTwiceEpiDiffAtFor_iff`, `criticalCone`, `criticalCone_def`, `mem_criticalCone_iff`, `secondSubderiv_congr_nhds`, `secondSubderiv_le_liminf_seq`, `secondSubderiv_zero_le_zero`, `secondSubderiv_posHomTwo`, `lowerSemicontinuous_secondSubderiv`, `quadratic_lower_le_secondSubderiv`, `neg_mul_norm_sq_le_secondSubderiv_of_mem_proximalSubdiff`, `secondSubderiv_ne_bot_of_mem_proximalSubdiff`, `inner_le_subderiv_of_mem_innerFrechetSubdiff`, `secondSubderiv_eq_top_of_notMem_criticalCone`, `zero_mem_criticalCone_of_mem_proximalSubdiff`, `secondSubderiv_ge_of_quadraticGrowth`, `secondSubderiv_nonneg_of_isLocalMin` …

**Literature-linked results**

- *theorem, exact match* — Positive degree-2 homogeneity, lower semicontinuity, and proximal-subgradient quadratic lower bounds for second subderivatives. (4 declarations; Rockafellar & Wets 1998; Mohammadi & Sarabi 2020)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mohammadi & Sarabi 2020](https://doi.org/10.1137/19m1300066), *Twice Epi-Differentiability of Extended-Real-Valued Functions with Applications in Composite Optimization*; [Poliquin & Rockafellar 1996](https://doi.org/10.1090/s0002-9947-96-01544-9), *Prox-regular functions in variational analysis*


### Elementary Power-Norm Inequalities, Quasi-Additive Desingularizers, and Two-Sided KL Theory

`PaperLib.Optimization.VariationalAnalysis.TwoSidedKL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/TwoSidedKL.lean) · 48 public theorems · 6 definitions · 947 lines

This module develops three reusable components for nonmonotone and high-order variational optimization in real normed spaces:

1. **Elementary `p`-norm power inequalities**: for any real exponent `1 ≤ p` and vectors `a b` in a seminormed additive commutative group `E`, we prove the weighted lower bound `lam ^ (p - 1) * ‖a‖ ^ p - (lam / (1 - lam)) ^ (p - 1) * ‖b‖ ^ p ≤ ‖a + b‖ ^ p` for `lam ∈ Set.Ioo 0 1`, its balanced specialization `2 ^ (1 - p) * ‖a‖ ^ p - ‖b‖ ^ p ≤ ‖a + b‖ ^ p`, and the paired upper bounds `‖a + b‖ ^ p ≤ 2 ^ (p - 1) * (‖a‖ ^ p + ‖b‖ ^ p)` and `‖a - b‖ ^ p ≤ 2 ^ (p - 1) * (‖a‖ ^ p + ‖b‖ ^ p)`. (For subadditive exponents `0 ≤ q ≤ 1`, `(x + y) ^ q ≤ x ^ q + y ^ q` is already available in Mathlib as `Real.rpow_add_le_add_rpow`.)
2. **Quasi-additive concave desingularizing functions**: `IsQuasiAdditiveDesingularizingOn η c ψ` requires `TauCeti.IsDesingularizingOn η ψ`, `0 < c`, and the reciprocal-derivative subadditivity bound `(deriv ψ (s + t))⁻¹ ≤ c * ((deriv ψ s)⁻¹ + (deriv ψ t)⁻¹)` whenever `s, t ∈ Set.Ioo 0 η` with `s + t < η`. We establish horizon/constant monotonicity, positive scaling invariance, the exact constant-`1` witness for `TauCeti.lojasiewiczProfile a θ` (`θ ∈ Set.Ico 0 1`), and closure under nonempty finite sums.
3. **Two-sided (absolute-value) subdifferential KL property and Łojasiewicz exponent**: `SatisfiesTwoSidedKLOn`, `HasLocalTwoSidedKLAt`, `HasLocalQuasiAdditiveTwoSidedKLAt`, `IsTwoSidedKLFun`, and `HasTwoSidedLojasiewiczAt` (for `θ ∈ Set.Ico 0 1`), together with positive-exponent gradient-bound characterizations, exponent monotonicity, bridges to one-sided subdifferential KL predicates, automatic satisfaction at noncritical points, three uniformized compact-level-set KL lemmas (general, quasi-additive, and exponent-preserving Łojasiewicz), and `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `VariationalAnalysis.weighted_rpow_sub_le_norm_add_rpow`, `VariationalAnalysis.norm_add_rpow_ge`, `VariationalAnalysis.norm_add_rpow_le`, `VariationalAnalysis.norm_sub_rpow_le`.
- `VariationalAnalysis.IsQuasiAdditiveDesingularizingOn`, `VariationalAnalysis.isQuasiAdditiveDesingularizingOn_const_mul`, `VariationalAnalysis.isQuasiAdditiveDesingularizingOn_lojasiewiczProfile`, `VariationalAnalysis.isQuasiAdditiveDesingularizingOn_finset_sum`.
- `VariationalAnalysis.SatisfiesTwoSidedKLOn`, `VariationalAnalysis.HasLocalTwoSidedKLAt`, `VariationalAnalysis.HasLocalQuasiAdditiveTwoSidedKLAt`, `VariationalAnalysis.IsTwoSidedKLFun`, `VariationalAnalysis.HasTwoSidedLojasiewiczAt`, `VariationalAnalysis.hasTwoSidedLojasiewiczAt_iff_exists_rpow_le_norm`, `VariationalAnalysis.HasTwoSidedLojasiewiczAt.mono_exponent`, `VariationalAnalysis.hasTwoSidedLojasiewiczAt_of_zero_notMem_limitingSubdiff`, `VariationalAnalysis.exists_uniform_twoSidedKL_of_isCompact`, `VariationalAnalysis.exists_uniform_quasiAdditiveTwoSidedKL_of_isCompact`, `VariationalAnalysis.exists_uniform_twoSidedLojasiewicz_of_isCompact`.
- `VariationalAnalysis.exists_nontrivial_isQuasiAdditiveDesingularizingOn`, `VariationalAnalysis.exists_nontrivial_isDesingularizingOn_not_isQuasiAdditive`, `VariationalAnalysis.exists_nontrivial_hasTwoSidedLojasiewiczAt`, `VariationalAnalysis.exists_nontrivial_not_isTwoSidedKLFun`.

**Literature-linked results**

- *theorem, close match* — Implications showing that two-sided and quasi-additive two-sided KL properties imply the standard one-sided subdifferential KL property. (3 declarations; Attouch, Bolte, Redont & Soubeyran 2010; Attouch, Bolte & Svaiter 2011)

**Sources**: [Attouch, Bolte, Redont & Soubeyran 2010](https://doi.org/10.1287/moor.1100.0449), *Proximal Alternating Minimization and Projection Methods for Nonconvex Problems: An Approach Based on the Kurdyka-Lojasiewicz Inequality*; [Attouch, Bolte & Svaiter 2011](https://doi.org/10.1007/s10107-011-0484-9), *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss-Seidel methods*; [Bolte, Daniilidis & Lewis 2007](https://doi.org/10.1137/050644641), *The Łojasiewicz Inequality for Nonsmooth Subanalytic Functions with Applications to Subgradient Dynamical Systems*; [Kurdyka 1998](https://doi.org/10.5802/aif.1638), *On gradients of functions definable in o-minimal structures*


### Unbounded O-Minimal Kurdyka–Łojasiewicz Inequality

`PaperLib.Optimization.VariationalAnalysis.UnboundedKL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/UnboundedKL.lean) · 41 public theorems · 5 definitions · 1,463 lines

This module establishes the unbounded Kurdyka–Łojasiewicz (`KL`) inequality for real-valued functions definable in an arbitrary geometric o-minimal structure expanding the real ordered field (after Kurdyka, *Ann. Inst. Fourier* 48(3), 1998; van den Dries, *Tame Topology and O-Minimal Structures*, 1998; and Ji and Telgarsky, *NeurIPS* 33, 2020) under standard Lean axioms.

**Main declarations**

- `VariationalAnalysis.IsSmoothDesingularizingOn`, `VariationalAnalysis.isSmoothDesingularizingOn_of_isDesingularizingOn`, `VariationalAnalysis.isSmoothDesingularizingOn_lojasiewiczProfile`.
- `VariationalAnalysis.radialGrad`, `VariationalAnalysis.sphericalGrad`, `VariationalAnalysis.radialGrad_eq_inner_unit`, `VariationalAnalysis.inner_sphericalGrad_self_eq_zero`, `VariationalAnalysis.inner_radialGrad_sphericalGrad_eq_zero`, `VariationalAnalysis.norm_radialGrad`, `VariationalAnalysis.norm_sq_gradient_eq_radialGrad_add_sphericalGrad`.
- `VariationalAnalysis.exists_unbounded_oMinimal_kl`, `VariationalAnalysis.exists_unbounded_oMinimal_kl_of_differentiableOn`.
- `VariationalAnalysis.homogeneousAngleSq`, `VariationalAnalysis.invNormSq`, `VariationalAnalysis.isSmoothDesingularizingOn_two_mul_sqrt`, `VariationalAnalysis.homogeneousAngleSq_unbounded_kl`, `VariationalAnalysis.not_exists_unbounded_kl_invNormSq`.

**Literature-linked results**

- *theorem, close match* — Pythagorean orthogonality and norm bounds for the radial-spherical gradient splitting used in Kurdyka's theorem. (4 declarations; Kurdyka 1998; van den Dries 1998)

**Sources**: [Kurdyka 1998](https://doi.org/10.5802/aif.1638), *On gradients of functions definable in o-minimal structures*; [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Bolte, Daniilidis & Lewis 2007](https://doi.org/10.1137/050644641), *The Łojasiewicz Inequality for Nonsmooth Subanalytic Functions with Applications to Subgradient Dynamical Systems*; [Ioffe 2009](https://doi.org/10.1137/080722059), *An Invitation to Tame Optimization*


### Uniform Monotonicity, Uniform Firm Nonexpansiveness, Uniform Convexity, and Uniform Smoothness

`PaperLib.Optimization.VariationalAnalysis.UniformConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/UniformConvexity.lean) · 99 public theorems · 13 definitions · 1,469 lines

Moduli, scalar Young–Fenchel conjugation, uniform monotonicity, uniform firm nonexpansiveness, resolvent bridges, gauges of uniform convexity/smoothness, quadratic growth, and pure-proofs under standard Lean axioms of Zălinescu's duality and subdifferential equivalences on real inner product and Hilbert spaces.

**Main declarations**

- Moduli & scalar conjugation: `IsModulus`, `IsIncreasingModulus`, `scalarConj`, `le_add_scalarConj`, `fenchelConjugate_even_eq_scalarConj`, `scalarConj_scalarConj_le`, `isIncreasingModulus_scalarConj_of_tendsto`, `tendsto_scalarConj_div_zero_of_quad_lower`.
- Operators & resolvent bridge: `IsMonotoneWithModulus`, `IsUniformlyMonotone`, `IsFirmlyNonexpansiveWithModulus`, `IsUniformlyFirmlyNonexpansive`, `isMonotoneWithModulus_iff_isFirmlyNonexpansiveWithModulus_resolvent`, `isUniformlyMonotone_iff_isUniformlyFirmlyNonexpansive_resolvent`.
- Convexity, smoothness, gauges & duality: `IsUniformlyConvexWith`, `IsUniformlyConvex`, `uniformConvexityGauge`, `IsUniformlySmoothWith`, `IsUniformlySmooth`, `uniformSmoothnessGauge`, `quad_lower_bound_uniformConvexityGauge`, `isIncreasingModulus_scalarBiconj_uniformConvexityGauge`, `ne_top_of_isUniformlySmooth`, `isUniformlySmoothWith_fenchelConjugate_of_isUniformlyConvexWith`, `isUniformlyConvexWith_fenchelConjugate_of_isUniformlySmoothWith`, `isUniformlyConvex_iff_isUniformlySmooth_fenchelConjugate`, `isUniformlyConvex_iff_isUniformlyMonotone_subdifferential`, plus nontrivial witnesses.

**Literature-linked results**

- *theorem, exact match* — Equivalence between uniform monotonicity and uniform firm nonexpansiveness of resolvents, and maximal-modulus characterizations via uniform convexity/smoothness gauges. (5 declarations; Zalinescu 2002; Bauschke & Combettes 2017)

**Sources**: [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Union Upper Semicontinuous Set-Valued Operators and Calmness

`PaperLib.Optimization.VariationalAnalysis.UnionUsc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/UnionUsc.lean) · 66 public theorems · 10 definitions · 604 lines

This module develops set-valued upper semicontinuity, calmness and pointwise Lipschitz continuity within subsets, finite union upper semicontinuous decompositions, invariant-ball active-index identification, closedness of fixed-point sets, and concrete sharpness witnesses on normed spaces:

1. **Set-valued upper semicontinuity**: `SetValuedMap.IsUscWithin`, `SetValuedMap.IsUscAt`, `SetValuedMap.IsUscOn`, metric characterization `SetValuedMap.isUscWithin_iff_metric`, and compact-fiber sequential selection `SetValuedMap.IsUscWithin.bounded_and_tendsto_mem`.
2. **Calmness and pointwise Lipschitz regularity**: `SetValuedMap.IsCalmAtWithin`, Lipschitz singleton bridges `SetValuedMap.isCalmAtWithin_singleton_of_lipschitzOnWith`, and `SetValuedMap.IsPointwiseLipschitzAtWithin`.
3. **Union upper semicontinuous decompositions**: `SetValuedMap.activeIndices`, `SetValuedMap.IsUnionUscDecomp`, `SetValuedMap.IsUnionUsc`, `SetValuedMap.fixedPoints`, invariant-ball component identification `SetValuedMap.exists_ball_activeIndices_subset`, and closedness of fixed-point sets `SetValuedMap.isClosed_fixedPoints_of_isUnionUsc`.
4. **Non-vacuity and sharpness witnesses**: contraction and piecewise interval correspondences on `ℝ` (`SetValuedMap.isUnionUsc_half_singleton`, `SetValuedMap.notFixedWitnessMap`, `SetValuedMap.isUnionUsc_notFixedWitnessMap`).

**Main declarations**

- `SetValuedMap.IsUscWithin`, `SetValuedMap.IsUscAt`, `SetValuedMap.IsUscOn`, `SetValuedMap.isUscWithin_iff_metric`, `SetValuedMap.IsUscWithin.exists_mapClusterPt_mem`, `SetValuedMap.IsUscWithin.exists_subseq_tendsto_mem`, `SetValuedMap.IsUscWithin.bounded_and_tendsto_mem`.
- `SetValuedMap.IsCalmAtWithin`, `SetValuedMap.isCalmAtWithin_singleton_of_lipschitzOnWith`, `SetValuedMap.isCalmAtWithin_singleton_of_lipschitzWith`, `SetValuedMap.IsPointwiseLipschitzAtWithin`.
- `SetValuedMap.activeIndices`, `SetValuedMap.IsUnionUscDecomp`, `SetValuedMap.IsUnionUsc`, `SetValuedMap.fixedPoints`, `SetValuedMap.exists_nhds_activeIndices_subset`, `SetValuedMap.exists_ball_activeIndices_subset`, `SetValuedMap.isClosed_fixedPoints_of_isUnionUsc`.
- `SetValuedMap.isUnionUsc_half_singleton`, `SetValuedMap.notFixedWitnessMap`, `SetValuedMap.isUnionUsc_notFixedWitnessMap`, `SetValuedMap.neg_one_notMem_fixedPoints_notFixedWitnessMap`.

**Literature-linked results**

- *theorem, close match* — Metric characterization of upper semicontinuity, local active-index stability, and closedness of fixed-point sets for union-USC operators. (4 declarations; Aubin & Frankowska 2009; Dontchev & Rockafellar 2014)

**Sources**: [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*


### Subdifferential Regularity, Upper Subdifferentials, and Lower/Upper-$C^1$/$C^2$ Functions

`PaperLib.Optimization.VariationalAnalysis.UpperSubdiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/UpperSubdiff.lean) · 58 public theorems · 9 definitions · 1,441 lines

This module develops subdifferential regularity (Rockafellar–Wets, Definitions 7.25 and 10.29, Corollaries 8.11 and 10.33, Theorems 8.49, 9.13, and 10.54), upper Fréchet subdifferentials and their integration with `VariationalAnalysis.upperSubdiff` and `VariationalAnalysis.innerUpperSubdiff` from `SymmetricSubdifferential`, difference-quotient `liminf`/`limsup` characterizations, and lower- and upper-$C^1$/$C^2$ regularity on real normed and inner product spaces, all proved under standard Lean axioms.

**Main declarations**

- **Subdifferential (lower) regularity**: `VariationalAnalysis.IsLowerSubdiffRegularAt`, `VariationalAnalysis.IsLowerSubdiffRegularAt.limitingSubdiff_eq_frechetSubdiff`, `VariationalAnalysis.IsLowerSubdiffRegularAt.innerLimitingSubdiff_eq_innerFrechetSubdiff`, `VariationalAnalysis.clarkeSubdiff_eq_limitingSubdiff_of_isLowerSubdiffRegularAt`, `VariationalAnalysis.clarkeGradSubdiff_eq_innerLimitingSubdiff_of_isLowerSubdiffRegularAt`, `VariationalAnalysis.clarkeGradSubdiff_eq_innerFrechetSubdiff_of_isLowerSubdiffRegularAt`, `VariationalAnalysis.isNormallyRegularAt_of_eventuallyEq_nhds`, `VariationalAnalysis.isLowerSubdiffRegularAt_of_convex_epigraph`, `VariationalAnalysis.isLowerSubdiffRegularAt_coe_of_convexOn_nhds`, `VariationalAnalysis.isLowerSubdiffRegularAt_add_coe_of_contDiffAt`, `VariationalAnalysis.isLowerSubdiffRegularAt_coe_of_contDiffAt`, `VariationalAnalysis.isLowerSubdiffRegularAt_coe_of_hasStrictFDerivAt`.
- **Difference-quotient characterizations and upper subdifferentials**: `VariationalAnalysis.mem_innerFrechetSubdiff_coe_iff_liminf`, `VariationalAnalysis.upperFrechetSubdiff`, `VariationalAnalysis.upperFrechetSubdiff_def`, `VariationalAnalysis.upperFrechetSubdiff_subset_upperSubdiff`, `VariationalAnalysis.innerUpperFrechetSubdiff`, `VariationalAnalysis.innerUpperFrechetSubdiff_subset_innerUpperSubdiff`, `VariationalAnalysis.mem_innerUpperFrechetSubdiff_coe_iff_limsup`, `VariationalAnalysis.IsUpperSubdiffRegularAt`, `VariationalAnalysis.IsUpperSubdiffRegularAt.upperSubdiff_eq_upperFrechetSubdiff`, `VariationalAnalysis.IsUpperSubdiffRegularAt.innerUpperSubdiff_eq_innerUpperFrechetSubdiff`, `VariationalAnalysis.clarkeGradSubdiff_eq_innerUpperSubdiff_of_isUpperSubdiffRegularAt`, `VariationalAnalysis.clarkeGradSubdiff_eq_innerUpperFrechetSubdiff_of_isUpperSubdiffRegularAt`, `VariationalAnalysis.isUpperSubdiffRegularAt_coe_of_concaveOn_nhds`.
- **Lower- and upper-$C^1$ and $C^2$ functions**: `VariationalAnalysis.IsLowerC1At`, `VariationalAnalysis.IsUpperC1At`, `VariationalAnalysis.IsLowerC2On`, `VariationalAnalysis.IsUpperC2On`, `VariationalAnalysis.isLowerC2On_of_isWeaklyConvexOn`, `VariationalAnalysis.isUpperC2On_of_isWeaklyConcaveOn`, `VariationalAnalysis.isWeaklyConcaveOn_sInf_of_compact`, `VariationalAnalysis.isUpperC2On_sInf_of_compact`, `VariationalAnalysis.IsLowerC2On.isLowerSubdiffRegularAt`, `VariationalAnalysis.IsUpperC2On.isUpperSubdiffRegularAt`, `VariationalAnalysis.IsUpperC2On.exists_local_quadratic_upper_bound`, `VariationalAnalysis.IsUpperC2On.exists_compact_quadratic_upper_bound`.
- **Concrete witnesses**: `VariationalAnalysis.isUpperC2On_neg_abs`, `VariationalAnalysis.isUpperSubdiffRegularAt_neg_abs_zero`, `VariationalAnalysis.not_isLowerSubdiffRegularAt_neg_abs_zero`, `VariationalAnalysis.not_differentiableAt_neg_abs_zero`, `VariationalAnalysis.isLowerC2On_abs`, `VariationalAnalysis.isLowerSubdiffRegularAt_abs_zero`, `VariationalAnalysis.not_isUpperSubdiffRegularAt_abs_zero`.

**Literature-linked results**

- *theorem, exact match* — Convexity and closedness of upper Frechet subdifferentials, upper regularity of locally concave functions, and coincidence with limiting upper subdifferentials. (4 declarations; Rockafellar & Wets 1998; Mordukhovich 2006)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Clarke, Stern & Wolenski 1995](https://doi.org/10.68381/jca02008), *Proximal Smoothness and the Lower-C 2 Property*


### Quantitative Ekeland Principles, Smooth Palais–Smale Sequences, and Metric Slope Error Bounds

`PaperLib.Optimization.VariationalAnalysis.VariationalPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/VariationalPrinciple.lean) · 32 public theorems · 2 definitions · 828 lines

This module develops quantitative variational principles and metric slope error bounds on complete metric spaces and real Banach and inner product spaces, building directly on Ekeland's variational principle (`LowerSemicontinuous.exists_add_mul_dist_le_and_lt_add_mul_dist`) and the metric descending slope (`TauCeti.descendingSlope`):

1. **Global linear and quadratic metric error-bound predicates**: `HasGlobalLinearErrorBound φ c μ` and `HasGlobalQuadraticErrorBound φ c μ` assert nonemptiness of the sublevel set `{z | φ z ≤ c}` together with the global metric distance bounds `μ * Metric.infDist x {z | φ z ≤ c} ≤ max (φ x - c) 0` and `(μ / 2) * Metric.infDist x {z | φ z ≤ c} ^ 2 ≤ max (φ x - c) 0`, equipped with complete definitional, `@[simp, grind =]`, projection, and monotonicity APIs.
2. **Two-parameter Ekeland localization and Banach Palais–Smale principle**: `exists_ekeland_two_param` and `exists_ekeland_two_param_iInf` establish joint localization `dist y x₀ ≤ r` and metric descending slope control `|∂φ|(y) ≤ ε / r` from `φ x₀ ≤ m + ε`; `exists_palais_smale_slope_seq` constructs minimizing Palais–Smale sequences with `φ (y n) → ⨅ z, φ z` and `|∂φ|(y n) → 0`; `exists_norm_fderiv_le_of_ekeland` and `iInf_norm_fderiv_eq_zero` specialize to Fréchet-differentiable functionals on real Banach spaces, yielding `⨅ y, ‖fderiv ℝ f y‖ = 0`.
3. **Azé–Corvellec–Ioffe metric slope error bound and exact Banach convex converse**: `hasGlobalLinearErrorBound_of_le_descendingSlope` proves that a uniform descending-slope lower bound `|∂φ|(x) ≥ μ` outside `{z | φ z ≤ c}` implies `HasGlobalLinearErrorBound φ c μ` on any nonempty complete metric space; `le_descendingSlope_of_hasGlobalLinearErrorBound_of_convexOn` proves the converse for convex functions on real normed spaces, yielding the exact equivalence `hasGlobalLinearErrorBound_iff_le_descendingSlope` on real Banach spaces.
4. **Łojasiewicz–Kurdyka slope inequality to global quadratic error bounds**: `hasGlobalQuadraticErrorBound_of_sqrt_le_descendingSlope` transforms the gradient/slope inequality `|∂φ|(x) ≥ √(2 μ (φ x - c))` via `z ↦ √(max (φ z - c) 0)` into `HasGlobalQuadraticErrorBound φ c μ`.
5. **Canonical Palais–Smale non-attainment and linear vs. quadratic separation witnesses**: `Real.exp` on `ℝ` satisfies `⨅ t, Real.exp t = 0` and `⨅ t, |deriv Real.exp t| = 0` without attaining a minimum (`not_isMinOn_exp`); `x ↦ ‖x‖` on any nontrivial real normed space has unit descending slope away from `0` and satisfies `HasGlobalLinearErrorBound` with `μ = 1` while failing `HasGlobalQuadraticErrorBound`; and `x ↦ ‖x‖ ^ 2 / 2` on any nontrivial real inner product space satisfies `HasGlobalQuadraticErrorBound` with `μ = 1` and descending slope `‖x‖` while failing `HasGlobalLinearErrorBound` for every `μ > 0`.

**Main declarations**

- `VariationalAnalysis.HasGlobalLinearErrorBound`, `VariationalAnalysis.hasGlobalLinearErrorBound_def`, `VariationalAnalysis.hasGlobalLinearErrorBound_iff`, `VariationalAnalysis.HasGlobalLinearErrorBound.nonempty_sublevel`, `VariationalAnalysis.HasGlobalLinearErrorBound.mul_infDist_le`, `VariationalAnalysis.HasGlobalLinearErrorBound.mono_slope`: global linear metric error-bound predicate and API.
- `VariationalAnalysis.HasGlobalQuadraticErrorBound`, `VariationalAnalysis.hasGlobalQuadraticErrorBound_def`, `VariationalAnalysis.hasGlobalQuadraticErrorBound_iff`, `VariationalAnalysis.HasGlobalQuadraticErrorBound.nonempty_sublevel`, `VariationalAnalysis.HasGlobalQuadraticErrorBound.mul_infDist_sq_le`, `VariationalAnalysis.HasGlobalQuadraticErrorBound.mono_curvature`: global quadratic metric error-bound predicate and API.
- `VariationalAnalysis.exists_ekeland_two_param`, `VariationalAnalysis.exists_ekeland_two_param_iInf`, `VariationalAnalysis.exists_palais_smale_slope_seq`, `VariationalAnalysis.exists_norm_fderiv_le_of_ekeland`, `VariationalAnalysis.iInf_norm_fderiv_eq_zero`: two-parameter Ekeland variational principle and Banach Palais–Smale corollaries.
- `VariationalAnalysis.hasGlobalLinearErrorBound_of_le_descendingSlope`, `VariationalAnalysis.le_descendingSlope_of_hasGlobalLinearErrorBound_of_convexOn`, `VariationalAnalysis.hasGlobalLinearErrorBound_iff_le_descendingSlope`: Azé–Corvellec–Ioffe metric slope error bound and Banach convex equivalence.
- `VariationalAnalysis.hasGlobalQuadraticErrorBound_of_sqrt_le_descendingSlope`: Łojasiewicz–Kurdyka slope inequality to global quadratic error bound.
- `VariationalAnalysis.iInf_exp_eq_zero`, `VariationalAnalysis.iInf_abs_deriv_exp_eq_zero`, `VariationalAnalysis.not_isMinOn_exp`, `VariationalAnalysis.descendingSlope_norm_eq_one`, `VariationalAnalysis.hasGlobalLinearErrorBound_norm`, `VariationalAnalysis.not_hasGlobalQuadraticErrorBound_norm`, `VariationalAnalysis.hasGlobalQuadraticErrorBound_half_norm_sq`, `VariationalAnalysis.descendingSlope_half_norm_sq`, `VariationalAnalysis.not_hasGlobalLinearErrorBound_half_norm_sq`: concrete Palais–Smale and linear vs. quadratic error-bound separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Metric-slope evaluations and strict separation between global linear error bounds (norm) and quadratic error bounds (half squared norm). (4 declarations; Ekeland 1974; Ioffe 2000)

**Sources**: [Ekeland 1974](https://doi.org/10.1016/0022-247x(74)90025-0), *On the variational principle*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*; [Ioffe 2017](https://doi.org/10.1007/978-3-319-64277-2), *Variational Analysis of Regular Mappings*; [Borwein & Lewis 2006](https://doi.org/10.1007/978-0-387-31256-9), *Convex Analysis and Nonlinear Optimization*


### Directional Vector-Field Projection onto Tangent Cones of Convex Sets

`PaperLib.Optimization.VariationalAnalysis.VectorFieldProj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/VectorFieldProj.lean) · 38 public theorems · 5 definitions · 786 lines

Flags: 1 formalization caveat

This module develops the directional vector-field projection $\Pi_P(x, v) = \mathrm{proj}_{T_P(x)}(v)$ onto the Bouligand tangent cone `tangentConeAt ℝ≥0 P x` of a closed convex subset `P` of a real Hilbert space `E`, built directly on `GameTheory.hilbertProjection` and `ODE.convex_tangentConeAt_of_convex`:

1. **Directional vector-field projection (`PaperLib.Optimization.vectorFieldProj`)**: projection of a direction `v : E` onto the Bouligand tangent cone `tangentConeAt ℝ≥0 P x` via `GameTheory.hilbertProjection` (returning `0` when the cone is not nonempty complete convex), with `vectorFieldProj_eq_hilbertProjection`, tangent-cone membership, Moreau cone-projection variational characterization, orthogonality `⟪v - vectorFieldProj P x v, vectorFieldProj P x v⟫_ℝ = 0`, contractivity `‖vectorFieldProj P x v‖ ≤ ‖v‖`, full-space reduction `vectorFieldProj_univ`, stationary-point equivalence `vectorFieldProj_eq_zero_iff_inner_le_zero`, and the tangent + normal cone uniqueness characterization `vectorFieldProj_eq_of_mem_tangentConeAt_of_normal`.
2. **Zarantonello directional limit theorem and variational inequality**: proof that the right-sided difference quotient `δ ↦ δ⁻¹ • (GameTheory.hilbertProjection P _ _ _ (x + δ • v) - x)` converges along `𝓝[>] 0` to `vectorFieldProj P x v` (`tendsto_vectorFieldProj_nhdsGT_zero`), together with the fundamental projected-flow variational inequality `⟪v - vectorFieldProj P x v, y - x⟫_ℝ ≤ 0` and `⟪x - y, vectorFieldProj P x v - v⟫_ℝ ≤ 0` for all `y ∈ P`.
3. **Product-space splitting on `WithLp 2 (E₁ × E₂)`**: identification of `tangentConeAt ℝ≥0` for product convex sets in `WithLp 2 (E₁ × E₂)` and coordinatewise splitting of `vectorFieldProj` across Hilbert product factors.
4. **Nonnegative and positive Euclidean orthants and coordinatewise projection**: `PaperLib.Optimization.euclidNonnegOrthant`, `PaperLib.Optimization.euclidPosOrthant`, `PaperLib.Optimization.scalarPosProj`, `PaperLib.Optimization.posOrthantProj`, exact coordinatewise formula for `GameTheory.hilbertProjection` onto `euclidNonnegOrthant n`, identification `vectorFieldProj (euclidNonnegOrthant n) x v = posOrthantProj x v` for `x ∈ euclidNonnegOrthant n`, equilibrium complementarity characterization, and concrete boundary and interior witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `PaperLib.Optimization.vectorFieldProj`, `PaperLib.Optimization.vectorFieldProj_def`, `PaperLib.Optimization.vectorFieldProj_eq_hilbertProjection`, `PaperLib.Optimization.vectorFieldProj_mem_tangentConeAt`, `PaperLib.Optimization.inner_sub_vectorFieldProj_le_zero_of_mem_tangentConeAt`, `PaperLib.Optimization.inner_vectorFieldProj_sub_eq_zero`, `PaperLib.Optimization.norm_vectorFieldProj_le`, `PaperLib.Optimization.vectorFieldProj_zero`, `PaperLib.Optimization.vectorFieldProj_univ`, `PaperLib.Optimization.vectorFieldProj_eq_of_mem_tangentConeAt_of_normal`.
- `PaperLib.Optimization.tendsto_vectorFieldProj_nhdsGT_zero`, `PaperLib.Optimization.inner_sub_vectorFieldProj_le_zero`, `PaperLib.Optimization.inner_sub_vectorFieldProj_le_zero'`, `PaperLib.Optimization.vectorFieldProj_eq_zero_iff_inner_le_zero`.
- `PaperLib.Optimization.tangentConeAt_prod_withLp_eq`, `PaperLib.Optimization.vectorFieldProj_prod_withLp_eq`, `PaperLib.Optimization.vectorFieldProj_prod_withLp_fst`, `PaperLib.Optimization.vectorFieldProj_prod_withLp_snd`.
- `PaperLib.Optimization.euclidNonnegOrthant`, `PaperLib.Optimization.euclidNonnegOrthant_def`, `PaperLib.Optimization.mem_euclidNonnegOrthant_iff`, `PaperLib.Optimization.zero_mem_euclidNonnegOrthant`, `PaperLib.Optimization.nonempty_euclidNonnegOrthant`, `PaperLib.Optimization.isClosed_euclidNonnegOrthant`, `PaperLib.Optimization.convex_euclidNonnegOrthant`, `PaperLib.Optimization.euclidPosOrthant`, `PaperLib.Optimization.euclidPosOrthant_def`, `PaperLib.Optimization.mem_euclidPosOrthant_iff`, `PaperLib.Optimization.isOpen_euclidPosOrthant`, `PaperLib.Optimization.convex_euclidPosOrthant`, `PaperLib.Optimization.euclidPosOrthant_subset_euclidNonnegOrthant`, `PaperLib.Optimization.scalarPosProj`, `PaperLib.Optimization.scalarPosProj_def`, `PaperLib.Optimization.scalarPosProj_of_pos`, `PaperLib.Optimization.scalarPosProj_of_nonpos`, `PaperLib.Optimization.scalarPosProj_of_nonneg`, `PaperLib.Optimization.scalarPosProj_of_nonpos_of_neg`, `PaperLib.Optimization.posOrthantProj`, `PaperLib.Optimization.posOrthantProj_def`, `PaperLib.Optimization.posOrthantProj_apply`, `PaperLib.Optimization.hilbertProjection_euclidNonnegOrthant_apply`, `PaperLib.Optimization.vectorFieldProj_euclidNonnegOrthant_eq`, `PaperLib.Optimization.posOrthantProj_eq_zero_iff`.

**Sources**: [Dupuis & Nagurney 1993](https://doi.org/10.1007/bf02073589), *Dynamical systems and variational inequalities*; [Nagurney & Zhang 1996](https://doi.org/10.1007/978-1-4615-2301-7), *Projected Dynamical Systems and Variational Inequalities with Applications*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Walkup–Wets Global Lipschitz Theorem for Convex Polyhedral Graphs

`PaperLib.Optimization.VariationalAnalysis.WalkupWets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/WalkupWets.lean) · 4 public theorems · 0 definitions · 298 lines

Global Pompeiu–Hausdorff Lipschitz continuity for multifunctions whose graph is a single convex polyhedron in finite-dimensional real inner product spaces (Walkup–Wets 1969; Rockafellar–Wets, *Variational Analysis*, Example 9.35), proved from a uniform-constant Hoffman error bound across all nonempty affine slices `{z ∈ P | A z = y}`.

**Main declarations**

- `VariationalAnalysis.isSetLipschitzWithOn_of_isConvexPolyhedron_graph`: quantitative Walkup–Wets Lipschitz bound with a strictly positive constant `κ > 0`.
- `VariationalAnalysis.isSetLipschitzOn_of_isConvexPolyhedron_graph`: qualitative Walkup–Wets theorem.
- `VariationalAnalysis.exists_isSetLipschitzOn_halfspace_witness`: nontrivial multi-valued positive witness `x ↦ {y : ℝ | x ≤ y}`.
- `VariationalAnalysis.not_isSetLipschitzOn_stepMultifunction`: sharpness counterexample showing a two-polyhedron union graph failing graph convexity need not be Lipschitz continuous.

**Literature-linked results**

- *theorem, exact match* — Global Hausdorff Lipschitz continuity of convex-polyhedral-graph multifunctions on their effective domains, with halfspace witness and non-polyhedral step counterexample. (4 declarations; Walkup & Wets 1969; Rockafellar & Wets 1998; Hoffman 1952)

**Sources**: [Walkup & Wets 1969](https://doi.org/10.1090/s0002-9939-1969-0246200-8), *A Lipschitzian Characterization of Convex Polyhedra*; [Hoffman 1952](https://doi.org/10.6028/jres.049.027), *On approximate solutions of systems of linear inequalities*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*


### Weak-* Cones, Carathéodory Closedness, and Linear Infinite Farkas Lemmas

`PaperLib.Optimization.VariationalAnalysis.WeakStarCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/WeakStarCone.lean) · 81 public theorems · 9 definitions · 1,147 lines

Weak-* closures, sequential Painlevé–Kuratowski weak-* outer limits, finitely supported nonnegative conic hulls, conic Carathéodory representation, closedness of compact and finitely generated conic hulls, and linear infinite Farkas lemmas on real normed spaces.

**Main declarations**

- `VariationalAnalysis.weakStarClosure`, `VariationalAnalysis.weakStarClosureProd`, `VariationalAnalysis.seqWeakStarLimsup`, `VariationalAnalysis.toWeakDualHomeomorph`, `VariationalAnalysis.toWeakDualProdHomeomorph`, `VariationalAnalysis.isClosed_preimage_toStrongDual_closedBall`, `VariationalAnalysis.le_liminf_norm_of_tendsto_weakDual`.
- `VariationalAnalysis.posMultiplierCone`, `VariationalAnalysis.finsuppCombo`, `VariationalAnalysis.indexedConicHull`, `VariationalAnalysis.apply_nonpos_of_mem_weakStarClosure_indexedConicHull`, `VariationalAnalysis.mul_norm_le_neg_apply_of_mem_weakStarClosure_indexedConicHull`.
- `VariationalAnalysis.exists_linearIndependent_finsuppCombo_of_mem_indexedConicHull`, `VariationalAnalysis.mem_indexedConicHull_iff_exists_card_le_finrank`, `VariationalAnalysis.isClosed_pointedCone_hull_of_isCompact_of_zero_notMem_convexHull`, `VariationalAnalysis.isClosed_indexedConicHull_of_isCompact_of_zero_notMem_convexHull`, `VariationalAnalysis.isClosed_conicHull_of_isCompact_of_forall_apply_le_neg`, `VariationalAnalysis.isClosed_indexedConicHull_of_finite`, `VariationalAnalysis.isClosed_preimage_toStrongDual_indexedConicHull_of_finite`, `VariationalAnalysis.isClosed_preimage_prod_indexedConicHull_of_finite`.
- `VariationalAnalysis.exists_eval_eq_of_strongDual_weakDual`, `VariationalAnalysis.exists_eval_eq_of_strongDual_weakDual_prod`, `VariationalAnalysis.exists_weakStar_sep_of_notMem_weakStarClosure`, `VariationalAnalysis.exists_weakStarProd_sep_of_notMem_weakStarClosureProd`, `VariationalAnalysis.mem_weakStarClosure_indexedConicHull_iff`, `VariationalAnalysis.mem_weakStarClosureProd_characteristicCone_iff`, `VariationalAnalysis.mem_weakStarClosureProd_convexCone_hull_characteristic_iff`.

**Literature-linked results**

- *theorem, exact match* — Coincidence of weak-* and norm closures in finite dimensions and convex-cone closure of positive multiplier and indexed conic hulls. (4 declarations; Goberna & López 1998; Zalinescu 2002)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Goberna & López 1998](https://openalex.org/W83112366), *Linear Semi-Infinite Optimization*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*


### Weak Subdifferentials and Conic Support Functions

`PaperLib.Optimization.VariationalAnalysis.WeakSubdifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/WeakSubdifferential.lean) · 35 public theorems · 4 definitions · 603 lines

This module develops Kasimbeyli's weak subdifferential `VariationalAnalysis.weakSubdiff`, its inner-product representation `VariationalAnalysis.innerWeakSubdiff`, conic supporting functions `VariationalAnalysis.conicSupportFun` and `VariationalAnalysis.innerConicSupportFun`, global optimality, and Kasimbeyli–Mammadov weak-subdifferentiability criteria. All declarations are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Definitions and structure**: `VariationalAnalysis.weakSubdiff`, `VariationalAnalysis.innerWeakSubdiff`, `VariationalAnalysis.conicSupportFun`, and `VariationalAnalysis.innerConicSupportFun`, together with norm-closedness, convexity, real-valued specializations, continuity, and concavity of conic supporting functions.
2. **Global optimality and conic support**: `(0, 0) ∈ weakSubdiff f x₀ ↔ IsMinOn f Set.univ x₀` (and its inner-product counterpart) at finite points, together with the conic-support epigraph inclusion and closure-intersection characterization.
3. **Existence criteria**: nonemptiness of `weakSubdiff f 0` (and `innerWeakSubdiff f 0`) for positively homogeneous functionals bounded below near `0` (globally and on radial cones), and equivalence `(weakSubdiff f x₀).Nonempty ↔ IsLowerLipschitzAt f x₀` (and its inner-product counterpart).
4. **Nontrivial characterizations**: exact characterization of `weakSubdiff` and `innerWeakSubdiff` for `x ↦ |x|` at `0`, and emptiness of `weakSubdiff` and `innerWeakSubdiff` for `x ↦ -Real.sqrt |x|` at `0`.

**Main definitions**

- `VariationalAnalysis.weakSubdiff`: weak subdifferential `∂^w f(x₀) ⊆ StrongDual ℝ E × ℝ`.
- `VariationalAnalysis.conicSupportFun`: conic supporting function `x ↦ y₀ + ξ (x - x₀) - c * ‖x - x₀‖` on a real seminormed space `E`.
- `VariationalAnalysis.innerWeakSubdiff`: primal Riesz-identified weak subdifferential `∂^w_{in} f(x₀) ⊆ H × ℝ` on a real inner product space `H`.
- `VariationalAnalysis.innerConicSupportFun`: inner-product conic supporting function `x ↦ y₀ + ⟪v, x - x₀⟫_ℝ - c * ‖x - x₀‖`.

**Main results**

- `VariationalAnalysis.weakSubdiff_def`, `VariationalAnalysis.mem_weakSubdiff_iff`, `VariationalAnalysis.mem_weakSubdiff_coe_iff`, `VariationalAnalysis.weakSubdiff_of_eq_bot`, `VariationalAnalysis.weakSubdiff_of_eq_top`, `VariationalAnalysis.isClosed_weakSubdiff`, `VariationalAnalysis.convex_weakSubdiff`: membership, boundary emptiness, norm-closedness, and convexity of `weakSubdiff`.
- `VariationalAnalysis.conicSupportFun_def`, `VariationalAnalysis.conicSupportFun_apply`, `VariationalAnalysis.conicSupportFun_self`, `VariationalAnalysis.continuous_conicSupportFun`, `VariationalAnalysis.concaveOn_conicSupportFun`: evaluation, continuity, and concavity of `conicSupportFun`.
- `VariationalAnalysis.innerWeakSubdiff_def`, `VariationalAnalysis.mem_innerWeakSubdiff_iff`, `VariationalAnalysis.mem_innerWeakSubdiff_coe_iff`, `VariationalAnalysis.mem_innerWeakSubdiff_iff_toDual`, `VariationalAnalysis.isClosed_innerWeakSubdiff`, `VariationalAnalysis.convex_innerWeakSubdiff`, `VariationalAnalysis.innerConicSupportFun_def`, `VariationalAnalysis.innerConicSupportFun_apply`, `VariationalAnalysis.innerConicSupportFun_eq_conicSupportFun`: primal Riesz bridge, closedness, and convexity in real inner product spaces.
- `VariationalAnalysis.zero_mem_weakSubdiff_iff_isMinOn`, `VariationalAnalysis.zero_mem_innerWeakSubdiff_iff_isMinOn`, `VariationalAnalysis.mem_weakSubdiff_iff_epigraph_subset`: global optimality and conic-support epigraph characterization.
- `VariationalAnalysis.nonempty_weakSubdiff_zero_of_posHom_bddBelow`, `VariationalAnalysis.nonempty_weakSubdiff_zero_of_posHom_bddBelow_on`, `VariationalAnalysis.nonempty_weakSubdiff_iff_isLowerLipschitzAt`, `VariationalAnalysis.nonempty_weakSubdiff_of_isLowerLipschitzAt`, `VariationalAnalysis.nonempty_innerWeakSubdiff_zero_of_posHom_bddBelow`, `VariationalAnalysis.nonempty_innerWeakSubdiff_iff_isLowerLipschitzAt`, `VariationalAnalysis.nonempty_innerWeakSubdiff_of_isLowerLipschitzAt`: homogeneous and lower-Lipschitz existence criteria.
- `VariationalAnalysis.weakSubdiff_abs_zero`, `VariationalAnalysis.innerWeakSubdiff_abs_zero`, `VariationalAnalysis.weakSubdiff_neg_sqrt_abs_zero_eq_empty`, `VariationalAnalysis.innerWeakSubdiff_neg_sqrt_abs_zero_eq_empty`: concrete evaluations for `|·|` and `-√|·|` at `0`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Weak Sequential Tangent Cones, Dual Polar Cones, and Reflexive Polarity

`PaperLib.Optimization.VariationalAnalysis.WeakTangentCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/WeakTangentCone.lean) · 42 public theorems · 4 definitions · 1,032 lines

This module develops set-algebraic lemmas for dual polar cones, weak sequential Bouligand (contingent) tangent cones, bipolar characterizations for weak-* closures of conic hulls and adjoint-range sums, the Mordukhovich–Nghia polarity theorem between Fréchet normal cones and weak tangent cones in reflexive Banach spaces (alongside finite-dimensional coincidence and Abadie polarity), curve criteria for `posTangentConeAt`, and infinite-dimensional sharpness witnesses:

1. **Dual polar cone set algebra and bipolarity**: `dualPolarCone_empty`, `dualPolarCone_univ`, `dualPolarCone_union`, and weak-* bipolar characterizations for general cones, `indexedConicHull`, and sums `C + Set.range (adjointCLM A)` via weak-* Hahn–Banach separation.
2. **Weak sequential Bouligand tangent cone (`weakTangentConeAt`)**: sequential definition via weak convergence of difference quotients `(t n)⁻¹ • (u n - xBar)` with `u n ∈ S`, `u n → xBar`, and `0 < t n → 0`; eventual-membership equivalence; inclusion of `posTangentConeAt`; positive homogeneity, monotonicity, neighborhood localization, translation and closure invariance; and coincidence with `posTangentConeAt` in finite dimensions via `toWeakSpaceHomeomorph`.
3. **Polarity theorems**: general-space inclusions `frechetNormalCone S xBar ⊆ dualPolarCone (weakTangentConeAt S xBar)` (valid on arbitrary real seminormed spaces without completeness), reflexive equality `frechetNormalCone S xBar = dualPolarCone (weakTangentConeAt S xBar)`, finite-dimensional equality against `posTangentConeAt S xBar`, and Abadie polarity corollaries.
4. **Curve criterion and sharpness**: `mem_posTangentConeAt_of_exists_curve` and a 1D dyadic counterexample showing that `posTangentConeAt` strictly generalizes right-hand curve tangents even without continuity assumptions on the remainder.
5. **Infinite-dimensional separation and polarity sharpness**: on `ℓ²(ℕ, ℝ)`, an explicit closed set at `0` where `lp.single 2 0 1 ∈ weakTangentConeAt S 0 \ posTangentConeAt S 0` and `frechetNormalCone S 0 ≠ dualPolarCone (posTangentConeAt S 0)`, together with a non-membership sharpness witness `xBar ∉ S`.

**Main declarations**

- `VariationalAnalysis.dualPolarCone_empty`, `VariationalAnalysis.dualPolarCone_univ`, `VariationalAnalysis.dualPolarCone_union`.
- `VariationalAnalysis.weakStarClosure_indexedConicHull_eq_dualPolarCone`, `VariationalAnalysis.indexedConicHull_eq_dualPolarCone_of_finite`, `VariationalAnalysis.bipolar_eq_self_of_isClosed_convex_cone`, `VariationalAnalysis.weakStarClosure_add_range_adjointCLM_eq_dualPolarCone`, `VariationalAnalysis.weakStarClosure_eq_dualPolarCone`, `VariationalAnalysis.weakStarClosure_indexedConicHull_add_range_adjointCLM_eq_dualPolarCone`, `VariationalAnalysis.weakStarClosure_comp_add_finsuppCombo_eq_dualPolarCone`.
- `VariationalAnalysis.weakTangentConeAt`, `VariationalAnalysis.weakTangentConeAt_def`, `VariationalAnalysis.mem_weakTangentConeAt_iff`, `VariationalAnalysis.mem_weakTangentConeAt_iff_eventually`, `VariationalAnalysis.posTangentConeAt_subset_weakTangentConeAt`, `VariationalAnalysis.zero_mem_weakTangentConeAt_iff`, `VariationalAnalysis.smul_mem_weakTangentConeAt`, `VariationalAnalysis.weakTangentConeAt_eq_of_eventuallyEq_nhds`, `VariationalAnalysis.weakTangentConeAt_closure`, `VariationalAnalysis.toWeakSpaceHomeomorph`, `VariationalAnalysis.weakTangentConeAt_eq_posTangentConeAt_of_finiteDimensional`.
- `VariationalAnalysis.frechetNormalCone_subset_dualPolarCone_posTangentConeAt`, `VariationalAnalysis.frechetNormalCone_subset_dualPolarCone_weakTangentConeAt`, `VariationalAnalysis.frechetNormalCone_eq_dualPolarCone_weakTangentConeAt_of_reflexive`, `VariationalAnalysis.frechetNormalCone_eq_dualPolarCone_posTangentConeAt_of_finiteDimensional`, `VariationalAnalysis.frechetNormalCone_subset_dualPolarCone_of_subset_posTangentConeAt`, `VariationalAnalysis.frechetNormalCone_eq_dualPolarCone_of_reflexive_of_weakTangentConeAt_subset`.
- `VariationalAnalysis.mem_posTangentConeAt_of_exists_curve`, `VariationalAnalysis.one_mem_posTangentConeAt_dyadic_not_exists_curve`, `VariationalAnalysis.exists_mem_posTangentConeAt_not_exists_curve`.
- `VariationalAnalysis.single_zero_mem_weakTangentConeAt_l2_notMem_posTangentConeAt`, `VariationalAnalysis.exists_mem_weakTangentConeAt_notMem_posTangentConeAt_l2`, `VariationalAnalysis.exists_frechetNormalCone_ne_dualPolarCone_posTangentConeAt_l2`, `VariationalAnalysis.exists_notMem_frechetNormalCone_ne_dualPolarCone_weakTangentConeAt`.

**Literature-linked results**

- *theorem, exact match* — Containment of norm inside weak sequential tangent cones, finite-dimensional equality, and polarity inclusions for Frechet normal cones. (4 declarations; Mordukhovich 2006; Mordukhovich & Nghia 2013)

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Mordukhovich & Nghia 2013](https://doi.org/10.1016/j.na.2013.03.014), *Second-order variational analysis and characterizations of tilt-stable optimal solutions in infinite-dimensional spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*


