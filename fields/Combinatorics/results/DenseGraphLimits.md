# Dense Graph Limits

Area `PaperLib.Combinatorics.DenseGraphLimits` of DeepMind's PaperLib: 34 modules, 1,267 public theorems, 231 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostMeasurePreserving` | 20 | Almost Measure-Preserving Graphon Pullbacks and Interval Scaling |
| `BlockModelLDP` | 3 | Large Deviation Principle for Stochastic Block Models |
| `BlockModelSampling` | 15 | Block-Conditional Graphon Sampling and SBM Large Deviation Lower Bound |
| `BlockModelUpper` | 6 | Large Deviation Upper Bound for Stochastic Block Models |
| `BollobasClique` | 30 | Bollobás's Piecewise-Linear Triangle Homomorphism Density Bound |
| `ChatterjeeVaradhan` | 15 | Chatterjee--Varadhan Large Deviation Principle for Binomial Random Graphs |
| `ColorBuckets` | 22 | Color-Bucket Edge Partitions and Frieze--Kannan Bucket Estimates |
| `Commonality` | 34 | Ramsey Multiplicity and Common Graphs |
| `CycleCommonality` | 8 | Alternating 2-Block Kernel and Cycle Commonality |
| `DeterministicGraphon` | 24 | Deterministic Graphons and Graphon Representation by Symmetric Relations |
| `FiniteRankKernel` | 65 | Finite-Rank Symmetric Kernels |
| `FractionalIsomorphism/Approximation` | 9 | Finite-Graph Approximation of Fractionally Isomorphic Graphons |
| `FractionalIsomorphism/Equitable` | 24 | Fractional Isomorphism, Equitable Partitions, and Regularization |
| `FractionalIsomorphism/Quotient` | 31 | Common Quotient Graphons via Tree Profile Pair Measures |
| `FractionalIsomorphism/RoundingApproximation` | 9 | Cut-Distance Bounds for Matrix/Step Graphons and Coarse-Equitable Rounding |
| `FractionalIsomorphism/TreeMoments` | 61 | Rooted Tree Moments and Tree Profile Laws for Graphons |
| `GeneralizedHolder` | 16 | Generalized Hölder Inequality, Chatterjee–Diaconis, and Lubetzky–Zhao Theorems |
| `GraphonFunctionals` | 48 | Graphon Summary Functionals, Kernel Clipping, and Linear Synthesis Geometry |
| `GraphonOperator` | 28 | Graphon Integral Operators, Rayleigh Supremum, and Step-Matrix Kernels |
| `GraphonOperatorExt` | 38 | Integral Operators and Operator Norm of Symmetric Kernels and Graphons |
| `HomDensitySampling` | 67 | Induced Subgraph Densities in Finite Graphs, Concentration, Variance, and Sampling Convergence |
| `InducedDensity` | 48 | Induced Subgraph Densities of Graphons |
| `KernelDensity` | 84 | Symmetric-Kernel Homomorphism Densities, Signed Kernels, and Integral Operators |
| `KernelOperations` | 61 | Symmetric-Kernel Operations: Constants, Dilation, Regularity, and Tensor Products |
| `Operations` | 49 | Algebraic and Metric Operations on Graphons |
| `PureGraphon` | 18 | Pure Graphons, Twin-Free Quotients, and Permutation-Ergodic Graph Laws |
| `Quasirandom` | 90 | Degree Profiles, Regular Graphons, and Chung–Graham–Wilson Quasirandomness |
| `RateFunction` | 49 | Graphon Relative-Entropy Rate Functionals |
| `Spectrum/Basic` | 52 | Graphon Spectral Operators, Nonzero Multiplicity, and Isometric Invariance |
| `Spectrum/Cospectral` | 26 | Graphon Cospectrality and Spectral Equivalences |
| `Spectrum/ParsevalCycle` | 53 | Parseval Identity, Trace Moments, and Cycle Homomorphism Densities |
| `StochasticBlockModel` | 86 | Stochastic Block Models, Step Graphons, and Step-Matrix Rate Functions |
| `WalshKernel` | 12 | Four-Block Walsh Kernel and Jagger--Šťovíček--Thomason Spectral-Cycle Bounds |
| `WeightedSampling` | 66 | Weighted Graphs, Two-Stage Graphon Sampling, and Edge Rounding |

### Almost Measure-Preserving Graphon Pullbacks and Interval Scaling

`PaperLib.Combinatorics.DenseGraphLimits.AlmostMeasurePreserving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/AlmostMeasurePreserving.lean) · 20 public theorems · 2 definitions · 670 lines

Pulling back a graphon `U` on `(Ω, μ)` along a map `φ : Ω' → Ω` that is almost measure preserving (`φ_* μ' ≪ μ` with `d(φ_* μ')/dμ ≤ 1 + ε` `μ`-a.e.) preserves measurable graphon representatives up to null sets and distorts the cut distance by at most `2 * ε`. The metric bound is proved on `(Ω × ℝ, μ ⊗ vol)` by comparing `Ω × [0, 1)` against `{(x, t) | 0 ≤ t < D(x)}` for a Borel representative `D` of `d(φ_* μ')/dμ`, gluing the identity on their intersection with an atomless standard Borel isomorphism between their symmetric differences.

**Main declarations**

- `DenseGraphLimits.nullMeasurable_uncurry_comap_of_aemeasurable`, `DenseGraphLimits.nullMeasurable_uncurry_comap`, `DenseGraphLimits.exists_graphon_ae_eq_of_nullMeasurable_ae`, `DenseGraphLimits.exists_graphon_ae_eq_of_nullMeasurable`, `DenseGraphLimits.exists_graphon_ae_eq_comap_of_nullMeasurable`: null-measurable pullback stability and canonical Borel graphon representatives.
- `DenseGraphLimits.cutDist_comap_le_of_rnDeriv_le`, `DenseGraphLimits.cutDist_comap_ae_eq_le_of_rnDeriv_le`, `DenseGraphLimits.cutDist_comap_mk_le_of_rnDeriv_le`, `DenseGraphLimits.cutDist_comap_nullMeasurable_le_of_rnDeriv_le`, `DenseGraphLimits.cutDist_le_of_aeEq_comap_of_rnDeriv_le`, `DenseGraphLimits.cutDist_comap_eq_zero_of_rnDeriv_le_one`: quantitative `2 * ε` pullback bound.
- `DenseGraphLimits.cutDist_comap_subtype_le`: subspace-deletion bound on standard Borel spaces.
- `DenseGraphLimits.scaleMap`, `DenseGraphLimits.map_volume_scaleMap`, `DenseGraphLimits.cutDist_comap_scale_le`, `DenseGraphLimits.cutDist_comap_scale_one`: unit-interval contraction `x ↦ s * x`, its `2 * (s⁻¹ - 1)` bound, and sharp `s = 1` equality.

**Literature-linked results**

- *theorem, related* — Quantitative 2ε cut-distance pullback estimate from bounded Radon–Nikodym densities and interval contraction stability. (20 declarations; Borgs, Chayes & Lovász 2010; Borgs, Chayes, Lovász et al. 2008)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Borgs, Chayes & Lovász 2010](https://doi.org/10.1007/s00039-010-0044-0), *Moments of Two-Variable Functions and the Uniqueness of Graph Limits*; [Borgs, Chayes, Lovász et al. 2008](https://doi.org/10.1016/j.aim.2008.07.008), *Convergent sequences of dense graphs I: Subgraph frequencies, metric properties and testing*


### Large Deviation Principle for Stochastic Block Models

`PaperLib.Combinatorics.DenseGraphLimits.BlockModelLDP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/BlockModelLDP.lean) · 3 public theorems · 0 definitions · 119 lines

This module combines the open-set large deviation lower bound (`hasLDP_lowerBound_sbmQuotLaw`) and closed-set large deviation upper bound (`hasLDP_upperBound_sbmQuotLaw`) to establish the full large deviation principle for the stochastic block model graphon laws `sbmQuotLaw (fun i ↦ n * α i) p` on `GraphonSpaceI` at inverse speed `invSpeed (fun n ↦ (n * ∑ i, α i) ^ 2)` with rate functional `PaperLib.MeasureTheory.lscRegularization (stepMatrixRate αNN hαNN p)`.

**Main declarations**

- `DenseGraphLimits.borgsChayesGaudioPettiSen_speed_tendsto`: divergence of the SBM speed sequence `(n * ∑ i, α i) ^ 2` to `+∞` and eventual positivity.
- `DenseGraphLimits.borgsChayesGaudioPettiSen_ldp`: full `HasLDP` theorem for stochastic block models `sbmQuotLaw (fun i ↦ n * α i) p` on `GraphonSpaceI`.
- `DenseGraphLimits.borgsChayesGaudioPettiSen_ldp_fin_one`: the `k = 1` specialization recovering the Chatterjee–Varadhan rate `graphonRateENNReal (p 0 0)`.

**Literature-linked results**

- *theorem, close match* — Full stochastic block model large deviation principle at speed n² and k = 1 specialization to binomial Erdős–Rényi random graphs. (3 declarations; Borgs, Chayes, Gaudio et al. 2025; Chatterjee & Diaconis 2013; Frieze & Kannan 1999)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Borgs, Chayes, Gaudio et al. 2025](https://doi.org/10.1017/s0963548325000008), *A large deviation principle for block models*; [Chatterjee & Diaconis 2013](https://doi.org/10.1214/13-aos1155), *Estimating and understanding exponential random graph models*; [Frieze & Kannan 1999](https://doi.org/10.1007/s004930050052), *Quick Approximation to Matrices and Applications*


### Block-Conditional Graphon Sampling and SBM Large Deviation Lower Bound

`PaperLib.Combinatorics.DenseGraphLimits.BlockModelSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/BlockModelSampling.lean) · 15 public theorems · 3 definitions · 1,452 lines

Flags: 1 formalization caveat

Given a nonzero integer block-proportion vector `α : Fin k → ℕ` and scaling factor `n : ℕ`, this module constructs the block-conditional sampling measures on the unit interval `I` and on finite simple graphs `SimpleGraph (Fin (∑ i, n * α i))`, proves convergence in probability of sampled step graphons in the cut metric, bounds the Kullback--Leibler divergence against the stochastic block model `sbmGraphLaw (fun i ↦ n * α i) p`, generalizes the finite-space two-atom KL event lower bound to non-full-support reference measures, and derives the open-set large deviation lower bound for `sbmQuotLaw (fun i ↦ n * α i) p` with rate `PaperLib.MeasureTheory.lscRegularization (stepMatrixRate _ _ p)`.

**Main declarations**

- `DenseGraphLimits.blockCellMeasure`, `DenseGraphLimits.instIsProbabilityMeasureBlockCellMeasure`, `DenseGraphLimits.blockCellMeasure_absolutelyContinuous_restrict`, `DenseGraphLimits.blockCellMeasure_absolutelyContinuous_volume`, `DenseGraphLimits.sum_blockCellMeasure_eq_volume`: conditional uniform measures on the cells of `intervalPartition` and exact reconstruction of scaled Lebesgue measure.
- `DenseGraphLimits.blockSamplePointLaw`, `DenseGraphLimits.blockSampleGraphLaw`, `DenseGraphLimits.blockSampleGraphLaw_singleton`, `DenseGraphLimits.blockSampleGraphLaw_real_singleton`: block-conditional point and graph sampling laws.
- `DenseGraphLimits.tendsto_blockSampleGraphLaw_cutDist_inProbability`: convergence in probability of `finiteGraphGraphon G` to `W` in cut distance under `blockSampleGraphLaw`.
- `DenseGraphLimits.klDiv_blockSampleGraphLaw_sbmGraphLaw_le`, `DenseGraphLimits.klDiv_blockSampleGraphLaw_sbmGraphLaw_le_ofReal`: Kullback--Leibler divergence upper bound against `sbmGraphLaw` (including boundary entries `p i j ∈ {0, 1}`).
- `DenseGraphLimits.measureReal_pos_and_mul_log_le_of_klDiv_le_of_ac`: two-atom KL event lower bound on finite probability spaces without full-support assumptions on `P`.
- `DenseGraphLimits.hasLDP_lowerBound_sbmQuotLaw`: open-set large deviation lower bound for `sbmQuotLaw` at speed `(n * ∑ i, α i) ^ 2`.

**Literature-linked results**

- *theorem, close match* — In-probability cut-metric convergence of block-sampled graphs, KL divergence bound, and open-set SBM large deviation lower bound. (15 declarations; Borgs, Chayes, Gaudio et al. 2025; Borgs, Chayes, Lovász et al. 2008)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Borgs, Chayes, Gaudio et al. 2025](https://doi.org/10.1017/s0963548325000008), *A large deviation principle for block models*; [Borgs, Chayes, Lovász et al. 2008](https://doi.org/10.1016/j.aim.2008.07.008), *Convergent sequences of dense graphs I: Subgraph frequencies, metric properties and testing*


### Large Deviation Upper Bound for Stochastic Block Models

`PaperLib.Combinatorics.DenseGraphLimits.BlockModelUpper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/BlockModelUpper.lean) · 6 public theorems · 2 definitions · 1,476 lines

Flags: 1 formalization caveat

This module proves the closed-set large deviation upper bound for stochastic block models `sbmQuotLaw (fun i ↦ n * α i) p` on `GraphonSpaceI` at inverse speed `1 / (n * ∑ i, α i) ^ 2` with rate functional `PaperLib.MeasureTheory.lscRegularization (stepMatrixRate αNN hαNN p)`:

1. **Diagonal-filled SBM graphon** (`sbmDiagFill`): modifying `finiteGraphGraphonOnFin G` on the diagonal `u = v` to match `1` wherever `p (sbmBlockOf a u) (sbmBlockOf a u) = 1` (and `0` otherwise) changes the cut norm by at most `1 / ∑ i, a i` while aligning zero-variance diagonal blocks (`p = 0` or `p = 1`) on the support of `sbmGraphLaw a p`.
2. **Block-refining weak regularity coloring** (`sbm_weak_regularity_coloring`) and **step-matrix rate evaluation** (`stepMatrixRate_stepGraphonAvg_sbmDiagFill_le`): iterating Frieze--Kannan weak regularity from `Finpartition.ofFibers (sbmBlockOf (fun i ↦ n * α i))` yields a coloring `c : Fin N → Fin Kmax` refining `sbmBlockOf` via `β : Fin Kmax → Fin k` (`Kmax = k * 4 ^ ⌈1 / (δ / 2) ^ 2⌉`), whose pulled-back block average lies within cut distance `1 / N + δ / 2` of `finiteGraphGraphon G` and satisfies the `(0, 1)`-filtered `bernoulliRate` bound.
3. **Color-bucket SBM probability bound** (`measureReal_sbmGraphLaw_colorBucketGraphs_le`): decomposing `sbmGraphLaw a p` over `upperColorPairs Kmax`, with factor `1` on `{0, 1}` buckets and `binomial_le_exp_neg_two_mul_bernoulliRate` on `(0, 1)` buckets.
4. **Closed-set LDP upper bound** (`hasLDP_upperBound_sbmQuotLaw`): combining compactness in `GraphonSpaceI`, uniform diagonal regularization, and the union bound over `(c, β, m₀)` on the support of `sbmGraphLaw`.

**Main declarations**

- `DenseGraphLimits.sbmDiagFill`, `DenseGraphLimits.sbmDiagFill_apply`, `DenseGraphLimits.cutNorm_sbmDiagFill_sub_finiteGraphGraphonOnFin_le`
- `DenseGraphLimits.sbm_weak_regularity_coloring`, `DenseGraphLimits.stepMatrixRate_stepGraphonAvg_sbmDiagFill_le`
- `DenseGraphLimits.measureReal_sbmGraphLaw_colorBucketGraphs_le`
- `DenseGraphLimits.hasLDP_upperBound_sbmQuotLaw`

**Literature-linked results**

- *theorem, close match* — Block-refining weak regularity coloring and closed-set large deviation upper bound for stochastic block models. (6 declarations; Borgs, Chayes, Gaudio et al. 2025; Frieze & Kannan 1999; Borgs, Chayes, Lovász et al. 2008)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Borgs, Chayes, Gaudio et al. 2025](https://doi.org/10.1017/s0963548325000008), *A large deviation principle for block models*; [Frieze & Kannan 1999](https://doi.org/10.1007/s004930050052), *Quick Approximation to Matrices and Applications*; [Borgs, Chayes, Lovász et al. 2008](https://doi.org/10.1016/j.aim.2008.07.008), *Convergent sequences of dense graphs I: Subgraph frequencies, metric properties and testing*


### Bollobás's Piecewise-Linear Triangle Homomorphism Density Bound

`PaperLib.Combinatorics.DenseGraphLimits.BollobasClique` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/BollobasClique.lean) · 30 public theorems · 9 definitions · 969 lines

