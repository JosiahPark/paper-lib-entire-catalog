# Sites

Area `PaperLib.AlgebraicGeometry.Sites` of DeepMind's PaperLib: 7 modules, 301 public theorems, 149 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgSpaceEtale` | 22 | Small Étale Sites and Module Sheaves on Algebraic Spaces |
| `Kummer` | 74 | Small Structure Sheaves, Roots of Unity, and the Kummer Short Exact Sequence |
| `SmallFunctoriality` | 39 | Base Change Functoriality and Localization of Small Étale and Nisnevich Sites |
| `SmallNisnevich` | 19 | The Small Affine Nisnevich Subsite, Sheafification, and Henselian Points |
| `SpfQuotientSheafInterop/SpfCompletedColimitBasicOpenSheafBridge` | 54 | Formal-Spectrum Quotient Sheaves, Inverse Limits, and Completed Neighbourhood Functoriality |
| `Syntomic` | 44 | Unindexed Syntomic Morphisms, Big Scheme Topologies, and Smooth-Étale Coincidence |
| `ZariskiComparison` | 49 | Small-versus-Big Zariski Sheaf Criteria and Comparison with Nisnevich and Étale Sites |

### Small Étale Sites and Module Sheaves on Algebraic Spaces

`PaperLib.AlgebraicGeometry.Sites.AlgSpaceEtale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Sites/AlgSpaceEtale.lean) · 22 public theorems · 41 definitions · 1,469 lines

Building on `PaperLib.AlgebraicGeometry.Stack.AlgSpacePoints`, this module constructs:

1. The small étale site `EtaleSite X : Type (u + 1)` (`SmallCategory`, `HasTerminal`, `HasPullbacks`, `HasBinaryProducts`) of any algebraic space `X : AlgSpace.{u}`, cancellation of étale morphisms (`EtaleSite.Hom.isEtale`), the étale Grothendieck topology `etaleSiteTopology X`, and the continuous pullback-preserving base-change functor `baseChangeSite f : EtaleSite X ⥤ EtaleSite Y` for every morphism `f : Y ⟶ X`.
2. Global functions `GlobalSections W`, contravariant functoriality `globalSectionsMap`, the scheme recovery ring equivalence `globalSectionsOfSchemeRingEquiv`, the structure ring presheaf `structurePresheaf X` and its direct étale sheaf property `isSheaf_structurePresheaf`, yielding `commRingCatSheaf X`, `ringCatSheaf X`, and functorial ring-sheaf morphisms `baseChangeCommRingHom f` and `baseChangeRingHom f`.
3. The symmetric monoidal closed Grothendieck abelian category `Modules X` of `𝒪_X`-modules on `EtaleSite X`, `structureModule X`, the adjoint pair `modulePullback f ⊣ modulePushforward f`, standard local finiteness predicates (`IsQuasicoherentMod`, `IsFiniteTypeMod`, `IsFinitePresentationMod`, `IsLocallyFreeMod`, `IsFiniteLocallyFreeMod`, `IsInvertibleMod`), and a concrete nontrivial witness over `Spec k`.

**Main declarations**

- `AlgebraicGeometry.AlgSpace.EtaleSite`, `AlgebraicGeometry.AlgSpace.EtaleSite.Hom`, `AlgebraicGeometry.AlgSpace.EtaleSite.topObj`, `AlgebraicGeometry.AlgSpace.EtaleSite.pullbackObj`, `AlgebraicGeometry.AlgSpace.etaleSiteTopology`, `AlgebraicGeometry.AlgSpace.baseChangeSite`.
- `AlgebraicGeometry.AlgSpace.point_pullback_exists`, `AlgebraicGeometry.AlgSpace.hasPullbacks_etaleSite`, `AlgebraicGeometry.AlgSpace.coverPreserving_baseChangeSite`, `AlgebraicGeometry.AlgSpace.instIsContinuousBaseChangeSite`.
- `AlgebraicGeometry.AlgSpace.GlobalSections`, `AlgebraicGeometry.AlgSpace.globalSectionsMap`, `AlgebraicGeometry.AlgSpace.globalSectionsOfSchemeRingEquiv`, `AlgebraicGeometry.AlgSpace.structurePresheaf`, `AlgebraicGeometry.AlgSpace.isSheaf_structurePresheaf`, `AlgebraicGeometry.AlgSpace.commRingCatSheaf`, `AlgebraicGeometry.AlgSpace.ringCatSheaf`, `AlgebraicGeometry.AlgSpace.baseChangeCommRingHom`, `AlgebraicGeometry.AlgSpace.baseChangeRingHom`.
- `AlgebraicGeometry.AlgSpace.Modules`, `AlgebraicGeometry.AlgSpace.structureModule`, `AlgebraicGeometry.AlgSpace.commRingCatSheafObjRingEquiv`, `AlgebraicGeometry.AlgSpace.baseChangeSiteIdIso`, `AlgebraicGeometry.AlgSpace.baseChangeSiteEquivalenceOfIsIso`, `AlgebraicGeometry.AlgSpace.modulePushforward`, `AlgebraicGeometry.AlgSpace.modulePushforwardIdIso`, `AlgebraicGeometry.AlgSpace.modulePushforwardEquivalenceOfIsIso`, `AlgebraicGeometry.AlgSpace.modulePullback`, `AlgebraicGeometry.AlgSpace.modulePullbackPushforwardAdjunction`, `AlgebraicGeometry.AlgSpace.IsQuasicoherentMod`, `AlgebraicGeometry.AlgSpace.IsFiniteTypeMod`, `AlgebraicGeometry.AlgSpace.IsFinitePresentationMod`, `AlgebraicGeometry.AlgSpace.IsLocallyFreeMod`, `AlgebraicGeometry.AlgSpace.IsFiniteLocallyFreeMod`, `AlgebraicGeometry.AlgSpace.IsInvertibleMod`, `AlgebraicGeometry.AlgSpace.nontrivial_structureModule_ofScheme_spec`.

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Knutson 1971](https://doi.org/10.1007/bfb0059750), *Algebraic Spaces*; [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*


### Small Structure Sheaves, Roots of Unity, and the Kummer Short Exact Sequence

`PaperLib.AlgebraicGeometry.Sites.Kummer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Sites/Kummer.lean) · 74 public theorems · 26 definitions · 935 lines

