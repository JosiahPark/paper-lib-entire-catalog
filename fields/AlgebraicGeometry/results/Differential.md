# Differential

Area `PaperLib.AlgebraicGeometry.Differential` of DeepMind's PaperLib: 8 modules, 331 public theorems, 104 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseChange` | 59 | Base Change, Scheme-Theoretic Fibers, and Fiber-Product Relative Differentials |
| `Basic` | 23 | Local, Stalk, Quasi-Coherence, and Smoothness Theory of Relative Differentials |
| `Defs` | 49 | Presheaf and Scheme-Morphism Relative Differentials |
| `JacobiZariski` | 34 | Functoriality Coherence and the Jacobi–Zariski First Fundamental Sequence |
| `Logarithmic` | 35 | Logarithmic Derivations and Logarithmic Tangent and Cotangent Sheaves |
| `LogarithmicArrangement` | 43 | Simple Normal Crossings Arrangements and Sub-Arrangement Sheaf Inclusions |
| `PoincareResidue` | 16 | Poincaré Residue Sequences, Logarithmic Determinant Classes, and Torelli Families |
| `UnramifiedEtale` | 72 | Differential Criteria for Formally Unramified, Unramified, and Étale Morphisms |

### Base Change, Scheme-Theoretic Fibers, and Fiber-Product Relative Differentials

