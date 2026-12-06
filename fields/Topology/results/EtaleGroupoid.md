# Etale Groupoid

Area `PaperLib.Topology.EtaleGroupoid` of DeepMind's PaperLib: 7 modules, 657 public theorems, 130 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bisection` | 151 | Topological Groupoid Actions, Open Bisections, and Induced Partial Homeomorphisms |
| `Effective` | 36 | Effective Étale Groupoids, the Effective Unit Locus, and Joint Effectiveness |
| `GermGroupoid` | 75 | Bisection Genuine Actions and the Étale Groupoid of Germs |
| `OpenBisection` | 96 | Étale Groupoids, Open Bisections, Bisection Algebra, and Invariant Restrictions |
| `PartialAction` | 173 | Topological Partial Actions of Inverse Semigroups and Khrypchenko's Quotient |
| `PrefixAction` | 35 | Buss–Exel Globalization Correspondence for Topological Partial Actions |
| `PrefixExpansion` | 91 | Buss–Exel Prefix Expansions of Inverse Semigroups |

### Topological Groupoid Actions, Open Bisections, and Induced Partial Homeomorphisms

`PaperLib.Topology.EtaleGroupoid.Bisection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EtaleGroupoid/Bisection.lean) · 151 public theorems · 32 definitions · 1,285 lines

Flags: 1 formalization caveat

This module develops continuous left actions of topological groupoids on `Quiver.Total X`, the inverse monoid of open bisections of an étale topological groupoid, and the star-preserving monoid homomorphism from open bisections into opposite open partial homeomorphisms on the action space:

1. **Geometric groupoid product and reductions (`Quiver.Total`)**: left-action composition `Quiver.Total.geomComp` ($\xi \eta = \eta \mathbin{\gg} \xi$ for $d(\xi) = r(\eta)$), inversion `Quiver.Total.geomInv`, unit section `Quiver.Total.unit`, reductions $\Xi_M$, $\Xi^N$, $\Xi_M^N$ (`sourceSet`, `targetSet`, `reductionSet`), and setwise operations `setMul` and `setInv`.
2. **Continuous topological groupoid actions (`CategoryTheory.TopologicalGroupoidAction`)**: bundled continuous actions along $\rho : \Sigma \to X$, `IsSurjectiveAnchor`, `mkOfComposable`, setwise actions $\mathsf{A} \bullet M$ and $\xi \bullet M$, `OrbitRel`, `orbitSetoid`, $\mathfrak{O}_\sigma = \Xi_{\rho(\sigma)} \bullet \{\sigma\}$, closure of `IsInvariant` under union, intersection, complement, and `closure`, plus `unitSpaceAction` and `selfLeftAction`.
3. **Open bisections (`CategoryTheory.Bisection`)**: open arrow sets with injective source and target, forming a `Monoid`, `StarMul`, and `InverseSemigroup` without Hausdorffness via `TauCeti.eventually_exists_comp_eq`, with `star_mul_self`, `mul_star_self`, `opensOrderIsoIdempotents`, `naturalLE_iff_subset`, `exists_bisection_mem`, and the continuous unique source section `arrowAt`.
4. **Induced bisection partial homeomorphisms**: `bisectionPartialHomeomorph`, `bisectionOph`, and `bisectionMulHom : Bisection X →* (OpenPartialHomeo S)ᵐᵒᵖ`, with `[Nontrivial]` shift witnesses for `SingleObj (Multiplicative ℤ)` on `ℝ`.

**Main declarations**

- `Quiver.Total.geomComp`, `Quiver.Total.geomInv`, `Quiver.Total.unit`, `Quiver.Total.sourceSet`, `Quiver.Total.targetSet`, `Quiver.Total.reductionSet`, `Quiver.Total.setMul`, `Quiver.Total.setInv`.
- `CategoryTheory.TopologicalGroupoidAction`, `CategoryTheory.TopologicalGroupoidAction.IsSurjectiveAnchor`, `CategoryTheory.TopologicalGroupoidAction.mkOfComposable`, `CategoryTheory.TopologicalGroupoidAction.unitSpaceAction`, `CategoryTheory.TopologicalGroupoidAction.selfLeftAction`.
- `CategoryTheory.Bisection`, `CategoryTheory.Bisection.instMonoid`, `CategoryTheory.Bisection.instInverseSemigroup`, `CategoryTheory.Bisection.star_mul_self`, `CategoryTheory.Bisection.mul_star_self`, `CategoryTheory.Bisection.opensOrderIsoIdempotents`, `CategoryTheory.Bisection.naturalLE_iff_subset`, `CategoryTheory.Bisection.exists_bisection_mem`, `CategoryTheory.Bisection.arrowAt`, `CategoryTheory.Bisection.continuous_arrowAt`.
- `CategoryTheory.TopologicalGroupoidAction.bisectionPartialHomeomorph`, `CategoryTheory.TopologicalGroupoidAction.bisectionOph`, `CategoryTheory.TopologicalGroupoidAction.bisectionMulHom`, `CategoryTheory.TopologicalGroupoidAction.intShiftAction`.

**Literature-linked results**

- *theorem, exact match* — Continuous left actions of topological groupoids on Quiver.Total, orbits and invariant subsets, the inverse monoid of open bisections of an étale groupoid, and the star-monoid homomorphism into opposite open partial homeomorphisms. (151 declarations; Exel 2008; Steinberg 2010)

**Sources**: [Exel 2008](https://doi.org/10.1007/s00574-008-0080-7), *Inverse semigroups and combinatorial C*-algebras*; [Steinberg 2010](https://doi.org/10.1016/j.aim.2009.09.001), *A groupoid approach to discrete inverse semigroup algebras*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*; [Renault 1980](https://doi.org/10.1007/bfb0091072), *A Groupoid Approach to C*-Algebras*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*


### Effective Étale Groupoids, the Effective Unit Locus, and Joint Effectiveness

`PaperLib.Topology.EtaleGroupoid.Effective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EtaleGroupoid/Effective.lean) · 36 public theorems · 6 definitions · 979 lines

