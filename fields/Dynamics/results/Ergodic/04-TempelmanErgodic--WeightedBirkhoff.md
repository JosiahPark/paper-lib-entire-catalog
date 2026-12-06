# Ergodic — TempelmanErgodic – WeightedBirkhoff

Area `PaperLib.Dynamics.Ergodic` of DeepMind's PaperLib: 267 modules, 7,347 public theorems, 1,464 definitions. This file is part 4 of 4 (22 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TempelmanErgodic/AveragingExamples` | 17 | Tempelman Pointwise Averaging for Euclidean Convex Bodies, Lattices, and Densities |
| `TempelmanErgodic/Basic` | 83 | Tempelman's Ergodic Theorem, Shift-Invariant $\sigma$-Algebras, and Dominated Pointwise Averaging |
| `TempelmanErgodic/ConvexGeometry` | 58 | Euclidean Convex Geometry, Lattice Discretization, and Subgraph Lifts |
| `TempelmanErgodic/MaximalPointwise` | 29 | Tempelman's Maximal Inequality, Pointwise Ergodic Theorem, and Dominated Pointwise Averaging |
| `TempelmanErgodic/RegularLattice` | 44 | Krengel's Spatial Birkhoff–Khinchin Ergodic Theorem on Regular Lattice Følner Sequences |
| `ThalerZweimueller` | 14 | Thaler–Zweimüller Distributional Limit Laws in Infinite Ergodic Theory |
| `TopologicalModel` | 61 | Full-Measure Isomorphism, Semi-Simplicity, Uniformity, and Topological Models |
| `Torus/Diophantine` | 62 | Fundamental-Domain Chart and Diophantine Frequencies on the Unit Torus |
| `TreeableEquivalence/AlmostStability` | 69 | Fiberwise Power Bundles, Almost-Equality Classes, and the Almost-Stability Conjecture |
| `TreeableEquivalence/Basic` | 34 | Borel Treeings and Treeable Countable Borel Equivalence Relations |
| `TreeableEquivalence/BundleTransport` | 21 | Universe and Orbit-Equivalence Transport for Borel Bundles and Graph Bundles |
| `TreeableEquivalence/CantorAlmostStability` | 9 | Cantor-Space Bernoulli Measures and Non-Smooth PMP Almost-Stability Witnesses |
| `TreeableEquivalence/QuasiPeriodic` | 105 | Borel Equivalence-Relation Bundles, Quasi-Periodic Spaces, and Gaboriau's Tree Criterion |
| `TwoDimOseledets` | 44 | Two-Dimensional Measurable Oseledets Splitting |
| `UltrafilterWeakLimit` | 29 | Ultrafilter Weak/WOT Limits and the IP van der Corput Lemma in Hilbert Spaces |
| `UniqueErgodicity` | 44 | Unique Ergodicity, Strict Ergodicity, and Furstenberg–Oxtoby Uniform Convergence |
| `UniqueMaximizer` | 10 | Walters' Weak-Star Metrization and Jenkinson's Unique-Maximizer Theorem |
| `UnrestrictedErdosProgression` | 4 | Unrestricted Erdős Progressions and Joint Shift-Dilation Recurrence |
| `VariableOrdering/Basic` | 58 | Finite Empirical Means, Uniform Mean-Field Projectors, and Variable Orderings |
| `WanderingRate` | 51 | Wandering Rates, Maharam's Recurrence Theorem, and Strong Distributional Convergence |
| `WeightedBirkhoff/Basic` | 92 | Weighted Birkhoff Sums, Smooth Bump Weights, and the Weighted Ergodic Theorem |
| `WeightedBirkhoff/Rates` | 31 | Super-Polynomial Convergence Rates for Periodic and Diophantine Quasi-Periodic Orbits |

### Tempelman Pointwise Averaging for Euclidean Convex Bodies, Lattices, and Densities

`PaperLib.Dynamics.Ergodic.TempelmanErgodic.AveragingExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/TempelmanErgodic/AveragingExamples.lean) · 17 public theorems · 1 definitions · 792 lines

Combines the abstract Tempelman maximal and dominated pointwise averaging theory (`PaperLib.Dynamics.Ergodic.TempelmanErgodic.MaximalPointwise`) with the Euclidean convex geometry, lattice discretization, and subgraph-lift estimates (`PaperLib.Dynamics.Ergodic.TempelmanErgodic.ConvexGeometry`) to establish pointwise (and hence $L^2$ mean) averaging on $(\mathbb{R}^m, \lambda_m)$ and $(\mathbb{Z}^m, \mu_{\mathrm{cnt}})$:

1. **Euclidean convex bodies**: growing bounded measurable convex sets containing balls of radii $r_n \to \infty$ in `Fin m → ℝ` and `EuclideanSpace ℝ (Fin m)`.
2. **Integer lattice restrictions**: lattice point sets `latticePoints (T n)` in `Fin m → ℤ` of growing bounded convex sets containing balls of radii $r_n \to \infty$.
3. **Homothetic dilates**: `c n • A` for bounded measurable positive-volume sets $A$ with $c_n \to \infty$, via dyadic ball dominance and dominated weighted averaging.
4. **Weighted probability densities**: concave densities on growing bounded measurable convex sets (via uniform $L^\infty$ envelopes and subgraph-lift $L^1$ translation moduli) and rescaled bounded compactly supported densities `rescaleDensity (c n) p`.
5. **Concrete `[Nontrivial]` witnesses**: growing symmetric hypercubes in `Fin m → ℝ`, growing lattice balls in `Fin m → ℤ`, and the rescaled/concave tent density `max (1 - |x 0|) 0` on `[-1, 1] ⊆ Fin 1 → ℝ`.

**Main declarations**

- `PaperLib.MeasureTheory.isPointwiseAveragingSetSeq_of_convex_ball_subset`, `PaperLib.MeasureTheory.isPointwiseAveragingSetSeq_of_convex_ball_subset_euclidean`.
- `PaperLib.MeasureTheory.isPointwiseAveragingSetSeq_latticePoints_of_convex`.
- `PaperLib.MeasureTheory.isPointwiseAveragingSetSeq_smul`.
- `PaperLib.MeasureTheory.isPointwiseAveragingMeasureSeq_withDensity_of_concave`, `PaperLib.MeasureTheory.isPointwiseAveragingMeasureSeq_withDensity_of_rescaleDensity`.
- `PaperLib.MeasureTheory.isPointwiseAveragingSetSeq_volume_hypercube`, `PaperLib.MeasureTheory.isPointwiseAveragingSetSeq_count_latticeBall`, `PaperLib.MeasureTheory.tentDensity`, `PaperLib.MeasureTheory.integral_tentDensity_eq_one`, `PaperLib.MeasureTheory.isPointwiseAveragingMeasureSeq_withDensity_rescale_tent`.

**Literature-linked results**

- *theorem, exact match* — Tempelman pointwise and `L^2` mean ergodic theorems for growing Euclidean convex bodies containing balls of radii `r_n → ∞`, their `ℤ^m` lattice restrictions, homothetic dilates `c_n • A`, concave densities on convex bodies, and rescaled compactly supported densities. (17 declarations; Krengel 1985; Tempelman 1992; Lindenstrauss 2001)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Tempelman 1992](https://doi.org/10.1007/978-94-017-1460-0), *Ergodic Theorems for Group Actions*; [Lindenstrauss 2001](https://doi.org/10.1007/s002220100162), *Pointwise theorems for amenable groups*


### Tempelman's Ergodic Theorem, Shift-Invariant $\sigma$-Algebras, and Dominated Pointwise Averaging

`PaperLib.Dynamics.Ergodic.TempelmanErgodic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/TempelmanErgodic/Basic.lean) · 83 public theorems · 15 definitions · 1,488 lines

Foundational ergodic theory for jointly measurable measure-preserving additive group actions $\gamma : G \to \Omega \to \Omega$ on probability spaces $(\Omega, \mathcal{F}, P)$:

1. **Shift-invariant mod-$P$ $\sigma$-algebras and ergodicity**: invariant $\sigma$-algebra `addActionInvariantSigma`, measure-preserving additive actions, metric transitivity, and wide-sense $L^2$ ergodicity.
2. **Weighted and set action averages and averaging sequences**: action averages along measures and sets, pointwise and $L^2$ mean averaging predicates, and asymptotic translation invariance.
3. **$L^2$ mean ergodic theorems**: pointwise averaging and asymptotic translation invariance (including every additive Følner sequence `IsAddFoelner G μ atTop T`) imply $L^2$ mean averaging.
4. **Nontrivial witnesses**: parity-flip ergodic vs. trivial non-ergodic $\mathbb{Z}$-actions on `(Fin 2, finTwoFlipProb)`, $L^2$ mean averaging of `Set.Ico (0 : ℤ) (n + 1)` and its uniform distributions on $(\mathbb{Z}, \mathrm{count})$, and refutation of $L^2$ mean averaging for constant `{0}` and `Measure.dirac 0` on $\mathbb{Z}$.

**Main declarations**

- `PaperLib.MeasureTheory.addActionInvariantSigma`, `PaperLib.MeasureTheory.IsMeasurePreservingAddAction`, `PaperLib.MeasureTheory.IsErgodicAddAction`, `PaperLib.MeasureTheory.IsWideSenseErgodicAddAction`.
- `PaperLib.MeasureTheory.addActionMeasureAvg`, `PaperLib.MeasureTheory.addActionSetAvg`, `PaperLib.MeasureTheory.IsPointwiseAveragingMeasureSeq`, `PaperLib.MeasureTheory.IsPointwiseAveragingSetSeq`, `PaperLib.MeasureTheory.IsMeanAveragingMeasureSeq`, `PaperLib.MeasureTheory.IsMeanAveragingSetSeq`, `PaperLib.MeasureTheory.IsAsymptoticallyAddInvariantMeasureSeq`.
- `PaperLib.MeasureTheory.IsPointwiseAveragingMeasureSeq.isMeanAveragingMeasureSeq`, `PaperLib.MeasureTheory.IsPointwiseAveragingSetSeq.isMeanAveragingSetSeq`, `PaperLib.MeasureTheory.IsAsymptoticallyAddInvariantMeasureSeq.isMeanAveragingMeasureSeq`, `PaperLib.MeasureTheory.IsAsymptoticallyAddInvariantMeasureSeq.exists_ae_tendsto_l1_approx`, `PaperLib.MeasureTheory.isMeanAveragingSetSeq_of_isAddFoelner`.
- `PaperLib.MeasureTheory.finTwoFlipProb`, `PaperLib.MeasureTheory.finTwoFlipAction`, `PaperLib.MeasureTheory.isMeasurePreservingAddAction_finTwoFlip`, `PaperLib.MeasureTheory.isErgodicAddAction_finTwoFlip`, `PaperLib.MeasureTheory.isWideSenseErgodicAddAction_finTwoFlip`, `PaperLib.MeasureTheory.not_isErgodicAddAction_trivial_finTwoFlip`, `PaperLib.MeasureTheory.not_isWideSenseErgodicAddAction_trivial_finTwoFlip`, `PaperLib.MeasureTheory.isMeanAveragingSetSeq_int_Ico`, `PaperLib.MeasureTheory.isMeanAveragingMeasureSeq_int_Ico`, `PaperLib.MeasureTheory.not_isMeanAveragingSetSeq_int_singleton_zero`, `PaperLib.MeasureTheory.not_isMeanAveragingMeasureSeq_dirac_zero`.

