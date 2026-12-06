# Iterated Function System — PostCriticallyFinite – WeightedSkewProd

Area `PaperLib.Dynamics.IteratedFunctionSystem` of DeepMind's PaperLib: 105 modules, 4,210 public theorems, 655 definitions. This file is part 2 of 2 (21 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PostCriticallyFinite` | 147 | Post-Critically Finite Self-Similar Sets and Self-Similar Measures |
| `ProjectionEntropy` | 18 | Projection Entropy and Fiberwise Disintegration of Bernoulli Self-Similar Measures |
| `Rakotch` | 57 | Rakotch Iterated Function Systems and Weighted Skew-Product Contractions |
| `RandomErgodic` | 4 | Ergodic Theory of Average-Contractive Random Iterated Function Systems |
| `RandomIteration` | 107 | Random Iteration of Iterated Function Systems and Monge–Kantorovich Duality |
| `ReadBajraktarevic` | 102 | Partitioned-Domain Read–Bajraktarević Operators and Skew-Product Graph Attractors |
| `ScalingZeta` | 65 | Self-Similar Systems, Scaling Zeta Functions, Complex Dimensions, and Lower Similarity Dimension |
| `SelfAffine/Basic` | 63 | Expanding Matrices, Radix Coding Maps, and Self-Affine Attractors |
| `SelfAffine/ScalarTile` | 54 | Scalar Dilational Self-Affine Tiles and the Lagarias–Wang Characterization |
| `SelfAffine/Tile` | 55 | Integral Self-Affine Tiles, Affine Open Set Condition, and Similarity Pressure |
| `SelfSimilarDim` | 4 | Exact Dimensionality of 1D Bernoulli Self-Similar Measures |
| `SelfSimilarDimension` | 16 | Self-Similar Dimension, Open Set Condition Separation, and Moran's Formula |
| `SelfSimilarPillars` | 11 | Dimension, $L^q$-Spectrum, and Fourier Decay Pillars for 1D Self-Similar Systems |
| `ShiftSpace` | 90 | Non-Overlapping and Locally Finite Iterated Function Systems and the Metric Shift Space |
| `SignedSimilarity` | 36 | Signed 1D Similarity IFS, Strong Exponential Separation, and Lebesgue Equivalence |
| `SingularValue` | 28 | Enclosing Integral Self-Affine Tiles and Falconer's Singular Value Function |
| `StrictAttractor` | 80 | Topological Iterated Function Systems and Strict Vietoris Attractors |
| `StrongSeparation` | 39 | Strong Separation, Ahlfors Regularity, Exact Dimensionality, and Product Dimension |
| `TopologicalFractal` | 29 | Topological Fractals, Peano Continua, and Hata's Conjecture |
| `Transversality` | 2 | Derivative Transversality Covering and Zero-Dimension Exceptional Sets |
| `WeightedSkewProd` | 55 | Piecewise Closed-Cover Gluing and Weighted Skew-Product Metric Spaces |

### Post-Critically Finite Self-Similar Sets and Self-Similar Measures

`PaperLib.Dynamics.IteratedFunctionSystem.PostCriticallyFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/PostCriticallyFinite.lean) · 147 public theorems · 25 definitions · 1,490 lines

This module develops Kigami's symbolic and topological framework for post-critically finite (p.c.f.) self-similar sets extending `PaperLib.Dynamics.IteratedFunctionSystem.Hutchinson`, together with relative boundaries of open subsets and self-similar measures:

1. **Symbolic words, sequences, word maps, cells, and multinomial products**: finite words `Dynamics.Word`, length-$n$ word sets `Dynamics.wordsOfLength` and `Dynamics.wordsOfLengthFinset`, truncation `Dynamics.wordTruncate`, unilateral left shift `Dynamics.seqShift`, prefix restriction `Dynamics.seqRestrict`, prepending `Dynamics.seqPrepend` and `Dynamics.seqAppendWord`, iterated compositions `Dynamics.wordMap`, $n$-cells `Dynamics.ifsCell`, multiplicative weights `Dynamics.wordProd`, and the multinomial identity `Dynamics.sum_wordsOfLengthFinset_wordProd`.
2. **Coding maps, post-critically finite systems, and Kigami structure theorems**: symbolic coding maps `Dynamics.IsCodingMap` with existence and uniqueness `Dynamics.existsUnique_codingMap`, critical/post-critical sets `Dynamics.criticalOverlap`, `Dynamics.criticalSet`, `Dynamics.postCriticalSet`, boundary `Dynamics.ifsBoundary`, vertex hierarchies `Dynamics.ifsVertexSet` and `Dynamics.allVertices`, cell neighborhoods `Dynamics.pointNbhd`, injectivity `Dynamics.IsInjectiveIFS`, p.c.f. predicate `Dynamics.IsPcfIFS`, cell intersection formula `Dynamics.ifsCell_inter_ifsCell_eq_of_ne`, unique cell containment away from $V_1$ `Dynamics.existsUnique_mem_ifsCell_of_notMem_ifsVertexSet_one`, relative boundaries `Dynamics.relBoundary` with connectedness and cell-localization theorems, uniform neighborhood shrinking `Dynamics.eventually_pointNbhd_subset_ball`, and vertex density `Dynamics.closure_allVertices_eq`.
3. **Self-similar measures and dyadic witnesses**: `Dynamics.IsSelfSimilarMeasure`, exact cell-measure identities (`measureReal_image_wordMap`, `measureReal_ifsCell`, `measureReal_ifsCell_of_uniform`), and positive/negative witnesses on $[0, 1] \subseteq \mathbb{R}$.

**Main declarations**

- `Dynamics.Word`, `Dynamics.wordsOfLength`, `Dynamics.wordsOfLengthFinset`, `Dynamics.wordTruncate`, `Dynamics.seqShift`, `Dynamics.seqRestrict`, `Dynamics.seqPrepend`, `Dynamics.seqAppendWord`, `Dynamics.wordMap`, `Dynamics.ifsCell`, `Dynamics.wordProd`, `Dynamics.sum_wordsOfLengthFinset_wordProd`: symbolic words, sequence operations, word maps, $n$-cells, and multiplicative word weights.
- `Dynamics.IsCodingMap`, `Dynamics.existsUnique_codingMap`, `Dynamics.criticalOverlap`, `Dynamics.criticalSet`, `Dynamics.postCriticalSet`, `Dynamics.ifsBoundary`, `Dynamics.ifsVertexSet`, `Dynamics.allVertices`, `Dynamics.pointNbhd`, `Dynamics.IsInjectiveIFS`, `Dynamics.IsPcfIFS`: Kigami coding maps, critical/post-critical sets, boundary, vertex sets, cell neighborhoods, and p.c.f. IFS predicates.
- `Dynamics.ifsVertexSet_eq_iUnion_ifsBoundary`, `Dynamics.attractor_eq_iUnion_ifsCell`, `Dynamics.image_allVertices_subset`, `Dynamics.monotone_ifsVertexSet_of_boundary_subset`, `Dynamics.monotone_ifsVertexSet`, `Dynamics.ifsBoundary_nonempty_of_isPreconnected`, `Dynamics.ifsCell_inter_ifsCell_eq_of_ne`, `Dynamics.existsUnique_mem_ifsCell_of_notMem_ifsVertexSet_one`, `Dynamics.relBoundary`, `Dynamics.subset_or_relBoundary_inter_nonempty_of_isPreconnected`, `Dynamics.image_relBoundary_subset_of_inter_eq`, `Dynamics.exists_ifsCell_inter_nonempty_of_mem_relBoundary`, `Dynamics.mem_image_relBoundary_of_inter_eq`, `Dynamics.eventually_pointNbhd_subset_ball`, `Dynamics.closure_allVertices_eq`: core Kigami structural, topological, and relative-boundary theorems.
- `Dynamics.IsSelfSimilarMeasure`, `Dynamics.IsSelfSimilarMeasure.measureReal_image_wordMap`, `Dynamics.IsSelfSimilarMeasure.measureReal_ifsCell`, `Dynamics.IsSelfSimilarMeasure.measureReal_ifsCell_of_uniform`, `Dynamics.dyadicIFS`, `Dynamics.dyadicCodingMap`: self-similar measures and dyadic $[0, 1]$ witnesses.

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Edgar 1990](https://doi.org/10.1007/978-1-4757-4134-6), *Measure, Topology, and Fractal Geometry*; [Kigami 2001](https://doi.org/10.1017/cbo9780511470943), *Analysis on Fractals*; [Kigami 1993](https://doi.org/10.1090/s0002-9947-1993-1076617-1), *Harmonic calculus on p.c.f. self-similar sets*; [Hutchinson 1981](https://doi.org/10.1512/iumj.1981.30.30055), *Fractals and Self Similarity*


### Projection Entropy and Fiberwise Disintegration of Bernoulli Self-Similar Measures

`PaperLib.Dynamics.IteratedFunctionSystem.ProjectionEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/ProjectionEntropy.lean) · 18 public theorems · 2 definitions · 949 lines

This module develops one-cylinder partitions, projection entropy for measurable projections of one-sided Bernoulli measures on `ℕ → ι`, and exact fiberwise disintegration along affine similarity coding maps:

- `Dynamics.cylinderOnePartition`: the finite 1-cylinder partition of `ℕ → ι` into coordinate-0 fibers `{ω : ℕ → ι | ω 0 = i}`, together with measurability and Bernoulli partition entropy `Dynamics.partitionEntropy_bernoulliSymMeasure_cylinderOnePartition`.
- `Dynamics.bernoulliProjectionEntropy`: the projection entropy `h_p - ∫ condInfoFun (comap π) (bernoulliSymMeasure p) (cylinderOnePartition ι)`, together with integrability (`Dynamics.integrable_condInfoFun_comap`), bounds (`Dynamics.bernoulliProjectionEntropy_nonneg`, `Dynamics.bernoulliProjectionEntropy_le_entropy`), and preservation `bernoulliProjectionEntropy p π = h_p` for continuous a.e.-injective projections into a Hausdorff Borel space (`Dynamics.bernoulliProjectionEntropy_eq_of_ae_injOn`).
- `Dynamics.condInfoFun_eq_neg_log_condDistrib_ae`: identification of `condInfoFun` with the negative log of the regular conditional probability kernel `ProbabilityTheory.condDistrib`.
- `Dynamics.bernoulliSymMeasure_restrict_cylinderOne` and `Dynamics.condDistrib_bernoulliSymMeasure_restrict_cylinderOne_ae`: restriction identity and self-similar fiberwise disintegration recursion for `Dynamics.affineSimCodingMap`.
- `Dynamics.exists_nontrivial_bernoulliProjectionEntropy_zero_and_pos`: separation witness on a nontrivial finite alphabet exhibiting both zero and strictly positive (`log 2`) projection entropy.

**Public declarations** (extracted from source; the module docstring lists none)

