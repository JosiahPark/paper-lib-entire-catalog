# Random Matrix — UnitaryWeingarten – WishartSpectralTail

Area `PaperLib.Probability.RandomMatrix` of DeepMind's PaperLib: 313 modules, 6,417 public theorems, 1,602 definitions. This file is part 4 of 4 (30 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `UnitaryWeingarten/Asymptotics` | 24 | Asymptotics of the Unitary Weingarten Function and Reflection-Order Intervals |
| `UnitaryWeingarten/ComplexReflection` | 71 | Complex Reflections, Reflection Matrices, and Neretin Projections |
| `UnitaryWeingarten/ComplexSphere` | 29 | Complex Unit Sphere Moments, Phase Invariance, and Unitary Invariance |
| `UnitaryWeingarten/GroupAlgebra` | 66 | Symmetric-Group Convolution, Content Polynomials, and the Algebraic Weingarten Function |
| `UnitaryWeingarten/HaarFactorization` | 27 | Haar Factorization on `U(n)` via Complex Reflections and Virtual Isometries |
| `UnitaryWeingarten/WeingartenFormula` | 6 | Unitary Weingarten Calculus on `U(n)` |
| `VarianceProfileDyson/BipartiteDyson` | 27 | Vector Dyson Identities, Cone Uniqueness, Conjugation Symmetry, and Asymptotics |
| `VarianceProfileDyson/CutPlaneResolvent` | 73 | Cut-Plane Geometry, Variance Profiles, and Gram Resolvent Duality |
| `VarianceProfileDyson/DeterministicEquivalent` | 15 | Asymptotic Diagonal Equivalence, Vitali Extension, and Empirical Stieltjes Convergence |
| `VarianceProfileDyson/DysonFixedPoint` | 43 | Cut-Plane Square Root, Poincaré Contraction, and Bipartite Dyson Fixed Point |
| `VarianceProfileDyson/DysonKacKrein` | 66 | Kac--Krein Representation, Derivatives, Trace Duality, and Marchenko--Pastur Reductions |
| `VarianceProfileDyson/HlnResolvent` | 26 | Hachem--Loubaton--Najim Intermediate Diagonal Resolvent and Contraction Domain |
| `VarianceProfileDyson/ResolventConcentration` | 12 | Leave-One-Out Approximation, Coupled Dyson Contraction, and Benchmarks |
| `VarianceProfileDyson/RowConcentration` | 11 | Leave-One-Out Woodbury Identities and Row-Level McDiarmid Concentration |
| `VarianceProfileDyson/SpectralGap` | 74 | Transpose Duality, Dyson Spectral Gap at Zero, and Effective Regularization Limits |
| `WalkTraceMoment` | 8 | Closed-Walk Trace Expansion, Gaussian Comparison, and Wigner Moment Bounds |
| `WeakWignerWords` | 73 | Weak Wigner Words, Equivalence Classes, and Canonical Word Counting |
| `WignerSemicircleRigidity` | 31 | Wigner Semicircle Exterior Tails, Bulk Eigenvalue Rigidity, and GUE/GOE Invariance |
| `WignerSemicircleRigidityCore1` | 34 | Wigner Semicircle Density, Stieltjes Transform Concentration, and Extreme Eigenvalues |
| `WishartAdaptiveQuery` | 26 | Adaptive Orthonormal Query Decomposition of Real Wishart Matrices |
| `WishartClt` | 7 | Wishart-to-GOE Total Variation CLT (`n ≫ d³`), Quantitative KL Bound, and Sharpness |
| `WishartExtremeEigenvalues` | 21 | Extreme-Eigenvalue Tail Bounds for Standard Real Wishart Matrices |
| `WishartHouseholderChart` | 11 | Householder–Stereographic Chart for the Smallest Eigenvalue of a Wishart Matrix |
| `WishartInverseTrace` | 3 | Inverse-Wishart Trace Moments and Frobenius Tail Bounds |
| `WishartJointChart` | 7 | Householder Chart for the Smallest Two Wishart Eigenvalues |
| `WishartMoments` | 7 | Wishart Trace-of-Square Identity and Operator-Norm Second-Moment Bounds |
| `WishartSchurComplement` | 11 | Schur-Complement Rank-One Updates and Householder Residual Reductions |
| `WishartSecondEigenvalue` | 2 | Second-Smallest Eigenvalue Tail Bound for a Standard Real Wishart Matrix |
| `WishartSparseTail` | 22 | Non-Asymptotic Entrywise and Sparse Operator-Norm Tails for Wishart Matrices |
| `WishartSpectralTail` | 7 | Smallest-Eigenvalue Tails and Inverse Moments of Standard Wishart Matrices |

### Asymptotics of the Unitary Weingarten Function and Reflection-Order Intervals

`PaperLib.Probability.RandomMatrix.UnitaryWeingarten.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/UnitaryWeingarten/Asymptotics.lean) · 24 public theorems · 5 definitions · 1,106 lines

This module establishes the Cayley reflection length, geodesic interval decompositions on `PaperLib.Equiv.Perm.ReflectionOrder`, and the large-dimension asymptotic decay and leading Möbius limit of the algebraic unitary Weingarten function `Weingarten.weingartenFun (n : ℂ) σ` as `n → ∞`.

**Main definitions**

- `PaperLib.Perm.cayleyLength`: reflection length `Fintype.card α - TauCeti.orbitCount σ`.
- `PaperLib.Perm.reflectionIntervalIccEquivIic`: order isomorphism between `[σ, τ]` and `[1, σ⁻¹ * τ]` in `PaperLib.Equiv.Perm.ReflectionOrder` when `PaperLib.Equiv.Perm.ReflectionLE σ τ`.
- `PaperLib.Perm.reflectionIntervalIicSumCongrEquiv`: order isomorphism decomposing the lower interval below `Equiv.sumCongr σ τ` into the product of the lower intervals below `σ` and `τ`.

**Main results**

- `PaperLib.Perm.reflectionOrder_mu_bot_inv_mul_eq_mu`: translation invariance of the Möbius function on `PaperLib.Equiv.Perm.ReflectionOrder` intervals.
- `PaperLib.Perm.sameCycle_of_cayleyLength_triple_eq`: geodesic triple factorization preserves cycle containment.
- `PaperLib.Perm.reflectionOrder_mu_bot_sumCongr`: multiplicativity of `IncidenceAlgebra.mu` on `Equiv.sumCongr` permutations.
- `PaperLib.Weingarten.norm_weingartenFun_le_two_mul_pow`, `PaperLib.Weingarten.exists_norm_weingartenFun_le_mul_pow`, and `PaperLib.Weingarten.tendsto_pow_mul_weingartenFun`: uniform bound, Cayley-length decay `O(n^{-(k + ℓ(σ))})`, and convergence of `n^{k + ℓ(σ)} Wg_{k, n}(σ)` to `μ(⊥, σ)`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for Cayley reflection-order intervals, Mobius functions on the symmetric group, and asymptotic expansions of the unitary Weingarten function. (24 declarations; Collins 2002; Collins & Śniady 2006; Weingarten 1978; Collins, Matsumoto & Novak 2022)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Collins 2002](https://arxiv.org/abs/math-ph/0205010), *Moments and cumulants of polynomial random variables on unitary groups, the Itzykson-Zuber integral and free probability*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*; [Weingarten 1978](https://doi.org/10.1063/1.523807), *Asymptotic behavior of group integrals in the limit of infinite rank*; [Collins, Matsumoto & Novak 2022](https://doi.org/10.1090/noti2474), *The Weingarten Calculus*


### Complex Reflections, Reflection Matrices, and Neretin Projections

`PaperLib.Probability.RandomMatrix.UnitaryWeingarten.ComplexReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/UnitaryWeingarten/ComplexReflection.lean) · 71 public theorems · 10 definitions · 1,306 lines

Flags: 3 formalization caveats

This module develops the deterministic linear-algebraic and measurable theory of complex reflections on `ℂⁿ`, the explicit reflection matrix `R_n(x)` (`Matrix.reflectionMat`) and its rank-one difference `P_n(x) = I - R_n(x)` (`Matrix.reflectionDiffMat`), the top-left block embedding `V ↦ diag(V, 1)` (`Matrix.unitaryBlockDiagOne`), Neretin's projection `π_n : U(n + 1) → U(n)` (`Matrix.neretinProj`), and the measurable equivalence `S^{2n+1} × U(n) ≃ᵐ U(n + 1)` (`Matrix.reflectionBlockEquiv`).

**Main declarations**

- `Matrix.complexReflectionLinear`, `Matrix.complexReflectionMat`, `Matrix.IsComplexReflection`: complex reflections `v ↦ v - (1 - α) (⟪a, v⟫_ℂ / ⟪a, a⟫_ℂ) a` on `EuclideanSpace ℂ (Fin n)`, unitarity (`Matrix.complexReflectionMat_mem_unitaryGroup`), and existence and uniqueness of a complex reflection mapping one unit vector to another (`Matrix.existsUnique_isComplexReflection_mulVec_eq`).
- `Matrix.reflectionMat`, `Matrix.reflectionDiffMat`, `Matrix.reflectionUnitary`: the explicit reflection matrix sending `e_{n+1}` to a unit vector `x`, its rank-one difference `I - R_n(x)` with explicit block entry formulas, measurability (`Matrix.measurable_reflectionUnitary`), and continuity off the pole `x_{n+1} = 1` (`Matrix.continuousOn_reflectionUnitary`).
- `Matrix.unitaryBlockDiagOne`: the monoid embedding `U(n) →* U(n + 1)` placing `V` in the top-left `n × n` block, characterized by stabilizing `e_{n+1}` (`Matrix.mem_range_unitaryBlockDiagOne_iff`).
- `Matrix.lastColSphere`, `Matrix.neretinProj`, `Matrix.reflectionBlockEquiv`: the last-column projection `U(n + 1) → S^{2n+1}`, Neretin's projection `U(n + 1) → U(n)`, the factorization `(reflectionUnitary (lastColSphere U))⁻¹ * U = unitaryBlockDiagOne (neretinProj U)`, the measurable equivalence `S^{2n+1} × U(n) ≃ᵐ U(n + 1)`, and left-action compatibility (`Matrix.exists_unitaryBlockDiagOne_mul_reflectionUnitary`).

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for complex reflections, Neretin projections U(n + 1) -> U(n), and measurable sphere-unitary block decompositions. (71 declarations; Neretin 2002; Bourgade, Hughes, Nikeghbali & Yor 2008; Bourgade, Nikeghbali & Rouault 2009; Diaconis & Shahshahani 1987)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Neretin 2002](https://doi.org/10.1215/s0012-7094-02-11423-9), *Hua-type integrals over unitary groups and over projective limits of unitary groups*; [Bourgade, Hughes, Nikeghbali & Yor 2008](https://doi.org/10.1215/00127094-2008-046), *The characteristic polynomial of a random unitary matrix: A probabilistic approach*; [Diaconis & Shahshahani 1987](https://doi.org/10.1017/s0269964800000255), *The Subgroup Algorithm for Generating Uniform Random Variables*; [Bourgade, Nikeghbali & Rouault 2009](https://doi.org/10.1093/imrn/rnp092), *Circular Jacobi Ensembles and Deformed Verblunsky Coefficients*


### Complex Unit Sphere Moments, Phase Invariance, and Unitary Invariance

`PaperLib.Probability.RandomMatrix.UnitaryWeingarten.ComplexSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/UnitaryWeingarten/ComplexSphere.lean) · 29 public theorems · 3 definitions · 762 lines

This module develops the reusable probability toolkit on the complex unit sphere `Metric.sphere (0 : EuclideanSpace ℂ (Fin n)) 1` equipped with the uniform sphere measure `TauCeti.Probability.uniformSphereMeasure (EuclideanSpace ℂ (Fin n))`.

**Main declarations**

- `LinearIsometryEquiv.restrictScalars`: scalar restriction of a linear isometric equivalence.
- `ProbabilityTheory.complexToRealIso`: realification isometry `EuclideanSpace ℂ (Fin n) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin n × Fin 2)`.
- `ProbabilityTheory.map_normSq_uniformSphereMeasure_complex`: the coordinatewise squared moduli of a uniform complex sphere vector follow `dirichletMeasure (fun _ : Fin n ↦ (1 : ℝ))`.
- `ProbabilityTheory.phaseRotationLinearIsometryEquiv`, `ProbabilityTheory.map_phaseRotation_uniformSphereMeasure`: coordinatewise phase rotations and phase invariance of `uniformSphereMeasure`.
- `ProbabilityTheory.map_unitary_uniformSphereMeasure`: invariance of `uniformSphereMeasure` under the unitary group action `Matrix.UnitaryGroup.toLinearIsometryEquiv`.
- `ProbabilityTheory.integral_prod_norm_sq_pow_uniformSphereMeasure_complex`: real monomial moments of squared moduli in rising-factorial, `Nat.ascFactorial`, range-product, and complex cast forms.
- `ProbabilityTheory.integral_prod_pow_mul_conj_pow_uniformSphereMeasure_complex`: general complex sphere monomial moments.
- `ProbabilityTheory.nullSingletonClass_uniformSphereMeasure_complex`, `ProbabilityTheory.ae_norm_apply_lt_one_uniformSphereMeasure_complex`, `ProbabilityTheory.ae_apply_ne_one_uniformSphereMeasure_complex`: null-singleton theorem and almost-sure coordinate bounds.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for uniform complex unit sphere measures, phase and unitary invariance, and exact polynomial sphere moments. (29 declarations; Zyczkowski & Sommers 2000; Diaconis & Shahshahani 1987; Bourgade, Hughes, Nikeghbali & Yor 2008; Collins & Śniady 2006)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Zyczkowski & Sommers 2000](https://doi.org/10.1088/0305-4470/33/10/307), *Truncations of random unitary matrices*; [Diaconis & Shahshahani 1987](https://doi.org/10.1017/s0269964800000255), *The Subgroup Algorithm for Generating Uniform Random Variables*; [Bourgade, Hughes, Nikeghbali & Yor 2008](https://doi.org/10.1215/00127094-2008-046), *The characteristic polynomial of a random unitary matrix: A probabilistic approach*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*


### Symmetric-Group Convolution, Content Polynomials, and the Algebraic Weingarten Function

`PaperLib.Probability.RandomMatrix.UnitaryWeingarten.GroupAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/UnitaryWeingarten/GroupAlgebra.lean) · 66 public theorems · 6 definitions · 1,355 lines