**Literature-linked results**

- *theorem, close match* — Equivalence of ergodicity with triviality of `addActionInvariantSigma`, conditional-expectation identification of limits, `L^2` mean ergodic convergence from pointwise averaging or asymptotic translation invariance (including Følner sequences), and `ℤ`-action witnesses. (83 declarations; Krengel 1985; Tempelman 1992; Lindenstrauss 2001)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Tempelman 1992](https://doi.org/10.1007/978-94-017-1460-0), *Ergodic Theorems for Group Actions*; [Lindenstrauss 2001](https://doi.org/10.1007/s002220100162), *Pointwise theorems for amenable groups*


### Euclidean Convex Geometry, Lattice Discretization, and Subgraph Lifts

`PaperLib.Dynamics.Ergodic.TempelmanErgodic.ConvexGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/TempelmanErgodic/ConvexGeometry.lean) · 58 public theorems · 5 definitions · 1,366 lines

Flags: 1 formalization caveat

Reusable Euclidean and integer-lattice geometry for Tempelman's ergodic theorem on $(\mathbb{R}^m, \lambda_m)$ and $(\mathbb{Z}^m, \mu_{\mathrm{cnt}})$:

1. Universal difference-set doubling (`Fin m → ℝ` and `EuclideanSpace ℝ (Fin m)`) via a determinant-extremal simplex sandwich, without measurability hypotheses.
2. Radial Følner bounds for convex sets containing balls (plus growing balls and boxes).
3. $\mathbb{Z}^m$ lattice discretization (`unitCubeAt`, `latticePoints`, `latticeCubeUnion`), two-sided volume sandwiching, uniform doubling, and `IsAddFoelner` on `Fin m → ℤ`.
4. Homothetic dilates $c_n \cdot A$: scaling invariance, dyadic ball dominance, and `IsAddFoelner`.
5. Subgraph lifts (`subgraph`), uniform envelope and $L^1$ translation modulus for concave densities, and $L^1$ translation continuity of `rescaleDensity`.
6. Concrete `[Nontrivial]` Følner, non-Følner, and tent-concavity witnesses.

**Main declarations**

- `PaperLib.MeasureTheory.volume_sub_self_le_of_convex`, `PaperLib.MeasureTheory.exists_volume_sub_self_le_of_convex`, `PaperLib.MeasureTheory.volume_sub_self_le_of_convex_euclidean`.
- `PaperLib.MeasureTheory.volume_vadd_symmDiff_le_of_convex_ball_subset`, `PaperLib.MeasureTheory.isAddFoelner_volume_of_convex_ball_subset`, `PaperLib.MeasureTheory.isAddFoelner_volume_of_convex_ball_subset_euclidean`.
- `PaperLib.MeasureTheory.unitCubeAt`, `PaperLib.MeasureTheory.latticePoints`, `PaperLib.MeasureTheory.latticeCubeUnion`, `PaperLib.MeasureTheory.count_latticePoints_sub_self_le_of_convex`, `PaperLib.MeasureTheory.isAddFoelner_count_latticePoints_of_convex`.
- `PaperLib.MeasureTheory.volume_smul_sub_self_le`, `PaperLib.MeasureTheory.isAddFoelner_volume_smul`.
- `PaperLib.MeasureTheory.subgraph`, `PaperLib.MeasureTheory.volume_subgraph`, `PaperLib.MeasureTheory.volume_subgraph_symmDiff`, `PaperLib.MeasureTheory.concave_density_le_of_integral_eq_one`, `PaperLib.MeasureTheory.integral_abs_indicator_sub_le_of_concave`, `PaperLib.MeasureTheory.rescaleDensity`, `PaperLib.MeasureTheory.tendsto_integral_abs_rescaleDensity_sub`.

**Literature-linked results**

- *theorem, close match* — Tempelman universal difference-set volume doubling `vol(A - A) ≤ C_m vol(A)` for convex sets in `ℝ^m`, radial Følner boundary bounds for convex bodies and homothetic dilates, `ℤ^m` lattice Følner transfer, and `L^1` translation continuity for concave and rescaled densities. (58 declarations; Krengel 1985; Tempelman 1992)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Tempelman 1992](https://doi.org/10.1007/978-94-017-1460-0), *Ergodic Theorems for Group Actions*


### Tempelman's Maximal Inequality, Pointwise Ergodic Theorem, and Dominated Pointwise Averaging

`PaperLib.Dynamics.Ergodic.TempelmanErgodic.MaximalPointwise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/TempelmanErgodic/MaximalPointwise.lean) · 29 public theorems · 3 definitions · 1,331 lines

Finite greedy Vitali–Tempelman covering on measurable commutative groups, inversion-invariant scale-$N$ Calderón transference, Banach-principle $L^1$-density pointwise upgrades, Tempelman's pointwise ergodic theorem, dominated weighted pointwise averaging, and concrete `[Nontrivial]` positive and sharpness witnesses on $(\mathbb{Z}, \mathrm{count})$ and `Fin 2`.

**Main declarations**

- `PaperLib.MeasureTheory.HasWeakTypeMaximalMeasureSeq`, `PaperLib.MeasureTheory.HasWeakTypeMaximalSetSeq`.
- `PaperLib.MeasureTheory.measure_biUnion_le_of_monotone_doubling`, `PaperLib.MeasureTheory.calderon_transference_scale_le`, `PaperLib.MeasureTheory.calderon_transference_weakType_le`, `PaperLib.MeasureTheory.hasWeakTypeMaximalSetSeq_of_monotone_doubling`.
- `PaperLib.MeasureTheory.isPointwiseAveragingMeasureSeq_of_weakType_of_asymptoticallyInvariant`, `PaperLib.MeasureTheory.isPointwiseAveragingSetSeq_of_monotone_doubling_isAddFoelner`.
- `PaperLib.MeasureTheory.isPointwiseAveragingMeasureSeq_withDensity_of_dominated`, `PaperLib.MeasureTheory.isPointwiseAveragingMeasureSeq_withDensity_of_monotone_doubling`.
- `PaperLib.MeasureTheory.isPointwiseAveragingSetSeq_int_symmIcc`, `PaperLib.MeasureTheory.isPointwiseAveragingSetSeq_int_Ico`, `PaperLib.MeasureTheory.isPointwiseAveragingMeasureSeq_int_Ico`, `PaperLib.MeasureTheory.hasWeakTypeMaximalSetSeq_int_singleton_zero`, `PaperLib.MeasureTheory.not_isPointwiseAveragingSetSeq_int_singleton_zero`.

**Literature-linked results**

- *theorem, exact match* — Finite Vitali–Tempelman covering lemma for monotone doubling sequences (`μ(A_n - A_n) ≤ C μ(A_n)`), Calderón transference to weak-type `(1, 1)` maximal bounds, Banach-principle `L^1` density upgrade to Tempelman's pointwise ergodic theorem, and dominated weighted averaging. (29 declarations; Krengel 1985; Tempelman 1992; Lindenstrauss 2001)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Cornfeld, Fomin & Sinai 1982](https://doi.org/10.1007/978-1-4615-6927-5), *Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Tempelman 1992](https://doi.org/10.1007/978-94-017-1460-0), *Ergodic Theorems for Group Actions*; [Lindenstrauss 2001](https://doi.org/10.1007/s002220100162), *Pointwise theorems for amenable groups*


### Krengel's Spatial Birkhoff–Khinchin Ergodic Theorem on Regular Lattice Følner Sequences

