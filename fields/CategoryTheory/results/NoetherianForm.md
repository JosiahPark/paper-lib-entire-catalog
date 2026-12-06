# Noetherian Form

Area `PaperLib.CategoryTheory.NoetherianForm` of DeepMind's PaperLib: 9 modules, 601 public theorems, 136 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 89 | Noetherian Forms and Self-Dual Subgroup Forms |
| `BasicExt` | 56 | Noetherian Forms: Lattice Isomorphism, Modular Laws, Embeddings, and Relative Normality |
| `Consequences` | 75 | Fundamental Consequences of Noetherian Forms and Subquotients |
| `Defs` | 89 | Noetherian Forms: Axioms and Categorical Duality |
| `GroupForm` | 55 | The Noetherian Form of Groups and Subgroups |
| `HomomorphismInduction` | 7 | Noetherian Forms: Homomorphism Induction and Universal Isomorphism Theorems |
| `Models` | 60 | Concrete Models and Separating Witnesses for Noetherian Forms |
| `Subquotient` | 45 | Subquotient Morphisms and Exactness Calculus for Noetherian Forms |
| `Zigzag` | 125 | Noetherian Forms: Zigzags, Exact Squares, and Induced Morphisms |

### Noetherian Forms and Self-Dual Subgroup Forms

`PaperLib.CategoryTheory.NoetherianForm.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/NoetherianForm/Basic.lean) · 89 public theorems · 18 definitions · 905 lines

This module formalizes the foundational axioms of Goswami--Janelidze Noetherian forms, a self-dual axiomatic context for non-abelian group-like structures encompassing semi-abelian categories (such as groups, rings, loops, and Lie algebras) and Grandis exact categories.

**Main declarations**

- `CategoryTheory.SubgroupForm`: functorial assignment of bounded lattices and Galois connections `(dir f, inv f)` on a category `C`, together with `SubgroupForm.instLattice` and `SubgroupForm.instBoundedOrder`.
- `CategoryTheory.SubgroupForm.im`, `CategoryTheory.SubgroupForm.ker`, `CategoryTheory.SubgroupForm.IsZeroHom`, `CategoryTheory.SubgroupForm.IsTrivial`: images, kernels, zero morphisms, and trivial objects, with functoriality and characterization APIs.
- `CategoryTheory.SubgroupForm.IsNormal`, `CategoryTheory.SubgroupForm.IsConormal`, `CategoryTheory.SubgroupForm.IsEmbeddingOf`, `CategoryTheory.SubgroupForm.IsProjectionOf`, `CategoryTheory.SubgroupForm.IsEmbedding`, `CategoryTheory.SubgroupForm.IsProjection`, `CategoryTheory.SubgroupForm.Exact`: normality, conormality, universal embeddings and projections, exact pairs, and isomorphism invariance / uniqueness (`IsEmbeddingOf.iso`, `IsProjectionOf.iso`).
- `CategoryTheory.SubgroupForm.op`: functorial duality sending a subgroup form on `C` to the opposite category `Cᵒᵖ` with order-dual subgroup lattices and swapped `dir`/`inv`.
- `CategoryTheory.NoetherianForm`, `CategoryTheory.NoetherianForm.op`, `CategoryTheory.NoetherianForm.mkOfSomeFactorization`: the five self-dual axioms of a Noetherian form, strict self-duality on `Cᵒᵖ`, and a constructor deducing universal factorization from the existence of one factorization.

**Sources**: [Goswami & Janelidze 2019](https://doi.org/10.1016/j.aim.2019.04.019), *Duality in non-abelian algebra IV. Duality for groups and a universal isomorphism theorem*; [Mac Lane 1950](https://doi.org/10.1090/s0002-9904-1950-09427-0), *Duality for groups*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*


### Noetherian Forms: Lattice Isomorphism, Modular Laws, Embeddings, and Relative Normality

`PaperLib.CategoryTheory.NoetherianForm.BasicExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/NoetherianForm/BasicExt.lean) · 56 public theorems · 6 definitions · 650 lines

This module develops the foundational structural theorems of a noetherian form `F : 𝒳 ⥤ 𝒞` from the axioms in `PaperLib.CategoryTheory.NoetherianForm.Defs`:

1. **Lattice Isomorphism Theorem and Restricted Modular Law**:
- `CategoryTheory.Functor.fiberIntervalOrderIso`: order isomorphism `Set.Icc (F.ker f) ⊤ ≃o Set.Icc (⊥ : Fiber F H) (F.im f)` induced by `F.dirImage f` and `F.invImage f` (the Lattice Isomorphism Theorem).
- `CategoryTheory.Functor.dirImage_invImage_sup_of_isNormal`: dual Frobenius reciprocity `F.invImage f (F.dirImage f X ⊔ Y) = X ⊔ F.invImage f Y` when `F.IsNormal Y`.
- `CategoryTheory.Functor.restrictedModularLaw_left` & `CategoryTheory.Functor.restrictedModularLaw_right`: both self-dual halves of the Restricted Modular Law, proved directly and via `F.op` duality.
2. **Characterization of embeddings and projections**:
- `CategoryTheory.Functor.isEmbed_iff_ker_eq_bot`, `CategoryTheory.Functor.isEmbed_iff_dirImage_injective`, `CategoryTheory.Functor.isEmbed_iff_invImage_dirImage_eq`, `CategoryTheory.Functor.isEmbed_iff_invImage_surjective`, plus `IsEmbedAt` closure under isomorphisms and composition.
- Dual results for `IsProj` (`isProj_iff_im_eq_top`, `isProj_iff_dirImage_surjective`, `isProj_iff_invImage_injective`, `isProj_iff_dirImage_invImage_eq`), and Axiom (B) equivalences (`IsConormal.invImage_of_isEmbed`, `IsNormal.dirImage_of_isProj`).
- Canonical chosen embeddings and projections for conormal/normal subgroups (`embedObj`, `embed`, `projObj`, `proj`).
3. **Relative normality and Less Restricted Modular Law**:
- `CategoryTheory.Functor.IsRelNormal` ($X \trianglelefteq Y$): `X ≤ Y ∧ F.IsConormal Y ∧ F.IsNormal (F.invImage (F.embed hY) X)`.
- `CategoryTheory.Functor.IsRelNormal.inf_left`: meet of a relative normal pair with a conormal subgroup.
- `CategoryTheory.Functor.IsRelNormal.sup`: join of two relative normal pairs when `Y ◁ X ⊔ Y`.
- `CategoryTheory.Functor.lessRestrictedModularLaw_left` & `CategoryTheory.Functor.lessRestrictedModularLaw_right`: the Less Restricted Modular Law.

**Main declarations**

- `CategoryTheory.Functor.fiberIntervalOrderIso`, `CategoryTheory.Functor.restrictedModularLaw_left`, `CategoryTheory.Functor.restrictedModularLaw_right`.
- `CategoryTheory.Functor.isEmbed_iff_ker_eq_bot`, `CategoryTheory.Functor.isProj_iff_im_eq_top`, `CategoryTheory.Functor.IsConormal.invImage_of_isEmbed`, `CategoryTheory.Functor.IsNormal.dirImage_of_isProj`.
- `CategoryTheory.Functor.IsRelNormal`, `CategoryTheory.Functor.IsRelNormal.inf_left`, `CategoryTheory.Functor.IsRelNormal.sup`, `CategoryTheory.Functor.lessRestrictedModularLaw_left`, `CategoryTheory.Functor.lessRestrictedModularLaw_right`.

**Literature-linked results**

- *theorem, exact match* — Restricted Dedekind modular laws for normal and conormal fiber elements in a noetherian form. (4 declarations; Goswami & Janelidze 2019)

