# Geometrically

Area `PaperLib.AlgebraicGeometry.Geometrically` of DeepMind's PaperLib: 7 modules, 184 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ClosureReduction` | 41 | Closure Reductions and Field Criteria for Geometric Scheme Properties |
| `Connected` | 31 | Geometrically Connected Algebras, Rational Points, and Fiber Products |
| `GaloisComponents` | 10 | Galois Transitivity on Geometric Components and the Smooth Rational-Point Criterion |
| `Irreducible` | 47 | Geometrically Irreducible Algebras, Prime-Nilradical Criteria, and Permanence |
| `Reduced` | 22 | Geometrically Reduced Algebras, Scheme Equivalence, and Noetherian-Free Fiber Products |
| `Regular` | 21 | Geometrically Regular Morphisms and Grothendieck's Smoothness Criterion |
| `SeparableBaseChange` | 12 | Separable Base Change of Normal Schemes and Geometric Irreducibility of Normalization |

### Closure Reductions and Field Criteria for Geometric Scheme Properties

`PaperLib.AlgebraicGeometry.Geometrically.ClosureReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Geometrically/ClosureReduction.lean) · 41 public theorems · 8 definitions · 935 lines

Field-extension reduction theorems for an arbitrary scheme morphism `f : X ⟶ Spec (.of k)` over a field `k` (with zero finiteness, quasi-compactness, or reducedness hypotheses on `X`):

1. **Purely inseparable base change** (`\label{prop:geom-purely-inseparable-univ-homeo}`): universal homeomorphisms `Spec K ⟶ Spec k` and pullback component equivalences.
2. **Separable and algebraic closure criteria** (`\label{thm:geom-closure-connected-irreducible}`): descent along surjective and dominant maps; unconditional criteria over separably closed fields; 4-way `List.TFAE` theorems over `k`; and global fiberwise criteria over any base scheme `S`.
3. **Perfection and perfect-field criteria** (`\label{thm:geom-closure-reduced-integral}`): 5-way `List.TFAE` for `GeometricallyReduced` (`IsReduced X` over `PerfectField k`) and 4-way `List.TFAE` for `GeometricallyIntegral` (`IsIntegral X` over `IsAlgClosed k`, and `IsReduced X ∧ GeometricallyIrreducible f` over `PerfectField k`).

**Main declarations**

- `AlgebraicGeometry.isUniversalHomeomorphism_Spec_of_isPurelyInseparable`, `AlgebraicGeometry.connectedComponentsHomeomorphOfIsPullbackPurelyInseparable`, `AlgebraicGeometry.irreducibleComponentsEquivOfIsPullbackPurelyInseparable`
- `AlgebraicGeometry.GeometricallyConnected.of_comp_of_surjective`, `AlgebraicGeometry.GeometricallyConnected.of_comp_isDominant`, `AlgebraicGeometry.bijOn_preimage_isClopen_of_isSepClosed`, `AlgebraicGeometry.geometricallyIrreducible_iff_irreducibleSpace_of_isSepClosed`, `AlgebraicGeometry.geometricallyConnected_iff_connectedSpace_of_isSepClosed`, `AlgebraicGeometry.GeometricallyConnected.tfae_over_field`, `AlgebraicGeometry.GeometricallyIrreducible.tfae_over_field`
- `AlgebraicGeometry.GeometricallyReduced.tfae_over_field`, `AlgebraicGeometry.geometricallyReduced_iff_isReduced_of_perfectField`, `AlgebraicGeometry.GeometricallyIntegral.tfae_over_field`, `AlgebraicGeometry.geometricallyIntegral_iff_isIntegral_of_isAlgClosed`, `AlgebraicGeometry.geometricallyIntegral_iff_of_perfectField`

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


### Geometrically Connected Algebras, Rational Points, and Fiber Products

`PaperLib.AlgebraicGeometry.Geometrically.Connected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Geometrically/Connected.lean) · 31 public theorems · 1 definitions · 926 lines

