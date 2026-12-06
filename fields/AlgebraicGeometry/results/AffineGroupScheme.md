# Affine Group Scheme

Area `PaperLib.AlgebraicGeometry.AffineGroupScheme` of DeepMind's PaperLib: 8 modules, 284 public theorems, 130 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CharacterPairing` | 52 | Character and Cocharacter Pairings and Semisimple Character Vanishing for Affine Group Schemes |
| `LimitsDescent` | 52 | Finite Limits, Coordinate Hopf Colimits, and Faithfully Flat Descent for Affine Group Schemes |
| `LinearRepresentation` | 30 | Linear Representations, Unipotent Embeddings, and Reductivity Dichotomy for Affine Group Schemes |
| `ReductiveTaxonomy` | 35 | Torus Recognition and the Reductive–Semisimple–Simply-Connected–Adjoint Taxonomy |
| `SubgroupLattice` | 48 | Complete Subgroup Lattices, Normal Coinvariant Quotients, Center, and Derived Subgroup |
| `WeilRestriction/Adjunction` | 9 | Scheme-Theoretic Weil Restriction Adjunction and Relative Scheme-Valued Points |
| `WeilRestriction/Basic` | 39 | Coordinate Weil Restriction Adjunction and Finitely Presented Affine Group Schemes |
| `WeilRestriction/Regularity` | 19 | Regularity Preservation and Torus Separation Witnesses for Weil Restriction |

### Character and Cocharacter Pairings and Semisimple Character Vanishing for Affine Group Schemes

`PaperLib.AlgebraicGeometry.AffineGroupScheme.CharacterPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineGroupScheme/CharacterPairing.lean) · 52 public theorems · 30 definitions · 954 lines

1. **Intrinsic characters, group-like classification, and cocharacters**: `Character R G` bundles morphisms `G ⟶ multiplicativeGroupObj R` with a commutative group law agreeing pointwise on `Spec A`-points (`Character.evalPoints_mul`), contravariant functoriality `characterMap`, and `characterMulEquivGroupLike : Character R G ≃* GroupLike R O(G)` via `fundamentalGroupLike R`. Over connected `Spec R`, `characterMultiplicativeGroupMulEquiv` identifies `Character R (multiplicativeGroupObj R)` with `Multiplicative ℤ` via `powEndGroupSchemeMap`, and `Cocharacter R G` forms an abelian group when `[IsCommMonObj G.obj.X]`.

**Main declarations**

- `TauCeti.AffineGroupSchemeCat`: `multiplicativeGroupObj`, `Character`, `Character.evalPoints`, `characterMulEquivGroupLike`, `characterMap`, `fundamentalGroupLike`, `characterMultiplicativeGroupMulEquiv`, `Cocharacter`, `instCommGroupCocharacter`, `cocharacterCompCharacter`
- `TauCeti.MultiplicativeTypeAffineGroupSchemeCat`: `coordinateHopfAlg`, `geometricCharacterGroup`, `additiveCharacterGroup`, `geometricFiberGroupScheme`, `cocharacterLattice`, `geometricCharacterGroupSchemeMap`, `cocharacterLatticeLinearEquivDual`, `cocharacterGaloisRepresentation`, `characterCocharacterPairing`, `multiplicativeGroupObj`
- `TauCeti`: `subsingleton_hom_of_semisimple_of_isCommMonObj`, `hom_eq_one_of_semisimple_of_isCommMonObj`, `grpHom_eq_one_of_semisimple_of_isAffine_of_isCommMonObj`, `instSubsingletonCharacterSemisimple`, `character_eq_one_of_semisimple`

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*


### Finite Limits, Coordinate Hopf Colimits, and Faithfully Flat Descent for Affine Group Schemes

`PaperLib.AlgebraicGeometry.AffineGroupScheme.LimitsDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineGroupScheme/LimitsDescent.lean) · 52 public theorems · 18 definitions · 965 lines

Over any commutative ring `S`, this module establishes the finite-limit completeness of the category `TauCeti.AffineGroupSchemeCat S` of affine group schemes over `Spec S`, the dual finite-colimit cocompleteness of `CommHopfAlgCat R`, and scheme-side faithfully flat Amitsur descent:

1. **Creation and preservation of finite limits**: internal group objects `Grp C` in any cartesian monoidal category with finite limits admit all finite limits, created and preserved by `Grp.forget C`. Identifying `TauCeti.affineGroupSchemeProperty S` with the inverse image of `(algSpec S).essImage` along `Grp.forget (Over (Spec S))` shows that `affineGroupSchemeProperty` is closed under all finite limits, contains `Grp.trivial (Over (Spec S))`, and is closed under kernels, with explicit underlying-scheme isomorphisms for products, pullbacks, equalizers, and kernels in `AffineGroupSchemeCat S`.
2. **Finite colimits in `CommHopfAlgCat R`**: transporting `HasFiniteLimits` across `TauCeti.commHopfAlgCatOpEquivAffineGroupSchemeCat` equips `CommHopfAlgCat R` with all finite colimits, complemented by explicit colimit witnesses identifying `CommHopfAlgCat.of R R` as initial and `K ⧸ equalizerHopfIdeal f g` as the coequalizer of `f, g : H ⟶ K`.
3. **Scheme-side faithfully flat Amitsur descent**: for any affine group scheme `G` over `Spec R` and any tower `R → A → B` of commutative rings, `schemeDescentSubgroup R G A B` cuts out the `B`-points equalizing `includeLeft, includeRight : B →ₐ[R] B ⊗[A] B`; when `B` is faithfully flat over `A`, `schemeFaithfullyFlatDescentMulEquiv R G A B` identifies `A`-points naturally and multiplicatively with `schemeDescentSubgroup R G A B`.
4. **Torsion kernels and `[Nontrivial]` witnesses**: over any commutative ring `R`, `μ_{n, R}` is isomorphic to `kernel (powEndGroupSchemeMap n)`, non-zero over any `[Nontrivial R]` for `n ≥ 2` and zero at `n = 1`, with `Nat.card = 2` on `μ_{2, ℚ}(Spec ℚ)` and positive/negative descent witnesses over `ℚ → ℚ × ℚ`.

**Main declarations**

- `CategoryTheory.instHasFiniteLimitsGrp`, `CategoryTheory.instCreatesFiniteLimitsGrpForget`, `CategoryTheory.instPreservesFiniteLimitsGrpForget`.
- `TauCeti.instIsClosedUnderFiniteLimitsAffineGroupSchemeProperty`, `TauCeti.instContainsZeroAffineGroupSchemeProperty`, `TauCeti.instIsClosedUnderKernelsAffineGroupSchemeProperty`.
- `TauCeti.AffineGroupSchemeCat.trivialObj`, `TauCeti.AffineGroupSchemeCat.isZero_trivialObj`, `TauCeti.AffineGroupSchemeCat.prodSchemeIso`, `TauCeti.AffineGroupSchemeCat.pullbackSchemeIso`, `TauCeti.AffineGroupSchemeCat.equalizerSchemeIso`, `TauCeti.AffineGroupSchemeCat.kernelObjIso`, `TauCeti.AffineGroupSchemeCat.kernelSchemeIso`.
- `TauCeti.CommHopfAlgCat.instHasFiniteColimits`, `TauCeti.CommHopfAlgCat.isInitialBase`, `TauCeti.CommHopfAlgCat.equalizerCofork`, `TauCeti.CommHopfAlgCat.isColimitEqualizerCofork`.
- `AlgebraicGeometry.instIsOverSpecMapAlgebraMap`, `TauCeti.AffineGroupSchemeCat.schemeDescentSubgroup`, `TauCeti.AffineGroupSchemeCat.schemeFaithfullyFlatDescentMulEquiv`, `TauCeti.AffineGroupSchemeCat.schemeFaithfullyFlatDescentMulEquiv_naturality`.
- `TauCeti.AffineGroupSchemeCat.rootsOfUnityGroupSchemeIsoKernelPowEnd`, `TauCeti.AffineGroupSchemeCat.not_isZero_rootsOfUnityGroupScheme`, `TauCeti.AffineGroupSchemeCat.not_isZero_kernel_powEndGroupSchemeMap`, `TauCeti.AffineGroupSchemeCat.isZero_rootsOfUnityGroupScheme_one`, `TauCeti.AffineGroupSchemeCat.isZero_kernel_powEndGroupSchemeMap_one`, `TauCeti.AffineGroupSchemeCat.natCard_ratPoints_rootsOfUnityGroupScheme_two`, `TauCeti.AffineGroupSchemeCat.exists_ne_one_mem_schemeDescentSubgroup_ratProd`, `TauCeti.AffineGroupSchemeCat.exists_notMem_schemeDescentSubgroup_ratProd`.

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*


