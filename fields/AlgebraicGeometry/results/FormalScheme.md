# Formal Scheme

Area `PaperLib.AlgebraicGeometry.FormalScheme` of DeepMind's PaperLib: 9 modules, 367 public theorems, 131 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Affine` | 44 | Affine Formal Schemes and Full Faithfulness of the Formal Spectrum |
| `Basic` | 40 | Global Formal Schemes, Affine Formal Open Bases, Gluing, and Scheme Embedding |
| `GmSharpFilteredSenHiggs/FilteredSenHiggs` | 43 | Cartier–Sen Equivalence for `𝔾_m^♯`-Comodules and Filtered Sen–Hodge–Higgs Algebra |
| `GmSharpFilteredSenHiggs/GmSharpHopf` | 43 | Affine Divided-Power Multiplicative Group Scheme `𝔾_m^♯` |
| `LocalSpecLimit` | 20 | Morphisms from Spectra of Adically Complete Local Rings |
| `Noetherian` | 32 | Locally Noetherian and Noetherian Formal Schemes |
| `Specialization` | 30 | Formal-Scheme Specialization Map and `ℤ_[p]` Witnesses |
| `SpfAdicNakayamaInterop/SpfCarrierProductAdicNakayamaBridge` | 56 | Formal Spectrum Carrier Decompositions, Adic Nakayama Lifting, and Torsion Cosupport |
| `Thickening` | 59 | Infinitesimal Thickenings, Colimit Presentations, and Completed Tensor Products |

### Affine Formal Schemes and Full Faithfulness of the Formal Spectrum

`PaperLib.AlgebraicGeometry.FormalScheme.Affine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FormalScheme/Affine.lean) · 44 public theorems · 17 definitions · 1,056 lines

This module develops the category of complete separated adic rings of finite ideal type, global-section recovery and automatic continuity for morphisms between formal spectra, full faithfulness of the contravariant formal spectrum functor, the anti-equivalence with the category of affine formal schemes, compatibility with ordinary affine schemes via discrete adic topologies, and non-degeneracy and scheme-versus-formal-scheme separation over formal power series rings:

1. **Category of adic rings and affine formal schemes**: `TauCeti.TopCommRingCat.isAdic`, `TauCeti.AdicTopCommRingCat` (`of`, `ofDiscrete`), `TauCeti.FormalScheme.Spf.inducedRingHom`, `AlgebraicGeometry.LocallyRingedSpace.IsAffineFormalScheme`, `AlgebraicGeometry.LocallyRingedSpace.isAffineFormalScheme`, and `TauCeti.FormalScheme.AffineFormalScheme`.
2. **Stalk units, prime pullback, and automatic continuity**: `TauCeti.FormalScheme.Spf.isUnit_germ_top_globalSectionsIso_inv_iff`, `TauCeti.FormalScheme.Spf.coe_base_apply_eq_comap_inducedRingHom`, and `TauCeti.FormalScheme.Spf.continuous_inducedRingHom`.
3. **Full faithfulness, anti-equivalence, and power-series separation**: `TauCeti.FormalScheme.Spf.map_inducedRingHom`, `TauCeti.FormalScheme.Spf.homEquiv`, `TauCeti.FormalScheme.spfFunctor`, `TauCeti.FormalScheme.spfFunctorFullyFaithful`, `TauCeti.FormalScheme.adicTopCommRingCatOpEquivAffineFormalScheme`, `PowerSeries.adicTopCommRingCat`, `PowerSeries.not_exists_scheme_iso_spf_powerSeries`, `AlgebraicGeometry.LocallyRingedSpace.exists_nontrivial_isAffineFormalScheme`, and `AlgebraicGeometry.LocallyRingedSpace.exists_nontrivial_not_isAffineFormalScheme`.

**Main declarations**

- `TauCeti.TopCommRingCat.isAdic`, `TauCeti.AdicTopCommRingCat`, `TauCeti.AdicTopCommRingCat.of`, `TauCeti.AdicTopCommRingCat.ofDiscrete`, `TauCeti.FormalScheme.Spf.inducedRingHom`
- `AlgebraicGeometry.LocallyRingedSpace.IsAffineFormalScheme`, `AlgebraicGeometry.LocallyRingedSpace.isAffineFormalScheme`, `TauCeti.FormalScheme.AffineFormalScheme`
- `TauCeti.FormalScheme.Spf.isUnit_germ_top_globalSectionsIso_inv_iff`, `TauCeti.FormalScheme.Spf.coe_base_apply_eq_comap_inducedRingHom`, `TauCeti.FormalScheme.Spf.continuous_inducedRingHom`, `TauCeti.FormalScheme.Spf.map_inducedRingHom`, `TauCeti.FormalScheme.Spf.homEquiv`
- `TauCeti.FormalScheme.spfFunctor`, `TauCeti.FormalScheme.spfFunctorFullyFaithful`, `TauCeti.FormalScheme.essImage_spfFunctor_iff`, `TauCeti.FormalScheme.adicTopCommRingCatOpEquivAffineFormalScheme`
- `PowerSeries.xIdeal`, `PowerSeries.adicTopCommRingCat`, `PowerSeries.spfAdicTopCommRingCatHomeomorph`, `PowerSeries.not_exists_scheme_iso_spf_powerSeries`, `AlgebraicGeometry.LocallyRingedSpace.exists_nontrivial_not_isAffineFormalScheme`

**Sources**: [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*


### Global Formal Schemes, Affine Formal Open Bases, Gluing, and Scheme Embedding

`PaperLib.AlgebraicGeometry.FormalScheme.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FormalScheme/Basic.lean) · 40 public theorems · 17 definitions · 882 lines