Commutative-algebraic geometric connectedness (`Algebra.IsGeometricallyConnected`), its equivalence with `AlgebraicGeometry.GeometricallyConnected`, permanence under injective maps over a field, tensor products over a field, and polynomial extensions over any commutative ring, and rational or purely inseparable point criteria for geometric connectedness and fiber products over a field (with **zero** finiteness, quasi-compactness, or reducedness hypotheses):

1. **Geometrically connected algebras** (`\label{def:geom-connected-algebra}`): `Algebra.IsGeometricallyConnected R A`, universe-polymorphic field base change `Algebra.IsGeometricallyConnected.connectedSpace_tensorProduct`, and residue-field closure criteria.
2. **Affine bridge, idempotents, and permanence** (`\label{thm:geom-connected-algebra-bridge}`): `AlgebraicGeometry.geometricallyConnected_Spec_iff`, idempotent characterization, 4-way `List.TFAE` over fields, separably/algebraically closed criteria, injective descent, tensor products across arbitrary universes, and `MvPolynomial σ A` / `A[X]` over any `CommRing R`.
3. **Rational points and fiber products** (`\label{thm:geom-connected-rational-point}`): geometrically connected point, purely inseparable residue field, and `k`-rational section criteria, plus connectedness and geometric connectedness of `pullback f g` over `Spec (.of k)`.
4. **Nontrivial witnesses**: `ℚ[X]` and `(AdjoinRoot (X ^ 2 + 1 : ℚ[X]))[X]` over `ℚ`.

**Main declarations**

- `Algebra.IsGeometricallyConnected`, `Algebra.isGeometricallyConnected_iff`, `Algebra.IsGeometricallyConnected.connectedSpace_tensorProduct`, `Algebra.isGeometricallyConnected_iff_forall_algebraicClosure_residueField`, `Algebra.isGeometricallyConnected_iff_forall_separableClosure_residueField`, `Algebra.IsGeometricallyConnected.self`, `Algebra.IsGeometricallyConnected.connectedSpace`
- `AlgebraicGeometry.geometricallyConnected_Spec_iff`, `AlgebraicGeometry.geometricallyConnected_specAlgebraMap_iff`, `AlgebraicGeometry.instGeometricallyConnectedSpecMapAlgebraMap`, `AlgebraicGeometry.instGeometricallyConnectedSpecAlgebraMap`
- `Algebra.isGeometricallyConnected_iff_nontrivial_and_idempotent`, `Algebra.IsGeometricallyConnected.tfae_over_field`, `Algebra.isGeometricallyConnected_iff_connectedSpace_algebraicClosure`, `Algebra.isGeometricallyConnected_iff_connectedSpace_separableClosure`, `Algebra.isGeometricallyConnected_iff_nontrivial_and_idempotent_separableClosure`, `Algebra.isGeometricallyConnected_iff_connectedSpace_of_isSepClosed`, `Algebra.IsGeometricallyConnected.of_isSepClosed`, `Algebra.isGeometricallyConnected_iff_connectedSpace_of_isAlgClosed`, `Algebra.IsGeometricallyConnected.of_injective`, `Algebra.IsGeometricallyConnected.tensorProduct`, `Algebra.IsGeometricallyConnected.mvPolynomial`, `Algebra.IsGeometricallyConnected.polynomial`
- `AlgebraicGeometry.GeometricallyConnected.of_geometricallyConnected_fromSpecResidueField`, `AlgebraicGeometry.GeometricallyConnected.of_isPurelyInseparable_residueField`, `AlgebraicGeometry.isIso_fromSpecResidueField_comp_of_section`, `AlgebraicGeometry.GeometricallyConnected.of_section`, `AlgebraicGeometry.GeometricallyConnected.connectedSpace_pullback_of_field`, `AlgebraicGeometry.GeometricallyConnected.connectedSpace_pullback_of_field'`, `AlgebraicGeometry.connectedSpace_pullback_of_geometricallyConnected_fromSpecResidueField`, `AlgebraicGeometry.connectedSpace_pullback_of_section`, `AlgebraicGeometry.GeometricallyConnected.pullback_comp_of_field`, `AlgebraicGeometry.GeometricallyConnected.pullback_snd_comp_of_field`, `AlgebraicGeometry.geometricallyConnected_pullback_of_fromSpecResidueField`, `AlgebraicGeometry.geometricallyConnected_pullback_of_section`
- `AlgebraicGeometry.rat_quadratic_geometricallyReduced_not_geometricallyConnected`, `AlgebraicGeometry.ratFunc_zmod2_geometricallyIrreducible_not_geometricallyReduced`, `AlgebraicGeometry.rat_polynomial_geometricallyConnected_witness`, `AlgebraicGeometry.rat_quadratic_connected_not_isGeometricallyConnected_witness`

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


