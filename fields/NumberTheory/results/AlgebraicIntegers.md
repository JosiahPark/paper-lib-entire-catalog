# Algebraic Integers

Area `PaperLib.NumberTheory.AlgebraicIntegers` of DeepMind's PaperLib: 23 modules, 1,123 public theorems, 147 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChebyshevTrace` | 13 | Chebyshev–Dickson Frobenius Traces and Point-Count Identities |
| `CosineMinpoly` | 40 | Minimal Polynomials of Algebraic Cosines (Lehmer 1933 & Watkins–Zeitlin 1993) |
| `CyclotomicCosine` | 47 | Real Cyclotomic Polynomials and Lehmer's Cosine Degree Theorem |
| `JoukowskyWeil` | 19 | Joukowsky–Weil Correspondence, Quadratic Weil Bridge, and Even Real-Root Multiplicity |
| `PerronCone` | 22 | Rational Perron Cone, Gordan's Lemma, and the Slim Cone Lemma |
| `PerronSpace` | 54 | Perron Space, Companion Multiplication, Conjugate Evaluations, and Invariant Perron Cones |
| `PisotExpansion/Basic` | 58 | General Greedy Base-`β` Expansions and Eventual Tail Periodicity |
| `PisotExpansion/QuadraticUnit` | 32 | Greedy Expansions for Quadratic Pisot Units `ε^2 = m * ε - 1` |
| `PisotField` | 15 | Galois Conjugates of Polynomial Evaluations and Pisot Numbers in Real Number Fields |
| `PisotMatrix` | 64 | Bounded Matrix Orbits, Milne's Galois Subspace Descent, and Primitive Pisot Matrices |
| `PisotSalem` | 101 | Perron, Pisot, and Salem Numbers and Kronecker's Root-of-Unity Theorem |
| `PisotSalemUnits` | 29 | Real Algebraic Units, Pisot Units, and Salem Units |
| `PowerSum` | 64 | Dickson Trace Polynomials, Girard–Newton Power Sums, and Linear Power-Sum Pairings |
| `RealSturm` | 38 | Computable Sturm Certification and Coefficient Bounds for Real Weil Polynomials |
| `RealWeil` | 66 | Real Weil Polynomials, Zeta Reversal, and the Joukowsky--Weil Lift |
| `SalemCorrespondence` | 34 | Shifted Joukowsky Correspondence for Salem Numbers |
| `SalemTrace` | 71 | Algebraic Units, Salem Norms, and Salem Trace Polynomials |
| `TotallyPositive` | 49 | Totally Positive Polynomials, Sign-Alternation Separation, and Smyth–Flammang Bounds |
| `TotallyRealInterval` | 33 | Totally Real Conjugate Intervals, Julia Robinson Numbers, and Degree-Bounded Composita |
| `TrigonometricLehmer` | 52 | Lehmer's Trigonometric Integrality Theorem and Waring–Dickson Power-Sum Recurrences |
| `WeakPerron` | 47 | Weak Perron Numbers, Lind's Power Theorem, and the Even Lemma |
| `WeilNumber` | 106 | Quadratic Weil $q$-Numbers, Frobenius–Verschiebung Orders, and Newton Polygons |
| `WeilPolynomial` | 69 | Reciprocal Weil Polynomials and Archimedean $q$-Weil Polynomials |

### Chebyshev–Dickson Frobenius Traces and Point-Count Identities

`PaperLib.NumberTheory.AlgebraicIntegers.ChebyshevTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/ChebyshevTrace.lean) · 13 public theorems · 2 definitions · 264 lines

This module develops the formal Frobenius trace calculus and point-count formulas associated to polynomials $h \in \mathbb{Z}[X]$ of formal genus $g$ via first-kind Dickson polynomials `Polynomial.dickson 1 (q : ℤ) r` and formal Girard–Newton power sums `Polynomial.newtonPowerSum`:

1. **Formal Frobenius traces (`Polynomial.realWeilFrobTrace`)**: computable evaluation $T_r(q, g, h) = \sum_{k=0}^r v_{q, r, k} S_k(g, h) \in \mathbb{Z}$ via `Polynomial.dicksonOneCoeff` and `Polynomial.newtonPowerSum`, its identification with the linear pairing `Polynomial.powerSumEval g h (dickson 1 (q : ℤ) r)`, and genus-$0$ vanishing.
2. **Joukowsky–Weil trace bridge and multiplicativity**: equality $T_r(q, g, h) = S_r(2g, \Lambda_{q, g}(h))$ between `Polynomial.realWeilFrobTrace` and the $r$-th Newton power sum of `Polynomial.weilLiftPoly` on monic degree-$g$ polynomials, additivity $T_r(q, g_1 + g_2, h_1 h_2) = T_r(q, g_1, h_1) + T_r(q, g_2, h_2)$ on monic products, and linear factor evaluation $T_r(q, 1, X - a) = D_r(a, q)$.
3. **Formal rational point counts (`Polynomial.realWeilPointCount`) and low-index formulas**: explicit expressions for $T_0$, $T_1$ ($g \ge 1$), $T_2$ ($g \ge 2$), $N_0$, and $N_1(q, g, h) = q + 1 + h_{g - 1}$ ($g \ge 1$).

**Main declarations**

- `Polynomial.realWeilFrobTrace`, `Polynomial.realWeilFrobTrace_eq_powerSumEval`: computable $r$-th formal Frobenius trace $T_r(q, g, h) \in \mathbb{Z}$ and its `Polynomial.powerSumEval` characterization against `Polynomial.dickson 1 (q : ℤ) r`.
- `Polynomial.realWeilFrobTrace_eq_newtonPowerSum_weilLiftPoly`: agreement between `Polynomial.realWeilFrobTrace` and `Polynomial.newtonPowerSum` on `Polynomial.weilLiftPoly`.
- `Polynomial.realWeilFrobTrace_mul`, `Polynomial.realWeilFrobTrace_X_sub_C`: additivity of `Polynomial.realWeilFrobTrace` on monic products and evaluation on linear factors $X - a$.
- `Polynomial.realWeilPointCount`, `Polynomial.realWeilFrobTrace_zero`, `Polynomial.realWeilFrobTrace_one_eq_neg_coeff_sub_one`, `Polynomial.realWeilFrobTrace_two_eq`, `Polynomial.realWeilPointCount_one_eq_add_coeff_sub_one`: formal extension point counts and explicit low-degree coefficient formulas.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Tate 1966](https://doi.org/10.1007/bf01404549), *Endomorphisms of abelian varieties over finite fields*


### Minimal Polynomials of Algebraic Cosines (Lehmer 1933 & Watkins–Zeitlin 1993)

`PaperLib.NumberTheory.AlgebraicIntegers.CosineMinpoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/CosineMinpoly.lean) · 40 public theorems · 1 definitions · 809 lines

This module proves Lehmer's 1933 degree and minimal-polynomial theorem and the 1993 Watkins–Zeitlin complete root characterization for the algebraic integers `2 * Real.cos (2 * Real.pi * k / n)`:

1. **Primitive root and complex cosine bridge**: identification of `ζ = Complex.exp (2 * Real.pi * Complex.I * k / n)` as a primitive `n`-th root of unity when `n ≠ 0` and `Nat.Coprime k n`, together with Euler's formula `((2 * Real.cos θ : ℝ) : ℂ) = e^{iθ} + e^{-iθ}`.
2. **Lehmer's Theorem (1933)**: for `3 ≤ n` and `Nat.Coprime k n`, `ζ ∉ Set.range (algebraMap ℝ ℂ)` and `[ℚ⟮ζ⟯ : ℚ⟮ζ + ζ⁻¹⟯] = 2`, yielding `2 ∣ n.totient`, `Module.finrank ℚ ℚ⟮2 * Real.cos (2 * Real.pi * k / n)⟯ = n.totient / 2`, exact degree `n.totient / 2` for both `minpoly ℚ` and `minpoly ℤ`, monicity and irreducibility of `minpoly ℤ` over `ℤ`, and Gauss-lemma compatibility with `minpoly ℚ`.
3. **Watkins–Zeitlin Theorem (1993)**: the half-interval coprime index set `Real.coprimeHalfFinset n` of cardinality `n.totient / 2` (`3 ≤ n`), injectivity of `k ↦ 2 * Real.cos (2 * Real.pi * k / n)` on `Real.coprimeHalfFinset n`, Galois invariance of `minpoly ℚ` and `minpoly ℤ` across coprime numerators, complete linear-factor splitting over `ℝ` and `ℂ`, exact `rootSet` characterizations over `ℝ` and `ℂ`, and separability over `ℚ`.
4. **Concrete and sharpness witnesses**: exact minimal polynomials at `n = 3` (`X + 1`), `n = 6` (`X - 1`), and `n = 5` (`X ^ 2 + X - 1` of degree `2` with distinct roots `2 * cos (2π/5)` and `2 * cos (4π/5)`), together with the non-coprime sharpness witness `(n, k) = (8, 2)` of degree `1 ≠ 8.totient / 2 = 2`.

**Main declarations**

