# Locale

Area `PaperLib.Topology.Locale` of DeepMind's PaperLib: 3 modules, 208 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CechPullbackForcingInterop/CechPullbackForcing` | 54 | Functorial Čech Pullbacks, Open-Frame Restrictions, and Presheaf Forcing |
| `PointfreeTychonoffStone/BanaschewskiMulveyLocalicTychonoffEsakiaDual` | 37 | Pointfree Complete Regularity, Stone--Čech Compactification, and Esakia Duality |
| `SublocaleCalculus/SupplementsSeparation` | 117 | Sublocale Calculus, Coframe Supplements, and Point-Free Separation |

### Functorial Čech Pullbacks, Open-Frame Restrictions, and Presheaf Forcing

`PaperLib.Topology.Locale.CechPullbackForcingInterop.CechPullbackForcing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Locale/CechPullbackForcingInterop/CechPullbackForcing.lean) · 54 public theorems · 15 definitions · 1,470 lines

This module bridges colimit Čech cohomology functoriality on topological spaces (`TopCat`) with open-cover Kripke–Joyal presheaf forcing and power-object semantics on the locale `(Opens X)ᵒᵖ`. It establishes functorial identity, composition, homeomorphism-invariance, and finite-cover laws for `cechCohomologyPullback`, open-frame restriction transitivity, gluing compatibility, and degree-0 global-section compatibility for `cechCohomologyRestrict`, sieve-monotonicity and open-cover local truth characterizations on `(Opens X)ᵒᵖ`, and concrete non-degenerate witnesses on `TopCat.of (ULift Bool)`.

**Main declarations**

- `cechComplexPullback_congr`, `cechComplexPullback_id`, `cechComplexPullback_comp`, `cechPullback_id_simp`, `cechPullback_comp_functorial_simp`, `cechPullback_iso_of_homeo`, `cechPullbackHomeoIso`, `cechPullbackFiniteCoverMap`, and `cechPullback_finiteCover_compat` establish functoriality, homeomorphism invariance, and finite-cover compatibility for Čech pullbacks.
- `cechRestrictOpensLeInclusion`, `cechRestrictPresheafTransition`, `cechRestrict_eq_cechCohomologyPullback`, `cechRestrict_le_trans`, `cechRestrict_presheaf_gluingCompat`, and `cechRestrict_zero_comp_globalSections` provide transitivity, gluing, and degree-0 global-section compatibility for open-frame Čech restrictions.
- `presheafPowerObject_memPred_sieve_iff`, `presheafPowerObject_sieveRestriction_monotone`, `presheafPowerObject_lePred_iff_sieveRestriction_le`, `presheafForcing_openCover_localTruth`, `presheafForcing_openCover_sheafClosed_iff`, and `presheafForcing_openCover_eqPred_of_isSeparated` characterize power-object membership, inclusion monotonicity, and open-cover local truth on `(Opens X)ᵒᵖ`.
- `cechForcingWitness_*` provide non-degenerate universe-polymorphic witnesses on `ULift.{u} Bool`.

**Literature-linked results**

- *theorem, close match* — Sheaf gluing and covering-sieve compatibility bridging Čech open-cover transitions with Kripke–Joyal presheaf forcing. (3 declarations; Mac Lane & Moerdijk 1994; Picado & Pultr 2012)

**Sources**: [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*


### Pointfree Complete Regularity, Stone--Čech Compactification, and Esakia Duality

`PaperLib.Topology.Locale.PointfreeTychonoffStone.BanaschewskiMulveyLocalicTychonoffEsakiaDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Locale/PointfreeTychonoffStone/BanaschewskiMulveyLocalicTychonoffEsakiaDual.lean) · 37 public theorems · 2 definitions · 995 lines

This module establishes the pointfree theory of completely regular frames, the Banaschewski--Mulvey localic Stone--Čech compactification via completely regular ideals, spatiality and categorical duality for compact regular frames, and Esakia duality with correspondence theorems for classical, Gödel--Dummett, and Jankov--De Morgan intermediate intuitionistic logics.

**Main declarations**

