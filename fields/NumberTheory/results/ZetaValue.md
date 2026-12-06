# Zeta Value

Area `PaperLib.NumberTheory.ZetaValue` of DeepMind's PaperLib: 12 modules, 291 public theorems, 107 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AperyBeukersIrrationality/AperyZetaThree` | 22 | Beukers–Legendre Integrals and Apéry's Irrationality of $\zeta(3)$ |
| `AperyBeukersIrrationality/BeukersZetaTwo` | 11 | Beukers's Double-Integral Irrationality of $\zeta(2) = \pi^2 / 6$ |
| `AperyNumbers/Basic` | 23 | Apéry Numbers, Creative Telescoping, Non-Hypergeometricity, and the Almkvist–Guillera Series |
| `AperyNumbers/ModularSeries` | 14 | Apéry Generating Series, Picard–Fuchs Equation, Modular Pullback, and the Chan–Zudilin Series |
| `AtkinLehnerEtaMultInterop/DedekindEtaBridge` | 65 | Atkin–Lehner Involutions and the Dedekind Eta Multiplier Bridge |
| `EulerZagierDualityOhno/OhnoDualitySum` | 73 | Multiple Zeta Iterated Integrals, Kontsevich Duality, Ohno's Relation, and Sum Theorem |
| `QuadCongCount` | 3 | Quadratic Congruence Counting for Fundamental Discriminants |
| `ReducedFormZeta` | 3 | Zagier-Reduced Quadratic Forms and the Divisor-Sum Identity |
| `ShintaniBernoulli` | 22 | Bernoulli Generating Kernels and Taylor/Decay Estimates for Shintani Cone Zeta Functions |
| `ShintaniConeKernel` | 40 | Two-Variable Shintani Cone Kernel, Arbitrary-Order Bernoulli Expansions, and Uniform Bounds |
| `ShintaniConeSeries` | 1 | Dirichlet Series Identification for the 2D Shintani Cone Zeta Function |
| `ShintaniConeZeta` | 14 | Analytic Continuation and Evaluation at $s = -1$ of the 2D Shintani Cone Zeta Function |

### Beukers–Legendre Integrals and Apéry's Irrationality of $\zeta(3)$

`PaperLib.NumberTheory.ZetaValue.AperyBeukersIrrationality.AperyZetaThree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaValue/AperyBeukersIrrationality/AperyZetaThree.lean) · 22 public theorems · 8 definitions · 1,329 lines

Unconditional self-contained development under standard Lean axioms of the Beukers–Legendre triple-integral framework for $\mathrm{Re}\,\zeta(3)$ built directly on canonical upstream carriers `Nat.lcmUpto` (`Mathlib.NumberTheory.Chebyshev`), `PaperLib.Nat.aperyNumber` (`PaperLib.NumberTheory.ZetaValue.AperyNumbers.Basic`), and `Polynomial.shiftedLegendre` (`Mathlib.RingTheory.Polynomial.ShiftedLegendre`).

**Main definitions**

- `PaperLib.NumberTheory.SelbergStieltjesApery.beukersTripleIntegral`: Beukers's triple integral $I_n = \int_0^1 \int_0^1 \int_0^1 \frac{x^n(1-x)^n y^n(1-y)^n w^n(1-w)^n}{(1 - (1 - xy)w)^{n+1}} \,dw\,dy\,dx$.

**Main results**

- `integral_unitSq_mul_div_one_sub`, `integral_shiftedLegendre_div_linear`, `eventually_lcmUpto_pow_le_exp`, `integral_unitSq_poly_mul`: reusable analytic integration helpers and prime-number-theorem asymptotic bound $d_n^k \le \exp((k + \delta) n)$.
- `beukersTripleIntegral_zero`, `beukersTripleIntegral_eq_shiftedLegendre_triple`, `beukersTripleIntegral_eq_shiftedLegendre_double`: base evaluation $I_0 = 2\,\mathrm{Re}\,\zeta(3)$ and shifted Legendre triple/double-integral representations of $I_n$.
- `aperyNumber_eq_sum_sq_coeff_shiftedLegendre`, `aperyNumber_le_mul_pow`, `beukersTripleIntegral_eq_aperyLinearForm`: shifted Legendre coefficient bridge, binomial growth bound, and factor-$2$ linear-form decomposition $I_n = 2(a_n\,\mathrm{Re}\,\zeta(3) - b_n / d_n^3)$.
- `beukersKernel_le`, `beukersKernel_attains_max`, `beukersTripleIntegral_pos_and_le`, `eventually_beukersTripleIntegral_ge_exp`: sharp kernel bound $(\sqrt{2} - 1)^4$ and two-sided exponential asymptotics for $I_n$.
- `exp_three_mul_sqrt_two_sub_one_pow_four_lt`, `tendsto_lcm_cube_mul_beukers_decay`, `apery_zetaThree_irrational`, `apery_zetaThree_tsum_irrational`: Apéry's irrationality theorem for $\mathrm{Re}\,\zeta(3) = \sum_{n=0}^{\infty} (n + 1)^{-3}$.
- `apery_irrationalityMeasure_bound_lt_fourteen`, `apery_zetaThree_irrationalityMeasure`, `apery_zetaThree_not_liouville`: explicit irrationality measure $< 14$ and non-Liouville property.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Beukers 1979](https://doi.org/10.1112/blms/11.3.268), *A note on the irrationality of ζ(2) and ζ(3)*; [van der Poorten 1979](https://doi.org/10.1007/bf03028234), *A proof that Euler missed... Apéry's proof of the irrationality of zeta(3)*


### Beukers's Double-Integral Irrationality of $\zeta(2) = \pi^2 / 6$

`PaperLib.NumberTheory.ZetaValue.AperyBeukersIrrationality.BeukersZetaTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaValue/AperyBeukersIrrationality/BeukersZetaTwo.lean) · 11 public theorems · 5 definitions · 531 lines

