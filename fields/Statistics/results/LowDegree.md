# Low Degree

Area `PaperLib.Statistics.LowDegree` of DeepMind's PaperLib: 7 modules, 288 public theorems, 59 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 64 | Finite-Space Low-Degree Projections and Fourier–Walsh Expansions on Simple Graphs |
| `Conjecture` | 41 | Hopkins's Low-Degree Conjecture and Edge-Resampling Noise |
| `Continuous` | 43 | Continuous Low-Degree Likelihood Ratio Projections and Divergence |
| `ContinuousConjecture` | 47 | Continuous Low-Degree Computational Hypothesis for Hypothesis Testing |
| `EulerianSharpness` | 11 | Eulerian Graph Sharpness Counterexample for Un-Noised Low-Degree Hardness |
| `GaussianAdditiveModel` | 39 | Gaussian Additive Model: Joint, Observation, and Overlap Measures |
| `PolynomialMMSE` | 43 | Low-Degree Polynomial MMSE and Correlation on Euclidean Space |

### Finite-Space Low-Degree Projections and Fourier–Walsh Expansions on Simple Graphs

`PaperLib.Statistics.LowDegree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LowDegree/Basic.lean) · 64 public theorems · 12 definitions · 888 lines

This module develops the Hilbert-space foundation for the low-degree polynomial method on finite probability spaces $(\Omega, \mu)$ and on finite simple graphs `SimpleGraph V` equipped with the Erdős–Rényi null measure `SimpleGraph.binomialRandomMeasure V q`:

1. **Finite-space $L^2(\mu)$ projection and variational optimality**: `MeasureTheory.probInner`, `MeasureTheory.probNormSq`, `MeasureTheory.probNorm`, `MeasureTheory.likelihoodRatio`, `MeasureTheory.probWeightedMap`, and `MeasureTheory.probProj` via isometric embedding into `EuclideanSpace ℝ Ω` and `Submodule.starProjection`, together with the projection inner-product identity, $1 \le \|L_V\|_\mu$, unique variational optimality `MeasureTheory.isGreatest_integral_unitSphere_probProj` (maximizing $\mathbb{E}_\nu[f]$ over unit-$L^2(\mu)$ elements $f \in V$, Lemma 1 of Kunisky, Wein, and Bandeira / Hopkins), and Parseval norm expansion along finite orthonormal bases.
2. **Graph Fourier–Walsh characters and Parseval formula**: `SimpleGraph.NonDiagPair`, the bijection `SimpleGraph.simpleGraphEquivNonDiagSubset`, measure equivalence between `SimpleGraph.binomialRandomMeasure V q` and `pBiasedExpect`, the $q$-independent coordinate-degree subspace `SimpleGraph.lowDegreeSubspace`, orthonormal basis `SimpleGraph.graphChar`, and `SimpleGraph.lowDegreeLikelihoodRatio` with exact Parseval identities $\|L_{\le D}\|_{H_0}^2 = 1 + \sum_{1 \le |S| \le D} (\mathbb{E}_{H_1}[\chi_S])^2$, $1 \le \|L_{\le D}\|_{H_0}$, and concrete `Fin 2` witnesses.

**Main declarations**

- `MeasureTheory.probInner`, `MeasureTheory.probNormSq`, `MeasureTheory.probNorm`, `MeasureTheory.likelihoodRatio`, `MeasureTheory.probWeightedMap`, `MeasureTheory.probProj`.
- `MeasureTheory.integral_eq_probInner_probProj`, `MeasureTheory.one_le_probNorm_probProj`, `MeasureTheory.integral_le_probNorm_probProj`, `MeasureTheory.integral_eq_probNorm_probProj_iff`, `MeasureTheory.isGreatest_integral_unitSphere_probProj`, `MeasureTheory.probNormSq_probProj_eq_sum_orthonormal`.
- `SimpleGraph.NonDiagPair`, `SimpleGraph.simpleGraphEquivNonDiagSubset`, `SimpleGraph.binomialRandomMeasure_real_singleton_eq_pBiasedWeight`, `SimpleGraph.integral_binomialRandomMeasure_eq_pBiasedExpect`, `SimpleGraph.edgeIndicatorMonomial`, `SimpleGraph.lowDegreeSubspace`, `SimpleGraph.graphChar`, `SimpleGraph.lowDegreeLikelihoodRatio`, `SimpleGraph.probNormSq_lowDegreeLikelihoodRatio_eq_sum`, `SimpleGraph.probNormSq_lowDegreeLikelihoodRatio_eq_one_add`, `SimpleGraph.one_le_probNorm_lowDegreeLikelihoodRatio`, `SimpleGraph.probNorm_lowDegreeLikelihoodRatio_self`, `SimpleGraph.exists_one_lt_probNorm_lowDegreeLikelihoodRatio`.

**Literature-linked results**

- *theorem, exact match* — Variational optimality of the projected likelihood ratio L_{≤ D} maximizing E_ν[f] over unit-L²(μ) degree-≤ D polynomials and exact q-biased Fourier–Walsh Parseval formula ‖L_{≤ D}‖² = 1 + ∑_{1 ≤ |S| ≤ D} (E_{H₁}[χ_S])² on Erdős–Rényi graphs. (4 declarations; Kunisky, Wein & Bandeira 2022; Hopkins & Steurer 2017; Hopkins 2018)

**Sources**: [Kunisky, Wein & Bandeira 2022](https://doi.org/10.1007/978-3-030-97127-4_1), *Notes on Computational Hardness of Hypothesis Testing: Predictions Using the Low-Degree Likelihood Ratio*; [Hopkins & Steurer 2017](https://doi.org/10.1109/focs.2017.42), *Efficient Bayesian Estimation from Few Samples: Community Detection and Related Problems*; [Hopkins 2018](https://doi.org/10.7298/x4416v82), *Statistical Inference and the Sum of Squares Method*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Hopkins's Low-Degree Conjecture and Edge-Resampling Noise

`PaperLib.Statistics.LowDegree.Conjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LowDegree/Conjecture.lean) · 41 public theorems · 9 definitions · 1,030 lines