This module develops effectiveness and joint effectiveness for étale topological groupoids on `Quiver.Total C`, building on `PaperLib.Topology.EtaleGroupoid.OpenBisection` and `TauCeti.Topology.CategoryTheory.Groupoid.Effective`:

- **Effectiveness**: `TopologicalGroupoid.IsEffectiveGroupoid` asserts `ineffectiveArrows C = unitSet C`, and `TopologicalGroupoid.IsEffectiveAt` characterizes pointwise effectiveness at `x : C` via triviality of the ineffective kernel and via open bisections (`TopologicalGroupoid.isEffectiveAt_iff_bisection`).
- **The effective unit locus**: `TopologicalGroupoid.effectiveUnits C` ($G^{(0)}_{\mathrm{eff}}$) has open invariant complement (`TopologicalGroupoid.compl_effectiveUnits_eq`, `TopologicalGroupoid.isOpen_compl_effectiveUnits`, `TopologicalGroupoid.isInvariant_compl_effectiveUnits`), hence is closed and invariant (`TopologicalGroupoid.isClosed_effectiveUnits`, `TopologicalGroupoid.isInvariant_effectiveUnits`); open invariant subsets of `effectiveUnits C` yield effective étale full subgroupoids (`TopologicalGroupoid.isEffectiveGroupoid_fullSubcategory_of_isOpen_of_isInvariant`).
- **Joint effectiveness**: `TopologicalGroupoid.IsJointlyEffectiveAt` and `TopologicalGroupoid.IsJointlyEffectiveWhereEffective` require finitely many non-unit open bisections at `x` to admit a common source `y` at which every bisection moves `y`, equivalently within any open neighborhood of `x` (`TopologicalGroupoid.isJointlyEffectiveAt_iff_nhds`). This holds at every point of an open subset of `effectiveUnits C` in Hausdorff object spaces (hence in every effective étale groupoid with Hausdorff objects), and unconditionally when every isotropy group is trivial or infinite cyclic (`TopologicalGroupoid.isJointlyEffectiveWhereEffective_of_infiniteCyclic_isotropy`).
- **Concrete witnesses**: `[Nontrivial]` positive and negative witnesses on `UnitGroupoid Bool`, `SingleObj (Multiplicative ℤ)`, and the infinite-cyclic scaling action on `ℝ`.

**Main declarations**

