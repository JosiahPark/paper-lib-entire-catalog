# Integral Closure

Area `PaperLib.RingTheory.IntegralClosure` of DeepMind's PaperLib: 20 modules, 543 public theorems, 94 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompleteClosure` | 40 | Relative Complete Integral Closure, Formal Power Series, and Valuation Rank |
| `EichlerSharpness` | 3 | Witness and Sharpness Results for Eichler's Principal Left-Lattice Theorem |
| `FieldNorm` | 13 | Field Norms, Integral Restrictions, and Galois Conjugate Products |
| `Graded` | 54 | Graded Integral Closure, Monoid Algebra Coefficient Integrality, and Torsion Sharpness |
| `Ideal` | 46 | Integral Closure of Ideals, Northcott–Rees Reductions, and Valuative Criteria |
| `IntegralOrder/BaseChangeOrder` | 10 | Norm-One Units, Local–Global Equality, and Maximal Order Base Change |
| `IntegralOrder/NormOneApproximation` | 2 | Global Norm-One Strong Approximation and Eichler's Principal Lattice Theorem over `ℚ` |
| `IntegralOrder/SplitPlaceApproximation` | 1 | Single Split-Place Strong Approximation for `SL₁(A)` over `ℚ` |
| `IntegralOrder/SplitPlaceValuation` | 27 | Local Valuation Bounds, Matrix Density, and `p`-adic Logarithms |
| `IntegralOrder/WeakNormApprox` | 3 | Weak Approximation for `SL₁(A)` over `ℚ` |
| `MonomialIdeal` | 12 | Integral Closure of Monomial Ideals |
| `Permanence` | 47 | Permanence of Integral Closure, Power Series Constants, and Conductor Criteria for N-1 Domains |
| `Prufer` | 18 | Integral Closure of Ideals over Prüfer, Valuation, and Principal Ideal Domains |
| `RootClosure` | 59 | Iterative Root Closure, Ideal Integral Closure Power Descent, and Roitman's Theorem |
| `RoundTwo` | 39 | Pohst–Zassenhaus Round-2 Maximal Order Algorithm and Trace-Cramer Degree Bounds over `E[X]` |
| `RoundTwoFiber` | 9 | Constructive Round-2 Fiber-Algebra Primitives over `E[X]` |
| `RoundTwoUpdate` | 10 | Pohst–Zassenhaus Round-2 Linear Algebra, Basis Update, and Trace-Cramer Degree Bounds |
| `Seminormal` | 68 | Root Closure, Traverso--Swan Seminormality, and Radical Conductors |
| `SquareDescent` | 19 | Power Descent, Localization Denominator Clearing, and Radical Non-Powers |
| `TiltPlusDworkInterop/DworkCuntzBridge` | 63 | Integral Closedness of the Integral Tilt and the Dwork–Cuntz–Deninger Witt Bridge |

### Relative Complete Integral Closure, Formal Power Series, and Valuation Rank

`PaperLib.RingTheory.IntegralClosure.CompleteClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/CompleteClosure.lean) · 40 public theorems · 2 definitions · 826 lines

Extending `IsCompletelyIntegrallyClosed` from `PaperLib.RingTheory.MultiplicativeIdeal.CompleteIntegralClosure`, this module introduces denominator-based relative complete integral closedness on `R`-algebras (`IsCompletelyIntegrallyClosedIn`, which coincides with classical Bourbaki/Gilmer relative complete integral closedness on localizations and overrings), establishes its equivalence with `IsCompletelyIntegrallyClosed` over fraction rings, compares it with `IsIntegrallyClosedIn` along localizations and over `Zsqrtd d` (`ℤ[√2]`), proves the domain divisibility characterization, Archimedean principal-ideal intersection vanishing, subring/subalgebra intersection permanence, arbitrary multivariate polynomial invariance, Krull's formal power series theorem (`R⟦X⟧`), and the rank-one `List.TFAE` criterion characterizing completely integrally closed valuation domains together with the rank-two Hahn valuation subring example.

**Main declarations**

- `IsCompletelyIntegrallyClosedIn`, `isCompletelyIntegrallyClosedIn_iff`, `isCompletelyIntegrallyClosedIn_iff_completeIntegralClosure_eq_bot`, `Subring.isCompletelyIntegrallyClosedIn_iff`, `Subalgebra.isCompletelyIntegrallyClosedIn_iff`: relative complete integral closedness of `R` in an `R`-algebra `S`.
- `isCompletelyIntegrallyClosedIn_fractionRing_iff`, `IsCompletelyIntegrallyClosed.instIsCompletelyIntegrallyClosedInFractionRing`, `isCompletelyIntegrallyClosed_iff_isCompletelyIntegrallyClosedIn`: bridge between relative `IsCompletelyIntegrallyClosedIn` and absolute `IsCompletelyIntegrallyClosed`.
- `AlgHom.isCompletelyIntegrallyClosedIn`, `AlgEquiv.isCompletelyIntegrallyClosedIn`, `IsCompletelyIntegrallyClosedIn.self`, `IsCompletelyIntegrallyClosedIn.isIntegrallyClosedIn_of_isLocalization`: invariance under injective `R`-algebra maps, `R`-algebra equivalences, reflexivity, and localization comparison with `IsIntegrallyClosedIn`.
- `Zsqrtd.instIsCompletelyIntegrallyClosedInInt`, `Zsqrtd.isCompletelyIntegrallyClosedIn_int_two`, `Zsqrtd.not_isIntegrallyClosedIn_int`, `Zsqrtd.not_isIntegrallyClosedIn_int_two`: non-localization example showing that the common-denominator condition `IsCompletelyIntegrallyClosedIn` holds for `ℤ` in `Zsqrtd d` even though `IsIntegrallyClosedIn ℤ (Zsqrtd d)` fails.
- `isCompletelyIntegrallyClosed_iff_dvd`, `IsCompletelyIntegrallyClosed.dvd_of_forall_pow_dvd_mul_pow`, `IsCompletelyIntegrallyClosed.iInf_ideal_span_pow_eq_bot`, `IsCompletelyIntegrallyClosed.of_retract`: domain divisibility characterization, Archimedean principal-ideal intersection vanishing, and descent along ring retracts.
- `Subring.isCompletelyIntegrallyClosedIn_iInf_of_nonZeroDivisors`, `Subring.isCompletelyIntegrallyClosedIn_iInf`, `Subalgebra.isCompletelyIntegrallyClosedIn_iInf_of_nonZeroDivisors`, `Subalgebra.isCompletelyIntegrallyClosedIn_iInf`: intersection permanence for subrings and `R`-subalgebras.
- `MvPolynomial.isCompletelyIntegrallyClosed_iff`, `MvPolynomial.instIsCompletelyIntegrallyClosed`: arbitrary multivariate polynomial invariance over integral domains.
- `PowerSeries.isCompletelyIntegrallyClosed_iff`, `PowerSeries.instIsCompletelyIntegrallyClosed`, `PowerSeries.isCompletelyIntegrallyClosed_int`, `PowerSeries.isIntegrallyClosed_of_isCompletelyIntegrallyClosed`, `PowerSeries.isIntegrallyClosed_of_isNoetherianRing`: Krull's formal power series theorem and integral closedness of `R⟦X⟧`.
- `ValuationRing.isCompletelyIntegrallyClosed_iff_forall_exists_dvd_pow`, `ValuationRing.krullDimLE_one_iff_forall_exists_dvd_pow`, `ValuationRing.isCompletelyIntegrallyClosed_iff_krullDimLE_one`, `ValuationRing.isCompletelyIntegrallyClosed_tfae`: equivalence of complete integral closedness, Archimedean power divisibility, and `Ring.KrullDimLE 1` for valuation domains.
- `hahnRankTwoValuationSubring`, `hahnRankTwoValuationSubring_def`, `mem_hahnRankTwoValuationSubring_iff`, `isDomain_hahnRankTwoValuationSubring`, `valuationRing_hahnRankTwoValuationSubring`, `isIntegrallyClosed_hahnRankTwoValuationSubring`, `not_krullDimLE_one_hahnRankTwoValuationSubring`, `not_isCompletelyIntegrallyClosed_hahnRankTwoValuationSubring`, `not_isCompletelyIntegrallyClosedIn_hahnRankTwoValuationSubring`: rank-two Hahn valuation domain example inside `ℚ⟦Lex (ℤ × ℤ)⟧`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.IntegralClosure.CompleteClosure` covering relative complete integral closure `IsCompletelyIntegrallyClosedIn`, power series and Krull-dimension-1 valuation criteria, and rank-2 Hahn valuation counterexample. (40 declarations; Gilmer & Heinzer 1966; Anderson & Kang 1996; Bourbaki 1989)