Flags: 1 formalization caveat

This module develops the symmetric-group algebra $\mathbb{C}[\mathfrak{S}_k]$ infrastructure underlying unitary Weingarten calculus:

1. **Convolution and group-algebra isomorphism**: convolution `Weingarten.permConv`, the identity delta `Weingarten.permDelta`, and the canonical linear isomorphism `Weingarten.toMonoidAlgebra` onto `MonoidAlgebra ℂ (Equiv.Perm (Fin k))`, together with associativity, unit laws, central commutativity for class functions, inversion symmetry, and Specht character convolution orthogonality (`Weingarten.permConv_spechtChar`).
2. **Content polynomials and Frobenius hook cancellation**: the shifted content product `Weingarten.partitionContentProd`, its Schur–Weyl evaluation at natural numbers via `TauCeti.weylModuleOfShape`, exact vanishing characterization `Weingarten.partitionContentProd_ne_zero_iff`, sign-conjugate reflection `Weingarten.partitionContentProd_neg`, Durfee square size `YoungDiagram.durfee`, and the Frobenius hook cancellation identity `Weingarten.partitionContentProd_sub_one_div`.
3. **Gram function**: `Weingarten.gramFun` ($G_{k,z}(\sigma) = z^{\kappa(\sigma)}$), its character expansion `Weingarten.gramFun_eq_sum_spechtChar` for all $z \in \mathbb{C}$, central idempotent decomposition `Weingarten.toMonoidAlgebra_gramFun`, sign reflection `Weingarten.gramFun_neg`, and invertibility criterion `Weingarten.isUnit_toMonoidAlgebra_gramFun_iff`.
4. **Algebraic Weingarten function**: `Weingarten.weingartenFun`, its central idempotent decomposition `Weingarten.toMonoidAlgebra_weingartenFun`, exact convolution inverse laws at nonsingular parameters, unconditional Moore–Penrose pseudoinverse identities and uniqueness among class functions (`Weingarten.eq_weingartenFun_of_pseudoInverse`), conjugation/inversion/sign symmetries, and explicit degree $1$ and $2$ evaluations.

**Main declarations**

- `Weingarten.permConv`, `Weingarten.permDelta`, `Weingarten.toMonoidAlgebra`, `Weingarten.toMonoidAlgebra_coeff`, `Weingarten.toMonoidAlgebra_permConv`, `Weingarten.toMonoidAlgebra_permDelta`, `Weingarten.toMonoidAlgebra_injective`, `Weingarten.permConv_assoc`, `Weingarten.permConv_permDelta`, `Weingarten.permDelta_permConv`, `Weingarten.permConv_comm_of_isClassFun`, `Weingarten.permConv_eq_sum_mul_of_inv_eq`, `Weingarten.permConv_spechtChar`.
- `Weingarten.partitionContentProd`, `Weingarten.partitionContentProd_natCast_eq`, `Weingarten.partitionContentProd_ne_zero_of_le`, `Weingarten.partitionContentProd_natCast_eq_zero_iff`, `Weingarten.partitionContentProd_ne_zero_iff`, `Weingarten.partitionContentProd_neg`, `Weingarten.partitionContentProd_sub_one_div`.
- `Weingarten.gramFun`, `Weingarten.gramFun_eq_sum_spechtChar`, `Weingarten.toMonoidAlgebra_gramFun`, `Weingarten.gramFun_neg`, `Weingarten.isUnit_toMonoidAlgebra_gramFun_iff`.
- `Weingarten.weingartenFun`, `Weingarten.toMonoidAlgebra_weingartenFun`, `Weingarten.permConv_gramFun_weingartenFun_eq_permDelta`, `Weingarten.permConv_weingartenFun_gramFun_eq_permDelta`, `Weingarten.permConv_gramFun_weingartenFun_gramFun`, `Weingarten.permConv_weingartenFun_gramFun_weingartenFun`, `Weingarten.eq_weingartenFun_of_pseudoInverse`, `Weingarten.weingartenFun_neg`, `Weingarten.weingartenFun_conj`, `Weingarten.weingartenFun_inv`, `Weingarten.weingartenFun_one`, `Weingarten.weingartenFun_two_one`, `Weingarten.weingartenFun_two_swap`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for symmetric-group convolution, Young-diagram content polynomials, Specht characters, and the algebraic unitary Weingarten function. (66 declarations; Collins & Śniady 2006; Collins 2002; Matsumoto & Novak 2010; Collins, Matsumoto & Novak 2022)

