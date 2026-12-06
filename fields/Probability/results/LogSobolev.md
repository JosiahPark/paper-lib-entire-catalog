# Log Sobolev

Area `PaperLib.Probability.LogSobolev` of DeepMind's PaperLib: 33 modules, 609 public theorems, 90 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BakryEmery` | 26 | Bakry–Émery Logarithmic Sobolev Theorems for Strongly Convex and Exterior-Convex Potentials |
| `BoundedLogConcave` | 11 | Bobkov's Bounded-Support Log-Concave Logarithmic Sobolev Theorem |
| `Circle` | 28 | Bounded-Observable Entropy Bounds and Logarithmic Sobolev Inequalities on Compact Circles |
| `CompleteGraph` | 49 | Complete-Graph Logarithmic Sobolev Inequality and Depolarizing Semigroup |
| `CompleteGraphHypercontractivity` | 5 | Gross Hypercontractivity and Product Tensorization on Complete Graphs |
| `CovarianceEntropy` | 24 | Covariance–Entropy Inequalities under Logarithmic Sobolev Bounds |
| `Entropy` | 45 | Functional Entropy Calculus, Variational Duality, and Product Subadditivity |
| `EvenPoincare` | 3 | Even Gaussian Poincaré Inequality |
| `Gaussian` | 21 | Gross's Gaussian Logarithmic Sobolev Inequality and Sharp Gaussian Concentration |
| `GaussianConvolutionDisintegration` | 13 | Latent Gaussian Disintegration and Log-Laplace Strong Convexity |
| `GaussianConvolutionLatent` | 17 | Linearly Tilted Product Measures, Conditional Tilts, and Latent Gradient Bounds |
| `Herbst` | 19 | The Herbst Argument, Sub-Gaussian Tails, and Transportation–Entropy Inequalities |
| `HolleyStroock` | 27 | Rothaus Linearization, Holley–Stroock Perturbations, and Otto–Reznikoff Diagonal Dominance |
| `HubbardStratonovich` | 6 | Compact-Support Reduction and Hubbard–Stratonovich Gaussian Convolution |
| `Hypercontractivity` | 19 | Nelson's Gaussian Hypercontractivity and Spherical Harmonic Reverse Hölder Inequality |
| `Interchange` | 30 | Interchange Process Dirichlet Form and Modified Logarithmic Sobolev Inequality |
| `LipschitzPushforward` | 6 | General Lipschitz Pushforward and Independent-Sum Tensorization for Log-Sobolev Inequalities |
| `LogLipschitz` | 53 | Log-Lipschitz Moments, Hypercontractivity, and Semiconvex Gradient Bounds |
| `OttoReznikoff` | 5 | Otto–Reznikoff Global Logarithmic Sobolev Criterion |
| `OttoReznikoffConditional` | 11 | Single-Site Conditional Gibbs Disintegration and `C¹` Regularity |
| `OttoReznikoffCore` | 22 | Otto–Reznikoff Matrix Algebra, Transport–Covariance, and Lipschitz-Tilt Bounds |
| `OttoReznikoffSweep` | 5 | Compact-Support LSI Reduction and Otto–Reznikoff Fisher/Lipschitz Sweep Bounds |
| `OttoReznikoffWitness` | 7 | Base Cases and Coupled Bivariate Gaussian Witnesses for Otto–Reznikoff |
| `OttoVillani` | 7 | The Otto–Villani Theorem: Log-Sobolev Inequalities Imply `T₂` |
| `OttoVillaniExt` | 6 | The Otto–Villani Theorem (`LSI ⟹ T₂`) via Bobkov–Gentil–Ledoux Hopf–Lax Semigroup |
| `Subspace` | 19 | Subspace Logarithmic Sobolev Inequalities and Conditional Inheritance |
| `SubspaceGaussian` | 3 | Subspace Logarithmic Sobolev Inequalities for Multivariate Gaussians |
| `TalagrandT2` | 23 | Bobkov–Ledoux Prékopa–Leindler Proof of Talagrand's $T_2$ Inequality |
| `Tensorization` | 37 | Transport, Hilbert Product Tensorization, and Optimal Constants for Log-Sobolev Inequalities |
| `Torus` | 11 | Tensorized Logarithmic Sobolev Inequalities on Flat Tori and Circle Products |
| `TwoPointLSI` | 3 | Two-Point and Two-Valued Complete-Graph Logarithmic Sobolev Inequalities |
| `UniformCube` | 13 | Logarithmic Sobolev Inequalities on Uniform Intervals and Euclidean Cubes |
| `UnivariateTilt` | 35 | Univariate Log-Sobolev Inequalities for Strongly Convex Plus Lipschitz Tilts |

### Bakry–Émery Logarithmic Sobolev Theorems for Strongly Convex and Exterior-Convex Potentials

`PaperLib.Probability.LogSobolev.BakryEmery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/BakryEmery.lean) · 26 public theorems · 4 definitions · 1,471 lines

Global and exterior-ball Bakry–Émery logarithmic Sobolev theorems for Gibbs measures `volume.tilted (fun x ↦ -U x)` on finite-dimensional real inner product spaces `E` in Lean with standard axioms, using `TauCeti.hasPrekopaLeindler_volume` and `MeasureTheory.Measure.LogSobolevInequality.tilted`:

1. **Hessian criteria and coercivity**: `C²` potentials with `lam * ‖v‖ ^ 2 ≤ D²U(x)(v, v)` are `StrongConvexOn univ lam U`; positive strong convexity yields a quadratic lower bound, integrability of `exp (-U)`, and probability normalization of `volume.tilted (fun x ↦ -U x)`.
2. **Global Bakry–Émery theorem**: `TauCeti.hasPrekopaLeindler_volume` at weight `θ ∈ (0, 1)` on `g * exp (-U)` and `exp (-U)`, a second-order Taylor bound on `log g`, and differentiation at `θ = 0+` give the Fisher-information entropy bound and `LogSobolevInequality (1 / lam)`.
3. **Exterior-ball Bakry–Émery theorem**: if `U` is `C²` and strongly convex outside `‖x‖ > R`, a bounded smooth radial perturbation `b x = f (‖x‖ ^ 2 / 2)` built from `Real.smoothTransition` makes `U + b` globally `(lam / 2)`-strongly convex, transferring LSI via Holley–Stroock.
4. **Domain-authentic `[Nontrivial]` witnesses**: `‖x‖ ^ 2` satisfies `LSI (1 / 2)`; the quartic double-well `(1 - ‖x‖ ^ 2) ^ 2` fails global convexity on `[Nontrivial E]` yet satisfies LSI; `√(1 + x ^ 2)` on `ℝ` is `C^∞` and strictly convex yet fails `LSI C` for every `C : ℝ`.

**Main declarations**

- Hessian & coercivity: `strongConvexOn_univ_of_fderiv2_ge`, `strongConvexOn_univ_of_deriv2_ge`, `exists_quadratic_le_of_strongConvexOn`, `integrable_exp_neg_of_strongConvexOn`, `isProbabilityMeasure_tilted_neg_of_strongConvexOn` (in `MeasureTheory.Measure`).
- Global Bakry–Émery: `entropy_le_div_fisher_of_strongConvexOn`, `logSobolevInequality_tilted_of_strongConvexOn`, `logSobolevConstant_tilted_le_of_strongConvexOn`, `poincareInequality_tilted_of_strongConvexOn`, `logSobolevInequality_tilted_of_fderiv2_ge`, `logSobolevConstant_tilted_le_of_fderiv2_ge`, `logSobolevInequality_tilted_of_deriv2_ge`, `logSobolevInequality_tilted_of_strongConvexOn_add_bounded`.
- Exterior-ball Bakry–Émery: `exists_bounded_perturbation_strongConvexOn_of_fderiv2_ge_exterior`, `integrable_exp_neg_of_fderiv2_ge_exterior`, `isProbabilityMeasure_tilted_neg_of_fderiv2_ge_exterior`, `logSobolevInequality_tilted_of_fderiv2_ge_exterior`, `logSobolevConstant_tilted_lt_top_of_fderiv2_ge_exterior`, `poincareInequality_tilted_of_fderiv2_ge_exterior`, `logSobolevInequality_tilted_of_deriv2_ge_exterior`.
- Witnesses: `logSobolevInequality_tilted_norm_sq`, `not_convexOn_doubleWell`, `logSobolevInequality_tilted_doubleWell`, `isProbabilityMeasure_tilted_sqrt_one_add_sq`, `not_logSobolevInequality_tilted_sqrt_one_add_sq`, `exists_nontrivial_bakryEmery_doubleWell_and_not`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.BakryEmery (Bakry-Émery Logarithmic Sobolev Theorems for Strongly Convex and Exterior-Convex Potentials). (15 declarations; Bakry & Émery 1985; Gross 1975)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.BakryEmery (Bakry-Émery Logarithmic Sobolev Theorems for Strongly Convex and Exterior-Convex Potentials). (11 declarations; Bakry & Émery 1985; Gross 1975)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*


### Bobkov's Bounded-Support Log-Concave Logarithmic Sobolev Theorem

`PaperLib.Probability.LogSobolev.BoundedLogConcave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/BoundedLogConcave.lean) · 11 public theorems · 0 definitions · 574 lines

This module proves Bobkov's (1999, Corollary 2.3) logarithmic Sobolev inequality for log-concave probability measures supported in a closed Euclidean ball on any finite-dimensional real inner product space `E`, in Lean with standard axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Support-interior regularization and quadratic Bakry–Émery tilt**: for any log-concave probability measure `μ` supported in `Metric.closedBall 0 r` (`0 ≤ r`), positive finrank forces `0 < r` and restricts `μ` to the open convex interior `U := interior (Function.support φ)` (`U ⊆ Metric.closedBall 0 r`). Pulling back along `(stdOrthonormalBasis ℝ E).repr.symm ∘ WithLp.toLp 2` and tilting by `Q(x) = ‖x‖² / (2 r²) ∈ [0, 1 / 2]` yields a `(1 / r²)`-strongly convex potential on the open convex domain `Ω ⊆ Fin d → ℝ`.
2. **Bobkov's bounded-support LSI (`exp (1 / 2) * r²` and `5 * r²`)**: applying `ProbabilityTheory.bakry_emery_lsi_contDiff` to the quadratically tilted measure yields `LogSobolevInequality (r ^ 2)` on `EuclideanSpace ℝ (Fin d)` via `PiLp.norm_sq_strongDual_eq_sum`, and Holley–Stroock transfer (`MeasureTheory.Measure.LogSobolevInequality.tilted`) restores `μ` with constant `Real.exp (1 / 2) * r ^ 2 ≤ 5 * r ^ 2` (corresponding to `10 * r ^ 2` in the un-halved LSI convention). Translation covariance extends the bound to arbitrary ball centers.
3. **Concrete witnesses**: uniform probability measures `Convex.uniformBodyMeasure (closedBall c r)` and `Convex.uniformBodyMeasure (Set.Icc a b)` satisfy Bobkov's bound, whereas the smooth log-concave Gibbs measure `(volume : Measure ℝ).tilted (fun x ↦ -Real.sqrt (1 + x ^ 2))` shows that bounded support cannot be dropped.

**Main declarations**

- `MeasureTheory.Measure.isLogConcaveMeasure_of_isLogConcaveDensity`: bridge from `MeasureTheory.IsLogConcaveDensity` to `MeasureTheory.IsLogConcaveMeasure`.
- `MeasureTheory.Measure.LogSobolevInequality.of_isLogConcaveMeasure_closedBall_zero`, `MeasureTheory.Measure.LogSobolevInequality.of_isLogConcaveMeasure_closedBall`, `MeasureTheory.Measure.LogSobolevInequality.bobkov_boundedLogConcave_closedBall_zero`, `MeasureTheory.Measure.LogSobolevInequality.bobkov_boundedLogConcave_closedBall`, `MeasureTheory.Measure.logSobolevConstant_le_of_isLogConcaveMeasure_closedBall`, `MeasureTheory.Measure.LogSobolevInequality.of_isLogConcaveDensity_closedBall`: Bobkov's bounded-support log-concave logarithmic Sobolev theorem and optimal-constant bound.
- `MeasureTheory.Measure.logSobolevInequality_uniform_closedBall`, `MeasureTheory.Measure.logSobolevInequality_uniform_Icc`, `MeasureTheory.Measure.isLogConcaveMeasure_tilted_sqrt_one_add_sq`, `MeasureTheory.Measure.exists_isLogConcaveMeasure_not_logSobolevInequality`: uniform-body positive witnesses and unbounded log-concave sharpness witness.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.BoundedLogConcave (Bobkov's Bounded-Support Log-Concave Logarithmic Sobolev Theorem). (11 declarations; Bobkov 1999; Bobkov & Ledoux 2000)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Bobkov 1999](https://doi.org/10.1214/aop/1022874820), *Isoperimetric and Analytic Inequalities for Log-Concave Probability Measures*; [Bobkov & Ledoux 2000](https://doi.org/10.1007/pl00001645), *From Brunn-Minkowski to Brascamp-Lieb and to logarithmic Sobolev inequalities*


### Bounded-Observable Entropy Bounds and Logarithmic Sobolev Inequalities on Compact Circles

`PaperLib.Probability.LogSobolev.Circle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/Circle.lean) · 28 public theorems · 2 definitions · 668 lines

This module establishes elementary large-oscillation (`Ent_μ(g) ≤ M`) and centered small-oscillation (`Ent_μ((1 + w)²) ≤ 10 ∫ w² dμ`) functional entropy bounds on arbitrary probability spaces, introduces the first-order circle derivative `addCircleDeriv` on `AddCircle T`, and proves explicit quadratic and Fisher-information logarithmic Sobolev inequalities on compact additive circles `AddCircle T` (`T > 0`, both for normalized Haar probability measure `AddCircle.haarAddCircle` and for unnormalized Haar `volume` of total mass `T`) and on the unit circle `UnitAddCircle`, verified under standard Lean axioms.

**Main declarations**

- `MeasureTheory.Measure.entropy_le_of_ae_bdd`, `MeasureTheory.Measure.entropy_le_of_bdd`, `MeasureTheory.Measure.entropy_one_add_sq_le`: bounded-observable and centered small-oscillation functional entropy bounds on probability spaces.
- `AddCircle.addCircleDeriv`, `AddCircle.addCircleDeriv_def`, `AddCircle.addCircleDeriv_apply`, `AddCircle.addCircleDeriv_coe`, `AddCircle.hasDerivAt_addCircle`, `AddCircle.continuous_addCircleDeriv`, `AddCircle.addCircleDeriv_sqrt`, `AddCircle.abs_sub_le_integral_abs_addCircleDeriv`, `AddCircle.abs_sub_integral_haarAddCircle_le`: circle derivative on `AddCircle T`, square-root chain rule, and oscillation bounds.
- `MeasureTheory.Measure.entropy_haarAddCircle_sq_le`, `MeasureTheory.Measure.entropy_haarAddCircle_le_fisher`, `MeasureTheory.Measure.entropy_addCircle_sq_add_log_mul_integral_le`, `MeasureTheory.Measure.entropy_addCircle_add_log_mul_integral_le_fisher`, `MeasureTheory.Measure.entropy_addCircle_sq_le`, `MeasureTheory.Measure.entropy_addCircle_le_fisher`, `MeasureTheory.Measure.not_forall_entropy_addCircle_sq_le_of_lt_one`, `MeasureTheory.Measure.entropy_unitAddCircle_sq_le`, `MeasureTheory.Measure.entropy_unitAddCircle_le_fisher`: quadratic and Fisher-information logarithmic Sobolev inequalities on `AddCircle T` and `UnitAddCircle`.
- `MeasureTheory.Measure.circleCosineDensity`, `MeasureTheory.Measure.circleCosineDensity_zero`, `MeasureTheory.Measure.circleCosineDensity_one_half`, `MeasureTheory.Measure.entropy_circleCosineDensity_pos`, `MeasureTheory.Measure.exists_unitAddCircle_entropy_pos_and_zero`: `[Nontrivial]` positive and zero-entropy witnesses on `UnitAddCircle`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Circle (Bounded-Observable Entropy Bounds and Logarithmic Sobolev Inequalities on Compact Circles). (15 declarations; Rothaus 1981; Holley & Stroock 1987; Gross 1975)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Circle (Bounded-Observable Entropy Bounds and Logarithmic Sobolev Inequalities on Compact Circles). (13 declarations; Rothaus 1981; Holley & Stroock 1987; Gross 1975)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Rothaus 1981](https://doi.org/10.1016/0022-1236(81)90049-5), *Diffusion on compact Riemannian manifolds and logarithmic Sobolev inequalities*; [Holley & Stroock 1987](https://doi.org/10.1007/bf01011161), *Logarithmic Sobolev inequalities and stochastic Ising models*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*


### Complete-Graph Logarithmic Sobolev Inequality and Depolarizing Semigroup

`PaperLib.Probability.LogSobolev.CompleteGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/CompleteGraph.lean) · 49 public theorems · 12 definitions · 932 lines

Flags: 7 formalization caveats

We develop the logarithmic Sobolev inequality and depolarizing semigroup on the uniform probability space of a finite complete graph $K_q$ ($q \ge 2$) and its $N$-fold products:

1. **Log-Sobolev and hypercontractive constants**: `ProbabilityTheory.completeGraphLSI` $\alpha_{\mathrm{LSI}}(q)$ (equal to $1$ for $q \le 2$ and $(q - 2)/((q - 1)\log(q - 1))$ for $q \ge 3$) and `ProbabilityTheory.completeGraphHyperExp` $q / (4(q - 1)\alpha_{\mathrm{LSI}}(q))$, together with positivity and exact boundary values.
2. **Discrete uniform functional calculus**: `ProbabilityTheory.uniformExpect`, `ProbabilityTheory.uniformVar`, `ProbabilityTheory.uniformEnt`, `ProbabilityTheory.uniformLpNorm`, and the symmetric complete-graph Dirichlet form `ProbabilityTheory.completeGraphDirichlet`.
3. **Depolarizing / Potts semigroup and product operator**: single-coordinate operator `ProbabilityTheory.depolarizingOp`, coordinate-wise update `ProbabilityTheory.coordDepolarizingOp` with pairwise commutativity, and order-independent product operator `ProbabilityTheory.prodDepolarizingOp`.
4. **Diaconis–Saloff-Coste logarithmic Sobolev inequality**: `ProbabilityTheory.completeGraph_logSobolev`, proved by homogeneity normalization, three-coordinate circle-arc convexity reduction to two-valued configurations, and one-dimensional calculus on the two-valued family, together with the sharpness witness `ProbabilityTheory.exists_completeGraph_logSobolev_equality`.

**Main declarations**

- `ProbabilityTheory.completeGraphLSI`, `ProbabilityTheory.completeGraphLSI_def`, `ProbabilityTheory.completeGraphLSI_of_le_two`, `ProbabilityTheory.completeGraphLSI_of_three_le`, `ProbabilityTheory.completeGraphLSI_pos`: the optimal logarithmic Sobolev constant on $K_q$.
- `ProbabilityTheory.completeGraphHyperExp`, `ProbabilityTheory.completeGraphHyperExp_def`, `ProbabilityTheory.completeGraphHyperExp_pos`, `ProbabilityTheory.completeGraphHyperExp_two`, `ProbabilityTheory.completeGraphHyperExp_of_three_le`: the optimal hypercontractivity exponent.
- `ProbabilityTheory.uniformExpect`, `ProbabilityTheory.uniformVar`, `ProbabilityTheory.uniformEnt`, `ProbabilityTheory.uniformLpNorm`, `ProbabilityTheory.completeGraphDirichlet`, `ProbabilityTheory.uniformExpect_eq_integral_uniformOfFinset`, `ProbabilityTheory.uniformEnt_eq_measure_entropy`: uniform expectation, variance, functional entropy, $L^p$ norm, complete-graph Dirichlet form, and measure/entropy bridges.
- `ProbabilityTheory.depolarizingOp`, `ProbabilityTheory.coordDepolarizingOp`, `ProbabilityTheory.finsetDepolarizingOp`, `ProbabilityTheory.prodDepolarizingOp`: single-site and product depolarizing operators.
- `ProbabilityTheory.completeGraph_logSobolev`, `ProbabilityTheory.completeGraph_logSobolev_uniformOfFinset`, `ProbabilityTheory.exists_completeGraph_logSobolev_equality`: the Diaconis–Saloff-Coste logarithmic Sobolev inequality on finite sets of cardinality at least $2$, its measure-entropy formulation, and a nontrivial equality witness.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.CompleteGraph (Complete-Graph Logarithmic Sobolev Inequality and Depolarizing Semigroup). (15 declarations; Diaconis & Saloff-Coste 1996; Gross 1975; Bobkov & Tetali 2006)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.CompleteGraph (Complete-Graph Logarithmic Sobolev Inequality and Depolarizing Semigroup). (15 declarations; Diaconis & Saloff-Coste 1996; Gross 1975; Bobkov & Tetali 2006)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.CompleteGraph (Complete-Graph Logarithmic Sobolev Inequality and Depolarizing Semigroup). (15 declarations; Diaconis & Saloff-Coste 1996; Gross 1975; Bobkov & Tetali 2006)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.CompleteGraph (Complete-Graph Logarithmic Sobolev Inequality and Depolarizing Semigroup). (4 declarations; Diaconis & Saloff-Coste 1996; Gross 1975; Bobkov & Tetali 2006)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Diaconis & Saloff-Coste 1996](https://doi.org/10.1214/aoap/1034968224), *Logarithmic Sobolev inequalities for finite Markov chains*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Bobkov & Tetali 2006](https://doi.org/10.1007/s10959-006-0016-3), *Modified Logarithmic Sobolev Inequalities in Discrete Settings*


### Gross Hypercontractivity and Product Tensorization on Complete Graphs

`PaperLib.Probability.LogSobolev.CompleteGraphHypercontractivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/CompleteGraphHypercontractivity.lean) · 5 public theorems · 0 definitions · 982 lines

We prove Gross's single-site and $N$-fold product hypercontractivity inequalities for the complete-graph depolarizing (Potts) semigroup `ProbabilityTheory.depolarizingOp` and `ProbabilityTheory.prodDepolarizingOp` defined in `PaperLib.Probability.LogSobolev.CompleteGraph`:

1. **Scalar Stroock–Varopoulos inequality**: $4(r - 1)(x^{r/2} - y^{r/2})^2 \le r^2 (x - y)(x^{r-1} - y^{r-1})$ for $r > 1$ and $x, y > 0$, proved via hyperbolic monotonicity of $\sinh(u)/u$.
2. **Single-site hypercontractivity**: `ProbabilityTheory.depolarizingOp_hypercontractive`, proving $\|T_\rho g\|_{L^{q_{\mathrm{exp}}}(\pi)} \le \|g\|_{L^p(\pi)}$ for $1 < p \le q_{\mathrm{exp}}$ and $0 \le \rho \le \bigl((p - 1)/(q_{\mathrm{exp}} - 1)\bigr)^{q / (4(q - 1)\alpha_{\mathrm{LSI}}(q))}$ by differentiating $\Phi(s) = \frac{1}{r(s)}\log \mathbb{E}[u(s)^{r(s)}]$ along the semigroup $u(s) = T_{e^{-s}} f$ and combining `ProbabilityTheory.completeGraph_logSobolev` with the Stroock–Varopoulos bound.
3. **Product tensorization, nonconstant equality, and threshold sharpness**: `ProbabilityTheory.prodDepolarizingOp_hypercontractive`, obtained by induction on the coordinate count using coordinate-wise commutativity and Minkowski's mixed-norm inequality, together with constant and nonconstant equality witnesses `ProbabilityTheory.exists_completeGraph_hypercontractivity_equality`, `ProbabilityTheory.exists_completeGraph_hypercontractivity_nontrivial_equality`, and the threshold counterexample `ProbabilityTheory.exists_completeGraph_hypercontractivity_threshold_counterexample`.

**Main declarations**

- `ProbabilityTheory.depolarizingOp_hypercontractive`: Gross hypercontractivity for the single-site complete-graph depolarizing operator.
- `ProbabilityTheory.prodDepolarizingOp_hypercontractive`: tensorized product hypercontractivity for `ProbabilityTheory.prodDepolarizingOp` on `(ι → α) → ℂ`.
- `ProbabilityTheory.exists_completeGraph_hypercontractivity_equality`: constant equality witness under the hypercontractivity parameter constraints.
- `ProbabilityTheory.exists_completeGraph_hypercontractivity_nontrivial_equality`: nonconstant equality witness on `Fin 1 → Fin 2` at `p = q_exp = 2`, `ρ = 1`.
- `ProbabilityTheory.exists_completeGraph_hypercontractivity_threshold_counterexample`: counterexample violating the $L^2 \to L^4$ inequality when `ρ` exceeds the sharp threshold.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.CompleteGraphHypercontractivity (Gross Hypercontractivity and Product Tensorization on Complete Graphs). (5 declarations; Diaconis & Saloff-Coste 1996; Gross 1975; Bobkov & Tetali 2006)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Diaconis & Saloff-Coste 1996](https://doi.org/10.1214/aoap/1034968224), *Logarithmic Sobolev inequalities for finite Markov chains*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Bobkov & Tetali 2006](https://doi.org/10.1007/s10959-006-0016-3), *Modified Logarithmic Sobolev Inequalities in Discrete Settings*


### Covariance–Entropy Inequalities under Logarithmic Sobolev Bounds

`PaperLib.Probability.LogSobolev.CovarianceEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/CovarianceEntropy.lean) · 24 public theorems · 1 definitions · 861 lines

This module establishes Ledoux's covariance–entropy inequality for probability measures satisfying a logarithmic Sobolev inequality `MeasureTheory.Measure.LogSobolevInequality`, together with its abstract sub-Gaussian duality engine, Lipschitz and one-dimensional specializations, and exact Gaussian sharpness and Rademacher failure witnesses:

1. **Sub-Gaussian covariance–entropy duality**: for any probability measure `μ`, any `μ`-almost-everywhere nonnegative integrable observable `h` with `h * log h` integrable, and any `v`-sub-Gaussian centered observable `u`, `h * u` is integrable via Fenchel–Young duality for `InformationTheory.klFun` and satisfies `|∫ x, h x * u x ∂μ| ≤ √(2 * v * (∫ x, h x ∂μ) * E_h)` whenever `μ.entropy h ≤ E_h`.
2. **Integrability and general entropy-input bounds under LSI**: if `μ.LogSobolevInequality C` (`0 ≤ C`) and `g : E → ℝ` is smooth with `‖fderiv ℝ g x‖ ≤ L` (or `L`-Lipschitz on a finite-dimensional Borel normed space), then `f ^ 2 * (g - ∫ g ∂μ)` and `f ^ 2 * g` are `μ`-integrable and `|cov[fun x ↦ f x ^ 2, g; μ]| ≤ L * √(2 * C * (∫ f ^ 2 ∂μ) * E_f)` whenever `μ.entropy (fun x ↦ f x ^ 2) ≤ E_f`.
3. **Energy-form, smooth `C^∞`, and one-dimensional bounds**: when `μ.entropy (fun x ↦ f x ^ 2) ≤ C_f * ∫ ‖fderiv ℝ f x‖ ^ 2 ∂μ` (`0 ≤ C_f`), the bound factorizes as `√(2 * C * C_f) * L * √(∫ f ^ 2 ∂μ) * √(∫ ‖fderiv ℝ f x‖ ^ 2 ∂μ)`, yielding `2 * C * L * √(∫ f ^ 2 ∂μ) * √(∫ ‖fderiv ℝ f x‖ ^ 2 ∂μ)` directly from `μ.LogSobolevInequality C` for `ContDiff ℝ ∞ f`, along with 1D `g = id` specializations on `ℝ`.
4. **Gaussian non-vacuity, sharpness, and Rademacher counterexample**: on `gaussianReal 0 1`, `f x = x + 1` and `g = id` yield `cov[fun x ↦ (x + 1) ^ 2, id; gaussianReal 0 1] = 2 > 0`, while `f x = exp (a * x / 2)` attains exact equality in both the entropy-input and smooth gradient-energy bounds; on `InformationTheory.rademacherMeasure`, the smooth gradient-energy bound fails for every `C : ℝ`.

**Main declarations**

- `ProbabilityTheory.HasSubgaussianMGF.integrable_mul_of_nonneg`, `ProbabilityTheory.HasSubgaussianMGF.abs_integral_mul_le_of_entropy_le`, `ProbabilityTheory.HasSubgaussianMGF.abs_covariance_le_of_entropy_le`: abstract sub-Gaussian covariance–entropy integrability and bounds.
- `MeasureTheory.Measure.LogSobolevInequality.integrable_sq_mul_sub_integral`, `MeasureTheory.Measure.LogSobolevInequality.integrable_sq_mul`, `MeasureTheory.Measure.LogSobolevInequality.integrable_sq_mul_sub_integral_of_lipschitz`, `MeasureTheory.Measure.LogSobolevInequality.integrable_sq_mul_of_lipschitz`: integrability of `f ^ 2 * (g - ∫ g)` and `f ^ 2 * g` under LSI.
- `MeasureTheory.Measure.LogSobolevInequality.abs_integral_sq_mul_sub_le_of_entropy_le`, `MeasureTheory.Measure.LogSobolevInequality.abs_covariance_sq_le_of_entropy_le`, `MeasureTheory.Measure.LogSobolevInequality.abs_integral_sq_mul_sub_le_lipschitz`, `MeasureTheory.Measure.LogSobolevInequality.abs_covariance_sq_le_lipschitz`: general entropy-input covariance–entropy inequalities under LSI.
- `MeasureTheory.Measure.LogSobolevInequality.abs_integral_sq_mul_sub_le_of_energy`, `MeasureTheory.Measure.LogSobolevInequality.abs_covariance_sq_le_of_energy`, `MeasureTheory.Measure.LogSobolevInequality.abs_integral_sq_mul_sub_le`, `MeasureTheory.Measure.LogSobolevInequality.abs_covariance_sq_le`, `MeasureTheory.Measure.LogSobolevInequality.abs_covariance_sq_le_of_energy_lipschitz`, `MeasureTheory.Measure.LogSobolevInequality.abs_covariance_sq_le_of_lipschitz`, `MeasureTheory.Measure.LogSobolevInequality.abs_covariance_sq_id_le_of_entropy_le`, `MeasureTheory.Measure.LogSobolevInequality.abs_covariance_sq_id_le_of_energy`, `MeasureTheory.Measure.LogSobolevInequality.abs_covariance_sq_id_le`: energy-form, smooth `C^∞`, Lipschitz, and 1D specializations.
- `MeasureTheory.Measure.covariance_add_one_sq_id_gaussianReal`, `MeasureTheory.Measure.covariance_exp_half_sq_id_gaussianReal`, `MeasureTheory.Measure.exists_gaussian_covariance_entropy_witness`, `MeasureTheory.Measure.exists_rademacher_covariance_gradient_counterexample`: non-vacuity, exact Gaussian sharpness, and Rademacher counterexample witnesses.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.CovarianceEntropy (Covariance-Entropy Inequalities under Logarithmic Sobolev Bounds). (15 declarations; Bobkov & Götze 1999; Otto & Villani 2000; Bobkov & Ledoux 2000)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.CovarianceEntropy (Covariance-Entropy Inequalities under Logarithmic Sobolev Bounds). (9 declarations; Bobkov & Götze 1999; Otto & Villani 2000; Bobkov & Ledoux 2000)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Bobkov & Götze 1999](https://doi.org/10.1006/jfan.1998.3326), *Exponential Integrability and Transportation Cost Related to Logarithmic Sobolev Inequalities*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*; [Bobkov & Ledoux 2000](https://doi.org/10.1007/pl00001645), *From Brunn-Minkowski to Brascamp-Lieb and to logarithmic Sobolev inequalities*


### Functional Entropy Calculus, Variational Duality, and Product Subadditivity

`PaperLib.Probability.LogSobolev.Entropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/Entropy.lean) · 45 public theorems · 2 definitions · 973 lines

This module develops the functional entropy calculus for `MeasureTheory.Measure.entropy` (`Ent_μ(g) = ∫ g log g dμ - (∫ g dμ) log (∫ g dμ)`) on general measurable spaces, bridging `TauCeti.MeasureTheory.Integral.Entropy` with Mathlib's Kullback–Leibler divergence `InformationTheory.klDiv` and `TauCeti`'s Donsker–Varadhan variational duality and finite product measure machinery:

1. **Algebraic and measure-preserving calculus**: almost-everywhere congruence, vanishing on constants and Dirac point masses, positive scalar homogeneity on arbitrary measures, measure rescaling under `ℝ≥0` scalar multiplication, and transport along `AEMeasurable` pushforwards and `MeasurePreserving` maps.
2. **Pointwise Bregman defect and Rothaus–Holley–Stroock variational formula**: the scalar entropy defect `MeasureTheory.entropyDefect t x = x * log x - x * log t - x + t`, its exact rescaled `InformationTheory.klFun` identity, strict convexity, and the infimum characterization `μ.entropy g = ⨅ t : Set.Ioi (0 : ℝ), ∫ x, entropyDefect t.1 (g x) ∂μ`, yielding nonnegativity and the almost-everywhere constancy characterization of zero entropy.
3. **Kullback–Leibler bridge and Donsker–Varadhan duality**: exact identification of `μ.entropy g` with `InformationTheory.klDiv` of the tilted density measure `μ.withDensity (ofReal ∘ g)` (both for unit-mean and general positive-mean densities), the dual variational inequality `∫ g u dμ - (∫ g dμ) log (∫ exp u dμ) ≤ μ.entropy g`, its unit-partition specialization, and the exact supremum representation over bounded measurable test functions.
4. **Binary chain rule, convexity, and finite product tensorization**: slice integrability via Jensen's inequality on `x ↦ x * log x`, the exact conditional chain rule `entropy_prod_eq_add` on `μ.prod ν`, convexity of functional entropy under marginal averaging `entropy_integral_prod_le`, binary subadditivity `entropy_prod_le`, and finite product subadditivity `entropy_pi_le` over `Measure.pi μ` for arbitrary finite index types and dependent coordinate spaces.
5. **Nontrivial probability-space witnesses**: explicit probability measures and observables on `Bool` witnessing both `0 < μ.entropy g` (`log 2`) and `μ.entropy g = 0` on a `[Nontrivial]` carrier.

**Main declarations**

- `MeasureTheory.Measure.entropy_congr_ae`, `MeasureTheory.Measure.entropy_const`, `MeasureTheory.Measure.entropy_function_const`, `MeasureTheory.Measure.entropy_dirac`, `MeasureTheory.Measure.entropy_const_mul`, `MeasureTheory.Measure.entropy_smul_measure`, `MeasureTheory.Measure.entropy_map_of_aestronglyMeasurable`, `MeasureTheory.MeasurePreserving.entropy_comp`: algebraic and functorial calculus of functional entropy.
- `MeasureTheory.entropyDefect`, `MeasureTheory.entropyDefect_def`, `MeasureTheory.entropyDefect_apply`, `MeasureTheory.entropyDefect_self`, `MeasureTheory.entropyDefect_zero_right`, `MeasureTheory.entropyDefect_eq_mul_klFun`, `MeasureTheory.entropyDefect_nonneg`, `MeasureTheory.entropyDefect_eq_zero_iff`, `MeasureTheory.continuous_entropyDefect`, `MeasureTheory.strictConvexOn_entropyDefect`, `MeasureTheory.convexOn_entropyDefect`: the scalar Bregman defect of `x ↦ x * log x` and its convexity and positivity properties.
- `MeasureTheory.Measure.integrable_entropyDefect`, `MeasureTheory.Measure.integral_entropyDefect_eq`, `MeasureTheory.Measure.entropy_le_integral_entropyDefect`, `MeasureTheory.Measure.entropy_eq_integral_entropyDefect`, `MeasureTheory.Measure.entropy_eq_integral_mul_klFun_of_pos`, `MeasureTheory.Measure.entropy_eq_integral_entropyDefect_of_pos`, `MeasureTheory.Measure.entropy_eq_iInf_integral_entropyDefect`, `MeasureTheory.Measure.entropy_nonneg`, `MeasureTheory.Measure.entropy_eq_zero_iff_ae_eq_integral`: Rothaus–Holley–Stroock variational characterization, nonnegativity, and zero-entropy rigidity.
- `MeasureTheory.Measure.klDiv_withDensity_eq_ofReal_entropy`, `MeasureTheory.Measure.ofReal_entropy_eq_mul_klDiv_withDensity`, `MeasureTheory.Measure.integral_mul_sub_mul_log_integral_exp_le_entropy`, `MeasureTheory.Measure.integral_mul_le_entropy_of_integral_exp_le_one`, `MeasureTheory.Measure.ofReal_entropy_eq_iSup_bounded_measurable`: Kullback–Leibler density identification and Donsker–Varadhan dual variational formula.
- `MeasureTheory.Measure.integrable_mul_log_integral_prod_right`, `MeasureTheory.Measure.integrable_entropy_prod_right`, `MeasureTheory.Measure.integrable_entropy_prod_left`, `MeasureTheory.Measure.entropy_prod_eq_add`, `MeasureTheory.Measure.entropy_integral_prod_le`, `MeasureTheory.Measure.entropy_prod_le`, `MeasureTheory.Measure.integrable_entropy_update_pi`, `MeasureTheory.Measure.entropy_pi_le`: binary chain rule, marginal convexity, binary subadditivity, and finite product subadditivity (tensorization) on `Measure.pi`.
- `MeasureTheory.Measure.fairCoinBool`, `MeasureTheory.Measure.fairCoinBool_def`, `MeasureTheory.Measure.fairCoinBool_apply`, `MeasureTheory.Measure.entropy_fairCoinBool_two_ite`, `MeasureTheory.Measure.entropy_fairCoinBool_pos`, `MeasureTheory.Measure.exists_entropy_pos_and_eq_zero`: `[Nontrivial]` probability-space witnesses for strictly positive and vanishing functional entropy.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Entropy (Functional Entropy Calculus, Variational Duality, and Product Subadditivity). (15 declarations; Gross 1975; Carlen 1991)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Entropy (Functional Entropy Calculus, Variational Duality, and Product Subadditivity). (15 declarations; Gross 1975; Carlen 1991)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Entropy (Functional Entropy Calculus, Variational Duality, and Product Subadditivity). (15 declarations; Gross 1975; Carlen 1991)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Carlen 1991](https://doi.org/10.1016/0022-1236(91)90155-x), *Superadditivity of Fisher's information and logarithmic Sobolev inequalities*


### Even Gaussian Poincaré Inequality

`PaperLib.Probability.LogSobolev.EvenPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/EvenPoincare.lean) · 3 public theorems · 2 definitions · 591 lines

