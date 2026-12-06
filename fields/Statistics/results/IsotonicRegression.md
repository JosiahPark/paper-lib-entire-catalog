# Isotonic Regression

Area `PaperLib.Statistics.IsotonicRegression` of DeepMind's PaperLib: 9 modules, 572 public theorems, 90 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 133 | Finite-Dimensional Geometry and Hilbert-Cone Projection for Isotonic Regression |
| `BlockImmersion` | 83 | Lattice-Box Block Immersions and Piecewise-Constant Grid Sieves |
| `Bregman` | 28 | Bregman Divergence Optimality for Isotonic Regression |
| `ContinuousL2` | 49 | Continuous $L^2((0, 1))$ Isotonic Projection and Flat-Interval Decomposition |
| `ContinuousMaxMin` | 37 | Continuous $L^2((0, 1))$ Isotonic Regression: Level-Set Averages, Max–Min Formulas, and Ordering |
| `Identification` | 40 | Univariate Isotonic Regression for Identifiable Functionals and Bayes-Risk Elicitation |
| `MinMax` | 67 | Level-Set Optimality, Min--Max Duality, and Interval-Block Reduction |
| `Pava` | 99 | The Pool-Adjacent-Violators Algorithm for Monotone Least Squares |
| `UnitGridPartition` | 36 | Boundary-Safe Multivariate Unit-Cube Grid Partitions |

### Finite-Dimensional Geometry and Hilbert-Cone Projection for Isotonic Regression

`PaperLib.Statistics.IsotonicRegression.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/IsotonicRegression/Basic.lean) · 133 public theorems · 17 definitions · 1,064 lines

Flags: 2 formalization caveats

General finite-dimensional order-cone geometry and weighted $L^2$ Hilbert-space projection foundations for antitonic and isotonic least-squares regression over an arbitrary index map $x : \iota \to X$.

**Main declarations**

- `ProbabilityTheory.antitoneCone`, `ProbabilityTheory.isotoneCone`: closed convex cones of order-reversing and order-preserving functions $\iota \to \mathbb{R}$ induced by $x : \iota \to X$, with order-duality, algebraic and lattice closure, and reflexive-transitive invariance.
- `ProbabilityTheory.IsInducedUpperSet`, `ProbabilityTheory.IsInducedLowerSet`, `ProbabilityTheory.inducedUpperSets`, `ProbabilityTheory.inducedLowerSets`: finite upper and lower subsets of $\iota$ induced by $x$, closed under lattice operations and complementation.
- `ProbabilityTheory.levelFinset`, `ProbabilityTheory.leFinset`, `ProbabilityTheory.ltFinset`, `ProbabilityTheory.geFinset`, `ProbabilityTheory.gtFinset`: level and sublevel/superlevel finite sets of $f : \iota \to \mathbb{R}$, fiberwise sum decomposition, and upper/lower set characterizations of `antitoneCone`.
- `ProbabilityTheory.setWeight`, `ProbabilityTheory.weightedMean`, `ProbabilityTheory.weightedSqLoss`: subset weights, weighted sample means, and weighted squared error loss with disjoint-union and quadratic expansion identities.
- `ProbabilityTheory.antitoneLSE`, `ProbabilityTheory.isotoneLSE`: weighted antitonic and isotonic least-squares estimators constructed via Hilbert-space projection in $L^2(w)$, together with uniqueness, variational inequalities, weighted-sum preservation, affine/scale equivariance, extremal bounds, firm $L^2(w)$ non-expansiveness, duality, and explicit `Fin 2` witnesses.

**Literature-linked results**

- *theorem, exact match* — Weighted antitonic and isotonic least-squares projections over arbitrary preorders, induced upper/lower level-set characterizations, variational inequalities, and L2(w) contraction. (4 declarations; Brunk 1955; Barlow, Bartholomew, Bremner & Brunk 1972)

**Sources**: [Brunk 1955](https://doi.org/10.1214/aoms/1177728420), *Maximum Likelihood Estimates of Monotone Parameters*; [Barlow, Bartholomew, Bremner & Brunk 1972](https://openalex.org/W3023659858), *Statistical inference under order restrictions : the theory and application of isotonic regression*; Robertson, Wright & Dykstra 1988, *Order Restricted Statistical Inference*


### Lattice-Box Block Immersions and Piecewise-Constant Grid Sieves

`PaperLib.Statistics.IsotonicRegression.BlockImmersion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/IsotonicRegression/BlockImmersion.lean) · 83 public theorems · 10 definitions · 1,361 lines

