# Zsqrtd

Area `PaperLib.NumberTheory.Zsqrtd` of DeepMind's PaperLib: 18 modules, 937 public theorems, 150 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ComplexRadix` | 36 | Complex Radix Expansions in Base $-n + i$ |
| `ComplexRadixStates` | 19 | Restricted Digit Sets, Fundamental Tiles, and Gilbert's Allowable State Bounds |
| `EisensteinNormRepresentation` | 14 | Euler–Gauss Norm Representation Count for $a^2 + ab + b^2 = n$ |
| `EisensteinPrimes` | 31 | Eisenstein Integers: Units, Unique Factorization, and Prime Classification |
| `EulerRabinowitsch` | 55 | Euler–Rabinowitsch Polynomials, Rabinowitsch Criteria, and Heegner–Stark Certificates |
| `GaussCircle` | 10 | Gauss's Circle Lattice-Point Estimate and Jacobi's Floor Sum |
| `GaussDivision` | 55 | Gauss Nearest-Integer Division, Motzkin Bounds, and Norm-Euclidean Imaginary Orders |
| `GaussianCounting` | 67 | Gaussian Integer Counting, Divisor Bounds, and Prime Number Theorem |
| `GaussianRevolving` | 14 | Davis–Knuth Revolving Representations of Gaussian Integers |
| `GaussianValuation` | 119 | Gaussian Integer Coordinate Norms, Normalizing Units, and Dyadic Valuations |
| `GeneralizedPell` | 40 | Generalized Pell Equations, Fundamental-Domain Descent, and Modular Periodicity |
| `HurwitzApproximation` | 46 | Complex Diophantine Approximation in `ℂ` and Planar Rectangle Packing |
| `ImaginaryOrder` | 139 | Conductor Suborders and Imaginary Quadratic Orders |
| `Normset` | 54 | Integral Closure, Multiplicative Normsets, and Dedekind Ideal Factorizations |
| `PellUnitHeight` | 85 | Dickson Polynomials, Quadratic Unit Weil Heights, and Real Quadratic Regulators |
| `RealEuclidean` | 11 | Norm-Euclidean Division on Real Quadratic Rings $\mathbb{Z}[\sqrt{d}]$ ($2 \le d \le 3$) |
| `SignedPell` | 108 | Signed Pell Equations, Fundamental Units, and Archimedean Bounds |
| `TwoSquareCounting` | 34 | Jacobi's Two-Square Representation Formula and Divisor-Count Parity |

### Complex Radix Expansions in Base $-n + i$

`PaperLib.NumberTheory.Zsqrtd.ComplexRadix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/ComplexRadix.lean) · 36 public theorems · 8 definitions · 1,076 lines

Flags: 1 formalization caveat

Theory of canonical number systems in the Gaussian integers $\mathbb{Z}[i]$ with base $b = -n + i$ ($n \ge 1$) and full digit alphabet $\Lambda_b = \{0, 1, \ldots, n^2\}$:

1. **Radix base and digit set**: `GaussianInt.radixBase n = ⟨-n, 1⟩` with $|b|^2 = n^2 + 1$, `Complex.radixDigitSet n = Finset.Icc 0 (n ^ 2)`, and norm estimates.
2. **Kátai–Szabó Gaussian integer division**: explicit Euclidean-type digit extraction `GaussianInt.radixDigit` and quotient `GaussianInt.radixQuot` satisfying $b \cdot q + d = w$, norm descent outside $|w|^2 < (n + 2)^2$, finite termination of every $w \in \mathbb{Z}[i]$ (`GaussianInt.exists_radix_expansion`), and uniqueness of finite $\Lambda_b$-expansions (`GaussianInt.radixDigit_and_radixQuot_of_eq`).
3. **Two-sided complex expansions (Kátai–Szabó, 1975, Theorem 2)**: `Complex.IsRadixExp`, truncated integer part `Complex.radixIntPart`, fractional tail `Complex.radixTailSum`, evaluation `Complex.radixEval`, geometric norm bounds, and universal existence `Complex.exists_radixEval_eq` for all $z \in \mathbb{C}$ and $n \ge 1$.

**Main declarations**

- `GaussianInt.radixBase`, `Complex.radixDigitSet`, `GaussianInt.radixDigit`, `GaussianInt.radixQuot`, `GaussianInt.exists_radix_expansion`, `GaussianInt.radixDigit_and_radixQuot_of_eq`.
- `Complex.IsRadixExp`, `Complex.radixIntPart`, `Complex.radixTailSum`, `Complex.radixEval`, `Complex.summable_radixTailTerm`, `Complex.norm_radixTailSum_le`, `Complex.radixEval_eq_zpow_mul`, `Complex.exists_radixEval_eq`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Kátai & Kovács 1981](https://doi.org/10.1007/bf01904880), *Canonical number systems in imaginary quadratic fields*; [Gilbert 1981](https://doi.org/10.1016/0022-247x(81)90262-6), *Radix representations of quadratic fields*


### Restricted Digit Sets, Fundamental Tiles, and Gilbert's Allowable State Bounds

`PaperLib.NumberTheory.Zsqrtd.ComplexRadixStates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/ComplexRadixStates.lean) · 19 public theorems · 8 definitions · 931 lines

Flags: 1 formalization caveat

Theory of restricted digit sets $C_D$, the fundamental radix tile $S = C_{\Lambda_b}$ in base $b = -n + i$ ($n \ge 1$), and Gilbert's finite allowable state sets governing equivalent radix expansions:

1. **Restricted digit sets and tiles**: `Complex.oneSidedRadixEval`, `Complex.restrictedDigitSet`, `Complex.gaussianRadixTile`, compactness of every $C_D$ (`Complex.isCompact_restrictedDigitSet`), and geometric diameter/norm bounds on $S$ and $S - S$.
2. **Gilbert's allowable states (Gilbert, 1982, Proposition 1)**: `GaussianInt.radixDiffStates` (at most $11$ states: $7$ for $n \neq 2$, $11$ for $n = 2$), necessary and sufficient characterization `Complex.radixEval_eq_iff_radixIntPart_sub_mem`, integer difference bound `GaussianInt.mem_radixDiffStates_of_eq_sub_gaussianRadixTile`, and tile-lattice intersection `GaussianInt.eq_zero_of_mem_gaussianRadixTile` ($\mathbb{Z}[i] \cap S = \{0\}$ for all $n \ge 2$).

**Main declarations**

