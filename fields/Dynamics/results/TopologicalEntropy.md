# Topological Entropy

Area `PaperLib.Dynamics.TopologicalEntropy` of DeepMind's PaperLib: 26 modules, 848 public theorems, 120 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmenableFoelner` | 16 | Shearer's Inequality and Følner Invariance of Dynamical Partition Entropy |
| `AmenableShiftEntropy` | 5 | Full-Shift Topological Entropy, Generator Theorem, and Maximal-Entropy Uniqueness |
| `AmenableVariational` | 4 | Variational Principle for Amenable Group Actions |
| `BowenCaratheodory` | 69 | Bowen–Pesin Carathéodory Entropy, Capacity Comparisons, and Pesin Coincidence |
| `BowenDimension` | 48 | Bowen Dimension Topological Entropy, Countable Stability, and Capacity Entropies |
| `CatMap` | 14 | Periodic-Point Cardinalities and Topological Entropy of Arnold's Hyperbolic Cat Map |
| `CirculantSpectral` | 13 | Spectral, Circulant DFT, and Torus-Measure Helpers for Algebraic Entropy |
| `CompanionVolume` | 6 | Companion-Matrix Real Spectral Splitting and Dynamical Box Volume Bound |
| `EntropyPairs` | 40 | Blanchard's Entropy Pairs and Binary-Cover Criteria |
| `GroupAction` | 72 | Topological Entropy of Group Actions and Independence Sets |
| `IterateProduct` | 37 | Iterate Power Law, Inversion Symmetry, Products, and Nonwandering Concentration |
| `LapEntropy` | 6 | Misiurewicz–Szlenk Theorem and Constant-Slope Piecewise Affine Entropy |
| `LawtonMahler` | 19 | Lawton's Theorem for Kronecker Specializations of Integer Laurent Polynomials |
| `MahlerEntropyLower` | 1 | Lind–Schmidt–Ward Lower Entropy Bound for Principal Algebraic Subshifts |
| `MahlerEntropyUpper` | 1 | Lind–Schmidt–Ward Upper Entropy Bound for Principal Algebraic Subshifts |
| `Metric` | 62 | Bowen Dynamical Metrics, Lipschitz Box-Dimension Bounds, and Expansive Entropy |
| `MetricMeanDimension` | 59 | Metric Mean Dimension, Coincidence Theorem, and Two-Sided Full Shifts |
| `Nonautonomous` | 54 | Non-Autonomous Topological Entropy |
| `OpenCover` | 86 | Adler–Konheim–McAndrew Open-Cover Topological Entropy and Bowen–Dinaburg Equivalence |
| `SarnakDisjointness` | 41 | Two-Sided Subshift Fekete Entropy, Squarefree Möbius Density, and Sarnak Disjointness |
| `SlowEntropy` | 63 | Slow Topological Entropy, Expansive Single-Scale Reduction, and Complexity Bridges |
| `SubshiftComplexity` | 20 | Group-Action Topological Entropy, Conjugacy Invariance, and Subshift Word Complexity |
| `SubshiftVariational` | 10 | Subshift Variational Principle, Intrinsic Ergodicity, and Ergodic Singularity |
| `Symbolic` | 51 | Symbolic Word Complexity, Subshift Entropy, and Topological Markov Shifts |
| `TentMap` | 37 | Bowen--Dinaburg Metric Entropy, Lipschitz Bounds, and the Tent Map |
| `VariationalPrinciple` | 14 | Variational Principle for Topological Entropy on Compact Hausdorff Spaces |

### Shearer's Inequality and Følner Invariance of Dynamical Partition Entropy

`PaperLib.Dynamics.TopologicalEntropy.AmenableFoelner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/AmenableFoelner.lean) · 16 public theorems · 2 definitions · 691 lines

Finite-tuple common refinements, product partitions, Shearer's entropy inequality, finite-block invariance, Følner convergence of amenable dynamical partition entropy, and sequential Følner extraction:

1. `Finpartition.infFin` and `Finpartition.piFin`: finite-tuple common refinements and product partitions with measurability, infimum, pullback, and group-refinement commutation laws.
2. `MeasureTheory.partitionEntropy_infFin_eq_sum` and `MeasureTheory.shearer_partitionEntropy_le`: telescoping chain rule and Shearer's inequality for finite measurable partitions on probability spaces.
3. `MeasureTheory.amenablePartitionEntropy_groupRefinement` and `MeasureTheory.tendsto_partitionEntropy_div_of_isFoelner`: finite-block invariance `h_μ(G, P^H) = h_μ(G, P)` when `1 ∈ H` and convergence `H_μ(P^{F n}) / |F n| → h_μ(G, P)` along any Følner sequence when `G` admits Følner sets.
4. `TauCeti.HasFoelnerSets.exists_isFoelner_seq`: extraction of an explicit sequential Følner sequence `F : ℕ → Finset G` on any countable group with Følner sets.

**Main declarations**

- `Finpartition.infFin`, `Finpartition.piFin`: finite-tuple common refinements and product partitions.
- `MeasureTheory.partitionEntropy_infFin_eq_sum`, `MeasureTheory.shearer_partitionEntropy_le`: chain rule and Shearer's inequality for finite measurable partitions.
- `MeasureTheory.amenablePartitionEntropy_groupRefinement`, `MeasureTheory.tendsto_partitionEntropy_div_of_isFoelner`: Følner invariance and convergence of amenable dynamical partition entropy.
- `TauCeti.HasFoelnerSets.exists_isFoelner_seq`: sequential Følner sequence extraction.

**Literature-linked results**

- *theorem, narrower than source* — Shearer entropy inequality bounding the partition entropy of a join over a family by fractional cover weights. (2 declarations; Chung, Graham, Frankl & Shearer 1986)
- *theorem, close match* — Existence of Følner sequences and convergence of normalized partition entropies along Følner sequences via Shearer subadditivity. (4 declarations; Moulin Ollagnier & Pinchon 1982)

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Chung, Graham, Frankl & Shearer 1986](https://doi.org/10.1016/0097-3165(86)90019-1), *Some intersection theorems for ordered sets and graphs*; [Moulin Ollagnier & Pinchon 1982](https://doi.org/10.4064/sm-72-2-151-159), *The variational principle*


### Full-Shift Topological Entropy, Generator Theorem, and Maximal-Entropy Uniqueness

`PaperLib.Dynamics.TopologicalEntropy.AmenableShiftEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/AmenableShiftEntropy.lean) · 5 public theorems · 1 definitions · 799 lines

This module equips generalized Bernoulli shifts `MulAction.BernoulliShift G K` (`K^G`) with their product topology, Hausdorff, compact, second-countable, Borel, continuous-action, and metrizability instances, and establishes the exact topological and Kolmogorov–Sinai entropy theory over countable amenable groups with finite discrete alphabets:

1. `Dynamics.actionCoverEntropy_bernoulliShift_eq_log_card`: exact open-cover topological entropy `h_top(G ↷ Ω_G(K)) = log |K|` along any Følner sequence of a countable group `G` over a finite nonempty discrete alphabet `K`.
2. `MulAction.BernoulliShift.amenableKSEntropy_eq_coordPartition`: finite-partition generator theorem showing `h_μ(G ↷ Ω_G(K)) = h_μ(G, coordPartition G P₀)` for every `G`-invariant Borel probability measure `μ` on `Ω_G(K)`.
3. `MulAction.BernoulliShift.amenableKSEntropy_le_log_card` and `MulAction.BernoulliShift.eq_uniformOn_of_amenableKSEntropy_eq_log_card`: sharp entropy upper bound `h_μ(G ↷ Ω_G(K)) ≤ log |K|` and uniqueness of the uniform Bernoulli product measure `measure G (uniformOn Set.univ)` among `G`-invariant probability measures of maximal entropy `log |K|`.

**Main definitions**

- `MulAction.BernoulliShift.instTopologicalSpace`, `MulAction.BernoulliShift.instT2Space`, `MulAction.BernoulliShift.instCompactSpace`, `MulAction.BernoulliShift.instSecondCountableTopology`, `MulAction.BernoulliShift.instBorelSpace`, `MulAction.BernoulliShift.instContinuousConstSMul`: product topological, Borel, and continuous shift-action instances on `MulAction.BernoulliShift G K`.

**Main results**

- `MulAction.BernoulliShift.metrizableSpace`: metrizability of `BernoulliShift G K` for countable `G` and finite discrete `K`.
- `Dynamics.actionCoverEntropy_bernoulliShift_eq_log_card`: exact open-cover topological entropy of generalized Bernoulli shifts over finite alphabets.
- `MulAction.BernoulliShift.amenableKSEntropy_eq_coordPartition`: coordinate-partition generator formula for arbitrary invariant probability measures on `BernoulliShift G K`.
- `MulAction.BernoulliShift.amenableKSEntropy_le_log_card`, `MulAction.BernoulliShift.eq_uniformOn_of_amenableKSEntropy_eq_log_card`: maximal-entropy bound and uniqueness of the uniform Bernoulli measure.

**Literature-linked results**

- *theorem, close match* — Topological cover entropy and amenable Kolmogorov–Sinai entropy of the full shift over a countable amenable group equal log |A|, uniquely attained at the uniform product measure. (5 declarations; Kerr & Li 2016)

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*


### Variational Principle for Amenable Group Actions

`PaperLib.Dynamics.TopologicalEntropy.AmenableVariational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/AmenableVariational.lean) · 4 public theorems · 0 definitions · 1,436 lines

Full Variational Principle (Goodwyn, Misiurewicz, Ollagnier–Pinchon, Kerr–Li) for continuous actions of discrete groups along Følner sequences on compact nonempty Borel metric spaces, including the infinite-entropy case `h_top(G ↷ X) = ⊤`.

**Main declarations**

- `MeasureTheory.amenablePartitionEntropy_piFin`: product scaling of amenable dynamical partition entropy on `(Fin m → X, ν^{⊗ m})`.
- `Dynamics.amenableKSEntropy_le_actionCoverEntropy`: Goodwyn upper variational bound `h_ν(G ↷ X) ≤ h_top(G ↷ X)` along Følner sequences on compact metric spaces.
- `Dynamics.exists_smulInvariantMeasure_amenableKSEntropy_ge_of_lt_actionCoverEntropy`: Misiurewicz–Ollagnier–Pinchon lower variational bound producing a `G`-invariant Borel probability measure `ν` with `ENNReal.ofReal α ≤ h_ν(G ↷ X)` whenever `α < h_top(G ↷ X)`.
- `Dynamics.variationalPrinciple_actionCoverEntropy_metric`: Amenable Variational Principle `h_top(G ↷ X) = ⨆ ν, h_ν(G ↷ X)` along Følner sequences on compact nonempty Borel metric spaces.

**Literature-linked results**

- *theorem, close match* — Variational principle for continuous actions of countable amenable groups on compact metric spaces, establishing both the Goodwyn upper bound and Misiurewicz-style invariant measure construction. (4 declarations; Moulin Ollagnier & Pinchon 1982)
- *theorem, broader than source* — General variational principle for group actions on compact metrizable spaces subsuming the countable amenable metric variational identity. (1 declaration; Kerr & Li 2011)

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Moulin Ollagnier & Pinchon 1982](https://doi.org/10.4064/sm-72-2-151-159), *The variational principle*; [Kerr & Li 2011](https://doi.org/10.1007/s00222-011-0324-9), *Entropy and the variational principle for actions of sofic groups*


### Bowen–Pesin Carathéodory Entropy, Capacity Comparisons, and Pesin Coincidence

`PaperLib.Dynamics.TopologicalEntropy.BowenCaratheodory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/BowenCaratheodory.lean) · 69 public theorems · 17 definitions · 1,213 lines