Flags: states conjecture(s)

This module develops the complexity-theoretic and noise-operator layer of the low-degree polynomial method on finite random graphs (`SimpleGraph (Fin n)`):

1. **Polynomial-time strong detectors and low-degree hardness**: `SimpleGraph.HasDetPolyTimeStrongDetector` (deterministic polynomial-time graph languages via `Computability.InP SimpleGraph.encodeFinGraph`), `SimpleGraph.seedRejectProb`, and `SimpleGraph.HasPolyTimeStrongDetector` (randomized polynomial-time distinguishers with polynomially bounded random-seed length via `Computability.ComputableInPolyTime`), together with `SimpleGraph.IsLowDegreeHard`, `HasDetPolyTimeStrongDetector.hasPolyTimeStrongDetector`, and the self-testing impossibility theorem `not_hasPolyTimeStrongDetector_self`.
2. **Vertex-permutation invariance and $\delta$-edge resampling noise**: `SimpleGraph.IsVertexPermInvariant`, `SimpleGraph.edgeResampleProb`, and the $\delta$-edge resampling Markov kernel `SimpleGraph.edgeResampleMeasure`, together with exact action on inhomogeneous random graph measures (`edgeResampleMeasure_inhomogeneousRandomMeasure`, preserving `binomialRandomMeasure`), the Bonami–Beckner character eigenvalue identity $\mathbb{E}_{T_\delta(\nu)}[\chi_S] = (1 - \delta)^{|S|} \mathbb{E}_\nu[\chi_S]$ (`integral_graphChar_edgeResampleMeasure`), norm contraction `probNorm_lowDegreeLikelihoodRatio_edgeResample_le`, and stability `IsLowDegreeHard.edgeResample`.
3. **Hopkins's Low-Degree Conjecture (`SimpleGraph.HopkinsLowDegreeConjecture`)**: the canonical open conjecture (`Hopkins 2018, Conjecture 2.2.4`) formalized under standard Lean axioms as a `Prop` predicate on $(\mu_n, T_\delta(\nu_n))$, paired with the stationary base case `hopkinsLowDegreeConjecture_binomialRandomMeasure` and conditional/eventual bridges.

