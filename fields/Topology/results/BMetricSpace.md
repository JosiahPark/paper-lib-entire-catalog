# B Metric Space

Area `PaperLib.Topology.BMetricSpace` of DeepMind's PaperLib: 8 modules, 312 public theorems, 38 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 65 | Bakhtin–Czerwik $b$-Metric Spaces, Sequential Convergence, and Completeness |
| `Contraction` | 66 | Subspace Completeness, Power $b$-Metrics, and Classical Contractions |
| `Geraghty` | 48 | Generalized $\gamma$-$\psi$-Geraghty Contractions and Function-Space $b$-Metrics |
| `Hyperspace` | 42 | Point-to-Set Distance, Hausdorff–Pompeiu $b$-Metrics, and Dyadic Cauchy Criteria |
| `InducedTopology` | 14 | Ball-Generated Topology, Asymptotic Distortion, and Discontinuity Counterexample |
| `Lipschitz` | 28 | Product-Filter Cauchy Criterion, Lipschitz Maps, and Discrete Metrics on $b$-Metric Spaces |
| `Rectangular` | 37 | Rectangular $b$-Metric Spaces, Metric Bridges, and Pathological Witnesses |
| `RectangularSequences` | 12 | Sequential Convergence and Asymptotic Bounds in Rectangular $b$-Metric Spaces |

### Bakhtin–Czerwik $b$-Metric Spaces, Sequential Convergence, and Completeness

`PaperLib.Topology.BMetricSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BMetricSpace/Basic.lean) · 65 public theorems · 12 definitions · 589 lines

This module develops the foundational theory of Bakhtin–Czerwik $b$-metric spaces $(X, d)$ with relaxed triangle constant $s \ge 1$, sequential convergence, Cauchy sequences, completeness, open $b$-balls, the ball-generated topology, and the closed-bounded hyperspace carrier $\mathcal{B}(X)$:

1. **$b$-Metrics and metric comparison**: `BMetric.IsBMetric`, monotonicity in $s$, equivalence at $s = 1$ with ordinary metrics, and the squared Euclidean distance `BMetric.sqDist` on `ℝ` ($s = 2$, failing $s = 1$).
2. **Sequential convergence, Cauchy sequences, and completeness**: `BMetric.ConvergesTo`, `BMetric.IsCauchySeq`, `BMetric.IsComplete`, uniqueness of limits, Cauchyness of convergent sequences, metric-space equivalences, completeness of `(ℝ, sqDist)`, and an incomplete witness on `(0, ∞)`.
3. **Open $b$-balls, induced topology, and closed-bounded carrier**: `BMetric.bBall`, `BMetric.inducedTopology`, `BMetric.IsBoundedSet`, `BMetric.IsClosedSet`, `BMetric.IsClosedBoundedSet`, `BMetric.IsClosedBoundedMap`, and `BMetric.ClosedBoundedSubsets`.

**Main declarations**

- `BMetric.IsBMetric`, `BMetric.isBMetric_dist`, `BMetric.isBMetric_one_iff`, `BMetric.sqDist`, `BMetric.isBMetric_two_sqDist`, `BMetric.not_isBMetric_one_sqDist`.
- `BMetric.ConvergesTo`, `BMetric.IsCauchySeq`, `BMetric.IsComplete`, `BMetric.IsBMetric.convergesTo_unique`, `BMetric.IsBMetric.isCauchySeq_of_convergesTo`, `BMetric.isComplete_sqDist`, `BMetric.not_isComplete_posReal`.
- `BMetric.bBall`, `BMetric.inducedTopology`, `BMetric.IsBoundedSet`, `BMetric.IsClosedSet`, `BMetric.IsClosedBoundedSet`, `BMetric.IsClosedBoundedMap`, `BMetric.ClosedBoundedSubsets`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; Engelking 1989, *General Topology*; [Czerwik 1998](https://openalex.org/W2913670109), *Nonlinear set-valued contraction mappings in b-metric spaces*


### Subspace Completeness, Power $b$-Metrics, and Classical Contractions

`PaperLib.Topology.BMetricSpace.Contraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BMetricSpace/Contraction.lean) · 66 public theorems · 8 definitions · 852 lines