**Sources**: [James & Kerber 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*; [Collins 2002](https://arxiv.org/abs/math-ph/0205010), *Moments and cumulants of polynomial random variables on unitary groups, the Itzykson-Zuber integral and free probability*; [Weingarten 1978](https://doi.org/10.1063/1.523807), *Asymptotic behavior of group integrals in the limit of infinite rank*; [Matsumoto & Novak 2010](https://doi.org/10.46298/dmtcs.2879), *Unitary Matrix Integrals, Primitive Factorizations, and Jucys-Murphy Elements*; [Collins, Matsumoto & Novak 2022](https://doi.org/10.1090/noti2474), *The Weingarten Calculus*


### Haar Factorization on `U(n)` via Complex Reflections and Virtual Isometries

`PaperLib.Probability.RandomMatrix.UnitaryWeingarten.HaarFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/UnitaryWeingarten/HaarFactorization.lean) · 27 public theorems · 10 definitions · 712 lines

This module proves the Bourgade–Najnudel–Nikeghbali Haar factorization on the unitary group `unitaryGroup (Fin (n + 1)) ℂ`: under the measurable equivalence `Matrix.reflectionBlockEquiv` `(x, V) ↦ reflectionUnitary x * unitaryBlockDiagOne V` from `S^{2n+1} × U(n)` to `U(n + 1)`, the product of the uniform complex sphere measure and the normalized Haar probability measure on `U(n)` pushes forward to the normalized Haar probability measure on `U(n + 1)`.

**Main declarations**

- `ProbabilityTheory.map_reflectionBlockEquiv_uniformSphereMeasure_prod_haarProb`: `reflectionBlockEquiv` pushes `uniformSphereMeasure × haarProb U(n)` forward to `haarProb U(n + 1)`.
- `ProbabilityTheory.measurePreserving_reflectionBlockEquiv`: `MeasurePreserving` form.
- `ProbabilityTheory.integral_unitaryGroup_haarProb_eq_integral_integral`: Fubini integral splitting over `S^{2n+1}` and `U(n)`.
- `Matrix.blockEmbed`, `Matrix.virtualIsometryProd`, `Matrix.virtualIsometryProd_eq_list_prod`: top-left unitary block embedding and the iterated reflection product `R̃_n * ... * R̃_1`.
- `ProbabilityTheory.sphereProdMeasure`, `ProbabilityTheory.map_virtualIsometryProd_sphereProdMeasure`, `Matrix.virtualIsometryProd_col_eq_tail`: product sphere measure pushes forward to `haarProb U(n)`, with the last `n - k` columns determined by `R̃_n * ... * R̃_{k+1}`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for iterated complex-reflection factorizations and virtual-isometry product representations of Haar measure on U(n). (28 declarations; Bourgade, Hughes, Nikeghbali & Yor 2008; Bourgade, Nikeghbali & Rouault 2009; Neretin 2002; Diaconis & Shahshahani 1987)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Bourgade, Hughes, Nikeghbali & Yor 2008](https://doi.org/10.1215/00127094-2008-046), *The characteristic polynomial of a random unitary matrix: A probabilistic approach*; [Bourgade, Nikeghbali & Rouault 2009](https://doi.org/10.1093/imrn/rnp092), *Circular Jacobi Ensembles and Deformed Verblunsky Coefficients*; [Neretin 2002](https://doi.org/10.1215/s0012-7094-02-11423-9), *Hua-type integrals over unitary groups and over projective limits of unitary groups*; [Diaconis & Shahshahani 1987](https://doi.org/10.1017/s0269964800000255), *The Subgroup Algorithm for Generating Uniform Random Variables*


### Unitary Weingarten Calculus on `U(n)`

`PaperLib.Probability.RandomMatrix.UnitaryWeingarten.WeingartenFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/UnitaryWeingarten/WeingartenFormula.lean) · 6 public theorems · 4 definitions · 1,085 lines

This module proves the unitary Weingarten integration formula for polynomial expectations against the normalized Haar probability measure `TauCeti.haarProb (Matrix.unitaryGroup (Fin n) ℂ)` for **all** dimensions `n : ℕ` and **all** degrees `k, l : ℕ` (including high-degree moments `k > n`):

1. **Degree-mismatch vanishing (`k ≠ l`)**: translating by a scalar phase `e^{iθ} I_n ∈ U(n)` shows that `∫ U, (∏ r, U_{i_r, j_r}) (∏ s, conj (U_{i'_s, j'_s})) dU = 0`.
2. **General Weingarten formula (`k = l`)**: via Haar averaging on `(ℂⁿ)^{⊗k}`, Weyl's unitarian trick, and Schur–Weyl duality, for **any** `w : Equiv.Perm (Fin k) → ℂ` satisfying the generalized inverse equation `G_{k, n} * w * G_{k, n} = G_{k, n}`, `∫ U, (∏ r, U_{i_r, j_r}) (∏ r, conj (U_{i'_r, j'_r})) dU` equals `∑ σ, ∑ τ, (∏ r, δ(i (σ r), i' r)) * (∏ r, δ(j (τ r), j' r)) * w (τ⁻¹ * σ)`, which simplifies to `w (σ * τ⁻¹)` whenever `w` is a class function.
3. **Canonical `weingartenFun` specializations**: instantiating `w` as `Weingarten.weingartenFun (n : ℂ)` holds unconditionally for all `k, n : ℕ`, and for `k ≤ n` yields the standard Haar-expectation representations of `Wg_{k, n}`.

**Main declarations**

- `ProbabilityTheory.integral_prod_mul_conj_unitaryGroup_haarProb_eq_zero_of_ne`: vanishing of unbalanced unitary monomial expectations (`k ≠ l`).
- `ProbabilityTheory.integral_prod_mul_conj_unitaryGroup_haarProb`: general unitary Weingarten formula for any `w` satisfying `G_{k, n} * w * G_{k, n} = G_{k, n}`.
- `ProbabilityTheory.integral_prod_mul_conj_unitaryGroup_haarProb_of_isClassFun`: class-function form with `w (σ * τ⁻¹)`.
- `ProbabilityTheory.integral_prod_mul_conj_unitaryGroup_haarProb_weingartenFun`: specialization to `Weingarten.weingartenFun (n : ℂ)` for all `k, n : ℕ`.
- `ProbabilityTheory.weingartenFun_eq_integral_haarProb`, `ProbabilityTheory.weingartenFun_eq_integral_haarProb_row`: Haar expectation formulas for `Wg_{k, n}` when `k ≤ n`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for exact unitary Weingarten polynomial integration formulas over Haar-distributed matrices on U(n). (6 declarations; Collins & Śniady 2006; Collins 2002; Weingarten 1978; Collins, Matsumoto & Novak 2022)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*; [Collins 2002](https://arxiv.org/abs/math-ph/0205010), *Moments and cumulants of polynomial random variables on unitary groups, the Itzykson-Zuber integral and free probability*; [Weingarten 1978](https://doi.org/10.1063/1.523807), *Asymptotic behavior of group integrals in the limit of infinite rank*; [Collins, Matsumoto & Novak 2022](https://doi.org/10.1090/noti2474), *The Weingarten Calculus*


### Vector Dyson Identities, Cone Uniqueness, Conjugation Symmetry, and Asymptotics

`PaperLib.Probability.RandomMatrix.VarianceProfileDyson.BipartiteDyson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/VarianceProfileDyson/BipartiteDyson.lean) · 27 public theorems · 2 definitions · 728 lines

Derives the analytic, symmetry, and asymptotic properties of the canonical bipartite Dyson solution `(dysonRightEntry γ z, dysonLeftEntry γ z)` constructed in `DysonFixedPoint`:

- Vector Dyson reciprocal equations `ProbabilityTheory.dysonRightEntry_inv_eq` and `ProbabilityTheory.dysonLeftEntry_inv_eq` across `ℂ \ [0, ∞)` (`TauCeti.extNonnegReals`).
- Upper-half-plane Herglotz cone invariance (`0 < Im(T_j)`, `0 ≤ Im(z T_j)`, `0 < Im(T̃_i)`, `0 ≤ Im(z T̃_i)`) and `ℂ₊` cone uniqueness `eq_dysonEntry_of_isBipartiteDysonSol_im_pos`.
- Global conjugation symmetry `dysonRightEntry_conj`, `dysonLeftEntry_conj`, matrix adjoint symmetries, and `ℂ₋` conjugate-cone uniqueness.
- Negative-axis `(-∞, 0)` reality, strict positivity `0 < T_p^{(j)}(-λ) ≤ λ⁻¹`, uniqueness among positive real solutions, and high-regularization asymptotics `λ T_p^{(j)}(-λ) → 1`, `λ T̃_n^{(i)}(-λ) → 1` as `λ → +∞`.

**Main declarations**

- `ProbabilityTheory.dysonRightEntry_inv_eq`, `ProbabilityTheory.dysonLeftEntry_inv_eq`.
- `ProbabilityTheory.im_dysonRightEntry_pos_and_mul_nonneg`, `ProbabilityTheory.im_dysonRightEntry_pos`, `ProbabilityTheory.im_mul_dysonRightEntry_nonneg`, `ProbabilityTheory.im_dysonLeftEntry_pos`, `ProbabilityTheory.im_mul_dysonLeftEntry_nonneg`, `ProbabilityTheory.eq_dysonEntry_of_isBipartiteDysonSol_im_pos`.
- `ProbabilityTheory.dysonRightEntry_conj`, `ProbabilityTheory.dysonLeftEntry_conj`, `ProbabilityTheory.dysonRightSol_conjTranspose`, `ProbabilityTheory.dysonLeftSol_conjTranspose`, `ProbabilityTheory.im_dysonRightEntry_neg_of_im_neg`, `ProbabilityTheory.eq_dysonEntry_of_isBipartiteDysonSol_im_neg`.
- `ProbabilityTheory.dysonRightEntry_neg_ofReal_props`, `ProbabilityTheory.dysonRightEntry_neg_ofReal_im`, `ProbabilityTheory.dysonLeftEntry_neg_ofReal_im`, `ProbabilityTheory.dysonRightEntry_neg_ofReal_re_pos`, `ProbabilityTheory.dysonLeftEntry_neg_ofReal_re_pos`, `ProbabilityTheory.dysonRightEntry_neg_ofReal_re_le_inv`, `ProbabilityTheory.dysonLeftEntry_neg_ofReal_re_le_inv`, `ProbabilityTheory.eq_dysonEntry_of_isBipartiteDysonSol_neg_ofReal_pos`, `ProbabilityTheory.tendsto_mul_dysonRightEntry_neg_atTop`, `ProbabilityTheory.tendsto_mul_dysonLeftEntry_neg_atTop`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for vector Dyson identities, cone uniqueness, conjugation symmetry, and large-z asymptotics for variance-profile Gram matrices. (27 declarations; Hachem, Loubaton & Najim 2007; Ajanki, Erdős & Krüger 2019; Alt, Erdős & Krüger 2017; Couillet & Hachem 2014)

**Sources**: [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Hachem, Loubaton & Najim 2007](https://doi.org/10.1214/105051606000000925), *Deterministic equivalents for certain functionals of large random matrices*; [Ajanki, Erdős & Krüger 2019](https://doi.org/10.1090/memo/1261), *Quadratic Vector Equations on Complex Upper Half-Plane*; [Alt, Erdős & Krüger 2017](https://doi.org/10.1214/17-ejp42), *Local law for random Gram matrices*; [Couillet & Hachem 2014](https://doi.org/10.1142/s2010326314500166), *Analysis of the limiting spectral measure of large random matrices of the separable covariance type*


### Cut-Plane Geometry, Variance Profiles, and Gram Resolvent Duality

`PaperLib.Probability.RandomMatrix.VarianceProfileDyson.CutPlaneResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/VarianceProfileDyson/CutPlaneResolvent.lean) · 73 public theorems · 11 definitions · 687 lines

Flags: 2 formalization caveats

Deterministic matrix and complex-analytic foundations for Gram resolvents on the cut complex plane `ℂ \ [0, ∞)` (`TauCeti.extNonnegReals`):

- Topology and Euclidean distance geometry of `ℂ \ [0, ∞)` (`Complex.isPreconnected_extNonnegReals`, `Complex.nonnegDist`, ball stability).
- Row-sum operators `Matrix.rowSumDiag` and variance profile matrices (`Matrix.colVarDiag`, `Matrix.rowVarDiag`, `Matrix.popDiagCov`, `Matrix.varianceProfileMul`, `Matrix.varianceSqMat`).
- Feature-space and sample-space sample Gram matrices `Matrix.sampleGramRight` and `Matrix.sampleGramLeft` and their resolvents `Matrix.gramRightRes` and `Matrix.gramLeftRes`, with cut-plane spectral-norm bounds, holomorphy, derivatives `Q'(z) = Q(z)²`, push-through duality `X Q_p(z) = Q̃_n(z) X`, and exact trace duality identities.

**Main declarations**

- `Complex.isPreconnected_extNonnegReals`, `Complex.nonnegDist`, `Complex.nonnegDist_def`, `Complex.nonnegDist_pos_iff`, `Complex.nonnegDist_le_norm_ofReal_sub`, `Complex.exists_pos_forall_mem_ball_nonnegDist`.
- `Matrix.rowSumDiag`, `Matrix.colVarDiag`, `Matrix.rowVarDiag`, `Matrix.popDiagCov`, `Matrix.varianceProfileMul`, `Matrix.varianceSqMat`.
- `Matrix.sampleGramRight`, `Matrix.sampleGramLeft`, `Matrix.gramRightRes`, `Matrix.gramLeftRes`, `Matrix.PosSemidef.notMem_spectrum_of_mem_extNonnegReals`, `Matrix.PosSemidef.l2_opNorm_inv_sub_smul_one_le_of_mem_extNonnegReals`, `Matrix.hasDerivAt_gramRightRes`, `Matrix.hasDerivAt_gramRightRes_sq`, `Matrix.analyticOnNhd_gramRightRes`, `Matrix.mul_gramRightRes_eq_gramLeftRes_mul`, `Matrix.neg_mul_trace_gramLeftRes_sub_gramRightRes`, `Matrix.neg_sq_mul_trace_gramLeftRes_sq_sub_gramRightRes_sq`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for cut-plane geometry, variance-profile Hadamard ensembles, and sample-feature Gram resolvent duality. (73 declarations; Hachem, Loubaton & Najim 2007; Silverstein & Bai 1995; Bai & Silverstein 1998)

**Sources**: [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Hachem, Loubaton & Najim 2007](https://doi.org/10.1214/105051606000000925), *Deterministic equivalents for certain functionals of large random matrices*; [Silverstein & Bai 1995](https://doi.org/10.1006/jmva.1995.1051), *On the Empirical Distribution of Eigenvalues of a Class of Large Dimensional Random Matrices*; [Ajanki, Erdős & Krüger 2019](https://doi.org/10.1090/memo/1261), *Quadratic Vector Equations on Complex Upper Half-Plane*; [Marčenko & Pastur 1967](https://doi.org/10.1070/sm1967v001n04abeh001994), *Distribution of eigenvalues for some sets of random matrices*; [Bai & Silverstein 1998](https://doi.org/10.1214/aop/1022855421), *No eigenvalues outside the support of the limiting spectral distribution of large-dimensional sample covariance matrices*


### Asymptotic Diagonal Equivalence, Vitali Extension, and Empirical Stieltjes Convergence

`PaperLib.Probability.RandomMatrix.VarianceProfileDyson.DeterministicEquivalent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/VarianceProfileDyson/DeterministicEquivalent.lean) · 15 public theorems · 1 definitions · 923 lines

Establishes almost-sure deterministic equivalence for variance-profile sample Gram resolvents and their complex derivatives across the entire cut plane `ℂ \ [0, ∞)` (`TauCeti.extNonnegReals`):

- Diagonal matrix asymptotic equivalence `ProbabilityTheory.IsDiagEquiv` (`A_k ~ B_k`) over families of real deterministic matrices `(U_k)` with uniformly bounded diagonal entries, forming an equivalence relation (`refl`, `symm`, `trans`).
- Borel--Cantelli concentration (`MeasureTheory.ae_eventually_notMem`) combined with leave-one-column-out and coupled Dyson expectation bounds (`RowConcentration`, `ResolventConcentration`) along any strict-monotone Marchenko--Pastur schedule `ProbabilityTheory.IsMarchenkoPasturSchedule`: `ProbabilityTheory.isDiagEquiv_hlnDiagResolvent_of_im_pos` (`Δ[Q_p(z)] ~ R_p(z)` on `ℂ₊`) and `ProbabilityTheory.isDiagEquiv_dysonRightSol_of_mem_hlnContractDomain` (`Δ[Q_p(z)] ~ T_p(z)` on `hlnContractDomain d γMax`).
- Analytic Vitali continuation (`TauCeti.vitali_of_tendsto`) and Cauchy derivative convergence (`TendstoLocallyUniformOn.deriv`) to the entire cut plane `TauCeti.extNonnegReals`: `ProbabilityTheory.ae_tendsto_trace_gramRightRes_and_deriv`, `ProbabilityTheory.isDiagEquiv_dysonRightSol`, `ProbabilityTheory.isDiagEquiv_deriv_dysonRightSol`, and `ProbabilityTheory.isDiagEquiv_hlnDiagResolvent_dysonRightSol_of_im_pos`.
- Cut-plane spectral-measure resolvent identity `ProbabilityTheory.resolventTransform_spectralMeasure_posSemidef_real`, almost-sure Stieltjes convergence for both feature-space and companion sample-space empirical eigenvalue distributions (`ProbabilityTheory.ae_tendsto_resolventTransform_gramRightRes_sub_dysonRightSol`, `ProbabilityTheory.ae_tendsto_resolventTransform_gramLeftRes_sub_dysonLeftSol`), plus concrete zero-profile and Rademacher Marchenko--Pastur benchmarks.

**Public declarations** (extracted from source; the module docstring lists none)

`IsDiagEquiv`, `isDiagEquiv_def`, `IsDiagEquiv.refl`, `IsDiagEquiv.symm`, `IsDiagEquiv.trans`, `isDiagEquiv_hlnDiagResolvent_of_im_pos`, `isDiagEquiv_dysonRightSol_of_mem_hlnContractDomain`, `ae_tendsto_trace_gramRightRes_and_deriv`, `isDiagEquiv_dysonRightSol`, `isDiagEquiv_deriv_dysonRightSol`, `isDiagEquiv_hlnDiagResolvent_dysonRightSol_of_im_pos`, `resolventTransform_spectralMeasure_posSemidef_real`, `ae_tendsto_resolventTransform_gramRightRes_sub_dysonRightSol`, `ae_tendsto_resolventTransform_gramLeftRes_sub_dysonLeftSol`, `isDiagEquiv_zero_profile_dysonRightSol`, `rademacher_isDiagEquiv_marchenkoPastur`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for asymptotic diagonal deterministic equivalents, Vitali analytic continuation, and empirical Stieltjes convergence. (15 declarations; Hachem, Loubaton & Najim 2007; Silverstein & Bai 1995; Couillet & Hachem 2014)

**Sources**: [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hachem, Loubaton & Najim 2007](https://doi.org/10.1214/105051606000000925), *Deterministic equivalents for certain functionals of large random matrices*; [Silverstein & Bai 1995](https://doi.org/10.1006/jmva.1995.1051), *On the Empirical Distribution of Eigenvalues of a Class of Large Dimensional Random Matrices*; [Couillet & Hachem 2014](https://doi.org/10.1142/s2010326314500166), *Analysis of the limiting spectral measure of large random matrices of the separable covariance type*


### Cut-Plane Square Root, Poincaré Contraction, and Bipartite Dyson Fixed Point

`PaperLib.Probability.RandomMatrix.VarianceProfileDyson.DysonFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/VarianceProfileDyson/DysonFixedPoint.lean) · 43 public theorems · 20 definitions · 1,467 lines

Flags: 2 formalization caveats

Constructs the canonical solution `(T_p(z), T̃_n(z))` of the coupled bipartite Dyson system for a rectangular variance-profile matrix `γ : Matrix (Fin n) (Fin p) ℝ` across the cut complex plane `ℂ \ [0, ∞)` (`TauCeti.extNonnegReals`):

- The canonical upper-half-plane square root `ProbabilityTheory.dysonZeta` (`ζ(z) = i √(-z)`), satisfying `ζ(z)² = z`, `0 < Im(ζ(z)) ↔ z ∈ ℂ \ [0, ∞)`, conjugation symmetry `ζ(conj z) = -conj(ζ(z))`, holomorphy on `ℂ \ [0, ∞)`, and the cone bridge identity.
- Bipartite Dyson solution predicate `ProbabilityTheory.IsBipartiteDysonSol`.
- Existence and cone uniqueness via Poincaré hyperbolic contraction on `(Fin p → ℍ)`, yielding `ProbabilityTheory.dysonRightEntry`, `ProbabilityTheory.dysonLeftEntry`, `ProbabilityTheory.dysonRightSol`, `ProbabilityTheory.dysonLeftSol`.
- Picard iteration `ProbabilityTheory.dysonPicard`, uniform convergence on cut-plane balls, and holomorphy of `z ↦ T_p(z)` and `z ↦ T̃_n(z)` on `ℂ \ [0, ∞)`.

**Main declarations**

- `ProbabilityTheory.dysonZeta`, `ProbabilityTheory.dysonZeta_sq`, `ProbabilityTheory.dysonZeta_im_pos_iff`, `ProbabilityTheory.dysonZeta_conj`, `ProbabilityTheory.analyticOnNhd_dysonZeta`.
- `ProbabilityTheory.IsBipartiteDysonSol`, `ProbabilityTheory.dysonRightEntry`, `ProbabilityTheory.dysonLeftEntry`, `ProbabilityTheory.dysonRightSol`, `ProbabilityTheory.dysonLeftSol`.
- `ProbabilityTheory.isBipartiteDysonSol_dysonEntry`, `ProbabilityTheory.eq_dysonEntry_of_isBipartiteDysonSol_zeta`, `ProbabilityTheory.dysonPicard`, `ProbabilityTheory.tendsto_dysonPicard`, `ProbabilityTheory.analyticOnNhd_dysonRightEntry`, `ProbabilityTheory.analyticOnNhd_dysonLeftEntry`, `ProbabilityTheory.analyticOnNhd_dysonRightSol`, `ProbabilityTheory.analyticOnNhd_dysonLeftSol`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for Poincare hyperbolic metric contraction and unique analytic fixed points of bipartite Dyson equations on the cut plane. (43 declarations; Hachem, Loubaton & Najim 2007; Ajanki, Erdős & Krüger 2019; Alt, Erdős & Krüger 2017)

**Sources**: [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Hachem, Loubaton & Najim 2007](https://doi.org/10.1214/105051606000000925), *Deterministic equivalents for certain functionals of large random matrices*; [Ajanki, Erdős & Krüger 2019](https://doi.org/10.1090/memo/1261), *Quadratic Vector Equations on Complex Upper Half-Plane*; [Alt, Erdős & Krüger 2017](https://doi.org/10.1214/17-ejp42), *Local law for random Gram matrices*


### Kac--Krein Representation, Derivatives, Trace Duality, and Marchenko--Pastur Reductions

`PaperLib.Probability.RandomMatrix.VarianceProfileDyson.DysonKacKrein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/VarianceProfileDyson/DysonKacKrein.lean) · 66 public theorems · 7 definitions · 1,237 lines

Flags: 2 formalization caveats

Establishes the spectral-measure, complex-analytic, trace-duality, and Marchenko--Pastur reduction properties of the canonical bipartite Dyson solution `(dysonRightEntry γ z, dysonLeftEntry γ z)` on the cut complex plane `ℂ \ [0, ∞)` (`TauCeti.extNonnegReals`):

- Kac--Krein Stieltjes classification `TauCeti.IsKacKreinStieltjes`, nonnegative-half-line representing probability measures `ProbabilityTheory.dysonRightNNMeasure` and `ProbabilityTheory.dysonLeftNNMeasure`, real-line Borel probability measures `ProbabilityTheory.dysonRightMeasure`, `ProbabilityTheory.dysonLeftMeasure`, `ProbabilityTheory.dysonRightAvgMeasure`, and `ProbabilityTheory.dysonLeftAvgMeasure` supported on `[0, ∞)`, resolvent-transform representations across `ℂ \ [0, ∞)`, and Stieltjes uniqueness `ProbabilityTheory.eq_dysonRightMeasure_of_resolventTransform_eq`.
- Cut-plane entrywise and Euclidean operator-norm bounds `‖T_p(z)‖ ≤ nonnegDist(z)⁻¹` and `‖T̃_n(z)‖ ≤ nonnegDist(z)⁻¹`, `k`-th complex derivative integral formulas `iteratedDeriv_dysonRightEntry_eq_integral`, matrix derivatives `hasDerivAt_dysonRightSol` and `deriv_dysonRightSol_eq_diagonal`, negative-real-axis derivative positivity, and high-regularization `λ → +∞` limits including `λ² T_p^{(j)′}(-λ) → 1`.
- Exact Dyson trace dualities `(-z)(Tr[T̃_n(z)] - Tr[T_p(z)]) = n - p` and `(-z)²(Tr[T̃_n'(z)] - Tr[T_p'(z)]) = n - p`.
- Quasi-doubly-stochastic variance-profile reduction to `marchenkoPasturMeasure` and `companionMPStieltjes`, together with explicit zero-profile and all-ones witnesses.

**Main declarations**

- `ProbabilityTheory.isKacKreinStieltjes_dysonRightEntry`, `ProbabilityTheory.isKacKreinStieltjes_dysonLeftEntry`, `ProbabilityTheory.exists_representsKacKreinStieltjes_dysonRightEntry`, `ProbabilityTheory.exists_representsKacKreinStieltjes_dysonLeftEntry`, `ProbabilityTheory.dysonRightMeasure`, `ProbabilityTheory.dysonLeftMeasure`, `ProbabilityTheory.dysonRightAvgMeasure`, `ProbabilityTheory.dysonLeftAvgMeasure`, `ProbabilityTheory.dysonRightEntry_eq_resolventTransform`, `ProbabilityTheory.dysonLeftEntry_eq_resolventTransform`, `ProbabilityTheory.trace_dysonRightSol_eq_resolventTransform`, `ProbabilityTheory.trace_dysonLeftSol_eq_resolventTransform`, `ProbabilityTheory.eq_dysonRightMeasure_of_resolventTransform_eq`, `ProbabilityTheory.eq_dysonLeftMeasure_of_resolventTransform_eq`.
- `ProbabilityTheory.norm_dysonRightEntry_le`, `ProbabilityTheory.norm_dysonLeftEntry_le`, `ProbabilityTheory.l2_opNorm_dysonRightSol_le`, `ProbabilityTheory.l2_opNorm_dysonLeftSol_le`, `ProbabilityTheory.iteratedDeriv_dysonRightEntry_eq_integral`, `ProbabilityTheory.iteratedDeriv_dysonLeftEntry_eq_integral`, `ProbabilityTheory.hasDerivAt_dysonRightEntry`, `ProbabilityTheory.hasDerivAt_dysonLeftEntry`, `ProbabilityTheory.hasDerivAt_dysonRightSol`, `ProbabilityTheory.hasDerivAt_dysonLeftSol`, `ProbabilityTheory.deriv_dysonRightEntry_neg_ofReal_re_eq_integral`, `ProbabilityTheory.tendsto_sq_mul_deriv_dysonRightEntry_neg_atTop`.
- `ProbabilityTheory.neg_mul_trace_dysonLeftSol_sub_dysonRightSol`, `ProbabilityTheory.neg_sq_mul_trace_deriv_dysonLeftSol_sub`.
- `ProbabilityTheory.dysonLeftEntry_eq_companionMPStieltjes`, `ProbabilityTheory.dysonRightEntry_eq_resolventTransform_marchenkoPastur`, `ProbabilityTheory.dysonRightMeasure_eq_marchenkoPasturMeasure`, `ProbabilityTheory.dysonLeftMeasure_eq_generalizedCompanionMPMeasure`, `ProbabilityTheory.dysonRightMeasure_zero`, `ProbabilityTheory.dysonRightMeasure_ones_ne_dirac_zero`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for Kac-Krein Stieltjes measure representations, trace duality, and isotropic Marchenko-Pastur reductions for Dyson solutions. (72 declarations; Hachem, Loubaton & Najim 2007; Marčenko & Pastur 1967; Silverstein & Bai 1995; Ajanki, Erdős & Krüger 2019)

**Sources**: [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Simon 2005](https://doi.org/10.1090/coll/054.2), *Orthogonal Polynomials on the Unit Circle*; [Hachem, Loubaton & Najim 2007](https://doi.org/10.1214/105051606000000925), *Deterministic equivalents for certain functionals of large random matrices*; [Marčenko & Pastur 1967](https://doi.org/10.1070/sm1967v001n04abeh001994), *Distribution of eigenvalues for some sets of random matrices*; [Silverstein & Bai 1995](https://doi.org/10.1006/jmva.1995.1051), *On the Empirical Distribution of Eigenvalues of a Class of Large Dimensional Random Matrices*; [Ajanki, Erdős & Krüger 2019](https://doi.org/10.1090/memo/1261), *Quadratic Vector Equations on Complex Upper Half-Plane*


### Hachem--Loubaton--Najim Intermediate Diagonal Resolvent and Contraction Domain

`PaperLib.Probability.RandomMatrix.VarianceProfileDyson.HlnResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/VarianceProfileDyson/HlnResolvent.lean) · 26 public theorems · 4 definitions · 483 lines

Flags: 1 formalization caveat

Defines the Hachem--Loubaton--Najim (HLN) intermediate diagonal resolvent `R_p(z)` built from the sample-space companion resolvent `Q̃_n(z)` and column variance matrices `D̃_j`: `R_p^{(j)}(z) = -(z (1 + n⁻¹ Tr[D̃_j Q̃_n(z)]))⁻¹`.

**Main declarations**

- `ProbabilityTheory.hlnDenom`, `ProbabilityTheory.hlnDenom_ne_zero`, `ProbabilityTheory.hlnDiagResolventEntry`, `ProbabilityTheory.hlnDiagResolvent`.
- `ProbabilityTheory.z_im_le_im_hlnDenom`, `ProbabilityTheory.im_hlnDiagResolventEntry_pos`, `ProbabilityTheory.im_mul_hlnDiagResolventEntry_nonneg`, `ProbabilityTheory.norm_hlnDiagResolventEntry_le`, `ProbabilityTheory.analyticOnNhd_hlnDiagResolventEntry`, `ProbabilityTheory.analyticOnNhd_hlnDiagResolvent`.
- `ProbabilityTheory.aemeasurable_gramRightRes_apply`, `ProbabilityTheory.aemeasurable_gramLeftRes_apply`, `ProbabilityTheory.aemeasurable_hlnDiagResolventEntry`.
- `ProbabilityTheory.hlnContractDomain`, `ProbabilityTheory.isOpen_hlnContractDomain`, `ProbabilityTheory.exists_seq_hlnContractDomain_tendsto`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for Hachem-Loubaton-Najim intermediate diagonal resolvents and contraction domains for variance-profile Gram matrices. (26 declarations; Hachem, Loubaton & Najim 2007; Silverstein & Bai 1995; Couillet & Hachem 2014)

**Sources**: [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Hachem, Loubaton & Najim 2007](https://doi.org/10.1214/105051606000000925), *Deterministic equivalents for certain functionals of large random matrices*; [Silverstein & Bai 1995](https://doi.org/10.1006/jmva.1995.1051), *On the Empirical Distribution of Eigenvalues of a Class of Large Dimensional Random Matrices*; [Couillet & Hachem 2014](https://doi.org/10.1142/s2010326314500166), *Analysis of the limiting spectral measure of large random matrices of the separable covariance type*


### Leave-One-Out Approximation, Coupled Dyson Contraction, and Benchmarks

`PaperLib.Probability.RandomMatrix.VarianceProfileDyson.ResolventConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/VarianceProfileDyson/ResolventConcentration.lean) · 12 public theorems · 3 definitions · 1,126 lines

Flags: 2 formalization caveats

Non-asymptotic `O(n^{-1/2})` expectation-approximation bounds for variance-profile sample Gram resolvents `Q_p(z) = Matrix.gramRightRes X z`, companion resolvents `Q̃_n(z) = Matrix.gramLeftRes X z`, HLN diagonal resolvents `R_p(z) = hlnDiagResolvent γ X z`, and bipartite Dyson solutions `(T_p(z), T̃_n(z))` on `ℂ₊`:

- Leave-one-column-out `L¹` and expectation bounds `ProbabilityTheory.integral_norm_gramRightRes_sub_hlnDiagResolventEntry_le` and `ProbabilityTheory.norm_integral_gramRightRes_sub_hlnDiagResolventEntry_le` with dimension-free constant `ProbabilityTheory.hlnApproxConst`.
- Coupled Herglotz-cone contraction on `ProbabilityTheory.hlnContractDomain d γMax` giving `ProbabilityTheory.norm_integral_gramRightRes_sub_dysonRightEntry_le`, `ProbabilityTheory.norm_integral_gramLeftRes_sub_dysonLeftEntry_le`, `ProbabilityTheory.norm_integral_hlnDiagResolventEntry_sub_dysonRightEntry_le`, and `ProbabilityTheory.norm_integral_trace_hlnDiagResolvent_sub_dysonRightSol_le` with dimension-free `ProbabilityTheory.dysonApproxConst`.
- Concrete zero-profile (`ProbabilityTheory.gramRightRes_zero_profile_eq_dysonRightSol`) and Rademacher Marchenko--Pastur (`ProbabilityTheory.rademacher_norm_integral_hlnDiagResolvent_sub_dyson_le`) benchmarks.

**Public declarations** (extracted from source; the module docstring lists none)

`hlnApproxConst`, `hlnApproxConst_def`, `hlnApproxConst_nonneg`, `integral_norm_gramRightRes_sub_hlnDiagResolventEntry_le`, `norm_integral_gramRightRes_sub_hlnDiagResolventEntry_le`, `dysonApproxConst`, `dysonApproxConst_def`, `dysonApproxConst_nonneg`, `norm_integral_gramRightRes_sub_dysonRightEntry_le`, `norm_integral_gramLeftRes_sub_dysonLeftEntry_le`, `norm_integral_hlnDiagResolventEntry_sub_dysonRightEntry_le`, `norm_integral_trace_hlnDiagResolvent_sub_dysonRightSol_le`, `gramRightRes_zero_profile_eq_dysonRightSol`, `rademacher_norm_integral_hlnDiagResolvent_sub_dyson_le`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for leave-one-out resolvent approximations, coupled Dyson contraction estimates, and deterministic-equivalent error bounds. (12 declarations; Hachem, Loubaton & Najim 2007; Alt, Erdős & Krüger 2017; Silverstein & Bai 1995)

**Sources**: [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Hachem, Loubaton & Najim 2007](https://doi.org/10.1214/105051606000000925), *Deterministic equivalents for certain functionals of large random matrices*; [Silverstein & Bai 1995](https://doi.org/10.1006/jmva.1995.1051), *On the Empirical Distribution of Eigenvalues of a Class of Large Dimensional Random Matrices*; [Alt, Erdős & Krüger 2017](https://doi.org/10.1214/17-ejp42), *Local law for random Gram matrices*; [Ajanki, Erdős & Krüger 2019](https://doi.org/10.1090/memo/1261), *Quadratic Vector Equations on Complex Upper Half-Plane*


### Leave-One-Out Woodbury Identities and Row-Level McDiarmid Concentration

`PaperLib.Probability.RandomMatrix.VarianceProfileDyson.RowConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/VarianceProfileDyson/RowConcentration.lean) · 11 public theorems · 1 definitions · 716 lines

Woodbury resolvent diagonal identities, row-level sub-Gaussian McDiarmid exponential tails, and Efron--Stein `L²` variance bounds for variance-profile sample Gram resolvents `Q_p(z) = Matrix.gramRightRes X z`, companion resolvents `Q̃_n(z) = Matrix.gramLeftRes X z`, and HLN diagonal resolvents `R_p(z) = hlnDiagResolvent γ X z`:

- Leave-one-column-out and leave-one-row-out Woodbury diagonal identities `Matrix.gramRightRes_apply_self_eq` and `Matrix.gramLeftRes_apply_self_eq`.
- Integrability of Gram resolvent entries and weighted traces across `TauCeti.extNonnegReals`.
- Row-level McDiarmid sub-Gaussian exponential tail bounds `ProbabilityTheory.measureReal_norm_trace_gramRightRes_sub_mean_ge_le` and `ProbabilityTheory.measureReal_norm_trace_hlnDiagResolvent_sub_mean_ge_le`.
- Efron--Stein `L²` variance bounds `ProbabilityTheory.integral_norm_trace_colVarDiag_gramLeftRes_sub_mean_sq_le` and `ProbabilityTheory.integral_norm_trace_rowVarDiag_gramRightRes_sub_mean_sq_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`gramRightRes_apply_self_eq`, `gramLeftRes_apply_self_eq`, `integrable_gramRightRes_apply`, `integrable_gramLeftRes_apply`, `integrable_hlnDiagResolventEntry`, `integrable_trace_gramRightRes_mul`, `integrable_trace_hlnDiagResolvent_mul`, `measureReal_norm_trace_gramRightRes_sub_mean_ge_le`, `measureReal_norm_trace_hlnDiagResolvent_sub_mean_ge_le`, `integral_norm_trace_colVarDiag_gramLeftRes_sub_mean_sq_le`, `integral_norm_trace_rowVarDiag_gramRightRes_sub_mean_sq_le`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for rank-one Woodbury resolvent perturbations and row-level bounded-difference concentration for sample Gram resolvents. (11 declarations; Hachem, Loubaton & Najim 2007; Silverstein & Bai 1995; Bai & Silverstein 1998)

**Sources**: [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Hachem, Loubaton & Najim 2007](https://doi.org/10.1214/105051606000000925), *Deterministic equivalents for certain functionals of large random matrices*; [Silverstein & Bai 1995](https://doi.org/10.1006/jmva.1995.1051), *On the Empirical Distribution of Eigenvalues of a Class of Large Dimensional Random Matrices*; [Bai & Silverstein 1998](https://doi.org/10.1214/aop/1022855421), *No eigenvalues outside the support of the limiting spectral distribution of large-dimensional sample covariance matrices*


### Transpose Duality, Dyson Spectral Gap at Zero, and Effective Regularization Limits

`PaperLib.Probability.RandomMatrix.VarianceProfileDyson.SpectralGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/VarianceProfileDyson/SpectralGap.lean) · 74 public theorems · 15 definitions · 1,447 lines

Flags: 3 formalization caveats

Establishes transpose-rescaling duality (`dysonTransposeScale`), spectral gaps at zero for `p < n` (`exists_spectralGap_dysonRightMeasure_of_lt`) and `p > n` (`exists_spectralGap_dysonLeftMeasure_of_gt`), `λ → 0⁺` boundary limits (`dysonRightZero`, `dysonRightDerivZero`, `dysonLeftZero`, `dysonLeftDerivZero`), effective regularization (`dysonKappa`, `dysonKappaZero`, `dysonKappaDerivZero`), Dyson--Kappa identities, quasi-doubly-stochastic closed forms, and rectangular witnesses.

**Main declarations**

- `ProbabilityTheory.dysonTransposeScale`, `ProbabilityTheory.dysonRightEntry_dysonTransposeScale`, `ProbabilityTheory.dysonLeftEntry_dysonTransposeScale`, `ProbabilityTheory.dysonRightMeasure_dysonTransposeScale`, `ProbabilityTheory.dysonLeftMeasure_dysonTransposeScale`.
- `ProbabilityTheory.dysonRightEntry_neg_ofReal_re_eq_integral`, `ProbabilityTheory.dysonLeftEntry_neg_ofReal_re_eq_integral`, `ProbabilityTheory.exists_spectralGap_dysonRightMeasure_of_lt`, `ProbabilityTheory.exists_spectralGap_dysonLeftMeasure_of_gt`.
- `ProbabilityTheory.dysonRightZero`, `ProbabilityTheory.dysonRightDerivZero`, `ProbabilityTheory.dysonRightSolZero`, `ProbabilityTheory.dysonRightSolDerivZero`, `ProbabilityTheory.dysonLeftZero`, `ProbabilityTheory.dysonLeftDerivZero`, `ProbabilityTheory.dysonLeftSolZero`, `ProbabilityTheory.dysonLeftSolDerivZero`, `ProbabilityTheory.tendsto_dysonRightEntry_neg_nhdsGT_zero`, `ProbabilityTheory.tendsto_deriv_dysonRightEntry_neg_nhdsGT_zero`, `ProbabilityTheory.tendsto_dysonLeftEntry_neg_nhdsGT_zero`, `ProbabilityTheory.tendsto_deriv_dysonLeftEntry_neg_nhdsGT_zero`.
- `ProbabilityTheory.dysonKappaEntry`, `ProbabilityTheory.dysonKappa`, `ProbabilityTheory.dysonKappaZeroEntry`, `ProbabilityTheory.dysonKappaDerivZeroEntry`, `ProbabilityTheory.dysonKappaZero`, `ProbabilityTheory.dysonKappaDerivZero`, `ProbabilityTheory.hasDerivAt_dysonKappaEntry`, `ProbabilityTheory.dysonRightEntry_neg_re_eq_div_dysonKappaEntry`, `ProbabilityTheory.one_sub_mul_dysonRightEntry_neg_re_eq`, `ProbabilityTheory.sq_mul_deriv_dysonRightEntry_neg_re_eq`, `ProbabilityTheory.tendsto_dysonKappaEntry_nhdsGT_zero`, `ProbabilityTheory.tendsto_deriv_dysonKappaEntry_nhdsGT_zero`.
- `ProbabilityTheory.dysonKappaEntry_eq_inv_companionMPStieltjesReal`, `ProbabilityTheory.dysonRightZero_eq_of_quasiDoublyStochastic_lt`, `ProbabilityTheory.dysonLeftZero_eq_of_quasiDoublyStochastic_gt`, `ProbabilityTheory.dysonLeftDerivZero_eq_of_quasiDoublyStochastic_gt`, `ProbabilityTheory.dysonKappaZeroEntry_eq_of_quasiDoublyStochastic_gt`, `ProbabilityTheory.dysonKappaDerivZeroEntry_eq_of_quasiDoublyStochastic_gt`, `ProbabilityTheory.dysonRightZero_ones_two_one`, `ProbabilityTheory.dysonKappaZeroEntry_ones_one_two`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for transpose duality, Dyson spectral gaps at zero, and zero-regularization effective shrinkage limits. (74 declarations; Hachem, Loubaton & Najim 2007; Ajanki, Erdős & Krüger 2019; Couillet & Hachem 2014; Bai & Silverstein 1998)

**Sources**: [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Hachem, Loubaton & Najim 2007](https://doi.org/10.1214/105051606000000925), *Deterministic equivalents for certain functionals of large random matrices*; [Ajanki, Erdős & Krüger 2019](https://doi.org/10.1090/memo/1261), *Quadratic Vector Equations on Complex Upper Half-Plane*; [Couillet & Hachem 2014](https://doi.org/10.1142/s2010326314500166), *Analysis of the limiting spectral measure of large random matrices of the separable covariance type*; [Bai & Silverstein 1998](https://doi.org/10.1214/aop/1022855421), *No eigenvalues outside the support of the limiting spectral distribution of large-dimensional sample covariance matrices*


### Closed-Walk Trace Expansion, Gaussian Comparison, and Wigner Moment Bounds

`PaperLib.Probability.RandomMatrix.WalkTraceMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WalkTraceMoment.lean) · 8 public theorems · 12 definitions · 1,440 lines

Moment-method foundations for structured symmetric random matrices $X = b \odot g$ with independent sub-Gaussian upper-triangular entries:

1. Sub-Gaussian symmetrization, $\ell^2$ operator-norm $L^m$-integrability, and trace-power integrability.
2. Closed-walk expansion of $\mathrm{tr}((b \odot (g - g'))^{2p})$ and entrywise even-moment comparison against standard Gaussian entries $G_{ij} \sim \mathcal{N}(0, 1)$.
3. Canonical walk-shape factorization and spanning-tree peeling comparing the expected $2p$-th trace moment of a structured Gaussian matrix $b \odot G$ to a standard $M \times M$ Gaussian Wigner matrix.
4. Layer-cake integration of the operator-norm tail bound for standard Gaussian Wigner matrices, yielding explicit $2p$-th operator-norm and trace moment bounds.

**Main declarations**

- `ProbabilityTheory.hasSubgaussianMGF_sub_prod`: symmetrized difference of independent copies of a $c$-sub-Gaussian random variable is $(2 c)$-sub-Gaussian.
- `ProbabilityTheory.integrable_l2_opNorm_pow_of_subgaussian`: every integer power of the $\ell^2$ operator norm of a random matrix with sub-Gaussian entries is integrable.
- `ProbabilityTheory.integrable_trace_pow_of_subgaussian`: every integer power of a random matrix with sub-Gaussian entries has integrable trace.
- `ProbabilityTheory.symmetrization_integral_l2_opNorm`: Jensen symmetrization inequality $\mathbb{E}\|X\| \le \mathbb{E}\|X - X'\|$ for centered random matrices.
- `ProbabilityTheory.integral_trace_pow_symm_sub_le_gaussian`: closed-walk Gaussian comparison for $\mathbb{E}\,\mathrm{tr}((b \odot (g - g'))^{2p})$.
- `ProbabilityTheory.integral_trace_pow_structured_gaussian_le_wigner`: spanning-tree peeling bound reducing structured Gaussian trace moments to an $M \times M$ Wigner matrix.
- `ProbabilityTheory.integral_l2_opNorm_pow_wigner_le`: $2p$-th operator-norm moment bound for an $M \times M$ standard Gaussian Wigner matrix via layer-cake integration.
- `ProbabilityTheory.integral_trace_pow_wigner_le`: $2p$-th trace moment bound for an $M \times M$ standard Gaussian Wigner matrix.

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Bandeira & van Handel 2016](https://doi.org/10.1214/15-aop1025), *Sharp nonasymptotic bounds on the norm of random matrices with independent entries*; [Wigner 1955](https://doi.org/10.2307/1970079), *Characteristic Vectors of Bordered Matrices With Infinite Dimensions*


### Weak Wigner Words, Equivalence Classes, and Canonical Word Counting

`PaperLib.Probability.RandomMatrix.WeakWignerWords` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WeakWignerWords.lean) · 73 public theorems · 27 definitions · 1,464 lines

Combinatorial theory of closed weak Wigner words `w : Fin (N + 1) → α` (possibly with self-loops) and the Anderson–Zeitouni canonical word counting upper bound.

**Main declarations**

- `ProbabilityTheory.wordEdge`, `ProbabilityTheory.wordEdgeMult`, `ProbabilityTheory.wordSupport`, `ProbabilityTheory.wignerWordWeight`, `ProbabilityTheory.IsClosedWord`, `ProbabilityTheory.IsWeakWignerWord`: undirected edges, multiplicities, support, distinct-letter weight (`wignerWordWeight` avoids collision with `ProbabilityTheory.wordWeight`), and weak Wigner words (every edge traversed at least twice, allowing self-loops).
- `ProbabilityTheory.WeakWignerRel`, `ProbabilityTheory.weakWignerSetoid`, `ProbabilityTheory.firstAppear`, `ProbabilityTheory.IsCanonicalWeakWignerWord`, `ProbabilityTheory.canonicalWeakWignerWord`, `ProbabilityTheory.IsBipartiteRel`, `ProbabilityTheory.isBipartiteRel_iff_weakWignerRel`: word equivalence, unique canonical representatives, and bipartite word equivalence on `L ⊕ R`.
- `ProbabilityTheory.card_canonicalWeakWignerWord_le`, `ProbabilityTheory.card_canonicalWeakWignerWord_four_mul_le`, `ProbabilityTheory.card_weakWigner_classes_le`: Anderson–Zeitouni bound `2 ^ N * N ^ (3 * (N - 2 * W + 2))`, `N = 4 * p` specialization, and self-loop witnesses.

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Guionnet 2009](https://doi.org/10.1007/978-3-540-69897-5), *Large Random Matrices: Lectures on Macroscopic Asymptotics*; [Anderson & Zeitouni 2005](https://doi.org/10.1007/s00440-004-0422-3), *A CLT for a band matrix model*; [Wigner 1955](https://doi.org/10.2307/1970079), *Characteristic Vectors of Bordered Matrices With Infinite Dimensions*; [Wigner 1958](https://doi.org/10.2307/1970008), *On the Distribution of the Roots of Certain Symmetric Matrices*


### Wigner Semicircle Exterior Tails, Bulk Eigenvalue Rigidity, and GUE/GOE Invariance

`PaperLib.Probability.RandomMatrix.WignerSemicircleRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WignerSemicircleRigidity.lean) · 31 public theorems · 10 definitions · 1,054 lines

Building on `PaperLib.Probability.RandomMatrix.WignerSemicircleRigidityCore1`, this module formalizes three core components of random matrix theory for `m × m` GUE (complex Hermitian) and GOE (real symmetric) ensembles under standard Lean axioms:

1. **Exterior spectral exclusion and extreme eigenvalue tail bounds**: The deterministic Stieltjes exterior spectral exclusion criterion `no_eigenvalue_in_interval_of_im_empiricalStieltjes_lt` and sub-Gaussian exponential exterior tail bounds for the largest, smallest, and maximum-modulus eigenvalues (`maxEigenvalue_exterior_tail_bound`, `extreme_eigenvalues_exterior_tail_bound`).
2. **Semicircle CDF, bulk eigenvalue rigidity, and Bernstein counting bounds**: The eigenvalue counting function `eigCount`, empirical and semicircle CDFs (`empCDF`, `semicircleCDF`), continuity/monotonicity/support/bulk growth bounds for `semicircleCDF`, deterministic and probabilistic bulk eigenvalue rigidity (`bulk_eigenvalue_rigidity_deterministic`, `bulk_eigenvalue_rigidity_prob_bound`), and Bernstein-type sub-gamma counting bounds (`bernstein_subgamma_tail_bound`, `eigCount_bernstein_tail_bound`).
3. **Haar/unitary invariance and the Killing form of `su(m)`**: Unitary and orthogonal invariance of GUE/GOE densities, uniqueness of left-invariant probability measures on `U(m)` as normalized Haar measure, the real Lie algebras `u(m)` and `su(m)`, explicit evaluation of the Killing form `B(X, Y) = 2 m Re Tr(X Y)`, negative definiteness, and `Ad`-invariance under `U(m)`.

**Public declarations** (extracted from source; the module docstring lists none)

`extreme_eigenvalues_exterior_tail_bound`, `eigCount`, `empCDF`, `semicircleCDF`, `eigCount_bernstein_tail_bound`, `bulk_eigenvalue_rigidity_prob_bound`, `IsUnitaryInvariant`, `IsOrthogonalInvariant`, `gueDensityWeight`, `goeDensityWeight`, `leftInvariant_probMeasure_eq_haarMeasure_unitaryGroup`, `skewHermitianLieAlgebra`, `specialUnitaryLieAlgebra`, `conjUnitaryLie`, `killingForm_specialUnitaryLieAlgebra_apply`, `killingForm_specialUnitaryLieAlgebra_self_neg`

**Literature-linked results**

- *theorem, close match* — Exterior spectral exclusion, extreme eigenvalue tail bounds, semicircle CDF bulk rigidity transfer, unitary/orthogonal invariance of GUE/GOE densities, Haar uniqueness on U(m), and su(m) Killing form. (14 declarations; Anderson, Guionnet & Zeitouni 2009)
- *theorem, close match* — Bernstein-type sub-gamma tail inequality and two-sided eigenvalue counting concentration bound. (2 declarations; Boucheron, Lugosi & Massart 2013)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


### Wigner Semicircle Density, Stieltjes Transform Concentration, and Extreme Eigenvalues

`PaperLib.Probability.RandomMatrix.WignerSemicircleRigidityCore1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WignerSemicircleRigidityCore1.lean) · 34 public theorems · 6 definitions · 1,311 lines

This core module formalizes foundational structures and theorems in random matrix theory:

1. **Hermite polynomial orthogonality and the Wigner semicircle density**: Probabilists' Hermite polynomials `Polynomial.hermite`, their derivative identity, three-term recurrence, Gaussian integration by parts, and orthogonality in `L²(gaussianReal 0 1)`; the Wigner semicircle density, its continuity, integrability, normalization, low-order moments, and the semicircle Stieltjes transform quadratic equation.
2. **Stieltjes transform variance and concentration bounds**: The empirical Stieltjes transform of an `m`-point spectrum, its upper-half-plane bounds and spectral Lipschitz stability, variance-based Chebyshev concentration, sub-Gaussian exponential concentration, and local-law bias-plus-fluctuation transfer.
3. **Extreme eigenvalue functionals**: Definitions and basic order bounds for `maxEigenvalue`, `minEigenvalue`, and `spectralRadius` of nonempty finite real spectra.

**Public declarations** (extracted from source; the module docstring lists none)

`hermite_orthogonal_gaussianReal`, `wignerSemicircleDensity`, `integral_wignerSemicircleDensity`, `semicircleStieltjes`, `semicircleStieltjes_quadratic`, `empiricalStieltjes`, `empiricalStieltjes_subgaussian_concentration`, `maxEigenvalue`, `minEigenvalue`, `spectralRadius`

**Literature-linked results**

- *theorem, close match* — Semicircle Stieltjes quadratic identity, empirical Stieltjes concentration, and local-law transfer bounds. (5 declarations; Anderson, Guionnet & Zeitouni 2009)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*


### Adaptive Orthonormal Query Decomposition of Real Wishart Matrices

`PaperLib.Probability.RandomMatrix.WishartAdaptiveQuery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WishartAdaptiveQuery.lean) · 26 public theorems · 9 definitions · 1,476 lines

