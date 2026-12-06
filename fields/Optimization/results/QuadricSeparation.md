# Quadric Separation

Area `PaperLib.Optimization.QuadricSeparation` of DeepMind's PaperLib: 8 modules, 85 public theorems, 7 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineSeparation` | 1 | Proportionality and Affine Reduction for Quadric Zero-Loci |
| `CanonicalForm` | 5 | Affine Canonical Forms of Real Inhomogeneous Quadrics |
| `Characterization` | 2 | Separation Characterization of Real Quadric Sublevel Sets |
| `Defs` | 42 | Level-Set Separation of Quadrics, Equality $\mathcal{S}$-Lemma, and Joint Numerical Range |
| `JointRange` | 3 | Joint Numerical Range Convexity and Two-Quadric $\mathcal{S}$-Procedure |
| `PseudoinverseMin` | 25 | Unconstrained Local-to-Global Quadratic Optimality and Moore–Penrose Pseudoinverse Minima |
| `SublevelPreconnected` | 5 | Topological Preconnectedness of Canonical Quadric Sublevel Sets |
| `ZeroSeparationSymmetry` | 2 | Canonical Affine Zero-Level Separation and Separation Symmetry |

### Proportionality and Affine Reduction for Quadric Zero-Loci

`PaperLib.Optimization.QuadricSeparation.AffineSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuadricSeparation/AffineSeparation.lean) · 1 public theorems · 2 definitions · 1,196 lines

This module establishes the zero-level proportionality reduction of Nguyen and Sheu (2020) for real inhomogeneous quadratic forms `Matrix.inhomogQuad A a a₀ x = x ⬝ᵥ A *ᵥ x + 2 * (a ⬝ᵥ x) + a₀` on `Fin n → ℝ`:

- **Proportionality reduction (`Matrix.separatesSet_zero_iff_exists_smul_and_affine`, Nguyen–Sheu 2020, Theorem 2.4)**: `{g = 0}` separates `{f = 0}` if and only if `B = lam • A` for some `lam : ℝ` and the affine function `g - lam • f` separates `{f = 0}`.

**Main declarations**

- `Matrix.separatesSet_zero_iff_exists_smul_and_affine`: proportionality and affine-separation reduction for `{g = 0}` separating `{f = 0}`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Pólik & Terlaky 2007](https://doi.org/10.1137/s003614450444614x), *A Survey of the S-Lemma*; [Beck & Eldar 2006](https://doi.org/10.1137/050644471), *Strong Duality in Nonconvex Quadratic Optimization with Two Quadratic Constraints*


### Affine Canonical Forms of Real Inhomogeneous Quadrics

`PaperLib.Optimization.QuadricSeparation.CanonicalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuadricSeparation/CanonicalForm.lean) · 5 public theorems · 2 definitions · 616 lines

For finite-dimensional real inhomogeneous quadratic forms `Matrix.inhomogQuad A a a₀ x = x ⬝ᵥ A *ᵥ x + 2 * (a ⬝ᵥ x) + a₀` with symmetric `A`, this module establishes the affine classification into two canonical normal forms via real orthogonal spectral diagonalization (`Matrix.IsHermitian.eigenvectorBasis`), rescaling nonzero eigenvalues to `±1`, completing the square, and reducing any remaining linear tail on the nullspace:

1. **Canonical normal forms**: `PaperLib.Optimization.QuadricSeparation.signedDiagQuad k m c` (`-∑_{i < k} yᵢ² + ∑_{k ≤ i < m} yᵢ² + c`) and `PaperLib.Optimization.QuadricSeparation.signedDiagLinearQuad k m` (`-∑_{i < k} yᵢ² + ∑_{k ≤ i < m} yᵢ² + y_m` for `m < n`) on `Fin n → ℝ`, with definitional and evaluation lemmas.
2. **Affine classification (`PaperLib.Optimization.QuadricSeparation.exists_affineEquiv_inhomogQuad_canonicalForm`)**: every `Matrix.inhomogQuad A a a₀` (`A.IsSymm`) on `Fin n → ℝ` is equivalent under an invertible real affine transformation `e : (Fin n → ℝ) ≃ᵃ[ℝ] (Fin n → ℝ)` to either:
- `signedDiagQuad k m c` for some `k ≤ m ≤ n` and `c : ℝ`; or
- `signedDiagLinearQuad k m` for some `k ≤ m < n`.