**Sources**: [Gilmer & Heinzer 1966](https://doi.org/10.1017/s1446788700004304), *On the complete integral closure of an integral domain*; [Anderson & Kang 1996](https://doi.org/10.1006/jabr.1996.0110), *Content Formulas for Polynomials and Power Series and Complete Integral Closure*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Witness and Sharpness Results for Eichler's Principal Left-Lattice Theorem

`PaperLib.RingTheory.IntegralClosure.EichlerSharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/EichlerSharpness.lean) · 3 public theorems · 1 definitions · 622 lines

This module provides compiled non-degeneracy and hypothesis-sharpness witnesses over `ℚ` for `IntegralOrder.eichler_leftLattice_principal_rat` (`PaperLib.RingTheory.IntegralOrder.EichlerCancellation`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Non-degenerate joint-hypothesis witness in `M₂(ℚ)`**: `Λ = M₂(ℤ)` and the proper right translate `I = M₂(ℤ) · diag(1, 2)` satisfy every hypothesis of `IntegralOrder.eichler_leftLattice_principal_rat` with `I ≠ Λ`.
2. **Sharpness of fullness (`Submodule.IsFullLattice`)**: the nontrivial rank-`2` first-column submodule `I = span ℤ {E_{00}, E_{10}} ⊆ M₂(ℚ)` satisfies `I.IsLattice ℚ` and `M₂(ℤ) ≤ I.leftOrder`, yet fails `I.IsFullLattice ℚ` and is not of the form `M₂(ℤ) · u`.
3. **Sharpness of the Eichler condition (`IntegralOrder.SatisfiesEichlerCondition`)**: the definite rational quaternion algebra `ℍ[ℚ, -1, -11]` (discriminant `11`, type number `> 1`) fails `IntegralOrder.SatisfiesEichlerCondition` and admits an explicit maximal `ℤ`-order `Λ` and full left `Λ`-lattice `I` not of the form `Λ · u`.

**Main results**

- `PaperLib.IntegralOrder.eichler_leftLattice_principal_rat_witness_matrix_two_rat`: non-degenerate joint-hypothesis witness in `Matrix (Fin 2) (Fin 2) ℚ`.
- `PaperLib.IntegralOrder.exists_not_leftLattice_principal_nonfull_matrix_two_rat`: sharpness countermodel showing `Submodule.IsFullLattice` cannot be weakened to `IsLattice`.
- `PaperLib.IntegralOrder.exists_not_leftLattice_principal_definite_quat_rat`: sharpness countermodel in `ℍ[ℚ, -1, -11]` showing `SatisfiesEichlerCondition` cannot be dropped.

**Sources**: [Eichler 1938](https://doi.org/10.1007/bf01181104), *Über die Idealklassenzahl hyperkomplexer Systeme*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*


### Field Norms, Integral Restrictions, and Galois Conjugate Products

`PaperLib.RingTheory.IntegralClosure.FieldNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/FieldNorm.lean) · 13 public theorems · 0 definitions · 273 lines

This module develops characteristic-zero embedding product formulas for the field norm `Algebra.norm`, integral-closure range containment for field norms and rings of algebraic integers, Galois properties of degree-two separable extensions, Galois-restriction invariance and conjugate product formulas for the integral norm `Algebra.intNorm`, and fraction-field finiteness, degree preservation, and natural-number evaluation of `Algebra.intNorm ℤ R`:

1. **Characteristic-zero embedding products**: when $F / K$ is a finite field extension and $\Omega / K$ is a characteristic-zero algebraically closed field extension, the image of $N_K^F(\alpha)$ in $\Omega$ equals $\prod_{\sigma : F \to_K \Omega} \sigma(\alpha)$. In particular, this holds for $\Omega = \mathbb{C}$ under any field embedding $K \to \mathbb{C}$ without requiring an auxiliary $\mathbb{Q}$-algebra structure on $K$ or $F$.
2. **Integral-closure range containment**: for an integrally closed commutative ring $D$ with fraction field $K$, a field extension $F / K$, and an integral closure $R$ of $D$ in $F$, $N_K^F(\iota_F(x))$ lies in $\iota_K(D)$ for every $x \in R$; specializing to algebraic integers gives $N_K^F(x) \in \iota_K(\mathcal{O}_K)$ and $N_{\mathbb{Q}}^F(x) \in \iota_{\mathbb{Q}}(\mathbb{Z})$ for all $x \in \mathcal{O}_F$.
3. **Galois conjugate products and fraction-ring degree**: every separable field extension of degree $2$ is Galois; in an AKLB setup, `Algebra.intNorm` is invariant under `galRestrict`, every $x \in R$ divides $\prod_{\sigma \in \mathrm{Gal}(F/K)} \sigma|_R(x)$, and when $F / K$ is Galois the image of $N_D^R(x)$ in $R$ equals that conjugate product. Moreover, when $F / K$ is finite-dimensional, $\mathrm{Frac}(R) / \mathrm{Frac}(D)$ is finite-dimensional of the same degree $[F : K]$, and on an integrally closed domain $R$ that is integral and torsion-free over $\mathbb{Z}$ with $[\mathrm{Frac}(R) : \mathrm{Frac}(\mathbb{Z})] < \infty$, $N_{\mathbb{Z}}^R(m) = m^{[\mathrm{Frac}(R) : \mathrm{Frac}(\mathbb{Z})]}$ for all $m \in \mathbb{N}$.

**Main results**

- `PaperLib.Algebra.norm_eq_prod_embeddings_of_charZero_codomain`, `PaperLib.Algebra.norm_eq_prod_complex_embeddings`: product formula for `Algebra.norm K α` over $K$-embeddings into any characteristic-zero algebraically closed field $\Omega$ and into $\mathbb{C}$.
- `PaperLib.Algebra.norm_mem_range_algebraMap_of_isIntegralClosure`, `PaperLib.Algebra.norm_image_subset_range_of_isIntegralClosure`, `PaperLib.NumberField.RingOfIntegers.norm_mem_range`, `PaperLib.NumberField.RingOfIntegers.norm_rat_mem_range`: containment of field norms of integral-closure elements in $\mathrm{range}(\iota_K)$, with specializations to $\mathcal{O}_F / \mathcal{O}_K$ and $\mathcal{O}_F / \mathbb{Z}$.
- `PaperLib.IsGalois.of_finrank_eq_two`, `PaperLib.Algebra.intNorm_galRestrict`, `PaperLib.Algebra.algebraMap_intNorm_eq_prod_galRestrict`, `PaperLib.Algebra.dvd_prod_galRestrict_self`: Galois property of separable quadratic extensions, Galois invariance of `Algebra.intNorm`, Galois conjugate-product formula for `Algebra.intNorm`, and divisibility of the conjugate product by $x$.
- `PaperLib.Algebra.finiteDimensional_fractionRing_of_isIntegralClosure`, `PaperLib.Algebra.finrank_fractionRing_of_isIntegralClosure`, `PaperLib.Algebra.intNorm_natCast_eq_pow_finrank`: finite-dimensionality and `Module.finrank` equality for $\mathrm{Frac}(R) / \mathrm{Frac}(D)$ in an AKLB setup, and the formula for `Algebra.intNorm ℤ R` on natural numbers.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*


### Graded Integral Closure, Monoid Algebra Coefficient Integrality, and Torsion Sharpness

`PaperLib.RingTheory.IntegralClosure.Graded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/Graded.lean) · 54 public theorems · 12 definitions · 905 lines

This module establishes coefficientwise integrality in monoid algebras over cancellative torsion-free monoids, deduces homogeneity of graded integral closures via the injective grading coaction together with a homogeneous non-zero-divisor criterion for relative integral closedness, and constructs a positive-characteristic `ℤ / 2ℤ`-graded counterexample demonstrating that torsion-freeness of the grading monoid is essential.

**Main declarations**

- `AddMonoidAlgebra.isIntegral_of_isIntegral_coeff`, `AddMonoidAlgebra.isIntegral_iff_isIntegral_coeff`, `MonoidAlgebra.isIntegral_of_isIntegral_coeff`, `MonoidAlgebra.isIntegral_iff_isIntegral_coeff`: coefficientwise characterization of integrality in monoid algebras over cancellative torsion-free commutative monoids.
- `GradedRing.coaction`, `GradedRing.coeff_coaction`, `GradedRing.coaction_injective`, `GradedAlgebra.coaction`, `GradedAlgebra.coaction_injective`: the injective grading coaction `B →+* AddMonoidAlgebra B M` sending `b` to `∑ m, proj ℬ m b · e^m`.
- `GradedRing.isIntegral_proj_of_isHomogeneous`, `GradedRing.isHomogeneous_integralClosure_subring`, `GradedRing.isHomogeneous_toSubring_integralClosure`, `GradedRing.isHomogeneous_integralClosure_of_linearOrder`, `GradedRing.isHomogeneous_integralClosure_int`, `GradedRing.isHomogeneous_integralClosure_nat`, `GradedAlgebra.isHomogeneous_bot`, `GradedAlgebra.isIntegral_proj_of_isHomogeneous`, `GradedAlgebra.isHomogeneous_integralClosure_subalgebra`, `GradedAlgebra.isIntegral_proj`, `GradedAlgebra.isHomogeneous_integralClosure`: homogeneity of graded integral closures.
- `GradedRing.homogeneousNonZeroDivisors`, `GradedRing.isIntegrallyClosedIn_homogeneousLocalization_iff`, `GradedRing.exists_mem_homogeneousNonZeroDivisors_mvPolynomial`, `GradedRing.exists_notMem_homogeneousNonZeroDivisors_mvPolynomial`: homogeneous non-zero-divisors and the homogeneous fraction divisibility criterion for relative integral closedness.
- `GradedAlgebra.zmodTwoWeight`, `GradedAlgebra.zmodTwoPolyGrading`, `GradedAlgebra.zmodTwoTorsionIdeal`, `GradedAlgebra.ZModTwoTorsionQuotient`, `GradedAlgebra.zmodTwoQuotientX`, `GradedAlgebra.zmodTwoQuotientY`, `GradedAlgebra.zmodTwoNilpotent`, `GradedAlgebra.isIntegral_zmodTwoNilpotent`, `GradedAlgebra.proj_zero_zmodTwoNilpotent`, `GradedAlgebra.not_isIntegral_proj_zero_zmodTwoNilpotent`, `GradedAlgebra.not_isHomogeneous_integralClosure_zmodTwoTorsionQuotient`: `ℤ / 2ℤ`-graded `𝔽₂`-algebra `𝔽₂[X, Y] / (X² + Y²)` witnessing sharpness of torsion-freeness.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.IntegralClosure.Graded` covering coefficientwise integrality in monoid algebras over cancellative torsion-free monoids, homogeneity of integral closure in graded rings, and torsion non-homogeneity witness. (54 declarations; Huneke & Swanson 2006; Bourbaki 1989; Matsumura 1987)

