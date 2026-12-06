# Frobenius

Area `PaperLib.AlgebraicGeometry.Frobenius` of DeepMind's PaperLib: 5 modules, 155 public theorems, 59 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Differentials` | 17 | Relative Derivations, Infinitesimal Rigidity, and the Grothendieck–Radu–André Criterion |
| `EtaleSite` | 14 | Infinitesimal Lifting, Étale Rigidity, and Small-Site Invariance along Frobenii |
| `Kunz` | 12 | Kunz's Regularity Criterion via Flatness of Frobenius and Perfection |
| `PartialFrobeniusHasseOda/ResidueFrobeniusTwist` | 82 | Residue Embeddings, Frobenius Twists, and Mod-`p` Module Reductions |
| `Perfection` | 30 | Functoriality of Perfection, Coreflective Adjunction, and Base-Change Isomorphisms |

### Relative Derivations, Infinitesimal Rigidity, and the Grothendieck–Radu–André Criterion

`PaperLib.AlgebraicGeometry.Frobenius.Differentials` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Frobenius/Differentials.lean) · 17 public theorems · 0 definitions · 577 lines

In characteristic `p`, the Leibniz identity `D(s^p) = p s^{p-1} D(s) = 0` governs the interaction between Frobenius morphisms, perfection, Kähler differentials, and étale morphisms. Under standard Lean axioms, this module (in namespace `PaperLib.AlgebraicGeometry.Frobenius`) develops:

1. Vanishing of `R`-derivations of `𝒪_X` on `p`-th powers, `p^{n+1}`-th powers, and Frobenius pullbacks of local sections, together with triviality of `M.Derivation R` and of the sheaf of relative differentials `X.relativeDifferentials R` on any `p`-perfect scheme `X`;
2. Infinitesimal rigidity of `p`-perfect schemes: every morphism `f : T ⟶ S` out of a `p`-perfect scheme is formally unramified (and unramified when locally of finite type), in particular the perfection morphism `X.fromPerfection p hX : X^perf ⟶ X` is formally unramified and lifts across thickenings are unique;
3. The six-way étale/invertibility characterization (`List.TFAE`) of `p`-perfect schemes via `F_X`, `F_X^n`, and `X.fromPerfection p hX`;
4. The scheme-level Grothendieck–Radu–André criterion: equivalence of invertibility, étaleness, and cartesianness for `F_{X/S}` and `F_{X/S}^n`, descent of formal unramifiedness from `F_{X/S}` to `π` for any morphism locally of finite type, and the full characterization of étale morphisms among flat morphisms locally of finite presentation by formal unramifiedness or invertibility of `F_{X/S}`.

**Main results**

- `PaperLib.AlgebraicGeometry.Frobenius.d_pow_prime_eq_zero`, `PaperLib.AlgebraicGeometry.Frobenius.d_frobenius_appLE_eq_zero`, `PaperLib.AlgebraicGeometry.Frobenius.d_frobenius_appTop_eq_zero`, `PaperLib.AlgebraicGeometry.Frobenius.d_pow_prime_pow_succ_eq_zero`, `PaperLib.AlgebraicGeometry.Frobenius.d_iterateFrobenius_succ_appLE_eq_zero`, and `PaperLib.AlgebraicGeometry.Frobenius.d_iterateFrobenius_succ_appTop_eq_zero`: vanishing of sheaf derivations on `p`-th powers, Frobenius pullbacks, and `p^{n+1}`-th powers.
- `PaperLib.AlgebraicGeometry.Frobenius.subsingleton_derivation_of_isPerfect` and `PaperLib.AlgebraicGeometry.Frobenius.isZero_relativeDifferentials_of_isPerfect`: triviality of all `R`-derivations and of `Ω^1_{X/R}` on a `p`-perfect scheme `X`.
- `PaperLib.AlgebraicGeometry.Frobenius.formallyUnramified_of_isPerfect`, `PaperLib.AlgebraicGeometry.Frobenius.unramified_of_isPerfect`, `PaperLib.AlgebraicGeometry.Frobenius.formallyUnramified_fromPerfection`, and `PaperLib.AlgebraicGeometry.Frobenius.thickening_hom_ext_of_isPerfect`: formal unramifiedness, unramifiedness, and unique infinitesimal lifting along thickenings for morphisms from `p`-perfect schemes.
- `PaperLib.AlgebraicGeometry.Frobenius.isPerfect_tfae`: six-way `List.TFAE` characterizing `Scheme.IsPerfect X p` by invertibility or étaleness of `F_X`, `F_X^n` (`n ≥ 1`), and `X.fromPerfection p hX`.
- `PaperLib.AlgebraicGeometry.Frobenius.relativeFrobenius_isIso_tfae` and `PaperLib.AlgebraicGeometry.Frobenius.iterateRelativeFrobenius_isIso_tfae`: four-way `List.TFAE` characterizing invertibility and étaleness of `F_{X/S}` and `F_{X/S}^n`.
- `PaperLib.AlgebraicGeometry.Frobenius.formallyUnramified_of_formallyUnramified_relativeFrobenius`, `PaperLib.AlgebraicGeometry.Frobenius.etale_of_flat_tfae`, and `formallyUnramified_perfectClosure_and_not_formallyUnramified_relativeFrobenius`: descent of formal unramifiedness from `F_{X/S}` to a morphism `π : X ⟶ S` locally of finite type, the Grothendieck–Radu–André equivalence characterizing étaleness of flat morphisms locally of finite presentation, and explicit examples over `Spec 𝔽_p`.