**Main declarations**

- `SimpleGraph.HasDetPolyTimeStrongDetector`, `SimpleGraph.seedRejectProb`, `SimpleGraph.HasPolyTimeStrongDetector`, `SimpleGraph.IsLowDegreeHard`, `SimpleGraph.HasDetPolyTimeStrongDetector.hasPolyTimeStrongDetector`, `SimpleGraph.not_hasPolyTimeStrongDetector_self`, `SimpleGraph.IsLowDegreeHard.mono`.
- `SimpleGraph.IsVertexPermInvariant`, `SimpleGraph.isVertexPermInvariant_binomialRandomMeasure`, `SimpleGraph.isVertexPermInvariant_uniformOn`, `SimpleGraph.edgeResampleProb`, `SimpleGraph.edgeResampleMeasure`, `SimpleGraph.edgeResampleMeasure_inhomogeneousRandomMeasure`, `SimpleGraph.edgeResampleMeasure_binomialRandomMeasure`, `SimpleGraph.isVertexPermInvariant_edgeResample`, `SimpleGraph.integral_graphChar_inhomogeneousRandomMeasure`, `SimpleGraph.integral_graphChar_edgeResampleMeasure`, `SimpleGraph.probNormSq_lowDegreeLikelihoodRatio_edgeResample_le`, `SimpleGraph.probNorm_lowDegreeLikelihoodRatio_edgeResample_le`, `SimpleGraph.IsLowDegreeHard.edgeResample`.
- `SimpleGraph.HopkinsLowDegreeConjecture`, `SimpleGraph.HopkinsLowDegreeConjecture.not_hasDetPolyTimeStrongDetector`, `SimpleGraph.HopkinsLowDegreeConjecture.of_eventually`, `SimpleGraph.hopkinsLowDegreeConjecture_binomialRandomMeasure`.

**Literature-linked results**

- *conjecture, exact match* — Hopkins's Low-Degree Conjecture (Hopkins 2018, Conjecture 2.2.4) asserting that bounded degree-(log n)^{1+Ω(1)} likelihood ratio norm on S_n-invariant graph distributions precludes polynomial-time strong detection after δ-edge resampling. (1 declaration; Hopkins 2018)
- *theorem, close match* — Polynomial-time graph detectors, δ-edge resampling Markov noise operator T_δ, Bonami–Beckner character contraction E_{T_δ(ν)}[χ_S] = (1 - δ)^{|S|} E_ν[χ_S], and stability of low-degree hardness. (4 declarations; Hopkins 2018; Kunisky, Wein & Bandeira 2022)

