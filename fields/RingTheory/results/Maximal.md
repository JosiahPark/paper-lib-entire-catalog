# Maximal

Area `PaperLib.RingTheory.Maximal` of DeepMind's PaperLib: 3 modules, 117 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EntireHasseWronskianInterop/EntireWronskianBridge` | 45 | Entire Power Series, Generalized Hasse Wronskians, and Maximal Ideal Bridge |
| `JacobsonPrimeAvoidance/SemilocalPrimeAvoidance` | 25 | Jacobson Radical, Prime Avoidance, Semilocal CRT, and Residue-Field Finiteness |
| `PowerSeriesMaxSpecFormalInterop/FormalGroupPowerSeriesMaximalSpectrumBridge` | 47 | Formal Group Automorphisms, Power Series Jacobson Radicals, and Maximal Spectrum Bridge |

### Entire Power Series, Generalized Hasse Wronskians, and Maximal Ideal Bridge

`PaperLib.RingTheory.Maximal.EntireHasseWronskianInterop.EntireWronskianBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Maximal/EntireHasseWronskianInterop/EntireWronskianBridge.lean) · 45 public theorems · 5 definitions · 663 lines

This module bridges the subalgebra and maximal-ideal theory of entire univariate power series over normed rings (`PowerSeries.IsEntire.subring`) with multivariate generalized Hasse Wronskians (`MvPolynomial.genWronskian`) and univariate Hasse Wronskians (`Polynomial.hasseWronskian`) under quotients by maximal ideals and evaluation homomorphisms.

**Main definitions**

- `Topology.EntireWronskianDoubleBundleInterop.entireSubalgebra`: the `S`-subalgebra of `R⟦X⟧` consisting of entire power series over a normed `S`-algebra `R`.
- `Topology.EntireWronskianDoubleBundleInterop.entireConstantCoeff`: the surjective constant coefficient ring homomorphism `PowerSeries.IsEntire.subring R →+* R` whose kernel is `(X)`.
- `Topology.EntireWronskianDoubleBundleInterop.constantMaximalIdeal`: the pullback ideal `m.comap (entireConstantCoeff R)` on `PowerSeries.IsEntire.subring R` for any `m : Ideal R`.
- `Topology.EntireWronskianDoubleBundleInterop.constantMaximalIdealQuotientRingEquiv`: the residue-ring isomorphism `(PowerSeries.IsEntire.subring R ⧸ constantMaximalIdeal m) ≃+* R ⧸ m`.

**Main results**

- `Topology.EntireWronskianDoubleBundleInterop.isEntire_iff_forall_pos_restricted`, `Topology.EntireWronskianDoubleBundleInterop.entireSubring_eq_iInf_isRestricted`, `Topology.EntireWronskianDoubleBundleInterop.entireSubring_hasseDeriv_mem`: intersection characterization of entire series via positive-radius restricted subrings and Hasse-derivative stability.
- `Topology.EntireWronskianDoubleBundleInterop.isEntire_subring_constantMaximal_mem` and `Topology.EntireWronskianDoubleBundleInterop.not_X_mem_jacobson_entireSubring`: maximal-ideal correspondence at the origin and failure of `X` to lie in the Jacobson radical of entire series over an ultrametric normed field.
- `Topology.EntireWronskianDoubleBundleInterop.genWronskian_linearDep_vanish_simp`, `Topology.EntireWronskianDoubleBundleInterop.genWronskian_map_linearDep_vanish`, `Topology.EntireWronskianDoubleBundleInterop.genWronskian_quotient_linearDep_vanish`: vanishing of generalized Hasse Wronskians under linear dependence over domains and quotients.
- `Topology.EntireWronskianDoubleBundleInterop.genWronskian_eval_maximalIdeal_crit`, `Topology.EntireWronskianDoubleBundleInterop.genWronskian_eval_entireConstantMaximal_crit`, `Topology.EntireWronskianDoubleBundleInterop.genWronskian_evalAt_entire_eq`, and `Topology.EntireWronskianDoubleBundleInterop.hasseWronskian_eval_maximalIdeal_crit`: sharp evaluation criteria modulo maximal ideals of characteristic-zero residue field and commutation with `PowerSeries.IsEntire.evalAtHom`.

**Sources**: [Hasse & Schmidt 1937](https://doi.org/10.1515/crll.1937.177.215), *Noch eine Begründung der Theorie der höheren Differentialquotienten in einem algebraischen Funktionenkörper einer Unbestimmten*; [Schmidt 1939](https://doi.org/10.1007/bf01580274), *Zur arithmetischen Theorie der algebraischen Funktionen. II. Allgemeine Theorie der Weierstraßpunkte*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Jacobson Radical, Prime Avoidance, Semilocal CRT, and Residue-Field Finiteness

`PaperLib.RingTheory.Maximal.JacobsonPrimeAvoidance.SemilocalPrimeAvoidance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Maximal/JacobsonPrimeAvoidance/SemilocalPrimeAvoidance.lean) · 25 public theorems · 3 definitions · 990 lines

This module develops a textbook foundation around maximal ideals, the Jacobson radical, prime avoidance, semilocal Chinese Remainder splittings, local-ring equivalences, and residue-field finiteness for algebras over Jacobson rings, reusing `Mathlib`, `TauCeti`, and `PaperLib.RingTheory.LocalRing.Semilocal.Basic` under standard Lean axioms.