- `Real.isPrimitiveRoot_exp_two_pi_mul_I_div`, `Real.two_mul_cos_eq_exp_add_inv`, `Real.two_mul_cos_two_pi_div_eq_sub_add_inv`: complex exponential primitive root and cosine bridge.
- `Real.exp_two_pi_mul_I_div_not_mem_range_ofReal`, `Real.relfinrank_adjoin_two_mul_cos_adjoin_exp`, `Real.finrank_adjoin_two_mul_cos`, `Real.natDegree_minpoly_rat_two_mul_cos`, `Real.natDegree_minpoly_int_two_mul_cos`, `Real.monic_minpoly_int_two_mul_cos`, `Real.irreducible_minpoly_int_two_mul_cos`, `Real.map_minpoly_int_two_mul_cos`: Lehmer's degree, integrality, monicity, and irreducibility theorems.
- `Real.coprimeHalfFinset`, `Real.card_coprimeHalfFinset_eq_totient_div_two`, `Real.injOn_two_mul_cos_coprimeHalfFinset`, `Real.aeval_minpoly_rat_two_mul_cos_eq_zero`, `Real.minpoly_rat_two_mul_cos_eq_of_coprime`, `Real.map_minpoly_rat_two_mul_cos_eq_prod_linear`, `Real.mem_rootSet_minpoly_rat_two_mul_cos_iff`, `Real.separable_minpoly_rat_two_mul_cos`: Watkins–Zeitlin root characterization and linear factorization.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lehmer 1933](https://doi.org/10.2307/2301023), *A Note on Trigonometric Algebraic Numbers*; [Watkins & Zeitlin 1993](https://doi.org/10.1080/00029890.1993.11990434), *The Minimal Polynomial of cos(2π/n)*


### Real Cyclotomic Polynomials and Lehmer's Cosine Degree Theorem

`PaperLib.NumberTheory.AlgebraicIntegers.CyclotomicCosine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/CyclotomicCosine.lean) · 47 public theorems · 2 definitions · 814 lines

At base parameter $q = 1$, the Joukowsky substitution $x = z + z^{-1}$ maps primitive $m$-th roots of unity $\zeta = e^{2\pi i k / m}$ ($m > 2$, $\gcd(k, m) = 1$) to the real algebraic integers $2 \cos(2\pi k / m) \in [-2, 2]$. Applying the Chebyshev real-Weil descent operator `Polynomial.realWeilDescentPoly 1 (m.totient / 2)` to `Polynomial.cyclotomic m ℤ` defines the $m$-th real cyclotomic polynomial $\Psi_m(X) \in \mathbb{Z}[X]$ (`RealCyclotomic.realCyclotomic`).

**Main declarations**

- `RealCyclotomic.intTotient`, `RealCyclotomic.intTotient_def`: Euler's totient function extended to integers via `Int.natAbs`.
- `RealCyclotomic.realCyclotomic`, `RealCyclotomic.realCyclotomic_def`: the $m$-th real cyclotomic polynomial $\Psi_m(X) = \Delta_{1, \lfloor \varphi(m)/2 \rfloor}(\Phi_m)(X) \in \mathbb{Z}[X]$.
- `RealCyclotomic.isQReciprocalPoly_cyclotomic`, `RealCyclotomic.isWeilPolynomial_cyclotomic`, `RealCyclotomic.weilLiftPoly_realCyclotomic`, `RealCyclotomic.eq_realCyclotomic_of_weilLiftPoly_eq`, `RealCyclotomic.monic_realCyclotomic`, `RealCyclotomic.natDegree_realCyclotomic`, `RealCyclotomic.isRealWeilPolynomial_realCyclotomic`: Weil-polynomial descent and Joukowsky properties of `realCyclotomic m` for `2 < m`.
- `RealCyclotomic.aeval_cyclotomic_eq_pow_mul_aeval_realCyclotomic_of_mul_eq_one`, `RealCyclotomic.aeval_cyclotomic_eq_pow_mul_aeval_realCyclotomic`, `RealCyclotomic.realCyclotomic_inj_of_two_lt`: Joukowsky evaluation identities and level injectivity.
- `RealCyclotomic.irreducible_realCyclotomic`, `RealCyclotomic.irreducible_map_realCyclotomic_rat`: irreducibility of $\Psi_m$ over `ℤ` and `ℚ` for `2 < m`.
- `RealCyclotomic.realCyclotomic_three`, `RealCyclotomic.realCyclotomic_four`, `RealCyclotomic.realCyclotomic_five`, `RealCyclotomic.realCyclotomic_six`, `RealCyclotomic.realCyclotomic_seven`, `RealCyclotomic.realCyclotomic_eight`, `RealCyclotomic.realCyclotomic_nine`, `RealCyclotomic.realCyclotomic_ten`, `RealCyclotomic.realCyclotomic_eleven`, `RealCyclotomic.realCyclotomic_twelve`, `RealCyclotomic.realCyclotomic_fifteen`, `RealCyclotomic.realCyclotomic_seventeen`: explicit closed forms.
- `RealCyclotomic.aeval_two_mul_cos_two_pi_mul_div_realCyclotomic`, `RealCyclotomic.minpoly_int_two_mul_cos_two_pi_mul_div`, `RealCyclotomic.minpoly_two_mul_cos_two_pi_mul_div`, `RealCyclotomic.minpoly_two_mul_cos_two_pi_div`, `RealCyclotomic.natDegree_minpoly_two_mul_cos_two_pi_mul_div`, `RealCyclotomic.natDegree_minpoly_ratCast_mul`, `RealCyclotomic.natDegree_minpoly_cos_two_pi_mul_div`, `RealCyclotomic.isAlgebraic_cos_two_pi_mul_div_int`, `RealCyclotomic.natDegree_minpoly_cos_two_pi_mul_div_int`, `RealCyclotomic.exists_coprime_Icc_two_mul_cos_rat_mul_pi`: Lehmer's cosine minimal-polynomial and degree theorems over `ℤ` and `ℚ`.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Lehmer 1933](https://doi.org/10.2307/2301023), *A Note on Trigonometric Algebraic Numbers*; [Watkins & Zeitlin 1993](https://doi.org/10.1080/00029890.1993.11990434), *The Minimal Polynomial of cos(2π/n)*


### Joukowsky–Weil Correspondence, Quadratic Weil Bridge, and Even Real-Root Multiplicity

`PaperLib.NumberTheory.AlgebraicIntegers.JoukowskyWeil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/JoukowskyWeil.lean) · 19 public theorems · 0 definitions · 548 lines

This module unites quadratic Weil `q`-numbers (`WeilNumber.IsWeilQNumber`), `q`-Weil polynomials (`Polynomial.IsWeilPolynomial`), and real `q`-Weil polynomials (`Polynomial.IsRealWeilPolynomial`):

1. **Quadratic Weil Bridge**: characterizes quadratic Weil `q`-numbers `z : ℂ` as the complex roots of genus-`1` `q`-Weil polynomials `Polynomial.quadraticWeilPoly q a`.
2. **Joukowsky–Weil Correspondence and Even Real-Root Multiplicity**: proves that `Polynomial.weilLiftPoly` and `Polynomial.realWeilDescentPoly` establish a bijection between real `q`-Weil polynomials of genus `g` and `q`-Weil polynomials of genus `g`, characterizes `q`-Weil polynomials via circle roots `‖z‖ = Real.sqrt q` of even real-root multiplicity without assuming `q`-reciprocity a priori, establishes existence and uniqueness of the Joukowsky functional preimage (`List.TFAE`), and records the odd-multiplicity sharpness witness `X ^ 2 - C 4` at `q = 4`.

**Main declarations**

- `WeilNumber.isWeilQNumber_iff_exists_isWeilPolynomial`: equivalence between quadratic Weil `q`-numbers and complex roots of genus-`1` `q`-Weil polynomials.
- `Polynomial.isRealWeilPolynomial_iff_isWeilPolynomial_weilLiftPoly`, `Polynomial.IsRealWeilPolynomial.isWeilPolynomial_weilLiftPoly`, `Polynomial.IsWeilPolynomial.isRealWeilPolynomial_realWeilDescentPoly`: bidirectional correspondence between real `q`-Weil polynomials and `q`-Weil polynomials.
- `Polynomial.even_rootMultiplicity_weilLiftPoly_of_isRealWeilPolynomial`, `Polynomial.IsWeilPolynomial.even_rootMultiplicity_real`, `Polynomial.isWeilPolynomial_of_monic_of_norm_eq_of_even_rootMultiplicity`, `Polynomial.isWeilPolynomial_iff_even_rootMultiplicity`: even real-root multiplicity criterion for `q`-Weil polynomials.
- `Polynomial.existsUnique_aeval_eq_pow_mul_of_isWeilPolynomial`, `Polynomial.existsUnique_isRealWeilPolynomial_of_isWeilPolynomial`, `Polynomial.weilPolynomial_tfae`: existence, uniqueness, and five-way `List.TFAE` equivalence.
- `Polynomial.monic_X_sq_sub_C_four`, `Polynomial.natDegree_X_sq_sub_C_four`, `Polynomial.norm_eq_sqrt_four_of_aeval_X_sq_sub_C_four_eq_zero`, `Polynomial.rootMultiplicity_map_real_X_sq_sub_C_four_two`, `Polynomial.rootMultiplicity_map_real_X_sq_sub_C_four_neg_two`, `Polynomial.odd_rootMultiplicity_map_real_X_sq_sub_C_four_two`, `Polynomial.odd_rootMultiplicity_map_real_X_sq_sub_C_four_neg_two`, `Polynomial.not_isWeilPolynomial_X_sq_sub_C_four`: sharpness witness showing `X ^ 2 - C 4` has all complex roots on `‖z‖ = Real.sqrt 4` yet odd real-root multiplicities at `±2`, failing `4`-Weil reciprocity.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Tate 1966](https://doi.org/10.1007/bf01404549), *Endomorphisms of abelian varieties over finite fields*; [Honda 1968](https://doi.org/10.2969/jmsj/02010083), *Isogeny classes of abelian varieties over finite fields*


### Rational Perron Cone, Gordan's Lemma, and the Slim Cone Lemma

`PaperLib.NumberTheory.AlgebraicIntegers.PerronCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/PerronCone.lean) · 22 public theorems · 5 definitions · 1,163 lines

Flags: 1 formalization caveat

This module constructs under standard Lean axioms the rational polyhedral subcone `NumberField.perronRationalCone hβ`, the Perron semigroup `NumberField.perronSemigroup hβ`, Gordan's finite-generation theorem, and the Slim Cone absorption lemma on top of `PaperLib.NumberTheory.AlgebraicIntegers.PerronSpace`:

1. **Rational polyhedral subcone (`NumberField.perronRationalCone`)**: covers the compact image of `NumberField.perronClosedSlice β` under `v ↦ β⁻¹ • ((1 ⊗ₜ ⟨β, _⟩) * v)` by finitely many rational simplices via `NumberField.denseRange_embedQ` and `NumberField.exists_pos_nat_smul_mem_range_embedO`, yielding `NumberField.perronConeGens hβ : Finset (𝓞 ℚ⟮β⟯)` such that `NumberField.perronRationalCone hβ ≤ NumberField.perronOpenCone β`, `(1 ⊗ₜ ⟨β, _⟩) * NumberField.perronClosedCone β ⊆ NumberField.perronRationalCone hβ`, and `NumberField.perronEigenvector hβ.isAlgebraic ∈ interior (NumberField.perronRationalCone hβ)`.
2. **Perron semigroup & Gordan's lemma**: defines `NumberField.perronSemigroup hβ : AddSubsemigroup (𝓞 ℚ⟮β⟯)` as `{u | u ≠ 0 ∧ NumberField.embedO β u ∈ KR_β}`, identifies it with nonzero lattice points via `PointedCone.latticePoints`, proves closure under `NumberField.perronAlgInt hβ.isIntegral` and exact division by `2`, and proves finite generation (`NumberField.exists_finset_closure_perronSemigroup` and `NumberField.fg_latticePoints_perronRationalCone`) via a compact zonotope bound and `NumberField.Embeddings.finite_of_norm_le`.
3. **Slim Cone Lemma & concrete witnesses**: proves `NumberField.exists_nat_pow_mul_mem_add_perronSemigroup`, using `NumberField.exists_pos_bound_perronConjPi` and `NumberField.perronEigenvector_mem_interior_perronRationalCone` to show `(NumberField.perronAlgInt hβ.isIntegral) ^ n * t ∈ s + NumberField.perronSemigroup hβ` for all sufficiently large `n`, alongside degree-`1` (`2`) and degree-`2` (`1 + √2`) witnesses.

**Main declarations**

- `NumberField.exists_perronConeGens`, `NumberField.perronConeGens`, `NumberField.perronConeGens_nonempty`, `NumberField.embedO_mem_perronOpenConeSet_of_mem_perronConeGens`, `NumberField.ne_zero_of_mem_perronConeGens`, `NumberField.perronRationalCone`, `NumberField.perronRationalCone_def`, `NumberField.perronRationalCone_le_perronOpenCone`, `NumberField.mul_gen_mem_perronRationalCone`, `NumberField.perronEigenvector_mem_interior_perronRationalCone`.
- `NumberField.perronSemigroup`, `NumberField.mem_perronSemigroup_iff`, `NumberField.embedO_mem_perronOpenConeSet_of_mem_perronSemigroup`, `NumberField.pos_of_mem_perronSemigroup`, `NumberField.mem_perronSemigroup_iff_ne_zero_and_mem_latticePoints`, `NumberField.perronConeGens_subset_perronSemigroup`, `NumberField.perronSemigroup_mul_perronAlgInt`, `NumberField.perronSemigroup_pow_mul`, `NumberField.perronAlgInt_mem_perronSemigroup`, `NumberField.mem_perronSemigroup_of_two_mul`, `NumberField.exists_finset_closure_perronSemigroup`, `NumberField.fg_latticePoints_perronRationalCone`, `NumberField.exists_nat_pow_mul_mem_add_perronSemigroup`.
- `NumberField.perronAlgInt_two_mem_perronSemigroup`, `NumberField.perronAlgInt_one_add_sqrt_two_mem_perronSemigroup`.
- `\label{sec:perron-cone}`; Lind, *Ergodic Theory Dynam. Systems* 4 (1984, 283–300; Lind–Marcus, *An Introduction to Symbolic Dynamics and Coding*, 2nd ed., Cambridge Univ. Press, 2021, §11.1):
- `\label{prop:perron-cone-rational}`: `NumberField.exists_perronConeGens`, `NumberField.perronConeGens`, `NumberField.perronConeGens_nonempty`, `NumberField.embedO_mem_perronOpenConeSet_of_mem_perronConeGens`, `NumberField.ne_zero_of_mem_perronConeGens`, `NumberField.perronRationalCone`, `NumberField.perronRationalCone_def`, `NumberField.perronRationalCone_le_perronOpenCone`, `NumberField.mul_gen_mem_perronRationalCone`, `NumberField.perronEigenvector_mem_interior_perronRationalCone`.
- `\label{prop:perron-cone-semigroup-gordan}`: `NumberField.perronSemigroup`, `NumberField.mem_perronSemigroup_iff`, `NumberField.embedO_mem_perronOpenConeSet_of_mem_perronSemigroup`, `NumberField.pos_of_mem_perronSemigroup`, `NumberField.mem_perronSemigroup_iff_ne_zero_and_mem_latticePoints`, `NumberField.perronConeGens_subset_perronSemigroup`, `NumberField.perronSemigroup_mul_perronAlgInt`, `NumberField.perronSemigroup_pow_mul`, `NumberField.perronAlgInt_mem_perronSemigroup`, `NumberField.mem_perronSemigroup_of_two_mul`, `NumberField.exists_finset_closure_perronSemigroup`, `NumberField.fg_latticePoints_perronRationalCone`.
- `\label{thm:perron-cone-slim}`: `NumberField.exists_nat_pow_mul_mem_add_perronSemigroup`, `NumberField.perronAlgInt_two_mem_perronSemigroup`, `NumberField.perronAlgInt_one_add_sqrt_two_mem_perronSemigroup`.

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Lind 1984](https://doi.org/10.1017/s0143385700002443), *The entropies of topological Markov shifts and a related class of algebraic integers*


### Perron Space, Companion Multiplication, Conjugate Evaluations, and Invariant Perron Cones

`PaperLib.NumberTheory.AlgebraicIntegers.PerronSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/PerronSpace.lean) · 54 public theorems · 20 definitions · 1,004 lines

