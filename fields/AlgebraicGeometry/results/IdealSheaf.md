# Ideal Sheaf

Area `PaperLib.AlgebraicGeometry.IdealSheaf` of DeepMind's PaperLib: 5 modules, 276 public theorems, 35 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Colon` | 72 | Colon Ideal Sheaves, Saturation, Schematic Closure, and Effective Cartier Residuals |
| `FiniteType` | 25 | Finite-Type Ideal Sheaves, Finitely Presented Closed Immersions, and Clopen Idempotents |
| `IrreducibleComponent` | 54 | Subscheme Structures on Irreducible Components and Embedded-Prime Obstructions |
| `SubschemeLattice` | 59 | Scheme-Theoretic Intersections, Disjoint Coproducts, and Reduced Thickenings |
| `TransverseSubscheme` | 66 | Zero-Dimensional Reduced Subschemes and Zariski Tangent Transversality |

### Colon Ideal Sheaves, Saturation, Schematic Closure, and Effective Cartier Residuals

`PaperLib.AlgebraicGeometry.IdealSheaf.Colon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/IdealSheaf/Colon.lean) · 72 public theorems · 3 definitions · 890 lines

For a scheme $X$ and quasi-coherent ideal sheaves $\mathcal{I}, \mathcal{J} \in \mathrm{Idl}(X)$, naive sectionwise colon formation $U \mapsto (\mathcal{I}(U) : \mathcal{J}(U))$ need not commute with basic-open localization when $\mathcal{J}$ is not of finite type. Applying the coreflector `ofIdeals` constructs the canonical quasi-coherent colon ideal sheaf `I.colon J`, annihilator ideal sheaf `I.annihilator`, and saturation ideal sheaf `I.saturation J`.

**Main declarations**

- `Ideal.map_colon_of_fg`: localization commutes with colon ideals for finitely generated divisors.
- `AlgebraicGeometry.Scheme.IdealSheafData.colon`, `AlgebraicGeometry.Scheme.IdealSheafData.annihilator`, `AlgebraicGeometry.Scheme.IdealSheafData.saturation`: colon, annihilator, and saturation ideal sheaves on a scheme.
- `AlgebraicGeometry.Scheme.IdealSheafData.le_colon_iff`, `AlgebraicGeometry.Scheme.IdealSheafData.le_annihilator_iff`, `AlgebraicGeometry.Scheme.IdealSheafData.iInf_colon`, `AlgebraicGeometry.Scheme.IdealSheafData.colon_iSup`, `AlgebraicGeometry.Scheme.IdealSheafData.colon_mul`: residuated quantale universal property and lattice/multiplicative laws.
- `AlgebraicGeometry.Scheme.IdealSheafData.ideal_colon_of_isFiniteType_sheaf`, `AlgebraicGeometry.Scheme.IdealSheafData.ideal_annihilator_of_isFiniteType_sheaf`, `AlgebraicGeometry.Scheme.IdealSheafData.ofIdealTop_colon_of_isAffine`, `AlgebraicGeometry.Scheme.IdealSheafData.ofIdealTop_colon_map_ΓSpecIso_inv`, `AlgebraicGeometry.Scheme.IdealSheafData.comap_colon_of_isOpenImmersion`: affine evaluation and open-immersion pullback compatibility.
- `AlgebraicGeometry.Scheme.IdealSheafData.IsEffectiveCartier.inf_eq_mul_colon`, `AlgebraicGeometry.Scheme.IdealSheafData.IsEffectiveCartier.le_iff_eq_mul_colon`, `AlgebraicGeometry.Scheme.IdealSheafData.IsEffectiveCartier.colon_mul_self_left`, `AlgebraicGeometry.Scheme.IdealSheafData.IsEffectiveCartier.mul_le_mul_iff_right`: residual intersection factorization and order reflection for effective Cartier divisors.
- `AlgebraicGeometry.Scheme.IdealSheafData.ideal_saturation_of_isFiniteType_sheaf`, `AlgebraicGeometry.Scheme.IdealSheafData.coe_ideal_saturation_of_isFiniteType_sheaf`, `AlgebraicGeometry.Scheme.IdealSheafData.ofIdealTop_saturation_of_isAffine`, `AlgebraicGeometry.Scheme.IdealSheafData.ofIdealTop_saturation_map_ΓSpecIso_inv`, `AlgebraicGeometry.Scheme.IdealSheafData.bot_saturation_ofIdealTop_map_ΓSpecIso_inv`, `AlgebraicGeometry.Scheme.IdealSheafData.saturation_colon_self_of_isFiniteType_sheaf`, `AlgebraicGeometry.Scheme.IdealSheafData.saturation_idem_of_isFiniteType_sheaf`, `AlgebraicGeometry.Scheme.IdealSheafData.map_comap_compl_ι_eq_saturation`, `AlgebraicGeometry.Scheme.IdealSheafData.ker_compl_ι_eq_bot_saturation`, `AlgebraicGeometry.Scheme.IdealSheafData.ker_compl_ι_eq_iSup_annihilator_pow`, `AlgebraicGeometry.Scheme.IdealSheafData.ker_opens_ι_eq_bot_saturation_of_eq_compl`: saturation evaluation, idempotence, and schematic-closure / complement-kernel formulas.
- `AlgebraicGeometry.Scheme.IdealSheafData.instNontrivialIdealSheafDataSpecInt`, `AlgebraicGeometry.Scheme.IdealSheafData.colon_ofIdealTop_span_twelve_span_two_int`, `AlgebraicGeometry.Scheme.IdealSheafData.saturation_ofIdealTop_span_twelve_span_two_int`, `AlgebraicGeometry.Scheme.IdealSheafData.strict_chain_colon_saturation_span_twelve_span_two_int`: explicit nontrivial arithmetic witnesses on `Spec (.of ℤ)`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.IdealSheaf.Colon` covering quasi-coherent colon ideal sheaves, ideal saturation, schematic closures, and effective Cartier divisor residuals on schemes. (73 declarations; Grothendieck & Dieudonné 1971; Görtz & Wedhorn 2020; Eisenbud 1995)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Finite-Type Ideal Sheaves, Finitely Presented Closed Immersions, and Clopen Idempotents

