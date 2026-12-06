# Ring Hom

Area `PaperLib.RingTheory.RingHom` of DeepMind's PaperLib: 5 modules, 332 public theorems, 25 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Epimorphism` | 65 | Epimorphisms of Commutative Rings and the Ferrand–Lazard Counterexample |
| `Radicial` | 70 | Radicial Ring Homomorphisms and Spectral Homeomorphisms |
| `Syntomic` | 47 | Ring-Homomorphism API and Sharpness Witnesses for Syntomic Morphisms |
| `UniversallyInjective` | 76 | Universally Injective Ring Homomorphisms, Cyclic Purity, and Pure Descent |
| `WeaklyEtale` | 74 | Unramified and Weakly Étale Ring Homomorphisms |

### Epimorphisms of Commutative Rings and the Ferrand–Lazard Counterexample

`PaperLib.RingTheory.RingHom.Epimorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RingHom/Epimorphism.lean) · 65 public theorems · 15 definitions · 982 lines

This module develops epimorphisms of commutative semirings and commutative rings on top of Mathlib's `Algebra.IsEpi` and `CommRingCat.epi_iff_epi`, together with Lazard's ternary zigzag construction of a non-surjective integral epimorphism and concrete flat/non-flat witnesses.

**Main declarations**

- `Algebra.IsEpi`: `of_isLocalization`, `ext`, `trans`, `of_tower_top`, `baseChange`.
- `RingHom`: `IsEpimorphism`, `isEpimorphism_def`, `isEpimorphism_algebraMap`, `isEpimorphism_iff_forall_one_tmul_eq`, `isEpimorphism_tfae`, `faithfullyFlat_and_isEpimorphism_iff_bijective`, `FaithfullyFlat.isEpimorphism_iff_bijective`, `not_isEpimorphism_rat_prod`, `isEpimorphism_away_fst_rat_prod`, `isEpimorphism_away_snd_rat_prod`, `isEpimorphism_algebraMap_int_rat`, `flat_algebraMap_int_rat`, `injective_algebraMap_int_rat`, `not_surjective_algebraMap_int_rat`, `not_isIntegral_algebraMap_int_rat`, `isEpimorphism_int_prod_away_two_zmod_two`, `bijective_comap_int_prod_away_two_zmod_two`, `not_surjective_int_prod_away_two_zmod_two`, `not_flat_int_prod_away_two_zmod_two`.
- `Algebra`: `isEpi_iff_bijective_lmul'`, `isEpi_iff_ker_lmul'_eq_bot`, `isEpi_iff_subsingleton_tensor_quotient`, `isEpi_tfae`, `FormallyUnramified.of_isEpi`; `CommRingCat.epi_ofHom_iff_isEpimorphism`.
- `FerrandLazard`: `ferrandLazardIdeal`, `FerrandLazardTarget`, `ferrandLazardX`, `ferrandLazardA`, `ferrandLazardB`, `ferrandLazardC`, `ferrandLazardSource`, `ferrandLazardHom`, `ferrandLazardHom_injective`, `ferrandLazardHom_isIntegral`, `ferrandLazardHom_isEpimorphism`, `ferrandLazardX_zero_notMem_source`, `not_surjective_ferrandLazardHom`.

**Sources**: [Lazard 1969](https://doi.org/10.24033/bsmf.1675), *Autour de la platitude*; [Olivier 1968](https://openalex.org/W1463182598), *Anneaux absolument plats universels et épimorphismes à buts réduits*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Radicial Ring Homomorphisms and Spectral Homeomorphisms

`PaperLib.RingTheory.RingHom.Radicial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RingHom/Radicial.lean) · 70 public theorems · 2 definitions · 1,005 lines

Radicial `R`-algebras (`Algebra.IsRadicial`) and radicial homomorphisms of commutative rings (`RingHom.Radicial`), defined by nilpotence of all diagonal differences `b ⊗ₜ 1 - 1 ⊗ₜ b` in `S ⊗[R] S`: five-way characterization via the multiplication kernel, field/reduced cancellation, cobase-changed prime spectra, and purely inseparable residue-field extensions; equivalence with scheme-theoretic universal injectivity (`AlgebraicGeometry.UniversallyInjective`) of `AlgebraicGeometry.Spec.map` (`RingHom.radicial_iff_universallyInjective_specMap`, `Algebra.isRadicial_iff_universallyInjective_specMap`); radiciality of epimorphisms and Frobenius maps; unramified rigidity (`IsEpi ↔ IsRadicial ∧ FormallyUnramified` under `EssFiniteType`) and étale consequences; functoriality, Zariski source locality, faithfully flat descent, target non-locality, universal spectral homeomorphisms, and explicit witnesses.

