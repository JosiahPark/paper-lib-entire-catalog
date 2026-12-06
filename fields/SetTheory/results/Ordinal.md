# Ordinal

Area `PaperLib.SetTheory.Ordinal` of DeepMind's PaperLib: 32 modules, 1,671 public theorems, 241 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CantorNormalForm` | 33 | Base-$\omega$ Cantor Normal Forms as Finitely Supported Coefficient Functions |
| `CocountableMeasure` | 41 | Dieudonné's Cocountable Measure and Continuous Functions on $[0, \omega_1]$ |
| `Compactification` | 57 | Ordinal Spaces, the Deleted Tychonoff Plank, and Limits at Infinity in $C_0(K)$ |
| `ConstructiveOrdinal/Arithmetic` | 114 | Suprema and Arithmetic of Constructive Ordinals |
| `ConstructiveOrdinal/Basic` | 172 | Constructive Extensional Well-Founded Ordinals |
| `Dilator` | 41 | Girard–Freund Praedilators, Dilators, Trace Codes, and $1$-Fixed Points |
| `ExponentialTower` | 81 | Exponential Towers, the First Epsilon Number $\varepsilon_0$, and Gentzen's Jump Operator |
| `FormalCantor` | 62 | Lexicographic Sums, Transfinite Progressiveness, and Formal Cantor Normal Forms |
| `Hessenberg` | 75 | Hessenberg Natural Sum and Natural Product on Ordinals |
| `Hyperexponential` | 74 | Ordinal End-Logarithm and Transfinite Hyperexponentials |
| `HyperlogPrime` | 40 | Stabilized Iteration, Indecomposable Hyperlogarithms, and the Hyperlogarithm Hierarchy |
| `Hyperlogarithm` | 52 | Initial Functions, Hyperlogarithm Families, and Limit Stabilization |
| `KetonenSeparation` | 14 | Ketonen–Solovay Cantor Normal Form Separation and Normal Compatibility |
| `KetonenSolovay` | 35 | Ketonen–Solovay Fundamental Sequences and Short Cantor Normal Forms |
| `KetonenSolovayLargeness` | 45 | Ketonen–Solovay Finite-Set Largeness and Fast-Growing Hierarchy Bounds |
| `KetonenSolovayStep` | 29 | Recursive Cantor Normal Form Pseudo-Norm and Ketonen–Solovay Stepping Relation |
| `KleeneBrouwer/Basic` | 80 | Sequence Trees and the Kleene–Brouwer Linear Order |
| `KleeneBrouwer/WellFounded` | 22 | The Kleene–Brouwer Theorem and Unsecured Sequence Trees |
| `LimitRemoval` | 36 | Removing Limit Positions from Well-Ordered Sets and Enumerator Shift Bounds |
| `MultivariateVeblen` | 44 | Finite-Arity Multivariate Veblen Hierarchy |
| `NormalSegment` | 48 | Normal Functions on Initial Ordinal Segments |
| `NormalSegmentCollapse` | 15 | Normal Ordinal Segment Collapses and Fixed-Point Limit Closure |
| `PartitionCalculus` | 37 | Ordinal Partition Calculus, Strong Order Types, and Indecomposable Decompositions |
| `PosetRank` | 59 | Ordinal Ranks of Well-Founded Preorders and Ordinal Initial Segments |
| `RearrangementSums` | 18 | $\omega$-Indexed Ordinal Series, Subset-Supremum Closure, and Sierpiński's Theorem |
| `RelativizedVeblen` | 38 | Relativized Veblen Hierarchies and Strongly Critical Ordinals |
| `SchreierFamily` | 70 | Schreier Families, End-Extension Ranks, and Cantor-Space Compactness |
| `Sequence` | 96 | Transfinite Ordinal-Indexed Sequences |
| `SeriesSum` | 41 | Transfinite Ordinal Sums over Well-Ordered Index Types |
| `SmallVeblen` | 31 | Tuple Comparison for Multivariate Veblen Functions and the Small Veblen Ordinal |
| `SubgroupLatticeRank` | 46 | Ordinal Rank of Dual Subgroup and Submodule Lattices |
| `ValentiniHierarchy` | 25 | Valentini's Cumulative Ordinal Powerset Hierarchy and Raja's Chain-Free Set |

### Base-$\omega$ Cantor Normal Forms as Finitely Supported Coefficient Functions

`PaperLib.SetTheory.Ordinal.CantorNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/CantorNormalForm.lean) · 33 public theorems · 3 definitions · 346 lines

This module formalizes the base-$\omega$ Cantor normal form representation of ordinals as finitely supported natural-valued coefficient functions `Ordinal →₀ ℕ` (`Ordinal.cnfCoeff`, `Ordinal.cnfEval`, `Ordinal.cnfEquiv`), together with monomial and separated-support evaluation identities, principal $\omega$-power support bounds, and the reverse lexicographic order characterization of the ordinal well-ordering (`Ordinal.cnfEval_lt_cnfEval_iff`, `Ordinal.lt_iff_exists_cnfCoeff_lt`).

**Main declarations**

- `Ordinal.cnfCoeff`: base-$\omega$ Cantor normal form coefficient function `Ordinal →₀ ℕ`.
- `Ordinal.cnfEval`: evaluation of a finitely supported function `Ordinal →₀ ℕ` as a base-$\omega$ ordinal expansion.
- `Ordinal.cnfEquiv`: canonical bijection `Ordinal ≃ (Ordinal →₀ ℕ)` via base-$\omega$ Cantor normal form.
- `Ordinal.cnfEval_lt_cnfEval_iff`, `Ordinal.lt_iff_exists_cnfCoeff_lt`: reverse lexicographic characterization of `<` on ordinals via the highest differing base-$\omega$ exponent.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Cantor 1897](https://doi.org/10.1007/bf01444205), *Beiträge zur Begründung der transfiniten Mengenlehre*


### Dieudonné's Cocountable Measure and Continuous Functions on $[0, \omega_1]$

`PaperLib.SetTheory.Ordinal.CocountableMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/CocountableMeasure.lean) · 41 public theorems · 5 definitions · 461 lines

Flags: 1 formalization caveat

This module formalizes Dieudonné's diffuse $\{0, 1\}$-valued cocountable probability measure on an uncountable type equipped with `MeasurableSpace.countableCocountable`, together with its specialization to the compact Hausdorff ordinal interval $[0, \omega_1] = \mathrm{Iic}\,(\omega_1)$ up to the first uncountable ordinal $\omega_1$:

- On any uncountable type $\alpha$, `MeasureTheory.cocountableMeasure` is a $\{0, 1\}$-valued singleton-null probability measure (`IsProbabilityMeasure`, `IsZeroOneMeasure`, `NullSingletonClass`, distinct from every `Measure.dirac x`) whose almost-everywhere filter consists precisely of cocountable subsets.
- Building on `Cardinal.countable_Iio_of_lt_omega_one` and `PaperLib.SetTheory.Ordinal.Compactification`, proper closed initial segments below $\omega_1$ are countable, countable families strictly below $\omega_1$ admit the explicit strict upper bound `Ordinal.seqStrictUpperBound`, and continuous maps $f : [0, \omega_1] \to \mathbb{k}$ stabilize at $f(\omega_1)$ above `Ordinal.eventualConstIndex` and agree with $f(\omega_1)$ almost everywhere.
- Continuous clopen tail indicators `Ordinal.omegaOneTailIndicator` ($X_\alpha$) of norm $1$ and discrete $\ell^1([0, \omega_1])$ dual functionals `Ordinal.omegaOneL1Dual` ($\Lambda_\xi$) on $C([0, \omega_1], \mathbb{R})$.

**Main declarations**

- `MeasureTheory.cocountableMeasure`, `MeasureTheory.cocountableMeasure_def`, `MeasureTheory.ae_cocountableMeasure_iff`, `MeasureTheory.cocountableMeasure_ne_dirac`: Dieudonné's cocountable probability measure, outer-measure formula, almost-everywhere characterization, and non-Dirac separation.
- `Ordinal.countable_Iic_of_lt_omega_one`, `Ordinal.countable_Iic_of_lt_top`, `Ordinal.seqStrictUpperBound`, `Ordinal.exists_lt_top_forall_gt`, `Ordinal.eventualConstIndex`: countability of proper closed initial segments, explicit strict upper bounds below $\omega_1$, and eventual-constancy thresholds on $[0, \omega_1]$.
- `Ordinal.omegaOneTailIndicator`, `Ordinal.omegaOneL1Dual`, `Ordinal.ae_cocountableMeasure_eq_top_of_continuousMap`: continuous tail indicators, discrete $\ell^1([0, \omega_1])$ dual functionals, and cocountable almost-everywhere constancy.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Rudin 1987, *Real and Complex Analysis*


### Ordinal Spaces, the Deleted Tychonoff Plank, and Limits at Infinity in $C_0(K)$

`PaperLib.SetTheory.Ordinal.Compactification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/Compactification.lean) · 57 public theorems · 10 definitions · 895 lines

This module formalizes the order-topological structure of the ordinal intervals $[0, a]$ and $[0, a)$, the canonical one-point compactification homeomorphisms $\alpha([0, a)) \simeq_t [0, a]$, $\alpha([0, \omega_1)) \simeq_t [0, \omega_1]$, and $\alpha(\mathbb{N}) \simeq_t [0, \omega_0]$, rank-boundedness below $\omega_1$ (`TauCeti.BoundedRankOn` and `TauCeti.UnboundedRankOn`) and precompactness of $\sigma$-compact subsets in $[0, \omega_1)$, locally compact Hausdorff spaces distinguishing the non-$\sigma$-compact regimes of dense $\sigma$-compact subsets and precompact $\sigma$-compact subsets (via `Set.Iio (Ordinal.omega 1)`, `Set.Iio (Ordinal.omega 1) ⊕ ℕ`, and `Ordinal.DeletedPlank`), the characterization of locally compact Hausdorff spaces in which every $\sigma$-compact subset has compact closure via eventual constancy and vanishing in $C_0(K, \mathbb{k})$, and the resulting eventual vanishing and eventual constancy theorems on $[0, \omega_1)$ and $[0, \omega_1]$.

**Main declarations**

- `Ordinal.instCompactSpaceIic`, `Ordinal.instWeaklyLocallyCompactSpaceIio`, `Ordinal.instLocallyCompactSpaceIio`: compactness of `Set.Iic a` and local compactness of `Set.Iio a`.
- `Ordinal.onePointIioHomeomorphIic`, `Ordinal.onePointIioOmegaOneHomeomorphIicOmegaOne`: the canonical homeomorphism `OnePoint (Set.Iio a) ≃ₜ Set.Iic a` and its specialization to `Ordinal.omega 1`.
- `Ordinal.onePointNatHomeomorphIicOmega0`: the canonical homeomorphism `OnePoint ℕ ≃ₜ Set.Iic Ordinal.omega0`.
- `Ordinal.instUncountableIioOmegaOne`, `Ordinal.instUncountableIicOmegaOne`, `Ordinal.exists_subset_Iic_of_isSigmaCompact_Iio_omega_one`, `Ordinal.boundedRankOn_val_of_isSigmaCompact_Iio_omega_one`, `Ordinal.unboundedRankOn_val_univ_Iio_omega_one`, `Ordinal.isCompact_closure_of_isSigmaCompact_Iio_omega_one`, `Ordinal.not_sigmaCompactSpace_Iio_omega_one`, `Ordinal.not_exists_isSigmaCompact_and_dense_Iio_omega_one`: uncountability, rank-boundedness below $\omega_1$, and precompactness of $\sigma$-compact subsets of $[0, \omega_1)$, non-$\sigma$-compactness, and absence of dense $\sigma$-compact subsets.
- `Ordinal.DeletedPlank`, `Ordinal.exists_isSigmaCompact_and_dense_deletedPlank`, `Ordinal.not_sigmaCompactSpace_deletedPlank`, `Ordinal.exists_isSigmaCompact_and_not_isCompact_closure_deletedPlank`, `Ordinal.not_exists_isSigmaCompact_and_dense_Iio_omega_one_sum_nat`, `Ordinal.exists_isSigmaCompact_and_not_isCompact_closure_Iio_omega_one_sum_nat`: locally compact Hausdorff witnesses for the non-$\sigma$-compact topological regimes.
- `TopologicalSpace.IsEventuallyConstantZeroAtInfty`, `TopologicalSpace.forall_isCompact_closure_iff_isEventuallyConstantZeroAtInfty`, `TopologicalSpace.forall_isCompact_closure_isSigmaCompact_tfae`: equivalence between precompactness of $\sigma$-compact subsets and eventual constancy/vanishing of functions in $C_0(K, \mathbb{k})$.
- `Ordinal.isEventuallyConstantZeroAtInfty_Iio_omega_one`, `Ordinal.exists_lt_omega_one_forall_gt_eq_zero_of_zeroAtInfty`, `Ordinal.exists_lt_top_forall_ge_eq_top_of_continuousMap`: eventual vanishing on $[0, \omega_1)$ and eventual constancy of continuous functions on $[0, \omega_1]$.

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*


### Suprema and Arithmetic of Constructive Ordinals

`PaperLib.SetTheory.Ordinal.ConstructiveOrdinal.Arithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/ConstructiveOrdinal/Arithmetic.lean) · 114 public theorems · 21 definitions · 1,478 lines

Small suprema, binary joins, ordinal addition, left cancellation, ordinal multiplication, trichotomous least-element decomposition, and concrete finite and countable ordinal identities for constructive extensional well-founded ordinals (`ConstructiveOrdinal.ConstructiveOrd`), following Taylor and Escardó:

- **Small suprema and binary joins** (`supPre`, `supPreMk`, `supPreInitSegIso`, `sup`, `sup₀`, `join`, `join_sup_eq_sup_option`): quotient construction of `supPre`, initial-segment isomorphism for `supPre`, universal property of `sup` and cross-universe `sup₀`, and binary join laws.
- **Ordinal addition** (`addPre`, `addPreInitSegInlIso`, `addPreInitSegInrIso`, `Add`, `add_assoc`, `add_sup`, `add_sup_of_nonempty`, `eq_sup_initSeg_add_one`, `add_eq_rec`, `simulation_add_left_spec`, `add_left_cancel`): disjoint-union pre-ordinal addition, initial segments of sums, supremum interaction, recursive characterization, and left cancellation.
- **Ordinal multiplication** (`mulPre`, `mulPreInitSegIso`, `Mul`, `mul_assoc`, `mul_add`, `mul_add_one`, `mul_sup`, `mul_eq_rec`): reverse-lexicographic product pre-ordinal, initial segments of products, right continuity over small suprema, and recursive characterization.
- **Trichotomous least-element decomposition and concrete arithmetic** (`posSubtypePre`, `relIsoOneAddPosSubtype`, `hasTrichotomousLeastOrd_iff_exists_one_add`, `eq_posSubtype_of_one_add`, `finOrd_add_one`, `one_add_one_eq_two`, `two_add_one_eq_three`, `omegaOrd_eq_sup_finOrd`): decomposition `α = 1 + α'` for ordinals with a trichotomous least element and finite/countable arithmetic identities.

**Main declarations**

- `ConstructiveOrdinal.supPre`, `ConstructiveOrdinal.supPreMk`, `ConstructiveOrdinal.supPreInitSegIso`, `ConstructiveOrdinal.sup`, `ConstructiveOrdinal.sup₀`, `ConstructiveOrdinal.join`, `ConstructiveOrdinal.join_sup_eq_sup_option`
- `ConstructiveOrdinal.addPre`, `ConstructiveOrdinal.addPreCongr`, `ConstructiveOrdinal.addPreInitSegInlIso`, `ConstructiveOrdinal.addPreInitSegInrIso`, `ConstructiveOrdinal.add_sup`, `ConstructiveOrdinal.add_sup_of_nonempty`, `ConstructiveOrdinal.eq_sup_initSeg_add_one`, `ConstructiveOrdinal.add_eq_rec`, `ConstructiveOrdinal.simulation_add_left_spec`, `ConstructiveOrdinal.add_left_cancel`
- `ConstructiveOrdinal.mulPre`, `ConstructiveOrdinal.mulPreCongr`, `ConstructiveOrdinal.mulPreInitSegIso`, `ConstructiveOrdinal.mul_add`, `ConstructiveOrdinal.mul_sup`, `ConstructiveOrdinal.mul_eq_rec`
- `ConstructiveOrdinal.posSubtypePre`, `ConstructiveOrdinal.relIsoOneAddPosSubtype`, `ConstructiveOrdinal.hasTrichotomousLeastOrd_iff_exists_one_add`, `ConstructiveOrdinal.eq_posSubtype_of_one_add`, `ConstructiveOrdinal.finOrd_add_one`, `ConstructiveOrdinal.one_add_one_eq_two`, `ConstructiveOrdinal.two_add_one_eq_three`, `ConstructiveOrdinal.omegaOrd_eq_sup_finOrd`

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Taylor 1996](https://doi.org/10.2307/2275781), *Intuitionistic sets and ordinals*; [Kraus, Nordvall Forsberg & Xu 2023](https://doi.org/10.1016/j.tcs.2023.113843), *Type-theoretic approaches to ordinals*


### Constructive Extensional Well-Founded Ordinals

`PaperLib.SetTheory.Ordinal.ConstructiveOrdinal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/ConstructiveOrdinal/Basic.lean) · 172 public theorems · 57 definitions · 1,437 lines

Foundational theory of constructive extensional well-founded ordinals in type theory, following Taylor and Escardó:

- **Pre-ordinals and initial segments** (`ConstructivePreOrdinal`, `initSeg`): types equipped with a transitive, extensional, well-founded strict ordering `lt`, strict initial segments `initSeg`, and rigidity of relation isomorphisms (`relIso_subsingleton`, `initSeg_relIso_eq`, `initSeg_relIso_self`).
- **Simulations** (`Simulation`): order-preserving initial-segment maps between pre-ordinals, uniqueness (`Simulation.subsingleton`), initial-segment restriction (`Simulation.initSegIso`), injectivity (`Simulation.injective`), order reflection (`Simulation.reflect_lt`), and isomorphism criterion (`Simulation.surjective_iff_exists_relIso`).
- **Constructive ordinals** (`ConstructiveOrd`): isomorphism classes of pre-ordinals with strict order `lt`, weak order `le`, constructive poset structure, well-foundedness (`wf`), and the Burali–Forti pre-ordinal `preOrdinal : ConstructivePreOrdinal.{u + 1}` (`preOrdinalInitSegIso`).
- **Universe lifting** (`liftPre`, `lift`): lifting across universe levels while preserving and reflecting equality, `<`, and `≤`.
- **Concrete ordinals** (`zero`, `one`, `two`, `three`, `ofProp`, `propOrd`, `finOrd`, `omegaOrd`): finite ordinals, propositional ordinals `ofProp P`, the ordinal of propositions `propOrd`, and `omegaOrd`.
- **Order-theoretic and constructive classifications** (`IsLeast`, `HasLeast`, `HasLeastOrd`, `PosSubtype`, `posRel`, `IsTrichotomousLeast`, `HasTrichotomousLeast`, `HasTrichotomousLeastOrd`, `IsDetachableLeast`, `HasDetachableLeast`, `HasDetachableLeastOrd`, `PosNonMinSubtype`, `posNonMinRel`, `IsDiscretePre`, `IsDiscrete`, `IsTrichotomousPre`, `IsTrichotomous`, `ExcludedMiddle`): least elements, positive and non-minimal subtypes, detachable and trichotomous least elements, discreteness, trichotomy, and equivalences with excluded middle.

**Main declarations**

- `ConstructiveOrdinal.ConstructivePreOrdinal`, `ConstructiveOrdinal.initSeg`, `ConstructiveOrdinal.initSeg_relIso_self`, `ConstructiveOrdinal.initSeg_relIso_eq`, `ConstructiveOrdinal.relIso_subsingleton`
- `ConstructiveOrdinal.Simulation`, `ConstructiveOrdinal.Simulation.subsingleton`, `ConstructiveOrdinal.Simulation.initSegIso`, `ConstructiveOrdinal.Simulation.injective`, `ConstructiveOrdinal.Simulation.reflect_lt`, `ConstructiveOrdinal.Simulation.toRelIsoOfSurjective`
- `ConstructiveOrdinal.ConstructiveOrd`, `ConstructiveOrdinal.mk`, `ConstructiveOrdinal.sound`, `ConstructiveOrdinal.exact`, `ConstructiveOrdinal.lt`, `ConstructiveOrdinal.le`, `ConstructiveOrdinal.wf`, `ConstructiveOrdinal.preOrdinal`, `ConstructiveOrdinal.preOrdinalInitSegIso`
- `ConstructiveOrdinal.liftPre`, `ConstructiveOrdinal.liftPreRelIso`, `ConstructiveOrdinal.lift`, `ConstructiveOrdinal.lift_lt_iff`, `ConstructiveOrdinal.lift_le_iff`, `ConstructiveOrdinal.lift_inj`
- `ConstructiveOrdinal.zero`, `ConstructiveOrdinal.one`, `ConstructiveOrdinal.two`, `ConstructiveOrdinal.three`, `ConstructiveOrdinal.ofProp`, `ConstructiveOrdinal.propOrd`, `ConstructiveOrdinal.propOrdPreInitSegIso`, `ConstructiveOrdinal.finOrd`, `ConstructiveOrdinal.omegaOrd`
- `ConstructiveOrdinal.IsLeast`, `ConstructiveOrdinal.HasLeast`, `ConstructiveOrdinal.HasLeastOrd`, `ConstructiveOrdinal.PosSubtype`, `ConstructiveOrdinal.posRel`, `ConstructiveOrdinal.IsTrichotomousLeast`, `ConstructiveOrdinal.HasTrichotomousLeast`, `ConstructiveOrdinal.HasTrichotomousLeastOrd`, `ConstructiveOrdinal.IsDetachableLeast`, `ConstructiveOrdinal.HasDetachableLeast`, `ConstructiveOrdinal.HasDetachableLeastOrd`, `ConstructiveOrdinal.PosNonMinSubtype`, `ConstructiveOrdinal.posNonMinRel`, `ConstructiveOrdinal.IsDiscretePre`, `ConstructiveOrdinal.IsDiscrete`, `ConstructiveOrdinal.IsTrichotomousPre`, `ConstructiveOrdinal.IsTrichotomous`, `ConstructiveOrdinal.ExcludedMiddle`

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Taylor 1996](https://doi.org/10.2307/2275781), *Intuitionistic sets and ordinals*; [Kraus, Nordvall Forsberg & Xu 2023](https://doi.org/10.1016/j.tcs.2023.113843), *Type-theoretic approaches to ordinals*


### Girard–Freund Praedilators, Dilators, Trace Codes, and $1$-Fixed Points

`PaperLib.SetTheory.Ordinal.Dilator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/Dilator.lean) · 41 public theorems · 11 definitions · 601 lines

This module formalizes finitary order functors in the sense of Girard and Freund:

- `Order.Praedilator` and the functoriality/support-pullback mixin `Order.IsPraedilator` for finitary order functors $D$ on linear orders with finite supports $\mathrm{supp}_X(d)$, together with the well-order preservation class `Order.IsDilator`;
- fundamental praedilator and dilator instances: the identity dilator (`Order.Praedilator.id`), constant praedilators (`Order.Praedilator.const`), and the formal Cantor normal form dilator $X \mapsto \omega^X$ (`Order.CantorNormalForm.praedilator`);
- **Girard trace codes** (`Order.Praedilator.traceCode`, `Order.Praedilator.traceCode_unique`, `Order.Praedilator.supp_traceCode_eq_univ`) and support congruence (`Order.Praedilator.map_congr_of_supp`);
- **$1$-fixed points** (`Order.Praedilator.IsOneFixedPoint`), automatic well-founded height (`Order.Praedilator.wellFoundedHeight`, `Order.Praedilator.isOneFixedPoint_wellFoundedHeight`), rigidity of $1$-fixed point embeddings (`Order.Praedilator.IsOneFixedPoint.orderEmbedding_ext`), and $\varepsilon_0$ as a canonical nontrivial $1$-fixed point of $X \mapsto \omega^X$ (`Order.CantorNormalForm.isOneFixedPoint_epsilonZero`).

**Main declarations**

- `Order.Praedilator`, `Order.IsPraedilator`, `Order.IsDilator`: data of a finitary order functor and its praedilator and dilator laws.
- `Order.Praedilator.id`, `Order.Praedilator.const`, `Order.CantorNormalForm.praedilator`: identity, constant, and formal Cantor normal form praedilators and dilators.
- `Order.Praedilator.mapIso`, `Order.Praedilator.traceCode`, `Order.Praedilator.traceCode_unique`, `Order.Praedilator.supp_traceCode_eq_univ`, `Order.Praedilator.map_congr_of_supp`: action on order isomorphisms, Girard trace codes, and support congruence.
- `Order.Praedilator.IsOneFixedPoint`, `Order.Praedilator.wellFoundedHeight`, `Order.Praedilator.isOneFixedPoint_wellFoundedHeight`, `Order.Praedilator.IsOneFixedPoint.orderEmbedding_ext`: $1$-fixed points, automatic recursive height on well-founded fixed points, and rigidity of $1$-fixed point embeddings.
- `Order.CantorNormalForm.epsilonZero_fixedPoint_range`, `Order.CantorNormalForm.isOneFixedPoint_epsilonZero`, `Order.CantorNormalForm.exists_isOneFixedPoint_nontrivial`: $\varepsilon_0$ as a canonical nontrivial $1$-fixed point of the Cantor normal form dilator.