**Sources**: Bhatt & Scholze 2015, *The pro-étale topology for schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*


### Infinitesimal Lifting, Étale Rigidity, and Small-Site Invariance along Frobenii

`PaperLib.AlgebraicGeometry.Frobenius.EtaleSite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Frobenius/EtaleSite.lean) · 14 public theorems · 10 definitions · 556 lines

Because universal homeomorphisms have the left lifting property with respect to étale morphisms (`TauCeti.AlgebraicGeometry.IsUniversalHomeomorphism.hasLiftingProperty_of_etale`) and étale morphisms are formally unramified and locally of finite type, every commutative square from a universal homeomorphism into an étale morphism admits a *unique* diagonal filler. Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module (in namespace `PaperLib.AlgebraicGeometry.Frobenius`) packages that unique lifting principle, establishes finite-limit preservation, cover-preservation, and continuity of small-étale base change `f.smallEtaleBaseChange : Y.Etale ⥤ X.Etale` for both the small étale and small Nisnevich Grothendieck topologies, and proves the Frobenius twist trivialization `𝟭 S.Etale ≅ (F_S^n).smallEtaleBaseChange` together with the resulting site and sheaf equivalences for `S.smallEtaleTopology` and `S.smallNisnevichTopology`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Frobenius.overPullbackHomEquiv`: hom-set bijection `(A ⟶ B) ≃ ((Over.pullback f).obj A ⟶ (Over.pullback f).obj B)` for a universal homeomorphism `f : X ⟶ Y` and an étale `Y`-scheme `B`.
- `PaperLib.AlgebraicGeometry.Frobenius.smallEtaleObjLeftIso`: canonical underlying-scheme identification `(g.smallEtaleBaseChange.obj U).left ≅ U ×_Y X`.
- `PaperLib.AlgebraicGeometry.Frobenius.smallEtaleSliceFullyFaithful`: full faithfulness of the slice functor `Over U ⥤ Over (f.smallEtaleBaseChange.obj U)` for a universal homeomorphism `f`.
- `PaperLib.AlgebraicGeometry.Frobenius.iterateRelativeFrobeniusForgetIso`, `PaperLib.AlgebraicGeometry.Frobenius.iterateRelativeFrobeniusSmallEtaleIso`, `PaperLib.AlgebraicGeometry.Frobenius.relativeFrobeniusForgetIso`, and `PaperLib.AlgebraicGeometry.Frobenius.relativeFrobeniusSmallEtaleIso`: natural isomorphisms `Scheme.Etale.forget S ≅ Scheme.Etale.forget S ⋙ Over.pullback (F_S^n)` and `𝟭 S.Etale ≅ (F_S^n).smallEtaleBaseChange` (and for `n = 1`) assembled from relative Frobenii.
- `PaperLib.AlgebraicGeometry.Frobenius.iterateFrobeniusSmallEtaleEquiv`, `PaperLib.AlgebraicGeometry.Frobenius.iterateFrobeniusSmallEtaleSheafEquiv`, and `PaperLib.AlgebraicGeometry.Frobenius.iterateFrobeniusSmallNisnevichSheafEquiv`: induced self-equivalence of `S.Etale` and sheaf-category equivalences for `S.smallEtaleTopology` and `S.smallNisnevichTopology`.

