# Two Sample Test

Area `PaperLib.Statistics.TwoSampleTest` of DeepMind's PaperLib: 18 modules, 715 public theorems, 120 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BernoulliHoeffdingCLT` | 12 | Martingale Central Limit Theorem for Linear-Plus-Quadratic Bernoulli Statistics |
| `BernoulliPrefixFiltration` | 35 | Centered Bernoulli Indicators, Multilinear Moments, and Prefix Filtration |
| `CoupledBernoulliPerm` | 36 | Coupled Bernoulli–Permutation Probability Space and Exact Marginals |
| `CoupledDiscrepancyMoments` | 2 | Moment Bounds for Hypergeometric Discrepancy Sums |
| `DoubleCenteredTransfer` | 13 | Double-Centered Graph Matrix Transfer and Triangular-Truncation Bounds |
| `GraphAsymptotic` | 66 | Asymptotic Regularity Functionals, Sparse Reductions, and Whitened Chi-Squared Identities |
| `GraphDecomposition` | 66 | Orthogonal Mahalanobis Decomposition, Positive Definiteness, and Singularity Counterexamples |
| `GraphPermutation` | 72 | Similarity-Graph Two-Sample Invariants, Gram Identities, and Permutation Moments |
| `GraphPermutationCLT` | 38 | Combinatorial Hoeffding Permutation Central Limit Theorem and Single-View Asymptotics |
| `HeteroscedasticT` | 62 | Heteroscedastic Two-Sample $t$-Statistics and Behrens--Fisher Scale Mixtures |
| `HoeffdingPermutationCLT` | 3 | Hoeffding Combinatorial Central Limit Theorem for Permutation Graph Statistics |
| `HsuDomination` | 15 | Hsu's Stochastic Domination and Student-t Degrees-of-Freedom Monotonicity |
| `KolmogorovSmirnov` | 46 | Two-Sample Kolmogorov–Smirnov Statistic and Survival Distribution |
| `MaximumMeanDiscrepancy` | 54 | Maximum Mean Discrepancy and Characteristic Kernels |
| `NoncentralT` | 18 | Noncentral Student-$t$ Laws for Shifted Two-Sample Pooled $t$-Statistics |
| `PairedSignWilcoxon` | 90 | Finite-Sample Paired Sign, Wilcoxon Signed-Rank, and Group Randomization Tests |
| `PooledVariance` | 59 | Pooled-Variance Two-Sample Student's $t$-Test and Calibration |
| `PriorFreeOptimality` | 28 | Hsu--Scheffé and Banerjee Heteroscedastic Two-Sample Interval Estimators |

### Martingale Central Limit Theorem for Linear-Plus-Quadratic Bernoulli Statistics

`PaperLib.Statistics.TwoSampleTest.BernoulliHoeffdingCLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/BernoulliHoeffdingCLT.lean) · 12 public theorems · 3 definitions · 1,068 lines

Martingale-difference decomposition, predictable quadratic variation convergence in probability, unconditional Lindeberg verification, and Hall–Heyde central limit theorem for linear-plus-quadratic statistics in centered homogeneous Bernoulli indicators `bernoulliCentered p (b u)` under `bernoulliHomMeasure (Fin N) ⟨p, hp0, hp1⟩`:

1. **Statistic, martingale decomposition, and filtration adaptedness**: `bernoulliHoeffdingStat`, prefix coefficients `bernoulliHoeffdingPrefixCoef`, martingale differences `bernoulliHoeffdingMartingaleDiff`, exact telescoping identity `sum_bernoulliHoeffdingMartingaleDiff_eq`, and `isMartingaleDiffArray_bernoulliHoeffding` with respect to `bernoulliPrefixFiltration`.
2. **Predictable quadratic variation convergence in probability**: `rowPredictableQuadVar_bernoulliHoeffding_ae_eq` and `tendsto_measureReal_rowPredictableQuadVar_bernoulliHoeffding` under asymptotic variance `v`, linear third-moment negligibility, edge fourth-moment concentration, two-path linear-quadratic interaction decay, and upper-triangular two-path quadratic decay.
3. **Unconditional Lindeberg condition and martingale Bernoulli CLT**: `isUncondLindebergArray_bernoulliHoeffding` and `tendstoInDistribution_bernoulliHoeffdingStat` concluding convergence in distribution to `gaussianReal 0 v`.

**Main declarations (in `ProbabilityTheory`)**

- `bernoulliHoeffdingStat`, `bernoulliHoeffdingStat_def`, `bernoulliHoeffdingStat_apply`, `bernoulliHoeffdingPrefixCoef`, `bernoulliHoeffdingPrefixCoef_def`, `bernoulliHoeffdingPrefixCoef_apply`, `bernoulliHoeffdingMartingaleDiff`, `bernoulliHoeffdingMartingaleDiff_def`, `bernoulliHoeffdingMartingaleDiff_apply`, `sum_bernoulliHoeffdingMartingaleDiff_eq`, `isMartingaleDiffArray_bernoulliHoeffding`.
- `rowPredictableQuadVar_bernoulliHoeffding_ae_eq`, `tendsto_measureReal_rowPredictableQuadVar_bernoulliHoeffding`.
- `isUncondLindebergArray_bernoulliHoeffding`, `tendstoInDistribution_bernoulliHoeffdingStat`.

**Literature-linked results**

- *theorem, exact match* — Exact martingale-difference telescoping, predictable quadratic variation concentration, unconditional Lindeberg verification, and asymptotic normality of linear-plus-quadratic Bernoulli arrays. (12 declarations; Hall & Heyde 1980; de Jong 1987; Zhu & Chen 2024)

**Sources**: [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Hájek, Šidák & Sen 1999](https://doi.org/10.1016/b978-0-12-642350-1.x5017-6), *Theory of Rank Tests*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [de Jong 1987](https://doi.org/10.1007/bf00354037), *A central limit theorem for generalized quadratic forms*; [Zhu & Chen 2024](https://doi.org/10.3150/23-bej1616), *Limiting distributions of graph-based test statistics on sparse and dense graphs*


### Centered Bernoulli Indicators, Multilinear Moments, and Prefix Filtration

`PaperLib.Statistics.TwoSampleTest.BernoulliPrefixFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/BernoulliPrefixFiltration.lean) · 35 public theorems · 3 definitions · 785 lines

Martingale-filtration and multilinear moment toolkit on the finite homogeneous product Bernoulli space `bernoulliHomMeasure (Fin N) ⟨p, hp0, hp1⟩`:

1. **Centered Bernoulli indicators and single-coordinate integration**: centered indicator `bernoulliCentered p x = 1_{x = true} - p`, quadratic identity, unit bound, and vanishing / variance factorization for integrals against coordinate-update-invariant functions.
2. **Multilinear orthogonality and quadratic/quartic moments**: pair, off-diagonal triple, and off-diagonal quadruple expectations; `bernoulliTrueFinset` deviation and variance; linear, matrix-vector, and quartic bounds; and mean, linear-quadratic orthogonality, and exact second moment of hollow symmetric quadratic forms.
3. **Prefix projection filtration and conditional expectations**: coordinate truncation `bernoulliPrefixProj`, canonical prefix filtration `bernoulliPrefixFiltration N`, prefix strong measurability, coordinate independence, and conditional expectation / variance pull-out laws.

**Main declarations (in `ProbabilityTheory`)**

- `bernoulliCentered`, `bernoulliCentered_sq_eq`, `abs_bernoulliCentered_le_one`, `integral_bernoulliCentered_mul`, `integral_bernoulliCentered_sq_mul`.
- `integral_bernoulliCentered_pair`, `integral_bernoulliCentered_triple_of_ne`, `integral_bernoulliCentered_quadruple_offDiag`, `sum_bernoulliCentered_eq_card_bernoulliTrueFinset_sub`, `integral_sum_mul_bernoulliCentered_sq`, `integral_bernoulliTrueFinset_card_sub_sq`, `integral_sum_sq_mulVec_bernoulliCentered`, `integral_sum_mul_bernoulliCentered_pow_four_eq`, `integral_sum_mul_bernoulliCentered_pow_four_le`, `integral_quadratic_bernoulliCentered_eq_zero`, `integral_linear_mul_quadratic_bernoulliCentered_eq_zero`, `integral_quadratic_bernoulliCentered_sq`.
- `bernoulliPrefixProj`, `bernoulliPrefixFiltration`, `stronglyMeasurable_bernoulliPrefixFiltration_of_prefix`, `indep_comap_eval_bernoulliPrefixFiltration_of_le`, `condExp_bernoulliPrefixFiltration_mul`, `condExp_bernoulliPrefixFiltration_mul_centered_eq_zero`, `condExp_bernoulliPrefixFiltration_mul_centered_sq`.

**Literature-linked results**

- *theorem, close match* — Pair/triple/quadruple multilinear orthogonality of centered Bernoulli variables, exact second moments of hollow symmetric quadratic forms, and prefix filtration conditional expectation pull-out laws. (35 declarations; Hall & Heyde 1980; de Jong 1987; Kallenberg 2021)