**Sources**: [Pohlers 2008](https://doi.org/10.1007/978-3-540-69319-2), *Proof Theory: The First Step into Impredicativity*; [Schütte 1977](https://doi.org/10.1007/978-3-642-66473-1), *Proof Theory*; [Girard 1981](https://doi.org/10.1016/0003-4843(81)90016-4), *Π12-logic, Part 1: Dilators*; [Freund 2019](https://doi.org/10.1112/blms.12285), *A categorical construction of Bachmann–Howard fixed points*; [Freund 2020](https://doi.org/10.1017/jsl.2020.24), *How strong are single fixed points of normal functions?*


### Exponential Towers, the First Epsilon Number $\varepsilon_0$, and Gentzen's Jump Operator

`PaperLib.SetTheory.Ordinal.ExponentialTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/ExponentialTower.lean) · 81 public theorems · 4 definitions · 879 lines

This module formalizes finite-height base-$b$ exponential towers `PaperLib.Ordinal.expTower` ($b_m(\beta)$), the base-$\omega$ exponential tower `PaperLib.Ordinal.omegaTower` ($\omega_m$), the tower characterization and arithmetic closure of ordinals below the first epsilon number $\varepsilon_0$ (`Ordinal.epsilon 0`), finite-base single-monomial decompositions, doubling bounds, and height-$2$ tower absorption bounds for finite bases $b > 2$, Gentzen's jump operator `PaperLib.Ordinal.gentzenJump` and its iterates `PaperLib.Ordinal.gentzenJumpIter` reducing transfinite induction up to $\omega_m$ to arithmetic induction, and exact $\omega$-tower evaluations of finite-base towers at $\omega^2$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Ordinal.expTower`: $m$-fold iterated base-$b$ exponential tower $b_m(\beta)$ on `Ordinal`.
- `PaperLib.Ordinal.omegaTower`: finite-height base-$\omega$ exponential tower $\omega_m$ with $\omega_0 = 1$ and $\omega_{m+1} = \omega^{\omega_m}$.
- `PaperLib.Ordinal.gentzenJump`: Gentzen's jump operator $\mathsf{j}[P](\alpha)$ on ordinal predicates.
- `PaperLib.Ordinal.gentzenJumpIter`: $m$-fold iterated Gentzen jump $\mathsf{j}^m[P]$.

**Main results**

- `PaperLib.Ordinal.omegaTower_lt_epsilon_zero`, `PaperLib.Ordinal.lt_epsilon_zero_iff_exists_lt_omegaTower`: $\omega$-tower supremum characterization of $\varepsilon_0$.
- `PaperLib.Ordinal.opow_lt_epsilon_zero`, `PaperLib.Ordinal.expTower_lt_epsilon_zero`, `PaperLib.Ordinal.nadd_lt_epsilon_zero`, `PaperLib.Ordinal.nmul_lt_epsilon_zero`, `PaperLib.Ordinal.naddList_lt_epsilon_zero`: closure of $[0, \varepsilon_0)$ under exponentiation, iterated towers, and Hessenberg natural operations.
- `PaperLib.Ordinal.natCast_opow_eq_omega0_opow_mul`, `PaperLib.Ordinal.nadd_self_natCast_opow`, `PaperLib.Ordinal.natCast_opow_add_self_le`, `PaperLib.Ordinal.nmul_self_expTower_two`, `PaperLib.Ordinal.one_nadd_expTower_two_nmul_lt`, `PaperLib.Ordinal.nadd_nmul_expTower_two_lt`, `PaperLib.Ordinal.nadd_nmul_lt_nadd_nmul_of_pos_right`: finite-base single-monomial decompositions, doubling bounds, and height-$2$ absorption bounds for bases $b > 2$.
- `PaperLib.Ordinal.isProgressive_gentzenJump`, `PaperLib.Ordinal.isProgressive_gentzenJumpIter`, `PaperLib.Ordinal.exists_lt_omega0_opow_mul_natCast`, `PaperLib.Ordinal.apply_of_isProgressive_of_lt_omegaTower`: preservation of `Order.IsProgressive` under Gentzen's jump and constructive step-down along $\omega_m$.
- `PaperLib.Ordinal.natCast_opow_omegaTower_succ`, `PaperLib.Ordinal.natCast_opow_omega0_sq`, `PaperLib.Ordinal.expTower_natCast_succ_omega0_sq`, `PaperLib.Ordinal.natCast_opow_expTower_natCast_omega0_sq`: exact $\omega$-tower evaluations of finite-base towers at $\omega^2$.

**Sources**: [Schütte 1977](https://doi.org/10.1007/978-3-642-66473-1), *Proof Theory*; [Pohlers 2008](https://doi.org/10.1007/978-3-540-69319-2), *Proof Theory: The First Step into Impredicativity*; Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Gentzen 1943](https://doi.org/10.1007/bf01564760), *Beweisbarkeit und Unbeweisbarkeit von Anfangsfällen der transfiniten Induktion in der reinen Zahlentheorie*


### Lexicographic Sums, Transfinite Progressiveness, and Formal Cantor Normal Forms

`PaperLib.SetTheory.Ordinal.FormalCantor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/FormalCantor.lean) · 62 public theorems · 22 definitions · 867 lines

This module develops the order-theoretic foundations of transfinite progressiveness and formal Cantor normal forms:

- lexicographic ordered sums `X₀ ⊕ₗ X₁` (`OrderEmbedding.inlₗ`, `OrderEmbedding.inrₗ`, `OrderEmbedding.sumLexMapLeft`, `OrderEmbedding.sumLexMapRight`), strict initial segments `Set.Iio x` (`OrderEmbedding.iioOfLE`, `OrderIso.iioIio`, `OrderIso.iioWithTopTop`, `OrderIso.iioSumLexInl`, `OrderIso.iioSumLexInr`, `OrderIso.iioSumLexInrTop`), transfinite progressiveness `Order.IsProgressive`, and progressive transfer along ordered sums (`Sum.Lex.progressive_transfer`);
- formal Cantor normal forms `Order.CantorNormalForm X` ($\omega^X$), finite supports, **Girard–Hirst's Theorem** (`Order.CantorNormalForm.wellFoundedLT_iff`) that $\omega^X$ is well-founded if and only if $X$ is well-founded, and the canonical order isomorphisms `Order.CantorNormalForm Ordinal ≃o Ordinal` (`Order.CantorNormalForm.ordinalOrderIso`), `Order.CantorNormalForm (Set.Iio ε₀) ≃o Set.Iio ε₀` (`Order.CantorNormalForm.epsilonZeroOrderIso`), and `Order.CantorNormalForm ε₀.ToType ≃o ε₀.ToType` (`Order.CantorNormalForm.epsilonZeroToTypeOrderIso`).

**Main declarations**

- `OrderEmbedding.inlₗ`, `OrderEmbedding.inrₗ`, `OrderEmbedding.sumLexMapLeft`, `OrderEmbedding.sumLexMapRight`, `Sum.Lex.wellFoundedLT_iff`: functorial embeddings and well-foundedness of `X₀ ⊕ₗ X₁`.
- `OrderEmbedding.iioOfLE`, `OrderIso.iioIio`, `OrderIso.iioWithTopTop`, `OrderIso.iioSumLexInl`, `OrderIso.iioSumLexInr`, `OrderIso.iioSumLexInrTop`, `Set.wellFoundedLT_iff_forall_Iio`: initial-segment embeddings and order isomorphisms.
- `Order.IsProgressive`, `Order.IsProgressive.forall_of_wellFoundedLT`, `Sum.Lex.progressive_transfer`: transfinite progressiveness and progressive transfer.
- `Order.CantorNormalForm`, `Order.CantorNormalForm.monomial`, `Order.CantorNormalForm.map`, `Order.CantorNormalForm.mapIso`, `Order.CantorNormalForm.supp`, `Order.CantorNormalForm.mem_range_map_iff`, `Order.CantorNormalForm.wellFoundedLT_iff`, `Order.CantorNormalForm.ordinalOrderIso`, `Order.CantorNormalForm.epsilonZeroOrderIso`, `Order.CantorNormalForm.epsilonZeroToTypeOrderIso`: formal Cantor normal forms $\omega^X$, Girard–Hirst's Theorem, and canonical ordinal order isomorphisms.

**Sources**: [Schütte 1977](https://doi.org/10.1007/978-3-642-66473-1), *Proof Theory*; [Pohlers 2008](https://doi.org/10.1007/978-3-540-69319-2), *Proof Theory: The First Step into Impredicativity*; [Simpson 2009](https://doi.org/10.1017/cbo9780511581007), *Subsystems of Second Order Arithmetic*; [Girard 1981](https://doi.org/10.1016/0003-4843(81)90016-4), *Π12-logic, Part 1: Dilators*; [Hirst 1994](https://doi.org/10.1016/0168-0072(94)90076-0), *Reverse mathematics and ordinal exponentiation*; [Cantor 1897](https://doi.org/10.1007/bf01444205), *Beiträge zur Begründung der transfiniten Mengenlehre*


### Hessenberg Natural Sum and Natural Product on Ordinals

`PaperLib.SetTheory.Ordinal.Hessenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/Hessenberg.lean) · 75 public theorems · 4 definitions · 626 lines

This module formalizes the Hessenberg natural sum $\alpha \# \beta$ (`Ordinal.nadd`), the finite-list natural sum (`Ordinal.naddList`), the monoid-algebra convolution of base-$\omega$ Cantor normal forms (`Ordinal.cnfMul`), and the Hessenberg natural product $\alpha \otimes \beta$ (`Ordinal.nmul`) on ordinals, together with their commutative semiring laws, strict monotonicity and cancellation properties, principal $\omega$-power closure, and upper-bound comparisons with standard ordinal addition and multiplication (`Ordinal.add_le_nadd`, `Ordinal.mul_le_nmul`).

**Main declarations**

- `Ordinal.nadd`: Hessenberg natural sum $\alpha \# \beta$ on `Ordinal`.
- `Ordinal.naddList`: finite-list Hessenberg natural sum on `List Ordinal`.
- `Ordinal.nadd_comm`, `Ordinal.nadd_assoc`, `Ordinal.nadd_zero`, `Ordinal.zero_nadd`, `Ordinal.strictMono_nadd_right`, `Ordinal.strictMono_nadd_left`, `Ordinal.add_le_nadd`: commutative monoid, strict monotonicity, and upper-bound properties of `Ordinal.nadd`.
- `Ordinal.cnfMul`: convolution of base-$\omega$ Cantor normal forms with respect to `Ordinal.nadd`.
- `Ordinal.nmul`: Hessenberg natural product $\alpha \otimes \beta$ on `Ordinal`.
- `Ordinal.nmul_comm`, `Ordinal.nmul_assoc`, `Ordinal.nmul_one`, `Ordinal.one_nmul`, `Ordinal.nmul_zero`, `Ordinal.zero_nmul`, `Ordinal.nadd_nmul`, `Ordinal.nmul_nadd`, `Ordinal.nmul_lt_nmul_of_pos_left`, `Ordinal.nmul_lt_nmul_of_pos_right`, `Ordinal.mul_le_nmul`: commutative semiring, strict monotonicity, and upper-bound properties of `Ordinal.nmul`.

**Sources**: Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Ordinal End-Logarithm and Transfinite Hyperexponentials

`PaperLib.SetTheory.Ordinal.Hyperexponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/Hyperexponential.lean) · 74 public theorems · 4 definitions · 877 lines

Flags: 2 formalization caveats

This module develops ordinal left subtraction, the end-logarithm $\ell \xi$, the base hyperexponential $e(\xi) = -1 + \omega^\xi = \omega^\xi - 1$, and the transfinite hyperexponential hierarchy $\langle e^\zeta \rangle_{\zeta \in \mathrm{On}}$, together with their algebraic, order-theoretic, and Veblen fixed-point properties.

**Main declarations**

- `Ordinal.existsUnique_add_eq_of_lt`, `Ordinal.existsUnique_add_eq_of_le`, `Ordinal.sub_lt_sub_of_lt`: existence, uniqueness, and strict left-monotonicity of ordinal left subtraction $-\zeta + \xi = \xi - \zeta$ for $\zeta < \xi$ (and $\zeta \le \xi$).
- `Ordinal.exists_eq_add_isPrincipal_of_pos`, `Ordinal.eq_one_or_isSuccLimit_of_isPrincipal`: decomposition of any positive ordinal as $\alpha + \Delta$ with $\Delta > 0$ additively principal ($1$ or a limit ordinal).
- `Ordinal.endLog`: the end-logarithm $\ell \xi$ of an ordinal $\xi$, giving the unique $\beta$ such that $\xi = \alpha + \omega^\beta$ when $\xi > 0$, and $\ell 0 = 0$.
- `Ordinal.exists_add_omega0_opow_endLog`, `Ordinal.existsUnique_endLog`: existence and uniqueness of the end-logarithm decomposition $\xi = \alpha + \omega^\beta$ for $\xi > 0$.
- `Ordinal.endLog_add`, `Ordinal.endLog_le_self`, `Ordinal.endLog_pos_iff`, `Ordinal.isSuccLimit_iff_endLog_pos`: right-absorption $\ell(\gamma + \delta) = \ell \delta$ for $\delta > 0$, bound $\ell \xi \le \xi$, and characterization of successor-limit ordinals via $\ell \xi > 0$.
- `Ordinal.baseHyperexp`, `Ordinal.isSuccLimit_of_mem_range_baseHyperexp_of_pos`, `Ordinal.isNormal_baseHyperexp`: the base hyperexponential $e(\xi) = -1 + \omega^\xi = \omega^\xi
- 1$, the limit-ordinal property of positive ordinals in its range, and its normality.
- `Ordinal.hyperexp`: the transfinite hyperexponential $e^\zeta \xi$.
- `Ordinal.IsNormalFamily`, `Ordinal.hyperexp_isNormalFamily`, `Ordinal.hyperexp_le_of_isNormalFamily`: predicate for a family of normal ordinal functions satisfying $g^1 = e$ and $g^{\alpha + \beta} = g^\alpha \circ g^\beta$, and the pointwise minimality of `Ordinal.hyperexp`.
- `Ordinal.isNormal_hyperexp`, `Ordinal.hyperexp_add`, `Ordinal.hyperexp_omega0_opow_add_one`, `Ordinal.hyperexp_add_omega0_opow_add_one`: normality, additive index composition $e^{\alpha + \beta} = e^\alpha \circ e^\beta$, and limit-index successor identities.
- `Ordinal.hyperexp_natCast_one`, `Ordinal.hyperexp_omega0_one_add`, `Ordinal.hyperexp_omega0_one`, `Ordinal.hyperexp_omega0_of_omega0_le`, `Ordinal.isSuccLimit_hyperexp_one`, `Ordinal.omega0_add_one_lt_hyperexp_one_add`: evaluation at finite indices and $\omega$ in terms of iterated $\omega$-towers and $\varepsilon$-numbers, and limit/growth bounds for $e^\Lambda 1$.
- `Ordinal.mem_range_hyperexp_omega0_opow`, `Ordinal.hyperexp_omega0_opow_succ_eq_deriv`: Veblen fixed-point characterization of $\mathrm{range}(e^{\omega^\gamma})$ for $\gamma \ne 0$ and derivative enumeration $e^{\omega^{\gamma + 1}} = \mathrm{deriv}(e^{\omega^\gamma})$.

**Sources**: Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Fernández-Duque & Joosten 2013](https://doi.org/10.1016/j.apal.2013.01.002), *Hyperations, Veblen progressions and transfinite iteration of ordinal functions*; [Fernández-Duque & Joosten 2014](https://doi.org/10.1093/jigpal/jzu018), *Well-orders in the transfinite Japaridze algebra*; [Miller 1976](https://doi.org/10.1017/s0022481200051501), *Normal functions and constructive ordinal notations*


### Stabilized Iteration, Indecomposable Hyperlogarithms, and the Hyperlogarithm Hierarchy

`PaperLib.SetTheory.Ordinal.HyperlogPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/HyperlogPrime.lean) · 40 public theorems · 3 definitions · 493 lines

This module constructs stabilized finite-list iteration `Ordinal.hyperlogStabilize`, the indecomposable hyperlogarithms `Ordinal.hyperlogPrime` ($\tilde{\ell}_\gamma(\alpha) = \ell^{\omega^\gamma} \alpha$), and the transfinite hyperlogarithm hierarchy `Ordinal.hyperlog` ($\langle \ell^\xi \rangle_{\xi \in \mathrm{On}}$), establishing their Veblen inversion, lower-index and right-addition absorption, contravariant index-addition composition $\ell^{\alpha + \beta} = \ell^\beta \circ \ell^\alpha$, index antitonicity, and left-inverse and order relations with `Ordinal.hyperexp`.

**Main declarations**

