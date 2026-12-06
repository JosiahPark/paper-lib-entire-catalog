# Regular Local Ring

Area `PaperLib.RingTheory.RegularLocalRing` of DeepMind's PaperLib: 21 modules, 458 public theorems, 50 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AzumayaGlobalDimension` | 32 | Global Dimension of Azumaya Algebras |
| `CentralLocalization` | 25 | Central Scalar Extension and Maximal-Spectrum Localization of Global Dimension |
| `CohenStructureTheorem` | 10 | Cohen's Structure Theorem for Complete and Artinian Local Rings |
| `CotangentInjectivity` | 6 | Cotangent Injectivity Criteria for Regular Local Rings and Smooth Algebras |
| `EquicharCohen` | 8 | Equicharacteristic Regular Local Cohen Structure Theorem |
| `EtaleLocalization` | 17 | Regularity and Krull Dimension for Prime Localizations of Étale Algebras |
| `Hypersurface` | 32 | Local Hypersurface Rings, Minimal-Prime Quotients, and Maximal-Ideal Depth |
| `MinimalPresentation` | 6 | Minimal Presentations of Quotients of Regular Local Rings |
| `MultiplicityOne/Basic` | 18 | Power-Sum Elimination, Multiplicity-One Ideals, and Base-Change Descent |
| `MultiplicityOne/JacobianCriterion` | 53 | Jacobian Criterion for Multiplicity-One Ideals and Regularity Descent |
| `ParameterQuotient` | 12 | Quotients of Regular Local Rings by Regular Systems of Parameters |
| `PlaneHypersurface` | 11 | Plane Hypersurface Formal Power Series Rings and Tangent-Cone Graded Rings |
| `PowerSeries` | 37 | Regularity, Krull Dimension, and Unique Factorization for Formal Power Series |
| `PowerTor` | 12 | Residue-Field `Tor₁` Bounds and Maximal-Ideal Powers over Regular Local Rings |
| `SerreIntersection` | 34 | Catenary Complementarity and Serre's Intersection Inequality |
| `SingularLocus` | 47 | Singular and Regular Loci and Local-to-Global Commutative Global Dimension |
| `SmallColength` | 20 | Small-Colength Ideals in Local Rings and Regular Local Rings |
| `Syzygy` | 23 | Syzygies, Ambient Serre Conditions, and Freeness over Regular Local Rings |
| `UniqueFactorization` | 17 | Auslander–Buchsbaum Unique Factorization for Regular Local Rings |
| `UnramifiedMixedChar` | 14 | Unramified Regular Local Rings of Mixed Characteristic |
| `Valabrega` | 24 | Valabrega's Criterion and Formal Bertini-Type Derivative Pencils |

### Global Dimension of Azumaya Algebras

`PaperLib.RingTheory.RegularLocalRing.AzumayaGlobalDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/AzumayaGlobalDimension.lean) · 32 public theorems · 6 definitions · 571 lines

This module establishes scalar restriction and scalar extension inequalities for projective dimension over projective algebras, trace-one linear functionals, central base change and separability-element splittings for Azumaya algebras (`IsAzumaya`), the Auslander–Goldman global dimension theorem identifying `TauCeti.globalDimension` of any Azumaya algebra with that of its central base ring, singular-locus and regular-ring corollaries, and concrete `2 × 2` matrix Azumaya witnesses over `Polynomial ℚ` and `ZMod 4`.

**Main declarations**

- `Module.Projective.restrictScalars_of_projective`, `ModuleCat.projectiveDimension_restrictScalars_le_of_projective`, `ModuleCat.projectiveDimension_lTensor_le_of_projective`, `Module.exists_sum_dual_apply_eq_one`
- `IsAzumaya.mulLeftRightEquiv`, `IsAzumaya.linearForm`, `IsAzumaya.baseChange`, `IsAzumaya.separabilityElement`, `TensorProduct.AlgebraTensorModule.lsmul`, `IsAzumaya.envelopingTensorAction`, `IsAzumaya.lsmulSection`, `IsAzumaya.exists_split_lTensor_action`
- `IsAzumaya.globalDimension_eq`, `IsAzumaya.globalDimension_localization_atPrime_eq`, `IsAzumaya.mem_singularLocus_iff_globalDimension_eq_top`, `IsAzumaya.singularLocus_eq_empty_of_globalDimension_lt_top`, `IsAzumaya.globalDimension_lt_top_iff_singularLocus_eq_empty`, `IsAzumaya.globalDimension_eq_ringKrullDim`
- `Matrix.globalDimension_fin_two_polynomial_rat`, `exists_nontrivial_azumaya_globalDimension_eq_one`, `Matrix.globalDimension_fin_two_zmod_four`, `exists_nontrivial_azumaya_globalDimension_eq_top`

**Literature-linked results**

- *theorem, exact match* — Auslander–Goldman theorem: for any Azumaya algebra B over a commutative ring A, B is separable projective over B ⊗_A Bᵐᵒᵖ and gl.dim(B) = gl.dim(A) (4 declarations; Auslander & Goldman 1960)
- *theorem, close match* — Global dimension of Azumaya algebras over Noetherian regular rings equals the Krull dimension of the center (2 declarations; Auslander & Goldman 1960)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer Group of a Commutative Ring*; [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0117252-7), *Maximal Orders*


### Central Scalar Extension and Maximal-Spectrum Localization of Global Dimension

`PaperLib.RingTheory.RegularLocalRing.CentralLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/CentralLocalization.lean) · 25 public theorems · 8 definitions · 888 lines

This module develops functorial central scalar extension of left modules over algebras along commutative base-ring morphisms, commutation with finitely supported direct sums, preservation of projectivity and flat projective-dimension bounds (`CategoryTheory.projectiveDimension`), central localization of cyclic quotients, local-to-global descent of projectivity, projective dimension, and left global dimension (`TauCeti.globalDimension`) over the maximal spectrum of a commutative Noetherian base ring, and module compatibility witnesses for `PaperLib.Algebra.TensorProduct.IsCompatibleBaseChangeModule`.

**Main definitions**

- `PaperLib.TensorProduct.AlgebraTensorModule.baseChangeSMul`, `PaperLib.TensorProduct.AlgebraTensorModule.instModuleBaseChange`: central scalar action of `S ⊗[C] R` on `S ⊗[C] M` along a commutative `C`-algebra `S`.
- `PaperLib.Algebra.TensorProduct.IsCompatibleBaseChangeModule`: compatibility typeclass for `(S ⊗[C] R)`-module structures on `S ⊗[C] M`.
- `PaperLib.LinearMap.algebraBaseChange`, `PaperLib.Finsupp.algebraBaseChangeLinearEquiv`: functorial central scalar extension of left `R`-linear maps and commutation with finitely supported direct sums.
- `PaperLib.Algebra.localizationTensorQuotientToLinearMap`, `PaperLib.Algebra.localizationTensorQuotientLinearEquiv`: canonical isomorphism identifying `Localization T ⊗[C] (R ⧸ I)` with `(Localization T ⊗[C] R) ⧸ J` for any left ideal `J` and its contraction `I`.

**Main results**

- `PaperLib.Module.Projective.algebraBaseChange`, `PaperLib.ModuleCat.hasProjectiveDimensionLE_algebraBaseChange_of_flat`, `PaperLib.ModuleCat.projectiveDimension_algebraBaseChange_le_of_flat`: preservation of projectivity and flat projective-dimension upper bounds under central base change.
- `PaperLib.Localization.exists_mk'_one_tmul`, `PaperLib.Algebra.globalDimension_localization_tensor_le`: single-denominator representation in `Localization T ⊗[C] N` and non-increase of `TauCeti.globalDimension` under central localization.
- `PaperLib.Module.projective_iff_forall_maximalSpectrum_baseChange`, `PaperLib.ModuleCat.hasProjectiveDimensionLE_iff_forall_maximalSpectrum_baseChange`, `PaperLib.ModuleCat.projectiveDimension_eq_iSup_maximalSpectrum_baseChange`, `PaperLib.Algebra.globalDimension_eq_iSup_maximalSpectrum`: maximal-spectrum local-to-global descent of projectivity, projective dimension, and left global dimension for module-finite algebras over commutative Noetherian rings.
- `PaperLib.Algebra.TensorProduct.exists_nontrivial_isCompatibleBaseChangeModule`, `PaperLib.Algebra.TensorProduct.exists_nontrivial_not_isCompatibleBaseChangeModule`: positive and negative compatibility witnesses for `PaperLib.Algebra.TensorProduct.IsCompatibleBaseChangeModule`.

**Sources**: Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Cohen's Structure Theorem for Complete and Artinian Local Rings