`PaperLib.Dynamics.Ergodic.TempelmanErgodic.RegularLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/TempelmanErgodic/RegularLattice.lean) · 44 public theorems · 7 definitions · 1,019 lines

Spatial ergodic theory on $(\mathbb{Z}^d, \mu_{\mathrm{cnt}})$ and real-valued random fields $(\mathrm{Fin}\, d \to \mathbb{Z}) \to \mathbb{R}$, building on `PaperLib.Dynamics.Ergodic.TempelmanErgodic.MaximalPointwise`: lattice box doubling (`count_Icc_sub_self_le`), finite counting-measure averages (`addActionSetAvg_count_finset`), the coordinate Følner criterion (`isAddFoelner_fin_int_of_tendsto_single`), Tempelman–Krengel pointwise averaging for regular Følner sequences (`isPointwiseAveragingSetSeq_of_regular_isAddFoelner`), the canonical shift (`fieldShift`), the strict invariant $\sigma$-algebra (`strictFieldInvariantSigma`), Krengel's spatial Birkhoff–Khinchin theorem (`ae_tendsto_fieldShift_avg_condExp`, `ae_tendsto_fieldShift_avg_integral`), and nontrivial `d = 2` witnesses (`symmBox`, non-convex `lShapedBox`, and ergodic `chessboardProb`).

**Main declarations**

- `PaperLib.MeasureTheory.count_Icc_sub_self_le`, `PaperLib.MeasureTheory.addActionSetAvg_count_finset`.
- `PaperLib.MeasureTheory.isAddFoelner_fin_int_of_tendsto_single_count`, `PaperLib.MeasureTheory.isAddFoelner_fin_int_of_tendsto_single`, `PaperLib.MeasureTheory.isAddFoelner_fin_int_of_tendsto_single_finset`.
- `PaperLib.MeasureTheory.isPointwiseAveragingSetSeq_of_regular_isAddFoelner`, `PaperLib.MeasureTheory.isPointwiseAveragingSetSeq_of_eventually_regular_isAddFoelner`.
- `PaperLib.MeasureTheory.fieldShift`, `PaperLib.MeasureTheory.fieldShiftEquiv`, `PaperLib.MeasureTheory.isMeasurePreservingAddAction_fieldShift_iff`, `PaperLib.MeasureTheory.isMeasurePreservingAddAction_fieldShift_of_single`.
- `PaperLib.MeasureTheory.strictFieldInvariantSigma`, `PaperLib.MeasureTheory.strictFieldInvariantSigma_le`, `PaperLib.MeasureTheory.measurableSet_strictFieldInvariantSigma_iff_forall`, `PaperLib.MeasureTheory.strictFieldInvariantSigma_le_addActionInvariantSigma`, `PaperLib.MeasureTheory.condExp_strictFieldInvariantSigma_ae_eq`, `PaperLib.MeasureTheory.isErgodicAddAction_fieldShift_iff_strict`, `PaperLib.MeasureTheory.condExp_strictFieldInvariantSigma_ae_eq_integral`, `PaperLib.MeasureTheory.condExp_strictFieldInvariantSigma_comp_fieldShift_eq`, `PaperLib.MeasureTheory.condExp_strictFieldInvariantSigma_comp_fieldShift`, `PaperLib.MeasureTheory.condExp_comp_fieldShift_strictFieldInvariantSigma`.
- `PaperLib.MeasureTheory.IsPointwiseAveragingSetSeq.ae_tendsto_fieldShift_avg_condExp`, `PaperLib.MeasureTheory.ae_tendsto_fieldShift_avg_condExp`, `PaperLib.MeasureTheory.ae_tendsto_fieldShift_avg_integral`.
- `PaperLib.MeasureTheory.symmBox`, `PaperLib.MeasureTheory.isAddFoelner_symmBox`, `PaperLib.MeasureTheory.isPointwiseAveragingSetSeq_symmBox`, `PaperLib.MeasureTheory.lShapedBox`, `PaperLib.MeasureTheory.lShapedBox_not_convex_latticePoints`, `PaperLib.MeasureTheory.isAddFoelner_lShapedBox`, `PaperLib.MeasureTheory.isPointwiseAveragingSetSeq_lShapedBox`, `PaperLib.MeasureTheory.chessboardField`, `PaperLib.MeasureTheory.chessboardProb`, `PaperLib.MeasureTheory.ae_tendsto_lShapedBox_chessboardProb`.

**Literature-linked results**

- *theorem, exact match* — Coordinate-shift characterization of additive Følner sequences in `ℤ^d`, Tempelman–Krengel pointwise averaging for regular Følner sequences, and Krengel's spatial Birkhoff–Khinchin `L^1` pointwise ergodic theorem for `ℤ^d` random fields. (44 declarations; Krengel 1985; Tempelman 1992)

**Sources**: [Cornfeld, Fomin & Sinai 1982](https://doi.org/10.1007/978-1-4615-6927-5), *Ergodic Theory*; [Georgii 2011](https://doi.org/10.1515/9783110250329), *Gibbs Measures and Phase Transitions*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Tempelman 1992](https://doi.org/10.1007/978-94-017-1460-0), *Ergodic Theorems for Group Actions*


### Thaler–Zweimüller Distributional Limit Laws in Infinite Ergodic Theory

`PaperLib.Dynamics.Ergodic.ThalerZweimueller` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/ThalerZweimueller.lean) · 14 public theorems · 0 definitions · 1,123 lines

Flags: 4 results depend on megatheorems

This module formalizes the distributional limit laws of infinite ergodic theory established by Maximilian Thaler and Roland Zweimüller (*Probability Theory and Related Fields* 135(1):15–52,

**Main declarations**

- `MeasureTheory.wanderingRate_one`
- `MeasureTheory.wanderingRate_pos_of_one_le`
- `MeasureTheory.integral_eq_one_of_tendsto_wanderingRate_lInfty`
- `MeasureTheory.integral_eq_one_of_tendsto_separatedWanderingRate_lInfty`
- `MeasureTheory.exists_ge_one_of_integral_eq_one_of_measure_le_one`
- `MeasureTheory.tendstoStronglyInDistribution_darlingKac_of_measure_zero`
- `MeasureTheory.not_tendstoStronglyInDistribution_generalizedArcsine_alpha_zero`
- `MeasureTheory.tendstoStronglyInDistribution_not_uniformBoolMeasure_singleton_true`
- `MeasureTheory.not_tendstoStronglyInDistribution_generalizedArcsine_of_finiteMeasure`
- `MeasureTheory.not_tendstoStronglyInDistribution_generalizedArcsine_add_one_count`
- `MeasureTheory.thaler_zweimueller_arcsine`
- `MeasureTheory.thaler_zweimueller_arcsine_right`
- `MeasureTheory.thaler_zweimueller_darling_kac_half`
- `MeasureTheory.thaler_zweimueller_darling_kac_sqrt`

**Sources**: [Aaronson 1997](https://doi.org/10.1090/surv/050), *An Introduction to Infinite Ergodic Theory*; [Munday, Kesseböhmer & Stratmann 2016](https://doi.org/10.1515/9783110439427), *Infinite Ergodic Theory of Numbers*; [Thaler & Zweimüller 2005](https://doi.org/10.1007/s00440-005-0454-3), *Distributional limit theorems in infinite ergodic theory*; [Sera & Yano 2019](https://doi.org/10.1090/tran/7722), *Multiray generalization of the arcsine laws for occupation times of infinite ergodic transformations*


### Full-Measure Isomorphism, Semi-Simplicity, Uniformity, and Topological Models

`PaperLib.Dynamics.Ergodic.TopologicalModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/TopologicalModel.lean) · 61 public theorems · 12 definitions · 766 lines

This module develops full-measure subset isomorphism for measure-preserving transformations, semi-simple and uniform topological dynamical systems, and topological models (uniquely ergodic, strictly ergodic, uniform, and strictly uniform) on canonical `Mathlib` and `PaperLib` carriers:

1. **Full-measure subset isomorphism**: `MeasureTheory.IsFullMeasureIsomorphic` characterizes two transformations `(X, μ, T)` and `(Y, ν, S)` admitting full-measure forward-invariant measurable subsets `X₀ ⊆ X` and `Y₀ ⊆ Y` together with a measure-preserving measurable equivalence `e : X₀ ≃ᵐ Y₀` intertwining the restricted maps; proved to be an equivalence relation (`refl`, `symm`, `trans`) bridging to `MeasureTheory.IsMeasurablyIsomorphic` and preserving ergodicity, weak mixing, strong mixing, and measure preservation.
2. **Semi-simplicity and uniform Birkhoff convergence**: `Dynamics.IsSemiSimple` (every point belongs to a minimal closed forward-invariant subset), `MeasureTheory.IsUniform` (uniform convergence of Birkhoff averages for every `f ∈ C(X, ℝ)`), and `MeasureTheory.IsStrictlyUniform` (uniform and semi-simple), together with Furstenberg–Oxtoby implications from unique and strict ergodicity.
3. **Topological, uniquely ergodic, strictly ergodic, uniform, and strictly uniform models**: `MeasureTheory.IsTopologicalModel`, `MeasureTheory.IsUniquelyErgodicModel`, `MeasureTheory.IsStrictlyErgodicModel`, `MeasureTheory.IsUniformModel`, and `MeasureTheory.IsStrictlyUniformModel`, their stability under `IsFullMeasureIsomorphic`, model hierarchy implications, and necessary measure-preservation and ergodicity conditions.

**Main declarations**

- `MeasureTheory.IsFullMeasureIsomorphic`, `MeasureTheory.IsFullMeasureIsomorphic.refl`, `MeasureTheory.IsFullMeasureIsomorphic.symm`, `MeasureTheory.IsFullMeasureIsomorphic.trans`, `MeasureTheory.IsFullMeasureIsomorphic.isMeasurablyIsomorphic`, `MeasureTheory.IsFullMeasureIsomorphic.ergodic_iff`: full-measure subset isomorphism equivalence relation and spectral/ergodic invariance.
- `Dynamics.IsSemiSimple`, `MeasureTheory.IsUniform`, `MeasureTheory.IsStrictlyUniform`, `MeasureTheory.IsUniquelyErgodic.isUniform`, `MeasureTheory.IsStrictlyErgodic.isStrictlyUniform`: semi-simplicity, uniform Birkhoff convergence, and Furstenberg–Oxtoby bridges.
- `MeasureTheory.IsTopologicalModel`, `MeasureTheory.IsUniquelyErgodicModel`, `MeasureTheory.IsStrictlyErgodicModel`, `MeasureTheory.IsUniformModel`, `MeasureTheory.IsStrictlyUniformModel`, `MeasureTheory.IsStrictlyErgodicModel.isStrictlyUniformModel`, `MeasureTheory.IsTopologicalModel.ergodic_of_isUniquelyErgodicModel`: topological model hierarchy and obstructions.

**Sources**: [Glasner 2003](https://doi.org/10.1090/surv/101), *Ergodic Theory via Joinings*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Krieger 1972](https://doi.org/10.1525/9780520423671-022), *On Unique Ergodicity*; [Furstenberg 1961](https://doi.org/10.2307/2372899), *Strict Ergodicity and Transformation of the Torus*


### Fundamental-Domain Chart and Diophantine Frequencies on the Unit Torus

`PaperLib.Dynamics.Ergodic.Torus.Diophantine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/Torus/Diophantine.lean) · 62 public theorems · 5 definitions · 1,092 lines

Theory under standard Lean axioms of the canonical fundamental-domain chart `PaperLib.UnitAddTorus.toUnitCube` on the unit additive torus `UnitAddTorus d = d → UnitAddCircle`, measure-preserving bridges between torus Haar measure and restricted Lebesgue measure on `[0, 1)^b` and `[0, 1]^b`, quotient-to-cube sup-norm contraction, and homogeneous Diophantine (`IsDiophantineWith`, `IsDiophantine`) and simultaneous weak Diophantine (`IsWeakDiophantineWith`, `IsWeakDiophantine`) frequency classes with full Haar measure theorems and explicit quadratic-irrational and zero witnesses.

**Main declarations**

- `PaperLib.UnitAddCircle.norm_coe_eq_distInt`, `PaperLib.UnitAddCircle.measurePreserving_zsmul`, `PaperLib.UnitAddTorus.toUnitCube`, `PaperLib.UnitAddTorus.measurePreserving_toUnitCube_pi_Ico`, `PaperLib.UnitAddTorus.measurePreserving_toUnitCube_Icc`, `PaperLib.UnitAddTorus.measurePreserving_torusMk_pi_Ico`, `PaperLib.UnitAddTorus.measurePreserving_torusMk_Icc`, `PaperLib.UnitAddTorus.norm_sub_le_norm_toUnitCube_sub`, `PaperLib.UnitAddTorus.measurePreserving_sum_zsmul`: canonical fundamental-domain chart `UnitAddTorus d → [0, 1)^d`, measure-preserving bridges between torus Haar measure and restricted Lebesgue measure on `[0, 1)^d` and `[0, 1]^d`, quotient-to-cube sup-norm contraction, and Haar preservation of nonzero integer characters.
- `PaperLib.UnitAddTorus.IsDiophantineWith`, `PaperLib.UnitAddTorus.IsDiophantine`, `PaperLib.UnitAddTorus.IsWeakDiophantineWith`, `PaperLib.UnitAddTorus.IsWeakDiophantine`, `PaperLib.UnitAddTorus.ae_isDiophantine`, `PaperLib.UnitAddTorus.ae_isWeakDiophantine`, `PaperLib.UnitAddTorus.ae_isDiophantine_and_forall_isWeakDiophantine`: torus Diophantine classes $\mathrm{DC}(\gamma, \tau)$ and $\mathrm{WDC}(\gamma, \tau)$, orbit-separation and parameter-monotonicity properties, quadratic-irrational and zero witnesses, and full Haar measure theorems.

**Literature-linked results**

- *theorem, close match* — Haar-measure preservation of fundamental-domain coordinates, implication from linear-form to simultaneous Diophantine approximation, full Haar measure of Diophantine vectors on T^d, algebraic witness sqrt 2, and Liouville non-Diophantine witnesses. (7 declarations; Cassels 1959)

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*


### Fiberwise Power Bundles, Almost-Equality Classes, and the Almost-Stability Conjecture

`PaperLib.Dynamics.Ergodic.TreeableEquivalence.AlmostStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/TreeableEquivalence/AlmostStability.lean) · 69 public theorems · 21 definitions · 1,489 lines