This module establishes the sharp factor-`1 / 2` Poincaré inequality for even functions under the standard Gaussian law on any finite-dimensional real inner product space `E`:

1. **Multivariate Hermite expansion proof (smooth bounded case)**: for any `C¹` bounded even function `f : E → ℝ` (`∀ x, f (-x) = f x`) with bounded Fréchet derivative, every odd-degree multivariate Hermite coefficient vanishes and coordinatewise Gaussian integration by parts gives `(∂_i g)̂(a) = √(a_i + 1) · ĝ(a + e_i)`. Hence every nonzero term in Parseval's identity has total degree `∑ i, a i ≥ 2`, yielding `variance f (stdGaussian E) ≤ (1 / 2) * ∫ x, ‖fderiv ℝ f x‖ ^ 2 ∂stdGaussian E`.
2. **Even Lipschitz case**: symmetrized smooth approximation `(g_n x + g_n (-x)) / 2` composed with an odd `1`-Lipschitz smooth saturation extends the bound to every even `K`-Lipschitz function `f : E → ℝ`, giving `variance f (stdGaussian E) ≤ (1 / 2) * (K : ℝ) ^ 2`.
3. **Sharpness witness**: `f x = x ^ 2` attains equality under `gaussianReal 0 1`, with `Var(X²) = 2 = (1 / 2) * E[(2 X)²]`.

**Main declarations**

- `ProbabilityTheory.variance_le_half_integral_fderiv_sq_of_even_stdGaussian`: sharp even Gaussian Poincaré inequality for `C¹` bounded even functions with bounded Fréchet derivative.
- `ProbabilityTheory.variance_le_half_sq_of_even_lipschitzWith_stdGaussian`: sharp even Gaussian Poincaré variance bound `(1 / 2) * K ^ 2` for even `K`-Lipschitz functions.
- `ProbabilityTheory.variance_sq_eq_half_integral_deriv_sq_gaussianReal`: sharpness witness `f x = x ^ 2` attaining `2 = (1 / 2) * 4`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.EvenPoincare (Even Gaussian Poincaré Inequality). (3 declarations; Gross 1975; Nelson 1973; Bakry & Émery 1985)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Nelson 1973](https://doi.org/10.1016/0022-1236(73)90025-6), *The free Markoff field*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*


### Gross's Gaussian Logarithmic Sobolev Inequality and Sharp Gaussian Concentration

`PaperLib.Probability.LogSobolev.Gaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/Gaussian.lean) · 21 public theorems · 3 definitions · 1,141 lines

This module proves Gross's Gaussian logarithmic Sobolev inequality on `ℝ` and on arbitrary finite-dimensional real inner product spaces, derives sharp dimension-free Gaussian Lipschitz concentration and Talagrand's `T₁` transport-entropy inequality, and proves exponential entropy decay along the Mehler semigroup:

1. **Rotation interpolation and 1D Gaussian Fisher-information bound**: for bounded smooth `h : ℝ → ℝ` with `ε ^ 2 ≤ h` (`0 < ε`) and bounded `h', h''`, the rotation family `Q_θ h(x) = ∫ h(cos θ * x + sin θ * y) dγ(y)` satisfies `d/dθ ∫ Q_θ h log (Q_θ h) dγ = -sin θ cos θ ∫ (Q_θ h')² / (Q_θ h) dγ` and yields `Ent_γ(h) ≤ (1 / 2) ∫ (h')² / h dγ`.
2. **Gross's Gaussian logarithmic Sobolev inequality (1D, multivariate, general covariance)**: three-stage approximation (`h_ε = u² + ε²`, compactly supported cutoffs, smooth saturation) proves `(gaussianReal 0 1).LogSobolevInequality 1`, hence `(gaussianReal m v).LogSobolevInequality C ↔ (v : ℝ) ≤ C` and `logSobolevConstant (gaussianReal m v) = v`. Hilbert product tensorization and isometric transport yield `(stdGaussian E).LogSobolevInequality 1`, exact constant `1` when `Nontrivial E`, and `(multivariateGaussian m S).LogSobolevInequality ‖S‖` for `S.PosSemidef`.
3. **Mehler entropy decay and sharp Gaussian Lipschitz concentration**: reparametrizing `θ(t) = arccos (exp (-t))` gives `Ent_γ(mehler t h) ≤ exp (-2 * t) * Ent_γ(h)`. Combining Gross's theorem with `Herbst.lean` yields variance proxy `K²`, sharp one- and two-sided tails for `stdGaussian E` and `Measure.pi (gaussianReal 0 1)`, and Talagrand's `T₁(1)` inequality.
4. **Sharpness witness**: `f x = exp (x / 2)` attains exact equality in Gross's Gaussian LSI (`C = 1`). (For the sharp factor-`1 / 2` even Gaussian Poincaré inequality, see `PaperLib.Probability.LogSobolev.EvenPoincare`.)

**Main declarations**

- `ProbabilityTheory.hasDerivAt_integral_rotInterp_mul_log`, `ProbabilityTheory.entropy_le_half_integral_deriv_sq_div_gaussianReal`: rotation interpolation entropy dissipation and Gaussian Fisher-information bound.
- `ProbabilityTheory.logSobolevInequality_gaussianReal_zero_one`, `ProbabilityTheory.logSobolevInequality_gaussianReal_zero_one_iff`, `ProbabilityTheory.logSobolevConstant_gaussianReal_zero_one`, `ProbabilityTheory.logSobolevInequality_gaussianReal`, `ProbabilityTheory.logSobolevInequality_gaussianReal_iff`, `ProbabilityTheory.logSobolevConstant_gaussianReal`: 1D Gross Gaussian LSI and optimal constants.
- `ProbabilityTheory.logSobolevInequality_stdGaussian`, `ProbabilityTheory.logSobolevInequality_stdGaussian_iff`, `ProbabilityTheory.logSobolevConstant_stdGaussian`, `ProbabilityTheory.logSobolevInequality_multivariateGaussian`: multivariate Gross LSI.
- `ProbabilityTheory.entropy_mehler_le_gaussianReal`: exponential Mehler entropy decay.
- `ProbabilityTheory.hasSubgaussianMGF_stdGaussian_sub_integral_of_lipschitzWith`, `ProbabilityTheory.measureReal_stdGaussian_sub_integral_ge_le_of_lipschitzWith`, `ProbabilityTheory.measureReal_stdGaussian_abs_sub_integral_ge_le_of_lipschitzWith`, `ProbabilityTheory.hasSubgaussianMGF_pi_gaussianReal_sub_integral_of_lipschitzWith`, `ProbabilityTheory.measureReal_pi_gaussianReal_sub_integral_ge_le_of_lipschitzWith`, `ProbabilityTheory.measureReal_pi_gaussianReal_abs_sub_integral_ge_le_of_lipschitzWith`, `ProbabilityTheory.hasTransportEntropy_stdGaussian`: sharp Gaussian concentration and `T₁(1)`.
- `ProbabilityTheory.exists_gaussian_lsi_sharpness_witness`: non-vacuity and sharpness witness.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Gaussian (Gross's Gaussian Logarithmic Sobolev Inequality and Sharp Gaussian Concentration). (15 declarations; Gross 1975; Nelson 1973; Bakry & Émery 1985)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Gaussian (Gross's Gaussian Logarithmic Sobolev Inequality and Sharp Gaussian Concentration). (6 declarations; Gross 1975; Nelson 1973; Bakry & Émery 1985)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Nelson 1973](https://doi.org/10.1016/0022-1236(73)90025-6), *The free Markoff field*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*


### Latent Gaussian Disintegration and Log-Laplace Strong Convexity

`PaperLib.Probability.LogSobolev.GaussianConvolutionDisintegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/GaussianConvolutionDisintegration.lean) · 13 public theorems · 2 definitions · 1,381 lines

Flags: 1 formalization caveat

This module develops the one-dimensional tilted partition-function calculus, uniform Gaussian dominators, log-Laplace strong convexity, and latent Gaussian disintegration identities for quadratic-plus-tail-tilted Gibbs measures on `EuclideanSpace ℝ (Fin d)` under standard Lean axioms:

1. **One-dimensional Gaussian-convolution tilt & partition function** (`MeasureTheory.Measure.gaussianConvolutionTilt1D`, `MeasureTheory.Measure.gaussianConvolutionPartition1D`): defines `x ↦ u_j x - (a_eff / 2) * x ^ 2 + (b_j + t / τSq) * x` and its integral `Z_j(t)`, together with uniform Gaussian tail dominators (`exists_gaussian_dominator_tilt1D`), positivity (`gaussianConvolutionPartition1D_pos`), differentiation under the integral sign (`hasDerivAt_gaussianConvolutionPartition1D`), and `C²` regularity (`contDiff_gaussianConvolutionPartition1D`).
2. **Log-Laplace strong convexity** (`MeasureTheory.Measure.strongConvexOn_quad_sub_log_gaussianConvolutionPartition1D`, `MeasureTheory.Measure.isStronglyConvexOn_latentGaussianPotential`, `MeasureTheory.Measure.integrable_exp_neg_latentGaussianPotential`): proves that under the univariate spectral-gap condition `(2 / c₀) * exp (8 r₀² (c₀ + C)² / (π c₀)) ≤ (1 - η) τSq`, `t ↦ (1 / (2 * τSq)) * t ^ 2 - log Z_j(t)` is `(η / τSq)`-strongly convex, and hence the joint latent potential `V_lat` on `Fin d → ℝ` is `(η / τSq)`-strongly convex with integrable Boltzmann weight `exp (-V_lat)`.
3. **Latent Gaussian disintegration** (`MeasureTheory.Measure.lintegral_tilted_quadForm_add_tailTilt_eq`, `MeasureTheory.Measure.integral_tilted_quadForm_add_tailTilt_eq`): disintegrates the joint quadratic-plus-tail-tilted measure on `EuclideanSpace ℝ (Fin d)` into a mixture of product one-dimensional tilts against the latent Gibbs measure on `Fin d → ℝ`.

**Main declarations**

- `MeasureTheory.Measure.gaussianConvolutionTilt1D` (`_def`, `_apply`), `MeasureTheory.Measure.gaussianConvolutionPartition1D` (`_def`, `_apply`).
- `MeasureTheory.Measure.exists_gaussian_dominator_tilt1D`, `MeasureTheory.Measure.gaussianConvolutionPartition1D_pos`, `MeasureTheory.Measure.hasDerivAt_gaussianConvolutionPartition1D`, `MeasureTheory.Measure.contDiff_gaussianConvolutionPartition1D`.
- `MeasureTheory.Measure.strongConvexOn_quad_sub_log_gaussianConvolutionPartition1D`, `MeasureTheory.Measure.isStronglyConvexOn_latentGaussianPotential`, `MeasureTheory.Measure.integrable_exp_neg_latentGaussianPotential`.
- `MeasureTheory.Measure.lintegral_tilted_quadForm_add_tailTilt_eq`, `MeasureTheory.Measure.integral_tilted_quadForm_add_tailTilt_eq`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.GaussianConvolutionDisintegration (Latent Gaussian Disintegration and Log-Laplace Strong Convexity). (13 declarations; Bauerschmidt & Bodineau 2019; Bakry & Émery 1985; Gross 1975)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Bauerschmidt & Bodineau 2019](https://doi.org/10.1016/j.jfa.2019.01.007), *A very simple proof of the LSI for high temperature spin systems*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*


### Linearly Tilted Product Measures, Conditional Tilts, and Latent Gradient Bounds

`PaperLib.Probability.LogSobolev.GaussianConvolutionLatent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/GaussianConvolutionLatent.lean) · 17 public theorems · 6 definitions · 828 lines

Flags: 1 formalization caveat

This module develops integrability, probability normalization, tensorized logarithmic Sobolev inequalities, differentiability under the integral sign, and Ledoux covariance–entropy gradient bounds for exponentially tilted product measures on finite-dimensional Euclidean spaces under standard Lean axioms:

1. **Integrability and normalization for quadratic plus tail-tilted Gibbs weights**: `PaperLib.ProbabilityTheory.integrable_exp_quadForm_add_tailTilt` and `PaperLib.ProbabilityTheory.isProbabilityMeasure_tilted_quadForm_add_tailTilt` (requiring only `A.PosSemidef` and `γ < c₀`), together with the spectral-gap implication `PaperLib.ProbabilityTheory.tauSq_inv_lt_half_c0_of_spectral_gap`.
2. **General linearly tilted product measures (`linearTiltedProduct`)**: `PaperLib.ProbabilityTheory.linearTiltedProduct1D`, `PaperLib.ProbabilityTheory.linearTiltedProduct`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_linearTiltedProduct`, `PaperLib.ProbabilityTheory.entropy_sq_linearTiltedProduct_le`, `PaperLib.ProbabilityTheory.contDiff1_and_fderiv_linearTiltedProduct_integral`, and `PaperLib.ProbabilityTheory.sqGradNorm_linearTiltedProduct_sq_integral_le` establish tensorized `C¹` LSI from an abstract coordinate LSI constant `C_LSI`, parametric `C¹` differentiability with covariance derivatives, and the pointwise Ledoux squared-gradient bound.
3. **Gaussian-convolution conditional product specializations**: `PaperLib.ProbabilityTheory.gaussianConvolutionCond1D`, `PaperLib.ProbabilityTheory.gaussianConvolutionCondProduct`, `PaperLib.ProbabilityTheory.gaussianConvolutionTailConst`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_gaussianConvolutionCondProduct`, `PaperLib.ProbabilityTheory.entropy_sq_gaussianConvolutionCondProduct_le`, `PaperLib.ProbabilityTheory.contDiff1_and_fderiv_gaussianConvolutionCondProduct_integral`, and `PaperLib.ProbabilityTheory.sqGradNorm_gaussianConvolutionCondProduct_sq_integral_le` obtain the Bauerschmidt–Bodineau conditional product bounds as corollaries of the general theory.

