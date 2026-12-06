# Group Scheme

Area `PaperLib.AlgebraicGeometry.GroupScheme` of DeepMind's PaperLib: 9 modules, 370 public theorems, 96 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ClosedSubgroupLattice/Basic` | 27 | Closed Subgroup Semilattices, Pullback Preimages, Kernels, and Equalizers |
| `ClosedSubgroupLattice/CartierDual` | 21 | Cartier-Dual Exactness for Finite Locally Free Commutative Affine Group Schemes |
| `DivisionShear` | 100 | Shear Automorphisms, Division Morphisms, Separatedness, and Unramified Homogeneity |
| `FrobeniusVerschiebung` | 32 | Frobenius Kernels and Verschiebung in Positive Characteristic |
| `IdentityComponent/Construction` | 16 | Geometric Connectedness from a Rational Section and Construction of `G⁰` |
| `IdentityComponent/OpenSubgroup` | 31 | Open Subgroup Schemes and Automatic Clopenness over a Field |
| `IdentityComponent/UniversalProperty` | 25 | Minimality, Universal Property, Base Change, and Rational Witnesses for `G⁰` |
| `OpenSubgroupLattice` | 35 | Open Subgroup Semilattices, Identity-Component Functoriality, and Étale Triviality |
| `RaynaudVectorScheme` | 83 | Raynaud Vector Space Schemes, Fundamental Characters, and Twisted Cyclic Orders |

### Closed Subgroup Semilattices, Pullback Preimages, Kernels, and Equalizers

`PaperLib.AlgebraicGeometry.GroupScheme.ClosedSubgroupLattice.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GroupScheme/ClosedSubgroupLattice/Basic.lean) · 27 public theorems · 3 definitions · 457 lines

For a group scheme `G : Grp (Over S)` over an arbitrary base scheme `S`, the forgetful functor `Grp.forget (Over S)` creates and preserves all limits and `Grp.forget (Over S) ⋙ Over.forget S` preserves all connected limits (in particular pullbacks and equalizers). Consequently, `TauCeti.closedSubgroupMorphismProperty S` is multiplicative and stable under base change, endowing `TauCeti.ClosedSubgroupScheme G` with:

1. A bounded-above meet-semilattice structure (`OrderTop`, `SemilatticeInf`) via scheme-theoretic intersection `(P₁ ⊓ P₂).1 = P₁.1 ⊓ P₂.1`, and a bottom element `⊥` (`OrderBot`, `BoundedOrder`) represented by `0 : Grp.trivial (Over S) ⟶ G` whenever `G.X.hom` is separated.
2. Contravariant pullback preimages `ClosedSubgroupScheme.comap f` along arbitrary homomorphisms `f : G ⟶ H`, preserving `⊤` and `⊓`, with `comap f ⊥ = ⊥ ↔ Mono f` when `G` and `H` are separated (contrasted with `comap (0 : G ⟶ H) ⊥ = ⊤` and the nontrivial counterexample on `RootsOfUnityGroup.groupScheme ℚ 2`).
3. Closed normal kernels `ClosedSubgroupScheme.ker f = comap f ⊥` and closed equalizer subgroup schemes `ClosedSubgroupScheme.eqLocus f g` whenever `H.X.hom` is separated, together with full `Z`-point factorization characterizations in `Over S`.

**Main declarations**

- `TauCeti.ClosedSubgroupScheme.instOrderTop`, `TauCeti.ClosedSubgroupScheme.instOrderBot`, `TauCeti.ClosedSubgroupScheme.instSemilatticeInf`, `TauCeti.ClosedSubgroupScheme.instBoundedOrder`.
- `TauCeti.ClosedSubgroupScheme.comap`, `TauCeti.ClosedSubgroupScheme.comap_inf`, `TauCeti.ClosedSubgroupScheme.comap_bot_eq_bot_iff`, `TauCeti.ClosedSubgroupScheme.ker`, `TauCeti.ClosedSubgroupScheme.eqLocus`, `TauCeti.ClosedSubgroupScheme.comap_zero_bot_ne_bot_rootsOfUnity_two_rat`.

**Sources**: [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*


### Cartier-Dual Exactness for Finite Locally Free Commutative Affine Group Schemes

`PaperLib.AlgebraicGeometry.GroupScheme.ClosedSubgroupLattice.CartierDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GroupScheme/ClosedSubgroupLattice/CartierDual.lean) · 21 public theorems · 14 definitions · 772 lines