**Main results**

- `PaperLib.AlgebraicGeometry.Frobenius.existsUnique_lift_of_isUniversalHomeomorphism_of_etale`: unique diagonal filler `∃! l : Y ⟶ W, f ≫ l = σ ∧ l ≫ p = t` from a universal homeomorphism `f` to an étale morphism `p`.
- `PaperLib.AlgebraicGeometry.Frobenius.preservesFiniteLimits_smallEtaleBaseChange`, `PaperLib.AlgebraicGeometry.Frobenius.coverPreserving_smallEtaleBaseChange`, `PaperLib.AlgebraicGeometry.Frobenius.isContinuous_smallEtaleBaseChange`, `PaperLib.AlgebraicGeometry.Frobenius.coverPreserving_smallNisnevich_smallEtaleBaseChange`, and `PaperLib.AlgebraicGeometry.Frobenius.isContinuous_smallNisnevich_smallEtaleBaseChange`: finite-limit preservation, cover-preservation, and site continuity of `g.smallEtaleBaseChange` for both the small étale and small Nisnevich topologies.
- `PaperLib.AlgebraicGeometry.Frobenius.isEquivalence_iterateFrobenius_smallEtaleBaseChange` and `PaperLib.AlgebraicGeometry.Frobenius.isEquivalence_frobenius_smallEtaleBaseChange`: equivalence of small étale categories along `(F_S^n)^*` and `F_S^*`.
- `PaperLib.AlgebraicGeometry.Frobenius.isDenseSubsite_iterateFrobeniusSmallEtaleEquiv_inverse` and `isDenseSubsite_smallNisnevich_iterateFrobeniusSmallEtaleEquiv_inverse`: dense-subsite property for the quasi-inverse of `iterateFrobeniusSmallEtaleEquiv` on both sites.
- `PaperLib.AlgebraicGeometry.Frobenius.exists_nonIso_frobenius_isEquivalence_smallEtaleBaseChange`: sharpness witness on `𝔸¹_{𝔽_p} = Spec 𝔽_p[X]`, whose Frobenius is not an isomorphism yet induces an equivalence on `(Spec 𝔽_p[X]).Etale`.

