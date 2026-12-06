# Multicomplex

Area `PaperLib.Algebra.Multicomplex` of DeepMind's PaperLib: 7 modules, 406 public theorems, 63 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Conjugation` | 82 | Multicomplex Conjugations, Composition Group, and Total Conjugation |
| `Defs` | 83 | Multicomplex Algebras: Recursive Construction, Principal Units, and Standard Basis |
| `Idempotent` | 67 | Multicomplex Idempotents, Canonical Decomposition, and Projections |
| `Normed` | 27 | Normed Banach Algebra Structure, Bochner Integration, and Functional Calculus on Multicomplex |
| `Perplex` | 42 | Multiperplex Subalgebra, Product Order, and Multiperplex-Valued Norm |
| `Rotation` | 73 | Multicomplex Euclidean Geometry, L1 Banach Exponential, and Simple Rotations |
| `Star` | 32 | Star-Ring Structure, Euclidean Inner Product, and Matrix Splitting on Multicomplex Algebras |

### Multicomplex Conjugations, Composition Group, and Total Conjugation

`PaperLib.Algebra.Multicomplex.Conjugation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Multicomplex/Conjugation.lean) · 82 public theorems · 9 definitions · 987 lines

This module develops the principal multicomplex conjugations `†_k` (`Multicomplex.conj`), arbitrary compositions indexed by `Fin n → ZMod 2` (`Multicomplex.conjZMod` and `Multicomplex.conjHom`), the abelian group of all conjugations `(‡, ∘)` isomorphic to `Multiplicative (Fin n → ZMod 2)` whenever `2 ≠ 0` in the base ring (`Multicomplex.conjGroup` and `Multicomplex.conjGroupEquiv`), the total conjugation `Λ_n = †_1 ⋯ †_n` (`Multicomplex.totalConj`), and compatibility with the `ℂ`-algebra structure over `ℝ`.

**Main declarations**

- `Multicomplex.algebraMap_injective`: injectivity of `algebraMap R (Multicomplex R n)`.
- `Multicomplex.stepConj`: conjugation negating only the top imaginary unit `ω_{n+1}` in `Multicomplex R (n + 1)`.
- `Multicomplex.mapSuccAlgEquiv`: lifting an `R`-algebra automorphism of `Multicomplex R n` to `Multicomplex R (n + 1)`.
- `Multicomplex.conj`: the `k`-th principal conjugation `†_{k+1}` as an `R`-algebra automorphism of `Multicomplex R n`.
- `Multicomplex.conjZMod`, `Multicomplex.conjWord`: arbitrary compositions of principal conjugations indexed by `Fin n → ZMod 2` or `Finset (Fin n)`.
- `Multicomplex.conjHom`, `Multicomplex.conjGroup`, `Multicomplex.conjGroupEquiv`: homomorphism from `Multiplicative (Fin n → ZMod 2)` onto the group of all conjugations, with exact injectivity criterion `n = 0 ∨ (2 : R) ≠ 0` and cardinality `2 ^ n` under `[NeZero (2 : R)]`.
- `Multicomplex.totalConj`: total conjugation `Λ_n = †_1 ⋯ †_n`.
- `Multicomplex.tricomplex_conj_witness`, `Multicomplex.conjGroup_zmod_two_witness`: concrete tricomplex computation and characteristic-`2` sharpness witness.

**Literature-linked results**

- *theorem, close match* — Commutativity, involutivity, and (ZMod 2)^n group-isomorphism theorems for multicomplex conjugations. (82 declarations; Luna-Elizarrarás, Shapiro, Struppa & Vajiac 2015; Segre 1892; Lantoine, Russell & Dargent 2012)

**Sources**: [Price 2018](https://doi.org/10.1201/9781315137278), *An Introduction to Multicomplex Spaces and Functions*; [Alpay, Luna-Elizarrarás, Shapiro & Struppa 2014](https://doi.org/10.1007/978-3-319-05110-9), *Basics of Functional Analysis with Bicomplex Scalars, and Bicomplex Schur Analysis*; [Luna-Elizarrarás, Shapiro, Struppa & Vajiac 2015](https://doi.org/10.1007/978-3-319-24868-4), *Bicomplex Holomorphic Functions*; [Segre 1892](https://doi.org/10.1007/bf01443559), *Le rappresentazioni reali delle forme complesse e gli enti iperalgebrici*; [Lantoine, Russell & Dargent 2012](https://doi.org/10.1145/2168773.2168774), *Using Multicomplex Variables for Automatic Computation of High-Order Derivatives*


### Multicomplex Algebras: Recursive Construction, Principal Units, and Standard Basis

`PaperLib.Algebra.Multicomplex.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Multicomplex/Defs.lean) · 83 public theorems · 18 definitions · 894 lines

