# Selberg Class

Area `PaperLib.NumberTheory.SelbergClass` of DeepMind's PaperLib: 13 modules, 539 public theorems, 89 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 144 | The Selberg Class of $L$-Functions |
| `BasicInvariants` | 4 | Kaczorowski–Perelli Classification of Admissible Gamma Factors by Basic Invariants |
| `BilateralFourier` | 10 | Bilateral Fourier Transform and Convergence for the Selberg Class |
| `BombieriLagariasKernel` | 70 | Bombieri–Lagarias / Mazhouda Test Functions and Mellin–Laplace Transforms |
| `ConreyGhosh` | 5 | Conrey–Ghosh Uniqueness of Admissible Gamma Factors |
| `ExplicitFormula` | 1 | Weil / Rudnick–Sarnak Explicit Formula in the Selberg Class |
| `Extended` | 57 | The Extended Selberg Class and Asymmetric Functional Equation |
| `ExtendedClass` | 56 | Admissible Gamma Factors and the Extended Selberg Class |
| `HorizontalLogDeriv` | 1 | Horizontal Logarithmic-Derivative Bounds Avoiding Zeros in the Selberg Class |
| `HurwitzChebyshev` | 74 | Integer-Order Hurwitz Zeta Series, Digamma Expansions, and Chebyshev Critical-Line Calculus |
| `LiFactor` | 106 | Möbius Li Factors and Unconditional Bombieri–Lagarias Equivalence |
| `LogDerivative` | 5 | Logarithmic Derivative Identities in the Selberg Class |
| `ZeroDensity` | 6 | Local and Cumulative Zero-Counting Bounds in the Selberg Class |

### The Selberg Class of $L$-Functions

`PaperLib.NumberTheory.SelbergClass.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergClass/Basic.lean) · 144 public theorems · 28 definitions · 1,337 lines

Flags: 1 formalization caveat

Foundational (under standard Lean axioms) interface for the Selberg class $\mathcal{S}$ of analytic $L$-functions:

1. **Punctured-limit desingularization** (`desingularizedEval`): evaluates meromorphic or pole-cleared expressions via `Filter.limUnder (nhdsWithin s {s}ᶜ)`, bypassing totalized junk values at isolated singularities (`0`, `1`, and the poles of $\Gamma$).
2. **Core record and invariants** (`SelbergLFunction`): bundles Dirichlet coefficients $a_F(n)$, meromorphic values $F(s)$, pole order $m_F$ at $s = 1$, conductor $Q_F$, Gamma parameters $(\lambda_j, \mu_j)_{j=1}^r$, root number $\omega$, and Euler-product logarithm coefficients $b_F(n)$, together with the degree $d_F$, archimedean products $\lambda$ and $\lambda^{1/2}$, structural conductor $q_F = (2\pi)^{d_F} Q_F^2 \lambda$, zero-counting constant $c_1$, Li asymptotic constant $c_F$, Riemann–von Mangoldt main term, generalized von Mangoldt function $\Lambda_F(n) = b_F(n)\log n$, Chebyshev function $\psi_F(x)$, Gamma factor $\gamma_F(s)$, and desingularized completions $\Phi_F(s)$ and $\xi_F(s)$.
3. **Axioms and predicates**: `IsSelbergClass` formalizes the Selberg axioms (analytic continuation, entirety and finite order of $\xi_F$, pole-order minimality via divergence to $+\infty$, functional equations for $\xi_F$ and $\Phi_F$, Ramanujan bound, and Euler product) and yields zero reflection symmetry and critical-strip confinement $0 \le \mathrm{Re}(\rho) \le 1$. Additional predicates define zero-free regions (`HasZeroFreeRegion`), the Smajlović subclass (`IsSmajlovicClass`), the generalized Riemann hypothesis (`SelbergRiemannHypothesis`), half-plane zero bounds (`HasZeroHalfPlaneBound`), zero-counting asymptotics (`HasZeroCountAsymptotic`), and zero-set parameterizations (`IsSelbergZeroSet`).
4. **Canonical witnesses and non-vacuity**: instantiates $1 \in \mathcal{S}$ (`one`) and the Riemann zeta function $\zeta \in \mathcal{S}$ (`riemannZeta`), proves global agreement `riemannZeta.xiFunction = TauCeti.LFunctions.zetaEntireCompletion`, establishes the exact equivalence `selbergRiemannHypothesis_riemannZeta_iff` with `_root_.RiemannHypothesis`, and provides negative witnesses (`zeroConductor`, `zeroRootNumber`, `identicallyZero`).

**Main declarations**

- `SelbergClass.desingularizedEval`, `SelbergClass.SelbergLFunction`
- `SelbergClass.SelbergLFunction.degree`, `archLambdaProd`, `archHalfProd`, `structuralConductor`, `zeroCountCoeff`, `liAsymptoticConst`, `zeroCountMainTerm`, `genVonMangoldt`, `chebyshevPsi`, `gammaFactor`, `rawPhiFunction`, `rawXiFunction`, `phiFunction`, `xiFunction`
- `SelbergClass.SelbergLFunction.IsSelbergClass`, `HasZeroFreeRegion`, `IsSmajlovicClass`, `SelbergRiemannHypothesis`, `HasZeroHalfPlaneBound`, `HasZeroCountAsymptotic`, `IsSelbergZeroSet`
- `SelbergClass.SelbergLFunction.one`, `isSelbergClass_one`, `isSmajlovicClass_one`, `hasZeroFreeRegion_one`, `selbergRiemannHypothesis_one`
- `SelbergClass.SelbergLFunction.riemannZeta`, `riemannZeta_gammaFactor_eq_Gammaℝ`, `riemannZeta_phiFunction_eq_completedRiemannZeta`, `riemannZeta_xiFunction_eq_zetaEntireCompletion`, `isSelbergClass_riemannZeta`, `selbergRiemannHypothesis_riemannZeta_iff`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Conrey & Ghosh 1993](https://doi.org/10.1215/s0012-7094-93-07225-0), *On the Selberg class of Dirichlet series: small degrees*; [Kaczorowski & Perelli 1999](https://doi.org/10.1007/bf02392574), *On the structure of the Selberg class, I: 0 &lt;= d &lt;= 1*; [Smajlović 2010](https://doi.org/10.1016/j.jnt.2009.10.012), *On Li's criterion for the Riemann hypothesis for the Selberg class*


### Kaczorowski–Perelli Classification of Admissible Gamma Factors by Basic Invariants

`PaperLib.NumberTheory.SelbergClass.BasicInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergClass/BasicInvariants.lean) · 4 public theorems · 3 definitions · 712 lines