**Sources**: [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [de Jong 1987](https://doi.org/10.1007/bf00354037), *A central limit theorem for generalized quadratic forms*


### Coupled Bernoulli–Permutation Probability Space and Exact Marginals

`PaperLib.Statistics.TwoSampleTest.CoupledBernoulliPerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/CoupledBernoulliPerm.lean) · 36 public theorems · 9 definitions · 976 lines

Coupled finite probability space on $(\{ \mathrm{false}, \mathrm{true} \}^N) \times \mathfrak{S}_N$ linking an $N$-tuple of independent $\mathrm{Ber}(p)$ indicators to a uniform random permutation $\sigma \in \mathfrak{S}_N$:

1. **Coupled support set and hypergeometric inclusion ratios**: for $m \le N$ and $\mathbf{b} \in \{\mathrm{false}, \mathrm{true}\}^N$ with $M(\mathbf{b}) = \#\{u \mid b_u = \mathrm{true}\}$, `coupledPermSet N m b` selects permutations satisfying $\sigma(S_X) \subseteq I_1(\mathbf{b})$ if $m \le M(\mathbf{b})$ and $I_1(\mathbf{b}) \subseteq \sigma(S_X)$ otherwise; swap invariance on the active set `coupledActiveSet N m b` yields exact descending-factorial inclusion probabilities for the discrepancy set `coupledDiscrepancySet N m b σ`.
2. **Product Bernoulli and coupled permutation measures**: reusing the canonical product Bernoulli measure `bernoulliHomMeasure (Fin N)` (`PaperLib.Probability.Percolation.BernoulliProduct`), `coupledPermMeasure N m p` defines the coupled joint probability measure whose first-coordinate pushforward is `bernoulliHomMeasure (Fin N) ⟨p, hp0, hp1⟩` and whose second-coordinate pushforward is `Equiv.Perm.uniformMeasure (Fin N)` by $\mathfrak{S}_N$-equivariance.

**Main declarations**

- `ProbabilityTheory.bernoulliTrueFinset`, `ProbabilityTheory.coupledPermSet`, `ProbabilityTheory.coupledActiveSet`, `ProbabilityTheory.coupledDiscrepancyCount`, `ProbabilityTheory.coupledDiscrepancySet`, `ProbabilityTheory.coupledDiscrepancySign`.
- `ProbabilityTheory.ratio_card_filter_subset_coupledDiscrepancySet_eq`, `ProbabilityTheory.ratio_card_filter_subset_coupledDiscrepancySet_le`.
- `ProbabilityTheory.bernoulliProdWeight`, `ProbabilityTheory.integral_bernoulliHomMeasure`, `ProbabilityTheory.bernoulliHomMeasure_map_comp_perm`, `ProbabilityTheory.coupledPermWeight`, `ProbabilityTheory.coupledPermMeasure`, `ProbabilityTheory.instIsFiniteMeasureCoupledPermMeasure`, `ProbabilityTheory.isProbabilityMeasure_coupledPermMeasure`, `ProbabilityTheory.integral_coupledPermMeasure`, `ProbabilityTheory.integral_coupledPermMeasure_cond`, `ProbabilityTheory.coupledPermMeasure_map_fst`, `ProbabilityTheory.integral_fst_coupledPermMeasure`, `ProbabilityTheory.coupledPermMeasure_map_snd`, `ProbabilityTheory.integral_snd_coupledPermMeasure`.

**Literature-linked results**

- *theorem, close match* — Exact descending-factorial hypergeometric inclusion probabilities over coupled permutation supports and exact Bernoulli product and uniform permutation marginals. (37 declarations; Hoeffding 1951; Hájek, Šidák & Sen 1999; Zhu & Chen 2024)

**Sources**: [Hájek, Šidák & Sen 1999](https://doi.org/10.1016/b978-0-12-642350-1.x5017-6), *Theory of Rank Tests*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hoeffding 1951](https://doi.org/10.1214/aoms/1177729545), *A Combinatorial Central Limit Theorem*; [Zhu & Chen 2024](https://doi.org/10.3150/23-bej1616), *Limiting distributions of graph-based test statistics on sparse and dense graphs*


### Moment Bounds for Hypergeometric Discrepancy Sums

`PaperLib.Statistics.TwoSampleTest.CoupledDiscrepancyMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/CoupledDiscrepancyMoments.lean) · 2 public theorems · 0 definitions · 736 lines

Exact $L^2$ expectation bounds over the coupled permutation support `coupledPermSet N m b` for linear vertex discrepancy sums and hollow symmetric quadratic discrepancy sums, eliminating the naive factor-$N$ Cauchy–Schwarz blowup in de-Poissonization arguments:

1. **Linear discrepancy moment (`avg_sum_discrepancy_sq_le`)**: expresses the conditional second moment of $\sum_{u \in D(\mathbf{b}, \sigma)} h(u)$ via the first two descending factorial ratios and bounds it in terms of $d(\mathbf{b}) / |A(\mathbf{b})|$.
2. **Quadratic discrepancy moment (`avg_sum_sum_discrepancy_sq_le`)**: expands the conditional second moment of $\sum_{u, v \in D(\mathbf{b}, \sigma)} M_{uv}$ for hollow symmetric `M` over subsets of cardinality $2$, $3$, and $4$ and bounds it by $(d(\mathbf{b}) / |A(\mathbf{b})|)^2 (4 Q_2 + 4 Q_1 + Q_0)$.

**Main declarations**

- `ProbabilityTheory.avg_sum_discrepancy_sq_le`, `ProbabilityTheory.avg_sum_sum_discrepancy_sq_le`.

**Literature-linked results**

- *theorem, exact match* — Conditional L^2 upper bounds in powers of |card(B) - m| / |A(b)| for linear vertex discrepancy sums and hollow symmetric quadratic discrepancy sums over coupledPermSet. (2 declarations; Hoeffding 1951; Hájek, Šidák & Sen 1999; Zhu & Chen 2024)

**Sources**: [Hájek, Šidák & Sen 1999](https://doi.org/10.1016/b978-0-12-642350-1.x5017-6), *Theory of Rank Tests*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Hoeffding 1951](https://doi.org/10.1214/aoms/1177729545), *A Combinatorial Central Limit Theorem*; [Zhu & Chen 2024](https://doi.org/10.3150/23-bej1616), *Limiting distributions of graph-based test statistics on sparse and dense graphs*


### Double-Centered Graph Matrix Transfer and Triangular-Truncation Bounds

`PaperLib.Statistics.TwoSampleTest.DoubleCenteredTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/DoubleCenteredTransfer.lean) · 13 public theorems · 1 definitions · 980 lines

Finite-sample and asymptotic transfer bounds for double-centered hollow weight matrices $\widehat{\mathbf{W}}$ and strictly upper-triangular projections $L = \mathrm{triu}(\mathbf{A})$ in two-sample permutation graph tests:

1. **Double-centering residual entry and Frobenius bounds**: uniform entrywise bound $|\widehat{W}_{ij} - W_{ij}| \le 5 \max_r |W_{r\cdot}| / (N - 2)$ (`abs_graphDoubleCenteredMatrix_sub_le`), Frobenius residual bound $\|\widehat{\mathbf{W}} - \mathbf{W}\|_{\mathrm{F}}^2 \le 75 (\max_r |W_{r\cdot}|)^2$ (`graphWeightSum2_doubleCenteredMatrix_sub_le`), and transfer of the edge fourth-moment and two-path hub conditions to $\widehat{\mathbf{W}}$ (`tendsto_graphEdgeFourthMomentSum_doubleCentered`, `tendsto_twoPath_doubleCentered`).
2. **Trace-4, Frobenius submultiplicativity, and four-cycle transfer**: Frobenius submultiplicativity `graphWeightSum2_mul_le`, Minkowski triangle inequality `sqrt_graphWeightSum2_add_le`, the symmetric hollow trace-4 decomposition `graphWeightSum2_sq_le_graphFourCycleSum_add`, and asymptotic vanishing of $\|\widehat{\mathbf{W}}^2\|_{\mathrm{F}}^2$ (`tendsto_graphWeightSum2_doubleCentered_sq`).
3. **Elementary $S_4$ triangular-truncation bound**: strictly upper-triangular truncation `graphUpperTri`, entrywise inner-product formula `graphUpperTri_mul_transpose_apply`, the Schatten-4 / trace-4 bound $\|L L^{\mathsf{T}}\|_{\mathrm{F}}^2 \le 13 \|\mathbf{A}^2\|_{\mathrm{F}}^2$ (`graphWeightSum2_upperTri_mul_transpose_le`), and asymptotic transfer to $\widehat{\mathbf{W}}$ (`tendsto_upperTri_mul_transpose_doubleCentered`).

**Main declarations**

- `ProbabilityTheory.abs_graphDoubleCenteredMatrix_sub_le`, `ProbabilityTheory.graphWeightSum2_doubleCenteredMatrix_sub_le`, `ProbabilityTheory.tendsto_graphEdgeFourthMomentSum_doubleCentered`, `ProbabilityTheory.tendsto_twoPath_doubleCentered`.
- `ProbabilityTheory.graphWeightSum2_mul_le`, `ProbabilityTheory.sqrt_graphWeightSum2_add_le`, `ProbabilityTheory.graphWeightSum2_sq_le_graphFourCycleSum_add`, `ProbabilityTheory.tendsto_graphWeightSum2_doubleCentered_sq`.
- `ProbabilityTheory.graphUpperTri`, `ProbabilityTheory.graphUpperTri_def`, `ProbabilityTheory.graphUpperTri_apply`, `ProbabilityTheory.graphUpperTri_mul_transpose_apply`, `ProbabilityTheory.graphWeightSum2_upperTri_mul_transpose_le`, `ProbabilityTheory.tendsto_upperTri_mul_transpose_doubleCentered`.

**Literature-linked results**

- *theorem, exact match* — Uniform entrywise and Frobenius bounds between W and its double-centered hollow matrix, transfer of fourth-moment/two-path/four-cycle conditions, and the 13*||A^2||_F^2 upper-triangular trace-4 inequality. (13 declarations; Zhu & Chen 2024; Chen & Friedman 2017; Horn & Johnson 2012)

**Sources**: [Hájek, Šidák & Sen 1999](https://doi.org/10.1016/b978-0-12-642350-1.x5017-6), *Theory of Rank Tests*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Zhu & Chen 2024](https://doi.org/10.3150/23-bej1616), *Limiting distributions of graph-based test statistics on sparse and dense graphs*; [Chen & Friedman 2017](https://doi.org/10.1080/01621459.2016.1147356), *A New Graph-Based Two-Sample Test for Multivariate and Object Data*


### Asymptotic Regularity Functionals, Sparse Reductions, and Whitened Chi-Squared Identities

`PaperLib.Statistics.TwoSampleTest.GraphAsymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/GraphAsymptotic.lean) · 66 public theorems · 17 definitions · 931 lines

Flags: 1 formalization caveat

Asymptotic sample-ratio and hub/cycle regularity theory for multi-view weighted similarity-graph two-sample permutation tests:

1. **Asymptotic regularity functionals, correlation matrices, and whitened statistics**: edge fourth-moment sum `graphEdgeFourthMomentSum`, Lyapunov third-moment ratio `graphLyapunovThirdMomentRatio`, maximum vertex degree ratio `graphMaxDegreeRatio`, maximum centered hub ratio `graphMaxHubRatio`, aggregated multi-view weight matrix `graphAggregatedMatrix`, cross-view two-path hub sum `graphTwoPathHubSum`, 4-cycle sum `graphFourCycleSum` and active 4-cycle count `graphFourCycleCount`, scale-invariant view correlation matrix `covToCorrMatrix`, and whitened permutation statistic vectors `multiViewWhitenedW`, `multiViewWhitenedDiff`, and `multiViewWhitenedVec`.
2. **Asymptotic equivalence of the double-centered Frobenius norm and sparse-graph sufficient bounds**: finite-sample and asymptotic proofs under standard Lean axioms that vanishing maximum degree ratio ($\max_i |W_{i\cdot}^{(s)}| / \sqrt{W_2^{(s,s)}} \to 0$) implies $(W_1^{(s)})^2 / (N(N - 1) W_2^{(s,s)}) \to 0$, $\widetilde{W}_3^{(s,s)} / ((N - 2) W_2^{(s,s)}) \to 0$, and $\|\widehat{\mathbf{W}}^{(s)}\|_{\mathrm{F}}^2 / W_2^{(s,s)} \to 1$, together with bounded-degree sparse similarity-graph ($k$-NNG / $k$-MST) reductions for the fourth-moment, Lyapunov third-moment, degree, two-path hub, and four-cycle regularity functionals.
3. **Star-graph $K_{1, N - 1}$ hub counterexample**: proof under standard Lean axioms that the unweighted star graph has diverging maximum degree ratio $\max_i |W_{i\cdot}| / \sqrt{W_2} = \sqrt{(N - 1)/2} \to \infty$ and identically vanishing within-sample component $\widehat{\mathbf{W}} = 0$ and $\mathrm{Var}(U_w) = 0$.
4. **Standard Gaussian squared-norm $\chi^2_{2S}$ law**: pushforward of $\mathcal{N}(\mathbf{0}_{2S}, \mathbf{I}_{2S})$ under $\|\cdot\|_2^2$ equals `chiSquaredMeasure (2 * S)`.

**Main declarations**

- `ProbabilityTheory.graphEdgeFourthMomentSum`, `ProbabilityTheory.graphLyapunovThirdMomentSum`, `ProbabilityTheory.graphLyapunovThirdMomentRatio`, `ProbabilityTheory.graphMaxAbsRowSum`, `ProbabilityTheory.graphMaxDegreeRatio`, `ProbabilityTheory.graphMaxAbsCenteredRowSum`, `ProbabilityTheory.graphMaxHubRatio`, `ProbabilityTheory.graphAggregatedMatrix`, `ProbabilityTheory.graphVertexHubFactor`, `ProbabilityTheory.graphTwoPathHubSum`, `ProbabilityTheory.graphFourCycleSum`, `ProbabilityTheory.graphFourCycleCount`, `ProbabilityTheory.covToCorrMatrix`, `ProbabilityTheory.multiViewWhitenedW`, `ProbabilityTheory.multiViewWhitenedDiff`, `ProbabilityTheory.multiViewWhitenedVec`, `ProbabilityTheory.norm_sq_multiViewWhitenedW_eq_mahalanobisForm`, `ProbabilityTheory.norm_sq_multiViewWhitenedDiff_eq_mahalanobisForm`, `ProbabilityTheory.norm_sq_multiViewWhitenedVec_eq_multiViewTestStat`.
- `ProbabilityTheory.tendsto_graphWeightSum1_sq_div_of_tendsto_graphMaxDegreeRatio`, `ProbabilityTheory.tendsto_graphCenteredWeight3_div_of_tendsto_graphMaxDegreeRatio`, `ProbabilityTheory.graphEdgeFourthMomentSum_le_of_row_sum_sq_le`, `ProbabilityTheory.graphLyapunovThirdMomentRatio_le_graphMaxHubRatio`, `ProbabilityTheory.tendsto_graphLyapunovThirdMomentRatio_of_tendsto_graphMaxHubRatio`, `ProbabilityTheory.tendsto_graphMaxDegreeRatio_of_sparse_bounds`, `ProbabilityTheory.abs_graphTwoPathHubSum_le`, `ProbabilityTheory.tendsto_graphTwoPathHubSum_of_sparse_bounds`, `ProbabilityTheory.abs_graphFourCycleSum_le_mul_graphFourCycleCount`, `ProbabilityTheory.tendsto_graphFourCycleSum_of_sparse_bounds`.
- `ProbabilityTheory.starGraphWeightMatrix`, `ProbabilityTheory.starGraphWeightMatrix_eq_additiveDegreeWeightMatrix`, `ProbabilityTheory.graphMaxDegreeRatio_starGraphWeightMatrix`, `ProbabilityTheory.tendsto_graphMaxDegreeRatio_starGraphWeightMatrix_atTop`, `ProbabilityTheory.graphDoubleCenteredMatrix_starGraphWeightMatrix`.
- `ProbabilityTheory.map_norm_sq_multivariateGaussian_one`.

**Literature-linked results**

- *theorem, exact match* — Asymptotic Frobenius equivalence under vanishing max-degree ratio, sparse bounded-degree k-NNG/k-MST regularity reductions, star-graph hub counterexamples, and whitened chi-squared limits. (68 declarations; Chen & Friedman 2017; Zhu & Chen 2024; Friedman & Rafsky 1979)

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Chen & Friedman 2017](https://doi.org/10.1080/01621459.2016.1147356), *A New Graph-Based Two-Sample Test for Multivariate and Object Data*; [Zhu & Chen 2024](https://doi.org/10.3150/23-bej1616), *Limiting distributions of graph-based test statistics on sparse and dense graphs*; [Friedman & Rafsky 1979](https://doi.org/10.1214/aos/1176344722), *Multivariate Generalizations of the Wald-Wolfowitz and Smirnov Two-Sample Tests*


### Orthogonal Mahalanobis Decomposition, Positive Definiteness, and Singularity Counterexamples

`PaperLib.Statistics.TwoSampleTest.GraphDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/GraphDecomposition.lean) · 66 public theorems · 17 definitions · 1,188 lines

Orthogonal Hoeffding decomposition of the multi-view similarity-graph two-sample Mahalanobis test statistic $T_S$, Gram-matrix linear-independence characterizations of positive definiteness, exact finite-sample Gaussian $\chi^2_{2S}$ and degenerate $S = 0$ base cases, and explicit regular-graph, complete-graph, additive-degree, and duplicate-view singularity counterexamples:

1. **Orthogonal components and multi-view Mahalanobis decomposition**: weighted within-sample sum `graphStatW` ($U_w$) and scale-difference contrast `graphStatDiff` ($U_{\mathrm{diff}}$), their pointwise Hoeffding identifications, permutation expectations, variances, and exact permutation orthogonality $\mathrm{Cov}(U_w, U_{\mathrm{diff}}) = 0$, multi-view covariance matrices `multiViewCovW` ($\boldsymbol{\Sigma}_w$), `multiViewCovDiff` ($\boldsymbol{\Sigma}_{\mathrm{diff}}$), and `multiViewCovMatrix` ($\boldsymbol{\Sigma}_S$), multi-view Mahalanobis test statistic `multiViewTestStat` ($T_S$), additive decomposition $T_S = T_w + T_{\mathrm{diff}}$, and the single-view ($S = 1$) squared-standardized decomposition.
2. **Linear-independence characterizations of positive definiteness**: equivalence of $\boldsymbol{\Sigma}_w \succ 0$ with linear independence of the double-centered weight matrices $(\widehat{\mathbf{W}}^{(s)})_{s=1}^S$, equivalence of $\boldsymbol{\Sigma}_{\mathrm{diff}} \succ 0$ with linear independence of the centered row-sum vectors $(\mathbf{W}_v^{(s)})_{s=1}^S$, and block equivalence $\boldsymbol{\Sigma}_S \succ 0 \iff \boldsymbol{\Sigma}_w \succ 0 \wedge \boldsymbol{\Sigma}_{\mathrm{diff}} \succ 0$.
3. **Finite-sample base cases and singularity counterexamples**: exact finite-sample $\chi^2_{2S}$ law for orthogonal Gaussian random vectors, degenerate $S = 0$ base case ($T_0 = 0 \sim \chi^2_0$), constant-row-sum ($d$-regular graph) singularity of $\boldsymbol{\Sigma}_{\mathrm{diff}}$, complete hollow graph and additive-degree hollow matrix ($W_{ij} = \alpha_i + \alpha_j$ for $i \neq j$) singularity of $\boldsymbol{\Sigma}_w$, and proportional-view linear-dependence singularity.

**Main declarations**

- `ProbabilityTheory.graphStatW`, `ProbabilityTheory.graphStatDiff`, `ProbabilityTheory.graphMeanW`, `ProbabilityTheory.graphMeanDiff`, `ProbabilityTheory.graphCovWW`, `ProbabilityTheory.graphCovDiff`, `ProbabilityTheory.graphStatW_sub_graphMeanW_eq`, `ProbabilityTheory.graphStatDiff_sub_graphMeanDiff_eq`, `ProbabilityTheory.integral_graphStatW_uniformMeasure`, `ProbabilityTheory.integral_graphStatDiff_uniformMeasure`, `ProbabilityTheory.cov_graphStatW_graphStatW_uniformMeasure`, `ProbabilityTheory.cov_graphStatDiff_graphStatDiff_uniformMeasure`, `ProbabilityTheory.cov_graphStatW_graphStatDiff_uniformMeasure_eq_zero`, `ProbabilityTheory.graphCovWW_self_eq_mul_sum_sq`, `ProbabilityTheory.graphCovDiff_self_eq_mul_sum_sq`, `ProbabilityTheory.graphCovWW_self_eq_zero_iff`, `ProbabilityTheory.graphCovDiff_self_eq_zero_iff`.
- `ProbabilityTheory.multiViewCenteredW`, `ProbabilityTheory.multiViewCenteredDiff`, `ProbabilityTheory.multiViewCenteredVec`, `ProbabilityTheory.multiViewCovW`, `ProbabilityTheory.multiViewCovDiff`, `ProbabilityTheory.multiViewCovMatrix`, `ProbabilityTheory.multiViewTestStat`, `ProbabilityTheory.multiViewTestStat_eq_add_mahalanobisForm`, `ProbabilityTheory.multiViewTestStat_fin_one_eq_add_sq`, `ProbabilityTheory.posDef_multiViewCovW_iff_linearIndependent`, `ProbabilityTheory.posDef_multiViewCovDiff_iff_linearIndependent`, `ProbabilityTheory.posDef_multiViewCovMatrix_iff`, `ProbabilityTheory.multiViewTestStat_eq_add_mahalanobisForm_of_posDef`.
- `ProbabilityTheory.hasLaw_mahalanobisForm_add_of_indepFun_multivariateGaussian_zero`, `ProbabilityTheory.multiViewTestStat_fin_zero_eq_zero`, `ProbabilityTheory.hasLaw_multiViewTestStat_fin_zero`, `ProbabilityTheory.graphCenteredRowVec_eq_zero_iff_rowSum_eq`, `ProbabilityTheory.graphCovDiff_self_eq_zero_of_rowSum_eq_const`, `ProbabilityTheory.graphStatDiff_eq_of_rowSum_eq_const`, `ProbabilityTheory.completeHollowWeightMatrix`, `ProbabilityTheory.graphDoubleCenteredMatrix_completeHollowWeightMatrix`, `ProbabilityTheory.graphCovWW_completeHollowWeightMatrix_eq_zero`, `ProbabilityTheory.graphCovDiff_completeHollowWeightMatrix_eq_zero`, `ProbabilityTheory.additiveDegreeWeightMatrix`, `ProbabilityTheory.graphDoubleCenteredMatrix_additiveDegreeWeightMatrix`, `ProbabilityTheory.graphCovWW_additiveDegreeWeightMatrix_eq_zero`, `ProbabilityTheory.graphCovDiff_additiveDegreeWeightMatrix_pos_of_ne`, `ProbabilityTheory.not_posDef_multiViewCovW_of_smul_eq`, `ProbabilityTheory.not_posDef_multiViewCovDiff_of_smul_eq`.

**Literature-linked results**

- *theorem, exact match* — Exact permutation orthogonality Cov(U_w, U_diff) = 0, additive decomposition T_S = T_w + T_diff, linear-independence characterizations of positive definiteness, and regular/complete-graph singularity counterexamples. (66 declarations; Chen & Friedman 2017; Friedman & Rafsky 1979; Zhu & Chen 2024)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Hájek, Šidák & Sen 1999](https://doi.org/10.1016/b978-0-12-642350-1.x5017-6), *Theory of Rank Tests*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Chen & Friedman 2017](https://doi.org/10.1080/01621459.2016.1147356), *A New Graph-Based Two-Sample Test for Multivariate and Object Data*; [Friedman & Rafsky 1979](https://doi.org/10.1214/aos/1176344722), *Multivariate Generalizations of the Wald-Wolfowitz and Smirnov Two-Sample Tests*; [Zhu & Chen 2024](https://doi.org/10.3150/23-bej1616), *Limiting distributions of graph-based test statistics on sparse and dense graphs*


### Similarity-Graph Two-Sample Invariants, Gram Identities, and Permutation Moments

`PaperLib.Statistics.TwoSampleTest.GraphPermutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/GraphPermutation.lean) · 72 public theorems · 20 definitions · 1,219 lines

