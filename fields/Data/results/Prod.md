# Prod

Area `PaperLib.Data.Prod` of DeepMind's PaperLib: 4 modules, 384 public theorems, 139 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ProdLensComplement` | 114 | Very-Well-Behaved Lenses, Constant-Complement Isomorphisms, and Rectangular Relations |
| `StoreComonadLens` | 104 | Symmetric Monoidal Products, Fox's Theorem, Store Comonad Coalgebras, and Lawful Lenses |
| `StoreLensComposition` | 101 | Product-Splitting Lenses, Yoneda Equivalences, Constant Complements, and Store Coalgebras |
| `TambaraLovaszCancel` | 65 | Cartesian Tambara Modules, Profunctor Lenses, and Lovász Product Cancellation |

### Very-Well-Behaved Lenses, Constant-Complement Isomorphisms, and Rectangular Relations

`PaperLib.Data.Prod.ProdLensComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Prod/ProdLensComplement.lean) · 114 public theorems · 24 definitions · 1,246 lines

This module develops the discrete type-theoretic theory of asymmetric state-view lenses (`LensOptic`), their Foster--Greenwald--Moore--Pierce--Schmitt laws, their categorical and monoidal algebra, the constant-complement representation theorem, and the factorization of discrete-product rectangular relations and Cartesian rectangles.

**Main Definitions**

- `PaperLib.Data.Prod.ProdLensComplement.LensOptic`: an asymmetric lens optic between a source type `S` and a view type `V`, consisting of `view : S → V` and `put : S → V → S`.
- `PaperLib.Data.Prod.ProdLensComplement.IsWellBehavedLens`: the `GetPut` and `PutGet` lens laws.
- `PaperLib.Data.Prod.ProdLensComplement.IsVeryWellBehavedLens`: the `GetPut`, `PutGet`, and `PutPut` laws.
- `PaperLib.Data.Prod.ProdLensComplement.LensOptic.id`, `comp`, `prod`, `fst`, `snd`, `ofEquiv`, `modify`: canonical lens combinators and view-update lifting.
- `PaperLib.Data.Prod.ProdLensComplement.LensOptic.complementRel`, `complementSetoid`, `complementQuotientEquiv`, `fiberEquiv`, `constantComplementEquiv`: canonical fiber transport, basepoint-free complement quotient decomposition, and basepoint-indexed product equivalence for a very-well-behaved lens.
- `PaperLib.Data.Prod.ProdLensComplement.IsRectangularRelation`, `IsCartesianRectangle`, `LensOptic.IsBoxSubset`: rectangular binary relations, Cartesian product subsets of `α × β`, and lens-saturated box subsets of `S`.

**Main Theorems**

- `PaperLib.Data.Prod.ProdLensComplement.lawfulLens_iff_constantComplementProd`: a lens `L : LensOptic S V` is very-well-behaved if and only if there exist a complement type `C` and an equivalence `e : S ≃ V × C` identifying `L.view` with the first projection and `L.put` with updating the first coordinate while holding the complement fixed.
- `PaperLib.Data.Prod.ProdLensComplement.lawfulLens_complement_equiv`: when `V` is nonempty, any two constant-complement decompositions of the same lens have canonically equivalent complements.
- `PaperLib.Data.Prod.ProdLensComplement.isRectangularRelation_iff_exists_prod` and `PaperLib.Data.Prod.ProdLensComplement.rectangularRelation_factors_unique`: a binary relation is rectangular if and only if it factors as a Cartesian product `A × B`, uniquely when nonempty.
- `PaperLib.Data.Prod.ProdLensComplement.isCartesianRectangle_iff` and `PaperLib.Data.Prod.ProdLensComplement.isCartesianRectangle_iff_eq_fst_prod_snd`: a subset of `α × β` is a Cartesian rectangle if and only if it equals `(Prod.fst '' S) ×ˢ (Prod.snd '' S)`.
- `PaperLib.Data.Prod.ProdLensComplement.LensOptic.isBoxSubset_iff_exists_preimage_prod`: under a constant-complement decomposition, a subset of `S` is closed under `put`-mixing if and only if it is the preimage of a Cartesian rectangle.
- Concrete non-vacuity and sharpness witnesses, including strict separation between `IsWellBehavedLens` and `IsVeryWellBehavedLens` (`exists_wellBehaved_not_veryWellBehaved_lens`).
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Very well-behaved lens characterization via quotient complement equivalence S ≃ A × C, rectangular relations, and cartesian box subsets. (9 declarations; Bancilhon & Spyratos 1981; Riley 2018; Clarke, Elkins, Gibbons et al. 2024)

**Sources**: [Riley 2018](https://doi.org/10.48550/arxiv.1809.00738), *Categories of Optics*; [Clarke, Elkins, Gibbons et al. 2024](https://doi.org/10.32408/compositionality-6-1), *Profunctor Optics, a Categorical Update*; [Bancilhon & Spyratos 1981](https://doi.org/10.1145/319628.319634), *Update semantics of relational views*


### Symmetric Monoidal Products, Fox's Theorem, Store Comonad Coalgebras, and Lawful Lenses

`PaperLib.Data.Prod.StoreComonadLens` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Prod/StoreComonadLens.lean) · 104 public theorems · 46 definitions · 1,318 lines

This module develops three tightly connected structural theorems around cartesian monoidal categories, comonoid objects, and asymmetric lenses under standard Lean axioms:

1. **Symmetric monoidal coherence of `Prod` and coincidence with `Type u`**: explicit structural maps `prodAssoc`, `prodAssocInv`, `prodLeftUnit`, `prodLeftUnitInv`, `prodRightUnit`, `prodRightUnitInv`, and `prodSwap` (with `Iso` counterparts in `Type u`), direct proofs of the pentagon, triangle, forward/reverse hexagons, and swap involution, and exact agreement with `MonoidalCategory (Type u)` and `SymmetricCategory (Type u)` (`prodSwapAssoc_symmetricMonoidal_pentagon`).
2. **Fox's Theorem (`IsCartesianMonoidal ↔ NaturalCocommComonoid`)**: characterization of cartesian monoidal categories (`IsCartesianMonoidal`) as symmetric monoidal categories with a natural commutative comonoid structure on every object (`NaturalCocommComonoid`), constructing both directions, proving uniqueness (`Subsingleton (NaturalCocommComonoid C)`), and giving negative sharpness witnesses via cocartesian `(Type u, ⊕, Empty)` and the `NonemptySet` Kleisli Markov category.
3. **O'Connor's equivalence for `Store` comonad coalgebras and very well-behaved lenses**: decomposition of `PolynomialFunctor.storeComonad σ` via `(σ × ·) ⊣ (σ → ·)` (`Types.tensorProductAdjunction σ` and `storeAdjComonad σ`), equivalence of counit with `IsGetPut` and coassociativity with `IsPutGet ∧ IsPutPut`, the bijection `storeComonadCoalgebraEquivLawfulLens`, the categorical equivalence `storeComonadCoalgebraEquivLawfulLensOver` between `Comonad.Coalgebra (storeComonad σ)` and `LawfulLensOver σ`, and positive/negative sharpness witnesses on `Bool` and `ℕ`.

**Main declarations**

- `PaperLib.Data.Prod.StoreComonadLens.prodSwapAssoc_symmetricMonoidal_pentagon`
- `PaperLib.Data.Prod.StoreComonadLens.IsCartesianMonoidal`, `PaperLib.Data.Prod.StoreComonadLens.NaturalCocommComonoid`, `PaperLib.Data.Prod.StoreComonadLens.cartesianMonoidalCategoryOfCopyDiscardDeterministic`, `PaperLib.Data.Prod.StoreComonadLens.comonEquivOfCopyDiscardDeterministic`, `PaperLib.Data.Prod.StoreComonadLens.foxTheorem_cartesian_iff_naturalComonoid`
- `PaperLib.Data.Prod.StoreComonadLens.StoreCarrier`, `PaperLib.Data.Prod.StoreComonadLens.storeAdjComonad`, `PaperLib.Data.Prod.StoreComonadLens.StoreCoalgStruct`, `PaperLib.Data.Prod.StoreComonadLens.StoreAdjCoalgStruct`, `PaperLib.Data.Prod.StoreComonadLens.LawfulLensOver`, `PaperLib.Data.Prod.StoreComonadLens.storeComonadCoalgebraEquivLawfulLens`, `PaperLib.Data.Prod.StoreComonadLens.storeComonadCoalgebraEquivLawfulLensOver`

**Literature-linked results**

- *theorem, exact match* — Fox's theorem: a symmetric monoidal category is cartesian iff every object carries a natural cocommutative comonoid structure (verified with non-cartesian coproduct counterexample). (5 declarations; Fox 1976)
- *theorem, exact match* — Store comonad induced by the (- × A ⊣ A → -) adjunction and equivalence of Store coalgebras with very well-behaved (lawful) lenses (counit ↔ GetPut, coassociativity ↔ PutGet + PutPut). (6 declarations; O’Connor 2011; Clarke 2020; Clarke, Elkins, Gibbons et al. 2024)

**Sources**: Riehl 2017, *Category Theory in Context*; [Borceux 1994](https://www.cambridge.org/9780521441780), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Fox 1976](https://doi.org/10.1080/00927877608822127), *Coalgebras and cartesian categories*; [O’Connor 2011](https://doi.org/10.48550/arxiv.1103.2841), *Functor is to Lens as Applicative is to Biplate: Introducing Multiplate*; [Clarke 2020](https://doi.org/10.4204/eptcs.323.13), *Internal lenses as functors and cofunctors*; [Clarke, Elkins, Gibbons et al. 2024](https://doi.org/10.32408/compositionality-6-1), *Profunctor Optics, a Categorical Update*


### Product-Splitting Lenses, Yoneda Equivalences, Constant Complements, and Store Coalgebras

`PaperLib.Data.Prod.StoreLensComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Prod/StoreLensComposition.lean) · 101 public theorems · 26 definitions · 1,118 lines