Unconditional self-contained development under standard Lean axioms of Beukers's double-integral proof of the irrationality of $\mathrm{Re}\,\zeta(2) = \pi^2 / 6$ on canonical `Nat.lcmUpto` (`Mathlib.NumberTheory.Chebyshev`) and `Polynomial.shiftedLegendre` (`Mathlib.RingTheory.Polynomial.ShiftedLegendre`), building on `PaperLib.NumberTheory.ZetaValue.AperyBeukersIrrationality.AperyZetaThree`.

**Main definitions**

- `PaperLib.NumberTheory.SelbergStieltjesApery.beukersZetaTwoIntegral`: Beukers's double integral $J_n = \int_0^1 \int_0^1 \frac{x^n(1 - x)^n y^n(1 - y)^n}{(1 - x y)^{n+1}}\,dy\,dx$.

**Main results**

- `beukersZetaTwoIntegral_zero`, `beukersZetaTwoIntegral_zero_eq_pi_sq_div_six`: base evaluations $J_0 = \mathrm{Re}\,\zeta(2) = \pi^2 / 6$.
- `beukersZetaTwoKernel_le`, `beukersZetaTwoKernel_attains_max`: sharp kernel bound $((\sqrt{5} - 1) / 2)^5$ and attainment at $x = y = (\sqrt{5} - 1) / 2$.
- `beukersZetaTwoIntegral_pos`, `beukersZetaTwoIntegral_le`: strict positivity and exponential decay $0 < J_n \le \mathrm{Re}\,\zeta(2) ((\sqrt{5} - 1) / 2)^{5n}$.
- `beukersZetaTwoIntegral_eq_shiftedLegendre`, `beukersZetaTwoIntegral_eq_linearForm`: shifted Legendre representation and rational linear form $J_n = a\,\mathrm{Re}\,\zeta(2) - b / d_n^2$.
- `two_lt_five_mul_log_goldenRatio`, `beukers_zetaTwo_irrational`: golden-ratio threshold $2 < 5 \log((1 + \sqrt{5}) / 2)$ and irrationality of $\mathrm{Re}\,\zeta(2) = \pi^2 / 6$.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Beukers 1979](https://doi.org/10.1112/blms/11.3.268), *A note on the irrationality of ζ(2) and ζ(3)*; [van der Poorten 1979](https://doi.org/10.1007/bf03028234), *A proof that Euler missed... Apéry's proof of the irrationality of zeta(3)*


### Apéry Numbers, Creative Telescoping, Non-Hypergeometricity, and the Almkvist–Guillera Series

`PaperLib.NumberTheory.ZetaValue.AperyNumbers.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaValue/AperyNumbers/Basic.lean) · 23 public theorems · 5 definitions · 680 lines

Flags: states conjecture(s)

This module develops the arithmetic, combinatorial, and D-finite foundations of the Apéry numbers $A_n = \sum_{k=0}^n \binom{n}{k}^2 \binom{n+k}{k}^2$ alongside the analytic convergence properties of Almkvist and Guillera's open conjectural $1/\pi^2$ golden-ratio hypergeometric series:

1. **Apéry numbers, initial values, and strict positivity** (`PaperLib.Nat.aperyNumber`, `PaperLib.Nat.aperyNumber_zero`, `PaperLib.Nat.aperyNumber_one`, `PaperLib.Nat.aperyNumber_two`, `PaperLib.Nat.aperyNumber_three`, `PaperLib.Nat.aperyNumber_pos`).
2. **Denominator-free creative telescoping, three-term recurrence, and exponential bound** (`PaperLib.Nat.aperyTelescopeCert`, `PaperLib.Nat.aperyTelescopeCert_step`, `PaperLib.Nat.aperyNumber_recurrence_zero_base`, `PaperLib.Nat.aperyNumber_three_term_recurrence`, `PaperLib.Nat.aperyNumber_succ_le_thirty_four_mul`, `PaperLib.Nat.aperyNumber_le_pow_thirty_four`).
3. **Non-hypergeometricity over $\mathbb{Q}[X]$** (`PaperLib.Nat.not_exists_poly_order_one_aperyNumber`), ruling out every nonzero first-order polynomial recurrence $P(n) A_{n+1} = Q(n) A_n$ via leading-coefficient comparison and the irrationality of $\sqrt{2}$.
4. **Almkvist–Guillera $1/\pi^2$ series, Galois conjugate divergence, and canonical conjecture** (`PaperLib.NumberTheory.almkvistGuilleraTerm`, `PaperLib.NumberTheory.almkvistGuilleraConjTerm`, `PaperLib.NumberTheory.summable_almkvistGuilleraTerm`, `PaperLib.NumberTheory.not_summable_almkvistGuilleraConjTerm`, `PaperLib.NumberTheory.AlmkvistGuilleraPiSqConjecture`, `PaperLib.NumberTheory.almkvistGuilleraPiSqConjecture_iff_hasSum`).

**Main definitions**

- `PaperLib.Nat.aperyNumber`: the $n$-th Apéry number $A_n$.
- `PaperLib.Nat.aperyTelescopeCert`: denominator-free creative-telescoping certificate $G(n,k)$.
- `PaperLib.NumberTheory.almkvistGuilleraTerm`: summand of the Almkvist–Guillera $3/\pi^2$ series.
- `PaperLib.NumberTheory.almkvistGuilleraConjTerm`: $\mathbb{Q}(\sqrt{5})$-Galois conjugate summand.
- `PaperLib.NumberTheory.AlmkvistGuilleraPiSqConjecture`: open $3/\pi^2$ series conjecture.

**Main results**

- `PaperLib.Nat.aperyNumber_zero`, `PaperLib.Nat.aperyNumber_one`, `PaperLib.Nat.aperyNumber_two`, `PaperLib.Nat.aperyNumber_three`, `PaperLib.Nat.aperyNumber_pos`.
- `PaperLib.Nat.aperyTelescopeCert_zero`, `PaperLib.Nat.aperyTelescopeCert_succ`, `PaperLib.Nat.aperyTelescopeCert_step`, `PaperLib.Nat.aperyNumber_recurrence_zero_base`, `PaperLib.Nat.aperyNumber_three_term_recurrence`, `PaperLib.Nat.aperyNumber_succ_le_thirty_four_mul`, `PaperLib.Nat.aperyNumber_le_pow_thirty_four`.
- `PaperLib.Nat.not_exists_poly_order_one_aperyNumber`.
- `PaperLib.NumberTheory.almkvistGuilleraTerm_def`, `PaperLib.NumberTheory.almkvistGuilleraTerm_pos`, `PaperLib.NumberTheory.almkvistGuilleraConjTerm_def`, `PaperLib.NumberTheory.summable_almkvistGuilleraTerm`, `PaperLib.NumberTheory.summable_norm_almkvistGuilleraTerm`, `PaperLib.NumberTheory.not_summable_almkvistGuilleraConjTerm`, `PaperLib.NumberTheory.almkvistGuilleraPiSqConjecture_def`, `PaperLib.NumberTheory.almkvistGuilleraPiSqConjecture_iff`, `PaperLib.NumberTheory.almkvistGuilleraPiSqConjecture_iff_hasSum`.

**Literature-linked results**

- *conjecture, close match* — Formulates the open Ramanujan-Guillera type binomial-hypergeometric series conjecture evaluating the golden-ratio series to 3/π². (1 declaration; Guillera 2003)
- *theorem, exact match* — Proves Apéry three-term polynomial recurrence (n+1)³ A_{n+1} = (34n³ + 51n² + 27n + 5) A_n - n³ A_{n-1}, strict positivity, and non-hypergeometricity. (14 declarations; van der Poorten 1979)
- *theorem, close match* — Establishes geometric decay, unconditional summability, and HasSum equivalence for the golden-ratio 3/π² hypergeometric series alongside exponential divergence of its Galois conjugate. (9 declarations; Guillera 2006)

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Guillera 2003](https://doi.org/10.1080/10586458.2003.10504518), *About a New Kind of Ramanujan-Type Series*; [van der Poorten 1979](https://doi.org/10.1007/bf03028234), *A proof that Euler missed... Apéry's proof of the irrationality of zeta(3)*; [Guillera 2006](https://doi.org/10.1007/s11139-006-5306-y), *Generators of some Ramanujan formulas*


### Apéry Generating Series, Picard–Fuchs Equation, Modular Pullback, and the Chan–Zudilin Series

`PaperLib.NumberTheory.ZetaValue.AperyNumbers.ModularSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaValue/AperyNumbers/ModularSeries.lean) · 14 public theorems · 17 definitions · 1,452 lines