Over an affine base `Spec R` for any commutative ring `R`, the category `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat (CommRingCat.of R)` has zero object `trivialObj R` preserved by Cartier duality, automatic finiteness and local finite presentation of all morphisms, finite locally free kernels `kerObj R f` of flat morphisms dualizing to categorical cokernels, and exactness for faithfully flat surjections (isogenies): `f` is the cokernel of `kerι R f`, its Cartier dual `(cartierDualFunctor R).map f.op` is both the categorical kernel of `(cartierDualFunctor R).map (kerι R f).op` and a closed immersion on underlying schemes, and local ranks multiply as `rk(G^D) = rk(H^D) * rk(K^D)`. Over `Spec ℤ`, the quotient homomorphism of constant cyclic group schemes `ℤ/(2n)ℤ ↠ ℤ/nℤ` (`n ≥ 2`) provides a nontrivial degree-`2` isogeny whose Cartier dual transports to a closed immersion `μ_n ↪ μ_{2n}` of rank `n` inside rank `2n`.

**Main declarations**

- `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat.forgetToGrp`, `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat.trivialObj`, `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat.kerObj`, `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat.kerι`, `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat.isLimitKerFork`, `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat.isColimitCartierDualKerι`, `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat.isColimitCokernelCoforkOfFlatOfSurjective`, `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat.isLimitCartierDualKernelFork`, `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat.isClosedImmersion_cartierDual_map`, `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat.closedSubgroupCartierDual`, `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat.finrank_cartierDual_eq_mul`, `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat.constDoubleQuotHom`.