- `TopologicalGroupoid.IsEffectiveGroupoid`, `TopologicalGroupoid.isEffectiveGroupoid_iff_subset`, `TopologicalGroupoid.IsEffectiveAt`, `TopologicalGroupoid.isEffectiveAt_iff_ineffectiveKernel_eq_bot`, `TopologicalGroupoid.isEffectiveAt_iff_bisection`.
- `TopologicalGroupoid.effectiveUnits`, `TopologicalGroupoid.compl_effectiveUnits_eq`, `TopologicalGroupoid.isOpen_compl_effectiveUnits`, `TopologicalGroupoid.isInvariant_compl_effectiveUnits`, `TopologicalGroupoid.isClosed_effectiveUnits`, `TopologicalGroupoid.isInvariant_effectiveUnits`, `TopologicalGroupoid.isEffectiveGroupoid_iff_forall_isEffectiveAt`, `TopologicalGroupoid.isEffectiveGroupoid_fullSubcategory_of_isOpen`, `TopologicalGroupoid.isEffectiveGroupoid_fullSubcategory_of_isOpen_of_isInvariant`.
- `TopologicalGroupoid.IsJointlyEffectiveAt`, `TopologicalGroupoid.isJointlyEffectiveAt_iff_nhds`, `TopologicalGroupoid.IsJointlyEffectiveWhereEffective`.
- `TopologicalGroupoid.isJointlyEffectiveAt_of_mem_open_subset_effectiveUnits`, `TopologicalGroupoid.IsEffectiveGroupoid.isJointlyEffectiveAt`, `TopologicalGroupoid.IsEffectiveGroupoid.isJointlyEffectiveWhereEffective`, `TopologicalGroupoid.isJointlyEffectiveWhereEffective_of_infiniteCyclic_aut`, `TopologicalGroupoid.isJointlyEffectiveWhereEffective_of_infiniteCyclic_isotropy`.
- `TopologicalGroupoid.exists_effective_unitGroupoid_bool_witness`, `TopologicalGroupoid.exists_nonEffective_oneObjectGroupoid_int_witness`, `TopologicalGroupoid.exists_infiniteCyclic_effective_real_witness`.

**Literature-linked results**

- *theorem, close match* — Effective étale topological groupoids, pointwise effectiveness via open bisections and triviality of the ineffective isotropy kernel, closedness and invariance of the effective unit locus, and joint effectiveness. (36 declarations; Steinberg 2015; Sims & Williams 2015)

