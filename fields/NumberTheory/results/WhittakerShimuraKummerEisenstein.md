# Whittaker Shimura Kummer Eisenstein

Area `PaperLib.NumberTheory.WhittakerShimuraKummerEisenstein` of DeepMind's PaperLib: 11 modules, 204 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ComplexGaussianGamma` | 5 | Complex Gaussian Integrals and Complex Gamma Integral |
| `ContourFourierVanishing` | 3 | Contour-Shifting Fourier Vanishing for Shimura's Integral at $s = 0$ |
| `DirichletBernoulliMeasure` | 18 | p-Adic Dirichlet Bernoulli Measures and Euler-Removed Kummer Congruences |
| `HermitianConeGamma` | 36 | Positive-Definite Hermitian Cone, Block Schur Decomposition, and Matrix Gamma Function |
| `HolomorphicFourierFormula` | 20 | Holomorphic Limit Fourier Formula for Shimura's Confluent Hypergeometric Integral |
| `MatrixLaplaceTransform` | 4 | Complexified Hermitian Matrix Laplace Transform |
| `ShimuraConfluentHypergeometric` | 9 | Shimura Confluent Hypergeometric Integral on Hermitian Tube Domains |
| `SiegelKummerCongruence` | 21 | Siegel Eisenstein Period Cancellation, Local Euler Sums, and Mod-$p$ Congruences |
| `SiegelPadicKummer` | 15 | p-Adic Siegel Eisenstein Measures and Kummer Congruences |
| `SiegelPadicMeasure` | 43 | p-Adic Unit Measures, Universal Kummer Congruences, and Mazur Bernoulli Measures |
| `SiegelPolynomialsIntegrality` | 30 | Local Hermitian Siegel Polynomials, Algebraic $q$-Expansions, and $p$-Adic Integrality |

### Complex Gaussian Integrals and Complex Gamma Integral

`PaperLib.NumberTheory.WhittakerShimuraKummerEisenstein.ComplexGaussianGamma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/WhittakerShimuraKummerEisenstein/ComplexGaussianGamma.lean) · 5 public theorems · 1 definitions · 624 lines

This module proves the complex Gaussian integral on $\mathbb{C}$ and $\mathbb{C}^n$ for any positive definite Hermitian matrix $A$, as well as the complex Gamma integral on $(0, \infty)$ for $\mathrm{Re}(z) > 0$.

**Main declarations**

- `SiegelEisenstein.integral_cexp_neg_mul_normSq`: one-dimensional complex Gaussian integral $\int_{\mathbb{C}} e^{-b |w|^2}\,dw = \pi / b$.
- `SiegelEisenstein.integrable_fin_cexp_neg_mul_posDef_inv`, `SiegelEisenstein.integral_fin_cexp_neg_mul_posDef_inv`: multi-dimensional complex Gaussian integral $\int_{\mathbb{C}^n} \exp(-z\, w^* A^{-1} w)\,dw = (\pi / z)^n \det A$.
- `SiegelEisenstein.integrableOn_cpow_mul_cexp_neg_mul_Ioi`, `SiegelEisenstein.integral_cpow_mul_cexp_neg_mul_Ioi`: complex Gamma integral $\int_0^\infty t^{a - 1} e^{-z t}\,dt = z^{-a} \Gamma(a)$ for $\mathrm{Re}(a), \mathrm{Re}(z) > 0$.

**Literature-linked results**

- *theorem, exact match* — Complex positive-definite Gaussian matrix integrals and gamma evaluations (5 declarations; Shimura 1982; Shimura 1997)

**Sources**: [Shimura 1982](https://doi.org/10.1007/bf01461465), *Confluent hypergeometric functions on tube domains*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Freitag 1991](https://doi.org/10.1007/bfb0093829), *Singular Modular Forms and Theta Relations*; [Shimura 2010](https://doi.org/10.1090/surv/082), *Arithmeticity in the Theory of Automorphic Forms*


### Contour-Shifting Fourier Vanishing for Shimura's Integral at $s = 0$

`PaperLib.NumberTheory.WhittakerShimuraKummerEisenstein.ContourFourierVanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/WhittakerShimuraKummerEisenstein/ContourFourierVanishing.lean) · 3 public theorems · 1 definitions · 730 lines