**Sources**: [Oort 1966](https://doi.org/10.1007/bfb0097479), *Commutative group schemes*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*


### Shear Automorphisms, Division Morphisms, Separatedness, and Unramified Homogeneity

`PaperLib.AlgebraicGeometry.GroupScheme.DivisionShear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GroupScheme/DivisionShear.lean) · 100 public theorems · 12 definitions · 979 lines

In a cartesian monoidal category `C`, every group object `G` carries internal left and right shear morphisms `CategoryTheory.GrpObj.leftShear` and `CategoryTheory.GrpObj.rightShear` on `G ⊗ G` with explicit inverses `CategoryTheory.GrpObj.leftInvShear` and `CategoryTheory.GrpObj.rightInvShear` assembling into `CategoryTheory.GrpObj.leftShearIso` and `CategoryTheory.GrpObj.rightShearIso`, together with right and left division morphisms `CategoryTheory.GrpObj.rightDiv` and `CategoryTheory.GrpObj.leftDiv`. Under inverse shears, the diagonal `PaperLib.CategoryTheory.CartesianMonoidalCategory.diag G` corresponds to the unit-graph embeddings, realizing `diag G` as the pullback of `η[G] : 𝟙_ C ⟶ G` along either `rightDiv G` or `leftDiv G` and realizing equalizers of arbitrary pairs `u, v : X ⟶ G` as pullbacks of `η[G]` along `lift u v ≫ rightDiv G`.

**Main declarations**

- `CategoryTheory.GrpObj.leftShear`, `CategoryTheory.GrpObj.leftShearIso`, `CategoryTheory.GrpObj.rightShear`, `CategoryTheory.GrpObj.rightShearIso`, `CategoryTheory.GrpObj.rightDiv`, `CategoryTheory.GrpObj.leftDiv`, `CategoryTheory.GrpObj.isPullback_diag_rightDiv`, `CategoryTheory.GrpObj.isPullback_diag_leftDiv`, `CategoryTheory.GrpObj.isLimitForkOfIsPullbackRightDiv`.
- `TauCeti.GroupScheme.instIsImmersionUnitLeft`, `TauCeti.GroupScheme.isSeparated_tfae`, `PaperLib.AlgebraicGeometry.isSeparated_iff_isClosedImmersion_one` (re-exported from `PaperLib.AlgebraicGeometry.Scheme.Group.Separated`), `PaperLib.AlgebraicGeometry.Grp.isSeparated_iff_isClosedImmersion_one` (re-exported from `PaperLib.AlgebraicGeometry.Scheme.Group.Separated`), `TauCeti.GroupScheme.instIsClosedImmersionUnitLeftOfIsSeparated`, `TauCeti.GroupScheme.kernelPairIso`, `TauCeti.GroupScheme.unramified_tfae`, `TauCeti.GroupScheme.unramified_hom_tfae`, `PaperLib.AlgebraicGeometry.unramified_iff_isOpenImmersion_one` (re-exported from `PaperLib.AlgebraicGeometry.Scheme.Group.Separated`), `TauCeti.GroupScheme.etale_hom_iff_isOpenImmersion_unit`.

**Sources**: [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*


### Frobenius Kernels and Verschiebung in Positive Characteristic

`PaperLib.AlgebraicGeometry.GroupScheme.FrobeniusVerschiebung` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GroupScheme/FrobeniusVerschiebung.lean) · 32 public theorems · 12 definitions · 968 lines

Over any scheme `S` of characteristic `p` (`(p : Γ(S, ⊤)) = 0` for a prime `p`), every group scheme `G : Grp (Over S)` admits the iterated relative Frobenius homomorphism `S.iterateRelativeFrobeniusGrpHom p hS n G : G ⟶ G^{(p^n)}` into its `n`-th Frobenius twist. Re-exporting the foundational iterated Frobenius kernel API from `PaperLib.AlgebraicGeometry.Scheme.Group.FrobeniusKernel`, this module develops normality, étale vanishing, Deligne torsion factorization, the Verschiebung homomorphism `V_{A/S}` on smooth 1-dimensional commutative group schemes, and concrete ordinary versus additive witnesses over `Spec 𝔽_p`:

1. **Iterated Frobenius kernels (`iterateFrobeniusKernel`, `frobeniusKernel`)**: categorical kernels of `F^n_{G/S}` and `F_{G/S}` in `Grp (Over S)` (re-exported from `PaperLib.AlgebraicGeometry.Scheme.Group.FrobeniusKernel`), together with unique factorization (`existsUnique_comp_iterateFrobeniusKernelι_iff`), normality (`IsMonHom.Normal`), level-`0` triviality (`iterateFrobeniusKernelZeroIso`), `@[simp]` naturality of level filtration (`iterateFrobeniusKernelInclusion_comp_map`), and étale vanishing when `G ⟶ S` is étale (`iterateFrobeniusKernelEtaleIso`).
2. **Smooth relative Frobenius degree and Deligne annihilation**: for `G` smooth of relative dimension `d` over `S`, `F_{G/S}` is an isogeny of constant degree `p ^ d` and `G[F]` has constant rank `p ^ d`. When `G` is commutative, every point of `G[F]` is annihilated by `p ^ d` (Deligne's rank theorem), giving a canonical monomorphic factorization `G[F] ⟶ G[p ^ d]`.
3. **Verschiebung for smooth 1-dimensional commutative group schemes (`verschiebungCommGrpHom`)**: defined as the factorization dual of `F_{A/S} : A ⟶ A^{(p)}`, satisfying both identities `F_{A/S} ≫ V_{A/S} = [p]_A` and `V_{A/S} ≫ F_{A/S} = [p]_{A^{(p)}}`, uniqueness, naturality in arbitrary homomorphisms `A ⟶ B`, compatibility with arbitrary base change `T ⟶ S`, and the constant-degree isogeny criterion.
4. **Ordinary versus additive witnesses over `Spec 𝔽_p`**: canonical untwisting isomorphism `frobeniusTwistSpecZModIso` on `Spec 𝔽_p`, `[Nontrivial]` 1-dimensional smooth commutative witnesses `𝔾_{a, 𝔽_p}` (with `[p] = 0`, `V = 0`, and `rk(𝔾_a[F]) = p`) and `𝔾_{m, 𝔽_p}` (with `V = θ_{𝔾_m}` an isomorphism of constant degree `1`, hence `V ≠ 0`).

**Main declarations**

- `TauCeti.GroupScheme.iterateFrobeniusKernel`, `TauCeti.GroupScheme.iterateFrobeniusKernelι`, `TauCeti.GroupScheme.frobeniusKernel`, `TauCeti.GroupScheme.frobeniusKernelι`, `TauCeti.GroupScheme.iterateFrobeniusKernelOneIso`
- `TauCeti.GroupScheme.iterateFrobeniusKernelPointsMulEquiv`, `TauCeti.GroupScheme.exists_comp_iterateFrobeniusKernelι_iff`, `TauCeti.GroupScheme.existsUnique_comp_iterateFrobeniusKernelι_iff`, `TauCeti.GroupScheme.normal_iterateFrobeniusKernelι`, `TauCeti.GroupScheme.instIsClosedImmersionIterateFrobeniusKernelι`
- `TauCeti.GroupScheme.iterateFrobeniusKernelZeroIso`, `TauCeti.GroupScheme.iterateFrobeniusKernelInclusion`, `TauCeti.GroupScheme.iterateFrobeniusKernelMap`, `TauCeti.GroupScheme.iterateFrobeniusKernelBaseChangeIso`, `TauCeti.GroupScheme.isIso_iterateRelativeFrobeniusGrpHom_of_etale`, `TauCeti.GroupScheme.iterateFrobeniusKernelEtaleIso`
- `TauCeti.GroupScheme.isogenyOfDegree_relativeFrobeniusGrpHom`, `TauCeti.GroupScheme.instIsUniversalHomeomorphismFrobeniusKernelHom`, `TauCeti.GroupScheme.finrank_frobeniusKernel_hom`, `TauCeti.GroupScheme.frobeniusKernel_pow_eq_one`, `TauCeti.GroupScheme.frobeniusKernelι_pow_eq_one`, `TauCeti.GroupScheme.frobeniusKernelToTorsion`
- `TauCeti.GroupScheme.verschiebungCommGrpHom`, `TauCeti.GroupScheme.relativeFrobeniusCommGrpHom_verschiebungCommGrpHom`, `TauCeti.GroupScheme.verschiebungCommGrpHom_relativeFrobeniusCommGrpHom`, `TauCeti.GroupScheme.eq_verschiebungCommGrpHom`, `TauCeti.GroupScheme.verschiebungCommGrpHom_naturality`, `TauCeti.GroupScheme.frobeniusTwistBaseChangeCommGrpIso`, `TauCeti.GroupScheme.verschiebungCommGrpHom_baseChange`, `TauCeti.GroupScheme.isogenyOfDegree_verschiebungCommGrpHom`
- `TauCeti.GroupScheme.frobeniusTwistSpecZModIso`, `TauCeti.GroupScheme.additiveCommGrpSpecZMod`, `TauCeti.GroupScheme.verschiebungCommGrpHom_additiveCommGrpSpecZMod`, `TauCeti.GroupScheme.multiplicativeCommGrpSpecZMod`, `TauCeti.GroupScheme.verschiebungCommGrpHom_multiplicativeCommGrpSpecZMod`, `TauCeti.GroupScheme.verschiebungCommGrpHom_multiplicativeCommGrpSpecZMod_ne_zero`

**Sources**: [Oort 1966](https://doi.org/10.1007/bfb0097479), *Commutative group schemes*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Oda 1969](https://doi.org/10.24033/asens.1175), *The first de Rham cohomology group and Dieudonné modules*


### Geometric Connectedness from a Rational Section and Construction of `G⁰`

`PaperLib.AlgebraicGeometry.GroupScheme.IdentityComponent.Construction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GroupScheme/IdentityComponent/Construction.lean) · 16 public theorems · 5 definitions · 530 lines