Finite-sample algebraic and permutation-moment theory of weighted similarity-graph two-sample tests on $N = m + n$ pooled observations:

1. **Weight matrix operations and graph invariants**: symmetrization `graphSymmetrize`, hollow predicate `IsHollowMatrix`, vertex row sums `graphRowSum`, total weight invariants `graphWeightSum1` ($W_1$), `graphWeightSum2` ($W_2$), `graphWeightSum3` ($W_3$), centered bilinear invariants `graphCenteredWeight2` ($\widetilde{W}_2$) and `graphCenteredWeight3` ($\widetilde{W}_3$), centered row-sum vector `graphCenteredRowVec` ($\widetilde{W}_{i\cdot}$), and double-centered edge-residual matrix `graphDoubleCenteredMatrix` ($\widehat{\mathbf{W}}$).
2. **Exact Euclidean and Frobenius Gram-matrix identities**: representation of $\widetilde{W}_3$ as the Euclidean inner product of centered row-sum vectors, zero row/column sums of $\widehat{\mathbf{W}}$, and representation of $\widetilde{W}_2 - \frac{2}{N - 2}\widetilde{W}_3$ as the Frobenius inner product of double-centered weight matrices.
3. **Sample split, within-sample edge-weight sums, and exact permutation moments**: canonical index partition `graphSampleX` and `graphSampleY`, within-sample statistics `graphStatX` ($U_x$) and `graphStatY` ($U_y$), invariance under `graphSymmetrize`, pointwise Hoeffding projections, and exact expectations and covariances under `Equiv.Perm.uniformMeasure (Fin N)`.