**Sources**: [Goswami & Janelidze 2019](https://doi.org/10.1016/j.aim.2019.04.019), *Duality in non-abelian algebra IV. Duality for groups and a universal isomorphism theorem*; [Mac Lane 1950](https://doi.org/10.1090/s0002-9904-1950-09427-0), *Duality for groups*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*


### Fundamental Consequences of Noetherian Forms and Subquotients

`PaperLib.CategoryTheory.NoetherianForm.Consequences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/NoetherianForm/Consequences.lean) · 75 public theorems · 10 definitions · 808 lines

This module develops the fundamental consequences of the five Goswami--Janelidze Noetherian form axioms (`CategoryTheory.NoetherianForm`), together with canonical chosen embeddings and projections, relative normality, and subquotients.

**Main declarations**

- `CategoryTheory.NoetherianForm.IsEmbeddingOf.mono`, `CategoryTheory.NoetherianForm.IsEmbedding.mono`, `CategoryTheory.NoetherianForm.IsProjectionOf.epi`, `CategoryTheory.NoetherianForm.IsProjection.epi`: embeddings are monomorphisms and projections are epimorphisms.
- `CategoryTheory.NoetherianForm.IsEmbeddingOf.im_eq`, `CategoryTheory.NoetherianForm.IsProjectionOf.ker_eq`, `CategoryTheory.NoetherianForm.IsEmbeddingOf.iso_unique`, `CategoryTheory.NoetherianForm.IsProjectionOf.iso_unique`, `CategoryTheory.NoetherianForm.factorization_iso_unique`: exact image of embeddings, exact kernel of projections, and uniqueness of the canonical comparison and factorization isomorphisms.
- `CategoryTheory.NoetherianForm.IsEmbeddingOf.ker_eq_bot`, `CategoryTheory.NoetherianForm.IsEmbedding.ker_eq_bot`, `CategoryTheory.NoetherianForm.IsProjectionOf.im_eq_top`, `CategoryTheory.NoetherianForm.IsProjection.im_eq_top`, `CategoryTheory.NoetherianForm.inv_dir_of_isEmbedding`, `CategoryTheory.NoetherianForm.dir_inv_of_isProjection`: trivial kernels of embeddings, full images of projections, and left/right inverse identities.
- `CategoryTheory.NoetherianForm.isEmbedding_iff_ker_eq_bot`, `CategoryTheory.NoetherianForm.isProjection_iff_im_eq_top`, `CategoryTheory.NoetherianForm.isEmbeddingOf_im_of_ker_eq_bot`, `CategoryTheory.NoetherianForm.isProjectionOf_ker_of_im_eq_top`, `CategoryTheory.NoetherianForm.isIso_iff_isEmbedding_and_isProjection`, `CategoryTheory.NoetherianForm.isIso_iff_ker_eq_bot_and_im_eq_top`, `CategoryTheory.NoetherianForm.IsEmbedding.comp`, `CategoryTheory.NoetherianForm.IsProjection.comp`: characterizations of embeddings, projections, and isomorphisms, and closure under composition.
- `CategoryTheory.NoetherianForm.embeddingOrderIso`, `CategoryTheory.NoetherianForm.projectionOrderIso`, `CategoryTheory.NoetherianForm.inv_sup_of_sup_le`, `CategoryTheory.NoetherianForm.dir_inf_of_le_inf`: interval order isomorphisms and bounded join/meet preservation along embeddings and projections.
- `CategoryTheory.NoetherianForm.isNormal_dir_of_isProjection`, `CategoryTheory.NoetherianForm.isConormal_inv_of_isEmbedding`: stability of normal subgroups under direct images along projections and of conormal subgroups under inverse images along embeddings.
- `CategoryTheory.NoetherianForm.restricted_modular_law_of_normal_conormal`, `CategoryTheory.NoetherianForm.restricted_modular_law_of_conormal_normal`: the restricted modular law `X ⊔ (Y ⊓ Z) = (X ⊔ Y) ⊓ Z` for `X ≤ Z`.
- `CategoryTheory.NoetherianForm.embObj`, `CategoryTheory.NoetherianForm.emb`, `CategoryTheory.NoetherianForm.projObj`, `CategoryTheory.NoetherianForm.proj`: canonical chosen embeddings and projections.
- `CategoryTheory.NoetherianForm.NormalTo`, `CategoryTheory.NoetherianForm.normalTo_iff_of_isEmbeddingOf`, `CategoryTheory.NoetherianForm.subquotient`, `CategoryTheory.NoetherianForm.subquotientProj`, `CategoryTheory.NoetherianForm.isTrivial_subquotient_iff`, `CategoryTheory.NoetherianForm.dir_emb_inv_subquotientProj_dir_subquotientProj_inv_emb`, `CategoryTheory.NoetherianForm.subquotientOrderIso`: relative normality, canonical subquotients, triviality criterion, and interval order isomorphism `[B, A] ≃o Sub (A / B)`.

**Literature-linked results**

- *theorem, exact match* — Embeddings are monomorphisms characterized by trivial kernel and projections are epimorphisms characterized by full image in any noetherian form. (3 declarations; Goswami & Janelidze 2019)

**Sources**: [Goswami & Janelidze 2019](https://doi.org/10.1016/j.aim.2019.04.019), *Duality in non-abelian algebra IV. Duality for groups and a universal isomorphism theorem*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Janelidze, Márki & Tholen 2002](https://doi.org/10.1016/s0022-4049(01)00103-7), *Semi-abelian categories*


### Noetherian Forms: Axioms and Categorical Duality

`PaperLib.CategoryTheory.NoetherianForm.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/NoetherianForm/Defs.lean) · 89 public theorems · 21 definitions · 967 lines