For a scheme $S$ and an integer $n \ge 0$, this module restricts the big structure sheaf $\mathcal{O}$, the additive and multiplicative group sheaves $\mathbb{G}_a$ and $\mathbb{G}_m$, the $n$-th power endomorphism $(-)^n : \mathbb{G}_m \to \mathbb{G}_m$, and the roots-of-unity sheaf $\mu_n$ from $(\mathrm{Sch}/S, \tau_{\mathrm{fpqc}}/S)$ to $(S_{\text{ét}}, \tau_{\text{ét}})$ and $(S_{\text{ét}}, \tau_{\mathrm{Nis}})$, proves unconditional syntomic/fppf local surjectivity of $(-)^n$ for $n \ge 1$, and establishes the Kummer short exact sequence on $S_{\text{ét}}$ when $n \in \Gamma(S, \mathcal{O}_S)^\times$ together with its long exact cohomology sequence and characteristic-$p$ sharpness witnesses.

**Main declarations**

- `AlgebraicGeometry.Scheme.instIsContinuousForgetSmallEtaleFpqcOver`, `AlgebraicGeometry.Scheme.instIsContinuousForgetSmallNisnevichFpqcOver`: continuity of `Etale.forget S` into `fpqcTopology.over S` for `S.smallEtaleTopology` and `S.smallNisnevichTopology`.
- `AlgebraicGeometry.Scheme.smallEtaleStructureSheaf`, `AlgebraicGeometry.Scheme.smallNisnevichStructureSheaf`, `AlgebraicGeometry.Scheme.smallEtaleGa`, `AlgebraicGeometry.Scheme.smallNisnevichGa`, `AlgebraicGeometry.Scheme.smallEtaleGm`, `AlgebraicGeometry.Scheme.smallNisnevichGm`, `AlgebraicGeometry.Scheme.smallEtalePowHom`, `AlgebraicGeometry.Scheme.smallNisnevichPowHom`, `AlgebraicGeometry.Scheme.smallEtaleMu`, `AlgebraicGeometry.Scheme.smallNisnevichMu`, `AlgebraicGeometry.Scheme.smallEtaleMuToGm`, `AlgebraicGeometry.Scheme.smallNisnevichMuToGm`: small structure and group sheaves.
- `AlgebraicGeometry.Scheme.smallEtaleStructureSheafGammaIso`, `AlgebraicGeometry.Scheme.smallNisnevichStructureSheafGammaIso`, `AlgebraicGeometry.Scheme.smallEtaleGmH0AddEquiv`, `AlgebraicGeometry.Scheme.smallEtaleMuH0AddEquiv`, `AlgebraicGeometry.Scheme.isLimitSmallEtaleMuKernelFork`, `AlgebraicGeometry.Scheme.isLimitSmallNisnevichMuKernelFork`: global sections isomorphisms and categorical kernel forks for $\mu_n \hookrightarrow \mathbb{G}_m$.
- `Polynomial.adjoinRootPowSubUnit`, `Polynomial.isStandardEtale_adjoinRoot_X_pow_sub_C`, `AlgebraicGeometry.Scheme.isLocallySurjective_syntomicOver_powHom`, `AlgebraicGeometry.Scheme.isLocallySurjective_fppfOver_powHom`, `AlgebraicGeometry.Scheme.isLocallySurjective_syntomicGmPowHom`, `AlgebraicGeometry.Scheme.isLocallySurjective_fppfGmPowHom`: radical unit in `AdjoinRoot (X ^ n - C u)` and unconditional syntomic/fppf local surjectivity of $(-)^n$.
- `AlgebraicGeometry.Scheme.isLocallySurjective_smallEtalePowHom`, `AlgebraicGeometry.Scheme.epi_smallEtalePowHom`, `AlgebraicGeometry.Scheme.smallEtaleKummerShortComplex`, `AlgebraicGeometry.Scheme.shortExact_smallEtaleKummerShortComplex`, `AlgebraicGeometry.Scheme.injective_H0_map_smallEtaleMuToGm`, `AlgebraicGeometry.Scheme.exact_H0_smallEtaleKummer`, `AlgebraicGeometry.Scheme.kummerLongExactSequence`, `AlgebraicGeometry.Scheme.exact_kummerLongExactSequence`, `AlgebraicGeometry.Scheme.kummerDelta`, `AlgebraicGeometry.Scheme.kummerDelta_eq_zero_iff`, `AlgebraicGeometry.Scheme.mem_ker_kummerDelta_iff`: Kummer short exact sequence and cohomology.
- `AlgebraicGeometry.Scheme.isUnit_two_spec_rat`, `AlgebraicGeometry.Scheme.kummerDelta_neg_one_spec_rat_ne_zero`, `AlgebraicGeometry.Scheme.nontrivial_H1_smallEtaleMu_two_spec_rat`, `AlgebraicGeometry.Scheme.not_isUnit_two_spec_ratFunc_zmod2`, `AlgebraicGeometry.Scheme.not_isLocallySurjective_smallEtalePowHom_two_ratFunc_zmod2`, `AlgebraicGeometry.Scheme.not_epi_smallEtalePowHom_two_ratFunc_zmod2`, `AlgebraicGeometry.Scheme.not_shortExact_smallEtaleKummerShortComplex_two_ratFunc_zmod2`: non-vacuity over $\mathrm{Spec}(\mathbb{Q})$ and sharpness over $\mathrm{Spec}(\mathbb{F}_2(t))$.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*


