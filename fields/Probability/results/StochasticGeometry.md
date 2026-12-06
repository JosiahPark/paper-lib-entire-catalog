# Stochastic Geometry

Area `PaperLib.Probability.StochasticGeometry` of DeepMind's PaperLib: 45 modules, 1,601 public theorems, 252 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BooleanModel` | 39 | Germ–Grain Random Sets, Choquet Capacity, and the Stationary Boolean Model |
| `BooleanPercolation/PhaseTransition` | 44 | Phase Transition and Dimensional Dichotomy for Poisson–Gilbert Percolation |
| `BooleanPercolation/Subcritical` | 82 | Subcritical Regime for Poisson Boolean / Gilbert Percolation |
| `CampbellMecke/Basic` | 22 | Void Probabilities, Campbell's Theorem, and Giry Measurability Helpers |
| `CampbellMecke/Covariance` | 10 | Bivariate Mecke Identity, Second Moments, Covariance, and Witnesses |
| `CampbellMecke/FactorialMoment` | 31 | Multivariate Factorial Moment Integrals and $q$-Variate Campbell Formulas |
| `CampbellMecke/Mecke` | 3 | Forward and Converse Slivnyak–Mecke Characterization |
| `ClusterConnectivityConjecture` | 11 | $k$-Cluster Subgraphs and Torus Geometric Connectivity Threshold Conjecture |
| `ContactDistribution/Basic` | 24 | Spherical Contact Distributions, Empty-Space $J$-Functions, and Diffuse Poisson Simplicity |
| `ContactDistribution/PoissonVoronoi` | 9 | Support–Voronoi Duality and Expected Volume of the Typical Poisson–Voronoi Cell |
| `ContactDistribution/Regimes` | 33 | Clustered and Hard-Core Repulsive Point-Process Regimes for the Empty-Space $J$-Function |
| `DiskPointDistance` | 44 | Point-Distance Distributions on Planar Euclidean Disks |
| `EuclideanSpanningTree` | 16 | Minimum Euclidean Spanning Tree Length and Steele--Snyder Worst-Case Bound |
| `EuclideanTour/Basic` | 41 | Unit Hypercube Measure and Shortest Closed Euclidean Tour Length |
| `EuclideanTour/RectangleNice` | 24 | Uniform Rectangle Measures, Unique-Nearest-Point Niceness, and Partition Mixtures |
| `EuclideanTour/Serpentine` | 11 | Strip-Serpentine Planar TSP Upper Bound, Chernoff Hitting Tails, and General Position |
| `EuclideanTour/SteeleConcentration` | 44 | Doob Vertex-Exposure Martingale and Steele's Euclidean TSP Concentration |
| `GeneratingFunctional` | 40 | Positive Exponential Functional and Generating Functionals of Poisson Point Processes |
| `GraphDistanceStretch/Corridor` | 16 | Planar Corridor Geometry and Greedy Box-Stepping Combinatorics |
| `GraphDistanceStretch/Stretch` | 9 | DMPP Graph-Distance Stretch in Planar Random Geometric Graphs |
| `InhomogeneousRandomGraph` | 13 | Inhomogeneous Independent-Edge Random Graphs on `SimpleGraph V` |
| `LaguerreTessellation/Basic` | 95 | Laguerre Tessellations, Affine-Power Invariance, and Euclidean Cone Covering Bounds |
| `MarkedThinning` | 41 | Independent Marking, Random Displacement, Splitting, and Shot-Noise Processes |
| `PalmCalculus` | 48 | Palm Kernels, Reduced Slivnyak–Mecke Calculus, and Slivnyak's Characterization |
| `PlanarShotNoise` | 23 | Planar Power-Law Shot-Noise Processes and Radial Integration |
| `PoissonCluster/Basic` | 38 | Neyman–Scott Poisson Cluster Processes: Measurable Realization and Pathwise Integrality |
| `PoissonCluster/Capacity` | 12 | Boolean Capacity Functional and Comparison Bounds for Neyman–Scott Cluster Processes |
| `PoissonLineProcess` | 125 | Planar Poisson Line Processes, Secant Intersections, and Perpendicular Bisector Pushforwards |
| `PoissonLineProcess/Basic` | 32 | Normal-Offset Planar Lines and the Cauchy–Crofton Chord-Length Identity |
| `PoissonLineProcess/Cox` | 23 | Planar Poisson Line Processes and Poisson Line Cox Processes |
| `RandomCone/FaceNumbers` | 27 | Face Numbers of Pointed Cones and Expected Face Counts of Random Cones |
| `RandomCone/Wendel` | 29 | Schläfli Sign-Vector Counts, Hyperplane-Diffuse Laws, and Wendel's Theorem |
| `RandomConnectionDensity` | 4 | Radial Distance-Density Integration for Spatial Random Connection Models |
| `RandomConnectionModel` | 19 | The Spatial Random Connection Model and Conditional Markov Kernel |
| `RandomGeometricGraph` | 68 | Random Geometric Graphs and Conditional Binomial Degree Distributions |
| `RggSubgraph` | 33 | Subgraph Counts in Random Geometric Graphs and Poisson Concentration Rate Constants |
| `RggSubgraphConcentration` | 19 | Finite-Measure Random Geometric Subgraph Counts and Poisson Concentration Bridges |
| `ScheduledMarkedCluster` | 22 | Scheduled Marked Poisson Cluster Processes and Multi-Slot Shot-Noise Calculus |
| `SphericalCap` | 98 | Spherical Caps, Hausdorff Regularity, Polar Slices, and Radial Generator Intertwining |
| `StoppingSet/Basic` | 54 | Stopping Sets, Stopped σ-Algebras, and Outer Dyadic Approximation |
| `StoppingSet/StrongMarkov` | 20 | Zuyev's Strong Markov Property for Compact and Marked Stopping Sets |
| `TypicalVoronoiWidth` | 24 | Directional Width, Minimum Width, and the High-Dimensional Poisson–Voronoi Width Conjecture |
| `UnitSquareGeometry` | 78 | Unit-Square Disk Areas, Translation Invariance, and Near-Diagonal Concentration |
| `VoronoiArea` | 27 | Planar Voronoi Cell Area, Ridge Length, SSI Disc Bounds, and Sector Dissection |
| `VoronoiTessellation` | 76 | Metric Voronoi Tessellations, Delaunay Pairs, and Inner-Product Half-Space Convexity |

### Germ–Grain Random Sets, Choquet Capacity, and the Stationary Boolean Model

`PaperLib.Probability.StochasticGeometry.BooleanModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/BooleanModel.lean) · 39 public theorems · 3 definitions · 871 lines

This module introduces the hitting locus of a grain map, the germ–grain union generated by the topological support of a measure, and the Choquet capacity functional of a random set. For Poisson random measures, we establish the Matheron capacity formula `T_Ξ(K) = 1 - exp(-Λ(hittingLocus G K))` both unconditionally on open hitting loci and on locally compact Polish Borel spaces with intensities finite on compact sets. Combining Robbins' coverage theorem with translation and reflection invariance of Euclidean Haar volume yields the exact point-coverage probability, expected covered volume, and closed-ball parallel-set volume formula for the stationary Boolean model.

**Main declarations**

- `ProbabilityTheory.hittingLocus`: set `{x | (G x ∩ K).Nonempty}` of germs whose grain hits `K`, with Minkowski hitting duality `hittingLocus (fun x ↦ x +ᵥ K₀) K = K - K₀`.
- `ProbabilityTheory.germGrainSet`: topological-support union `⋃ x ∈ μ.support, G x` of grains.
- `MeasureTheory.Measure.capacityFunctional`: Choquet capacity `P {ω | (Ξ ω ∩ K).Nonempty}`, with subadditivity, inclusion–exclusion, 2-alternating strong subadditivity, and upward continuity.
- `ProbabilityTheory.germGrainSet_inter_nonempty_iff_measure_ne_zero_of_isOpen`, `MeasureTheory.Measure.IsIntegerValued.germGrainSet_inter_nonempty_iff`: deterministic bridges between hitting the germ–grain union and nonzero measure of the hitting locus.
- `TauCeti.Probability.IsPoissonRandomMeasure.capacityFunctional_germGrainSet_of_isOpen`, `TauCeti.Probability.IsPoissonRandomMeasure.capacityFunctional_germGrainSet_of_ae`, `TauCeti.Probability.IsPoissonRandomMeasure.capacityFunctional_germGrainSet`: Matheron–Poisson Boolean capacity formulas.
- `MeasureTheory.lintegral_measure_inter_eq_setLIntegral_capacityFunctional_singleton`: Robbins' coverage theorem on s-finite product spaces.
- `ProbabilityTheory.measurableSet_mem_germGrainSet_vadd`, `TauCeti.Probability.IsPoissonRandomMeasure.measure_mem_germGrainSet_vadd_eq`, `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_volume_germGrainSet_vadd_inter`, `ProbabilityTheory.volume_hittingLocus_vadd_closedBall`, `TauCeti.Probability.IsPoissonRandomMeasure.capacityFunctional_germGrainSet_vadd_closedBall`: joint measurability, stationary Boolean volume fraction, expected covered volume, and closed-ball parallel-set identity on finite-dimensional real inner product spaces.
- `TauCeti.Probability.exists_boolean_model_volume_fraction_pos_lt_real`, `TauCeti.Probability.not_const_capacityFunctional_dirac_germGrainSet_real`: domain-authentic positive and negative witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Capacity functional identities, stationarity, and void-probability formulas for stationary Poisson Boolean models. (39 declarations; Serra 1980; Molchanov 1995)

**Sources**: [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Serra 1980](https://doi.org/10.1016/0146-664x(80)90006-4), *The Boolean model and random sets*; [Molchanov 1995](https://doi.org/10.1017/s0001867800046231), *Statistics of the Boolean model: from the estimation of means to the estimation of distributions*


### Phase Transition and Dimensional Dichotomy for Poisson–Gilbert Percolation

`PaperLib.Probability.StochasticGeometry.BooleanPercolation.PhaseTransition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/BooleanPercolation/PhaseTransition.lean) · 44 public theorems · 9 definitions · 869 lines

This module establishes the complete dimensional phase-transition dichotomy for the homogeneous Poisson–Gilbert connection graph on `EuclideanSpace ℝ (Fin d)`:

1. **One-dimensional non-percolation (`d = 1`)**: using mutually independent empty gap intervals of length `2` on both rays, every intensity `z : ℝ≥0` and radius `r : ℝ` satisfies `gilbertPercolationProb 1 z r = 0`, hence `unitConnectionThreshold 1 = ⊤`.
2. **Planar edge-box embedding (`2 ≤ d`)**: embedding `Combinatorics.Grid.gridGraphZ2` into the first two coordinates of `EuclideanSpace ℝ (Fin d)` at spacing `1 / 2`, we associate pairwise disjoint half-open coordinate boxes `edgeBox d e` of half-width `1 / (16 * (d + 1))` and equal volume `(1 / (8 * (d + 1))) ^ d` around the midpoint of each grid edge `e`. Any two points in boxes of edges sharing a vertex lie within Euclidean distance `5 / 8 ≤ 1`, and any point in a box of an edge incident to `(0, 0)` lies within distance `5 / 16 ≤ 1` of the origin.
3. **Deterministic cluster coupling and Poisson–Bernoulli pushforward**: declaring an edge open iff `ω.pts ∩ edgeBox d e` is nonempty yields a measurable map `edgeBoxOpenConfig d` pushing `poissonConfigMeasure z volume` forward to `gridGraphZ2.bondMeasure (edgeOpenProb d z)` with `edgeOpenProb d z = 1 - exp (-z * edgeBoxVolume d)`. Whenever the open bond cluster of `(0, 0)` is infinite, `gilbertOriginCluster d 1 ω` is infinite.
4. **Supercritical percolation and dimensional dichotomy**: applying the Peierls contour lower bound on `gridGraphZ2` (`bondTheta_gridGraphZ2_ge_of_seven_eighths_le`) gives an explicit supercritical threshold `supercriticalIntensity d := 3 * (8 * (d + 1)) ^ d`, proving `ENNReal.ofReal (27 / 32) ≤ gilbertPercolationProb d z 1` for all `z ≥ supercriticalIntensity d`, `unitConnectionThreshold d ≤ supercriticalIntensity d < ⊤`, `unitConnectionThreshold d < ⊤ ↔ 2 ≤ d`, and quantitative `ℝ`-valued bounds including the explicit `d = 2` witness `π⁻¹ ≤ (unitConnectionThreshold 2).toReal ≤ 1728`.

**Main declarations**

- **One-dimensional non-percolation**: `gilbertPercolationProb_one_dim`, `unitConnectionThreshold_one`.
- **Edge-box geometry (`2 ≤ d`)**: `edgeBoxHalfWidth`, `edgeBoxVolume`, `embedGridVertex`, `gridEdgeMidpoint`, `edgeBox`, `measurableSet_edgeBox`, `volume_edgeBox`, `pairwise_disjoint_edgeBox`, `dist_zero_le_one_of_mem_edgeBox_origin`, `dist_le_one_of_mem_edgeBox_shared`.
- **Coupling & Bernoulli pushforward**: `edgeBoxOpenConfig`, `measurable_edgeBoxOpenConfig`, `edgeOpenProb`, `map_edgeBoxOpenConfig_poissonConfigMeasure`, `gilbertOriginInfEvent_of_bondCluster_infinite`, `bondTheta_le_gilbertPercolationProb`.
- **Supercriticality & dichotomy**: `supercriticalIntensity`, `twenty_seven_div_thirty_two_le_gilbertPercolationProb`, `unitConnectionThreshold_le_supercriticalIntensity`, `unitConnectionThreshold_ne_top`, `unitConnectionThreshold_lt_top`, `unitConnectionThreshold_lt_top_iff`, `unitConnectionThreshold_eq_top_iff`, `gilbertPercolationProb_pos_of_unitConnectionThreshold_lt`, `gilbertPercolationProb_pos_of_unitConnectionThreshold_lt_mul`, `inv_unitBallVolume_le_toReal_unitConnectionThreshold`, `toReal_unitConnectionThreshold_pos`, `toReal_unitConnectionThreshold_le_supercriticalIntensity`, `unitBallVolume_two`, `unitConnectionThreshold_two_witness`.

**Literature-linked results**

- *theorem, close match* — Phase-transition dichotomy for Poisson-Gilbert percolation showing absence of percolation in d=1 and existence of an infinite cluster for d >= 2. (44 declarations; Gilbert 1961; Hall 1985; Meester & Roy 1994)

**Sources**: [Meester & Roy 1996](https://doi.org/10.1017/cbo9780511895357), *Continuum Percolation*; [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*; [Gilbert 1961](https://doi.org/10.1137/0109045), *Random Plane Networks*; [Hall 1985](https://doi.org/10.1214/aop/1176992809), *On Continuum Percolation*; [Meester & Roy 1994](https://doi.org/10.1214/aoap/1177004978), *Uniqueness of Unbounded Occupied and Vacant Components in Boolean Models*


### Subcritical Regime for Poisson Boolean / Gilbert Percolation

`PaperLib.Probability.StochasticGeometry.BooleanPercolation.Subcritical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/BooleanPercolation/Subcritical.lean) · 82 public theorems · 13 definitions · 1,235 lines

Graph-theoretic foundations, measurability, affine invariance, Poisson superposition, the branching path-counting lower bound (`v_d⁻¹ ≤ z_c(d)`), and subcritical box-to-boundary crossing decay for the Poisson–Gilbert connection graph on `EuclideanSpace ℝ (Fin d)`.

**Main declarations**

- **Volume & graph**: `unitBallVolume`, `volume_closedBall_eq_unitBallVolume`, `gilbertConfigGraph`, `gilbertConfigGraph_adj_iff`, `gilbertConfigGraph_mono`.
- **Chains, paths & clusters**: `HasGilbertChainLen`, `HasGilbertPath`, `hasGilbertPath_iff_reachable`, `measurable_tsum_distinctTuples`, `measurableSet_hasGilbertChainLen`, `measurableSet_hasGilbertPath`, `gilbertClusterFrom`, `gilbertOriginCluster`, `gilbertClusterInfEvent`, `gilbertOriginInfEvent`, `mem_gilbertClusterInfEvent_iff_forall_hasGilbertPath`, `measurableSet_gilbertOriginInfEvent`.
- **Symmetries & threshold**: `PointConfig.translate`, `PointConfig.scale`, `map_translate_poissonConfigMeasure`, `map_scale_poissonConfigMeasure`, `map_union_prod_poissonConfigMeasure`, `poissonConfigMeasure_mono_intensity`, `gilbertPercolationProb`, `poissonConfigMeasure_gilbertClusterInfEvent_eq`, `gilbertPercolationProb_scaling`, `unitConnectionThreshold`, `gilbertPercolationProb_eq_zero_of_mul_lt_unitConnectionThreshold`, `unitConnectionThreshold_le_of_pos`.
- **Branching bound & decay**: `poissonConfigMeasure_hasGilbertChainLen_closedBall_le`, `gilbertPercolationProb_le_pow`, `gilbertPercolationProb_eq_zero_of_mul_lt_one`, `inv_unitBallVolume_le_unitConnectionThreshold`, `unitConnectionThreshold_pos`, `poissonConfigMeasure_iInter_hasGilbertPath_le`, `tendsto_poissonConfigMeasure_hasGilbertPath_compl_closedBall`.
- **Witnesses**: `exists_gilbertConfigGraph_adj_and_not_adj`, `exists_hasGilbertPath_and_not_hasGilbertPath`, `unitConnectionThreshold_one_ge_half`.

**Literature-linked results**

- *theorem, close match* — Measurability, affine equivariance, and subcritical exponential/absence-of-percolation estimates for Poisson Boolean models. (82 declarations; Gilbert 1961; Gouéré 2008; Hall 1985)

**Sources**: [Meester & Roy 1996](https://doi.org/10.1017/cbo9780511895357), *Continuum Percolation*; [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*; [Gilbert 1961](https://doi.org/10.1137/0109045), *Random Plane Networks*; [Gouéré 2008](https://doi.org/10.1214/07-aop352), *Subcritical regimes in the Poisson Boolean model of continuum percolation*; [Hall 1985](https://doi.org/10.1214/aop/1176992809), *On Continuum Percolation*


### Void Probabilities, Campbell's Theorem, and Giry Measurability Helpers

`PaperLib.Probability.StochasticGeometry.CampbellMecke.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/CampbellMecke/Basic.lean) · 22 public theorems · 1 definitions · 462 lines

This module develops the void-probability API for general random measures, proves Campbell's first-moment formulas and uniqueness in law for Poisson random measures without sigma-finiteness hypotheses on the intensity, establishes the canonical realization under `Λ.poissonLaw`, and provides Giry-measurability lemmas for measure addition, Dirac insertion, and truncated kernel integration.

**Main declarations**

- `MeasureTheory.Measure.voidProb`, `MeasureTheory.Measure.voidProb_dirac_dirac_real`: void probability `P {ω | N ω A = 0}` of a random measure on a set `A` and its nontrivial Dirac witness on `ℝ`.
- `ProbabilityTheory.IdentDistrib.voidProb_eq`: invariance of void probabilities under equality in distribution.
- `TauCeti.Probability.isPoissonRandomMeasure_poissonLaw`: canonical realization of a Poisson random measure with sigma-finite intensity `Λ` under `Λ.poissonLaw`.
- `TauCeti.Probability.IsPoissonRandomMeasure.bind_eq`, `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_lintegral_eq`, `TauCeti.Probability.IsPoissonRandomMeasure.ae_integrable`, `TauCeti.Probability.IsPoissonRandomMeasure.integrable_integral`, `TauCeti.Probability.IsPoissonRandomMeasure.integral_integral_eq`, `TauCeti.Probability.IsPoissonRandomMeasure.voidProb_eq`, `TauCeti.Probability.IsPoissonRandomMeasure.map_eq`, `TauCeti.Probability.IsPoissonRandomMeasure.map_eq_poissonLaw`: unconditional intensity, Campbell's Lebesgue and Bochner integral formulas, void probability, and uniqueness in law.
- `MeasureTheory.Measure.measurable_add_measure`, `MeasureTheory.Measure.measurable_add_dirac`, `MeasureTheory.Measure.measurable_indicator_lt_top_setLIntegral_param`, `MeasureTheory.Measure.measurable_indicator_lt_top_setLIntegral`: Giry-measurability of measure addition, Dirac insertion, and truncated kernel integration.

**Literature-linked results**

- *theorem, close match* — Measurability helpers, void-probability identities, and elementary Campbell theorem for Poisson point processes. (22 declarations; Penrose 2003; Chiu, Stoyan, Kendall & Mecke 2013)