This module builds on the canonical `LensOptic`, `IsWellBehavedLens`, and `IsVeryWellBehavedLens` theory from `PaperLib.Data.Prod.ProdLensComplement` and the Store comonad coalgebra equivalence from `PaperLib.Data.Prod.StoreComonadLens` to establish:

1. **Product splittings, congruence transport, and monoidal coherence on `LensOptic`.** Defines `ofProdEquiv (e : S ≃ A × C) : LensOptic S A` and `equivCongr` transporting `LensOptic` along state and view equivalences, proves `IsVeryWellBehavedLens` closure, and establishes projection and symmetric-monoidal coherence laws (`prod_fst_comp`, `prod_snd_comp`, `prod_assoc_comp`, `prod_comm_comp`, `equivCongr_prodAssoc`, `equivCongr_prodComm`).
2. **Upstream bridges, van Laarhoven Yoneda representation, and polynomial morphisms.** Constructs canonical equivalences from `LensOptic S A` to `PaperLib.CategoryTheory.CartesianLens`, `ConcreteLens`, `VanLaarhovenLens`, `(S → (store A).evalObj S)`, and polynomial functor morphisms `store S ⟶ store A`, characterizing `IsVeryWellBehavedLens` via `CartesianLens.IsVeryWellBehaved`, `TambaraLovaszCancel.LawfulLens`, and `LawfulVanLaarhovenStore`.
3. **Bancilhon–Spyratos constant-complement theorem on `LensOptic`.** Constructs `lawfulLensEquivConstantComplementSplit` into `ConstantComplementSplit S A a₀`, proves `isVeryWellBehavedLens_iff_exists_constantComplement` for `[Nonempty A]`, and handles the empty-view boundary `[IsEmpty A]` (`isEmpty_of_lensOptic_isEmpty`, `isVeryWellBehavedLens_of_isEmpty`).
4. **Eilenberg–Moore coalgebras of the Store comonad.** Establishes `lawfulLensEquivStoreComonadCoalgebra`, `sigmaLawfulLensEquivLawfulLensOver`, `sigmaLawfulLensEquivStoreComonadCoalgebra`, `storeComonadCoalgebraEquivTensorProductAdjunction`, and `sigmaLawfulLensEquivAdjunctionCoalgebra`, connecting `LensOptic` directly to `LawfulLensOver` (whose morphisms are already identified with Store coalgebra morphisms by `storeComonadCoalgebraEquivLawfulLensOver`).
5. **Concrete examples and axiom independence.** Exhibits concrete very-well-behaved product and sequential `LensOptic` examples (`positiveProdLens`, `positiveSeqLens`), three counterexamples on `Bool` separating the lens laws (`lensFailGetPut`, `lensFailPutGet`, `lensFailPutPut`), and a counterexample `exists_not_veryWellBehaved_isConstantComplement` showing that a constant complement without `putGet` does not imply very-well-behavedness.