**Main definitions**

- `PaperLib.RingTheory.Maximal.bezoutInverseHom`: explicit ring homomorphism `(∀ i, R ⧸ f i) →+* R ⧸ ⨅ k, f k` built from Bézout orthogonal idempotent lifts for a finite family of pairwise coprime ideals.
- `PaperLib.RingTheory.Maximal.semilocalQuotientJacobsonFinsetEquiv`: explicit `Finset`-indexed Chinese Remainder isomorphism `(R ⧸ Ring.jacobson R) ≃+* ∀ M : s, R ⧸ (M : Ideal R)` when `s : Finset (Ideal R)` is the set of all maximal ideals of `R`.

**Main results**

- **Jacobson radical and Nakayama's lemma**: left-ideal unit characterization of `Ring.jacobson R` (`le_jacobsonRadical_iff_forall_isUnit_one_sub`), surjection functoriality (`map_jacobsonRadical_le`, `map_jacobsonRadical_of_surjective`), reducedness of `R ⧸ Ring.jacobson R` (`nilradical_quotient_jacobsonRadical`), and finite generating set lifting (`nakayama_lift_finset_generators`).
- **Prime avoidance**: all-prime avoidance (`primeAvoidance_allPrime`), Davis–Kaplansky coset prime avoidance (`coset_primeAvoidance`, `exists_add_notMem_of_not_span_sup_le`), positive-degree `ℕ`-graded prime avoidance (`graded_primeAvoidance_of_isHomogeneous`, `graded_primeAvoidance`, `exists_homogeneous_pos_notMem_primeUnion`), and Noetherian McCoy annihilator theorems via associated primes (`mccoy_exists_ne_zero_smul_eq_zero_of_isNoetherianRing`, `mccoy_exists_ne_zero_mul_eq_zero_of_isNoetherianRing`).
- **Semilocal Chinese Remainder Theorem and Bézout idempotents**: Bézout idempotent lifts and complete orthogonal idempotents (`exists_bezout_idempotent_lifts`, `bezout_quotient_idempotents`, `bezout_chineseRemainder_symm_mk`, `bezoutInverseHom_mk`, `bezoutInverseHom_eq_symm`), and semilocal field-product splittings (`semilocalQuotientJacobsonFinsetEquiv_mk`, `semilocalQuotientJacobsonFinsetEquiv_symm_mk`, `jacobsonRadical_eq_prod_maximalIdeals`, `semilocal_exists_field_pi_ringEquiv`).
- **Local ring equivalences**: equality of a maximal ideal with `nonunits R` (`isLocalRing_iff_exists_isMaximal_eq_nonunits`) and the five-way `List.TFAE` chain characterizing `IsLocalRing R` (`isLocalRing_tfae`).
- **Zariski–Hilbert residue-field extension**: residue-field finiteness over the contracted maximal ideal for finitely generated algebras over Jacobson rings (`zariski_finite_quotient_of_isJacobsonRing`).

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Formal Group Automorphisms, Power Series Jacobson Radicals, and Maximal Spectrum Bridge

`PaperLib.RingTheory.Maximal.PowerSeriesMaxSpecFormalInterop.FormalGroupPowerSeriesMaximalSpectrumBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Maximal/PowerSeriesMaxSpecFormalInterop/FormalGroupPowerSeriesMaximalSpectrumBridge.lean) · 47 public theorems · 7 definitions · 1,377 lines

This module bridges the augmentation-ideal, Jacobson-radical, Krull-dimension, and maximal-spectrum theory of univariate and multivariate formal power series rings with formal coordinate automorphisms and multivariate formal group translations over arbitrary commutative rings, proved under standard Lean axioms.

**Main declarations**

- **Augmentation ideals and Jacobson radical**: `powerSeries_jacobsonRadical_augmentation`, `mvAugmentation_eq_span_X_of_finite`, `mvFormalGroupSeries_mem_jacobson`, `formalCoordinate_mem_jacobson`.
- **Strict series, units, formal coordinate automorphisms, and quotient Krull dimension**: `powerSeries_eq_X_mul_unit_of_isUnit_coeff_one`, `strictPowerSeries_unit_compInvertible`, `mvStrictSeries_isUnit_det`, `mvStrictSeries_isFormalCoordAuto`, `MvFormalGroup.MvFormalGroupIso.toAlgEquiv`, `MvFormalGroup.MvFormalGroupIso.isFormalCoordAuto`, `formalCoordAlgEquiv_comp_constantCoeff`, `formalCoordAlgEquiv_comap_augIdeal`, `formalCoordAlgEquiv_mem_jacobson_iff`, `formalCoordAlgEquiv_ringKrullDim_quotient`.
- **Formal-group translations, maximal-spectrum invariance, and Krull dimension**: `formalGroupParamTranslation`, `det_originJacobian_formalGroupParamTranslation`, `formalGroupParamTranslationAlgEquiv`, `formalGroupPointTranslation`, `formalGroupPointTranslationAlgEquiv`, `mvMaximalSpectrum_formalGroupTranslation_inv`, `formalGroupTranslation_ringKrullDim_eq`.
- **Concrete witnesses**: `witness_intPowerSeries_jacobson_maxSpec`, `witness_strictQuad_unit_compInvertible`, `witness_zmod4_formalGroupTranslation_maxSpec`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