Flags: states conjecture(s)

Develops fiberwise power bundles (`PaperLib.Setoid.BorelBundle.PowerCarrier`, `PaperLib.Setoid.BorelBundle.powerBundle`), fiberwise almost equality (`PaperLib.Setoid.BorelBundle.AlmostEqual`), stable almost-equality class bundles (`PaperLib.Setoid.BorelBundle.IsStableAlmostEqClass`, `PaperLib.Setoid.BorelBundle.stableAlmostEqBundle`), and equivariant power/vertex-transport lemmas, states the pmp almost-stability and finite-index treeability conjectures (`PaperLib.Setoid.PmpAlmostStabilityConjecture`, `PaperLib.Setoid.FiniteIndexTreeabilityConjecture`) with universe-polymorphic elimination theorems, and proves unconditional smooth base cases under standard Lean axioms. (Universe and orbit-equivalence bundle transport live in `PaperLib.Dynamics.Ergodic.TreeableEquivalence.BundleTransport`; non-smooth pmp witnesses on Cantor space live in `PaperLib.Dynamics.Ergodic.TreeableEquivalence.CantorAlmostStability`.)

**Main declarations**

- `PaperLib.Setoid.BorelBundle.PowerCarrier`, `PaperLib.Setoid.BorelBundle.incidenceSet`, `PaperLib.Setoid.BorelBundle.instMeasurableSpacePowerCarrier`, `PaperLib.Setoid.BorelBundle.powerAct`, `PaperLib.Setoid.BorelBundle.powerBundle`: fiberwise power σ-algebra, Lusin–Novikov binary coding, and standard Borel `R`-bundle packaging.
- `PaperLib.Setoid.BorelBundle.AlmostEqual`, `PaperLib.Setoid.BorelBundle.measurableSet_almostEqual_fiberProd`, `PaperLib.Setoid.BorelBundle.IsStableAlmostEqClass`, `PaperLib.Setoid.BorelBundle.stableAlmostEqBundle`, `PaperLib.Setoid.BorelBundle.isCountable_stableAlmostEqBundle`, `PaperLib.Setoid.BorelBundleEquiv.powerBundleEquiv`, `PaperLib.Setoid.BorelBundle.comapOrbitPowerEquiv`: almost equality and functoriality of stable classes.
- `PaperLib.Setoid.BorelGraphBundle.transportVert`, `PaperLib.Setoid.BorelGraphBundle.ofFiberProdSubbundle`: vertex transport and fibered-product subbundle graph packaging.
- `PaperLib.Setoid.IsPmpTreeable`, `PaperLib.Setoid.PmpAlmostStabilityConjecture`, `PaperLib.Setoid.FiniteIndexTreeabilityConjecture`, `PaperLib.Setoid.PmpAlmostStabilityConjecture.elim`, `PaperLib.Setoid.FiniteIndexTreeabilityConjecture.isPmpTreeable`: pmp treeability and universe-polymorphic conjecture eliminators.
- `PaperLib.Setoid.IsSmooth.exists_isQuasiPeriodicTree_stableAlmostEqBundle`, `PaperLib.Setoid.IsSmooth.of_hasFiniteIndex`, `PaperLib.Setoid.IsSmooth.isTreeableBorel_of_hasFiniteIndex`: unconditional smooth base cases.

**Literature-linked results**

- *conjecture, close match* — Open pmp almost-stability conjecture asserting that over any pmp countable Borel equivalence relation and quasi-periodic countable Borel bundle, every invariant almost-equality class bundle admits an a.e. treeing with quasi-periodic edge bundle. (1 declaration; Gaboriau 2000)
- *conjecture, exact match* — Open finite-index treeability conjecture (Gaboriau; Kechris–Miller Problem 28.7) asserting that every pmp countable Borel equivalence relation containing a finite-index treeable Borel subrelation is pmp-treeable. (1 declaration; Kechris & Miller 2004)
- *theorem, close match* — Standard Borel structure of countable-fiber power bundles via Lusin–Novikov partitions, Borel measurability of fiberwise almost equality via E_0 reduction, and Borel treeability of finite-index extensions of smooth equivalence relations. (7 declarations; Jackson, Kechris & Louveau 2002)

**Sources**: [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Kechris 2010](https://doi.org/10.1090/surv/160), *Global Aspects of Ergodic Group Actions*; [Gaboriau 2000](https://doi.org/10.1007/s002229900019), *Coût des relations d’équivalence et des groupes*; [Jackson, Kechris & Louveau 2002](https://doi.org/10.1142/s0219061302000138), *Countable Borel equivalence relations*


### Borel Treeings and Treeable Countable Borel Equivalence Relations

`PaperLib.Dynamics.Ergodic.TreeableEquivalence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/TreeableEquivalence/Basic.lean) · 34 public theorems · 9 definitions · 1,469 lines

This module develops Borel graphings (`PaperLib.Setoid.IsGraphing`), Borel treeings (`PaperLib.Setoid.IsTreeing`), and treeable countable Borel equivalence relations (`PaperLib.Setoid.IsTreeableBorel`), together with connected-fiber tree contractions (`PaperLib.SimpleGraph.retractGraph`, `PaperLib.SimpleGraph.IsTree.retractGraph`), permanence under measurable orbit equivalence, smoothness, measurable subtype restriction, and Borel reducibility (`PaperLib.Setoid.BorelReducible.isTreeableBorel`), and concrete positive and negative benchmarks (`Multiplicative ℤ` free actions, `TauCeti.eZero`, and `⊤` on `ℝ`) under standard Lean axioms.

**Main declarations**

- `PaperLib.SimpleGraph.retractGraph`, `PaperLib.SimpleGraph.IsAcyclic.retractGraph`, `PaperLib.SimpleGraph.IsTree.retractGraph`: quotient simple graph along a vertex map and preservation of acyclicity and tree structure under connected-fiber retractions.
- `PaperLib.Setoid.IsGraphing`, `PaperLib.Setoid.IsTreeing`, `PaperLib.Setoid.isTreeing_iff_forall_induce_isTree`, `PaperLib.Setoid.IsTreeableBorel`: Borel graphings, Borel treeings (characterized both globally via `SimpleGraph.IsAcyclic` and classwise via `SimpleGraph.IsTree`), and treeable countable Borel equivalence relations.
- `PaperLib.Setoid.isTreeableBorel_bot`, `PaperLib.Setoid.MeasurableOrbitEquiv.isTreeableBorel_iff`, `PaperLib.Setoid.IsSmooth.isTreeableBorel`, `PaperLib.Setoid.IsTreeableBorel.subtype`, `PaperLib.Setoid.BorelReducible.isTreeableBorel`, `PaperLib.Setoid.BorelBireducible.isTreeableBorel_iff`: permanence properties of treeability.
- `PaperLib.Setoid.isTreeableBorel_orbitRel_int`, `PaperLib.Setoid.isTreeableBorel_eZero`, `PaperLib.Setoid.not_isTreeableBorel_top_real`: positive and negative treeability benchmarks.

**Literature-linked results**

- *theorem, close match* — Treeability of smooth countable Borel equivalence relations, Z-orbit equivalence relations, and the hyperfinite relation E_0 on 2^N, closure under invariant restrictions and Borel reductions, and uncountability obstruction for the indiscrete relation on R. (9 declarations; Jackson, Kechris & Louveau 2002)

**Sources**: [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Kechris 2010](https://doi.org/10.1090/surv/160), *Global Aspects of Ergodic Group Actions*; [Adams 1990](https://doi.org/10.1017/s0143385700005368), *Trees and amenable equivalence relations*; [Jackson, Kechris & Louveau 2002](https://doi.org/10.1142/s0219061302000138), *Countable Borel equivalence relations*


### Universe and Orbit-Equivalence Transport for Borel Bundles and Graph Bundles

`PaperLib.Dynamics.Ergodic.TreeableEquivalence.BundleTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/TreeableEquivalence/BundleTransport.lean) · 21 public theorems · 15 definitions · 494 lines

Develops carrier retyping (`PaperLib.Setoid.BorelBundle.retypeCarrier`, `PaperLib.Setoid.BorelGraphBundle.retype`, `PaperLib.Setoid.BorelGraphBundle.ulift`), measurable-orbit-equivalence pullbacks (`PaperLib.Setoid.BorelBundle.comapOrbit`, `PaperLib.Setoid.BorelBundleHom.comapOrbit`, `PaperLib.Setoid.BorelBundleEquiv.comapOrbit`, `PaperLib.Setoid.BorelGraphBundle.comapOrbit`), and preservation of countability, quasi-periodicity, and fiberwise tree structure under standard Lean axioms.

**Main declarations**

- `PaperLib.Setoid.BorelBundle.retypeCarrier`, `PaperLib.Setoid.BorelBundle.retypeCarrierEquiv`: carrier retyping and induced `BorelBundleEquiv`.
- `PaperLib.Setoid.BorelBundle.comapOrbit`, `PaperLib.Setoid.BorelBundle.comapOrbitFiberEquiv`, `PaperLib.Setoid.BorelBundle.comapOrbit_isCountable_iff`, `PaperLib.Setoid.BorelBundle.comapOrbit_orbitSetoid_eq`, `PaperLib.Setoid.BorelBundle.comapOrbit_isQuasiPeriodic_iff`, `PaperLib.Setoid.BorelBundle.comapOrbitRestrictBaseEquiv`: pullback of Borel bundles along measurable orbit equivalences.
- `PaperLib.Setoid.BorelBundleHom.comapOrbit`, `PaperLib.Setoid.BorelBundleEquiv.fiberEquiv`, `PaperLib.Setoid.BorelBundleEquiv.isCountable_iff`, `PaperLib.Setoid.BorelBundleEquiv.isQuasiPeriodic_iff`, `PaperLib.Setoid.BorelBundleEquiv.subbundle`, `PaperLib.Setoid.BorelBundleEquiv.restrictBase`, `PaperLib.Setoid.BorelBundleEquiv.comapOrbit`: morphism and equivalence transport.
- `PaperLib.Setoid.BorelGraphBundle.comapOrbit`, `PaperLib.Setoid.BorelGraphBundle.comapOrbit_isTreeBundle_iff`, `PaperLib.Setoid.BorelGraphBundle.retype`, `PaperLib.Setoid.BorelGraphBundle.retype_isTreeBundle_iff`, `PaperLib.Setoid.BorelGraphBundle.ulift`, `PaperLib.Setoid.BorelGraphBundle.ulift_isTreeBundle_iff`, `PaperLib.Setoid.BorelGraphBundle.ulift_edge_isQuasiPeriodic_iff`: graph bundle transport and universe lifting.