This module develops the linear-algebraic, Galois-conjugate, topological, and invariant-cone foundations over `ℝ ⊗[ℚ] ℚ⟮β⟯` for algebraic and Perron numbers `β : ℝ`:

1. **Companion matrix action (`NumberField.tensorPowerBasisCoord_mul_gen`)**: defines `NumberField.PerronField β := ℚ⟮β⟯`, `NumberField.PerronSpace β := ℝ ⊗[ℚ] ℚ⟮β⟯`, the base-changed power basis `NumberField.tensorPowerBasis`, and identifies left multiplication by `1 ⊗ₜ[ℚ] ⟨β, _⟩` on `ℝ ⊗[ℚ] ℚ⟮β⟯` with `((Matrix.companion (minpoly ℚ β).natDegree (minpoly ℚ β)).map (algebraMap ℚ ℝ))` (whose characteristic polynomial is `minpoly ℚ β` by `Matrix.charpoly_companion`).
2. **Perron space & conjugate evaluations**: defines the dominant real evaluation `NumberField.PerronSpace.domEval`, conjugate evaluations `NumberField.PerronSpace.conjEval`, the product `NumberField.perronConjPi` (proved injective via `Algebra.discr`, with positive lower bound `NumberField.exists_pos_bound_perronConjPi`), `NumberField.embedQ`, `NumberField.embedO`, `NumberField.perronAlgInt`, density of `1 ⊗ₜ ℚ⟮β⟯`, and projective density of `𝓞 ℚ⟮β⟯` in `NumberField.PerronSpace β`.
3. **Invariant Perron cone & dominant eigenvector**: defines `NumberField.perronOpenConeSet β`, `NumberField.perronOpenCone β`, `NumberField.perronClosedConeSet β`, `NumberField.perronClosedCone β`, `NumberField.perronSlice β`, `NumberField.perronClosedSlice β`, and the explicit dominant eigenvector `NumberField.perronEigenvector hβ` via `(minpoly ℚ β) / (X - C β)`, proving openness of `NumberField.perronOpenConeSet β`, compactness of `NumberField.perronClosedSlice β`, and strict cone contraction `(1 ⊗ₜ ⟨β, _⟩) * v ∈ NumberField.perronOpenConeSet β` for all nonzero `v ∈ NumberField.perronClosedCone β`.

**Main declarations**

- `NumberField.tensorPowerBasis`, `NumberField.tensorPowerBasisCoord`, `NumberField.tensorPowerBasisCoord_mul_gen`.
- `NumberField.PerronField`, `NumberField.PerronSpace`, `NumberField.PerronField.domComplexAlgHom`, `NumberField.PerronSpace.domEval`, `NumberField.PerronSpace.conjEval`, `NumberField.perronConjPi`, `NumberField.perronConjPi_injective`, `NumberField.exists_pos_bound_perronConjPi`, `NumberField.embedQ`, `NumberField.embedO`, `NumberField.perronAlgInt`, `NumberField.denseRange_embedQ`, `NumberField.exists_pos_nat_smul_mem_range_embedO`, `NumberField.exists_mem_inv_nat_smul_embedO_of_isOpen`.
- `NumberField.perronOpenConeSet`, `NumberField.perronOpenCone`, `NumberField.perronClosedConeSet`, `NumberField.perronClosedCone`, `NumberField.perronSlice`, `NumberField.perronClosedSlice`, `NumberField.perronEigenvector`, `NumberField.perronOpenConeSet_isOpen`, `NumberField.perronClosedSlice_isCompact`, `NumberField.mul_gen_mem_perronOpenConeSet_of_mem_perronClosedCone`.
- `\label{sec:perron-space}`; Lind, *Ergodic Theory Dynam. Systems* 4 (1984, 283–300; Lind–Marcus, *An Introduction to Symbolic Dynamics and Coding*, 2nd ed., Cambridge Univ. Press, 2021, §11.1):
- `\label{lem:perron-space-companion-mult}`: `NumberField.PerronField`, `NumberField.PerronSpace`, `NumberField.tensorPowerBasis`, `NumberField.tensorPowerBasisCoord`, `NumberField.tensorPowerBasisCoord_tmul`, `NumberField.tensorPowerBasisCoord_mul_gen`, `NumberField.tensorPowerBasisCoord_mul_gen_embedQ`.
- `\label{def:perron-space-open-cone}`: `NumberField.PerronField.domComplexAlgHom`, `NumberField.PerronField.domComplexAlgHom_def`, `NumberField.PerronField.domComplexAlgHom_apply`, `NumberField.PerronSpace.domEval`, `NumberField.PerronSpace.domEval_def`, `NumberField.PerronSpace.domEval_tmul`, `NumberField.PerronSpace.conjEval`, `NumberField.PerronSpace.conjEval_def`, `NumberField.PerronSpace.conjEval_tmul`, `NumberField.PerronSpace.conjEval_domComplexAlgHom`, `NumberField.perronConjPi`, `NumberField.perronConjPi_apply`, `NumberField.embedQ`, `NumberField.embedQ_apply`, `NumberField.domEval_embedQ`, `NumberField.conjEval_embedQ`, `NumberField.embedO`, `NumberField.embedO_apply`, `NumberField.domEval_embedO`, `NumberField.conjEval_embedO`, `NumberField.perronAlgInt`, `NumberField.coe_perronAlgInt`, `NumberField.coe_coe_perronAlgInt`, `NumberField.embedO_perronAlgInt`, `NumberField.PerronSpace.instTopologicalSpace`, `NumberField.PerronSpace.instIsModuleTopology`, `NumberField.PerronSpace.instContinuousAdd`, `NumberField.perronOpenConeSet`, `NumberField.mem_perronOpenConeSet_iff`, `NumberField.perronOpenCone`, `NumberField.mem_perronOpenCone_iff`, `NumberField.perronClosedConeSet`, `NumberField.mem_perronClosedConeSet_iff`, `NumberField.perronClosedCone`, `NumberField.mem_perronClosedCone_iff`, `NumberField.perronSlice`, `NumberField.perronClosedSlice`, `NumberField.mem_perronSlice_iff`, `NumberField.mem_perronClosedSlice_iff`, `NumberField.perronEigenvector`.
- `\label{prop:perron-space-open-cone}`: `Real.IsPerron.isAlgebraic`, `NumberField.numberField_perronField`, `NumberField.perronConjPi_injective`, `NumberField.embedQ_injective`, `NumberField.embedO_injective`, `NumberField.perronAlgInt_ne_zero`, `NumberField.continuous_domEval`, `NumberField.continuous_conjEval`, `NumberField.tensorPowerBasisContinuousEquiv`, `NumberField.exists_pos_bound_perronConjPi`, `NumberField.exists_pos_nat_smul_mem_range_embedO`, `NumberField.denseRange_embedQ`, `NumberField.exists_mem_inv_nat_smul_embedO_of_isOpen`, `NumberField.zero_notMem_perronOpenConeSet`, `NumberField.perronOpenConeSet_add_mem`, `NumberField.perronOpenConeSet_smul_mem`, `NumberField.perronOpenCone_le_perronClosedCone`, `NumberField.domEval_pos_of_mem_perronClosedCone`, `NumberField.one_tmul_one_mem_perronClosedSlice`, `NumberField.perronOpenConeSet_isOpen`, `NumberField.perronClosedSlice_isCompact`, `NumberField.domEval_perronEigenvector`, `NumberField.conjEval_perronEigenvector_ne`, `NumberField.perronEigenvector_mem_perronSlice`, `NumberField.perronEigenvector_mem_perronOpenConeSet`, `NumberField.mul_gen_perronEigenvector`, `NumberField.eq_perronEigenvector`, `NumberField.norm_algHom_gen_lt`, `NumberField.mul_gen_mem_perronOpenConeSet_of_mem_perronClosedCone`.
- Working in invariant conjugate coordinates `(domEval, conjEval)` handles all degrees `d ≥ 1` uniformly without assuming real eigenvectors or polyhedral cross-sections for `perronOpenCone`.

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Lind 1984](https://doi.org/10.1017/s0143385700002443), *The entropies of topological Markov shifts and a related class of algebraic integers*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### General Greedy Base-`β` Expansions and Eventual Tail Periodicity

`PaperLib.NumberTheory.AlgebraicIntegers.PisotExpansion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/PisotExpansion/Basic.lean) · 58 public theorems · 11 definitions · 620 lines

Flags: 5 formalization caveats

This module develops the general greedy base-`β` expansion on `ℝ` (`β > 1`) together with eventual sequence periodicity, minimal tail period, and cyclic-shift invariance under tail agreement and tail shifts.

**Main declarations**

- `PisotExpansion.greedyStep`, `PisotExpansion.greedyDigitStep`, `PisotExpansion.greedyStartExp`, `PisotExpansion.greedyRemAt`, `PisotExpansion.greedyDigitAt`: one-step greedy map and indexed remainder and digit streams for base-`β` expansions.
- `PisotExpansion.greedyRemAt_sub_sum_range`, `PisotExpansion.hasSum_greedyRemAt`, `PisotExpansion.greedyExpansion_partial_eq`, `PisotExpansion.hasSum_greedyExpansion`: exact finite-prefix remainder decompositions and infinite-series convergence to `α > 0`.
- `PisotExpansion.IsEventuallyPeriodic`, `PisotExpansion.HasTailPeriod`, `PisotExpansion.minimalTailPeriod`, `PisotExpansion.minimalTailStart`, `PisotExpansion.minimalBasePeriod`, `PisotExpansion.periodSeq`: eventual periodicity, canonical minimal positive tail period, and periodic tail sequence with shift and agreement invariance.

**Sources**: [Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992](https://doi.org/10.1007/978-3-0348-8632-1), *Pisot and Salem Numbers*; [Parry 1960](https://doi.org/10.1007/bf02020954), *On the beta-expansions of real numbers*; [Schmidt 1980](https://doi.org/10.1112/blms/12.4.269), *On Periodic Expansions of Pisot Numbers and Salem Numbers*


### Greedy Expansions for Quadratic Pisot Units `ε^2 = m * ε - 1`

`PaperLib.NumberTheory.AlgebraicIntegers.PisotExpansion.QuadraticUnit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/PisotExpansion/QuadraticUnit.lean) · 32 public theorems · 0 definitions · 982 lines

