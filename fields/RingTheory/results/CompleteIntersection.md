# Complete Intersection

Area `PaperLib.RingTheory.CompleteIntersection` of DeepMind's PaperLib: 6 modules, 196 public theorems, 91 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CohomologicalOperators` | 3 | Eisenbud Cohomological Operators and Complete Intersection Self-`Ext` Vanishing |
| `ConormalFreeLocus` | 11 | Free Locus of Conormal Modules for Flat Complete Intersections |
| `ExtBaseChange` | 2 | Flat Base Change for `Ext` |
| `MatFactDualTensorInterop/MatrixFactorizationHomotopyDualTensorBridge` | 64 | Homotopy Dual–Tensor Bridge for Matrix Factorizations |
| `MatrixFactorizationInterop/EisenbudPeriodicityBridge` | 65 | Eisenbud 2-Periodicity and Local Hypersurface Bridge for Matrix Factorizations |
| `MilnorTjurinaJacobian/MilnorTjurinaKouchnirenko` | 51 | Milnor–Tjurina Theory, Weighted Complete Intersections, Sebastiani–Thom, and Hamm–Greuel |

### Eisenbud Cohomological Operators and Complete Intersection Self-`Ext` Vanishing

`PaperLib.RingTheory.CompleteIntersection.CohomologicalOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CompleteIntersection/CohomologicalOperators.lean) · 3 public theorems · 22 definitions · 1,336 lines

This module constructs Eisenbud's degree-2 cohomological operator for a single nonzerodivisor `f ∈ A` and deduces the Avramov–Buchweitz self-`Ext` vanishing theorem for quotients of a regular local ring by a regular sequence under standard Lean axioms:

1. **Eisenbud's degree-2 cohomological operator (`PaperLib.eisenbudOperator`)**: for a commutative ring `A`, a nonzerodivisor `f ∈ A`, the quotient `B = A / (f)`, and any `B`-module `M`, a projective resolution `P` of `M` over `A` induces a class `η ∈ Ext^2_B(M, M)` such that:
- precomposition with `η` is injective on `Ext^j_B(M, N)` whenever `j ≥ 2` and `Ext^{j+1}_A(M, N) = 0` (`PaperLib.eisenbudOperator_comp_injective`);
- `η` is compatible with restriction of scalars along quotient squares `A → A'`, `A / (f) → A' / (φ f)` (`PaperLib.eisenbudOperator_mapExactFunctor_restrictScalars`).
2. **Regular-sequence induction (`PaperLib.projectiveDimension_ne_top_of_quotient_regularSequence`)**: if `S` is a regular local ring and `rs` is a regular sequence in `S`, then any `S / (rs)`-module `M` satisfying `Ext^{2(n+1)}(M, M) = 0` for some `n : ℕ` has finite projective dimension.

**Main declarations**

- `PaperLib.eisenbudOperator`
- `PaperLib.eisenbudOperator_comp_injective`
- `PaperLib.eisenbudOperator_mapExactFunctor_restrictScalars`
- `PaperLib.extPow`
- `PaperLib.projectiveDimension_ne_top_of_quotient_regularSequence`

**Sources**: [Eisenbud 1980](https://doi.org/10.1090/s0002-9947-1980-0570778-7), *Homological algebra on a complete intersection, with an application to group representations*; [Gulliksen 1974](https://doi.org/10.7146/math.scand.a-11518), *A change of ring theorem with applications to Poincaré series and intersection multiplicity*; [Avramov & Buchweitz 2000](https://doi.org/10.1007/s002220000090), *Support varieties and cohomology over complete intersections*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Free Locus of Conormal Modules for Flat Complete Intersections

`PaperLib.RingTheory.CompleteIntersection.ConormalFreeLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CompleteIntersection/ConormalFreeLocus.lean) · 11 public theorems · 3 definitions · 792 lines

This module provides reusable commutative-algebraic tools for local freeness of conormal modules `I / I²` (`Ideal.Cotangent`) over commutative rings, all proved under standard Lean axioms:

1. **Ring-equivalence invariance of regular sequences and locally regular ideals** (`PaperLib.RingTheory.CompleteIntersection.isWeaklyRegular_of_ringEquiv`, `PaperLib.RingTheory.CompleteIntersection.IsLocallyRegularIdeal`, `PaperLib.RingTheory.CompleteIntersection.isLocallyRegularIdeal_of_ringEquiv`).
2. **Kernel of coefficient reduction on multivariate polynomials** (`PaperLib.RingTheory.CompleteIntersection.mvPolynomial_ker_map_eq_span_C`, `PaperLib.RingTheory.CompleteIntersection.mvPolynomial_ker_map_constantCoeff`).
3. **Noetherian finite presentation and prime localization of conormal modules** (`PaperLib.RingTheory.CompleteIntersection.cotangent_finite_of_noetherian`, `PaperLib.RingTheory.CompleteIntersection.cotangent_finitePresentation_of_noetherian`, `PaperLib.RingTheory.CompleteIntersection.quotAtPrimeHom`, `PaperLib.RingTheory.CompleteIntersection.isLocalization_quotient_at_prime`, `PaperLib.RingTheory.CompleteIntersection.mem_freeLocus_cotangent_of_free_at_prime`).
4. **Flat deformation free-locus criterion** (`PaperLib.RingTheory.CompleteIntersection.mem_freeLocus_cotangent_of_flat_quotient_lci`): over any Noetherian local ring `(R, 𝔪_R)`, if `P` is a flat Noetherian `R`-algebra with `R`-flat quotient `P ⧸ I` whose closed-fiber reduction is locally generated by a regular sequence, then every prime of `P ⧸ I` lying over `𝔪_R` belongs to `Module.freeLocus (P ⧸ I) I.Cotangent`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsLocallyRegularIdeal`, `isWeaklyRegular_of_ringEquiv`, `isWeaklyRegular_map_ringEquiv_iff`, `isLocallyRegularIdeal_of_ringEquiv`, `isLocallyRegularIdeal_map_ringEquiv_iff`, `mvPolynomial_ker_map_eq_span_C`, `mvPolynomial_ker_map_constantCoeff`, `cotangent_finite_of_noetherian`, `cotangent_finitePresentation_of_noetherian`, `quotAtPrimeHom`, `isLocalization_quotient_at_prime`, `mem_freeLocus_cotangent_of_free_at_prime`, `mem_freeLocus_cotangent_of_flat_quotient_lci`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*


### Flat Base Change for `Ext`

`PaperLib.RingTheory.CompleteIntersection.ExtBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CompleteIntersection/ExtBaseChange.lean) · 2 public theorems · 4 definitions · 442 lines

Over a Noetherian commutative ring `R`, for any flat `R`-algebra `A`, finitely generated `R`-module `M`, and arbitrary `R`-module `N`, the canonical `A`-linear comparison map `A ⊗[R] Ext^i_R(M, N) →ₗ[A] Ext^i_A(A ⊗[R] M, A ⊗[R] N)` is surjective in every degree `i : ℕ`. In particular, vanishing of `Ext^i_R(M, N)` implies vanishing of `Ext^i_A(A ⊗[R] M, A ⊗[R] N)`.

**Main declarations**

- `PaperLib.baseChangeExtMap`: the canonical `A`-linear comparison map `A ⊗[R] Ext^i_R(M, N) →ₗ[A] Ext^i_A(A ⊗[R] M, A ⊗[R] N)`.
- `PaperLib.surjective_baseChangeExtMap`: surjectivity of `baseChangeExtMap` for finitely generated `M` over a Noetherian ring `R` and flat `R`-algebra `A`.
- `PaperLib.subsingleton_ext_baseChange_of_subsingleton`: flat base change preserves vanishing of `Ext^i(M, N)` for finitely generated `M` over a Noetherian ring `R`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Homotopy Dual–Tensor Bridge for Matrix Factorizations