Flags: 1 formalization caveat

This module develops the analytic and modular theory of $F_A(z) = \sum_{n=0}^\infty A_n z^n$:

1. **Analyticity and Picard–Fuchs ODE**: convergence and real analyticity on $(-1/34, 1/34)$, termwise Euler differentiation, and $$(1 - 34 z + z^2) \theta^3 F_A = (51 z - 3 z^2) \theta^2 F_A + (27 z - 3 z^2) \theta F_A + (5 z - z^2) F_A.$$
2. **Modular pullback identity**: on $(-1/64, 1/16)$, $F_A(\mathrm{aperyModT}(u))$ and $\frac{(2 + u)(1 + u)^2}{2(1 + 2u)^2} \, {}_2F_1(\frac{1}{2}, \frac{1}{2}; 1; \frac{u(2+u)^3}{(1+2u)^3})^2$ satisfy the same third-order regular-singular Euler ODE with value $1$ at $0$, giving both the hypergeometric pullback and its complete elliptic integral form on $0 \le u < 1/16$.
3. **Chan–Zudilin Ramanujan–Sato $1/\pi$ series**: Landen's transformation and Legendre's relation at $k_2 = \sqrt{2} - 1$ combined with differentiation at $u_0 = \frac{(4 - 3\sqrt{2})(5 - 3\sqrt{3})}{2}$ prove $$\sum_{n=0}^\infty A_n (8n + 4 - \sqrt{6}) (5 - 2\sqrt{6})^{2n+1} = \frac{1}{\pi \sqrt{2}}.$$

**Main definitions**