Building on `PaperLib.Topology.BMetricSpace.Hyperspace`, this module develops subspace and finite completeness, power $b$-metrics on metric spaces, and the classical Banach, Kannan, and Chatterjea fixed-point theorems on $b$-metric spaces:

1. **Subspace and finite completeness**: restriction `BMetric.IsBMetric.subtype`, closed-subset completeness `BMetric.IsComplete.subtype`, and automatic completeness of finite $b$-metric spaces (`BMetric.IsBMetric.isComplete_of_finite`).
2. **Power $b$-metrics**: `BMetric.rpowDist` ($d_r(x, y) = d(x, y)^r$), its agreement at $r = 2$ with `BMetric.sqDist` on $\mathbb{R}$, its $b$-metric structure with constant $2^{r - 1}$ for $r \ge 1$ (`BMetric.isBMetric_rpowDist`), and completeness whenever the base metric space is complete and $r > 0$ (`BMetric.isComplete_rpowDist`).
3. **Banach, Kannan, and Chatterjea contractions**: `BMetric.IsContraction`, `BMetric.IsKannanContraction`, and `BMetric.IsChatterjeaContraction`, step contraction bounds, Picard orbit Cauchyness via `BMetric.IsBMetric.isCauchySeq_of_ratio_lt_one`, unique fixed-point existence (including the non-negativity-free Kannan variant `BMetric.IsKannanContraction.existsUnique_fixedPt_of_lt`), orbit convergence, and non-vacuity and separating witnesses on $(\mathbb{R}, \mathrm{sqDist})$ and $(\mathbb{R}, \mathrm{rpowDist}\ 3)$.

**Main declarations**