### Base Change Functoriality and Localization of Small Étale and Nisnevich Sites

`PaperLib.AlgebraicGeometry.Sites.SmallFunctoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Sites/SmallFunctoriality.lean) · 39 public theorems · 24 definitions · 896 lines

This module develops base-change functoriality for small étale and Nisnevich sites along arbitrary scheme morphisms, constructs the direct and inverse image functors with their adjunctions, stalk compatibilities, and left-exactness, and proves the slice localization equivalence for étale $X$-schemes $U = (U_0 \to X)$:

1. **Base-change functoriality**: `hasSheafCompose_smallEtaleTopology` and `hasSheafCompose_smallNisnevichTopology` transport `HasSheafCompose` from `S.AffineEtale`; `f.smallEtaleBaseChange` preserves finite limits, is representably flat, cover-preserving, and continuous for both topologies, with `smallEtaleBaseChangeId` and `smallEtaleBaseChangeComp`.
2. **Direct/inverse image, stalks, and exactness**: `f.smallEtalePushforward A` and `f.smallNisnevichPushforward A` admit left adjoints `f.smallEtalePullback A` and `f.smallNisnevichPullback A` under `u`-small (co)limits and weak sheafification, commute with geometric and Henselian stalks, and preserve finite limits for concrete categories `A` with `AB5OfSize.{u, u} A`, finite limits, and `u`-small products and colimits whose forgetful functor preserves `u`-small limits and filtered colimits and reflects isomorphisms (including `Type u` and `AddCommGrpCat.{u}`).
3. **Étale slice localization and witnesses**: `etaleLocalizationEquiv U : U.left.Etale ≌ Over U` is a dense-subsite equivalence in both directions for both topologies, inducing `etaleSliceSheafEquiv U A` and `nisnevichSliceSheafEquiv U A`. Over `ℚ`, base change along `𝟙 (Spec (.of ℚ))` is full while base change along `Spec (ℚ[X]/(X^2 + 1)) ⟶ Spec ℚ` is not.

**Main declarations**

- `Scheme.hasSheafCompose_smallEtaleTopology`, `Scheme.hasSheafCompose_smallNisnevichTopology`
- `Hom.smallEtaleBaseChangeId`, `Hom.smallEtaleBaseChangeComp`, `Hom.smallEtalePushforward`, `Hom.smallNisnevichPushforward`, `Hom.smallEtalePullback`, `Hom.smallNisnevichPullback`
- `Hom.smallEtalePullbackStalkIso`, `Hom.smallNisnevichPullbackStalkIso`, `Scheme.etaleLocalizationEquiv`, `Scheme.etaleSliceSheafEquiv`, `Scheme.nisnevichSliceSheafEquiv`

**Sources**: [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*


### The Small Affine Nisnevich Subsite, Sheafification, and Henselian Points

`PaperLib.AlgebraicGeometry.Sites.SmallNisnevich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Sites/SmallNisnevich.lean) · 19 public theorems · 8 definitions · 847 lines