This module formalizes the Bowen–Pesin Carathéodory dimension structure for topological entropy on pseudometric spaces: the Bowen Carathéodory premeasure `m(Z, s, N, ε)`, outer-type measure `m(Z, s, ε)`, scale entropy `h^B_{top}(Z, f, ε)`, the Entropy Distribution Principle, fixed-horizon capacity premeasures and upper/lower capacity scale entropies, the open-cover Carathéodory and capacity entropies, Pesin's metric–open-cover diameter/Lebesgue-number comparison sandwiches, and Pesin's coincidence theorem identifying open-cover Carathéodory entropy, lower and upper capacity entropies, and Adler–Konheim–McAndrew cover entropy on compact forward-invariant subsets.

**Main declarations**

- `Dynamics.bowenCarathPremeasure`, `Dynamics.bowenCarathMeasure`, `Dynamics.bowenCarathScaleEntropy`: Bowen Carathéodory premeasure, measure, and scale entropy.
- `Dynamics.bowenCarathScaleEntropy_ge_of_measure_bowenBall_le`: Entropy Distribution Principle.
- `Dynamics.capCarathPremeasure`, `Dynamics.upperCapMeasure`, `Dynamics.lowerCapMeasure`, `Dynamics.upperCapScaleEntropy`, `Dynamics.lowerCapScaleEntropy`: fixed-horizon capacity premeasure, upper/lower capacity measures, and capacity scale entropies.
- `Dynamics.bowenCarathScaleEntropy_le_expGrowthSup_metricSpan`, `Dynamics.bowenCarathScaleEntropy_le_expGrowthSup_metricSep`, `Dynamics.expGrowthSup_metricSep_two_mul_le_upperCapScaleEntropy`, `Dynamics.expGrowthInf_metricSep_two_mul_le_lowerCapScaleEntropy`: comparisons with spanning and separated exponential growth rates.
- `Dynamics.openCoverCarathPremeasure`, `Dynamics.openCoverCarathMeasure`, `Dynamics.openCoverCarathEntropy`, `Dynamics.openCoverCapPremeasure`, `Dynamics.openCoverUpperCapMeasure`, `Dynamics.openCoverLowerCapMeasure`, `Dynamics.openCoverUpperCapEntropy`, `Dynamics.openCoverLowerCapEntropy`: open-cover Carathéodory and capacity dimension quantities.
- `Dynamics.bowenCarathScaleEntropy_le_openCoverCarathEntropy`, `Dynamics.openCoverCarathEntropy_le_bowenCarathScaleEntropy`, `Dynamics.upperCapScaleEntropy_le_openCoverUpperCapEntropy`, `Dynamics.openCoverUpperCapEntropy_le_upperCapScaleEntropy`, `Dynamics.lowerCapScaleEntropy_le_openCoverLowerCapEntropy`, `Dynamics.openCoverLowerCapEntropy_le_lowerCapScaleEntropy`: Pesin's diameter and Lebesgue-number sandwiches.
- `Dynamics.openCoverCarathEntropy_eq_akmCoverEntropy`, `Dynamics.openCoverLowerCapEntropy_eq_akmCoverEntropy`, `Dynamics.openCoverUpperCapEntropy_eq_akmCoverEntropy`, `Dynamics.openCoverCarathEntropy_eq_capEntropies`: Pesin's coincidence theorem on compact forward-invariant subsets.
- `Dynamics.bowenCarathScaleEntropy_id_eq_zero`, `Dynamics.bowenCarathScaleEntropy_oneSidedShift_bool_pos`: nontrivial zero and positive witnesses.

**Literature-linked results**

- *theorem, close match* — Monotonicity, critical-exponent jump behavior, mass-distribution lower bound on Bowen balls, and equivalence between metric and open-cover Carathéodory entropies on compact spaces. (6 declarations; Bowen 1973)
- *theorem, close match* — Coincidence of capacity Carathéodory scale entropies with metric spanning/separated exponential growth rates and Adler–Konheim–McAndrew open-cover entropies. (5 declarations; Pesin 1997)