**Sources**: [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*


### Bivariate Mecke Identity, Second Moments, Covariance, and Witnesses

`PaperLib.Probability.StochasticGeometry.CampbellMecke.Covariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/CampbellMecke/Covariance.lean) · 10 public theorems · 1 definitions · 446 lines

This module derives the iterated and product bivariate Mecke identities for Poisson random measures with sigma-finite intensity, establishes second-moment, `L²(P)`-membership, bilinear covariance, and variance formulas for Poisson linear functionals, and provides positive and negative witnesses on `ℝ`.

**Main declarations**

- `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_lintegral_mecke`, `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_mecke_prod`: iterated and product bivariate Mecke identities separating off-diagonal and diagonal contributions.
- `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_sq_lintegral`: second moment of a nonnegative Poisson linear functional.
- `TauCeti.Probability.IsPoissonRandomMeasure.integrable_sub_mul_sub`, `TauCeti.Probability.IsPoissonRandomMeasure.integral_sub_mul_sub`, `TauCeti.Probability.IsPoissonRandomMeasure.memLp_two_integral`, `TauCeti.Probability.IsPoissonRandomMeasure.covariance_integral`, `TauCeti.Probability.IsPoissonRandomMeasure.variance_integral`: `L²(P)` membership and bilinear covariance and variance identities for real-valued Poisson linear functionals.
- `TauCeti.Probability.exists_poisson_voidProb_pos_lt_one_real`, `TauCeti.Probability.not_isPoissonRandomMeasure_dirac_dirac_real`: domain-authentic positive and negative witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Iterated and product bivariate Mecke identities and explicit second-moment covariance formulas. (10 declarations; Lachieze-Rey & Peccati 2013; Daley & Vere-Jones 2007)

**Sources**: [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Lachieze-Rey & Peccati 2013](https://doi.org/10.1214/ejp.v18-2104), *Fine Gaussian fluctuations on the Poisson space, I: contractions, cumulants and geometric random graphs*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*


### Multivariate Factorial Moment Integrals and $q$-Variate Campbell Formulas

`PaperLib.Probability.StochasticGeometry.CampbellMecke.FactorialMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/CampbellMecke/FactorialMoment.lean) · 31 public theorems · 5 definitions · 1,077 lines

For a point configuration or measure `ξ` on a measurable space `X` and an order `q : ℕ`, the `q`-fold distinct-tuple Lebesgue functional `MeasureTheory.factorialLIntegral q ξ f` integrates a nonnegative function `f : (Fin q → X) → ℝ≥0∞` iteratively while restricting each inner integral to the complement of the previously selected points. On any finite simple sum of Dirac masses `∑ i ∈ s, Measure.dirac (x i)`, `factorialLIntegral q` coincides with the exact finite sum over all injective maps `Fin q ↪ {i // i ∈ s}` (ordered pairwise-distinct `q`-tuples from `x '' s`).

**Main declarations**

- `MeasureTheory.factorialLIntegral`: `q`-fold distinct-tuple Lebesgue functional on `Measure X`, with `factorialLIntegral_zero`, `factorialLIntegral_succ`, `factorialLIntegral_one`, `factorialLIntegral_two`, `factorialLIntegral_zero_measure`, and `factorialLIntegral_finsetSum_dirac`.
- `MeasureTheory.factorialIntegral`: signed `ℝ`-valued `q`-fold distinct-tuple functional defined via positive and negative parts, with `factorialIntegral_def`, `factorialIntegral_zero`, `factorialIntegral_zero_measure`, `factorialIntegral_eq_toReal_of_nonneg`, `factorialIntegral_one`, `factorialIntegral_two_of_lt_top`, and `factorialIntegral_finsetSum_dirac`.
- `MeasureTheory.pi_withDensity`: product of `withDensity` measures equals `withDensity` of the coordinate product density on `Measure.pi`.
- `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_factorialLIntegral`: multivariate Campbell–Mecke $q$-th factorial moment identity for nonnegative measurable functions under sigma-finite atomless intensity `Λ` on any space with measurable diagonal (`[MeasurableEq X]`).
- `TauCeti.Probability.IsPoissonRandomMeasure.integrable_factorialIntegral`, `TauCeti.Probability.IsPoissonRandomMeasure.integral_factorialIntegral`: `L¹(P)` integrability and signed Bochner $q$-th factorial moment identity under `Measure.pi (fun _ : Fin q ↦ Λ)`.
- `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_factorialLIntegral_withDensity`, `TauCeti.Probability.IsPoissonRandomMeasure.integrable_factorialIntegral_withDensity`, `TauCeti.Probability.IsPoissonRandomMeasure.integral_factorialIntegral_withDensity`: inhomogeneous density Campbell formulas on any sigma-finite atomless space.
- `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_factorialLIntegral_euclidean`, `TauCeti.Probability.IsPoissonRandomMeasure.integrable_factorialIntegral_euclidean`, `TauCeti.Probability.IsPoissonRandomMeasure.integral_factorialIntegral_euclidean`: Euclidean `(Fin d → ℝ)` inhomogeneous Poisson point process Campbell formulas.
- `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_withDensity_real`, `TauCeti.Probability.IsPoissonRandomMeasure.integrable_integral_withDensity_real`, `TauCeti.Probability.IsPoissonRandomMeasure.integral_withDensity_real`, `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_bivariate_compl_withDensity_real`, `TauCeti.Probability.IsPoissonRandomMeasure.integrable_bivariate_compl_withDensity_real`, `TauCeti.Probability.IsPoissonRandomMeasure.integral_bivariate_compl_withDensity_real`: explicit `q = 1` and `q = 2` inhomogeneous Campbell corollaries on `ℝ`.
- `TauCeti.Probability.exists_poisson_bivariate_factorialIntegral_real`, `TauCeti.Probability.lintegral_factorialLIntegral_smul_dirac_ne_pi_real`: domain-authentic positive witness on `ℝ` and `[NullSingletonClass]` sharpness counterexample for atomic intensity.

**Literature-linked results**

- *theorem, close match* — Multivariate Campbell-Mecke factorial moment formulas for Poisson point processes. (31 declarations; Chiu, Stoyan, Kendall & Mecke 2013; Schneider & Weil 2008)

**Sources**: [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*


### Forward and Converse Slivnyak–Mecke Characterization

`PaperLib.Probability.StochasticGeometry.CampbellMecke.Mecke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/CampbellMecke/Mecke.lean) · 3 public theorems · 1 definitions · 630 lines

This module establishes the forward and converse Slivnyak–Mecke insertion characterization for Poisson random measures with sigma-finite intensity `Λ`, bridging finite Poisson laws via infinite product decompositions and solving the Laplace-functional integral equation for the converse.

**Main declarations**

- `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_mecke`: forward Slivnyak–Mecke insertion identity for Poisson random measures with sigma-finite intensity.
- `TauCeti.Probability.isPoissonRandomMeasure_of_lintegral_mecke`: converse Slivnyak–Mecke theorem recovering the Poisson Laplace functional from the insertion identity.
- `TauCeti.Probability.isPoissonRandomMeasure_iff_lintegral_mecke`: full equivalence characterizing Poisson random measures via Mecke's insertion identity.

**Literature-linked results**

- *theorem, close match* — Forward and converse Slivnyak-Mecke insertion characterization of Poisson point processes. (3 declarations; Schneider & Weil 2008; Daley & Vere-Jones 2007)

**Sources**: [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*


### $k$-Cluster Subgraphs and Torus Geometric Connectivity Threshold Conjecture

`PaperLib.Probability.StochasticGeometry.ClusterConnectivityConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/ClusterConnectivityConjecture.lean) · 11 public theorems · 2 definitions · 292 lines

Flags: states conjecture(s)

For an undirected simple graph $G = (V, E)$ and an integer threshold $k \in \mathbb{N}$, the $k$-cluster subgraph of $G$ is the induced subgraph on all vertices whose connected component in $G$ has cardinality at least $k$. This subgraph is connected if and only if $G$ has exactly one connected component of cardinality at least $k$.

**Main declarations**

- `SimpleGraph.kClusterSubgraph`, `SimpleGraph.kClusterSubgraph_def`, `SimpleGraph.kClusterSubgraph_adj`, `SimpleGraph.kClusterSubgraph_reachable_iff`, `SimpleGraph.kClusterSubgraph_connected_iff_ncard_eq_one`, `SimpleGraph.kClusterSubgraph_zero_connected_iff`, `SimpleGraph.kClusterSubgraph_one_connected_iff`, `SimpleGraph.kClusterSubgraph_top_connected`, `SimpleGraph.not_kClusterSubgraph_bot_connected`: the $k$-cluster induced subgraph and its connectivity characterizations.
- `ProbabilityTheory.TorusGeometricKClusterConjecture`, `ProbabilityTheory.torusGeometricKClusterConjecture_def`, `ProbabilityTheory.torusGeometricKClusterConjecture_iff`, `ProbabilityTheory.TorusGeometricKClusterConjecture.tendsto_connected_one`: canonical statement of the $k$-cluster connectivity threshold conjecture for Poisson random geometric graphs on the flat torus $\mathbb{T}^d$.

**Literature-linked results**

- *conjecture, exact match* — Open k-cluster connectivity threshold conjecture for homogeneous Poisson random geometric graphs on the flat torus T^d. (1 declaration; Penrose 1999; Penrose 1997)
- *theorem, close match* — Characterizations of k-cluster subgraph connectivity and threshold reductions. (11 declarations; Penrose 1999; Penrose 1997)

