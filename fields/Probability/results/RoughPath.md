# Rough Path

Area `PaperLib.Probability.RoughPath` of DeepMind's PaperLib: 41 modules, 1,337 public theorems, 230 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrownianLift` | 33 | Brownian Step-Two $L^2$ Orthogonality, Lévy Area Moments, and Wong–Zakai Convergence |
| `CarnotGroup` | 119 | Free Step-$N$ Nilpotent Lie Group, Lie Algebra, and Carnot–Carathéodory Metric |
| `Coboundary` | 64 | Simplex Coboundaries, Partition Coarsening, and Dyadic Cauchy Bounds |
| `ControlledGluing` | 46 | Controlled Rough Path Pushforward, Subinterval Restriction, and Gluing |
| `ControlledPath` | 83 | Gubinelli Controlled Rough Paths, Banach Completeness, and Smooth Composition |
| `CovarianceVariation` | 11 | Two-Dimensional Variation of Covariance Kernels with Nonpositive Disjoint Increments |
| `DyadicLift` | 41 | Dyadic Itô and Stratonovich Step-Two Lifts, Kolmogorov Brownian Scaling, and Drift Shifts |
| `GaussianAreaMoments` | 19 | Anchored Dyadic Stratonovich Matrices, Gaussian Rough Processes, and Off-Diagonal $L^2$ Chaos |
| `GaussianLift` | 6 | Gaussian Geometric Rough Path Lifts: Uniqueness, Orthogonal Equivariance, and fBM Realization |
| `GaussianModification` | 4 | Measurable Modifications, Dyadic Rough-Path Chaining, and Existence of Gaussian Lifts |
| `LinearRDEExistence` | 35 | Linear Rough Differential Equations and Unconditional Global Existence |
| `LinearRDESmooth` | 8 | Smooth Driver Equivalence for Linear Rough Differential Equations |
| `LinearRDEStability` | 10 | Global Uniqueness and Itô–Lyons Stability for Linear Rough Differential Equations |
| `LyonsContinuity` | 4 | Continuity and Group-Likeness of Lyons's Signature Extension |
| `LyonsDiffControl` | 6 | Difference Controls and Local Uniform Bounds for Rough-Path Stability |
| `LyonsExtension` | 9 | Lyons's Extension Theorem |
| `LyonsSewingCore` | 12 | Levelwise Rough-Path Controls and Inductive Sewing Core for Lyons's Extension |
| `PVariation/Basic` | 50 | Two-Parameter $p$-Variation and Bilinear Product Rules |
| `PVariation/Control` | 20 | Superadditive Controls and $p$-Variation Characterization |
| `PVariation/Controlled` | 28 | Step-Two $p$-Variation Rough Paths and $(p, q)$-Controlled Paths |
| `PVariation/Polygonal` | 2 | Polygonal Approximation in $p$-Variation and Variation Interpolation |
| `PVariation/RoughIntegral` | 29 | $p$-Variation Rough Integration |
| `PVariation/Young` | 18 | $p$-Variation Young Integration and Finite-Horizon Stieltjes Bridge |
| `RoughDistance` | 30 | Matrix Step-Two Operators and Homogeneous $p$-Variation Rough Path Distance |
| `RoughIntegral` | 49 | Enhanced Rough Germs, Gubinelli's Rough Integration Theorem, and Rough Integration by Parts |
| `RoughPaths/SewingLemmaChenSignature/ChenSignatureShuffle` | 30 | Iterated Young Signatures, Chen's Identity, and Ree's Shuffle Algebra |
| `RoughPaths/SewingLemmaChenSignature/GubinelliYoungSewing` | 21 | Quantitative Dyadic Gubinelli Sewing and L. C. Young Integration |
| `RoughPaths/SewingYoung/ChenRoughPaths` | 42 | Level-Two Rough Paths, Chen's Relation, Weakly Geometric Paths, and Rough Integration |
| `RoughPaths/SewingYoung/GubinelliSewing` | 57 | Simplex Controls, $p$-Variation & Hölder Seminorms, Gubinelli Sewing, and Young Integration |
| `Sewing` | 45 | Gubinelli's Sewing Lemma, Young Integration, and Critical Divergence |
| `ShuffleAlgebra` | 74 | Formal Tensor Series, Dual Shuffle Algebra, Group-Like Tensors, and Time-Extended Signatures |
| `Signature/Basic` | 54 | Truncated Signatures of Bounded-Variation Paths: Picard Iteration and Chen's Relation |
| `Signature/Bridge` | 5 | Controlled Signature ODE and Young Signature Bridge |
| `Signature/ControlODE` | 31 | Weak-$L^p$ Compactness and Controlled Signature Differential Equations |
| `Signature/DiscreteKernel` | 24 | Discrete Signature Kernels and Positive Semidefiniteness |
| `Signature/Shuffle` | 11 | Young Calculus, Ree's Shuffle Identities, and Sobolev Signature Flows |
| `SignatureDensity` | 17 | Polishness, Frozen Rough Paths, Time-Augmented Uniqueness, and Signature Density |
| `TimeAugmented` | 8 | Time-Augmented Geometric Rough Paths and Exact Time-Integral Identities |
| `TwoDimVariation` | 92 | Two-Dimensional $p$-Variation and Dyadic 2D Young Covariance Integration |
| `WeightedControlled` | 83 | Weighted Rough Paths, Parabolic Controlled Norms, and Polynomially Weighted Smooth Spaces |
| `YoungProduct` | 7 | Young Integration by Parts, Bochner Identification, and Associativity |

### Brownian Step-Two $L^2$ Orthogonality, Lévy Area Moments, and Wong–Zakai Convergence

`PaperLib.Probability.RoughPath.BrownianLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/BrownianLift.lean) · 33 public theorems · 9 definitions · 978 lines

This module establishes the $L^2(\mathbb{P})$ theory of discrete dyadic Itô, Stratonovich, and planar Lévy area step-two approximants of $d$-dimensional independent pre-Brownian motion: midpoint refinement decomposition, off-diagonal centering, pairwise $L^2(\mathbb{P})$-orthogonality of refinement increments, exact off-diagonal moments and Cauchy differences, limiting `Lp ℝ 2 P` step-two and Lévy area elements, full entrywise Wong–Zakai $L^2(\mathbb{P})$ convergence, the Stratonovich–Itô drift identity in `Lp ℝ 2 P`, and an explicit Wiener-chaos two-dimensional independent pre-Brownian witness.

**Main declarations**

- `RoughPath.dyadicItoStepTwo_succ_sub`: midpoint refinement step decomposition.
- `RoughPath.itoOffDiagStepTwoLp`, `RoughPath.levyAreaOffDiagLp`, `RoughPath.itoStepTwoLp`, `RoughPath.stratStepTwoLp`: off-diagonal and full entrywise `Lp ℝ 2 P` rough-path limits.
- `RoughPath.integral_dyadicItoStepTwo_mul_sub_eq_zero`, `RoughPath.tendsto_toLp_dyadicItoStepTwo_all`, `RoughPath.tendsto_toLp_dyadicStratStepTwo_all`, `RoughPath.stratStepTwoLp_eq_itoStepTwoLp_add_drift`, `RoughPath.exists_two_dim_independent_preBrownian_witness`: refinement $L^2$-orthogonality, Wong–Zakai $L^2$-convergence, Stratonovich–Itô drift identity, and 2D Wiener-chaos witness.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Ito and Stratonovich Brownian rough path lifts and L^2 convergence. (33 declarations; Lyons 1998; Feyel & de La Pradelle 2006)

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Feyel & de La Pradelle 2006](https://doi.org/10.1214/ejp.v11-356), *Curvilinear Integrals Along Enriched Paths*


### Free Step-$N$ Nilpotent Lie Group, Lie Algebra, and Carnot–Carathéodory Metric

`PaperLib.Probability.RoughPath.CarnotGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/CarnotGroup.lean) · 119 public theorems · 19 definitions · 1,202 lines

Foundational infrastructure for $\mathfrak{g}^N(\mathbb{R}^d)$ and $G^N(\mathbb{R}^d)$ in `ProbabilityTheory.TruncatedTensor d N`: `tensorInv`, commutator `tensorBracket`, Carnot dilation `tensorDilation`, `tensorLevelOne`, `tensorPow`, `tensorExp`/`tensorLog` with polynomial inversion and `tensorExp_injOn`, right-normed `iterBracket` spanning `freeNilpotentLie d N`, `segExp`/`polygonalSig`/`polygonalLength`, factorial bounds, `FreeNilpotentGroup d N` with CC norm `ccNorm` and left-invariant metric `ccDist`, and witnesses.

**Main declarations**

- `ProbabilityTheory.tensorInv_tensorMul`, `ProbabilityTheory.tensorBracket`, `ProbabilityTheory.tensorBracket_jacobi`, `ProbabilityTheory.tensorDilation`, `ProbabilityTheory.continuous_tensorDilation`, `ProbabilityTheory.tensorLevelOne`, `ProbabilityTheory.tensorPow`, `ProbabilityTheory.tensorExp`, `ProbabilityTheory.tensorLog`, `ProbabilityTheory.tensorExp_tensorLog`, `ProbabilityTheory.tensorLog_tensorExp`, `ProbabilityTheory.iterBracket`, `ProbabilityTheory.freeNilpotentLie`, `ProbabilityTheory.freeNilpotentLie_eq_span_iterBracket`, `ProbabilityTheory.segExp`, `ProbabilityTheory.polygonalSig`, `ProbabilityTheory.polygonalLength`, `ProbabilityTheory.norm_polygonalSig_le`, `ProbabilityTheory.FreeNilpotentGroup`, `ProbabilityTheory.ccNorm`, `ProbabilityTheory.ccDist`, `ProbabilityTheory.instMetricSpaceFreeNilpotentGroup`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for free nilpotent Lie groups, tensor exponential/logarithm, and Carnot-Caratheodory metrics. (119 declarations; Lyons 1998; Hambly & Lyons 2010)

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Hambly & Lyons 2010](https://doi.org/10.4007/annals.2010.171.109), *Uniqueness for the signature of a path of bounded variation and the reduced path group*


### Simplex Coboundaries, Partition Coarsening, and Dyadic Cauchy Bounds

`PaperLib.Probability.RoughPath.Coboundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/Coboundary.lean) · 64 public theorems · 9 definitions · 800 lines

Flags: 1 formalization caveat

Two-parameter germs, three-point simplex coboundaries, chordal increments, ordered and Chasles additivity on subsets, Riemann-type partition germ sums, dyadic grid interpolation and refinement sums, the Young–Lê greedy partition coarsening bound under superadditive controls, block-wise partition refinement estimates, and geometric dyadic Cauchy bounds on convex intervals.

**Main declarations**

- `RoughPath.germCoboundary`, `RoughPath.chordalIncrement`: three-point simplex coboundary $(\delta \Xi)(s, u, t) = \Xi(s, t) - \Xi(s, u) - \Xi(u, t)$ and chordal increment $(\delta_1 f)(s, t) = f(t) - f(s)$, with linearity and exactness $\delta(\delta_1 f) = 0$.
- `RoughPath.IsOrderedAdditiveOn`, `RoughPath.IsChaslesAdditiveOn`: additivity across ordered triples $s \le u \le t$ in $S$ versus all triples in $S$, characterized on linear orders via endpoint antisymmetry (`RoughPath.isChaslesAdditiveOn_iff_isOrderedAdditiveOn_and_swap`).
- `RoughPath.partitionGermSum`, `RoughPath.dyadicInterpNode`, `RoughPath.dyadicGermSum`: Riemann partition germ sums $\mathcal{S}(\Xi, \pi)$ and level-$n$ dyadic refinement sums $\mathcal{D}_n \Xi(s, t)$, with midpoint splitting and coboundary telescoping.
- `RoughPath.sewingConst`, `RoughPath.norm_partitionGermSum_sub_le_of_control`, `RoughPath.norm_partitionGermSum_refinement_sub_le`, `RoughPath.norm_dyadicGermSum_sub_succ_le_rpow`, `RoughPath.norm_dyadicGermSum_sub_le_rpow`: explicit sewing constant $C_{\mathrm{sew}}(\theta) = 1 + 2 / (1 - 2^{1 - \theta})$, greedy coarsening, block refinement bounds, and sharper dyadic geometric Cauchy bounds.
- `RoughPath.continuous_timeControl`: global continuity of the Euclidean time control `RoughPath.timeControl` on $\mathbb{R} \times \mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for two-parameter coboundary operators and dyadic sewing constants. (64 declarations; Gubinelli 2004; Feyel & de La Pradelle 2006; Lê 2018)

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Friz & Hairer 2020](https://doi.org/10.1007/978-3-030-41556-3), *A Course on Rough Paths*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Feyel & de La Pradelle 2006](https://doi.org/10.1214/ejp.v11-356), *Curvilinear Integrals Along Enriched Paths*; [Lê 2018](https://doi.org/10.1214/20-ejp442), *A stochastic sewing lemma and applications*


### Controlled Rough Path Pushforward, Subinterval Restriction, and Gluing

`PaperLib.Probability.RoughPath.ControlledGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/ControlledGluing.lean) · 46 public theorems · 7 definitions · 549 lines