**Main declarations**

- `PaperLib.ProbabilityTheory.integrable_exp_quadForm_add_tailTilt`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_tilted_quadForm_add_tailTilt`, `PaperLib.ProbabilityTheory.tauSq_inv_lt_half_c0_of_spectral_gap`.
- `PaperLib.ProbabilityTheory.linearTiltedProduct1D` (`_def`, `_apply`), `PaperLib.ProbabilityTheory.linearTiltedProduct` (`_def`, `_apply`), `PaperLib.ProbabilityTheory.isProbabilityMeasure_linearTiltedProduct`, `PaperLib.ProbabilityTheory.entropy_sq_linearTiltedProduct_le`, `PaperLib.ProbabilityTheory.contDiff1_and_fderiv_linearTiltedProduct_integral`, `PaperLib.ProbabilityTheory.sqGradNorm_linearTiltedProduct_sq_integral_le`.
- `PaperLib.ProbabilityTheory.gaussianConvolutionCond1D` (`_def`, `_apply`), `PaperLib.ProbabilityTheory.gaussianConvolutionCondProduct` (`_def`, `_apply`), `PaperLib.ProbabilityTheory.gaussianConvolutionTailConst` (`_def`, `_apply`), `PaperLib.ProbabilityTheory.isProbabilityMeasure_gaussianConvolutionCondProduct`, `PaperLib.ProbabilityTheory.entropy_sq_gaussianConvolutionCondProduct_le`, `PaperLib.ProbabilityTheory.contDiff1_and_fderiv_gaussianConvolutionCondProduct_integral`, `PaperLib.ProbabilityTheory.sqGradNorm_gaussianConvolutionCondProduct_sq_integral_le`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.GaussianConvolutionLatent (Linearly Tilted Product Measures, Conditional Tilts, and Latent Gradient Bounds). (21 declarations; Bauerschmidt & Bodineau 2019; Bakry & Émery 1985; Gross 1975)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Bauerschmidt & Bodineau 2019](https://doi.org/10.1016/j.jfa.2019.01.007), *A very simple proof of the LSI for high temperature spin systems*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*


### The Herbst Argument, Sub-Gaussian Tails, and Transportation–Entropy Inequalities

`PaperLib.Probability.LogSobolev.Herbst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/Herbst.lean) · 19 public theorems · 4 definitions · 953 lines

This module formalizes the Herbst differential-inequality method for probability measures satisfying a logarithmic Sobolev inequality (`MeasureTheory.Measure.LogSobolevInequality`), establishing global exponential integrability, centered sub-Gaussian moment-generating function bounds, and Gaussian-type concentration tails, together with the Otto–Villani / Bobkov–Götze deduction of Marton's `L¹` transportation–entropy inequality (`InformationTheory.HasTransportEntropy`).

**Main declarations**

- `MeasureTheory.Measure.LogSobolevInequality` `.hasSubgaussianMGF_sub_integral_of_bdd_of_norm_fderiv_le`
- `MeasureTheory.Measure.LogSobolevInequality.integrable_exp_mul_of_norm_fderiv_le`, `MeasureTheory.Measure.LogSobolevInequality.integrable_of_norm_fderiv_le`, `MeasureTheory.Measure.LogSobolevInequality.hasSubgaussianMGF_sub_integral_of_norm_fderiv_le`, `MeasureTheory.Measure.LogSobolevInequality.measureReal_sub_integral_ge_le_of_norm_fderiv_le`, `MeasureTheory.Measure.LogSobolevInequality.measureReal_abs_sub_integral_ge_le_of_norm_fderiv_le`
- `MeasureTheory.Measure.LogSobolevInequality.integrable_exp_mul_of_lipschitzWith`, `MeasureTheory.Measure.LogSobolevInequality.integrable_of_lipschitzWith`, `MeasureTheory.Measure.LogSobolevInequality.hasSubgaussianMGF_sub_integral_of_lipschitzWith`, `MeasureTheory.Measure.LogSobolevInequality.measureReal_sub_integral_ge_le_of_lipschitzWith`, `MeasureTheory.Measure.LogSobolevInequality.measureReal_abs_sub_integral_ge_le_of_lipschitzWith`
- `MeasureTheory.Measure.LogSobolevInequality.hasTransportEntropy`, `MeasureTheory.Measure.LogSobolevInequality.wassersteinEDist_sq_le_klDiv`, `MeasureTheory.Measure.LogSobolevInequality.wassersteinEDist_sq_le_klDiv_of_pos`
- `MeasureTheory.Measure.logSobolevInequality_dirac_zero`, `MeasureTheory.Measure.logSobolevInequality_dirac`, `MeasureTheory.Measure.not_poincareInequality_rademacherMeasure`, `MeasureTheory.Measure.not_logSobolevInequality_rademacherMeasure`, `MeasureTheory.Measure.exists_hasTransportEntropy_and_not_poincareInequality`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Herbst (The Herbst Argument, Sub-Gaussian Tails, and Transportation-Entropy Inequalities). (15 declarations; Bobkov & Götze 1999; Otto & Villani 2000; Bobkov & Ledoux 2000)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Herbst (The Herbst Argument, Sub-Gaussian Tails, and Transportation-Entropy Inequalities). (4 declarations; Bobkov & Götze 1999; Otto & Villani 2000; Bobkov & Ledoux 2000)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Bobkov & Götze 1999](https://doi.org/10.1006/jfan.1998.3326), *Exponential Integrability and Transportation Cost Related to Logarithmic Sobolev Inequalities*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*; [Bobkov & Ledoux 2000](https://doi.org/10.1007/pl00001645), *From Brunn-Minkowski to Brascamp-Lieb and to logarithmic Sobolev inequalities*


### Rothaus Linearization, Holley–Stroock Perturbations, and Otto–Reznikoff Diagonal Dominance

`PaperLib.Probability.LogSobolev.HolleyStroock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/HolleyStroock.lean) · 27 public theorems · 3 definitions · 1,437 lines

This module establishes three foundational structural tools for logarithmic Sobolev inequalities on real normed spaces and general measurable spaces:

1. **Smooth saturation and Rothaus linearization**: using a smooth odd `1`-Lipschitz saturation family `ψ_n` and a third-order Taylor expansion of `(1 + r) ^ 2 * log ((1 + r) ^ 2)` on `[-1 / 2, 1 / 2]`, every probability measure satisfying `LogSobolevInequality μ C` (`C : ℝ`) satisfies `PoincareInequality μ C`, hence `poincareConstant μ ≤ logSobolevConstant μ`, covariance bounds on Hilbert spaces, and `variance f μ ≤ C * K ^ 2` for `K`-Lipschitz observables on finite-dimensional Borel normed spaces.
2. **Holley–Stroock bounded perturbation theorem**: for Mathlib's canonical Gibbs-tilted probability measure `μ.tilted V` with `∀ᵐ x ∂μ, V x ∈ Set.Icc a b`, the Rothaus–Holley–Stroock variational characterization of functional entropy (`entropy_eq_iInf_integral_entropyDefect`) gives `(μ.tilted V).entropy g ≤ (Real.exp b / Z) * μ.entropy g ≤ Real.exp (b - a) * μ.entropy g` and `variance f (μ.tilted V) ≤ Real.exp (b - a) * variance f μ`. Canceling the partition function `Z` against the reverse Dirichlet-energy bound yields `LogSobolevInequality` and `PoincareInequality` with factor `Real.exp (b - a)`.
3. **Otto–Reznikoff diagonal dominance and conditional Gibbs factorization**: via Gershgorin row-sum PSD dominance (`Matrix.posSemidef_diagonal_sub_of_rowSum_le`), symmetric matrices with `∀ i, d i + ∑ j ≠ i, |A i j| ≤ A i i` satisfy `(A - Matrix.diagonal d).PosSemidef` (and `c • 1 ≤ A` when `d = fun _ ↦ c`). For mean-field Hamiltonians `H x = ∑ i, V (x i) + (1 / (2 * N)) * ∑ i, ∑ j, W (x i) (x j)` with symmetric pair interaction `W`, isolating site `i` in `H (Function.update x i y)` yields a `y`-independent remainder canceled by `tilted_add_const`, giving uniform-in-`N` single-site conditional LSI bounds and explicit high-temperature and weak-interaction diagonal-dominance margins.
4. **Domain-authentic `[Nontrivial]` witnesses**: on `ℝ`, `(gaussianReal 0 1).tilted Real.cos` satisfies `LogSobolevInequality` with `Real.exp 2`, while `bernoulliMeasure 1 0 p` (`0 < p < 1`) satisfies no `LogSobolevInequality C` for any `C : ℝ`.

**Main declarations**

- `MeasureTheory.Measure.LogSobolevInequality.toPoincareInequality`, `MeasureTheory.Measure.LogSobolevInequality.covarianceBilin_self_le`, `MeasureTheory.Measure.LogSobolevInequality.variance_le_of_lipschitzWith`, `MeasureTheory.Measure.poincareConstant_le_logSobolevConstant`: Rothaus linearization and consequences.
- `MeasureTheory.Measure.tilted_add_const`, `MeasureTheory.Measure.tilted_const_add`, `MeasureTheory.Measure.entropy_tilted_le_div`, `MeasureTheory.Measure.entropy_tilted_le`, `MeasureTheory.Measure.variance_tilted_le_div`, `MeasureTheory.Measure.variance_tilted_le`, `MeasureTheory.Measure.LogSobolevInequality.tilted`, `MeasureTheory.Measure.PoincareInequality.tilted`, `MeasureTheory.Measure.logSobolevConstant_tilted_le`, `MeasureTheory.Measure.poincareConstant_tilted_le`: Holley–Stroock perturbation theory.
- `Matrix.IsHermitian.posSemidef_sub_diagonal_of_rowSum_le`, `Matrix.IsHermitian.posSemidef_sub_smul_one_of_rowSum_le`, `Matrix.IsHermitian.le_dotProduct_mulVec_of_rowSum_le`, `MeasureTheory.Measure.meanFieldHamiltonian_update_eq`, `MeasureTheory.Measure.tilted_meanFieldHamiltonian_update`, `MeasureTheory.Measure.LogSobolevInequality.tilted_meanField_update`, `MeasureTheory.Measure.LogSobolevInequality.tilted_meanField_update_weak`, `MeasureTheory.Measure.exists_pos_of_exp_neg_mul_sub_mul_pos`, `MeasureTheory.Measure.uniform_diagonalDominance_highTemp`, `MeasureTheory.Measure.uniform_diagonalDominance_weakInteraction`: Otto–Reznikoff spectral margin and uniform-in-`N` positivity bounds.
- `ProbabilityTheory.logSobolevInequality_tilted_cos_gaussianReal`, `MeasureTheory.Measure.not_logSobolevInequality_bernoulliMeasure`, `MeasureTheory.Measure.exists_nontrivial_tilted_logSobolevInequality_and_not`: `[Nontrivial]` witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.HolleyStroock (Rothaus Linearization, Holley-Stroock Perturbations, and Otto-Reznikoff Diagonal Dominance). (15 declarations; Holley & Stroock 1987; Rothaus 1981; Otto & Reznikoff 2006)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.HolleyStroock (Rothaus Linearization, Holley-Stroock Perturbations, and Otto-Reznikoff Diagonal Dominance). (12 declarations; Holley & Stroock 1987; Rothaus 1981; Otto & Reznikoff 2006)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Holley & Stroock 1987](https://doi.org/10.1007/bf01011161), *Logarithmic Sobolev inequalities and stochastic Ising models*; [Rothaus 1981](https://doi.org/10.1016/0022-1236(81)90049-5), *Diffusion on compact Riemannian manifolds and logarithmic Sobolev inequalities*; [Otto & Reznikoff 2006](https://doi.org/10.1016/j.jfa.2006.10.002), *A new criterion for the logarithmic Sobolev inequality and two applications*


### Compact-Support Reduction and Hubbard–Stratonovich Gaussian Convolution

`PaperLib.Probability.LogSobolev.HubbardStratonovich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/HubbardStratonovich.lean) · 6 public theorems · 3 definitions · 700 lines

This module provides two foundational building blocks for Gaussian-convolution logarithmic Sobolev inequalities on finite-dimensional Euclidean spaces under standard Lean axioms:

1. **Compact-support `C¹` reduction** (`MeasureTheory.Measure.entropy_sq_le_of_compactSupport_contDiff1`): smooth radial truncation reduces Euclidean `C¹` logarithmic Sobolev inequalities on `EuclideanSpace ℝ (Fin d)` to compactly supported `C¹` test functions via dominated convergence.
2. **Matrix Loewner bounds and Hubbard–Stratonovich Gaussian convolution identity** (`MeasureTheory.Measure.exp_neg_half_quadForm_eq_const_mul_integral`): for any real symmetric matrix `A` satisfying `α₀ • 1 ≤ A ≤ (τSq + β₀)⁻¹ • 1` (`α₀, τSq, β₀ > 0`), the shifted inverse `B := A⁻¹ - τSq • 1` is Hermitian positive definite with `β₀ • 1 ≤ B`, and `exp (-(1 / 2) * θᵀ A θ)` factors as a positive constant multiple of `∫ exp (-(1 / (2 * τSq)) * ‖θ - φ‖ ^ 2 - (1 / 2) * φᵀ B⁻¹ φ) dφ`.

**Main declarations**

- `MeasureTheory.Measure.entropy_sq_le_of_compactSupport_contDiff1`: compact-support `C¹` reduction.
- `Matrix.IsHermitian.isHermitian_inv_sub_smul_one`, `Matrix.IsHermitian.smul_one_le_inv_sub_smul_one`, `Matrix.IsHermitian.posDef_inv_sub_smul_one`, `Matrix.IsHermitian.posDef_inv_inv_sub_smul_one`: Loewner and positive-definiteness bounds for `A⁻¹ - τSq • 1`.
- `MeasureTheory.Measure.exp_neg_half_quadForm_eq_const_mul_integral`: Hubbard–Stratonovich Gaussian convolution identity.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.HubbardStratonovich (Compact-Support Reduction and Hubbard-Stratonovich Gaussian Convolution). (6 declarations; Bauerschmidt & Bodineau 2019; Bakry & Émery 1985; Gross 1975)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Bauerschmidt & Bodineau 2019](https://doi.org/10.1016/j.jfa.2019.01.007), *A very simple proof of the LSI for high temperature spin systems*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*


### Nelson's Gaussian Hypercontractivity and Spherical Harmonic Reverse Hölder Inequality

`PaperLib.Probability.LogSobolev.Hypercontractivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/Hypercontractivity.lean) · 19 public theorems · 4 definitions · 1,478 lines

Flags: 1 formalization caveat

We develop the multivariate Ornstein–Uhlenbeck (Mehler) semigroup `stdGaussianMehler`, prove Nelson's Gaussian hypercontractivity via Gross's differential inequality (`entropy_le_half_integral_deriv_sq_div_gaussianReal`) and Minkowski tensorization (`TauCeti.lintegral_Lp_lintegral_le`), prove that harmonic polynomials are eigenfunctions of `stdGaussianMehler`, and derive Duoandikoetxea's sharp reverse Hölder inequality `(q - 1) ^ (k / 2)` for spherical harmonics (`2 ≤ q`).

**Main declarations**

- `ProbabilityTheory.stdGaussianMehler`, `ProbabilityTheory.stdGaussianMehler_def`, `ProbabilityTheory.stdGaussianMehler_zero`, `ProbabilityTheory.stdGaussianMehler_const`, `ProbabilityTheory.stdGaussianMehler_nonneg`, `ProbabilityTheory.stdGaussianMehler_add`, `ProbabilityTheory.stdGaussianMehler_const_mul`, `ProbabilityTheory.stdGaussianMehler_map_linearIsometryEquiv`, `ProbabilityTheory.stdGaussianMehler_real_eq_mehler`
- `ProbabilityTheory.hypercontractivity_mehler_gaussianReal_zero_one`, `ProbabilityTheory.lintegral_hypercontractivity_stdGaussian`, `ProbabilityTheory.hypercontractivity_stdGaussian`, `ProbabilityTheory.hypercontractivity_stdGaussian_mvPolynomial`
- `ProbabilityTheory.integral_eval_add_smul_stdGaussian_eq_of_laplacian_eq_zero`, `ProbabilityTheory.stdGaussianMehler_eval_of_mem_harmonicSubmodule`
- `ProbabilityTheory.integral_abs_eval_rpow_stdGaussian_eq_mul_uniformSphereMeasure`, `ProbabilityTheory.sphericalHarmonic_lq_le_rpow_mul_l2`, `ProbabilityTheory.sphericalHarmonic_l4_le_three_rpow_mul_l2`
- `ProbabilityTheory.exists_hypercontractivity_witness`, `ProbabilityTheory.exists_sphericalHarmonic_reverseHolder_witness`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Hypercontractivity (Nelson's Gaussian Hypercontractivity and Spherical Harmonic Reverse Hölder Inequality). (15 declarations; Gross 1975; Nelson 1973; Bakry & Émery 1985)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Hypercontractivity (Nelson's Gaussian Hypercontractivity and Spherical Harmonic Reverse Hölder Inequality). (4 declarations; Gross 1975; Nelson 1973; Bakry & Émery 1985)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Nelson 1973](https://doi.org/10.1016/0022-1236(73)90025-6), *The free Markoff field*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*


### Interchange Process Dirichlet Form and Modified Logarithmic Sobolev Inequality

`PaperLib.Probability.LogSobolev.Interchange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/Interchange.lean) · 30 public theorems · 10 definitions · 1,442 lines