Adaptive Wishart query decomposition (`W = G * Gᵀ` with `G ~ stdGaussianMatrix n n`) for adaptively chosen orthonormal queries `q₀, …, q_{m-1} ∈ ℝⁿ` (`m ≤ n`), establishing the exact rank-`m` Schur-complement update `wishartQueryDelta` plus an independent residual Wishart block `V * (Ĝ * Ĝᵀ) * Vᵀ` on the Householder orthogonal complement frame `V = wishartComplementFrame`:

1. **Adaptive orthonormal query scheme**: `adaptiveOrthonormalQueryHist`, `adaptiveOrthonormalQ`, and `adaptiveOrthonormalR` recursively produce the `n × m` query and response matrices `Q(A)` and `R(A) = A * Q(A)`.
2. **Canonical complement frame and Schur-complement delta**: `wishartComplementFrame` wraps `Matrix.householderComplement`, and `wishartQueryDelta Q R = R * (Qᵀ * R)⁻¹ * Rᵀ` depends measurably on `(Q, R)` alone.
3. **Deterministic, general-law, and randomized decomposition theorems**: `wishart_adaptive_query_decomp`, `wishart_adaptive_query_decomp_of_hasLaw`, and `wishart_adaptive_query_decomp_randomized`, together with a concrete `n = 2, m = 1` witness (`exists_wishart_adaptive_query_decomp_fin_two_witness`) and a zero-query boundary counterexample (`exists_wishart_adaptive_query_counterexample_zero_query`).

