# Depth

Area `PaperLib.RingTheory.Depth` of DeepMind's PaperLib: 8 modules, 331 public theorems, 48 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bass` | 48 | Socle, Local Bass Numbers, Module Type, Ischebeck's Theorem, and Bass's Formula |
| `Exact` | 41 | Sharp Depth Lemma Equalities, Retracts, Products, and Direct Sums |
| `ExtLocalization` | 22 | Localization of `Ext` and Local-Global Infimum Formulas for Relative Module Depth |
| `Gorenstein` | 31 | Rees Change-of-Rings for `Ext` and Bass's Characterization of Gorenstein Local Rings |
| `Grade` | 44 | Ideal Grade, Local-Global Infimum Formulas, and Quotient Reduction |
| `HomModule` | 32 | Depth of Homomorphism Modules, Dimension-Three Sharpness, and Trivial Square-Zero Extensions |
| `LocalCohomology` | 57 | Ideal-Power Torsion, Covariant Long Exact Sequence, and Grothendieck's Theorem |
| `TateGaugeNormInterop/HuberTateGaugeUniformizationNormBridge` | 56 | Tate-Huber Ring Spectral Gauges, Uniformization Functors, and Pseudo-Uniformizer Norms |

### Socle, Local Bass Numbers, Module Type, Ischebeck's Theorem, and Bass's Formula

`PaperLib.RingTheory.Depth.Bass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Depth/Bass.lean) · 48 public theorems · 6 definitions · 934 lines

Flags: 1 formalization caveat

This module develops homological invariants of modules over commutative local rings and Noetherian rings governed by $\mathrm{Ext}^i_R(\kappa, M)$, building on `PaperLib.RingTheory.Depth.Grade` and `TauCeti.RingTheory.SimpleModule.Socle` (Rees's change-of-rings isomorphism and Gorenstein local rings live in `PaperLib.RingTheory.Depth.Gorenstein`):

- **Socle and residue-field vector spaces**: over any local ring `(R, 𝔪)` with `κ = ResidueField R`, `TauCeti.socle R M = Submodule.torsionBySet R M 𝔪`, `(ResidueField R →ₗ[R] M) ≃ₗ[R] socle R M`, and `IsLocalRing.depth M = 0 ↔ socle R M ≠ ⊥`, with canonical `ResidueField R`-module structures on `socle R M` and `Ext (Shrink (R ⧸ 𝔪)) M i` (finite-dimensional for Noetherian `R`, finite `M`).
- **Local Bass numbers and module type**: defines `IsLocalRing.bassNumber` and `IsLocalRing.moduleType`, proves `R`-linear equivalence invariance, `bassNumber 0 M = finrank_κ (socle R M)`, `bassNumber i (M / x M) = bassNumber i M + bassNumber (i + 1) M`, and regular-quotient invariance of `moduleType`.
- **Injective dimension tests, Ischebeck's theorem, and Bass's formula**: prime-quotient criterion `HasInjectiveDimensionLT M n ↔ ∀ p ∈ Spec(R), Ext^n(R / p, M) = 0`, residue-field test `HasInjectiveDimensionLE M n ↔ ∀ i > n, bassNumber i M = 0`, Ischebeck's theorem, Bass's formula `injectiveDimension M = IsLocalRing.depth (ModuleCat.of R R)`, and witnesses over `ℚ`.

**Main declarations**

- `TauCeti.socle_eq_torsionBySet_maximalIdeal`, `IsLocalRing.residueFieldHomEquivSocle`, `IsLocalRing.depth_eq_zero_iff_socle_ne_bot`, `IsLocalRing.bassNumber`, `IsLocalRing.moduleType`.
- `IsLocalRing.bassNumber_zero_eq_finrank_socle`, `IsLocalRing.bassNumber_quotSMulTop`, `IsLocalRing.moduleType_quotSMulTop`, `IsLocalRing.moduleType_quot_ofList_of_isWeaklyRegular`, `IsLocalRing.moduleType_eq_finrank_socle_quot_ofList`.
- `ModuleCat.subsingleton_ext_finite_iff_forall_prime`, `ModuleCat.hasInjectiveDimensionLT_iff_forall_prime`, `IsLocalRing.hasInjectiveDimensionLE_iff_forall_bassNumber_eq_zero`, `IsLocalRing.injectiveDimension_eq_sSup_bassNumber_ne_zero`, `IsLocalRing.injectiveDimension_quotSMulTop`, `IsLocalRing.ischebeck`, `IsLocalRing.injectiveDimension_eq_depth_self`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Ischebeck 1969](https://doi.org/10.1016/0021-8693(69)90090-8), *Eine Dualität zwischen den Funktoren Ext und Tor*; [Bass 1963](https://doi.org/10.1007/bf01112819), *On the ubiquity of Gorenstein rings*


### Sharp Depth Lemma Equalities, Retracts, Products, and Direct Sums

`PaperLib.RingTheory.Depth.Exact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Depth/Exact.lean) · 41 public theorems · 0 definitions · 841 lines