**Main declarations**

- `PaperLib.Optimization.QuadricSeparation.signedDiagQuad`, `PaperLib.Optimization.QuadricSeparation.signedDiagQuad_def`, `PaperLib.Optimization.QuadricSeparation.signedDiagQuad_apply`, `PaperLib.Optimization.QuadricSeparation.signedDiagLinearQuad`, `PaperLib.Optimization.QuadricSeparation.signedDiagLinearQuad_def`, `PaperLib.Optimization.QuadricSeparation.signedDiagLinearQuad_apply`: canonical quadratic normal forms on `Fin n → ℝ`.
- `PaperLib.Optimization.QuadricSeparation.exists_affineEquiv_inhomogQuad_canonicalForm`: two-case affine classification of real symmetric inhomogeneous quadratic forms on `Fin n → ℝ`.

**Literature-linked results**

- *theorem, close match* — Reduces real symmetric inhomogeneous quadratic forms via congruence and translation to two canonical diagonal-linear normal forms. (1 declaration; Pólik & Terlaky 2007; Dines 1941)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Pólik & Terlaky 2007](https://doi.org/10.1137/s003614450444614x), *A Survey of the S-Lemma*; [Dines 1941](https://doi.org/10.1090/s0002-9904-1941-07494-x), *On the mapping of quadratic forms*


### Separation Characterization of Real Quadric Sublevel Sets

`PaperLib.Optimization.QuadricSeparation.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuadricSeparation/Characterization.lean) · 2 public theorems · 1 definitions · 1,094 lines

This module establishes the affine pullback of real inhomogeneous quadratic forms and the canonical hyperplane separation characterization of strict quadric sublevel sets `{x | f x < 0}` on `Fin n → ℝ` (Nguyen and Sheu 2019, Theorem 1):

1. **Affine pullback (`Matrix.inhomogQuad_comp_affineEquiv`)**: composing a symmetric inhomogeneous quadratic form with an invertible real affine map produces another symmetric inhomogeneous quadratic form.
2. **Hyperplane separation of strict sublevel sets (`Matrix.separatesSet_lt_zero_iff_canonical`, Nguyen–Sheu 2019, Theorem 1)**: `{g = 0}` separates `{f < 0}` if and only if in a common affine coordinate system `f` has the single-negative-axis hyperbolic form `-y₀² + ∑_{1 ≤ i < m} yᵢ² + θ` (`1 ≤ m ≤ n`, `0 ≤ θ`), `g` is affine `∑_{i < m} βᵢ yᵢ + β₀` with `β₀ ≠ 0`, and `f ≥ 0` on `{g = 0}`.

**Main declarations**

- `Matrix.inhomogQuad_comp_affineEquiv`: affine pullback of a symmetric inhomogeneous quadric.
- `Matrix.separatesSet_lt_zero_iff_canonical`: canonical characterization of `{g = 0}` separating `{f < 0}`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Pólik & Terlaky 2007](https://doi.org/10.1137/s003614450444614x), *A Survey of the S-Lemma*; [Beck & Eldar 2006](https://doi.org/10.1137/050644471), *Strong Duality in Nonconvex Quadratic Optimization with Two Quadratic Constraints*


### Level-Set Separation of Quadrics, Equality $\mathcal{S}$-Lemma, and Joint Numerical Range

`PaperLib.Optimization.QuadricSeparation.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuadricSeparation/Defs.lean) · 42 public theorems · 2 definitions · 915 lines

For real-valued functions and finite-dimensional inhomogeneous real quadratic forms `Matrix.inhomogQuad Q b c`, this module develops the level-set separation theory of Nguyen, Chu, and Sheu, the geometric characterization of the $\mathcal{S}$-lemma with equality, and the link between level-set separation and planar non-convexity of the joint numerical range:

1. **Two-side Slater condition**: `Matrix.HasTwoSideSlater g` asserts `(∃ y, g y < 0) ∧ (∃ z, 0 < g z)`, with invariance under negation, nonzero scalar multiplication, equivalences, and affine equivalences.
2. **Level-set separation**: `Matrix.SeparatesSet g S` asserts that `S` admits a partition into nonempty subsets `Lneg` and `Lpos` on which `g u * g v < 0` for all `u ∈ Lneg` and `v ∈ Lpos`. Equivalently, `S` is disjoint from `{x | g x = 0}` and `g` attains both strictly negative and strictly positive values on `S`. We establish topological disconnectedness of `S` when `g` is continuous on `S`, invariance under nonzero scalings and equivalences, congruence on zero-level sets, and preservation under nondegenerate linear combinations `η * f + θ * g` on `{x | σ * f x = 0}`.
3. **Geometric $\mathcal{S}$-lemma with equality**: Under `Matrix.HasTwoSideSlater (Matrix.inhomogQuad B b b₀)` for symmetric matrices `A, B`, the implication `∀ x, inhomogQuad B b b₀ x = 0 → 0 ≤ inhomogQuad A a a₀ x` holds without any global Lagrange multiplier `lam : ℝ` satisfying `0 ≤ inhomogQuad A a a₀ x + lam * inhomogQuad B b b₀ x` if and only if `inhomogQuad B b b₀` separates `{x | inhomogQuad A a a₀ x < 0}` (`Matrix.sLemma_equality_sep_iff`).
4. **Joint numerical range and rotated level-set separation**: for functions `f g : ι → ℝ` with planar range `Set.range (fun x ↦ ![f x, g x]) : Set (Fin 2 → ℝ)`, non-convexity whenever a shifted level set separates the other (`Matrix.not_convex_jointQuadRange_of_separatesSet`), and the converse existence of a shifted and rotated level-set separation whenever the range fails to be convex (`Matrix.exists_rotated_separatesSet_of_not_convex_jointQuadRange`).
5. **Concrete `Fin 2` witnesses**: explicit two-dimensional inhomogeneous quadratic witnesses exercising positive separation, failure of separation on disjoint level sets, and necessity of `Matrix.HasTwoSideSlater` in the equality $\mathcal{S}$-lemma.

**Main declarations**