`PaperLib.RingTheory.RegularLocalRing.CohenStructureTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/CohenStructureTheorem.lean) · 10 public theorems · 0 definitions · 696 lines

This module proves **Cohen's Structure Theorem** under standard Lean axioms across all characteristics (equal characteristic `0`, equal characteristic `p > 0`, and mixed characteristic `(0, p)`):

1. **Square-zero lifting from a Cohen ring**: `WittVector.exists_ringHom_cohenSubring_of_isAdicComplete`. Using a `p`-basis `B` of the residue field `k = ResidueField R` (`Field.exists_isPBasis`), the Witt Cohen subring `C = WittVector.cohenSubring p B` (`CharZero C`, `IsDiscreteValuationRing C`, `C ⧸ (p) ≃+* k`) lifts along every square-zero extension `π : A' →+* A` annihilated by `p`, via constructing a `k^p`-linear section of `qbar : (C ×_A A') ⧸ (p) →+* k` on the `p`-basis `B`. Passing to the inverse limit along `R ⧸ 𝔪^(n+1)` yields a lifted coefficient homomorphism `σ : C →+* R` modulo `maximalIdeal R`.
2. **Cohen's Structure Theorem**: `IsLocalRing.exists_surjective_isRegularLocalRing_of_isAdicComplete` and `IsLocalRing.exists_isRegularLocalRing_ringEquiv_of_isAdicComplete`. Every commutative local ring `(R : Type u, 𝔪)` that is `𝔪`-adically complete with finitely generated maximal ideal admits a regular local ring `T : Type u` and a surjective local ring homomorphism `π : T →+* R` (equivalently `R ≃+* T ⧸ b`) satisfying `ker π ≤ maximalIdeal T ^ 2` and `(maximalIdeal T).spanFinrank = (maximalIdeal R).spanFinrank`. In residue characteristic `0` this applies `TauCeti.exists_residueFieldSection` over `ℚ` and `MvPowerSeries`; in prime residue characteristic `p > 0` it applies `WittVector.exists_ringHom_cohenSubring_of_isAdicComplete` over `C = WittVector.cohenSubring p B`, `MvPowerSeries.isRegularLocalRing_of_finite`, and `IsRegularLocalRing.exists_minimalPresentation_of_surjective`.
3. **Artinian specialization and domain-authentic sharpness witnesses**:
- `IsLocalRing.exists_surjective_isRegularLocalRing_of_isArtinianRing` and `IsLocalRing.exists_isRegularLocalRing_ringEquiv_of_isArtinianRing`: unconditional regular-local-ring presentations for every commutative Artinian local ring.
- `IsLocalRing.cohenStructure_zmod_nine_witness`: positive mixed-characteristic witness on `ZMod (3 ^ 2)` (`Nontrivial`, admitting no field-algebra structure `[Field k] [Algebra k _]`, yet unconditionally presented by a regular local ring `T` with `ker π ≤ 𝔪_T ^ 2`).
- `IsLocalRing.not_exists_ringHom_cohenSubring_localization_int_three` and `IsLocalRing.not_exists_surjective_isLocalRing_prod_rat`: sharpness witnesses showing that completeness cannot be dropped for Cohen-ring lifting (`ℤ_{(3)}` is countable while the Cohen ring has cardinality `3 ^ ℵ₀`), and locality cannot be dropped for Cohen presentations (`ℚ × ℚ` is Artinian but admits no surjection from any local ring).

**Main declarations**

- `WittVector.cohenSubring_lift_sqZero`
- `WittVector.cohenSubring_lift_of_ker_sq_eq_bot`
- `WittVector.exists_ringHom_cohenSubring_of_isAdicComplete`
- `IsLocalRing.exists_surjective_isRegularLocalRing_of_isAdicComplete`
- `IsLocalRing.exists_isRegularLocalRing_ringEquiv_of_isAdicComplete`
- `IsLocalRing.exists_surjective_isRegularLocalRing_of_isArtinianRing`
- `IsLocalRing.exists_isRegularLocalRing_ringEquiv_of_isArtinianRing`
- `IsLocalRing.cohenStructure_zmod_nine_witness`
- `IsLocalRing.not_exists_ringHom_cohenSubring_localization_int_three`
- `IsLocalRing.not_exists_surjective_isLocalRing_prod_rat`

**Literature-linked results**

- *theorem, exact match* — Cohen's structure theorem: every complete Noetherian local ring (and hence every commutative Artinian local ring) is a quotient of a complete regular local ring W(k)[[X₁,…,X_n]] or k[[X₁,…,X_n]] (5 declarations; Cohen 1946)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Cohen 1946](https://doi.org/10.1090/s0002-9947-1946-0016094-3), *On the Structure and Ideal Theory of Complete Local Rings*


### Cotangent Injectivity Criteria for Regular Local Rings and Smooth Algebras

`PaperLib.RingTheory.RegularLocalRing.CotangentInjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/CotangentInjectivity.lean) · 6 public theorems · 1 definitions · 569 lines

This module establishes injectivity criteria for local ring homomorphisms between regular local rings and for homomorphisms of smooth algebras from cotangent injectivity or derivation pullback surjectivity at a rational point, proved under standard Lean axioms:

1. **Cotangent injectivity for regular local rings**: for a local ring homomorphism `f : R →+* S` between regular local rings with surjective residue field map `IsLocalRing.ResidueField.map f`, if `f` reflects membership in the square of the maximal ideal (equivalently, the induced map `Ideal.mapCotangent` on Zariski cotangent spaces is injective), then `f` is injective. The proof proceeds by induction on the embedding dimension `(IsLocalRing.maximalIdeal R).spanFinrank`, passing to regular quotients modulo a parameter and applying Krull's intersection theorem.
2. **Smooth algebra injectivity from rational-point cotangent or derivation surjectivity**: for a `k`-algebra homomorphism `f : A →ₐ[k] C` between smooth `k`-algebras with `A` an integral domain and a `k`-rational point `p : C →ₐ[k] k`, surjectivity of derivation pullback at `p` (or reflection of `(ker p) ^ 2` into `(ker (p.comp f)) ^ 2`) implies injectivity of `f`.

**Main results**

- `PaperLib.RingTheory.RegularLocalRing.mapCotangent_injective_iff`
- `PaperLib.RingTheory.RegularLocalRing.injective_of_preimage_maximalIdeal_sq`
- `PaperLib.RingTheory.RegularLocalRing.injective_of_cotangent_injective`
- `PaperLib.RingTheory.RegularLocalRing.injective_of_preimage_ker_sq_of_smooth`
- `PaperLib.RingTheory.RegularLocalRing.injective_of_surjective_derivation_of_smooth`
- `PaperLib.RingTheory.RegularLocalRing.injective_of_surjective_derivationComp_of_smooth`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*


### Equicharacteristic Regular Local Cohen Structure Theorem

`PaperLib.RingTheory.RegularLocalRing.EquicharCohen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/EquicharCohen.lean) · 8 public theorems · 0 definitions · 288 lines

This module proves the **equicharacteristic Cohen Structure Theorem for complete regular local rings**, together with its `k`-algebra refinements over formally smooth, perfect, and characteristic-zero coefficient fields:

1. **Injectivity from Krull dimension and equicharacteristic regular isomorphism**:
- `IsRegularLocalRing.bijective_of_surjective_mvPowerSeries_residueField`: any surjective ring homomorphism from `MvPowerSeries (Fin (maximalIdeal R).spanFinrank) (ResidueField R)` onto a regular local ring `R` is bijective, since both source and target are integral domains of equal finite Krull dimension `(maximalIdeal R).spanFinrank`.
- `IsRegularLocalRing.exists_ringEquiv_mvPowerSeries_residueField` and `IsRegularLocalRing.nonempty_ringEquiv_mvPowerSeries_residueField`: every regular local ring `R` that is `maximalIdeal R`-adically complete and contains a field `k` admits a coefficient field `s : ResidueField R →+* R` and a local ring isomorphism `MvPowerSeries (Fin (maximalIdeal R).spanFinrank) (ResidueField R) ≃+* R` extending `s` on constants and mapping the coordinate indeterminates to a minimal generating set of `maximalIdeal R`.
2. **`k`-algebra refinements for formally smooth, perfect, and characteristic-zero bases**:
- `IsRegularLocalRing.exists_algEquiv_mvPowerSeries_residueField_of_formallySmooth` and `IsRegularLocalRing.nonempty_algEquiv_mvPowerSeries_residueField_of_formallySmooth`: when `ResidueField R` is formally smooth over `k`, `TauCeti.residueFieldSection k R` upgrades the presentation to a `k`-algebra isomorphism `≃ₐ[k] R`.
- `IsRegularLocalRing.exists_algEquiv_mvPowerSeries_residueField_of_perfectField`, `IsRegularLocalRing.exists_algEquiv_mvPowerSeries_residueField_of_charZero`, and `IsRegularLocalRing.nonempty_algEquiv_mvPowerSeries_residueField_of_charZero`: unconditional `k`-algebra isomorphisms whenever `k` is perfect (in particular, of characteristic zero).

**Main results**

- `IsRegularLocalRing.bijective_of_surjective_mvPowerSeries_residueField`
- `IsRegularLocalRing.exists_ringEquiv_mvPowerSeries_residueField`
- `IsRegularLocalRing.nonempty_ringEquiv_mvPowerSeries_residueField`
- `IsRegularLocalRing.exists_algEquiv_mvPowerSeries_residueField_of_formallySmooth`
- `IsRegularLocalRing.nonempty_algEquiv_mvPowerSeries_residueField_of_formallySmooth`
- `IsRegularLocalRing.exists_algEquiv_mvPowerSeries_residueField_of_perfectField`
- `IsRegularLocalRing.exists_algEquiv_mvPowerSeries_residueField_of_charZero`
- `IsRegularLocalRing.nonempty_algEquiv_mvPowerSeries_residueField_of_charZero`

**Literature-linked results**

- *theorem, exact match* — Equicharacteristic Cohen structure theorem: every complete equicharacteristic regular local ring (R, 𝔪, k) is isomorphic to k[[X₁,…,X_d]] (as a ring unconditionally, and as an R₀-algebra when k/R₀ is formally smooth, e.g. perfect or char 0) (5 declarations; Cohen 1946)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Cohen 1946](https://doi.org/10.1090/s0002-9947-1946-0016094-3), *On the Structure and Ideal Theory of Complete Local Rings*


### Regularity and Krull Dimension for Prime Localizations of Étale Algebras

`PaperLib.RingTheory.RegularLocalRing.EtaleLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/EtaleLocalization.lean) · 17 public theorems · 0 definitions · 502 lines

This module establishes local homomorphism properties, maximal-ideal extension, regularity ascent and descent, and Krull-dimension and prime-height permanence for prime localizations of flat, formally unramified algebras essentially of finite type—and in particular étale algebras—over Noetherian and regular local rings (Matsumura, *Commutative Ring Theory*, §§15, 23; Stacks Project, Tags 00OF, 00P0, 033C). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- In `namespace PaperLib.RingTheory.RegularLocalRing`:
- `isLocalHom_localization_atPrime_of_comap_eq`: if `M` contracts to `maximalIdeal R`, then `R → Localization.AtPrime M` is a local homomorphism.
- `map_comap_localization_atPrime_eq_maximalIdeal_of_formallyUnramified` and `map_maximalIdeal_localization_atPrime_of_formallyUnramified`: for a formally unramified `R`-algebra `E` essentially of finite type, the contraction of `M` (and `maximalIdeal R` when they coincide) generates `maximalIdeal (Localization.AtPrime M)`.
- `isRegularLocalRing_localization_atPrime_iff_of_flat_of_formallyUnramified`, `isRegularLocalRing_localization_atPrime_of_flat_of_formallyUnramified`, and `isRegularRing_of_flat_of_formallyUnramified`: regularity ascent and descent at prime localizations and global regularity.
- `ringKrullDim_localization_atPrime_eq_comap_of_flat_of_formallyUnramified`, `height_eq_comap_height_of_flat_of_formallyUnramified`, and `ringKrullDim_localization_atPrime_of_flat_of_formallyUnramified`: Krull-dimension and prime-height permanence.
- `map_maximalIdeal_localization_atPrime_of_etale`, `isRegularLocalRing_localization_atPrime_iff_of_etale`, `isRegularLocalRing_localization_atPrime_of_etale`, `isRegularRing_of_etale`, `ringKrullDim_localization_atPrime_eq_comap_of_etale`, `height_eq_comap_height_of_etale`, `ringKrullDim_localization_atPrime_of_etale`, and `isLocalHom_and_isRegularLocalRing_and_dim_of_etale_atPrime`: specializations to étale `R`-algebras `[Algebra.Etale R E]`.

**Literature-linked results**

- *theorem, exact match* — Flat local dimension formula, maximal-ideal extension under unramifiedness, and regularity ascent and descent for prime localizations of flat formally unramified and étale algebras. (17 declarations; Matsumura 1987)
- *theorem, close match* — Étale morphisms preserve regularity and local Krull dimension at prime localizations. (4 declarations; Grothendieck & Dieudonné 1967)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*


### Local Hypersurface Rings, Minimal-Prime Quotients, and Maximal-Ideal Depth