`PaperLib.RingTheory.CompleteIntersection.MatFactDualTensorInterop.MatrixFactorizationHomotopyDualTensorBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CompleteIntersection/MatFactDualTensorInterop/MatrixFactorizationHomotopyDualTensorBridge.lean) · 64 public theorems · 30 definitions · 1,378 lines

Categorical and homotopy-level compatibility between crossed-transpose duality, biproducts, graded tensor products, unitors, and internal Hom of finite-projective matrix factorizations over a commutative ring `S`.

**Public declarations** (extracted from source; the module docstring lists none)

`castPotentialObj`, `castPotentialObj_X₀`, `castPotentialObj_X₁`, `castPotentialObj_d₀`, `castPotentialObj_d₁`, `castPotentialObj_rfl`, `castPotentialMap`, `castPotentialMap_f₀`, `castPotentialMap_f₁`, `castPotentialMap_rfl`, `castPotentialMap_id`, `castPotentialMap_comp`, `castPotentialFunctor`, `castPotentialFunctor_obj`, `castPotentialFunctor_map`, `castPotentialEquivalence`, `castPotentialEquivalence_functor`, `castPotentialEquivalence_inverse`, `castPotentialMap_mem_nullHomotopic_iff`, `comap_castPotentialFunctor_nullHomotopic`, `homotopyCastPotentialFunctor`, `castPotentialFunctor_comp_quotientFunctor`, `homotopyCastPotentialFunctor_obj_quotientFunctor_obj`, `homotopyCastPotentialFunctor_map_quotientFunctor_map`, `homotopyCastPotentialEquivalence`, `homotopyCastPotentialEquivalence_functor`, `homotopyCastPotentialEquivalence_inverse`, `fgDualBiprodIso`, `fgDualBiprodIso_hom_fst`, `fgDualBiprodIso_hom_snd`, `fgDualBiprodIso_inl_inv`, `fgDualBiprodIso_inr_inv`, `fgDualBiprodIso_naturality`, `fgDualTensorIso`, `fgDualTensorIso_inv_hom_hom`, `fgDualTensorIso_hom_hom_hom`, `fgDualTensorIso_inv_naturality`, `fgDualTensorIso_naturality`, `fgDualTensorIso_whiskerRight`, `fgDualTensorIso_whiskerLeft` …

**Literature-linked results**

- *theorem, close match* — Involution compatibility of homotopy duality and non-vacuity of the closed monoidal matrix-factorization structure. (3 declarations; Buchweitz 1986; Yoshino 1990)

**Sources**: [Yoshino 1990](https://doi.org/10.1017/cbo9780511600685), *Cohen-Macaulay Modules over Cohen-Macaulay Rings*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*; [Eisenbud 1980](https://doi.org/10.1090/s0002-9947-1980-0570778-7), *Homological algebra on a complete intersection, with an application to group representations*; [Buchweitz 1986](https://openalex.org/W2609033310), *Maximal Cohen-Macaulay Modules and Tate-Cohomology Over Gorenstein Rings*


### Eisenbud 2-Periodicity and Local Hypersurface Bridge for Matrix Factorizations

`PaperLib.RingTheory.CompleteIntersection.MatrixFactorizationInterop.EisenbudPeriodicityBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CompleteIntersection/MatrixFactorizationInterop/EisenbudPeriodicityBridge.lean) · 65 public theorems · 17 definitions · 1,198 lines

This module bridges the categorical theory of finite-projective matrix factorizations in `TauCeti.CommutativeAlgebra.MatrixFactorization` with concrete quotient-module cokernels, 2-periodic projective and free resolutions over hypersurface quotients `S ⧸ Ideal.span {w}`, Eisenbud's syzygy-shift identification `Ω¹(coker d̄₀) ≃ coker(-d̄₁)`, local regular-ring hypersurface Cohen–Macaulayness and Gorenstein projectivity, and the determinant identity `det(d₀) * det(d₁) = w ^ rank`.

**Main results**

- **Concrete cokernel module**: `cokernelModuleOfMatrixFactorization`, `cokernelQuotMk`, functoriality `cokernelModuleMap`, potential annihilation `cokernelModuleOfMatrixFactorization_smul_potential_eq_zero`, and canonical identification `cokernelModuleEquivCokernelFunctor` with `TauCeti.MatrixFactorization.cokernelFunctor`.
- **Direct-sum additivity**: `cokernelBiprodLinearEquiv` (and `cokernel_biprod_linearEquiv`) identifying the cokernel of a biproduct `biprod X Y` with the product of cokernels, compatible with biproduct inclusions and projections.
- **Syzygy shift and 2-periodicity**: `shiftCokernelFirstSyzygyIso` (and `shiftCokernel_firstSyzygy_iso`) identifying the reduced cokernel of the parity shift with the first syzygy `ker(cokernelQuotMk X̄)`, double-shift 2-periodicity `doubleShiftCokernelEquiv`, and rank-one syzygy-swap compatibility `rankOneCokernelEquiv` and `rankOne_shift_syzygy_compat`.
- **2-periodic resolutions and local hypersurface bridge**: `twoPeriodicProjectiveResolution_of_nonZeroDivisor`, `twoPeriodicFreeResolution_of_nonZeroDivisor`, `isCohenMacaulay_and_gorensteinProjective_of_regularLocalRing_hypersurface`, and `twoPeriodicFreeResolution_over_regularLocalRing_hypersurface`.
- **Determinant power identity and matrix constructor**: `determinant_mul_of_matrix_eq_smul_one`, `determinant_power_of_matrixFactorization`, `matrixFactorizationOfMatrices`, and `determinant_power_of_matrixFactorizationOfMatrices`.
- **Concrete examples and counterexamples**: the nodal power-series hypersurface `ℚ⟦X₀, X₁⟧ ⧸ (X₀ X₁)`, an explicit `2 × 2` integral matrix factorization of `3`, and boundary examples `not_isLocalRing_mvPowerSeries_quotient_span_one` and `zero_not_mem_nonZeroDivisors_int`.

**Literature-linked results**