**Main declarations**

- `ProbabilityTheory.adaptiveOrthonormalQueryHist`, `ProbabilityTheory.adaptiveOrthonormalQ`, `ProbabilityTheory.adaptiveOrthonormalR`, `ProbabilityTheory.wishartComplementFrame`, `ProbabilityTheory.wishartQueryDelta`, `ProbabilityTheory.wishartAdaptiveResidual`.
- `ProbabilityTheory.wishart_adaptive_query_decomp`, `ProbabilityTheory.wishart_adaptive_query_decomp_of_hasLaw`, `ProbabilityTheory.wishart_adaptive_query_decomp_randomized`.
- `ProbabilityTheory.exists_wishart_adaptive_query_decomp_fin_two_witness`, `ProbabilityTheory.exists_wishart_adaptive_query_counterexample_zero_query`.

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Wishart 1928](https://doi.org/10.1093/biomet/20a.1-2.32), *The generalised product moment distribution in samples from a normal multivariate population*; [Edelman 1988](https://doi.org/10.1137/0609045), *Eigenvalues and Condition Numbers of Random Matrices*; [Letac & Massam 2004](https://doi.org/10.1111/j.1467-9469.2004.01-043.x), *All Invariant Moments of the Wishart Distribution*


### Wishart-to-GOE Total Variation CLT (`n ≫ d³`), Quantitative KL Bound, and Sharpness

`PaperLib.Probability.RandomMatrix.WishartClt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WishartClt.lean) · 7 public theorems · 6 definitions · 1,223 lines

This module proves the high-dimensional Wishart-to-GOE total-variation central limit theorem of Bubeck, Ding, Eldan, and Rácz (2016, Theorem 1) and Jiang and Li (2015, Theorem 1) unconditionally under standard Lean axioms for the centered `√n`-rescaled Gaussian Wishart law `PaperLib.ProbabilityTheory.rescaledWishartLaw n d` against `PaperLib.ProbabilityTheory.unscaledGoeLaw d` when `d ^ 3 / n → 0` (`n ≫ d³`), via an explicit quantitative Kullback–Leibler divergence bound `KL ≤ 19 * d ^ 3 / n` (for `1 ≤ d` and `2 * d + 2 ≤ n`) and Pinsker's inequality, together with filter-eventual, diverging-sample, and `d = 1` corollaries and sharpness theorems at `n = 0` and `(n = 1, d = 2)`.

**Main results**

- `PaperLib.ProbabilityTheory.probTvDist_rescaledWishartLaw_unscaledGoeLaw_le`: quantitative bound `probTvDist (rescaledWishartLaw n d) (unscaledGoeLaw d) ≤ √(19 * d ^ 3 / (2 * n))` for `1 ≤ d` and `2 * d + 2 ≤ n`.
- `PaperLib.ProbabilityTheory.bder_wishart_to_goe_tv_clt`: unconditional proof that `probTvDist (rescaledWishartLaw (n m) (d m)) (unscaledGoeLaw (d m)) → 0` whenever `1 ≤ d m`, `1 ≤ n m`, and `((d m : ℝ) ^ 3) / (n m : ℝ) → 0`.
- `PaperLib.ProbabilityTheory.wishart_to_goe_tv_clt_eventually`, `PaperLib.ProbabilityTheory.wishart_to_goe_tv_clt_of_tendsto_samples`: variants relaxing `1 ≤ d m`, `1 ≤ n m` to `Filter.atTop`-eventual conditions.
- `PaperLib.ProbabilityTheory.probTvDist_rescaledWishartLaw_unscaledGoeLaw_fin_one_tendsto`: `probTvDist (rescaledWishartLaw n 1) (unscaledGoeLaw 1) → 0` as `n → ∞`.
- `PaperLib.ProbabilityTheory.not_bder_wishart_to_goe_zero_samples`: refutation showing `1 ≤ n m` cannot be omitted in `bder_wishart_to_goe_tv_clt`.
- `PaperLib.ProbabilityTheory.probTvDist_rescaledWishartLaw_unscaledGoeLaw_one_two`: rank-deficiency separation `probTvDist (rescaledWishartLaw 1 2) (unscaledGoeLaw 2) = 1`.

**Sources**: [Bubeck, Ding, Eldan & Rácz 2016](https://doi.org/10.1002/rsa.20633), *Testing for high‐dimensional geometry in random graphs*


### Extreme-Eigenvalue Tail Bounds for Standard Real Wishart Matrices

`PaperLib.Probability.RandomMatrix.WishartExtremeEigenvalues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WishartExtremeEigenvalues.lean) · 21 public theorems · 3 definitions · 1,187 lines