### Galois Transitivity on Geometric Components and the Smooth Rational-Point Criterion

`PaperLib.AlgebraicGeometry.Geometrically.GaloisComponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Geometrically/GaloisComponents.lean) · 10 public theorems · 9 definitions · 942 lines

Finiteness, degree bounds, generic-point projection, surjectivity, and Galois transitivity on irreducible components of `X ×_{Spec k} Spec E` over finite Galois extensions `E / k`, together with the domain geometric-stalk and smooth rational-point criteria for geometric irreducibility and `[Nontrivial]` positive and singular rational-point counterexample witnesses:

1. **Finite Galois action on irreducible components** (`\label{thm:geom-irreducible-galois-components}`(2)): over a finite Galois extension `E / k` of an irreducible `k`-scheme `X`, every irreducible component `Z` of `X_E` surjects onto `X` with generic point over `genericPoint X`, `1 ≤ Nat.card (irreducibleComponents ↥X_E) ≤ Module.finrank k E`, and `E ≃ₐ[k] E` acts transitively on `irreducibleComponents ↥X_E` via Galois norms and prime avoidance.
2. **Domain geometric-stalk and smooth rational-point criteria + witnesses** (`\label{thm:geom-irreducible-galois-components}`(3)): `AlgebraicGeometry.geometricallyIrreducible_of_section_isDomain_stalk`, `AlgebraicGeometry.geometricallyIrreducible_of_section_mem_smoothLocus`, the smooth `ℚ`-section witness on `Spec ℚ[X]`, and the singular `ℚ`-point counterexample `Spec (ℚ[U, V] / (U^2 + V^2)) ⟶ Spec ℚ`.

**Main declarations**

- `AlgebraicGeometry.pullback_fst_genericPoint_mem_irreducibleComponents`, `AlgebraicGeometry.image_pullback_fst_irreducibleComponent_eq_univ`, `AlgebraicGeometry.finite_irreducibleComponents_pullback_galois`, `AlgebraicGeometry.instFiniteIrreducibleComponentsPullbackGalois`, `AlgebraicGeometry.one_le_natCard_irreducibleComponents_pullback_galois`, `AlgebraicGeometry.natCard_irreducibleComponents_pullback_galois_le_finrank`, `AlgebraicGeometry.exists_smul_eq_irreducibleComponents_pullback_galois`, `AlgebraicGeometry.instIsPretransitiveBaseChangeFieldIrreducibleComponents`
- `AlgebraicGeometry.geometricallyIrreducible_of_section_isDomain_stalk`, `AlgebraicGeometry.geometricallyIrreducible_of_section_mem_smoothLocus`, `AlgebraicGeometry.rat_polynomial_smooth_section_geometricallyIrreducible`, `AlgebraicGeometry.rat_sumOfSquares_integral_section_not_geometricallyIrreducible`

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


### Geometrically Irreducible Algebras, Prime-Nilradical Criteria, and Permanence

`PaperLib.AlgebraicGeometry.Geometrically.Irreducible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Geometrically/Irreducible.lean) · 47 public theorems · 5 definitions · 793 lines

Commutative-algebraic geometric irreducibility (`Algebra.IsGeometricallyIrreducible`), its equivalence with scheme-theoretic `AlgebraicGeometry.GeometricallyIrreducible`, prime-nilradical and separable/algebraic closure characterizations, hierarchy bridge to `Algebra.IsGeometricallyConnected`, dominant and injective descent over fields, localization permanence away from the nilradical, tensor-product stability over fields, and multivariate or univariate polynomial permanence over arbitrary commutative rings:

1. **Geometrically irreducible algebras** (`\label{def:geom-irreducible-algebra}`): `Algebra.IsGeometricallyIrreducible R A`, universe-polymorphic field base change `Algebra.IsGeometricallyIrreducible.irreducibleSpace_tensorProduct`, and residue-field closure criteria.
2. **Affine bridge, prime nilradicals, and permanence** (`\label{thm:geom-irreducible-algebra-bridge}`): `AlgebraicGeometry.geometricallyIrreducible_Spec_iff`, `Algebra.IsGeometricallyIrreducible.isGeometricallyConnected`, prime-nilradical characterization, 4-way `List.TFAE` over fields, separably/algebraically closed criteria, dominant and injective descent, localization permanence away from `nilradical A`, tensor products over fields across arbitrary universes, and `MvPolynomial σ A` / `A[X]` over any `CommRing R`.
3. **Functorial left actions of field automorphisms** (`\label{thm:geom-irreducible-galois-components}`(1)): `AlgebraicGeometry.baseChangeSection`, `AlgebraicGeometry.baseChangeFieldAut`, and the induced left `MulAction (L ≃ₐ[k] L)` structures on `↥(X ×_{Spec k} Spec L)`, `irreducibleComponents`, and `ConnectedComponents`, compatible with projections to `X` and `ConnectedComponents X`.
4. **Nontrivial witnesses**: `ℚ[X]` (positive) and `(AdjoinRoot (X ^ 2 + 1 : ℚ[X]))[X]` (negative, integral and connected yet not geometrically irreducible over `ℚ`).

**Main declarations**

- `RingHom.nilradical_eq_comap_of_ker_le_nilradical`, `Algebra.TensorProduct.ker_lTensor_quotientMk_le_nilradical`
- `Algebra.IsGeometricallyIrreducible`, `Algebra.isGeometricallyIrreducible_iff`, `Algebra.IsGeometricallyIrreducible.irreducibleSpace_tensorProduct`, `Algebra.IsGeometricallyIrreducible.connectedSpace_tensorProduct`, `Algebra.IsGeometricallyIrreducible.isGeometricallyConnected`, `Algebra.isGeometricallyIrreducible_iff_forall_algebraicClosure_residueField`, `Algebra.isGeometricallyIrreducible_iff_forall_separableClosure_residueField`, `Algebra.IsGeometricallyIrreducible.self`, `Algebra.IsGeometricallyIrreducible.irreducibleSpace`
- `AlgebraicGeometry.geometricallyIrreducible_Spec_iff`, `AlgebraicGeometry.geometricallyIrreducible_specAlgebraMap_iff`, `AlgebraicGeometry.instGeometricallyIrreducibleSpecMapAlgebraMap`, `AlgebraicGeometry.instGeometricallyIrreducibleSpecAlgebraMap`
- `Algebra.isGeometricallyIrreducible_iff_isPrime_nilradical`, `Algebra.IsGeometricallyIrreducible.tfae_over_field`, `Algebra.isGeometricallyIrreducible_field_iff_separableClosure`, `Algebra.isGeometricallyIrreducible_field_iff_algebraicClosure`, `Algebra.isGeometricallyIrreducible_field_iff_isPrime_nilradical_separableClosure`, `Algebra.isGeometricallyIrreducible_iff_irreducibleSpace_of_isSepClosed`, `Algebra.IsGeometricallyIrreducible.of_isSepClosed`, `Algebra.isGeometricallyIrreducible_iff_irreducibleSpace_of_isAlgClosed`
- `Algebra.IsGeometricallyIrreducible.of_denseRange_comap`, `Algebra.IsGeometricallyIrreducible.of_injective`, `Algebra.IsGeometricallyIrreducible.of_isLocalization_disjoint_nilradical`, `Algebra.IsGeometricallyIrreducible.localization_of_disjoint_nilradical`, `Algebra.IsGeometricallyIrreducible.of_isLocalization_of_isDomain`, `Algebra.IsGeometricallyIrreducible.fractionRing`, `Algebra.IsGeometricallyIrreducible.tensorProduct`, `Algebra.IsGeometricallyIrreducible.mvPolynomial`, `Algebra.IsGeometricallyIrreducible.polynomial`
- `AlgebraicGeometry.baseChangeSection`, `AlgebraicGeometry.baseChangeFieldAut`, `AlgebraicGeometry.instMulActionBaseChangeFieldCarrier`, `AlgebraicGeometry.irreducibleComponentsBaseChangeFieldAut`, `AlgebraicGeometry.instMulActionBaseChangeFieldIrreducibleComponents`, `AlgebraicGeometry.connectedComponentsBaseChangeFieldAut`, `AlgebraicGeometry.instMulActionBaseChangeFieldConnectedComponents`
- `Algebra.rat_polynomial_isGeometricallyIrreducible_witness`, `Algebra.rat_quadratic_irreducible_not_isGeometricallyIrreducible_witness`

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