**Sources**: [Hopkins 2018](https://doi.org/10.7298/x4416v82), *Statistical Inference and the Sum of Squares Method*; [Kunisky, Wein & Bandeira 2022](https://doi.org/10.1007/978-3-030-97127-4_1), *Notes on Computational Hardness of Hypothesis Testing: Predictions Using the Low-Degree Likelihood Ratio*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Continuous Low-Degree Likelihood Ratio Projections and Divergence

`PaperLib.Statistics.LowDegree.Continuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LowDegree/Continuous.lean) · 43 public theorems · 4 definitions · 834 lines

Flags: 2 formalization caveats

This module develops the Hilbert-space theory of the degree-$D$ projected likelihood ratio and low-degree $\chi^2$-divergence on finite-dimensional Euclidean spaces `ι → ℝ`:

1. **Degree-$D$ likelihood ratio projection (`MeasureTheory.IsLowDegreeLikelihoodRatio`, `MeasureTheory.HasLowDegreeLikelihoodRatio`, `MeasureTheory.lowDegreeLikelihoodRatio`)**: characterizes the $L^2(\nu)$-projection $L^{\le D}$ of $d\mu/d\nu$ onto polynomials of total degree at most $D$ via Riesz pairing against `mvPolynomialEvalLp hexp p`, remaining well-defined under degree-$D$ $\mu$-integrability even when $\chi^2(\mu \Vert \nu) = \infty$.
2. **Low-degree $\chi^2$-divergence (`MeasureTheory.lowDegreeChiSqDiv`)**: defines $\chi^2_{\le D}(\mu \Vert \nu) = \|L^{\le D}\|_{L^2(\nu)}^2 - 1 \in [0, \infty]$ (taking `⊤` when the projection does not exist), proves monotonicity in $D$, unconditional domination $\chi^2_{\le D}(\mu \Vert \nu) \le \chi^2(\mu \Vert \nu)$, and the unit-sphere variational characterization `isGreatest_sq_integral_unitSphere_lowDegreeChiSqDiv`.
3. **Product Gaussian Hermite Parseval formula**: expresses `lowDegreeLikelihoodRatio` and `lowDegreeChiSqDiv` against heterogeneous product Gaussian null laws `piGaussianReal μ₀ v₀` in `scaledGaussianHermitePiBasis`, accompanied by a singular Dirac non-vacuity witness on `Fin 1 → ℝ`.

**Main definitions**

- `MeasureTheory.IsLowDegreeLikelihoodRatio`, `MeasureTheory.HasLowDegreeLikelihoodRatio`, `MeasureTheory.lowDegreeLikelihoodRatio`, `MeasureTheory.lowDegreeChiSqDiv`.

**Main results**

- `MeasureTheory.IsLowDegreeLikelihoodRatio.eq`, `MeasureTheory.IsLowDegreeLikelihoodRatio.one_le_norm`, `MeasureTheory.IsLowDegreeLikelihoodRatio.isGreatest_integral_unitSphere`.
- `MeasureTheory.hasLowDegreeLikelihoodRatio_of_chiSqDiv_ne_top`, `MeasureTheory.lowDegreeLikelihoodRatio_eq_starProjection_rnDeriv`.
- `MeasureTheory.lowDegreeChiSqDiv_mono`, `MeasureTheory.lowDegreeChiSqDiv_le_chiSqDiv`, `MeasureTheory.isGreatest_sq_integral_unitSphere_lowDegreeChiSqDiv`.
- `MeasureTheory.isLowDegreeLikelihoodRatio_piGaussianReal_sum`, `MeasureTheory.lowDegreeChiSqDiv_piGaussianReal_eq_ofReal_sum`, `MeasureTheory.fin_one_dirac_lowDegreeChiSqDiv_witness`.

**Literature-linked results**

- *theorem, exact match* — Continuous degree-D projected likelihood ratio and low-degree χ²-divergence χ²_{≤ D}(μ ‖ ν) on ℝ^ι, unit-sphere variational characterization, domination by full χ²-divergence, and product-Gaussian Hermite Parseval expansion. (5 declarations; Kunisky, Wein & Bandeira 2022; Hopkins 2018)

**Sources**: [Kunisky, Wein & Bandeira 2022](https://doi.org/10.1007/978-3-030-97127-4_1), *Notes on Computational Hardness of Hypothesis Testing: Predictions Using the Low-Degree Likelihood Ratio*; [Hopkins 2018](https://doi.org/10.7298/x4416v82), *Statistical Inference and the Sum of Squares Method*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


### Continuous Low-Degree Computational Hypothesis for Hypothesis Testing

`PaperLib.Statistics.LowDegree.ContinuousConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LowDegree/ContinuousConjecture.lean) · 47 public theorems · 15 definitions · 909 lines

Flags: states conjecture(s)

This module formalizes randomized time-bounded and polynomial-time detectors on quantized continuous inputs `ι n → ℝ` together with the continuous Low-Degree Hypothesis `Statistics.ContinuousLowDegreeConjectureFor`.

**Main definitions**