`PaperLib.RingTheory.RegularLocalRing.Hypersurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/Hypersurface.lean) · 32 public theorems · 0 definitions · 727 lines

This module develops the commutative-algebraic and homological structure of local hypersurface rings $S / (f)$ over a regular local ring $S$ (and more generally any commutative local ring $R$ receiving a surjective ring homomorphism $\varphi : S \twoheadrightarrow R$ with principal kernel $\ker(\varphi) = (f)$), maximal Cohen–Macaulayness of their minimal-prime quotients $R / \mathfrak{p}$ in arbitrary Krull dimension via Auslander–Buchsbaum unique factorization, and the exact depth of the maximal ideal in positive-depth local rings:

1. **Localness and Cohen–Macaulayness of principal quotients**: `IsLocalRing.isLocalRing_quotient_span_singleton_iff` characterizes when $S / (f)$ is local over any commutative local ring $S$, and `IsRegularLocalRing.isCohenMacaulay_self_quotient_span_singleton`, `IsRegularLocalRing.isCohenMacaulay_quotient_span_singleton`, `IsRegularLocalRing.isCohenMacaulay_self_of_surjective_ker_span_singleton`, and `IsRegularLocalRing.isCohenMacaulay_of_surjective_ker_span_singleton` establish both `Module.IsCohenMacaulay` and `TauCeti.Ring.IsCohenMacaulay` for local hypersurface rings.
2. **Minimal-prime quotients over local hypersurface rings**: combining `IsRegularLocalRing.uniqueFactorizationMonoid` with scalar restriction of depth along local surjections, every minimal prime $\mathfrak{p} \in \mathrm{Min}(R)$ of a local hypersurface ring $R$ satisfies $\mathrm{depth}_R(R / \mathfrak{p}) = \dim R = \dim \mathrm{Supp}_R(R / \mathfrak{p})$ and `Module.IsCohenMacaulay R (R ⧸ p)`.
3. **Depth of the maximal ideal in positive-depth local rings**: `IsLocalRing.depth_maximalIdeal_of_one_le_depth` proves $\mathrm{depth}_Q(\mathfrak{m}_Q) = 1$ for any commutative local ring $Q$ (without any Noetherian assumption) satisfying $1 \le \mathrm{depth}_Q(Q)$, with specializations to Cohen–Macaulay and regular local rings of Krull dimension at least $1$ (in particular, dimension $2$).
4. **Nodal formal power series hypersurface witnesses**: concrete positive and negative witnesses on the $2$-dimensional regular local formal power series rings $\mathbb{Q}\llbracket X_0, X_1 \rrbracket$ and $\mathbb{Q}\llbracket X \rrbracket\llbracket Y \rrbracket$ and their nodal quotients $\mathbb{Q}\llbracket X_0, X_1 \rrbracket / (X_0 X_1)$ and $\mathbb{Q}\llbracket X \rrbracket\llbracket Y \rrbracket / (X Y)$.

**Main declarations**

- `IsLocalRing.isLocalRing_quotient_span_singleton_iff`, `IsRegularLocalRing.isCohenMacaulay_self_quotient_span_singleton`, `IsRegularLocalRing.isCohenMacaulay_quotient_span_singleton`, `IsRegularLocalRing.isCohenMacaulay_self_of_surjective_ker_span_singleton`, `IsRegularLocalRing.isCohenMacaulay_of_surjective_ker_span_singleton`
- `IsRegularLocalRing.depth_quotient_minimalPrime_quotient_span_singleton`, `IsRegularLocalRing.supportDim_quotient_minimalPrime_quotient_span_singleton`, `IsRegularLocalRing.isCohenMacaulay_quotient_minimalPrime_quotient_span_singleton`, `IsRegularLocalRing.depth_quotient_minimalPrime_of_surjective_ker_span_singleton`, `IsRegularLocalRing.supportDim_quotient_minimalPrime_of_surjective_ker_span_singleton`, `IsRegularLocalRing.isCohenMacaulay_quotient_minimalPrime_of_surjective_ker_span_singleton`
- `IsLocalRing.depth_maximalIdeal_of_one_le_depth`, `Module.IsCohenMacaulay.depth_maximalIdeal_of_one_le_ringKrullDim`, `TauCeti.Ring.IsCohenMacaulay.depth_maximalIdeal_of_one_le_ringKrullDim`, `TauCeti.Ring.IsCohenMacaulay.depth_maximalIdeal_of_ringKrullDim_eq_two`, `IsRegularLocalRing.depth_maximalIdeal_of_one_le_ringKrullDim`, `IsRegularLocalRing.depth_maximalIdeal_of_ringKrullDim_eq_two`
- `MvPowerSeries.isLocalRing_nodalQuotient_rat`, `MvPowerSeries.not_isLocalRing_quotient_span_one_rat`, `MvPowerSeries.isCohenMacaulay_nodalQuotient_rat`, `MvPowerSeries.ringKrullDim_nodalQuotient_rat`, `MvPowerSeries.nontrivial_branchQuotient_nodal_rat`, `MvPowerSeries.depth_branchQuotient_nodal_rat`, `MvPowerSeries.isCohenMacaulay_branchQuotient_nodal_rat`, `MvPowerSeries.depth_maximalIdeal_fin_two_rat`, `PowerSeries.ringKrullDim_iterated_rat`, `PowerSeries.isLocalRing_nodalQuotient_rat`, `PowerSeries.not_isLocalRing_quotient_span_one_iterated_rat`, `PowerSeries.isCohenMacaulay_nodalQuotient_rat`, `PowerSeries.ringKrullDim_nodalQuotient_rat`, `PowerSeries.nontrivial_branchQuotient_nodal_rat`, `PowerSeries.depth_branchQuotient_nodal_rat`, `PowerSeries.isCohenMacaulay_branchQuotient_nodal_rat`, `PowerSeries.depth_maximalIdeal_iterated_rat`

**Literature-linked results**

- *theorem, exact match* — Cohen–Macaulayness of local hypersurface rings R/(f), dimension/depth equality along minimal prime branches, and depth_R(𝔪) = 1 in positive-dimensional Cohen–Macaulay local rings (6 declarations; Bruns & Herzog 1998)
- *theorem, close match* — Depth-transfer identity depth_R(𝔪) = 1 along 0 → 𝔪 → R → k → 0 when depth(R) ≥ 1 (1 declaration; Auslander & Buchsbaum 1957)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Auslander & Buchsbaum 1957](https://doi.org/10.1090/s0002-9947-1957-0086822-7), *Homological Dimension in Local Rings*


### Minimal Presentations of Quotients of Regular Local Rings

`PaperLib.RingTheory.RegularLocalRing.MinimalPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/MinimalPresentation.lean) · 6 public theorems · 0 definitions · 484 lines

Given a regular local ring $(T, \mathfrak{m}_T)$ and a proper ideal $\mathfrak{b} \subsetneq T$, any generators of $\mathfrak{b}$ whose images in the Zariski cotangent space $\mathfrak{m}_T / \mathfrak{m}_T^2$ are linearly independent over the residue field $\kappa(T)$ can be quotiented out without destroying regularity. Iterating this process until no element of the pushed-forward ideal remains outside $\mathfrak{m}^2$ yields a regular quotient $T / I$ of smaller embedding dimension in which $\mathfrak{b}(T/I) \subseteq \mathfrak{m}_{T/I}^2$.

**Main declarations**

- `IsRegularLocalRing.exists_quotient_le_maximalIdeal_sq`
- `IsRegularLocalRing.exists_minimalPresentation_of_surjective`
- `IsLocalRing.spanFinrank_maximalIdeal_eq_of_surjective_ker_le_sq`
- `IsRegularLocalRing.exists_isRegular_ofFn_maximalIdeal`
- `IsRegularLocalRing.minimalPresentation_iteratedPowerSeries_rat`
- `IsRegularLocalRing.minimalPresentation_iteratedPowerSeries_rat_boundary`

**Literature-linked results**

- *theorem, exact match* — Pruning linear-term generators of ker(S → R) outside 𝔪_S² to obtain a minimal regular local presentation with ker ⊆ 𝔪_S² and edim(S) = edim(R) (4 declarations; Matsumura 1987)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Serre 2000](https://doi.org/10.1007/978-3-662-04203-8), *Local Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Power-Sum Elimination, Multiplicity-One Ideals, and Base-Change Descent

`PaperLib.RingTheory.RegularLocalRing.MultiplicityOne.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/MultiplicityOne/Basic.lean) · 18 public theorems · 5 definitions · 541 lines

This module develops three general algebraic foundations for zero-dimensional polynomial ideals:

1. **Vandermonde / power-sum linear elimination**: over a field `K`, if a finite family of vectors `v : ι → V` and pairwise distinct scalars `α : ι → K` satisfy `∑ i, (α i ^ s) • v i = 0` for all `0 ≤ s ≤ m` with `m < Fintype.card ι`, then every `v i` lies in the `K`-span of any `Fintype.card ι - m - 1` vectors of the family (and hence `Submodule.span K (Set.range v)` equals `Submodule.span K (v '' (S : Set ι))`).
2. **Multiplicity-one polynomial ideals**: an ideal `I : Ideal (MvPolynomial σ k)` over a field `k` satisfies `PaperLib.Ideal.IsMultiplicityOne I` if every prime localization `(MvPolynomial σ k ⧸ I)_P` has `k`-dimension `1`. Every multiplicity-one ideal yields a reduced quotient (and, when Artinian, a commutative semisimple and regular ring).
3. **Base-change descent along field extensions**: for any field extension `k / k₀` and ideal `I₀ : Ideal (MvPolynomial σ k₀)` with extension `I := I₀.map (MvPolynomial.map (algebraMap k₀ k))`, we construct the canonical `k`-algebra isomorphism `k ⊗[k₀] (MvPolynomial σ k₀ ⧸ I₀) ≃ₐ[k] MvPolynomial σ k ⧸ I`, show via a `k₀`-linear retraction `k →ₗ[k₀] k₀` sending `1 ↦ 1` that the induced map `R₀ ⧸ I₀ →ₐ[k₀] R ⧸ I` is injective and reflects ideal extensions `(J.map ι).comap ι = J`, and deduce base-change descent of reducedness (`IsReduced`), Artinianness (`IsArtinianRing`), and Noetherianness.

**Main definitions**

- `PaperLib.Ideal.IsMultiplicityOne`: predicate that every prime localization of `MvPolynomial σ k ⧸ I` has `k`-dimension `1`.
- `PaperLib.MvPolynomial.quotientMapBaseChange`, `PaperLib.MvPolynomial.baseChangeQuotientAlgEquiv`: canonical base-change homomorphism and isomorphism `k ⊗[k₀] (MvPolynomial σ k₀ ⧸ I₀) ≃ₐ[k] MvPolynomial σ k ⧸ I`.

**Main results**

- `PaperLib.Submodule.mem_span_image_of_sum_pow_smul_eq_zero`, `PaperLib.Submodule.span_range_eq_span_image_of_sum_pow_smul_eq_zero`, `PaperLib.Submodule.mem_span_image_of_sum_pow_smul_eq_zero_fin`, `PaperLib.Submodule.span_range_eq_span_image_of_sum_pow_smul_eq_zero_fin`: Vandermonde / power-sum linear elimination over arbitrary finite index types and `Fin r`.
- `PaperLib.Ideal.isMultiplicityOne_def`, `PaperLib.Ideal.isMultiplicityOne_iff`, `PaperLib.Ideal.IsMultiplicityOne.isReduced`, `PaperLib.Ideal.IsMultiplicityOne.isSemisimpleRing_of_isArtinianRing`, `PaperLib.CommRing.isRegularRing_of_isArtinianRing_of_isReduced`: reducedness, semisimplicity, and regularity of reduced Artinian commutative rings.
- `PaperLib.MvPolynomial.quotientMapBaseChange_mk`, `PaperLib.MvPolynomial.baseChangeQuotientAlgEquiv_tmul`, `PaperLib.MvPolynomial.baseChangeQuotientAlgEquiv_symm_mk`, `PaperLib.MvPolynomial.quotientMapBaseChange_injective`, `PaperLib.MvPolynomial.comap_map_quotientMapBaseChange`, `PaperLib.MvPolynomial.isReduced_quotient_of_baseChange`, `PaperLib.MvPolynomial.isReduced_spec_quotient_of_baseChange`, `PaperLib.MvPolynomial.isArtinianRing_quotient_of_baseChange`, `PaperLib.MvPolynomial.isNoetherianRing_quotient_of_baseChange`: faithful ideal contraction and descent of reducedness and zero-dimensionality.

**Sources**: [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Jacobian Criterion for Multiplicity-One Ideals and Regularity Descent

`PaperLib.RingTheory.RegularLocalRing.MultiplicityOne.JacobianCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/MultiplicityOne/JacobianCriterion.lean) · 53 public theorems · 6 definitions · 1,073 lines