This module defines the `n`-th multicomplex algebra `Multicomplex R n` over an arbitrary commutative ring `R` via iterated `QuadraticAlgebra _ (-1) 0` extensions, establishes its recursive projection/embedding API, constructs the principal and composite imaginary units and standard `2 ^ n`-element `R`-basis, and develops the specialization `R = ℝ` with its `ℂ`-algebra structure.

**Main declarations**

- `Multicomplex`: recursive multicomplex algebra over a commutative ring `R`, with `CommRing`, `Algebra R`, `Module R`, `Nontrivial`, and `CharZero` instances.
- `Multicomplex.equivZero`, `Multicomplex.equivSucc`, `Multicomplex.reSucc`, `Multicomplex.imSucc`, `Multicomplex.mkSucc`, `Multicomplex.stepHom`, `Multicomplex.omegaSucc`: base and step decompositions and projections.
- `Multicomplex.embed`: canonical `R`-algebra embeddings `Multicomplex R m →ₐ[R] Multicomplex R n` for `m ≤ n`.
- `Multicomplex.unit`, `Multicomplex.prodUnit`: principal imaginary units `i_k` and composite units indexed by `Finset (Fin n)`.
- `Multicomplex.standardBasis`, `Multicomplex.instModuleFree`, `Multicomplex.instModuleFinite`, `Multicomplex.finrank_eq_two_pow`: standard `2 ^ n`-element basis of `Multicomplex R n` over `R`.
- `Multicomplex.equivComplex`, `Multicomplex.complexToMulticomplex`, `Multicomplex.instAlgebraComplex`, `Multicomplex.instIsScalarTowerRealComplex`, `Multicomplex.stepComplexHom`: real-to-complex specialization and `ℂ`-algebra structure.
- `Multicomplex.bicomplex_real_witness`, `Multicomplex.bicomplex_int_witness`: concrete non-degenerate witnesses over `ℝ` and `ℤ`.

**Literature-linked results**

- *theorem, close match* — Commutative ring and algebra laws, unit-squaring rules, basis expansions, and real-complex specialization Multicomplex R 1 ≃ₐ[R] C. (83 declarations; Price 2018; Segre 1892; Lantoine, Russell & Dargent 2012)