This module specializes the greedy base-`β` expansion framework from `PaperLib.NumberTheory.AlgebraicIntegers.PisotExpansion.Basic` to quadratic Pisot units `ε > 1` satisfying `ε ^ 2 = m * ε - 1` (`m : ℤ`, `3 ≤ m`), establishing:

1. **Unit bounds and Pisot property**: `(m - 1 : ℝ) < ε < m`, `⌈ε⌉ = m`, `⌊ε⌋ = m - 1`, irrationality, and `TauCeti.IsPisot ε` (`PisotExpansion.isPisot_of_sq_eq_mul_sub_one`).
2. **Finite expansions and Galois-conjugate stabilization**: membership of finite base-`ε` expansions in `Algebra.adjoin ℤ ({ε} : Set ℝ)`, uniqueness from conjugate bounds (`eq_zero_of_abs_lt_one_of_conj_abs_lt`), and the remainder-stabilization dichotomy and theorem for `ℤ[ε]`-congruent positive reals.
3. **Lattice eventual periodicity and period integrality**: eventual periodicity and positivity of `minimalBasePeriod ε α` for lattice elements `((a : ℝ) + b * ε) / p`, together with `ε ^ P * α - α ∈ Algebra.adjoin ℤ ({ε} : Set ℝ)` for any tail period `P`.
4. **Concrete witnesses and sharpness**: `ε = 2 + Real.sqrt 3` (`m = 4`), the leading digits `0, 0, 1, 3` of `1 / 7`, failure of `1 < ε` at `m = 2`, and sharpness of the non-`ℤ[ε]` hypothesis.

**Main declarations**

- `PisotExpansion.add_inv_eq_trace`, `PisotExpansion.lt_trace`, `PisotExpansion.trace_sub_one_lt`, `PisotExpansion.ceil_eq_trace`, `PisotExpansion.floor_eq_trace_sub_one`, `PisotExpansion.isPisot_of_sq_eq_mul_sub_one`: bounds, rounding, and Pisot property.
- `PisotExpansion.mem_adjoin_int_of_finite_base_expansion`, `PisotExpansion.eq_zero_of_abs_lt_one_of_conj_abs_lt`, `PisotExpansion.greedyRemAt_eventually_eq_or_zero_tail_of_sub_mem_adjoin`, `PisotExpansion.greedyRemAt_eventually_eq_of_sub_mem_adjoin`: `ℤ[ε]` membership and Galois conjugate stabilization.
- `PisotExpansion.eventuallyPeriodic_greedyDigits_of_lattice`, `PisotExpansion.pow_mul_sub_mem_adjoin_of_tail_period`: eventual periodicity on `(1 / p) ℤ[ε]` and `ε ^ P * α - α ∈ ℤ[ε]`.
- `PisotExpansion.ceil_twoAddSqrtThree`, `PisotExpansion.floor_twoAddSqrtThree`, `PisotExpansion.greedyDigits_twoAddSqrtThree_one_div_seven`, `PisotExpansion.not_one_lt_of_sq_eq_two_mul_sub_one`: concrete witnesses and sharpness.

**Sources**: [Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992](https://doi.org/10.1007/978-3-0348-8632-1), *Pisot and Salem Numbers*; [Schmidt 1980](https://doi.org/10.1112/blms/12.4.269), *On Periodic Expansions of Pisot Numbers and Salem Numbers*; [Akiyama 1998](https://doi.org/10.1515/9783110809794.9), *Pisot numbers and greedy algorithm*; [Parry 1960](https://doi.org/10.1007/bf02020954), *On the beta-expansions of real numbers*


### Galois Conjugates of Polynomial Evaluations and Pisot Numbers in Real Number Fields

`PaperLib.NumberTheory.AlgebraicIntegers.PisotField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/PisotField.lean) · 15 public theorems · 0 definitions · 522 lines

This module develops two foundational results in the algebraic theory of Pisot numbers and real algebraic number fields:

1. **Galois conjugates of polynomial evaluations**: For any algebraic element `δ` over a field `F` and any polynomial `G : F[X]`, `(minpoly F (aeval δ G)).natDegree ≤ (minpoly F δ).natDegree`, the conjugate root set `(minpoly F (aeval δ G)).rootSet Ω` in an algebraically closed extension `Ω` equals the image `(fun z ↦ aeval z G) '' (minpoly F δ).rootSet Ω`, and in characteristic zero equality of degrees holds if and only if `z ↦ aeval z G` is injective on `(minpoly F δ).rootSet Ω`.
2. **Salem's full-degree Pisot theorem and multiplicative closure** (R. Salem, *Algebraic Numbers and Fourier Analysis*, Heath, 1963, Ch. I, Theorem 2): Every real-embedded number field `(K, ι : K →+* ℝ)` contains a Pisot number `ι α` of full algebraic degree `Module.finrank ℚ K`; full-degree Pisot numbers in `(K, ι)` are closed under multiplication (preserving full degree); every positive integer power `θ ^ k` (`1 ≤ k`) of a Pisot number `θ` is a Pisot number of the same degree as `θ`; and the equal-degree hypothesis in multiplicative closure is sharp, witnessed by `2` and `Real.goldenRatio` in `ℚ⟮Real.goldenRatio⟯`.

**Main declarations**

- `NumberField.minpoly_dvd_comp_aeval`, `NumberField.natDegree_minpoly_aeval_le`, `NumberField.rootSet_minpoly_aeval`, `NumberField.injOn_aeval_rootSet_minpoly_iff_natDegree_eq`, `NumberField.injOn_aeval_rootSet_minpoly_of_natDegree_eq`: degree inequality, complex/algebraic- closure root-set image formula, and injectivity criterion for polynomial evaluations `aeval δ G`.
- `NumberField.isPisot_and_natDegree_eq_finrank_iff`: complex-embedding characterization of full-degree Pisot elements in a real-embedded number field `(K, ι)`.
- `NumberField.exists_isPisot_of_ringHom_real`, `NumberField.exists_isPisot_mem_intermediateField`: Salem's existence theorem for full-degree Pisot numbers in real number fields.
- `NumberField.isPisot_mul_of_natDegree_eq`, `NumberField.isPisot_mul_of_mem_intermediateField`, `NumberField.isPisot_pow_of_pos`: multiplicative closure of full-degree Pisot numbers and degree-preserving positive-power stability.
- `NumberField.minpoly_int_goldenRatio`, `NumberField.natDegree_minpoly_rat_goldenRatio`, `NumberField.not_isPisot_two_mul_goldenRatio`, `NumberField.pisot_mul_degree_sharpness_goldenRatio`: concrete sharpness witness showing that the product `2 * Real.goldenRatio` of unequal-degree Pisot numbers in `ℚ⟮Real.goldenRatio⟯` is not a Pisot number.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992](https://doi.org/10.1007/978-3-0348-8632-1), *Pisot and Salem Numbers*; [Salem 1945](https://doi.org/10.1215/s0012-7094-45-01213-0), *Power series with integral coefficients*


### Bounded Matrix Orbits, Milne's Galois Subspace Descent, and Primitive Pisot Matrices

`PaperLib.NumberTheory.AlgebraicIntegers.PisotMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/PisotMatrix.lean) · 64 public theorems · 10 definitions · 734 lines

This module develops three foundational matrix-theoretic and Galois-theoretic components complementing `PaperLib.NumberTheory.AlgebraicIntegers.PisotSalem`:

1. **Bounded Rational Matrix Orbits**: the predicate `Matrix.IsBoundedRatOrbit` for rational row vectors `u : A → ℚ` under powers of an integer matrix `M : Matrix A A ℤ`, together with positive witnesses (identity and `2 × 2` swap matrices) and the unbounded `2 • 1` witness via Archimedean power growth.
2. **Milne's Galois Subspace Descent**: coordinatewise scalar extension `Matrix.scalarExtendVec`, coordinatewise Galois action `Matrix.galoisActVec`, Galois-invariant subspaces `Matrix.IsGaloisInvariantSubspace`, the `k`-rational intersection `Matrix.rationalSubspace`, and Milne's spanning and equal-dimension descent theorems over any Galois field extension `K / k` and finite index type `A`.
3. **Strictly Positive, Primitive, and Pisot Matrices**: entrywise strict positivity `Matrix.IsStrictlyPositive`, transposition and strictly monotone ring-homomorphism invariance of `Matrix.IsPrimitive`, the `2 × 2` integer Fibonacci matrix `Matrix.fibonacciMatrix`, uniqueness of Pisot eigenvalues (`Matrix.IsPisotEigenvalue.unique`), and the spectral bridge showing that every Pisot eigenvalue is a `TauCeti.IsPisot` number and hence a `Real.IsPerron` number.

**Main declarations**

