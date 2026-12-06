# Syntomic

Area `PaperLib.RingTheory.Syntomic` of DeepMind's PaperLib: 13 modules, 217 public theorems, 42 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic/Local` | 30 | Zariski-Local Syntomic Algebras and Ring Homomorphisms |
| `Basic/Permanence` | 12 | Finite Products, Fibrewise Descent, Cohen–Macaulay Permanence, and Separation Witnesses |
| `Basic/Standard` | 25 | Dimensionless Standard Syntomic Algebras and Ring Homomorphisms |
| `CompleteIntersection/Basic` | 10 | Relative Global Complete Intersections and Closed-Fibre Regularity |
| `CompleteIntersection/MiracleFlatness` | 5 | Local Regularity and Unconditional Miracle Flatness |
| `CompleteIntersection/Quotient` | 4 | Fibrewise Regular Quotients, Monic Quotients, and Dual Numbers |
| `CompleteIntersection/SelfExtVanishing` | 11 | Self-Ext Vanishing and Projective Dimension over Complete Intersections |
| `CompleteIntersection/Witnesses` | 5 | Sharp Non-Complete-Intersection and Separation Witnesses |
| `Conormal/Basic` | 23 | Split-Retract and Schanuel Invariance of Conormal Modules |
| `Conormal/Basis` | 4 | Conormal Basis of a Complete-Intersection Presentation |
| `Conormal/Localization` | 6 | Localization and Base-Change Compatibility of Extension Conormal Modules |
| `Cotangent` | 22 | The Naive Cotangent Complex, Smoothness Criteria, and Characteristic-`2` Homology |
| `Locus` | 60 | The Syntomic Locus, Clopen Dimension Decomposition, and Frobenius |

### Zariski-Local Syntomic Algebras and Ring Homomorphisms

`PaperLib.RingTheory.Syntomic.Basic.Local` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Syntomic/Basic/Local.lean) · 30 public theorems · 5 definitions · 603 lines

This module develops Zariski-local syntomic algebras of fixed relative dimension (`Algebra.IsSyntomicOfRelativeDimension`) and general mixed-dimension syntomic algebras and ring homomorphisms (`Algebra.IsSyntomic`, `RingHom.IsSyntomic`), including bridges to `RingHom.Locally`, target-local flatness and finite presentation, smooth-implies-syntomic, and stability under algebra equivalence, base change, localization away, and composition.

**Main declarations**

- `Algebra.IsSyntomicOfRelativeDimension`, `Algebra.isSyntomicOfRelativeDimension_iff`, `RingHom.locally_isStandardSyntomicOfRelativeDimension_algebraMap_iff`, `Algebra.IsSyntomicOfRelativeDimension.trans`
- `Algebra.IsSyntomic`, `Algebra.isSyntomic_iff`, `Algebra.IsSyntomic.trans`, `Algebra.IsSyntomic.of_smooth`
- `RingHom.IsSyntomic`, `RingHom.isSyntomic_iff_locally`, `RingHom.Smooth.isSyntomic`, `RingHom.isSyntomic_propertyIsLocal`, `RingHom.isSyntomic_stableUnderComposition`, `RingHom.isSyntomic_isStableUnderBaseChange`

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*


### Finite Products, Fibrewise Descent, Cohen–Macaulay Permanence, and Separation Witnesses