This module introduces the foundational axioms of a *noetherian form* (Goswami--Janelidze, *Duality in non-abelian algebra IV*, Adv. Math. 349, 2019; Dayaram--Goswami--Janelidze, *Isbell's subfactor projections in a noetherian form*, Adv. Stud. Euro-Tbil. Math. J. 17(3), 2024), expressed natively over Mathlib's `CategoryTheory.Functor.Fiber`:

1. **Forms (`IsAmnestic`, `SubRel`, fiber poset)**: a faithful amnestic functor `F : 𝒳 ⥤ 𝒞` whose fibers `Fiber F G` carry the partial order `X ≤ Y ↔ F.SubRel (𝟙 G) X Y` (existence of a vertical morphism in `Fiber F G`).
2. **Direct/inverse image Galois connections (`IsGaloisForm`)**: every morphism `f : G ⟶ H` in `𝒞` induces an adjoint pair `F.dirImage f ⊣ F.invImage f` characterizing `F.SubRel f`, functorially preserving composition and identities (`dirImage_comp`, `dirImage_id`, `invImage_comp`, `invImage_id`), together with kernels `F.ker f`, images `F.im f`, and normality/conormality (`F.IsNormal`, `F.IsConormal`).
3. **Bounded lattice fibers and modular reciprocity (`IsBoundedLatticeFibers`, `IsModularForm`)**: each fiber `Fiber F G` is a bounded lattice satisfying `invImage f (dirImage f X) = X ⊔ ker f` and `dirImage f (invImage f Y) = Y ⊓ im f`.
4. **Embeddings, projections, and noetherian forms (`IsEmbedAt`, `IsProjAt`, `IsNoetherianForm`)**: universal subgroup embeddings and quotient projections, the epi–mono factorization axiom, and closure of normal subgroups under finite joins and conormal subgroups under binary meets.
5. **Functorial duality**: the opposite functor `F.op : 𝒳ᵒᵖ ⥤ 𝒞ᵒᵖ` of any noetherian form is again a noetherian form, with fibers order-isomorphic to `(Fiber F G)ᵒᵈ` and `dirImage`/`invImage`, `ker`/`im`, `IsNormal`/`IsConormal`, and `IsEmbedAt`/`IsProjAt` interchanged.

**Main declarations**

- `CategoryTheory.Functor.IsAmnestic`, `CategoryTheory.Functor.SubRel`, `CategoryTheory.NoetherianForm.instPartialOrderFiber`: forms and fiber posets.
- `CategoryTheory.Functor.IsGaloisForm`, `CategoryTheory.Functor.dirImage`, `CategoryTheory.Functor.invImage`, `CategoryTheory.Functor.ker`, `CategoryTheory.Functor.im`, `CategoryTheory.Functor.IsNormal`, `CategoryTheory.Functor.IsConormal`.
- `CategoryTheory.Functor.IsBoundedLatticeFibers`, `CategoryTheory.Functor.IsModularForm`.
- `CategoryTheory.Functor.IsEmbedAt`, `CategoryTheory.Functor.IsProjAt`, `CategoryTheory.Functor.IsEmbed`, `CategoryTheory.Functor.IsProj`, `CategoryTheory.Functor.IsNoetherianForm`.
- `CategoryTheory.Functor.fiberOpOrderIso`, `CategoryTheory.Functor.instIsNoetherianFormOp`: functorial duality.

**Sources**: [Goswami & Janelidze 2019](https://doi.org/10.1016/j.aim.2019.04.019), *Duality in non-abelian algebra IV. Duality for groups and a universal isomorphism theorem*; [Mac Lane 1950](https://doi.org/10.1090/s0002-9904-1950-09427-0), *Duality for groups*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*


### The Noetherian Form of Groups and Subgroups

`PaperLib.CategoryTheory.NoetherianForm.GroupForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/NoetherianForm/GroupForm.lean) · 55 public theorems · 6 definitions · 829 lines

This module constructs the motivating concrete example of a noetherian form, given by the forgetful functor `grpFormFunctor : GrpSubgroupPair.{u} ⥤ GrpCat.{u}` from pairs `(G, H)` of a group `G` together with a subgroup `H ≤ G`:

1. **Category of group–subgroup pairs**: `GrpSubgroupPair.{u}` has objects `(G, H)` with `G : GrpCat.{u}` and `H : Subgroup G`, and morphisms `(G, H) ⟶ (K, L)` given by group homomorphisms `f : G ⟶ K` satisfying `Subgroup.map f.hom H ≤ L`. The forgetful functor `grpFormFunctor` is faithful and amnestic (`instFaithfulGrpForm`, `instIsAmnesticGrpForm`).
2. **Fiber identification**: each fiber `Functor.Fiber grpFormFunctor G` is canonically order- isomorphic to `Subgroup G` via `fiberOrderIso G`, identifying `SubRel f` with `Subgroup.map f.hom _ ≤ _`.
3. **Noetherian form structure**:
- Axiom (D) (`instIsGaloisFormGrpForm`): direct and inverse images correspond under `fiberOrderIso` to `Subgroup.map f.hom` and `Subgroup.comap f.hom`.
- Bounded lattice fibers (`instIsBoundedLatticeFibersGrpForm`) and Axiom (A) (`instIsModularFormGrpForm`): `Subgroup.comap_map_eq` and `Subgroup.map_comap_eq` realize the modular reciprocity identities `f⁻¹(f(X)) = X ⊔ ker f` and `f(f⁻¹(Y)) = Y ⊓ im f`.
- Kernels, images, normality, conormality, embeddings, projections, and relative normality: `ker f` corresponds to `f.hom.ker`, `im f` to `f.hom.range`, `IsNormal` to `Subgroup.Normal`, `IsConormal` holds for every subgroup, `IsEmbed` corresponds to injectivity, `IsProj` to surjectivity, and `IsRelNormal` to `Subgroup.IsNormalStep`.
- Axioms (F) and (B) (`instIsNoetherianFormGrpForm`): proved via the First Isomorphism Theorem (`QuotientGroup.quotientKerEquivRange`) and `Subgroup.sup_normal`.
4. **Duality and concrete non-abelian witnesses**: `grpFormFunctor.op` is automatically a noetherian form under standard Lean axioms, and `DihedralGroup 4` provides an explicit non-abelian witness with a non-normal subgroup `⟨sr 0⟩` that is relatively normal inside the Klein four-subgroup as well as a failure of full modularity in its fiber lattice.

**Main declarations**

- `CategoryTheory.NoetherianForm.GrpSubgroupPair`, `CategoryTheory.NoetherianForm.grpFormFunctor`, `CategoryTheory.NoetherianForm.fiberOrderIso`.
- `CategoryTheory.NoetherianForm.instIsGaloisFormGrpForm`, `CategoryTheory.NoetherianForm.instIsBoundedLatticeFibersGrpForm`, `CategoryTheory.NoetherianForm.instIsModularFormGrpForm`, `CategoryTheory.NoetherianForm.instIsNoetherianFormGrpForm`.
- `CategoryTheory.NoetherianForm.isNormal_grpFormFunctor_iff`, `CategoryTheory.NoetherianForm.isConormal_grpFormFunctor`, `CategoryTheory.NoetherianForm.isEmbed_grpFormFunctor_iff`, `CategoryTheory.NoetherianForm.isProj_grpFormFunctor_iff`, `CategoryTheory.NoetherianForm.isRelNormal_grpFormFunctor_iff`.
- `CategoryTheory.NoetherianForm.isNoetherianForm_grpFormFunctor_op`, `CategoryTheory.NoetherianForm.isRelNormal_dihedralFourRefl_klein`, `CategoryTheory.NoetherianForm.not_isNormal_dihedralFourReflFiber`, `CategoryTheory.NoetherianForm.dihedralFour_fiber_nonmodular`.

**Literature-linked results**

- *theorem, close match* — Verification that the forgetful functor from group-subgroup pairs (and its opposite) is a noetherian form, with dihedral-group separation of normality and conormality. (3 declarations; Goswami & Janelidze 2019)

**Sources**: [Goswami & Janelidze 2019](https://doi.org/10.1016/j.aim.2019.04.019), *Duality in non-abelian algebra IV. Duality for groups and a universal isomorphism theorem*; [Mac Lane 1950](https://doi.org/10.1090/s0002-9904-1950-09427-0), *Duality for groups*; [Janelidze, Márki & Tholen 2002](https://doi.org/10.1016/s0022-4049(01)00103-7), *Semi-abelian categories*


### Noetherian Forms: Homomorphism Induction and Universal Isomorphism Theorems

`PaperLib.CategoryTheory.NoetherianForm.HomomorphismInduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/NoetherianForm/HomomorphismInduction.lean) · 7 public theorems · 44 definitions · 1,479 lines

This module proves the **Homomorphism Induction Theorem** and **Universal Isomorphism Theorem** for zigzags in a noetherian form `F : 𝒳 ⥤ 𝒞`:

- `Zigzag.induces_unique`: every zigzag induces at most one morphism.
- `Zigzag.exists_induces_iff`, `Zigzag.homomorphismInduction`: `z : Zigzag 𝒞 G H` induces a (unique) morphism `φ : G ⟶ H` iff `chaseFwd F z ⊥ = ⊥` and `chaseBwd F z ⊤ = ⊤`, in which case `chaseFwd F z = F.dirImage φ` and `chaseBwd F z = F.invImage φ`.
- `Zigzag.inducesIso_unique`, `Zigzag.inducesIso_iff_chase_endpoints`, `Zigzag.exists_inducesIso_iff`, `Zigzag.universalIsomorphism`: `z` induces a (unique) isomorphism `e : G ≅ H` iff forward and backward chasing preserve both `⊥` and `⊤`.

**Public declarations** (extracted from source; the module docstring lists none)

`induces_unique`, `exists_induces_iff`, `homomorphismInduction`, `inducesIso_unique`, `inducesIso_iff_chase_endpoints`, `exists_inducesIso_iff`, `universalIsomorphism`

**Literature-linked results**

- *theorem, exact match* — Goswami-Janelidze homomorphism induction and universal isomorphism theorems characterizing when a morphism zigzag in a noetherian form induces a unique morphism or isomorphism via subobject chasing. (3 declarations; Goswami & Janelidze 2019)

**Sources**: [Goswami & Janelidze 2019](https://doi.org/10.1016/j.aim.2019.04.019), *Duality in non-abelian algebra IV. Duality for groups and a universal isomorphism theorem*; [Mac Lane 1950](https://doi.org/10.1090/s0002-9904-1950-09427-0), *Duality for groups*


### Concrete Models and Separating Witnesses for Noetherian Forms

`PaperLib.CategoryTheory.NoetherianForm.Models` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/NoetherianForm/Models.lean) · 60 public theorems · 8 definitions · 740 lines

This module constructs the canonical Goswami--Janelidze Noetherian forms (`CategoryTheory.NoetherianForm`) on the category of groups `GrpCat`, the category of left `R`-modules `ModuleCat R`, the category of additive commutative groups `AddCommGrpCat`, and the opposite category `(GrpCat)ᵒᵖ`, and exhibits the symmetric group `Equiv.Perm (Fin 3)` as a non-abelian separating witness distinguishing normality from conormality.

**Main declarations**

- `GrpCat.subgroupForm`, `GrpCat.noetherianForm`: the canonical subgroup form and Noetherian form on `GrpCat.{u}` via `Subgroup`, direct image `Subgroup.map`, and preimage `Subgroup.comap`.
- `GrpCat.noetherianForm_isConormal`, `GrpCat.noetherianForm_isNormal_iff`, `GrpCat.noetherianForm_normalTo_iff`, `GrpCat.noetherianForm_isTrivial_iff`, `GrpCat.noetherianForm_exact_iff`: concrete characterizations in `GrpCat`.
- `ModuleCat.subgroupForm`, `ModuleCat.noetherianForm`: the canonical subgroup form and Noetherian form on `ModuleCat.{v} R` for any unital associative ring `R`, with `ModuleCat.noetherianForm_isConormal`, `ModuleCat.noetherianForm_isNormal`, and `ModuleCat.noetherianForm_normalTo_iff`.
- `AddCommGrpCat.subgroupForm`, `AddCommGrpCat.noetherianForm`: the canonical subgroup form and Noetherian form on `AddCommGrpCat.{u}`.
- `GrpCat.opNoetherianForm`, `GrpCat.opNoetherianForm_isNormal`, `GrpCat.opNoetherianForm_isConormal_iff`: the dual Noetherian form on `(GrpCat.{u})ᵒᵖ`.
- `GrpCat.swap01Subgroup`, `GrpCat.isConormal_swap01Subgroup`, `GrpCat.not_isNormal_swap01Subgroup`, `GrpCat.op_isNormal_swap01Subgroup`, `GrpCat.op_not_isConormal_swap01Subgroup`: separating witness on `Equiv.Perm (Fin 3)`.

**Sources**: [Goswami & Janelidze 2019](https://doi.org/10.1016/j.aim.2019.04.019), *Duality in non-abelian algebra IV. Duality for groups and a universal isomorphism theorem*; [Janelidze, Márki & Tholen 2002](https://doi.org/10.1016/s0022-4049(01)00103-7), *Semi-abelian categories*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*


### Subquotient Morphisms and Exactness Calculus for Noetherian Forms

`PaperLib.CategoryTheory.NoetherianForm.Subquotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/NoetherianForm/Subquotient.lean) · 45 public theorems · 5 definitions · 664 lines

This module constructs induced morphisms between subquotients in a Goswami--Janelidze Noetherian form (`CategoryTheory.NoetherianForm`), establishes both their direct-image and inverse-image zigzag formulas, and characterizes images, kernels, zero morphisms, embeddings, projections, isomorphisms, and exactness of composable pairs of subquotient morphisms in terms of the ambient subgroup lattices.

**Main declarations**

- `CategoryTheory.NoetherianForm.embLift`, `CategoryTheory.NoetherianForm.embLift_comp_emb`, `CategoryTheory.NoetherianForm.embLift_unique`, `CategoryTheory.NoetherianForm.dir_embLift`, `CategoryTheory.NoetherianForm.inv_embLift`, `CategoryTheory.NoetherianForm.im_embLift`, `CategoryTheory.NoetherianForm.ker_embLift`, `CategoryTheory.NoetherianForm.embLift_id`, `CategoryTheory.NoetherianForm.embLift_comp`: intermediate morphism lifts between domains of chosen embeddings, with direct/inverse image formulas and functoriality.
- `CategoryTheory.NoetherianForm.subquotientMap`, `CategoryTheory.NoetherianForm.subquotientProj_comp_subquotientMap`, `CategoryTheory.NoetherianForm.subquotientMap_unique`, `CategoryTheory.NoetherianForm.dir_subquotientMap`, `CategoryTheory.NoetherianForm.inv_subquotientMap`, `CategoryTheory.NoetherianForm.subquotientMap_id`, `CategoryTheory.NoetherianForm.subquotientMap_comp`: induced morphisms between subquotients, direct-image and inverse-image zigzag formulas, and functoriality.
- `CategoryTheory.NoetherianForm.subquotientIncl`, `CategoryTheory.NoetherianForm.subquotientIncl_def`, `CategoryTheory.NoetherianForm.subquotientProj_comp_subquotientIncl`, `CategoryTheory.NoetherianForm.subquotientIncl_unique`, `CategoryTheory.NoetherianForm.dir_subquotientIncl`, `CategoryTheory.NoetherianForm.inv_subquotientIncl`, `CategoryTheory.NoetherianForm.subquotientIncl_refl`, `CategoryTheory.NoetherianForm.subquotientIncl_comp`, `CategoryTheory.NoetherianForm.subquotientIncl_comp_subquotientMap`, `CategoryTheory.NoetherianForm.subquotientMap_comp_subquotientIncl`: canonical comparison morphisms between subquotients of the same object (the identity specialization) and their composition laws.
- `CategoryTheory.NoetherianForm.im_subquotientMap`, `CategoryTheory.NoetherianForm.ker_subquotientMap`, `CategoryTheory.NoetherianForm.im_subquotientIncl`, `CategoryTheory.NoetherianForm.ker_subquotientIncl`, `CategoryTheory.NoetherianForm.isZeroHom_subquotientMap_iff`, `CategoryTheory.NoetherianForm.isZeroHom_subquotientIncl_iff`, `CategoryTheory.NoetherianForm.isProjection_subquotientMap_iff`, `CategoryTheory.NoetherianForm.isEmbedding_subquotientMap_iff`, `CategoryTheory.NoetherianForm.isIso_subquotientMap_iff`, `CategoryTheory.NoetherianForm.isProjection_subquotientIncl_iff`, `CategoryTheory.NoetherianForm.isEmbedding_subquotientIncl_iff`, `CategoryTheory.NoetherianForm.isIso_subquotientIncl_iff`, `CategoryTheory.NoetherianForm.subquotientIso`, `CategoryTheory.NoetherianForm.subquotientInclIso`: lattice criteria for images, kernels, zero morphisms, projections, embeddings, and isomorphisms of induced subquotient morphisms.
- `CategoryTheory.NoetherianForm.exact_subquotientMap_iff`, `CategoryTheory.NoetherianForm.exact_subquotientMap_subquotientIncl_iff`, `CategoryTheory.NoetherianForm.exact_subquotientIncl_subquotientMap_iff`, `CategoryTheory.NoetherianForm.exact_subquotientIncl_iff`: exactness criteria for composable pairs of induced subquotient morphisms.

**Literature-linked results**

- *theorem, close match* — Lattice criteria for isomorphism and exactness of induced subquotient morphisms in a noetherian form. (2 declarations; Goswami & Janelidze 2019)

**Sources**: [Goswami & Janelidze 2019](https://doi.org/10.1016/j.aim.2019.04.019), *Duality in non-abelian algebra IV. Duality for groups and a universal isomorphism theorem*; [Mac Lane 1950](https://doi.org/10.1090/s0002-9904-1950-09427-0), *Duality for groups*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*


### Noetherian Forms: Zigzags, Exact Squares, and Induced Morphisms

`PaperLib.CategoryTheory.NoetherianForm.Zigzag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/NoetherianForm/Zigzag.lean) · 125 public theorems · 18 definitions · 996 lines

Zigzags, exact pullback/pushout squares, and zigzag equivalence in a noetherian form `F : 𝒳 ⥤ 𝒞` (extending `PaperLib.CategoryTheory.NoetherianForm.Defs` and `PaperLib.CategoryTheory.NoetherianForm.BasicExt`):

1. **Zigzags (`Zigzag`)**: forward/backward paths (`append`, `reverse`, `opRev`) and subobject chasing (`chaseFwd`, `chaseBwd`).
2. **Exact squares (`PullbackEmbedSquare`, `PushoutProjSquare`)**: duality, existence, universal properties, pasting, isomorphism squares, and Frobenius/Beck--Chevalley reciprocity.
3. **Zigzag equivalence & induced morphisms (`Zigzag.Equiv`, `Zigzag.Induces`, `Zigzag.InducesIso`)**: equivalence steps, chasing invariance, and induced morphisms/isos.

**Main declarations**

- `CategoryTheory.Functor.Zigzag`, `CategoryTheory.Functor.Zigzag.chaseFwd`, `CategoryTheory.Functor.Zigzag.chaseBwd`, `CategoryTheory.Functor.Zigzag.EquivStep`, `CategoryTheory.Functor.Zigzag.Equiv`, `CategoryTheory.Functor.Zigzag.Induces`, `CategoryTheory.Functor.Zigzag.InducesIso`.
- `CategoryTheory.Functor.PullbackEmbedSquare`, `CategoryTheory.Functor.PushoutProjSquare`, `CategoryTheory.Functor.exists_pullbackEmbedSquare`, `CategoryTheory.Functor.exists_pushoutProjSquare`, `CategoryTheory.Functor.dirImage_inf_invImage_of_isEmbed`, `CategoryTheory.Functor.invImage_sup_dirImage_of_isProj`, `CategoryTheory.Functor.PullbackEmbedSquare.dirImage_invImage_eq`, `CategoryTheory.Functor.PushoutProjSquare.invImage_dirImage_eq`.

**Literature-linked results**

- *theorem, exact match* — Existence and Beck-Chevalley / Frobenius direct-inverse image reciprocity for exact squares in a noetherian form. (3 declarations; Goswami & Janelidze 2019)

**Sources**: [Goswami & Janelidze 2019](https://doi.org/10.1016/j.aim.2019.04.019), *Duality in non-abelian algebra IV. Duality for groups and a universal isomorphism theorem*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*