`PaperLib.AlgebraicGeometry.Differential.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Differential/BaseChange.lean) · 59 public theorems · 16 definitions · 1,116 lines

This module constructs the functoriality, projection, and square base-change morphisms on sheaves of relative Kähler differentials `AlgebraicGeometry.Scheme.Hom.differentials` (`Ω_{X/S}`), proves that relative differentials commute with arbitrary Cartesian base change of schemes, deduces identifications for scheme-theoretic and residue-field fibers of `Ω_{X/S}`, and establishes the biproduct decomposition `p₁^* Ω_{X/S} ⊞ p₂^* Ω_{Y/S} ≅ Ω_{X ×_S Y / S}` on fiber products.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.Derivation.congr` and `AlgebraicGeometry.Scheme.Hom.differentialsCongr`: congruence of relative derivations and differentials along `f₁ = f₂`, characterized directly on differentials without `eqToHom`.
- `AlgebraicGeometry.Scheme.Hom.Derivation.ofComp`, `AlgebraicGeometry.Scheme.Hom.differentialsProj`, `AlgebraicGeometry.Scheme.Hom.differentialsPushforwardHom`, `AlgebraicGeometry.Scheme.Hom.differentialsBaseChange`, `AlgebraicGeometry.Scheme.Hom.differentialsPullback`, `AlgebraicGeometry.Scheme.Hom.differentialsPullback_comp_differentialsProj`, `AlgebraicGeometry.Scheme.Hom.differentialsBaseChange_eq_comp`, `AlgebraicGeometry.Scheme.Hom.differentialsBaseChange_congr_top`, and `AlgebraicGeometry.Scheme.Hom.differentialsBaseChange_paste_horiz`: relative projection `π_{f,g}`, pullback `ψ_{f,g}`, and square base-change morphism `β_{f,g,f',g'}` with vanishing composite, factorization, and horizontal pasting coherence.
- `AlgebraicGeometry.Scheme.Hom.isIso_differentialsBaseChange_of_isOpenImmersion`, `AlgebraicGeometry.Scheme.Hom.isIso_differentialsBaseChange`, `AlgebraicGeometry.Scheme.Hom.differentialsBaseChangeIso`, `AlgebraicGeometry.Scheme.Hom.differentialsPullbackSndIso`, and `AlgebraicGeometry.Scheme.Hom.differentialsPullbackFstIso`: Cartesian base-change isomorphism.
- `AlgebraicGeometry.Scheme.Hom.differentialsFiberIso` and `AlgebraicGeometry.Scheme.Hom.differentialsResidueFieldFiberEquiv`: scheme-theoretic and residue-field fiber identifications.
- `AlgebraicGeometry.Scheme.Hom.differentialsIsPullbackBiprodIso`, `AlgebraicGeometry.Scheme.Hom.differentialsPullbackBiprodIso`, `AlgebraicGeometry.Scheme.Hom.nontrivial_sections_pullback_of_retraction`, `AlgebraicGeometry.Scheme.Hom.nontrivial_sections_pullback_summands_affineLine_int`, `AlgebraicGeometry.Scheme.Hom.exists_independent_sections_differentials_pullback_affineLine_int`, `AlgebraicGeometry.Scheme.Hom.nontrivial_sections_differentials_pullback_affineLine_int`, and `AlgebraicGeometry.Scheme.Hom.subsingleton_sections_differentials_pullback_id_spec_int`: biproduct decomposition of relative differentials on fiber products and non-vacuity witnesses.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Iyengar 2007](https://doi.org/10.1090/conm/436/08410), *André-Quillen homology of commutative algebras*; [Kato 2000](https://doi.org/10.1142/s0129167x0000012x), *Log smooth deformation and moduli of log smooth curves*


### Local, Stalk, Quasi-Coherence, and Smoothness Theory of Relative Differentials

`PaperLib.AlgebraicGeometry.Differential.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Differential/Basic.lean) · 23 public theorems · 26 definitions · 1,061 lines

Building on `PaperLib.AlgebraicGeometry.Differential.Defs`, this module develops the local chart, stalk, quasi-coherence, finiteness, and vector-bundle properties of the sheaf of relative Kähler differentials `AlgebraicGeometry.Scheme.Hom.differentials f` (`Ω_{X/S}`) for an arbitrary morphism of schemes `f : X ⟶ S`:

1. **Open immersions**: for `u ≫ f = f' ≫ v` with open immersions `u, v`, `f.differentials.restrict u ≅ f'.differentials` (`differentialsRestrictIso`).
2. **Affine charts**: `(Spec.map φ).differentials ≅ tilde (CommRingCat.KaehlerDifferential φ)`, `CommRingCat.KaehlerDifferential (f.appLE V U e) ≃ₗ[Γ(X, U)] Γ(f.differentials, U)`.
3. **Stalks**: `f.differentials.presheaf.stalk x ≃ₗ[𝒪_{X,x}]` `CommRingCat.KaehlerDifferential (f.stalkMap x)` (`differentialsStalkEquiv`).
4. **Sheaf & bundle properties**: quasi-coherence, finite type, finite presentation, finite local freeness under `Smooth f`, rank `n` under `SmoothOfRelativeDimension n f`, and invertibility in relative dimension `1`, together with nontrivial and subsingleton witnesses over `Spec ℤ`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.Derivation.pushforward`, `AlgebraicGeometry.Scheme.Hom.Derivation.restrict`, `AlgebraicGeometry.Scheme.Hom.differentialsRestrictIso`, `AlgebraicGeometry.Scheme.Hom.differentialsPullbackOpenImmersionIso`, and `AlgebraicGeometry.Scheme.Hom.differentialsRestrictResLEIso`: open-immersion compatibility on source and target.
- `AlgebraicGeometry.Scheme.Hom.differentialsSpecIso`, `AlgebraicGeometry.Scheme.Hom.differentialsSpecAlgebraMapIso`, `AlgebraicGeometry.Scheme.Hom.differentialsAppLEEquiv`, and `AlgebraicGeometry.Scheme.Hom.differentialsStalkEquiv`: affine spectrum, chart section, and stalk comparisons with Kähler differentials.
- `AlgebraicGeometry.Scheme.Hom.isQuasicoherent_differentials`, `AlgebraicGeometry.Scheme.Hom.finite_differentials_sections`, `AlgebraicGeometry.Scheme.Hom.isFiniteType_differentials`, `AlgebraicGeometry.Scheme.Hom.isFinitePresentation_differentials`, `AlgebraicGeometry.Scheme.Hom.isFiniteLocallyFree_differentials`, `AlgebraicGeometry.Scheme.Hom.isLocallyFree_differentials`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.differentials`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.differentialsOfRelativeDimension`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.rank_differentialsOfRelativeDimension_apply`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.rank_differentials_apply`, `AlgebraicGeometry.Scheme.Hom.isInvertible_differentials`, and `TauCeti.AlgebraicGeometry.InvertibleSheaf.differentials`: quasi-coherence, finiteness, local freeness, rank, and invertibility theory.
- `AlgebraicGeometry.Scheme.Hom.nontrivial_sections_differentials_spec_polynomial`, `AlgebraicGeometry.Scheme.Hom.nontrivial_sections_differentials_spec_polynomial_int`, and `AlgebraicGeometry.Scheme.Hom.subsingleton_sections_differentials_id_spec_int`: non-vacuity and non-tautology witnesses.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Iyengar 2007](https://doi.org/10.1090/conm/436/08410), *André-Quillen homology of commutative algebras*; [Kato 2000](https://doi.org/10.1142/s0129167x0000012x), *Log smooth deformation and moduli of log smooth curves*


### Presheaf and Scheme-Morphism Relative Differentials

`PaperLib.AlgebraicGeometry.Differential.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Differential/Defs.lean) · 49 public theorems · 15 definitions · 887 lines

Given a morphism of presheaves of commutative rings `φ : S ⟶ F.op ⋙ R` along a functor `F : C ⥤ D` admitting pointwise left Kan extensions, relative `φ`-derivations into a presheaf of `R`-modules `M` correspond bijectively to derivations relative to the transposed morphism `F.op.lan.obj S ⟶ R` on `Dᵒᵖ`. Consequently, every such `φ` admits a universal presheaf of relative differentials `PresheafOfModulesOfCommRing.DifferentialsConstruction.relativeDifferentials φ`, resolving the general functoriality case of `Mathlib.Algebra.Category.ModuleCat.Differentials.Presheaf`.

**Main declarations**

- `PresheafOfModulesOfCommRing.eq_zero_of_colimit`: an additive map on a commutative ring satisfying the Leibniz rule vanishes on the image of a colimit of commutative rings once it vanishes on every colimit leg.
- `PresheafOfModulesOfCommRing.derivationEquivLan`: bijection between `M.Derivation φ` and derivations relative to the Kan-extension transpose `(F.op.lanAdjunction _).homEquiv.symm φ`.
- `PresheafOfModulesOfCommRing.DifferentialsConstruction.relativeDifferentials`, `PresheafOfModulesOfCommRing.DifferentialsConstruction.derivation`, `PresheafOfModulesOfCommRing.DifferentialsConstruction.isUniversal`, and `PresheafOfModulesOfCommRing.DifferentialsConstruction.instHasDifferentialsOfHasLeftKanExtension`: universal presheaf of relative differentials for general `φ : S ⟶ F.op ⋙ R`.
- `AlgebraicGeometry.Scheme.Hom.Derivation`, `AlgebraicGeometry.Scheme.Hom.presheafDifferentials`, `AlgebraicGeometry.Scheme.Hom.differentials`, `AlgebraicGeometry.Scheme.Hom.universalDerivation`, and `AlgebraicGeometry.Scheme.Hom.differentialsHomEquiv`: relative derivations, the sheaf `Ω_{X/S}`, and its universal property for arbitrary scheme morphisms `f : X ⟶ S`.
- `AlgebraicGeometry.Scheme.Hom.isZero_differentials_of_isOpenImmersion` and `AlgebraicGeometry.Scheme.Hom.instSubsingletonSectionsDifferentialsOfIsOpenImmersion`: vanishing of `Ω_{X/S}` along open immersions.
- `AlgebraicGeometry.Scheme.Hom.derivationEquivBaseRing` and `AlgebraicGeometry.Scheme.Hom.differentialsIsoRelativeDifferentials`: comparison with `Scheme.relativeDifferentials R X` when `X` lies over `Spec (.of R)`.
- `AlgebraicGeometry.Scheme.Hom.universalDerivation_ne_zero_spec_polynomial`, `AlgebraicGeometry.Scheme.Hom.nontrivial_derivation_spec_polynomial`, `AlgebraicGeometry.Scheme.Hom.nontrivial_derivation_spec_polynomial_int`, and `AlgebraicGeometry.Scheme.Hom.subsingleton_derivation_id_spec_int`: non-vacuity and non-tautology witnesses on `Spec R[X] ⟶ Spec R`, `Spec ℤ[X] ⟶ Spec ℤ`, and `𝟙 (Spec ℤ)`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Iyengar 2007](https://doi.org/10.1090/conm/436/08410), *André-Quillen homology of commutative algebras*; [Kato 2000](https://doi.org/10.1142/s0129167x0000012x), *Log smooth deformation and moduli of log smooth curves*


### Functoriality Coherence and the Jacobi–Zariski First Fundamental Sequence

`PaperLib.AlgebraicGeometry.Differential.JacobiZariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Differential/JacobiZariski.lean) · 34 public theorems · 8 definitions · 913 lines