**Literature-linked results**

- *theorem, close match* — Projection, cocycle action, fiber, and orbit-setoid equivariance laws for carrier retyping and orbit-equivalence pullbacks of Borel bundles and Borel graph bundles. (5 declarations; Gaboriau 2000)

**Sources**: [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Gaboriau 2000](https://doi.org/10.1007/s002229900019), *Coût des relations d’équivalence et des groupes*


### Cantor-Space Bernoulli Measures and Non-Smooth PMP Almost-Stability Witnesses

`PaperLib.Dynamics.Ergodic.TreeableEquivalence.CantorAlmostStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/TreeableEquivalence/CantorAlmostStability.lean) · 9 public theorems · 5 definitions · 621 lines

Constructs the uniform `(1/2, 1/2)`-Bernoulli probability measure `PaperLib.Setoid.uniformCantorMeasure` on Cantor space `ℕ → Bool` and product measure `PaperLib.Setoid.cantorBoolMeasure` on `(ℕ → Bool) × Bool`, proves measure preservation for `TauCeti.eZero` and the finite-index pair `E₀ × Δ_Bool ≤ E₀ × ⊤_Bool`, proves treeability of both relations, and proves that over non-smooth countable Borel equivalence relations the Cayley finite-subset bundle fails vertex quasi-periodicity while admitting a Borel tree bundle with quasi-periodic edge bundle, under standard Lean axioms.

**Main declarations**

- `PaperLib.Setoid.uniformCantorMeasure`, `PaperLib.Setoid.isMeasurePreserving_eZero_uniformCantorMeasure`: uniform Bernoulli product probability measure on `ℕ → Bool` and `E₀`-invariance.
- `PaperLib.Setoid.cantorBoolMeasure`, `PaperLib.Setoid.isMeasurePreserving_eZero_prod_bot_cantorBoolMeasure`, `PaperLib.Setoid.isMeasurePreserving_eZero_prod_fst_cantorBoolMeasure`, `PaperLib.Setoid.isTreeableBorel_eZero_prod_bot`, `PaperLib.Setoid.isTreeableBorel_eZero_prod_fst`: non-smooth pmp index-2 treeable subrelation witnesses on `(ℕ → Bool) × Bool`.
- `PaperLib.Setoid.not_isQuasiPeriodic_finiteSubsets_cayleyBundle`, `PaperLib.Setoid.exists_treeBundle_quasiPeriodic_edge_finiteSubsets_cayleyBundle`: Cayley finite-subset almost-stability results (vertex non-quasi-periodicity vs. edge-quasi-periodic Borel tree bundle).

**Literature-linked results**

- *theorem, close match* — Measure-preservation and Borel treeability of E_0 and its finite extensions on 2^N x Bool, non-smoothness of finite-subset Cayley bundles over E_0, and explicit Borel treeing with quasi-periodic edge bundle. (7 declarations; Jackson, Kechris & Louveau 2002)

**Sources**: [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Jackson, Kechris & Louveau 2002](https://doi.org/10.1142/s0219061302000138), *Countable Borel equivalence relations*


### Borel Equivalence-Relation Bundles, Quasi-Periodic Spaces, and Gaboriau's Tree Criterion

`PaperLib.Dynamics.Ergodic.TreeableEquivalence.QuasiPeriodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/TreeableEquivalence/QuasiPeriodic.lean) · 105 public theorems · 39 definitions · 1,296 lines

Develops Borel equivalence-relation bundles (`PaperLib.Setoid.BorelBundle`), equivariant Borel bundle morphisms and equivalences (`PaperLib.Setoid.BorelBundleHom`, `PaperLib.Setoid.BorelBundleEquiv`), orbit equivalence relations (`PaperLib.Setoid.BorelBundle.orbitSetoid`), Borel fundamental domains and quasi-periodicity (`PaperLib.Setoid.BorelBundle.IsFundamentalDomain`, `PaperLib.Setoid.BorelBundle.IsQuasiPeriodic`), Borel graph and tree bundles (`PaperLib.Setoid.BorelGraphBundle`, `PaperLib.Setoid.BorelGraphBundle.IsTreeBundle`, `PaperLib.Setoid.BorelGraphBundle.IsQuasiPeriodicTree`), and Gaboriau's quasi-periodic tree criterion for treeability (`PaperLib.Setoid.isTreeableBorel_iff_exists_isQuasiPeriodicTree`) under standard Lean axioms.

**Main declarations**

- `PaperLib.Setoid.restrict`, `PaperLib.Setoid.BorelBundle`, `PaperLib.Setoid.BorelBundle.fiber`, `PaperLib.Setoid.BorelBundle.Fiber`, `PaperLib.Setoid.BorelBundle.fiberEquiv`, `PaperLib.Setoid.BorelBundle.IsCountable`, `PaperLib.Setoid.BorelBundleHom`, `PaperLib.Setoid.BorelBundleEquiv`: Borel `R`-bundles, fibers, morphisms, and equivalences.
- `PaperLib.Setoid.BorelBundle.IsInvariant`, `PaperLib.Setoid.BorelBundle.orbitSetoid`, `PaperLib.Setoid.BorelBundle.IsFundamentalDomain`, `PaperLib.Setoid.BorelBundle.HasFundamentalDomain`, `PaperLib.Setoid.BorelBundle.IsQuasiPeriodic`, `PaperLib.Setoid.BorelBundle.restrictBase`, `PaperLib.Setoid.BorelBundle.isSmooth_orbitSetoid_iff_hasFundamentalDomain`, `PaperLib.Setoid.BorelBundle.isSmooth_orbitSetoid_iff_isQuasiPeriodic`: orbit Borelness and smoothness.
- `PaperLib.Setoid.BorelBundleHom.isQuasiPeriodic`, `PaperLib.Setoid.BorelBundle.subbundle`, `PaperLib.Setoid.BorelBundle.sigma`, `PaperLib.Setoid.BorelBundle.fiberProd`, `PaperLib.Setoid.unitBundle`, `PaperLib.Setoid.cayleyBundle`: functorial permanence of quasi-periodicity and canonical bundles.
- `PaperLib.Setoid.BorelGraphBundle`, `PaperLib.Setoid.BorelGraphBundle.fiberGraph`, `PaperLib.Setoid.BorelGraphBundle.IsTreeBundle`, `PaperLib.Setoid.BorelGraphBundle.IsQuasiPeriodicTree`, `PaperLib.Setoid.isTreeableBorel_iff_exists_isQuasiPeriodicTree`: Gaboriau's quasi-periodic tree theorem.

**Literature-linked results**

- *theorem, close match* — Equivalence of quasi-periodicity of a countable Borel bundle with smoothness of its orbit equivalence relation and existence of a Borel fundamental domain, quasi-periodicity of the Cayley bundle, and characterization of Borel treeability via quasi-periodic tree bundles. (6 declarations; Hjorth 2012)

**Sources**: [Kechris & Miller 2004](https://doi.org/10.1007/b99421), *Topics in Orbit Equivalence*; [Kechris 2010](https://doi.org/10.1090/surv/160), *Global Aspects of Ergodic Group Actions*; [Gaboriau 2000](https://doi.org/10.1007/s002229900019), *Coût des relations d’équivalence et des groupes*; [Hjorth 2012](https://doi.org/10.1142/s0219061312500031), *Treeable equivalence relations*


### Two-Dimensional Measurable Oseledets Splitting

`PaperLib.Dynamics.Ergodic.TwoDimOseledets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/TwoDimOseledets.lean) · 44 public theorems · 8 definitions · 1,457 lines

Deterministic two-dimensional Ruelle–Oseledets filtration, measurable two-dimensional Oseledets splitting for invertible planar linear cocycles over finite-measure-preserving automorphisms, and concrete hyperbolic/identity witnesses on `(Bool, uniformBoolMeasure)`.

**Main declarations**

- `MeasureTheory.planarProduct`, `MeasureTheory.tendsto_log_norm_symm_step_div_zero`, `MeasureTheory.existsUnique_planar_oseledets_line`, `MeasureTheory.eq_of_tendsto_log_norm_planarProduct_bot`: deterministic 2D Ruelle–Oseledets filtration (`\label{lem:erg-deterministic-planar-oseledets}`).
- `MeasureTheory.oseledetsStableDir`, `MeasureTheory.oseledetsUnstableDir`, `MeasureTheory.oseledetsStableDir_congr_orbit`, `MeasureTheory.oseledetsStableDir_semiconj`, `MeasureTheory.oseledetsStableDir_bilateralShift`, `MeasureTheory.measurable_oseledetsStableDir`, `MeasureTheory.aemeasurable_oseledetsStableDir`, `MeasureTheory.measurable_oseledetsUnstableDir`, `MeasureTheory.aemeasurable_oseledetsUnstableDir`, `MeasureTheory.ae_oseledets_regular_set`, `MeasureTheory.ae_oseledetsStableDir_equivariant`, `MeasureTheory.ae_oseledetsUnstableDir_equivariant`, `MeasureTheory.ae_oseledetsStableDir_ne_oseledetsUnstableDir`, `MeasureTheory.ae_isCompl_oseledets_submodules`, `MeasureTheory.ae_tendsto_oseledets_forward`, `MeasureTheory.ae_tendsto_oseledets_backward`, `MeasureTheory.ae_tendsto_oseledets_bidirectional`: measurable Oseledets splitting (`\label{thm:erg-two-dim-oseledets}`).
- `MeasureTheory.boolNotMeasurableEquiv`, `MeasureTheory.hyperbolicBoolCocycle`, `MeasureTheory.exists_nontrivial_two_dim_oseledets_witnesses`: nontrivial hyperbolic and identity witnesses (`\label{prop:erg-two-dim-oseledets-witnesses}`).

**Sources**: [Viana 2014](https://doi.org/10.1017/cbo9781139976602), *Lectures on Lyapunov Exponents*; [Barreira & Pesin 2007](https://doi.org/10.1017/cbo9781107326026), *Nonuniform Hyperbolicity*; [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Ruelle 1979](https://doi.org/10.1007/bf02684768), *Ergodic theory of differentiable dynamical systems*


### Ultrafilter Weak/WOT Limits and the IP van der Corput Lemma in Hilbert Spaces

`PaperLib.Dynamics.Ergodic.UltrafilterWeakLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/UltrafilterWeakLimit.lean) · 29 public theorems · 7 definitions · 1,390 lines