- *theorem, exact match* — 2-periodic free resolution and maximal Cohen–Macaulay / Gorenstein-projective cokernel properties of Eisenbud matrix factorizations. (3 declarations; Eisenbud 1980; Buchweitz 1986)

**Sources**: [Yoshino 1990](https://doi.org/10.1017/cbo9780511600685), *Cohen-Macaulay Modules over Cohen-Macaulay Rings*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Eisenbud 1980](https://doi.org/10.1090/s0002-9947-1980-0570778-7), *Homological algebra on a complete intersection, with an application to group representations*; [Buchweitz 1986](https://openalex.org/W2609033310), *Maximal Cohen-Macaulay Modules and Tate-Cohomology Over Gorenstein Rings*


### Milnor–Tjurina Theory, Weighted Complete Intersections, Sebastiani–Thom, and Hamm–Greuel

`PaperLib.RingTheory.CompleteIntersection.MilnorTjurinaJacobian.MilnorTjurinaKouchnirenko` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CompleteIntersection/MilnorTjurinaJacobian/MilnorTjurinaKouchnirenko.lean) · 51 public theorems · 15 definitions · 1,461 lines

Derivation-ring `τ_D ≤ μ_D`, weighted Euler `M(f) ≃ₐ[k] T(f)`, weighted Koszul–Hilbert Bézout and Milnor–Orlik formulas, Sebastiani–Thom tensor decompositions, and Hamm–Greuel alternating sums.

**Public declarations** (extracted from source; the module docstring lists none)

`jacobianMilnorAlgebra_milnorTjurina_le`, `mvPowerSeries_weightedEuler_nsmul_identity`, `mvPowerSeries_weightedEuler_identity`, `mvPowerSeries_mem_jacobianIdeal_of_isWeightedHomogeneous`, `mvPowerSeriesMilnorEquivTjurina`, `mvPowerSeriesMilnorEquivTjurina_def`, `mvPowerSeriesMilnorEquivTjurina_apply`, `mvPowerSeriesMilnorEquivTjurina_symm_mkTjurina`, `mvPowerSeries_tjurinaNumber_eq_milnorNumber_of_isWeightedHomogeneous`, `mvPowerSeries_tjurinaNumber_eq_milnorNumber_of_isWeightedHomogeneous_charZero`, `nonQuasihomogeneous_strict_tjurina_lt_milnor_witness`, `weightedQuotientPiece`, `weightedQuotientPiece_def`, `mem_weightedQuotientPiece_iff`, `weightedIdealHilbertSeries`, `weightedIdealHilbertSeries_def`, `coeff_weightedIdealHilbertSeries`, `weightedIdealHilbertSeries_mul_prod_of_isWeaklyRegular`, `finrank_weightedQuotientPiece_eq_zero_of_gt`, `finite_quotient_of_weightedRegularSequence`, `weightedArtinianCompleteIntersection_finrank_mul`, `weightedArtinianCompleteIntersection_finrank`, `mvPolynomialMilnorAlgebraEquivMvPowerSeries`, `mvPolynomialMilnorAlgebraEquivMvPowerSeries_def`, `mvPolynomialMilnorAlgebraEquivMvPowerSeries_mkMilnor`, `mvPowerSeries_milnorNumber_eq_mvPolynomial_of_hasFinite`, `mvPowerSeries_hasFiniteMilnorNumber_iff_mvPolynomial_of_isWeightedHomogeneous`, `weightedHomogeneous_milnorFormula_prod`, `weightedHomogeneous_milnor_tjurina_powerSeries_eq`, `brieskornPham_weightedMilnorFormula_prod`, `sebastianiThom_milnorAlgebra_tensorMul`, `mvPowerSeries_sebastianiThom_milnorMul`, `isWeightedHomogeneous_sebastianiThomJoin`, `mvPolynomialSebastianiThomTjurinaAlgEquiv`, `mvPolynomialSebastianiThomTjurinaAlgEquiv_def`, `mvPolynomialSebastianiThomTjurinaAlgEquiv_tmul`, `mvPolynomial_tjurinaNumber_sebastianiThomJoin`, `sebastianiThom_smooth_zero_witness`, `icisIdeal`, `icisIdeal_def` …

**Literature-linked results**

- *theorem, exact match* — Lê–Greuel / Hamm–Greuel alternating-sum identity for Milnor numbers of isolated complete intersection singularities (ICIS). (2 declarations; Looijenga 1984; Greuel, Lossen & Shustin 2007; Sebastiani & Thom 1971)

**Sources**: [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*; [Looijenga 1984](https://doi.org/10.1017/cbo9780511662720), *Isolated Singular Points on Complete Intersections*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*; [Sebastiani & Thom 1971](https://doi.org/10.1007/bf01390095), *Un résultat sur la monodromie*


