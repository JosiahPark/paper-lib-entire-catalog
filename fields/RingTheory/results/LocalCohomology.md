# Local Cohomology

Area `PaperLib.RingTheory.LocalCohomology` of DeepMind's PaperLib: 8 modules, 293 public theorems, 142 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cech` | 60 | Ordered Algebraic Čech Complexes |
| `CechComparison` | 13 | Order Embeddings, Inductive Splitting, and the Grothendieck–Čech Isomorphism |
| `DifferentialModule` | 44 | Compatible Differential-Operator Module Structure on Čech and Local Cohomology |
| `FlatBaseChange` | 27 | Faithfully Flat Annihilator Contraction and Flat Base Change for Local Cohomology |
| `IdealTransform` | 56 | The Ideal Transform Functor |
| `Nonvanishing` | 11 | Artinianness, Grothendieck Nonvanishing, and Dimension-≤-1 Characterization of Local Cohomology |
| `Principal` | 55 | Principal Local Cohomology and Bounded Power Torsion |
| `RightDerived` | 27 | Right-Derived Torsion Cohomology, Acyclic Resolutions, and Torsion Quotients |

### Ordered Algebraic Čech Complexes

`PaperLib.RingTheory.LocalCohomology.Cech` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalCohomology/Cech.lean) · 60 public theorems · 20 definitions · 1,465 lines

Constructs the ordered algebraic Čech cochain complex $\check{C}^\bullet(f; M)$ and Čech cohomology functors $\check{H}^p(f; M)$ for a linearly ordered family $f : J \to R$ over a commutative ring $R$, develops divisibility localization transitions and iterated away localization $M_{ab} \simeq_R (M_b)_a$, and proves functoriality, exactness on short exact sequences, vanishing above $|J|$, unconditional degree-zero identification with $\Gamma_{(f)}(M)$, and cochain contractibility under an invertible generator.

**Main declarations**

- `LocalizedModule.awayMapOfDvd`, `IsLocalizedModule.Away.mul`, `LocalizedModule.mulAwayLinearEquiv`: localization transition maps along divisibility and iterated away localization $M_{ab} \simeq_R (M_b)_a$.
- `localCohomology.cechProd`, `localCohomology.cechSubmonoid`, `localCohomology.cechTransition`, `localCohomology.CechCochain`, `localCohomology.cechDiff`, `localCohomology.cechDiff_comp_cechDiff`, `localCohomology.cechComplex`, `localCohomology.cechCohomology`: the ordered algebraic Čech cochain complex and Čech cohomology functors.
- `localCohomology.cechComplex_map_shortExact`, `localCohomology.cechδ`, `localCohomology.cechδ_def`, `localCohomology.cechCohomology_exact_map_f_map_g`, `localCohomology.cechCohomology_exact_map_g_δ`, `localCohomology.cechCohomology_exact_δ_map_f`, `localCohomology.cechCohomology_mono_map_f_zero`, `localCohomology.isZero_cechComplex_X_of_card_lt`, `localCohomology.isZero_cechCohomology_of_card_lt`, `localCohomology.cechCochainZeroEquiv`, `localCohomology.cechZeroLinearEquiv`, `localCohomology.cechZeroIsoPowerTorsion`, `localCohomology.cechContractingHomotopy`, `localCohomology.isZero_cechCohomology_of_bijective_smul`: long exact Čech sequence, degree bound, degree-zero torsion isomorphism, and contractibility under an invertible scalar.