Flags: 2 formalization caveats

General coordinatewise lattice-box block $\max$--$\min$, $\min$--$\max$, and midpoint immersions on arbitrary finite products of locally finite linear orders, piecewise-constant grid sieve functions over `ProbabilityTheory.unitGridCell` / `ProbabilityTheory.gridLatticeBox`, and one-dimensional equivalence with `ProbabilityTheory.isotoneLSE`.

**Main declarations**

- `ProbabilityTheory.piLatticeBox`, `ProbabilityTheory.latticeBoxWeight`, `ProbabilityTheory.boxAvg`, `ProbabilityTheory.blockMaxMinOn`, `ProbabilityTheory.blockMinMaxOn`, `ProbabilityTheory.blockMidOn`: finite coordinatewise order intervals, box weights, box averages, and weight-filtered block $\max$--$\min$, $\min$--$\max$, and midpoint immersions with unconditional monotonicity under nonnegative weights and nonzero total box weight, ordering `blockMaxMinOn ≤ blockMinMaxOn` under strictly positive weights, a $2 \times 2$ zero-weight reversal witness, idempotence on monotone arrays, shift/scale equivariance, and response monotonicity.
- `ProbabilityTheory.gridStepFn`, `ProbabilityTheory.gridBlockMaxMinFn`, `ProbabilityTheory.gridBlockMinMaxFn`, `ProbabilityTheory.gridBlockMidFn`, `ProbabilityTheory.blockMaxMinOn_unique_eq_sup'_inf'`, `ProbabilityTheory.blockMinMaxOn_unique_eq_inf'_sup'`, `ProbabilityTheory.blockMaxMinOn_unique_fin_eq_isotoneLSE`, `ProbabilityTheory.blockMinMaxOn_unique_fin_eq_isotoneLSE`, `ProbabilityTheory.blockMidOn_unique_fin_eq_isotoneLSE`, `ProbabilityTheory.gridBlockMaxMinFn_unique_eq_isotoneLSE`: piecewise-constant monotone grid sieve immersions and exact 1D equivalence with `ProbabilityTheory.isotoneLSE`.

**Literature-linked results**

- *theorem, close match* — Coordinatewise lattice-box max-min, min-max, and midpoint block immersions, piecewise-constant unit-grid extensions, monotonicity, sandwich ordering, and univariate exact agreement with isotoneLSE. (5 declarations; Robertson, Wright & Dykstra 1988; Han, Wang, Chatterjee & Samworth 2019)

