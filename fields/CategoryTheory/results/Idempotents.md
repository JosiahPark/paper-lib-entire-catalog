# Idempotents

Area `PaperLib.CategoryTheory.Idempotents` of DeepMind's PaperLib: 6 modules, 349 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AInfContractionSplitInterop/ContractionIdempotentBridge` | 51 | A-Infinity Cohomology Contraction Idempotent and Direct-Summand Splitting Bridge |
| `CosimplicialDoldKanShiftInterop/CosimplicialShiftBridge` | 38 | Cosimplicial Dold–Kan, Cochain-to-Chain Shift, and Linear Dual Bridge |
| `GenChuLatticeAdjointInterop/ChuAdjointBridge` | 69 | Generalised Chu Embeddings, Self-Dual Transpose Involution, and Dedekind–MacNeille Adjoints |
| `Lifting` | 41 | Conservative Reflection, Equivalence Lifting, and Karoubi Universal Splittings |
| `Restriction` | 91 | Cockett–Lack Restriction Categories, Meet-Semilattices, and Partial Functions |
| `SplitFamily` | 59 | Split Idempotent Families and Biproduct Decompositions |

### A-Infinity Cohomology Contraction Idempotent and Direct-Summand Splitting Bridge

`PaperLib.CategoryTheory.Idempotents.AInfContractionSplitInterop.ContractionIdempotentBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Idempotents/AInfContractionSplitInterop/ContractionIdempotentBridge.lean) · 51 public theorems · 18 definitions · 999 lines

This module bridges the linear special contraction calculus and homological transfer of `TauCeti.AInfinityCategory` with idempotent splittings, Karoubi envelopes, and direct-summand decompositions in `ModuleCat` and `CategoryTheory.Idempotents.Karoubi`.

**Main declarations**

- **General contraction idempotents and Karoubi splittings**: `contractionProjIdem`, `contractionComplIdem`, `contractionComplIdem_eq_homotopy_comm`, `contractionProjIdem_comm_differential`, `contractionKaroubiObj`, and `contractionKaroubiIso`.
- **Cohomology contraction idempotents**: `cohomologyContraction_projIncl_idempotent`, `cohomologyContraction_projIncl_isIdempotentElem`, `cohomologyContraction_proj_comp_incl`, `cohomologyContraction_complIdem_eq`, and `cohomologyContractionKaroubiIso`.
- **Hom-module extraction and direct-summand splitting**: `homInclMap`, `homProjMap`, `homHomotopyMap`, `homContractionOfIsHomCompatible`, `homDirectSummandEquiv`, `isHomCompatible_directSummand_retract`, and `cohomologyContraction_homDirectSummand_retract`.
- **Zero-differential collapse and DG category sharpness witnesses**: `cohomologyContraction_zeroDiff_id_simp`, `cohomologyContraction_zeroDiff_apply_simp`, `cohomologyContraction_zeroDiff_homotopy_eq_zero`, `cohomologyContraction_zeroDiff_hom_id_simp`, `isMinimal_iff_cohomologyContraction_incl_comp_proj_eq_id`, `formalDGCategory_contraction_witness`, and `exists_nonzeroDiff_cohomologyContraction_projIncl_ne_id`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Crainic 2004](https://doi.org/10.48550/arxiv.math/0403266), *On the perturbation lemma, and deformations*; [Borceux & Dejean 1986](https://openalex.org/W2238416065), *Cauchy completion in category theory*


### Cosimplicial Dold–Kan, Cochain-to-Chain Shift, and Linear Dual Bridge

`PaperLib.CategoryTheory.Idempotents.CosimplicialDoldKanShiftInterop.CosimplicialShiftBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Idempotents/CosimplicialDoldKanShiftInterop/CosimplicialShiftBridge.lean) · 38 public theorems · 19 definitions · 1,408 lines

This module bridges the cosimplicial Dold–Kan correspondence (`PaperLib.AlgebraicTopology.SimplicialSet.DoldKan.Cosimplicial`), the homological cochain-to-chain shift functor `PaperLib.CategoryTheory.cochainToChainShift` (`PaperLib.AlgebraicTopology.SimplicialSet.DoldKan.CochainShift`), the linear-Yoneda dual of simplicial chain complexes (`TauCeti.Algebra.Homology.LinearYoneda`), and cohomological Mayer–Vietoris and excision (`TauCeti.AlgebraicTopology.Cohomology.MayerVietoris.Basic`, `TauCeti.AlgebraicTopology.Cohomology.Relative`).