`PaperLib.RingTheory.Syntomic.Basic.Permanence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Syntomic/Basic/Permanence.lean) · 12 public theorems · 1 definitions · 294 lines

This module proves binary and finite-product characterizations of general syntomic algebras (`Algebra.isSyntomic_prod_iff`, `Algebra.isSyntomic_pi_iff`), the fibrewise criterion and faithfully flat descent for syntomic algebras of fixed relative dimension, Cohen–Macaulay permanence for general syntomic algebras, and mixed-dimension (`ℚ[X] × ℚ`), nodal (`TauCeti.NodeAlgebra ℚ 0`), and non-flat (`ℤ ⧸ (2)`) separation witnesses.

**Main declarations**

- `Algebra.isSyntomic_pi_iff`, `Algebra.IsSyntomic.pi`, `Algebra.isSyntomic_prod_iff`, `Algebra.IsSyntomic.prod`
- `Algebra.isSyntomicOfRelativeDimension_iff_flat_and_finitePresentation_and_fiber`, `Algebra.IsSyntomicOfRelativeDimension.of_tensorProduct_field`, `Algebra.IsSyntomicOfRelativeDimension.of_faithfullyFlat`, `Algebra.IsSyntomic.isCohenMacaulay`
- `Algebra.isSyntomic_rat_polynomial_prod`, `Algebra.not_isSyntomicOfRelativeDimension_rat_polynomial_prod`, `Algebra.not_isStandardSyntomic_rat_polynomial_prod`, `Algebra.isStandardSyntomic_rat_nodeAlgebra_zero`, `Algebra.not_smooth_rat_nodeAlgebra_zero`, `Algebra.not_isSyntomic_int_quotient_span_two`

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*


### Dimensionless Standard Syntomic Algebras and Ring Homomorphisms

`PaperLib.RingTheory.Syntomic.Basic.Standard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Syntomic/Basic/Standard.lean) · 25 public theorems · 2 definitions · 300 lines

This module develops dimensionless standard syntomic algebras (`Algebra.IsStandardSyntomic`) and ring homomorphisms (`RingHom.IsStandardSyntomic`) on top of `TauCeti.Algebra.IsStandardSyntomicOfRelativeDimension`, including étale and standard-smooth chart bridges, uniqueness of relative dimension on nontrivial charts, permanence under composition, base change, and localization away, and Cohen–Macaulay permanence.

**Main declarations**

- `TauCeti.Algebra.IsStandardSyntomicOfRelativeDimension.of_etale`, `TauCeti.Algebra.IsStandardSyntomicOfRelativeDimension.eq_of_nontrivial`
- `Algebra.IsStandardSyntomic`, `Algebra.isStandardSyntomic_iff`, `Algebra.IsStandardSyntomic.of_isStandardSmooth`, `Algebra.IsStandardSyntomic.trans`, `Algebra.IsStandardSyntomic.isCohenMacaulay`
- `RingHom.IsStandardSyntomic`, `RingHom.isStandardSyntomic_stableUnderComposition`, `RingHom.isStandardSyntomic_isStableUnderBaseChange`, `RingHom.isStandardSyntomic_localizationPreserves`

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*


### Relative Global Complete Intersections and Closed-Fibre Regularity

`PaperLib.RingTheory.Syntomic.CompleteIntersection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Syntomic/CompleteIntersection/Basic.lean) · 10 public theorems · 4 definitions · 273 lines

This module introduces relative global complete intersections without assuming flatness over the base ring and develops iterated closed-fibre regular-sequence and flatness lifting over local homomorphisms of Noetherian local rings:

1. **Relative global complete intersections (`Algebra.IsRelativeCompleteIntersection`)**: existence of a finite presentation `S = R[x₁, …, x_{n+c}] ⧸ (f₁, …, f_c)` whose nontrivial prime fibres `p.Fiber S = κ(p) ⊗[R] S` have Krull dimension `n`, together with the one-sided fibre-dimension criterion (`ringKrullDim (p.Fiber S) ≤ n`), finite presentation, arbitrary field-fibre dimension, invariance under algebra isomorphism, base change, and polynomial algebras.
2. **Iterated closed-fibre regularity and flatness** (`Module.Flat.isWeaklyRegular_and_flat_quotient_ofList`, `Module.Flat.isRegular_and_flat_quotient_ofList`): lifting weak regularity (and regularity when all elements lie in `maximalIdeal A`) together with `R`-flatness of the quotient from the closed fibre `N ⧸ ((maximalIdeal R).map (algebraMap R A) • ⊤)` to `N`.

**Main declarations**

- `Algebra.IsRelativeCompleteIntersection`, `Algebra.isRelativeCompleteIntersection_iff`
- `Algebra.Presentation.isRelativeCompleteIntersection`, `Algebra.Presentation.isRelativeCompleteIntersection_of_ringKrullDim_fiber_le`
- `Algebra.IsRelativeCompleteIntersection.finitePresentation`, `Algebra.IsRelativeCompleteIntersection.ringKrullDim_fiber_le`, `Algebra.IsRelativeCompleteIntersection.ringKrullDim_tensorProduct_of_field`, `Algebra.IsRelativeCompleteIntersection.of_algEquiv`, `Algebra.IsRelativeCompleteIntersection.baseChange`, `Algebra.IsRelativeCompleteIntersection.mvPolynomial`, `Algebra.IsRelativeCompleteIntersection.mvPolynomial_fin`
- `Module.Flat.isWeaklyRegular_and_flat_quotient_ofList`, `Module.Flat.isRegular_and_flat_quotient_ofList`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*


### Local Regularity and Unconditional Miracle Flatness

`PaperLib.RingTheory.Syntomic.CompleteIntersection.MiracleFlatness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Syntomic/CompleteIntersection/MiracleFlatness.lean) · 5 public theorems · 0 definitions · 536 lines

