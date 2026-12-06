# Jacobi Continued Fraction

Area `PaperLib.Probability.JacobiContinuedFraction` of DeepMind's PaperLib: 4 modules, 157 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 34 | Stolz Cones, Cauchy Transform Analyticity, Atom Detection, and Compact Determinacy |
| `ContinuedFraction` | 33 | Finite Jacobi Continued Fractions, Associated Polynomials, and Convergence |
| `GaussQuadrature` | 25 | Jacobi Matrix Spectral Measures, Gauss Quadrature, and Markov's Theorem |
| `Orthogonal` | 65 | Orthogonal Polynomials, Jacobi Coefficients, Uniqueness, and Sharp Bounds |

### Stolz Cones, Cauchy Transform Analyticity, Atom Detection, and Compact Determinacy

`PaperLib.Probability.JacobiContinuedFraction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JacobiContinuedFraction/Basic.lean) · 34 public theorems · 1 definitions · 482 lines

This module develops foundational analytic properties of the Cauchy transform `G_μ(z) = ∫ t, (z - t)⁻¹ ∂μ` on the complex plane and upper half-plane Stolz cones `Γ_α(r) = {z : ℂ | 0 < z.im ∧ |z.re - r| < α * z.im}`, together with a compact-support moment-determinacy bridge:

1. **Upper half-plane Stolz cones** (`ProbabilityTheory.uhpStolzCone`): openness, convexity, nonemptiness for positive aperture, emptiness for nonpositive aperture, and identification at `r = 0` with `ProbabilityTheory.uhpTruncCone α 0`.
2. **Topological support and off-support analyticity**: characterization of `μ.support` as the complement of the union of all `μ`-null open sets, and holomorphy (`DifferentiableOn` and `AnalyticOnNhd`) of `cauchyTransform μ` on `((↑) '' μ.support)ᶜ` for every finite Borel measure `μ`.
3. **Half-plane mapping**: `cauchyTransform μ` maps `ℂ⁺` into `ℂ⁻` and `ℂ⁻` into `ℂ⁺` for every nonzero finite measure `μ`.
4. **Non-tangential limit at infinity**: `ξ * cauchyTransform μ ξ → 1` along `uhpStolzCone α 0` both with respect to `Filter.cocompact ℂ ⊓ 𝓟 (uhpStolzCone α 0)` and `Filter.comap Complex.im atTop ⊓ 𝓟 (uhpStolzCone α 0)`.
5. **Stolz-cone atom detection**: for every finite Borel measure `μ` on `ℝ`, every `α > 0`, and every `r : ℝ`, `(ξ - r) * cauchyTransform μ ξ → μ.real {r}` as `ξ → r` within `uhpStolzCone α r`, proved via dominated convergence with kernel bound `√(α ^ 2 + 1)`.
6. **Compact-support moment determinacy**: convenience bridges linking `IsCompact μ.support` (and compact concentration `μ Kᶜ = 0`) to `ProbabilityTheory.IsMomentDeterminate`.

**Main declarations**

- `ProbabilityTheory.uhpStolzCone`, `ProbabilityTheory.uhpStolzCone_def`, `ProbabilityTheory.mem_uhpStolzCone_iff`, `ProbabilityTheory.uhpStolzCone_subset_upperHalfPlaneSet`, `ProbabilityTheory.isOpen_uhpStolzCone`, `ProbabilityTheory.convex_uhpStolzCone`, `ProbabilityTheory.uhpStolzCone_nonempty`, `ProbabilityTheory.uhpStolzCone_eq_empty_of_nonpos`, `ProbabilityTheory.uhpStolzCone_zero_eq_uhpTruncCone`
- `ProbabilityTheory.support_eq_compl_sUnion_open_measure_zero`, `ProbabilityTheory.differentiableOn_cauchyTransform_compl_support`, `ProbabilityTheory.analyticOnNhd_cauchyTransform_compl_support`
- `ProbabilityTheory.im_cauchyTransform_pos_of_neg`, `ProbabilityTheory.cauchyTransform_ne_zero_of_im_lt_zero`, `ProbabilityTheory.cauchyTransform_ne_zero_of_im_ne_zero`, `ProbabilityTheory.mapsTo_cauchyTransform_upperHalfPlaneSet`, `ProbabilityTheory.mapsTo_cauchyTransform_lowerHalfPlane`
- `ProbabilityTheory.tendsto_mul_cauchyTransform_uhpStolzCone`, `ProbabilityTheory.tendsto_mul_cauchyTransform_uhpStolzCone_im_atTop`
- `ProbabilityTheory.tendsto_sub_mul_cauchyTransform_uhpStolzCone`, `ProbabilityTheory.norm_sub_div_sub_le_of_mem_uhpStolzCone`
- `ProbabilityTheory.integrable_pow_of_isCompact_support`, `ProbabilityTheory.integrable_pow_of_isCompact_measureSupport`, `ProbabilityTheory.isMomentDeterminate_mk_of_isCompact_support`, `ProbabilityTheory.isMomentDeterminate_of_isCompact_measureSupport`, `ProbabilityTheory.eq_of_forall_integral_pow_eq_of_isCompact_support`

**Literature-linked results**

- *theorem, exact match* — Analyticity of the Cauchy transform off the measure support and Herglotz-Nevanlinna half-plane mapping. (3 declarations; Akhiezer 2020; Shohat & Tamarkin 1943)

**Sources**: [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Shohat & Tamarkin 1943](https://doi.org/10.1090/surv/001), *The Problem of Moments*; [Simon 1998](https://doi.org/10.1006/aima.1998.1728), *The Classical Moment Problem as a Self-Adjoint Finite Difference Operator*


### Finite Jacobi Continued Fractions, Associated Polynomials, and Convergence

`PaperLib.Probability.JacobiContinuedFraction.ContinuedFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JacobiContinuedFraction/ContinuedFraction.lean) · 33 public theorems · 4 definitions · 925 lines

