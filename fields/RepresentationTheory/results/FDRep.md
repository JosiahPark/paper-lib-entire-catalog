# FD Rep

Area `PaperLib.RepresentationTheory.FDRep` of DeepMind's PaperLib: 7 modules, 371 public theorems, 110 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Closed` | 69 | Monoidal Closure, Internal Hom, and Full-Subcategory Realization for `FDRep` |
| `Determinant` | 45 | Determinant Characters, Unimodularity, and Functorial Exterior Powers in `FDRep` |
| `Frobenius` | 31 | Krull--Schmidt Structure, Frobenius Exactness, and Stable Triangulation of `FDRep` |
| `HopfModFDRepFundInterop/FundamentalBridge` | 55 | Fundamental Interoperability Bridge between `FiniteHopfModuleCat` and `FDRep` |
| `McKayGraph` | 100 | McKay Multiplicity, Adjacency Matrices, and Undirected McKay Graphs |
| `SchurWeylTannakianDual/SchurWeylSymmetrizer` | 28 | Coordinate-Free Schur–Weyl Duality, Young Symmetrizers, and Tannakian Recovery |
| `Semisimple` | 43 | Maschke Finite Semisimplicity, Fusion Structure, and Pseudo-Unitarity of `FDRep k G` |

### Monoidal Closure, Internal Hom, and Full-Subcategory Realization for `FDRep`

`PaperLib.RepresentationTheory.FDRep.Closed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FDRep/Closed.lean) · 69 public theorems · 14 definitions · 871 lines

For a field `k` and a group `G`, the underlying category `FGModuleCat k` of finite-dimensional `k`-vector spaces is monoidal closed, so `FDRep k G = Action (FGModuleCat k) G` inherits a canonical `MonoidalClosed` structure from `PaperLib.RepresentationTheory.Action.Closed` via the conjugation `G`-action on `V.V ⟶[FGModuleCat k] W.V`.

**Main definitions**

- `Rep.isFG`, `Rep.FGSubcategory`: object property of module-finiteness on `Rep.{w} R G` and its full subcategory `Rep.FGSubcategory R G`.
- `FDRep.ihomLinearEquiv`, `FDRep.ihomIsoOfLinHom`: `k`-linear equivalence `(V ⟶[FDRep k G] W) ≃ₗ[k] (V →ₗ[k] W)` and canonical isomorphism `(V ⟶[FDRep k G] W) ≅ FDRep.of (Representation.linHom V.ρ W.ρ)`.
- `FDRep.dualTensorIsoIhom`, `FDRep.leftDualTensorIsoIhom`, `FDRep.rightDualIsoIhomUnit`: canonical contraction isomorphisms `Vᘁ ⊗ W ≅ (V ⟶[FDRep k G] W)` and `(ᘁV) ⊗ W ≅ (V ⟶[FDRep k G] W)`, and internal-dual isomorphism `Vᘁ ≅ (V ⟶[FDRep k G] 𝟙_ (FDRep k G))`.
- `FDRep.homLinearEquivTensorUnitToIhom`, `FDRep.homLinearEquivInvariantsIhom`: canonical `k`-linear equivalences `(V ⟶ W) ≃ₗ[k] (𝟙_ (FDRep k G) ⟶ (V ⟶[FDRep k G] W))` and `(V ⟶ W) ≃ₗ[k] Representation.invariants (V ⟶[FDRep k G] W).ρ`.
- `FDRep.instMonoidalForget₂FGModuleCat`, `FDRep.forget₂IhomIso`, `FDRep.actionResIhomIso`: monoidal structure on `forget₂ (FDRep R G) (FGModuleCat R)` and preservation isomorphisms for internal `Hom` along `forget₂ (FDRep k G) (FGModuleCat k)` and `Action.res (FGModuleCat k) φ`.
- `FDRep.toRepFGSubcategory`, `FDRep.fromRepFGSubcategory`, `FDRep.equivRepFGSubcategory`: `R`-linear lift of `forget₂ (FDRep R G) (Rep R G)` and `R`-linear equivalence `FDRep R G ≌ Rep.FGSubcategory R G` over any commutative ring `R` and monoid `G`.

**Main results**

- `Rep.isFG_iff`, `Rep.instIsClosedUnderIsomorphismsIsFG`, `Rep.instContainsZeroIsFG`, `Rep.instIsClosedUnderBinaryProductsIsFG`, `Rep.instIsMonoidalIsFG`, `Rep.instIsMonoidalClosedIsFG`, `Rep.isFG_trivial_rat_intUnits`, `Rep.not_isFG_trivial_rat_intUnits_finsupp`, `Rep.exists_nontrivial_isFG`, `Rep.exists_nontrivial_not_isFG`: closure properties of `Rep.isFG` and nontrivial separation witnesses.
- `FGModuleCat.ihom_ev_tmul`, `FGModuleCat.ihom_coev_apply`, `FDRep.ihom_ev_tmul`, `FDRep.ihom_coev_apply`, `FDRep.ihom_ρ_apply_hom`: pointwise conjugation action and evaluation / coevaluation formulas for internal `Hom`.
- `ModuleCat.finrank_hom_of_finiteDimensional`, `FDRep.finrank_ihom`, `FDRep.char_ihom`: dimension and trace-character formulas for `(V ⟶[FDRep k G] W)`.
- `FDRep.forget₂_ihomComparison_app`, `FDRep.instIsIsoForget₂IhomComparison`, `FDRep.forget₂IhomIso_naturality_right`, `FDRep.actionResIhomIso_naturality_right`, `FDRep.actionResIhomIso_naturality_left`: naturality and invertibility of internal-`Hom` comparisons for `forget₂` and `Action.res`.
- `FDRep.equivRepFGSubcategory_functor_comp_ι`: factorization of `forget₂ (FDRep R G) (Rep R G)` through `Rep.FGSubcategory R G`.

**Literature-linked results**

- *theorem, exact match* — Finite-dimensionality object property in Rep k G, monoidal-closed full subcategory instance, and equivalence FDRep k G ≃ Rep.FGSubcategory k G. (6 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015; Kassel 1995)
- *theorem, exact match* — Evaluation action for internal Hom, dimension formula dim Hom(V, W) = dim V · dim W, and separation of finite- and infinite-dimensional objects in Rep k G. (4 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Determinant Characters, Unimodularity, and Functorial Exterior Powers in `FDRep`

`PaperLib.RepresentationTheory.FDRep.Determinant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FDRep/Determinant.lean) · 45 public theorems · 15 definitions · 723 lines