This module provides an independent, direct Cauchy contour-shifting proof of the holomorphic limit Fourier vanishing theorem at $s = 0$ for Shimura's confluent hypergeometric integral $\Xi(Y, \beta; k, 0)$ whenever $\beta \in \mathrm{Herm}_n(\mathbb{C})$ has a strictly negative eigenvalue and $k \ge 2n$, under standard Lean axioms.

**Main declarations**

- `SiegelEisenstein.integral_linear_inv_pow_cexp_eq_zero`: one-dimensional Cauchy contour vanishing of $\int_{\mathbb{R}} (x + a)^{-k} e^{-2\pi i t x}\,dx$ for $k \ge 2$, $\mathrm{Im}(a) > 0$, and $t < 0$.
- `SiegelEisenstein.integral_linear_inv_pow_cexp_neg_one_witness`: concrete non-degenerate witness at $k = 2$, $a = i$, and $t = -1$.
- `SiegelEisenstein.shimuraXi_zero_eq_zero_of_hasNegEigenvalue_cauchy`: direct proof that $\Xi(Y, \beta; k, 0) = 0$ for $k \ge 2n$, $Y \in \mathrm{Herm}_n^+(\mathbb{C})$, and $\beta$ having a negative eigenvalue.

**Literature-linked results**

- *theorem, exact match* — Cauchy contour-shifting proof of holomorphic vanishing of Shimura's integral at non-positive eigenvalues (3 declarations; Shimura 1982; Shimura 1997)