This module develops finite Jacobi continued fractions for real sequences `(α, ω)` with `ω_m ≥ 0` and Borel probability measures `μ` on `ℝ`:

1. **Bottom-up finite Jacobi continued fractions** (`ProbabilityTheory.jacobiFinite`): `J_k^{(0)}(z) = 0`, `J_k^{(n+1)}(z) = (z - α_k - ω_k J_{k+1}^{(n)}(z))⁻¹`, half-plane mapping, `‖J_k^{(n)}(z)‖ ≤ |Im z|⁻¹`, holomorphy on `ℂ \ ℝ`, `(i y) J_k^{(n+1)}(i y) → 1`, and Nevanlinna realization as the Cauchy transform of a unique probability measure on `ℝ`.
2. **Associated polynomials of the second kind and exact remainders** (`ProbabilityTheory.measureAssocPoly`, `ProbabilityTheory.jacobiFinite_zero_eq_div`): integral representation `Q_m(z) = ∫ (P_m(z) - P_m(t)) / (z - t) dμ(t)`, non-vanishing of `P_n(z)` on `ℂ \ ℝ`, convergent formula `J_0^{(n)}(z) = Q_n(z) / P_n(z)`, exact remainder `G_μ(z) - J_0^{(n)}(z) = (∫ P_n(t) / (z - t) dμ(t)) / P_n(z)`, and exactness at `n ≥ #supp(μ)` for finitely supported measures.
3. **Jacobi continued fraction convergence** (`ProbabilityTheory.tendsto_jacobiFinite_cauchyTransform`): geometric convergence for `‖ξ‖ ≥ 6 R` extended to `ℂ \ ℝ` via Vitali's convergence theorem and conjugation.
4. **Shifted continued-fraction tails** (`ProbabilityTheory.exists_tendsto_jacobiFinite_tail`, `ProbabilityTheory.exists_tendsto_jacobiFinite_tail_of_im_pos`): convergence of `J_k^{(n)}(ξ)` for every `k : ℕ`, recurrence `w_k = (ξ - α_k - ω_k w_{k+1})⁻¹`, and uniform gap `Im w_k ≤ -δ`.