- `BMetric.IsBMetric.subtype`, `BMetric.IsComplete.subtype`, `BMetric.IsBMetric.isComplete_of_finite`.
- `BMetric.rpowDist`, `BMetric.isBMetric_rpowDist`, `BMetric.isComplete_rpowDist`, `BMetric.rpowDist_two_eq_sqDist`.
- `BMetric.IsContraction`, `BMetric.IsContraction.existsUnique_fixedPt`, `BMetric.IsContraction.fixedPoint`, `BMetric.IsContraction.tendsto_iterate`.
- `BMetric.IsKannanContraction`, `BMetric.IsKannanContraction.existsUnique_fixedPt`, `BMetric.IsKannanContraction.existsUnique_fixedPt_of_lt`, `BMetric.IsKannanContraction.fixedPoint`, `BMetric.IsKannanContraction.tendsto_iterate`.
- `BMetric.IsChatterjeaContraction`, `BMetric.IsChatterjeaContraction.existsUnique_fixedPt`, `BMetric.IsChatterjeaContraction.fixedPoint`, `BMetric.IsChatterjeaContraction.tendsto_iterate`.
- `BMetric.discontStepMap`, `BMetric.exists_discont_kannan_chatterjea_not_isContraction_sqDist`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Banach 1922](https://doi.org/10.4064/fm-3-1-133-181), *Sur les opérations dans les ensembles abstraits et leur application aux équations intégrales*; [Kannan 1968](https://openalex.org/W2911808921), *Some results on fixed points*; [Rhoades 1977](https://doi.org/10.1090/s0002-9947-1977-0433430-4), *A Comparison of Various Definitions of Contractive Mappings*; [Kannan 1969](https://doi.org/10.1080/00029890.1969.12000228), *Some Results on Fixed Points--II*; [Czerwik 1998](https://openalex.org/W2913670109), *Nonlinear set-valued contraction mappings in b-metric spaces*


### Generalized $\gamma$-$\psi$-Geraghty Contractions and Function-Space $b$-Metrics

`PaperLib.Topology.BMetricSpace.Geraghty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BMetricSpace/Geraghty.lean) · 48 public theorems · 5 definitions · 828 lines

Building on `PaperLib.Topology.BMetricSpace.Contraction` and `Mathlib.Topology.ContinuousMap.Compact`, this module develops generalized $\gamma$-$\psi$-Geraghty fixed-point theory on complete $b$-metric spaces and the supremum squared-$b$-metric on spaces of continuous real-valued functions over compact spaces:

1. **Control function classes and $\gamma$-admissibility**: `BMetric.IsGeraghtyPsi`, `BMetric.IsGeraghtyTheta`, `BMetric.IsGammaAdmissible`, and `BMetric.IsGenGammaPsiGeraghty`, with nonnegativity, strict positivity, zero-equivalence, and ratio-comparison APIs (`BMetric.IsGeraghtyPsi.div_le_div`), canonical models (`BMetric.isGeraghtyPsi_id`, `BMetric.isGeraghtyPsi_div_one_add`, `BMetric.isGeraghtyTheta_rat_two`), and negative witnesses (`BMetric.not_isGeraghtyPsi_const_zero`, `BMetric.not_isGeraghtyTheta_const_inv_sq`).
2. **Afshari–Aydi–Karapınar fixed-point theorem**: `BMetric.exists_fixedPt_of_isGenGammaPsiGeraghty`, established via Picard-orbit admissibility, the ratio-comparison bound yielding Cauchyness from `BMetric.IsBMetric.isCauchySeq_of_ratio_lt_one`, and orbital $\gamma$-limit transfer, together with a nonlinear witness on $(\mathbb{R}, \mathrm{sqDist})$ and sharpness counterexamples when `IsGeraghtyPsi` or `IsGeraghtyTheta` fails.
3. **Supremum squared-$b$-metric on `C(K, ℝ)`**: `BMetric.continuousMapSqDist` for compact spaces $K$, its $2$-$b$-metric and completeness structures (`BMetric.isBMetric_two_continuousMapSqDist`, `BMetric.isComplete_continuousMapSqDist`), supremum and convergence characterizations (`BMetric.continuousMapSqDist_eq_sSup`, `BMetric.continuousMapSqDist_le_iff`, `BMetric.convergesTo_continuousMapSqDist_iff`), closedness and completeness of the nonnegative cone (`BMetric.isClosedSet_nonneg_continuousMapSqDist`, `BMetric.isComplete_nonneg_continuousMapSqDist`), and a nonlinear fixed-point application on nonnegative continuous functions on $[0, 1]$.

**Main declarations**

- `BMetric.IsGeraghtyPsi`, `BMetric.IsGeraghtyPsi.nonneg`, `BMetric.IsGeraghtyPsi.pos`, `BMetric.IsGeraghtyPsi.eq_zero_iff`, `BMetric.IsGeraghtyPsi.div_le_div`, `BMetric.isGeraghtyPsi_id`, `BMetric.not_isGeraghtyPsi_const_zero`.
- `BMetric.IsGeraghtyTheta`, `BMetric.IsGeraghtyTheta.nonneg`, `BMetric.IsGeraghtyTheta.lt_inv_sq`, `BMetric.IsGeraghtyTheta.lt_one`, `BMetric.isGeraghtyTheta_rat_two`, `BMetric.not_isGeraghtyTheta_const_inv_sq`.
- `BMetric.IsGammaAdmissible`, `BMetric.IsGenGammaPsiGeraghty`, `BMetric.exists_fixedPt_of_isGenGammaPsiGeraghty`.
- `BMetric.continuousMapSqDist`, `BMetric.isBMetric_two_continuousMapSqDist`, `BMetric.isComplete_continuousMapSqDist`, `BMetric.continuousMapSqDist_eq_sSup`, `BMetric.sq_sub_le_continuousMapSqDist`, `BMetric.continuousMapSqDist_le_iff`, `BMetric.convergesTo_continuousMapSqDist_iff`, `BMetric.isClosedSet_nonneg_continuousMapSqDist`, `BMetric.isComplete_nonneg_continuousMapSqDist`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Afshari, Aydi & Karapınar 2018](https://doi.org/10.1515/gmj-2017-0063), *On generalized α-ψ-Geraghty contractions on b-metric spaces*; [Geraghty 1973](https://doi.org/10.1090/s0002-9939-1973-0334176-5), *On Contractive Mappings*


### Point-to-Set Distance, Hausdorff–Pompeiu $b$-Metrics, and Dyadic Cauchy Criteria

`PaperLib.Topology.BMetricSpace.Hyperspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BMetricSpace/Hyperspace.lean) · 42 public theorems · 3 definitions · 660 lines

