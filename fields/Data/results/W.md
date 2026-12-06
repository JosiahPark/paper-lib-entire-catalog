# W

Area `PaperLib.Data.W` of DeepMind's PaperLib: 7 modules, 469 public theorems, 238 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 32 | Root Projections, Direct Subtrees, Signature Morphisms, and Pre-Set Equivalence for `WType` |
| `Bisim` | 18 | Relational Bisimulation, Extensional Collapse to Isomorphism, and ZFC Quotients for `WType` |
| `CyclicTreeMetric` | 85 | Discounted Cyclic-Lee Tree Metrics and `ℝ≥0` Ultrafilter Limits on `WType` |
| `IndexedContainerInitialAlg/ContainerInitialAlgebra` | 140 | Polynomial Endofunctors, W-Type Initial Algebras, Lambek's Lemma, and Indexed Containers |
| `Iso` | 66 | Tree Isomorphism Groupoids, Child Occurrences, Groupoid Yoneda, and Extensional `W`-Trees |
| `PlumpOrder` | 24 | The Plump Ordering on Well-Founded Trees (`WType`) |
| `PolynomialFunctorInitialAlg/ContainerInitialAlgebra` | 104 | Polynomial Containers, Initial `W`-Type Algebras, Lambek's Lemma, and Subterm Well-Foundedness |

### Root Projections, Direct Subtrees, Signature Morphisms, and Pre-Set Equivalence for `WType`

`PaperLib.Data.W.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/W/Basic.lean) · 32 public theorems · 8 definitions · 318 lines

This module develops foundational structural operations on Martin-Löf well-founded trees `WType β` at full universe generality `{α : Type u} {β : α → Type v}`:

- root-label and child-family projections `WType.head` and `WType.child` with constructor-eta expansion `WType.mk_head_child`;
- the direct subtree relation `WType.IsChild`, unconditional well-foundedness `WType.wellFounded_isChild` (without finiteness hypotheses on the branching family `β`), `WellFoundedRelation (WType β)`, irreflexivity, asymmetry, and well-foundedness of the transitive proper-subtree closure `Relation.TransGen WType.IsChild`;
- contravariant-arity polynomial signature morphisms `WType.map`, functoriality under identity and composition, and signature equivalences `WType.mapEquiv`;
- the canonical equivalence `WType.equivPSet : WType (id : Type u → Type u) ≃ PSet.{u}` identifying type-indexed trees with ZFC pre-sets.

**Main declarations**

- `WType.head`, `WType.child`, `WType.mk_head_child`: root-label and immediate-subtree projections and eta identity.
- `WType.IsChild`, `WType.wellFounded_isChild`, `WType.instWellFoundedIsChild`, `WType.instWellFoundedRelation`, `WType.isChild_irrefl`, `WType.isChild_asymm`, `WType.wellFounded_transGen_isChild`: direct child relation and unconditional well-foundedness.
- `WType.map`, `WType.map_id`, `WType.map_comp`, `WType.mapEquiv`: polynomial functor change of signature and induced tree equivalences.
- `WType.equivPSet`: canonical equivalence `WType (id : Type u → Type u) ≃ PSet.{u}`.

**Sources**: [Aczel 1978](https://doi.org/10.1016/s0049-237x(08)71989-x), *The Type Theoretic Interpretation of Constructive Set Theory*; [Moerdijk & Palmgren 2000](https://doi.org/10.1016/s0168-0072(00)00012-9), *Wellfounded trees in categories*; [Abbott, Altenkirch & Ghani 2005](https://doi.org/10.1016/j.tcs.2005.06.002), *Containers: Constructing strictly positive types*; [Avigad, Carneiro & Hudon 2019](https://doi.org/10.4230/lipics.itp.2019.6), *Data Types as Quotients of Polynomial Functors*


### Relational Bisimulation, Extensional Collapse to Isomorphism, and ZFC Quotients for `WType`

`PaperLib.Data.W.Bisim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/W/Bisim.lean) · 18 public theorems · 6 definitions · 272 lines