`isProbabilityMeasure_bernoulliSymMeasure`, `isFiniteMeasure_bernoulliSymMeasure`, `cylinderOnePartition`, `partitionEntropy_bernoulliSymMeasure_cylinderOnePartition`, `bernoulliProjectionEntropy`, `integrable_condInfoFun_comap`, `integral_condInfoFun_comap_le`, `bernoulliProjectionEntropy_nonneg`, `bernoulliProjectionEntropy_le_entropy`, `bernoulliProjectionEntropy_const`, `bernoulliProjectionEntropy_eq_of_ae_injOn`, `condInfoFun_eq_neg_log_condDistrib_ae`, `bernoulliSymMeasure_restrict_cylinderOne`, `condDistrib_bernoulliSymMeasure_restrict_cylinderOne_ae`, `exists_nontrivial_bernoulliProjectionEntropy_zero_and_pos`

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Bárány, Simon & Solomyak 2023](https://doi.org/10.1090/surv/276), *Self-similar and Self-affine Sets and Measures*; [Feng & Hu 2009](https://doi.org/10.1002/cpa.20276), *Dimension theory of iterated function systems*; [Hochman 2014](https://doi.org/10.4007/annals.2014.180.2.7), *On self-similar sets with overlaps and inverse theorems for entropy*; [Falconer & Jin 2014](https://doi.org/10.1112/jlms/jdu031), *Exact dimensionality and projections of random self-similar measures and sets*


### Rakotch Iterated Function Systems and Weighted Skew-Product Contractions

`PaperLib.Dynamics.IteratedFunctionSystem.Rakotch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/Rakotch.lean) · 57 public theorems · 7 definitions · 788 lines

Flags: 2 formalization caveats

This module extends Hutchinson's iterated function system theory from Banach contractions to nonlinear Rakotch contractions and establishes uniform Rakotch contractivity for nonlinear skew-product couplings on `Dynamics.WeightedSkewProd`:

1. **Hausdorff image envelope bound and Rakotch IFSs**: the compact-hyperspace bound `PaperLib.TopologicalSpace.NonemptyCompacts.dist_map_le_rakotchEnvelope` bounding `dist (A.map T hT.continuous) (B.map T hT.continuous)` by `rakotchEnvelope ψ (dist A B)`, indexed Rakotch iterated function systems `PaperLib.Dynamics.IsRakotchIFS`, branch continuity, the hyperbolic-to-Rakotch bridge `PaperLib.Dynamics.IsHyperbolicIFS.isRakotchIFS`, and Rakotch contractivity of `Dynamics.hutchinsonOp` (`PaperLib.Dynamics.isRakotchContractionWith_hutchinsonOp` and `PaperLib.Dynamics.isRakotchContraction_hutchinsonOp`).
2. **Unique nonempty compact attractors and homeomorphic conjugacy transfer**: the hyperspace attractor `PaperLib.Dynamics.IsRakotchIFS.attractor` with fixed-point uniqueness, set-level self-similarity, Hausdorff iterate convergence, coherence with hyperbolic attractors, set-level existence and uniqueness `PaperLib.Dynamics.IsRakotchIFS.existsUnique_attractor_set`, and homeomorphic conjugacy transfer `PaperLib.Dynamics.existsUnique_attractor_set_of_homeomorph`.
3. **Weighted skew-product Rakotch contractions and separating witnesses**: the canonical skew weight `PaperLib.Dynamics.rakotchSkewWeight`, the skew-product coupling wrapper `PaperLib.Dynamics.weightedSkewCoupling`, the uniform regularized secant-slope gauge `PaperLib.Dynamics.rakotchSkewGauge`, uniform Rakotch contractivity `PaperLib.Dynamics.isRakotchContractionWith_weightedSkewCoupling` and `PaperLib.Dynamics.isRakotchIFS_weightedSkewCoupling`, direct-product attractor existence and uniqueness `PaperLib.Dynamics.existsUnique_attractor_set_skewProd`, and concrete positive and negative witnesses on `Set.Icc (0 : ℝ) 1`, `ℝ`, and `Dynamics.WeightedSkewProd ℝ ℝ (1 / 8)`.

**Main definitions**

- `PaperLib.Dynamics.IsRakotchIFS`: indexed Rakotch iterated function system predicate.
- `PaperLib.Dynamics.IsRakotchIFS.attractor`: unique nonempty compact attractor of a finite nonempty Rakotch IFS on a nonempty complete metric space.
- `PaperLib.Dynamics.rakotchSkewWeight`: canonical skew-product weight $(1 - \alpha) / (2(C + 1))$.
- `PaperLib.Dynamics.weightedSkewCoupling`: skew-product coupling map $(t, x) \mapsto (L(t), F(t, x))$ on `Dynamics.WeightedSkewProd`.
- `PaperLib.Dynamics.rakotchSkewGauge`: uniform skew-product Rakotch gauge.

**Main results**

- `PaperLib.TopologicalSpace.NonemptyCompacts.dist_map_le_rakotchEnvelope`: Hausdorff image bound under `FixedPoint.rakotchEnvelope` for a Rakotch contraction on a metric space.
- `PaperLib.Dynamics.IsHyperbolicIFS.isRakotchIFS`, `PaperLib.Dynamics.isRakotchContractionWith_hutchinsonOp`, `PaperLib.Dynamics.isRakotchContraction_hutchinsonOp`: hyperbolic-to-Rakotch bridge and Rakotch contractivity of the Hutchinson union operator.
- `PaperLib.Dynamics.IsRakotchIFS.existsUnique_fixedPoint_hutchinsonOp`, `PaperLib.Dynamics.IsRakotchIFS.hutchinsonOp_attractor`, `PaperLib.Dynamics.IsRakotchIFS.iUnion_image_attractor`, `PaperLib.Dynamics.IsRakotchIFS.eq_attractor_of_iUnion_image_eq`, `PaperLib.Dynamics.IsHyperbolicIFS.isRakotchIFS_attractor_eq`, `PaperLib.Dynamics.IsRakotchIFS.tendsto_iterate_hutchinsonOp`, `PaperLib.Dynamics.IsRakotchIFS.existsUnique_attractor_set`, `PaperLib.Dynamics.IsRakotchIFS.eq_coe_attractor_of_set_eq`, `PaperLib.Dynamics.IsRakotchIFS.eq_image_attractor_of_homeomorph`, `PaperLib.Dynamics.existsUnique_attractor_set_of_homeomorph`: hyperspace, set-level, and homeomorphically conjugate unique nonempty compact attractors.
- `PaperLib.Dynamics.isRakotchGauge_rakotchSkewGauge`, `PaperLib.Dynamics.weightedSkewDist_le_rakotchSkewGauge`, `PaperLib.Dynamics.isRakotchContractionWith_weightedSkewCoupling`, `PaperLib.Dynamics.isRakotchContractionWith_weightedSkewCoupling_rakotchSkewWeight`, `PaperLib.Dynamics.isRakotchIFS_weightedSkewCoupling`, `PaperLib.Dynamics.isRakotchIFS_weightedSkewCoupling_rakotchSkewWeight`, `PaperLib.Dynamics.existsUnique_attractor_set_skewProd`: weighted skew-product Rakotch contractions and product attractors.

**Sources**: [Massopust 2016](https://doi.org/10.1016/c2015-0-01882-2), *Fractal Functions, Fractal Surfaces, and Wavelets*; [Edgar 1990](https://doi.org/10.1007/978-1-4757-4134-6), *Measure, Topology, and Fractal Geometry*; [Rakotch 1962](https://doi.org/10.1090/s0002-9939-1962-0148046-1), *A note on contractive mappings*; [Barnsley 1986](https://doi.org/10.1007/bf01893434), *Fractal functions and interpolation*


### Ergodic Theory of Average-Contractive Random Iterated Function Systems

`PaperLib.Dynamics.IteratedFunctionSystem.RandomErgodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/RandomErgodic.lean) · 4 public theorems · 3 definitions · 836 lines

This module establishes the quenched Birkhoff ergodic theorem for average-contractive random iterated function systems (`PaperLib.Dynamics.IteratedFunctionSystem.RandomIteration`) and instantiates the complete theory on a concrete two-branch dyadic affine system on `[0, 1]`:

1. **Forward random orbits and quenched Birkhoff ergodic theorem**: `Dynamics.iifsRandomOrbit`, Poisson's equation for the transfer operator on Lipschitz observables, pairwise orthogonal martingale differences in $L^2(p^{\otimes \mathbb{N}})$, Borel–Cantelli concentration along square times, and `Dynamics.tendsto_birkhoffAverage_iifsRandomOrbit` for arbitrary continuous observables via Moreau–Yosida infimal-convolution approximation.
2. **Concrete dyadic affine system on `[0, 1]`**: `Dynamics.dyadicUnitIFS`, `Dynamics.dyadicFairBernoulli`, verification of average contractivity, diameter-diminishing property, attractor identification `Dynamics.ajsAttractor_dyadicUnitIFS`, coincidence of the Mendivil and Arbieto–Junqueira–Santiago measures, support equality, and ergodic convergence.

**Main declarations**

- `Dynamics.iifsRandomOrbit`, `Dynamics.tendsto_birkhoffAverage_iifsRandomOrbit`, `Dynamics.tendsto_birkhoffAverage_iifsRandomOrbit_of_lipschitzWith`
- `Dynamics.dyadicUnitIFS`, `Dynamics.dyadicFairBernoulli`, `Dynamics.isContractiveOnAverageWith_dyadicUnitIFS`, `Dynamics.isDiameterDiminishing_dyadicUnitIFS`, `Dynamics.ajsAttractor_dyadicUnitIFS`, `Dynamics.mendivilHutchinsonMeasure_eq_ajsHutchinsonMeasure_dyadicUnitIFS`, `Dynamics.support_dyadicUnitHutchinsonMeasure`, `Dynamics.tendsto_birkhoffAverage_dyadicUnitIFS`

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Kakutani 1951](https://doi.org/10.1525/9780520411586-019), *Random Ergodic Theorems and Markoff Processes with a Stable Distribution*; [Barnsley, Demko, Elton & Geronimo 1988](https://openalex.org/W1646650272), *Invariant measures for Markov processes arising from iterated function systems with place-dependent probabilities*; [Beck & Schwartz 1957](https://doi.org/10.1090/s0002-9939-1957-0098162-6), *A Vector-Valued Random Ergodic Theorem*; [Barnsley & Vince 2010](https://doi.org/10.1017/s0143385710000428), *The chaos game on a general iterated function system*


### Random Iteration of Iterated Function Systems and Monge–Kantorovich Duality

`PaperLib.Dynamics.IteratedFunctionSystem.RandomIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/RandomIteration.lean) · 107 public theorems · 15 definitions · 1,376 lines

This module develops the measure-theoretic and topological foundations of iterated function systems driven by random parameter laws:

1. **Real Monge–Kantorovich duality and compact Wasserstein bridge**: Lipschitz integrability, the real supremum formula `Dynamics.wassersteinOne_dist_eq_sSup_abs`, dual upper and lower bounds, `Dynamics.homeomorphWassersteinOneOfCompact`, and `Dynamics.mongeKantorovichDist`.
2. **Transfer and Markov operators and Mendivil's theorem**: `Dynamics.iifsTransferOp`, `Dynamics.iifsMarkovOp`, Markov–transfer duality, `Dynamics.IsContractiveOnAverageWith`, and `Dynamics.mendivilHutchinsonMeasure` with geometric convergence.
3. **Weakly hyperbolic (diameter-diminishing) systems**: `Dynamics.iifsCylinderPrefix`, `Dynamics.IsDiameterDiminishing`, `Dynamics.ajsCodingMap`, `Dynamics.ajsAttractor`, and `Dynamics.ajsHutchinsonMeasure` (Arbieto–Junqueira–Santiago 2016).

**Main declarations**

- `Dynamics.wassersteinOne_dist_eq_sSup_abs`, `Dynamics.abs_integral_sub_le_wassersteinOne_dist`, `Dynamics.wassersteinOne_dist_le_of_forall_lipschitzWith_one`, `Dynamics.equivWassersteinOneOfCompact`, `Dynamics.homeomorphWassersteinOneOfCompact`, `Dynamics.mongeKantorovichDist`, `Dynamics.mongeKantorovichDist_eq_sSup_abs`
- `Dynamics.iifsTransferOp`, `Dynamics.iifsMarkovOp`, `Dynamics.IsContractiveOnAverageWith`, `Dynamics.mendivilHutchinsonMeasure`
- `Dynamics.iifsCylinderPrefix`, `Dynamics.IsDiameterDiminishing`, `Dynamics.ajsCodingMap`, `Dynamics.ajsAttractor`, `Dynamics.ajsHutchinsonMeasure`

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Edgar 1990](https://doi.org/10.1007/978-1-4757-4134-6), *Measure, Topology, and Fractal Geometry*; [Barnsley, Demko, Elton & Geronimo 1988](https://openalex.org/W1646650272), *Invariant measures for Markov processes arising from iterated function systems with place-dependent probabilities*; [Mendivil 1998](https://doi.org/10.1216/rmjm/1181071754), *A Generalization of IFS with Probabilities to Infinitely Many Maps*; [Barnsley & Vince 2010](https://doi.org/10.1017/s0143385710000428), *The chaos game on a general iterated function system*; [Barnsley & Demko 1985](https://doi.org/10.1098/rspa.1985.0057), *Iterated function systems and the global construction of fractals*


### Partitioned-Domain Read–Bajraktarević Operators and Skew-Product Graph Attractors

`PaperLib.Dynamics.IteratedFunctionSystem.ReadBajraktarevic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/ReadBajraktarevic.lean) · 102 public theorems · 20 definitions · 1,034 lines