Building on `PaperLib.RingTheory.RegularLocalRing.MultiplicityOne.Basic`, `PaperLib.RingTheory.Jacobian.Smoothness`, `PaperLib.RingTheory.Nullstellensatz.Rabinowitsch`, and `PaperLib.AlgebraicGeometry.Singularity.JacobianRegularity`, this module proves the Jacobian criterion for multiplicity-one zero-dimensional ideals, removes the Artinian hypothesis under the global full-rank Jacobian condition, descends Artinianness, reducedness, and scheme regularity from algebraically closed extensions to arbitrary base fields, and supplies concrete positive and negative witnesses over `ℚ` and `ZMod 3`.

**Main definitions**

- `PaperLib.MvPolynomial.pointVanishingIdealResidueFieldAlgEquiv`, `PaperLib.MvPolynomial.localizationQuotientAlgEquivField`, `PaperLib.MvPolynomial.primeSpectrumQuotientEquivAffineZeroLocus`: residue-field, local-ring, and spectrum identifications at full-rank zeros.
- `PaperLib.MvPolynomial.positivePointSystem`, `PaperLib.MvPolynomial.doublePointSystem`: concrete simple-point and double-point systems in two variables.

**Main results**

- **Local Nakayama criterion at a full-rank point**: `PaperLib.MvPolynomial.rank_jacobianMatrixOver_pointVanishingIdeal`, `PaperLib.MvPolynomial.not_hasHigherMultiplicity_of_rank_eq`, `PaperLib.MvPolynomial.pointVanishingIdeal_le_sq_sup_of_rank_eq`, `PaperLib.MvPolynomial.map_span_range_localization_eq_maximalIdeal_of_rank_eq`, `PaperLib.MvPolynomial.finrank_localization_quotient_eq_one_of_rank_eq`, `PaperLib.MvPolynomial.eq_pointVanishingIdeal_of_isPrime_of_le_of_rank_eq`.
- **Converse (multiplicity-one implies full-rank Jacobian)**: `PaperLib.MvPolynomial.map_span_range_localization_eq_maximalIdeal_of_finrank_eq_one`, `PaperLib.MvPolynomial.pointVanishingIdeal_le_sq_sup_of_map_localization_eq_maximalIdeal`, `PaperLib.MvPolynomial.not_hasHigherMultiplicity_of_finrank_eq_one`, `PaperLib.MvPolynomial.rank_jacobiMatrixAt_eq_of_finrank_eq_one`, `PaperLib.MvPolynomial.rank_jacobiMatrixAt_eq_of_isMultiplicityOne`.
- **Jacobian criterion (`IsArtinianRing` + `[IsAlgClosed k]`)**: `PaperLib.MvPolynomial.isMultiplicityOne_span_range_iff_rank_eq`, `PaperLib.MvPolynomial.isMultiplicityOne_span_range_iff_forall_primeSpectrum`.
- **Global full-rank implies Artinian, multiplicity-one, reduced, and regular scheme**: `PaperLib.MvPolynomial.isMaximal_of_isPrime_of_span_range_le_of_rank_eq`, `PaperLib.MvPolynomial.isArtinianRing_quotient_span_range_of_rank_eq`, `PaperLib.MvPolynomial.isMultiplicityOne_span_range_of_rank_eq`, `PaperLib.MvPolynomial.isReduced_quotient_span_range_of_rank_eq`, `PaperLib.MvPolynomial.isReduced_affineZeroScheme_of_rank_eq`, `PaperLib.MvPolynomial.isRegularRing_quotient_span_range_of_rank_eq`, `PaperLib.MvPolynomial.isRegular_affineZeroScheme_of_rank_eq`.
- **Base-field descent theorems**: `PaperLib.MvPolynomial.isArtinianRing_quotient_span_range_of_baseChange_rank_eq`, `PaperLib.MvPolynomial.isReduced_quotient_span_range_of_baseChange_rank_eq`, `PaperLib.MvPolynomial.isReduced_affineZeroScheme_of_baseChange_rank_eq`, `PaperLib.MvPolynomial.isRegular_affineZeroScheme_of_baseChange_rank_eq`, `PaperLib.MvPolynomial.isArtinianRing_quotient_span_range_of_algebraicClosure_rank_eq`, `PaperLib.MvPolynomial.isReduced_quotient_span_range_of_algebraicClosure_rank_eq`, `PaperLib.MvPolynomial.isReduced_affineZeroScheme_of_algebraicClosure_rank_eq`, `PaperLib.MvPolynomial.isRegular_affineZeroScheme_of_algebraicClosure_rank_eq`.
- **Concrete witnesses over `ℚ` and `ZMod 3`**: `PaperLib.MvPolynomial.isMultiplicityOne_span_pair_rat`, `PaperLib.MvPolynomial.isArtinianRing_quotient_span_pair_rat`, `PaperLib.MvPolynomial.isReduced_quotient_span_pair_rat`, `PaperLib.MvPolynomial.isRegular_affineZeroScheme_span_pair_rat`, `PaperLib.MvPolynomial.isMultiplicityOne_span_pair_zmod3`, `PaperLib.MvPolynomial.isArtinianRing_quotient_span_pair_zmod3`, `PaperLib.MvPolynomial.isReduced_quotient_span_pair_zmod3`, `PaperLib.MvPolynomial.isRegular_affineZeroScheme_span_pair_zmod3`, `PaperLib.MvPolynomial.not_isReduced_quotient_double_rat`, `PaperLib.MvPolynomial.not_isMultiplicityOne_span_double_rat`, `PaperLib.MvPolynomial.not_isRegular_affineZeroScheme_double_rat`, `PaperLib.MvPolynomial.rank_jacobiMatrixAt_double_zero_rat`, `PaperLib.MvPolynomial.not_isReduced_quotient_double_zmod3`, `PaperLib.MvPolynomial.not_isMultiplicityOne_span_double_zmod3`, `PaperLib.MvPolynomial.not_isRegular_affineZeroScheme_double_zmod3`, `PaperLib.MvPolynomial.rank_jacobiMatrixAt_double_zero_zmod3`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*


### Quotients of Regular Local Rings by Regular Systems of Parameters

`PaperLib.RingTheory.RegularLocalRing.ParameterQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/ParameterQuotient.lean) · 12 public theorems · 0 definitions · 601 lines

This module establishes the forward and biconditional theory of quotients of a regular local ring `(R, 𝔪)` by families of elements whose images in the cotangent space `𝔪 / 𝔪²` are linearly independent over the residue field `κ(R) = R ⧸ 𝔪` (Weibel, *An Introduction to Homological Algebra*, Exercise 4.4.3; Matsumura, *Commutative Ring Theory*, Theorem 14.2; Stacks Project, Tag 00NR):

1. **Quotients by cotangent-independent families**: for any finite family `x : ι → R` of elements in `maximalIdeal R` whose images under `(maximalIdeal R).toCotangent` are linearly independent over `ResidueField R`, the quotient `R ⧸ Ideal.span (Set.range x)` is again a regular local ring of Krull dimension `dim R - |ι|` and embedding dimension `(maximalIdeal R).spanFinrank - |ι|`. Consequently, `Ideal.span (Set.range x)` is a prime ideal, and for `x : Fin k → R` the list `List.ofFn x` is a regular sequence in `R`.
2. **Initial segments of cotangent bases and biconditional characterization**: specializing to an initial segment `x_0, ..., x_{i-1}` of lifts of a basis `b : Module.Basis (Fin d) κ(R) (𝔪 / 𝔪²)` shows that `R ⧸ (x_0, ..., x_{i-1})` is a regular local ring of Krull dimension `d - i` for all `i ≤ d`. Combining this with `Ideal.exists_regularSystem_of_quotient` yields complete `iff` characterizations of all ideals `I : Ideal R` with `IsRegularLocalRing (R ⧸ I)`.
3. **Concrete `[Nontrivial]` separation witnesses**: over the two-dimensional regular local ring `(ℚ⟦T⟧)⟦X⟧` (`PowerSeries (PowerSeries ℚ)`), quotienting by `(X)` yields a one-dimensional regular local ring (discrete valuation ring), whereas quotienting by `(X²)` (whose generator vanishes in the cotangent space) yields a nontrivial Noetherian local ring that is not a regular local ring.

**Main declarations**

- `IsRegularLocalRing.quotient_of_linearIndependent_cotangentSpace`: regularity of `R ⧸ Ideal.span (Set.range x)` for any finite cotangent-independent family `x : ι → R`.
- `IsRegularLocalRing.ringKrullDim_quotient_of_linearIndependent_cotangentSpace` and `IsRegularLocalRing.spanFinrank_quotient_of_linearIndependent_cotangentSpace`: exact Krull dimension and embedding dimension drop by `Fintype.card ι`.
- `IsRegularLocalRing.isPrime_span_of_linearIndependent_cotangentSpace` and `IsRegularLocalRing.isRegular_ofFn_of_linearIndependent_cotangentSpace`: primality of the ideal generated by a cotangent-independent family and regularity of the associated sequence.
- `IsRegularLocalRing.quotient_of_basis_cotangentSpace`: Weibel's theorem on quotients by initial segments of lifts of a cotangent-space basis.
- `IsRegularLocalRing.quotient_iff_exists_linearIndependent_cotangentSpace` and `IsRegularLocalRing.quotient_iff_exists_basis_cotangentSpace`: complete biconditional characterizations of regular quotients of a regular local ring.
- `IsRegularLocalRing.quotient_iteratedPowerSeries_rat_X` and `IsRegularLocalRing.not_quotient_iteratedPowerSeries_rat_X_sq`: positive and negative `[Nontrivial]` witnesses on `PowerSeries (PowerSeries ℚ)`.

**Literature-linked results**

- *theorem, exact match* — Characterization of regular quotients of a regular local ring (R, 𝔪): R/I is regular local iff I is generated by elements projecting to a k-linearly independent tuple in 𝔪/𝔪² (6 declarations; Matsumura 1987)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Serre 2000](https://doi.org/10.1007/978-3-662-04203-8), *Local Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Plane Hypersurface Formal Power Series Rings and Tangent-Cone Graded Rings

`PaperLib.RingTheory.RegularLocalRing.PlaneHypersurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/PlaneHypersurface.lean) · 11 public theorems · 7 definitions · 869 lines