**Sources**: [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Integral Closure of Ideals, Northcott–Rees Reductions, and Valuative Criteria

`PaperLib.RingTheory.IntegralClosure.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/Ideal.lean) · 46 public theorems · 4 definitions · 888 lines

For an ideal `I` of a commutative ring `R`, an element `x : R` is integral over `I` when it satisfies a monic homogeneous equation `x ^ (n + 1) + ∑ k ∈ range (n + 1), a k * x ^ (n - k) = 0` with `a k ∈ I ^ (k + 1)`. Extending `Ideal.integralClosureIdeal` and `Ideal.IsIntegrallyClosedIdeal` from `PaperLib.RingTheory.Filtration.IntegralClosure`, this module establishes the equivalence between homogeneous integral equations over `I` and integrality of `Polynomial.monomial 1 x` over `reesAlgebra I`, proves radical, preimage, and multiplicative containment laws for ideal integral closures, develops Northcott–Rees ideal reductions and their equivalence with integral closure equality for finitely generated ideals, proves the Rees–Wedhorn valuative criterion via `ValuativeRel`, and constructs the bivariate monomial witness in `MvPolynomial (Fin 2) ℚ` separating `J ⊂ J.integralClosureIdeal ⊂ J.radical`.

**Main declarations**

- `Ideal.IsIntegralOverIdeal`, `Ideal.isIntegralOverIdeal_iff_isIntegral_reesAlgebra`, `Ideal.mem_integralClosureIdeal_iff_isIntegralOverIdeal`: homogeneous polynomial integral dependence over an ideal and its equivalence with Rees algebra integrality.
- `Ideal.integralClosureIdeal_le_radical`, `Ideal.IsRadical.isIntegrallyClosedIdeal`, `Ideal.IsPrime.isIntegrallyClosedIdeal`, `Ideal.isIntegrallyClosedIdeal_radical`, `Ideal.map_integralClosureIdeal_le_integralClosureIdeal_map`, `Ideal.integralClosureIdeal_comap_le`, `Ideal.IsIntegrallyClosedIdeal.comap`, `Ideal.integralClosureIdeal_mul_le`, `Ideal.mul_integralClosureIdeal_le`, `Ideal.integralClosureIdeal_mul_integralClosureIdeal_le`, `Ideal.integralClosureIdeal_pow_le`: radical, preimage, and multiplicative closure laws for `Ideal.integralClosureIdeal`.
- `Ideal.IsReduction`, `Ideal.IsReduction.refl`, `Ideal.IsReduction.trans`, `Ideal.IsReduction.map`, `Ideal.isReduction_iff_le_and_le_integralClosureIdeal`, `Ideal.isReduction_iff_integralClosureIdeal_eq`: Northcott–Rees reductions, transitivity without finiteness assumptions, ring-homomorphism functoriality, and equivalence with integral closure for finitely generated ideals.
- `Ideal.mem_integralClosureIdeal_iff_forall_valuativeRel`: Rees–Wedhorn valuative criterion characterizing `x ∈ I.integralClosureIdeal` across all `ValuativeRel R`.
- `Ideal.monomialSquareIdeal`, `Ideal.monomialQuadIdeal`, `Ideal.monomialSquareIdeal_lt_monomialQuadIdeal`, `Ideal.monomialSquareIdeal_mul_monomialQuadIdeal`, `Ideal.isReduction_monomialSquareIdeal_monomialQuadIdeal`, `Ideal.not_isIntegrallyClosedIdeal_monomialSquareIdeal`, `Ideal.isIntegrallyClosedIdeal_monomialQuadIdeal`, `Ideal.integralClosureIdeal_monomialSquareIdeal`, `Ideal.monomialSquareIdeal_lt_integralClosureIdeal`, `Ideal.integralClosureIdeal_monomialSquareIdeal_lt_radical`: bivariate monomial reduction and strict separation witnesses in `MvPolynomial (Fin 2) ℚ`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.IntegralClosure.Ideal` covering integral dependence over ideals, Rees algebra equivalence, Northcott–Rees ideal reductions, and the Rees–Wedhorn valuative criterion. (46 declarations; Northcott & Rees 1954; Rees 1955; Rees 1956; Huneke & Swanson 2006)

**Sources**: [Northcott & Rees 1954](https://doi.org/10.1017/s0305004100029194), *Reductions of ideals in local rings*; [Rees 1955](https://doi.org/10.1112/plms/s3-5.1.107), *Valuations Associated with a Local Ring (I)*; [Rees 1956](https://doi.org/10.1112/jlms/s1-31.2.228), *Valuations Associated with a Local Ring (II)*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Wedhorn 2019](https://arxiv.org/abs/1910.05934), *Adic Spaces*


### Norm-One Units, Local–Global Equality, and Maximal Order Base Change

`PaperLib.RingTheory.IntegralClosure.IntegralOrder.BaseChangeOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/IntegralOrder/BaseChangeOrder.lean) · 10 public theorems · 4 definitions · 799 lines

Local–global criteria for units, lattices, and maximal orders in central simple algebras over Dedekind domains and `ℚ` (proved under standard Lean axioms):

**Main definitions**

- `PaperLib.IntegralOrder.adicCompletionTensorAlgEquiv`: canonical `(v.adicCompletionIntegers K)`-algebra isomorphism `(v.adicCompletionIntegers K) ⊗[R] B ≃ₐ[v.adicCompletionIntegers K] (v.adicCompletion K) ⊗[K] B`.
- `PaperLib.IntegralOrder.localBaseChangeOrder`: the local base-change order `Λ_v ⊆ (v.adicCompletion K) ⊗[K] B` over `v.adicCompletionIntegers K`.

**Main results**

- `PaperLib.IntegralOrder.isUnit_of_mem_order_of_reducedNorm_one`: an element of an `R`-order over an integrally closed domain `R` with reduced norm `1` is a unit of the order.
- `PaperLib.IntegralOrder.eq_of_baseChange_eq_rat`: local–global equality of `𝓞 ℚ`-submodules from equality of completed base changes at all finite places.
- `PaperLib.IntegralOrder.isOrder_localBaseChangeOrder`, `PaperLib.IntegralOrder.isMaximalOrder_localBaseChangeOrder`, `PaperLib.IntegralOrder.isMaximalOrder_baseChange_rat`: completion preserves orders and maximal orders.

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*


### Global Norm-One Strong Approximation and Eichler's Principal Lattice Theorem over `ℚ`

`PaperLib.RingTheory.IntegralClosure.IntegralOrder.NormOneApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/IntegralOrder/NormOneApproximation.lean) · 2 public theorems · 5 definitions · 1,498 lines

Combines weak approximation (`WeakNormApprox`) with single split-place strong approximation (`SplitPlaceApproximation`) to prove full strong approximation for `SL₁(A)` over `ℚ` under the Eichler condition, together with Eichler's principal left-lattice theorem over `ℚ` (for algebras of degree `≥ 2` in `Type`), under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

**Main results**

- `PaperLib.IntegralOrder.eichler_strongApprox_rat`: full strong approximation for `SL₁(A)` over `ℚ` under the Eichler condition (degree `≥ 2` and `deg ≠ 2` or real splitting).
- `PaperLib.IntegralOrder.eichler_leftLattice_principal_rat_zero`: Eichler's principal left-lattice theorem over `ℚ` for central simple `ℚ`-algebras of degree `≥ 2` in `Type`.

**Sources**: [Eichler 1938](https://doi.org/10.1007/bf01181104), *Über die Idealklassenzahl hyperkomplexer Systeme*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Kneser 1965](https://doi.org/10.1515/crll.1965.218.190), *Starke Approximation in algebraischen Gruppen. I*


### Single Split-Place Strong Approximation for `SL₁(A)` over `ℚ`

`PaperLib.RingTheory.IntegralClosure.IntegralOrder.SplitPlaceApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/IntegralOrder/SplitPlaceApproximation.lean) · 1 public theorems · 3 definitions · 1,497 lines

Single split-place strong approximation for `SL₁(A)` over `ℚ` under the Eichler condition, building on `PaperLib.RingTheory.IntegralOrder.SplittingSubfield`, `PaperLib.RingTheory.IntegralClosure.IntegralOrder.BaseChangeOrder`, and `PaperLib.RingTheory.IntegralClosure.IntegralOrder.SplitPlaceValuation` (proved under standard Lean axioms):

**Main results**

- `PaperLib.IntegralOrder.exists_norm_one_approx_single_split_place`: given a finite-dimensional central simple `ℚ`-algebra `A` of degree `n ≥ 2` satisfying the Eichler condition over `ℚ`, an `𝓞 ℚ`-order `Λ ⊆ A`, and a finite place `v₀` splitting `A` via `e₀`, any `g₀ ∈ SL_n(ℚ_{v₀})` can be approximated `v₀`-adically to arbitrary precision `k` by a norm-`1` unit `x ∈ Aˣ` that is congruent to `1` modulo `𝔪_v^k • Λ_v` on any finite set `S` (`v₀ ∉ S`) and integral in `Λ_v` at all other finite places `v ≠ v₀`.

**Sources**: [Eichler 1938](https://doi.org/10.1007/bf01181104), *Über die Idealklassenzahl hyperkomplexer Systeme*; [Kneser 1965](https://doi.org/10.1515/crll.1965.218.190), *Starke Approximation in algebraischen Gruppen. I*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*


### Local Valuation Bounds, Matrix Density, and `p`-adic Logarithms

`PaperLib.RingTheory.IntegralClosure.IntegralOrder.SplitPlaceValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/IntegralOrder/SplitPlaceValuation.lean) · 27 public theorems · 1 definitions · 1,498 lines

Supporting `v`-adic valuation, matrix density, finite-quotient congruence, and `p`-adic matrix logarithm lemmas over `ℚ` for strong approximation in central simple algebras (proved under standard Lean axioms):

**Main results**

- `PaperLib.IntegralOrder.tmul_inv_mem_baseChange_of_reducedNorm_one`: local norm-`1` inverse in base-change orders.
- `PaperLib.IntegralOrder.exp_mul_exp`, `PaperLib.IntegralOrder.exp_pow`, `PaperLib.IntegralOrder.exp_inv`, `PaperLib.IntegralOrder.valued_natCast_le_one`, `PaperLib.IntegralOrder.exists_prime_asIdeal_eq_span_rat`, `PaperLib.IntegralOrder.valued_p_eq_exp_neg_one_rat`, `PaperLib.IntegralOrder.mem_maximalIdeal_pow_iff_valued_le_rat`, `PaperLib.IntegralOrder.exists_pow_maximalIdeal_le_span_nat_rat`, `PaperLib.IntegralOrder.nat_mem_maximalIdeal_pow_of_prime_pow_dvd`, `PaperLib.IntegralOrder.tendsto_iff_valued_lt_rat`, `PaperLib.IntegralOrder.exists_finset_exhaustion_rat`: `v`-adic valuation, maximal-ideal, convergence, and countable-exhaustion bridge over `ℚ`.
- `PaperLib.IntegralOrder.matVal_mul_le`, `PaperLib.IntegralOrder.matVal_exists_bound`, `PaperLib.IntegralOrder.matVal_adjugate_le`, `PaperLib.IntegralOrder.exists_unit_approx_gl`: matrix valuation bounds and density of `e₀(1 ⊗ Aˣ)` in `GL_n(ℚ_{v₀})`.
- `PaperLib.IntegralOrder.mul_mem_pow_smul_left`, `PaperLib.IntegralOrder.mul_mem_pow_smul_right`, `PaperLib.IntegralOrder.exists_pos_nat_smul_mem_order`, `PaperLib.IntegralOrder.exists_pow_sub_one_mem_nat_smul`: order congruences and finite-quotient pigeonhole.
- `PaperLib.IntegralOrder.exists_padic_log_limit`, `PaperLib.IntegralOrder.exists_gl_conj_one_zero_ne_zero`: `p₀`-adic matrix logarithm limit and non-scalar matrix conjugation.

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*


### Weak Approximation for `SL₁(A)` over `ℚ`

`PaperLib.RingTheory.IntegralClosure.IntegralOrder.WeakNormApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/IntegralOrder/WeakNormApprox.lean) · 3 public theorems · 2 definitions · 1,225 lines

Establishes local order unit stability modulo maximal-ideal powers and proves weak approximation for the reduced norm-one group `SL₁(A)` at any finite set of finite places of `ℚ`, combining local Nakayama–Matsushima commutator approximation (`LocalCommutatorApprox`) with global weak approximation in `ℚ` (`HasseMaassSchilling`), under standard Lean axioms.

**Main results**

- `PaperLib.IntegralOrder.exists_norm_one_weak_approx_rat`: weak approximation for `SL₁(A)` at any finite set of finite places of `ℚ`.
- `PaperLib.IntegralOrder.exists_pow_maximalIdeal_mul_le_localBaseChangeOrder`, `PaperLib.IntegralOrder.mem_localBaseChangeOrder_of_nat_smul_mem_and_notMem`: local-order denominator-clearing and integrality helpers over `ℚ`.

**Sources**: [Eichler 1938](https://doi.org/10.1007/bf01181104), *Über die Idealklassenzahl hyperkomplexer Systeme*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*


### Integral Closure of Monomial Ideals

`PaperLib.RingTheory.IntegralClosure.MonomialIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/MonomialIdeal.lean) · 12 public theorems · 0 definitions · 492 lines