Flags: 4 formalization caveats

This module develops the discrete interchange process on the symmetric group $\mathfrak{S}_n = \mathrm{Perm}(\mathrm{Fin}\,n)$ equipped with its uniform probability measure `Equiv.Perm.uniformMeasure (Fin n)`:

1. **Interchange transition matrix, generator, and Dirichlet form**: the reversible stochastic transition matrix `Equiv.Perm.interchangeTransitionMatrix`, the generator `Equiv.Perm.interchangeGenerator` ($L f(\sigma) = (P f)(\sigma) - f(\sigma) = \frac{1}{n(n-1)} \sum_{i,j} (f(\sigma \tau_{ij}) - f(\sigma))$), the symmetric Dirichlet form `Equiv.Perm.interchangeDirichletForm` ($\mathcal{E}_{\mathfrak{S}_n}(f, g) = \frac{1}{2n(n-1)} \mathbb{E}\sum_{i,j} (f(\sigma \tau_{ij}) - f(\sigma))(g(\sigma \tau_{ij}) - g(\sigma))$), its identification with the canonical Markov-chain `Matrix.dirichletForm` / `Matrix.dirichletEnergy`, upper-triangular simplification, and the positive-part reversibility identity for monotone pairs (`interchangeDirichletForm_eq_posPart_of_antitone` / `monotone`).
2. **Joint convexity of the symmetric logarithmic divergence**: $\Phi(u, v) = (u - v)(\log u - \log v) = \mathrm{entropyDefect}\,u\,v + \mathrm{entropyDefect}\,v\,u$ on $(0, \infty)^2$, proved without calculus via Fenchel duality for `MeasureTheory.entropyDefect` (`entropyDefect_weighted_sum_le`).
3. **Modified logarithmic Sobolev inequality for the interchange process**: For $n \ge 2$ and every strictly positive observable $f : \mathrm{Perm}(\mathrm{Fin}\,n) \to \mathbb{R}$, $\frac{1}{n - 1} \mathrm{Ent}_{\pi_n}(f) \le \mathcal{E}_{\mathfrak{S}_n}(f, \log f)$ (Gao–Quastel / Bobkov–Tetali). Proved unconditionally under standard Lean axioms by induction on $n$ via coordinatewise conditioning on $\sigma(r) = k$, the fiber equivalence $\mathrm{Perm}(\mathrm{Fin}\,(n - 1)) \simeq \{\sigma : \sigma(r) = k\}$, marginal entropy domination via concavity of $\log$, and the transposition bijection $\sigma \mapsto \sigma \tau_{r, \sigma^{-1}(l)}$ between fibers.
4. **Edge cases and concrete witness**: vanishing statements for $n = 0, 1$, explicit exponential-tilt corollary (`entropy_exp_le_interchange_posPart`), and a nontrivial verified instance on `Equiv.Perm (Fin 3)` with strict positivity on both sides.

**Main declarations**

- `Equiv.Perm.interchangeTransitionMatrix`, `Equiv.Perm.interchangeTransitionMatrix_apply`, `Equiv.Perm.isStochasticMatrix_interchangeTransitionMatrix`, `Equiv.Perm.isReversibleMeasure_interchangeTransitionMatrix`
- `Equiv.Perm.interchangeGenerator`, `Equiv.Perm.interchangeGenerator_def`, `Equiv.Perm.interchangeGenerator_eq_mulVec_sub`, `Equiv.Perm.interchangeGenerator_eq_sum_lt`
- `Equiv.Perm.interchangeDirichletForm`, `Equiv.Perm.interchangeDirichletForm_def`, `Equiv.Perm.interchangeDirichletForm_eq_matrix_dirichletForm`, `Equiv.Perm.interchangeDirichletForm_self_eq_matrix_dirichletEnergy`, `Equiv.Perm.interchangeDirichletForm_comm`, `Equiv.Perm.interchangeDirichletForm_eq_sum_lt`, `Equiv.Perm.interchangeDirichletForm_eq_neg_integral_mul_generator`, `Equiv.Perm.interchangeDirichletForm_eq_posPart_of_antitone`, `Equiv.Perm.interchangeDirichletForm_eq_posPart_of_monotone`
- `Equiv.Perm.symLogDiff`, `Equiv.Perm.symLogDiff_def`, `Equiv.Perm.symLogDiff_nonneg`, `Equiv.Perm.symLogDiff_weighted_sum_le`
- `Equiv.Perm.entropy_uniformMeasure_le_interchangeDirichletForm`, `Equiv.Perm.inv_sub_one_mul_entropy_le_interchangeDirichletForm`, `Equiv.Perm.entropy_exp_le_interchange_posPart`
- `Equiv.Perm.interchange_logSobolev_zero`, `Equiv.Perm.interchange_logSobolev_one`, `Equiv.Perm.exists_interchange_logSobolev_witness_fin3`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Interchange (Interchange Process Dirichlet Form and Modified Logarithmic Sobolev Inequality). (15 declarations; Gao & Quastel 2003; Bobkov & Tetali 2006; Diaconis & Saloff-Coste 1996)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Interchange (Interchange Process Dirichlet Form and Modified Logarithmic Sobolev Inequality). (15 declarations; Gao & Quastel 2003; Bobkov & Tetali 2006; Diaconis & Saloff-Coste 1996)

**Sources**: [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Gao & Quastel 2003](https://doi.org/10.1214/aoap/1069786512), *Exponential decay of entropy in the random transposition and Bernoulli-Laplace models*; [Bobkov & Tetali 2006](https://doi.org/10.1007/s10959-006-0016-3), *Modified Logarithmic Sobolev Inequalities in Discrete Settings*; [Diaconis & Saloff-Coste 1996](https://doi.org/10.1214/aoap/1034968224), *Logarithmic Sobolev inequalities for finite Markov chains*


### General Lipschitz Pushforward and Independent-Sum Tensorization for Log-Sobolev Inequalities

`PaperLib.Probability.LogSobolev.LipschitzPushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/LipschitzPushforward.lean) · 6 public theorems · 3 definitions · 702 lines

This module removes the `ContDiff ℝ ∞` smoothness restriction from `MeasureTheory.Measure.LogSobolevInequality.map_of_contDiff_lipschitzWith` on finite-dimensional real normed spaces and establishes additive convolution closure under `LogSobolevInequality`:

1. **General Lipschitz pushforward covariance (`LogSobolevInequality.map_of_lipschitzWith`)**: combining smooth Lipschitz uniform approximation (`LipschitzWith.exists_contDiff_lipschitzWith_dist_lt`) on compactly supported smooth test functions with smooth expanding bump cutoffs (`ContDiffBump`) and smooth odd saturation (`smoothSat`), every `L`-Lipschitz map `φ : E → F` between finite-dimensional real Borel normed spaces pushes a probability measure satisfying `LogSobolevInequality μ C` (`0 ≤ C`) forward to `(μ.map φ).LogSobolevInequality ((L : ℝ) ^ 2 * C)`.
2. **Optimal constant inequality (`logSobolevConstant_map_le_of_lipschitzWith`)**: `logSobolevConstant (μ.map φ) ≤ (L : ℝ≥0∞) ^ 2 * logSobolevConstant μ`, including the degenerate `L = 0` point-mass case.
3. **Additive convolution and independent sums**: rescaled Hilbert product tensorization (`LogSobolevInequality.map_add_prod`) shows that `(μ.prod ν).map (fun p ↦ p.1 + p.2)` satisfies `LogSobolevInequality (C₁ + C₂)` on separable real Hilbert spaces, with immediate `ProbabilityTheory.IndepFun` specialization `ProbabilityTheory.IndepFun.logSobolevInequality_add` and optimal-constant subadditivity `logSobolevConstant_map_add_prod_le`.
4. **Folded standard Gaussian distribution**: `(ProbabilityTheory.gaussianReal 0 1).map abs` satisfies `LogSobolevInequality 1`.

**Main declarations**

- `MeasureTheory.Measure.LogSobolevInequality.map_of_lipschitzWith`, `MeasureTheory.Measure.logSobolevConstant_map_le_of_lipschitzWith`.
- `MeasureTheory.Measure.LogSobolevInequality.map_add_prod`, `ProbabilityTheory.IndepFun.logSobolevInequality_add`, `MeasureTheory.Measure.logSobolevConstant_map_add_prod_le`.
- `MeasureTheory.Measure.logSobolevInequality_map_abs_gaussianReal`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.LipschitzPushforward (General Lipschitz Pushforward and Independent-Sum Tensorization for Log-Sobolev Inequalities). (6 declarations; Gross 1975; Carlen 1991)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Carlen 1991](https://doi.org/10.1016/0022-1236(91)90155-x), *Superadditivity of Fisher's information and logarithmic Sobolev inequalities*


### Log-Lipschitz Moments, Hypercontractivity, and Semiconvex Gradient Bounds

`PaperLib.Probability.LogSobolev.LogLipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/LogLipschitz.lean) · 53 public theorems · 1 definitions · 833 lines

This module develops moment-ratio and hypercontractivity bounds for positive observables with sub-Gaussian logarithm, introduces `IsLogLipschitz` on pseudometric spaces together with its logarithmic Sobolev specializations, and proves gradient and Lipschitz bounds for semiconvex functions and log-mixtures of isotropic Gaussians:

1. **Abstract sub-Gaussian log-moment ratios and hypercontractivity**: for any probability measure `μ` and positive `f : Ω → ℝ` whose centered logarithm `log ∘ f - ∫ log ∘ f dμ` has `v`-sub-Gaussian MGF, every real power `f ^ t` is integrable with upper bound `∫ f ^ t dμ ≤ exp (t * ∫ log f dμ + v * t ^ 2 / 2)` and Jensen lower bound `exp (t * ∫ log f dμ) ≤ ∫ f ^ t dμ`, yielding `(∫ f ^ 2 dμ) / (∫ f dμ) ^ 2 ≤ exp (2 * v)`, `variance f μ ≤ (exp (2 * v) - 1) * (∫ f dμ) ^ 2`, and the `L⁴`/`L²` hypercontractivity bound `(∫ f ^ 4 dμ) ^ (1 / 4) / (∫ f ^ 2 dμ) ^ (1 / 2) ≤ exp (2 * v)` (and `≤ exp (3 * v)`).
2. **Log-Lipschitz observables and LSI specializations**: defines `IsLogLipschitz L f` on pseudometric spaces (`∀ x, 0 < f x` and `LipschitzWith L (Real.log ∘ f)`), develops its closure API (`const`, `exp`, `mul`, `inv`, `div`, `pow`, `rpow`, `exp (-λ * infDist · S)`), and combines it with `MeasureTheory.Measure.LogSobolevInequality` via Herbst's theorem.
3. **Semiconvexity gradient bounds and log-sum of isotropic Gaussians**: any globally upper-bounded `a`-semiconvex function `f : E → ℝ` (`f (x + t • u) ≥ f x + Df(x) u * t - (a / 2) * t ^ 2` for all unit `u` and `t : ℝ`) satisfies `‖fderiv ℝ f x‖ ^ 2 ≤ 2 * a * (f_max - f_min)` wherever `f_min ≤ f x`, yielding a `√(2 * a * (f_max - f_min))`-Lipschitz bound on convex domains, along with `C²` Hessian-lower-bound and inner-product convexity versions. For finite positive-weight isotropic Gaussian mixtures `S z = ∑ k, c k * exp (-β / 2 * ‖z - y k‖ ^ 2)`, discrete Hölder's inequality shows `z ↦ log (S z) + (β / 2) * ‖z‖ ^ 2` is convex, giving `‖fderiv ℝ (log ∘ S) z‖ ^ 2 ≤ 2 * β * log (S_max / S_min)`.
4. **Domain-authentic `[Nontrivial]` witnesses**: separates `IsLogLipschitz` from strict positivity on `ℝ` (`exp` vs `exp (x ^ 2)`) and evaluates exact moment ratios for `x ↦ exp (L * x)` under `gaussianReal 0 1`.

**Main declarations**

- `ProbabilityTheory.HasSubgaussianMGF`: `integrable_rpow_of_log`, `integrable_of_log`, `integrable_sq_of_log`, `integrable_pow_four_of_log`, `memLp_two_of_log`, `memLp_sq_two_of_log`, `integral_rpow_le_of_log`, `exp_mul_integral_log_le_integral_rpow`, `exp_mul_integral_log_sub_le_integral_rpow`, `integral_sq_le_exp_mul_sq_integral`, `integral_sq_div_sq_integral_le_exp`, `variance_le_exp_sub_one_mul_sq_integral`, `integral_pow_four_le_exp_mul_sq_integral_sq`, `integral_pow_four_div_sq_integral_sq_le_exp`, `l4_div_l2_le_exp`, `l4_div_l2_le_exp_three_mul`
- `IsLogLipschitz`, `isLogLipschitz_def`, `isLogLipschitz_iff`, `IsLogLipschitz.exp`, `isLogLipschitz_const`, `IsLogLipschitz.mul`, `IsLogLipschitz.inv`, `IsLogLipschitz.div`, `IsLogLipschitz.pow`, `IsLogLipschitz.rpow`, `IsLogLipschitz.exp_neg_infDist`
- `MeasureTheory.Measure.LogSobolevInequality`: `integrable_rpow_of_isLogLipschitz`, `integral_rpow_le_of_isLogLipschitz`, `exp_mul_integral_log_le_integral_rpow_of_isLogLipschitz`, `integral_sq_div_sq_integral_le_of_isLogLipschitz`, `variance_le_of_isLogLipschitz`, `integral_pow_four_div_sq_integral_sq_le_of_isLogLipschitz`, `l4_div_l2_le_of_isLogLipschitz`
- `semiconvex_line_of_second_deriv_ge`, `semiconvex_line_of_fderiv2_ge`, `semiconvex_line_of_convexOn_add_norm_sq`, `norm_fderiv_sq_le_of_semiconvex_bdd`, `norm_fderiv_sq_le_of_fderiv2_ge`, `lipschitzOnWith_of_semiconvex_bdd`, `lipschitzOnWith_of_fderiv2_ge`, `convexOn_log_gaussianSum_add_norm_sq`, `norm_fderiv_log_gaussianSum_sq_le`, `lipschitzOnWith_log_gaussianSum`
- `ProbabilityTheory.exists_isLogLipschitz_and_not_isLogLipschitz`, `ProbabilityTheory.integral_sq_div_sq_integral_exp_mul_gaussianReal`, `ProbabilityTheory.exists_gaussian_logLipschitz_witness`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.LogLipschitz (Log-Lipschitz Moments, Hypercontractivity, and Semiconvex Gradient Bounds). (15 declarations; Bobkov & Götze 1999; Otto & Villani 2000; Bobkov & Ledoux 2000)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.LogLipschitz (Log-Lipschitz Moments, Hypercontractivity, and Semiconvex Gradient Bounds). (15 declarations; Bobkov & Götze 1999; Otto & Villani 2000; Bobkov & Ledoux 2000)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.LogLipschitz (Log-Lipschitz Moments, Hypercontractivity, and Semiconvex Gradient Bounds). (15 declarations; Bobkov & Götze 1999; Otto & Villani 2000; Bobkov & Ledoux 2000)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.LogLipschitz (Log-Lipschitz Moments, Hypercontractivity, and Semiconvex Gradient Bounds). (8 declarations; Bobkov & Götze 1999; Otto & Villani 2000; Bobkov & Ledoux 2000)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Bobkov & Götze 1999](https://doi.org/10.1006/jfan.1998.3326), *Exponential Integrability and Transportation Cost Related to Logarithmic Sobolev Inequalities*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*; [Bobkov & Ledoux 2000](https://doi.org/10.1007/pl00001645), *From Brunn-Minkowski to Brascamp-Lieb and to logarithmic Sobolev inequalities*


### Otto–Reznikoff Global Logarithmic Sobolev Criterion

`PaperLib.Probability.LogSobolev.OttoReznikoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/OttoReznikoff.lean) · 5 public theorems · 1 definitions · 987 lines

This module completes the pure-formalization under standard Lean axioms of the **Otto–Reznikoff global logarithmic Sobolev theorem** (`OR07`) for Gibbs measures on finite products of finite-dimensional real inner product spaces, building directly on `PaperLib.Probability.LogSobolev.OttoReznikoffCore`, `OttoReznikoffConditional`, and `OttoReznikoffSweep`:

1. **Global Otto–Reznikoff Fisher-information and LSI theorems** (`MeasureTheory.Measure.entropy_le_fisher_of_ottoReznikoff`, `MeasureTheory.Measure.logSobolevInequality_tilted_piLp_of_ottoReznikoff`): for any `[SigmaFinite (ν i)] [NeZero (ν i)]`, `C²` Hamiltonian `H : (Fin N → E) → ℝ` with uniform cross-Hessian bounds `‖D² H(x)(e_i u, e_j v)‖ ≤ κ i j ‖u‖ ‖v‖` (`i ≠ j`), uniform single-site conditional LSI constants `(lam i)⁻¹` (`0 < lam i`), and spectral lower bound `c • 1 ≤ Matrix.ottoReznikoff |β| lam κ` (`0 < c`), the Gibbs measure `((Measure.pi ν).tilted (fun x ↦ -β * H x)).map (WithLp.toLp 2)` satisfies `LogSobolevInequality c⁻¹` for every `N : ℕ`.
2. **Mean-field specializations** (`MeasureTheory.Measure.logSobolevInequality_meanField_piLp_of_ottoReznikoff`, `MeasureTheory.Measure.logSobolevInequality_meanField_highTemp`, `MeasureTheory.Measure.logSobolevInequality_meanField_weakInteraction`): explicit dimension-free global LSI bounds for mean-field Hamiltonians `H x = ∑ k, V (x k) + (1 / (2 * N)) * ∑ k, ∑ l, W (x k, x l)` with symmetric `C²` pair interaction `W` in both the high-temperature and weak-interaction regimes (including unbounded single-site potentials `V` over arbitrary `[SigmaFinite μ] [NeZero μ]`).

**Main declarations**

- `MeasureTheory.Measure.entropy_le_fisher_of_ottoReznikoff`
- `MeasureTheory.Measure.logSobolevInequality_tilted_piLp_of_ottoReznikoff`
- `MeasureTheory.Measure.logSobolevInequality_meanField_piLp_of_ottoReznikoff`
- `MeasureTheory.Measure.logSobolevInequality_meanField_highTemp`
- `MeasureTheory.Measure.logSobolevInequality_meanField_weakInteraction`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.OttoReznikoff (Otto-Reznikoff Global Logarithmic Sobolev Criterion). (5 declarations; Otto & Reznikoff 2006; Otto & Villani 2000; Holley & Stroock 1987)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Otto & Reznikoff 2006](https://doi.org/10.1016/j.jfa.2006.10.002), *A new criterion for the logarithmic Sobolev inequality and two applications*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*; [Holley & Stroock 1987](https://doi.org/10.1007/bf01011161), *Logarithmic Sobolev inequalities and stochastic Ising models*


### Single-Site Conditional Gibbs Disintegration and `C¹` Regularity

`PaperLib.Probability.LogSobolev.OttoReznikoffConditional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/OttoReznikoffConditional.lean) · 11 public theorems · 3 definitions · 1,114 lines