**Main declarations**

- `ProbabilityTheory.jacobiFinite`, `ProbabilityTheory.jacobiFinite_def`, `ProbabilityTheory.jacobiFinite_zero`, `ProbabilityTheory.jacobiFinite_succ`, `ProbabilityTheory.jacobiFinite_conj`
- `ProbabilityTheory.im_jacobiFinite_nonpos_of_im_pos`, `ProbabilityTheory.im_jacobiFinite_succ_neg_of_im_pos`, `ProbabilityTheory.norm_jacobiFinite_le_of_im_pos`, `ProbabilityTheory.im_jacobiFinite_nonneg_of_im_lt_zero`, `ProbabilityTheory.im_jacobiFinite_succ_pos_of_im_lt_zero`, `ProbabilityTheory.norm_jacobiFinite_le_of_im_lt_zero`, `ProbabilityTheory.norm_jacobiFinite_le_of_im_ne_zero`, `ProbabilityTheory.jacobiFinite_succ_ne_zero_of_im_ne_zero`
- `ProbabilityTheory.differentiableOn_jacobiFinite`, `ProbabilityTheory.isLocallyBoundedOn_jacobiFinite_upperHalfPlane`, `ProbabilityTheory.tendsto_mul_I_mul_jacobiFinite`, `ProbabilityTheory.existsUnique_measure_cauchyTransform_eq_jacobiFinite`
- `ProbabilityTheory.measureAssocPoly`, `ProbabilityTheory.measureAssocPoly_def`, `ProbabilityTheory.measureAssocPoly_zero`, `ProbabilityTheory.measureAssocPoly_one`, `ProbabilityTheory.measureAssocPoly_add_two`, `ProbabilityTheory.eval_measureAssocPoly_eq_integral`
- `ProbabilityTheory.aeval_measureOrthogPoly_ne_zero`, `ProbabilityTheory.jacobiFinite_zero_eq_div`, `ProbabilityTheory.cauchyTransform_sub_jacobiFinite_zero`, `ProbabilityTheory.jacobiFinite_zero_eq_cauchyTransform_of_finite_support`
- `ProbabilityTheory.tendsto_jacobiFinite_cauchyTransform`, `ProbabilityTheory.exists_tendsto_jacobiFinite_tail`, `ProbabilityTheory.jacobiFinite_tail_limit_recurrence`, `ProbabilityTheory.im_jacobiFinite_tail_limit_le_neg`, `ProbabilityTheory.exists_tendsto_jacobiFinite_tail_of_im_pos`

**Literature-linked results**

- *theorem, exact match* — Off-real norm bound, Nevanlinna spectral measure realization of convergents, and exact rational quotient and Cauchy-transform remainder formulas. (4 declarations; Akhiezer 2020; Shohat & Tamarkin 1943; Teschl 1999)