**Main declarations**

- `Algebra.IsRadicial`, `Algebra.isRadicial_def`, `Algebra.isRadicial_iff`, `RingHom.Radicial`, `RingHom.radicial_def`, `RingHom.Radicial.toAlgebra`, `RingHom.radicial_algebraMap`, `RingHom.radicial_iff_forall_isNilpotent`.
- `Algebra.IsRadicial.ext_of_isReduced`, `RingHom.Radicial.ext_of_isReduced`, `Algebra.ker_lmul_le_nilradical_iff_comap_surjective`, `RingHom.ker_lmul_le_nilradical_iff_comap_surjective`, `Algebra.isRadicial_tfae`, `RingHom.radicial_tfae`, `RingHom.radicial_iff_universallyInjective_specMap`, `Algebra.isRadicial_iff_universallyInjective_specMap`, `RingHom.Radicial.comap_injective`, `RingHom.Radicial.isPurelyInseparable_residueFieldMap`.
- `Algebra.IsRadicial.of_isEpi`, `RingHom.IsEpimorphism.radicial`, `RingHom.Radicial.of_pow_prime_mem_range`, `RingHom.Radicial.frobenius`, `Algebra.isEpi_iff_isRadicial_and_formallyUnramified`, `RingHom.isEpimorphism_iff_radicial_and_formallyUnramified`, `Algebra.Etale.isRadicial_iff_flat_and_isEpi`, `RingHom.Etale.radicial_iff_flat_and_isEpimorphism`, `RingHom.Etale.bijective_iff_radicial_and_faithfullyFlat`, `RingHom.Etale.bijective_iff_radicial_and_comap_surjective`.
- `Algebra.IsRadicial.trans`, `Algebra.IsRadicial.of_restrictScalars`, `Algebra.IsRadicial.baseChange`, `RingHom.Radicial.comp`, `RingHom.Radicial.of_comp`, `RingHom.Radicial.isStableUnderBaseChange`, `RingHom.Radicial.holdsForLocalization`, `RingHom.Radicial.holdsForLocalizationAway`, `RingHom.Radicial.localizationPreserves`, `RingHom.Radicial.ofLocalizationSpan`, `RingHom.Radicial.codescendsAlong_faithfullyFlat`, `RingHom.Radicial.not_radicial_algebraMap_rat_prod`, `RingHom.Radicial.not_ofLocalizationSpanTarget`.
- `RingHom.Radicial.isHomeomorph_comap`, `Algebra.IsRadicial.isHomeomorph_comap_tensorProduct`, `RingHom.Radicial.isHomeomorph_comap_tensorProduct`.
- `RingHom.Radicial.radicial_frobenius_polynomial_zmodTwo`, `RingHom.Radicial.isIntegral_frobenius_polynomial_zmodTwo`, `RingHom.Radicial.isHomeomorph_comap_frobenius_polynomial_zmodTwo`, `RingHom.Radicial.not_formallyUnramified_frobenius_polynomial_zmodTwo`, `RingHom.Radicial.not_isEpimorphism_frobenius_polynomial_zmodTwo`, `RingHom.Radicial.not_radicial_algebraMap_rat_polynomial`, `RingHom.Radicial.not_radicial_algebraMap_int_prod`.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Ring-Homomorphism API and Sharpness Witnesses for Syntomic Morphisms