This module develops the single-site conditional Gibbs disintegration and parametric differentiation machinery for the Otto–Reznikoff logarithmic Sobolev theorem (`PaperLib.Probability.LogSobolev.OttoReznikoff`):

1. **Single-site conditional Gibbs measures `condGibbs` and operators `condExpectSite`**: defines `condGibbs ν β H i x = (ν i).tilted (fun y ↦ -β * H (Function.update x i y))` and `condExpectSite ν β H i g x = ∫ y, g (Function.update x i y) ∂condGibbs ν β H i x`, proving measurability, pointwise range preservation, exact conditional disintegration (`integral_condExpectSite`) for arbitrary `[∀ i, SigmaFinite (ν i)] [∀ i, NeZero (ν i)]` families, and the single-site conditional entropy chain rule (`entropy_sub_entropy_condExpectSite_le`).
2. **Cross-Hessian bounds and `C¹` regularity**: from `ContDiff ℝ 2 H`, uniform cross-Hessian bounds `‖D^2 H(x)(e_i u, e_j v)‖ ≤ κ i j ‖u‖ ‖v‖` (`i ≠ j`), and uniform conditional LSI (which supplies Herbst exponential-moment domination of `y ↦ ‖y‖`), proves `ContDiff ℝ 1` of `condExpectSite ν β H i g` together with the explicit derivative-covariance identity (`condExpectSite_contDiff_one`).

**Main declarations**

- `MeasureTheory.Measure.condGibbs`, `MeasureTheory.Measure.condGibbs_def`, `MeasureTheory.Measure.condGibbs_update_self`, `MeasureTheory.Measure.condExpectSite`, `MeasureTheory.Measure.condExpectSite_def`, `MeasureTheory.Measure.condExpectSite_update_self`, `MeasureTheory.Measure.isProbabilityMeasure_condGibbs`, `MeasureTheory.Measure.condExpectSite_mem_Icc`, `MeasureTheory.Measure.measurable_condExpectSite`, `MeasureTheory.Measure.integral_condExpectSite`, `MeasureTheory.Measure.entropy_sub_entropy_condExpectSite_le`.
- `MeasureTheory.Measure.abs_fderiv_update_sub_le_of_crossHessian`, `MeasureTheory.Measure.condExpectSite_contDiff_one`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.OttoReznikoffConditional (Single-Site Conditional Gibbs Disintegration and C1 Regularity). (11 declarations; Otto & Reznikoff 2006; Otto & Villani 2000; Holley & Stroock 1987)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Otto & Reznikoff 2006](https://doi.org/10.1016/j.jfa.2006.10.002), *A new criterion for the logarithmic Sobolev inequality and two applications*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*; [Holley & Stroock 1987](https://doi.org/10.1007/bf01011161), *Logarithmic Sobolev inequalities and stochastic Ising models*


### Otto–Reznikoff Matrix Algebra, Transport–Covariance, and Lipschitz-Tilt Bounds

`PaperLib.Probability.LogSobolev.OttoReznikoffCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/OttoReznikoffCore.lean) · 22 public theorems · 4 definitions · 1,285 lines

Flags: 1 formalization caveat

This module provides the linear-algebraic and analytic core for the Otto–Reznikoff global logarithmic Sobolev theorem (`PaperLib.Probability.LogSobolev.OttoReznikoff`):

1. **Otto–Reznikoff matrix and symmetric M-matrix sweep algebra** (`Matrix.ottoReznikoff`, `Matrix.sweepStepVec`): whenever a symmetric matrix `A : Matrix ι ι ℝ` has positive diagonal, nonpositive off-diagonal entries, and positive definite lower bound `c • 1 ≤ A` (`0 < c`), `A⁻¹` is entrywise nonnegative, `u ⬝ᵥ A⁻¹ *ᵥ u ≤ c⁻¹ * (u ⬝ᵥ u)`, the single-site Gauss–Seidel sweep step `Matrix.sweepStepVec` satisfies the identity `(sweepStepVec A i u) ⬝ᵥ A⁻¹ *ᵥ (sweepStepVec A i u) + (u i) ^ 2 / A i i =` `u ⬝ᵥ A⁻¹ *ᵥ u`, and cyclic sweeps converge coordinatewise to `0`.
2. **Transport–covariance and Lipschitz-tilt bounds**: combining `LogSobolevInequality` with Herbst's sub-Gaussian integrability (`Herbst.lean`) and Kantorovich–Rubinstein duality yields extension of `LogSobolevInequality` to bounded `C¹` functions with bounded derivatives, the covariance inequality `‖∫ g • φ dμ - (∫ g dμ) • ∫ φ dμ‖` ≤ `K * √(2 * C * (∫ g dμ) * μ.entropy g)`, the Lipschitz-tilt KL bound `klDiv (μ.tilted ψ) μ ≤ C * L² / 2`, and the Wasserstein shift bound `W₁(μ.tilted ψ, μ) ≤ C * L`.

**Main declarations**

- `Matrix.ottoReznikoff`, `Matrix.ottoReznikoff_def`, `Matrix.ottoReznikoff_apply_self`, `Matrix.ottoReznikoff_apply_ne`, `Matrix.isHermitian_ottoReznikoff`, `Matrix.posSemidef_ottoReznikoff_sub_smul_one_of_rowSum_le`, `Matrix.smul_one_le_ottoReznikoff_of_rowSum_le`.
- `Matrix.sweepStepVec`, `Matrix.sweepStepVec_def`, `Matrix.sweepStepVec_apply_self`, `Matrix.sweepStepVec_apply_ne`, `Matrix.sweepStepVec_nonneg`, `Matrix.le_dotProduct_mulVec_of_smul_one_le`, `Matrix.isUnit_det_of_le_dotProduct_mulVec`, `Matrix.dotProduct_inv_mulVec_le_of_le_dotProduct_mulVec`, `Matrix.nonneg_inv_apply_of_nonpos_offDiag`, `Matrix.dotProduct_inv_mulVec_mono`, `Matrix.sweepStepVec_dotProduct_inv_eq`, `Matrix.tendsto_zero_of_sweep_bound`.
- `MeasureTheory.Measure.LogSobolevInequality.apply_of_contDiff_one_of_bdd`, `MeasureTheory.Measure.LogSobolevInequality.abs_integral_mul_sub_le`, `MeasureTheory.Measure.LogSobolevInequality.norm_integral_smul_sub_le`, `MeasureTheory.Measure.LogSobolevInequality.klDiv_tilted_le`, `MeasureTheory.Measure.LogSobolevInequality.wassersteinEDist_tilted_le`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.OttoReznikoffCore (Otto-Reznikoff Matrix Algebra, Transport-Covariance, and Lipschitz-Tilt Bounds). (15 declarations; Otto & Reznikoff 2006; Otto & Villani 2000; Holley & Stroock 1987)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.OttoReznikoffCore (Otto-Reznikoff Matrix Algebra, Transport-Covariance, and Lipschitz-Tilt Bounds). (7 declarations; Otto & Reznikoff 2006; Otto & Villani 2000; Holley & Stroock 1987)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Otto & Reznikoff 2006](https://doi.org/10.1016/j.jfa.2006.10.002), *A new criterion for the logarithmic Sobolev inequality and two applications*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*; [Holley & Stroock 1987](https://doi.org/10.1007/bf01011161), *Logarithmic Sobolev inequalities and stochastic Ising models*


### Compact-Support LSI Reduction and Otto–Reznikoff Fisher/Lipschitz Sweep Bounds

`PaperLib.Probability.LogSobolev.OttoReznikoffSweep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/OttoReznikoffSweep.lean) · 5 public theorems · 3 definitions · 1,176 lines

This module establishes the compactly-supported test-function reduction and the two core single-site sweep contraction inequalities used in `PaperLib.Probability.LogSobolev.OttoReznikoff`:

1. **Bregman entropy–variance comparison and compactly-supported LSI reduction**: proves the sharp quadratic upper bound `entropyDefect t x ≤ (2 * a)⁻¹ * (x - t)^2` on `[a, ∞)`, deduces `μ.entropy g ≤ (2 * a)⁻¹ * variance g μ` for bounded observables bounded below by `a > 0`, and extends `LogSobolevInequality` from compactly supported `C^∞` functions to all admissible test functions (`LogSobolevInequality.of_hasCompactSupport`).
2. **`L²` Fisher-information sweep contraction (`condExpectSite_grad_sweep_le`)**: for `Pg = condExpectSite ν β H i g` with `0 < a ≤ g ≤ M_g`, sets `u k := √(∫ ‖D_k g‖² / g dμN)` and `v j := √(∫ ‖D_j Pg‖² / Pg dμN)`, proving `v j ≤ Matrix.sweepStepVec (Matrix.ottoReznikoff |β| lam κ) i u j`.
3. **Coordinatewise Lipschitz sweep contraction (`condExpectSite_lipschitz_sweep`)**: if `‖D_k g(x)‖ ≤ α k` uniformly in `x`, then `‖D_j Pg(x)‖ ≤ Matrix.sweepStepVec (Matrix.ottoReznikoff |β| lam κ) i α j`.

**Main declarations**

- `MeasureTheory.Measure.entropyDefect_le_of_ge`, `MeasureTheory.Measure.entropy_le_variance_of_mem_Icc`, `MeasureTheory.Measure.LogSobolevInequality.of_hasCompactSupport`.
- `MeasureTheory.Measure.condExpectSite_grad_sweep_le`, `MeasureTheory.Measure.condExpectSite_lipschitz_sweep`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.OttoReznikoffSweep (Compact-Support LSI Reduction and Otto-Reznikoff Fisher/Lipschitz Sweep Bounds). (5 declarations; Otto & Reznikoff 2006; Otto & Villani 2000; Holley & Stroock 1987)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Otto & Reznikoff 2006](https://doi.org/10.1016/j.jfa.2006.10.002), *A new criterion for the logarithmic Sobolev inequality and two applications*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*; [Holley & Stroock 1987](https://doi.org/10.1007/bf01011161), *Logarithmic Sobolev inequalities and stochastic Ising models*


### Base Cases and Coupled Bivariate Gaussian Witnesses for Otto–Reznikoff

`PaperLib.Probability.LogSobolev.OttoReznikoffWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/OttoReznikoffWitness.lean) · 7 public theorems · 1 definitions · 663 lines

This module establishes base cases and domain-authentic `[Nontrivial]` optimality and boundary witnesses for the global Otto–Reznikoff logarithmic Sobolev theorem (`PaperLib.Probability.LogSobolev.OttoReznikoff`):

1. **Base cases `N = 0` and `N = 1`** (`logSobolevInequality_tilted_piLp_zero`, `logSobolevInequality_tilted_piLp_one`).
2. **Sharp coupled bivariate Gaussian LSI** (`logSobolevInequality_coupledGaussian2`, `not_logSobolevInequality_coupledGaussian2_lt`, `logSobolevInequality_coupledGaussian2_iff`): for `|b| < a`, the coupled bivariate Gaussian with Hamiltonian `H(x) = (a / 2) * (x 0 ^ 2 + x 1 ^ 2) - b * x 0 * x 1` satisfies `LogSobolevInequality C ↔ (a - |b|)⁻¹ ≤ C`.
3. **Diagonal-dominance boundary breakdown** (`not_integrable_exp_neg_coupledGaussian2_boundary`, `exists_nontrivial_ottoReznikoff_sharp_and_boundary`): at `a = b > 0`, the Boltzmann density fails integrability on `ℝ²`.

**Main declarations**

- `MeasureTheory.Measure.logSobolevInequality_tilted_piLp_zero`
- `MeasureTheory.Measure.logSobolevInequality_tilted_piLp_one`
- `MeasureTheory.Measure.logSobolevInequality_coupledGaussian2`
- `MeasureTheory.Measure.not_logSobolevInequality_coupledGaussian2_lt`
- `MeasureTheory.Measure.logSobolevInequality_coupledGaussian2_iff`
- `MeasureTheory.Measure.not_integrable_exp_neg_coupledGaussian2_boundary`
- `MeasureTheory.Measure.exists_nontrivial_ottoReznikoff_sharp_and_boundary`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.OttoReznikoffWitness (Base Cases and Coupled Bivariate Gaussian Witnesses for Otto-Reznikoff). (7 declarations; Otto & Reznikoff 2006; Otto & Villani 2000; Holley & Stroock 1987)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Otto & Reznikoff 2006](https://doi.org/10.1016/j.jfa.2006.10.002), *A new criterion for the logarithmic Sobolev inequality and two applications*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*; [Holley & Stroock 1987](https://doi.org/10.1007/bf01011161), *Logarithmic Sobolev inequalities and stochastic Ising models*


### The Otto–Villani Theorem: Log-Sobolev Inequalities Imply `T₂`

`PaperLib.Probability.LogSobolev.OttoVillani` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/OttoVillani.lean) · 7 public theorems · 3 definitions · 1,447 lines

This module formalizes the Otto–Villani theorem: on any finite-dimensional real Borel normed space `E`, every probability measure `μ` satisfying a logarithmic Sobolev inequality `MeasureTheory.Measure.LogSobolevInequality μ C` (`C : ℝ≥0`) satisfies Talagrand's quadratic transportation–entropy inequality `InformationTheory.HasQuadraticTransportEntropy μ C`, i.e., `TauCeti.wassersteinEDist 2 ν μ ^ 2 ≤ 2 * C * InformationTheory.klDiv ν μ` for every Borel probability measure `ν` with finite Kullback–Leibler divergence `klDiv ν μ ≠ ⊤` (and unconditionally when `0 < C`).

**Main declarations**

- `MeasureTheory.Measure.LogSobolevInequality.hasQuadraticTransportEntropy`, `MeasureTheory.Measure.LogSobolevInequality.hasQuadraticTransportEntropy_of_nonneg`: the Otto–Villani theorem `LSI(C) ⟹ T₂(C)`.
- `MeasureTheory.Measure.LogSobolevInequality.wassersteinEDist_two_sq_le_klDiv`, `MeasureTheory.Measure.LogSobolevInequality.wassersteinEDist_two_sq_le_klDiv_of_pos`: explicit `W₂(ν, μ)² ≤ 2 C klDiv ν μ` bounds.
- `MeasureTheory.Measure.LogSobolevInequality.wassersteinEDist_two_tilted_le`: quadratic Wasserstein tilt bound `W₂(μ.tilted ψ, μ) ≤ C L` for `L`-Lipschitz `ψ`.
- `MeasureTheory.Measure.not_hasQuadraticTransportEntropy_rademacherMeasure`, `MeasureTheory.Measure.exists_hasTransportEntropy_and_not_hasQuadraticTransportEntropy`: failure of `T₂` for the Rademacher law and strict `T₁` vs. `T₂` separation alongside sharp Gaussian `T₂(1)`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.OttoVillani (The Otto-Villani Theorem: Log-Sobolev Inequalities Imply T2). (7 declarations; Otto & Villani 2000; Bobkov & Ledoux 2000; Bobkov & Götze 1999)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*; [Bobkov & Ledoux 2000](https://doi.org/10.1007/pl00001645), *From Brunn-Minkowski to Brascamp-Lieb and to logarithmic Sobolev inequalities*; [Bobkov & Götze 1999](https://doi.org/10.1006/jfan.1998.3326), *Exponential Integrability and Transportation Cost Related to Logarithmic Sobolev Inequalities*


### The Otto–Villani Theorem (`LSI ⟹ T₂`) via Bobkov–Gentil–Ledoux Hopf–Lax Semigroup

`PaperLib.Probability.LogSobolev.OttoVillaniExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/OttoVillaniExt.lean) · 6 public theorems · 0 definitions · 1,358 lines