Flags: 2 formalization caveats

Goodman's inequality `2 * x ^ 2 - x ≤ t(K₃, G)` touches the true lower envelope of triangle homomorphism density `t(K₃, G)` at edge density `x = t(K₂, G)` only at `x = 1` and at the balanced complete `t`-partite Turán knots `x = 1 - 1 / t` (`1 ≤ t`), where `t(K₃, K_t) = (t - 1)(t - 2) / t²`. Between consecutive Turán knots `[1 - 1 / t, 1 - 1 / (t + 1)]`, Bollobás (1976) proved that the sharp lower bound on `t(K₃, G)` is **piecewise affine**, given by the secant line `bollobasLine t x` joining the `t`-th and `(t + 1)`-st Turán points.

**Main declarations**

- `DenseGraphLimits.bollobasLine`, `DenseGraphLimits.bollobasTriangleBound`, `DenseGraphLimits.bollobasRegion`, `DenseGraphLimits.mem_bollobasRegion_iff`: supporting secant lines, piecewise-linear triangle lower bound, and admissible density region.
- `DenseGraphLimits.bollobasTriangleBound_zero`, `DenseGraphLimits.bollobasTriangleBound_one`, `DenseGraphLimits.bollobasTriangleBound_eq_bollobasLine_of_mem_Ico`, `DenseGraphLimits.bollobasTriangleBound_eq_bollobasLine_of_mem_Icc`, `DenseGraphLimits.bollobasTriangleBound_one_sub_inv`, `DenseGraphLimits.bollobasLine_le_bollobasTriangleBound`, `DenseGraphLimits.bollobasTriangleBound_nonneg`, `DenseGraphLimits.bollobasTriangleBound_le_one`, `DenseGraphLimits.monotoneOn_bollobasTriangleBound`, `DenseGraphLimits.continuousOn_bollobasTriangleBound`: evaluation and analytical API.
- `DenseGraphLimits.bollobasTriangleBound_sub_two_mul_sq_sub_of_mem_Icc`, `DenseGraphLimits.two_mul_sq_sub_le_bollobasTriangleBound`, `DenseGraphLimits.bollobasTriangleBound_eq_two_mul_sq_sub_iff`, `DenseGraphLimits.one_sub_inv_pair_mem_bollobasRegion`: exact quadratic gap identity above Goodman's bound `2 * x ^ 2 - x` and characterization of equality at Turán knots.
- `DenseGraphLimits.bollobasLine_le_homDensityFin_top_fin_three`, `DenseGraphLimits.bollobasTriangleBound_le_homDensityFin_top_fin_three`, `DenseGraphLimits.homDensityFin_pair_mem_bollobasRegion`, `DenseGraphLimits.bollobasLine_le_homDensity_top_fin_three`, `DenseGraphLimits.bollobasTriangleBound_le_homDensity_top_fin_three`, `DenseGraphLimits.homDensity_pair_mem_bollobasRegion`: Bollobás's bound for finite simple graphs and graphons.
- `DenseGraphLimits.homDensityFin_top_fin_two_top_zmod`, `DenseGraphLimits.homDensityFin_top_fin_three_top_zmod`, `DenseGraphLimits.bollobasTriangleBound_three_fourths`, `DenseGraphLimits.directed_triangle_density_fin_two_lt_bollobasTriangleBound`: Turán tightness on `ZMod t` and counterexample for nonsymmetric/reflexive binary relations.

**Literature-linked results**

- *theorem, close match* — Sharp piecewise-linear triangle lower bound for all finite simple graphs and arbitrary graphons. (30 declarations; Bollobás 1998; Lovász & Simonovits 1983; Razborov 2008; Nikiforov 2010)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Razborov 2008](https://doi.org/10.1017/s0963548308009085), *On the Minimal Density of Triangles in Graphs*; [Lovász & Simonovits 1983](https://doi.org/10.1007/978-3-0348-5438-2_41), *On the number of complete subgraphs of a graph II*; [Nikiforov 2010](https://doi.org/10.1090/s0002-9947-2010-05189-x), *The number of cliques in graphs of given order and size*; [Pikhurko & Razborov 2016](https://doi.org/10.1017/s0963548316000110), *Asymptotic Structure of Graphs with the Minimum Number of Triangles*; [Goodman 1959](https://doi.org/10.1080/00029890.1959.11989408), *On Sets of Acquaintances and Strangers at any Party*


### Chatterjee--Varadhan Large Deviation Principle for Binomial Random Graphs

`PaperLib.Combinatorics.DenseGraphLimits.ChatterjeeVaradhan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/ChatterjeeVaradhan.lean) · 15 public theorems · 1 definitions · 1,197 lines

This module proves the full Chatterjee--Varadhan large deviation principle for binomial random graphs `G(n, p)` pushed forward to the compact cut-metric graphon space `GraphonSpaceI` at speed `1 / n ^ 2` with good rate function `graphonRateENNReal p`, together with its `p = 1 / 2` microcanonical cardinality corollaries and edge-density contraction witnesses:

1. **Graphon-space law of `G(n, p)`** (`binomialRandomGraphonLaw`): pushforward of `SimpleGraph.binomialRandom (Fin n) p` along `G ↦ SeparationQuotient.mk (finiteGraphGraphon G)`, probability measure instance, evaluation on measurable sets, and boundary identifications at `p = 0` (`dirac [W₀]`) and `p = 1` (`dirac [W_{K_n}]`, converging in cut metric at rate `≤ 1 / n` to `[W₁]`).
2. **Chatterjee--Varadhan LDP** (`hasLDP_binomialRandomGraphonLaw`): open-set lower bound for `p ∈ (0, 1)` via `sampleGraph_cutDist_tendsto_inProbability` and the finite-graph KL divergence bound (`RateFunction.lean`); closed-set upper bound via Frieze--Kannan weak regularity colorings and edge-bucket estimates (`ColorBuckets.lean`); and boundary `p ∈ {0, 1}` Dirac/exponential cases.
3. **Uniform `p = 1 / 2` exponential graph counts**: open lower and closed upper asymptotic bounds for `Real.log (Nat.card (A n)) / n ^ 2` for graph families sandwiched between open and closed sets in `GraphonSpaceI`, plus eventual nonemptiness on nonempty open sets.
4. **Concentration and contraction witnesses**: exponential decay outside any cut-metric ball around `[W_p]` for `p ∈ (0, 1)` and continuous contraction along `homDensityOnSpace H` (recovering the exact Bernoulli rate `bernoulliRate p q > 0` for edge density deviations `t(K₂, W_G) ≈ q ≠ p`).

**Main declarations**

- `TauCeti.DenseGraphLimits.binomialRandomGraphonLaw`, `TauCeti.DenseGraphLimits.binomialRandomGraphonLaw_def`, `TauCeti.DenseGraphLimits.measurable_mk_finiteGraphGraphon`, `TauCeti.DenseGraphLimits.binomialRandomGraphonLaw_apply`: graphon-space law of `G(n, p)`.
- `TauCeti.DenseGraphLimits.hasLDP_binomialRandomGraphonLaw`: Chatterjee--Varadhan LDP on `GraphonSpaceI` at speed `1 / n ^ 2` with rate `graphonRateENNReal p` for every `p : I`.
- `TauCeti.DenseGraphLimits.eventually_card_pos_of_isOpen`, `TauCeti.DenseGraphLimits.le_liminf_div_sq_log_card_of_mem_isOpen`, `TauCeti.DenseGraphLimits.le_liminf_div_sq_log_card_of_isOpen`, `TauCeti.DenseGraphLimits.limsup_div_sq_log_card_le_of_isClosed`: asymptotic exponential growth-rate bounds at `p = 1 / 2` for sandwiched finite-graph sets.
- `TauCeti.DenseGraphLimits.exists_pos_inf_graphonRateENNReal_compl_ball`, `TauCeti.DenseGraphLimits.limsup_log_binomialRandom_cutDist_ge_lt_zero`, `TauCeti.DenseGraphLimits.hasLDP_map_homDensityOnSpace`, `TauCeti.DenseGraphLimits.contractedRate_homDensity_top_fin_two`: concentration outside balls around `[W_p]`, contraction principle along `homDensityOnSpace`, and exact edge-density rate witness.

**Literature-linked results**

- *theorem, close match* — Graphon-space large deviation principle for G(n, p), cut-metric concentration around the constant graphon, and continuous homomorphism-density contraction. (15 declarations; Chatterjee & Diaconis 2013; Chatterjee & Dembo 2016; Eldan 2018; Lubetzky & Zhao 2014)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Chatterjee & Diaconis 2013](https://doi.org/10.1214/13-aos1155), *Estimating and understanding exponential random graph models*; [Lubetzky & Zhao 2014](https://doi.org/10.1002/rsa.20536), *On replica symmetry of large deviations in random graphs*; [Chatterjee & Dembo 2016](https://doi.org/10.1016/j.aim.2016.05.017), *Nonlinear large deviations*; [Eldan 2018](https://doi.org/10.1007/s00039-018-0461-z), *Gaussian-width gradient complexity, reverse log-Sobolev inequalities and nonlinear large deviations*


### Color-Bucket Edge Partitions and Frieze--Kannan Bucket Estimates

`PaperLib.Combinatorics.DenseGraphLimits.ColorBuckets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/ColorBuckets.lean) · 22 public theorems · 7 definitions · 1,071 lines

Finite-graph vertex colorings, unordered edge-bucket decompositions of the complete graph on `Fin n`, color-fiber block-average step graphons, and quantitative binomial tail / diagonal regularization estimates supporting the Chatterjee--Varadhan upper bound:

1. **Color pairs and unordered edge buckets** (`upperColorPairs`, `edgeColorPair`, `colorPart`, `orderedPairEdges`, `colorBucketEdges`): partitioning `(⊤ : SimpleGraph (Fin n)).edgeFinset` by ordered color pair `(min (c u) (c v), max (c u) (c v))`, with exact cardinality identities on off-diagonal pairs (`a < b`) and diagonal blocks (`(a, a)`).
2. **Regularity colorings and rate evaluation** (`colorStepGraphon`, `weak_regularity_coloring`, `graphonRate_colorStepGraphon`): realizing Frieze--Kannan weak regularity as a vertex coloring `c : Fin n → Fin (4 ^ ⌈1 / δ ^ 2⌉)` and evaluating `n ^ 2 * graphonRate p (colorStepGraphon ...)` over color rectangles.
3. **Color-bucket probability and diagonal error control** (`colorBucketGraphs`, `measureReal_binomialRandom_colorBucketGraphs_le`, `sum_upperColorPairs_bernoulliRate_ge`): independent binomial product bounds over color buckets and uniform asymptotic control of diagonal-block normalization (`k ^ 2` vs `k * (k - 1)`) via uniform continuity of `bernoulliRate p` on `[0, 1]`.

**Main declarations**

- `TauCeti.DenseGraphLimits.upperColorPairs`, `TauCeti.DenseGraphLimits.edgeColorPair`, `TauCeti.DenseGraphLimits.colorPart`, `TauCeti.DenseGraphLimits.orderedPairEdges`, `TauCeti.DenseGraphLimits.colorBucketEdges`, `TauCeti.DenseGraphLimits.colorStepGraphon`, `TauCeti.DenseGraphLimits.colorBucketGraphs`: color-bucket edge partition and regularity coloring definitions.
- `TauCeti.DenseGraphLimits.weak_regularity_coloring`: Frieze--Kannan weak regularity coloring on `Fin n` with `4 ^ ⌈1 / δ ^ 2⌉` colors.
- `TauCeti.DenseGraphLimits.measureReal_binomialRandom_colorBucketGraphs_le`: exact binomial-bucket probability upper bound under `SimpleGraph.binomialRandom (Fin n) p`.
- `TauCeti.DenseGraphLimits.sum_upperColorPairs_bernoulliRate_ge`: uniform asymptotic comparison between `n ^ 2 * graphonRate p (colorStepGraphon n Kmax c G)` and the color-bucket rate sum.

**Literature-linked results**

- *theorem, related* — Existence of Frieze–Kannan weak regularity vertex colorings and independent binomial bucket entropy upper bounds. (22 declarations; Frieze & Kannan 1999; Chatterjee & Diaconis 2013)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Frieze & Kannan 1999](https://doi.org/10.1007/s004930050052), *Quick Approximation to Matrices and Applications*; [Chatterjee & Diaconis 2013](https://doi.org/10.1214/13-aos1155), *Estimating and understanding exponential random graph models*


### Ramsey Multiplicity and Common Graphs

`PaperLib.Combinatorics.DenseGraphLimits.Commonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/Commonality.lean) · 34 public theorems · 8 definitions · 1,240 lines

For a finite simple graph `H` on vertex set `V` and a host order `n : ℕ`, the **Ramsey multiplicity** `M(H, n)` (`SimpleGraph.ramseyMultiplicity H n`) is the minimum over all host graphs `G : SimpleGraph (Fin n)` of the total number of monochromatic labelled copies `G.labelledCopyCount H + Gᶜ.labelledCopyCount H` (`SimpleGraph.monochromaticLabelledCopyCount H G`).

**Main declarations**

- `SimpleGraph.monochromaticLabelledCopyCount`, `SimpleGraph.ramseyMultiplicity`, `SimpleGraph.mul_ramseyMultiplicity_le_mul_ramseyMultiplicity_succ`, `SimpleGraph.ramseyMultiplicity_div_descFactorial_mono`: monochromatic labelled copy count, Ramsey multiplicity `M(H, n)`, and averaging monotonicity of `M(H, n) / (n)_{|V|}`.
- `TauCeti.DenseGraphLimits.sampleMass_compl`, `TauCeti.DenseGraphLimits.integral_injHomDensity_compl_sampleGraph`, `TauCeti.DenseGraphLimits.ramseyMultiplicity_div_descFactorial_le_homDensity_add_compl`, `TauCeti.DenseGraphLimits.ramseyMultiplicity_div_descFactorial_le_two_pow`: complement sampling symmetry and graphon / random-coloring upper bounds on `M(H, n) / (n)_{|V|}`.
- `SimpleGraph.ramseyMultiplicityConst`, `SimpleGraph.tendsto_ramseyMultiplicity_div_descFactorial`, `SimpleGraph.tendsto_ramseyMultiplicity_div_pow`, `TauCeti.DenseGraphLimits.ramseyMultiplicityConst_le_homDensity_add_compl`, `TauCeti.DenseGraphLimits.ramseyMultiplicityConst_le`: existence and convergence of the Ramsey multiplicity constant `C(H)` and its graphon upper bound.
- `TauCeti.DenseGraphLimits.homDensity_finiteGraphGraphon_compl_sub_homDensityFin_compl_le`, `SimpleGraph.IsCommon`, `TauCeti.DenseGraphLimits.isCommon_of_forall_homDensity_add_compl_unitInterval`, `TauCeti.DenseGraphLimits.isCommon_iff_forall_homDensity_add_compl_unitInterval`, `SimpleGraph.IsCommon.two_pow_le_homDensity_add_compl`, `TauCeti.DenseGraphLimits.isCommon_tfae`: step-graphon complement closeness and full characterization of common graphs.
- `SimpleGraph.isCommon_bot`, `SimpleGraph.isCommon_top_fin_three`, `SimpleGraph.triangleWithPendant`, `SimpleGraph.not_isCommon_triangleWithPendant`, `SimpleGraph.exists_isCommon`, `SimpleGraph.exists_not_isCommon`: positive (edgeless graphs and `K₃` via Goodman's bound) and negative (`K₃` with a pendant edge via Sidorenko's 2-block graphon) commonality witnesses.

**Literature-linked results**

- *theorem, close match* — Equivalence of graph commonality with t(H, W) + t(H, Wᶜ) ≥ 2^(1 - |E(H)|), Goodman commonality of K₃, and failure of commonality for a triangle with a pendant edge. (34 declarations; Jagger, Šťovíček & Thomason 1996; Lovász & Szegedy 2006; Sidorenko 1993)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Jagger, Šťovíček & Thomason 1996](https://doi.org/10.1007/bf01300130), *Multiplicities of subgraphs*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*; [Sidorenko 1993](https://doi.org/10.1007/bf02988307), *A correlation inequality for bipartite graphs*


### Alternating 2-Block Kernel and Cycle Commonality

`PaperLib.Combinatorics.DenseGraphLimits.CycleCommonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/CycleCommonality.lean) · 8 public theorems · 7 definitions · 1,068 lines