This module proves geometric connectedness of connected schemes over a field admitting a rational section (Stacks Tag 04KV) with fiber-product corollaries, records local connectedness of schemes locally of finite type over locally Noetherian bases, and constructs the open, closed, connected, geometrically connected, normal identity-component subgroup scheme `G⁰ ⟶ G` of any locally connected group scheme `G` over a field `K`.

**Main declarations**

- `AlgebraicGeometry.geometricallyConnected_of_connectedSpace_of_section`, `AlgebraicGeometry.connectedSpace_iff_geometricallyConnected_of_section`, `AlgebraicGeometry.connectedSpace_pullback_of_section_left`, `AlgebraicGeometry.connectedSpace_pullback_of_section_right`
- `CategoryTheory.Over.instLocallyConnectedSpaceLeft`, `TauCeti.GroupScheme.locallyConnectedSpace_of_locallyOfFiniteType`, `TauCeti.GroupScheme.connectedSpace_iff_geometricallyConnected`
- `TauCeti.GroupScheme.identityComponentOpen`, `TauCeti.GroupScheme.identityComponent`, `TauCeti.GroupScheme.identityComponentι`, `TauCeti.GroupScheme.isOpenImmersion_identityComponentι`, `TauCeti.GroupScheme.isClosedImmersion_identityComponentι`, `TauCeti.GroupScheme.connectedSpace_identityComponent`, `TauCeti.GroupScheme.geometricallyConnected_identityComponent`, `TauCeti.GroupScheme.isCommMonObj_identityComponent`, `TauCeti.GroupScheme.unique_grpObj_identityComponent`, `TauCeti.GroupScheme.normal_identityComponentι`

