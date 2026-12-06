# Bornology

Area `PaperLib.Topology.Bornology` of DeepMind's PaperLib: 8 modules, 646 public theorems, 94 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Base` | 59 | Bornology Bases, Countable Generation, and Closure-Stable Bornologies |
| `Category` | 109 | The Category of Bornological Spaces |
| `Compact` | 51 | Compact and Relatively Compact Topological Bornologies |
| `Equibounded` | 126 | Equibounded Families and Exponential Function Spaces |
| `Equiv` | 76 | Bornological Equivalences |
| `Maps` | 85 | Cobounded Maps, Inducing--Proper Factorization, and Bornological Quotients |
| `Order` | 92 | Lattice of Bornologies, Discrete Bornologies, and Initial and Final Structures |
| `Shield` | 48 | Metric Shields from Closed Sets and Shielded Bornologies |

### Bornology Bases, Countable Generation, and Closure-Stable Bornologies

`PaperLib.Topology.Bornology.Base` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Bornology/Base.lean) · 59 public theorems · 5 definitions · 699 lines

This module develops bornology bases (`Bornology.IsBase`), the countable-set bornology (`Bornology.countable`), countably generated ($\sigma$-bounded) bornologies (`(cobounded α).IsCountablyGenerated`) together with their canonical monotone bounded exhaustions (`Bornology.exhaustionSeq`) and Cantor diagonalization obstructions, and closure-stable topological bornologies (`Bornology.IsClosedBornology`).

**Main declarations**

- `Bornology.IsBase`: predicate asserting that a family `B : Set (Set α)` consists of bounded sets and cofinally dominates all bounded subsets of `α`.
- `Bornology.isBase_iff_hasBasis_cobounded`: equivalence between `Bornology.IsBase B` and `(cobounded α).HasBasis (· ∈ B) compl`.
- `Bornology.IsBase.comap_cobounded_le_iff`, `LocallyBoundedMap.ofIsBase`: base criterion and bundled constructor for locally bounded maps.
- `Bornology.IsBase.prod`, `Bornology.IsBase.induced`, `Bornology.IsBase.subtype`: permanence of bornology bases under binary products, induced bornologies, and subtypes.
- `Bornology.countable`: the bornology on `α` whose bounded sets are the countable subsets of `α`.
- `Bornology.isCountablyGenerated_cobounded_iff_exists_countable_isBase`, `Bornology.isCountablyGenerated_cobounded_iff_exists_monotone_seq`, `Bornology.isCountablyGenerated_cobounded_tfae`: characterizations of `(cobounded α).IsCountablyGenerated` via countable bornology bases and monotone bounded exhaustions.
- `Bornology.exhaustionSeq`: canonical monotone sequence of bounded sets exhausting a bornology with countably generated cobounded filter.
- `Bornology.isCountablyGenerated_cofinite_iff_countable`, `Bornology.isCountablyGenerated_countable_iff_countable`, `Bornology.not_isCountablyGenerated_pi_of_infinite`, `Bornology.isCountablyGenerated_pi_const_iff`, `Bornology.not_isCountablyGenerated_pi_nat_real`: sharp countability classifications and Cantor diagonalization obstructions.
- `Bornology.IsClosedBornology`: typeclass on a topological space with bornology asserting that the topological closure of every bounded set is bounded, characterized by `Bornology.isClosedBornology_iff_isBase_closed`.
- `Bornology.instIsClosedBornologyRelativelyCompact`, `Bornology.instIsClosedBornologyInCompact`, `Bornology.instIsClosedBornologyVonNBornology`, `Bornology.instIsClosedBornologyCofinite`, `Bornology.not_isClosedBornology_countable_real`: canonical instances on metric, compact, relativized, and von Neumann bornologies together with the Euclidean `ℝ` separation witness for `Bornology.countable ℝ`.