Flags: 2 formalization caveats

Building on `PaperLib.Topology.BMetricSpace.InducedTopology` and `PaperLib.Topology.FixedPoint.Nadler`, this module develops the closed-bounded hyperspace $\mathcal{B}(X)$ of a $b$-metric space together with the Miculescu–Mihail dyadic Cauchy criterion:

1. **Point-to-set distance and closure characterization**: `BMetric.ptSetDist`, relaxed $b$-triangle inequality, topological closure characterization `BMetric.IsBMetric.mem_closure_inducedTopology_iff_ptSetDist_eq_zero`, and metric bridges.
2. **Hausdorff–Pompeiu $b$-metric (`BMetric.hausdorffPompeiuDist`)**: proof that `(\mathcal{B}(X), h)` is a $b$-metric space with the same constant $s$ (`BMetric.IsBMetric.isBMetric_hausdorffPompeiuDist`) and agreement with `Metric.hausdorffDist` on metric spaces.
3. **Dyadic chain inequality and unconditional geometric-ratio Cauchy criterion**: `BMetric.IsBMetric.dist_le_pow_mul_sum_range` ($k \le 2^n$) and `BMetric.IsBMetric.isCauchySeq_of_ratio_lt_one` for every $\gamma \in [0, 1)$.

**Main declarations**

- `BMetric.ClosedBoundedSubsets.singleton`, `BMetric.isClosedBoundedSet_dist_iff`, `BMetric.isClosedBoundedMap_dist_iff`.
- `BMetric.ptSetDist`, `BMetric.IsBMetric.ptSetDist_le_mul_add`, `BMetric.IsBMetric.mem_closure_inducedTopology_iff_ptSetDist_eq_zero`, `BMetric.IsClosedBoundedSet.mem_iff_ptSetDist_eq_zero`.
- `BMetric.hausdorffPompeiuDist`, `BMetric.IsBMetric.isBMetric_hausdorffPompeiuDist`, `BMetric.hausdorffPompeiuDist_dist_eq`.
- `BMetric.IsBMetric.dist_le_pow_mul_sum_range`, `BMetric.IsBMetric.dist_succ_le_pow_mul`, `BMetric.IsBMetric.isCauchySeq_of_ratio_lt_one`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; Engelking 1989, *General Topology*; [Czerwik 1998](https://openalex.org/W2913670109), *Nonlinear set-valued contraction mappings in b-metric spaces*


### Ball-Generated Topology, Asymptotic Distortion, and Discontinuity Counterexample

`PaperLib.Topology.BMetricSpace.InducedTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BMetricSpace/InducedTopology.lean) · 14 public theorems · 1 definitions · 575 lines

Building on `PaperLib.Topology.BMetricSpace.Basic`, this module establishes the topological and asymptotic properties of the ball-generated topology $\tau_d$ (`BMetric.inducedTopology`) on a $b$-metric space:

1. **Iterated chain bound and ball neighborhood theorem**: weighted chain inequality `BMetric.IsBMetric.dist_le_sum_pow_succ_mul`, open $b$-ball neighborhood membership `BMetric.IsBMetric.bBall_mem_nhds_inducedTopology`, equivalence of topological and sequential convergence, sequential characterization of $\tau_d$-closed sets, and agreement with the metric topology when $s = 1$.
2. **Asymptotic distortion bounds**: two-variable ($s^2$) and one-variable ($s$) `liminf`/`limsup` bounds along convergent sequences.
3. **Discontinuous $b$-metric witness (`BMetric.discontBMetric`)**: explicit $b$-metric on `ℕ` with $s = 2$ admitting a non-open ball $B_d(1, 1)$ and a convergent sequence along which distance to `1` fails to converge to $d(0, 1)$.

**Main declarations**

- `BMetric.IsBMetric.dist_le_sum_pow_succ_mul`, `BMetric.IsBMetric.bBall_mem_nhds_inducedTopology`, `BMetric.IsBMetric.tendsto_inducedTopology_iff_convergesTo`, `BMetric.IsBMetric.isClosed_inducedTopology_iff_seq`, `BMetric.inducedTopology_dist_eq`.
- `BMetric.IsBMetric.dist_div_sq_le_liminf_le_limsup_le_mul_sq`, `BMetric.IsBMetric.dist_div_le_liminf_le_limsup_le_mul`.
- `BMetric.discontBMetric`, `BMetric.isBMetric_two_discontBMetric`, `BMetric.not_isOpen_bBall_discontBMetric`, `BMetric.not_tendsto_discontBMetric_first`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; Engelking 1989, *General Topology*; [Czerwik 1998](https://openalex.org/W2913670109), *Nonlinear set-valued contraction mappings in b-metric spaces*


### Product-Filter Cauchy Criterion, Lipschitz Maps, and Discrete Metrics on $b$-Metric Spaces

`PaperLib.Topology.BMetricSpace.Lipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BMetricSpace/Lipschitz.lean) · 28 public theorems · 4 definitions · 347 lines