- `PaperLib.Real.aperyGeneratingSeries`: the Apéry generating power series $F_A(z) = \sum_{n=0}^\infty A_n z^n$.
- `PaperLib.Real.aperyModT`: the genus-$0$ modular rational substitution $z(u) = \frac{u(1 - u)^2}{(2 + u)(1 + u)^2 (1 + 2u)}$.

**Main results**

- `PaperLib.Real.aperyGeneratingSeries_def`, `PaperLib.Real.aperyGeneratingSeries_zero`, `PaperLib.Real.summable_aperyNumber_mul_pow`, `PaperLib.Real.summable_mul_aperyNumber_mul_pow`, `PaperLib.Real.analyticOnNhd_aperyGeneratingSeries`, `PaperLib.Real.mul_deriv_aperyGeneratingSeries`, `PaperLib.Real.aperyGeneratingSeries_ode`.
- `PaperLib.Real.aperyModT_def`, `PaperLib.Real.aperyModT_zero`, `PaperLib.Real.aperyGeneratingSeries_aperyModT`, `PaperLib.Real.aperyGeneratingSeries_aperyModT_eq_legendreK`.
- `PaperLib.NumberTheory.summable_chanZudilin_apery_pi`, `PaperLib.NumberTheory.hasSum_chanZudilin_apery_pi`, `PaperLib.NumberTheory.tsum_chanZudilin_apery_pi`.

**Literature-linked results**

- *theorem, close match* — Proves convergence on (-1/34, 1/34), the third-order Picard-Fuchs differential equation satisfied by F_A(z), and the modular ₂F₁(1/2, 1/2; 1; ·)² pullback identity. (14 declarations; Beukers 1979)
- *theorem, close match* — Relates Apéry-type generating functions to modular hypergeometric pullbacks and Ramanujan-Sato series. (14 declarations; Chan, Chan & Liu 2003)

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Zagier 2009](https://doi.org/10.1090/crmp/047/22), *Integral solutions of Apéry-like recurrence equations*; [Beukers 1979](https://doi.org/10.1112/blms/11.3.268), *A note on the irrationality of ζ(2) and ζ(3)*; [Chan, Chan & Liu 2003](https://doi.org/10.1016/j.aim.2003.07.012), *Domb's numbers and Ramanujan–Sato type series for 1/π*


### Atkin–Lehner Involutions and the Dedekind Eta Multiplier Bridge

`PaperLib.NumberTheory.ZetaValue.AtkinLehnerEtaMultInterop.DedekindEtaBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaValue/AtkinLehnerEtaMultInterop/DedekindEtaBridge.lean) · 65 public theorems · 8 definitions · 1,423 lines

Flags: 1 formalization caveat

This module bridges Knopp's signed Dedekind eta multiplier system (`PaperLib.NumberTheory.ModularForms.DedekindEtaMultiplier.Basic`), Dedekind eta quotients $\eta_{r, N}(\tau) = \prod_{d \mid N} \eta(d\tau)^{r(d)}$, and exact-divisor Atkin–Lehner and Fricke operators (`TauCeti.NumberTheory.ModularForms.AtkinLehner.Normalized`, `TauCeti.NumberTheory.ModularForms.DedekindEta.Transformation`).

**Main definitions**

- `etaQuotient`: Dedekind eta quotient $\eta_{r, N}(\tau) = \prod_{d \mid N} \eta(d\tau)^{r(d)}$.
- `etaQuotientDisc` and `IsNewmanEtaQuotient`: Newman's discriminant and arithmetic conditions.
- `atkinLehnerDivisor` and `atkinLehnerDivisorSL`: exact-divisor involution $d \mapsto Q d / \gcd(Q, d)^2$ and the associated $\mathrm{SL}_2(\mathbb{Z})$ divisor-factor matrix.
- `atkinLehnerEtaEigenvalue`: explicit eta-multiplier product eigenvalue $\lambda_{Q, M, r}$.

**Main results**

- **Knopp sign and signed Jacobi reciprocity**: API for `ModularForm.knoppSign`, `ModularForm.jacobiStar`, and `ModularForm.jacobiSub`, sign symmetries `jacobiSub_neg_left` and `jacobiSub_neg_right`, and `knoppSign_jacobiReciprocity` for all odd integers `c, d : ℤ`.
- **Multiplier bridges, divisor-factor matrices, and Fricke phase**: `etaMultiplier_eq_tauCeti_etaMultiplier`, `etaMultiplier_S_conj_of_pos`, `atkinLehnerDivisor`, `atkinLehnerDivisorSL` (reducing to `ModularGroup.S` for the Fricke matrix, with no sign restriction on `M 1 0`), and `etaMultiplier_frickeInvolution_phase`.
- **Atkin–Lehner eigenvalues of eta quotients**: `etaQuotient_slash_atkinLehnerGL_etaMultiplier`, `etaQuotient_atkinLehner_eigenvalue` (complete cancellation of `Real.sqrt (Nat.gcd Q d)` factors under `TauCeti.atkinLehnerNormalizer Q k`), and `±1` bundled `ModularForm`/`CuspForm` eigenvalue theorems `normalizedAtkinLehnerOperator_etaQuotient_eigenvalue` and `normalizedAtkinLehnerOperatorCusp_etaQuotient_eigenvalue`.
- **Level-one discriminant specialization**: `etaQuotient_levelOne_twentyFour_eq_discriminant` (`Δ = η^{24}`) and `levelOne_weightTwelve_cuspForm_slash_fricke`.

**Sources**: [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Atkin & Lehner 1970](https://doi.org/10.1007/bf01359701), *Hecke operators on Γ₀(m)*; [Newman 1957](https://doi.org/10.1112/plms/s3-7.1.334), *Construction and Application of a Class of Modular Functions*; [Newman 1959](https://doi.org/10.1112/plms/s3-9.3.373), *Construction and Application of a Class of Modular Functions (II)*; [Köhler 2011](https://doi.org/10.1007/978-3-642-16152-0), *Eta Products and Theta Series Identities*


### Multiple Zeta Iterated Integrals, Kontsevich Duality, Ohno's Relation, and Sum Theorem

`PaperLib.NumberTheory.ZetaValue.EulerZagierDualityOhno.OhnoDualitySum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaValue/EulerZagierDualityOhno/OhnoDualitySum.lean) · 73 public theorems · 24 definitions · 1,407 lines