### Linear Representations, Unipotent Embeddings, and Reductivity Dichotomy for Affine Group Schemes

`PaperLib.AlgebraicGeometry.AffineGroupScheme.LinearRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineGroupScheme/LinearRepresentation.lean) · 30 public theorems · 13 definitions · 680 lines

This module develops the intrinsic representation-theoretic, unipotent, and linear-reductivity interfaces on `TauCeti.AffineGroupSchemeCat` and `TauCeti.FiniteTypeAffineGroupSchemeCat` across the affine group-scheme anti-equivalence:

1. **Intrinsic point-representation and comodule categories and `GL_n` basis correspondence**: defines `TauCeti.AffineGroupSchemeCat.PointRepresentationCat`, `TauCeti.AffineGroupSchemeCat.ComoduleCat`, `TauCeti.AffineGroupSchemeCat.FGPointRepresentationCat`, and `TauCeti.AffineGroupSchemeCat.FGComoduleCat` directly on an affine group scheme `G`, establishes `TauCeti.AffineGroupSchemeCat.pointRepresentationEquivComodule` and `TauCeti.AffineGroupSchemeCat.fgPointRepresentationEquivFGComodule`, builds the basis correspondence `TauCeti.AffineGroupSchemeCat.comoduleEquivGeneralLinearHom` with its closed-immersion faithfulness criterion `TauCeti.AffineGroupSchemeCat.isFaithful_comoduleEquivGeneralLinearHom_symm_iff`, and records `TauCeti.FiniteTypeAffineGroupSchemeCat.exists_isClosedImmersion_generalLinear`.
2. **Upper-unitriangular embedding characterization, closed-subgroup closure, and characteristic-zero connectedness of smooth unipotent affine group schemes**: proves the upper-unitriangular embedding criterion over algebraically closed fields, closure of geometric unipotence and smooth unipotence along closed immersions over arbitrary fields, and geometric connectedness `TauCeti.geometricallyConnected_of_smoothUnipotentAffineGroupSchemeProperty` (with its `TauCeti.SmoothUnipotentAffineGroupSchemeCat` instance) in characteristic zero.
3. **Linear reductivity versus smooth unipotence dichotomy over arbitrary fields and `[Nontrivial]` witnesses**: descends triviality of the augmentation ideal from the algebraic closure along faithful flatness to show over any field `k` that a finite-type affine group scheme satisfying both `TauCeti.linearlyReductiveAffineGroupSchemeProperty` and `TauCeti.smoothUnipotentAffineGroupSchemeProperty` has coordinate counit a `BialgEquiv` onto `k`, is a zero object in `Grp (Over (Spec k))` isomorphic to `Grp.trivial`, and has subsingleton `A`-points for every commutative `k`-algebra `A`; exhibits `𝔾_{a, ℚ}` and `𝔾_{m, ℚ}` as `[Nontrivial]` separating witnesses in `TauCeti.FiniteTypeAffineGroupSchemeCat`.

**Main declarations**

- `TauCeti.AffineGroupSchemeCat.PointRepresentationCat`, `TauCeti.AffineGroupSchemeCat.ComoduleCat`, `TauCeti.AffineGroupSchemeCat.FGPointRepresentationCat`, `TauCeti.AffineGroupSchemeCat.FGComoduleCat`
- `TauCeti.AffineGroupSchemeCat.pointRepresentationEquivComodule`, `TauCeti.AffineGroupSchemeCat.fgPointRepresentationEquivFGComodule`
- `TauCeti.AffineGroupSchemeCat.comoduleEquivGeneralLinearHom`, `TauCeti.AffineGroupSchemeCat.comoduleEquivGeneralLinearHom_apply`, `TauCeti.AffineGroupSchemeCat.comoduleEquivGeneralLinearHom_symm_apply`, `TauCeti.AffineGroupSchemeCat.isFaithful_comoduleEquivGeneralLinearHom_symm_iff`
- `TauCeti.FiniteTypeAffineGroupSchemeCat.exists_isClosedImmersion_generalLinear`
- `TauCeti.geometricallyUnipotent_coordinate_of_isClosedImmersion`, `TauCeti.smoothUnipotentAffineGroupSchemeProperty_of_isClosedImmersion`, `TauCeti.smoothUnipotentAffineGroupSchemeProperty_iff_exists_upperUnitriangular`, `TauCeti.geometricallyConnected_of_smoothUnipotentAffineGroupSchemeProperty`, `TauCeti.instGeometricallyConnectedSmoothUnipotentAffineGroupSchemeCat`
- `TauCeti.counitBialgEquivOfLinearlyReductiveOfSmoothUnipotent`, `TauCeti.isZero_of_linearlyReductive_of_smoothUnipotent`, `TauCeti.isoTrivialOfLinearlyReductiveOfSmoothUnipotent`, `TauCeti.subsingleton_points_of_linearlyReductive_of_smoothUnipotent`
- `TauCeti.additiveFiniteTypeGroupScheme`, `TauCeti.multiplicativeFiniteTypeGroupScheme`

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*


### Torus Recognition and the Reductive–Semisimple–Simply-Connected–Adjoint Taxonomy

`PaperLib.AlgebraicGeometry.AffineGroupScheme.ReductiveTaxonomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineGroupScheme/ReductiveTaxonomy.lean) · 35 public theorems · 14 definitions · 856 lines

