# Hsiang Algebra

Area `PaperLib.Algebra.HsiangAlgebra` of DeepMind's PaperLib: 10 modules, 256 public theorems, 69 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 35 | Basic Structure Theory of Metrized and Radial Hsiang Algebras |
| `CliffordSystem` | 15 | Symmetric Clifford Systems and the Radon--Hurwitz Criterion |
| `Defs` | 39 | Metrized Algebras, Hsiang Algebras, Quasicomposition Algebras, and Peirce Structures |
| `Degenerate` | 11 | Classification of Degenerate (Non-Exact) Radial Hsiang Algebras |
| `Exceptional` | 10 | Classification of Killing-Metrized and Exceptional Hsiang Algebras |
| `HiddenJordan` | 36 | The Hidden Rank-Three Euclidean Jordan Algebra of a Normalized Hsiang Algebra |
| `KillingForm` | 31 | Killing Operator, Laplacian Identity, Killing-Metrizability, and Table 1 Arithmetic |
| `Polar` | 56 | Polar Algebras, Mutant Classification, and Elduque--Okubo Eikonal Invariance |
| `PolarSimplicity` | 18 | Polar Metric Uniqueness, Peirce Clifford Operators, and Hidden Jordan Simplicity |
| `RankThreeJordan` | 5 | Rank-Three Simple Euclidean Jordan Dimension Classification and Hidden Jordan Rank |

### Basic Structure Theory of Metrized and Radial Hsiang Algebras

`PaperLib.Algebra.HsiangAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HsiangAlgebra/Basic.lean) · 35 public theorems · 1 definitions · 1,431 lines

Foundational structural theorems for Euclidean metrized commutative real algebras and exact radial Hsiang algebras (`HsiangAlgebra` namespace):

1. **Symmetric metric representation and self-adjointness**:
- `HsiangAlgebra.IsEuclideanMetric.existsUnique_repr`: finite-dimensional Riesz representation for linear functionals under `IsEuclideanMetric`.
- `HsiangAlgebra.IsInvariantMetric.isAdjointPair_mulLeft` and `HsiangAlgebra.IsInvariantMetric.isSymmetric_mulLeft`: symmetry of `LinearMap.mulLeft ℝ x` with respect to an invariant metric.
2. **Idempotent existence in Euclidean metrized commutative algebras**:
- `HsiangAlgebra.exists_cubicForm_ne_zero_of_mul_ne_zero`: complete polarization of the cubic form $u(x) = \frac{1}{6} B(x^2, x)$ shows $u \not\equiv 0$ whenever multiplication is nonzero.
- `HsiangAlgebra.exists_ne_zero_idempotent_of_cubicForm_ne_zero` and `HsiangAlgebra.exists_ne_zero_idempotent_of_mul_ne_zero`: every finite-dimensional commutative Euclidean metrized algebra with nonzero multiplication admits a nonzero idempotent.
3. **Exact radial Hsiang fundamentals and linearized quartic identity**:
- `HsiangAlgebra.IsExactRadialHsiang.quartic_eq`, `HsiangAlgebra.IsExactRadialHsiang.trace_eq_zero`.
- `HsiangAlgebra.quartic_eq_iff_linearized`, `HsiangAlgebra.isExactRadialHsiang_iff_quartic_op`: equivalence between $B(x^2, x^3) = \theta B(x, x) B(x^2, x)$ and the polarized operator law $4 (x^3 \cdot x) + x^2 \cdot x^2 = 3 \theta B(x, x) x^2 + 2 \theta B(x^2, x) x$.
- `HsiangAlgebra.IsExactRadialHsiang.idempotent_norm`: every nonzero idempotent $c$ satisfies $B(c, c) = 1 / \theta$ (and $B(c, c) = 3 / 4$ in the normalized $\theta = 4/3$ case).
4. **Peirce decomposition, dimension formulas, and fusion rules**:
- `HsiangAlgebra.peirce_orthog_of_ne`: distinct Peirce eigenspaces are `B`-orthogonal.
- `HsiangAlgebra.peirce_cubic_on_ortho` and `HsiangAlgebra.peirceEigenspace_one_eq_span`: for a nonzero idempotent $c$ in an exact radial Hsiang algebra, $A_c(1) = \mathbb{R} c$ (`finrank = 1`), and on $c^\perp$ the operator $L_c$ satisfies $(L_c + 1)(4 L_c^2 - 1) = 0$.
- `HsiangAlgebra.peirce_decomp_exactRadialHsiang`, `HsiangAlgebra.peirceDecompEquiv`, `HsiangAlgebra.peirceDimHalf_eq`, and `HsiangAlgebra.finrank_eq_peirceDims`: orthogonal decomposition $A = A_c(1) \oplus A_c(-1) \oplus A_c(-1/2) \oplus A_c(1/2)$ and dimension laws $\dim A_c(1/2) = 2 n_1 + n_2 - 2$ and $\dim A = 3 n_1 + 2 n_2 - 1$.
- `HsiangAlgebra.mul_self_of_mem_peirceNegOne`, `HsiangAlgebra.mul_mem_peirceHalf_of_mem_peirceNegOne_negHalf`, `HsiangAlgebra.mul_add_mem_peirceNegHalf`, `HsiangAlgebra.mul_mem_hidden_of_mem_hidden`, `HsiangAlgebra.peirceNegHalf_cube_formula`, and `HsiangAlgebra.idempotent_of_mem_peirceNegOne`: Peirce multiplication rules, cubic law on $A_c(-1/2)$, closure of $A_c(1) \oplus A_c(-1/2)$, and idempotent generation from $A_c(-1)$.

**Main declarations**

- `HsiangAlgebra.IsEuclideanMetric.existsUnique_repr`, `HsiangAlgebra.IsInvariantMetric.isSymmetric_mulLeft`
- `HsiangAlgebra.exists_cubicForm_ne_zero_of_mul_ne_zero`, `HsiangAlgebra.exists_ne_zero_idempotent_of_cubicForm_ne_zero`, `HsiangAlgebra.exists_ne_zero_idempotent_of_mul_ne_zero`
- `HsiangAlgebra.quartic_eq_iff_linearized`, `HsiangAlgebra.isExactRadialHsiang_iff_quartic_op`, `HsiangAlgebra.IsExactRadialHsiang.idempotent_norm`
- `HsiangAlgebra.peirce_cubic_on_ortho`, `HsiangAlgebra.peirceEigenspace_one_eq_span`, `HsiangAlgebra.peirce_decomp_exactRadialHsiang`, `HsiangAlgebra.peirceDecompEquiv`, `HsiangAlgebra.peirceDimHalf_eq`, `HsiangAlgebra.finrank_eq_peirceDims`
- `HsiangAlgebra.mul_self_of_mem_peirceNegOne`, `HsiangAlgebra.mul_mem_peirceHalf_of_mem_peirceNegOne_negHalf`, `HsiangAlgebra.mul_add_mem_peirceNegHalf`, `HsiangAlgebra.mul_mem_hidden_of_mem_hidden`, `HsiangAlgebra.peirceNegHalf_cube_formula`, `HsiangAlgebra.idempotent_of_mem_peirceNegOne`

**Sources**: [Nadirashvili, Tkachev & Vlăduţ 2014](https://doi.org/10.1090/surv/200), *Nonlinear Elliptic Equations and Nonassociative Algebras*; [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Hsiang 1967](https://doi.org/10.4310/jdg/1214428093), *Remarks on closed minimal submanifolds in the standard Riemannian m-sphere*


### Symmetric Clifford Systems and the Radon--Hurwitz Criterion

`PaperLib.Algebra.HsiangAlgebra.CliffordSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HsiangAlgebra/CliffordSystem.lean) · 15 public theorems · 13 definitions · 1,400 lines