**Sources**: [Steinberg 2015](https://doi.org/10.1016/j.jpaa.2015.08.006), *Simplicity, primitivity and semiprimitivity of étale groupoid algebras with applications to inverse semigroup algebras*; [Sims & Williams 2015](https://doi.org/10.1007/s10468-015-9573-4), *The Primitive Ideals of some Étale Groupoid C*-Algebras*; [Renault 1980](https://doi.org/10.1007/bfb0091072), *A Groupoid Approach to C*-Algebras*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*


### Bisection Genuine Actions and the Étale Groupoid of Germs

`PaperLib.Topology.EtaleGroupoid.GermGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EtaleGroupoid/GermGroupoid.lean) · 75 public theorems · 24 definitions · 881 lines

Flags: 1 formalization caveat

This module bridges continuous actions of étale topological groupoids with topological inverse semigroup actions in both directions:

1. **Bundled bisection `GenuineAction` (`CategoryTheory.TopologicalGroupoidAction`)**: for any continuous action $\kappa$ of an étale topological groupoid `X` on `S`, `κ.bisectionMulHom` packages into `TopologicalGroupoidAction.bisectionGenuineAction` whose domains, images, pointwise evaluations, orbit relation, orbits, and invariant subsets match those of $\kappa$.
2. **Action domain and algebraic germ calculus (`InverseSemigroup.WeakPartialAction`)**: for any weak topological partial action $\theta$ of an inverse semigroup `S` on `X`, we define `ActionDom` ($\mathcal{S} \mathbin{\square} X$), `actionAnchor` ($\Theta$), `GermRel`, and `GermSpace`, prove $E$-unitary independence (`germRel_iff_minGroupCon`) and group triviality (`germRel_ofGroup_iff`), and establish `germSource`, `germTarget`, `germAnchor`, `germUnit`, `germInv`, and `germComp` with full groupoid laws.
3. **Étale topological groupoid of germs (`InverseSemigroup.GermGroupoid`)**: for `θ : PartialAction S X`, basic germ neighborhoods `basicGermSet s U` form a `TopologicalSpace.IsTopologicalBasis` on `θ.GermSpace`, equipping `GermGroupoid θ` with `TauCeti.IsTopologicalGroupoid` and `CategoryTheory.IsEtaleCategory` instances whose unit-space action recovers `θ.OrbitRel` and `θ.IsInvariant`, illustrated on `bicyclicGenuineAction`.

**Main declarations**

- `TopologicalGroupoidAction.bisectionGenuineAction`, `bisectionGenuineAction_dom`, `bisectionGenuineAction_im`, `bisectionGenuineAction_act`, `bisectionGenuineAction_orbit`, `bisectionGenuineAction_isInvariant_iff`.
- `WeakPartialAction.ActionDom`, `WeakPartialAction.actionAnchor`, `WeakPartialAction.GermRel`, `WeakPartialAction.GermSpace`, `WeakPartialAction.germMk`, `WeakPartialAction.germRel_iff_minGroupCon`, `WeakPartialAction.germRel_ofGroup_iff`, `WeakPartialAction.germSource`, `WeakPartialAction.germTarget`, `WeakPartialAction.germAnchor`, `WeakPartialAction.germUnit`, `WeakPartialAction.germInv`, `WeakPartialAction.germComp`.
- `InverseSemigroup.GermGroupoid`, `GermGroupoid.totalEquiv`, `GermGroupoid.totalHomeomorph`, `PartialAction.isTopologicalBasis_germBasis`, `InverseSemigroup.instIsTopologicalGroupoidGermGroupoid`, `InverseSemigroup.instIsEtaleCategoryGermGroupoid`, `GermGroupoid.unitSpaceAction_orbitRel_iff`, `GermGroupoid.unitSpaceAction_isInvariant_preimage_iff`.

**Literature-linked results**

- *theorem, exact match* — Bundled genuine inverse semigroup action induced by open bisections of an étale groupoid action, and construction of the étale topological groupoid of germs of a partial inverse semigroup action with homeomorphic unit space. (75 declarations; Exel 2008; Steinberg 2010; Lawson, Margolis & Steinberg 2013)

**Sources**: [Exel 2008](https://doi.org/10.1007/s00574-008-0080-7), *Inverse semigroups and combinatorial C*-algebras*; [Steinberg 2010](https://doi.org/10.1016/j.aim.2009.09.001), *A groupoid approach to discrete inverse semigroup algebras*; [Lawson, Margolis & Steinberg 2013](https://doi.org/10.1017/s144678871200050x), *The étale groupoid of an inverse semigroup as a groupoid of filters*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*


### Étale Groupoids, Open Bisections, Bisection Algebra, and Invariant Restrictions

`PaperLib.Topology.EtaleGroupoid.OpenBisection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EtaleGroupoid/OpenBisection.lean) · 96 public theorems · 11 definitions · 1,070 lines

Flags: 1 formalization caveat

This module develops foundational reusable infrastructure for étale topological groupoids on `Quiver.Total C` (`TopologicalGroupoid.IsEtaleGroupoid`), their unit locus (`TopologicalGroupoid.unitSet`), open bisections (`TopologicalGroupoid.IsBisection`, `TopologicalGroupoid.IsOpenBisection`) and associated open partial homeomorphisms (`TopologicalGroupoid.IsOpenBisection.toOpenPartialHomeomorph`), the inverse-monoid algebra of bisections (`invArrows`, `mulArrows`, `powArrows`), and invariant subsets (`TopologicalGroupoid.IsInvariant`) with étale and locally compact full-subcategory restrictions.

**Main declarations**