- `Complex.oneSidedRadixEval`, `Complex.restrictedDigitSet`, `Complex.gaussianRadixTile`, `Complex.norm_le_of_mem_gaussianRadixTile`, `Complex.norm_sub_le_of_mem_gaussianRadixTile`, `Complex.continuous_oneSidedRadixEval`, `Complex.isCompact_restrictedDigitSet`, `Complex.isCompact_gaussianRadixTile`.
- `GaussianInt.radixDiffStates`, `GaussianInt.card_radixDiffStates_le`, `GaussianInt.neg_mem_radixDiffStates`.
- `Complex.radixEval_eq_iff_radixIntPart_sub_mem`, `GaussianInt.mem_radixDiffStates_of_eq_sub_gaussianRadixTile`, `GaussianInt.eq_zero_of_mem_gaussianRadixTile`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Gilbert 1982](https://doi.org/10.4153/cjm-1982-093-4), *Complex Numbers with Three Radix Expansions*; [Gilbert 1981](https://doi.org/10.1016/0022-247x(81)90262-6), *Radix representations of quadratic fields*; [Kátai & Kovács 1981](https://doi.org/10.1007/bf01904880), *Canonical number systems in imaginary quadratic fields*


### Euler–Gauss Norm Representation Count for $a^2 + ab + b^2 = n$

`PaperLib.NumberTheory.Zsqrtd.EisensteinNormRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/EisensteinNormRepresentation.lean) · 14 public theorems · 4 definitions · 593 lines

Exact cardinality of the set of integer representations $\{(a, b) \in \mathbb{Z}^2 \mid a^2 + ab + b^2 = n\}$ for every positive integer $n \ge 1$ via unique factorization and prime splitting in the Eisenstein integers $\mathbb{Z}[\omega]$:

1. **Representation sets and finiteness**: `QuadraticAlgebra.EisensteinInt.normRepSet`, `QuadraticAlgebra.EisensteinInt.normElementSet`, `QuadraticAlgebra.EisensteinInt.normRepCount`, finiteness for $n > 0$, and bijection between `normRepSet n` and `normElementSet n`.
2. **Prime-power reduction laws**: unit count `normRepCount 1 = 6`, invariance under multiplication by $3$ (`normRepCount (3 * m) = normRepCount m`), parity obstruction and invariance under $q^2$ for inert primes $q \equiv 2 \pmod 3$, and $(k + 1)$-fold multiplicity for split prime powers $p^k$ ($p \equiv 1 \pmod 3$).
3. **Euler–Gauss representation formula**: for every $n \ge 1$, `normRepCount n = 0` if some prime $q \equiv 2 \pmod 3$ divides $n$ to an odd power, and otherwise `normRepCount n = 6 * ∏ p ∈ n.primeFactors with p % 3 = 1, (n.factorization p + 1)`.

**Main declarations**

- `QuadraticAlgebra.EisensteinInt.normRepSet`, `QuadraticAlgebra.EisensteinInt.normElementSet`, `QuadraticAlgebra.EisensteinInt.normRepCount`.
- `QuadraticAlgebra.EisensteinInt.normRepSet_finite`, `QuadraticAlgebra.EisensteinInt.normElementSet_finite`, `QuadraticAlgebra.EisensteinInt.normRepCount_eq_ncard_normElementSet`.
- `QuadraticAlgebra.EisensteinInt.normRepCount_one`, `QuadraticAlgebra.EisensteinInt.normRepCount_three_mul`, `QuadraticAlgebra.EisensteinInt.normRepCount_eq_zero_of_inert_dvd_of_not_sq_dvd`, `QuadraticAlgebra.EisensteinInt.normRepCount_inert_sq_mul`, `QuadraticAlgebra.EisensteinInt.normRepCount_split_prime_pow_mul`.
- `QuadraticAlgebra.EisensteinInt.normRepCount_eq_zero_of_odd_mod_three_eq_two`, `QuadraticAlgebra.EisensteinInt.normRepCount_eq_six_mul_prod`, `QuadraticAlgebra.EisensteinInt.nonempty_normRepSet_iff`.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Eisenstein Integers: Units, Unique Factorization, and Prime Classification

`PaperLib.NumberTheory.Zsqrtd.EisensteinPrimes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/EisensteinPrimes.lean) · 31 public theorems · 5 definitions · 624 lines

Arithmetic and prime classification in the ring of Eisenstein integers $\mathbb{Z}[\omega] = \mathcal{O}_{1,-3} \cong \mathbb{Z}[X]/(X^2 - X + 1)$ (where $\omega = (1 + \sqrt{-3})/2$, $\omega^2 = \omega - 1$, and $N(a + b\omega) = a^2 + ab + b^2$):

1. **Norm, conjugation, and unit group**: `QuadraticAlgebra.EisensteinInt`, exact norm formula $N(a + b\omega) = a^2 + ab + b^2$, the $6$-element unit finset `unitFinset = {1, -1, ω, -ω, ω ^ 2, -ω ^ 2}`, unit orbits `orbitFinset`, and unique positive-coordinate orbit representatives when $N(z)$ is not a square.
2. **Euclidean division and unique factorization**: norm-Euclidean division remainder bound $N(z - q w) < N(w)$ for $w \ne 0$, giving `IsDomain`, `WfDvdMonoid`, and `UniqueFactorizationMonoid` for `EisensteinInt`.
3. **Classification of rational primes**: ramification $3 = -\omega^2(1 + \omega)^2$, inertness of rational primes $q \equiv 2 \pmod 3$, splitting $p = \rho \bar{\rho}$ into non-associated conjugate primes for $p \equiv 1 \pmod 3$, and converse classification of all primes in `EisensteinInt`.

**Main declarations**

- `QuadraticAlgebra.EisensteinInt`: the ring $\mathbb{Z}[\omega] = \mathrm{ImaginaryOrder}\,1\,(-3)$.
- `QuadraticAlgebra.EisensteinInt.norm_eq`, `QuadraticAlgebra.EisensteinInt.norm_mk`, `QuadraticAlgebra.EisensteinInt.four_mul_norm_eq`, `QuadraticAlgebra.EisensteinInt.natNorm`.
- `QuadraticAlgebra.EisensteinInt.isDomain`, `QuadraticAlgebra.EisensteinInt.wfDvdMonoid`, `QuadraticAlgebra.EisensteinInt.exists_norm_lt_of_ne_zero`, `QuadraticAlgebra.EisensteinInt.uniqueFactorizationMonoid`.
- `QuadraticAlgebra.EisensteinInt.unitFinset`, `QuadraticAlgebra.EisensteinInt.mem_unitFinset_iff_isUnit`, `QuadraticAlgebra.EisensteinInt.card_unitFinset`, `QuadraticAlgebra.EisensteinInt.orbitFinset`, `QuadraticAlgebra.EisensteinInt.card_orbitFinset_of_ne_zero`, `QuadraticAlgebra.EisensteinInt.existsUnique_isPositiveCoords_of_not_isSquare`.
- `QuadraticAlgebra.EisensteinInt.prime_one_add_omega`, `QuadraticAlgebra.EisensteinInt.three_eq_mul_sq`, `QuadraticAlgebra.EisensteinInt.associated_one_add_omega_of_norm_eq_three`, `QuadraticAlgebra.EisensteinInt.prime_intCast_of_mod_three_eq_two`, `QuadraticAlgebra.EisensteinInt.exists_prime_splitting_of_mod_three_eq_one`, `QuadraticAlgebra.EisensteinInt.prime_classification`.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Euler–Rabinowitsch Polynomials, Rabinowitsch Criteria, and Heegner–Stark Certificates