Continuous $\mathbb{R}$-linear pushforward $(S \circ Y, S \circ Y')$, subinterval restrictions on $[u, v] \subseteq [a, b]$ with rough-integral restriction invariance, and binary gluing of controlled rough paths across $a \le c \le b$.

**Main declarations**

- `RoughPath.controlledRemainder_comp_clm`, `RoughPath.IsControlledPath.comp_clm`, `RoughPath.ControlledPath.mapCLM`: continuous $\mathbb{R}$-linear pushforward and norm bounds.
- `RoughPath.iccIncl`, `RoughPath.TwoParamHolderSpace.restrictIcc`, `RoughPath.HolderRoughPath.restrict`, `RoughPath.ControlledPath.restrict`, `RoughPath.roughIntegral_restrict`, `RoughPath.roughIntegral_self`: subinterval restriction, rough-integral restriction invariance, and unconditional diagonal vanishing.
- `RoughPath.ControlledPath.glue`, `RoughPath.ControlledPath.restrict_glue_left`, `RoughPath.ControlledPath.restrict_glue_right`, `RoughPath.ControlledPath.glue_restrict_self`, `RoughPath.ControlledPath.norm_derivIncrement_glue_le`, `RoughPath.ControlledPath.norm_remainder_glue_le`: binary gluing across $a \le c \le b$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for concatenation and gluing of Gubinelli controlled rough paths. (46 declarations; Gubinelli 2004; Davie 2008)

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Davie 2008](https://doi.org/10.1093/amrx/abm009), *Differential Equations Driven by Rough Paths: An Approach via Discrete Approximation*


### Gubinelli Controlled Rough Paths, Banach Completeness, and Smooth Composition

`PaperLib.Probability.RoughPath.ControlledPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/ControlledPath.lean) · 83 public theorems · 15 definitions · 1,083 lines

This module develops Gubinelli $\alpha$-controlled paths $(Y, Y')$ over a two-parameter $\alpha$-Hölder increment $X : T \times T \to V$, constructs the Banach space $\mathscr{D}_X^{2\alpha}([a, b], E)$ on compact intervals, proves first-level $\alpha$-Hölder regularity and Gubinelli-derivative non-uniqueness, and proves $C^2(\mathbb{R})$ composition stability.

**Main declarations**

- `RoughPath.controlledRemainder`, `RoughPath.IsControlledPath`, `RoughPath.controlledSubmodule`: controlled Taylor remainder, $\alpha$-controlled path predicate, and $\mathbb{R}$-submodule.
- `RoughPath.exists_isControlledPath_ne_zero`, `RoughPath.exists_not_isControlledPath`: domain-authentic positive and negative witnesses on $[0, 1]$.
- `RoughPath.controlledBasepoint`, `RoughPath.ControlledPath`, `RoughPath.ControlledPath.controlledSeminorm`: bundled Banach space $\mathscr{D}_X^{2\alpha}([a, b], E)$ with basepoint-pinned norm, Hölder regularity (`RoughPath.ControlledPath.norm_deriv_apply_le`, `RoughPath.ControlledPath.norm_path_sub_le`), and continuity (`RoughPath.ControlledPath.continuous_deriv`, `RoughPath.ControlledPath.continuous_path`).
- `RoughPath.ControlledPath.const`, `RoughPath.ControlledPath.ofChordal`, `RoughPath.ControlledPath.ofZeroPath`, `RoughPath.exists_ne_controlledPath_same_zero_path`: canonical constructions and Hahn–Banach non-uniqueness of Gubinelli derivatives.
- `RoughPath.isControlledPath_comp_contDiff_two`, `RoughPath.ControlledPath.compContDiffTwo`: smooth $C^2(\mathbb{R})$ composition stability.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Gubinelli controlled rough path spaces and Holder remainder norms. (83 declarations; Gubinelli 2004; Feyel & de La Pradelle 2006)

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Friz & Hairer 2020](https://doi.org/10.1007/978-3-030-41556-3), *A Course on Rough Paths*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Feyel & de La Pradelle 2006](https://doi.org/10.1214/ejp.v11-356), *Curvilinear Integrals Along Enriched Paths*


### Two-Dimensional Variation of Covariance Kernels with Nonpositive Disjoint Increments

`PaperLib.Probability.RoughPath.CovarianceVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/CovarianceVariation.lean) · 11 public theorems · 0 definitions · 749 lines

This module establishes a general deterministic criterion for finite two-dimensional $1 / (2H)$-variation (`RoughPath.HasFiniteTwoDimPVar`) and a quantitative linear-in-length bound with universal constant $6$ (`RoughPath.twoDimPVar_rpow_le_of_nonpos_disjoint`) for covariance kernels $R : \mathbb{R} \times \mathbb{R} \to \mathbb{R}$ in the rough Hurst regime $H \in (0, 1 / 2]$ whose rectangular increments are nonpositive on disjoint intervals and bounded by $C_0 \min(\Delta u, \Delta v)^{2H}$ on arbitrary rectangles. Specializing to stationary-increment variance representations via concavity of $x \mapsto x^{2H}$ on $[0, \infty)$ yields finite two-dimensional $1 / (2H)$-variation and the uniform bound $V_{1/(2H)}(\mathrm{fbmCov}\ H; [s, t]^2)^{1/(2H)} \le 6 (t - s)$ for the fractional Brownian covariance kernel, complemented by the exact Brownian sharpness evaluation $V_1(\mathrm{fbmCov}\ (1/2); [s, t]^2) = t - s$ under standard Lean axioms.

**Main declarations**

- `RoughPath.hasFiniteTwoDimPVar_of_nonpos_disjoint`, `RoughPath.twoDimPVar_rpow_le_of_nonpos_disjoint`: general $2\mathrm{D}$ $1 / (2H)$-variation finiteness and quantitative $6 C_0^{1/(2H)} (t - s)$ bound for kernels with nonpositive disjoint rectangular increments ($0 < H \le 1 / 2$).
- `RoughPath.abs_rectIncrement_half_sub_le`, `RoughPath.rectIncrement_half_sub_nonpos_of_concaveOn`: rectangular Hölder bound and disjoint nonpositivity for covariance kernels of the form $R(x, y) = \frac{1}{2}(v(x) + v(y) - g(|x - y|))$ with concave variogram $g$.
- `RoughPath.hasFiniteTwoDimPVar_fbmCov`, `RoughPath.twoDimPVar_fbmCov_rpow_le`: finite $2\mathrm{D}$ $1 / (2H)$-variation and uniform constant-$6$ bound for `ProbabilityTheory.fbmCov H` on $[s, t]^2$ ($0 < H \le 1 / 2$, $0 \le s \le t$).
- `RoughPath.rectIncrement_min_nonneg`, `RoughPath.twoDimPVar_min`, `RoughPath.rectIncrement_fbmCov_half_eq_zero_of_disjoint`, `RoughPath.twoDimPVar_fbmCov_half`, `RoughPath.twoDimPVar_fbmCov_half_zero`: exact Brownian ($H = 1 / 2$) sharpness benchmarks establishing $V_1(\mathrm{fbmCov}\ (1/2); [s, t]^2) = t - s$ and $V_1(\mathrm{fbmCov}\ (1/2); [0, T]^2) = T$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for finite two-dimensional rho-variation of Gaussian covariance kernels. (11 declarations; Coutin & Qian 2002; Friz & Riedel 2013)

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Mishura 2008](https://doi.org/10.1007/978-3-540-75873-0), *Stochastic Calculus for Fractional Brownian Motion and Related Processes*; [Coutin & Qian 2002](https://doi.org/10.1007/s004400100158), *Stochastic analysis, rough path analysis and fractional Brownian motions*; [Friz & Riedel 2013](https://doi.org/10.1214/12-aihp507), *Convergence rates for the full Gaussian rough paths*


### Dyadic Itô and Stratonovich Step-Two Lifts, Kolmogorov Brownian Scaling, and Drift Shifts

`PaperLib.Probability.RoughPath.DyadicLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/DyadicLift.lean) · 41 public theorems · 7 definitions · 457 lines

This module introduces the discrete dyadic left-point Itô and midpoint/trapezoidal Stratonovich step-two matrix approximants, the antisymmetric dyadic Lévy area approximant, and the Itô–Stratonovich drift-area shift on step-two rough paths, and establishes the exact even-moment Gaussian scaling and Kolmogorov $(2m, m)$-regularity of pre-Brownian motion alongside the pathwise Stratonovich geometric shuffle identity, quadratic-covariation defect, and Chen shift invariance.

**Main declarations**

- `RoughPath.matrixOuterProd`, `RoughPath.matrixTransposeLinearMap`, `RoughPath.nnrealDyadicNode`, `RoughPath.dyadicItoStepTwo`, `RoughPath.dyadicStratStepTwo`, `RoughPath.dyadicLevyArea`, `RoughPath.driftAreaShift`.
- `ProbabilityTheory.IsPreBrownianReal.integral_abs_sub_pow_two_mul`, `ProbabilityTheory.IsPreBrownianReal.isKolmogorovProcess_two_mul`, `ProbabilityTheory.exists_kolmogorov_exponent_gt_of_lt_one_half`, `ProbabilityTheory.IsPreBrownianReal.div_le_one_half_of_integral_abs_sub_rpow_le`, `ProbabilityTheory.IsPreBrownianReal.not_one_half_lt_div_of_integral_abs_sub_rpow_le`.
- `RoughPath.dyadicStratStepTwo_add_swap`, `RoughPath.isGeometricStepTwo_dyadicStratStepTwo`, `RoughPath.dyadicStratStepTwo_diag`, `RoughPath.dyadicStratStepTwo_sub_dyadicItoStepTwo`, `RoughPath.dyadicStratStepTwo_sub_dyadicItoStepTwo_diag_eq_quadraticSum`, `RoughPath.dyadicLevyArea_eq_sub_dyadicItoStepTwo`, `RoughPath.isAntisymmetricStepTwo_dyadicLevyArea`, `RoughPath.isChenMultiplicative_driftAreaShift_iff`, `RoughPath.isGeometricStepTwo_driftAreaShift_neg_iff`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for dyadic piecewise-linear rough path lifts and Levy area approximants. (41 declarations; Lyons 1998; Davie 2008)

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Davie 2008](https://doi.org/10.1093/amrx/abm009), *Differential Equations Driven by Rough Paths: An Approach via Discrete Approximation*


### Anchored Dyadic Stratonovich Matrices, Gaussian Rough Processes, and Off-Diagonal $L^2$ Chaos

`PaperLib.Probability.RoughPath.GaussianAreaMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/GaussianAreaMoments.lean) · 19 public theorems · 5 definitions · 1,424 lines

Foundational definitions and $L^2(P)$ chaos convergence for the Coutin–Qian / Friz–Victoir geometric rough path lift of centered $d$-dimensional Gaussian processes in the rough Hurst regime $1 / 3 < H \le 1 / 2$ on $[0, \infty)$ under standard Lean axioms:

1. **Anchored dyadic Stratonovich matrix sums** (`RoughPath.dyadicAnchoredStratMatrix`): shuffle symmetry, exact diagonal evaluation, and matrix linear equivariance.
2. **Predicates** (`RoughPath.IsGaussianRoughProcess`, `RoughPath.IsGaussianRoughPathLift`, `RoughPath.IsGaussianRoughProcess.isProbabilityMeasure`, `RoughPath.IsGaussianRoughProcess.local_var_bound_of_nonneg`).
3. **Wiener chaos, off-diagonal dyadic $L^2(P)$ Cauchy convergence, and Chasles additivity** (`RoughPath.inProcessWienerChaos_dyadicAnchoredStratMatrix`, `RoughPath.offDiag_dyadicStrat_L2_convergence`, `RoughPath.offDiag_unanchored_L2_chasles`).

**Public declarations** (extracted from source; the module docstring lists none)

`dyadicAnchoredStratMatrix`, `dyadicAnchoredStratMatrix_def`, `dyadicAnchoredStratMatrix_apply`, `dyadicAnchoredStratMatrix_add_transpose`, `dyadicAnchoredStratMatrix_diag`, `dyadicAnchoredStratMatrix_mulVec`, `IsGaussianRoughProcess`, `isGaussianRoughProcess_iff`, `IsGaussianRoughProcess.isProbabilityMeasure`, `IsGaussianRoughProcess.local_var_bound_of_nonneg`, `IsGaussianRoughPathLift`, `isGaussianRoughPathLift_iff`, `tendsto_floor_div_two_pow`, `isGaussianProcess_coord`, `integral_mul_coord_poly_eq`, `eLpNorm_two_toReal_sq`, `dist_toLp_two_le_of_integral_sq_le`, `integral_coord_sq_le_of_var_le`, `integral_abs_rpow_le_of_chaos_sq`, `inProcessWienerChaos_dyadicAnchoredStratMatrix`, `offDiag_dyadicStrat_L2_convergence`, `offDiag_unanchored_L2_chasles`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Wiener chaos L^2 area moment bounds for Gaussian rough processes. (19 declarations; Coutin & Qian 2002; Friz & Riedel 2013; Hu & Nualart 2008)

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Coutin & Qian 2002](https://doi.org/10.1007/s004400100158), *Stochastic analysis, rough path analysis and fractional Brownian motions*; [Friz & Riedel 2013](https://doi.org/10.1214/12-aihp507), *Convergence rates for the full Gaussian rough paths*; [Hu & Nualart 2008](https://doi.org/10.1090/s0002-9947-08-04631-x), *Rough path analysis via fractional calculus*


### Gaussian Geometric Rough Path Lifts: Uniqueness, Orthogonal Equivariance, and fBM Realization

`PaperLib.Probability.RoughPath.GaussianLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/GaussianLift.lean) · 6 public theorems · 0 definitions · 642 lines

Establishes uniform almost-sure $p$-rough path membership, pathwise almost-sure uniqueness on $[0, \infty)^2$, orthogonal invariance and matrix-conjugation equivariance for isotropic Gaussian rough processes, and the realization of $d$-dimensional fractional Brownian motion with its canonical Coutin–Qian / Friz–Victoir geometric rough path lift under standard Lean axioms.

**Main declarations**

- `RoughPath.IsGaussianRoughPathLift.ae_forall_isPRoughPathOn`, `RoughPath.IsGaussianRoughPathLift.ae_eq_on_nonneg`.
- `RoughPath.IsGaussianRoughProcess.mulVec_orthogonal`, `RoughPath.IsGaussianRoughPathLift.mulVec_orthogonal`.
- `RoughPath.isGaussianRoughProcess_fbm`, `RoughPath.exists_fbmGeometricRoughPathLift`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for canonical geometric rough path lifts of Gaussian processes with 1/3 &lt; H &lt;= 1/2. (6 declarations; Coutin & Qian 2002; Friz & Riedel 2013; Hu & Nualart 2008)

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Biagini, Hu, Øksendal & Zhang 2008](https://doi.org/10.1007/978-1-84628-797-8), *Stochastic Calculus for Fractional Brownian Motion and Applications*; [Coutin & Qian 2002](https://doi.org/10.1007/s004400100158), *Stochastic analysis, rough path analysis and fractional Brownian motions*; [Friz & Riedel 2013](https://doi.org/10.1214/12-aihp507), *Convergence rates for the full Gaussian rough paths*; [Hu & Nualart 2008](https://doi.org/10.1090/s0002-9947-08-04631-x), *Rough path analysis via fractional calculus*


### Measurable Modifications, Dyadic Rough-Path Chaining, and Existence of Gaussian Lifts

`PaperLib.Probability.RoughPath.GaussianModification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/GaussianModification.lean) · 4 public theorems · 1 definitions · 1,489 lines