**Sources**: [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*; [Meester & Roy 1996](https://doi.org/10.1017/cbo9780511895357), *Continuum Percolation*; [Penrose 1999](https://doi.org/10.1002/(sici)1098-2418(199909)15:2<145::aid-rsa2>3.0.co;2-g), *On k-connectivity for a geometric random graph*; [Penrose 1997](https://doi.org/10.1214/aoap/1034625335), *The longest edge of the random minimal spanning tree*


### Spherical Contact Distributions, Empty-Space $J$-Functions, and Diffuse Poisson Simplicity

`PaperLib.Probability.StochasticGeometry.ContactDistribution.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/ContactDistribution/Basic.lean) · 24 public theorems · 2 definitions · 488 lines

Flags: 1 formalization caveat

This module defines the spherical contact distribution function and the Van Lieshout–Baddeley empty-space $J$-function for random measures on pseudometric spaces, proves monotonicity, distributional invariance, and right-continuity of closed-ball void probabilities and spherical contact distributions, establishes the Euclidean Weibull contact law and the constant-$1$ empty-space $J$-function for Poisson random measures, and proves almost-sure simplicity of diffuse-intensity Poisson random measures.

**Main declarations**

- `MeasureTheory.Measure.sphericalContact`, `MeasureTheory.Measure.emptySpaceJ`: spherical contact distribution `P {ω | N ω (Metric.closedBall x r) ≠ 0}` and real-valued empty-space $J$-function.
- `ProbabilityTheory.IdentDistrib.sphericalContact_eq`, `ProbabilityTheory.IdentDistrib.emptySpaceJ_eq`: invariance of spherical contact distributions and empty-space $J$-functions under equality in distribution.
- `MeasureTheory.Measure.continuousWithinAt_voidProb_closedBall_Ici`, `MeasureTheory.Measure.tendsto_voidProb_closedBall_nhdsGT`, `MeasureTheory.Measure.continuousWithinAt_sphericalContact_Ici`, `MeasureTheory.Measure.continuousWithinAt_sphericalContact_Ici_of_isLocallyFiniteMeasure`: right-continuity of closed-ball void probabilities and spherical contact distributions.
- `TauCeti.Probability.IsPoissonRandomMeasure.sphericalContact_smul_volume`, `TauCeti.Probability.IsPoissonRandomMeasure.toReal_sphericalContact_smul_volume`, `TauCeti.Probability.IsPoissonRandomMeasure.emptySpaceJ_const_map`, `TauCeti.Probability.IsPoissonRandomMeasure.ae_apply_singleton_le_one`: Euclidean Weibull contact law, constant-$1$ Poisson $J$-function, and almost-sure simplicity under diffuse intensity.

**Literature-linked results**

- *theorem, close match* — Evaluation J = 1 for diffuse Poisson processes and monotonicity/regularity of spherical contact distributions. (24 declarations; van Lieshout & Baddeley 1996; Last & Penrose 2017)

**Sources**: [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Illian, Penttinen, Stoyan & Stoyan 2007](https://doi.org/10.1002/9780470725160), *Statistical Analysis and Modelling of Spatial Point Patterns*; [van Lieshout & Baddeley 1996](https://doi.org/10.1111/j.1467-9574.1996.tb01501.x), *A nonparametric measure of spatial interaction in point patterns*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*


### Support–Voronoi Duality and Expected Volume of the Typical Poisson–Voronoi Cell

`PaperLib.Probability.StochasticGeometry.ContactDistribution.PoissonVoronoi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/ContactDistribution/PoissonVoronoi.lean) · 9 public theorems · 0 definitions · 398 lines

This module establishes empty-ball support–Voronoi duality and joint Giry–Borel measurability for Voronoi cells generated by the topological support of a random measure, proves the reciprocal-rate formula $\mathbb{E}[\mathrm{vol}(V_x(N + \delta_x))] = \lambda^{-1}$ (in both extended-real Lebesgue and real Bochner forms) for the typical cell of a homogeneous Euclidean Poisson–Voronoi tessellation, and provides an active combined witness on $\mathbb{R}$.

**Main declarations**

- `Metric.mem_voronoiCell_support_iff`, `Metric.mem_voronoiCell_support_add_dirac_self_iff`: empty-ball support–Voronoi duality `y ∈ voronoiCell μ.support x ↔ μ (ball y (dist y x)) = 0`.
- `Metric.measurableSet_mem_voronoiCell_support_prod`, `Metric.measurableSet_mem_voronoiCell_support`: joint Giry–Borel product measurability of support–Voronoi cell membership on separable pseudometric Borel spaces.
- `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_volume_voronoiCell_support_add_dirac`, `TauCeti.Probability.IsPoissonRandomMeasure.ae_volume_voronoiCell_support_add_dirac_lt_top`, `TauCeti.Probability.IsPoissonRandomMeasure.integrable_volumeReal_voronoiCell_support_add_dirac`, `TauCeti.Probability.IsPoissonRandomMeasure.integral_volumeReal_voronoiCell_support_add_dirac`: expected volume $\lambda^{-1}$, almost-sure finiteness, and Bochner integrability of the typical Euclidean Poisson–Voronoi cell.
- `TauCeti.Probability.exists_poisson_sphericalContact_and_voronoi_volume_real`: combined active witness on $\mathbb{R}$ for spherical contact, constant-$1$ $J$-function, and typical Voronoi cell length.

**Literature-linked results**

- *theorem, close match* — Support-Voronoi duality and expected volume identity for the typical Euclidean Poisson-Voronoi cell. (9 declarations; Muche & Stoyan 1992; Calka 2003; Hug, Reitzner & Schneider 2004)

**Sources**: [Møller 1994](https://doi.org/10.1007/978-1-4612-2652-9), *Lectures on Random Voronoi Tessellations*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Muche & Stoyan 1992](https://doi.org/10.1017/s0021900200043229), *Contact and chord length distributions of the Poisson Voronoi tessellation*; [Calka 2003](https://doi.org/10.1017/s0001867800012623), *An explicit expression for the distribution of the number of sides of the typical Poisson-Voronoi cell*; [Hug, Reitzner & Schneider 2004](https://doi.org/10.1017/s0001867800013057), *Large Poisson-Voronoi cells and Crofton cells*


### Clustered and Hard-Core Repulsive Point-Process Regimes for the Empty-Space $J$-Function

`PaperLib.Probability.StochasticGeometry.ContactDistribution.Regimes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/ContactDistribution/Regimes.lean) · 33 public theorems · 6 definitions · 754 lines

This module constructs two explicit stationary simple point processes on $\mathbb{R}$ witnessing both strict non-Poisson regimes of the Van Lieshout–Baddeley empty-space $J$-function:

- A Bernoulli($1/2$)-modulated homogeneous Poisson process of base rate $2\alpha$ on $\mathbb{R}$, with intensity $\alpha \cdot \mathrm{vol}$, reduced Palm kernel equal to the unmodulated Poisson law of rate $2\alpha$, and strictly clustered $J$-function $J_x(r) = 2e^{-4\alpha r} / (1 + e^{-4\alpha r}) < 1$ for all $\alpha > 0$ and $r > 0$.
- The randomly shifted unit lattice $\sum_{k \in \mathbb{Z}} \delta_{k + u}$ ($u \sim \mathrm{Unif}[0, 1)$), with unit Lebesgue intensity, deterministic punctured-lattice reduced Palm kernel, and strictly hard-core repulsive $J$-function $J_x(r) = (1 - 2r)^{-1} > 1$ for all $r \in (0, 1/2)$.

**Main definitions**

- `PaperLib.ProbabilityTheory.clusteredBernoulliPoissonLaw`: sample-space law $\mathrm{Ber}(1/2) \otimes \Pi_{2\alpha \cdot \lambda}$ on `Bool × Measure ℝ`.
- `PaperLib.ProbabilityTheory.clusteredBernoulliPoissonProcess`: Bernoulli-modulated Poisson random measure `(b, μ) ↦ if b then μ else 0` on `ℝ`.
- `PaperLib.ProbabilityTheory.shiftedLatticeLaw`: uniform shift law on `Ico (0 : ℝ) 1`.
- `PaperLib.ProbabilityTheory.shiftedLatticeProcess`: shifted unit lattice `∑ k : ℤ, Measure.dirac ((k : ℝ) + u)` on `ℝ`.
- `PaperLib.ProbabilityTheory.reducedLatticeMeasure`: punctured lattice configuration `∑ m : {m : ℤ // m ≠ 0}, Measure.dirac (x + (m : ℤ))` centered at `x : ℝ`.
- `PaperLib.ProbabilityTheory.shiftedLatticeReducedPalmKernel`: deterministic Markov kernel `x ↦ Measure.dirac (reducedLatticeMeasure x)`.

**Main results**

- `PaperLib.ProbabilityTheory.clusteredBernoulliPoissonLaw_eq_bernoulliMeasure_prod`, `PaperLib.ProbabilityTheory.ae_clusteredBernoulliPoissonProcess`, `PaperLib.ProbabilityTheory.bind_clusteredBernoulliPoissonProcess`, `PaperLib.ProbabilityTheory.isReducedPalmKernel_clusteredBernoulliPoissonProcess`, `PaperLib.ProbabilityTheory.toReal_voidProb_clusteredBernoulliPoissonProcess`, `PaperLib.ProbabilityTheory.emptySpaceJ_clusteredBernoulliPoissonProcess`, `PaperLib.ProbabilityTheory.emptySpaceJ_clusteredBernoulliPoissonProcess_lt_one`: intensity, reduced Palm kernel, void probability, and strict clustering ($J_x(r) < 1$) for the Bernoulli-modulated Poisson process on $\mathbb{R}$.
- `PaperLib.ProbabilityTheory.shiftedLatticeLaw_eq_uniformMeasure`, `PaperLib.ProbabilityTheory.isReducedPalmKernel_shiftedLatticeProcess`, `PaperLib.ProbabilityTheory.bind_shiftedLatticeProcess`, `PaperLib.ProbabilityTheory.voidProb_shiftedLatticeReducedPalmKernel`, `PaperLib.ProbabilityTheory.voidProb_shiftedLatticeProcess`, `PaperLib.ProbabilityTheory.emptySpaceJ_shiftedLatticeProcess`, `PaperLib.ProbabilityTheory.one_lt_emptySpaceJ_shiftedLatticeProcess`: reduced Palm kernel, unit Lebesgue intensity, void probabilities, and strict hard-core repulsion ($J_x(r) > 1$) for the randomly shifted unit lattice on $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Strict inequalities J &lt; 1 for clustered point processes and J > 1 for shifted hard-core lattice processes. (33 declarations; van Lieshout & Baddeley 1996; Daley & Vere-Jones 2007)

**Sources**: [Illian, Penttinen, Stoyan & Stoyan 2007](https://doi.org/10.1002/9780470725160), *Statistical Analysis and Modelling of Spatial Point Patterns*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [van Lieshout & Baddeley 1996](https://doi.org/10.1111/j.1467-9574.1996.tb01501.x), *A nonparametric measure of spatial interaction in point patterns*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*


### Point-Distance Distributions on Planar Euclidean Disks

`PaperLib.Probability.StochasticGeometry.DiskPointDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/DiskPointDistance.lean) · 44 public theorems · 8 definitions · 1,381 lines

Flags: 5 formalization caveats

This module establishes exact probability laws, densities, and expectation formulas for Euclidean point distances under uniform sampling on an open disk `Metric.ball c R` in `EuclideanSpace ℝ (Fin 2)`:

1. **Uniform disk measure (`\label{def:disk_pd_uniform_measure}`, `\label{prop:disk_pd_uniform_measure_basic}`)**: conditioned planar Lebesgue measure `uniformDiskMeasure c R`, its bridge to `TauCeti.Probability.uniformBallMeasure`, probability normalization, and pushforward invariance under translations, nonzero dilations, and linear isometries.
2. **Radial law and normalized squared-radius law (`\label{def:disk_pd_radial_density}`, `\label{thm:disk_pd_radial_law}`)**: uniform `(0, 1)` law of `x ↦ ‖x - c‖ ^ 2 / R ^ 2` and radial expectation formula against `diskRadialDensity R r = 2 * r / R ^ 2` on `(0, R)`.
3. **Radial order-statistic law (`\label{def:disk_pd_order_stat_density}`, `\label{thm:disk_pd_order_stat_law}`)**: `betaMeasure (k + 1) (K - k)` law for the `k`-th order statistic of normalized squared radii and radial expectation formula against `diskOrderStatDensity K k R r`.
4. **Exterior-point distance law (`\label{def:disk_pd_exterior_density}`, `\label{prop:disk_pd_exterior_cos_arg}`, `\label{thm:disk_pd_exterior_law}`)**: law-of-cosines argument `diskExteriorCosArg R r₁ r` and polar-coordinate expectation formula for `‖x - p‖` when `R < ‖p - c‖` against `diskExteriorDistDensity R (‖p - c‖ - R) r`.
5. **Pairwise point-distance law (`\label{def:disk_pd_pairwise_density}`, `\label{thm:disk_pd_pairwise_law}`)**: Hammersley–Crofton chord-length density `diskPairwiseDistDensity R r` for the distance `‖q.1 - q.2‖` between two independent uniform points in `Metric.ball c R`.

**Main declarations**

- `ProbabilityTheory.uniformDiskMeasure`, `ProbabilityTheory.isProbabilityMeasure_uniformDiskMeasure`
- `ProbabilityTheory.map_add_left_uniformDiskMeasure`, `ProbabilityTheory.map_sub_right_uniformDiskMeasure`, `ProbabilityTheory.map_smul_uniformDiskMeasure`, `ProbabilityTheory.map_linearIsometryEquiv_uniformDiskMeasure`
- `ProbabilityTheory.diskRadialDensity`, `ProbabilityTheory.map_norm_sub_sq_div_sq_uniformDiskMeasure`, `ProbabilityTheory.hasLaw_norm_sub_sq_div_sq_uniformDiskMeasure`, `ProbabilityTheory.integral_radial_uniformDiskMeasure`, `ProbabilityTheory.integral_diskRadialDensity_eq_one`
- `ProbabilityTheory.diskOrderStatDensity`, `ProbabilityTheory.map_orderStatistic_norm_sub_sq_div_sq_uniformDiskMeasure`, `ProbabilityTheory.integral_orderStatistic_radial_uniformDiskMeasure`, `ProbabilityTheory.integral_diskOrderStatDensity_eq_one`
- `ProbabilityTheory.diskExteriorCosArg`, `ProbabilityTheory.diskExteriorDistDensity`, `ProbabilityTheory.diskExteriorCosArg_eq_law_of_cosines`, `ProbabilityTheory.diskExteriorCosArg_mem_Ioo`, `ProbabilityTheory.diskExteriorCosArg_gt_one_of_lt`, `ProbabilityTheory.integral_dist_exterior_uniformDiskMeasure`, `ProbabilityTheory.integral_diskExteriorDistDensity_eq_one`
- `ProbabilityTheory.diskPairwiseDistDensity`, `ProbabilityTheory.integral_dist_pairwise_uniformDiskMeasure`, `ProbabilityTheory.integral_diskPairwiseDistDensity_eq_one`

**Literature-linked results**

- *theorem, close match* — Exact closed-form probability laws and expectations for point-to-point distances within planar Euclidean disks. (44 declarations; Penrose 2003)

**Sources**: [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*


### Minimum Euclidean Spanning Tree Length and Steele--Snyder Worst-Case Bound

`PaperLib.Probability.StochasticGeometry.EuclideanSpanningTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/EuclideanSpanningTree.lean) · 16 public theorems · 9 definitions · 1,115 lines

Flags: 1 formalization caveat

This module defines the total edge length `ProbabilityTheory.treeEdgeLength` of a simple graph on `Fin n` embedded in a pseudometric space `(X, dist)` and the minimum spanning tree length `ProbabilityTheory.euclideanMSTLength`, proves the classical factor-$2$ deterministic sandwich inequalities relating minimum spanning trees and shortest closed tours, establishes the Steele--Snyder worst-case upper bound $4\sqrt{d}\,n^{1 - 1/d}$ on the $d$-dimensional unit hypercube $[0, 1]^d$, and provides a linear-size edge-set lower bound for thresholded edge counts.

**Main declarations**

- **Spanning tree edge length and minimum spanning tree length** (`namespace ProbabilityTheory`):
- `ProbabilityTheory.treeEdgeLength`, `ProbabilityTheory.treeEdgeLength_def`, `ProbabilityTheory.treeEdgeLength_nonneg`, `ProbabilityTheory.treeEdgeLength_zero`, `ProbabilityTheory.treeEdgeLength_one`.
- `ProbabilityTheory.euclideanMSTLength`, `ProbabilityTheory.euclideanMSTLength_def`, `ProbabilityTheory.euclideanMSTLength_nonneg`, `ProbabilityTheory.euclideanMSTLength_zero`, `ProbabilityTheory.euclideanMSTLength_one`, `ProbabilityTheory.euclideanMSTLength_two`, `ProbabilityTheory.euclideanMSTLength_le_treeEdgeLength`, `ProbabilityTheory.exists_isTree_euclideanMSTLength_eq`.
- **Deterministic MST vs. TSP comparison bounds** (`namespace ProbabilityTheory`):
- `ProbabilityTheory.euclideanMSTLength_le_euclideanTourLength`: deleting one closing edge from an optimal cyclic tour produces a spanning path tree of total length at most `ProbabilityTheory.euclideanTourLength`.
- `ProbabilityTheory.euclideanTourLength_le_two_mul_euclideanMSTLength`: doubling a minimum spanning tree produces an Eulerian closed walk of length twice the tree length, which shortcuts by the triangle inequality to a tour of length at most `2 * euclideanMSTLength x`.
- **Steele--Snyder worst-case hypercube upper bound** (`namespace ProbabilityTheory`):
- `ProbabilityTheory.euclideanMSTLength_le_of_mem_unitCube`: for $d \ge 2$ and $n \ge 1$, any $n$ points in $[0, 1]^d$ admit a spanning tree of total Euclidean length at most $4\sqrt{d}\,n^{1 - 1/d}$.
- **Thresholded edge-set lower bound and planar witness** (`namespace ProbabilityTheory`):
- `ProbabilityTheory.sum_pairDist_ge_of_card_le`: lower bound $((|E| - k)\,\delta)$ when at most $k$ edges in an ordered edge set $E$ have length at most $\delta \ge 0$.
- `ProbabilityTheory.euclideanMSTLength_unitSquareCorners`: exact evaluation `euclideanMSTLength unitSquareCorners = 3` on the four corners of $[0, 1]^2$.

**Literature-linked results**

- *theorem, close match* — Steele-Snyder worst-case upper bound 4 * sqrt(d) * n^(1 - 1/d) on [0,1]^d and MST-vs-TSP length comparisons. (16 declarations; Steele 1988; Aldous & Steele 1992; Penrose 1996)

**Sources**: [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Yukich 1998](https://doi.org/10.1007/bfb0093472), *Probability Theory of Classical Euclidean Optimization Problems*; [Steele 1988](https://doi.org/10.1214/aop/1176991596), *Growth Rates of Euclidean Minimal Spanning Trees with Power Weighted Edges*; [Aldous & Steele 1992](https://doi.org/10.1007/bf01194923), *Asymptotics for Euclidean minimal spanning trees on random points*; [Penrose 1996](https://doi.org/10.1214/aoap/1034968142), *Continuum percolation and Euclidean minimal spanning trees in high dimensions*


### Unit Hypercube Measure and Shortest Closed Euclidean Tour Length

`PaperLib.Probability.StochasticGeometry.EuclideanTour.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/EuclideanTour/Basic.lean) · 41 public theorems · 7 definitions · 889 lines

This module introduces the $d$-dimensional unit hypercube $[0, 1]^d \subset \mathrm{EuclideanSpace}\,\mathbb{R}\,(\mathrm{Fin}\,d)$ with its uniform probability measure `EuclideanSpace.unitCubeMeasure`, together with the shortest closed tour length `ProbabilityTheory.euclideanTourLength` through $n$ points in a pseudometric space.

**Main declarations**

- **Unit hypercube and uniform probability measure** (`namespace EuclideanSpace`):
- `EuclideanSpace.unitCube`, `EuclideanSpace.unitCube_def`, `EuclideanSpace.mem_unitCube_iff`, `EuclideanSpace.isClosed_unitCube`, `EuclideanSpace.isCompact_unitCube`, `EuclideanSpace.measurableSet_unitCube`, `EuclideanSpace.dist_le_sqrt_of_mem_unitCube`.
- `EuclideanSpace.volume_unitCube`, `EuclideanSpace.unitCubeMeasure`, `EuclideanSpace.unitCubeMeasure_def`, `EuclideanSpace.instIsProbabilityMeasureUnitCubeMeasure`, `EuclideanSpace.unitCubeMeasure_unitCube`, `EuclideanSpace.ae_mem_unitCube`, `EuclideanSpace.ae_mem_unitCube_pi`, `EuclideanSpace.unitCubeMeasure_singleton`.
- `EuclideanSpace.unitCubeMeasure_ball_ge`, `EuclideanSpace.unitCubeMeasure_real_ball_ge`: inward-box volume lower bound for Euclidean balls centered in $[0, 1]^d$.
- `EuclideanSpace.exists_ne_dist_le_of_mem_unitCube`: deterministic pigeonhole closest-pair bound on $[0, 1]^d$.
- **Shortest closed Euclidean tour length** (`namespace ProbabilityTheory`):
- `ProbabilityTheory.cycleTourLength`, `ProbabilityTheory.euclideanTourLength`, `ProbabilityTheory.euclideanTourLength_le_cycleTourLength`, `ProbabilityTheory.exists_perm_euclideanTourLength_eq`, `ProbabilityTheory.euclideanTourLength_nonneg`, `ProbabilityTheory.euclideanTourLength_comp_perm`.
- Small-configuration identities: `ProbabilityTheory.euclideanTourLength_zero`, `ProbabilityTheory.euclideanTourLength_one`, `ProbabilityTheory.euclideanTourLength_two`, `ProbabilityTheory.euclideanTourLength_three`.
- Steele's triangle-inequality bounds: `ProbabilityTheory.euclideanTourLength_comp_succAbove_le` (deletion monotonicity), `ProbabilityTheory.euclideanTourLength_le_comp_succAbove_add_two_mul_dist` (insertion bound), `ProbabilityTheory.euclideanTourLength_le_comp_succAbove_add_two_mul_inf'` (nearest-neighbor insertion bound), `ProbabilityTheory.euclideanTourLength_sub_comp_succAbove_le_two_mul_inf'`, `ProbabilityTheory.abs_euclideanTourLength_sub_le_two_mul_dist` (single-point replacement), `ProbabilityTheory.lipschitzWith_euclideanTourLength`, `ProbabilityTheory.continuous_euclideanTourLength`, `ProbabilityTheory.measurable_euclideanTourLength`, `ProbabilityTheory.euclideanTourLength_le_of_mem_unitCube`.
- `[Nontrivial]` witness: `ProbabilityTheory.unitSquareCorners` and `ProbabilityTheory.euclideanTourLength_unitSquareCorners`.

**Literature-linked results**

- *theorem, close match* — Basic nonnegativity, permutation/scaling invariance, and elementary hypercube bounds for shortest Euclidean tours. (41 declarations; Beardwood, Halton & Hammersley 1959; Steele 1988)

**Sources**: [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Yukich 1998](https://doi.org/10.1007/bfb0093472), *Probability Theory of Classical Euclidean Optimization Problems*; [Beardwood, Halton & Hammersley 1959](https://doi.org/10.1017/s0305004100034095), *The shortest path through many points*; [Steele 1988](https://doi.org/10.1214/aop/1176991596), *Growth Rates of Euclidean Minimal Spanning Trees with Power Weighted Edges*


### Uniform Rectangle Measures, Unique-Nearest-Point Niceness, and Partition Mixtures

`PaperLib.Probability.StochasticGeometry.EuclideanTour.RectangleNice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/EuclideanTour/RectangleNice.lean) · 24 public theorems · 5 definitions · 1,319 lines

This module develops uniform Borel probability measures on non-degenerate planar axis-aligned rectangles $R = [x_{\min}, x_{\max}] \times [y_{\min}, y_{\max}] \subset \mathbb{R}^2$, the unique-nearest-point niceness probability bound (`≤ 6 / n`) for $n$ i.i.d. uniform points in $R$, and finite-partition mixture decompositions of `EuclideanSpace.unitCubeMeasure 2`:

- **Uniform rectangle probability measure** (`EuclideanGeometry.PlanarBox.uniformMeasure`): normalization `(ENNReal.ofReal R.area)⁻¹ • volume.restrict R`, coordinate independence (`EuclideanGeometry.PlanarBox.indepFun_coords_uniformMeasure`), uniform one-dimensional marginals (`EuclideanGeometry.PlanarBox.hasLaw_coord0_uniformMeasure`, `EuclideanGeometry.PlanarBox.hasLaw_coord1_uniformMeasure`), identification with `EuclideanSpace.unitCubeMeasure 2` on the unit square, and almost-sure general-position and off-grid properties under the $n$-fold product measure.
- **Unique-nearest-point niceness probability**: for $n \ge 2$ independent uniform points in $R$, the probability that `R.IsNice x` fails is at most $6 / n$ (`EuclideanGeometry.PlanarBox.measureReal_not_isNice_le`), so `R.IsNice x` holds with probability at least $1 - 6 / n$ (`EuclideanGeometry.PlanarBox.one_sub_six_div_le_measureReal_isNice`), yielding general-position nice point configurations in $R$ for every $n \ge 7$ (`EuclideanGeometry.PlanarBox.exists_isNice_of_uniformMeasure`).
- **Finite-partition mixture decomposition**: for any finite cover of $[0, 1]^2$ by axis-aligned rectangles whose pairwise intersections have Lebesgue measure zero, `EuclideanSpace.unitCubeMeasure 2` and its $n$-fold product decompose as area-weighted convex combinations of rectangle product measures (`ProbabilityTheory.unitCubeMeasure_eq_sum_rect_uniformMeasure`, `ProbabilityTheory.pi_unitCubeMeasure_eq_sum_rect_uniformMeasure`, `ProbabilityTheory.integral_pi_unitCubeMeasure_eq_sum`), with binomial lower-tail Chernoff concentration on cell counts (`ProbabilityTheory.sum_rect_weight_filter_card_le_chernoff`).

**Main declarations**

- `EuclideanGeometry.PlanarBox.uniformMeasure`, `EuclideanGeometry.PlanarBox.uniformMeasure_def`, `EuclideanGeometry.instIsProbabilityMeasurePlanarBoxUniformMeasure`, `EuclideanGeometry.PlanarBox.volume_rect`, `EuclideanGeometry.PlanarBox.uniformMeasure_rect`, `EuclideanGeometry.PlanarBox.uniformMeasure_unitSquareBox`.
- `EuclideanGeometry.PlanarBox.ae_mem_openBox`, `EuclideanGeometry.PlanarBox.ae_mem_rect`, `EuclideanGeometry.PlanarBox.ae_mem_rect_pi`, `EuclideanGeometry.PlanarBox.hasLaw_coord0_uniformMeasure`, `EuclideanGeometry.PlanarBox.hasLaw_coord1_uniformMeasure`, `EuclideanGeometry.PlanarBox.indepFun_coords_uniformMeasure`.
- `EuclideanGeometry.PlanarBox.ae_coord_ne_pi`, `EuclideanGeometry.PlanarBox.ae_injective_pi`, `EuclideanGeometry.PlanarBox.ae_not_collinear_pi`, `EuclideanGeometry.PlanarBox.ae_coord_not_mem_finset_pi`.
- `EuclideanGeometry.PlanarBox.measureReal_not_isNice_le`, `EuclideanGeometry.PlanarBox.one_sub_six_div_le_measureReal_isNice`, `EuclideanGeometry.PlanarBox.exists_isNice_of_uniformMeasure`.
- `ProbabilityTheory.sum_rect_area_eq_one`, `ProbabilityTheory.unitCubeMeasure_eq_sum_rect_uniformMeasure`, `ProbabilityTheory.pi_unitCubeMeasure_eq_sum_rect_uniformMeasure`, `ProbabilityTheory.integrable_pi_rect_uniformMeasure`, `ProbabilityTheory.integral_pi_unitCubeMeasure_eq_sum`, `ProbabilityTheory.sum_rect_weight_filter_card_le_chernoff`, `ProbabilityTheory.exists_two_rect_partition_unitCube`.

**Literature-linked results**

- *theorem, close match* — Unique-nearest-point niceness properties and mixture decompositions on planar rectangles. (24 declarations; Beardwood, Halton & Hammersley 1959; Rhee 1993)

**Sources**: [Yukich 1998](https://doi.org/10.1007/bfb0093472), *Probability Theory of Classical Euclidean Optimization Problems*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Beardwood, Halton & Hammersley 1959](https://doi.org/10.1017/s0305004100034095), *The shortest path through many points*; [Rhee 1993](https://doi.org/10.1214/aoap/1177005364), *A Matching Problem and Subadditive Euclidean Functionals*


### Strip-Serpentine Planar TSP Upper Bound, Chernoff Hitting Tails, and General Position

`PaperLib.Probability.StochasticGeometry.EuclideanTour.Serpentine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/EuclideanTour/Serpentine.lean) · 11 public theorems · 3 definitions · 891 lines

This module develops deterministic and probabilistic planar stochastic-geometry tools on the unit square $[0, 1]^2 \subset \mathrm{EuclideanSpace}\,\mathbb{R}\,(\mathrm{Fin}\,2)$ for shortest closed Euclidean traveling salesperson tours:

- **Deterministic strip-serpentine $O(\sqrt{n})$ tour upper bound**: partitioning $[0, 1]^2$ into $m = \lfloor\sqrt{n - 1}\rfloor + 1$ vertical strips of width $1 / m$ and visiting points in boustrophedon (alternating vertical) order yields `euclideanTourLength x ≤ 4 * √n + 5` for all `n : ℕ` and `euclideanTourLength x ≤ 9 * √n` for all `n ≥ 1`.
- **Binomial region-hitting lower-tail Chernoff bounds**: multiplicative lower-tail concentration for the number of independent uniform points in $[0, 1]^2$ landing in a measurable region `A`.
- **Independent uniform spacing expectation**: exact identity `∫ ω, |X ω - Y ω| ∂P = (b - a) / 3` for independent random variables with common law `TauCeti.Probability.uniformMeasure a b`.
- **Almost-sure general position and off-grid properties**: under the $n$-fold product of `EuclideanSpace.unitCubeMeasure 2`, configurations almost surely have distinct coordinates, injective point assignments, nonzero planar cross products and non-collinear triples, and coordinates avoiding any prescribed finite set `S : Finset ℝ`.

**Main declarations**

- `ProbabilityTheory.euclideanTourLength_le_four_mul_sqrt_add_five`: deterministic strip-serpentine upper bound `euclideanTourLength x ≤ 4 * Real.sqrt n + 5` on `EuclideanSpace.unitCube 2`.
- `ProbabilityTheory.euclideanTourLength_le_nine_mul_sqrt`: linear-in-`√n` upper bound `euclideanTourLength x ≤ 9 * Real.sqrt n` for `1 ≤ n`.
- `ProbabilityTheory.measureReal_card_filter_mem_le_exp_chernoff`, `ProbabilityTheory.measureReal_card_filter_mem_le_exp_chernoff_nat`: lower-tail multiplicative Chernoff bounds for the number of i.i.d. uniform points hitting a measurable region `A`.
- `ProbabilityTheory.integral_abs_sub_of_indepFun_uniformMeasure`: exact expected absolute difference `(b - a) / 3` of two independent `uniformMeasure a b` variables.
- `ProbabilityTheory.ae_coord_ne_unitCubeMeasure_pi`, `ProbabilityTheory.ae_injective_unitCubeMeasure_pi`, `ProbabilityTheory.ae_planarCross_ne_zero_unitCubeMeasure_pi`, `ProbabilityTheory.ae_not_collinear_unitCubeMeasure_pi`, `ProbabilityTheory.ae_coord_not_mem_finset_unitCubeMeasure_pi`: almost-sure general-position and off-grid properties on `[0, 1]^2`.
- `ProbabilityTheory.exists_nontrivial_generalPosition_unitSquare`: non-vacuity witness for planar configurations in general position inside `[0, 1]^2`.

**Literature-linked results**

- *theorem, close match* — Deterministic strip-serpentine planar TSP upper bound, Chernoff strip-hitting tails, and almost-sure general position. (11 declarations; Beardwood, Halton & Hammersley 1959; Rhee 1993)

**Sources**: [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Yukich 1998](https://doi.org/10.1007/bfb0093472), *Probability Theory of Classical Euclidean Optimization Problems*; [Beardwood, Halton & Hammersley 1959](https://doi.org/10.1017/s0305004100034095), *The shortest path through many points*; [Rhee 1993](https://doi.org/10.1214/aoap/1177005364), *A Matching Problem and Subadditive Euclidean Functionals*


### Doob Vertex-Exposure Martingale and Steele's Euclidean TSP Concentration

`PaperLib.Probability.StochasticGeometry.EuclideanTour.SteeleConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/EuclideanTour/SteeleConcentration.lean) · 44 public theorems · 8 definitions · 1,354 lines

Flags: 1 formalization caveat

Coordinate-exposure Doob martingales on finite product spaces and Steele's (1981) / Rhee–Talagrand's (1987) $L^\infty$ increment, variance, and Azuma–Hoeffding concentration bounds for `ProbabilityTheory.euclideanTourLength` on `[0, 1]^d`.

**Main declarations**

- **Coordinate-exposure filtration & Doob martingale**: `ProbabilityTheory.coordExposureFiltration`, `ProbabilityTheory.doobExposureMartingale`, `ProbabilityTheory.doobExposureDiff`, `ProbabilityTheory.martingale_doobExposureMartingale`, `ProbabilityTheory.isMartingaleDifference_doobExposureDiff`, `ProbabilityTheory.martingaleSum_doobExposureDiff_ae_eq`, `ProbabilityTheory.prefixAverage`, `ProbabilityTheory.doobExposureMartingale_ae_eq_prefixAverage`, `ProbabilityTheory.doobExposureDiff_ae_eq_zero_of_indep_coord`, `ProbabilityTheory.ae_abs_doobExposureDiff_le_of_update_bound`, `ProbabilityTheory.ae_abs_doobExposureDiff_le_of_nonneg_upper`.
- **Azuma–Hoeffding bridge**: `ProbabilityTheory.measureReal_martingaleSum_ge_le_of_ae_abs_le`, `ProbabilityTheory.measureReal_abs_martingaleSum_ge_le_of_ae_abs_le`.
- **Steele's Euclidean TSP bounds**: `ProbabilityTheory.integral_inf_dist_unitCubeMeasure_le`, `ProbabilityTheory.steeleIncrementConst`, `ProbabilityTheory.steeleAzumaConst`, `ProbabilityTheory.memLp_euclideanTourLength_pi`, `ProbabilityTheory.integrable_euclideanTourLength_pi`, `ProbabilityTheory.ae_abs_doobExposureDiff_euclideanTourLength_le`, `ProbabilityTheory.sum_inv_sub_le_three_mul_log`, `ProbabilityTheory.sum_rpow_neg_two_div_le`, `ProbabilityTheory.variance_euclideanTourLength_le_sum_rpow`, `ProbabilityTheory.evariance_euclideanTourLength_lt_top`, `ProbabilityTheory.variance_euclideanTourLength_le_sum_rpow_of_iid`, `ProbabilityTheory.measureReal_euclideanTourLength_sub_integral_ge_le_pi`, `ProbabilityTheory.measureReal_abs_euclideanTourLength_sub_integral_ge_le_pi`, `ProbabilityTheory.measureReal_euclideanTourLength_sub_integral_le_neg_le_pi`, `ProbabilityTheory.measureReal_euclideanTourLength_sub_integral_ge_le`, `ProbabilityTheory.measureReal_euclideanTourLength_sub_integral_le_neg_le`, `ProbabilityTheory.measureReal_abs_euclideanTourLength_sub_integral_ge_le`, `ProbabilityTheory.measureReal_euclideanTourLength_sub_integral_ge_le_two`, `ProbabilityTheory.measureReal_abs_euclideanTourLength_sub_integral_ge_le_two`, `ProbabilityTheory.measureReal_euclideanTourLength_sub_integral_ge_le_of_two_lt`, `ProbabilityTheory.measureReal_abs_euclideanTourLength_sub_integral_ge_le_of_two_lt`, `ProbabilityTheory.exists_nontrivial_steeleConcentration_finTwo`.

**Literature-linked results**

- *theorem, close match* — Steele's sub-Gaussian exponential concentration inequality for shortest Euclidean tour lengths in [0,1]^d. (44 declarations; Beardwood, Halton & Hammersley 1959; Rhee 1993)

**Sources**: [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Yukich 1998](https://doi.org/10.1007/bfb0093472), *Probability Theory of Classical Euclidean Optimization Problems*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Beardwood, Halton & Hammersley 1959](https://doi.org/10.1017/s0305004100034095), *The shortest path through many points*; [Rhee 1993](https://doi.org/10.1214/aoap/1177005364), *A Matching Problem and Subadditive Euclidean Functionals*


### Positive Exponential Functional and Generating Functionals of Poisson Point Processes

`PaperLib.Probability.StochasticGeometry.GeneratingFunctional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/GeneratingFunctional.lean) · 40 public theorems · 1 definitions · 1,012 lines

This module develops the multiplicative configuration product functional `PointConfig.tprodPts`, the positive exponential functional of a Poisson random measure, and the probability, upper, and reciprocal generating functionals of Poisson point configurations under standard Lean axioms:

1. **Configuration product functional (`ProbabilityTheory.PointConfig.tprodPts`)**: infinite product `∏' x : ω.pts, u x.1` over a locally finite point configuration `ω : PointConfig S`, exact bridges to `ω.toMeasure` via `ENNReal.expNeg` (for `u ≤ 1`) and `EReal.exp` (for `1 ≤ u`), multiplicative inversion duality `(ω.tprodPts u)⁻¹ = ω.tprodPts (fun x ↦ (u x)⁻¹)`, point insertion, multiplication, power, monotonicity, and Borel measurability on metric spaces.
2. **Positive exponential functional of a Poisson random measure**: for any Poisson random measure `TauCeti.Probability.IsPoissonRandomMeasure P N Λ` and measurable `f : X → ℝ≥0∞`, `∫⁻ ω, EReal.exp (∫⁻ x, f x ∂N ω) ∂P = EReal.exp (∫⁻ x, (EReal.exp (f x) - 1) ∂Λ)`, valid unconditionally in `ℝ≥0∞` without intensity finiteness or atomlessness restrictions.
3. **Probability, upper, and reciprocal generating functionals on `PointConfig S`**: for `poissonConfigMeasure z ν` on a proper Borel metric space with locally finite atomless reference measure `ν`, exact formulas in `ℝ≥0∞` for `u ≤ 1`, `1 ≤ g`, `(ω.tprodPts u)⁻¹`, and `(ω.tprodPts u)⁻¹ ^ p`, divergence criteria, real-valued Bochner specializations, and explicit one-dimensional evaluations and divergence witnesses on `(ℝ, volume)`.

**Main declarations**

- `ProbabilityTheory.PointConfig.tprodPts`, `ProbabilityTheory.PointConfig.tprodPts_def`, `ProbabilityTheory.PointConfig.tprodPts_apply`, `ProbabilityTheory.PointConfig.tprodPts_empty`, `ProbabilityTheory.PointConfig.tprodPts_singleton`, `ProbabilityTheory.PointConfig.tprodPts_one`.
- `ProbabilityTheory.PointConfig.tprodPts_expNeg`, `ProbabilityTheory.PointConfig.tprodPts_expNeg_eq_lintegral`, `ProbabilityTheory.PointConfig.tprodPts_exp`, `ProbabilityTheory.PointConfig.tprodPts_exp_eq_lintegral`, `ProbabilityTheory.PointConfig.tprodPts_eq_expNeg_lintegral_of_le_one`, `ProbabilityTheory.PointConfig.tprodPts_eq_exp_lintegral_of_one_le`, `ProbabilityTheory.PointConfig.tprodPts_inv_of_le_one`, `ProbabilityTheory.PointConfig.tprodPts_inv_of_one_le`.
- `ProbabilityTheory.PointConfig.tprodPts_insertPt_of_le_one`, `ProbabilityTheory.PointConfig.tprodPts_insertPt_of_one_le`, `ProbabilityTheory.PointConfig.tprodPts_insertPt_of_finite`, `ProbabilityTheory.PointConfig.tprodPts_mul_of_le_one`, `ProbabilityTheory.PointConfig.tprodPts_mul_of_one_le`, `ProbabilityTheory.PointConfig.tprodPts_pow_of_le_one`, `ProbabilityTheory.PointConfig.tprodPts_pow_of_one_le`, `ProbabilityTheory.PointConfig.tprodPts_mono_of_le_one`, `ProbabilityTheory.PointConfig.tprodPts_mono_of_one_le`.
- `ProbabilityTheory.measurable_tprodPts_of_le_one`, `ProbabilityTheory.measurable_tprodPts_of_one_le`.
- `ProbabilityTheory.lintegral_exp_lintegral_of_isPoissonRandomMeasure`.
- `ProbabilityTheory.lintegral_tprodPts_poissonConfigMeasure_of_le_one`, `ProbabilityTheory.lintegral_tprodPts_poissonConfigMeasure_of_one_le`, `ProbabilityTheory.lintegral_inv_tprodPts_poissonConfigMeasure_of_le_one`, `ProbabilityTheory.lintegral_inv_tprodPts_pow_poissonConfigMeasure_of_le_one`, `ProbabilityTheory.lintegral_inv_tprodPts_poissonConfigMeasure_eq_top_iff_of_le_one`, `ProbabilityTheory.lintegral_inv_tprodPts_poissonConfigMeasure_eq_top_of_le_one`.
- `ProbabilityTheory.ae_tprodPts_ofReal_ne_zero_poissonConfigMeasure`, `ProbabilityTheory.integrable_tprodPts_poissonConfigMeasure`, `ProbabilityTheory.integral_tprodPts_poissonConfigMeasure`, `ProbabilityTheory.integrable_inv_tprodPts_poissonConfigMeasure`, `ProbabilityTheory.integral_inv_tprodPts_poissonConfigMeasure`.
- `ProbabilityTheory.lintegral_tprodPts_Icc_half_poissonConfigMeasure_real`, `ProbabilityTheory.integral_inv_tprodPts_Icc_half_poissonConfigMeasure_real`, `ProbabilityTheory.lintegral_inv_tprodPts_Ioc_id_poissonConfigMeasure_real_eq_top`.

**Literature-linked results**

- *theorem, close match* — Closed-form exponential generating-functional identities for Poisson point processes. (40 declarations; Chiu, Stoyan, Kendall & Mecke 2013; Haenggi 2012)

**Sources**: [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Haenggi 2012](https://doi.org/10.1017/cbo9781139043816), *Stochastic Geometry for Wireless Networks*


### Planar Corridor Geometry and Greedy Box-Stepping Combinatorics

`PaperLib.Probability.StochasticGeometry.GraphDistanceStretch.Corridor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/GraphDistanceStretch/Corridor.lean) · 16 public theorems · 6 definitions · 881 lines

Oriented planar rectangles with exact Lebesgue volume, segment-interior corridor clearance inside centered squares $[-L/2, L/2]^2$, almost-sure injectivity of finite uniform square samples, and combinatorial greedy box-stepping shortfall bounds with prefix-sum tuple counting.

**Main declarations**

- `ProbabilityTheory.orientedRect`, `ProbabilityTheory.orientedRect_def`, `ProbabilityTheory.mem_orientedRect_iff`, `ProbabilityTheory.measurableSet_orientedRect`, `ProbabilityTheory.orientedRect_disjoint_of_disjoint_Ico`, `ProbabilityTheory.volume_orientedRect`, `ProbabilityTheory.squareCorridorSign`, `ProbabilityTheory.squareCorridorSign_def`, `ProbabilityTheory.squareCorridorSign_eq_one_or_neg_one`, `ProbabilityTheory.orientedRect_subset_square_of_squareCorridorSign`, `ProbabilityTheory.exists_sign_orientedRect_subset_square`, `ProbabilityTheory.measurable_mem_orientedRect`, `ProbabilityTheory.measurable_squareCorridorSign`.
- `ProbabilityTheory.greedyStepStart`, `ProbabilityTheory.greedyStepStart_def`, `ProbabilityTheory.card_tuples_sum_eq_le`, `ProbabilityTheory.card_disjoint_empty_boxes`, `ProbabilityTheory.exists_greedy_chain_of_no_gap_no_sum`.
- `ProbabilityTheory.ae_injective_uniformSquareMeasure`.

**Literature-linked results**

- *theorem, close match* — Exact Lebesgue volume, segment-intersection, and greedy corridor-stepping geometric bounds. (16 declarations; Díaz, Mitsche, Perarnau & Pérez-Giménez 2016)

**Sources**: [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*; [Meester & Roy 1996](https://doi.org/10.1017/cbo9780511895357), *Continuum Percolation*; [Díaz, Mitsche, Perarnau & Pérez-Giménez 2016](https://doi.org/10.1017/apr.2016.31), *On the relation between graph distance and Euclidean distance in random geometric graphs*


### DMPP Graph-Distance Stretch in Planar Random Geometric Graphs

`PaperLib.Probability.StochasticGeometry.GraphDistanceStretch.Stretch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/GraphDistanceStretch/Stretch.lean) · 9 public theorems · 18 definitions · 1,473 lines

Flags: 1 formalization caveat

The Díaz–Mitsche–Perarnau–Pérez-Giménez (DMPP) upper bound on graph-distance versus Euclidean-distance stretch for planar random geometric graphs on $[-\sqrt{n}/2, \sqrt{n}/2]^2$ at connection radius $r(n) \gg \sqrt{\log n}$, together with finite-sample tail bounds and explicit complete-graph witnesses.

**Main declarations**

- `ProbabilityTheory.dmppGamma`, `ProbabilityTheory.dmppGamma_def`, `ProbabilityTheory.le_dmppGamma_left`, `ProbabilityTheory.le_dmppGamma_mid`, `ProbabilityTheory.le_dmppGamma_right`, `ProbabilityTheory.dmppGamma_pos`.
- `ProbabilityTheory.measureReal_dmpp_stretch_eq_one_of_le_radius`, `ProbabilityTheory.measureReal_dmpp_stretch_fin_two`, `ProbabilityTheory.one_sub_le_measureReal_dmpp_graph_dist_stretch`, `ProbabilityTheory.tendsto_measureReal_dmpp_graph_dist_stretch`.

**Literature-linked results**

- *theorem, close match* — Finite-sample and asymptotic DMPP upper bound on graph-distance versus Euclidean-distance stretch in planar RGGs. (9 declarations; Díaz, Mitsche, Perarnau & Pérez-Giménez 2016)

**Sources**: [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*; [Meester & Roy 1996](https://doi.org/10.1017/cbo9780511895357), *Continuum Percolation*; [Díaz, Mitsche, Perarnau & Pérez-Giménez 2016](https://doi.org/10.1017/apr.2016.31), *On the relation between graph distance and Euclidean distance in random geometric graphs*


### Inhomogeneous Independent-Edge Random Graphs on `SimpleGraph V`

`PaperLib.Probability.StochasticGeometry.InhomogeneousRandomGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/InhomogeneousRandomGraph.lean) · 13 public theorems · 2 definitions · 284 lines

Inhomogeneous independent-edge random graphs on `SimpleGraph V` over arbitrary vertex types `V`:

1. **Configuration bijection and measurability**: canonical equivalence `SimpleGraph.topBondOpenGraphEquiv` between Boolean edge configurations on the complete graph `⊤` and `SimpleGraph V`, measurability of `SimpleGraph.bondOpenGraph`, and singleton measurability `SimpleGraph.measurableSet_singleton` over countable `V`.
2. **Inhomogeneous random graph law (`SimpleGraph.inhomogRandom`)**: probability-measure instance, reduction to `SimpleGraph.binomialRandom` for constant edge probabilities, boundary Dirac laws at `0` and `1`, exact finite-graph singleton probabilities, marginal edge probabilities `(inhomogRandom V p).real {G | G.Adj u v} = (p s(u, v) : ℝ)`, and deterministic realization of `SimpleGraph.geometricGraph` from distance-threshold indicators.

**Main declarations**

- `SimpleGraph.topBondOpenGraphEquiv`, `SimpleGraph.topBondOpenGraphEquiv_apply`, `SimpleGraph.topBondOpenGraphEquiv_symm_apply`, `SimpleGraph.topBondOpenGraphEquiv_symm_apply_eq_true`.
- `SimpleGraph.measurable_bondOpenGraph`, `SimpleGraph.measurableSet_singleton`.
- `SimpleGraph.inhomogRandom`, `SimpleGraph.inhomogRandom_def`, `SimpleGraph.instIsProbabilityMeasureInhomogRandom`, `SimpleGraph.inhomogRandom_const`, `SimpleGraph.inhomogRandom_zero`, `SimpleGraph.inhomogRandom_one`, `SimpleGraph.inhomogRandom_real_singleton`, `SimpleGraph.inhomogRandom_real_adj`, `SimpleGraph.inhomogRandom_indicator_dist_le`, `SimpleGraph.inhomogRandom_eq_inhomogeneousRandomMeasure`.

**Literature-linked results**

- *theorem, close match* — Cylinder event probabilities and edge-independence identities for inhomogeneous random graphs. (13 declarations; Gilbert 1961; Penrose 1999)

**Sources**: [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Gilbert 1961](https://doi.org/10.1137/0109045), *Random Plane Networks*; [Penrose 1999](https://doi.org/10.1002/(sici)1098-2418(199909)15:2<145::aid-rsa2>3.0.co;2-g), *On k-connectivity for a geometric random graph*


### Laguerre Tessellations, Affine-Power Invariance, and Euclidean Cone Covering Bounds

`PaperLib.Probability.StochasticGeometry.LaguerreTessellation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/LaguerreTessellation/Basic.lean) · 95 public theorems · 14 definitions · 826 lines

Deterministic Laguerre tessellations, half-space convexity, affine-power invariance, empty-ball and cone-covering bounds, Euclidean grid cones (`StdConeIdx`, `stdConeFamily`), and planar witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`laguerreWeightPower`, `laguerreCell`, `laguerreCell_eq_powerCell`, `openLaguerreCell`, `disjoint_openLaguerreCell`, `isClosed_laguerreCell`, `measurableSet_laguerreCell`, `isOpen_openLaguerreCell_of_finite_diff`, `isOpen_openLaguerreCell_of_finite`, `laguerreDiagram`, `laguerreCell_image_sub`, `laguerreCell_image_add`, `laguerreCell_vadd`, `openLaguerreCell_image_sub`, `laguerreDiagram_image_sub`, `laguerreDiagram_image_add`, `laguerreCell_shiftWeight`, `laguerreDiagram_shiftWeight`, `laguerreEmptyBallRegion`, `measurableSet_laguerreEmptyBallRegion`, `closedBall_subset_laguerreCell_of_disjoint`, `ball_subset_laguerreCell_of_disjoint`, `laguerreHalfSpace`, `openLaguerreHalfSpace`, `convex_laguerreHalfSpace`, `isClosed_laguerreHalfSpace`, `convex_openLaguerreHalfSpace`, `isOpen_openLaguerreHalfSpace`, `laguerreWeightPower_le_laguerreWeightPower_iff_mem_laguerreHalfSpace`, `laguerreWeightPower_lt_laguerreWeightPower_iff_mem_openLaguerreHalfSpace`, `laguerreCell_eq_biInter_laguerreHalfSpace`, `openLaguerreCell_eq_biInter_openLaguerreHalfSpace`, `laguerreHalfSpace_eq_powerHalfSpace`, `openLaguerreHalfSpace_eq_openPowerHalfSpace`, `convex_laguerreCell`, `convex_openLaguerreCell`, `laguerreTransform`, `laguerreWeightPower_laguerreTransform`, `laguerreWeightPower_laguerreTransform_le_iff`, `laguerreWeightPower_laguerreTransform_lt_iff` …

**Literature-linked results**

- *theorem, close match* — Affine-power invariance of Laguerre cells, convexity/compactness, and Euclidean cone covering bounds. (95 declarations; Lautensack & Zuyev 2008; Møller 1994)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Lautensack & Zuyev 2008](https://doi.org/10.1239/aap/1222868179), *Random Laguerre tessellations*; [Møller 1994](https://doi.org/10.1007/978-1-4612-2652-9), *Lectures on Random Voronoi Tessellations*


### Independent Marking, Random Displacement, Splitting, and Shot-Noise Processes

`PaperLib.Probability.StochasticGeometry.MarkedThinning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/MarkedThinning.lean) · 41 public theorems · 2 definitions · 654 lines

This module develops kernel marking, Doob's random-displacement translation invariance, multi-colour splitting, location-dependent `p`-thinning, and nonnegative and real-valued shot-noise random fields for Poisson random measures, building on `TauCeti`'s point-process library and `PaperLib.Probability.StochasticGeometry.CampbellMecke`.

**Main declarations**

- `MeasureTheory.Measure.map_fst_compProd`, `MeasureTheory.Measure.map_snd_compProd`, `MeasureTheory.Measure.map_fst_restrict_compProd_eq_withDensity`, `MeasureTheory.Measure.map_add_prod_eq_left`, `MeasureTheory.Measure.map_add_compProd_const_eq_left`: marginal, section-density, and right-invariant convolution identities for composition-product and product measures.
- `TauCeti.Probability.IsPoissonRandomMeasure.map_fst_of_compProd`, `TauCeti.Probability.IsPoissonRandomMeasure.map_snd_of_compProd`, `TauCeti.Probability.IsPoissonRandomMeasure.map_add_of_prod`, `TauCeti.Probability.IsPoissonRandomMeasure.map_add_of_compProd_const`, `TauCeti.Probability.IsPoissonRandomMeasure.identDistrib_map_add_map_fst_of_prod`: ground and mark projections of kernel-marked Poisson random measures and Doob's displacement invariance on measurable additive groups.
- `TauCeti.Probability.IsPoissonRandomMeasure.iIndepFun_map_fst_restrict`, `TauCeti.Probability.IsPoissonRandomMeasure.indepFun_map_fst_restrict`, `TauCeti.Probability.IsPoissonRandomMeasure.acceptance_compProd`, `TauCeti.Probability.IsPoissonRandomMeasure.colouring_of_compProd`: independent multi-colour splitting of kernel-marked Poisson random measures over arbitrary pairwise-disjoint measurable families.
- `TauCeti.Probability.IsPoissonRandomMeasure.thinning_of_prod_restrict_Icc`, `TauCeti.Probability.IsPoissonRandomMeasure.thinning_of_prod_unitInterval`: location-dependent `p`-thinning splitting into independent accepted and rejected Poisson random measures with exact pathwise reconstruction on both `X × ℝ` and `X × Set.Icc (0 : ℝ) 1`.
- `ProbabilityTheory.ennrealShotNoise`, `ProbabilityTheory.shotNoise`: nonnegative (`ℝ≥0∞`-valued) and real-valued shot-noise random fields indexed by an arbitrary parameter type `Y`.
- `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_expNeg_ennrealShotNoise`, `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_ennrealShotNoise`, `TauCeti.Probability.IsPoissonRandomMeasure.ae_integrable_shotNoise_slice`, `TauCeti.Probability.IsPoissonRandomMeasure.integrable_shotNoise`, `TauCeti.Probability.IsPoissonRandomMeasure.integral_shotNoise`, `TauCeti.Probability.IsPoissonRandomMeasure.memLp_two_shotNoise`, `TauCeti.Probability.IsPoissonRandomMeasure.covariance_shotNoise`, `TauCeti.Probability.IsPoissonRandomMeasure.variance_shotNoise`: Laplace transform, Campbell mean, `L²` integrability, covariance, and variance of Poisson shot noise.
- `TauCeti.Probability.exists_poisson_shotNoise_variance_pos_real`, `TauCeti.Probability.exists_not_indepFun_overlapping_thinning_real`, `TauCeti.Probability.not_poisson_shotNoise_variance_dirac_real`: domain-authentic positive and negative witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Doob random displacement, independent kernel marking and thinning preservation, and Campbell/Laplace shot-noise theorems. (41 declarations; Klüppelberg & Mikosch 1995; Lowen & Teich 1990)

**Sources**: [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Klüppelberg & Mikosch 1995](https://doi.org/10.2307/3318683), *Explosive Poisson Shot Noise Processes with Applications to Risk Reserves*; [Lowen & Teich 1990](https://doi.org/10.1109/18.59930), *Power-law shot noise*


### Palm Kernels, Reduced Slivnyak–Mecke Calculus, and Slivnyak's Characterization

`PaperLib.Probability.StochasticGeometry.PalmCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/PalmCalculus.lean) · 48 public theorems · 4 definitions · 917 lines

This module develops Palm and reduced Palm kernels for random measures, proves the joint Giry measurability of single-point Dirac erasure on configurations finite along a countable measurable cover on countably generated singleton-measurable spaces, establishes the reduced Slivnyak–Mecke identity and the Dirac-insertion bridge on standard Borel spaces, proves Slivnyak's characterization of Poisson random measures, and exhibits the diffuse Lebesgue restriction counterexample showing the sharpness of almost-sure integer-valuedness in Slivnyak's converse.

**Main declarations**

- `MeasureTheory.Measure.add_dirac_sub_dirac`, `ProbabilityTheory.Kernel.addDirac`: unconditional erasure identity `ν + Measure.dirac x - Measure.dirac x = ν` and Dirac-insertion kernel pushing each fiber `κ x` forward along `ν ↦ ν + Measure.dirac x`.
- `ProbabilityTheory.IsPalmKernel`, `ProbabilityTheory.IsReducedPalmKernel`: functional Campbell disintegration predicates for Palm and reduced Palm kernels, with rectangle specializations, almost-everywhere congruence, and `ProbabilityTheory.IdentDistrib` invariance.
- `MeasureTheory.Measure.measurableSet_forall_measure_lt_top`, `MeasureTheory.Measure.measurable_apply_sdiff_singleton`, `MeasureTheory.Measure.measurable_indicator_forall_lt_top_sub_dirac`, `MeasureTheory.Measure.measurable_sub_dirac_forall_lt_top`: Giry measurability of single-point Dirac erasure on configurations finite along a countable measurable cover.
- `MeasureTheory.Measure.IsIntegerValued.measure_apply_singleton_lt_one_eq_zero`, `MeasureTheory.Measure.IsIntegerValued.ae_one_le_apply_singleton`, `MeasureTheory.Measure.IsIntegerValued.ae_sub_dirac_add_dirac`, `ProbabilityTheory.IsReducedPalmKernel.isPalmKernel_addDirac`: unit-atom recovery and Dirac-insertion bridge on standard Borel spaces.
- `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_reduced_mecke`, `TauCeti.Probability.IsPoissonRandomMeasure.isReducedPalmKernel_const_map`, `TauCeti.Probability.IsPoissonRandomMeasure.isPalmKernel_addDirac_const_map`, `TauCeti.Probability.isPoissonRandomMeasure_iff_isReducedPalmKernel_const_map`, `TauCeti.Probability.isPoissonRandomMeasure_iff_lintegral_reduced_mecke`: reduced Slivnyak–Mecke formula and Slivnyak's characterization theorem.
- `TauCeti.Probability.restrict_Icc_volume_sub_dirac`, `TauCeti.Probability.isReducedPalmKernel_const_restrict_Icc_volume`, `TauCeti.Probability.not_isIntegerValued_restrict_Icc_volume`, `TauCeti.Probability.not_isPoissonRandomMeasure_const_restrict_Icc_volume`: diffuse Lebesgue counterexample on `ℝ` and Palm / reduced Palm separation witnesses.

**Literature-linked results**

- *theorem, close match* — Slivnyak-Mecke reduced Palm characterization and disintegration identities. (48 declarations; Last & Penrose 2017; Chiu, Stoyan, Kendall & Mecke 2013)

**Sources**: [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*


### Planar Power-Law Shot-Noise Processes and Radial Integration

`PaperLib.Probability.StochasticGeometry.PlanarShotNoise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/PlanarShotNoise.lean) · 23 public theorems · 2 definitions · 846 lines

Flags: 1 formalization caveat

This module develops polar-coordinate Lebesgue and Bochner integration on the Euclidean plane `EuclideanSpace ℝ (Fin 2)`, evaluates the planar power-law absorption integral `∫ x, (1 - exp (-a * ‖x‖ ^ (-α)))` for path-loss exponents `α > 2`, defines the marked planar power-law Poisson shot-noise functional `ProbabilityTheory.planarPowerLawShotNoise` and the normalized sinc function `ProbabilityTheory.normalizedSinc`, and establishes the closed-form Laplace transforms, almost-sure finiteness, Rayleigh-fading specialization, exponential-comparison coverage identity, independent-sum Laplace factorization, and canonical product realization.

**Main declarations**

- `MeasureTheory.integrable_comp_norm_euclideanTwo`, `MeasureTheory.integral_comp_norm_euclideanTwo`, `MeasureTheory.lintegral_comp_norm_euclideanTwo`: Bochner integrability, Bochner integral, and extended nonnegative Lebesgue integral of radial functions on `EuclideanSpace ℝ (Fin 2)`.
- `MeasureTheory.integrable_one_sub_exp_neg_rpow_euclideanTwo`, `MeasureTheory.integral_one_sub_exp_neg_rpow_euclideanTwo`, `MeasureTheory.lintegral_one_sub_expNeg_rpow_euclideanTwo`: integrability and exact Gamma-function evaluation `π * a ^ (2 / α) * Γ(1 - 2 / α)` of the planar power-law absorption integral for `0 ≤ a` and `2 < α`.
- `ProbabilityTheory.planarPowerLawShotNoise`, `ProbabilityTheory.planarPowerLawShotNoise_def`, `ProbabilityTheory.planarPowerLawShotNoise_zero_measure`, `ProbabilityTheory.planarPowerLawShotNoise_add_measure`, `ProbabilityTheory.measurable_planarPowerLawShotNoise`: marked planar power-law shot-noise functional and its basic additivity and measurability API.
- `ProbabilityTheory.normalizedSinc`, `ProbabilityTheory.normalizedSinc_def`, `ProbabilityTheory.normalizedSinc_zero`, `ProbabilityTheory.normalizedSinc_of_ne_zero`, `ProbabilityTheory.normalizedSinc_pos_of_mem_Ioo`, `ProbabilityTheory.Gamma_one_add_mul_Gamma_one_sub_eq_inv_normalizedSinc`: normalized sinc function `sin (π x) / (π x)` and its Euler reflection identity with `Γ(1 + σ) * Γ(1 - σ)`.
- `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_expNeg_planarPowerLawShotNoise`, `TauCeti.Probability.IsPoissonRandomMeasure.ae_planarPowerLawShotNoise_lt_top`, `TauCeti.Probability.IsPoissonRandomMeasure.integral_exp_neg_planarPowerLawShotNoise`, `TauCeti.Probability.IsPoissonRandomMeasure.integral_exp_neg_planarPowerLawShotNoise_expMeasure`, `ProbabilityTheory.measureReal_exp_ge_mul_add_of_indepFun`, `ProbabilityTheory.iIndepFun.integral_exp_neg_sum`, `ProbabilityTheory.exists_isPoissonRandomMeasure_prod`, `ProbabilityTheory.exists_planarPowerLawShotNoise_rayleigh_witness`: Laplace transforms, almost-sure finiteness, Rayleigh-fading closed form, exponential tail-expectation bridge, product realization, and active planar Rayleigh witness.

**Literature-linked results**

- *theorem, close match* — Polar radial Gamma-function evaluation of planar power-law absorption integrals, Rayleigh-fading coverage, and Laplace transforms. (23 declarations; Lowen & Teich 1990; Klüppelberg & Mikosch 1995)

**Sources**: [Haenggi 2012](https://doi.org/10.1017/cbo9781139043816), *Stochastic Geometry for Wireless Networks*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Lowen & Teich 1990](https://doi.org/10.1109/18.59930), *Power-law shot noise*; [Klüppelberg & Mikosch 1995](https://doi.org/10.2307/3318683), *Explosive Poisson Shot Noise Processes with Applications to Risk Reserves*


### Neyman–Scott Poisson Cluster Processes: Measurable Realization and Pathwise Integrality

`PaperLib.Probability.StochasticGeometry.PoissonCluster.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/PoissonCluster/Basic.lean) · 38 public theorems · 8 definitions · 985 lines

This module constructs Neyman–Scott Poisson cluster processes and marked cluster processes on measurable additive groups (under standard Lean axioms), proves joint Giry–Borel measurability of finite-measure sections and cluster shift maps, establishes the canonical realization law `(Λp.prod νd.poissonLaw).poissonLaw`, proves the first-moment Campbell intensity identity, establishes almost-sure pathwise integrality and local finiteness on finite-dimensional real inner product spaces, and provides positive and negative witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `PaperLib.MeasureTheory.Measure.measurable_measure_section_of_lt_top`: joint Giry–Borel measurability of truncated product-section masses `(x, μ) ↦ if μ Set.univ < ∞ then μ {y | (x, y) ∈ S} else 0`.
- `PaperLib.ProbabilityTheory.clusterShiftMap`, `PaperLib.ProbabilityTheory.clusterShiftMap_def`, `PaperLib.ProbabilityTheory.clusterShiftMap_of_lt_top`, `PaperLib.ProbabilityTheory.clusterShiftMap_of_not_lt_top`, `PaperLib.ProbabilityTheory.clusterShiftMap_apply_of_lt_top`, `PaperLib.ProbabilityTheory.lintegral_clusterShiftMap_of_lt_top`, `PaperLib.ProbabilityTheory.measurable_clusterShiftMap`, `PaperLib.MeasureTheory.Measure.IsIntegerValued.clusterShiftMap`: measurable cluster pushforward map truncated outside finite-mass daughter configurations.
- `PaperLib.ProbabilityTheory.clusterPointMap`, `PaperLib.ProbabilityTheory.clusterMarkedMap`, `PaperLib.ProbabilityTheory.neymanScottProcess`, `PaperLib.ProbabilityTheory.neymanScottMarkedProcess`, `PaperLib.ProbabilityTheory.measurable_neymanScottProcess`, `PaperLib.ProbabilityTheory.measurable_neymanScottMarkedProcess`, `PaperLib.ProbabilityTheory.neymanScottProcess_apply`, `PaperLib.ProbabilityTheory.neymanScottMarkedProcess_apply`, `PaperLib.ProbabilityTheory.lintegral_neymanScottProcess`, `PaperLib.ProbabilityTheory.lintegral_neymanScottMarkedProcess`, `PaperLib.ProbabilityTheory.map_fst_neymanScottMarkedProcess`: unmarked and parent-marked Neyman–Scott cluster processes, Giry measurability, and integration formulas.
- `PaperLib.ProbabilityTheory.neymanScottGermIntensity`, `PaperLib.ProbabilityTheory.neymanScottLaw`, `PaperLib.ProbabilityTheory.instIsProbabilityMeasureNeymanScottLaw`, `PaperLib.ProbabilityTheory.isPoissonRandomMeasure_neymanScottLaw`: canonical germ–cluster intensity `Λp.prod νd.poissonLaw` and its Poisson realization law.
- `PaperLib.ProbabilityTheory.IsPoissonRandomMeasure.lintegral_neymanScottProcess`, `PaperLib.ProbabilityTheory.IsPoissonRandomMeasure.lintegral_neymanScottMarkedProcess`, `PaperLib.ProbabilityTheory.IsPoissonRandomMeasure.lintegral_neymanScottProcess_apply`, and in `PaperLib.ProbabilityTheory.IsPoissonRandomMeasure`: `lintegral_neymanScottProcess_apply_smul_volume`, `ae_isLocallyFiniteMeasure_neymanScottProcess`, `ae_isIntegerValued_neymanScottProcess`: first-moment Campbell identities, homogeneous intensity formula, and almost-sure local finiteness and pathwise integrality.
- `PaperLib.ProbabilityTheory.IsPoissonRandomMeasure.ae_neymanScottProcess_eq_zero`, `PaperLib.ProbabilityTheory.neymanScottLaw_unitDisk_witness_euclidean`, `PaperLib.ProbabilityTheory.neymanScottProcess_zero_intensity_witness_euclidean`: positive and negative witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Neyman & Scott 1958](https://doi.org/10.1111/j.2517-6161.1958.tb00272.x), *Statistical Approach to Problems of Cosmology*; [Kallenberg 1973](https://doi.org/10.1007/bf00736004), *Characterization and convergence of random measures and point processes*


### Boolean Capacity Functional and Comparison Bounds for Neyman–Scott Cluster Processes

`PaperLib.Probability.StochasticGeometry.PoissonCluster.Capacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/PoissonCluster/Capacity.lean) · 12 public theorems · 0 definitions · 694 lines

This module establishes the exact Choquet hitting capacity functional for Boolean germ–grain sets driven by stationary Neyman–Scott Poisson cluster processes on finite-dimensional real inner product spaces, specializes to closed Euclidean balls in both extended (`ℝ≥0∞`) and real-valued (`ℝ`) forms with outer Lebesgue integrability, proves stochastic domination by the matched-intensity independent Poisson Boolean model, establishes monotonicity on compact sets and stationary point-coverage formulas, and provides positive and negative witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- In `PaperLib.ProbabilityTheory`:
- `IsPoissonRandomMeasure.capacityFunctional_neymanScottProcess`: exact Choquet capacity functional for compact template grain `K₀` and compact test set `K`.
- `IsPoissonRandomMeasure.capacityFunctional_neymanScottProcess_closedBall`, `integrable_one_sub_exp_measure_closedBall_add`, `IsPoissonRandomMeasure.toReal_capacityFunctional_neymanScottProcess_closedBall`: closed-ball Boolean capacity formula in `ℝ≥0∞` and `ℝ` together with Lebesgue integrability of the outer cluster-hitting integrand.
- `IsPoissonRandomMeasure.capacityFunctional_neymanScottProcess_le_poisson`, `IsPoissonRandomMeasure.toReal_capacityFunctional_neymanScottProcess_le_poisson`: clustering comparison inequality showing that Neyman–Scott Boolean capacity is bounded above by the independent Poisson Boolean capacity of equal mean grain intensity.
- `IsPoissonRandomMeasure.capacityFunctional_neymanScottProcess_mono`, `IsPoissonRandomMeasure.capacityFunctional_neymanScottProcess_singleton`, `IsPoissonRandomMeasure.capacityFunctional_neymanScottProcess_singleton_zero`: monotonicity on compact test sets and translation-invariant point coverage at `K = {y}` and `K = {0}`.
- `IsPoissonRandomMeasure.capacityFunctional_neymanScottProcess_zero_daughter`, `neymanScottLaw_unitDisk_capacity_witness_euclidean`, `neymanScottProcess_zero_daughter_witness_euclidean`: positive and negative Boolean capacity witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Neyman & Scott 1958](https://doi.org/10.1111/j.2517-6161.1958.tb00272.x), *Statistical Approach to Problems of Cosmology*; [Kingman 1967](https://doi.org/10.2140/pjm.1967.21.59), *Completely random measures*


### Planar Poisson Line Processes, Secant Intersections, and Perpendicular Bisector Pushforwards

`PaperLib.Probability.StochasticGeometry.PoissonLineProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/PoissonLineProcess.lean) · 125 public theorems · 16 definitions · 1,475 lines

Flags: 1 formalization caveat

Normal-form planar lines on `EuclideanSpace ℝ (Fin 2)`, directional and isotropic Crofton intensity measures on `[0, π) × ℝ` and `[0, 2π) × ℝ`, planar Poisson line processes, exact Crofton segment-hitting formulas and marked one-dimensional secant intersection pushforwards, and polar/radial intensity pushforwards for perpendicular bisectors around a fixed site `x₀ ∈ ℝ²`.

**Main declarations**

- `ProbabilityTheory.planarNormalVec`, `ProbabilityTheory.planarLineDirVec`, `ProbabilityTheory.planarNormalLine`, `ProbabilityTheory.normalLineHitSet`, `ProbabilityTheory.forgetLineOrientation`: normal-form planar lines, hitting loci in `[0, π) × ℝ`, and the `2`-to-`1` orientation quotient from `[0, 2π) × ℝ`.
- `ProbabilityTheory.croftonIntensity`, `ProbabilityTheory.isotropicCroftonIntensity`, `ProbabilityTheory.directedCroftonIntensity`, `ProbabilityTheory.directedIsotropicIntensity`, `ProbabilityTheory.translateLineParam`: directional and isotropic Crofton intensity measures and Euclidean translation shear on line parameters.
- `ProbabilityTheory.isPoissonRandomMeasure_croftonIntensity_poissonLaw`, `ProbabilityTheory.isPoissonRandomMeasure_map_forgetLineOrientation`, `ProbabilityTheory.isPoissonRandomMeasure_map_translateLineParam`: canonical realization, orientation-forgetting pushforward, and translation invariance of planar Poisson line processes.
- `ProbabilityTheory.croftonIntensity_normalLineHitSet_segment`, `ProbabilityTheory.isotropicCroftonIntensity_normalLineHitSet_segment`, `ProbabilityTheory.croftonIntensity_normalLineHitSet_horizontal_segment`, `ProbabilityTheory.volume_setOf_planarNormalLine_inter_tilted_segment_of_mem_Ioo`, `ProbabilityTheory.secantCoord`, `ProbabilityTheory.secantMarkMap`, `ProbabilityTheory.isPoissonRandomMeasure_map_secantMarkMap`: Crofton segment-hitting formulas and marked secant intersection Poisson pushforward.
- `ProbabilityTheory.bisectorDist`, `ProbabilityTheory.bisectorPolarCoord`, `ProbabilityTheory.bisectorPolarIntensity`, `ProbabilityTheory.bisectorRadialIntensity`, `ProbabilityTheory.map_bisectorPolarCoord_restrict_compl_singleton`, `ProbabilityTheory.map_bisectorDist_restrict_compl_singleton`, `ProbabilityTheory.isPoissonRandomMeasure_map_bisectorPolarCoord`, `ProbabilityTheory.not_exists_isotropic_rate_eq_bisector_expected_count_real`: inhomogeneous bisector intensity pushforwards and quadratic-vs-linear separation against isotropic Crofton lines.

**Literature-linked results**

- *theorem, close match* — Crofton hitting intensity formulas and perpendicular-bisector pushforwards for isotropic planar Poisson line processes. (125 declarations; Møller 1994; Calka & Schreiber 2005)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Møller 1994](https://doi.org/10.1007/978-1-4612-2652-9), *Lectures on Random Voronoi Tessellations*; [Calka & Schreiber 2005](https://doi.org/10.1214/009117905000000134), *Limit theorems for the typical Poisson–Voronoi cell and the Crofton cell with a large inradius*


### Normal-Offset Planar Lines and the Cauchy–Crofton Chord-Length Identity

`PaperLib.Probability.StochasticGeometry.PoissonLineProcess.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/PoissonLineProcess/Basic.lean) · 32 public theorems · 6 definitions · 527 lines

This module develops the normal-offset arc-length isometric parameterization `planarLineParam`, affine line carrier `planarLineCarrier`, polar frame measurable equivalence `polarFrameEquiv`, and the planar Cauchy–Crofton chord-length identity `lintegral_planarChordLengthENN` / `integral_planarChordLength` on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `PaperLib.Geometry.planarLineParam`, `PaperLib.Geometry.isometry_planarLineParam`, `PaperLib.Geometry.planarLineCarrier`: normal-offset arc-length isometric parameterization $v \mapsto r(\cos\theta, \sin\theta) + v(-\sin\theta, \cos\theta)$ and the affine line $\{x \in \mathbb{R}^2 \mid \langle u(\theta), x \rangle = r\}$.
- `PaperLib.Geometry.polarFrameEquiv`, `PaperLib.Geometry.measurePreserving_polarFrameEquiv`: Borel measurable equivalence $\mathbb{R} \times \mathbb{R} \simeq_{\mathrm{m}} \mathbb{R}^2$ induced by the polar orthonormal frame and preservation of planar Lebesgue volume.
- `PaperLib.Geometry.planarChordLengthENN`, `PaperLib.Geometry.planarChordLength`, `PaperLib.Geometry.planarChordLengthENN_eq_hausdorffMeasure_one`: extended and real chord lengths of `planarLineCarrier θ r ∩ S` via one-dimensional Lebesgue and Hausdorff measures.
- `PaperLib.Geometry.lintegral_planarChordLengthENN`, `PaperLib.Geometry.integral_planarChordLength`: planar Cauchy–Crofton identity $\int_0^{2\pi} \int_0^\infty |L(\theta, r) \cap S|_1 \,dr\,d\theta = \pi\,\mathrm{Area}(S)$ for measurable subsets $S \subseteq \mathbb{R}^2$.
- `PaperLib.Geometry.planarChordLengthENN_closedBall`, `PaperLib.Geometry.lintegral_planarChordLengthENN_closedBall`: closed-disk benchmark evaluation and nontrivial chord-length separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves orthogonality, periodicity, measurability, and the Cauchy-Crofton closed-ball chord-length identity for planar lines. (32 declarations; Miles 1964; Miles 1973)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Miles 1964](https://doi.org/10.1073/pnas.52.4.901), *Random Polygons Determined by Random Lines in a Plane*; [Miles 1973](https://doi.org/10.1016/0001-8708(73)90110-2), *The various aggregates of random polygons determined by random lines in a plane*


### Planar Poisson Line Processes and Poisson Line Cox Processes

`PaperLib.Probability.StochasticGeometry.PoissonLineProcess.Cox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/PoissonLineProcess/Cox.lean) · 23 public theorems · 6 definitions · 681 lines

This module develops homogeneous planar Poisson line processes (`IsPoissonLineProcess`) on the normal-offset parameter cylinder $\mathcal{D} = [0, 2\pi) \times (0, \infty)$ and homogeneous / independently marked Poisson line Cox processes on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 2) × M`:

- `PaperLib.ProbabilityTheory.plpParameterDomain`, `PaperLib.ProbabilityTheory.plpIntensityMeasure`, `PaperLib.ProbabilityTheory.IsPoissonLineProcess`: parameter space $\mathcal{D} = [0, 2\pi) \times (0, \infty)$, σ-finite intensity measure $\lambda_{\mathrm{L}}\,\mu_{\mathcal{D}}$, and the homogeneous Poisson line process predicate.
- `PaperLib.ProbabilityTheory.planarLineMeasure`, `PaperLib.ProbabilityTheory.plcpDirectedMeasure`, `PaperLib.ProbabilityTheory.markedPlcpDirectedMeasure`: arc-length pushforward measure $\sigma_{\theta, r} = (\gamma_{\theta, r})_\# \lambda_1$ and line-directed intensity measures on $\mathbb{R}^2$ and $\mathbb{R}^2 \times M$.
- `PaperLib.ProbabilityTheory.lintegral_totalChordLength_poissonLineProcess`, `PaperLib.ProbabilityTheory.integral_totalChordLength_poissonLineProcess`: Campbell expectation of the total chord length $\sum_{(\theta, r)} \ell_S(\theta, r) = \pi\,\lambda_{\mathrm{L}}\, \mathrm{Area}(S)$.
- `PaperLib.ProbabilityTheory.exists_isCoxProcess_markedPlcp`, `PaperLib.ProbabilityTheory.exists_isCoxProcess_plcp`, `PaperLib.ProbabilityTheory.lintegral_expNeg_markedPlcp`: global directed Cox process realization on $\mathbb{R}^2 \times M$ and $\mathbb{R}^2$, together with the closed-form double-exponential Laplace functional of a marked Poisson line Cox process.

**Public declarations** (extracted from source; the module docstring lists none)

`plpParameterDomain`, `measurableSet_plpParameterDomain`, `plpIntensityMeasure`, `IsPoissonLineProcess`, `isPoissonLineProcess_def`, `isPoissonLineProcess_iff`, `IsPoissonLineProcess.isProbabilityMeasure`, `IsPoissonLineProcess.measurable`, `planarLineMeasure`, `planarLineMeasure_apply`, `lintegral_planarLineMeasure`, `measurable_planarLineMeasure`, `plcpDirectedMeasure`, `plcpDirectedMeasure_apply`, `measurable_plcpDirectedMeasure`, `lintegral_plcpDirectedMeasure`, `markedPlcpDirectedMeasure`, `measurable_markedPlcpDirectedMeasure`, `lintegral_markedPlcpDirectedMeasure`, `lintegral_totalChordLength_poissonLineProcess`, `integral_totalChordLength_poissonLineProcess`, `exists_isCoxProcess_markedPlcp`, `exists_isCoxProcess_plcp`, `lintegral_expNeg_markedPlcp`

**Literature-linked results**

- *theorem, close match* — Establishes sigma-finiteness, probability-measure normalization, and Campbell-Laplace identities for Poisson line and Cox processes. (23 declarations; Papangelou 1974; Miles 1964; Miles 1973)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Papangelou 1974](https://doi.org/10.1007/bf00533242), *The conditional intensity of general point processes and an application to line processes*; [Miles 1964](https://doi.org/10.1073/pnas.52.5.1157), *Random Polygons Determined by Random Lines in a Plane, II*; [Miles 1973](https://doi.org/10.1016/0001-8708(73)90110-2), *The various aggregates of random polygons determined by random lines in a plane*


### Face Numbers of Pointed Cones and Expected Face Counts of Random Cones

`PaperLib.Probability.StochasticGeometry.RandomCone.FaceNumbers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/RandomCone/FaceNumbers.lean) · 27 public theorems · 1 definitions · 1,393 lines