Flags: 1 formalization caveat

Develops three foundational results for Euler–Zagier multiple zeta values on `MultipleZeta.multipleZeta` and `MultipleZeta.HoffmanLetter` under standard Lean axioms: (1) Kontsevich iterated-integral representation and `t ↦ 1 - t` duality `ζ(k) = ζ(k*)`; (2) Seki–Yamamoto connected-sum proof of Ohno's relation and the Granville–Zagier sum theorem; (3) Zagier's `ζ(2, …, 2) = π^{2n}/(2n+1)!`, adjacent-depth recurrence, and `sin(π q)/(π q)` generating function.

**Main definitions**

- `PaperLib.NumberTheory.OhnoKummerPocklington.IsAdmissibleIndex`, `PaperLib.NumberTheory.OhnoKummerPocklington.IsAdmissibleKontsevichWord`: admissibility predicates for index tuples and Hoffman words.
- `PaperLib.NumberTheory.OhnoKummerPocklington.kontsevichWordOfIndex`, `PaperLib.NumberTheory.OhnoKummerPocklington.kontsevichIndexOfWord`, `PaperLib.NumberTheory.OhnoKummerPocklington.kontsevichDualWord`, `PaperLib.NumberTheory.OhnoKummerPocklington.kontsevichDualIndex`: encoding/decoding between index tuples and Hoffman words and the Kontsevich duality involution.
- `PaperLib.NumberTheory.OhnoKummerPocklington.kontsevichSimplex`, `PaperLib.NumberTheory.OhnoKummerPocklington.kontsevichForm`, `PaperLib.NumberTheory.OhnoKummerPocklington.kontsevichIntegral`: the open descending simplex, Kontsevich differential form density, and Kontsevich iterated integral.
- `PaperLib.NumberTheory.OhnoKummerPocklington.shiftIndex`, `PaperLib.NumberTheory.OhnoKummerPocklington.shiftCompositions`, `PaperLib.NumberTheory.OhnoKummerPocklington.admissibleIndicesOfWeightDepth`: entrywise shifts, weak compositions, and finite sets of admissible indices of fixed weight and depth.

**Main results**

- `PaperLib.NumberTheory.OhnoKummerPocklington.kontsevichIntegral_dualWord`: `t ↦ 1 - t` change-of-variables duality `I(w*) = I(w)` for all Hoffman words.
- `PaperLib.NumberTheory.OhnoKummerPocklington.kontsevichIntegral_wordOfIndex`: Kontsevich iterated-integral representation `I(W(k)) = ζ(k)` for admissible indices.
- `PaperLib.NumberTheory.OhnoKummerPocklington.mzvKontsevichWord_tToOneMinusT_dualityEq`: Kontsevich duality `ζ(k) = ζ(k*)` and specializations (`ζ(2, 1) = ζ(3)`, `ζ(2, 1, …, 1) = ζ(n + 2)`).
- `PaperLib.NumberTheory.OhnoKummerPocklington.ohnoRelation_multipleZeta`: Ohno's generalized duality relation proved via the Seki–Yamamoto connected-sum transport method.
- `PaperLib.NumberTheory.OhnoKummerPocklington.granvilleZagier_mzvFixedWeightDepth_sumEqZeta`: the Granville–Zagier fixed-weight, fixed-depth sum theorem.
- `PaperLib.NumberTheory.OhnoKummerPocklington.zagierZetaTwoTwoN_generatingFunction`, `PaperLib.NumberTheory.OhnoKummerPocklington.zagierZetaTwoTwoN_rationalPiPow_recurrence`: generating function and exact evaluation/recurrence for `ζ(2, …, 2)`.

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Zagier 1994](https://doi.org/10.1007/978-3-0348-9112-7_23), *Values of Zeta Functions and Their Applications*; [Hoffman 1997](https://doi.org/10.1006/jabr.1997.7127), *The Algebra of Multiple Harmonic Series*; [Ohno 1999](https://doi.org/10.1006/jnth.1998.2314), *A Generalization of the Duality and Sum Formulas on the Multiple Zeta Values*; [Seki & Yamamoto 2019](https://doi.org/10.1142/s1793042119500702), *A new proof of the duality of multiple zeta values and its generalizations*


### Quadratic Congruence Counting for Fundamental Discriminants

`PaperLib.NumberTheory.ZetaValue.QuadCongCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaValue/QuadCongCount.lean) · 3 public theorems · 2 definitions · 1,110 lines

For an integer $D$ and a positive integer $m$, let $$N_D(m) := \#\bigl\{B \in \{0, 1, \dots, 2m - 1\} : B^2 \equiv D \pmod{4m}\bigr\}.$$ When $D$ is a fundamental discriminant with primitive quadratic character $\chi_D$, the function $N_D$ is multiplicative on coprime positive integers and satisfies the classical divisor-sum identity $$\sum_{d \mid n} \chi_D(d) = \sum_{g^2 \mid n} N_D(n / g^2)$$ for every positive integer $n \ge 1$.

**Main results**

- `PaperLib.NumberTheory.quadCongCount`: the finite count $N_D(m)$.
- `PaperLib.NumberTheory.quadCongCount_mul`: multiplicativity $N_D(mn) = N_D(m) N_D(n)$ for coprime positive integers $m, n$.
- `PaperLib.NumberTheory.sum_divisors_fundamentalDiscriminantChar_eq_sum_quadCongCount`: for any fundamental discriminant $D$ and $n \ge 1$, $\sum_{d \mid n} \chi_D(d) = \sum_{g^2 \mid n} N_D(n / g^2)$.

**Literature-linked results**

- *theorem, exact match* — Multiplicativity of N_D(m) and divisor-sum identity relating ∑_{d|n} χ_D(d) to ∑_{g^2|n} N_D(n/g^2). (2 declarations; Zagier 1976)

**Sources**: [Zagier 1976](https://doi.org/10.5169/seals-48175), *On the values at negative integers of the zeta-function of a real quadratic field*


### Zagier-Reduced Quadratic Forms and the Divisor-Sum Identity

`PaperLib.NumberTheory.ZetaValue.ReducedFormZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaValue/ReducedFormZeta.lean) · 3 public theorems · 11 definitions · 1,472 lines