- `Topology.PackingSuslinLocale.IsCompletelyRegularFrame`: complete regularity predicate on frames, with equivalences `isCompletelyRegularFrame_def`, `isCompletelyRegularFrame_iff`, `IsCompletelyRegularFrame.isRegularFrame`, `isCompletelyRegularFrame_of_compact_regular`, `isCompletelyRegularFrame_of_completeBooleanAlgebra`, `IsCompletelyRegularFrame.of_orderIso`, and the pointfree Urysohn characterization `isCompletelyRegularFrame_opens_iff_completelyRegularSpace` / `isCompletelyRegularFrame_opens_of_t35Space`.
- `Topology.PackingSuslinLocale.counitHom_eq_bot_iff`, `Topology.PackingSuslinLocale.isCompletelyRegularFrame_iff_counitHom_surjective`, `Topology.PackingSuslinLocale.stoneCechOrderIsoOfCompactRegular`, `Topology.PackingSuslinLocale.completelyRegularFrame_stoneCech_compact`: density, surjectivity, idempotence on compact regular frames, and the Banaschewski--Mulvey Stone--Čech compactification universal property connected to `Locale.krFrmCoreflectionAdj`.
- `Topology.PackingSuslinLocale.regularCompactFrame_isSpatial_points`, `Topology.PackingSuslinLocale.exists_nontrivial_completelyRegularFrame_not_isSpatial`: spatiality of compact regular frames, `KRFrmCat ≌ CompHausᵒᵖ`, and the non-spatial atomless Boolean example `TopologicalSpace.Opens.regularOpensSublocale ℚ`.
- `Topology.PackingSuslinLocale.esakiaDuality_heytingAlgebra_priestley`, `Topology.PackingSuslinLocale.esakia_boolean_iff_discrete_order`, `Topology.PackingSuslinLocale.esakia_goedelDummett_iff_linear_upsets`, `Topology.PackingSuslinLocale.esakia_jankovDeMorgan_iff_directed_upsets`: Esakia duality and intermediate intuitionistic logic correspondence theorems for `CPC`, `LC`, and `KC`, together with dual formulations on compact Esakia spaces.
- Concrete examples for `Bool`, `Fin 3`, and `TopologicalSpace.Opens.regularOpensSublocale ℚ`.

**Literature-linked results**