Building on `PaperLib.Topology.BMetricSpace.Contraction` and `PaperLib.Topology.FixedPoint.ClassicalContraction`, this module develops reusable Lipschitz, metric-bridge, and discrete-metric infrastructure for Bakhtin–Czerwik $b$-metric spaces:

1. **Product-filter Cauchy criterion**: `BMetric.IsCauchySeq d x` coincides with convergence of `(m, n) ↦ d (x m) (x n)` to `0` along `atTop ×ˢ atTop`.
2. **Distance-Lipschitz maps (`BMetric.IsLipschitzWith`)**: identity, composition, monotonicity, specialization from `BMetric.IsContraction`, sequential continuity under `BMetric.ConvergesTo`, topological continuity between `BMetric.inducedTopology` spaces, and bridges to `LipschitzWith`, `ContractingWith`, and `_root_.IsKannanContraction` on metric and pseudometric spaces.
3. **Discrete metric (`BMetric.discreteDist`, `BMetric.DiscreteMetric`) and witnesses**: decidability-free discrete distance on an arbitrary type $X$, complete $1$-$b$-metric and canonical discrete `MetricSpace` structures, and positive/negative Lipschitz witnesses on $(\mathbb{R}, \mathrm{sqDist})$.

**Main declarations**

- `BMetric.IsBMetric.isCauchySeq_iff_tendsto_prod`.
- `BMetric.IsLipschitzWith`, `BMetric.IsContraction.isLipschitzWith`, `BMetric.IsLipschitzWith.convergesTo_comp`, `BMetric.IsLipschitzWith.continuous_inducedTopology`, `BMetric.isLipschitzWith_dist_iff`, `BMetric.isContraction_dist_iff`, `BMetric.isKannanContraction_one_dist_iff`.
- `BMetric.discreteDist`, `BMetric.isBMetric_one_discreteDist`, `BMetric.isComplete_discreteDist`, `BMetric.DiscreteMetric`, `BMetric.instMetricSpaceDiscreteMetric`, `BMetric.instDiscreteTopologyDiscreteMetric`, `BMetric.instCompleteSpaceDiscreteMetric`, `BMetric.isLipschitzWith_sqDist_mul`, `BMetric.not_isLipschitzWith_sqDist_discontStepMap`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; Engelking 1989, *General Topology*; [Czerwik 1998](https://openalex.org/W2913670109), *Nonlinear set-valued contraction mappings in b-metric spaces*


### Rectangular $b$-Metric Spaces, Metric Bridges, and Pathological Witnesses

`PaperLib.Topology.BMetricSpace.Rectangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BMetricSpace/Rectangular.lean) · 37 public theorems · 5 definitions · 721 lines

This module develops the foundational theory of George–Radenović–Reshma–Shukla $b$-rectangular metric spaces (also called rectangular $b$-metric spaces) $(X, d)$ with quadrilateral constant $s \ge 1$, generalizing both Branciari's rectangular metric spaces ($s = 1$) and Bakhtin–Czerwik $b$-metric spaces, under standard Lean axioms:

1. **$b$-Rectangular metrics and elementary API**: `RectangularBMetric.IsRectangularBMetric`, monotonicity in the quadrilateral constant $s$, and sequential $\varepsilon$-$N$ and Cauchy step interfaces reusing `BMetric.ConvergesTo`, `BMetric.IsCauchySeq`, and `BMetric.IsComplete`.
2. **Metric and $b$-metric bridges**: ordinary metric spaces (`s = 1`), the `s = 1` characterization, the embedding `BMetric.IsBMetric.isRectangularBMetric_sq` sending a $b$-metric with constant $s$ to a $b$-rectangular metric with constant $s^2$, and metric $s$-powers `dist x y ^ s` ($s \ge 1$) with constant $3^{s - 1}$ and completeness inheritance.
3. **Branciari and star witnesses**: `RectangularBMetric.BranciariPt` and `RectangularBMetric.branciariDist` (a complete $1$-rectangular metric failing the ordinary triangle inequality in which an injective sequence converges simultaneously to two distinct limits), together with `RectangularBMetric.StarPt` and `RectangularBMetric.starDist` (a $1$-rectangular non-metric space in which convergent injective rays fail to be Cauchy).

**Main declarations**

- `RectangularBMetric.IsRectangularBMetric`, `RectangularBMetric.isRectangularBMetric_dist`, `RectangularBMetric.isRectangularBMetric_one_iff`, `BMetric.IsBMetric.isRectangularBMetric_sq`, `RectangularBMetric.rpow_dist_isRectangularBMetric`, `RectangularBMetric.rpow_dist_isComplete`, `RectangularBMetric.not_isRectangularBMetric_const_zero`.
- `RectangularBMetric.BranciariPt`, `RectangularBMetric.branciariDist`, `RectangularBMetric.isRectangularBMetric_one_branciariDist`, `RectangularBMetric.isComplete_branciariDist`, `RectangularBMetric.not_isBMetric_one_branciariDist`, `RectangularBMetric.convergesTo_branciariDist_false`, `RectangularBMetric.convergesTo_branciariDist_true`, `RectangularBMetric.exists_nonunique_limit_isRectangularBMetric`.
- `RectangularBMetric.StarPt`, `RectangularBMetric.starDist`, `RectangularBMetric.isRectangularBMetric_one_starDist`, `RectangularBMetric.not_isBMetric_one_starDist`, `RectangularBMetric.convergesTo_starDist_some`, `RectangularBMetric.not_isCauchySeq_starDist_some`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; [George, Radenović, Reshma & Shukla 2015](https://doi.org/10.22436/jnsa.008.06.11), *Rectangular b-metric space and contraction principles*; [Branciari 2000](https://doi.org/10.5486/pmd.2000.2133), *A fixed point theorem of Banach--Caccioppoli type on a class of generalized metric spaces*; [Roshan, Parvaneh & Kadelburg 2016](https://doi.org/10.15388/na.2016.5.4), *New fixed point results in b-rectangular metric spaces*


### Sequential Convergence and Asymptotic Bounds in Rectangular $b$-Metric Spaces

`PaperLib.Topology.BMetricSpace.RectangularSequences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BMetricSpace/RectangularSequences.lean) · 12 public theorems · 0 definitions · 764 lines