### Geometrically Reduced Algebras, Scheme Equivalence, and Noetherian-Free Fiber Products

`PaperLib.AlgebraicGeometry.Geometrically.Reduced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Geometrically/Reduced.lean) · 22 public theorems · 1 definitions · 905 lines

This module establishes the equivalence between commutative-algebraic geometric reducedness (`Algebra.IsGeometricallyReduced`) and scheme-theoretic geometric reducedness (`AlgebraicGeometry.GeometricallyReduced`) over an arbitrary commutative base ring, proves permanence of geometrically reduced algebras under localization and multivariate or univariate polynomial extensions, and establishes reducedness, geometric reducedness, integrality, and geometric integrality of fiber products of schemes over a field with **no** locally Noetherian or finiteness assumptions.

**Main declarations**

- `Algebra.IsGeometricallyReduced.self`, `Algebra.IsGeometricallyReduced.of_isLocalization`, `Algebra.IsGeometricallyReduced.localization`, `Algebra.IsGeometricallyReduced.localizationAway`, `Algebra.IsGeometricallyReduced.localizationAtPrime`: identity and localization permanence of geometrically reduced algebras over any commutative ring.
- `Algebra.IsGeometricallyReduced.mvPolynomial`, `Algebra.IsGeometricallyReduced.polynomial`: multivariate and univariate polynomial permanence of geometrically reduced algebras over any commutative ring.
- `Algebra.isGeometricallyReduced_iff_forall_field_tensorProduct`: universal field-base-change characterization of `Algebra.IsGeometricallyReduced R A`.
- `AlgebraicGeometry.geometricallyReduced_Spec_iff`, `AlgebraicGeometry.geometricallyReduced_specAlgebraMap_iff`, `AlgebraicGeometry.instGeometricallyReducedSpecMapAlgebraMap`, `AlgebraicGeometry.instGeometricallyReducedSpecAlgebraMap`: equivalence of `GeometricallyReduced` on `Spec A ⟶ Spec R` with `Algebra.IsGeometricallyReduced R A`.
- `AlgebraicGeometry.geometricallyReduced_iff_forall_affineOpens`, `AlgebraicGeometry.geometricallyReduced_over_iff_forall_affineOpens`, `AlgebraicGeometry.geometricallyReduced_iff_forall_isAffine_openCover`, `AlgebraicGeometry.geometricallyReduced_iff_exists_isAffine_openCover`: affine-open and affine-cover characterizations of `GeometricallyReduced` over `Spec R`.
- `AlgebraicGeometry.GeometricallyReduced.isReduced_pullback_of_field`, `AlgebraicGeometry.GeometricallyReduced.isReduced_pullback_of_field'`, `AlgebraicGeometry.instIsReducedPullbackOfFieldLeft`, `AlgebraicGeometry.instIsReducedPullbackOfFieldRight`, `AlgebraicGeometry.GeometricallyReduced.pullback_comp_of_field`, `AlgebraicGeometry.GeometricallyReduced.pullback_snd_comp_of_field`: Noetherian-free reducedness and geometric reducedness of fiber products over a field.
- `AlgebraicGeometry.isReduced_pullback_of_perfectField`, `AlgebraicGeometry.geometricallyReduced_pullback_of_perfectField`, `AlgebraicGeometry.instIsReducedPullbackOfPerfectField`: Noetherian-free reducedness and geometric reducedness of fiber products over a perfect field.
- `AlgebraicGeometry.GeometricallyIntegral.isIntegral_pullback_of_field`, `AlgebraicGeometry.GeometricallyIntegral.isIntegral_pullback_of_field'`, `AlgebraicGeometry.instIsIntegralPullbackOfFieldLeft`, `AlgebraicGeometry.instIsIntegralPullbackOfFieldRight`, `AlgebraicGeometry.GeometricallyIntegral.pullback_comp_of_field`, `AlgebraicGeometry.GeometricallyIntegral.pullback_snd_comp_of_field`: Noetherian-free integrality and geometric integrality of fiber products over a field.
- `AlgebraicGeometry.nontrivial_Spec_mvPolynomial_nat`, `AlgebraicGeometry.not_isLocallyNoetherian_Spec_mvPolynomial_nat`, `AlgebraicGeometry.instGeometricallyIrreducibleSpecMvPolynomial`, `AlgebraicGeometry.instGeometricallyIntegralSpecMvPolynomial`, `AlgebraicGeometry.nonNoetherian_mvPolynomial_pullback_isIntegral`, `AlgebraicGeometry.imperfect_polynomial_curve_pullback_not_isReduced`: nontrivial non-Noetherian positive witness and imperfect-field negative witness.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


