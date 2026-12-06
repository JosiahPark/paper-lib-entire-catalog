# Minimal

Area `PaperLib.Dynamics.Minimal` of DeepMind's PaperLib: 21 modules, 1,062 public theorems, 190 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EllisSemigroup/AuslanderEllis` | 36 | Unique Minimal Sets for Proximal Actions, Auslander–Ellis, and Distal Partition |
| `EllisSemigroup/Basic` | 61 | Left Ideals and the Ellis Enveloping Semigroup |
| `Equicontinuous/Basic` | 12 | Equicontinuous Actions, Coalescent Systems, and Distality of Equicontinuous Group Actions |
| `Equicontinuous/Coalescence` | 21 | Ellis–Gottschalk Enveloping Group, Auslander Coalescence, and Topological Halmos–von Neumann |
| `Equicontinuous/FactorAut` | 63 | Dynamical Endomorphisms, Automorphisms, Maximal Equicontinuous Factors, and Odometer Symmetries |
| `Equicontinuous/FactorQuotient` | 35 | Equivariant Factor Quotients, Openness, Haar Measures, Regularity, and Maximal Factors |
| `Equicontinuous/MaximalFactor` | 27 | Maximal Equicontinuous Factors and the Singleton-Fiber Criterion |
| `Equicontinuous/Witnesses` | 36 | Concrete Equicontinuous, Coalescent, and Distal Non-Equicontinuous Witnesses |
| `Factor` | 57 | Equivariant Factors, Furstenberg Disjointness, and Finite-Index Subgroup Restrictions |
| `Gottschalk` | 70 | Minimal Invariant Subsets, Syndetic Return Times, and Gottschalk's Theorem |
| `GottschalkHedlund` | 64 | Equivariant and Discrete-Time Topological Gottschalk–Hedlund Theorems |
| `MaximalEquicontinuous` | 63 | Equicontinuous Structure Relation and Maximal Equicontinuous Factors |
| `ODiagram` | 53 | Almost One-to-One Extensions, Proximal Extensions, and the O-Diagram Theorem |
| `OpenFactor` | 47 | Total Minimality, Almost One-to-One Factors, Open Factors, and Characteristic Factors |
| `ProximalDistal` | 64 | Proximal and Distal Relations in Uniform Dynamical Systems |
| `RegionallyProximal` | 120 | Prolongation Relations, Dynamical Cubes, and Regionally Proximal Relations |
| `RegularUltrafilter` | 39 | Regular Ultrafilters and the Canonical Universal Ambit |
| `StabilizerURS` | 55 | Stabilizer Uniformly Recurrent Subgroups and Invariant Random Subgroups |
| `StrictlyAI` | 44 | Orbit-Distal Points, Point-Distal Flows, and Strictly Almost-Isometric Towers |
| `Universal` | 39 | Universal Minimal Flows and Extremely Amenable Stabilizers |
| `UniversalAmbit` | 56 | Universal Ambits and Universal Minimal Flows |

### Unique Minimal Sets for Proximal Actions, Auslander–Ellis, and Distal Partition

`PaperLib.Dynamics.Minimal.EllisSemigroup.AuslanderEllis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/EllisSemigroup/AuslanderEllis.lean) · 36 public theorems · 1 definitions · 618 lines

This module builds on `PaperLib.Dynamics.Minimal.EllisSemigroup.Basic`, `Gottschalk`, and `ProximalDistal` to establish:

1. Minimal-set characterizations and uniqueness for proximal compact Hausdorff actions, including the diagonal characterization of minimal subsets of $X \times X$.
2. Minimal sets as evaluation images $L(x)$ of minimal left ideals $L \subseteq E(M, X)$, enveloping criteria for proximality (element and minimal-left-ideal forms), the Auslander–Ellis theorem (`MulAction.auslander_ellis`, `AddAction.auslander_ellis`), and Ellis's distal idempotent rigidity and minimal-set partition theorem (`MulAction.isMinimalSet_closure_orbit_of_isDistal`, `MulAction.sUnion_isMinimalSet_eq_univ_of_isDistal`).
3. Concrete idempotent and minimal-left-ideal separation witnesses via $x \mapsto x^2$ on $[0, 1/2] \subseteq \mathbb{R}$, together with `[Nontrivial]` existential witnesses.

**Main declarations**

- `MulAction.proximal_iff_exists_isMinimalSet_diagonal`, `MulAction.isProximalAction_iff_forall_isMinimalSet_prod_subset_diagonal`, `MulAction.eq_of_isMinimalSet_of_isProximalAction`, `MulAction.existsUnique_isMinimalSet_of_isProximalAction`, `MulAction.isMinimalSet_prod_iff_eq_diagonal`: minimal-set criteria and uniqueness for proximal compact Hausdorff actions.
- `MulAction.EllisSemigroup.isMinimalSet_eval`, `MulAction.EllisSemigroup.eval_image_eq_of_isMinimalSet`, `MulAction.EllisSemigroup.exists_isIdempotentElem_eval_eq_self_of_isMinimalSet`, `MulAction.proximal_iff_exists_ellisSemigroup_eq`, `MulAction.proximal_iff_exists_isMinimalLeftIdeal_forall_eq`, `MulAction.EllisSemigroup.exists_isIdempotentElem_isAlmostPeriodicPt_and_proximal`, `MulAction.auslander_ellis`, `AddAction.auslander_ellis`: minimal-set evaluation, enveloping proximality criteria, and the Auslander–Ellis theorem.
- `MulAction.EllisSemigroup.eq_one_of_isIdempotentElem_of_isDistal`, `MulAction.EllisSemigroup.isMinimalLeftIdeal_iff_eq_univ_of_isDistal`, `MulAction.isMinimalSet_closure_orbit_of_isDistal`, `MulAction.isAlmostPeriodicPt_of_isDistal`, `MulAction.sUnion_isMinimalSet_eq_univ_of_isDistal`, `MulAction.isMinimal_iff_exists_dense_orbit_of_isDistal`: Ellis's distal idempotent rigidity and minimal-set partition theorem.
- `Dynamics.zeroConstEllisSqIccHalf`, `Dynamics.isIdempotentElem_zeroConstEllisSqIccHalf`, `Dynamics.zeroConstEllisSqIccHalf_ne_one`, `Dynamics.isMinimalLeftIdeal_singleton_zeroConstEllisSqIccHalf`, `Semigroup.exists_nontrivial_isMinimalLeftIdeal`, `Semigroup.exists_nontrivial_not_isMinimalLeftIdeal`, `MulAction.EllisSemigroup.exists_nontrivial_isIdempotentElem_ne_one`: concrete and `[Nontrivial]` separation witnesses.

**Sources**: [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Ellis 1969](https://openalex.org/W586687313), *Lectures on Topological Dynamics*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*


### Left Ideals and the Ellis Enveloping Semigroup

`PaperLib.Dynamics.Minimal.EllisSemigroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/EllisSemigroup/Basic.lean) · 61 public theorems · 8 definitions · 660 lines

This module develops semigroup left ideals and minimal left ideals together with Ellis's enveloping semigroup $E(M, X) \subseteq X^X$ as a compact Hausdorff right-topological monoid:

1. Multiplicative and additive left ideals (`Semigroup.IsLeftIdeal`, `AddSemigroup.IsLeftIdeal`) and minimal left ideals (`Semigroup.IsMinimalLeftIdeal`, `AddSemigroup.IsMinimalLeftIdeal`), with pairwise equality-or-disjointness.
2. The Ellis enveloping semigroup `MulAction.EllisSemigroup` (and its additive abbreviation `AddAction.EllisSemigroup`), its pointwise-convergence subspace topology, compactness and Hausdorff separation via Tychonoff's theorem, dense embedding `toEllisSemigroup`, orbit-closure and diagonal orbit-closure evaluation formulas, composition monoid structure, right-translation continuity, and Ellis–Numakura existence of idempotents and minimal left ideals.

**Main declarations**

- `Semigroup.IsLeftIdeal`, `AddSemigroup.IsLeftIdeal`, `Semigroup.IsMinimalLeftIdeal`, `AddSemigroup.IsMinimalLeftIdeal`, `Semigroup.IsMinimalLeftIdeal.eq_or_disjoint`: semigroup left ideals and minimal left ideals.
- `MulAction.ellisSemigroupSet`, `MulAction.EllisSemigroup`, `AddAction.ellisSemigroupSet`, `AddAction.EllisSemigroup`, `MulAction.EllisSemigroup.toEllisSemigroup`, `MulAction.EllisSemigroup.toEllisSemigroupMonoidHom`, `MulAction.EllisSemigroup.continuous_mul_right`, `MulAction.EllisSemigroup.continuous_toEllisSemigroup_mul`, `MulAction.EllisSemigroup.closure_orbit_eq_range`, `MulAction.EllisSemigroup.closure_orbit_prod_eq_range`: Ellis enveloping semigroup and orbit evaluation.
- `MulAction.EllisSemigroup.exists_isIdempotentElem_of_isCompact_subsemigroup`, `MulAction.EllisSemigroup.exists_isMinimalLeftIdeal_subset_of_isClosed`, `MulAction.EllisSemigroup.exists_isMinimalLeftIdeal`, `MulAction.EllisSemigroup.principal_eq_of_isMinimalLeftIdeal`, `MulAction.EllisSemigroup.exists_isIdempotentElem_and_right_id`: Ellis–Numakura idempotents and minimal left ideals of $E(M, X)$.

**Sources**: [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Ellis 1969](https://openalex.org/W586687313), *Lectures on Topological Dynamics*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*


### Equicontinuous Actions, Coalescent Systems, and Distality of Equicontinuous Group Actions

`PaperLib.Dynamics.Minimal.Equicontinuous.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/Equicontinuous/Basic.lean) · 12 public theorems · 7 definitions · 295 lines

This module develops the foundations of equicontinuous and uniformly equicontinuous actions on uniform spaces, Auslander coalescence on topological spaces, Lipschitz and isometric criteria for uniform equicontinuity, and the distality of uniformly equicontinuous group actions:

1. Typeclasses `MulAction.IsEquicontinuous`, `AddAction.IsEquicontinuous`, `MulAction.IsUniformEquicontinuous`, `AddAction.IsUniformEquicontinuous`, `MulAction.IsCoalescent`, and `AddAction.IsCoalescent`, together with entourage characterizations, pointwise continuity instances, compact equivalence between pointwise and uniform equicontinuity, and promoted homeomorphisms for coalescent compact Hausdorff actions.
2. Pseudometric $1$-Lipschitz and isometric criteria for uniform equicontinuity, distality of uniformly equicontinuous group actions on separated uniform spaces (`MulAction.IsUniformEquicontinuous.isDistal`), and immediate Ellis-theoretic corollaries (minimality of every orbit closure and global almost periodicity).

**Main declarations**

- `MulAction.IsEquicontinuous`, `AddAction.IsEquicontinuous`, `MulAction.IsUniformEquicontinuous`, `AddAction.IsUniformEquicontinuous`, `MulAction.IsCoalescent`, `AddAction.IsCoalescent`: equicontinuous actions, uniformly equicontinuous actions, and Auslander coalescent dynamical systems.
- `MulAction.isEquicontinuous_iff_isUniformEquicontinuous`, `MulAction.isUniformEquicontinuous_of_lipschitz_one`, `MulAction.isUniformEquicontinuous_of_isometry`, `MulAction.IsUniformEquicontinuous.isDistal`, `MulAction.isMinimalSet_closure_orbit_of_isUniformEquicontinuous`, `MulAction.isAlmostPeriodicPt_of_isUniformEquicontinuous`: compact-space equivalence, $1$-Lipschitz / isometric criteria, and distality of uniformly equicontinuous group actions.

**Sources**: [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*; [Ellis 1958](https://doi.org/10.2140/pjm.1958.8.401), *Distal transformation groups*


### Ellis–Gottschalk Enveloping Group, Auslander Coalescence, and Topological Halmos–von Neumann

`PaperLib.Dynamics.Minimal.Equicontinuous.Coalescence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/Equicontinuous/Coalescence.lean) · 21 public theorems · 4 definitions · 551 lines