This module defines the $k$-dimensional face count $f_k(C)$ (`PaperLib.PointedCone.faceCount`) of a pointed cone $C \subseteq E$ over $\mathbb{R}$ and establishes the deterministic and probabilistic theory of face numbers for finitely generated and random polyhedral cones (Cover–Efron, 1967; Donoho–Tanner, 2009):

- boundary values of `PaperLib.PointedCone.faceCount` on $\bot$ and $\top$ and the sharp upper bound $f_k(\mathrm{pos}\{v_i\}_{i \in \iota}) \le \binom{|\iota|}{k}$;
- unique $k$-subset representation, quotient-cone properness, linear separation, and determinantal openness for $k$-faces of general-position cones ($k < \dim_{\mathbb{R}} E$);
- integrability, the Donoho–Tanner identity $\mathbb{E}[f_k(C)] = \binom{N}{k} P_{d - k, N - k}$, the Markov/Boole $k$-neighborliness bound, the Cover–Efron conditional identity $\mathbb{E}[f_k(C) \mid C \neq E] = \binom{N}{k} P_{d - k, N - k} / P_{d, N}$, and 3D Gaussian ray-count benchmarks ($3$ unconditional and $24 / 7$ conditional for $N = 4$ in $\mathbb{R}^3$).

**Main declarations**