This module develops scheme-side torus recognition criteria, multiplicative-type linear reductivity, and the reductive–semisimple–simply-connected–adjoint taxonomy of finite-type affine group schemes over fields, together with concrete `[Nontrivial]` separation witnesses over `ℚ`:

1. **Scheme-side torus recognition and multiplicative-type linear reductivity**: transports `IsCommMonObj`, `GeometricallyReduced`, and geometrically semisimple points across `Spec` to characterize tori over any field `k` via multiplicative type + geometric connectedness + geometric reducedness, or (under geometric reducedness and connectedness, in particular smoothness) commutativity + geometrically semisimple points. Proves linear reductivity of groups of multiplicative type (`multiplicativeTypeToLinearlyReductiveFunctor`) and separates multiplicative type from tori over `ℚ` via `μ_{2, ℚ}` and `𝔾_{m, ℚ}`.
2. **Reductive–semisimple–simply-connected–adjoint hierarchy and rank-`n` separation**: re-exports the reductive, semisimple, simply-connected, and adjoint interfaces alongside `reductiveToLinearlyReductiveFunctor` in characteristic zero. Bundles `SL_{n, k}` and `PGL_{n, k}` in `SemisimpleAffineGroupSchemeCat k` over every field `k` and rank `n : ℕ`, proves `PGL_{n, k}` is adjoint for all `k, n` and `SL_{n, k}` is simply connected for `n ≤ 1`, and separates over `ℚ`: `SL_{2, ℚ}` is semisimple yet not adjoint, `PGL_{2, ℚ}` is adjoint yet not simply connected, and `𝔾_{m, ℚ}` is reductive yet not semisimple.

**Main declarations**

