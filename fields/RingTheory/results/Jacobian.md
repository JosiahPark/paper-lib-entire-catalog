# Jacobian

Area `PaperLib.RingTheory.Jacobian` of DeepMind's PaperLib: 12 modules, 416 public theorems, 59 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicIndependence` | 20 | Characteristic-Zero Multivariate Jacobian Criterion for Algebraic Independence |
| `AlgebraicIndependenceExt` | 16 | Algebraic Independence via Jacobian Minors, Disjoint Variable Blocks, and Kernel Extraction |
| `Birational` | 29 | Birational Polynomial Maps, Formanek's and Keller's Theorems, and the Jacobian Conjecture |
| `BoundedDegree` | 15 | Jacobian Criterion for Algebraic Independence and the Degree-Bounded Jacobian Conjecture |
| `HyperplaneChart` | 41 | Affine Hyperplane Charts and Projective Chart Normalization |
| `InjectiveAutomorphism` | 19 | Injective Polynomial Endomorphisms are Automorphisms |
| `PolyImageDim` | 14 | Polynomial Images, Generic Jacobian Rank, and Rational-Map Dominance |
| `PolyMap` | 77 | Polynomial Maps, Formal Jacobians, and Triangular Automorphisms |
| `ResultantInversion` | 35 | Resultant Elimination Power Formulas and the Adjamagbo–van den Essen Inversion Criterion |
| `Smoothness` | 36 | Jacobian Smoothness, Singularity, and Higher Multiplicity Criteria |
| `VerticalJacobian` | 39 | Vertical Jacobian Matrices, Euler's Bihomogeneous Radial Identity, and Critical-Rank Relaxations |
| `ZariskiTangent` | 75 | Affine Zariski Tangent Spaces, Point Derivations, and Taylor Expansions |

### Characteristic-Zero Multivariate Jacobian Criterion for Algebraic Independence

`PaperLib.RingTheory.Jacobian.AlgebraicIndependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobian/AlgebraicIndependence.lean) · 20 public theorems · 0 definitions · 438 lines

This module establishes the characteristic-zero multivariate Jacobian criterion for algebraic independence of polynomials over a field `K`: if `f : Fin m → MvPolynomial σ K` is a family of `m` polynomials and `s : Fin m → σ` is a choice of `m` variables such that the `m × m` formal Jacobian matrix `(∂(f i)/∂X_{s j})_{i, j}` has nonzero determinant in `MvPolynomial σ K`, then `f` is algebraically independent over `K` (`MvPolynomial.algebraicIndependent_of_det_jacobian_ne_zero`). As an immediate corollary via `RingHom.map_det`, nonvanishing of the evaluated Jacobian determinant at a single point `a : σ → K` suffices (`MvPolynomial.algebraicIndependent_of_det_jacobian_eval_ne_zero`).

**Main declarations**

- `MvPolynomial.algebraicIndependent_of_det_pderiv_ne_zero`, `MvPolynomial.algebraicIndependent_of_det_jacobian_ne_zero`: characteristic-zero formal multivariate Jacobian criterion for algebraic independence.
- `MvPolynomial.algebraicIndependent_of_det_pderiv_eval_ne_zero`, `MvPolynomial.algebraicIndependent_of_det_jacobian_eval_ne_zero`: pointwise characteristic-zero Jacobian criterion at an evaluation point `a : σ → K`.
- `MvPolynomial.algebraicIndependent_of_det_jacobianMatrix_ne_zero`, `MvPolynomial.algebraicIndependent_of_det_jacobiMatrixAt_ne_zero`: square-system specializations for `MvPolynomial.jacobianMatrix` and `TauCeti.jacobiMatrixAt`.
- `MvPolynomial.algebraicIndependent_finOne_of_pderiv_ne_zero`, `MvPolynomial.ne_of_jacobian_finTwo_ne_zero`, `MvPolynomial.algebraicIndependent_finTwo_of_jacobian_ne_zero`, `MvPolynomial.algebraicIndependent_finTwo_of_jacobian_eval_ne_zero`, `MvPolynomial.algebraicIndependent_finTwo_X`: low-dimensional (`Fin 1` and `Fin 2`) specializations.
- Positive witnesses over `ℚ`: `MvPolynomial.det_jacobian_eval_elemSymm_finTwo_rat`, `MvPolynomial.algebraicIndependent_elemSymm_finTwo_rat`, `MvPolynomial.algebraicIndependent_nonlinear_finThree_rat`, `MvPolynomial.algebraicIndependent_triangular_nat_rat`.
- Characteristic-`2` witnesses over `ZMod 2`: `MvPolynomial.pderiv_sq_zmod_two`, `MvPolynomial.det_jacobian_sq_finOne_zmod_two`, `MvPolynomial.algebraicIndependent_sq_finOne_zmod_two`, `MvPolynomial.det_jacobian_sq_X_finTwo_zmod_two`, `MvPolynomial.algebraicIndependent_sq_X_finTwo_zmod_two`, `MvPolynomial.not_algebraicIndependent_sq_fourth_zmod_two`.

**Sources**: [van den Essen 2000](https://doi.org/10.1007/978-3-0348-8440-2), *Polynomial Automorphisms*; [Wang 1980](https://doi.org/10.1016/0021-8693(80)90233-1), *A Jacobian criterion for separability*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Algebraic Independence via Jacobian Minors, Disjoint Variable Blocks, and Kernel Extraction

`PaperLib.RingTheory.Jacobian.AlgebraicIndependenceExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobian/AlgebraicIndependenceExt.lean) · 16 public theorems · 1 definitions · 559 lines

This module provides three algebraic-independence tools over multivariate polynomial rings and algebras:

1. **Square-submatrix Jacobian criterion**: over any commutative ring `R`, if some square `ι × ι` submatrix `(TauCeti.jacobiMatrixAt p v).submatrix id e` of the Jacobian matrix at a point `v : σ → R` has unit determinant, then `(TauCeti.jacobiMatrixAt p v).mulVec` is surjective and `p : ι → MvPolynomial σ R` is `R`-algebraically independent (specializing over a field `K` to `det ≠ 0`). We also include the countable prefix criterion `MvPolynomial.algebraicIndependent_of_forall_prefix`.
2. **Disjoint-variable block preservation**: over an integral domain `R`, any family of nonconstant polynomials `Q : α → MvPolynomial ι R` whose variable supports `(Q a).vars` are pairwise disjoint is `R`-algebraically independent, and therefore `fun a ↦ aeval s (Q a)` is `R`-algebraically independent whenever `s : ι → A` is `R`-algebraically independent.
3. **Infinite-subalgebra kernel extraction**: if `φ : A →ₐ[R] MvPolynomial σ R` maps an `R`-algebra `A` into a polynomial ring in finitely many variables (`[Finite σ]`) over an integral domain `R`, and a subalgebra `S : Subalgebra R A` contains an infinite `R`-algebraically independent family `s : ℕ → A`, then `(S : Set A) ∩ RingHom.ker φ` still contains an infinite `R`-algebraically independent sequence `z : ℕ → A`. Consequently neither `S` nor `Algebra.adjoin R ((S : Set A) ∩ RingHom.ker φ)` is of finite type over `R`, and `φ` cannot be injective on `S`.

**Main declarations**

- `MvPolynomial.mulVec_surjective_jacobiMatrixAt_of_isUnit_det_submatrix`, `MvPolynomial.algebraicIndependent_of_isUnit_det_submatrix_jacobiMatrixAt`, `MvPolynomial.algebraicIndependent_of_submatrix_jacobiMatrixAt_det_ne_zero`, `MvPolynomial.algebraicIndependent_of_forall_prefix`.
- `MvPolynomial.totalDegree_eq_zero_iff_mem_range_C`, `MvPolynomial.totalDegree_pos_iff_notMem_range_C`, `MvPolynomial.transcendental_of_totalDegree_pos`, `MvPolynomial.transcendental_iff_notMem_range_C`, `MvPolynomial.algebraicIndependent_of_disjoint_vars`, `MvPolynomial.algebraicIndependent_of_disjoint_support`, `MvPolynomial.algebraicIndependent_aeval_of_disjoint_vars`.
- `Subalgebra.exists_algebraicIndependent_mem_ker_of_mvPolynomial`, `Subalgebra.exists_infinite_algebraicIndependent_inter_ker_of_mvPolynomial`, `Subalgebra.not_finiteType_of_algebraicIndependent`, `Subalgebra.not_injOn_of_algebraicIndependent_mvPolynomial`, `Subalgebra.not_finiteType_adjoin_inter_ker_of_mvPolynomial`.

**Sources**: [van den Essen 2000](https://doi.org/10.1007/978-3-0348-8440-2), *Polynomial Automorphisms*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Wang 1980](https://doi.org/10.1016/0021-8693(80)90233-1), *A Jacobian criterion for separability*


### Birational Polynomial Maps, Formanek's and Keller's Theorems, and the Jacobian Conjecture

`PaperLib.RingTheory.Jacobian.Birational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobian/Birational.lean) · 29 public theorems · 6 definitions · 1,458 lines

This module develops left-to-two-sided polynomial invertibility over Noetherian commutative rings, Formanek's rational-field generation theorem for polynomial maps with unit Jacobian determinant in characteristic zero, birational square polynomial maps `MvPolynomial.IsBirationalPolyMap` and Keller's birational invertibility theorem, the canonical standard Lean axioms `Prop` formulation of the Jacobian conjecture (`MvPolynomial.JacobianConjectureFor`, `MvPolynomial.PlaneJacobianConjectureFor`, `MvPolynomial.JacobianConjecture`), equivalent reductions, unconditional dimension-`0`, dimension-`1`, and affine (`totalDegree ≤ 1`) special cases, a nonlinear planar shear witness over `ℚ`, and Frobenius sharpness counterexamples in prime characteristic.

**Main declarations**

- `RingHom.injective_of_surjective_of_isNoetherianRing`, `MvPolynomial.isPolyInverse_of_compPoly_eq_X`, `MvPolynomial.hasPolyInverse_iff_exists_compPoly_eq_X`: left-invertible polynomial maps over Noetherian commutative rings are two-sided polynomially invertible.
- `MvPolynomial.formanek_adjoin_fin_succ_eq_top`, `MvPolynomial.formanek_adjoin_fin_two_eq_top`: Formanek's rational-field generation theorem (`[Formanek94, Theorem 2]`).
- `MvPolynomial.IsBirationalPolyMap`, `MvPolynomial.isBirationalPolyMap_def`, `MvPolynomial.isBirationalPolyMap_X`, `MvPolynomial.HasPolyInverse.isBirationalPolyMap`, `MvPolynomial.isBirationalPolyMap_iff_exists_mul_eq`, `MvPolynomial.hasPolyInverse_of_isBirationalPolyMap`, `MvPolynomial.hasPolyInverse_iff_isBirationalPolyMap_and_isUnit_det`: birational polynomial maps and Keller's birational invertibility theorem (`[Keller39, Satz 3]`).
- `MvPolynomial.JacobianConjectureFor`, `MvPolynomial.jacobianConjectureFor_def`, `MvPolynomial.PlaneJacobianConjectureFor`, `MvPolynomial.planeJacobianConjectureFor_def`, `MvPolynomial.JacobianConjecture`, `MvPolynomial.jacobianConjecture_def`, `MvPolynomial.JacobianConjecture.planeJacobianConjectureFor`, `MvPolynomial.jacobianConjectureFor_congr`, `MvPolynomial.jacobianConjecture_iff_forall_fintype`, `MvPolynomial.jacobianConjectureFor_iff_det_eq_one`, `MvPolynomial.jacobianConjectureFor_iff_isBirationalPolyMap`: canonical standard Lean axioms `Prop` predicates for the Jacobian conjecture and equivalent reductions.
- `MvPolynomial.jacobianConjectureFor_of_isEmpty`, `MvPolynomial.jacobianConjectureFor_of_subsingleton`, `MvPolynomial.hasPolyInverse_of_totalDegree_le_one`, `MvPolynomial.det_jacobianMatrix_shear_rat`, `MvPolynomial.isPolyInverse_shear_rat`, `MvPolynomial.hasPolyInverse_shear_rat`, `MvPolynomial.totalDegree_shear_rat_zero`, `MvPolynomial.not_jacobianConjectureFor_zmod_prime`, `MvPolynomial.not_planeJacobianConjectureFor_zmod_prime`, `MvPolynomial.not_jacobianConjecture_zmod_prime`: unconditional base cases, nonlinear shear witness over `ℚ`, and positive-characteristic sharpness counterexamples.

**Sources**: [Keller 1939](https://doi.org/10.1007/bf01695502), *Ganze Cremona-Transformationen*; [Bass, Connell & Wright 1982](https://doi.org/10.1090/s0273-0979-1982-15032-7), *The Jacobian conjecture: Reduction of degree and formal expansion of the inverse*; [van den Essen 2000](https://doi.org/10.1007/978-3-0348-8440-2), *Polynomial Automorphisms*; [van den Essen 2021](https://doi.org/10.1007/978-3-030-60535-3), *Polynomial Automorphisms and the Jacobian Conjecture*


### Jacobian Criterion for Algebraic Independence and the Degree-Bounded Jacobian Conjecture

`PaperLib.RingTheory.Jacobian.BoundedDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobian/BoundedDegree.lean) · 15 public theorems · 2 definitions · 432 lines