Constructs canonical measurable continuous modifications of unanchored off-diagonal areas and establishes the Coutin–Qian / Friz–Victoir existence theorem for geometric rough path lifts of centered $d$-dimensional Gaussian rough processes in the Hurst regime $1 / 3 < H \le 1 / 2$ under standard Lean axioms:

1. **Measurable continuous modification and rough-path chaining** (`RoughPath.exists_measurable_continuous_modification_nnreal`, `RoughPath.isPRoughPathOn_of_holder`, `RoughPath.chaos_and_moments_of_tendsto_dyadic_L2`).
2. **Existence of Gaussian geometric rough path lifts** (`RoughPath.exists_isGaussianRoughPathLift`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_measurable_continuous_modification_nnreal`, `chaos_and_moments_of_tendsto_dyadic_L2`, `isPRoughPathOn_of_holder`, `exists_isGaussianRoughPathLift`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Kolmogorov continuity modifications and dyadic Gaussian rough path convergence. (4 declarations; Coutin & Qian 2002; Friz & Riedel 2013)

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Coutin & Qian 2002](https://doi.org/10.1007/s004400100158), *Stochastic analysis, rough path analysis and fractional Brownian motions*; [Friz & Riedel 2013](https://doi.org/10.1214/12-aihp507), *Convergence rates for the full Gaussian rough paths*


### Linear Rough Differential Equations and Unconditional Global Existence

`PaperLib.Probability.RoughPath.LinearRDEExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/LinearRDEExistence.lean) · 35 public theorems · 6 definitions · 614 lines

Solution predicate `RoughPath.IsLinearRDESolution` for Banach-space linear rough differential equations $\mathrm{d}Y = L(Y)\,\mathrm{d}\mathbf{X}$ ($\alpha > 1/3$), Chasles increment identities, linearity and subinterval gluing of solutions, the zero-basepoint rough-integral contraction bound, short-interval Banach contraction, and unconditional global existence on any compact interval $[a, b]$.

**Main declarations**

- `RoughPath.IsLinearRDESolution`: solution predicate $\mathrm{d}Y = L(Y)\,\mathrm{d}\mathbf{X}$ with initial value $y_0$.
- `RoughPath.isLinearRDESolution_iff_fixedPt`, `RoughPath.IsLinearRDESolution.add`, `RoughPath.IsLinearRDESolution.smul`, `RoughPath.IsLinearRDESolution.restrict`, `RoughPath.IsLinearRDESolution.glue`: fixed-point formulation, $\mathbb{R}$-linearity, subinterval restriction, and binary gluing.
- `RoughPath.shortRoughIntegralConst`, `RoughPath.norm_roughIntegralControlled_le_of_basepoint_zero`: zero-basepoint rough-integral contraction estimate.
- `RoughPath.roughTaylorControlledPath`, `RoughPath.picardFiber`, `RoughPath.linearRDEPicard`, `RoughPath.exists_isLinearRDESolution_of_short`, `RoughPath.exists_isLinearRDESolution`: short-interval Picard contraction and unconditional global existence.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Banach fixed-point existence of global linear rough differential equations. (35 declarations; Gubinelli 2004; Bailleul 2015)

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Bailleul 2015](https://doi.org/10.4171/rmi/858), *Flows driven by rough paths*


### Smooth Driver Equivalence for Linear Rough Differential Equations

`PaperLib.Probability.RoughPath.LinearRDESmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/LinearRDESmooth.lean) · 8 public theorems · 1 definitions · 463 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module defines the canonical step-two rough path lift `PaperLib.RoughPath.smoothRoughPathLift` of a $C^1$ path, proves the Bochner integral representation of Gubinelli's rough integral for $C^1$ drivers, and establishes full equivalence between linear rough differential equation solutions `RoughPath.linearRDESolution` and classical $C^1$ ordinary differential equations $y'(t) = L(y(t))(x'(t))$ on $[a, b]$ ($1/3 < \alpha \le 1$).

**Main definitions**

- Inside `namespace PaperLib.RoughPath`:
- `smoothRoughPathLift`: canonical step-two $\alpha$-Hölder rough-path lift of a $C^1$ path $x : \mathbb{R} \to V$ on $[a, b]$.

**Main results**

- Inside `namespace PaperLib.RoughPath`:
- `roughIntegral_eq_intervalIntegral_of_contDiff`: identification of `RoughPath.roughIntegral` with the Bochner interval integral against $x'$.
- `isLinearRDESolution_of_contDiff_ode`, `linearRDESolution_path_eq_of_contDiff_ode`, `linearRDESolution_path_eq_add_intervalIntegral`, `exists_contDiff_ode_extension_linearRDESolution`: full equivalence between `RoughPath.IsLinearRDESolution` / `RoughPath.linearRDESolution` and classical $C^1$ ODEs.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for linear rough differential equations driven by smooth and bounded-variation paths. (8 declarations; Davie 2008; Bailleul 2015)

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Davie 2008](https://doi.org/10.1093/amrx/abm009), *Differential Equations Driven by Rough Paths: An Approach via Discrete Approximation*; [Bailleul 2015](https://doi.org/10.4171/rmi/858), *Flows driven by rough paths*


### Global Uniqueness and Itô–Lyons Stability for Linear Rough Differential Equations

`PaperLib.Probability.RoughPath.LinearRDEStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/LinearRDEStability.lean) · 10 public theorems · 2 definitions · 1,084 lines

Local Lipschitz stability in bounded rough-path balls (linear Itô–Lyons continuity), global uniqueness, canonical solution map `RoughPath.linearRDESolution`, uniform and pointwise trajectory convergence along filters, and geometric convergence-rate inheritance for Banach-space linear rough differential equations $\mathrm{d}Y = L(Y)\,\mathrm{d}\mathbf{X}$ ($\alpha > 1/3$).

**Main declarations**

- `RoughPath.exists_lipschitz_isLinearRDESolution_on_ball`: fixed-driver $\mathscr{D}_X^{2\alpha}$ Lipschitz bound and two-driver uniform trajectory Lipschitz stability.
- `RoughPath.IsLinearRDESolution.unique`, `RoughPath.existsUnique_isLinearRDESolution`, `RoughPath.linearRDESolution`, `RoughPath.linearRDESolution_spec`, `RoughPath.eq_linearRDESolution_of_isLinearRDESolution`: global uniqueness and canonical solution.
- `RoughPath.tendstoUniformly_linearRDESolution_path_of_tendsto`, `RoughPath.tendsto_linearRDESolution_path_of_tendsto`, `RoughPath.exists_norm_linearRDESolution_path_sub_le_geom`: filter convergence and geometric rate inheritance.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for local Lipschitz stability of linear RDE solution maps. (10 declarations; Gubinelli 2004; Bailleul 2015)

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Bailleul 2015](https://doi.org/10.4171/rmi/858), *Flows driven by rough paths*


### Continuity and Group-Likeness of Lyons's Signature Extension

`PaperLib.Probability.RoughPath.LyonsContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/LyonsContinuity.lean) · 4 public theorems · 0 definitions · 844 lines

In Lean with standard axioms, local uniform continuity of the full signature extension `roughSignature` with respect to both the inhomogeneous $p$-variation metric on `GeometricPRoughPath` and time on $[a, b]$, together with group-likeness in $G(\mathbb{R}^d)$ (`IsGroupLike (roughSignature X s t)`).

**Main declarations**

- `ProbabilityTheory.roughSignature_tendstoUniformly_level`: uniform convergence at every level $k \le M$ on $[a, b]^2$ as $\mathbf{X} \to \mathbf{X}_0$ in `GeometricPRoughPath`.
- `ProbabilityTheory.continuous_roughSignature_level`, `ProbabilityTheory.continuous_roughSignature_time`: continuity of $\mathbf{X} \mapsto S(\mathbf{X})_{s, t}^{(k)}$ and $t \mapsto S(\mathbf{X})_{s, t}^{(k)}$.
- `ProbabilityTheory.isGroupLike_roughSignature`: group-likeness $S(\mathbf{X})_{s, t} \in G(\mathbb{R}^d)$ for every geometric $p$-rough path $\mathbf{X}$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for continuity of Lyons' extension map in p-variation rough path distance. (4 declarations; Lyons 1998; Gubinelli 2004)

**Sources**: [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Difference Controls and Local Uniform Bounds for Rough-Path Stability

`PaperLib.Probability.RoughPath.LyonsDiffControl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/LyonsDiffControl.lean) · 6 public theorems · 1 definitions · 309 lines

In Lean with standard axioms, the levelwise rough-path difference control `roughDiffControl`, its control properties on $[a, b]$, domination by the inhomogeneous $p$-variation metric, and the uniform ball bound `roughSignature_ball_bound` on `roughSignatureLevelLeAux` over unit metric balls around a geometric $p$-rough path.

**Main declarations**

- `ProbabilityTheory.roughDiffControl`, `ProbabilityTheory.isControlOn_roughDiffControl`, `ProbabilityTheory.norm_sub_pRoughPath_le_roughDiffControl`, `ProbabilityTheory.roughDiffControl_le_of_dist`: levelwise difference $p$-variation control on $[a, b]$ and its metric bound.
- `ProbabilityTheory.roughControl_le_ball`, `ProbabilityTheory.roughSignature_ball_bound`: uniform control and signature bounds on unit balls around a geometric $p$-rough path $\mathbf{X}_0$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for superadditive p-variation difference controls between p-rough paths. (6 declarations; Lyons 1998; Lyons 1994)

**Sources**: [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Lyons 1994](https://doi.org/10.4310/mrl.1994.v1.n4.a5), *Differential equations driven by rough signals (I): an extension of an inequality of L. C. Young*


### Lyons's Extension Theorem

`PaperLib.Probability.RoughPath.LyonsExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/LyonsExtension.lean) · 9 public theorems · 1 definitions · 738 lines

In Lean with standard axioms, the full signature extension of Lyons's rough-path theory (Lyons 1998; Lyons–Caruana–Lévy 2007, Theorem 3.7): construction of `roughSignature`, its truncation projection, Chen multiplicativity on $[a, b]^3$, finite $(p/k)$-variation at all levels $k \ge 1$, uniqueness of finite-$p$-variation Chen extensions, and exact agreement with `smoothFullSignature` on $C^1$ paths.

**Main declarations**

- `ProbabilityTheory.roughSignature`, `ProbabilityTheory.roughSignature_apply`: unique full formal tensor series signature $S(\mathbf{X})_{s, t} \in T((\mathbb{R}^d))$ for every geometric $p$-rough path $\mathbf{X} \in \mathscr{C}^p_g([a, b], \mathbb{R}^d)$ ($p \ge 1$).
- `ProbabilityTheory.roughSignatureLevelLeAux_properties`: inductive Chen multiplicativity and control dominance for `roughSignatureLevelLeAux`.
- `ProbabilityTheory.fullTensorTrunc_roughSignature`, `ProbabilityTheory.roughSignature_chen`, `ProbabilityTheory.roughSignature_zero_level`, `ProbabilityTheory.roughSignature_diag`, `ProbabilityTheory.roughSignature_hasFinitePVar`, `ProbabilityTheory.roughSignature_unique`, `ProbabilityTheory.roughSignature_smooth`: truncation projection, Chen multiplicativity, finite $(p/k)$-variation at all levels $k \ge 1$, uniqueness, and agreement with `smoothFullSignature`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Lyons' extension theorem lifting p-rough paths uniquely to full signatures. (9 declarations; Lyons 1998; Gubinelli 2004)

**Sources**: [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Levelwise Rough-Path Controls and Inductive Sewing Core for Lyons's Extension

`PaperLib.Probability.RoughPath.LyonsSewingCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/LyonsSewingCore.lean) · 12 public theorems · 4 definitions · 635 lines

In Lean with standard axioms, the levelwise $p$-variation control `roughControl` on $[a, b]$ (and its joint continuity on geometric $p$-rough paths via uniform $p$-variation approximation), together with the inductive sewing construction `roughSignatureLevelLeAux` and its Chen multiplicativity and control-dominance properties.

**Main declarations**