- `Ordinal.hyperlogStabilize`, `Ordinal.exists_foldr_eq_hyperlogStabilize`, `Ordinal.hyperlogStabilize_fp`: the stabilized value of applying finite sequences from a family $\langle f_\delta \rangle_{\delta < \gamma}$ to an ordinal $\alpha$, attainment by a finite list, and simultaneous fixed-point invariance for non-expansive families.
- `Ordinal.hyperlogPrime`, `Ordinal.veblenWith_baseHyperexp_hyperlogPrime`, `Ordinal.hyperlogPrime_veblenWith_baseHyperexp`, `Ordinal.hyperlogPrime_comp_of_lt`, `Ordinal.hyperlogPrime_add_right`: the indecomposable hyperlogarithm $\tilde{\ell}_\gamma(\alpha) = \ell^{\omega^\gamma} \alpha$, its Veblen inversion and order properties over `Ordinal.baseHyperexp`, and absorption of lower indices and right addition.
- `Ordinal.hyperlog`, `Ordinal.hyperlog_add`, `Ordinal.hyperlog_add_right`, `Ordinal.hyperlog_anti_left`: the transfinite hyperlogarithm $\ell^\xi \alpha$, contravariant additive index composition $\ell^{\alpha + \beta} = \ell^\beta \circ \ell^\alpha$, right-addition absorption $\ell^\alpha(\gamma + \delta) = \ell^\alpha \delta$, and antitonicity in the index.
- `Ordinal.hyperlog_hyperexp_self`, `Ordinal.hyperlog_hyperexp_eq_hyperexp_sub`, `Ordinal.hyperlog_hyperexp_of_lt`, `Ordinal.hyperlog_hyperexp_of_le`, `Ordinal.hyperlog_lt_of_lt_hyperexp`, `Ordinal.hyperexp_le_of_le_hyperlog`, `Ordinal.hyperexp_lt_of_lt_hyperlog`: left-inverse, difference-index, and Galois-type order laws relating $\ell^\xi$ and $e^\xi$.

**Sources**: Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Fernández-Duque & Joosten 2014](https://doi.org/10.1093/jigpal/jzu018), *Well-orders in the transfinite Japaridze algebra*; [Fernández-Duque & Joosten 2013](https://doi.org/10.1016/j.apal.2013.01.002), *Hyperations, Veblen progressions and transfinite iteration of ordinal functions*


### Initial Functions, Hyperlogarithm Families, and Limit Stabilization

`PaperLib.SetTheory.Ordinal.Hyperlogarithm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/Hyperlogarithm.lean) · 52 public theorems · 3 definitions · 792 lines

This module characterizes the transfinite hyperlogarithm hierarchy `Ordinal.hyperlog` ($\langle \ell^\xi \rangle_{\xi \in \mathrm{On}}$) via initial ordinal functions (`PaperLib.SetTheory.Ordinal.IsInitialFunction`) and hyperlogarithm families (`PaperLib.SetTheory.Ordinal.IsHyperlogFamily`), proves stagewise pointwise maximality and uniqueness at additively indecomposable indices $\omega^\gamma$, constructs `PaperLib.SetTheory.Ordinal.counterexampleHyperlogFamily` refuting naive global maximality at the composite index $\omega + 1$, evaluates the hyperlogarithm sequence of $\varepsilon_{\omega \cdot 3} + \varepsilon_{\omega \cdot 2}$, and establishes limit stabilization and interval drop bounds below additively indecomposable limit ordinals $\omega^\beta$ ($\beta > 0$), all unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.SetTheory.Ordinal.IsInitialFunction`: predicate for an ordinal function mapping every initial segment $[0, \alpha)$ to a downward-closed subset of $\mathrm{On}$.
- `PaperLib.SetTheory.Ordinal.IsHyperlogFamily`: predicate for a family $\langle L^\xi \rangle_{\xi \in \mathrm{On}}$ of initial functions satisfying $L^0 = \mathrm{id}$, $L^1 = \ell$, and $L^{\xi + \zeta} = L^\zeta \circ L^\xi$.
- `PaperLib.SetTheory.Ordinal.counterexampleHyperlogFamily`: explicit hyperlogarithm family exceeding `Ordinal.hyperlog` at index $\omega + 1$ and argument $e^\omega(\omega + 1)$.

**Main results**

- `PaperLib.SetTheory.Ordinal.isInitialFunction_iff_forall_lt`, `PaperLib.SetTheory.Ordinal.IsInitialFunction.le_self`, `PaperLib.SetTheory.Ordinal.IsInitialFunction.comp`, `PaperLib.SetTheory.Ordinal.IsInitialFunction.min_const`, `PaperLib.SetTheory.Ordinal.isInitialFunction_hyperlog`: elementwise characterization, deflationary bound $f(\alpha) \le \alpha$, and closure properties of initial functions.
- `PaperLib.SetTheory.Ordinal.le_hyperlog_omega0_opow_of_isInitialFunction`, `PaperLib.SetTheory.Ordinal.le_hyperlog_omega0_opow_of_isHyperlogFamily`, `PaperLib.SetTheory.Ordinal.eq_hyperlog_of_isHyperlogFamily`: stagewise pointwise maximality and uniqueness of `Ordinal.hyperlog` at additively indecomposable stages $\omega^\gamma$.
- `PaperLib.SetTheory.Ordinal.counterexampleHyperlogFamily_isHyperlogFamily`, `PaperLib.SetTheory.Ordinal.hyperlog_lt_counterexampleHyperlogFamily`: verification that `PaperLib.SetTheory.Ordinal.counterexampleHyperlogFamily` is a hyperlogarithm family strictly exceeding `Ordinal.hyperlog` at $(\omega + 1, e^\omega(\omega + 1))$.
- `PaperLib.SetTheory.Ordinal.iterate_hyperlog`, `PaperLib.SetTheory.Ordinal.exists_lt_forall_hyperlog_eq_hyperexp_omega0_opow`: finite-iteration index multiplication $(\ell^\zeta)^{[n]}(\alpha) = \ell^{\zeta \cdot n}\alpha$ and stabilization of $\ell^\vartheta \xi$ to $e^{\omega^\beta}\ell^{\alpha + \omega^\beta}\xi$ below $\alpha + \omega^\beta$ ($\beta > 0$).
- `PaperLib.SetTheory.Ordinal.exists_lt_hyperlog_le_hyperexp_of_lt`, `PaperLib.SetTheory.Ordinal.exists_lt_hyperlog_le_hyperexp_of_mem_Ioo`, `PaperLib.SetTheory.Ordinal.not_exists_lt_one_hyperlog_le_hyperexp_one`: interval drop bounds for hyperlogarithms on $(e^{\omega^\beta}\gamma, e^{\omega^\beta}(\gamma + 1))$ when $\beta > 0$, together with the $\beta = 0$ sharpness counterexample.

**Sources**: [Miller 1976](https://doi.org/10.1017/s0022481200051501), *Normal functions and constructive ordinal notations*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Ketonen–Solovay Cantor Normal Form Separation and Normal Compatibility

`PaperLib.SetTheory.Ordinal.KetonenSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/KetonenSeparation.lean) · 14 public theorems · 0 definitions · 431 lines

This module develops order-theoretic characterizations, closure properties, normal-segment compatibility, and base-$\omega$ exponential collapse consequences for Ketonen–Solovay Cantor normal form separation (`Ordinal.CNFSeparated`, `Ordinal.cnfDecAt`, `Ordinal.ordPred`, `Ordinal.ksFundSeq`), unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Order characterization and additive closure**: `cnfSeparated_iff_lt_omega0_opow_succ` characterizes `Ordinal.CNFSeparated β α` via `α < ω ^ (shortCNFExp β + 1)`; `cnfSeparated_nadd_right_of_cnfSeparated`, `cnfSeparated_add_right_of_cnfSeparated`, and `cnfSeparated_add_left_of_cnfSeparated` establish closure under Hessenberg natural and ordinary ordinal addition; `cnfDecAt_shortCNFExp_add_eq_cnfCoeff` and `cnfSeparated_ordPred_add_one` relate single-term peeling and `ordPred`.
2. **Normal compatibility and fundamental sequence reduction**: `cnfSeparated_add_strictMono_normalCompat`, `isNormalOn_nadd_left_of_cnfSeparated`, `isNormalOn_omega0_opow_succ_add_cnfSeparated`, and `cnfSeparated_ksFundSeq_add_lt_nadd`.
3. **Base-$\omega$ power collapse and sharpness**: `cnfSeparated_omega0_opow_self`, `omega0_opow_collapseCNF`, `omega0_opow_iterate_collapseCNF`, and the sharpness counterexample `not_cnfSeparated_one_omega0_and_not_isNormalOn_nadd`.

**Main results**

- `PaperLib.SetTheory.Ordinal.cnfSeparated_iff_lt_omega0_opow_succ`, `PaperLib.SetTheory.Ordinal.cnfSeparated_nadd_right_of_cnfSeparated`, `PaperLib.SetTheory.Ordinal.cnfSeparated_add_right_of_cnfSeparated`, `PaperLib.SetTheory.Ordinal.cnfSeparated_add_left_of_cnfSeparated`, `PaperLib.SetTheory.Ordinal.cnfDecAt_shortCNFExp_add_eq_cnfCoeff`, `PaperLib.SetTheory.Ordinal.cnfSeparated_ordPred_add_one`.
- `PaperLib.SetTheory.Ordinal.cnfSeparated_add_strictMono_normalCompat`, `PaperLib.SetTheory.Ordinal.isNormalOn_nadd_left_of_cnfSeparated`, `PaperLib.SetTheory.Ordinal.isNormalOn_omega0_opow_succ_add_cnfSeparated`, `PaperLib.SetTheory.Ordinal.cnfSeparated_ksFundSeq_add_lt_nadd`.
- `PaperLib.SetTheory.Ordinal.cnfSeparated_omega0_opow_self`, `PaperLib.SetTheory.Ordinal.omega0_opow_collapseCNF`, `PaperLib.SetTheory.Ordinal.omega0_opow_iterate_collapseCNF`, `PaperLib.SetTheory.Ordinal.not_cnfSeparated_one_omega0_and_not_isNormalOn_nadd`.

**Literature-linked results**

- *theorem, close match* — Order characterization and additive closure of CNF separation, normal compatibility of Hessenberg natural sums, Ketonen-Solovay fundamental sequence reduction, base-ω power collapse decompositions, and sharpness counterexample. (14 declarations; Ketonen & Solovay 1981; Veblen 1908; Jech 2003)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Ketonen & Solovay 1981](https://doi.org/10.2307/2006985), *Rapidly Growing Ramsey Functions*; [Veblen 1908](https://doi.org/10.1090/s0002-9947-1908-1500814-9), *Continuous Increasing Functions of Finite and Transfinite Ordinals*


### Ketonen–Solovay Fundamental Sequences and Short Cantor Normal Forms

`PaperLib.SetTheory.Ordinal.KetonenSolovay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/KetonenSolovay.lean) · 35 public theorems · 6 definitions · 598 lines

Flags: 5 formalization caveats

This module formalizes Cantor normal form exponent separation, short Cantor normal forms, and Ketonen–Solovay fundamental sequences below $\varepsilon_0$:

1. **Cantor normal form exponent separation**: `Ordinal.CNFSeparated` ($\beta \gg \alpha$) and its equivalence with equality between ordinary ordinal addition and the Hessenberg natural sum (`Ordinal.cnfSeparated_iff_add_eq_nadd`).
2. **Short Cantor normal forms**: `Ordinal.shortCNFBase` and `Ordinal.shortCNFExp`, decomposing every nonzero ordinal $\alpha < \varepsilon_0$ uniquely as $\alpha = \beta + \omega^\gamma$ with $\beta \gg \omega^\gamma$ (`Ordinal.shortCNF_eq`, `Ordinal.cnfSeparated_shortCNF`, `Ordinal.shortCNF_unique`).
3. **Ketonen–Solovay fundamental sequences**: `Ordinal.ksFundSeq` ($\{\alpha\}(x)$) on $[0, \varepsilon_0)$, including successor, $\omega^{\gamma+1}$, and $\omega^\gamma$ ($\gamma$ limit) evaluation rules, mesh evaluation (`Ordinal.ksFundSeq_of_cnfSeparated`), strict descent (`Ordinal.ksFundSeq_lt`), and closure below $\varepsilon_0$ (`Ordinal.ksFundSeq_lt_epsilon0`).

**Main declarations**

- `Ordinal.CNFSeparated`: Cantor normal form exponent separation $\beta \gg \alpha$.
- `Ordinal.shortCNFBase`, `Ordinal.shortCNFExp`: short Cantor normal form $\alpha = \beta + \omega^\gamma$.
- `Ordinal.ksFundSeq`: Ketonen–Solovay fundamental sequence $\{\alpha\}(x)$ below $\varepsilon_0$.
- `Ordinal.cnfSeparated_iff_add_eq_nadd`: equivalence of $\beta \gg \alpha$ with $\beta + \alpha = \mathrm{nadd}(\beta, \alpha)$.
- `Ordinal.ksFundSeq_of_cnfSeparated`: Ketonen–Solovay mesh evaluation $\{\beta + \alpha\}(x) = \beta + \{\alpha\}(x)$ for $\beta \gg \alpha > 0$.
- `Ordinal.ksFundSeq_lt`: strict descent $\{\alpha\}(x) < \alpha$ for $0 < \alpha < \varepsilon_0$.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kotlarski 2019](https://doi.org/10.1007/978-3-030-28921-8), *A Model-Theoretic Approach to Proof Theory*; [Ketonen & Solovay 1981](https://doi.org/10.2307/2006985), *Rapidly Growing Ramsey Functions*


### Ketonen–Solovay Finite-Set Largeness and Fast-Growing Hierarchy Bounds

`PaperLib.SetTheory.Ordinal.KetonenSolovayLargeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/KetonenSolovayLargeness.lean) · 45 public theorems · 6 definitions · 1,374 lines

This module formalizes Ketonen–Solovay $\alpha$-largeness for finite subsets of $\mathbb{N}$ indexed by ordinals $\alpha < \varepsilon_0$:

1. **Strict block ordering on finite sets of natural numbers**: `Finset.StrictBlockLT` ($A < B$), expressing $\forall a \in A, \forall b \in B, a < b$, together with emptiness, disjointness, extremum, transitivity, and indexed union lemmas.
2. **Iterated fundamental-sequence evaluation and largeness predicates**: `Finset.ksEval` ($\{\alpha\}(X)$), `Finset.IsKSLarge` ($\alpha$-largeness), `Finset.IsKSAtMostLarge` (at-most-$\alpha$-largeness), and `Finset.IsKSExactLarge` (exact $\alpha$-largeness).
3. **Structural laws below $\varepsilon_0$**: characterizations of $n$-largeness and $\omega$-largeness, upward superset closure (`Finset.IsKSLarge.mono_subset`), downward subset closure of at-most-$\alpha$-largeness (`Finset.IsKSAtMostLarge.anti_subset`), and the Ketonen–Solovay additive decomposition for $\beta \gg \alpha$ (`Finset.isKSLarge_add_iff_of_cnfSeparated`).
4. **Inductive structure below $\omega^\omega$, interval bounds, and primitive recursive domination**: block decomposition of $\omega^n \cdot k$-largeness (`Finset.isKSLarge_omega0_opow_mul_iff`), explicit interval growth bounds at $\omega$ and $\omega^2$, fast-growing hierarchy bounds `Ordinal.ksFast`, and Ketonen–Solovay's domination theorem for primitive recursive functions (`Finset.exists_omega0_opow_domination_of_primrec`).

**Main declarations**

- `Finset.StrictBlockLT`: strict elementwise ordering $A < B$ on `Finset ℕ`.
- `Finset.ksEval`: iterated Ketonen–Solovay fundamental-sequence evaluation $\{\alpha\}(X)$.
- `Finset.IsKSLarge`: Ketonen–Solovay $\alpha$-largeness $\{\alpha\}(X) = 0$.
- `Finset.IsKSAtMostLarge`: at-most-$\alpha$-largeness ($X \setminus \{\max X\}$ is $\alpha$-small).
- `Finset.IsKSExactLarge`: exact $\alpha$-largeness.
- `Finset.IsKSLarge.mono_subset`: upward superset closure of $\alpha$-largeness below $\varepsilon_0$.
- `Finset.isKSLarge_add_iff_of_cnfSeparated`: Ketonen–Solovay additive decomposition for $\beta \gg \alpha$.
- `Finset.isKSLarge_omega0_opow_mul_iff`: block characterization of $\omega^n \cdot k$-largeness.
- `Finset.exists_omega0_opow_domination_of_primrec`: Ketonen–Solovay domination of primitive recursive functions by $\omega^n$-largeness.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kotlarski 2019](https://doi.org/10.1007/978-3-030-28921-8), *A Model-Theoretic Approach to Proof Theory*; [Ketonen & Solovay 1981](https://doi.org/10.2307/2006985), *Rapidly Growing Ramsey Functions*


### Recursive Cantor Normal Form Pseudo-Norm and Ketonen–Solovay Stepping Relation

`PaperLib.SetTheory.Ordinal.KetonenSolovayStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/KetonenSolovayStep.lean) · 29 public theorems · 2 definitions · 1,432 lines