`PaperLib.NumberTheory.Zsqrtd.EulerRabinowitsch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/EulerRabinowitsch.lean) · 55 public theorems · 4 definitions · 791 lines

This module develops the Euler–Rabinowitsch polynomial $e_d(k) = k^2 + k + \lfloor(1 - d)/4\rfloor$, Rabinowitsch's necessity criteria for unique factorization and class number one, non-half-factorial obstructions, and arithmetic certificates for the nine Heegner numbers and eighteen Stark class-number-two discriminants:

1. **Euler–Rabinowitsch polynomials and `ℤ√d` non-HFD criteria**: `Zsqrtd.eulerRabinowitschPoly`, conjugate symmetry $e_d(-k - 1) = e_d(k)$, lower bound $2 \le e_d(k)$ ($d < -3, d \equiv 1 \pmod 4$), irreducibility of $\langle k, 1 \rangle \in \mathbb{Z}[\sqrt{d}]$, and failure of half-factoriality when $k^2 - d = a b c < d^2$ ($a, b, c \ge 2$).
2. **Rabinowitsch necessity and non-HFD criteria in `ImaginaryOrder 1 d` and `QuadraticAlgebra`**: agreement of `ImaginaryOrder.normGen` with `Zsqrtd.eulerRabinowitschPoly` for $d \equiv 1 \pmod 4$, irreducibility of $k + \omega$ and $\overline{k + \omega}$ below the norm-square bound, Rabinowitsch's necessity theorem for unique factorization and class number one, congruence obstructions ($d \equiv 1 \pmod 8$ for $d < -7$ and $d < -15$), and factorization-length witnesses for `IsHalfFactorialMonoid`.
3. **Heegner prime-generating polynomials and Stark class-number-two certificates**: prime values of `Zsqrtd.eulerRabinowitschPoly (-d) k` for $d \in \mathrm{TauCeti.heegnerNumbers}$ with $-d \equiv 1 \pmod 4$ and $0 \le k \le (1 + d)/4 - 2$ (deduced directly from `TauCeti.classNumber_eq_one_of_mem_heegnerNumbers`), and the eighteen Stark class-number-two radicands `QuadraticAlgebra.starkClassNumberTwoNumbers` with inert-prime UFD obstructions and bounded two-prime-factor certificates on $[0, (1 - d)/4 - 2]$.

**Main declarations**

- `Zsqrtd.eulerRabinowitschPoly`, `Zsqrtd.two_le_eulerRabinowitschPoly`, `Zsqrtd.irreducible_mk_one_of_sq_sub_lt`, `Zsqrtd.not_isHalfFactorialMonoid_of_sq_sub_eq_mul_three`.
- `QuadraticAlgebra.ImaginaryOrder.normGen_eq_eulerRabinowitschPoly`, `QuadraticAlgebra.ImaginaryOrder.irreducible_mk_one_of_eulerRabinowitschPoly_lt`.
- `QuadraticAlgebra.ImaginaryOrder.not_uniqueFactorizationMonoid_of_prime_dvd_eulerRabinowitschPoly` and `QuadraticAlgebra.ImaginaryOrder.prime_eulerRabinowitschPoly_of_uniqueFactorizationMonoid`, `QuadraticAlgebra.ImaginaryOrder.prime_eulerRabinowitschPoly_of_uniqueFactorizationMonoid_of_le`, `QuadraticAlgebra.ImaginaryOrder.not_uniqueFactorizationMonoid_of_mod_eight_eq_one`, `QuadraticAlgebra.ImaginaryOrder.not_uniqueFactorizationMonoid_of_mod_four_ne_one`.
- `QuadraticAlgebra.ImaginaryOrder.two_mem_factorizationLengths_mk_one_mul_star`, `QuadraticAlgebra.ImaginaryOrder.exists_three_le_mem_factorizationLengths_mk_one_mul_star`, `QuadraticAlgebra.ImaginaryOrder.three_mem_factorizationLengths_mk_one_mul_star_of_prime`, `QuadraticAlgebra.ImaginaryOrder.not_isHalfFactorialMonoid_of_eulerRabinowitschPoly_eq_mul_three`, `QuadraticAlgebra.ImaginaryOrder.not_isHalfFactorialMonoid_of_mod_eight_eq_one`, `QuadraticAlgebra.prime_eulerRabinowitschPoly_of_classNumber_eq_one`, `QuadraticAlgebra.prime_eulerRabinowitschPoly_of_classNumber_eq_one_of_le`.
- `Zsqrtd.prime_eulerRabinowitschPoly_neg_of_mem_heegnerNumbers`, `QuadraticAlgebra.heegnerRadicands`, `QuadraticAlgebra.starkClassNumberTwoNumbers`, `QuadraticAlgebra.disjoint_heegnerRadicands_starkClassNumberTwoNumbers`, `QuadraticAlgebra.exists_prime_dvd_eulerRabinowitschPoly_of_mem_starkClassNumberTwoNumbers`, `QuadraticAlgebra.ImaginaryOrder.not_uniqueFactorizationMonoid_of_mem_starkClassNumberTwoNumbers`, `Zsqrtd.not_eulerRabinowitschPoly_mul_three_of_mem_starkClassNumberTwoNumbers`.

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Stark 1967](https://doi.org/10.1307/mmj/1028999653), *A complete determination of the complex quadratic fields of class-number one*; [Montgomery & Weinberger 1974](https://doi.org/10.4064/aa-24-5-529-542), *Notes on small class numbers*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Gauss's Circle Lattice-Point Estimate and Jacobi's Floor Sum

`PaperLib.NumberTheory.Zsqrtd.GaussCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/GaussCircle.lean) · 10 public theorems · 2 definitions · 510 lines

Exact arithmetic counting formulas and analytic area estimates for lattice points of bounded norm in $\mathbb{Z}[i]$:

1. **Kronecker symbol character identity (`GaussianInt.kroneckerSym_neg_four_eq_χ₄`)**: $\left(\frac{-4}{d}\right) = \chi_4(d)$ for all $d \in \mathbb{Z}$.
2. **Jacobi's two-square shell formula (`GaussianInt.card_normShellFinset_eq_four_mul_sum_divisors_χ₄`)**: for every $k \ge 1$, $r_2(k) = 4 \sum_{d \mid k} \chi_4(d)$.
3. **Jacobi's ball floor sums (`GaussianInt.card_normBallFinset_eq_one_add_four_mul_sum_χ₄`, `GaussianInt.card_normBallFinset_eq_one_add_four_mul_alt`)**: for $x \ge 0$, $\#\{z \in \mathbb{Z}[i] \mid \mathrm{Nm}(z) \le x\} = 1 + 4 \sum_{1 \le q \le x} \chi_4(q) \lfloor x / q \rfloor = 1 + 4 \sum_{m=0}^{\lfloor x \rfloor} (\lfloor x / (4m + 1) \rfloor - \lfloor x / (4m + 3) \rfloor)$.
4. **Gauss's Circle Theorem (`GaussianInt.abs_card_normBallFinset_sub_pi_mul_le_sharp`, `GaussianInt.abs_card_normBallFinset_sub_pi_mul_le_seven`, `GaussianInt.isBigO_card_normBallFinset_sub_pi_mul`)**: geometric unit-square tiling in $\mathbb{R}^2$ yielding $|\#\{z \in \mathbb{Z}[i] \mid \mathrm{Nm}(z) \le x\} - \pi x| \le \pi(\sqrt{2} + 1/2)\sqrt{x} \le 7\sqrt{x}$ for $x \ge 1$, hence $O(\sqrt{x})$.

**Main declarations**

- `GaussianInt.kroneckerSym_neg_four_eq_χ₄`: $\left(\frac{-4}{d}\right) = \chi_4(d)$ on $\mathbb{Z}$.
- `GaussianInt.card_normShellFinset_eq_four_mul_sum_divisors_χ₄`: Jacobi's shell count via $\chi_4$.
- `GaussianInt.card_normBallFinset_eq_one_add_four_mul_sum_χ₄`, `GaussianInt.card_normBallFinset_eq_one_add_four_mul_alt`: Jacobi's ball floor-sum identities.
- `GaussianInt.abs_card_normBallFinset_sub_pi_mul_le_sharp`, `GaussianInt.abs_card_normBallFinset_sub_pi_mul_le_seven`, `GaussianInt.isBigO_card_normBallFinset_sub_pi_mul`: Gauss's $O(\sqrt{x})$ circle theorem.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*


### Gauss Nearest-Integer Division, Motzkin Bounds, and Norm-Euclidean Imaginary Orders