This module develops ultrafilter weak limits (`PaperLib.Dynamics.weakIPLim`), weak operator topology (WOT) ultrafilter limits (`PaperLib.Dynamics.wotIPLim`), self-adjointness of contractive idempotent projections, ordered `Finset ℕ` chain extraction from idempotent ultrafilters in `Hindman.deltaSet (PartialSemigroup.NonemptyFinset ℕ)`, and the Hilbert-space IP van der Corput lemma, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Dynamics.weakIPLim`, `PaperLib.Dynamics.wotIPLim`: weak and WOT ultrafilter limits in complex Hilbert spaces.
- `PaperLib.Dynamics.nonemptyFinsetBiUnion`: union of a nonempty finite subcollection of nonempty finite sets bundled as `PartialSemigroup.NonemptyFinset β`.

**Main results**

- `PaperLib.Dynamics.weakIPLim_inner`, `PaperLib.Dynamics.tendsto_inner_weakIPLim`, `PaperLib.Dynamics.norm_weakIPLim_le`, `PaperLib.Dynamics.weakIPLim_add`, `PaperLib.Dynamics.weakIPLim_smul`, `PaperLib.Dynamics.weakIPLim_continuousLinearMap`: algebraic, norm, and continuity properties of `weakIPLim`.
- `PaperLib.Dynamics.wotIPLim_apply`, `PaperLib.Dynamics.wotIPLim_inner`, `PaperLib.Dynamics.tendsto_inner_wotIPLim`, `PaperLib.Dynamics.norm_wotIPLim_le`, `PaperLib.Dynamics.wotIPLim_commute_clm`, `PaperLib.Dynamics.wotIPLim_commute`, `PaperLib.Dynamics.wotIPLim_adjoint`: WOT ultrafilter limit properties.
- `PaperLib.Dynamics.isSelfAdjoint_of_mul_self_of_norm_le_one`, `PaperLib.Dynamics.isStarProjection_of_mul_self_of_norm_le_one`, `PaperLib.Dynamics.tendsto_norm_sub_self_of_wotIPLim_eq`: self-adjointness of contractive idempotents and strong convergence at WOT fixed points.
- `PaperLib.Dynamics.exists_orderedFinset_chain_of_idempotent`, `PaperLib.Dynamics.weakIPLim_eq_zero_of_ipVanDerCorput`: ordered block extraction along idempotent ultrafilters and the Hilbert-space IP van der Corput lemma.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Bergelson, Furstenberg & McCutcheon 1996](https://doi.org/10.1017/s0143385700010130), *IP-sets and polynomial recurrence*


### Unique Ergodicity, Strict Ergodicity, and Furstenberg–Oxtoby Uniform Convergence

`PaperLib.Dynamics.Ergodic.UniqueErgodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/UniqueErgodicity.lean) · 44 public theorems · 3 definitions · 870 lines

This module develops uniquely ergodic and strictly ergodic dynamical systems on measurable and topological spaces, connecting invariance-simplex collapse, topological support minimality, Furstenberg–Oxtoby uniform and pointwise Birkhoff convergence, and Kronecker–Weyl equidistribution:

1. **Unique ergodicity and strict ergodicity**: `MeasureTheory.IsUniquelyErgodic` characterizes maps admitting a unique invariant probability measure `MeasureTheory.IsUniquelyErgodic.uniqueErgodicMeasure`, and `MeasureTheory.IsStrictlyErgodic` combines continuity, topological minimality (`Dynamics.IsMinimalSubset`), and unique ergodicity.
2. **Ergodicity, conjugacy, factor descent, and support minimality**: nonemptiness, automatic ergodicity of the unique invariant measure, topological conjugacy invariance, factor descent onto compact metrizable spaces, uniqueness of `μ.support` as the minimal closed forward-invariant subset, and strict-positivity characterizations (`Measure.IsOpenPosMeasure`, full support).
3. **Furstenberg–Oxtoby characterizations**: four-way `List.TFAE` and pairwise equivalences on nonempty compact metrizable spaces across uniform and pointwise convergence on `C(X, ℝ)` and dense subsets, plus limit identification and the dense-orbit / minimal criterion.
4. **Kronecker–Weyl circle rotations and `[Nontrivial]` witnesses**: four-way `List.TFAE` for left rotations `(a + ·)` on `AddCircle p` (`p > 0`), uniform Cesàro equidistribution against `AddCircle.haarAddCircle`, and `[Nontrivial]` separation witnesses on `AddCircle (1 : ℝ)` and `Bool`.

**Main declarations**

- `MeasureTheory.IsUniquelyErgodic`, `MeasureTheory.IsUniquelyErgodic.uniqueErgodicMeasure`, `MeasureTheory.IsStrictlyErgodic`, `MeasureTheory.isStrictlyErgodic_iff_forall_isClosed`: unique and strict ergodicity predicates and unique invariant probability measure API.
- `MeasureTheory.IsUniquelyErgodic.ergodic_uniqueErgodicMeasure`, `Homeomorph.isUniquelyErgodic_iff_of_semiconj`, `Homeomorph.isStrictlyErgodic_iff_of_semiconj`, `MeasureTheory.IsUniquelyErgodic.of_surjective_semiconj`, `MeasureTheory.IsUniquelyErgodic.isMinimalSubset_support`, `MeasureTheory.IsUniquelyErgodic.eq_support_of_isMinimalSubset`, `MeasureTheory.isStrictlyErgodic_iff_isUniquelyErgodic_and_isOpenPosMeasure`: ergodicity, conjugacy, factor descent, and support minimality.
- `MeasureTheory.isUniquelyErgodic_furstenberg_oxtoby_tfae`, `MeasureTheory.IsUniquelyErgodic.tendstoUniformly_birkhoffAverage_integral`, `MeasureTheory.isUniquelyErgodic_iff_exists_continuous_tendsto_of_dense_orbit`, `MeasureTheory.isUniquelyErgodic_iff_exists_continuous_tendsto_of_minimal`: Furstenberg–Oxtoby uniform, pointwise, dense-observable, and dense-orbit characterizations.
- `AddCircle.isUniquelyErgodic_add_left_tfae`, `AddCircle.uniqueErgodicMeasure_add_left`, `AddCircle.tendstoUniformly_birkhoffAverage_add_left`, `AddCircle.tendstoUniformly_cesaro_add_left`, `MeasureTheory.exists_nontrivial_isStrictlyErgodic`, `MeasureTheory.exists_nontrivial_not_isUniquelyErgodic`, `MeasureTheory.exists_nontrivial_not_isStrictlyErgodic`: Kronecker–Weyl circle rotations and `[Nontrivial]` separation witnesses.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Oxtoby 1952](https://doi.org/10.1090/s0002-9904-1952-09580-x), *Ergodic sets*; [Furstenberg 1961](https://doi.org/10.2307/2372899), *Strict Ergodicity and Transformation of the Torus*


### Walters' Weak-Star Metrization and Jenkinson's Unique-Maximizer Theorem

`PaperLib.Dynamics.Ergodic.UniqueMaximizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/UniqueMaximizer.lean) · 10 public theorems · 3 definitions · 1,288 lines

This module develops two foundational theorems in ergodic optimization on compact metric Borel spaces:

1. **Walters' weak-star metrization and separating unit-norm sequence**: `Dynamics.weakStarSeqDist` and `Dynamics.exists_seq_norm_eq_one_separating_probabilityMeasure` construct a unit-norm sequence `γ : ℕ → C(X, ℝ)` separating Borel probability measures and inducing a complete metric `weakStarSeqDist γ` generating the weak-star topology on `MeasureTheory.ProbabilityMeasure X`.
2. **Jenkinson's unique-maximizer theorem**: `Dynamics.exists_continuousMap_unique_maximizer_of_ergodic` and `Dynamics.exists_continuousMap_maximizing_set_eq_singleton_of_ergodic` prove that every ergodic invariant Borel probability measure $\mu$ of a continuous self-map $T : X \to X$ on a compact metric Borel space is uniquely maximized over all $T$-invariant Borel probability measures by some continuous observable $h \in C(X, \mathbb{R})$.
3. **`[Nontrivial]` witnesses**: positive and sharpness witnesses on `Bool` under `id`.

**Main declarations**

- `Dynamics.weakStarSeqDist`: weighted $\ell^1$ discrepancy between probability measures along a sequence in $C(X, \mathbb{R})$.
- `Dynamics.exists_seq_norm_eq_one_separating_probabilityMeasure`: Walters' weak-star metrization and unit-norm separating sequence on `MeasureTheory.ProbabilityMeasure X`.
- `Dynamics.exists_continuousMap_unique_maximizer_of_ergodic`: Jenkinson's theorem that every ergodic Borel probability measure is the strict unique maximizer of a continuous observable.
- `Dynamics.exists_continuousMap_maximizing_set_eq_singleton_of_ergodic`: maximizing-set singleton formulation of Jenkinson's theorem.
- `Dynamics.exists_nontrivial_ergodic_unique_maximizer_bool`, `Dynamics.exists_nontrivial_nonergodic_not_uniquely_maximized_bool`: `[Nontrivial]` positive and ergodicity-sharpness witnesses on `Bool`.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Jenkinson 2006](https://doi.org/10.3934/dcds.2006.15.197), *Ergodic optimization*; [Jenkinson 2018](https://doi.org/10.1017/etds.2017.142), *Ergodic optimization in dynamical systems*


### Unrestricted Erdős Progressions and Joint Shift-Dilation Recurrence

`PaperLib.Dynamics.Ergodic.UnrestrictedErdosProgression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/UnrestrictedErdosProgression.lean) · 4 public theorems · 1 definitions · 904 lines

This module develops the single-shift three-component symbolic ergodic machinery underlying the shifted unrestricted sumset theorem of Kousek and Radić (2025):