For a commutative ring $R$ and a monoid or group $G$, this module builds on the determinant homomorphisms `Representation.detEnd`, `Representation.detChar`, `FDRep.detChar`, and `FDRep.detFDRep` from `PaperLib.RepresentationTheory.Character.Determinant` to develop unimodularity (special linear type), Grothendieck-group determinant homomorphisms over fields, and the functorial and top-degree theory of exterior powers on `FDRep R G`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Representation.IsUnimodular`, `FDRep.IsUnimodular`: unimodularity (trivial determinant character $\det_\rho = 1$) for unbundled representations and bundled objects of `FDRep R G`.
- `FDRep.exteriorPowerHom`, `FDRep.exteriorPowerFunctor`: functorial lift of `FDRep.exteriorPower` to an endofunctor $\Lambda_R^n : \mathrm{FDRep}_R(G) \to \mathrm{FDRep}_R(G)$ for any commutative ring $R$, monoid $G$, and degree $n \in \mathbb{N}$.
- `FDRep.exteriorPowerActionResNatIso`: natural isomorphism commuting restriction along a monoid homomorphism with `FDRep.exteriorPowerFunctor`.
- `FDRep.detFDRepLinearEquiv`, `FDRep.exteriorPowerTopIsoOfBasis`: equivariant top exterior power isomorphism $\omega_b : \Lambda_R^d V \xrightarrow{\sim} R(\det_V)$ induced by an ordered $R$-basis $b = (b_1, \dots, b_d)$ of $V \in \mathrm{FDRep}_R(G)$.
- `TauCeti.repRingDet`, `TauCeti.exactK0FDRepDet`: determinant group homomorphisms out of the split representation ring `TauCeti.repRing k G` and the exact Grothendieck group `TauCeti.ExactK0 (TauCeti.ExactStructure.abelian (FDRep k G))`.

**Main results**

- `Representation.Equiv.isUnimodular_iff`, `FDRep.isUnimodular_congr`, `FDRep.detChar_tensorUnit`, `Representation.detChar_baseChange`, `FDRep.detChar_biprod`: isomorphism invariance, unit law, scalar extension, and biproduct multiplicativity of determinant characters over commutative rings.
- `FDRep.detChar_eq_mul_of_shortExact`, `FDRep.detChar_tensor`, `FDRep.detChar_rightDual`, `Representation.detChar_linHom`, `FDRep.detChar_linHom`, `FDRep.detChar_ihom`: short-exact multiplicativity and tensor, dual, and internal-$\mathrm{Hom}$ power laws over fields.
- `TauCeti.exactK0FDRepDet_comp_fromSplit`, `TauCeti.exactK0FDRepDet_fromSplit`: compatibility of the split and exact Grothendieck-group determinant homomorphisms along `ExactK0.fromSplit`.
- `FDRep.isUnimodular_shortExact_iff`, `FDRep.instIsUnimodularBiprod`, `FDRep.instIsUnimodularRightDual`, `FDRep.instIsUnimodularTensor`, `FDRep.instIsUnimodularIhom`, `FDRep.not_isUnimodular_zmod_two_sign`, `FDRep.exists_nontrivial_isUnimodular`, `FDRep.exists_nontrivial_not_isUnimodular`: permanence properties of unimodularity and nontrivial separation witnesses over $\mathbb{Q}$ on `Multiplicative (ZMod 2)`.
- `FDRep.instAdditiveExteriorPowerFunctorOne`, `FDRep.instLinearExteriorPowerFunctorOne`, `FDRep.actionRes_obj_exteriorPower`, `FDRep.detFDRepLinearEquiv_exteriorPowerTopIsoOfBasis_ιMulti`, `FDRep.detFDRepLinearEquiv_exteriorPowerTopIsoOfBasis_basis`, `FDRep.nonempty_exteriorPower_finrank_iso_detFDRep`: $R$-linearity of $\Lambda_R^1$, restriction commutation, and the top exterior determinant isomorphism.

**Literature-linked results**

- *theorem, exact match* — Unimodularity predicate (det ρ(g) = 1), exterior power endofunctor ∧^p on FDRep, top exterior power isomorphism ∧^d V ≃ det(V), and determinant homomorphisms on the representation ring and exact K_0. (5 declarations; Serre 1977; Fulton & Harris 2004)
- *theorem, exact match* — Base-change invariance of determinant characters, two-out-of-three stability of unimodularity in short exact sequences, and compatibility of the determinant homomorphism between split and exact Grothendieck groups. (5 declarations; Serre 1977; Fulton & Harris 2004)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; Bourbaki 1998, *Algebra. I. Chapters 1-3*


### Krull--Schmidt Structure, Frobenius Exactness, and Stable Triangulation of `FDRep`

`PaperLib.RepresentationTheory.FDRep.Frobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FDRep/Frobenius.lean) · 31 public theorems · 2 definitions · 665 lines