This module builds on `PaperLib.Dynamics.Minimal.EllisSemigroup.Basic` and `PaperLib.Dynamics.Minimal.Equicontinuous.Basic` to establish the enveloping topological group, coalescence, and topological Halmos–von Neumann theorems:

1. When a monoid or group acts uniformly equicontinuously on a compact Hausdorff uniform space $X$, the Ellis enveloping semigroup `MulAction.EllisSemigroup G X` is a compact Hausdorff topological group (`instGroup`, `instIsTopologicalGroup`) acting jointly continuously by homeomorphisms (`toHomeomorph`).
2. **Auslander's Coalescence Theorem**: every minimal uniformly equicontinuous group action on a compact Hausdorff uniform space is coalescent (`MulAction.instIsCoalescentOfIsMinimalOfIsUniformEquicontinuous`, `AddAction.instIsCoalescentOfIsMinimalOfIsUniformEquicontinuous`), and every continuous equivariant self-map is automatically bijective and a homeomorphism.
3. **Topological Halmos–von Neumann Theorem**: when $G$ is commutative, `EllisSemigroup G X` is a compact Hausdorff abelian topological group (`instCommGroup`), evaluation at any basepoint $x_0$ yields an equivariant homeomorphism `EllisSemigroup.evalHomeomorph`, and continuous equivariant self-maps are uniquely determined by their value at $x_0$ (`MulAction.eq_of_equivariant_apply_eq`, `AddAction.eq_of_equivariant_apply_eq`).

**Main declarations**

- `MulAction.EllisSemigroup.uniformEquicontinuous`, `MulAction.EllisSemigroup.instContinuousSMul`, `MulAction.EllisSemigroup.instContinuousMul`, `MulAction.EllisSemigroup.instGroup`, `MulAction.EllisSemigroup.instIsTopologicalGroup`, `MulAction.EllisSemigroup.toHomeomorph`: the Ellis–Gottschalk enveloping topological group.
- `MulAction.bijective_of_equivariant_of_isMinimal_isUniformEquicontinuous`, `MulAction.isHomeomorph_of_equivariant_of_isMinimal_isUniformEquicontinuous`, `MulAction.homeomorphOfEquivariantOfIsMinimalIsUniformEquicontinuous`, `MulAction.instIsCoalescentOfIsMinimalOfIsUniformEquicontinuous`, `AddAction.instIsCoalescentOfIsMinimalOfIsUniformEquicontinuous`: Auslander's automatic invertibility and coalescence theorem.
- `MulAction.EllisSemigroup.instCommGroup`, `MulAction.EllisSemigroup.denseRange_toEllisSemigroupMonoidHom`, `MulAction.EllisSemigroup.evalHomeomorph`, `MulAction.EllisSemigroup.existsUnique_eq_of_equivariant`, `MulAction.eq_of_equivariant_apply_eq`, `AddAction.eq_of_equivariant_apply_eq`: the topological Halmos–von Neumann theorem and simple transitivity of continuous equivariant self-maps.

**Sources**: [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Ellis 1969](https://openalex.org/W586687313), *Lectures on Topological Dynamics*; [Halmos & von Neumann 1942](https://doi.org/10.2307/1968872), *Operator Methods in Classical Mechanics, II*


### Dynamical Endomorphisms, Automorphisms, Maximal Equicontinuous Factors, and Odometer Symmetries

`PaperLib.Dynamics.Minimal.Equicontinuous.FactorAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/Equicontinuous/FactorAut.lean) · 63 public theorems · 14 definitions · 1,216 lines

This module develops dynamical endomorphisms and automorphisms of discrete-time homeomorphism systems $(X, T)$, Auslander coalescence and commutativity in the minimal equicontinuous setting, proximal and almost one-to-one extensions, maximal equicontinuous factors (including universal factorization across arbitrary target universes), factor homomorphisms on endomorphism and automorphism groups with proximal injectivity, inverse-limit odometer automorphism groups, and product minimality lifting across almost one-to-one extensions:

1. **Dynamical Endomorphisms & Automorphisms (`Dynamics.DynEnd`, `Dynamics.DynAut`)**:
- `DynEnd T`: continuous surjective self-maps of $X$ commuting with $T$, forming a `Monoid` under composition and containing the shift powers `DynEnd.ofZPow T n`.
- `DynAut T`: homeomorphisms of $X$ commuting with $T$, forming a `Group` under composition, injectively embedded into `DynEnd T` via `DynAut.toDynEnd`, and containing `DynAut.ofZPow T n`.
- `Dynamics.IsCoalescentDyn T`: bijectivity of `DynAut.toDynEnd`, equivalent on compact Hausdorff spaces to every dynamical endomorphism being bijective.
2. **Minimal Equicontinuous Coalescence & Commutativity**:
- `Dynamics.isCoalescentDyn_of_isMinimal_of_uniformEquicontinuous` and `Dynamics.DynEnd.comm_of_isMinimal_of_uniformEquicontinuous`.
3. **Proximal Extensions & Almost One-to-One Extensions**:
- `Dynamics.IsProximalExtension` and `Topology.IsAlmostOneToOne.isProximalExtension`.
4. **Maximal Equicontinuous Factor**:
- `Dynamics.IsMaximalEquicontinuousFactor`, the universe-free universal property `Dynamics.IsMaximalEquicontinuousFactor.factors_through`, and `Topology.IsAlmostOneToOne.isMaximalEquicontinuousFactor`.
5. **Factor Homomorphisms & Proximal Injectivity**:
- `Dynamics.IsMaximalEquicontinuousFactor.liftEnd`, `Dynamics.DynEnd.factorHom`, `Dynamics.DynAut.factorHom`, `Dynamics.DynEnd.factorHom_injective_of_isProximalExtension`, and `Dynamics.DynAut.factorHom_injective_of_isProximalExtension`.
6. **Inverse-Limit Odometer Dynamics & Automorphisms (`Dynamics.InvLimOdometer`)**:
- `InvLimOdometer.instUniformSpace`, `InvLimOdometer.instIsUniformAddGroup`, `InvLimOdometer.addOneHomeomorph`, `InvLimOdometer.isUniformEquicontinuous_addOne`, `InvLimOdometer.isMinimal_addOneHomeomorph`, `InvLimOdometer.dynEndEquiv`, and `InvLimOdometer.dynAutMulEquiv`.
7. **Minimal & Disjoint Product Lifting for Almost One-to-One Extensions**:
- `Topology.IsAlmostOneToOne.prod`, `Dynamics.isMinimal_prodHomeomorph_of_isAlmostOneToOne`, and `Dynamics.areDisjoint_of_isAlmostOneToOne`.

**Main declarations**

- `Dynamics.DynEnd`, `Dynamics.DynEnd.ofZPow`, `Dynamics.DynAut`, `Dynamics.DynAut.toDynEnd`, `Dynamics.DynAut.ofZPow`, `Dynamics.IsCoalescentDyn`, `Dynamics.isCoalescentDyn_iff_forall_bijective`: dynamical endomorphism monoid, automorphism group, and coalescence predicate.
- `Dynamics.isCoalescentDyn_of_isMinimal_of_uniformEquicontinuous`, `Dynamics.DynEnd.comm_of_isMinimal_of_uniformEquicontinuous`, `Dynamics.DynAut.comm_of_isMinimal_of_uniformEquicontinuous`: coalescence and commutativity of minimal uniformly equicontinuous homeomorphisms.
- `Dynamics.IsProximalExtension`, `Topology.IsAlmostOneToOne.isProximalExtension`: proximal extensions and proximality of minimal almost one-to-one extensions.
- `Dynamics.IsMaximalEquicontinuousFactor`, `Dynamics.IsMaximalEquicontinuousFactor.factors_through`, `Topology.IsAlmostOneToOne.isMaximalEquicontinuousFactor`: maximal equicontinuous factor predicate, universe-free factorization, and almost one-to-one characterization.
- `Dynamics.IsMaximalEquicontinuousFactor.liftEnd`, `Dynamics.DynEnd.factorHom`, `Dynamics.DynAut.factorHom`, `Dynamics.DynEnd.factorHom_injective_of_isProximalExtension`, `Dynamics.DynAut.factorHom_injective_of_isProximalExtension`: induced factor homomorphisms and injectivity on proximal extensions.
- `Dynamics.InvLimOdometer.instUniformSpace`, `Dynamics.InvLimOdometer.instIsUniformAddGroup`, `Dynamics.InvLimOdometer.addOneHomeomorph`, `Dynamics.InvLimOdometer.isUniformEquicontinuous_addOne`, `Dynamics.InvLimOdometer.isMinimal_addOneHomeomorph`, `Dynamics.InvLimOdometer.dynEndEquiv`, `Dynamics.InvLimOdometer.dynAutMulEquiv`: odometer equicontinuity, minimality, and endomorphism and automorphism group identifications.
- `Topology.IsAlmostOneToOne.prod`, `Dynamics.isMinimal_prodHomeomorph_of_isAlmostOneToOne`, `Dynamics.areDisjoint_of_isAlmostOneToOne`: product minimality and disjointness transfer across almost one-to-one extensions.

**Sources**: [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Glasner 2003](https://doi.org/10.1090/surv/101), *Ergodic Theory via Joinings*


### Equivariant Factor Quotients, Openness, Haar Measures, Regularity, and Maximal Factors

`PaperLib.Dynamics.Minimal.Equicontinuous.FactorQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/Equicontinuous/FactorQuotient.lean) · 35 public theorems · 13 definitions · 1,425 lines