This module develops relational bisimulation `WType.Bisim` on well-founded trees `WType β` at full universe generality `{α : Type u} {β : α → Type v}`, establishes its collapse to unique tree isomorphism `WType.Iso` on hereditarily extensional trees, and identifies the bisimulation quotient of `WType (id : Type u → Type u)` with the cumulative ZFC universe `ZFSet.{u}`:

- `WType.Bisim` and `WType.bisimSetoid`: back-and-forth child bisimulation relation, projection and constructor characterizations (`WType.bisim_iff`, `WType.bisim_mk_iff`), and reflexivity, symmetry, and transitivity;
- `WType.Iso.bisim`, `WType.IsExtensional.nonempty_iso_of_bisim`, `WType.IsExtensional.bisim_iff_nonempty_iso`, and `WType.IsExtensional.pliftBisimEquivIso`: tree isomorphisms always induce bisimulations, and for hereditarily extensional trees bisimulation is equivalent to nonemptiness (and `PLift`-equivalent to the subsingleton type) of `WType.Iso`;
- `WType.finStar1`, `WType.finStar2`, `WType.bisim_finStar1_finStar2`, and `WType.not_nonempty_iso_finStar1_finStar2`: concrete sharpness witness (`{∅}` vs `{∅, ∅}`) showing that bisimulation strictly coarsens `WType.Iso` in the absence of extensionality;
- `WType.bisim_iff_psetEquiv` and `WType.quotientBisimEquivZFSet`: exact correspondence between `WType.Bisim` and `PSet.Equiv` under `WType.equivPSet`, inducing the canonical equivalence `Quotient (bisimSetoid (id : Type u → Type u)) ≃ ZFSet.{u}`.

**Main declarations**

- `WType.Bisim`, `WType.bisim_iff`, `WType.bisim_mk_iff`, `WType.Bisim.refl`, `WType.Bisim.symm`, `WType.Bisim.trans`, `WType.bisimSetoid`: relational bisimulation equivalence relation on `WType β`.
- `WType.Iso.bisim`, `WType.IsExtensional.nonempty_iso_of_bisim`, `WType.IsExtensional.bisim_iff_nonempty_iso`, `WType.IsExtensional.pliftBisimEquivIso`: collapse of bisimulation to unique tree isomorphism on hereditarily extensional trees.
- `WType.finStar1`, `WType.finStar2`, `WType.bisim_finStar1_finStar2`, `WType.not_nonempty_iso_finStar1_finStar2`: multiplicity-collapse sharpness witness.
- `WType.bisim_iff_psetEquiv`, `WType.quotientBisimEquivZFSet`: equivalence with ZFC pre-set extensionality and the cumulative ZFC set hierarchy `ZFSet.{u}`.

**Literature-linked results**

- *theorem, close match* — Collapse of relational bisimulation to unique tree isomorphism on hereditarily extensional (iterative set) W-trees, contrasted with non-extensional multiset trees. (6 declarations; Gylterud 2018)