- `ProbabilityTheory.roughControl`, `ProbabilityTheory.isControlOn_roughControl`, `ProbabilityTheory.continuousOn_roughControl_geometric`, `ProbabilityTheory.norm_pRoughPath_le_roughControl`: levelwise $p$-variation control on $[a, b]$ for $p$-rough paths and joint continuity on $[a, b] \times [a, b]$ for geometric $p$-rough paths.
- `ProbabilityTheory.lyonsNextGerm`, `ProbabilityTheory.roughSignatureLevelLeAux`, `ProbabilityTheory.roughSignatureLevelLeAux_base`, `ProbabilityTheory.roughSignatureLevelLeAux_succ`, `ProbabilityTheory.roughSignatureLevelLeAux_cohere`, `ProbabilityTheory.roughSignatureLevelLeAux_zero`, `ProbabilityTheory.lyons_germCoboundary_eq`, `ProbabilityTheory.chen_all_of_ordered`: inductive Gubinelli-sewing construction of full formal tensor signatures above $\lfloor p \rfloor$, coboundary identity, and ordered-to-full Chen lifting.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for inductive Gubinelli sewing core for Lyons' multiplicative functional extension. (12 declarations; Lyons 1998; Gubinelli 2004)

**Sources**: [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Two-Parameter $p$-Variation and Bilinear Product Rules

`PaperLib.Probability.RoughPath.PVariation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/PVariation/Basic.lean) · 50 public theorems · 3 definitions · 727 lines

Flags: 1 formalization caveat

This module develops two-parameter $p$-variation for maps $R : \mathbb{R} \times \mathbb{R} \to E$ over compact intervals $[a, b]$—including extended variation `twoParamEPVar`, finiteness `HasFiniteTwoParamPVar`, the real seminorm `twoParamPVar`, exact identification with `pVariationSeminorm` on chordal increments, Minkowski subadditivity, exponent monotonicity, oscillation interpolation, and pointwise dominance—together with a bilinear product rule for $1$-parameter $p$-variation ($1 \le p$).

**Main declarations**

- `RoughPath.twoParamEPVar`, `RoughPath.HasFiniteTwoParamPVar`, `RoughPath.twoParamPVar`: extended and real two-parameter $p$-variation on $[a, b]$ with full structural, algebraic, monotonicity, and oscillation-interpolation API (`RoughPath.twoParamPVar_chordalIncrement`, `RoughPath.twoParamPVar_le_of_norm_le`, `RoughPath.twoParamPVar_le_of_le`).
- `RoughPath.hasFinitePVariationOn_bilinear`, `RoughPath.pVariationSeminorm_bilinear_le`: product rule for $1$-parameter $p$-variation ($1 \le p$) under continuous bilinear pairings.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for two-parameter p-variation seminorms and basic variation inequalities. (50 declarations; Young 1936; Lyons 1994)

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Young 1936](https://doi.org/10.1007/bf02401743), *An inequality of the Hölder type, connected with Stieltjes integration*; [Lyons 1994](https://doi.org/10.4310/mrl.1994.v1.n4.a5), *Differential equations driven by rough signals (I): an extension of an inequality of L. C. Young*


### Superadditive Controls and $p$-Variation Characterization

`PaperLib.Probability.RoughPath.PVariation.Control` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/PVariation/Control.lean) · 20 public theorems · 2 definitions · 898 lines

Flags: 2 formalization caveats

This module builds superadditive controls (`RoughPath.IsControlOn`) from $1$-parameter and two-parameter $p$-variation, establishes geometric interpolation closure of controls (`RoughPath.IsControlOn.rpow_mul_rpow`), proves joint continuity of the $p$-variation controls for continuous paths and two-parameter germs (`RoughPath.continuousOn_twoParamPVarControl`, `RoughPath.continuousOn_pVariationControl`), and proves the control characterization of finite $p$-variation (`RoughPath.hasFinitePVariationOn_iff_exists_control`).

**Main declarations**

- `RoughPath.IsControlOn.rpow_mul_rpow`: geometric interpolation $\omega_1^\theta \omega_2^{1-\theta}$ of controls for $\theta \in (0, 1)$.
- `RoughPath.twoParamPVarControl`, `RoughPath.pVariationControl`: superadditive controls on $[a, b]$ induced by `twoParamPVar p R s t ^ p` and `pVariationSeminorm p X (Set.Icc s t) ^ p`.
- `RoughPath.continuousOn_twoParamPVarControl`, `RoughPath.continuousOn_pVariationControl`: joint continuity of `twoParamPVarControl` and `pVariationControl` on $[a, b] \times [a, b]$.
- `RoughPath.hasFinitePVariationOn_iff_exists_control`, `RoughPath.pVariationSeminorm_le_of_control`, `RoughPath.twoParamPVar_le_of_control`: control characterization of finite $p$-variation and quantitative control dominance bounds.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for superadditive control functions induced by p-variation seminorms. (20 declarations; Young 1936; Lyons 1994)

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Young 1936](https://doi.org/10.1007/bf02401743), *An inequality of the Hölder type, connected with Stieltjes integration*; [Lyons 1994](https://doi.org/10.4310/mrl.1994.v1.n4.a5), *Differential equations driven by rough signals (I): an extension of an inequality of L. C. Young*


### Step-Two $p$-Variation Rough Paths and $(p, q)$-Controlled Paths

`PaperLib.Probability.RoughPath.PVariation.Controlled` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/PVariation/Controlled.lean) · 28 public theorems · 10 definitions · 504 lines

This module defines step-two continuous $p$-variation rough paths (`RoughPath.IsPRoughPathOn`, `RoughPath.PRoughPathOn`) over general normed spaces equipped with a continuous bilinear map $B : V \toL[\mathbb{R}] V \toL[\mathbb{R}] W$, their canonical superadditive control `RoughPath.roughPathControl`, and $(p, q)$-controlled rough paths (`RoughPath.IsPQControlledPathOn`, `RoughPath.PQControlledPath`) with their seminorm `RoughPath.pqControlledSeminorm`, basepoint norm `RoughPath.pqControlledNorm`, regularity bounds, linear closure properties, and canonical Euclidean outer product and contraction maps.

**Main declarations**

- `RoughPath.roughPathControl`, `RoughPath.roughPathControl_def`, `RoughPath.roughPathControl_apply`: combined control $\|X\|_{p\text{-var};[s, t]}^p + \|\mathbb{X}\|_{(p/2)\text{-var};[s, t]}^{p/2}$.
- `RoughPath.IsPRoughPathOn`, `RoughPath.isPRoughPathOn_def`, `RoughPath.isPRoughPathOn_iff`, `RoughPath.PRoughPathOn`: step-two continuous $p$-variation rough paths ($2 \le p < 3$) with Chen multiplicativity and continuous superadditive `roughPathControl`.
- `RoughPath.IsPQControlledPathOn`, `RoughPath.isPQControlledPathOn_def`, `RoughPath.isPQControlledPathOn_iff`, `RoughPath.PQControlledPath`: $(p, q)$-controlled rough paths over $X$ on $[a, b]$.
- `RoughPath.pqControlledSeminorm`, `RoughPath.pqControlledNorm`: homogeneous seminorm $\|Y'\|_{p\text{-var};[a, b]} + \|R^Y\|_{q\text{-var};[a, b]}$ and pinned norm $\|Y(a)\| + \|Y'(a)\| + \|(Y, Y')\|_{X; p, q; [a, b]}$.
- `RoughPath.continuousOn_controlledRemainder`, `RoughPath.norm_apply_le_of_hasFinitePVariationOn`, `RoughPath.pVariationSeminorm_le_of_isPQControlledPathOn`, `RoughPath.IsPQControlledPathOn.add`, `RoughPath.IsPQControlledPathOn.sub`, `RoughPath.IsPQControlledPathOn.const_smul`: continuity, uniform and $p$-variation bounds, and vector-space closure of $(p, q)$-controlled paths.
- `RoughPath.euclideanOuterProd`, `RoughPath.euclideanContraction`, `RoughPath.euclideanContraction_euclideanOuterProd`: canonical outer product and contraction on `EuclideanSpace ℝ (Fin d)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for p-variation rough paths and controlled paths relative to control functions. (28 declarations; Gubinelli 2004; Feyel & de La Pradelle 2006)

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Feyel & de La Pradelle 2006](https://doi.org/10.1214/ejp.v11-356), *Curvilinear Integrals Along Enriched Paths*


### Polygonal Approximation in $p$-Variation and Variation Interpolation

`PaperLib.Probability.RoughPath.PVariation.Polygonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/PVariation/Polygonal.lean) · 2 public theorems · 0 definitions · 712 lines

This module establishes $p$-variation interpolation between exponents $1$, $p / 2$, and $p$ for $p \ge 2$ (`RoughPath.pVariationSeminorm_half_le`) and proves the quantitative polygonal approximation theorem on subintervals $[s, t] \subseteq [0, T]$ (`RoughPath.exists_polygonalApprox`), constructing a continuous piecewise affine path with $N$ pieces on $[s, t]$ that satisfies uniform, $1$-variation, $p$-variation, and $(p / 2)$-variation bounds.

**Main declarations**

- `RoughPath.pVariationSeminorm_half_le`: variation interpolation $\|Z\|_{(p/2)\text{-var};[s, t]} \le \|Z\|_{1\text{-var};[s, t]}^{1/(p-1)} \|Z\|_{p\text{-var};[s, t]}^{(p-2)/(p-1)}$ for $p \ge 2$.
- `RoughPath.exists_polygonalApprox`: quantitative polygonal approximation on $[s, t] \subseteq [0, T]$ with $N \ge 1$ pieces satisfying uniform, $1$-variation, $p$-variation, and $(p / 2)$-variation estimates.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for piecewise-linear polygonal rough path approximations in p-variation. (2 declarations; Lyons 1998; Hambly & Lyons 2010)

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Hambly & Lyons 2010](https://doi.org/10.4007/annals.2010.171.109), *Uniqueness for the signature of a path of bounded variation and the reduced path group*


### $p$-Variation Rough Integration

`PaperLib.Probability.RoughPath.PVariation.RoughIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/PVariation/RoughIntegral.lean) · 29 public theorems · 5 definitions · 942 lines

Flags: 1 formalization caveat

This module establishes the $p$-variation rough integration theorem for $(p, q)$-controlled integrands against step-two continuous $p$-variation rough paths ($2 \le p < 3$, $q \ge p / 2$, $1 / p + 1 / q > 1$) via Gubinelli sewing (`RoughPath.sewingMap`), together with positive and negative witnesses.

**Main declarations**

- `RoughPath.pRoughGerm`, `RoughPath.pRoughIntegral`, `RoughPath.pRoughIntegralPath`, `RoughPath.pRoughSewingConst`, `RoughPath.pRoughIntegralLipConst`: enhanced rough germ, $p$-variation rough integral, basepoint-anchored rough integral trajectory, and explicit sewing and Lipschitz constants.
- `RoughPath.germCoboundary_pRoughGerm`: exact coboundary cancellation under Chen multiplicativity and contraction compatibility $\Lambda(\Phi)(B(u, v)) = \Phi(u)(v)$.
- `RoughPath.tendsto_partitionGermSum_pRoughIntegral`, `RoughPath.isChaslesAdditiveOn_pRoughIntegral`, `RoughPath.pRoughIntegral_add`, `RoughPath.pRoughIntegral_sub`, `RoughPath.pRoughIntegral_smul`: vanishing-mesh convergence, Chasles additivity, and linearity.
- `RoughPath.norm_pRoughIntegral_sub_germ_le`: quantitative local remainder bound.
- `RoughPath.isPQControlledPathOn_pRoughIntegralPath`, `RoughPath.pqControlledSeminorm_pRoughIntegralPath_le`, `RoughPath.pqControlledNorm_pRoughIntegralPath_le`, `RoughPath.pqControlledNorm_pRoughIntegralPath_sub_le`: $(p, q)$-controlled closure, seminorm estimate, and Lipschitz continuity in `pqControlledNorm`.
- `RoughPath.exists_isPRoughPathOn_ne_zero`, `RoughPath.exists_not_isPRoughPathOn`, `RoughPath.exists_isPQControlledPathOn_ne_zero`, `RoughPath.exists_not_isPQControlledPathOn`, `RoughPath.exists_critical_exponent_not_tendsto`: positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for rough integration of controlled paths in p-variation. (29 declarations; Gubinelli 2004; Feyel & de La Pradelle 2006)

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Feyel & de La Pradelle 2006](https://doi.org/10.1214/ejp.v11-356), *Curvilinear Integrals Along Enriched Paths*


### $p$-Variation Young Integration and Finite-Horizon Stieltjes Bridge

`PaperLib.Probability.RoughPath.PVariation.Young` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/PVariation/Young.lean) · 18 public theorems · 1 definitions · 420 lines

This module develops Young integration in the $p$-variation regime $1 / p + 1 / q > 1$ using `RoughPath.sewingMap` and `RoughPath.youngIntegral`, and bridges the $p$-variation Young integral to TauCeti's finite-horizon Riemann–Stieltjes vector-measure integral when the integrator has bounded variation.

**Main declarations**

- `RoughPath.youngVarControl`: continuous superadditive control $\omega_Y^{(1/q)/\theta} \omega_X^{(1/p)/\theta}$ ($\theta = 1 / p + 1 / q$) on $[a, b]$.
- `RoughPath.isChaslesAdditiveOn_youngIntegral_of_pVar`, `RoughPath.tendsto_partitionGermSum_youngIntegral_of_pVar`: Chasles additivity and vanishing-mesh convergence of Riemann sums for `RoughPath.youngIntegral`.
- `RoughPath.norm_youngIntegral_sub_youngGerm_le_of_pVar`, `RoughPath.norm_youngIntegral_le_of_pVar`, `RoughPath.norm_youngIntegral_le_of_zero_left_of_pVar`, `RoughPath.hasFinitePVariationOn_youngIntegral`: local remainder bound, total increment bound, vanishing-left-endpoint bound, and $p$-variation regularity of the indefinite Young integral.
- `RoughPath.youngIntegral_eq_stieltjes_of_boundedVariationOn`: identification of `RoughPath.youngIntegral Y X (s, t)` with the finite-horizon Stieltjes integral `∫ᵛ r in Ioc s t, Y r ∂[ContinuousLinearMap.id ℝ (V →L[ℝ] F); hBV.vectorMeasureIcc hab]` whenever $X$ is continuous of bounded variation on $[a, b]$ and $Y$ is continuous on $[s, t]$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Young integration and Loeve-Young inequalities in complementary p-q variation. (18 declarations; Young 1936; Lyons 1994)