### Geometrically Regular Morphisms and Grothendieck's Smoothness Criterion

`PaperLib.AlgebraicGeometry.Geometrically.Regular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Geometrically/Regular.lean) · 21 public theorems · 2 definitions · 842 lines

Geometrically regular morphisms of schemes (`AlgebraicGeometry.GeometricallyRegular`), their permanence, Zariski locality, hierarchy implications, flat regularity ascent, commutative-algebra bridges to `TauCeti.Excellence.GeometricallyRegular`, Grothendieck's 5-way TFAE characterizing smoothness of morphisms locally of finite type over a field via geometric regularity and purely inseparable or perfect-closure base change, and the global fiberwise smoothness criterion for flat morphisms locally of finite presentation.

**Main declarations**

- `AlgebraicGeometry.Iso.isRegular_iff`, `AlgebraicGeometry.instIsClosedUnderIsomorphismsIsRegular`: isomorphism invariance of `TauCeti.AlgebraicGeometry.IsRegular`.
- `AlgebraicGeometry.GeometricallyRegular`, `AlgebraicGeometry.geometricallyRegular_iff`, `AlgebraicGeometry.GeometricallyRegular.eq_geometrically`: the morphism property testing `TauCeti.AlgebraicGeometry.IsRegular` on all geometric fibers over fields, with base-change stability, Zariski locality on source and target, hierarchy instances (`Smooth`, `Etale`, `IsOpenImmersion`, `IsIso` $\Rightarrow$ `GeometricallyRegular` $\Rightarrow$ `GeometricallyNormal`, `GeometricallyReduced`, and with `GeometricallyConnected` $\Rightarrow$ `GeometricallyIntegral`), and flat ascent `AlgebraicGeometry.GeometricallyRegular.isRegular_of_flat`.
- `Excellence.GeometricallyRegular.isGeometricallyReduced`, `Excellence.GeometricallyRegular.isRegularRing_tensorProduct_of_isPurelyInseparable_of_isNoetherian` and `Excellence.smooth_iff_geometricallyRegular_of_finiteType`: commutative-algebra regularity under arbitrary purely inseparable extensions, geometric reducedness, and Grothendieck's affine smoothness criterion.
- `AlgebraicGeometry.GeometricallyRegular.geometricallyRegular_algebra`, `AlgebraicGeometry.geometricallyRegular_Spec_iff_of_finiteType`, `AlgebraicGeometry.smooth_Spec_iff_geometricallyRegular`, `AlgebraicGeometry.GeometricallyRegular.tfae_smooth_of_locallyOfFiniteType`, `AlgebraicGeometry.smooth_iff_geometricallyRegular_of_locallyOfFiniteType`, `AlgebraicGeometry.smooth_iff_isRegular_algebraicClosure_of_locallyOfFiniteType`, `AlgebraicGeometry.smooth_iff_isRegular_perfectClosure_of_locallyOfFiniteType`, `AlgebraicGeometry.smooth_iff_geometricallyRegular`: affine bridges, 5-way scheme TFAE over a field, and the global flat finitely presented smoothness criterion.
- `AlgebraicGeometry.geometricallyRegular_Spec_polynomial`, `AlgebraicGeometry.exists_nontrivial_isRegular_not_geometricallyRegular`: explicit `[Nontrivial]` positive and sharpness witnesses (in particular, $\mathrm{Spec}(L[Y]) \to \mathrm{Spec}(k)$ for $k = \mathbb{F}_2(t)$ and $L = k[x]/(x^2 - t)$ is regular and locally of finite type, yet neither geometrically regular nor smooth).

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*


### Separable Base Change of Normal Schemes and Geometric Irreducibility of Normalization

`PaperLib.AlgebraicGeometry.Geometrically.SeparableBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Geometrically/SeparableBaseChange.lean) · 12 public theorems · 8 definitions · 747 lines