- `Matrix.HasTwoSideSlater`, `Matrix.hasTwoSideSlater_def`, `Matrix.hasTwoSideSlater_iff`, `Matrix.HasTwoSideSlater.exists_lt_zero`, `Matrix.HasTwoSideSlater.exists_pos`, `Matrix.HasTwoSideSlater.neg`, `Matrix.HasTwoSideSlater.const_mul_iff`, `Matrix.HasTwoSideSlater.comp_equiv`, `Matrix.HasTwoSideSlater.comp_affineEquiv`, `Matrix.hasTwoSideSlater_inhomogQuad_neg_iff`: two-side Slater strict sign condition.
- `Matrix.SeparatesSet`, `Matrix.separatesSet_def`, `Matrix.separatesSet_iff`, `Matrix.separatesSet_iff_inter_eq_empty`, `Matrix.separatesSet_iff_exists_mul_neg`, `Matrix.SeparatesSet.nonempty`, `Matrix.SeparatesSet.hasTwoSideSlater`, `Matrix.SeparatesSet.disjoint_zero`, `Matrix.SeparatesSet.inter_zero_eq_empty`, `Matrix.SeparatesSet.subset_compl_of_eq_zero`, `Matrix.SeparatesSet.ne_zero_of_mem`, `Matrix.SeparatesSet.mono_of_disjoint`, `Matrix.SeparatesSet.not_isPreconnected`, `Matrix.separatesSet_neg_left`, `Matrix.separatesSet_const_mul_left`, `Matrix.separatesSet_preimage_equiv`, `Matrix.separatesSet_affineEquiv_iff`, `Matrix.separatesSet_congr`, `Matrix.separatesSet_zero_congr`, `Matrix.separatesSet_sub_mul_zero_iff`, `Matrix.separatesSet_add_mul_zero_iff`, `Matrix.separatesSet_linear_comb_zero_iff`, `Matrix.separatesSet_linear_comb_zero`: level-set separation predicate and algebraic/topological properties.
- `Matrix.SeparatesSet.nonneg_and_not_exists_add_mul_nonneg`, `Matrix.sLemma_equality_sep_iff`, `Matrix.sLemma_equality_iff_of_not_separatesSet`: geometric $\mathcal{S}$-lemma with equality.
- `Matrix.not_convex_jointQuadRange_of_separatesSet`, `Matrix.not_convex_jointQuadRange_of_separatesSet_symm`, `Matrix.not_convex_jointQuadRange_of_separatesSet_or`, `Matrix.exists_rotated_separatesSet_of_not_convex_jointQuadRange`, `Matrix.not_convex_jointQuadRange_iff_exists_rotated_separatesSet`: rotated level-set separation characterization of planar joint-range non-convexity on `Set.range fun x ↦ ![f x, g x]`.
- `Matrix.exists_separatesSet_and_sLemma_equality_witness_fin_two`, `Matrix.exists_not_separatesSet_disjoint_witness_fin_two`, `Matrix.exists_sLemma_equality_slater_sharpness_fin_two`: concrete `Fin 2` witnesses.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Pólik & Terlaky 2007](https://doi.org/10.1137/s003614450444614x), *A Survey of the S-Lemma*; [Gutkin, Jonckheere & Karow 2003](https://doi.org/10.1016/j.laa.2003.06.011), *Convexity of the joint numerical range: topological and differential geometric viewpoints*; [Li & Poon 2000](https://doi.org/10.1137/s0895479898343516), *Convexity of the Joint Numerical Range*; [Beck & Eldar 2006](https://doi.org/10.1137/050644471), *Strong Duality in Nonconvex Quadratic Optimization with Two Quadratic Constraints*


### Joint Numerical Range Convexity and Two-Quadric $\mathcal{S}$-Procedure

`PaperLib.Optimization.QuadricSeparation.JointRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuadricSeparation/JointRange.lean) · 3 public theorems · 0 definitions · 830 lines

For finite-dimensional real inhomogeneous quadratic forms `Matrix.inhomogQuad A a a₀ x = x ⬝ᵥ A *ᵥ x + 2 * (a ⬝ᵥ x) + a₀` on `Fin n → ℝ`, this module establishes:

1. **Convexity of the joint numerical range (`Matrix.convex_jointQuadRange_of_linearIndependent`, Flores-Bazán and Opazo 2016, Theorem 4.16; Nguyen, Chu, and Sheu 2020, Theorem 4.2)**: when `{A₁, A₂}` is linearly independent over `ℝ`, the planar joint range `Set.range fun x ↦ ![inhomogQuad A₁ a a₀ x, inhomogQuad A₂ b b₀ x]` in `Fin 2 → ℝ` is convex.
2. **Level-set separation characterization of non-convex joint range (`Matrix.not_convex_jointQuadRange_iff_level_separates`, Nguyen, Chu, and Sheu 2020, Theorem 3.1)**: `Set.range fun x ↦ ![inhomogQuad A₁ a a₀ x, inhomogQuad A₂ b b₀ x]` fails to be convex if and only if there exist `α, β : ℝ` such that `{f₂ = β}` separates `{f₁ = α}` or `{f₁ = α}` separates `{f₂ = β}`.
3. **$\mathcal{S}$-procedure for two linearly independent quadrics (`Matrix.sProcedure_two_quad_eq_iff`)**: when `{A₁, A₂}` is linearly independent over `ℝ`, the implication `f₁(x) - z₀ = 0 ∧ f₂(x) - z₁ = 0 → z₀² + z₁² - γ ≥ 0` holds for all `(x, z)` if and only if there exist multipliers `α, β : ℝ` such that `z₀² + z₁² - γ + α (f₁(x) - z₀) + β (f₂(x) - z₁) ≥ 0` for all `(x, z)`.

**Main declarations**

- `Matrix.convex_jointQuadRange_of_linearIndependent`: convexity of the joint numerical range under linear independence of the two symmetric quadratic matrices.
- `Matrix.not_convex_jointQuadRange_iff_level_separates`: exact shifted level-set separation characterization of planar non-convexity of the joint numerical range.
- `Matrix.sProcedure_two_quad_eq_iff`: exact multiplier $\mathcal{S}$-procedure for two linearly independent quadratic equality constraints with convex Euclidean norm-squared objective.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Gutkin, Jonckheere & Karow 2003](https://doi.org/10.1016/j.laa.2003.06.011), *Convexity of the joint numerical range: topological and differential geometric viewpoints*; [Li & Poon 2000](https://doi.org/10.1137/s0895479898343516), *Convexity of the Joint Numerical Range*; [Brickman 1961](https://doi.org/10.1090/s0002-9939-1961-0122827-1), *On the Field of Values of a Matrix*; [Dines 1941](https://doi.org/10.1090/s0002-9904-1941-07494-x), *On the mapping of quadratic forms*


### Unconstrained Local-to-Global Quadratic Optimality and Moore–Penrose Pseudoinverse Minima

`PaperLib.Optimization.QuadricSeparation.PseudoinverseMin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuadricSeparation/PseudoinverseMin.lean) · 25 public theorems · 0 definitions · 653 lines