1. **Constrained restricted-sumset extraction from Erdős progressions** (`PaperLib.Dynamics.exists_infinite_unrestricted_add_of_erdosProgression`): extracting an infinite subset `B ⊆ Γ` disjoint from a prescribed finite forbidden set `F₀` such that `b +ᵥ x₀ ∈ U₁` for all `b ∈ B` and `(b₁ + b₂) +ᵥ x₀ ∈ U₂` for all distinct `b₁, b₂ ∈ B`.
2. **Observable-maximizing ergodic Furstenberg correspondence** (`PaperLib.MeasureTheory.exists_ergodicVAdd_isFolnerGeneric_of_continuousMap`): given a continuous observable `f₀ : C(X, ℝ)` whose Følner averages along the orbit of `a` converge to `c`, constructing an ergodic `Γ`-invariant Borel probability measure `μ` with `c ≤ ∫ x, f₀ x ∂μ` together with a Følner sequence `Ψ` along which `a` is generic for `μ`.
3. **Doubling-coset Kronecker Erdős progression for triple clopen sets** (`PaperLib.MeasureTheory.exists_isErdosProgression_mem_and_shift_mem_of_measureReal_gt_two`): for an ergodic compact metrizable Borel `ℤ`-system `(X, μ₀)` with clopen sets `E, F₀, F₁` satisfying `2 < μ₀.real F₀ + μ₀.real F₁ + 2 * μ₀.real E` and a Følner-generic point `a`, producing `t ∈ {0, 1}` and a three-term `ℤ`-Erdős progression `(a, x₁, x₂)` with `x₁ ∈ F_t` and `(t : ℤ) +ᵥ x₂ ∈ E`.
4. **Joint symbolic encoding for lower natural density above `1 / 2`** (`PaperLib.MeasureTheory.exists_infinite_unrestricted_add_shift_of_lowerNaturalDensity_gt_half`): encoding `A ⊆ ℕ` simultaneously with `{n | 2 * n ∈ A}` and `{n | 2 * n + 1 ∈ A}` in `(BooleanShiftSpace ℤ)³` to obtain an infinite `B ⊆ ℕ≥1` and `t ≤ 1` with `B + B + t ⊆ A`.

**Main definitions**

- None (all results are formulated on canonical `Mathlib` and `PaperLib` carriers).

**Main results**

- `PaperLib.Dynamics.exists_infinite_unrestricted_add_of_erdosProgression`
- `PaperLib.MeasureTheory.exists_ergodicVAdd_isFolnerGeneric_of_continuousMap`
- `PaperLib.MeasureTheory.exists_isErdosProgression_mem_and_shift_mem_of_measureReal_gt_two`
- `PaperLib.MeasureTheory.exists_infinite_unrestricted_add_shift_of_lowerNaturalDensity_gt_half`

**Sources**: [Host & Kra 2018](https://doi.org/10.1090/surv/236), *Nilpotent Structures in Ergodic Theory*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Kra, Moreira, Richter & Robertson 2023](https://doi.org/10.1090/jams/1030), *Infinite sumsets in sets with positive density*; [Kra, Moreira, Richter & Robertson 2025](https://doi.org/10.1007/s00222-025-01371-8), *The density finite sums theorem*; [Kousek 2026](https://doi.org/10.1017/fms.2025.10157), *Asymmetric infinite sumsets in large sets of integers*


### Finite Empirical Means, Uniform Mean-Field Projectors, and Variable Orderings

`PaperLib.Dynamics.Ergodic.VariableOrdering.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/VariableOrdering/Basic.lean) · 58 public theorems · 10 definitions · 695 lines

This module develops algebraic foundations for finite-state empirical averaging, full-rank (trivial) idempotent matrix projectors, the rank-one uniform mean-field projector, and permutation-weighted variable orderings for non-commutative ordered matrix monomials. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Dynamics.meanVal`, `PaperLib.Dynamics.meanValLinearMap`: finite empirical arithmetic mean on an arbitrary finite index type over a division semiring (or semifield).
- `PaperLib.Dynamics.IsTrivialProjector`: predicate for full-rank idempotent matrices.
- `PaperLib.Dynamics.uniformMeanFieldProj`: rank-one uniform mean-field projector with constant entries `(Fintype.card ι : R)⁻¹`.
- `PaperLib.Dynamics.VariableOrdering`, `PaperLib.Dynamics.matrixFactorProduct`, `PaperLib.Dynamics.orderedMatrixMonomial`, `PaperLib.Dynamics.standardOrdering`, `PaperLib.Dynamics.balancedOrdering`, `PaperLib.Dynamics.twoVarOrdering`: permutation-weighted variable orderings and ordered matrix monomials.

**Main results**

- `PaperLib.Dynamics.isTrivialProjector_iff_range_eq_top`, `PaperLib.Dynamics.isTrivialProjector_iff_eq_one`, `PaperLib.Dynamics.eq_one_of_isIdempotentElem_of_rank_eq_card`: characterization of full-rank idempotent matrices as the identity matrix.
- `PaperLib.Dynamics.isIdempotentElem_uniformMeanFieldProj`, `PaperLib.Dynamics.uniformMeanFieldProj_mul_diagonal_mul_self`, `PaperLib.Dynamics.pow_succ_uniformMeanFieldProj_mul_diagonal`, `PaperLib.Dynamics.pow_uniformMeanFieldProj_mul_diagonal_mulVec_one`, `PaperLib.Dynamics.rank_uniformMeanFieldProj`, `PaperLib.Dynamics.not_isTrivialProjector_uniformMeanFieldProj`: idempotency, rank, sandwich, and power-collapse identities for the uniform mean-field projector against diagonal matrices.
- `PaperLib.Dynamics.sum_weights_perm_invariant`, `PaperLib.Dynamics.orderedMatrixMonomial_one`, `PaperLib.Dynamics.orderedMatrixMonomial_eq_diagonal_iff_eq_one`, `PaperLib.Dynamics.orderedMatrixMonomial_uniformMeanFieldProj_mulVec_one`, `PaperLib.Dynamics.orderedMatrixMonomial_uniformMeanFieldProj_mulVec_one_invariant`, `PaperLib.Dynamics.exists_orderedMatrixMonomial_ne_of_uniformMeanFieldProj`: diagonal collapse characterizing the identity projector, ordering invariance on the all-ones vector under the uniform mean-field projector, and operator-level ordering sensitivity.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Dynamics.Ergodic.VariableOrdering.Basic` covering finite-state empirical arithmetic means, full-rank idempotent matrix projectors, the rank-one uniform mean-field projector, and permutation-weighted variable orderings for non-commutative ordered matrix monomials. (58 declarations; Horn & Johnson 1985; Lang 2002)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Wandering Rates, Maharam's Recurrence Theorem, and Strong Distributional Convergence

`PaperLib.Dynamics.Ergodic.WanderingRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/WanderingRate.lean) · 51 public theorems · 7 definitions · 1,423 lines

This module develops foundational tools of infinite ergodic theory under standard Lean axioms on $\sigma$-finite and general measure spaces $(X, \mathcal{B}, m)$: $\sigma$-finite Radon–Nikodym transfer operators, Maharam's recurrence theorem, first return layers and Perron–Frobenius wandering-rate representations, uniform sweeping observables, separated wandering rates across dynamically separated partitions, and strong distributional convergence with Slutsky rescaling.

**Main declarations**

- `MeasureTheory.isTransferOperator_transferOperator_of_sigmaFinite`: transfer-operator duality on $\sigma$-finite measure spaces.
- `MeasureTheory.MeasurePreserving.conservative_of_iUnion_preimage_ae_univ`: Maharam's recurrence theorem from a finite-measure sweep-out set.
- `MeasureTheory.firstReturnLayer`, `MeasureTheory.measure_firstReturnLayer_eq`, `MeasureTheory.Conservative.tendsto_measure_firstReturnLayer_atTop`, `MeasureTheory.wanderingRate`, `MeasureTheory.wanderingRate_eq_setIntegral_sum_transferOperator`: first return layers, tail-measure identity, conservative decay, and wandering-rate integral.
- `MeasureTheory.IsUniformlySweeping`, `MeasureTheory.DynamicallySeparates`, `MeasureTheory.separatedWanderingRate`, `MeasureTheory.separatedWanderingRate_eq_add_sum`, `MeasureTheory.separatedWanderingRate_eq_add_sum_setIntegral`: uniform sweeping observables and one-sided wandering-rate decomposition.
- `MeasureTheory.TendstoStronglyInDistribution`, `MeasureTheory.TendstoStronglyInDistribution.tendstoInDistribution_of_absolutelyContinuous`, `MeasureTheory.TendstoStronglyInDistribution.continuous_comp`, `MeasureTheory.TendstoStronglyInDistribution.const_mul_of_tendsto`, `MeasureTheory.TendstoStronglyInDistribution.rescale_of_tendsto_div`: strong distributional convergence and asymptotic rescaling.
- `MeasureTheory.wanderingRate_not_uniformBoolMeasure_singleton_true`, `MeasureTheory.isUniformlySweeping_not_uniformBoolMeasure_singleton_true`, `MeasureTheory.dynamicallySeparates_int_add_one_zero`, `MeasureTheory.tendstoStronglyInDistribution_inv_succ_uniformBoolMeasure`: concrete witnesses.

