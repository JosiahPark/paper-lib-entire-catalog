# Simplicial Object

Area `PaperLib.AlgebraicTopology.SimplicialObject` of DeepMind's PaperLib: 7 modules, 421 public theorems, 162 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Decalage` | 54 | Initial and final décalage of simplicial objects |
| `DuplicialObject` | 55 | Duplicial Objects, Duplicial Sets, and Cyclic Objects |
| `HomotopyEquiv` | 80 | Simplicial Homotopy Equivalences, Orientation Reversal, and Invariants |
| `ParacyclicObject` | 68 | Paracyclic Objects and Paracyclic Sets |
| `PiZero` | 71 | Connected Components, Zero-Simplex Evaluation, and Constant Simplicial Adjunctions |
| `Segal` | 60 | Grothendieck–Segal Objects, Two-Segal Path Spaces, and the Décalage Criterion |
| `Skeletal` | 33 | Skeletal simplicial objects and latching maps |

### Initial and final décalage of simplicial objects

`PaperLib.AlgebraicTopology.SimplicialObject.Decalage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialObject/Decalage.lean) · 54 public theorems · 23 definitions · 960 lines

This file constructs the vertex-join monads `SimplexCategory.joinInitialVertexMonad` (`⦋n⦌ ↦ ⦋0⦌ ⋆ ⦋n⦌`) and `SimplexCategory.joinVertexMonad` (`⦋n⦌ ↦ ⦋n⦌ ⋆ ⦋0⦌`) on `SimplexCategory`, dualizes them by left whiskering to the initial and final décalage comonads `CategoryTheory.SimplicialObject.decalageComonad` and `CategoryTheory.SimplicialObject.finalDecalageComonad` on `SimplicialObject C` for any category `C`, proves their conjugation under orientation reversal (`_root_.SimplicialObject.opFunctor`), and establishes Illusie's canonical extra degeneracy `decalageExtraDegeneracy` on the augmented initial décalage `augmentedDecalage` together with its chain-homotopy and homological consequences.

**Main declarations**

- `SimplexCategory.joinInitialVertexUnit`, `SimplexCategory.joinInitialVertexMul`, `SimplexCategory.joinInitialVertexMonad`: the monad structure on `joinInitialVertex` with unit `δ 0` and multiplication `σ 0`.
- `SimplexCategory.joinVertexUnit`, `SimplexCategory.joinVertexMul`, `SimplexCategory.joinVertexMonad`: the dual monad structure on `joinVertex` with unit `δ (Fin.last _)` and multiplication `σ (Fin.last _)`.
- `CategoryTheory.SimplicialObject.decalage`, `CategoryTheory.SimplicialObject.decalageForget`, `CategoryTheory.SimplicialObject.decalageComul`, `CategoryTheory.SimplicialObject.decalageComonad`: the initial décalage endofunctor and comonad on `SimplicialObject C`.
- `CategoryTheory.SimplicialObject.finalDecalage`, `CategoryTheory.SimplicialObject.finalDecalageForget`, `CategoryTheory.SimplicialObject.finalDecalageComul`, `CategoryTheory.SimplicialObject.finalDecalageComonad`: the final décalage endofunctor and comonad on `SimplicialObject C`.
- `CategoryTheory.SimplicialObject.opFunctorCompDecalageIso`, `CategoryTheory.SimplicialObject.opFunctorCompFinalDecalageIso`: natural isomorphisms conjugating initial and final décalage by `_root_.SimplicialObject.opFunctor`.
- `CategoryTheory.SimplicialObject.decalageToConstZero`, `CategoryTheory.SimplicialObject.augmentedDecalage`: Illusie's augmentation `(decalage C).obj X ⟶ (const C).obj (X _⦋0⦌)` and the functor `augmentedDecalage C`.
- `CategoryTheory.SimplicialObject.decalageExtraDegeneracy`: the canonical extra degeneracy (`s' = X.σ 0`, `s n = X.σ 0`) on `(augmentedDecalage C).obj X` in every category `C`.
- `CategoryTheory.SimplicialObject.decalageChainHomotopyEquiv`, `CategoryTheory.SimplicialObject.isZero_homology_decalage_succ`, `CategoryTheory.SimplicialObject.homologyZeroDecalageIso`: chain-homotopy equivalence of the alternating face map complex of `(decalage C).obj X` with `(ChainComplex.single₀ C).obj (X _⦋0⦌)` and vanishing of positive-degree homology.
- `CategoryTheory.SimplicialObject.isEmpty_decalage_stdSimplex_one_iso_const`, `CategoryTheory.SimplicialObject.decalageStdSimplexOneHomotopy`: non-isomorphism of `(decalage (Type 0)).obj Δ[1]` with `(const (Type 0)).obj (Δ[1] _⦋0⦌)` alongside its explicit simplicial deformation-retraction homotopy.