- `TopologicalGroupoid.IsEtaleGroupoid`, `TopologicalGroupoid.isEtaleGroupoid_iff`, `TopologicalGroupoid.IsEtaleGroupoid.isLocalHomeomorph_target`, `TopologicalGroupoid.IsEtaleGroupoid.isOpenMap_source`, `TopologicalGroupoid.IsEtaleGroupoid.isOpenMap_target`: étale topological groupoid mixin and basic maps.
- `TopologicalGroupoid.unitSet`, `TopologicalGroupoid.mem_unitSet_iff`, `TopologicalGroupoid.isOpen_unitSet`, `TopologicalGroupoid.isClosed_unitSet`, `TopologicalGroupoid.isClopen_unitSet`: the unit space inside `Quiver.Total C`.
- `TopologicalGroupoid.IsBisection`, `TopologicalGroupoid.IsOpenBisection`, `TopologicalGroupoid.IsOpenBisection.inter`, `TopologicalGroupoid.IsOpenBisection.sdiff_unitSet`, `TopologicalGroupoid.exists_isOpenBisection_mem_nhds`, `TopologicalGroupoid.exists_isOpenBisection_mem_subset`, `TopologicalGroupoid.IsOpenBisection.toOpenPartialHomeomorph`: bisections, existence near any arrow, and induced open partial homeomorphisms on objects.
- `invArrows`, `mulArrows`, `powArrows`, `TopologicalGroupoid.IsOpenBisection.invArrows`, `TopologicalGroupoid.IsOpenBisection.mulArrows`, `TopologicalGroupoid.IsOpenBisection.powArrows`, `TopologicalGroupoid.pow_mem_powArrows`, `TopologicalGroupoid.exists_isOpen_powArrows_subset`: inversion, multiplication, powers, and endpoint iterates on bisections.
- `TopologicalGroupoid.IsInvariant`, `TopologicalGroupoid.IsInvariant.isClosedUnderIsomorphisms`, `TopologicalGroupoid.isEtaleGroupoid_fullSubcategory_of_isOpen`, `TopologicalGroupoid.isEtaleGroupoid_fullSubcategory_of_isInvariant`, `TopologicalGroupoid.locallyCompactSpace_total_fullSubcategory_of_isOpen`, `TopologicalGroupoid.locallyCompactSpace_total_fullSubcategory_of_isClosed`: invariant subsets and full restrictions.

**Literature-linked results**

- *theorem, exact match* — Étale topological groupoids on Quiver.Total, clopenness of the unit locus, open bisections and induced open partial homeomorphisms, bisection inversion/multiplication/powers, and invariant object subsets. (96 declarations; Exel 2008; Steinberg 2015)

