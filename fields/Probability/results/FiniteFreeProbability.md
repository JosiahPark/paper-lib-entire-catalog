# Finite Free Probability

Area `PaperLib.Probability.FiniteFreeProbability` of DeepMind's PaperLib: 8 modules, 234 public theorems, 27 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 68 | Finite Free Additive Convolution and Finite Free Cumulants |
| `Cumulants` | 44 | Partition-Lattice Moment--Cumulant Formulas and Fractional Finite Free Convolution |
| `DifferentialOperators` | 13 | Polynomial Reflection, Polar Derivatives, and Differential Operators for Finite Free Convolution |
| `EntropyPower` | 28 | Root Entropy, Discriminant Scaling, and the Finite Free Entropy Power Conjecture |
| `HermiteRoots` | 35 | Real-Rootedness, Separation, Root Bounds, and Moments of Probabilists' Hermite Polynomials |
| `Interlacing` | 6 | Laguerre Inequalities, Polar-Derivative Interlacing, and Wronskian Preservation |
| `RealRoots` | 15 | Real-Rootedness of Finite Free Convolution and Rouché Perturbation Bounds |
| `RootDistribution` | 25 | Empirical Root Distributions, Polynomial Moments, and Lévy Distance Bridges |

### Finite Free Additive Convolution and Finite Free Cumulants

`PaperLib.Probability.FiniteFreeProbability.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiniteFreeProbability/Basic.lean) · 68 public theorems · 8 definitions · 1,120 lines

This module develops the algebraic core of finite free probability for degree-$d$ polynomials over a commutative ring or characteristic-zero field, following Marcus--Spielman--Srivastava and Arizmendi--Perales:

1. **Signed reverse coefficients** (`Polynomial.signedCoeff`) and **polynomial dilation** (`Polynomial.dilate`), preserving monicity, degree, and scaling roots multiplicatively.
2. **Finite free additive convolution** (`Polynomial.finiteFreeAddConv`) and its iterated powers (`Polynomial.finiteFreeAddConvPow`), proved commutative, associative, unital with identity $X^d$, and equivariant under dilation and field embeddings.
3. **Finite free generating series, truncated $R$-transform, and finite free cumulants** (`Polynomial.finiteFreeGenSeries`, `Polynomial.finiteFreeRTransformSeries`, `Polynomial.finiteFreeRTransform`, `Polynomial.finiteFreeCumulant`), proving the logarithmic derivative identity $\mathcal{R}_p^d(s) \equiv -\frac{1}{d}\frac{\partial}{\partial s} \ln G_p^d(s)$, homogeneity $\kappa_k(D_\lambda p) = \lambda^k \kappa_k(p)$, additivity $\kappa_k(p \boxplus_d q) = \kappa_k(p) + \kappa_k(q)$, and low-order formulas.

**Main declarations**

- `Polynomial.signedCoeff`, `Polynomial.signedCoeff_def`, `Polynomial.eq_sum_signedCoeff`, `Polynomial.signedCoeff_eq_esymm_roots`.
- `Polynomial.dilate`, `Polynomial.dilate_def`, `Polynomial.eval_dilate`, `Polynomial.signedCoeff_dilate`, `Polynomial.roots_dilate`.
- `Polynomial.finiteFreeAddConv`, `Polynomial.finiteFreeAddConv_def`, `Polynomial.finiteFreeAddConv_comm`, `Polynomial.finiteFreeAddConv_assoc`, `Polynomial.finiteFreeAddConv_X_pow`, `Polynomial.dilate_finiteFreeAddConv`, `Polynomial.finiteFreeAddConvPow`.
- `Polynomial.finiteFreeGenSeries`, `Polynomial.coeff_finiteFreeGenSeries_finiteFreeAddConv`, `Polynomial.finiteFreeRTransformSeries`, `Polynomial.finiteFreeRTransform`, `Polynomial.finiteFreeCumulant`, `Polynomial.finiteFreeCumulant_eq_coeff_logOf`, `Polynomial.finiteFreeCumulant_dilate`, `Polynomial.finiteFreeCumulant_finiteFreeAddConv`, `Polynomial.finiteFreeCumulant_finiteFreeAddConvPow`, `Polynomial.finiteFreeCumulant_one`, `Polynomial.finiteFreeCumulant_two`, `Polynomial.finiteFreeCumulant_three`.

**Literature-linked results**

- *theorem, exact match* — Commutativity, associativity, degree preservation, translation/dilation equivariance, and coefficient-level additivity of finite free cumulants under `⊞_d`. (68 declarations; Marcus, Spielman & Srivastava 2022; Walsh 1922)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Marcus, Spielman & Srivastava 2022](https://doi.org/10.1007/s00440-021-01105-w), *Finite free convolutions of polynomials*; [Walsh 1922](https://doi.org/10.1090/s0002-9947-1922-1501220-0), *On the location of the roots of certain types of polynomials*


### Partition-Lattice Moment--Cumulant Formulas and Fractional Finite Free Convolution

`PaperLib.Probability.FiniteFreeProbability.Cumulants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiniteFreeProbability/Cumulants.lean) · 44 public theorems · 2 definitions · 1,478 lines