**Sources**: [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Young 1936](https://doi.org/10.1007/bf02401743), *An inequality of the Hölder type, connected with Stieltjes integration*; [Lyons 1994](https://doi.org/10.4310/mrl.1994.v1.n4.a5), *Differential equations driven by rough signals (I): an extension of an inequality of L. C. Young*


### Matrix Step-Two Operators and Homogeneous $p$-Variation Rough Path Distance

`PaperLib.Probability.RoughPath.RoughDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/RoughDistance.lean) · 30 public theorems · 4 definitions · 675 lines

This module develops continuous linear matrix operators for step-two rough paths on $\mathbb{R}^d$ under the Frobenius matrix norm, together with the homogeneous $p$-variation rough path distance `RoughPath.pRoughDist`, its pseudometric properties, quantitative local Lipschitz stability and filter continuity for anchored trace rough integrals and Lebesgue quadratic integrals, and exact closed-form evaluations separating step-two Lévy areas and canonical linear rough paths under standard Lean axioms.

**Main declarations**

- `RoughPath.matrixOuterProdCLM`, `RoughPath.matrixTransposeCLM`, `RoughPath.matrixContractionCLM`, `RoughPath.matrixContractionCLM_matrixOuterProdCLM`: continuous bilinear outer product, Frobenius-isometric transposition, and dual matrix contraction on `Fin d → ℝ` and `Matrix (Fin d) (Fin d) ℝ`.
- `RoughPath.pRoughDist`, `RoughPath.pRoughDist_nonneg`, `RoughPath.pRoughDist_self`, `RoughPath.pRoughDist_comm`, `RoughPath.pRoughDist_triangle`: homogeneous $p$-variation rough path distance on $[a, b]$ and its pseudometric laws for $2 \le p$.
- `RoughPath.norm_sub_sub_le_pRoughDist`, `RoughPath.norm_fst_sub_le_add_pRoughDist`, `RoughPath.norm_snd_sub_le_pRoughDist`, `RoughPath.norm_anchoredTraceIntegral_sub_le`, `RoughPath.tendsto_anchoredTraceIntegral_of_pRoughDist`, `RoughPath.norm_integral_bilinear_self_sub_le`, `RoughPath.tendsto_integral_bilinear_self_of_pRoughDist`: pointwise trajectory/area dominance and quantitative local Lipschitz stability of anchored trace and Lebesgue quadratic integrals.
- `RoughPath.pVariationSeminorm_smul_id`, `RoughPath.twoParamPVar_quadratic_smul`, `RoughPath.pRoughDist_same_fst_add_linear_area`, `RoughPath.pRoughDist_same_fst_pos_of_ne_zero`, `RoughPath.pRoughDist_linear_lift_zero`: exact closed-form evaluations on linear paths and strict separation of step-two paths sharing an identical first-level trajectory.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Holder and p-variation rough path metrics and translation stability. (30 declarations; Lyons 1998; Gubinelli 2004)

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Enhanced Rough Germs, Gubinelli's Rough Integration Theorem, and Rough Integration by Parts

`PaperLib.Probability.RoughPath.RoughIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/RoughIntegral.lean) · 49 public theorems · 10 definitions · 884 lines

Gubinelli's rough path integral for controlled rough paths against step-two inhomogeneous $\alpha$-Hölder rough paths on $[a, b]$ ($a \le b$): exact coboundary cancellation, $3\alpha$ rough sewing ($\alpha > 1/3$), continuous $\mathbb{R}$-linear closure of $\mathscr{D}_X^{2\alpha}$, and scalar rough integration of anchored traces with geometric integration by parts and Itô correction.

**Main declarations**

- `RoughPath.coe_projIcc_eq_min_max`, `RoughPath.roughGerm`, `RoughPath.roughIntegral`, `RoughPath.roughIntegralPath`: metric projection, enhanced rough germ, and rough integral.
- `RoughPath.germCoboundary_roughGerm_coe`, `RoughPath.roughCoboundaryConst`, `RoughPath.norm_germCoboundary_roughGerm_le`, `RoughPath.norm_roughGerm_add_swap_le`: exact unordered coboundary formula, coboundary constant, and $(t - s)^{3\alpha}$ bounds.
- `RoughPath.roughIntegral_add_chasles`, `RoughPath.norm_roughIntegral_sub_le_of_le`, `RoughPath.norm_roughIntegral_sub_le`, `RoughPath.isControlledPath_roughIntegralPath`, `RoughPath.roughIntegralControlled`, `RoughPath.roughIntegralCLM`: Chasles additivity, linearity, ordered and two-sided $3\alpha$ bounds, controlled closure, and continuous linear integration.
- `RoughPath.scalarRoughContraction`, `RoughPath.anchoredTraceControlledPath`, `RoughPath.roughIntegral_anchoredTraceControlledPath`, `RoughPath.roughIntegral_anchoredTraceControlledPath_of_isGeometricStepTwo`, `RoughPath.roughIntegral_anchoredTraceControlledPath_of_ito`: scalar contraction, anchored trace controlled path, exact integral ($\alpha \ge 0$), geometric IBP, and Itô correction.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Holder rough integration of controlled paths and operator norm bounds. (49 declarations; Gubinelli 2004; Feyel & de La Pradelle 2006)

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Feyel & de La Pradelle 2006](https://doi.org/10.1214/ejp.v11-356), *Curvilinear Integrals Along Enriched Paths*


### Iterated Young Signatures, Chen's Identity, and Ree's Shuffle Algebra

`PaperLib.Probability.RoughPath.RoughPaths.SewingLemmaChenSignature.ChenSignatureShuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/RoughPaths/SewingLemmaChenSignature/ChenSignatureShuffle.lean) · 30 public theorems · 7 definitions · 661 lines

Develops iterated Young signatures, Chen's multiplicative identity, Ree's shuffle relations, and the step-two rough path tensor bridge built on `RoughPath.youngIntegral`, `TruncatedTensor`, `TruncatedTensor.HasShuffleRelations`, and `RoughPath.chenMul`.

**Main definitions**

- `PaperLib.ProbabilityTheory.RoughPathSewing.youngIteratedWord`, `PaperLib.ProbabilityTheory.RoughPathSewing.youngIteratedSig`: recursive iterated Young integrals along `x : ℝ → ι → ℝ` and their depth-`N` truncated tensor signatures.
- `PaperLib.ProbabilityTheory.RoughPathSewing.outerProd`, `PaperLib.ProbabilityTheory.RoughPathSewing.transposeLin`, `PaperLib.ProbabilityTheory.RoughPathSewing.toTruncatedTensorTwo`: bilinear outer product, linear matrix transpose, and canonical embedding of step-two pairs into `TruncatedTensor R ι 2`.
- `PaperLib.ProbabilityTheory.RoughPathSewing.levyAreaPathWitness`: explicit `(1 / 2)`-Hölder weakly geometric 2-rough path on `ℝ²` with nontrivial Lévy area.

**Main results**

- `PaperLib.ProbabilityTheory.RoughPathSewing.holderOnWith_youngIteratedWord`, `PaperLib.ProbabilityTheory.RoughPathSewing.youngIteratedSig_chenMul`, `PaperLib.ProbabilityTheory.RoughPathSewing.youngIteratedSig_hasShuffleRelations`: Hölder regularity of iterated Young coordinates, Chen's multiplicative identity, and Ree's shuffle relations for `α > 1 / 2` Hölder paths.
- `PaperLib.ProbabilityTheory.RoughPathSewing.toTruncatedTensorTwo_chenMul`, `PaperLib.ProbabilityTheory.RoughPathSewing.isGeometricStepTwo_iff_hasShuffleRelations`, `PaperLib.ProbabilityTheory.RoughPathSewing.chenIdentity_iteratedSignature_shuffleHom`: step-two Chen and shuffle homomorphism bridge.

**Sources**: [Chen 1957](https://doi.org/10.2307/1969671), *Integration of Paths, Geometric Invariants and a Generalized Baker-Hausdorff Formula*; [Ree 1958](https://doi.org/10.2307/1970243), *Lie Elements and an Algebra Associated With Shuffles*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*


### Quantitative Dyadic Gubinelli Sewing and L. C. Young Integration

`PaperLib.Probability.RoughPath.RoughPaths.SewingLemmaChenSignature.GubinelliYoungSewing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/RoughPaths/SewingLemmaChenSignature/GubinelliYoungSewing.lean) · 21 public theorems · 0 definitions · 617 lines

Develops quantitative dyadic Gubinelli sewing and L. C. Young integration in `namespace PaperLib.ProbabilityTheory.RoughPathSewing` using standard Lean axioms on top of `RoughPath.sewingMap` and `RoughPath.youngIntegral`.

**Main definitions**

- This module introduces no new data definitions; it states quantitative bounds, uniqueness theorems, and integration laws for `RoughPath.sewingMap`, `RoughPath.youngIntegral`, `RoughPath.germCoboundary`, `RoughPath.IsOrderedAdditiveOn`, `RoughPath.IsChaslesAdditiveOn`, and `HolderOnWith`.

**Main results**

- `PaperLib.ProbabilityTheory.RoughPathSewing.sewingMap_unique_of_isOrderedAdditiveOn`, `PaperLib.ProbabilityTheory.RoughPathSewing.sewingMap_unique_of_isChaslesAdditiveOn`, `PaperLib.ProbabilityTheory.RoughPathSewing.gubinelliSewingLemma_holderGtOne_uniqueAdd`: ordered- and Chasles-additive uniqueness and the quantitative dyadic Gubinelli sewing lemma (together with internal quadratic and critical `μ = 1` divergence witnesses).
- `PaperLib.ProbabilityTheory.RoughPathSewing.youngIntegral_unique_of_isChaslesAdditiveOn`: Young–Love Chasles-additive uniqueness characterization for `RoughPath.youngIntegral`.
- `PaperLib.ProbabilityTheory.RoughPathSewing.holderOnWith_youngIntegral`, `PaperLib.ProbabilityTheory.RoughPathSewing.youngIntegral_mul_ibp`, `PaperLib.ProbabilityTheory.RoughPathSewing.youngIntegral_comp_youngIntegral`: Hölder regularity of the indefinite Young integral, Young integration by parts, and the Young substitution law.

**Sources**: [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Young 1936](https://doi.org/10.1007/bf02401743), *An inequality of the Hölder type, connected with Stieltjes integration*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*


### Level-Two Rough Paths, Chen's Relation, Weakly Geometric Paths, and Rough Integration

`PaperLib.Probability.RoughPath.RoughPaths.SewingYoung.ChenRoughPaths` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/RoughPaths/SewingYoung/ChenRoughPaths.lean) · 42 public theorems · 10 definitions · 769 lines

Foundational formalization in `PaperLib.ProbabilityTheory.RoughPathSewing` of level-two rough paths, Chen's multiplicativity identity, weakly geometric (shuffle-symmetric) rough paths, the canonical Young/smooth lift of $\alpha$-Hölder paths ($\alpha > 1/2$), and Lyons' rough integration theorem for controlled rough paths ($\alpha > 1/3$).

**Main declarations**

- `LevelTwoRoughPath`, `LevelTwoRoughPath.levelOne`, `LevelTwoRoughPath.levelTwo`, `chenRelation_additivity`: canonical wrapper around `RoughPath.HolderRoughPath` with full level-1 Chasles additivity, level-2 Chen relation, reversal identities, Hölder bounds, and $p$-variation embedding of the underlying path.
- `symPart`, `IsWeaklyGeometricRoughPath`, `IsWeaklyGeometricRoughPath.symPart_eq`, `IsWeaklyGeometricRoughPath.apply_swap_eq`: unnormalized symmetric sum `x + σ x`, shuffle relation, and bridge to `RoughPath.GeometricHolderRoughPath`.
- `youngIteratedIntegral`, `youngLiftRoughPath`, `isWeaklyGeometricRoughPath_youngLiftRoughPath`, `contDiffOneYoungLiftRoughPath`: canonical weakly geometric rough path lift of $\alpha$-Hölder ($\alpha > 1/2$) and $C^1$ paths using `youngIntegral` and `youngIntegral_integrationByParts`.
- `lyons_roughIntegral_controlledPath`, `lyons_roughIntegral_unique`: existence, Chasles additivity, $3\alpha$ Lyons remainder bound, controlled-path closure, and sewing uniqueness for the rough integral of `RoughPath.ControlledPath`.