Building on `PaperLib.Topology.BMetricSpace.Rectangular`, this module develops the sequential limit-uniqueness criteria, asymptotic $\liminf$/$\limsup$ distortion inequalities, and non-Cauchy subsequence extraction principles for $b$-rectangular metric spaces $(X, d)$ with quadrilateral constant $s \ge 1$, under standard Lean axioms:

1. **Uniqueness of sequential limits**: although general injective sequences in a $1$-rectangular metric space can converge simultaneously to distinct limits (`RectangularBMetric.exists_nonunique_limit_isRectangularBMetric`), limits are unique whenever the sequence is Cauchy (`IsRectangularBMetric.convergesTo_unique_of_isCauchySeq`) or injective and asymptotically regular (`IsRectangularBMetric.convergesTo_unique_of_injective`).
2. **Two-sequence and one-sequence asymptotic distortion bounds**: under endpoint-avoidance hypotheses that keep intermediate quadrilateral vertices pairwise distinct, convergent sequences satisfy $\limsup_{n \to \infty} d(x_n, y_n) \le s\,d(l_x, l_y)$ unconditionally and $\frac{1}{s}\,d(l_x, l_y) \le \liminf_{n \to \infty} d(x_n, y_n)$ when $x_n \ne y_n$ eventually, while injective Cauchy convergent sequences satisfy the full two-sided distortion chain against any point $y \ne l$.
3. **Asymptotic subsequence extraction for injective non-Cauchy sequences**: any injective non-Cauchy sequence satisfying $d(x_n, x_{n+1}) \to 0$ and $d(x_n, x_{n+2}) \to 0$ admits positive integer index sequences $k + 1 \le m(k) < n(k)$ and a threshold $\varepsilon > 0$ along which the four cross-step distance sequences converge (and hence are bounded with matching $\liminf$ and $\limsup$) inside $[\varepsilon, s\varepsilon]$ and $[\varepsilon / s, s^2\varepsilon]$.