This module develops Krull dimension, the canonical graded ring isomorphism for `gr_𝔪(k⟦Xᵢ⟧ ⧸ (f))`, graded piece dimensions and lengths, Hilbert–Samuel multiplicity, non-principality of maximal ideal powers for singular plane curves, and graded regularity reduction under standard Lean axioms.

**Main definitions**

- `PaperLib.MvPowerSeries.associatedGradedQuotientSpanEquiv`: canonical graded ring isomorphism `k[Xᵢ] ⧸ (in(f)) ≃+* gr_𝔪(k⟦Xᵢ⟧ ⧸ (f))` for nonzero `f ∈ 𝔪`.

**Main results**

- `PaperLib.MvPowerSeries.ringKrullDim_quotient_span_singleton`: `ringKrullDim (k⟦X₀, X₁⟧ ⧸ (f)) = 1` for nonzero nonunit `f ∈ 𝔪`.
- `PaperLib.MvPowerSeries.associatedGradedQuotientSpanEquiv_mk_X`, `PaperLib.MvPowerSeries.associatedGradedQuotientSpanEquiv_mk_isHomogeneous`, `PaperLib.MvPowerSeries.associatedGradedQuotientSpanEquiv_symm_mk`, `PaperLib.MvPowerSeries.isLeftRegular_associatedGraded_mk_iff_isRegular_quotient`: characterization of images, inverse images, and regular-element transfer under the tangent-cone isomorphism.
- `PaperLib.MvPowerSeries.finrank_gradedPiece_quotient_span_singleton`, `PaperLib.MvPowerSeries.length_gradedPiece_quotient_span_singleton`: `k`-dimension and `R`-length of the `n`-th graded piece equal `min (n + 1) f.order.toNat`.
- `PaperLib.MvPowerSeries.length_quotient_maximalIdeal_pow_quotient_span_singleton`, `PaperLib.MvPowerSeries.hasHilbertCoeffs_maximalIdeal_quotient_span_singleton`, `PaperLib.MvPowerSeries.hilbertCoeff_maximalIdeal_quotient_span_singleton`: colengths and degree-`1` Hilbert–Samuel multiplicity `e₀ = ord(f)`.
- `PaperLib.MvPowerSeries.not_isPrincipal_maximalIdeal_pow_of_two_le_order`: non-principality of every positive power `𝔪_R^m` (`1 ≤ m`) when `2 ≤ ord(f)`.

**Literature-linked results**

- *theorem, exact match* — Hilbert–Samuel polynomial P(t) = ord(f)·t + const, multiplicity ord(f), and non-principality of powers of 𝔪 for formal plane curve singularities k[[X, Y]]/(f) (5 declarations; Bruns & Herzog 1998)
- *theorem, close match* — Lifting non-zero-divisors from the associated graded tangent cone to the local hypersurface quotient (1 declaration; Sally 1977)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Sally 1977](https://doi.org/10.1215/kjm/1250522807), *On the associated graded ring of a local Cohen-Macaulay ring*


### Regularity, Krull Dimension, and Unique Factorization for Formal Power Series

`PaperLib.RingTheory.RegularLocalRing.PowerSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/PowerSeries.lean) · 37 public theorems · 1 definitions · 682 lines

This module establishes constant-coefficient maximal-ideal characterizations, explicit maximal-ideal generators, Krull dimension additivity, regularity, unique factorization, coordinate-variable primality, and monomial-power ideal membership for univariate and multivariate formal power series over Noetherian and regular local rings, building on `TauCeti.RingTheory.RegularLocalRing.PowerSeries` and `PaperLib.RingTheory.RegularLocalRing.UniqueFactorization`:

1. **Constant-coefficient kernels and maximal ideals**: maximal-ideal membership via constant coefficients (`MvPowerSeries.mem_maximalIdeal_iff_constantCoeff`, `PowerSeries.mem_maximalIdeal_iff_constantCoeff`), the explicit quotient ring isomorphism `PowerSeries.quotientSpanXRingEquiv` identifying `R⟦X⟧ ⧸ (X)` with `R`, finite-variable constant-coefficient kernels (`MvPowerSeries.ker_constantCoeff_eq_span_range_X`), and maximal ideal generators (`MvPowerSeries.maximalIdeal_eq_map_C_sup_span_X`, `PowerSeries.maximalIdeal_eq_map_C_sup_span_X`, `MvPowerSeries.maximalIdeal_eq_span_range_X`).
2. **Krull dimension, regularity, and unique factorization**: multivariate Krull dimension formulas (`MvPowerSeries.ringKrullDim_fin_eq_add`, `MvPowerSeries.ringKrullDim_eq_add_natCard`, `MvPowerSeries.ringKrullDim_field`, `MvPowerSeries.ringKrullDim_fin_of_field`), multivariate regularity (`MvPowerSeries.isRegularLocalRing_fin`, `MvPowerSeries.isRegularLocalRing_of_finite`, `MvPowerSeries.instIsRegularLocalRing`), Auslander–Buchsbaum factoriality for formal power series (`MvPowerSeries.uniqueFactorizationMonoid`, `PowerSeries.uniqueFactorizationMonoid_of_isRegularLocalRing`), and positive and negative rational witnesses (`MvPowerSeries.isRegularLocalRing_rat`, `MvPowerSeries.uniqueFactorizationMonoid_rat`, `MvPowerSeries.ringKrullDim_rat`, `MvPowerSeries.not_isRegularLocalRing_trivSqZeroExt_rat`).
3. **Coordinate primes and monomial-power ideal membership**: linear-term vanishing on `𝔪²` (`MvPowerSeries.coeff_single_eq_zero_of_mem_maximalIdeal_sq`), `X_i ∈ 𝔪 \ 𝔪²` and coordinate prime ideals (`MvPowerSeries.X_mem_maximalIdeal`, `MvPowerSeries.X_notMem_maximalIdeal_sq`, `MvPowerSeries.prime_X`, `MvPowerSeries.isPrime_span_X`, `MvPowerSeries.X_notMem_span_X_of_ne`), and coefficient/regularity/decomposition criteria for coordinate ideals (`MvPowerSeries.mem_span_X_X_pow_iff`, `MvPowerSeries.mem_span_X_X_pow_of_X_mul_mem`, `MvPowerSeries.exists_mem_span_X_ne_sub_mem_span_X_of_constantCoeff_eq_zero`, `MvPowerSeries.exists_mem_span_X_ne_sub_mem_span_X`, `MvPowerSeries.exists_mem_span_X_X_sub_mem_span_X`).

**Main declarations**

- `PowerSeries.quotientSpanXRingEquiv`, `MvPowerSeries.ker_constantCoeff_eq_span_range_X`, `MvPowerSeries.maximalIdeal_eq_map_C_sup_span_X`, `PowerSeries.maximalIdeal_eq_map_C_sup_span_X`, `MvPowerSeries.maximalIdeal_eq_span_range_X`
- `MvPowerSeries.ringKrullDim_fin_eq_add`, `MvPowerSeries.ringKrullDim_eq_add_natCard`, `MvPowerSeries.ringKrullDim_field`, `MvPowerSeries.ringKrullDim_fin_of_field`
- `MvPowerSeries.isRegularLocalRing_fin`, `MvPowerSeries.isRegularLocalRing_of_finite`, `MvPowerSeries.instIsRegularLocalRing`, `MvPowerSeries.uniqueFactorizationMonoid`, `PowerSeries.uniqueFactorizationMonoid_of_isRegularLocalRing`
- `MvPowerSeries.isRegularLocalRing_rat`, `MvPowerSeries.uniqueFactorizationMonoid_rat`, `MvPowerSeries.ringKrullDim_rat`, `MvPowerSeries.not_isRegularLocalRing_trivSqZeroExt_rat`
- `MvPowerSeries.X_mem_maximalIdeal`, `MvPowerSeries.X_notMem_maximalIdeal_sq`, `MvPowerSeries.prime_X`, `MvPowerSeries.isPrime_span_X`, `MvPowerSeries.X_notMem_span_X_of_ne`, `MvPowerSeries.mem_span_X_X_pow_iff`, `MvPowerSeries.mem_span_X_X_pow_of_X_mul_mem`, `MvPowerSeries.exists_mem_span_X_ne_sub_mem_span_X`, `MvPowerSeries.exists_mem_span_X_X_sub_mem_span_X`

**Literature-linked results**

- *theorem, exact match* — Maximal ideal 𝔪_{R[[X_σ]]} = 𝔪_R R[[X_σ]] + (X_i), Krull dimension dim R + |σ|, regularity of R[[X_σ]] over regular local R, and primality of coordinate variables (5 declarations; Matsumura 1987)
- *theorem, close match* — Factoriality (UFD) of formal power series rings R[[X₁,…,X_n]] over regular local rings and fields (3 declarations; Auslander & Buchsbaum 1959)
- *theorem, close match* — Krull dimension formula dim R[[X₁,…,X_n]] = dim R + n for Noetherian rings (1 declaration; Arnold 1973)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Zariski & Samuel 1960](https://doi.org/10.1007/978-3-662-29244-0), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Auslander & Buchsbaum 1959](https://doi.org/10.1073/pnas.45.5.733), *Unique factorization in regular local rings*; [Arnold 1973](https://doi.org/10.1090/s0002-9947-1973-0316451-8), *Krull Dimension in Power Series Rings*


### Residue-Field `Tor₁` Bounds and Maximal-Ideal Powers over Regular Local Rings

`PaperLib.RingTheory.RegularLocalRing.PowerTor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/PowerTor.lean) · 12 public theorems · 6 definitions · 1,411 lines

This module develops three reusable homological and regular-local-ring results for the canonical derived tensor functor `CategoryTheory.Tor (ModuleCat.{u} R) 1`:

1. **Local residue-field `Tor` and finite-length `Tor₁` bounds**:
- `IsLocalRing.tor_zero_residueField_length_eq_spanFinrank`: `length_R(Tor_0^R(M, R ⧸ 𝔪)) = μ(M)`.
- `IsLocalRing.torOneResidueFieldEquivTensorKerOfFlat`: `Tor_1^R(M, R ⧸ 𝔪) ≃ₗ[R] K ⊗ k` for a flat presentation `0 → K → F → M → 0` with `K ⊗ k → F ⊗ k` zero, together with `IsLocalRing.rTensor_quot_maximalIdeal_eq_zero_of_range_le`.
- `IsLocalRing.tor_one_residueField_self_length_eq_spanFinrank_maximalIdeal`: `length_R(Tor_1^R(R ⧸ 𝔪, R ⧸ 𝔪)) = μ(𝔪)`.
- `IsLocalRing.length_tor_one_residueField_add_le_of_exact`: six-term `Tor₁` length inequality along any short exact sequence `0 → A → B → C → 0` of finitely generated `R`-modules.
- `IsLocalRing.length_tor_one_residueField_add_length_le` and `IsLocalRing.length_tor_one_residueField_le`: finite-length `Tor₁` bounds (Maitra 2022, Lemma 2.4).
2. **Powers of the maximal ideal of a regular local ring and its quotients** (`IsRegularLocalRing.spanFinrank_maximalIdeal_pow`, `IsRegularLocalRing.spanFinrank_map_quotient_eq_of_le_maximalIdeal_mul`, `IsRegularLocalRing.spanFinrank_maximalIdeal_pow_quotient`, Maitra 2022, Remark 2.2): `μ(𝔫^i) = Nat.choose (n + i - 1) i`, preserved in `S ⧸ I` for `I ≤ 𝔫^(s + 1)` and `i ≤ s`.
3. **Maitra's `Tor₁(𝔪^s, k)` formula via the Eagon–Northcott complex** (`IsRegularLocalRing.length_tor_one_maximalIdeal_pow_quotient`, Maitra 2022, Lemma 2.3): `length_R(Tor_1^R(𝔪^s, R ⧸ 𝔪)) = s * Nat.choose (n + s - 1) (s + 1) + μ(I)`.
4. **Concrete examples** on `ZMod 4`, `PowerSeries ℚ`, and `MvPowerSeries (Fin 2) ℚ`.

**Main declarations**

- `IsLocalRing.tor_zero_residueField_length_eq_spanFinrank`, `IsLocalRing.torOneResidueFieldEquivTensorKerOfFlat`, `IsLocalRing.rTensor_quot_maximalIdeal_eq_zero_of_range_le`, `IsLocalRing.tor_one_residueField_self_length_eq_spanFinrank_maximalIdeal`, `IsLocalRing.length_tor_one_residueField_add_le_of_exact`, `IsLocalRing.length_tor_one_residueField_add_length_le`, `IsLocalRing.length_tor_one_residueField_le`.
- `IsRegularLocalRing.spanFinrank_maximalIdeal_pow`, `IsRegularLocalRing.spanFinrank_map_quotient_eq_of_le_maximalIdeal_mul`, `IsRegularLocalRing.spanFinrank_maximalIdeal_pow_quotient`, `IsRegularLocalRing.length_tor_one_maximalIdeal_pow_quotient`.
- `IsLocalRing.witness_length_tor_one_residueField_le_zmod_four`, `IsLocalRing.witness_spanFinrank_maximalIdeal_pow_powerSeries`.

**Literature-linked results**

- *theorem, exact match* — Minimal generator identities μ(M) = ℓ(Tor₀^R(M, k)), ℓ(Tor₁^R(k, k)) = edim(R), subadditivity along exact sequences, and binomial formulas μ(𝔪^n) = C(d+n-1, n) over regular local rings (5 declarations; Bruns & Herzog 1998)
- *theorem, close match* — Minimal number of generators of powers of parameter/determinantal ideals over regular local rings (1 declaration; Eagon & Northcott 1962)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eagon & Northcott 1962](https://doi.org/10.1098/rspa.1962.0170), *Ideals defined by matrices and a certain complex associated with them*


### Catenary Complementarity and Serre's Intersection Inequality

`PaperLib.RingTheory.RegularLocalRing.SerreIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/SerreIntersection.lean) · 34 public theorems · 1 definitions · 601 lines

This module develops catenary dimension complementarity `Ideal.IsCatenaryComplementary` ($\mathrm{ht}_B(I) + \dim(B/I) = \dim B$ in `WithBot ℕ∞`) and Serre's schematic intersection dimension bounds on commutative rings, Cohen–Macaulay and regular local rings, and integral extensions, building directly on `TauCeti.RingTheory.KrullDimension.Quotient`, `TauCeti.RingTheory.KrullDimension.Integral`, `TauCeti.RingTheory.CohenMacaulay.Height`, and `TauCeti.RingTheory.RegularLocalRing.CohenMacaulay`:

1. Catenary dimension complementarity (`Ideal.IsCatenaryComplementary`), invariance under ring equivalences, unconditional satisfaction for prime ideals in Cohen–Macaulay and regular local rings of arbitrary dimension, and the deduction of Serre's quotient intersection inequality $\dim(B/\mathfrak{p}) + \dim(B/\mathfrak{q}) \le \dim(B/\mathfrak{r}) + \dim B$ from $\mathrm{ht}_B(\mathfrak{r}) \le \mathrm{ht}_B(\mathfrak{p}) + \mathrm{ht}_B(\mathfrak{q})$.
2. Going-up prime lifting, quotient Krull dimension preservation $\dim(R/\mathfrak{p}) = \dim(B/(\mathfrak{p} \cap B))$ along integral extensions, schematic intersection bounds $\dim(R/\mathfrak{p}) + \dim(B/\mathfrak{q}) \le \dim(R/(\mathfrak{p} \sqcup \mathfrak{q}R)) + \dim B$, Nakayama local finiteness, and uniformizer avoidance at quotient dimension $1$.
3. Unconditional Serre intersection inequalities over regular local rings of Krull dimension at most $1$ and discrete valuation rings, together with concrete positive and negative witnesses.

**Main declarations**

- `Ideal.IsCatenaryComplementary`, `Ideal.isCatenaryComplementary_def`, `Ideal.isCatenaryComplementary_iff`, `RingEquiv.isCatenaryComplementary_comap_iff`, `RingEquiv.isCatenaryComplementary_map_iff`: catenary dimension complementarity and invariance along ring isomorphisms.
- `Ideal.isCatenaryComplementary_of_isCohenMacaulay`, `Ideal.isCatenaryComplementary_of_isRegularLocalRing`, `Ideal.isCatenaryComplementary_bot`, `Ideal.isCatenaryComplementary_of_isDomain_of_ringKrullDim_le_one`, `Ideal.isCatenaryComplementary_of_isDiscreteValuationRing`: catenary complementarity in Cohen–Macaulay and regular local rings of arbitrary dimension and low-dimensional domains.
- `Ideal.ringKrullDim_quotient_add_le_of_isCatenaryComplementary`, `Ideal.ringKrullDim_quotient_add_le_of_isCohenMacaulay_of_height_le`, `Ideal.ringKrullDim_quotient_add_le_of_isRegularLocalRing_of_height_le`: Serre's quotient intersection dimension inequality from height subadditivity.
- `Ideal.ringKrullDim_quotient_eq_of_liesOver`, `Ideal.ringKrullDim_quotient_under_eq_of_isIntegral`, `Ideal.exists_prime_ge_liesOver_and_map_le_of_isIntegral`, `Ideal.ringKrullDim_quotient_le_ringKrullDim_quotient_sup_map_of_isIntegral`, `Ideal.ringKrullDim_quotient_sup_map_ge_of_serre_intersection`, `Ideal.ringKrullDim_quotient_sup_map_ge_of_isCatenaryComplementary`, `Ideal.ringKrullDim_quotient_sup_map_ge_of_isCohenMacaulay_of_height_le`, `Ideal.ringKrullDim_quotient_sup_map_ge_of_isRegularLocalRing_of_height_le`: going-up lifting and schematic intersection bounds for integral and module-finite algebras.
- `Submodule.eq_top_of_map_mkQ_eq_top_of_isLocalRing`, `Ideal.under_eq_bot_of_ringKrullDim_le_one_of_ringKrullDim_quotient_eq_one`, `Ideal.notMem_of_ringKrullDim_le_one_of_ringKrullDim_quotient_eq_one`: Nakayama local finiteness and uniformizer avoidance at quotient dimension $1$.
- `Ideal.height_le_one_of_ringKrullDim_le_one`, `Ideal.height_le_add_of_mem_minimalPrimes_sup_of_isRegularLocalRing`, `Ideal.ringKrullDim_quotient_add_le_of_isRegularLocalRing`, `Ideal.ringKrullDim_quotient_sup_map_ge_of_isRegularLocalRing`, `Ideal.ringKrullDim_quotient_sup_map_ge_of_isDiscreteValuationRing`: unconditional Serre intersection bounds in Krull dimension at most $1$.
- `Ideal.isCatenaryComplementary_of_isMaximal_of_ringKrullDim_eq_one`, `Ideal.not_isCatenaryComplementary_top`, `Ideal.isMaximal_prod_top_bot`, `Ideal.not_isCatenaryComplementary_prod_top_bot`, `Ideal.exists_isCatenaryComplementary`, `Ideal.exists_not_isCatenaryComplementary`: positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Serre's dimension inequality for intersections over regular local rings: ht(𝔭) ≤ ht(I) + ht(J) for minimal primes of I + J and dim R ≤ dim(R/I) + dim(R/J) + dim(R/(I+J)) (5 declarations; Serre 2000)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Serre 2000](https://doi.org/10.1007/978-3-662-04203-8), *Local Algebra*


### Singular and Regular Loci and Local-to-Global Commutative Global Dimension

`PaperLib.RingTheory.RegularLocalRing.SingularLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/SingularLocus.lean) · 47 public theorems · 4 definitions · 591 lines

This module develops the prime-spectrum and maximal-spectrum singular and regular loci of commutative rings on top of `TauCeti.Excellence.regularLocus` and `TauCeti.globalDimension`, specialization stability via Serre's prime localization theorem, local-to-global supremum and Krull-dimension formulas for commutative global dimension, the codimension-two height bound on the singular locus of integrally closed Noetherian domains, and concrete regular (`ℚ[X]`) and singular (`ZMod 4`) commutative ring witnesses.

**Main declarations**