This module establishes local regular-sequence criteria and unconditional miracle flatness for complete-intersection presentations:

1. **Field-base local regularity** (`Algebra.Presentation.isRegular_localization_atPrime`): over a field `k`, a finite presentation with `n + c` generators and `c` relations of a `k`-algebra `B` with `ringKrullDim B ≤ n` has relations forming a regular sequence at every prime localization of the polynomial ring.
2. **Noetherian-base local regularity and flatness** (`Algebra.Presentation.isRegular_and_flat_localization_of_isNoetherianRing`): over a Noetherian base ring `R`, the fibre-dimension bound at the single prime `p = q ∩ R` suffices to lift regularity of the relations and deduce `R`-flatness of `Localization.AtPrime q`.
3. **Unconditional miracle flatness and complete-intersection equivalence** (`Algebra.Presentation.flat_of_ringKrullDim_fiber_le`, `Algebra.Presentation.isStandardSyntomicOfRelativeDimension_of_ringKrullDim_fiber_le`, `Algebra.isRelativeCompleteIntersection_iff_isStandardSyntomicOfRelativeDimension`): descending the finite presentation to the finitely generated `ℤ`-subalgebra spanned by its coefficients proves automatic `R`-flatness over an arbitrary commutative base ring `R`, identifying `Algebra.IsRelativeCompleteIntersection n R S` with `TauCeti.Algebra.IsStandardSyntomicOfRelativeDimension n R S`.

**Main declarations**

- `Algebra.Presentation.isRegular_localization_atPrime`
- `Algebra.Presentation.isRegular_and_flat_localization_of_isNoetherianRing`
- `Algebra.Presentation.flat_of_ringKrullDim_fiber_le`
- `Algebra.Presentation.isStandardSyntomicOfRelativeDimension_of_ringKrullDim_fiber_le`
- `Algebra.isRelativeCompleteIntersection_iff_isStandardSyntomicOfRelativeDimension`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*


### Fibrewise Regular Quotients, Monic Quotients, and Dual Numbers

`PaperLib.RingTheory.Syntomic.CompleteIntersection.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Syntomic/CompleteIntersection/Quotient.lean) · 4 public theorems · 2 definitions · 329 lines

This module develops stability of standard syntomic algebras under cutting by fibrewise weakly regular sequences, together with monic polynomial quotients and dual-number algebras:

1. **Single-element and finite-sequence fibrewise regular quotients** (`TauCeti.Algebra.IsStandardSyntomicOfRelativeDimension.quotient_span_singleton`, `TauCeti.Algebra.IsStandardSyntomicOfRelativeDimension.quotient_span_range`): cutting a standard syntomic `R`-algebra of relative dimension `n + c` by `c` elements whose images form a weakly regular sequence on every prime fibre `p.Fiber S` yields a standard syntomic algebra of relative dimension `n`.
2. **Monic polynomial quotients and `AdjoinRoot`** (`Polynomial.Monic.isStandardSyntomicOfRelativeDimension_quotient`, `Polynomial.Monic.isStandardSyntomicOfRelativeDimension_adjoinRoot`): for any commutative ring `R` and monic polynomial `g : Polynomial R`, both `Polynomial R ⧸ Ideal.span {g}` and `AdjoinRoot g` are standard syntomic of relative dimension `0` over `R`.
3. **Dual numbers** (`TauCeti.Algebra.IsStandardSyntomicOfRelativeDimension.dualNumber`, `Algebra.IsRelativeCompleteIntersection.dualNumber`): over any commutative ring `R`, `DualNumber R` is standard syntomic and a relative global complete intersection of relative dimension `0`.

**Main declarations**

- `TauCeti.Algebra.IsStandardSyntomicOfRelativeDimension.quotient_span_singleton`
- `TauCeti.Algebra.IsStandardSyntomicOfRelativeDimension.quotient_span_range`
- `Polynomial.Monic.isStandardSyntomicOfRelativeDimension_quotient`
- `Polynomial.Monic.isStandardSyntomicOfRelativeDimension_adjoinRoot`
- `TauCeti.Algebra.IsStandardSyntomicOfRelativeDimension.dualNumber`
- `Algebra.IsRelativeCompleteIntersection.dualNumber`

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*


### Self-Ext Vanishing and Projective Dimension over Complete Intersections

`PaperLib.RingTheory.Syntomic.CompleteIntersection.SelfExtVanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Syntomic/CompleteIntersection/SelfExtVanishing.lean) · 11 public theorems · 3 definitions · 996 lines