**Sources**: [Shimura 1982](https://doi.org/10.1007/bf01461465), *Confluent hypergeometric functions on tube domains*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Freitag 1991](https://doi.org/10.1007/bfb0093829), *Singular Modular Forms and Theta Relations*; [Shimura 2010](https://doi.org/10.1090/surv/082), *Arithmeticity in the Theory of Automorphic Forms*


### p-Adic Dirichlet Bernoulli Measures and Euler-Removed Kummer Congruences

`PaperLib.NumberTheory.WhittakerShimuraKummerEisenstein.DirichletBernoulliMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/WhittakerShimuraKummerEisenstein/DirichletBernoulliMeasure.lean) · 18 public theorems · 5 definitions · 806 lines

This module constructs the bounded `p`-adic Leopoldt/Mazur generalized Bernoulli measure `μ_χ ∈ D(ℤ_[p], ℤ_[p])` for any Dirichlet character `χ : DirichletCharacter ℤ_[p] N` with `¬ p ∣ N`, proves its Cartier `ψ`-eigenmeasure law `ψ(μ_χ) = χ(p) • μ_χ`, and restricts it to the unit group `ℤ_[p]ˣ` to interpolate `(1 - χ(p) p^{k - 1}) (-B_{k, χ} / k)` with full mod-`p^m` Kummer congruences.

**Main declarations**

- `SiegelEisenstein.cyclotomicDenomPoly`, `SiegelEisenstein.dirichletNumerPoly`, `SiegelEisenstein.dirichletBernoulliSeries`: the rational power series `P_χ(X) / Q_N(X) ∈ ℤ_[p]⟦X⟧` satisfying `((1 + X)^N - 1) F_χ(X) = ∑_{a<N} χ(a) (1 + X)^a` for `χ ≠ 1`.
- `SiegelEisenstein.dirichletBernoulliMeasure`, `SiegelEisenstein.dirichletBernoulliMeasure_ordinaryMoment`: the `p`-adic measure `μ_χ` whose `k`-th moment equals `B_{k + 1, χ} / (k + 1)`.
- `SiegelEisenstein.psiSeries_dirichletBernoulliSeries`, `SiegelEisenstein.psiMeasure_dirichletBernoulliMeasure`: exact Cartier `ψ`-eigenmeasure identity `ψ(μ_χ) = χ(p) • μ_χ`.
- `SiegelEisenstein.dirichletBernoulliUnitMeasure`, `SiegelEisenstein.dirichletBernoulliUnitMeasure_apply_unitsPowCharacter`, `SiegelEisenstein.dirichletBernoulliUnitMeasure_kummer`: unit-group Bernoulli measure interpolating `(1 - χ(p) p^{k - 1}) (-B_{k, χ} / k)` and its mod-`p^m` Kummer congruence.
- `SiegelEisenstein.dirichletBernoulliUnitMeasure_chi4_five_witness`: concrete `χ_{-4}` witness at `p = 5`, `k = 3`, and mod-`5^2` congruence to `k' = 23`.

**Literature-linked results**

- *theorem, exact match* — p-Adic Leopoldt/Mazur generalized Bernoulli measures, Amice transforms, and Kummer congruences (18 declarations; Kubota & Leopoldt 1964; Leopoldt 1975; Katz 1978; Serre 2009)

**Sources**: [Kubota & Leopoldt 1964](https://doi.org/10.1515/crll.1964.214-215.328), *Eine p-adische Theorie der Zetawerte. Teil I: Einführung der p-adischen Dirichletschen L-Funktionen*; [Leopoldt 1975](https://doi.org/10.1515/crll.1975.274-275.224), *Eine p-adische Theorie der Zetawerte. II*; [Katz 1978](https://doi.org/10.1007/bf01390187), *p-Adic L-functions for CM fields*; [Serre 2009](https://doi.org/10.1007/978-3-540-37802-0_4), *Formes modulaires et fonctions zêta p-adiques*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Koblitz 1977](https://doi.org/10.1007/978-1-4684-0047-2), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*


### Positive-Definite Hermitian Cone, Block Schur Decomposition, and Matrix Gamma Function

`PaperLib.NumberTheory.WhittakerShimuraKummerEisenstein.HermitianConeGamma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/WhittakerShimuraKummerEisenstein/HermitianConeGamma.lean) · 36 public theorems · 8 definitions · 1,054 lines

This module develops the measure-theoretic geometry of the cone $\mathrm{Herm}_n^+(\mathbb{C})$ of positive definite $n \times n$ complex Hermitian matrices equipped with the coordinate Lebesgue measure `TauCeti.hermitianLebesgue n`.

**Main declarations**

- `SiegelEisenstein.hermPosDefSet`, `SiegelEisenstein.isOpen_hermPosDefSet`, `SiegelEisenstein.measurableSet_hermPosDefSet`, `SiegelEisenstein.hasNegEigenvalue`: the open convex positive-definite cone and negative-eigenvalue locus in `selfAdjoint.submodule ℝ (Matrix (Fin n) (Fin n) ℂ)`.
- `SiegelEisenstein.hermBlockEquiv`, `SiegelEisenstein.measurePreserving_hermBlockEquiv`, `SiegelEisenstein.hermBlock_posDef_iff`, `SiegelEisenstein.hermBlock_det`: the measure-preserving block Schur decomposition $\mathrm{Herm}_{n+1}(\mathbb{C}) \simeq \mathrm{Herm}_n(\mathbb{C}) \times \mathbb{C}^n \times \mathbb{R}$.
- `SiegelEisenstein.hermitianGamma`, `SiegelEisenstein.hermitianGamma_succ`, `SiegelEisenstein.hermitianGamma_nat_eq`: the Hermitian matrix Gamma function $\Gamma_n(s) = \pi^{n(n-1)/2} \prod_{j=0}^{n-1} \Gamma(s - j)$.
- `SiegelEisenstein.hermDiagCongr`, `SiegelEisenstein.det_hermDiagCongr`, `SiegelEisenstein.map_hermDiagCongr_hermitianLebesgue`, `SiegelEisenstein.setIntegral_hermitianLebesgue_hermDiagCongr`: congruence transformation of `TauCeti.hermitianLebesgue n` by real diagonal matrices.

**Literature-linked results**

- *theorem, exact match* — Positive-definite Hermitian cone geometry, block Schur decomposition, and matrix gamma function (36 declarations; Shimura 1982; Shimura 1997)

**Sources**: [Shimura 1982](https://doi.org/10.1007/bf01461465), *Confluent hypergeometric functions on tube domains*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Freitag 1991](https://doi.org/10.1007/bfb0093829), *Singular Modular Forms and Theta Relations*; [Shimura 2010](https://doi.org/10.1090/surv/082), *Arithmeticity in the Theory of Automorphic Forms*


### Holomorphic Limit Fourier Formula for Shimura's Confluent Hypergeometric Integral

`PaperLib.NumberTheory.WhittakerShimuraKummerEisenstein.HolomorphicFourierFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/WhittakerShimuraKummerEisenstein/HolomorphicFourierFormula.lean) · 20 public theorems · 4 definitions · 1,222 lines

This module establishes the holomorphic limit ($s = 0$) Fourier evaluation and vanishing laws for Shimura's confluent hypergeometric integral $\Xi(Y, \beta; k, 0)$ on $\mathrm{Herm}_n(\mathbb{C})$ under both `TauCeti.hermitianLebesgue n` and the Frobenius Euclidean `volume` measure.

**Main declarations**

- `SiegelEisenstein.hermitianGammaFrob`: the Frobenius-normalized Siegel Gamma factor $\Gamma_n^{\mathrm{Frob}}(s) = 2^{n(n-1)/2} \Gamma_n(s)$.
- `SiegelEisenstein.shimuraXiReg`, `SiegelEisenstein.shimuraXiVolume`: Gaussian-regularized integrals and Frobenius-volume Shimura integrals.
- `SiegelEisenstein.tendsto_shimuraXiReg_of_posDef`, `SiegelEisenstein.tendsto_shimuraXiReg_of_hasNegEigenvalue`, `SiegelEisenstein.tendsto_shimuraXiReg_of_not_posDef`: evaluation and vanishing of the Gaussian-regularized limit $\varepsilon \to 0^+$ for all $k \ge n$ (resp. $k > n$).
- `SiegelEisenstein.shimuraXi_zero_eq_of_posDef`, `SiegelEisenstein.shimuraXiVolume_zero_eq_of_posDef`: exact holomorphic Fourier formula at $s = 0$ for $k \ge 2n$ and $\beta \in \mathrm{Herm}_n^+(\mathbb{C})$.
- `SiegelEisenstein.shimuraXi_zero_eq_zero_of_hasNegEigenvalue`, `SiegelEisenstein.shimuraXi_zero_eq_zero_of_not_posDef`: vanishing on matrices with a negative eigenvalue or rank $< n$ for $k \ge 2n$.
- `SiegelEisenstein.shimuraXi_one_zero_eq`, `SiegelEisenstein.shimuraXi_two_four_identity_eq`, `SiegelEisenstein.shimuraXiVolume_two_four_identity_eq`: concrete $n = 1$ and $n = 2$ witnesses.

**Literature-linked results**

- *theorem, exact match* — Holomorphic limit s = 0 Fourier evaluation of Shimura's confluent hypergeometric integral (20 declarations; Shimura 1982; Shimura 1997)

**Sources**: [Shimura 1982](https://doi.org/10.1007/bf01461465), *Confluent hypergeometric functions on tube domains*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Freitag 1991](https://doi.org/10.1007/bfb0093829), *Singular Modular Forms and Theta Relations*; [Shimura 2010](https://doi.org/10.1090/surv/082), *Arithmeticity in the Theory of Automorphic Forms*


### Complexified Hermitian Matrix Laplace Transform

`PaperLib.NumberTheory.WhittakerShimuraKummerEisenstein.MatrixLaplaceTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/WhittakerShimuraKummerEisenstein/MatrixLaplaceTransform.lean) · 4 public theorems · 0 definitions · 1,229 lines

This module establishes the diagonal, positive-definite, and complexified Hermitian matrix Laplace transforms on $\mathrm{Herm}_n^+(\mathbb{C})$: $$ \int_{\mathrm{Herm}_n^+(\mathbb{C})} e^{-\mathrm{Tr}(Z Y)} (\det Y)^{s - n}\,dY = \Gamma_n(s) (\det Z)^{-s} $$ for diagonal $Z$ with $\mathrm{Re}(z_i) > 0$, positive definite $P \in \mathrm{Herm}_n^+(\mathbb{C})$ with $\mathrm{Re}(s) > n - 1$, and complexified arguments $P - i B$ ($B \in \mathrm{Herm}_n(\mathbb{C})$) at integer weights $k \ge n$.

**Main declarations**

- `SiegelEisenstein.integrableOn_hermPosDef_cexp_trace_diag`, `SiegelEisenstein.integral_hermPosDef_cexp_trace_diag`: diagonal complexified matrix Laplace transform.
- `SiegelEisenstein.integral_hermPosDef_cexp_trace_det`: positive-definite Hermitian matrix Laplace transform.
- `SiegelEisenstein.integral_hermPosDef_cexp_trace_sub_I_mul`: complexified matrix Laplace transform at integer weight $k \ge n$.

**Literature-linked results**

- *theorem, exact match* — Complexified Laplace transforms over the positive-definite Hermitian matrix cone (4 declarations; Shimura 1982; Shimura 1997)

**Sources**: [Shimura 1982](https://doi.org/10.1007/bf01461465), *Confluent hypergeometric functions on tube domains*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Freitag 1991](https://doi.org/10.1007/bfb0093829), *Singular Modular Forms and Theta Relations*; [Shimura 2010](https://doi.org/10.1090/surv/082), *Arithmeticity in the Theory of Automorphic Forms*


### Shimura Confluent Hypergeometric Integral on Hermitian Tube Domains

`PaperLib.NumberTheory.WhittakerShimuraKummerEisenstein.ShimuraConfluentHypergeometric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/WhittakerShimuraKummerEisenstein/ShimuraConfluentHypergeometric.lean) · 9 public theorems · 2 definitions · 1,481 lines

This module defines Shimura's confluent hypergeometric integrand and integral $\Xi(Y, \beta; k, s)$ on the space $\mathrm{Herm}_n(\mathbb{C})$ of $n \times n$ complex Hermitian matrices, and proves absolute integrability in the half-plane $k + 2 \mathrm{Re}(s) > 2n - 1$.

**Main declarations**

- `SiegelEisenstein.det_add_I_herm_ne_zero`, `SiegelEisenstein.det_add_I_posDef_ne_zero`, `SiegelEisenstein.det_add_I_posDef_mul_sub_I`: nonvanishing and positivity of $\det(X + i Y) \det(X - i Y) = |\det(X + i Y)|^2$ for $Y \in \mathrm{Herm}_n^+(\mathbb{C})$.
- `SiegelEisenstein.shimuraXiIntegrand`, `SiegelEisenstein.shimuraXi`: Shimura's confluent hypergeometric integrand and integral over $\mathrm{Herm}_n(\mathbb{C})$.
- `SiegelEisenstein.integrable_shimuraXiIntegrand`: absolute integrability for $2n - 1 < k + 2 \mathrm{Re}(s)$.

**Literature-linked results**

- *theorem, exact match* — Shimura confluent hypergeometric integrand Xi(Y, alpha, beta) and absolute integrability (9 declarations; Shimura 1982; Shimura 1997)

**Sources**: [Shimura 1982](https://doi.org/10.1007/bf01461465), *Confluent hypergeometric functions on tube domains*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Freitag 1991](https://doi.org/10.1007/bfb0093829), *Singular Modular Forms and Theta Relations*; [Shimura 2010](https://doi.org/10.1090/surv/082), *Arithmeticity in the Theory of Automorphic Forms*


### Siegel Eisenstein Period Cancellation, Local Euler Sums, and Mod-$p$ Congruences

`PaperLib.NumberTheory.WhittakerShimuraKummerEisenstein.SiegelKummerCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/WhittakerShimuraKummerEisenstein/SiegelKummerCongruence.lean) · 21 public theorems · 4 definitions · 684 lines

Flags: 2 formalization caveats

This module connects the holomorphic limit Fourier formula of `HolomorphicFourierFormula` to algebraic $L$-values, local Hermitian Siegel series over `UnitaryShimura.QuadIntMod`, and $p$-adic integrality / mod-$p$ Eisenstein congruence laws over `ℚ_[p]` and `ℤ_[p]` via `ModularForm.eisensteinCoeffRat`.

**Main declarations**

- `SiegelEisenstein.tsum_int_inv_mul_zpow_eq_two_mul_LFunction`, `SiegelEisenstein.LFunction_nat_eq_generalizedBernoulli`: exact relation between integer Dirichlet $L$-values $L(\chi^{-1}, k)$, `DirichletCharacter.LFunction`, and generalized Bernoulli numbers `DirichletCharacter.generalizedBernoulli`.
- `SiegelEisenstein.unitaryEisensteinArchPeriod`, `SiegelEisenstein.siegelEisensteinArchPeriod_div_prod_LFunction_eq`, `SiegelEisenstein.shimuraXi_div_prod_LFunction_eq`: exact cancellation of all powers of $\pi$ and $\Gamma_n(k)$ when dividing the holomorphic Archimedean factor by $\prod_{j=0}^{n-1} L(k - j, \chi_j^{-1})$.
- `SiegelEisenstein.hermitianSiegelPartialSum`, `SiegelEisenstein.siegelEisensteinConstTerm`, `SiegelEisenstein.siegelEisensteinDivisorCoeff`, `SiegelEisenstein.siegelEisensteinConstTerm_mul_eisensteinCoeffRat_eq`: finite local Hermitian representation partial sums over `UnitaryShimura.QuadIntMod`, normalized $p$-depleted constant terms and divisor coefficients, and exact bridge to `ModularForm.eisensteinCoeffRat`.
- `SiegelEisenstein.unitaryEisensteinPeriodCancel_witness_one`, `SiegelEisenstein.unitaryEisensteinPeriodCancel_two_four_eq`, `SiegelEisenstein.eisensteinCoeffRat_five_four_witness`: concrete $n = 1$ and $n = 2$ period-cancellation and mod-$p$ congruence witnesses.

**Literature-linked results**

- *theorem, close match* — Siegel-Hermitian Eisenstein period cancellation, generalized Bernoulli constant terms, and mod-p congruences (21 declarations; Shimura 1997; Serre 2009; Katz 1978)

**Sources**: [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Serre 2009](https://doi.org/10.1007/978-3-540-37802-0_4), *Formes modulaires et fonctions zêta p-adiques*; [Katz 1978](https://doi.org/10.1007/bf01390187), *p-Adic L-functions for CM fields*; [Hida 2004](https://doi.org/10.1007/978-1-4684-9390-0), *p-Adic Automorphic Forms on Shimura Varieties*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*


### p-Adic Siegel Eisenstein Measures and Kummer Congruences

`PaperLib.NumberTheory.WhittakerShimuraKummerEisenstein.SiegelPadicKummer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/WhittakerShimuraKummerEisenstein/SiegelPadicKummer.lean) · 15 public theorems · 6 definitions · 963 lines

This module constructs the bounded $p$-adic Siegel Eisenstein Fourier-coefficient measures `siegelEisensteinMeasure` and $n$-fold constant-term measures `unitaryEisensteinConstMeasure` in `D(ℤ_[p]ˣ, ℤ_[p])`, establishes their exact evaluation on continuous characters and power characters along with uniform mod-`p^m` Kummer congruences, and verifies the concrete rank-1 Hurwitz--Hecke and rank-2 over $\mathbb{Q}(i)$ witnesses at `p = 5`.

**Main declarations**

- `SiegelEisenstein.dirichletCharNatHom`: canonical monoid homomorphism `ℕ →* R` induced by a Dirichlet character `χ : DirichletCharacter R N`.
- `SiegelEisenstein.siegelLocalMeasureFactor`, `SiegelEisenstein.siegelEisensteinMeasure`, `SiegelEisenstein.siegelEisensteinPStabCoeff`: bounded `ℤ_[p]`-valued $p$-adic measure interpolating the $p$-stabilized Siegel Eisenstein Fourier coefficients `a^{(p)}(B, k, ψ₀ · χ)` for all `k ≥ n`.
- `SiegelEisenstein.siegelEisensteinMeasure_apply_char_mul_unitsPowCharacter`, `SiegelEisenstein.siegelEisensteinMeasure_kummer_congruence`, `SiegelEisenstein.siegelEisensteinMeasure_fin_one_eq_divisorCoeff`: exact evaluation, uniform mod-`p^m` Kummer congruence, and rank-1 $p$-depleted divisor-sum specialization `σ_{k - 1, ψ₀ · χ}^{(p)}(m)`.
- `SiegelEisenstein.unitaryEisensteinConstFactorMeasure`, `SiegelEisenstein.unitaryEisensteinConstMeasure`, `SiegelEisenstein.unitaryEisensteinConstMeasure_apply_unitsPowCharacter`, `SiegelEisenstein.unitaryEisensteinConstMeasure_kummer`, `SiegelEisenstein.unitaryEisensteinConst_n2_kummer`: $n$-fold constant-term measure interpolating `C_{n, k}^{(p)}(χ)` and its mod-`p^m` Kummer congruence.
- `SiegelEisenstein.hurwitzHecke_n1_series_witness`, `SiegelEisenstein.unitaryQ_i_n2_split_witness`: concrete $n = 1$ Hurwitz--Hecke witness and $n = 2$ over $\mathbb{Q}(i)$ witness at `p = 5`, covering `β = I₂`, `β = diag(1, 5)`, and `β = diag(1, 3)`.

**Literature-linked results**

- *theorem, close match* — p-Adic Siegel Eisenstein Fourier-coefficient measures and higher-rank Kummer congruences (15 declarations; Hida 2004; Katz 1978; Serre 2009; Ikeda 2008)

**Sources**: [Hida 2004](https://doi.org/10.1007/978-1-4684-9390-0), *p-Adic Automorphic Forms on Shimura Varieties*; [Katz 1978](https://doi.org/10.1007/bf01390187), *p-Adic L-functions for CM fields*; [Serre 2009](https://doi.org/10.1007/978-3-540-37802-0_4), *Formes modulaires et fonctions zêta p-adiques*; [Ikeda 2008](https://doi.org/10.1112/s0010437x08003643), *On the lifting of hermitian modular forms*; [Koblitz 1977](https://doi.org/10.1007/978-1-4684-0047-2), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*


### p-Adic Unit Measures, Universal Kummer Congruences, and Mazur Bernoulli Measures

`PaperLib.NumberTheory.WhittakerShimuraKummerEisenstein.SiegelPadicMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/WhittakerShimuraKummerEisenstein/SiegelPadicMeasure.lean) · 43 public theorems · 6 definitions · 983 lines

This module develops universal mod-`p^m` Kummer congruences for arbitrary bounded `p`-adic measures `μ : D(ℤ_[p]ˣ, ℤ_[p])` (including convolution products and arbitrary continuous character weights), reuses `PadicInt.natUnitOfNotDvd` from `PaperLib.NumberTheory.Padics.TeichmullerQBracket`, and constructs Mazur's regularized Bernoulli measure and its `ψ`-fixed unit numerator measure `siegelBernoulliNumeratorMeasure` interpolating `(c^k - 1) (1 - p^(k - 1)) (-B_k / k)` on `ℤ_[p]ˣ` (self-contained because `PaperLib.NumberTheory.Padics.KubotaLeopoldt` currently fails upstream compilation on `origin/main` at `KubotaLeopoldt.lean:356-357` under Lean `v4.36.0`).

**Main declarations**

- `SiegelEisenstein.unitsInvPowCharacter`: the continuous inverse power character `u ↦ (u⁻¹)^j`.
- `SiegelEisenstein.padicMeasure_kummer_congruence`, `SiegelEisenstein.padicMeasure_kummer_congruence_of_forall_dvd`, `SiegelEisenstein.padicMeasure_char_kummer_congruence`: universal mod-`p^m` Kummer congruences for `μ : D(ℤ_[p]ˣ, ℤ_[p])` on power characters and continuous character weights.
- `SiegelEisenstein.prod_padicMeasure_eval_unitsPowCharacter`, `SiegelEisenstein.prod_padicMeasure_kummer_congruence`: convolution product evaluation and inherited Kummer congruences in `D(ℤ_[p]ˣ, ℤ_[p])`.
- `SiegelEisenstein.mazurBernoulliQuotientMeasure`, `SiegelEisenstein.siegelBernoulliNumeratorMeasure`: Mazur's regularized Bernoulli measure and its `ψ`-fixed unit numerator measure interpolating `(c^k - 1) (1 - p^(k - 1)) (-B_k / k)`.
- `SiegelEisenstein.padicInt_kummer_bernoulli_congruence`: classical Kummer congruence for `(1 - p^(k - 1)) (-B_k / k)` in `ℤ_[p]`.

**Literature-linked results**

- *theorem, exact match* — p-Adic unit measures, universal Kummer congruences, and Mazur-Bernoulli quotient measures (43 declarations; Katz 1978; Kubota & Leopoldt 1964; Leopoldt 1975; Serre 2009)

**Sources**: [Katz 1978](https://doi.org/10.1007/bf01390187), *p-Adic L-functions for CM fields*; [Kubota & Leopoldt 1964](https://doi.org/10.1515/crll.1964.214-215.328), *Eine p-adische Theorie der Zetawerte. Teil I: Einführung der p-adischen Dirichletschen L-Funktionen*; [Leopoldt 1975](https://doi.org/10.1515/crll.1975.274-275.224), *Eine p-adische Theorie der Zetawerte. II*; [Serre 2009](https://doi.org/10.1007/978-3-540-37802-0_4), *Formes modulaires et fonctions zêta p-adiques*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Koblitz 1977](https://doi.org/10.1007/978-1-4684-0047-2), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*


### Local Hermitian Siegel Polynomials, Algebraic $q$-Expansions, and $p$-Adic Integrality

`PaperLib.NumberTheory.WhittakerShimuraKummerEisenstein.SiegelPolynomialsIntegrality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/WhittakerShimuraKummerEisenstein/SiegelPolynomialsIntegrality.lean) · 30 public theorems · 6 definitions · 1,102 lines

This module constructs the local Hermitian Siegel polynomials $F_{B, q} \in \mathbb{Z}[X]$ via row Hermite normal form (HNF) $q$-power right divisors $D \mid B$, proves the exact algebraic $q$-expansion formula uniting holomorphic period cancellation with primitive Gauss-sum duality, and establishes $\mathbb{Z}[1/(2N), \chi] \cap \mathcal{O}_{\mathbb{C}_p}$ integrality.

**Main declarations**

- `SiegelEisenstein.IsRowHermiteNormalForm`, `SiegelEisenstein.hnfPrimeDivisors`, `SiegelEisenstein.siegelPolynomial`: row Hermite normal form (linked to `Matrix.IsHermiteNormalForm` under reversal-transpose), $q$-power HNF right divisors `D` with `H * D = B`, and the local Siegel polynomial `F_{B, q} ∈ ℤ[X]`.
- `SiegelEisenstein.siegelPolynomial_eq_one_of_not_dvd`, `SiegelEisenstein.siegelPolynomial_fin_one`, `SiegelEisenstein.siegelPolynomial_diag_one_prime`: vanishing/triviality away from `det B`, rank-1 divisor polynomial `∑_{j ≤ v_q(m)} q^j X^j`, and rank-2 formula `1 + p^2 X` for `diag(1, p)`.
- `SiegelEisenstein.detPrimeToP`, `SiegelEisenstein.siegelEisensteinEulerPolyProd`, `SiegelEisenstein.siegelEisensteinLocalCoeff`, `SiegelEisenstein.siegelEisensteinFourierCoeff_eq_algebraic`, `SiegelEisenstein.siegelEisensteinFourierCoeff_two_pow_mul_isIntegral`, `SiegelEisenstein.norm_padicComplex_siegelEisensteinFourierCoeff_le_one`: exact algebraic $q$-expansion bridge and integrality in `ℤ[1/2, χ]` and `𝓞_ℂ_[p]`.

**Literature-linked results**

- *theorem, exact match* — Row Hermite normal forms, local Hermitian Siegel polynomials, algebraic q-expansions, and p-adic integrality (30 declarations; Ikeda 2008; Katsurada 1999; Shimura 1997)

**Sources**: [Ikeda 2008](https://doi.org/10.1112/s0010437x08003643), *On the lifting of hermitian modular forms*; [Katsurada 1999](https://doi.org/10.1353/ajm.1999.0013), *An explicit formula for Siegel series*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Hida 2004](https://doi.org/10.1007/978-1-4684-9390-0), *p-Adic Automorphic Forms on Shimura Varieties*