This module establishes Kaplansky's sharp three-term depth equalities across short exact sequences and exact infimum formulas for retracts, binary products, arbitrary indexed products, and arbitrary direct sums, extending `Mathlib.RingTheory.Depth.Basic` and `TauCeti.RingTheory.Depth.Basic`:

- **Kaplansky's sharp three-term depth equalities**: whenever strict inequality or non-cancellation occurs in the covariant or contravariant `Ext` depth inequalities for a short exact sequence `0 → X₁ → X₂ → X₃ → 0`, the inequalities lock into exact equalities for `ModuleCat.depth`, `Ideal.depth`, and `IsLocalRing.depth` (including cross-universe linear-map sequences).
- **Retracts, products, and direct sums**: monotonicity of depth under categorical and linear retracts in either slot; infimum formulas for binary products, arbitrary indexed products in the second slot, arbitrary direct sums in the first slot, and—over a Noetherian ring—arbitrary direct sums of (not necessarily finitely generated) modules in the second slot against any finitely generated test module, ideal, or maximal ideal.
- **Concrete arithmetic witnesses**: self-contained `[Nontrivial]` grade and relative-depth evaluations over `ℤ` at `(2)` on `ℤ`, `ℤ ⧸ (2)`, `ℤ × (ℤ ⧸ (2))`, `ℕ → ℤ`, and `⨁ _ : ℕ, ℤ`.

**Main declarations**

- `ModuleCat.depth_fst_eq_succ_of_lt_right`, `ModuleCat.depth_fst_eq_succ_of_fst_lt_right`, `ModuleCat.one_le_depth_fst_of_lt_right`, `ModuleCat.depth_trd_eq_pred_of_lt_right`, `ModuleCat.depth_snd_eq_inf_of_ne_add_one_right`, `ModuleCat.depth_snd_eq_fst_of_lt_right`, `ModuleCat.depth_snd_eq_trd_of_add_one_lt_right`, `ModuleCat.depth_snd_eq_fst_of_eq_right`: covariant Kaplansky sharp depth equalities for short exact sequences in `ModuleCat`.
- `ModuleCat.depth_trd_eq_succ_of_lt_left`, `ModuleCat.depth_trd_eq_succ_of_trd_lt_left`, `ModuleCat.one_le_depth_trd_of_lt_left`, `ModuleCat.depth_fst_eq_pred_of_lt_left`, `ModuleCat.depth_snd_eq_inf_of_ne_add_one_left`: contravariant dual sharp depth equalities.
- `Ideal.depth_fst_eq_succ_of_lt_of_exact`, `Ideal.depth_fst_eq_succ_of_fst_lt_of_exact`, `Ideal.depth_trd_eq_pred_of_lt_of_exact`, `Ideal.depth_snd_eq_inf_of_ne_add_one_of_exact`, `IsLocalRing.depth_fst_eq_succ_of_lt_of_exact`, `IsLocalRing.depth_fst_eq_succ_of_fst_lt_of_exact`, `IsLocalRing.depth_trd_eq_pred_of_lt_of_exact`, `IsLocalRing.depth_snd_eq_inf_of_ne_add_one_of_exact`: cross-universe linear-map sharp equalities.
- `CategoryTheory.Retract.depth_le_right`, `CategoryTheory.Retract.depth_le_left`, `Ideal.depth_le_of_retract`, `IsLocalRing.depth_le_of_retract`: retract monotonicity of depth.
- `ModuleCat.depth_prod_right`, `ModuleCat.depth_prod_left`, `Ideal.depth_prod`, `ModuleCat.depth_pi_right`, `Ideal.depth_pi`, `IsLocalRing.depth_pi`, `ModuleCat.depth_directSum_left`, `ModuleCat.depth_directSum_right`, `Ideal.depth_directSum`, `IsLocalRing.depth_directSum`: depth of binary products, arbitrary products, and direct sums.
- `Int.depth_span_two_quotient`, `Int.depth_span_two_self`, `Int.depth_span_two_prod_quotient`, `Int.depth_span_two_pi_nat`, `Int.depth_span_two_directSum_nat`, `Int.depth_directSum_quotient_span_two_left`: concrete `[Nontrivial]` witnesses over `ℤ`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Localization of `Ext` and Local-Global Infimum Formulas for Relative Module Depth