This module develops partitioned-domain Read–Bajraktarević (RB) functional operators over compact subsets $D \subseteq X$ taking values in real normed and Banach spaces $E$, Banach contraction on closed affine interpolation subspaces of bounded continuous functions $C_b(D, E)$, concrete two-branch positive and bidirectional independence witnesses on $[0, 2] \subseteq \mathbb{R}$, and skew-product graph invariance and weighted attractor identifications on $X \times_\theta E$.

**Main declarations**

- `Dynamics.rbVerticalMap`, `Dynamics.rbSkewMap`, `Dynamics.rbBranch`, `Dynamics.rbOperator`, `Dynamics.IsRBVerticallyContractive`, `Dynamics.rbMaxScale`, `Dynamics.IsRBCompatible`.
- `Dynamics.IsRBCompatible.rbOperator_eq_rbBranch`, `Dynamics.IsRBCompatible.rbOperator_domainMap`, `Dynamics.IsRBCompatible.rbOperator_interp`, `Dynamics.IsRBCompatible.continuousOn_rbOperator`.
- `Dynamics.rbInterpSpace`, `Dynamics.rbExtendInterp`, `Dynamics.IsRBCompatible.restrictedOp`, `Dynamics.IsRBCompatible.lipschitzWith_restrictedOp`, `Dynamics.IsRBCompatible.contractingWith_restrictedOp`, `Dynamics.IsRBCompatible.fixedPoint`, `Dynamics.IsRBCompatible.existsUnique_fixedPoint`, `Dynamics.IsRBCompatible.fif`, `Dynamics.IsRBCompatible.eqOn_fif_iff`.
- `Dynamics.isRBCompatible_rbTwoBranch`, `Dynamics.isRBVerticallyContractive_rbTwoBranch`, `Dynamics.fif_rbTwoBranch_eq_self`, `Dynamics.isRBCompatible_rbTwoBranchExpanding`, `Dynamics.not_isRBVerticallyContractive_rbTwoBranchExpanding`, `Dynamics.not_isRBCompatible_rbTwoBranchShifted`, `Dynamics.exists_isRBCompatible_and_not_isRBVerticallyContractive`, `Dynamics.exists_isRBVerticallyContractive_and_not_isRBCompatible`.
- `Dynamics.IsRBCompatible.fifGraph`, `Dynamics.IsRBCompatible.iUnion_rbSkewMap_fifGraph_eq`, `Dynamics.IsRBCompatible.graphCompacts`, `Dynamics.IsRBCompatible.graphCompacts_eq_attractor`, `Dynamics.IsRBCompatible.map_symm_graphCompacts_eq_attractor`, `Dynamics.IsRBCompatible.image_attractor_eq_fifGraph`, `Dynamics.rbWeightedSkewMap`, `Dynamics.isHyperbolicIFSWith_weightedSkewMap`, `Dynamics.isHyperbolicIFS_weightedSkewMap`, `Dynamics.IsRBCompatible.weightedGraphCompacts_eq_attractor`, `Dynamics.IsRBCompatible.toProd_image_attractor_eq_fifGraph`.

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Edgar 1990](https://doi.org/10.1007/978-1-4757-4134-6), *Measure, Topology, and Fractal Geometry*; [Massopust 2016](https://doi.org/10.1016/c2015-0-01882-2), *Fractal Functions, Fractal Surfaces, and Wavelets*; [Barnsley 1986](https://doi.org/10.1007/bf01893434), *Fractal functions and interpolation*; [Wang & Yu 2013](https://doi.org/10.1016/j.jat.2013.07.008), *Fractal interpolation functions with variable parameters and their analytical properties*


### Self-Similar Systems, Scaling Zeta Functions, Complex Dimensions, and Lower Similarity Dimension

`PaperLib.Dynamics.IteratedFunctionSystem.ScalingZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/ScalingZeta.lean) · 65 public theorems · 14 definitions · 924 lines

Flags: 4 formalization caveats

This module develops foundational definitions and analytic properties for self-similar iterated function systems, lattice and nonlattice contraction ratio families, linear scaling operators, scaling Dirichlet polynomials and zeta functions, complex dimensions, and the lower similarity dimension:

1. **Self-similar systems and self-similar sets**: `Dynamics.IsSelfSimilarSystem` for finite families of contracting similarities on a metric space, its embedding into hyperbolic IFSs (`Dynamics.IsSelfSimilarSystem.toIsHyperbolicIFS`), and `Dynamics.IsSelfSimilarSet` for compact attractors of finite nonempty self-similar systems in Euclidean space `EuclideanSpace ℝ (Fin N)`.
2. **Lattice and nonlattice contraction ratios**: `Dynamics.IsLatticeRatios` and `Dynamics.IsNonlatticeRatios`, closure of constant ratio families (`Dynamics.isLatticeRatios_const`), and the rational-power relation `Dynamics.IsLatticeRatios.exists_pow_eq_pow`.
3. **Dilation and scaling operators**: `Dynamics.dilationOp`, `Dynamics.scalingOp`, and `Dynamics.systemScalingOp`, with composition and linearity identities.
4. **Scaling Dirichlet polynomials, scaling zeta functions, and complex dimensions**: `Dynamics.scalingDirichletPoly`, `Dynamics.scalingZeta`, `Dynamics.systemScalingZeta`, `Dynamics.scalingComplexDims`, and `Dynamics.systemComplexDims`, together with the upper abscissa bound `Dynamics.re_le_similarityDim_of_mem_systemComplexDims`.
5. **Lower similarity pressure and lower similarity dimension**: `Dynamics.lowerSimilarityPressure` and `Dynamics.lowerSimilarityDim`, with strict monotonicity, continuity, asymptotic limits, unique root existence, homogeneity identity `Dynamics.lowerSimilarityDim_const`, ordering `Dynamics.lowerSimilarityDim_le_similarityDim`, and the lower abscissa bound `Dynamics.lowerSimilarityDim_le_re_of_mem_systemComplexDims`.
6. **Concrete non-vacuity witnesses**: middle-thirds Cantor ratios and Euclidean attractor, dyadic two-ratio lattice `![1 / 2, 1 / 4]`, and nonlattice two-ratio family `![1 / 2, 1 / 3]`.

**Main definitions**

- `Dynamics.IsSelfSimilarSystem`, `Dynamics.IsSelfSimilarSet`: self-similar iterated function systems on a metric space and their Euclidean compact attractors.
- `Dynamics.IsLatticeRatios`, `Dynamics.IsNonlatticeRatios`: lattice and nonlattice contraction ratio families.
- `Dynamics.dilationOp`, `Dynamics.scalingOp`, `Dynamics.systemScalingOp`: dilation and weighted or system scaling operators on functions `ℝ → E`.
- `Dynamics.scalingDirichletPoly`, `Dynamics.scalingZeta`, `Dynamics.systemScalingZeta`, `Dynamics.scalingComplexDims`, `Dynamics.systemComplexDims`: scaling Dirichlet polynomials, scaling zeta functions, and complex dimensions.
- `Dynamics.lowerSimilarityPressure`, `Dynamics.lowerSimilarityDim`: lower similarity pressure and lower similarity dimension.

**Main results**

- `Dynamics.IsSelfSimilarSystem.toIsHyperbolicIFS`, `Dynamics.IsSelfSimilarSet.isCompact`, `Dynamics.IsSelfSimilarSet.nonempty`: hyperbolicity and attractor compactness/nonemptiness.
- `Dynamics.isLatticeRatios_const`, `Dynamics.IsLatticeRatios.exists_pow_eq_pow`: constant lattice families and rational-power commensurability.
- `Dynamics.dilationOp_one`, `Dynamics.dilationOp_comp`, `Dynamics.scalingOp_add`, `Dynamics.scalingOp_smul`, `Dynamics.systemScalingOp_eq_scalingOp`: algebraic scaling laws.
- `Dynamics.norm_sum_cpow_lt_one_of_similarityDim_lt_re`, `Dynamics.similarityDim_mem_systemComplexDims`, `Dynamics.re_le_similarityDim_of_mem_systemComplexDims`: Dirichlet norm contraction above the similarity dimension and upper abscissa bound for complex dimensions.
- `Dynamics.strictMono_lowerSimilarityPressure`, `Dynamics.continuous_lowerSimilarityPressure`, `Dynamics.tendsto_lowerSimilarityPressure_atBot`, `Dynamics.tendsto_lowerSimilarityPressure_atTop`, `Dynamics.existsUnique_lowerSimilarityPressure_eq_one`, `Dynamics.lowerSimilarityPressure_lowerSimilarityDim_eq_one`, `Dynamics.eq_lowerSimilarityDim_of_lowerSimilarityPressure_eq_one`, `Dynamics.lowerSimilarityDim_const`, `Dynamics.lowerSimilarityDim_le_similarityDim`, `Dynamics.lowerSimilarityDim_le_re_of_mem_systemComplexDims`: analytic properties of lower similarity pressure, coincidence on constant ratios, ordering, and lower abscissa bound.
- `Dynamics.isLatticeRatios_cantorRatios`, `Dynamics.lowerSimilarityDim_cantorRatios`, `Dynamics.isLatticeRatios_half_quarter`, `Dynamics.isNonlatticeRatios_half_third`, `Dynamics.exists_isSelfSimilarSet`: concrete lattice, nonlattice, and Euclidean witnesses.

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Edgar 1990](https://doi.org/10.1007/978-1-4757-4134-6), *Measure, Topology, and Fractal Geometry*; [Lapidus & van Frankenhuijsen 2006](https://doi.org/10.1007/978-0-387-35208-4), *Fractal Geometry, Complex Dimensions and Zeta Functions*; [Moran 1946](https://doi.org/10.1017/s0305004100022684), *Additive functions of intervals and Hausdorff measure*; [Hutchinson 1981](https://doi.org/10.1512/iumj.1981.30.30055), *Fractals and Self Similarity*


### Expanding Matrices, Radix Coding Maps, and Self-Affine Attractors

`PaperLib.Dynamics.IteratedFunctionSystem.SelfAffine.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/SelfAffine/Basic.lean) · 63 public theorems · 10 definitions · 704 lines

Flags: 3 formalization caveats

This module develops expanding real matrices, affine iterated function systems, radix coding series and partial sums, self-affine attractors and their Hutchinson invariance and uniqueness, level-$k$ digit aggregations, and linear conjugation:

1. **Expanding matrices and affine maps**: continuous linear maps `Dynamics.matrixToCLM` and `Dynamics.matrixInvCLM` on $\mathbb{R}^n$ (`Fin n → ℝ`), `Dynamics.IsExpandingMatrix`, scalar dilations $m I_n$ ($m > 1$), power and conjugation closure `Dynamics.IsExpandingMatrix.pow` and `Dynamics.IsExpandingMatrix.conj`, and `Dynamics.affineIFSMap` ($f_{T, a}(x) = T^{-1}(x + a)$).
2. **Radix coding series, self-affine attractors, and Hutchinson bridge**: partial sums `Dynamics.radixPartialSum`, infinite series `Dynamics.radixCodingMap` and `Dynamics.selfAffineCodingMap`, `Dynamics.selfAffineAttractor`, level-$k$ digits `Dynamics.levelDigit` and `Dynamics.levelDigitSet`, convergence, continuity, shift equivariance, compactness, uniqueness `Dynamics.eq_selfAffineAttractor_of_isCompact_fixed`, bridge `Dynamics.selfAffineAttractor_eq_ifsAttractor` to `Dynamics.IsHyperbolicIFS.attractor`, level-$k$ invariance `Dynamics.selfAffineAttractor_pow_levelDigitSet`, and conjugation `Dynamics.selfAffineAttractor_conj`.

**Main declarations**