For finite-dimensional real inhomogeneous quadratic forms `Matrix.inhomogQuad A a a₀ x = x ⬝ᵥ A *ᵥ x + 2 * (a ⬝ᵥ x) + a₀`, this module establishes the stationary-point Taylor expansion, unconstrained local-to-global optimality, Moore–Penrose pseudoinverse (`Matrix.pinv`) minimum and minimizer-set characterizations, nullspace affine parametrization of zero-minimum level sets, and global nonnegativity, strict positivity, and zero-locus emptiness criteria:

1. **Stationary-point quadratic expansion and local-to-global optimality**: at any stationary point `A *ᵥ x₀ + a = 0` of a symmetric matrix `A`, `inhomogQuad A a a₀` evaluates to `a ⬝ᵥ x₀ + a₀` and expands globally as `inhomogQuad A a a₀ x₀ + (x - x₀) ⬝ᵥ A *ᵥ (x - x₀)`. Every unconstrained local minimizer `x₀` forces `A.PosSemidef` (hence global convexity on `Set.univ`), `A *ᵥ x₀ + a = 0`, and global optimality of `x₀`; consequently, under `Matrix.HasTwoSideSlater`, no zero of `inhomogQuad A a a₀` can be a local minimizer.
2. **Moore–Penrose pseudoinverse minima and nullspace affine parametrization**: range-identity `A *ᵥ (A.pinv *ᵥ a) = a` whenever `a ∈ Set.range A.mulVec`, closed-form infimum `sInf (Set.range (inhomogQuad A a a₀)) = a₀ - a ⬝ᵥ A.pinv *ᵥ a` when `A.PosSemidef` and `a ∈ Set.range A.mulVec`, identification of the global minimizer set with the affine kernel coset `{x | A *ᵥ x + a = 0} = {x | ∃ u, A *ᵥ u = 0 ∧ x = -(A.pinv *ᵥ a) + u}`, universal existence of finite nullspace basis matrices (`Matrix.exists_isNullspaceMatrix`), and range parametrization of `{x | inhomogQuad A a a₀ x = 0}` when the minimum value vanishes.
3. **Global nonnegativity, strict positivity, and empty zero-level sets**: exact characterizations of `∀ x, 0 ≤ inhomogQuad A a a₀ x`, `∀ x, 0 < inhomogQuad A a a₀ x`, `{x | inhomogQuad A a a₀ x = 0} = ∅`, and `¬ HasTwoSideSlater` via `A.PosSemidef`, `a ∈ Set.range A.mulVec`, and the Schur-complement scalar `a₀ - a ⬝ᵥ A.pinv *ᵥ a`.
4. **Concrete `Fin 2` witnesses**: explicit singular positive-semidefinite `2 × 2` witnesses `A = Matrix.diagonal ![1, 0]` exhibiting both an attained minimum along a one-dimensional affine line of minimizers and unboundedness below when `a ∉ Set.range A.mulVec`.

**Main declarations**