**Sources**: [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*


### Simplex Controls, $p$-Variation & Hölder Seminorms, Gubinelli Sewing, and Young Integration

`PaperLib.Probability.RoughPath.RoughPaths.SewingYoung.GubinelliSewing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/RoughPaths/SewingYoung/GubinelliSewing.lean) · 57 public theorems · 6 definitions · 1,491 lines

Flags: 2 formalization caveats

Foundational analytic framework for Young $p$-variation integration and Gubinelli's sewing lemma in `PaperLib.ProbabilityTheory.RoughPathSewing`, extending the canonical `PaperLib` carriers (`_root_.pVariationSeminorm`, `RoughPath.IsControlOn`, `RoughPath.sewingMap`, and `RoughPath.youngIntegral`) with real-valued simplex controls, subset-indexed $\alpha$-Hölder path seminorms, the quantitative $\zeta$-constant sewing theorem, the sharp Young–Loewner–Love estimate, bilinear continuity, and Young integration by parts.

**Main declarations**

- `IsControlFunction`: real-valued superadditive simplex controls on a preordered subset, with `RoughPath.IsControlOn` bridges, algebraic/power closure, and concrete examples.
- `pVariationSeminorm`, `nnHolderSeminormOn`, `holderSeminormOn`: canonical $p$-variation and subset $\alpha$-Hölder path seminorms with attainment and $p$-variation embedding.
- `sewingZeta`, `norm_partitionGermSum_sub_le_zeta`, `gubinelli_sewing_existsUnique`: Riemann $\zeta(\theta)$ constant ($\theta > 1$), partition-deletion remainder estimate, and sewing map existence/uniqueness.
- `youngIntegral`, `youngIntegral_loewnerLove_bound`, `youngIntegral_bilinear_sub_le`, `tendsto_youngIntegral_bilinear`, `youngIntegral_integrationByParts`: sharp Young–Loewner–Love estimate, bilinear stability/continuity, and Young integration by parts for $1/p + 1/q > 1$.

**Sources**: [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Young 1936](https://doi.org/10.1007/bf02401743), *An inequality of the Hölder type, connected with Stieltjes integration*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*


### Gubinelli's Sewing Lemma, Young Integration, and Critical Divergence

`PaperLib.Probability.RoughPath.Sewing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/Sewing.lean) · 45 public theorems · 4 definitions · 908 lines

Flags: 1 formalization caveat

Gubinelli's sewing map $\mathcal{I}\Xi$, superlinear uniqueness under continuous controls, convergence of dyadic and vanishing-mesh Riemann partition sums in Banach spaces, full Chasles additivity and linearity of $\mathcal{I}\Xi$, Young integration in the regime $\alpha + \beta > 1$ and consistency with Bochner interval integrals for $C^1$ integrators, and divergence at the critical exponent $\theta = 1$.

**Main declarations**

- `RoughPath.sewingMap`: Gubinelli's sewing map $\mathcal{I}\Xi$, guarded by $0$ when dyadic sums diverge and extended antisymmetrically for $t < s$, with exactness `RoughPath.sewingMap_chordalIncrement` on chordal increments.
- `RoughPath.eq_of_isOrderedAdditiveOn_of_continuousOn_control`, `RoughPath.tendsto_dyadicGermSum_sewingMap`, `RoughPath.tendsto_partitionGermSum_sewingMap`, `RoughPath.isChaslesAdditiveOn_sewingMap`, `RoughPath.sewingMap_linear_comb`: uniqueness, dyadic and vanishing-mesh convergence, remainder bounds, Chasles additivity, and linearity.
- `RoughPath.youngGerm`, `RoughPath.youngGerm_diag`, `RoughPath.youngIntegral`, `RoughPath.youngIntegral_diag`, `RoughPath.youngIntegral_swap`, `RoughPath.isChaslesAdditiveOn_youngIntegral`, `RoughPath.norm_youngIntegral_sub_youngGerm_le`, `RoughPath.norm_youngIntegral_le`, `RoughPath.youngIntegral_eq_intervalIntegral`: left-point Young germ, Young integral increment $\int_s^t Y\,\mathrm{d}X$, unconditional diagonal vanishing and endpoint antisymmetry, Chasles additivity, local and total norm bounds (plus `HolderOnWith` bridges), and Bochner–Stieltjes consistency for continuously differentiable integrators.
- `RoughPath.criticalLogGerm`, `RoughPath.germCoboundary_criticalLogGerm_bounds`, `RoughPath.dyadicGermSum_criticalLogGerm_zero_one`, `RoughPath.tendsto_dyadicGermSum_criticalLogGerm_atBot`: continuous $\theta = 1$ counterexample with $\mathcal{D}_n \Xi_{\mathrm{crit}}(0, 1) = -n \to -\infty$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Gubinelli sewing lemma, Young integration, and critical exponent failure counterexamples. (45 declarations; Young 1936; Gubinelli 2004; Feyel & de La Pradelle 2006; Lê 2018)

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Friz & Hairer 2020](https://doi.org/10.1007/978-3-030-41556-3), *A Course on Rough Paths*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Feyel & de La Pradelle 2006](https://doi.org/10.1214/ejp.v11-356), *Curvilinear Integrals Along Enriched Paths*; [Lê 2018](https://doi.org/10.1214/20-ejp442), *A stochastic sewing lemma and applications*; [Young 1936](https://doi.org/10.1007/bf02401743), *An inequality of the Hölder type, connected with Stieltjes integration*


### Formal Tensor Series, Dual Shuffle Algebra, Group-Like Tensors, and Time-Extended Signatures

`PaperLib.Probability.RoughPath.ShuffleAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/ShuffleAlgebra.lean) · 74 public theorems · 21 definitions · 964 lines

In Lean with standard axioms, algebraic and analytic infrastructure for formal tensor series $T((\mathbb{R}^d))$, the dual shuffle algebra $(T((\mathbb{R}^d)^*), \shuffle)$, the group-like set $G(\mathbb{R}^d)$, and time-extended smooth path signatures.

**Main declarations**

- `ProbabilityTheory.FullTensor`, `ProbabilityTheory.fullTensorOne`, `ProbabilityTheory.fullTensorMul`, `ProbabilityTheory.fullTensorTrunc`, `ProbabilityTheory.fullTensorInv`, `ProbabilityTheory.smoothFullSignature`.
- `ProbabilityTheory.TensorWord`, `ProbabilityTheory.DualTensor`, `ProbabilityTheory.dualWord`, `ProbabilityTheory.dualEmpty`, `ProbabilityTheory.tensorPairing`, `ProbabilityTheory.dualTensorOrder`, `ProbabilityTheory.tensorPairing_eq_trunc`, `ProbabilityTheory.eq_of_forall_smoothFullSignature_pairing_eq`.
- `ProbabilityTheory.rightExtendWord`, `ProbabilityTheory.shuffleMulWord`, `ProbabilityTheory.shuffleMul`, `ProbabilityTheory.shuffleMul_dualWord_succ_succ`, `ProbabilityTheory.shuffleMul_comm`, `ProbabilityTheory.tensorPairing_shuffleMul_smoothFullSignature`.
- `ProbabilityTheory.IsGroupLike`, `ProbabilityTheory.isGroupLike_iff_level_zero_and_shuffle`, `ProbabilityTheory.isGroupLike_smoothFullSignature`, `ProbabilityTheory.isClosed_setOf_isGroupLike`, `ProbabilityTheory.isGroupLike_of_tendsto`.
- `ProbabilityTheory.timeExtend`, `ProbabilityTheory.integral_tensorPairing_smoothFullSignature_eq_timeExtend`, `ProbabilityTheory.integral_sq_tensorPairing_smoothFullSignature_eq_timeExtend_shuffleMul`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for tensor shuffle product, Chen group-like elements, and Ree duality. (74 declarations; Ree 1958; Chen 1977)

**Sources**: [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Ree 1958](https://doi.org/10.2307/1970243), *Lie Elements and an Algebra Associated With Shuffles*; [Chen 1977](https://doi.org/10.1090/s0002-9904-1977-14320-6), *Iterated path integrals*


### Truncated Signatures of Bounded-Variation Paths: Picard Iteration and Chen's Relation

`PaperLib.Probability.RoughPath.Signature.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/Signature/Basic.lean) · 54 public theorems · 6 definitions · 983 lines

This module develops path concatenation, Sobolev $H^1$ regularity, the signature vector field, Picard Young iterates, truncated signatures, exact levelwise stabilization, uniqueness of the linear Young signature equation, and Chen's multiplicative relation on subintervals and concatenations:

1. **Path concatenation (`RoughPath.pathConcat`)**: concatenation $x \sqcup_{T_1} y$ at time $T_1 \in \mathbb{R}$, with continuity and bounded-variation preservation on $[0, T_1 + T_2]$.
2. **Sobolev $H^1$ paths (`RoughPath.IsSobolevH1On`)**: $L^2$-derivative Bochner integral predicate on $[s_0, t_0]$ with $L^1$ integrability, absolute continuity, bounded variation, finite $1$-variation, and almost-everywhere differentiability.
3. **Signature vector field, Picard Young iterates, and truncated signature (`RoughPath.sigFieldCLM`, `RoughPath.sigPicard`, `RoughPath.truncatedSignature`)**: continuous bilinear right-generator operator $F_{\mathrm{sig}}(X)(v) = X \otimes \iota_1(v)$, recursive Picard Young iterates $S_N^{(m)}(x)_{s, t}$, and the $N$-truncated signature $S_N(x)_{s, t} = S_N^{(N)}(x)_{s, t}$.
4. **Stabilization, uniqueness, and Chen's relation**: continuity and bounded variation of all Picard iterates, exact level-$j$ stabilization for $m \ge j$, the linear Young integral equation, uniqueness for arbitrary initial data $\xi_0$, and Chen's multiplicative identity on subintervals and path concatenations.

**Main declarations**

- `RoughPath.pathConcat`, `RoughPath.pathConcat_def`, `RoughPath.pathConcat_apply_of_le`, `RoughPath.pathConcat_apply_of_gt`, `RoughPath.continuousOn_pathConcat`, `RoughPath.boundedVariationOn_pathConcat`.
- `RoughPath.IsSobolevH1On`, `RoughPath.isSobolevH1On_def`, `RoughPath.isSobolevH1On_iff`, `RoughPath.IsSobolevH1On.integrableOn`, `RoughPath.IsSobolevH1On.absolutelyContinuousOnInterval`, `RoughPath.IsSobolevH1On.boundedVariationOn`, `RoughPath.IsSobolevH1On.hasFinitePVariationOn_one`, `RoughPath.IsSobolevH1On.ae_hasDerivAt`.
- `RoughPath.sigFieldCLM`, `RoughPath.sigFieldCLM_def`, `RoughPath.sigFieldCLM_apply`, `RoughPath.sigPicard`, `RoughPath.sigPicard_def`, `RoughPath.sigPicard_zero`, `RoughPath.sigPicard_succ`, `RoughPath.truncatedSignature`, `RoughPath.truncatedSignature_def`, `RoughPath.truncatedSignature_zero`, `RoughPath.truncatedSignature_succ`.
- `RoughPath.exists_dyadic_step_lt`, `RoughPath.youngIntegral_zero_left`, `RoughPath.sewingMap_congr_dyadic`, `RoughPath.youngIntegral_congr_uIcc`, `RoughPath.map_youngIntegral_clm`, `RoughPath.continuousOn_and_pVar_one_youngIntegral`, `RoughPath.coeffCLM`, `RoughPath.coeffCLM_def`, `RoughPath.coeffCLM_apply`, `RoughPath.coeff_sigFieldCLM_zero`, `RoughPath.coeff_sigFieldCLM_succ`, `RoughPath.hasFinitePVariationOn_sigFieldCLM_comp`.
- `RoughPath.continuousOn_sigPicard`, `RoughPath.hasFinitePVariationOn_one_sigPicard`, `RoughPath.boundedVariationOn_sigPicard`, `RoughPath.coeff_sigPicard_eq_of_le`, `RoughPath.sigPicard_succ_eq_self`, `RoughPath.truncatedSignature_eq_one_add_youngIntegral`, `RoughPath.truncatedSignature_self`, `RoughPath.levelZero_truncatedSignature`, `RoughPath.continuousOn_truncatedSignature`, `RoughPath.boundedVariationOn_truncatedSignature`, `RoughPath.hasFinitePVariationOn_one_truncatedSignature`, `RoughPath.eqOn_truncatedSignature_of_youngIntegral_eq`, `RoughPath.truncatedSignature_mul_truncatedSignature`, `RoughPath.truncatedSignature_pathConcat`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for signature of bounded-variation paths, Chen identity, and path concatenation. (54 declarations; Chen 1977; Hambly & Lyons 2010)

**Sources**: [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Chen 1977](https://doi.org/10.1090/s0002-9904-1977-14320-6), *Iterated path integrals*; [Hambly & Lyons 2010](https://doi.org/10.4007/annals.2010.171.109), *Uniqueness for the signature of a path of bounded variation and the reduced path group*


### Controlled Signature ODE and Young Signature Bridge

`PaperLib.Probability.RoughPath.Signature.Bridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/Signature/Bridge.lean) · 5 public theorems · 0 definitions · 130 lines

This module establishes the canonical identification between Picard Young signatures `RoughPath.truncatedSignature` and Carathéodory controlled signature ODE solutions `RoughPath.sigControlSol`, together with left-multiplication decomposition and shuffle-group invariance along arbitrary $L^2([s_0, t_0], E)$ controls.

**Main declarations**

- `RoughPath.sigControlSol_one_eq_truncatedSignature`: along $x \in H^1([s_0, t_0], E)$ with derivative $a$, `sigControlSol N a s₀ t₀ 1 t = truncatedSignature N x s₀ t` for $t \in [s_0, t_0]$.
- `RoughPath.sigControlSol_eq_left_mul_truncatedSignature`: general initial-value decomposition `sigControlSol N a s₀ t₀ g₀ t = g₀ * truncatedSignature N (fun r ↦ ∫ u in s₀..r, a u) s₀ t`.
- `RoughPath.sigControlSol_hasShuffleRelations`, `RoughPath.sigControlSol_mem_shuffleUnitsSubgroup`, `RoughPath.sigControlSol_one_mem_shuffleUnitsSubgroup`: Ree shuffle-relation and Carnot group invariance along arbitrary $L^2$-controlled signature flows.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for bridge connecting discrete iterated sums, geometric rough lifts, and signature invariance. (5 declarations; Chen 1977; Hambly & Lyons 2010; Boedihardjo, Geng, Lyons & Yang 2016)

**Sources**: [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Chen 1977](https://doi.org/10.1090/s0002-9904-1977-14320-6), *Iterated path integrals*; [Hambly & Lyons 2010](https://doi.org/10.4007/annals.2010.171.109), *Uniqueness for the signature of a path of bounded variation and the reduced path group*; [Boedihardjo, Geng, Lyons & Yang 2016](https://doi.org/10.1016/j.aim.2016.02.011), *The signature of a rough path: Uniqueness*


### Weak-$L^p$ Compactness and Controlled Signature Differential Equations

`PaperLib.Probability.RoughPath.Signature.ControlODE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/Signature/ControlODE.lean) · 31 public theorems · 3 definitions · 1,030 lines