Flags: 1 formalization caveat

This module develops the recursive Cantor normal form pseudo-norm and the Ketonen–Solovay stepping preorder on ordinals below $\varepsilon_0$:

1. **Fundamental sequence positivity, monotonicity, and natural-sum splitting**: `Ordinal.ksFundSeq_pos`, `Ordinal.ksFundSeq_strictMono_of_isSuccLimit`, `Ordinal.exists_split_nadd`, and `Ordinal.ksFundSeq_nadd_le_ksFundSeq`.
2. **Bigorajska–Kotlarski recursive Cantor normal form pseudo-norm**: `Ordinal.ksPsn` ($\mathrm{psn}(\alpha)$), its evaluation laws on finite ordinals, $\omega$-powers, and Hessenberg natural sums, the Bigorajska–Kotlarski lower bound (`Ordinal.le_ksFundSeq_of_ksPsn_lt`), and sharp one-step bounds (`Ordinal.ksPsn_ksFundSeq_le`, `Ordinal.ksPsn_sub_one_le_ksPsn_ksFundSeq`).
3. **Ketonen–Solovay stepping relation**: `Ordinal.KSStep` ($\beta \Rightarrow_x \alpha$), order properties, Kotlarski's pseudo-norm criterion (`Ordinal.ksStep_of_le_of_ksPsn_lt`), Ketonen and Solovay's five stepping laws (`Ordinal.KSStep.add_left`, `Ordinal.KSStep.omega0_opow_mul`, `Ordinal.KSStep.omega0_opow`, `Ordinal.KSStep.succ_step`, `Ordinal.KSStep.ksFundSeq_of_lt`), and step-index monotonicity (`Ordinal.KSStep.mono_index`).

**Main declarations**

- `Ordinal.ksPsn`: recursive base-$\omega$ Cantor normal form pseudo-norm $\mathrm{psn}(\alpha)$.
- `Ordinal.le_ksFundSeq_of_ksPsn_lt`: Bigorajska–Kotlarski lower bound $\mathrm{psn}(\alpha) < x \implies \alpha \le \{\beta\}(x)$ for $\alpha < \beta < \varepsilon_0$.
- `Ordinal.ksPsn_ksFundSeq_le`, `Ordinal.ksPsn_sub_one_le_ksPsn_ksFundSeq`: sharp one-step pseudo-norm bounds along $\{\alpha\}(x)$.
- `Ordinal.KSStep`: Ketonen–Solovay stepping relation $\beta \Rightarrow_x \alpha$.
- `Ordinal.ksStep_of_le_of_ksPsn_lt`: Kotlarski's criterion $\alpha \le \beta < \varepsilon_0 \land \mathrm{psn}(\alpha) < x \implies \beta \Rightarrow_x \alpha$.
- `Ordinal.KSStep.mono_index`: step-index monotonicity $1 \le x \le y \land \beta \Rightarrow_x \alpha \implies \beta \Rightarrow_y \alpha$.

**Sources**: [Kotlarski 2019](https://doi.org/10.1007/978-3-030-28921-8), *A Model-Theoretic Approach to Proof Theory*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Bigorajska & Kotlarski 1999](https://doi.org/10.4064/fm-160-1-27-37), *A partition theorem for α-large sets*; [Bigorajska & Kotlarski 2007](https://doi.org/10.1016/j.apal.2006.04.004), *More on lower bounds for partitioning α-large sets*; [Ketonen & Solovay 1981](https://doi.org/10.2307/2006985), *Rapidly Growing Ramsey Functions*


### Sequence Trees and the Kleene–Brouwer Linear Order

`PaperLib.SetTheory.Ordinal.KleeneBrouwer.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/KleeneBrouwer/Basic.lean) · 80 public theorems · 10 definitions · 727 lines

This module formalizes prefix-closed sequence trees `List.IsSeqTree` and infinite branches `List.HasInfiniteBranch` over an alphabet `α`, and defines the strict and weak Kleene–Brouwer orderings `List.kleeneBrouwerLT` and `List.kleeneBrouwerLE` on `List α` together with the linear-ordered wrapper type `List.KleeneBrouwer α` (with top element `[]` and no bottom over any nonempty alphabet).

**Main declarations**

- `List.take_ofFn_of_le`: truncation identity for initial prefixes `List.ofFn` of `ℕ`-indexed sequences.
- `List.IsSeqTree`, `List.HasInfiniteBranch`, `List.IsSeqTree.inter`, `List.IsSeqTree.union`, `List.isSeqTree_iff_nil_mem_and_append_singleton`, `List.HasInfiniteBranch.mono`, `List.HasInfiniteBranch.nil_mem`: prefix-closed sequence trees on `Set (List α)`, closure and one-step characterizations, infinite branches `ℕ → α`, and nontrivial witnesses.
- `List.kleeneBrouwerLT`, `List.kleeneBrouwerLE`, `List.KleeneBrouwer`, `List.KleeneBrouwer.instLinearOrder`, `List.KleeneBrouwer.instOrderTop`, `List.KleeneBrouwer.instNoBotOrder`, `List.KleeneBrouwer.wellFoundedOn_iff_wellFoundedOn_kleeneBrouwerLT`: the decidable Kleene–Brouwer linear ordering on finite sequences `List α`, prefix-comparison laws, and its dedicated wrapper type `List.KleeneBrouwer α`.

**Sources**: [Simpson 2009](https://doi.org/10.1017/cbo9780511581007), *Subsystems of Second Order Arithmetic*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Kleene 1955](https://doi.org/10.2307/2372632), *On the Forms of the Predicates in the Theory of Constructive Ordinals (Second Paper)*


### The Kleene–Brouwer Theorem and Unsecured Sequence Trees

`PaperLib.SetTheory.Ordinal.KleeneBrouwer.WellFounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/KleeneBrouwer/WellFounded.lean) · 22 public theorems · 2 definitions · 336 lines

This module builds on `PaperLib.SetTheory.Ordinal.KleeneBrouwer.Basic` to introduce the localized subtree Kleene–Brouwer relation `List.kleeneBrouwerRelAt`, prove the **Kleene–Brouwer Theorem** (`List.wellFoundedOn_kleeneBrouwerLT_iff_not_hasInfiniteBranch`, `List.KleeneBrouwer.wellFoundedOn_iff_not_hasInfiniteBranch`) over any well-ordered alphabet `α` together with sharpness of `List.IsSeqTree`, and establish **Simpson's Unsecured Sequence Tree Theorem** (`List.forall_exists_prefix_iff_wellFoundedOn_unsecuredSeqTree`, `List.KleeneBrouwer.forall_exists_prefix_iff_wellFoundedOn_unsecuredSeqTree`).

**Main declarations**

- `List.kleeneBrouwerRelAt`, `List.acc_kleeneBrouwerRelAt_of_acc_nil`, `List.acc_kleeneBrouwerRelAt_nil_of_forall_append_singleton`, `List.IsSeqTree.exists_append_singleton_not_acc_kleeneBrouwerRelAt`, `List.wellFounded_kleeneBrouwerRelAt_iff_acc_nil`, `List.wellFounded_kleeneBrouwerRelAt_iff`, `List.wellFounded_kleeneBrouwerRelAt_nil_iff`: localized subtree Kleene–Brouwer relation and its accessibility and well-foundedness characterizations.
- `List.wellFoundedOn_kleeneBrouwerLT_iff_not_hasInfiniteBranch`, `List.KleeneBrouwer.wellFoundedOn_iff_not_hasInfiniteBranch`, `List.exists_not_hasInfiniteBranch_and_not_wellFoundedOn_kleeneBrouwerLT`: the Kleene–Brouwer Theorem over a well-ordered alphabet `α` and sharpness of prefix-closure.
- `List.unsecuredSeqTree`, `List.forall_exists_prefix_iff_wellFoundedOn_unsecuredSeqTree`, `List.KleeneBrouwer.forall_exists_prefix_iff_wellFoundedOn_unsecuredSeqTree`: unsecured sequence trees and Simpson's well-foundedness characterization of $\Pi^1_1$ bar assertions.

**Sources**: [Simpson 2009](https://doi.org/10.1017/cbo9780511581007), *Subsystems of Second Order Arithmetic*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Kleene 1955](https://doi.org/10.2307/2372632), *On the Forms of the Predicates in the Theory of Constructive Ordinals (Second Paper)*


### Removing Limit Positions from Well-Ordered Sets and Enumerator Shift Bounds

`PaperLib.SetTheory.Ordinal.LimitRemoval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/LimitRemoval.lean) · 36 public theorems · 6 definitions · 639 lines

This module develops order-type dichotomies and enumerator shift bounds in `namespace Ordinal` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) when removing limit or prelimit positions from well-ordered sets:

1. **Ordinal positions of prelimit and limit elements**: We relate `Order.IsSuccPrelimit` (elements without an immediate predecessor, corresponding to ordinal rank $0$ or a nonzero limit ordinal) and `Order.IsSuccLimit` (non-minimal elements without an immediate predecessor, corresponding to nonzero limit ordinal ranks) on any well-ordered type `[LinearOrder α] [WellFoundedLT α]` directly to `Ordinal.typein`.
2. **Removing prelimit and limit positions**: On subsets `S : Set X` of a well-ordered linear order, we prove exact order-type dichotomies: `typeLT S = typeLT S'` when `typeLT S` is a limit ordinal and `typeLT S = typeLT S' + 1` otherwise (unconditionally on `S.Nonempty` for `Ordinal.removePrelimits`, and for infinite `ω ≤ typeLT S` alongside the finite invariance law `typeLT S < ω → removeLimits S = S` for `Ordinal.removeLimits`).
3. **Enumerator shift bounds**: We evaluate `Ordinal.enumOrd` on successor and non-limit ordinals, establish shift bounds under removing finite sets (`enumOrd (U \ F) α ≤ enumOrd U (α + F.card)`), deduce `enumOrd S α < α + ω` whenever `S` contains all successor ordinals outside a finite set, and show that strictly monotone maps commute with `enumOrd`.

**Main definitions**

- `Ordinal.removePrelimits`: subset of `S : Set X` retaining elements without prelimit rank (elements covering an immediate predecessor in `S`).
- `Ordinal.removeLimits`: subset of `S : Set X` retaining elements without nonzero limit rank (the minimum element, when present, and all successor elements of `S`).

**Main results**

- `Ordinal.typein_eq_zero_iff_isMin`, `Ordinal.isSuccPrelimit_typein_iff`, `Ordinal.isSuccLimit_typein_iff`: equivalence between minimal, prelimit, and limit ordinal ranks and order-theoretic minimal, prelimit, and limit elements in a well-order.
- `Ordinal.typeLT_removePrelimits_dichotomy`, `Ordinal.removeLimits_eq_self_of_lt_omega0`, `Ordinal.typeLT_removeLimits_dichotomy`: exact order-type laws for `Ordinal.removePrelimits` and `Ordinal.removeLimits`.
- `Ordinal.enumOrd_not_isSuccPrelimit`, `Ordinal.enumOrd_not_isSuccLimit`, `Ordinal.enumOrd_diff_singleton_le_add_one`, `Ordinal.enumOrd_diff_finset_le_add_card`, `Ordinal.enumOrd_lt_add_omega0_of_not_isSuccPrelimit_diff_subset`, `Ordinal.enumOrd_image_of_strictMono`: enumerator formulas and shift bounds.

**Sources**: Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Finite-Arity Multivariate Veblen Hierarchy

`PaperLib.SetTheory.Ordinal.MultivariateVeblen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/MultivariateVeblen.lean) · 44 public theorems · 2 definitions · 1,032 lines

