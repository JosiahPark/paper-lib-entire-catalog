# Groupoid

Area `PaperLib.CategoryTheory.Groupoid` of DeepMind's PaperLib: 25 modules, 2,035 public theorems, 492 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ActionGroupoid` | 80 | Action Groupoids, Elements Equivalences, Induced Actions, and Morita Induction |
| `AlmostGroupoid/Basic` | 69 | Almost Subgroupoids, Normality, Morphisms, Isomorphisms, and Concrete Separation Witnesses |
| `AlmostGroupoid/Defs` | 135 | Almost Groupoids: Algebraic Theory, Isotropy Decomposition, and Partial Groupoid Bridge |
| `AlmostGroupoid/Semidirect` | 23 | Actions and Semidirect Products of Almost Groupoids |
| `Basic` | 69 | Vertex Group Comparisons, Two-Sided Hom-Bitorsors, and Skeletal Component Decompositions |
| `BirgetRhodes` | 37 | Birget–Rhodes Expansion of an Algebraic Partial Groupoid |
| `Cardinality` | 67 | Rational Cardinality of Groupoids and Action Groupoids |
| `Core` | 88 | Maximal Subgroupoids, the Groupoid–Category Adjoint Triple, and Isomorphism Classes |
| `Covering` | 45 | Covering Morphisms of Groupoids and the Monodromy Equivalence |
| `GroupEnhancement` | 34 | Semidirect Enhancement of Groupoids by Group Actions |
| `GroupoidAlgebra` | 27 | Convolution Groupoid Algebras of Algebraic Partial Groupoids |
| `HigherRankGraph/Basic` | 67 | Degree Functors, Size Functors, and Kumjian–Pask Higher-Rank Graphs |
| `HigherRankGraph/Ideal` | 135 | Cancellative Categories, Principal Morphism Ideals, Atoms, and Equidivisibility |
| `HigherRankGraph/Odometer` | 56 | Trivial Product Actions and the Binary Odometer Zappa–Szép Action |
| `HigherRankGraph/ZappaSzep` | 99 | Zappa–Szép Actions of Groupoids on Categories and Product Isomorphisms |
| `HomotopyFiber` | 50 | Pointed Groupoids, Homotopy Fibres, and Fibre Sequences |
| `InductiveAction` | 34 | Symmetric Inverse Groupoids, Nystedt Global Actions, and Inverse Monoid Correspondences |
| `InductiveGroupoid` | 89 | Ordered and Inductive Groupoids and the Ehresmann–Schein–Nambooripad Correspondence |
| `NormalSubgroupoid` | 101 | Normal Subgroupoids, Groupoid Congruences, and Quotient Groupoids |
| `PartialCategory` | 146 | Single-Sorted Partial Categories |
| `PartialGroupoid` | 177 | Algebraic Partial Groupoids (Lawson and Renault Formulations) |
| `PartialNormal` | 131 | Subgroupoids, Normal & Strictly Normal Subgroupoids, Quotients, and Isomorphism Theorems |
| `Semigroupoid/Basic` | 128 | Tilson Semigroupoids, Identities, Idempotents, and Categorical Bridges |
| `Semigroupoid/Inverse` | 111 | Inverse Semigroupoids, Vagner–Preston Uniqueness, and the Natural Partial Order |
| `SymmetricActionCayley` | 37 | Symmetric Groupoids, Groupoid Actions, Cayley Digraphs, and Equivariant Bijections |

### Action Groupoids, Elements Equivalences, Induced Actions, and Morita Induction

`PaperLib.CategoryTheory.Groupoid.ActionGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/ActionGroupoid.lean) · 80 public theorems · 21 definitions · 962 lines

For a monoid `M` acting on a type `X`, Mathlib's `CategoryTheory.ActionCategory M X` realizes the action category `M ⋉ X` over `SingleObj M`, becoming an action groupoid when `G` is a group. Working under standard Lean axioms, this module establishes the category-of-elements equivalence and discrete-opfibration anchor structure on `ActionCategory M X`, proves exact structural criteria characterizing preconnected, connected, thin, totally disconnected, skeletal, and discrete action groupoids, constructs the balanced induced `G`-set `PaperLib.MulAction.Induced G H Y` (`G ×_H Y`) over a subgroup `H ≤ G` together with its slice properties and Frobenius reciprocity bijection, and proves the Morita induction equivalence `ActionCategory H Y ≌ ActionCategory G (PaperLib.MulAction.Induced G H Y)` along with its coset and orbit–stabilizer specializations.

**Main definitions**

- `PaperLib.CategoryTheory.ActionCategory.elementsEquivalence`, `PaperLib.CategoryTheory.ActionCategory.elementsGrpdIso`: canonical equivalence `ActionCategory M X ≌ (actionAsFunctor M X).Elements` commuting strictly with the anchor projections to `SingleObj M`, and the corresponding isomorphism in `Grpd`.
- `PaperLib.MulAction.inducedSetoid`, `PaperLib.MulAction.Induced`, `PaperLib.MulAction.Induced.mk`, `PaperLib.MulAction.Induced.incl`, `PaperLib.MulAction.Induced.homEquiv`, `PaperLib.MulAction.Induced.toQuotient`, `PaperLib.MulAction.Induced.orbitQuotientEquiv`, `PaperLib.MulAction.Induced.stabilizerInclMulEquiv`, `PaperLib.MulAction.Induced.punitEquivQuotient`: balanced quotient `G ×_H Y`, left `G`-action, `H`-equivariant slice inclusion `y ↦ [1, y]_H`, Frobenius reciprocity, induced orbit bijection, stabilizer isomorphism, and `G`-equivariant coset identification `Induced G H PUnit ≃[G] G ⧸ H`.
- `PaperLib.CategoryTheory.ActionCategory.indFunctor`, `PaperLib.CategoryTheory.ActionCategory.indEquivalence`, `PaperLib.CategoryTheory.ActionCategory.mapEquiv`, `PaperLib.CategoryTheory.ActionCategory.singleObjPUnitEquivalence`, `PaperLib.CategoryTheory.ActionCategory.singleObjSubgroupEquivalence`, `PaperLib.CategoryTheory.ActionCategory.orbitMulActionEquivQuotientStabilizer`, `PaperLib.CategoryTheory.ActionCategory.quotientStabilizerMulActionEquiv`, `PaperLib.CategoryTheory.ActionCategory.orbitSingleObjEquivalence`, `PaperLib.CategoryTheory.ActionCategory.transitiveSingleObjEquivalence`: Morita induction equivalence `ActionCategory H Y ≌ ActionCategory G (Induced G H Y)`, equivariant-bijection invariance, `SingleObj H ≌ ActionCategory G (G ⧸ H)`, and the orbit–stabilizer equivalences.

**Main results**

- `PaperLib.CategoryTheory.ActionCategory.instIsDiscreteOpfibrationπ`: the anchor projection `ActionCategory.π M X : ActionCategory M X ⥤ SingleObj M` is a discrete opfibration.
- `PaperLib.CategoryTheory.ActionCategory.isPreconnected_iff_isPretransitive`, `PaperLib.CategoryTheory.ActionCategory.isConnected_iff`, `PaperLib.CategoryTheory.ActionCategory.isThin_iff_forall_stabilizer_eq_bot`, `PaperLib.CategoryTheory.ActionCategory.isTotallyDisconnected_iff_forall_smul_eq`, `PaperLib.CategoryTheory.ActionCategory.skeletal_iff_forall_smul_eq`, `PaperLib.CategoryTheory.ActionCategory.isDiscrete_iff`, `PaperLib.CategoryTheory.ActionCategory.isDiscrete_iff_subsingleton`: structural criteria for preconnected, connected, thin, totally disconnected, skeletal, and discrete action groupoids, together with `[Nontrivial]` separation witnesses on `Multiplicative (ZMod 2)` and `Bool`.
- `PaperLib.MulAction.Induced.incl_injective`, `PaperLib.MulAction.Induced.smul_incl_eq_incl_iff`, `PaperLib.MulAction.Induced.mem_of_smul_mem_range_incl`, `PaperLib.MulAction.Induced.stabilizer_incl`: injectivity and slice characterizations for `incl G H Y`.
- `PaperLib.CategoryTheory.ActionCategory.instIsEquivalenceIndFunctor`: `indFunctor G H Y` is an equivalence of groupoids.

**Sources**: [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*; [Higgins 1971](https://openalex.org/W1481441183), *Notes on Categories and Groupoids*; [Renault 1980](https://doi.org/10.1007/bfb0091072), *A Groupoid Approach to C*-Algebras*


### Almost Subgroupoids, Normality, Morphisms, Isomorphisms, and Concrete Separation Witnesses

`PaperLib.CategoryTheory.Groupoid.AlmostGroupoid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/AlmostGroupoid/Basic.lean) · 69 public theorems · 24 definitions · 698 lines

Builds on `PaperLib.CategoryTheory.Groupoid.AlmostGroupoid.Defs` to develop the structural and categorical theory of almost groupoids (M. Ivan 2023; Gh. Ivan 2025):

1. **Subgroupoids and normality**: `IsSubgroupoidClosed`, `IsSubgroupoid`, two-sorted pair characterization `IsSubgroupoidPair`, induced structure `induce`, `IsWideClosed`, `IsWideSubgroupoid`, local conjugation `conj`, `IsNormalClosed`, `IsNormalSubgroupoid`, canonical examples (`units_isNormalSubgroupoid`, `isotropySet_isSubgroupoid`, `isotropyBundle_eq_univ`, `univ_isNormalSubgroupoid`), and exact equivalence with `PartialGroupoid` subgroupoids, normality, and strict normality under `toPartialGroupoid`.
2. **Morphisms and isomorphisms**: `IsHom`, `isHom_iff`, two-map characterization `isHom_iff_pair`, preservation of local units (`IsHom.map_θ`, `IsHom.map_mem_units`), inverses (`IsHom.map_inv`), and composable products (`IsHom.map_mul`), bridge `IsHom.toPartialGroupoidHom`, bundled `Hom` (`FunLike`) and `Iso` (`EquivLike`), and automatic inverse homomorphism theorem `exists_iso_iff_bijective_and_isHom`.
3. **Concrete `[Nontrivial]` witnesses**: the order-6 abelian almost groupoid `Bool × Multiplicative (ZMod 3)` (neither a group nor null) with its surjective second-projection morphism, the non-abelian almost groupoid `Bool × Equiv.Perm (Fin 3)`, and the impossibility of realizing `PartialGroupoid.pair Bool` as `𝒜.toPartialGroupoid`.

**Main definitions**

- `PaperLib.CategoryTheory.AlmostGroupoid.IsSubgroupoidClosed`, `PaperLib.CategoryTheory.AlmostGroupoid.IsSubgroupoid`, `PaperLib.CategoryTheory.AlmostGroupoid.IsSubgroupoidPair`, `PaperLib.CategoryTheory.AlmostGroupoid.induce`: almost subgroupoids, two-sorted pairs, and induced almost groupoid structures.
- `PaperLib.CategoryTheory.AlmostGroupoid.IsWideClosed`, `PaperLib.CategoryTheory.AlmostGroupoid.IsWideSubgroupoid`, `PaperLib.CategoryTheory.AlmostGroupoid.conj`, `PaperLib.CategoryTheory.AlmostGroupoid.IsNormalClosed`, `PaperLib.CategoryTheory.AlmostGroupoid.IsNormalSubgroupoid`: wide subgroupoids, local conjugation, and normal almost subgroupoids.
- `PaperLib.CategoryTheory.AlmostGroupoid.IsHom`, `PaperLib.CategoryTheory.AlmostGroupoid.Hom`, `PaperLib.CategoryTheory.AlmostGroupoid.Iso`: almost groupoid morphisms and isomorphisms.

**Main results**

- `PaperLib.CategoryTheory.AlmostGroupoid.units_isNormalSubgroupoid`, `PaperLib.CategoryTheory.AlmostGroupoid.isotropySet_isSubgroupoid`, `PaperLib.CategoryTheory.AlmostGroupoid.isotropyBundle_eq_univ`, `PaperLib.CategoryTheory.AlmostGroupoid.univ_isNormalSubgroupoid`: canonical subgroupoids and normal subgroupoids.
- `PaperLib.CategoryTheory.AlmostGroupoid.toPartialGroupoid_isSubgroupoidClosed_iff`, `PaperLib.CategoryTheory.AlmostGroupoid.toPartialGroupoid_isNormalClosed_iff`, `PaperLib.CategoryTheory.AlmostGroupoid.toPartialGroupoid_isStrictlyNormalClosed_iff`: equivalence with partial-groupoid normality and automatic strict normality.
- `PaperLib.CategoryTheory.AlmostGroupoid.isHom_iff`, `PaperLib.CategoryTheory.AlmostGroupoid.isHom_iff_pair`, `PaperLib.CategoryTheory.AlmostGroupoid.IsHom.map_θ`, `PaperLib.CategoryTheory.AlmostGroupoid.IsHom.map_inv`, `PaperLib.CategoryTheory.AlmostGroupoid.IsHom.map_mul`, `PaperLib.CategoryTheory.AlmostGroupoid.exists_iso_iff_bijective_and_isHom`: automatic unit and inverse preservation and bijective-homomorphism criterion for isomorphisms.
- `PaperLib.CategoryTheory.AlmostGroupoid.bool_prod_zmod3_properties`, `PaperLib.CategoryTheory.AlmostGroupoid.not_isAbelian_bool_prod_perm3`, `PaperLib.CategoryTheory.AlmostGroupoid.not_exists_toPartialGroupoid_eq_pair_bool`: concrete separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Subgroupoids, wide and normal subgroupoids, homomorphisms, and isomorphisms of almost groupoids. (6 declarations; Ivan 2025; Ivan 2026)
- *theorem, exact match* — Bijective-homomorphism characterization of isomorphisms, finite abelian/non-abelian almost groupoids, and impossibility of realizing the pair groupoid on Bool as an almost groupoid. (4 declarations; Ivan 2025; Ivan 2026)