This module establishes the exponent-multiple criterion for monomial membership in the integral closure of a monomial ideal over an arbitrary nontrivial commutative ring, proves Villarreal's characterization of the integral closure of a monomial ideal over an arbitrary field `k` and possibly infinite index type `ι` (Villarreal, *Monomial Algebras*, 2nd ed., 2015, Proposition 12.1.2), and illustrates the theorem with examples over `ℚ` and a counterexample over `ZMod 4`.

**Main results**

- `MvPolynomial.IsMonomialIdeal.monomial_mem_integralClosureIdeal_iff`: over `[CommRing R]` `[Nontrivial R]`, `monomial e 1 ∈ I.integralClosureIdeal` iff `(monomial e 1) ^ n ∈ I ^ n` for some `n ≥ 1`.
- `MvPolynomial.IsMonomialIdeal.mem_integralClosureIdeal_iff_field`, `MvPolynomial.IsMonomialIdeal.integralClosureIdeal_eq_span_field`, `MvPolynomial.IsMonomialIdeal.isMonomialIdeal_integralClosureIdeal_field`: Villarreal's characterization [Villarreal 2015, Proposition 12.1.2] that over a field `k` (with arbitrary variable type `ι`), the integral closure of a monomial ideal `I` is again a monomial ideal spanned by monomials `m` satisfying `m ^ n ∈ I ^ n` for some `n ≥ 1`.
- `MvPolynomial.isMonomialIdeal_span_sq_fin_two`, `MvPolynomial.isMonomialIdeal_integralClosureIdeal_span_sq_fin_two`, `MvPolynomial.X_zero_mul_X_one_mem_integralClosureIdeal_span_sq`, `MvPolynomial.X_zero_add_X_one_notMem_integralClosureIdeal_span_sq`: examples for `(X₀², X₁²)` in `MvPolynomial (Fin 2) ℚ`.
- `MvPolynomial.isMonomialIdeal_span_sq_fin_one_zmod_four`, `MvPolynomial.two_smul_X_zero_mem_integralClosureIdeal_span_sq_zmod_four`, `MvPolynomial.X_zero_notMem_integralClosureIdeal_span_sq_zmod_four`, `MvPolynomial.not_isMonomialIdeal_integralClosureIdeal_span_sq_zmod_four`: counterexample in `MvPolynomial (Fin 1) (ZMod 4)` showing that `[Field k]` cannot be relaxed to `[CommRing R]`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.IntegralClosure.MonomialIdeal` covering integral closure of monomial ideals over general rings and Villarreal's convex/exponent characterization over fields, with finite non-field failure over ℤ/4ℤ. (12 declarations; Villarreal 2015; Villarreal 2000; Herzog & Hibi 2010; Huneke & Swanson 2006)

**Sources**: [Villarreal 2015](https://doi.org/10.1201/b18224), *Monomial Algebras*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*


### Permanence of Integral Closure, Power Series Constants, and Conductor Criteria for N-1 Domains

`PaperLib.RingTheory.IntegralClosure.Permanence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/Permanence.lean) · 47 public theorems · 11 definitions · 997 lines