**Main declarations**

- `ofProdEquiv`, `equivCongr`, `prod_fst_comp`, `prod_snd_comp`, `prod_assoc_comp`, `prod_comm_comp`, `lensOpticEquivCartesianLens`, `lawfulLensOpticEquivCartesianSubtype`, `lensOpticEquivConcreteLens`, `isVeryWellBehavedLens_iff_concreteLawfulLens`, `lensOpticEquivVanLaarhovenStoreLens`, `LawfulVanLaarhovenStore`, `isVeryWellBehavedLens_iff_vanLaarhovenStoreLaws`, `lensOpticEquivStoreEvalCoalgMap`, `lensOpticEquivStorePolyHom`, `ConstantComplementSplit`, `lawfulLensEquivConstantComplementSplit`, `IsConstantComplement`, `isVeryWellBehavedLens_iff_exists_constantComplement`, `lawfulLensEquivStoreComonadCoalgebra`, `sigmaLawfulLensEquivLawfulLensOver`, `sigmaLawfulLensEquivStoreComonadCoalgebra`, `storeComonadCoalgebraEquivTensorProductAdjunction`, and `sigmaLawfulLensEquivAdjunctionCoalgebra`.

**Literature-linked results**

- *theorem, exact match* — Equivalences between very-well-behaved LensOptics, Van Laarhoven lenses instantiated at Store, polynomial functor homs, and Store comonad coalgebras. (6 declarations; O’Connor 2011; Jaskelioff & O’Connor 2015; Clarke 2020)
- *theorem, exact match* — Bancilhon–Spyratos constant-complement theorem characterizing very-well-behaved lens optics via product decompositions S ≃ A × C. (3 declarations; Bancilhon & Spyratos 1981; Clarke, Elkins, Gibbons et al. 2024)