Flags: 1 formalization caveat

Under standard Lean axioms, sharp non-asymptotic upper- and lower-tail bounds for the smallest, largest, and intermediate ascending eigenvalues of standard real nonsingular Wishart matrices (`TauCeti.Probability.nonsingularWishartMeasure (d : ℝ) 1`), together with scaling-congruence and `wishartMaxEigenvalue` API:

1. **`wishartMaxEigenvalue` and scaling API**: defines `ProbabilityTheory.wishartMaxEigenvalue` via Mathlib's decreasing spectral enumeration `Matrix.IsHermitian.eigenvalues₀` at index `0` in positive dimension (and `0` in dimension `0`), proves continuity, Borel measurability, Rayleigh-quotient characterization, identification with the Euclidean operator norm on positive semidefinite matrices, and positive-scalar homogeneity of both `wishartMaxEigenvalue` and `TauCeti.Probability.wishartMinEigenvalue`.
2. **Edelman smallest-eigenvalue upper and lower tails**: for all `d ≥ 1`,
- `P(λ_min(W) ≤ x / d) ≤ e √x` for all `x ≥ 0` (`measureReal_wishartMinEigenvalue_le_nonsingularWishartMeasure_le`);
- `(1 / 8) √x ≤ P(λ_min(W) < x / d)` for `0 < x ≤ 1` and `(1 / 8) √x ≤ P(λ_min(W) ≤ x / d)` for `0 ≤ x ≤ 1` (`le_measureReal_wishartMinEigenvalue_lt_nonsingularWishartMeasure`, `le_measureReal_wishartMinEigenvalue_le_nonsingularWishartMeasure`), proved from the exact Householder–stereographic marginal formula via a Bernoulli determinant lower bound and the `m`-dimensional Wishart inverse-trace expectation.
3. **Vershynin largest-eigenvalue upper tail**: for all `d ≥ 1` and all `t : ℝ`, `P(λ_max(W) ≥ 9 d (1 + t)) ≤ 2 exp(-d t)` (`measureReal_wishartMaxEigenvalue_ge_nonsingularWishartMeasure_le`).
4. **Cauchy-interlacing intermediate-eigenvalue lower tail**: for all `d ≥ 1`, `j : Fin d`, and `α > 0`, `P(λ_{j↑}(W) < α² (j + 1)² / d) ≤ (e α) ^ (j + 1)` (`measureReal_eigenvaluesInc_lt_nonsingularWishartMeasure_le`), obtained by marginalizing onto a principal `(d - j) × (d - j)` submatrix and applying Cauchy interlacing.
5. **Scale congruence and `d = 1` witness**: pushing `nonsingularWishartMeasure n 1` forward by `c • ·` (`c > 0`) gives `nonsingularWishartMeasure n (c • 1)` (`map_smul_nonsingularWishartMeasure`), and `exists_wishartExtremeEigenvalues_witness_finOne` verifies joint non-vacuity at `d = 1`, `x = 1 / 4`, `t = 1`.