This module formalizes the Avramov–Buchweitz self-`Ext` vanishing criterion for finite projective dimension over local complete intersection rings (`[AB00, Theorem 4.2]`), its Artinian local projectivity and freeness corollaries, and regular-sequence / truncated-polynomial / sharpness witnesses, all proved unconditionally under standard Lean axioms:

1. **Avramov–Buchweitz self-`Ext` criterion**:
- `IsLocalRing.avramovBuchweitz_projectiveDimension_ne_top_of_ext_even_zero`: over a local complete intersection ring `R`, any finitely generated `R`-module `M` satisfying `Ext^{2(n+1)}_R(M, M) = 0` for some `n : ℕ` has finite projective dimension.
2. **Even-degree and Artinian local corollaries**:
- `IsLocalRing.projectiveDimension_ne_top_of_isCompleteIntersection_of_even`: positive even self-`Ext` vanishing gives finite projective dimension.
- `IsLocalRing.projective_of_isCompleteIntersection_of_isArtinianRing_of_ext_even_zero`, `IsLocalRing.free_of_isCompleteIntersection_of_isArtinianRing_of_ext_even_zero`, `IsLocalRing.projective_of_isCompleteIntersection_of_isArtinianRing_of_even`: over an Artinian local complete intersection ring, vanishing of `Ext^{2(n+1)}_R(M, M)` forces `M` to be projective and hence free (via Auslander–Buchsbaum and `depth R = 0`).
3. **Regular-sequence, truncated-polynomial, base-case, and sharpness results**:
- `MvPowerSeries.isRegular_X_powList`: positive coordinate powers `(X_0^{a_0}, …, X_{c-1}^{a_{c-1}})` form a regular sequence in `MvPowerSeries (Fin c) k`.
- `MvPolynomial.isCompleteIntersection_quotient_span_X_pow`: any local ring isomorphic to `k[X_0, …, X_{c-1}] / (X_0^{a_0}, …, X_{c-1}^{a_{c-1}})` (`∀ i, 0 < a i`) is a complete intersection.
- `IsRegularLocalRing.projectiveDimension_ne_top_of_isCompleteIntersection`: every regular local ring is a complete intersection over which every module has finite projective dimension.
- `IsLocalRing.isCompleteIntersection_dualNumber` and `IsLocalRing.dualNumber_residue_not_finite_projectiveDimension`: `DualNumber ℚ` is a complete intersection whose residue module `ℚ` has `Ext^{2(n+1)}(ℚ, ℚ) ≅ ℚ ≠ 0` and infinite projective dimension.
- `IsLocalRing.mvPowerSeries_prod_isCompleteIntersection_odd_selfExt_vanishing_not_finite_pd`: over `R = ℚ[[X_0, X_1]] / (X_0 X_1)`, the cyclic module `M = R / (X_0)` satisfies `Ext^{2k+1}_R(M, M) = 0` for all `k : ℕ`, yet `Ext^{2(n+1)}_R(M, M) ≠ 0` for all `n : ℕ` and `projectiveDimension M = ⊤`, demonstrating sharpness of the even-degree hypothesis.

