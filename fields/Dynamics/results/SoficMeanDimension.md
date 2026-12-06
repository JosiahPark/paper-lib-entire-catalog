# Sofic Mean Dimension

Area `PaperLib.Dynamics.SoficMeanDimension` of DeepMind's PaperLib: 8 modules, 192 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmenableCoincidence` | 2 | Hanfeng Li's Amenable Equivalence Theorem |
| `AmenableUpperBound` | 4 | Amenable Upper Bound for Sofic Mean Dimension |
| `Defs` | 68 | Sequential Sofic Approximations, Product Metrics, and Sofic Mean Dimension |
| `MetricComparison` | 3 | Metric Comparison Inequality for Sofic Mean Dimension |
| `MetricMeanDim` | 35 | Sofic Metric Mean Dimension and Dynamical Generation |
| `OpenCover` | 32 | Open-Cover Formulation of Sofic Mean Dimension and Essential Cube Cover |
| `Quasitiling` | 23 | Multiscale Sofic Quasitiling and Approximate Orbit Bridges |
| `SparseCone` | 25 | Group Dynamical Metrics, Right-Translate Følner Packing, and Sparse Cone Polyhedra |

### Hanfeng Li's Amenable Equivalence Theorem

`PaperLib.Dynamics.SoficMeanDimension.AmenableCoincidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SoficMeanDimension/AmenableCoincidence.lean) · 2 public theorems · 1 definitions · 1,103 lines

This module completes the proof of Hanfeng Li's equivalence theorem (2013) showing that for every continuous action of an infinite countable discrete amenable group $G$ on a nonempty compact metrizable space $X$, the sofic mean dimension $\mathrm{mdim}_\Sigma(X, G)$ along any sequential sofic approximation $\Sigma = ((d_i), (\sigma_i))$ coincides with the classical amenable mean topological dimension $\mathrm{mdim}(X, G)$.

**Main declarations**

- `Dynamics.meanDim_le_soficMeanDim`: infinite amenable lower bound $\mathrm{mdim}(X, G) \le \mathrm{mdim}_\Sigma(X, G)$ via multiscale greedy quasitilings and disjoint right-translate Følner packing.
- `Dynamics.soficMeanDim_eq_meanDim`: Hanfeng Li's coincidence theorem $\mathrm{mdim}_\Sigma(X, G) = \mathrm{mdim}(X, G)$ for infinite countable discrete amenable groups.

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Li 2013](https://doi.org/10.1016/j.aim.2013.05.005), *Sofic mean dimension*


### Amenable Upper Bound for Sofic Mean Dimension

`PaperLib.Dynamics.SoficMeanDimension.AmenableUpperBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SoficMeanDimension/AmenableUpperBound.lean) · 4 public theorems · 0 definitions · 584 lines

This module proves Hanfeng Li's general amenable upper bound: for every continuous action of a countable discrete amenable group $G$ (finite or infinite) on a nonempty compact metrizable space $X$ and every sequential sofic approximation $\Sigma = ((d_i), (\sigma_i))$ of $G$, $$\mathrm{mdim}_\Sigma(X, G) \le \mathrm{mdim}(X, G).$$

**Main declarations**