This module establishes the characteristic-zero Jacobian criterion for algebraic independence of square polynomial maps over integral domains and develops the degree-bounded formulation `MvPolynomial.JacobianConjectureBound` of the Jacobian conjecture together with its degree and dimension stabilization properties, unconditional base cases, and positive-characteristic Frobenius counterexamples. Every declaration in this file uses only standard Lean axioms.

**Main declarations**

- `MvPolynomial.algebraicIndependent_of_det_jacobianMatrix_ne_zero`, `MvPolynomial.algebraicIndependent_of_isUnit_det_jacobianMatrix`, `MvPolynomial.not_algebraicIndependent_of_det_eq_zero_fin_two`: over a characteristic-zero integral domain `R`, a square polynomial family `P : σ → MvPolynomial σ R` with nonzero (or unit) formal Jacobian determinant is algebraically independent over `R`, with a planar sharpness witness `![X 0, X 0]` over `ℚ` when the Jacobian determinant vanishes.
- `MvPolynomial.JacobianConjectureBound`, `MvPolynomial.jacobianConjectureBound_def`, `MvPolynomial.jacobianConjectureBound_iff`, `MvPolynomial.jacobianConjectureFor_fin_iff_forall_jacobianConjectureBound`, `MvPolynomial.jacobianConjecture_iff_forall_jacobianConjectureBound`, `MvPolynomial.jacobianConjectureBound_iff_det_eq_one`: the degree-bounded Jacobian conjecture predicate in dimension `n` and degree bound `d`, equivalence in fixed dimension `Fin n` and globally across all `(n, d)`, and reduction over fields to maps with Jacobian determinant `1`.
- `MvPolynomial.jacobianConjectureBound_anti_degree`, `MvPolynomial.jacobianConjectureBound_anti_dim`, `MvPolynomial.not_jacobianConjectureBound_mono`: antitonicity in the degree bound `d`, antitonicity in the dimension `n` for `1 ≤ d` via identity stabilization of extra coordinates, and upward monotonicity of counterexamples.
- `MvPolynomial.jacobianConjectureBound_zero_left`, `MvPolynomial.jacobianConjectureBound_one_left`, `MvPolynomial.jacobianConjectureBound_of_le_one`, `MvPolynomial.not_jacobianConjectureBound_zmod_prime`: unconditional base cases (`n = 0`, `n = 1` in characteristic zero, and `d ≤ 1` over fields) and refutation of `JacobianConjectureBound (ZMod p) n d` for every prime `p`, `1 ≤ n`, and `p ≤ d`.

**Sources**: [Bass, Connell & Wright 1982](https://doi.org/10.1090/s0273-0979-1982-15032-7), *The Jacobian conjecture: Reduction of degree and formal expansion of the inverse*; [van den Essen 2000](https://doi.org/10.1007/978-3-0348-8440-2), *Polynomial Automorphisms*; [van den Essen 2021](https://doi.org/10.1007/978-3-030-60535-3), *Polynomial Automorphisms and the Jacobian Conjecture*; [Keller 1939](https://doi.org/10.1007/bf01695502), *Ganze Cremona-Transformationen*; [Wang 1980](https://doi.org/10.1016/0021-8693(80)90233-1), *A Jacobian criterion for separability*


### Affine Hyperplane Charts and Projective Chart Normalization

`PaperLib.RingTheory.Jacobian.HyperplaneChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobian/HyperplaneChart.lean) · 41 public theorems · 4 definitions · 345 lines

Flags: 1 formalization caveat

Given a semiring `k`, a `k`-module `V`, and a `k`-linear functional `ℓ : V →ₗ[k] k`, the affine hyperplane chart cut out by `ℓ` is the level-one slice `ℓ.affineHyperplaneChart = {x : V | ℓ x = 1}`. Over a nontrivial semiring `k`, this slice avoids the origin `0 ∈ V`; over a ring `k`, translating by any basepoint `x₀ ∈ ℓ.affineHyperplaneChart` identifies `LinearMap.ker ℓ` bijectively with `ℓ.affineHyperplaneChart`.

**Main declarations**

- `LinearMap.affineHyperplaneChart`: the affine hyperplane slice `{x : V | ℓ x = 1}` of `ℓ`.
- `LinearMap.zero_notMem_affineHyperplaneChart`, `LinearMap.ne_zero_of_mem_affineHyperplaneChart`: over a nontrivial semiring, every element of `ℓ.affineHyperplaneChart` is nonzero.
- `LinearMap.kerTranslateAffineHyperplaneChart`: translation equivalence `LinearMap.ker ℓ ≃ ℓ.affineHyperplaneChart` determined by a basepoint in the chart.
- `LinearMap.projectiveChartNormalize`: scale-normalizing map `x ↦ (ℓ x)⁻¹ • x` over a division ring, with `LinearMap.projectiveChartNormalize_mem_affineHyperplaneChart`, `LinearMap.projectiveChartNormalize_idem`, and `LinearMap.projectiveChartNormalize_smul`.
- `LinearMap.mk_projectiveChartNormalize_eq`, `LinearMap.mk_eq_mk_iff_of_mem_affineHyperplaneChart`: compatibility with `Projectivization.mk`.
- `LinearMap.affineChartZeroLocusEquiv`: canonical equivalence between the zero locus of `F ∘ ϕ` on an affine parameter domain `A` and the zero locus of `F` on `ℓ.affineHyperplaneChart`.
- `LinearMap.vecTwoSix_notMem_proj_zero_affineHyperplaneChart`, `LinearMap.proj_zero_projectiveChartNormalize_vecTwoSix`, `LinearMap.vecOneThree_mem_proj_zero_affineHyperplaneChart`, `LinearMap.smul_vecZeroOne_notMem_proj_zero_affineHyperplaneChart`: concrete witnesses on `Fin 2 → ℚ`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Injective Polynomial Endomorphisms are Automorphisms

`PaperLib.RingTheory.Jacobian.InjectiveAutomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobian/InjectiveAutomorphism.lean) · 19 public theorems · 2 definitions · 703 lines