This module develops permanence properties of relative integral closure and relative integral closedness across arbitrary intersections, polynomial and multivariate polynomial algebras, binary and indexed products, and formal power series rings, together with conductor criteria for N-1 domains and sharpness counterexamples. All results are proved under standard Lean axioms.

**Main definitions**

- `Subring.isIntegrallyClosedIn_inf`, `Subring.isIntegrallyClosedIn_iInf`: indexed and binary intersections of integrally closed subrings remain integrally closed.
- `Subalgebra.isIntegrallyClosedIn_inf`, `Subalgebra.isIntegrallyClosedIn_iInf`: indexed and binary intersections of integrally closed subalgebras remain integrally closed.
- `Polynomial.integralClosureAlgEquiv`, `MvPolynomial.integralClosureAlgEquiv`: canonical algebra isomorphisms identifying the integral closure of `R[X]` (resp. `MvPolynomial σ R`) in `S[X]` (resp. `MvPolynomial σ S`) with polynomial rings over `integralClosure R S`.
- `integralClosureProdAlgEquiv`: canonical `R`-algebra isomorphism between `integralClosure R (A × B)` and `integralClosure R A × integralClosure R B`.
- `Pi.algebra'`, `Prod.algebraProd`: componentwise product algebra structures.
- `Ring.infiniteNilpotentTuple`: infinite tuple with nilpotent coordinates over `ℚ` that is not globally integral.
- `Ring.algClosureConstRatSubring`: subring `{f ∈ (AlgebraicClosure ℚ)[X] | f(0) ∈ ℚ}`.

**Main results**

- `Subring.isIntegrallyClosedIn_sInf`, `Subalgebra.isIntegrallyClosedIn_sInf`
- `Polynomial.isIntegrallyClosedIn_iff`, `MvPolynomial.isIntegrallyClosedIn_iff`
- `isIntegral_prod_iff`, `Prod.isIntegrallyClosedIn_iff`, `Prod.isIntegrallyClosed_iff`, `Pi.isIntegrallyClosedIn_iff`, `Pi.isIntegrallyClosed_iff`
- `Ring.pow_infiniteNilpotentTuple_succ`, `Ring.isNilpotent_infiniteNilpotentTuple`, `Ring.isIntegral_infiniteNilpotentTuple_apply`, `Ring.not_isIntegral_infiniteNilpotentTuple`
- `PowerSeries.isIntegrallyClosedIn_iff_isReduced`, `PowerSeries.isIntegrallyClosedIn_of_isReduced`, `PowerSeries.isIntegrallyClosedIn_int`, `PowerSeries.not_isIntegrallyClosedIn_zmod_four`
- `AlgEquiv.conductor_eq`, `Ring.conductor_ne_bot_of_isN1`, `Ring.conductor_fractionRing_ne_bot_of_isN1`, `Ring.isN1_of_conductor_ne_bot`, `Ring.isN1_iff_conductor_ne_bot`, `Ring.isN1_iff_conductor_fractionRing_ne_bot`
- `Ring.isDomain_algClosureConstRatSubring`, `Ring.conductor_algClosureConstRatSubring_ne_bot`, `Ring.not_isN1_algClosureConstRatSubring`, `Ring.not_isNoetherianRing_algClosureConstRatSubring`

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.IntegralClosure.Permanence` covering permanence of integral closedness under intersections, polynomials, power series, products, and conductor characterizations of N-1 rings. (47 declarations; Huneke & Swanson 2006; Matsumura 1987; Atiyah & Macdonald 1969; Bourbaki 1989)

**Sources**: [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Integral Closure of Ideals over Prüfer, Valuation, and Principal Ideal Domains

`PaperLib.RingTheory.IntegralClosure.Prufer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/Prufer.lean) · 18 public theorems · 0 definitions · 515 lines

This module develops closure and structural results for the integral closure of ideals `Ideal.integralClosureIdeal` over Prüfer domains (`IsPruferDomain`), valuation domains (`ValuationRing`), and integrally closed principal ideal domains (`IsPrincipalIdealRing` + `IsIntegrallyClosed`).

**Main declarations**

- `Ideal.integralClosureIdeal_eq_of_le_of_le_integralClosureIdeal`: equality `J.integralClosureIdeal = I.integralClosureIdeal` for any `I ≤ J ≤ I.integralClosureIdeal` over an arbitrary commutative ring.
- `Ideal.isIntegrallyClosedIdeal_bot_of_isReduced`, `Ideal.integralClosureIdeal_bot_of_isReduced`: over a reduced commutative ring, the zero ideal `⊥` is integrally closed (`(⊥ : Ideal R).integralClosureIdeal = ⊥`).
- `Ideal.isIntegrallyClosedIdeal_of_isPruferDomain`, `IsPruferDomain.isIntegrallyClosedIdeal`, `Ideal.isNormalIdeal_of_isPruferDomain`, `Ideal.isAsymptoticallyNormal_of_isPruferDomain`, `IsPruferDomain.iff_forall_isIntegrallyClosedIdeal`: every ideal (and hence every power) over a Prüfer domain is integrally closed, and an integral domain is a Prüfer domain if and only if every ideal of the domain is integrally closed.
- `Ideal.isIntegrallyClosedIdeal_of_valuationRing`, `ValuationRing.isIntegrallyClosedIdeal`: every ideal of a valuation domain is integrally closed.
- `Ideal.isIntegrallyClosedIdeal_of_isPrincipalIdealRing`: elementary proof via `Submodule.IsPrincipal` and `Ideal.isIntegrallyClosedIdeal_span_singleton` that every ideal of an integrally closed principal ideal domain is integrally closed.
- `Int.isIntegrallyClosedIdeal`, `Ideal.isIntegrallyClosedIdeal_span_six_int`, `Polynomial.rat_isIntegrallyClosedIdeal`, `HahnSeries.isIntegrallyClosedIdeal_valuation_integer_rat`, `Ideal.not_isIntegrallyClosedIdeal_span_X_sq_mvPolynomial`, `MvPolynomial.isIntegrallyClosed_and_not_isIntegrallyClosedIdeal_span_X_sq`, `Ideal.not_isReduced_and_not_isIntegrallyClosedIdeal_bot_zmod_four`: positive witnesses over `ℤ`, `ℚ[X]`, and the non-Noetherian valuation ring `(HahnSeries.valuation ℚ ℚ).integer`, and sharpness witnesses over `MvPolynomial (Fin 2) ℚ` and `ZMod 4` (reusing `Ideal.not_isIntegrallyClosedIdeal_monomialSquareIdeal` and re-exporting `Ideal.not_isIntegrallyClosedIdeal_bot_zmod_four` from `PaperLib.RingTheory.Filtration.IntegralClosure`).

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.IntegralClosure.Prufer` covering integral closure of ideals in Prüfer domains, valuation rings, and PIDs, including characterization of Prüfer domains via integrally closed ideals. (18 declarations; Huneke & Swanson 2006; Gilmer & Heinzer 1966; Matsumura 1987)

**Sources**: [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Gilmer & Heinzer 1966](https://doi.org/10.1017/s1446788700004304), *On the complete integral closure of an integral domain*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Iterative Root Closure, Ideal Integral Closure Power Descent, and Roitman's Theorem

`PaperLib.RingTheory.IntegralClosure.RootClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/RootClosure.lean) · 59 public theorems · 7 definitions · 1,444 lines

For a commutative ring extension $A \subseteq B$, the root-closure step $A^{\langle 1 \rangle}$ adjoins all elements $x \in B$ with $x^n \in A$ for some $n \ge 1$. Following Anderson--Dobbs--Roitman (1990, Prop. 1.1), iterating this construction over all finite levels $\ell \in \mathbb{N}$ and taking the directed union $\bigcup_{\ell \in \mathbb{N}} A^{\langle \ell \rangle}$ produces the root closure of $A$ in $B$ without transfinite recursion. Over $\mathbb{N}$-graded commutative rings, Roitman's homogeneous root-closure theorem (Roitman 1997, Cor. 1.5) shows that a homogeneous subring or subalgebra is root-closed whenever it is closed under extracting roots of homogeneous elements.

**Main declarations**