For a positive non-square discriminant $D > 0$ with $D \equiv 0, 1 \pmod{4}$, Zagier's reduction theory associates to $D$ the finite set $S_{\mathrm{red}}(D)$ of binary quadratic forms $(a, b, c) \in \mathbb{Z}^3$ satisfying $a > 0$, $b > 0$, $c > 0$, $b^2 - 4ac = D$, $D < b^2$, and $(b - 2a)^2 < D$. This module establishes the two purely arithmetic pillars of Zagier's proof of the Siegel--Zagier formula for $\zeta_K(-1)$:

1. For every fundamental discriminant $D > 0$ that is not a perfect square and every $n \ge 1$, $$\sum_{d \mid n} \chi_D(d) = \sum_{(a, b, c) \in S_{\mathrm{red}}(D)} \#\bigl\{(p, q) \in \mathbb{N}^2 : 1 \le p \le n,\; 0 \le q \le n,\; a p^2 + b p q + c q^2 = n\bigr\}.$$
2. For every non-square integer $D > 0$ with $D \equiv 0$ or $1 \pmod{4}$, $$\sum_{(a, b, c) \in S_{\mathrm{red}}(D)} \left(\frac{b^3 - 6abc}{1440\,a^2} + \frac{b^3 - 6abc}{1440\,c^2} + \frac{b}{144}\right) = \frac{1}{60} \sum_{\substack{k \in \mathbb{Z},\; k^2 &lt; D \\ k^2 \equiv D \pmod{4}}} \sigma_1\!\left(\frac{D - k^2}{4}\right).$$

**Main definitions**

- `PaperLib.NumberTheory.reducedFormFinset`: the finite set $S_{\mathrm{red}}(D)$ of Zagier-reduced binary quadratic forms of discriminant $D$.

**Main results**

- `PaperLib.NumberTheory.mem_reducedFormFinset`: membership characterization for `PaperLib.NumberTheory.reducedFormFinset`.
- `PaperLib.NumberTheory.sum_divisors_fundamentalDiscriminantChar_eq_card_reducedForm_repr`: Dirichlet-coefficient bijection decomposing $\sum_{d \mid n} \chi_D(d)$ over reduced forms.
- `PaperLib.NumberTheory.sum_reducedForm_shintaniNegOne_eq_siegelZagier`: finite telescoping identity converting the reduced-form Shintani sum at $s = -1$ into the Siegel--Zagier divisor sum.

**Literature-linked results**

- *theorem, exact match* — Dirichlet-coefficient bijection over Zagier-reduced forms and finite telescoping identity yielding the Siegel-Zagier divisor sum at s = -1. (2 declarations; Zagier 1976)