`PaperLib.RingTheory.Depth.ExtLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Depth/ExtLocalization.lean) · 22 public theorems · 2 definitions · 538 lines

Universe smallness for commutative monoid localizations, the canonical `Localization S`-linear isomorphism commuting module localization with `Ext` for finitely generated source modules over Noetherian rings, and local-to-global vanishing and infimum formulas for `ModuleCat.depth`.

**Main declarations**

- `Localization.instSmall`, `ModuleCat.localizedModuleToExtLinearMap`, `ModuleCat.localizedModuleToExtLinearMap_mk`, `ModuleCat.localizedModuleToExtLinearMap_mkLinearMap`, `ModuleCat.bijective_localizedModuleToExtLinearMap`, `ModuleCat.localizedModuleExtLinearEquiv`, `ModuleCat.localizedModuleExtLinearEquiv_def`, `ModuleCat.localizedModuleExtLinearEquiv_mk`, `ModuleCat.localizedModuleExtLinearEquiv_mkLinearMap`, `ModuleCat.localizedModuleExtLinearEquiv_symm_mapExactFunctor`.
- `ModuleCat.subsingleton_ext_localizedModule_of_subsingleton`, `ModuleCat.subsingleton_ext_localizedModule_of_mem_annihilator_left`, `ModuleCat.nontrivial_ext_localizedModule_of_le_annihilator_left`, `ModuleCat.subsingleton_ext_iff_forall_maximal`, `ModuleCat.subsingleton_ext_iff_forall_prime`, `ModuleCat.depth_le_depth_localizedModule`, `ModuleCat.depth_eq_iInf_maximal`, `ModuleCat.depth_eq_iInf_prime`.
- `Ideal.instIsMaximalSpanTwoInt`, `Ideal.instIsMaximalSpanThreeInt`, `ModuleCat.subsingleton_ext_quotient_span_two_int_zero`, `ModuleCat.nontrivial_ext_quotient_span_two_int_one`, `ModuleCat.depth_quotient_span_two_int`, `ModuleCat.subsingleton_ext_localizedModule_quotient_span_two_primeCompl_three_int`, `ModuleCat.depth_localizedModule_quotient_span_two_primeCompl_three_int`, `ModuleCat.nontrivial_ext_localizedModule_quotient_span_two_primeCompl_two_int_one`, `ModuleCat.depth_localizedModule_quotient_span_two_primeCompl_two_int`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Rees Change-of-Rings for `Ext` and Bass's Characterization of Gorenstein Local Rings

`PaperLib.RingTheory.Depth.Gorenstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Depth/Gorenstein.lean) · 31 public theorems · 9 definitions · 1,009 lines

Proves Rees's change-of-rings isomorphism (`ModuleCat.reesExtLinearEquiv`), Bass's four-way characterization of Iwanaga–Gorenstein local rings (`IsLocalRing.isIwanagaGorenstein_tfae`), and concrete witnesses (`ZMod 4` and `TrivSqZeroExt ℚ (Fin 2 → ℚ)`).

**Main declarations**