**Main declarations**

- `IsLocalRing.avramovBuchweitz_projectiveDimension_ne_top_of_ext_even_zero`
- `IsLocalRing.projectiveDimension_ne_top_of_isCompleteIntersection_of_even`
- `IsLocalRing.projective_of_isCompleteIntersection_of_isArtinianRing_of_ext_even_zero`
- `IsLocalRing.free_of_isCompleteIntersection_of_isArtinianRing_of_ext_even_zero`
- `IsLocalRing.projective_of_isCompleteIntersection_of_isArtinianRing_of_even`
- `MvPowerSeries.isRegular_X_powList`
- `MvPolynomial.isCompleteIntersection_quotient_span_X_pow`
- `IsRegularLocalRing.projectiveDimension_ne_top_of_isCompleteIntersection`
- `IsLocalRing.isCompleteIntersection_dualNumber`
- `IsLocalRing.dualNumber_residue_not_finite_projectiveDimension`
- `IsLocalRing.mvPowerSeries_prod_isCompleteIntersection_odd_selfExt_vanishing_not_finite_pd`

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Avramov & Buchweitz 2000](https://doi.org/10.1007/s002220000090), *Support varieties and cohomology over complete intersections*


### Sharp Non-Complete-Intersection and Separation Witnesses

`PaperLib.RingTheory.Syntomic.CompleteIntersection.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Syntomic/CompleteIntersection/Witnesses.lean) · 5 public theorems · 3 definitions · 376 lines

This module constructs explicit `[Nontrivial]` separation witnesses for relative global complete intersections and locally standard syntomic algebras:

1. **Artinian Cohen–Macaulay non-complete-intersection witness over `ℚ`** (`Algebra.mvPolynomial_fin_two_quad_properties`, `Algebra.not_isRelativeCompleteIntersection_mvPolynomial_fin_two_quad`, `Algebra.not_locally_isStandardSyntomic_mvPolynomial_fin_two_quad`): the algebra `ℚ[X₀, X₁] ⧸ (X₀², X₀ X₁, X₁²)` is flat, finitely presented, nontrivial, local, Artinian, and Cohen–Macaulay of Krull dimension `0`, yet is neither a relative global complete intersection nor locally standard syntomic of any relative dimension `n : ℕ`.
2. **`[Nontrivial]` positive and negative witnesses over `ℤ`** (`Algebra.isRelativeCompleteIntersection_dualNumber_int_and_not_isReduced`, `Algebra.not_isRelativeCompleteIntersection_int_quotient_two`): `DualNumber ℤ` is nontrivial, a relative global complete intersection of relative dimension `0`, and non-reduced; `ℤ ⧸ (2)` is nontrivial and fails to be a relative global complete intersection of any dimension.

**Main declarations**

- `Algebra.mvPolynomial_fin_two_quad_properties`
- `Algebra.not_isRelativeCompleteIntersection_mvPolynomial_fin_two_quad`
- `Algebra.not_locally_isStandardSyntomic_mvPolynomial_fin_two_quad`
- `Algebra.isRelativeCompleteIntersection_dualNumber_int_and_not_isReduced`
- `Algebra.not_isRelativeCompleteIntersection_int_quotient_two`

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Split-Retract and Schanuel Invariance of Conormal Modules

`PaperLib.RingTheory.Syntomic.Conormal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Syntomic/Conormal/Basic.lean) · 23 public theorems · 8 definitions · 524 lines

This module formalizes split-retract and Schanuel invariance of conormal modules across arbitrary universe-polymorphic polynomial generator families (Stacks Tag 00S2):

- For arbitrary polynomial generator families `P : Algebra.Generators R S ι` and `Q : Algebra.Generators R S κ`, `Q.toExtension.Cotangent` embeds `S`-linearly as a split direct summand into `P.toExtension.Cotangent × (κ →₀ S)` via `Algebra.Generators.cotangentSplitInj` and `Algebra.Generators.cotangentSplitRetr`.
- Extending a generator family by new variables splits the conormal module as `(P.extend v).toExtension.Cotangent ≃ₗ[S] P.toExtension.Cotangent × (κ →₀ S)` (`Algebra.Generators.cotangentExtendEquiv`), yielding Schanuel's isomorphism `(Q.toExtension.Cotangent × (ι →₀ S)) ≃ₗ[S] (P.toExtension.Cotangent × (κ →₀ S))` (`Algebra.Generators.cotangentProdFinsuppEquiv`).
- Projectivity and flatness over `S` (and flatness over `R` when `S` is `R`-flat), as well as finite generation and finite presentation when `ι, κ` are finite, are independent of the chosen generator family.