**Sources**: Brodmann & Sharp 2013, *Local cohomology*; [Iyengar, Leuschke, Leykin et al. 2007](https://doi.org/10.1090/gsm/087), *Twenty-Four Hours of Local Cohomology*; [Grothendieck 1967](https://doi.org/10.1007/bfb0073971), *Local Cohomology*


### Order Embeddings, Inductive Splitting, and the Grothendieck–Čech Isomorphism

`PaperLib.RingTheory.LocalCohomology.CechComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalCohomology/CechComparison.lean) · 13 public theorems · 23 definitions · 1,460 lines

Establishes order-embedding functoriality and order-isomorphism invariance of the ordered algebraic Čech complex `localCohomology.cechComplex` and Čech cohomology `localCohomology.cechCohomology`, constructs the inductive mapping-cocone splitting short exact sequence on `Fin (r + 1)`, proves Noetherian injective Čech acyclicity, and establishes the Grothendieck–Čech natural isomorphism `localCohomology I i ≅ cechCohomology f i` over Noetherian commutative rings together with arithmetic witnesses over `ℤ`.

**Main declarations**

- `localCohomology.cechEmbedCochain`, `localCohomology.cechEmbedCochain_apply`, `localCohomology.cechEmbedMap`, `localCohomology.cechEmbedCohomology`, `localCohomology.cechEmbedCohomology_δ_naturality`, `localCohomology.cechEmbedMap_refl`, `localCohomology.cechEmbedMap_comp`, `localCohomology.cechComplexOrderIso`, `localCohomology.cechCohomologyOrderIso`: restriction along order embeddings and order isomorphism invariance.
- `localCohomology.cechSuccShift`, `localCohomology.isZero_cechSuccShift_homology_zero`, `localCohomology.cechSuccShiftHomologyIso`, `localCohomology.cechLastInl`, `localCohomology.cechLastProj`, `localCohomology.cechLastInl_comp_cechLastProj`, `localCohomology.cechLastShortExact`, `localCohomology.cechLast_δ_zero`: inductive splitting of Čech complexes on `Fin (r + 1)` and identification of its degree-zero connecting map.
- `Module.Injective.localizedModule_powers`, `localCohomology.isZero_cechCohomology_succ_of_injective`: injectivity of away localizations of Noetherian injectives and Noetherian injective Čech acyclicity.
- `localCohomology.cechIsoHomologyInjectiveResolution`, `localCohomology.isoCech`, `localCohomology.isoCechOfSameRadical`, `localCohomology.isoCechOfSpanEq`, `localCohomology.cechLinearEquiv`, `localCohomology.localCohomologyObjEquivCech`: the Grothendieck–Čech comparison isomorphism and `R`-linear equivalences.
- `localCohomology.nontrivial_cechCohomology_one_two_int`, `localCohomology.isZero_cechCohomology_two_two_int`: arithmetic witnesses on `ℤ` at `![2]`.

**Sources**: Brodmann & Sharp 2013, *Local cohomology*; [Grothendieck 1967](https://doi.org/10.1007/bfb0073971), *Local Cohomology*; [Iyengar, Leuschke, Leykin et al. 2007](https://doi.org/10.1090/gsm/087), *Twenty-Four Hours of Local Cohomology*


### Compatible Differential-Operator Module Structure on Čech and Local Cohomology

`PaperLib.RingTheory.LocalCohomology.DifferentialModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalCohomology/DifferentialModule.lean) · 44 public theorems · 20 definitions · 1,084 lines

Let `R` be a commutative ring and `A` a commutative `R`-algebra. Extending each finite-order differential operator `P ∈ DifferentialOperator.endSubalgebra R A` along the Čech localizations `LocalizedModule (cechSubmonoid f S) A` via `DifferentialOperator.localizedModuleEnd` yields a componentwise `R`-algebra action on Čech cochains `CechCochain f A p` commuting with `cechDiff` and with order-embedding restrictions `cechEmbedCochain`. Passing to cohomology equips `((cechCohomology f p).obj (ModuleCat.of A A))` and, over `[IsNoetherianRing A]`, every Grothendieck local cohomology module `((localCohomology I i).obj (ModuleCat.of A A))` (transported along `canonicalCechLinearEquiv` via the chosen generating tuple `idealGenTuple I`) with compatible left module structures over both `DifferentialOperator.endSubalgebra R A` and `DifferentialOperator.derivationMulSubalgebra R A`. Over characteristic-zero fields `K`, every nontrivial left `D`-module over `K[X]` or `MvPowerSeries σ K` has zero annihilator.

**Main declarations**