This module develops two structural theorems for geometric properties of schemes over fields:

1. **Separable field base change preserves normality** (Stacks Tag 0C3M): every separable field extension `L / k` is ind-étale (`TauCeti.Algebra.IndEtale.of_isSeparable`), so base change of any normal `k`-scheme along `Spec L ⟶ Spec k` remains normal with zero Noetherian or finiteness hypotheses. Combined with local Noetherianity of base change (either for `LocallyOfFiniteType` morphisms over an arbitrary field extension, or for locally Noetherian schemes over a finite extension), this yields integrality of separable base changes of normal geometrically connected schemes and the equivalence `GeometricallyIrreducible f ↔ GeometricallyConnected f` for normal `k`-schemes locally of finite type over `k`.
2. **Geometric irreducibility of absolute normalization**: for any integral scheme `W` and morphism `f : W ⟶ Spec (.of l)` over a field `l` (with zero Noetherian or finiteness assumptions), the normalization composite `W.fromNormalization ≫ f : W.normalization ⟶ Spec (.of l)` is geometrically irreducible if and only if `f` is geometrically irreducible.

**Main declarations**

- `TauCeti.Algebra.IndEtale.of_isSeparable`
- `AlgebraicGeometry.isNormalScheme_of_isPullback_of_isSeparable`, `AlgebraicGeometry.isNormalScheme_pullback_of_isSeparable`
- `AlgebraicGeometry.isLocallyNoetherian_of_isPullback_of_locallyOfFiniteType`, `AlgebraicGeometry.isLocallyNoetherian_pullback_of_locallyOfFiniteType`, `AlgebraicGeometry.isLocallyNoetherian_of_isPullback_of_finiteDimensional`, `AlgebraicGeometry.isLocallyNoetherian_pullback_of_finiteDimensional`
- `AlgebraicGeometry.isIntegral_of_isPullback_of_isNormalScheme_of_isSeparable`, `AlgebraicGeometry.isIntegral_pullback_of_locallyOfFiniteType_of_isNormalScheme`, `AlgebraicGeometry.isIntegral_pullback_of_finiteDimensional_of_isNormalScheme`
- `AlgebraicGeometry.geometricallyIrreducible_iff_geometricallyConnected_of_isNormalScheme`, `AlgebraicGeometry.geometricallyIrreducible_of_geometricallyConnected_of_isNormalScheme`
- `AlgebraicGeometry.geometricallyIrreducible_fromNormalization_comp_iff`, `AlgebraicGeometry.geometricallyIrreducible_fromNormalization_comp`, `AlgebraicGeometry.geometricallyConnected_fromNormalization_comp`

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