This module develops global Grothendieck formal schemes as locally ringed spaces covered by affine formal open subsets, establishes the topological basis characterization and permanence under open immersions and small categorical coproducts, constructs local morphism gluing and extensionality on open covers, and embeds the category of ordinary schemes fully and faithfully into formal schemes:

1. **Affine formal opens and global formal schemes**: `AlgebraicGeometry.LocallyRingedSpace.affineFormalOpens`, `AlgebraicGeometry.LocallyRingedSpace.IsFormalScheme`, `AlgebraicGeometry.LocallyRingedSpace.isFormalScheme`, and the full subcategory `AlgebraicGeometry.FormalScheme` inside `LocallyRingedSpace.{u}`, together with `T₀` separation `AlgebraicGeometry.LocallyRingedSpace.t0Space_of_isFormalScheme`.
2. **Topological basis and open-immersion permanence**: `TauCeti.FormalScheme.Spf.basicOpen_mem_affineFormalOpens`, `TauCeti.FormalScheme.Spf.isBasis_affineFormalOpens`, `AlgebraicGeometry.LocallyRingedSpace.isFormalScheme_iff_isBasis_affineFormalOpens`, `AlgebraicGeometry.LocallyRingedSpace.IsFormalScheme.of_isOpenImmersion`, `AlgebraicGeometry.LocallyRingedSpace.instIsFormalSchemeRestrict`, and `AlgebraicGeometry.LocallyRingedSpace.IsFormalScheme.of_openImmersion_cover`.
3. **Small coproducts, initial formal schemes, local gluing, and scheme embedding**: small coproducts and creation/preservation in `AlgebraicGeometry.FormalScheme`, initiality of empty formal schemes and `Spf PUnit`, local morphism gluing and extensionality (`AlgebraicGeometry.LocallyRingedSpace.glueMorphisms`, `AlgebraicGeometry.FormalScheme.glueMorphisms`), the fully faithful functor `AlgebraicGeometry.Scheme.toFormalSchemeFunctor`, and separation witnesses.

**Main declarations**

- `AlgebraicGeometry.LocallyRingedSpace.affineFormalOpens`, `AlgebraicGeometry.LocallyRingedSpace.IsFormalScheme`, `AlgebraicGeometry.LocallyRingedSpace.isFormalScheme`, `AlgebraicGeometry.FormalScheme`
- `TauCeti.FormalScheme.Spf.basicOpen_mem_affineFormalOpens`, `TauCeti.FormalScheme.Spf.isBasis_affineFormalOpens`, `AlgebraicGeometry.LocallyRingedSpace.isFormalScheme_iff_isBasis_affineFormalOpens`
- `AlgebraicGeometry.LocallyRingedSpace.restrictIsoOfRangeEq`, `AlgebraicGeometry.LocallyRingedSpace.IsFormalScheme.of_isOpenImmersion`, `AlgebraicGeometry.LocallyRingedSpace.IsFormalScheme.of_openImmersion_cover`
- `AlgebraicGeometry.LocallyRingedSpace.instIsClosedUnderColimitsOfShapeDiscreteIsFormalScheme`, `AlgebraicGeometry.FormalScheme.instHasColimitsOfShapeDiscrete`, `AlgebraicGeometry.FormalScheme.isInitialOfIsEmpty`
- `AlgebraicGeometry.LocallyRingedSpace.hom_ext_of_ofRestrict`, `AlgebraicGeometry.LocallyRingedSpace.glueMorphisms`, `AlgebraicGeometry.FormalScheme.hom_ext_of_ofRestrict`, `AlgebraicGeometry.FormalScheme.glueMorphisms`
- `AlgebraicGeometry.Scheme.toFormalSchemeFunctor`, `AlgebraicGeometry.Scheme.toFormalSchemeFunctorFullyFaithful`, `AlgebraicGeometry.FormalScheme.exists_not_essImage_toFormalSchemeFunctor`, `AlgebraicGeometry.LocallyRingedSpace.exists_nontrivial_not_isFormalScheme`