`PaperLib.NumberTheory.Zsqrtd.GaussDivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/GaussDivision.lean) · 55 public theorems · 12 definitions · 735 lines

Flags: 4 formalization caveats

Building on `PaperLib.NumberTheory.Zsqrtd.GaussianValuation`, `PaperLib.NumberTheory.Zsqrtd.ImaginaryOrder`, and `PaperLib.RingTheory.EuclideanDomain.MinimalEuclideanFunction`, this module develops:

1. **Gauss nearest-integer division and remainder bounds on `GaussianInt`**: rational rounding `GaussianInt.ratNint`, integer ratio rounding `GaussianInt.gaussRound`, the Gauss quotient `GaussianInt.gaussQuot` and remainder `GaussianInt.gaussRem`, left-scaling invariance, and sharp norm and $\ell_1$/$\ell_\infty$ remainder inequalities (including strict coordinate bounds when $(1 + i) \nmid b$).
2. **Euclidean function scaling and Motzkin bound on `GaussianInt`**: positive scalar and power stability of `EuclideanDomain.IsEuclideanFunction`, bridge from `EuclideanDomain`, and the Motzkin upper bound $\phi_{\mathbb{Z}[i]}(z) \le |\mathrm{Nm}(z)|$.
3. **Norm-Euclidean imaginary quadratic orders and `ℤ√d` UFD classification**: nearest-integer Euclidean division on `ℤ√d` ($-2 \le d < 0$, giving the exact characterization `UniqueFactorizationMonoid (ℤ√d) ↔ d = -1 ∨ d = -2` for $d < 0$), sequential nearest-integer division on `QuadraticAlgebra.OmegaOrder 1 d` ($-11 \le d < 0, d \equiv 1 \pmod 4$), and transfer to `QuadraticAlgebra.ImaginaryOrder 1 d` across $d \in \{-1, -2, -3, -7, -11\}$.

**Main declarations**

- `GaussianInt.ratNint`, `GaussianInt.gaussRound`, `GaussianInt.gaussQuot`, `GaussianInt.gaussRem`, `GaussianInt.two_mul_norm_gaussRem_le`, `GaussianInt.norm_gaussRem_lt`, `GaussianInt.two_mul_linfNorm_gaussRem_le_l1Norm`, `GaussianInt.l1Norm_gaussRem_le_linfNorm`, `GaussianInt.two_mul_linfNorm_gaussRem_lt_l1Norm_of_not_one_add_i_dvd`, `GaussianInt.l1Norm_gaussRem_lt_linfNorm_of_not_one_add_i_dvd`.
- `EuclideanDomain.IsEuclideanFunction.smul_pos`, `EuclideanDomain.IsEuclideanFunction.pow_pos`, `EuclideanDomain.IsEuclideanFunction.of_euclideanDomain`, `GaussianInt.isEuclideanFunction_natAbs_norm`, `GaussianInt.minimalEuclideanFunction_le_natAbs_norm`.
- `Zsqrtd.nearestDiv`, `Zsqrtd.nearestMod`, `Zsqrtd.euclideanDomainOfGeNegTwo`, `Zsqrtd.uniqueFactorizationMonoid_of_ge_neg_two`, `Zsqrtd.uniqueFactorizationMonoid_iff_of_neg`, `QuadraticAlgebra.OmegaOrder.omegaDiv`, `QuadraticAlgebra.OmegaOrder.omegaMod`, `QuadraticAlgebra.OmegaOrder.euclideanDomainOfGeNegEleven`, `QuadraticAlgebra.ImaginaryOrder.euclideanDomainOfGeNegTwo`, `QuadraticAlgebra.ImaginaryOrder.euclideanDomainOfModFourEqOne`, `QuadraticAlgebra.ImaginaryOrder.uniqueFactorizationMonoid_of_mem_normEuclidean`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Motzkin 1949](https://doi.org/10.1090/s0002-9904-1949-09344-8), *The Euclidean algorithm*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Gaussian Integer Counting, Divisor Bounds, and Prime Number Theorem

`PaperLib.NumberTheory.Zsqrtd.GaussianCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/GaussianCounting.lean) · 67 public theorems · 17 definitions · 988 lines

Flags: 1 formalization caveat

Analytic and multiplicative counting infrastructure on the Gaussian integers $\mathbb{Z}[i]$:

1. **Box distance (`Complex.distGaussianInt`)**: $\ell_\infty$-distance to $\mathbb{Z}[i]$, invariances, triangle inequalities, modulus bounds, and nearest-lattice attainment.
2. **Norm carriers**: `boxFinset`, `normBallFinset`, `normIocFinset`, `normShellFinset`, `unitFinset`, with $O(x)$ and $O(b)$ cardinality bounds.
3. **Divisors**: `divisorsOf`, `divisorCount`, sharp shell bound $r_2(k) \le 4\,\tau(k)$, quadratic bound $\tau_{\mathbb{Z}[i]}(n) \le 4\,\tau(\mathrm{Nm}(n))^2$, and $\mathrm{Nm}^\varepsilon$ bound.
4. **Unconditional Gaussian PNT**: isomorphism `ℤ[i] ≃+* 𝓞 (CyclotomicField 4 ℚ)` and asymptotics $\pi_{\mathbb{Z}[i]}(x) \sim 4x/\log x$ and dyadic $\sim 2x/\log x$.

**Main declarations**

- `Complex.distGaussianInt`: $\ell_\infty$-distance to $\mathbb{Z}[i] \subseteq \mathbb{C}$.
- `GaussianInt.boxFinset`, `GaussianInt.normBallFinset`, `GaussianInt.normIocFinset`, `GaussianInt.normShellFinset`, `GaussianInt.unitFinset`, `GaussianInt.norm_eq_norm_sq`, `GaussianInt.two_le_norm_of_prime`, `GaussianInt.card_normBallFinset_le`, `GaussianInt.card_normBallFinset_le_nine_mul`, `GaussianInt.card_normIocFinset_le`.
- `GaussianInt.divisorsOf`, `GaussianInt.divisorCount`, `GaussianInt.card_normShellFinset_le_four_mul_divisors`, `GaussianInt.divisorCount_le_four_mul_sq`, `GaussianInt.exists_divisorCount_le_rpow`.
- `GaussianInt.primeFinset`, `GaussianInt.primeCount`, `GaussianInt.dyadicPrimeFinset`, `GaussianInt.dyadicPrimeCount`, `GaussianInt.gaussianIntEquivCyclotomicFour`, `GaussianInt.primeCount_eq_four_mul_tauCeti_primeCount`, `GaussianInt.primeCount_isEquivalent`, `GaussianInt.dyadicPrimeCount_isEquivalent`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*


### Davis–Knuth Revolving Representations of Gaussian Integers

`PaperLib.NumberTheory.Zsqrtd.GaussianRevolving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/GaussianRevolving.lean) · 14 public theorems · 6 definitions · 447 lines

This module formalizes Davis–Knuth revolving base-$(1 + i)$ representations of Gaussian integers (C. Davis and D. E. Knuth, *Number Representations and Dragon Curves—I, II*, J. Recreational Math. **3** (1970), 66–81 and 133–149).

**Main declarations**

- `GaussianInt.revolvingDigits`: the five-element digit alphabet $\{0, 1, -1, i, -i\} \subset \mathbb{C}$ together with definitional and membership API lemmas.
- `GaussianInt.IsRevolvingSeq`: predicate asserting that a finite sequence $\delta : \mathrm{Fin}\,m \to \mathbb{C}$ lies in `GaussianInt.revolvingDigits` and satisfies the cyclic transition $\delta_j = (-i)\,\delta_i$ across consecutive nonzero entries.
- `GaussianInt.exists_revolvingSeq_repr`, `GaussianInt.exists_revolving_repr`: the Davis–Knuth (1970) base-$(1 + i)$ revolving representation theorem for integer pairs $(x, y)$ and Gaussian integers $z : \text{GaussianInt}$.
- `GaussianInt.isRevolvingSeq_one_neg_I`, `GaussianInt.not_isRevolvingSeq_one_one`, `GaussianInt.two_not_mem_revolvingDigits`: concrete positive and negative witnesses.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Gilbert 1981](https://doi.org/10.1016/0022-247x(81)90262-6), *Radix representations of quadratic fields*; [Kátai & Kovács 1981](https://doi.org/10.1007/bf01904880), *Canonical number systems in imaginary quadratic fields*


### Gaussian Integer Coordinate Norms, Normalizing Units, and Dyadic Valuations

`PaperLib.NumberTheory.Zsqrtd.GaussianValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/GaussianValuation.lean) · 119 public theorems · 7 definitions · 870 lines

Flags: 3 formalization caveats