- `Subring.rootStep`, `Subring.rootClosureIter`, `Subring.rootClosureUnion`, `Subring.isRootClosedIn_rootClosureUnion`, `Subring.rootClosureUnion_eq_sInf`: iterative root-closure operator on subrings via finite directed unions.
- `Subalgebra.rootStep`, `Subalgebra.rootClosureIter`, `Subalgebra.rootClosureUnion`, `Subalgebra.isRootClosedIn_rootClosureUnion`, `Subalgebra.rootClosureUnion_eq_sInf`, `Subalgebra.rootClosureUnion_eq_rootClosureOperator`, `Subalgebra.bot_rootClosureUnion_eq_rootClosure`: iterative root closure on $R$-subalgebras and identification with `Subalgebra.rootClosureOperator` and `rootClosure`.
- `Ideal.mem_integralClosureIdeal_of_pow_mem_integralClosureIdeal_pow`: power descent for integral closure of ideals via the Veronese embedding of Rees algebras.
- `Subring.isRootClosedIn_of_homogeneous_roots`, `Subring.isHomogeneous_rootClosureUnion`, `Subring.rootClosureUnion_eq_sInf_homogeneous_root`, `Subalgebra.isRootClosedIn_of_homogeneous_roots`, `Subalgebra.isHomogeneous_rootClosureUnion`, `Subalgebra.rootClosureUnion_eq_sInf_homogeneous_root`, `GradedAlgebra.isHomogeneous_rootClosure`: Roitman's homogeneous root-closure criterion for $\mathbb{N}$-graded commutative rings and algebras.
- `Subalgebra.isRootClosedIn_bot_polynomial_int`, `Subalgebra.bot_rootClosureUnion_polynomial_int`, `Subalgebra.X_mem_rootStep_cuspidalRatSubalgebra`, `Subalgebra.rootStep_cuspidalRatSubalgebra_eq_top`, `Subalgebra.rootClosureUnion_cuspidalRatSubalgebra_eq_top`, `GradedAlgebra.isHomogeneousRootClosed_bot_zmodTwoTorsionQuotient`, `GradedAlgebra.not_isRootClosedIn_bot_zmodTwoTorsionQuotient`, `GradedAlgebra.zmodTwoNilpotent_mem_rootClosureUnion_bot`: concrete examples and a $\mathbb{Z}/2\mathbb{Z}$-graded counterexample showing the necessity of the $\mathbb{N}$-grading hypothesis.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.IntegralClosure.RootClosure` covering iterative root-closure construction of Anderson–Dobbs–Roitman, ideal integral closure power descent, and Roitman's homogeneous root-closure theorem for ℕ-graded rings. (59 declarations; Anderson, Dobbs & Roitman 1990; Roitman 1990; Roitman 2017; Brewer, Costa & McCrimmon 1979)

**Sources**: [Anderson, Dobbs & Roitman 1990](https://openalex.org/W2699997659), *Root closure in commutative rings*; [Roitman 1990](https://doi.org/10.1016/0022-4049(90)90124-z), *On the complete integral closure of a Mori domain*; [Roitman 2017](https://doi.org/10.1201/9780203756263-25), *On Root Closure in Noetherian Domains*; [Brewer, Costa & McCrimmon 1979](https://doi.org/10.1016/0021-8693(79)90201-1), *Seminormality and root closure in polynomial rings and algebraic curves*


### Pohst–Zassenhaus Round-2 Maximal Order Algorithm and Trace-Cramer Degree Bounds over `E[X]`

`PaperLib.RingTheory.IntegralClosure.RoundTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/RoundTwo.lean) · 39 public theorems · 12 definitions · 1,199 lines

This module formalizes the Pohst–Zassenhaus Round-2 algorithm for computing the integral closure `𝒪 = integralClosure E[X] K` of a univariate polynomial ring `E[X]` over a finite field `E` in a finite separable extension `K / E(X)`, together with the trace-Cramer coordinate degree bound for Riemann–Roch spaces `ℒ(r · P_∞)` when `∞` is totally ramified.

**Main definitions**

- `PaperLib.RingTheory.IsOrderBasis`: an `E[X]`-order basis `v : Fin D → K` with multiplication tensor `T : Fin D → Fin D → Fin D → E[X]` lying in `integralClosure E[X] K`.
- `PaperLib.RingTheory.tracePoly`, `PaperLib.RingTheory.gramPoly`, `PaperLib.RingTheory.discPoly`: trace, Gram matrix, and discriminant polynomial of an order multiplication tensor.
- `PaperLib.RingTheory.mulAt` and `PaperLib.RingTheory.derivMulAt`: the fiber algebra product at `α` and its derivative bilinear form.
- `PaperLib.RingTheory.radicalSubspace`: the kernel of `a ↦ a ^ (|E| ^ e)` in the fiber algebra.
- `PaperLib.RingTheory.multiplierSubspace`: the linear subspace of `E^D` representing `(X - α) · (A' / A)` in the Round-2 step.

**Main results**

- `PaperLib.RingTheory.IsOrderBasis.discPoly_ne_zero` and `PaperLib.RingTheory.IsOrderBasis.discPoly_mul_mem_span`: nonvanishing of the discriminant and Cramer containment `Δ(T) · 𝒪 ⊆ A`.
- `PaperLib.RingTheory.IsOrderBasis.local_maximality_of_multiplierSubspace_eq_bot`: the Pohst–Zassenhaus local maximality theorem (`U = ⊥ ⟹ A` is `(X - α)`-saturated in `𝒪`).
- `PaperLib.RingTheory.IsOrderBasis.eq_integralClosure_of_forall_multiplierSubspace_eq_bot`: global maximality when `Δ(T)` splits over a finite set `S` at which `U_α = ⊥`.
- `PaperLib.RingTheory.IsOrderBasis.updateBasis`: basis update along `C ∈ GL_D(E)` dividing the first `r` basis vectors by `X - α`, preserving `IsOrderBasis` and dropping `deg Δ` by `2 r`.
- `PaperLib.RingTheory.natDegree_coord_le_of_ord_ge`: trace-Cramer coordinate degree bound `deg(p_j) ≤ 3 L_0 + r` for functions in `ℒ(r · P_∞)`.

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Pohst & Zassenhaus 1989](https://doi.org/10.1017/cbo9780511661952), *Algorithmic Algebraic Number Theory*


### Constructive Round-2 Fiber-Algebra Primitives over `E[X]`

`PaperLib.RingTheory.IntegralClosure.RoundTwoFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/RoundTwoFiber.lean) · 9 public theorems · 11 definitions · 1,134 lines

This module provides constructive list-encoded implementations and exact mathematical specifications under standard Lean axioms for the finite-field linear-algebraic and tensor-update primitives of the Pohst–Zassenhaus Round-2 algorithm over `E[X]`:

- `PaperLib.RingTheory.fiberTensor`, `PaperLib.RingTheory.derivFiberTensor`: fiber multiplication and derivative tensors of an `E[X]`-order at `α : E`.
- `PaperLib.RingTheory.fiberMul`, `PaperLib.RingTheory.fiberPowPos`: bilinear fiber product and positive powering `u ^ (n + 1)`.
- `PaperLib.RingTheory.frobMatrix`, `PaperLib.RingTheory.radicalBasis`: `E`-linear Frobenius matrix `x ↦ x ^ qE` on the fiber algebra (requiring `1 ≤ qE`) and constructive basis of the `π`-radical `ker(F ^ D)`.
- `PaperLib.RingTheory.multiplierMatrix`, `PaperLib.RingTheory.multiplierBasis`: constructive basis of `multiplierSubspace T α N` via double-orthogonality parity check `H_N = kernelBasis D N_basis` (requiring `1 ≤ qE`).
- `PaperLib.RingTheory.tensorChangeBasis`, `PaperLib.RingTheory.tensorScaleAt`, `PaperLib.RingTheory.TensorShape`: factored `O(D^4 L)` tensor basis change and linear-factor scaling by `X - α`.

**Main definitions**

- `PaperLib.RingTheory.fiberTensor`, `PaperLib.RingTheory.derivFiberTensor`
- `PaperLib.RingTheory.fiberMul`, `PaperLib.RingTheory.fiberPowPos`
- `PaperLib.RingTheory.frobMatrix`, `PaperLib.RingTheory.radicalBasis`
- `PaperLib.RingTheory.multiplierMatrix`, `PaperLib.RingTheory.multiplierBasis`
- `PaperLib.RingTheory.tensorChangeBasis`, `PaperLib.RingTheory.tensorScaleAt`, `PaperLib.RingTheory.TensorShape`

**Main results**

- `PaperLib.RingTheory.length_fiberMul`
- `PaperLib.RingTheory.frobMatrix_mulVec_eq`, `PaperLib.RingTheory.frobMatrix_pow_mulVec_eq`
- `PaperLib.RingTheory.radicalBasis_spec`
- `PaperLib.RingTheory.multiplierBasis_spec`
- `PaperLib.RingTheory.tensorChangeBasis_spec`
- `PaperLib.RingTheory.tensorShape_tensorScaleAt`, `PaperLib.RingTheory.tensorScaleAt_spec`
- `PaperLib.RingTheory.natDegree_discPoly_le`

**Literature-linked results**

- *theorem, related* — Exact correctness specifications for Frobenius action, radical basis, multiplier basis, factored tensor update, and discriminant degree bound (9 declarations; Cohen 1993; Pohst & Zassenhaus 1989)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Pohst & Zassenhaus 1989](https://doi.org/10.1017/cbo9780511661952), *Algorithmic Algebraic Number Theory*


### Pohst–Zassenhaus Round-2 Linear Algebra, Basis Update, and Trace-Cramer Degree Bounds

`PaperLib.RingTheory.IntegralClosure.RoundTwoUpdate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/RoundTwoUpdate.lean) · 10 public theorems · 2 definitions · 1,172 lines