**Sources**: [Illusie 1972](https://doi.org/10.1007/bfb0059573), *Complexe Cotangent et Déformations II*; [Dyckerhoff & Kapranov 2019](https://doi.org/10.1007/978-3-030-27124-4), *Higher Segal Spaces*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Gálvez-Carrillo, Kock & Tonks 2018](https://doi.org/10.1016/j.aim.2018.03.016), *Decomposition spaces, incidence algebras and Möbius inversion I: Basic theory*


### Duplicial Objects, Duplicial Sets, and Cyclic Objects

`PaperLib.AlgebraicTopology.SimplicialObject.DuplicialObject` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialObject/DuplicialObject.lean) · 55 public theorems · 31 definitions · 767 lines

Genuine Dwyer–Kan / Böhm–Ştefan duplicial objects (`CategoryTheory.DuplicialObject`) and duplicial sets (`CategoryTheory.DuplicialSet`) without requiring invertibility of the cyclic-shift operator `t n`, together with their faithful forgetful functor to simplicial objects/sets, exact bridge with paracyclic objects (`ParacyclicObject.toDuplicialObject`, `DuplicialObject.toParacyclicObject`), the cyclic condition (`DuplicialObject.IsCyclic`) with automatic invertibility of `t n` (`isIso_t_of_isCyclic`), the full subcategories `CyclicObject` and `CyclicSet`, and canonical positive, non-cyclic paracyclic, and non-invertible duplicial witnesses (`coskZeroExtraDegeneracy`).

**Main declarations**