This module formalizes the Otto–Villani theorem in Lean under standard Lean axioms on any finite-dimensional real inner product space `E`: any probability measure `μ ≪ volume` satisfying a logarithmic Sobolev inequality `μ.LogSobolevInequality C` (`C : ℝ≥0`) satisfies Talagrand's quadratic transportation–entropy inequality `InformationTheory.HasQuadraticTransportEntropy μ C`: `W₂(ν, μ) ^ 2 ≤ 2 * C * klDiv ν μ`.

**Main declarations**

- `MeasureTheory.Measure.LogSobolevInequality.entropy_exp_le_of_lipschitzWith`
- `MeasureTheory.Measure.LogSobolevInequality.log_integral_exp_metricHopfLaxReal_le`
- `MeasureTheory.Measure.LogSobolevInequality.hasQuadraticTransportEntropy`
- `StrongConvexOn.hasQuadraticTransportEntropy_tilted_neg`
- `StrongConvexOn.hasQuadraticTransportEntropy_logConcaveMeasure`
- `MeasureTheory.Measure.hasQuadraticTransportEntropy_tilted_norm_sq`
- `MeasureTheory.Measure.not_hasQuadraticTransportEntropy_tilted_sqrt_one_add_sq`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.OttoVillaniExt (The Otto-Villani Theorem (LSI implies T2) via Bobkov-Gentil-Ledoux Hopf-Lax Semigroup). (6 declarations; Otto & Villani 2000; Bobkov & Ledoux 2000; Bobkov & Götze 1999)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*; [Bobkov & Ledoux 2000](https://doi.org/10.1007/pl00001645), *From Brunn-Minkowski to Brascamp-Lieb and to logarithmic Sobolev inequalities*; [Bobkov & Götze 1999](https://doi.org/10.1006/jfan.1998.3326), *Exponential Integrability and Transportation Cost Related to Logarithmic Sobolev Inequalities*


### Subspace Logarithmic Sobolev Inequalities and Conditional Inheritance

`PaperLib.Probability.LogSobolev.Subspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/Subspace.lean) · 19 public theorems · 4 definitions · 1,006 lines

This module extends `MeasureTheory.Measure.LogSobolevInequality` with density/log-gradient interfaces, exact `WithLp 2` coordinate marginalization, the orthogonal-splitting **subspace logarithmic Sobolev inequality**, joint-to-conditional/marginal inheritance, and Euclidean orthogonal-matrix splitting coordinates:

1. **Log-gradient density form of LSI**: for any strictly positive smooth test density `h` on a measure satisfying `LogSobolevInequality μ C`, `μ.entropy h ≤ (C / 2) * ∫ h ‖D(log ∘ h)‖² dμ`, with matching `∫ h log h dμ` and `h = exp ∘ ψ` exponential forms.
2. **Exact `WithLp 2` marginalization**: pushing a measure on `WithLp 2 (E₁ × E₂)` forward along `WithLp.fstL 2 ℝ E₁ E₂` or `WithLp.sndL 2 ℝ E₁ E₂` preserves `LogSobolevInequality` with the exact same constant `C : ℝ` (without sign restriction on `C`).
3. **Subspace logarithmic Sobolev inequality (`SubspaceLogSobolevInequality`)**: a Borel probability measure `μ` on a separable Hilbert space `E` satisfies `SubspaceLogSobolevInequality μ C` if for every orthogonal splitting `Φ : E ≃ₗᵢ[ℝ] WithLp 2 (E₁ × E₂)`, the regular conditional distribution of `(Φ z).fst` given `(Φ z).snd` satisfies `LogSobolevInequality` with constant `C` almost everywhere; it implies global `LogSobolevInequality μ C` and is invariant under linear isometry equivalences across arbitrary universe levels.
4. **Joint-to-conditional and marginal inheritance**: if `(X, Y)` on `WithLp 2 (E_X × E_Y)` satisfies `SubspaceLogSobolevInequality μ C`, then for every orthogonal splitting `Ψ : E_Y ≃ₗᵢ[ℝ] WithLp 2 (E_Ys × E_Yperp)`, the conditional law of `X` given `(Ψ Y).fst` satisfies `LogSobolevInequality C` almost everywhere, and both marginals `μ.map fstL` and `μ.map sndL` inherit `SubspaceLogSobolevInequality C`.
5. **Euclidean orthogonal matrix splitting**: given `W₁ : Matrix ι κ₁ ℝ` and `W₂ : Matrix ι κ₂ ℝ` with orthonormal columns spanning orthogonal complements (`W₁ᵀ * W₁ = 1`, `W₂ᵀ * W₂ = 1`, `W₁ᵀ * W₂ = 0`, `W₁ * W₁ᵀ + W₂ * W₂ᵀ = 1`), `EuclideanSpace.matrixOrthogonalSplitEquiv` packages `z ↦ (W₁ᵀ z, W₂ᵀ z)` as an orthogonal splitting equivalence.

**Main declarations (in `MeasureTheory.Measure` unless noted)**

- `LogSobolevInequality.entropy_le_half_mul_integral_mul_norm_fderiv_log_sq`, `LogSobolevInequality.integral_mul_log_le_half_mul_integral_mul_norm_fderiv_log_sq`: log-gradient density forms of `LogSobolevInequality`.
- `LogSobolevInequality.entropy_exp_le_half_mul_integral_exp_mul_norm_fderiv_sq`, `LogSobolevInequality.integral_exp_mul_le_half_mul_integral_exp_mul_norm_fderiv_sq`: exponential density forms of `LogSobolevInequality`.
- `LogSobolevInequality.map_withLp_fstL`, `LogSobolevInequality.map_withLp_sndL`: exact `WithLp 2` marginalization.
- `SubspaceLogSobolevInequality`, `SubspaceLogSobolevInequality_def`, `SubspaceLogSobolevInequality.apply`, `SubspaceLogSobolevInequality.mono`, `SubspaceLogSobolevInequality.ae_condDistrib`, `SubspaceLogSobolevInequality.logSobolevInequality_div_measure_univ`, `SubspaceLogSobolevInequality.logSobolevInequality`, `SubspaceLogSobolevInequality.map_linearIsometryEquiv`, `subspaceLogSobolevInequality_map_linearIsometryEquiv_iff`, `SubspaceLogSobolevInequality.ae_condDistrib_left_given_splitting_right`, `SubspaceLogSobolevInequality.map_fst`, `SubspaceLogSobolevInequality.map_snd`: subspace LSI API and inheritance.
- `EuclideanSpace.matrixOrthogonalSplitEquiv`, `SubspaceLogSobolevInequality.ae_condDistrib_transpose_mul`, `SubspaceLogSobolevInequality.ae_condDistrib_left_given_transpose_mul_right`: Euclidean orthogonal matrix splitting corollaries.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Subspace (Subspace Logarithmic Sobolev Inequalities and Conditional Inheritance). (15 declarations; Gross 1975; Carlen 1991)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Subspace (Subspace Logarithmic Sobolev Inequalities and Conditional Inheritance). (4 declarations; Gross 1975; Carlen 1991)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Carlen 1991](https://doi.org/10.1016/0022-1236(91)90155-x), *Superadditivity of Fisher's information and logarithmic Sobolev inequalities*


### Subspace Logarithmic Sobolev Inequalities for Multivariate Gaussians

`PaperLib.Probability.LogSobolev.SubspaceGaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/SubspaceGaussian.lean) · 3 public theorems · 1 definitions · 356 lines

This module proves that every multivariate Gaussian distribution on a finite-dimensional real inner product space satisfies `MeasureTheory.Measure.SubspaceLogSobolevInequality`:

1. **Schur-complement operator-norm bound**: for any positive-semidefinite block covariance matrix `S : Matrix (ι ⊕ κ) (ι ⊕ κ) ℝ`, the Gaussian conditional covariance satisfies `‖S.gaussianCondCov‖ ≤ ‖S‖` in the Euclidean `ℓ²` operator norm.
2. **Multivariate Gaussian subspace LSI**: `multivariateGaussian m S` satisfies `SubspaceLogSobolevInequality (multivariateGaussian m S) ‖S‖` for every `S.PosSemidef`, and `stdGaussian E` satisfies `SubspaceLogSobolevInequality (stdGaussian E) 1` for every finite-dimensional real inner product space `E`.

**Main declarations**

- `Matrix.PosSemidef.l2_opNorm_gaussianCondCov_le`: `‖S.gaussianCondCov‖ ≤ ‖S‖` for `S.PosSemidef`.
- `ProbabilityTheory.subspaceLogSobolevInequality_multivariateGaussian`: `(multivariateGaussian m S).SubspaceLogSobolevInequality ‖S‖` for `S.PosSemidef`.
- `ProbabilityTheory.subspaceLogSobolevInequality_stdGaussian`: `(stdGaussian E).SubspaceLogSobolevInequality 1` for finite-dimensional `E`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.SubspaceGaussian (Subspace Logarithmic Sobolev Inequalities for Multivariate Gaussians). (4 declarations; Gross 1975; Carlen 1991)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Carlen 1991](https://doi.org/10.1016/0022-1236(91)90155-x), *Superadditivity of Fisher's information and logarithmic Sobolev inequalities*


### Bobkov–Ledoux Prékopa–Leindler Proof of Talagrand's $T_2$ Inequality

`PaperLib.Probability.LogSobolev.TalagrandT2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/TalagrandT2.lean) · 23 public theorems · 1 definitions · 917 lines

This module develops Talagrand's quadratic transportation–entropy inequality $T_2$ for strongly log-concave probability measures on finite-dimensional real inner product spaces via the Bobkov–Ledoux Prékopa–Leindler argument, together with quadratic finite-moment inheritance under finite relative entropy, mean-shift bounds in $W_2$ and Kullback–Leibler divergence, and explicit specializations to standard Gaussians, univariate Gaussians, and Lipschitz pushforwards of Gaussian laws.

**Main declarations**

- `MeasureTheory.hasFiniteMoment_two_of_klDiv_ne_top_of_integrable_exp_sq`: finite relative entropy against a probability measure with an integrable quadratic exponential guarantees a finite second moment.
- `StrongConvexOn.hasQuadraticTransportEntropy_of_withDensity`, `StrongConvexOn.wassersteinEDist_two_sq_le_of_withDensity`, `StrongConvexOn.hasQuadraticTransportEntropy_logConcave`, `StrongConvexOn.wassersteinEDist_two_sq_le_logConcaveMeasure`: direct Bobkov–Ledoux Prékopa–Leindler $T_2(\lambda^{-1})$ inequality for $\lambda$-strongly log-concave probability measures ($\lambda > 0$, using Mathlib's `StrongConvexOn Set.univ lam V`, independent of `OttoVillaniExt`).
- `MeasureTheory.norm_integral_sub_sq_le_wassersteinEDist_two_sq_toReal`, `StrongConvexOn.norm_integral_sub_sq_le_two_div_mul_klDiv_logConcave`: mean-difference squared-norm bounds from $W_2^2$ and from relative entropy.
- `ProbabilityTheory.stdGaussianPotential`, `ProbabilityTheory.strongConvexOn_stdGaussianPotential`, `ProbabilityTheory.stdGaussian_eq_logConcaveMeasure_stdGaussianPotential`, `ProbabilityTheory.hasQuadraticTransportEntropy_lipschitz_map_stdGaussian`, `ProbabilityTheory.wassersteinEDist_two_sq_le_lipschitz_map_stdGaussian`, `ProbabilityTheory.toReal_wassersteinEDist_two_sq_le_lipschitz_map_stdGaussian`, `ProbabilityTheory.wassersteinEDist_two_sq_le_two_mul_klDiv_gaussianReal`, `ProbabilityTheory.norm_integral_sub_sq_le_two_mul_klDiv_stdGaussian`, `ProbabilityTheory.abs_integral_sub_sq_le_two_mul_klDiv_gaussianReal`: Gaussian and Lipschitz-Gaussian-image $T_2$ bounds and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.TalagrandT2 (Bobkov-Ledoux Prékopa-Leindler Proof of Talagrand's T2 Inequality). (15 declarations; Otto & Villani 2000; Bobkov & Ledoux 2000; Bobkov & Götze 1999)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.TalagrandT2 (Bobkov-Ledoux Prékopa-Leindler Proof of Talagrand's T2 Inequality). (8 declarations; Otto & Villani 2000; Bobkov & Ledoux 2000; Bobkov & Götze 1999)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*; [Bobkov & Ledoux 2000](https://doi.org/10.1007/pl00001645), *From Brunn-Minkowski to Brascamp-Lieb and to logarithmic Sobolev inequalities*; [Bobkov & Götze 1999](https://doi.org/10.1006/jfan.1998.3326), *Exponential Integrability and Transportation Cost Related to Logarithmic Sobolev Inequalities*


### Transport, Hilbert Product Tensorization, and Optimal Constants for Log-Sobolev Inequalities

`PaperLib.Probability.LogSobolev.Tensorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/Tensorization.lean) · 37 public theorems · 1 definitions · 805 lines

This module develops the functorial transport theory, finite Hilbert product tensorization, and optimal constant calculus for `MeasureTheory.Measure.LogSobolevInequality` on real normed spaces, mirroring `TauCeti.Probability.Concentration.Poincare.{Transport,Tensorization,Constant}`:

1. **Mass obstruction and degenerate carriers**: no measure with `0 < (μ univ).toReal < 1` satisfies `LogSobolevInequality μ C`; the zero measure and any probability measure on a subsingleton space satisfy `LogSobolevInequality μ C` for all `C : ℝ`; on a nontrivial Borel normed space, `(Measure.dirac x₀).LogSobolevInequality C ↔ 0 ≤ C`.
2. **Transport covariance**: invariance of `LogSobolevInequality μ C` under linear isometry equivalences (`e : E ≃ₗᵢ[ℝ] F`), translations (`· + a`), and negation (`- ·`), exact scaling under nonzero dilations (`a • ·`), and pushforward contraction `C ↦ L² * C` along smooth `L`-Lipschitz (or uniformly `‖Dφ‖ ≤ L` bounded) maps and continuous linear operators `T : E →L[ℝ] F`.
3. **Pythagorean gradient identity on finite `PiLp 2` products**: for every continuous linear functional `L : StrongDual ℝ (PiLp 2 E)` and every Fréchet-differentiable `f : PiLp 2 E → ℝ`, `‖fderiv ℝ f x‖ ^ 2 = ∑ i, ‖fderiv ℝ (fun y ↦ f (WithLp.toLp 2 (Function.update x.ofLp i y)))` `(x i)‖ ^ 2`.
4. **Finite Hilbert product tensorization and marginals**: every marginal `μ i` of a `PiLp 2` product inherits `LogSobolevInequality`, and conversely a finite `PiLp 2` product of probability measures with constants `C i ≤ C` satisfies `LogSobolevInequality` with constant `C` (and with `Finset.univ.sup C`), proved directly from `MeasureTheory.Measure.entropy_pi_le`.
5. **Optimal logarithmic Sobolev constant (`logSobolevConstant`)**: closed-ray equivalence `logSobolevConstant μ ≤ C ↔ μ.LogSobolevInequality C`, transport invariances, and exact product tensorization `logSobolevConstant ((Measure.pi μ).map (WithLp.toLp 2)) = ⨆ i, logSobolevConstant (μ i)`.
6. **Domain-authentic `[Nontrivial]` witnesses**: explicit probability measures on `ℝ` and `EuclideanSpace ℝ (Fin 2)` witnessing `LogSobolevInequality` and its failure.

**Main declarations**