Theory of symmetric Clifford systems relative to real bilinear forms and the complete algebraic proof of the Radon--Hurwitz bound and existence theorem (`HsiangAlgebra` namespace):

1. **Radon--Hurwitz arithmetic specializations**:
- `HsiangAlgebra.radonHurwitz_eq_of_two_pow_mul_odd`: $\rho(2^{4a + b} k) = 8a + 2^b$ for $b \le 3$ and odd $k$.
- `HsiangAlgebra.sub_one_le_radonHurwitz_iff`: for $p > 0$, $p - 1 \le \rho(p)$ holds if and only if $p \in \{1, 2, 4, 8\}$.
2. **Symmetric Clifford systems and Bott mod-$8$ periodicity**:
- `HsiangAlgebra.IsSymmetricCliffordSystem`: $B$-self-adjoint operator families satisfying $P_i P_j + P_j P_i = 2 \delta_{ij} \mathrm{id}_V$.
- `HsiangAlgebra.IsSymmetricCliffordSystem.even_finrank`, `HsiangAlgebra.symmetricCliffordSystem_card_sub_one_le_radonHurwitz`: division-algebra module structures ($\mathbb{C}$, $\mathbb{H}$) and Bott mod-$8$ reduction establishing $2 \mid \dim V$ (for $q \ge 2$) and $q - 1 \le \rho(p)$ when $\dim V = 2p > 0$ and $q > 0$.
- `HsiangAlgebra.exists_symmetricCliffordSystem_of_le_radonHurwitz`, `HsiangAlgebra.exists_isSymmetricCliffordSystem_iff`: Kronecker matrix construction realizing traceless symmetric Clifford systems on $\mathbb{R}^{2p}$ whenever $q - 1 \le \rho(p)$.

**Main declarations**

- `HsiangAlgebra.radonHurwitz_eq_of_two_pow_mul_odd`, `HsiangAlgebra.sub_one_le_radonHurwitz_iff`
- `HsiangAlgebra.IsSymmetricCliffordSystem`, `HsiangAlgebra.isSymmetricCliffordSystem_def`, `HsiangAlgebra.IsSymmetricCliffordSystem.selfAdjoint`, `HsiangAlgebra.IsSymmetricCliffordSystem.anticomm_eq`, `HsiangAlgebra.IsSymmetricCliffordSystem.comp_self`, `HsiangAlgebra.IsSymmetricCliffordSystem.apply_apply_self`, `HsiangAlgebra.IsSymmetricCliffordSystem.comp_anticomm`, `HsiangAlgebra.IsSymmetricCliffordSystem.apply_anticomm`, `HsiangAlgebra.IsSymmetricCliffordSystem.isometry`, `HsiangAlgebra.IsSymmetricCliffordSystem.trace_eq_zero`, `HsiangAlgebra.IsSymmetricCliffordSystem.even_finrank`
- `HsiangAlgebra.symmetricCliffordSystem_card_sub_one_le_radonHurwitz`, `HsiangAlgebra.exists_symmetricCliffordSystem_of_le_radonHurwitz`, `HsiangAlgebra.exists_isSymmetricCliffordSystem_iff`