- `Dynamics.exists_lebesgue_number_finset_cover`: Lebesgue number lemma for finite open covers of nonempty compact metric spaces.
- `Dynamics.geometric_series_finset_le`: finite geometric-series bound for the multiscale quasitiling base $1 + 3\delta / 4$.
- `Dynamics.hasFoelnerSets_of_amenable`: bridge from `TauCeti.Amenable G` to `TauCeti.HasFoelnerSets G`.
- `Dynamics.soficMeanDim_le_meanDim`: general amenable upper bound $\mathrm{mdim}_\Sigma(X, G) \le \mathrm{mdim}(X, G)$.

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; Engelking 1989, *General Topology*; [Li 2013](https://doi.org/10.1016/j.aim.2013.05.005), *Sofic mean dimension*


### Sequential Sofic Approximations, Product Metrics, and Sofic Mean Dimension

`PaperLib.Dynamics.SoficMeanDimension.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SoficMeanDimension/Defs.lean) · 68 public theorems · 9 definitions · 1,056 lines

Flags: 3 formalization caveats

This module formalizes sequential sofic approximations $\Sigma = \{\sigma_i : G \to \mathrm{Sym}(d_i)\}_{i \in \mathbb{N}}$ of discrete groups, proves automatic degree divergence $d_i \to \infty$ for infinite groups, establishes existence of sequential sofic approximations for countable sofic (hence countable amenable) groups alongside an explicit cyclic-shift witness on `Multiplicative ℤ`, develops the normalized $\ell^2$ and $\ell^\infty$ product metrics $\rho_2$ and $\rho_\infty$ on `Fin d → K` with topological compatibility and comparison bounds, defines extended Gromov width dimension `Dynamics.widimWithBot` in `WithBot ℕ∞` and approximate orbit spaces `Dynamics.soficMapSet`, and defines Hanfeng Li's sofic mean dimension `Dynamics.soficMeanDim` in `WithBot ℝ≥0∞` together with its independence from the choice of compatible metric on compact spaces.

**Main declarations**

- `Group.IsSoficApproxSeq`, `Group.isSoficApproxSeq_iff_normHammingDist`, `Group.tendsto_atTop_of_sofic_hom_sep`, `Group.isSoficApproxSeq_of_infinite`, `Group.IsSoficApproxSeq.isSofic`, `Group.IsSofic.exists_isSoficApproxSeq`, `Group.isSofic_iff_exists_isSoficApproxSeq`, `Group.exists_isSoficApproxSeq_of_hasFoelnerSets`, `Group.exists_isSoficApproxSeq_of_amenable`, `Group.multiplicativeIntSoficApprox`, `Group.isSoficApproxSeq_multiplicativeInt`: sequential sofic approximations, normalized Hamming characterization, automatic degree divergence for infinite groups, equivalence with `Group.IsSofic` on countable groups, amenable existence, and explicit cyclic witness on `Multiplicative ℤ`.
- `Dynamics.prodDistL2`, `Dynamics.prodDistInfty`, `Dynamics.div_sqrt_mul_prodDistInfty_le_prodDistL2`, `Dynamics.prodDistL2_le_prodDistInfty`, `TopologicalSpace.IsCompatibleMetric.prodDistInfty`, `TopologicalSpace.IsCompatibleMetric.prodDistL2`: normalized $\ell^2$ and $\ell^\infty$ product metrics on `Fin d → K`, permutation invariance, Minkowski triangle inequality, comparison bounds, and topological compatibility.
- `Dynamics.widimWithBot`, `Dynamics.widimWithBot_of_isEmpty`, `Dynamics.widimWithBot_eq_coe`, `Dynamics.widimWithBot_anti`, `Dynamics.widimWithBot_le_of_distanceIncreasing`, `Dynamics.widimWithBot_le_of_lt_imp_lt`, `Dynamics.iSup_widimWithBot_eq_coveringDim`, `Dynamics.tendsto_widimWithBot_nhdsGT_zero`: extended Gromov width dimension in `WithBot ℕ∞` and small-scale recovery of covering dimension without nonemptiness assumptions.
- `Dynamics.soficMapSet`, `Dynamics.isClosed_soficMapSet`, `Dynamics.isCompact_soficMapSet`, `Dynamics.divNatWithBot`, `Dynamics.soficMeanDimWith`, `Dynamics.soficMeanDimWith_congr`, `Dynamics.soficMeanDim`, `Dynamics.soficMeanDim_eq_soficMeanDimWith`, `Dynamics.soficMeanDim_of_isEmpty`, `Dynamics.soficMeanDim_of_unique`: approximate orbit spaces, compactness, metric-dependent and intrinsic sofic mean dimension, metric independence, and empty and singleton evaluations.

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Li 2013](https://doi.org/10.1016/j.aim.2013.05.005), *Sofic mean dimension*; [Elek & Szabó 2005](https://doi.org/10.1007/s00208-005-0640-8), *Hyperlinearity, essentially free actions and L2-invariants. The sofic property*


### Metric Comparison Inequality for Sofic Mean Dimension

`PaperLib.Dynamics.SoficMeanDimension.MetricComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SoficMeanDimension/MetricComparison.lean) · 3 public theorems · 3 definitions · 1,470 lines

This module proves Hanfeng Li's fundamental comparison inequality (`[Li13, Thm 6.1]`) between sofic mean dimension and sofic metric mean dimension: for every continuous action of a group $G$ on a compact topological space $X$ and every sequence of permutations $\sigma_i : G \to \mathrm{Sym}(d_i)$ with positive degrees $d_i > 0$, $$ \mathrm{mdim}_\Sigma(X, G; \rho) \le \underline{\mathrm{mdim}}_{\Sigma,\mathrm{M}}(X, G; \rho) $$ for every compatible metric $\rho$ on $X$ (`Dynamics.soficMeanDimWith_le_soficLowerMetricMeanDimWith`), and consequently $\mathrm{mdim}_\Sigma(X, G) \le \mathrm{mdim}_{\Sigma,\mathrm{M}}(X, G)$ (`Dynamics.soficMeanDim_le_soficMetricMeanDim`).

