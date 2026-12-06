# Lie — Zassenhaus

Area `PaperLib.Algebra.Lie` of DeepMind's PaperLib: 337 modules, 16,410 public theorems, 4,601 definitions. This file is part 5 of 5 (5 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Zassenhaus/Analytic` | 19 | Exponential Conjugation, Duhamel Adjoint Integrals, and Weyl Splitting in Banach Algebras |
| `Zassenhaus/FormalODE` | 54 | Homogeneous Word Series and Formal Linear ODE Calculus |
| `Zassenhaus/IteratedAdjoint` | 24 | Iterated Adjoint Action in Lie Rings and Associative Rings |
| `Zassenhaus/Recursion` | 12 | The Casas-Murua-Nadinic Lie-Bracket Recursion for Zassenhaus Exponents |
| `Zassenhaus/WordSeries` | 15 | Homogeneous Zassenhaus Exponents in Noncommutative Word Series |

### Exponential Conjugation, Duhamel Adjoint Integrals, and Weyl Splitting in Banach Algebras

`PaperLib.Algebra.Lie.Zassenhaus.Analytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Lie/Zassenhaus/Analytic.lean) · 19 public theorems · 0 definitions · 514 lines

This module develops standard Banach-algebra prerequisites for exponential conjugation, Duhamel adjoint integrals, and two-step nilpotent exponential splitting in complete normed unital associative real algebras `A` equipped with the commutator Lie bracket `⁅a, b⁆ = a * b - b * a`, proved unconditionally under standard Lean axioms:

1. Submultiplicative norm bounds `‖adIter x n y‖ ≤ (2 * ‖x‖) ^ n * ‖y‖`, absolute norm-summability of the adjoint conjugation series `∑' n, ((-t) ^ n / n!) • adIter x n y` with norm sum bounded by `‖y‖ * Real.exp (2 * |t| * ‖x‖)`, uniform convergence on bounded subsets of `ℝ`, and norm-summability of the Duhamel adjoint series `∑' n, ((-1) ^ n / (n + 1)!) • adIter x n y`.
2. The exponential conjugation identity `exp (-t • x) * y * exp (t • x) = ∑' n, ((-t) ^ n / n!) • adIter x n y` and Duhamel's adjoint integral formula `∫ t in 0..1, exp (-t • x) * y * exp (t • x) = ∑' n, ((-1) ^ n / (n + 1)!) • adIter x n y`.
3. Differentiation of `s ↦ exp (f s)` along curves whose value and derivative commute, and the two-step nilpotent (Weyl) exponential factorization `exp (x + y) = exp x * exp y * exp (-(2⁻¹ : ℝ) • ⁅x, y⁆)` under `⁅x, ⁅x, y⁆⁆ = 0` and `⁅y, ⁅x, y⁆⁆ = 0`, proved via Banach-space ODE uniqueness on `[0, 1]`.

**Main results**

- `PaperLib.LieRing.norm_adIter_le`, `PaperLib.LieRing.norm_adIter_smul_div_factorial_le`, `PaperLib.LieRing.summable_norm_adIter_smul_div_factorial`, `PaperLib.LieRing.tsum_norm_adIter_smul_div_factorial_le`, `PaperLib.LieRing.summable_adIter_smul_div_factorial`, `PaperLib.LieRing.norm_tsum_adIter_smul_div_factorial_le`, `PaperLib.LieRing.tendstoUniformlyOn_adIter_smul_div_factorial`, `PaperLib.LieRing.summable_norm_adIter_pow_div_factorial`, `PaperLib.LieRing.summable_adIter_pow_div_factorial`, `PaperLib.LieRing.summable_norm_adIter_div_factorial`, `PaperLib.LieRing.summable_adIter_div_factorial`: norm estimates, norm-summability, uniform convergence on bounded sets, and Duhamel-series summability for iterated adjoints.
- `PaperLib.NormedSpace.exp_neg_smul_mul_mul_exp_smul`, `PaperLib.NormedSpace.hasSum_adIter_smul_div_factorial`, `PaperLib.NormedSpace.continuous_exp_neg_smul_mul_mul_exp_smul`, `PaperLib.NormedSpace.intervalIntegrable_exp_neg_smul_mul_mul_exp_smul`, `PaperLib.NormedSpace.intervalIntegral_exp_neg_smul_mul_mul_exp_smul_zero_to`, `PaperLib.NormedSpace.intervalIntegral_exp_neg_smul_mul_mul_exp_smul`: exponential conjugation series and Duhamel's adjoint integral identity in complete normed real algebras.
- `PaperLib.NormedSpace.hasDerivAt_exp_comp_of_commute`, `PaperLib.NormedSpace.exp_add_eq_mul_exp_mul_exp_of_lie_eq_zero`: chain rule for `exp` along curves whose value and derivative commute, and the two-step nilpotent Weyl splitting.