- `TauCeti.commMonObjAffineGroupSchemeProperty`, `geometricallyReducedAffineGroupSchemeProperty`, `geometricallySemisimplePointsAffineGroupSchemeProperty`, `isCommMonObj_iff_isCocomm_coordinate`
- `TauCeti.torusAffineGroupSchemeProperty_iff_multiplicativeType_connected_reduced`, `torusAffineGroupSchemeProperty_iff_isCommMonObj_and_geometricallySemisimplePoints`, `torusAffineGroupSchemeProperty_iff_isCommMonObj_semisimplePoints_of_smooth`
- `TauCeti.multiplicativeTypeAffineGroupSchemeProperty.linearlyReductive`, `multiplicativeTypeToLinearlyReductiveFunctor`, `reductiveToLinearlyReductiveFunctor`, `AffineGroupSchemeCat.multiplicativeFiniteTypeObj`, `rootsOfUnityFiniteTypeObj`
- `TauCeti.slSemisimpleObj`, `pglSemisimpleObj`, `pglSemisimpleObjGrpIso`, `adjointSemisimpleAffineGroupSchemeProperty_pglSemisimpleObj`, `simplyConnectedSemisimpleAffineGroupSchemeProperty_slSemisimpleObj_of_le_one`, `not_adjointSemisimpleAffineGroupSchemeProperty_slSemisimpleObj_two_rat`, `not_simplyConnectedSemisimpleAffineGroupSchemeProperty_pglSemisimpleObj_two_rat`, `not_semisimpleAffineGroupSchemeProperty_multiplicativeFiniteTypeObj_rat`

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*


### Complete Subgroup Lattices, Normal Coinvariant Quotients, Center, and Derived Subgroup

`PaperLib.AlgebraicGeometry.AffineGroupScheme.SubgroupLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineGroupScheme/SubgroupLattice.lean) · 48 public theorems · 17 definitions · 970 lines

For a Hopf algebra `H` over a commutative ring `R`, `TauCeti.HopfIdeal R H` is bounded above by `augmentation R H` and admits arbitrary suprema on underlying ideals, forming a complete lattice. For `G : TauCeti.AffineGroupSchemeCat (CommRingCat.of R)` with intrinsic coordinate Hopf algebra `O(G) = coordinateHopfAlgebra R G`, transporting `CommHopfAlgCat.hopfIdealOrderIsoClosedSubgroup` yields `(HopfIdeal R O(G))ᵒᵈ ≃o ClosedSubgroupScheme G.obj` and a scoped `CompleteLattice` whose `⊤`, `⊥`, and `⊓` agree on `Subobject G.obj`, together with point and categorical characterizations of `IsNormalClosedSubgroup`.

**Main declarations**

- `TauCeti.HopfIdeal.instTop`, `instOrderTop`, `instCompleteLattice`: complete Hopf-ideal lattice.
- `TauCeti.AffineGroupSchemeCat.coordinateHopfAlgebra`, `hopfIdealOrderIsoClosedSubgroup`, `instCompleteLatticeClosedSubgroup`, `IsNormalClosedSubgroup`, `IsCentralClosedSubgroup`: subgroup lattice, subobject compatibility, normality, and centrality.
- `TauCeti.AffineGroupSchemeCat.coinvariantsQuotientObj`, `smooth_coinvariantsQuotientObj`, `coinvariantsQuotientπ`, `isShortExact_coinvariants_coordinate`, `isCentralIsogeny_coinvariantsQuotientπ`: smooth normal quotients and central isogenies.
- `TauCeti.AffineGroupSchemeCat.derivedClosedSubgroup`, `centerClosedSubgroup`, `le_centerClosedSubgroup_iff`, `mem_centerClosedSubgroupPoints_iff`, `derivedClosedSubgroup_eq_bot_iff`, `centerClosedSubgroup_eq_top_iff`: `[G, G]`, `Z(G)`, universal centrality, commutativity equivalences, and `ℚ`-witnesses.

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*


### Scheme-Theoretic Weil Restriction Adjunction and Relative Scheme-Valued Points

`PaperLib.AlgebraicGeometry.AffineGroupScheme.WeilRestriction.Adjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineGroupScheme/WeilRestriction/Adjunction.lean) · 9 public theorems · 15 definitions · 368 lines

For a finite projective ring homomorphism `A → B`, this module constructs the scheme-theoretic base change and Weil restriction functors on `TauCeti.FinitelyPresentedAffineGroupSchemeCat`, establishes their adjunction, and identifies relative `Spec T`-valued scheme points:

1. **Base change and Weil restriction adjunction**: restricts `AffineGroupSchemeCat.baseChangeFunctor` to `FinitelyPresentedAffineGroupSchemeCat.baseChangeFunctor`, identifies it with coordinate scalar extension (`hopfSpecBaseChangeNatIso`, `baseChangeCoordinateNatIso`), constructs `weilRestrictionFunctor` via the finitely presented Hopf-spectrum anti-equivalence, and assembles `baseChangeWeilRestrictionAdjunction : baseChangeFunctor A B ⊣ weilRestrictionFunctor A B` together with its unit `weilRestrictionUnit`, counit `weilRestrictionCounit`, naturality laws, and both triangle identities.
2. **Relative scheme-valued points**: constructs the coordinate and Weil-restriction Hopf-spectrum group-object comparisons (`coordinateHopfSpecGrpIso`, `weilRestrictionHopfSpecGrpIso`) and proves the multiplicative equivalence `weilRestrictionSchemePointsMulEquiv` identifying `Spec T`-points of `Res_{B/A}(G)` over `Spec A` with `Spec (B ⊗[A] T)`-points of `G` over `Spec B`.

**Main declarations**

- `TauCeti.finitelyPresentedAffineGroupSchemeProperty_baseChange`
- `TauCeti.FinitelyPresentedAffineGroupSchemeCat.baseChangeFunctor`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.hopfSpecBaseChangeNatIso`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.baseChangeCoordinateNatIso`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.weilRestrictionFunctor`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.baseChangeWeilRestrictionAdjunction`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.weilRestrictionUnit`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.weilRestrictionCounit`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.weilRestriction_left_triangle`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.weilRestriction_right_triangle`
- `TauCeti.FinitelyPresentedAffineGroupSchemeCat.coordinateHopfSpecGrpIso`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.schemePointsMulEquivOfGrpIso`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.coordinateSchemePointsMulEquiv`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.weilRestrictionHopfSpecGrpIso`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.weilRestrictionSchemePointsMulEquiv`

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*


### Coordinate Weil Restriction Adjunction and Finitely Presented Affine Group Schemes

`PaperLib.AlgebraicGeometry.AffineGroupScheme.WeilRestriction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineGroupScheme/WeilRestriction/Basic.lean) · 39 public theorems · 18 definitions · 652 lines

Let $A \to B$ be a finite projective homomorphism of commutative rings, and let $H$ be a finitely presented commutative $B$-bialgebra or $B$-Hopf algebra. This module sets up the coordinate-side adjunction for `TauCeti.Algebra.WeilRestriction A B H` and restricts the affine Hopf-spectrum anti-equivalence to finitely presented objects:

1. **Bialgebraic universal point and coordinate adjunction**: upgrades `universalPoint A B H` to a $B$-bialgebra homomorphism (`universalPointBialgHom`), upgrades `homEquiv` to a natural equivalence of bialgebra homomorphisms (`bialgHomEquiv`), and proves naturality in both arguments and both triangle identities against `diagonal`.
2. **Finitely presented categories and restricted anti-equivalence**: defines `FinitelyPresentedCommHopfAlgCat` and `FinitelyPresentedAffineGroupSchemeCat`, constructs `FinitelyPresentedCommHopfAlgCat.baseChangeFunctor`, `FinitelyPresentedCommHopfAlgCat.weilRestrictionFunctor`, and the coordinate adjunction `FinitelyPresentedCommHopfAlgCat.weilRestrictionBaseChangeAdjunction`, and restricts the affine Hopf-spectrum anti-equivalence to `finitelyPresentedCommHopfAlgCatOpEquivFinitelyPresentedAffineGroupSchemeCat`.

**Main declarations**

- `TauCeti.Algebra.WeilRestriction.universalPointBialgHom`, `TauCeti.Algebra.WeilRestriction.bialgHomEquiv`, `TauCeti.Algebra.WeilRestriction.diagonal_comp_mapBialgHom_universalPointBialgHom`, `TauCeti.Algebra.WeilRestriction.map_diagonal_comp_universalPointBialgHom`
- `TauCeti.finitelyPresentedCommHopfAlgProperty`, `TauCeti.FinitelyPresentedCommHopfAlgCat`, `TauCeti.FinitelyPresentedCommHopfAlgCat.baseChangeFunctor`, `TauCeti.FinitelyPresentedCommHopfAlgCat.weilRestrictionFunctor`, `TauCeti.FinitelyPresentedCommHopfAlgCat.weilRestrictionBaseChangeAdjunction`
- `TauCeti.finitelyPresentedAffineGroupSchemeProperty`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat`, `TauCeti.finitelyPresentedCommHopfAlgCatOpEquivFinitelyPresentedAffineGroupSchemeCat`, `TauCeti.finitelyPresented_objectProperty_iff_coordinate`

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*