**Sources**: [Higgins 1971](https://openalex.org/W1481441183), *Notes on Categories and Groupoids*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Ivan 2025](https://doi.org/10.48550/arxiv.2510.27652), *On three generalizations of the group concept: groupoid, generalized group and almost groupoid*; [Ivan 2026](https://doi.org/10.48550/arxiv.2602.04897), *Almost groupoids and their substructures*


### Almost Groupoids: Algebraic Theory, Isotropy Decomposition, and Partial Groupoid Bridge

`PaperLib.CategoryTheory.Groupoid.AlmostGroupoid.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/AlmostGroupoid/Defs.lean) · 135 public theorems · 20 definitions · 973 lines

Single-sorted algebraic theory of *almost groupoids* (M. Ivan 2023; Gh. Ivan 2025): partial multiplication `mul?` defined precisely on pairs sharing a common local unit `θ x = θ y`, total inversion `inv`, ergonomic constructor `AlmostGroupoid.ofPartialMul`, composability (`Comp`), totalized composable multiplication (`mul`), recursive powers (`npow`), local unit set (`units`), cancellation, uniqueness of local units and inverses, anti-multiplicativity and involution of inversion, bidirectional equivalence `AlmostGroupoid.equivPartialGroupoid` with single-sorted `PartialGroupoid`s satisfying `dom = ran`, vertex `IsotropyGroup` (`Group`) and `IsAbelian` characterization, and canonical constructors (`empty`, `ofGroup`, `null`, `prod`, `sum`, `sigma`).

**Main definitions**

- `PaperLib.CategoryTheory.AlmostGroupoid`: single-sorted algebraic almost groupoid structure on a carrier `G`.
- `PaperLib.CategoryTheory.AlmostGroupoid.ofPartialMul`: constructor from a fiberwise multiplication on fibers of `θ`.
- `PaperLib.CategoryTheory.AlmostGroupoid.Comp`, `PaperLib.CategoryTheory.AlmostGroupoid.mul`, `PaperLib.CategoryTheory.AlmostGroupoid.units`, `PaperLib.CategoryTheory.AlmostGroupoid.npow`: composability, totalized multiplication, local unit set, and fiberwise natural powers.
- `PaperLib.CategoryTheory.AlmostGroupoid.toPartialGroupoid`, `PaperLib.CategoryTheory.AlmostGroupoid.ofPartialGroupoid`, `PaperLib.CategoryTheory.AlmostGroupoid.equivPartialGroupoid`: bidirectional equivalence with isotropy-pure `PartialGroupoid`s (`dom = ran`).
- `PaperLib.CategoryTheory.AlmostGroupoid.isotropySet`, `PaperLib.CategoryTheory.AlmostGroupoid.IsotropyGroup`, `PaperLib.CategoryTheory.AlmostGroupoid.instGroupIsotropyGroup`, `PaperLib.CategoryTheory.AlmostGroupoid.IsAbelian`: isotropy fibers, vertex isotropy groups, and commutativity.
- `PaperLib.CategoryTheory.AlmostGroupoid.empty`, `PaperLib.CategoryTheory.AlmostGroupoid.ofGroup`, `PaperLib.CategoryTheory.AlmostGroupoid.null`, `PaperLib.CategoryTheory.AlmostGroupoid.prod`, `PaperLib.CategoryTheory.AlmostGroupoid.sum`, `PaperLib.CategoryTheory.AlmostGroupoid.sigma`: canonical almost groupoid constructors.

**Main results**

- `PaperLib.CategoryTheory.AlmostGroupoid.comp_iff`, `PaperLib.CategoryTheory.AlmostGroupoid.comp_comm`, `PaperLib.CategoryTheory.AlmostGroupoid.θ_θ`, `PaperLib.CategoryTheory.AlmostGroupoid.θ_inv`, `PaperLib.CategoryTheory.AlmostGroupoid.θ_mul`, `PaperLib.CategoryTheory.AlmostGroupoid.units_eq_range_θ`, `PaperLib.CategoryTheory.AlmostGroupoid.isUnit_iff_mul?_self_eq_some`: fundamental composability, local-unit, and idempotent characterizations.
- `PaperLib.CategoryTheory.AlmostGroupoid.mul_assoc`, `PaperLib.CategoryTheory.AlmostGroupoid.mul_left_cancel`, `PaperLib.CategoryTheory.AlmostGroupoid.mul_right_cancel`, `PaperLib.CategoryTheory.AlmostGroupoid.θ_unique`, `PaperLib.CategoryTheory.AlmostGroupoid.inv_unique`, `PaperLib.CategoryTheory.AlmostGroupoid.inv_inv`, `PaperLib.CategoryTheory.AlmostGroupoid.inv_mul`, `PaperLib.CategoryTheory.AlmostGroupoid.pow_comp_self`: associativity, cancellation, uniqueness, inversion, and power laws.
- `PaperLib.CategoryTheory.AlmostGroupoid.isAbelian_iff_comp_mul_comm`: abelianness equals commutativity on all composable pairs.

**Literature-linked results**

- *theorem, exact match* — Almost groupoid structure, composability relation, local units, fiberwise powers, isotropy groups, disjoint union, and equivalence with partial groupoids satisfying dom = ran. (9 declarations; Ivan 2025; Ivan 2026; Higgins 1971)
- *theorem, exact match* — Composability equivalence with equality of local units (symmetry of composability) and compatibility of disjoint unions with the partial groupoid realization. (4 declarations; Ivan 2025; Ivan 2026)

**Sources**: [Higgins 1971](https://openalex.org/W1481441183), *Notes on Categories and Groupoids*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Ivan 2025](https://doi.org/10.48550/arxiv.2510.27652), *On three generalizations of the group concept: groupoid, generalized group and almost groupoid*; [Ivan 2026](https://doi.org/10.48550/arxiv.2602.04897), *Almost groupoids and their substructures*


### Actions and Semidirect Products of Almost Groupoids

`PaperLib.CategoryTheory.Groupoid.AlmostGroupoid.Semidirect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/AlmostGroupoid/Semidirect.lean) · 23 public theorems · 6 definitions · 483 lines

Develops actions and semidirect products of almost groupoids (Gh. Ivan 2025):

1. **Almost groupoid actions (`AlmostGroupoidAction 𝒜 ℬ`)**: fiber-preserving actions `smul : G → H → H` commuting with composable multiplication on both sides and fixing local units, together with automatic homomorphism (`smul_isHom`), local-unit preservation (`θ_smul_apply`), inversion compatibility (`smul_inv`), and product compatibility (`smul_mul`).
2. **Semidirect product (`AlmostGroupoid.semidirectProduct α`)**: the twisted almost groupoid structure on `G × H` over `𝒜.units ×ˢ ℬ.units` with `(g₁, h₁) * (g₂, h₂) = (g₁ * g₂, h₁ * (g₁ • h₂))` and `(g, h)⁻¹ = (g⁻¹, g⁻¹ • h⁻¹)`, first-projection morphism `semidirectProductFstHom`, reduction to `𝒜.prod ℬ` under `trivialAction`, and the internal conjugation action `conjAction`.
3. **Concrete `[Nontrivial]` non-abelian witness**: `ofGroup (Multiplicative (ZMod 2))` acting on `ofGroup (Multiplicative (ZMod 3))` by inversion yields a finite order-6 non-abelian semidirect product of two abelian almost groupoids.

**Main definitions**

- `PaperLib.CategoryTheory.AlmostGroupoidAction`: fiber-preserving action of an almost groupoid on another almost groupoid.
- `PaperLib.CategoryTheory.AlmostGroupoid.semidirectProduct`, `PaperLib.CategoryTheory.AlmostGroupoid.semidirectProductFstHom`: semidirect product almost groupoid and its first-projection morphism.
- `PaperLib.CategoryTheory.AlmostGroupoid.trivialAction`, `PaperLib.CategoryTheory.AlmostGroupoid.conjAction`, `PaperLib.CategoryTheory.AlmostGroupoid.zmod2InversionAction`: trivial, internal conjugation, and finite inversion action constructors.

**Main results**

- `PaperLib.CategoryTheory.AlmostGroupoidAction.smul_isHom`, `PaperLib.CategoryTheory.AlmostGroupoidAction.θ_smul_apply`, `PaperLib.CategoryTheory.AlmostGroupoidAction.smul_inv`, `PaperLib.CategoryTheory.AlmostGroupoidAction.smul_mul`: automatic endomorphism, fiber-preservation, inversion, and multiplication laws for almost groupoid actions.
- `PaperLib.CategoryTheory.AlmostGroupoid.semidirectProduct_comp_iff`, `PaperLib.CategoryTheory.AlmostGroupoid.semidirectProduct_isHom_fst`, `PaperLib.CategoryTheory.AlmostGroupoid.semidirectProduct_trivialAction`: composability, projection homomorphism, and reduction of the trivial semidirect product to the direct product.
- `PaperLib.CategoryTheory.AlmostGroupoid.semidirect_zmod2_zmod3_units`, `PaperLib.CategoryTheory.AlmostGroupoid.not_isAbelian_semidirect_zmod2_zmod3`: finite order-6 non-abelian semidirect product of two abelian almost groupoids.

**Literature-linked results**

- *theorem, exact match* — Almost groupoid actions, semidirect product construction, canonical projection homomorphism, and conjugation/inversion action witnesses. (6 declarations; Ivan 2025)
- *theorem, exact match* — Fiberwise automorphism property of almost groupoid actions, semidirect composability, and order-6 non-abelian semidirect product of Z/2Z acting on Z/3Z. (4 declarations; Ivan 2025)

**Sources**: [Higgins 1971](https://openalex.org/W1481441183), *Notes on Categories and Groupoids*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Ivan 2025](https://doi.org/10.48550/arxiv.2510.27652), *On three generalizations of the group concept: groupoid, generalized group and almost groupoid*


### Vertex Group Comparisons, Two-Sided Hom-Bitorsors, and Skeletal Component Decompositions

`PaperLib.CategoryTheory.Groupoid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/Basic.lean) · 69 public theorems · 12 definitions · 870 lines

This module reconciles the three canonical group laws attached to each vertex of a groupoid, develops the two-sided hom-bitorsor structure on hom-sets, characterizes preconnected, connected, thin, skeletal, and discrete groupoids, and constructs the skeletal component decomposition of an arbitrary groupoid:

1. **Vertex group comparisons, conjugation transport, and abelian isotropy** (`\label{prop:groupoid-vertex-comparisons}`): at each object `x` of a groupoid `G`, we construct the canonical multiplicative equivalences `Groupoid.autMulEquivEnd x : Aut x ≃* End x`, `Groupoid.endMulEquivVertexGroupOp x : End x ≃* (x ⟶ x)ᵐᵒᵖ`, and `Groupoid.autMulEquivVertexGroupOp x : Aut x ≃* (x ⟶ x)ᵐᵒᵖ`, together with the conjugation isomorphism `Groupoid.endConjOfHom f : End x ≃* End y` along `f : x ⟶ y`, its functoriality laws, its compatibility with `Groupoid.vertexGroupIsomOfMap` and `Aut.autMulEquivOfIso`, and the exact characterization `Groupoid.forall_comm_vertexGroup_iff` of vertexwise commutativity by arrow independence of conjugation (with `[Nontrivial]` witnesses on `SingleObj (Multiplicative ℤ)` and `SingleObj (Equiv.Perm (Fin 3))`).
2. **Two-sided hom-bitorsor structure and equicardinality** (`\label{thm:groupoid-hom-bitorsor}`): for any category `C`, the left `(End x)ᵐᵒᵖ`-action by precomposition and right `End y`-action by postcomposition on `x ⟶ y` commute (`End.instSMulCommClassLeftRight`). In a groupoid `G`, we complement `TauCeti`'s right torsor `End.torsorRight` with left division `End.sdivLeft` and left torsor `End.torsorLeft`, construct explicit equivariant bijections `Groupoid.homEquivEndLeft f₀` and `Groupoid.homEquivEndRight f₀` for any `f₀ : x ⟶ y`, prove their conjugation intertwining identity `Groupoid.homEquivEndLeft_eq_homEquivEndRight_endConjOfHom`, and establish `Cardinal.mk` and `Nat.card` equicardinality across `x ⟶ y`, `x ⟶ x`, `End x`, `Aut x`, `y ⟶ y`, `End y`, and `Aut y` whenever `Nonempty (x ⟶ y)`.
3. **Connectedness, skeletality, discreteness, and skeletal component decomposition** (`\label{thm:groupoid-connected-skeletal}`): we characterize preconnected groupoids via nonempty hom-sets and object isomorphisms, establish the five-way `List.TFAE` characterization `Groupoid.isConnected_tfae` of connected groupoids bridging directly to `TauCeti.Groupoid.singleObjEquivalence`, prove `Skeletal G ↔ Groupoid.IsTotallyDisconnected G` and the equivalence between `Quiver.IsThin G ∧ Skeletal G`, `IsDiscrete G`, and invertibility of `Groupoid.fromDiscrete G : Discrete G ⥤ G` in `Grpd` (with `[Nontrivial]` separation witnesses on `Discrete Bool`, `Codiscrete Bool`, and `SingleObj (Multiplicative (ZMod 2))`), and construct the explicit skeletal component equivalence `(Σ c : ConnectedComponents G, SingleObj (End (rep c).obj)) ≌ G`.

**Main declarations**

- `CategoryTheory.Groupoid.autMulEquivEnd`, `CategoryTheory.Groupoid.endMulEquivVertexGroupOp`, `CategoryTheory.Groupoid.autMulEquivVertexGroupOp`: canonical multiplicative equivalences among `Aut x`, `End x`, and `(x ⟶ x)ᵐᵒᵖ`.
- `CategoryTheory.Groupoid.endConjOfHom`, `CategoryTheory.Groupoid.endConjOfHom_id`, `CategoryTheory.Groupoid.endConjOfHom_comp`, `CategoryTheory.Groupoid.endConjOfHom_inv`, `CategoryTheory.Groupoid.endMulEquivVertexGroupOp_endConjOfHom`, `CategoryTheory.Groupoid.autMulEquivEnd_autMulEquivOfIso`, `CategoryTheory.Groupoid.forall_comm_vertexGroup_iff`: conjugation transport on `End` and exact abelian-isotropy characterization, with `[Nontrivial]` positive and negative witnesses `CategoryTheory.Groupoid.comm_vertexGroup_singleObj_int` and `CategoryTheory.Groupoid.not_forall_comm_vertexGroup_singleObj_perm_fin_three`.
- `CategoryTheory.End.instSMulCommClassLeftRight`, `CategoryTheory.End.sdivLeft`, `CategoryTheory.End.torsorLeft`: commuting left/right endomorphism actions and left torsor structure on nonempty groupoid hom-sets.
- `CategoryTheory.Groupoid.homEquivEndLeft`, `CategoryTheory.Groupoid.homEquivEndRight`, `CategoryTheory.Groupoid.homEquivEndLeft_eq_homEquivEndRight_endConjOfHom`, `CategoryTheory.Groupoid.cardinal_mk_hom_eq_of_nonempty`, `CategoryTheory.Groupoid.natCard_hom_eq_of_nonempty`: explicit equivariant hom-set trivializations, conjugation intertwining, and `Cardinal.mk`/`Nat.card` equicardinality.
- `CategoryTheory.Groupoid.isPreconnected_iff_forall_nonempty_hom`, `CategoryTheory.Groupoid.isPreconnected_iff_forall_isIsomorphic`, `CategoryTheory.Groupoid.isConnected_tfae`: characterizations of preconnected and connected groupoids.
- `CategoryTheory.Groupoid.skeletal_iff_isTotallyDisconnected`, `CategoryTheory.Groupoid.isThin_and_skeletal_iff_isDiscrete`, `CategoryTheory.Groupoid.fromDiscrete`, `CategoryTheory.Groupoid.isEquivalence_fromDiscrete_iff`, `CategoryTheory.Groupoid.isIso_grpd_fromDiscrete_iff`, `CategoryTheory.Codiscrete.instGroupoid`: characterizations of skeletal and discrete groupoids and `[Nontrivial]` separation witnesses on `Discrete Bool`, `Codiscrete Bool`, and `SingleObj (Multiplicative (ZMod 2))`.
- `CategoryTheory.Groupoid.skeletalComponentFunctor`, `CategoryTheory.Groupoid.skeletalComponentEquivalenceOfRep`, `CategoryTheory.Groupoid.skeletalComponentEquivalence`, `CategoryTheory.Groupoid.skeletal_sigma_singleObj_end`, `CategoryTheory.Groupoid.isTotallyDisconnected_sigma_singleObj_end`: skeletal component decomposition `(Σ c : ConnectedComponents G, SingleObj (End (rep c).obj)) ≌ G`.

**Sources**: [Higgins 1971](https://openalex.org/W1481441183), *Notes on Categories and Groupoids*; [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*; Riehl 2017, *Category theory in context*


### Birget–Rhodes Expansion of an Algebraic Partial Groupoid

`PaperLib.CategoryTheory.Groupoid.BirgetRhodes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/BirgetRhodes.lean) · 37 public theorems · 9 definitions · 578 lines