**Sources**: [Nadirashvili, Tkachev & Vlăduţ 2014](https://doi.org/10.1090/surv/200), *Nonlinear Elliptic Equations and Nonassociative Algebras*; [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Ferus, Karcher & Münzner 1981](https://doi.org/10.1007/bf01219082), *Cliffordalgebren und neue isoparametrische Hyperflächen*; [Radon 1922](https://doi.org/10.1007/bf02940576), *Lineare Scharen orthogonaler Matrizen*; [Hurwitz 1922](https://doi.org/10.1007/bf01448439), *Über die Komposition der quadratischen Formen*


### Metrized Algebras, Hsiang Algebras, Quasicomposition Algebras, and Peirce Structures

`PaperLib.Algebra.HsiangAlgebra.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HsiangAlgebra/Defs.lean) · 39 public theorems · 37 definitions · 632 lines

Flags: 2 formalization caveats

Foundational definitions and structural APIs for nonassociative real algebras equipped with involutions and invariant metrics (`HsiangAlgebra` namespace):

1. **Metrics, involutive invariance, and exactness**:
- `HsiangAlgebra.IsMetric`, `HsiangAlgebra.IsEuclideanMetric`, `HsiangAlgebra.IsInvolutivelyInvariant`, `HsiangAlgebra.IsInvariantMetric`: symmetric nondegenerate / positive-definite bilinear forms satisfying `B (star x) (star y) = B x y` and `B (x * y) z = B x (z * star y)`.
- `HsiangAlgebra.IsExact`: tracelessness `LinearMap.trace ℝ A (LinearMap.mulLeft ℝ x) = 0`.
- `HsiangAlgebra.killingBilinForm`, `HsiangAlgebra.IsKillingMetrized`: Killing trace form $\kappa(x, y) = \mathrm{tr}(L_x L_y)$ and Killing-metrizability.
- `HsiangAlgebra.cubicForm`: associated cubic form $u(x) = \frac{1}{6} B(x \cdot x, x)$.
- `HsiangAlgebra.IsPseudocompositionAlg`, `HsiangAlgebra.IsEikonalAlg`: cubic power laws $(x \cdot x) \cdot x = b(x, x) x$.
- `HsiangAlgebra.IsQuasicompositionAlg`, `HsiangAlgebra.defect`: algebras with involution satisfying $x \cdot (\bar{x} \cdot (x \cdot y)) = B(x, x) (x \cdot y)$ and the defect $\delta(A)$.
2. **Hsiang, polar, mutant, and exceptional algebras**:
- `HsiangAlgebra.IsNonradialHsiang`, `HsiangAlgebra.IsRadialHsiang`, `HsiangAlgebra.IsExactRadialHsiang`, `HsiangAlgebra.IsNormalizedRadialHsiang`: the quartic Hsiang identity with parameter $\theta$ (normalized at $\theta = 4/3$).
- `HsiangAlgebra.IsPolarDecomposition`, `HsiangAlgebra.IsPolarAlg`, `HsiangAlgebra.IsMutantPolarAlg`, `HsiangAlgebra.IsRegularPolarAlg`, `HsiangAlgebra.IsAlgebraIsoToPolar`, `HsiangAlgebra.IsExceptionalHsiangAlg`: $\mathbb{Z}_2$-graded Clifford-type decompositions, mutants ($\dim A_1 = 2 \dim A_0$), and exceptionality (no algebra isomorphism to a polar algebra).
3. **Peirce eigenspaces, hidden Jordan algebra, and Table 1 invariants**:
- `HsiangAlgebra.peirceEigenspace`, `HsiangAlgebra.peirceDimNegOne`, `HsiangAlgebra.peirceDimNegHalf`, `HsiangAlgebra.peirceDimHalf`.
- `HsiangAlgebra.HiddenJordan`, `HsiangAlgebra.hiddenMul`: carrier $B_c = A_c(1) \oplus A_c(-1/2)$ with the modified rank-three Jordan multiplication.
- `HsiangAlgebra.exceptionalPeirceTable`, `HsiangAlgebra.HasHurwitzDimAt`, `HsiangAlgebra.HasHurwitzDim`, `HsiangAlgebra.hurwitzDim`: Table 1 exceptional Peirce dimension triples $(n, n_1, n_2)$ and the Hurwitz dimension $d(A)$ defined by $n_2 = 3 d + 2$.

**Main declarations**

- `HsiangAlgebra.IsMetric`, `HsiangAlgebra.IsEuclideanMetric`, `HsiangAlgebra.IsInvolutivelyInvariant`, `HsiangAlgebra.IsInvariantMetric`, `HsiangAlgebra.IsExact`, `HsiangAlgebra.cubicForm`, `HsiangAlgebra.killingBilinForm`, `HsiangAlgebra.IsKillingMetrized`
- `HsiangAlgebra.IsNonradialHsiang`, `HsiangAlgebra.IsRadialHsiang`, `HsiangAlgebra.IsExactRadialHsiang`, `HsiangAlgebra.IsNormalizedRadialHsiang`
- `HsiangAlgebra.IsPolarDecomposition`, `HsiangAlgebra.IsPolarAlg`, `HsiangAlgebra.IsMutantPolarAlg`, `HsiangAlgebra.IsRegularPolarAlg`, `HsiangAlgebra.IsAlgebraIsoToPolar`, `HsiangAlgebra.IsExceptionalHsiangAlg`
- `HsiangAlgebra.peirceEigenspace`, `HsiangAlgebra.peirceDimNegOne`, `HsiangAlgebra.peirceDimNegHalf`, `HsiangAlgebra.peirceDimHalf`, `HsiangAlgebra.HiddenJordan`, `HsiangAlgebra.hiddenMul`
- `HsiangAlgebra.IsPseudocompositionAlg`, `HsiangAlgebra.IsEikonalAlg`, `HsiangAlgebra.IsQuasicompositionAlg`, `HsiangAlgebra.defect`
- `HsiangAlgebra.exceptionalPeirceTable`, `HsiangAlgebra.HasHurwitzDimAt`, `HsiangAlgebra.HasHurwitzDim`, `HsiangAlgebra.hurwitzDim`

**Sources**: [Nadirashvili, Tkachev & Vlăduţ 2014](https://doi.org/10.1090/surv/200), *Nonlinear Elliptic Equations and Nonassociative Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Hsiang 1967](https://doi.org/10.4310/jdg/1214428093), *Remarks on closed minimal submanifolds in the standard Riemannian m-sphere*; [Elduque 1997](https://doi.org/10.1006/jabr.1997.7071), *Symmetric Composition Algebras*


### Classification of Degenerate (Non-Exact) Radial Hsiang Algebras

`PaperLib.Algebra.HsiangAlgebra.Degenerate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HsiangAlgebra/Degenerate.lean) · 11 public theorems · 2 definitions · 1,455 lines