`PaperLib.AlgebraicGeometry.IdealSheaf.FiniteType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/IdealSheaf/FiniteType.lean) · 25 public theorems · 1 definitions · 644 lines

For a quasi-coherent ideal sheaf `I : X.IdealSheafData` on an arbitrary scheme `X`, this module establishes the equivalence between finite-type generation of the `𝒪_X`-module `I.sheaf`, local finite presentation of the closed immersion `I.subschemeι : V(I) ⟶ X`, and finite generation of the component ideals `I.ideal U` on all (or on a covering family of) affine open subschemes `U ⊆ X`.

**Main declarations**

- `isFiniteType_sheaf_iff_forall_fg`, `isFiniteType_sheaf_iff_locallyOfFinitePresentation`, `isFiniteType_sheaf_iff_forall_exists_fg`, `isFiniteType_sheaf_tfae`: four-way equivalence for `I.sheaf.IsFiniteType`.
- `fg_ideal_of_isFiniteType_sheaf`, `locallyOfFinitePresentation_subschemeι_of_isFiniteType_sheaf`: projections from `I.sheaf.IsFiniteType` to affine finite generation and local finite presentation.
- `isFiniteType_sheaf_bot`, `isFiniteType_sheaf_top`, `isFiniteType_sheaf_sup`, `isFiniteType_sheaf_mul`, `isFiniteType_sheaf_pow`, `isFiniteType_sheaf_finset_prod`, `isFiniteType_sheaf_comap`, `isFiniteType_sheaf_ofIdealTop_of_fg`, `isFiniteType_sheaf_ofIdealTop_iff`, `IsEffectiveCartier.isFiniteType_sheaf`, `isFiniteType_sheaf_of_isLocallyNoetherian`: algebraic, pullback, global-section, effective Cartier, and locally Noetherian closure properties.
- `isOpenImmersion_subschemeι_iff`, `isOpenImmersion_subschemeι_iff_locallyOfFinitePresentation`: Nakayama idempotent characterization of clopen subscheme immersions.
- `quasiCompact_compl_ι_of_isFiniteType_sheaf`: quasi-compactness of `Scheme.Opens.ι I.support.compl` for finite-type `I`.
- `not_isFiniteType_sheaf_mvPolynomial_span_range_X`, `not_quasiCompact_compl_ι_mvPolynomial_span_range_X`, `support_compl_eq_bot_mvPolynomial_quotient_sq`, `quasiCompact_compl_ι_mvPolynomial_quotient_sq`, `not_isFiniteType_sheaf_mvPolynomial_quotient_sq`, `pow_two_eq_self_pi_zmod_two_iSup_single`, `not_isFiniteType_sheaf_pi_zmod_two_iSup_single`, `not_isOpenImmersion_subschemeι_pi_zmod_two_iSup_single`, `isOpenImmersion_subschemeι_pi_zmod_two_span_single`: sharp non-Noetherian counterexamples and nontrivial clopen witness.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.IdealSheaf.FiniteType` covering finite-type quasi-coherent ideal sheaves, locally finitely presented closed immersions, and clopen idempotent subschemes. (29 declarations; Grothendieck & Dieudonné 1971; Grothendieck & Dieudonné 1964; Görtz & Wedhorn 2020)

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Grothendieck & Dieudonné 1964](http://www.numdam.org/item/PMIHES_1964__20__5_0/), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas. (Première partie)*


### Subscheme Structures on Irreducible Components and Embedded-Prime Obstructions

`PaperLib.AlgebraicGeometry.IdealSheaf.IrreducibleComponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/IdealSheaf/IrreducibleComponent.lean) · 54 public theorems · 18 definitions · 944 lines

For a Noetherian scheme `X` and `Z ∈ irreducibleComponents X`, Mathlib defines `X.irreducibleComponentOpen Z` and `X.irreducibleComponentIdeal Z hZ = (X.irreducibleComponentOpen Z).ι.ker`. This module establishes:

1. **Complementary-components ideal sheaf & disjoint-component locus**: `X.otherComponentsClosed Z`, `X.otherComponentsIdeal Z`, and `X.disjointComponentsOpen`.
2. **Global saturation, radical & reduced/non-reduced infima**: `X.irreducibleComponentIdeal Z hZ` equals `(⊥ : X.IdealSheafData).saturation (X.otherComponentsIdeal Z)` with support `Z` and radical `IdealSheafData.vanishingIdeal ⟨Z, _⟩`, coincides with the reduced vanishing ideal sheaf (giving integral components and `⨅ Z, _ = ⊥`) when `X` is reduced, and satisfies `⨅ Z, _ = X.disjointComponentsOpen.ι.ker` (`= ⊥` when components are pairwise disjoint).
3. **Affine minimal-prime saturation & generic-stalk filtration**: for `p ∈ minimalPrimes R` in a Noetherian ring `R`, `otherComponentsIdeal` and `irreducibleComponentIdeal` on `Spec (.of R)` correspond to `Ideal.otherMinimalPrimesIdeal R p` and `Ideal.minimalPrimeComponentIdeal R p`, and `Ideal.minimalPrimeComponentIdeal R p ≤ RingHom.ker (algebraMap R Rp) ≤ p` all have radical `p` (and coincide when `R` is reduced).
4. **Embedded-prime obstructions over `ℚ`**: on `CrossRing = ℚ[X, Y] / (X²Y, XY²)`, `(x) ⊓ (y) = (xy) ≠ ⊥` gives `⨅ Z, _ ≠ ⊥`; on irreducible `IrredEmbeddedRing = ℚ[X, Y] / (X³, X²Y)` with minimal prime `p = (u)`, `⊥ < (u²) < (u)`.

**Main declarations**

- `AlgebraicGeometry.Scheme.otherComponentsClosed`, `AlgebraicGeometry.Scheme.otherComponentsIdeal`, `AlgebraicGeometry.Scheme.disjointComponentsOpen`, `AlgebraicGeometry.Scheme.irreducibleComponentIdeal_eq_bot_saturation`, `AlgebraicGeometry.Scheme.iInf_irreducibleComponentIdeal_eq_ker_disjointComponentsOpen`.
- `Ideal.otherMinimalPrimesIdeal`, `Ideal.minimalPrimeComponentIdeal`, `AlgebraicGeometry.Scheme.otherComponentsIdeal_Spec_eq_ofIdealTop`, `AlgebraicGeometry.Scheme.irreducibleComponentIdeal_Spec_eq_ofIdealTop`, `Ideal.minimalPrimeComponentIdeal_le_ker_localization`, `Ideal.ker_localization_le_self`, `Ideal.radical_minimalPrimeComponentIdeal`, `Ideal.radical_ker_localization`.
- `AlgebraicGeometry.Scheme.EmbeddedObstructions.CrossRing`, `AlgebraicGeometry.Scheme.EmbeddedObstructions.IrredEmbeddedRing`, `AlgebraicGeometry.Scheme.EmbeddedObstructions.iInf_irreducibleComponentIdeal_cross_ne_bot`, `AlgebraicGeometry.Scheme.EmbeddedObstructions.minimalPrimeComponentIdeal_lt_ker_localization`, `AlgebraicGeometry.Scheme.EmbeddedObstructions.ker_localization_lt_irredEmbeddedPrime`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.IdealSheaf.IrreducibleComponent` covering canonical subscheme structures on irreducible components of Noetherian schemes, complementary-component saturation, and embedded-prime obstructions. (61 declarations; Grothendieck & Dieudonné 1964; Eisenbud 1995; Görtz & Wedhorn 2020)

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Grothendieck & Dieudonné 1964](http://www.numdam.org/item/PMIHES_1964__20__5_0/), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas. (Première partie)*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Scheme-Theoretic Intersections, Disjoint Coproducts, and Reduced Thickenings

`PaperLib.AlgebraicGeometry.IdealSheaf.SubschemeLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/IdealSheaf/SubschemeLattice.lean) · 59 public theorems · 5 definitions · 827 lines

This module develops the subscheme-lattice dictionary for quasi-coherent ideal sheaves on an arbitrary scheme $X$:

1. **Supports, emptiness, and coprime products**: binary and finite infima of ideal sheaves carry support equal to the union of supports (`support_inf`, `support_finset_inf`, `support_iInf`), $V(\mathcal{I})$ is empty if and only if $\mathcal{I} = \top$ (`isEmpty_subscheme_iff`, `nonempty_subscheme_iff`), and disjointness of supports is equivalent to $\mathcal{I} \sqcup \mathcal{J} = \top$ (`disjoint_support_iff_sup_eq_top`), forcing $\mathcal{I} \cdot \mathcal{J} = \mathcal{I} \sqcap \mathcal{J}$ (`mul_eq_inf_of_sup_eq_top`, `mul_eq_inf_of_disjoint_support`).
2. **Scheme-theoretic intersections as fiber products**: the closed immersions from $V(\mathcal{I} \sqcup \mathcal{J})$ into $V(\mathcal{I})$ and $V(\mathcal{J})$ form a cartesian square over $X$ (`isPullback_inclusion_sup`), inducing a canonical isomorphism $V(\mathcal{I} \sqcup \mathcal{J}) \cong V(\mathcal{I}) \times_X V(\mathcal{J})$ (`subschemeSupIsoPullback`) and characterizing emptiness of the fiber product by support disjointness (`isEmpty_pullback_subschemeι_iff`, `isEmpty_pullback_subschemeι_iff_sup_eq_top`).
3. **Clopen decompositions and disjoint unions as coproducts**: lattice-complementary ideal sheaves cut out complementary open immersions whose coproduct maps isomorphically onto $X$ (`isOpenImmersion_subschemeι_of_isCompl_left`, `isCompl_opensRange_subschemeι_of_isCompl`, `coprodSubschemeIsoOfIsCompl`); more generally, any two ideal sheaves with disjoint supports cut out clopen components of $V(\mathcal{I} \sqcap \mathcal{J})$ with canonical isomorphism $V(\mathcal{I}) \amalg V(\mathcal{J}) \cong V(\mathcal{I} \sqcap \mathcal{J})$ (`isCompl_comap_subschemeι_inf`, `subschemeInfIsoCoprod`).
4. **Universal property of the canonical reduction thickening**: for every ideal sheaf $\mathcal{I}$, $V(\sqrt{\mathcal{I}})$ is reduced (`isReduced_subscheme_radical`), the inclusion $V(\sqrt{\mathcal{I}}) \hookrightarrow V(\mathcal{I})$ is a thickening with kernel equal to the nilradical of $V(\mathcal{I})$ (`isThickening_inclusion_le_radical`, `ker_inclusion_le_radical`), and composition with this inclusion bijects morphisms from any reduced scheme $T$ into $V(\sqrt{\mathcal{I}})$ with morphisms into $V(\mathcal{I})$ (`liftToRadicalSubschemeEquiv`).
5. **Explicit witnesses on $\mathbb{A}^1_{\mathbb{Q}}$**: ideal sheaves on $\mathrm{Spec}(\mathbb{Q}[X])$ generated by $(X)$, $(X - 1)$, and $(X^2)$ witness nonempty disjoint closed subschemes with coproduct union and a strict first-order reduction thickening that is not an isomorphism.

**Main declarations**

- `AlgebraicGeometry.Scheme.IdealSheafData.support_inf`, `AlgebraicGeometry.Scheme.IdealSheafData.support_finset_inf`, `AlgebraicGeometry.Scheme.IdealSheafData.support_iInf`, `AlgebraicGeometry.Scheme.IdealSheafData.isEmpty_subscheme_iff`, `AlgebraicGeometry.Scheme.IdealSheafData.nonempty_subscheme_iff`, `AlgebraicGeometry.Scheme.IdealSheafData.disjoint_support_iff_sup_eq_top`, `AlgebraicGeometry.Scheme.IdealSheafData.mul_eq_inf_of_sup_eq_top`, `AlgebraicGeometry.Scheme.IdealSheafData.mul_eq_inf_of_disjoint_support`.
- `AlgebraicGeometry.Scheme.IdealSheafData.isPullback_inclusion_sup`, `AlgebraicGeometry.Scheme.IdealSheafData.subschemeSupIsoPullback`, `AlgebraicGeometry.Scheme.IdealSheafData.isEmpty_pullback_subschemeι_iff`, `AlgebraicGeometry.Scheme.IdealSheafData.isEmpty_pullback_subschemeι_iff_sup_eq_top`.
- `AlgebraicGeometry.Scheme.IdealSheafData.isOpenImmersion_subschemeι_of_isCompl_left`, `AlgebraicGeometry.Scheme.IdealSheafData.isOpenImmersion_subschemeι_of_isCompl_right`, `AlgebraicGeometry.Scheme.IdealSheafData.isCompl_opensRange_subschemeι_of_isCompl`, `AlgebraicGeometry.Scheme.IdealSheafData.nonempty_isColimit_binaryCofan_of_isCompl`, `AlgebraicGeometry.Scheme.IdealSheafData.isIso_coprodDesc_of_isCompl`, `AlgebraicGeometry.Scheme.IdealSheafData.coprodSubschemeIsoOfIsCompl`, `AlgebraicGeometry.Scheme.IdealSheafData.isCompl_comap_subschemeι_inf`, `AlgebraicGeometry.Scheme.IdealSheafData.isOpenImmersion_inclusion_inf_left_of_disjoint`, `AlgebraicGeometry.Scheme.IdealSheafData.isOpenImmersion_inclusion_inf_right_of_disjoint`, `Scheme.IdealSheafData.nonempty_isColimit_binaryCofan_inclusion_inf_of_disjoint`, `AlgebraicGeometry.Scheme.IdealSheafData.isIso_coprodDesc_inclusion_inf_of_disjoint`, `AlgebraicGeometry.Scheme.IdealSheafData.subschemeInfIsoCoprod`.
- `AlgebraicGeometry.Scheme.IdealSheafData.isReduced_subscheme_radical`, `AlgebraicGeometry.Scheme.IdealSheafData.isThickening_inclusion_le_radical`, `AlgebraicGeometry.Scheme.IdealSheafData.ker_inclusion_le_radical`, `AlgebraicGeometry.Scheme.IdealSheafData.comap_radical_subschemeι`, `AlgebraicGeometry.Scheme.IdealSheafData.liftToRadicalSubschemeEquiv`.
- `AlgebraicGeometry.Scheme.IdealSheafData.nontrivial_Spec_polynomial_rat`, `AlgebraicGeometry.Scheme.IdealSheafData.nonempty_subscheme_span_X_rat`, `AlgebraicGeometry.Scheme.IdealSheafData.nonempty_subscheme_span_X_sub_one_rat`, `AlgebraicGeometry.Scheme.IdealSheafData.sup_ofIdealTop_span_X_span_X_sub_one_rat`, `AlgebraicGeometry.Scheme.IdealSheafData.disjoint_support_ofIdealTop_span_X_span_X_sub_one_rat`, `AlgebraicGeometry.Scheme.IdealSheafData.nonempty_iso_coprod_subscheme_span_X_span_X_sub_one_rat`, `AlgebraicGeometry.Scheme.IdealSheafData.radical_ofIdealTop_span_X_sq_rat`, `AlgebraicGeometry.Scheme.IdealSheafData.ofIdealTop_span_X_sq_lt_span_X_rat`, `AlgebraicGeometry.Scheme.IdealSheafData.isFirstOrderThickening_inclusion_span_X_sq_rat`, `AlgebraicGeometry.Scheme.IdealSheafData.isFirstOrderThickening_inclusion_radical_span_X_sq_rat`, `AlgebraicGeometry.Scheme.IdealSheafData.not_isIso_inclusion_span_X_sq_rat`, `AlgebraicGeometry.Scheme.IdealSheafData.not_isIso_inclusion_radical_span_X_sq_rat`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.IdealSheaf.SubschemeLattice` covering the lattice of quasi-coherent ideal sheaves on a scheme, scheme-theoretic intersections and unions, disjoint coproducts, and reduced induced subschemes. (60 declarations; Grothendieck & Dieudonné 1971; Görtz & Wedhorn 2020; Eisenbud & Harris 2000)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*


### Zero-Dimensional Reduced Subschemes and Zariski Tangent Transversality

`PaperLib.AlgebraicGeometry.IdealSheaf.TransverseSubscheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/IdealSheaf/TransverseSubscheme.lean) · 66 public theorems · 8 definitions · 929 lines

This module connects zero-dimensional reduced intersections of closed subschemes with Zariski cotangent generation and Zariski tangent transversality at every support point, without Noetherian, finite-index, or field-base hypotheses:

1. **Zero-dimensional reduced rings**: in any reduced local commutative semiring `(R, 𝔪)` of Krull dimension `≤ 0`, `𝔪 = ⊥` and every ideal is `⊥` or `⊤`. Localizing at maximal ideals shows that every ideal of a reduced zero-dimensional commutative semiring is radical, hence every quotient of a reduced zero-dimensional commutative ring is reduced.
2. **Closed subschemes of zero-dimensional reduced schemes**: `Scheme.IsZeroDimReduced X` holds iff `IsReduced X ∧ topologicalKrullDim X ≤ 0`, equivalently iff every affine open has reduced zero-dimensional coordinate ring. Closed immersions inherit `IsZeroDimReduced`, forcing `(I ⊔ J).subscheme`, `(⨆ r, (I_Y ⊔ I r)).subscheme`, and `(⨆ r, (I r).comap J.subschemeι)` (via `subschemeComapSubschemeιIsoSup : (I.comap J.subschemeι).subscheme ≅ (I ⊔ J).subscheme`) to be zero-dimensional and reduced whenever one factor or ambient intersection is.
3. **Zariski cotangent and tangent transversality**: `IsLocalRing.zariskiTangentSubspace I` is the annihilator in `Module.Dual κ (IsLocalRing.CotangentSpace R)` of `zariskiCotangentSubspace I`. Suprema of ideals map to infima of Zariski tangent subspaces, any `I < ⊤` with `R ⧸ I` reduced and zero-dimensional equals `𝔪`, and passing to `Scheme.stalkIdeal` yields maximal-ideal generation and tangent transversality on `X` and on `J.subscheme`.
4. **Witnesses**: `Spec (.of ℚ)`, `[Nontrivial]` `Spec (.of (ℚ × ℚ))`, transverse coordinate axes on `𝔸²_ℚ`, dual numbers `ℚ[X] ⧸ (X²)`, and `Spec (.of ℚ[X])`.

**Main declarations**

- `IsLocalRing.maximalIdeal_eq_bot_of_isReduced_of_krullDimLE_zero`, `Ideal.isRadical_of_isReduced_of_krullDimLE_zero`, `isReduced_quotient_of_krullDimLE_zero`.
- `AlgebraicGeometry.Scheme.IsZeroDimReduced`, `AlgebraicGeometry.Scheme.isZeroDimReduced_of_isClosedImmersion`, `AlgebraicGeometry.Scheme.IdealSheafData.isZeroDimReduced_subscheme_sup`, `AlgebraicGeometry.Scheme.IdealSheafData.isZeroDimReduced_subscheme_sup_iSup`, `AlgebraicGeometry.Scheme.IdealSheafData.subschemeComapSubschemeιIsoSup`, `AlgebraicGeometry.Scheme.IdealSheafData.isZeroDimReduced_subscheme_iSup_comap`.
- `IsLocalRing.zariskiTangentSubspace`, `AlgebraicGeometry.Scheme.stalkIdeal`, `IsLocalRing.iInf_zariskiTangentSubspace_eq_bot_of_iSup_eq_maximalIdeal`, `IsLocalRing.eq_maximalIdeal_of_isReduced_of_krullDimLE_zero`, `AlgebraicGeometry.Scheme.iSup_stalkIdeal_eq_maximalIdeal_of_isZeroDimReduced`, `AlgebraicGeometry.Scheme.iInf_zariskiTangentSubspace_stalkIdeal_eq_bot_of_isZeroDimReduced`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.IdealSheaf.TransverseSubscheme` covering zero-dimensional reduced closed subschemes, cotangent generation, and Zariski tangent-space transversality of scheme-theoretic intersections. (66 declarations; Grothendieck & Dieudonné 1964; Eisenbud 1995; Eisenbud & Harris 2016)

**Sources**: [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Grothendieck & Dieudonné 1964](http://www.numdam.org/item/PMIHES_1964__20__5_0/), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas. (Première partie)*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