**Sources**: [Hogbe-Nlend 1977](https://doi.org/10.1016/s0304-0208(08)x7105-1), *Bornologies and Functional Analysis: Introductory Course on the Theory of Duality Topology-Bornology and its Use in Functional Analysis*; [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; Engelking 1989, *General Topology*


### The Category of Bornological Spaces

`PaperLib.Topology.Bornology.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Bornology/Category.lean) · 109 public theorems · 25 definitions · 1,220 lines

This module develops the categorical theory of bornological spaces unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), reusing Mathlib's bundled category `_root_.Born` (`Mathlib.Topology.Category.Born`) and forgetful functor `forget _root_.Born`:

1. **Exponential bornological equivalences (`PaperLib.LocallyBoundedMap`)**: currying, evaluation at a unique point (`Unique`, `PUnit`, `ULift PUnit`), and binary product codomain splitting as canonical `BornologyEquiv`s on `LocallyBoundedMap`.
2. **Symmetric cartesian closedness and well-pointedness (`PaperLib.Born`)**: binary products `Born.of (X × Y)`, terminal unit `Born.of (ULift.{u} PUnit)`, internal hom functor `PaperLib.Born.ihomFunctor` with equibounded function-space bornology, tensor-hom adjunction `PaperLib.Born.tensorProductAdjunction`, `MonoidalClosed _root_.Born.{u}`, and the global-elements natural isomorphism `coyoneda.obj (op (𝟙_ _root_.Born.{u})) ≅ forget _root_.Born.{u}`.
3. **Topological concrete structure, completeness, and finite well-completeness**: every fiber of `forget _root_.Born.{u}` is `u`-small (`PaperLib.Born.fiberToSet_injective`), every structured source admits an initial lift `⨅ i, Bornology.induced (f i)` (`PaperLib.Born.isInitialLift_iInf_induced`, `TopologicalOver (forget _root_.Born.{u})`), every structured sink admits a final lift `⨆ i, Bornology.coinduced (g i)` (`PaperLib.Born.isFinalSinkLift_iSup_coinduced`), `_root_.Born.{u}` is small-complete, small-cocomplete, and finitely well-complete, and `forget _root_.Born.{u}` preserves all small limits and colimits.
4. **Morphism classes and strong subobjects**: characterizations of monomorphisms (injective), epimorphisms (surjective), initial morphisms (`Bornology.IsInducing`), strong monomorphisms (bornological embeddings, equivalently injective cobounded maps), isomorphisms (`BornologyEquiv`, equivalently bijective cobounded maps), and the order isomorphism `StrongSubobject X ≃o Set X` (`PaperLib.Born.strongSubobjectOrderIso`).
5. **Compact-bornology functors from `TopCat` and non-balancedness**: concrete functors `PaperLib.Born.fromTopCatInCompact` and `PaperLib.Born.fromTopCatR1RelativelyCompact` (with natural isomorphism on `PaperLib.TopCat.r1ObjProp.FullSubcategory`), together with the discrete-to-Euclidean bimorphism `PaperLib.Born.botToEuclideanRealHom` proving `¬ Balanced _root_.Born.{u}` (`PaperLib.Born.not_balanced`).

**Main definitions**

- `PaperLib.LocallyBoundedMap.curryEquiv`, `PaperLib.LocallyBoundedMap.uniqueDomEquiv`, `PaperLib.LocallyBoundedMap.punitDomEquiv`, `PaperLib.LocallyBoundedMap.uliftPUnitDomEquiv`, `PaperLib.LocallyBoundedMap.prodCodEquiv`: exponential `BornologyEquiv`s on `LocallyBoundedMap`.
- `PaperLib.Born.instMonoidalCategory`, `PaperLib.Born.tensorObj_carrier`, `PaperLib.Born.tensorUnit_carrier`, `PaperLib.Born.tensorHom_apply`, `PaperLib.Born.whiskerLeft_apply`, `PaperLib.Born.whiskerRight_apply`, `PaperLib.Born.instCartesianMonoidalCategory`, `PaperLib.Born.fst_apply`, `PaperLib.Born.snd_apply`, `PaperLib.Born.lift_apply`, `PaperLib.Born.instBraidedCategory`, `PaperLib.Born.instSymmetricCategory`, `PaperLib.Born.ihomFunctor`, `PaperLib.Born.ihomUnit`, `PaperLib.Born.ihomCounit`, `PaperLib.Born.tensorProductAdjunction`, `PaperLib.Born.instMonoidalClosed`: symmetric cartesian closed structure on `_root_.Born.{u}` with scoped `simp` unfolding API.
- `PaperLib.Born.globalElementEquiv`, `PaperLib.Born.coyonedaTensorUnitIsoForget`: global-elements bijection and natural isomorphism representing `forget _root_.Born.{u}`.
- `PaperLib.Born.fiberToSet`, `PaperLib.Born.instTopologicalOverForget`, `PaperLib.Born.instFinitelyWellComplete`: fiber embedding, topological concrete structure, and finite well-completeness.
- `PaperLib.Born.isoOfBornologyEquiv`, `PaperLib.Born.strongSubobjectOrderIso`: identification of categorical isomorphisms with `≃ᵇ` and strong subobjects with subsets.
- `PaperLib.TopCat.r1ObjProp`, `PaperLib.Born.fromTopCatInCompact`, `PaperLib.Born.relativelyCompactToInCompactHom`, `PaperLib.Born.fromTopCatR1RelativelyCompact`, `PaperLib.Born.fromTopCatR1RelativelyCompactIsoInCompact`: compact and relatively compact bornology functors from `TopCat` and its $R_1$ full subcategory.
- `PaperLib.Born.botToEuclideanRealHom`: discrete-to-Euclidean identity bimorphism on `ℝ`.

**Main results**

- `PaperLib.Born.instFaithfulCoyonedaTensorUnit`: well-pointedness of `_root_.Born.{u}`.
- `PaperLib.Born.isInitialLift_iInf_induced`, `PaperLib.Born.isFinalSinkLift_iSup_coinduced`, `PaperLib.Born.instHasLimitsOfSizeUniv`, `PaperLib.Born.instHasColimits`: initial/final lifts, completeness, cocompleteness, and limit/colimit preservation by `forget _root_.Born.{u}`.
- `PaperLib.Born.mono_iff_injective`, `PaperLib.Born.epi_iff_surjective`, `PaperLib.Born.isInitialMorphism_forget_iff_isInducing`, `PaperLib.Born.isInitialInjection_forget_iff_isEmbedding`, `PaperLib.Born.strongMono_iff_isEmbedding`, `PaperLib.Born.strongMono_iff_injective_and_isCoboundedMap`, `PaperLib.Born.isIso_iff_exists_bornologyEquiv`, `PaperLib.Born.isIso_iff_bijective_and_isCoboundedMap`: morphism-class characterizations.
- `PaperLib.Born.mono_botToEuclideanRealHom`, `PaperLib.Born.epi_botToEuclideanRealHom`, `PaperLib.Born.not_strongMono_botToEuclideanRealHom`, `PaperLib.Born.not_isIso_botToEuclideanRealHom`, `PaperLib.Born.not_balanced`: separation of bimorphisms from strong monomorphisms/isomorphisms and failure of balancedness in every universe.

**Sources**: [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; [Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category Theory in Context*; Engelking 1989, *General Topology*


### Compact and Relatively Compact Topological Bornologies

`PaperLib.Topology.Bornology.Compact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Bornology/Compact.lean) · 51 public theorems · 10 definitions · 573 lines