This module develops foundational quotient, measure-theoretic, regularity, and universal-factor theorems for topological dynamical systems and uniformly equicontinuous actions on compact Hausdorff spaces:

1. **Closed equivalence relations and factor quotients**: saturation of closed sets under closed equivalence relations in compact spaces, closedness and saturated open separation of `Quotient.mk s`, Hausdorffness of quotients by closed equivalence relations, induced quotient actions (`MulAction.quotientAction`), and factor homeomorphisms `MulAction.quotientKerHomeomorph`.
2. **Ellis factor homomorphism and Auslander's open factor map theorem**: existence and continuity of the canonical epimorphism `MulAction.EllisSemigroup.factorHom` between enveloping semigroups, transfer of uniform equicontinuity along continuous equivariant surjections, and Auslander's theorem that every equivariant factor map from a minimal uniformly equicontinuous compact Hausdorff action onto a Hausdorff action is an open map.
3. **Unique invariant regular Borel probability measure**: positivity on nonempty open sets for minimal invariant measures and Auslander's existence and uniqueness theorem for invariant regular Borel probability measures on minimal uniformly equicontinuous compact Hausdorff group actions.
4. **Auto-regularity and quasifactors**: `MulAction.IsAutoRegular` (transitivity of equivariant homeomorphisms), auto-regularity of commutative actions and compact group rotations, identification of auto-regular minimal equicontinuous actions with their enveloping groups, and Auslander's theorem that every minimal subaction of `NonemptyCompacts X` for an auto-regular minimal uniformly equicontinuous action is a factor.
5. **Maximal equicontinuous factor**: construction of `MulAction.MaximalEquicontinuousFactor G X` as the quotient by the intersection of all closed invariant equicontinuous equivalence relations, with its universal property across universe-polymorphic compact uniformly equicontinuous targets.

**Main declarations**

- `Setoid.isClosed_saturation`, `Setoid.isClosedMap_quotientMk`, `Setoid.hasSaturatedOpenSeparation_of_isClosed`, `Setoid.t2Space_quotient_of_isClosed`: closedness and Hausdorffness of compact quotients by closed equivalence relations.
- `MulAction.quotientAction`, `MulAction.quotientAction_smul_mk`, `MulAction.continuousConstSMul_quotient`, `MulAction.isMinimal_quotient`, `MulAction.quotientKerHomeomorph`: quotient group actions and factor identifications.
- `MulAction.EllisSemigroup.factorHom`, `MulAction.IsUniformEquicontinuous.of_surjective_equivariant`, `MulAction.isOpenMap_of_equivariant_of_isMinimal_isUniformEquicontinuous`: Ellis enveloping factor homomorphisms, uniform equicontinuity descent, and Auslander's open map theorem.
- `MulAction.measure_pos_of_isOpen_nonempty_of_isMinimal`, `MulAction.existsUnique_invariant_regularProbabilityMeasure`: positivity on open sets and unique invariant regular Borel probability measures.
- `MulAction.IsAutoRegular`, `MulAction.IsAutoRegular.of_commGroup`, `MulAction.IsAutoRegular.instOfCommGroup`, `MulAction.IsAutoRegular.of_groupRotation`, `MulAction.EllisSemigroup.evalHomeomorphOfIsAutoRegular`, `MulAction.exists_factorMap_of_isAutoRegular_of_quasifactor`: auto-regular minimal actions and quasifactors as factors.
- `MulAction.maximalEquicontinuousSetoid`, `MulAction.MaximalEquicontinuousFactor`, `MulAction.maximalEquicontinuousFactorMk`, `MulAction.maximalEquicontinuousFactorLift`: construction and universal property of the maximal equicontinuous factor.

**Sources**: [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*


### Maximal Equicontinuous Factors and the Singleton-Fiber Criterion

`PaperLib.Dynamics.Minimal.Equicontinuous.MaximalFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/Equicontinuous/MaximalFactor.lean) · 27 public theorems · 3 definitions · 630 lines

This module develops the universal property of the maximal equicontinuous factor of a topological group or monoid action, proves its uniqueness up to equivariant homeomorphism, and establishes the singleton-fiber criterion characterizing maximal equicontinuous factors of compact minimal group actions without requiring a uniform structure on the source space:

1. Universal predicates `MulAction.IsMaximalEquicontinuousFactor` and `AddAction.IsMaximalEquicontinuousFactor` for continuous surjective equivariant maps $\pi : X \to Y$ onto compact Hausdorff equicontinuous targets through which every continuous equivariant map into a compact Hausdorff equicontinuous target factors uniquely, together with canonical factor descent (`MulAction.IsMaximalEquicontinuousFactor.desc`).
2. Reflexivity (`MulAction.isMaximalEquicontinuousFactor_id`), persistence of minimality, and uniqueness up to equivariant homeomorphism (`MulAction.homeomorphOfIsMaximalEquicontinuousFactor`).
3. **Singleton-fiber criterion** (`MulAction.isMaximalEquicontinuousFactor_of_exists_singleton_fiber`, `AddAction.isMaximalEquicontinuousFactor_of_exists_singleton_fiber`): if $G$ is a group acting minimally on a compact topological space $X$ and $\pi : X \to Y$ is a continuous surjective $G$-equivariant map onto a compact Hausdorff equicontinuous $G$-space $Y$ admitting at least one singleton fiber $\pi^{-1}(\{\pi(x_0)\}) = \{x_0\}$, then $(Y, \pi)$ is the maximal equicontinuous factor of $(X, G)$.
4. Concrete positive and negative witnesses on irrational circle rotations, showing sharpness of the singleton-fiber hypothesis when collapsing `UnitAddCircle` to `Unit`.

**Main declarations**

- `MulAction.IsMaximalEquicontinuousFactor`, `AddAction.IsMaximalEquicontinuousFactor`, `MulAction.IsMaximalEquicontinuousFactor.desc`, `AddAction.IsMaximalEquicontinuousFactor.desc`: universal property and canonical factor descent of maximal equicontinuous factors.
- `MulAction.isMaximalEquicontinuousFactor_id`, `AddAction.isMaximalEquicontinuousFactor_id`, `MulAction.homeomorphOfIsMaximalEquicontinuousFactor`, `AddAction.homeomorphOfIsMaximalEquicontinuousFactor`: identity maximal equicontinuous factor and uniqueness up to equivariant homeomorphism.
- `MulAction.isMaximalEquicontinuousFactor_of_subsingleton_preimage`, `AddAction.isMaximalEquicontinuousFactor_of_subsingleton_preimage`, `MulAction.isMaximalEquicontinuousFactor_of_exists_singleton_fiber`, `AddAction.isMaximalEquicontinuousFactor_of_exists_singleton_fiber`: singleton-fiber criterion for compact minimal group actions.
- `Dynamics.isMaximalEquicontinuousFactor_id_circleRotAddAction`, `Dynamics.not_isMaximalEquicontinuousFactor_unit_circleRotAddAction`, `AddAction.exists_nontrivial_isMaximalEquicontinuousFactor`, `MulAction.exists_nontrivial_isMaximalEquicontinuousFactor`, `AddAction.exists_nontrivial_not_isMaximalEquicontinuousFactor`, `MulAction.exists_nontrivial_not_isMaximalEquicontinuousFactor`: concrete and `[Nontrivial]` separation witnesses.

**Sources**: [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Glasner 2003](https://doi.org/10.1090/surv/101), *Ergodic Theory via Joinings*


### Concrete Equicontinuous, Coalescent, and Distal Non-Equicontinuous Witnesses

`PaperLib.Dynamics.Minimal.Equicontinuous.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/Equicontinuous/Witnesses.lean) · 36 public theorems · 6 definitions · 633 lines

This module constructs concrete dynamical separation witnesses on Cantor space `ℕ → Bool`, the unit circle `UnitAddCircle`, and the $2$-torus `UnitAddCircle × UnitAddCircle`:

1. **Dyadic Cantor Odometer**: the $\mathbb{Z}$-action `Dynamics.odometerAddAction` generated by `PiNat.odometer` is minimal, uniformly equicontinuous, distal, and coalescent.
2. **Irrational Circle Rotations**: for any irrational $\alpha \in \mathbb{R}$, the rotation $\mathbb{Z}$-action `Dynamics.circleRotAddAction` on `UnitAddCircle` is uniformly equicontinuous, distal, minimal (Kronecker), and coalescent.
3. **Distal Non-Equicontinuous Toral Skew-Product**: Furstenberg's homeomorphism $T_\alpha(x, y) = (x + \alpha, y + x)$ (`Dynamics.torusSkewHomeomorph`, `Dynamics.torusSkewAddAction`) is distal (so every point is almost periodic and minimal sets partition $\mathbb{T}^2$) yet fails to be equicontinuous or uniformly equicontinuous.
4. **Non-Coalescent Trivial Action & `[Nontrivial]` Existential Witnesses**: failure of coalescence for the trivial $\mathbb{Z}$-action on `ℕ → Bool` via `PiNat.shift`, plus additive and multiplicative `[Nontrivial]` separation witnesses for minimality + equicontinuity, distality without equicontinuity, coalescence, and non-coalescence.

**Main declarations**

- `Dynamics.odometerAddAction`, `Dynamics.isMinimal_odometerAddAction`, `Dynamics.isUniformEquicontinuous_odometerAddAction`, `Dynamics.isDistal_odometerAddAction`, `Dynamics.isCoalescent_odometerAddAction`: dyadic Cantor odometer witnesses.
- `Dynamics.instInfiniteUnitAddCircle`, `Dynamics.circleRotHomeomorph`, `Dynamics.circleRotAddAction`, `Dynamics.isUniformEquicontinuous_circleRotAddAction`, `Dynamics.isDistal_circleRotAddAction`, `Dynamics.isMinimal_circleRotAddAction`, `Dynamics.isCoalescent_circleRotAddAction`: irrational rotation witnesses on `UnitAddCircle`.
- `Dynamics.torusSkewHomeomorph`, `Dynamics.skewQuadCoeff`, `Dynamics.torusSkewHomeomorph_zpow_apply`, `Dynamics.torusSkewAddAction`, `Dynamics.isDistal_torusSkewAddAction`, `Dynamics.isAlmostPeriodicPt_torusSkewAddAction`, `Dynamics.sUnion_isMinimalSet_torusSkewAddAction`, `Dynamics.not_isEquicontinuous_torusSkewAddAction`, `Dynamics.not_isUniformEquicontinuous_torusSkewAddAction`, `Dynamics.not_isCoalescent_flowId_cantor`: distal non-equicontinuous toral skew-product and non-coalescent Cantor shift witnesses.
- `AddAction.exists_nontrivial_isMinimal_and_isUniformEquicontinuous`, `MulAction.exists_nontrivial_isMinimal_and_isUniformEquicontinuous`, `AddAction.exists_nontrivial_isDistal_and_not_isEquicontinuous`, `MulAction.exists_nontrivial_isDistal_and_not_isEquicontinuous`, `AddAction.exists_nontrivial_isCoalescent`, `MulAction.exists_nontrivial_isCoalescent`, `AddAction.exists_nontrivial_not_isCoalescent`, `MulAction.exists_nontrivial_not_isCoalescent`: `[Nontrivial]` existential separation witnesses.