For a finite Lawson partial groupoid `𝒢 : CategoryTheory.PartialGroupoid G`, this module constructs the Birget–Rhodes expansion `CategoryTheory.PartialGroupoid.birgetRhodes 𝒢` on `CategoryTheory.PartialGroupoid.BirgetRhodesElem 𝒢` (Gilbert 2005, Proposition 3.1).

**Main definitions**

- `CategoryTheory.PartialGroupoid.ranFiber`: range fiber `X_g = {h : G | 𝒢.ran h = 𝒢.ran g}`.
- `CategoryTheory.PartialGroupoid.domFiber`: domain fiber `Y_g = {h : G | 𝒢.ran h = 𝒢.dom g}`.
- `CategoryTheory.PartialGroupoid.leftMulSet`: left translation `g B` of `B : Finset G` by `g : G`.
- `CategoryTheory.PartialGroupoid.BirgetRhodesElem`: carrier type `{(A, g) | d(g), g⁻¹ ∈ A ⊆ Y_g}`.
- `CategoryTheory.PartialGroupoid.BirgetRhodesElem.invElem`, `CategoryTheory.PartialGroupoid.BirgetRhodesElem.mulElem`, `CategoryTheory.PartialGroupoid.BirgetRhodesElem.domElem`, `CategoryTheory.PartialGroupoid.BirgetRhodesElem.ranElem`: inversion, partial product, domain, and range operations on `BirgetRhodesElem 𝒢`.
- `CategoryTheory.PartialGroupoid.birgetRhodes`: `PartialGroupoid (BirgetRhodesElem 𝒢)`.

**Main results**

- `CategoryTheory.PartialGroupoid.leftMulSet_dom_of_subset`, `CategoryTheory.PartialGroupoid.leftMulSet_mul`, `CategoryTheory.PartialGroupoid.leftMulSet_inv_leftMulSet`, `CategoryTheory.PartialGroupoid.leftMulSet_injOn`: unit, associativity, inversion, and injectivity laws for left translation on domain fibers.
- `CategoryTheory.PartialGroupoid.birgetRhodes_comp_iff`, `CategoryTheory.PartialGroupoid.birgetRhodes_mul`, `CategoryTheory.PartialGroupoid.birgetRhodes_inv`, `CategoryTheory.PartialGroupoid.birgetRhodes_dom`, `CategoryTheory.PartialGroupoid.birgetRhodes_ran`, `CategoryTheory.PartialGroupoid.birgetRhodes_isIdentity_iff`: structural characterization of composition, inversion, domain, range, and partial identities in `birgetRhodes 𝒢`.
- `CategoryTheory.PartialGroupoid.card_birgetRhodes_pair_unit`: cardinality of the expansion of the trivial one-object pair groupoid (`Fintype.card = 1`).

**Sources**: [Gilbert 2004](https://doi.org/10.1016/j.jpaa.2004.11.006), *Actions and expansions of ordered groupoids*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Renault 1980](https://doi.org/10.1007/bfb0091072), *A Groupoid Approach to C*-Algebras*


### Rational Cardinality of Groupoids and Action Groupoids

`PaperLib.CategoryTheory.Groupoid.Cardinality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/Cardinality.lean) · 67 public theorems · 12 definitions · 834 lines

Flags: 2 formalization caveats

This module develops the Baez–Dolan / Blandín–Díaz rational cardinality theory for groupoids and action groupoids over `ℚ`:

1. **Isomorphism classes, connected components, and representative-free vertex weights** (`\label{prop:groupoid-iso-class-weight}`, `\label{def:groupoid-rational-cardinality}`, `\label{prop:groupoid-ratcard-positivity}`): we introduce `CategoryTheory.IsomorphismClasses C` for `_root_.Quotient (isIsomorphicSetoid C)`, construct the choice-free bijection `Groupoid.connectedComponentsEquivIsomorphismClasses : ConnectedComponents C ≃ IsomorphismClasses C`, lift `fun a : C ↦ ((Nat.card (a ⟶ a) : ℚ))⁻¹` via `Quotient.lift` without `Classical.choice` to `Groupoid.isoClassWeight`, define `Groupoid.ratCard C` via `finsum` (`∑ᶠ`) with no finiteness binders on its signature, and establish finite-sum rewritings, unconditional nonnegativity, vanishing criteria, and strict positivity.
2. **Categorical equivalence invariance and structural operations** (`\label{thm:groupoid-ratcard-structural}`): we prove unconditional invariance `Groupoid.ratCard_congr` under `C ≌ D` (and `Grpd` isomorphisms), evaluate `Groupoid.ratCard` on `Discrete X` and `SingleObj G`, and prove additivity over `Σ i, C i` and `C ⊕ D` as well as multiplicativity on `C × D`.
3. **Burnside / orbit–stabilizer action groupoid cardinality and sharpness witnesses** (`\label{thm:action-groupoid-ratcard}`, `\label{prop:action-groupoid-ratcard-witnesses}`): we identify vertex weights in `ActionCategory G X` with `((Nat.card (MulAction.stabilizer G x) : ℚ))⁻¹`, prove `ActionCategory.ratCard_eq` and `ActionCategory.ratCard_eq_fintypeCard_div`, establish the coarse orbit bound and freeness rigidity, and verify three witnesses in Lean with standard axioms: `Multiplicative (ZMod 2)` on `Fin 3` via `Equiv.swap 0 1` (`2` classes of weights `1` and `1 / 2` summing to `3 / 2`), `SingleObj (Equiv.Perm (Fin 3))` (`1 / 6`), and `Multiplicative ℤ` on `ℤ` (`ratCard = 1 ≠ 0 = 0 / 0`), proving sharpness of `[Finite G]`.

**Main declarations**

- `CategoryTheory.IsomorphismClasses`, `CategoryTheory.IsomorphismClasses.mk`, `CategoryTheory.Groupoid.connectedComponentsEquivIsomorphismClasses`, `CategoryTheory.Groupoid.isoClassWeight`, `CategoryTheory.Groupoid.isoClassWeight_mk`.
- `CategoryTheory.Groupoid.ratCard`, `CategoryTheory.Groupoid.ratCard_eq_sum_fintype`, `CategoryTheory.Groupoid.ratCard_eq_sum_connectedComponents`, `CategoryTheory.Groupoid.ratCard_nonneg`, `CategoryTheory.Groupoid.ratCard_isEmpty`, `CategoryTheory.Groupoid.ratCard_eq_zero_iff`, `CategoryTheory.Groupoid.ratCard_pos`.
- `CategoryTheory.IsomorphismClasses.congr`, `CategoryTheory.Groupoid.ratCard_congr`, `CategoryTheory.Groupoid.ratCard_discrete`, `CategoryTheory.Groupoid.ratCard_singleObj`, `CategoryTheory.Groupoid.ratCard_sigma`, `CategoryTheory.Groupoid.ratCard_sigma_fintype`, `CategoryTheory.Groupoid.ratCard_sum`, `CategoryTheory.Groupoid.ratCard_prod`.
- `CategoryTheory.ActionCategory.isoClassWeight_mk`, `CategoryTheory.ActionCategory.ratCard_eq`, `CategoryTheory.ActionCategory.ratCard_eq_fintypeCard_div`, `CategoryTheory.ActionCategory.ratCard_le_natCard_orbitQuotient`, `CategoryTheory.ActionCategory.ratCard_eq_natCard_orbitQuotient_iff`.
- `CategoryTheory.ActionCategory.natCard_isomorphismClasses_zmodTwo_finThree`, `CategoryTheory.ActionCategory.isoClassWeight_zmodTwo_finThree_zero`, `CategoryTheory.ActionCategory.isoClassWeight_zmodTwo_finThree_two`, `CategoryTheory.ActionCategory.ratCard_zmodTwo_finThree`, `CategoryTheory.Groupoid.ratCard_singleObj_perm_fin_three`, `CategoryTheory.ActionCategory.ratCard_multiplicative_int`, `CategoryTheory.ActionCategory.ratCard_multiplicative_int_ne_natCard_div`.

**Sources**: [Baez & Dolan 2001](https://doi.org/10.1007/978-3-642-56478-9_3), *From Finite Sets to Feynman Diagrams*; [Baez, Hoffnung & Walker 2010](https://doi.org/10.70930/tac/2fklj28g), *Higher Dimensional Algebra VII: Groupoidification*; [Leinster 2008](https://doi.org/10.4171/dm/240), *The Euler characteristic of a category*


### Maximal Subgroupoids, the Groupoid–Category Adjoint Triple, and Isomorphism Classes

`PaperLib.CategoryTheory.Groupoid.Core` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/Core.lean) · 88 public theorems · 21 definitions · 1,013 lines

For any category `C`, `CategoryTheory.Core C` equips the objects of `C` and the isomorphisms of `C` with a groupoid structure, together with the faithful bijective-on-objects inclusion `CategoryTheory.Core.inclusion C : Core C ⥤ C`. Building on `TauCeti.CategoryTheory.Core` and `TauCeti.CategoryTheory.IsomorphismClasses`, this module packages the core construction into a bundled functor `PaperLib.CategoryTheory.Cat.core : Cat.{v, u} ⥤ Grpd.{v, u}`, establishes its universal coreflection adjunction and the small groupoid–category adjoint triple `Grpd.free ⊣ Grpd.forgetToCat ⊣ Cat.core` (under standard Lean axioms), characterizes groupoids via the core inclusion, proves opposite-category, Cartesian-product, and functor-category compatibilities, and identifies the connected components of `Core C` naturally with the isomorphism classes of `C`.

**Main declarations**

- `PaperLib.CategoryTheory.Cat.core`, `PaperLib.CategoryTheory.Cat.coreCompObjectsIso`: bundled core functor `Cat.{v, u} ⥤ Grpd.{v, u}` and natural isomorphism `Cat.core ⋙ Grpd.objects ≅ Cat.objects`.
- `PaperLib.CategoryTheory.Core.functorToCoreEquiv`, `PaperLib.CategoryTheory.Grpd.forgetCoreHomEquiv`, `PaperLib.CategoryTheory.Grpd.forgetCoreAdjunction`, `PaperLib.CategoryTheory.Grpd.instCoreflectiveForgetToCat`, `PaperLib.CategoryTheory.Grpd.forgetCompCoreIso`, `PaperLib.CategoryTheory.Grpd.freeForgetCoreAdjunctionTriple`: hom-set bijection, coreflection adjunction `Grpd.forgetToCat.{v, u} ⊣ Cat.core.{v, u}`, unit isomorphism `Grpd.forgetToCat ⋙ Cat.core ≅ 𝟭 Grpd`, small adjoint triple `Grpd.free ⊣ Grpd.forgetToCat ⊣ Cat.core`, and limit/colimit preservation instances.
- `PaperLib.CategoryTheory.Core.fromGroupoid`, `PaperLib.CategoryTheory.Core.equivOfIsGroupoid`, `PaperLib.CategoryTheory.Core.catIsoOfIsGroupoid`, `PaperLib.CategoryTheory.Core.inclusion_full_iff_isGroupoid`, `PaperLib.CategoryTheory.Core.inclusion_isEquivalence_iff_isGroupoid`, `PaperLib.CategoryTheory.Core.isIso_forgetCoreAdjunction_counit_app_iff_isGroupoid`, `PaperLib.CategoryTheory.Core.mem_essImage_forgetToCat_iff_isGroupoid`, `PaperLib.CategoryTheory.Core.isGroupoid_tfae`: five equivalent characterizations of groupoids via the core inclusion and the coreflection counit.
- `PaperLib.CategoryTheory.Core.opEquivalence`, `PaperLib.CategoryTheory.Core.opSelfEquivalence`, `PaperLib.CategoryTheory.Grpd.opFunctor`, `PaperLib.CategoryTheory.Grpd.opFunctorInvolutive`, `PaperLib.CategoryTheory.Grpd.opFunctorCompForgetToCatIso`, `PaperLib.CategoryTheory.Grpd.opFunctorCompCoreIso`, `PaperLib.CategoryTheory.Core.prodEquivalence`, `PaperLib.CategoryTheory.instIsGroupoidFunctor`, `PaperLib.CategoryTheory.Core.isEquivalence_inclusion_functor`: opposite-category, Cartesian-product, and functor-category compatibilities.
- `PaperLib.CategoryTheory.zigzag_iff_nonempty_hom_of_isGroupoid`, `PaperLib.CategoryTheory.Core.connectedComponentsEquivIsomorphismClasses`, `PaperLib.CategoryTheory.isomorphismClassesProdEquiv`, `PaperLib.CategoryTheory.Cat.coreConnectedComponentsIsoIsomorphismClasses`, `PaperLib.CategoryTheory.isomorphismClassesToConnectedComponents`, `PaperLib.CategoryTheory.isomorphismClassesToConnectedComponents_surjective`: groupoid zigzags, bijection `ConnectedComponents (Core C) ≃ Quotient (isIsomorphicSetoid C)`, product decomposition of isomorphism classes, natural isomorphism `Cat.core ⋙ Grpd.forgetToCat ⋙ Cat.connectedComponents ≅ isomorphismClasses`, canonical surjection to connected components, and `[Nontrivial]` separation witnesses on `Fin 2` and `Discrete Bool`.

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Covering Morphisms of Groupoids and the Monodromy Equivalence

`PaperLib.CategoryTheory.Groupoid.Covering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/Covering.lean) · 45 public theorems · 15 definitions · 939 lines