**Sources**: [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Shohat & Tamarkin 1943](https://doi.org/10.1090/surv/001), *The Problem of Moments*; [Teschl 1999](https://doi.org/10.1090/surv/072), *Jacobi Operators and Completely Integrable Nonlinear Lattices*; [Simon 1998](https://doi.org/10.1006/aima.1998.1728), *The Classical Moment Problem as a Self-Adjoint Finite Difference Operator*


### Jacobi Matrix Spectral Measures, Gauss Quadrature, and Markov's Theorem

`PaperLib.Probability.JacobiContinuedFraction.GaussQuadrature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JacobiContinuedFraction/GaussQuadrature.lean) · 25 public theorems · 3 definitions · 696 lines

Under standard Lean axioms, this module connects `Polynomial.jacobiMatrix` to finite Jacobi continued fractions (`ProbabilityTheory.jacobiFinite`), Gaussian quadrature moment matching, and **Markov's Theorem** for moment-determinate probability measures on `ℝ`:

- `jacobiBeta`, `jacobiMatrixShift`, symmetry, Hermitianness, and `jacobiMatrixShift_succ_succ`.
- `jacobiSpectralMeasure`, probability measure instance, moments, and `(0,0)` resolvent entry.
- `resolvent_jacobiMatrixShift_eq_jacobiFinite` and `cauchyTransform_jacobiSpectralMeasure_eq_jacobiFinite`.
- `orthonormMomentVec_mulVec_eq` and `integral_pow_jacobiSpectralMeasure_eq` up to `2 * n - 1`.
- `tendsto_jacobiFinite_cauchyTransform_of_isMomentDeterminate` and `dirac`/`symBernoulli` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`jacobiBeta`, `jacobiBeta_def`, `jacobiBeta_zero`, `jacobiBeta_succ`, `jacobiBeta_nonneg`, `jacobiMatrixShift`, `jacobiMatrixShift_def`, `jacobiMatrixShift_isSymm`, `jacobiMatrixShift_isHermitian`, `jacobiMatrixShift_succ_zero_zero`, `jacobiMatrixShift_succ_zero_succ`, `jacobiMatrixShift_succ_succ_zero`, `jacobiMatrixShift_succ_succ`, `jacobiSpectralMeasure`, `integrable_pow_jacobiSpectralMeasure`, `integral_pow_jacobiSpectralMeasure`, `cauchyTransform_jacobiSpectralMeasure`, `resolvent_jacobiMatrixShift_eq_jacobiFinite`, `cauchyTransform_jacobiSpectralMeasure_eq_jacobiFinite`, `orthonormMomentVec_zero`, `orthonormMomentVec_mulVec_eq`, `pow_jacobiMatrixShift_apply_zero_eq_integral_pow`, `integral_pow_jacobiSpectralMeasure_eq`, `tendsto_jacobiFinite_cauchyTransform_of_isMomentDeterminate`, `jacobiSpectralMeasure_dirac_one`, `jacobiSpectralMeasure_symBernoulli_two`, `cauchyTransform_jacobiSpectralMeasure_symBernoulli_two`, `tendsto_jacobiFinite_cauchyTransform_dirac_zero`

**Literature-linked results**

- *theorem, exact match* — Exact identification of the (0,0) Jacobi resolvent entry with finite continued fractions, Gaussian quadrature moment matching, and Markov's convergence theorem. (3 declarations; Akhiezer 2020; Shohat & Tamarkin 1943; Simon 1998)

**Sources**: [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Shohat & Tamarkin 1943](https://doi.org/10.1090/surv/001), *The Problem of Moments*; [Simon 1998](https://doi.org/10.1006/aima.1998.1728), *The Classical Moment Problem as a Self-Adjoint Finite Difference Operator*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Teschl 1999](https://doi.org/10.1090/surv/072), *Jacobi Operators and Completely Integrable Nonlinear Lattices*


### Orthogonal Polynomials, Jacobi Coefficients, Uniqueness, and Sharp Bounds

`PaperLib.Probability.JacobiContinuedFraction.Orthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JacobiContinuedFraction/Orthogonal.lean) · 65 public theorems · 6 definitions · 1,387 lines

Flags: 2 formalization caveats

This module constructs the monic orthogonal polynomial sequence and Stieltjes–Chebyshev Jacobi coefficients `(α, ω)` of a Borel probability measure `μ` on `ℝ` having finite moments of all orders, proves the three-term recurrence, orthogonality, finite- vs. infinite-support termination dichotomy, uniqueness for both monic and orthonormal families, sharp compact-support bounds, and concrete evaluations on Dirac and symmetric Bernoulli laws.

**Main declarations**

