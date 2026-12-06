# Adele

Area `PaperLib.NumberTheory.Adele` of DeepMind's PaperLib: 7 modules, 209 public theorems, 50 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CharacterThetaEstimates` | 28 | Character-Homogeneous Adelic Theta Estimates, Radial Schwartz Profiles, and Hardy–Sobolev Images |
| `GlobalAdelicZeta` | 56 | Global Adelic Zeta Convergence on the Relative One-Line and Uniform Regularization |
| `GlobalFourier` | 15 | Global Adelic Schwartz--Bruhat Space, Directional Derivatives, and Fourier Compatibility |
| `GlobalFourier/Archimedean` | 32 | Archimedean Characters, Power Paths, and Multiplicative Directional Derivatives |
| `GlobalFourier/FourierCompat` | 14 | Archimedean Fourier Compatibility for Multiplicative Directional Derivatives |
| `IdelicZeta/AsymptoticExpansion` | 5 | Vertical-Strip Schwartz Products and Mellin Asymptotic Expansions |
| `IdelicZeta/GlobalHeckeL` | 59 | Global Hecke L-Functions, Functional Equations, and Stirling Bounds |

### Character-Homogeneous Adelic Theta Estimates, Radial Schwartz Profiles, and Hardy–Sobolev Images

`PaperLib.NumberTheory.Adele.CharacterThetaEstimates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Adele/CharacterThetaEstimates.lean) · 28 public theorems · 2 definitions · 1,034 lines

For a number field `K`, a Haar measure `μ₁` on `C_K¹ = IdeleClassGroup.normOne K`, a continuous unitary character `ω : NormOneChar K`, and `f : AdelicSchwartz K`, this module establishes the analytic estimates, radial Schwartz regularity, Hardy–Sobolev membership, and non-vacuity of the character-homogeneous global adelic theta function `adelicThetaChar μ₁ ω f` on `C_K = IdeleClassGroup (𝓞 K) K` under standard Lean axioms:

1. **Continuity, rapid decay, and asymptotics**: `continuous_adelicThetaChar`, `exists_uniform_norm_adelicThetaChar_le_of_one_le`, `exists_uniform_norm_adelicThetaChar_sub_asymptotic_le_of_le_one`, and uniform exponential decay `exists_uniform_norm_adelicThetaChar_le_exp_neg` when `ω ≠ 1` or `f ∈ AdelicSchwartz.vanishingSubmodule K`.
2. **One-parameter differentiation and uniform derivative estimates**: `hasDerivAt_adelicThetaChar_oneParamSubgroup`, `iteratedDeriv_adelicThetaChar_oneParamSubgroup`, `contDiff_adelicThetaChar_oneParamSubgroup`, uniform derivative bounds (`exists_uniform_norm_adelicThetaChar_oneParamDeriv_pow_le_of_one_le`, `exists_uniform_norm_adelicThetaChar_oneParamDeriv_pow_sub_asymptotic_le_of_le_one`, `exists_uniform_norm_adelicThetaChar_oneParamDeriv_pow_le_exp_neg`, `exists_uniform_norm_adelicThetaChar_oneParamDeriv_pow_le_exp_neg_of_one_le`), and threshold packaging `exists_uniform_adelicThetaChar_estimates_threshold`.
3. **Modulated splitting, radial Schwartz profile, and Hardy–Sobolev membership**: `adelicThetaCharRadial`, `adelicThetaChar_normOne_mul_radial`, `adelicThetaChar_eq_inv_mul_adelicThetaCharRadial`, `adelicThetaCharRadialSchwartz`, `memLp_hardySobolev_adelicTheta`, `memLp_hardySobolev_adelicThetaChar`, and `memLp_hardySobolevSmooth_adelicThetaChar`.
4. **Non-vacuity witnesses**: explicit nonzero functions `adelicThetaChar μ₁ 1 (adelicGaussian K)` and `adelicThetaChar μ₁ 1 (adelicVanishingGaussian K)`, together with nonzero Hardy–Sobolev classes `exists_nonzero_memLp_hardySobolev_adelicThetaChar` over every number field `K`.

**Main declarations**

- All declarations live in `namespace PaperLib.NumberField.AdelicTheta.Global`:
- `continuous_adelicThetaChar`, `exists_uniform_norm_adelicThetaChar_le_of_one_le`, `exists_uniform_norm_adelicThetaChar_sub_asymptotic_le_of_le_one`, `exists_uniform_norm_adelicThetaChar_le_exp_neg`: continuity, uniform rapid decay, asymptotics near `0`, and uniform exponential decay.
- `hasDerivAt_adelicThetaChar_oneParamSubgroup`, `iteratedDeriv_adelicThetaChar_oneParamSubgroup`, `contDiff_adelicThetaChar_oneParamSubgroup`, `exists_uniform_adelicThetaChar_estimates_threshold`: one-parameter differentiation, `C^∞` smoothness, and uniform threshold estimates.
- `adelicThetaCharRadial`, `adelicThetaCharRadialSchwartz`, `normOneCharExtendToUnitary_mul_adelicThetaChar`, `memLp_hardySobolev_adelicTheta`, `memLp_hardySobolev_adelicThetaChar`, `memLp_hardySobolevSmooth_adelicThetaChar`: radial Schwartz profile and Hardy–Sobolev membership.
- `adelicThetaChar_one_adelicGaussian_ne_zero`, `adelicThetaChar_one_adelicVanishingGaussian_ne_zero`, `exists_nonzero_memLp_hardySobolev_adelicThetaChar`: non-vacuity witnesses over every number field `K`.

**Literature-linked results**

- *theorem, close match* — Continuity, rapid decay, small-norm asymptotics, one-parameter smoothness, Hardy-Sobolev membership, and non-vacuity theorems for character-homogeneous global adelic theta functions. (28 declarations; Tate 1967; Weil 1967; Ramakrishnan & Valenza 1999; Meyer 2005)

**Sources**: [Tate 1967](https://openalex.org/W1574613873), *Fourier analysis in number fields and Hecke's zeta-functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*


### Global Adelic Zeta Convergence on the Relative One-Line and Uniform Regularization

`PaperLib.NumberTheory.Adele.GlobalAdelicZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Adele/GlobalAdelicZeta.lean) · 56 public theorems · 25 definitions · 1,498 lines