**Main declarations**

- `Algebra.Generators.cotangentSplitInj`, `Algebra.Generators.cotangentSplitRetr`, `Algebra.Generators.cotangentSplitRetr_comp_cotangentSplitInj`, `Algebra.Generators.cotangentSplitInj_injective`, `Algebra.Generators.cotangentSplitRetr_surjective`
- `Algebra.Generators.toExtend`, `Algebra.Generators.ofExtend`, `Algebra.Generators.cotangentExtendEquiv`, `Algebra.Generators.cotangentProdFinsuppEquiv`
- `Algebra.Generators.cotangent_projective_iff`, `Algebra.Generators.cotangent_flat_iff`, `Algebra.Generators.cotangent_flat_base_iff`, `Algebra.Generators.cotangent_finite_iff`, `Algebra.Generators.cotangent_finitePresentation_iff`

**Sources**: [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*


### Conormal Basis of a Complete-Intersection Presentation

`PaperLib.RingTheory.Syntomic.Conormal.Basis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Syntomic/Conormal/Basis.lean) · 4 public theorems · 2 definitions · 547 lines

This module proves the complete-intersection conormal basis theorem (Stacks Tag 00SV) by reducing to a finitely generated Noetherian `ℤ`-subalgebra model and applying the extension-localization compatibility lemmas from `PaperLib.RingTheory.Syntomic.Conormal.Localization`:

- Any finite presentation `P : Algebra.Presentation R S ι σ` with `Nat.card ι = n + Nat.card σ` whose prime fibres `p.Fiber S` all have Krull dimension at most `n` has conormal module `P.toExtension.Cotangent` free over `S` on the classes of its defining relations (`Algebra.Presentation.basisCotangent`, `Algebra.Presentation.basisCotangent_apply`, `Algebra.Presentation.free_cotangent`).
- Over a nontrivial `R`-algebra `S`, the ranks satisfy `Module.finrank S P.toExtension.Cotangent = Nat.card σ` and `Module.finrank S P.toExtension.CotangentSpace = n + Nat.card σ` (`Algebra.Presentation.finrank_cotangent`, `Algebra.Presentation.finrank_cotangentSpace`).

**Main declarations**

- `Algebra.Presentation.basisCotangent`, `Algebra.Presentation.basisCotangent_apply`, `Algebra.Presentation.free_cotangent`, `Algebra.Presentation.finrank_cotangent`, `Algebra.Presentation.finrank_cotangentSpace`

**Sources**: [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*


### Localization and Base-Change Compatibility of Extension Conormal Modules

`PaperLib.RingTheory.Syntomic.Conormal.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Syntomic/Conormal/Localization.lean) · 6 public theorems · 1 definitions · 516 lines

This module develops localization and base-change infrastructure for conormal modules of surjective algebra extensions `P : Algebra.Extension R S`, supporting the complete-intersection conormal basis theorem (Stacks Tag 00SV):

- `Algebra.Extension.locAtPrime`: localization of a surjective `R`-algebra extension `P` at a prime `q` of `S`, with kernel-generation and structure-map compatibility (`Algebra.Extension.locAtPrime_algebraMap`, `Algebra.Extension.locAtPrime_span_ker`).
- `Algebra.Extension.bijective_cotangent_of_isWeaklyRegular`: for a weakly regular sequence generating `P.ker`, the classes of the sequence form a basis of `P.Cotangent`.
- `Algebra.Extension.bijective_baseChange_cotangent_locAtPrime`, `Algebra.Extension.bijective_liftBaseChange_ker_of_flat_quotient`, and `Algebra.Extension.bijective_cotangent_of_extension_hom`: base-change compatibility of conormal modules along localizations and flat-quotient extension homomorphisms.