**Main declarations**

- `AlgebraicTopology.SSetExcisionMVInterop.shiftedCosimplicialN`, `AlgebraicTopology.SSetExcisionMVInterop.cosimplicialN_cochainShift_naturalIso`: natural isomorphism identifying the `q`-th homology of `(cochainToChainShift n).obj (cosimplicialN.obj X)` with degree `n - q` cohomology of `(alternatingCofaceMapComplex A).obj X` for `0 < q ≤ n`, plus the truncated degree-`0` extension and higher-degree vanishing.
- `AlgebraicTopology.SSetExcisionMVInterop.linearYonedaSimplicialToCosimplicial`, `AlgebraicTopology.SSetExcisionMVInterop.linearYonedaSSetCosimplicial`, `AlgebraicTopology.SSetExcisionMVInterop.cochainComplexLinearYonedaIso`, `AlgebraicTopology.SSetExcisionMVInterop.cosimplicialNLinearYonedaIso`: cosimplicial functor computing linear duals of simplicial objects and simplicial sets, naturally comparing its alternating coface and normalized Dold–Kan cochains with `ChainComplex.linearYonedaObj`.
- `AlgebraicTopology.SSetExcisionMVInterop.linearDual_mayerVietoris_cosimplicialExact`: for any pushout square of simplicial sets with monomorphic top map, the dual Mayer–Vietoris short complex in `CosimplicialObject (ModuleCat k)` is short exact (and remains short exact under both `cosimplicialN` and `alternatingCofaceMapComplex`).
- `AlgebraicTopology.SSetExcisionMVInterop.cochainToChainShift_shortComplex_exact`: `PaperLib.CategoryTheory.cochainToChainShift n` preserves exactness and short exactness of short complexes of cochain complexes unconditionally.
- `AlgebraicTopology.SSetExcisionMVInterop.cosimplicialAlternating_excisionPullback`: the alternating coface complex of the dual cosimplicial Mayer–Vietoris square of a cover `A ⊔ B = ⊤` is a pullback square in `CochainComplex (ModuleCat k) ℕ`, accompanied by `isIso_cochainComplexMap_excisionMap` identifying the relative cochain kernels.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Dold 1958](https://doi.org/10.2307/1970043), *Homology of Symmetric Products and Other Functors of Complexes*


### Generalised Chu Embeddings, Self-Dual Transpose Involution, and Dedekind–MacNeille Adjoints

`PaperLib.CategoryTheory.Idempotents.GenChuLatticeAdjointInterop.ChuAdjointBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Idempotents/GenChuLatticeAdjointInterop/ChuAdjointBridge.lean) · 69 public theorems · 9 definitions · 812 lines

This module bridges Barr's Chu category `PaperLib.CategoryTheory.Chu` (`PaperLib.CategoryTheory.Enriched.Chu.Basic`) with the generalised Chu category `PaperLib.CategoryTheory.GenChu` (`PaperLib.CategoryTheory.Enriched.Chu.Generalised`), complete-lattice adjoint reconstruction (`Order.existsUnique_galoisConnection_right_of_isLUB` in `PaperLib.Order.CompleteLattice.Adjoint`), and clarified formal contexts (`PaperLib.CategoryTheory.Enriched.ChuContextBridge`).

**Main results**

- All declarations live in `PaperLib.CategoryTheory.ChuConceptAdjointInterop`:
- `chuToGenChu`, `chuToGenChuId`, `barrChu_embedsIn_genChu_functor`: faithful comparison functor `Chu C γ ⥤ GenChu C Γ` induced by any morphism `p : γ ⟶ Γ.obj b`, yielding a full categorical embedding (`Functor.IsEmbedding`, `Functor.IsInjectiveOnArrows`) whenever `Mono p`, a full representation (`Functor.IsRepresentation`) when `IsIso p` and `Subsingleton (b ⟶ b)`, and intertwining compatibility with `Chu.mapTarget`, `GenChu.mapEndo`, `Chu.mapFunctor`, and `GenChu.mapFunctor`.
- `genChu_comp_id_associative_simp`: `@[simp, grind =]` algebra for `GenChu.id` and `GenChu.comp` (left/right identity laws, associativity, and component projections).
- `chuTranspose`, `genChuTranspose`, `genChuTransposeHom`, `genChu_selfDualTranspose_involution_simp`: the contravariant self-dual transpose functor on `Chu C γ` and involution on `GenChu C Γ` (covariant/contravariant on base-isomorphic morphisms), compatible with `chuToGenChu` and `Concept.swapEquiv`.
- `dedekindMacNeilleChu`, `existsUnique_dedekindMacNeilleChuHom_of_isLUB`: characterization of Galois connections between preorders as Chu morphisms between `(P, P, ≤)` Dedekind–MacNeille Chu spaces, unique lifting of supremum-preserving maps via `Order.existsUnique_galoisConnection_right_of_isLUB`, and positive/negative clarification witnesses on partial orders (`Fin 3`, `ℕ`, and a non-antisymmetric `Fin 2` preorder).

**Sources**: [Barr 1979](https://doi.org/10.1007/bfb0064579), **-Autonomous Categories*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Conservative Reflection, Equivalence Lifting, and Karoubi Universal Splittings

`PaperLib.CategoryTheory.Idempotents.Lifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Idempotents/Lifting.lean) · 41 public theorems · 14 definitions · 691 lines