For an arbitrary number field `K`, this module assembles the archimedean and nonarchimedean components of global adelic Tate zeta integrals on pure tensors and on the canonical `ℂ`-vector space `AdelicSchwartzBruhat K` on `AdeleRing (𝓞 K) K`, proving under standard Lean axioms:

1. **Global convergence and continuity on the relative one-line:** For every `φ : AdelicSchwartzBruhat K`, `adelicLinearZetaPartialProd φ χ N s` converges on `Re s > 1` to `adelicLinearZetaCleared φ χ s * L(χ, s)`, and converges uniformly on compacts along every connected component of `relativeOneLine K A` (`A > 0`), matching the analytic continuation of the global Tate zeta function.
2. **Uniform S-place vertical-strip regularization and Mellin residue asymptotics:** On the principal component `‖·‖^s`, clearing bad finite places against `(1 - N(v)^{-s})` and multiplying `p(s) s (s - 1) ζ_K(s)` yields uniform vertical-strip Schwartz decay across any Schwartz-bounded archimedean family, and shifting the Mellin vertical line (`0 < a < 1 < b`) gives a uniform `O(x ^ (-a))` remainder around the explicit principal residue.

**Main declarations (`namespace PaperLib.NumberTheory.IdelicZeta`)**

- `AdelicSchwartzBruhatPureTensor`, `AdelicSchwartzBruhat`: pure tensors and their `ℂ`-span.
- `adelicZetaPartialProd`, `adelicZetaClearedProduct`, `adelicLinearZetaPartialProd`, `adelicLinearZetaCleared`, `adelicLinearZetaLimit`: global adelic zeta functionals.
- `tendsto_adelicZetaPartialProd_of_one_lt_re`, `tendsto_adelicLinearZetaPartialProd_of_one_lt_re`, `tendsto_adelicLinearZetaPartialProd_normPow_I_of_one_lt_re`, `tendstoUniformlyOn_adelicZetaPartialProd_of_not_restrictsTrivially`, `tendstoUniformlyOn_adelicLinearZetaPartialProd_of_not_restrictsTrivially`, `exists_analyticOnNhd_tendstoUniformlyOn_adelicLinearZetaPartialProd`, `tendstoUniformlyOn_adelicZetaPartialProd_normPow_I`, `tendstoUniformlyOn_adelicLinearZetaPartialProd_normPow_I_compl_Ioo`, `exists_tendsto_adelicLinearZetaPartialProd_of_mem_relativeOneLine`: global Euler product and relative one-line convergence.
- `globalAdelicRegularized_principal_eq`, `globalAdelicRegularized_principal_eq_of_subset`, `isUniformVerticalStripSchwartzOn_adelicRegularized_principal`, `isVerticalStripSchwartzOn_adelicRegularized_principal`, `isVerticalStripSchwartzOn_adelicLinearRegularized_principal`, `uniform_mellin_residue_asymptotic_decay_adelic_principal`, `mellin_residue_asymptotic_decay_adelicLinear_principal`: uniform S-place regularization and Mellin residue asymptotics.