**Sources**: [Zagier 1976](https://doi.org/10.5169/seals-48175), *On the values at negative integers of the zeta-function of a real quadratic field*


### Bernoulli Generating Kernels and Taylor/Decay Estimates for Shintani Cone Zeta Functions

`PaperLib.NumberTheory.ZetaValue.ShintaniBernoulli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaValue/ShintaniBernoulli.lean) · 22 public theorems · 9 definitions · 715 lines

This module defines the Bernoulli generating functions $\phi_-(u) = u/(e^u - 1)$ and $\phi_+(u) = u e^u/(e^u - 1) = \phi_-(u) + u$ together with their fourth-order Taylor polynomials at $u = 0$, and proves their $C^2$ remainder bounds near $0$, exponential decay as $u \to \infty$, and geometric-series expansions on $(0, \infty)$.

**Main definitions**

- `PaperLib.NumberTheory.phiMinus`: the Bernoulli kernel $\phi_-(u) = u/(e^u - 1)$ (with $\phi_-(0) = 1$).
- `PaperLib.NumberTheory.phiPlus`: the shifted Bernoulli kernel $\phi_+(u) = \phi_-(u) + u$.
- `PaperLib.NumberTheory.polyMinus`, `PaperLib.NumberTheory.polyPlus`: fourth-order Taylor polynomials of $\phi_-$ and $\phi_+$ at $0$.
- `PaperLib.NumberTheory.psiRem`: fourth-order Taylor remainder $\phi_-(u) - \mathrm{poly}_-(u)$.

**Main results**

- `PaperLib.NumberTheory.exp_sub_sum_nonneg_and_le`: Taylor remainder bounds for $\exp(x)$.
- `PaperLib.NumberTheory.quadratic_taylor_bound`: uniform second-order Taylor remainder bound on $[0, 1]$.
- `PaperLib.NumberTheory.abs_psiRem_all_le`: $C^2$ remainder bounds of orders $u^6, u^5, u^4$ for `psiRem` on $(0, M]$.
- `PaperLib.NumberTheory.abs_phiMinus_expDecay`: exponential decay bounds for $\phi_-$, $\phi_-'$, and $\phi_-''$ on $[u_0, \infty)$.
- `PaperLib.NumberTheory.phiMinus_div_eq_tsum`, `PaperLib.NumberTheory.phiPlus_div_eq_tsum`: geometric-series identities on $(0, \infty)$.

**Literature-linked results**

- *theorem, exact match* — C^2 Taylor remainder bounds, exponential decay estimates, and geometric-series expansions for Bernoulli kernels. (11 declarations; Zagier 1976; Shintani 1976)

**Sources**: [Zagier 1976](https://doi.org/10.5169/seals-48175), *On the values at negative integers of the zeta-function of a real quadratic field*; [Shintani 1976](https://doi.org/10.15083/00039702), *On evaluation of zeta functions of totally real algebraic number fields at non-positive integers*


### Two-Variable Shintani Cone Kernel, Arbitrary-Order Bernoulli Expansions, and Uniform Bounds

`PaperLib.NumberTheory.ZetaValue.ShintaniConeKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaValue/ShintaniConeKernel.lean) · 40 public theorems · 15 definitions · 1,476 lines

For positive real parameters $\alpha, \beta > 0$, this module defines the two-variable Shintani cone kernel $$K_{\alpha,\beta}(t, x) = \frac{\phi_-(t(1+x))\,\phi_+(t(\alpha + \beta x))}{(1+x)(\alpha + \beta x)}$$ together with its arbitrary-order $(N, M)$ bivariate Taylor expansion at $(t, x) = (0, 0)$ in terms of Bernoulli numbers and iterated derivatives, and establishes uniform small-$t$ remainder bounds and large-$t$ exponential decay bounds on $[0, 1]$ and $[1, \infty)$.

**Main definitions**

- `PaperLib.NumberTheory.coneKernel`: the two-variable Shintani cone kernel $K_{\alpha,\beta}(t, x)$.
- `PaperLib.NumberTheory.coneCoeff`, `PaperLib.NumberTheory.coneCoeffZero`, `PaperLib.NumberTheory.coneCoeffDerivZero`, `PaperLib.NumberTheory.coneCoeffRem`: arbitrary-order $t$-Taylor coefficients $c_k(\alpha, \beta; x)$ via Bernoulli convolutions, their $x = 0$ values and $m$-th $x$-derivatives, and their order-$M$ $x$-Taylor remainders.
- `PaperLib.NumberTheory.coneKernelZero`, `PaperLib.NumberTheory.coneKernelDerivZero`, `PaperLib.NumberTheory.coneKernelRemX`, `PaperLib.NumberTheory.coneRemZero`, `PaperLib.NumberTheory.coneRemDerivZero`, `PaperLib.NumberTheory.coneRemBoth`: boundary slices at $x = 0$, $m$-th $x$-derivatives, and arbitrary-order $(N, M)$ Taylor remainders in $t$ and $x$.

**Main results**

- `PaperLib.NumberTheory.iteratedDeriv_coneKernel_t_zero`, `PaperLib.NumberTheory.iteratedDeriv_coneKernelDerivZero_zero`: exact identification of the $t$-Taylor derivatives at $t = 0$ with `coneCoeff` and `coneCoeffDerivZero`.
- `PaperLib.NumberTheory.abs_coneCoeffRem_le`: uniform $O(x^M)$ remainder bounds for `coneCoeffRem`.
- `PaperLib.NumberTheory.abs_coneRem_bounds`: uniform $O(t^N)$ and $O(t^N x^M)$ small-$t$ bounds for `coneRemZero`, `coneRemDerivZero`, and `coneRemBoth`.
- `PaperLib.NumberTheory.abs_coneKernel_expDecay`: uniform $O(t^{M + 2} e^{-t})$ and $O(t^{M + 2} e^{-t} x^M)$ large-$t$ exponential decay bounds for `coneKernelZero`, `coneKernelDerivZero`, and `coneKernelRemX`.

**Literature-linked results**

- *theorem, exact match* — Boundary evaluations, Barnes generating-kernel bridge, C^infty regularity, arbitrary-order Bernoulli t-Taylor derivatives, explicit small-degree coefficients, uniform O(t^N x^M) small-t remainder bounds, and O(t^{M+2} e^{-t} x^M) exponential decay estimates. (40 declarations; Zagier 1976; Shintani 1976)