**Sources**: [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Kunz's Regularity Criterion via Flatness of Frobenius and Perfection

`PaperLib.AlgebraicGeometry.Frobenius.Kunz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Frobenius/Kunz.lean) · 12 public theorems · 11 definitions · 1,120 lines

A fundamental theorem of Kunz (1969) states that a Noetherian ring `R` of prime characteristic `p` is regular if and only if its Frobenius endomorphism `F_R : R →+* R` (`a ↦ a ^ p`) is flat. The forward implication is provided by `TauCeti.IsRegularLocalRing.flat_frobenius` and `TauCeti.IsRegularRing.flat_frobenius`. Under standard Lean axioms, this module (in namespace `PaperLib.AlgebraicGeometry.Frobenius`) establishes Herzog's homological converse (1974) via Artin–Rees control on Koszul cycles and minimal free resolutions of the residue field, extends the characterization to all positive Frobenius iterates and to the canonical perfection map `R →+* ColimitPerfection R p hR`, and globalizes the five-way `List.TFAE` equivalence to locally Noetherian schemes in which `p` vanishes.

**Main results**

- `PaperLib.AlgebraicGeometry.Frobenius.smul_ker_koszulDifferential_le_range`, `PaperLib.AlgebraicGeometry.Frobenius.exists_koszul_artin_rees_shift`, and `PaperLib.AlgebraicGeometry.Frobenius.herzog_free_complex_boundary_eq_zero`: Herzog's Koszul cycle annihilation, Artin–Rees uniform lifting shift, and Nakayama vanishing of the top boundary map in a sufficiently deep exact sequence of finitely generated free modules over a Noetherian local ring.
- `PaperLib.AlgebraicGeometry.Frobenius.isRegularLocalRing_of_flat_iterateFrobenius`: Herzog–Kunz homological converse showing that if `(iterateFrobenius R p n).Flat` holds for some `1 ≤ n` on a Noetherian local ring `R` of prime characteristic `p`, then `IsRegularLocalRing R`.
- `PaperLib.AlgebraicGeometry.Frobenius.flat_frobenius_iff_flat_colimitPerfectionOf`: flatness equivalence between `frobenius R p` and `ColimitPerfection.of R p (CharP.cast_eq_zero R p)` for any commutative ring of prime characteristic `p`.
- `PaperLib.AlgebraicGeometry.Frobenius.isRegularLocalRing_kunz_tfae` and `PaperLib.AlgebraicGeometry.Frobenius.isRegularRing_kunz_tfae`: five-way `List.TFAE` Kunz regularity characterizations for Noetherian local rings and arbitrary Noetherian rings of prime characteristic `p`.
- `PaperLib.AlgebraicGeometry.Frobenius.flat_fromPerfection_iff`, `PaperLib.AlgebraicGeometry.Frobenius.flat_iterateFrobenius_iff`, `PaperLib.AlgebraicGeometry.Frobenius.flat_frobenius_iff`, and `PaperLib.AlgebraicGeometry.Frobenius.isRegular_kunz_tfae`: Zariski-local flatness characterizations and five-way `List.TFAE` scheme-theoretic Kunz regularity criterion for locally Noetherian schemes `X` in which `p` vanishes.
- `PaperLib.AlgebraicGeometry.Frobenius.exists_regular_flat_frobenius_and_not_flat_frobenius`: positive and negative non-vacuity and sharpness witnesses on `𝔸¹_{𝔽_p}` and `Spec (𝔽_p[ε] / (ε²))`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


### Residue Embeddings, Frobenius Twists, and Mod-`p` Module Reductions

`PaperLib.AlgebraicGeometry.Frobenius.PartialFrobeniusHasseOda.ResidueFrobeniusTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Frobenius/PartialFrobeniusHasseOda/ResidueFrobeniusTwist.lean) · 82 public theorems · 29 definitions · 1,108 lines

This module develops the residue embedding action and unramified decomposition of `k ⊗[ℤ] 𝓞 F`, together with the Frobenius twist functor `FrobTwistMod p k N` over a perfect field `k` of characteristic `p` and the modulo-`p` reduction functor `ModPReduction W p k red N`.

**Public declarations** (extracted from source; the module docstring lists none)