**Sources**: [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Ellis 1958](https://doi.org/10.2140/pjm.1958.8.401), *Distal transformation groups*


### Equivariant Factors, Furstenberg Disjointness, and Finite-Index Subgroup Restrictions

`PaperLib.Dynamics.Minimal.Factor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/Factor.lean) · 57 public theorems · 3 definitions · 1,110 lines

This module develops the categorical, product, and finite-index subgroup theory of minimal multiplicative and additive actions on topological spaces. It covers Furstenberg's topological joinings and disjointness relation, factor descent of minimal actions and almost periodic points, automatic surjectivity onto minimal Hausdorff targets, pushforward of compact minimal sets, characterization of minimal diagonal products via disjointness, finite-index coset sweeps, clopen partition and $[G : H]$ cardinality bounds for normal finite-index subgroups, connected permanence of minimality, and concrete separation witnesses on `ZMod 2` and `ZMod 3`.

**Main declarations**

- `MulAction.IsTopologicalJoining`, `AddAction.IsTopologicalJoining`, `MulAction.AreDisjoint`, `AddAction.AreDisjoint`: Furstenberg topological joinings and disjointness of actions.
- `MulAction.IsMinimal.of_surjective_equivariant`, `MulAction.IsMinimal.fst`, `MulAction.IsMinimal.snd`, `MulAction.IsAlmostPeriodicPt.map_of_surjective`, `MulAction.surjective_of_isMinimal`, `MulAction.IsMinimalSet.image_of_surjective`: factor descent, automatic surjectivity, and pushforward of compact minimal sets.
- `MulAction.AreDisjoint.symm`, `MulAction.areDisjoint_comm`, `MulAction.isMinimal_prod_iff_areDisjoint`, `MulAction.AreDisjoint.of_factor_right`, `MulAction.AreDisjoint.of_factor_left`, `MulAction.areDisjoint_of_subsingleton_right`, `MulAction.areDisjoint_of_subsingleton_left`, `MulAction.subsingleton_of_areDisjoint_self`: Furstenberg disjointness calculus.
- `MulAction.IsMinimalSet.biUnion_smul_eq_univ`, `MulAction.IsMinimalSet.exists_finset_biUnion_smul_eq_univ`, `MulAction.IsMinimalSet.interior_nonempty_of_finiteIndex`, `MulAction.IsMinimalSet.smul_of_normal`, `MulAction.IsMinimalSet.isClopen_of_finiteIndex_normal`, `MulAction.finite_setOf_isMinimalSet_of_finiteIndex_normal`, `MulAction.ncard_setOf_isMinimalSet_le_index`, `MulAction.sUnion_isMinimalSet_eq_univ_of_finiteIndex_normal`, `MulAction.isMinimalSet_closure_orbit_of_finiteIndex_normal`, `MulAction.isMinimal_subgroup_of_finiteIndex_normal`: finite-index subgroup decomposition and preconnected permanence.
- `AddAction.areDisjoint_int_zmod_two_three`, `AddAction.not_areDisjoint_int_zmod_two_self`, `AddAction.not_isMinimal_zmultiples_two_zmod_two`, `MulAction.exists_nontrivial_areDisjoint`, `MulAction.exists_nontrivial_not_areDisjoint`, `MulAction.exists_nontrivial_finiteIndex_normal_not_isMinimal`: concrete and `[Nontrivial]` separation witnesses.

**Sources**: [Glasner 2003](https://doi.org/10.1090/surv/101), *Ergodic Theory via Joinings*; [Furstenberg 1967](https://doi.org/10.1007/bf01692494), *Disjointness in ergodic theory, minimal sets, and a problem in diophantine approximation*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*


### Minimal Invariant Subsets, Syndetic Return Times, and Gottschalk's Theorem

`PaperLib.Dynamics.Minimal.Gottschalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/Gottschalk.lean) · 70 public theorems · 5 definitions · 1,050 lines

This module develops minimal invariant subsets, syndetic return times, syndetic subgroups, almost periodic points, Birkhoff's minimal-set existence theorem, and Gottschalk's syndetic return-time characterization for multiplicative and additive actions on topological spaces. It covers action return-time and hitting-time sets with bridges to discrete-time `Dynamics.returnTimes`, minimal closed invariant subsets and orbit-closure characterizations, group characterizations of syndetic sets and finite-index subgroups, Birkhoff's Zorn existence theorem and Gottschalk's theorem on compact and regular spaces, and concrete separation witnesses on `ZMod 2` and discrete `ℤ`.

**Main declarations**

- `MulAction.returnTimes`, `AddAction.returnTimes`, `MulAction.hittingTimes`, `AddAction.hittingTimes`: return-time and pairwise hitting-time sets of left actions.
- `MulAction.IsMinimalSet`, `AddAction.IsMinimalSet`, `MulAction.IsMinimalSet.eq_or_disjoint`, `MulAction.IsMinimalSet.closure_orbit_eq`, `MulAction.isMinimalSet_iff_forall_closure_orbit_eq`, `MulAction.isMinimalSet_univ_iff`, `AddAction.isMinimalSet_fromIter_iff`: minimal invariant subsets and orbit-closure bridges.
- `Set.isSyndeticSet_iff_exists_finset_mul_eq_univ`, `Set.isAddSyndeticSet_iff_exists_finset_add_eq_univ`, `Subgroup.isSyndeticSet_coe_iff_finiteIndex`, `AddSubgroup.isAddSyndeticSet_coe_iff_finiteIndex`: pointwise product and finite-index subgroup characterizations of syndeticity.
- `MulAction.IsAlmostPeriodicPt`, `AddAction.IsAlmostPeriodicPt`, `MulAction.almostPeriodicSet`, `AddAction.almostPeriodicSet`: almost periodic points and global loci.
- `MulAction.exists_isMinimalSet_of_isCompact_isClosed`, `MulAction.exists_isMinimalSet_of_isCompact`, `MulAction.exists_isMinimalSet_univ`: Birkhoff minimal-set existence theorems.
- `MulAction.IsMinimalSet.isSyndeticSet_returnTimes_of_isCompact`, `MulAction.IsMinimalSet.isAlmostPeriodicPt_of_isCompact`, `MulAction.IsAlmostPeriodicPt.isMinimalSet_closure_orbit`, `MulAction.isAlmostPeriodicPt_iff_isMinimalSet_closure_orbit`, `MulAction.isMinimal_iff_forall_isSyndeticSet_returnTimes`: Gottschalk's syndetic return-time theorem and whole-space minimality equivalence.
- `AddAction.not_isAlmostPeriodicPt_int`, `MulAction.exists_nontrivial_isMinimalSet`, `MulAction.exists_nontrivial_not_isMinimalSet`, `MulAction.exists_nontrivial_isAlmostPeriodicPt`, `MulAction.exists_nontrivial_isMinimal_and_not_isAlmostPeriodicPt`: concrete separation and `[Nontrivial]` witnesses.

**Sources**: [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*


### Equivariant and Discrete-Time Topological Gottschalk–Hedlund Theorems

`PaperLib.Dynamics.Minimal.GottschalkHedlund` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/GottschalkHedlund.lean) · 64 public theorems · 7 definitions · 810 lines

This module establishes the topological Gottschalk–Hedlund coboundary criterion for both arbitrary minimal group actions (`MulAction.IsContinuousCocycle`) and single minimal homeomorphisms (`Homeomorph.IsMinimalHomeo`) on compact Hausdorff spaces:

1. **Equivariant Gottschalk–Hedlund (`MulAction.IsContinuousCocycle`)**: continuous additive cocycles $c : \Gamma \to M \to \mathbb{R}$, skew-product dynamics on $M \times \mathbb{R}$, vertical translations, Zorn minimal compact skew-invariant sets, vertical fiber uniqueness, and the equivalence between orbitwise cocycle boundedness at a single point and continuous coboundary trivialization $c(g, x) = \varphi(x) - \varphi(g \cdot x)$.
2. **Discrete-Time Topological Gottschalk–Hedlund (`Homeomorph`)**: minimal homeomorphisms, density of forward $\mathbb{N}$-orbits on compact spaces via Gottschalk's syndetic return-time theorem, two-sided integer Birkhoff sums (`Homeomorph.zBirkhoffSum`) as continuous $\mathbb{Z}$-cocycles, and the equivalence between one-sided forward Birkhoff-sum boundedness at a single point and continuous coboundary equations $\varphi(x) = \psi(f(x)) - \psi(x)$ and $\varphi(x) = \psi(x) - \psi(f(x))$.
3. **Non-Vacuity and Sharpness Witnesses**: positive and negative cocycle, skew-invariant compactness, minimal homeomorphism, active irrational-rotation coboundary, and constant-`1` unboundedness witnesses on `UnitAddCircle` and `ℤ`.

**Main declarations**

- `MulAction.IsContinuousCocycle`, `MulAction.isContinuousCocycle_def`, `MulAction.isContinuousCocycle_iff`, `MulAction.IsContinuousCocycle.zero`, `MulAction.IsContinuousCocycle.not_const_one`, `MulAction.IsContinuousCocycle.of_coboundary`, `MulAction.IsContinuousCocycle.map_one`, `MulAction.IsContinuousCocycle.map_inv_smul`, `MulAction.IsContinuousCocycle.map_inv`, `MulAction.IsContinuousCocycle.skewAct`, `MulAction.IsContinuousCocycle.vertTrans`, `MulAction.IsContinuousCocycle.IsSkewInvariantCompact`, `MulAction.IsContinuousCocycle.exists_minimal_isSkewInvariantCompact`, `MulAction.IsContinuousCocycle.snd_unique_of_minimal_isSkewInvariantCompact`, `MulAction.IsContinuousCocycle.minimalFstHomeomorph`, `MulAction.IsContinuousCocycle.bddAbove_of_exists_continuous_eq_sub`, `MulAction.IsContinuousCocycle.exists_continuous_eq_sub_of_bddAbove`, `MulAction.IsContinuousCocycle.bddAbove_iff_exists_continuous_eq_sub`, `MulAction.IsContinuousCocycle.exists_bddAbove_iff_exists_continuous_eq_sub`.
- `Homeomorph.IsMinimalHomeo`, `Homeomorph.IsMinimalHomeo.dense_range_iterate`, `Homeomorph.IsMinimalHomeo.dense_range_pow`, `Homeomorph.zBirkhoffSum`, `Homeomorph.exists_continuous_eq_sub_of_bddAbove_birkhoffSum`, `Homeomorph.exists_continuous_eq_sub_apply_of_bddAbove_birkhoffSum`, `Homeomorph.bddAbove_birkhoffSum_iff_exists_continuous_eq_sub`, `Homeomorph.exists_bddAbove_birkhoffSum_iff_exists_continuous_eq_sub`, `Homeomorph.bddAbove_birkhoffSum_iff_exists_continuous_eq_sub_apply`.
- `MulAction.IsContinuousCocycle.exists_nontrivial_bounded_unitAddCircle`, `MulAction.IsContinuousCocycle.not_isContinuousCocycle_const_one_unitAddCircle`, `MulAction.IsContinuousCocycle.exists_unbounded_int`, `MulAction.IsContinuousCocycle.isSkewInvariantCompact_witnesses_unitAddCircle`, `Homeomorph.isMinimalHomeo_circleRot`, `Homeomorph.not_isMinimalHomeo_refl_unitAddCircle`, `Homeomorph.exists_nontrivial_minimal_coboundary_unitAddCircle`, `Homeomorph.not_bddAbove_birkhoffSum_const_one_circleRot`.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*