This module constructs the `0`-regular `±1` alternating 2-block symmetric kernel and proves Sidorenko's theorem that every cycle graph `cycleGraph k` (`3 ≤ k`) is common:

1. **Alternating 2-block kernel**: `fin2AlternatingKernel` on `(Fin 2, uniform)` and its unit-interval pullback `halfIntervalAlternatingKernel` on `([0, 1], volume)`, both `0`-regular with cycle homomorphism density `(-1) ^ k` for all `k ≥ 3`.
2. **Cycle commonality for all `k ≥ 3`**: a proof under standard Lean axioms that `(cycleGraph k).IsCommon` holds for every `k ≥ 3`: even cycles follow from the Rayleigh quotient on the top adjacency eigenvalue, and odd cycles follow from rank-1 spectral interlacing of `(2 • A - J) ± J` combined with monotonicity and midpoint clamping of `x ↦ x ^ k`.

**Main declarations**

- `DenseGraphLimits.fin2AlternatingKernel`, `DenseGraphLimits.fin2AlternatingKernel_apply`, `DenseGraphLimits.isRegularOf_zero_fin2AlternatingKernel`, `DenseGraphLimits.kernelHomDensity_cycleGraph_fin2AlternatingKernel`
- `DenseGraphLimits.halfIntervalAlternatingKernel`, `DenseGraphLimits.halfIntervalAlternatingKernel_apply`, `DenseGraphLimits.abs_halfIntervalAlternatingKernel_le_one`, `DenseGraphLimits.isRegularOf_zero_halfIntervalAlternatingKernel`, `DenseGraphLimits.kernelHomDensity_cycleGraph_halfIntervalAlternatingKernel`
- `SimpleGraph.isCommon_cycleGraph`

**Literature-linked results**

- *theorem, close match* — Cycle homomorphism density evaluations on alternating 2-block kernels and proof that every cycle graph C_k (k ≥ 3) is common. (8 declarations; Sidorenko 1989; Sidorenko 1993; Jagger, Šťovíček & Thomason 1996)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Jagger, Šťovíček & Thomason 1996](https://doi.org/10.1007/bf01300130), *Multiplicities of subgraphs*; [Sidorenko 1989](https://doi.org/10.1007/bf01139620), *Cycles in graphs and functional inequalities*; [Sidorenko 1993](https://doi.org/10.1007/bf02988307), *A correlation inequality for bipartite graphs*


### Deterministic Graphons and Graphon Representation by Symmetric Relations

`PaperLib.Combinatorics.DenseGraphLimits.DeterministicGraphon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/DeterministicGraphon.lean) · 24 public theorems · 2 definitions · 555 lines

A **deterministic** (or `0`-`1`-valued) graphon on a probability space `(Ω, μ)` is a graphon `W` taking values in `{0, 1}` almost everywhere with respect to `μ.prod μ`. Every measurable symmetric relation `E ⊆ Ω × Ω` defines a canonical `0`-`1`-valued graphon `Graphon.ofRel`, whose infinite `W`-random graph law `infiniteSampleLaw` coincides with pushing forward the i.i.d. vertex-sampling product measure `Measure.infinitePi (fun _ ↦ μ)` along the relation-graph map `x ↦ SimpleGraph.fromRel (fun i j ↦ (x i, x j) ∈ E)`. Conversely, on a standard Borel space with an atomless probability measure (`NullSingletonClass μ`), every deterministic graphon agrees `(μ.prod μ)`-almost everywhere — and hence shares its infinite sampling law — with `Graphon.ofRel` for an irreflexive, symmetric, measurable relation `E`.

**Main declarations**

- `TauCeti.DenseGraphLimits.Graphon.ofRel`, `TauCeti.DenseGraphLimits.Graphon.ofRel_def`, `TauCeti.DenseGraphLimits.Graphon.ofRel_apply`, `TauCeti.DenseGraphLimits.Graphon.ofRel_eq_one_iff`, `TauCeti.DenseGraphLimits.Graphon.ofRel_eq_zero_iff`: indicator graphon of a measurable symmetric relation and its evaluation API.
- `TauCeti.DenseGraphLimits.Graphon.IsDeterministic`, `TauCeti.DenseGraphLimits.Graphon.isDeterministic_def`, `TauCeti.DenseGraphLimits.Graphon.isDeterministic_iff`, `TauCeti.DenseGraphLimits.Graphon.isDeterministic_ofRel`: almost-everywhere `{0, 1}`-valuedness predicate and verification for relation graphons.
- `SimpleGraph.measurable_fromRel_mem`, `TauCeti.DenseGraphLimits.sampleMass_ofRel`, `TauCeti.DenseGraphLimits.infiniteSampleLaw_ofRel_restrictFin_eq`, `TauCeti.DenseGraphLimits.infiniteSampleLaw_ofRel_eq_map_infinitePi`: cylinder probabilities and identification of the infinite sampling law of a relation graphon with the pushforward of `Measure.infinitePi (fun _ ↦ μ)` via `SimpleGraph.fromRel`.
- `TauCeti.DenseGraphLimits.infiniteSampleLaw_eq_of_ae_eq`, `TauCeti.DenseGraphLimits.Graphon.IsDeterministic.exists_rel_infiniteSampleLaw_eq`: almost-everywhere invariance of the infinite sampling law and representation of any deterministic graphon on an atomless standard Borel space by an irreflexive measurable symmetric relation.

**Literature-linked results**

- *theorem, close match* — Identification of infinite W-random graph laws of deterministic graphons on atomless standard Borel spaces with pushforward relation-graph measures. (24 declarations; Aldous 1981; Lovász & Szegedy 2010)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Lovász & Szegedy 2010](https://doi.org/10.1007/978-3-642-14444-8_12), *Regularity Partitions and The Topology of Graphons*; [Aldous 1981](https://doi.org/10.1016/0047-259x(81)90099-3), *Representations for partially exchangeable arrays of random variables*


### Finite-Rank Symmetric Kernels

`PaperLib.Combinatorics.DenseGraphLimits.FiniteRankKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/FiniteRankKernel.lean) · 65 public theorems · 7 definitions · 1,131 lines

A symmetric kernel `K : SymmKernel Ω μ` has **finite rank** (of rank at most `r`) if it decomposes `(μ.prod μ)`-almost everywhere as a finite symmetric sum of outer products of bounded measurable functions: `K x y = ∑ k : Fin r, lam k * phi k x * phi k y`. This module develops the algebraic, pullback, and operator theory of finite-rank symmetric kernels on arbitrary measurable and probability carriers:

1. **Bundled finite-rank kernels and rank predicates** (`SymmKernel.rankOne`, `SymmKernel.ofFiniteRank`, `SymmKernel.IsFiniteRankOf`, `SymmKernel.IsFiniteRank`, `SymmKernel.IsFiniteRankOfPointwise`, `SymmKernel.IsFiniteRankPointwise`): constructors for rank-one and finite-rank symmetric kernels, almost-everywhere and pointwise finite-rank predicates with rank bounds `r : ℕ`, and equivalence with `SymmKernel.ofFiniteRank`.
2. **Vector-space closure, rank monotonicity, and pullback invariance**: rank-zero characterization (`K.IsFiniteRankOf 0 ↔ K =ᵐ[μ.prod μ] 0`), rank-bound monotonicity (`r ≤ s`), closure under scalar multiplication, addition, negation, and subtraction, contravariant pullback invariance along measurable maps (everywhere without measure hypotheses for pointwise finite rank, and along measure-preserving maps for a.e. finite rank), and preservation under two-edge path composition `SymmKernel.pathTwo` and graphon signed kernels `Graphon.signedKernel`.
3. **Step graphons and finite matrix graphons** (`isFiniteRankOf_stepGraphon`, `isFiniteRank_stepGraphon`, `isFiniteRankOf_ofMatrix`, `isFiniteRank_ofMatrix`): every step graphon on a finite measurable partition `P` has rank at most `Fintype.card P.parts ^ 2` via polarization on part indicator functions, and every finite matrix graphon `Graphon.ofMatrix` has finite rank.
4. **Finite-dimensional range of the integral operator** (`SymmKernel.IsFiniteRankOf.exists_integralOp_ae_eq_sum`, `SymmKernel.integralOpAEEq`, `SymmKernel.IsFiniteRankOf.finrank_range_integralOpAEEq_le`): for any `K` with `IsFiniteRankOf r` and any integrable `h : Ω → ℝ`, `K.integralOp h` agrees `μ`-a.e. with a linear combination of the `r` factor functions `phi k`, so the range of the induced linear operator in `Ω →ₘ[μ] ℝ` has `ℝ`-dimension at most `r`.
5. **Positive and sharpness witnesses**: constant graphons `Graphon.const` have rank at most `1` (and strictly rank `1` when `p ≠ 0`), while `K.IsFiniteRankOf 0 ↔ K =ᵐ[μ.prod μ] 0`.

**Main declarations**

- `TauCeti.DenseGraphLimits.SymmKernel.rankOne`, `TauCeti.DenseGraphLimits.SymmKernel.ofFiniteRank`: bundled rank-one and finite-rank symmetric kernels.
- `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRankOf`, `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRank`, `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRankOfPointwise`, `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRankPointwise`: almost-everywhere and pointwise finite-rank predicates with rank bounds.
- `TauCeti.DenseGraphLimits.SymmKernel.isFiniteRankOf_zero`, `TauCeti.DenseGraphLimits.SymmKernel.isFiniteRank_zero`, `TauCeti.DenseGraphLimits.SymmKernel.isFiniteRankOf_zero_iff`, `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRankOf.mono`, `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRankOf.smul`, `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRankOf.add`, `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRankOf.neg`, `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRankOf.sub`, `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRankOf.comap`, `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRankOfPointwise.comap`, `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRankOf.pathTwo`, `TauCeti.DenseGraphLimits.Graphon.IsFiniteRankOf.signedKernel`: structural closure laws.
- `TauCeti.DenseGraphLimits.isFiniteRankOf_stepGraphon`, `TauCeti.DenseGraphLimits.isFiniteRank_stepGraphon`, `TauCeti.DenseGraphLimits.isFiniteRankOf_ofMatrix`, `TauCeti.DenseGraphLimits.isFiniteRank_ofMatrix`: finite rank of step graphons and finite matrix graphons.
- `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRankOf.exists_integralOp_ae_eq_sum`, `TauCeti.DenseGraphLimits.SymmKernel.integralOpAEEq`, `TauCeti.DenseGraphLimits.SymmKernel.IsFiniteRankOf.finrank_range_integralOpAEEq_le`: finite-dimensional range of the integral operator.
- `TauCeti.DenseGraphLimits.isFiniteRankOf_const`, `TauCeti.DenseGraphLimits.isFiniteRank_const`, `TauCeti.DenseGraphLimits.not_isFiniteRankOf_const_zero`: constant-graphon witnesses.

**Literature-linked results**

- *theorem, related* — Finite-rank outer-product integral operator expansion and range dimension bound. (65 declarations; Lovász & Szegedy 2007; Borgs, Chayes, Lovász et al. 2012)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász & Szegedy 2007](https://doi.org/10.1007/s00039-007-0599-6), *Szemerédi's Lemma for the Analyst*; [Borgs, Chayes, Lovász et al. 2012](https://doi.org/10.4007/annals.2012.176.1.2), *Convergent sequences of dense graphs II. Multiway cuts and statistical physics*


### Finite-Graph Approximation of Fractionally Isomorphic Graphons

`PaperLib.Combinatorics.DenseGraphLimits.FractionalIsomorphism.Approximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/FractionalIsomorphism/Approximation.lean) · 9 public theorems · 2 definitions · 1,395 lines

This module proves the finite-graph approximation theorem for fractionally isomorphic graphons (Hladký–Hng): two graphons `U` and `W` on arbitrary probability spaces are fractionally isomorphic if and only if they are simultaneous cut-distance limits of growing sequences of fractionally isomorphic finite simple graphs (and, stronger still, finite simple graphs admitting matched equitable partitions with a common integer quotient matrix).

**Main declarations**

- `DenseGraphLimits.integral_abs_setIntegral_sub_quotient_eq_zero`: exact vanishing of the `L¹` conditional-degree error against `U.quotientGraphon` over any measurable `B`.
- `DenseGraphLimits.AreFractionallyIsomorphic.exists_equitable_graphs_cutDist_le`, `DenseGraphLimits.AreFractionallyIsomorphic.exists_graphs_cutDist_le`: quantitative common-equitable and fractionally isomorphic finite `ε`-approximations on `Fin N` (`N ≥ M`).
- `DenseGraphLimits.AreFractionallyIsomorphic.exists_tendsto_graphs`, `DenseGraphLimits.areFractionallyIsomorphic_iff_exists_equitable_tendsto_graphs`, `DenseGraphLimits.exists_tendsto_graphs_self`: sequential approximation, full equitable-sequence `↔` characterization, and single-graphon approximation corollary.
- `DenseGraphLimits.exists_tendsto_graphs_const_half_top_two`, `DenseGraphLimits.exists_graphs_cutDist_le_top_two_cycleGraph_four`, `DenseGraphLimits.not_exists_equitable_tendsto_graphs_const_zero_half`: concrete non-vacuity and separation witnesses.

**Literature-linked results**

- *theorem, close match* — Characterization of graphon fractional isomorphism via convergent sequences of finite simple graphs with matching equitable quotients. (9 declarations; Grebík & Rocha 2022; Ramana, Scheinerman & Ullman 1994)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Grebík & Rocha 2022](https://doi.org/10.1007/s00493-021-4336-9), *Fractional Isomorphism of Graphons*; [Ramana, Scheinerman & Ullman 1994](https://doi.org/10.1016/0012-365x(94)90241-0), *Fractional isomorphism of graphs*


### Fractional Isomorphism, Equitable Partitions, and Regularization

`PaperLib.Combinatorics.DenseGraphLimits.FractionalIsomorphism.Equitable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/FractionalIsomorphism/Equitable.lean) · 24 public theorems · 14 definitions · 1,458 lines

This module develops finite fractional isomorphism of simple graphs (`SimpleGraph.AreFractionallyIsomorphic`), the realization of any finite tree as a syntactic `RootedTree` (`SimpleGraph.IsTree.exists_rootedTree_iso`), the syntactic characterization of graphon fractional isomorphism and equitable finite-graph graphons, and unconditional $\ell_1$-bounded switching regularization for simple graphs, bipartite Boolean matrices, and block-equitable graphs.

**Main declarations**

- `SimpleGraph.AreFractionallyIsomorphic`, `.refl`, `.symm`, `.trans`, `.card_eq`, `.sum_degree_eq`, `.degree_le_of_forall_degree_le`, `areFractionallyIsomorphic_iff_exists_doublyStochastic`, `AreFractionallyIsomorphic.of_isEquitablePartition`.
- `SimpleGraph.IsTree.exists_rootedTree_iso`, `DenseGraphLimits.areFractionallyIsomorphic_iff_forall_rootedTree`, `DenseGraphLimits.AreFractionallyIsomorphic.of_commonEquitablePartition`, `DenseGraphLimits.AreFractionallyIsomorphic.of_commonEquitablePartition_of_card_eq`.
- `SimpleGraph.exists_regular_of_degree_hamming_le`, `Matrix.exists_bipartite_regular_hamming_le`, `SimpleGraph.exists_equitable_of_block_sizes_le`.
- `SimpleGraph.disjointTriangles`, `SimpleGraph.starFive`, `SimpleGraph.cycleFourPlusIso`, `SimpleGraph.twoMatching` and concrete non-vacuity, separation, and regularization witnesses.

**Literature-linked results**