- `ModuleCat.reesExtRestrictLinearEquiv`, `ModuleCat.reesExtLinearEquiv`, `QuotSMulTop.selfQuotientLinearEquiv`, `ModuleCat.reesExtQuotientRingLinearEquiv`, `IsLocalRing.bassNumber_quotSMulTop_quotient`, `IsLocalRing.injectiveDimension_quotSMulTop_quotient_add_one`.
- `CommRing.isIwanagaGorenstein_iff_injectiveDimension_ne_top`, `IsLocalRing.injectiveDimension_localization_add_one_le`, `IsLocalRing.ringKrullDim_le_injectiveDimension_self`, `IsLocalRing.isIwanagaGorenstein_tfae`.
- `ZMod.isIwanagaGorenstein_four`, `ZMod.ringKrullDim_four`, `ZMod.depth_four`, `ZMod.moduleType_four`, `TrivSqZeroExt.moduleType_self_rat_fin_two`, `TrivSqZeroExt.not_isIwanagaGorenstein_rat_fin_two`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Rees 1956](https://doi.org/10.1017/s0305004100031650), *A theorem of homological algebra*; [Bass 1963](https://doi.org/10.1007/bf01112819), *On the ubiquity of Gorenstein rings*


### Ideal Grade, Local-Global Infimum Formulas, and Quotient Reduction

`PaperLib.RingTheory.Depth.Grade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Depth/Grade.lean) · 44 public theorems · 0 definitions · 853 lines

This module develops the homological calculus of ideal grade (`Ideal.depth`) and relative module depth (`ModuleCat.depth`) over commutative rings, extending `Mathlib.RingTheory.Depth.Basic`, `TauCeti.RingTheory.Depth.Basic`, and `TauCeti.RingTheory.Depth.WeaklyRegular`:

- **Arbitrary-ring zero-grade criteria and quotient reduction**: over any commutative ring `R` without Noetherian or finiteness hypotheses, evaluation at `1 + I` (`Ideal.quotientLinearMapEquivTorsionBySet`) identifies `R ⧸ I →ₗ[R] M` with the `I`-torsion submodule `(0 :_M I)`, characterizing grade `0` and grade `≥ 1`, evaluating `(⊤ : Ideal R).depth M = ⊤` and `(⊥ : Ideal R).depth M`, splitting the covariant `Ext (R ⧸ I) -` long exact sequence of `0 → M →^{·r} M → M ⧸ r M → 0` into degreewise short exact sequences for any `M`-regular `r ∈ I`, and proving unconditional quotient reduction `I.depth (M ⧸ r M) + 1 = I.depth M` and Northcott's inequality for weakly `M`-regular sequences in `I`.
- **Local-global infimum formulas for grade**: over a Noetherian ring `R`, zero-grade and positive-grade associated-prime criteria, together with the prime-stalk lower-bound equivalence and infimum decompositions of `I.depth M` over `V(I)` and `V(I) ∩ Supp_R(M)` for finitely generated `M` (localization of `Ext` and local-global infimum formulas for `ModuleCat.depth` are developed in `PaperLib.RingTheory.Depth.ExtLocalization`).
- **Ideal lattice, radical, product, and scalar-change laws**: unconditional monotonicity of grade, radical and positive-power invariance, binary and finite-family intersection and product minimum formulas, ideal-sum lower bounds, and invariance `I.depth (ModuleCat.of A N) = (I.map (algebraMap A S)).depth (ModuleCat.of S N)` along any algebra map `A → S` from an arbitrary commutative ring `A` into a Noetherian commutative ring `S` for finitely generated `S`-modules `N`.
- **Arithmetic and polynomial grade witnesses**: explicit evaluations over `ℤ` and `ℚ[X₀, X₁]` witnessing positive grade, torsion-induced zero grade, and strict superadditivity `I.depth R ⊔ J.depth R < (I ⊔ J).depth R`.

**Main declarations**

- `ModuleCat.depth_eq_top_of_subsingleton_left`, `Ideal.depth_top`, `Ideal.depth_eq_zero_iff_nontrivial_linearMap`, `Ideal.depth_eq_zero_iff_torsionBySet_ne_bot`, `Ideal.depth_eq_zero_tfae`, `Ideal.one_le_depth_iff_torsionBySet_eq_bot`, `Ideal.depth_bot_eq_zero_iff`, `Ideal.depth_bot_of_nontrivial`, `Ideal.depth_bot_eq_top_iff`: unit-ideal, zero-ideal, and torsion-submodule characterizations of grade over arbitrary commutative rings.
- `Ideal.postcomp_smulShortComplex_f_eq_zero`, `Ideal.injective_postcomp_smulShortComplex_g`, `Ideal.exact_postcomp_smulShortComplex`, `Ideal.surjective_postcomp_smulShortComplex_extClass`, `Ideal.subsingleton_ext_quotSMulTop_iff`, `Ideal.depth_quotSMulTop_succ_eq_depth`, `Ideal.depth_add_length_eq_depth_of_isWeaklyRegular`, `Ideal.length_le_depth_of_isWeaklyRegular`: degreewise short exact splitting of `Ext` and arbitrary-ring quotient reduction for regular elements and weakly regular sequences.
- `Ideal.depth_eq_zero_iff_exists_associatedPrimes`, `Ideal.depth_eq_zero_iff_forall_not_isSMulRegular`, `Ideal.one_le_depth_tfae`, `Ideal.one_le_depth_iff_exists_isSMulRegular`, `Ideal.le_depth_iff_forall_prime`, `Ideal.depth_eq_iInf_prime`, `Ideal.depth_eq_iInf_zeroLocus_inter_support`: associated-prime criteria and local-global infimum formulas for grade over Noetherian rings.
- `Submodule.torsionBySet_map_algebraMap_restrictScalars`, `Ideal.depth_mono`, `Ideal.depth_radical`, `Ideal.depth_eq_of_radical_eq`, `Ideal.depth_pow`, `Ideal.depth_inf`, `Ideal.depth_mul`, `Ideal.depth_biInf`, `Ideal.depth_finset_prod`, `Ideal.sup_depth_le_depth_sup`, `Ideal.depth_restrictScalars_eq_map`: ideal-lattice, radical, product, and scalar-change identities for grade.
- `Ideal.depth_span_six_int`, `Ideal.depth_span_six_quotient_six_int`, `Ideal.depth_span_two_quotient_four_int`, `MvPolynomial.depth_span_X`, `MvPolynomial.depth_span_X_zero_rat`, `MvPolynomial.depth_span_X_one_rat`, `MvPolynomial.depth_span_X_zero_mul_X_one_rat`, `MvPolynomial.depth_span_X_zero_sup_span_X_one_rat`, `MvPolynomial.sup_depth_lt_depth_sup_rat`: concrete arithmetic and polynomial grade witnesses.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Northcott 1976](https://doi.org/10.1017/cbo9780511565892), *Finite Free Resolutions*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Rees 1957](https://doi.org/10.1017/s0305004100031960), *The grade of an ideal or module*


### Depth of Homomorphism Modules, Dimension-Three Sharpness, and Trivial Square-Zero Extensions

`PaperLib.RingTheory.Depth.HomModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Depth/HomModule.lean) · 32 public theorems · 4 definitions · 716 lines