**Sources**: [Zagier 1976](https://doi.org/10.5169/seals-48175), *On the values at negative integers of the zeta-function of a real quadratic field*; [Shintani 1976](https://doi.org/10.15083/00039702), *On evaluation of zeta functions of totally real algebraic number fields at non-positive integers*


### Dirichlet Series Identification for the 2D Shintani Cone Zeta Function

`PaperLib.NumberTheory.ZetaValue.ShintaniConeSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaValue/ShintaniConeSeries.lean) · 1 public theorems · 1 definitions · 1,324 lines

This module identifies the Mellin-regularized analytic continuation `PaperLib.NumberTheory.shintaniConeZeta α β` on the real half-line $\sigma > 1$ with the double Dirichlet series $$\sum_{p = 1}^{\infty} \sum_{q = 0}^{\infty} \bigl((p + q\alpha)(p + q\beta)\bigr)^{-\sigma},$$ completing the analytic-continuation bridge for the Shintani–Zagier decomposition of real quadratic Dedekind zeta functions.

**Main results**

- `PaperLib.NumberTheory.shintaniConeZeta_eq_tsum_of_real_gt_one`: for $\alpha, \beta > 0$ and real $\sigma > 1$, `shintaniConeZeta α β (σ : ℂ)` equals the double Dirichlet series $\sum_{p=0}^{\infty} \sum_{q=0}^{\infty} (((p + 1) + q\alpha)((p + 1) + q\beta))^{-\sigma}$.

**Literature-linked results**

- *theorem, exact match* — Identification of the Mellin-regularized 2D Shintani cone zeta function with the double Dirichlet series for real sigma > 1 via Euler Gamma integrals and Tonelli's theorem. (1 declaration; Zagier 1976; Shintani 1976)

**Sources**: [Zagier 1976](https://doi.org/10.5169/seals-48175), *On the values at negative integers of the zeta-function of a real quadratic field*; [Shintani 1976](https://doi.org/10.15083/00039702), *On evaluation of zeta functions of totally real algebraic number fields at non-positive integers*


### Analytic Continuation and Evaluation at $s = -1$ of the 2D Shintani Cone Zeta Function

`PaperLib.NumberTheory.ZetaValue.ShintaniConeZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaValue/ShintaniConeZeta.lean) · 14 public theorems · 2 definitions · 1,076 lines

For positive real numbers $\alpha, \beta > 0$, this module constructs the degree-4 Mellin-regularized expression `PaperLib.NumberTheory.shintaniConeZeta α β`, proves that it is complex analytic on the punctured half-plane $\{s \in \mathbb{C} : -3/2 < \mathrm{Re}(s),\; s \notin \{1, 1/2, -1/2\}\}$, and evaluates it at $s = -1$ in closed rational form.

**Main definitions**

- `PaperLib.NumberTheory.shintaniHalf`: regularized half-sector Mellin amplitude $H_{\alpha,\beta}(s)$ using degree-4 Taylor subtraction at $t = 0$ (the $k = 3$ remainder integral is omitted because `coneCoeff α β 3` is affine in $x$, so `coneCoeffRem α β 3` vanishes identically).
- `PaperLib.NumberTheory.shintaniConeZeta`: explicit Mellin-regularized representation of $Z(s; \alpha, \beta)$ on $\mathrm{Re}(s) > -3/2$.

**Main results**

- `PaperLib.NumberTheory.shintaniHalf_def`: definitional unfolding of `PaperLib.NumberTheory.shintaniHalf`.
- `PaperLib.NumberTheory.shintaniConeZeta_def`: definitional unfolding of `PaperLib.NumberTheory.shintaniConeZeta`.
- `PaperLib.NumberTheory.isPreconnected_shintaniDomain`: path-connectedness (and hence preconnectedness) of the punctured half-plane `{s : ℂ | -3 / 2 < s.re ∧ s ≠ 1 ∧ s ≠ 1 / 2 ∧ s ≠ -1 / 2}`.
- `PaperLib.NumberTheory.analyticOnNhd_shintaniConeZeta`: complex analyticity of `PaperLib.NumberTheory.shintaniConeZeta α β` on `{s : ℂ | -3 / 2 < s.re ∧ s ≠ 1 ∧ s ≠ 1 / 2 ∧ s ≠ -1 / 2}`.
- `PaperLib.NumberTheory.shintaniConeZeta_neg_one`: closed evaluation $Z(-1; \alpha, \beta) = \frac{(\alpha+\beta)^3 - 6(\alpha+\beta)\alpha\beta}{1440} + \frac{(\alpha+\beta)^3 - 6(\alpha+\beta)\alpha\beta}{1440 \alpha^2 \beta^2} + \frac{\alpha+\beta}{144}$.

**Literature-linked results**

- *theorem, exact match* — Connectedness of the punctured half-plane domain, analyticity on Re(s) > -3/2 away from {1, 1/2, -1/2}, and exact rational evaluation of the 2D Shintani cone zeta function at s = -1. (4 declarations; Zagier 1976; Shintani 1976)

**Sources**: [Zagier 1976](https://doi.org/10.5169/seals-48175), *On the values at negative integers of the zeta-function of a real quadratic field*; [Shintani 1976](https://doi.org/10.15083/00039702), *On evaluation of zeta functions of totally real algebraic number fields at non-positive integers*