This module develops the coordinate geometry, normalizing unit alignment, and dyadic valuation theory on the ring of Gaussian integers $\mathbb{Z}[i]$ (`GaussianInt`, implemented as `Zsqrtd (-1)`):

- **Coordinate norms**: $\ell_1(z)$ (`GaussianInt.l1Norm`), $\ell_\infty(z)$ (`GaussianInt.linfNorm`), and $m(z)$ (`GaussianInt.minAbsCoord`), scaling under $1 + i$ and integer casts, subadditivity, and sharp quadratic comparisons with $\mathrm{Nm}(z)$ (`norm_eq_sq_add_sq`).
- **Normalizing unit alignment**: characterization of $\mathbb{Z}[i]^\times = \{\pm 1, \pm i\}$ (`GaussianInt.isUnit_iff_eq`) and the unique normalizing unit $u_z$ (`GaussianInt.alignUnit`) and sign $s(z)$ (`GaussianInt.alignImSign`) with $\mathrm{Re}(u_z z) = \ell_\infty(z)$ and $\mathrm{Im}(u_z z) = s(z) m(z)$.
- **Dyadic valuations**: $v_2(z)$ (`GaussianInt.twoVal`) and $v_{1+i}(z)$ (`GaussianInt.onePlusIVal`), divisibility by $2^k$ (`two_pow_dvd_iff`) and $(1 + i)^k$, ultrametric equality, additivity (`GaussianInt.onePlusIVal_mul`), and coordinate parity characterizations.

**Main declarations**

- `GaussianInt.l1Norm`, `GaussianInt.linfNorm`, `GaussianInt.minAbsCoord`: coordinate norms $\ell_1(z)$, $\ell_\infty(z)$, and $m(z)$ on `GaussianInt`.
- `GaussianInt.isUnit_iff_eq`: unit characterization $\mathbb{Z}[i]^\times = \{\pm 1, \pm i\}$.
- `GaussianInt.alignUnit`, `GaussianInt.alignImSign`: normalizing unit $u_z \in \{\pm 1, \pm i\}$ and aligned imaginary sign $s(z)$.
- `GaussianInt.twoVal`, `GaussianInt.onePlusIVal`, `GaussianInt.onePlusIVal_mul`: $2$-adic and $(1 + i)$-adic valuations on `GaussianInt` and additivity of $v_{1+i}$ on nonzero products.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Motzkin 1949](https://doi.org/10.1090/s0002-9904-1949-09344-8), *The Euclidean algorithm*


### Generalized Pell Equations, Fundamental-Domain Descent, and Modular Periodicity

`PaperLib.NumberTheory.Zsqrtd.GeneralizedPell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/GeneralizedPell.lean) · 40 public theorems · 4 definitions · 509 lines

This module formalizes the generalized Pell equation $x^2 - d y^2 = C$ for integers $d, C \in \mathbb{Z}$, its norm bridge to $\mathbb{Z}[\sqrt{d}]$, generalized Pell orbits generated by a unit $u + v\sqrt{d}$ of norm $1$, positivity and strict monotonicity of positive orbits, fundamental-domain descent and complete parameterization of positive solutions for $C \ne 0$, modular periodicity along generalized Pell orbits, and concrete orbit-multiplicity and congruence obstruction witnesses.

**Main declarations**

- `Pell.IsGenPellSolution`, `Zsqrtd.norm_eq_iff_isGenPellSolution`, `Pell.isSignedPellSolution_iff_isGenPellSolution`: solution predicate $x^2 - d y^2 = C$, norm characterization in $\mathbb{Z}[\sqrt{d}]$, and link to `Pell.IsSignedPellSolution`.
- `Pell.genPellZsqrtd`, `Pell.genPellX`, `Pell.genPellY`, `Pell.genPellX_sq_sub_mul_genPellY_sq`, `Pell.isGenPellSolution_genPell`: $n$-th generalized Pell element $(u + v\sqrt{d})^n (x_0 + y_0\sqrt{d})$, recurrences, addition formulas, norm multiplicativity, and bridges `Pell.pellX_eq_genPellX` and `Pell.pellY_eq_genPellY`.
- `Pell.one_le_genPellX`, `Pell.one_le_genPellY`, `Pell.genPellX_strictMono`, `Pell.genPellY_strictMono`: positivity and strict monotonicity of generalized Pell orbits.
- `Pell.exists_minimal_genPell_of_pos_of_pos`, `Pell.exists_minimal_genPell_of_pos_of_neg`, `Pell.exists_minimal_genPell_of_pos`, `Pell.isGenPellSolution_pos_iff_exists_genPell`: fundamental-domain descent and complete positive-solution parameterization for $C > 0$, $C < 0$, and $C \ne 0$.
- `Pell.genPell_modEq_add`, `Pell.genPell_modEq_mod`: modular periodicity modulo $m$ from a single period step $(X_P, Y_P) \equiv (x_0, y_0) \pmod m$.
- `Pell.exists_distinct_genPell_orbits_three_thirteen`, `Pell.not_exists_isGenPellSolution_three_two`: distinct fundamental-domain orbits for $x^2 - 3 y^2 = 13$ and congruence obstruction for $x^2 - 3 y^2 = 2$.

**Sources**: [Jacobson & Williams 2008](https://doi.org/10.1007/978-0-387-84923-2), *Solving the Pell Equation*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Complex Diophantine Approximation in `ℂ` and Planar Rectangle Packing

`PaperLib.NumberTheory.Zsqrtd.HurwitzApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/HurwitzApproximation.lean) · 46 public theorems · 11 definitions · 968 lines

This module develops Dirichlet/Minkowski-type Diophantine approximation of complex numbers $\theta \in \mathbb{C} \setminus \mathbb{Q}(i)$ by coprime Gaussian rationals $a / q$ ($a, q \in \mathbb{Z}[i]$) via Minkowski's convex body theorem in $\mathbb{R}^4$, together with elementary planar rectangle packing bounds for separated point sets:

1. **Gaussian rationals (`GaussianInt.IsGaussianRational`)**: membership in $\mathbb{Q}(i)$, closure under field operations and complex conjugation, invariance under $\mathbb{Z}[i]$-shifts, equivalence with rational real parts on $\mathbb{R} \subseteq \mathbb{C}$, and $\sqrt{2} \notin \mathbb{Q}(i)$.
2. **Complex Diophantine approximants (`GaussianInt.IsHurwitzApproximant`) and denominator sequences**: coprime approximations $\|\theta - a / q\| \le C \|q\|^{-2}$, monotonicity in $C$, the division-free reformulation $\|q \theta - a\| \le C \|q\|^{-1}$, existence of infinitely many coprime approximants with constant $C = 1$ for every $\theta \notin \mathbb{Q}(i)$ via Minkowski's theorem on the $4$-dimensional Euclidean ball of radius $\sqrt{2}$ (note that Hurwitz's sharp theorem over $\mathbb{Q}(i)$ has optimal constant $1 / \sqrt{3}$), and the canonical strictly increasing divergent denominator sequence `GaussianInt.hurwitzDenSeq` along with positive-exponent powers $k \mapsto \|q_k\|^d$ (and the specialization `GaussianInt.hurwitzScaleSeq` at $d = 12$).
3. **Planar rectangle packing (`GaussianInt.card_le_of_linf_separated_rect`, `GaussianInt.card_le_of_norm_separated_rect`)**: upper bounds on the cardinality of $\ell_\infty$-separated and Euclidean-separated finite subsets of $[x_0, x_0 + \Delta_1] \times [y_0, y_0 + \Delta_2] \subseteq \mathbb{C}$.

**Main declarations**