- `Dynamics.matrixToCLM`, `Dynamics.matrixInvCLM`, `Dynamics.IsExpandingMatrix`, `Dynamics.IsExpandingMatrix.pow`, `Dynamics.IsExpandingMatrix.conj`, `Dynamics.affineIFSMap`, `Dynamics.affineIFSMap_smul_one_apply`, `Dynamics.inv_pow_eq_pow_inv`, `Dynamics.inv_pow_mul_pow`: expanding matrices, affine maps, and inverse powers.
- `Dynamics.radixPartialSum`, `Dynamics.radixCodingMap`, `Dynamics.selfAffineCodingMap`, `Dynamics.selfAffineAttractor`, `Dynamics.levelDigit`, `Dynamics.levelDigitSet`, `Dynamics.summable_radixCoding_term`, `Dynamics.tendsto_radixPartialSum_add`, `Dynamics.continuous_selfAffineCodingMap`, `Dynamics.radixCodingMap_cons`, `Dynamics.radixCodingMap_const`, `Dynamics.isCompact_selfAffineAttractor`, `Dynamics.isBounded_selfAffineAttractor`, `Dynamics.selfAffineAttractor_nonempty`, `Dynamics.selfAffineAttractor_eq_biUnion_affineIFSMap`, `Dynamics.fixed_eq_biUnion_levelDigitSet`, `Dynamics.eq_selfAffineAttractor_of_isCompact_fixed`, `Dynamics.isHyperbolicIFSWith_affineIFSMap`, `Dynamics.selfAffineAttractor_eq_ifsAttractor`, `Dynamics.selfAffineAttractor_pow_levelDigitSet`, `Dynamics.selfAffineAttractor_conj`: radix coding maps, self-affine attractors, Hutchinson bridge, level-$k$ aggregation, and conjugation.

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Bárány, Simon & Solomyak 2023](https://doi.org/10.1090/surv/276), *Self-similar and Self-affine Sets and Measures*; [Lagarias & Wang 1996](https://doi.org/10.1112/jlms/54.1.161), *Integral self-affine tiles in R^n I. Standard and nonstandard digit sets*; [Bandt 1991](https://doi.org/10.1090/s0002-9939-1991-1036982-1), *Self-similar sets. V. Integer matrices and fractal tilings of R^n*; [Falconer 1988](https://doi.org/10.1017/s0305004100064926), *The Hausdorff dimension of self-affine fractals*


### Scalar Dilational Self-Affine Tiles and the Lagarias–Wang Characterization

`PaperLib.Dynamics.IteratedFunctionSystem.SelfAffine.ScalarTile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/SelfAffine/ScalarTile.lean) · 54 public theorems · 6 definitions · 1,472 lines

Scalar dilational self-affine attractors $K = F(k I_n, D) \subseteq \mathbb{R}^n$ ($k \ge 2$), radix expansion sets, differenced digit sets, uniform discreteness, `Dynamics.scalarTile_tfae`, and `Dynamics.volume_scalarTile_pos_of_complete_residue` (building on `SelfAffine.Tile`).

**Main declarations**

- `Dynamics.scalarTile`, `Dynamics.isCompact_scalarTile`, `Dynamics.scalarTile_nonempty`, `Dynamics.zero_mem_scalarTile`, `Dynamics.scalarTile_eq_biUnion`, `Dynamics.eq_scalarTile_of_isCompact_fixed`, `Dynamics.k_smul_scalarTile`, `Dynamics.scalarTile_ncard_lt_volume_zero`, `Dynamics.linearMap_image_scalarTile`, `Dynamics.vadd_image_scalarTile`, `Dynamics.scalarTile_affineEquiv_eq`, `Dynamics.volume_scalarTile_affineEquiv_pos_iff`, `Dynamics.scalarTile_affineEquiv_volume_eq_zero_iff`.
- `Dynamics.radixExpansionEval`, `Dynamics.radixExpansionSet`, `Dynamics.k_pow_smul_scalarTile`, `Dynamics.totalRadixExpansionSet`, `Dynamics.differencedDigitSet`, `Dynamics.noninj_radixExpansion_iff_zero_mem_differenced`.
- `Dynamics.IsUniformlyDiscrete`, `Dynamics.IsUniformlyDiscrete.image_linearEquiv`, `Dynamics.isUniformlyDiscrete_of_isIntegralVectorSet`, `Dynamics.not_isUniformlyDiscrete_totalRadixExpansionSet_iff`.
- `Dynamics.scalarTile_tfae`, `Dynamics.volume_scalarTile_pos_of_complete_residue`, `Dynamics.scalarTile_standardCubeDigitSet_pos`, `Dynamics.scalarTile_noncontiguous_complete_residue_pos`, `Dynamics.scalarTile_duplicate_radix_volume_zero`, `Dynamics.scalarTile_cantor_volume_zero`, `Dynamics.isUniformlyDiscrete_int_range`, `Dynamics.not_isUniformlyDiscrete_inv_succ`.

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Bárány, Simon & Solomyak 2023](https://doi.org/10.1090/surv/276), *Self-similar and Self-affine Sets and Measures*; [Lagarias & Wang 1996](https://doi.org/10.1112/jlms/54.1.161), *Integral self-affine tiles in R^n I. Standard and nonstandard digit sets*; [Bandt 1991](https://doi.org/10.1090/s0002-9939-1991-1036982-1), *Self-similar sets. V. Integer matrices and fractal tilings of R^n*; [Hutchinson 1981](https://doi.org/10.1512/iumj.1981.30.30055), *Fractals and Self Similarity*


### Integral Self-Affine Tiles, Affine Open Set Condition, and Similarity Pressure

`PaperLib.Dynamics.IteratedFunctionSystem.SelfAffine.Tile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/SelfAffine/Tile.lean) · 55 public theorems · 7 definitions · 545 lines

This module develops integral self-affine pairs and tiles, the affine Open Set Condition, Moran's similarity pressure function and dimension root, and standard $m$-ary hypercube tiles building on `PaperLib.Dynamics.IteratedFunctionSystem.SelfAffine.Basic`:

1. **Integral matrices, digit sets, and tiles**: `Dynamics.IsIntegralMatrix`, `Dynamics.IsIntegralVectorSet`, `Dynamics.finite_integral_norm_le`, `Dynamics.IsIntegralSelfAffinePair` (with level-$k$ closure `Dynamics.IsIntegralSelfAffinePair.pow_levelDigitSet`), `Dynamics.IsIntegralSelfAffineTile`, and the affine Open Set Condition `Dynamics.SatisfiesAffineOSC` with equivalence `Dynamics.satisfiesAffineOSC_iff_satisfiesOSC` to `Dynamics.SatisfiesOSC`.
2. **Moran's similarity pressure**: `Dynamics.similarityPressure` ($\Phi_{I, r}(s) = \sum_{i \in I} r_i^s$), continuity, decay at $+\infty$, strict antitonicity, and unique nonnegative dimension root `Dynamics.existsUnique_similarityPressure_eq_one`.
3. **Standard $m$-ary hypercube tiles**: `Dynamics.standardCubeDigitSet` ($D'_{n, m} = \{0, \dots, m - 1\}^n$), generating $[0, 1]^n$ as an integral self-affine tile satisfying the affine Open Set Condition with Hausdorff dimension $n$, together with positive and negative witnesses for all predicates.

**Main declarations**

- `Dynamics.IsIntegralMatrix`, `Dynamics.IsIntegralVectorSet`, `Dynamics.finite_integral_norm_le`, `Dynamics.IsIntegralSelfAffinePair`, `Dynamics.IsIntegralSelfAffinePair.pow_levelDigitSet`, `Dynamics.IsIntegralSelfAffineTile`, `Dynamics.SatisfiesAffineOSC`, `Dynamics.satisfiesAffineOSC_iff_satisfiesOSC`: integral matrices, bounded integer vector finiteness, integral pairs and tiles, and the affine Open Set Condition.
- `Dynamics.similarityPressure`, `Dynamics.existsUnique_similarityPressure_eq_one`, `Dynamics.similarityPressure_const_inv_eq_one`: Moran's similarity pressure function and unique similarity dimension root.
- `Dynamics.standardCubeDigitSet`, `Dynamics.ncard_standardCubeDigitSet`, `Dynamics.isIntegralSelfAffinePair_standardCubeDigitSet`, `Dynamics.abs_det_natCast_smul_one`, `Dynamics.volume_univ_pi_Icc_pos`, `Dynamics.selfAffineAttractor_standardCubeDigitSet`, `Dynamics.isIntegralSelfAffineTile_standardCubeDigitSet`, `Dynamics.satisfiesAffineOSC_standardCubeDigitSet`, `Dynamics.dimH_selfAffineAttractor_standardCubeDigitSet`: standard $m$-ary hypercube tiles and dimension formula.

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Lagarias & Wang 1996](https://doi.org/10.1112/jlms/54.1.161), *Integral self-affine tiles in R^n I. Standard and nonstandard digit sets*; [Bandt 1991](https://doi.org/10.1090/s0002-9939-1991-1036982-1), *Self-similar sets. V. Integer matrices and fractal tilings of R^n*; [Bárány, Simon & Solomyak 2023](https://doi.org/10.1090/surv/276), *Self-similar and Self-affine Sets and Measures*


### Exact Dimensionality of 1D Bernoulli Self-Similar Measures

`PaperLib.Dynamics.IteratedFunctionSystem.SelfSimilarDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/SelfSimilarDim.lean) · 4 public theorems · 3 definitions · 1,106 lines

This module proves Feng–Hu's theorem in one dimension: every 1D contracting Bernoulli affine self-similar probability measure `ν = bernoulliSelfSimilarMeasure r t p` with `0 < |r i| < 1`, `0 < p i`, and `∑ i, p i = 1` is exact dimensional, with both upper and lower Hausdorff dimensions equal to the ratio of projection entropy to the Lyapunov exponent: `bernoulliProjectionEntropy p (affineSimCodingMap r t) / (-∑ i, p i * Real.log |r i|)`.

**Main declarations**

- `Dynamics.isExactDimensional_bernoulliSelfSimilarMeasure`: exact dimensionality and upper/lower measure Hausdorff dimension formulas for `bernoulliSelfSimilarMeasure r t p`.
- `Dynamics.hasMeasureHausdorffDim_bernoulliSelfSimilarMeasure_eq_bernoulliProjectionEntropy`: `HasMeasureHausdorffDim` formulation of the exact dimension identity.
- `Dynamics.bernoulliProjectionEntropy_eq_lyapunov_mul_dim_of_hasMeasureHausdorffDim`: projection entropy equals Lyapunov exponent times Hausdorff dimension whenever the measure has exact Hausdorff dimension `ENNReal.ofReal d`.
- `Dynamics.exists_nontrivial_selfSimilarExactDim_pos`: separation witness on `Fin 2` comparing a zero-dimensional collapsed system (`t = 0`) and the middle-thirds Cantor measure of dimension `Real.log 2 / Real.log 3 > 0`.
- All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Feng & Hu 2009](https://doi.org/10.1002/cpa.20276), *Dimension theory of iterated function systems*; [Hochman 2014](https://doi.org/10.4007/annals.2014.180.2.7), *On self-similar sets with overlaps and inverse theorems for entropy*; [Bárány, Simon & Solomyak 2023](https://doi.org/10.1090/surv/276), *Self-similar and Self-affine Sets and Measures*


### Self-Similar Dimension, Open Set Condition Separation, and Moran's Formula

`PaperLib.Dynamics.IteratedFunctionSystem.SelfSimilarDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/SelfSimilarDimension.lean) · 16 public theorems · 2 definitions · 939 lines

This module establishes the upper box-counting dimension bound for arbitrary contracting-similarity iterated function systems (IFS) in complete metric spaces, derives the Open Set Condition from pairwise disjoint attractor pieces, proves Moran's dimension theorem in Euclidean space $\mathbb{R}^d$ under the Open Set Condition via Frostman's mass distribution principle and stopping-word volume packing, and provides positive and negative witnesses on $\mathbb{R}^1$:

1. **Unconditional upper box dimension bound**: `Dynamics.upperBoxDim_attractor_le_similarityDim` proves $\overline{\dim}_{\mathrm{B}}(F) \le \mathrm{similarityDim}(c)$ for the attractor $F$ of any finite nonempty family of contracting similarities in a complete metric space, without any separation condition.
2. **Disjoint attractor pieces imply OSC**: `Dynamics.satisfiesOSC_of_pairwise_disjoint_attractor` proves that if the branch images $w_i(F)$ of the attractor are pairwise disjoint, then $w$ satisfies `Dynamics.SatisfiesOSC` via a sufficiently small open metric thickening of $F$.
3. **Moran's dimension theorem under OSC**: `Dynamics.similarityDim_le_dimH_attractor_of_satisfiesOSC` proves $\mathrm{similarityDim}(c) \le \dim_{\mathrm{H}}(F)$ in `EuclideanSpace ℝ (Fin d)` under `Dynamics.SatisfiesOSC`, and deduces equality of Hausdorff, lower box-counting, and upper box-counting dimensions with the similarity dimension in `Dynamics.dimH_attractor_eq_similarityDim_of_satisfiesOSC`, `Dynamics.upperBoxDim_attractor_eq_similarityDim_of_satisfiesOSC`, and `Dynamics.lowerBoxDim_attractor_eq_similarityDim_of_satisfiesOSC`.
4. **Euclidean witnesses**: `Dynamics.cantorEuclideanIFS` exhibits the middle-third Cantor IFS on `EuclideanSpace ℝ (Fin 1)` satisfying `Dynamics.SatisfiesOSC` with Hausdorff dimension $\log 2 / \log 3$, while `Dynamics.overlapEuclideanIFS` exhibits an overlapping IFS on `EuclideanSpace ℝ (Fin 1)` whose attractor has Hausdorff dimension strictly less than its similarity dimension $\log 2 / \log(3/2)$, showing that the Open Set Condition fails.

**Main declarations**

- `Dynamics.upperBoxDim_attractor_le_similarityDim`: unconditional upper box-counting dimension bound $\overline{\dim}_{\mathrm{B}}(F) \le \mathrm{similarityDim}(c)$ on complete metric spaces.
- `Dynamics.satisfiesOSC_of_pairwise_disjoint_attractor`: Open Set Condition from pairwise disjoint branch images $w_i(F)$ of the attractor.
- `Dynamics.similarityDim_le_dimH_attractor_of_satisfiesOSC`: Moran's lower bound $\mathrm{similarityDim}(c) \le \dim_{\mathrm{H}}(F)$ in `EuclideanSpace ℝ (Fin d)` under OSC.
- `Dynamics.dimH_attractor_eq_similarityDim_of_satisfiesOSC`, `Dynamics.upperBoxDim_attractor_eq_similarityDim_of_satisfiesOSC`, `Dynamics.lowerBoxDim_attractor_eq_similarityDim_of_satisfiesOSC`: coincidence of Hausdorff, upper box-counting, and lower box-counting dimensions with similarity dimension under OSC.
- `Dynamics.cantorEuclideanIFS`, `Dynamics.isContractingSimilarity_cantorEuclideanIFS`, `Dynamics.satisfiesOSC_cantorEuclideanIFS`, `Dynamics.dimH_attractor_cantorEuclideanIFS`: positive middle-third Cantor witness on `EuclideanSpace ℝ (Fin 1)`.
- `Dynamics.overlapEuclideanIFS`, `Dynamics.isContractingSimilarity_overlapEuclideanIFS`, `Dynamics.dimH_attractor_overlapEuclideanIFS_lt_similarityDim`, `Dynamics.not_satisfiesOSC_overlapEuclideanIFS`: negative overlapping witness on `EuclideanSpace ℝ (Fin 1)`.

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Edgar 1990](https://doi.org/10.1007/978-1-4757-4134-6), *Measure, Topology, and Fractal Geometry*; [Hutchinson 1981](https://doi.org/10.1512/iumj.1981.30.30055), *Fractals and Self Similarity*; [Moran 1946](https://doi.org/10.1017/s0305004100022684), *Additive functions of intervals and Hausdorff measure*; [Schief 1994](https://doi.org/10.1090/s0002-9939-1994-1191872-1), *Separation properties for self-similar sets*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Dimension, $L^q$-Spectrum, and Fourier Decay Pillars for 1D Self-Similar Systems

`PaperLib.Dynamics.IteratedFunctionSystem.SelfSimilarPillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/SelfSimilarPillars.lean) · 11 public theorems · 0 definitions · 793 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module records Shmerkin's canonical published $L^q$-dimension literature pillar for one-dimensional self-similar iterated function systems and measures in `namespace PaperLib.Dynamics` together with its `@[megatheorem_corollary]` consequences (including Hochman's exact Hausdorff dimension formulas for self-similar measures and attractors, recovered in the limit $q \to 1^+$), and proves the homogeneous Erdős–Kahane polynomial Fourier decay theorem together with single-branch base cases and hypothesis-sharpness witnesses unconditionally under standard Lean axioms:

1. **Shmerkin's $L^q$-dimension formula**: under `SatisfiesESC r t` for signed contractions $0 < |r_i| < 1$ and any $q > 1$, any affine self-similar probability measure $\mu$ satisfies `lqDim μ q = ENNReal.ofReal (min 1 (shmerkinTau |r| p q / (q - 1)))` (`PaperLib.Dynamics.shmerkin_selfSimilar_lqDim`) and the matching integral $L^q$-dimension identity (`PaperLib.Dynamics.shmerkin_selfSimilar_integralLqDim`).
2. **Hochman's self-similar measure and attractor dimension formulas** (deduced as `@[megatheorem_corollary]` consequences of `PaperLib.Dynamics.shmerkin_selfSimilar_lqDim` via $D_q(\mu) \le \underline{\dim}_{\mathrm{H}}(\mu)$ and $\lim_{q \to 1^+} \tau(|r|, p, q) / (q - 1) = h_p / \chi_p$): under `SatisfiesESC r t` for signed contractions $0 < |r_i| < 1$, any affine self-similar probability measure $\mu$ has exact Hausdorff dimension $\min(1, h_p / \chi_p)$ (`PaperLib.Dynamics.hochman_selfSimilar_measure_dim`), and the attractor $\mathrm{range}(\pi)$ has Hausdorff dimension $\min(1, s(|r|))$ (`PaperLib.Dynamics.hochman_selfSimilar_attractor_dim`).
3. **Homogeneous Erdős–Kahane / Mosquera–Shmerkin / Solomyak polynomial Fourier decay** (proved unconditionally under standard Lean axioms via `PaperLib.Dynamics.erdosKahaneExceptionalSet`): outside a set $E \subseteq (0, 1)$ of Hausdorff dimension zero, every homogeneous contraction ratio $\rho \in (0, 1) \setminus E$, every finite alphabet, every non-constant translation vector, and every positive probability vector yield polynomial Fourier decay (`PaperLib.Dynamics.erdosKahane_homogeneous_fourierDecay`, `PaperLib.Dynamics.erdosKahane_homogeneous_fourierDecay_fintype`).
4. **Unconditional single-branch base cases and hypothesis-sharpness witnesses**: proved under standard Lean axioms (`PaperLib.Dynamics.hasMeasureHausdorffDim_zero_of_card_eq_one`, `PaperLib.Dynamics.lqDim_eq_zero_of_card_eq_one`, `PaperLib.Dynamics.dimH_range_lt_of_exactOverlap`, `PaperLib.Dynamics.measureDim_and_lqDim_lt_of_exactOverlap`, `PaperLib.Dynamics.bernoulliSelfSimilarMeasure_const_trans_eq_dirac`, `PaperLib.Dynamics.not_hasPolynomialFourierDecay_bernoulliSelfSimilarMeasure_const_trans`).

**Megatheorems (literature results taken as axioms)**

- `shmerkin_selfSimilar_lqDim` — Shmerkin's exact $L^q$-dimension formula for 1D self-similar measures [Shmerkin 2019; Bárány, Simon & Solomyak 2023]

**Main results**

- Published `megatheorem` pillar: `PaperLib.Dynamics.shmerkin_selfSimilar_lqDim`.
- `@[megatheorem_corollary]` consequences: `PaperLib.Dynamics.hochman_selfSimilar_measure_dim`, `PaperLib.Dynamics.hochman_selfSimilar_attractor_dim`, `PaperLib.Dynamics.shmerkin_selfSimilar_integralLqDim`.
- Unconditional theorems under standard Lean axioms: `PaperLib.Dynamics.erdosKahane_homogeneous_fourierDecay`, `PaperLib.Dynamics.erdosKahane_homogeneous_fourierDecay_fintype`, `PaperLib.Dynamics.hasMeasureHausdorffDim_zero_of_card_eq_one`, `PaperLib.Dynamics.lqDim_eq_zero_of_card_eq_one`, `PaperLib.Dynamics.dimH_range_lt_of_exactOverlap`, `PaperLib.Dynamics.measureDim_and_lqDim_lt_of_exactOverlap`, `PaperLib.Dynamics.bernoulliSelfSimilarMeasure_const_trans_eq_dirac`, `PaperLib.Dynamics.not_hasPolynomialFourierDecay_bernoulliSelfSimilarMeasure_const_trans`.

**Literature-linked results**

- *theorem, exact match* — Proved as a @[megatheorem_corollary] consequence of the axiomatized PaperLib megatheorem PaperLib.Dynamics.shmerkin_selfSimilar_lqDim via D_q(mu) &lt;= lowerMeasureHausdorffDim(mu) and lim_{q->1+} tau(q)/(q-1) = h(p)/chi(p, r). (1 declaration; Hochman 2014; Shmerkin 2019; Bárány, Simon & Solomyak 2023)
- *theorem, exact match* — Axiomatized as a PaperLib megatheorem: Shmerkin's L^q dimension formula D_q(mu) = min(tau(q) / (q - 1), 1) (q > 1) for self-similar measures on R satisfying the Exponential Separation Condition. (1 declaration; Shmerkin 2019; Bárány, Simon & Solomyak 2023)
- *theorem, close match* — Proved as a @[megatheorem_corollary] consequence of PaperLib.Dynamics.hochman_selfSimilar_measure_dim (and hence PaperLib.Dynamics.shmerkin_selfSimilar_lqDim). (1 declaration; Hochman 2014; Bárány, Simon & Solomyak 2023)
- *theorem, close match* — Proved as a @[megatheorem_corollary] consequence of the axiomatized PaperLib megatheorem PaperLib.Dynamics.shmerkin_selfSimilar_lqDim. (1 declaration; Shmerkin 2019; Bárány, Simon & Solomyak 2023)

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Erdős 1940](https://doi.org/10.2307/2371446), *On the Smoothness Properties of a Family of Bernoulli Convolutions*; [Kahane 1971](https://doi.org/10.24033/msmf.42), *Sur la distribution de certaines séries aléatoires*; [Solomyak 2021](https://doi.org/10.1090/proc/15515), *Fourier decay for self-similar measures*; [Bárány, Simon & Solomyak 2023](https://doi.org/10.1090/surv/276), *Self-similar and Self-affine Sets and Measures*; [Hochman 2014](https://doi.org/10.4007/annals.2014.180.2.7), *On self-similar sets with overlaps and inverse theorems for entropy*; [Shmerkin 2019](https://doi.org/10.4007/annals.2019.189.2.1), *On Furstenberg's intersection conjecture, self-similar measures, and the L^q norms of convolutions*


### Non-Overlapping and Locally Finite Iterated Function Systems and the Metric Shift Space

`PaperLib.Dynamics.IteratedFunctionSystem.ShiftSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/ShiftSpace.lean) · 90 public theorems · 12 definitions · 831 lines

This module develops non-overlapping and locally finite indexed families of self-maps (possibly over infinite alphabets) together with the unilateral metric shift space `Dynamics.MetricShiftSpace ι` endowed with the Miculescu–Mihail weighted series metric:

1. **Non-overlapping and locally finite iterated function systems**: disjoint-image separation `Dynamics.IsNonOverlappingIFS` with range and `Set.univ` characterizations, and neighborhood local finiteness `Dynamics.IsLocallyFiniteIFS` with subset monotonicity and automatic finiteness over `[Finite ι]`.
2. **Unilateral metric shift space and symbolic operations**: `Dynamics.MetricShiftSpace ι` wrapping infinite sequences `ℕ → ι` with `FunLike`, `equivFun`, constant words `const`, cardinality/inhabitation instances (`Nonempty`, `IsEmpty`, `Subsingleton`, `Nontrivial`, `Infinite`, `Inhabited`), left shift `shift`, right-shift branch maps `prepend`, finite-word right shifts `prependWord`, prefix truncation `prefixWord`, and cylinder sets `cylinder` bridged to `Dynamics.seqShift`, `Dynamics.seqPrepend`, `Dynamics.seqAppendWord`, `Dynamics.seqRestrict`, and `Dynamics.wordMap`.
3. **Miculescu–Mihail shift metric, topology, completeness, compactness, and right-shift IFS**: the `MetricSpace (MetricShiftSpace ι)` instance with $d_\Lambda(\alpha, \beta) = \sum_{n=0}^{\infty} (1 - \delta_{\alpha_n, \beta_n}) / 3^{n+1} \le 1/2$, `BoundedSpace`, sharp prefix upper/lower bounds, $1/3$-similarity of `prepend`, coordinatewise convergence and product homeomorphism `homeomorphPiDiscrete`, `CompleteSpace`, `TotallyDisconnectedSpace`, equivalence of `CompactSpace` / `SeqCompactSpace` with `Finite ι`, and proof that `MetricShiftSpace.prepend` is both non-overlapping and locally finite on `MetricShiftSpace ι`.

**Main declarations**

- `Dynamics.IsNonOverlappingIFS`, `Dynamics.isNonOverlappingIFS_iff_disjoint_range`, `Dynamics.isNonOverlappingIFS_iff_disjoint_image_univ`, `Dynamics.IsNonOverlappingIFS.eq_of_mem_image`, `Dynamics.IsLocallyFiniteIFS`, `Dynamics.isLocallyFiniteIFS_iff_image_univ`, `Dynamics.finite_inter_image_of_finite_inter_range`, `Dynamics.IsLocallyFiniteIFS.exists_nhds_finite_inter_image`, `Dynamics.IsLocallyFiniteIFS.of_finite`: non-overlapping and locally finite indexed families of self-maps.
- `Dynamics.MetricShiftSpace`, `Dynamics.MetricShiftSpace.equivFun`, `Dynamics.MetricShiftSpace.const`, `Dynamics.MetricShiftSpace.shift`, `Dynamics.MetricShiftSpace.prepend`, `Dynamics.MetricShiftSpace.prependWord`, `Dynamics.MetricShiftSpace.prefixWord`, `Dynamics.MetricShiftSpace.cylinder`, `Dynamics.MetricShiftSpace.iUnion_range_prepend`, `Dynamics.MetricShiftSpace.iUnion_cylinder_wordsOfLength`, `Dynamics.MetricShiftSpace.cylinder_eq_biUnion_wordsOfLength`: unilateral shift space and cylinder decompositions.
- `Dynamics.MetricShiftSpace.instMetricSpace`, `Dynamics.MetricShiftSpace.dist_eq_tsum`, `Dynamics.MetricShiftSpace.dist_le_one_div_two`, `Dynamics.MetricShiftSpace.instBoundedSpace`, `Dynamics.MetricShiftSpace.dist_le_of_forall_eq_lt`, `Dynamics.MetricShiftSpace.dist_lt_one_div_pow_three_of_forall_eq_lt`, `Dynamics.MetricShiftSpace.one_div_pow_three_succ_le_dist_of_ne`, `Dynamics.MetricShiftSpace.eq_of_dist_lt_one_div_pow_three`: Miculescu–Mihail metric and prefix bounds.
- `Dynamics.MetricShiftSpace.dist_prepend`, `Dynamics.MetricShiftSpace.isContractingSimilarity_prepend`, `Dynamics.MetricShiftSpace.lipschitzWith_prepend`, `Dynamics.MetricShiftSpace.dist_prependWord`, `Dynamics.MetricShiftSpace.tendsto_iff_forall_eventually_eq`, `Dynamics.MetricShiftSpace.homeomorphPiDiscrete`, `Dynamics.MetricShiftSpace.instCompleteSpace`, `Dynamics.MetricShiftSpace.instTotallyDisconnectedSpace`, `Dynamics.MetricShiftSpace.compactSpace_iff_finite`, `Dynamics.MetricShiftSpace.seqCompactSpace_iff_finite`, `Dynamics.isNonOverlappingIFS_prepend`, `Dynamics.isLocallyFiniteIFS_prepend`: right-shift similarities, product topology, completeness, total disconnectedness, compactness, and canonical non-overlapping locally finite structure.

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Mauldin & Urbański 1996](https://doi.org/10.1112/plms/s3-73.1.105), *Dimensions and Measures in Infinite Iterated Function Systems*; [Mauldin & Urbański 2003](https://doi.org/10.1017/cbo9780511543050), *Graph Directed Markov Systems*; [Gwóźdź-Łukawska & Jachymski 2005](https://doi.org/10.1017/s0004972700035267), *The Hutchinson-Barnsley theory for infinite iterated function systems*


### Signed 1D Similarity IFS, Strong Exponential Separation, and Lebesgue Equivalence

`PaperLib.Dynamics.IteratedFunctionSystem.SignedSimilarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/SignedSimilarity.lean) · 36 public theorems · 3 definitions · 1,429 lines

This module extends one-dimensional affine similarity iterated function system theory to signed nonzero contractions ($0 < |r_i| < 1$):

1. **Signed 1D affine similarity IFS and self-similar measures**: similarity contraction and hyperbolicity (`Dynamics.isContractingSimilarity_abs_affineSimIFS`, `Dynamics.isHyperbolicIFSWith_affineSimIFS_abs`), coding map series, equivariance, continuity, measurability, compactness, invariance, and uniqueness of the compact attractor (`Dynamics.affineSimCodingMap_seqAppendWord_abs`, `Dynamics.simCodingMap_affineSimIFS_abs`, `Dynamics.eq_range_affineSimCodingMap_of_iUnion_eq_abs`), existence, support, and uniqueness of affine self-similar probability measures (`Dynamics.isAffineSelfSimilarMeasure_bernoulliSelfSimilarMeasure_abs`, `Dynamics.eq_bernoulliSelfSimilarMeasure_of_isAffineSelfSimilarMeasure_abs`), Moran upper bound (`Dynamics.dimH_range_affineSimCodingMap_le_similarityDim_abs`), and entropy/Lyapunov upper bounds (`Dynamics.measureHausdorffDim_le_min_entropy_div_lyapunov_abs`, `Dynamics.lowerMeasureHausdorffDim_le_min_entropy_div_lyapunov_abs`).
2. **Strong Exponential Separation Condition (SESC), affine conjugacy, and block subsystems**: `Dynamics.IsStronglyExpSeparated` and implication `Dynamics.IsStronglyExpSeparated.satisfiesESC`, affine conjugacy `Dynamics.conjTrans` with invariance `Dynamics.satisfiesESC_conjTrans_iff` and `Dynamics.isStronglyExpSeparated_conjTrans_iff`, block-subsystem inheritance `Dynamics.IsStronglyExpSeparated.of_blockSubsystem`, exact-overlap obstruction, SSC-implies-SESC `Dynamics.isStronglyExpSeparated_of_satisfiesSSC_abs`, and signed Cantor / overlap witnesses.
3. **Mauldin–Simon / Bárány–Simon–Solomyak restricted Lebesgue equivalence**: `Dynamics.restrict_volume_absolutelyContinuous_of_isAffineSelfSimilarMeasure_absolutelyContinuous` proved unconditionally under standard Lean axioms.

**Main declarations**

- `Dynamics.isContractingSimilarity_abs_affineSimIFS`, `Dynamics.isHyperbolicIFSWith_affineSimIFS_abs`, `Dynamics.summable_affineSimCoding_term_abs`, `Dynamics.affineSimCodingMap_seqPrepend_abs`, `Dynamics.affineSimCodingMap_seqAppendWord_abs`, `Dynamics.tendsto_wordMap_zero_affineSimCodingMap_abs`, `Dynamics.simCodingMap_affineSimIFS_abs`, `Dynamics.continuous_affineSimCodingMap_abs`, `Dynamics.measurable_affineSimCodingMap_abs`, `Dynamics.isCompact_range_affineSimCodingMap_abs`, `Dynamics.range_affineSimCodingMap_nonempty`, `Dynamics.iUnion_image_range_affineSimCodingMap_abs`, `Dynamics.eq_range_affineSimCodingMap_of_iUnion_eq_abs`, `Dynamics.range_affineSimCodingMap_subset_of_mapsTo_abs`, `Dynamics.isAffineSelfSimilarMeasure_bernoulliSelfSimilarMeasure_abs`, `Dynamics.bernoulliSelfSimilarMeasure_support_abs`, `Dynamics.eq_bernoulliSelfSimilarMeasure_of_isAffineSelfSimilarMeasure_abs`, `Dynamics.dimH_range_affineSimCodingMap_le_similarityDim_abs`, `Dynamics.measureHausdorffDim_le_min_entropy_div_lyapunov_abs`, `Dynamics.lowerMeasureHausdorffDim_le_min_entropy_div_lyapunov_abs`.
- `Dynamics.IsStronglyExpSeparated`, `Dynamics.IsStronglyExpSeparated.satisfiesESC`, `Dynamics.conjTrans`, `Dynamics.affineSimIFS_conjTrans`, `Dynamics.affineSimCodingMap_conjTrans_abs`, `Dynamics.satisfiesESC_conjTrans_iff`, `Dynamics.isStronglyExpSeparated_conjTrans_iff`, `Dynamics.IsStronglyExpSeparated.of_blockSubsystem`, `Dynamics.not_isStronglyExpSeparated_of_hasExactOverlap`, `Dynamics.isStronglyExpSeparated_of_satisfiesSSC_abs`, `Dynamics.isStronglyExpSeparated_signedCantorIFS`, `Dynamics.not_isStronglyExpSeparated_signedOverlap`.
- `Dynamics.restrict_volume_absolutelyContinuous_of_isAffineSelfSimilarMeasure_absolutelyContinuous` (restricted Lebesgue equivalence; see `PaperLib.Dynamics.IteratedFunctionSystem.Transversality` for derivative transversality covering).

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Edgar 1990](https://doi.org/10.1007/978-1-4757-4134-6), *Measure, Topology, and Fractal Geometry*; [Hutchinson 1981](https://doi.org/10.1512/iumj.1981.30.30055), *Fractals and Self Similarity*; [Schief 1994](https://doi.org/10.1090/s0002-9939-1994-1191872-1), *Separation properties for self-similar sets*; [Moran 1946](https://doi.org/10.1017/s0305004100022684), *Additive functions of intervals and Hausdorff measure*


### Enclosing Integral Self-Affine Tiles and Falconer's Singular Value Function

`PaperLib.Dynamics.IteratedFunctionSystem.SingularValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/SingularValue.lean) · 28 public theorems · 3 definitions · 477 lines

This module develops scaled and translated $m$-ary hypercube tiles, existence of enclosing integral self-affine tiles for arbitrary self-affine attractors, Falconer's singular value function and its piecewise factorization and monotonicity properties, and the ambient Hausdorff dimension bound for self-affine attractors in $\mathbb{R}^n$ (`Fin n → ℝ`), all proved under standard Lean axioms:

1. **Scaled and translated $m$-ary cube tiles and enclosing integral tiles**: the digit set `PaperLib.Dynamics.scaledCubeDigitSet` ($D_{n, m}(b, c_0) = \{(m - 1)b + c_0 d' \mid d' \in D'_{n, m}\}$), cardinality `PaperLib.Dynamics.ncard_scaledCubeDigitSet`, integral pair structure `PaperLib.Dynamics.isIntegralSelfAffinePair_scaledCubeDigitSet`, attractor identification `PaperLib.Dynamics.selfAffineAttractor_scaledCubeDigitSet` ($\prod_{i < n} [b_i, b_i + c_0]$), tile certification `PaperLib.Dynamics.isIntegralSelfAffineTile_scaledCubeDigitSet`, and existence of an enclosing integral self-affine tile `PaperLib.Dynamics.exists_enclosing_integralSelfAffineTile` for any self-affine attractor $F(T, A)$.
2. **Falconer's singular value function and dimension bounds**: the coordinate exponent `PaperLib.Dynamics.singularValueExp` ($\theta_i(s) = \min(1, \max(0, s - i))$), Falconer's singular value function `PaperLib.Dynamics.singularValueFn` ($\phi^s(\alpha)$), positivity `PaperLib.Dynamics.singularValueFn_pos`, piecewise factorization `PaperLib.Dynamics.singularValueFn_eq_prod_mul_rpow` on $[m, m + 1]$, global and interval antitonicity `PaperLib.Dynamics.antitone_singularValueFn` and `PaperLib.Dynamics.antitoneOn_singularValueFn`, product and unit bounds `PaperLib.Dynamics.prod_le_singularValueFn`, `PaperLib.Dynamics.singularValueFn_le_one`, and `PaperLib.Dynamics.singularValueFn_lt_prod`, and the ambient Hausdorff dimension bound `PaperLib.Dynamics.dimH_selfAffineAttractor_le` ($\dim_{\mathrm{H}} F(T, A) \le n$).

**Main definitions**

- `PaperLib.Dynamics.scaledCubeDigitSet`: the scaled and translated $m$-ary hypercube digit set $D_{n, m}(b, c_0) = \{(m - 1)b + c_0 d' \mid d' \in D'_{n, m}\}$.
- `PaperLib.Dynamics.singularValueExp`: the coordinate exponent $\theta_i(s) = \min(1, \max(0, s - i))$.
- `PaperLib.Dynamics.singularValueFn`: Falconer's singular value function $\phi^s(\alpha)$.

**Main results**

- `PaperLib.Dynamics.ncard_scaledCubeDigitSet`, `PaperLib.Dynamics.isIntegralSelfAffinePair_scaledCubeDigitSet`, `PaperLib.Dynamics.selfAffineAttractor_scaledCubeDigitSet`, `PaperLib.Dynamics.isIntegralSelfAffineTile_scaledCubeDigitSet`, `PaperLib.Dynamics.exists_enclosing_integralSelfAffineTile`: scaled $m$-ary cube digit sets and enclosing integral self-affine hypercube tiles.
- `PaperLib.Dynamics.singularValueFn_pos`, `PaperLib.Dynamics.singularValueFn_eq_prod_mul_rpow`, `PaperLib.Dynamics.antitone_singularValueFn`, `PaperLib.Dynamics.antitoneOn_singularValueFn`, `PaperLib.Dynamics.prod_le_singularValueFn`, `PaperLib.Dynamics.singularValueFn_le_one`, `PaperLib.Dynamics.singularValueFn_lt_prod`: Falconer's singular value function, piecewise product-power decomposition, antitonicity, and contracting bounds.
- `PaperLib.Dynamics.dimH_selfAffineAttractor_le`: ambient Hausdorff dimension upper bound $\dim_{\mathrm{H}} F(T, A) \le n$.

**Sources**: [Falconer 1988](https://doi.org/10.1017/s0305004100064926), *The Hausdorff dimension of self-affine fractals*; Falconer 2014, *Fractal Geometry: Mathematical Foundations and Applications*; [Lagarias & Wang 1996](https://doi.org/10.1112/jlms/54.1.161), *Integral self-affine tiles in R^n I. Standard and nonstandard digit sets*


### Topological Iterated Function Systems and Strict Vietoris Attractors

`PaperLib.Dynamics.IteratedFunctionSystem.StrictAttractor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/StrictAttractor.lean) · 80 public theorems · 10 definitions · 1,060 lines

This module develops the topological theory of iterated function systems `w : ι → X → X` and strict attractors in the Vietoris topology on Mathlib's hyperspace `TopologicalSpace.NonemptyCompacts X`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Upper and lower Vietoris topologies, squeezing, and antitone intersections**: `TopologicalSpace.NonemptyCompacts.upperVietorisTopology`, `TopologicalSpace.NonemptyCompacts.lowerVietorisTopology`, the join decomposition `TopologicalSpace.NonemptyCompacts.topology_eq_upper_inf_lower`, filter convergence predicates `TopologicalSpace.NonemptyCompacts.TendstoUpperVietoris` and `TopologicalSpace.NonemptyCompacts.TendstoLowerVietoris` with top and basis criteria, the Vietoris squeezing lemmas `TopologicalSpace.NonemptyCompacts.tendsto_of_eventually_le` and `TopologicalSpace.NonemptyCompacts.tendsto_of_le_of_tendsto`, and Hausdorff antitone compact intersections `TopologicalSpace.NonemptyCompacts.antitoneInter` and `TopologicalSpace.NonemptyCompacts.tendsto_antitoneInter`.
2. **Topological Hutchinson operators and product IFS**: binary-union additivity `Dynamics.hutchinsonOp_sup` and `Dynamics.iterate_hutchinsonOp_sup`, iterate monotonicity and finiteness preservation `Dynamics.iterate_hutchinsonOp_mono` and `Dynamics.finite_iterate_hutchinsonOp_of_finite`, Vietoris continuity `Dynamics.continuous_hutchinsonOp`, continuous semiconjugacy equivariance `Dynamics.map_hutchinsonOp_semiconj` and `Dynamics.map_iterate_hutchinsonOp_semiconj`, and the product IFS `Dynamics.prodIFS` satisfying `Dynamics.hutchinsonOp_prodIFS_prod` and `Dynamics.iterate_hutchinsonOp_prodIFS_prod`.
3. **Strict Vietoris attractors, maximal basins, conjugacy, products, and witnesses**: `Dynamics.IsStrictAttractorOn`, `Dynamics.IsStrictAttractor`, `Dynamics.IsStrictAttractorFullBasin`, and `Dynamics.strictAttractorBasin`; ambient separability `Dynamics.IsStrictAttractor.isSeparable`; on Hausdorff spaces, basin maximality `Dynamics.IsStrictAttractor.isGreatest_strictAttractorBasin`, self-similarity `Dynamics.IsStrictAttractor.hutchinsonOp_eq`, subspace separability `Dynamics.IsStrictAttractor.separableSpace`, and full-basin uniqueness `Dynamics.IsStrictAttractorFullBasin.unique`; homeomorphic conjugacy invariance; full-basin strictness of hyperbolic attractors `Dynamics.IsHyperbolicIFS.isStrictAttractorFullBasin_attractor`; Cartesian products `Dynamics.IsStrictAttractorOn.prod`, `Dynamics.IsStrictAttractor.prod`, `Dynamics.IsStrictAttractorFullBasin.prod`, and `Dynamics.prod_strictAttractorBasin_subset`; and concrete positive and negative witnesses on $\mathbb{R}$.

**Main definitions**

- `TopologicalSpace.NonemptyCompacts.upperVietorisTopology`, `TopologicalSpace.NonemptyCompacts.lowerVietorisTopology`: upper and lower Vietoris topologies on `TopologicalSpace.NonemptyCompacts X`.
- `TopologicalSpace.NonemptyCompacts.TendstoUpperVietoris`, `TopologicalSpace.NonemptyCompacts.TendstoLowerVietoris`: filter convergence predicates for the upper and lower Vietoris topologies.
- `TopologicalSpace.NonemptyCompacts.antitoneInter`: intersection of an antitone sequence in `TopologicalSpace.NonemptyCompacts X` over a Hausdorff space.
- `Dynamics.prodIFS`: Cartesian product iterated function system on $X_1 \times X_2$.
- `Dynamics.IsStrictAttractorOn`, `Dynamics.IsStrictAttractor`, `Dynamics.IsStrictAttractorFullBasin`, `Dynamics.strictAttractorBasin`: strict Vietoris attractors and maximal open basins of attraction.

**Main results**

- `TopologicalSpace.NonemptyCompacts.topology_eq_upper_inf_lower`, `TopologicalSpace.NonemptyCompacts.tendsto_iff_upper_and_lower`, `TopologicalSpace.NonemptyCompacts.tendsto_of_eventually_le`, `TopologicalSpace.NonemptyCompacts.tendsto_of_le_of_tendsto`, `TopologicalSpace.NonemptyCompacts.tendsto_antitoneInter`: join decomposition, squeezing principles, and Hausdorff antitone intersection convergence in the Vietoris topology.
- `Dynamics.hutchinsonOp_sup`, `Dynamics.iterate_hutchinsonOp_sup`, `Dynamics.iterate_hutchinsonOp_mono`, `Dynamics.finite_iterate_hutchinsonOp_of_finite`, `Dynamics.continuous_hutchinsonOp`, `Dynamics.map_hutchinsonOp_semiconj`, `Dynamics.map_iterate_hutchinsonOp_semiconj`, `Dynamics.hutchinsonOp_prodIFS_prod`, `Dynamics.iterate_hutchinsonOp_prodIFS_prod`: algebraic, order, continuity, semiconjugacy, and product properties of the topological Hutchinson operator.
- `Dynamics.IsStrictAttractor.isSeparable`, `Dynamics.IsStrictAttractor.isStrictAttractorOn_basin`, `Dynamics.IsStrictAttractor.isGreatest_strictAttractorBasin`, `Dynamics.strictAttractorBasin_eq_univ_iff`, `Dynamics.IsStrictAttractorFullBasin.unique`, `Dynamics.IsStrictAttractor.hutchinsonOp_eq`, `Dynamics.IsStrictAttractor.separableSpace`: separability, maximal open basins, self-similarity, and full-basin uniqueness.
- `Dynamics.isStrictAttractorOn_map_homeomorph_iff`, `Dynamics.strictAttractorBasin_map_homeomorph`, `Dynamics.IsHyperbolicIFS.isStrictAttractorFullBasin_attractor`, `Dynamics.IsStrictAttractorOn.prod`, `Dynamics.IsStrictAttractor.prod`, `Dynamics.IsStrictAttractorFullBasin.prod`, `Dynamics.prod_strictAttractorBasin_subset`: homeomorphic conjugacy invariance, hyperbolic attractor bridge, and Cartesian products.
- `Dynamics.isStrictAttractorFullBasin_halfContractionIFS`, `Dynamics.not_isStrictAttractor_identityIFS`: positive and negative witnesses on $\mathbb{R}$.

**Sources**: Engelking 1989, *General Topology*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Barnsley & Vince 2010](https://doi.org/10.1017/s0143385710000428), *The chaos game on a general iterated function system*; [Mihail 2012](https://doi.org/10.2478/v10157-011-0044-x), *A Topological Version of Iterated Function Systems*; [Hata 1985](https://doi.org/10.1007/bf03167083), *On the structure of self-similar sets*


### Strong Separation, Ahlfors Regularity, Exact Dimensionality, and Product Dimension

`PaperLib.Dynamics.IteratedFunctionSystem.StrongSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/StrongSeparation.lean) · 39 public theorems · 2 definitions · 1,480 lines

Flags: 1 formalization caveat

Metric-measure theory of contracting-similarity IFS on complete metric spaces under `Dynamics.SatisfiesSSC` (`OpenSetCondition.StoppingWords` and signed ratios $r_i \in (-1, 1) \setminus \{0\}$): (1) `Dynamics.ifsCodingMap` and `Dynamics.selfSimilarMeasure` (uniqueness, support, stopping-word decomposition); (2) SSC cylinder geometry (uniform gap $\delta > 0$, disjoint stopping cylinders, coding injectivity, ball--cylinder sandwich, exact cylinder mass); (3) Falconer Theorem 9.3 (Ahlfors $s$-regularity, coincidence of all six fractal dimensions, $0 < \mathcal{H}^s(K) < \infty$); (4) exact dimensionality via `ProbabilityTheory.strong_law_ae`; (5) SSC-subsystem approximation, $\dim_{\mathrm{H}} = \overline{\dim}_{\mathrm{B}}$, and product dimension $\dim_{\mathrm{H}}(K \times L)$; (6) Cantor witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`abs_wordProd`, `dist_wordMap_of_isContractingSimilarity`, `injective_wordMap_of_isContractingSimilarity`, `diam_wordMap_image_of_isContractingSimilarity`, `ifsCodingMap`, `tendsto_wordMap_ifsCodingMap`, `isCodingMap_ifsCodingMap`, `ifsCodingMap_seqPrepend`, `ifsCodingMap_seqAppendWord`, `range_ifsCodingMap_eq_attractor`, `continuous_ifsCodingMap`, `measurable_ifsCodingMap`, `selfSimilarMeasure`, `isProbabilityMeasure_selfSimilarMeasure`, `selfSimilarMeasure_attractor_compl`, `support_selfSimilarMeasure_eq_attractor`, `selfSimilarMeasure_eq_sum_map`, `eq_selfSimilarMeasure_of_eq_sum_map`, `selfSimilarMeasure_eq_sum_stoppingWords`, `exists_pos_dist_of_satisfiesSSC`, `dist_wordMap_stoppingWords_ge_of_ssc`, `disjoint_wordMap_image_stoppingWords_of_ssc`, `injective_ifsCodingMap_of_ssc`, `stoppingWords_ball_sandwich_of_ssc`, `restrict_wordMap_image_selfSimilarMeasure_of_ssc`, `selfSimilarMeasure_wordMap_image_of_ssc`, `isUpperAhlforsRegularWith_selfSimilarMeasure_of_ssc`, `isAhlforsRegularUpTo_selfSimilarMeasure_of_ssc`, `dimH_and_boxDim_and_hausdorffMeasure_of_ssc`, `dimH_attractor_eq_similarityDim_of_ssc`, `isExactDimensional_selfSimilarMeasure_of_ssc`, `upperMeasureHausdorffDim_selfSimilarMeasure_of_ssc`, `upperBoxDim_attractor_le_similarityDim`, `exists_ssc_subsystem_of_lt_upperBoxDim`, `dimH_attractor_eq_upperBoxDim_of_isContractingSimilarity`, `dimH_prod_eq_add_of_selfSimilar`, `dimH_prod_euclideanSpace_eq_add_of_selfSimilar`, `cantorIFS_dimH_and_upperBoxDim`, `cantorIFS_prod_dimH_eq`

**Sources**: [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Hutchinson 1981](https://doi.org/10.1512/iumj.1981.30.30055), *Fractals and Self Similarity*; [Schief 1994](https://doi.org/10.1090/s0002-9939-1994-1191872-1), *Separation properties for self-similar sets*; [Moran 1946](https://doi.org/10.1017/s0305004100022684), *Additive functions of intervals and Hausdorff measure*


### Topological Fractals, Peano Continua, and Hata's Conjecture

`PaperLib.Dynamics.IteratedFunctionSystem.TopologicalFractal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/TopologicalFractal.lean) · 29 public theorems · 8 definitions · 827 lines

Flags: 1 formalization caveat · states conjecture(s)

In topological dynamics and fractal geometry (Hata 1985), a compact metrizable space $X$ is a *topological fractal* if it is covered by the images of a finite nonempty family of continuous self-maps $f_0, \dots, f_{n-1} : X \to X$ that is topologically contractive with respect to every compatible metric $d$ on $X$, meaning that for every $\varepsilon > 0$ there exists $k \ge 1$ such that all $k$-fold compositions $f_{w_0} \circ \dots \circ f_{w_{k-1}}(X)$ have $d$-diameter less than $\varepsilon$. Hata's conjecture asks whether every Peano continuum (a compact, connected, locally connected metrizable space) is a topological fractal.

**Main declarations**

- `TopologicalSpace.IsPeanoContinuum`, `TopologicalSpace.isPeanoContinuum_def`, `TopologicalSpace.isPeanoContinuum_iff`, `TopologicalSpace.IsPeanoContinuum.compactSpace`, `TopologicalSpace.IsPeanoContinuum.connectedSpace`, `TopologicalSpace.IsPeanoContinuum.locallyConnectedSpace`, `TopologicalSpace.IsPeanoContinuum.metrizableSpace`, `Homeomorph.isPeanoContinuum_iff`, `TopologicalSpace.isPeanoContinuum_unitInterval`, `TopologicalSpace.isPeanoContinuum_circle`, `TopologicalSpace.not_isPeanoContinuum_bool`: Peano continua, homeomorphism invariance, and concrete positive and negative witnesses.
- `Dynamics.IsTopologicallyContractive`, `Dynamics.isTopologicallyContractive_def`, `Dynamics.isTopologicallyContractive_iff`, `Dynamics.IsTopologicallyContractive.of_uniformContinuous_id`, `Dynamics.isTopologicallyContractive_of_lipschitzWith`: topological contractivity of map families, uniform transfer, and deduction from Lipschitz hyperbolicity.
- `Dynamics.IsTopologicalFractal`, `Dynamics.isTopologicalFractal_def`, `Dynamics.isTopologicalFractal_iff`, `Dynamics.isTopologicalFractal_of_metricSpace`, `Homeomorph.isTopologicalFractal_iff`: topological fractals, single-metric characterization, and homeomorphism invariance.
- `Dynamics.witnessingNumber`, `Dynamics.witnessingNumber_def`, `Dynamics.witnessingNumber_pos_of_isTopologicalFractal`, `Dynamics.witnessingNumber_le_of_witness`, `Dynamics.le_witnessingNumber`, `Homeomorph.witnessingNumber_eq`, `Dynamics.two_le_witnessingNumber_of_nontrivial`: minimal IFS witnessing cardinality, homeomorphism invariance, and nontrivial lower bound.
- `Dynamics.HataConjecture`, `Dynamics.hataConjecture_def`, `Dynamics.hataConjecture_iff`: Hata's conjecture that every Peano continuum is a topological fractal.
- `Dynamics.nonexpandingDist`, `Dynamics.nonexpandingMetricSpace`, `Dynamics.lipschitzWith_nonexpandingMetricSpace`: Hata's supremum-over-words remetrization making every map of a topologically contractive continuous family $1$-Lipschitz.

**Literature-linked results**

- *conjecture, exact match* — Hata's open problem asking whether every compact metrizable connected locally connected topological fractal of cardinality >= 2 is arcwise connected (equivalently, a Peano continuum). (1 declaration; Hata 1985; Bandt & Keller 1991)

**Sources**: Engelking 1989, *General Topology*; [Edgar 1990](https://doi.org/10.1007/978-1-4757-4134-6), *Measure, Topology, and Fractal Geometry*; [Hata 1985](https://doi.org/10.1007/bf03167083), *On the structure of self-similar sets*; [Bandt & Keller 1991](https://doi.org/10.1002/mana.19911540104), *Self-Similar Sets 2. A Simple Approach to the Topological Structure of Fractals*; [Mihail 2012](https://doi.org/10.2478/v10157-011-0044-x), *A Topological Version of Iterated Function Systems*


### Derivative Transversality Covering and Zero-Dimension Exceptional Sets

`PaperLib.Dynamics.IteratedFunctionSystem.Transversality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/Transversality.lean) · 2 public theorems · 0 definitions · 758 lines

This module proves the Pyartli–Hochman derivative transversality sublevel covering lemma (`Dynamics.exists_sublevel_cover_of_iteratedDeriv_gt`) and deduces that the exceptional parameter set failing eventual exponential separation under a uniformly bounded family of transversal $C^{n+1}$ maps has Hausdorff dimension zero (`Dynamics.dimH_transversality_exceptional_eq_zero`), all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `Dynamics.exists_sublevel_cover_of_iteratedDeriv_gt`: Pyartli–Hochman sublevel covering lemma for $C^{n+1}$ maps on $(a', b')$ satisfying $\max_{p \le n} |f^{(p)}(x)| > c$ and $|f^{(p)}(x)| \le M$ on $[a, b]$.
- `Dynamics.dimH_transversality_exceptional_eq_zero`: vanishing Hausdorff dimension of the exceptional parameter set for families of transversal $C^{n+1}$ maps of exponential size.

**Sources**: Falconer 2014, *Fractal Geometry: Mathematical Foundations and Applications*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Piecewise Closed-Cover Gluing and Weighted Skew-Product Metric Spaces

`PaperLib.Dynamics.IteratedFunctionSystem.WeightedSkewProd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/WeightedSkewProd.lean) · 55 public theorems · 7 definitions · 795 lines

Flags: 1 formalization caveat

Constructing continuous self-referential interpolants whose graphs are attractors of skew-product iterated function systems rests on three domain-general analytical ingredients:

1. **Piecewise closed-cover gluing**: gluing an indexed family of compatible local branches `g : ι → X → Y` across a family of subsets `S : ι → Set X` with fallback `f₀` outside `⋃ i, S i` (`Set.piecewiseCover`), together with overlap-evaluation rules and relative or global continuity across finite and locally finite families of closed subsets.
2. **Weighted skew-product metric spaces and skew-product contractions**: the `θ`-weighted skew-product distance `Dynamics.weightedSkewDist θ u v = dist u.1 v.1 + θ * dist u.2 v.2` on `X × Y`, bi-Lipschitz comparisons with the supremum product metric, the complete metric wrapper `Dynamics.WeightedSkewProd X Y θ` and its underlying-pair homeomorphism `Dynamics.WeightedSkewProd.homeomorphProd`, the contraction factor `Dynamics.skewContractionFactor`, general and affine-vertical Lipschitz and strict-contraction theorems, and concrete positive and negative contraction witnesses for the planar shear map `w(x, z) = (x / 2, z / 2 + 2 x)` at `θ = 1 / 8` versus `θ = 1`.
3. **Convex-combination denominator positivity**: positivity of `1 - ∑ i, ℓ i * α i` (and strict sub-unit bound `|∑ i, ℓ i * α i| < 1`) over a finite index type in any strict ordered ring when `0 ≤ ℓ i`, `∑ i, ℓ i = 1`, and `|α i| < 1`.

**Main declarations**

- `Set.piecewiseCover`, `Set.piecewiseCover_of_notMem_iUnion`, `Set.piecewiseCover_of_mem`, `Set.eqOn_piecewiseCover`, `Set.continuousOn_piecewiseCover_iUnion`, `Set.continuous_piecewiseCover_of_iUnion_eq_univ`: piecewise gluing of compatible local branches across indexed covers and continuity across finite closed covers.
- `Dynamics.weightedSkewDist`, `Dynamics.WeightedSkewProd`, `Dynamics.WeightedSkewProd.equivProd`, `Dynamics.WeightedSkewProd.homeomorphProd`: the `θ`-weighted skew-product distance on `X × Y`, its complete metric wrapper `X ×_θ Y` for `θ > 0`, and bi-Lipschitz homeomorphism with `X × Y`.
- `Dynamics.skewContractionFactor`, `Dynamics.weightedSkewDist_skewCoupling_le`, `Dynamics.weightedSkewDist_skewMap_le`, `Dynamics.WeightedSkewProd.lipschitzWith_skewCoupling`, `Dynamics.WeightedSkewProd.contractingWith_skewCoupling`, `Dynamics.WeightedSkewProd.lipschitzWith_skewMap`, `Dynamics.WeightedSkewProd.contractingWith_skewMap`: Lipschitz and strict contraction bounds for general and affine-vertical skew-product maps on `WeightedSkewProd`.
- `Dynamics.planarShearSkewMap`, `Dynamics.contractingWith_planarShearSkewMap_one_eighth`, `Dynamics.not_exists_contractingWith_planarShearSkewMap_one`, `Dynamics.exists_pos_and_neg_contractingWith_planarShearSkewMap`: concrete planar shear map strictly contracting on `ℝ ×_{1/8} ℝ` (`r = 3 / 4`) and failing strict contractivity on `ℝ ×_1 ℝ`.
- `Dynamics.one_sub_sum_mul_pos_of_lt_one`, `Dynamics.one_sub_sum_mul_pos_of_abs_lt_one`, `Dynamics.abs_sum_mul_lt_one_of_abs_lt_one`: convex-combination denominator positivity and sub-unit bounds in strict ordered rings.

**Sources**: [Massopust 2016](https://doi.org/10.1016/c2015-0-01882-2), *Fractal Functions, Fractal Surfaces, and Wavelets*; [Edgar 1990](https://doi.org/10.1007/978-1-4757-4134-6), *Measure, Topology, and Fractal Geometry*; [Barnsley 1986](https://doi.org/10.1007/bf01893434), *Fractal functions and interpolation*; [Rakotch 1962](https://doi.org/10.1090/s0002-9939-1962-0148046-1), *A note on contractive mappings*