- `ProbabilityTheory.measureOrthogPolyPair`, `ProbabilityTheory.measureOrthogPoly`, `ProbabilityTheory.orthogSqNorm`, `ProbabilityTheory.jacobiAlpha`, `ProbabilityTheory.jacobiOmega`, `ProbabilityTheory.measureOrthonormPoly`: structural Gram–Schmidt recursion generating the monic orthogonal polynomials `P_m`, squared `L²(μ)` norms `‖P_m‖²`, 0-indexed Jacobi coefficients `α_{m+1}` (`jacobiAlpha μ m`) and `ω_{m+1}` (`jacobiOmega μ m`), and orthonormal polynomials `p_m`.
- `ProbabilityTheory.monic_measureOrthogPoly`, `ProbabilityTheory.natDegree_measureOrthogPoly`, `ProbabilityTheory.orthogSqNorm_nonneg`, `ProbabilityTheory.orthogSqNorm_zero`, `ProbabilityTheory.jacobiOmega_nonneg`: degree, monicity, and nonnegativity properties.
- `ProbabilityTheory.X_mul_measureOrthogPoly_zero`, `ProbabilityTheory.measureOrthogPoly_add_two`, `ProbabilityTheory.X_mul_measureOrthogPoly_succ`, `ProbabilityTheory.X_mul_measureOrthonormPoly_zero`, `ProbabilityTheory.X_mul_measureOrthonormPoly_succ`, `ProbabilityTheory.X_mul_measureOrthonormPoly_of_pos`, `ProbabilityTheory.eval_X_mul_measureOrthonormPoly_of_mem_support`: three-term recurrences in monic and orthonormal forms.
- `ProbabilityTheory.integral_measureOrthogPoly_mul_lt`, `ProbabilityTheory.integral_measureOrthogPoly_mul_of_ne`, `ProbabilityTheory.orthogSqNorm_zero_mono`, `ProbabilityTheory.integral_measureOrthonormPoly_sq`, `ProbabilityTheory.integral_measureOrthonormPoly_mul_of_ne`: pairwise `L²(μ)` orthogonality and downward closure of vanishing norms.
- `ProbabilityTheory.one_le_ncard_support`, `ProbabilityTheory.orthogSqNorm_pos_of_lt_ncard_support`, `ProbabilityTheory.orthogSqNorm_eq_zero_of_ncard_support_le`, `ProbabilityTheory.eval_measureOrthogPoly_eq_zero_of_ncard_support_le`, `ProbabilityTheory.jacobiAlpha_eq_zero_of_ncard_support_le`, `ProbabilityTheory.jacobiOmega_pos_of_lt_ncard_support_sub_one`, `ProbabilityTheory.jacobiOmega_eq_zero_of_ncard_support_sub_one_le`, `ProbabilityTheory.orthogSqNorm_pos_of_infinite_support`, `ProbabilityTheory.jacobiOmega_pos_of_infinite_support`: finite- and infinite-support threshold dichotomy.
- `ProbabilityTheory.eq_measureOrthogPoly_of_recurrence`, `ProbabilityTheory.jacobi_unique_of_infinite_support`, `ProbabilityTheory.eq_measureOrthonormPoly_of_recurrence`, `ProbabilityTheory.jacobi_orthonorm_unique_of_infinite_support`: uniqueness of `(α, ω)` from monic and orthonormal three-term recurrences.
- `ProbabilityTheory.abs_jacobiAlpha_le`, `ProbabilityTheory.jacobiOmega_le_sq`, `ProbabilityTheory.sqrt_jacobiOmega_le`, `ProbabilityTheory.abs_jacobiAlpha_add_sqrt_jacobiOmega_le`, `ProbabilityTheory.abs_jacobiAlpha_add_jacobiOmega_le`: sharp coefficient bounds on `[-R, R]`.
- Concrete witnesses for `Measure.dirac a` and `ProbabilityTheory.symBernoulli`.

**Literature-linked results**

- *theorem, exact match* — Three-term monic polynomial recurrence and finite-support degeneracy characterization of vanishing L2 norms. (2 declarations; Szegő 1939; Akhiezer 2020)

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Shohat & Tamarkin 1943](https://doi.org/10.1090/surv/001), *The Problem of Moments*; [Teschl 1999](https://doi.org/10.1090/surv/072), *Jacobi Operators and Completely Integrable Nonlinear Lattices*