In Brown's and Higgins's algebraic theory of groupoids, a *covering morphism* of groupoids is a functor `p : E ⥤ G` enjoying unique arrow lifting from any chosen upstairs source object, i.e., a covariant discrete opfibration (`CategoryTheory.Functor.IsDiscreteOpfibration`). This module develops the fiber-transport monodromy functor, opfibration–fibration symmetry on groupoids, outward star bijectivity, vertex-group injectivity, fiber transport equivalences, stabilizer and orbit–stabilizer identifications, unique functor lifting and the loop-subgroup lifting criterion on pointed connected groupoids, the category-of-elements covering construction, and the strict monodromy equivalence over a base category or groupoid.

**Main declarations**

- `CategoryTheory.Functor.monodromy`, `CategoryTheory.Functor.monodromy_def`, `CategoryTheory.Functor.monodromy_obj`, `CategoryTheory.Functor.monodromy_map_apply_val`, `CategoryTheory.Functor.fiberEquivSubtype`: covariant monodromy functor `G ⥤ Type u₁` of a discrete opfibration `p : E ⥤ G` acting on object fibers `{ e : E // p.obj e = x }` by unique lifting.
- `CategoryTheory.Functor.outwardStar`, `CategoryTheory.Functor.isDiscreteOpfibration_iff_forall_bijective_outwardStar`, `CategoryTheory.Functor.isDiscreteOpfibration_iff_isDiscreteFibration`: outward star map characterization of discrete opfibrations and equivalence between discrete opfibrations and discrete fibrations on categories with invertible morphisms (`[IsGroupoid E] [IsGroupoid G]`).
- `CategoryTheory.Functor.mapVertexGroup_injective`, `CategoryTheory.Functor.monodromyEquiv`, `CategoryTheory.Functor.obj_surjective_of_isPreconnected`, `CategoryTheory.Functor.cardinal_mk_monodromy_obj_eq`, `CategoryTheory.Functor.nat_card_monodromy_obj_eq`: vertex-group injectivity, fiber transport equivalences along isomorphisms, surjectivity on objects over preconnected groupoids, and equicardinality of fibers.
- `CategoryTheory.Functor.instMulActionEndMonodromy`, `CategoryTheory.Functor.instMulActionVertexGroupOpMonodromy`, `CategoryTheory.Functor.monodromy_map_self_eq_self_iff`, `CategoryTheory.Functor.stabilizer_end_monodromy_eq_range_mapEnd`, `CategoryTheory.Functor.stabilizer_vertexGroupOp_monodromy_eq_op_range`, `CategoryTheory.Functor.isPretransitive_end_monodromy`, `CategoryTheory.Functor.quotientStabilizerEndEquivMonodromyObj`: left monodromy actions of `End x` and `(x ⟶ x)ᵐᵒᵖ` on fibers, identification of point stabilizers with vertex-group images, transitivity for preconnected total groupoids, and the orbit–stabilizer fiber bijection.
- `CategoryTheory.Functor.lift_eq_of_isDiscreteOpfibration`, `CategoryTheory.Functor.exists_lift_of_isDiscreteOpfibration_iff`, `CategoryTheory.Functor.existsUnique_lift_of_isDiscreteOpfibration_iff`: uniqueness and exact existence criterion for functor lifts from a groupoid with a weakly initial basepoint.
- `CategoryTheory.Functor.Elements.instIsDiscreteOpfibrationπ`, `CategoryTheory.Functor.Elements.monodromyπIsoULift`, `CategoryTheory.Functor.Elements.monodromyπIso`, `CategoryTheory.Functor.toElementsMonodromy`, `CategoryTheory.Functor.fromElementsMonodromy`, `CategoryTheory.Functor.elementsMonodromyEquivalence`, `CategoryTheory.Functor.grpdIsoElementsMonodromy`, `CategoryTheory.Functor.isDiscreteOpfibration_iff_exists_iso_elements`: discrete opfibration property of `Functor.Elements.π F`, natural isomorphism `(π F).monodromy ≅ F`, strict mutual inverses between `E` and `p.monodromy.Elements` over the base, isomorphism in `Grpd`, and characterization of covering morphisms via categories of elements, together with `[Nontrivial]` positive and negative witnesses.