`PaperLib.RingTheory.RingHom.Syntomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RingHom/Syntomic.lean) · 47 public theorems · 3 definitions · 601 lines

Building on canonical universe-polymorphic `Algebra.IsStandardSyntomic`, `RingHom.IsStandardSyntomic`, `Algebra.IsSyntomic`, and `RingHom.IsSyntomic` from `PaperLib.RingTheory.Syntomic.Basic` together with `TauCeti.RingTheory.RingHom.StandardSyntomic`, this module develops the ring-homomorphism dot-notation API and explicit separating witnesses over `ℚ`.

**Main declarations**

- `TauCeti.IsStandardSyntomicOfRelativeDimension.eq_of_nontrivial`, `TauCeti.IsStandardSyntomicOfRelativeDimension.of_bijective`: uniqueness of relative dimension for ring homomorphisms into a nontrivial target, and bijective standard syntomicity.
- `RingHom.isStandardSyntomic_iff_exists`, `RingHom.IsStandardSmooth.isStandardSyntomic`, `RingHom.IsStandardSyntomic.of_bijective`, `RingHom.IsStandardSyntomic.containsIdentities`: existential, smoothness, and functoriality bridges for `RingHom.IsStandardSyntomic`.
- `RingHom.IsSyntomic.toAlgebra`, `RingHom.isSyntomic_iff_exists_finset`, `RingHom.IsSyntomic.of_isStandardSyntomic`, `RingHom.IsSyntomic.of_isStandardSyntomicOfRelativeDimension`, `RingHom.Etale.isSyntomic`, `RingHom.IsSyntomic.flat`, `RingHom.IsSyntomic.finitePresentation`, `RingHom.IsSyntomic.id`, `RingHom.IsSyntomic.of_bijective`, `RingHom.IsSyntomic.comp`, `RingHom.IsSyntomic.containsIdentities`, `RingHom.IsSyntomic.respectsIso`, `RingHom.IsSyntomic.holdsForLocalizationAway`, `RingHom.IsSyntomic.localizationPreserves`, `RingHom.IsSyntomic.ofLocalizationSpanTarget`, `RingHom.IsSyntomic.ofLocalizationSpan`, `RingHom.IsSyntomic.hasFiniteProducts`, `RingHom.IsSyntomic.pi`, `RingHom.IsSyntomic.prod`, `RingHom.IsSyntomic.isCohenMacaulay`: ring-homomorphism API for canonical `RingHom.IsSyntomic`.
- Explicit `[Nontrivial]` witnesses over `ℚ`: `ℚ[X] × ℚ`, `ℚ[X] / (X²)`, and `FatPointRing`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Universally Injective Ring Homomorphisms, Cyclic Purity, and Pure Descent

`PaperLib.RingTheory.RingHom.UniversallyInjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RingHom/UniversallyInjective.lean) · 76 public theorems · 3 definitions · 1,033 lines

Universally injective (pure) `R`-linear maps, central `R`-algebras, and homomorphisms of commutative semirings and rings: Cohn's equational purity criterion, cyclic purity, faithful flatness via flatness plus purity, Olivier's pure epimorphism theorem, Olivier pure descent, Zariski source locality, target non-locality, and explicit witnesses separating purity from flatness.

**Main declarations**