- `PaperLib.PointedCone.faceCount`, `PaperLib.PointedCone.faceCount_bot_zero`, `PaperLib.PointedCone.faceCount_bot_eq_zero`, `PaperLib.PointedCone.faceCount_top_finrank`, `PaperLib.PointedCone.faceCount_top_eq_zero`, `PaperLib.PointedCone.faceCount_hull_le_choose`.
- `PaperLib.PointedCone.existsUnique_mem_powersetCard_eq_hull_of_finrank_span_eq`, `PaperLib.PointedCone.isFaceOf_hull_image_iff_hull_mkQ_ne_top`, `PaperLib.PointedCone.isFaceOf_hull_image_iff_exists_linearMap`, `PaperLib.PointedCone.isOpen_generalPosition_and_exists_linearMap`.
- `PaperLib.ProbabilityTheory.integrable_faceCount_hull`, `PaperLib.ProbabilityTheory.integral_faceCount_hull_eq_choose_mul_wendelProb`, `PaperLib.ProbabilityTheory.integral_faceCount_hull_div_choose_eq_wendelProb`, `PaperLib.ProbabilityTheory.one_sub_choose_sub_integral_le_measureReal_faceCount_eq_choose`, `PaperLib.ProbabilityTheory.one_sub_choose_mul_wendelProb_le_measureReal_faceCount_eq_choose`.
- `PaperLib.ProbabilityTheory.isProbabilityMeasure_cond_hull_ne_top`, `PaperLib.ProbabilityTheory.integrable_cond_faceCount_hull`, `PaperLib.ProbabilityTheory.integral_cond_faceCount_hull_eq_choose_mul_wendelProb_div`, `PaperLib.ProbabilityTheory.integral_cond_faceCount_hull_div_choose_eq_wendelProb_div`.
- `PaperLib.ProbabilityTheory.integral_faceCount_hull_pred_finrank`, `PaperLib.ProbabilityTheory.integral_cond_faceCount_hull_pred_finrank`, `PaperLib.ProbabilityTheory.integral_faceCount_hull_one_of_finrank_eq_two`, `PaperLib.ProbabilityTheory.integral_cond_faceCount_hull_one_of_finrank_eq_two`.
- `PaperLib.ProbabilityTheory.sum_Ico_alt_integral_faceCount_hull`, `PaperLib.ProbabilityTheory.sum_Ico_alt_integral_cond_faceCount_hull`.
- `PaperLib.ProbabilityTheory.integral_faceCount_hull_stdGaussian_fin_three_four_one`, `PaperLib.ProbabilityTheory.integral_cond_faceCount_hull_stdGaussian_fin_three_four_one`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for face numbers of pointed polyhedral cones and expected k-face counts of random cones. (25 declarations; Cover & Efron 1967; Wendel 1962; Donoho & Tanner 2009; Hug & Schneider 2016)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Cover & Efron 1967](https://doi.org/10.1214/aoms/1177699073), *Geometrical Probability and Random Points on a Hypersphere*; [Donoho & Tanner 2009](https://doi.org/10.1007/s00454-009-9221-z), *Counting the Faces of Randomly-Projected Hypercubes and Orthants, with Applications*; [Hug & Schneider 2016](https://doi.org/10.1007/s00454-016-9788-0), *Random Conical Tessellations*; [Wendel 1962](https://doi.org/10.7146/math.scand.a-10655), *A problem in geometric probability*


### Schläfli Sign-Vector Counts, Hyperplane-Diffuse Laws, and Wendel's Theorem

`PaperLib.Probability.StochasticGeometry.RandomCone.Wendel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/RandomCone/Wendel.lean) · 29 public theorems · 3 definitions · 1,174 lines

This module develops the combinatorial and probabilistic foundations of random polyhedral cones generated by independent symmetric vectors in finite-dimensional real vector spaces (Wendel, 1962; Schläfli, 1901):

1. **Hyperplane-diffuse measures** (`PaperLib.MeasureTheory.Measure.IsHyperplaneDiffuse`): Borel measures assigning zero mass to the kernel of every nonzero linear form, vanishing on proper linear subspaces, preserved by quotient projections `Submodule.mkQ`, and instantiated unconditionally on `ProbabilityTheory.stdGaussian E` in all finite dimensions (alongside negation invariance).
2. **Schläfli numbers and Wendel probabilities** (`PaperLib.ProbabilityTheory.schlafliNumber`, `PaperLib.ProbabilityTheory.wendelProb`): explicit binomial-sum formulas, Pascal-type recurrences, reflection symmetry, strict monotonicity in the number of generators, the half-way identity $P_{d, 2d} = 1/2$, and representation via the cumulative `ProbabilityTheory.binomial` law.
3. **Schläfli's sign-vector theorem and Wendel's theorem**: almost-sure general position of independent draws from a hyperplane-diffuse law, equivalence between proper conic hull and strict linear separation on general-position configurations, Schläfli's exact count $C(N, d) = 2 \sum_{i=0}^{d-1} \binom{N-1}{i}$ of strict sign vectors, Wendel's identity $\mathbb{P}(\mathrm{pos}\{X_1, \dots, X_N\} \neq E) = P_{d, N}$ (and $\mathbb{P}(0 \notin \mathrm{conv}\{X_1, \dots, X_N\}) = P_{d, N}$ for $N > d$), and a closed-form planar Gaussian benchmark for $N = 4$ in $\mathbb{R}^2$.

**Main declarations**

- `PaperLib.MeasureTheory.Measure.IsHyperplaneDiffuse`: class of measures assigning measure zero to every hyperplane `LinearMap.ker f` (`f ≠ 0`).
- `PaperLib.MeasureTheory.Measure.IsHyperplaneDiffuse.measure_subspace_eq_zero`: proper subspaces have measure zero under a hyperplane-diffuse measure.
- `PaperLib.MeasureTheory.Measure.IsHyperplaneDiffuse.map_mkQ`, `PaperLib.MeasureTheory.Measure.IsNegInvariant.map_mkQ`, `PaperLib.MeasureTheory.Measure.isProbabilityMeasure_map_mkQ`, `PaperLib.MeasureTheory.Measure.borelSpace_quotient`: quotient pushforward preservation along `W.mkQ`.
- `PaperLib.ProbabilityTheory.instIsNegInvariantStdGaussian`, `PaperLib.ProbabilityTheory.instIsHyperplaneDiffuseStdGaussian`: standard Gaussian instances.
- `PaperLib.ProbabilityTheory.schlafliNumber`, `PaperLib.ProbabilityTheory.wendelProb`: combinatorial Schläfli counts and Wendel probabilities, with recurrence, symmetry, monotonicity, and binomial-tail APIs.
- `PaperLib.ProbabilityTheory.ae_linearIndependent_of_isHyperplaneDiffuse`: almost-sure general position of independent vectors with a common hyperplane-diffuse law.
- `PaperLib.ProbabilityTheory.hull_range_ne_top_iff_exists_linearMap_pos`, `PaperLib.ProbabilityTheory.hull_sign_smul_ne_top_iff_exists_linearMap_pos`, `PaperLib.ProbabilityTheory.card_strictSignVectors_eq_schlafliNumber`: Schläfli's sign-vector theorem.
- `PaperLib.ProbabilityTheory.measureReal_hull_ne_top_eq_wendelProb`, `PaperLib.ProbabilityTheory.measureReal_zero_notMem_convexHull_eq_wendelProb`: Wendel's theorem.
- `PaperLib.ProbabilityTheory.measureReal_zero_notMem_convexHull_stdGaussian_fin_two_four`: concrete planar Gaussian benchmark ($d = 2$, $N = 4$, probability $1/2$).

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for Schlafli hyperplane sign-vector recurrences, hyperplane-diffuse symmetric laws, and Wendel's theorem. (33 declarations; Wendel 1962; Cover 1965; Cover & Efron 1967; Amelunxen, Lotz, McCoy & Tropp 2014)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Wendel 1962](https://doi.org/10.7146/math.scand.a-10655), *A problem in geometric probability*; [Cover 1965](https://doi.org/10.1109/pgec.1965.264137), *Geometrical and Statistical Properties of Systems of Linear Inequalities with Applications in Pattern Recognition*; [Cover & Efron 1967](https://doi.org/10.1214/aoms/1177699073), *Geometrical Probability and Random Points on a Hypersphere*; [Amelunxen, Lotz, McCoy & Tropp 2014](https://doi.org/10.1093/imaiai/iau005), *Living on the edge: phase transitions in convex programs with random data*


### Radial Distance-Density Integration for Spatial Random Connection Models

`PaperLib.Probability.StochasticGeometry.RandomConnectionDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/RandomConnectionDensity.lean) · 4 public theorems · 0 definitions · 433 lines