- `Matrix.IsBoundedRatOrbit`, `Matrix.isBoundedRatOrbit_iff`: boundedness of rational row-vector orbits under powers of `M : Matrix A A ℤ`.
- `Matrix.scalarExtendVec`, `Matrix.galoisActVec`, `Matrix.IsGaloisInvariantSubspace`, `Matrix.rationalSubspace`, `Matrix.span_scalarExtendVec_rationalSubspace_eq`, `Matrix.finiteDimensional_rationalSubspace`, `Matrix.finrank_rationalSubspace_eq`: Milne's Galois subspace descent on `A → K`.
- `Matrix.IsStrictlyPositive`, `Matrix.IsPrimitive.transpose`, `Matrix.isPrimitive_transpose_iff`, `Matrix.isPrimitive_map_iff`, `Matrix.isPrimitive_map_intCast_iff`, `Matrix.isPrimitive_map_natCast_iff_exists_isStrictlyPositive`: entrywise strict positivity and functoriality of matrix primitivity.
- `Matrix.fibonacciMatrix`, `Matrix.isPrimitive_fibonacciMatrix`, `Matrix.IsPisotEigenvalue`, `Matrix.IsPisotMatrix`, `Matrix.IsPisotEigenvalue.unique`, `Matrix.IsPisotEigenvalue.isPisot`, `Matrix.IsPisotEigenvalue.isPerron`, `Matrix.isPisotEigenvalue_fibonacciMatrix`, `Matrix.isPisotMatrix_fibonacciMatrix`: spectral theory and witnesses for Pisot matrices.

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992](https://doi.org/10.1007/978-3-0348-8632-1), *Pisot and Salem Numbers*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lind 1984](https://doi.org/10.1017/s0143385700002443), *The entropies of topological Markov shifts and a related class of algebraic integers*


### Perron, Pisot, and Salem Numbers and Kronecker's Root-of-Unity Theorem

`PaperLib.NumberTheory.AlgebraicIntegers.PisotSalem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/PisotSalem.lean) · 101 public theorems · 13 definitions · 895 lines

This module develops the Galois-conjugate hierarchy of Perron, Pisot, and Salem numbers via the complex root set `(minpoly ℚ β).rootSet ℂ` on top of `TauCeti.IsPisot` and `TauCeti.house`, builds explicit quadratic Pisot/Perron and quartic Salem algebraic integer witnesses, proves reciprocal divisibility and the sharp degree lower bound `4 ≤ natDegree` for Salem numbers, and establishes Kronecker's root-of-unity theorem together with its `TauCeti.house` and bounded-power-orbit characterizations.

**Main declarations**

- `Real.HasConjugatesLtSelf`, `Real.HasConjugatesLtOne`, `Real.HasConjugatesLeOne`: Galois-conjugate modulus bounds `< β`, `< 1`, and `≤ 1` on `(minpoly ℚ β).rootSet ℂ` for algebraic integers `β : ℝ`.
- `Real.IsPerron`: Perron numbers `β > 1` strictly dominating all other complex Galois conjugates.
- `Real.IsSalem`: Salem numbers `β > 1` with all other complex Galois conjugates in the closed unit disk and at least one conjugate on the unit circle.
- `TauCeti.isPisot_iff_hasConjugatesLtOne`, `TauCeti.isPisot_iff_rootSet_minpoly_rat`, `TauCeti.IsPisot.isPerron`, `TauCeti.IsPisot.not_isSalem`: bridges between `TauCeti.IsPisot`, `Real.HasConjugatesLtOne`, `Real.IsPerron`, and `Real.IsSalem`.
- `salemQuarticPoly`, `salemBeta1`, `Real.isSalem_salemBeta1`: explicit degree-`4` Salem number arising as the dominant real root of `X ^ 4 - 4 * X ^ 3 + 4 * X ^ 2 - 4 * X + 1`.
- `Real.IsSalem.minpoly_rat_dvd_reverse`, `Real.IsSalem.inv_mem_rootSet_minpoly`, `Real.IsSalem.four_le_natDegree_minpoly`, `Real.IsSalem.four_le_natDegree_minpoly_int`: reciprocal symmetry and degree lower bound `≥ 4` for Salem numbers.
- `IsIntegral.forall_mem_rootSet_minpoly_norm_le_one_iff`, `IsIntegral.forall_mem_rootSet_minpoly_norm_eq_one_iff`, `IsIntegral.house_le_one_iff`, `IsIntegral.tfae_forall_mem_rootSet_minpoly_norm_le_one`: Kronecker's root-of-unity theorem, its `TauCeti.house ≤ 1` formulation, and its 4-way equivalence with bounded conjugate power orbits.

**Sources**: [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992](https://doi.org/10.1007/978-3-0348-8632-1), *Pisot and Salem Numbers*; [Salem 1945](https://doi.org/10.1215/s0012-7094-45-01213-0), *Power series with integral coefficients*; [Lind 1984](https://doi.org/10.1017/s0143385700002443), *The entropies of topological Markov shifts and a related class of algebraic integers*


### Real Algebraic Units, Pisot Units, and Salem Units

`PaperLib.NumberTheory.AlgebraicIntegers.PisotSalemUnits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/PisotSalemUnits.lean) · 29 public theorems · 3 definitions · 242 lines

This module defines real algebraic units (`Real.IsAlgebraicUnit`), Pisot units (`Real.IsPisotUnit`), and Salem units (`Real.IsSalemUnit`) on top of `TauCeti.IsPisot` and `Real.IsSalem`, establishes their unit-group characterization in `integralClosure ℤ ℝ`, their integer minimal-polynomial constant-term criterion `IsUnit ((minpoly ℤ x).coeff 0)`, membership of inverses and integer powers in `Algebra.adjoin ℤ {x}`, and explicit quadratic/quartic witnesses (`1 + Real.sqrt 2`, `2`, `0`, and `salemBeta1`).

**Main declarations**

- `Real.IsAlgebraicUnit`, `Real.isAlgebraicUnit_def`, `Real.isAlgebraicUnit_iff`, `Real.IsAlgebraicUnit.inv`, `Real.isAlgebraicUnit_iff_mem_units_integralClosure`, `Real.isAlgebraicUnit_iff_isUnit_minpoly_coeff_zero`.
- `Real.mem_adjoin_int_inv_of_isAlgebraicUnit`, `Real.mem_adjoin_int_zpow_of_isAlgebraicUnit`.
- `Real.IsPisotUnit`, `Real.isPisotUnit_def`, `Real.isPisotUnit_iff`, `Real.isPisotUnit_one_add_sqrt_two`, `Real.not_isPisotUnit_two`.
- `Real.IsSalemUnit`, `Real.isSalemUnit_def`, `Real.isSalemUnit_iff`, `Real.isSalemUnit_salemBeta1`, `Real.IsPisotUnit.not_isSalemUnit`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992](https://doi.org/10.1007/978-3-0348-8632-1), *Pisot and Salem Numbers*; [Salem 1945](https://doi.org/10.1215/s0012-7094-45-01213-0), *Power series with integral coefficients*


### Dickson Trace Polynomials, Girard–Newton Power Sums, and Linear Power-Sum Pairings

`PaperLib.NumberTheory.AlgebraicIntegers.PowerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/PowerSum.lean) · 64 public theorems · 6 definitions · 750 lines

This module develops the algebraic infrastructure underlying $q$-scaled Chebyshev (first-kind Dickson) trace polynomials and formal Girard–Newton power-sum evaluations:

1. **First-kind Dickson trace polynomials (`Polynomial.dickson 1 q r`)**: explicit quadratic and cubic expansions, algebra evaluation identities $D_r(u + v, q) = u^r + v^r$ for $u v = q$ and $D_r(z + q / z, q) = z^r + (q / z)^r$, computable coefficient recursion `Polynomial.dicksonOneCoeff`, exact degree, monicity, and parity vanishing.
2. **Formal univariate Girard–Newton power sums (`Polynomial.newtonPowerSum`)**: computable univariate power-sum recursion $S_k(g, h) \in R$ at formal genus $g$, bridged directly to Layer 2 `TauCeti.newtonMvPolynomial` via `Polynomial.newtonPowerSum_eq_aeval_newtonMvPolynomial`, compatibility with ring homomorphisms, and root-power sum identities over integral domains and splitting fields.
3. **Linear power-sum pairings (`Polynomial.powerSumSeqEval` and `Polynomial.powerSumEval`)**: $R$-linear pairings evaluating polynomials along arbitrary sequences $S : \mathbb{N} \to R$ and along `Polynomial.newtonPowerSum`, together with root-sum evaluation formulas.

**Main declarations**

- `Polynomial.dickson_one_two`, `Polynomial.dickson_one_three`, `Polynomial.aeval_dickson_one_of_mul_eq`, `Polynomial.aeval_dickson_one_add_div`: low-degree formulas and Joukowsky–Dickson evaluation identities for `Polynomial.dickson 1 q r`.
- `Polynomial.dicksonOneCoeff`, `Polynomial.coeff_dickson_one`, `Polynomial.dicksonOneCoeff_eq_zero_of_lt`, `Polynomial.dicksonOneCoeff_self`, `Polynomial.natDegree_dickson_one`, `Polynomial.monic_dickson_one`, `Polynomial.dicksonOneCoeff_eq_zero_of_odd_add`: computable coefficient recursion, degree, monicity, and parity vanishing for first-kind Dickson polynomials.
- `Polynomial.newtonPowerSum`, `Polynomial.newtonPowerSum_eq_aeval_newtonMvPolynomial`, `Polynomial.newtonPowerSum_eq_sum_roots`, `Polynomial.cast_newtonPowerSum_eq_sum_roots_map`: computable formal Girard–Newton power sums, multivariate Newton polynomial bridge, and root-sum realizations.
- `Polynomial.powerSumSeqEval`, `Polynomial.powerSumSeqEvalLinearMap`, `Polynomial.powerSumEval`, `Polynomial.powerSumEvalLinearMap`, `Polynomial.cast_powerSumEval_eq_sum_roots_aeval`: linear polynomial pairings against sequences and formal Newton power sums.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Computable Sturm Certification and Coefficient Bounds for Real Weil Polynomials

`PaperLib.NumberTheory.AlgebraicIntegers.RealSturm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/RealSturm.lean) · 38 public theorems · 26 definitions · 1,038 lines

Flags: 1 formalization caveat

Computable `List ℚ` / `List ℤ` polynomial and Sturm-sequence engine linked to `Polynomial` and `TauCeti.Sturm`, giving kernel-decidable certification of real-rootedness and `Polynomial.IsRealWeilPolynomial`, coefficient/Frobenius-trace bounds, and list trace evaluators.

**Main declarations**

- `Polynomial.ratListToPoly`, `Polynomial.intListToPoly`, `Polynomial.polyTrim`, `Polynomial.polyAdd`, `Polynomial.polyNeg`, `Polynomial.polySub`, `Polynomial.polyMul`, `Polynomial.polyDeriv`, `Polynomial.polyDivMod`, `Polynomial.polyGcd`, `Polynomial.polySturmSeq`, `Polynomial.polySignVarTop`, `Polynomial.polySignVarBot`, `Polynomial.polyDerivSignRight`, `Polynomial.polySignVarRight`: computable `List ℚ` engine.
- `Polynomial.allRootsRealBool`, `Polynomial.allRootsRealBool_eq_true_iff`, `Polynomial.evenSquarePoly`, `Polynomial.isRealWeilBool`, `Polynomial.isRealWeilBool_eq_true_iff`: exact decidable real-splitting and real-Weil tests.
- `Polynomial.newtonPowerSum_two_le_of_isRealWeilPolynomial`, `Polynomial.sq_coeff_sub_one_le_of_isRealWeilPolynomial`, `Polynomial.coeff_sub_two_bounds_of_isRealWeilPolynomial`, `Polynomial.sq_coeff_le_of_isRealWeilPolynomial`, `Polynomial.sq_realWeilFrobTrace_le_of_isRealWeilPolynomial`: coefficient and trace bounds.
- `Polynomial.realWeilFrobTraceList`, `Polynomial.realWeilPointCountList`, `Polynomial.realWeilFrobTraceList_eq`, `Polynomial.realWeilPointCountList_eq`: list evaluators.
- `Polynomial.isRealWeilPolynomial_intListToPoly_neg_two_one`, `Polynomial.not_isRealWeilPolynomial_intListToPoly_one_zero_one`, `Polynomial.not_isRealWeilPolynomial_intListToPoly_neg_three_one`: `decide` witnesses.