Over an algebraically closed field `K` of characteristic zero and a finite variable index type `σ`, every polynomial endomorphism `P : σ → MvPolynomial σ K` whose induced affine map `(x : σ → K) ↦ (fun i ↦ eval x (P i))` is injective admits a two-sided polynomial inverse (`MvPolynomial.HasPolyInverse P`). This classic result of Białynicki-Birula and Rosenlicht (1962) (see also Cynk and Rusek, 1991, for regular injective endomorphisms of affine varieties) combines:

1. **Ax–Grothendieck bijectivity and algebraic independence** (valid in arbitrary characteristic over `[IsAlgClosed K]`): an injective polynomial map `(σ → K) → (σ → K)` is surjective, has full affine image `polyImage P = Set.univ`, and induces an injective `K`-algebra endomorphism `aeval P : MvPolynomial σ K →ₐ[K] MvPolynomial σ K`.
2. **Birationality via generic fiber separability** (`[IsAlgClosed K] [CharZero K]`): for each coordinate `X i`, its minimal primitive annihilating polynomial `Q` over the subalgebra `aeval P (MvPolynomial σ K)` generates the prime relation kernel and is separable in characteristic zero; if `1 < Q.natDegree`, Chevalley constructibility of the dominant spectrum map together with separability produces a point `y : σ → K` with at least two distinct fiber preimages `x₁ ≠ x₂`, contradicting injectivity. Hence `Q.natDegree = 1` and `IsBirationalPolyMap P`.
3. **Surjective birational invertibility** (valid in arbitrary characteristic over `[IsAlgClosed K]`): if `IsBirationalPolyMap P` and `eval · P` is surjective, clearing greatest common divisors in the unique factorization domain `MvPolynomial σ K` and applying Hilbert's Nullstellensatz forces every reduced denominator of `X i` in the fraction field of `aeval P` to be a nonzero scalar constant, yielding a left (hence two-sided) polynomial inverse.
4. **Sharpness counterexamples**: dropping `[IsAlgClosed K]` fails for `X₀ ↦ X₀³` over `ℝ`, and dropping `[CharZero K]` fails for the Frobenius power map `X₀ ↦ X₀ᵖ` over `AlgebraicClosure (ZMod p)`.

**Main declarations**

- `MvPolynomial.eval_surjective_of_eval_injective`, `MvPolynomial.eval_bijective_of_eval_injective`, `MvPolynomial.polyImage_eq_univ_of_eval_injective`, `MvPolynomial.aeval_injective_of_eval_surjective`, `MvPolynomial.aeval_injective_of_eval_injective`, `MvPolynomial.algebraicIndependent_of_eval_injective`: Ax–Grothendieck surjectivity/bijectivity and injectivity of `aeval P` over algebraically closed fields.
- `MvPolynomial.isBirationalPolyMap_of_eval_injective`: birationality of injective polynomial endomorphisms over algebraically closed fields of characteristic zero.
- `MvPolynomial.hasPolyInverse_of_isBirationalPolyMap_of_eval_surjective`: birational polynomial endomorphisms that are surjective on `K`-points over `[IsAlgClosed K]` are polynomially invertible.
- `MvPolynomial.hasPolyInverse_of_eval_injective`, `MvPolynomial.hasPolyInverse_iff_eval_injective`, `MvPolynomial.hasPolyInverse_iff_eval_bijective`, `MvPolynomial.isUnit_det_jacobianMatrix_of_eval_injective`, `MvPolynomial.det_jacobianMatrix_eq_C_of_eval_injective`, `MvPolynomial.hasPolyInverse_iff_eval_injective_complex`, `MvPolynomial.hasPolyInverse_iff_euclideanSpace_injective`: the Białynicki-Birula–Rosenlicht / Cynk–Rusek polynomial automorphism theorem and its Jacobian, complex, and Euclidean corollaries.
- `MvPolynomial.eval_injective_cube_fin1_real`, `MvPolynomial.not_hasPolyInverse_cube_fin1_real`, `MvPolynomial.eval_injective_pow_prime_fin1_algebraicClosure`, `MvPolynomial.not_hasPolyInverse_pow_prime_fin1_algebraicClosure`: hypothesis-sharpness counterexamples when `[IsAlgClosed K]` or `[CharZero K]` is omitted.