- *theorem, exact match* — Spatiality of compact regular frames and of βL, non-spatial completely regular frame witness, and Esakia duality characterizations of Boolean, Gödel–Dummett, and Jankov–De Morgan Heyting algebras. (7 declarations; Banaschewski & Mulvey 1984; Picado & Pultr 2012)

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Banaschewski & Mulvey 1984](https://doi.org/10.1016/0022-4049(84)90001-x), *Stone-Čech compactification of locales II*


### Sublocale Calculus, Coframe Supplements, and Point-Free Separation

`PaperLib.Topology.Locale.SublocaleCalculus.SupplementsSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Locale/SublocaleCalculus/SupplementsSeparation.lean) · 117 public theorems · 17 definitions · 1,149 lines

This module develops foundational calculus for sublocales, localic maps, coframe supplements, and operator-based characterizations of point-free separation axioms (subfitness and fitness) over arbitrary frames.

**Main definitions**

- `PaperLib.Sublocale.openSublocaleRange`, `PaperLib.Sublocale.closedSublocaleRange`, `PaperLib.Sublocale.openSublocaleRangeOrderIso`: the families $\mathfrak{o}L$ and $\mathfrak{c}L$ of open and closed sublocales and the canonical order isomorphism $L \simeq_o \mathfrak{o}L$.
- `PaperLib.Sublocale.interior`, `PaperLib.Sublocale.closureOperator`: standard sublocale interior $S^\circ$ and bundled closure operator $S^-$.
- `PaperLib.Order.LocalicMap`, `PaperLib.Order.LocalicMap.star`, `PaperLib.Order.LocalicMap.ofFrameHom`, `PaperLib.Order.LocalicMap.equivFrameHom`, `PaperLib.Order.LocalicMap.id`, `PaperLib.Order.LocalicMap.comp`, `PaperLib.Order.LocalicMap.image`, `PaperLib.Order.LocalicMap.preimage`, `PaperLib.Sublocale.inclusionLocalicMap`: bundled localic maps $f : L \to M$ with left adjoint frame homomorphism $f^* : M \to L$, sublocale images $f[S]$, localic preimages $f_{-1}[T]$, and canonical sublocale embeddings.
- `PaperLib.Sublocale.cInterior`, `PaperLib.Sublocale.oClosure`, `PaperLib.Sublocale.oClosureOperator`: the $\mathfrak{c}$-interior $S^\Box$ and $\mathfrak{o}$-closure $S^\sim$ (fitting) operators on `Sublocale L`.

**Main results**

- `PaperLib.Sublocale.coe_sSup_set`, `PaperLib.Sublocale.coe_iSup_set`, `PaperLib.Sublocale.coe_openSublocale_eq_range`, `PaperLib.Sublocale.sSup_openSublocale`, `PaperLib.Sublocale.iSup_openSublocale`, `PaperLib.Sublocale.openSublocale_sup`, `PaperLib.Sublocale.sInf_closedSublocale`, `PaperLib.Sublocale.iInf_closedSublocale`: carrier and lattice identities for joins and open/closed sublocales.
- `PaperLib.Sublocale.isIdempotentPosetComonad_interior`: `PaperLib.Sublocale.interior` is an idempotent poset comonad on `Sublocale L`.
- `PaperLib.Order.LocalicMap.gc`, `PaperLib.Order.LocalicMap.eq_rightAdjoint`, `PaperLib.Order.LocalicMap.comp_id`, `PaperLib.Order.LocalicMap.id_comp`, `PaperLib.Order.LocalicMap.comp_assoc`, `PaperLib.Order.LocalicMap.coe_preimage_subset`, `PaperLib.Order.LocalicMap.le_preimage_iff_subset`, `PaperLib.Order.LocalicMap.image_le_iff_le_preimage`, `PaperLib.Order.LocalicMap.gc_image_preimage`, `PaperLib.Order.LocalicMap.preimage_openSublocale`, `PaperLib.Order.LocalicMap.preimage_closedSublocale`: category laws, adjunction calculus for localic maps, and preimages of open and closed sublocales.
- `PaperLib.Order.hnot_eq_sInf_sup_eq_top`, `PaperLib.Order.hnot_le_iff_sup_eq_top`, `PaperLib.Order.sup_eq_top_iff_hnot_le`, `PaperLib.Order.hnot_sInf`, `PaperLib.Order.hnot_iInf`, `PaperLib.Order.isComplemented_iff_inf_hnot_eq_bot`, `PaperLib.Order.hnot_hnot_of_isComplemented`, `PaperLib.Order.le_hnot_iff_of_isComplemented`: coframe supplement $a^\#$ (`￢a`) calculus.
- `PaperLib.Sublocale.hnot_openSublocale`, `PaperLib.Sublocale.hnot_closedSublocale`, `PaperLib.Sublocale.interior_eq_hnot_closure_hnot`: mutual complementation of $\mathfrak{o}a$ and $\mathfrak{c}a$ and the duality identity $S^\circ = S^{\#-\#}$.
- `PaperLib.Sublocale.isIdempotentPosetComonad_cInterior`, `PaperLib.Sublocale.oClosure_eq_fitting`, `PaperLib.Order.isSubfitFrame_iff_forall_ne_top_exists_openSublocale_lt_top`, `PaperLib.Order.isSubfitFrame_iff_forall_cInterior_openSublocale_eq`, `PaperLib.Order.isSubfitFrame_iff_forall_oClosure_eq_top_iff`, `PaperLib.Order.subfitFrame_sublocale_tfae`, `PaperLib.Order.subfitFrame_cInterior_oClosure_tfae`, `PaperLib.Order.isFitFrame_iff_forall_oClosure_closedSublocale_eq`, `PaperLib.Order.isFitFrame_iff_forall_oClosure_eq`, `PaperLib.Order.fitFrame_sublocale_tfae`, `PaperLib.Order.fitFrame_oClosure_tfae`: sublocale and operator characterizations of subfitness and fitness.
- `PaperLib.Sublocale.cInterior_openSublocale_bool`, `PaperLib.Sublocale.oClosure_eq_bool`, `PaperLib.Sublocale.cInterior_openSublocale_one_fin_three`, `PaperLib.Sublocale.cInterior_openSublocale_one_ne_fin_three`, `PaperLib.Sublocale.closedSublocale_one_ne_top_fin_three`, `PaperLib.Sublocale.oClosure_closedSublocale_one_fin_three`, `PaperLib.Sublocale.oClosure_closedSublocale_one_ne_fin_three`: concrete finite-frame evaluations and counterexamples on `Bool` and `Fin 3`.

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