**Main declarations**

- `RectangularBMetric.IsRectangularBMetric.convergesTo_unique_of_isCauchySeq`, `RectangularBMetric.IsRectangularBMetric.convergesTo_unique_of_injective`.
- `RectangularBMetric.IsRectangularBMetric.isBoundedUnder_ge_dist`, `RectangularBMetric.IsRectangularBMetric.isBoundedUnder_le_dist`, `RectangularBMetric.IsRectangularBMetric.limsup_dist_le_mul`, `RectangularBMetric.IsRectangularBMetric.dist_div_le_liminf_of_ne`, `RectangularBMetric.IsRectangularBMetric.dist_div_le_liminf_le_limsup_le_mul_of_ne`.
- `RectangularBMetric.IsRectangularBMetric.isBoundedUnder_ge_dist_right`, `RectangularBMetric.IsRectangularBMetric.isBoundedUnder_le_dist_right`, `RectangularBMetric.IsRectangularBMetric.dist_div_le_liminf_le_limsup_le_mul_of_cauchySeq`.
- `RectangularBMetric.IsRectangularBMetric.exists_tendsto_nonCauchy_subseq`, `RectangularBMetric.IsRectangularBMetric.exists_nonCauchy_subseq`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; [Roshan, Parvaneh & Kadelburg 2016](https://doi.org/10.15388/na.2016.5.4), *New fixed point results in b-rectangular metric spaces*; [George, Radenović, Reshma & Shukla 2015](https://doi.org/10.22436/jnsa.008.06.11), *Rectangular b-metric space and contraction principles*; [Branciari 2000](https://doi.org/10.5486/pmd.2000.2133), *A fixed point theorem of Banach--Caccioppoli type on a class of generalized metric spaces*