**Sources**: [Aaronson 1997](https://doi.org/10.1090/surv/050), *An Introduction to Infinite Ergodic Theory*; [Munday, Kesseböhmer & Stratmann 2016](https://doi.org/10.1515/9783110439427), *Infinite Ergodic Theory of Numbers*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Maharam 1964](https://doi.org/10.4064/fm-56-1-35-50), *Incompressible transformations*; [Thaler & Zweimüller 2005](https://doi.org/10.1007/s00440-005-0454-3), *Distributional limit theorems in infinite ergodic theory*


### Weighted Birkhoff Sums, Smooth Bump Weights, and the Weighted Ergodic Theorem

`PaperLib.Dynamics.Ergodic.WeightedBirkhoff.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/WeightedBirkhoff/Basic.lean) · 92 public theorems · 9 definitions · 1,203 lines

This module develops weighted Birkhoff sums and averages on $[0, 1]$, smooth bump weight functions with infinite-order boundary vanishing, the canonical exponential bump weight, and the weighted Birkhoff pointwise ergodic theorem:

1. **Weight normalization sums (`PaperLib.Dynamics.weightSum`)**: algebraic identities, nonnegativity, bridge to `intervalIntegral.compositeTrapezoidal` when $w(0) = w(1) = 0$, Riemann sum convergence $(N : \mathbb{R})^{-1} W_N(w) \to \int_0^1 w(x)\,\mathrm{d}x$ for continuous weights on $[0, 1]$, and eventual positivity when $\int_0^1 w > 0$.
2. **Smooth bump weights (`PaperLib.Dynamics.IsSmoothBumpWeight`) and zero-extension (`PaperLib.Dynamics.zeroExtendBump`)**: $C^\infty$ nonnegative unit-integral weights on $[0, 1]$ vanishing to all orders at $0$ and $1$, together with global $C^\infty$ smoothness and endpoint derivative vanishing of `PaperLib.Dynamics.zeroExtendBump`.
3. **Canonical exponential bump (`PaperLib.Dynamics.expBumpRaw`, `PaperLib.Dynamics.expBumpConst`, `PaperLib.Dynamics.expBumpWeight`)**: explicit construction from `expNegInvGlue (x * (1 - x))`, proof of global $C^\infty$ smoothness, symmetry, positivity on $(0, 1)$, `IsSmoothBumpWeight` certification, and strict positivity of `weightSum expBumpWeight N` for all $N \ge 2$.
4. **Weighted Birkhoff sums and averages (`PaperLib.Dynamics.weightedBirkhoffSum`, `PaperLib.Dynamics.weightedBirkhoffAverage`)**: module calculus (guarded constant evaluation, additivity, scalar homogeneity, semiconjugacy pullbacks, fixed-point evaluation) and seminorm bounds.
5. **Weighted Birkhoff Ergodic Theorem**: Abel summation by parts, $C^1$ mean-value bounds, and Cesàro convergence yield deterministic transfer from Birkhoff average convergence to weighted Birkhoff average convergence (`PaperLib.Dynamics.tendsto_weightedBirkhoffAverage_of_tendsto_birkhoffAverage`), and $\mu$-almost-everywhere convergence to $\int_\Omega g\,\mathrm{d}\mu$ for ergodic probability-preserving transformations (`PaperLib.Dynamics.ae_tendsto_weightedBirkhoffAverage_integral`, `PaperLib.Dynamics.ae_tendsto_weightedBirkhoffAverage_of_isSmoothBumpWeight`).
6. **Concrete witnesses**: positive convergence for `bochnerFinTwoObs` under $x \mapsto 1 - x$ on `(Fin 2, uniformFinTwoMeasure)` with `expBumpWeight`, negative non-ergodic witness under `id`, and boundary-vanishing failure `¬ IsSmoothBumpWeight (fun _ ↦ 1)`.

**Main definitions**

- `PaperLib.Dynamics.weightSum`: discrete weight normalization sum $\sum_{n=0}^{N-1} w(n/N)$.
- `PaperLib.Dynamics.IsSmoothBumpWeight`: $C^\infty$ nonnegative unit-integral weights on $[0, 1]$ vanishing to all orders at $0$ and $1$.
- `PaperLib.Dynamics.zeroExtendBump`: extension of a weight function by zero outside $[0, 1]$.
- `PaperLib.Dynamics.expBumpRaw`, `PaperLib.Dynamics.expBumpConst`, `PaperLib.Dynamics.expBumpWeight`: the canonical normalized exponential bump weight.
- `PaperLib.Dynamics.weightedBirkhoffSum`, `PaperLib.Dynamics.weightedBirkhoffAverage`: weighted Birkhoff sums and averages along orbits.

**Main results**

- `PaperLib.Dynamics.inv_mul_weightSum_eq_compositeTrapezoidal`, `PaperLib.Dynamics.tendsto_inv_mul_weightSum_integral`, `PaperLib.Dynamics.eventually_pos_weightSum`
- `PaperLib.Dynamics.contDiff_zeroExtendBump`, `PaperLib.Dynamics.iteratedDeriv_zeroExtendBump_zero`, `PaperLib.Dynamics.iteratedDeriv_zeroExtendBump_one`
- `PaperLib.Dynamics.isSmoothBumpWeight_expBumpWeight`, `PaperLib.Dynamics.pos_weightSum_expBumpWeight`
- `PaperLib.Dynamics.weightedBirkhoffAverage_const`, `PaperLib.Dynamics.weightedBirkhoffAverage_comp_of_semiconj`, `PaperLib.Dynamics.norm_weightedBirkhoffAverage_le_of_nonneg`
- `PaperLib.Dynamics.tendsto_weightedBirkhoffAverage_of_tendsto_birkhoffAverage`, `PaperLib.Dynamics.ae_tendsto_weightedBirkhoffAverage_integral`, `PaperLib.Dynamics.ae_tendsto_weightedBirkhoffAverage_of_isSmoothBumpWeight`
- `PaperLib.Dynamics.tendsto_weightedBirkhoffAverage_swap_bochnerFinTwoObs`, `PaperLib.Dynamics.ae_tendsto_weightedBirkhoffAverage_swap_bochnerFinTwoObs`, `PaperLib.Dynamics.not_ae_tendsto_weightedBirkhoffAverage_id_bochnerFinTwoObs`, `PaperLib.Dynamics.not_isSmoothBumpWeight_const_one`

**Literature-linked results**

- *theorem, exact match* — Transfer of convergence from classical to weighted Birkhoff averages and the almost-everywhere weighted Birkhoff ergodic theorem for smooth bump weights. (3 declarations; Das & Yorke 2018; Walters 1982)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Das & Yorke 2018](https://doi.org/10.1088/1361-6544/aa99a0), *Super convergence of ergodic averages for quasiperiodic orbits*; [Sander & Meiss 2020](https://doi.org/10.1016/j.physd.2020.132569), *Birkhoff averages and rotational invariant circles for area-preserving maps*


### Super-Polynomial Convergence Rates for Periodic and Diophantine Quasi-Periodic Orbits

`PaperLib.Dynamics.Ergodic.WeightedBirkhoff.Rates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/WeightedBirkhoff/Rates.lean) · 31 public theorems · 7 definitions · 1,489 lines

This module establishes super-polynomial convergence $O(N^{-m})$ (for every $m \in \mathbb{N}$) of smooth-bump-weighted Birkhoff averages for periodic orbits and Diophantine quasi-periodic torus translations, together with the contrasting $\Omega(1/N)$ lower bound for unweighted Birkhoff averages on the circle rotation by $\sqrt{2}$:

1. **Iterated discrete backward differences and character cancellation**: the step-$h$ backward difference operator `PaperLib.Dynamics.backwardDiff`, its $O(|h|^m)$ uniform derivative bound `PaperLib.Dynamics.norm_iterate_backwardDiff_le`, discrete summation by parts for zero-extended smooth bump weights, and super-polynomial cancellation `PaperLib.Dynamics.norm_sum_weight_mul_pow_le` of $\sum_{n=0}^{N-1} w(n/N) \zeta^n$ for unit-circle frequencies $\zeta \ne 1$.
2. **Periodic super-polynomial convergence**: `PaperLib.Dynamics.weightedBirkhoffAverage_periodic_superpolynomial` proves that for any periodic point $T^p x = x$ ($p > 0$), smooth bump weight $w$, and arbitrary seminormed real vector space observable $g : X \to E$, $\|A_{w, N}^T g(x) - A_p^T g(x)\| = O(N^{-m})$ for every $m \in \mathbb{N}$.
3. **Diophantine frequencies, rapid Fourier decay, and quasi-periodic convergence**: `PaperLib.Dynamics.IsDiophantineFreq` (with `TauCeti.BadlyApproximable` bridge `PaperLib.Dynamics.isDiophantineFreq_singleton_of_badlyApproximable` and `PaperLib.Dynamics.isDiophantineFreq_sqrt_two`), Jordan-type phase separation `PaperLib.Dynamics.four_mul_abs_sub_round_le_norm_exp_sub_one`, `PaperLib.Dynamics.HasRapidFourierDecay` (closed under finite trigonometric polynomials and implying coefficient summability, as well as holding for every $C^\infty$ $\mathbb{Z}^d$-periodic function via coordinatewise integration by parts in `PaperLib.Dynamics.hasRapidFourierDecay_liftPeriodicToUnitAddTorus`), and super-polynomial convergence `PaperLib.Dynamics.weightedBirkhoffAverage_quasiperiodic_superpolynomial` on `UnitAddTorus d`.
4. **Concrete contrast witnesses**: on `UnitAddCircle` under rotation by $\sqrt{2}$ for the fundamental character $\mathrm{fourier}\,1$, the `expBumpWeight`-weighted averages decay faster than any power of $N^{-1}$ while unweighted averages fail to be $o(N^{-1})$ (`PaperLib.Dynamics.not_tendsto_natCast_mul_norm_birkhoffAverage_sqrt_two_fourier_one`), alongside the `Fin 2` swap periodic super-polynomial rate witness.

**Main definitions**

- `PaperLib.Dynamics.backwardDiff`: discrete backward difference operator.
- `PaperLib.Dynamics.IsDiophantineFreq`: Diophantine frequency vector condition on the torus.
- `PaperLib.Dynamics.HasRapidFourierDecay`: super-polynomial decay of Fourier coefficients on `UnitAddTorus d`.
- `PaperLib.Dynamics.liftPeriodicToUnitAddTorus`: quotient lift of $\mathbb{Z}^d$-periodic functions to `UnitAddTorus d`.

**Main results**

- `PaperLib.Dynamics.norm_iterate_backwardDiff_le`, `PaperLib.Dynamics.sum_range_backwardDiff_smul_eq`, `PaperLib.Dynamics.norm_sum_weight_mul_pow_le`, `PaperLib.Dynamics.norm_sum_weight_mul_pow_div_weightSum_le`
- `PaperLib.Dynamics.weightedBirkhoffAverage_periodic_superpolynomial`
- `PaperLib.Dynamics.isDiophantineFreq_singleton_of_badlyApproximable`, `PaperLib.Dynamics.isDiophantineFreq_sqrt_two`, `PaperLib.Dynamics.four_mul_abs_sub_round_le_norm_exp_sub_one`
- `PaperLib.Dynamics.hasRapidFourierDecay_mFourier`, `PaperLib.Dynamics.hasRapidFourierDecay_finset_sum_mFourier`, `PaperLib.Dynamics.HasRapidFourierDecay.summable_mFourierCoeff`, `PaperLib.Dynamics.hasRapidFourierDecay_liftPeriodicToUnitAddTorus`
- `PaperLib.Dynamics.weightedBirkhoffAverage_quasiperiodic_superpolynomial`
- `PaperLib.Dynamics.tendsto_weightedBirkhoffAverage_sqrt_two_fourier_one_superpolynomial`, `PaperLib.Dynamics.not_tendsto_natCast_mul_norm_birkhoffAverage_sqrt_two_fourier_one`, `PaperLib.Dynamics.weightedBirkhoffAverage_swap_bochnerFinTwoObs_superpolynomial`

**Literature-linked results**

- *theorem, exact match* — Super-polynomial convergence of weighted Birkhoff averages for Diophantine quasi-periodic torus rotations contrasted with the 1/N lower bound for unweighted averages. (3 declarations; Das & Yorke 2018; Sander & Meiss 2020)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Das & Yorke 2018](https://doi.org/10.1088/1361-6544/aa99a0), *Super convergence of ergodic averages for quasiperiodic orbits*; [Sander & Meiss 2020](https://doi.org/10.1016/j.physd.2020.132569), *Birkhoff averages and rotational invariant circles for area-preserving maps*