**Sources**: [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Tate 1966](https://doi.org/10.1007/bf01404549), *Endomorphisms of abelian varieties over finite fields*


### Real Weil Polynomials, Zeta Reversal, and the Joukowsky--Weil Lift

`PaperLib.NumberTheory.AlgebraicIntegers.RealWeil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/RealWeil.lean) · 66 public theorems · 4 definitions · 951 lines

This module develops the algebraic theory of zeta-numerator reversals $f(T) = T^{2g} P(1/T)$ realized via `Polynomial.reflect (2 * g) P`, the degree-$2g$ Joukowsky--Weil lift $\Lambda_{q, g}(h)(T) = \sum_{k=0}^g h_k (T^2 + q)^k T^{g - k}$ (`Polynomial.weilLiftPoly`), its recursive unitriangular Chebyshev coefficient descent inverse $\Delta_{q, g}$ (`Polynomial.realWeilDescentPoly`), and real $q$-Weil polynomials $h \in \mathbb{Z}[X]$ (`Polynomial.IsRealWeilPolynomial`) with real roots in $[-2\sqrt{q}, 2\sqrt{q}]$.

**Main declarations**

- `Polynomial.isWeilPolynomial_reflect_two_mul_iff`: equivalence between zeta-function numerators $P(T) \in \mathbb{Z}[T]$ ($\deg(P) \le 2g$) via `P.reflect (2 * g)` and `IsWeilPolynomial`.
- `Polynomial.weilLiftPoly`, `Polynomial.realWeilDescentStep`, `Polynomial.realWeilDescentPoly`: Joukowsky--Weil lift $T^g h(T + q/T)$ and recursive descent inverse on $q$-reciprocal polynomials.
- `Polynomial.dvd_iff_weilLiftPoly_dvd`: divisibility preservation and reflection under `Polynomial.weilLiftPoly` on monic integer polynomials.
- `Polynomial.IsRealWeilPolynomial`, `Polynomial.isRealWeilPolynomial_iff_mem_Icc`, `Polynomial.isRealWeilPolynomial_iff_splits_real`: real $q$-Weil predicate and characterizations.
- `Polynomial.mul_isRealWeilPolynomial_iff`, `Polynomial.IsRealWeilPolynomial.of_dvd`: product, power, and monic-factor closure of real $q$-Weil polynomials, plus positive/negative witnesses.

**Sources**: [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Tate 1966](https://doi.org/10.1007/bf01404549), *Endomorphisms of abelian varieties over finite fields*; [Honda 1968](https://doi.org/10.2969/jmsj/02010083), *Isogeny classes of abelian varieties over finite fields*


### Shifted Joukowsky Correspondence for Salem Numbers

`PaperLib.NumberTheory.AlgebraicIntegers.SalemCorrespondence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/SalemCorrespondence.lean) · 34 public theorems · 2 definitions · 1,040 lines

This module establishes the shifted Joukowsky lift (`Polynomial.shiftedReciprocalLift`) and trace descent (`Polynomial.shiftedReciprocalTrace`) under `z = x + x⁻¹ + 2`, the trace shift formulas, the forward characterization of minimal polynomials of Salem numbers (`Real.IsSalem`, building on integer minimal polynomial reciprocity and evenness from `SalemTrace`), and the converse automatic-irreducibility, Salem-property, uniqueness, and root-enclosure theorems.

**Public declarations** (extracted from source; the module docstring lists none)

`shiftedReciprocalLift`, `shiftedReciprocalLift_def`, `shiftedReciprocalLift_apply`, `shiftedReciprocalTrace`, `shiftedReciprocalTrace_def`, `shiftedReciprocalTrace_apply`, `shiftedReciprocalLift_map`, `shiftedReciprocalTrace_map`, `natDegree_shiftedReciprocalLift_le`, `natDegree_shiftedReciprocalLift`, `monic_shiftedReciprocalLift`, `isSelfReciprocal_shiftedReciprocalLift`, `natDegree_shiftedReciprocalTrace_le`, `natDegree_shiftedReciprocalTrace`, `monic_shiftedReciprocalTrace`, `shiftedReciprocalTrace_shiftedReciprocalLift`, `shiftedReciprocalLift_shiftedReciprocalTrace`, `shiftedReciprocalLift_mul`, `eval_shiftedReciprocalLift_of_mul_eq_one`, `eval_shiftedReciprocalLift`, `isRoot_shiftedReciprocalLift_iff`, `isRoot_iff_exists_isRoot_shiftedReciprocalLift`, `coeff_two_mul_sub_one_shiftedReciprocalLift`, `coeff_sub_one_shiftedReciprocalTrace`, `newtonPowerSum_one_shiftedReciprocalLift`, `newtonPowerSum_one_shiftedReciprocalTrace`, `IsSalem.isSelfReciprocal_minpoly`, `IsSalem.even_natDegree_minpoly`, `IsSalem.shiftedReciprocalTrace_props`, `irreducible_shiftedReciprocalLift_of_one_root_gt_four`, `existsUnique_root_gt_four_of_countP`, `irreducible_shiftedReciprocalLift_of_countP`, `IsSalem.eq_of_one_lt_of_aeval_eq_zero`, `IsSalem.mem_Ioo_of_eval_neg_pos`, `isSalem_of_irreducible_shiftedReciprocal`, `isSalem_of_irreducible_shiftedReciprocal_of_countP`

**Sources**: [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992](https://doi.org/10.1007/978-3-0348-8632-1), *Pisot and Salem Numbers*; [Salem 1945](https://doi.org/10.1215/s0012-7094-45-01213-0), *Power series with integral coefficients*


### Algebraic Units, Salem Norms, and Salem Trace Polynomials

`PaperLib.NumberTheory.AlgebraicIntegers.SalemTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/SalemTrace.lean) · 71 public theorems · 3 definitions · 1,448 lines

Flags: 1 formalization caveat

This module develops algebraic units in number fields, norm and resultant criteria for powers of Salem numbers, and the bidirectional Joukowsky trace correspondence between Salem numbers and real-split Salem trace polynomials.

**Main declarations**

- `IsAlgebraicUnit`: predicate `∃ hx : IsIntegral ℤ x, IsUnit (⟨x, hx⟩ : integralClosure ℤ K)` with `isAlgebraicUnit_iff`, closure lemmas, `IsAlgebraicUnit.pow_sub_one_of_dvd`, minimal polynomial / norm characterizations (`isAlgebraicUnit_iff_isUnit_coeff_zero_minpoly`, `IsIntegral.norm_rat_adjoin_eq`, `isAlgebraicUnit_iff_norm_rat_adjoin`, `IsIntegral.norm_rat_adjoin_sub_one_eq_eval_one`, `IsIntegral.norm_rat_adjoin_add_one_eq_eval_neg_one`), `Ring.isExceptionalUnit_integralClosure_iff`, and `isAlgebraicUnit_salemBeta1` / `not_isAlgebraicUnit_two_real`.
- `Real.IsSalem.isSelfReciprocal_minpoly_int`, `Real.IsSalem.even_natDegree_minpoly_int`, `Real.IsSalem.isAlgebraicUnit`, `Real.IsSalem.pow`, `Real.IsSalem.norm_pow_sub_one_neg`, `Real.IsSalem.norm_pow_add_one_pos`, `Real.IsSalem.isAlgebraicUnit_pow_sub_one_iff_norm`, `Real.IsSalem.isAlgebraicUnit_pow_add_one_iff_norm`, `Real.IsSalem.norm_pow_sub_one_eq_resultant`: self-reciprocity, even degree, unit closure under powers, and norm/resultant unit criteria.
- `Real.salemTracePoly`, `Real.IsSalemTrace`, `Real.IsSalem.isSalemTrace_add_inv`, `Real.IsSalemTrace.isSalem_quadRoot`, `Real.existsUnique_isSalem_of_tracePoly`, `Polynomial.splits_real_and_separable_of_card_roots`: trace polynomials and bidirectional Salem–trace correspondence.

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992](https://doi.org/10.1007/978-3-0348-8632-1), *Pisot and Salem Numbers*; [Salem 1945](https://doi.org/10.1215/s0012-7094-45-01213-0), *Power series with integral coefficients*


### Totally Positive Polynomials, Sign-Alternation Separation, and Smyth–Flammang Bounds

`PaperLib.NumberTheory.AlgebraicIntegers.TotallyPositive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/TotallyPositive.lean) · 49 public theorems · 6 definitions · 1,273 lines

This module develops reusable theory for totally positive real and integer polynomials under standard Lean axioms:

1. **Totally positive real polynomials (`Polynomial.IsTotallyPositive`)**: characterization via real splitting and root positivity, complex-root equivalence (`Polynomial.isTotallyPositive_iff_complex`), closure under multiplication, powers, and monic positive-degree divisors, linear characterizations, and positive/negative witnesses.
2. **Sign-alternation root separation**: intermediate-value root bracketing on strictly increasing nodes (`Polynomial.splits_and_root_mem_Ioo_of_alternatingSigns`), splitting at $4$ (`Polynomial.isTotallyPositive_and_root_split_at_four_of_alternatingSigns`), and a computable homogenized integer evaluator and `Bool` verifier (`Polynomial.evalHomogZ`, `Polynomial.alternatingSignsBool`) with soundness theorems (`Polynomial.roots_of_alternatingSignsBool`, `Polynomial.roots_split_at_four_of_alternatingSignsBool`) compatible with `decide`.
3. **Smyth–Flammang auxiliary-function resultant inequality and root bounds (`Polynomial.auxLogFun`)**: nonvanishing at irreducible roots, resultant positivity `1 ≤ |(P.resultant Q : ℝ)|`, trace-sum inequality (`Polynomial.sum_auxLogFun_le_trace`), general root upper bound (`Polynomial.auxLogFun_root_upper_bound`), unconditional two-polynomial lower bound (`Polynomial.smythTwoPoly_lower_bound`, `Polynomial.auxLogFun_twoPoly_root_upper_bound`), and the conditional auxiliary-function hypothesis `Polynomial.FlammangAuxFunctionHypothesis` (after V. Flammang, Note, 2016, `hal-01346165`) with non-vacuity witness and root bound.

**Main declarations**