- `CategoryTheory.DuplicialObject`, `CategoryTheory.DuplicialObject.Hom`, `CategoryTheory.DuplicialObject.instCategoryDuplicialObject`, `CategoryTheory.DuplicialObject.forgetToSimplicialObject`: simplicial object equipped with endomorphisms `t n : X_n ⟶ X_n` satisfying the four duplicial identities (no invertibility assumed).
- `CategoryTheory.DuplicialSet`, `CategoryTheory.DuplicialSet.toSSet`, `CategoryTheory.DuplicialSet.ofSSet`: `Type u`-valued duplicial objects and their constructor from a simplicial set and pointwise duplicial shift maps.
- `CategoryTheory.ParacyclicObject.toDuplicialObject`, `CategoryTheory.ParacyclicSet.toDuplicialSet`, `CategoryTheory.DuplicialObject.toParacyclicObject`: faithful embedding of paracyclic objects into duplicial objects and reconstruction of a paracyclic object when every `X.t n` is an isomorphism.
- `CategoryTheory.DuplicialObject.tPow`, `CategoryTheory.DuplicialObject.IsCyclic`, `CategoryTheory.DuplicialObject.isIso_t_of_isCyclic`, `CategoryTheory.DuplicialSet.isCyclic_iff`: iterated shift powers, the cyclic condition `X.tPow n (n + 1) = 𝟙 _`, automatic invertibility of `X.t n` for every cyclic duplicial object, and iteration characterization in `DuplicialSet`.
- `CategoryTheory.CyclicObject`, `CategoryTheory.CyclicSet`, `CategoryTheory.CyclicObject.toParacyclicObject`: full subcategory of cyclic objects with canonical lift to `ParacyclicObject`.
- `CategoryTheory.DuplicialObject.const`, `CategoryTheory.DuplicialSet.stdCyclic`, `CategoryTheory.DuplicialSet.not_isCyclic_yoneda_zero`, `CategoryTheory.DuplicialSet.coskZeroExtraDegeneracy`, `CategoryTheory.DuplicialSet.not_isIso_t_coskZeroExtraDegeneracy`: witnesses separating cyclic sets, non-cyclic paracyclic sets, and genuinely non-invertible duplicial sets.

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Dwyer & Kan 1985](https://doi.org/10.1007/bf02567433), *Normalizing the cyclic modules of Connes*; [Böhm & Ştefan 2009](https://doi.org/10.1007/s10468-009-9160-7), *Examples of Para-cocyclic Objects Induced by BD-Laws*; [Böhm & Ştefan 2012](https://doi.org/10.48550/arxiv.1209.5959), *Duplicial algebras and Lagrange inversion*


### Simplicial Homotopy Equivalences, Orientation Reversal, and Invariants

`PaperLib.AlgebraicTopology.SimplicialObject.HomotopyEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialObject/HomotopyEquiv.lean) · 80 public theorems · 25 definitions · 1,067 lines

This module develops combinatorial simplicial homotopy equivalences of simplicial objects in an arbitrary category `C`, their behavior under orientation reversal, and their categorical, component-level, and homological invariants. Because `CategoryTheory.SimplicialObject.HomotopyEquiv` is built from combinatorial `SimplicialObject.Homotopy` data in any ordinary category `C` without enrichment hypotheses, it is distinct from the simplicially enriched `CategoryTheory.SimplicialCategory.HomotopyEquiv` (which requires `[SimplicialCategory C]`):

1. **Equality homotopies and orientation reversal**: morphism equalities induce constant-style simplicial homotopies (`Homotopy.congr`, `Homotopy.ofEq`), while the covariant simplex-reversal involution `_root_.SimplicialObject.opFunctor` reverses vertex indices `i ↦ i.rev` and swaps the source and target of a simplicial homotopy (`Homotopy.op`, `Homotopy.ofOp`, `Homotopy.opEquiv`).
2. **Non-symmetry, coequalizer invariance, and constant-target rigidity**: on `Δ[0] ⟶ Δ[1]` in `SSet`, threshold maps define an explicit simplicial homotopy from vertex `0` (`δ 1`) to vertex `1` (`δ 0`) (`SSet.stdSimplexVertexHomotopy`), whereas no simplicial homotopy exists in the reverse direction (`SSet.isEmpty_stdSimplexVertexHomotopy_symm`). In any category `C`, a simplicial homotopy equalizes postcomposition with any morphism coequalizing `(Y.δ 1, Y.δ 0)` (`Homotopy.comp_eq_of_δ_comp_eq`), forces rigidity into constant simplicial objects (`Homotopy.eq_of_const`, `nonempty_homotopy_const_iff`), and identifies induced maps on `piZero C` (`Homotopy.piZero_map_eq`).
3. **Simplicial homotopy equivalences, extra degeneracies, and invariants**: bundled `HomotopyEquiv X Y` carries categorical combinators (`refl`, `symm`, `ofIso`, `transIso`, `isoTrans`, `whiskerRight`), receives canonical contractions from augmented extra degeneracies (`Augmented.ExtraDegeneracy.simplicialHomotopyEquiv`), induces connected-component isomorphisms (`HomotopyEquiv.piZeroIso`, `Augmented.ExtraDegeneracy.piZeroIso`), and induces chain-homotopy equivalences and homology isomorphisms on alternating face map complexes (`HomotopyEquiv.toChainHomotopyEquiv`, `HomotopyEquiv.homologyIso`).
4. **Décalage contractibility bridges and `SSet` separation witnesses**: Illusie's initial décalage contracts onto `(const C).obj (X _⦋0⦌)` (`decalageHomotopyEquiv`), yielding canonical connected-component isomorphisms `(piZero C).obj ((decalage C).obj X) ≅ X _⦋0⦌` (`decalagePiZeroIso`) and `(piZero C).obj ((finalDecalage C).obj X) ≅ X _⦋0⦌` (`finalDecalagePiZeroIso`). In `SSet`, every standard simplex `Δ[n]` is simplicially homotopy equivalent to `Δ[0]` (`SSet.stdSimplexHomotopyEquivZero`) while `Δ[1]` is not isomorphic to `Δ[0]` (`SSet.isEmpty_stdSimplex_one_iso_zero`), and `(const (Type 0)).obj Bool` is not simplicially homotopy equivalent to `(const (Type 0)).obj PUnit` (`SSet.isEmpty_const_bool_homotopyEquiv_const_punit`).

**Main declarations**

- `CategoryTheory.SimplicialObject.Homotopy.congr`, `CategoryTheory.SimplicialObject.Homotopy.ofEq`, `CategoryTheory.SimplicialObject.Homotopy.op`, `CategoryTheory.SimplicialObject.Homotopy.ofOp`, `CategoryTheory.SimplicialObject.Homotopy.opEquiv`
- `CategoryTheory.SimplicialObject.Homotopy.comp_eq_of_δ_comp_eq`, `CategoryTheory.SimplicialObject.Homotopy.eq_of_const`, `CategoryTheory.SimplicialObject.nonempty_homotopy_const_iff`, `CategoryTheory.SimplicialObject.Homotopy.piZero_map_eq`
- `CategoryTheory.SimplicialObject.HomotopyEquiv`, `CategoryTheory.SimplicialObject.HomotopyEquiv.refl`, `CategoryTheory.SimplicialObject.HomotopyEquiv.symm`, `CategoryTheory.SimplicialObject.HomotopyEquiv.ofIso`, `CategoryTheory.SimplicialObject.HomotopyEquiv.transIso`, `CategoryTheory.SimplicialObject.HomotopyEquiv.isoTrans`, `CategoryTheory.SimplicialObject.HomotopyEquiv.whiskerRight`
- `CategoryTheory.SimplicialObject.Augmented.ExtraDegeneracy.simplicialHomotopyEquiv`, `CategoryTheory.SimplicialObject.HomotopyEquiv.piZeroIso`, `CategoryTheory.SimplicialObject.Augmented.ExtraDegeneracy.piZeroIso`, `CategoryTheory.SimplicialObject.HomotopyEquiv.toChainHomotopyEquiv`, `CategoryTheory.SimplicialObject.HomotopyEquiv.homologyIso`
- `CategoryTheory.SimplicialObject.decalageHomotopyEquiv`, `CategoryTheory.SimplicialObject.decalagePiZeroIso`, `CategoryTheory.SimplicialObject.finalDecalagePiZeroIso`
- `SSet.stdSimplexThreshold`, `SSet.stdSimplexVertexHomotopy`, `SSet.isEmpty_stdSimplexVertexHomotopy_symm`, `SSet.constPUnitIsoStdSimplexZero`, `SSet.constTerminalIsoStdSimplexZero`, `SSet.stdSimplexHomotopyEquivZero`, `SSet.isEmpty_stdSimplex_one_iso_zero`, `SSet.isEmpty_const_bool_homotopyEquiv_const_punit`

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Milnor 1957](https://doi.org/10.2307/1969967), *The Geometric Realization of a Semi-Simplicial Complex*; [Illusie 1972](https://doi.org/10.1007/bfb0059573), *Complexe Cotangent et Déformations II*


### Paracyclic Objects and Paracyclic Sets

`PaperLib.AlgebraicTopology.SimplicialObject.ParacyclicObject` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialObject/ParacyclicObject.lean) · 68 public theorems · 16 definitions · 777 lines

Contravariant functors out of the skeletal paracyclic category `ParacyclicCategory`, their faithful forgetful restriction to simplicial objects/sets, face/degeneracy/invertible cyclic-shift operators and relations, universal presentation (`ParacyclicObject.mk`, `ParacyclicSet.mk`), the cyclic condition (`ParacyclicObject.IsCyclic`, `ParacyclicSet.isCyclic_iff`), and positive and negative paracyclic witnesses.

**Main declarations**

- `CategoryTheory.ParacyclicObject`, `CategoryTheory.ParacyclicSet`: `ParacyclicCategoryᵒᵖ ⥤ C` and `ParacyclicCategoryᵒᵖ ⥤ Type u`.
- `CategoryTheory.ParacyclicObject.toSimplicialObject`, `CategoryTheory.ParacyclicSet.toSSet`: faithful forgetful functors to simplicial objects and simplicial sets.
- `CategoryTheory.ParacyclicObject.d`, `.s`, `.t`, `.tIso`: face, degeneracy, and invertible cyclic-shift operators with simplicial, paracyclic, and naturality identities.
- `CategoryTheory.ParacyclicObject.mk`, `CategoryTheory.ParacyclicSet.mk`: universal constructors with evaluation lemmas (`mk_obj`, `mk_d`, `mk_s`, `mk_t`, `mk_tIso`) and `mk_unique`/`mk_eta`.
- `CategoryTheory.ParacyclicObject.IsCyclic`, `CategoryTheory.ParacyclicSet.isCyclic_iff`, `CategoryTheory.ParacyclicObject.const`, `CategoryTheory.ParacyclicSet.stdCyclic`, `CategoryTheory.ParacyclicCategory.yoneda`, `CategoryTheory.ParacyclicSet.not_isCyclic_yoneda`: cyclic condition, invariance, and canonical witnesses.

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Dwyer & Kan 1985](https://doi.org/10.1007/bf02567433), *Normalizing the cyclic modules of Connes*; [Böhm & Ştefan 2009](https://doi.org/10.1007/s10468-009-9160-7), *Examples of Para-cocyclic Objects Induced by BD-Laws*


### Connected Components, Zero-Simplex Evaluation, and Constant Simplicial Adjunctions

`PaperLib.AlgebraicTopology.SimplicialObject.PiZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialObject/PiZero.lean) · 71 public theorems · 34 definitions · 1,030 lines