This module develops the unbundled functoriality, base characterization, bounded-space criteria, refinement order, and separation sharpness theory of `Bornology.inCompact` (subsets contained in a compact set) and `Bornology.relativelyCompact` (subsets with compact closure on an `R0Space`):

1. **Compact and relatively compact bornology functoriality and refinement**:
- Compact subsets form a bornology base for `Bornology.inCompact X` (`Bornology.isBase_isCompact_inCompact`), and `BoundedSpace` for `Bornology.inCompact` (or `Bornology.relativelyCompact` on an `R0Space`) is equivalent to `CompactSpace X`.
- Continuous maps pull back `Bornology.inCompact` cobounded sets and bundle to `LocallyBoundedMap.ofContinuousInCompact` respecting identities and composition.
- On any `R0Space X`, `Bornology.relativelyCompact X ≤ Bornology.inCompact X`. Continuous maps from an `R0Space X` into an `R1Space Y` preserve relative compactness and bundle to `LocallyBoundedMap.ofContinuousRelativelyCompact`.
- On any `R1Space X`, `BornologyEquiv.relativelyCompactInCompact X` packages the identity as a natural bornological equivalence between `relativelyCompact X` and `inCompact X`.
2. **Sharpness of the $R_0$ and $R_1$ separation hypotheses**:
- `Bornology.ParticularPointNat` equips `ℕ` with the particular-point topology at `⟨0⟩`: a nontrivial `T0Space` failing `R0Space` in which `closure {⟨0⟩} = Set.univ` is noncompact.
- `Bornology.MultiInfinityNat` equips `ℕ ⊕ ℕ` with isolated points `inl n` and countably many points at infinity `inr k` with cofinite neighborhoods in `Set.range inl`: a nontrivial `T1Space` failing `R1Space`. The continuous map `Bornology.multiInfinityInclusion` from `OnePoint ℕ` maps `Set.univ` to a dense compact subset with noncompact closure `Set.univ`, witnessing failure of `relativelyCompact` local boundedness between $T_1$ spaces and strict refinement `relativelyCompact < inCompact`.