This module establishes the unconditional threshold-`2` depth bound for modules of linear maps together with its three-dimensional syzygy sharpness counterexample, and determines the exact depth and Cohen–Macaulay characterization of trivial square-zero extensions, building on `PaperLib.RingTheory.Depth.Exact`, `TauCeti.RingTheory.Depth.Basic`, and `TauCeti.RingTheory.CohenMacaulay.Ring`:

- **Unconditional homomorphism depth bound**: over any commutative ring `R` and `R`-modules `N`, `L`, `M`, `min 2 (N.depth M) ≤ N.depth (L →ₗ[R] M)`, specialized to `Ideal.depth`, `IsLocalRing.depth`, and `Module.Dual R L` across universes.
- **Dimension-three sharpness**: for a field `K`, `Localization.AtPrime (idealOfVars (Fin 3) K)` is a `3`-dimensional regular local ring of depth `3`, whereas the dual of `varsCokerFinThree K` has depth `2 < 3`.
- **Trivial square-zero extensions**: over a Noetherian local ring `R` and finite `R`-module `M`, `depth (TrivSqZeroExt R M) = depth R ⊓ depth M`, and `TrivSqZeroExt R M` is Cohen–Macaulay iff `R` is Cohen–Macaulay and `ringKrullDim R ≤ depth M`.