**Sources**: [Aczel 1978](https://doi.org/10.1016/s0049-237x(08)71989-x), *The Type Theoretic Interpretation of Constructive Set Theory*; [Aczel 1988](https://openalex.org/W1561011284), *Non-well-founded sets*; [Gylterud 2018](https://doi.org/10.1017/jsl.2017.84), *From Multisets to Sets in Homotopy Type Theory*; Enderton 1977, *Elements of Set Theory*


### Discounted Cyclic-Lee Tree Metrics and `ℝ≥0` Ultrafilter Limits on `WType`

`PaperLib.Data.W.CyclicTreeMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/W/CyclicTreeMetric.lean) · 85 public theorems · 21 definitions · 1,148 lines

Flags: 3 formalization caveats

This module constructs discounted extended pseudometrics (`PaperLib.wTreeEDistAt`) and `ℝ≥0` pseudometrics (`PaperLib.wTreeNNDistAt`) on Martin-Löf well-founded trees `WType β` labeled by `ZMod n` via `WType.head`, `WType.child`, and the cyclic Lee distance `ZMod.cyclicDist`, together with depth-truncated approximations and completeness-free `ℝ≥0` ultrafilter limits, strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.wTreeERadiusAt`, `PaperLib.wTreeERadius`: discounted cyclic-Lee subtree extended radius on `WType β`.
- `PaperLib.wTreeEDistAt`, `PaperLib.wTreeEDist`, `PaperLib.wTreeNNDistAt`, `PaperLib.wTreeNNDist`: discounted cyclic-Lee extended and `ℝ≥0`-valued tree distances on `WType β`.
- `PaperLib.wTreePseudoEMetricSpace`, `PaperLib.wTreeEMetricSpace`, `PaperLib.wTreePseudoMetricSpace`, `PaperLib.wTreeMetricSpace`, `PaperLib.wTreePseudoMetricSpaceOfFinite`: explicit metric and pseudometric space constructors on `WType β`.
- `PaperLib.wTreeDepthTruncERadiusAt`, `PaperLib.wTreeDepthTruncEDistAt`, `PaperLib.wTreeDepthTruncNNDistAt`: depth-`k` truncated subtree radii and tree distances.
- `PaperLib.wTreeUltrafilterNNDistAt`, `PaperLib.wTreeUltrafilterPseudoMetricSpace`: ultrafilter-limit `ℝ≥0` tree distance and induced pseudometric on `ι → WType β`.

**Main results**

- `PaperLib.wTreeEDistAt_triangle`, `PaperLib.wTreeEDistAt_eq_zero_iff`, `PaperLib.exists_ne_wTreeEDist_zero_eq_zero`: unconditional triangle inequality, definiteness for `0 < r` and injective coloring `ℓ`, and sharpness of `0 < r` at `r = 0`.
- `PaperLib.wTreeERadiusAt_le_geom`, `PaperLib.wTreeERadiusAt_le_depth_closedForm`, `PaperLib.tendsto_wTreeDepthTruncNNDistAt`: uniform geometric bounds for `r < 1`, finite-depth closed forms, and convergence of depth truncations.
- `PaperLib.tendsto_wTreeUltrafilterNNDistAt`, `PaperLib.wTreeUltrafilterNNDistAt_triangle`, `PaperLib.isFree_limUnder_wTreeDepthTruncNNDistAt`: ultrafilter convergence, triangle inequality, and agreement with depth truncations along free ultrafilters.
- `PaperLib.wTreeNNDistAt_ultrametric_zmodTwo_zero`, `PaperLib.wType_countable_of_countable_finite`: ultrametric inequality at `n = 2, r = 0` and countability of finitely branching `WType β`.

**Literature-linked results**

- *theorem, related* — Discounted tree pseudometrics weighted by the cyclic Lee distance on ℤ/nℤ, inheriting translation and negation isometries. (5 declarations; Lee 1958)

**Sources**: Martin-Löf 1984, *Intuitionistic Type Theory*; [Lee 1958](https://doi.org/10.1109/tit.1958.1057446), *Some properties of nonbinary error-correcting codes*; Bourbaki 1966, *Elements of mathematics. General topology. Part 1*; Bourbaki 1966, *Elements of mathematics. General topology. Part 2*


### Polynomial Endofunctors, W-Type Initial Algebras, Lambek's Lemma, and Indexed Containers

`PaperLib.Data.W.IndexedContainerInitialAlg.ContainerInitialAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/W/IndexedContainerInitialAlg/ContainerInitialAlgebra.lean) · 140 public theorems · 106 definitions · 1,396 lines

Formalization under standard Lean axioms at full universe polymorphism of:

1. Polynomial `P`-algebras (`PFunctorAlgebra`, `Hom`, `Iso`), initiality of `WType P.B` (`= P.W`), catamorphism `cata`, fusion (`cata_fusion`), banana-split (`cata_prod_eq_split`), and initial algebra uniqueness (`polynomialFunctor_wType_initialAlgebra_unique`).
2. Abstract and concrete Lambek's lemma (`lambekIsoOfInitial`, `lambekEquivOfInitial`, `wTypeLambekEquiv`, `lambekLemma_initialWType_structureMap_isEquiv`) and paramorphisms `para` with `para_mk`, `para_unique`, and reduction to `cata` (`para_eq_snd_cata`).
3. Univariate container closure (`idContainer`, `constContainer`, `sumContainer`, `prodContainer`, `compContainer`), indexed containers (`IndexedContainer`, `idIndexedContainer`, `compIndexedContainer`), indexed `DWType` initial algebras (`initialDWAlgebra`, `indexedCata`, `indexedLambekEquiv`), bridge to `WType`, and initial `μ`-fixed point closure (`muContainer`, `MuTree`, `muContainerObjEquiv`).
4. Well-founded subtree induction (`ProperSubtree`, `PlumpLt`), extensional collapse (`TreeIso`, `TreeBisim`, `IsExtensionalTree`), bisim-invariant inductive congruence (`wType_wellFoundedSubtree_extensionalInduction`), and concrete witnesses.

**Main declarations**

- `PaperLib.Data.ThueMorseMannaWType.PFunctorAlgebra`, `initialWAlgebra`, `cata`, `cataHom`, `cata_fusion`, `cata_prod_eq_split`, `polynomialFunctor_wType_initialAlgebra_unique`.
- `PaperLib.Data.ThueMorseMannaWType.lambekIsoOfInitial`, `lambekEquivOfInitial`, `wTypeLambekEquiv`, `lambekLemma_initialWType_structureMap_isEquiv`, `para`, `paraAlg`, `para_eq_snd_cata`, `para_unique`.
- `PaperLib.Data.ThueMorseMannaWType.idContainer`, `constContainer`, `sumContainer`, `prodContainer`, `compContainer`, `IndexedContainer`, `initialDWAlgebra`, `indexedCata`, `indexedLambekEquiv`, `muContainer`, `MuTree`, `muContainerObjEquiv`.
- `PaperLib.Data.ThueMorseMannaWType.ProperSubtree`, `PlumpLt`, `TreeIso`, `TreeBisim`, `IsExtensionalTree`, `wType_wellFoundedSubtree_extensionalInduction`, and concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — Lambek's Lemma: the structure map of any initial algebra of a polynomial or indexed container endofunctor is an isomorphism (proved abstractly and for WType, DWType, and MuTree). (10 declarations; Lambek 1968)
- *theorem, exact match* — Univariate container closure under identity, constant, sum, product, composition, and least fixed points μ, with W-types realizing unique initial container algebras. (19 declarations; Abbott, Altenkirch & Ghani 2005)
- *theorem, close match* — Rigidity of tree isomorphisms on hereditarily extensional W-trees and collapse of bisimulation to isomorphism. (7 declarations; Gylterud 2018)

**Sources**: [Lambek 1968](https://doi.org/10.1007/bf01110627), *A fixpoint theorem for complete categories*; [Abbott, Altenkirch & Ghani 2005](https://doi.org/10.1016/j.tcs.2005.06.002), *Containers: Constructing strictly positive types*; [Gambino & Hyland 2004](https://doi.org/10.1007/b98246), *Wellfounded Trees and Dependent Polynomial Functors*; [Avigad, Carneiro & Hudon 2019](https://doi.org/10.4230/lipics.itp.2019.6), *Data Types as Quotients of Polynomial Functors*; [Taylor 1996](https://doi.org/10.2307/2275781), *Intuitionistic sets and ordinals*; [Gylterud 2018](https://doi.org/10.1017/jsl.2017.84), *From Multisets to Sets in Homotopy Type Theory*; [Gambino & Kock 2013](https://doi.org/10.1017/s0305004112000394), *Polynomial functors and polynomial monads*


### Tree Isomorphism Groupoids, Child Occurrences, Groupoid Yoneda, and Extensional `W`-Trees

`PaperLib.Data.W.Iso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/W/Iso.lean) · 66 public theorems · 32 definitions · 945 lines

This module develops the proof-relevant isomorphism groupoid `WType.Iso`, the child-occurrence probe bifunctor `WType.ChildOcc`, the Groupoid Yoneda (multiset extensionality) equivalence, and the theory of hereditarily extensional (`Set`-like) `W`-trees at full universe generality `{α : Type u} {β : α → Type v}`:

- `WType.Iso`: recursive tree isomorphism type `Iso x y : Type (max u v)` with projections `Iso.indexEquiv` and `Iso.childIso`, constructor `Iso.mkIso`, extensionality `Iso.ext`, sigma-decomposition `WType.isoEquivSigma`, full groupoid structure (`Iso.refl`, `Iso.symm`, `Iso.trans`, `Iso.symmEquiv`), and isomorphism setoid `WType.isoSetoid`;
- `WType.ChildOcc`: immediate-subtree occurrences `ChildOcc z x` of a probe tree `z` inside `x`, right probe transport `ChildOcc.transIso`, probe congruence `ChildOcc.congrLeft`, and left tree-isomorphism pushforward `Iso.childOccEquiv`;
- `WType.IsIsoNatural` and `WType.isoEquivNaturalChildOcc`: the Groupoid Yoneda equivalence identifying tree isomorphisms `Iso x y` with right-equivariant families of equivalences `∀ z, ChildOcc z x ≃ ChildOcc z y`, together with an algebraic finite-cardinality counterexample (`6` vs `720` on `WType.finNestedStar3`) proving sharpness of `WType.IsIsoNatural`;
- `WType.IsChildEmbedding`, `WType.ExtensionalWitness`, and `WType.IsExtensional`: hereditarily extensional `W`-trees, proof-irrelevance of `ExtensionalWitness`, rigidity `IsExtensional.subsingleton_iso`, pairwise child non-isomorphism characterization `WType.isChildEmbedding_iff_forall_iso_imp_eq`, and automatic iso-naturality yielding the unconstrained Yoneda equivalence `IsExtensional.isoEquivForallChildOcc`.

**Main declarations**

- `WType.Iso`, `WType.Iso.indexEquiv`, `WType.Iso.childIso`, `WType.Iso.mkIso`, `WType.Iso.ext`, `WType.isoEquivSigma`, `WType.Iso.refl`, `WType.Iso.symm`, `WType.Iso.trans`, `WType.Iso.symmEquiv`, `WType.isoSetoid`: tree isomorphism groupoid and setoid.
- `WType.ChildOcc`, `WType.ChildOcc.transIso`, `WType.ChildOcc.congrLeft`, `WType.Iso.childOccEquiv`: child-occurrence bifunctoriality.
- `WType.IsIsoNatural`, `WType.Iso.isIsoNatural_childOccEquiv`, `WType.isoEquivNaturalChildOcc`: Groupoid Yoneda / multiset extensionality equivalence.
- `WType.finLeaf`, `WType.finStar3`, `WType.finNestedStar3`, `WType.natCard_iso_finNestedStar3`, `WType.natCard_childOccEquiv_finNestedStar3`, `WType.not_nonempty_iso_equiv_forall_childOccEquiv_finNestedStar3`: sharpness of `WType.IsIsoNatural`.
- `WType.IsChildEmbedding`, `WType.ExtensionalWitness`, `WType.IsExtensional`, `WType.instSubsingletonExtensionalWitness`, `WType.nonempty_extensionalWitness_iff`, `WType.IsExtensional.subsingleton_iso`, `WType.isChildEmbedding_iff_forall_iso_imp_eq`, `WType.IsExtensional.isoEquivForallChildOcc`: hereditarily extensional `W`-trees and collapse of naturality.

**Literature-linked results**

- *theorem, close match* — Hereditarily extensional (embedding-branched) iterative-set W-trees, rigidity (Subsingleton (Iso x y)), and automatic iso-naturality of child-occurrence equivalences. (8 declarations; Gylterud 2018)

**Sources**: [Gylterud 2020](https://doi.org/10.1017/s0305004119000045), *Multisets in type theory*; [Gylterud 2018](https://doi.org/10.1017/jsl.2017.84), *From Multisets to Sets in Homotopy Type Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Aczel 1978](https://doi.org/10.1016/s0049-237x(08)71989-x), *The Type Theoretic Interpretation of Constructive Set Theory*


### The Plump Ordering on Well-Founded Trees (`WType`)

`PaperLib.Data.W.PlumpOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/W/PlumpOrder.lean) · 24 public theorems · 3 definitions · 306 lines

This module defines and develops Taylor and Shulman's *plump ordering* (`WType.PlumpLt` and `WType.PlumpLe`) on arbitrary Martin-Löf well-founded trees `WType β` at full universe generality `{α : Type u} {β : α → Type v}`, proved under standard Lean axioms (with well-foundedness established constructively without excluded middle or choice):

- mutual inductive definitions `WType.PlumpLt` and `WType.PlumpLe` characterized by `t < ⟨a, f⟩ ↔ ∃ x : β a, t ≤ f x` and `⟨a, f⟩ ≤ t ↔ ∀ x : β a, f x < t`;
- reflexivity of `WType.PlumpLe`, triple structural transitivity (`Le/Le`, `Lt/Le`, `Le/Lt`), `WType.PlumpLt x y → WType.PlumpLe x y`, and transitivity of `WType.PlumpLt`;
- constructive well-foundedness `WType.wellFounded_plumpLt`, yielding irreflexivity, asymmetry, and consistency (`WType.plumpLe_not_lt`, `WType.plumpLt_not_le`);
- upper-bound property of every tree over its immediate subtrees (`WType.child_plumpLt`), inclusion of `WType.IsChild` and its transitive closure in `WType.PlumpLt`, invariance under signature equivalences (`WType.mapEquiv`), and concrete non-trivial separation witnesses on binary-and-leaf trees (`WType.plumpExampleLeaf`, `WType.plumpExampleNode`).

**Main definitions**

- `WType.PlumpLt`, `WType.PlumpLe`: mutually inductive strict and weak plump orderings on `WType β`.
- `WType.plumpExampleArity`, `WType.plumpExampleLeaf`, `WType.plumpExampleNode`: nullary-and-binary signature and witness trees for non-degenerate plump-order separation.

**Main results**

- `WType.plumpLt_mk_iff`, `WType.plumpLe_mk_iff`, `WType.plumpLt_iff`, `WType.plumpLe_iff`: constructor and head/child characterizations of `WType.PlumpLt` and `WType.PlumpLe`.
- `WType.plumpLe_refl`, `WType.plumpLe_trans`, `WType.plumpLt_of_lt_of_le`, `WType.plumpLt_of_le_of_lt`, `WType.plumpLe_of_lt`, `WType.plumpLt_trans`: preorder and strict order transitivity laws.
- `WType.wellFounded_plumpLt`, `WType.plumpLt_irrefl`, `WType.plumpLt_asymm`, `WType.plumpLt_not_le`, `WType.plumpLe_not_lt`, `WType.isPreorder_plumpLe`: unconditional well-foundedness and antisymmetric compatibility.
- `WType.child_plumpLt`, `WType.child_plumpLt_mk`, `WType.isChild_subrelation_plumpLt`, `WType.transGen_isChild_subrelation_plumpLt`, `WType.mapEquiv_plumpLt_iff`, `WType.mapEquiv_plumpLe_iff`: relationship to `WType.child`, `WType.IsChild`, and `WType.mapEquiv`.
- `WType.plumpExampleLeaf_plumpLt_node`, `WType.not_plumpLe_plumpExampleNode_leaf`: non-degenerate separation witnesses on binary-and-leaf trees.

**Literature-linked results**

- *theorem, exact match* — Preorder laws, mixed strict/weak transitivity, and constructive well-foundedness of the strict plump ordering without excluded middle or choice. (12 declarations; Taylor 1996)

**Sources**: [Taylor 1996](https://doi.org/10.2307/2275781), *Intuitionistic sets and ordinals*; Taylor 1999, *Practical Foundations of Mathematics*; [Kraus, Nordvall Forsberg & Xu 2021](https://doi.org/10.4230/lipics.mfcs.2021.70), *Connecting Constructive Notions of Ordinals in Homotopy Type Theory*


### Polynomial Containers, Initial `W`-Type Algebras, Lambek's Lemma, and Subterm Well-Foundedness

`PaperLib.Data.W.PolynomialFunctorInitialAlg.ContainerInitialAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/W/PolynomialFunctorInitialAlg/ContainerInitialAlgebra.lean) · 104 public theorems · 62 definitions · 1,351 lines

This module develops the Abbott–Altenkirch–Ghani theory of unary polynomial containers, their closure under polynomial type constructors, their initial algebras realized by Martin-Löf well-founded trees `WType`, Lambek's Lemma for arbitrary initial container algebras, and the equivalence between inductive accessibility and the absence of infinite descending chains applied to subtrees of `W`-types. All results are proved under standard Lean axioms.

**Main declarations**

- `Data.WContainerTreeWilf.ContainerPolynomial`, `ContainerPolynomial.equivPFunctor`, `ContainerPolynomial.Eval`, `ContainerPolynomial.map`, `ContainerPolynomial.map_id`, `ContainerPolynomial.map_comp`: polynomial containers, equivalence with `PFunctor`, polynomial extension, and functoriality.
- `Data.WContainerTreeWilf.ContainerMorphism`, `ContainerNatTrans`, `ContainerMorphism.equivNatTrans`: container morphisms and the Yoneda representation equivalence identifying container morphisms with polymorphic natural transformations between extensions.
- `ContainerPolynomial.const`, `ContainerPolynomial.id`, `ContainerPolynomial.sum`, `ContainerPolynomial.prod`, `ContainerPolynomial.comp`, `ContainerPolynomial.pi` together with `evalConstEquiv`, `evalIdEquiv`, `evalSumEquiv`, `evalProdEquiv`, `evalCompEquiv`, and `evalPiEquiv`: closure of polynomial containers under constant, identity, binary sum, binary product, composition, and dependent product.
- `ContainerAlgebra`, `ContainerAlgHom`, `ContainerAlgIso`, `wTypeInitialAlgebra`, `wTypeCatamorphism`, `wType_initialAlgebra_uniqueCatamorphism`, `wTypeCatamorphism_fusion`, `wTypeCatamorphism_bananaSplit`: container algebras, homomorphisms, isomorphisms, initial `WType` algebras, catamorphisms, and the fusion and banana-split laws.
- `IsInitialContainerAlgebra`, `lambekLemmaInitialAlgebraIso`, `wTypeAlgEquiv`: Lambek's Lemma showing that the structure map of any initial container algebra at universe `max u v w` is an algebra isomorphism, specializing to `C.Eval (WType C.Pos) ≃ WType C.Pos`.
- `DirectSubterm`, `ProperSubterm`, `wType_subterm_wellFounded_noCycle`, `IsDescendingChain`, `acc_iff_no_descendingChain`, `wType_no_posBranching_descendingChain`: well-foundedness and acyclicity of subterms on `WType C.Pos`, general accessibility versus descending chains, and the absence of infinite position-branching descending chains.
- `natContainer`, `binTreeContainer`, `natAlg`, `natAlgIsoWType`, `binTreeSizeAlg`, `binTreeHeightAlg`, `natGt_isDescendingChain`: concrete non-degenerate witnesses inhabiting every structure and predicate.

**Literature-linked results**

- *theorem, exact match* — Full and faithful container representation theorem: container morphisms correspond bijectively to polymorphic natural transformations. (3 declarations; Abbott, Altenkirch & Ghani 2005)
- *theorem, exact match* — Closure of unary containers under constant, identity, sum, product, composition, and dependent product, with initial container algebras realized by WType. (16 declarations; Abbott, Altenkirch & Ghani 2005)
- *theorem, exact match* — Lambek's Lemma for arbitrary initial container algebras and concrete WType algebras. (4 declarations; Lambek 1968)
- *theorem, close match* — Classical equivalence (via dependent choice) between inductive accessibility / well-foundedness and the absence of infinite descending chains, applied to W-type subterms. (10 declarations; Enderton 1977)

**Sources**: [Abbott, Altenkirch & Ghani 2005](https://doi.org/10.1016/j.tcs.2005.06.002), *Containers: Constructing strictly positive types*; [Lambek 1968](https://doi.org/10.1007/bf01110627), *A fixpoint theorem for complete categories*; [Avigad, Carneiro & Hudon 2019](https://doi.org/10.4230/lipics.itp.2019.6), *Data Types as Quotients of Polynomial Functors*; Enderton 1977, *Elements of Set Theory*; [Gambino & Kock 2013](https://doi.org/10.1017/s0305004112000394), *Polynomial functors and polynomial monads*