Complete proof of the degenerate radial Hsiang theorem (Nadirashvili--Tkachev--Vlăduţ, *Nonlinear Elliptic Equations and Nonassociative Algebras*, AMS, 2014, Section 6.6.3): for a finite-dimensional commutative real algebra `A` equipped with a Euclidean invariant metric `B` satisfying the radial Hsiang identity with parameter `θ`, the following are equivalent:

1. `¬ IsExact A` (some left multiplication operator has nonzero trace);
2. `Module.finrank ℝ (algSquareSubmodule A) = 1` (the linear span of products `x * y` is one-dimensional);
3. `∃ ω : A →ₗ[ℝ] ℝ, ω ≠ 0 ∧ ∀ x : A, cubicForm B x = (ω x) ^ 3` (the cubic form is the cube of a nonzero linear functional).

**Main declarations**

- `HsiangAlgebra.algSquareSubmodule`, `HsiangAlgebra.algSquareSubmodule_def`, `HsiangAlgebra.mul_mem_algSquareSubmodule`
- `HsiangAlgebra.exists_maximal_idempotent_of_cubicForm_ne_zero`, `HsiangAlgebra.exists_maximal_idempotent_of_mul_ne_zero`
- `HsiangAlgebra.radialHsiang_iff_linearized`, `HsiangAlgebra.IsRadialHsiang.trace_repr_eq_smul_idempotent`, `HsiangAlgebra.IsRadialHsiang.idempotent_unique_of_not_isExact`
- `HsiangAlgebra.exists_cubicForm_eq_cube_of_finrank_algSquareSubmodule_eq_one`, `HsiangAlgebra.not_isExact_and_finrank_algSquareSubmodule_eq_one_of_cubicForm_eq_cube`, `HsiangAlgebra.finrank_algSquareSubmodule_eq_one_of_not_isExact`, `HsiangAlgebra.degenerate_radialHsiang_tfae`