**Sources**: Robertson, Wright & Dykstra 1988, *Order Restricted Statistical Inference*; [Han, Wang, Chatterjee & Samworth 2019](https://doi.org/10.1214/18-aos1753), *Isotonic regression in general dimensions*


### Bregman Divergence Optimality for Isotonic Regression

`PaperLib.Statistics.IsotonicRegression.Bregman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/IsotonicRegression/Bregman.lean) · 28 public theorems · 2 definitions · 600 lines

This module proves the generalized isotonic regression theorem of Barlow--Bartholomew--Brenner--Brunk (1972, *Statistical Inference under Order Restrictions*, Theorem 1.10): the weighted isotonic least-squares estimator `ProbabilityTheory.isotoneLSE` simultaneously minimizes every weighted pointwise Bregman divergence generated by a convex differentiable function $\phi : I \to \mathbb{R}$ over the isotonic cone, and is the unique minimizer whenever $\phi$ is strictly convex.

**Main declarations**

- `ProbabilityTheory.isotoneLSE_fin_eq_inf'_sup'`, `ProbabilityTheory.isotoneLSE_fin_eq_sup'_inf'`, `ProbabilityTheory.isotoneLSE_fin_two_of_ge`, `ProbabilityTheory.isotoneLSE_fin_two_of_le`: $\min$--$\max$ and $\max$--$\min$ interval formulas and explicit two-point pooling/separation formulas for `isotoneLSE`.
- `ProbabilityTheory.sum_mul_comp_isotoneLSE_mul_sub_eq_zero`, `ProbabilityTheory.isotoneLSE_variational_mul_le_zero`, `ProbabilityTheory.isotoneLSE_mem_of_forall_mem`: level-set orthogonality, polar-cone variational inequality, and convex-range preservation for `isotoneLSE`.
- `ProbabilityTheory.bregmanPointwiseLoss`, `ProbabilityTheory.bregmanPointwiseLoss_def`, `ProbabilityTheory.bregmanPointwiseLoss_self`, `ProbabilityTheory.bregmanPointwiseLoss_three_point`, `ProbabilityTheory.bregmanPointwiseLoss_nonneg`, `ProbabilityTheory.bregmanPointwiseLoss_pos_of_ne`, `ProbabilityTheory.bregmanPointwiseLoss_eq_scalarBregmanDivReal`, `ProbabilityTheory.bregmanPointwiseLoss_sq_eq`: pointwise Bregman divergence, three-point identity, nonnegativity/positivity, and bridge to `InformationTheory.scalarBregmanDivReal`.
- `ProbabilityTheory.bregmanPointwiseLoss_isotoneLSE_le`, `ProbabilityTheory.eq_isotoneLSE_of_bregmanPointwiseLoss_le`, `ProbabilityTheory.bregmanPointwiseLoss_isotoneLSE_lt_of_ne`: Barlow--Bartholomew--Brenner--Brunk (1972, Theorem 1.10) Bregman optimality, uniqueness, and strict optimality.
- `ProbabilityTheory.qlikeLoss`, `ProbabilityTheory.qlikeLoss_def`, `ProbabilityTheory.qlikeLoss_self`, `ProbabilityTheory.qlikeLoss_nonneg`, `ProbabilityTheory.qlikeLoss_pos_of_ne`, `ProbabilityTheory.bregmanPointwiseLoss_neg_log_eq_qlikeLoss`, `ProbabilityTheory.qlikeLoss_isotoneLSE_le`, `ProbabilityTheory.eq_isotoneLSE_of_qlikeLoss_le`, `ProbabilityTheory.qlikeLoss_isotoneLSE_lt_of_ne`: QLIKE / Gamma-deviance specialization generated by $u \mapsto -\log u$ on $(0, \infty)$.
- `ProbabilityTheory.qlikeLoss_isotoneLSE_fin_two_benchmark`, `ProbabilityTheory.exists_not_bregmanPointwiseLoss_isotoneLSE_le_nonconvex`, `ProbabilityTheory.exists_ne_isotoneLSE_bregmanPointwiseLoss_le_non_strict`: concrete `Fin 2` benchmark and sharpness counterexamples for non-convex and non-strict generators.

**Literature-linked results**

- *theorem, exact match* — Barlow–Bartholomew–Bremner–Brunk generalized Bregman optimality theorem: the weighted L2 isotonic least-squares estimator simultaneously minimizes every convex Bregman loss (including QLIKE/Gamma deviance), uniquely so when strictly convex. (5 declarations; Barlow, Bartholomew, Bremner & Brunk 1972; Brunk 1965)

**Sources**: [Barlow, Bartholomew, Bremner & Brunk 1972](https://openalex.org/W3023659858), *Statistical inference under order restrictions : the theory and application of isotonic regression*; [Brunk 1965](https://doi.org/10.1214/aoms/1177699895), *Conditional Expectation Given A $\sigma$-Lattice and Applications*


### Continuous $L^2((0, 1))$ Isotonic Projection and Flat-Interval Decomposition

`PaperLib.Statistics.IsotonicRegression.ContinuousL2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/IsotonicRegression/ContinuousL2.lean) · 49 public theorems · 7 definitions · 856 lines

Flags: 2 formalization caveats