**Main declarations**

- `ProbabilityTheory.graphSymmetrize`, `ProbabilityTheory.IsHollowMatrix`, `ProbabilityTheory.graphRowSum`, `ProbabilityTheory.graphWeightSum1`, `ProbabilityTheory.graphWeightSum2`, `ProbabilityTheory.graphWeightSum3`, `ProbabilityTheory.graphCenteredWeight2`, `ProbabilityTheory.graphCenteredWeight3`, `ProbabilityTheory.graphCenteredRowVec`, `ProbabilityTheory.graphDoubleCenteredMatrix`.
- `ProbabilityTheory.sum_mul_graphCenteredRowVec_eq_graphCenteredWeight3`, `ProbabilityTheory.sum_sq_graphCenteredRowVec_eq_graphCenteredWeight3`, `ProbabilityTheory.graphRowSum_graphDoubleCenteredMatrix_eq_zero`, `ProbabilityTheory.sum_col_graphDoubleCenteredMatrix_eq_zero`, `ProbabilityTheory.graphWeightSum2_graphDoubleCenteredMatrix_eq`.
- `ProbabilityTheory.graphSampleX`, `ProbabilityTheory.graphSampleY`, `ProbabilityTheory.graphStatX`, `ProbabilityTheory.graphStatY`, `ProbabilityTheory.graphMeanX`, `ProbabilityTheory.graphMeanY`, `ProbabilityTheory.graphScaleC`, `ProbabilityTheory.graphCovXX`, `ProbabilityTheory.graphCovYY`, `ProbabilityTheory.graphCovXY`, `ProbabilityTheory.graphStatX_sub_graphMeanX_eq`, `ProbabilityTheory.graphStatY_sub_graphMeanY_eq`, `ProbabilityTheory.graphStatY_sub_graphMeanY_eq_sampleX`, `ProbabilityTheory.integral_graphStatX_uniformMeasure`, `ProbabilityTheory.integral_graphStatY_uniformMeasure`, `ProbabilityTheory.integral_sum_graphCenteredRowVec_mul_uniformMeasure`, `ProbabilityTheory.integral_graphStatX_doubleCentered_mul_sum_rowVec_eq_zero`, `ProbabilityTheory.integral_graphStatX_doubleCentered_mul_doubleCentered_uniformMeasure`, `ProbabilityTheory.cov_graphStatX_graphStatY_uniformMeasure`, `ProbabilityTheory.cov_graphStatX_graphStatX_uniformMeasure`, `ProbabilityTheory.cov_graphStatY_graphStatY_uniformMeasure`.

**Literature-linked results**

- *theorem, exact match* — Euclidean and Frobenius Gram-matrix identities for centered row sums and double-centered weight matrices, Hoeffding projection decompositions, and exact expectations and covariances under uniform permutations. (72 declarations; Friedman & Rafsky 1979; Chen & Friedman 2017; Zhu & Chen 2024)