**Main declarations**

- `Dynamics.soficMeanDimWith_le_soficLowerMetricMeanDimWith`: metric-dependent comparison $\mathrm{mdim}_\Sigma(X, \rho) \le \underline{\mathrm{mdim}}_{\Sigma,\mathrm{M}}(X, \rho)$ for every compatible metric $\rho$ on a compact space $X$ with positive approximation degrees.
- `Dynamics.soficMeanDimWith_le_soficUpperMetricMeanDimWith`: metric-dependent upper metric mean dimension bound $\mathrm{mdim}_\Sigma(X, \rho) \le \overline{\mathrm{mdim}}_{\Sigma,\mathrm{M}}(X, \rho)$.
- `Dynamics.soficMeanDim_le_soficMetricMeanDim`: intrinsic comparison $\mathrm{mdim}_\Sigma(X) \le \mathrm{mdim}_{\Sigma,\mathrm{M}}(X)$.

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; Engelking 1989, *General Topology*; [Li 2013](https://doi.org/10.1016/j.aim.2013.05.005), *Sofic mean dimension*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*


### Sofic Metric Mean Dimension and Dynamical Generation

`PaperLib.Dynamics.SoficMeanDimension.MetricMeanDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SoficMeanDimension/MetricMeanDim.lean) · 35 public theorems · 12 definitions · 1,336 lines

This module develops Hanfeng Li's lower and upper sofic metric mean dimensions $\underline{\mathrm{mdim}}_{\Sigma,\mathrm{M}}(X, \rho)$ and $\overline{\mathrm{mdim}}_{\Sigma,\mathrm{M}}(X, \rho)$, intrinsic sofic metric mean dimension $\mathrm{mdim}_{\Sigma,\mathrm{M}}(X)$, continuous pseudometric functions, and dynamically generating continuous pseudometrics. It establishes the dynamical-generation optimization theorem (`[Li13, Lem 4.4 / Prop 4.5]`): for any continuous action of a countable discrete group $G$ on a compact topological space $X$ and any sequential sofic approximation $\Sigma$, `Dynamics.soficMetricMeanDim G X d σ` equals the infimum of `Dynamics.soficLowerMetricMeanDimWith G d σ ρ'` over all dynamically generating continuous pseudometrics $\rho'$ (`Dynamics.soficMetricMeanDim_eq_iInf_isDynamicallyGenerating`).

**Main declarations**

- `TopologicalSpace.IsContinuousPseudometricFn`, `TopologicalSpace.IsCompatibleMetric.of_isContinuousPseudometricFn_eq_zero`, `Dynamics.IsDynamicallyGenerating`: continuous real-valued pseudometrics, compact definiteness upgrade to compatible metrics, and dynamically generating continuous pseudometrics.
- `Dynamics.IsSeparatedWith`, `Dynamics.sepCardWith`, `Dynamics.ennLogNat`, `Dynamics.divENNWithBot`, `Dynamics.divENNWithBotENN`: separated subsets, maximum separated cardinality in `ℕ∞`, extended logarithm in `WithBot ℝ≥0∞`, and `WithBot ℝ≥0∞` quotients.
- `Dynamics.soficScaleEntropyWith`, `Dynamics.soficScaleEntropy`, `Dynamics.soficLowerMetricMeanDimWith`, `Dynamics.soficUpperMetricMeanDimWith`, `Dynamics.soficMetricMeanDim`: scale entropies and metric mean dimensions in `WithBot ℝ≥0∞`.
- `Dynamics.soficMetricMeanDim_eq_iInf_isDynamicallyGenerating`: equivalence between minimizing lower sofic metric mean dimension over compatible metrics and over dynamically generating continuous pseudometrics.

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Li 2013](https://doi.org/10.1016/j.aim.2013.05.005), *Sofic mean dimension*


### Open-Cover Formulation of Sofic Mean Dimension and Essential Cube Cover

`PaperLib.Dynamics.SoficMeanDimension.OpenCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SoficMeanDimension/OpenCover.lean) · 32 public theorems · 9 definitions · 658 lines

Flags: 2 formalization caveats

This module develops Hanfeng Li's open-cover formulation of sofic mean dimension via reduced cover order `Topology.coverMinOrder` of restricted product covers on `Dynamics.soficMapSet`, establishes its exact coincidence `Dynamics.soficOpenCoverMeanDim_eq_soficMeanDim` with the width-dimension definition `Dynamics.soficMeanDim` on compact spaces, proves coordinate-reindexing invariance of approximate orbit spaces, and formalizes the essential binary cube cover theorem $D(\mathcal{V}^m) = m$ (`Topology.coverMinOrder_finsetCoverPow_cubeBinaryCover`) for $\mathcal{V} = \{[0, 2/3),\, (1/3, 1]\}$ on $[0, 1]^m$.

**Main declarations**

- `Dynamics.finsetCoverPow`, `Dynamics.finsetCoverPowRestrict`, `Dynamics.coverMinOrderWithBot`: finite power open covers $\mathcal{U}^d$, restrictions to `Y ⊆ (Fin d → X)`, and extended reduced cover order in `WithBot ℕ∞`.
- `Dynamics.coverMinOrderWithBot_le_widimWithBot_of_lebesgue`, `Dynamics.widimWithBot_le_coverMinOrderWithBot_of_diam_lt`: bidirectional comparison between reduced cover order of restricted product covers and Gromov width dimension on compact subsets.
- `Dynamics.soficOpenCoverMeanDimWith`, `Dynamics.soficOpenCoverMeanDim`, `Dynamics.soficOpenCoverMeanDimWith_eq_soficMeanDimWith`, `Dynamics.soficOpenCoverMeanDim_eq_soficMeanDim`: metric-dependent and intrinsic open-cover sofic mean dimension, metric independence, and coincidence with `Dynamics.soficMeanDim`.
- `Dynamics.widimWithBot_soficMapSet_permCongr`: invariance of microspace width dimension under permutation conjugation of finite vertex sets.
- `Topology.cubeBinaryCover`, `Topology.coverMinOrder_finsetCoverPow_cubeBinaryCover`: essential open cover $\mathcal{V} = \{[0, 2/3),\, (1/3, 1]\}$ of $[0, 1]$ and exact reduced cover order $D(\mathcal{V}^m) = m$.

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; Engelking 1989, *General Topology*; [Li 2013](https://doi.org/10.1016/j.aim.2013.05.005), *Sofic mean dimension*; [Gromov 1999](https://doi.org/10.1023/a:1009841100168), *Topological invariants of dynamical systems and spaces of holomorphic maps: I*


### Multiscale Sofic Quasitiling and Approximate Orbit Bridges

`PaperLib.Dynamics.SoficMeanDimension.Quasitiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SoficMeanDimension/Quasitiling.lean) · 23 public theorems · 5 definitions · 1,148 lines