Isotonic projection on $L^2((0, 1))$ (`volume.restrict (Set.Ioo (0 : ℝ) 1)`): left-continuous representatives, $L^2$-closedness of `isotoneConeIoo`, Hilbert projection `isotoneProjIoo`, pointwise `isotoneProjIooFun`, Borel orthogonality, and countable flat-interval decomposition.

**Main declarations**

- `ProbabilityTheory.isotoneConeIoo`, `ProbabilityTheory.isoLeftContRep`, `ProbabilityTheory.isClosed_isotoneConeIoo`: monotone cone and left-continuous representative.
- `ProbabilityTheory.isotoneProjIoo`, `ProbabilityTheory.isotoneProjIooFun`: $L^2$ projection and pointwise left-continuous realization on `(0, 1)`.
- `ProbabilityTheory.integral_sub_isotoneProjIooFun_mul_comp_eq_zero`, `ProbabilityTheory.integral_sub_isotoneProjIooFun_mul_comp_eq_zero_of_memLp`, `ProbabilityTheory.integral_sub_isotoneProjIooFun_mul_sub_ge_zero`, `ProbabilityTheory.integral_sub_isotoneProjIooFun_mul_le_zero`: orthogonality and polar cone.
- `ProbabilityTheory.isotoneFlatLevels`, `ProbabilityTheory.isotoneFlatSet`, `ProbabilityTheory.isotoneProjIooFun_countable_flat_intervals`: flat-interval decomposition.

**Literature-linked results**

- *theorem, exact match* — Hilbert-space isotonic projection on L²((0, 1)), canonical left-continuous representative, countable flat-interval decomposition with exact interval-mean values, and composition orthogonality. (4 declarations; Brunk 1965; Barlow, Bartholomew, Bremner & Brunk 1972)

**Sources**: [Brunk 1965](https://doi.org/10.1214/aoms/1177699895), *Conditional Expectation Given A $\sigma$-Lattice and Applications*; [Barlow, Bartholomew, Bremner & Brunk 1972](https://openalex.org/W3023659858), *Statistical inference under order restrictions : the theory and application of isotonic regression*; [Groeneboom & Jongbloed 2014](https://doi.org/10.1017/cbo9781139020893), *Nonparametric Estimation under Shape Constraints*


### Continuous $L^2((0, 1))$ Isotonic Regression: Level-Set Averages, Max–Min Formulas, and Ordering

`PaperLib.Statistics.IsotonicRegression.ContinuousMaxMin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/IsotonicRegression/ContinuousMaxMin.lean) · 37 public theorems · 6 definitions · 888 lines

Level-set average inequalities, continuous `sSup`–`sInf` (max–min) representations, weak and strict ordering properties, and sharpness counterexamples for the canonical left-continuous $L^2((0, 1))$ isotonic projection `ProbabilityTheory.isotoneProjIooFun` (R. E. Barlow, D. J. Bartholomew, J. M. Bremner, and H. D. Brunk, *Statistical Inference under Order Restrictions*, Wiley, 1972; H. D. Brunk, *Ann. Math. Statist.* 36, 1965, 611–619).

**Main declarations**

- `ProbabilityTheory.intervalAvgIoo`, `ProbabilityTheory.IsLowerSetIoo`, `ProbabilityTheory.IsUpperSetIoo`: Lebesgue averages and lower/upper subsets of `(0, 1)`.
- `ProbabilityTheory.setIntegral_sub_isotoneProjIooFun_le_zero_of_isUpperSetIoo`, `ProbabilityTheory.setIntegral_sub_isotoneProjIooFun_ge_zero_of_isLowerSetIoo`: polar-cone integral sign inequalities on upper and lower sets.
- `ProbabilityTheory.le_intervalAvgIoo_inter_ge`, `ProbabilityTheory.lt_intervalAvgIoo_inter_gt`, `ProbabilityTheory.intervalAvgIoo_inter_le_le`, `ProbabilityTheory.intervalAvgIoo_inter_lt_lt`, `ProbabilityTheory.exists_singleton_inter_gt_not_intervalAvg_le`, `ProbabilityTheory.exists_singleton_inter_ge_not_le_intervalAvg`, `ProbabilityTheory.exists_singleton_inter_lt_not_intervalAvg_lt`: level-set average inequalities and measure-zero singleton sharpness.
- `ProbabilityTheory.upperLeftNhdsIoo`, `ProbabilityTheory.lowerMemIoo`, `ProbabilityTheory.isotoneProjIooFun_eq_sSup_sInf_mem`, `ProbabilityTheory.isotoneProjIooFun_coe_eq_sSup_sInf_pos_ereal`, `ProbabilityTheory.isotoneProjIooFun_eq_sSup_sInf_pos_of_bddBelow`: continuous max–min (`sSup`–`sInf`) representations in `ℝ` and `EReal`.
- `ProbabilityTheory.isotoneProjIooFun_mono_ae`, `ProbabilityTheory.isotoneProjIooFun_mono`, `ProbabilityTheory.isotoneProjIooFun_lt_of_add_pos_le_ae`, `ProbabilityTheory.isotoneProjIooFun_lt_of_lt_of_continuousAt`, `ProbabilityTheory.isotoneProjIooFun_lt_of_lt_of_continuousOn`, `ProbabilityTheory.exists_memLp_lt_forall_isotoneProjIooFun_eq`: ordering theorems and discontinuous sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Polar-cone integral inequalities on upper and lower sets of (0, 1), level-set Lebesgue average bounds, and continuous sup-inf (max-min) representation and comparison principles for L²((0, 1)) isotonic projection. (4 declarations; Brunk 1965; Barlow, Bartholomew, Bremner & Brunk 1972)

**Sources**: [Brunk 1965](https://doi.org/10.1214/aoms/1177699895), *Conditional Expectation Given A $\sigma$-Lattice and Applications*; [Barlow, Bartholomew, Bremner & Brunk 1972](https://openalex.org/W3023659858), *Statistical inference under order restrictions : the theory and application of isotonic regression*


### Univariate Isotonic Regression for Identifiable Functionals and Bayes-Risk Elicitation

`PaperLib.Statistics.IsotonicRegression.Identification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/IsotonicRegression/Identification.lean) · 40 public theorems · 9 definitions · 1,416 lines