- `localCohomology.cechCochainEndAlgHom`, `localCohomology.cechCohomologyEndRingHom`, `localCohomology.instModuleEndSubalgebraCechCohomologyObj`, `localCohomology.instIsCompatibleEndModuleCechCohomologyObj`, `localCohomology.instModuleDerivationMulSubalgebraCechCohomologyObj`, `localCohomology.instIsCompatibleModuleCechCohomologyObj`, `localCohomology.cechCohomologyEndAlgHom`: compatible `D`-module structures on Čech cochains and Čech cohomology.
- `localCohomology.canonicalCechLinearEquiv`, `localCohomology.endSubalgebraRingHom`, `localCohomology.instModuleEndSubalgebraObj`, `localCohomology.instIsCompatibleEndModuleObj`, `localCohomology.instModuleDerivationMulSubalgebraObj`, `localCohomology.instIsCompatibleModuleObj`, `localCohomology.endSubalgebraAlgHom`, `localCohomology.derivationMulSubalgebraAlgHom`: canonical compatible `D`-module structures and `R`-algebra endomorphism homomorphisms on Grothendieck local cohomology over Noetherian rings.
- `DifferentialOperator.exists_lsmulEndSubalgebra_mem_annihilator_of_ne_zero`, `DifferentialOperator.exists_lsmul_mem_annihilator_of_ne_zero`, `DifferentialOperator.annihilator_derivationMulSubalgebra_polynomial_eq_bot`, `DifferentialOperator.annihilator_derivationMulSubalgebra_mvPowerSeries_eq_bot`, `localCohomology.nontrivial_one_span_singleton_of_isSMulRegular`: order-filtration annihilator reduction, faithfulness, and principal witnesses over `ℚ[X]` and `ℚ⟦X⟧`.

**Sources**: [Lyubeznik 1993](https://doi.org/10.1007/bf01244301), *Finiteness properties of local cohomology modules (an application of D-modules to commutative algebra)*; [Iyengar, Leuschke, Leykin et al. 2007](https://doi.org/10.1090/gsm/087), *Twenty-Four Hours of Local Cohomology*


### Faithfully Flat Annihilator Contraction and Flat Base Change for Local Cohomology

`PaperLib.RingTheory.LocalCohomology.FlatBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalCohomology/FlatBaseChange.lean) · 27 public theorems · 14 definitions · 964 lines

Establishes faithfully flat annihilator contraction for arbitrary modules without finite generation hypotheses, constructs the degreewise and cochain-complex base change isomorphisms for ordered algebraic Čech complexes over arbitrary commutative algebras, proves flat and faithfully flat base change for Čech cohomology and local cohomology over Noetherian commutative rings, deduces linear invariance and annihilator preservation of local cohomology under ring equivalences, and provides arithmetic witnesses along `ℤ → ℚ`, `ℤ → ℤ[X]`, and `ℤ → ℤ₂` on `H^1_{(2)}(ℤ)`.

**Main declarations**

- `Module.FaithfullyFlat.annihilator_tensorProduct_right`, `Module.FaithfullyFlat.annihilator_tensorProduct_left`, `Module.FaithfullyFlat.comap_annihilator_tensorProduct`, `Module.FaithfullyFlat.annihilator_eq_bot_of_tensorProduct`: annihilator invariance and contraction along faithfully flat tensor products for arbitrary modules.
- `localCohomology.cechProd_comp_algebraMap`, `localCohomology.cechLocalizedBaseChangeEquiv`, `localCohomology.cechCochainBaseChangeLinearEquiv`, `localCohomology.cechComplexBaseChangeObjIso`, `localCohomology.cechComplexBaseChangeObjIso_hom_naturality`, `localCohomology.cechComplexBaseChangeNatIso`, `localCohomology.cechFlatBaseChangeNatIso`, `localCohomology.cechFlatBaseChangeLinearEquiv`: Čech complex and flat cohomology base change.
- `localCohomology.flatBaseChangeNatIso`, `localCohomology.flatBaseChangeLinearEquiv`, `localCohomology.flatBaseChangeSelfLinearEquiv`, `localCohomology.nontrivial_map_of_faithfullyFlat`, `localCohomology.subsingleton_map_of_faithfullyFlat`, `localCohomology.nontrivial_self_map_iff`, `localCohomology.comap_annihilator_localCohomology_map`, `localCohomology.comap_annihilator_localCohomology_self`, `localCohomology.annihilator_self_eq_bot_of_map`: flat and faithfully flat local cohomology base change over Noetherian commutative rings.
- `localCohomology.ringEquivSelfLinearEquiv`, `localCohomology.ringEquivComapSelfLinearEquiv`, `localCohomology.nontrivial_map_self_iff_of_ringEquiv`, `localCohomology.nontrivial_self_iff_of_ringEquiv`, `localCohomology.comap_annihilator_map_self_of_ringEquiv`, `localCohomology.annihilator_map_self_eq_bot_iff_of_ringEquiv`, `localCohomology.annihilator_self_eq_bot_iff_of_ringEquiv`: invariance under ring equivalences.
- `localCohomology.annihilator_one_span_two_int`, `localCohomology.subsingleton_rat_tensor_one_span_two_int`, `localCohomology.nontrivial_one_map_span_two_polynomial_int`, `localCohomology.nontrivial_one_map_span_two_adicCompletion_int`, `localCohomology.nontrivial_adicCompletion_tensor_one_span_two_int`: arithmetic witnesses on `H^1_{(2)}(ℤ)` along `ℤ → ℚ`, `ℤ → ℤ[X]`, and `ℤ → ℤ₂`.

**Sources**: Brodmann & Sharp 2013, *Local cohomology*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Iyengar, Leuschke, Leykin et al. 2007](https://doi.org/10.1090/gsm/087), *Twenty-Four Hours of Local Cohomology*


### The Ideal Transform Functor

`PaperLib.RingTheory.LocalCohomology.IdealTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalCohomology/IdealTransform.lean) · 56 public theorems · 17 definitions · 932 lines