**Sources**: [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


### Open Subgroup Schemes and Automatic Clopenness over a Field

`PaperLib.AlgebraicGeometry.GroupScheme.IdentityComponent.OpenSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GroupScheme/IdentityComponent/OpenSubgroup.lean) · 31 public theorems · 9 definitions · 527 lines

This module develops open-immersion lifts in `Over S`, open subgroup schemes `OpenSubgroupScheme G` over arbitrary base schemes (with isomorphism transport and base change), the open-subgroup criterion equipping an open subscheme closed under identity, multiplication, and inversion with its unique compatible group-scheme structure, and automatic closedness of open subgroup schemes over a field together with the canonical embedding `OpenSubgroupScheme.toClosedSubgroupScheme`.

**Main declarations**

- `TauCeti.openImmersionOverLift`, `TauCeti.openSubgroupMorphismProperty`, `TauCeti.OpenSubgroupScheme`, `TauCeti.OpenSubgroupScheme.mapIso`, `TauCeti.OpenSubgroupScheme.baseChange`, `TauCeti.OpenSubgroupScheme.toClosedSubgroupScheme`
- `TauCeti.GroupScheme.grpObjOfOpenImmersion`, `TauCeti.GroupScheme.exists_grpObj_isMonHom_iff_range_subset`, `TauCeti.GroupScheme.eq_grpObjOfOpenImmersion`, `TauCeti.GroupScheme.isCommMonObj_grpObjOfOpenImmersion`, `TauCeti.GroupScheme.isClosedImmersion_of_isOpenImmersion_grpHom`, `TauCeti.GroupScheme.isClopen_range_of_isOpenImmersion_grpHom`

**Sources**: [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*


### Minimality, Universal Property, Base Change, and Rational Witnesses for `G⁰`

`PaperLib.AlgebraicGeometry.GroupScheme.IdentityComponent.UniversalProperty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GroupScheme/IdentityComponent/UniversalProperty.lean) · 25 public theorems · 7 definitions · 525 lines

This module packages the identity component `G⁰` of a locally connected group scheme `G` over a field `K` as an open and closed subgroup scheme (`identityComponentOpenSubgroup`, `identityComponentClosedSubgroup`), proves minimality among open subgroup schemes (`OrderBot (OpenSubgroupScheme G)` and `existsUnique_identityComponent_lift`), establishes the universal property for homomorphisms from connected group schemes (`liftToIdentityComponent` and `identityComponentIsoOfConnectedOpenSubgroup`), characterizes connectedness and geometric connectedness via `IsIso (identityComponentι G)`, proves field-extension base-change invariance (`identityComponentBaseChangeIso`), and constructs nontrivial connected and disconnected rational witnesses using `𝔾_{m, ℚ}` and `μ_{2, ℚ}`.