Proves Theorem 1 of Kaczorowski and Perelli (2002, *Acta Arith.* **104**, 97–116): if two admissible Gamma factors $g_1$ and $g_2$ have equal invariant root number $\omega^*$, equal structural conductor $q$, and equal Bernoulli polynomial invariants $H_n$ for all $n \in \mathbb{N}$, then $g_1(s) = c\,g_2(s)$ identically on $\mathbb{C}$ for some $c \in \mathbb{C}^\times$ with $\omega_2 = \omega_1 \overline{c} / c$.

**Main declarations**

- `SelbergClass.GammaFactor.eq_const_mul_of_invariants_eq`: Kaczorowski–Perelli (2002) Theorem 1 reconstructing scalar equivalence of admissible Gamma factors from equality of $\omega^*$, $q$, and $(H_n)_{n \in \mathbb{N}}$.
- `SelbergClass.HasFunctionalEquation.of_invariants_eq`: transfer of the strip functional equation across admissible Gamma factors with identical basic invariants.
- `SelbergClass.exists_admissible_ne_omega_same_q_hInvariant`, `SelbergClass.exists_admissible_ne_q_same_omega_hInvariant`: sharpness witnesses showing that neither $\omega^*$ nor $q$ can be omitted from the basic invariant family.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Kaczorowski & Perelli 1999](https://doi.org/10.1007/bf02392574), *On the structure of the Selberg class, I: 0 &lt;= d &lt;= 1*; [Kaczorowski & Perelli 2002](https://doi.org/10.1007/s00222-002-0236-9), *On the structure of the Selberg class, V: 1 &lt; d &lt; 5/3*; [Conrey & Ghosh 1993](https://doi.org/10.1215/s0012-7094-93-07225-0), *On the Selberg class of Dirichlet series: small degrees*


### Bilateral Fourier Transform and Convergence for the Selberg Class

`PaperLib.NumberTheory.SelbergClass.BilateralFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergClass/BilateralFourier.lean) · 10 public theorems · 1 definitions · 738 lines

Bilateral Fourier (two-sided Mellin–Laplace) transform on $C_c^2(\mathbb{R}, \mathbb{C})$ and convergence of the spectral, archimedean, and prime-power terms appearing in the Weil / Rudnick–Sarnak explicit formula for $L$-functions $F$ in the Selberg class $\mathcal{S}$ (Rudnick–Sarnak 1996, *Duke Math. J.* 81, Proposition 2.1):

- `bilatFourier`, `bilatFourier_def`, `differentiable_bilatFourier`, `exists_norm_bilatFourier_le_div_one_add_sq`, `bilatFourier_inversion`, `bilatFourier_conj_reflect`, `bilatFourier_exp_mul`: entirety, vertical-strip $O((1 + \mathrm{Im}(s)^2)^{-1})$ decay, critical-line Fourier inversion, conjugate reflection, and exponential shift identities for $u \in C_c^2(\mathbb{R}, \mathbb{C})$.
- `IsSelbergClass.summable_analyticOrderNatAt_mul_bilatFourier`, `IsSelbergClass.integrable_weilArchimedean`, `hasFiniteSupport_weilPrimeSum`, `summable_weilPrimeSum`: absolute convergence of the spectral zero sum, critical-line archimedean integral, and prime-power sum.

**Public declarations** (extracted from source; the module docstring lists none)

`bilatFourier`, `bilatFourier_def`, `differentiable_bilatFourier`, `exists_norm_bilatFourier_le_div_one_add_sq`, `bilatFourier_inversion`, `bilatFourier_conj_reflect`, `bilatFourier_exp_mul`, `IsSelbergClass.summable_analyticOrderNatAt_mul_bilatFourier`, `IsSelbergClass.integrable_weilArchimedean`, `hasFiniteSupport_weilPrimeSum`, `summable_weilPrimeSum`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Rudnick & Sarnak 1996](https://doi.org/10.1215/s0012-7094-96-08115-6), *Zeros of principal L-functions and random matrix theory*; [Murty 1994](https://doi.org/10.1090/s0273-0979-1994-00479-3), *Selberg's conjectures and Artin L-functions*


### Bombieri–Lagarias / Mazhouda Test Functions and Mellin–Laplace Transforms

`PaperLib.NumberTheory.SelbergClass.BombieriLagariasKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergClass/BombieriLagariasKernel.lean) · 70 public theorems · 9 definitions · 1,321 lines