**Sources**: [Hájek, Šidák & Sen 1999](https://doi.org/10.1016/b978-0-12-642350-1.x5017-6), *Theory of Rank Tests*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Friedman & Rafsky 1979](https://doi.org/10.1214/aos/1176344722), *Multivariate Generalizations of the Wald-Wolfowitz and Smirnov Two-Sample Tests*; [Chen & Friedman 2017](https://doi.org/10.1080/01621459.2016.1147356), *A New Graph-Based Two-Sample Test for Multivariate and Object Data*; [Zhu & Chen 2024](https://doi.org/10.3150/23-bej1616), *Limiting distributions of graph-based test statistics on sparse and dense graphs*


### Combinatorial Hoeffding Permutation Central Limit Theorem and Single-View Asymptotics

`PaperLib.Statistics.TwoSampleTest.GraphPermutationCLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/GraphPermutationCLT.lean) · 38 public theorems · 4 definitions · 1,390 lines

Asymptotic distribution theory for Hoeffding linear-plus-quadratic permutation statistics under the uniform distribution on symmetric groups `Equiv.Perm (Fin N)`:

1. **Linear-plus-quadratic permutation statistics and exact moments**: absolute two-path interaction sum `graphAbsTwoPathSum`, standardized linear-plus-quadratic permutation statistic `hoeffdingLinearQuadraticPermStat`, homogeneous scaling laws, and exact zero-mean and unit-scale variance identities under `Equiv.Perm.uniformMeasure (Fin N)` proved under standard Lean axioms.
2. **Varying-space Cramér–Wold device**: convergence in distribution on finite-dimensional real inner product spaces and `EuclideanSpace ℝ ι` across sequences of probability spaces `Ω : ℕ → Type*` from scalar inner-product projections, proved under standard Lean axioms.
3. **Degenerate-variance base case and four-cycle sharpness counterexample**: unconditional proof under standard Lean axioms of convergence to `gaussianReal 0 0` when the combined permutation variance tends to `0`, and a hollow rank-one sign matrix family (`rankOneSignWeightMatrix`) satisfying all moment, hub, and degree conditions with unit asymptotic variance while violating the four-cycle condition (`graphFourCycleSum → 1`) and failing Gaussian convergence.
4. **Combinatorial Hoeffding permutation central limit theorem and single-view corollaries**: proof under standard Lean axioms of `zhu_chen_hoeffding_permutation_clt` (Zhu and Chen 2024; Zhou and Chen 2023; Chen and Friedman 2017; de Jong 1987) via de-Poissonization coupling to a Bernoulli martingale difference array (`HoeffdingPermutationCLT`), together with single-view (`S = 1`) bivariate Gaussian and `chiSquaredMeasure 2` limit theorems.

**Main declarations**

- `ProbabilityTheory.graphAbsTwoPathSum`, `ProbabilityTheory.hoeffdingLinearQuadraticPermStat`, `ProbabilityTheory.integral_sum_graphSampleX_uniformMeasure`, `ProbabilityTheory.integral_sum_centered_uniformMeasure`, `ProbabilityTheory.integral_hoeffdingLinearQuadraticPermStat_uniformMeasure`, `ProbabilityTheory.integral_sq_hoeffdingLinearQuadraticPermStat_uniformMeasure`.
- `ProbabilityTheory.tendstoInDistribution_of_inner_varying`, `ProbabilityTheory.tendstoInDistribution_multivariateGaussian_zero_one_of_inner`.
- `ProbabilityTheory.tendstoInDistribution_hoeffdingLinearQuadraticPermStat_zero_var`, `ProbabilityTheory.balancedSignVec`, `ProbabilityTheory.rankOneSignWeightMatrix`, `ProbabilityTheory.tendsto_graphFourCycleSum_rankOneSignWeightMatrix`, `ProbabilityTheory.not_tendstoInDistribution_rankOneSignWeightMatrix`.
- `ProbabilityTheory.zhu_chen_hoeffding_permutation_clt`, `ProbabilityTheory.tendsto_singleView_whitenedVec_multivariateGaussian`, `ProbabilityTheory.tendsto_singleView_testStat_chiSquared_two`.

**Literature-linked results**

- *theorem, exact match* — Exact zero-mean/unit-variance permutation identities, varying-space Cramér--Wold theorem, rank-one sign four-cycle non-Gaussian counterexample, and Zhu--Chen combinatorial Hoeffding permutation CLT. (38 declarations; Zhu & Chen 2024; Chen & Friedman 2017; Hoeffding 1951; de Jong 1987)

**Sources**: [Hájek, Šidák & Sen 1999](https://doi.org/10.1016/b978-0-12-642350-1.x5017-6), *Theory of Rank Tests*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hoeffding 1951](https://doi.org/10.1214/aoms/1177729545), *A Combinatorial Central Limit Theorem*; [Chen & Friedman 2017](https://doi.org/10.1080/01621459.2016.1147356), *A New Graph-Based Two-Sample Test for Multivariate and Object Data*; [Zhu & Chen 2024](https://doi.org/10.3150/23-bej1616), *Limiting distributions of graph-based test statistics on sparse and dense graphs*; [de Jong 1987](https://doi.org/10.1007/bf00354037), *A central limit theorem for generalized quadratic forms*


### Heteroscedastic Two-Sample $t$-Statistics and Behrens--Fisher Scale Mixtures

`PaperLib.Statistics.TwoSampleTest.HeteroscedasticT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/HeteroscedasticT.lean) · 62 public theorems · 9 definitions · 1,293 lines

Flags: 1 formalization caveat

Welch's heteroscedastic two-sample $t$-statistic `ProbabilityTheory.welchTStatistic`, the heteroscedastic two-sample Gaussian product law `ProbabilityTheory.heteroscedasticTwoSampleGaussianMeasure`, the Behrens--Fisher chi-squared scale-mixture measure `ProbabilityTheory.behrensFisherMixMeasure` and its auxiliary joint pair `ProbabilityTheory.behrensFisherAuxPairMeasure`, the explicit Gaussian-precision mixture density `ProbabilityTheory.behrensFisherMixPDF`, exact finite-sample distributional reductions under independent heteroscedastic Gaussian sampling, boundary total-variation (Scheffé) and weak convergence as the variance-ratio weight approaches $0$ or $1$, and distinctness of Student-$t$ laws across distinct positive integer degrees of freedom.

**Main declarations**

- `ProbabilityTheory.heteroscedasticTwoSampleStdErr`, `ProbabilityTheory.welchTStatistic`, `ProbabilityTheory.heteroscedasticTwoSampleGaussianMeasure`, `ProbabilityTheory.varianceRatioWeight`, `ProbabilityTheory.sampleVarianceRatio`.
- `ProbabilityTheory.behrensFisherMixDenom`, `ProbabilityTheory.behrensFisherMixMeasure`, `ProbabilityTheory.behrensFisherAuxPairMeasure`, `ProbabilityTheory.behrensFisherMixPDF`, `ProbabilityTheory.behrensFisherMixMeasure_eq_withDensity`, `ProbabilityTheory.isProbabilityMeasure_behrensFisherMixMeasure`, `ProbabilityTheory.nullSingletonClass_behrensFisherMixMeasure`, `ProbabilityTheory.isNegInvariant_behrensFisherMixMeasure`, `ProbabilityTheory.behrensFisherMixMeasure_one`, `ProbabilityTheory.behrensFisherMixMeasure_zero`, `ProbabilityTheory.behrensFisherMixMeasure_swap`, `ProbabilityTheory.behrensFisherMixMeasure_half_eq`.
- `ProbabilityTheory.ae_pos_unbiasedSampleVariance_heteroscedastic`, `ProbabilityTheory.ae_pos_heteroscedasticTwoSampleStdErr`, `ProbabilityTheory.ae_pos_sampleVarianceRatio`, `ProbabilityTheory.hasLaw_welchTStatistic_heteroscedasticTwoSampleGaussianMeasure`, `ProbabilityTheory.hasLaw_welchTStatistic_sub_swap_heteroscedasticTwoSampleGaussianMeasure`, `ProbabilityTheory.hasLaw_welchTStatistic_pair_heteroscedasticTwoSampleGaussianMeasure`, `ProbabilityTheory.hasLaw_welchTStatistic_sub_swap_pair_heteroscedasticTwoSampleGaussianMeasure`.
- `ProbabilityTheory.tendsto_behrensFisherMixPDF_one`, `ProbabilityTheory.tendsto_behrensFisherMixPDF_zero`, `ProbabilityTheory.tendsto_integral_abs_sub_behrensFisherMixPDF_one`, `ProbabilityTheory.tendsto_integral_abs_sub_behrensFisherMixPDF_zero`, `ProbabilityTheory.abs_measureReal_behrensFisherMixMeasure_sub_studentTMeasure_le`, `ProbabilityTheory.tendsto_measureReal_behrensFisherMixMeasure_one`, `ProbabilityTheory.tendsto_measureReal_behrensFisherMixMeasure_zero`, `ProbabilityTheory.tendsto_probabilityMeasure_behrensFisherMixMeasure_one`, `ProbabilityTheory.tendsto_probabilityMeasure_behrensFisherMixMeasure_zero`, `ProbabilityTheory.studentTMeasure_ne_of_nat_ne`.

**Literature-linked results**