Flags: 1 formalization caveat

This module develops two foundational pillars for optimal control and variational problems on truncated signature spaces:

1. **Separability, Eberlein–Šmulian weak compactness, and weak-$L^2$ duality**: proves norm separability of $L^p([a, b], F)$ ($1 \le p < \infty$, finite-dimensional $F$), weak compactness, weak metrizability, and weak sequential compactness of closed balls in $L^p([a, b], F)$ ($1 < p < \infty$, uniformly convex $F$), extraction of weakly convergent subsequences from norm-bounded sequences in $L^p$, norm boundedness and weak lower semicontinuity of the norm along weakly convergent sequences, and convergence of $L^2$ inner-product pairings against test functions under weak convergence in $L^2(\mu; H)$.
2. **Controlled signature Carathéodory ODEs and weak-$L^2$ to uniform $C^0$ stability**: defines the nonautonomous right-invariant signature vector field `RoughPath.sigControlDrift` on `TruncatedTensor ℝ ι N` and its global Carathéodory trajectory `RoughPath.sigControlSol`, proves its integral, differential, uniqueness, a.e.-congruence, left-multiplication equivariance, and interval-concatenation APIs, establishes quantitative $L^1$/$L^2$ exponential bounds, $(1/2)$-Hölder regularity, $H^1$ velocity bounds, and $L^2$-perturbation Lipschitz stability, and proves Arzelà–Ascoli weak-$L^2$ to uniform $C^0([s_0, t_0])$ continuity of controlled signature trajectories together with its terminal-time corollary.

**Main declarations**

- `RoughPath.separableSpace_lp_Icc_real`, `RoughPath.separableSpace_lp_Icc`: separability of `Lp ℝ p (volume.restrict (Icc a b))` and `Lp F p (volume.restrict (Icc a b))` ($1 \le p < \infty$).
- `RoughPath.isCompact_toWeakSpace_closedBall_lp_Icc`, `RoughPath.metrizableSpace_toWeakSpace_closedBall_lp_Icc`, `RoughPath.isSeqCompact_toWeakSpace_closedBall_lp_Icc`, `RoughPath.exists_subseq_tendsto_toWeakSpace_of_bounded`: weak compactness, weak metrizability, and weak sequential compactness in $L^p$.
- `RoughPath.bddAbove_norm_of_tendsto_toWeakSpace`, `RoughPath.norm_le_liminf_of_tendsto_toWeakSpace`, `RoughPath.tendsto_integral_inner_of_tendsto_toWeakSpace_lp`: Banach–Steinhaus norm boundedness, weak lower semicontinuity of the norm, and $L^2(\mu; H)$ weak inner-product pairing convergence.
- `RoughPath.sigControlDrift`, `RoughPath.sigControlDrift_def`, `RoughPath.sigControlDrift_apply`, `RoughPath.norm_sigControlDrift_le`, `RoughPath.isCaratheodoryLipschitzOn_sigControlDrift`: nonautonomous controlled signature drift and its $L^1$-Carathéodory–Lipschitz structure.
- `RoughPath.sigControlSol`, `RoughPath.sigControlSol_def`, `RoughPath.sigControlSol_initial`, `RoughPath.continuousOn_sigControlSol`, `RoughPath.absolutelyContinuousOnInterval_sigControlSol`, `RoughPath.boundedVariationOn_sigControlSol`, `RoughPath.sigControlSol_eq_add_intervalIntegral`, `RoughPath.ae_hasDerivAt_sigControlSol`, `RoughPath.eqOn_sigControlSol_of_eq_add_intervalIntegral`, `RoughPath.sigControlSol_congr_ae`, `RoughPath.sigControlSol_left_mul`, `RoughPath.sigControlSol_concat`: global controlled signature trajectory and structural API.
- `RoughPath.norm_sigControlSol_le_exp_integral`, `RoughPath.norm_sigControlSol_le_exp_l2`, `RoughPath.norm_sigControlSol_sub_le_holder`, `RoughPath.norm_sigControlSol_sub_sigControlSol_le`, `RoughPath.l2_deriv_sigControlSol_le`: $C^0$, $(1/2)$-Hölder, $H^1$, and $L^2$-perturbation bounds.
- `RoughPath.tendstoUniformlyOn_sigControlSol_of_tendsto_toWeakSpace`, `RoughPath.tendsto_sigControlSol_of_tendsto_toWeakSpace`: weak-$L^2$ to uniform $C^0$ and terminal-time stability of controlled signature flows.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for truncated tensor ODEs and Caratheodory control flows. (31 declarations; Lyons 1998; Bailleul 2015)

**Sources**: [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Bailleul 2015](https://doi.org/10.4171/rmi/858), *Flows driven by rough paths*


### Discrete Signature Kernels and Positive Semidefiniteness

`PaperLib.Probability.RoughPath.Signature.DiscreteKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/Signature/DiscreteKernel.lean) · 24 public theorems · 5 definitions · 568 lines

This module develops discrete signature kernels associated with an arbitrary two-variable kernel `k : X → X → ℝ` on discrete paths `x : Fin (L + 1) → X` and `y : Fin (L' + 1) → X`:

1. **Rectangular kernel cross-differences (`RoughPath.kernelCrossDiff`)**: the two-dimensional discrete difference `k (x i.succ) (y j.succ) - k (x i.succ) (y j.castSucc) -` `k (x i.castSucc) (y j.succ) + k (x i.castSucc) (y j.castSucc)`, symmetry under symmetric `k`, and exact inner-product factorization `⟪φ (x i.succ) - φ (x i.castSucc), φ (y j.succ) - φ (y j.castSucc)⟫_ℝ` when `k u v = ⟪φ u, φ v⟫_ℝ`.
2. **Order-`p` and order-`1` level-`m` discrete signature kernels (`RoughPath.discreteSigKernelLevel`, `RoughPath.discreteSigKernelOrderOneLevel`)**: double simplex sums weighted by `ExtendedTensorAlgebra.orderPCoeff ℝ p`, level-`0` unit normalization (`= 1`), symmetry, and specialization at `p = 1` to the strict-simplex order-`1` discrete signature kernel.
3. **Truncated discrete signature kernels (`RoughPath.discreteSigKernelTrunc`)**: partial sums `∑ m ∈ Finset.range (M + 1), discreteSigKernelLevel k p m x y` with base, successor, and symmetry identities.
4. **Euclidean feature inner-product factorization and positive semidefiniteness**: for `φ : X → EuclideanSpace ℝ ι` (`[Fintype ι]`), expansion of `discreteSigKernelLevel (fun u v ↦ ⟪φ u, φ v⟫_ℝ) p m x y` as the finite coordinate inner product of degree-`m` coordinates of `ExtendedTensorAlgebra.orderPSignatureProd`, deducing `ProbabilityTheory.IsCovarianceKernel` on both variable-length paths `Σ L : ℕ, Fin (L + 1) → X` and fixed-length paths `Fin (L + 1) → X` for every level `m` and truncation order `M`, together with a nontrivial positive witness at level `m = 2` on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `RoughPath.kernelCrossDiff`, `RoughPath.kernelCrossDiff_def`, `RoughPath.kernelCrossDiff_symm`, `RoughPath.kernelCrossDiff_inner`, `RoughPath.kernelCrossDiff_inner_of_eq`.
- `RoughPath.discreteSigKernelLevel`, `RoughPath.discreteSigKernelLevel_def`, `RoughPath.discreteSigKernelLevel_zero`, `RoughPath.discreteSigKernelLevel_symm`, `RoughPath.discreteSigKernelOrderOneLevel`, `RoughPath.discreteSigKernelOrderOneLevel_def`, `RoughPath.discreteSigKernelLevel_one_eq_orderOne`.
- `RoughPath.discreteSigKernelTrunc`, `RoughPath.discreteSigKernelTrunc_def`, `RoughPath.discreteSigKernelTrunc_zero`, `RoughPath.discreteSigKernelTrunc_succ`, `RoughPath.discreteSigKernelTrunc_symm`.
- `RoughPath.discreteSigKernelLevel_inner_euclidean`, `RoughPath.discreteSigKernelLevel_inner_euclidean_of_eq`, `RoughPath.isCovarianceKernel_discreteSigKernelLevel_sigma`, `RoughPath.isCovarianceKernel_discreteSigKernelLevel`, `RoughPath.isCovarianceKernel_discreteSigKernelTrunc_sigma`, `RoughPath.isCovarianceKernel_discreteSigKernelTrunc`, `RoughPath.exists_nontrivial_discreteSigKernel_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for discrete signature kernels and piecewise approximations. (24 declarations; Boedihardjo, Geng, Lyons & Yang 2016; Hairer & Kelly 2015)

**Sources**: [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Boedihardjo, Geng, Lyons & Yang 2016](https://doi.org/10.1016/j.aim.2016.02.011), *The signature of a rough path: Uniqueness*; [Hairer & Kelly 2015](https://doi.org/10.1214/13-aihp564), *Geometric versus non-geometric rough paths*


### Young Calculus, Ree's Shuffle Identities, and Sobolev Signature Flows

`PaperLib.Probability.RoughPath.Signature.Shuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/Signature/Shuffle.lean) · 11 public theorems · 3 definitions · 1,196 lines

This module establishes the Young integration-by-parts and associativity laws, Ree's shuffle relations and free nilpotent Lie logarithm membership for truncated signatures, the Bochner differential-integral equation along Sobolev $H^1$ paths, exact exponential evaluation along linear paths, and a concrete step-$2$ Lévy-area separation witness:

1. **Scalar Young calculus (`RoughPath.youngIntegral_mul_add_youngIntegral_mul`, `RoughPath.youngIntegral_comp_youngIntegral`)**: integration by parts and Young integral associativity for scalar continuous functions of bounded variation.
2. **Ree's shuffle identities and group-like / Lie membership (`RoughPath.hasShuffleRelations_truncatedSignature`, `RoughPath.truncatedSignature_mem_shuffleUnitsSubgroup`, `RoughPath.log_truncatedSignature_mem_freeNilpotentLie`)**: word-length induction showing that $S_N(x)_{s, t}$ satisfies Ree's shuffle relations on $[a, b]$, lies in `TruncatedTensor.shuffleUnitsSubgroup ℝ ι N`, and has logarithm in `TruncatedTensor.freeNilpotentLie ℝ ι N`.
3. **Sobolev $H^1$ ODE bridge, linear path exponential, and Lévy-area witness (`RoughPath.youngIntegral_eq_intervalIntegral_of_isSobolevH1On`, `RoughPath.truncatedSignature_eq_one_add_intervalIntegral_of_isSobolevH1On`, `RoughPath.truncatedSignature_linear`, `RoughPath.truncatedSignature_pathConcat_basis_levyArea`)**: identification of Young and Bochner integrals along $H^1$ paths, exact $S_N(r \mapsto r \bullet v)_{s, t} = \exp((t - s)\iota_1(v))$ evaluation, and a non-abelian step-$2$ piecewise-linear Lévy-area witness.

**Main declarations**

- `RoughPath.scalarMulCLM`, `RoughPath.scalarMulCLM_def`, `RoughPath.scalarMulCLM_apply`, `RoughPath.youngIntegral_mul_add_youngIntegral_mul`, `RoughPath.youngIntegral_comp_youngIntegral`.
- `RoughPath.hasShuffleRelations_truncatedSignature`, `RoughPath.truncatedSignature_mem_shuffleUnitsSubgroup`, `RoughPath.log_truncatedSignature_mem_freeNilpotentLie`.
- `RoughPath.youngIntegral_eq_intervalIntegral_of_isSobolevH1On`, `RoughPath.truncatedSignature_eq_one_add_intervalIntegral_of_isSobolevH1On`, `RoughPath.truncatedSignature_linear`, `RoughPath.truncatedSignature_pathConcat_basis_levyArea`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for shuffle identity for path signatures and polynomial functionals on signatures. (11 declarations; Ree 1958; Chen 1977)

**Sources**: [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Ree 1958](https://doi.org/10.2307/1970243), *Lie Elements and an Algebra Associated With Shuffles*; [Chen 1977](https://doi.org/10.1090/s0002-9904-1977-14320-6), *Iterated path integrals*


### Polishness, Frozen Rough Paths, Time-Augmented Uniqueness, and Signature Density

`PaperLib.Probability.RoughPath.SignatureDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/SignatureDensity.lean) · 17 public theorems · 9 definitions · 1,478 lines

In Lean with standard axioms, the analytic and measure-theoretic density core for time-augmented geometric rough paths: (1) rational-polynomial density, `SeparableSpace`, `PolishSpace`, and Borel measurability on `GeometricPRoughPath` and `TimeAugGeometricPRoughPath`; (2) the jointly continuous freezing map `freezeRoughPath` with $S(\mathbf{X}^t)_{a, b} = S(\mathbf{X})_{a, t}$ and stopped-path space `LambdaRoughPath`; (3) the iterated Cauchy time-integral identity and point separation on `LambdaRoughPath`; and (4) Stone–Weierstrass uniform approximation of continuous path-history functionals by linear signature functionals on high-probability compact sets.

**Main declarations**

- `ProbabilityTheory.instPolishSpaceGeometricPRoughPath`, `ProbabilityTheory.instPolishSpaceTimeAugGeometricPRoughPath`: Polishness of geometric and time-augmented geometric $p$-rough path spaces.
- `ProbabilityTheory.freezeRoughPath`, `ProbabilityTheory.continuous_freezeRoughPath`, `ProbabilityTheory.roughSignature_freezeRoughPath`, `ProbabilityTheory.LambdaRoughPath`, `ProbabilityTheory.restrictToLambda`, `ProbabilityTheory.continuous_restrictToLambda`: frozen rough paths and the stopped-path space $\Lambda_T$.
- `ProbabilityTheory.integral_pow_mul_tensorPairing_timeAug`, `ProbabilityTheory.lambda_eq_of_forall_tensorPairing_eq`, `ProbabilityTheory.eq_of_roughSignature_eq_timeAug`: Cauchy iterated time-integral identity and signature uniqueness.
- `ProbabilityTheory.exists_compact_tendstoUniformlyOn_signature`: Stone–Weierstrass density of linear signature functionals on compact sets of arbitrarily high probability.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Stone-Weierstrass density of linear signature functionals. (17 declarations; Hambly & Lyons 2010; Boedihardjo, Geng, Lyons & Yang 2016)

**Sources**: [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Hambly & Lyons 2010](https://doi.org/10.4007/annals.2010.171.109), *Uniqueness for the signature of a path of bounded variation and the reduced path group*; [Boedihardjo, Geng, Lyons & Yang 2016](https://doi.org/10.1016/j.aim.2016.02.011), *The signature of a rough path: Uniqueness*


### Time-Augmented Geometric Rough Paths and Exact Time-Integral Identities

`PaperLib.Probability.RoughPath.TimeAugmented` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/TimeAugmented.lean) · 8 public theorems · 5 definitions · 290 lines

In Lean with standard axioms, the time-augmented geometric $p$-rough path space $\widehat{\Omega}^p([a, b], \mathbb{R}^d)$ (`TimeAugGeometricPRoughPath`) as the closed subspace of `PRoughPath (1 + d) hp a b` generated by $C^1$ time-augmented paths $\hat{x}(t) = (t, x(t))$, its completeness, canonical embedding into `GeometricPRoughPath (1 + d) hp a b`, and the exact linear and quadratic time-integral identities for `roughSignature` via `timeExtend`.

**Main declarations**

- `ProbabilityTheory.timeAugPath`, `ProbabilityTheory.timeAugPath_zero`, `ProbabilityTheory.timeAugPath_succ`, `ProbabilityTheory.contDiff_timeAugPath`: time augmentation $\hat{x}(t) = (t, x(t)) \in \mathbb{R}^{1 + d}$ and its $C^1$ regularity.
- `ProbabilityTheory.timeAugGeometricPRoughPathSet`, `ProbabilityTheory.TimeAugGeometricPRoughPath`, `ProbabilityTheory.timeAugSmoothGeometricPRoughPath`, `ProbabilityTheory.TimeAugGeometricPRoughPath.toGeometric`, `ProbabilityTheory.continuous_timeAug_toGeometric`: the complete metric space $\widehat{\Omega}^p([a, b], \mathbb{R}^d)$ and its canonical embedding into `GeometricPRoughPath (1 + d) hp a b`.
- `ProbabilityTheory.integral_tensorPairing_timeAug_eq_timeExtend`, `ProbabilityTheory.integral_sq_tensorPairing_timeAug_eq_timeExtend_shuffleMul`: exact linear and quadratic time-integral identities $\int_a^t \langle l, S(\widehat{\mathbf{X}})_{a, s}\rangle\,\mathrm{d}s = \langle \mathrm{timeExtend}\,l, S(\widehat{\mathbf{X}})_{a, t}\rangle$ and $\int_a^t \langle l, S(\widehat{\mathbf{X}})_{a, s}\rangle^2\,\mathrm{d}s = \langle \mathrm{timeExtend}(l \shuffle l), S(\widehat{\mathbf{X}})_{a, t}\rangle$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for time-augmented paths resolving tree-like equivalence for signatures. (8 declarations; Hambly & Lyons 2010; Boedihardjo, Geng, Lyons & Yang 2016)

**Sources**: [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Hambly & Lyons 2010](https://doi.org/10.4007/annals.2010.171.109), *Uniqueness for the signature of a path of bounded variation and the reduced path group*; [Boedihardjo, Geng, Lyons & Yang 2016](https://doi.org/10.1016/j.aim.2016.02.011), *The signature of a rough path: Uniqueness*


### Two-Dimensional $p$-Variation and Dyadic 2D Young Covariance Integration

`PaperLib.Probability.RoughPath.TwoDimVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/TwoDimVariation.lean) · 92 public theorems · 10 definitions · 1,444 lines

Flags: 2 formalization caveats

Two-dimensional rectangular increments, 2D $p$-variation (`twoDimEPVar`, `HasFiniteTwoDimPVar`, `twoDimPVar`), dyadic multiscale 2D Young sums (left-point and trapezoidal), exact dyadic refinement decompositions, quantitative $(t - s)^{4H}$ estimates for $H > 1 / 4$ (Friz–Victoir 2010, Ch. 6, Thms. 6.8 & 6.18), four-term unanchored covariance decompositions, piecewise-linear dyadic path bridges, and concrete positive and negative sharpness benchmarks.

**Public declarations** (extracted from source; the module docstring lists none)

`rectIncrement`, `rectIncrement_def`, `rectIncrement_apply`, `rectIncrement_self_left`, `rectIncrement_self_right`, `rectIncrement_of_fst_eq`, `rectIncrement_of_snd_eq`, `rectIncrement_add_left`, `rectIncrement_add_right`, `rectIncrement_zero`, `rectIncrement_neg`, `rectIncrement_add`, `rectIncrement_sub`, `rectIncrement_smul`, `rectIncrement_swap`, `rectIncrement_symm`, `sum_rectIncrement_left`, `sum_rectIncrement_right`, `sum_rectIncrement_grid`, `rectIncrement_mul`, `twoDimEPVar`, `twoDimEPVar_def`, `HasFiniteTwoDimPVar`, `hasFiniteTwoDimPVar_def`, `hasFiniteTwoDimPVar_iff`, `twoDimPVar`, `twoDimPVar_def`, `twoDimPVar_nonneg`, `twoDimPVar_rpow`, `ofReal_twoDimPVar_rpow`, `ofReal_twoDimPVar`, `sum_enorm_rectIncrement_rpow_le_twoDimEPVar`, `twoDimEPVar_le_iff`, `HasFiniteTwoDimPVar.sum_norm_rectIncrement_rpow_le`, `hasFiniteTwoDimPVar_of_sum_norm_rpow_le`, `twoDimPVar_le_of_sum_norm_rpow_le`, `enorm_rectIncrement_rpow_le_twoDimEPVar`, `norm_rectIncrement_le_twoDimPVar`, `twoDimEPVar_zero`, `twoDimPVar_zero` …

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for two-dimensional p-variation and 2D Young-Stieltjes integration. (92 declarations; Coutin & Qian 2002; Friz & Riedel 2013)

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Mishura 2008](https://doi.org/10.1007/978-3-540-75873-0), *Stochastic Calculus for Fractional Brownian Motion and Related Processes*; [Coutin & Qian 2002](https://doi.org/10.1007/s004400100158), *Stochastic analysis, rough path analysis and fractional Brownian motions*; [Friz & Riedel 2013](https://doi.org/10.1214/12-aihp507), *Convergence rates for the full Gaussian rough paths*


### Weighted Rough Paths, Parabolic Controlled Norms, and Polynomially Weighted Smooth Spaces

`PaperLib.Probability.RoughPath.WeightedControlled` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/WeightedControlled.lean) · 83 public theorems · 19 definitions · 831 lines