Flags: 1 formalization caveat

This module develops the one-parameter Bombieri–Lagarias test functions and their compactly supported truncations used in the Weil–Barner explicit formula for generalized Li coefficients in the Selberg class.

**Main declarations**

- `bombieriLagariasPoly`, `bombieriLagariasPoly_def`, `bombieriLagariasPoly_zero`, `bombieriLagariasPoly_one`, `bombieriLagariasPoly_eval_zero`, `bombieriLagariasPoly_half`, `contDiff_bombieriLagariasPoly`, `continuous_bombieriLagariasPoly`, `differentiable_bombieriLagariasPoly`
- `bombieriLagariasKernel`, `bombieriLagariasKernel_def`, `bombieriLagariasKernel_zero`, `bombieriLagariasKernel_one`, `bombieriLagariasKernel_eval_zero`, `bombieriLagariasKernel_half`, `contDiff_bombieriLagariasKernel`, `continuous_bombieriLagariasKernel`, `differentiable_bombieriLagariasKernel`
- `bombieriLagariasTestFun`, `bombieriLagariasTestFun_def`, `bombieriLagariasTestFun_of_neg`, `bombieriLagariasTestFun_eval_zero`, `bombieriLagariasTestFun_of_pos`, `bombieriLagariasTestFun_zero`
- `bombieriLagariasTruncTestFun`, `bombieriLagariasTruncTestFun_def`, `bombieriLagariasTruncTestFun_zero`, `bombieriLagariasTruncTestFun_eval_zero`, `bombieriLagariasTruncTestFun_of_mem_Ioo`, `bombieriLagariasTruncTestFun_at_neg_log`, `bombieriLagariasTruncTestFun_eq_zero_of_pos`, `bombieriLagariasTruncTestFun_eq_zero_of_lt_neg_log`, `bombieriLagariasTruncTestFun_eq_zero_of_le_one`, `bombieriLagariasTruncTestFun_at_log_nat`, `bombieriLagariasTruncTestFun_at_neg_log_k`, `bombieriLagariasTruncTestFun_at_neg_log_k_eq`
- `weilTransform`, `weilTransform_def`, `bombieriLagariasTransform`, `bombieriLagariasTransform_def`, `bombieriLagariasTransform_zero_index`, `bombieriLagariasTruncTransform`, `bombieriLagariasTruncTransform_def`, `bombieriLagariasTruncTransform_zero_index`, `bombieriLagariasTruncTransform_of_le_one`, `bombieriLagariasTruncTransform_eq_intervalIntegral`
- `monomialExpAntideriv`, `monomialExpAntideriv_def`, `hasDerivAt_monomialExpAntideriv`, `integral_monomial_div_factorial_mul_exp`
- `bombieriLagariasTruncTransform_eq`, `bombieriLagariasTruncTransform_at_param`, `bombieriLagariasTruncTransform_zero`, `bombieriLagariasTruncTransform_one`
- `norm_truncTransform_sub_rational_le`, `exists_norm_truncTransform_sub_rational_le_of_le_re`, `exists_norm_truncTransform_one_sub_le`, `tendsto_bombieriLagariasTruncTransform_one`
- `integrable_bombieriLagariasTestFun_mul_exp`, `bombieriLagariasTransform_eq`, `tendsto_bombieriLagariasTruncTransform`, `tendstoUniformlyOn_bombieriLagariasTruncTransform`
- `IsMidpointNormalized`, `isMidpointNormalized_def`, `isMidpointNormalized_iff`, `isMidpointNormalized_of_continuous`, `not_isMidpointNormalized_indicator_zero`, `isMidpointNormalized_bombieriLagariasTestFun`, `isMidpointNormalized_bombieriLagariasTruncTestFun`, `not_isMidpointNormalized_bombieriLagariasTruncTestFun_at_one`
- `eVariationOn_bombieriLagariasTruncTestFun_mul_exp_abs_lt_top`, `boundedVariationOn_bombieriLagariasTruncTestFun_univ`, `boundedVariationOn_bombieriLagariasTruncTestFun`, `eVariationOn_bombieriLagariasTruncTestFun_barner_lt_top`, `exists_pos_eVariationOn_bombieriLagariasTruncTestFun_lt_top`, `isBigO_bombieriLagariasTruncTestFun_symm_phase`
- `sum_weighted_bombieriLagariasTruncTestFun_eq_general`, `sum_weighted_bombieriLagariasTruncTestFun_eq`, `sum_weil_arith_bombieriLagariasTruncTestFun_eq`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Bombieri & Lagarias 1999](https://doi.org/10.1006/jnth.1999.2392), *Complements to Li's Criterion for the Riemann Hypothesis*; [Smajlović 2010](https://doi.org/10.1016/j.jnt.2009.10.012), *On Li's criterion for the Riemann hypothesis for the Selberg class*


### Conrey–Ghosh Uniqueness of Admissible Gamma Factors

`PaperLib.NumberTheory.SelbergClass.ConreyGhosh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergClass/ConreyGhosh.lean) · 5 public theorems · 0 definitions · 643 lines

Proves the Conrey–Ghosh (1993) uniqueness theorem for archimedean Gamma factors in the extended Selberg class $\mathcal{S}^\sharp$: if $F : \mathbb{C} \to \mathbb{C}$ is holomorphic on $\mathbb{C} \setminus \{1\}$, nonzero somewhere on $\mathrm{Re}(s) > 1$, and satisfies the strip functional equation for two admissible Gamma factors $g_1$ and $g_2$, then $g_1(s) = c\,g_2(s)$ identically on $\mathbb{C}$ for a nonzero constant $c \in \mathbb{C}^\times$ with $\omega_2 = \omega_1 \overline{c} / c$.

**Main declarations**

- `SelbergClass.GammaFactor.eval_eq_const_mul_of_eqOn_re_pos`: analytic continuation of $g_1(s) = c\,g_2(s)$ from $\mathrm{Re}(s) > 0$ to all of $\mathbb{C}$ via entire reciprocals.
- `SelbergClass.HasFunctionalEquation.gammaFactor_eq_const_mul`: Conrey–Ghosh (1993) uniqueness of admissible Gamma factors for any function holomorphic away from $s = 1$ and nonzero on $\mathrm{Re}(s) > 1$.
- `SelbergClass.ExtendedSelbergFunction.IsExtendedSelbergClass.gammaFactor_eq_const_mul`: specialization to elements of the extended Selberg class $\mathcal{S}^\sharp$.
- `SelbergClass.hasFunctionalEquation_zero_any_gammaFactor`, `SelbergClass.exists_admissible_not_const_mul`: sharpness witnesses demonstrating necessity of the nonvanishing hypothesis $\exists s_0,\, \mathrm{Re}(s_0) > 1 \wedge F(s_0) \ne 0$.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Conrey & Ghosh 1993](https://doi.org/10.1215/s0012-7094-93-07225-0), *On the Selberg class of Dirichlet series: small degrees*; [Kaczorowski & Perelli 1999](https://doi.org/10.1007/bf02392574), *On the structure of the Selberg class, I: 0 &lt;= d &lt;= 1*


### Weil / Rudnick–Sarnak Explicit Formula in the Selberg Class

`PaperLib.NumberTheory.SelbergClass.ExplicitFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergClass/ExplicitFormula.lean) · 1 public theorems · 3 definitions · 1,472 lines