- `Matrix.inhomogQuad_eq_add_dotProduct_of_mulVec_add_eq_zero`, `Matrix.posSemidef_and_mulVec_add_eq_zero_of_isLocalMin_inhomogQuad`, `Matrix.convexOn_univ_inhomogQuad_of_posSemidef`, `Matrix.not_isLocalMin_inhomogQuad_zero_of_hasTwoSideSlater`: stationary-point expansion, local-to-global optimality, global convexity, and two-side Slater local-minimum exclusion.
- `Matrix.mulVec_pinv_mulVec_of_mem_range`, `Matrix.mulVec_neg_pinv_add_eq_zero`, `Matrix.inhomogQuad_neg_pinv_mulVec`, `Matrix.sub_dotProduct_pinv_le_inhomogQuad`, `Matrix.bddBelow_range_inhomogQuad_of_posSemidef`, `Matrix.sInf_range_inhomogQuad_eq`, `Matrix.inhomogQuad_eq_sub_dotProduct_pinv_iff`, `Matrix.argmin_inhomogQuad_eq_setOf_mulVec_add_eq_zero`, `Matrix.setOf_mulVec_add_eq_zero_eq_neg_pinv_add_ker`, `Matrix.setOf_inhomogQuad_eq_zero_eq_setOf_mulVec_add_eq_zero`, `Matrix.exists_isNullspaceMatrix`, `Matrix.setOf_inhomogQuad_eq_zero_eq_range_nullspace`: Moore–Penrose pseudoinverse calculus, global minimum value, minimizer set, and nullspace parametrization.
- `Matrix.forall_nonneg_inhomogQuad_iff`, `Matrix.forall_pos_inhomogQuad_iff`, `Matrix.continuous_inhomogQuad`, `Matrix.setOf_inhomogQuad_eq_zero_eq_empty_iff_forall_pos_or_neg`, `Matrix.setOf_inhomogQuad_eq_zero_eq_empty_iff`, `Matrix.not_hasTwoSideSlater_iff`, `Matrix.not_hasTwoSideSlater_inhomogQuad_iff`: global sign and zero-locus characterizations.
- `Matrix.exists_singular_posSemidef_inhomogQuad_min_fin_two`, `Matrix.exists_singular_posSemidef_not_bddBelow_fin_two`: concrete `Fin 2` witnesses for singular positive-semidefinite quadratics.