**Literature-linked results**

- *theorem, close match* — Proves Weil's unramified global zeta factorization identity, uniform Euler-product convergence on Re(s) = 1, Dedekind zeta strip growth bounds, and the asymptotic residue theorem in `PaperLib.NumberTheory.Adele.GlobalAdelicZeta`. (56 declarations; Weil 1979; Connes 1999; Meyer 2005; Hecke 1920)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Jacquet, Piatetski-Shapiro & Shalika 1981](https://doi.org/10.2307/2374103), *On Euler Products and the Classification of Automorphic Representations I*; …


### Global Adelic Schwartz--Bruhat Space, Directional Derivatives, and Fourier Compatibility

`PaperLib.NumberTheory.Adele.GlobalFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Adele/GlobalFourier.lean) · 15 public theorems · 5 definitions · 811 lines

Flags: 1 formalization caveat

This module constructs the global adelic Schwartz--Bruhat space on the adele ring `𝔸[K]` of a number field `K`, defines the intrinsic archimedean multiplicative directional derivative and the global adelic Fourier transform, and proves their intertwining identity and Dirac evaluation at zero under standard Lean axioms.

**Main definitions**

- `PaperLib.NumberField.AdelicTheta.adelicPureTensor`: pure tensor `fInf ⊗ fFin` on `𝔸[K]` from an archimedean Schwartz function on `mixedSpace K` and a function on the finite adele ring.
- `PaperLib.NumberField.AdelicTheta.adelicSchwartzBruhat`: the `ℂ`-submodule of `𝔸[K] → ℂ` spanned by pure tensors `fInf ⊗ fFin` with `fFin` locally constant and compactly supported.
- `PaperLib.NumberField.AdelicTheta.adelicScaleOfArch`: archimedean-concentrated multiplicative scaling on `𝔸[K]`.
- `PaperLib.NumberField.AdelicTheta.adelicDirectionalDeriv`: intrinsic multiplicative directional derivative `∂_v F(a) = d/dt|_{t=1} F(s_{1 + (t - 1) v}(a))` on `𝔸[K] → ℂ`.
- `PaperLib.NumberField.AdelicTheta.adelicFourierTransform`: global adelic Fourier transform on `𝔸[K] = K_∞ × 𝔸_K^f` against Lebesgue measure at infinity and a measure `μFin` on finite adeles.

**Main results**

- `PaperLib.NumberField.AdelicTheta.adelicPureTensor_mem_adelicSchwartzBruhat`, `PaperLib.NumberField.AdelicTheta.isLocallyConstant_indicator_integralAdeles`, and `PaperLib.NumberField.AdelicTheta.hasCompactSupport_indicator_integralAdeles`: membership of pure tensors and regularity of the integral-adele indicator `1_{𝒪̂_K}`.
- `PaperLib.NumberField.AdelicTheta.adelicDirectionalDeriv_pureTensor`, `PaperLib.NumberField.AdelicTheta.adelicDirectionalDeriv_mem_adelicSchwartzBruhat`, and `PaperLib.NumberField.AdelicTheta.eval_zero_adelicDirectionalDeriv`: action of `∂_v` on pure tensors, invariance of `adelicSchwartzBruhat K`, and vanishing `(∂_v F)(0) = 0`.
- `PaperLib.NumberField.AdelicTheta.adelicFourierTransform_pureTensor` and `PaperLib.NumberField.AdelicTheta.integrable_fin_of_isLocallyConstant_hasCompactSupport`: factorization of the global Fourier transform on pure tensors and finite-adele integrability.
- `PaperLib.NumberField.AdelicTheta.adelicFourier_directionalDeriv_eq_tendsto`: global adelic Fourier--directional derivative compatibility along `C¹` archimedean paths near `t = 1`.
- `PaperLib.NumberField.AdelicTheta.hat_eval_zero_adelicDirectionalDeriv`: global Dirac evaluation at zero, `ℱ(∂_{γ'(1)} F)(0) = -α * ℱ(F)(0)`.

**Literature-linked results**

- *theorem, close match* — Proves pure-tensor membership and integral-adele indicator regularity in the global Schwartz-Bruhat space, preservation and vanishing at zero of multiplicative directional derivatives, pure-tensor factorization and finite-adele integrability of the global Fourier transform, Fourier-directional derivative intertwining along C^1 archimedean paths, and global Dirac evaluation at zero. (15 declarations; Ramakrishnan & Valenza 1999; Weil 1967; Bruhat 1961; Connes 1999)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*


### Archimedean Characters, Power Paths, and Multiplicative Directional Derivatives

`PaperLib.NumberTheory.Adele.GlobalFourier.Archimedean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Adele/GlobalFourier/Archimedean.lean) · 32 public theorems · 11 definitions · 496 lines

This module provides the archimedean algebraic and differential foundations for multiplicative directional derivatives on the infinite adele ring `mixedSpace K` of a number field `K`, proved under standard Lean axioms:

**Main definitions**

- `PaperLib.NumberField.AdelicTheta.standardArchTrace`: the standard `ℝ`-linear archimedean trace functional `Λ(u) = ∑_{w real} u_w + ∑_{w complex} 2 Re(u_w)` on `mixedSpace K`.
- `PaperLib.NumberField.AdelicTheta.archAddChar` and `PaperLib.NumberField.AdelicTheta.standardArchChar`: unitary additive characters `u ↦ exp (2πi Λ(u))` on `mixedSpace K`.
- `PaperLib.NumberField.AdelicTheta.mulLeftCLM`, `PaperLib.NumberField.AdelicTheta.mulBilinCLM`, and `PaperLib.NumberField.AdelicTheta.mulLeftCLE`: continuous `ℝ`-linear and `ℝ`-bilinear multiplication operators on `mixedSpace K`.
- `PaperLib.NumberField.AdelicTheta.archPowerPath`, `PaperLib.NumberField.AdelicTheta.archPowerPathDerivAtOne`, and `PaperLib.NumberField.AdelicTheta.archPowerPathExponent`: coordinatewise power paths `t ↦ (t ^ c_w)_{w ∣ ∞}`, their tangent vectors at `t = 1`, and logarithmic norm exponents `∑_w m_w c_w`.
- `PaperLib.NumberField.AdelicTheta.archDirectionalDerivRCLM` and `PaperLib.NumberField.AdelicTheta.archDirectionalDerivCLM`: the multiplicative directional derivative `f ↦ (y ↦ fderiv ℝ f y (v * y))` on `𝓢(mixedSpace K, ℂ)`.

**Main results**

- `PaperLib.NumberField.AdelicTheta.standardArchTrace_mixedEmbedding`: on `mixedEmbedding K x`, `standardArchTrace K` recovers the field trace `Algebra.trace ℚ K x`.
- `PaperLib.NumberField.AdelicTheta.norm_archAddChar` and `PaperLib.NumberField.AdelicTheta.continuous_archAddChar`: unitarity and continuity of archimedean additive characters.
- `PaperLib.NumberField.AdelicTheta.norm_mul_le_mixedSpace` and `PaperLib.NumberField.AdelicTheta.opNorm_mulLeftCLM_le`: submultiplicativity of the sup norm on `mixedSpace K` and the resulting operator norm bound.
- `PaperLib.NumberField.AdelicTheta.mixedEmbedding_norm_archPowerPath`, `PaperLib.NumberField.AdelicTheta.coe_ideleNorm_ofInfinite_archPowerPath`, `PaperLib.NumberField.AdelicTheta.hasDerivAt_archPowerPath`, and `PaperLib.NumberField.AdelicTheta.archPowerPathExponent_const_one`: norm formulas, idele-norm compatibility, and `C^1` differentiability of coordinatewise power paths.
- `PaperLib.NumberField.AdelicTheta.hasDerivAt_schwartz_comp_path_one` and `PaperLib.NumberField.AdelicTheta.hasDerivAt_schwartz_comp_path`: chain rules relating differentiable paths in `mixedSpace K` to `archDirectionalDerivCLM`.

**Literature-linked results**

- *theorem, close match* — Proves global trace compatibility, unitarity and continuity of archimedean characters, submultiplicativity and operator-norm bounds on mixed space, algebraic laws, norm formulas, idele-norm compatibility, and C^1 differentiability of power paths, and Schwartz path chain rules for multiplicative directional derivatives. (32 declarations; Ramakrishnan & Valenza 1999; Weil 1967; Tate 1967; Meyer 2005)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Tate 1967](https://openalex.org/W1574613873), *Fourier analysis in number fields and Hecke's zeta-functions*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*


### Archimedean Fourier Compatibility for Multiplicative Directional Derivatives

`PaperLib.NumberTheory.Adele.GlobalFourier.FourierCompat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Adele/GlobalFourier/FourierCompat.lean) · 14 public theorems · 1 definitions · 941 lines

This module establishes the archimedean Fourier transform on `mixedSpace K` of a number field `K` and proves its compatibility with the multiplicative directional derivative along `C¹` paths near `t = 1`, under standard Lean axioms.

**Main definitions**

- `PaperLib.NumberField.AdelicTheta.archFourierTransform`: the archimedean Fourier transform `f̂_Λ(x) = ∫ y, f y * ψ_Λ (x * y)` against a continuous `ℝ`-linear functional `Λ` and Lebesgue measure on `mixedSpace K`.

**Main results**

- `PaperLib.NumberField.AdelicTheta.integrable_schwartz_mul_archAddChar` and `PaperLib.NumberField.AdelicTheta.archFourierTransform_comp_mul`: integrability for Schwartz functions and multiplicative change of variables under invertible scaling.
- `PaperLib.NumberField.AdelicTheta.phaseDiffQuot_norm_le` and `PaperLib.NumberField.AdelicTheta.tendsto_kernelDiffQuot`: uniform phase difference-quotient bounds and the pointwise kernel limit along differentiable paths near `t = 1`.
- `PaperLib.NumberField.AdelicTheta.tendsto_archFourier_diffQuot_eq_integral`: dominated convergence exchange for the archimedean Fourier difference quotient on `𝓢(mixedSpace K, ℂ)`.
- `archFourier_archDirectionalDeriv_eq_tendsto_of_hasCompactSupport` (in `PaperLib.NumberField.AdelicTheta`): Fourier--directional derivative compatibility on compactly supported Schwartz functions.
- `PaperLib.NumberField.AdelicTheta.continuous_archFourierTransform_eval` and `PaperLib.NumberField.AdelicTheta.continuous_archFourier_limitIntegral`: continuity of both functionals on `𝓢(mixedSpace K, ℂ)`.
- `PaperLib.NumberField.AdelicTheta.archFourier_archDirectionalDeriv_eq_integral`, `PaperLib.NumberField.AdelicTheta.archFourier_archDirectionalDeriv_eq_tendsto`, and `PaperLib.NumberField.AdelicTheta.archFourier_archDirectionalDeriv_zero`: full compatibility and Dirac evaluation at `0` on `𝓢(mixedSpace K, ℂ)` via density of compactly supported Schwartz functions.
- `PaperLib.NumberField.AdelicTheta.archFourier_powerPath_eq_tendsto` and `PaperLib.NumberField.AdelicTheta.archFourier_powerPath_zero`: specialization to coordinatewise archimedean power paths.

**Literature-linked results**

- *theorem, close match* — Proves multiplicative change of variables, difference-quotient bounds, dominated convergence exchange, compact-support compatibility, continuity on archimedean Schwartz space, full Fourier-directional derivative intertwining, Dirac evaluation at zero, and power-path specializations. (14 declarations; Bruhat 1961; Weil 1964; Osborne 1975; Connes 1999)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [Osborne 1975](https://doi.org/10.1016/0022-1236(75)90005-1), *On the Schwartz-Bruhat space and the Paley-Wiener theorem for locally compact abelian groups*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*


### Vertical-Strip Schwartz Products and Mellin Asymptotic Expansions

`PaperLib.NumberTheory.Adele.IdelicZeta.AsymptoticExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Adele/IdelicZeta/AsymptoticExpansion.lean) · 5 public theorems · 0 definitions · 328 lines

This module develops vertical-strip Schwartz factorization results for global Dedekind zeta products together with Fourier–Mellin asymptotic expansions and Montel-uniform remainder bounds:

1. **Product-structure vertical-strip Schwartz factorization**: Given a finite set `S` of finite places of a number field `K`, a vertical-strip Schwartz function `F : ℂ → ℂ` on an open interval `I : Set ℝ`, a finite family `g` of entire vertically periodic functions, and a polynomial `p : Polynomial ℂ`, the cleared products `F s * eulerPoly S s * dedekindZetaCleared K s`, `F s * (∏ i, g i s) * eulerPoly S s * dedekindZetaCleared K s`, and `F s * p.eval s * eulerPoly S s * dedekindZetaCleared K s` remain in `IsVerticalStripSchwartz` on `I`.
2. **Fourier–Mellin asymptotic expansion**: For any function `g : ℝ → ℂ` continuous on `(0, ∞)` whose Mellin transform converges on a vertical line `Re s = σ > 1` and agrees there with a meromorphic continuation `Z : ℂ → ℂ` admitting a vertical-strip Schwartz quotient factorization `Z s = Φ s / (p.eval s * s * (s - 1))` on `Re s > -N - ε` with at most simple poles at `s = 0` (residue `r₀`) and `s = 1` (residue `r₁`), Fourier–Mellin inversion and contour shifting give `g t - (t : ℂ)⁻¹ * r₁ - r₀ = mellinInv (-N) Z t` and the `O(t ^ N)` remainder estimate `‖g t - (t : ℂ)⁻¹ * r₁ - r₀‖ ≤ t ^ N / (2 * π) * ∫ x, ‖Z (-N + i x)‖` for all `t > 0`.
3. **Montel-uniform asymptotic bounds**: When a family `g : E → ℝ → ℂ` indexed by a regular `T1Space` Montel space `E` satisfies the polynomial-factored Mellin continuation hypotheses for every `f : E` and the `L¹` norm functional `f ↦ ∫ x, ‖Z f (-N + i x)‖` is continuous on `E`, Montel compactness yields a uniform constant `C_B ≥ 0` over any von Neumann bounded subset `B ⊆ E` with `‖g f t - (t : ℂ)⁻¹ * r₁ f - r₀ f‖ ≤ C_B * t ^ N` for all `f ∈ B` and `t > 0`.

**Main declarations**

- `PaperLib.IdelicZeta.isVerticalStripSchwartz_clearedGlobalProduct`, `PaperLib.IdelicZeta.isVerticalStripSchwartz_mul_periodic_euler_dedekind`, `PaperLib.IdelicZeta.isVerticalStripSchwartz_mul_polynomial_clearedGlobalProduct`: vertical-strip Schwartz stability under finite-place Euler polynomials, vertically periodic entire factors, complex polynomials, and `dedekindZetaCleared K`.
- `PaperLib.IdelicZeta.mellin_asymptotic_expansion_of_poly_factorization`: Fourier–Mellin contour-shift identity and `O(t ^ N)` remainder bound for a function `g : ℝ → ℂ` continuous on `(0, ∞)` with simple poles at `s = 0` and `s = 1`.
- `PaperLib.IdelicZeta.uniform_mellin_asymptotic_bound_of_isMontelSpace`: uniform `O(t ^ N)` asymptotic bound over any von Neumann bounded subset of a Montel space.

**Literature-linked results**

- *theorem, close match* — Proves vertical-strip Schwartz stability for global Euler and pole-cleared Dedekind zeta products, Fourier-Mellin asymptotic expansions for polynomial-factored Schwartz quotients, and Montel-uniform remainder bounds in `PaperLib.NumberTheory.Adele.IdelicZeta.AsymptoticExpansion`. (5 declarations; Weil 1979; Connes 1999; Meyer 2005; Hecke 1920)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Schaefer & Wolff 1999](https://doi.org/10.1007/978-1-4612-1468-7), *Topological Vector Spaces*


### Global Hecke L-Functions, Functional Equations, and Stirling Bounds

`PaperLib.NumberTheory.Adele.IdelicZeta.GlobalHeckeL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Adele/IdelicZeta/GlobalHeckeL.lean) · 59 public theorems · 6 definitions · 1,496 lines

This module assembles the global analytic theory of Hecke `L`-functions for an arbitrary number field `F` and an arbitrary Hecke character `χ : HeckeCharacter F`:

1. **Normalized unitary part and completed `L`-function** (`normalizedUnitaryPart`, `heckeAnalyticConductorNorm`, `completedHeckeL`): canonical projection to unitary characters with vanishing average imaginary shift, global analytic conductor `|d_F| · N(𝔣_{χ₀})`, global meromorphic completion `Λ(s, χ)` agreeing with `Γ_F(s, χ) L(s, χ)` on `Re s > 1 - χ.shift`, satisfying `Λ(s, χ · ‖·‖^w) = Λ(s + w, χ)` for all `w : ℂ`, and local uniform convergence of the completed Euler product on compact subsets of `Re s > 1 - χ.shift`.
2. **Global epsilon factor** (`heckeEpsilonFactor`): entire, nowhere vanishing exponential-root factor `W(χ₀⁻¹) (|d_F| N(𝔣_{χ₀})) ^ (s + χ.shift + i t₀ - 1 / 2)` of explicit modulus `(|d_F| N(𝔣_{χ₀})) ^ (Re s + χ.shift - 1 / 2)`.
3. **Analytic properties of `completedHeckeL`**: entireness when `χ` is nontrivial on `C_F¹`, exact simple poles and residues at `-z₀` and `1 - z₀` when `χ = ‖·‖ ^ z₀` is trivial on `C_F¹`, the global functional equation `Λ(1 - s, χ⁻¹) = ε(s, χ) Λ(s, χ)`, nonvanishing on `Re s ≥ 1 - χ.shift` away from a pole, and restriction of zeros in `Re s > -χ.shift` to the shifted critical strip `-χ.shift < Re s < 1 - χ.shift`.
4. **Finite Hecke `L`-function and Stirling vertical-strip estimate** (`finiteHeckeL`, `heckeFuncEqFactor`): Euler product, functional equation `L(s, χ) = W(s, χ) L(1 - s, χ⁻¹)`, and uniform vertical-strip bound `‖W(s, χ)‖ ≤ C |Im s| ^ ([F : ℚ] (1 / 2 - (Re s + χ.shift)))`.
5. **Concrete specializations over `ℚ`**: evaluation `ideleClassNormOneVol ℚ = 1`, comparison of the trivial character's `L`-functions with `riemannZeta` and `completedRiemannZeta`, an explicit nontrivial entire witness from the primitive odd quadratic character modulo `4`, and non-unitary complex twist checks.

**Main declarations**

- `PaperLib.IdelicZeta.normalizedUnitaryPart`, `PaperLib.IdelicZeta.heckeAnalyticConductorNorm`
- `PaperLib.IdelicZeta.completedHeckeL`, `PaperLib.IdelicZeta.completedHeckeL_eq_on_re_gt_one`, `PaperLib.IdelicZeta.meromorphic_completedHeckeL`, `PaperLib.IdelicZeta.tendstoUniformlyOn_completedHeckeL_eulerProduct`
- `PaperLib.IdelicZeta.heckeEpsilonFactor`, `PaperLib.IdelicZeta.norm_heckeEpsilonFactor`
- `PaperLib.IdelicZeta.differentiable_completedHeckeL_of_not_trivialOn_normOne`, `PaperLib.IdelicZeta.completedHeckeL_poles_and_residues_of_trivialOn_normOne`, `PaperLib.IdelicZeta.completedHeckeL_functional_equation`, `PaperLib.IdelicZeta.completedHeckeL_ne_zero_of_one_le_re`, `PaperLib.IdelicZeta.completedHeckeL_zero_in_critical_strip`, `PaperLib.IdelicZeta.meromorphicOrderAt_completedHeckeL_pos_in_critical_strip`
- `PaperLib.IdelicZeta.finiteHeckeL`, `PaperLib.IdelicZeta.hasProd_finiteHeckeL`, `PaperLib.IdelicZeta.tendstoUniformlyOn_finiteHeckeL_eulerProduct`, `PaperLib.IdelicZeta.heckeFuncEqFactor`, `PaperLib.IdelicZeta.finiteHeckeL_functional_equation`, `PaperLib.IdelicZeta.norm_heckeFuncEqFactor_vertical_le`
- `PaperLib.IdelicZeta.ideleClassNormOneVol_rat`, `PaperLib.IdelicZeta.completedHeckeL_rat_one_eq_completedRiemannZeta`, `PaperLib.IdelicZeta.exists_nontrivialOn_normOne_entire_completedHeckeL`

**Literature-linked results**

- *theorem, close match* — Meromorphic continuation, pole and residue structure, global functional equation, nonvanishing on Re(s) >= 1 - χ.shift, and Stirling vertical-strip growth bounds for general Hecke L-functions. (59 declarations; Tate 1967; Hecke 1920; Weil 1967; Titchmarsh 1986)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Goldfeld & Hundley 2011](https://doi.org/10.1017/cbo9780511973628), *Automorphic Representations and L-Functions for the General Linear Group*; [Tate 1967](https://openalex.org/W1574613873), *Fourier analysis in number fields and Hecke's zeta-functions*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*