**Sources**: [Borel 1969](https://doi.org/10.1007/bf01899460), *Injective endomorphisms of algebraic varieties*; [Cynk & Rusek 1991](https://doi.org/10.4064/ap-56-1-29-35), *Injective endomorphisms of algebraic and analytic sets*; [van den Essen 2000](https://doi.org/10.1007/978-3-0348-8440-2), *Polynomial Automorphisms*; [van den Essen 2021](https://doi.org/10.1007/978-3-030-60535-3), *Polynomial Automorphisms and the Jacobian Conjecture*


### Polynomial Images, Generic Jacobian Rank, and Rational-Map Dominance

`PaperLib.RingTheory.Jacobian.PolyImageDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobian/PolyImageDim.lean) · 14 public theorems · 2 definitions · 622 lines

Flags: 1 formalization caveat

This module develops the affine Jacobian theory of polynomial and rational maps: the multivariate polynomial chain rule, the vanishing ideal and Zariski tangent containment of an affine polynomial image `MvPolynomial.polyImage`, the generic maximum Jacobian rank `MvPolynomial.maxJacobianRank` and its Zariski-open attainment locus, the characteristic-zero affine polynomial-image Krull dimension theorem, and rational-map open-image dominance over algebraically closed fields.

**Main declarations**

- `MvPolynomial.pderiv_aeval_eq_sum`, `MvPolynomial.eval_pderiv_aeval_eq_sum`: polynomial and pointwise multivariate chain rules for `pderiv j (aeval p f)`.
- `MvPolynomial.polyImage`, `MvPolynomial.polyImage_def`, `MvPolynomial.mem_polyImage_iff`, `MvPolynomial.vanishingIdeal_polyImage_eq_ker_aeval`, `MvPolynomial.range_jacobiMatrixAt_le_zariskiTangentSubspace_vanishingIdeal`: affine image of a polynomial map, kernel identification of its vanishing ideal over an infinite field, and containment of the Jacobian column space inside the affine Zariski tangent subspace.
- `MvPolynomial.maxJacobianRank`, `MvPolynomial.maxJacobianRank_def`, `MvPolynomial.rank_jacobiMatrixAt_le_maxJacobianRank`, `MvPolynomial.exists_rank_jacobiMatrixAt_eq_maxJacobianRank`, `MvPolynomial.maxJacobianRank_le_card_left`, `MvPolynomial.maxJacobianRank_le_card_right`, `MvPolynomial.exists_ne_zero_rank_jacobiMatrixAt_eq_maxJacobianRank`: maximum pointwise Jacobian rank, attainment, dimension bounds, and nonempty principal Zariski-open attainment locus.
- `MvPolynomial.ringKrullDim_quotient_vanishingIdeal_polyImage_eq_maxJacobianRank`: in characteristic zero, the Krull dimension of the coordinate ring of the Zariski closure of `polyImage p` equals `maxJacobianRank p`.
- `MvPolynomial.exists_ne_zero_setOf_eval_ne_zero_subset_range_rationalMap`: over an algebraically closed field, surjectivity of the quotient-rule numerator Jacobian at a regular point implies that the rational map `num / den` hits a nonempty principal Zariski open set.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [van den Essen 2000](https://doi.org/10.1007/978-3-0348-8440-2), *Polynomial Automorphisms*


### Polynomial Maps, Formal Jacobians, and Triangular Automorphisms

`PaperLib.RingTheory.Jacobian.PolyMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobian/PolyMap.lean) · 77 public theorems · 9 definitions · 966 lines

This module develops the formal Jacobian calculus of multivariate polynomial maps, polynomial invertibility and its correspondence with `R`-algebra automorphisms of `MvPolynomial σ R`, order-at-least-two nonlinear perturbations, strictly lower triangular polynomial families, and explicit recursive polynomial inverses (including permutation-conjugated triangular maps).

**Main declarations**

- `MvPolynomial.jacobianMatrix_add`, `MvPolynomial.jacobianMatrix_smul`, `MvPolynomial.jacobianMatrix_C_mul_X`, `MvPolynomial.jacobianMatrix_rename_perm`: algebraic and permutation-conjugation identities for `MvPolynomial.jacobianMatrix`.
- `MvPolynomial.compPoly`, `MvPolynomial.compPoly_def`, `MvPolynomial.compPoly_apply`, `MvPolynomial.compPoly_X`, `MvPolynomial.X_compPoly`, `MvPolynomial.compPoly_assoc`, `MvPolynomial.eval_compPoly`, `MvPolynomial.jacobiMatrixAt_compPoly`, `MvPolynomial.jacobianMatrix_compPoly`, `MvPolynomial.det_jacobianMatrix_compPoly`: polynomial-map composition and formal/pointwise Jacobian chain rules.
- `MvPolynomial.IsPolyInverse`, `MvPolynomial.HasPolyInverse`, `MvPolynomial.IsPolyInverse.algEquiv`, `MvPolynomial.hasPolyInverse_iff_exists_algEquiv`, `MvPolynomial.isPolyInverse_iff_eval`, `MvPolynomial.IsPolyInverse.isUnit_det_jacobianMatrix`, `MvPolynomial.HasPolyInverse.isUnit_det_jacobianMatrix`, `MvPolynomial.eq_C_of_isUnit`, `MvPolynomial.HasPolyInverse.det_jacobianMatrix_eq_C`: polynomial invertibility, equivalence with `MvPolynomial σ R ≃ₐ[R] MvPolynomial σ R` and pointwise invertibility over infinite integral domains, and necessity of a unit (constant unit over an integral domain) Jacobian determinant.
- `MvPolynomial.pderiv_eq_zero_iff_notMem_vars`: in characteristic zero over a cancel-mul-zero semiring, `pderiv j f = 0 ↔ j ∉ f.vars`.
- `MvPolynomial.HasOrderAtLeastTwo`, `MvPolynomial.hasOrderAtLeastTwo_iff_coeff`, `MvPolynomial.HasOrderAtLeastTwo.eval_zero`, `MvPolynomial.HasOrderAtLeastTwo.eval_zero_pderiv`, `MvPolynomial.HasOrderAtLeastTwo.aeval_of_eval_zero`, `MvPolynomial.HasOrderAtLeastTwo.rename`, `MvPolynomial.HasOrderAtLeastTwo.aeval_linear`, `MvPolynomial.HasOrderAtLeastTwo.eq_zero_of_vars_eq_empty`: order-`≥ 2` polynomial perturbations.
- `MvPolynomial.IsStrictlyLowerTriangularPoly`, `MvPolynomial.isStrictlyLowerTriangularPoly_iff_mem_supported`, `MvPolynomial.IsStrictlyLowerTriangularPoly.pderiv_eq_zero_of_le`, `MvPolynomial.IsStrictlyLowerTriangularPoly.vars_zero`, `MvPolynomial.IsStrictlyLowerTriangularPoly.apply_zero_eq_zero_of_coeff_zero`, `MvPolynomial.IsStrictlyLowerTriangularPoly.apply_zero_eq_zero`, `MvPolynomial.isStrictlyLowerTriangularPoly_iff_pderiv_eq_zero`, `MvPolynomial.triangularPolyMap`, `MvPolynomial.isLowerTriangular_jacobianMatrix_triangularPolyMap`, `MvPolynomial.det_jacobianMatrix_triangularPolyMap`, `MvPolynomial.triangularPolyInv`, `MvPolynomial.triangularPolyInv_def`, `MvPolynomial.triangularPolyInv_eq`, `MvPolynomial.isPolyInverse_triangularPolyMap_triangularPolyInv`, `MvPolynomial.hasPolyInverse_triangularPolyMap`: strictly lower triangular polynomial maps and their explicit recursive polynomial inverses over any commutative ring.
- `MvPolynomial.conjPermPoly`, `MvPolynomial.conjPermPoly_symm_conjPermPoly`, `MvPolynomial.conjPermPoly_conjPermPoly_symm`, `MvPolynomial.conjPermPoly_compPoly`, `MvPolynomial.isPolyInverse_conjPermPoly_iff`, `MvPolynomial.hasPolyInverse_conjPermPoly_iff`, `MvPolynomial.det_jacobianMatrix_conjPermPoly`, `MvPolynomial.isPolyInverse_triangularPolyMap_conjPermPoly_inv`, `MvPolynomial.hasPolyInverse_of_exists_perm_triangular`: simultaneous coordinate permutation conjugation and invertibility of permutation-triangular polynomial maps.
- Concrete witnesses over `ℤ`: `MvPolynomial.isStrictlyLowerTriangularPoly_shearInt`, `MvPolynomial.hasOrderAtLeastTwo_shearInt`, `MvPolynomial.triangularPolyInv_shearInt`, `MvPolynomial.isPolyInverse_shearInt`, `MvPolynomial.not_hasPolyInverse_sq_fin1_int`, `MvPolynomial.not_hasPolyInverse_sq_fin2_int`, `MvPolynomial.not_hasOrderAtLeastTwo_X_zero_int`, `MvPolynomial.not_isStrictlyLowerTriangularPoly_const_X_one_int`.