**Sources**: [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*; [Higgins 1971](https://openalex.org/W1481441183), *Notes on Categories and Groupoids*; Hatcher 2002, *Algebraic topology*


### Semidirect Enhancement of Groupoids by Group Actions

`PaperLib.CategoryTheory.Groupoid.GroupEnhancement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/GroupEnhancement.lean) · 34 public theorems · 23 definitions · 689 lines

Given a group `Γ` acting strictly on a groupoid `C` by endofunctors (`GroupoidAction Γ C`), the *enhanced groupoid* `EnhancedGroupoid A` has the same underlying objects as `C`, while a morphism `X ⟶ Y` consists of an element `γ : Γ` together with a morphism `X.obj ⟶ (A.act γ⁻¹).obj Y.obj` in `C`. Composition is given by the semidirect (Grothendieck) law `(γ₂, F₂) ∘ (γ₁, F₁) = (γ₂ * γ₁, F₁ ≫ A_{γ₁⁻¹}(F₂))`.

**Main definitions**

- `CategoryTheory.GroupoidAction`: strict left action of a group `Γ` on a groupoid `C` by endofunctors, with `GroupoidAction.comap`, `GroupoidAction.restrictSubgroup`, `GroupoidAction.trivial`, and `GroupoidAction.ofThinMulAction`.
- `CategoryTheory.EnhancedGroupoid`, `CategoryTheory.EnhancedGroupoid.Hom`, `CategoryTheory.EnhancedGroupoid.instCategory`, `CategoryTheory.EnhancedGroupoid.instGroupoid`: objects, semidirect morphisms, and `Groupoid` structure on `EnhancedGroupoid A`.
- `CategoryTheory.EnhancedGroupoid.inl`, `CategoryTheory.EnhancedGroupoid.projEnd`, `CategoryTheory.EnhancedGroupoid.projAut`, `CategoryTheory.EnhancedGroupoid.endOfThin`, `CategoryTheory.EnhancedGroupoid.endMulEquiv`, `CategoryTheory.EnhancedGroupoid.autMulEquiv`: faithful base inclusion, projections to `Γ`, and canonical endomorphism and automorphism group isomorphisms for pairwise connected thin groupoids.
- `CategoryTheory.EnhancedGroupoid.mapEquivariant`, `CategoryTheory.EnhancedGroupoid.equivOfEquivariantThinEquiv`: equivariant functor lifting and equivalence of enhanced thin groupoids.
- `CategoryTheory.EnhancedGroupoid.IndiscreteObj`, `CategoryTheory.EnhancedGroupoid.zmodTwoAutMulEquiv`: indiscrete thin groupoid wrapper and concrete automorphism group isomorphism for `ZMod 2`.

**Main results**

- `CategoryTheory.EnhancedGroupoid.instFaithfulInl`: faithfulness of the base inclusion `C ⥤ EnhancedGroupoid A`.
- `CategoryTheory.EnhancedGroupoid.projAut_autMulEquiv`, `CategoryTheory.EnhancedGroupoid.autMonoidHom_injective`: section property and injectivity of the canonical homomorphism `Γ →* Aut X` on pairwise connected thin groupoids.
- `CategoryTheory.EnhancedGroupoid.not_injective_projAut_singleObjZModTwo`: sharpness example showing `projAut` fails to be injective when `Quiver.IsThin` is dropped.

**Sources**: [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*; [Higgins 1971](https://openalex.org/W1481441183), *Notes on Categories and Groupoids*; [Brown 1987](https://doi.org/10.1112/blms/19.2.113), *From Groups to Groupoids: a Brief Survey*


### Convolution Groupoid Algebras of Algebraic Partial Groupoids

`PaperLib.CategoryTheory.Groupoid.GroupoidAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/GroupoidAlgebra.lean) · 27 public theorems · 8 definitions · 691 lines

For a commutative semiring `R` and a Lawson partial groupoid `𝒢 : CategoryTheory.PartialGroupoid G`, this module constructs the convolution groupoid algebra `CategoryTheory.PartialGroupoid.GroupoidAlgebra R 𝒢` as finitely supported `R`-linear combinations on `G` with multiplication extending partial composition by zero on non-composable pairs: `of 𝒢 R g * of 𝒢 R h = of 𝒢 R (𝒢.mul g h hgh)` when `hgh : 𝒢.Comp g h`, and `0` otherwise. When the identity set `𝒢.identities` is finite, the sum of basis elements over `𝒢.identities` provides a multiplicative identity, making `GroupoidAlgebra R 𝒢` a unital `R`-algebra satisfying the expected universal property and recovering `MonoidAlgebra R M` when `𝒢 = PartialGroupoid.ofGroup M`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `CategoryTheory.PartialGroupoid.GroupoidAlgebra`: convolution groupoid algebra over `R` on `𝒢`.
- `CategoryTheory.PartialGroupoid.GroupoidAlgebra.of`: canonical basis embedding `G → GroupoidAlgebra R 𝒢`.
- `CategoryTheory.PartialGroupoid.GroupoidAlgebra.mul`: convolution product on `GroupoidAlgebra R 𝒢`.
- `CategoryTheory.PartialGroupoid.GroupoidAlgebra.toFinsuppLinearEquiv`, `CategoryTheory.PartialGroupoid.GroupoidAlgebra.basis`: canonical `R`-linear equivalence with `G →₀ R` and `R`-module basis indexed by `G`.
- `CategoryTheory.PartialGroupoid.GroupoidAlgebra.lift`: universal `R`-algebra homomorphism from `GroupoidAlgebra R 𝒢`.
- `CategoryTheory.PartialGroupoid.GroupoidAlgebra.ofGroupAlgEquivMonoidAlgebra`: canonical `R`-algebra isomorphism `GroupoidAlgebra R (PartialGroupoid.ofGroup M) ≃ₐ[R] MonoidAlgebra R M`.

**Main results**

- `CategoryTheory.PartialGroupoid.GroupoidAlgebra.of_mul_of_comp`, `CategoryTheory.PartialGroupoid.GroupoidAlgebra.of_mul_of_not_comp`: product formulas on basis elements.
- `CategoryTheory.PartialGroupoid.GroupoidAlgebra.instNonUnitalSemiring`, `CategoryTheory.PartialGroupoid.GroupoidAlgebra.instNonUnitalRing`: associative non-unital convolution algebra structure.
- `CategoryTheory.PartialGroupoid.GroupoidAlgebra.one_def`, `CategoryTheory.PartialGroupoid.GroupoidAlgebra.instSemiring`, `CategoryTheory.PartialGroupoid.GroupoidAlgebra.instRing`, `CategoryTheory.PartialGroupoid.GroupoidAlgebra.instAlgebra`: unital semiring, ring, and `R`-algebra structures when `𝒢.identities` is finite.
- `CategoryTheory.PartialGroupoid.GroupoidAlgebra.of_isIdentity_mul_self`, `CategoryTheory.PartialGroupoid.GroupoidAlgebra.of_isIdentity_mul_of_ne`: orthogonal idempotents on `𝒢.identities`.
- `CategoryTheory.PartialGroupoid.GroupoidAlgebra.lift_of`, `CategoryTheory.PartialGroupoid.GroupoidAlgebra.algHom_ext`: universal property evaluation and uniqueness.
- `CategoryTheory.PartialGroupoid.GroupoidAlgebra.nontrivial_groupoidAlgebra_pair_bool`: non-vacuity witness on `PartialGroupoid.pair Bool`.

**Sources**: [Renault 1980](https://doi.org/10.1007/bfb0091072), *A Groupoid Approach to C*-Algebras*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Abadie 2003](https://doi.org/10.1090/s0002-9939-03-07300-3), *On partial actions and groupoids*


### Degree Functors, Size Functors, and Kumjian–Pask Higher-Rank Graphs

`PaperLib.CategoryTheory.Groupoid.HigherRankGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/HigherRankGraph/Basic.lean) · 67 public theorems · 14 definitions · 1,118 lines

This module develops the grading and unique-factorization theory of higher-rank graphs ($k$-graphs) in the sense of Kumjian and Pask (2000), building on the categorical cancellation, atom, and equidivisibility foundations in `PaperLib.CategoryTheory.Groupoid.HigherRankGraph.Ideal`:

1. **Degree functors, size functors, and $\mathbb{N}^k$ grading**: extracting and constructing additive degree maps `Functor.degree` and `Functor.ofDegree` for functors `F : C ⥤ SingleObj (Multiplicative M)` into the single-object category of an additive monoid, their bundled equivalence `Functor.degreeEquiv`, rank-$1$ identification `Functor.finOneDegreeEquivNat`, isomorphism-detecting size functors (`IsSizeFunctor`), and coordinate order, $\ell^1$-length (`l1Norm`), and standard basis decompositions on `Fin k → ℕ`.
2. **Degree-`(m, n)` factorizations and Kumjian–Pask higher-rank `k`-graphs**: bundled composable factorizations `DegreeFactorization F a m n`, the higher-rank $k$-graph typeclass `IsHigherRankGraph F`, the canonical witness `IsHigherRankGraph.factorization`, all five fundamental structural theorems (degree-zero morphisms are identities, all isomorphisms are identities, every $k$-graph degree functor is a size functor, two-sided cancellation, and characterization of categorical atoms as morphisms of standard basis degree `Pi.single i 1`), and equidivisibility of $1$-graphs (`IsHigherRankGraph.toIsEquidivisibleCategory`).
3. **Canonical higher-rank `k`-graph constructions**: the single-object monoid $k$-graph `SingleObj (Multiplicative (Fin k → ℕ))`, the Cartesian product $(k_1 + k_2)$-graph `prodDegreeFunctor F₁ F₂`, the free word monoid $1$-graph `freeMonoidDegreeFunctor α`, and the non-commutative word-pair $2$-graph `wordPairDegreeFunctor α β`.

**Main declarations**

- `PaperLib.CategoryTheory.Functor.degree`, `PaperLib.CategoryTheory.Functor.ofDegree`, `PaperLib.CategoryTheory.Functor.degreeEquiv`, `PaperLib.CategoryTheory.Functor.finOneDegreeEquivNat`: additive degree maps associated to functors `C ⥤ SingleObj (Multiplicative M)` and their equivalences.
- `PaperLib.CategoryTheory.IsSizeFunctor`, `PaperLib.CategoryTheory.isSizeFunctor_iff`, `PaperLib.CategoryTheory.degree_eq_zero_iff`, `PaperLib.CategoryTheory.degree_isIso_comp`, `PaperLib.CategoryTheory.degree_comp_isIso`, `PaperLib.CategoryTheory.isSizeFunctor_finOneDegreeEquivNat_iff`: size functors whose kernel is precisely the class of isomorphisms.
- `PaperLib.CategoryTheory.HigherRankGraph.natPi_le_iff_exists_add`, `PaperLib.CategoryTheory.HigherRankGraph.l1Norm`, `PaperLib.CategoryTheory.HigherRankGraph.exists_single_one_add_of_ne_zero`, `PaperLib.CategoryTheory.HigherRankGraph.exists_eq_single_one_iff_l1Norm_eq_one`, `PaperLib.CategoryTheory.HigherRankGraph.eq_single_one_iff`, `PaperLib.CategoryTheory.HigherRankGraph.add_eq_single_one_iff`: coordinate order, $\ell^1$-norm, and standard basis decompositions on `Fin k → ℕ`.
- `PaperLib.CategoryTheory.DegreeFactorization`, `PaperLib.CategoryTheory.IsHigherRankGraph`, `PaperLib.CategoryTheory.isHigherRankGraph_iff`, `PaperLib.CategoryTheory.IsHigherRankGraph.factorization`, `PaperLib.CategoryTheory.IsHigherRankGraph.factorization_unique`: degree-`(m, n)` factorizations and Kumjian–Pask higher-rank $k$-graphs.
- `PaperLib.CategoryTheory.IsHigherRankGraph.degree_eq_zero_iff_eq_id`, `PaperLib.CategoryTheory.IsHigherRankGraph.isIso_iff_eq_id`, `PaperLib.CategoryTheory.IsHigherRankGraph.instIsSizeFunctor`, `PaperLib.CategoryTheory.IsHigherRankGraph.isLeftCancellativeCategory`, `PaperLib.CategoryTheory.IsHigherRankGraph.isRightCancellativeCategory`, `PaperLib.CategoryTheory.IsHigherRankGraph.isCancellativeCategory`, `PaperLib.CategoryTheory.IsHigherRankGraph.isAtom_iff`, `PaperLib.CategoryTheory.IsHigherRankGraph.toIsEquidivisibleCategory`, `PaperLib.CategoryTheory.not_isEquidivisibleCategory_singleObj_fin_nat`: structural properties of higher-rank $k$-graphs and equidivisibility of $1$-graphs versus rank `k ≥ 2`.
- `PaperLib.CategoryTheory.instIsHigherRankGraphIdSingleObj`, `PaperLib.CategoryTheory.prodDegreeFunctor`, `PaperLib.CategoryTheory.instIsHigherRankGraphProdDegreeFunctor`, `PaperLib.CategoryTheory.freeMonoidDegreeFunctor`, `PaperLib.CategoryTheory.instIsHigherRankGraphFreeMonoidDegreeFunctor`, `PaperLib.CategoryTheory.wordPairDegreeFunctor`, `PaperLib.CategoryTheory.instIsHigherRankGraphWordPairDegreeFunctor`, `PaperLib.CategoryTheory.exists_hom_comp_ne_wordPair`: canonical monoid, product, free-word, and non-commutative word-pair $k$-graphs.

**Sources**: [Kumjian & Pask 2000](https://doi.org/10.48550/arxiv.math/0007029), *Higher rank graph C*-algebras*; [Raeburn, Sims & Yeend 2003](https://doi.org/10.1017/s0013091501000645), *Higher-rank graphs and their C*-algebras*; [Robertson & Steger 1999](https://doi.org/10.1515/crll.1999.057), *Affine buildings, tiling systems and higher rank Cuntz-Krieger algebras*


### Cancellative Categories, Principal Morphism Ideals, Atoms, and Equidivisibility

`PaperLib.CategoryTheory.Groupoid.HigherRankGraph.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/HigherRankGraph/Ideal.lean) · 135 public theorems · 23 definitions · 1,360 lines

This module develops the foundational categorical algebra underlying higher-rank graphs ($k$-graphs) and Kumjian–Pask / Spielberg / Lawson category factorizations:

1. **Left, right, and two-sided cancellative categories**: `IsLeftCancellativeCategory`, `IsRightCancellativeCategory`, and `IsCancellativeCategory`, their characterizations via monomorphisms and epimorphisms, opposite-category duality, and permanence under groupoids, binary Cartesian products, faithful functors, wide subcategories, and single-object monoid categories.
2. **Principal morphism ideals, isomorphism orbits, and Green's relations**: principal right, left, and two-sided ideals (`principalRightIdeal`, `principalLeftIdeal`, `principalTwoSidedIdeal`) and right, left, and two-sided isomorphism orbits (`rightIsoOrbit`, `leftIsoOrbit`, `twoSidedIsoOrbit`) as `MorphismProperty C` classes, together with membership, inclusion, and orbit-equality characterizations and Green's equivalence relations `GreenR`, `GreenL`, and `GreenJ` (with setoids on `Arrow C`).
3. **Maximal principal right ideals, atoms, typed morphism chains, transversals, and equidivisibility**: maximal principal right ideals (`IsMaximalPrincipalRightIdeal`), categorical atoms (`IsAtom`, `atoms`), typed morphism chains in `Quiver.Path` with edge predicates (`MorphismProperty.AllEdges`), prefix-suffix length splittings, multiplicative closure via paths, existence of maximal right ideal transversals (`IsMaximalRightIdealTransversal`, `exists_isMaximalRightIdealTransversal`), equidivisible categories (`IsEquidivisibleCategory`), and nontrivial benchmarks on `SingleObj (Multiplicative ℕ)` and its Cartesian square.

**Main declarations**

- `PaperLib.CategoryTheory.IsLeftCancellativeCategory`, `PaperLib.CategoryTheory.IsRightCancellativeCategory`, `PaperLib.CategoryTheory.IsCancellativeCategory`, `PaperLib.CategoryTheory.isLeftCancellativeCategory_iff_forall_mono`, `PaperLib.CategoryTheory.isRightCancellativeCategory_iff_forall_epi`, `PaperLib.CategoryTheory.isLeftCancellativeCategory_prod_iff`, `PaperLib.CategoryTheory.isRightCancellativeCategory_prod_iff`, `PaperLib.CategoryTheory.isCancellativeCategory_prod_iff`: left, right, and two-sided cancellative categories and their `Mono`/`Epi`, opposite, groupoid, product, and `WideSubcategory` permanence.
- `PaperLib.CategoryTheory.principalRightIdeal`, `PaperLib.CategoryTheory.principalLeftIdeal`, `PaperLib.CategoryTheory.principalTwoSidedIdeal`, `PaperLib.CategoryTheory.rightIsoOrbit`, `PaperLib.CategoryTheory.leftIsoOrbit`, `PaperLib.CategoryTheory.twoSidedIsoOrbit`, `PaperLib.CategoryTheory.GreenR`, `PaperLib.CategoryTheory.GreenL`, `PaperLib.CategoryTheory.GreenJ`, `PaperLib.CategoryTheory.IsLeftCancellativeCategory.greenR_iff_rightIsoOrbit_eq`, `PaperLib.CategoryTheory.IsRightCancellativeCategory.greenL_iff_leftIsoOrbit_eq`, `PaperLib.CategoryTheory.greenRSetoid`, `PaperLib.CategoryTheory.greenLSetoid`, `PaperLib.CategoryTheory.greenJSetoid`: principal ideals, isomorphism orbits, Green's equivalence relations, and cancellative orbit characterizations.
- `PaperLib.CategoryTheory.IsMaximalPrincipalRightIdeal`, `PaperLib.CategoryTheory.IsAtom`, `PaperLib.CategoryTheory.atoms`, `PaperLib.CategoryTheory.MorphismProperty.AllEdges`, `PaperLib.CategoryTheory.MorphismProperty.AllEdges.exists_split_of_length_eq_add`, `PaperLib.CategoryTheory.MorphismProperty.multiplicativeClosure_iff_exists_path`: maximal principal right ideals, atoms, and typed morphism-chain splittings.
- `PaperLib.CategoryTheory.IsMaximalRightIdealTransversal`, `PaperLib.CategoryTheory.isMaximalRightIdealTransversal_iff`, `PaperLib.CategoryTheory.exists_isMaximalRightIdealTransversal`, `PaperLib.CategoryTheory.IsEquidivisibleCategory`: maximal principal right ideal transversals and equidivisible categories.
- `PaperLib.CategoryTheory.nontrivial_end_singleObj_multiplicative_nat`, `PaperLib.CategoryTheory.instIsEquidivisibleCategorySingleObjMultiplicativeNat`, `PaperLib.CategoryTheory.singleObj_multiplicative_nat_isAtom_iff`, `PaperLib.CategoryTheory.not_isEquidivisibleCategory_prod_singleObj_multiplicative_nat`: concrete nontrivial positive and negative benchmarks on `SingleObj (Multiplicative ℕ)`.

**Sources**: [Spielberg 2014](https://doi.org/10.1090/s0002-9947-2014-06008-x), *Groupoids and C*-algebras for categories of paths*; [Kumjian & Pask 2000](https://doi.org/10.48550/arxiv.math/0007029), *Higher rank graph C*-algebras*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*


### Trivial Product Actions and the Binary Odometer Zappa–Szép Action

`PaperLib.CategoryTheory.Groupoid.HigherRankGraph.Odometer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/HigherRankGraph/Odometer.lean) · 56 public theorems · 17 definitions · 711 lines

This module constructs concrete Zappa–Szép actions of groupoids on categories, establishing direct-product identifications and the non-semidirect degree-preserving binary odometer action:

1. **Single-object trivial actions and multi-object constant-isotropy actions**:
- `ZappaSzepAction.trivial M H`: trivial action of `SingleObj H` on `SingleObj M` (`g · x = x`, `g|_x = g`), with strict functor inverses `trivialToProd` and `trivialFromProd`, categorical equivalence `trivialEquivalence`, and isomorphism `trivialCatIso` in `Cat`.
- `ZappaSzepAction.constIsotropy 𝒳 H`: constant-isotropy action of `Discrete 𝒳 × SingleObj H` ($V \times H$) on any category `𝒳`, with strict mutual inverses `constIsotropyToProd` and `constIsotropyFromProd`, equivalence `constIsotropyEquivalence`, and isomorphism `constIsotropyCatIso` in `Cat`.
2. **Binary odometer Zappa–Szép action (`odometerZappaSzepAction`)**: little-endian binary word evaluation `binaryWordVal`, binary odometer addition `odometerWordAct`/`odometerFreeAct`, and carry quotient `odometerWordCarry`/`odometerFreeCarry` satisfying Euclidean division by $2^{|w|}$, yielding a degree-preserving Zappa–Szép action of `SingleObj (Multiplicative ℤ)` on the word-pair $2$-graph `SingleObj (FreeMonoid Bool × FreeMonoid Bool)` with nontrivial action and nontrivial carry restriction.

**Main declarations**

- `PaperLib.CategoryTheory.ZappaSzepAction.trivial`, `PaperLib.CategoryTheory.ZappaSzepAction.trivialEquivalence`, `PaperLib.CategoryTheory.ZappaSzepAction.trivialCatIso`: trivial single-object Zappa–Szép action and identification `BM ⋈ BH ≅ B(M × H)`.
- `PaperLib.CategoryTheory.constIsotropyEquiv`, `PaperLib.CategoryTheory.ZappaSzepAction.constIsotropy`, `PaperLib.CategoryTheory.ZappaSzepAction.constIsotropyEquivalence`, `PaperLib.CategoryTheory.ZappaSzepAction.constIsotropyCatIso`: multi-object constant-isotropy Zappa–Szép action and identification `𝒳 ⋈ (V × H) ≅ 𝒳 × BH`.
- `PaperLib.CategoryTheory.HigherRankGraph.binaryWordVal`, `PaperLib.CategoryTheory.HigherRankGraph.odometerWordAct`, `PaperLib.CategoryTheory.HigherRankGraph.odometerWordCarry`, `PaperLib.CategoryTheory.HigherRankGraph.odometerFreeAct`, `PaperLib.CategoryTheory.HigherRankGraph.odometerFreeCarry`, `PaperLib.CategoryTheory.odometerZappaSzepAction`, `PaperLib.CategoryTheory.isSizePreserving_odometerZappaSzepAction`: binary odometer Zappa–Szép action on `SingleObj (FreeMonoid Bool × FreeMonoid Bool)`, Euclidean division specification, degree preservation, and nontriviality witnesses.

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Brownlowe, Ramagge, Robertson & Whittaker 2014](https://doi.org/10.1016/j.jfa.2013.12.025), *Zappa–Szép products of semigroups and their C*-algebras*; [Brownlowe, Pask, Ramagge et al. 2016](https://doi.org/10.1007/s00233-016-9775-z), *Zappa–Szép product groupoids and C*-blends*


### Zappa–Szép Actions of Groupoids on Categories and Product Isomorphisms

`PaperLib.CategoryTheory.Groupoid.HigherRankGraph.ZappaSzep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/HigherRankGraph/ZappaSzep.lean) · 99 public theorems · 21 definitions · 1,081 lines

This module develops the Brin–Lawson theory of Zappa–Szép (self-similar) actions of groupoids on categories, their external Zappa–Szép product categories, degree-preserving actions, and internal unique-factorization reconstruction:

1. **Zappa–Szép actions (`ZappaSzepAction`)**: left actions `g · x` and right restrictions `g|_x` between a groupoid `G` and a category `𝒳` with object identification `φ : G ≃ 𝒳`, satisfying compatibility conditions (C1)–(C3) and self-similarity cocycle axioms (SS1)–(SS8), together with object-equality `@[simp]` lemmas, `eqToHom`-typed morphism rewrite rules, left cancellation of `g · -`, the inverse restriction formula `g⁻¹|_x = (g|_{g⁻¹ · x})⁻¹`, and degree/size preservation (`ZappaSzepAction.IsSizePreserving`, `ZappaSzepAction.inducedSizeFunctor`).
2. **External Zappa–Szép product category (`ZappaSzepCat`)**: the category `𝒳 ⋈ G` with wide, faithful, bijective-on-objects embeddings `ZappaSzepCat.inl` and `ZappaSzepCat.inr`, unique `𝒳G`-factorization, cross-commutation, and left-cancellation permanence (`IsLeftCancellativeCategory (ZappaSzepCat S) ↔ IsLeftCancellativeCategory 𝒳`).
3. **Internal Zappa–Szép reconstruction (`zappaSzepActionOfUniqueFactorization`)**: given a multiplicative morphism property `P : MorphismProperty C` satisfying `HasUniqueWideCoreFactorization P`, every isomorphism in `WideSubcategory P` is an identity, unique factorization induces a Zappa–Szép action of `Core C` on `WideSubcategory P` along `coreToWideEquiv P`, and the canonical functors `toZappaSzep` and `fromZappaSzep` are strict mutual inverses yielding both `zappaSzepEquivalence` and `zappaSzepCatIso`.

**Main declarations**

- `PaperLib.CategoryTheory.ZappaSzepAction`, `PaperLib.CategoryTheory.ZappaSzepAction.ext_iff`, `PaperLib.CategoryTheory.ZappaSzepAction.act_arrow_mk_eq_iff`, `PaperLib.CategoryTheory.ZappaSzepAction.res_inv`, `PaperLib.CategoryTheory.ZappaSzepAction.IsSizePreserving`, `PaperLib.CategoryTheory.ZappaSzepAction.inducedSizeFunctor`: Zappa–Szép actions of groupoids on categories, left-cancellation of `act`, inverse restriction identity, and degree preservation.
- `PaperLib.CategoryTheory.ZappaSzepCat`, `PaperLib.CategoryTheory.ZappaSzepCat.Hom`, `PaperLib.CategoryTheory.ZappaSzepCat.inlMap`, `PaperLib.CategoryTheory.ZappaSzepCat.inl`, `PaperLib.CategoryTheory.ZappaSzepCat.inr`, `PaperLib.CategoryTheory.ZappaSzepCat.hom_eq_inr_comp_inlMap`, `PaperLib.CategoryTheory.ZappaSzepCat.inlMap_comp_inr`, `PaperLib.CategoryTheory.ZappaSzepCat.isLeftCancellativeCategory_iff`: external Zappa–Szép product category, canonical embeddings, unique factorization, and left-cancellation permanence.
- `PaperLib.CategoryTheory.coreToWideEquiv`, `PaperLib.CategoryTheory.WideCoreFactorization`, `PaperLib.CategoryTheory.HasUniqueWideCoreFactorization`, `PaperLib.CategoryTheory.HasUniqueWideCoreFactorization.wideSubcategory_arrow_mk_eq_id_of_isIso`, `PaperLib.CategoryTheory.zappaSzepActionOfUniqueFactorization`, `PaperLib.CategoryTheory.fromZappaSzep`, `PaperLib.CategoryTheory.toZappaSzep`, `PaperLib.CategoryTheory.zappaSzepEquivalence`, `PaperLib.CategoryTheory.zappaSzepCatIso`: internal Zappa–Szép reconstruction and strict categorical isomorphism.

**Sources**: [Brin 2005](https://doi.org/10.1081/agb-200047404), *On the Zappa-Szép product*; [Brownlowe, Ramagge, Robertson & Whittaker 2014](https://doi.org/10.1016/j.jfa.2013.12.025), *Zappa–Szép products of semigroups and their C*-algebras*; [Brownlowe, Pask, Ramagge et al. 2016](https://doi.org/10.1007/s00233-016-9775-z), *Zappa–Szép product groupoids and C*-blends*; [Kumjian & Pask 2000](https://doi.org/10.48550/arxiv.math/0007029), *Higher rank graph C*-algebras*


### Pointed Groupoids, Homotopy Fibres, and Fibre Sequences

`PaperLib.CategoryTheory.Groupoid.HomotopyFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/HomotopyFiber.lean) · 50 public theorems · 29 definitions · 880 lines

This module develops the category-theoretic theory of pointed groupoids, pointed functors, homotopy fibres of functors into groupoids, comparison functors into homotopy fibres, fibre sequences of pointed groupoids, and the induced six-term exact sequence `1 → π₁(F) → π₁(E) → π₁(B) → π₀(F) → π₀(E) → π₀(B)` of fundamental groups and pointed sets of connected components. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.PointedGroupoid` and `CategoryTheory.PointedFunctor`: groupoids equipped with a distinguished basepoint object and functors equipped with a basepoint-preserving isomorphism.
- `CategoryTheory.HomotopyFiber` and `CategoryTheory.HomotopyFiberHom`: the homotopy fibre of a functor `p : E ⥤ B` over `b₀ : B`, together with its `Groupoid` instance `CategoryTheory.instGroupoidHomotopyFiber` and pointed structure `CategoryTheory.HomotopyFiber.pointed`.
- `CategoryTheory.cxfib` and `CategoryTheory.IsFibreSequence`: the comparison functor from `F` to `HomotopyFiber p.toFunctor B.pt` induced by a natural isomorphism `η : i ⋙ p ≅ const B.pt`, and the fibre-sequence property asserting that `cxfib i p η` is an equivalence for a pointed trivialization `η`.
- `CategoryTheory.PointedGroupoid.pi1` and `CategoryTheory.PointedGroupoid.pi0`: the vertex group at the basepoint and the pointed set of connected components, with induced maps `CategoryTheory.PointedGroupoid.pi1Map`, `CategoryTheory.PointedGroupoid.pi0Map`, and connecting map `CategoryTheory.connectingPi1Pi0`.

**Main results**

- `CategoryTheory.IsFibreSequence.pi1Map_injective`: exactness at `π₁(F)` (`pi1Map i` is injective).
- `CategoryTheory.IsFibreSequence.pi1Map_eq_one_iff_exists` and `CategoryTheory.IsFibreSequence.range_pi1Map_eq_ker_pi1Map`: exactness at `π₁(E)` (`(pi1Map i).range = (pi1Map p).ker`).
- `CategoryTheory.IsFibreSequence.connectingPi1Pi0_eq_pt_iff`: exactness at `π₁(B)`.
- `CategoryTheory.IsFibreSequence.pi0Map_eq_pt_iff_mem_range_connecting`: exactness at `π₀(F)`.
- `CategoryTheory.IsFibreSequence.pi0Map_eq_pt_iff_mem_range_pi0Map`: exactness at `π₀(E)`.

**Sources**: [Brown 1973](https://doi.org/10.1090/s0002-9947-1973-0341469-9), *Abstract homotopy theory and generalized sheaf cohomology*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical Algebra*; Hatcher 2002, *Algebraic topology*


### Symmetric Inverse Groupoids, Nystedt Global Actions, and Inverse Monoid Correspondences

`PaperLib.CategoryTheory.Groupoid.InductiveAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/InductiveAction.lean) · 34 public theorems · 17 definitions · 660 lines

Builds on `PaperLib.CategoryTheory.Groupoid.InductiveGroupoid` to develop:

1. **Symmetric inverse groupoid `(PartialPerm X)ᵐᵒᵖ`**: domain, range, composability (`dom f = ran g`), identity (`partialId A`), unit (`partialId Set.univ`), and product formulas for `ofInverseSemigroup (PartialPerm X)ᵐᵒᵖ`, plus `InverseMonoid (ExelMonoid G)` and `IsCoveringHom` (`isCoveringHom_iff_map_one`).
2. **Nystedt global groupoid actions**: `GlobalGroupoidAction 𝒢 X` over `PEquiv` with automatic inversion (`act_inv`), domain/range identities (`domSet_eq_domSet_dom`, `ranSet_eq_domSet_ran`), `GlobalGroupoidAction.equivCoveringHom`, `GlobalGroupoidAction.IsInductive`, and `isInductive_iff`.
3. **Four-way correspondence on inverse monoids**: `monoidHomPartialPermOpEquivUnitalInductiveHom`, `unitalInductiveHomEquivCoveringInductiveHom`, `coveringInductiveHomEquivInductiveGlobalAction`, and `monoidHomEquivInductiveGlobalAction`.
4. **Concrete `[Nontrivial]` witnesses**: `ExelMonoid (Multiplicative ℤ)`, non-ordered groupoid on `Multiplicative ℤ`, non-inductive ordered groupoid on `Bool`, non-covering inductive hom, inductive `selfGlobalAction`, and monotone unital non-inductive `nonInductiveActionBool`.

**Main declarations**

- `PartialGroupoid.instInverseMonoidExelMonoid`, `PartialGroupoid.partialPermOp_dom`, `PartialGroupoid.partialPermOp_ran`, `PartialGroupoid.partialPermOp_comp_iff`, `PartialGroupoid.partialPermOp_isIdentity_iff`, `PartialGroupoid.IsCoveringHom`, `PartialGroupoid.isCoveringHom_iff_map_one`, `GlobalGroupoidAction`, `GlobalGroupoidAction.equivCoveringHom`, `GlobalGroupoidAction.IsInductive`, `GlobalGroupoidAction.isInductive_iff`, `PartialGroupoid.monoidHomEquivInductiveGlobalAction`.
- ##; Nystedt (2018); `arXiv:1905.09389` Section 4.1.

**Sources**: [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Gilbert 2004](https://doi.org/10.1016/j.jpaa.2004.11.006), *Actions and expansions of ordered groupoids*; [Bagio & Paques 2012](https://doi.org/10.1080/00927872.2011.592889), *Partial Groupoid Actions: Globalization, Morita Theory, and Galois Theory*


### Ordered and Inductive Groupoids and the Ehresmann–Schein–Nambooripad Correspondence

`PaperLib.CategoryTheory.Groupoid.InductiveGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/InductiveGroupoid.lean) · 89 public theorems · 13 definitions · 1,123 lines

Single-sorted algebraic theory of ordered and inductive groupoids (Lawson 1998, Ch. 4), built directly on `CategoryTheory.PartialGroupoid`, `InverseSemigroup`, `InverseMonoid`, and `Pseudogroup`:

1. **Ordered and inductive groupoids**: `PartialGroupoid.IsOrderedGroupoid` (`(OG1)–(OG3)`), unique restrictions `restrict` and corestrictions `corestrict`, monotonicity of `dom`/`ran`, downward closure of identities, product restriction laws, `PartialGroupoid.IsInductiveGroupoid`, and binary identity meets `idemInf` with preservation under `ran (restrict x ·)`.
2. **Inverse semigroups to inductive groupoids**: `ofInverseSemigroup S` equipped with the natural partial order (`naturalPartialOrder S` or any compatible `[PartialOrder S]`, including any `[Pseudogroup P]`) is an inductive groupoid with `restrict x e = x * e`, `corestrict x f = f * x`, and `idemInf e f = e * f`.
3. **Pseudoproduct and round-trips**: `pseudoproduct` (`x ⊗ y = (x | e) * (e | y)` for `e = d(x) ∧ r(y)`) extends `𝒢.mul`, is associative, satisfies `(x ⊗ y)⁻¹ = y⁻¹ ⊗ x⁻¹`, has idempotents `𝒢.identities`, and yields `toInverseSemigroup`. Both round-trips are exact: `ofInverseSemigroup_pseudoproduct_eq`, `naturalLE_toInverseSemigroup_iff`, and `ofInverseSemigroup_toInverseSemigroup_eq`.
4. **Ordered and inductive homomorphisms**: `IsOrderedHom` preserves `restrict`/`corestrict`; `IsInductiveHom` is equivalent to preserving `pseudoproduct` (`isInductiveHom_iff_map_pseudoproduct`), yielding `isMulHom_iff_isInductiveHom`, `mulHomEquivInductiveHom`, and `monoidHomEquivUnitalInductiveHom`.

**Main declarations**

- `PartialGroupoid.IsOrderedGroupoid`, `PartialGroupoid.IsOrderedGroupoid.restrict`, `PartialGroupoid.IsOrderedGroupoid.corestrict`, `PartialGroupoid.IsInductiveGroupoid`, `PartialGroupoid.IsInductiveGroupoid.idemInf`, `PartialGroupoid.ofInverseSemigroup_mul`, `PartialGroupoid.ofInverseSemigroup_isOrderedGroupoid`, `PartialGroupoid.ofInverseSemigroup_isInductiveGroupoid`, `PartialGroupoid.ofInverseSemigroup_isInductiveGroupoid_of_pseudogroup`, `PartialGroupoid.ofInverseSemigroup_restrict_eq`, `PartialGroupoid.ofInverseSemigroup_corestrict_eq`, `PartialGroupoid.ofInverseSemigroup_idemInf_eq`, `PartialGroupoid.IsInductiveGroupoid.pseudoproduct`, `PartialGroupoid.IsInductiveGroupoid.toInverseSemigroup`, `PartialGroupoid.IsInductiveGroupoid.naturalLE_toInverseSemigroup_iff`, `PartialGroupoid.IsInductiveGroupoid.ofInverseSemigroup_toInverseSemigroup_eq`, `PartialGroupoid.ofInverseSemigroup_pseudoproduct_eq`, `PartialGroupoid.IsOrderedHom`, `PartialGroupoid.IsInductiveHom`, `PartialGroupoid.isInductiveHom_iff_map_pseudoproduct`, `PartialGroupoid.isMulHom_iff_isInductiveHom`, `PartialGroupoid.mulHomEquivInductiveHom`, `PartialGroupoid.monoidHomEquivUnitalInductiveHom`.
- ##; Lawson (1998), *Inverse Semigroups*, Chapter 4; `arXiv:1905.09389`.

**Sources**: [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Gilbert 2004](https://doi.org/10.1016/j.jpaa.2004.11.006), *Actions and expansions of ordered groupoids*


### Normal Subgroupoids, Groupoid Congruences, and Quotient Groupoids

`PaperLib.CategoryTheory.Groupoid.NormalSubgroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/NormalSubgroupoid.lean) · 101 public theorems · 14 definitions · 1,197 lines

This module develops the complete lattice algebra of full, isotropy-disconnected, wide, and normal subgroupoids of a groupoid `C` (with sharp `[Nontrivial]` counterexamples on `Codiscrete Bool × SingleObj (Multiplicative (ZMod 2))` and `Codiscrete (Fin 3) × SingleObj (Multiplicative (ZMod 2))`), normal subgroupoid congruences `CategoryTheory.Subgroupoid.homRel` and quotient groupoids `CategoryTheory.Subgroupoid.Quotient`, the order isomorphism between totally disconnected normal subgroupoids and categorical congruences on `C`, and universal quotient factorization together with the First Isomorphism Theorem for groupoids and vertex groups. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.Subgroupoid.boolPairZero`, `CategoryTheory.Subgroupoid.boolPairOne`: wide subgroupoids of `Codiscrete Bool × SingleObj (Multiplicative (ZMod 2))` separating `(S ⊔ T).disconnect` from `S.disconnect ⊔ T.disconnect`.
- `CategoryTheory.Subgroupoid.fin3PairZero`, `CategoryTheory.Subgroupoid.fin3PairOne`: wide normal subgroupoids of `Codiscrete (Fin 3) × SingleObj (Multiplicative (ZMod 2))` whose supremum is not normal.
- `CategoryTheory.instPartialOrderSubtypeCongruence`: partial order on bundled categorical congruences `{r : HomRel C // Congruence r}` ordered arrowwise.
- `CategoryTheory.Subgroupoid.homRel`, `CategoryTheory.Subgroupoid.Quotient`, `CategoryTheory.Subgroupoid.quotientFunctor`: parallel-arrow congruence `∼_N` attached to a normal subgroupoid `N`, quotient groupoid `C / N`, and canonical quotient functor.
- `CategoryTheory.Subgroupoid.ofCongruence`, `CategoryTheory.Subgroupoid.totallyDisconnectedNormalOrderIsoCongruence`: totally disconnected normal subgroupoid `ker (Quotient.functor r)` associated to a congruence `r` and the resulting order isomorphism `{N : Subgroupoid C // N.IsNormal ∧ N.IsTotallyDisconnected} ≃o {r : HomRel C // Congruence r}`.
- `CategoryTheory.Subgroupoid.quotientLift`, `CategoryTheory.Subgroupoid.kerLift`, `CategoryTheory.Subgroupoid.quotientVertexGroupMulEquiv`, `CategoryTheory.Subgroupoid.vertexGroupQuotientKerMulEquivRange`, `CategoryTheory.Subgroupoid.quotientKerDisconnectEquivalence`: universal quotient descent, factorization through the isotropy kernel, vertex-group First Isomorphism Theorems, and the global equivalence `(ker Φ).disconnect.Quotient ≌ D`.

**Main results**

- `CategoryTheory.Subgroupoid.full_le_full_iff`, `CategoryTheory.Subgroupoid.full_injective`, `CategoryTheory.Subgroupoid.full_inf`, `CategoryTheory.Subgroupoid.full_iInf`, `CategoryTheory.Subgroupoid.full_sInf`: order-embedding and infimum preservation for `full`.
- `CategoryTheory.Subgroupoid.disconnect_eq_inf_top_disconnect`, `CategoryTheory.Subgroupoid.disconnect_mono`, `CategoryTheory.Subgroupoid.disconnect_idem`, `CategoryTheory.Subgroupoid.disconnect_eq_self_iff`, `CategoryTheory.Subgroupoid.disconnect_inf`, `CategoryTheory.Subgroupoid.disconnect_sInf_of_nonempty`, `CategoryTheory.Subgroupoid.disconnect_iInf`, `CategoryTheory.Subgroupoid.iSup_disconnect_le`, `CategoryTheory.Subgroupoid.isTotallyDisconnected_sSup`, `CategoryTheory.Subgroupoid.isTotallyDisconnected_iSup`, `CategoryTheory.Subgroupoid.isTotallyDisconnected_sup`: isotropy-disconnection algebra.
- `CategoryTheory.Subgroupoid.isWide_iff_discrete_le`, `CategoryTheory.Subgroupoid.IsWide.inf`, `CategoryTheory.Subgroupoid.IsWide.sInf`, `CategoryTheory.Subgroupoid.IsWide.iInf`, `CategoryTheory.Subgroupoid.IsWide.sSup`, `CategoryTheory.Subgroupoid.IsWide.iSup`, `CategoryTheory.Subgroupoid.IsNormal.inf`, `CategoryTheory.Subgroupoid.IsNormal.iInf`, `CategoryTheory.Subgroupoid.IsNormal.sSup_of_isTotallyDisconnected`, `CategoryTheory.Subgroupoid.IsNormal.iSup_of_isTotallyDisconnected`, `CategoryTheory.Subgroupoid.IsNormal.sup_of_isTotallyDisconnected`: lattice closure of wide, normal, and totally disconnected normal subgroupoids.
- `CategoryTheory.Subgroupoid.sup_boolPairZero_boolPairOne_disconnect_ne`, `CategoryTheory.Subgroupoid.not_isNormal_sup_fin3PairZero_fin3PairOne`: sharp `[Nontrivial]` counterexamples showing `disconnect` and `IsNormal` fail to distribute over/preserve joins in general.
- `CategoryTheory.Subgroupoid.IsNormal.homRel_four_iff`, `CategoryTheory.Subgroupoid.IsNormal.congruence`, `CategoryTheory.Subgroupoid.quotientFunctor_map_eq_iff`, `CategoryTheory.Subgroupoid.ker_quotientFunctor`, `CategoryTheory.Subgroupoid.ofCongruence_homRel`, `CategoryTheory.Subgroupoid.ofCongruence_homRel_self`: four-way equivalence for `homRel`, congruence criterion, kernel of `quotientFunctor`, and mutual inverse laws.
- `CategoryTheory.Subgroupoid.respects_homRel_iff_disconnect_le_ker`, `CategoryTheory.Subgroupoid.existsUnique_quotientLift`, `CategoryTheory.Subgroupoid.instFaithfulKerLift`, `CategoryTheory.Subgroupoid.faithful_iff_ker_disconnect_eq_discrete`, `CategoryTheory.Subgroupoid.faithful_iff_forall_mapVertexGroup_ker_eq_bot`, `CategoryTheory.Subgroupoid.ker_eq_discrete_iff`, `CategoryTheory.Subgroupoid.mapVertexGroup_quotientFunctor_ker`, `CategoryTheory.Subgroupoid.mapVertexGroup_quotientFunctor_surjective`, `CategoryTheory.Subgroupoid.mapVertexGroup_ker`, `CategoryTheory.Subgroupoid.instIsEquivalenceKerLift`: universal quotient property, faithfulness and kernel-discreteness criteria, vertex-group exactness, and the First Isomorphism Theorem.

**Sources**: [Higgins 1971](https://openalex.org/W1481441183), *Notes on Categories and Groupoids*; [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*; [Brown & Spencer 1976](https://openalex.org/W1482405718), *Double groupoids and crossed modules*


### Single-Sorted Partial Categories

`PaperLib.CategoryTheory.Groupoid.PartialCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/PartialCategory.lean) · 146 public theorems · 37 definitions · 1,263 lines

Single-sorted algebraic theory of partial categories (Lawson 1998, Ch. 3; Ehresmann 1965), morphisms, canonical constructors, and bidirectional bridges to Mathlib's `CategoryTheory.SmallCategory` and `CategoryTheory.PartialGroupoid`.

**Main declarations**

- `CategoryTheory.PartialCategory`, `CategoryTheory.PartialCategory.Comp`, `CategoryTheory.PartialCategory.comp`, `CategoryTheory.PartialCategory.comp_iff_dom_eq_ran`, `CategoryTheory.PartialCategory.comp_assoc`, `CategoryTheory.PartialCategory.comp_assoc_iff`: axiomatic single-sorted partial category, composability, totalized composition, and associative composability.
- `CategoryTheory.PartialCategory.IsIdentity`, `CategoryTheory.PartialCategory.identities`, `CategoryTheory.PartialCategory.Identities`, `CategoryTheory.PartialCategory.domId`, `CategoryTheory.PartialCategory.ranId`, `CategoryTheory.PartialCategory.isIdentity_iff_isPartialIdentity`, `CategoryTheory.PartialCategory.dom_unique`, `CategoryTheory.PartialCategory.ran_unique`: identities, uniqueness of source/target identities, and equivalence with `IsPartialIdentity`.
- `CategoryTheory.PartialCategory.IsHom`, `CategoryTheory.PartialCategory.IsStrongHom`, `CategoryTheory.PartialCategory.Hom`, `CategoryTheory.PartialCategory.StrongHom`, `CategoryTheory.PartialCategory.Iso`, `CategoryTheory.PartialCategory.isStrongHom_iff_injOn_identities`, `CategoryTheory.PartialCategory.isHom_equiv_symm`: homomorphisms, strong homomorphisms, isomorphisms, and characterization of strongness by injectivity on identities.
- `CategoryTheory.PartialCategory.toSmallCategory`, `CategoryTheory.PartialCategory.ofSmallCategory`, `CategoryTheory.PartialCategory.ofSmallCategoryIdentitiesEquiv`, `CategoryTheory.PartialCategory.isoOfSmallCategoryToSmallCategory`, `CategoryTheory.PartialCategory.homEquivFunctor`: bidirectional bridge with `SmallCategory` and functor equivalence.
- `CategoryTheory.PartialGroupoid.toPartialCategory`, `CategoryTheory.PartialCategory.exists_injective_hom_partialGroupoid_iff_functor_groupoid`: embedding of `PartialGroupoid` into `PartialCategory` and characterization of partial categories embedding into partial groupoids via faithful object-injective functors into groupoids.
- `CategoryTheory.PartialCategory.empty`, `CategoryTheory.PartialCategory.ofMonoid`, `CategoryTheory.PartialCategory.pair`, `CategoryTheory.PartialCategory.anchor`, `CategoryTheory.PartialCategory.discrete`, `CategoryTheory.PartialCategory.ofPreorder`, `CategoryTheory.PartialCategory.prod`, `CategoryTheory.PartialCategory.sigma`, `CategoryTheory.PartialCategory.boolAnd`: canonical constructors together with `[Nontrivial]` separation witnesses on `pair Bool`, `ofPreorder Bool`, and `boolAnd`.

**Sources**: [Abadie 2003](https://doi.org/10.1090/s0002-9939-03-07300-3), *On partial actions and groupoids*; [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*; [Higgins 1971](https://openalex.org/W1481441183), *Notes on Categories and Groupoids*


### Algebraic Partial Groupoids (Lawson and Renault Formulations)

`PaperLib.CategoryTheory.Groupoid.PartialGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/PartialGroupoid.lean) · 177 public theorems · 45 definitions · 1,153 lines

Single-sorted algebraic theory of groupoids (Lawson 1998, Ch. 3; Renault 1980, Def. 1.1; Ávila–Marín–Pinedo, `arXiv:1905.09389`, §§2–3): Lawson `PartialGroupoid`, `Comp`, `mul`, `IsIdentity`, unique `dom`/`ran`/`inv`, `comp_iff_dom_eq_ran` ($\exists g h \iff d(g) = r(h)$), cancellation, `inv_mul`, five identity characterizations, `equivRenaultGroupoid` with `RenaultGroupoid` ((G1)–(G4)), `IsotropyGroup` (`Group`) and `isotropyBundle`, morphisms (`IsHom`, `IsStrongHom`, `ker`, `Hom`, `StrongHom`, `Iso`), constructors (`empty`, `ofGroup`, `pair` with $(y, z)(x, y) = (x, z)$ and strong `anchor` of kernel $\mathrm{Iso}(\mathcal{G})$, `prod`, `sigma`, `ofInverseSemigroup`), bridge with `CategoryTheory.Groupoid`, and `[Nontrivial]` witnesses.

**Main declarations**

- `IsPartialIdentity`, `PartialGroupoid`, `RenaultGroupoid`, `PartialGroupoid.equivRenaultGroupoid`, `PartialGroupoid.Comp`, `PartialGroupoid.mul`, `PartialGroupoid.IsIdentity`, `PartialGroupoid.dom`, `PartialGroupoid.identities`, `PartialGroupoid.ran`, `PartialGroupoid.inv`, `PartialGroupoid.ker`, `PartialGroupoid.comp_iff_dom_eq_ran`, `PartialGroupoid.inv_unique`, `PartialGroupoid.inv_mul`, `PartialGroupoid.isotropySet`, `PartialGroupoid.IsotropyGroup`, `PartialGroupoid.isotropyBundle`, `PartialGroupoid.IsHom`, `PartialGroupoid.IsStrongHom`, `PartialGroupoid.Hom`, `PartialGroupoid.StrongHom`, `PartialGroupoid.Iso`, `PartialGroupoid.empty`, `PartialGroupoid.prod`, `PartialGroupoid.ofGroup`, `PartialGroupoid.pair`, `PartialGroupoid.anchor`, `PartialGroupoid.sigma`, `PartialGroupoid.ofInverseSemigroup`, `PartialGroupoid.toCatGroupoid`, `PartialGroupoid.ofCatGroupoid`, `PartialGroupoid.isotropyGroupMulEquivEnd`, `PartialGroupoid.isotropyGroupMulEquivAut`, `PartialGroupoid.ofCatGroupoidIdentitiesEquiv`, `PartialGroupoid.ofCatGroupoidIsotropyMulEquivEnd`, `PartialGroupoid.isoOfCatGroupoidToCatGroupoid`.
- ##; `arXiv:1905.09389` Section 2 (Defs. 2.1–2.2, Props. 2.5–2.12), Section 3, and Example 3.13.

**Sources**: [Renault 1980](https://doi.org/10.1007/bfb0091072), *A Groupoid Approach to C*-Algebras*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Abadie 2003](https://doi.org/10.1090/s0002-9939-03-07300-3), *On partial actions and groupoids*


### Subgroupoids, Normal & Strictly Normal Subgroupoids, Quotients, and Isomorphism Theorems

`PaperLib.CategoryTheory.Groupoid.PartialNormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/PartialNormal.lean) · 131 public theorems · 30 definitions · 1,429 lines

Reusable algebraic theory of subgroupoids, pointwise products `HK`, conjugation, normal and strictly normal subgroupoids, sharp left-coset congruence criteria, quotient partial groupoids, the correspondence `OrderIso`s, and the First, Second, Third, and Direct-Product Isomorphism Theorems for `PartialGroupoid` (Lawson 1998, Ch. 3; Ávila–Marín–Pinedo, `arXiv:1905.09389`, §3).

**Main declarations**

- `IsSubgroupoidClosed`, `IsSubgroupoid`, `IsWideClosed`, `IsWideSubgroupoid`, `induce`, `subtypeStrongHom`, `setMul`, `isSubgroupoidClosed_setMul_iff_comm`, `conjSet`, `IsNormalClosed`, `IsNormalSubgroupoid`, `IsStrictlyNormalClosed`, `IsStrictlyNormalSubgroupoid`, `conjSet_nonempty_iff_identities_subset`, `ker_subset_isotropyBundle_of_isStrongHom`, `IsNormalIn`, `IsStrictlyNormalIn`, `leftCosetRel`, `equivalence_leftCosetRel`, `leftCosetSetoid`, `LeftCoset`, `quotientMk`, `comp_invariant_leftCosetRel_iff`, `strongCongruence_leftCosetRel_iff`, `quotientGroupoid`, `quotientStrongHom`, `setMul_ker_eq_preimage_image`, `injective_iff_ker_eq_identities`, `correspondenceOrderIso`, `normalCorrespondenceOrderIso`, `strictlyNormalCorrespondenceOrderIso`, `isoOfQuotient`, `firstIso`, `firstIsoRange`, `quotientIdentitiesIso`, `secondIso`, `thirdIso`, `prodQuotientIso`.
- ##; `arXiv:1905.09389` Section 3 (Defs. 3.1, 3.5; Remark 3.6; Props. 3.14–3.15; Thms. 3.16, 3.18, 3.20; Examples 3.17; Remark 3.19).

**Sources**: [Higgins 1971](https://openalex.org/W1481441183), *Notes on Categories and Groupoids*; [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*


### Tilson Semigroupoids, Identities, Idempotents, and Categorical Bridges

`PaperLib.CategoryTheory.Groupoid.Semigroupoid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/Semigroupoid/Basic.lean) · 128 public theorems · 33 definitions · 1,122 lines

This module develops the foundational theory of two-sorted *Tilson semigroupoids* (directed graphs equipped with a partial associative multiplication on composable arrow pairs), their morphisms and isomorphisms, local identities and idempotents, vertex endomorphism semigroups, the two-way algebraic bridges to semigroups and categories, and concrete finite separation witnesses.

**Main declarations**

- `PaperLib.CategoryTheory.Semigroupoid`: bundled structure on arrow carrier `S` and object carrier `Obj` with maps `dom, cod : S → Obj` and partial associative multiplication `mul s t h` on pairs satisfying `dom s = cod t`.
- `PaperLib.CategoryTheory.Semigroupoid.Comp`, `PaperLib.CategoryTheory.Semigroupoid.composablePairs`, `PaperLib.CategoryTheory.Semigroupoid.mulPair`, `PaperLib.CategoryTheory.Semigroupoid.op`: composability relation, set of composable pairs, bundled pair multiplication, and opposite semigroupoid.
- `PaperLib.CategoryTheory.Semigroupoid.Hom`, `PaperLib.CategoryTheory.Semigroupoid.Iso`: bundled morphisms and isomorphisms of semigroupoids with identity, composition, symmetry, and transitivity.
- `PaperLib.CategoryTheory.Semigroupoid.IsIdentityOver`, `PaperLib.CategoryTheory.Semigroupoid.IsIdentity`, `PaperLib.CategoryTheory.Semigroupoid.HasIdentities`, `PaperLib.CategoryTheory.Semigroupoid.IsIdempotent`, `PaperLib.CategoryTheory.Semigroupoid.idempotents`, `PaperLib.CategoryTheory.Semigroupoid.EndArrow`, `PaperLib.CategoryTheory.Semigroupoid.Hom.endArrowMulHom`, `PaperLib.CategoryTheory.Semigroupoid.IsIdentityOver.endArrowMonoid`, `PaperLib.CategoryTheory.Semigroupoid.HasIdentities.endArrowMonoid`: vertex identities, uniqueness of identities at a vertex, idempotent loops, the canonical vertex endomorphism subsemigroup `Semigroup (𝒮.EndArrow u)` (and monoid under a vertex identity), and restriction of morphisms.
- `PaperLib.CategoryTheory.Semigroupoid.ofSemigroup`, `PaperLib.CategoryTheory.Semigroupoid.toSemigroup`, `PaperLib.CategoryTheory.Semigroupoid.HasIdentities.toMonoid`, `PaperLib.CategoryTheory.Semigroupoid.semigroupEquivSemigroupoidPUnit`: equivalence between semigroups on `S` and single-object semigroupoids `Semigroupoid S PUnit`, with the monoid specialization.
- `PaperLib.CategoryTheory.Semigroupoid.ofCategory`, `PaperLib.CategoryTheory.Semigroupoid.ArrowHom`, `PaperLib.CategoryTheory.Semigroupoid.HasIdentities.toCategory`, `PaperLib.CategoryTheory.Semigroupoid.HasIdentities.isoOfCategory`: bridge between Mathlib categories and semigroupoids possessing identities at every object.
- `PaperLib.CategoryTheory.Semigroupoid.directedEdgeSemigroupoid`, `PaperLib.CategoryTheory.Semigroupoid.halfUnitalSemigroupoid`, `PaperLib.CategoryTheory.Semigroupoid.isEmpty_iso_halfUnitalSemigroupoid_ofCategory`, `PaperLib.CategoryTheory.Semigroupoid.isEmpty_iso_halfUnitalSemigroupoid_ofSemigroup`: concrete `[Nontrivial]` separation witnesses establishing the sharpness of self-composability in `IsIdentity` and separating semigroupoids from both single-object semigroups and categories.

**Sources**: [Lawson 1998](https://openalex.org/W1594985246), *Inverse Semigroups: The Theory of Partial Symmetries*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Tilson 1987](https://doi.org/10.1016/0022-4049(87)90108-3), *Categories as algebra: An essential ingredient in the theory of monoids*


### Inverse Semigroupoids, Vagner–Preston Uniqueness, and the Natural Partial Order

`PaperLib.CategoryTheory.Groupoid.Semigroupoid.Inverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/Semigroupoid/Inverse.lean) · 111 public theorems · 12 definitions · 1,155 lines

This module develops two-sorted *inverse semigroupoids* (Tilson semigroupoids in which every arrow admits a unique Vagner–Preston generalized inverse), establishing the Vagner–Preston–Cordeiro characterization via regularity and commutativity of composable idempotents, the inversive and idempotent calculus, automatic preservation of inverses along semigroupoid homomorphisms, the four-way characterization and monotonicity laws of the canonical natural partial order, the algebraic bridges to inverse semigroups, categorical groupoids, and Lawson–Renault partial groupoids, and a concrete multi-object finite separation witness.

**Main declarations**

- `PaperLib.CategoryTheory.Semigroupoid.IsInverseOf`, `PaperLib.CategoryTheory.Semigroupoid.IsRegular`, `PaperLib.CategoryTheory.Semigroupoid.IsInverse`, `PaperLib.CategoryTheory.Semigroupoid.isInverse_iff_isRegular_and_idempotents_comm`, `PaperLib.CategoryTheory.Semigroupoid.IsInverse.ofInv`: generalized inverses, regularity, inverse semigroupoids, and Vagner–Preston–Cordeiro uniqueness via commuting composable idempotents.
- `PaperLib.CategoryTheory.Semigroupoid.inv`, `PaperLib.CategoryTheory.Semigroupoid.invMulSelf`, `PaperLib.CategoryTheory.Semigroupoid.mulInvSelf`: unique generalized inverse $s^*$, source idempotent $s^* s$, and target idempotent $s s^*$, with `inv_mul`, `mul_isIdempotent`, `mul_comm_of_isIdempotent`, `conj_isIdempotent`, `inv_conj_isIdempotent`, `isIdentity_iff_unit_laws`, `Hom.map_inv`, and `instIsInverseOp`.
- `PaperLib.CategoryTheory.Semigroupoid.le`, `PaperLib.CategoryTheory.Semigroupoid.le_tfae`, `PaperLib.CategoryTheory.Semigroupoid.partialOrder`: canonical natural partial order $s \le t$, its four-way idempotent characterization, downward closure of idempotents `isIdempotent_of_le`, monotonicity laws, vertex idempotent meet bounds, and conjugation bounds.
- `PaperLib.CategoryTheory.Semigroupoid.instInverseSemigroupEndArrow`, `PaperLib.CategoryTheory.Semigroupoid.instIsInverseOfSemigroup`, `PaperLib.CategoryTheory.Semigroupoid.toInverseSemigroup`, `PaperLib.CategoryTheory.Semigroupoid.instIsInverseOfGroupoid`, `PaperLib.CategoryTheory.Semigroupoid.ofPartialGroupoid`, `PaperLib.CategoryTheory.Semigroupoid.instIsInverseOfPartialGroupoid`, `PaperLib.CategoryTheory.Semigroupoid.semilatticeLoopSemigroupoid`: vertex endomorphism inverse semigroups, algebraic and categorical bridges, and a `2`-object, `4`-arrow separation witness.

**Sources**: [Lawson 1998](https://openalex.org/W1594985246), *Inverse Semigroups: The Theory of Partial Symmetries*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*; [Kastl 1979](https://doi.org/10.1515/9783112708651-006), *Inverse categories*; [Cockett & Lack 2002](https://doi.org/10.1016/s0304-3975(00)00382-0), *Restriction categories I: categories of partial maps*; [Tilson 1987](https://doi.org/10.1016/0022-4049(87)90108-3), *Categories as algebra: An essential ingredient in the theory of monoids*


### Symmetric Groupoids, Groupoid Actions, Cayley Digraphs, and Equivariant Bijections

`PaperLib.CategoryTheory.Groupoid.SymmetricActionCayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Groupoid/SymmetricActionCayley.lean) · 37 public theorems · 16 definitions · 607 lines

This module develops the general theory of groupoid actions via functors into the symmetric groupoid $\mathcal{S}(\mathbb{X})$ of subsets and bijections on a type $\mathbb{X}$:

1. **Symmetric groupoid $\mathcal{S}(\mathbb{X})$**: `SymmGroupoidObj 𝕏` (subsets of `𝕏`), morphisms `SymmGroupoidHom S T` (bijections `↥S.carrier ≃ ↥T.carrier`), the groupoid instance `instGroupoidSymmGroupoidObj`, and application/extensionality API `symmHomApply`.
2. **Groupoid actions and Cayley digraphs**: `SymmGroupoidAction 𝒢 𝕏 := 𝒢 ⥤ SymmGroupoidObj 𝕏`, the Cayley digraph `cayleyDigraph F : Digraph 𝕏`, automatic symmetry `isSymmetric_cayleyDigraph`, orbit equivalence `OrbitRel F` and orbits `orbitSet F x₀`, restriction to an orbit `SymmGroupoidAction.restrictOrbit`, and transitivity `IsTransitiveAction F`.
3. **Equivariant bijections and Cayley digraph isomorphisms**: induced symmetric-groupoid transport `symmGroupoidMap ω`, `IsEquivariantBijection F B ω` (commutativity up to transport by `ω : 𝕏 ≃ 𝕐`), `Digraph.Iso` transport `IsEquivariantBijection.toDigraphIso`, orbit/transitivity invariance, and a nontrivial transitive witness on `Bool`.

**Main definitions**

- `CategoryTheory.SymmGroupoidObj`, `CategoryTheory.SymmGroupoidHom`, `CategoryTheory.instGroupoidSymmGroupoidObj`, `CategoryTheory.symmHomApply`: the symmetric groupoid $\mathcal{S}(\mathbb{X})$ of subsets and bijections on `𝕏`.
- `CategoryTheory.SymmGroupoidAction`, `CategoryTheory.cayleyDigraph`, `CategoryTheory.OrbitRel`, `CategoryTheory.orbitSet`, `CategoryTheory.IsTransitiveAction`, `CategoryTheory.SymmGroupoidAction.restrictOrbit`: groupoid actions, Cayley digraphs, orbits, transitivity, and orbit restrictions.
- `CategoryTheory.subtypeImageEquiv`, `CategoryTheory.symmGroupoidMap`, `CategoryTheory.IsEquivariantBijection`, `CategoryTheory.IsEquivariantBijection.toDigraphIso`: transport functors, equivariant bijections, and induced Cayley digraph isomorphisms.
- `CategoryTheory.boolSwapAction`: transitive action of the cyclic group of order two on `Bool`.

**Main results**

- `CategoryTheory.symmGroupoidAction_map_inv`, `CategoryTheory.isSymmetric_cayleyDigraph`, `CategoryTheory.orbitRel_symm`, `CategoryTheory.orbitSet_eq_of_mem`, `CategoryTheory.isTransitiveAction_restrictOrbit`: functorial inversion, symmetry of Cayley digraphs, orbit equivalence, and transitivity of orbit restrictions.
- `CategoryTheory.IsEquivariantBijection.symm`, `CategoryTheory.IsEquivariantBijection.trans`, `CategoryTheory.IsEquivariantBijection.orbitRel_iff`, `CategoryTheory.IsEquivariantBijection.orbitSet_image`, `CategoryTheory.IsEquivariantBijection.isTransitiveAction_iff`: closure of equivariant bijections under inversion and composition, and invariance of orbits and transitivity.
- `CategoryTheory.isTransitiveAction_boolSwapAction`: transitivity of `boolSwapAction`.

**Sources**: [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*; [Higgins 1971](https://openalex.org/W1481441183), *Notes on Categories and Groupoids*; [Brown 1987](https://doi.org/10.1112/blms/19.2.113), *From Groups to Groupoids: a Brief Survey*