This module completes the Pohst–Zassenhaus Round-2 maximal order framework begun in `PaperLib.RingTheory.IntegralClosure.RoundTwo`:

- explicit finite-field linear-algebraic characterizations of `radicalSubspace` (as the kernel of iterated Frobenius `a ↦ a ^ (|E| ^ e)`) and `multiplierSubspace` (using only `T(α)` and `T'(α)`);
- the constructive basis update `IsOrderBasis.updateBasis` along `C ∈ GL_D(E)` dividing the first `r` rows by `X - α`, preserving `IsOrderBasis` and dividing `discPoly` by `(X - α) ^ (2 r)`;
- the trace-Cramer coordinate degree bound `natDegree_coord_le_of_ord_ge` showing `deg(p_j) ≤ 3 L_0 + r` for every `f = ∑ p_j(X) v_j ∈ integralClosure E[X] K` with `-ord_{P_∞}(f) ≤ r` at a unique infinite place `P_∞`.

**Main definitions**

- `PaperLib.RingTheory.frobPowAt`: iterated Frobenius `a ↦ a ^ (|E| ^ e)` in the fiber algebra.
- `PaperLib.RingTheory.radicalSubspace`: kernel of `frobPowAt` in `Fin D → E`.
- `PaperLib.RingTheory.multiplierSubspace`: finite-field subspace cutting out `(X - α) · (A' / A)`.
- `PaperLib.RingTheory.updateTensor`: transformed polynomial multiplication tensor after basis enlargement at `X - α`.

**Main results**