- `Statistics.clampQuantizeReal`, `Statistics.encodeIntBits`, `Statistics.dyadicClampedEncode`, `Statistics.continuousInputEncode`: measurable coordinatewise clamped dyadic quantization and prefix-free binary tape encoding of `(dim, quantizedVec, coins)`.
- `Statistics.continuousDetectorAcceptProb`: randomized `TM2` acceptance probability on `ι → ℝ`.
- `Statistics.HasTimeBoundedStrongDetector`, `Statistics.HasTimeBoundedWeakDetector`, `Statistics.HasPolyTimeStrongDetector`, `Statistics.HasPolyTimeWeakDetector`: time-bounded and polynomial-time strong/weak hypothesis testers on `ι n → ℝ`.
- `Statistics.IsSuperLogDegree`, `Statistics.RequiresExpTildeRuntimeStrong`, `Statistics.RequiresExpTildeRuntimeWeak`, `Statistics.ContinuousLowDegreeConjectureFor`: the continuous low-degree computational hardness hypothesis relating $\chi^2_{\le D}(P_n \Vert Q_n)$ at $D = \omega(\log N)$ to runtime $\exp(\tilde{\Omega}(D))$.

**Main results**

- `Statistics.HasPolyTimeStrongDetector.hasTimeBoundedStrongDetector`, `Statistics.HasPolyTimeStrongDetector.strongDetection`.
- `Statistics.HasPolyTimeWeakDetector.hasTimeBoundedWeakDetector`, `Statistics.HasPolyTimeWeakDetector.weakDetection`.
- `Statistics.not_hasPolyTimeStrongDetector_self`, `Statistics.not_hasPolyTimeWeakDetector_self`, `Statistics.continuousLowDegreeConjectureFor_self`.

**Literature-linked results**

- *conjecture, exact match* — Continuous Low-Degree Computational Hypothesis predicting that bounded low-degree χ²-divergence χ²_{≤ D}(P_n ‖ Q_n) at super-logarithmic degree D = ω(log d(n)) requires exp(Ω̃(D)) runtime for strong or weak hypothesis testing. (1 declaration; Kunisky, Wein & Bandeira 2022; Hopkins 2018)
- *theorem, close match* — Dyadic clamped tape quantization and randomized time-bounded/polynomial-time strong and weak detectors on continuous Euclidean observation spaces. (2 declarations; Kunisky, Wein & Bandeira 2022)