**Main declarations**

- `TauCeti.GroupScheme.identityComponentOpenSubgroup`, `TauCeti.GroupScheme.identityComponentClosedSubgroup`, `TauCeti.GroupScheme.identityComponentLift`, `TauCeti.GroupScheme.existsUnique_identityComponent_lift`, `TauCeti.GroupScheme.instOrderBotOpenSubgroupScheme`
- `TauCeti.GroupScheme.liftToIdentityComponent`, `TauCeti.GroupScheme.existsUnique_liftToIdentityComponent`, `TauCeti.GroupScheme.identityComponentIsoOfConnectedOpenSubgroup`
- `TauCeti.GroupScheme.isIso_identityComponentι_iff_connectedSpace`, `TauCeti.GroupScheme.isIso_identityComponentι_iff_geometricallyConnected`, `TauCeti.GroupScheme.identityComponentBaseChangeIso`
- `TauCeti.GroupScheme.nontrivial_multiplicativeGroupScheme_rat`, `TauCeti.GroupScheme.connectedSpace_multiplicativeGroupScheme_rat`, `TauCeti.GroupScheme.isIso_identityComponentι_multiplicativeGroupScheme_rat`, `TauCeti.GroupScheme.not_connectedSpace_rootsOfUnity_two_rat`, `TauCeti.GroupScheme.nontrivial_rootsOfUnity_two_rat`, `TauCeti.GroupScheme.identityComponentRootsOfUnityTwoRatIso`

**Sources**: [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


### Open Subgroup Semilattices, Identity-Component Functoriality, and Étale Triviality

`PaperLib.AlgebraicGeometry.GroupScheme.OpenSubgroupLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GroupScheme/OpenSubgroupLattice.lean) · 35 public theorems · 4 definitions · 538 lines

For any group scheme `G : Grp (Over S)` over an arbitrary base scheme `S`, the morphism property `TauCeti.openSubgroupMorphismProperty S` contains identities, is closed under composition, and is stable under base change in `Grp (Over S)`. Consequently, `TauCeti.OpenSubgroupScheme G` carries:

1. A bounded-above meet-semilattice structure (`OrderTop`, `SemilatticeInf`) via scheme-theoretic intersection `(P₁ ⊓ P₂).1 = P₁.1 ⊓ P₂.1`, together with contravariant pullback preimages `OpenSubgroupScheme.comap f` along arbitrary homomorphisms `f : G ⟶ H` preserving `⊤` and `⊓` and characterized on `Z`-valued points in `Over S` (generalizing the subobject semilattice and preimage theory of `\label{thm:gs-closed-subgroup-semilattice}` to `OpenSubgroupScheme`).
2. Over any base field `K`, automatic separatedness `instIsSeparatedGrpSpecField`, a `BoundedOrder` structure when `G.X.left` is locally connected (with bottom element `⊥ = identityComponentOpenSubgroup G`), compatibility of the clopen subgroup embedding `OpenSubgroupScheme.toClosedSubgroupScheme` with `⊤`, `⊓`, and `comap`, and the sharp bottom characterization `toClosedSubgroupScheme ⊥ = ⊥ ↔ IsOpenImmersion η[G.X].left` (hence `↔ Etale G.X.hom` when `G` is flat and locally of finite presentation over `Spec K`).
3. Functoriality `TauCeti.GroupScheme.identityComponentMap` of `G ↦ G⁰` with respect to arbitrary homomorphisms `f : G ⟶ H` of locally connected group schemes over `Spec K`, general triviality `TauCeti.GroupScheme.identityComponentEtaleIso : identityComponent G ≅ Grp.trivial _` for any étale group scheme over `Spec K`, and `[Nontrivial]` separation witnesses contrasting `μ_{2, ℚ}` (`⊥ < ⊤` in `OpenSubgroupScheme`, `toClosedSubgroupScheme ⊥ = ⊥`) with `𝔾_{m, ℚ}` (`⊥ = ⊤` in `OpenSubgroupScheme`, `toClosedSubgroupScheme ⊥ = ⊤ ≠ ⊥`).

**Main declarations**

- `TauCeti.OpenSubgroupScheme.instOrderTop`, `TauCeti.OpenSubgroupScheme.instSemilatticeInf`, `TauCeti.OpenSubgroupScheme.instBoundedOrder`.
- `TauCeti.OpenSubgroupScheme.comap`, `TauCeti.OpenSubgroupScheme.comap_inf`, `TauCeti.OpenSubgroupScheme.toClosedSubgroupScheme_inf`, `TauCeti.OpenSubgroupScheme.toClosedSubgroupScheme_comap`, `TauCeti.OpenSubgroupScheme.toClosedSubgroupScheme_bot_eq_bot_iff_etale`.
- `TauCeti.GroupScheme.identityComponentMap`, `TauCeti.GroupScheme.identityComponentIsoOfIso`, `TauCeti.GroupScheme.identityComponentEtaleIso`, `TauCeti.GroupScheme.instNontrivialOpenSubgroupSchemeRootsOfUnityTwoRat`, `TauCeti.GroupScheme.toClosedSubgroupScheme_bot_ne_bot_multiplicativeGroupScheme_rat`.

**Sources**: [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*


### Raynaud Vector Space Schemes, Fundamental Characters, and Twisted Cyclic Orders

`PaperLib.AlgebraicGeometry.GroupScheme.RaynaudVectorScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GroupScheme/RaynaudVectorScheme.lean) · 83 public theorems · 30 definitions · 1,156 lines