Unconditional Weil / Rudnick–Sarnak explicit formula for $L$-functions $F$ in the Selberg class $\mathcal{S}$ (Rudnick–Sarnak 1996, *Duke Math. J.* 81, Proposition 2.1):

- `IsSelbergClass.weilExplicitFormula`: exact spectral-to-arithmetic identity relating the multiplicity-weighted zero sum of $\xi_F$ to the pole residues at $s = 0, 1$, the archimedean digamma integral, and the generalized von Mangoldt prime-power sum for every $u \in C_c^2(\mathbb{R}, \mathbb{C})$.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSelbergClass.weilExplicitFormula`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Rudnick & Sarnak 1996](https://doi.org/10.1215/s0012-7094-96-08115-6), *Zeros of principal L-functions and random matrix theory*; [Murty 1994](https://doi.org/10.1090/s0273-0979-1994-00479-3), *Selberg's conjectures and Artin L-functions*


### The Extended Selberg Class and Asymmetric Functional Equation

`PaperLib.NumberTheory.SelbergClass.Extended` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergClass/Extended.lean) · 57 public theorems · 11 definitions · 859 lines

Flags: 2 formalization caveats

Develops the **extended Selberg class** $\mathcal{S}^\sharp$ of Kaczorowski and Perelli (*Acta Math.* 182 (1999), 207–241) on `SelbergClass.SelbergLFunction` under standard Lean axioms: archimedean invariants, reflection involution, `IsExtendedSelbergClass`, asymmetric functional equation, vertical-strip polynomial growth, and canonical examples.

**Main declarations**

- `SelbergClass.SelbergLFunction.invariantRootNumber`, `tauInvariant`, `absTauInvariant`, `xiInvariant`, `etaInvariant`, `internalShift`, `sineFactor`, `asymmetricGammaFactor`, `spectrum`, `polePoint`, `sineFactor_mul_asymmetricGammaFactor_refl`
- `SelbergClass.SelbergLFunction.IsExtendedSelbergClass`, `isExtendedSelbergClass_one`, `IsExtendedSelbergClass.funVal_eq_asymmetric`, `isExtendedSelbergClass_riemannZeta`, `IsExtendedSelbergClass.exists_verticalStrip_poly_bound`, `exists_not_isExtendedSelbergClass`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Kaczorowski & Perelli 1999](https://doi.org/10.1007/bf02392574), *On the structure of the Selberg class, I: 0 &lt;= d &lt;= 1*; [Kaczorowski & Perelli 2002](https://doi.org/10.1007/s00222-002-0236-9), *On the structure of the Selberg class, V: 1 &lt; d &lt; 5/3*


### Admissible Gamma Factors and the Extended Selberg Class

`PaperLib.NumberTheory.SelbergClass.ExtendedClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergClass/ExtendedClass.lean) · 56 public theorems · 17 definitions · 551 lines