**Sources**: [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*; [Strickland 1999](https://doi.org/10.1090/conm/239/03608), *Formal schemes and formal groups*; [Meredith 1972](https://doi.org/10.1017/s0027763000014641), *Weak Formal Schemes*


### Cartier–Sen Equivalence for `𝔾_m^♯`-Comodules and Filtered Sen–Hodge–Higgs Algebra

`PaperLib.AlgebraicGeometry.FormalScheme.GmSharpFilteredSenHiggs.FilteredSenHiggs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FormalScheme/GmSharpFilteredSenHiggs/FilteredSenHiggs.lean) · 43 public theorems · 30 definitions · 1,330 lines

This module establishes the algebraic and `I`-adic Cartier–Sen equivalences between `𝔾_m^♯`-comodules and locally Sen-nilpotent / `I`-adically topologically quasi-nilpotent Sen endomorphisms, together with conjugate-filtered Sen modules, their extended Rees Weyl shifts, special fiber associated graded identifications, and commuting graded Higgs differentials on smooth polynomial models. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.FormalScheme.senRisingPoly` and `PaperLib.AlgebraicGeometry.FormalScheme.senComoduleCoeff`: rising-factorial Sen operators `∏_{k=0}^{n-1} (Θ + k · 1)` and signed comodule coefficients `(-1)^n ∏_{k=0}^{n-1} (Θ + k)`.
- `PaperLib.AlgebraicGeometry.FormalScheme.IsLocallySenNilpotent` and `PaperLib.AlgebraicGeometry.FormalScheme.IsAdicallySenNilpotent`: local Sen-nilpotence and `I`-adic topological quasi-nilpotence predicates on `Module.End R M`.
- `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpComoduleSen`, `PaperLib.AlgebraicGeometry.FormalScheme.comoduleOfLocallySenNilpotent`, and `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpComoduleEquivSen`: Sen operator extraction, inverse coaction reconstruction, and algebraic Cartier–Sen bijection.
- `PaperLib.AlgebraicGeometry.FormalScheme.AdicGmSharpComodule` and `PaperLib.AlgebraicGeometry.FormalScheme.adicGmSharpComoduleEquivSen`: inverse systems of `𝔾_m^♯`-comodules on `M / I^e M` and the `I`-adic Cartier–Sen equivalence on `I`-adically complete modules.
- `PaperLib.AlgebraicGeometry.FormalScheme.FilteredSenModule` and `PaperLib.AlgebraicGeometry.FormalScheme.FilteredSenHom`: conjugate-filtered Sen modules `(M, Fil_•, Θ)` satisfying `(Θ + i)(Fil_i) ⊆ Fil_{i-1}`, and their morphisms.
- `PaperLib.AlgebraicGeometry.FormalScheme.FilteredSenModule.ExtendedRees`, `PaperLib.AlgebraicGeometry.FormalScheme.FilteredSenModule.reesShiftT`, `PaperLib.AlgebraicGeometry.FormalScheme.FilteredSenModule.reesSen`, `PaperLib.AlgebraicGeometry.FormalScheme.FilteredSenModule.weylShiftMap`, `PaperLib.AlgebraicGeometry.FormalScheme.FilteredSenModule.reesSpecialFiberEquivGr`, and `PaperLib.AlgebraicGeometry.FormalScheme.FilteredSenModule.gradedHiggs`: extended Rees module `⨁_i Fil_i M`, shift `t`, Weyl-shift maps, special fiber `Rees/t ≃ ⨁ gr_i`, and graded Higgs differentials.
- `PaperLib.AlgebraicGeometry.FormalScheme.polyDegreeFil`, `PaperLib.AlgebraicGeometry.FormalScheme.polyHiggsDeriv`, `PaperLib.AlgebraicGeometry.FormalScheme.polyEulerSen`, and `PaperLib.AlgebraicGeometry.FormalScheme.polyEulerFilteredSen`: smooth polynomial model `MvPolynomial σ R` with total-degree filtration, coordinate Higgs derivations, and Euler–Sen operator.

**Main results**

- `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpComoduleHom_iff_comm_sen`: `R`-linear maps intertwine `GmSharpPDAlgebra R`-coactions iff they commute with the canonical Sen operators.
- `PaperLib.AlgebraicGeometry.FormalScheme.padicInt_smul_p_isAdicallySenNilpotent`: separation between `p`-adic quasi-nilpotence and local Sen-nilpotence on `ℤ_[p]` via `p · id`.
- `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpPDHopfAlgebra_comoduleNilpotentSen`: unified algebraic and `p`-adic Cartier–Sen equivalence together with `p`-adic completeness of `ℤ_[p]` and the `ℤ_[p]` separation theorem.
- `PaperLib.AlgebraicGeometry.FormalScheme.FilteredSenModule.senOnGr_eq_neg_smul` and `FilteredSenModule.isLocallySenNilpotent_of_fil_neg_one_eq_bot` (in `PaperLib.AlgebraicGeometry.FormalScheme`): scalar action by `-i` on `gr_i M` and local Sen-nilpotence when `Fil_{-1} = ⊥`.
- `PaperLib.AlgebraicGeometry.FormalScheme.FilteredSenModule.reesSen_add_smul_eq_shiftT` and `PaperLib.AlgebraicGeometry.FormalScheme.polyHiggsDeriv_comm_polyEulerSen`: extended Rees Weyl-shift identity and Weyl commutator `[∂_j, Θ_Euler] = -∂_j`.
- `PaperLib.AlgebraicGeometry.FormalScheme.filteredSen_reesShift_hodgeHiggs`: combined theorem on extended Rees shifts, special fiber, smooth polynomial Higgs model, and filtration stability versus the Griffiths–Sen shift.

**Sources**: [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynômes et lois formelles en théorie des modules*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*


### Affine Divided-Power Multiplicative Group Scheme `𝔾_m^♯`

`PaperLib.AlgebraicGeometry.FormalScheme.GmSharpFilteredSenHiggs.GmSharpHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FormalScheme/GmSharpFilteredSenHiggs/GmSharpHopf.lean) · 43 public theorems · 18 definitions · 690 lines

This module constructs the affine divided-power multiplicative group scheme `𝔾_m^♯` over an arbitrary commutative ring `R`, together with its coordinate ring `D_{𝔾_m}({1}) = Γ_R(R)`, divided-power basis `{(u - 1)^{[n]}}`, multiplicative bialgebra structure, and localized Hopf algebra `H_{𝔾_m^♯}(R) = D_{𝔾_m}({1})[u⁻¹]`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.FormalScheme.GmSharpPDAlgebra`: divided-power envelope `D_{𝔾_m}({1}) := DividedPowerAlgebra R R` with generators `gmSharpDP R n = (u - 1)^{[n]}`, coordinate `gmSharpX R = x`, and multiplicative coordinate `gmSharpCoordU R = u = 1 + x`.
- `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpLiftSeq`: universal `R`-algebra lift from `GmSharpPDAlgebra R` sending `(u - 1)^{[n]}` to a divided-power sequence `c n`.
- `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpCoeff` and `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpBasis`: dual coordinate functionals `γ_n` and the canonical free `R`-basis `{(u - 1)^{[n]}}_{n : ℕ}` of `GmSharpPDAlgebra R`.
- `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpComulAlgHom`, `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpCounitAlgHom`, and `PaperLib.AlgebraicGeometry.FormalScheme.instBialgebraGmSharpPDAlgebra`: multiplicative commutative `R`-bialgebra structure on `GmSharpPDAlgebra R`.
- `PaperLib.AlgebraicGeometry.FormalScheme.GmSharpHopf`, `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpHopfComulAlgHom`, `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpHopfCounitAlgHom`, `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpHopfAntipodeAlgHom`, and `PaperLib.AlgebraicGeometry.FormalScheme.instHopfAlgebraGmSharpHopf`: localized commutative `R`-Hopf algebra `D_{𝔾_m}({1})[u⁻¹]` and its antipode.

**Main results**

- `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpPDAlgebra_algHom_ext` and `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpHopf_algHom_ext`: algebra-homomorphism extensionality on divided-power generators.
- `PaperLib.AlgebraicGeometry.FormalScheme.gmSharp_eq_sum_range_dp`: finite divided-power basis expansion in `GmSharpPDAlgebra R`.
- `PaperLib.AlgebraicGeometry.FormalScheme.gmSharp_comul_dp` and `PaperLib.AlgebraicGeometry.FormalScheme.gmSharp_comul_coordU`: comultiplication formulas `Δ((u - 1)^{[n]}) = ∑_{a+b=n} (u - 1)^{[a]} ⊗ u^a (u - 1)^{[b]}` and `Δ(u) = u ⊗ u`.
- `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpHopf_antipode_apply_dp`, `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpHopf_antipode_apply_u`, and `PaperLib.AlgebraicGeometry.FormalScheme.gmSharpHopf_antipode_apply_uInv`: antipode formulas `S((u - 1)^{[n]}) = (-u⁻¹)^n (u - 1)^{[n]}`, `S(u) = u⁻¹`, and `S(u⁻¹) = u`.

**Sources**: [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynômes et lois formelles en théorie des modules*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*


### Morphisms from Spectra of Adically Complete Local Rings

`PaperLib.AlgebraicGeometry.FormalScheme.LocalSpecLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FormalScheme/LocalSpecLimit.lean) · 20 public theorems · 8 definitions · 575 lines

Let `A` be a local ring, let `𝔞 : Ideal A` be a proper ideal (`𝔞 ≠ ⊤`), and assume that `A` is `𝔞`-adically complete and separated (`IsAdicComplete 𝔞 A`). For any scheme `S`, morphism `f : Spec A ⟶ S`, and `S`-scheme `p : X ⟶ S`, restriction along the closed immersions `ι_n : Spec (A ⧸ 𝔞 ^ (n + 1)) ⟶ Spec A` induces a bijection between `S`-morphisms `Spec A ⟶ X` and compatible systems `(g_n : Spec (A ⧸ 𝔞 ^ (n + 1)) ⟶ X)_{n ≥ 0}` of `S`-morphisms (`g_n ≫ p = ι_n ≫ f` and `t_n ≫ g_{n+1} = g_n`). No Noetherian or finite-ideal-type assumption is required. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.FormalScheme.adicThickeningIncl`: the closed immersion `Spec (A ⧸ 𝔞 ^ (n + 1)) ⟶ Spec A`.
- `PaperLib.AlgebraicGeometry.FormalScheme.adicThickeningTransition`: the transition morphism `Spec (A ⧸ 𝔞 ^ (n + 1)) ⟶ Spec (A ⧸ 𝔞 ^ (n + 2))`.
- `PaperLib.AlgebraicGeometry.FormalScheme.AdicCompatibleSystem`: the subtype of compatible systems of `S`-morphisms `Spec (A ⧸ 𝔞 ^ (n + 1)) ⟶ X`.
- `PaperLib.AlgebraicGeometry.FormalScheme.homSpecToAdicCompatibleSystem`: the canonical restriction map from `{ g : Spec A ⟶ X // g ≫ p = f }` to `AdicCompatibleSystem 𝔞 f p`.
- `PaperLib.AlgebraicGeometry.FormalScheme.homSpecEquivAdicCompatibleSystem`: the canonical bijection `{ g : Spec A ⟶ X // g ≫ p = f } ≃ AdicCompatibleSystem 𝔞 f p`.
- `PaperLib.AlgebraicGeometry.FormalScheme.homSpecEquivAdicCompatibleSystemPowerSeries`: specialization of `homSpecEquivAdicCompatibleSystem` to `k⟦T⟧` over a field `k` and the ideal `(T)`.
- `PaperLib.AlgebraicGeometry.FormalScheme.homSpecEquivAdicCompatibleSystemPowerSeriesRat`: specialization of `homSpecEquivAdicCompatibleSystemPowerSeries` to `ℚ⟦T⟧`.

**Main results**

- Inside `PaperLib.AlgebraicGeometry.FormalScheme`:
- `adicThickeningTransition_comp_ι`: compatibility of transition morphisms with `adicThickeningIncl`.
- `adicThickeningTransition_comp_val`: transition compatibility for elements of `AdicCompatibleSystem`.
- `homSpecToAdicCompatibleSystem_apply`, `homSpecEquivAdicCompatibleSystem_apply`, `homSpecToAdicCompatibleSystem_homSpecEquivAdicCompatibleSystem_symm`, `homSpecEquivAdicCompatibleSystem_symm_homSpecToAdicCompatibleSystem`, `homSpecEquivAdicCompatibleSystem_symm_apply`: forward and inverse characterization lemmas for `homSpecEquivAdicCompatibleSystem`.
- `bijOn_homSpec_adicCompatibleSystem`: set-level `Set.BijOn` characterization of the inverse-limit bijection.
- `homSpecEquivAdicCompatibleSystemPowerSeries_apply`, `homSpecToAdicCompatibleSystem_powerSeries_symm`, `homSpecEquivAdicCompatibleSystemPowerSeries_symm_toSystem`, `homSpecEquivAdicCompatibleSystemPowerSeries_symm_apply`: characterization lemmas for `k⟦T⟧` (together with the corresponding `PowerSeriesRat` specializations for `ℚ⟦T⟧`).

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Locally Noetherian and Noetherian Formal Schemes

`PaperLib.AlgebraicGeometry.FormalScheme.Noetherian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FormalScheme/Noetherian.lean) · 32 public theorems · 6 definitions · 964 lines

This module develops Noetherian affine formal schemes, locally Noetherian formal schemes, and Noetherian formal schemes over `LocallyRingedSpace` and the full subcategory `AlgebraicGeometry.FormalScheme`:

1. **Noetherian affine formal opens and (locally) Noetherian formal schemes**: `LocallyRingedSpace.IsNoetherianAffineFormalScheme`, `LocallyRingedSpace.noetherianAffineFormalOpens`, `LocallyRingedSpace.IsLocallyNoetherianFormalScheme`, `LocallyRingedSpace.IsNoetherianFormalScheme`, and their counterparts `FormalScheme.IsLocallyNoetherian` and `FormalScheme.IsNoetherian`.
2. **Topological basis, completed-localization permanence, and open immersions**: `TauCeti.FormalScheme.Spf.instNoetherianSpace`, `TauCeti.FormalScheme.Spf.basicOpen_mem_noetherianAffineFormalOpens`, `TauCeti.FormalScheme.Spf.isBasis_noetherianAffineFormalOpens`, `LocallyRingedSpace.isLocallyNoetherianFormalScheme_iff_isBasis_noetherianAffineFormalOpens`, `LocallyRingedSpace.IsLocallyNoetherianFormalScheme.of_isOpenImmersion`, and `LocallyRingedSpace.IsLocallyNoetherianFormalScheme.of_openImmersion_cover`.
3. **Stalk Noetherianity and Noetherian topological spaces**: `TauCeti.FormalScheme.Spf.instIsNoetherianRingStalk`, `LocallyRingedSpace.instIsNoetherianRingStalk`, `LocallyRingedSpace.IsLocallyNoetherianFormalScheme.exists_open_noetherianSpace`, and `LocallyRingedSpace.instNoetherianSpaceOfIsNoetherianFormalScheme`.
4. **Finite-atlas characterizations, ordinary scheme bridges, and separation witnesses**: `LocallyRingedSpace.isNoetherianFormalScheme_iff_exists_finite_cover`, `LocallyRingedSpace.isNoetherianFormalScheme_iff_exists_finset_cover`, `Scheme.instIsLocallyNoetherianFormalSchemeToLocallyRingedSpace`, `Scheme.instIsNoetherianFormalSchemeToLocallyRingedSpace`, `PowerSeries.instIsNoetherianFormalSchemeSpfAdicTopCommRingCat`, and the infinite-variable discrete formal spectrum separation witness `LocallyRingedSpace.exists_isAffineFormalScheme_not_isLocallyNoetherianFormalScheme`.

**Main declarations**

- `AlgebraicGeometry.LocallyRingedSpace.IsNoetherianAffineFormalScheme`, `AlgebraicGeometry.LocallyRingedSpace.noetherianAffineFormalOpens`, `AlgebraicGeometry.LocallyRingedSpace.IsLocallyNoetherianFormalScheme`, `AlgebraicGeometry.LocallyRingedSpace.IsNoetherianFormalScheme`
- `AlgebraicGeometry.FormalScheme.IsLocallyNoetherian`, `AlgebraicGeometry.FormalScheme.IsNoetherian`
- `TauCeti.FormalScheme.Spf.instNoetherianSpace`, `TauCeti.FormalScheme.Spf.basicOpen_mem_noetherianAffineFormalOpens`, `TauCeti.FormalScheme.Spf.isBasis_noetherianAffineFormalOpens`
- `AlgebraicGeometry.LocallyRingedSpace.IsLocallyNoetherianFormalScheme.of_isOpenImmersion`, `TauCeti.FormalScheme.Spf.instIsNoetherianRingStalk`, `AlgebraicGeometry.LocallyRingedSpace.instIsNoetherianRingStalk`, `AlgebraicGeometry.LocallyRingedSpace.instNoetherianSpaceOfIsNoetherianFormalScheme`
- `AlgebraicGeometry.LocallyRingedSpace.isNoetherianFormalScheme_iff_exists_finite_cover`, `AlgebraicGeometry.Scheme.instIsLocallyNoetherianFormalSchemeToLocallyRingedSpace`, `AlgebraicGeometry.Scheme.instIsNoetherianFormalSchemeToLocallyRingedSpace`

**Sources**: [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Formal-Scheme Specialization Map and `ℤ_[p]` Witnesses

`PaperLib.AlgebraicGeometry.FormalScheme.Specialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FormalScheme/Specialization.lean) · 30 public theorems · 5 definitions · 471 lines

For a commutative topological ring `A`, a pair of definition `P = (A₀, I)`, and a subring `A⁺ ⊆ A` with `A₀ ≤ A⁺`, each point `v ∈ Spa(A, A⁺)` determines an open prime center ideal `centerIdeal P hP v = {a ∈ A₀ | v(a) < 1}` containing `I` and `supp(v) ∩ A₀`, defining the formal specialization map `formalSp P hP : spa Aplus → Spf.carrier P.ringOfDefinition`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.FormalScheme.centerIdeal`, `PaperLib.AlgebraicGeometry.FormalScheme.formalSp`: open prime center ideal `𝔠_P(v)` and formal specialization map `sp_{P, A⁺} : Spa(A, A⁺) → Spf(A₀)`.
- `PaperLib.AlgebraicGeometry.FormalScheme.adicRingOfDefinitionEquiv`: canonical ring equivalence `A ≃+* (PairOfDefinition.adic I hI hfg).ringOfDefinition` for an `I`-adic ring with `I.FG`.
- `PaperLib.AlgebraicGeometry.FormalScheme.padicIntGenericPoint`, `PaperLib.AlgebraicGeometry.FormalScheme.padicIntClosedPoint`: the analytic `p`-adic generic point and non-analytic trivial closed point of `Spa(ℤ_[p], ℤ_[p])`.

**Main results**

- `PaperLib.AlgebraicGeometry.FormalScheme.instIsPrimeCenterIdeal`, `PaperLib.AlgebraicGeometry.FormalScheme.idealOfDefinition_le_centerIdeal`, `PaperLib.AlgebraicGeometry.FormalScheme.comap_supp_le_centerIdeal`, `PaperLib.AlgebraicGeometry.FormalScheme.isOpen_centerIdeal`: primality, ideal containment, and openness of the center ideal `𝔠_P(v)`.
- `PaperLib.AlgebraicGeometry.FormalScheme.formalSp_preimage_basicOpen`, `PaperLib.AlgebraicGeometry.FormalScheme.continuous_formalSp`, `PaperLib.AlgebraicGeometry.FormalScheme.formalSp_specializes`, `PaperLib.AlgebraicGeometry.FormalScheme.isSpectralMap_formalSp`, `PaperLib.AlgebraicGeometry.FormalScheme.formalSp_spaComap`, `PaperLib.AlgebraicGeometry.FormalScheme.spaTrivialHomeomorph_comp_formalSp_adic`, `PaperLib.AlgebraicGeometry.FormalScheme.surjective_formalSp_adic`: basic-open preimage formula, continuity, spectrality, functoriality, trivial-retraction compatibility, and surjectivity in the adic case.
- `PaperLib.AlgebraicGeometry.FormalScheme.padicInt_fg_maximalIdeal`, `PaperLib.AlgebraicGeometry.FormalScheme.suppFun_padicIntGenericPoint_ne_closedPoint`, `PaperLib.AlgebraicGeometry.FormalScheme.formalSp_padicIntGenericPoint_eq_closedPoint`, `PaperLib.AlgebraicGeometry.FormalScheme.formalSp_padicIntGenericPoint_asIdeal_eq_maximalIdeal`: `ℤ_[p]` witnesses separating generic `Spec` support from special-fiber `Spf` specialization.

**Sources**: [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley lectures on p-adic geometry*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


### Formal Spectrum Carrier Decompositions, Adic Nakayama Lifting, and Torsion Cosupport

`PaperLib.AlgebraicGeometry.FormalScheme.SpfAdicNakayamaInterop.SpfCarrierProductAdicNakayamaBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FormalScheme/SpfAdicNakayamaInterop/SpfCarrierProductAdicNakayamaBridge.lean) · 56 public theorems · 4 definitions · 1,400 lines

Bridges `TauCeti.AlgebraicGeometry.FormalScheme.Spf.Carrier` with finite-product adic ring identities, topological Nakayama finiteness (`PaperLib.RingTheory.AdicCompletion.Module`), and complete local/semilocal Artinian torsion cosupport (`PaperLib.RingTheory.MatlisDuality.{LatticeDuality,TorsionCompletion}`, `PaperLib.RingTheory.AdicCompletion.Semilocal`).

**Main definitions**

- `AlgebraicGeometry.SpfAdicNakayamaInterop.specQuotientHomeomorphOfIsAdic`: canonical homeomorphism `Spec (A ⧸ I) ≃ₜ Spec (A ⧸ J)` between quotient spectra for ideals of definition.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.spfCarrierPiCoproductHomeomorph` and `AlgebraicGeometry.SpfAdicNakayamaInterop.spfCarrierProdSumHomeomorph`: finite-product and binary formal-spectrum coproduct homeomorphisms.

**Main results**

- `AlgebraicGeometry.SpfAdicNakayamaInterop.spfCarrier_pi_coproductHomeomorph`, `spfComap_basicOpen_preimage_simp`, and `spfHomeomorphSpecQuotient_radical_inv`: finite-product coproduct decomposition, basic-open pullback, and radical invariance on `Spf.carrier`.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.completedModule_fg_of_specialFiber_fg` and `adicRing_module_fg_iff_specialFiber_fg`: special-fiber and thickening topological Nakayama lifting on adic completions, adic rings, and finite products.
- `AlgebraicGeometry.SpfAdicNakayamaInterop.torsionZeroLocus_spfClosedSubset`: closed support of Artinian `I`-torsion modules in `Spf.carrier` over complete Noetherian local and semilocal rings, plus concrete non-vacuity witnesses on `Fin 2 → ℤ_[2]` and `PowerSeries ℚ`.
- All results are proved under standard Lean axioms.

**Sources**: [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Infinitesimal Thickenings, Colimit Presentations, and Completed Tensor Products

`PaperLib.AlgebraicGeometry.FormalScheme.Thickening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FormalScheme/Thickening.lean) · 59 public theorems · 26 definitions · 1,267 lines

Colimit presentations of formal spectra `Spf A` from their adic towers of ordinary affine scheme thickenings `Spec (A ⧸ I ^ (n + 1))`, the colimit bridge from scheme-theoretic formal completions `V(J ^ (n + 1)) ⊆ Spec R` along finitely generated ideals `J` to `Spf R̂`, and the universal lift and projection calculus of completed tensor products `Spf (B ⊗̂_A C)`, proved unconditionally under standard Lean axioms:

1. **Adic thickening towers and colimit presentation of `Spf A` in `LocallyRingedSpace`** (`PaperLib.FormalScheme.Spf`): diagram `thickeningLRSFunctor I : ℕ ⥤ LocallyRingedSpace`, natural isomorphism `thickeningLRSFunctorIso` with `(AdicThickeningSystem.spf I).toFunctor ⋙ Scheme.forgetToLocallyRingedSpace`, canonical cocone `thickeningCocone`, joint epimorphicity `hom_ext_of_fromSpecQuotient`, universal descent `thickeningDesc`, colimit witness `isColimitThickeningCocone`, colimit isomorphism `thickeningColimitIso`, contravariant naturality, and `p`-adic separation witnesses.
2. **Formal completion bridge to `Spf R̂`** (`PaperLib.AlgebraicGeometry.AdicThickeningSystem`, `PaperLib.AlgebraicGeometry.AdicRing`, `PaperLib.AlgebraicGeometry.Scheme.formalCompletion`): functorial system maps `toFunctorMap` and `toFunctorMapIso`, ringed-space realization `AdicRing.toLocallyRingedSpace`, and the colimit cocone `spfCompletionCocone`, `isColimitSpfCompletionCocone`, and `spfCompletionColimitIso` exhibiting `Spf R̂` as the colimit in `LocallyRingedSpace` of `(Spec R).formalCompletion V(J)`.
3. **Completed tensor product projections and affine formal pullbacks** (`PaperLib.FormalScheme.Spf`, `PaperLib.FormalScheme`): projection morphisms `completedTensorFst` and `completedTensorSnd`, base commutation `completedTensorFst_comp_map`, universal continuous ring homomorphism `completedTensorLiftRingHom`, formal-spectrum lifts `completedTensorLift` and `completedTensorLiftOfHom`, uniqueness `eq_completedTensorLiftOfHom` and `existsUnique_completedTensor` for arbitrary `LocallyRingedSpace` morphisms out of `Spf D`, and the categorical pullback square `isPullback_completedTensor_affineFormalScheme` in `AffineFormalScheme`.

**Main definitions**

- `PaperLib.FormalScheme.Spf.thickeningLRSFunctor`, `PaperLib.FormalScheme.Spf.thickeningLRSFunctorIso`, `PaperLib.FormalScheme.Spf.thickeningCocone`, `PaperLib.FormalScheme.Spf.thickeningDesc`, `PaperLib.FormalScheme.Spf.isColimitThickeningCocone`, `PaperLib.FormalScheme.Spf.thickeningColimitIso`: inductive thickening diagram, canonical cocone, and colimit presentation of `Spf A`.
- `PaperLib.AlgebraicGeometry.AdicThickeningSystem.toFunctorMap`, `PaperLib.AlgebraicGeometry.AdicThickeningSystem.toFunctorMapIso`, `PaperLib.AlgebraicGeometry.AdicRing.toLocallyRingedSpace`, `PaperLib.AlgebraicGeometry.AdicRing.fromSpecQuotientPow`, `PaperLib.AlgebraicGeometry.AdicRing.thickeningCocone`, `PaperLib.AlgebraicGeometry.AdicRing.isColimitThickeningCocone`, `PaperLib.AlgebraicGeometry.AdicRing.thickeningColimitIso`: functorial thickening-system bridge and ringed-space colimit for bundled `AdicRing`s.
- `PaperLib.AlgebraicGeometry.Scheme.formalCompletion.spfCompletionDiagramIso`, `PaperLib.AlgebraicGeometry.Scheme.formalCompletion.spfCompletionCocone`, `PaperLib.AlgebraicGeometry.Scheme.formalCompletion.isColimitSpfCompletionCocone`, `PaperLib.AlgebraicGeometry.Scheme.formalCompletion.spfCompletionColimitIso`: colimit bridge from `(Spec R).formalCompletion V(J)` to `Spf (AdicCompletion J R)`.
- `PaperLib.FormalScheme.Spf.completedTensorFst`, `PaperLib.FormalScheme.Spf.completedTensorSnd`, `PaperLib.FormalScheme.Spf.completedTensorLiftRingHom`, `PaperLib.FormalScheme.Spf.completedTensorLift`, `PaperLib.FormalScheme.Spf.completedTensorLiftOfHom`: completed tensor product projections and universal lifts for formal spectra.

**Main results**

- `PaperLib.FormalScheme.Spf.hom_ext_of_fromSpecQuotient`, `PaperLib.FormalScheme.Spf.hom_eq_iff_forall_fromSpecQuotient_comp_eq`, `PaperLib.FormalScheme.Spf.fromSpecQuotient_thickeningDesc`, `PaperLib.FormalScheme.Spf.fromSpecQuotient_thickeningColimitIso_inv`, `PaperLib.FormalScheme.Spf.thickeningCocone_comp_map`: joint epimorphicity, descent laws, and contravariant naturality of the thickening cocone.
- `PaperLib.FormalScheme.Spf.instIsAdicRingPadicInt`, `PaperLib.FormalScheme.Spf.instIsIsoThickeningCoconeBotApp`, `PaperLib.FormalScheme.Spf.not_isIso_fromSpecQuotient_padicInt`: discrete and `p`-adic separation checks.
- `PaperLib.FormalScheme.Spf.completedTensorFst_comp_map`, `PaperLib.FormalScheme.Spf.continuous_completedTensorLiftRingHom`, `PaperLib.FormalScheme.Spf.completedTensorLift_fst`, `PaperLib.FormalScheme.Spf.completedTensorLift_snd`, `PaperLib.FormalScheme.Spf.eq_completedTensorLift_of_map`, `PaperLib.FormalScheme.Spf.existsUnique_completedTensor_ringHom`, `PaperLib.FormalScheme.Spf.inducedRingHom_comp_algebraMap_eq`, `PaperLib.FormalScheme.Spf.completedTensorLiftOfHom_fst`, `PaperLib.FormalScheme.Spf.completedTensorLiftOfHom_snd`, `PaperLib.FormalScheme.Spf.eq_completedTensorLiftOfHom`, `PaperLib.FormalScheme.Spf.existsUnique_completedTensor`, `PaperLib.FormalScheme.isPullback_completedTensor_affineFormalScheme`: universal property of `Spf (B ⊗̂_A C)` and pullback square in `AffineFormalScheme`.

**Sources**: [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*; [Grothendieck 1961](https://doi.org/10.1007/bf02684890), *Éléments de géométrie algébrique : III. Étude cohomologique des faisceaux cohérents, Première partie*; [Strickland 1999](https://doi.org/10.1090/conm/239/03608), *Formal schemes and formal groups*