Flags: 1 formalization caveat

This module develops the finite-arity (multivariate) Veblen hierarchy in `namespace Ordinal` under standard Lean axioms:

1. **Multivariate Veblen normal families and tuple evaluation**: We define the $(n + 1)$-ary Veblen normal function family `Ordinal.mvVeblenFam` associated to a prefix tuple `init : Fin n → Ordinal.{u}` by well-founded recursion on `Lex (Fin n → Ordinal)` via `Ordinal.derivFamily`, together with the finite-arity Veblen function `Ordinal.mvVeblen : ∀ {n : ℕ}, (Fin n → Ordinal.{u}) → Ordinal.{u}` (`mvVeblen ![] = 1`, and `mvVeblen v = mvVeblenFam (Fin.init v) (v (Fin.last m))` on `(m + 1)`-tuples).
2. **Normality, fixed-point derivative laws, and principal properties**: We prove that every `mvVeblenFam init` (and every slice `γ ↦ mvVeblenFam (update p m γ) 0` when `p` vanishes on coordinates `≥ m`) is a normal ordinal function, establish the unified `derivFamily` formula (`Ordinal.mvVeblenFam_eq_derivFamily`) and range characterization (`Ordinal.mem_range_mvVeblenFam`), prove the last-coordinate successor derivative identity (`Ordinal.mvVeblenFam_update_last_add_one`), and show that every value `mvVeblen v` is a power of $\omega$ and additively indecomposable.
3. **Low-arity specializations and leading-zero invariance**: We prove `mvVeblen ![a] = ω ^ a`, `mvVeblen ![a, b] = veblen a b`, leading-zero invariance (`mvVeblen (Fin.cons 0 v) = mvVeblen v` and `mvVeblen_append_zero`), and the ternary Feferman–Schütte specialization `mvVeblen ![1, 0, o] = Γ_ o` (`mvVeblen ![1, 0, 0] = Γ₀`).

**Main declarations**

- `Ordinal.mvVeblenFam`, `Ordinal.mvVeblen`: finite-arity Veblen normal function families and finite-arity Veblen function on `Fin n → Ordinal`.
- `Ordinal.mvVeblenFam_eq_derivFamily`, `Ordinal.mem_range_mvVeblenFam`, `Ordinal.mvVeblenFam_update_last_add_one`: unified fixed-point derivative and range formulas.
- `Ordinal.isNormal_mvVeblenFam`, `Ordinal.isNormal_mvVeblenFam_update_zero`, `Ordinal.mvVeblen_mem_range_opow`, `Ordinal.isPrincipal_add_mvVeblen`: normality, $\omega$-power range membership, and additive indecomposability.
- `Ordinal.mvVeblen_singleton`, `Ordinal.mvVeblen_pair`, `Ordinal.mvVeblen_cons_zero`, `Ordinal.mvVeblen_append_zero`, `Ordinal.mvVeblen_one_zero_apply`, `Ordinal.mvVeblen_one_zero_zero`: low-arity specializations and leading-zero invariance.

**Sources**: [Pohlers 2008](https://doi.org/10.1007/978-3-540-69319-2), *Proof Theory: The First Step into Impredicativity*; [Schütte 1977](https://doi.org/10.1007/978-3-642-66473-1), *Proof Theory*; [Veblen 1908](https://doi.org/10.1090/s0002-9947-1908-1500814-9), *Continuous Increasing Functions of Finite and Transfinite Ordinals*; [Miller 1976](https://doi.org/10.1017/s0022481200051501), *Normal functions and constructive ordinal notations*


### Normal Functions on Initial Ordinal Segments

`PaperLib.SetTheory.Ordinal.NormalSegment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/NormalSegment.lean) · 48 public theorems · 6 definitions · 1,139 lines

Flags: 2 formalization caveats

This module develops Veblen's theory of normal functions defined on an initial segment `[1, κ)` of the ordinals (`Ordinal.IsNormalOn`), together with fixed-point derivatives (`Ordinal.segDeriv`), club-set enumerations (`Ordinal.segEnum`), and common-value intersections (`Ordinal.segInter`) for hierarchies below a regular uncountable initial ordinal `κ = c.ord`, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Ordinal.IsNormalOn`: normality of `f : Ordinal → Ordinal` on the segment `Set.Ico 1 κ`.
- `Ordinal.segVal`: value set `f '' Set.Ico 1 κ` on the segment `[1, κ)`.
- `Ordinal.segExtend`: extension of `f` to `Ordinal → Ordinal` fixing `0` and `[κ, ∞)`.
- `Ordinal.segDeriv`: fixed-point derivative enumerating fixed points of `f` in `[1, κ)`.
- `Ordinal.segEnum`: normal enumerator of a closed unbounded subset of `[1, κ)`.
- `Ordinal.segInter`: normal enumerator of a common-value intersection of normal functions.

**Main results**

- `Ordinal.IsNormalOn.le_apply`, `Ordinal.IsNormalOn.sub_le_sub`, `Ordinal.IsNormalOn.apply_iSup_of_isSuccLimit`, `Ordinal.IsNormalOn.comp`, `Ordinal.IsNormalOn.ext_of_segVal_eq`: basic monotonicity, difference bounds, limit continuity, composition, and value-set extensionality on `[1, κ)`.
- `Ordinal.IsNormalOn.isNormal_segExtend`, `Ordinal.IsNormalOn.isNormalOn_segDeriv`, `Ordinal.IsNormalOn.mem_segVal_segDeriv_iff`, `Ordinal.IsNormalOn.segDeriv_one_eq_iSup`, `Ordinal.IsNormalOn.segDeriv_add_one_eq_iSup`: global extension and fixed-point derivative theory on `[1, c.ord)` for regular uncountable `c`.
- `Ordinal.isNormalOn_segEnum`, `Ordinal.isNormalOn_segInter`, `Ordinal.segInter_one_eq_iSup`, `Ordinal.segInter_add_one_eq_iSup`: club enumerations and common-value intersections of `< c` normal functions on `[1, c.ord)`.
- `Ordinal.isNormalOn_diag_one`, `Ordinal.not_isNormalOn_diag_of_one_lt`: diagonalization of a `c.ord`-length hierarchy of normal functions on `[1, c.ord)`.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Veblen 1908](https://doi.org/10.1090/s0002-9947-1908-1500814-9), *Continuous Increasing Functions of Finite and Transfinite Ordinals*


### Normal Ordinal Segment Collapses and Fixed-Point Limit Closure

`PaperLib.SetTheory.Ordinal.NormalSegmentCollapse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/NormalSegmentCollapse.lean) · 15 public theorems · 1 definitions · 514 lines

Flags: 1 formalization caveat

This module develops Mostowski collapses and fixed-point limit closure for normal functions on initial ordinal segments (`Ordinal.IsNormalOn`, `Ordinal.segExtend`, `Ordinal.segDeriv`, `Ordinal.segEnum`, `Ordinal.segInter`), unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Normal segment range collapses**: for any `Ordinal.IsNormalOn κ f` (on `Set.Iio δ` with `δ ≤ κ` and `1 < δ → f 0 < f 1`, unconditionally via `Ordinal.segExtend κ f`, and on `Set.Ico 1 δ` for `ω ≤ δ`), collapsing the image under `<` recovers the von Neumann ordinal `δ.toZFSet`, with `f⁻¹` acting as the order-collapse isomorphism (`isNormalOnIioRelIsoImage`, `isNormalOn_range_mostowskiCollapse_eq_segment`, `isNormalOn_segVal_mostowskiCollapse_eq_ord`, `isNormalOn_segEnum_mostowskiCollapse_eq_ord`).
2. **Fixed-point limit closure and derivative collapses**: bounded-supremum and strictly ascending supremum closure of fixed points (`isNormalOn_fixedPoint_limitClosure`, `isNormalOn_fixedPoint_iSup_of_strictMono`), orbit convergence (`isNormalOn_fixedPoint_iterate_limit`), Mostowski collapse of derivative value sets (`isNormalOn_segDeriv_mostowskiCollapse_eq_ord`), and common-value intersections (`isNormalOn_segInter_fixedPoint_limitClosure`).

**Main definitions**

- `PaperLib.SetTheory.Ordinal.isNormalOnIioRelIsoImage`: order-collapse isomorphism `f⁻¹` from `(f '' Set.Iio δ, <)` onto `(Set.Iio δ, <)` for `Ordinal.IsNormalOn κ f`.

**Main results**

- `PaperLib.SetTheory.Ordinal.strictMonoOn_Iio_of_isNormalOn`, `PaperLib.SetTheory.Ordinal.isNormalOnIioRelIsoImage_symm_apply`, `PaperLib.SetTheory.Ordinal.isNormalOnIioRelIsoImage_apply`, `PaperLib.SetTheory.Ordinal.isNormalOn_range_mostowskiCollapse_eq_segment`, `PaperLib.SetTheory.Ordinal.isNormalOn_range_mostowskiCollapse_inv_apply`, `PaperLib.SetTheory.Ordinal.isNormalOn_segExtend_range_mostowskiCollapse_eq_segment`, `PaperLib.SetTheory.Ordinal.isNormalOn_Ico_range_mostowskiCollapse_eq_sub`, `PaperLib.SetTheory.Ordinal.isNormalOn_Ico_range_mostowskiCollapse_eq_segment`, `PaperLib.SetTheory.Ordinal.isNormalOn_segVal_mostowskiCollapse_eq_ord`, `PaperLib.SetTheory.Ordinal.isNormalOn_segEnum_mostowskiCollapse_eq_ord`.
- `PaperLib.SetTheory.Ordinal.isNormalOn_fixedPoint_limitClosure`, `PaperLib.SetTheory.Ordinal.isNormalOn_fixedPoint_iSup_of_strictMono`, `PaperLib.SetTheory.Ordinal.isNormalOn_fixedPoint_iterate_limit`, `PaperLib.SetTheory.Ordinal.isNormalOn_segDeriv_mostowskiCollapse_eq_ord`, `PaperLib.SetTheory.Ordinal.isNormalOn_segInter_fixedPoint_limitClosure`.

**Literature-linked results**

- *theorem, close match* — Mostowski collapses of normal-segment images, shifted intervals, club enumerators, fixed-point limit closure, and Veblen segment derivatives onto von Neumann ordinals. (15 declarations; Veblen 1908; Mostowski 1949; Miller 1976; Jech 2003)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kanamori 1997](https://doi.org/10.1007/978-3-662-13167-1), *The Higher Infinite*; [Mostowski 1949](https://doi.org/10.4064/fm-36-1-143-164), *An undecidable arithmetical statement*; [Veblen 1908](https://doi.org/10.1090/s0002-9947-1908-1500814-9), *Continuous Increasing Functions of Finite and Transfinite Ordinals*; [Miller 1976](https://doi.org/10.1017/s0022481200051501), *Normal functions and constructive ordinal notations*


### Ordinal Partition Calculus, Strong Order Types, and Indecomposable Decompositions

`PaperLib.SetTheory.Ordinal.PartitionCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/PartitionCalculus.lean) · 37 public theorems · 3 definitions · 902 lines

This module develops the ordinal partition calculus on canonical `Ordinal.{u}` and well-ordered carrier types (`Ordinal.ToType`, arbitrary `[LinearOrder X] [WellFoundedLT X]`):

1. **Ordinal partition relations**: `Ordinal.PartitionArrow α targets n` ($\alpha \longrightarrow (\beta_0, \ldots, \beta_{k-1})^n$) and its binary specialization `Ordinal.PartitionArrow₂ α β γ` ($\alpha \longrightarrow (\beta, \gamma)^2$), together with order-isomorphism invariance across arbitrary well-ordered types of order type $\alpha$, `≤`-target characterizations, monotonicity, color symmetry, and boundary laws.
2. **Classical ordinal partition theorems**: the infinite Ramsey arrow $\omega \longrightarrow (\omega, \omega)^2$, trivial pairs $\alpha \longrightarrow (\alpha, 2)^2$, the Sierpiński–Erdős cardinal obstruction $\alpha \not\longrightarrow (|\alpha| + 1, \omega)^2$, and the decomposability obstruction $\neg \mathrm{IsPrincipal}\ (\cdot + \cdot)\ \alpha \implies \alpha \not\longrightarrow (\alpha, 3)^2$.
3. **Order-type decompositions and strongness**: concatenated unions `Ordinal.typeLT_union_of_forall_lt`, additively indecomposable tail extraction (`Ordinal.IsPrincipal.exists_subset_typeLT_eq_and_forall_lt`), and the Cantor-normal-form strong-order-type decomposition (`Ordinal.exists_list_isPrincipal_add_orderType`).

**Main declarations**

- `Ordinal.PartitionArrow`, `Ordinal.partitionArrow_def`, `Ordinal.partitionArrow_iff`, `Ordinal.partitionArrow_iff_le`, `Ordinal.partitionArrow_iff_wellOrder`, `Ordinal.PartitionArrow.mono_left`, `Ordinal.PartitionArrow.mono_right`.
- `Ordinal.PartitionArrow₂`, `Ordinal.partitionArrow₂_def`, `Ordinal.partitionArrow₂_iff`, `Ordinal.partitionArrow₂_iff_le`, `Ordinal.partitionArrow₂_iff_wellOrder`, `Ordinal.PartitionArrow₂.symm`, `Ordinal.partitionArrow₂_comm`, `Ordinal.PartitionArrow₂.mono_left`, `Ordinal.PartitionArrow₂.mono_right`, `Ordinal.PartitionArrow₂.mono_left_target`, `Ordinal.PartitionArrow₂.mono_right_target`.
- `Ordinal.partitionArrow_omega0`, `Ordinal.partitionArrow₂_omega0_omega0`, `Ordinal.partitionArrow₂_self_two`, `Ordinal.partitionArrow₂_two_self`, `Ordinal.not_partitionArrow₂_card_succ_omega0`, `Ordinal.not_partitionArrow₂_self_three_of_not_isPrincipal_add`.
- `Ordinal.IsPrincipal.exists_subset_typeLT_eq_and_forall_lt`, `Ordinal.exists_list_isPrincipal_add_orderType`.