Develops the ideal transform functor `D_J(M) = lim_{n ∈ ℕ} Hom_R(J^n, M)` over an arbitrary commutative ring `R` and ideal `J : Ideal R`: direct-limit API, functoriality and left exactness (`PreservesFiniteLimits`), the canonical map `τ_M : M → D_J(M)` and natural exact sequence `0 → Γ_J(M) → M → D_J(M) → H^1_J(M) → 0`, the localization isomorphism `M_x ≃ₗ[R] (D_J(M))_x` for `x ∈ J`, the principal nonzerodivisor equivalence `D_{(x)}(M) ≃ₗ[R] M_x`, and `ℤ`-witnesses.

**Main declarations**

- `Ideal.idealTransform`, `Ideal.idealTransform.of`, `Ideal.idealTransform.of_comp_inclusion`, `Ideal.idealTransform.exists_of`, `Ideal.idealTransform.of_eq_zero_iff`, `Ideal.idealTransform.of_eq_of_iff`, `Ideal.idealTransform.induction_on`, `Ideal.idealTransform.lift`, `Ideal.idealTransform.hom_ext`
- `Ideal.idealTransform.map`, `Ideal.idealTransform.map_injective`, `Ideal.idealTransform.exact_map`, `Ideal.idealTransformFunctor`, `Ideal.instAdditiveIdealTransformFunctor`, `Ideal.instLinearIdealTransformFunctor`, `Ideal.instPreservesFiniteLimitsIdealTransformFunctor`
- `Ideal.idealTransform.toIdealTransform`, `Ideal.idealTransform.ker_toIdealTransform`, `Ideal.idealTransform.surjective_toIdealTransform_of_injective`, `Ideal.idealTransform.toLocalCohomologyOne`, `Ideal.idealTransform.toLocalCohomologyOne_eq_δ`, `Ideal.idealTransform.toLocalCohomologyOne_naturality`, `Ideal.idealTransform.toLocalCohomologyOneNatTrans`, `Ideal.idealTransform.toLocalCohomologyOne_surjective`, `Ideal.idealTransform.ker_toLocalCohomologyOne`, `Ideal.idealTransform.exact_toIdealTransform_toLocalCohomologyOne`, `Ideal.idealTransform.cokerToIdealTransformEquivLocalCohomologyOne`, `Ideal.idealTransform.toIdealTransform_bijective_iff`
- `Ideal.idealTransform.smul_pow_of_eq_toIdealTransform`, `Ideal.idealTransform.localizedToIdealTransform_bijective`, `Ideal.idealTransform.localizedEquivLocalizedIdealTransform`, `Ideal.idealTransform.isLocalizedModule_away_span_singleton`, `Ideal.idealTransform.spanSingletonEquivLocalizedAway`
- `Ideal.idealTransform.spanTwoIntEquivLocalized`, `Ideal.idealTransform.nontrivial_span_two_int`, `Ideal.idealTransform.injective_toIdealTransform_span_two_int`, `Ideal.idealTransform.not_surjective_toIdealTransform_span_two_int`, `Ideal.idealTransform.subsingleton_span_two_quotient_four_int`