This module establishes the characteristic-free decomposition, homological self-duality, and Happel stable-triangulation theory of finite-dimensional representations `FDRep R G`:

- **Krull--Schmidt structure over Noetherian and Artinian commutative rings** (`FDRep.instHasFiniteBiproductsOfIsNoetherianRing`, `FDRep.instModuleFiniteHom`, `FDRep.instIsSemiperfectRingEnd`, `FDRep.instIsKrullSchmidt`, `FDRep.indecomposable_iff_isLocalRing_end`, `FDRep.exists_iso_biproduct_indecomposable`, `FDRep.exists_equiv_iso_of_biproduct_iso_indecomposable`): over a commutative Noetherian ring `R`, `FDRep R G` has all finite biproducts and finitely generated `R`-modules of morphisms; over a commutative Artinian ring `R`, every endomorphism ring `End V` is semiperfect, `FDRep R G` is an idempotent-complete Krull--Schmidt category, indecomposable objects coincide with objects having local endomorphism rings, and finite biproduct decompositions into indecomposables exist and are unique up to bijection and summand isomorphism.
- **Self-injectivity of finite group algebras** (`MonoidAlgebra.moduleInjective_self`, `MonoidAlgebra.moduleInjective_op_self`): for any finite group `G` over a field `k`, the identity-coefficient symmetric Frobenius functional `PaperLib.MonoidAlgebra.identityTrace k G` makes the group algebra `k[G]` both left and right self-injective.
- **Frobenius exact structure on `FDRep k G`** (`FDRep.projective_indFDRep_bot`, `FDRep.injective_indFDRep_bot`, `FDRep.instEnoughProjectives`, `FDRep.instEnoughInjectives`, `FDRep.projective_iff_injective`, `FDRep.projective_iff_moduleProjective`, `FDRep.injective_iff_moduleInjective`, `FDRep.abelian_isFrobenius`): across arbitrary universes `u, v`, induction `TauCeti.indFDRep` from the trivial subgroup `⊥ : Subgroup G` produces objects that are simultaneously projective and injective, the adjunction counit and unit furnish projective epimorphic covers and injective monomorphic hulls, projective and injective objects in `FDRep k G` coincide (and match projective and injective `k[G]`-modules when `k, G : Type u`), and `TauCeti.ExactStructure.abelian (FDRep k G)` is a Frobenius exact structure.
- **Stable representation category, Happel triangulation, and modular separation** (`FDRep.StableCategory`, `FDRep.stableFunctor`, `FDRep.stableFunctor_map_eq_zero_iff`, `FDRep.stableFunctor_map_eq_zero_iff_injective`, `FDRep.isZero_stableFunctor_obj_iff_projective`, `FDRep.isZero_stableFunctor_obj_iff_injective`, `FDRep.instHasShiftStableCategory`, `FDRep.instPretriangulatedStableCategory`, `FDRep.instIsTriangulatedStableCategory`, `FDRep.stableConflationTriangle_mem_distTriang`, `FDRep.isZero_stableFunctor_obj_of_neZero_card`, `FDRep.not_isZero_indFDRep_unit_zmod_two`, `FDRep.isZero_stableFunctor_indFDRep_unit_zmod_two`, `FDRep.not_isZero_stableFunctor_unit_zmod_two`): morphism and object vanishing criteria in the projective stable category `FDRep.StableCategory k G`, Happel's shift and triangulated structure with distinguished short-exact conflation triangles, complete collapse when `|G| ≠ 0` in `k`, and nontrivial modular survival of the trivial `C₂`-representation over `𝔽₂` alongside stable vanishing of the nonzero regular representation.