### Equicontinuous Structure Relation and Maximal Equicontinuous Factors

`PaperLib.Dynamics.Minimal.MaximalEquicontinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/MaximalEquicontinuous.lean) · 63 public theorems · 11 definitions · 1,334 lines

This module develops continuous $G$-invariant pseudometrics, the equicontinuous structure relation, the Baire-category $L^1(\mu)$ separation theorem for minimal compact metric systems admitting an invariant Borel probability measure, the maximal equicontinuous factor with its universal property and compact abelian topological group rotation conjugacy, and invariance of the maximal equicontinuous factor under proximal and almost one-to-one extensions.

**Main declarations**

- `AddAction.IsInvariantPseudometric`, `AddAction.EquicStructureRel`, `AddAction.equivalence_equicStructureRel`, `AddAction.isClosed_equicStructureRel`, `AddAction.equicStructureSetoid`, `AddAction.IsClassicalRP.equicStructureRel`, `AddAction.eq_of_equicStructureRel_of_isUniformEquicontinuous`.
- `AddAction.equicStructureRel_iff_isClassicalRP_of_invariantMeasure`, `AddAction.equivalence_isClassicalRP_of_invariantMeasure`, `AddAction.equivalence_regionallyProximal_top_of_invariantMeasure`, `AddAction.equicStructureRel_iff_isClassicalRP_fin_int`, `AddAction.equicStructureRel_iff_regionallyProximal_top_fin_int`, `AddAction.equivalence_isClassicalRP_fin_int`, `AddAction.equivalence_regionallyProximal_top_fin_int`.
- `AddAction.exists_isInvariantPseudometric_eq_zero_iff`, `AddAction.canonicalInvariantPseudometric`, `AddAction.MaximalEquicontinuousFactor`, `AddAction.maximalEquicontinuousProj`, `AddAction.isometry_vadd_maximalEquicontinuousFactor`, `AddAction.isFactorMap_maximalEquicontinuousProj`, `AddAction.isMinimal_maximalEquicontinuousFactor`, `AddAction.existsUnique_factor_through_maximalEquicontinuousFactor`, `AddAction.exists_compactAddCommGroup_rotation_conjugacy_maximalEquicontinuousFactor`, `AddAction.maximalEquicontinuousProj_eq_iff_regionallyProximal_top_fin_int`.
- `AddAction.maximalEquicontinuousFactorHomeomorphOfProximalExtension`, `AddAction.maximalEquicontinuousFactorHomeomorphOfAlmostOneToOne`, `AddAction.regionallyProximal_top_of_proximalExtension_and_maximalEquicontinuousProj_eq`, `AddAction.regionallyProximal_top_of_isAlmostOneToOne_proj_eq_fin_int`.
- `AddAction.equicStructureRel_zmodShift_two_iff`, `AddAction.nontrivial_maximalEquicontinuousFactor_zmodShift_two`, `AddAction.equicStructureRel_sqIccOne_zero_half`, `AddAction.maximalEquicontinuousProj_sqIccOne_zero_eq_half`, `AddAction.exists_nontrivial_ne_and_equicStructureRel`, `AddAction.exists_nontrivial_not_equicStructureRel`.

**Sources**: [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Glasner 2003](https://doi.org/10.1090/surv/101), *Ergodic Theory via Joinings*


### Almost One-to-One Extensions, Proximal Extensions, and the O-Diagram Theorem

`PaperLib.Dynamics.Minimal.ODiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/ODiagram.lean) · 53 public theorems · 17 definitions · 1,140 lines

This module develops equivariant factor maps, almost one-to-one extensions, proximal extensions, transitivity and minimality lifting across almost one-to-one extensions, and the Auslander–Glasner **O-diagram theorem** (shadow diagram theorem) for minimal continuous group actions on compact metric spaces:

1. Equivariant factor maps (`AddAction.IsFactorMap`), almost one-to-one maps (`AddAction.IsAlmostOneToOne`), and uniform proximal extensions (`AddAction.IsProximalExtension`), with identity, composition, and finite/countable product closure (`AddAction.IsFactorMap.pi`, `AddAction.IsAlmostOneToOne.pi`).
2. Automatic minimality (`AddAction.isMinimal_of_dense_unique_fiber`, `AddAction.IsAlmostOneToOne.isMinimal`) and proximality (`AddAction.isProximalExtension_of_exists_unique_fiber`, `AddAction.IsAlmostOneToOne.isProximalExtension`) of almost one-to-one extensions of minimal compact Hausdorff actions.
3. Lifting of topological transitivity (`AddAction.isTopologicallyTransitive_of_dense_unique_fiber`, `AddAction.IsAlmostOneToOne.isTopologicallyTransitive`), dense orbits (`AddAction.dense_orbit_of_dense_unique_fiber`, `AddAction.IsAlmostOneToOne.exists_dense_orbit`), Birkhoff's dense-orbit theorem (`AddAction.isGδ_and_dense_setOf_dense_orbit`, `AddAction.exists_dense_orbit_of_isTopologicallyTransitive`), and diagonal $\mathbb{Z}$-actions on powers (`AddAction.piZSMulAddAction`, `AddAction.IsAlmostOneToOne.isTopologicallyTransitive_pi`, `AddAction.IsAlmostOneToOne.exists_dense_orbit_pi`).
4. The **O-diagram theorem** (`AddAction.exists_oDiagram`): every factor map $\pi : X \to Y$ between minimal continuous actions of an additive group $G$ on nonempty compact metric spaces fits into a commutative square $\pi \circ \sigma' = \tau' \circ \pi'$ of minimal compact metric $G$-systems where $\sigma' : X' \to X$ and $\tau' : Y' \to Y$ are almost one-to-one factor maps and $\pi' : X' \to Y'$ is an open factor map, proved constructively via upper semicontinuous fiber maps into `TopologicalSpace.NonemptyCompacts` and Fort's theorem.
5. Concrete `[Nontrivial]` positive and negative separation witnesses on `ZMod 2` and `ZMod 4 → ZMod 2`.

**Main declarations**

- `AddAction.IsFactorMap`, `AddAction.IsAlmostOneToOne`, `AddAction.IsProximalExtension`: factor maps, almost one-to-one maps, and proximal extensions.
- `AddAction.IsFactorMap.comp`, `AddAction.IsFactorMap.id`, `AddAction.IsFactorMap.pi`, `AddAction.IsAlmostOneToOne.exists_unique_fiber`, `AddAction.IsAlmostOneToOne.dense_unique_fiber`, `AddAction.IsAlmostOneToOne.pi`: structural closure and fiber APIs.
- `AddAction.isMinimal_of_dense_unique_fiber`, `AddAction.IsAlmostOneToOne.isMinimal`, `AddAction.isProximalExtension_of_exists_unique_fiber`, `AddAction.IsAlmostOneToOne.isProximalExtension`: minimality and proximality of almost one-to-one extensions.
- `AddAction.isTopologicallyTransitive_of_dense_unique_fiber`, `AddAction.IsAlmostOneToOne.isTopologicallyTransitive`, `AddAction.dense_orbit_of_dense_unique_fiber`, `AddAction.IsAlmostOneToOne.exists_dense_orbit`, `AddAction.exists_dense_orbit_of_isTopologicallyTransitive`, `AddAction.piZSMulAddAction`, `AddAction.IsAlmostOneToOne.isTopologicallyTransitive_pi`, `AddAction.IsAlmostOneToOne.exists_dense_orbit_pi`: transitivity and dense-orbit lifting.
- `AddAction.exists_oDiagram`: the Auslander–Glasner O-diagram (shadow diagram) theorem.
- `AddAction.zmodFourToTwo`, `AddAction.isFactorMap_int_zmodFourToTwo`, `AddAction.not_isAlmostOneToOne_zmodFourToTwo`, `AddAction.not_isProximalExtension_int_zmodFourToTwo`, `AddAction.exists_nontrivial_isFactorMap_and_isAlmostOneToOne_and_isProximalExtension`, `AddAction.exists_nontrivial_isFactorMap_and_not_isAlmostOneToOne_and_not_isProximalExtension`, `AddAction.exists_nontrivial_oDiagram`: concrete separation and non-vacuity witnesses.