**Sources**: [Kunisky, Wein & Bandeira 2022](https://doi.org/10.1007/978-3-030-97127-4_1), *Notes on Computational Hardness of Hypothesis Testing: Predictions Using the Low-Degree Likelihood Ratio*; [Hopkins 2018](https://doi.org/10.7298/x4416v82), *Statistical Inference and the Sum of Squares Method*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


### Eulerian Graph Sharpness Counterexample for Un-Noised Low-Degree Hardness

`PaperLib.Statistics.LowDegree.EulerianSharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LowDegree/EulerianSharpness.lean) · 11 public theorems · 4 definitions · 754 lines

This module constructs, under standard Lean axioms, the canonical sharpness counterexample proving that $\delta$-edge resampling noise (`SimpleGraph.edgeResampleMeasure`) is essential in `SimpleGraph.HopkinsLowDegreeConjecture`:

- `SimpleGraph.evenDegreeGraphs`, `SimpleGraph.eulerianMeasure`: the uniform probability distribution $\nu^{\mathrm{Eul}}_n$ on all Eulerian (everywhere even-degree) simple graphs on `Fin n`, proved vertex-permutation invariant (`isVertexPermInvariant_eulerianMeasure`).
- `SimpleGraph.evenDegreeLanguage`, `SimpleGraph.inP_evenDegreeLanguage`: the decision language of even-degree simple graphs lies in deterministic polynomial time `InP encodeFinGraph` and separates `G(n, 1/2)` from `eulerianMeasure n` with $\mathrm{Type\ I} + \mathrm{Type\ II}$ risk at most $2^{-(n - 1)}$ (`hasDetPolyTimeStrongDetector_half_eulerianMeasure`, `hasPolyTimeStrongDetector_half_eulerianMeasure`).
- `SimpleGraph.integral_graphChar_half_eulerianMeasure`, `SimpleGraph.probNorm_lowDegreeLikelihoodRatio_half_eulerianMeasure`: via an odd triangle-edge flip involution, $\mathbb{E}_{G \sim \nu^{\mathrm{Eul}}_n}[\chi_S(G)] = 0$ for every $1 \le |S| \le n - 2$ at baseline $q = 1/2$, so $\|L_{\le D}(1/2, \nu^{\mathrm{Eul}}_n)\| = 1$ for every $D \le n - 2$.
- `SimpleGraph.not_forall_isLowDegreeHard_eulerian`: unconditional refutation (under standard Lean axioms) of the un-noised analogue of Hopkins's conjecture at $D(n) = n - 2 \ge (\log n)^2$.

**Main declarations**

- `SimpleGraph.evenDegreeGraphs`, `SimpleGraph.eulerianMeasure`, `SimpleGraph.isVertexPermInvariant_eulerianMeasure`, `SimpleGraph.evenDegreeLanguage`, `SimpleGraph.inP_evenDegreeLanguage`, `SimpleGraph.hasDetPolyTimeStrongDetector_half_eulerianMeasure`, `SimpleGraph.hasPolyTimeStrongDetector_half_eulerianMeasure`, `SimpleGraph.integral_graphChar_half_eulerianMeasure`, `SimpleGraph.probNorm_lowDegreeLikelihoodRatio_half_eulerianMeasure`, `SimpleGraph.not_forall_isLowDegreeHard_eulerian`.

**Literature-linked results**

- *theorem, close match* — Algebraic parity sharpness counterexample to un-noised low-degree hardness: the uniform Eulerian graph law on Fin n is vertex-permutation invariant and polynomial-time distinguishable from G(n, 1/2), yet has ‖L_{≤ D}‖ = 1 for all D ≤ n - 2. (6 declarations; Holmgren & Wein 2021; Kunisky, Wein & Bandeira 2022; Hopkins 2018)

**Sources**: [Holmgren & Wein 2021](https://doi.org/10.4230/lipics.itcs.2021.75), *Counterexamples to the Low-Degree Conjecture*; [Kunisky, Wein & Bandeira 2022](https://doi.org/10.1007/978-3-030-97127-4_1), *Notes on Computational Hardness of Hypothesis Testing: Predictions Using the Low-Degree Likelihood Ratio*; [Hopkins 2018](https://doi.org/10.7298/x4416v82), *Statistical Inference and the Sum of Squares Method*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Gaussian Additive Model: Joint, Observation, and Overlap Measures

`PaperLib.Statistics.LowDegree.GaussianAdditiveModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LowDegree/GaussianAdditiveModel.lean) · 39 public theorems · 4 definitions · 655 lines

Reusable foundation for the finite-dimensional Gaussian additive observation model $Y = \sqrt{\lambda}\, X + Z$ with prior $X \sim P_0$ and independent standard Gaussian noise $Z \sim \mathcal{N}(0, I_n)$ on `EuclideanSpace ℝ (Fin n)`:

1. **Canonical model measures and predicate**: `ProbabilityTheory.gamJointMeasure`, `ProbabilityTheory.gamObsMeasure`, `ProbabilityTheory.gamOverlapMeasure`, and `ProbabilityTheory.IsGaussianAdditiveModel`, together with `_def`, `_apply`, `_iff`, and projection lemmas.
2. **Probability instances, marginals, and law identifications**: probability measure instances under `[IsProbabilityMeasure P₀]`, first-marginal preservation (`gamJointMeasure_fst`), zero-SNR product factorization and independence (`gamJointMeasure_zero`, `gamJointMeasure_snr_zero_indep`), and exact law transport from any abstract realization `IsGaussianAdditiveModel μ X Y Z P₀ lam` to `gamJointMeasure P₀ lam` and `gamObsMeasure P₀ lam`.
3. **Fubini disintegration, Gaussian prior closure, and overlap symmetry**: iterated-integral disintegration (`integral_gamJointMeasure`, `integral_gamJointMeasure_eq_multivariateGaussian` via `TauCeti.Probability.map_add_smul_multivariateGaussian`), the isotropic Gaussian prior law $\mathcal{N}(0, (\max(\lambda, 0) + 1) I_n)$ (`gamObsMeasure_multivariateGaussian_zero_one`), and swap/Fubini symmetry of `gamOverlapMeasure`.
4. **Positive and negative realization witnesses**: a nontrivial dimension-$1$ Gaussian model with $\mathrm{Cov}(X_0, Y_0) = 1$ and $\mathrm{Var}(Y_0) = 2$ (`exists_nontrivial_gaussianAdditiveModel`), and impossibility of the dependent self-noise coupling $Z = X$ (`not_isGaussianAdditiveModel_self`, `exists_dependent_not_isGaussianAdditiveModel`).