Flags: 1 formalization caveat

This module develops the partition-lattice combinatorics of finite free cumulants and fractional finite free convolution powers over characteristic-zero fields and `ℝ`:

1. **Multiplicative extensions on `Finpartition`** (`Finpartition.prodCard`), bijection invariance, interval factorization (`Finpartition.prodCard_sum_mu_bot`), and Möbius inversion at `⊤`.
2. **Exponential and coefficient--cumulant formulas** (`Polynomial.factorial_mul_coeff_exp_subst`, `Polynomial.signedCoeff_eq_sum_finpartition_cumulant`, `Polynomial.ite_signedCoeff_eq_sum_finpartition_cumulant`).
3. **Fractional finite free convolution power** (`Polynomial.finiteFreeConvRealPow`), monicity, degree, cumulant linearity, semigroup law, natural-power agreement, and dilation equivariance.
4. **Moment--cumulant formulas and low-order identities** (`Polynomial.finiteFreeCumulant_eq_sum_finpartition_moment`, `Polynomial.rootMoment_eq_sum_finpartition_cumulant`, `Polynomial.exists_mvPolynomial_finiteFreeCumulant_eq_leading_add`, and orders `1, 2, 3`).
5. **Cumulants of Hermite polynomials and shifts** (`hermiteReal d`, `D_{1/√d} He_d`, `(X - C c) ^ d`, and `p.comp (X - C c)`).

**Main declarations**

- `Finpartition.prodCard`, `Finpartition.prodCard_sum_mu_bot`, `Finpartition.neg_one_pow_mul_factorial_mul_eq_sum_mu_top`.
- `Polynomial.factorial_mul_coeff_exp_subst`, `Polynomial.signedCoeff_eq_sum_finpartition_cumulant`, `Polynomial.ite_signedCoeff_eq_sum_finpartition_cumulant`.
- `Polynomial.finiteFreeConvRealPow`, `Polynomial.finiteFreeCumulant_finiteFreeConvRealPow`, `Polynomial.finiteFreeConvRealPow_add`, `Polynomial.finiteFreeConvRealPow_natCast`, `Polynomial.signedCoeff_finiteFreeConvRealPow`, `Polynomial.dilate_finiteFreeConvRealPow`.
- `Polynomial.factorial_mul_esymm_roots_eq_sum_finpartition`, `Polynomial.finiteFreeCumulant_eq_sum_finpartition_moment`, `Polynomial.rootMoment_eq_sum_finpartition_cumulant`, `Polynomial.exists_mvPolynomial_finiteFreeCumulant_eq_leading_add`.
- `Polynomial.finiteFreeCumulant_hermiteReal_two`, `Polynomial.finiteFreeAddConv_X_sub_C_pow`, `Polynomial.finiteFreeConvRealPow_X_sub_C_pow`.