**Sources**: Brodmann & Sharp 2013, *Local cohomology*


### Artinianness, Grothendieck Nonvanishing, and Dimension-≤-1 Characterization of Local Cohomology

`PaperLib.RingTheory.LocalCohomology.Nonvanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalCohomology/Nonvanishing.lean) · 11 public theorems · 4 definitions · 998 lines

Over a commutative Noetherian local ring `(B, 𝔪)` and a finitely generated `B`-module `M`, this module proves:

1. **Artinianness of local cohomology**: every local cohomology module `H^i_𝔪(M)` is Artinian (`localCohomology.isArtinian_localCohomology_maximalIdeal`), constructed by inductively resolving `M` via injective envelopes, bounding the socle of `𝔪.powerTorsion E^n` via `Ext^n_B(k, M)`, embedding `𝔪.powerTorsion E^n` into a finite power of the residue-field injective hull `E(k)`, and computing `H^i_𝔪(M)` from the acyclic resolution `E^•`.
2. **Low-dimensional Grothendieck nonvanishing**: `H^d_𝔪(M)` is nontrivial when `Module.supportDim B M = d` for `d ∈ {0, 1, 2}` (`localCohomology.nontrivial_localCohomology_zero_of_supportDim_eq_zero`, `localCohomology.nontrivial_localCohomology_one_of_supportDim_eq_one`, `localCohomology.nontrivial_localCohomology_two_of_supportDim_eq_two`), together with the regular-element dimension descent lemma (`Module.supportDim_quotSMulTop_eq_sub_one`).
3. **Dimension-≤-1 cohomological characterization**: if `H^i_𝔪(M) = 0` for all `i > 1`, then `Module.supportDim B M ≤ 1` (`Module.supportDim_le_one_of_forall_gt_one_isZero`), and specializing to `M = B` yields `ringKrullDim B ≤ 1` (`IsLocalRing.ringKrullDim_le_one_of_forall_gt_one_isZero`).
4. **Concrete nontrivial witnesses**: `ZMod 4` and `ℤ ⧸ (4)` in dimension `0`, `ℤ_{(2)}` in dimension `1`, and `MvPowerSeries (Fin 2) ℚ` in dimension `2`.

**Main declarations**

- `localCohomology.isArtinian_localCohomology_maximalIdeal`
- `Module.supportDim_quotSMulTop_eq_sub_one`
- `localCohomology.nontrivial_localCohomology_zero_of_supportDim_eq_zero`
- `localCohomology.nontrivial_localCohomology_one_of_supportDim_eq_one`
- `localCohomology.nontrivial_localCohomology_two_of_supportDim_eq_two`
- `Module.supportDim_le_one_of_forall_gt_one_isZero`
- `IsLocalRing.ringKrullDim_le_one_of_forall_gt_one_isZero`
- `localCohomology.localCohomology_witness_zmod_four`, `localCohomology.localCohomology_witness_quotient_four_int`, `localCohomology.localCohomology_witness_localization_two_int`, `localCohomology.localCohomology_witness_mvPowerSeries_fin_two_rat`

**Sources**: Brodmann & Sharp 2013, *Local cohomology*; [Grothendieck 1967](https://doi.org/10.1007/bfb0073971), *Local Cohomology*; [Iyengar, Leuschke, Leykin et al. 2007](https://doi.org/10.1090/gsm/087), *Twenty-Four Hours of Local Cohomology*


### Principal Local Cohomology and Bounded Power Torsion

`PaperLib.RingTheory.LocalCohomology.Principal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalCohomology/Principal.lean) · 55 public theorems · 31 definitions · 979 lines