**Sources**: [Nadirashvili, Tkachev & Vlăduţ 2014](https://doi.org/10.1090/surv/200), *Nonlinear Elliptic Equations and Nonassociative Algebras*


### Classification of Killing-Metrized and Exceptional Hsiang Algebras

`PaperLib.Algebra.HsiangAlgebra.Exceptional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HsiangAlgebra/Exceptional.lean) · 10 public theorems · 0 definitions · 231 lines

Master synthesis theorems combining `Polar`, `RankThreeJordan`, `KillingForm`, and `PolarSimplicity` for finite-dimensional normalized radial Hsiang algebras ($\theta = 4/3$, `HsiangAlgebra` namespace):

1. **Killing-metrizability characterization**:
- `HsiangAlgebra.killingBilinForm_eq_smul_of_isExceptional`: every exceptional normalized radial Hsiang algebra has Killing form proportional to `B` with positive scalar `killingLambda c`.
- `HsiangAlgebra.isKillingMetrized_of_isExceptional`: every exceptional normalized radial Hsiang algebra is Killing-metrized.
- `HsiangAlgebra.isKillingMetrized_iff_exceptional_or_mutant`: a finite-dimensional normalized radial Hsiang algebra with nonzero multiplication is Killing-metrized if and only if it is exceptional or a mutant polar algebra.
2. **Idempotent invariance, Hurwitz dimension, and divisibility by 3**:
- `HsiangAlgebra.peirceDims_eq_of_isExceptional`: Peirce dimensions `(n₁, n₂)` of an exceptional normalized radial Hsiang algebra are independent of the choice of nonzero idempotent.
- `HsiangAlgebra.peirceDimNegHalf_mem_of_isExceptional`: in an exceptional normalized radial Hsiang algebra, `n₂ ∈ {0, 5, 8, 14, 26}`.
- `HsiangAlgebra.exists_hurwitzDim_of_isKillingMetrized`: in a Killing-metrized normalized radial Hsiang algebra with `n₂ > 0` (i.e. not of eikonal/Cartan type), there exists `d ∈ {0, 1, 2, 4, 8}` such that `HasHurwitzDim A d` (i.e. `n₂ = 3 d + 2` for every nonzero idempotent) and `dim A = 3 * (2 * d + 1 + n₁)`.
3. **Exceptional Peirce dimension classification and dimension bound `dim A ≤ 72`**:
- `HsiangAlgebra.peirceDims_mem_exceptionalPeirceTable_of_isExceptional`: every exceptional normalized radial Hsiang algebra has `(dim A, n₁, n₂) ∈ exceptionalPeirceTable` and `dim A ≤ 72`.
- `HsiangAlgebra.finrank_le_seventyTwo_of_isKillingMetrized`: every Killing-metrized normalized radial Hsiang algebra with nonzero multiplication satisfies `dim A ≤ 72`.

**Main declarations**

- `HsiangAlgebra.killingBilinForm_eq_smul_of_isExceptional`
- `HsiangAlgebra.isKillingMetrized_of_isExceptional`
- `HsiangAlgebra.isKillingMetrized_iff_exceptional_or_mutant`
- `HsiangAlgebra.peirceDims_eq_of_isExceptional`
- `HsiangAlgebra.peirceDimNegHalf_mem_of_isExceptional`
- `HsiangAlgebra.finrank_eq_three_mul_of_hasHurwitzDimAt`
- `HsiangAlgebra.exists_hurwitzDim_of_isKillingMetrized`
- `HsiangAlgebra.peirceDims_mem_exceptionalPeirceTable_of_isExceptional`
- `HsiangAlgebra.finrank_le_seventyTwo_of_isExceptional`
- `HsiangAlgebra.finrank_le_seventyTwo_of_isKillingMetrized`

**Sources**: [Nadirashvili, Tkachev & Vlăduţ 2014](https://doi.org/10.1090/surv/200), *Nonlinear Elliptic Equations and Nonassociative Algebras*; [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Tkachev 2020](https://doi.org/10.1090/spmj/1593), *Spectral properties of nonassociative algebras and breaking regularity for nonlinear elliptic type PDEs*; [Tkachev 2020](https://doi.org/10.1016/j.jalgebra.2020.10.022), *The universality of one half in commutative nonassociative algebras with identities*


### The Hidden Rank-Three Euclidean Jordan Algebra of a Normalized Hsiang Algebra

`PaperLib.Algebra.HsiangAlgebra.HiddenJordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HsiangAlgebra/HiddenJordan.lean) · 36 public theorems · 6 definitions · 943 lines

Construction and structural properties of the hidden Euclidean Jordan algebra attached to a nonzero idempotent `c` in a normalized radial Hsiang algebra `(A, *, B)` (`θ = 4/3`, `HsiangAlgebra` namespace):

1. **Hidden multiplication on $A_c(1) \oplus A_c(-1/2)$**:
- `HsiangAlgebra.mem_hidden_iff_exists` and `HsiangAlgebra.mul_c_of_mem_hidden`: canonical decomposition $x = r (2 c) + v$ with $v \in A_c(-1/2)$ and $c \cdot x = 2 B(x, c) c - \frac{1}{2} x$.
- `HsiangAlgebra.hiddenMul_decomp`, `HsiangAlgebra.hiddenMul_mem_hidden`, `HsiangAlgebra.hiddenMul_unit_left`, `HsiangAlgebra.hiddenMul_unit_right`, `HsiangAlgebra.hiddenUnit_norm_sq`, and `HsiangAlgebra.hiddenMul_bilin_assoc`: closure of $A_c(1) \oplus A_c(-1/2)$ under `hiddenMul B c`, two-sided identity $e = 2 c$ with $B(e, e) = 3$, and associativity $B(x \ast y, z) = B(x, y \ast z)$.
2. **Degree-3 Hamilton--Cayley equation and Jordan identity**:
- `HsiangAlgebra.hiddenTrace`, `HsiangAlgebra.hiddenQuadForm`, `HsiangAlgebra.hiddenCubicNorm`: the linear trace $T(x) = B(x, e)$, quadratic invariant $S(x) = \frac{1}{2}(T(x)^2 - B(x, x))$, and cubic norm $N(x) = \frac{1}{6} T(x)^3 - \frac{1}{2} T(x) B(x, x) + \frac{1}{3} B(x \ast x, x)$.
- `HsiangAlgebra.hiddenMul_cubic_identity`: every $x \in A_c(1) \oplus A_c(-1/2)$ satisfies $(x \ast x) \ast x - T(x) (x \ast x) + S(x) x - N(x) e = 0$.
- `HsiangAlgebra.hiddenMul_jordan_identity`: polarization of the cubic Hamilton--Cayley identity combined with metric associativity yields the Jordan law $(x \ast y) \ast (x \ast x) = x \ast (y \ast (x \ast x))$.
3. **Bundled `CommJordan.EuclideanJordanAlgebra` structure and rank bound**:
- `HsiangAlgebra.HiddenJordanAlg`: bundled carrier for $A_c(1) \oplus A_c(-1/2)$ equipped with its canonical `CommJordan.EuclideanJordanAlgebra` instance (`unit = 2 • c`, inner product restricted from `B`).
- `HsiangAlgebra.HiddenJordanAlg.finrank_eq`: $\dim_{\mathbb{R}} \mathbb{B}_c = 1 + n_2(c)$.
- `HsiangAlgebra.HiddenJordanAlg.jordanRank_le_three`: in the finite-dimensional setting, `CommJordan.jordanRank (HiddenJordanAlg h hc hcc) ≤ 3`.
4. **Recovery of the Hsiang product and idempotent transfer**:
- `HsiangAlgebra.hsiang_mul_self_eq_hiddenMul`: $x \cdot x = 2 (x \ast x) - 2 B(x, 2c) x + (B(x, 2c)^2 - B(x, x))(2 c)$.
- `HsiangAlgebra.idempotent_sub_of_jordan_idempotent` and `HsiangAlgebra.HiddenJordanAlg.idempotent_sub_of_norm_sq_one`: any Jordan idempotent $p$ of unit squared length $B(p, p) = 1$ yields a nonzero Hsiang idempotent $p - c$.