General order-restricted regression theory for univariate functionals induced by a directional identification function $V : \mathbb{R} \times \mathbb{R} \to \mathbb{R}$, together with order-sensitivity of elementary score mixtures and generalized Bregman elicitation of a functional paired with its Bayes risk.

**Main declarations**

- `ProbabilityTheory.IsIdentificationFun`: predicate asserting that $x \mapsto V(x, y)$ is monotone nondecreasing and left-continuous for every $y \in \mathbb{R}$, instantiated on linear (mean) and step (quantile) identification functions.
- `ProbabilityTheory.idFunctionalLower`, `ProbabilityTheory.idFunctionalUpper`: lower and upper endpoints $T^{-}(P_S^w)$ and $T^{+}(P_S^w)$ of the induced interval functional on a weighted finite sample.
- `ProbabilityTheory.elemIdScore`, `ProbabilityTheory.mixtureIdLoss`, `ProbabilityTheory.isOrderSensitiveId`, `ProbabilityTheory.isOrderSensitiveId_mixtureIdLoss`: elementary scoring functions $S_{\eta, 1}(x_1, y)$, locally finite mixture losses $\int S_{\eta, 1}(x_1, y)\, dH_1(\eta)$, and order sensitivity under open-interval positivity.
- `ProbabilityTheory.isotoneIdLower`, `ProbabilityTheory.isotoneIdUpper`: lower and upper isotonic estimators defined via $\max$--$\min$ over induced upper and lower sets, with $\min$--$\max$ duality, superlevel-set characterization, optimality, and solution sandwich bounds.
- `ProbabilityTheory.bregmanBayesScore`, `ProbabilityTheory.bregmanBayesScore_consistent`, `ProbabilityTheory.bregmanBayesScore_strictlyConsistent`: generalized Bregman scoring function for a functional paired with its Bayes risk and its consistency / strict consistency theorems.

**Literature-linked results**

- *theorem, exact match* — Univariate isotonic regression for identifiable functionals via Osband–Gneiting elementary score mixtures, exact min-max characterization of lower and upper isotonic solutions, and strict consistency of Bregman Bayes-risk scoring functions. (5 declarations; Jordan, Mühlemann & Ziegel 2021; Gneiting 2011)