This module formalizes conservative isomorphism reflection, lifting and invariance of isomorphisms and retracts across equivalences of categories (together with concrete positive and negative retract witnesses on `ModuleCat ℚ`), restriction of ring isomorphisms to Peirce corner semirings, and the universal splitting, endomorphism corner ring isomorphism, and finite complete orthogonal biproduct decomposition in the Karoubi envelope `Karoubi C`.

**Main declarations**

- `CategoryTheory.isoOfConservativeFunctor`: lifts an isomorphism $F(X) \cong F(Y)$ along a conservative functor $F$ and morphism $f : X \to Y$ with $F(f) = e$.
- `CategoryTheory.liftIsoViaEquivalence`: lifts an isomorphism $E(X) \cong M$ across an equivalence $E : \mathcal{C} \simeq \mathcal{D}$ to $X \cong E^{-1}(M)$.
- `CategoryTheory.Equivalence.retractOfFunctorObj`, `CategoryTheory.Equivalence.retractOfInverseObj`, `CategoryTheory.Equivalence.nonempty_retract_inverse_iff`, `CategoryTheory.Equivalence.nonempty_retract_functor_iff`: transport and invariance of retracts across categorical equivalences, accompanied by `CategoryTheory.nonempty_retract_moduleRat_biprod` and `CategoryTheory.not_nonempty_retract_moduleRat_zero`.
- `IsIdempotentElem.cornerRingEquiv`: restricts a ring isomorphism $R \simeq+* S$ to Peirce corners $e R e \simeq+* \varphi(e) S \varphi(e)$.
- `CategoryTheory.Idempotents.Karoubi.ofEnd`, `CategoryTheory.Idempotents.Karoubi.ofEndIncl`, `CategoryTheory.Idempotents.Karoubi.ofEndProj`, `CategoryTheory.Idempotents.Karoubi.ofEndRetract`: formal direct factor $(X, e) \in \mathrm{Kar}(\mathcal{C})$ of an idempotent endomorphism $e \in \mathrm{End}_{\mathcal{C}}(X)$ and its canonical retract splitting in $\iota_{\mathcal{C}}(X)$.
- `CategoryTheory.Idempotents.toKaroubiEndRingEquiv`, `CategoryTheory.Idempotents.Karoubi.endRingEquivCorner`: ring isomorphisms $\mathrm{End}_{\mathcal{C}}(X) \simeq+* \mathrm{End}_{\mathrm{Kar}(\mathcal{C})}(\iota_{\mathcal{C}}(X))$ and $\mathrm{End}_{\mathrm{Kar}(\mathcal{C})}(P) \simeq+* p\,\mathrm{End}_{\mathcal{C}}(X)\,p$.
- `CategoryTheory.Idempotents.Karoubi.completeOrthogonalBicone`, `CategoryTheory.Idempotents.Karoubi.completeOrthogonalIsBilimit`, `CategoryTheory.Idempotents.Karoubi.hasBiproduct_ofEnd`, `CategoryTheory.Idempotents.Karoubi.toKaroubiObjBiproductIso`: bilimit bicone and canonical biproduct decomposition $\iota_{\mathcal{C}}(X) \cong \bigoplus_{i \in J} (X, e_i)$ in `Karoubi C` for a complete orthogonal idempotent family.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Borceux & Dejean 1986](https://openalex.org/W2238416065), *Cauchy completion in category theory*; [Balmer & Schlichting 2001](https://doi.org/10.1006/jabr.2000.8529), *Idempotent Completion of Triangulated Categories*


### Cockett–Lack Restriction Categories, Meet-Semilattices, and Partial Functions

`PaperLib.CategoryTheory.Idempotents.Restriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Idempotents/Restriction.lean) · 91 public theorems · 13 definitions · 885 lines

This module formalizes Cockett and Lack's axioms (R.1)–(R.4) for a restriction category (`CategoryTheory.RestrictionCategory`), total morphisms (`CategoryTheory.RestrictionCategory.IsTotal`), restriction idempotents (`CategoryTheory.RestrictionCategory.IsRestrictionIdempotent`) and their associated objects in the Karoubi envelope (`CategoryTheory.RestrictionCategory.IsRestrictionIdempotent.toKaroubiObj`), the bundled commutative idempotent monoid and bounded meet-semilattice $\mathcal{O}(X)$ of restriction idempotents (`CategoryTheory.RestrictionCategory.RestrictionIdempotent`), restriction functors (`CategoryTheory.Functor.IsRestriction`) and their induced semilattice/monoid homomorphisms (`CategoryTheory.Functor.mapRestrictionIdempotent`), product restriction categories, and the canonical concrete restriction structure on Mathlib's category `PartialFun` of types and partial functions together with explicit positive and negative non-tautology witnesses on `PartialFun.of Bool`.

**Main declarations**

- `CategoryTheory.RestrictionCategory`: Cockett–Lack restriction category typeclass
- `CategoryTheory.RestrictionCategory.IsTotal`: total morphisms satisfying `res f = 𝟙 X`
- `CategoryTheory.RestrictionCategory.IsRestrictionIdempotent`: predicate `res e = e`
- `CategoryTheory.RestrictionCategory.IsRestrictionIdempotent.toKaroubiObj`: object in `Idempotents.Karoubi C` attached to a restriction idempotent
- `CategoryTheory.RestrictionCategory.RestrictionIdempotent`: bundled carrier $\mathcal{O}(X)$ equipped with `CommMonoid`, `SemilatticeInf`, and `OrderTop` structures
- `CategoryTheory.RestrictionCategory.resIdempotent`: bundled restriction operator sending `f : X ⟶ Y` to its domain element in `RestrictionIdempotent X`
- `CategoryTheory.Functor.IsRestriction`: `Prop`-valued mixin class for restriction functors
- `CategoryTheory.Functor.mapRestrictionIdempotent`: induced monoid and meet-semilattice map `RestrictionIdempotent X →* RestrictionIdempotent (F.obj X)`
- `CategoryTheory.RestrictionCategory.prod`: product restriction category instance on `C × D`
- `CategoryTheory.RestrictionCategory.partialFun`: restriction category instance on `PartialFun`
- `CategoryTheory.RestrictionCategory.onlyTrue`: nontrivial restriction idempotent on `PartialFun.of Bool` that is not total
- `CategoryTheory.RestrictionCategory.swapBool`: total automorphism on `PartialFun.of Bool` that is not a restriction idempotent

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Cockett & Lack 2002](https://doi.org/10.1016/s0304-3975(00)00382-0), *Restriction categories I: categories of partial maps*


### Split Idempotent Families and Biproduct Decompositions

`PaperLib.CategoryTheory.Idempotents.SplitFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Idempotents/SplitFamily.lean) · 59 public theorems · 14 definitions · 843 lines