- *theorem, close match* — Common-equitable-partition criterion for fractional isomorphism of finite-graph graphons and tree-moment separation witnesses. (24 declarations; Ramana, Scheinerman & Ullman 1994; Dvořák 2009; Grebík & Rocha 2022; Tinhofer 1986)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Ramana, Scheinerman & Ullman 1994](https://doi.org/10.1016/0012-365x(94)90241-0), *Fractional isomorphism of graphs*; [Tinhofer 1986](https://doi.org/10.1007/bf02240204), *Graph isomorphism and theorems of Birkhoff type*; [Dvořák 2009](https://doi.org/10.1002/jgt.20461), *On recognizing graphs by numbers of homomorphisms*; [Grebík & Rocha 2022](https://doi.org/10.1007/s00493-021-4336-9), *Fractional Isomorphism of Graphons*


### Common Quotient Graphons via Tree Profile Pair Measures

`PaperLib.Combinatorics.DenseGraphLimits.FractionalIsomorphism.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/FractionalIsomorphism/Quotient.lean) · 31 public theorems · 11 definitions · 1,232 lines

Flags: 1 formalization caveat

This module constructs the weighted pair measure `Graphon.weightedPairMeasure` and canonical tree-profile quotient graphon `Graphon.quotientGraphon` on the compact Polish space `(RootedTree → I, W.treeProfileLaw)`. Fractionally isomorphic graphons induce the same weighted pair measure (`weightedPairMeasure_eq_of_areFractionallyIsomorphic`), so `U.quotientGraphon` simultaneously captures the rectangle integrals of `U` and `W` over all tree-profile measurable rectangles (`rectIntegral_quotientGraphon_eq`, `rectIntegral_quotientGraphon_eq_right`) and approximates conditional degrees over arbitrary measurable sets `B ⊆ RootedTree → I` in `L¹` via tree polynomials (`exists_treePoly_integral_sub_le`, `integral_abs_setIntegral_sub_quotient_le`).

**Main declarations**

- `TauCeti.DenseGraphLimits.Graphon.weightedPairMeasure`, `TauCeti.DenseGraphLimits.Graphon.weightedPairMeasure_le_prod`, `TauCeti.DenseGraphLimits.Graphon.instIsFiniteMeasureWeightedPairMeasure`, `TauCeti.DenseGraphLimits.Graphon.weightedPairMeasure_swap`, `DenseGraphLimits.weightedPairMeasure_eq_of_areFractionallyIsomorphic`: pushforward of the `W`-weighted product measure along `(W.treeProfile, W.treeProfile)`, symmetry, domination by `W.treeProfileLaw.prod W.treeProfileLaw`, and invariance under fractional isomorphism.
- `TauCeti.DenseGraphLimits.Graphon.quotientGraphon`, `TauCeti.DenseGraphLimits.Graphon.quotientGraphon_ae_eq_rnDeriv`, `DenseGraphLimits.rectIntegral_quotientGraphon_eq`, `DenseGraphLimits.rectIntegral_quotientGraphon_eq_right`: canonical Radon–Nikodym quotient graphon on `(RootedTree → I, U.treeProfileLaw)` and exact rectangle-integral correspondence for `U` and any fractionally isomorphic graphon `W`.
- `DenseGraphLimits.TreePoly`, `DenseGraphLimits.TreePoly.evalAlg`, `DenseGraphLimits.TreePoly.parentPoly`, `DenseGraphLimits.integral_mul_evalAlg_treeProfile`, `DenseGraphLimits.exists_treePoly_integral_sub_le`, `DenseGraphLimits.abs_setIntegral_sub_parentPoly_le`, `DenseGraphLimits.integral_abs_setIntegral_sub_parentPoly_le`, `DenseGraphLimits.integral_abs_setIntegral_sub_quotient_le`: tree polynomials on `RootedTree → I`, Stone–Weierstrass `L¹` indicator approximation, and uniform/integrated degree approximation between `U`, `W`, and `U.quotientGraphon`.
- `DenseGraphLimits.weightedPairMeasure_const_half_eq_finiteGraphGraphon_top_two`, `DenseGraphLimits.rectIntegral_quotientGraphon_const_half_eq`, `DenseGraphLimits.rectIntegral_quotientGraphon_finiteGraphGraphon_top_two_eq`, `DenseGraphLimits.rectIntegral_quotientGraphon_const_half_univ`, `DenseGraphLimits.rectIntegral_quotientGraphon_finiteGraphGraphon_top_two_univ`, `DenseGraphLimits.quotientGraphon_const_half_ae_eq`, `DenseGraphLimits.quotientGraphon_finiteGraphGraphon_top_two_ae_eq`, `DenseGraphLimits.weightedPairMeasure_const_zero_ne_const_half`: concrete non-vacuity and separation witnesses on the constant `1/2`, `K₂`, and constant `0` graphons.

**Literature-linked results**

- *theorem, close match* — L¹ conditional-degree approximation of tree-profile quotient graphons via tree polynomials. (31 declarations; Grebík & Rocha 2022; Borgs, Chayes & Lovász 2010)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Grebík & Rocha 2022](https://doi.org/10.1007/s00493-021-4336-9), *Fractional Isomorphism of Graphons*; [Borgs, Chayes & Lovász 2010](https://doi.org/10.1007/s00039-010-0044-0), *Moments of Two-Variable Functions and the Uniqueness of Graph Limits*


### Cut-Distance Bounds for Matrix/Step Graphons and Coarse-Equitable Rounding

`PaperLib.Combinatorics.DenseGraphLimits.FractionalIsomorphism.RoundingApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/FractionalIsomorphism/RoundingApproximation.lean) · 9 public theorems · 7 definitions · 1,436 lines

This module establishes sharp $\ell_1$ vertex-weight perturbation bounds in cut distance for matrix graphons (`Graphon.ofMatrix`), their measurable pullbacks, and general `stepGraphon`s, together with the Hamming-to-cut-distance comparison for finite-graph graphons and probabilistic rounding of fine step graphons into finite simple graphs carrying an exact coarse equitable partition.

**Main declarations**

- `DenseGraphLimits.cutDist_ofMatrix_le_sum_abs_measureReal_sub`: for a symmetric `[0, 1]`-valued matrix `b` on a finite measurable singleton space `κ`, changing the vertex probability measure from `ν₁` to `ν₂` moves `Graphon.ofMatrix` in cut distance by at most `∑ s, |ν₁.real {s} - ν₂.real {s}|`.
- `DenseGraphLimits.cutDist_comap_ofMatrix_le`, `DenseGraphLimits.cutDist_comap_ofMatrix_stepGraphon_le`: pullback and `stepGraphon` specializations bounding the cut distance by the $\ell_1$ fiber-measure discrepancy.
- `DenseGraphLimits.cutDist_finiteGraphGraphon_le_hamming`: the cut distance between two `N`-vertex finite-graph graphons is bounded by their normalized ordered-pair Hamming distance.
- `DenseGraphLimits.exists_equitable_graph_cutDist_comap_ofMatrix_le`, `DenseGraphLimits.exists_equitable_graph_cutDist_stepGraphon_le`: uniformly in the fine partition size `r`, for every `m` and `δ > 0` there is a threshold `N₀` such that any fine weighted configuration on `Fin N` (`N ≥ N₀`) rounds to a finite simple graph `G` whose coarse partition is equitable with prescribed integer degree matrix `D` and whose cut distance to the fine matrix pullback (or `stepGraphon`) is bounded by `δ` plus five times the normalized coarse degree-rounding discrepancy.
- `DenseGraphLimits.cutDist_ofMatrix_const_half_eq_zero`, `DenseGraphLimits.cutDist_ofMatrix_corner_eq`, `DenseGraphLimits.exists_equitable_graph_cutDist_const_half`: concrete non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, related* — Quantitative L¹ measure-perturbation cut-distance inequality and rounding of step graphons to finite equitable graphs. (9 declarations; Grebík & Rocha 2022; Borgs, Chayes, Lovász et al. 2008)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Grebík & Rocha 2022](https://doi.org/10.1007/s00493-021-4336-9), *Fractional Isomorphism of Graphons*; [Borgs, Chayes, Lovász et al. 2008](https://doi.org/10.1016/j.aim.2008.07.008), *Convergent sequences of dense graphs I: Subgraph frequencies, metric properties and testing*


### Rooted Tree Moments and Tree Profile Laws for Graphons

`PaperLib.Combinatorics.DenseGraphLimits.FractionalIsomorphism.TreeMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/FractionalIsomorphism/TreeMoments.lean) · 61 public theorems · 24 definitions · 1,414 lines

This module develops syntactic finite rooted trees (`RootedTree`), their realization as finite simple trees (`RootedTree.toGraph`, `RootedTree.isTree_toGraph`), fractional isomorphism of graphons (`AreFractionallyIsomorphic`), rooted tree homomorphism density profiles (`RootedTree.treeDensity`, `Graphon.treeProfile`), and the induced pushforward profile laws (`Graphon.treeProfileLaw`) on the compact Polish cube `RootedTree → I`, together with concrete regularity and separation witnesses.

**Main declarations**

- `DenseGraphLimits.RootedTree`, `DenseGraphLimits.RootedTree.children`, `DenseGraphLimits.RootedTree.leaf`, `DenseGraphLimits.RootedTree.size`, `DenseGraphLimits.RootedTree.numEdges`, `DenseGraphLimits.RootedTree.merge`, `DenseGraphLimits.RootedTree.Vertex`, `DenseGraphLimits.RootedTree.root`, `DenseGraphLimits.RootedTree.toGraph`, `DenseGraphLimits.RootedTree.isTree_toGraph`: syntactic finite rooted trees with `Encodable`, `Countable`, and `DecidableEq` instances and canonical realization as `SimpleGraph.IsTree`.
- `DenseGraphLimits.AreFractionallyIsomorphic`, `DenseGraphLimits.AreFractionallyIsomorphic.homDensity_eq`, `DenseGraphLimits.AreFractionallyIsomorphic.homDensity_toGraph_eq`: fractional isomorphism of graphons on arbitrary probability spaces.
- `DenseGraphLimits.RootedTree.treeDensity`, `DenseGraphLimits.RootedTree.integral_treeDensity_eq_homDensity`, `DenseGraphLimits.RootedTree.integral_prod_treeDensity_mul_eq_homDensity`: pointwise rooted tree homomorphism density profile and integral/Fubini moment identities.
- `TauCeti.DenseGraphLimits.Graphon.treeProfile`, `TauCeti.DenseGraphLimits.Graphon.treeProfileLaw`, `DenseGraphLimits.treeProfileLaw_eq_of_areFractionallyIsomorphic`: tree profile map and pushforward Borel probability law on `RootedTree → I`, with uniqueness under fractional isomorphism.
- `DenseGraphLimits.RootedTree.treeDensity_of_forall_integral_eq`, `DenseGraphLimits.homDensity_fin_isTree_of_forall_integral_eq`, `DenseGraphLimits.areFractionallyIsomorphic_const_half_finiteGraphGraphon_top_two`, `DenseGraphLimits.treeProfileLaw_const_half_eq_finiteGraphGraphon_top_two`, `DenseGraphLimits.cutDist_const_half_finiteGraphGraphon_top_two`, `DenseGraphLimits.cutDist_const_half_finiteGraphGraphon_top_two_pos`, `DenseGraphLimits.not_areFractionallyIsomorphic_const_zero_half`: regular tree-density evaluation and concrete non-vacuity and separation witnesses comparing the constant `1/2` graphon, the complete `K₂` graphon, and the constant `0` graphon.

**Literature-linked results**

- *theorem, close match* — Invariance of rooted-tree profile laws under fractional isomorphism and explicit witnesses. (61 declarations; Grebík & Rocha 2022; Dvořák 2009)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Grebík & Rocha 2022](https://doi.org/10.1007/s00493-021-4336-9), *Fractional Isomorphism of Graphons*; [Dvořák 2009](https://doi.org/10.1002/jgt.20461), *On recognizing graphs by numbers of homomorphisms*; [Ramana, Scheinerman & Ullman 1994](https://doi.org/10.1016/0012-365x(94)90241-0), *Fractional isomorphism of graphs*


### Generalized Hölder Inequality, Chatterjee–Diaconis, and Lubetzky–Zhao Theorems

`PaperLib.Combinatorics.DenseGraphLimits.GeneralizedHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/GeneralizedHolder.lean) · 16 public theorems · 2 definitions · 1,220 lines

This module establishes three foundational variational results for graphons and their homomorphism densities under standard Lean axioms:

1. **Finite-product Hölder inequality and Finner's bound**: `DenseGraphLimits.lintegral_prod_le_prod_lintegral_rpow`, `DenseGraphLimits.homDensity_le_integral_rpow_of_maxDegree_le`, and `DenseGraphLimits.homDensity_le_integral_pow_maxDegree` prove Finner's generalized Hölder bound `t(F, W) ≤ (∫ W^r)^{e(F)/r}` whenever every vertex degree of `F` is at most `r`.
2. **AM–GM edge-power bound and Chatterjee–Diaconis replica symmetry**: `DenseGraphLimits.homDensity_le_integral_pow_edges`, `DenseGraphLimits.ae_eq_const_of_homDensity_eq_integral_pow_edges`, `DenseGraphLimits.chatterjeeDiaconis_le_sSup`, `DenseGraphLimits.chatterjeeDiaconis_sup_eq`, and `DenseGraphLimits.chatterjeeDiaconis_eq_const_of_isMax` show that for `θ ≥ 0` and `p ∈ (0, 1)`, the exponential random graph variational problem reduces to constant graphons, with every maximizer equal to a constant graphon class.
3. **Lubetzky–Zhao replica-symmetry criterion**: `DenseGraphLimits.monotoneOn_Icc_of_convexOn_of_le`, `DenseGraphLimits.monotoneOn_Icc_of_convexOn_zero_nonneg`, `DenseGraphLimits.lubetzkyZhao_graphonRate_ge`, `DenseGraphLimits.lubetzkyZhao_graphonRateOnSpace_ge`, `DenseGraphLimits.lubetzkyZhao_unique_minimizer`, and `DenseGraphLimits.lubetzkyZhao_unique_minimizer_of_strict` show that whenever a continuous convex minorant of `x ↦ I_p(x^{1/Δ(F)})` agrees with `I_p(T^{1/e(F)})` at `T^{Δ(F)/e(F)}`, the minimum entropy rate subject to `t(F, W) ≥ T` is achieved by the constant graphon `T^{1/e(F)}`, uniquely when supported by a positive-slope line meeting the curve in at most two points with `T^{Δ(F)/e(F)}` as an endpoint.

**Public declarations** (extracted from source; the module docstring lists none)

`lintegral_prod_le_prod_lintegral_rpow`, `homDensity_le_integral_rpow_of_maxDegree_le`, `homDensity_le_integral_pow_maxDegree`, `homDensity_le_integral_pow_edges`, `ae_eq_const_of_homDensity_eq_integral_pow_edges`, `chatterjeeDiaconis_le_sSup`, `chatterjeeDiaconis_sup_eq`, `chatterjeeDiaconis_eq_const_of_isMax`, `monotoneOn_Icc_of_convexOn_of_le`, `monotoneOn_Icc_of_convexOn_zero_nonneg`, `lubetzkyZhao_graphonRate_ge`, `lubetzkyZhao_graphonRateOnSpace_ge`, `lubetzkyZhao_unique_minimizer`, `lubetzkyZhao_unique_minimizer_of_strict`, `lubetzkyZhao_edge_half`, `homDensity_top_fin_three_bounds`

**Literature-linked results**