**Sources**: [Exel 2008](https://doi.org/10.1007/s00574-008-0080-7), *Inverse semigroups and combinatorial C*-algebras*; [Steinberg 2015](https://doi.org/10.1016/j.jpaa.2015.08.006), *Simplicity, primitivity and semiprimitivity of étale groupoid algebras with applications to inverse semigroup algebras*; [Renault 1980](https://doi.org/10.1007/bfb0091072), *A Groupoid Approach to C*-Algebras*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*


### Topological Partial Actions of Inverse Semigroups and Khrypchenko's Quotient

`PaperLib.Topology.EtaleGroupoid.PartialAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EtaleGroupoid/PartialAction.lean) · 173 public theorems · 37 definitions · 1,403 lines

Flags: 1 formalization caveat

This module develops topological weak partial actions, partial actions, and genuine actions of inverse semigroups on topological spaces via open partial homeomorphisms, their pointwise and relational calculus, applicable sets and pointwise germ equivalences, orbits and invariant subsets, and Khrypchenko's quotient construction along idempotent-pure congruences:

1. **Opposite pseudogroup `(PaperLib.OpenPartialHomeo X)ᵐᵒᵖ`**: equips `(PaperLib.OpenPartialHomeo X)ᵐᵒᵖ` (functional right-to-left composition) with `SupSet` and `Pseudogroup` instances and identifies `NaturalLE` with graph inclusion `≤`.
2. **Bundled topological partial actions**: defines `InverseSemigroup.WeakPartialAction`, `InverseSemigroup.PartialAction`, and `InverseSemigroup.GenuineAction`, together with `IsGenuine` equivalences.
3. **Pointwise, set-image, subspace-homeomorphism, and constructor API**: guarded evaluation `WeakPartialAction.act`, open domain/image calculus, set images, subspace homeomorphisms `WeakPartialAction.homeomorph`, `ext_act`, constructors from `OpenPartialHomeomorph` families, and `GenuineAction.ofContinuousMulAction` on `InverseSemigroup.ofGroup G`.
4. **Applicable sets, pointwise germ equivalence, orbits, and invariant sets**: `WeakPartialAction.applicable`, `WeakPartialAction.ApplicableRel`, `WeakPartialAction.ApplicableQuot`, collapse to `minGroupCon` for $E$-unitary inverse semigroups, `WeakPartialAction.OrbitRel`, and closure of `WeakPartialAction.IsInvariant` under boolean operations and topological `closure`.
5. **Khrypchenko's quotient construction**: descends any `WeakPartialAction S X` along an idempotent-pure congruence `c : Con S` via compatible joins in `(PaperLib.OpenPartialHomeo X)ᵐᵒᵖ` (`WeakPartialAction.quotientWeakAction`), proves uniqueness (`WeakPartialAction.existsUnique_quotientWeakAction`), upgrades under domain monotonicity (`WeakPartialAction.quotientPartialAction`), and constructs the unconditional maximal group quotient partial action `WeakPartialAction.maxGroupQuotientAction` for $E$-unitary `S`.
6. **Concrete `[Nontrivial]` witnesses**: constructs the faithful shift `GenuineAction` of `Semigroup.BicyclicMonoid` on `ℕ`.

**Main declarations**

- `OpenPartialHomeo.instSupSetMulOpposite`, `OpenPartialHomeo.instPseudogroupMulOpposite`, `OpenPartialHomeo.naturalLE_mulOpposite_iff_le`.
- `InverseSemigroup.WeakPartialAction`, `InverseSemigroup.PartialAction`, `InverseSemigroup.GenuineAction`, `InverseSemigroup.GenuineAction.toPartialAction`, `InverseSemigroup.PartialAction.isGenuineEquivGenuineAction`.
- `InverseSemigroup.WeakPartialAction.dom`, `InverseSemigroup.WeakPartialAction.im`, `InverseSemigroup.WeakPartialAction.act`, `InverseSemigroup.WeakPartialAction.image`, `InverseSemigroup.WeakPartialAction.homeomorph`, `InverseSemigroup.WeakPartialAction.ofOpenPartialHomeomorph`, `InverseSemigroup.PartialAction.ofOpenPartialHomeomorph`, `InverseSemigroup.GenuineAction.ofOpenPartialHomeomorph`, `InverseSemigroup.GenuineAction.ofContinuousMulAction`.
- `InverseSemigroup.WeakPartialAction.applicable`, `InverseSemigroup.WeakPartialAction.ApplicableRel`, `InverseSemigroup.WeakPartialAction.applicableSetoid`, `InverseSemigroup.WeakPartialAction.ApplicableQuot`, `InverseSemigroup.WeakPartialAction.minGroupCon_iff_applicableRel`, `InverseSemigroup.WeakPartialAction.OrbitRel`, `InverseSemigroup.WeakPartialAction.orbitSetoid`, `InverseSemigroup.WeakPartialAction.IsInvariant`.
- `InverseSemigroup.WeakPartialAction.quotientWeakAction`, `InverseSemigroup.WeakPartialAction.existsUnique_quotientWeakAction`, `InverseSemigroup.WeakPartialAction.quotientPartialAction`, `InverseSemigroup.WeakPartialAction.maxGroupQuotientAction`.
- `InverseSemigroup.bicyclicGenuineAction`, `InverseSemigroup.bicyclicGenuineAction_injective`.

**Literature-linked results**

- *theorem, close match* — Pseudogroup structure on opposite open partial homeomorphisms, weak partial, partial, and genuine topological actions of inverse semigroups, applicable sets and germ quotients, orbits, and quotient actions along idempotent-pure congruences. (173 declarations; Exel 1998; Exel 2008; Buss & Exel 2012; Khrypchenko & Novikov 2018)

**Sources**: [Exel 1998](https://doi.org/10.1090/s0002-9939-98-04575-4), *Partial actions of groups and actions of inverse semigroups*; [Exel 2008](https://doi.org/10.1007/s00574-008-0080-7), *Inverse semigroups and combinatorial C*-algebras*; [Buss & Exel 2012](https://doi.org/10.1215/ijm/1399395828), *Inverse semigroup expansions and their actions on C*-algebras*; [Khrypchenko & Novikov 2018](https://doi.org/10.1017/s1446788717000167), *Reflectors and globalizations of partial actions of groups*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*


### Buss–Exel Globalization Correspondence for Topological Partial Actions

`PaperLib.Topology.EtaleGroupoid.PrefixAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EtaleGroupoid/PrefixAction.lean) · 35 public theorems · 3 definitions · 480 lines

This module establishes the Buss–Exel bijection between topological partial actions of an inverse semigroup $\mathcal{A}$ on an arbitrary topological space $X$ (`InverseSemigroup.PartialAction A X`) and genuine topological actions of its prefix expansion $\mathcal{S}_{\mathcal{A}}$ on $X$ (`InverseSemigroup.GenuineAction (PrefixExpansion A) X`), together with explicit domain, image, pointwise evaluation, orbit, and invariant-set formulas:

1. **Action lifts and restrictions (`PartialAction.toPrefixGenuineAction`, `GenuineAction.ofPrefixPartialAction`, `PrefixExpansion.partialActionEquivGenuineAction`)**: lifts any `PartialAction A X` along `PrefixExpansion.strongPremorphismEquivMulHom` to a `GenuineAction (PrefixExpansion A) X` and restricts any genuine action of `PrefixExpansion A` along `PrefixExpansion.of` to a `PartialAction A X`, proving equivalence of idempotent non-degeneracy via `PrefixExpansion.naturalLE_of_val`.
2. **Generator, idempotent, normal-form, and general evaluation formulas**: identifies the lifted action on `PrefixExpansion.of a`, on `PrefixExpansion.eps c` (acting as the open partial identity on `ϑ.im c`), on `PrefixExpansion.listEpsMul l a`, and on an arbitrary element `x : PrefixExpansion A` (`dom_toPrefixGenuineAction`, `im_toPrefixGenuineAction`, `act_toPrefixGenuineAction`).
3. **Orbit and invariant-set preservation**: proves that a partial action `ϑ` and its prefix globalization `ϑ.toPrefixGenuineAction` induce identical orbit relations, orbits, and invariant subsets on $X$, with concrete `[Nontrivial]` specialization to `Semigroup.BicyclicMonoid` on `ℕ`.

**Main declarations**

- `InverseSemigroup.PartialAction.toPrefixGenuineAction`, `InverseSemigroup.GenuineAction.ofPrefixPartialAction`, `InverseSemigroup.PrefixExpansion.partialActionEquivGenuineAction`.
- `InverseSemigroup.PartialAction.oph_toPrefixGenuineAction_of`, `InverseSemigroup.PartialAction.dom_toPrefixGenuineAction_of`, `InverseSemigroup.PartialAction.im_toPrefixGenuineAction_of`, `InverseSemigroup.PartialAction.act_toPrefixGenuineAction_of`.
- `InverseSemigroup.PartialAction.oph_toPrefixGenuineAction_eps`, `InverseSemigroup.PartialAction.dom_toPrefixGenuineAction_eps`, `InverseSemigroup.PartialAction.im_toPrefixGenuineAction_eps`, `InverseSemigroup.PartialAction.act_toPrefixGenuineAction_eps`.
- `InverseSemigroup.PartialAction.dom_toPrefixGenuineAction_listEpsMul`, `InverseSemigroup.PartialAction.dom_toPrefixGenuineAction`, `InverseSemigroup.PartialAction.im_toPrefixGenuineAction`, `InverseSemigroup.PartialAction.act_toPrefixGenuineAction`.
- `InverseSemigroup.PartialAction.orbitRel_toPrefixGenuineAction_iff`, `InverseSemigroup.PartialAction.orbit_toPrefixGenuineAction`, `InverseSemigroup.PartialAction.isInvariant_toPrefixGenuineAction_iff`.

**Literature-linked results**

- *theorem, exact match* — Buss–Exel globalization bijection between topological partial actions of an inverse semigroup A on X and genuine topological actions of its prefix expansion SA on X, preserving orbits and invariant subsets. (35 declarations; Buss & Exel 2012; Lawson, Margolis & Steinberg 2006)