- `LinearMap.UniversallyInjective`, `LinearMap.universallyInjective_def`, `LinearMap.universallyInjective_iff`, `LinearMap.universallyInjective_iff_rTensor`, `Algebra.UniversallyInjective`, `Algebra.universallyInjective_iff`, `Algebra.universallyInjective_iff_mk_flip_injective`, `Algebra.universallyInjective_iff_tensorProduct_mk_injective`, `RingHom.UniversallyInjective`, `RingHom.universallyInjective_def`, `RingHom.UniversallyInjective.toAlgebra`, `RingHom.universallyInjective_algebraMap`.
- `LinearMap.UniversallyInjective.of_fg`, `LinearMap.UniversallyInjective.lTensor_injective`, `LinearMap.UniversallyInjective.rTensor_injective`, `Algebra.UniversallyInjective.tensorProduct_mk_injective`, `LinearMap.UniversallyInjective.of_retract`, `Algebra.UniversallyInjective.of_linearMap_apply_one`, `RingHom.UniversallyInjective.of_linearMap_apply_one`, `RingHom.UniversallyInjective.of_leftInverse`, `Algebra.universallyInjective_tfae`, `RingHom.universallyInjective_tfae`, `Algebra.universallyInjective_iff_finitePresentation`, `Algebra.universallyInjective_iff_forall_matrix`, `RingHom.universallyInjective_iff_finitePresentation`, `RingHom.universallyInjective_iff_forall_matrix`.
- `Algebra.universallyInjective_iff_isPure`, `Algebra.IsPure.universallyInjective`, `Algebra.UniversallyInjective.isPure`, `Algebra.IsLinearlySplit.universallyInjective`, `RingHom.UniversallyInjective.isCyclicallyPure`: bridges to `PaperLib.RingTheory.BigCohenMacaulay.CyclicPurity`.
- `RingHom.UniversallyInjective.comap_map_eq`, `RingHom.UniversallyInjective.injective`, `RingHom.UniversallyInjective.isUnit_map_iff`, `RingHom.UniversallyInjective.map_ne_top`, `RingHom.UniversallyInjective.exists_isMaximal_comap_eq`, `Module.FaithfullyFlat.iff_flat_and_universallyInjective`, `RingHom.faithfullyFlat_iff_flat_and_universallyInjective`, `Algebra.universallyInjective_and_isEpi_iff_bijective`, `RingHom.universallyInjective_and_isEpimorphism_iff_bijective`.
- `Algebra.UniversallyInjective.trans`, `Algebra.UniversallyInjective.of_restrictScalars`, `Algebra.UniversallyInjective.baseChange`, `RingHom.UniversallyInjective.comp`, `RingHom.UniversallyInjective.of_comp`, `RingHom.UniversallyInjective.isStableUnderBaseChange`, `Algebra.UniversallyInjective.subsingleton_of_tensorProduct`, `Algebra.UniversallyInjective.surjective_of_lTensor`, `Algebra.UniversallyInjective.finite_of_tensorProduct`, `RingHom.UniversallyInjective.codescendsAlong_injective`, `RingHom.UniversallyInjective.codescendsAlong_surjective`, `RingHom.UniversallyInjective.codescendsAlong_bijective`, `RingHom.UniversallyInjective.codescendsAlong_universallyInjective`, `RingHom.UniversallyInjective.codescendsAlong_finite`, `RingHom.UniversallyInjective.codescendsAlong_finiteType`, `RingHom.UniversallyInjective.localizationPreserves`, `RingHom.UniversallyInjective.ofLocalizationSpan`, `RingHom.UniversallyInjective.not_ofLocalizationSpanTarget`.
- `TrivSqZeroExt.universallyInjective_algebraMap_int_quotientTwo`, `TrivSqZeroExt.not_flat_algebraMap_int_quotientTwo`, `TrivSqZeroExt.not_faithfullyFlat_algebraMap_int_quotientTwo`, `RingHom.UniversallyInjective.not_universallyInjective_algebraMap_int_rat` (with `RingHom.flat_algebraMap_int_rat` and `RingHom.injective_algebraMap_int_rat` from `PaperLib.RingTheory.RingHom.Epimorphism`).

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Lazard 1969](https://doi.org/10.24033/bsmf.1675), *Autour de la platitude*; [Hochster 1977](https://doi.org/10.1090/s0002-9947-1977-0463152-5), *Cyclic Purity Versus Purity in Excellent Noetherian Rings*; [Olivier 1968](https://openalex.org/W1463182598), *Anneaux absolument plats universels et épimorphismes à buts réduits*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Unramified and Weakly Étale Ring Homomorphisms

`PaperLib.RingTheory.RingHom.WeaklyEtale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RingHom/WeaklyEtale.lean) · 74 public theorems · 2 definitions · 744 lines

This module develops the ring-homomorphism APIs and structural theorems for unramified maps (`RingHom.Unramified`, wrapping `Algebra.Unramified`) and weakly étale (absolutely flat) maps (`RingHom.WeaklyEtale`, wrapping `Algebra.WeaklyEtale`), building on `Mathlib` and `TauCeti`.

**Main declarations**

- `RingHom.Unramified`: ring homomorphisms that are formally unramified and of finite type, with surjectivity/étale/quasi-finite bridges, characterizations of `Etale` as `Smooth ∧ Unramified` and `Flat ∧ FinitePresentation ∧ Unramified`, unconditional right-cancellation (`of_comp`), `RingHom.PropertyIsLocal`, and faithfully flat descent (`codescendsAlong_faithfullyFlat`).
- `Algebra.WeaklyEtale.formallyUnramified`, `RingHom.WeaklyEtale.formallyUnramified`: Kähler vanishing (`Ω[S⁄R] = 0`) for weakly étale algebras and ring homomorphisms via pure diagonal ideals (`I² = I`).
- `Algebra.etale_iff_weaklyEtale_and_finitePresentation`, `RingHom.etale_iff_weaklyEtale_and_finitePresentation`: étaleness equals weak étaleness plus finite presentation.
- `Algebra.WeaklyEtale.of_flat_of_isEpi`, `RingHom.WeaklyEtale.of_flat_of_isEpimorphism`, `Algebra.WeaklyEtale.of_isLocalization`, `RingHom.WeaklyEtale.holdsForLocalization`: flat epimorphisms and arbitrary submonoid localizations are weakly étale.
- `Algebra.WeaklyEtale.of_restrictScalars`, `RingHom.WeaklyEtale.of_comp`: diagonal tower cancellation across arbitrary universes, together with `RingHom.PropertyIsLocal`, `RingHom.OfLocalizationPrime`, and `RingHom.CodescendsAlong` along faithfully flat maps.
- Explicit `[Nontrivial]` witnesses (`ℤ →+* ℚ`, `ℤ →+* ℤ / (2)`, `ℚ →+* ℚ[X]`, and `ℤ × ℤ →+* ℤ`) separating unramified, weakly étale, smooth, and étale homomorphisms.

**Sources**: [Bhatt & Scholze 2015](https://arxiv.org/abs/1309.1198), *The pro-étale topology for schemes*; [Olivier 1968](https://openalex.org/W1463182598), *Anneaux absolument plats universels et épimorphismes à buts réduits*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