**Sources**: [van den Essen 2000](https://doi.org/10.1007/978-3-0348-8440-2), *Polynomial Automorphisms*; [Bass, Connell & Wright 1982](https://doi.org/10.1090/s0273-0979-1982-15032-7), *The Jacobian conjecture: Reduction of degree and formal expansion of the inverse*; [van den Essen 2021](https://doi.org/10.1007/978-3-030-60535-3), *Polynomial Automorphisms and the Jacobian Conjecture*


### Resultant Elimination Power Formulas and the Adjamagbo–van den Essen Inversion Criterion

`PaperLib.RingTheory.Jacobian.ResultantInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobian/ResultantInversion.lean) · 35 public theorems · 10 definitions · 1,463 lines

This module establishes resultant power laws for univariate and bivariate polynomial elimination and proves the two-dimensional Adjamagbo–van den Essen resultant criterion for polynomial invertibility:

1. **Weierstrass–Hejmej–García-Barroso–Gwoździewicz univariate resultant power formula**: `resultant (f.map C) (g.map C - C X) = (-1) ^ f.natDegree * f.tschirnhausPolynomial g` over any commutative ring `R`, and over a field `k` with `f : k[X]` monic irreducible and `β := AdjoinRoot.mk f g` it equals `((-1) ^ f.natDegree * minpoly k β) ^ [AdjoinRoot f : k⟮β⟯]`.
2. **Abhyankar–McKay–Wang bivariate resultant power formula**: for `f, g : k[X]` over a field `k` not both constant, `resultant (subMvX f 0) (subMvX g 1) = C α * m ^ l` with `α : kˣ`, `m : MvPolynomial (Fin 2) k` irreducible, and `l = [RatFunc k : k(f(X), g(X))] > 0`.
3. **Bivariate elimination resultants and the Adjamagbo–van den Essen inversion criterion**: defining `toPolyY`, `toPolyX`, `IsYMonicLeading`, `resultantY`, and `resultantX`, a map `f : Fin 2 → MvPolynomial (Fin 2) k` has a polynomial inverse iff `resultantY (f 0) (f 1)` and `resultantX (f 0) (f 1)` are `kˣ`-multiples of `X - C g₁` and `X - C g₂` (`f⁻¹ = ![g₁, g₂]`).
4. **Concrete witnesses and exponent-sharpness counterexample**: explicit shear computations on `![X 0 + X 1 ^ 2, X 1]` over `ℚ` and a (standard Lean axioms) `RatFunc ℚ` witness separating `[AdjoinRoot f : k⟮AdjoinRoot.mk f g⟯] = 2` from `[RatFunc k : k(f, g)] = 1`.

**Main declarations**

- `Polynomial.resultant_map_C_sub_C_X_eq_tschirnhausPolynomial`, `Polynomial.irreducible_neg_one_pow_natDegree_mul_minpoly_mk`, `Polynomial.resultant_map_C_sub_C_X_eq_pow_minpoly`, `Polynomial.exists_irreducible_pow_resultant_map_C_sub_C_X`: univariate resultant power law.
- `MvPolynomial.toPolyY`, `MvPolynomial.toPolyYEquiv`, `MvPolynomial.toPolyX`, `MvPolynomial.toPolyXEquiv`, `MvPolynomial.toPolyX_eq_toPolyY_rename_swap`, `MvPolynomial.IsYMonicLeading`, `MvPolynomial.isYMonicLeading_iff_coeff`: bivariate `R[X][X]` conversions and `y`-monic leading normal form.
- `Polynomial.subMvX`, `Polynomial.subMvX_def`, `Polynomial.natDegree_subMvX`, `Polynomial.exists_irreducible_resultant_subMvX_eq_C_mul_pow`: Abhyankar–McKay–Wang power law.
- `MvPolynomial.resultantY`, `MvPolynomial.resultantX`, `MvPolynomial.resultantX_eq_resultantY_swap`, `MvPolynomial.resultantY_eval₂_eq`, `MvPolynomial.isPolyInverse_of_resultantY_resultantX`, `MvPolynomial.exists_resultantY_resultantX_of_isPolyInverse`, `MvPolynomial.hasPolyInverse_fin_two_iff_resultant`: Adjamagbo–van den Essen criterion.
- `MvPolynomial.isYMonicLeading_shearRat`, `MvPolynomial.not_isYMonicLeading_X_zero_sq_add_X_one_rat`, `MvPolynomial.resultantY_shearRat`, `MvPolynomial.resultantX_shearRat`, `MvPolynomial.isPolyInverse_shearRat`, `Polynomial.resultant_exponent_ne_ratFunc_finrank_witness`: shear and sharpness witnesses.

**Sources**: [Adjamagbo & van den Essen 1990](https://doi.org/10.1016/0022-4049(90)90002-y), *A resultant criterion and formula for the inversion of a polynomial map in two variables*; [van den Essen 2000](https://doi.org/10.1007/978-3-0348-8440-2), *Polynomial Automorphisms*; [van den Essen 2021](https://doi.org/10.1007/978-3-030-60535-3), *Polynomial Automorphisms and the Jacobian Conjecture*


### Jacobian Smoothness, Singularity, and Higher Multiplicity Criteria

`PaperLib.RingTheory.Jacobian.Smoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobian/Smoothness.lean) · 36 public theorems · 5 definitions · 513 lines