- `PrimeSpectrum.singularLocus`, `MaximalSpectrum.singularLocus`, `MaximalSpectrum.regularLocus`: singular and regular loci in `PrimeSpectrum C` and `MaximalSpectrum C`, bridging `TauCeti.Excellence.regularLocus`.
- `TauCeti.not_isRegularLocalRing_iff_globalDimension_eq_top`, `TauCeti.Excellence.mem_regularLocus_of_prime_le`, `PrimeSpectrum.notMem_singularLocus_of_le`, `PrimeSpectrum.mem_singularLocus_of_le`, `PrimeSpectrum.singularLocus_eq_empty_iff_maximalSpectrum`, `isRegularRing_singularLocus_tfae`: specialization stability and global regularity characterizations.
- `ringKrullDim_localization_le`, `TauCeti.globalDimension_eq_iSup_maximalSpectrum`, `TauCeti.globalDimension_eq_iSup_primeSpectrum`, `TauCeti.globalDimension_lt_top_iff_singularLocus_eq_empty`, `TauCeti.IsRegularRing.globalDimension_eq_ringKrullDim`: local-to-global suprema and Krull-dimension equality for `TauCeti.globalDimension`.
- `PrimeSpectrum.notMem_singularLocus_of_height_le_one`, `TauCeti.Excellence.mem_regularLocus_of_height_le_one`, `Ideal.two_le_height_of_zeroLocus_subset_singularLocus`: codimension-two singular locus bound on integrally closed Noetherian domains.
- `Polynomial.globalDimension_rat`, `ZMod.not_isRegularLocalRing_four`, `ZMod.globalDimension_four_eq_top`, `ZMod.maximalSpectrumFour_mem_singularLocus`, `MaximalSpectrum.exists_nontrivial_singularLocus_eq_empty`, `MaximalSpectrum.exists_nontrivial_singularLocus_nonempty`: concrete regular and singular witnesses on `ℚ[X]` and `ZMod 4`.

**Literature-linked results**

- *theorem, exact match* — Auslander–Buchsbaum–Serre global theorem: localization preserves regular local rings, Sing(R) = {𝔭 | gl.dim(R_𝔭) = ∞}, gl.dim(R) = sup_𝔪 gl.dim(R_𝔪), and gl.dim(R) = dim(R) when Sing(R) = ∅ (8 declarations; Auslander & Buchsbaum 1957)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Auslander & Buchsbaum 1957](https://doi.org/10.1090/s0002-9947-1957-0086822-7), *Homological Dimension in Local Rings*


### Small-Colength Ideals in Local Rings and Regular Local Rings

`PaperLib.RingTheory.RegularLocalRing.SmallColength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/SmallColength.lean) · 20 public theorems · 0 definitions · 877 lines

This module develops the maximal-ideal power containment theory for finite-length modules and quotients over local rings, together with the classification of ideals of colength at most `2` in a regular local ring:

1. **Maximal ideal power containment from length bounds**: for any commutative local ring `(R, 𝔪)` (without Noetherianity hypotheses) and any `R`-module `M` with `Module.length R M ≤ k`, Nakayama's lemma implies `𝔪 ^ k • ⊤ = ⊥`. Specializing to cyclic quotients `R ⧸ a` yields `IsLocalRing.maximalIdeal_pow_le_of_length_quotient_le` (`𝔪 ^ k ≤ a`), and in colength `≤ 2` gives `𝔪 ^ 2 ≤ a` and `𝔪 ^ (2 * k) ≤ a ^ k` (in particular `𝔪 ^ 6 ≤ a ^ 3`).
2. **Cotangent-space colength formula and colength-`2` ideals**: over a Noetherian local ring `(R, 𝔪)`, any ideal `a` with `𝔪² ≤ a ≤ 𝔪` satisfies `dim_{κ(R)} (CotangentSpace R ⧸ V(a)) + 1 = length_R (R ⧸ a)` where `V(a)` is the image of `a` in `CotangentSpace R`. In particular, `length_R (R ⧸ a) = 2` forces `1 ≤ 𝔪.spanFinrank`, `a < 𝔪`, and `𝔪² < a ↔ 2 ≤ 𝔪.spanFinrank`. Over a regular local ring `T`, `V(a)` has codimension `1` in `CotangentSpace T`, producing `x₀ ∈ 𝔪 \ 𝔪²` and `y : Fin (𝔪.spanFinrank - 1) → T` with `y i ∈ a` such that `x₀ :: List.ofFn y` is a regular system of parameters of `T` while `x₀ ^ 2 :: List.ofFn y` generates `a`, is a regular sequence in `T`, and is a list system of parameters of `T`. We also provide unified characterizations for `1 ≤ length_T (T ⧸ a) ≤ 2`.
3. **Concrete `[Nontrivial]` witnesses and sharpness**: on the two-dimensional regular local ring `PowerSeries (PowerSeries ℚ)`, the ideal `(X ^ 2, C X)` has colength `2`, whereas `(X ^ 3, C X)` has colength `3 ≠ 2` and does not contain `𝔪 ^ 2`; on `PowerSeries ℚ` (dimension `1`), `(X ^ 2) = 𝔪 ^ 2` has colength `2`, showing `2 ≤ 𝔪.spanFinrank` is sharp for strict inclusion `𝔪 ^ 2 < a`; and on `ℚ` (dimension `0`), `(⊥)` has colength `1` and admits only the empty system of parameters, showing `¬ IsField T` is sharp for positive parameter count.

**Main declarations**

- `IsLocalRing.pow_maximalIdeal_smul_top_eq_bot_of_length_le`: Loewy-filtration vanishing `(maximalIdeal R ^ k) • ⊤ = ⊥` when `Module.length R M ≤ k`.
- `IsLocalRing.maximalIdeal_pow_le_of_length_quotient_le`, `IsLocalRing.maximalIdeal_sq_le_of_length_quotient_le_two`, `IsLocalRing.pow_two_mul_le_pow_of_length_quotient_le_two`, `IsLocalRing.maximalIdeal_pow_six_le_cube_of_length_quotient_le_two`: maximal-ideal power containments from quotient length bounds.
- `IsLocalRing.finrank_quotient_map_toCotangentSpace_add_one`, `IsLocalRing.length_quotient_maximalIdeal_sq`: cotangent-space colength formula for ideals between `𝔪²` and `𝔪`, and `length_R (R ⧸ 𝔪²) = 𝔪.spanFinrank + 1`.
- `IsLocalRing.lt_maximalIdeal_of_length_quotient_eq_two`, `IsLocalRing.one_le_spanFinrank_maximalIdeal_of_length_quotient_eq_two`, `IsLocalRing.maximalIdeal_sq_lt_iff_two_le_spanFinrank_of_length_quotient_eq_two`: strict containment properties for colength-`2` ideals in Noetherian local rings.
- `IsRegularLocalRing.maximalIdeal_sq_lt_iff_two_le_ringKrullDim_of_length_quotient_eq_two`, `IsRegularLocalRing.exists_isRegular_isListSystemOfParameters_maximalIdeal`, `IsRegularLocalRing.exists_regularSystem_of_length_quotient_eq_two`, `IsRegularLocalRing.exists_isRegular_isListSystemOfParameters_of_length_quotient_le_two`, `IsRegularLocalRing.exists_pos_isRegular_isListSystemOfParameters_of_length_quotient_le_two`: structure and regular-sequence/parameter-system generation for ideals of colength `1` or `2` in regular local rings.
- `IsRegularLocalRing.length_quotient_iteratedPowerSeries_rat_X_sq_C_X`, `IsRegularLocalRing.length_quotient_iteratedPowerSeries_rat_X_cube_C_X`, `IsRegularLocalRing.not_maximalIdeal_sq_le_iteratedPowerSeries_rat_X_cube_C_X`, `IsRegularLocalRing.length_quotient_powerSeries_rat_X_sq`, `IsRegularLocalRing.not_exists_pos_isListSystemOfParameters_rat`: positive and boundary sharpness `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Structure of colength-≤2 ideals in Noetherian and regular local rings: 𝔪² ⊆ I, ℓ(R/𝔪²) = edim(R) + 1, and existence of a regular system of parameters (x₁,…,x_d) with I = (x₁², x₂,…,x_d) when ℓ(R/I) = 2 (6 declarations; Matsumura 1987)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Syzygies, Ambient Serre Conditions, and Freeness over Regular Local Rings

`PaperLib.RingTheory.RegularLocalRing.Syzygy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/Syzygy.lean) · 23 public theorems · 1 definitions · 948 lines

Over a regular local ring `R` of Krull dimension `d`, every finitely generated `R`-module has finite projective dimension, and `R` is Iwanaga–Gorenstein of injective dimension `d`. This module establishes the Auslander–Bridger / Evans–Griffith characterization of `k`-th syzygies over regular local rings together with consequences for maximal Cohen–Macaulay modules and rank-one reflexive ideals:

1. **Maximal Cohen–Macaulay iff free**: a finitely generated module `M` over a regular local ring `R` is maximal Cohen–Macaulay (`Module.IsMaximalCohenMacaulay R M`) if and only if it is free (`Module.Free R M`), by the Auslander–Buchsbaum formula.
2. **Syzygies and ambient Serre conditions (Evans–Griffith Theorem 3.8 / Auslander–Bridger)**: writing `Module.IsFiniteSyzygy R k M` for `ObjectProperty.IsSyzygy` relative to finitely generated projective `R`-modules, a finitely generated module `M` over a regular local ring `R` is a `k`-th syzygy if and only if `M` satisfies the ambient Serre condition `Module.SatisfiesAmbientSerreS k R M`. In particular:
- `M` is a `d`-th syzygy (`ringKrullDim R = d`) iff `M` is free iff `M` is maximal Cohen–Macaulay;
- `M` is a `k`-th syzygy for all `1 ≤ k ≤ d` iff `M` is free iff `M` is maximal Cohen–Macaulay.
3. **Rank-one reflexive ideals over a Noetherian UFD / regular local ring**:
- a finite torsion-free module `M` over a Noetherian integrally closed domain satisfying `Module.SatisfiesAmbientSerreS 2 R M` is reflexive (`Module.IsReflexive R M`, Bruns–Herzog Proposition 1.4.1(b));
- every reflexive ideal `I` of a Noetherian UFD (and in particular every ideal of a regular local ring satisfying ambient `(S_2)`) is principal.

**Main declarations**

- `Module.IsFiniteSyzygy`, `Module.isFiniteSyzygy_def`, `Module.isFiniteSyzygy_iff`, `Module.isFiniteSyzygy_zero`, `Module.IsFiniteSyzygy.of_le`, `Module.IsFiniteSyzygy.of_succ`, `Module.isFiniteSyzygy_of_projective`, `Module.isFiniteSyzygy_of_free`, `LinearEquiv.isFiniteSyzygy_iff`.
- `IsRegularLocalRing.projectiveDimension_ne_top`, `IsRegularLocalRing.isMaximalCohenMacaulay_iff_projective`, `IsRegularLocalRing.isMaximalCohenMacaulay_iff_free`.
- `IsRegularLocalRing.satisfiesAmbientSerreS_of_isFiniteSyzygy`, `IsRegularLocalRing.free_of_satisfiesAmbientSerreS_of_le`, `IsRegularLocalRing.isFiniteSyzygy_iff_free_of_ringKrullDim_le`, `IsRegularLocalRing.forall_isFiniteSyzygy_iff_free`, `IsRegularLocalRing.isTorsionFree_of_satisfiesAmbientSerreS_one`, `IsRegularLocalRing.isFiniteSyzygy_of_satisfiesAmbientSerreS`, `IsRegularLocalRing.isFiniteSyzygy_iff_satisfiesAmbientSerreS`.
- `Module.isReflexive_of_satisfiesAmbientSerreS_two`, `Ideal.isPrincipal_of_isReflexive_of_ufd`, `IsRegularLocalRing.isPrincipal_of_satisfiesAmbientSerreS_two`.

**Literature-linked results**

- *theorem, exact match* — Evans–Griffith syzygy theorem over regular local rings: a finitely generated module M is a k-th syzygy iff M satisfies ambient Serre's condition (S_k), and k-th syzygies for k ≥ dim R are free (5 declarations; Evans & Griffith 1985)
- *theorem, exact match* — Over a regular local ring, maximal Cohen–Macaulay modules coincide with finitely generated free modules (2 declarations; Auslander & Bridger 1969)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Evans & Griffith 1985](https://doi.org/10.1017/cbo9781107325661), *Syzygies*; [Auslander & Bridger 1969](https://doi.org/10.1090/memo/0094), *Stable module theory*


### Auslander–Buchsbaum Unique Factorization for Regular Local Rings

`PaperLib.RingTheory.RegularLocalRing.UniqueFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/UniqueFactorization.lean) · 17 public theorems · 1 definitions · 564 lines