This module develops the categorical connected-components functor `piZero`, zero-simplex evaluation `evZero`, and their adjoint relationships with the constant simplicial and cosimplicial object functors in an arbitrary category `C`:

1. **Zero-simplex evaluation and the right-adjoint constant functor**: `evZero C` evaluates a simplicial object at `⦋0⦌`, and uniqueness of morphisms into `⦋0⦌` in `SimplexCategory` yields an explicit Hom-set equivalence `constHomEquiv` and adjunction `constEvZeroAdj : const C ⊣ evZero C` displaying `const C` as fully faithful (`constFullyFaithful`).
2. **Coequalizing morphisms into constant objects and sharp augmentations**: any morphism `f : X _⦋0⦌ ⟶ B` satisfying `X.δ 1 ≫ f = X.δ 0 ≫ f` equalizes all vertex maps `⦋0⦌ ⟶ m` (`map_const_comp_eq_of_δ_comp_eq`), yielding `homConstEquiv` and the sharp augmentation constructor `augmentOfδEq` (`augmentOfδEq_def`), while `X.σ 0` exhibits `(X.δ 1, X.δ 0)` as a reflexive pair (`isReflexivePair_δ`).
3. **Colimit reduction and the reflexive `piZero` left adjoint**: cocones on `X` correspond to coforks on `(X.δ 1, X.δ 0)` (`coconeOfCofork`, `coforkOfCocone`, `isColimitCoconeOfCofork`, `isColimitCoforkOfCocone`, `hasColimit_iff_hasCoequalizer`, `hasColimit_of_hasReflexiveCoequalizers`, `colimitIsoCoequalizer`). When `C` has reflexive coequalizers, `piZero C` forms the left adjoint `piZeroConstAdj : piZero C ⊣ const C`, satisfies `constCompPiZeroIso : const C ⋙ piZero C ≅ 𝟭 C` and orientation-reversal invariance `opFunctorCompPiZeroIso`, and specializes in `SSet` to `π₀IsoColimit` and `π₀FunctorIsoPiZero`, together with `[Nontrivial]` witnesses on `Δ[1]` and `(const (Type 0)).obj Bool`.
4. **Dual cosimplicial evaluation, coreflexive equalizers, and limit reduction**: dual constructions in `CategoryTheory.CosimplicialObject` (`evZero`, `evZeroConstAdj`, `constCompEvZeroIso`, `constFullyFaithful`, `isCoreflexivePair_δ`, `map_comp_const_eq_of_comp_δ_eq`, `constToCosimplicialEquiv`, `hasLimit_iff_hasEqualizer`, `limitIsoEqualizer`).