**Sources**: [Jordan, Mühlemann & Ziegel 2021](https://doi.org/10.1007/s10463-021-00808-0), *Characterizing the optimal solutions to the isotonic regression problem for identifiable functionals*; [Gneiting 2011](https://doi.org/10.1198/jasa.2011.r10138), *Making and Evaluating Point Forecasts*; Robertson, Wright & Dykstra 1988, *Order Restricted Statistical Inference*


### Level-Set Optimality, Min--Max Duality, and Interval-Block Reduction

`PaperLib.Statistics.IsotonicRegression.MinMax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/IsotonicRegression/MinMax.lean) · 67 public theorems · 9 definitions · 1,177 lines

Characterization II (level-set average optimality), Characterization I (Robertson--Wright--Dykstra $\min$--$\max$ and $\max$--$\min$ representations, monotonicity, and $L^{\infty}$ contractivity), and ordered interval-block reduction with adjacent-violator pooling invariance.

**Main declarations**

- `ProbabilityTheory.eq_antitoneLSE_iff_levelFinset`, `ProbabilityTheory.weightedMean_inter_levelFinset_antitoneLSE_ge`, `ProbabilityTheory.weightedMean_inter_levelFinset_antitoneLSE_le`, `ProbabilityTheory.weightedMean_levelFinset_antitoneLSE`, `ProbabilityTheory.weightedMean_levelFinset_antitoneLSE_apply`, `ProbabilityTheory.sum_mul_comp_antitoneLSE_mul_sub_eq_zero`, `ProbabilityTheory.weightedMean_inter_leFinset_antitoneLSE_le`, `ProbabilityTheory.le_weightedMean_inter_geFinset_antitoneLSE`: Characterization II and level, sublevel, and superlevel weighted-mean bounds.
- `ProbabilityTheory.upperSetsContaining`, `ProbabilityTheory.lowerSetsContaining`, `ProbabilityTheory.antitoneLSE_eq_inf'_sup'`, `ProbabilityTheory.antitoneLSE_eq_sup'_inf'`, `ProbabilityTheory.isotoneLSE_eq_sup'_inf'`, `ProbabilityTheory.isotoneLSE_eq_inf'_sup'`, `ProbabilityTheory.antitoneLSE_mono`, `ProbabilityTheory.isotoneLSE_mono`, `ProbabilityTheory.abs_antitoneLSE_sub_le`, `ProbabilityTheory.antitoneLSE_fin_eq_inf'_sup'`, `ProbabilityTheory.antitoneLSE_fin_eq_sup'_inf'`: $\min$--$\max$ and $\max$--$\min$ duality, monotonicity, $L^{\infty}$ non-expansiveness, and `Finset.Icc` specializations.
- `ProbabilityTheory.IntervalBlockPartition`, `ProbabilityTheory.weightedSqLoss_expand`, `ProbabilityTheory.antitoneLSE_eq_expand_antitoneLSE`, `ProbabilityTheory.exists_canonical_intervalBlockPartition`, `ProbabilityTheory.blockPairPerturb`, `ProbabilityTheory.blockPairPerturb_mem_antitoneCone`, `ProbabilityTheory.exists_pos_blockPairPerturb_mem_antitoneCone`, `ProbabilityTheory.hasDerivAt_weightedSqLoss_blockPairPerturb`, `ProbabilityTheory.antitoneLSE_const_on_union_of_weightedMean_le`, `ProbabilityTheory.antitoneLSE_eq_of_le_succ`: interval-block reduction, canonical level-set blocks, directional perturbation, and adjacent-violator pooling invariance.

**Literature-linked results**

- *theorem, exact match* — Exact Ayer–Brunk min-max and max-min formulas over induced upper and lower sets and contiguous Fin m intervals, canonical constant-level block partitions, and adjacent-violation pooling. (8 declarations; Ayer, Brunk, Ewing et al. 1955; Brunk 1955; Barlow, Bartholomew, Bremner & Brunk 1972)

**Sources**: [Ayer, Brunk, Ewing et al. 1955](https://doi.org/10.1214/aoms/1177728423), *An Empirical Distribution Function for Sampling with Incomplete Information*; [Brunk 1955](https://doi.org/10.1214/aoms/1177728420), *Maximum Likelihood Estimates of Monotone Parameters*; [Barlow, Bartholomew, Bremner & Brunk 1972](https://openalex.org/W3023659858), *Statistical inference under order restrictions : the theory and application of isotonic regression*; Robertson, Wright & Dykstra 1988, *Order Restricted Statistical Inference*


### The Pool-Adjacent-Violators Algorithm for Monotone Least Squares

`PaperLib.Statistics.IsotonicRegression.Pava` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/IsotonicRegression/Pava.lean) · 99 public theorems · 24 definitions · 1,243 lines

Contiguous weighted block stacks, adjacent-violator pooling, the interior-split mean invariant, summation-by-parts variational optimality, canonical level-set stack uniqueness, pre-pooled equivalence, and isotonic sign duality for the Pool-Adjacent-Violators Algorithm (PAVA) on `Fin m`.

**Main declarations**

- `ProbabilityTheory.finInterval`, `ProbabilityTheory.PavaBlock`, `ProbabilityTheory.PavaBlock.finset`, `ProbabilityTheory.PavaBlock.merge`, `ProbabilityTheory.PavaBlock.negMean`: intervals, blocks.
- `ProbabilityTheory.pavaPoolRev`, `ProbabilityTheory.pavaPoolTail`, `ProbabilityTheory.pavaPushBlock`, `ProbabilityTheory.pavaRunBlocks`, `ProbabilityTheory.singletonPavaBlocks`, `ProbabilityTheory.singletonPavaBlocksPrefix`, `ProbabilityTheory.standardPavaStack`, `ProbabilityTheory.pavaEvalStack`, `ProbabilityTheory.standardPava`: PAVA stack operations and evaluation.
- `ProbabilityTheory.IsPavaBlockChain`, `ProbabilityTheory.IsExactSplitBlock`, `ProbabilityTheory.IsPavaStack`: partition chains and stack invariants.
- `ProbabilityTheory.pavaEvalStack_eq_antitoneLSE_of_isPavaStack`, `ProbabilityTheory.pavaEvalStack_castLE_eq_antitoneLSE_of_isPavaStack`, `ProbabilityTheory.standardPava_eq_antitoneLSE`, `ProbabilityTheory.finset_eq_levelFinset_of_mem_standardPavaStack`, `ProbabilityTheory.eq_standardPavaStack_of_eval_eq`, `ProbabilityTheory.pavaRunBlocks_eq_standardPavaStack_of_const`: optimality and uniqueness.
- `ProbabilityTheory.isotoneStandardPavaStack`, `ProbabilityTheory.isotoneStandardPava`, `ProbabilityTheory.isotoneStandardPava_eq_isotoneLSE`, `ProbabilityTheory.standardPavaStack_fin_three_benchmark`: isotonic duality and benchmark.

**Literature-linked results**

- *theorem, exact match* — Pool-Adjacent-Violators Algorithm (PAVA) via stack-based contiguous block merging, split-block KKT invariants, and exact finite-sample equivalence with antitonic and isotonic weighted least squares. (3 declarations; Ayer, Brunk, Ewing et al. 1955; Best & Chakravarti 1990)

**Sources**: [Ayer, Brunk, Ewing et al. 1955](https://doi.org/10.1214/aoms/1177728423), *An Empirical Distribution Function for Sampling with Incomplete Information*; [Best & Chakravarti 1990](https://doi.org/10.1007/bf01580873), *Active set algorithms for isotonic regression; A unifying framework*; [Barlow, Bartholomew, Bremner & Brunk 1972](https://openalex.org/W3023659858), *Statistical inference under order restrictions : the theory and application of isotonic regression*; [Groeneboom & Jongbloed 2014](https://doi.org/10.1017/cbo9781139020893), *Nonparametric Estimation under Shape Constraints*


### Boundary-Safe Multivariate Unit-Cube Grid Partitions

`PaperLib.Statistics.IsotonicRegression.UnitGridPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/IsotonicRegression/UnitGridPartition.lean) · 36 public theorems · 6 definitions · 411 lines