**Sources**: [Erdős, Hajnal, Máté & Rado 1984](https://doi.org/10.1016/s0049-237x(08)x7083-1), *Combinatorial Set Theory: Partition Relations for Cardinals*; Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Erdős & Rado 1956](https://doi.org/10.1090/s0002-9904-1956-10036-0), *A partition calculus in set theory*; [Ramsey 1930](https://doi.org/10.1112/plms/s2-30.1.264), *On a Problem of Formal Logic*


### Ordinal Ranks of Well-Founded Preorders and Ordinal Initial Segments

`PaperLib.SetTheory.Ordinal.PosetRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/PosetRank.lean) · 59 public theorems · 2 definitions · 747 lines

This module formalizes the ordinal rank function on a well-founded preorder (and partial order), the ordinal rank of the order itself, its monotonicity, initial-segment surjectivity, and functorial comparison properties, explicit rank computations for well-ordered types, ordinals, and finite preorders, countability of ordinal initial segments below $\omega^n$, $\omega^2$, and $\omega^\omega$, and universe-lift and $\omega_1$-boundedness bridges to `TauCeti.Ordinal.lift_iSup`, `TauCeti.BoundedRankOn`, and `TauCeti.UnboundedRankOn`.

**Main declarations**

- `Order.posetRank`: the ordinal rank $\mathrm{rank}(A, \le) = \bigsqcup_{a \in A} (\mathrm{rank}_{(A, \le)}(a) + 1)$ of a well-founded preorder, defined on top of Mathlib's `WellFounded.rank`.
- `Order.rank_lt_posetRank`, `Order.exists_lt_rank_eq`, `Order.mem_range_rank_iff`, `Order.range_rank`, `Order.rankIio`, `Order.instCountableIioPosetRank`: monotonicity, upper bound, and surjectivity of `WellFounded.rank (· < ·)` onto the ordinal initial segment `Set.Iio (Order.posetRank A)`, and countability of the initial segment for countable well-founded preorders.
- `Order.rank_le_of_strictMono`, `Order.posetRank_le_of_strictMono`, `Order.rank_initialSeg`, `Order.posetRank_le_of_initialSeg`, `OrderIso.rank_apply`, `Order.posetRank_eq_of_orderIso`, `Order.posetRank_eq_add_one_of_isTop`, `Order.posetRank_eq_rank_top_add_one`: rank inequalities and invariances under strictly monotone maps, initial segments, order isomorphisms, and top elements.
- `Order.posetRank_eq_type`, `Order.rank_Iio_ordinal`, `Order.posetRank_Iio_ordinal`, `Order.rank_toType_ordinal`, `Order.posetRank_toType_ordinal`, `Order.rank_fin`, `Order.posetRank_fin`, `Order.rank_nat`, `Order.posetRank_nat`, `Order.posetRank_lt_omega0_of_finite`: explicit ordinal ranks of well-ordered types, ordinals, finite linear orders, $\mathbb{N}$, and finite well-founded preorders.
- `Ordinal.countable_Iio_omega0_opow_nat`, `Ordinal.instCountableIioOmega0Sq`, `Ordinal.instCountableIioOmega0Opow`: countability of the ordinal initial segments $[0, \omega^n)$, $[0, \omega^2)$, and $[0, \omega^\omega)$.
- `Ordinal.lift_sSup`, `Order.lift_posetRank`, `Order.lift_posetRank_add_one`, `Order.rank_orderIso_lift`, `Order.posetRank_orderIso_lift`, `Order.rank_ulift`, `Order.posetRank_ulift`, `Order.boundedRankOn_rank_univ_iff`, `Order.unboundedRankOn_rank_univ_iff`, `Order.posetRank_lt_omega_one_of_countable`, `Order.boundedRankOn_rank_univ_of_countable`: commutation of `Ordinal.lift` with bounded `sSup`, element ranks, and `Order.posetRank` across universe-lifted copies (`ULift`) via `TauCeti.Ordinal.lift_iSup`, and characterizations of `TauCeti.BoundedRankOn` and `TauCeti.UnboundedRankOn` on `Set.univ` against $\omega_1$.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### $\omega$-Indexed Ordinal Series, Subset-Supremum Closure, and Sierpiński's Theorem

`PaperLib.SetTheory.Ordinal.RearrangementSums` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/RearrangementSums.lean) · 18 public theorems · 2 definitions · 637 lines

This module develops the theory of $\mathbb{N}$-indexed and `Fin`-indexed ordinal series, proves the countable closure of subset suprema `{ sSup X | X ⊆ C }` on `Ordinal` for any countable set `C`, establishes Wacław Sierpiński's rearrangement theorem (1949) that the set of all bijective rearrangement sums $\bigl\{\sum_{n \in \mathbb{N}} \alpha_{\varphi(n)} \;\big|\; \varphi : \mathbb{N} \to \mathbb{N} \text{ bijective}\bigr\}$ of an $\omega$-series of ordinals is always finite, and proves sharpness when `Bijective` is relaxed to `Injective`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.Ordinal.iSum_fin_zero`, `PaperLib.Ordinal.iSum_fin_succ`, `PaperLib.Ordinal.iSum_fin_cons`, `PaperLib.Ordinal.iSum_fin_eq_foldr_ofFn`, `PaperLib.Ordinal.iSum_fin_le_iSum_nat`: finite partial sums over `Fin n` and `List.foldr` evaluation.
- `PaperLib.Ordinal.iSum_nat_eq_iSup`, `PaperLib.Ordinal.iSum_nat_split`, `PaperLib.Ordinal.iSum_nat_succ`, `PaperLib.Ordinal.iSum_nat_tail_antitone`, `PaperLib.Ordinal.iSum_nat_le_of_strictMono`, `PaperLib.Ordinal.iSum_nat_le_iSum_nat_of_frequently_le`, `PaperLib.Ordinal.iSum_nat_le_of_isPrincipal_add`, `PaperLib.Ordinal.mul_omega0_le_iSum_nat`: partial-sum supremum, splitting, frequency domination, and additively principal bounds for $\mathbb{N}$-indexed ordinal series.
- `PaperLib.Ordinal.countable_sSup_subsets`: for any countable set `C : Set Ordinal.{u}`, the set of subset suprema `{ θ | ∃ X ⊆ C, θ = sSup X }` is countable.
- `PaperLib.Ordinal.finite_iSum_bijective_nat`, `PaperLib.Ordinal.finite_iSum_perm_nat`, `PaperLib.Ordinal.finite_sumIio_omega0_bijective`: Sierpiński's theorem (1949) on finiteness of the set of bijective rearrangement sums of an $\omega$-series of ordinals.
- `PaperLib.Ordinal.infinite_iSum_injective_nat_parity`: sharpness example showing that injective rearrangement sums of an $\omega$-series of ordinals can be infinite.

**Sources**: Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Sierpiński 1949](https://doi.org/10.4064/fm-36-1-248-253), *Sur les séries infinies de nombres ordinaux*


### Relativized Veblen Hierarchies and Strongly Critical Ordinals

`PaperLib.SetTheory.Ordinal.RelativizedVeblen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/RelativizedVeblen.lean) · 38 public theorems · 2 definitions · 351 lines

This module develops the relativized strongly critical gamma function `PaperLib.Ordinal.gammaWith` enumerating the fixed points of `o ↦ Ordinal.veblenWith f o 0` for an ordinal function `f : Ordinal → Ordinal`, establishes its normality, strict monotonicity, and fixed-point laws, introduces Veblen-closed ordinals `PaperLib.Ordinal.IsVeblenWithClosed`, and proves the three-way equivalence characterizing Veblen-closed ordinals as the fixed points of `Ordinal.veblenWith f · 0` and as the range of `PaperLib.Ordinal.gammaWith f` (`PaperLib.Ordinal.isVeblenWithClosed_tfae`), specializing to the Feferman–Schütte function `Ordinal.gamma`, all unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Ordinal.gammaWith`: relativized strongly critical gamma function `Ordinal.deriv (Ordinal.veblenWith f · 0)`.
- `PaperLib.Ordinal.IsVeblenWithClosed`: closure of a positive ordinal $\gamma > 0$ under binary `Ordinal.veblenWith f`.

**Main results**

- `PaperLib.Ordinal.isNormal_gammaWith`, `PaperLib.Ordinal.strictMono_gammaWith`, `PaperLib.Ordinal.mem_range_gammaWith`, `PaperLib.Ordinal.veblenWith_gammaWith_zero`, `PaperLib.Ordinal.apply_gammaWith_eq`: normality, strict monotonicity, and fixed-point enumeration laws of `PaperLib.Ordinal.gammaWith`.
- `PaperLib.Ordinal.isVeblenWithClosed_iff_veblenWith_zero_eq`, `PaperLib.Ordinal.isVeblenWithClosed_iff_mem_range_gammaWith`, `PaperLib.Ordinal.isVeblenWithClosed_tfae`: characterization of ordinals closed under `Ordinal.veblenWith f`.
- `PaperLib.Ordinal.veblen_lt_gamma`, `PaperLib.Ordinal.mem_range_gamma_iff_isVeblenWithClosed`: specialization to the Feferman–Schütte gamma hierarchy `Ordinal.gamma`.

**Sources**: [Schütte 1977](https://doi.org/10.1007/978-3-642-66473-1), *Proof Theory*; [Pohlers 2008](https://doi.org/10.1007/978-3-540-69319-2), *Proof Theory: The First Step into Impredicativity*; [Feferman 1964](https://doi.org/10.2307/2269764), *Systems of predicative analysis*


### Schreier Families, End-Extension Ranks, and Cantor-Space Compactness

`PaperLib.SetTheory.Ordinal.SchreierFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/SchreierFamily.lean) · 70 public theorems · 13 definitions · 1,257 lines

Flags: 2 formalization caveats

This module develops the transfinite hierarchy of Schreier families $\mathcal{S}_\alpha$ ($\alpha < \omega_1$) on `Finset ℕ`, their hereditary property, compactness in the Cantor space `ℕ → Bool`, and the exact ordinal rank computation $\mathrm{rk}(\mathcal{S}_\alpha, \prec^\star) = \omega^\alpha + 1$. All constructions and results are established under standard Lean axioms.

**Main definitions**

- `Finset.NatLeFinset`, `Finset.StrictBefore`, `Finset.IsEndExt`, `Finset.EndExtRel`, `Finset.endExtRank`: threshold $n \le A$, block-precedence $A < B$, one-step strict end-extension $A \prec^\star B$, restricted relation, and ordinal rank.
- `Ordinal.fundamentalSeq`: fundamental sequences for countable limit ordinals `< ω₁`.
- `Ordinal.schreierFamily`: transfinite Alspach–Argyros Schreier hierarchy $\mathcal{S}_\alpha$ on `Finset ℕ`.
- `Finset.toCantor`: characteristic indicator embedding of `Finset ℕ` into `ℕ → Bool`.

**Main results**

- `Ordinal.strictMono_fundamentalSeq`, `Ordinal.fundamentalSeq_lt`, `Ordinal.iSup_fundamentalSeq`: strict monotonicity, bound, and cofinality of `Ordinal.fundamentalSeq`.
- `Ordinal.schreierFamily_zero`, `Ordinal.schreierFamily_add_one`, `Ordinal.schreierFamily_succ`, `Ordinal.schreierFamily_limit`, `Ordinal.empty_mem_schreierFamily`, `Ordinal.singleton_mem_schreierFamily`, `Ordinal.schreierFamily_hereditary`, `Ordinal.mem_schreierFamily_one_iff`: recursion equations, closure/hereditary properties, and $\mathcal{S}_1$ characterization.
- `Ordinal.wellFounded_endExtRel_schreierFamily`, `Ordinal.rank_empty_schreierFamily`, `Ordinal.endExtRank_schreierFamily`, `Ordinal.endExtRank_schreierFamily_zero`, `Ordinal.endExtRank_schreierFamily_one`: well-foundedness and exact rank $\omega^\alpha + 1$.
- `Finset.isClosed_image_toCantor_of_hereditary`, `Finset.isCompact_image_toCantor_of_hereditary`, `Ordinal.isClosed_image_toCantor_schreierFamily`, `Ordinal.isCompact_image_toCantor_schreierFamily`: closedness and compactness in `ℕ → Bool`.
- `Ordinal.mem_schreierFamily_one_234`, `Ordinal.notMem_schreierFamily_one_123`: concrete $\mathcal{S}_1$ membership and non-membership witnesses.

**Sources**: [Argyros & Todorčević 2005](https://doi.org/10.1007/3-7643-7360-1), *Ramsey Methods in Analysis*; [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Schreier 1930](https://doi.org/10.4064/sm-2-1-58-62), *Ein Gegenbeispiel zur Theorie der schwachen Konvergenz*; [Alspach & Argyros 1992](https://doi.org/10.48550/arxiv.math/9202204), *Complexity of weakly null sequences*


### Transfinite Ordinal-Indexed Sequences

`PaperLib.SetTheory.Ordinal.Sequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/Sequence.lean) · 96 public theorems · 12 definitions · 982 lines

Flags: 3 formalization caveats

This module develops universe-polymorphic ordinal-indexed sequences `Ordinal.Seq.{u, v} α` over an arbitrary alphabet `α : Type u` with lengths in `Ordinal.{v}`, together with concatenation, initial prefixes and suffixes, block flattening of uniform-length sequence families, transfinite repetition, well-ordering common-prefix splitting, and concrete counterexamples on `Seq ℕ`.

**Main definitions**

- `Ordinal.Seq`: structure packaging an ordinal length `len : Ordinal.{v}` and indexing map `get : ∀ i : Ordinal.{v}, i < len → α`, with `@[ext]` theorem `Ordinal.Seq.ext` and `Inhabited` instance `Ordinal.Seq.instInhabited`.
- `Ordinal.Seq.empty`, `Ordinal.Seq.singleton`, `Ordinal.Seq.ofFn`, `Ordinal.Seq.ofList`, `Ordinal.Seq.append`, `Ordinal.Seq.cons`: core constructors, concatenation, prepending, and finite-list embedding.
- `Ordinal.Seq.take`, `Ordinal.Seq.suffix`: initial-segment truncation and ordinal suffix extraction.
- `Ordinal.Seq.flatten`, `Ordinal.Seq.flattenFn`, `Ordinal.Seq.repeat`: uniform-length block flattening via ordinal Euclidean division (`ξ / γ`, `ξ % γ`) and transfinite repetition.

**Main results**

- `Ordinal.Seq.append_assoc`, `Ordinal.Seq.append_left_cancel`, `Ordinal.Seq.ofList_cons`, `Ordinal.Seq.ofList_append`, `Ordinal.Seq.ofList_inj`: monoid structure, left cancellation, and injective list-embedding homomorphism.
- `Ordinal.Seq.take_append_suffix`, `Ordinal.Seq.suffix_add`, `Ordinal.Seq.suffix_append_left`, `Ordinal.Seq.suffix_append_right`, `Ordinal.Seq.suffix_cons`: prefix–suffix reconstruction and ordinal suffix algebra.
- `Ordinal.Seq.flatten_get_mul_add`, `Ordinal.Seq.cons_flatten`, `Ordinal.Seq.append_flatten`, `Ordinal.Seq.repeat_add`, `Ordinal.Seq.repeat_mul`, `Ordinal.Seq.append_repeat_omega0`: block flattening laws, repetition algebra, and the $\omega$-absorption identity.
- `Ordinal.Seq.exists_common_prefix_split`: well-ordering longest common-prefix decomposition for any two distinct ordinal-indexed sequences.
- `Ordinal.Seq.not_append_right_cancel_nat`, `Ordinal.Seq.append_not_comm_nat`, `Ordinal.Seq.suffix_append_left_not_of_gt_nat`, `Ordinal.Seq.suffix_cons_add_one_ne_nat`: counterexamples for right cancellation, commutativity, and suffix side conditions on `Seq ℕ`.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Transfinite Ordinal Sums over Well-Ordered Index Types

`PaperLib.SetTheory.Ordinal.SeriesSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/SeriesSum.lean) · 41 public theorems · 9 definitions · 845 lines

Flags: 1 formalization caveat

This module develops the general theory of transfinite sums of ordinals $\sum_{i \in \iota} f(i)$ indexed by an arbitrary well-ordered type `ι` via lexicographic dependent sums $\Sigma_\ell i : \iota, f(i)$, together with initial-segment sums $\sum_{i < \lambda} f(i)$ (`Ordinal.sumIio`) and tail sums $\sum_{\gamma \le i < \lambda} f(i)$ (`Ordinal.sumIco`).

**Main declarations**

- `Ordinal.sigmaLex_wf`, `Ordinal.isWellOrderSigmaLex`: well-foundedness of the lexicographic dependent sum of well-ordered types.
- `Ordinal.iSum`, `Ordinal.sumIio`, `Ordinal.sumIco`: transfinite ordinal sum over any well-ordered type `ι`, initial-segment sum $\sum_{i < \lambda} f(i)$, and tail sum $\sum_{\gamma \le i < \lambda} f(i)$.
- `Ordinal.lift_iSum_congr`, `Ordinal.iSum_congr`, `Ordinal.iSum_mono`, `Ordinal.iSum_le_iSum_of_embedding`, `Ordinal.iSum_sumLex`, `Ordinal.iSum_sigmaLex`, `Ordinal.iSum_const`: structural identities for `Ordinal.iSum`.
- `Ordinal.sumIio_zero`, `Ordinal.sumIio_add_one`, `Ordinal.sumIio_limit`, `Ordinal.sumIio_cofinal`, `Ordinal.sumIio_split`, `Ordinal.sumIio_add`, `Ordinal.sumIco_antitone`, `Ordinal.sumIco_eq_sumIio_sub`: recursion, limit continuity, and interval splitting laws.
- `Ordinal.natOrderIsoOmega0ToType`, `Ordinal.sumIio_omega0_eq_lift`, `Ordinal.sumIio_omega0`, `Ordinal.sumIio_omega0_mul_two_eq_lift`, `Ordinal.sumIio_omega0_mul_two`: bridges from `ω` and `ω * 2` ordinal sums to `ℕ`-indexed sums.

**Sources**: Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Tuple Comparison for Multivariate Veblen Functions and the Small Veblen Ordinal

`PaperLib.SetTheory.Ordinal.SmallVeblen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/SmallVeblen.lean) · 31 public theorems · 2 definitions · 965 lines