This module develops the small affine Nisnevich site of a scheme $S$, establishes $1$-hypercover density of the affine inclusion $\mathrm{Spec}_S : S_{\text{ét}}^{\mathrm{aff}} \hookrightarrow S_{\text{ét}}$ for the small Nisnevich topology, constructs sheafification and the equivalence of sheaf categories between the small affine Nisnevich site and the small Nisnevich site, introduces Henselian fiber functors and points of $S_{\mathrm{Nis}}$ producing a small conservative family of points, and proves that over any Henselian local ring $R$ the small Nisnevich site of $\mathrm{Spec}(R)$ is a local site with exact global sections and vanishing higher Nisnevich cohomology:

1. **Continuity and subcanonicality**: `(Etale.forget S).IsContinuous S.smallNisnevichTopology (nisnevichTopology.over S)` and `S.smallNisnevichTopology.Subcanonical`.
2. **Small affine Nisnevich site and $1$-hypercover density**: `AffineEtale.nisnevichTopology S` is the Grothendieck topology on `S.AffineEtale` induced along `AffineEtale.Spec S` from `S.smallNisnevichTopology`. Using affine Zariski open covers (which are Nisnevich coverings), `AffineEtale.Spec S` is cover-dense, defines a dense subsite, and satisfies `Functor.IsOneHypercoverDense.{u}`.
3. **Sheafification, sheaf equivalence, and Grothendieck abelian structure**: For concrete coefficient categories `A` in the same morphism universe with limits, colimits, and filtered-colimit/limit-preserving conservative forgetful functor, both `AffineEtale.nisnevichTopology S` and `S.smallNisnevichTopology` satisfy `HasSheafify` and `WEqualsLocallyBijective`, pushforward along `AffineEtale.Spec S` induces the equivalence `AffineEtale.nisnevichSheafEquiv : Sheaf (AffineEtale.nisnevichTopology S) A ≌ Sheaf S.smallNisnevichTopology A`, and when `A` is Grothendieck abelian both sheaf categories are Grothendieck abelian.
4. **Henselian points and enough points**: Every morphism `h : Spec (.of H) ⟶ S` from the spectrum of a Henselian local commutative ring `H` defines a point `pointSmallNisnevich h` of `S.smallNisnevichTopology` with fiber functor `Etale.forget S ⋙ coyoneda.obj (op (Over.mk h))`. In particular, Henselizations of stalks define `pointSmallNisnevichAt U u`. Indexing over `S.AffineEtale` or its `u`-small model `SmallModel.{u} S.AffineEtale` yields conservative families of points, establishing `GrothendieckTopology.HasEnoughPoints.{u} S.smallNisnevichTopology`.
5. **Corepresentable stalks, local site property, and cohomology vanishing over Henselian local rings**: When `h : Spec (.of H) ⟶ S` is étale, `(pointSmallNisnevich h).fiber` is corepresentable by `Etale.mk h`, identifying presheaf and sheaf stalks with sections over `Etale.mk h`. For any Henselian local commutative ring `R`, `(Spec (.of R)).smallNisnevichTopology` is a local site, global sections on abelian sheaves are left adjoint to the coconstant sheaf functor (hence preserve epimorphisms, finite limits, and finite colimits), and `F.H (n + 1)` is a subsingleton for every abelian Nisnevich sheaf `F` and `n : ℕ`. Over the nontrivial field `ℚ`, `(Spec (.of ℚ)).smallNisnevichTopology` is a local site whereas `(Spec (.of ℚ)).smallEtaleTopology` is not a local site.