Given composable morphisms of schemes `f : X ⟶ Y` and `g : Y ⟶ S`, the canonical pullback morphism `differentialsPullback f g` (`ψ_{f,g} : f^* Ω_{Y/S} ⟶ Ω_{X/S}`) and relative projection `differentialsProj f g` (`π_{f,g} : Ω_{X/S} ⟶ Ω_{X/Y}`) assemble into the Jacobi–Zariski sequence of `𝒪_X`-modules `f^* Ω_{Y/S} ⟶ Ω_{X/S} ⟶ Ω_{X/Y} ⟶ 0`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.differentialsPullback_id_left`, `AlgebraicGeometry.Scheme.Hom.isIso_differentialsPullback_id_left`, `AlgebraicGeometry.Scheme.Hom.differentialsProj_id_left`, `AlgebraicGeometry.Scheme.Hom.differentialsProj_id_right`, `AlgebraicGeometry.Scheme.Hom.isIso_differentialsProj_id_right`, `AlgebraicGeometry.Scheme.Hom.pullbackComp_hom_app_comp_differentialsPullback`, `AlgebraicGeometry.Scheme.Hom.differentialsPullback_comp`, `AlgebraicGeometry.Scheme.Hom.differentialsProj_comp_differentialsProj`, `AlgebraicGeometry.Scheme.Hom.differentialsCongr_comp_differentialsProj_comp`: identity and pseudofunctorial composition coherences.
- `AlgebraicGeometry.Scheme.Hom.jacobiZariskiShortComplex`, `AlgebraicGeometry.Scheme.Hom.epi_differentialsProj`, `AlgebraicGeometry.Scheme.Hom.isColimitCoforkJacobiZariski`, `AlgebraicGeometry.Scheme.Hom.exact_jacobiZariskiShortComplex`, `AlgebraicGeometry.Scheme.Hom.cokernelDifferentialsPullbackIso`, `AlgebraicGeometry.Scheme.Hom.isZero_differentials_of_epi_differentialsPullback`: right exactness and cokernel identification for the first fundamental sequence.
- `AlgebraicGeometry.Scheme.Hom.mono_differentialsPullback_of_forall_formallySmooth_stalkMap`, `AlgebraicGeometry.Scheme.Hom.mono_differentialsPullback_of_smooth`, `AlgebraicGeometry.Scheme.Hom.shortExact_jacobiZariskiShortComplex`, `AlgebraicGeometry.Scheme.Hom.exists_open_splitting_jacobiZariskiShortComplex`: short exactness and Zariski-local splitting under smoothness.
- `AlgebraicGeometry.Scheme.Hom.isIso_differentialsPullback_iff_of_forall_formallySmooth_stalkMap`, `AlgebraicGeometry.Scheme.Hom.isIso_differentialsPullback_of_forall_formallyEtale_stalkMap`, `AlgebraicGeometry.Scheme.Hom.isIso_differentialsPullback_of_etale`, `AlgebraicGeometry.Scheme.Hom.differentialsPullbackEtaleIso`, `AlgebraicGeometry.Scheme.Hom.etale_of_isIso_differentialsPullback`, `AlgebraicGeometry.Scheme.Hom.etale_iff_isIso_differentialsPullback`: étale pullback isomorphism and smooth-tower converse criterion.
- `AlgebraicGeometry.Scheme.Hom.affinePlaneTower_jacobiZariski_witness`, `AlgebraicGeometry.Scheme.Hom.affineLineLocalizationAwayTwo_etale_witness`: non-vacuity and non-tautology witnesses on `𝔸²_ℤ ⟶ 𝔸¹_ℤ ⟶ Spec ℤ` and `Spec ℤ[X][1/2] ⟶ 𝔸¹_ℤ ⟶ Spec ℤ`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Iyengar 2007](https://doi.org/10.1090/conm/436/08410), *André-Quillen homology of commutative algebras*; [Kato 2000](https://doi.org/10.1142/s0129167x0000012x), *Log smooth deformation and moduli of log smooth curves*


### Logarithmic Derivations and Logarithmic Tangent and Cotangent Sheaves

`PaperLib.AlgebraicGeometry.Differential.Logarithmic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Differential/Logarithmic.lean) · 35 public theorems · 20 definitions · 1,474 lines