**Literature-linked results**

- *theorem, close match* — Lie-theoretic theorems and characterizations for exponential conjugation, Duhamel adjoint integrals, and two-step nilpotent Weyl exponential splitting in Banach algebras. (6 declarations; Wilcox 1967)
- *theorem, close match* — Lie-theoretic theorems and characterizations for exponential conjugation, Duhamel adjoint integrals, and two-step nilpotent Weyl exponential splitting in Banach algebras. (6 declarations; Magnus 1954)
- *theorem, close match* — Lie-theoretic theorems and characterizations for exponential conjugation, Duhamel adjoint integrals, and two-step nilpotent Weyl exponential splitting in Banach algebras. (7 declarations; Blanes, Casas, Oteo & Ros 2008)

**Sources**: [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Varadarajan 1984](https://doi.org/10.1007/978-1-4612-1126-6), *Lie Groups, Lie Algebras, and Their Representations*; [Wilcox 1967](https://doi.org/10.1063/1.1705306), *Exponential Operators and Parameter Differentiation in Quantum Physics*; [Magnus 1954](https://doi.org/10.1002/cpa.3160070404), *On the exponential solution of differential equations for a linear operator*; [Blanes, Casas, Oteo & Ros 2008](https://doi.org/10.1016/j.physrep.2008.11.001), *The Magnus expansion and some of its applications*


### Homogeneous Word Series and Formal Linear ODE Calculus

`PaperLib.Algebra.Lie.Zassenhaus.FormalODE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Lie/Zassenhaus/FormalODE.lean) · 54 public theorems · 6 definitions · 622 lines

This module develops homogeneous elements in `TauCeti.WordSeries ι R`, their interaction with the word-length filtration `TauCeti.WordSeries.filtration` and homogeneous projections `TauCeti.WordSeries.homogeneousProj`, and the formal univariate differential equation calculus in `FormalTimeSeries` on `ℕ → TauCeti.WordSeries ι R` via Cauchy convolution products, formal derivatives, uniqueness of linear initial-value problems over commutative `ℚ`-algebras, and formal exponential inversion, proved under standard Lean axioms.

**Main declarations**

- `TauCeti.WordSeries.IsHomogeneous`, `TauCeti.WordSeries.isHomogeneous_def`, `TauCeti.WordSeries.isHomogeneous_iff`, `TauCeti.WordSeries.IsHomogeneous.mem_filtration`, `TauCeti.WordSeries.eq_zero_of_isHomogeneous_of_mem_filtration_succ`, `TauCeti.WordSeries.isHomogeneous_homogeneousProj`, `TauCeti.WordSeries.homogeneousProj_sub_mem_filtration_succ`, `TauCeti.WordSeries.mem_filtration_one_iff`, `FormalTimeSeries.isHomogeneous_zero`, `FormalTimeSeries.isHomogeneous_C`, `FormalTimeSeries.isHomogeneous_one`, `FormalTimeSeries.isHomogeneous_X`: homogeneous word series and filtration projections.
- `FormalTimeSeries.tsConst`, `FormalTimeSeries.tsMul`, `FormalTimeSeries.tsDeriv`, `FormalTimeSeries.tsSumFiltered`, `FormalTimeSeries.tsExp`, `FormalTimeSeries.tsDeriv_tsMul`, `FormalTimeSeries.tsMul_mem_filtration`, `FormalTimeSeries.tsSumFiltered_tsMul`, `FormalTimeSeries.tsOde_unique`, `FormalTimeSeries.tsDeriv_tsExp`, `FormalTimeSeries.tsDeriv_tsExp_right`, `FormalTimeSeries.tsMul_tsExp_neg_left`, `TauCeti.WordSeries.exp_congr`, `TauCeti.WordSeries.exp_neg_mul_exp`, `TauCeti.WordSeries.exp_mul_exp_neg`: formal time-series Cauchy calculus, linear ODE uniqueness, and formal exponential inversion.

**Literature-linked results**

- *theorem, close match* — Lie-theoretic theorems and characterizations for homogeneous noncommutative word series and Cauchy-product formal linear differential equations. (12 declarations; Magnus 1954)
- *theorem, close match* — Lie-theoretic theorems and characterizations for homogeneous noncommutative word series and Cauchy-product formal linear differential equations. (12 declarations; Casas, Murua & Nadinic 2012)
- *theorem, close match* — Lie-theoretic theorems and characterizations for homogeneous noncommutative word series and Cauchy-product formal linear differential equations. (12 declarations; Blanes, Casas, Oteo & Ros 2008)

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; Bourbaki 1998, *Lie Groups and Lie Algebras. Chapters 1–3*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Magnus 1954](https://doi.org/10.1002/cpa.3160070404), *On the exponential solution of differential equations for a linear operator*; [Casas, Murua & Nadinic 2012](https://doi.org/10.1016/j.cpc.2012.06.006), *Efficient computation of the Zassenhaus formula*; [Blanes, Casas, Oteo & Ros 2008](https://doi.org/10.1016/j.physrep.2008.11.001), *The Magnus expansion and some of its applications*


### Iterated Adjoint Action in Lie Rings and Associative Rings

`PaperLib.Algebra.Lie.Zassenhaus.IteratedAdjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Lie/Zassenhaus/IteratedAdjoint.lean) · 24 public theorems · 1 definitions · 233 lines