- `GaussianInt.IsGaussianRational`, `GaussianInt.isGaussianRational_iff`, `GaussianInt.isGaussianRational_gaussianIntCast`, `GaussianInt.isGaussianRational_ratCast`, `GaussianInt.isGaussianRational_zero`, `GaussianInt.not_isGaussianRational_add_gaussianInt`, `GaussianInt.not_isGaussianRational_sqrt_two`: predicate and API for $\mathbb{Q}(i) \subseteq \mathbb{C}$.
- `GaussianInt.IsHurwitzApproximant`, `GaussianInt.isHurwitzApproximant_iff`, `GaussianInt.IsHurwitzApproximant.mono`, `GaussianInt.IsHurwitzApproximant.norm_mul_sub_le`: coprime Gaussian rational approximation predicate and API.
- `GaussianInt.exists_isHurwitzApproximant_gt`, `GaussianInt.infinite_exists_isHurwitzApproximant`: Dirichlet/Minkowski-type complex Diophantine approximation bound with constant $C = 1$ for $\theta \notin \mathbb{Q}(i)$.
- `GaussianInt.hurwitzDenSeq`, `GaussianInt.hurwitzNumSeq`, `GaussianInt.isHurwitzApproximant_hurwitzSeq`, `GaussianInt.two_le_norm_hurwitzDenSeq`, `GaussianInt.strictMono_norm_hurwitzDenSeq`, `GaussianInt.tendsto_norm_hurwitzDenSeq`, `GaussianInt.strictMono_norm_hurwitzDenSeq_pow`, `GaussianInt.tendsto_norm_hurwitzDenSeq_pow`, `GaussianInt.norm_hurwitzDenSeq_pow_two_mul`, `GaussianInt.hurwitzScaleSeq`, `GaussianInt.strictMono_hurwitzScaleSeq`, `GaussianInt.tendsto_hurwitzScaleSeq`: strictly increasing divergent sequence of coprime approximants and positive powers $\|q_k\|^d$.
- `GaussianInt.card_le_of_linf_separated_rect`, `GaussianInt.card_le_of_norm_separated_rect`: $\ell_\infty$- and Euclidean-separated planar rectangle packing bounds.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Schmidt 1975](https://doi.org/10.1007/bf02392098), *Diophantine approximation of complex numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Conductor Suborders and Imaginary Quadratic Orders

`PaperLib.NumberTheory.Zsqrtd.ImaginaryOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/ImaginaryOrder.lean) · 139 public theorems · 20 definitions · 1,017 lines

Arithmetic and factorization foundations of quadratic suborders and imaginary quadratic orders:

1. **Conductor suborders of `ℤ√d`**: `PaperLib.Zsqrtd.orderEmbedding`, `PaperLib.Zsqrtd.conductorSubring`, `PaperLib.Zsqrtd.conductorUnitSubgroup`, and `PaperLib.Zsqrtd.conductorUnitIndex`.
2. **Imaginary quadratic orders**: domain and `WfDvdMonoid` structures (for `QuadraticAlgebra ℤ` and `ℤ√d`), `PaperLib.QuadraticAlgebra.OmegaOrder`, `PaperLib.QuadraticAlgebra.ImaginaryOrder`, equivalences with `QuadraticAlgebra ℤ` and `ℤ√(n ^ 2 * d)`, class number one bridge, and `normGen` identities.
3. **Norm bounds and inert primes**: norm lower bounds, irreducibility of small primes, and failure of unique factorization in `ℤ√d` for $d < -2$.

**Main declarations**

- `PaperLib.Zsqrtd.orderEmbedding`, `PaperLib.Zsqrtd.conductorSubring`, `PaperLib.Zsqrtd.range_orderEmbedding`, `PaperLib.Zsqrtd.sqrtd_mem_conductorSubring_iff`, `PaperLib.Zsqrtd.conductorUnitSubgroup`, `PaperLib.Zsqrtd.conductorUnitIndex`, `PaperLib.Zsqrtd.unitOfNormEqOne`.
- `PaperLib.QuadraticAlgebra.isUnit_iff_norm_eq_one_of_discr_nonpos`, `PaperLib.QuadraticAlgebra.isDomain_of_discr_neg`, `PaperLib.QuadraticAlgebra.wfDvdMonoid_of_discr_neg`, `PaperLib.QuadraticAlgebra.irreducible_of_prime_norm`.
- `PaperLib.QuadraticAlgebra.OmegaOrder`, `PaperLib.QuadraticAlgebra.OmegaOrder.toMaximal`, `PaperLib.QuadraticAlgebra.ImaginaryOrder`, `PaperLib.QuadraticAlgebra.ImaginaryOrder.equivOmega`, `PaperLib.QuadraticAlgebra.ImaginaryOrder.equivZsqrtd`, `PaperLib.QuadraticAlgebra.ImaginaryOrder.toMaximal`, `PaperLib.QuadraticAlgebra.ImaginaryOrder.classNumber_eq_one_iff_uniqueFactorizationMonoid`, `PaperLib.QuadraticAlgebra.ImaginaryOrder.paramA`, `PaperLib.QuadraticAlgebra.ImaginaryOrder.paramB`, `PaperLib.QuadraticAlgebra.ImaginaryOrder.absDiscr`, `PaperLib.QuadraticAlgebra.ImaginaryOrder.normGen`.
- `PaperLib.Zsqrtd.isDomain_iff_not_isSquare`, `PaperLib.Zsqrtd.isDomain_of_lt_zero`, `PaperLib.Zsqrtd.norm_pos_iff_of_neg`, `PaperLib.Zsqrtd.neg_le_norm_of_im_ne_zero`, `PaperLib.Zsqrtd.irreducible_intCast_of_prime_of_lt_neg`, `PaperLib.Zsqrtd.not_uniqueFactorizationMonoid_of_prime_dvd_sq_sub`, `PaperLib.Zsqrtd.not_uniqueFactorizationMonoid_of_lt_neg_two`, `PaperLib.QuadraticAlgebra.ImaginaryOrder.one_sub_le_four_mul_norm_of_im_ne_zero`, `PaperLib.QuadraticAlgebra.ImaginaryOrder.irreducible_intCast_of_prime_of_lt`.

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Stark 1967](https://doi.org/10.1307/mmj/1028999653), *A complete determination of the complex quadratic fields of class-number one*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Integral Closure, Multiplicative Normsets, and Dedekind Ideal Factorizations

`PaperLib.NumberTheory.Zsqrtd.Normset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/Normset.lean) · 54 public theorems · 10 definitions · 780 lines

This module characterizes integral closure for imaginary quadratic orders, constructs the signed and unsigned multiplicative normsets of $\mathbb{Z}[\sqrt{d}]$ with bridges to `𝓞 K`, establishes small-norm bounds and a non-unique normset factorization counterexample, and proves prime-ideal factor identification lemmas in Dedekind domains:

- **Integral closure**: `PaperLib.QuadraticAlgebra.isIntegrallyClosed_of_forall_dvd`, integral closure of `ImaginaryOrder 1 d`, `OmegaOrder 1 d`, and `ℤ√d` for squarefree $d < 0$, `PaperLib.QuadraticAlgebra.ImaginaryOrder.isIntegrallyClosed_iff_eq_one`, and `PaperLib.Zsqrtd.isDedekindDomain_of_neg_of_squarefree`.
- **Normsets and `𝓞 K` bridges**: `PaperLib.NumberField.RingOfIntegers.natNormset`, `PaperLib.Zsqrtd.normset`, `PaperLib.Zsqrtd.natNormset`, `PaperLib.Zsqrtd.basisInt`, `PaperLib.Zsqrtd.algebraNorm_eq_norm`, `PaperLib.Zsqrtd.normsetMulEquivNatNormset`, and `PaperLib.Zsqrtd.normsetMulEquivRingOfIntegersNatNormset`.
- **Small norms, non-unique normset factorization, and ideal factorizations**: `PaperLib.Zsqrtd.im_eq_zero_of_norm_lt_neg`, `PaperLib.Zsqrtd.norm_eq_re_sq_of_norm_lt_neg`, `PaperLib.Zsqrtd.isSquare_of_mem_normset_of_lt_neg`, `PaperLib.Zsqrtd.not_uniqueFactorizationMonoid_normset_neg_fourteen`, `PaperLib.Zsqrtd.span_singleton_mul_map_starRingAut`, `PaperLib.Ideal.eq_or_eq_of_mul_eq_mul_prime`, `PaperLib.Ideal.eq_or_eq_of_mul_eq_mul_mul_prime`, and `PaperLib.Ideal.eq_or_eq_of_mul_eq_mul_sq_prime`.