`residueFrobPerm`, `residueFrobPerm_def`, `residueFrobPerm_apply`, `residueFrobPerm_symm_apply`, `residueFrobPerm_comp`, `residueFrobPerm_symm_comp`, `tensorRingOfIntegersEvalHom`, `tensorRingOfIntegersEvalHom_def`, `tensorRingOfIntegersEvalHom_tmul`, `linearIndependent_tensorRingOfIntegersEvalHom`, `finrank_tensorRingOfIntegers`, `finite_ringHom_ringOfIntegers`, `tensorRingOfIntegersToPi`, `tensorRingOfIntegersToPi_def`, `tensorRingOfIntegersToPi_tmul`, `surjective_tensorRingOfIntegersToPi`, `tensorRingOfIntegersEquivPi`, `tensorRingOfIntegersEquivPi_def`, `tensorRingOfIntegersEquivPi_tmul`, `tensorFrobEnd`, `tensorFrobEnd_def`, `tensorFrobEnd_tmul`, `piTwistFrobEnd`, `piTwistFrobEnd_def`, `piTwistFrobEnd_apply`, `tensorRingOfIntegersEquivPi_tensorFrobEnd`, `not_dvd_differentIdeal_iff_unramified`, `not_dvd_differentIdeal_of_card_ringHom_eq_finrank`, `card_ringHom_eq_finrank_of_not_dvd_differentIdeal`, `card_ringHom_eq_finrank_iff_not_dvd_differentIdeal`, `tensorRingOfIntegersEquivPiOfUnramified`, `tensorRingOfIntegersEquivPiOfUnramified_def`, `tensorRingOfIntegersEquivPiOfUnramified_tmul`, `witness_cyclotomicFour_split_five`, `witness_cyclotomicFour_inert_three_and_ramified_two`, `FrobTwistMod`, `toMod_zero`, `toMod_add`, `toMod_neg`, `toMod_sub` …

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Oda 1969](https://doi.org/10.24033/asens.1175), *The first de Rham cohomology group and Dieudonné modules*; [Goren 2001](https://doi.org/10.1007/bf02809897), *Hasse invariants for Hilbert modular varieties*; [Lau 2007](https://doi.org/10.1007/s00222-007-0090-x), *Displays and formal p-divisible groups*; [Reduzzi & Xiao 2017](https://doi.org/10.24033/asens.2328), *Partial Hasse invariants on splitting models of Hilbert modular varieties*


### Functoriality of Perfection, Coreflective Adjunction, and Base-Change Isomorphisms

`PaperLib.AlgebraicGeometry.Frobenius.Perfection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Frobenius/Perfection.lean) · 30 public theorems · 9 definitions · 807 lines

For a prime `p`, `TauCeti.AlgebraicGeometry.Frobenius.Perfection` constructs the glued perfection `X.perfection p hX` and structure morphism `X.fromPerfection p hX : X.perfection p hX ⟶ X` for every scheme `X` in which `p` vanishes (`hX : (p : Γ(X, ⊤)) = 0`). Under standard Lean axioms, this module (in namespace `PaperLib.AlgebraicGeometry.Frobenius`) develops:

- The functorial calculus `perfectionMap` on morphisms of schemes in characteristic `p`, preservation of identities, composition, and isomorphisms, and unique characterization by intertwining `fromPerfection`.
- The coreflective adjunction between the full subcategory `PerfectOver p` of `p`-perfect schemes over `Spec 𝔽_p` and all schemes over `Spec 𝔽_p` (`perfectionAdjunction` and `instCoreflectivePerfectOver`), with counit `fromPerfection` and invertible unit, together with idempotence of perfection and nontriviality/sharpness on `Spec 𝔽_p` and `𝔸¹_{𝔽_p}`.
- Intertwining and invertibility of `n`-fold absolute Frobenii on `X.perfection p hX`, together with canonical factorization of `X.fromPerfection p hX` through `X.iterateFrobenius p hX n`.
- Base-change isomorphisms of perfection: the cartesian perfection square for étale morphisms, preservation of étale morphisms and open immersions, invertibility on perfection for morphisms invertible up to iterated Frobenius (including Frobenius twist projections and iterated relative Frobenii), and the canonical fiber-product isomorphism `(X ×_S Y)^perf ≅ X^perf ×_{S^perf} Y^perf`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Frobenius.perfectionMap`: the morphism `X.perfection p hX ⟶ Y.perfection p hY` induced by `f : X ⟶ Y`, uniquely characterized by intertwining `fromPerfection`.
- `PaperLib.AlgebraicGeometry.Frobenius.perfectionCongr`: the isomorphism `X.perfection p hX ≅ Y.perfection p hY` induced by an isomorphism `e : X ≅ Y`.
- `PaperLib.AlgebraicGeometry.Frobenius.perfectionPullbackComparison` and `PaperLib.AlgebraicGeometry.Frobenius.perfectionPullbackIso`: the canonical comparison morphism and isomorphism `(X ×_S Y)^perf ≅ X^perf ×_{S^perf} Y^perf`.
- `PaperLib.AlgebraicGeometry.Frobenius.isPerfectOverProp` and `PaperLib.AlgebraicGeometry.Frobenius.PerfectOver`: the object property and full subcategory of `p`-perfect schemes over `Spec 𝔽_p`.
- `PaperLib.AlgebraicGeometry.Frobenius.perfectionOverEndofunctor` and `PaperLib.AlgebraicGeometry.Frobenius.perfectionFunctor`: the perfection endofunctor on `Over (Spec 𝔽_p)` and functor `Over (Spec 𝔽_p) ⥤ PerfectOver p`.
- `PaperLib.AlgebraicGeometry.Frobenius.perfectionAdjunction`: the coreflective adjunction `(isPerfectOverProp p).ι ⊣ perfectionFunctor p`.

**Main results**

- `PaperLib.AlgebraicGeometry.Frobenius.isIso_iterateFrobenius_of_isPerfect` and `PaperLib.AlgebraicGeometry.Frobenius.isIso_perfection_iterateFrobenius`: every iterate `F_X^n` on a `p`-perfect scheme (and in particular on `X.perfection p hX`) is an isomorphism.
- `PaperLib.AlgebraicGeometry.Frobenius.perfectionMap_fromPerfection`, `PaperLib.AlgebraicGeometry.Frobenius.perfectionMap_eq_iff`, `PaperLib.AlgebraicGeometry.Frobenius.perfectionMap_id`, `PaperLib.AlgebraicGeometry.Frobenius.perfectionMap_comp`, `PaperLib.AlgebraicGeometry.Frobenius.isIso_perfectionMap`, `PaperLib.AlgebraicGeometry.Frobenius.inv_perfectionMap`: functorial calculus of `perfectionMap`.
- `PaperLib.AlgebraicGeometry.Frobenius.iterateFrobenius_perfectionMap`, `PaperLib.AlgebraicGeometry.Frobenius.frobenius_perfectionMap`, `inv_perfection_iterateFrobenius_fromPerfection_iterateFrobenius`, `PaperLib.AlgebraicGeometry.Frobenius.fromPerfection_perfectionMap_eq`, `PaperLib.AlgebraicGeometry.Frobenius.isIso_fromPerfection_perfectionMap`: absorption and invertibility of iterated Frobenius on perfection, and idempotence of perfection.
- `PaperLib.AlgebraicGeometry.Frobenius.isPullback_perfectionMap_of_etale`, `PaperLib.AlgebraicGeometry.Frobenius.etale_perfectionMap`, `PaperLib.AlgebraicGeometry.Frobenius.isOpenImmersion_perfectionMap`: cartesian perfection square for étale morphisms and preservation of étale morphisms and open immersions.
- `PaperLib.AlgebraicGeometry.Frobenius.isIso_perfectionMap_of_comp_eq_iterateFrobenius`, `PaperLib.AlgebraicGeometry.Frobenius.isIso_perfectionMap_iterateFrobeniusTwist_fst`, `PaperLib.AlgebraicGeometry.Frobenius.isIso_perfectionMap_iterateRelativeFrobenius`, `PaperLib.AlgebraicGeometry.Frobenius.isIso_perfectionMap_frobeniusTwist_fst`, `PaperLib.AlgebraicGeometry.Frobenius.isIso_perfectionMap_relativeFrobenius`: invertibility on perfection for morphisms invertible up to Frobenius, twist projections, and relative Frobenii.
- `PaperLib.AlgebraicGeometry.Frobenius.perfectionPullbackComparison_fst`, `PaperLib.AlgebraicGeometry.Frobenius.perfectionPullbackComparison_snd`, `PaperLib.AlgebraicGeometry.Frobenius.perfectionPullbackComparison_eq_iff`, `PaperLib.AlgebraicGeometry.Frobenius.isIso_perfectionPullbackComparison`: projections, uniqueness, and invertibility showing perfection commutes with fiber products.
- `PaperLib.AlgebraicGeometry.Frobenius.natCast_over_spec_zmod_eq_zero`, `PaperLib.AlgebraicGeometry.Frobenius.isIso_perfectionAdjunction_unit_app`, `PaperLib.AlgebraicGeometry.Frobenius.instCoreflectivePerfectOver`, `PaperLib.AlgebraicGeometry.Frobenius.exists_isPerfectOverProp_and_not_isPerfectOverProp`: vanishing of `p` over `Spec 𝔽_p`, coreflectivity of `PerfectOver p`, and non-vacuity/sharpness witnesses over `Spec 𝔽_p`.

**Sources**: Bhatt & Scholze 2015, *The pro-étale topology for schemes*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