This module develops the iterated adjoint operator `LieRing.adIter x k y = (fun w ↦ ⁅x, w⁆)^[k] y` in an arbitrary Lie ring `L`, its linearity and equivariance properties over Lie rings and Lie algebras, and its commutator recurrence and binomial expansion in associative rings equipped with the commutator Lie bracket `⁅a, b⁆ = a * b - b * a`.

**Main declarations**

- `LieRing.adIter`, `LieRing.adIter_def`, `LieRing.adIter_zero`, `LieRing.adIter_succ`, `LieRing.adIter_succ'`, `LieRing.adIter_one`, `LieRing.adIter_zero_left`, `LieRing.adIter_zero_right`, `LieRing.adIter_self_right`, `LieRing.adIter_add`, `LieRing.adIter_comm`, `LieRing.adIter_neg_left`, `LieRing.adIter_neg_right`, `LieRing.adIter_add_right`, `LieRing.adIter_sub_right`, `LieRing.adIter_nsmul_right`, `LieRing.adIter_zsmul_right`, `LieRing.adIter_sum_right`: definition and elementary API for the iterated adjoint action in any Lie ring.
- `LieRing.adIter_eq_ad_pow`, `LieRing.adIter_smul_left`, `LieRing.adIter_smul_right`, `LieRing.map_adIter`: identification with `(LieAlgebra.ad R L x ^ k) y`, scalar homogeneity, and equivariance under Lie algebra homomorphisms.
- `LieRing.adIter_associative_one`, `LieRing.adIter_associative_succ`, `LieRing.adIter_binomial_of_associative`: commutator formulas and binomial expansion in associative rings.