This module develops (under standard Lean axioms) ring-level logarithmic derivations along an ideal, explicit coordinate and logarithmic derivation bases on algebraic normal crossings charts, scheme-level logarithmic tangent and cotangent sheaves `𝒯_X(-log D)` and `Ω¹_X(log D)`, and quasi-coherence, finite local freeness, rank preservation, and injectivity of `Ω¹_{X/K} → Ω¹_X(log D)` for normal crossings ideal sheaves.

**Public declarations** (extracted from source; the module docstring lists none)

`logDerivationSubmodule`, `logDerivationSubmodule_def`, `mem_logDerivationSubmodule_iff`, `logDerivationSubmodule_top`, `logDerivationSubmodule_bot`, `mem_logDerivationSubmodule_span_singleton_iff`, `logDerivationSubmodule_span_singleton_mul_le`, `coordDeriv`, `coordDeriv_def`, `coordDeriv_coord_apply`, `coordDeriv_coord_X`, `coordDerivationBasis`, `coordDerivationBasis_apply`, `coordDerivationBasis_repr_apply`, `logDerivElem`, `coe_logDerivElem`, `logDerivationBasis`, `logDerivationBasis_apply`, `logDerivationBasis_repr_apply_eq`, `logTangentSubmodule`, `logTangentSubmodule_def`, `mem_logTangentSubmodule_iff`, `logTangentSheaf`, `logTangentSheaf_def`, `logTangentι`, `logTangentι_def`, `logTangentToRelativeTangent`, `logTangentToRelativeTangent_def`, `logCotangentSheaf`, `logCotangentSheaf_def`, `cotangentToLogCotangent`, `cotangentToLogCotangent_def`, `isIso_doubleDualMap_relativeDifferentials`, `tangentSectionsEquiv`, `tangentSectionsEquiv_apply`, `logTangentSectionsEquiv`, `logTangentSectionsEquiv_apply`, `isQuasicoherent_logTangentSheaf`, `isFiniteLocallyFree_logTangentSheaf`, `FiniteLocallyFreeSheaf.logTangent` …