**Literature-linked results**

- *theorem, exact match* — Arizmendi-Perales moment-cumulant formulas, semigroup law for real finite free convolution powers, and convergence of finite free cumulants to Voiculescu's free cumulants as `d -> ∞`. (44 declarations; Arizmendi & Perales 2017; Marcus, Spielman & Srivastava 2022)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Arizmendi & Perales 2017](https://doi.org/10.1016/j.jcta.2017.11.012), *Cumulants for finite free convolution*; [Marcus, Spielman & Srivastava 2022](https://doi.org/10.1007/s00440-021-01105-w), *Finite free convolutions of polynomials*


### Polynomial Reflection, Polar Derivatives, and Differential Operators for Finite Free Convolution

`PaperLib.Probability.FiniteFreeProbability.DifferentialOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiniteFreeProbability/DifferentialOperators.lean) · 13 public theorems · 0 definitions · 650 lines

Develops the differential-operator and reflection tools connecting real-rootedness (`Polynomial.Splits`) with the degree-`d` finite free additive convolution `Polynomial.finiteFreeAddConv`:

1. **Degree-`n` polynomial reflection and polar derivatives** (`Polynomial.splits_reflect`, `Polynomial.polarDeriv_zero_eq_reflect_derivative`, `Polynomial.splits_polarDeriv`): Mathlib's reciprocal reflection `Polynomial.reflect` preserves real-rootedness and reduces `polarDeriv n 0 p` to reflecting `(p.reflect n)'`, proving real-rootedness of `polarDeriv n ζ p` for all `ζ : ℝ` and `p.Splits` with `p.natDegree ≤ n`.
2. **Bilinearity and differential-operator expansion** (`Polynomial.finiteFreeAddConv_add_left`, `Polynomial.finiteFreeAddConv_C_mul_left`, `Polynomial.finiteFreeAddConv_eq_sum_iterate_derivative`, `Polynomial.derivative_finiteFreeAddConv_left`, `Polynomial.derivative_finiteFreeAddConv_right`): `p ⊞_d q` is bilinear, commutes with differentiation, and equals `∑_{k=0}^d ((-1)^k / k!) (a_k^q / binom(d, k)) p^{(k)}`.
3. **Leake–Ryder characterization on `degreeLE`** (`Polynomial.linearMap_commute_derivative_eq_finiteFreeAddConv`, `Polynomial.splits_finiteFreeAddConv_degreeLE`, `Polynomial.linearMap_commute_derivative_splits_iff`): an endomorphism of `degreeLE K d` commutes with differentiation iff it has the form `p ↦ p ⊞_d q` (and over `ℝ`, preserves real-rootedness iff `q` splits).

**Public declarations** (extracted from source; the module docstring lists none)

`splits_reflect`, `polarDeriv_zero_eq_reflect_derivative`, `splits_polarDeriv`, `finiteFreeAddConv_add_left`, `finiteFreeAddConv_C_mul_left`, `finiteFreeAddConv_add_right`, `finiteFreeAddConv_C_mul_right`, `finiteFreeAddConv_eq_sum_iterate_derivative`, `derivative_finiteFreeAddConv_left`, `derivative_finiteFreeAddConv_right`, `linearMap_commute_derivative_eq_finiteFreeAddConv`, `splits_finiteFreeAddConv_degreeLE`, `linearMap_commute_derivative_splits_iff`

**Literature-linked results**