- *theorem, exact match* — Exact Behrens--Fisher scale-mixture law of Welch's null t-statistic under independent heteroscedastic Gaussian sampling, explicit precision-mixture PDF, boundary total-variation convergence to Student-t, and degrees-of-freedom injectivity. (63 declarations; Welch 1938; Welch 1947; Scheffé 1970; Lehmann & Romano 2005)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Welch 1938](https://doi.org/10.1093/biomet/29.3-4.350), *The significance of the difference between two means when the population variances are unequal*; [Welch 1947](https://doi.org/10.1093/biomet/34.1-2.28), *The Generalization of 'Student's' Problem when Several Different Population Variances are Involved*; [Scheffé 1970](https://doi.org/10.1080/01621459.1970.10481179), *Practical Solutions of the Behrens-Fisher Problem*


### Hoeffding Combinatorial Central Limit Theorem for Permutation Graph Statistics

`PaperLib.Statistics.TwoSampleTest.HoeffdingPermutationCLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/HoeffdingPermutationCLT.lean) · 3 public theorems · 0 definitions · 1,083 lines

Combinatorial central limit theorem for linear-plus-quadratic two-sample permutation statistics with double-centered symmetric hollow graph weight matrices, proved under standard Lean axioms via de-Poissonization coupling to `ProbabilityTheory.tendstoInDistribution_bernoulliHoeffdingStat`:

1. **Exact coupled sample-vs-Bernoulli discrepancy identities**:
- `hoeffdingSampleLinearDiff_eq`: expresses the difference between the sample-$X$ linear sum and its centered Bernoulli counterpart as `coupledDiscrepancySign N m b` times the linear sum over `coupledDiscrepancySet N m b σ`.
- `hoeffdingSampleQuadDiff_eq`: expresses the difference between `graphStatX m W' σ` (for `W' = graphDoubleCenteredMatrix W`) and its centered Bernoulli quadratic form via the linear discrepancy sum of `W' *ᵥ (bernoulliCentered p ∘ b)` and the quadratic discrepancy sum over `coupledDiscrepancySet N m b σ`.
2. **Permutation Hoeffding central limit theorem (`tendstoInDistribution_hoeffdingPermStat`)**: under `m k / N k → p ∈ (0, 1)`, total variance convergence to `v : ℝ≥0`, bounded Frobenius norm, row-fourth-moment decay `O(1 / N k)`, linear third-moment decay, vanishing maximum absolute row sum, vanishing weighted two-path hub sum, and vanishing four-cycle sum, the standardized linear-plus-quadratic permutation statistic under `Equiv.Perm.uniformMeasure (Fin (N k))` converges in distribution to `gaussianReal 0 v`.

**Main declarations (in `ProbabilityTheory`)**

- `hoeffdingSampleLinearDiff_eq`, `hoeffdingSampleQuadDiff_eq`, `tendstoInDistribution_hoeffdingPermStat`.

**Literature-linked results**

- *theorem, exact match* — Exact coupled sample-vs-Bernoulli linear and double-centered quadratic discrepancy identities and asymptotic normality of standardized linear-plus-quadratic permutation statistics. (3 declarations; Hoeffding 1951; Zhu & Chen 2024; de Jong 1987)

**Sources**: [Hájek, Šidák & Sen 1999](https://doi.org/10.1016/b978-0-12-642350-1.x5017-6), *Theory of Rank Tests*; [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Hoeffding 1951](https://doi.org/10.1214/aoms/1177729545), *A Combinatorial Central Limit Theorem*; [Zhu & Chen 2024](https://doi.org/10.3150/23-bej1616), *Limiting distributions of graph-based test statistics on sparse and dense graphs*; [de Jong 1987](https://doi.org/10.1007/bf00354037), *A central limit theorem for generalized quadratic forms*


### Hsu's Stochastic Domination and Student-t Degrees-of-Freedom Monotonicity

`PaperLib.Statistics.TwoSampleTest.HsuDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/HsuDomination.lean) · 15 public theorems · 1 definitions · 832 lines

This module proves P. L. Hsu's uniform-in-threshold two-sided stochastic domination theorem for the Behrens--Fisher chi-squared scale mixture (`ProbabilityTheory.behrensFisherMixMeasure`) and Welch's heteroscedastic two-sample $t$-statistic (`ProbabilityTheory.welchTStatistic`), together with strict degrees-of-freedom monotonicity of Student-$t$ symmetric tails and critical quantiles and boundary sharpness of Hsu's bound, all strictly under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.behrensFisherMixMeasure_real_lt_abs_le`, `ProbabilityTheory.behrensFisherMixMeasure_real_lt_abs_lt`: mixture convex-combination upper bound for two-sided tail probabilities of `behrensFisherMixMeasure ν₁ ν₂ ξ`, strict for `ξ ∈ (0, 1)` and `c > 0`.
- `ProbabilityTheory.studentTMeasure_real_lt_abs_anti`, `ProbabilityTheory.studentTMeasure_real_lt_abs_strictAnti`: weak and strict anti-monotonicity of `ν ↦ (studentTMeasure ν).real {x | c < |x|}` on `(0, ∞)` via the Beta--Gamma scaling identity and strict Jensen's inequality applied to `w ↦ Real.erfc (c * √w / √2)`.
- `ProbabilityTheory.studentTCritical_anti_df`, `ProbabilityTheory.studentTCritical_strictAnti_df`: weak and strict anti-monotonicity of the two-sided critical quantile `ν ↦ studentTCritical α ν` in the degrees of freedom `ν > 0`.
- `ProbabilityTheory.hsu_behrensFisherMixMeasure_le`, `ProbabilityTheory.hsu_behrensFisherMixMeasure_lt`: Hsu's uniform-in-`c` stochastic domination `(behrensFisherMixMeasure ν₁ ν₂ ξ).real {x | c < |x|} ≤` `(studentTMeasure (min ν₁ ν₂)).real {x | c < |x|}`, strict for `ξ ∈ (0, 1)` and `0 < c`.
- `ProbabilityTheory.sSup_behrensFisherMixMeasure_lt_abs_eq`: boundary sharpness showing the supremum over `ξ ∈ (0, 1)` equals the `studentTMeasure (min ν₁ ν₂)` tail probability.
- `ProbabilityTheory.behrensFisherMixMeasure_real_lt_abs_studentTCritical_le`, `ProbabilityTheory.behrensFisherMixMeasure_real_lt_abs_studentTCritical_lt`, `ProbabilityTheory.behrensFisherMixMeasure_real_abs_le_studentTCritical`, `ProbabilityTheory.behrensFisherMixMeasure_real_abs_le_studentTCritical_lt`, `ProbabilityTheory.hsu_welchTStatistic_tail_le`, `ProbabilityTheory.hsu_welchTStatistic_coverage_ge`: uniform coverage and finite-sample Welch $t$-statistic domination under `heteroscedasticTwoSampleGaussianMeasure`.

**Literature-linked results**

- *theorem, exact match* — Strict anti-monotonicity of two-sided Student-t tail probabilities and critical quantiles in degrees of freedom nu > 0, and Hsu--Mickey--Brown conservative domination of Welch's t-statistic by t(min(n_1 - 1, n_2 - 1)). (15 declarations; Hsu 1983; Mickey & Brown 1966; Scheffé 1970; Lehmann & Romano 2005)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Hsu 1983](https://doi.org/10.1007/978-1-4684-9324-5_8), *Contribution to the Theory of “Student’s” t-Test as Applied to the Problem of Two Samples*; [Mickey & Brown 1966](https://doi.org/10.1214/aoms/1177699457), *Bounds on the Distribution Functions of the Behrens-Fisher Statistic*; [Scheffé 1970](https://doi.org/10.1080/01621459.1970.10481179), *Practical Solutions of the Behrens-Fisher Problem*


### Two-Sample Kolmogorov–Smirnov Statistic and Survival Distribution

`PaperLib.Statistics.TwoSampleTest.KolmogorovSmirnov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/KolmogorovSmirnov.lean) · 46 public theorems · 5 definitions · 708 lines

Flags: 1 formalization caveat

Finite-sample two-sample Kolmogorov–Smirnov supremum statistic `Statistics.ksTwoSampleStat`, its pseudometric, monotone-transformation invariance, and finite-support attainment properties, exact bridges to `ProbabilityTheory.empiricalCdfOfFintype` and `ProbabilityTheory.kolmogorovSmirnovDist`, together with the Kolmogorov survival function `Statistics.kolmogorovSurvival` defined via `1 - ProbabilityTheory.kolmogorovSmirnovCdf`, two-sample $p$-values, asymptotic critical values, and concrete witnesses on `Fin 2` and `Fin 3`.

**Main declarations**

- `Statistics.ksTwoSampleStat`, `Statistics.bddAbove_range_abs_empiricalCdf_sub`, `Statistics.abs_empiricalCdf_sub_le_ksTwoSampleStat`, `Statistics.ksTwoSampleStat_nonneg`, `Statistics.ksTwoSampleStat_le_one`, `Statistics.ksTwoSampleStat_self`, `Statistics.ksTwoSampleStat_comm`, `Statistics.ksTwoSampleStat_triangle`: two-sample Kolmogorov–Smirnov supremum statistic over `Statistics.empiricalCdf`, unit-interval bounds, and pseudometric axioms.
- `Statistics.empiricalCdf_univ_eq_empiricalCdfOfFintype`, `Statistics.ksTwoSampleStat_univ_eq_kolmogorovSmirnovDist`: exact bridges on nonempty finite index types to `ProbabilityTheory.empiricalCdfOfFintype` and `ProbabilityTheory.kolmogorovSmirnovDist` of `TauCeti.Probability.empiricalMeasureOfFintype`.
- `Statistics.ksTwoSampleStat_comp_strictMono`, `Statistics.exists_mem_image_union_ksTwoSampleStat_eq`, `Statistics.ksTwoSampleStat_map_equiv`, `Statistics.ksTwoSampleStat_comp_equiv`, `Statistics.ksTwoSampleStat_eq_zero_iff`, `Statistics.ksTwoSampleStat_eq_one_of_lt`: invariance under strictly increasing transformations and sample bijections, attainment on the finite union of sample values, zero characterization, and strict separation attainment.
- `Statistics.kolmogorovSurvivalTerm`, `Statistics.kolmogorovSurvival`, `Statistics.kolmogorovSurvival_of_nonpos`, `Statistics.kolmogorovSurvival_zero`, `Statistics.kolmogorovSurvival_of_pos`, `Statistics.summable_abs_kolmogorovSurvivalTerm`, `Statistics.summable_kolmogorovSurvivalTerm`, `Statistics.kolmogorovSurvival_nonneg`, `Statistics.kolmogorovSurvival_le_one`, `Statistics.kolmogorovSurvival_pos`, `Statistics.kolmogorovSurvival_lt_two_mul_exp`, `Statistics.kolmogorovSurvival_le_two_mul_exp`, `Statistics.continuous_kolmogorovSurvival`, `Statistics.antitone_kolmogorovSurvival`, `Statistics.tendsto_kolmogorovSurvival_atTop`: Kolmogorov survival distribution $Q(z) = 1 - K_{\mathrm{CDF}}(z)$, alternating-series representation and bounds $0 \le Q(z) \le \min(1, 2 e^{-2z^2})$ for $z \ge 0$, continuity, antitonicity, and vanishing at $+\infty$.
- `Statistics.ksTwoSamplePValue`, `Statistics.ksTwoSamplePValue_eq_one_of_nonpos`, `Statistics.ksTwoSamplePValue_zero`, `Statistics.ksTwoSamplePValue_nonneg`, `Statistics.ksTwoSamplePValue_le_one`, `Statistics.ksTwoSamplePValue_le_two_mul_exp`, `Statistics.ksCriticalValue`, `Statistics.ksCriticalValue_nonneg`, `Statistics.ksCriticalValue_pos`, `Statistics.two_mul_exp_neg_two_mul_ksCriticalValue_sq`, `Statistics.ksTwoSamplePValue_ksCriticalValue_le`: two-sample asymptotic $p$-value, critical value threshold, exact exponential inversion identity, and asymptotic level calibration bound.
- `Statistics.ksTwoSampleStat_fin2_witnesses`, `Statistics.ksTwoSampleStat_fin3_witnesses`, `Statistics.ksCriticalValue_fin2_fin3_witness`: concrete numerical witnesses on `Fin 2` and `Fin 3` attaining exact values `1`, `1 / 2`, and `0`, together with critical-value calibration.

**Literature-linked results**

- *theorem, exact match* — Pseudometric axioms, finite pooled-support supremum attainment, strict-monotone invariance, bridge to kolmogorovSmirnovDist of empirical measures, and survival series identities. (46 declarations; Kolmogorov 1933; Smirnov 1948; van der Vaart 1998; Hájek, Šidák & Sen 1999)

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Hájek, Šidák & Sen 1999](https://doi.org/10.1016/b978-0-12-642350-1.x5017-6), *Theory of Rank Tests*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Kolmogorov 1933](https://openalex.org/W3183522126), *Sulla determinazione empirica di una legge di distribuzione*; [Smirnov 1948](https://doi.org/10.1214/aoms/1177730256), *Table for Estimating the Goodness of Fit of Empirical Distributions*


### Maximum Mean Discrepancy and Characteristic Kernels

`PaperLib.Statistics.TwoSampleTest.MaximumMeanDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/MaximumMeanDiscrepancy.lean) · 54 public theorems · 5 definitions · 770 lines

For a real positive-semidefinite kernel `k : X → X → ℝ` with Kolmogorov Hilbert space `hk.KolmogorovSpace`, feature map `hk.kolmogorovFeature`, and kernel mean embedding `hk.kernelMeanEmbedding μ = ∫ x, hk.kolmogorovFeature x ∂μ`, the *maximum mean discrepancy* (MMD) between `μ, ν : Measure X` is `‖hk.kernelMeanEmbedding μ - hk.kernelMeanEmbedding ν‖`, and `k` is *characteristic* when vanishing MMD separates all mean-embeddable probability measures.

**Main declarations**

- `Matrix.PosSemidef.secondCountableTopology_kolmogorovSpace`, `Matrix.PosSemidef.stronglyMeasurable_kolmogorovFeature`, `Matrix.PosSemidef.stronglyMeasurable_kolmogorovFeature_of_continuous_rclike`, `Matrix.PosSemidef.IsMeanEmbeddable`, `Matrix.PosSemidef.isMeanEmbeddable_of_bounded`, `Matrix.PosSemidef.stronglyMeasurable_kernelMeanEmbedding_comp`
- `Matrix.PosSemidef.mmdSq`, `Matrix.PosSemidef.eMmd`, `Matrix.PosSemidef.IsCharacteristicKernel`, `Matrix.PosSemidef.mmdSq_eq_integral`, `Matrix.PosSemidef.mmdSq_empiricalMeasureOfFintype`, `Matrix.PosSemidef.isCharacteristicKernel_of_isUniversalKernel`
- `Matrix.PosSemidef.mmd_map_le_of_lipschitz`, `Matrix.PosSemidef.hasBoundedDifferences_mmd_empiricalMeasureOfFintype`, `Matrix.PosSemidef.integral_mmdSq_empiricalMeasureOfFintype_le`, `Matrix.PosSemidef.measureReal_mmd_empiricalMeasureOfFintype_ge_le`
- `Matrix.gaussianRbfKernel`, `Matrix.posSemidef_gaussianRbfKernel`, `Matrix.norm_kolmogorovFeature_posSemidef_gaussianRbfKernel_sub_le`, `Matrix.mmdSq_posSemidef_gaussianRbfKernel_dirac_zero_one_pos`, `Matrix.not_isCharacteristicKernel_posSemidef_const_one_bool`

**Literature-linked results**

- *theorem, exact match* — Bochner double-integral identity for squared MMD, universal => characteristic kernel implication, empirical MMD bounded-differences McDiarmid concentration, and positive semidefiniteness of the Gaussian RBF kernel. (54 declarations; Gretton, Borgwardt, Rasch et al. 2012; Sriperumbudur, Gretton, Fukumizu et al. 2010; Sriperumbudur, Fukumizu & Lanckriet 2011)

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*; [Sriperumbudur, Gretton, Fukumizu et al. 2010](https://doi.org/10.5555/1756006.1859901), *Hilbert Space Embeddings and Metrics on Probability Measures*; [Sriperumbudur, Fukumizu & Lanckriet 2011](https://doi.org/10.5555/1953048.2021077), *Universality, Characteristic Kernels and RKHS Embedding of Measures*


### Noncentral Student-$t$ Laws for Shifted Two-Sample Pooled $t$-Statistics

`PaperLib.Statistics.TwoSampleTest.NoncentralT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/NoncentralT.lean) · 18 public theorems · 2 definitions · 575 lines

Flags: 1 formalization caveat

Exact finite-sample noncentral Student's $t$ distribution of the shifted pooled two-sample $t$-statistic `ProbabilityTheory.twoSampleTStatisticSub` built on `ProbabilityTheory.pooledSampleVar`, `ProbabilityTheory.twoSampleStdErrFactor`, `ProbabilityTheory.twoSampleTStatistic`, and `ProbabilityTheory.unbiasedSampleVariance`.

**Main declarations**

- `ProbabilityTheory.twoSampleTStatisticSub`, `ProbabilityTheory.twoSampleTStatisticSub_zero`, `ProbabilityTheory.pooledSampleVar_of_card_eq_unbiasedSampleVariance`, `ProbabilityTheory.twoSampleStdErrFactor_fin_eq`, `ProbabilityTheory.twoSampleTStatisticSub_fin_eq`: shifted two-sample pooled $t$-statistic and equal-size `Fin n` algebraic identities.
- `ProbabilityTheory.twoSampleGaussianMeasure`, `ProbabilityTheory.hasLaw_twoSampleTStatisticSub_twoSampleGaussianMeasure`, `ProbabilityTheory.map_twoSampleTStatisticSub_twoSampleGaussianMeasure`, `ProbabilityTheory.hasLaw_twoSampleTStatistic_twoSampleGaussianMeasure`, `ProbabilityTheory.hasLaw_twoSampleTStatisticSub_twoSampleGaussianMeasure_of_sub_eq`, `ProbabilityTheory.map_twoSampleTStatisticSub_twoSampleGaussianMeasure_of_sub_eq`, `ProbabilityTheory.hasLaw_twoSampleTStatisticSub_of_indepFun`: exact finite-sample noncentral and central Student's $t$ laws under homoscedastic independent Gaussian sampling.
- `ProbabilityTheory.ae_pos_pooledSampleVar_twoSampleGaussianMeasure`, `ProbabilityTheory.ae_pos_pooledStdErr_twoSampleGaussianMeasure`, `ProbabilityTheory.strictAnti_cdf_map_twoSampleTStatisticSub`, `ProbabilityTheory.strictMono_measureReal_Ioi_map_twoSampleTStatisticSub`, `ProbabilityTheory.map_twoSampleTStatistic_fin_ten_witness`: almost-sure positivity of the pooled variance and standard error, strict stochastic monotonicity in the mean shift, and a balanced `Fin 10` (`ν = 18`) witness.

**Literature-linked results**

- *theorem, exact match* — Exact finite-sample noncentral Student-t law under independent homoscedastic Gaussian sampling, central Student-t specialization at theta_0 = mu_1 - mu_2, and strict anti-monotonicity of the CDF. (19 declarations; Lehmann & Romano 2005; Wasserman 2004)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*


### Finite-Sample Paired Sign, Wilcoxon Signed-Rank, and Group Randomization Tests

`PaperLib.Statistics.TwoSampleTest.PairedSignWilcoxon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/PairedSignWilcoxon.lean) · 90 public theorems · 13 definitions · 1,472 lines

Distribution-free finite-sample hypothesis tests under group-invariant null laws, coordinatewise and global sign-flip invariance (bridging `ProbabilityTheory.IsSignFlipInvariant` and `MeasureTheory.Measure.IsNegInvariant`), paired Sign tests (`ProbabilityTheory.signTestPlus`) with arbitrary ties at zero, zero-dropping paired Wilcoxon signed-rank tests with exact mid-ranks (bridged to `ProbabilityTheory.wilcoxonSignedRankPlus`), and the separation between global and coordinatewise sign-flip invariance.

**Main declarations**

- `ProbabilityTheory.groupRandomizationPValue`, `ProbabilityTheory.groupRandomizationPValue_def`, `ProbabilityTheory.card_filter_groupRandomizationPValue_le`, `ProbabilityTheory.measureReal_groupRandomizationPValue_le`: general finite-group orbit randomization $p$-value, deterministic orbit-average super-uniformity, and null calibration.
- `ProbabilityTheory.coordSignFlip`, `ProbabilityTheory.isSignFlipInvariant_iff_map_coordSignFlip`, `ProbabilityTheory.IsGlobalSignFlipInvariant`, `ProbabilityTheory.isGlobalSignFlipInvariant_iff_isNegInvariant`, `ProbabilityTheory.isGlobalSignFlipInvariant_of_isSignFlipInvariant`: coordinatewise and global sign-flip invariance bridges.
- `ProbabilityTheory.pairedNonzeroCount`, `ProbabilityTheory.signTestPlus_le_pairedNonzeroCount`, `ProbabilityTheory.binomialHalfTail`, `ProbabilityTheory.pairedSignOneSidedPValue`, `ProbabilityTheory.pairedSignTwoSidedPValue`, `ProbabilityTheory.measureReal_pairedSignOneSidedPValue_le`, `ProbabilityTheory.measureReal_pairedSignTwoSidedPValue_le`, `ProbabilityTheory.measureReal_pairedSignOneSidedPValue_le_of_iIndepFun`: exact paired Sign test.
- `ProbabilityTheory.absMidRank`, `ProbabilityTheory.absMidRank_eq_sampleRank`, `ProbabilityTheory.pairedWilcoxonStat`, `ProbabilityTheory.pairedWilcoxonStat_eq_wilcoxonSignedRankPlus`, `ProbabilityTheory.pairedWilcoxonOneSidedPValue`, `ProbabilityTheory.pairedWilcoxonTwoSidedPValue`, `ProbabilityTheory.absMidRank_eq_of_no_ties`, `ProbabilityTheory.measureReal_pairedWilcoxonOneSidedPValue_le`, `ProbabilityTheory.measureReal_pairedWilcoxonTwoSidedPValue_le`, `ProbabilityTheory.measureReal_pairedWilcoxonOneSidedPValue_le_of_iIndepFun`: exact paired Wilcoxon signed-rank test with zero-dropping mid-ranks.
- `ProbabilityTheory.globalSignFlipOneSidedPValue`, `ProbabilityTheory.measureReal_globalSignFlipOneSidedPValue_le`, `ProbabilityTheory.exists_isGlobalSignFlipInvariant_pairedWilcoxon_violation`: global sign-flip randomization test and a permutation-coupled counterexample separating global from coordinatewise sign-flip invariance.

**Literature-linked results**

- *theorem, exact match* — Exact finite-sample super-uniformity P(p &lt;= alpha) &lt;= alpha of group randomization, paired Sign, and Wilcoxon signed-rank p-values under sign-flip invariant null laws, plus global vs coordinatewise invariance separation. (90 declarations; Wilcoxon 1945; Pratt 1959; Lehmann & Romano 2005; Hájek, Šidák & Sen 1999)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Hájek, Šidák & Sen 1999](https://doi.org/10.1016/b978-0-12-642350-1.x5017-6), *Theory of Rank Tests*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Wilcoxon 1945](https://doi.org/10.2307/3001968), *Individual Comparisons by Ranking Methods*; [Pratt 1959](https://doi.org/10.1080/01621459.1959.10501526), *Remarks on Zeros and Ties in the Wilcoxon Signed Rank Procedures*


### Pooled-Variance Two-Sample Student's $t$-Test and Calibration

`PaperLib.Statistics.TwoSampleTest.PooledVariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/PooledVariance.lean) · 59 public theorems · 4 definitions · 839 lines

Flags: 2 formalization caveats

Equal-variance pooled two-sample Student's $t$-statistic, algebraic symmetries, three-sample equal-variance transitivity, exact Student-$t$ distribution under independent Gaussian samples, two-sided Student-$t$ $p$-values and null calibration, and concrete witnesses on `Fin 2` and `Fin 3`, built on `ProbabilityTheory.sampleMean` and `ProbabilityTheory.sampleSumSqDev`.

**Main declarations**

- `ProbabilityTheory.pooledSampleVar`, `ProbabilityTheory.twoSampleStdErrFactor`, `ProbabilityTheory.twoSampleTStatistic`, and algebraic / equal-size / transitivity theorems.
- `ProbabilityTheory.hasLaw_twoSampleTStatistic_of_indepFun`, `ProbabilityTheory.hasLaw_twoSampleTStatistic_sub_of_indepFun`, `ProbabilityTheory.hasLaw_twoSampleTStatistic_of_iIndepFun_sumElim`, `ProbabilityTheory.hasLaw_twoSampleTStatistic_pi_gaussianReal`: exact Student-$t$ laws.
- `ProbabilityTheory.studentTTwoSidedPValue`: beta identity, bounds, antitonicity, quantile threshold equivalences, and exact null Type I error calibration.
- `ProbabilityTheory.twoSampleTStatistic_fin2_fin3_witness`, `ProbabilityTheory.twoSampleTStatistic_fin3_equal_variance_transitivity_witness`, `ProbabilityTheory.exists_eq_twoSampleTStatistic_ne_mean`, `ProbabilityTheory.twoSampleTStatistic_fin2_pvalue_witness`.

**Literature-linked results**

- *theorem, exact match* — Antisymmetry and scale/location invariance of the pooled t-statistic, exact central Student-t(n_1 + n_2 - 2) null distribution under homoscedastic Gaussian sampling, and exact Type I error calibration. (59 declarations; Lehmann & Romano 2005; Wasserman 2004)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Hsu--Scheffé and Banerjee Heteroscedastic Two-Sample Interval Estimators

`PaperLib.Statistics.TwoSampleTest.PriorFreeOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/TwoSampleTest/PriorFreeOptimality.lean) · 28 public theorems · 7 definitions · 1,129 lines