**Sources**: [Riley 2018](https://doi.org/10.48550/arxiv.1809.00738), *Categories of Optics*; [Clarke, Elkins, Gibbons et al. 2024](https://doi.org/10.32408/compositionality-6-1), *Profunctor Optics, a Categorical Update*; [Pickering, Gibbons & Wu 2017](https://doi.org/10.22152/programming-journal.org/2017/1/7), *Profunctor Optics: Modular Data Accessors*; [O’Connor 2011](https://doi.org/10.48550/arxiv.1103.2841), *Functor is to Lens as Applicative is to Biplate: Introducing Multiplate*; [Jaskelioff & O’Connor 2015](https://doi.org/10.1017/s0956796815000088), *A representation theorem for second-order functionals*; [Clarke 2020](https://doi.org/10.4204/eptcs.323.13), *Internal lenses as functors and cofunctors*; [Bancilhon & Spyratos 1981](https://doi.org/10.1145/319628.319634), *Update semantics of relational views*


### Cartesian Tambara Modules, Profunctor Lenses, and Lovász Product Cancellation

`PaperLib.Data.Prod.TambaraLovaszCancel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Prod/TambaraLovaszCancel.lean) · 65 public theorems · 43 definitions · 1,228 lines

This module develops two foundational results about cartesian products in type theory and finite combinatorics, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Cartesian Tambara modules (strong profunctors) and lens equivalences.** We define universe-polymorphic profunctors `PaperLib.Data.Prod.TambaraLovaszCancel.TypeProfunctor`, left cartesian Tambara modules `PaperLib.Data.Prod.TambaraLovaszCancel.CartesianTambara`, derived right strength `PaperLib.Data.Prod.TambaraLovaszCancel.CartesianTambara.strengthRight`, and prove the pentagon, left/middle/right unit triangle, and left-right interchange coherence identities (`cartesianStrength_pentagonTriangle_coherence`). We establish the Pastro--Street / Milewski Yoneda equivalences linking `ConcreteLens`, `ProfunctorLens`, and `VanLaarhovenLens`, yielding `profunctorLensEquivVanLaarhoven`.
2. **Lovász's finite relational structure product cancellation theorem (1967).** Working over Mathlib's canonical `FirstOrder.Language` structures with the direct product (`FirstOrder.Language.prodStructure`) and power (`FirstOrder.Language.piStructure`) structures from `PaperLib.ModelTheory.UniversalAlgebra.Product`, we prove homomorphism-count multiplicativity (`natCard_hom_prod`, `natCard_hom_pow`), kernel-quotient factorization, and Lovász's homomorphism-counting isomorphism theorem (`lovasz_homCount_iso`) for finite relational structures, deducing uniqueness of `k`-th cartesian roots (`lovasz_finiteCartesianProduct_kthRootUnique`) and left cancellation (`lovasz_finiteCartesianProduct_leftCancel`, `lovasz_finiteCartesianProduct_leftCancel_of_homs`, `lovasz_finiteCartesianProduct_leftCancel_of_loop`).

**Main definitions**

- `PaperLib.Data.Prod.TambaraLovaszCancel.TypeProfunctor`: universe-polymorphic profunctors on `Type u` valued in `Type v`, with `lmap` and `rmap`.
- `PaperLib.Data.Prod.TambaraLovaszCancel.CartesianTambara`: cartesian Tambara modules (strong profunctors) with left strength `strength` and derived right strength `strengthRight`.
- `PaperLib.Data.Prod.TambaraLovaszCancel.TambaraHom`: morphisms of cartesian Tambara modules.
- `PaperLib.Data.Prod.TambaraLovaszCancel.ConcreteLens`, `PaperLib.Data.Prod.TambaraLovaszCancel.LawfulLens`, `PaperLib.Data.Prod.TambaraLovaszCancel.ProfunctorLens`, `PaperLib.Data.Prod.TambaraLovaszCancel.VanLaarhovenLens`, `PaperLib.Data.Prod.TambaraLovaszCancel.StoreFunctor`: concrete, profunctor, and van Laarhoven lens encodings together with the Store functor.
- `PaperLib.Data.Prod.TambaraLovaszCancel.relHomCongrRight`, `PaperLib.Data.Prod.TambaraLovaszCancel.relHomCongrLeft`: hom-set equivalences induced by first-order structure isomorphisms.

**Main results**

- `PaperLib.Data.Prod.TambaraLovaszCancel.cartesianStrength_pentagonTriangle_coherence`: Mac Lane pentagon, left/middle/right unit triangles, and left-right interchange coherence.
- `PaperLib.Data.Prod.TambaraLovaszCancel.concreteLensEquivProfunctorLens`, `PaperLib.Data.Prod.TambaraLovaszCancel.concreteLensEquivVanLaarhoven`, `PaperLib.Data.Prod.TambaraLovaszCancel.profunctorLensEquivVanLaarhoven`: Yoneda equivalences between concrete, profunctor, and van Laarhoven lenses.
- `PaperLib.Data.Prod.TambaraLovaszCancel.natCard_hom_prod`, `PaperLib.Data.Prod.TambaraLovaszCancel.natCard_hom_pow`: homomorphism-count multiplicativity into products and direct powers of finite first-order structures.
- `PaperLib.Data.Prod.TambaraLovaszCancel.lovasz_homCount_iso`: Lovász's homomorphism-counting isomorphism theorem for finite relational `FirstOrder.Language` structures.
- `PaperLib.Data.Prod.TambaraLovaszCancel.lovasz_finiteCartesianProduct_kthRootUnique`, `PaperLib.Data.Prod.TambaraLovaszCancel.lovasz_finiteCartesianProduct_leftCancel`, `PaperLib.Data.Prod.TambaraLovaszCancel.lovasz_finiteCartesianProduct_leftCancel_of_homs`, `PaperLib.Data.Prod.TambaraLovaszCancel.lovasz_finiteCartesianProduct_leftCancel_of_loop`: `k`-th root uniqueness and left product cancellation for finite relational structures.

**Literature-linked results**

- *theorem, exact match* — Cartesian Tambara modules and Yoneda equivalences between Concrete, Profunctor, and Van Laarhoven lenses. (7 declarations; Tambara 2006; Pastro & Street 2008; Pickering, Gibbons & Wu 2017; Jaskelioff & O’Connor 2015)
- *theorem, exact match* — Lovász's homomorphism-counting cancellation and k-th root uniqueness theorems for finite relational structures under cartesian products. (6 declarations; Lovász 1967)

**Sources**: [Tambara 2006](https://doi.org/10.14492/hokmj/1285766362), *Distributors on a tensor category*; [Pastro & Street 2008](https://doi.org/10.70930/tac/87sl7nfs), *Doubles for monoidal categories*; [Pickering, Gibbons & Wu 2017](https://doi.org/10.22152/programming-journal.org/2017/1/7), *Profunctor Optics: Modular Data Accessors*; [Jaskelioff & O’Connor 2015](https://doi.org/10.1017/s0956796815000088), *A representation theorem for second-order functionals*; [Clarke, Elkins, Gibbons et al. 2024](https://doi.org/10.32408/compositionality-6-1), *Profunctor Optics, a Categorical Update*; [Lovász 1967](https://doi.org/10.1007/bf02280291), *Operations with structures*