**Main declarations**

- `ModuleCat.one_le_depth_linearMap_of_one_le`, `ModuleCat.two_le_depth_linearMap_of_two_le`, `ModuleCat.min_two_depth_le_depth_linearMap`, `ModuleCat.min_two_depth_le_depth_dual`, `Ideal.one_le_depth_linearMap_of_one_le`, `Ideal.min_two_depth_le_depth_linearMap`, `Ideal.min_two_depth_le_depth_dual`, `IsLocalRing.one_le_depth_linearMap_of_one_le`, `IsLocalRing.min_two_depth_le_depth_linearMap`, `IsLocalRing.min_two_depth_le_depth_dual`.
- `MvPolynomial.isRegularLocalRing_localization_idealOfVars_fin_three`, `MvPolynomial.depth_localization_idealOfVars_fin_three`, `MvPolynomial.ringKrullDim_localization_idealOfVars_fin_three`, `MvPolynomial.varsInclusionFinThree`, `MvPolynomial.varsCokerFinThree`, `MvPolynomial.finite_varsCokerFinThree`, `MvPolynomial.depth_dual_varsCokerFinThree`, and rational sharpness specializations (`_rat`).
- `TrivSqZeroExt.depth_eq_depth_restrictScalars`, `TrivSqZeroExt.depth_self_eq_inf`, `TrivSqZeroExt.isCohenMacaulay_self_iff`, `TrivSqZeroExt.isCohenMacaulay_self_iff_or`, `TrivSqZeroExt.isCohenMacaulay_ring_iff`, `TrivSqZeroExt.isCohenMacaulay_ring_iff_or`, and `[Nontrivial]` positive/negative Cohen–Macaulay witnesses in dimensions `0` and `3`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Ischebeck 1969](https://doi.org/10.1016/0021-8693(69)90090-8), *Eine Dualität zwischen den Funktoren Ext und Tor*


### Ideal-Power Torsion, Covariant Long Exact Sequence, and Grothendieck's Theorem

`PaperLib.RingTheory.Depth.LocalCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Depth/LocalCohomology.lean) · 57 public theorems · 22 definitions · 992 lines

Develops ideal-power torsion (`Ideal.powerTorsion`), zeroth cohomology and the covariant long exact sequence of `localCohomology` over arbitrary commutative rings, and Grothendieck's vanishing and nonvanishing characterization of `Ideal.depth` and `IsLocalRing.depth` over Noetherian rings.

**Main declarations**

- `Ideal.powerTorsion`, `Ideal.powerTorsionFunctor`, `localCohomology.zeroObjLinearEquiv`
- `localCohomology.exists_pow_smul_eq_zero`, `localCohomology.powerTorsion_obj_eq_top`
- `localCohomology.objIsoColimit`, `localCohomology.ιLocalCohomology`, `localCohomology.ιLocalCohomology_objIsoColimit_hom`, `localCohomology.evalMapNatTrans`, `localCohomology.ιLocalCohomology_naturality`, `localCohomology.homComplexFunctor`, `localCohomology.instAdditiveHomComplexFunctor`, `localCohomology.homComplexFunctorMap`, `localCohomology.isoExt_hom_naturality_left`, `localCohomology.isoExt_hom_naturality_right`
- `localCohomology.δ`, `localCohomology.δ_naturality`, `localCohomology.mono_map_f_zero`, `localCohomology.exact_map_f_map_g`, `localCohomology.exact_map_g_δ`, `localCohomology.exact_δ_map_f`
- `localCohomology.nontrivial_obj_of_depth_eq`, `Ideal.depth_eq_natCast_iff_localCohomology`, `Ideal.depth_eq_top_localCohomology_tfae`, `Ideal.depth_eq_sSup_localCohomology`

**Sources**: [Grothendieck 1967](https://doi.org/10.1007/bfb0073971), *Local Cohomology*; [Brodmann & Sharp 1998](https://doi.org/10.1017/cbo9780511629204), *Local Cohomology*; [Iyengar, Leuschke, Leykin et al. 2007](https://doi.org/10.1090/gsm/087), *Twenty-Four Hours of Local Cohomology*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Tate-Huber Ring Spectral Gauges, Uniformization Functors, and Pseudo-Uniformizer Norms

`PaperLib.RingTheory.Depth.TateGaugeNormInterop.HuberTateGaugeUniformizationNormBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Depth/TateGaugeNormInterop/HuberTateGaugeUniformizationNormBridge.lean) · 56 public theorems · 5 definitions · 889 lines