**Sources**: [Esnault & Viehweg 1992](https://doi.org/10.1007/978-3-0348-8600-0), *Lectures on Vanishing Theorems*; [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Saito 1980](https://doi.org/10.15083/00039637), *Theory of logarithmic differential forms and logarithmic vector fields*; [Kato 2000](https://doi.org/10.1142/s0129167x0000012x), *Log smooth deformation and moduli of log smooth curves*


### Simple Normal Crossings Arrangements and Sub-Arrangement Sheaf Inclusions

`PaperLib.AlgebraicGeometry.Differential.LogarithmicArrangement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Differential/LogarithmicArrangement.lean) · 43 public theorems · 10 definitions · 1,188 lines

This module develops (under standard Lean axioms) smooth irreducible divisors, simple normal crossings (SNC) divisor arrangements, simultaneous aligned algebraic normal crossings charts for sub-arrangements, functorial sub-arrangement inclusions on logarithmic tangent and cotangent sheaves, the empty-arrangement isomorphism `Ω¹_{X/K} ≅ Ω¹_X(log ∅)`, and affine-plane witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSmoothIrreducibleDivisor`, `isSmoothIrreducibleDivisor_def`, `isSmoothIrreducibleDivisor_iff`, `ne_top`, `isEffectiveCartier`, `smooth_subscheme`, `isIntegral_subscheme`, `comap_iff_of_isIso`, `arrangementIdeal`, `arrangementIdeal_def`, `arrangementIdeal_empty`, `arrangementIdeal_singleton`, `arrangementIdeal_insert`, `arrangementIdeal_sdiff_mul`, `arrangementIdeal_le_of_mem`, `arrangementIdeal_le_of_subset`, `isEffectiveCartier_arrangementIdeal`, `support_arrangementIdeal`, `ideal_arrangementIdeal`, `comap_arrangementIdeal_of_isIso`, `IsSncArrangement`, `isSncArrangement_def`, `isSncArrangement_iff`, `isSncArrangement_iff_baseRingToStructurePresheaf`, `isSmoothIrreducibleDivisor`, `isNormalCrossings`, `isEffectiveCartier`, `smooth_over`, `exists_chart_le`, `exists_alignedCharts`, `subset`, `isSncArrangement_empty`, `IsSncArrangement.comap_of_iso`, `logTangentSubmodule_le_of_subset`, `logTangentSubInclusion`, `logTangentSubInclusion_def`, `logTangentSubInclusion_comp_ι`, `logTangentSubInclusion_refl`, `logTangentSubInclusion_trans`, `logCotangentSubInclusion` …

**Sources**: [Esnault & Viehweg 1992](https://doi.org/10.1007/978-3-0348-8600-0), *Lectures on Vanishing Theorems*; [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Saito 1980](https://doi.org/10.15083/00039637), *Theory of logarithmic differential forms and logarithmic vector fields*; [Deligne 1971](https://doi.org/10.1007/bf02684692), *Théorie de Hodge : II*


### Poincaré Residue Sequences, Logarithmic Determinant Classes, and Torelli Families

`PaperLib.AlgebraicGeometry.Differential.PoincareResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Differential/PoincareResidue.lean) · 16 public theorems · 4 definitions · 390 lines

This module develops the Poincaré residue exact sequence and Torelli arrangement framework for simple normal crossings (SNC) divisor arrangements on smooth algebraic varieties over a field $K$, proved unconditionally under standard Lean axioms:

1. **Divisor structure sheaves, Poincaré residue predicate, and Torelli families**: For any closed subscheme $D : X.\mathrm{IdealSheafData}$, `divisorStructureSheaf D` denotes the direct image $\iota_{D*} \mathcal{O}_D$ in $X.\mathrm{Modules}$. For a sub-arrangement $\mathcal{D}' \subseteq \mathcal{D}$ of an SNC arrangement $\mathcal{D}$, `IsPoincareResidueSeq K hsub h𝒟` asserts that `logCotangentSubInclusion K hsub h𝒟` fits into a short exact sequence with cokernel $\bigoplus_{D \in \mathcal{D} \setminus \mathcal{D}'} \iota_{D*} \mathcal{O}_D$. We establish base properties (`isZero_divisorStructureSheaf_top`, `isPoincareResidueSeq_refl`, `poincareResidueCokerIso`) and Torelli family predicates and affine-plane witnesses (`IsTorelliInFamily`).
2. **Deligne's Poincaré residue and logarithmic determinant theorems**: `deligne_poincareResidue_shortExact` (Deligne 1970, Ch. II, §3, Props. 3.3 & 3.6; Esnault–Viehweg 1992, §2.3), proved from `PoincareResidueMap`, and `deligne_logCotangent_det_class`, proved from `LogCotangentDet`.
3. **Corollaries**: Full Poincaré residue sequence `poincareResidue_full_shortExact` from $\Omega^1_{X/K}$ to $\Omega^1_X(\log \mathcal{D})$, singleton residue sequence `poincareResidue_singleton_shortExact`, and singleton determinant formula `lineBundleClass_det_logCotangent_singleton`.

**Public declarations** (extracted from source; the module docstring lists none)

`divisorStructureSheaf`, `divisorStructureSheaf_def`, `isZero_divisorStructureSheaf_top`, `IsPoincareResidueSeq`, `isPoincareResidueSeq_def`, `isPoincareResidueSeq_iff`, `isPoincareResidueSeq_refl`, `poincareResidueCokerIso`, `IsTorelliInFamily`, `isTorelliInFamily_def`, `isTorelliInFamily_iff`, `IsTorelliInFamily.mono`, `isTorelliInFamily_singleton`, `deligne_poincareResidue_shortExact`, `deligne_logCotangent_det_class`, `poincareResidue_full_shortExact`, `poincareResidue_singleton_shortExact`, `lineBundleClass_det_logCotangent_singleton`, `isPoincareResidueSeq_empty_affineSpace`, `isTorelliInFamily_empty_affineSpace`

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Esnault & Viehweg 1992](https://doi.org/10.1007/978-3-0348-8600-0), *Lectures on Vanishing Theorems*; [Deligne 1971](https://doi.org/10.1007/bf02684692), *Théorie de Hodge : II*; [Saito 1980](https://doi.org/10.15083/00039637), *Theory of logarithmic differential forms and logarithmic vector fields*


### Differential Criteria for Formally Unramified, Unramified, and Étale Morphisms

`PaperLib.AlgebraicGeometry.Differential.UnramifiedEtale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Differential/UnramifiedEtale.lean) · 72 public theorems · 5 definitions · 987 lines

Building on `PaperLib.AlgebraicGeometry.Differential.Defs` and `PaperLib.AlgebraicGeometry.Differential.Basic`, this module establishes the differential characterizations of formally unramified, unramified, and étale morphisms of schemes, the closedness and affine Fitting/annihilator descriptions of the differential support, the openness and universal maximality of the unramified locus, and explicit counterexample witnesses showing the irredundancy of flatness, finite presentation, and vanishing differentials in the étale criterion:

1. **Formally unramified and unramified morphisms**: for an arbitrary morphism of schemes `f : X ⟶ S`, `FormallyUnramified f` holds if and only if `Limits.IsZero f.differentials` (equivalently every stalk `(Ω_{X/S})_x` is a subsingleton, every section module `Γ(f.differentials, U)` is a subsingleton, `(f.stalkMap x).hom.FormallyUnramified` holds at every `x : X`, or `f.universalDerivation = 0`). Consequently, `TauCeti.AlgebraicGeometry.Unramified f` holds if and only if `LocallyOfFiniteType f` and `Limits.IsZero f.differentials`.
2. **Differential support, annihilator and zeroth Fitting ideals, and unramified locus**: the stalkwise support `f.differentialSupport = {x : X | Nontrivial (f.differentials.presheaf.stalk x)}` coincides for arbitrary `f` with `f.ramificationLocus`. When `LocallyOfFiniteType f`, `f.differentialSupport` equals the support of both `f.differentials.annihilator` and `f.differentials.fittingIdeal _ 0`, hence is closed in `X`, and on affine open charts `U ≤ f ⁻¹ᵁ V` agrees inside `U` with the zero loci of both `Ann_{Γ(X, U)}(Ω[Γ(X, U)/Γ(S, V)])` and `Fitt_0(Ω[Γ(X, U)/Γ(S, V)])`. Its open complement `f.unramifiedLocus` is the largest open subscheme of `X` whose composition with `f` is unramified.
3. **Étale differential criteria and irredundancy witnesses**: for arbitrary `f : X ⟶ S`, the four conditions `Etale f`, `SmoothOfRelativeDimension 0 f`, `Smooth f ∧ Limits.IsZero f.differentials`, and `Flat f ∧ LocallyOfFinitePresentation f ∧ Limits.IsZero f.differentials` are equivalent (`etale_tfae`), and none of the three conditions in the flat finitely presented differential criterion can be omitted.

**Main declarations**

- All declarations below live in the namespace `AlgebraicGeometry.Scheme.Hom`:
- `AlgebraicGeometry.Scheme.Hom.isZero_differentials_iff_forall_subsingleton_sections`, `AlgebraicGeometry.Scheme.Hom.isZero_differentials_iff_forall_subsingleton_stalk`, `AlgebraicGeometry.Scheme.Hom.isZero_differentials_iff_universalDerivation_eq_zero`, and `AlgebraicGeometry.Scheme.Hom.isZero_differentials_iff_forall_subsingleton_derivation`: equivalent sectionwise, stalkwise, and derivation characterizations of `IsZero f.differentials`.
- `AlgebraicGeometry.Scheme.Hom.formallyUnramified_stalkMap_iff_subsingleton_stalk`, `AlgebraicGeometry.Scheme.Hom.formallyUnramified_iff_isZero_differentials`, `AlgebraicGeometry.Scheme.Hom.formallyUnramified_iff_universalDerivation_eq_zero`, `AlgebraicGeometry.Scheme.Hom.formallyUnramified_iff_forall_subsingleton_stalk`, `AlgebraicGeometry.Scheme.Hom.formallyUnramified_iff_forall_stalkMap`, and `AlgebraicGeometry.Scheme.Hom.unramified_iff_locallyOfFiniteType_and_isZero_differentials`: differential characterizations of formal unramifiedness and unramifiedness.
- `AlgebraicGeometry.Scheme.Hom.differentialSupport`, `AlgebraicGeometry.Scheme.Hom.differentialAnnihilator`, `AlgebraicGeometry.Scheme.Hom.differentialFittingIdeal`, `AlgebraicGeometry.Scheme.Hom.support_annihilator_differentials`, `AlgebraicGeometry.Scheme.Hom.support_fittingIdeal_zero_differentials`, `AlgebraicGeometry.Scheme.Hom.isClosed_differentialSupport`, `AlgebraicGeometry.Scheme.Hom.mem_differentialSupport_iff_mem_zeroLocus_annihilator`, and `AlgebraicGeometry.Scheme.Hom.mem_differentialSupport_iff_mem_zeroLocus_fittingIdeal_zero`: support of `Ω_{X/S}`, comparison with `ramificationLocus`, closedness, and affine zero-locus descriptions via annihilators and zeroth Fitting ideals.
- `AlgebraicGeometry.Scheme.Hom.unramifiedLocus`, `AlgebraicGeometry.Scheme.Hom.instUnramifiedCompUnramifiedLocus`, `AlgebraicGeometry.Scheme.Hom.unramified_ι_comp_iff`, and `AlgebraicGeometry.Scheme.Hom.unramified_comp_iff_opensRange_le`: the open unramified locus and its universal maximality property among open subschemes and open immersions.
- `AlgebraicGeometry.Scheme.Hom.etale_iff_smooth_and_isZero_differentials`, `AlgebraicGeometry.Scheme.Hom.smoothOfRelativeDimension_zero_iff_smooth_and_isZero_differentials`, `Scheme.Hom.etale_iff_flat_and_locallyOfFinitePresentation_and_isZero_differentials`, and `AlgebraicGeometry.Scheme.Hom.etale_tfae`: differential characterizations of étale morphisms.
- `AlgebraicGeometry.Scheme.Hom.specEvalZeroHom`, `AlgebraicGeometry.Scheme.Hom.specEvalZeroHom_irredundancy`, `AlgebraicGeometry.Scheme.Hom.specEvalZeroHom_irredundancy_rat`, `AlgebraicGeometry.Scheme.Hom.specAlgebraMap_int_rat_irredundancy`, `AlgebraicGeometry.Scheme.Hom.specAlgebraMap_polynomial_irredundancy`, `AlgebraicGeometry.Scheme.Hom.specAlgebraMap_polynomial_rat_irredundancy`, and `AlgebraicGeometry.Scheme.Hom.specAlgebraMap_localizationAway_two_int_witness`: irredundancy counterexamples and nontrivial positive étale witness.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Iyengar 2007](https://doi.org/10.1090/conm/436/08410), *André-Quillen homology of commutative algebras*; [Vistoli 2004](https://arxiv.org/abs/math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*