- *theorem, exact match* — Real-rootedness preservation under polynomial reflection and polar differentiation, and bilinearity / differential identities for `finiteFreeAddConv`. (13 declarations; Marcus, Spielman & Srivastava 2022; Walsh 1922)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Marcus, Spielman & Srivastava 2022](https://doi.org/10.1007/s00440-021-01105-w), *Finite free convolutions of polynomials*; [Walsh 1922](https://doi.org/10.1090/s0002-9947-1922-1501220-0), *On the location of the roots of certain types of polynomials*


### Root Entropy, Discriminant Scaling, and the Finite Free Entropy Power Conjecture

`PaperLib.Probability.FiniteFreeProbability.EntropyPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiniteFreeProbability/EntropyPower.lean) · 28 public theorems · 4 definitions · 735 lines

Flags: 1 formalization caveat · states conjecture(s)

Develops the discriminant and entropy foundations for finite free additive convolution:

1. **Discriminant of real-rooted polynomials** (`Polynomial.discr_eq_prod_sortedRoots_sub_sq`, `Polynomial.discr_pos_of_splits_nodup`, `Polynomial.discr_pos_iff_nodup_of_splits`, `Polynomial.roots_comp_X_sub_C`, `Polynomial.discr_dilate`): expressions and root/dilation scaling of `p.discr` via sorted real roots (reusing `Polynomial.discr_nonneg_of_splits` and `Polynomial.discr_comp_X_sub_C` from `PaperLib.Algebra.Polynomial.DerivativeSplits`).
2. **Polynomial root entropy** (`Polynomial.rootEntropy`, `Polynomial.exp_two_mul_rootEntropy_eq_discr_rpow`, `Polynomial.rootEntropy_comp_X_sub_C`, `Polynomial.rootEntropy_dilate`): `h(p) = (1 / binom(d, 2)) ∑_{i < j} log |λ_i - λ_j|` and the entropy-power identity `exp (2 * h(p)) = Dis(p)^{1 / binom(d, 2)}` for simple real roots.
3. **Generalized Hermite polynomials, quadratic equality, and the entropy power conjecture** (`Polynomial.IsGeneralizedHermite`, `Polynomial.discr_finiteFreeAddConv_two`, `Polynomial.finiteFreeEntropyPower_equality_degree_two`, `Polynomial.finiteFreeEntropyPower_equality_generalizedHermite`, `Polynomial.FiniteFreeEntropyPowerConjectureAt`, `Polynomial.FiniteFreeEntropyPowerConjecture`, `Polynomial.finiteFreeEntropyPowerConjectureAt_two`): exact equality at `d = 2` and for generalized Hermite laws in every degree `d ≥ 2`, together with the open finite free entropy power conjecture.

**Public declarations** (extracted from source; the module docstring lists none)

`discr_eq_prod_sortedRoots_sub_sq`, `discr_pos_of_splits_nodup`, `discr_pos_iff_nodup_of_splits`, `roots_comp_X_sub_C`, `discr_dilate`, `rootEntropy`, `rootEntropy_def`, `rootEntropy_eq_zero_of_natDegree_lt_two`, `exp_two_mul_rootEntropy_eq_discr_rpow`, `rootEntropy_comp_X_sub_C`, `rootEntropy_dilate`, `discr_finiteFreeAddConv_two`, `IsGeneralizedHermite`, `isGeneralizedHermite_def`, `isGeneralizedHermite_iff`, `IsGeneralizedHermite.monic`, `IsGeneralizedHermite.natDegree`, `IsGeneralizedHermite.splits`, `IsGeneralizedHermite.nodup_roots`, `IsGeneralizedHermite.discr_pos`, `IsGeneralizedHermite.finiteFreeAddConv`, `finiteFreeEntropyPower_equality_generalizedHermite`, `isGeneralizedHermite_two_of_nodup`, `finiteFreeEntropyPower_equality_degree_two`, `FiniteFreeEntropyPowerConjectureAt`, `finiteFreeEntropyPowerConjectureAt_def`, `finiteFreeEntropyPowerConjectureAt_iff`, `FiniteFreeEntropyPowerConjecture`, `finiteFreeEntropyPowerConjecture_def`, `finiteFreeEntropyPowerConjecture_iff`, `finiteFreeEntropyPower_entropy_iff_discr`, `finiteFreeEntropyPowerConjectureAt_two`

**Literature-linked results**

- *conjecture, close match* — Fixed-degree finite free entropy power conjecture on superadditivity of `discr(p)^{1 / C(d, 2)}` under `⊞_d` with equality iff both polynomials are generalized Hermite. (1 declaration; Marcus, Spielman & Srivastava 2022; Arizmendi & Perales 2017)
- *conjecture, close match* — Open finite free entropy power conjecture across all degrees `d >= 2`. (1 declaration; Marcus, Spielman & Srivastava 2022; Arizmendi & Perales 2017)
- *theorem, close match* — Identity between `exp(2 * rootEntropy)` and normalized discriminant power, translation/dilation transformation laws, and unconditional verification at degrees `d = 2` and `d = 3`. (28 declarations; Marcus, Spielman & Srivastava 2022; Arizmendi & Perales 2017)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Marcus, Spielman & Srivastava 2022](https://doi.org/10.1007/s00440-021-01105-w), *Finite free convolutions of polynomials*; [Arizmendi & Perales 2017](https://doi.org/10.1016/j.jcta.2017.11.012), *Cumulants for finite free convolution*


### Real-Rootedness, Separation, Root Bounds, and Moments of Probabilists' Hermite Polynomials

`PaperLib.Probability.FiniteFreeProbability.HermiteRoots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiniteFreeProbability/HermiteRoots.lean) · 35 public theorems · 7 definitions · 952 lines