**Sources**: [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Bowen 1973](https://doi.org/10.1090/s0002-9947-1973-0338317-x), *Topological entropy for noncompact sets*; [Pesin & Pitskel' 1984](https://doi.org/10.1007/bf01083692), *Topological pressure and the variational principle for noncompact sets*


### Bowen Dimension Topological Entropy, Countable Stability, and Capacity Entropies

`PaperLib.Dynamics.TopologicalEntropy.BowenDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/BowenDimension.lean) · 48 public theorems · 4 definitions · 856 lines

This module develops the scale-limit Bowen–Pesin dimension topological entropy `Dynamics.bowenTopEntropy`, lower capacity topological entropy `Dynamics.lowerCapTopEntropy`, and upper capacity topological entropy `Dynamics.upperCapTopEntropy` in `ℝ≥0∞` on pseudometric spaces, together with countable subadditivity and countable-union stability of Bowen dimension entropy, capacity sandwich inequalities and separated-set exponential growth formulas, quantitative separated-set extraction below `Dynamics.lowerCapTopEntropy`, Pesin's coincidence theorem identifying Bowen and capacity topological entropies with `(Dynamics.coverEntropy f K).toENNReal` on compact forward-invariant subsets `K` under continuous maps, and nontrivial separation witnesses on the one-sided full binary shift. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Dynamics.bowenTopEntropy`: scale-limit Bowen–Pesin dimension topological entropy in `ℝ≥0∞`.
- `Dynamics.lowerCapTopEntropy`: scale-limit lower capacity topological entropy in `ℝ≥0∞`.
- `Dynamics.upperCapTopEntropy`: scale-limit upper capacity topological entropy in `ℝ≥0∞`.
- `Dynamics.eventuallyFalseShiftSet`: forward-invariant countable dense subset of `ℕ → Bool` consisting of eventually-`false` sequences.

**Main results**

- `Dynamics.tendsto_bowenCarathScaleEntropy`, `Dynamics.tendsto_lowerCapScaleEntropy`, `Dynamics.tendsto_upperCapScaleEntropy`: right-hand limit convergence as `ε → 0⁺` (`𝓝[>] 0`).
- `Dynamics.bowenCarathPremeasure_iUnion_le`, `Dynamics.bowenCarathMeasure_iUnion_le`, `Dynamics.bowenCarathScaleEntropy_iUnion_eq_iSup`, `Dynamics.bowenTopEntropy_iUnion_eq_iSup`, `Dynamics.tendsto_bowenTopEntropy_iUnion_of_monotone`, `Dynamics.bowenTopEntropy_singleton_eq_zero`, `Dynamics.bowenTopEntropy_of_countable`, `Dynamics.bowenTopEntropy_of_finite`: countable subadditivity, countable-union stability, monotone exhaustion, and countable/finite-set vanishing.
- `Dynamics.bowenTopEntropy_le_lowerCapTopEntropy`, `Dynamics.lowerCapTopEntropy_le_upperCapTopEntropy`, `Dynamics.bowenTopEntropy_le_upperCapTopEntropy`, `Dynamics.lowerCapTopEntropy_eq_iSup_expGrowthInf_metricSep`, `Dynamics.upperCapTopEntropy_eq_iSup_expGrowthSup_metricSep`, `Dynamics.upperCapTopEntropy_eq_coverEntropy`, `Dynamics.lowerCapTopEntropy_eq_coverEntropyInf`, `Dynamics.lowerCapTopEntropy_eq_upperCapTopEntropy_of_mapsTo`, `Dynamics.exists_pos_forall_eventually_metricSepMaxcard_ge_of_lt_lowerCapTopEntropy`: capacity sandwich inequalities, separated-set characterizations, and quantitative separated-set extraction.
- `Dynamics.bowenTopEntropy_eq_coverEntropy`, `Dynamics.lowerCapTopEntropy_eq_coverEntropy`, `Dynamics.bowenTopEntropy_eq_lowerCapTopEntropy_of_isCompact`: Pesin–Bowen coincidence on compact forward-invariant subsets under continuous maps.
- `Dynamics.bowenTopEntropy_id_eq_zero`, `Dynamics.bowenTopEntropy_oneSidedShift_bool_pos`, `Dynamics.bowenTopEntropy_eventuallyFalseShiftSet_lt_lowerCapTopEntropy`: nontrivial zero, positive, and strict noncompact separation witnesses.

**Literature-linked results**

- *theorem, close match* — Countable union supremum formula for Bowen topological entropy, vanishing on countable sets, coincidence with classical topological entropy on compact sets, and strict gap on countable dense invariant subsets. (7 declarations; Bowen 1973)
- *theorem, close match* — Characterization of lower and upper capacity topological entropies via separated-set exponential growth rates and coincidence on forward-invariant compact sets. (5 declarations; Pesin & Pitskel' 1984)

**Sources**: [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Barreira & Pesin 2007](https://doi.org/10.1017/cbo9781107326026), *Nonuniform Hyperbolicity*; [Bowen 1973](https://doi.org/10.1090/s0002-9947-1973-0338317-x), *Topological entropy for noncompact sets*; [Pesin & Pitskel' 1984](https://doi.org/10.1007/bf01083692), *Topological pressure and the variational principle for noncompact sets*


### Periodic-Point Cardinalities and Topological Entropy of Arnold's Hyperbolic Cat Map

`PaperLib.Dynamics.TopologicalEntropy.CatMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/CatMap.lean) · 14 public theorems · 2 definitions · 518 lines

Exact periodic-point counting and Bowen–Dinaburg topological entropy of Arnold's hyperbolic cat automorphism $F_P : \mathbb{T}^2 \simeq_t \mathbb{T}^2$ on the two-dimensional Euclidean torus $\mathbb{T}^2 = \mathbb{R}^2 / \mathbb{Z}^2$ induced by $P = \bigl(\begin{smallmatrix} 2 & 1 \\ 1 & 1 \end{smallmatrix}\bigr) \in \mathrm{SL}_2(\mathbb{Z})$: exact fixed-point cardinality $\# \mathrm{Fix}(F_P^n) = |\det(I_2 - P^n)| = \lambda_+^n + \lambda_-^n - 2$ for every $n \ge 1$, exact topological entropy $h_{\mathrm{top}}(F_P, \mathbb{T}^2) = h_{\mathrm{top}}(F_P^{-1}, \mathbb{T}^2) = \log \lambda_+ = 2 \log \varphi > 0$, and coincidence with the upper and lower exponential growth rates of $\# \mathrm{Fix}(F_P^n)$.

**Main declarations**

- `Dynamics.catEigenvaluePos`, `Dynamics.catEigenvalueNeg`, `Dynamics.one_lt_catEigenvaluePos`, `Dynamics.catEigenvalueNeg_mem_Ioo`, `Dynamics.catEigenvalueNeg_eq_inv`.
- `Dynamics.finite_fixedPoints_catMap`, `Dynamics.ncard_fixedPoints_catMap`, `Dynamics.ncard_fixedPoints_catMap_real`.
- `Dynamics.coverEntropy_catMap`, `Dynamics.coverEntropy_catMap_symm`, `Dynamics.coverEntropy_catMap_eq_two_mul_log_goldenRatio`, `Dynamics.coverEntropy_catMap_pos`, `Dynamics.expGrowthSup_fixedPoints_catMap`, `Dynamics.expGrowthInf_fixedPoints_catMap`.

**Literature-linked results**

- *theorem, close match* — Topological entropy of Arnold cat map equals log((3 + sqrt 5)/2) = 2 log phi, matching the exponential growth rate of its periodic points. (7 declarations; Katok & Hasselblatt 1995)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*


### Spectral, Circulant DFT, and Torus-Measure Helpers for Algebraic Entropy

`PaperLib.Dynamics.TopologicalEntropy.CirculantSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/CirculantSpectral.lean) · 13 public theorems · 1 definitions · 959 lines

This module provides the shared linear-algebraic, discrete-Fourier, torus-volume, and monomial-shift infrastructure used in the proof of the Lind–Schmidt–Ward Mahler-measure entropy theorem (`PaperLib.Dynamics.TopologicalEntropy.MahlerEntropyUpper` and `PaperLib.Dynamics.TopologicalEntropy.MahlerEntropyLower`).

**Main declarations**

- `PaperLib.Dynamics.TopologicalEntropy.det_le_det_add_smul_one`, `PaperLib.Dynamics.TopologicalEntropy.det_mul_pow_le_det_fromBlocks`, `PaperLib.Dynamics.TopologicalEntropy.det_gram_eq_div_sq`: spectral, Schur-complement, and Weinstein–Aronszajn determinant inequalities.
- `PaperLib.Dynamics.TopologicalEntropy.circulantMat`, `PaperLib.Dynamics.TopologicalEntropy.det_circulant_mul_transpose_add_smul_one`: unitary DFT diagonalization of $(\mathbb{Z}/n\mathbb{Z})^d$-circulant convolution matrices.
- `PaperLib.Dynamics.TopologicalEntropy.volume_mk_image_eq`, `PaperLib.Dynamics.TopologicalEntropy.volume_ellipsoid_ge`: torus quotient volume preservation on $(-1/2, 1/2]^\iota$ and ellipsoid volume lower bound via `CFC.sqrt`.
- `PaperLib.Dynamics.TopologicalEntropy.tendsto_riemann_sum_torus`, `PaperLib.Dynamics.TopologicalEntropy.tendsto_log_norm_sq_add_eta`: torus Riemann-sum convergence and regularized log-modulus dominated convergence.
- `PaperLib.Dynamics.TopologicalEntropy.exists_nonneg_shift`, `PaperLib.Dynamics.TopologicalEntropy.principalSubgroup_uMonomial_mul`, `PaperLib.Dynamics.TopologicalEntropy.zdTopologicalEntropy_principalSubshift_uMonomial_mul`: reduction of principal algebraic subshifts to Laurent polynomials with nonnegative exponent support.

**Sources**: [Lind, Schmidt & Ward 1990](https://doi.org/10.1007/bf01231517), *Mahler measure and entropy for commuting automorphisms of compact groups*; [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*


### Companion-Matrix Real Spectral Splitting and Dynamical Box Volume Bound

`PaperLib.Dynamics.TopologicalEntropy.CompanionVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/CompanionVolume.lean) · 6 public theorems · 2 definitions · 838 lines

This module establishes the real spectral block-triangularization and Lebesgue volume bound needed for the one-dimensional covering lower bound in the proof of the Lind–Schmidt–Ward entropy formula (`PaperLib.Dynamics.TopologicalEntropy.MahlerEntropyLower`).

**Main results**

- `PaperLib.Dynamics.TopologicalEntropy.companionMat`: companion matrix of a real polynomial.
- `PaperLib.Dynamics.TopologicalEntropy.companionMat_charpoly`: the characteristic polynomial of the companion matrix of a monic degree-$r$ polynomial $P \in \mathbb{R}[X]$ ($r \ge 1$) equals $P$.
- `PaperLib.Dynamics.TopologicalEntropy.mahlerMeasure_int_eq_leadingCoeff_mul_prod_unstable`: $M(g) = |c_r| \prod_{|\lambda| > 1} |\lambda|$ for every nonzero $g \in \mathbb{Z}[X]$.
- `PaperLib.Dynamics.TopologicalEntropy.volume_companion_box_le`: the $r$-dimensional Lebesgue measure of the dynamical box $\{v \in \mathbb{R}^r : \max_{0 \le m < L} |(A^m v)_0| < \delta\}$ is at most $(2 \sqrt{r} \delta)^r / \bigl(\prod_{|\lambda| > 1} |\lambda|\bigr)^{L - r}$.

**Sources**: [Lind, Schmidt & Ward 1990](https://doi.org/10.1007/bf01231517), *Mahler measure and entropy for commuting automorphisms of compact groups*; [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*


### Blanchard's Entropy Pairs and Binary-Cover Criteria

`PaperLib.Dynamics.TopologicalEntropy.EntropyPairs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/EntropyPairs.lean) · 40 public theorems · 3 definitions · 728 lines

This module formalizes Blanchard's (1993) topological entropy pairs for a self-map $T : X \to X$ on a topological space $X$, together with the closed reflexive symmetric entropy-pair relation, conjugacy invariance, zero-entropy collapse on $T_{2.5}$ spaces, binary-cover entropy criteria (upper bounds from covering word families and lower bounds from independent families), the symmetric-cylinder characterization of entropy pairs on two-sided subshifts over discrete alphabets, and full-shift / identity-map evaluations.

**Main declarations**

- `Dynamics.IsEntropyPair`, `Dynamics.entropyPairsRel`: Blanchard's entropy pairs and the associated binary relation $E(T) = \Delta_X \cup \{(x, y) \mid \text{IsEntropyPair } T\; x\; y\}$.
- `Dynamics.isClosed_entropyPairsRel`, `Dynamics.isEntropyPair_homeomorph_iff`, `Dynamics.mem_entropyPairsRel_map_of_homeomorph`, `Dynamics.mem_entropyPairsRel_homeomorph`, `Dynamics.entropyPairsRel_eq_diag_of_akmEntropy_le_zero`: topological closedness, symmetry, reflexivity, homeomorphism/conjugacy invariance, and zero-entropy diagonal collapse.
- `Dynamics.IsCoverRefinement.dynSetCover`, `Dynamics.IsCoverRefinement.akmCoverEntropy_le`, `Dynamics.akmCoverEntropy_pair_mono`: refinement monotonicity for dynamical covers and binary complement covers.
- `Dynamics.subcoverMincard_dynSetCover_pair_le_card_words`, `Dynamics.akmCoverEntropy_pair_eq_zero_of_tendsto_log_div`, `Dynamics.akmCoverEntropy_pair_eq_zero_of_disjoint_orbits`, `Dynamics.mul_log_two_le_akmCoverEntropy_pair_of_independent`, `Dynamics.akmCoverEntropy_pair_pos_of_independent`: binary-cover subcover upper bounds, subexponential/disjoint-orbit vanishing, and positive-entropy lower bounds from independent sets.
- `Dynamics.symmCylinder`, `Dynamics.isClopen_symmCylinder`, `Dynamics.symmCylinder_mem_nhds`, `Dynamics.exists_symmCylinder_subset_of_mem_nhds`, `Dynamics.isEntropyPair_restrictShift_iff`, `Dynamics.isEntropyPair_top_subshift_of_ne`, `Dynamics.entropyPairsRel_top_subshift_eq_univ`: symmetric cylinders in $\mathbb{Z}$-subshifts, cylinder characterization of entropy pairs, and evaluation on full shifts.
- `Dynamics.exists_isEntropyPair_top_subshift`, `Dynamics.isEntropyPair_top_subshift_bool_const`, `Dynamics.entropyPairsRel_id_eq_diag`, `Dynamics.entropyPairsRel_id_bool`, `Dynamics.not_isEntropyPair_id_bool`: non-degenerate positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Closedness outside the diagonal, topological conjugacy invariance, vanishing two-set cover entropy under subexponential word complexity, and full off-diagonal entropy-pair relation for the full shift. (7 declarations; Blanchard 1992)
- *theorem, close match* — Positive entropy of admissible two-set covers in the presence of positive-density combinatorial independence sets. (2 declarations; Kerr & Li 2016)

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Blanchard 1993](https://doi.org/10.24033/bsmf.2216), *A disjointness theorem involving topological entropy*; [Blanchard 1992](https://doi.org/10.1090/conm/135/1185082), *Fully positive topological entropy and topological mixing*


### Topological Entropy of Group Actions and Independence Sets

`PaperLib.Dynamics.TopologicalEntropy.GroupAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/GroupAction.lean) · 72 public theorems · 12 definitions · 1,225 lines

Action dynamical covers, Bowen dynamical metrics, open-cover and metric topological entropies along sequences `F : ℕ → Set G` against a reference measure `μ`, uniform-lattice entropy descent, Kerr–Li independence sets, and non-vacuity/sharpness witnesses.

**Main declarations**

- **Dynamical covers**: `Dynamics.actionDynSetCover`, `Dynamics.actionDynSetCover_singleton`, `Dynamics.coverPreimage_actionDynSetCover`, `Dynamics.subcoverMincard_actionDynSetCover_union_le`, `Dynamics.subcoverMincard_actionDynSetCover_mul_finset_le`, `Dynamics.actionDynSetCover_subgroup`, `Dynamics.subcoverMincard_actionDynSetCover_of_equivariant`, `Dynamics.IsOpenCover.actionDynSetCover_univ`.
- **Action Bowen metrics**: `Dynamics.actionBowenDist`, `Dynamics.actionBowenBall`, `Dynamics.IsActionSpanning`, `Dynamics.actionSpanMincard`, `Dynamics.IsActionSeparated`, `Dynamics.actionSepMaxcard`, `Dynamics.actionSpanMincard_le_actionSepMaxcard`, `Dynamics.actionSepMaxcard_le_actionSpanMincard_half`, `Dynamics.actionSpanMincard_le_subcoverMincard_balls`, `Dynamics.exists_pos_subcoverMincard_actionDynSetCover_le_actionSpanMincard`.
- **Entropy & lattice descent**: `Dynamics.foelnerExpGrowthSup`, `Dynamics.actionCoverEntropyOf`, `Dynamics.actionCoverEntropy`, `Dynamics.actionMetricEntropy`, `Dynamics.actionCoverEntropy_eq_actionMetricEntropy`, `Dynamics.actionCoverEntropy_univ_homeomorph`, `Dynamics.actionMetricEntropy_univ_homeomorph`, `Dynamics.actionCoverEntropy_le_mul_lattice`, `Dynamics.actionCoverEntropy_lattice_pos_of_pos`.
- **Independence sets & witnesses**: `Dynamics.IsIndependenceSet`, `Dynamics.IsIndependenceSet.mul_singleton`, `Dynamics.isIndependenceSet_iUnion_of_monotone`, `Dynamics.IsIndependenceSet.exists_orbit_realization`, `Dynamics.two_pow_card_le_subcoverMincard_of_isIndependenceSet`, `Dynamics.isIndependenceSet_and_actionCoverEntropy_pos_shift_bool`, `Dynamics.actionCoverEntropy_trivial_fin_two_and_not_isIndependenceSet`, `Dynamics.actionCoverEntropy_trivial_unit_Icc_eq_top`.

**Literature-linked results**

- *theorem, close match* — Subadditivity properties of dynamical covers, equivalence of open-cover and Bowen metric entropy for continuous amenable group actions on compact metric spaces, and finite-index subgroup scaling. (6 declarations; Moulin Ollagnier & Pinchon 1982)
- *theorem, close match* — Exponential subcover lower bounds from combinatorial independence sets and positive action entropy on full shifts. (3 declarations; Kerr & Li 2016)

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Moulin Ollagnier & Pinchon 1982](https://doi.org/10.4064/sm-72-2-151-159), *The variational principle*


### Iterate Power Law, Inversion Symmetry, Products, and Nonwandering Concentration

`PaperLib.Dynamics.TopologicalEntropy.IterateProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/IterateProduct.lean) · 37 public theorems · 1 definitions · 923 lines

Algebraic functoriality and concentration theory of Bowen--Dinaburg topological entropy (`Dynamics.coverEntropy` and `Dynamics.coverEntropyInf`) on uniform spaces: zero-iterate and finite-set vanishing, iterate power formulas and inversion symmetry for uniform equivalences, product entropy bounds and exact additivity, and Bowen's nonwandering concentration theorem $h_{\mathrm{top}}(T, X) = h_{\mathrm{top}}(T, \Omega(T))$ on compact uniform spaces.

**Main declarations**

- `ExpGrowth.Monotone.expGrowthSup_add_const`, `ExpGrowth.Monotone.expGrowthInf_add_const`, `Dynamics.coverEntropy_iterate_zero_of_totallyBounded`, `Dynamics.coverEntropy_of_finite`, `Dynamics.coverEntropy_iterate`, `Dynamics.coverEntropyInf_iterate`, `Dynamics.coverEntropy_iterate_of_uniformContinuousOn`, `Dynamics.coverEntropy_uniformEquiv_symm`, `Dynamics.coverEntropy_zpow_ne_zero`, `Dynamics.coverEntropy_zpow_of_totallyBounded`.
- `Dynamics.dynEntourage_prodMap_entourageProd`, `Dynamics.netMaxcard_mul_le_prod`, `Dynamics.coverMincard_prod_le_mul`, `Dynamics.le_coverEntropyInf_prod`, `Dynamics.le_coverEntropy_prod_left`, `Dynamics.le_coverEntropy_prod_right`, `Dynamics.coverEntropy_prod_le`, `Dynamics.coverEntropy_prod_eq`, `Dynamics.coverEntropyInf_prod_eq`, `Dynamics.coverEntropy_prod_univ`.
- `Dynamics.coverEntropy_univ_eq_nonwanderingSet`, `Dynamics.coverEntropy_univ_le_zero_of_finite_nonwanderingSet`, `Dynamics.coverEntropy_univ_eq_zero_of_finite_nonwanderingSet`.

**Literature-linked results**

- *theorem, close match* — Iterate power law h(T^k) = k h(T), topological conjugacy invariance, two-sided integer iterate rule h(T^n) = |n| h(T), and product additivity for topological entropy. (6 declarations; Adler, Konheim & McAndrew 1965)
- *theorem, close match* — Uniform-space formulation of iterate, product, and nonwandering-set concentration identities h(T) = h(T|_{Omega(T)}) for topological entropy. (4 declarations; Bowen 1971)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Adler, Konheim & McAndrew 1965](https://doi.org/10.1090/s0002-9947-1965-0175106-9), *Topological entropy*; [Bowen 1971](https://doi.org/10.1090/s0002-9947-1971-0274707-x), *Entropy for group endomorphisms and homogeneous spaces*


### Misiurewicz–Szlenk Theorem and Constant-Slope Piecewise Affine Entropy

`PaperLib.Dynamics.TopologicalEntropy.LapEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/LapEntropy.lean) · 6 public theorems · 0 definitions · 1,468 lines

This module proves the Misiurewicz–Szlenk theorem identifying the Bowen–Dinaburg topological entropy $h_{\mathrm{top}}(f; [a, b])$ of a continuous piecewise monotone interval map $f$ with its exponential lap growth rate $\lim_{n \to \infty} \frac{1}{n} \log \ell(f^n; [a, b])$, together with the constant-slope piecewise affine formula $h_{\mathrm{top}}(f; [a, b]) = \max\{0, \log |s|\}$.

**Main declarations**

- `Dynamics.coverEntropy_Icc_le_log_lapNumber`: single-iterate upper bound $h_{\mathrm{top}}(g; [a, b]) \le \log \ell(g; [a, b])$.
- `Dynamics.coverEntropy_Icc_lt_top_of_isPiecewiseMonotone`: finiteness of the topological entropy of any continuous piecewise monotone map on $[a, b]$.
- `Dynamics.coverEntropy_Icc_eq_lapGrowthRate`: Misiurewicz–Szlenk theorem equating `coverEntropy f (Set.Icc a b)` with `lapGrowthRate f a b` in `EReal`.
- `Dynamics.lapGrowthRate_eq_toReal_coverEntropy`: real-valued form equating `lapGrowthRate f a b` with `(coverEntropy f (Set.Icc a b)).toReal`.
- `Dynamics.tendsto_log_lapNumber_div_coverEntropy`: convergence of $\frac{1}{n} \log \ell(f^n; [a, b])$ to `coverEntropy f (Set.Icc a b)`.
- `Dynamics.coverEntropy_Icc_eq_log_abs_slope_of_piecewiseAffine`: exact topological entropy $\max\{0, \log |s|\}$ for continuous piecewise affine interval maps with constant slope $\pm s$.

**Literature-linked results**

- *theorem, exact match* — Misiurewicz–Szlenk theorem equating the topological entropy of a continuous piecewise monotone interval map with the exponential growth rate of the lap numbers of its iterates, and log |s| for constant-slope maps. (6 declarations; Misiurewicz & Szlenk 1980)

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Misiurewicz & Szlenk 1980](https://doi.org/10.4064/sm-67-1-45-63), *Entropy of piecewise monotone mappings*


### Lawton's Theorem for Kronecker Specializations of Integer Laurent Polynomials

`PaperLib.Dynamics.TopologicalEntropy.LawtonMahler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/LawtonMahler.lean) · 19 public theorems · 5 definitions · 1,431 lines