**Main declarations**

- `HsiangAlgebra.hiddenMul_mem_hidden`, `HsiangAlgebra.hiddenMul_unit_left`, `HsiangAlgebra.hiddenMul_bilin_assoc`
- `HsiangAlgebra.hiddenTrace`, `HsiangAlgebra.hiddenQuadForm`, `HsiangAlgebra.hiddenCubicNorm`
- `HsiangAlgebra.hiddenMul_cubic_identity`, `HsiangAlgebra.hiddenMul_jordan_identity`
- `HsiangAlgebra.HiddenJordanAlg`, `HsiangAlgebra.HiddenJordanAlg.instEuclideanJordanAlgebra`, `HsiangAlgebra.HiddenJordanAlg.finrank_eq`, `HsiangAlgebra.HiddenJordanAlg.jordanRank_le_three`
- `HsiangAlgebra.hsiang_mul_self_eq_hiddenMul`, `HsiangAlgebra.idempotent_sub_of_jordan_idempotent`

**Sources**: [Nadirashvili, Tkachev & Vlăduţ 2014](https://doi.org/10.1090/surv/200), *Nonlinear Elliptic Equations and Nonassociative Algebras*; [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Tkachev 2020](https://doi.org/10.1016/j.jalgebra.2020.10.022), *The universality of one half in commutative nonassociative algebras with identities*


### Killing Operator, Laplacian Identity, Killing-Metrizability, and Table 1 Arithmetic

`PaperLib.Algebra.HsiangAlgebra.KillingForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HsiangAlgebra/KillingForm.lean) · 31 public theorems · 5 definitions · 1,427 lines

Killing operator calculus, Laplacian of the quartic Hsiang identity, Killing proportionality for normalized radial Hsiang algebras with simple hidden Jordan algebras, and the Radon--Hurwitz arithmetic classification of Table 1 (`HsiangAlgebra` namespace).

**Main declarations**

- **Killing operator & orthonormal-basis identities**: `HsiangAlgebra.killingOp`, `HsiangAlgebra.cubicTraceVec`, `HsiangAlgebra.sum_sq_eq_zero`, `HsiangAlgebra.sum_mul_mul_eq_killingOp`, `HsiangAlgebra.sum_mul_sq_eq_cubicTraceVec`, `HsiangAlgebra.sum_mul_mul_mul_eq_cubicTraceVec`, `HsiangAlgebra.sum_mul_sq_eq_sum_mul_mul_mul`.
- **Laplacian of the quartic Hsiang identity**: `HsiangAlgebra.killingOp_laplacian_identity_exactRadial` and `HsiangAlgebra.killingOp_laplacian_identity`: in the normalized $\theta = 4/3$ case, `killingOp B (x * x) + 2 • (x * killingOp B x) + 3 • cubicTraceVec B x = (dim A + 6) • (x * x)`.
- **Idempotent evaluation & hidden Jordan trace bridge**: `HsiangAlgebra.killingLambda`, `HsiangAlgebra.killingBilinForm_idempotent_self`, `HsiangAlgebra.cubicTraceVec_idempotent`, `HsiangAlgebra.killingOp_idempotent_add_two_mul`, `HsiangAlgebra.killingOp_idempotent_eq_add_negHalf`, `HsiangAlgebra.killingBilinForm_idempotent_peirceNegHalf`, `HsiangAlgebra.killingOp_idempotent_eq_smul`.
- **Killing-metrizability theorem**: `HsiangAlgebra.killingOp_eq_smul_id_of_simple_hiddenJordan`, `HsiangAlgebra.killingBilinForm_eq_smul_of_simple_hiddenJordan`, `HsiangAlgebra.isKillingMetrized_of_simple_hiddenJordan`, `HsiangAlgebra.peirceDims_eq_of_simple_hiddenJordan`.
- **Table 1 Radon--Hurwitz arithmetic classification**: `HsiangAlgebra.radonHurwitzOfVal_add_lt_two_pow`, `HsiangAlgebra.radonHurwitz_le_ten_or_add_lt`, `HsiangAlgebra.exceptionalPeirceTable_length`, `HsiangAlgebra.le_seventyTwo_of_mem_exceptionalPeirceTable`, `HsiangAlgebra.mem_exceptionalPeirceTable_of_radonHurwitz`.

**Sources**: [Nadirashvili, Tkachev & Vlăduţ 2014](https://doi.org/10.1090/surv/200), *Nonlinear Elliptic Equations and Nonassociative Algebras*; [Tkachev 2020](https://doi.org/10.1090/spmj/1593), *Spectral properties of nonassociative algebras and breaking regularity for nonlinear elliptic type PDEs*; [Radon 1922](https://doi.org/10.1007/bf02940576), *Lineare Scharen orthogonaler Matrizen*


### Polar Algebras, Mutant Classification, and Elduque--Okubo Eikonal Invariance

`PaperLib.Algebra.HsiangAlgebra.Polar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HsiangAlgebra/Polar.lean) · 56 public theorems · 3 definitions · 1,438 lines