Boundary-safe partitions of the unit hypercube $[0, 1]^\iota$ into closed-left initial coordinate cells $[0, 1/m]$ and half-open interior cells $((j-1)/m, j/m]$ for $1 < j \le m$, avoiding boundary loss at $x_k = 0$.

**Main declarations**

- `ProbabilityTheory.unitCoordCell`, `ProbabilityTheory.unitCoordCell_def`, `ProbabilityTheory.mem_unitCoordCell_iff`, `ProbabilityTheory.measurableSet_unitCoordCell`, `ProbabilityTheory.unitCoordCell_subset_Icc_zero_one`: 1D boundary-safe grid cell on $[0, 1]$.
- `ProbabilityTheory.unitCoordIndex`, `ProbabilityTheory.unitCoordIndex_def`, `ProbabilityTheory.unitCoordIndex_apply`, `ProbabilityTheory.unitCoordIndex_mono`, `ProbabilityTheory.one_le_unitCoordIndex`, `ProbabilityTheory.unitCoordIndex_le`, `ProbabilityTheory.mem_unitCoordCell_iff_unitCoordIndex_eq_of_one_le`, `ProbabilityTheory.mem_unitCoordCell_iff_unitCoordIndex_eq`, `ProbabilityTheory.unitCoordCell_inter_Ioi`, `ProbabilityTheory.unitCoordCell_ae_eq_Ioc`: monotone bin index `max 1 ⌈x * m⌉`, exact partition equivalence on $[0, 1]$, and Lebesgue a.e. agreement with `((j - 1)/m, j/m]`.
- `ProbabilityTheory.unitCubePi`, `ProbabilityTheory.unitCubePi_def`, `ProbabilityTheory.mem_unitCubePi_iff`, `ProbabilityTheory.measurableSet_unitCubePi`, `ProbabilityTheory.unitGridCell`, `ProbabilityTheory.unitGridCell_def`, `ProbabilityTheory.mem_unitGridCell_iff`, `ProbabilityTheory.measurableSet_unitGridCell`, `ProbabilityTheory.unitGridIndex`, `ProbabilityTheory.unitGridIndex_def`, `ProbabilityTheory.unitGridIndex_apply`, `ProbabilityTheory.unitGridIndex_mono`, `ProbabilityTheory.mem_unitGridCell_iff_unitGridIndex_eq_of_one_le`, `ProbabilityTheory.unitGridCell_inter_pi_Ioc`: multivariate unit hypercube, grid cells, monotone grid index map, and open-left agreement on $(0, 1]^\iota$.
- `ProbabilityTheory.gridLatticeBox`, `ProbabilityTheory.gridLatticeBox_def`, `ProbabilityTheory.mem_gridLatticeBox_iff`, `ProbabilityTheory.unitGridIndex_mem_gridLatticeBox`, `ProbabilityTheory.unitGridCell_subset_unitCubePi`, `ProbabilityTheory.mem_unitGridCell_iff_unitGridIndex_eq`, `ProbabilityTheory.disjoint_unitGridCell`, `ProbabilityTheory.iUnion_unitGridCell_eq_unitCubePi`, `ProbabilityTheory.unitGridCell_ae_eq_pi_Ioc`: finite index lattice box, pairwise disjointness, exact cover of $[0, 1]^\iota$, and product-Lebesgue a.e. equality with open-left cells.

**Literature-linked results**

- *theorem, close match* — Boundary-safe dyadic/regular coordinate grid partitions of the multivariate unit hypercube [0, 1]^d and monotone integer lattice-box indexing for multivariate isotonic sieves. (3 declarations; Han, Wang, Chatterjee & Samworth 2019)

**Sources**: [Han, Wang, Chatterjee & Samworth 2019](https://doi.org/10.1214/18-aos1753), *Isotonic regression in general dimensions*; [Groeneboom & Jongbloed 2014](https://doi.org/10.1017/cbo9781139020893), *Nonparametric Estimation under Shape Constraints*