**Sources**: [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Glasner 2003](https://doi.org/10.1090/surv/101), *Ergodic Theory via Joinings*


### Total Minimality, Almost One-to-One Factors, Open Factors, and Characteristic Factors

`PaperLib.Dynamics.Minimal.OpenFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/OpenFactor.lean) · 47 public theorems · 9 definitions · 799 lines

This module develops total minimality for homeomorphisms and $\mathbb{Z}$-actions, almost one-to-one extensions, the Vietoris continuity characterization of open factor maps between compact Hausdorff spaces, saturated sets, and $d$-step topological characteristic factors:

1. **Homeomorphism Minimality & Total Minimality**: `Homeomorph.IsMinimal` via the induced $\mathbb{Z}$-flow, orbit-density and closure characterizations, factor descent along surjective semiconjugacies, `Homeomorph.IsTotallyMinimal`, `AddAction.IsTotallyMinimal`, and their exact bridge (`Homeomorph.isTotallyMinimal_iff_addAction`).
2. **Almost One-to-One Maps**: `Topology.IsAlmostOneToOne` (continuous surjection injective on a dense $G_\delta$ set), preimage open-neighborhood lifting (`Topology.IsAlmostOneToOne.exists_nonempty_open_preimage_subset`), and two-way transfer of total minimality (`Homeomorph.isTotallyMinimal_iff_of_isAlmostOneToOne`).
3. **Vietoris Fiber Continuity vs. Open Maps**: the fiber map `Topology.nonemptyCompactFiberMap` into `TopologicalSpace.NonemptyCompacts X` and the equivalence between its continuity and openness of $\pi$ (`Topology.continuous_nonemptyCompactFiberMap_iff_isOpenMap`).
4. **Saturated Sets & $d$-Step Topological Characteristic Factors**: `Set.IsSaturated`, the skew-step product homeomorphism `Homeomorph.skewTupleHomeomorph`, `Homeomorph.IsStepTopologicalCharFactor`, and lifting multiple open-set intersections through open $d$-step topological characteristic factors (`Homeomorph.IsStepTopologicalCharFactor.exists_nonempty_iInter_of_isOpenMap`).
5. **Concrete Positive & Negative Witnesses**: total minimality of irrational circle rotations (`Dynamics.isTotallyMinimal_circleRotHomeomorph`), trivial identity characteristic and almost one-to-one witnesses, minimal non-totally-minimal translation on `ZMod 2` (`Dynamics.not_isTotallyMinimal_zmodTwoAddRight`), failure of `ZMod 2` translation to be a $2$-step topological characteristic factor over a point (`Dynamics.not_isStepTopologicalCharFactor_zmodTwoAddRight`), and the clamping map on `unitInterval` exhibiting a continuous surjection that is neither almost one-to-one nor open (`Topology.not_isAlmostOneToOne_clampHalf`, `Topology.not_isOpenMap_clampHalf`, `Topology.not_continuous_nonemptyCompactFiberMap_clampHalf`).

**Main declarations**

- `Homeomorph.semiconj_zpow`, `Homeomorph.IsMinimal`, `Homeomorph.isMinimal_iff_forall_dense_orbit`, `Homeomorph.isMinimal_iff_forall_closure_orbit_eq_univ`, `Homeomorph.IsMinimal.of_surjective_semiconj`, `Homeomorph.IsTotallyMinimal`, `Homeomorph.IsTotallyMinimal.isMinimal`, `Homeomorph.IsTotallyMinimal.of_surjective_semiconj`, `AddAction.IsTotallyMinimal`, `Homeomorph.isTotallyMinimal_iff_addAction`.
- `Topology.IsAlmostOneToOne`, `Topology.IsAlmostOneToOne.exists_nonempty_open_preimage_subset`, `Homeomorph.isTotallyMinimal_iff_of_isAlmostOneToOne`.
- `Topology.nonemptyCompactFiberMap`, `Topology.continuous_nonemptyCompactFiberMap_iff_isOpenMap`.
- `Set.IsSaturated`, `Set.isSaturated_iff_preimage_image_eq`, `Set.IsSaturated.preimage_eq`, `Homeomorph.skewTupleHomeomorph`, `Homeomorph.IsStepTopologicalCharFactor`, `Homeomorph.isStepTopologicalCharFactor_zero`, `Homeomorph.IsMinimal.isStepTopologicalCharFactor_one`, `Homeomorph.IsStepTopologicalCharFactor.exists_nonempty_iInter_of_isOpenMap`.
- `Dynamics.isTotallyMinimal_circleRotHomeomorph`, `Dynamics.isStepTopologicalCharFactor_id`, `Dynamics.isStepTopologicalCharFactor_id_circleRot`, `Topology.isAlmostOneToOne_id`, `Topology.isAlmostOneToOne_id_unitAddCircle`, `Dynamics.isMinimal_zmodTwoAddRight`, `Dynamics.not_isTotallyMinimal_zmodTwoAddRight`, `Dynamics.not_isStepTopologicalCharFactor_zmodTwoAddRight`, `Topology.clampHalf`, `Topology.not_isAlmostOneToOne_clampHalf`, `Topology.not_isOpenMap_clampHalf`, `Topology.not_continuous_nonemptyCompactFiberMap_clampHalf`.

**Sources**: [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Glasner, Huang, Shao et al. 2023](https://doi.org/10.4171/jems/1379), *Topological characteristic factors and nilsystems*


### Proximal and Distal Relations in Uniform Dynamical Systems

`PaperLib.Dynamics.Minimal.ProximalDistal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/ProximalDistal.lean) · 64 public theorems · 9 definitions · 937 lines

This module develops the proximal and distal relations of Hilbert, Gottschalk, Hedlund, and Ellis for multiplicative and additive actions on uniform, pseudometric, metric, and compact spaces:

1. Pointwise proximal pairs (`MulAction.Proximal`, `AddAction.Proximal`), the proximal relation (`MulAction.proximalRel`, `AddAction.proximalRel`), distal points (`MulAction.IsDistalPt`, `AddAction.IsDistalPt`), distal actions (`MulAction.IsDistal`, `AddAction.IsDistal`), and proximal actions (`MulAction.IsProximalAction`, `AddAction.IsProximalAction`), equipped with complete `@[to_additive]` pairs and `@[simp, grind =]` characterization APIs.
2. Symmetry, reflexivity (over `[Nonempty M]`), monoid pullback, group invariance, pseudometric $\varepsilon$-approach (`MulAction.proximal_iff_forall_pos_exists_dist_lt`), metric uniform $\delta$-separation (`MulAction.isDistal_iff_forall_ne_exists_pos_forall_le_dist`), uniformly continuous $\varphi$-equivariant persistence, surjectivity transfer of `IsProximalAction`, `UniformEquiv` invariance, `SubMulAction` subtype inheritance, indexed `Pi` and binary `Prod` product preservation of `IsDistal`, and the distal--proximal dichotomy (`MulAction.subsingleton_of_isDistal_of_isProximalAction`).
3. The compact-space diagonal-intersection characterization of proximality (`MulAction.proximal_iff_closure_orbit_inter_diagonal_nonempty`, `MulAction.proximal_iff_exists_mem_closure_orbit_diagonal`).
4. Concrete separation witnesses via the discrete-time squaring maps $x \mapsto x^2$ on $[0, 1/2] \subseteq \mathbb{R}$ and $[0, 1] \subseteq \mathbb{R}$, together with isometric, scaling, and `[Nontrivial]` existential witnesses for all distal and proximal predicates in both additive and multiplicative form.

**Main declarations**

- `MulAction.Proximal`, `AddAction.Proximal`, `MulAction.proximalRel`, `AddAction.proximalRel`: proximal pairs and the proximal relation $P_M(X) \subseteq X \times X$.
- `MulAction.IsDistalPt`, `AddAction.IsDistalPt`, `MulAction.IsDistal`, `AddAction.IsDistal`, `MulAction.IsProximalAction`, `AddAction.IsProximalAction`: distal points, distal actions, and proximal actions.
- `MulAction.Proximal.symm`, `MulAction.proximal_comm`, `MulAction.proximal_refl`, `MulAction.Proximal.of_smul`, `MulAction.Proximal.smul`, `MulAction.proximal_smul_iff`, `MulAction.IsDistalPt.smul`: algebraic symmetry, reflexivity, monoid pullback, and group invariance.
- `MulAction.proximal_iff_forall_pos_exists_dist_lt`, `MulAction.isDistal_iff_forall_ne_exists_pos_forall_le_dist`: pseudometric and metric characterizations of proximality and distality.
- `MulAction.Proximal.map_of_uniformContinuous`, `MulAction.IsProximalAction.of_surjective_uniformContinuous`, `MulAction.proximal_iff_of_uniformEquiv`, `MulAction.isDistal_iff_of_uniformEquiv`, `MulAction.isProximalAction_iff_of_uniformEquiv`, `MulAction.IsDistal.subMulAction`, `MulAction.IsDistal.pi`, `MulAction.IsDistal.prod`, `MulAction.subsingleton_of_isDistal_of_isProximalAction`: equivariant functoriality, subtype and product permanence, and the distal--proximal dichotomy.
- `MulAction.proximal_iff_closure_orbit_inter_diagonal_nonempty`, `MulAction.proximal_iff_exists_mem_closure_orbit_diagonal`: diagonal-intersection orbit-closure characterization on compact uniform spaces.
- `Dynamics.sqIccHalf`, `Dynamics.sqIccOne`, `Dynamics.isProximalAction_nat_sqIccHalf`, `Dynamics.not_isDistal_nat_sqIccHalf`, `Dynamics.proximal_nat_sqIccOne_zero`, `Dynamics.not_proximal_nat_sqIccOne_one`, `Dynamics.isDistalPt_nat_sqIccOne_one`, `Dynamics.not_isDistalPt_nat_sqIccOne_half`, `Dynamics.not_isDistal_nat_sqIccOne`, `Dynamics.not_isProximalAction_nat_sqIccOne`: concrete interval squaring dynamics and separation witnesses.