Reusable analytic number theory foundations for archimedean Gamma factors $\gamma(s) = Q^s \prod_{j=1}^r \Gamma(\lambda_j s + \mu_j)$, their Kaczorowski–Perelli structural invariants ($d$, $q$, $\omega^*$, and the Bernoulli polynomial invariants $H_n$), the functional equation on the open critical strip $0 < \mathrm{Re}(s) < 1$, and the extended Selberg class $\mathcal{S}^\sharp$ (dropping the Euler product and Ramanujan bound from $\mathcal{S}$).

**Main declarations**

- `SelbergClass.GammaFactor`: archimedean Gamma factor carrying root number $\omega \in \mathbb{C}$, scale $Q \in \mathbb{R}$, and multiset of parameter pairs $(\lambda_j, \mu_j) \in \mathbb{R} \times \mathbb{C}$.
- `SelbergClass.GammaFactor.IsAdmissible`, `SelbergClass.GammaFactor.IsReduced`: admissibility ($|\omega| = 1$, $Q > 0$, $\lambda_j > 0$, $\mathrm{Re}(\mu_j) \ge 0$) and reducedness ($0 \le \mathrm{Re}(\mu_j) < 1$).
- `SelbergClass.GammaFactor.eval`, `SelbergClass.GammaFactor.conjEval`: meromorphic evaluation $\gamma(s)$ and conjugate-reflected evaluation $\overline{\gamma(\overline{s})}$, together with holomorphy and nonvanishing on $\mathrm{Re}(s) > 0$ and entirety of $s \mapsto \gamma(s)^{-1}$.
- `SelbergClass.GammaFactor.degree`, `SelbergClass.GammaFactor.archLambdaProd`, `SelbergClass.GammaFactor.structuralConductor`, `SelbergClass.GammaFactor.invRootNumber`, `SelbergClass.GammaFactor.hInvariant`: Kaczorowski–Perelli structural invariants.
- `SelbergClass.HasFunctionalEquation`, `SelbergClass.ExtendedSelbergFunction`, `SelbergClass.ExtendedSelbergFunction.IsExtendedSelbergClass`: functional equation and the extended Selberg class $\mathcal{S}^\sharp$, together with the embedding `SelbergClass.SelbergLFunction.IsSelbergClass.isExtendedSelbergClass` and positive/negative witnesses (`1`, $\zeta$, $0$, non-admissible and non-reduced Gamma factors).

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Kaczorowski & Perelli 1999](https://doi.org/10.1007/bf02392574), *On the structure of the Selberg class, I: 0 &lt;= d &lt;= 1*; [Conrey & Ghosh 1993](https://doi.org/10.1215/s0012-7094-93-07225-0), *On the Selberg class of Dirichlet series: small degrees*


### Horizontal Logarithmic-Derivative Bounds Avoiding Zeros in the Selberg Class

`PaperLib.NumberTheory.SelbergClass.HorizontalLogDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergClass/HorizontalLogDeriv.lean) · 1 public theorems · 0 definitions · 943 lines

Horizontal contour bounds for the logarithmic derivative $\xi_F'/\xi_F$ of completed $L$-functions $F$ in the Selberg class $\mathcal{S}$:

- `IsSelbergClass.exists_norm_logDeriv_xiFunction_le_log_sq`: for every $F \in \mathcal{S}$, there exists $C > 0$ such that for every $k \in \mathbb{N}$ there is a height $T \in [k, k + 1]$ avoiding all zero ordinates of $\xi_F$ with $$\|(\xi_F'/\xi_F)(x \pm i T)\| \le C \log^2(k + 4) \qquad (-1 \le x \le 2),$$ proved via vertical Stirling bounds, Phragmén–Lindelöf on $[-5, 6]$, Borel–Carathéodory on a locally logarithm-free factorization of $\xi_F$, and pigeonhole separation from zeros.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSelbergClass.exists_norm_logDeriv_xiFunction_le_log_sq`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Rudnick & Sarnak 1996](https://doi.org/10.1215/s0012-7094-96-08115-6), *Zeros of principal L-functions and random matrix theory*; [Conrey & Ghosh 1993](https://doi.org/10.1215/s0012-7094-93-07225-0), *On the Selberg class of Dirichlet series: small degrees*


### Integer-Order Hurwitz Zeta Series, Digamma Expansions, and Chebyshev Critical-Line Calculus

`PaperLib.NumberTheory.SelbergClass.HurwitzChebyshev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergClass/HurwitzChebyshev.lean) · 74 public theorems · 5 definitions · 1,266 lines

Flags: 1 formalization caveat

Reusable analytic infrastructure linking the integer-order Hurwitz zeta series `hurwitzZetaNat`, `Complex.polygamma` / `Complex.digamma`, complex Bose–Einstein/Laplace integrals on $(0, \infty)$, Chebyshev polynomial calculus (`Polynomial.Chebyshev.T`, `Polynomial.Chebyshev.U`), and the critical-line Möbius ratio $w_a(\gamma) = \frac{(1/2 + i\gamma) - a}{(1/2 + i\gamma) + a - 1}$.

**Main declarations**

- **Hurwitz zeta series**: `hurwitzZetaNat`, `hurwitzZetaNat_def`, `summable_norm_hurwitzZetaNat_term`, `summable_hurwitzZetaNat_term`, `hasSum_hurwitzZetaNat`, `not_summable_hurwitzZetaNat_zero`, `not_summable_inv_add_real`, `not_summable_hurwitzZetaNat_one`, `hurwitzZetaNat_zero`, `hurwitzZetaNat_one`, `hurwitzZetaNat_add_one`, `hurwitzZetaNat_add_nat`, `hurwitzZetaNat_conj`, `norm_hurwitzZetaNat_le`, `hurwitzZetaNat_ofReal_re_ge`.
- **Polygamma bridge & scaled derivatives**: `polygamma_eq_hurwitzZetaNat`, `hurwitzZetaNat_eq_polygamma`, `hurwitzZetaNat_two_one`, `hurwitzZetaNat_two_one_half`, `iteratedDeriv_comp_digamma`, `iteratedDeriv_comp_digamma_eq_hurwitzZetaNat`.
- **Digamma series & shift expansion**: `summable_digamma_euler_series`, `digamma_eq_euler_series`, `isBigO_digamma_nat_add_one_sub_log`, `summable_norm_pow_mul_hurwitzZetaNat`, `summable_pow_mul_hurwitzZetaNat`, `digamma_sub_digamma_eq_tsum`, `not_summable_pow_mul_hurwitzZetaNat_of_le_norm`.
- **Complex Bose–Einstein / Laplace integrals**: `integrableOn_pow_mul_exp_neg_mul_complex_Ioi`, `integral_pow_mul_exp_neg_mul_complex_Ioi`, `integrableOn_pow_mul_exp_div_one_sub_exp_complex`, `integral_pow_mul_exp_div_one_sub_exp_Ioi`, `integrableOn_exp_sub_exp_div_one_sub_exp_complex`, `digamma_sub_digamma_eq_integral_complex`.
- **Chebyshev $T$/$U$ calculus**: `hasDerivAt_chebyshev_T_eval_int`, `hasDerivAt_chebyshev_T_eval`, `intervalIntegral_chebyshev_U_comp_of_hasDerivAt`, `intervalIntegral_chebyshev_U_comp`, `re_zpow_eq_chebyshev_T_eval_re`, `re_pow_eq_chebyshev_T_eval_re`, `im_pow_succ_eq_chebyshev_U_eval_re`, `re_one_sub_pow_eq_chebyshev`.
- **Critical-line ratio & smooth angle**: `criticalLineRatio`, `criticalLineRatio_def`, `criticalLineCosArg`, `criticalLineCosArg_def`, `criticalLineSinArg`, `criticalLineSinArg_def`, `criticalLineAngle`, `criticalLineAngle_def`, `criticalLineCosArg_eq`, `criticalLineCosArg_eq_expanded`, `criticalLineCosArg_eq_one_sub`, `criticalLineSinArg_eq`, `norm_criticalLineRatio`, `norm_criticalLineRatio_of_ne_half`, `criticalLineCosArg_sq_add_sinArg_sq`, `criticalLineCosArg_neg`, `criticalLineSinArg_neg`, `criticalLineRatio_neg`, `criticalLineCosArg_zero`, `criticalLineSinArg_zero`, `criticalLineCosArg_mem_Icc`, `strictMonoOn_criticalLineCosArg`, `tendsto_criticalLineCosArg_atTop`, `hasDerivAt_criticalLineCosArg`, `hasDerivAt_criticalLineCosArg_of_ne_half`, `re_one_sub_criticalLineRatio_pow`, `intervalIntegral_criticalLineCosArg_chebyshev_U`, `criticalLineAngle_zero`, `criticalLineAngle_eq_two_mul_arctan_inv`, `cos_criticalLineAngle`, `sin_criticalLineAngle`, `exp_neg_criticalLineAngle_mul_I`, `cos_nat_mul_criticalLineAngle`, `hasDerivAt_criticalLineAngle`, `hasDerivAt_one_sub_cos_nat_mul_criticalLineAngle`, `hasDerivAt_one_sub_cos_nat_mul_criticalLineAngle_eq_chebyshev_U`, `tendsto_criticalLineAngle_atTop_of_lt_half`.

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Bombieri & Lagarias 1999](https://doi.org/10.1006/jnth.1999.2392), *Complements to Li's Criterion for the Riemann Hypothesis*; [Smajlović 2010](https://doi.org/10.1016/j.jnt.2009.10.012), *On Li's criterion for the Riemann hypothesis for the Selberg class*


### Möbius Li Factors and Unconditional Bombieri–Lagarias Equivalence

`PaperLib.NumberTheory.SelbergClass.LiFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergClass/LiFactor.lean) · 106 public theorems · 12 definitions · 1,472 lines