- `Polynomial.IsTotallyPositive`, `Polynomial.isTotallyPositive_def`, `Polynomial.isTotallyPositive_iff`, `Polynomial.isTotallyPositive_iff_complex`, `Polynomial.IsTotallyPositive.mul`, `Polynomial.IsTotallyPositive.of_dvd`, `Polynomial.isTotallyPositive_X_sub_C_iff`.
- `Polynomial.splits_and_root_mem_Ioo_of_alternatingSigns`, `Polynomial.isTotallyPositive_and_root_split_at_four_of_alternatingSigns`.
- `Polynomial.evalHomogZ`, `Polynomial.alternatingSignsBool`, `Polynomial.splits_and_roots_of_alternatingSignsBool`, `Polynomial.roots_of_alternatingSignsBool`, `Polynomial.roots_split_at_four_of_alternatingSignsBool`.
- `Polynomial.auxLogFun`, `Polynomial.auxLogFun_def`, `Polynomial.auxLogFun_apply`, `Polynomial.aeval_ne_zero_of_irreducible_of_natDegree_lt`, `Polynomial.one_le_abs_resultant_of_irreducible_of_natDegree_lt`, `Polynomial.sum_auxLogFun_le_trace`, `Polynomial.auxLogFun_root_upper_bound`, `Polynomial.smythTwoPoly_lower_bound`, `Polynomial.auxLogFun_twoPoly_root_upper_bound`, `Polynomial.FlammangAuxFunctionHypothesis`, `Polynomial.flammangAuxFunctionHypothesis_iff`, `Polynomial.flammangAuxFunctionHypothesis_twoPoly`, `Polynomial.isTotallyPositive_roots_lt_of_flammang`.

**Sources**: [Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992](https://doi.org/10.1007/978-3-0348-8632-1), *Pisot and Salem Numbers*; [Smyth 1984](https://doi.org/10.5802/aif.975), *Totally positive algebraic integers of small trace*; [Flammang 2008](https://doi.org/10.1090/s0025-5718-08-02120-0), *Trace of totally positive algebraic integers and integer transfinite diameter*; [Fekete 1923](https://doi.org/10.1007/bf01504345), *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*


### Totally Real Conjugate Intervals, Julia Robinson Numbers, and Degree-Bounded Composita

`PaperLib.NumberTheory.AlgebraicIntegers.TotallyRealInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/TotallyRealInterval.lean) · 33 public theorems · 4 definitions · 958 lines

This module develops three reusable components of algebraic number theory for totally real fields:

1. **Totally real conjugate intervals and Julia Robinson numbers**: given a subset `X` of a field `K`, `NumberField.totallyBetweenSet X t` collects the elements `x ∈ X` satisfying `0 < σ x < t` for every real embedding `σ : K →+* ℝ`, and `NumberField.jrNumber X : EReal` records the infimum of thresholds `t : ℝ` at which `totallyBetweenSet X t` is infinite (with `⊤` for `∞`). We prove monotonicity under set inclusion and field embeddings, attainment properties (`NumberField.IsJRNumberAttained`), and left-approximation by rational thresholds (`NumberField.exists_rat_pos_finite_and_le_ncard_totallyBetweenSet`).
2. **Kronecker's theorem on `[-2, 2]` and `(0, 4)`**: combining the Joukowsky--Weil lift (`Polynomial.weilLiftPoly`) with Kronecker's theorem on unit-disk polynomials (`PaperLib.Polynomial.IsKronecker`), we show that every totally real algebraic integer with all real conjugates in `[-2, 2]` maps under every complex embedding to `ζ + ζ⁻¹` for a primitive root of unity `ζ`, deduce the shifted `(0, 4)` characterization with full Galois-conjugate cosines `2 + 2 * Real.cos (2 * Real.pi * j / n)`, prove finiteness of `totallyBetweenSet X t` for all `t < 4`, establish the universal lower bound `4 ≤ jrNumber X`, prove attainment `jrNumber = 4` whenever infinitely many cyclotomic traces occur, and provide concrete witnesses for `ℚ` (`jrNumber = ⊤`, unattained) and `NumberField.maximalRealSubfield (AlgebraicClosure ℚ)` (`jrNumber = 4`, attained).
3. **Degree-bounded composita and totally real square roots**: we define `Subfield.compositumDegreeLe F d` as the supremum of all finite intermediate extensions of `F` of degree at most `d`, prove closure under square roots (`Subfield.mem_compositumDegreeLe_of_sq_mem`), and prove that every totally nonnegative element of a totally real subfield `K₀` of an algebraically closed field admits a totally real square root inside `K₀.compositumDegreeLe 2`.

**Main declarations**

- `NumberField.totallyBetweenSet`, `NumberField.jrNumber`, `NumberField.IsJRNumberAttained`: totally real conjugate interval sets, Julia Robinson number in `EReal`, and attainment predicate, with complete `_def`, `_iff`, `@[simp]`, monotonicity, and field-embedding APIs.
- `NumberField.exists_rat_pos_finite_and_le_ncard_totallyBetweenSet`: rational left-approximation giving arbitrarily many elements of `𝒪_{K₀}` below a rational threshold where `𝒪_K` remains finite.
- `IsIntegral.exists_isPrimitiveRoot_add_inv_of_forall_mem_Icc_neg_two_two`, `IsIntegral.exists_isPrimitiveRoot_add_inv_add_two_of_forall_mem_Ioo_zero_four`: Kronecker's theorem on totally real algebraic integers in `[-2, 2]` and `(0, 4)`.
- `NumberField.finite_totallyBetweenSet_of_lt_four`, `NumberField.four_le_jrNumber_of_subset_ringOfIntegers`, `NumberField.jrNumber_eq_four_and_attained_of_infinite_cyclotomic_cos`: finiteness below `4`, the universal lower bound `4 ≤ jrNumber`, and attainment at `4` from infinitely many cyclotomic cosines.
- `NumberField.jrNumber_ringOfIntegers_rat`, `NumberField.not_isJRNumberAttained_ringOfIntegers_rat`, `NumberField.jrNumber_maximalRealSubfield_algebraicClosure_eq_four`: witnesses for `jrNumber = ⊤` (unattained) on `ℚ` and `jrNumber = 4` (attained) on the maximal totally real algebraic field.
- `Subfield.compositumDegreeLe`, `Subfield.le_compositumDegreeLe`, `Subfield.compositumDegreeLe_mono`, `Subfield.intermediateField_le_compositumDegreeLe`, `Subfield.mem_compositumDegreeLe_of_sq_mem`, `Subfield.mem_maximalRealSubfield_compositumDegreeLe_two_of_totallyNonneg`, `Subfield.exists_sq_eq_in_maximalRealSubfield_compositumDegreeLe_two`: degree-bounded compositum `F^{(d)}` and totally real square roots inside `K₀^{(2)}`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Robinson 1964](https://doi.org/10.1007/bf01109909), *Conjugate algebraic integers in real point sets*; [Fekete 1923](https://doi.org/10.1007/bf01504345), *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*; [Lehmer 1933](https://doi.org/10.2307/2301023), *A Note on Trigonometric Algebraic Numbers*


### Lehmer's Trigonometric Integrality Theorem and Waring–Dickson Power-Sum Recurrences

`PaperLib.NumberTheory.AlgebraicIntegers.TrigonometricLehmer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/TrigonometricLehmer.lean) · 52 public theorems · 3 definitions · 744 lines

This module develops three interconnected prerequisites in algebraic number theory and symmetric polynomial recurrences on top of `Mathlib.NumberTheory.Niven` and `Mathlib.Analysis.SpecialFunctions.Trigonometric.Chebyshev.Basic`:

1. **Rescaled Chebyshev Monicity & Lehmer's Trigonometric Integrality**: rational multiples of `π` (`Real.IsRationalPiMultiple`), monicity and degree of the rescaled Vieta–Lucas Chebyshev polynomials `Polynomial.Chebyshev.C`, explicit Chebyshev-annihilation of `2 * Real.cos (r * π)`, and algebraic integrality over `ℤ` of `2 * Real.cos θ` and `2 * Real.sin θ` for every rational multiple `θ` of `π`.
2. **Prime-Power Square-Root Integrality Obstruction and Frobenius Angle Irrationality**: non-integrality over `ℤ` of `a / Real.sqrt (p ^ k)` whenever `p` is prime, `1 ≤ k`, and `¬ (p : ℤ) ∣ a`, and irrationality relative to `π` (`¬ Real.IsRationalPiMultiple β`) of any real angle `β` satisfying `Real.cos β = -a / (2 * Real.sqrt (p ^ k))` or `Real.cos β = -a / (2 * Real.sqrt (q ^ g))` for `q = p ^ r` (`1 ≤ r`, `1 ≤ g`).
3. **Waring–Dickson Symmetric Power-Sum Binomial Recurrence**: the binomial pairing expansion of `(x + y) ^ n` in terms of `(x * y) ^ i` and `symmetricPowerWeight`, the signed symmetric power-sum recurrence sequence `signedPowerSumSeq`, its root-power closed form `signedPowerSumSeq (-(x + y)) (x * y) n = -(x ^ n + y ^ n)` for `1 ≤ n`, and its unit and field specializations.

**Main declarations**