**Sources**: [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*; [Ellis 1958](https://doi.org/10.2140/pjm.1958.8.401), *Distal transformation groups*; [Ellis 1969](https://openalex.org/W586687313), *Lectures on Topological Dynamics*


### Prolongation Relations, Dynamical Cubes, and Regionally Proximal Relations

`PaperLib.Dynamics.Minimal.RegionallyProximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/RegionallyProximal.lean) · 120 public theorems · 14 definitions · 1,426 lines

This module develops prolongation relations, $2$-dimensional dynamical cubes, fiber dynamical cubes, cube slices, and cube-theoretic and classical uniform regionally proximal relations for multiplicative and additive group actions:

1. Prolongation relations (`MulAction.prolongationRel`, `AddAction.prolongationRel`), closedness, monotonicity, diagonal invariance, subtype actions, and transitive saturation.
2. Dynamical $2$-cubes (`MulAction.dynamicalCubes`, `AddAction.dynamicalCubes`), swap symmetry (`Dynamics.cubeSwap`, `MulAction.image_cubeSwap_dynamicalCubes`), iterated prolongation (`Dynamics.cubePairHomeomorph`, `MulAction.dynamicalCubes_eq_image_prolongationRel`, `MulAction.dynamicalCubes_eq_subtype_prolongationRel`), congruence, and transitive saturation.
3. Fiber dynamical cubes (`MulAction.dynamicalCubeFiber`), cube slices (`MulAction.dynamicalCubeSlice`), and generic coincidence on a dense $G_\delta$ set (`MulAction.isGδ_and_dense_setOf_dynamicalCubeFiber_eq_slice`).
4. Cube and classical regional proximality (`MulAction.RegionallyProximal`, `MulAction.regionallyProximalRel`, `MulAction.IsClassicalRP`, `MulAction.classicalRPRel`), compact minimal equivalence (`MulAction.regionallyProximal_top_iff_isClassicalRP`), equicontinuous rigidity (`MulAction.IsUniformEquicontinuous.eq_of_isClassicalRP`, `MulAction.IsUniformEquicontinuous.eq_of_regionallyProximal_top`), and singleton-fiber factor lifting (`MulAction.exists_isClassicalRP_lift_of_exists_unique_fiber`, `MulAction.exists_regionallyProximal_lift_of_exists_unique_fiber`).
5. Concrete and `[Nontrivial]` separation and sharpness witnesses on `ZMod 2` and $[0, 1]$.

**Main declarations**

- `Dynamics.cubeSwap`, `Dynamics.cubeSwapHomeomorph`, `Dynamics.cubePairHomeomorph`.
- `MulAction.prolongationRel`, `AddAction.prolongationRel`, `MulAction.prolongationRel_eq_univ_of_dense_orbit`, `MulAction.prolongationRel_eq_univ_of_isTopologicallyTransitive`.
- `MulAction.dynamicalCubes`, `AddAction.dynamicalCubes`, `MulAction.image_cubeSwap_dynamicalCubes`, `MulAction.dynamicalCubes_eq_image_prolongationRel`, `MulAction.dynamicalCubes_eq_subtype_prolongationRel`, `MulAction.dynamicalCubes_congr_left`, `MulAction.dynamicalCubes_congr_right`, `MulAction.dynamicalCubes_eq_top_left_of_prolongationRel_eq_univ`, `MulAction.dynamicalCubes_eq_top_top_of_prolongationRel_eq_univ`.
- `MulAction.dynamicalCubeFiber`, `MulAction.dynamicalCubeSlice`, `MulAction.dynamicalCubeFiber_subset_dynamicalCubeSlice`, `MulAction.isGδ_and_dense_setOf_dynamicalCubeFiber_eq_slice`.
- `MulAction.RegionallyProximal`, `MulAction.regionallyProximalRel`, `MulAction.IsClassicalRP`, `MulAction.classicalRPRel`, `MulAction.RegionallyProximal.isClassicalRP`, `MulAction.IsClassicalRP.regionallyProximal_of_isMinimal`, `MulAction.regionallyProximal_top_iff_isClassicalRP`, `MulAction.IsUniformEquicontinuous.eq_of_isClassicalRP`, `MulAction.IsUniformEquicontinuous.eq_of_regionallyProximal_top`, `MulAction.exists_isClassicalRP_lift_of_exists_unique_fiber`, `MulAction.exists_regionallyProximal_lift_of_exists_unique_fiber`.
- `Dynamics.sqIccOneHomeomorph`, `AddAction.prolongationRel_top_zmodShift_two_eq_univ`, `AddAction.regionallyProximal_top_zmodShift_two_iff`, `AddAction.prolongationRel_top_refl_zmod_two_ne_univ`, `Dynamics.isClassicalRP_int_sqIccOne_zero_half`, `Dynamics.not_regionallyProximal_int_sqIccOne_zero_half`.

**Sources**: [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Host, Kra & Maass 2010](https://arxiv.org/abs/0905.3098), *Nilsequences and a structure theorem for topological dynamical systems*


### Regular Ultrafilters and the Canonical Universal Ambit

`PaperLib.Dynamics.Minimal.RegularUltrafilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/RegularUltrafilter.lean) · 39 public theorems · 14 definitions · 1,375 lines

This module develops the theory of regular ultrafilters on a topological additive group $G$ (Samuel, 1948; Ellis, 1969; Auslander, 1988) and constructs an explicit pointed equivariant homeomorphism between the space of regular ultrafilters on $G$ and the canonical universal ambit `AddAction.UniversalAmbit`.

**Main declarations**

- `AddAction.StrongInclusion`: strong inclusion $F \Subset U$ between a closed set $F$ and an open set $U$ in a topological additive group $G$.
- `AddAction.exists_rightUniformCont_of_strongInclusion`: Urysohn-type lemma producing a right uniformly continuous function $f : G \to [0, 1]$ separating $F$ and $U^c$ whenever $F \Subset U$.
- `AddAction.RegularUltrafilter`: regular ultrafilters of nonempty open subsets of $G$.
- `AddAction.RegularUltrafilter.principal`, `AddAction.RegularUltrafilter.leftTranslate`: principal regular ultrafilters and the left $G$-action by translation.
- `AddAction.RegularUltrafilter.basicOpen`, `AddAction.RegularUltrafilter.isTopologicalBasis_basicOpen`, `AddAction.RegularUltrafilter.instT2Space`, `AddAction.RegularUltrafilter.instCompactSpace`, `AddAction.RegularUltrafilter.instContinuousVAdd`: compact Hausdorff $G$-flow structure on `RegularUltrafilter G`.
- `AddAction.RegularUltrafilter.toUniversalAmbit`, `AddAction.RegularUltrafilter.fromUniversalAmbit`, `AddAction.RegularUltrafilter.homeomorphUniversalAmbit`, `AddAction.RegularUltrafilter.ambitEquivUniversalAmbit`, `AddAction.isUniversalAmbit_regularUltrafilter`: isomorphism with `AddAction.UniversalAmbit` and universality of `(RegularUltrafilter G, principal 0)`.

**Sources**: [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Samuel 1948](https://doi.org/10.1090/s0002-9947-1948-0025717-6), *Ultrafilters and Compactification of Uniform Spaces*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Ellis 1969](https://openalex.org/W586687313), *Lectures on Topological Dynamics*; [Brook 1970](https://doi.org/10.1007/bf01691107), *A construction of the greatest ambit*


### Stabilizer Uniformly Recurrent Subgroups and Invariant Random Subgroups

`PaperLib.Dynamics.Minimal.StabilizerURS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/StabilizerURS.lean) · 55 public theorems · 7 definitions · 881 lines

This module develops the Borel measurable structure and discrete-group geometry of the Chabauty space `TopologicalGroup.ChabautySubgroups G`, Borel measurability of the stabilizer map `TopologicalGroup.stabilizerMap`, uniformly recurrent subgroups (`TopologicalGroup.IsURS`) and invariant random subgroups (`TopologicalGroup.IsIRS`), the Glasner–Weiss stabilizer uniformly recurrent subgroup (`MulAction.stabilizerURS`) of a minimal compact Hausdorff dynamical system, the characterization of topological freeness via triviality of the stabilizer uniformly recurrent subgroup, and the stabilizer invariant random subgroup (`MulAction.stabilizerIRS`) together with support inclusion (`MulAction.stabilizerURS_subset_support_stabilizerIRS`) and the characterization of essential freeness.

**Main declarations**

- `TopologicalGroup.ChabautySubgroups.instMeasurableSpace`, `TopologicalGroup.ChabautySubgroups.instBorelSpace`: Borel measurable structure on `ChabautySubgroups G`.
- `TopologicalGroup.ChabautySubgroups.orderIsoSubgroup`, `TopologicalGroup.ChabautySubgroups.orderIsoSubgroup_smul`, `TopologicalGroup.ChabautySubgroups.isClopen_setOf_mem`, `TopologicalGroup.ChabautySubgroups.isClosedEmbedding_decide_mem`, `TopologicalGroup.ChabautySubgroups.instTotallyDisconnectedSpace`, `TopologicalGroup.ChabautySubgroups.countable_iff`: discrete-group order isomorphism with `Subgroup G`, conjugation equivariance, clopen evaluation sets, closed embedding into `G → Bool`, total disconnectedness, and countability equivalence.
- `TopologicalGroup.measurable_stabilizerMap`, `TopologicalGroup.measurable_orderIsoSubgroup_symm_stabilizer`: Borel measurability of the stabilizer map on locally compact second-countable groups and countable discrete groups.
- `TopologicalGroup.IsURS`, `TopologicalGroup.trivialURS`, `TopologicalGroup.isURS_trivialURS`, `TopologicalGroup.IsIRS`, `TopologicalGroup.trivialIRS`, `TopologicalGroup.isIRS_trivialIRS`: uniformly recurrent subgroups and invariant random subgroups on `ChabautySubgroups G`.
- `MulAction.stabilizerURS`, `MulAction.stabilizerURS_subset_of_isClosed_invariant`, `MulAction.isURS_stabilizerURS`, `MulAction.eq_stabilizerURS_of_isURS_subset`, `MulAction.existsUnique_isURS_subset_closure_range_stabilizerMap`: Glasner–Weiss existence and uniqueness of the stabilizer uniformly recurrent subgroup inside the closure of the range of `stabilizerMap G`.
- `MulAction.stabilizerURS_eq_trivialURS_iff_exists_stabilizer_eq_bot`, `MulAction.stabilizerURS_eq_trivialURS_iff_isTopologicallyFree`, `MulAction.isTopologicallyFree_iff_exists_stabilizer_eq_bot`, `MulAction.isTopologicallyFree_tfae`: equivalence between topological freeness, triviality of the stabilizer uniformly recurrent subgroup, and existence of a point with trivial stabilizer.
- `MulAction.stabilizerIRS`, `MulAction.isIRS_stabilizerIRS`, `MulAction.stabilizerURS_subset_support_stabilizerIRS`, `MulAction.stabilizerIRS_eq_trivialIRS_iff_isEssentiallyFree`, `MulAction.stabilizerURS_eq_trivialURS_of_stabilizerIRS_eq_trivialIRS`: stabilizer invariant random subgroup, support inclusion for minimal compact systems, essential freeness equivalence, and deduction of triviality of the stabilizer uniformly recurrent subgroup.

**Sources**: [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Glasner & Weiss 2015](https://doi.org/10.1090/conm/631/12596), *Uniformly recurrent subgroups*; [Le Boudec & Bon 2018](https://doi.org/10.24033/asens.2361), *Subgroup dynamics and C*-simplicity of groups of homeomorphisms*


### Orbit-Distal Points, Point-Distal Flows, and Strictly Almost-Isometric Towers

`PaperLib.Dynamics.Minimal.StrictlyAI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/StrictlyAI.lean) · 44 public theorems · 8 definitions · 896 lines

This module develops orbit-distal points, point-distal flows, factor extensions, and transfinite strictly almost-isometric (`AI`) inverse-system towers on compact uniform and metrizable spaces, under standard Lean axioms:

1. **Orbit-distal points and point-distal flows**: almost periodicity, Ellis idempotent and Hindman finite-product characterizations, and equivariant continuous persistence.
2. **Factor maps and semi-openness**: nonempty interior of images of closed neighborhoods and preimage preservation of dense subsets on minimal compact Hausdorff group actions.
3. **Almost one-to-one and isometric extensions**: distal lifting, residual dense $G_\delta$ singleton-fiber loci, and fiberwise metric topology compatibility.
4. **Strictly almost-isometric towers**: ordinal inverse systems and residual distality.

**Main declarations**

- `MulAction.IsOrbitDistalPt`, `MulAction.IsPointDistal`, `MulAction.IsFactorMap`, `MulAction.IsAlmostOneToOneFactor`, `MulAction.IsIsometricFactor`, `MulAction.StrictlyAITower`, `MulAction.IsStrictlyAI`.
- `MulAction.isOrbitDistalPt_iff_forall_isIdempotentElem_ellisSemigroup`, `MulAction.isOrbitDistalPt_iff_forall_nhds_hindman_fp`, `MulAction.IsOrbitDistalPt.map_of_continuous`, `MulAction.IsFactorMap.dense_preimage`, `MulAction.IsAlmostOneToOneFactor.isGδ_unique_fiber`, `MulAction.IsDistalPt.of_isIsometricFactor`, `MulAction.IsStrictlyAI.exists_dense_isGδ_isDistalPt`, `MulAction.IsStrictlyAI.isPointDistal`.

**Sources**: [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Veech 1970](https://doi.org/10.2307/2373504), *Point-Distal Flows*; [Ellis 1973](https://doi.org/10.1090/s0002-9947-1973-0350712-1), *The Veech Structure Theorem*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*


### Universal Minimal Flows and Extremely Amenable Stabilizers

`PaperLib.Dynamics.Minimal.Universal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/Universal.lean) · 39 public theorems · 7 definitions · 1,014 lines

This module develops the theory of universal minimal flows (`MulAction.IsUniversalMinimalFlow`) for topological monoid and group actions on compact Hausdorff spaces, together with their relationship to coalescence, stabilizer fixed points, and extreme amenability (`TauCeti.IsExtremelyAmenable`):

1. **Universal Minimal Flows**: definition and basic API (`MulAction.IsUniversalMinimalFlow`, `_def`, `_iff`, accessors, automatic surjectivity constructor, invariance under equivariant homeomorphisms, and `ULift` target-universe transfer).
2. **Transitive Actions and the Stabilizer Fixed-Point Criterion**: if the orbit map $g \mapsto g \cdot x_0$ is a quotient map (in particular, for any transitive continuous action on a compact discrete space), then $X$ is a universal minimal flow of $G$ if and only if for every nonempty compact Hausdorff minimal $G$-flow $Y$, the stabilizer $\mathrm{Stab}_G(x_0)$ fixes a point of $Y$. Every compact Hausdorff topological group $G$ acting on itself by left multiplication is a universal minimal flow of $G$.
3. **Coalescence and Uniqueness**: any finite system is coalescent (`MulAction.isCoalescent_of_finite`), and any coalescent (in particular finite) universal minimal flow is unique up to $G$-equivariant homeomorphism.
4. **Extreme Amenability and Stabilizer Criteria**: fixed-point theorem on compact Hausdorff flows for `TauCeti.IsExtremelyAmenable` via Gelfand duality on $C(Y, \mathbb{C})$, equivalence between extreme amenability, the fixed-point property on compact Hausdorff flows, and triviality of the universal minimal flow (`PUnit`), target-universe reduction for topological groups via the Samuel compactification `WeakDual.characterSpace ℂ (TauCeti.ComplexUCB G)`, and the transitive extremely amenable stabilizer theorem for universal minimal flows.
5. **Concrete and `[Nontrivial]` Witnesses**: trivial universal minimal flow on indiscrete `Multiplicative ℤ`, nontrivial finite universal minimal flow on `Multiplicative (ZMod 2)`, failure of `PUnit` to be universal for discrete `Multiplicative (ZMod 2)`, a nontrivial finite minimal `Multiplicative (ZMod 4)`-flow (`Multiplicative (ZMod 2)`) that is not universal, non-minimality vs universality separation, and concrete uniqueness between `Multiplicative (ZMod 2)` and `ZMod 2`.

**Main declarations**

- `MulAction.IsUniversalMinimalFlow`, `MulAction.isUniversalMinimalFlow_def`, `MulAction.isUniversalMinimalFlow_iff`, `MulAction.IsUniversalMinimalFlow.of_equivariant_homeomorph`, `MulAction.IsUniversalMinimalFlow.of_ulift_target`: universal minimal flows and basic persistence.
- `MulAction.isUniversalMinimalFlow_of_isQuotientMap_orbit_of_stabilizer_fixedPoint`, `MulAction.isUniversalMinimalFlow_iff_of_isQuotientMap_orbit`, `MulAction.isUniversalMinimalFlow_of_isPretransitive_of_discrete`, `MulAction.isUniversalMinimalFlow_iff_of_isPretransitive_of_discrete`, `MulAction.isUniversalMinimalFlow_self_of_compactSpace`: quotient-orbit and discrete-transitive stabilizer criteria for universal minimal flows.
- `MulAction.isCoalescent_of_finite`, `MulAction.IsUniversalMinimalFlow.exists_equivariant_homeomorph_of_isCoalescent`, `MulAction.IsUniversalMinimalFlow.exists_equivariant_homeomorph_of_finite`: coalescence and uniqueness of universal minimal flows up to equivariant homeomorphism.
- `MulAction.exists_fixedPoint_of_isExtremelyAmenable`, `MulAction.subsingleton_of_isMinimal_of_isExtremelyAmenable`, `MulAction.isExtremelyAmenable_iff_forall_compact_exists_fixedPoint`, `MulAction.isUniversalMinimalFlow_of_subsingleton_of_isExtremelyAmenable`, `MulAction.isExtremelyAmenable_iff_isUniversalMinimalFlow_punit`, `MulAction.subsingleton_of_isUniversalMinimalFlow_of_isExtremelyAmenable`, `MulAction.IsUniversalMinimalFlow.of_target_same_univ`, `MulAction.isUniversalMinimalFlow_of_isQuotientMap_of_isExtremelyAmenable_stabilizer`, `MulAction.isUniversalMinimalFlow_of_isPretransitive_of_isExtremelyAmenable_stabilizer`: extreme amenability fixed-point characterizations, Samuel universe reduction, and extremely amenable stabilizer criteria.
- `MulAction.exists_nontrivial_group_isUniversalMinimalFlow_punit`, `MulAction.isUniversalMinimalFlow_multiplicative_zmod_two`, `MulAction.not_isUniversalMinimalFlow_punit_multiplicative_zmod_two`, `MulAction.exists_nontrivial_isMinimal_not_isUniversalMinimalFlow`, `MulAction.exists_nontrivial_isUniversalMinimalFlow_and_uniqueness`: concrete and `[Nontrivial]` separation and uniqueness witnesses.

**Sources**: [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Kechris, Pestov & Todorcevic 2005](https://doi.org/10.1007/s00039-005-0503-1), *Fraïssé Limits, Ramsey Theory, and topological dynamics of automorphism groups*; [Sokić 2012](https://doi.org/10.1007/s11856-012-0101-5), *Ramsey property, ultrametric spaces, finite posets, and universal minimal flows*; [Samuel 1948](https://doi.org/10.1090/s0002-9947-1948-0025717-6), *Ultrafilters and Compactification of Uniform Spaces*


### Universal Ambits and Universal Minimal Flows

`PaperLib.Dynamics.Minimal.UniversalAmbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Minimal/UniversalAmbit.lean) · 56 public theorems · 23 definitions · 1,266 lines

This module develops the theory of $G$-ambits, pointed equivariant morphisms and isomorphisms, universal ambits, and universal minimal flows for topological additive groups $G$ (Brook, 1970; Ellis, 1969; Auslander, 1988). It establishes:

1. Pointed topological $G$-spaces with a dense basepoint orbit (`AddAction.IsAmbit`), pointed continuous equivariant maps (`AddAction.AmbitHom`) with uniqueness on dense orbits and automatic surjectivity onto compact Hausdorff ambits, and pointed equivariant homeomorphisms (`AddAction.AmbitEquiv`).
2. Universal $G$-ambits (`AddAction.IsUniversalAmbit`), their essential uniqueness up to `AddAction.AmbitEquiv`, and their invariance under `AddAction.AmbitEquiv`.
3. The canonical universal ambit `AddAction.UniversalAmbit` constructed as the closure of the canonical image of $G$ in $[0, 1]^{\mathrm{RUC}(G, [0, 1])}$, equipped with its compact Hausdorff topology and jointly continuous left $G$-action (`AddAction.RightUniformCont`, `AddAction.universalAmbitUnit`, `AddAction.universalAmbitBase`, `AddAction.isUniversalAmbit_universalAmbit`).
4. Universal minimal $G$-flows (`AddAction.IsUniversalMinimalFlow`), the theorem that every minimal closed $G$-invariant subset of a universal ambit is a universal minimal flow (`AddAction.IsUniversalAmbit.isUniversalMinimalFlow_subtype`), existence of universal minimal flows (`AddAction.exists_universalMinimalFlow`), and uniqueness up to equivariant homeomorphism (`AddAction.IsUniversalMinimalFlow.exists_equiv`).

**Main declarations**

- `AddAction.IsAmbit`, `AddAction.isAmbit_def`, `AddAction.isAmbit_iff`, `AddAction.IsAmbit.dense_orbit`, `AddAction.IsAmbit.closure_orbit_eq`, `AddAction.IsAmbit.of_isMinimal`: pointed topological spaces with a dense orbit.
- `AddAction.AmbitHom`, `AddAction.AmbitHom.id`, `AddAction.AmbitHom.comp`, `AddAction.AmbitHom.ext_of_isAmbit`, `AddAction.AmbitHom.surjective_of_isAmbit`: pointed continuous equivariant morphisms.
- `AddAction.AmbitEquiv`, `AddAction.AmbitEquiv.refl`, `AddAction.AmbitEquiv.symm`, `AddAction.AmbitEquiv.trans`, `AddAction.AmbitEquiv.toAmbitHom`, `AddAction.AmbitEquiv.ambitEquivOfInjective`, `AddAction.AmbitEquiv.ambitEquivOfBijective`, `AddAction.AmbitEquiv.ambitEquivOfHomOfHom`: pointed equivariant homeomorphisms.
- `AddAction.IsUniversalAmbit`, `AddAction.IsUniversalAmbit.ambitEquiv_of_isUniversalAmbit`, `AddAction.IsUniversalAmbit.of_ambitEquiv`: universal $G$-ambits and their uniqueness.
- `AddAction.RightUniformCont`, `AddAction.UniversalAmbit`, `AddAction.universalAmbitUnit`, `AddAction.universalAmbitBase`, `AddAction.isUniversalAmbit_universalAmbit`: canonical construction of the universal $G$-ambit for any topological additive group $G$.
- `AddAction.IsUniversalMinimalFlow`, `AddAction.subtypeAddAction`, `AddAction.subtypeContinuousVAdd`, `AddAction.IsMinimalSet.isMinimal_subtype`, `AddAction.IsUniversalAmbit.isUniversalMinimalFlow_subtype`, `AddAction.exists_universalMinimalFlow`, `AddAction.IsUniversalMinimalFlow.exists_equiv`: universal minimal $G$-flows, existence, and uniqueness up to equivariant homeomorphism.

**Sources**: [de Vries 1993](https://doi.org/10.1007/978-94-015-8171-4), *Elements of Topological Dynamics*; [Brook 1970](https://doi.org/10.1007/bf01691107), *A construction of the greatest ambit*; [Ellis 1969](https://openalex.org/W586687313), *Lectures on Topological Dynamics*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*