**Main declarations**

- `CategoryTheory.SimplicialObject.evZero`
- `CategoryTheory.SimplicialObject.constHomEquiv`
- `CategoryTheory.SimplicialObject.constEvZeroAdj`
- `CategoryTheory.SimplicialObject.constCompEvZeroIso`
- `CategoryTheory.SimplicialObject.constFullyFaithful`
- `CategoryTheory.SimplicialObject.map_const_comp_eq_of_δ_comp_eq`
- `CategoryTheory.SimplicialObject.homConstEquiv`
- `CategoryTheory.SimplicialObject.augmentOfδEq`
- `CategoryTheory.SimplicialObject.isReflexivePair_δ`
- `CategoryTheory.SimplicialObject.coconeOfCofork`
- `CategoryTheory.SimplicialObject.coforkOfCocone`
- `CategoryTheory.SimplicialObject.isColimitCoconeOfCofork`
- `CategoryTheory.SimplicialObject.isColimitCoforkOfCocone`
- `CategoryTheory.SimplicialObject.hasColimit_iff_hasCoequalizer`
- `CategoryTheory.SimplicialObject.hasColimit_of_hasReflexiveCoequalizers`
- `CategoryTheory.SimplicialObject.colimitIsoCoequalizer`
- `CategoryTheory.SimplicialObject.piZero`
- `CategoryTheory.SimplicialObject.toPiZero`
- `CategoryTheory.SimplicialObject.toPiZeroNatTrans`
- `CategoryTheory.SimplicialObject.instEpiToPiZeroNatTrans`
- `CategoryTheory.SimplicialObject.piZeroHomEquiv`
- `CategoryTheory.SimplicialObject.piZeroConstAdj`
- `CategoryTheory.SimplicialObject.constCompPiZeroIso`
- `CategoryTheory.SimplicialObject.isIso_toPiZero_const`
- `CategoryTheory.SimplicialObject.opFunctorCompPiZeroIso`
- `SSet.π₀IsoColimit`
- `SSet.π₀IsoPiZeroObj`
- `SSet.π₀FunctorIsoPiZero`
- `SSet.not_isIso_toPiZero_stdSimplex_one`
- `SSet.isIso_toPiZero_const_bool`
- `CategoryTheory.CosimplicialObject.evZero`
- `CategoryTheory.CosimplicialObject.evZeroConstAdj`
- `CategoryTheory.CosimplicialObject.constCompEvZeroIso`
- `CategoryTheory.CosimplicialObject.constFullyFaithful`
- `CategoryTheory.CosimplicialObject.isCoreflexivePair_δ`
- `CategoryTheory.CosimplicialObject.map_comp_const_eq_of_comp_δ_eq`
- `CategoryTheory.CosimplicialObject.constToCosimplicialEquiv`
- `CategoryTheory.CosimplicialObject.hasLimit_iff_hasEqualizer`
- `CategoryTheory.CosimplicialObject.limitIsoEqualizer`

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*; [Riehl 2017](https://math.jhu.edu/~eriehl/context.pdf), *Category theory in context*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### Grothendieck–Segal Objects, Two-Segal Path Spaces, and the Décalage Criterion

`PaperLib.AlgebraicTopology.SimplicialObject.Segal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialObject/Segal.lean) · 60 public theorems · 9 definitions · 962 lines

This module develops Grothendieck–Segal (`1`-Segal) and path-space `2`-Segal simplicial objects in an arbitrary category `C` with no ambient limit or pullback assumptions:

1. **Front-back inert squares (`IsSegal`, `IsTwoSegal`)**: `frontSubintervalMap` and `backSubintervalMap` form the commutative `(p, q)` Segal square `segalCommSq` over `finalVertexMap` and `initialVertexMap` (`X.δ 2, X.δ 0` over `X.δ 0, X.δ 1` at `(1, 1)`), defining `IsSegal` and, via `decalage` and `finalDecalage`, `IsTwoSegal`.
2. **One-step criteria, symmetries, canonical examples, and `SSet`**: `(0, q)` and `(p, 0)` squares are pullbacks, reducing `IsSegal` to `(p + 1, 1)` or `(1, q + 1)` squares; `IsSegal` and `IsTwoSegal` respect isomorphisms and `opFunctor`; constant objects and Čech nerves are `1`-Segal; in `SSet`, `IsSegal` matches `IsStrictSegal` and spine bijectivity, making `nerve D` `1`-Segal and pointwise `2`-coskeletal.
3. **Décalage criterion and strict separation in `SSet`**: `X` is `1`-Segal iff `(decalage C).obj X` (or `(finalDecalage C).obj X`) is `1`-Segal and the `(1, 1)` square of `X` is a pullback (`isSegal_tfae`, `IsSegal.isTwoSegal`), while `Δ[2]`, `Λ[2, 1]`, and `∂Δ[3]` strictly separate `1`-Segal and `2`-Segal simplicial sets.

**Main declarations**

- `CategoryTheory.SimplicialObject.frontSubintervalMap`, `backSubintervalMap`, `initialVertexMap`, `finalVertexMap`, `segalCommSq`, `isPullback_segal_one_one_iff`, `IsSegal`, `IsTwoSegal`, `isPullback_segal_zero_left`, `isPullback_segal_zero_right`, `isSegal_iff_forall_isPullback_succ_one`, `isSegal_iff_forall_isPullback_one_succ`, `IsSegal.of_iso`, `isSegal_opFunctor_obj_iff`, `IsTwoSegal.of_iso`, `isTwoSegal_opFunctor_obj_iff`, `isSegal_const`, `isSegal_cechNerve`, `isSegal_cechNerveTerminalFrom`, `isSegal_iff_decalage`, `isSegal_iff_finalDecalage`, `isSegal_tfae`, `IsSegal.isTwoSegal`
- `SSet.isSegal_iff_isStrictSegal`, `SSet.isSegal_iff_forall_bijective_spine`, `CategoryTheory.Nerve.instIsSegal`, `CategoryTheory.Nerve.isPointwiseRightKanExtensionTwo`, `SSet.isTwoSegal_and_not_isSegal_horn_two_one`, `SSet.not_isTwoSegal_boundary_three`

**Sources**: [Dyckerhoff & Kapranov 2019](https://doi.org/10.1007/978-3-030-27124-4), *Higher Segal Spaces*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Segal 1968](https://doi.org/10.1007/bf02684591), *Classifying spaces and spectral sequences*; [Segal 1974](https://doi.org/10.1016/0040-9383(74)90022-6), *Categories and cohomology theories*; [Gálvez-Carrillo, Kock & Tonks 2018](https://doi.org/10.1016/j.aim.2018.03.016), *Decomposition spaces, incidence algebras and Möbius inversion I: Basic theory*


### Skeletal simplicial objects and latching maps

`PaperLib.AlgebraicTopology.SimplicialObject.Skeletal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialObject/Skeletal.lean) · 33 public theorems · 24 definitions · 912 lines