**Main declarations**

- `AlgebraicGeometry.Scheme.instIsContinuousForgetSmallNisnevichTopologyOver`
- `AlgebraicGeometry.Scheme.instSubcanonicalSmallNisnevichTopology`
- `AlgebraicGeometry.Scheme.AffineEtale.nisnevichTopology`, `AlgebraicGeometry.Scheme.AffineEtale.nisnevichTopology_def`
- `AlgebraicGeometry.Scheme.AffineEtale.instIsCoverDenseSpecSmallNisnevichTopology`, `AlgebraicGeometry.Scheme.AffineEtale.instIsDenseSubsiteNisnevichSpec`, `AlgebraicGeometry.Scheme.AffineEtale.instIsOneHypercoverDenseNisnevichSpec`
- `AlgebraicGeometry.Scheme.AffineEtale.nisnevichSheafEquiv`, `AlgebraicGeometry.Scheme.isGrothendieckAbelian_sheaf_affineNisnevichTopology`, `AlgebraicGeometry.Scheme.isGrothendieckAbelian_sheaf_smallNisnevichTopology`
- `AlgebraicGeometry.Scheme.pointSmallNisnevich`, `AlgebraicGeometry.Scheme.pointSmallNisnevich_fiber`, `AlgebraicGeometry.Scheme.pointSmallNisnevichAt`, `AlgebraicGeometry.Scheme.pointSmallNisnevichAt_def`
- `AlgebraicGeometry.Scheme.exists_fromSpecHenselization_comp_eq_of_isOpenImmersion`, `AlgebraicGeometry.Scheme.isConservativeFamilyOfPoints_pointSmallNisnevichAt`, `AlgebraicGeometry.Scheme.isConservativeFamilyOfPoints_pointSmallNisnevichAt_smallModel`, `AlgebraicGeometry.Scheme.instHasEnoughPointsSmallNisnevichTopology`
- `AlgebraicGeometry.Scheme.pointSmallNisnevichFiberCorepresentableBy`, `AlgebraicGeometry.Scheme.mem_of_mem_smallNisnevichTopology`, `AlgebraicGeometry.Scheme.pointSmallNisnevichPresheafFiberIso`, `AlgebraicGeometry.Scheme.pointSmallNisnevichPresheafFiberNatIso`, `AlgebraicGeometry.Scheme.pointSmallNisnevichSheafFiberIso`
- `AlgebraicGeometry.Scheme.isLocalSite_smallNisnevichTopology`, `AlgebraicGeometry.Scheme.instIsLeftAdjointGammaSmallNisnevichTopology`, `AlgebraicGeometry.Scheme.instPreservesEpimorphismsGammaSmallNisnevichTopology`, `AlgebraicGeometry.Scheme.instPreservesFiniteLimitsGammaSmallNisnevichTopology`, `AlgebraicGeometry.Scheme.instPreservesFiniteColimitsGammaSmallNisnevichTopology`, `AlgebraicGeometry.Scheme.subsingleton_H_succ_smallNisnevichTopology`
- `AlgebraicGeometry.Scheme.isLocalSite_smallNisnevichTopology_rat`, `AlgebraicGeometry.Scheme.not_isLocalSite_smallEtaleTopology_rat`, `AlgebraicGeometry.Scheme.exists_nontrivial_isLocalSite_smallNisnevich_not_etale`

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Nisnevich 1989](https://doi.org/10.1007/978-94-009-2399-7_11), *The Completely Decomposed Topology on Schemes and Associated Descent Spectral Sequences in Algebraic K-Theory*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*


### Formal-Spectrum Quotient Sheaves, Inverse Limits, and Completed Neighbourhood Functoriality

`PaperLib.AlgebraicGeometry.Sites.SpfQuotientSheafInterop.SpfCompletedColimitBasicOpenSheafBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Sites/SpfQuotientSheafInterop/SpfCompletedColimitBasicOpenSheafBridge.lean) · 54 public theorems · 14 definitions · 1,159 lines

This module establishes the interoperability bridge between the formal spectrum structure sheaf `TauCeti.FormalScheme.Spf.structureSheaf`, its infinitesimal thickening quotient sheaves `TauCeti.FormalScheme.Spf.quotientSheaf`, finite-product adic topologies `Ideal.pi`, and the functoriality of completed neighbourhood colimits `TauCeti.FormalScheme.Spf.completedNeighbourhoodDiagram` and stalks of `TauCeti.FormalScheme.Spf`.

**Main definitions**

- `AlgebraicGeometry.SpfAdicNakayamaInterop.quotientSheafGlobalSectionsDiagram`: the inverse system `n ↦ Γ(Spf A, O_{I^{n+1}})` in `CommRingCat`.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.quotientSheafGlobalSectionsDiagramIso`: the natural isomorphism from `quotientSheafGlobalSectionsDiagram` to `Ideal.quotientPowSuccDiagram`.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.quotientSheafGlobalSectionsCone`: the cone of global section projections from `Γ(Spf A, O_{Spf A})` to `Γ(Spf A, O_{I^{n+1}})`.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.quotientSheafGlobalSectionsAdicCone`: the cone with apex `CommRingCat.of A` over `quotientSheafGlobalSectionsDiagram`.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.quotientPiEvalHom` and `AlgebraicGeometry.SpfAdicNakayamaInterop.quotientPiEquivPiQuotient`: coordinate evaluation and the canonical ring isomorphism `(∀ j, A j) ⧸ Ideal.pi I ≃+* ∀ i, A i ⧸ I i`.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.basicNeighbourhoodMap`: contravariant pullback of basic open neighbourhoods along a continuous ring homomorphism `φ : B →+* A`.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.completedAwayMap`: functorial map of completed localisations `CompletedAway B b →+* CompletedAway A a` induced by a continuous homomorphism.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.completedNeighbourhoodColimitMap` and `AlgebraicGeometry.SpfAdicNakayamaInterop.completedNeighbourhoodStalkMap`: induced maps on completed neighbourhood colimits and formal-spectrum stalks.

**Main results**

- `AlgebraicGeometry.SpfAdicNakayamaInterop.quotientTransition_app_top_surjective`, `AlgebraicGeometry.SpfAdicNakayamaInterop.quotientTransition_thickening_basicOpen_surjective`, and `AlgebraicGeometry.SpfAdicNakayamaInterop.quotientTransition_thickening_top_surjective`: Mittag-Leffler surjectivity of thickening transition morphisms on basic opens and global sections.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.quotientSheaf_inverseLimit_globalSections`: for an `I`-adically complete ring `A`, `CommRingCat.of A` is the inverse limit of the global sections of the thickening quotient sheaves `O_{I^{n+1}}`.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.quotientSheaf_basicOpen_eq_iff` and `AlgebraicGeometry.SpfAdicNakayamaInterop.quotientSheaf_globalSections_eq_iff`: sections of `O_{Spf A}` over basic opens and global sections are uniquely determined by their images in all infinitesimal thickenings.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.isAdic_pi_of_forall`, `AlgebraicGeometry.SpfAdicNakayamaInterop.isAdic_pi_pow_eq`, and `AlgebraicGeometry.SpfAdicNakayamaInterop.isAdic_pi_quotientTransition_compat`: finite-product adic ideal characterizations and compatibility of quotient-sheaf global-section transitions on finite products with coordinate projections.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.completedNeighbourhood_colimit_functorial` and `AlgebraicGeometry.SpfAdicNakayamaInterop.completedNeighbourhoodStalkMap_comp`: composition functoriality of completed neighbourhood colimits and stalks of `Spf`.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.witness_sheaf_colimit_padicInt_inverseLimit` and `AlgebraicGeometry.SpfAdicNakayamaInterop.witness_sheaf_colimit_pi_padicInt`: concrete non-vacuity witnesses on `ℤ_[2]` and `Fin 2 → ℤ_[2]`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Unindexed Syntomic Morphisms, Big Scheme Topologies, and Smooth-Étale Coincidence

`PaperLib.AlgebraicGeometry.Sites.Syntomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Sites/Syntomic.lean) · 44 public theorems · 8 definitions · 844 lines