### Regularity Preservation and Torus Separation Witnesses for Weil Restriction

`PaperLib.AlgebraicGeometry.AffineGroupScheme.WeilRestriction.Regularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineGroupScheme/WeilRestriction/Regularity.lean) · 19 public theorems · 5 definitions · 543 lines

For a finite projective ring homomorphism `A → B`, this module proves preservation laws for `TauCeti.FinitelyPresentedAffineGroupSchemeCat.weilRestrictionFunctor A B` and exhibits geometric connectedness and torsion-separation witnesses on `Res_{B/A}(𝔾_{m, B})`:

1. **Coordinate characterizations**: characterizes étaleness (`etale_iff_algebraEtale_coordinate_finitelyPresented`), commutativity (`isCommMonObj_iff_isCocomm_coordinate_finitelyPresented`), smoothness (`smooth_iff_algebraSmooth_coordinate_finitelyPresented`), and closed immersions (`isClosedImmersion_iff_surjective_coordinate`) of finitely presented affine group schemes in terms of their coordinate Hopf algebras.
2. **Preservation laws**: proves that `weilRestrictionFunctor A B` preserves commutativity, closed immersions, formal smoothness, smoothness, formal étaleness, and étaleness (with matching typeclass instances).
3. **Multiplicative-group torus and Gaussian-rational witness**: bundles `multiplicativeGroup R`, shows over any field `k` and finite-dimensional commutative `k`-algebra `B` that `Res_{B/k}(𝔾_{m, B})` is smooth, commutative, and geometrically connected (`geometricallyConnected_weilRestriction_gm`), and over `A = ℚ`, `B = ℚ[i]` distinguishes `Res_{ℚ[i]/ℚ}(𝔾_{m, ℚ[i]})` from `𝔾_{m, ℚ}` via 4-torsion `ℚ`-points (`not_nonempty_iso_weilRestriction_gm_rat`).

**Main declarations**

- `TauCeti.algebraEtale_iff_etale_hopfSpec`, `TauCeti.etale_iff_algebraEtale_coordinate_finitelyPresented`, `TauCeti.isCommMonObj_iff_isCocomm_coordinate_finitelyPresented`
- `FinitelyPresentedAffineGroupSchemeCat.smooth_iff_algebraSmooth_coordinate_finitelyPresented`, `FinitelyPresentedAffineGroupSchemeCat.isClosedImmersion_iff_surjective_coordinate`
- `TauCeti.FinitelyPresentedAffineGroupSchemeCat.isCommMonObj_weilRestrictionFunctor`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.isClosedImmersion_weilRestrictionFunctor_map`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.formallySmooth_coordinate_weilRestrictionFunctor`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.smooth_weilRestrictionFunctor`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.formallyEtale_coordinate_weilRestrictionFunctor`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.etale_weilRestrictionFunctor`
- `TauCeti.FinitelyPresentedAffineGroupSchemeCat.multiplicativeGroup`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.multiplicativeGroupSchemePointsMulEquiv`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.weilRestrictionGmSchemePointsMulEquiv`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.smooth_weilRestriction_gm`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.isCommMonObj_weilRestriction_gm`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.geometricallyConnected_weilRestriction_gm`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.finrank_gaussianRationals`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.exists_order_four_point_weilRestriction_gm_rat`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.pow_two_eq_one_of_pow_four_eq_one_gm_rat`, `TauCeti.FinitelyPresentedAffineGroupSchemeCat.not_nonempty_iso_weilRestriction_gm_rat`

**Sources**: [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*