Flags: 9 formalization caveats

This module develops four foundational ingredients for one-dimensional parabolic rough partial differential equations on the whole real line:

1. **One-dimensional geometric rough path lift**: the canonical increment $W^1_{x, y} = W(y) - W(x)$ and second-order iterated integral $W^2_{x, y} = \frac{1}{2}(W(y) - W(x))^2$, together with Chasles' relation and Chen's identity.
2. **Whole-line polynomial-growth rough path norms and distances**: local $\alpha$-Hölder seminorms on $[-a, a]$ and weighted norms and distances on $\mathbb{R}$ with growth exponent $\chi$.
3. **Parabolic space-time controlled rough path norms and weights**: parabolic supremum, Hölder, and bracket norms on $[0, t] \times [-a, a]$, spatial controlled Taylor remainders, exponential space-time weights, initial-singularity weights, and weighted controlled norms and distances, including monotonicity in the exponential damping parameter $\lambda$.
4. **Polynomially weighted $C^r_L$ and bounded $C^r_b$ function spaces**: one-dimensional and two-dimensional polynomially weighted $C^r$ norms and membership predicates, bounded $C^r$ predicates, continuous embeddings $C^r_b \hookrightarrow C^r_L$ for $L \ge 0$, and nontrivial smooth witnesses.

**Main declarations**

- `RoughPath.oneDimLift1`, `RoughPath.oneDimLift2`, `RoughPath.oneDimLift2_chen`: canonical one-dimensional geometric lift and Chen's relation.
- `RoughPath.intervalHolderSeminorm`, `RoughPath.weightedRoughPathNorm`, `RoughPath.weightedRoughPathDist`: polynomial-growth rough path norm and symmetric distance.
- `RoughPath.parabolicSupNorm`, `RoughPath.parabolicHolderSeminorm`, `RoughPath.parabolicBracketNorm`, `RoughPath.controlledSpaceRemainder`, `RoughPath.expSpaceTimeWeight`, `RoughPath.invSingularityWeight`, `RoughPath.weightedControlledNorm`, `RoughPath.weightedControlledDist`, `RoughPath.weightedControlledNorm_anti_lam`: parabolic controlled space-time norms and monotonicity in $\lambda$.
- `RoughPath.polyWeightedCrNorm1D`, `RoughPath.MemPolyWeightedCr1D`, `RoughPath.IsBoundedContDiff1D`, `RoughPath.polyWeightedCrNorm2D`, `RoughPath.MemPolyWeightedCr2D`, `RoughPath.IsBoundedContDiff2D`, `RoughPath.memPolyWeightedCr1D_of_isBoundedContDiff1D`, `RoughPath.memPolyWeightedCr2D_of_isBoundedContDiff2D`, `RoughPath.isBoundedContDiff1D_sin`, `RoughPath.isBoundedContDiff2D_sin_snd`: polynomially weighted and bounded $C^r$ function spaces and smooth witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for polynomially weighted parabolic controlled rough path norms. (83 declarations; Gubinelli 2004; Hairer 2014; Butkovsky, Dareiotis & Gerencsér 2021)

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*; [Butkovsky, Dareiotis & Gerencsér 2021](https://doi.org/10.1007/s00440-021-01080-2), *Approximation of SDEs: a stochastic sewing approach*


### Young Integration by Parts, Bochner Identification, and Associativity

`PaperLib.Probability.RoughPath.YoungProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RoughPath/YoungProduct.lean) · 7 public theorems · 0 definitions · 801 lines

This module develops integration by parts for Young integrals against continuous bilinear pairings (Friz and Hairer 2020, Exercise 7.4), $1$-variation regularity and Young-integral identification for indefinite Bochner interval integrals, associativity of Young integration with Lipschitz left integrands, right continuous linear postcomposition, affine time rescaling, and a concrete polynomial non-vacuity witness.

**Main declarations**

- `RoughPath.youngIntegral_bilinear_product_rule`: bilinear Young integration by parts $B(f(t), g(t)) - B(f(s), g(s)) = \int_s^t B(f)\,\mathrm{d}g + \int_s^t B^{\mathrm{flip}}(g)\,\mathrm{d}f$ for $\beta$-Hölder $f$ and $\alpha$-Hölder $g$ with $\alpha + \beta > 1$.
- `RoughPath.hasFinitePVariationOn_one_intervalIntegral`: finite $1$-variation on $[a, b]$ and subinterval $1$-variation bound by $\int_s^t \|g(r)\|\,\mathrm{d}r$ for indefinite Bochner integrals $t \mapsto x_0 + \int_a^t g(r)\,\mathrm{d}r$.
- `RoughPath.youngIntegral_intervalIntegral_right`: exact identification $\int_s^t \Phi\,\mathrm{d}(x_0 + \int_a^\cdot g) = \int_s^t \Phi(r)(g(r))\,\mathrm{d}r$ for continuous $\Phi$ on $[a, b]$ and interval integrable $g$.
- `RoughPath.youngIntegral_assoc_left_lipschitz`: associativity $\int_s^t \Phi\,\mathrm{d}(z_0 + \int_a^\cdot H\,\mathrm{d}X) = \int_s^t (\Phi \circ H)\,\mathrm{d}X$ for Lipschitz $\Phi$, $\beta$-Hölder $H$, and $\alpha$-Hölder $X$ ($\alpha + \beta > 1$).
- `RoughPath.youngIntegral_linearMap_comp_right`: right postcomposition $\int_s^t H\,\mathrm{d}(A \circ X) = \int_s^t (H \circ A)\,\mathrm{d}X$.
- `RoughPath.youngIntegral_affineTime_rescale`: affine time rescaling $\int_s^t H(\cdot\, T)\,\mathrm{d}X = \int_{sT}^{tT} H\,\mathrm{d}(X(\cdot / T))$ for $T > 0$.
- `RoughPath.youngProduct_polynomial_witness`: non-vacuity witness with $f(t) = t$ and $g(t) = t^2$ on $[0, 1]$, giving $\int_0^1 t\,\mathrm{d}(t^2) = 2/3$ and $\int_0^1 t^2\,\mathrm{d}t = 1/3$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for product rule and integration-by-parts for controlled Young integrals. (7 declarations; Young 1936; Gubinelli 2004)

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Young 1936](https://doi.org/10.1007/bf02401743), *An inequality of the Hölder type, connected with Stieltjes integration*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