**Literature-linked results**

- *theorem, close match* — Lie-theoretic theorems and characterizations for iterated adjoint operators in Lie rings and binomial commutator expansions in associative rings. (11 declarations; Magnus 1954)
- *theorem, close match* — Lie-theoretic theorems and characterizations for iterated adjoint operators in Lie rings and binomial commutator expansions in associative rings. (12 declarations; Wilcox 1967)

**Sources**: Bourbaki 1998, *Lie Groups and Lie Algebras. Chapters 1–3*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Magnus 1954](https://doi.org/10.1002/cpa.3160070404), *On the exponential solution of differential equations for a linear operator*; [Wilcox 1967](https://doi.org/10.1063/1.1705306), *Exponential Operators and Parameter Differentiation in Quantum Physics*


### The Casas-Murua-Nadinic Lie-Bracket Recursion for Zassenhaus Exponents

`PaperLib.Algebra.Lie.Zassenhaus.Recursion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Lie/Zassenhaus/Recursion.lean) · 12 public theorems · 2 definitions · 265 lines

Flags: 2 formalization caveats

This module formalizes the Casas-Murua-Nadinic (2012) pure Lie-bracket recursion (`LieRing.cmnF` and `LieRing.cmnC`) for the Zassenhaus exponents over any Lie algebra `L` over a commutative `ℚ`-algebra `R`, derives the explicit low-degree formulas `C_2 = (-1 / 2) • ⁅x, y⁆` and `C_3 = (1 / 3) • ⁅y, ⁅x, y⁆⁆ + (1 / 6) • ⁅x, ⁅x, y⁆⁆`, and proves vanishing of all higher exponents in the commuting case (`⁅x, y⁆ = 0`) and in the two-step nilpotent case (`⁅x, ⁅x, y⁆⁆ = 0` and `⁅y, ⁅x, y⁆⁆ = 0` for `3 ≤ n`). All results are proved under standard Lean axioms.

**Main definitions**

- `LieRing.cmnF`: the Casas-Murua-Nadinic auxiliary two-parameter Lie-bracket array $f_{m,n}$.
- `LieRing.cmnC`: the Casas-Murua-Nadinic Zassenhaus Lie-exponent sequence $C_n$.

**Main results**

- `LieRing.cmnF_zero_left`, `LieRing.cmnF_zero_right`, `LieRing.cmnF_one`, `LieRing.cmnF_succ_succ`: boundary and recursive row equations for `LieRing.cmnF`.
- `LieRing.cmnC_zero`, `LieRing.cmnC_one`, `LieRing.cmnC_succ`: boundary and defining equations for `LieRing.cmnC`.
- `LieRing.cmnC_two`, `LieRing.cmnC_three`: explicit low-degree formulas for $C_2$ and $C_3$.
- `LieRing.cmnF_of_lie_eq_zero`, `LieRing.cmnC_of_lie_eq_zero`, `LieRing.cmnC_of_lie_lie_eq_zero`: vanishing of all higher exponents for commuting and two-step nilpotent pairs.

**Literature-linked results**

- *theorem, close match* — Lie-theoretic theorems and characterizations for the Casas–Murua–Nadinic pure Lie-bracket recursion for homogeneous Zassenhaus exponents. (4 declarations; Casas, Murua & Nadinic 2012)
- *theorem, close match* — Lie-theoretic theorems and characterizations for the Casas–Murua–Nadinic pure Lie-bracket recursion for homogeneous Zassenhaus exponents. (4 declarations; Scholz & Weyrauch 2006)
- *theorem, close match* — Lie-theoretic theorems and characterizations for the Casas–Murua–Nadinic pure Lie-bracket recursion for homogeneous Zassenhaus exponents. (4 declarations; Blanes, Casas, Oteo & Ros 2008)

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; Bourbaki 1998, *Lie Groups and Lie Algebras. Chapters 1–3*; [Casas, Murua & Nadinic 2012](https://doi.org/10.1016/j.cpc.2012.06.006), *Efficient computation of the Zassenhaus formula*; [Scholz & Weyrauch 2006](https://doi.org/10.1063/1.2178586), *A note on the Zassenhaus product formula*; [Blanes, Casas, Oteo & Ros 2008](https://doi.org/10.1016/j.physrep.2008.11.001), *The Magnus expansion and some of its applications*


### Homogeneous Zassenhaus Exponents in Noncommutative Word Series

`PaperLib.Algebra.Lie.Zassenhaus.WordSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Lie/Zassenhaus/WordSeries.lean) · 15 public theorems · 4 definitions · 669 lines