This module proves the general Auslander–Buchsbaum theorem that every regular local ring of arbitrary Krull dimension is a unique factorization domain (`UniqueFactorizationMonoid`), extending `TauCeti.IsRegularLocalRing.uniqueFactorizationMonoid` from dimension at most two to all dimensions:

1. **Invertibility of locally principal ideals**: surjectivity of the evaluation pairing `contractLeft A Q` implies `Module.Invertible A Q`, and over a Noetherian integral domain any nonzero ideal that is locally principal at every maximal ideal is an invertible module.
2. **Kaplansky's stably free base-change lemma and flat ideal extension**: over a Noetherian local ring `R` and flat commutative `R`-algebra `A`, if a finitely generated `R`-module `M` has finite projective dimension and `A ⊗[R] M` is projective over `A`, then `A ⊗[R] M` is stably free over `A` and stably equivalent (`TauCeti.StableEquivalent`) to `Fin r → A` for some `r : ℕ`; moreover, for any ideal `I` of `R`, `A ⊗[R] I` is `A`-linearly equivalent to `I.map (algebraMap R A)`.
3. **Auslander–Buchsbaum factoriality**: regular parameters in `𝔪 \ 𝔪²` are prime elements, every regular local ring is a `UniqueFactorizationMonoid`, every height-one prime ideal in a regular local ring is principal, and localizations of regular rings at prime ideals are factorial.

**Main declarations**

- `Ideal.invertible_of_surjective_contractLeft`, `Ideal.invertible_of_isPrincipal_localization_maximal`
- `Module.isStablyFree_tensorProduct_of_hasProjectiveDimensionLE`, `Module.exists_stableEquivalent_fin_fun_tensorProduct_of_hasProjectiveDimensionLE`
- `Ideal.range_rid_comp_baseChange_subtype`, `Module.Flat.injective_rid_comp_baseChange_subtype`, `Module.Flat.tensorProductIdealLinearEquivMap`
- `IsRegularLocalRing.prime_of_mem_maximalIdeal_notMem_sq`, `IsRegularLocalRing.uniqueFactorizationMonoid`, `IsRegularLocalRing.isPrincipal_of_height_eq_one`
- `IsRegularRing.uniqueFactorizationMonoid_localization_atPrime`, `IsRegularRing.uniqueFactorizationMonoid_of_isLocalization_atPrime`
- `PowerSeries.uniqueFactorizationMonoid_rat`, `TrivSqZeroExt.not_isRegularLocalRing_rat`

**Literature-linked results**

- *theorem, exact match* — Auslander–Buchsbaum theorem: every regular local ring is a UFD (via Kaplansky's lemma, primality of x ∈ 𝔪 ∖ 𝔪², finite projective dimension, and invertible/free height-1 primes) (6 declarations; Auslander & Buchsbaum 1959)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Auslander & Buchsbaum 1959](https://doi.org/10.1073/pnas.45.5.733), *Unique factorization in regular local rings*


### Unramified Regular Local Rings of Mixed Characteristic

`PaperLib.RingTheory.RegularLocalRing.UnramifiedMixedChar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/UnramifiedMixedChar.lean) · 14 public theorems · 1 definitions · 259 lines

A regular local ring `(S, 𝔪)` is *unramified of mixed characteristic `p > 0`* if `S` has characteristic zero, `p` is a prime integer lying in `𝔪`, and `p ∉ 𝔪²` (equivalently, `p` is part of a regular system of parameters of `S`, so the quotient `S ⧸ (p)` is again a regular local ring of Krull dimension `dim S - 1` and characteristic `p`).

**Main definitions**

- `IsLocalRing.IsUnramifiedMixedChar`: predicate class for an unramified regular local ring of mixed characteristic `p`.

**Main results**

- `IsLocalRing.isUnramifiedMixedChar_iff`, `IsLocalRing.IsUnramifiedMixedChar.prime_p`, `IsLocalRing.IsUnramifiedMixedChar.natCast_ne_zero`, `IsLocalRing.IsUnramifiedMixedChar.one_le_ringKrullDim`: basic API and Krull-dimension lower bound `1 ≤ dim S`.
- `IsLocalRing.IsUnramifiedMixedChar.prime_natCast`, `IsLocalRing.IsUnramifiedMixedChar.isPrime_span_natCast`, `IsLocalRing.IsUnramifiedMixedChar.isRegularLocalRing_quotient`, `IsLocalRing.IsUnramifiedMixedChar.uniqueFactorizationMonoid_quotient`, `IsLocalRing.IsUnramifiedMixedChar.ringKrullDim_quotient_add_one`, `IsLocalRing.IsUnramifiedMixedChar.charP_quotient`: primality of `(p)` and regular local UFD structure of the characteristic-`p` quotient `S ⧸ (p)`.
- `IsLocalRing.IsUnramifiedMixedChar.isUnramifiedMixedChar_localization_atPrime`: stability under localization at any prime `q` containing `(p : S)`.
- `IsLocalRing.isUnramifiedMixedChar_localization_int_prime`: the localization `ℤ_{(p)}` is an unramified regular local ring of mixed characteristic `p`.
- `IsLocalRing.not_isUnramifiedMixedChar_of_field`, `IsLocalRing.not_isUnramifiedMixedChar_rat`: no field (in particular `ℚ`) is unramified of mixed characteristic `p`.

**Literature-linked results**

- *theorem, close match* — For an unramified mixed-characteristic regular local ring (R, 𝔪) of residue characteristic p, p is prime, R/(p) is a regular local UFD of dimension dim(R) - 1, and localizations at primes containing p remain unramified (5 declarations; Auslander 1961)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Auslander 1961](https://doi.org/10.1215/ijm/1255631585), *Modules over unramified regular local rings*


### Valabrega's Criterion and Formal Bertini-Type Derivative Pencils

`PaperLib.RingTheory.RegularLocalRing.Valabrega` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RegularLocalRing/Valabrega.lean) · 24 public theorems · 2 definitions · 1,322 lines

This module establishes two reusable algebraic theorems for two-dimensional regular local rings and multivariate formal power series rings:

1. **Valabrega's Criterion (Valabrega 1973, Proposition 3)**: Let $C$ be a discrete valuation ring and let $\iota : A \hookrightarrow C\llbracket X \rrbracket$ be an injective ring homomorphism whose image contains $C$ and $X$ and satisfies the divisibility contraction property $\iota(b) \mid \iota(a) \implies b \mid a$ for all $b \ne 0$ in $A$ (equivalently, $A = \mathrm{Frac}(A) \cap C\llbracket X \rrbracket$). Then $A$ is a two-dimensional regular local ring whose maximal ideal is generated by the preimages of a uniformizer of $C$ and $X$.
2. **Iterated formal partial derivatives and formal Bertini-type derivative pencil**: Over any field $K$ of characteristic zero and finite variable set $\sigma$, we introduce the iterated formal partial derivative `MvPowerSeries.iteratedPderiv` and prove that for any nonzero nonunit $F \in K\llbracket X_i \rrbracket_{i \in \sigma}$ with maximal irreducible multiplicity $\ell \ge 1$ and top-multiplicity radical $Q = \prod_{m_j = \ell} F_j$, there exists a $K$-linear combination $\sum_{|\alpha| < \ell} c_\alpha D^\alpha F$ that is squarefree and divisible by $Q$.
3. **Nontrivial positive and sharpness witnesses**: We exhibit positive witnesses on `PowerSeries (PowerSeries ℚ)` and `MvPowerSeries (Fin 2) ℚ`, together with sharpness witnesses showing that the divisibility contraction hypothesis in Valabrega's criterion and the characteristic-zero hypothesis in the derivative pencil lemma cannot be dropped.

**Main declarations**

- `IsRegularLocalRing.isLocalRing_of_valabrega`, `IsRegularLocalRing.isNoetherianRing_of_valabrega`, `IsRegularLocalRing.maximalIdeal_eq_span_of_valabrega`, `IsRegularLocalRing.ringKrullDim_of_valabrega`, `IsRegularLocalRing.of_valabrega`, `IsRegularLocalRing.of_subring_powerSeries`
- `MvPowerSeries.iteratedPderiv`, `MvPowerSeries.iteratedPderiv_def`, `MvPowerSeries.coeff_iteratedPderiv`, `MvPowerSeries.iteratedPderiv_zero`, `MvPowerSeries.iteratedPderiv_single_one`, `MvPowerSeries.iteratedPderiv_add`, `MvPowerSeries.iteratedPderiv_single`, `MvPowerSeries.exists_not_dvd_pderiv_of_not_isUnit`
- `MvPowerSeries.exists_squarefree_linearComb_iteratedPderiv`, `MvPowerSeries.exists_squarefree_linearComb_iteratedPderiv_of_factorization`, `MvPowerSeries.exists_maxMultiplicity_derivative_pencil`
- `IsRegularLocalRing.of_valabrega_powerSeries_rat`, `IsRegularLocalRing.not_isLocalRing_polynomial_powerSeries_rat`, `MvPowerSeries.derivative_pencil_witness_rat`, `MvPowerSeries.not_exists_squarefree_linearComb_iteratedPderiv_zmod2`

**Literature-linked results**

- *theorem, close match* — Valabrega's regularity theorem for two-dimensional subrings R ⊆ K[[X, Y]] with Frac(R[[X, Y]]/R) and characteristic-zero iterated partial derivative squarefree pencil lemma (7 declarations; Matsumura 1987)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Zariski & Samuel 1960](https://doi.org/10.1007/978-3-662-29244-0), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