**Main declarations**

- `ProbabilityTheory.wishartMaxEigenvalue`, `ProbabilityTheory.wishartMaxEigenvalue_zero`, `ProbabilityTheory.wishartMaxEigenvalue_succ`, `ProbabilityTheory.wishartMaxEigenvalue_finOne`, `ProbabilityTheory.continuous_wishartMaxEigenvalue`, `ProbabilityTheory.measurable_wishartMaxEigenvalue`, `ProbabilityTheory.eigenvalues₀_le_wishartMaxEigenvalue`, `ProbabilityTheory.eigenvaluesInc_le_wishartMaxEigenvalue`, `ProbabilityTheory.wishartMinEigenvalue_le_wishartMaxEigenvalue`, `ProbabilityTheory.dotProduct_mulVec_le_wishartMaxEigenvalue`, `ProbabilityTheory.wishartMaxEigenvalue_le_iff`, `ProbabilityTheory.wishartMaxEigenvalue_posSemidef_eq_opNorm`, `ProbabilityTheory.wishartMaxEigenvalue_smul`, `ProbabilityTheory.wishartMinEigenvalue_smul`.
- `ProbabilityTheory.measureReal_wishartMinEigenvalue_le_nonsingularWishartMeasure_le`, `ProbabilityTheory.le_measureReal_wishartMinEigenvalue_lt_nonsingularWishartMeasure`, `ProbabilityTheory.le_measureReal_wishartMinEigenvalue_le_nonsingularWishartMeasure`.
- `ProbabilityTheory.measureReal_wishartMaxEigenvalue_ge_nonsingularWishartMeasure_le`.
- `ProbabilityTheory.measureReal_eigenvaluesInc_lt_nonsingularWishartMeasure_le`.
- `ProbabilityTheory.map_smul_nonsingularWishartMeasure`, `ProbabilityTheory.nonsingularWishartMeasure_smul_one`, `ProbabilityTheory.exists_wishartExtremeEigenvalues_witness_finOne`.

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Edelman 1988](https://doi.org/10.1137/0609045), *Eigenvalues and Condition Numbers of Random Matrices*; [Davidson & Szarek 2001](https://doi.org/10.1016/s1874-5849(01)80010-3), *Local Operator Theory, Random Matrices and Banach Spaces*


### Householder–Stereographic Chart for the Smallest Eigenvalue of a Wishart Matrix

`PaperLib.Probability.RandomMatrix.WishartHouseholderChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WishartHouseholderChart.lean) · 11 public theorems · 10 definitions · 1,482 lines

Flags: 1 formalization caveat

Under standard Lean axioms, smallest-eigenvalue API and single-chart Householder–stereographic change of variables for standard real nonsingular Wishart matrices (`TauCeti.Probability.nonsingularWishartMeasure`).

**Main declarations**

- `TauCeti.Probability.wishartMinEigenvalue`: smallest real eigenvalue of a symmetric matrix on `Fin k` (defined as `0` for `k = 0`).
- `TauCeti.Probability.le_wishartMinEigenvalue_iff`: Rayleigh-quotient variational characterization of `wishartMinEigenvalue`.
- `TauCeti.Probability.lintegral_minEigenvalue_nonsingularWishartMeasure_eq`: exact Householder marginal formula for $\int g(\lambda_{\min}(W))\,d\mathrm{Wishart}_{m+1}(m + 1 + p, I)$.

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Edelman 1988](https://doi.org/10.1137/0609045), *Eigenvalues and Condition Numbers of Random Matrices*; [Wishart 1928](https://doi.org/10.1093/biomet/20a.1-2.32), *The generalised product moment distribution in samples from a normal multivariate population*


### Inverse-Wishart Trace Moments and Frobenius Tail Bounds

`PaperLib.Probability.RandomMatrix.WishartInverseTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WishartInverseTrace.lean) · 3 public theorems · 2 definitions · 334 lines

Under standard Lean axioms, inverse-trace expectation, $(p/2)$-th moment bound, and Markov Frobenius tail bound for standard real nonsingular Wishart matrices (`TauCeti.Probability.nonsingularWishartMeasure (k + p) 1`).

**Main declarations**