- *theorem, close match* — Chatterjee–Diaconis free-energy reduction and Lubetzky–Zhao unique constant-graphon replica symmetry criterion. (16 declarations; Finner 1992; Chatterjee & Diaconis 2013; Lubetzky & Zhao 2014; Hatami 2010)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Finner 1992](https://doi.org/10.1214/aop/1176989534), *A Generalization of Holder's Inequality and Some Probability Inequalities*; [Chatterjee & Diaconis 2013](https://doi.org/10.1214/13-aos1155), *Estimating and understanding exponential random graph models*; [Lubetzky & Zhao 2014](https://doi.org/10.1002/rsa.20536), *On replica symmetry of large deviations in random graphs*; [Hatami 2010](https://doi.org/10.1007/s11856-010-0005-1), *Graph norms and Sidorenko's conjecture*


### Graphon Summary Functionals, Kernel Clipping, and Linear Synthesis Geometry

`PaperLib.Combinatorics.DenseGraphLimits.GraphonFunctionals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/GraphonFunctionals.lean) · 48 public theorems · 10 definitions · 569 lines

Flags: 2 formalization caveats

This module develops three reusable components on top of `TauCeti.DenseGraphLimits.Graphon` and `TauCeti.DenseGraphLimits.SymmKernel` over an arbitrary probability space `(Ω, μ)`:

1. **Symmetric-kernel clipping to `[0, 1]`** (`SymmKernel.clipToGraphon`): pointwise clamping `x, y ↦ max 0 (min 1 (K x y))` projects any bounded symmetric kernel onto a genuine graphon, acts as the identity on graphons, and is pointwise and `L²`-nonexpansive toward every graphon.
2. **Summary functionals on graphons** (`Graphon.edgeDensity`, `Graphon.triangleDensity`, `Graphon.wedgeDensity`, `Graphon.clusteringCoeff`): canonical definitions for edge density `t(K₂, W)`, triangle density `t(K₃, W)`, two-star (wedge) density `∫ W.degree(x)² dμ(x)`, and global clustering coefficient `t(K₃, W) / s(W)` (totalized to `0` when `s(W) ≤ 0`), together with `[0, 1]` bounds, constant-graphon evaluations, and the structural bound `W.triangleDensity ≤ W.wedgeDensity`.
3. **Finite-agent linear synthesis and `L²` Gram geometry** (`DenseGraphLimits.featureKernel`, `DenseGraphLimits.linearSynthesis`, `DenseGraphLimits.gramMatrix`, `DenseGraphLimits.crossMoment`, `DenseGraphLimits.l2Risk`): augmented feature families `(1, w₀, …, w_{J-1})`, linear kernel syntheses `∑ i, β i • Φ i`, symmetric positive-semidefinite Gram matrices, cross-moment vectors, and the exact quadratic expansion of the squared `L²` synthesis risk.

**Main declarations**

- `TauCeti.DenseGraphLimits.SymmKernel.clipToGraphon`, `TauCeti.DenseGraphLimits.SymmKernel.clipToGraphon_toSymmKernel`, `TauCeti.DenseGraphLimits.SymmKernel.abs_clipToGraphon_sub_le`, `TauCeti.DenseGraphLimits.SymmKernel.l2sq_clipToGraphon_sub_le`: pointwise `[0, 1]` clipping of symmetric kernels and its pointwise and `L²` contraction bounds.
- `TauCeti.DenseGraphLimits.Graphon.edgeDensity`, `TauCeti.DenseGraphLimits.Graphon.triangleDensity`, `TauCeti.DenseGraphLimits.Graphon.wedgeDensity`, `TauCeti.DenseGraphLimits.Graphon.triangleDensity_le_wedgeDensity`, `TauCeti.DenseGraphLimits.Graphon.clusteringCoeff`: summary functionals and elementary bounds.
- `DenseGraphLimits.featureKernel`, `DenseGraphLimits.linearSynthesis`, `DenseGraphLimits.gramMatrix`, `DenseGraphLimits.gramMatrix_posSemidef`, `DenseGraphLimits.crossMoment`, `DenseGraphLimits.l2Risk`, `DenseGraphLimits.l2Risk_eq_quadratic`: finite-agent linear synthesis and quadratic `L²` risk geometry.
- `TauCeti.DenseGraphLimits.Graphon.const_half_unitInterval_functionals`: non-degenerate concrete witness on the Lebesgue unit interval `(I, volume)`.

**Literature-linked results**

- *theorem, related* — Positive semidefiniteness of kernel feature Gram matrices and exact quadratic expansion of L² synthesis risk. (48 declarations; Lovász & Szegedy 2006; Borgs, Chayes, Lovász et al. 2008)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*; [Borgs, Chayes, Lovász et al. 2008](https://doi.org/10.1016/j.aim.2008.07.008), *Convergent sequences of dense graphs I: Subgraph frequencies, metric properties and testing*


### Graphon Integral Operators, Rayleigh Supremum, and Step-Matrix Kernels

`PaperLib.Combinatorics.DenseGraphLimits.GraphonOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/GraphonOperator.lean) · 28 public theorems · 5 definitions · 756 lines

This module builds on the Hilbert–Schmidt scalar integral operator `TauCeti.DenseGraphLimits.SymmKernel.integralCLM` to establish uniform operator-norm bounds for bounded kernels and graphons, the Rayleigh-quotient largest eigenvalue and Perron–Frobenius operator-norm identity for nonnegative kernels, the Bochner Hilbert-space-valued integral operator `TauCeti.DenseGraphLimits.SymmKernel.toVectorL2CLM` on $L^2(\mu; H)$ without separability assumptions on $H$, and symmetric-matrix step kernels and graphons on the unit interval.

**Main declarations**

- `TauCeti.DenseGraphLimits.SymmKernel.norm_integralCLM_le_of_abs_le`, `TauCeti.DenseGraphLimits.Graphon.norm_integralCLM_le_one`: uniform operator-norm bounds on probability spaces and contraction property of graphon integral operators.
- `TauCeti.DenseGraphLimits.SymmKernel.largestEigenvalue`, `TauCeti.DenseGraphLimits.SymmKernel.largestEigenvalue_def`, `TauCeti.DenseGraphLimits.SymmKernel.inner_integralCLM_le_largestEigenvalue_mul_norm_sq`, `TauCeti.DenseGraphLimits.SymmKernel.largestEigenvalue_eq_norm_integralCLM_of_nonneg`, `TauCeti.DenseGraphLimits.Graphon.largestEigenvalue_eq_norm_integralCLM`, `TauCeti.DenseGraphLimits.Graphon.largestEigenvalue_nonneg`, `TauCeti.DenseGraphLimits.Graphon.largestEigenvalue_le_one`: Rayleigh supremum and Perron–Frobenius operator-norm identity for nonnegative kernels and graphons.
- `TauCeti.DenseGraphLimits.SymmKernel.toVectorL2CLM`, `TauCeti.DenseGraphLimits.SymmKernel.coeFn_toVectorL2CLM`, `TauCeti.DenseGraphLimits.SymmKernel.norm_toVectorL2CLM_apply_le`, `TauCeti.DenseGraphLimits.SymmKernel.norm_toVectorL2CLM_le`: Bochner Hilbert-space-valued integral operator $T_K \otimes \mathrm{Id}_H$ on $L^2(\mu; H)$ and its sharp operator-norm domination by $\|T_K\|$.
- `TauCeti.DenseGraphLimits.SymmKernel.ofSymmMatrix`, `TauCeti.DenseGraphLimits.Graphon.ofSymmMatrix`, `TauCeti.DenseGraphLimits.Graphon.norm_integralCLM_const_one`, `TauCeti.DenseGraphLimits.Graphon.largestEigenvalue_const_one`: symmetric-matrix step kernels and graphons on the unit interval, together with non-degenerate operator-norm witnesses.

**Literature-linked results**

- *theorem, related* — Operator-norm contraction for graphons and Perron–Frobenius identification of operator norm with the Rayleigh supremum. (28 declarations; Lovász & Szegedy 2007; Borgs, Chayes, Lovász et al. 2012)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász & Szegedy 2007](https://doi.org/10.1007/s00039-007-0599-6), *Szemerédi's Lemma for the Analyst*; [Borgs, Chayes, Lovász et al. 2012](https://doi.org/10.4007/annals.2012.176.1.2), *Convergent sequences of dense graphs II. Multiway cuts and statistical physics*


### Integral Operators and Operator Norm of Symmetric Kernels and Graphons

`PaperLib.Combinatorics.DenseGraphLimits.GraphonOperatorExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/GraphonOperatorExt.lean) · 38 public theorems · 7 definitions · 901 lines

Every bounded symmetric kernel `K : SymmKernel Ω μ` on a finite measure space `(Ω, μ)` induces a self-adjoint bounded linear integral operator `symmKernelOp K : Lp ℝ 2 μ →L[ℝ] Lp ℝ 2 μ` acting by `(T_K f)(x) = ∫ y, K x y * f y ∂μ`. For a graphon `W : Graphon Ω μ` on a probability space, this yields `graphonOp W` and its `L² → L²` operator norm `graphonOpNorm W ∈ [0, 1]`.

**Main definitions**

- `DenseGraphLimits.symmKernelOp`: the `L² → L²` integral operator of a symmetric kernel.
- `DenseGraphLimits.graphonOp`: the `L² → L²` integral operator of a graphon.
- `DenseGraphLimits.graphonOpNorm`: the `L² → L²` operator norm `‖graphonOp W‖`.
- `DenseGraphLimits.graphonOpNormOnSpace`: the quotient lift to `GraphonSpace Ω μ`.
- `DenseGraphLimits.graphonOpNormBCF`: the bounded continuous function on `GraphonSpace Ω μ`.

**Main results**

- `DenseGraphLimits.adjoint_symmKernelOp`: self-adjointness of `symmKernelOp K`.
- `DenseGraphLimits.norm_symmKernelOp_le_cutNorm`: cut-norm bound `‖symmKernelOp K‖ ≤ 6 * (cutNorm μ K) ^ (1 / 3 : ℝ)` for `|K| ≤ 1`.
- `DenseGraphLimits.graphonOpNorm_comap`: invariance under measure-preserving pullbacks.
- `DenseGraphLimits.abs_graphonOpNorm_sub_le_cutDist`: Hölder-`1/3` continuity in `cutDist`.
- `DenseGraphLimits.continuous_graphonOpNormOnSpace`: continuity on `GraphonSpace Ω μ`.
- `DenseGraphLimits.graphonOpNorm_finiteGraphGraphonOnFin`, `DenseGraphLimits.graphonOpNorm_finiteGraphGraphon`, `DenseGraphLimits.graphonOpNorm_finiteGraphGraphon_eq_adjEigenvalues_zero`: spectral bridge identifying the step-graphon operator norm with `ρ(G) / n = λ₁(G) / n`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, related* — Cut-metric continuity of the graphon operator norm and identification with normalized top adjacency eigenvalue λ₁(G)/n. (38 declarations; Lovász & Szegedy 2007; Alon & Naor 2006)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász & Szegedy 2007](https://doi.org/10.1007/s00039-007-0599-6), *Szemerédi's Lemma for the Analyst*; [Alon & Naor 2006](https://doi.org/10.1137/s0097539704441629), *Approximating the Cut-Norm via Grothendieck's Inequality*


### Induced Subgraph Densities in Finite Graphs, Concentration, Variance, and Sampling Convergence

`PaperLib.Combinatorics.DenseGraphLimits.HomDensitySampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/HomDensitySampling.lean) · 67 public theorems · 1 definitions · 1,417 lines

Flags: 1 formalization caveat

This module develops finite induced homomorphism densities $t_{\mathrm{ind}}(F, G)$ alongside the finite-sample concentration, variance, second-moment, Chebyshev, and almost-sure sampling theory for graphon random graphs $G(n, W)$ and the infinite joint sampling law `infiniteSampleLaw W`.

**Main declarations**

- **Finite induced density (`Section 1`)**: `SimpleGraph.indHomDensityFin`, its `_def` / counting / `[0, 1]` / degeneracy / complement / isomorphism API, partition of unity (`SimpleGraph.sum_indHomDensityFin_eq_one`), upward zeta sum (`SimpleGraph.sum_indHomDensityFin_supergraph_eq_injHomDensity`), and Möbius inclusion–exclusion (`SimpleGraph.indHomDensityFin_eq_sum_injHomDensity`, `SimpleGraph.indHomDensityFin_eq_sum_powerset_injHomDensity`).
- **Finite-graph graphon bridge (`Section 2`)**: `DenseGraphLimits.indHomDensity_finiteGraphGraphon_eq`, `DenseGraphLimits.abs_indHomDensity_finiteGraphGraphon_sub_indHomDensityFin_le`, and `DenseGraphLimits.tendsto_indHomDensityFin_of_tendsto_cutDist_finiteGraphGraphon`.
- **Unbiasedness (`Section 3`)**: `SimpleGraph.integral_indHomDensityFin_eq_sum_div`, `SimpleGraph.integral_indHomDensityFin_eq_of_forall`, `DenseGraphLimits.integral_indHomDensityFin_sampleGraph` ($|V| \le m$), and asymptotic unbiasedness for `indHomDensityFin` and `injHomDensity`.
- **Oscillation, McDiarmid sub-Gaussianity & concentration (`Section 4`)**: `SimpleGraph.abs_injHomDensity_sub_le_of_adj_iff`, `SimpleGraph.abs_indHomDensityFin_sub_le_of_adj_iff`, `DenseGraphLimits.hasSubgaussianMGF_injHomDensity_sampleGraph`, `DenseGraphLimits.hasSubgaussianMGF_indHomDensityFin_sampleGraph`, `DenseGraphLimits.sampleGraph_injHomDensity_concentration`, and `DenseGraphLimits.sampleGraph_indHomDensityFin_concentration`.
- **Variance, MSE & Chebyshev (`Section 5`)**: `DenseGraphLimits.sampleGraph_*_variance_le`, `DenseGraphLimits.sampleGraph_*_second_moment_le`, and `DenseGraphLimits.sampleGraph_*_chebyshev` for `injHomDensity`, `indHomDensityFin`, and `homDensityFin`.
- **Almost-sure convergence (`Section 6`)**: `DenseGraphLimits.tsum_sampleGraph_*_tail_ne_top`, `DenseGraphLimits.tendsto_{injHomDensity,indHomDensityFin}_infiniteSampleLaw_ae{,_forall}`, `DenseGraphLimits.tendsto_indHomDensity_finiteGraphGraphon_infiniteSampleLaw_ae_forall`, and `DenseGraphLimits.infiniteSampleLaw_ae_tendsto_all_densities_and_cutDist`.
- **Concrete computations & separating witnesses (`Section 7`)**: edge/non-edge/triangle formulas (`SimpleGraph.indHomDensityFin_*`), Erdős–Rényi expectations under `Graphon.const` (`DenseGraphLimits.integral_*_const`), `SimpleGraph.exists_indHomDensityFin_ne_homDensityFin`, `SimpleGraph.exists_indHomDensityFin_ne_injHomDensity`, and `DenseGraphLimits.exists_indHomDensity_finiteGraphGraphon_ne_indHomDensityFin`.

**Literature-linked results**