**Main declarations**

- `PaperLib.Zsqrtd.not_isIntegrallyClosed_order`, `PaperLib.QuadraticAlgebra.starAlgEquiv_trans_self`, `PaperLib.QuadraticAlgebra.isIntegrallyClosed_of_forall_dvd`, `PaperLib.QuadraticAlgebra.ImaginaryOrder.isIntegrallyClosed_one_of_squarefree`, `PaperLib.QuadraticAlgebra.ImaginaryOrder.isIntegrallyClosed_iff_eq_one`, `PaperLib.Zsqrtd.isIntegrallyClosed_of_neg_of_squarefree`, `PaperLib.Zsqrtd.isDedekindDomain_of_neg_of_squarefree`.
- `PaperLib.NumberField.RingOfIntegers.natNormMonoidWithZeroHom`, `PaperLib.NumberField.RingOfIntegers.natNormset`, `PaperLib.Zsqrtd.normMonoidWithZeroHom`, `PaperLib.Zsqrtd.normset`, `PaperLib.Zsqrtd.natNormMonoidWithZeroHom`, `PaperLib.Zsqrtd.natNormset`, `PaperLib.Zsqrtd.normsetMulEquivNatNormset`, `PaperLib.Zsqrtd.normsetMulEquivRingOfIntegersNatNormset`.
- `PaperLib.Zsqrtd.basisInt`, `PaperLib.Zsqrtd.algebraNorm_eq_norm`, `PaperLib.Zsqrtd.natNormset_eq_of_ringEquiv`.
- `PaperLib.Zsqrtd.im_eq_zero_of_norm_lt_neg`, `PaperLib.Zsqrtd.norm_eq_re_sq_of_norm_lt_neg`, `PaperLib.Zsqrtd.isSquare_of_mem_normset_of_lt_neg`, `PaperLib.Zsqrtd.not_uniqueFactorizationMonoid_normset_neg_fourteen`, `PaperLib.Zsqrtd.span_singleton_mul_map_starRingAut`, `PaperLib.Ideal.eq_or_eq_of_mul_eq_mul_prime`, `PaperLib.Ideal.eq_or_eq_of_mul_eq_mul_mul_prime`, `PaperLib.Ideal.eq_or_eq_of_mul_eq_mul_sq_prime`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Dickson Polynomials, Quadratic Unit Weil Heights, and Real Quadratic Regulators

`PaperLib.NumberTheory.Zsqrtd.PellUnitHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/PellUnitHeight.lean) · 85 public theorems · 9 definitions · 884 lines

Flags: 3 formalization caveats

Building on `PaperLib.NumberTheory.Zsqrtd.SignedPell`, this module formalizes:

1. **Dickson coefficients and signed Pell polynomials**: explicit expansions of $D_k(X, a)$, signed Pell polynomials $P_k^\varepsilon(X)$ with $2 P_k^\varepsilon(X) = D_k(2 X, \varepsilon)$ and $P_k^{\varepsilon(d)}(x_1(d)) = x_k(d)$, and doubling, tripling, parity, $2$-adic valuation, and odd-multiple divisibility laws for `Pell.pellX` and `Pell.pellY`.
2. **Algebraic integrality, quadratic degree, and Weil heights**: unit structure in `integralClosure ℤ ℝ`, quadratic degree $[\mathbb{Q}(\delta) : \mathbb{Q}] = 2$, and canonical height `NumberField.absLogHeight₁ δ = Real.log δ / 2` for real quadratic units, specialized to `Pell.fundUnit` and `Real.goldenRatio` with biquadratic degree bounds.
3. **Real quadratic $\pm 4$ Pell equations and regulators**: solutions to $m^2 - d n^2 = \pm 4$, minimal positive coordinates `Pell.minPellFourM` and `Pell.minPellFourN`, order fundamental unit `Pell.quadraticFundamentalUnit` and regulator `Pell.quadraticRegulator`, existence for nonsquares and `Int.IsFundamentalDiscr`, and universal logarithmic lower bounds.

**Main declarations**

- `Pell.dicksonBinomCoeff`, `Pell.signedPellPoly`, `Pell.dickson_one_eq_sum_dicksonBinomCoeff`, `Pell.dickson_one_rat_eq_sum`, `Pell.two_mul_signedPellPoly_eq_dickson_comp`, `Pell.eval_signedPellPoly_fundX`, `Pell.pellX_dvd_pellX_odd_mul`, `Pell.padicValInt_two_pellX_three_mul`: Dickson expansions, signed Pell polynomials, odd-multiple divisibility, and $2$-adic valuation invariance under tripling.
- `Pell.isIntegral_int_of_quadratic_unit`, `Pell.isUnit_integralClosure_of_quadratic_unit`, `Pell.finrank_adjoin_of_quadratic_unit`, `Pell.absLogHeight₁_of_quadratic_unit`, `Pell.irrational_fundUnit`, `Pell.absLogHeight₁_fundUnit`, `Pell.absLogHeight₁_goldenRatio`, `Pell.fundUnit_zpow_mul_goldenRatio_zpow_ne_intCast`, `Pell.finrank_adjoin_fundUnit_goldenRatio_le_four`: algebraic unit structure, field degrees, and canonical `NumberField.absLogHeight₁` evaluations.
- `Pell.IsPosPellFourSol`, `Pell.IsNegPellFourSol`, `Pell.IsPellFourSol`, `Pell.minPellFourM`, `Pell.minPellFourN`, `Pell.quadraticFundamentalUnit`, `Pell.quadraticRegulator`, `Pell.exists_isPellFourSol_of_isFundamentalDiscr`, `Pell.half_log_sub_log_two_lt_quadraticRegulator`, `Pell.quadraticRegulator_ge_half_sub_mul_log`: $\pm 4$ Pell equations, minimal positive solutions, and universal regulator lower bounds.

**Sources**: [Jacobson & Williams 2008](https://doi.org/10.1007/978-0-387-84923-2), *Solving the Pell Equation*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Chou, Gomez-Calderon & Mullen 1988](https://doi.org/10.1016/0022-314x(88)90006-6), *Value sets of Dickson polynomials over finite fields*; [Bhargava & Zieve 1999](https://doi.org/10.1006/ffta.1998.0221), *Factoring Dickson Polynomials over Finite Fields*


### Norm-Euclidean Division on Real Quadratic Rings $\mathbb{Z}[\sqrt{d}]$ ($2 \le d \le 3$)

`PaperLib.NumberTheory.Zsqrtd.RealEuclidean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/RealEuclidean.lean) · 11 public theorems · 3 definitions · 200 lines

Flags: 1 formalization caveat

Extending `PaperLib.NumberTheory.Zsqrtd.GaussDivision` from negative radicands $-2 \le d < 0$ to the real quadratic integer rings $\mathbb{Z}[\sqrt{d}]$ with $2 \le d \le 3$ (specifically $d \in \{2, 3\}$), this module establishes nondegeneracy of the algebraic norm for nonsquare radicands, defines signed nearest-integer Euclidean division on $\mathbb{Z}[\sqrt{d}]$, proves strict decay of $|\mathrm{Nm}(r)|$ under division, and constructs explicit `EuclideanDomain`, `UniqueFactorizationMonoid`, and `IsPrincipalIdealRing` witnesses under standard Lean axioms.