Dual to Mathlib's `CategoryTheory.SimplicialObject.IsCoskeletal` and `TauCeti`'s matching maps (`TauCeti.AlgebraicTopology.SimplicialObject.Matching`), this module develops skeletal simplicial objects, Kan-extension permanence for skeleta and coskeleta, latching maps and latching cocones, the degree-one latching object, and low-dimensional skeletality and coskeletality rigidity.

**Main declarations**

- `CategoryTheory.SimplicialObject.Truncated.leftExtensionInclusion`, `CategoryTheory.SimplicialObject.IsSkeletal`: `X` as a left extension of its `n`-truncation and the `Prop`-valued `n`-skeletality class.
- `CategoryTheory.SimplicialObject.IsSkeletal.of_iso`, `CategoryTheory.SimplicialObject.IsCoskeletal.of_iso`, `CategoryTheory.SimplicialObject.Truncated.isPointwiseLeftKanExtensionOfIso`, `CategoryTheory.SimplicialObject.Truncated.isPointwiseRightKanExtensionOfIso`, `CategoryTheory.SimplicialObject.nonempty_isPointwiseLeftKanExtension_iff_of_iso`, `CategoryTheory.SimplicialObject.nonempty_isPointwiseRightKanExtension_iff_of_iso`: isomorphism invariance of skeletality, coskeletality, and their pointwise counterparts.
- `CategoryTheory.SimplicialObject.isSkeletal_iff_isIso`, `CategoryTheory.SimplicialObject.isoSkOfIsSkeletal`, `CategoryTheory.SimplicialObject.isSkeletal_sk_obj`, `CategoryTheory.SimplicialObject.isCoskeletal_cosk_obj`: counit characterization and skeleton / coskeleton idempotence under pointwise Kan extensions.
- `CategoryTheory.SimplicialObject.latchingMap`, `CategoryTheory.SimplicialObject.latchingCocone`, `CategoryTheory.SimplicialObject.isColimitLatchingCocone`: latching maps and colimit cocones.
- `CategoryTheory.SimplicialObject.latchingZeroTerminalObj`, `CategoryTheory.SimplicialObject.isTerminalLatchingZeroTerminalObj`, `CategoryTheory.SimplicialObject.latchingObjectZeroIso`, `CategoryTheory.SimplicialObject.isSplitMono_latchingMap_zero`, `CategoryTheory.SimplicialObject.isIso_latchingMap_zero_iff`: terminal object `([0]ᵒᵖ, σ₀ᵒᵖ)`, degree-one latching object, and split monomorphism structure of `X.latchingMap 0`.
- `CategoryTheory.SimplicialObject.isSkeletal_const_zero`, `CategoryTheory.SimplicialObject.isPointwiseLeftKanExtensionZeroOfIsSkeletal`, `CategoryTheory.SimplicialObject.isSkeletal_zero_iff_nonempty_isPointwiseLeftKanExtension`, `CategoryTheory.SimplicialObject.isSkeletal_zero_iff_forall_isIso_σ₀Iter`, `CategoryTheory.SimplicialObject.isSkeletal_zero_tfae`: `0`-skeletal rigidity and `List.TFAE`.
- `CategoryTheory.SimplicialObject.isCoskeletal_const_one`, `CategoryTheory.SimplicialObject.isCoskeletal_cechNerveTerminalFrom_zero`, `CategoryTheory.SimplicialObject.not_isCoskeletal_const_bool_zero`, `CategoryTheory.SimplicialObject.not_isSkeletal_cechNerveTerminalFrom_bool_zero`: low-dimensional coskeletality and separation witnesses on `Bool`.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*