Radial distance-density integration formulas for expectations under `(ν.prod ν).map dist`:

1. **Radial distance-density reduction**: `ProbabilityTheory.integral_comp_dist_eq_intervalIntegral` reduces `∫ p : X × X, h (Dist.dist p.1 p.2) ∂(ν.prod ν)` to the interval integral `∫ r in 0..D, f r * h r` whenever `(ν.prod ν).map dist` has Lebesgue density `f` supported on `[0, D]`, and `ProbabilityTheory.rcmAvgEdgeProb_eq_integral_density` expresses the expected edge probability `rcmAvgEdgeProb ν g` as `∫ r in 0..D, f r * (g r : ℝ)`.
2. **Continuous benchmark witness**: `ProbabilityTheory.rcmLaw_finTwo_unif_half_adj` computes the exact marginal edge probability `3 / 4` for `V = Fin 2` with `ν = volume.restrict (Set.Icc 0 1)` and threshold connection function `g r = 1_{r ≤ 1/2}` via the triangular pair-distance density `2 * (1 - r)` on `[0, 1]`.

**Main declarations**

- `ProbabilityTheory.integral_comp_dist_eq_intervalIntegral`, `ProbabilityTheory.rcmAvgEdgeProb_eq_integral_density`, `ProbabilityTheory.map_dist_volume_restrict_Icc_zero_one`, `ProbabilityTheory.rcmLaw_finTwo_unif_half_adj`.

**Literature-linked results**

- *theorem, close match* — Radial distance-density integration formulas for edge expectations in isotropic spatial random connection models. (4 declarations; Alexander 1996; Penrose 2003)

**Sources**: [Meester & Roy 1996](https://doi.org/10.1017/cbo9780511895357), *Continuum Percolation*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Alexander 1996](https://doi.org/10.1214/aoap/1034968140), *The RSW theorem for continuum percolation and the CLT for Euclidean minimal spanning trees*; [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*


### The Spatial Random Connection Model and Conditional Markov Kernel

`PaperLib.Probability.StochasticGeometry.RandomConnectionModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/RandomConnectionModel.lean) · 19 public theorems · 5 definitions · 329 lines

This module develops the spatial random connection model (RCM) over a pseudometric space `(X, d)` equipped with a sampling probability measure `ν` and a radial connection function `g : ℝ → unitInterval`:

1. **Conditional random connection laws and Markov kernel**: radial edge-probability profile `ProbabilityTheory.rcmEdgeProb`, conditional graph laws `ProbabilityTheory.rcmCondLaw` with exact singleton and marginal edge probabilities and constant/threshold specializations, measurability `ProbabilityTheory.measurable_rcmCondLaw`, and the Markov kernel `ProbabilityTheory.rcmCondKernel`.
2. **Unconditional spatial random connection law (`ProbabilityTheory.rcmLaw`)**: mixture of `rcmCondLaw` against `uniformSampleMeasure V ν`, probability-measure theorem `ProbabilityTheory.instIsProbabilityMeasureRcmLaw`, reductions to `SimpleGraph.binomialRandom` and `SimpleGraph.geometricGraph`, expected pair connection probability `ProbabilityTheory.rcmAvgEdgeProb`, singleton disintegration `ProbabilityTheory.rcmLaw_real_singleton`, and marginal edge probability identity `ProbabilityTheory.rcmLaw_real_adj`.

**Main declarations**

- `ProbabilityTheory.rcmEdgeProb`, `ProbabilityTheory.rcmEdgeProb_def`, `ProbabilityTheory.rcmEdgeProb_mk`.
- `ProbabilityTheory.rcmCondLaw`, `ProbabilityTheory.rcmCondLaw_def`, `ProbabilityTheory.instIsProbabilityMeasureRcmCondLaw`, `ProbabilityTheory.rcmCondLaw_real_singleton`, `ProbabilityTheory.rcmCondLaw_real_adj`, `ProbabilityTheory.rcmCondLaw_const`, `ProbabilityTheory.rcmCondLaw_indicator_dist_le`, `ProbabilityTheory.measurable_rcmCondLaw`, `ProbabilityTheory.rcmCondKernel`, `ProbabilityTheory.rcmCondKernel_def`, `ProbabilityTheory.rcmCondKernel_apply`, `ProbabilityTheory.instIsMarkovKernelRcmCondKernel`.
- `ProbabilityTheory.rcmLaw`, `ProbabilityTheory.rcmLaw_def`, `ProbabilityTheory.aemeasurable_rcmCondLaw`, `ProbabilityTheory.instIsProbabilityMeasureRcmLaw`, `ProbabilityTheory.rcmLaw_const`, `ProbabilityTheory.rcmLaw_indicator_dist_le`, `ProbabilityTheory.rcmAvgEdgeProb`, `ProbabilityTheory.rcmAvgEdgeProb_def`, `ProbabilityTheory.coe_rcmAvgEdgeProb`, `ProbabilityTheory.rcmLaw_real_singleton`, `ProbabilityTheory.rcmLaw_real_adj`.

**Literature-linked results**

- *theorem, close match* — Markov-kernel disintegration and degree moment formulas for spatial random connection models. (19 declarations; Gilbert 1961; Penrose 1999)

**Sources**: [Meester & Roy 1996](https://doi.org/10.1017/cbo9780511895357), *Continuum Percolation*; [Haenggi 2012](https://doi.org/10.1017/cbo9781139043816), *Stochastic Geometry for Wireless Networks*; [Gilbert 1961](https://doi.org/10.1137/0109045), *Random Plane Networks*; [Penrose 1999](https://doi.org/10.1002/(sici)1098-2418(199909)15:2<145::aid-rsa2>3.0.co;2-g), *On k-connectivity for a geometric random graph*


### Random Geometric Graphs and Conditional Binomial Degree Distributions

`PaperLib.Probability.StochasticGeometry.RandomGeometricGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/RandomGeometricGraph.lean) · 68 public theorems · 9 definitions · 1,104 lines

Metric geometric graphs, planar unit disk graphs, isometry-orbit supremum distances, planar uniform square sampling with almost-surely pairwise distinct distances, hitting-count binomial laws, conditional binomial degree distributions with stochastic dominance, and deterministic strip-stepping graph-distance bounds.

**Main declarations**