This module defines the Hsu--Scheffé and Banerjee heteroscedastic two-sample confidence intervals for the mean difference `ψ = μ₂ - μ₁`, defines `IsUniformlyValidTwoSampleMeanDiffInterval` for level-`(1 - α)` uniform finite-sample validity across all heteroscedastic Gaussian parameters `(μ₁, μ₂) ∈ ℝ²` and `σ₁, σ₂ > 0`, proves uniform validity of both intervals together with a generalized nontriviality witness on arbitrary finite sample index types, and proves Banerjee's (1960) strict expected-length domination theorem showing that the Hsu--Scheffé interval is uniformly dominated in length whenever `|ι₁| ≠ |ι₂|`.

**Main declarations**

- `PaperLib.Statistics.TwoSampleTest.hsuScheffeLower`, `PaperLib.Statistics.TwoSampleTest.hsuScheffeUpper`: endpoints of the Hsu--Scheffé interval `(x̄₂ - x̄₁) ± t*_{α, min(|ι₁|-1, |ι₂|-1)} f(x₁, x₂)`, with `_apply`, `hsuScheffeLower_le_upper`, `hsuScheffeUpper_sub_lower`, `measurable_hsuScheffeLower`, and `measurable_hsuScheffeUpper`.
- `PaperLib.Statistics.TwoSampleTest.IsUniformlyValidTwoSampleMeanDiffInterval`, `PaperLib.Statistics.TwoSampleTest.isUniformlyValidTwoSampleMeanDiffInterval_iff`, `PaperLib.Statistics.TwoSampleTest.isUniformlyValidTwoSampleMeanDiffInterval_hsuScheffe`, `PaperLib.Statistics.TwoSampleTest.exists_not_isUniformlyValidTwoSampleMeanDiffInterval`: uniform level-`(1 - α)` validity for the heteroscedastic two-sample Gaussian model, validity of the Hsu--Scheffé interval, and a general nontriviality witness.
- `PaperLib.Statistics.TwoSampleTest.banerjeeHalfWidth`, `PaperLib.Statistics.TwoSampleTest.banerjeeLower`, `PaperLib.Statistics.TwoSampleTest.banerjeeUpper`, `PaperLib.Statistics.TwoSampleTest.isUniformlyValidTwoSampleMeanDiffInterval_banerjee`: Banerjee's (1960) heteroscedastic two-sample interval `(x̄₂ - x̄₁) ± √(t*²_{α, |ι₁|-1} s₁²/|ι₁| + t*²_{α, |ι₂|-1} s₂²/|ι₂|)` and its uniform finite-sample validity via concavity of the `χ²₁` cumulative distribution function.
- `PaperLib.Statistics.TwoSampleTest.banerjeeUpper_sub_lower_le_hsuScheffe`, `PaperLib.Statistics.TwoSampleTest.ae_banerjeeUpper_sub_lower_lt_hsuScheffe`, `PaperLib.Statistics.TwoSampleTest.integral_banerjee_length_lt_hsuScheffe`, `PaperLib.Statistics.TwoSampleTest.lintegral_banerjee_length_lt_hsuScheffe`, `PaperLib.Statistics.TwoSampleTest.exists_uniformlyValid_shorter_than_hsuScheffe`: strict pointwise almost-sure and expected-length domination of Banerjee's interval over the Hsu--Scheffé interval whenever `|ι₁| ≠ |ι₂|`.

**Literature-linked results**

- *theorem, exact match* — Uniform finite-sample coverage validity >= 1 - alpha of Hsu--Scheffe and Banerjee (1960) intervals, general nontriviality witness, and strict pointwise almost-sure and expected-length domination of Banerjee's interval over Hsu--Scheffe whenever |iota_1| != |iota_2|. (28 declarations; Scheffé 1970; Mickey & Brown 1966; Hsu 1983; Robinson 1976)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Scheffé 1970](https://doi.org/10.1080/01621459.1970.10481179), *Practical Solutions of the Behrens-Fisher Problem*; [Mickey & Brown 1966](https://doi.org/10.1214/aoms/1177699457), *Bounds on the Distribution Functions of the Behrens-Fisher Statistic*; [Hsu 1983](https://doi.org/10.1007/978-1-4684-9324-5_8), *Contribution to the Theory of “Student’s” t-Test as Applied to the Problem of Two Samples*; [Robinson 1976](https://doi.org/10.1214/aos/1176343594), *Properties of Student's t and of the Behrens-Fisher Solution to the Two Means Problem*