**Main declarations**

- `ProbabilityTheory.gamJointMeasure`, `ProbabilityTheory.gamObsMeasure`, `ProbabilityTheory.gamOverlapMeasure`, `ProbabilityTheory.IsGaussianAdditiveModel`.
- `ProbabilityTheory.isProbabilityMeasure_gamJointMeasure`, `ProbabilityTheory.isProbabilityMeasure_gamObsMeasure`, `ProbabilityTheory.isProbabilityMeasure_gamOverlapMeasure`.
- `ProbabilityTheory.gamJointMeasure_fst`, `ProbabilityTheory.gamJointMeasure_zero`, `ProbabilityTheory.gamObsMeasure_zero`, `ProbabilityTheory.gamJointMeasure_snr_zero_indep`.
- `ProbabilityTheory.IsGaussianAdditiveModel.map_prod_eq_gamJointMeasure`, `ProbabilityTheory.IsGaussianAdditiveModel.map_snd_eq_gamObsMeasure`, `ProbabilityTheory.IsGaussianAdditiveModel.map_fst_eq_prior`, `ProbabilityTheory.IsGaussianAdditiveModel.gamJointMeasure_fst_snd_law`.
- `ProbabilityTheory.integral_gamJointMeasure`, `ProbabilityTheory.integral_gamJointMeasure_eq_multivariateGaussian`, `ProbabilityTheory.gamObsMeasure_multivariateGaussian_zero_one`.
- `ProbabilityTheory.gamOverlapMeasure_symm`, `ProbabilityTheory.integral_gamOverlapMeasure`, `ProbabilityTheory.integral_gamOverlapMeasure_symm`.
- `ProbabilityTheory.exists_nontrivial_gaussianAdditiveModel`, `ProbabilityTheory.not_isGaussianAdditiveModel_self`, `ProbabilityTheory.exists_dependent_not_isGaussianAdditiveModel`.

**Literature-linked results**

- *theorem, close match* — Canonical joint, observation, and replica-overlap measures for the finite-dimensional Gaussian additive channel Y = √λ X + Z, zero-SNR independence, Gaussian prior closure, and overlap symmetry. (5 declarations; Kunisky, Wein & Bandeira 2022; Schramm & Wein 2022)