Flags: 1 formalization caveat

This module develops the real-root structure and explicit spectral bounds for Mathlib's probabilists' Hermite polynomials `Polynomial.hermite d : ℤ[X]` mapped to `ℝ[X]`:

1. **Explicit factorial sum formula** matching $H_d(x) = d! \sum_{i=0}^{\lfloor d/2 \rfloor} \frac{(-1)^i}{i!(d-2i)!} \frac{x^{d-2i}}{2^i}$ over any characteristic-zero field, plus parity and three-term recurrence.
2. **Real-rootedness and strict interlacing**: `Polynomial.hermiteReal d` has `d` strictly increasing simple real roots `Polynomial.hermiteRoot d : Fin d → ℝ`, symmetric about `0`, with positive minimum root gap `Polynomial.hermiteRootGap d` for `d ≥ 2`.
3. **Derivative-positivity root bounds**: if `He_k(R) > 0` for all `0 ≤ k ≤ d`, then `He_d(x) > 0` for all `x ≥ R` and every root satisfies `|x| < R`. In particular, for all `d ≥ 2`, every root of `He_d` lies in `(-2 √(d - 1), 2 √(d - 1))`, and sharp rational bounds hold for `15 ≤ d ≤ 23`.
4. **Low-order root power sums**: `∑ r_i = 0`, `∑ r_i² = d (d - 1)`, and `∑ r_i³ = 0`.

**Main declarations**

- `Polynomial.hermiteReal`, `Polynomial.hermiteReal_def`, `Polynomial.hermite_map_eq_sum_range_div`, `Polynomial.hermiteReal_add_two`, `Polynomial.eval_hermiteReal_neg`.
- `Polynomial.hermiteRoot`, `Polynomial.strictMono_hermiteRoot`, `Polynomial.eval_hermiteRoot`, `Polynomial.hermiteReal_eq_prod_X_sub_C`, `Polynomial.roots_hermiteReal`, `Polynomial.card_roots_hermiteReal`, `Polynomial.nodup_roots_hermiteReal`, `Polynomial.hermiteRoot_rev`.
- `Polynomial.hermiteReal_pos_of_forall_pos`, `Polynomial.abs_lt_of_isRoot_hermiteReal`, `Polynomial.abs_hermiteRoot_lt_two_sqrt`, `Polynomial.abs_hermiteRoot_div_sqrt_lt_two`, `Polynomial.hermiteEvalPosRat`, `Polynomial.hermiteEvalPosRat_sound`.
- `Polynomial.sum_hermiteRoot_eq_zero`, `Polynomial.sum_hermiteRoot_sq`, `Polynomial.sum_hermiteRoot_cube_eq_zero`.
- `Polynomial.hermiteRootGap`, `Polynomial.hermiteRootGap_pos`, `Polynomial.two_mul_hermiteRootGap_le_abs_sub`.