**Sources**: [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Penrose 1955](https://doi.org/10.1017/s0305004100030401), *A generalized inverse for matrices*; [Pólik & Terlaky 2007](https://doi.org/10.1137/s003614450444614x), *A Survey of the S-Lemma*


### Topological Preconnectedness of Canonical Quadric Sublevel Sets

`PaperLib.Optimization.QuadricSeparation.SublevelPreconnected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuadricSeparation/SublevelPreconnected.lean) · 5 public theorems · 0 definitions · 728 lines

For the affine canonical normal forms of real inhomogeneous quadratic functions on `Fin n → ℝ` (`PaperLib.Optimization.QuadricSeparation.signedDiagQuad` and `PaperLib.Optimization.QuadricSeparation.signedDiagLinearQuad` defined in `PaperLib.Optimization.QuadricSeparation.CanonicalForm`), this module proves topological preconnectedness (`IsPreconnected {x | f x < 0}`) for every canonical form except the single negative-axis hyperbolic case `k = 1, 0 ≤ c`:

1. **Multi-negative-axis quadratic forms (`2 ≤ k ≤ m ≤ n`)**: `Matrix.isPreconnected_setOf_signedDiagQuad_lt_zero_of_two_le`, via radial projection onto a sphere in the first `k` coordinates and spherical path-connectedness (`Matrix.joinedIn_negBlock_sphere`).
2. **Single-negative-axis hyperbolic form with negative constant (`k = 1, c < 0`)**: `Matrix.isPreconnected_setOf_signedDiagQuad_lt_zero_of_neg_const`, via piecewise-linear paths through the origin.
3. **Positive semidefinite diagonal quadratic form (`k = 0`)**: `Matrix.isPreconnected_setOf_signedDiagQuad_lt_zero_of_psd`, by convexity of `{x | f x < 0}`.
4. **Quadratic-plus-linear canonical form (`k ≤ m`, `m + 1 ≤ n`)**: `Matrix.isPreconnected_setOf_signedDiagLinearQuad_lt_zero`, by shifting the free linear coordinate `x_m` to a common negative level and interpolating linearly.

**Main declarations**

- `Matrix.joinedIn_negBlock_sphere`: path-connectedness of Euclidean spheres in negative-axis coordinates when `2 ≤ k ≤ n`.
- `Matrix.isPreconnected_setOf_signedDiagQuad_lt_zero_of_two_le`: preconnectedness of `{x | signedDiagQuad k m c x < 0}` for `2 ≤ k ≤ m ≤ n`.
- `Matrix.isPreconnected_setOf_signedDiagQuad_lt_zero_of_neg_const`: preconnectedness of `{x | signedDiagQuad 1 m c x < 0}` for `1 ≤ m ≤ n` and `c < 0`.
- `Matrix.isPreconnected_setOf_signedDiagQuad_lt_zero_of_psd`: preconnectedness of `{x | signedDiagQuad 0 m c x < 0}`.
- `Matrix.isPreconnected_setOf_signedDiagLinearQuad_lt_zero`: preconnectedness of `{x | signedDiagLinearQuad k m x < 0}` for `k ≤ m` and `m + 1 ≤ n`.

**Literature-linked results**

- *theorem, narrower than source* — Establishes preconnectedness of strict sublevel sets for canonical signed diagonal and diagonal-linear quadratic forms. (3 declarations; Gutkin, Jonckheere & Karow 2003; Pólik & Terlaky 2007)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Gutkin, Jonckheere & Karow 2003](https://doi.org/10.1016/j.laa.2003.06.011), *Convexity of the joint numerical range: topological and differential geometric viewpoints*; [Pólik & Terlaky 2007](https://doi.org/10.1137/s003614450444614x), *A Survey of the S-Lemma*


### Canonical Affine Zero-Level Separation and Separation Symmetry

`PaperLib.Optimization.QuadricSeparation.ZeroSeparationSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuadricSeparation/ZeroSeparationSymmetry.lean) · 2 public theorems · 0 definitions · 712 lines

This module establishes two core structural properties of zero-level separation for real inhomogeneous quadratic forms `Matrix.inhomogQuad A a a₀ x = x ⬝ᵥ A *ᵥ x + 2 * (a ⬝ᵥ x) + a₀` on `Fin n → ℝ` (Nguyen and Sheu 2020, Lemma 2.5 and Theorem 2.8):

- **Canonical affine zero-level separation (`Matrix.separatesSet_zero_of_isAffine_iff_canonical`, Nguyen–Sheu 2020, Lemma 2.5)**: When `g(x) = 2 b ⬝ᵥ x + b₀` is affine, `{g = 0}` separates `{f = 0}` if and only if in a common affine coordinate system `s * f` (`s ∈ {1, -1}`) has the single-negative-axis normal form `-y₀² + ∑_{1 ≤ i < m} yᵢ² + θ` with `θ > 0`, `g` has the affine form `∑_{i < m} βᵢ yᵢ + β₀` with `β₀ ≠ 0` (meaning the coefficient of `y₀` is nonzero), and `s * f > 0` holds everywhere on `{g = 0}`.
- **Symmetry of zero-level separation (`Matrix.separatesSet_zero_symm_of_ne_zero`, Nguyen–Sheu 2020, Theorem 2.8)**: For two nonzero quadratic forms `f` and `g` (`A ≠ 0` and `B ≠ 0`), `{g = 0}` separates `{f = 0}` implies `{f = 0}` separates `{g = 0}`.

**Main declarations**

- `Matrix.separatesSet_zero_of_isAffine_iff_canonical`: canonical affine-coordinate characterization for an affine hyperplane separating a quadric zero-locus.
- `Matrix.separatesSet_zero_symm_of_ne_zero`: symmetry of zero-level separation for pairs of nonzero quadratic forms.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Pólik & Terlaky 2007](https://doi.org/10.1137/s003614450444614x), *A Survey of the S-Lemma*; [Beck & Eldar 2006](https://doi.org/10.1137/050644471), *Strong Duality in Nonconvex Quadratic Optimization with Two Quadratic Constraints*