- *theorem, close match* — Unbiasedness of injective and induced subgraph densities under graphon random graph sampling G(n, W). (67 declarations; Lovász & Szegedy 2006; Borgs, Chayes, Lovász et al. 2008)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*; [Borgs, Chayes, Lovász et al. 2008](https://doi.org/10.1016/j.aim.2008.07.008), *Convergent sequences of dense graphs I: Subgraph frequencies, metric properties and testing*


### Induced Subgraph Densities of Graphons

`PaperLib.Combinatorics.DenseGraphLimits.InducedDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/InducedDensity.lean) · 48 public theorems · 5 definitions · 958 lines

This module develops induced homomorphism densities $t_{\mathrm{ind}}(F, W)$ of finite simple graphs $F$ in graphons $W$, their Möbius and inclusion--exclusion relationships with ordinary homomorphism densities $t(F, W)$, complement duality, the sharp two-sided $\binom{|V|}{2}$ counting lemma, quotient descent to `GraphonSpace`, and point separation by induced densities.

**Main declarations**

- `TauCeti.DenseGraphLimits.indHomIntegrand`, `TauCeti.DenseGraphLimits.indHomDensity`: induced homomorphism integrand and density $t_{\mathrm{ind}}(F, W)$ on an arbitrary finite vertex type without decidability typeclasses in their signatures.
- `TauCeti.DenseGraphLimits.indHomIntegrand_le_homDensity_integrand`, `TauCeti.DenseGraphLimits.indHomDensity_le_homDensity`, `TauCeti.DenseGraphLimits.indHomDensity_bot_of_eq_one_sub`, `TauCeti.DenseGraphLimits.indHomDensity_eq_of_iso`, `TauCeti.DenseGraphLimits.sum_indHomDensity_eq_one`, `TauCeti.DenseGraphLimits.indHomDensity_fin_eq_sampleMass`, `TauCeti.DenseGraphLimits.sampleGraph_singleton_eq_indHomDensity`: domination by homomorphism density, edgeless-to-complete complement identity, isomorphism invariance, partition of unity over `SimpleGraph V`, and exact identification with the $W$-random graph sampling law on `Fin n`.
- `TauCeti.DenseGraphLimits.sum_indHomDensity_supergraph_eq_homDensity`, `TauCeti.DenseGraphLimits.graphParamMobius_homDensityParam`, `TauCeti.DenseGraphLimits.indHomDensity_eq_sum_homDensity`, `TauCeti.DenseGraphLimits.indHomDensity_eq_sum_powerset_homDensity`: upward zeta sum over supergraphs, Möbius transform identification on `GraphParam`, and inclusion--exclusion over supergraphs and subsets of nonedges on arbitrary finite vertex sets.
- `TauCeti.DenseGraphLimits.indHomIntegrand_compl_of_eq_one_sub`, `TauCeti.DenseGraphLimits.indHomIntegrand_of_eq_one_sub_eq_compl`, `TauCeti.DenseGraphLimits.indHomDensity_compl_of_eq_one_sub`, `TauCeti.DenseGraphLimits.indHomDensity_of_eq_one_sub_eq_compl`, `TauCeti.DenseGraphLimits.indHomDensity_compl_of_ae_eq_one_sub`, `TauCeti.DenseGraphLimits.indHomDensity_compl_eq_of_cutDist_eq_zero`: complement equivariance $t_{\mathrm{ind}}(F^{\mathrm{c}}, 1 - W) = t_{\mathrm{ind}}(F, W)$ and $t_{\mathrm{ind}}(F, 1 - W) = t_{\mathrm{ind}}(F^{\mathrm{c}}, W)$ under pointwise and almost-everywhere complementation, together with complement symmetry on self-complementary graphons.
- `TauCeti.DenseGraphLimits.abs_indHomDensity_sub_le_cutNorm`, `TauCeti.DenseGraphLimits.indHomDensity_coupling_sub_le`, `TauCeti.DenseGraphLimits.abs_indHomDensity_sub_le_cutDist`, `TauCeti.DenseGraphLimits.indHomDensityOnSpace`, `TauCeti.DenseGraphLimits.indHomDensityOnSpace_def`, `TauCeti.DenseGraphLimits.cutDist_eq_zero_iff_forall_indHomDensity_eq_cross`, `TauCeti.DenseGraphLimits.graphonSpace_ext_indHomDensity`: two-sided induced counting lemmas with sharp constant $\binom{|V|}{2}$, descent to `GraphonSpace`, and cross-carrier / quotient separation by induced densities.

**Literature-linked results**

- *theorem, close match* — Cut-distance counting lemma for induced homomorphism densities and characterization of cut-distance zero equivalence. (48 declarations; Lovász & Szegedy 2006; Borgs, Chayes, Lovász et al. 2008)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*; [Borgs, Chayes, Lovász et al. 2008](https://doi.org/10.1016/j.aim.2008.07.008), *Convergent sequences of dense graphs I: Subgraph frequencies, metric properties and testing*


### Symmetric-Kernel Homomorphism Densities, Signed Kernels, and Integral Operators

`PaperLib.Combinatorics.DenseGraphLimits.KernelDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/KernelDensity.lean) · 84 public theorems · 9 definitions · 1,310 lines

This module extends homomorphism densities from `[0, 1]`-valued graphons to general bounded symmetric kernels `K : SymmKernel Ω μ` and develops the signed-kernel expansion and Hilbert–Schmidt operator toolkit used in extremal and Ramsey graph-limit theory:

1. **Symmetric-kernel edge factors and homomorphism densities** (`SymmKernel.edgeFactor`, `kernelHomDensity`): orientation-free edge factors on `Sym2 V` and homomorphism densities `t(F, K)` defined on arbitrary finite vertex types without decidability typeclasses in the signature, matching `homDensity` on `W.toSymmKernel`, satisfying normalization, sign/scalar scaling, isomorphism and embedding invariance, disjoint-union multiplicativity, and explicit small-graph formulas for `K₂`, `K₃`, and `C₄`.
2. **Signed kernels and the universal even-subgraph expansion** (`Graphon.signedKernel`, `SimpleGraph.evenPosSubgraphs`, `two_pow_mul_homDensity_add_compl`, `homDensity_add_compl_eq_sum_evenPosSubgraphs`): passing from a graphon `W` to `U = 2 W - 1` maps complementation to negation (`W.compl.signedKernel = -U`), canceling all odd-edge subgraphs in the expansion of `t(H, W) + t(H, W.compl)` over spanning subgraphs of `H`.
3. **Kernel degrees, Hilbert–Schmidt integral operators, path kernels, and $L^2$-contraction** (`SymmKernel.degree`, `SymmKernel.meanDegree`, `SymmKernel.integralOp`, `SymmKernel.pathTwo`, `SymmKernel.pathThree`): degree profiles, mean degrees, integral operators `T_K h(x) = ∫ K(x, y) h(y) dμ(y)`, bundled two-edge and three-edge path kernels `K^(2)` and `K^(3)`, and Hilbert–Schmidt $L^2$-contraction bounds.

**Main declarations**

- `TauCeti.DenseGraphLimits.SymmKernel.edgeFactor`, `TauCeti.DenseGraphLimits.kernelHomDensity`: edge factors and homomorphism densities for general symmetric kernels.
- `TauCeti.DenseGraphLimits.Graphon.signedKernel`, `SimpleGraph.evenPosSubgraphs`, `TauCeti.DenseGraphLimits.two_pow_mul_homDensity_add_compl`, `TauCeti.DenseGraphLimits.homDensity_add_compl_eq_sum_evenPosSubgraphs`: signed kernel `2W - 1` and the universal even-subgraph expansion for `t(H, W) + t(H, W.compl)`.
- `TauCeti.DenseGraphLimits.SymmKernel.degree`, `TauCeti.DenseGraphLimits.SymmKernel.meanDegree`, `TauCeti.DenseGraphLimits.SymmKernel.integralOp`, `TauCeti.DenseGraphLimits.SymmKernel.pathTwo`, `TauCeti.DenseGraphLimits.SymmKernel.pathThree`: kernel degree, mean degree, integral operator, and bundled path kernels.
- `TauCeti.DenseGraphLimits.SymmKernel.sq_integralOp_le_integral_sq_mul`, `TauCeti.DenseGraphLimits.SymmKernel.abs_integralOp_le_sqrt_integral_sq`, `TauCeti.DenseGraphLimits.SymmKernel.integral_integralOp_sq_le_l2sq_mul`, `TauCeti.DenseGraphLimits.SymmKernel.integral_integralOp_sq_le`, `TauCeti.DenseGraphLimits.SymmKernel.sq_meanDegree_le_integral_degree_sq`, `TauCeti.DenseGraphLimits.SymmKernel.integral_integralOp_degree_sq_le`, `TauCeti.DenseGraphLimits.SymmKernel.l2sq_pathThree_le_l2sq_pathTwo`: Hilbert–Schmidt Cauchy–Schwarz and $L^2$-contraction inequalities.

**Literature-linked results**

- *theorem, related* — Iterated three-edge path kernel evaluation and Hilbert–Schmidt L²-contraction bound. (84 declarations; Jagger, Šťovíček & Thomason 1996; Lovász & Szegedy 2006; Borgs, Chayes, Lovász et al. 2008)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*; [Jagger, Šťovíček & Thomason 1996](https://doi.org/10.1007/bf01300130), *Multiplicities of subgraphs*; [Borgs, Chayes, Lovász et al. 2008](https://doi.org/10.1016/j.aim.2008.07.008), *Convergent sequences of dense graphs I: Subgraph frequencies, metric properties and testing*


### Symmetric-Kernel Operations: Constants, Dilation, Regularity, and Tensor Products

`PaperLib.Combinatorics.DenseGraphLimits.KernelOperations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/KernelOperations.lean) · 61 public theorems · 7 definitions · 1,405 lines

Flags: 1 formalization caveat

This module develops reusable operations and structural homomorphism-density formulas for bounded symmetric kernels `SymmKernel Ω μ` on probability spaces `(Ω, μ)`:

1. **Constant kernels, support restriction, and affine expansion**: `SymmKernel.const`, uniform homomorphism-density bounds `abs_kernelHomDensity_le`, invariance under deleting isolated vertices (`kernelHomDensity_induce_support` and `kernelHomDensity_induce_compl_singleton`), and the subgraph expansion of `kernelHomDensity F (SymmKernel.const μ c + U)` over edge subsets of `F`.
2. **Pullback, matrix kernels, and tensor products**: measure-preserving pullback invariance `kernelHomDensity_comap`, finite symmetric-matrix kernels `SymmKernel.ofMatrix`, binary tensor products `SymmKernel.tensor` and finite-indexed tensor products `SymmKernel.piTensor`, with multiplicativity `kernelHomDensity_tensor` and `kernelHomDensity_piTensor`.
3. **Unit-interval kernel dilation**: scaling a kernel `K : SymmKernel I volume` onto `[0, δ]^2` (`SymmKernel.scaleDown`), yielding `kernelHomDensity F (K.scaleDown δ) = (δ : ℝ) ^ Fintype.card F.support * kernelHomDensity F K`.
4. **Regular kernels and degree-one vertex reduction**: `SymmKernel.IsRegularOf K d` (`∀ᵐ x ∂μ, K.degree x = d`), preservation under pullback and `0`-regular dilation, degree-one vertex elimination `kernelHomDensity_eq_mul_of_degree_eq_one`, and vanishing of `kernelHomDensity F K` for every nonempty acyclic graph `F` in a `0`-regular kernel.

**Main declarations**

- `TauCeti.DenseGraphLimits.SymmKernel.const`, `TauCeti.DenseGraphLimits.SymmKernel.ofMatrix`, `TauCeti.DenseGraphLimits.SymmKernel.tensor`, `TauCeti.DenseGraphLimits.SymmKernel.piTensor`, `TauCeti.DenseGraphLimits.SymmKernel.scaleDown`, `TauCeti.DenseGraphLimits.SymmKernel.IsRegularOf`
- `DenseGraphLimits.abs_kernelHomDensity_le`, `DenseGraphLimits.abs_kernelHomDensity_le_one`, `DenseGraphLimits.kernelHomDensity_induce_support`, `DenseGraphLimits.kernelHomDensity_induce_compl_singleton`, `DenseGraphLimits.homDensity_induce_support`, `DenseGraphLimits.kernelHomDensity_const_add`, `DenseGraphLimits.kernelHomDensity_fromEdgeSet_singleton`, `DenseGraphLimits.kernelHomDensity_comap`, `DenseGraphLimits.kernelHomDensity_tensor`, `DenseGraphLimits.kernelHomDensity_piTensor`, `DenseGraphLimits.kernelHomDensity_scaleDown`, `DenseGraphLimits.kernelHomDensity_eq_mul_of_degree_eq_one`, `DenseGraphLimits.kernelHomDensity_eq_zero_of_isRegularOf_zero_of_isAcyclic`

**Literature-linked results**

- *theorem, related* — Multiplicativity under tensor products, exact scaling under kernel dilation, and vanishing of acyclic homomorphism densities in 0-regular kernels. (61 declarations; Jagger, Šťovíček & Thomason 1996; Lovász & Szegedy 2006)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Jagger, Šťovíček & Thomason 1996](https://doi.org/10.1007/bf01300130), *Multiplicities of subgraphs*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*


### Algebraic and Metric Operations on Graphons

`PaperLib.Combinatorics.DenseGraphLimits.Operations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/Operations.lean) · 49 public theorems · 9 definitions · 956 lines

Although the space of graphons on a probability space `(Ω, μ)` is not closed under arbitrary real linear combinations, it supports three fundamental operations that preserve symmetry, joint measurability, and `[0, 1]`-valuedness:

1. **Complementation and self-complementarity** (`Graphon.compl`, `Graphon.IsSelfComplementary`): pointwise reflection `W.compl x y = 1 - W x y`, which reverses edge presence, negates symmetric kernel and overlaid differences, acts as an involutive cut-distance isometry descending to `graphonSpaceComplEquiv : GraphonSpace Ω μ ≃ᵢ GraphonSpace Ω μ`, forces edge density `1 / 2` on self-complementary graphons, and satisfies Goodman's monochromatic triangle identity with its sharp `1 / 4` Ramsey lower bound.
2. **Convex combinations** (`Graphon.convexComb`): affine interpolation `(1 - t) * U x y + t * W x y` for `t ∈ [0, 1]`, commuting with pullback and complementation, acting linearly on underlying symmetric kernels, and satisfying joint cut-norm convexity, convexity of cut distance to constant graphons, and affine edge density.
3. **Tensor (Kronecker) products** (`Graphon.tensor`): multiplicative tensor product `(U.tensor W) p q = U p.1 q.1 * W p.2 q.2` on `(Ω₁ × Ω₂, μ₁.prod μ₂)`, multiplying constant parameters and homomorphism densities `t(F, U ⊗ W) = t(F, U) * t(F, W)`, commuting up to vanishing cut distance, and satisfying cross-carrier cut-distance subadditivity.

**Main declarations**

- `TauCeti.DenseGraphLimits.Graphon.compl`, `TauCeti.DenseGraphLimits.edgeFactor_compl`, `TauCeti.DenseGraphLimits.Graphon.IsSelfComplementary`: complement, edge-factor formula, and self-complementarity predicate.
- `TauCeti.DenseGraphLimits.Graphon.convexComb`, `TauCeti.DenseGraphLimits.Graphon.tensor`, `TauCeti.DenseGraphLimits.edgeFactor_tensor`: `t`-convex combinations and tensor products.
- `TauCeti.DenseGraphLimits.cutNorm_compl_sub_compl`, `TauCeti.DenseGraphLimits.overlayDiff_compl_compl`, `TauCeti.DenseGraphLimits.cutDist_compl_compl`, `TauCeti.DenseGraphLimits.isometry_compl`, `TauCeti.DenseGraphLimits.graphonSpaceComplEquiv`, `TauCeti.DenseGraphLimits.Graphon.isSelfComplementary_congr`, `TauCeti.DenseGraphLimits.homDensity_top_fin_two_compl`, `TauCeti.DenseGraphLimits.Graphon.IsSelfComplementary.homDensity_top_fin_two_eq_half`: involutive cut-distance isometry of complementation and self-complementary edge density.
- `TauCeti.DenseGraphLimits.homDensity_top_fin_three_add_compl`, `TauCeti.DenseGraphLimits.one_fourth_le_homDensity_top_fin_three_add_compl`, `TauCeti.DenseGraphLimits.homDensity_top_fin_three_add_compl_const_half`: Goodman's monochromatic triangle formula and the sharp `1 / 4` Ramsey bound.
- `TauCeti.DenseGraphLimits.Graphon.toSymmKernel_convexComb`, `TauCeti.DenseGraphLimits.cutNorm_convexComb_sub_convexComb_le`, `TauCeti.DenseGraphLimits.cutNorm_convexComb_sub_le`, `TauCeti.DenseGraphLimits.cutDist_convexComb_const_right_le`, `TauCeti.DenseGraphLimits.homDensity_top_fin_two_convexComb`: kernel linearity, cut-norm and constant-target cut-distance convexity, and affine edge density for convex combinations.
- `TauCeti.DenseGraphLimits.Graphon.tensor_const`, `TauCeti.DenseGraphLimits.homDensity_tensor`, `TauCeti.DenseGraphLimits.cutDist_tensor_comm_eq_zero`, `TauCeti.DenseGraphLimits.cutDist_tensor_left_le`, `TauCeti.DenseGraphLimits.cutDist_tensor_right_le`, `TauCeti.DenseGraphLimits.cutDist_tensor_le_add`: homomorphism-density multiplicativity, commutativity up to cut distance zero, and cross-carrier cut-distance subadditivity.
- `TauCeti.DenseGraphLimits.isSelfComplementary_const_half`, `TauCeti.DenseGraphLimits.not_isSelfComplementary_const_zero`, `TauCeti.DenseGraphLimits.exists_isSelfComplementary`, `TauCeti.DenseGraphLimits.exists_not_isSelfComplementary`: non-vacuity and separation witnesses.

**Literature-linked results**