- `PaperLib.RingTheory.mem_radicalSubspace_iff`: exact equivalence with `piRadical`.
- `PaperLib.RingTheory.mem_multiplierSubspace_iff`: exact equivalence with `multiplierOrder`.
- `PaperLib.RingTheory.IsOrderBasis.updateBasis`: preservation of `IsOrderBasis` and discriminant degree drop `deg Δ(T') + 2 r = deg Δ(T)`.
- `PaperLib.RingTheory.natDegree_coord_le_of_ord_ge`: trace-Cramer coordinate degree bound `deg(p_j) ≤ 3 L_0 + r`.

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Pohst & Zassenhaus 1989](https://doi.org/10.1017/cbo9780511661952), *Algorithmic Algebraic Number Theory*


### Root Closure, Traverso--Swan Seminormality, and Radical Conductors

`PaperLib.RingTheory.IntegralClosure.Seminormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/Seminormal.lean) · 68 public theorems · 10 definitions · 978 lines

For a commutative $R$-algebra $S$, this module develops relative and absolute root closedness, Traverso--Swan seminormality, the root-closure and seminormalization closure operators on `Subalgebra R S`, Swan's cubic identity and uniqueness criterion, comparison across reduced von Neumann regular extensions and fraction fields, permanence under intersections, binary products, and localizations, Traverso's radical conductor theorem, and strict hierarchy separation witnesses.

**Main declarations**

- `IsRootClosedIn`, `IsRootClosed`, `rootClosure`, `Subalgebra.rootClosureOperator`, `IsSeminormalIn`, `seminormalClosure`, `Subalgebra.seminormalClosureOperator`, `IsSeminormal`: root closedness, seminormality, closure subalgebras, and closure operators.
- `seminormalClosure_le_rootClosure`, `rootClosure_le_integralClosure`, `swan_sub_cube_eq`, `eq_of_sq_eq_of_cube_eq`, `isSeminormal_iff_existsUnique`: closure hierarchy and Swan uniqueness.
- `IsSeminormal.isSeminormalIn`, `isSeminormal_iff_isSeminormalIn_of_vonNeumannRegular`, `isSeminormal_iff_isSeminormalIn_fractionRing`, `isSeminormal_iff_isSeminormalIn_integralClosure`, `IsRootClosed.isSeminormal`, `IsSeminormal.of_isLocalization`: comparison and permanence.
- `Subalgebra.conductorIdeal_isRadical`, `Subalgebra.comap_conductorIdeal_isRadical`, `TauCeti.Algebra.conductor_isRadical`: Traverso's radical conductor theorem.
- `cuspidalRatSubalgebra`, `pinchedNodalSubalgebra`, `isIntegrallyClosed_zmod_four`, `cuspidalRatSubalgebra_conductorIdeal`, `isSeminormal_pinchedNodalSubalgebra_rat`, `isSeminormal_nodeAlgebra_int`, `isRootClosed_pinchedNodalSubalgebra_zmod_two`, `not_isIntegrallyClosed_pinchedNodalSubalgebra_zmod_two`: strict separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.IntegralClosure.Seminormal` covering traverso–Swan seminormality, `b³ = c²` cubic uniqueness criterion, closure operators, Traverso's radical conductor theorem, and cuspidal/nodal separation curves. (68 declarations; Traverso 1970; Swan 1980; Brewer, Costa & McCrimmon 1979)

**Sources**: [Traverso 1970](https://openalex.org/W573152436), *Seminormality and Picard group*; [Swan 1980](https://doi.org/10.1016/0021-8693(80)90318-x), *On seminormality*; [Brewer, Costa & McCrimmon 1979](https://doi.org/10.1016/0021-8693(79)90201-1), *Seminormality and root closure in polynomial rings and algebraic curves*


### Power Descent, Localization Denominator Clearing, and Radical Non-Powers

`PaperLib.RingTheory.IntegralClosure.SquareDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/SquareDescent.lean) · 19 public theorems · 1 definitions · 489 lines

This module develops $n$-th power and square descent in integrally closed domains, submonoid localization denominator clearing across scalar towers of adjoined subalgebras, fraction-ring tower power and square descent equivalences, non-$n$-th-power criteria for uniformizer-unit products in proper radical principal ideals, and illustrative examples:

1. **Power and Square Descent in Integrally Closed Domains**: In an integrally closed domain $B$, if $b^n = d^n c$ with $n \neq 0$ and $d \neq 0$, then $c$ is an $n$-th power in $B$ (`IsIntegrallyClosed.exists_pow_eq_of_pow_eq_mul_pow`), and in particular $b^2 = d^2 c$ with $d \neq 0$ implies `IsSquare c` (`IsIntegrallyClosed.isSquare_of_sq_eq_mul_sq`). Consequently, for any fraction field $F$ of $B$, $\iota_{B, F}(c)$ is an $n$-th power (for every $n \in \mathbb{N}$, including $n = 0$) or a square in $F$ if and only if $c$ is an $n$-th power or a square in $B$ (`IsIntegrallyClosed.exists_pow_eq_algebraMap_iff`, `IsIntegrallyClosed.isSquare_algebraMap_iff`). Over $\mathbb{Z}$, $6^2 = 3^2 \cdot 4$ illustrates square descent (`Int.isSquare_four_of_sq_eq_mul_sq`), whereas in the non-integrally-closed quadratic order $\mathbb{Z}[2i] \subseteq \mathbb{Z}[i]$ (`GaussianInt.subringTwoI`, characterized by even imaginary part via `GaussianInt.mem_subringTwoI_iff`), $(2i)^2 = 2^2 \cdot (-1)$ fails to descend to a square (`GaussianInt.not_isSquare_neg_one_subringTwoI`, `GaussianInt.exists_sq_eq_mul_sq_not_isSquare_subringTwoI`, `GaussianInt.not_isIntegrallyClosed_subringTwoI`).
2. **Localization Denominator Clearing, Tower Power Descent, and Radical Non-Powers**: Over a scalar tower $A \to K \to L$ of commutative semirings where $K$ is a localization of $A$ at a submonoid $M \subseteq A$, every element of $K[S] \subseteq L$ clears denominators into $A[S]$ via some $m \in M$ (`Algebra.exists_mem_algebraMap_mul_mem_adjoin_of_isLocalization`), specializing over integral domains with fraction ring $K$ to a nonzero denominator $d \in A$ (`Algebra.exists_ne_zero_algebraMap_mul_mem_adjoin_of_isFractionRing`). When $A$ and $L$ are domains, $A$ acts faithfully on $L$, and $A[S]$ is integrally closed, an image of $c \in A$ in $K[S]$ is an $n$-th power (for every $n \in \mathbb{N}$) or a square in $K[S]$ if and only if its image in $A[S]$ is an $n$-th power or a square in $A[S]$ (`Algebra.exists_pow_eq_algebraMap_adjoin_of_isFractionRing`, `Algebra.exists_pow_eq_algebraMap_adjoin_iff_of_isFractionRing`, `Algebra.isSquare_algebraMap_adjoin_of_isSquare_of_isFractionRing`, `Algebra.isSquare_algebraMap_adjoin_iff_of_isFractionRing`). Finally, in any integral domain $B$, if $\pi \neq 0$ generates a proper radical principal ideal $(\pi) \subsetneq B$ and $u \in B^\times$, then $\pi u$ is not an $n$-th power in $B$ for any $n \ge 2$ (`Ideal.IsRadical.not_exists_pow_eq_mul_of_isUnit`) and in particular is not a square in $B$ (`Ideal.IsRadical.not_isSquare_mul_of_isUnit`, illustrated over $\mathbb{Z}$ by `Int.not_isSquare_two_mul_neg_one`).

**Main declarations**

- `IsIntegrallyClosed.exists_pow_eq_of_pow_eq_mul_pow`, `IsIntegrallyClosed.isSquare_of_sq_eq_mul_sq`: $n$-th power and square descent from $b^n = d^n c$ ($d \neq 0$) in an integrally closed domain.
- `IsIntegrallyClosed.exists_pow_eq_algebraMap_iff`, `IsIntegrallyClosed.isSquare_algebraMap_iff`: fraction-field $n$-th power and square reflection equivalences for integrally closed domains.
- `Int.isSquare_four_of_sq_eq_mul_sq`, `GaussianInt.subringTwoI`, `GaussianInt.subringTwoI_def`, `GaussianInt.mem_subringTwoI_iff`, `GaussianInt.not_isSquare_neg_one_subringTwoI`, `GaussianInt.exists_sq_eq_mul_sq_not_isSquare_subringTwoI`, `GaussianInt.not_isIntegrallyClosed_subringTwoI`: example over $\mathbb{Z}$ and counterexample in the quadratic order $\mathbb{Z}[2i] \subseteq \mathbb{Z}[i]$.
- `Algebra.exists_mem_algebraMap_mul_mem_adjoin_of_isLocalization`, `Algebra.exists_ne_zero_algebraMap_mul_mem_adjoin_of_isFractionRing`: submonoid localization and fraction-ring denominator clearing from $K[S]$ into $A[S]$.
- `Algebra.exists_pow_eq_algebraMap_adjoin_of_isFractionRing`, `Algebra.exists_pow_eq_algebraMap_adjoin_iff_of_isFractionRing`, `Algebra.isSquare_algebraMap_adjoin_of_isSquare_of_isFractionRing`, `Algebra.isSquare_algebraMap_adjoin_iff_of_isFractionRing`: scalar-tower $n$-th power and square descent equivalences from $K[S]$ to an integrally closed subalgebra $A[S]$.
- `Ideal.IsRadical.not_exists_pow_eq_mul_of_isUnit`, `Ideal.IsRadical.not_isSquare_mul_of_isUnit`, `Int.not_isSquare_two_mul_neg_one`: non-$n$-th-power ($n \ge 2$) and non-square criteria for uniformizer-unit products of proper radical principal ideals, together with an example over $\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.IntegralClosure.SquareDescent` covering radical and square descent in integrally closed domains, localization denominator clearing, and non-integrally-closed witnesses such as `ℤ[2i]`. (19 declarations; Huneke & Swanson 2006; Atiyah & Macdonald 1969; Bourbaki 1989)

**Sources**: [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Integral Closedness of the Integral Tilt and the Dwork–Cuntz–Deninger Witt Bridge

`PaperLib.RingTheory.IntegralClosure.TiltPlusDworkInterop.DworkCuntzBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/IntegralClosure/TiltPlusDworkInterop/DworkCuntzBridge.lean) · 63 public theorems · 6 definitions · 842 lines

This module develops the interoperability bridge between the integral tilt `uniformTilt.plusSubring` of a complete Hausdorff uniform Tate ring and the Dwork / Cuntz–Deninger ghost descriptions of `p`-typical Witt vectors.

**Main results**

- ### 1. Integral Closedness of `uniformTilt.plusSubring`
- `RingTheory.UniformTiltWittInterop.plusSubring_isIntegrallyClosed_in_tilt`: `IsIntegrallyClosedIn (uniformTilt.plusSubring p h) (uniformTilt p B)` when `uniformTilt p B` is a Tate ring.
- `RingTheory.UniformTiltWittInterop.integralClosure_plusSubring_eq_bot`, `RingTheory.UniformTiltWittInterop.integralClosure_plusSubring_toSubring_eq`, and `RingTheory.UniformTiltWittInterop.mem_plusSubring_of_isIntegral`: triviality of the integral closure of `uniformTilt.plusSubring p h` in `uniformTilt p B`.
- `RingTheory.UniformTiltWittInterop.mem_plusSubring_of_pow_mem_tilt`: unconditional root-closedness of `uniformTilt.plusSubring p h` without requiring `uniformTilt p B` to be Tate.
- `RingTheory.UniformTiltWittInterop.plusSubring_isIntegrallyClosed_of_sharp` and `RingTheory.UniformTiltWittInterop.isRingOfIntegralElements_plusSubring_of_sharp`: integral closedness and ring-of-integral-elements structure from a compatible pseudouniformizer.
- `RingTheory.UniformTiltWittInterop.plusSubring_powerBounded_eq_powerBoundedSubring`: identification of the integral tilt of `B°` with `(B♭)°`.
- `RingTheory.UniformTiltWittInterop.plusSubring_isIntegrallyClosed_of_charP`: direct transport of integral closedness in characteristic `p` along `uniformTilt.equivOfCharP`.
- `RingTheory.UniformTiltWittInterop.map_mem_plusSubring_of_isIntegral`: functorial integral closedness along continuous plus-preserving ring homomorphisms.
- ### 2. Dwork Ghost Subring, Frobenius-Lift Compatibility, and Cuntz–Deninger Bridge
- `RingTheory.UniformTiltWittInterop.dworkSubringEquivOfFrobeniusLift` and `RingTheory.UniformTiltWittInterop.dworkRingEquiv_frobeniusLift_compat`: canonical ring isomorphism between Dwork ghost subrings for distinct mod-`p` Frobenius lifts and compatibility with `WittVector.dworkRingEquiv`.
- `RingTheory.UniformTiltWittInterop.piMap_mem_dworkSubring`, `RingTheory.UniformTiltWittInterop.dworkSubringMap`, and `RingTheory.UniformTiltWittInterop.dworkSubringMapEquiv`: unconditional functoriality of Dwork ghost subrings along arbitrary ring homomorphisms via Dwork's ghost image theorem.
- `RingTheory.UniformTiltWittInterop.dworkSubring_toAddSubgroup_eq_cuntzDeningerX` and `RingTheory.UniformTiltWittInterop.dworkSubringEquivCuntzDeningerX`: additive identification of `WittVector.dworkSubring p σ` with `WittVector.cuntzDeningerX p R`.
- `RingTheory.UniformTiltWittInterop.isModPFrobeniusLift_iff_ghostMap_subset_dworkSubring` and `RingTheory.UniformTiltWittInterop.isModPFrobeniusLift_iff_teichmuller_mem_dworkSubring`: exact bidirectional Dwork characterizations of mod-`p` Frobenius lifts.
- ### 3. Canonical Frobenius Lifts and `p`-Regularity on Perfection Witt Rings
- `RingTheory.UniformTiltWittInterop.isSMulRegular_p_wittVector_of_perfectRing`: injectivity of multiplication by `p` on `WittVector p R` for any perfect ring `R` of characteristic `p`.
- `RingTheory.UniformTiltWittInterop.wittUniformTiltDworkEquiv`, `RingTheory.UniformTiltWittInterop.wittPlusSubringDworkEquiv`, and `RingTheory.UniformTiltWittInterop.wittPlusSubringDworkEquiv_congr_plusEquiv`: canonical Dwork isomorphisms for iterated Witt rings over `uniformTilt p B` and `uniformTilt.plusSubring p h`, compatible with `uniformTilt.plusEquiv`.
- ### 4. Counterexample for Non-Frobenius Endomorphisms
- `RingTheory.UniformTiltWittInterop.not_mem_dworkSubring_teichmuller_polynomial_zmod`: necessity of the mod-`p` Frobenius-lift hypothesis for `WittVector.dworkSubring`.

**Literature-linked results**

- *theorem, close match* — Proves integral closedness of `uniformTilt.plusSubring` in `uniformTilt`, power-bounded identification, and characteristic-p functoriality. (20 declarations; Scholze 2012; Scholze & Weinstein 2020)
- *theorem, close match* — Proves functoriality of Dwork ghost subrings, equivalence with Cuntz–Deninger's additive subgroup X(R), and Frobenius-lift criteria. (43 declarations; Cuntz & Deninger 2015; Dwork 1960)

**Sources**: [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Cuntz & Deninger 2015](https://doi.org/10.1016/j.jalgebra.2015.05.029), *Witt vector rings and the relative de Rham Witt complex*; [Dwork 1960](https://doi.org/10.2307/2372974), *On the Rationality of the Zeta Function of an Algebraic Variety*