Building on `PaperLib.RingTheory.Jacobian.ZariskiTangent`, `TauCeti.jacobiMatrixAt`, `TauCeti.affineZeroLocus`, and `MvPolynomial.orderAt`, this module establishes the rank-nullity formula `rank (jacobiMatrixAt g x) + finrank k (zariskiTangentSubspace g x) = Fintype.card σ` over a field, column-rank deficiency and row-span criteria for general matrices, the cotangent criterion for solutions of higher multiplicity `Ideal.HasHigherMultiplicity I x` together with its `List.TFAE` equivalence to Jacobian rank deficiency and nontrivial Zariski tangent vectors, Jacobian smoothness `MvPolynomial.IsJacobianSmoothAt g x` of polynomial systems and its surjectivity characterization, affine hypersurface singularity and smoothness criteria (`MvPolynomial.IsAffineSingularPoint`, `MvPolynomial.IsAffineSmoothPoint`) including ambient vanishing order `f.orderAt x = 1` at smooth points, and concrete separation witnesses on the plane nodal cubic `X 1 ^ 2 - X 0 ^ 3 - X 0 ^ 2` and primary/maximal ideals over `ℚ`.

**Main declarations**

- `MvPolynomial.rank_add_finrank_zariskiTangentSubspace`: rank-nullity identity `(TauCeti.jacobiMatrixAt g x).rank + Module.finrank k (zariskiTangentSubspace g x) = Fintype.card σ`.
- `Matrix.rank_lt_card_iff_exists_mulVec_eq_zero`, `Matrix.span_row_eq_top_of_not_rank_lt`: column-rank deficiency characterization via nonzero kernel vectors and full row span when `¬ A.rank < Fintype.card σ`.
- `Ideal.HasHigherMultiplicity`, `MvPolynomial.hasHigherMultiplicity_span_range_iff_exists_mulVec_eq_zero`, `MvPolynomial.hasHigherMultiplicity_span_range_iff_zariskiTangentSubspace_ne_bot`, `MvPolynomial.hasHigherMultiplicity_span_range_iff_rank_lt`, `MvPolynomial.tfae_hasHigherMultiplicity_span_range`: cotangent higher-multiplicity predicate `x ∈ Ideal.affineZeroLocus I ∧ ¬ (pointVanishingIdeal x ≤ (pointVanishingIdeal x) ^ 2 ⊔ I)` and its Jacobian characterizations.
- `MvPolynomial.IsJacobianSmoothAt`, `MvPolynomial.isJacobianSmoothAt_iff_mulVec_surjective`, `MvPolynomial.IsJacobianSmoothAt.card_le_card`, `MvPolynomial.IsJacobianSmoothAt.finrank_zariskiTangentSubspace`: full-row-rank Jacobian smoothness at `x ∈ TauCeti.affineZeroLocus g`, surjectivity equivalence, codimension bound, and tangent space dimension `Fintype.card σ - Fintype.card τ`.
- `MvPolynomial.IsAffineSingularPoint`, `MvPolynomial.IsAffineSmoothPoint`, `MvPolynomial.isAffineSingularPoint_iff_zariskiTangentSubspace_eq_top`, `MvPolynomial.isAffineSmoothPoint_iff_isJacobianSmoothAt`, `MvPolynomial.IsAffineSmoothPoint.orderAt_eq_one`: affine hypersurface singularity and smoothness criteria and ambient order-one vanishing at smooth points.
- `MvPolynomial.nodalCubicCurve`, `Ideal.hasHigherMultiplicity_span_X_sq`, `Ideal.not_hasHigherMultiplicity_span_X`: concrete separation witnesses over `ℚ`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Vertical Jacobian Matrices, Euler's Bihomogeneous Radial Identity, and Critical-Rank Relaxations