- `MeasureTheory.Measure.not_logSobolevInequality_of_toReal_measure_univ_lt_one`, `MeasureTheory.Measure.logSobolevInequality_zero`, `MeasureTheory.Measure.logSobolevInequality_of_subsingleton`, `MeasureTheory.Measure.logSobolevInequality_dirac_iff`: degenerate and point-mass criteria.
- `MeasureTheory.Measure.LogSobolevInequality.map_linearIsometryEquiv`, `MeasureTheory.Measure.logSobolevInequality_map_linearIsometryEquiv_iff`, `MeasureTheory.Measure.LogSobolevInequality.map_add_right`, `MeasureTheory.Measure.logSobolevInequality_map_add_right_iff`, `MeasureTheory.Measure.LogSobolevInequality.map_add_left`, `MeasureTheory.Measure.logSobolevInequality_map_add_left_iff`, `MeasureTheory.Measure.LogSobolevInequality.map_neg`, `MeasureTheory.Measure.logSobolevInequality_map_neg_iff`, `MeasureTheory.Measure.logSobolevInequality_map_smul_iff`, `MeasureTheory.Measure.LogSobolevInequality.map_of_contDiff_norm_fderiv_le`, `MeasureTheory.Measure.LogSobolevInequality.map_of_contDiff_lipschitzWith`, `MeasureTheory.Measure.LogSobolevInequality.map_continuousLinearMap`: pushforward covariance.
- `PiLp.norm_sq_strongDual_eq_sum`, `PiLp.norm_fderiv_sq_eq_sum_update`, `PiLp.norm_fderiv_sq_eq_sum_update_of_contDiff`: Pythagorean operator-norm decomposition on finite Hilbert products.
- `MeasureTheory.Measure.LogSobolevInequality.of_piLp`, `MeasureTheory.Measure.LogSobolevInequality.piLp`, `MeasureTheory.Measure.LogSobolevInequality.piLp_of_le`, `MeasureTheory.Measure.LogSobolevInequality.piLp_sup`: marginals and Hilbert tensorization.
- `MeasureTheory.Measure.logSobolevConstant`, `MeasureTheory.Measure.logSobolevConstant_def`, `MeasureTheory.Measure.LogSobolevInequality.logSobolevConstant_le`, `MeasureTheory.Measure.le_logSobolevConstant`, `MeasureTheory.Measure.logSobolevConstant_lt_iff`, `MeasureTheory.Measure.logSobolevConstant_le_iff`, `MeasureTheory.Measure.logSobolevConstant_eq_top_iff`, `MeasureTheory.Measure.logSobolevConstant_dirac`, `MeasureTheory.Measure.logSobolevConstant_map_linearIsometryEquiv`, `MeasureTheory.Measure.logSobolevConstant_map_add_right`, `MeasureTheory.Measure.logSobolevConstant_map_neg`, `MeasureTheory.Measure.logSobolevConstant_le_piLp`, `MeasureTheory.Measure.logSobolevConstant_piLp`, `MeasureTheory.Measure.logSobolevConstant_piLp_empty`: optimal logarithmic Sobolev constant.
- `MeasureTheory.Measure.exists_nontrivial_logSobolevInequality_piLp_and_not`: `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Tensorization (Transport, Hilbert Product Tensorization, and Optimal Constants for Log-Sobolev Inequalities). (15 declarations; Gross 1975; Carlen 1991)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Tensorization (Transport, Hilbert Product Tensorization, and Optimal Constants for Log-Sobolev Inequalities). (15 declarations; Gross 1975; Carlen 1991)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Tensorization (Transport, Hilbert Product Tensorization, and Optimal Constants for Log-Sobolev Inequalities). (7 declarations; Gross 1975; Carlen 1991)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Carlen 1991](https://doi.org/10.1016/0022-1236(91)90155-x), *Superadditivity of Fisher's information and logarithmic Sobolev inequalities*


### Tensorized Logarithmic Sobolev Inequalities on Flat Tori and Circle Products

`PaperLib.Probability.LogSobolev.Torus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/Torus.lean) · 11 public theorems · 1 definitions · 851 lines

This module tensorizes the compact-circle logarithmic Sobolev and Fisher-information inequalities from `PaperLib.Probability.LogSobolev.Circle` across finite flat unit tori `UnitAddTorus (Fin k)` (`MeasureTheory.Measure.entropy_pi_le`) and product manifolds `UnitAddTorus (Fin k) × AddCircle T` (`MeasureTheory.Measure.entropy_prod_le`), both for normalized Haar probability measures and for unnormalized Haar `volume` of total mass `T`.

**Main declarations**

- `MeasureTheory.Measure.entropy_unitAddTorus_sq_le`, `MeasureTheory.Measure.entropy_unitAddTorus_le_fisher`: tensorized quadratic and Fisher-information logarithmic Sobolev inequalities on `UnitAddTorus (Fin k)`.
- `MeasureTheory.Measure.entropy_unitAddTorus_prod_haarAddCircle_sq_le`, `MeasureTheory.Measure.entropy_unitAddTorus_prod_haarAddCircle_le_fisher`, `MeasureTheory.Measure.entropy_unitAddTorus_prod_addCircle_sq_add_log_mul_integral_le`, `MeasureTheory.Measure.entropy_unitAddTorus_prod_addCircle_add_log_mul_integral_le_fisher`, `MeasureTheory.Measure.entropy_unitAddTorus_prod_addCircle_sq_le`, `MeasureTheory.Measure.entropy_unitAddTorus_prod_addCircle_le_fisher`: tensorized quadratic and Fisher-information logarithmic Sobolev inequalities on `UnitAddTorus (Fin k) × AddCircle T`.
- `MeasureTheory.Measure.torusCircleCosineDensity`, `MeasureTheory.Measure.exists_unitAddTorus_prod_addCircle_fisher_pos`: explicit positive- and zero-entropy densities on `UnitAddTorus (Fin 2) × AddCircle (2 * Real.pi)`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.Torus (Tensorized Logarithmic Sobolev Inequalities on Flat Tori and Circle Products). (11 declarations; Rothaus 1981; Holley & Stroock 1987; Gross 1975)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Rothaus 1981](https://doi.org/10.1016/0022-1236(81)90049-5), *Diffusion on compact Riemannian manifolds and logarithmic Sobolev inequalities*; [Holley & Stroock 1987](https://doi.org/10.1007/bf01011161), *Logarithmic Sobolev inequalities and stochastic Ising models*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*


### Two-Point and Two-Valued Complete-Graph Logarithmic Sobolev Inequalities

`PaperLib.Probability.LogSobolev.TwoPointLSI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/TwoPointLSI.lean) · 3 public theorems · 1 definitions · 698 lines

We establish the one-dimensional calculus and three-coordinate majorization inequalities underlying the Diaconis–Saloff-Coste logarithmic Sobolev inequality on finite complete graphs $K_q$:

1. `ProbabilityTheory.three_coord_entropy_improve`: moving three ordered nonnegative coordinates $0 \le x_3 < x_2 \le x_1$ along the intersection of the hyperplane $\sum x_i = S$ and sphere $\sum x_i^2 = Q$ to $(a', b', b')$ with $0 < b' < a'$ strictly increases $\sum x_i^2 \log(x_i^2)$.
2. `ProbabilityTheory.twoPoint_logSobolev`: the sharp two-point ($q = 2$) logarithmic Sobolev inequality $\frac{1}{2}(a^2 \log(a^2) + b^2 \log(b^2)) \le \frac{1}{2}(a - b)^2$ for $a, b \ge 0$ with $a^2 + b^2 = 2$.
3. `ProbabilityTheory.twoValued_logSobolev`: the sharp two-valued ($q \ge 3$, $r = q - 1 > 1$) logarithmic Sobolev inequality on $K_q$.

**Main declarations**

- `ProbabilityTheory.three_coord_entropy_improve`: strict entropy increase under three-coordinate circle-arc equalization.
- `ProbabilityTheory.twoPoint_logSobolev`: sharp two-point ($q = 2$) logarithmic Sobolev inequality.
- `ProbabilityTheory.twoValued_logSobolev`: sharp two-valued ($q \ge 3$) logarithmic Sobolev inequality.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.TwoPointLSI (Two-Point and Two-Valued Complete-Graph Logarithmic Sobolev Inequalities). (3 declarations; Diaconis & Saloff-Coste 1996; Gross 1975; Bobkov & Tetali 2006)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Diaconis & Saloff-Coste 1996](https://doi.org/10.1214/aoap/1034968224), *Logarithmic Sobolev inequalities for finite Markov chains*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Bobkov & Tetali 2006](https://doi.org/10.1007/s10959-006-0016-3), *Modified Logarithmic Sobolev Inequalities in Discrete Settings*


### Logarithmic Sobolev Inequalities on Uniform Intervals and Euclidean Cubes

`PaperLib.Probability.LogSobolev.UniformCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/UniformCube.lean) · 13 public theorems · 2 definitions · 683 lines

This module establishes the dimension-independent logarithmic Sobolev inequality on uniform intervals $(a, b] \subset \mathbb{R}$ (`TauCeti.Probability.uniformMeasure a b`) and on $d$-dimensional Euclidean cubes $(-R, R]^d \subset \mathbb{R}^d_2$ (`EuclideanSpace ℝ (Fin d)`), together with a smooth mollification extension from $C^\infty$ to $C^1$ test functions on compactly supported probability measures:

1. **Uniform cube measure**: defines `MeasureTheory.Measure.uniformCube d R` as the pushforward of the $d$-fold product of `TauCeti.Probability.uniformMeasure (-R) R` onto `EuclideanSpace ℝ (Fin d)`, proving probability-measure instances and compact-ball support bounds.
2. **One-dimensional uniform logarithmic Sobolev inequality**: transports Gross's standard Gaussian logarithmic Sobolev inequality (`ProbabilityTheory.logSobolevInequality_gaussianReal_zero_one`) along the smooth monotone Gaussian error-function rescaling $\varphi_R(t) = \frac{2 R}{\sqrt{2 \pi}} \int_0^t e^{-s^2 / 2}\,ds$ onto `TauCeti.Probability.uniformMeasure (-R) R` ($2 R^2 / \pi$), and extends by translation to any interval $a < b$ (`(b - a) ^ 2 / (2 * Real.pi)`).
3. **Dimension-free cube tensorization and $\pi$-cube specialization**: applies finite Hilbert product tensorization (`MeasureTheory.Measure.LogSobolevInequality.piLp`) to prove `(uniformCube d R).LogSobolevInequality (2 * R ^ 2 / Real.pi)` for all $d \in \mathbb{N}$ and $R > 0$, and specializes at $R = \pi$ to the dimension-free constant $2\pi$.
4. **Extension to $C^1$ observables on compactly supported measures**: convolves a compactly supported cutoff of any $f \in C^1(\mathbb{R}^d_2)$ with shrinking normalized smooth bumps (`ContDiffBump.shrinking`) and passes to the limit by dominated convergence, yielding `MeasureTheory.Measure.LogSobolevInequality.entropy_sq_le_of_contDiff_one` and its specialization to `uniformCube d R`.
5. **Base cases and negative-constant obstruction**: proves that no negative constant $C < 0$ is admissible on `TauCeti.Probability.uniformMeasure a b` ($a < b$) and that the zero-dimensional cube `uniformCube 0 R` satisfies the inequality for every real constant $C$.

**Main declarations**

- `MeasureTheory.Measure.uniformCube`, `MeasureTheory.Measure.uniformCube_def`, `MeasureTheory.Measure.uniformCube_apply`, `MeasureTheory.Measure.isProbabilityMeasure_uniformCube`, `MeasureTheory.Measure.isProbabilityMeasure_uniformCube_zero`, `MeasureTheory.Measure.ae_mem_closedBall_uniformCube`: uniform product measure on $(-R, R]^d \subset \text{EuclideanSpace }\mathbb{R}\text{ (Fin }d\text{)}$.
- `MeasureTheory.Measure.logSobolevInequality_uniformMeasure`, `MeasureTheory.Measure.logSobolevInequality_uniformMeasure_symm`: one-dimensional logarithmic Sobolev inequality on `TauCeti.Probability.uniformMeasure a b` ($a < b$) with constant $(b - a)^2 / (2\pi)$, and symmetric specialization $2 R^2 / \pi$ on $(-R, R]$.
- `MeasureTheory.Measure.logSobolevInequality_uniformCube`, `MeasureTheory.Measure.logSobolevInequality_uniformCube_pi`: dimension-free logarithmic Sobolev inequality on $(-R, R]^d$ and $(-\pi, \pi]^d$.
- `MeasureTheory.Measure.LogSobolevInequality.entropy_sq_le_of_contDiff_one`, `MeasureTheory.Measure.uniformCube_entropy_sq_le_of_contDiff_one`: extension of the logarithmic Sobolev inequality to $C^1$ functions on compactly supported probability measures.
- `MeasureTheory.Measure.not_logSobolevInequality_uniformMeasure_of_lt_zero`, `MeasureTheory.Measure.logSobolevInequality_uniformCube_zero_dim`: negative-constant obstruction and zero-dimensional base case.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.UniformCube (Logarithmic Sobolev Inequalities on Uniform Intervals and Euclidean Cubes). (13 declarations; Bobkov 1999; Bobkov & Ledoux 2000)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Bobkov 1999](https://doi.org/10.1214/aop/1022874820), *Isoperimetric and Analytic Inequalities for Log-Concave Probability Measures*; [Bobkov & Ledoux 2000](https://doi.org/10.1007/pl00001645), *From Brunn-Minkowski to Brascamp-Lieb and to logarithmic Sobolev inequalities*


### Univariate Log-Sobolev Inequalities for Strongly Convex Plus Lipschitz Tilts

`PaperLib.Probability.LogSobolev.UnivariateTilt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LogSobolev/UnivariateTilt.lean) · 35 public theorems · 2 definitions · 1,160 lines

Flags: 1 formalization caveat

This module proves one-dimensional logarithmic Sobolev inequalities for strongly convex plus globally Lipschitz potentials via convex-envelope regularization and Holley--Stroock perturbation, together with second-derivative tail splitting, quadratic tilts, and witnesses under standard Lean axioms:

1. **Convex envelope (`convexEnvelope1D`)**: for `c₁`-strongly convex `W` (`0 < c₁`) and `L`-Lipschitz `V₂`, `U := W + V₂` has chord defect `≤ L ^ 2 / (2 * c₁)` and a global affine minorant attaining `U x₀ - L ^ 2 / (2 * c₁)` at each `x₀`; splitting `W = V₁ - (c₀ / 4) x²` writes `-(V₁ + V₂) = -V₀ + b` with `(c₀ / 2)`-strongly convex `V₀` and `b ∈ [-(L² / c₀), 0]`.
2. **Univariate `C¹` and `LogSobolevInequality` bounds**: transporting `bakry_emery_lsi_contDiff` across `ℝ ≃L[ℝ] (Fin 1 → ℝ)` (`ContinuousLinearEquiv.funUnique`) and applying `entropy_tilted_le_div` yields `C¹` constant `(4 / c₀) * exp (L² / c₀)` and `LogSobolevInequality ((2 / c₀) * exp (L² / c₀))`.
3. **Second-derivative tail splitting & quadratic tilts**: for `C²` `ℓ` with `|ℓ''| ≤ C` and `-ℓ'' ≥ c₀ > 0` for `|x| ≥ r₀`, splitting `ℓ'' = min ℓ'' (-c₀) + max (ℓ'' + c₀) 0` yields `LogSobolevInequality ((2 / c₀) * exp (8 * r₀² * (c₀ + C)² / (π * c₀)))` for all tilts `ℓ x - (a / 2) * x² + b * x` (`a ≥ 0`).
4. **Witnesses**: `symmetricGaussianMixtureDensity` is non-log-concave yet satisfies the uniform quadratic-tilt LSI, whereas the Cauchy Gibbs measure fails `LogSobolevInequality C` for all `C`.

**Main declarations**

- `convexEnvelope1D` (`_def`, `_apply`, `_le_self`, `affine_le_convexEnvelope1D`, `convexOn_convexEnvelope1D`), `chord_le_of_strongConvexOn_add_lipschitz`, `exists_affine_minorant_of_strongConvexOn_add_lipschitz`, `exists_strongConvexOn_add_bounded_of_strongConvexOn_add_lipschitz`.
- `entropy_sq_le_of_strongConvexOn_contDiff1`, `entropy_sq_le_of_{tilted_,}strongConvexOn_add_lipschitz_contDiff1`, `logSobolevInequality_of_strongConvexOn_add_lipschitz`.
- `exists_strongConvexOn_add_lipschitz_{of_deriv2_tail,quadratic_tilt}`, `entropy_sq_le_of_*_logDensity_*_contDiff1`, `logSobolevInequality_of_logDensity_*`.
- `symmetricGaussianMixtureDensity`, `logSobolevInequality_symmetricGaussianMixture`, `not_logSobolevInequality_cauchyTilt`, `exists_nonLogConcave_tailLSI_and_not_cauchyLSI`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.UnivariateTilt (Univariate Log-Sobolev Inequalities for Strongly Convex Plus Lipschitz Tilts). (15 declarations; Holley & Stroock 1987; Rothaus 1981; Otto & Reznikoff 2006)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.UnivariateTilt (Univariate Log-Sobolev Inequalities for Strongly Convex Plus Lipschitz Tilts). (15 declarations; Holley & Stroock 1987; Rothaus 1981; Otto & Reznikoff 2006)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LogSobolev.UnivariateTilt (Univariate Log-Sobolev Inequalities for Strongly Convex Plus Lipschitz Tilts). (5 declarations; Holley & Stroock 1987; Rothaus 1981; Otto & Reznikoff 2006)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Holley & Stroock 1987](https://doi.org/10.1007/bf01011161), *Logarithmic Sobolev inequalities and stochastic Ising models*; [Rothaus 1981](https://doi.org/10.1016/0022-1236(81)90049-5), *Diffusion on compact Riemannian manifolds and logarithmic Sobolev inequalities*; [Otto & Reznikoff 2006](https://doi.org/10.1016/j.jfa.2006.10.002), *A new criterion for the logarithmic Sobolev inequality and two applications*