- `TauCeti.Probability.integral_trace_inv_nonsingularWishartMeasure_one`: exact expected inverse trace $\mathbb{E}[\mathrm{tr}(W^{-1})] = k / (p - 1)$ for $p \ge 2$.
- `TauCeti.Probability.lintegral_trace_inv_rpow_nonsingularWishartMeasure_le`: $(p/2)$-th moment upper bound on $\mathrm{tr}(W^{-1})$ for $k \ge 1$, $p \ge 4$.
- `TauCeti.Probability.measureReal_sqrt_trace_inv_gt_nonsingularWishartMeasure`: $p$-th moment inverse-Frobenius tail bound for $k \ge 1$, $p \ge 4$, $t > 0$.

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Letac & Massam 2004](https://doi.org/10.1111/j.1467-9469.2004.01-043.x), *All Invariant Moments of the Wishart Distribution*; [Edelman 1988](https://doi.org/10.1137/0609045), *Eigenvalues and Condition Numbers of Random Matrices*


### Householder Chart for the Smallest Two Wishart Eigenvalues

`PaperLib.Probability.RandomMatrix.WishartJointChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WishartJointChart.lean) · 7 public theorems · 10 definitions · 1,390 lines

Flags: 1 formalization caveat

Under standard Lean axioms, this module defines the second-smallest eigenvalue of a real symmetric matrix and extends the single-chart Householder–stereographic change of variables to the joint law of the two smallest eigenvalues of a standard real nonsingular Wishart matrix (`TauCeti.Probability.nonsingularWishartMeasure`).

**Main declarations**

- `ProbabilityTheory.wishartSecondMinEigenvalue`: second-smallest real eigenvalue of a symmetric matrix on `Fin k` (defined as `0` for `k < 2`).
- `ProbabilityTheory.wishartSecondMinEigenvalue_add_two`: definitional unfolding in dimension `m + 2`.
- `ProbabilityTheory.wishartSecondMinEigenvalue_zero`, `ProbabilityTheory.wishartSecondMinEigenvalue_one`: vanishing in dimensions `0` and `1`.
- `ProbabilityTheory.continuous_wishartSecondMinEigenvalue`, `ProbabilityTheory.measurable_wishartSecondMinEigenvalue`: continuity and Borel measurability.
- `ProbabilityTheory.wishartMinEigenvalue_le_wishartSecondMinEigenvalue`: ordering between the smallest and second-smallest eigenvalues in dimension `k ≥ 2`.
- `ProbabilityTheory.lintegral_minTwoEigenvalues_nonsingularWishartMeasure_eq`: exact Householder pullback formula for $\int g(\lambda_{\min}(W), \lambda_2(W))\,d\mathrm{Wishart}_{m+2}(m+2+p,I)$.

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Edelman 1988](https://doi.org/10.1137/0609045), *Eigenvalues and Condition Numbers of Random Matrices*; [Wishart 1928](https://doi.org/10.1093/biomet/20a.1-2.32), *The generalised product moment distribution in samples from a normal multivariate population*


### Wishart Trace-of-Square Identity and Operator-Norm Second-Moment Bounds

`PaperLib.Probability.RandomMatrix.WishartMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WishartMoments.lean) · 7 public theorems · 0 definitions · 365 lines

Under standard Lean axioms, exact second-moment trace identity $\mathbb{E}[\mathrm{tr}(W^2)] = \nu\,\mathrm{tr}(S)^2 + \nu(\nu + 1)\,\mathrm{tr}(S^2)$ (Letac–Massam 2004 / Muirhead) and Euclidean operator-norm first and second moment bounds for nonsingular Wishart and inverse-Wishart random matrices.

**Main declarations**

- `ProbabilityTheory.integral_trace_sq_nonsingularWishartMeasure`: exact identity $\mathbb{E}[\mathrm{tr}(W^2)] = n\,\mathrm{tr}(S)^2 + n(n+1)\,\mathrm{tr}(S^2)$ for $W \sim \mathcal{W}_p(n, S)$ ($S > 0$, $n > p - 1$).
- `ProbabilityTheory.integrable_l2_opNorm_nonsingularWishartMeasure`, `ProbabilityTheory.integral_l2_opNorm_nonsingularWishartMeasure_le`: $\mathbb{E}[\|W\|_2] \le n\,\mathrm{tr}(S)$.
- `ProbabilityTheory.integrable_l2_opNorm_sq_nonsingularWishartMeasure`, `ProbabilityTheory.integral_l2_opNorm_sq_nonsingularWishartMeasure_le`: $\mathbb{E}[\|W\|_2^2] \le n(n + 2)\,\mathrm{tr}(S)^2$.
- `ProbabilityTheory.integral_l2_opNorm_inv_inverseWishartMeasure_le`, `ProbabilityTheory.integral_l2_opNorm_inv_sq_inverseWishartMeasure_le`: inverse-Wishart specializations for $\Sigma^{-1}$ under $\Sigma \sim \mathcal{W}_p^{-1}(n, S)$.

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Letac & Massam 2004](https://doi.org/10.1111/j.1467-9469.2004.01-043.x), *All Invariant Moments of the Wishart Distribution*; [Wishart 1928](https://doi.org/10.1093/biomet/20a.1-2.32), *The generalised product moment distribution in samples from a normal multivariate population*


### Schur-Complement Rank-One Updates and Householder Residual Reductions

`PaperLib.Probability.RandomMatrix.WishartSchurComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WishartSchurComplement.lean) · 11 public theorems · 1 definitions · 524 lines

Deterministic matrix algebra underlying sequential orthonormal query updates on real Wishart and symmetric positive-definite matrices (`namespace Matrix`):

1. **Column appending (`Matrix.snocCol`)**: appending a unit vector orthogonal to existing columns preserves `IsUnitaryCols`.
2. **Schur-complement positivity and rank-one update**: for symmetric positive-definite `A` and orthonormal `snocCol Q q`, `Qᵀ * A * Q` is positive definite, the scalar Schur complement `q ⬝ᵥ ((A - R * M⁻¹ * Rᵀ) *ᵥ q)` is strictly positive, and `R' * (Q'ᵀ * R')⁻¹ * R'ᵀ` updates by adding `(q ⬝ᵥ s)⁻¹ • vecMulVec s s`.
3. **Householder rank-one residual identity (`Matrix.orthComplement_rankOne_sub_eq`)**: rotating a square matrix `G` into the frame `[u | V'u]` and projecting away the rank-one direction `(G * Gᵀ) *ᵥ u` produces `V'u * (G' * G'ᵀ) * V'uᵀ` via the Householder complement `V'h` of row `0` of `U'ᵀ * G`.

**Main declarations**

- `Matrix.snocCol`, `Matrix.snocCol_def`, `Matrix.snocCol_apply_castSucc`, `Matrix.snocCol_apply_last`, `Matrix.mul_snocCol`, `Matrix.isUnitaryCols_snocCol`.
- `Matrix.posDef_transpose_mul_mul_of_isUnitaryCols`, `Matrix.schurComplement_snocCol_pos_of_posDef`, `Matrix.mul_inv_transpose_mul_snocCol`.
- `Matrix.vecMulVec_mulVec_both`, `Matrix.dotProduct_mul_transpose_mulVec_orth_eq`, `Matrix.orthComplement_rankOne_sub_eq`.

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Wishart 1928](https://doi.org/10.1093/biomet/20a.1-2.32), *The generalised product moment distribution in samples from a normal multivariate population*; [Edelman 1988](https://doi.org/10.1137/0609045), *Eigenvalues and Condition Numbers of Random Matrices*; [Letac & Massam 2004](https://doi.org/10.1111/j.1467-9469.2004.01-043.x), *All Invariant Moments of the Wishart Distribution*


### Second-Smallest Eigenvalue Tail Bound for a Standard Real Wishart Matrix

`PaperLib.Probability.RandomMatrix.WishartSecondEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WishartSecondEigenvalue.lean) · 2 public theorems · 2 definitions · 419 lines

Under standard Lean axioms, this module builds on the joint Householder–stereographic pullback in `PaperLib.Probability.RandomMatrix.WishartJointChart` to prove the sharp quartic hard-edge tail bound $\mathbb{P}(\lambda_2(W) \le r^2) \le \frac{s(s - 1)}{12} r^4$ for square standard real nonsingular Wishart matrices (`TauCeti.Probability.nonsingularWishartMeasure`), together with a non-degenerate two-dimensional witness.

**Main declarations**

- `ProbabilityTheory.measureReal_secondMinEigenvalue_le_nonsingularWishartMeasure_le`: sharp quartic tail bound for the second-smallest eigenvalue of a square standard Wishart matrix.
- `ProbabilityTheory.wishartSecondMinEigenvalue_witness_finTwo`: non-degenerate two-dimensional diagonal witness and concrete tail-bound checks.

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Edelman 1988](https://doi.org/10.1137/0609045), *Eigenvalues and Condition Numbers of Random Matrices*; [Wishart 1928](https://doi.org/10.1093/biomet/20a.1-2.32), *The generalised product moment distribution in samples from a normal multivariate population*


### Non-Asymptotic Entrywise and Sparse Operator-Norm Tails for Wishart Matrices

`PaperLib.Probability.RandomMatrix.WishartSparseTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WishartSparseTail.lean) · 22 public theorems · 0 definitions · 892 lines

Non-asymptotic entrywise deviation and sparse $k$-restricted Euclidean operator-norm upper-tail bounds for the normalized Wishart Gram matrix $n^{-1} G^\top G$ ($G \sim \mathrm{stdGaussianMatrix}(n, d)$) under standard Lean axioms: entrywise deviation via Laurent–Massart and polarization, submatrix spectral-norm concentration via Gaussian expectation and Gaussian LSI, sparse $k$-operator norm union bounds, high-probability sample-complexity theorems, `HasLaw` wrappers, and concrete witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`natChoose_le_exp_mul_div_pow`, `measureReal_wishartGram_diag_gt_le`, `measureReal_wishartGram_offDiag_gt_le`, `measureReal_wishartGram_entry_gt_le`, `measureReal_wishartGram_entrywise_gt_le`, `integral_spectralNorm_stdGaussianMatrix_le`, `measureReal_spectralNorm_stdGaussianMatrix_ge_le`, `measureReal_spectralNorm_stdGaussianMatrix_gt_le`, `spectralNorm_submatrix_wishartGram`, `measureReal_wishartGram_submatrix_gt_le`, `measureReal_wishartGram_sparseOpNorm_gt_le`, `exists_const_wishartGram_single_entry_high_prob`, `exists_const_wishartGram_entrywise_high_prob`, `exists_const_wishartGram_submatrix_high_prob`, `exists_const_wishartGram_sparseOpNorm_high_prob`, `exists_const_wishartGram_entrywise_and_sparseOpNorm_high_prob`, `HasLaw.measureReal_wishartGram_entrywise_gt_le`, `HasLaw.measureReal_wishartGram_sparseOpNorm_gt_le`, `HasLaw.exists_const_wishartGram_entrywise_and_sparseOpNorm_high_prob`, `wishartGram_entrywise_witness_fin_one`, `wishartGram_sparseOpNorm_witness_fin_two`, `wishartGram_high_prob_witness_fin_two`

**Sources**: [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Laurent & Massart 2000](https://doi.org/10.1214/aos/1015957395), *Adaptive estimation of a quadratic functional by model selection*; [Davidson & Szarek 2001](https://doi.org/10.1016/s1874-5849(01)80010-3), *Local Operator Theory, Random Matrices and Banach Spaces*


### Smallest-Eigenvalue Tails and Inverse Moments of Standard Wishart Matrices

`PaperLib.Probability.RandomMatrix.WishartSpectralTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/WishartSpectralTail.lean) · 7 public theorems · 2 definitions · 1,360 lines

Under standard Lean axioms, smallest-eigenvalue lower-tail bounds and sharp inverse smallest-eigenvalue moment bounds for standard real nonsingular Wishart matrices (`TauCeti.Probability.nonsingularWishartMeasure (k + p) 1`), building on `PaperLib.Probability.RandomMatrix.WishartHouseholderChart` and `PaperLib.Probability.RandomMatrix.WishartInverseTrace`.

**Main declarations**

- `TauCeti.Probability.measureReal_minEigenvalue_lt_nonsingularWishartMeasure_le_pow` and `TauCeti.Probability.measureReal_minEigenvalue_lt_nonsingularWishartMeasure`: Chen–Dongarra smallest-eigenvalue lower-tail bounds for all $k \ge 1$, $p : \mathbb{N}$.
- `TauCeti.Probability.integrable_inv_minEigenvalue_nonsingularWishartMeasure` and `TauCeti.Probability.integral_inv_minEigenvalue_nonsingularWishartMeasure_le`: AM–GM + Stirling upper bound on $\mathbb{E}[\lambda_{\min}(W)^{-1}]$ for all $k \ge 1$, $p \ge 2$.
- `TauCeti.Probability.integral_inv_minEigenvalue_nonsingularWishartMeasure_le_damped`: AM–GM + $\chi^2_{p+3}$ MGF damped upper bound with factor $17 / 20$ for $k > 2 p$ and $p \ge 30$.
- `TauCeti.Probability.integral_inv_minEigenvalue_nonsingularWishartMeasure_le_universal`: universal upper bound $\mathbb{E}[\lambda_{\min}(W)^{-1}] \le (17 / 20) e^2 (k + p) / p^2$ for all $k \ge 1$, $p \ge 2$.
- `TauCeti.Probability.wishartSpectralTail_witness_finOne`: non-vacuity witness at $k = 1$.

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Edelman 1988](https://doi.org/10.1137/0609045), *Eigenvalues and Condition Numbers of Random Matrices*; [Davidson & Szarek 2001](https://doi.org/10.1016/s1874-5849(01)80010-3), *Local Operator Theory, Random Matrices and Banach Spaces*