- *theorem, related* — Multiplicativity of homomorphism densities and cross-carrier cut-distance subadditivity under tensor products. (49 declarations; Borgs, Chayes, Lovász et al. 2008; Goodman 1959)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Borgs, Chayes, Lovász et al. 2008](https://doi.org/10.1016/j.aim.2008.07.008), *Convergent sequences of dense graphs I: Subgraph frequencies, metric properties and testing*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*; [Goodman 1959](https://doi.org/10.1080/00029890.1959.11989408), *On Sets of Acquaintances and Strangers at any Party*


### Pure Graphons, Twin-Free Quotients, and Permutation-Ergodic Graph Laws

`PaperLib.Combinatorics.DenseGraphLimits.PureGraphon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/PureGraphon.lean) · 18 public theorems · 7 definitions · 1,286 lines

A graphon `W` on `(Ω, μ)` is **pure** (`Graphon.IsPure`) when, outside a null set `N`, two points with almost everywhere equal slices `W x · =ᵃᵉ W y ·` are identical. Pure graphons are the canonical representatives of isomorphism classes up to measure-preserving bijection modulo null sets: two pure graphons on atomless standard Borel probability spaces have `cutDist U W = 0` (or equivalently `infiniteSampleLaw U = infiniteSampleLaw W`) iff there exists a modulo-null measure-preserving isomorphism `T : TauCeti.Mod0MeasureIso Ω₁ Ω₂ μ₁ μ₂` intertwining `U` and `W` almost everywhere. Conversely, any graphon on a standard Borel space whose twin relation has product measure zero admits a measure-preserving quotient onto a pure unit-interval graphon.

**Main declarations**

- Pure graphons and isomorphism invariance (`Graphon.IsPure`, `Graphon.IsPure.ae_eq_imp_eq`, `Graphon.IsPure.comap_of_mod0MeasureIso`), optimal zero-cut-distance couplings (`exists_coupling_cutNorm_overlayDiff_eq_zero_of_cutDist_eq_zero`), rigidity (`Graphon.IsPure.exists_mod0MeasureIso_of_cutDist_eq_zero`, `Graphon.IsPure.exists_mod0MeasureIso_of_infiniteSampleLaw_eq`), and pure unit-interval quotients (`Graphon.exists_pure_quotient`).
- Permutation-invariant and permutation-ergodic laws on `SimpleGraph ℕ` (`DenseGraphLimits.IsPermInvariant`, `DenseGraphLimits.IsPermErgodic`, `DenseGraphLimits.isPermInvariant_iff_mem_exchangeableGraphProbabilityMeasures`, `DenseGraphLimits.isPermErgodic_iff_mem_extremePoints`, `TauCeti.DenseGraphLimits.isPermErgodic_infiniteSampleLaw`, `DenseGraphLimits.exists_graphon_of_isPermErgodic`, `DenseGraphLimits.mutuallySingular_of_isPermErgodic_ne`).

**Literature-linked results**

- *theorem, close match* — Pure unit-interval quotient representation and Aldous–Hoover representation of permutation-ergodic infinite random graphs by graphons. (18 declarations; Lovász & Szegedy 2010; Aldous 1981; Borgs, Chayes & Lovász 2010)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Lovász & Szegedy 2010](https://doi.org/10.1007/978-3-642-14444-8_12), *Regularity Partitions and The Topology of Graphons*; [Borgs, Chayes & Lovász 2010](https://doi.org/10.1007/s00039-010-0044-0), *Moments of Two-Variable Functions and the Uniqueness of Graph Limits*; [Aldous 1981](https://doi.org/10.1016/0047-259x(81)90099-3), *Representations for partially exchangeable arrays of random variables*


### Degree Profiles, Regular Graphons, and Chung–Graham–Wilson Quasirandomness

`PaperLib.Combinatorics.DenseGraphLimits.Quasirandom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/Quasirandom.lean) · 90 public theorems · 6 definitions · 992 lines

Forcing two subgraph homomorphism densities in a graphon `W` on `(Ω, μ)` — `t(K₂, W) = p` and `t(C₄, W) = p ^ 4` — forces `W` to agree with the constant Erdős–Rényi graphon `W_p` in cut norm, in cut distance across arbitrary probability carriers, and `(μ.prod μ)`-almost everywhere, forcing `t(F, W) = p ^ e(F)` for every finite simple graph `F` (Thomason, 1987; Chung–Graham–Wilson, 1989; Lovász–Szegedy, 2006).

**Main declarations**

- `TauCeti.DenseGraphLimits.Graphon.degree`, `TauCeti.DenseGraphLimits.Graphon.IsRegularOf`, `TauCeti.DenseGraphLimits.Graphon.IsRegular`, `TauCeti.DenseGraphLimits.homDensity_starGraph`, `TauCeti.DenseGraphLimits.Graphon.isRegularOf_tfae`: degree profile, regularity, and star moments.
- `TauCeti.DenseGraphLimits.SymmKernel.compSq`, `TauCeti.DenseGraphLimits.boxNormFourPow`, `TauCeti.DenseGraphLimits.Graphon.codegree`, `TauCeti.DenseGraphLimits.homDensity_cycleGraph_four_sub_pow_four`, `TauCeti.DenseGraphLimits.cutNorm_pow_four_le_boxNormFourPow`, `TauCeti.DenseGraphLimits.boxNormFourPow_eq_zero_iff_cutNorm_eq_zero`: Hilbert–Schmidt square, box-`4` functional, co-degree kernel, `C₄` deficit identity, and cut-norm domination.
- `TauCeti.DenseGraphLimits.quasirandom_tfae`, `TauCeti.DenseGraphLimits.tendsto_cutDist_const_tfae`, `TauCeti.DenseGraphLimits.tendsto_cutDist_finiteGraphGraphon_const_tfae`: static and sequential Chung–Graham–Wilson equivalences across arbitrary carriers and for finite simple graphs.

**Literature-linked results**

- *theorem, related* — Regular non-quasirandom graphon separation witnesses distinguishing constant regularity from cut-distance closeness to W_{1/2}. (90 declarations; Chung, Graham & Wilson 1989; Thomason 1987; Lovász & Szegedy 2006)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Chung, Graham & Wilson 1989](https://doi.org/10.1007/bf02125347), *Quasi-random graphs*; [Thomason 1987](https://doi.org/10.1016/s0304-0208(08)73063-9), *Pseudo-Random Graphs*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*


### Graphon Relative-Entropy Rate Functionals

`PaperLib.Combinatorics.DenseGraphLimits.RateFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/RateFunction.lean) · 49 public theorems · 4 definitions · 1,318 lines

This module develops the relative-entropy rate functionals governing Chatterjee--Varadhan large deviations of binomial random graphs `G(n, p)` in the cut-metric topology on graphon space:

1. **Pointwise Bernoulli rate** (`bernoulliRate`): scaled binary relative entropy `I_p(u) = (1 / 2) * (-h(u) - u * log p - (1 - u) * log (1 - p))`, its continuity, strict convexity on `[0, 1]`, unique zero at `u = p`, endpoint bound, `p = 1 / 2` specialization, and the exact non-asymptotic Chernoff--Sanov binomial tail bound `(N.choose m) * p ^ m * (1 - p) ^ (N - m) ≤ exp (-2 * N * I_p(m / N))`.
2. **Graphon relative-entropy rate** (`graphonRate`): product-space integral `I_p(W) = ∫ I_p(W(x, y)) d(μ ⊗ μ)`, its invariance under almost-everywhere equality and measure-preserving pullbacks, characterization of `I_p(W) = 0`, and block-average monotonicity `I_p(W_P) ≤ I_p(W)` along measurable finite partitions `P`.
3. **Cut-distance lower semicontinuity and good rate function** (`graphonRateOnSpace`, `graphonRateENNReal`): canonical refining block-average convergence, quantitative cross-carrier cut-distance lower semicontinuity, cut-distance zero invariance, descent to `GraphonSpace Ω μ`, and compactness of sublevel sets on `GraphonSpaceI` (`isGoodRateFunction_graphonRateENNReal`).
4. **Relative entropy of sampled `W`-random graphs** (`klDiv_sampleGraph_binomialRandom_le`, `measureReal_pos_and_mul_log_le_of_klDiv_le`): convexity and Boolean-cube additivity bounding `klDiv (sampleGraph W n) (SimpleGraph.binomialRandom (Fin n) p)` by `n * (n - 1) * I_p(W)`, together with the two-atom Kullback--Leibler event lower bound on finite probability spaces.

**Main declarations**

- `TauCeti.DenseGraphLimits.bernoulliRate`, `TauCeti.DenseGraphLimits.strictConvexOn_bernoulliRate`, `TauCeti.DenseGraphLimits.bernoulliRate_eq_zero_iff`, `TauCeti.DenseGraphLimits.binomial_le_exp_neg_two_mul_bernoulliRate`: pointwise Bernoulli rate, strict convexity on `[0, 1]`, unique root at `p`, and binomial tail inequality.
- `TauCeti.DenseGraphLimits.graphonRate`, `TauCeti.DenseGraphLimits.graphonRate_comap`, `TauCeti.DenseGraphLimits.graphonRate_eq_zero_iff`, `TauCeti.DenseGraphLimits.graphonRate_stepGraphonAvg_le`: graphon relative-entropy rate, pullback invariance, characterization of vanishing rate, and block-average monotonicity.
- `TauCeti.DenseGraphLimits.tendsto_graphonRate_countableStepGraphonAvg`, `TauCeti.DenseGraphLimits.exists_pos_forall_cutDist_lt_graphonRate_sub_le`, `TauCeti.DenseGraphLimits.graphonRate_le_liminf_of_tendsto_cutDist`, `TauCeti.DenseGraphLimits.graphonRate_eq_of_cutDist_eq_zero`: `L¹` block-average convergence, quantitative cross-carrier lower semicontinuity, and cut-distance invariance.
- `TauCeti.DenseGraphLimits.graphonRateOnSpace`, `TauCeti.DenseGraphLimits.graphonRateENNReal`, `TauCeti.DenseGraphLimits.lowerSemicontinuous_graphonRateOnSpace`, `TauCeti.DenseGraphLimits.lowerSemicontinuous_graphonRateENNReal`, `TauCeti.DenseGraphLimits.isGoodRateFunction_graphonRateENNReal`, `TauCeti.DenseGraphLimits.graphonRateENNReal_eq_zero_iff`: quotient rate functionals, lower semicontinuity, good rate function property on `GraphonSpaceI`, and unique zero at `[W_p]`.
- `TauCeti.DenseGraphLimits.klDiv_sampleGraph_binomialRandom_le`, `TauCeti.DenseGraphLimits.klDiv_sampleGraph_binomialRandom_le_sq`, `TauCeti.DenseGraphLimits.measureReal_pos_and_mul_log_le_of_klDiv_le`: KL divergence bound for sampled `W`-random graphs against `G(n, p)` and two-atom KL event lower bound.

**Literature-linked results**

- *theorem, close match* — Goodness of the graphon relative-entropy rate function on GraphonSpaceI and Boolean-cube KL bound for G(n, W) against G(n, p). (49 declarations; Chatterjee & Diaconis 2013; Chatterjee & Dembo 2016; Frieze & Kannan 1999)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Chatterjee & Diaconis 2013](https://doi.org/10.1214/13-aos1155), *Estimating and understanding exponential random graph models*; [Chatterjee & Dembo 2016](https://doi.org/10.1016/j.aim.2016.05.017), *Nonlinear large deviations*; [Frieze & Kannan 1999](https://doi.org/10.1007/s004930050052), *Quick Approximation to Matrices and Applications*


### Graphon Spectral Operators, Nonzero Multiplicity, and Isometric Invariance

`PaperLib.Combinatorics.DenseGraphLimits.Spectrum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/Spectrum/Basic.lean) · 52 public theorems · 3 definitions · 852 lines

Flags: 1 formalization caveat

Let $(\Omega, \mu)$ be a finite measure space and let $K$ be a bounded symmetric kernel (`SymmKernel Ω μ`). Embedding $K$ into $L^2(\mu \otimes \mu)$ via `SymmKernel.toLp` produces a self-adjoint compact Hilbert–Schmidt integral operator $T_K \colon L^2(\mu) \to L^2(\mu)$ (`SymmKernel.integralCLM`) with $\|T_K\| \le \|K\|_{L^2(\mu \otimes \mu)}$ and, when $L^2(\mu)$ is separable, $\|T_K\|_{\mathrm{HS}}^2 = \int K^2\,d(\mu \otimes \mu)$.

**Main declarations**

- `TauCeti.DenseGraphLimits.SymmKernel.memLp_two`, `TauCeti.DenseGraphLimits.SymmKernel.toLp`, `TauCeti.DenseGraphLimits.SymmKernel.toLp_def`, `TauCeti.DenseGraphLimits.SymmKernel.toLp_eq_iff`, `TauCeti.DenseGraphLimits.SymmKernel.coeFn_toLp`, `TauCeti.DenseGraphLimits.SymmKernel.norm_toLp_sq`, `TauCeti.DenseGraphLimits.SymmKernel.inner_toLp`, `TauCeti.DenseGraphLimits.SymmKernel.adjointKernelL2_toLp`: $L^2(\mu \otimes \mu)$ embedding of symmetric kernels and adjoint invariance.
- `TauCeti.DenseGraphLimits.SymmKernel.integralCLM`, `TauCeti.DenseGraphLimits.SymmKernel.integralCLM_def`, `TauCeti.DenseGraphLimits.SymmKernel.coeFn_integralCLM`, `TauCeti.DenseGraphLimits.SymmKernel.integralCLM_eq_iff`, `TauCeti.DenseGraphLimits.SymmKernel.isCompactOperator_integralCLM`, `TauCeti.DenseGraphLimits.SymmKernel.isSelfAdjoint_integralCLM`, `TauCeti.DenseGraphLimits.SymmKernel.norm_integralCLM_le`, `TauCeti.DenseGraphLimits.SymmKernel.inner_integralCLM_right`, `TauCeti.DenseGraphLimits.SymmKernel.inner_integralCLM_left`, `TauCeti.DenseGraphLimits.SymmKernel.hilbertSchmidtNorm_integralCLM_le`, `TauCeti.DenseGraphLimits.SymmKernel.hilbertSchmidtNorm_integralCLM_eq`, `TauCeti.DenseGraphLimits.SymmKernel.l2sq_eq_sq_hilbertSchmidtNorm`: bundled compact self-adjoint Hilbert–Schmidt operator $T_K$ and Hilbert–Schmidt norm identity.
- `TauCeti.DenseGraphLimits.SymmKernel.specMult`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_def`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_zero`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_of_ne_zero`, `TauCeti.DenseGraphLimits.SymmKernel.finiteDimensional_eigenspace`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_pos_iff`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_eq_zero_iff`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_eq_zero_of_opNorm_lt`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_eq_zero_of_norm_toLp_lt`, `TauCeti.DenseGraphLimits.SymmKernel.finite_specMult_ne_zero_of_abs_gt`, `TauCeti.DenseGraphLimits.SymmKernel.countable_specMult_ne_zero`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_neg`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_smul`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_smul_div`: nonzero spectral multiplicity, finiteness, countability, and scaling symmetries.
- `TauCeti.DenseGraphLimits.SymmKernel.specMult_eq_of_linearIsometryEquiv_conj`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_eq_of_surjective_isometry_conj`, `TauCeti.DenseGraphLimits.SymmKernel.integralCLM_comap_compMeasurePreserving`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_comap_of_measurePreserving`: unitary and measure-preserving spectral invariance.
- `TauCeti.DenseGraphLimits.SymmKernel.specMult_zero_kernel`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_const`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_const_half`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_two_smul_finiteGraphGraphonOnFin_top_two`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_finiteGraphGraphonOnFin_top_two`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_finiteGraphGraphon_top_two`, `TauCeti.DenseGraphLimits.SymmKernel.specMult_two_smul_finiteGraphGraphon_top_two`: concrete zero, rank-one constant, and signed two-eigenvalue spectral examples.

**Literature-linked results**

- *theorem, related* — Countability of the nonzero Hilbert–Schmidt spectrum and invariance of nonzero multiplicities under measure-preserving pullbacks. (52 declarations; Lovász & Szegedy 2007; Borgs, Chayes, Lovász et al. 2012)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lovász & Szegedy 2007](https://doi.org/10.1007/s00039-007-0599-6), *Szemerédi's Lemma for the Analyst*; [Borgs, Chayes, Lovász et al. 2012](https://doi.org/10.4007/annals.2012.176.1.2), *Convergent sequences of dense graphs II. Multiway cuts and statistical physics*


### Graphon Cospectrality and Spectral Equivalences

`PaperLib.Combinatorics.DenseGraphLimits.Spectrum.Cospectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/Spectrum/Cospectral.lean) · 26 public theorems · 3 definitions · 967 lines