This module bridges the normed Tate gauge API (`TauCeti.RingTheory.Huber.TateGauge.Normed`), the spectral topology and spectral seminorm (`TauCeti.RingTheory.Huber.TateGauge.Spectral.Topology`, `TauCeti.RingTheory.Huber.TateGauge.Spectral.Seminorm`), and the uniformization functor on Tate rings and Tate Huber pairs (`TauCeti.RingTheory.Huber.TateGauge.Spectral.Uniformization`).

**Main definitions**

- `RingTheory.TateGaugeNormInterop.uniformizationMap`: functoriality of the uniformization `Uniformization A →+* Uniformization B` for continuous homomorphisms of Tate rings.
- `RingTheory.TateGaugeNormInterop.pairUniformizationMap`: functoriality of Huber-pair uniformization `S.uniformization → T.uniformization`.
- `RingTheory.TateGaugeNormInterop.spectralTopRingEquiv`: continuous ring equivalence induced on spectral topologies by a topological ring isomorphism of Tate rings.
- `RingTheory.TateGaugeNormInterop.uniformizationRingEquiv`: topological ring isomorphism `A ≃+* Uniformization A` for a complete Hausdorff uniform Tate ring `A`.
- `RingTheory.TateGaugeNormInterop.padicTateNormDatum`: canonical Tate norm datum on `ℚ_[p]` with ring of definition `ℤ_[p]`, pseudo-uniformizer `p`, and radius `p⁻¹`.

**Main results**

- `RingTheory.TateGaugeNormInterop.pseudoUniformizer_norm_lt_one_pos`: strict `0 < ‖ϖ‖ < 1` norm bounds and exact radius identification for `TauCeti.Huber.tateNormedPseudoUniformizer` and `TauCeti.Huber.tateRingNorm`.
- `RingTheory.TateGaugeNormInterop.tateRingNorm_powerBounded_iff_bounded`: an element of a Hausdorff Tate ring is power-bounded if and only if the `tateRingNorm` values of its powers are uniformly bounded.
- `RingTheory.TateGaugeNormInterop.isUniform_iff_exists_tateRingNorm_le_mul_spectralSeminorm`: a Hausdorff Tate ring is uniform if and only if its Tate gauge norm is bounded by a constant multiple of its spectral seminorm.
- `RingTheory.TateGaugeNormInterop.spectralTop_map_continuous_contractive`: any continuous ring homomorphism of Tate rings carrying the pseudo-uniformizer of one norm datum to that of another of equal radius induces a continuous spectral-topology map that is contractive for the spectral seminorms (without requiring compatibility of the chosen rings of definition).
- `RingTheory.TateGaugeNormInterop.uniformization_universal_powerBounded`: left-adjoint universal factorization of continuous homomorphisms out of a Tate ring into a complete Hausdorff uniform Huber ring, together with preservation of power-boundedness and spectral unit-ball capture.
- `RingTheory.TateGaugeNormInterop.uniformization_idempotent_on_uniform`: homeomorphism and Huber-pair isomorphism idempotence of uniformization on complete Hausdorff uniform Tate rings and pairs, plus general iterated idempotence `uniformization_uniformization_idempotent`.
- `RingTheory.TateGaugeNormInterop.padicTwo_tateGauge_witness`: concrete non-vacuity witness on `ℚ_[2]`.

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*