Building on `RingHom.IsStandardSyntomic`, `RingHom.IsSyntomic` (`PaperLib.RingTheory.Syntomic.Basic` and `PaperLib.RingTheory.RingHom.Syntomic`), and `Polynomial.Monic.isStandardSyntomicOfRelativeDimension_adjoinRoot` (`PaperLib.RingTheory.Syntomic.CompleteIntersection`), this module develops unindexed syntomic scheme morphisms, constructs the big smooth, syntomic, and fppf pretopologies and Grothendieck topologies on `Scheme.{u}`, proves the complete big-topology comparison hierarchy and subcanonicality, establishes étale-local sections of smooth morphisms to deduce `smoothTopology = etaleTopology`, and exhibits explicit affine coverings strictly separating `nisnevichTopology < etaleTopology < syntomicTopology`.

**Main declarations**

- `Polynomial.Monic.faithfullyFlat_adjoinRoot`, `Polynomial.Monic.surjective_specMap_adjoinRoot`: monic quotients `AdjoinRoot f` are faithfully flat and surjective on `Spec` for `0 < natDegree`.
- `AlgebraicGeometry.Syntomic`, `AlgebraicGeometry.syntomic_SpecMap_iff`, `AlgebraicGeometry.Syntomic.of_syntomicOfRelativeDimension`, `AlgebraicGeometry.syntomic_iff_forall_exists_opens_syntomicOfRelativeDimension`, `AlgebraicGeometry.syntomic_and_not_smooth_specMap_dualNumber_rat`, `AlgebraicGeometry.not_flat_and_not_syntomic_specMap_reduction_dualNumber_rat`: unindexed syntomic morphisms of schemes, `HasRingHomProperty @Syntomic RingHom.IsSyntomic`, permanence instances, and `[Nontrivial]` witnesses over `ℚ`.
- `AlgebraicGeometry.Scheme.smoothPrecoverage`, `AlgebraicGeometry.Scheme.smoothPretopology`, `AlgebraicGeometry.Scheme.smoothTopology`, `AlgebraicGeometry.Scheme.syntomicPrecoverage`, `AlgebraicGeometry.Scheme.syntomicPretopology`, `AlgebraicGeometry.Scheme.syntomicTopology`, `AlgebraicGeometry.Scheme.fppfPretopology`, `AlgebraicGeometry.Scheme.zariski_le_nisnevich_le_etale_le_smooth_le_syntomic_le_fppf_le_fpqc`: big smooth, syntomic, and fppf pretopologies/topologies, comparison chain, and subcanonicality.
- `AlgebraicGeometry.Scheme.exists_etale_comp_mem_range_of_smooth`, `AlgebraicGeometry.Scheme.smoothTopology_eq_etaleTopology`, `AlgebraicGeometry.Scheme.generate_specMap_X_sq_add_one_mem_etale_and_notMem_nisnevich`, `AlgebraicGeometry.Scheme.nisnevichTopology_lt_etaleTopology`, `RatFunc.not_isSquare_X`, `RatFunc.not_isSquare_algebraMap_X_of_isSeparable`, `RatFunc.sq_ne_algebraMap_X_of_isSeparable`, `AlgebraicGeometry.Scheme.Hom.not_isSquare_appTop_ratFunc_X_of_etale`, `AlgebraicGeometry.Scheme.generate_specMap_X_sq_sub_X_mem_syntomic_and_notMem_etale`, `AlgebraicGeometry.Scheme.etaleTopology_lt_syntomicTopology`, `AlgebraicGeometry.Scheme.smoothTopology_lt_syntomicTopology`: étale-local sections of smooth morphisms, `smoothTopology = etaleTopology`, and strict separation witnesses.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Besser 2000](https://doi.org/10.1007/bf02834843), *Syntomic regulators and p-adic integration I: Rigid syntomic regulators*


### Small-versus-Big Zariski Sheaf Criteria and Comparison with Nisnevich and Étale Sites

`PaperLib.AlgebraicGeometry.Sites.ZariskiComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Sites/ZariskiComparison.lean) · 49 public theorems · 28 definitions · 1,072 lines

Open subschemes of $S$ embed into $\mathrm{Sch}/S$ via `Scheme.restrictFunctor`, factoring through `SmallZariski S` and `Etale S`. We prove site equivalence with `SmallZariski S`, site properties of `restrictFunctor`, big-versus-small Zariski sheaf criteria, small-site comparison functors across $X_{\text{ét}} \to X_{\mathrm{Nis}} \to \mathrm{Opens}(X)$, and $\tau_{\mathrm{Zar}} < \tau_{\mathrm{Nis}}$ on $\mathbb{A}^1_{\mathbb{Q}}$.

**Main declarations**

- `SmallZariski`, `smallZariskiTopology`, `opensToSmallZariski`, `opensToEtale`, `opensEquivSmallZariski`, `sheafOpensEquivSmallZariski`.
- `coverPreserving_restrictFunctor`, `isSheaf_zariskiTopology_iff_forall_opens`, `isSheaf_over_zariskiTopology_iff_forall_opens`.
- `smallEtaleToNisnevichPushforward`, `smallNisnevichToOpensPushforward`, `smallEtaleToOpensPushforward`, `smallNisnevichToEtalePullback`, `opensToSmallNisnevichPullback`, `opensToSmallEtalePullback`.
- `affineLineOpenImmersion`, `affineLineDoubleCover`, `isNisnevichCovering_affineLineNisnevichFamily`, `sieve_affineLineNisnevichFamily_notMem_zariskiTopology_rat`, `sieve_affineLineNisnevichFamily_mem_nisnevichTopology_rat`, `zariskiTopology_lt_nisnevichTopology`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Nisnevich 1989](https://doi.org/10.1007/978-94-009-2399-7_11), *The Completely Decomposed Topology on Schemes and Associated Descent Spectral Sequences in Algebraic K-Theory*