This module proves **Lawton's theorem** (Wayne Lawton, *A problem of Boyd concerning geometric means of polynomials*, J. Number Theory **16** (1983), 356–362) for Kronecker specializations $g_M(t) = f(t, t^M, \dots, t^{M^{d-1}})$ of multivariate integer Laurent polynomials $f \in \mathbb{Z}[u_1^{\pm 1}, \dots, u_d^{\pm 1}] \setminus \{0\}$ with nonnegative support.

**Main declarations**

- `PaperLib.Dynamics.TopologicalEntropy.kroneckerNat`, `PaperLib.Dynamics.TopologicalEntropy.kroneckerInt`, `PaperLib.Dynamics.TopologicalEntropy.kroneckerPoly`: base-$M$ Kronecker specialization of a nonnegative-support integer Laurent polynomial.
- `PaperLib.Dynamics.TopologicalEntropy.exists_const_volume_sparseTrig_lt`: sparse trigonometric sublevel inequality on `UnitAddCircle`.
- `PaperLib.Dynamics.TopologicalEntropy.tendsto_log_mahlerMeasure_kronecker`: Lawton's limit theorem $\log M(g_M) \to \log M(f)$ as $M \to \infty$.

**Sources**: [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*; [Lind, Schmidt & Ward 1990](https://doi.org/10.1007/bf01231517), *Mahler measure and entropy for commuting automorphisms of compact groups*


### Lind–Schmidt–Ward Lower Entropy Bound for Principal Algebraic Subshifts

`PaperLib.Dynamics.TopologicalEntropy.MahlerEntropyLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/MahlerEntropyLower.lean) · 1 public theorems · 1 definitions · 1,269 lines

This module proves the lower bound $$\log M(f) \le h_{\mathrm{top}}(X_f, \mathbb{Z}^d)$$ for every $d \ge 1$ and every nonzero integer Laurent polynomial $f \in R_d = \mathbb{Z}[u_1^{\pm 1}, \dots, u_d^{\pm 1}]$, without any megatheorem assumptions.

**Public declarations** (extracted from source; the module docstring lists none)

`log_mahlerMeasure_le_zdTopologicalEntropy_principalSubshift`

**Sources**: [Lind, Schmidt & Ward 1990](https://doi.org/10.1007/bf01231517), *Mahler measure and entropy for commuting automorphisms of compact groups*; [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*


### Lind–Schmidt–Ward Upper Entropy Bound for Principal Algebraic Subshifts

`PaperLib.Dynamics.TopologicalEntropy.MahlerEntropyUpper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/MahlerEntropyUpper.lean) · 1 public theorems · 0 definitions · 1,314 lines

This module proves the upper bound $$h_{\mathrm{top}}(X_f, \mathbb{Z}^d) \le \log M(f)$$ for every $d \ge 1$ and every nonzero integer Laurent polynomial $f \in R_d = \mathbb{Z}[u_1^{\pm 1}, \dots, u_d^{\pm 1}]$, without any megatheorem assumptions.

**Public declarations** (extracted from source; the module docstring lists none)

`zdTopologicalEntropy_principalSubshift_le_log_mahlerMeasure`

**Sources**: [Lind, Schmidt & Ward 1990](https://doi.org/10.1007/bf01231517), *Mahler measure and entropy for commuting automorphisms of compact groups*; [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*


### Bowen Dynamical Metrics, Lipschitz Box-Dimension Bounds, and Expansive Entropy

`PaperLib.Dynamics.TopologicalEntropy.Metric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/Metric.lean) · 62 public theorems · 8 definitions · 927 lines

Metric Bowen--Dinaburg topological entropy on pseudometric spaces via Bowen dynamical distances, Bowen balls, spanning and separated cardinalities, the Lipschitz--Minkowski box-dimension bound, and Bowen's single-scale entropy realization and periodic-point growth bound for expansive maps.

**Main declarations**

- `Dynamics.bowenDist`, `Dynamics.bowenBall`, `Dynamics.bowenClosedBall`, `Dynamics.IsMetricSpanning`, `Dynamics.metricSpanMincard`, `Dynamics.IsMetricSeparated`, `Dynamics.metricSepMaxcard`, `Dynamics.metricEntourage`: Bowen distances, balls, predicates, and cardinalities.
- `Dynamics.metricSpanMincard_eq_coverMincard`, `Dynamics.coverEntropy_eq_sSup_metricSpan`, `Dynamics.coverEntropy_eq_sSup_metricSep`, `Dynamics.tendsto_metricSpan_coverEntropy`, `Dynamics.tendsto_metricSep_coverEntropy`: Bowen sandwich and metric entropy formulas.
- `Dynamics.coverEntropy_eq_zero_of_dist_le`, `Dynamics.coverEntropy_le_upperBoxDim_mul_log`, `Dynamics.coverEntropy_le_dim_mul_log_pi`, `Dynamics.coverEntropy_le_dim_mul_log_euclideanSpace`: nonexpansive vanishing and Lipschitz--Minkowski box-dimension bounds.
- `Dynamics.coverEntropy_lt_top_of_compactSpace`, `Dynamics.coverEntropy_eq_metricSep_of_isPositivelyExpansiveWith`, `Dynamics.coverEntropy_eq_metricSpan_of_isPositivelyExpansiveWith`, `Dynamics.expGrowthSup_fixedPoints_le_coverEntropy_of_isPositivelyExpansive`, `Dynamics.coverEntropy_eq_metricSep_of_isTwoSidedExpansiveWith`, `Dynamics.coverEntropy_eq_metricSpan_of_isTwoSidedExpansiveWith`, `Dynamics.expGrowthSup_fixedPoints_le_coverEntropy_of_isTwoSidedExpansive`: expansive entropy.

**Literature-linked results**

- *theorem, close match* — Equivalence of uniform-entourage cover entropy with limits of (n, epsilon)-spanning and (n, epsilon)-separated growth rates, finiteness at a single expansive scale, and periodic-point growth bounds for positively and two-sided expansive maps. (10 declarations; Bowen 1971)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Bowen 1971](https://doi.org/10.1090/s0002-9947-1971-0274707-x), *Entropy for group endomorphisms and homogeneous spaces*


### Metric Mean Dimension, Coincidence Theorem, and Two-Sided Full Shifts

`PaperLib.Dynamics.TopologicalEntropy.MetricMeanDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/MetricMeanDimension.lean) · 59 public theorems · 9 definitions · 1,395 lines

This module develops classical, Bowen–Pesin Carathéodory, and capacity metric mean dimensions in `ℝ≥0∞` on pseudometric spaces, together with Gutman–Śpiewak's bounded-diameter Lebesgue-number finite open-cover lemma, the coincidence theorem on compact forward-invariant subsets, bi-Lipschitz conjugacy invariance, product subadditivity for both the $\ell^\infty$ max and $\ell^1$ sum product metrics, and Shi's exact formula identifying the upper metric mean dimension of the two-sided full shift `(ℤ → K, Dynamics.twoSidedShift K)` under the dyadically weighted metric `Dynamics.shiftWeightedPseudoMetricSpace K` with `Metric.upperBoxDim (Set.univ : Set K)`.

**Main declarations**

- `Dynamics.exists_finset_openCover_diam_le_lebesgue_ge`, `Dynamics.exists_finset_openCover_univ_diam_le_lebesgue_ge`: Gutman–Śpiewak finite open cover with bounded sets of diameter at most `ε` and Lebesgue number at least `ε / 4`.
- `Dynamics.scaleEntropySpan`, `Dynamics.scaleEntropySep`, `Dynamics.upperMetricMeanDim`, `Dynamics.lowerMetricMeanDim`, `Dynamics.bowenUpperMetricMeanDim`, `Dynamics.bowenLowerMetricMeanDim`, `Dynamics.upperCapMetricMeanDim`, `Dynamics.lowerCapMetricMeanDim`: scale entropies and classical, Bowen, and capacity upper and lower metric mean dimensions in `ℝ≥0∞`.
- `Dynamics.upperMetricMeanDim_eq_limsup_sep`, `Dynamics.lowerMetricMeanDim_eq_liminf_sep`, `Dynamics.upperMetricMeanDim_eq_zero_of_coverEntropy_lt_top`, `Dynamics.bowenUpperMetricMeanDim_eq_zero_of_coverEntropy_lt_top`: separated-set equivalences and vanishing under finite topological entropy.
- `Dynamics.bowenUpperMetricMeanDim_eq_upperCapMetricMeanDim`, `Dynamics.bowenLowerMetricMeanDim_eq_lowerCapMetricMeanDim`, `Dynamics.bowenUpperMetricMeanDim_eq_upperMetricMeanDim`, `Dynamics.bowenLowerMetricMeanDim_eq_lowerMetricMeanDim`, `Dynamics.bowenUpperMetricMeanDim_univ_eq_upperMetricMeanDim`, `Dynamics.bowenLowerMetricMeanDim_univ_eq_lowerMetricMeanDim`: coincidence of Bowen, capacity, and classical metric mean dimensions on compact forward-invariant subsets.
- `Dynamics.upperMetricMeanDim_biLipschitz_eq`, `Dynamics.lowerMetricMeanDim_biLipschitz_eq`, `Dynamics.bowenUpperMetricMeanDim_biLipschitz_eq`, `Dynamics.bowenLowerMetricMeanDim_biLipschitz_eq`: bi-Lipschitz conjugacy invariance.
- `Dynamics.upperMetricMeanDim_prod_le`, `Dynamics.upperMetricMeanDim_prod_sum_eq`, `Dynamics.upperMetricMeanDim_prod_sum_le`: Acevedo's product subadditivity under both the $\ell^\infty$ max and $\ell^1$ sum product metrics.
- `Dynamics.upperMetricMeanDim_twoSidedShift_weighted`, `Dynamics.upperMetricMeanDim_prod_twoSidedShift_weighted_sum`, `Dynamics.upperMetricMeanDim_prod_twoSidedShift_weighted_max`: Shi's full-shift formula and the product-of-shifts box-dimension identity.
- `Dynamics.upperMetricMeanDim_id_eq_zero`, `Dynamics.upperMetricMeanDim_twoSidedShift_bool_weighted_eq_zero`, `Dynamics.exists_compactSpace_upperMetricMeanDim_twoSidedShift_eq_one`, `Dynamics.exists_compactSpace_upperMetricMeanDim_prod_lt_add`: nontrivial zero, positive, and strict product subadditivity witnesses.

**Literature-linked results**

- *theorem, close match* — Vanishing of metric mean dimension for finite-entropy systems, bi-Lipschitz invariance, subadditivity on products, and explicit computation on weighted full shifts over [0, 1]^Z. (8 declarations; Lindenstrauss & Weiss 2000)
- *theorem, close match* — Coincidence of Bowen Carathéodory, capacity, and classical upper and lower metric mean dimensions on compact forward-invariant spaces. (4 declarations; Gutman & Śpiewak 2021)

**Sources**: [Coornaert 2015](https://doi.org/10.1007/978-3-319-19794-4), *Topological Dimension and Dynamical Systems*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*; [Gutman & Śpiewak 2021](https://doi.org/10.4064/sm201029-23-2), *Around the variational principle for metric mean dimension*


### Non-Autonomous Topological Entropy

`PaperLib.Dynamics.TopologicalEntropy.Nonautonomous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/Nonautonomous.lean) · 54 public theorems · 7 definitions · 1,125 lines

This module develops non-autonomous Bowen dynamical distances `Dynamics.nonautBowenDist` along forward compositions `Dynamics.forwardComp`, non-autonomous `(n, ε)`-separated and `(n, ε)`-spanning predicates and extremal cardinalities, the Bowen spanning–separated sandwich, and Kolyada–Snoha non-autonomous topological entropy `Dynamics.nonautTopEntropy` on pseudometric spaces, together with scale-limit formulas, autonomous reduction to `Dynamics.coverEntropy`, nonexpansive and isometric vanishing, half-rate entropy under even-step alternation with `id`, and exact zero and positive witnesses on `Circle` and the one-sided binary shift.

**Main definitions**

- `Dynamics.nonautBowenDist`: `n`-step non-autonomous Bowen dynamical distance along `T`.
- `Dynamics.IsNonautMetricSeparated`: non-autonomous `(n, ε)`-separated subset predicate.
- `Dynamics.IsNonautMetricSpanning`: external non-autonomous `(n, ε)`-spanning set predicate.
- `Dynamics.nonautMetricSepMaxcard`: maximal cardinality in `ℕ∞` of finite non-autonomous `(n, ε)`-separated subsets of `F`.
- `Dynamics.nonautMetricSpanMincard`: minimal cardinality in `ℕ∞` of finite external non-autonomous `(n, ε)`-spanning sets for `F`.
- `Dynamics.nonautTopEntropy`: Kolyada–Snoha non-autonomous topological entropy of `T` on `F` in `EReal`.

**Main results**

- **Pseudometric and monotonicity API**: `Dynamics.nonautBowenDist_def`, `Dynamics.nonautBowenDist_zero`, `Dynamics.nonautBowenDist_succ`, `Dynamics.nonautBowenDist_one`, `Dynamics.nonautBowenDist_const`, `Dynamics.nonautBowenDist_self`, `Dynamics.nonautBowenDist_comm`, `Dynamics.nonautBowenDist_nonneg`, `Dynamics.nonautBowenDist_triangle`, `Dynamics.nonautBowenDist_monotone_time`.
- **Separated and spanning cardinalities and Bowen sandwich**: `Dynamics.isNonautMetricSeparated_def`, `Dynamics.isNonautMetricSeparated_iff`, `Dynamics.isNonautMetricSeparated_iff_nonautBowenDist`, `Dynamics.isNonautMetricSeparated_const`, `Dynamics.card_le_one_of_isNonautMetricSeparated_zero`, `Dynamics.isNonautMetricSpanning_def`, `Dynamics.isNonautMetricSpanning_iff`, `Dynamics.isNonautMetricSpanning_const`, `Dynamics.nonautMetricSepMaxcard_def`, `Dynamics.IsNonautMetricSeparated.card_le_nonautMetricSepMaxcard`, `Dynamics.nonautMetricSpanMincard_def`, `Dynamics.IsNonautMetricSpanning.nonautMetricSpanMincard_le_card`, `Dynamics.nonautMetricSepMaxcard_monotone_time`, `Dynamics.nonautMetricSpanMincard_monotone_time`, `Dynamics.nonautMetricSepMaxcard_antitone`, `Dynamics.nonautMetricSpanMincard_antitone`, `Dynamics.nonautMetricSepMaxcard_monotone_subset`, `Dynamics.nonautMetricSepMaxcard_const`, `Dynamics.nonautMetricSpanMincard_const`, `Dynamics.nonautMetricSepMaxcard_empty`, `Dynamics.nonautMetricSpanMincard_empty`, `Dynamics.one_le_nonautMetricSepMaxcard`, `Dynamics.nonautMetricSpanMincard_le_nonautMetricSepMaxcard`, `Dynamics.nonautMetricSepMaxcard_le_nonautMetricSpanMincard_half`.
- **Scale-limit characterizations, autonomous reduction, vanishing, and alternation**: `Dynamics.nonautTopEntropy_def`, `Dynamics.nonautTopEntropy_eq_sSup_zero_indexed`, `Dynamics.nonautTopEntropy_eq_sSup_metricSpan`, `Dynamics.nonautTopEntropy_eq_sSup_metricSpan_zero_indexed`, `Dynamics.tendsto_nonautMetricSep_nonautTopEntropy`, `Dynamics.tendsto_nonautMetricSpan_nonautTopEntropy`, `Dynamics.nonautTopEntropy_const`, `Dynamics.nonautTopEntropy_empty`, `Dynamics.nonautTopEntropy_nonneg`, `Dynamics.nonautTopEntropy_mono`, `Dynamics.nonautTopEntropy_eq_zero_of_dist_le`, `Dynamics.nonautTopEntropy_eq_zero_of_isometry`, `Dynamics.nonautTopEntropy_id`, `Dynamics.nonautTopEntropy_even_toggle`.
- **Concrete witnesses**: `Dynamics.nonautTopEntropy_circle_id`, `Dynamics.nonautTopEntropy_circle_rotations`, `Dynamics.exists_nontrivial_nonautTopEntropy_eq_zero`, `Dynamics.nonautTopEntropy_circle_sq`, `Dynamics.nonautTopEntropy_oneSidedShift_bool`, `Dynamics.exists_nontrivial_nonautTopEntropy_pos`.

**Literature-linked results**

- *theorem, close match* — Equivalence of separated and spanning definitions of nonautonomous topological entropy, vanishing for equicontinuous/isometric sequences such as time-varying circle rotations, and exact evaluation on constant doubling and shift sequences. (8 declarations; Kolyada, Misiurewicz & Snoha 1999)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Kolyada, Misiurewicz & Snoha 1999](https://doi.org/10.4064/fm-160-2-161-181), *Topological entropy of nonautonomous piecewise monotone dynamical systems on the interval*


### Adler–Konheim–McAndrew Open-Cover Topological Entropy and Bowen–Dinaburg Equivalence

`PaperLib.Dynamics.TopologicalEntropy.OpenCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/OpenCover.lean) · 86 public theorems · 12 definitions · 961 lines

This module formalizes the Adler–Konheim–McAndrew (1965) open-cover topological entropy of a self-map $T : X \to X$ on an arbitrary subset $F \subseteq X$, the algebra and submultiplicativity of minimal finite subcover cardinalities on iterated dynamical covers, Fekete convergence of the logarithmic subcover growth sequence, equivalence with Bowen–Dinaburg uniform cover entropy on compact forward-invariant subsets of uniform spaces, and topological semiconjugacy and conjugacy invariance.

**Main declarations**

- `Dynamics.IsSetCover`, `Dynamics.IsOpenCover`, `Dynamics.IsCoverRefinement`, `Dynamics.coverJoin`, `Dynamics.coverPreimage`, `Dynamics.dynSetCover`: set covers, open covers, refinement $\mathcal{C} \preceq \mathcal{D}$, binary joins, pullbacks, and dynamical covers.
- `Dynamics.subcoverMincard`, `Dynamics.akmLogSubcoverSeq`, `Dynamics.akmCoverEntropy`, `Dynamics.akmCoverEntropyInf`, `Dynamics.akmEntropy`, `Dynamics.akmEntropyInf`: minimal finite subcover cardinalities, logarithmic subcover sequences, and Adler–Konheim–McAndrew entropies.
- `Dynamics.subcoverMincard_coverPreimage`, `Dynamics.subcoverMincard_coverJoin_le`, `Dynamics.subcoverMincard_dynSetCover_add_le`, `Dynamics.subadditive_akmLogSubcoverSeq`, `Dynamics.tendsto_akmLogSubcoverSeq_div`, `Dynamics.akmCoverEntropy_eq_sInf`, `Dynamics.akmCoverEntropyInf_eq_akmCoverEntropy`, `Dynamics.akmEntropyInf_eq_akmEntropy`: pullback identity, submultiplicativity, Fekete convergence, and lower/upper coincidence.
- `Dynamics.exists_entourage_subcoverMincard_le_coverMincard`, `Dynamics.akmEntropy_eq_coverEntropy`, `Dynamics.akmEntropy_image_le_of_semiconj`, `Dynamics.akmEntropy_image_homeomorph`, `Dynamics.coverEntropy_image_homeomorph`, `Dynamics.coverEntropy_univ_homeomorph`: Bowen–Dinaburg equivalence and topological semiconjugacy/conjugacy invariance.

**Literature-linked results**

- *theorem, close match* — Subadditivity of log N(bigvee_{k&lt;n} T^{-k} U), existence of the Fekete limit, factor inequality under semiconjugacy, and topological conjugacy invariance. (8 declarations; Adler, Konheim & McAndrew 1965)
- *theorem, close match* — Coincidence of Adler–Konheim–McAndrew open-cover entropy and Bowen uniform-entourage entropy on compact spaces via Lebesgue numbers. (4 declarations; Bowen 1971)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Adler, Konheim & McAndrew 1965](https://doi.org/10.1090/s0002-9947-1965-0175106-9), *Topological entropy*; [Bowen 1971](https://doi.org/10.1090/s0002-9947-1971-0274707-x), *Entropy for group endomorphisms and homogeneous spaces*


### Two-Sided Subshift Fekete Entropy, Squarefree Möbius Density, and Sarnak Disjointness

`PaperLib.Dynamics.TopologicalEntropy.SarnakDisjointness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/SarnakDisjointness.lean) · 41 public theorems · 8 definitions · 899 lines

Flags: states conjecture(s)

This module develops three reusable bridges connecting symbolic topological entropy, elementary analytic number theory of the Möbius function, and Sarnak's Möbius disjointness program:

1. **Two-Sided Subshift Fekete Entropy, Bi-Complexity, Minimality, and Metric Uniformity**: defines `Dynamics.twoSidedLogWordSeq Z n = log (# W_n(Z))`, proves Fekete subadditivity and convergence of `(1 / n) log (# W_n(Z))` to its infimum over `n ≥ 1`, identifies `coverEntropy ⇑(twoSidedShift A) Z` with that infimum, bridges `twoSidedWordSet` on a bundled two-sided subshift `X : Subshift A ℤ` to `X.biComplexity`, establishes subsequence zero-entropy detection `Dynamics.coverEntropy_twoSidedShift_subshift_eq_zero_of_subseq`, proves Gottschalk's compact equivalence `Dynamics.isMinimalSubset_univ_iff_nonempty_and_isMinimal` between forward and two-sided minimality of homeomorphisms, and identifies the induced combinatorial metric uniformity `Dynamics.subshiftMetricSpace X` with the product subtype uniformity so that `coverEntropy ⇑(subshiftShiftHomeomorph X) Set.univ = coverEntropy ⇑(twoSidedShift A) X`.
2. **Cesàro Mean of Squarefree Indicators**: proves the divisor-square Möbius identity `μ(n)^2 = ∑_{d^2 ∣ n} μ(d)` (`ArithmeticFunction.moebius_sq_eq_sum_div_sq`) and the asymptotic density `(1 / N) ∑_{n=1}^N μ(n)^2 → 6 / π^2` (`ArithmeticFunction.tendsto_sum_moebius_sq_div`) from `ArithmeticFunction.hasSum_moebius_div_sq`.
3. **Canonical Open Sarnak Conjecture and Eisner's Polynomial Sarnak Conjecture**: formalizes object-wise sequential and linear Möbius disjointness (`Dynamics.SatisfiesSeqSarnakDisjointness`, `Dynamics.SatisfiesSarnakDisjointness`), real-observable equivalences, factor descent and topological conjugacy invariance, the canonical open `Prop` `Dynamics.SarnakConjecture` (Sarnak 2010) and Eisner's `Prop` `Dynamics.PolynomialSarnakConjecture` (Eisner 2015, refuted for $\deg P \ge 2$ by Lian–Shi 2021, Kanigowski–Lemańczyk–Radziwiłł 2023, and Pavlov 2023; open for $\deg P = 1$) with universe-polymorphic counterparts (`PaperLib/CONJECTURES.md`), standard Lean axioms conditional recovery of `(1 / N) ∑ μ(n) → 0` and linear-from-polynomial specialization, and the unconditional positive-entropy refutation `Dynamics.not_satisfiesSarnakDisjointness_twoSidedShift_fin_three` on `ℤ → Fin 3`.

**Main declarations**

- `Dynamics.twoSidedLogWordSeq`, `Dynamics.ncard_twoSidedWordSet_zero`, `Dynamics.one_le_ncard_twoSidedWordSet`, `Dynamics.subadditive_twoSidedLogWordSeq`, `Dynamics.tendsto_twoSidedLogWordSeq_div`, `Dynamics.coverEntropy_twoSidedShift_eq_sInf`.
- `Dynamics.twoSidedShift_image_subshift`, `Dynamics.ncard_twoSidedWordSet_subshift`, `Dynamics.coverEntropy_twoSidedShift_subshift`, `Dynamics.coverEntropy_twoSidedShift_subshift_eq_zero_of_subseq`.
- `Dynamics.isMinimalSubset_univ_iff_nonempty_and_isMinimal`, `Dynamics.subshiftMetricSpace`, `Dynamics.subshiftMetricSpace_toTopologicalSpace_eq`, `Dynamics.subshiftMetricSpace_toUniformSpace_eq`, `Dynamics.coverEntropy_subshiftShiftHomeomorph`.
- `ArithmeticFunction.moebius_sq_eq_sum_div_sq`, `ArithmeticFunction.tendsto_sum_moebius_sq_div`.
- `Dynamics.SatisfiesSeqSarnakDisjointness`, `Dynamics.SatisfiesSarnakDisjointness`, `Dynamics.satisfiesSeqSarnakDisjointness_iff_real`, `Dynamics.satisfiesSarnakDisjointness_iff_real`, `Dynamics.SatisfiesSeqSarnakDisjointness.of_surjective_semiconj`, `Dynamics.satisfiesSeqSarnakDisjointness_iff_of_homeomorph_semiconj`, `Dynamics.SatisfiesSarnakDisjointness.of_surjective_semiconj`, `Dynamics.satisfiesSarnakDisjointness_iff_of_homeomorph_semiconj`.
- `Dynamics.SarnakConjectureUniv`, `Dynamics.SarnakConjecture`, `Dynamics.PolynomialSarnakConjectureUniv`, `Dynamics.PolynomialSarnakConjecture`, `Dynamics.satisfiesSarnakDisjointness_refl_iff`, `Dynamics.tendsto_sum_moebius_div_of_sarnakConjecture`, `Dynamics.satisfiesSarnakDisjointness_of_polynomialSarnakConjecture`, `Dynamics.coverEntropy_twoSidedShiftMetricSpace_univ`, `Dynamics.not_satisfiesSarnakDisjointness_twoSidedShift_fin_three`.

**Literature-linked results**

- *conjecture, exact match* — Universe-polymorphic formulation of Sarnak Möbius disjointness conjecture asserting orthogonality of the Möbius function to all deterministic (zero-topological-entropy) compact metric homeomorphisms. (1 declaration; el Abdalaoui, Kułaga-Przymus, Lemańczyk & de la Rue 2017)
- *conjecture, exact match* — Sarnak Möbius disjointness conjecture asserting that every zero-topological-entropy homeomorphism of a compact metric space is disjoint from the Möbius function. (1 declaration; el Abdalaoui, Kułaga-Przymus, Lemańczyk & de la Rue 2017)
- *conjecture, exact match* — Universe-polymorphic formulation of Eisner polynomial Sarnak conjecture along polynomial subsequences for minimal zero-entropy homeomorphisms (open in degree 1 and refuted in degree at least 2 by Lian and Shi). (1 declaration; Eisner 2015)
- *conjecture, exact match* — Eisner polynomial Sarnak conjecture asserting sequential Möbius disjointness along polynomial times for minimal zero-entropy compact metric homeomorphisms (open in degree 1 and refuted in degree at least 2). (1 declaration; Eisner 2015)
- *theorem, close match* — Cesàro density 6/pi^2 of squarefree integers, factor descent and conjugacy invariance of Möbius disjointness, equivalence with the Prime Number Theorem summa_n mu(n)/N -> 0 on a one-point system, and failure on the 3-symbol full shift via mu^2. (8 declarations; el Abdalaoui, Kułaga-Przymus, Lemańczyk & de la Rue 2017)
- *theorem, narrower than source* — Implication from polynomial Sarnak disjointness at the linear polynomial P(n) = n to classical Sarnak disjointness (contrasting with degree >= 2 counterexamples). (1 declaration; Lian & Shi 2021)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [el Abdalaoui, Kułaga-Przymus, Lemańczyk & de la Rue 2017](https://doi.org/10.3934/dcds.2017125), *The Chowla and the Sarnak conjectures from ergodic theory point of view*; [Eisner 2015](https://doi.org/10.1016/j.crma.2015.04.009), *A polynomial version of Sarnak's conjecture*; [Lian & Shi 2021](https://doi.org/10.1016/j.aim.2021.107765), *A counter-example for polynomial version of Sarnak's conjecture*


### Slow Topological Entropy, Expansive Single-Scale Reduction, and Complexity Bridges

`PaperLib.Dynamics.TopologicalEntropy.SlowEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/SlowEntropy.lean) · 63 public theorems · 10 definitions · 1,429 lines

Katok–Thouvenot slow topological entropy for discrete-time dynamical systems on pseudometric spaces, strict Bowen separated sets, topological conjugacy invariance, the expansive single-scale theorem for two-sided expansive homeomorphisms, linear symbolic complexity, symbolic oscillation bridges, and Hausdorff openness of strict Bowen separation sets on `TopologicalSpace.NonemptyCompacts`.

**Main declarations**

- All public declarations below live in `namespace PaperLib.Dynamics` (under standard Lean axioms):
- `IsSlowEntropyScale`, `IsShiftInvariantScale`, `polyScale`, `stretchedExpScale`, `isShiftInvariantScale_polyScale`, `isShiftInvariantScale_stretchedExpScale`, `not_isSlowEntropyScale_linear`: slow-entropy scales, shift invariance, and canonical polynomial and stretched-exponential scales.
- `IsStrictMetricSeparated`, `strictMetricSepMaxcard`, `strictMetricSepMaxcard_le_metricSepMaxcard`, `metricSepMaxcard_le_strictMetricSepMaxcard`: strict Bowen `(n, ε)`-separation and comparison with non-strict `Dynamics.metricSepMaxcard`.
- `slowTopologicalEntropyAt`, `strictSlowTopologicalEntropyAt`, `slowTopologicalEntropy`, `tendsto_slowTopologicalEntropyAt`, `slowTopologicalEntropy_eq_iSup_strict`: slow topological entropy at fixed scale and in the `ε → 0⁺` limit, with monotonicity, antitonicity, and strict/non-strict coincidence.
- `HasLinearComplexity`, `hasLinearComplexity_iff_exists_bound`: linear word complexity for two-sided subshifts.
- `slowTopologicalEntropy_eq_of_homeomorph`: topological conjugacy invariance on compact invariant subsets.
- `slowTopologicalEntropy_eq_slowTopologicalEntropyAt_of_isTwoSidedExpansiveWith`, `slowTopologicalEntropy_eq_strictSlowTopologicalEntropyAt_of_isTwoSidedExpansiveWith`, `limsup_metricSepMaxcard_div_eq_top_iff_of_isTwoSidedExpansiveWith`, `limsup_strictMetricSepMaxcard_div_eq_top_iff_of_isTwoSidedExpansiveWith`: expansive single-scale theorem and scale-independence of linear growth divergence for two-sided expansive homeomorphisms.
- `slowTopologicalEntropy_stretchedExpScale_le_one_of_coverEntropy_lt_top`, `slowTopologicalEntropy_stretchedExpScale_le_one_of_coverEntropy_eq_zero`, `biComplexity_le_strictMetricSepMaxcard`, `slowTopologicalEntropy_polyScale_eq_top_of_subshift_oscillation`, `one_le_slowTopologicalEntropy_stretchedExpScale_of_subshift_oscillation`, `limsup_metricSepMaxcard_div_eq_top_of_subshift`, `limsup_strictMetricSepMaxcard_div_eq_top_of_subshift`: entropy and symbolic complexity bridges.
- `isOpen_setOf_strictMetricSepMaxcard_ge`, `not_isOpen_setOf_metricSepMaxcard_ge`: openness of strict Bowen separation sets in the Hausdorff metric on `TopologicalSpace.NonemptyCompacts` and a counterexample showing non-strict separation fails openness.

**Literature-linked results**

- *theorem, close match* — Equivalence of strict and non-strict separated slow topological entropies, topological conjugacy invariance, stabilization at an expansive scale, and polynomial/stretched-exponential growth bounds on subshifts. (8 declarations; Katok & Thouvenot 1997)

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Katok & Thouvenot 1997](https://doi.org/10.1016/s0246-0203(97)80094-5), *Slow entropy type invariants and smooth realization of commuting measure-preserving transformations*


### Group-Action Topological Entropy, Conjugacy Invariance, and Subshift Word Complexity

`PaperLib.Dynamics.TopologicalEntropy.SubshiftComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/SubshiftComplexity.lean) · 20 public theorems · 4 definitions · 1,294 lines

This module defines base-2 open-cover topological entropy, measures of maximal entropy, intrinsic ergodicity, and finite-window empirical measures for additive group actions; proves their invariance under group-equivariant Borel homeomorphisms; and establishes for subshifts over countable discrete abelian groups the clopen cylinder join identity, Borel generation by the time-zero partition, the pattern-complexity formula for topological entropy, Goodwyn's upper bound, and explicit complexity witnesses on full and singleton shifts under standard Lean axioms.

**Main declarations**

- **Base-2 action topological entropy & intrinsic ergodicity**: `Dynamics.actionCoverEntropyBase2`, `Dynamics.IsMeasureOfMaximalEntropyAction`, `Dynamics.IsIntrinsicallyErgodicAction`, `Dynamics.folnerEmpiricalMeasure`.
- **Topological conjugacy invariance**: `Dynamics.actionCoverEntropyBase2_map_equiv`, `MeasureTheory.dynamicalEntropyBase2_map_homeomorph`, `Dynamics.isMeasureOfMaximalEntropyAction_map_iff`, `Dynamics.isIntrinsicallyErgodicAction_of_equiv`, `Dynamics.isIntrinsicallyErgodicAction_iff_of_equiv`.
- **Subshift cylinder joins, complexity formula & Goodwyn bound**: `Dynamics.isClopen_of_mem_finpartitionVAddJoin_subshift`, `Dynamics.card_parts_finpartitionVAddJoin_subshift`, `Dynamics.iSup_comap_generateFrom_subshift_eq`, `Dynamics.actionCoverEntropyBase2_subshift_eq`, `Dynamics.dynamicalEntropyBase2_subshift_le_liminf`, `Dynamics.dynamicalEntropyBase2_subshift_le_actionCoverEntropyBase2`.
- **Complexity witnesses**: `Dynamics.actionCoverEntropyBase2_fullShift_int_fin_two`, `Dynamics.actionCoverEntropyBase2_constZeroSubshift_int_fin_two`.

**Literature-linked results**

- *theorem, close match* — Pattern-complexity characterization of base-2 topological entropy for Z^d subshifts, Goodwyn bound h_mu &lt;= h_top, and conjugacy invariance of intrinsic ergodicity. (5 declarations; Kerr & Li 2016)

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*


### Subshift Variational Principle, Intrinsic Ergodicity, and Ergodic Singularity

`PaperLib.Dynamics.TopologicalEntropy.SubshiftVariational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/SubshiftVariational.lean) · 10 public theorems · 0 definitions · 1,178 lines

This module proves mutual singularity of distinct ergodic invariant probability measures for countable additive group actions; establishes shift-invariance and the Misiurewicz upper semicontinuity bound for weak-star limits of empirical Følner averages on subshifts over countable discrete abelian groups; constructs uniform pattern measures and proves the Goodwyn–Misiurewicz variational principle on subshifts; proves weak-star equidistribution of pattern-uniform empirical Følner averages toward the unique measure of maximal entropy on intrinsically ergodic subshifts; and provides explicit sharpness witnesses on singleton and two-point shifts.

**Main declarations**

- **Mutual singularity of ergodic measures**: `MeasureTheory.ErgodicVAdd.eq_or_mutuallySingular`, `MeasureTheory.ErgodicVAdd.mutuallySingular_of_ne`.
- **Empirical Følner invariance & Misiurewicz variational principle on subshifts**: `Dynamics.vaddInvariantMeasure_of_tendsto_folnerEmpiricalMeasure`, `Dynamics.limsup_condPartitionEntropySigmaBase2_le_of_tendsto_folnerEmpiricalMeasure`, `Dynamics.exists_uniformPatternMeasure_subshift`, `Dynamics.exists_isMeasureOfMaximalEntropyAction_subshift`, `Dynamics.actionCoverEntropyBase2_subshift_eq_iSup`.
- **Weak-star equidistribution under intrinsic ergodicity & sharpness witnesses**: `Dynamics.tendsto_folnerEmpiricalMeasure_of_isIntrinsicallyErgodicAction`, `Dynamics.isIntrinsicallyErgodicAction_constZeroSubshift_int_fin_two`, `Dynamics.twoPointSubshift_mutuallySingular_and_not_intrinsicallyErgodic`.

**Literature-linked results**

- *theorem, close match* — Mutual singularity of distinct ergodic Z^d-invariant measures, upper semicontinuity of conditional partition entropy, Misiurewicz construction of measures of maximal entropy on Z^d subshifts, variational principle, and weak-* convergence under intrinsic ergodicity. (6 declarations; Kerr & Li 2016)

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Denker, Grillenberger & Sigmund 1976](https://doi.org/10.1007/bfb0082364), *Ergodic Theory on Compact Spaces*


### Symbolic Word Complexity, Subshift Entropy, and Topological Markov Shifts

`PaperLib.Dynamics.TopologicalEntropy.Symbolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/Symbolic.lean) · 51 public theorems · 7 definitions · 752 lines

Bowen–Dinaburg topological entropy on one-sided and two-sided symbolic shift spaces over finite discrete alphabets: prefix word languages and pattern-language equivalence, word-complexity submultiplicativity and Fekete convergence of $\frac{1}{n} \log \# \mathcal{W}_n(Y)$, exact word-complexity formulas for upper and lower Bowen–Dinaburg entropies, full-shift evaluations $\log(\# A)$, Perron–Frobenius entropy $\log \lambda(M_R)$ for irreducible topological Markov shifts, and exact Fibonacci complexity $F_{n+2}$ and golden-ratio entropy $\log \varphi$ for the golden-mean subshift.

**Main declarations**

- `Dynamics.oneSidedWordSet`, `Dynamics.twoSidedWordSet`, `Dynamics.oneSidedWordSetEquivLanguageOn`, `Dynamics.oneSidedLogWordSeq`.
- `Dynamics.ncard_oneSidedWordSet_monotone`, `Dynamics.ncard_oneSidedWordSet_add_le`, `Dynamics.coverEntropy_oneSidedShift_eq_expGrowthSup`, `Dynamics.coverEntropyInf_oneSidedShift_eq_expGrowthInf`, `Dynamics.expGrowthInf_oneSidedWordSet_eq_expGrowthSup`, `Dynamics.tendsto_oneSidedLogWordSeq_div`, `Dynamics.coverEntropy_oneSidedShift_eq_sInf`, `Dynamics.coverEntropy_oneSidedShift_le_log_card`, `Dynamics.coverEntropy_oneSidedShift_univ`, `Dynamics.coverEntropy_subshift_nat`.
- `Dynamics.ncard_twoSidedWordSet_monotone`, `Dynamics.ncard_twoSidedWordSet_add_le`, `Dynamics.coverEntropy_twoSidedShift_eq_expGrowthSup`, `Dynamics.coverEntropyInf_twoSidedShift_eq_expGrowthInf`, `Dynamics.expGrowthInf_twoSidedWordSet_eq_expGrowthSup`, `Dynamics.coverEntropy_twoSidedShift_univ`.
- `Dynamics.markovSubshift`, `Dynamics.markovAdjMatrix`, `Dynamics.goldenMeanSubshift`, `Dynamics.ncard_oneSidedWordSet_markovSubshift_succ`, `Dynamics.coverEntropy_oneSidedShift_markovSubshift`, `Dynamics.coverEntropy_oneSidedShift_markovSubshift_eq_spectralPressure`, `Dynamics.ncard_oneSidedWordSet_goldenMeanSubshift`, `Dynamics.coverEntropy_oneSidedShift_goldenMeanSubshift`, `Dynamics.coverEntropy_oneSidedShift_goldenMeanSubshift_mem_Ioo`.

**Literature-linked results**

- *theorem, close match* — Word-complexity limit formula for topological entropy of subshifts and spectral-radius formula h_top(Sigma_A) = log rho(A) for topological Markov shifts, yielding log((1 + sqrt 5)/2) for the golden mean shift. (8 declarations; Parry 1964)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Parry 1964](https://doi.org/10.1090/s0002-9947-1964-0161372-1), *Intrinsic Markov Chains*


### Bowen--Dinaburg Metric Entropy, Lipschitz Bounds, and the Tent Map

`PaperLib.Dynamics.TopologicalEntropy.TentMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/TentMap.lean) · 37 public theorems · 3 definitions · 889 lines

We develop the metric Bowen--Dinaburg separated-set formulation of topological entropy on pseudometric spaces (connecting directly to Mathlib's `Dynamics.coverEntropy` and `Dynamics.netEntropyEntourage`), establish vanishing of topological entropy for non-expansive (`1`-Lipschitz) and idempotent transformations on totally bounded sets, prove the general Lipschitz upper bound `coverEntropy T [a, b] ≤ log L` on compact real intervals, and prove that the standard tent map `T(x) = min(2x, 2(1 - x))` on `[0, 1]` has exact topological entropy `log 2`.

**Main definitions**

- `PaperLib.Dynamics.bowenDist`: the `n`-step Bowen dynamical pseudometric `max_{0 ≤ i < n} dist (T^[i] x) (T^[i] y)` (taking value `0` for `n = 0`).
- `PaperLib.Dynamics.metricEntourage`: the metric entourage `{(x, y) | dist x y < ε}`.
- `PaperLib.Dynamics.tentMap`: the standard tent map `x ↦ 2x` for `x ≤ 1 / 2` and `2(1 - x)` for `x > 1 / 2`.

**Main results**

- `PaperLib.Dynamics.pairwise_le_bowenDist_of_isDynNetIn` and `PaperLib.Dynamics.isDynNetIn_metricEntourage_of_pairwise`: quantitative equivalence between `(n, metricEntourage X ε)`-dynamical nets and Bowen--Dinaburg `(n, ε)`-separated subsets.
- `PaperLib.Dynamics.coverEntropy_eq_iSup_metric_netEntropy` and `PaperLib.Dynamics.tendsto_metric_netEntropy_coverEntropy`: `Dynamics.coverEntropy T F` equals both `⨆ ε > 0, netEntropyEntourage T F (metricEntourage X ε)` and `lim_{ε → 0⁺} netEntropyEntourage T F (metricEntourage X ε)`.
- `PaperLib.Dynamics.coverEntropy_eq_zero_of_lipschitzOnWith_one` and `PaperLib.Dynamics.coverEntropy_eq_zero_of_idempotent`: non-expansive maps and uniformly continuous idempotent maps on nonempty totally bounded invariant sets have zero topological entropy.
- `PaperLib.Dynamics.coverEntropy_Icc_le_log_of_lipschitzOnWith`: an `L`-Lipschitz (`1 ≤ L`) self-map of `[a, b]` (`a ≤ b`) has topological entropy at most `Real.log L`.
- `PaperLib.Dynamics.coverEntropy_tentMap_Icc` and `PaperLib.Dynamics.coverEntropy_tentMap_Icc_pos`: the standard tent map on `[0, 1]` has exact topological entropy `Real.log 2 > 0`.

**Sources**: [Bowen 1971](https://doi.org/10.1090/s0002-9947-1971-0274707-x), *Entropy for group endomorphisms and homogeneous spaces*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*


### Variational Principle for Topological Entropy on Compact Hausdorff Spaces

`PaperLib.Dynamics.TopologicalEntropy.VariationalPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalEntropy/VariationalPrinciple.lean) · 14 public theorems · 1 definitions · 1,371 lines