**Literature-linked results**

- *theorem, close match* — Three-term recurrence, derivative Appell identity, strict interlacing and simplicity of Hermite roots, and finite free Gaussian stability of rescaled Hermite polynomials. (35 declarations; Marcus, Spielman & Srivastava 2022; Walsh 1922)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Marcus, Spielman & Srivastava 2022](https://doi.org/10.1007/s00440-021-01105-w), *Finite free convolutions of polynomials*; [Walsh 1922](https://doi.org/10.1090/s0002-9947-1922-1501220-0), *On the location of the roots of certain types of polynomials*


### Laguerre Inequalities, Polar-Derivative Interlacing, and Wronskian Preservation

`PaperLib.Probability.FiniteFreeProbability.Interlacing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiniteFreeProbability/Interlacing.lean) · 6 public theorems · 0 definitions · 1,309 lines

Develops the interlacing and Wronskian positivity results needed in finite free probability:

1. **Strict second-order Laguerre inequality** (`Polynomial.interlacingWronskian_derivative_second_pos`): if `p : ℝ[X]` splits with simple roots and `2 ≤ p.natDegree`, then `W[p', p''](x) = p''(x)^2 - p'(x) p'''(x) > 0` for all `x : ℝ`.
2. **Polar-derivative interlacing and Wronskian positivity** (`Polynomial.hasSymmetricInterlacingRoots_polarDeriv_derivative`, `Polynomial.interlacingWronskian_polarDeriv_derivative_nonneg`): `polarDeriv d 0 q` and `q'` have symmetrically interlacing roots and satisfy `W[polarDeriv d 0 q, q'](x) ≥ 0` on `ℝ`.
3. **Wronskian constant sign and preservation under convolution** (`Polynomial.HasSymmetricInterlacingRoots.interlacingWronskian_const_sign`, `Polynomial.hasSymmetricInterlacingRoots_finiteFreeAddConv`, `Polynomial.interlacingWronskian_finiteFreeAddConv_nonneg`): symmetric interlacing implies constant Wronskian sign, and convolving with a monic real-rooted degree-`d` polynomial preserves both symmetric interlacing and nonnegative Wronskians.

**Public declarations** (extracted from source; the module docstring lists none)

`interlacingWronskian_derivative_second_pos`, `hasSymmetricInterlacingRoots_polarDeriv_derivative`, `HasSymmetricInterlacingRoots.interlacingWronskian_const_sign`, `interlacingWronskian_polarDeriv_derivative_nonneg`, `hasSymmetricInterlacingRoots_finiteFreeAddConv`, `interlacingWronskian_finiteFreeAddConv_nonneg`

**Literature-linked results**

- *theorem, exact match* — Nonnegativity of the interlacing Wronskian and preservation of symmetric root interlacing under polar differentiation and finite free additive convolution. (6 declarations; Marcus, Spielman & Srivastava 2015; Marcus, Spielman & Srivastava 2022)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Marcus, Spielman & Srivastava 2015](https://doi.org/10.4007/annals.2015.182.1.8), *Interlacing families II: Mixed characteristic polynomials and the Kadison-Singer problem*; [Marcus, Spielman & Srivastava 2022](https://doi.org/10.1007/s00440-021-01105-w), *Finite free convolutions of polynomials*


### Real-Rootedness of Finite Free Convolution and Rouché Perturbation Bounds

`PaperLib.Probability.FiniteFreeProbability.RealRoots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiniteFreeProbability/RealRoots.lean) · 15 public theorems · 2 definitions · 1,493 lines

This module establishes the two analytic pillars governing the real zeros of finite free additive convolutions and polynomial perturbations in finite free probability:

1. **Walsh--Marcus--Spielman--Srivastava formulas and real-rootedness**:
- Multi-affine polarization `PaperLib.Polynomial.multiaffinePolarization` and its upper-half-plane nonvanishing via Laguerre polar-derivative chains (`PaperLib.Polynomial.multiaffinePolarization_ne_zero_of_im_pos`).
- Differential identity `PaperLib.Polynomial.finiteFreeAddConv_eq_sum_eval_zero_iterate_derivative`, polarization identity `PaperLib.Polynomial.eval_finiteFreeAddConv_eq_multiaffinePolarization`, and Marcus--Spielman--Srivastava permutation-average identity `PaperLib.Polynomial.finiteFreeAddConv_eq_sum_perm_prod_X_sub_C`.
- Real-rootedness preservation `PaperLib.Polynomial.splits_finiteFreeAddConv`, `PaperLib.Polynomial.card_roots_finiteFreeAddConv`, `PaperLib.Polynomial.splits_finiteFreeAddConvPow`, `PaperLib.Polynomial.card_roots_finiteFreeAddConvPow`, `PaperLib.Polynomial.splits_dilate`, and `PaperLib.Polynomial.splits_dilate_finiteFreeAddConvPow`.
2. **Rouché real-root perturbation and Lévy distance control**:
- Disk-isolation perturbation theorem `PaperLib.Polynomial.splits_and_nodup_and_polyLevyDist_lt_of_norm_sub_lt` for all `1 ≤ d` and `0 < ε ≤ δ` via Rouché's theorem on closed disks (`PaperLib.Analysis.Complex.RoucheDisk`).
- Boundary lower bound `PaperLib.Polynomial.norm_aeval_ge_mul_pow_of_mem_sphere` and signed-coefficient perturbation bound `PaperLib.Polynomial.splits_and_nodup_and_polyLevyDist_lt_of_signedCoeff_sub_le` using `(|z i| + ε) ^ (d - j)` for `1 ≤ d` and `0 < ε ≤ δ`.

**Public declarations** (extracted from source; the module docstring lists none)

`multiaffinePolarization`, `multiaffinePolarization_def`, `multiaffinePolarization_diag`, `multiaffinePolarization_ne_zero_of_im_pos`, `finiteFreeAddConv_eq_sum_eval_zero_iterate_derivative`, `eval_finiteFreeAddConv_eq_multiaffinePolarization`, `finiteFreeAddConv_eq_sum_perm_prod_X_sub_C`, `splits_finiteFreeAddConv`, `card_roots_finiteFreeAddConv`, `splits_finiteFreeAddConvPow`, `card_roots_finiteFreeAddConvPow`, `splits_dilate`, `splits_dilate_finiteFreeAddConvPow`, `splits_and_nodup_and_polyLevyDist_lt_of_norm_sub_lt`, `norm_aeval_ge_mul_pow_of_mem_sphere`, `splits_and_nodup_and_polyLevyDist_lt_of_signedCoeff_sub_le`

**Literature-linked results**

- *theorem, exact match* — Multi-affine polarization stability, differential/polarization/permutation-average identities, and Walsh-Marcus-Spielman-Srivastava preservation of real-rootedness under finite free additive convolution and dilation. (12 declarations; Marcus, Spielman & Srivastava 2022; Marcus, Spielman & Srivastava 2015; Walsh 1922)
- *theorem, exact match* — Rouché real-root isolation and quantitative signed-coefficient perturbation bounds in Lévy distance. (3 declarations; Rahman & Schmeisser 2002; Marden 1949)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Marcus, Spielman & Srivastava 2022](https://doi.org/10.1007/s00440-021-01105-w), *Finite free convolutions of polynomials*; [Marcus, Spielman & Srivastava 2015](https://doi.org/10.4007/annals.2015.182.1.8), *Interlacing families II: Mixed characteristic polynomials and the Kadison-Singer problem*; [Walsh 1922](https://doi.org/10.1090/s0002-9947-1922-1501220-0), *On the location of the roots of certain types of polynomials*


### Empirical Root Distributions, Polynomial Moments, and Lévy Distance Bridges

`PaperLib.Probability.FiniteFreeProbability.RootDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiniteFreeProbability/RootDistribution.lean) · 25 public theorems · 4 definitions · 461 lines

This module connects finite real tuples and real polynomials to Borel probability measures on `ℝ` and `ProbabilityTheory.levyDist` (`PaperLib.Probability.Cdf.LevyDistance`):

1. **Empirical root measures** `ProbabilityTheory.empiricalRootMeasure` for `r : Fin d → ℝ` and `Polynomial.rootDistribution` for `p : ℝ[X]`, together with probability-measure instances, explicit CDF formulas, Bochner integral evaluation, and permutation invariance.
2. **Polynomial root moments** `Polynomial.rootMoment p k = (1 / d) ∑_i λ_i^k`, matching `∫ x, x ^ k ∂p.rootDistribution`, together with support moment bounds.
3. **Lévy distance of polynomials** `Polynomial.polyLevyDist p q = levyDist μ_p μ_q`, metric properties, rootwise-coupling upper bounds, and shifted order-statistic inequalities for monotone root tuples under `levyDist (empiricalRootMeasure a) (empiricalRootMeasure b) < η`.

**Main declarations**

- `ProbabilityTheory.empiricalRootMeasure`, `ProbabilityTheory.empiricalRootMeasure_def`, `ProbabilityTheory.isProbabilityMeasure_empiricalRootMeasure`, `ProbabilityTheory.empiricalRootMeasure_comp_equiv`, `ProbabilityTheory.cdf_empiricalRootMeasure`, `ProbabilityTheory.integral_empiricalRootMeasure`.
- `Polynomial.rootDistribution`, `Polynomial.rootDistribution_def`, `Polynomial.rootDistribution_eq_empiricalRootMeasure`, `Polynomial.isProbabilityMeasure_rootDistribution`, `Polynomial.cdf_rootDistribution`.
- `Polynomial.rootMoment`, `Polynomial.rootMoment_def`, `Polynomial.rootMoment_eq_integral`, `Polynomial.rootMoment_eq_avg_sum`, `Polynomial.abs_rootMoment_le_pow`.
- `Polynomial.polyLevyDist`, `Polynomial.polyLevyDist_def`, `Polynomial.polyLevyDist_nonneg`, `Polynomial.polyLevyDist_symm`, `Polynomial.polyLevyDist_self`, `Polynomial.polyLevyDist_triangle`.
- `ProbabilityTheory.levyDist_empiricalRootMeasure_le_of_forall_abs_sub_le`, `ProbabilityTheory.levyDist_empiricalRootMeasure_lt_of_equiv`, `ProbabilityTheory.le_add_of_levyDist_empiricalRootMeasure_lt`, `ProbabilityTheory.sub_le_of_levyDist_empiricalRootMeasure_lt`, `ProbabilityTheory.abs_sub_lt_of_levyDist_empiricalRootMeasure_lt_inv`.

**Literature-linked results**

- *theorem, exact match* — Newton identities linking empirical root moments to signed coefficients and Lévy-metric stability of empirical root distributions. (25 declarations; Marcus, Spielman & Srivastava 2022; Arizmendi & Perales 2017)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Marcus, Spielman & Srivastava 2022](https://doi.org/10.1007/s00440-021-01105-w), *Finite free convolutions of polynomials*; [Arizmendi & Perales 2017](https://doi.org/10.1016/j.jcta.2017.11.012), *Cumulants for finite free convolution*