**Main declarations**

- `FDRep.instHasFiniteBiproductsOfIsNoetherianRing`, `FDRep.instModuleFiniteHom`: finite biproducts and Hom-finiteness of `FDRep R G` over commutative Noetherian rings.
- `FDRep.instIsSemiperfectRingEnd`, `FDRep.instIsKrullSchmidt`, `FDRep.indecomposable_iff_isLocalRing_end`, `FDRep.exists_iso_biproduct_indecomposable`, `FDRep.exists_equiv_iso_of_biproduct_iso_indecomposable`, `FDRep.exists_equiv_iso_of_iso_biproduct_indecomposable`: semiperfect endomorphism rings and full Krull--Schmidt existence and uniqueness over commutative Artinian rings.
- `FDRep.StableCategory`, `FDRep.stableFunctor`: the projective stable representation category and its canonical additive quotient functor.
- `MonoidAlgebra.nakayamaAut_identityTrace`, `MonoidAlgebra.moduleInjective_self`, `MonoidAlgebra.moduleInjective_op_self`: triviality of the Nakayama automorphism of `PaperLib.MonoidAlgebra.identityTrace` and left and right self-injectivity of `k[G]` for a finite group `G` over a field `k`.
- `FDRep.projective_indFDRep_bot`, `FDRep.injective_indFDRep_bot`, `FDRep.epi_counit_indResFDRep_bot`, `FDRep.mono_unit_resIndFDRep_bot`, `FDRep.instEnoughProjectives`, `FDRep.instEnoughInjectives`, `FDRep.projective_iff_injective`, `FDRep.projective_iff_moduleProjective`, `FDRep.injective_iff_moduleInjective`, `FDRep.moduleProjective_iff_moduleInjective`, `FDRep.abelian_isFrobenius`: Frobenius exactness and projective--injective coincidence for `FDRep k G`.
- `FDRep.stableFunctor_map_eq_zero_iff`, `FDRep.stableFunctor_map_eq_zero_iff_injective`, `FDRep.isZero_stableFunctor_obj_iff_projective`, `FDRep.isZero_stableFunctor_obj_iff_injective`, `FDRep.instHasShiftStableCategory`, `FDRep.instAdditiveShiftFunctorStableCategory`, `FDRep.instPretriangulatedStableCategory`, `FDRep.instIsTriangulatedStableCategory`, `FDRep.stableConflationTriangle_mem_distTriang`, `FDRep.mk_distinguished_of_shortExact`: Happel's triangulated structure and stable vanishing characterizations on `FDRep.StableCategory k G`.
- `FDRep.projective_of_neZero_card`, `FDRep.isZero_stableFunctor_obj_of_neZero_card`, `FDRep.not_isZero_indFDRep_unit_zmod_two`, `FDRep.isZero_stableFunctor_indFDRep_unit_zmod_two`, `FDRep.not_isZero_leftRegular_zmod_two`, `FDRep.isZero_stableFunctor_leftRegular_zmod_two`, `FDRep.not_isZero_stableFunctor_unit_zmod_two`: semisimple collapse when `(Nat.card G : k) ≠ 0` versus nontrivial modular survival for `G = C₂` over `𝔽₂`.

**Literature-linked results**