This module develops the categorical splitting theory of indexed idempotent endomorphism families on top of `Mathlib`, `TauCeti`, and `PaperLib.CategoryTheory.Idempotents.Lifting`. In a preadditive category, we extend `TauCeti`'s endomorphism ring isomorphism `CategoryTheory.Iso.endRingEquiv` with reflexivity, symmetry, transitivity, and multiplicative-coercion simp lemmas, pull back orthogonal and complete orthogonal idempotent families along ring isomorphisms `End E ≃+* R`, and form disjoint-union orthogonal idempotent families in product semirings. For an arbitrary category `C`, we define `SplitIdempotentFamily` together with summand retracts, the canonical Karoubi comparison isomorphism `SplitIdempotentFamily.toKaroubiSummandIso`, and existence in idempotent-complete categories; in preadditive categories, we identify summand endomorphism rings with Peirce corners via `SplitIdempotentFamily.summandEndRingEquivCorner` (bridged directly to `CategoryTheory.Idempotents.Karoubi.endRingEquivCorner` and matching `IsIdempotentElem.endRingEquivCorner`), split pairwise sums via `TauCeti.exists_split_add_of_comp_eq_zero`, and assemble finite complete orthogonal splittings into bilimit bicones and canonical biproduct isomorphisms `E ≅ ⨁ S.summand`.