This module formalizes the Elek–Szabó and Kerr–Li multiscale greedy quasitiling of a finite permutation model $\sigma : G \to \mathrm{Sym}(d)$ by nested Følner shapes $E_0, \dots, E_{k-1} \subseteq G$, establishes asymptotic full density of the good center set `Dynamics.soficGoodSet` along any sequential sofic approximation and existence of nested `(K, θ)`-invariant Følner towers, and proves the forward block-encoding $\ell^2$-equivariance and backward Markov bad-coordinate counting bridges connecting $X^m$ with the approximate orbit space `Dynamics.soficMapSet`.

**Main declarations**

- `Dynamics.soficGoodSet`, `Dynamics.mem_soficGoodSet_iff`, `Dynamics.tendsto_card_sdiff_soficGoodSet_div`, `Group.exists_nested_isFolnerInvariant`: the good center finset $\Omega_{\mathrm{good}}(E, F, \sigma) \subseteq \mathrm{Fin}\,d$, vanishing of the normalized bad-center fraction along sequential sofic approximations, and existence of nested `(K, θ)`-invariant Følner towers.
- `Dynamics.IsSoficQuasitiling`, `Dynamics.exists_isSoficQuasitiling`: multiscale $(E, F, \delta)$-quasitilings of `Fin d` under `σ` and the Elek–Szabó / Kerr–Li multiscale greedy quasitiling theorem with explicit uncovered-vertex upper bound.
- `Dynamics.IsSoficQuasitiling.blockEncode`, `Dynamics.IsSoficQuasitiling.continuous_blockEncode`, `Dynamics.IsSoficQuasitiling.le_prodDistInfty_blockEncode`, `Dynamics.IsSoficQuasitiling.prodDistL2_blockEncode_le`, `Dynamics.IsSoficQuasitiling.blockEncode_mem_soficMapSet`: the block-encoding map $\Phi_{\mathcal{Q}, x_0} : (\mathrm{Fin}\,m \to X) \to (\mathrm{Fin}\,d \to X)$, continuity, $\ell^\infty$ coordinate expansion, and forward $\ell^2$-equivariance.
- `Dynamics.IsSoficQuasitiling.badCoordFinset`, `Dynamics.IsSoficQuasitiling.card_badCoordFinset_le`: bad tile coordinates and the Markov bad-coordinate bound on `Dynamics.soficMapSet`.

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Kerr & Li 2011](https://doi.org/10.1007/s00222-011-0324-9), *Entropy and the variational principle for actions of sofic groups*; [Li 2013](https://doi.org/10.1016/j.aim.2013.05.005), *Sofic mean dimension*; [Elek & Szabó 2005](https://doi.org/10.1007/s00208-005-0640-8), *Hyperlinearity, essentially free actions and L2-invariants. The sofic property*


### Group Dynamical Metrics, Right-Translate Følner Packing, and Sparse Cone Polyhedra

`PaperLib.Dynamics.SoficMeanDimension.SparseCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SoficMeanDimension/SparseCone.lean) · 25 public theorems · 10 definitions · 965 lines

Flags: 1 formalization caveat

This module provides the geometric and combinatorial bridge lemmas needed for Hanfeng Li's coincidence theorem $\mathrm{mdim}_\Sigma(X, G) = \mathrm{mdim}(X, G)$ on infinite countable discrete amenable groups:

1. **Group dynamical metrics (`Dynamics.groupDynDist`)**: the supremum metric $\rho_S(x, y) = \max_{g \in S} \rho(g \cdot x, g \cdot y)$ for finite subsets $S \subseteq G$, its topological compatibility, right-translate invariance, union and `biUnion` subadditivity of Gromov width dimension $\mathrm{widim}_\varepsilon(X, \rho_S)$, and bidirectional comparison with open-cover join dimension `Dynamics.coverDim (Dynamics.finsetCoverJoin G S 𝒰)`.
2. **Disjoint right-translate Følner packing (`Group.exists_disjoint_right_translate_isFolnerInvariant`)**: in any infinite group $G$, finitely many `(F, θ)`-invariant finite subsets $D'_1, \dots, D'_m$ can be right-translated into pairwise disjoint copies whose union remains `(F, θ)`-invariant.
3. **Polyhedral cones and sparse cone products (`Dynamics.PolyhedralSkeleton`, `Dynamics.PolyhedralCone`, `Dynamics.SparseCone`)**: geometric cones over moment-curve polyhedral skeletons, cone coordinate separation, and covering dimension upper bounds $\dim(P \times \Sigma_{d, L}(\mathrm{Cone}(Q))) \le D + L(N + 1)$.

**Main declarations**

- `Dynamics.groupDynDist`, `Dynamics.groupDynDist_def`, `Dynamics.groupDynDist_empty`, `Dynamics.groupDynDist_eq_sup'`, `Dynamics.le_groupDynDist_of_mem`, `Dynamics.groupDynDist_image_mul_right`, `TopologicalSpace.IsCompatibleMetric.groupDynDist`, `Dynamics.widimWith_groupDynDist_image_mul_right`, `Dynamics.widimWith_groupDynDist_union_le`, `Dynamics.widimWith_groupDynDist_biUnion_le`, `Dynamics.widimWith_groupDynDist_le_coverDim_finsetCoverJoin`, `Dynamics.coverDim_finsetCoverJoin_le_widimWith_groupDynDist_add_one`: dynamical metric $\rho_S$, invariance, subadditivity, and cover-dimension comparison.
- `Group.exists_disjoint_right_translate_isFolnerInvariant`: pairwise disjoint right-translate Følner packing in infinite groups.
- `Dynamics.polyhedralVertex`, `Dynamics.PolyhedralSkeleton`, `Dynamics.PolyhedralCone`, `Dynamics.coneApex`, `Dynamics.conePt`, `Dynamics.SparseCone`, `Dynamics.hasCoveringDimLE_polyhedralCone`, `Dynamics.hasCoveringDimLE_sparseCone`, `Dynamics.hasCoveringDimLE_prod_sparseCone`: polyhedral skeletons, geometric cones, sparse coordinate spaces, and product covering-dimension bounds.

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; Engelking 1989, *General Topology*; [Gromov 1999](https://doi.org/10.1023/a:1009841100168), *Topological invariants of dynamical systems and spaces of holomorphic maps: I*; [Li 2013](https://doi.org/10.1016/j.aim.2013.05.005), *Sofic mean dimension*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*