Structural theory of polar Hsiang algebras, Killing-metrizability and the mutant dichotomy, the Elduque--Okubo invariance theorem for Euclidean eikonal algebras, and Peirce decompositions of polar idempotents (`HsiangAlgebra` namespace).

**Main declarations**

- **Polar decompositions, Clifford systems, exactness, Hsiang identity, and Killing trace**: `HsiangAlgebra.IsPolarDecomposition.inf_eq_bot`, `isCompl`, `finrank_add`, `mul_mem_right`, `mul_mul_left_of_mem`, `exists_symmetricCliffordSystem`, `even_finrank_right`, `radonHurwitz_bound`, `isExact`, `quartic_identity`, `isNormalizedRadialHsiang`, `IsPolarAlg.isNormalizedRadialHsiang`, `IsPolarDecomposition.killingBilinForm_apply`.
- **Mutant polar algebras and Killing-metrizability**: `HsiangAlgebra.IsMutantPolarAlg.finrank_mem`, `finrank_total_mem`, `killingBilinForm_eq`, `isKillingMetrized`, `IsPolarAlg.isKillingMetrized_iff_mutant`, `killingBilinForm_of_algEquiv`, `isKillingMetrized_of_algEquiv`, `isKillingMetrized_iff_of_algEquiv`, `isMutantPolar_of_isAlgebraIsoToPolar_of_isKillingMetrized`.
- **Elduque--Okubo invariance for eikonal algebras and exceptionality**: `HsiangAlgebra.IsEikonalAlg.sq_norm_eq`, `theta_pos`, `isInvariantMetric`, `isExactRadialHsiang`, `not_isAlgebraIsoToPolar`, `isExceptionalHsiangAlg`, `killingBilinForm_eq`, `isKillingMetrized`.
- **Polar idempotents, Peirce multiplicities, and hidden Jordan non-simplicity**: `HsiangAlgebra.IsPolarDecomposition.idempotent_decomp`, `peirceDims`, `hiddenMul_central_idempotent`.

**Sources**: [Nadirashvili, Tkachev & Vlăduţ 2014](https://doi.org/10.1090/surv/200), *Nonlinear Elliptic Equations and Nonassociative Algebras*; [Elduque 1997](https://doi.org/10.1006/jabr.1997.7071), *Symmetric Composition Algebras*; [Tkachev 2020](https://doi.org/10.1016/j.jalgebra.2020.10.022), *The universality of one half in commutative nonassociative algebras with identities*


### Polar Metric Uniqueness, Peirce Clifford Operators, and Hidden Jordan Simplicity

`PaperLib.Algebra.HsiangAlgebra.PolarSimplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HsiangAlgebra/PolarSimplicity.lean) · 18 public theorems · 2 definitions · 1,481 lines

Structural characterization of polar and exceptional normalized radial Hsiang algebras (`HsiangAlgebra` namespace):

1. **Simplicity and metric uniqueness of polar algebras**:
- `HsiangAlgebra.IsPolarDecomposition.invariant_bilin_eq_smul`: every invariant symmetric bilinear form on a finite-dimensional polar algebra is a scalar multiple of the polar metric.
- `HsiangAlgebra.IsNormalizedRadialHsiang.isPolarAlg_iff_isAlgebraIsoToPolar` and `HsiangAlgebra.IsNormalizedRadialHsiang.isMutantPolarAlg_iff_isAlgebraIsoToMutantPolar`: for finite-dimensional normalized radial Hsiang algebras ($\theta = 4/3$), being polar (resp. mutant polar) with respect to the given metric `B` is equivalent to being algebra- isomorphic to a polar (resp. mutant polar) algebra.
2. **Peirce-to-Clifford identities and the Table 1 Radon--Hurwitz bound**:
- `HsiangAlgebra.mul_mul_of_mem_peirceNegOne_negHalf`, `HsiangAlgebra.mul_mem_peirceNegHalf_sup_half`, `HsiangAlgebra.mul_mem_peirceHalf_of_mem_peirceNegOne_half_ortho`, `HsiangAlgebra.mul_mul_of_mem_peirceNegOne_half_ortho`: quadratic actions of $L(u)^2$ for $u \in A_c(-1)$ on $A_c(-1/2)$ and $A_c(1/2)$.
- `HsiangAlgebra.peirceCliffordOp`, `HsiangAlgebra.exists_peirce_symmetricCliffordSystem`, and `HsiangAlgebra.peirce_radonHurwitz_bound`: the symmetric Clifford system on $A_c(-1/2) \oplus A_c(1/2)$ yielding $n_1 - 1 \le \rho(n_1 + n_2 - 1)$.
3. **Hidden Jordan simplicity versus exceptionality**:
- `HsiangAlgebra.mulLeft_cube_eq_of_sq_zero`, `HsiangAlgebra.isPolarDecomposition_of_central_rankOne`, and `HsiangAlgebra.isSimple_hiddenJordan_iff_isExceptional`: a finite-dimensional normalized radial Hsiang algebra with nonzero idempotent `c` is exceptional if and only if its hidden Euclidean Jordan algebra `HiddenJordanAlg h hc hcc` is simple.

**Main declarations**

- `HsiangAlgebra.IsPolarDecomposition.invariant_bilin_eq_smul`, `HsiangAlgebra.IsPolarAlg.invariant_bilin_eq_smul`, `HsiangAlgebra.IsNormalizedRadialHsiang.isPolarAlg_iff_isAlgebraIsoToPolar`, `HsiangAlgebra.IsNormalizedRadialHsiang.isMutantPolarAlg_iff_isAlgebraIsoToMutantPolar`
- `HsiangAlgebra.mul_mem_peirceNegHalf_sup_half`, `HsiangAlgebra.mul_mul_of_mem_peirceNegOne_negHalf`, `HsiangAlgebra.mul_mem_peirceHalf_of_mem_peirceNegOne_half_ortho`, `HsiangAlgebra.mul_mul_of_mem_peirceNegOne_half_ortho`, `HsiangAlgebra.peirceCliffordOp`, `HsiangAlgebra.peirceCliffordOp_apply`, `HsiangAlgebra.peirceCliffordOp_selfAdjoint`, `HsiangAlgebra.peirceCliffordOp_comp_self`, `HsiangAlgebra.peirceCliffordOp_anticomm`, `HsiangAlgebra.exists_peirce_symmetricCliffordSystem`, `HsiangAlgebra.peirce_radonHurwitz_bound`
- `HsiangAlgebra.mulLeft_cube_eq_of_sq_zero`, `HsiangAlgebra.isPolarDecomposition_of_central_rankOne`, `HsiangAlgebra.isPolarAlg_of_central_rankOne`, `HsiangAlgebra.isSimple_hiddenJordan_iff_isExceptional`

**Sources**: [Nadirashvili, Tkachev & Vlăduţ 2014](https://doi.org/10.1090/surv/200), *Nonlinear Elliptic Equations and Nonassociative Algebras*; [Ferus, Karcher & Münzner 1981](https://doi.org/10.1007/bf01219082), *Cliffordalgebren und neue isoparametrische Hyperflächen*; [Tkachev 2020](https://doi.org/10.1016/j.jalgebra.2020.10.022), *The universality of one half in commutative nonassociative algebras with identities*


### Rank-Three Simple Euclidean Jordan Dimension Classification and Hidden Jordan Rank

`PaperLib.Algebra.HsiangAlgebra.RankThreeJordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HsiangAlgebra/RankThreeJordan.lean) · 5 public theorems · 0 definitions · 995 lines