**Main declarations**

- `Algebra.Extension.locAtPrime`, `Algebra.Extension.locAtPrime_algebraMap`, `Algebra.Extension.locAtPrime_span_ker`
- `Algebra.Extension.bijective_cotangent_of_isWeaklyRegular`
- `Algebra.Extension.bijective_baseChange_cotangent_locAtPrime`, `Algebra.Extension.bijective_liftBaseChange_ker_of_flat_quotient`, `Algebra.Extension.bijective_cotangent_of_extension_hom`

**Sources**: [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*


### The Naive Cotangent Complex, Smoothness Criteria, and Characteristic-`2` Homology

`PaperLib.RingTheory.Syntomic.Cotangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Syntomic/Cotangent.lean) · 22 public theorems · 6 definitions · 625 lines

This module completes the naive cotangent complex section (`\label{sec:syntomic-cotangent}`) on top of `PaperLib.RingTheory.Syntomic.Conormal`:

1. **Projectivity, finite presentation, flatness, and exact conormal fibre rank** (`Algebra.IsSyntomic.finitePresentation_cotangent`, `Algebra.IsSyntomic.projective_cotangent`, `Algebra.IsSyntomic.flat_cotangent`, `Algebra.IsSyntomicOfRelativeDimension.finrank_tensorProduct_cotangent_add`, `Algebra.IsSyntomicOfRelativeDimension.eq_of_nontrivial`): for every syntomic `R`-algebra `S` and generator family `Q : Algebra.Generators R S κ`, the conormal module `Q.toExtension.Cotangent` is projective over `S` and flat over `R` (and finitely presented over `S` when `κ` is finite); when `S` has relative dimension `n` and `κ` is finite, every field fibre satisfies `dim_F (F ⊗[S] J/J²) + n = #κ`, forcing uniqueness of relative dimension `n` when `[Nontrivial S]`.
2. **Differential fibre rank bounds and Fitting-ideal smoothness criteria** (`Algebra.IsSyntomicOfRelativeDimension.le_finrank_tensorProduct_kaehlerDifferential`, `Algebra.IsSyntomicOfRelativeDimension.fittingIdeal_kaehlerDifferential_le_iff_not_isSmoothAt`, `Algebra.IsSyntomicOfRelativeDimension.isSmoothAt_iff_finrank_kaehlerDifferential_le`, `Algebra.IsSyntomicOfRelativeDimension.isSmoothAt_iff_finrank_kaehlerDifferential_eq`, `Algebra.IsSyntomicOfRelativeDimension.smooth_iff_fittingIdeal_kaehlerDifferential_eq_top`, `Algebra.IsSyntomicOfRelativeDimension.smooth_iff_forall_finrank_kaehlerDifferential_le`, `Algebra.IsSyntomicOfRelativeDimension.smooth_iff_forall_finrank_kaehlerDifferential_eq`): for `S` syntomic of relative dimension `n` over `R`, every field fibre of `Ω[S⁄R]` has dimension at least `n`, and `Fitt_n(Ω[S⁄R])` cuts out the exact nonsmooth locus locally and globally.
3. **Characteristic-`2` non-vanishing of first naive cotangent homology** (`Algebra.kaehlerDifferentialZModTwoQuotientXSqEquiv`, `Algebra.h1CotangentZModTwoQuotientXSqEquiv`, `Algebra.not_smooth_zmod_two_quotient_X_sq`, `Algebra.zmod_two_quotient_X_sq_cotangent_properties`): over `𝔽₂ = ZMod 2`, `S = 𝔽₂[X] ⧸ (X²)` is nontrivial and standard syntomic of relative dimension `0` with `Ω[S⁄𝔽₂] ≃ₗ[S] S` free of rank `1`, yet `H₁(L_{S/𝔽₂}) ≃ₗ[S] S` is nontrivial and `S` is not smooth over `𝔽₂`.

**Main declarations**

- `Algebra.IsSyntomic.finitePresentation_cotangent`, `Algebra.IsSyntomic.projective_cotangent`, `Algebra.IsSyntomic.flat_cotangent_self`, `Algebra.IsSyntomic.flat_cotangent`, `Algebra.IsSyntomicOfRelativeDimension.finrank_tensorProduct_cotangent_add`, `TauCeti.Algebra.IsStandardSyntomicOfRelativeDimension.finrank_tensorProduct_cotangent_add`, `Algebra.IsSyntomicOfRelativeDimension.eq_of_nontrivial`
- `Algebra.IsSyntomicOfRelativeDimension.le_finrank_tensorProduct_kaehlerDifferential`, `Algebra.IsSyntomicOfRelativeDimension.fittingIdeal_kaehlerDifferential_le_iff_not_isSmoothAt`, `Algebra.IsSyntomicOfRelativeDimension.isSmoothAt_iff_finrank_kaehlerDifferential_le`, `Algebra.IsSyntomicOfRelativeDimension.isSmoothAt_iff_finrank_kaehlerDifferential_eq`, `Algebra.IsSyntomicOfRelativeDimension.smooth_iff_fittingIdeal_kaehlerDifferential_eq_top`, `Algebra.IsSyntomicOfRelativeDimension.smooth_iff_forall_finrank_kaehlerDifferential_le`, `Algebra.IsSyntomicOfRelativeDimension.smooth_iff_forall_finrank_kaehlerDifferential_eq`
- `Algebra.nontrivial_zmod_two_quotient_X_sq`, `Algebra.isStandardSyntomicOfRelativeDimension_zmod_two_quotient_X_sq`, `Algebra.kaehlerDifferentialZModTwoQuotientXSqEquiv`, `Algebra.h1CotangentZModTwoQuotientXSqEquiv`, `Algebra.nontrivial_h1Cotangent_zmod_two_quotient_X_sq`, `Algebra.not_smooth_zmod_two_quotient_X_sq`, `Algebra.zmod_two_quotient_X_sq_cotangent_properties`

**Sources**: [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*


### The Syntomic Locus, Clopen Dimension Decomposition, and Frobenius

`PaperLib.RingTheory.Syntomic.Locus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Syntomic/Locus.lean) · 60 public theorems · 5 definitions · 937 lines

This module develops pointwise syntomicity (`Algebra.IsSyntomicAtOfRelativeDimension`, `Algebra.IsSyntomicAt`), Zariski openness, Fitting-ideal smooth-locus description, and clopen relative-dimension decomposition of `Algebra.syntomicLocus`, and the standard syntomicity of polynomial coordinate-power maps (`Polynomial.expand`, `MvPolynomial.expand`) and the absolute Frobenius endomorphism (`frobenius`) on `MvPolynomial ι (ZMod p)` (along with its non-smoothness and non-étaleness in positive dimension).

**Main declarations**

- `Algebra.IsSyntomicAtOfRelativeDimension`, `Algebra.IsSyntomicAt`, `Algebra.syntomicLocusOfRelativeDimension`, `Algebra.syntomicLocus`.
- `Algebra.isOpen_syntomicLocusOfRelativeDimension`, `Algebra.isOpen_syntomicLocus`, `Algebra.basicOpen_subset_syntomicLocusOfRelativeDimension_iff`, `Algebra.basicOpen_subset_syntomicLocus_iff`, `Algebra.syntomicLocus_eq_univ_iff`, `Algebra.smoothLocus_eq_compl_zeroLocus_fittingIdeal`.
- `Algebra.disjoint_syntomicLocusOfRelativeDimension`, `Algebra.isClopen_syntomicLocusOfRelativeDimension`, `Algebra.finite_nonempty_syntomicLocusOfRelativeDimension`, `Algebra.existsUnique_isSyntomicOfRelativeDimension_of_preconnectedSpace`, `Algebra.exists_rat_nodeAlgebra_syntomicAt_and_not_isSmoothAt`, `Algebra.syntomicLocus_int_quotient_span_two_eq_empty`.
- `Polynomial.isStandardSyntomicOfRelativeDimension_expand`, `MvPolynomial.isStandardSyntomicOfRelativeDimension_expand`, `MvPolynomial.isStandardSyntomicOfRelativeDimension_frobenius_zmod`, `MvPolynomial.not_smooth_frobenius_zmod`, `MvPolynomial.not_etale_frobenius_zmod`.

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*