General $\beta$-shifted Möbius Li factors $$w_{a,\beta}(\rho) = \frac{\rho - a}{\rho + a - 2\beta}, \qquad \lambda(n; a, \beta) = \sum_{k \in \iota} \mathrm{Re}\!\left(1 - w_{a,\beta}(\rho_k)^n\right)$$ over arbitrary (possibly infinite) indexed multisets `ρ : ι → ℂ` satisfying the Blaschke condition $\sum_k (1 + |\mathrm{Re}(\rho_k)|) / (1 + \|\rho_k + a - 2\beta\|)^2 < \infty$ and pole exclusion $\rho_k \ne 2\beta - a$.

**Main declarations**

- **Factors & terms**: `mobiusLiFactor`, `criticalMobiusLiFactor`, `classicalLiFactor`, `generalizedLiTerm`, `generalizedLiTermZ`, `modifiedLiTerm`, `modifiedLiTermZ`, `classicalLiTermZ`, `modifiedLiReSum`, `modifiedLiCoeffRe`, `classicalLiCoeffRe`, `criticalMobiusLiFactor_zero_inv`, `modifiedLiTermZ_zero_neg`, `modifiedLiCoeffRe_zero_eq_classicalLiCoeffRe`.
- **Geometry & reflections**: `mobiusLiFactor_eq_one_add`, `criticalMobiusLiFactor_eq_one_add`, `norm_sq_sub_norm_sq_mobius`, `norm_mobiusLiFactor_sq`, `norm_criticalMobiusLiFactor_sq`, `norm_mobiusLiFactor_eq_one_iff`, `norm_mobiusLiFactor_le_one_iff_of_lt`, `norm_mobiusLiFactor_lt_one_iff_of_lt`, `one_lt_norm_mobiusLiFactor_iff_of_lt`, `norm_mobiusLiFactor_le_one_iff_of_gt`, `norm_mobiusLiFactor_lt_one_iff_of_gt`, `one_lt_norm_mobiusLiFactor_iff_of_gt`, `mobiusLiFactor_conj_refl`, `mobiusLiFactor_refl`, `generalizedLiTermZ_conj_refl`, `generalizedLiTermZ_refl`, `classicalLiTermZ_conj_refl`, `tsum_re_generalizedLiTermZ_neg_of_equiv`, `re_one_sub_pow_eq_cos`, `re_one_sub_pow_nonneg_of_norm_le_one`, `re_one_sub_pow_pos_of_norm_lt_one`.
- **Telescoping & Blaschke summability**: `one_sub_pow_eq_linear_sub_quad`, `abs_re_one_sub_pow_le_of_norm_le`, `abs_re_one_sub_one_add_pow_le`, `HasBlaschkeConvergence`, `hasBlaschkeConvergence_iff_unshifted`, `finite_norm_le_of_hasBlaschkeConvergence`, `summable_norm_sub_one_sq`, `summable_abs_norm_sq_sub_one`, `summable_abs_re_sub_one`, `tendsto_norm_sub_one_cofinite`, `tendsto_norm_mobiusLiFactor_cofinite`, `summable_abs_re_generalizedLiTerm`, `summable_re_generalizedLiTerm`, `modifiedLiReSum_le_quadratic`, `exists_poly_bound_modifiedLiReSum`, `forall_root_test_le_one_of_norm_le_one`.
- **Dirichlet & oscillation**: `dirichlet_simultaneous_cos_ge_half`, `exists_neg_exp_of_exists_norm_gt_one`, `exists_root_test_gt_one_of_exists_norm_gt_one`.
- **Main TFAE theorems**: `norm_le_one_tfae`, `modified_bombieri_lagarias_tfae`, `modified_bombieri_lagarias_tfae_of_lt`, `symmetric_conj_refl_tfae`, `symmetric_refl_tfae`, `critical_line_tfae`, `critical_line_refl_tfae`, `forall_re_eq_of_isBigO_poly`, `forall_re_eq_of_abs_poly_bound`, `forall_re_eq_of_isBigO_poly_refl`.
- **Witnesses & counterexamples**: `modifiedLiReSum_empty`, `hasBlaschkeConvergence_witness_nat`, `not_hasBlaschkeConvergence_zero_nat`, `pole_misprint_counterexample`, `critical_line_zero_term_witness`, `footnote_sign_flip_counterexample`, `subsequence_oscillation_witness`.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Li 1997](https://doi.org/10.1006/jnth.1997.2137), *The Positivity of a Sequence of Numbers and the Riemann Hypothesis*; [Bombieri & Lagarias 1999](https://doi.org/10.1006/jnth.1999.2392), *Complements to Li's Criterion for the Riemann Hypothesis*; [Smajlović 2010](https://doi.org/10.1016/j.jnt.2009.10.012), *On Li's criterion for the Riemann hypothesis for the Selberg class*


### Logarithmic Derivative Identities in the Selberg Class

`PaperLib.NumberTheory.SelbergClass.LogDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergClass/LogDerivative.lean) · 5 public theorems · 0 definitions · 904 lines

Logarithmic derivative identities for $L$-functions $F$ in the Selberg class $\mathcal{S}$ (Rudnick–Sarnak 1996, *Duke Math. J.* 81, Proposition 2.1):

1. **Prime Euler-product coefficient identification and absolute convergence** (`logDerivCoeff_prime_eq_coeff`, `lSeriesSummable_logDerivCoeff`): matching $b_F(p) = a_F(p)$ at primes by truncated exponential comparison of Dirichlet polynomials and combining the Ramanujan bound at primes with the Euler-product bound at higher prime powers to prove absolute convergence of $L(b_F, s)$ on $\mathrm{Re}(s) > 1$.
2. **Half-plane logarithmic derivative of $F(s)$** (`logDeriv_funVal_eq_neg_LSeries_genVonMangoldt`): $F'(s)/F(s) = -L(\Lambda_F, s) = -\sum_{n=1}^\infty \Lambda_F(n) n^{-s}$ for $\mathrm{Re}(s) > 1$.
3. **Half-plane logarithmic derivative of $\xi_F(s)$** (`logDeriv_xiFunction_eq_of_one_lt_re`): explicit decomposition of $\xi_F'(s)/\xi_F(s)$ on $\mathrm{Re}(s) > 1$ into pole terms, conductor logarithm, digamma sum, and generalized von Mangoldt Dirichlet series.
4. **Functional-equation reflection** (`logDeriv_xiFunction_one_sub_conj`): $(\xi_F'/\xi_F)(1 - \overline{s}) = -\overline{(\xi_F'/\xi_F)(s)}$ for all $s \in \mathbb{C}$.

**Main declarations**

- `SelbergClass.SelbergLFunction.IsSelbergClass.logDerivCoeff_prime_eq_coeff`
- `SelbergClass.SelbergLFunction.IsSelbergClass.lSeriesSummable_logDerivCoeff`
- `SelbergClass.SelbergLFunction.IsSelbergClass.logDeriv_funVal_eq_neg_LSeries_genVonMangoldt`
- `SelbergClass.SelbergLFunction.IsSelbergClass.logDeriv_xiFunction_eq_of_one_lt_re`
- `SelbergClass.SelbergLFunction.IsSelbergClass.logDeriv_xiFunction_one_sub_conj`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Rudnick & Sarnak 1996](https://doi.org/10.1215/s0012-7094-96-08115-6), *Zeros of principal L-functions and random matrix theory*; [Conrey & Ghosh 1993](https://doi.org/10.1215/s0012-7094-93-07225-0), *On the Selberg class of Dirichlet series: small degrees*


### Local and Cumulative Zero-Counting Bounds in the Selberg Class

`PaperLib.NumberTheory.SelbergClass.ZeroDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergClass/ZeroDensity.lean) · 6 public theorems · 0 definitions · 861 lines