- `Polynomial.Chebyshev.monic_C_natCast`, `Polynomial.Chebyshev.degree_C_natCast`, `Polynomial.Chebyshev.natDegree_C_natCast`, `Polynomial.Chebyshev.monic_C_sub_C`: monicity and degree `n` of rescaled Chebyshev polynomials of the first kind over nontrivial commutative rings.
- `Real.IsRationalPiMultiple`, `Real.isRationalPiMultiple_iff`, `Real.aeval_two_mul_cos_rat_mul_pi_chebyshev_sub_two`, `Real.IsRationalPiMultiple.isIntegral_two_mul_cos`, `Real.IsRationalPiMultiple.isIntegral_two_mul_sin`: rational multiples of `π`, explicit monic Chebyshev annihilation of `2 * Real.cos (r * π)`, and Lehmer's trigonometric integrality theorem.
- `Real.not_isIntegral_intCast_div_sqrt_prime_pow`, `Real.not_isRationalPiMultiple_of_cos_eq_neg_div_two_mul_sqrt_prime_pow`, `Real.not_isRationalPiMultiple_of_cos_eq_neg_div_two_mul_sqrt_prime_pow_pow`, `Real.not_isRationalPiMultiple_arccos_neg_one_div_two_mul_sqrt_two`: prime-power square-root non-integrality and Archimedean Frobenius angle irrationality.
- `symmetricPowerWeight`, `add_pow_eq_add_pow_add_sum_symmetricPowerWeight`, `signedPowerSumSeq`, `signedPowerSumSeq_rec`, `signedPowerSumSeq_neg_add_mul`, `signedPowerSumSeq_neg_add_mul_units_inv`, `signedPowerSumSeq_neg_add_div`: the Waring–Dickson symmetric power-sum binomial recurrence and its root-power identities.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Lehmer 1933](https://doi.org/10.2307/2301023), *A Note on Trigonometric Algebraic Numbers*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*


### Weak Perron Numbers, Lind's Power Theorem, and the Even Lemma

`PaperLib.NumberTheory.AlgebraicIntegers.WeakPerron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/WeakPerron.lean) · 47 public theorems · 3 definitions · 961 lines

This module develops under standard Lean axioms the theory of weak Perron numbers (`Real.IsWeakPerron`) via the Galois-conjugate bound `Real.HasConjugatesLeSelf`, proves Lind's theorem characterizing positive weak Perron numbers as real algebraic integers with a Perron positive power, constructs explicit algebraic integer witnesses and sharpness counterexamples, and establishes the Even Lemma for rings of integers of number fields alongside the quadratic Perron counterexample `(3 + √17) / 2` for `n₀ = 0` and the non-maximality of `ℤ[1 + √5]`.

**Main declarations**

- `Real.HasConjugatesLeSelf`, `Real.hasConjugatesLeSelf_iff`, `Real.HasConjugatesLtSelf.hasConjugatesLeSelf`: algebraic integrality with all other complex Galois conjugates having modulus at most the number itself.
- `Real.IsWeakPerron`, `Real.isWeakPerron_def`, `Real.isWeakPerron_iff`, `Real.IsWeakPerron.norm_le_self_of_mem_rootSet`, `Real.IsPerron.isWeakPerron`, `TauCeti.IsPisot.isWeakPerron`, `Real.IsSalem.isWeakPerron`, `Real.isWeakPerron_intCast`, `Real.IsWeakPerron.pow`, `Real.isWeakPerron_pow_iff`, `Real.IsWeakPerron.eq_of_minpoly_eq`, `Real.IsWeakPerron.isWeakPerron_iff_eq_of_minpoly_eq`: weak Perron numbers, hierarchy inclusions, and invariance under positive powers and equal minimal polynomials.
- `Real.IsWeakPerron.exists_pow_isPerron`, `Real.isWeakPerron_of_pow_isPerron`, `Real.isWeakPerron_iff_exists_pow_isPerron`: Lind's theorem characterizing weak Perron numbers as positive real algebraic integers having a Perron positive power.
- `Real.isWeakPerron_sqrt_two`, `Real.not_isPerron_sqrt_two`, `Real.not_isWeakPerron_zero`, `Real.not_isWeakPerron_one`, `Real.not_isWeakPerron_neg_two`, `Real.isPerron_neg_two_sq`: genuine non-Perron weak Perron witness `√2` and sharpness of `1 < β` and `0 < β`.
- `NumberField.RingOfIntegers.finite_quotient_ideal_two`, `NumberField.RingOfIntegers.exists_pow_sub_pow_mem_two_mul`, `NumberField.RingOfIntegers.isIntegral_adjoinSimple_gen`, `NumberField.RingOfIntegers.exists_pow_sub_pow_mem_two_mul_adjoin`: finiteness of `𝓞 K ⧸ (2)` and the Even Lemma `α ^ n ≡ α ^ n₀ (mod 2 * 𝓞 K)` with `0 < n₀ < n`.
- `Real.evenCongruenceCounterexample`, `Real.evenCongruenceCounterexample_def`, `Real.isIntegral_evenCongruenceCounterexample`, `Real.minpoly_int_evenCongruenceCounterexample`, `Real.isPerron_evenCongruenceCounterexample`, `Real.not_exists_pow_sub_one_eq_two_mul_evenCongruenceCounterexample`: quadratic Perron counterexample `(3 + √17) / 2` showing `0 < n₀` cannot be relaxed to `n₀ = 0` in the Even Lemma.
- `Real.minpoly_int_one_add_sqrt_five`, `Real.isPerron_one_add_sqrt_five`, `Real.exists_isPerron_not_mem_adjoin_int`: Perron witness `1 + √5` whose monogenic ring `ℤ[1 + √5]` strictly misses the algebraic integer `(1 + √5) / 2` in `𝓞 ℚ⟮1 + √5⟯`.
- `\label{sec:weak-perron}`; Lind–Marcus, *An Introduction to Symbolic Dynamics and Coding*, 2nd ed., Cambridge Univ. Press, 2021, §11.1; Lind, *Ergodic Theory Dynam. Systems* 4 (1984, 283–300):
- `\label{def:weak-perron-number}`: `Real.HasConjugatesLeSelf`, `Real.hasConjugatesLeSelf_iff`, `Real.HasConjugatesLeSelf.isIntegral`, `Real.HasConjugatesLeSelf.norm_le_self`, `Real.HasConjugatesLtSelf.hasConjugatesLeSelf`, `Real.IsWeakPerron`, `Real.isWeakPerron_def`, `Real.isWeakPerron_iff`, `Real.IsWeakPerron.one_lt`, `Real.IsWeakPerron.pos`, `Real.IsWeakPerron.hasConjugatesLeSelf`, `Real.IsWeakPerron.isIntegral`, `Real.IsWeakPerron.norm_le_self`, `Real.IsWeakPerron.norm_le_self_of_mem_rootSet`.
- `\label{prop:weak-perron-properties}`: `Real.IsWeakPerron.house_eq_self`, `Real.isWeakPerron_iff_house_le`, `Real.IsPerron.isWeakPerron`, `TauCeti.IsPisot.isWeakPerron`, `Real.IsSalem.isWeakPerron`, `Real.isWeakPerron_intCast`, `Real.isWeakPerron_intCast_iff`, `Real.isWeakPerron_natCast_iff`, `Real.isWeakPerron_two`, `Real.IsWeakPerron.eq_of_minpoly_eq`, `Real.IsWeakPerron.isWeakPerron_iff_eq_of_minpoly_eq`, `Real.IsWeakPerron.pow`, `Real.isWeakPerron_pow_iff`, `Real.isWeakPerron_iff_of_pow_eq_pow`.
- `\label{thm:weak-perron-lind-power}`: `Real.IsWeakPerron.exists_pow_isPerron`, `Real.isWeakPerron_of_pow_isPerron`, `Real.isWeakPerron_iff_exists_pow_isPerron`, `Real.isWeakPerron_sqrt_two`, `Real.not_isPerron_sqrt_two`, `Real.not_isWeakPerron_zero`, `Real.not_isWeakPerron_one`, `Real.not_isWeakPerron_neg_two`, `Real.isPerron_neg_two_sq`.
- `\label{lem:weak-perron-even-congruence}`: `NumberField.RingOfIntegers.finite_quotient_ideal_two`, `NumberField.RingOfIntegers.exists_pow_sub_pow_mem_two_mul`, `NumberField.RingOfIntegers.isIntegral_adjoinSimple_gen`, `NumberField.RingOfIntegers.exists_pow_sub_pow_mem_two_mul_adjoin`, `Real.evenCongruenceCounterexample`, `Real.evenCongruenceCounterexample_def`, `Real.isIntegral_evenCongruenceCounterexample`, `Real.minpoly_int_evenCongruenceCounterexample`, `Real.isPerron_evenCongruenceCounterexample`, `Real.not_exists_pow_sub_one_eq_two_mul_evenCongruenceCounterexample`, `Real.minpoly_int_one_add_sqrt_five`, `Real.isPerron_one_add_sqrt_five`, `Real.exists_isPerron_not_mem_adjoin_int`.

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Lind 1984](https://doi.org/10.1017/s0143385700002443), *The entropies of topological Markov shifts and a related class of algebraic integers*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Quadratic Weil $q$-Numbers, Frobenius–Verschiebung Orders, and Newton Polygons

`PaperLib.NumberTheory.AlgebraicIntegers.WeilNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/WeilNumber.lean) · 106 public theorems · 15 definitions · 833 lines

This module develops quadratic Weil $q$-numbers over $\mathbb{C}$, the Hasse–Weil trace bound equivalence, Lucas–Dickson Frobenius power-trace recurrences, Frobenius–Verschiebung subalgebras and $\mathbb{Z}$-orders, prime-field supersingular trace vanishing, character-twist norm-valuation sums, and Poincaré-symmetric Newton slope polygons.

**Main declarations**

- `WeilNumber.quadraticWeilRoot`, `WeilNumber.weilTraceSeq`, `WeilNumber.weilTraceSeq_eq_dickson_one_eval`, `WeilNumber.IsWeilQNumber`: canonical complex quadratic Weil root, Frobenius power-trace recurrence bridged to `Polynomial.dickson 1`, and quadratic Weil $q$-number predicate.
- `WeilNumber.exists_add_star_and_mul_star_iff_sq_le`, `WeilNumber.exists_add_star_and_mul_star_iff_abs_le`, `WeilNumber.weilQuadratic_tfae`: four-way equivalence between complex Frobenius–Verschiebung realizability, Weil-circle root existence, non-positive discriminant $a^2 \le 4q$, and the archimedean bound $|a| \le 2\sqrt{q}$.
- `WeilNumber.frobVerschiebungAlg`, `WeilNumber.frobVerschiebungSpan`, `WeilNumber.frobVerschiebungOrder`, `WeilNumber.eq_zero_of_dvd_of_sq_le_four_mul`, `WeilNumber.normValuationSum`: Frobenius–Verschiebung subalgebras and $\mathbb{Z}$-orders, prime-field supersingular trace vanishing ($p \ge 5$), and Ribet norm-valuation sums.
- `WeilNumber.IsNewtonPolygon`, `WeilNumber.IsOrdinaryPolygon`, `WeilNumber.IsSupersingularPolygon`, `WeilNumber.ordinaryPolygon`, `WeilNumber.supersingularPolygon`, `WeilNumber.mixedPolygonTwo`: Poincaré-symmetric Newton slope polygons of dimension $g$ and ordinary/supersingular uniqueness.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Tate 1966](https://doi.org/10.1007/bf01404549), *Endomorphisms of abelian varieties over finite fields*; [Honda 1968](https://doi.org/10.2969/jmsj/02010083), *Isogeny classes of abelian varieties over finite fields*; [de Jong & Oort 1999](https://doi.org/10.1090/s0894-0347-99-00322-7), *Purity of the stratification by Newton polygons*


### Reciprocal Weil Polynomials and Archimedean $q$-Weil Polynomials

`PaperLib.NumberTheory.AlgebraicIntegers.WeilPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicIntegers/WeilPolynomial.lean) · 69 public theorems · 8 definitions · 753 lines

This module develops the algebraic theory of monic $q$-reciprocal ($q$-palindromic) polynomials of genus $g$ over commutative semirings, quadratic reverse Frobenius product polynomials over commutative rings, and archimedean $q$-Weil polynomials of genus $g$ over $\mathbb{Z}$.

**Main declarations**

- `Polynomial.reciprocalWeilPoly`: genus-$g$ reciprocal Weil polynomial $\sum_{i=0}^{2g} a_{2g-i} q^{2g-i} X^i \in R[X]$.
- `Polynomial.IsQReciprocalPoly`: predicate for monic $q$-reciprocal polynomials of genus $g$.
- `Polynomial.reciprocalWeilPoly_mul`, `Polynomial.IsQReciprocalPoly.mul`: multiplicativity of reciprocal Weil polynomials and closure of monic $q$-reciprocal polynomials across genera $g_1 + g_2$.
- `Polynomial.quadraticWeilPoly`: canonical quadratic polynomial $X^2 - a X + q \in \mathbb{Z}[X]$.
- `Polynomial.prodFrobPoly`: finite product $\prod_{i \in s} (1 - a_i X + d_i X^2)$ of reverse Frobenius quadratic polynomials.
- `Polynomial.IsWeilPolynomial`: predicate for integer $q$-Weil polynomials of genus $g$ whose complex roots satisfy $|z|^2 = q$.
- `Polynomial.IsWeilPolynomial.mul`: product closure of $q$-Weil polynomials across genera $g_1 + g_2$.
- `Polynomial.isWeilPolynomial_genus_one_iff`, `Polynomial.isWeilPolynomial_quadraticWeilPoly_iff`: genus-$1$ Hasse--Weil discriminant characterizations $a_1^2 \le 4q$.
- `Polynomial.supersingularQuadraticMinus`, `Polynomial.supersingularQuadraticPlus`, `Polynomial.supersingularBiquadratic`: supersingular $4$-Weil polynomials of genera $1$ and $2$.

**Sources**: [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Tate 1966](https://doi.org/10.1007/bf01404549), *Endomorphisms of abelian varieties over finite fields*; [Honda 1968](https://doi.org/10.2969/jmsj/02010083), *Isogeny classes of abelian varieties over finite fields*