**Main declarations**

- `Zsqrtd.norm_ne_zero_of_not_isSquare`: nonvanishing of $z.\mathrm{norm}$ for $z \ne 0$ when $d$ is not a square in $\mathbb{Z}$.
- `Zsqrtd.signedNearestDiv`, `Zsqrtd.signedNearestMod`: signed nearest-integer Euclidean quotient and remainder on $\mathbb{Z}[\sqrt{d}]$ handling both positive and negative divisor norms.
- `Zsqrtd.natAbs_norm_signedNearestMod_lt`: strict norm inequality $|\mathrm{Nm}(\mathrm{signedNearestMod}(x, y))| < |\mathrm{Nm}(y)|$ for $2 \le d \le 3$ and $y \ne 0$.
- `Zsqrtd.euclideanDomainOfTwoLeLeThree`, `Zsqrtd.uniqueFactorizationMonoid_of_two_le_le_three`, `Zsqrtd.isPrincipalIdealRing_of_two_le_le_three`: explicit norm-Euclidean domain structure and UFD/PID consequences on $\mathbb{Z}[\sqrt{d}]$ for $2 \le d \le 3$.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Motzkin 1949](https://doi.org/10.1090/s0002-9904-1949-09344-8), *The Euclidean algorithm*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Signed Pell Equations, Fundamental Units, and Archimedean Bounds

`PaperLib.NumberTheory.Zsqrtd.SignedPell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/SignedPell.lean) · 108 public theorems · 10 definitions · 896 lines

Flags: 2 formalization caveats

This module formalizes the signed Pell equation $x^2 - d y^2 = \pm 1$ for nonsquare integers $d \ge 2$, its bridge to the unit group of $\mathbb{Z}[\sqrt{d}]$, the canonical minimal positive signed Pell solution and real quadratic fundamental unit, the complete power parameterization of positive integer solutions, and Binet-type closed forms with archimedean deviation and golden-ratio comparison bounds.

**Main declarations**

- `Pell.IsSignedPellSolution`, `Zsqrtd.isUnit_iff_isSignedPellSolution`: solutions $(x, y) \in \mathbb{Z}^2$ to $x^2 - d y^2 = \pm 1$ and characterization of units in $\mathbb{Z}[\sqrt{d}]$.
- `Pell.ExistsPosSignedPellNat`, `Pell.fundX`, `Pell.fundY`, `Pell.fundSign`, `Pell.fundZsqrtd`, `Pell.fundUnit`, `Pell.fundConj`: minimal positive signed Pell solution $(x_1, y_1)$, norm sign $\varepsilon$, element $z_1 \in \mathbb{Z}[\sqrt{d}]$, fundamental unit $\delta$, and $\eta$.
- `Pell.pellX`, `Pell.pellY`, `Pell.isSignedPellSolution_pos_iff_exists_pell`, `Pell.isFundamental_fund_of_fundSign_eq_one`, `Pell.isFundamental_pell_two_of_fundSign_eq_neg_one`: $k$-th nonnegative signed Pell solution $(x_k, y_k) = (\mathrm{re}(z_1^k), \mathrm{im}(z_1^k))$, complete parameterization of positive signed Pell solutions, and exact bridge to `Pell.IsFundamental`.
- `Pell.abs_two_mul_pellX_sub_fundUnit_pow`, `Pell.fundUnit_pow_pred_le_two_mul_pellX`, `Pell.one_add_sqrt_two_le_fundUnit`, `Pell.goldenRatio_rpow_three_halves_lt_fundUnit`, `Pell.fundUnit_pow_div_goldenRatio_sq_le_pellX`, `Pell.pellX_lt_fundUnit_pow_div_goldenRatio`: archimedean deviation identities, exponential bounds, and golden-ratio comparison bounds.

**Sources**: [Jacobson & Williams 2008](https://doi.org/10.1007/978-0-387-84923-2), *Solving the Pell Equation*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Jacobi's Two-Square Representation Formula and Divisor-Count Parity

`PaperLib.NumberTheory.Zsqrtd.TwoSquareCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Zsqrtd/TwoSquareCounting.lean) · 34 public theorems · 10 definitions · 1,430 lines

Exact lattice-point counts on `GaussianInt.normShellFinset` (`r₂(n) = #{z ∈ ℤ[i] | Nm(z) = n}`) and parity applications to sums of two and three squares, proved under standard Lean axioms:

1. **The modulo-$4$ quadratic character (`GaussianInt.chiFour`)**: non-principal Dirichlet character modulo $4$ with full congruence, parity, and multiplicativity API.
2. **Twisted divisor sum (`GaussianInt.chiFourDivisorSum`)**: $D_{\chi_4}(n) = \sum_{d \mid n} \chi_4(d)$, dyadic invariance $D_{\chi_4}(2n) = D_{\chi_4}(n)$, coprime multiplicativity, prime-power evaluations, vanishing when a prime $q \equiv 3 \pmod 4$ appears to an odd exponent, and product formula $\prod_{p \equiv 1 \pmod 4} (v_p(n) + 1)$.
3. **Jacobi's two-square formula**: dyadic shell invariance `GaussianInt.card_normShellFinset_two_mul`, odd-shell count via `Associates GaussianInt`, the exact formula `GaussianInt.card_normShellFinset_eq_four_mul` ($r_2(n) = 4\,D_{\chi_4}(n)$ for all $n \ne 0$), and concrete shell evaluations at $n \in \{1, 2, 5, 10, 15, 25\}$.
4. **Divisor-count parity applications**: `Nat.odd_sigma_zero_iff` ($\tau(n)$ is odd iff $n$ is a square), `Nat.half_sigma_zero_modEq_two_of_mod_four_eq_one`, and `Nat.four_dvd_sum_sigma_zero_sub_sq_of_mod_four_eq_two` ($4 \mid \sum_{1 \le k, k^2 < N} \tau(N - k^2)$ when $N \equiv 2 \pmod 4$ is not a sum of two squares).

**Main declarations**

- `GaussianInt.chiFour`, `GaussianInt.chiFour_def`, `GaussianInt.chiFour_zero`, `GaussianInt.chiFour_one`, `GaussianInt.chiFour_two`, `GaussianInt.chiFour_three`, `GaussianInt.chiFour_even`, `GaussianInt.chiFour_mod_four`, `GaussianInt.chiFour_mul`.
- `GaussianInt.chiFourDivisorSum`, `GaussianInt.chiFourDivisorSum_def`, `GaussianInt.chiFourDivisorSum_zero`, `GaussianInt.chiFourDivisorSum_one`, `GaussianInt.chiFourDivisorSum_two_mul`, `GaussianInt.chiFourDivisorSum_mul_of_coprime`, `GaussianInt.chiFourDivisorSum_prime_pow_two`, `GaussianInt.chiFourDivisorSum_prime_pow_mod_four_eq_one`, `GaussianInt.chiFourDivisorSum_prime_pow_mod_four_eq_three`, `GaussianInt.chiFourDivisorSum_eq_zero_of_odd_factorization`, `GaussianInt.chiFourDivisorSum_eq_prod_of_even_factorization`.
- `GaussianInt.card_normShellFinset_two_mul`, `GaussianInt.card_normShellFinset_odd`, `GaussianInt.card_normShellFinset_eq_four_mul`, `GaussianInt.card_normShellFinset_one`, `GaussianInt.card_normShellFinset_two`, `GaussianInt.card_normShellFinset_five`, `GaussianInt.card_normShellFinset_ten`, `GaussianInt.card_normShellFinset_fifteen`, `GaussianInt.card_normShellFinset_twentyFive`.
- `Nat.odd_sigma_zero_iff`, `Nat.half_sigma_zero_modEq_two_of_mod_four_eq_one`, `Nat.four_dvd_sum_sigma_zero_sub_sq_of_mod_four_eq_two`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