**Main declarations**

- `Bornology.isBase_isCompact_inCompact`, `Bornology.boundedSpace_inCompact_iff_compactSpace`, `Bornology.boundedSpace_relativelyCompact_iff_compactSpace`, `Bornology.relativelyCompact_le_inCompact`.
- `Continuous.comap_cobounded_inCompact_le`, `LocallyBoundedMap.ofContinuousInCompact`, `Continuous.comap_cobounded_relativelyCompact_le`, `LocallyBoundedMap.ofContinuousRelativelyCompact`, `BornologyEquiv.relativelyCompactInCompact`.
- `Bornology.ParticularPointNat`, `Bornology.not_r0Space_particularPointNat`, `Bornology.not_isCompact_closure_singleton_zero_particularPointNat`.
- `Bornology.MultiInfinityNat`, `Bornology.multiInfinityInclusion`, `Bornology.not_isBounded_relativelyCompact_image_multiInfinityInclusion`, `Bornology.relativelyCompact_lt_inCompact_multiInfinityNat`.

**Sources**: [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; [Hogbe-Nlend 1977](https://doi.org/10.1016/s0304-0208(08)x7105-1), *Bornologies and Functional Analysis: Introductory Course on the Theory of Duality Topology-Bornology and its Use in Functional Analysis*; Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Equibounded Families and Exponential Function Spaces

`PaperLib.Topology.Bornology.Equibounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Bornology/Equibounded.lean) · 126 public theorems · 21 definitions · 948 lines

This module develops equibounded indexed families (`Bornology.IsEquibounded`) and equibounded sets of functions (`Bornology.IsEquiboundedSet`) between bornological spaces, equips the bundled hom-type `LocallyBoundedMap α β` with its canonical equibounded function-space bornology, establishes the closure properties and bornology-base characterizations of equiboundedness, constructs all exponential combinators on `LocallyBoundedMap` (constants, product projections/pairing/splitting, joint and point evaluation, post- and pre-composition, and mutually inverse currying and uncurrying), and exhibits concrete bounded and unbounded families on `ℝ`.

**Main declarations**

- `Bornology.IsEquibounded`, `Bornology.IsEquiboundedSet`: equiboundedness predicates for indexed families `F : ι → α → β` and function sets `H : Set (α → β)`.
- `LocallyBoundedMap.instBornology`, `LocallyBoundedMap.isBounded_iff`: canonical function-space bornology on `LocallyBoundedMap α β` whose bounded sets are the equibounded families.
- `Bornology.IsBase.isEquiboundedSet_iff`, `Bornology.IsBase.isBounded_locallyBoundedMap_iff`, `Bornology.IsBase.generateFrom_eq`: bornology-base criteria for equiboundedness and recovery of a bornology from any of its bases via `Bornology.generateFrom`.
- `LocallyBoundedMap.instBoundedSpace`, `LocallyBoundedMap.instBoundedSpaceOfIsEmpty`, `LocallyBoundedMap.boundedSpace_iff`, `LocallyBoundedMap.boundedSpace_iff_isEmpty_or`: characterizations of `BoundedSpace (LocallyBoundedMap α β)`.
- `LocallyBoundedMap.const`, `LocallyBoundedMap.constMap`, `LocallyBoundedMap.fst`, `LocallyBoundedMap.snd`, `LocallyBoundedMap.prodMk`, `LocallyBoundedMap.prodMap`, `LocallyBoundedMap.prodSplit`, `LocallyBoundedMap.prodUnsplit`: constant and cartesian product combinators for locally bounded maps.
- `LocallyBoundedMap.evalMap`, `LocallyBoundedMap.evalAt`, `LocallyBoundedMap.postcomp`, `LocallyBoundedMap.precomp`, `LocallyBoundedMap.curryFun`, `LocallyBoundedMap.curryObj`, `LocallyBoundedMap.curry`, `LocallyBoundedMap.uncurryObj`, `LocallyBoundedMap.uncurry`: exponential evaluation, functoriality, and currying/uncurrying combinators.
- `LocallyBoundedMap.sublinearFamilyReal`, `LocallyBoundedMap.isBounded_sublinearFamilyReal`, `LocallyBoundedMap.natMulReal`, `LocallyBoundedMap.not_isBounded_range_natMulReal`: nontrivial positive and negative equiboundedness witnesses on Euclidean `ℝ`.

**Sources**: [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; [Hogbe-Nlend 1977](https://doi.org/10.1016/s0304-0208(08)x7105-1), *Bornologies and Functional Analysis: Introductory Course on the Theory of Duality Topology-Bornology and its Use in Functional Analysis*; Riehl 2017, *Category Theory in Context*


### Bornological Equivalences

`PaperLib.Topology.Bornology.Equiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Bornology/Equiv.lean) · 76 public theorems · 14 definitions · 648 lines

This module develops bundled bornological equivalences (`BornologyEquiv`, `α ≃ᵇ β`): bijections between bornological spaces that are locally bounded in both directions, dualizing topological homeomorphisms (`Homeomorph`):

- **`EquivLike` and `LocallyBoundedMapClass` instances**: automatic coercion to functions, pointwise extensionality, bounded-image preservation, and coercion to `LocallyBoundedMap`.
- **Groupoid structure**: `BornologyEquiv.refl`, `BornologyEquiv.symm`, `BornologyEquiv.trans`, groupoid identities, and bounded-image constructor `BornologyEquiv.ofMapBounded`.
- **Invariance and cobounded-bijection characterization**: preservation and reflection of bounded and cobounded sets, automatic `IsCoboundedMap`/`IsInducing`/`IsEmbedding`/`IsQuotientMap` properties, invariance of `BoundedSpace`, `DiscreteBornology`, and `(cobounded α).IsCountablyGenerated`, and characterization of bornological equivalences as bijective cobounded locally bounded maps (`LocallyBoundedMap.exists_bornologyEquiv_iff_bijective_and_isCoboundedMap`).
- **Canonical structural equivalences**: binary product commutativity, associativity, and congruence, `PUnit` unitors, and universe-lift equivalences (`ULift.instBornology`, `BornologyEquiv.ulift`).
- **Witnesses on `ℝ`**: non-identity reflection `BornologyEquiv.negReal` (`x ↦ -x`) on Euclidean `ℝ` versus obstruction between discrete `(ℝ, ⊥)` and Euclidean `ℝ`.

**Main declarations**

- `ULift.instBornology`, `ULift.instBoundedSpace`: induced bornology on `ULift.{v} α`.
- `BornologyEquiv` (`≃ᵇ`), `BornologyEquiv.refl`, `BornologyEquiv.symm`, `BornologyEquiv.trans`, `BornologyEquiv.ofMapBounded`: bundled bornological equivalences and their groupoid structure.
- `BornologyEquiv.isBounded_image`, `BornologyEquiv.isBounded_preimage`, `BornologyEquiv.boundedSpace_iff`, `BornologyEquiv.discreteBornology_iff`, `BornologyEquiv.isCountablyGenerated_cobounded_iff`: invariance of bornological predicates and classes.
- `BornologyEquiv.ofBijectiveOfIsCoboundedMap`, `LocallyBoundedMap.exists_bornologyEquiv_iff_bijective_and_isCoboundedMap`: promotion of bijective cobounded `LocallyBoundedMap`s to `BornologyEquiv`.
- `BornologyEquiv.prodComm`, `BornologyEquiv.prodAssoc`, `BornologyEquiv.prodCongr`, `BornologyEquiv.punitProd`, `BornologyEquiv.prodPUnit`, `BornologyEquiv.ulift`: canonical structural bornological equivalences.
- `BornologyEquiv.negReal`, `Bornology.exists_ne_refl_bornologyEquiv_real`, `Bornology.not_exists_bornologyEquiv_id_bot_real`, `Bornology.isEmpty_bornologyEquiv_bot_real`: positive and negative `[Nontrivial]` separation witnesses on `ℝ`.

**Sources**: [Hogbe-Nlend 1977](https://doi.org/10.1016/s0304-0208(08)x7105-1), *Bornologies and Functional Analysis: Introductory Course on the Theory of Duality Topology-Bornology and its Use in Functional Analysis*; [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; Riehl 2017, *Category Theory in Context*


### Cobounded Maps, Inducing--Proper Factorization, and Bornological Quotients

`PaperLib.Topology.Bornology.Maps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Bornology/Maps.lean) · 85 public theorems · 8 definitions · 681 lines

This module develops the morphism theory of bornological spaces:

- **Cobounded maps** (`Bornology.IsCoboundedMap`): maps pulling bounded sets back to bounded sets, with base criteria, fiber bounds, left-cancellation, and antilipschitz/proper bridges.
- **Inducing--proper factorization and embeddings** (`Bornology.IsInducing`, `Bornology.IsEmbedding`): inducing maps coincide with locally bounded cobounded maps.
- **Bornological quotient maps** (`Bornology.IsQuotientMap`): surjective maps coinducing the codomain bornology, characterized by bounded-image lifting and universal descent.
- **Witnesses on `ℝ`**: `x ↦ x ^ 2`, `x ↦ x / (1 + |x|)`, `x ↦ (x, 0)`, `Prod.fst`, and `id : (ℝ, ⊥) → ℝ`.

**Main declarations**

- `Bornology.IsCoboundedMap`, `Bornology.isCoboundedMap_iff_isBounded_preimage`, `Bornology.isCoboundedMap_iff_induced_le`, `Bornology.IsCoboundedMap.of_comp`: cobounded maps, preimage/order characterizations, and left-cancellation.
- `Bornology.IsInducing`, `Bornology.IsEmbedding`, `Bornology.isInducing_iff_comap_le_and_isCoboundedMap`, `LocallyBoundedMap.isInducing_iff_isCoboundedMap`: bornologically inducing maps, embeddings, and inducing--proper factorization.
- `Bornology.IsQuotientMap`, `Bornology.IsQuotientMap.isBounded_iff`, `Bornology.IsQuotientMap.comap_cobounded_le_iff`, `Bornology.isQuotientMap_of_surjective_forall_comap_le`: bornological quotient maps and descent.
- `Bornology.isInducing_sq_real`, `Bornology.not_isEmbedding_sq_real`, `Bornology.not_isCoboundedMap_div_one_add_abs_real`, `Bornology.isEmbedding_prodMk_zero_real`, `Bornology.isQuotientMap_fst_real`, `Bornology.not_isCoboundedMap_id_bot_real`, `Bornology.not_isQuotientMap_id_bot_real`: separation witnesses on Euclidean and discrete `ℝ`.

**Sources**: [Hogbe-Nlend 1977](https://doi.org/10.1016/s0304-0208(08)x7105-1), *Bornologies and Functional Analysis: Introductory Course on the Theory of Duality Topology-Bornology and its Use in Functional Analysis*; [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Lattice of Bornologies, Discrete Bornologies, and Initial and Final Structures

`PaperLib.Topology.Bornology.Order` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Bornology/Order.lean) · 92 public theorems · 8 definitions · 831 lines

This module equips `Bornology α` with its canonical refinement partial order and complete lattice structure, introduces the `DiscreteBornology` typeclass characterizing the finest bornology `⊥`, constructs generated bornologies `Bornology.generateFrom` together with their Galois insertion, develops final (`Bornology.coinduced`) and initial (`Bornology.induced`) bornologies with their Galois connection, and establishes the strict three-element chain `⊥ < inferInstance < ⊤` on `ℝ`.

**Main declarations**

- `Bornology.instCompleteLattice`, `Bornology.le_def`, `Bornology.le_iff_isBounded`: refinement partial order and complete lattice on `Bornology α`.
- `DiscreteBornology`, `Bornology.discreteBornology_iff_eq_bot`, `DiscreteBornology.of_finite`, `LocallyBoundedMap.ofDiscreteBornology`, `LocallyBoundedMap.toBoundedSpace`: discrete bornologies (`‹Bornology α› = ⊥`) and universal locally bounded maps out of discrete bornologies and into bounded spaces.
- `Bornology.generateFrom`, `Bornology.giGenerateFrom`, `Bornology.generateFrom_le_iff`: bornology generated by a family of subsets and its Galois insertion into `Set (Set α)`.
- `Bornology.coinduced`, `Bornology.gc_coinduced_induced`, `Bornology.coinduced_le_iff`, `LocallyBoundedMap.inducedDom`, `LocallyBoundedMap.coinducedCod`: final and initial bornologies, surjective image characterizations, functoriality, and universal locally bounded maps.
- `Bornology.bot_lt_instBornology_real`, `Bornology.instBornology_real_lt_top`, `Bornology.not_discreteBornology_real`, `Bornology.not_boundedSpace_real`: strict separation of `⊥`, the standard metric/order bornology, and `⊤` on `ℝ`.

**Sources**: [Hogbe-Nlend 1977](https://doi.org/10.1016/s0304-0208(08)x7105-1), *Bornologies and Functional Analysis: Introductory Course on the Theory of Duality Topology-Bornology and its Use in Functional Analysis*; [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Metric Shields from Closed Sets and Shielded Bornologies

`PaperLib.Topology.Bornology.Shield` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Bornology/Shield.lean) · 48 public theorems · 3 definitions · 616 lines

This module develops *shields* (`Bornology.IsShield`) and *shielded-from-closed bornologies* (`Bornology.IsShieldedFromClosed`) on pseudo-emetric and pseudometric spaces. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Bornology.IsShield`: metric shield relation `A ⊆ S` on a `PseudoEMetricSpace` where every closed set disjoint from `S` avoids some positive-radius open thickening of `A`.
- `Bornology.IsShieldedFromClosed`: predicate on a bornology `b` requiring every `b`-bounded set to admit a `b`-bounded shield.
- `Bornology.unboundedDiscretePlusCompactBornology`: separation-witness bornology on `ℝ` generated by bounded intervals together with `ℕ`.

**Main results**

- `Bornology.isShield_iff_forall_isOpen`, `Bornology.IsShield.mono_left`, `Bornology.IsShield.mono_right`, `Bornology.IsShield.union`, `Bornology.isShield_thickening`, `Bornology.IsShield.closure_subset`, `Bornology.isShield_closure_left_iff`, `Bornology.IsShield.self_of_isCompact`: calculus, closure invariance, and compact self-shielding.
- `Bornology.isShieldedFromClosed_iff_isBase`, `Bornology.isShieldedFromClosed_iff_isBase_mem`, `Bornology.IsShieldedFromClosed.isClosedBornology`, `Bornology.isShieldedFromClosed_of_isBase_isCompact`, `Bornology.isShieldedFromClosed_inCompact`, `Bornology.isShieldedFromClosed_relativelyCompact`, `Bornology.isShieldedFromClosed_cofinite`, `Bornology.isShieldedFromClosed_top`, `Bornology.isShieldedFromClosed_of_boundedSpace`, `Bornology.IsEnlargementStable.isShieldedFromClosed`, `Bornology.isShieldedFromClosed_metric`: base reductions, closure-stability implication on `T1Space`s, and classical shielded bornologies.
- `Bornology.isShieldedFromClosed_cofinite_real`, `Bornology.unboundedDiscretePlusCompactBornology_eq_sup`, `Bornology.isClosedBornology_unboundedDiscretePlusCompactBornology`, `Bornology.not_isShieldedFromClosed_unboundedDiscretePlusCompactBornology`, `Bornology.not_isEnlargementStable_unboundedDiscretePlusCompactBornology`, `Bornology.isClosedBornology_vanishingPairsBornology`, `Bornology.not_isShieldedFromClosed_vanishingPairsBornology`: strict separations between enlargement stability, shieldedness from closed sets, and closed bornologies.

**Sources**: [Hogbe-Nlend 1977](https://doi.org/10.1016/s0304-0208(08)x7105-1), *Bornologies and Functional Analysis: Introductory Course on the Theory of Duality Topology-Bornology and its Use in Functional Analysis*; Engelking 1989, *General Topology*; [Beer & Levi 2009](https://doi.org/10.1016/j.jmaa.2008.03.058), *Strong uniform continuity*; [Beer, Costantini & Levi 2011](https://doi.org/10.1007/s00009-011-0162-4), *Bornological Convergence and Shields*