Two graphons $U \colon \Omega_1^2 \to [0, 1]$ and $W \colon \Omega_2^2 \to [0, 1]$ on arbitrary probability spaces $(\Omega_1, \mu_1)$ and $(\Omega_2, \mu_2)$ (without separability, standard Borel, or atomlessness assumptions) are **cospectral** (`DenseGraphLimits.AreCospectral U W`) if their cycle homomorphism densities $t(C_k, U) = t(C_k, W)$ coincide for every $k \ge 3$.

**Main declarations**

- `TauCeti.DenseGraphLimits.SymmKernel.integralCLM_mem_ker_orthogonal`: range of $T_K$ lies in $(\ker T_K)^\perp$.
- `DenseGraphLimits.AreCospectral`, `DenseGraphLimits.areCospectral_def`, `DenseGraphLimits.areCospectral_iff`, `DenseGraphLimits.AreCospectral.homDensity_cycleGraph_eq`, `DenseGraphLimits.AreCospectral.refl`, `DenseGraphLimits.AreCospectral.symm`, `DenseGraphLimits.AreCospectral.trans`, `DenseGraphLimits.areCospectral_comm`, `DenseGraphLimits.areCospectral_of_cutDist_eq_zero`, `DenseGraphLimits.areCospectral_comap`: graphon cospectrality, equivalence laws, and cut-distance / pullback invariance.
- `DenseGraphLimits.specMult_eq_of_infinite_odd_even_cycle`, `DenseGraphLimits.exists_ker_orth_linearIsometryEquiv_of_specMult_eq`, `DenseGraphLimits.specMult_eq_of_ker_orth_linearIsometryEquiv_conj`, `DenseGraphLimits.cospectral_tfae`, `DenseGraphLimits.areCospectral_iff_specMult_eq`, `DenseGraphLimits.areCospectral_iff_forall_gt_three`, `DenseGraphLimits.AreCospectral.specMult_eq`, `DenseGraphLimits.AreCospectral.l2sq_eq`, `DenseGraphLimits.areCospectral_of_unitary_conj`, `DenseGraphLimits.cospectral_iff_unitary_conj_of_ker_iso`: asymptotic odd/even cycle determination, orthogonal-complement and full-space unitary intertwining, $L^2$-norm invariance, and the unconditional five-way equivalence.
- `DenseGraphLimits.areCospectral_const_half`, `DenseGraphLimits.areCospectral_finiteGraphGraphonOnFin_top_two`, `DenseGraphLimits.not_areCospectral_const_zero_const_half`, `DenseGraphLimits.not_areCospectral_const_half_finiteGraphGraphon_top_two`, `DenseGraphLimits.infinite_odd_cycle_and_not_areCospectral_top_two`, `DenseGraphLimits.areCospectral_and_not_unitary_conj_top_two`: concrete positive, negative, parity-sharpness, and kernel-isometry-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Equivalence of graphon cospectrality with equality of nonzero eigenvalue multiplicities and unitary equivalence under isometric kernels. (26 declarations; Lovász & Szegedy 2007; Borgs, Chayes, Lovász et al. 2012)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lovász & Szegedy 2007](https://doi.org/10.1007/s00039-007-0599-6), *Szemerédi's Lemma for the Analyst*; [Borgs, Chayes, Lovász et al. 2012](https://doi.org/10.4007/annals.2012.176.1.2), *Convergent sequences of dense graphs II. Multiway cuts and statistical physics*


### Parseval Identity, Trace Moments, and Cycle Homomorphism Densities

`PaperLib.Combinatorics.DenseGraphLimits.Spectrum.ParsevalCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/Spectrum/ParsevalCycle.lean) · 53 public theorems · 2 definitions · 984 lines

Let $(\Omega, \mu)$ be a finite measure space and $K$ a bounded symmetric kernel (`SymmKernel Ω μ`) with Hilbert–Schmidt integral operator $T_K$ (`SymmKernel.integralCLM`) and nonzero spectral multiplicity function `SymmKernel.specMult`. Without assuming separability or countability of $(\Omega, \mu)$ or $L^2(\mu)$, spectral diagonalization on $L^2(\mu)$ together with the tensor Hilbert basis `HilbertBasis.prod b b` on $L^2(\mu \otimes \mu)$ expands $K$ and its $L^2$ iterates `MeasureTheory.iteratedKernelL2 K.toLp n` diagonally in the eigenbasis.

**Main declarations**

- `SymmKernel.inner_prod_toLp_eigenbasis_self`, `SymmKernel.inner_prod_toLp_eigenbasis_of_ne`, `SymmKernel.inner_prod_toLp_eigenbasis`, `SymmKernel.inner_prod_iteratedKernelL2_eigenbasis_self`, `SymmKernel.inner_prod_iteratedKernelL2_eigenbasis_of_ne`, `SymmKernel.inner_prod_iteratedKernelL2_eigenbasis`, `SymmKernel.hasSum_eigenbasis_pow_iteratedKernelL2`, `SymmKernel.inner_toLp_iteratedKernelL2_eq_tsum_eigenbasis`, `SymmKernel.hasSum_eigenbasis_sq`, `SymmKernel.summable_eigenbasis_sq`, `SymmKernel.l2sq_eq_tsum_eigenbasis`, `SymmKernel.abs_eigenvalue_le_opNorm`, `SymmKernel.summable_eigenbasis_abs_pow`, `SymmKernel.summable_eigenbasis_pow`, `SymmKernel.exists_eigenbasis_integralCLM` (in `TauCeti.DenseGraphLimits`): eigenbasis and tensor Hilbert basis expansions without separability.
- `SymmKernel.finite_eigenbasis_eq`, `SymmKernel.card_eigenbasis_eq_specMult`, `SymmKernel.summable_specMult_mul_abs_pow`, `SymmKernel.summable_specMult_mul_pow`, `SymmKernel.inner_toLp_iteratedKernelL2_eq_tsum_specMult`, `SymmKernel.l2sq_eq_tsum_specMult`, `Graphon.l2sq_eq_tsum_specMult`, `SymmKernel.tsum_specMult_mul_pow_eq_tsum_subtype`, `SymmKernel.tsum_specMult_mul_abs_pow_eq_tsum_subtype`, `SymmKernel.tsum_specMult_mul_pow_eq_sum_add_tsum_abs_le`: Parseval's theorem, iterated-kernel trace formula, absolute summability, and spectral tail splitting in terms of `specMult`.
- `SimpleGraph.edgeFinset_cycleGraph`, `SimpleGraph.cycleGraph_edgeFinset_card`, `TauCeti.DenseGraphLimits.prod_edgeFactor_cycleGraph`, `SymmKernel.pathChain`, `SymmKernel.pathChain_def`, `SymmKernel.pathChain_zero`, `SymmKernel.pathChain_succ`, `SymmKernel.measurable_pathChain`, `SymmKernel.abs_pathChain_le_of_finite`, `SymmKernel.exists_bound_pathChain`, `SymmKernel.abs_pathChain_le`, `SymmKernel.coeFn_iteratedKernelL2_eq_pathChain`, `SymmKernel.pathChain_succ_right`, `SymmKernel.pathChain_symm`, `SymmKernel.inner_toLp_iteratedKernelL2_eq_integral_pathChain`, `kernelHomDensity_cycleGraph_eq_inner_iteratedKernelL2`, `kernelHomDensity_cycleGraph_eq_tsum_specMult`, `homDensity_cycleGraph_eq_tsum_specMult`, `abs_kernelHomDensity_cycleGraph_le_l2sq_mul`: cycle edge-set characterization, path-chain representatives, and cycle eigenvalue moment formulas.
- `DenseGraphLimits.l2sq_const_half`, `DenseGraphLimits.tsum_specMult_const_half_mul_pow`, `DenseGraphLimits.homDensity_cycleGraph_const_half`, `DenseGraphLimits.homDensity_cycleGraph_const_half_spectral`, `DenseGraphLimits.l2sq_finiteGraphGraphon_top_two`, `DenseGraphLimits.homDensity_cycleGraph_finiteGraphGraphon_top_two`, `DenseGraphLimits.homDensity_cycleGraph_three_finiteGraphGraphon_top_two`, `DenseGraphLimits.homDensity_cycleGraph_four_finiteGraphGraphon_top_two`, `DenseGraphLimits.l2sq_finiteGraphGraphonOnFin_top_two`, `DenseGraphLimits.homDensity_cycleGraph_finiteGraphGraphonOnFin_top_two`: concrete Parseval and cycle witnesses.

**Literature-linked results**

- *theorem, close match* — Spectral power-sum expansion t(C_k, W) = ∑ r^k mult_W(r) and L²-operator-norm cycle density bound. (53 declarations; Lovász & Szegedy 2007; Borgs, Chayes, Lovász et al. 2012)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász & Szegedy 2007](https://doi.org/10.1007/s00039-007-0599-6), *Szemerédi's Lemma for the Analyst*; [Borgs, Chayes, Lovász et al. 2012](https://doi.org/10.4007/annals.2012.176.1.2), *Convergent sequences of dense graphs II. Multiway cuts and statistical physics*


### Stochastic Block Models, Step Graphons, and Step-Matrix Rate Functions

`PaperLib.Combinatorics.DenseGraphLimits.StochasticBlockModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/StochasticBlockModel.lean) · 86 public theorems · 19 definitions · 1,162 lines

Flags: 1 formalization caveat

General definitions and properties for $k$-step graphons, interval and ratio partitions of $[0, 1]$, extended Bernoulli relative entropy `bernoulliKL`, step-matrix rate functionals $J_{\alpha, p}$ and $R_p$, and finite stochastic block models $\mathbb{P}_{a, p}$.

**Main declarations**

- `DenseGraphLimits.ell`, `DenseGraphLimits.bernoulliKL`: the entropy integrand $x \log x$ and extended binary Kullback–Leibler divergence $h_p(r) \in [0, \infty]$.
- `DenseGraphLimits.graphonRateENNReal_eq_half_lintegral_bernoulliKL`, `DenseGraphLimits.lintegral_bernoulliKL_eq_of_cutDist_eq_zero`: integral representation and weak-isomorphism invariance of the Chatterjee–Varadhan rate functional.
- `DenseGraphLimits.chiSet`, `DenseGraphLimits.chiPoint`: extended indicator rate functions on sets and singletons.
- `DenseGraphLimits.RatioPartition`, `DenseGraphLimits.intervalPartition`, `DenseGraphLimits.equipPartition`: ordered measurable partitions of $[0, 1]$ with prescribed part ratios and uniform equipartitions.
- `DenseGraphLimits.IsKStepGraphon`, `DenseGraphLimits.stepGraphonOfPartition`, `DenseGraphLimits.exists_isKStepGraphon_nonconstant`: $k$-step graphons on $[0, 1]$ and canonical representatives.
- `DenseGraphLimits.stepMatrixRate`, `DenseGraphLimits.stepRate`: fixed-ratio step-matrix rate $J_{\alpha, p}$ and simplex-infimized step-graphon rate $R_p$.
- `DenseGraphLimits.sbmBlockOf`, `DenseGraphLimits.sbmWeightedGraph`, `DenseGraphLimits.sbmGraphLaw`, `DenseGraphLimits.sbmQuotLaw`, `DenseGraphLimits.exists_sbmQuotLaw_nonconstant`: finite stochastic block models and non-vacuity witnesses.

**Literature-linked results**

- *theorem, related* — One-block reduction of stochastic block model laws to homogeneous Erdős–Rényi random graphs. (86 declarations; Borgs, Chayes, Gaudio et al. 2025; Chatterjee & Diaconis 2013)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Borgs, Chayes, Gaudio et al. 2025](https://doi.org/10.1017/s0963548325000008), *A large deviation principle for block models*; [Chatterjee & Diaconis 2013](https://doi.org/10.1214/13-aos1155), *Estimating and understanding exponential random graph models*


### Four-Block Walsh Kernel and Jagger--Šťovíček--Thomason Spectral-Cycle Bounds

`PaperLib.Combinatorics.DenseGraphLimits.WalshKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/WalshKernel.lean) · 12 public theorems · 13 definitions · 1,073 lines

This module develops the `4 × 4` block-diagonal `±1` symmetric kernel `DenseGraphLimits.fin4WalshKernel` on `(Fin 4, uniform)` (equal to `+1` on the diagonal and `-1` off the diagonal) and its unit-interval pullback `DenseGraphLimits.quarterIntervalWalshKernel` via the `4`-cell equipartition `TauCeti.unitInterval.cellFin 4`.

**Main declarations**

- `DenseGraphLimits.unitIntervalPairCoding`, `DenseGraphLimits.measurePreserving_unitIntervalPairCoding`
- `DenseGraphLimits.fin4WalshKernel`, `DenseGraphLimits.fin4WalshKernel_apply`, `DenseGraphLimits.isRegularOf_fin4WalshKernel`
- `DenseGraphLimits.quarterIntervalWalshKernel`, `DenseGraphLimits.quarterIntervalWalshKernel_apply`, `DenseGraphLimits.abs_quarterIntervalWalshKernel_le_one`, `DenseGraphLimits.isRegularOf_quarterIntervalWalshKernel`
- `DenseGraphLimits.kernelHomDensity_top_fin_four_fin4WalshKernel`, `DenseGraphLimits.abs_kernelHomDensity_fin4WalshKernel_le_half`, `DenseGraphLimits.abs_kernelHomDensity_fin4WalshKernel_le_fourth`
- `DenseGraphLimits.kernelHomDensity_top_fin_four_quarterIntervalWalshKernel`, `DenseGraphLimits.abs_kernelHomDensity_quarterIntervalWalshKernel_le_half`, `DenseGraphLimits.abs_kernelHomDensity_quarterIntervalWalshKernel_le_fourth`

**Literature-linked results**

- *theorem, close match* — Exact evaluation t(K₄, K) = -1/2 and uniform 1/2 and 1/4 homomorphism-density bounds for the Jagger–Šťovíček–Thomason Walsh kernel. (12 declarations; Jagger, Šťovíček & Thomason 1996)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Jagger, Šťovíček & Thomason 1996](https://doi.org/10.1007/bf01300130), *Multiplicities of subgraphs*


### Weighted Graphs, Two-Stage Graphon Sampling, and Edge Rounding

`PaperLib.Combinatorics.DenseGraphLimits.WeightedSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DenseGraphLimits/WeightedSampling.lean) · 66 public theorems · 13 definitions · 777 lines

A **weighted graph** on a vertex type `V` assigns a symmetric `[0, 1]`-valued weight to each pair of vertices and vanishes on the diagonal. Sampling a simple graph from a graphon `W` on `(Ω, μ)` factors into drawing vertex positions `x : Fin n → Ω` from `μ^{⊗ n}` to form `sampleWeightedGraph W x`, then independently rounding each pair via `roundingMeasure`.

**Main declarations**

- `DenseGraphLimits.WeightedGraph` (`ofSimpleGraph`, `const`, compact/Polish/Borel instances), `DenseGraphLimits.weightedGraphGraphon`, `DenseGraphLimits.continuous_mk_weightedGraphGraphon`.
- `DenseGraphLimits.sampleWeightedGraph`, `DenseGraphLimits.weightedSampleGraphLaw`, `DenseGraphLimits.weightedSampleQuotLaw`, `DenseGraphLimits.weightedSampleQuotLaw_cutDist_tendsto_inProbability`.
- `DenseGraphLimits.edgeWeight`, `DenseGraphLimits.roundingWeight`, `DenseGraphLimits.roundingMeasure`, `DenseGraphLimits.bind_weightedSampleGraphLaw_roundingMeasure`, `DenseGraphLimits.roundingMeasure_ofSimpleGraph`, `DenseGraphLimits.roundingMeasure_const`.

**Literature-linked results**

- *theorem, related* — Factorization of simple-graph G(n, W) sampling through weighted graphon samples and independent Bernoulli edge rounding. (66 declarations; Borgs, Chayes, Lovász et al. 2008; Borgs, Chayes, Lovász et al. 2012; Frieze & Kannan 1999)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Borgs, Chayes, Lovász et al. 2008](https://doi.org/10.1016/j.aim.2008.07.008), *Convergent sequences of dense graphs I: Subgraph frequencies, metric properties and testing*; [Borgs, Chayes, Lovász et al. 2012](https://doi.org/10.4007/annals.2012.176.1.2), *Convergent sequences of dense graphs II. Multiway cuts and statistical physics*; [Frieze & Kannan 1999](https://doi.org/10.1007/s004930050052), *Quick Approximation to Matrices and Applications*