**Sources**: [Luna-Elizarrarás, Shapiro, Struppa & Vajiac 2015](https://doi.org/10.1007/978-3-319-24868-4), *Bicomplex Holomorphic Functions*; [Alpay, Luna-Elizarrarás, Shapiro & Struppa 2014](https://doi.org/10.1007/978-3-319-05110-9), *Basics of Functional Analysis with Bicomplex Scalars, and Bicomplex Schur Analysis*; [Price 2018](https://doi.org/10.1201/9781315137278), *An Introduction to Multicomplex Spaces and Functions*; [Segre 1892](https://doi.org/10.1007/bf01443559), *Le rappresentazioni reali delle forme complesse e gli enti iperalgebrici*; [Lantoine, Russell & Dargent 2012](https://doi.org/10.1145/2168773.2168774), *Using Multicomplex Variables for Automatic Computation of High-Order Derivatives*


### Multicomplex Idempotents, Canonical Decomposition, and Projections

`PaperLib.Algebra.Multicomplex.Idempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Multicomplex/Idempotent.lean) · 67 public theorems · 11 definitions · 1,139 lines

This module develops the standard and canonical idempotent representations of the multicomplex algebra `Multicomplex R n` over any commutative ring `R` in which `2` is invertible, together with the specialization `R = ℝ` over `ℂ`:

- Standard idempotents `γ_{n+2} = ⅟2 • (1 + i_{n+1} i_{n+2})` (`Multicomplex.stdGamma`) and `γ'_{n+2} = ⅟2 • (1 - i_{n+1} i_{n+2})` (`Multicomplex.stdGammaConj`) in `Multicomplex R (n + 2)`, and the induced product splitting `Multicomplex.stdEquivProd`.
- Canonical idempotent family `Multicomplex.canonIdem` of `2 ^ n` pairwise orthogonal complete idempotents in `Multicomplex R (n + 1)`, its generating corner `Multicomplex.gammaProd`, its conjugation-group orbit characterization, and its invariance under `totalConj`.
- Canonical algebra isomorphism `Multicomplex.canonAlgEquiv` to `Fin (2 ^ n) → Multicomplex R 1`, and over `ℝ`, the `ℂ`-algebra isomorphism `Multicomplex.canonComplexEquiv`, projections `Multicomplex.projℂ`, `ℂ`-basis `Multicomplex.canonBasis`, and exact zero-divisor / unit characterizations.

**Main declarations**

- `Multicomplex.stdGamma`, `Multicomplex.stdGammaConj`: standard idempotents of `Multicomplex R (n + 2)`.
- `Multicomplex.stdEquivProd`: `R`-algebra equivalence splitting `Multicomplex R (n + 2)` into `Multicomplex R (n + 1) × Multicomplex R (n + 1)`.
- `Multicomplex.canonIdem`, `Multicomplex.gammaProd`: canonical `2 ^ n` orthogonal idempotents and their generating element `Γ_{n+1}`.
- `Multicomplex.completeOrthogonalIdempotents_canonIdem`: proof that `canonIdem R n` is a complete orthogonal family of idempotents.
- `Multicomplex.range_canonIdem_eq_conjGroup_orbit`, `Multicomplex.canonIdem_injective`: orbit characterization under `conjGroup` and distinctness of the `2 ^ n` canonical idempotents.
- `Multicomplex.canonAlgEquiv`, `Multicomplex.canonComplexEquiv`, `Multicomplex.projℂ`, `Multicomplex.canonBasis`: canonical product decompositions and `ℂ`-projections.
- `Multicomplex.isZeroDivisor_iff_exists_projℂ_eq_zero`, `Multicomplex.isUnit_iff_forall_projℂ_ne_zero`, `Multicomplex.ringInverse_eq_sum_canonIdem`: zero-divisor criterion and inverse formula via projections.
- `Multicomplex.tricomplex_canonIdem_witness`: concrete non-degenerate witness in `Multicomplex ℝ 3`.

**Literature-linked results**

- *theorem, close match* — Orthogonality, completeness, and canonical C^(2^n) algebra-splitting theorems for multicomplex algebras. (67 declarations; Price 2018; Luna-Elizarrarás, Shapiro, Struppa & Vajiac 2015; Segre 1892)

**Sources**: [Alpay, Luna-Elizarrarás, Shapiro & Struppa 2014](https://doi.org/10.1007/978-3-319-05110-9), *Basics of Functional Analysis with Bicomplex Scalars, and Bicomplex Schur Analysis*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Price 2018](https://doi.org/10.1201/9781315137278), *An Introduction to Multicomplex Spaces and Functions*; [Luna-Elizarrarás, Shapiro, Struppa & Vajiac 2015](https://doi.org/10.1007/978-3-319-24868-4), *Bicomplex Holomorphic Functions*; [Segre 1892](https://doi.org/10.1007/bf01443559), *Le rappresentazioni reali delle forme complesse e gli enti iperalgebrici*


### Normed Banach Algebra Structure, Bochner Integration, and Functional Calculus on Multicomplex

`PaperLib.Algebra.Multicomplex.Normed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Multicomplex/Normed.lean) · 27 public theorems · 3 definitions · 463 lines

This module equips the real multicomplex algebra `Multicomplex ℝ (n + 1)` (`n ≥ 0`) with its canonical supremum norm induced by the canonical `ℂ`-algebra isomorphism `canonComplexEquiv n : Multicomplex ℝ (n + 1) ≃ₐ[ℂ] (Fin (2 ^ n) → ℂ)`: `‖η‖ = max_{0 ≤ k < 2 ^ n} ‖projℂ n k η‖`.

**Main declarations**

- `Multicomplex.instNormedCommRing`, `Multicomplex.instNormOneClass`, `Multicomplex.instNormedAlgebraComplex`, `Multicomplex.instNormedAlgebraReal`, `Multicomplex.instCompleteSpace`: complete unital commutative Banach algebra instances on `Multicomplex ℝ (n + 1)` over `ℂ` and `ℝ`.
- `Multicomplex.canonComplexEquivIsometry`: canonical `ℂ`-linear isometry equivalence `Multicomplex ℝ (n + 1) ≃ₗᵢ[ℂ] (Fin (2 ^ n) → ℂ)`.
- `Multicomplex.norm_eq_sup_projℂ`: supremum characterization `‖η‖ = Finset.sup' Finset.univ Finset.univ_nonempty (fun k ↦ ‖projℂ n k η‖)`.
- `Multicomplex.projℂCLM`, `Multicomplex.norm_projℂ_le_norm`: continuous `ℂ`-linear projections onto the canonical idempotent factors and their contraction bound.
- `Multicomplex.integrable_iff_forall_projℂ`, `Multicomplex.projℂ_integral`, `Multicomplex.integral_eq_sum_canonIdem`: Bochner integrability and integral decomposition over arbitrary measure spaces.
- `Multicomplex.evalFunc`, `Multicomplex.projℂ_evalFunc`, `Multicomplex.hasSum_evalFunc`: canonical idempotent functional calculus and power-series summation law.
- `Multicomplex.bicomplex_normed_witness`: concrete non-degenerate witness in `Multicomplex ℝ 2`.

**Literature-linked results**

- *theorem, close match* — Isometric Banach-algebra properties, Bochner integration compatibility, and spectral evaluation formulas on real multicomplex algebras. (27 declarations; Alpay, Luna-Elizarrarás, Shapiro & Struppa 2014; Lantoine, Russell & Dargent 2012; Shirinkam, Alaeddini & Millwater 2016)

**Sources**: [Price 2018](https://doi.org/10.1201/9781315137278), *An Introduction to Multicomplex Spaces and Functions*; [Luna-Elizarrarás, Shapiro, Struppa & Vajiac 2015](https://doi.org/10.1007/978-3-319-24868-4), *Bicomplex Holomorphic Functions*; [Alpay, Luna-Elizarrarás, Shapiro & Struppa 2014](https://doi.org/10.1007/978-3-319-05110-9), *Basics of Functional Analysis with Bicomplex Scalars, and Bicomplex Schur Analysis*; [Lantoine, Russell & Dargent 2012](https://doi.org/10.1145/2168773.2168774), *Using Multicomplex Variables for Automatic Computation of High-Order Derivatives*; [Shirinkam, Alaeddini & Millwater 2016](https://doi.org/10.18576/amis/100101), *On the Application of Multicomplex Algebras in Numerical Integration*


### Multiperplex Subalgebra, Product Order, and Multiperplex-Valued Norm

`PaperLib.Algebra.Multicomplex.Perplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Multicomplex/Perplex.lean) · 42 public theorems · 8 definitions · 711 lines

This module develops the multiperplex subalgebra `Multicomplex.multiperplex R n` of `Multicomplex R n` (elements invariant under total conjugation `totalConj R n`), its canonical product decomposition, and over `ℝ`, its real/imaginary perplex splitting, componentwise product order, and unique multiperplex-valued norm:

- `Multicomplex.multiperplex R n`: the fixed-point `R`-subalgebra of `totalConj R n`.
- `Multicomplex.multiperplexEquivPi R n`: when `2` is invertible in `R`, the canonical `R`-algebra isomorphism `multiperplex R (n + 1) ≃ₐ[R] (Fin (2 ^ n) → R)`.
- `Multicomplex.rePerplex`, `Multicomplex.imPerplex`: real and imaginary multiperplex components yielding the unique decomposition `η = (rePerplex n η : _) + Complex.I • (imPerplex n η : _)`.
- Componentwise partial order `PartialOrder (multiperplex ℝ (n + 1))`, `IsOrderedRing`, and positive cone `Multicomplex.multiperplexNonneg`.
- `Multicomplex.mplexNorm`: the unique nonnegative multiperplex norm `‖η‖_n = ∑ k, ‖projℂ n k η‖ • canonIdem ℝ n k` satisfying `‖η‖_n ^ 2 = totalConj * η`, triangle inequality, multiplicativity, `C*`-identity, and `ℂ`-homogeneity.

**Main declarations**

- `Multicomplex.multiperplex`, `Multicomplex.mem_multiperplex_iff`.
- `Multicomplex.multiperplexEquivPi`, `Multicomplex.projPerplex`, `Multicomplex.multiperplexBasis`, `Multicomplex.finrank_multiperplex`.
- `Multicomplex.rePerplex`, `Multicomplex.imPerplex`, `Multicomplex.rePerplex_add_I_smul_imPerplex`.
- `Multicomplex.multiperplexNonneg`, `Multicomplex.le_iff_forall_projPerplex_le`.
- `Multicomplex.mplexNorm`, `Multicomplex.mplexNorm_sq`, `Multicomplex.mplexNorm_unique`, `Multicomplex.mplexNorm_add_le`, `Multicomplex.mplexNorm_mul`, `Multicomplex.mplexNorm_eq_zero_iff`.
- `Multicomplex.bicomplex_perplex_witness`: concrete non-degenerate witness in `Multicomplex ℝ 2`.

**Literature-linked results**

- *theorem, close match* — Product-ring isomorphism, positivity cone properties, and multiplicative multiperplex-valued modulus identities. (42 declarations; Luna-Elizarrarás, Shapiro, Struppa & Vajiac 2015; Rochon & Tremblay 2004)

**Sources**: [Price 2018](https://doi.org/10.1201/9781315137278), *An Introduction to Multicomplex Spaces and Functions*; [Alpay, Luna-Elizarrarás, Shapiro & Struppa 2014](https://doi.org/10.1007/978-3-319-05110-9), *Basics of Functional Analysis with Bicomplex Scalars, and Bicomplex Schur Analysis*; [Luna-Elizarrarás, Shapiro, Struppa & Vajiac 2015](https://doi.org/10.1007/978-3-319-24868-4), *Bicomplex Holomorphic Functions*; [Rochon & Tremblay 2004](https://doi.org/10.1007/s00006-004-0015-3), *Bicomplex Quantum Mechanics: I. The Generalized Schrödinger Equation*


### Multicomplex Euclidean Geometry, L1 Banach Exponential, and Simple Rotations

`PaperLib.Algebra.Multicomplex.Rotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Multicomplex/Rotation.lean) · 73 public theorems · 10 definitions · 890 lines

This module develops standard-basis coordinates, the Euclidean inner product and norm, the `L¹`-normed Banach algebra `Multicomplex.WithL1Norm`, and the exponential and abelian simple rotation product theory in `Multicomplex R n` and `Multicomplex ℝ n` (Price 1991, *An Introduction to Multicomplex Spaces and Functions*; Luna-Elizarraras, Shapiro, Struppa, and Vajiac 2015).

**Main declarations**

- `Multicomplex.coord`, `Multicomplex.repr_eq_sum`, `Multicomplex.ext_coord`, `Multicomplex.prodUnit_mul_prodUnit`: coordinates and composite-unit product law.
- `Multicomplex.toEuclidean`, `Multicomplex.inner`, `Multicomplex.euclidNormSq`: Euclidean identification, inner product, and squared norm.
- `Multicomplex.WithL1Norm`, `Multicomplex.exp_smul_unit`: `L¹` Banach algebra and unit Euler identity for `NormedSpace.exp`.
- `Multicomplex.expUnit`, `Multicomplex.rotProd`, `Multicomplex.rotProd_exp_sum`, `Multicomplex.coord_rotProd`, `Multicomplex.rotProd_eq_cos_add_sum`: simple rotations, rotation products, coordinate formula, and partial factorization theorem.
- `Multicomplex.inner_rotProd`, `Multicomplex.norm_toEuclidean_rotProd`, `Multicomplex.euclidNormSq_rotProd`, `Multicomplex.fundamentalDomain`, `Multicomplex.rotProd_injOn`, `Multicomplex.exists_fundamental_rotProd`: inner product, unit norm, and fundamental-domain bijectivity.
- `Multicomplex.bicomplex_rotProd_witness`, `Multicomplex.rotProd_sharpness_witness`: bicomplex and boundary-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Submultiplicativity and completeness of the L¹ multicomplex norm and addition/orthogonality laws for simple multicomplex rotations. (73 declarations; Price 2018; Luna-Elizarrarás, Shapiro, Struppa & Vajiac 2015; Lantoine, Russell & Dargent 2012)

**Sources**: [Alpay, Luna-Elizarrarás, Shapiro & Struppa 2014](https://doi.org/10.1007/978-3-319-05110-9), *Basics of Functional Analysis with Bicomplex Scalars, and Bicomplex Schur Analysis*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Price 2018](https://doi.org/10.1201/9781315137278), *An Introduction to Multicomplex Spaces and Functions*; [Luna-Elizarrarás, Shapiro, Struppa & Vajiac 2015](https://doi.org/10.1007/978-3-319-24868-4), *Bicomplex Holomorphic Functions*; [Lantoine, Russell & Dargent 2012](https://doi.org/10.1145/2168773.2168774), *Using Multicomplex Variables for Automatic Computation of High-Order Derivatives*


### Star-Ring Structure, Euclidean Inner Product, and Matrix Splitting on Multicomplex Algebras

`PaperLib.Algebra.Multicomplex.Star` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Multicomplex/Star.lean) · 32 public theorems · 4 definitions · 718 lines

This module equips `Multicomplex R n` with its canonical `StarRing` structure induced by the total conjugation `Multicomplex.totalConj`, upgrades `Multicomplex.canonComplexEquiv` to a `StarAlgEquiv`, endows `Multicomplex ℝ n` with the canonical Euclidean inner product, norm, Borel measurable space, and continuous multiplication/involution structures induced by `Multicomplex.standardBasis`, establishes the Parseval identity relating the Euclidean norm to the canonical `ℂ`-projections `Multicomplex.projℂ`, and provides the matrix-splitting unit and inverse criteria over `Multicomplex ℝ (n + 1)`.

**Main declarations**

- `Multicomplex.instStarRing`, `Multicomplex.instStarModule`, `Multicomplex.instStarModuleComplex`: `StarRing` and `StarModule` instances on `Multicomplex R n` via `totalConj`.
- `Multicomplex.canonComplexStarEquiv`: `ℂ`-star-algebra equivalence `Multicomplex ℝ (n + 1) ≃⋆ₐ[ℂ] (Fin (2 ^ n) → ℂ)`.
- `Multicomplex.instNormedAddCommGroup`, `Multicomplex.instInnerProductSpace`, `Multicomplex.euclideanEquiv`, `Multicomplex.instMeasurableSpace`, `Multicomplex.instBorelSpace`, `Multicomplex.instContinuousMul`, `Multicomplex.instContinuousStar`: canonical Euclidean inner product, Borel measurable, and topological algebra structures on `Multicomplex ℝ n`.
- `Multicomplex.norm_sq_eq_sum_standardBasis`, `Multicomplex.norm_sq_mkSucc`, `Multicomplex.norm_sq_eq_inv_two_pow_sum_projℂ`: standard-basis Euclidean norm formula and Parseval identity over `projℂ`.
- `Multicomplex.matrixMapProjℂ`, `Multicomplex.isUnit_matrix_iff_forall_projℂ`, `Multicomplex.matrixMapProjℂ_inv`, `Multicomplex.isUnit_matrix_of_forall_posDef_projℂ`: entrywise `projℂ` matrix splitting, unit criterion, inverse splitting, and positive-definite invertibility criterion.
- `Multicomplex.bicomplex_star_euclidean_witness`: non-degenerate bicomplex witness verifying the star-ring, Parseval, and matrix-unit properties in `Multicomplex ℝ 2`.

**Literature-linked results**

- *theorem, close match* — Star-algebra compatibility of canonical complex projections, Euclidean norm identities, and continuity of multicomplex multiplication. (32 declarations; Price 2018; Rochon & Tremblay 2004; Shirinkam, Alaeddini & Millwater 2016)

**Sources**: [Alpay, Luna-Elizarrarás, Shapiro & Struppa 2014](https://doi.org/10.1007/978-3-319-05110-9), *Basics of Functional Analysis with Bicomplex Scalars, and Bicomplex Schur Analysis*; [Luna-Elizarrarás, Shapiro, Struppa & Vajiac 2015](https://doi.org/10.1007/978-3-319-24868-4), *Bicomplex Holomorphic Functions*; [Price 2018](https://doi.org/10.1201/9781315137278), *An Introduction to Multicomplex Spaces and Functions*; [Rochon & Tremblay 2004](https://doi.org/10.1007/s00006-004-0015-3), *Bicomplex Quantum Mechanics: I. The Generalized Schrödinger Equation*; [Shirinkam, Alaeddini & Millwater 2016](https://doi.org/10.18576/amis/100101), *On the Application of Multicomplex Algebras in Numerical Integration*