**Sources**: [Buss & Exel 2012](https://doi.org/10.1215/ijm/1399395828), *Inverse semigroup expansions and their actions on C*-algebras*; [Lawson, Margolis & Steinberg 2006](https://doi.org/10.1017/s1446788700013082), *Expansions of inverse semigroups*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*


### Buss–Exel Prefix Expansions of Inverse Semigroups

`PaperLib.Topology.EtaleGroupoid.PrefixExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EtaleGroupoid/PrefixExpansion.lean) · 91 public theorems · 17 definitions · 1,372 lines

This module constructs the Buss–Exel prefix expansion $\mathcal{S}_{\mathcal{A}}$ (`InverseSemigroup.PrefixExpansion A`) of an arbitrary inverse semigroup $\mathcal{A}$ (Buss–Exel 2012, Section 2; Lawson–Margolis–Steinberg 2006) without requiring decidable equality on $\mathcal{A}$, and develops its normal form, universal mapping property, generator-and-relations presentation, and $E$-unitary characterization:

1. **Normal-form carrier and inverse semigroup structure (`InverseSemigroup.PrefixExpansion`)**: pairs $(F, a)$ with $F \subseteq \mathcal{A}$ finite, $a, a a^* \in F$, and $c c^* = a a^*$ for all $c \in F$, under $(F, a)(G, b) = (e F \cup a G, a b)$ ($e = a b (a b)^*$) and $(F, a)^* = (a^* F, a^*)$, with $(F, a)(F, a)^* = (F, a a^*)$, idempotent criterion $a \in E(\mathcal{A})$, and natural order $(F, a) \le (G, b) \iff a \le b \land (a a^*) G \subseteq F$.
2. **Canonical generators, projection, generating idempotents, and normal form**: `PrefixExpansion.of`, `PrefixExpansion.proj`, `PrefixExpansion.eps`, and `PrefixExpansion.listEpsMul`, proving generator relations, idempotent absorption, commutation, and normal-form existence and uniqueness.
3. **Buss–Exel maps, universal property, and abstract presentation**: `PrefixExpansion.IsBussExelMap`, equivalence with `InverseSemigroup.IsStrongPremorphism`, `PrefixExpansion.lift`, `PrefixExpansion.liftEquiv`, `PrefixExpansion.strongPremorphismEquivMulHom`, and `InverseSemigroup.prefixPresentationMulEquiv`.
4. **Minimum group congruence, $E$-unitarity, and `[Nontrivial]` witnesses**: `PrefixExpansion.minGroupCon_iff`, `PrefixExpansion.maxGroupQuotientMulEquiv`, `PrefixExpansion.isEUnitary_iff`, and witnesses on `Semigroup.BicyclicMonoid` and `Semigroup.BrandtSemigroup (Multiplicative ℤ) (Fin 2)`.

**Main declarations**

- `InverseSemigroup.PrefixExpansion`, `InverseSemigroup.PrefixExpansion.instSemigroup`, `InverseSemigroup.PrefixExpansion.instStarMul`, `InverseSemigroup.PrefixExpansion.instInverseSemigroup`, `InverseSemigroup.PrefixExpansion.mem_idempotents_iff`, `InverseSemigroup.PrefixExpansion.naturalLE_iff`.
- `InverseSemigroup.PrefixExpansion.of`, `InverseSemigroup.PrefixExpansion.proj`, `InverseSemigroup.PrefixExpansion.eps`, `InverseSemigroup.PrefixExpansion.listEpsMul`, `InverseSemigroup.PrefixExpansion.eq_listEpsMul`, `InverseSemigroup.PrefixExpansion.listEpsMul_eq_iff`.
- `InverseSemigroup.PrefixExpansion.IsBussExelMap`, `InverseSemigroup.PrefixExpansion.isBussExelMap_iff_isStrongPremorphism`, `InverseSemigroup.PrefixExpansion.lift`, `InverseSemigroup.PrefixExpansion.hom_ext`, `InverseSemigroup.PrefixExpansion.liftEquiv`, `InverseSemigroup.PrefixExpansion.strongPremorphismEquivMulHom`.
- `InverseSemigroup.PrefixRel`, `InverseSemigroup.prefixCon`, `InverseSemigroup.PrefixPresentation`, `InverseSemigroup.prefixPresentationMulEquiv`.
- `InverseSemigroup.PrefixExpansion.minGroupCon_iff`, `InverseSemigroup.PrefixExpansion.maxGroupQuotientMulEquiv`, `InverseSemigroup.PrefixExpansion.isEUnitary_iff`.

**Literature-linked results**

- *theorem, exact match* — The Buss–Exel prefix expansion SA of an arbitrary inverse semigroup A: normal-form pairs (F, a), universal mapping property for Buss–Exel maps (strong premorphisms), generator-and-relations presentation, and E-unitarity criteria. (91 declarations; Buss & Exel 2012; Lawson, Margolis & Steinberg 2006)

**Sources**: [Buss & Exel 2012](https://doi.org/10.1215/ijm/1399395828), *Inverse semigroup expansions and their actions on C*-algebras*; [Lawson, Margolis & Steinberg 2006](https://doi.org/10.1017/s1446788700013082), *Expansions of inverse semigroups*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*