- `SimpleGraph.geometricGraph`, `SimpleGraph.IsGeometricGraphRealization`, `SimpleGraph.IsUnitDiskGraph`, `SimpleGraph.isUnitDiskGraph_iff_exists_realization`, `SimpleGraph.isUnitDiskGraph_top_fin_two`, `SimpleGraph.not_isUnitDiskGraph_star_seven`, `SimpleGraph.dist_le_walk_length_mul_of_geometricGraph`, `SimpleGraph.dist_le_mul_dist_of_isGeometricGraphRealization`, `SimpleGraph.dist_div_le_dist_of_isGeometricGraphRealization`, `SimpleGraph.edist_div_le_edist_of_isGeometricGraphRealization`, `SimpleGraph.reachable_and_dist_le_of_chain_closedBall`, `SimpleGraph.reachable_and_dist_le_of_segment_closedBall`.
- `ProbabilityTheory.embeddingSupDist`, `ProbabilityTheory.orbitSupDist`, `ProbabilityTheory.orbitSupDist_self`, `ProbabilityTheory.orbitSupDist_comm`, `ProbabilityTheory.orbitSupDist_triangle`, `ProbabilityTheory.exists_orbitSupDist_eq`.
- `ProbabilityTheory.uniformSquareMeasure`, `ProbabilityTheory.uniformSampleMeasure`, `ProbabilityTheory.isProbabilityMeasure_uniformSquareMeasure`, `ProbabilityTheory.measurePreserving_isometryEquiv_uniformSquareMeasure`, `ProbabilityTheory.measurePreserving_coordSignSwap_uniformSquareMeasure`, `ProbabilityTheory.ae_pairwise_dist_ne_of_absolutelyContinuous`, `ProbabilityTheory.ae_pairwise_dist_ne_uniformSquareMeasure`.
- `ProbabilityTheory.hasLaw_card_filter_mem_uniformSample`, `ProbabilityTheory.measureReal_forall_not_mem_uniformSample`, `ProbabilityTheory.variance_card_filter_mem_uniformSample`, `ProbabilityTheory.measureReal_card_filter_mem_ge_one_add_mul_le_exp_div_three`, `ProbabilityTheory.measureReal_card_filter_mem_le_one_sub_mul_le_exp`, `ProbabilityTheory.closedBallProb`, `ProbabilityTheory.measure_mem_and_degree_uniformSample`, `ProbabilityTheory.measureReal_mem_and_degree_uniformSample`, `ProbabilityTheory.binomial_real_Iic_anti_prob`, `ProbabilityTheory.binomial_real_Ici_mono_prob`, `ProbabilityTheory.measureReal_mem_and_degree_ge_le_of_closedBallProb_le`, `ProbabilityTheory.measureReal_mem_and_degree_le_le_of_le_closedBallProb`, `ProbabilityTheory.measureReal_mem_and_degree_ge_real_le_of_closedBallProb_le`, `ProbabilityTheory.measureReal_mem_and_degree_le_real_le_of_le_closedBallProb`, `ProbabilityTheory.measureReal_degree_eq_one_uniformSquareMeasure_two`.

**Literature-linked results**

- *theorem, close match* — Conditional binomial degree distributions and spatial isometry invariance for random geometric graphs. (68 declarations; Gilbert 1961; Penrose 1999)

**Sources**: [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*; [Haenggi 2012](https://doi.org/10.1017/cbo9781139043816), *Stochastic Geometry for Wireless Networks*; [Gilbert 1961](https://doi.org/10.1137/0109045), *Random Plane Networks*; [Penrose 1999](https://doi.org/10.1002/(sici)1098-2418(199909)15:2<145::aid-rsa2>3.0.co;2-g), *On k-connectivity for a geometric random graph*


### Subgraph Counts in Random Geometric Graphs and Poisson Concentration Rate Constants

`PaperLib.Probability.StochasticGeometry.RggSubgraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/RggSubgraph.lean) · 33 public theorems · 4 definitions · 717 lines

Flags: 2 formalization caveats

Tuple-level and configuration-level non-induced subgraph count statistics for random geometric graphs (`SimpleGraph.geometricGraph`), standardized subgraph counts under random measures, and the Poisson concentration rate constant `rggRateConst` from Schulte–Thäle / Eichhorn–Thäle.

**Main declarations**

- `ProbabilityTheory.rggTupleSubgraphCount` (`_def`, `_apply`, `_nonneg`, `_le_one`, `_comp_isometry`, `_smul`, `_bot`, `_of_neg`, `_perm`, `_top_fin_two_of_le`, `_top_fin_two_of_lt`): tuple-level normalized subgraph count `f(x_1, ..., x_q, G, r)` counting subgraphs of `SimpleGraph.geometricGraph x r` isomorphic to `G : SimpleGraph (Fin q)` divided by `q!`, together with its measurability (`ProbabilityTheory.measurable_rggTupleSubgraphCount`).
- `ProbabilityTheory.rggSubgraphCount` (`_def`, `_apply`, `_nonneg`, `_zero`, `_finsetSum_dirac`, `_finsetSum_dirac_eq_sum_embedding`, `_finsetSum_dirac_eq_sum_filter`, `_window_toMeasure`, `_top_fin_two_pair_of_le`, `_top_fin_two_pair_of_lt`): off-diagonal `q`-fold product integral over injective `q`-tuples, exact finite-configuration evaluation over `∑ a ∈ S, Measure.dirac a` and `PointConfig.window`, and `K_2` pair evaluations.
- `ProbabilityTheory.rggSubgraphNormalized` (`_def`, `_apply`, `ProbabilityTheory.integral_rggSubgraphNormalized_eq_zero`, `ProbabilityTheory.variance_rggSubgraphNormalized_eq_one`): centered and variance-standardized subgraph count `(S - E[S]) / √(Var(S))`.
- `ProbabilityTheory.rggRateConst` (`_def`, `_apply`, `_nonneg`, `_pos`, `_q_one`): Poisson subgraph concentration rate constant in terms of dimension `d`, variance lower-bound scale `v`, intensity `t`, connection radius `r`, vertex count `q`, and window volume `volW`.
- `ProbabilityTheory.exists_nontrivial_rggSubgraphCount_top_fin_two`, `ProbabilityTheory.exists_nontrivial_rggSubgraphNormalized_and_rate`: `[Nontrivial]` witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Exact moment evaluations, standardization identities, and variance/rate inequalities for RGG subgraph counts. (33 declarations; Lachieze-Rey & Peccati 2013; Penrose 1999)

**Sources**: [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Lachieze-Rey & Peccati 2013](https://doi.org/10.1214/ejp.v18-2104), *Fine Gaussian fluctuations on the Poisson space, I: contractions, cumulants and geometric random graphs*; [Penrose 1999](https://doi.org/10.1002/(sici)1098-2418(199909)15:2<145::aid-rsa2>3.0.co;2-g), *On k-connectivity for a geometric random graph*


### Finite-Measure Random Geometric Subgraph Counts and Poisson Concentration Bridges

`PaperLib.Probability.StochasticGeometry.RggSubgraphConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/RggSubgraphConcentration.lean) · 19 public theorems · 2 definitions · 1,089 lines

Finite-measure restriction `rggSubgraphCountFinite` of the random geometric subgraph count `rggSubgraphCount`, its standardization `rggSubgraphNormalizedFinite`, Giry measurability on the space of measures, exact law transfer from `poissonConfigMeasure` windows to `Λ.poissonLaw`, and finite-intensity Poisson Sobolev and finite second-order Poincaré bounds under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.rggSubgraphCountFinite`: finite-measure truncation of `rggSubgraphCount` vanishing off `{μ | μ Set.univ < ⊤}`.
- `PaperLib.ProbabilityTheory.rggSubgraphNormalizedFinite`: centered and variance-standardized finite-measure subgraph count on `Measure X`.

**Main results**

- `PaperLib.ProbabilityTheory.rggSubgraphCountFinite_nonneg`, `PaperLib.ProbabilityTheory.rggSubgraphCountFinite_eq_rggSubgraphCount`, `PaperLib.ProbabilityTheory.rggSubgraphCountFinite_eq_of_isFiniteMeasure`, `PaperLib.ProbabilityTheory.rggSubgraphCountFinite_window_toMeasure`, `PaperLib.ProbabilityTheory.rggSubgraphCountFinite_le_measureReal_pow`, `PaperLib.ProbabilityTheory.measurable_rggSubgraphCountFinite`: mass bounds and Giry measurability on second-countable Borel metric spaces.
- `PaperLib.ProbabilityTheory.measurable_rggSubgraphNormalizedFinite`, `PaperLib.ProbabilityTheory.integral_rggSubgraphNormalizedFinite_eq_zero`, `PaperLib.ProbabilityTheory.variance_rggSubgraphNormalizedFinite_eq_one`, `PaperLib.ProbabilityTheory.hasLaw_window_toMeasure_poissonConfigMeasure`, `PaperLib.ProbabilityTheory.rggSubgraphNormalized_window_eq_comp_finite`: standardization and exact Poisson window law transfer.
- `PaperLib.ProbabilityTheory.integrable_add_two_pow_poissonMeasure`, `PaperLib.ProbabilityTheory.integrable_measureReal_univ_add_two_pow_poissonLaw`, `PaperLib.ProbabilityTheory.inPoissonSobolev_rggSubgraphCountFinite`, `PaperLib.ProbabilityTheory.inPoissonSobolev_rggSubgraphNormalizedFinite`, `PaperLib.ProbabilityTheory.poissonSecondOrderENN_rggSubgraphCountFinite_ne_top`, `PaperLib.ProbabilityTheory.poissonSecondOrderENN_rggSubgraphNormalizedFinite_ne_top`: polynomial Poisson moments, `InPoissonSobolev` membership, and finiteness of `A₁ENN..A₅ENN` for finite intensities under standard Lean axioms.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Scheduled Marked Poisson Cluster Processes and Multi-Slot Shot-Noise Calculus

`PaperLib.Probability.StochasticGeometry.ScheduledMarkedCluster` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/ScheduledMarkedCluster.lean) · 22 public theorems · 5 definitions · 956 lines

This module develops multi-slot i.i.d. kernel marking for Poisson point processes, Campbell first-moment and Kingman Laplace-functional disintegrations for additive multi-slot cluster shot-noise fields, Slivnyak–Palm reference-cluster shift identities, and concrete positive and negative witnesses on `ℝ` and `EuclideanSpace ℝ (Fin 3)`.

**Main declarations**

- `ProbabilityTheory.multiSlotMarkKernel`, `ProbabilityTheory.multiSlotMarkKernel_def`, `ProbabilityTheory.multiSlotMarkKernel_apply`, `ProbabilityTheory.lintegral_multiSlotMarkKernel_prod`, `ProbabilityTheory.integral_multiSlotMarkKernel_prod`: Markov kernel lifting a single-slot Markov kernel `κ : Kernel X M` to `L` independent and identically distributed mark coordinates `Fin L → M` via `TauCeti.MeasureTheory.iidBlockKernel`.
- `ProbabilityTheory.markedClusterIntensity`, `ProbabilityTheory.markedClusterIntensity_def`, `ProbabilityTheory.markedClusterLaw`, `ProbabilityTheory.markedClusterLaw_def`, `ProbabilityTheory.isPoissonRandomMeasure_markedClusterLaw`: semidirect-product intensity `Λ ⊗ₘ multiSlotMarkKernel κ L` on `X × (Fin L → M)` and its Poisson random measure law.
- `ProbabilityTheory.clusterSlotSum`, `ProbabilityTheory.clusterSlotSum_def`, `ProbabilityTheory.clusterSlotSum_apply`, `ProbabilityTheory.clusterShotNoise`, `ProbabilityTheory.clusterShotNoise_def`, `ProbabilityTheory.clusterShotNoise_apply`, `ProbabilityTheory.integral_clusterShotNoise`, `ProbabilityTheory.laplace_clusterShotNoise`, `ProbabilityTheory.markedClusterLaw_zero_intensity`, `ProbabilityTheory.clusterShotNoise_ae_eq_zero_of_zero_intensity`, `ProbabilityTheory.integral_clusterShotNoise_zero_intensity`, `ProbabilityTheory.laplace_clusterShotNoise_zero_intensity`: Campbell first-moment identity, Kingman Laplace functional disintegration, and zero-intensity limits for additive multi-slot cluster shot noise.
- `ProbabilityTheory.lintegral_map_addDirac_zero`, `ProbabilityTheory.lintegral_palm_homogeneous_volume_zero`: Slivnyak–Palm reference-cluster insertion at `0` for general Poisson random measures and homogeneous Lebesgue Poisson processes.
- `ProbabilityTheory.scheduledClusterExponentialWitness_real`, `ProbabilityTheory.scheduledClusterZeroIntensityWitness_euclidean`: concrete positive and negative witnesses on `ℝ` and `EuclideanSpace ℝ (Fin 3)`.

**Literature-linked results**

- *theorem, close match* — Campbell first-moment, Kingman Laplace-functional disintegration, and Slivnyak-Palm shift identities for cluster shot-noise fields. (22 declarations; Klüppelberg & Mikosch 1995; Daley & Vere-Jones 2007)

**Sources**: [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Haenggi 2012](https://doi.org/10.1017/cbo9781139043816), *Stochastic Geometry for Wireless Networks*; [Klüppelberg & Mikosch 1995](https://doi.org/10.2307/3318683), *Explosive Poisson Shot Noise Processes with Applications to Risk Reserves*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*


### Spherical Caps, Hausdorff Regularity, Polar Slices, and Radial Generator Intertwining

`PaperLib.Probability.StochasticGeometry.SphericalCap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/SphericalCap.lean) · 98 public theorems · 12 definitions · 1,483 lines

Flags: 4 formalization caveats

Develops intrinsic geometry, probability kernels, polar-slice disintegration, and Markov generator intertwining of closed spherical caps on `RoundSphere n = S^{n+1} ⊂ ℝ^{n+2}` (`n : ℕ`). All proofs use standard Lean axioms.

**Main declarations**

- `PaperLib.ProbabilityTheory.RoundSphere`, `PaperLib.ProbabilityTheory.sphereNorthPole`, `PaperLib.ProbabilityTheory.sphereSouthPole`, `PaperLib.ProbabilityTheory.sphereGeodesicDist`, `PaperLib.ProbabilityTheory.sphericalCap`, `PaperLib.ProbabilityTheory.sphereClosedCapCompact`, `PaperLib.ProbabilityTheory.sphericalCapMeasure`, `PaperLib.ProbabilityTheory.sphericalCapKernel`, `PaperLib.ProbabilityTheory.sphereUnitNormal`, `PaperLib.ProbabilityTheory.sinPowIntegral`, `PaperLib.ProbabilityTheory.sphericalCapDrift`.
- `PaperLib.ProbabilityTheory.sSup_image_sphereGeodesicDist_sphericalCap`, `PaperLib.ProbabilityTheory.strictMonoOn_sphericalCap`, `PaperLib.ProbabilityTheory.injOn_sphericalCap`, `PaperLib.ProbabilityTheory.injOn_sphereClosedCapCompact`, `PaperLib.ProbabilityTheory.lipschitzWith_sphereClosedCapCompact`, `PaperLib.ProbabilityTheory.dist_sphereClosedCapCompact_le`.
- `PaperLib.ProbabilityTheory.integrable_inner_uniformSphereMeasure_iff`, `PaperLib.ProbabilityTheory.integral_inner_uniformSphereMeasure`, `PaperLib.ProbabilityTheory.map_sphereGeodesicDist_uniformSphereMeasure`, `PaperLib.ProbabilityTheory.uniformSphereMeasure_real_sphericalCap`, `PaperLib.ProbabilityTheory.integral_inner_sphericalCapMeasure`, `PaperLib.ProbabilityTheory.integral_sphereGeodesicDist_sphericalCapMeasure`.
- `PaperLib.ProbabilityTheory.integrable_fullCouplingDrift_sphericalCapMeasure`, `PaperLib.ProbabilityTheory.integral_fullCouplingDrift_sphericalCapMeasure`, `PaperLib.ProbabilityTheory.integral_fullCouplingDrift_sphericalCapMeasure_zero_ne`, `PaperLib.ProbabilityTheory.hasDerivAt_integral_inner_sphericalCapMeasure`, `PaperLib.ProbabilityTheory.hasDerivAt_deriv_integral_inner_sphericalCapMeasure`, and `PaperLib.ProbabilityTheory.sphericalCapDrift_mul_deriv_add_deriv_deriv_eq_integral_laplaceBeltrami` (radial generator intertwining).

**Literature-linked results**

- *theorem, close match* — Establishes Hausdorff continuity, orthogonal equivariance, polar-slice disintegration of spherical-cap measures, boundary drift asymptotics, and the exact intertwining relation between the spherical Laplace–Beltrami operator and the radial spherical-cap diffusion generator. (98 declarations; Coulibaly-Pasquier & Miclo 2021; Rogers & Pitman 1981; Kendall 1986)