This module establishes the minimal-$\omega^\gamma$ characterization, complete tuple comparison criteria, cardinality bounds, and closure theory of the finite-arity Veblen hierarchy and the small Veblen ordinal in `namespace Ordinal` under standard Lean axioms:

1. **Minimal-$\omega^\gamma$ characterization and monotonicity**: We prove that `Ordinal.mvVeblen v` is the least power of $\omega$ closing all lower-prefix tuple evaluations (`Ordinal.isLeast_mvVeblen`), deduce `v i ≤ mvVeblen v` (`Ordinal.le_mvVeblen`), and establish coordinatewise monotonicity (`Ordinal.mvVeblen_mono`).
2. **Complete tuple comparison trichotomy**: We characterize strict inequality (`Ordinal.mvVeblen_lt_mvVeblen_iff`), weak inequality (`Ordinal.mvVeblen_le_mvVeblen_iff`), and equality (`Ordinal.mvVeblen_eq_mvVeblen_iff`) between arbitrary $n$-tuples `v, w : Fin n → Ordinal`.
3. **Cardinality bounds and the small Veblen ordinal (`Ordinal.smallVeblen`)**: We bound `(mvVeblen v).card` (`Ordinal.card_mvVeblen_le`), define the small Veblen ordinal `Ordinal.smallVeblen` as $\sup_{n \in \mathbb{N}} \varphi(1, 0, \dots, 0)$, introduce multivariate Veblen closure `Ordinal.IsMvVeblenClosed`, and prove that `smallVeblen` is countable (`Ordinal.card_smallVeblen`, `Ordinal.smallVeblen_lt_omega_one`) and is the least ordinal closed under `Ordinal.mvVeblen` (`Ordinal.isLeast_isMvVeblenClosed_smallVeblen`).

**Main declarations**

- `Ordinal.mvVeblen_lt_of_prefix_lt`, `Ordinal.mvVeblen_le_of_opow_forall_lt`, `Ordinal.isLeast_mvVeblen`: minimal-$\omega^\gamma$ characterization of `Ordinal.mvVeblen`.
- `Ordinal.le_mvVeblen`, `Ordinal.mvVeblen_mono`, `Ordinal.mvVeblen_lt_mvVeblen_iff`, `Ordinal.mvVeblen_le_mvVeblen_iff`, `Ordinal.mvVeblen_eq_mvVeblen_iff`: coordinate bounds, monotonicity, and exact tuple comparison criteria.
- `Ordinal.card_mvVeblen_le`, `Ordinal.mvVeblen_lt_omega_one`, `Ordinal.mvVeblen_lt_omega1`: cardinality and $\omega_1$ closure bounds for `Ordinal.mvVeblen`.
- `Ordinal.smallVeblen`, `Ordinal.IsMvVeblenClosed`, `Ordinal.isLeast_isMvVeblenClosed_smallVeblen`, `Ordinal.gamma0_lt_smallVeblen`, `Ordinal.iSup_veblen_nat_zero_lt_smallVeblen`, `Ordinal.card_smallVeblen`, `Ordinal.smallVeblen_lt_omega_one`: the small Veblen ordinal, least multivariate Veblen closure, strict separation above $\Gamma_0$, and countability.

**Sources**: [Pohlers 2008](https://doi.org/10.1007/978-3-540-69319-2), *Proof Theory: The First Step into Impredicativity*; [Schütte 1977](https://doi.org/10.1007/978-3-642-66473-1), *Proof Theory*; [Veblen 1908](https://doi.org/10.1090/s0002-9947-1908-1500814-9), *Continuous Increasing Functions of Finite and Transfinite Ordinals*; [Miller 1976](https://doi.org/10.1017/s0022481200051501), *Normal functions and constructive ordinal notations*


### Ordinal Rank of Dual Subgroup and Submodule Lattices

`PaperLib.SetTheory.Ordinal.SubgroupLatticeRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/SubgroupLatticeRank.lean) · 46 public theorems · 4 definitions · 674 lines

This module formalizes the first-coordinate slice `PaperLib.AddSubgroup.kerSnd` and second-coordinate projection `PaperLib.AddSubgroup.rangeSnd` for additive subgroups of a direct product $G \times H$, proves coordinate reconstruction and preservation of dual subgroup lattice well-foundedness under direct products, establishes by Euclidean descent that the dual subgroup and $\mathbb{Z}$-submodule lattices of $\mathbb{Z}$ and $\mathbb{Z} \times \mathbb{Z}$ (the lattice of marked quotients of $\mathbb{Z}^2$) are well-founded, and proves via dyadic test subgroups that the element rank of $\bot$ is $\omega \cdot 2$ and the ordinal rank of the dual subgroup and submodule lattices of $\mathbb{Z} \times \mathbb{Z}$ is $\omega \cdot 2 + 1$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.AddSubgroup.kerSnd`, `PaperLib.AddSubgroup.rangeSnd`: first-coordinate slice and second-coordinate projection on `AddSubgroup (G × H)`.
- `PaperLib.AddSubgroup.rectSubgroup`, `PaperLib.AddSubgroup.lineSubgroup`: dyadic rectangular and line test subgroups of $\mathbb{Z} \times \mathbb{Z}$.

**Main results**

- `PaperLib.AddSubgroup.eq_of_kerSnd_eq_of_rangeSnd_eq`, `PaperLib.AddSubgroup.instWellFoundedLTOrderDualAddSubgroupProd`: coordinate reconstruction and preservation of `WellFoundedLT` on dual subgroup lattices under binary products.
- `PaperLib.AddSubgroup.instWellFoundedLTOrderDualAddSubgroupInt`, `PaperLib.AddSubgroup.wellFoundedLT_orderDual_addSubgroup_int_prod`, `PaperLib.Submodule.instWellFoundedLTOrderDualSubmoduleIntProd`: well-foundedness of the dual lattices of additive subgroups of $\mathbb{Z}$ and of additive subgroups and $\mathbb{Z}$-submodules of $\mathbb{Z} \times \mathbb{Z}$.
- `PaperLib.AddSubgroup.rank_bot_addSubgroup_int_prod`, `PaperLib.Order.posetRank_orderDual_addSubgroup_int_prod`, `PaperLib.Submodule.rank_bot_submodule_int_prod`, `PaperLib.Order.posetRank_orderDual_submodule_int_prod`: the element rank of $\bot$ is $\omega \cdot 2$ and the ordinal rank of the dual subgroup and submodule lattices of $\mathbb{Z} \times \mathbb{Z}$ is $\omega \cdot 2 + 1$.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Valentini's Cumulative Ordinal Powerset Hierarchy and Raja's Chain-Free Set

`PaperLib.SetTheory.Ordinal.ValentiniHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ordinal/ValentiniHierarchy.lean) · 25 public theorems · 4 definitions · 424 lines

For an arbitrary type `A : Type u` and map `F : A → Set A`, this module formalizes Valentini's cumulative ordinal-indexed powerset hierarchy `Set.valentiniStage F : Ordinal.{u} → Set A`, defined by transfinite recursion via `B_γ = {x : A | F x ⊆ ⋃ i < γ, B_i}`, its transfinite union `Set.valentiniSet F = ⋃ γ, B_γ`, its least closure ordinal `Set.valentiniClosureOrdinal F`, and Raja's chain-free set `Set.rajaSet F`, proving under standard Lean axioms that `Set.valentiniSet F = Set.rajaSet F` and neither set lies in `Set.range F`.

**Main definitions**

- `Set.valentiniStage`: cumulative transfinite stages `B_γ = {x : A | F x ⊆ ⋃ i < γ, B_i}`.
- `Set.valentiniSet`: the transfinite union `⋃ γ : Ordinal.{u}, B_γ`.
- `Set.valentiniClosureOrdinal`: the least closure ordinal `γ₀ : Ordinal.{u}` at which `B_{γ₀} ⊆ ⋃ i < γ₀, B_i`.
- `Set.rajaSet`: Raja's chain-free set consisting of elements from which no infinite `F`-membership sequence starts.

**Main results**

- `Set.valentiniStage_apply`, `Set.mem_valentiniStage_iff`, `Set.valentiniStage_zero`, `Set.valentiniStage_mono`, `Set.valentiniStage_add_one`: unfolding, zero-stage, monotonicity, and successor-stage characterizations of `Set.valentiniStage`.
- `Set.mem_valentiniSet_iff`, `Set.subset_valentiniSet_valentiniStage`: membership and stage-inclusion lemmas for `Set.valentiniSet`.
- `Set.valentiniSet_notMem_range`, `Set.not_surjective_powerset_valentini`: Cantor's powerset theorem via `Set.valentiniSet F ∉ Set.range F`.
- `Set.valentiniClosureOrdinal_spec`, `Set.not_valentiniStage_subset_of_lt_valentiniClosureOrdinal`, `Set.valentiniClosureOrdinal_le`, `Set.valentiniSet_eq_biUnion_valentiniClosureOrdinal`, `Set.valentiniStage_valentiniClosureOrdinal`, `Set.valentiniStage_nat_Iio`, `Set.valentiniClosureOrdinal_nat_Iio`: minimality and stabilization at the closure ordinal, together with `ω`-closure evaluation on `ℕ`.
- `Set.mem_rajaSet_iff`, `Set.mem_rajaSet_iff_pnat`, `Set.rajaSet_notMem_range`, `Set.not_surjective_powerset_raja`, `Set.valentiniSet_eq_rajaSet`: direct sequence-shift range avoidance for `Set.rajaSet` and the identity `Set.valentiniSet F = Set.rajaSet F`.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Maguolo & Valentini 1996](https://doi.org/10.1002/malq.19960420136), *An Intuitionistic Version of Cantor's Theorem*; [Raja 2005](https://doi.org/10.1305/ndjfl/1117755152), *A Negation-free Proof of Cantor's Theorem*