This module proves the Goodwyn–Goodman variational principle relating topological entropy and Kolmogorov–Sinai measure-theoretic entropy for continuous self-maps of compact Hausdorff spaces (including the infinite-entropy case $h_{\mathrm{top}}(f) = \infty$), together with Bowen's compact-subset topological entropy on general uniform spaces, entirely under standard Lean axioms.

**Main declarations**

- **Goodwyn upper variational bound**: `Dynamics.kolmogorovSinaiEntropy_le_akmEntropy`, `Dynamics.kolmogorovSinaiEntropy_le_coverEntropy`, `Dynamics.kolmogorovSinaiEntropy_le_coverEntropy_metric`.
- **Misiurewicz–Goodman lower variational bound** (including infinite topological entropy): `Dynamics.exists_measurePreserving_kolmogorovSinaiEntropy_ge_of_lt_coverEntropy_metric`, `Dynamics.exists_regular_measurePreserving_kolmogorovSinaiEntropy_ge_of_lt_coverEntropy`.
- **Variational principle**: `Dynamics.variationalPrinciple_coverEntropy`, `Dynamics.variationalPrinciple_akmEntropy`, `Dynamics.variationalPrinciple_coverEntropy_metric`.
- **Compact-subset topological entropy**: `Dynamics.compactSubsetEntropy`, `Dynamics.compactSubsetEntropy_def`, `Dynamics.coverEntropy_le_compactSubsetEntropy`, `Dynamics.compactSubsetEntropy_eq_coverEntropy_univ`, `Dynamics.coverEntropy_eq_image_of_mapsTo_of_isCompact`, `Dynamics.coverEntropy_eq_image_of_isUniformInducing`, `Dynamics.compactSubsetEntropy_le_of_isUniformInducing`.

**Literature-linked results**

- *theorem, exact match* — Goodwyn inequality bounding measure-theoretic Kolmogorov–Sinai entropy of any invariant Borel probability measure by topological entropy. (3 declarations; Goodwyn 1969)
- *theorem, exact match* — Variational principle equating topological entropy on compact metric and compact Hausdorff spaces with the supremum of Kolmogorov–Sinai entropies over invariant Borel probability measures. (5 declarations; Goodman 1971)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Bowen 1971](https://doi.org/10.1090/s0002-9947-1971-0274707-x), *Entropy for group endomorphisms and homogeneous spaces*; [Goodwyn 1969](https://doi.org/10.1090/s0002-9939-1969-0247030-3), *Topological entropy bounds measure-theoretic entropy*; [Goodman 1971](https://doi.org/10.1112/blms/3.2.176), *Relating Topological Entropy and Measure Entropy*