Paper-independent algebraic and scheme-theoretic foundations for finite flat `𝔽_q`-vector space schemes and twisted cyclic orders:

1. Graded root algebra `PiAlgebra R ϖ d` (`piGen`, `piGen_pow`, `piPowerBasis`) and twisted cyclic order `CyclicOrder S σ ϖ n hσ_pow hσ_ϖ` (`instRing`, `ofCoeff`, `pi`, `pi_pow`, `pi_mul_ofCoeff`).
2. Fundamental characters `IsFundamentalCharacter`, `fundamentalCharRingHom`, Frobenius powers `frobeniusPow`, characteristic-`p` closure `isFundamentalCharacter_frobeniusPow`, and `IsSubfieldLinearFundamental`.
3. Raynaud ideals and algebras (`RaynaudCyclicIdeal`, `RaynaudAlgebra`, `raynaudGen`, `raynaudGen_pow`, `raynaudAugIdeal`), tuple equivalence (`RaynaudTupleEquiv`, `raynaudTupleEquiv_equivalence`, `raynaudAlgebraEquivOfTupleEquiv`), cyclic product (`raynaudCyclicProduct`, `raynaudCyclicProduct_mul_of_units`, `raynaudGen_pow_full`), and scheme-theoretic presentations `RaynaudPresentation` on canonical `InvertibleSheaf`.
4. Positive and negative witnesses under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`piPoly`, `piPoly_def`, `piPoly_monic`, `piPoly_natDegree`, `PiAlgebra`, `piGen`, `piGen_def`, `piGen_pow`, `piPowerBasis`, `piPowerBasis_def`, `piPowerBasis_gen`, `piPowerBasis_dim`, `piAlgebra_free`, `piAlgebra_finite`, `CyclicOrder`, `zero_coeff`, `one_coeff`, `add_coeff`, `neg_coeff`, `sub_coeff`, `mul_coeff`, `ofCoeff`, `pi`, `ofCoeff_def`, `ofCoeff_coeff`, `pi_def`, `pi_coeff_of_one_lt`, `pi_pow`, `pi_mul_ofCoeff`, `extendByZero`, `extendByZero_def`, `extendByZero_zero`, `extendByZero_of_ne_zero`, `extendByZero_units`, `extendByZero_one`, `extendByZero_mul`, `IsFundamentalCharacter`, `isFundamentalCharacter_def`, `isFundamentalCharacter_iff_exists_ringHom`, `fundamentalCharRingHom` …

**Sources**: [Oort 1966](https://doi.org/10.1007/bfb0097479), *Commutative group schemes*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Raynaud 1974](https://doi.org/10.24033/bsmf.1779), *Schémas en groupes de type (p, …, p)*