`PaperLib.RingTheory.Jacobian.VerticalJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobian/VerticalJacobian.lean) · 39 public theorems · 6 definitions · 659 lines

Given a polynomial family `F : ν → MvPolynomial (σ ⊕ τ) R` in vertical variables `σ` and base parameters `τ` over a commutative semiring `R`, the vertical Jacobian matrix `PaperLib.MvPolynomial.verticalJacobian F x u` records the vertical partial derivatives `(∂_{X_{inl j}} F_i)(x, u)` at `(x, u) ∈ (σ → R) × (τ → R)`. Entrywise, it agrees with the partial derivatives at `x` of the base-specialized fiber family `fun i ↦ aeval (Sum.elim X (C ∘ u)) (F i)`, and for finite `σ` its action on `w : σ → R` extracts the dual-number `ε`-coefficient of evaluating the fiber family at `x + ε w`.

**Main definitions**

- `PaperLib.MvPolynomial.verticalJacobian`: the `ν × σ` matrix of vertical partial derivatives of `F : ν → MvPolynomial (σ ⊕ τ) R` evaluated at `(x, u)`.
- `PaperLib.Matrix.HasVerticalCriticalRank`, `PaperLib.Matrix.HasNonRadialKernel`: projective vertical critical rank `J.rank + 1 < Fintype.card σ` and existence of a non-radial kernel vector for a matrix `J : Matrix ν σ k` over a field `k`.
- `PaperLib.MvPolynomial.minorLinearCombRelaxation`, `PaperLib.Matrix.subsystemRelaxation`, `PaperLib.Matrix.nullVectorChartLocus`: complete-intersection critical-locus relaxations.

**Main results**

- `PaperLib.MvPolynomial.aeval_sumElim_X_C_pderiv_inl`, `PaperLib.MvPolynomial.eval_aeval_sumElim_X_C`, `PaperLib.MvPolynomial.verticalJacobian_apply_eq_eval_pderiv_aeval`, `PaperLib.MvPolynomial.verticalJacobian_mulVec_apply_eq_snd_aeval`: fiber-specialization and dual-number characterizations of `PaperLib.MvPolynomial.verticalJacobian`.
- `PaperLib.MvPolynomial.isHomogeneous_sumAlgEquiv`, `PaperLib.MvPolynomial.sum_X_mul_pderiv_inl_eq_nsmul`, `PaperLib.MvPolynomial.verticalJacobian_mulVec_self`, `PaperLib.MvPolynomial.verticalJacobian_mulVec_self_eq_zero`: Euler's bihomogeneous radial identity and vanishing of `(verticalJacobian F x u).mulVec x` at common zeros.
- `PaperLib.Matrix.hasVerticalCriticalRank_tfae`, `PaperLib.Matrix.hasVerticalCriticalRank_iff_hasNonRadialKernel`, `PaperLib.MvPolynomial.hasVerticalCriticalRank_verticalJacobian_iff_hasNonRadialKernel`, `PaperLib.MvPolynomial.nsmul_eval_eq_zero_of_hasVerticalCriticalRank`: projective vertical critical-rank `List.TFAE` equivalence and hypersurface specialization.
- `PaperLib.Matrix.subsystemRelaxation_eq_zero_of_eq_zero`, `PaperLib.MvPolynomial.minorLinearCombRelaxation_eq_zero_of_forall_eq_zero`, `PaperLib.Matrix.mem_nullVectorChartLocus_of_mulVec_eq_zero`, `PaperLib.Matrix.hasNonRadialKernel_of_mem_nullVectorChartLocus`: vanishing and chart-lifting properties of complete-intersection relaxations via `LinearMap.projectiveChartNormalize`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Affine Zariski Tangent Spaces, Point Derivations, and Taylor Expansions

`PaperLib.RingTheory.Jacobian.ZariskiTangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Jacobian/ZariskiTangent.lean) · 75 public theorems · 12 definitions · 987 lines

For a multivariate polynomial family `g : τ → MvPolynomial σ R` and an affine point `x : σ → R`, `TauCeti.jacobiMatrixAt g x` is the `τ × σ` Jacobian matrix with `(j, i)`-entry `eval x (pderiv i (g j))`, and `TauCeti.affineZeroLocus g` is the common vanishing locus of `g`. This module defines the ideal affine zero locus `Ideal.affineZeroLocus I` bridged to `TauCeti.affineZeroLocus` and `MvPolynomial.zeroLocus`, the point vanishing ideal `MvPolynomial.pointVanishingIdeal x`, the affine Zariski tangent subspace `MvPolynomial.zariskiTangentSubspace g x = LinearMap.ker (TauCeti.jacobiMatrixAt g x).mulVecLin`, the first-order Taylor polynomial `MvPolynomial.firstOrderTaylor x f` and its congruence modulo `(pointVanishingIdeal x) ^ 2`, directional derivatives `MvPolynomial.directionalDerivAt x v`, pointed Leibniz derivations `MvPolynomial.IsPointDerivationAt x D`, canonical `R`-linear equivalences with point derivations and with the cotangent dual `Module.Dual R (pointVanishingIdeal x).Cotangent`, and the univariate Taylor line restriction `MvPolynomial.taylorLinePoly x v f` characterizing tangent vectors modulo `Polynomial.X ^ 2`.

**Main declarations**

- `Ideal.affineZeroLocus`, `Ideal.affineZeroLocus_span_range_eq`, `Ideal.affineZeroLocus_eq_zeroLocus`: ideal affine zero locus in `σ → R` bridged to `TauCeti.affineZeroLocus` and `MvPolynomial.zeroLocus`.
- `MvPolynomial.pointVanishingIdeal`, `MvPolynomial.pointVanishingIdeal_eq_span_X_sub_C`, `MvPolynomial.isMaximal_pointVanishingIdeal`: point vanishing ideal `RingHom.ker (eval x)`, coordinate-shift generation, and maximality over a field.
- `MvPolynomial.zariskiTangentSubspace`, `MvPolynomial.mem_zariskiTangentSubspace_iff_snd_aeval`: affine Zariski tangent subspace `LinearMap.ker (TauCeti.jacobiMatrixAt g x).mulVecLin` and its dual-number characterization over `TrivSqZeroExt R R`.
- `MvPolynomial.firstOrderTaylor`, `MvPolynomial.sub_firstOrderTaylor_mem_pointVanishingIdeal_sq`: first-order multivariate Taylor polynomial at `x` and remainder membership in `𝔪_x ^ 2`.
- `MvPolynomial.directionalDerivAt`, `MvPolynomial.IsPointDerivationAt`, `MvPolynomial.pointDerivationSubmodule`, `MvPolynomial.tangentPointDerivationSubmodule`: directional derivative functional over commutative semirings and point derivations at `x`.
- `MvPolynomial.pointDerivationEquiv`, `MvPolynomial.zariskiTangentPointDerivationEquiv`, `MvPolynomial.pointCotangentDualEquiv`: canonical `R`-linear equivalences between `σ → R` / `zariskiTangentSubspace g x`, point derivations, and `Module.Dual R (pointVanishingIdeal x).Cotangent`.
- `MvPolynomial.taylorLinePoly`, `MvPolynomial.dvd_X_sq_taylorLinePoly_sub`, `MvPolynomial.mem_zariskiTangentSubspace_iff_forall_dvd_X_sq_taylorLinePoly`: univariate Taylor line restriction `f(x + t v)` and the `X ^ 2`-divisibility tangent criterion.
- `MvPolynomial.not_isPointDerivationAt_eval_zero_linearMap`, `MvPolynomial.ne_zero_directionalDerivAt_zero_single`: concrete positive and negative point derivation witnesses on `MvPolynomial (Fin 2) ℚ`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