Complete algebraic proof of the Jordan--von Neumann--Wigner dimension theorem for rank-three simple Euclidean Jordan algebras via Peirce decomposition and symmetric Clifford systems, together with its specialization to the hidden Euclidean Jordan algebra of a normalized radial Hsiang algebra (`HsiangAlgebra` namespace):

1. **Rank-three simple Euclidean Jordan dimension theorem**:
- `HsiangAlgebra.exists_hurwitzDim_of_simple_rankThree`: every finite-dimensional simple Euclidean Jordan algebra `J` of Jordan rank `3` has dimension `3 * d + 3` for some Hurwitz dimension `d ∈ {1, 2, 4, 8}`.
2. **Hidden Euclidean Jordan algebra rank-three rigidity**:
- `HsiangAlgebra.HiddenJordanAlg.inner_self_eq_one_or_two_of_isIdempotentElem`: every nontrivial idempotent `p` (`p ≠ 0`, `p ≠ 1`) in `HiddenJordanAlg h hc hcc` satisfies `B p.val p.val = 1` or `B p.val p.val = 2`.
- `HsiangAlgebra.HiddenJordanAlg.jordanRank_eq_three_of_simple`: when `peirceDimNegHalf c > 0` and `HiddenJordanAlg h hc hcc` is simple, its Jordan rank is exactly `3`.
- `HsiangAlgebra.HiddenJordanAlg.inner_self_eq_one_of_isPrimitive_simple`: every primitive idempotent `p` in a simple `HiddenJordanAlg h hc hcc` with `peirceDimNegHalf c > 0` satisfies `B p.val p.val = 1`.
- `HsiangAlgebra.peirceDimNegHalf_eq_of_simple_hiddenJordan`: when `peirceDimNegHalf c > 0` and `HiddenJordanAlg h hc hcc` is simple, `peirceDimNegHalf c = 3 * d + 2` for some `d ∈ {1, 2, 4, 8}`.

**Main declarations**

- `HsiangAlgebra.exists_hurwitzDim_of_simple_rankThree`
- `HsiangAlgebra.HiddenJordanAlg.inner_self_eq_one_or_two_of_isIdempotentElem`
- `HsiangAlgebra.HiddenJordanAlg.jordanRank_eq_three_of_simple`
- `HsiangAlgebra.HiddenJordanAlg.inner_self_eq_one_of_isPrimitive_simple`
- `HsiangAlgebra.peirceDimNegHalf_eq_of_simple_hiddenJordan`

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Nadirashvili, Tkachev & Vlăduţ 2014](https://doi.org/10.1090/surv/200), *Nonlinear Elliptic Equations and Nonassociative Algebras*; [Jordan, von Neumann & Wigner 1934](https://doi.org/10.2307/1968117), *On an Algebraic Generalization of the Quantum Mechanical Formalism*