**Main definitions**

- `OrthogonalIdempotents.prodFamily`: disjoint-union idempotent family $c_1 \boxplus c_2$ on $J_1 \oplus J_2 \to R_1 \times R_2$.
- `CategoryTheory.SplitIdempotentFamily`: categorical splitting $(S_i, \iota_i, \pi_i)_{i \in J}$ of an endomorphism family $e : J \to \mathrm{End}_C(E)$.
- `CategoryTheory.SplitIdempotentFamily.retract`, `CategoryTheory.SplitIdempotentFamily.toKaroubiSummandIso`: summand retracts and canonical Karoubi envelope comparison isomorphisms $\iota_C(S_i) \cong (E, e_i)$.
- `CompleteOrthogonalIdempotents.pullbackEndFamily`: pullback of an indexed family along a ring isomorphism `End E ≃+* R`.
- `CategoryTheory.biproductProjector`, `CategoryTheory.SplitIdempotentFamily.ofBiproduct`: coordinate projectors of a biproduct and their canonical splitting.
- `CategoryTheory.SplitIdempotentFamily.summandEndRingEquivCorner`, `CategoryTheory.SplitIdempotentFamily.endRingEquivCorner`: Karoubi-bridged Peirce corner ring isomorphisms $\mathrm{End}_C(S_i) \simeq+* e_i\,\mathrm{End}_C(E)\,e_i$.
- `CategoryTheory.SplitIdempotentFamily.bicone`, `CategoryTheory.SplitIdempotentFamily.isBilimit`, `CategoryTheory.SplitIdempotentFamily.biproductIso`: associated bicone, bilimit certificate, and canonical biproduct isomorphism $E \cong \bigoplus S_i$.

**Main results**

- `CategoryTheory.Iso.endRingEquiv_refl`, `CategoryTheory.Iso.endRingEquiv_symm`, `CategoryTheory.Iso.endRingEquiv_trans`, `CategoryTheory.Iso.endRingEquiv_toMulEquiv`: functoriality and multiplicative compatibility of `CategoryTheory.Iso.endRingEquiv`.
- `CompleteOrthogonalIdempotents.orthogonalIdempotents_pullbackEndFamily`, `CompleteOrthogonalIdempotents.completeOrthogonalIdempotents_pullbackEndFamily`, `OrthogonalIdempotents.isIdempotentElem_add`, `OrthogonalIdempotents.prod`, `CompleteOrthogonalIdempotents.prod`: preservation of orthogonal and complete orthogonal idempotent families under pullback, pairwise disjoint sums, and product semirings.
- `CategoryTheory.IsIdempotentComplete.exists_splitIdempotentFamily`: existence of a splitting for any family of idempotent endomorphisms in an idempotent-complete category.
- `CategoryTheory.SplitIdempotentFamily.exists_split_add`, `CategoryTheory.SplitIdempotentFamily.hasBiproduct`: canonical binary biproduct splittings of pairwise sums and existence of finite biproducts of summands.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Borceux & Dejean 1986](https://openalex.org/W2238416065), *Cauchy completion in category theory*; [Balmer & Schlichting 2001](https://doi.org/10.1006/jabr.2000.8529), *Idempotent Completion of Triangulated Categories*