**Sources**: [Hsu 2002](https://doi.org/10.1090/gsm/038), *Stochastic Analysis on Manifolds*; [Chavel 1984](https://doi.org/10.1016/s0079-8169(08)x6051-9), *Eigenvalues in Riemannian Geometry*; [Coulibaly-Pasquier & Miclo 2021](https://doi.org/10.24033/msmf.479), *On the evolution by duality of domains on manifolds*; [Rogers & Pitman 1981](https://doi.org/10.1214/aop/1176994363), *Markov Functions*; [Kendall 1986](https://doi.org/10.1080/17442508608833419), *Nonnegative ricci curvature and the brownian coupling property*


### Stopping Sets, Stopped σ-Algebras, and Outer Dyadic Approximation

`PaperLib.Probability.StochasticGeometry.StoppingSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/StoppingSet/Basic.lean) · 54 public theorems · 12 definitions · 1,145 lines

Flags: 1 formalization caveat

This module develops the foundational σ-algebra and outer dyadic approximation infrastructure for stopping sets of random measures and Poisson random measures (S. Zuyev 1999; F. Baccelli and B. Błaszczyszyn 2009, §1.5) under standard Lean axioms:

- **Restriction and stopped σ-algebras**: `ProbabilityTheory.restrictMeasureAlgebra`, `ProbabilityTheory.IsCountableStoppingSet`, `ProbabilityTheory.stoppedMeasureAlgebra`, `ProbabilityTheory.IsCompactStoppingSet`, `ProbabilityTheory.stoppedCompactMeasureAlgebra`, and the locally finite restriction `ProbabilityTheory.stoppedCompactLFMeasureAlgebra`.
- **Countable-range strong Markov property**: `IsPoissonRandomMeasure.lintegral_expNeg_restrict_compl_of_countableStoppingSet` decomposes `N ⁻¹' A` over `{ν | W ν = K}` via restriction independence and the Laplace functional.
- **Outer dyadic approximation on `EuclideanSpace ℝ (Fin d)`**: `ProbabilityTheory.dyadicApprox` takes values in `ProbabilityTheory.dyadicFamilyStar`, decreases monotonically to `W`, stays a countable stopping set, coarsens `stoppedCompactMeasureAlgebra W`, and yields `stoppedCompactLFMeasureAlgebra`-measurability of `ν ↦ ν.1.restrict (W ν.1)`.

**Public declarations** (extracted from source; the module docstring lists none)

`restrictMeasureAlgebra`, `restrictMeasureAlgebra_def`, `measurableSet_restrictMeasureAlgebra_iff`, `measurable_restrict_of_measurableSet`, `measurable_restrict_restrictMeasureAlgebra`, `restrictMeasureAlgebra_le`, `restrictMeasureAlgebra_mono`, `mem_iff_of_measurableSet_restrictMeasureAlgebra`, `IsPoissonRandomMeasure.indep_comap_restrictMeasureAlgebra_restrict_compl`, `IsPoissonRandomMeasure.measure_inter_preimage_eq_mul_of_restrictMeasureAlgebra`, `IsPoissonRandomMeasure.setLIntegral_preimage_restrict_compl`, `IsCountableStoppingSet`, `isCountableStoppingSet_iff`, `IsCountableStoppingSet.countable`, `IsCountableStoppingSet.measurableSet`, `IsCountableStoppingSet.mem_range`, `IsCountableStoppingSet.measurableSet_eq`, `stoppedMeasureAlgebra`, `stoppedMeasureAlgebra_def`, `IsCountableStoppingSet.measurableSet_stoppedMeasureAlgebra_iff`, `IsCountableStoppingSet.stoppedMeasureAlgebra_le`, `IsCountableStoppingSet.measurableSet_eq_stoppedMeasureAlgebra`, `IsPoissonRandomMeasure.lintegral_expNeg_restrict_compl_of_countableStoppingSet`, `IsCompactStoppingSet`, `isCompactStoppingSet_iff`, `IsCompactStoppingSet.isCompact`, `IsCompactStoppingSet.measurableSet_subset`, `stoppedCompactMeasureAlgebra`, `stoppedCompactMeasureAlgebra_def`, `IsCompactStoppingSet.measurableSet_stoppedCompactMeasureAlgebra_iff`, `IsCompactStoppingSet.measurableSet_subset_stoppedCompactMeasureAlgebra`, `IsCompactStoppingSet.stoppedCompactMeasureAlgebra_le`, `stoppedCompactLFMeasureAlgebra`, `stoppedCompactLFMeasureAlgebra_def`, `IsCompactStoppingSet.measurableSet_stoppedCompactLFMeasureAlgebra_iff`, `IsCompactStoppingSet.comap_val_le_stoppedCompactLFMeasureAlgebra`, `IsCompactStoppingSet.stoppedCompactLFMeasureAlgebra_le`, `toLocallyFiniteMeasure`, `toLocallyFiniteMeasure_coe_of_isFiniteMeasureOnCompacts`, `measurableSet_isFiniteMeasureOnCompacts` …

**Literature-linked results**

- *theorem, close match* — Measurability, nesting properties, and outer dyadic approximation theorems for compact stopping sets. (54 declarations; Daley & Vere-Jones 2007; Chiu, Stoyan, Kendall & Mecke 2013)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*


### Zuyev's Strong Markov Property for Compact and Marked Stopping Sets

`PaperLib.Probability.StochasticGeometry.StoppingSet.StrongMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/StoppingSet/StrongMarkov.lean) · 20 public theorems · 5 definitions · 1,285 lines

Flags: 2 formalization caveats

This module builds on `PaperLib.Probability.StochasticGeometry.StoppingSet.Basic` to prove Zuyev's strong Markov property for compact stopping sets of Poisson random measures on `EuclideanSpace ℝ (Fin d)` (S. Zuyev 1999; F. Baccelli and B. Błaszczyszyn 2009, §1.5), marked-space cylinder extensions (including locally finite `stoppedCompactLFMeasureAlgebra` forms), concrete stopping-set families, and a nontrivial `poissonLaw` witness under standard Lean axioms:

- **Zuyev's strong Markov property**: `IsPoissonRandomMeasure.lintegral_expNeg_restrict_compl_of_compactStoppingSet`, its Bochner set-integral form, its `condExp` forms (`ENNReal.expNeg` and real `Integrable` `Real.exp` forms), and almost-sure local finiteness for locally finite intensities.
- **Marked-space cylinder strong Markov property**: `MeasureTheory.Measure.map_fst_restrict_prod_univ`, `IsPoissonRandomMeasure.lintegral_expNeg_restrict_compl_fst_of_compactStoppingSet`, its `condExp` form, and the locally finite `stoppedCompactLFMeasureAlgebra` variants (`lintegral_expNeg_lf_fst_of_compactStoppingSet`, `condExp_expNeg_lf_fst_of_compactStoppingSet`).
- **Concrete stopping sets and Poisson witness**: `ProbabilityTheory.constBallStoppingSet`, `ProbabilityTheory.shellHitBall`, `ProbabilityTheory.firstHitBall` (on locally finite measures), and `ProbabilityTheory.exists_poisson_shellHitBall_nontrivial`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsPoissonRandomMeasure.lintegral_expNeg_restrict_compl_of_compactStoppingSet`, `IsPoissonRandomMeasure.setIntegral_expNeg_restrict_compl_of_compactStoppingSet`, `IsPoissonRandomMeasure.condExp_expNeg_restrict_compl_of_compactStoppingSet`, `IsPoissonRandomMeasure.condExp_exp_neg_restrict_compl_of_compactStoppingSet`, `IsPoissonRandomMeasure.ae_isFiniteMeasureOnCompacts`, `map_fst_restrict_prod_univ`, `IsPoissonRandomMeasure.lintegral_expNeg_restrict_compl_fst_of_compactStoppingSet`, `IsPoissonRandomMeasure.condExp_expNeg_restrict_compl_fst_of_compactStoppingSet`, `IsPoissonRandomMeasure.lintegral_expNeg_lf_fst_of_compactStoppingSet`, `IsPoissonRandomMeasure.condExp_expNeg_lf_fst_of_compactStoppingSet`, `constBallStoppingSet`, `constBallStoppingSet_def`, `constBallStoppingSet_apply`, `isCompactStoppingSet_constBall`, `shellHitIndex`, `shellHitBall`, `shellHitBall_def`, `shellHitIndex_le_iff`, `isCompactStoppingSet_shellHitBall`, `firstHitRadius`, `firstHitRadius_def`, `firstHitBall`, `firstHitBall_def`, `isCompactStoppingSetLF_firstHitBall`, `exists_poisson_shellHitBall_nontrivial`

**Literature-linked results**

- *theorem, close match* — Zuyev's strong Markov Laplace conditional-expectation property for compact and marked stopping sets. (20 declarations; Daley & Vere-Jones 2007; Haenggi 2012)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Haenggi 2012](https://doi.org/10.1017/cbo9781139043816), *Stochastic Geometry for Wireless Networks*


### Directional Width, Minimum Width, and the High-Dimensional Poisson–Voronoi Width Conjecture

`PaperLib.Probability.StochasticGeometry.TypicalVoronoiWidth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/TypicalVoronoiWidth.lean) · 24 public theorems · 3 definitions · 720 lines

Flags: states conjecture(s)

This module defines the directional width and minimum width (thickness) functionals on subsets of real inner product spaces, establishes their monotonicity, nonnegativity, diameter bounds, positive dilation equivariance, exact evaluations on open and closed metric balls, and a concrete one-dimensional three-site Voronoi cell width evaluation, and states the open high-dimensional concentration conjecture (`ProbabilityTheory.PoissonVoronoiWidthConjecture`) for the normalized minimum width of the typical Euclidean Poisson–Voronoi cell under standard Lean axioms.

**Main declarations**

- `Metric.directionalWidth`, `Metric.minimumWidth`: directional width $w(u, A) = \sup_{a \in A} \langle u, a \rangle - \inf_{a \in A} \langle u, a \rangle$ and minimum width $\mathrm{width}(A) = \inf_{u \in S(0, 1)} w(u, A)$ on any real inner product space.
- `Metric.directionalWidth_nonneg`, `Metric.minimumWidth_nonneg`, `Metric.directionalWidth_mono`, `Metric.minimumWidth_mono`, `Metric.directionalWidth_le_diam`, `Metric.minimumWidth_le_diam`, `Metric.directionalWidth_smul_of_pos`, `Metric.minimumWidth_smul_of_pos`, `Metric.minimumWidth_ball`, `Metric.minimumWidth_closedBall`, `Metric.minimumWidth_voronoiCell_fin_one_three_sites`: basic properties, ball evaluations, and explicit one-dimensional three-site Voronoi cell width $(x + y) / 2$.
- `ProbabilityTheory.PoissonVoronoiWidthConjecture`, `ProbabilityTheory.poissonVoronoiWidth_limit_unique_and_nonneg`, `ProbabilityTheory.existsUnique_nonneg_of_poissonVoronoiWidthConjecture`: high-dimensional convergence-in-probability conjecture of Irlbeck, Kabluchko, and Müller (2025) for the minimum width of the typical Poisson–Voronoi cell, together with unconditional uniqueness and nonnegativity of any limiting constant.

**Literature-linked results**

- *conjecture, exact match* — Open high-dimensional concentration conjecture for the normalized minimum width of the typical Euclidean Poisson-Voronoi cell. (1 declaration; Calka & Schreiber 2005; Hug, Reitzner & Schneider 2004; Muche 2010)
- *theorem, close match* — Monotonicity, diameter bounds, dilation equivariance, ball evaluations, one-dimensional three-site Voronoi width, and uniqueness of the conjectured limit. (24 declarations; Calka 2003; Muche 2010; Hug, Reitzner & Schneider 2004)

**Sources**: [Møller 1994](https://doi.org/10.1007/978-1-4612-2652-9), *Lectures on Random Voronoi Tessellations*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Calka & Schreiber 2005](https://doi.org/10.1214/009117905000000134), *Limit theorems for the typical Poisson–Voronoi cell and the Crofton cell with a large inradius*; [Hug, Reitzner & Schneider 2004](https://doi.org/10.1017/s0001867800013057), *Large Poisson-Voronoi cells and Crofton cells*; [Muche 2010](https://doi.org/10.1017/s0001867800003906), *Contact and Chord Length Distribution Functions of the Poisson-Voronoi Tessellation in High Dimensions*; [Calka 2003](https://doi.org/10.1017/s0001867800012623), *An explicit expression for the distribution of the number of sides of the typical Poisson-Voronoi cell*


### Unit-Square Disk Areas, Translation Invariance, and Near-Diagonal Concentration

`PaperLib.Probability.StochasticGeometry.UnitSquareGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/UnitSquareGeometry.lean) · 78 public theorems · 7 definitions · 1,472 lines

Planar random geometric graphs on `[-1/2, 1/2]^2 ⊂ EuclideanSpace ℝ (Fin 2)` (`uniformSquareMeasure 1`), bridged by translation isometry to `[0, 1]^2`.

**Main declarations**

- **Carriers & isometry**: `centeredUnitSquare`, `standardUnitSquare`, `standardUnitSquareMeasure`, `unitSquareShiftEquiv`, `measurePreserving_unitSquareShiftEquiv`, `map_geometricGraph_standardUnitSquareMeasure_eq`, `unitSquareSample`, `unitSquareDiskArea`, `unitSquareLinkProb`.
- **Disk-area bounds & homothety**: `unitSquareDiskArea_le_pi_mul_sq`, `quarter_pi_mul_min_sq_le_unitSquareDiskArea`, `div_six_unitSquareLinkProb_le_unitSquareDiskArea`, `unitSquareDiskArea_le_six_mul_unitSquareLinkProb`, `unitSquareDiskArea_eq_pi_mul_sq_of_interior`, `unitSquareDiskArea_le_of_edge_strip`, `unitSquareDiskArea_le_of_corner`, `unitSquareDiskArea_le_five_div_sixteen_pi_mul_sq_of_corner`, `interior_sq_mul_pi_mul_sq_le_unitSquareLinkProb`, `unitSquareLinkProb_le_one_sub_div_six_mul_pi_mul_sq`, `unitSquareDiskArea_second_moment_ge`, `one_add_mul_sq_unitSquareLinkProb_le_integral_sq`, `sq_unitSquareLinkProb_lt_integral_sq`, `unitSquareDiskArea_ge_sq_div_sqrt_two`, `tendsto_unitSquareLinkProb_one_of_near_diagonal`, `unitSquareLinkProb_half_mem_Ioo`.
- **Boundary laws & moments**: `measurable_geometricGraph`, `measurable_comp_geometricGraph`, `integrable_comp_geometricGraph`, `ae_injective_unitSquareSample`, `ae_geometricGraph_eq_bot_of_nonpos`, `ae_geometricGraph_eq_top_of_sqrt_two_le`, `unitSquareSample_real_adj`, `integral_comp_degree_unitSquareSample`, `integral_descFactorial_degree_unitSquareSample`, `integral_degree_unitSquareSample`, `integral_card_edgeFinset_unitSquareSample`, `integral_averageDegree_unitSquareSample`, `integral_sum_degree_sq_unitSquareSample`, `integral_sum_degree_cube_unitSquareSample`.
- **Extremal-degree concentration**: `measureReal_minDegree_le_one_sub_mul_unitSquareSample`, `measureReal_maxDegree_ge_one_add_mul_unitSquareSample`, `tendsto_pow_mul_measureReal_minDegree_lt_div_twelve`, `tendsto_pow_mul_measureReal_minDegree_eq_zero`, `tendsto_measureReal_one_le_minDegree`, `tendsto_pow_mul_measureReal_minDegree_lt_of_near_diagonal`, `tendsto_integral_maxDegree_div_averageDegree_of_near_diagonal`, `tendsto_integral_minDegree_div_averageDegree_of_near_diagonal`, `tendsto_integral_max_add_min_div_two_averageDegree_of_near_diagonal`.

**Literature-linked results**

- *theorem, close match* — Exact disk-intersection area estimates, translation invariance, and near-diagonal link probability concentration. (78 declarations; Penrose 1999; Gilbert 1961)

**Sources**: [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Penrose 1999](https://doi.org/10.1002/(sici)1098-2418(199909)15:2<145::aid-rsa2>3.0.co;2-g), *On k-connectivity for a geometric random graph*; [Gilbert 1961](https://doi.org/10.1137/0109045), *Random Plane Networks*


### Planar Voronoi Cell Area, Ridge Length, SSI Disc Bounds, and Sector Dissection

`PaperLib.Probability.StochasticGeometry.VoronoiArea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/VoronoiArea.lean) · 27 public theorems · 11 definitions · 1,135 lines

This module develops area, ridge-length, separation-disc, and sector-dissection theory for planar Voronoi cells on `EuclideanSpace ℝ (Fin 2)`:

- **Ridge length and finiteness (`Metric.voronoiRidgeLength`)**: the one-dimensional Hausdorff length $\mathcal{H}^1(V(x \mid S) \cap V(y \mid S))$ of a shared planar Voronoi boundary ridge, nonnegativity, symmetry, compactness and boundedness helpers (`Metric.isCompact_voronoiCell_of_isBounded`, `Metric.isBounded_inter_voronoiCell_left`), isometric identification of a shared ridge with a compact subset of $\mathbb{R}$, and finiteness (`Metric.hausdorffMeasure_one_voronoiCell_inter_lt_top`).
- **Hard-core separation disc containment and strict area bound**: closed ball containment in open and closed Voronoi cells under $2r < d(x, z)$ (`Metric.closedBall_subset_openVoronoiCell_of_two_mul_lt_dist`, `Metric.closedBall_subset_voronoiCell_of_two_mul_lt_dist`), and the strict area lower bound $\pi r^2 < \mathrm{vol}(V(x \mid S))$ for finite bounded cells (`Metric.pi_mul_sq_lt_volumeReal_voronoiCell_of_ssi`).
- **Voronoi sectors and area dissection (`Metric.voronoiSector`)**: triangular sectors radiating from $x$ to shared ridges $V(x \mid S) \cap V(z \mid S)$, exact sector area $\mathrm{vol}(T(x, z \mid S)) = \frac{1}{4}\ell(x, z \mid S)\,d(x, z)$ via an adapted orthonormal frame and Tonelli integration (`Metric.volumeReal_voronoiSector_eq_quarter_ridge_mul_dist`), finite-bounded cell sector union (`Metric.voronoiCell_eq_biUnion_voronoiSector_of_isBounded`), Lebesgue-null pairwise sector overlaps (`Metric.volume_inter_voronoiSector_eq_zero`), and the planar Voronoi cell area summation formula (`Metric.volumeReal_voronoiCell_eq_sum_quarter_ridge_mul_dist`).
- **Domain-authentic planar witnesses**: the bounded five-site unit-cross cell $[-1/2, 1/2]^2$ around $0$ with area $1$ and four unit-length ridges, and the unbounded two-site half-plane cell for $\{0, (1, 0)\}$.

**Main declarations**

- `Metric.voronoiRidgeLength`, `Metric.voronoiRidgeLength_def`, `Metric.voronoiRidgeLength_nonneg`, `Metric.voronoiRidgeLength_comm`, `Metric.isCompact_voronoiCell_of_isBounded`, `Metric.isBounded_inter_voronoiCell_left`, `Metric.hausdorffMeasure_one_voronoiCell_inter_lt_top`.
- `Metric.closedBall_subset_openVoronoiCell_of_two_mul_lt_dist`, `Metric.closedBall_subset_voronoiCell_of_two_mul_lt_dist`, `Metric.pi_mul_sq_lt_volumeReal_voronoiCell_of_ssi`.
- `Metric.voronoiSector`, `Metric.voronoiSector_def`, `Metric.mem_voronoiSector_iff`, `Metric.volumeReal_voronoiSector_eq_quarter_ridge_mul_dist`, `Metric.voronoiCell_eq_biUnion_voronoiSector_of_isBounded`, `Metric.volume_inter_voronoiSector_eq_zero`, `Metric.volumeReal_voronoiCell_eq_sum_quarter_ridge_mul_dist`.
- `Metric.voronoiCrossWitness`, `Metric.voronoiHalfPlaneWitness`, and their explicit area, ridge-length, boundedness, and unboundedness theorems.

**Literature-linked results**

- *theorem, close match* — One-dimensional Hausdorff finiteness of ridges, hard-core disc area lower bounds, and exact sector area dissection. (27 declarations; Calka 2003; Muche & Stoyan 1992; Járai-Szabó & Néda 2007)

**Sources**: [Møller 1994](https://doi.org/10.1007/978-1-4612-2652-9), *Lectures on Random Voronoi Tessellations*; [Chiu, Stoyan, Kendall & Mecke 2013](https://doi.org/10.1002/9781118658222), *Stochastic Geometry and its Applications*; [Calka 2003](https://doi.org/10.1017/s0001867800012623), *An explicit expression for the distribution of the number of sides of the typical Poisson-Voronoi cell*; [Muche & Stoyan 1992](https://doi.org/10.1017/s0021900200043229), *Contact and chord length distributions of the Poisson Voronoi tessellation*; [Járai-Szabó & Néda 2007](https://doi.org/10.1016/j.physa.2007.07.063), *On the size distribution of Poisson Voronoi cells*


### Metric Voronoi Tessellations, Delaunay Pairs, and Inner-Product Half-Space Convexity

`PaperLib.Probability.StochasticGeometry.VoronoiTessellation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGeometry/VoronoiTessellation.lean) · 76 public theorems · 5 definitions · 722 lines

This module develops closed and open Voronoi cells, Delaunay site pairs, empty-ball and infimal distance characterizations, space-covering theorems, isometric equivariance, and real inner-product bisector half-space convexity:

- **Voronoi cells and Delaunay pairs (`Metric.voronoiCell`, `Metric.openVoronoiCell`, `Metric.IsDelaunayPair`)**: defined for an arbitrary site subset $S \subseteq X$ of a pseudometric space $X$, together with membership, self-membership, empty/singleton/insert identities, antitonicity in the site set, and union-to-intersection laws.
- **Metric structure, empty-ball duality, and space covering**: closedness of every closed Voronoi cell (`Metric.isClosed_voronoiCell`), openness of open Voronoi cells when $S \setminus \{x\}$ or $S$ is finite (`Metric.isOpen_openVoronoiCell_of_finite_diff`, `Metric.isOpen_openVoronoiCell_of_finite`), pairwise disjointness of open Voronoi cells at distinct sites (`Metric.disjoint_openVoronoiCell`), empty-open-ball duality (`Metric.mem_voronoiCell_iff_disjoint_ball`), closed-ball intersection characterization of open Voronoi cells (`Metric.mem_openVoronoiCell_iff_subset_singleton`, `Metric.mem_openVoronoiCell_iff_inter_closedBall_eq_singleton`), infimal extended-distance and real-distance characterizations (`Metric.mem_voronoiCell_iff_edist_le_infEdist`, `Metric.edist_eq_infEdist_of_mem_voronoiCell`, `Metric.mem_voronoiCell_iff_edist_eq_infEdist`, `Metric.mem_voronoiCell_iff_dist_le_infDist`, `Metric.dist_eq_infDist_of_mem_voronoiCell`, `Metric.mem_voronoiCell_iff_dist_eq_infDist`), space-covering theorems for nonempty finite site sets and nonempty closed site sets in proper spaces (`Metric.iUnion_voronoiCell_of_finite`, `Metric.iUnion_voronoiCell_of_isClosed`), and empty-circum-ball Delaunay characterizations (`Metric.nonempty_inter_voronoiCell_iff_exists_disjoint_ball`, `Metric.isDelaunayPair_iff_exists_disjoint_ball`).
- **Isometric equivariance, bisector half-spaces, and convexity**: equivariance of closed and open Voronoi cells and Delaunay pairs under isometric equivalences (`Metric.voronoiCell_image_isometryEquiv`, `Metric.openVoronoiCell_image_isometryEquiv`, `Metric.isDelaunayPair_image_isometryEquiv_iff`) and vector translations (`Metric.voronoiCell_vadd`, `Metric.openVoronoiCell_vadd`, `Metric.isDelaunayPair_vadd_iff`), closed and open real inner-product bisector half-spaces (`Metric.bisectorHalfSpace`, `Metric.openBisectorHalfSpace`) with distance-comparison equivalences (`Metric.dist_le_dist_iff_mem_bisectorHalfSpace`, `Metric.dist_lt_dist_iff_two_mul_inner_lt`, `Metric.dist_lt_dist_iff_mem_openBisectorHalfSpace`), half-space intersection representations (`Metric.voronoiCell_eq_biInter_bisectorHalfSpace`, `Metric.openVoronoiCell_eq_biInter_openBisectorHalfSpace`), convexity of closed and open Voronoi cells (`Metric.convex_voronoiCell`, `Metric.convex_openVoronoiCell`), and explicit one-dimensional evaluations and separation witnesses on $\mathbb{R}$.

**Main declarations**

- `Metric.voronoiCell`: the closed Voronoi cell $\{y \in X : \forall z \in S,\; d(y, x) \le d(y, z)\}$ of $x \in X$ relative to $S \subseteq X$.
- `Metric.openVoronoiCell`: the open Voronoi cell $\{y \in X : \forall z \in S,\; z \ne x \to d(y, x) < d(y, z)\}$ of $x \in X$ relative to $S \subseteq X$.
- `Metric.IsDelaunayPair`: predicate asserting that two distinct sites $x, z \in S$ have overlapping closed Voronoi cells.
- `Metric.mem_voronoiCell_iff_disjoint_ball`, `Metric.mem_openVoronoiCell_iff_subset_singleton`: empty-ball characterizations of closed and open Voronoi cells.
- `Metric.mem_voronoiCell_iff_edist_le_infEdist`, `Metric.edist_eq_infEdist_of_mem_voronoiCell`, `Metric.mem_voronoiCell_iff_dist_eq_infDist`: infimal distance characterizations of closed Voronoi cells.
- `Metric.iUnion_voronoiCell_of_finite`, `Metric.iUnion_voronoiCell_of_isClosed`: space-covering theorems for Voronoi tessellations.
- `Metric.nonempty_inter_voronoiCell_iff_exists_disjoint_ball`, `Metric.isDelaunayPair_iff_exists_disjoint_ball`: empty-circum-ball Delaunay duality.
- `Metric.voronoiCell_image_isometryEquiv`, `Metric.openVoronoiCell_image_isometryEquiv`, `Metric.isDelaunayPair_image_isometryEquiv_iff`, `Metric.voronoiCell_vadd`, `Metric.openVoronoiCell_vadd`: isometric and translational equivariance.
- `Metric.bisectorHalfSpace`, `Metric.openBisectorHalfSpace`, `Metric.voronoiCell_eq_biInter_bisectorHalfSpace`, `Metric.openVoronoiCell_eq_biInter_openBisectorHalfSpace`, `Metric.convex_voronoiCell`, `Metric.convex_openVoronoiCell`: bisector half-spaces and convexity in real inner product spaces.

**Literature-linked results**

- *theorem, close match* — Intersection-of-half-spaces characterization, convexity, and Delaunay dual characterization of metric Voronoi cells. (76 declarations; Calka 2003; Lautensack & Zuyev 2008)

**Sources**: [Møller 1994](https://doi.org/10.1007/978-1-4612-2652-9), *Lectures on Random Voronoi Tessellations*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Calka 2003](https://doi.org/10.1017/s0001867800012623), *An explicit expression for the distribution of the number of sides of the typical Poisson-Voronoi cell*; [Lautensack & Zuyev 2008](https://doi.org/10.1239/aap/1222868179), *Random Laguerre tessellations*