Compares `localCohomology (Ideal.span {f})` with away localization `LocalizedModule (Submonoid.powers f) M` via `Module.HasBoundedPowTorsion`.

**Main declarations**

- `Module.HasBoundedPowTorsion`, `Module.hasBoundedPowTorsion_iff`, `Module.HasBoundedPowTorsion.of_isSMulRegular`, `Module.HasBoundedPowTorsion.of_isNoetherian`, `Module.HasBoundedPowTorsion.self_of_isNoetherianRing`, `Module.HasBoundedPowTorsion.of_isIdempotentElem`, `Module.HasBoundedPowTorsion.of_isNilpotent`, `Module.HasBoundedPowTorsion.of_isUnit`, `Module.not_hasBoundedPowTorsion_directSum_two_pow_int`
- `Ideal.powerTorsion_span_singleton_eq_ker_away`, `localCohomology.principalZeroEquivKerAway`, `localCohomology.principalPowProjectiveResolution`, `localCohomology.principalOneToCokerAway`, `localCohomology.principalOneToCokerAway_injective`, `localCohomology.principalOneEquivCokerAway`, `localCohomology.isZero_principal_add_two`
- `localCohomology.principalZeroToMod_injective`, `localCohomology.exact_principalZeroToMod_mkLinearMap`, `localCohomology.exact_mkLinearMap_toPrincipalOne`, `localCohomology.toPrincipalOne_surjective`, `localCohomology.principalOneEquivCokerAwayOfIsSMulRegular`, `localCohomology.principalOneEquivCokerAwayOfIsNoetherianRing`, `localCohomology.bijective_mkLinearMap_powers_tfae`, `localCohomology.isZero_zero_span_two_int`, `localCohomology.spanTwoOneEquivCokerAwayInt`, `localCohomology.nontrivial_cokerAway_two_int`, `localCohomology.isZero_add_two_span_two_int`

**Sources**: Brodmann & Sharp 2013, *Local cohomology*; [Schenzel & Simon 2018](https://doi.org/10.1007/978-3-319-96517-8), *Completion, Čech and Local Homology and Cohomology*


### Right-Derived Torsion Cohomology, Acyclic Resolutions, and Torsion Quotients

`PaperLib.RingTheory.LocalCohomology.RightDerived` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalCohomology/RightDerived.lean) · 27 public theorems · 13 definitions · 942 lines

Develops finite-limit preservation for `Ideal.powerTorsionFunctor`, boundary/localization vanishing and prime support of `localCohomology`, the `AdicCompletion I R`-module structure on `H^i_I(M)`, acyclic cochain resolution computation and `localCohomology I i ≅ I.powerTorsionFunctor.rightDerived i` over arbitrary `[CommRing R]`, and Noetherian torsion vanishing together with `H^{i+1}_I(M) ≅ H^{i+1}_I(M ⧸ Γ_I(M))`.

**Main declarations**

- `Ideal.powerTorsion_eq_primaryComponent`, `Ideal.instPreservesFiniteLimitsPowerTorsionFunctor`
- `localCohomology.isZero_top`, `localCohomology.zeroIsoIdOfBot`, `localCohomology.isZero_bot_succ`, `localCohomology.isZero_of_bijective_smul`, `localCohomology.support_obj_subset_zeroLocus`, `localCohomology.instModuleAdicCompletionObj`, `localCohomology.adicCompletion_smul_eq`
- `CochainComplex.isoHomologyOfAcyclicResolution`, `CochainComplex.isoLocalCohomologyOfResolution`, `CategoryTheory.InjectiveResolution.isoLocalCohomologyObj`, `localCohomology.isZero_succ_of_injective`, `localCohomology.isoRightDerivedPowerTorsion`
- `localCohomology.isZero_succ_of_powerTorsion_eq_top`, `localCohomology.quotientPowerTorsionIsoSucc`, `localCohomology.quotientPowerTorsionSuccLinearEquiv`, `localCohomology.isZero_succ_of_le_jacobson_of_isArtinianRing`

**Sources**: Brodmann & Sharp 2013, *Local cohomology*; [Grothendieck 1967](https://doi.org/10.1007/bfb0073971), *Local Cohomology*