Local unit-height and cumulative box zero-counting upper bounds for completed $L$-functions $\xi_F$ in the Selberg class $\mathcal{S}$:

1. **Local zero-density bound in unit-height bands** (`exists_zeroCount_band_le_log`): for every $F \in \mathcal{S}$, there exists $C > 0$ such that the number of zeros of $\xi_F$ in $[0, 1] \times [T, T + 1]$, counted with multiplicity, is at most $C \log(|T| + 2)$ for all $T \in \mathbb{R}$, proved via vertical Stirling bounds, Phragmén–Lindelöf on $[-2, 6]$, and Jensen's inequality on `closedBall (2 + I * T) 4`.
2. **Cumulative zero-density bound** (`exists_zeroCount_box_le_mul_log`): for every $F \in \mathcal{S}$, there exists $C > 0$ such that the number of zeros of $\xi_F$ with $|\mathrm{Im}(\rho)| \le T$, counted with multiplicity, is at most $C T \log T$ for all $T \ge 2$.

**Main declarations**

- `SelbergClass.SelbergLFunction.IsSelbergClass.exists_vertical_gamma_prod_bounds`
- `SelbergClass.SelbergLFunction.IsSelbergClass.exists_vertical_line_xiFunction_bound`
- `SelbergClass.SelbergLFunction.IsSelbergClass.exists_vertical_strip_xiFunction_bound`
- `SelbergClass.SelbergLFunction.IsSelbergClass.exists_center_xiFunction_lower_bound`
- `SelbergClass.SelbergLFunction.IsSelbergClass.exists_zeroCount_band_le_log`
- `SelbergClass.SelbergLFunction.IsSelbergClass.exists_zeroCount_box_le_mul_log`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Conrey & Ghosh 1993](https://doi.org/10.1215/s0012-7094-93-07225-0), *On the Selberg class of Dirichlet series: small degrees*; [Rudnick & Sarnak 1996](https://doi.org/10.1215/s0012-7094-96-08115-6), *Zeros of principal L-functions and random matrix theory*