**Sources**: [Kunisky, Wein & Bandeira 2022](https://doi.org/10.1007/978-3-030-97127-4_1), *Notes on Computational Hardness of Hypothesis Testing: Predictions Using the Low-Degree Likelihood Ratio*; [Schramm & Wein 2022](https://doi.org/10.1214/22-aos2179), *Computational barriers to estimation from low-degree polynomials*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


### Low-Degree Polynomial MMSE and Correlation on Euclidean Space

`PaperLib.Statistics.LowDegree.PolynomialMMSE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LowDegree/PolynomialMMSE.lean) · 43 public theorems · 11 definitions · 1,365 lines

This module develops the finite-dimensional $L^2(P)$ Hilbert-space theory of low-degree polynomial estimation on joint measures $P$ on $\mathbb{R}^n \times \mathbb{R}^n$ (represented as `EuclideanSpace ℝ (Fin n) × EuclideanSpace ℝ (Fin n)`), where one estimates the first coordinate $X = z.1$ using degree-$\le D$ multivariate polynomials in the second coordinate $Y = z.2$:

1. **Core quantities**: `Statistics.polyEvalSnd`, `Statistics.polyCoordCorr`, `Statistics.polyCorr`, `Statistics.polyMMSE`, and `Statistics.trivialMMSE`, together with nonnegativity and degree monotonicity (`polyMMSE_anti_degree`, `polyCoordCorr_mono_degree`, `polyCorr_mono_degree`).
2. **Finite-dimensional $L^2(P)$ orthogonal projection**: `Statistics.lowDegreePolySubspace`, proved finite-dimensional via a linear map from a submodule of `MvPolynomial.restrictTotalDegree (Fin n) ℝ D`, yielding exact Pythagorean identities equating `polyCoordCorr`, `polyCorr`, and `polyMMSE` to norms and residual norms of `Submodule.starProjection`, as well as `polyMMSE_zero_eq_trivialMMSE`, `polyMMSE_le_trivialMMSE`, and `polyCorr_sq_add_trivialMMSE`.
3. **Independence characterization and canonical witnesses**: exact collapse under `IndepFun Prod.fst Prod.snd P`, linear-signal separation witnesses (`Y = X`) under both Rademacher and standard Gaussian laws (`polyMMSE P 0 = 1 > 0 = polyMMSE P 1`), and independent-noise witnesses (`X ⊥ Y`) in dimension 1.

**Main declarations**

- `Statistics.polyEvalSnd`, `Statistics.polyCoordCorr`, `Statistics.polyCorr`, `Statistics.polyMMSE`, `Statistics.trivialMMSE`, `Statistics.lowDegreePolySubspace`.
- `Statistics.polyMMSE_nonneg`, `Statistics.polyCoordCorr_nonneg`, `Statistics.polyCorr_nonneg`, `Statistics.polyMMSE_anti_degree`, `Statistics.polyCoordCorr_mono_degree`, `Statistics.polyCorr_mono_degree`.
- `Statistics.polyCoordCorr_eq_norm_starProjection`, `Statistics.polyCorr_eq_sqrt_sum_norm_starProjection_sq`, `Statistics.polyMMSE_eq_sum_norm_sub_starProjection_sq`, `Statistics.polyCorr_sq_eq_sum_polyCoordCorr_sq`, `Statistics.polyMMSE_eq_sub_sum_polyCoordCorr_sq`, `Statistics.polyMMSE_eq_sub_polyCorr_sq`, `Statistics.polyMMSE_zero_eq_trivialMMSE`, `Statistics.polyMMSE_le_trivialMMSE`, `Statistics.polyCorr_sq_add_trivialMMSE`, `Statistics.polyMMSE_add_polyCorr_sq`, `Statistics.polyMMSE_eq_trivialMMSE_sub_polyCorr_sq`, `Statistics.trivialMMSE_sub_polyMMSE`.
- `Statistics.polyMMSE_eq_trivialMMSE_of_indepFun`, `Statistics.polyCoordCorr_eq_zero_of_indepFun`, `Statistics.polyCorr_eq_zero_of_indepFun`.
- `Statistics.rademacherDiagMeasure`, `Statistics.gaussianDiagMeasure`, `Statistics.rademacherProdMeasure`, `Statistics.exists_polyMMSE_one_lt_polyMMSE_zero`, `Statistics.exists_indep_polyCorr_zero_polyMMSE_eq_trivialMMSE`.

**Literature-linked results**

- *theorem, exact match* — Low-degree polynomial minimum mean squared error (MMSE) and degree-D correlation Corr_{≤ D} via finite-dimensional L²(P) orthogonal projection onto total-degree-≤ D polynomials, with Pythagorean identity MMSE_{≤ D} = MMSE_{≤ 0} - Corr_{≤ D}². (5 declarations; Schramm & Wein 2022)

**Sources**: [Schramm & Wein 2022](https://doi.org/10.1214/22-aos2179), *Computational barriers to estimation from low-degree polynomials*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