This module establishes existence and uniqueness of the homogeneous Zassenhaus exponents `(C_n)_{n ≥ 2}` in `TauCeti.WordSeries ι R` over a commutative `ℚ`-algebra `R`, proves filtration-congruence estimates for formal word-series exponentials and partial Zassenhaus products, computes the degree-`2` homogeneous Zassenhaus exponent `C_2(X, Y) = -(1/2)(X * Y - Y * X)`, and verifies nonvanishing on free two-letter generators in `WordSeries (Fin 2) ℚ`, proved under standard Lean axioms.

**Main declarations**

- `TauCeti.WordSeries.zassenhausProd`, `TauCeti.WordSeries.zassenhausProd_zero`, `TauCeti.WordSeries.zassenhausProd_one`, `TauCeti.WordSeries.zassenhausProd_succ_succ`, `TauCeti.WordSeries.zassenhausTerm`, `TauCeti.WordSeries.isHomogeneous_zassenhausTerm`, `TauCeti.WordSeries.zassenhausProd_zassenhausTerm_sub_mem_filtration`, `TauCeti.WordSeries.eq_of_homogeneous_zassenhaus`, `TauCeti.WordSeries.existsUnique_homogeneous_zassenhaus`: partial Zassenhaus exponential products and existence and uniqueness of homogeneous Zassenhaus terms.
- `TauCeti.WordSeries.exp_sub_one_add_mem_filtration`, `TauCeti.WordSeries.exp_sub_exp_mem_filtration`, `TauCeti.WordSeries.zassenhausTerm_two`, `FormalTimeSeries.zassenhausTerm_two_X_zero_one_ne_zero`: exponential filtration remainder estimates, closed-form degree-`2` Zassenhaus exponent, and nonvanishing in `WordSeries (Fin 2) ℚ`.

**Literature-linked results**

- *theorem, close match* — Lie-theoretic theorems and characterizations for existence, uniqueness, and filtration congruences of homogeneous Zassenhaus exponents in noncommutative word series. (5 declarations; Casas, Murua & Nadinic 2012)
- *theorem, close match* — Lie-theoretic theorems and characterizations for existence, uniqueness, and filtration congruences of homogeneous Zassenhaus exponents in noncommutative word series. (5 declarations; Scholz & Weyrauch 2006)
- *theorem, close match* — Lie-theoretic theorems and characterizations for existence, uniqueness, and filtration congruences of homogeneous Zassenhaus exponents in noncommutative word series. (5 declarations; Magnus 1954)

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; Bourbaki 1998, *Lie Groups and Lie Algebras. Chapters 1–3*; [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Casas, Murua & Nadinic 2012](https://doi.org/10.1016/j.cpc.2012.06.006), *Efficient computation of the Zassenhaus formula*; [Scholz & Weyrauch 2006](https://doi.org/10.1063/1.2178586), *A note on the Zassenhaus product formula*; [Magnus 1954](https://doi.org/10.1002/cpa.3160070404), *On the exponential solution of differential equations for a linear operator*