- *theorem, exact match* — Krull-Schmidt instance on FDRep over Noetherian/Artinian bases, stable representation category modulo projectives, and Happel's triangulated category structure. (9 declarations; Curtis & Reiner 1981; Auslander, Reiten & Smalø 1995; Happel 1988; Benson 1991)
- *theorem, exact match* — Krull-Schmidt indecomposable decomposition, symmetric Frobenius self-injectivity of k[G], coincidence of projective and injective objects, distinguished triangles from short exact sequences (Happel's theorem), and semisimple collapse when |G| ≠ 0 in k. (8 declarations; Happel 1988; Benson 1991; Curtis & Reiner 1981)

**Sources**: [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


### Fundamental Interoperability Bridge between `FiniteHopfModuleCat` and `FDRep`

`PaperLib.RepresentationTheory.FDRep.HopfModFDRepFundInterop.FundamentalBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FDRep/HopfModFDRepFundInterop/FundamentalBridge.lean) · 55 public theorems · 24 definitions · 1,465 lines

This module connects `TauCeti.FiniteHopfModuleCat`, Mathlib's `FDRep`, rigid left-dual pairing and internal-`Hom` structures (`LeftDualPairing`, `FDRep.Closed`), and the Taft / Nichols / Sweedler Hopf-algebra families (`TaftNicholsBridge`, `SweedlerFour`) under standard Lean axioms:

1. **Equivalence Naturality, Dimensions, and Characters (`ofFDRep` / `toFDRep`)**: Establishes forward and inverse naturality of `FDRep.ofFDRepUnitIso` and `fdRepCounitIso`, both triangle identities for `equivalenceFDRep`, and `Module.finrank` / `FDRep.character` preservation in `ofFDRep_toFDRep_unitIso_naturality`.
2. **Bialgebra Restriction Bridge (`TaftHopf`, `NicholsHopf`, `FDRep`)**: Constructs monoidal pullback functors `resFiniteHopfModule` / `resBialgFiniteHopfModule` along arbitrary algebra and bialgebra homomorphisms, pairs `groupProjBialgHom` and `groupInclBialgHom` with `ofFDRep` / `toFDRep` to link `FDRep k (Multiplicative (ZMod n))` with `FiniteHopfModuleCat k (TaftHopf k n q hq)` (`ofFDRepLinearEquiv_taftBasisElem_simp`), and develops the corresponding group-like `ZMod 2` restriction bridge for `NicholsHopf k m`.
3. **Left-Dual and Internal-`Hom` Intertwining**: Builds canonical isomorphisms `toFDRepLeftDualIso` and `ofFDRepLeftDualIso` using `MonoidAlgebra.antipode_bijective` and `MonoidAlgebra.antipode_single`, proves mate naturality, character inversion, and internal-`Hom` comparison with `monoidalClosedOfLeftDuals` and `FDRep.leftDualTensorIsoIhom` in `finiteHopfModule_leftDual_fdRep_intertwine`.
4. **Four-Dimensional Sweedler–Taft Rational Witness**: Exhibits `sweedlerFourDimTaft_hopfModule_witness` over `ℚ`, linking `TaftHopf ℚ 2 (-1) hq` with `SweedlerFour ℚ`, `taftRegularFiniteHopfModule`, rigid/closed structure, non-involutive antipode, cyclic `FDRep ℚ (Multiplicative (ZMod 2))` character separation, and non-commutativity.

**Public declarations** (extracted from source; the module docstring lists none)

`ofFDRepUnitIso_inv_naturality`, `fdRepCounitIso_inv_naturality`, `ofFDRepUnitIso_hom_comp_toFDRep_fdRepCounitIso_hom`, `ofFDRep_finrank_eq`, `toFDRep_finrank_eq`, `toFDRep_ofFDRep_character_eq`, `toFDRep_character_eq_trace`, `toFDRep_character_iso`, `ofFDRep_character_iso`, `ofFDRep_toFDRep_unitIso_naturality`, `ResModule`, `resModuleLinearEquiv`, `resFiniteHopfModule`, `resFiniteHopfModuleEquiv`, `resFiniteHopfModuleEquiv_apply`, `resFiniteHopfModuleEquiv_symm_apply`, `resFiniteHopfModuleEquiv_smul`, `resFiniteHopfModuleEquiv_map`, `resFiniteHopfModule_finrank_eq`, `resFiniteHopfModuleIdIso`, `resFiniteHopfModuleCompIso`, `resFiniteHopfModuleCongr`, `resBialgFiniteHopfModule`, `resBialgEquiv`, `resBialgUnitEquiv`, `trivialEquiv_resBialgUnitEquiv`, `resBialgTensorEquiv`, `tensorEquiv_resBialgTensorEquiv_tmul`, `resBialgEquiv_resBialgTensorEquiv_tmul`, `resBialgFiniteHopfModule_μ_hom_hom`, `resBialgFiniteHopfModule_μ_tmul`, `taftToFDRep`, `fdRepToTaft`, `fdRepToTaftLinearEquiv`, `ofFDRepLinearEquiv_taftBasisElem_simp`, `ofFDRepLinearEquiv_groupProj_basisElem`, `fdRepToTaftLinearEquiv_g_smul`, `fdRepToTaftLinearEquiv_x_smul`, `taftToFDRepCompFdRepToTaftIso`, `taftToFDRep_finrank_eq` …

**Literature-linked results**

- *theorem, exact match* — Restriction functors, Nichols/Taft Hopf-module comparisons with FDRep, and natural rigid left-dual and internal-Hom isomorphisms. (7 declarations; Montgomery 1993; Kassel 1995; Etingof, Gelaki, Nikshych & Ostrik 2015)
- *theorem, exact match* — Preservation of traces/characters under the FiniteHopfModuleCat ≃ FDRep equivalence, dual and internal-Hom character formulas, and Sweedler 4-dimensional Hopf algebra witness. (5 declarations; Montgomery 1993; Kassel 1995; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### McKay Multiplicity, Adjacency Matrices, and Undirected McKay Graphs

`PaperLib.RepresentationTheory.FDRep.McKayGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FDRep/McKayGraph.lean) · 100 public theorems · 20 definitions · 1,488 lines

Foundational API for McKay graphs of `V : FDRep k G` on `TauCeti.SimpleClasses (FDRep k G)`.

**Main declarations**

- `PaperLib.FDRep.mckayMultiplicity`, `PaperLib.FDRep.mckayAdjMatrix`, `PaperLib.FDRep.IsUndirectedMcKayGraph`, `PaperLib.FDRep.IsSimplyLacedMcKayGraph`, `PaperLib.FDRep.mckayMultiplicity_rightDual`, `PaperLib.FDRep.isUndirectedMcKayGraph_iff_nonempty_iso_rightDual`, `PaperLib.FDRep.isUndirectedMcKayGraph_iff_character_inv_eq`, `PaperLib.FDRep.isUndirectedMcKayGraph_iff_character_eq_star`, `PaperLib.FDRep.mckayEdgeBound`, `PaperLib.FDRep.mckayGraph`, `PaperLib.FDRep.mckayPrincipalVertex`, `PaperLib.FDRep.mckayPrincipalComponent`, `PaperLib.FDRep.IsUndirectedMcKayForest`, `PaperLib.FDRep.IsUndirectedMcKayTree`, `PaperLib.FDRep.quotientOfKer`, `PaperLib.FDRep.finrank_eq_one_iff_forall_sum_mckayMultiplicity`, `PaperLib.FDRep.connected_mckayGraph_iff_injective`, `PaperLib.Graph.hedgehog`, `PaperLib.FDRep.mckayZModTwoSignRep`, `PaperLib.FDRep.dihedralThreeReflRep`.

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [McKay 1981](https://doi.org/10.1090/pspum/037/604577), *Graphs, singularities, and finite groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Coordinate-Free Schur–Weyl Duality, Young Symmetrizers, and Tannakian Recovery

`PaperLib.RepresentationTheory.FDRep.SchurWeylTannakianDual.SchurWeylSymmetrizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FDRep/SchurWeylTannakianDual/SchurWeylSymmetrizer.lean) · 28 public theorems · 30 definitions · 1,391 lines

This module establishes three foundational theorems of finite-dimensional representation theory in coordinate-free, universe-polymorphic form using only standard Lean axioms:

1. **Coordinate-free Schur–Weyl double centralizer and decomposition**: For any characteristic-zero field `k`, finite-dimensional `k`-vector space `V`, and degree `d`, the diagonal `GL(V)` action and factor-permutation `S_d` action on `⨂[k] _ : Fin d, V` are mutual centralizers, and `V^{⊗d}` decomposes multiplicity-freely over partitions of `d` with at most `dim_k V` parts into Specht ideals tensored with nontrivial Weyl modules, yielding `schurWeyl_dim_eq` and the complex specialization `schurWeylDecompComplex`.
2. **Young symmetrizer hook-length quasi-idempotence and Specht realization**: Over any commutative `ℚ`-algebra `k`, `c_t^2 = (∏_{c ∈ D} h_D(c)) • c_t`, so `youngSymmetrizerNormalized k t` is a nonzero idempotent when `k` is nontrivial. Over any characteristic-zero field `k`, `k[S_d] c_t` is a simple `k[S_d]`-module equivalent to `k ⊗_ℚ S^D`, and partitions classify simple rational and complex representations of `S_d`.
3. **Universe-polymorphic Tannakian reconstruction**: For independent universes `k : Type u` and `G : Type v`, with `k` an integral domain and `G` finite, `tannakianEvalHom k G` is a group isomorphism onto monoidal automorphisms of `forget₂ (FDRep k G) (FGModuleCat k)`. Over a field `k`, `FDRep k G ≌ FiniteHopfModuleCat k k[G]` yields `tannakianHopfModuleAut_recovery`.

**Public declarations** (extracted from source; the module docstring lists none)

`glTensorPowerRep`, `glTensorPowerRep_apply`, `glTensorPowerRep_tprod`, `permPiTensorAction`, `permPiTensorAction_def`, `permPiTensorAction_apply`, `permPiTensorAction_tprod`, `commute_permPiTensorAction_glTensorPowerRep`, `glPermTensorPowerRep`, `glPermTensorPowerRep_apply`, `glMulEquivOfLinearEquiv`, `schurWeyl_symmetricGL_doubleCentralizer`, `schurWeylDecompEquiv`, `nontrivial_weylModule_of_parts_card_le`, `schurWeyl_dim_eq`, `schurWeylDecompComplex`, `youngSymmetrizerNormalized`, `youngSymmetrizerNormalized_def`, `youngSymmetrizerNormalized_coeff_one`, `youngSymmetrizerOver_mul_self_hookLength`, `isIdempotentElem_youngSymmetrizerNormalized`, `youngSymmetrizerNormalized_ne_zero`, `youngSymmetrizer_quasiIdempotent_specht`, `symmetricGroupSimpleFDRepClassesEquivPartition`, `symmetricGroupSimpleFDRepClassesℂEquivPartition`, `tannakianEvalHom`, `tannakianEvalHom_apply_app_hom`, `tannakianEvalHom_apply_inv_app_hom`, `tannakianAutTensor_finiteGroup_recovery`, `tannakianAutTensorEquiv`, `tannakianAutTensorEquiv_apply`, `tannakianAutTensorEquiv_apply_app_hom`, `tannakianHopfEvalHom`, `tannakianHopfEvalHom_apply_app_apply`, `tannakianHopfModuleAut_recovery`, `tannakianHopfModuleAutEquiv`, `tannakianHopfModuleAutEquiv_apply`, `partitionTwo`, `partitionOneOne`, `schurWeyl_witness_fin2_deg2` …

**Literature-linked results**

- *theorem, exact match* — Commuting GL(V) and S_d actions on V^{⊗ d}, Schur-Weyl decomposition equivalence, hook-length normalized Young symmetrizer, and partition parametrization of simple S_d-representations. (5 declarations; Fulton & Harris 2004; Fulton 1997; Sagan 2001)
- *theorem, exact match* — Schur-Weyl double centralizer theorem, dimension formula, quasi-idempotence c_λ^2 = h_λ c_λ, and Specht module realization. (6 declarations; Fulton & Harris 2004; Fulton 1997; Sagan 2001)
- *theorem, exact match* — Tannakian evaluation homomorphisms into tensor automorphisms of the fiber functor on FDRep and finite-dimensional Hopf modules. (4 declarations; Deligne & Milne 1982; Etingof, Gelaki, Nikshych & Ostrik 2015; Kassel 1995)
- *theorem, exact match* — Tannakian reconstruction G ≃ Aut^⊗(ω) recovering a finite group and finite-dimensional Hopf algebra from tensor automorphisms of its fiber functor. (2 declarations; Deligne & Milne 1982; Etingof, Gelaki, Nikshych & Ostrik 2015; Kassel 1995)

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


### Maschke Finite Semisimplicity, Fusion Structure, and Pseudo-Unitarity of `FDRep k G`

`PaperLib.RepresentationTheory.FDRep.Semisimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FDRep/Semisimple.lean) · 43 public theorems · 5 definitions · 767 lines

This module establishes the finite semisimple, fusion, Frobenius–Perron, and pseudo-unitary properties of the category `FDRep k G` of finite-dimensional representations of a finite group `G : Type v` over a field `k : Type u`:

1. **Comparison of simple-class types (`TauCeti.simpleFDRepClassesEquivSimpleClasses`)**: over any ring `R` and monoid `M`, `TauCeti.SimpleFDRepClasses R M` (the skeleton of the full subcategory of simple objects) is canonically in bijection with `TauCeti.SimpleClasses (FDRep R M)` (the simple subtype of the skeleton of `FDRep R M`), transporting simple-representation dimension via `TauCeti.SimpleFDRepClasses.finrank`.
2. **Maschke finite semisimplicity and simple-class cardinality**: when `G` is a finite group and `[NeZero (Nat.card G : k)]`, every monomorphism and epimorphism in `FDRep k G` splits, every object is projective and injective, `FDRep k G` is a finite semisimple abelian category (`TauCeti.IsFiniteSemisimpleCategory (FDRep k G)`), and its set of simple isomorphism classes is finite of cardinality at most `Nat.card (ConjClasses G)`.
3. **Algebraically closed simple-class count and Burnside–Wedderburn sum of squares**: when `k` is also algebraically closed, `Nat.card (TauCeti.SimpleClasses (FDRep k G)) = Nat.card (ConjClasses G)` and `∑ S, Module.finrank k S.repr ^ 2 = Nat.card G` (together with their `TauCeti.SimpleFDRepClasses k G` and `finsum` counterparts).
4. **General modular converse, Maschke iff criterion, and `C₂` separation**: for any finite group `G` and field `k` with `(Nat.card G : k) = 0` (in particular when `p ∣ Nat.card G` under `[CharP k p]`), the shrunk regular augmentation epimorphism `FDRep.regularAugmentation k G` does not split, so `FDRep k G` is finite semisimple if and only if `(Nat.card G : k) ≠ 0` (`FDRep.isFiniteSemisimpleCategory_iff`), concretely separating `FDRep (ZMod 2) (Multiplicative (ZMod 2))` from `FDRep ℚ (Multiplicative (ZMod 2))`.
5. **Simplicity of the tensor unit, Frobenius–Perron dimensions, and complex pseudo-unitarity**: `𝟙_ (FDRep k M)` is simple for any field `k` and monoid `M`; over an algebraically closed field `k` with `[NeZero (Nat.card G : k)]`, the Frobenius–Perron character of `FDRep k G` equals the virtual-dimension homomorphism `TauCeti.repRingRank k G`, giving `TauCeti.frobeniusPerronDim k V = Module.finrank k V` and `TauCeti.frobeniusPerronGlobalDim k (FDRep k G) = Nat.card G`; over `ℂ`, `FDRep ℂ G` is pseudo-unitary with `TauCeti.globalDim (FDRep ℂ G) = (Nat.card G : ℂ) • 𝟙 (𝟙_ (FDRep ℂ G))` and its standard spherical structure is the unique positive pivotal structure.

**Main declarations**

- `TauCeti.simpleFDRepClassesEquivSimpleClasses`, `TauCeti.SimpleFDRepClasses.finrank`, `FDRep.instSplitMonoCategory`, `FDRep.instSplitEpiCategory`, `FDRep.instProjective`, `FDRep.instInjective`, `FDRep.instIsFiniteSemisimpleCategory`: Maschke splitting and finite semisimplicity of `FDRep k G`.
- `TauCeti.instFiniteSimpleFDRepClasses`, `FDRep.instFiniteSimpleClasses`, `TauCeti.card_simpleFDRepClasses_le_card_conjClasses`, `FDRep.card_simpleClasses_le_card_conjClasses`, `TauCeti.card_simpleFDRepClasses_eq_card_conjClasses`, `FDRep.card_simpleClasses_eq_card_conjClasses`, `FDRep.finsum_finrank_sq_simpleClasses`, `FDRep.sum_finrank_sq_simpleClasses`, `TauCeti.finsum_finrank_sq_simpleFDRepClasses`, `TauCeti.sum_finrank_sq_simpleFDRepClasses`: finiteness, conjugacy-class count, and Burnside–Wedderburn sum of squared dimensions.
- `FDRep.regularAugmentation`, `FDRep.epi_regularAugmentation`, `FDRep.not_isSplitEpi_regularAugmentation_of_natCard_eq_zero`, `FDRep.not_isFiniteSemisimpleCategory_of_natCard_eq_zero`, `FDRep.not_isFiniteSemisimpleCategory_of_charP_dvd`, `FDRep.isFiniteSemisimpleCategory_iff`, `FDRep.augmentationZModTwo`, `FDRep.not_isFiniteSemisimpleCategory_zmod_two`, `FDRep.isFiniteSemisimpleCategory_rat_zmod_two`: general modular converse, Maschke `iff` characterization, and concrete separation witnesses on `Multiplicative (ZMod 2)`.
- `FDRep.instSimpleTensorUnit`, `FDRep.frobeniusPerronChar_eq_repRingRank`, `FDRep.frobeniusPerronDim_eq_finrank`, `FDRep.frobeniusPerronGlobalDim_eq_card`: simplicity of the monoidal unit and Frobenius–Perron invariants.
- `FDRep.leftDim_eq_finrank_smul`, `FDRep.rightDim_eq_finrank_smul`, `FDRep.instIsFiniteSemisimpleCategoryOfCharZero`, `FDRep.instFiniteSimpleClassesOfCharZero`, `FDRep.instIsPseudoUnitaryComplex`, `FDRep.globalDim_complex`, `FDRep.eq_standardPivotal_of_leftDim_eq_frobeniusPerronDim`: categorical dimensions, complex pseudo-unitarity, and uniqueness of the positive spherical structure.

**Literature-linked results**

- *theorem, exact match* — Bijection of simple-class types, split-mono and finite semisimple category instances (Maschke's theorem), and pseudo-unitary fusion category instance on FDRep ℂ G. (4 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015; Serre 1977; Curtis & Reiner 1981)
- *theorem, exact match* — Semisimple biproduct decomposition, equality of simple-class and conjugacy-class counts, Burnside-Frobenius degree-square sum ∑ d_i^2 = |G|, Frobenius-Perron dimension FPdim(V) = dim V and FPdim(FDRep k G) = |G|, and pseudo-unitary canonical pivotal structure. (8 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015; Serre 1977; Curtis & Reiner 1981)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*


