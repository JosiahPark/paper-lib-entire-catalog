# Quadratic Form

Area `PaperLib.NumberTheory.QuadraticForm` of DeepMind's PaperLib: 46 modules, 1,325 public theorems, 237 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinaryRepresentation/Defs` | 69 | Representation Shells, Prime-Norm Forms, and Modular Invariance |
| `BinaryRepresentation/DivisorSum` | 6 | Jacobi's Two-Square Formula, Eisenstein's Norm Formula, and Sharpness Witnesses |
| `BinaryRepresentation/Prime` | 15 | Prime-Norm Forms, Cox's Prime Representation Formula, and Class Sums |
| `EichlerTypeNumber` | 16 | Eichler Type Number Sums for Definite Quaternion Orders of Squarefree Level |
| `FourSquares/HurwitzShell` | 17 | Prime and Composite Norm Shells in the Hurwitz Maximal Quaternion Order |
| `FourSquares/Jacobi` | 14 | Jacobi's Four-Square Theorem and Two-Square Cauchy Convolution |
| `GaussComposition` | 58 | United Composition, Ambiguous Reduced Forms, and Genus Two-Torsion |
| `GlobalSquareSum/LeepWadsworth` | 23 | Leep--Wadsworth Prime Approximation Modulo Squares |
| `GlobalSquareSum/LevelPythagoras` | 56 | Global Level, Pythagoras Number, and Siegel's Four-Square Theorem |
| `GlobalSquareSum/SingularSquareClass` | 64 | Singular Square Classes and Local Hilbert-Symbol Orthogonality Counts |
| `HasseMinkowski` | 32 | Witt Ring Local-Global Injectivity and the Weak Hasse–Minkowski Theorem |
| `HermiteFifteen` | 33 | Hermite Reduction at Discriminant Fifteen and Binary Norm Sums |
| `HurwitzModified` | 24 | Modified Hurwitz Class Numbers and Prime-Square Scaling |
| `Idoneal` | 73 | Euler's Idoneal Numbers and Symmetric Pairwise Forms |
| `Legendre` | 15 | Legendre's Ternary Quadratic Theorem |
| `LipschitzQuaternion` | 153 | Lipschitz Integer Quaternions, Functoriality, and Dyadic Norm Congruences |
| `LocalClassRealization` | 6 | Singular Prime and Local Square-Class Realization over Number Fields |
| `MaximalQuaternionOrder/Eisenstein` | 71 | The Eisenstein Maximal Quaternion Order |
| `MaximalQuaternionOrder/Hurwitz` | 60 | The Hurwitz Maximal Quaternion Order |
| `MaximalQuaternionOrder/PrimeShell` | 3 | Prime Norm-Shell Orbits and Counts in the Eisenstein Quaternion Order |
| `MeanSquare/AmbiguousCount` | 16 | General Ambiguous Reduced Form Count and Müller's Conductor Recurrence |
| `MeanSquare/Asymptotics` | 5 | Unconditional Mean-Square Asymptotics for Gaussian and Eisenstein Binary Quadratic Forms |
| `MeanSquare/BinaryAsymptotic` | 5 | Unconditional Binary Mean-Square Asymptotic (W. Müller's Theorem for `m = 2`) |
| `MeanSquare/ConductorDescent` | 7 | Conductor Descent for Primitive Binary Quadratic Forms |
| `MeanSquare/Convolution` | 13 | Quadratic Character Convolutions and Square-Support Corrections |
| `MeanSquare/Defs` | 50 | Quadratic Form Half-Gram Representations and Müller's Multiplicative Factor |
| `MeanSquare/EllipseLattice` | 8 | Elementary Ellipse Lattice Point Counting with Congruences |
| `MeanSquare/Epstein` | 5 | Epstein Zeta Higher Moments and Convergence |
| `MeanSquare/HyperbolaBounds` | 5 | Hyperbola Mean-Square Bounds for Character-Twisted Divisor Functions |
| `MeanSquare/HyperbolaEngine` | 28 | Hyperbola Mean-Square Engine, Square-Möbius Corrections, and Chebyshev Identity |
| `MeanSquare/IdealReprBijection` | 6 | Representation-Ideal Bijection and Prime Splitting in Quadratic Orders |
| `MeanSquare/MullerPillar` | 10 | W. Müller's Mean-Square Theorem for Quadratic Form Representation Numbers |
| `MeanSquare/RankinConvolution` | 10 | Picard-Character Ideal-Norm Coefficients and Global Rankin–Selberg Convolution |
| `Meyer` | 33 | Hasse–Minkowski Isotropy, Meyer's Theorem, and Indefinite Integral Forms |
| `PartialDualLattice` | 60 | Atkin–Lehner Partial Dualization, Scaled Inverse Gram Matrices, and Lattice Characters |
| `TernaryDiagonal/Defs` | 25 | Diagonal Ternary Quadratic Forms: Definitions, Identities, and Binary Refinements |
| `TernaryDiagonal/Dickson` | 14 | Dickson's Exceptional Sets for Diagonal Ternary Quadratic Forms |
| `TernaryDiagonal/Holzer` | 13 | Holzer's Theorem and Finite-Box Decidability for Diagonal Ternary Conics |
| `TernaryDiagonal/Reduction` | 2 | Hermite Determinant-$3$ Ternary Reduction |
| `TernaryIntegral/Basic` | 77 | Integral Ternary Quadratic Forms |
| `TernaryIntegral/GenusLocalGlobal` | 3 | Primitive Genus Local–Global Principle for Integral Lattices and Ternary Forms |
| `TernaryIntegral/ThreeFiveFifteen` | 18 | The Determinant-225 Two-Class Genus of `3x² + 5y² + 15z²` |
| `ThreeSquares/Defs` | 33 | Three-Square Exceptional Numbers and the Dyadic Local Obstruction |
| `ThreeSquares/GaussLegendre` | 32 | The Gauss–Legendre Three-Square Theorem |
| `ThreeSquares/Reduction` | 24 | Hermite Unimodular Ternary Reduction |
| `UniversalMixedSums` | 15 | Universal Mixed Sums and Binary Quadratic Norm Sums |

### Representation Shells, Prime-Norm Forms, and Modular Invariance

`PaperLib.NumberTheory.QuadraticForm.BinaryRepresentation.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/BinaryRepresentation/Defs.lean) · 69 public theorems · 12 definitions · 525 lines

Flags: 1 formalization caveat

Core definitions and basic invariance properties for representation numbers of integral binary quadratic forms on `TauCeti.BinaryQuadraticForm ℤ`: finite search boxes and representation shells, discriminant parameters and norm polynomials, modular root finsets and prime-norm forms, imaginary quadratic order unit counts and automorph stabilizer bounds, bounding-box completeness for positive definite forms, and `SL(2, ℤ)` and reflection invariance.

**Main declarations**

- `TauCeti.BinaryQuadraticForm.reprBound`, `TauCeti.BinaryQuadraticForm.searchBox`, `TauCeti.BinaryQuadraticForm.reprShell`, `TauCeti.BinaryQuadraticForm.reprCount`: bounding radius `B_f(n)`, search box, representation shell `R_f(n)`, and representation number `r_f(n)`.
- `TauCeti.BinaryQuadraticForm.discrParity`, `TauCeti.BinaryQuadraticForm.discrParam`, `TauCeti.BinaryQuadraticForm.normPoly`, `TauCeti.BinaryQuadraticForm.modRootFinset`, `TauCeti.BinaryQuadraticForm.primeNormForm`, `TauCeti.BinaryQuadraticForm.equivModRootFinset`, `TauCeti.BinaryQuadraticForm.orderUnitCount`: discriminant parameters, norm polynomial `f_D(r)`, modular root finset `Z_D(p)`, prime-norm form `P_{D,p,r}`, properly equivalent root subset `Z_f^{eq}(p)`, and imaginary quadratic unit count `w(D)`.
- `TauCeti.BinaryQuadraticForm.card_stabilizer_of_isPrimitive`, `TauCeti.BinaryQuadraticForm.finite_stabilizer_of_discrim_lt_zero`, `TauCeti.BinaryQuadraticForm.card_stabilizer_eq_orderUnitCount_primPart`, `TauCeti.BinaryQuadraticForm.card_stabilizer_le_six`: automorph stabilizer order, finiteness, and universal bound `≤ 6` for forms of negative discriminant.
- `TauCeti.BinaryQuadraticForm.mem_searchBox_of_eval_eq`, `TauCeti.BinaryQuadraticForm.mem_reprShell_iff_of_posDef`, `TauCeti.BinaryQuadraticForm.eval_eq_zero_iff_of_posDef`, `TauCeti.BinaryQuadraticForm.reprCount_zero_of_posDef`, `TauCeti.BinaryQuadraticForm.reprCount_smul`, `TauCeti.BinaryQuadraticForm.reprCount_reflected`: bounding-box completeness and modular and reflection invariance for positive definite forms.

**Literature-linked results**

- *theorem, close match* — SL₂(ℤ)-invariance of representation numbers, search-box finiteness, and modular root characterizations for binary quadratic forms. (69 declarations; Cox 2013; Hardy & Wright 2008)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Jacobi's Two-Square Formula, Eisenstein's Norm Formula, and Sharpness Witnesses

`PaperLib.NumberTheory.QuadraticForm.BinaryRepresentation.DivisorSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/BinaryRepresentation/DivisorSum.lean) · 6 public theorems · 6 definitions · 650 lines

Jacobi's two-square divisor-sum formula for `x² + y²` and Eisenstein's norm divisor-sum formula for `x² + x y + y²`, proved via Euclidean factorization in the rings of Gaussian and Eisenstein integers `QuadraticAlgebra ℤ (-1) b` (`b ∈ {0, 1}`), together with concrete non-vacuity and sharpness witnesses on `TauCeti.BinaryQuadraticForm ℤ`.

**Main declarations**

- `TauCeti.BinaryQuadraticForm.reprCount_mk_one_zero_one`: Jacobi's two-square formula `r_{[1,0,1]}(n) = 4 * ∑ d ∈ n.divisors, kroneckerSym (-4) d` for `n ≥ 1`.
- `TauCeti.BinaryQuadraticForm.reprCount_mk_one_one_one`: Eisenstein's norm divisor-sum formula `r_{[1,1,1]}(n) = 6 * ∑ d ∈ n.divisors, kroneckerSym (-3) d` for `n ≥ 1`.
- `TauCeti.BinaryQuadraticForm.reprCount_mk_one_zero_one_five_and_three`, `TauCeti.BinaryQuadraticForm.reprCount_mk_one_one_one_seven_and_two`, `TauCeti.BinaryQuadraticForm.reprCount_mk_two_two_two_two_and_three`, `TauCeti.BinaryQuadraticForm.equivModRootFinset_mk_one_zero_one_five_and_three`: concrete split/inert, universal-bound (`12`), imprimitive-bound (`6`), and modular-root non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Jacobi's two-square divisor-sum formula for x² + y² and Eisenstein's norm divisor-sum formula for x² + xy + y². (6 declarations; Cox 2013; Buell 1989)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*


### Prime-Norm Forms, Cox's Prime Representation Formula, and Class Sums

`PaperLib.NumberTheory.QuadraticForm.BinaryRepresentation.Prime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/BinaryRepresentation/Prime.lean) · 15 public theorems · 1 definitions · 414 lines

Prime-norm binary quadratic forms, Cox's formula relating prime representation numbers `r_f(p)` to stabilizer orders and properly equivalent modular roots, modular root counts via Kronecker symbols, the Dirichlet--Weber class-sum identity over `primitiveReducedForms`, and universal prime representation bounds (`≤ 6` and `≤ 12`) on `TauCeti.BinaryQuadraticForm ℤ`.

**Main declarations**

- `TauCeti.BinaryQuadraticForm.discrim_primeNormForm`, `TauCeti.BinaryQuadraticForm.a_pos_primeNormForm`, `TauCeti.BinaryQuadraticForm.isPrimitive_primeNormForm`: discriminant, positivity, and primitivity of the prime-norm form `P_{D,p,r}`.
- `TauCeti.BinaryQuadraticForm.reprCount_prime_eq_card_stabilizer_mul`, `TauCeti.BinaryQuadraticForm.reprCount_prime_of_isPrimitive`: Cox's prime representation formula `r_f(p) = |Stab(f)| * |Z_f^{eq}(p)|` and its primitive specialization `w(D) * |Z_f^{eq}(p)|`.
- `TauCeti.BinaryQuadraticForm.card_modRootFinset_le_one_of_dvd`, `TauCeti.BinaryQuadraticForm.card_modRootFinset_of_not_dvd`, `TauCeti.BinaryQuadraticForm.card_modRootFinset_le_two`: modular root counts `|Z_D(p)|` in terms of `1 + kroneckerSym D p`.
- `TauCeti.BinaryQuadraticForm.sum_primitiveReducedForms_reprCount_eq`, `TauCeti.BinaryQuadraticForm.sum_primitiveReducedForms_reprCount_of_discrim_eq`: the Dirichlet--Weber class-sum identity over primitive reduced forms.
- `TauCeti.BinaryQuadraticForm.reprCount_prime_le_card_stabilizer_of_dvd`, `TauCeti.BinaryQuadraticForm.reprCount_prime_le_six_of_dvd`, `TauCeti.BinaryQuadraticForm.reprCount_prime_eq_zero_of_not_isPrimitive`, `TauCeti.BinaryQuadraticForm.reprCount_prime_le_six_of_not_isPrimitive`, `TauCeti.BinaryQuadraticForm.reprCount_prime_le_twelve`: ramified, imprimitive, and universal prime representation bounds.

**Literature-linked results**

- *theorem, exact match* — Cox's prime representation formula, Kronecker-symbol modular root counts, and the Dirichlet–Weber class-sum identity over reduced forms. (15 declarations; Cox 2013; Ireland & Rosen 1990)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Eichler Type Number Sums for Definite Quaternion Orders of Squarefree Level

`PaperLib.NumberTheory.QuadraticForm.EichlerTypeNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/EichlerTypeNumber.lean) · 16 public theorems · 6 definitions · 889 lines

Defines the parity-stratified divisor sets $\mathcal{D}_{\mathrm{odd}}(N)$ and $\mathcal{D}_{\mathrm{even}}(N)$, the weighted modified Hurwitz class-number sums $A_N(n), B_N(n), C_N(n)$, and the Li--Skoruppa--Zhou Eichler-order type number formula $T_{N, F}$ for definite quaternion orders of squarefree level. Evaluates the closed-form expressions for $A_N(4), 2 B_N(0), 2 B_N(3), B_N(4d), C_N(8d), C_N(8)$, proves the algebraic type-number identity for odd squarefree $N$, and records concrete evaluations of $H^{(N_1, N_2)}(D)$.

**Main definitions**

- `PaperLib.NumberTheory.QuadraticForm.oddPrimeFactorDivisors`, `PaperLib.NumberTheory.QuadraticForm.evenPrimeFactorDivisors`: divisors of $N$ with odd or even number of distinct prime factors.
- `PaperLib.NumberTheory.QuadraticForm.typeSumA`, `PaperLib.NumberTheory.QuadraticForm.typeSumB`, `PaperLib.NumberTheory.QuadraticForm.typeSumC`, `PaperLib.NumberTheory.QuadraticForm.lszTypeNumber`: weighted class-number sums and Li--Skoruppa--Zhou Eichler-order type number expression $T_{N, F}$.

**Main results**

- `PaperLib.NumberTheory.QuadraticForm.typeSumA_four`, `PaperLib.NumberTheory.QuadraticForm.two_mul_typeSumB_zero`, `PaperLib.NumberTheory.QuadraticForm.two_mul_typeSumB_three`, `PaperLib.NumberTheory.QuadraticForm.typeSumB_four_mul`, `PaperLib.NumberTheory.QuadraticForm.typeSumC_eight`, `PaperLib.NumberTheory.QuadraticForm.typeSumC_eight_mul`, `PaperLib.NumberTheory.QuadraticForm.typeNumberFormula_sum_eq`: closed forms and algebraic type-number identity for odd squarefree $N$.
- `PaperLib.NumberTheory.QuadraticForm.modifiedHurwitzClassNumber_seven_one_100`, `PaperLib.NumberTheory.QuadraticForm.modifiedHurwitzClassNumber_two_one_4`, `PaperLib.NumberTheory.QuadraticForm.modifiedHurwitzClassNumber_three_one_12`, `PaperLib.NumberTheory.QuadraticForm.modifiedHurwitzClassNumber_two_one_0`, `PaperLib.NumberTheory.QuadraticForm.modifiedHurwitzClassNumber_two_three_27`: concrete evaluations of modified Hurwitz class numbers.

**Literature-linked results**

- *theorem, close match* — Divisor-partition identities, Möbius/level specializations, and rationality/integrality properties of definite Eichler type number sums. (16 declarations; Voight 2021; Zagier 1975)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Zagier 1975](https://openalex.org/W182119968), *Nombres de classes et formes modulaires de poids 3/2*


### Prime and Composite Norm Shells in the Hurwitz Maximal Quaternion Order

`PaperLib.NumberTheory.QuadraticForm.FourSquares.HurwitzShell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/FourSquares/HurwitzShell.lean) · 17 public theorems · 11 definitions · 1,004 lines

This module develops right Bézout greatest common divisors and exact prime and composite norm-shell cardinality formulas in the Hurwitz maximal quaternion order `HurwitzQuaternion` under standard Lean axioms:

1. **Hurwitz divisibility, right GCDs, and prime right-factor orbits**: `HurwitzQuaternion.CoordDvd`, right Bézout GCDs `HurwitzQuaternion.exists_right_gcd_bezout`, left `normShell 1`-orbit characterization `HurwitzQuaternion.exists_normShell_orbit_of_prime_dvd_normSq`, and the `24`-element prime right-factor count `HurwitzQuaternion.card_normShell_filter_coordDvd_mul_star`.
2. **Prime Hurwitz norm shells**: `(normShell 2).card = 24` (`HurwitzQuaternion.card_normShell_two`) and `(normShell p).card = 24 * (p + 1)` for every odd prime `p` (`HurwitzQuaternion.card_normShell_of_odd_prime`), proved via the `ZMod p` splitting `ℍ[ZMod p] ≃ M₂(ZMod p)`.
3. **Composite Hurwitz norm shells**: fiber counting over `(w, π) ↦ (w * π, π)` yields `(normShell (2 * m)).card = (normShell m).card` for all `m : ℕ`, `(normShell m).card = 24 * ArithmeticFunction.sigma 1 m` for odd `m`, and `(normShell n).card = 24 * ∑ d ∈ n.divisors with Odd d, d` for all `0 < n`.

**Main declarations**

- `HurwitzQuaternion.CoordDvd`, `HurwitzQuaternion.coordDvd_def`, `HurwitzQuaternion.coordDvd_iff`, `HurwitzQuaternion.coordDvd_iff_exists_mul`, `HurwitzQuaternion.exists_right_gcd_bezout`: coordinatewise divisibility and right Bézout GCDs in `HurwitzQuaternion`.
- `HurwitzQuaternion.exists_normShell_orbit_of_prime_dvd_normSq`, `HurwitzQuaternion.card_normShell_filter_coordDvd_mul_star`: left unit-orbit characterization and exact `24`-element count of prime right factors.
- `HurwitzQuaternion.card_normShell_two`, `HurwitzQuaternion.card_normShell_of_odd_prime`, `HurwitzQuaternion.card_normShell_two_mul`, `HurwitzQuaternion.card_normShell_two_pow_mul`, `HurwitzQuaternion.card_normShell_of_odd`, `HurwitzQuaternion.sum_odd_divisors_two_pow_mul`, `HurwitzQuaternion.card_normShell_eq_twenty_four_mul_sum_odd_divisors`: prime and composite Hurwitz norm-shell cardinality formulas.

**Literature-linked results**

- *theorem, exact match* — Right Bézout GCDs, left-unit orbit structure of prime right factors, and exact prime/composite norm-shell counts in the Hurwitz order. (17 declarations; Voight 2021; Ireland & Rosen 1990)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Jacobi's Four-Square Theorem and Two-Square Cauchy Convolution

`PaperLib.NumberTheory.QuadraticForm.FourSquares.Jacobi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/FourSquares/Jacobi.lean) · 14 public theorems · 3 definitions · 586 lines

This module proves **Jacobi's Four-Square Theorem** and its Cauchy convolution with two-square representation numbers under standard Lean axioms, building on the Hurwitz maximal-order norm-shell counts in `PaperLib.NumberTheory.QuadraticForm.FourSquares.HurwitzShell`:

1. **Finite four-square shells and Lipschitz–Hurwitz comparison**: defines `PaperLib.Nat.fourSquareShell n` and `PaperLib.Nat.fourSquareCount n`, identifies `fourSquareCount n` with the `Even x.d` subshell of `HurwitzQuaternion.normShell n`, proves full equality for even `n`, and establishes the `3`-to-`1` orbit partition under `ω = ⟨0, 0, 0, -1⟩` (`ω ^ 3 = 1`) for odd `n`.
2. **Jacobi's Four-Square Theorem**: proves `PaperLib.Nat.fourSquareCount_of_odd`, `PaperLib.Nat.fourSquareCount_two_pow_mul_of_odd`, `PaperLib.Nat.fourSquareCount_eq_eight_mul_sum_divisors_not_four_dvd`, `PaperLib.Nat.fourSquareCount_eq_eight_mul_sigma_sub`, and `PaperLib.Nat.fourSquareCount_cast_int_eq`, together with concrete evaluations at `n = 2, 3, 4`.
3. **Two-square Cauchy convolution**: proves `PaperLib.Nat.fourSquareCount_eq_sum_reprCount_mk_one_zero_one`, expressing `r₄(n)` as `∑ k ∈ range (n + 1), r₂(k) * r₂(n - k)` on `(TauCeti.BinaryQuadraticForm.mk 1 0 1).reprCount`.

**Main definitions**

- `PaperLib.Nat.fourSquareShell`: finite shell of integer four-square representations of `n`.
- `PaperLib.Nat.fourSquareCount`: the four-square representation count `r₄(n) = (fourSquareShell n).card`.

**Main results**

- `PaperLib.Nat.fourSquareShell_def`, `PaperLib.Nat.mem_fourSquareShell_iff`, `PaperLib.Nat.fourSquareCount_def`, `PaperLib.Nat.fourSquareCount_zero`, `PaperLib.Nat.fourSquareCount_one`: defining formulas, membership, and base evaluations.
- `PaperLib.Nat.fourSquareCount_of_odd`, `PaperLib.Nat.fourSquareCount_two_pow_mul_of_odd`, `PaperLib.Nat.fourSquareCount_eq_eight_mul_sum_divisors_not_four_dvd`, `PaperLib.Nat.fourSquareCount_eq_eight_mul_sigma_sub`, `PaperLib.Nat.fourSquareCount_cast_int_eq`: Jacobi's four-square theorem in parity, divisor-sum, `σ₁`-difference, and `ℤ` forms.
- `PaperLib.Nat.fourSquareCount_eq_sum_reprCount_mk_one_zero_one`: Cauchy convolution of `fourSquareCount` with two-square representation counts `r_{[1, 0, 1]}`.
- `PaperLib.Nat.fourSquareCount_two`, `PaperLib.Nat.fourSquareCount_three`, `PaperLib.Nat.fourSquareCount_four`: concrete evaluations and `4 ∣ n`-exclusion sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Jacobi's formula r₄(n) = 8 ∑_{d ∣ n, 4 ∤ d} d and Cauchy convolution identities with two-square representation counts. (14 declarations; Voight 2021; Conway & Sloane 1999)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### United Composition, Ambiguous Reduced Forms, and Genus Two-Torsion

`PaperLib.NumberTheory.QuadraticForm.GaussComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/GaussComposition.lean) · 58 public theorems · 17 definitions · 1,227 lines

Flags: 2 formalization caveats

Dirichlet-concordant and Dirichlet-united integral binary quadratic forms, Arndt's congruences and ring-polymorphic bilinear united composition, the commutative group `PosDefProperClass n`, Gauss's ambiguity boundary criterion, and Gauss's genus `2`-torsion theorem `#(ambiguousReducedForms n) = 2 ^ (#n.primeFactors - 1)` for negative fundamental discriminants `-n`.

**Main declarations**

- `sq_add_mul_sq_mul_sq_add_mul_sq_sub`, `sq_add_mul_sq_mul_sq_add_mul_sq_add`: Diophantus– Brahmagupta product identities over any commutative ring.
- `TauCeti.BinaryQuadraticForm.IsDirichletConcordant`, `concordantComp`, `IsDirichletUnited`, `unitedCompAt`, `unitedMiddle`, `unitedComp`: concordant and Dirichlet-united composition.
- `TauCeti.BinaryQuadraticForm.existsUnique_unitedMiddle_modEq`, `unitedComp_comm`, `eval_map_unitedCompAt`, `eval_unitedCompAt`: Arndt's congruences, symmetry, and bilinear product.
- `TauCeti.IsAmbiguousBoundary`, `TauCeti.ambiguousReducedForms`, `TauCeti.card_ambiguousReducedForms`.
- `TauCeti.BinaryQuadraticForm.instCommGroupPosDefProperClass`, `posDefProperClassMulEquivPic`, `posDefProperClassTwoTorsionEquivAmbiguous`, `picTwoTorsionEquivAmbiguous`, `posDefProperClassTwoTorsionMulEquiv`, `picTwoTorsionMulEquiv`, and class groups at `4, 20, 84`.

**Literature-linked results**

- *theorem, exact match* — Group law on proper equivalence classes, Gauss's ambiguity boundary criterion, and Gauss's genus 2-torsion count. (58 declarations; Buell 1989; Ireland & Rosen 1990)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Leep--Wadsworth Prime Approximation Modulo Squares

`PaperLib.NumberTheory.QuadraticForm.GlobalSquareSum.LeepWadsworth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/GlobalSquareSum/LeepWadsworth.lean) · 23 public theorems · 2 definitions · 958 lines

Let $K$ be an algebraic number field with ring of integers $\mathcal{O}_K$, and let $S$ be a finite set of nonzero prime ideals of $\mathcal{O}_K$. A foundational local-to-global step in the theory of sums of squares and quadratic forms over global fields, due to Leep and Wadsworth (Lemma 2.1 of D. B. Leep and A. R. Wadsworth, *The transfer ideal of quadratic forms and a Hasse norm theorem mod squares*, Trans. Amer. Math. Soc. **315** (1989), 415--432; see also their 1992 global square-sum applications), approximates any prescribed global unit $c \in K^\times$ (or any prescribed family of local square classes on $S$ and the real places of $K$) by a global unit $b \in K^\times$ and a prime $\mathfrak{q} \notin S$ such that:

1. $\mathfrak{q} \notin S$;
2. $\mathrm{ord}_{\mathfrak{q}}(b) = 1$;
3. $\mathrm{ord}_{\mathfrak{p}}(b)$ is even at every finite place $\mathfrak{p} \notin S \cup \{\mathfrak{q}\}$;
4. $b$ and $c$ have the same sign at every real infinite place of $K$;
5. $b / c$ lies in the deep unit filtration step $U(K_v, 2 v(2) + 1) \subseteq (K_v^\times)^2$ at every $v \in S$.

**Main declarations**

- `PaperLib.NumberField.IsLeepWadsworthSingleWitness`: single-unit Leep--Wadsworth witness predicate for $(S, c, \mathfrak{q}, b)$, with unfolding (`_def`, `isLeepWadsworthSingleWitness_iff`) and local square-class / sign projections (`isSquare_unitAtRealPlace_div`, `sign_embedding_eq`, `isSquare_unitAtFinitePlace_div`, `not_isSquare_unitAtFinitePlace_at`).
- `PaperLib.NumberField.IsLeepWadsworthFamilyWitness`: multi-place family witness predicate for prescribed local units on $S$ and the real places of $K$, bridged from single-unit witnesses via `PaperLib.NumberField.IsLeepWadsworthSingleWitness.toFamilyWitness`.
- `PaperLib.NumberField.exists_positiveDensity_leepWadsworth_single`, `PaperLib.NumberField.infinite_leepWadsworth_single`, `PaperLib.NumberField.exists_leepWadsworth_single`: positive-Dirichlet-density, infinitude, and existence of Leep--Wadsworth primes for a single global unit $c \in K^\times$.
- `PaperLib.NumberField.exists_positiveDensity_leepWadsworth_family`, `PaperLib.NumberField.infinite_leepWadsworth_family`, `PaperLib.NumberField.exists_leepWadsworth_family`: positive-Dirichlet-density, infinitude, and existence of Leep--Wadsworth primes for arbitrary prescribed local square classes on $S$ and real places.
- `PaperLib.NumberField.exists_positiveDensity_leepWadsworth_rat_dyadic_neg_three`, `PaperLib.NumberField.isLeepWadsworthSingleWitness_rat_dyadic_neg_three_nineteen`: concrete non-vacuity and explicit witness checks over $K = \mathbb{Q}$ at the dyadic place $S = \{(2)\}$ with $c = -3$ and $b = -19$ ($\mathfrak{q} = (19)$).

**Literature-linked results**

- *theorem, exact match* — Positive-Dirichlet-density existence of global units with prescribed local square classes on a finite set of places and single odd-valuation auxiliary prime, following Leep-Wadsworth's Hasse norm theorem mod squares. (5 declarations; Leep & Wadsworth 1989; Leep & Wadsworth 1992)

**Sources**: [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Leep & Wadsworth 1989](https://doi.org/10.1090/s0002-9947-1989-0986030-x), *The Transfer Ideal of Quadratic Forms and a Hasse Norm Theorem Mod Squares*; [Leep & Wadsworth 1992](https://doi.org/10.1016/0022-314x(92)90098-a), *The Hasse norm theorem mod squares*


### Global Level, Pythagoras Number, and Siegel's Four-Square Theorem

`PaperLib.NumberTheory.QuadraticForm.GlobalSquareSum.LevelPythagoras` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/GlobalSquareSum/LevelPythagoras.lean) · 56 public theorems · 5 definitions · 1,143 lines

Local–global theory of sums of squares, levels (`Ring.stufe`), Pythagoras numbers (`Ring.pythagorasNumber`), and sum-of-squares lengths (`Ring.sumSqLength`) over algebraic number fields in arbitrary universes and global function fields of odd characteristic.

**Main declarations**

- `PaperLib.NumberField.exists_sq_sub_mul_sq_iff_forall_places`, `PaperLib.QuadraticForm.not_anisotropic_of_isLocallyIsotropic_ternary_univ`, `PaperLib.QuadraticForm.not_anisotropic_of_isLocallyIsotropic_of_three_le_finrank_univ`, `PaperLib.QuadraticForm.isLocallyIsotropic_iff_not_anisotropic_univ`, `PaperLib.QuadraticForm.not_anisotropic_of_five_le_finrank_of_forall_realPlace_univ`.
- `PaperLib.Ring.stufe_padicTwo`, `PaperLib.NumberField.IsDyadicPrime`, `PaperLib.NumberField.IsOddDegreeDyadicPrime`, `PaperLib.NumberField.dyadicPrimeFinset`, `PaperLib.NumberField.dyadicOddPrimeFinset`, `PaperLib.NumberField.isOddDegreeDyadicPrime_iff_odd_finrank`, `PaperLib.NumberField.isOddDegreeDyadicPrime_iff_stufe_adicCompletion_eq_four`, `PaperLib.NumberField.hilbertSymbol_neg_one_neg_one_adicCompletion_eq_neg_one_iff`, `PaperLib.NumberField.hilbertSymbol_neg_one_neg_one_adicCompletion_eq_one_iff`, `PaperLib.QuadraticForm.not_anisotropic_weightedSumSquares_one_one_one_unit_of_not_isSquare`, `PaperLib.NumberField.not_anisotropic_weightedSumSquares_four_adicCompletion_iff_not_isSquare`.
- `PaperLib.NumberField.mem_sumSqBounded_four_iff_forall_realPlace_pos`, `PaperLib.NumberField.isSumSq_iff_mem_sumSqBounded_four`, `PaperLib.NumberField.pythagorasNumber_le_four`, `PaperLib.NumberField.sumSqLength_le_four_of_isSumSq`, `PaperLib.NumberField.stufe_mem_one_two_four_top`, `PaperLib.NumberField.stufe_eq_top_iff_nonempty_realPlace`, `PaperLib.NumberField.stufe_le_two_iff`, `PaperLib.NumberField.stufe_eq_four_iff`.
- `PaperLib.FunctionField.stufe_eq_stufe_algebraicClosure`, `PaperLib.FunctionField.stufe_eq_stufe_of_isIntegrallyClosedIn`, `PaperLib.FunctionField.stufe_eq_one_or_two`, `PaperLib.FunctionField.sumSqBounded_three_eq_univ`, `PaperLib.FunctionField.pythagorasNumber_le_three`, `PaperLib.FunctionField.sumSqLength_le_three`.
- `PaperLib.Ring.sumSqLength_three_rat`, `PaperLib.Ring.sumSqLength_seven_rat`, `PaperLib.Ring.stufe_ratFunc_zmod_five`, `PaperLib.Ring.stufe_ratFunc_zmod_three`, `PaperLib.Ring.pythagorasNumber_ratFunc_zmod_three_le_three`.

**Literature-linked results**

- *theorem, exact match* — Consequences of Hasse-Minkowski for levels and sums of squares: s(Q_2) = 4, Haneke-Pfister criterion s(K_v) = 4 iff [K_v : Q_2] is odd, Siegel's four-square theorem over global fields, and Pythagoras bounds p(F_q(C)) &lt;= 3. (7 declarations; Lam 2005; Pfister 1995; Siegel 1921)

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Rajwade 1993](https://doi.org/10.1017/cbo9780511566028), *Squares*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Pfister 1995](https://doi.org/10.1017/cbo9780511526077), *Quadratic Forms with Applications to Algebraic Geometry and Topology*; [Siegel 1921](https://doi.org/10.1007/bf01203627), *Darstellung total positiver Zahlen durch Quadrate*


### Singular Square Classes and Local Hilbert-Symbol Orthogonality Counts

`PaperLib.NumberTheory.QuadraticForm.GlobalSquareSum.SingularSquareClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/GlobalSquareSum/SingularSquareClass.lean) · 64 public theorems · 16 definitions · 1,044 lines

For a global field $K$ ($\mathrm{char}(K) \neq 2$) and finite set $S$ of nonarchimedean places, a square class in `TauCeti.SquareClassGroup K` is **$S$-singular** if its valuation parity vanishes outside $S$, forming an $\mathbb{F}_2$-subspace $\mathbb{E}_S \le K^\times / (K^\times)^2$:

1. **Parity**: `PaperLib.NumberField.ordAt` (`= -toAdd (v.valuationOfNeZero a)`), `PaperLib.NumberField.valuationParityAt`, and `PaperLib.NumberField.oddValuationPrimeFinset`.
2. **Finiteness**: `PaperLib.NumberField.singularSquareClasses` $\simeq K(S, 2)$ (`PaperLib.NumberField.exists_basis_singularSquareClasses`), and `PaperLib.FunctionField.singularSquareClasses` (finite over `[Finite k]` via $\mathrm{Cl}^0$).
3. **Non-dyadic vanishing**: even-valuation units at $(2 \notin \mathfrak{p}_v)$ pair to $+1$ (`PaperLib.NumberField.hilbertSymbol_unitAtFinitePlace_eq_one_of_not_mem_two_of_even_ordAt`).
4. **Dyadic counts**: at $(2 \in \mathfrak{p}_v)$ of degree $n = [K_v : \mathbb{Q}_2] \ge 1$, $|K_v^\times / (K_v^\times)^2| = 2^{n+2}$, giving counts/densities for `PaperLib.NumberField.dyadicGoodFirstClasses` and global existence of $g, h \in K^\times$ with $(a, g)_v = 1$, $(g, h)_v = -1$.
5. **Witnesses on $\mathbb{Q}$**: $\mathbb{E}_\emptyset(\mathbb{Q}) = \langle[-1]\rangle$ and $|(\mathbb{Q}_2)^\times / ((\mathbb{Q}_2)^\times)^2| = 8$.

**Main declarations**

- `PaperLib.NumberField.ordAt`, `PaperLib.NumberField.oddValuationPrimeFinset`, `PaperLib.NumberField.valuationParityAt`
- `PaperLib.NumberField.singularSquareClasses`, `PaperLib.NumberField.singularSquareClassesMulEquivSelmerGroup`, `PaperLib.NumberField.singularSquareClassesEquivSelmerGroup`, `PaperLib.NumberField.exists_basis_singularSquareClasses`
- `PaperLib.FunctionField.valuationParityAt`, `PaperLib.FunctionField.singularSquareClasses`, `PaperLib.FunctionField.finite_singularSquareClasses`, `PaperLib.FunctionField.exists_basis_singularSquareClasses`
- `PaperLib.NumberField.hilbertSymbol_unitAtFinitePlace_eq_one_of_not_mem_two_of_even_ordAt`
- `PaperLib.NumberField.natCard_squareClassGroup_adicCompletion_of_mem_two`, `PaperLib.NumberField.dyadicGoodFirstClasses`, `PaperLib.NumberField.ncard_dyadicGoodFirstClasses_of_not_isSquare`, `PaperLib.NumberField.ncard_dyadicGoodFirstClasses_of_isSquare`, `PaperLib.NumberField.ncard_hilbertSymbolOnSquareClasses_eq_neg_one`, `PaperLib.NumberField.exists_hilbertSymbol_eq_one_and_eq_neg_one_at_prime`
- `PaperLib.NumberField.singularSquareClasses_empty_rat`, `PaperLib.NumberField.natCard_squareClassGroup_rat_two`

**Literature-linked results**

- *theorem, exact match* — Finite-dimensionality of S-singular square-class groups, nondegeneracy and density of local Hilbert-symbol pairings on dyadic square classes, and explicit computations over Q and Q_2. (5 declarations; O’Meara 1973; Neukirch, Schmidt & Wingberg 2008; Pfister 1995)

**Sources**: [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Pfister 1995](https://doi.org/10.1017/cbo9780511526077), *Quadratic Forms with Applications to Algebraic Geometry and Topology*


### Witt Ring Local-Global Injectivity and the Weak Hasse–Minkowski Theorem

`PaperLib.NumberTheory.QuadraticForm.HasseMinkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/HasseMinkowski.lean) · 32 public theorems · 3 definitions · 982 lines

Let $K$ be an algebraic number field (in an arbitrary universe). Combining Hasse–Minkowski isotropy in rank $\ge 3$ (`QuadraticForm.not_anisotropic_of_isLocallyIsotropic_of_three_le_finrank`) with the global square theorem (`NumberField.isSquare_of_forall_isSquare_local`) and Witt decomposition, this module proves injectivity of the global-to-local Witt ring homomorphism $$W(K) \longrightarrow \prod_v W(K_v) \times \prod_w W(\mathbb{R})$$ together with the Weak Hasse–Minkowski theorem for global isometry, global invariant classification, full local-to-global isotropy in all ranks, and local-to-global scalar representation:

1. **Anisotropic dimension and Witt-index algebra** (`TauCeti.RegularFormClass`): over any field $F$ with $2 \in F^\times$, subadditivity and the reverse triangle inequality for the rank of `anisotropicPart`, the dichotomy $\mathrm{rk}((x \perp \langle a \rangle)_{\mathrm{an}}) = \mathrm{rk}(x_{\mathrm{an}}) \mp 1$, anisotropic line splitting, and rank-$1$ recovery from `signedDiscr`.
2. **Witt ring local-global injectivity** (`TauCeti.WittRing`): `globalToLocal K` is injective for every number field `K : Type*`, characterizing vanishing of `wittClass` and of `anisotropicPart` across all finite and real completions.
3. **Weak Hasse–Minkowski and scalar representation** (`TauCeti.RegularFormClass`, `QuadraticForm`): local equivalence of regular-form classes coincides with equality, nondegenerate finite-dimensional quadratic forms over `K : Type*` are globally isometric iff they are locally equivalent (equivalently, iff their `globalInvariants` agree), finite-dimensional forms of any rank are isotropic iff locally isotropic, and regular forms represent a scalar iff they represent it locally.
4. **Concrete witnesses and sharpness over $\mathbb{Q}$**: Witt equivalence vs. isometry on $\langle 1, 1, 1, -1 \rangle$, $\langle 1, 1 \rangle$, and $\langle 1, -1 \rangle$; separation by real and dyadic invariants on $\langle 1, 1, 1, 1 \rangle$, $\langle 1, 1, -1, -1 \rangle$, and $\langle -1, -1, -1, -1 \rangle$ (locally isometric at every finite prime yet globally inequivalent); and the exact finite-place anisotropy locus $\{2, 3\}$ of `sharpnessRankFourFormRat` ($\langle 1, -2, 3, -6 \rangle$).

**Main declarations**

- `TauCeti.RegularFormClass.anisotropicPart_rank_add_le`, `TauCeti.RegularFormClass.anisotropicPart_rank_sub_le_add`, `TauCeti.RegularFormClass.anisotropicPart_rank_add_mk_rankOne_eq_sub_one_or_add_one`, `TauCeti.RegularFormClass.anisotropicPart_rank_add_mk_rankOne_eq_sub_one_iff`, `TauCeti.RegularFormClass.anisotropicPart_eq_anisotropicPart_add_mk_rankOne`, `TauCeti.RegularFormClass.anisotropicPart_eq_mk_rankOne_of_rank_eq_one`.
- `TauCeti.RegularFormClass.atRealPlace`, `TauCeti.RegularFormClass.anisotropicPart_eq_zero_iff_forall_completion`, `TauCeti.WittRing.globalToLocal_injective`, `TauCeti.WittRing.globalToLocal_eq_zero_iff_eq_zero`, `TauCeti.WittRing.wittClass_eq_iff_globalToLocal_eq`.
- `TauCeti.RegularFormClass.LocallyEquivalent`, `TauCeti.RegularFormClass.eq_iff_locallyEquivalent`, `QuadraticForm.equivalent_iff_locallyEquivalent`, `QuadraticForm.equivalent_iff_globalInvariants_eq`, `QuadraticForm.not_anisotropic_of_isLocallyIsotropic`, `QuadraticForm.isLocallyIsotropic_iff_not_anisotropic`, `QuadraticForm.mem_unitValueSet_iff_locallyRepresentsScalar`, `QuadraticForm.represents_iff_locallyRepresentsScalar`.
- `QuadraticForm.wittClass_four_three_one_neg_one_eq`, `QuadraticForm.not_equivalent_four_ones_two_ones_two_neg_ones`, `QuadraticForm.equivalent_atFinitePlace_four_ones_four_neg_ones`, `QuadraticForm.not_equivalent_four_ones_four_neg_ones`, `QuadraticForm.not_anisotropic_sharpnessRankFourFormRat_atFinitePlace_of_ne`, `QuadraticForm.anisotropic_sharpnessRankFourFormRat_atFinitePlace_iff`.

**Literature-linked results**

- *theorem, exact match* — Weak Hasse–Minkowski isometry theorem and injectivity of the global-to-local Witt ring map over number fields. (32 declarations; Lam 2005; Kitaoka 1993)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*


### Hermite Reduction at Discriminant Fifteen and Binary Norm Sums

`PaperLib.NumberTheory.QuadraticForm.HermiteFifteen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/HermiteFifteen.lean) · 33 public theorems · 4 definitions · 1,091 lines

This module develops Hermite reduction for positive-definite integral ternary quadratic forms of discriminant $\le 15$, classifies the three $\mathrm{GL}_3(\mathbb{Z})$-equivalence classes of discriminant $15$, constructs a modulo-$3$ adjugate invariant separating $x^2 + xy + 4y^2 + z^2$ from the other two classes, proves representation of all natural numbers coprime to $15$ by $x^2 + xy + 4y^2 + z^2$, and deduces universality for `(1, 1, 1, 7)` and half-integer three-norm sums of discriminant $-15$.

**Main definitions**

- `TernaryIntegral.TernaryForm.normPlusSqFormFifteen`: canonical discriminant-$15$ ternary form $x^2 + x y + 4 y^2 + z^2$.
- `TernaryIntegral.TernaryForm.eisensteinFiveFormFifteen`: canonical discriminant-$15$ ternary form $x^2 + x y + y^2 + 5 z^2$.
- `TernaryIntegral.TernaryForm.twoTwoOneFormFifteen`: canonical discriminant-$15$ ternary form $x^2 + 2 y^2 + y z + 2 z^2$.

**Main results**

- `Nat.exists_sum_three_sq_add_seven_mul_sq`: quaternary diagonal universality $x^2 + y^2 + z^2 + 7w^2 = n$ over $\mathbb{Z}$.
- `TernaryIntegral.TernaryForm.exists_eval_eq_one_of_discriminant_le_fifteen`, `TernaryIntegral.TernaryForm.exists_reduced_of_discriminant_le_fifteen`: Hermite minimum and Schur reduction for positive-definite ternary forms of discriminant $\le 15$.
- `TernaryIntegral.TernaryForm.equiv_reduced_fifteen`: exact three-class classification of positive-definite ternary forms of discriminant $15$.
- `Matrix.adjugate_one_one_mul_dotProduct_mulVec_adjugate_emod_three`, `Matrix.adjugate_one_one_mul_dotProduct_mulVec_adjugate_emod_three_mem`, `TernaryIntegral.TernaryForm.equiv_normPlusSqFormFifteen_of_adjugate_emod_three_eq_one`: adjugate modulo-$3$ invariant distinguishing `normPlusSqFormFifteen` at discriminant $15$.
- `TernaryIntegral.TernaryForm.exists_sum_sq_add_mul_add_four_mul_sq_add_sq_of_coprime`: every positive integer $m$ coprime to $15$ is represented by $x^2 + xy + 4y^2 + z^2$.
- `Nat.exists_sum_three_quadNormFifteen_half`: every odd $r \ge 3$ satisfies $2r = \sum_{i=1}^3 (a_i^2 + a_i b_i + 4 b_i^2)$ with $2 \mid a_i$.

**Literature-linked results**

- *theorem, close match* — Complete GL₃(ℤ)-classification of the three positive-definite integral ternary quadratic form classes of discriminant 15. (33 declarations; Kitaoka 1993; Dickson 1927)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Dickson 1927](https://doi.org/10.1090/s0002-9904-1927-04312-9), *Integers represented by positive ternary quadratic forms*


### Modified Hurwitz Class Numbers and Prime-Square Scaling

`PaperLib.NumberTheory.QuadraticForm.HurwitzModified` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/HurwitzModified.lean) · 24 public theorems · 5 definitions · 1,014 lines

Flags: 2 formalization caveats

Defines the modified Hurwitz class number $H^{(N_1, N_2)}(D)$ for coprime squarefree $N_1, N_2$, proves the Hurwitz--Zagier prime-square scaling law for `TauCeti.hurwitzClassNumber` via imaginary quadratic overorder Picard numbers, establishes the M\"obius expansion and prime-square shift formula for $H^{(N_1, N_2)}(D)$, and provides conductor-evaluation helpers.

**Main declarations**

- `QuaternionEichler.modifiedConductor`, `QuaternionEichler.modifiedHurwitzClassNumber`: admissible conductor $f_{N_1, N_2}(D)$ and modified Hurwitz class number $H^{(N_1, N_2)}(D)$.
- `QuaternionEichler.hurwitzClassNumber_prime_pow_mul`, `QuaternionEichler.hurwitzClassNumber_prime_pow_succ_sub`: Hurwitz--Zagier prime-power scaling for $H(p^{2k} D_0)$.
- `QuaternionEichler.modifiedHurwitzClassNumber_mobius_expansion`, `QuaternionEichler.modifiedHurwitzClassNumber_prime_sq`, `QuaternionEichler.modifiedHurwitzClassNumber_insert_right`: M\"obius expansion, shift law, and prime-insertion recurrence.
- `QuaternionEichler.modifiedConductor_eq_one_of`, `QuaternionEichler.modifiedConductor_pow2_mul_eq_one`, `QuaternionEichler.modifiedConductor_four_mul_eq_two`, `QuaternionEichler.modifiedConductor_prime_eq_one`, `QuaternionEichler.modifiedHurwitzClassNumber_of_conductor_one`: conductor-one/two API lemmas.

**Literature-linked results**

- *theorem, close match* — Hurwitz–Zagier prime-square scaling law, Möbius expansion, and conductor recurrence identities for modified Hurwitz class numbers. (24 declarations; Zagier 1975; Voight 2021)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Zagier 1975](https://openalex.org/W182119968), *Nombres de classes et formes modulaires de poids 3/2*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*


### Euler's Idoneal Numbers and Symmetric Pairwise Forms

`PaperLib.NumberTheory.QuadraticForm.Idoneal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/Idoneal.lean) · 73 public theorems · 19 definitions · 769 lines

This module formalizes Euler's idoneal numbers (*numeri idonei*), which characterize positive integers $n$ through non-representability by the symmetric pairwise form $s_2(a, b, c) = a b + a c + b c$ on strictly increasing positive triples $0 < a < b < c$. We establish symmetry, shifted factorization, coordinatewise monotonicity, and strict lower bounds for `PaperLib.Nat.symmPairwiseForm`; prove bounded shifted-divisor characterizations and computable decidability for `PaperLib.Nat.IsEulerIdoneal`; derive linear coordinate-sum upper bounds for non-idoneal triples; verify the cardinality (`65`), soundness, and completeness up to `60` of Euler's finite set `PaperLib.Nat.eulerIdonealFinset` together with lower bounds on the residual set `PaperLib.Nat.residualIdonealSet`; and prove arithmetic-progression modular obstructions modulo `3`, `4`, `6`, and `7`.

**Main definitions**

- `PaperLib.Nat.symmPairwiseForm`: the symmetric pairwise form $s_2(a, b, c) = a b + a c + b c$ on `ℕ`.
- `PaperLib.Nat.IsEulerIdoneal`: predicate asserting $0 < n$ and $a b + a c + b c \neq n$ for all $0 < a < b < c$, equipped with `PaperLib.Nat.instDecidablePredIsEulerIdoneal`.
- `PaperLib.Nat.eulerIdonealFinset`: Euler's finite set of `65` known idoneal numbers up to `1848`.
- `PaperLib.Nat.residualIdonealSet`: the residual set of Euler idoneal numbers outside `PaperLib.Nat.eulerIdonealFinset`.

**Main results**

- `PaperLib.Nat.add_mul_add_eq_sq_add_symmPairwiseForm`, `PaperLib.Nat.eleven_le_symmPairwiseForm_of_lt`: shifted factorization $(a + b)(a + c) = a^2 + s_2(a, b, c)$ and sharp lower bound $11 \le s_2(a, b, c)$ for $0 < a < b < c$.
- `PaperLib.Nat.isEulerIdoneal_iff_forall_divisor_icc`, `PaperLib.Nat.isEulerIdoneal_iff_forall_divisor_div`: bounded shifted-divisor characterizations of `PaperLib.Nat.IsEulerIdoneal`.
- `PaperLib.Nat.three_mul_add_le_add_seven_of_symmPairwiseForm_eq`, `PaperLib.Nat.four_mul_add_le_of_mod_three_ne_two_of_symmPairwiseForm_eq`, `PaperLib.Nat.exists_add_le_div_three_of_not_isEulerIdoneal`, `PaperLib.Nat.exists_add_le_div_four_of_not_isEulerIdoneal`: linear sum bounds for non-idoneal triples.
- `PaperLib.Nat.card_eulerIdonealFinset`, `PaperLib.Nat.isEulerIdoneal_of_mem_eulerIdonealFinset`, `PaperLib.Nat.mem_eulerIdonealFinset_of_isEulerIdoneal_of_le_sixty`, `PaperLib.Nat.sixty_one_le_of_mem_residualIdonealSet`: cardinality, soundness, and low-range completeness of `PaperLib.Nat.eulerIdonealFinset`.
- `PaperLib.Nat.IsEulerIdoneal.mod_add_ne_mul_mod_of_lt`, `PaperLib.Nat.IsEulerIdoneal.mod_three_ne_two_of_nine_le`, `PaperLib.Nat.IsEulerIdoneal.mod_four_ne_three_of_sixteen_le`, `PaperLib.Nat.IsEulerIdoneal.mod_six_ne_two_of_thirty_three_le`, `PaperLib.Nat.IsEulerIdoneal.mod_six_ne_five_of_thirty_six_le`, `PaperLib.Nat.IsEulerIdoneal.mod_seven_mem_of_forty_nine_le`, `PaperLib.Nat.mod_seven_mem_of_mem_residualIdonealSet`: modular obstructions on Euler idoneal numbers.

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Legendre's Ternary Quadratic Theorem

`PaperLib.NumberTheory.QuadraticForm.Legendre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/Legendre.lean) · 15 public theorems · 0 definitions · 729 lines

This module proves **Legendre's Ternary Quadratic Theorem** for diagonal ternary quadratic equations $a X^2 + b Y^2 + c Z^2 = 0$ over $\mathbb{Z}$ and $\mathbb{Q}$ when $a b c$ is nonzero and squarefree, together with squarefree/coprimality helpers, denominator clearing to `QuadraticMap.weightedSumSquares`, and explicit isotropic and anisotropic witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `Int.isCoprime_of_squarefree_mul`, `Int.ne_zero_of_squarefree_mul_ternary`, `Int.squarefree_of_squarefree_mul_ternary`, `Int.pairwise_isCoprime_of_squarefree_mul_ternary`: nonzeroness, individual squarefreeness, and pairwise coprimality from `Squarefree (a * b * c)`.
- `Int.exists_nontrivial_diagTernary_eq_zero_iff_rat`: denominator-clearing equivalence between nontrivial integer zeros of $a X^2 + b Y^2 + c Z^2 = 0$ and isotropy of `QuadraticMap.weightedSumSquares ℚ ![(a : ℚ), (b : ℚ), (c : ℚ)]`.
- `Int.exists_nontrivial_diagTernary_eq_zero_iff`: **Legendre's Ternary Quadratic Theorem** over $\mathbb{Z}$.
- `QuadraticForm.not_anisotropic_weightedSumSquares_ternary_int_iff`: **Legendre's Ternary Quadratic Theorem** for diagonal ternary forms over $\mathbb{Q}$ with squarefree product.
- `Int.not_exists_nontrivial_diagTernary_eq_zero_one_one_neg_six`, `QuadraticForm.anisotropic_weightedSumSquares_one_one_neg_six`, `Int.exists_nontrivial_diagTernary_eq_zero_one_one_neg_two`, `QuadraticForm.not_anisotropic_weightedSumSquares_one_one_neg_two`, `Int.exists_nontrivial_diagTernary_eq_zero_one_two_neg_three`, `QuadraticForm.not_anisotropic_weightedSumSquares_one_two_neg_three`, `Int.not_exists_nontrivial_diagTernary_eq_zero_one_one_one`, `QuadraticForm.anisotropic_weightedSumSquares_one_one_one`: concrete anisotropic and isotropic ternary witnesses.

**Literature-linked results**

- *theorem, exact match* — Legendre's necessary and sufficient sign and quadratic-residue conditions for nontrivial rational/integer zeros of a X² + b Y² + c Z² = 0. (15 declarations; Hardy & Wright 2008; Lam 2005)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*


### Lipschitz Integer Quaternions, Functoriality, and Dyadic Norm Congruences

`PaperLib.NumberTheory.QuadraticForm.LipschitzQuaternion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/LipschitzQuaternion.lean) · 153 public theorems · 14 definitions · 1,091 lines

This module develops covariant functoriality of the Hamilton quaternion ring `ℍ[R]` with respect to ring homomorphisms and ring isomorphisms, polymorphic standard basis units and coordinate sign-flip involutions, the Lipschitz integer quaternion subring `Quaternion.lipschitzSubring A` inside `ℍ[A]` and its eight-element unit group in `ℍ[ℤ]`, homogeneous coordinate parity (`D₄` sublattice), and dyadic reduced-norm congruences on `ℍ[ℤ]` modulo `2`, `4`, and `8`.

**Main declarations**

- `QuaternionAlgebra.instDecidableEq`: decidable equality on `QuaternionAlgebra R c₁ c₂ c₃` over any base type `R` with decidable equality.
- `Quaternion.basisI`, `Quaternion.basisJ`, `Quaternion.basisK`, `Quaternion.coordSum`, `Quaternion.signFlip`: polymorphic standard imaginary units, the `R`-linear coordinate-sum form, and coordinatewise sign-flip involutions preserving `Quaternion.normSq`.
- `Quaternion.mapRingHom`, `Quaternion.mapRingEquiv`: covariant functoriality of `ℍ[R]` under ring homomorphisms `R →+* S` and ring equivalences `R ≃+* S`, compatible with `star` and `Quaternion.normSq`.
- `Quaternion.isUnit_iff_isUnit_normSq`: two-sided invertibility criterion `IsUnit q ↔ IsUnit q.normSq` in `ℍ[R]`.
- `Quaternion.lipschitzSubring`, `Quaternion.lipschitzSubringEquiv`, `Quaternion.lipschitzUnitFinset`, `Quaternion.isUnit_iff_normSq_eq_one`, `Quaternion.isUnit_iff_mem_lipschitzUnitFinset`, `Quaternion.isUnit_tfae`: the Lipschitz subring in `ℍ[A]`, its canonical isomorphism `ℍ[ℤ] ≃+* lipschitzSubring A` in characteristic zero, and classification of the `8` units `{±1, ±i, ±j, ±k}` of `ℍ[ℤ]`.
- `Int.sum_sq_modEq_two_sum`, `Quaternion.normSq_modEq_coordSum_two`, `Quaternion.even_normSq_iff_even_coordSum`: modulo-`2` congruence between `q.normSq` and `coordSum ℤ q`.
- `Quaternion.HasHomogeneousParity`, `Quaternion.hasHomogeneousParity_tfae`, `Quaternion.four_dvd_normSq_iff_hasHomogeneousParity`, `Quaternion.modFourTwoCount`, `Quaternion.normSq_modEq_four_eight_of_forall_odd`, `Quaternion.normSq_modEq_four_mul_modFourTwoCount_eight_of_forall_even`, `Quaternion.eight_dvd_normSq_iff_forall_even_and_modFourTwoCount_mem`: homogeneous coordinate parity and modulo-`4` and modulo-`8` reduced-norm criteria on `ℍ[ℤ]`.
- `Quaternion.modFourNegOneCount`, `Quaternion.modFourNegOneCount_signFlip_update_of_odd`, `Quaternion.even_modFourNegOneCount_signFlip_update_iff_odd_of_odd`: count of coordinates congruent to `-1` modulo `4` and its parity reversal under single-coordinate sign flips at odd coordinates.

**Literature-linked results**

- *theorem, close match* — Multiplicativity of reduced norms, 8-element unit group of Lipschitz quaternions, and dyadic norm congruence properties. (153 declarations; Voight 2021; Ireland & Rosen 1990)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Singular Prime and Local Square-Class Realization over Number Fields

`PaperLib.NumberTheory.QuadraticForm.LocalClassRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/LocalClassRealization.lean) · 6 public theorems · 1 definitions · 709 lines

Let `K` be a number field, `S` a finite set of height-one prime ideals of `𝓞 K`, and `α ∈ Kˣ`. This module proves the Leep–Wadsworth `S ∪ {q}`-singular local-square and real-sign realization theorem: there exist a height-one prime `q ∉ S` and a global unit `γ ∈ Kˣ` such that `γ` has the same real sign as `α` at every real infinite place of `K`, satisfies the sharp dyadic congruence `v(γ α⁻¹ - 1) ≤ exp(-(2 v(2) + 1))` (and hence lies in the same local square class as `α`) at every `v ∈ S`, has exact valuation order `1` at `q` (making `γ` a uniformizer and local nonsquare in `K_q`), and is a local unit at every height-one prime outside `S ∪ {q}`. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `NumberField.isSquare_unitAtFinitePlace_of_valuation_sub_one_le`: sharp dyadic-depth congruence at a finite place `v` implies unit valuation and local squareness in `(v.adicCompletion K)ˣ`.
- `NumberField.exists_prime_and_unit_localSquare_sign_eq`: main `S ∪ {q}`-singular local-square and real-sign realization theorem with sharp `2 v(2) + 1` congruence bounds, local squareness, `TauCeti.squareClass` equality, adic valuations, and `FractionalIdeal.count` multiplicities.
- `NumberField.exists_prime_and_unit_isSquare_unitAtFinitePlace_sign_eq`: streamlined interface expressing local agreement on `S` via `IsSquare (v.unitAtFinitePlace (γ * α⁻¹))`.
- `NumberField.exists_prime_and_unit_squareClass_eq_of_mem`: local square-class interface matching `TauCeti.squareClass` on `S` and all real places with prime-ideal multiplicities off `S`.
- `NumberField.exists_prime_and_unit_isUniformizer_and_squareClass_eq`: uniformizer and local nonsquare refinement at the realized prime `q ∉ S`.
- `NumberField.exists_prime_and_unit_rat_neg_six`: concrete realization witness over `ℚ` for `S = {v_2, v_3}` and `α = -6`.

**Literature-linked results**

- *theorem, exact match* — Leep–Wadsworth singular-prime local-square and real-sign realization theorem over algebraic number fields. (6 declarations; Leep & Wadsworth 1989; Lam 2005)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Leep & Wadsworth 1989](https://doi.org/10.1090/s0002-9947-1989-0986030-x), *The Transfer Ideal of Quadratic Forms and a Hasse Norm Theorem Mod Squares*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*


### The Eisenstein Maximal Quaternion Order

`PaperLib.NumberTheory.QuadraticForm.MaximalQuaternionOrder.Eisenstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MaximalQuaternionOrder/Eisenstein.lean) · 71 public theorems · 7 definitions · 605 lines

This module develops the Eisenstein maximal quaternion order `EisensteinQuaternion` (`\mathcal{O}^{(3)}`) in the quaternion algebra `(-1, -3)/ℚ`: the free `ℤ`-lattice in basis `(1, ω, i, ωi)` with `ω^2 = -1 - ω`, `i^2 = -1`, `i ω = (-1 - ω) i`, its associative `Ring` and `StarRing` structures, canonical `ℤ`-star-algebra isomorphism `EisensteinQuaternion.equivQuaternionAlgebra : EisensteinQuaternion ≃⋆ₐ[ℤ] ℍ[ℤ,-1,-1,-1]`, integer reduced norm `EisensteinQuaternion.normSq` with its completed-square identity and multiplicativity, coordinatewise integer divisibility `EisensteinQuaternion.CoordDvd`, finite norm shells `EisensteinQuaternion.normShell` with `|normShell 1| = 12` and `|normShell 2| = 36`, right norm-Euclidean division, and right greatest common divisors with left Bézout identities.

**Main declarations**

- `EisensteinQuaternion`, `EisensteinQuaternion.equivProd`, `EisensteinQuaternion.equivProd_apply`, `EisensteinQuaternion.equivProd_symm_apply`: the Eisenstein maximal quaternion order `ℤ ⊕ ℤω ⊕ ℤi ⊕ ℤωi` and its nested-pair coordinate equivalence with `(ℤ × ℤ) × (ℤ × ℤ)`.
- `EisensteinQuaternion.instZero`, `EisensteinQuaternion.instOne`, `EisensteinQuaternion.instAdd`, `EisensteinQuaternion.instNeg`, `EisensteinQuaternion.instSub`, `EisensteinQuaternion.instMul`, `EisensteinQuaternion.instStar`, `EisensteinQuaternion.instRing`, `EisensteinQuaternion.instNontrivial`, `EisensteinQuaternion.instStarRing`: algebraic operations, associative unital ring structure, nontriviality, and quaternion-conjugation star-ring structure, with coordinate simp lemmas `a_zero`..`d_mul` and `a_intCast`..`d_intCast`.
- `EisensteinQuaternion.equivQuaternionAlgebra`, `EisensteinQuaternion.equivQuaternionAlgebra_def`, `EisensteinQuaternion.re_equivQuaternionAlgebra`, `EisensteinQuaternion.imI_equivQuaternionAlgebra`, `EisensteinQuaternion.imJ_equivQuaternionAlgebra`, `EisensteinQuaternion.imK_equivQuaternionAlgebra`, `EisensteinQuaternion.equivQuaternionAlgebra_symm_apply`: canonical `ℤ`-star-algebra isomorphism with `ℍ[ℤ,-1,-1,-1]` and its coordinate and inverse lemmas.
- `EisensteinQuaternion.normSq`, `EisensteinQuaternion.normSq_def`, `EisensteinQuaternion.normSq_zero`, `EisensteinQuaternion.normSq_one`, `EisensteinQuaternion.normSq_neg`, `EisensteinQuaternion.normSq_star`, `EisensteinQuaternion.normSq_intCast`, `EisensteinQuaternion.normSq_natCast`, `EisensteinQuaternion.four_mul_normSq`, `EisensteinQuaternion.normSq_nonneg`, `EisensteinQuaternion.normSq_eq_zero_iff`, `EisensteinQuaternion.normSq_pos_iff`, `EisensteinQuaternion.mul_star_self`, `EisensteinQuaternion.star_mul_self`, `EisensteinQuaternion.normSq_mul`: integer reduced norm, completed-square identity, positive definiteness, conjugate-product identities, and multiplicativity.
- `EisensteinQuaternion.CoordDvd`, `EisensteinQuaternion.coordDvd_def`, `EisensteinQuaternion.coordDvd_iff`, `EisensteinQuaternion.instDecidablePredCoordDvd`, `EisensteinQuaternion.coordDvd_iff_exists_mul`, `EisensteinQuaternion.intCast_mul_comm`, `EisensteinQuaternion.CoordDvd.mul_right`, `EisensteinQuaternion.CoordDvd.mul_left`, `EisensteinQuaternion.CoordDvd.add`, `EisensteinQuaternion.CoordDvd.star`, `EisensteinQuaternion.exists_coordDvd`, `EisensteinQuaternion.exists_not_coordDvd`: coordinatewise integer divisibility, decidability, centrality of integer scalars, closure lemmas, and positive/negative non-vacuity witnesses.
- `EisensteinQuaternion.normShell`, `EisensteinQuaternion.normShell_def`, `EisensteinQuaternion.mem_normShell_iff`, `EisensteinQuaternion.card_normShell_one`, `EisensteinQuaternion.card_normShell_two`, `EisensteinQuaternion.isUnit_iff_normSq_eq_one`, `EisensteinQuaternion.exists_normSq_sub_mul_lt`, `EisensteinQuaternion.exists_right_gcd_bezout`: finite norm shells, unit and dyadic shell cardinalities, two-sided unit criterion, right norm-Euclidean division, and right greatest common divisors with left Bézout identities.

**Literature-linked results**

- *theorem, close match* — Associative star-ring structure, Euclidean norm division, and unit-group classification of the Eisenstein quaternion order. (71 declarations; Voight 2021)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*


### The Hurwitz Maximal Quaternion Order

`PaperLib.NumberTheory.QuadraticForm.MaximalQuaternionOrder.Hurwitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MaximalQuaternionOrder/Hurwitz.lean) · 60 public theorems · 6 definitions · 505 lines

This module develops the Hurwitz maximal quaternion order `HurwitzQuaternion` (`\mathcal{O}^{(2)}`) in Hamilton's rational quaternion algebra `ℍ[ℚ]`: the free `ℤ`-lattice in basis `(1, i, j, ρ)` with `ρ = (1 + i + j + k) / 2`, its associative `Ring` and `StarRing` structures, canonical injective star-ring embedding `HurwitzQuaternion.toRatQuaternion : HurwitzQuaternion →+* ℍ[ℚ]`, integer reduced norm `HurwitzQuaternion.normSq` with its completed-square identity and multiplicativity, finite norm shells `HurwitzQuaternion.normShell` with the `24`-element unit shell `(normShell 1).card = 24`, characterization of two-sided units, and right norm-Euclidean division.

**Main declarations**

- `HurwitzQuaternion`: the Hurwitz maximal quaternion order `ℤ ⊕ ℤi ⊕ ℤj ⊕ ℤρ` in `ℍ[ℚ]`.
- `HurwitzQuaternion.instRing`, `HurwitzQuaternion.instStarRing`, `HurwitzQuaternion.toRatQuaternion`, `HurwitzQuaternion.toRatQuaternion_injective`, `HurwitzQuaternion.toRatQuaternion_star`: associative unital star-ring structure and canonical embedding into `ℍ[ℚ]`.
- `HurwitzQuaternion.normSq`, `HurwitzQuaternion.four_mul_normSq`, `HurwitzQuaternion.normSq_toRatQuaternion`, `HurwitzQuaternion.normSq_mul`: integer reduced norm, completed-square identity, compatibility with `Quaternion.normSq`, and multiplicativity.
- `HurwitzQuaternion.normShell`, `HurwitzQuaternion.card_normShell_one`, `HurwitzQuaternion.isUnit_iff_normSq_eq_one`, `HurwitzQuaternion.exists_normSq_sub_mul_lt`: finite norm shells, the `24`-element unit shell, unit criterion, and right norm-Euclidean division.

**Literature-linked results**

- *theorem, exact match* — Ring and star-algebra axioms, norm multiplicativity, 24-unit classification, and left/right Euclidean division in Hurwitz quaternions. (60 declarations; Voight 2021)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*


### Prime Norm-Shell Orbits and Counts in the Eisenstein Quaternion Order

`PaperLib.NumberTheory.QuadraticForm.MaximalQuaternionOrder.PrimeShell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MaximalQuaternionOrder/PrimeShell.lean) · 3 public theorems · 8 definitions · 607 lines

This module establishes the left unit-orbit structure of prime right factors and the exact cardinality of prime norm shells in the Eisenstein maximal quaternion order `EisensteinQuaternion`: for every prime `p` and element `v : EisensteinQuaternion` with `p ∣ v.normSq` and `¬ CoordDvd p v`, the elements `π ∈ normShell p` satisfying `CoordDvd p (v * star π)` form a single left `normShell 1`-orbit and therefore number exactly `12`. Combining the `p = 2` dyadic shell count with an explicit `ZMod p`-algebra isomorphism `ℍ[ZMod p,-1,-1,-1] ≃ M₂(ZMod p)` (for primes `p ≠ 2, 3`) and a double-counting argument on nonzero singular elements yields the prime norm-shell cardinality formula `(normShell p).card = 12 * (p + 1)` for every prime `p ≠ 3`.

**Main results**

- `EisensteinQuaternion.exists_normShell_orbit_of_prime_dvd_normSq`: left `normShell 1`-orbit characterization of prime right factors `π ∈ normShell p` satisfying `CoordDvd p (v * star π)` when `p ∣ v.normSq` and `¬ CoordDvd p v`.
- `EisensteinQuaternion.card_normShell_filter_coordDvd_mul_star`: exact count `12` of elements `π ∈ normShell p` satisfying `CoordDvd p (v * star π)` for prime `p` with `p ∣ v.normSq` and `¬ CoordDvd p v`.
- `EisensteinQuaternion.card_normShell_of_prime_ne_three`: exact prime norm-shell cardinality `(normShell p).card = 12 * (p + 1)` for every prime `p ≠ 3`.

**Literature-linked results**

- *theorem, close match* — Left unit-orbit structure and exact cardinality 12(p + 1) (for p ≠ 3) of prime norm shells in the Eisenstein maximal quaternion order. (3 declarations; Voight 2021)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*


### General Ambiguous Reduced Form Count and Müller's Conductor Recurrence

`PaperLib.NumberTheory.QuadraticForm.MeanSquare.AmbiguousCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/AmbiguousCount.lean) · 16 public theorems · 5 definitions · 1,322 lines

Flags: 1 formalization caveat

This module proves under standard Lean axioms the exact count of primitive ambiguous reduced binary quadratic forms (and `2`-torsion of the Picard group `Pic O`) for every negative quadratic discriminant `-q` (including non-fundamental discriminants), together with the algebraic conductor descent recurrence connecting `TauCeti.BinaryQuadraticForm.twoTorsionTwoFactor` to `ModularForm.mullerFactor` and `ModularForm.mullerBinaryConst`.

**Main declarations**

- `TauCeti.BinaryQuadraticForm.twoTorsionTwoFactor`: dyadic genus factor (`1`, `2`, or `4`) governing `2`-torsion for arbitrary negative quadratic discriminants `-q`.
- `TauCeti.BinaryQuadraticForm.two_mul_card_ambiguousReducedForms`: `2 * #(ambiguousReducedForms q) = twoTorsionTwoFactor q * 2 ^ #(q.primeFactors.erase 2)` for every nonzero `q` with `(-q) % 4 = 0 ∨ (-q) % 4 = 1`.
- `TauCeti.BinaryQuadraticForm.two_mul_card_pic_twoTorsion`: corresponding `2`-torsion cardinality of `Pic (QuadraticOrder.numberFieldOrder (-q) _)`.
- `ModularForm.mullerCoprimeLocalFactor`, `ModularForm.mullerPartialFactor`, `ModularForm.mullerPartialConst`: partial coprime-sieved Müller local factors and constants.
- `ModularForm.mullerPartialConst_one`: `mullerPartialConst q 1 = mullerBinaryConst q`.
- `ModularForm.mullerPartialConst_coprime_conductor`: identification of `mullerPartialConst q M` when `M.primeFactors = (-q).conductorPart.primeFactors` with the ambiguous-form Euler product.
- `ModularForm.mullerPartialConst_recurrence`: algebraic conductor-descent recurrence `mullerPartialConst q M = mullerPartialConst q (p * M) + (1 / p ^ 2) * ...`.

**Literature-linked results**

- *theorem, close match* — Exact ambiguous reduced form count for arbitrary negative discriminants and Müller's conductor descent recurrence. (16 declarations; Müller 1992; Cox 2013)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Müller 1992](https://doi.org/10.1007/bf01303063), *The mean square of Dirichlet series associated with automorphic forms*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*


### Unconditional Mean-Square Asymptotics for Gaussian and Eisenstein Binary Quadratic Forms

`PaperLib.NumberTheory.QuadraticForm.MeanSquare.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/Asymptotics.lean) · 5 public theorems · 0 definitions · 296 lines

This module proves unconditional `O(x)` mean-square asymptotics (matching W. Müller's binary formula `A_q x log x + O(x)`) under standard Lean axioms for the canonical Gaussian and Eisenstein binary quadratic forms and their associated `2 × 2` even positive-definite Gram matrices.

**Main results**

- `TauCeti.BinaryQuadraticForm.isBigO_sum_reprCount_sq_one_zero_one_sub`: `O(x)` mean-square error term for `⟨1, 0, 1⟩` (`x^2 + y^2`, discriminant `-4`) with leading constant `4`.
- `TauCeti.BinaryQuadraticForm.isBigO_sum_reprCount_sq_one_one_one_sub`: `O(x)` mean-square error term for `⟨1, 1, 1⟩` (`x^2 + x y + y^2`, discriminant `-3`) with leading constant `6`.
- `ModularForm.isBigO_sum_gramReprCount_two_smul_one_sq_sub_mullerBinaryConst`: `O(x)` mean-square error term for `(2 : ℤ) • (1 : Matrix (Fin 2) (Fin 2) ℤ)` with constant `mullerBinaryConst 4 = 4`.
- `ModularForm.isBigO_sum_gramReprCount_four_smul_one_sq_sub`, `ModularForm.not_isBigO_sum_gramReprCount_four_smul_one_sq_sub_mullerBinaryConst`: `O(x)` asymptotic with constant `2` for the imprimitive matrix `4 I_2`, and disproof of the primitive constant `mullerBinaryConst 16 = 3 / 2`.

**Literature-linked results**

- *theorem, exact match* — Unconditional A_q x log x + O(x) mean-square asymptotics for Gaussian (x² + y²) and Eisenstein (x² + xy + y²) binary quadratic forms. (5 declarations; Müller 1992; Montgomery & Vaughan 2006)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Müller 1992](https://doi.org/10.1007/bf01303063), *The mean square of Dirichlet series associated with automorphic forms*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Unconditional Binary Mean-Square Asymptotic (W. Müller's Theorem for `m = 2`)

`PaperLib.NumberTheory.QuadraticForm.MeanSquare.BinaryAsymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/BinaryAsymptotic.lean) · 5 public theorems · 1 definitions · 999 lines

This module proves W. Müller's binary mean-square asymptotic theorem unconditionally under standard Lean axioms, combining class-wise ellipse lattice-point counting, Picard-character orthogonality, the global Rankin–Selberg convolution identity, hyperbola asymptotics, and prime-by-prime conductor descent.

**Main declarations**

- `ModularForm.isBigO_summatory_picCharCoeff_one_sub`: linear-plus-`O(√x)` summatory asymptotic for the trivial Picard-character ideal-norm arithmetic function `picCharCoeff (-q) hq4 1`.
- `ModularForm.isBigO_summatory_picCharCoeff_of_ne_one`: `O(√x)` cancellation bound for the summatory function of `picCharCoeff (-q) hq4 χ` whenever `χ ≠ 1`.
- `ModularForm.isBigO_sum_reprCount_sq_coprime_conductor`: coprime-to-conductor mean-square asymptotic `∑_{1 ≤ n ≤ x, gcd(n, c) = 1} r_f(n)^2 = mullerPartialConst q M * x * log x + O(x)`.
- `ModularForm.isBigO_sum_reprCount_sq_coprime_partial`: partial-coprime mean-square asymptotic for every nonzero `M` with `M.primeFactors ⊆ (-q).conductorPart.primeFactors`, proved by induction on `q` and the missing conductor primes.
- `ModularForm.isBigO_sum_gramReprCount_sq_binary`: unconditional proof of W. Müller's binary mean-square theorem (`m = 2`) for every primitive even positive-definite symmetric integer Gram matrix `Q : Matrix (Fin 2) (Fin 2) ℤ`.

**Literature-linked results**

- *theorem, exact match* — Unconditional proof of Wolfgang Müller's binary (m = 2) mean-square asymptotic ∑_{n ≤ x} r_Q(n)² = A_q x log x + O(x). (5 declarations; Müller 1992; Buell 1989)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Müller 1992](https://doi.org/10.1007/bf01303063), *The mean square of Dirichlet series associated with automorphic forms*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*


### Conductor Descent for Primitive Binary Quadratic Forms

`PaperLib.NumberTheory.QuadraticForm.MeanSquare.ConductorDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/ConductorDescent.lean) · 7 public theorems · 1 definitions · 729 lines

This module establishes elementary conductor-descent and modular-counting results for primitive integral binary quadratic forms `f : TauCeti.BinaryQuadraticForm ℤ` under standard Lean axioms.

**Main declarations**

- `Int.sq_dvd_and_ediv_sq_emod_four_of_dvd_conductorPart`: any divisor `d ∣ D.conductorPart` of the conductor of a nonzero quadratic discriminant `D` satisfies `d ^ 2 ∣ D` and `(D / d ^ 2) % 4 ∈ {0, 1}`.
- `TauCeti.BinaryQuadraticForm.sq_dvd_discrim_and_ediv_emod_four_of_dvd_conductorPart`: discriminant-form specialization for `f : BinaryQuadraticForm ℤ`.
- `TauCeti.BinaryQuadraticForm.exists_smul_coprime_a`: a primitive form can be moved by `SL(2, ℤ)` so that its leading coefficient is not divisible by a given prime `p`.
- `TauCeti.BinaryQuadraticForm.exists_smul_coprime_a_nat`: a primitive form can be moved by `SL(2, ℤ)` so that its leading coefficient is coprime to any nonzero `M : ℕ`.
- `TauCeti.BinaryQuadraticForm.exists_conductor_descent`: for a primitive positive-definite form whose discriminant admits division by `p ^ 2` preserving the discriminant congruence mod `4`, there exists a primitive positive-definite form `g` of discriminant `f.discrim / p ^ 2` with `f.reprCount (p * m) = 0` for `p ∤ m` and `f.reprCount (p ^ 2 * m) = g.reprCount m` for all `m`.
- `TauCeti.BinaryQuadraticForm.card_zmod_not_dvd_eval_of_dvd_conductor`: for a primitive form and a conductor prime `p`, exactly `p * (p - 1)` pairs in `ZMod p × ZMod p` satisfy `f(x, y) ≠ 0`.
- `TauCeti.BinaryQuadraticForm.card_zmod_coprime_eval_of_dvd_conductor`: for a primitive form and a squarefree conductor divisor `M`, exactly `∏ p ∈ M.primeFactors, p * (p - 1)` pairs in `ZMod M × ZMod M` satisfy `Nat.Coprime (f.eval v.1.val v.2.val).natAbs M`.

**Literature-linked results**

- *theorem, close match* — Conductor-divisor congruences and modular representation fibers descending binary mean-square counts along conductors. (7 declarations; Cox 2013; Müller 1992)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Müller 1992](https://doi.org/10.1007/bf01303063), *The mean square of Dirichlet series associated with automorphic forms*


### Quadratic Character Convolutions and Square-Support Corrections

`PaperLib.NumberTheory.QuadraticForm.MeanSquare.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/Convolution.lean) · 13 public theorems · 2 definitions · 1,314 lines

This module provides reusable arithmetic identities and Dirichlet tail bounds for mean-square asymptotics of binary quadratic forms under standard Lean axioms:

- `ModularForm.quadCharArith`: arithmetic function wrapper for `TauCeti.kroneckerSym D`.
- `ModularForm.quadSqCorr`: multiplicative correction factor supported on squares `m^2` and `p₀ * r^2` (`p₀ ∤ m, r`), satisfying the Euler-product identity `((ζ * χ_D).pmul (ζ * χ_D)) = ((ζ * ζ) * (χ_D ^ 2)) * quadSqCorr p₀`.
- `ModularForm.abs_sum_quadSqCorr_div_sub_le`: explicit `O(1 / √x)` convergence of `∑_{1 ≤ n ≤ x} quadSqCorr p₀ n / n` to `6 / (π^2 * (1 + 1 / p₀))` via Möbius inversion and `hasSum_zeta_two`.
- `ModularForm.sum_abs_quadSqCorr_div_le`, `ModularForm.sum_abs_quadSqCorr_mul_log_div_le`: uniform `O(1)` bounds on `∑_{1 ≤ n ≤ x} |quadSqCorr p₀ n| / n` and `∑_{1 ≤ n ≤ x} |quadSqCorr p₀ n| * (log n / n)`.

**Main declarations**

- `ModularForm.quadCharArith`, `ModularForm.quadSqCorr`
- `ModularForm.pmul_zeta_mul_quadChar_eq`
- `ModularForm.abs_sum_quadSqCorr_div_sub_le`
- `ModularForm.sum_abs_quadSqCorr_div_le`, `ModularForm.sum_abs_quadSqCorr_mul_log_div_le`

**Literature-linked results**

- *theorem, close match* — Dirichlet convolution identities decomposing (ζ * χ_D)² against (ζ * ζ) * (χ_D * χ_D) and convergent tail bounds. (13 declarations; Müller 1992; Davenport 1980)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Müller 1992](https://doi.org/10.1007/bf01303063), *The mean square of Dirichlet series associated with automorphic forms*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Quadratic Form Half-Gram Representations and Müller's Multiplicative Factor

`PaperLib.NumberTheory.QuadraticForm.MeanSquare.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/Defs.lean) · 50 public theorems · 7 definitions · 897 lines

Flags: 2 formalization caveats

This module develops reusable arithmetic infrastructure under standard Lean axioms for half-Gram representation numbers of even positive-definite symmetric integer matrices, their bridge to `TauCeti.BinaryQuadraticForm ℤ`, and W. Müller's multiplicative binary mean-square factor and constant:

- `ModularForm.intGramQuad`, `ModularForm.IsPrimitiveEvenPosDefGram`, `ModularForm.gramReprCount`: half-Gram integer quadratic form `q_Q(x) = (xᵀ Q x) / 2`, primitive even positive-definite Gram matrices, prime-divisibility characterization, and finite norm-shell representation counts `r_Q(n)`.
- `TauCeti.BinaryQuadraticForm.evenGram`: associated `2 × 2` even Gram matrix `![![2a, b], ![b, 2c]]` of a binary quadratic form, with determinant `-f.discrim`, quadratic-form evaluation identity, characterizations of `IsEvenPosDefGram` and `IsPrimitiveEvenPosDefGram`, and equality `gramReprCount f.evenGram n = f.reprCount n` for positive-definite forms.
- `ModularForm.mullerFactor`, `ModularForm.mullerBinaryConst`: W. Müller's multiplicative factor `A(q)` and binary mean-square constant `A_q = 12 (A(q) / q) ∏_{p ∣ q} (1 + 1 / p)⁻¹`, with multiplicativity, prime-power formulas, positivity, and evaluations `A_3 = 6`, `A_4 = 4`, and `A_{16} = 3 / 2`.

**Main declarations**

- `ModularForm.intGramQuad`, `ModularForm.two_mul_intGramQuad`, `ModularForm.intGramQuad_nonneg`, `ModularForm.intGramQuad_eq_zero_iff`, `ModularForm.intGramQuad_pos_of_ne_zero`.
- `ModularForm.IsPrimitiveEvenPosDefGram`, `ModularForm.isPrimitiveEvenPosDefGram_iff`, `ModularForm.isPrimitiveEvenPosDefGram_iff_not_exists_prime_dvd`, `ModularForm.isPrimitiveEvenPosDefGram_two_smul_one`, `ModularForm.isEvenPosDefGram_four_smul_one_fin_two`, `ModularForm.not_isPrimitiveEvenPosDefGram_four_smul_one_fin_two`.
- `ModularForm.gramReprCount`, `ModularForm.IsEvenPosDefGram.finite_intGramQuad_eq`, `ModularForm.gramReprCount_zero`, `ModularForm.gramReprCount_two_smul_mul_two`, `ModularForm.gramReprCount_two_smul_mul_two_add_one`.
- `TauCeti.BinaryQuadraticForm.evenGram`, `TauCeti.BinaryQuadraticForm.det_evenGram`, `TauCeti.BinaryQuadraticForm.intGramQuad_evenGram`, `TauCeti.BinaryQuadraticForm.isEvenPosDefGram_evenGram`, `TauCeti.BinaryQuadraticForm.isPrimitiveEvenPosDefGram_evenGram`, `TauCeti.BinaryQuadraticForm.gramReprCount_evenGram`.
- `ModularForm.mullerFactor`, `ModularForm.isMultiplicative_mullerFactor`, `ModularForm.mullerFactor_two_pow`, `ModularForm.mullerFactor_prime_pow_of_odd`, `ModularForm.mullerFactor_pos`, `ModularForm.mullerBinaryConst`, `ModularForm.mullerBinaryConst_pos`, `ModularForm.mullerBinaryConst_three`, `ModularForm.mullerBinaryConst_four`, `ModularForm.mullerBinaryConst_sixteen`.

**Literature-linked results**

- *theorem, exact match* — Bijection with binary quadratic form representations for 2 × 2 even Gram matrices and multiplicativity/positivity of Müller's factor. (50 declarations; Müller 1992; Cox 2013)

**Sources**: [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Müller 1992](https://doi.org/10.1007/bf01303063), *The mean square of Dirichlet series associated with automorphic forms*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*


### Elementary Ellipse Lattice Point Counting with Congruences

`PaperLib.NumberTheory.QuadraticForm.MeanSquare.EllipseLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/EllipseLattice.lean) · 8 public theorems · 2 definitions · 832 lines

This module proves elementary `O(√x)` lattice-point counting asymptotics in ellipses `{ (u, v) ∈ ℤ² | 1 ≤ f(u, v) ≤ x }` subject to congruence conditions `(u, v) ≡ (u₀, v₀) (mod M)` for every positive-definite integral binary quadratic form `f : TauCeti.BinaryQuadraticForm ℤ`, using only standard Lean axioms.

**Main declarations**

- `TauCeti.BinaryQuadraticForm.ellipseLatticeCountMod`: counts integer lattice points `(u, v)` with `1 ≤ f(u, v) ≤ x` and `(u, v) ≡ (u₀, v₀) (mod M)`.
- `TauCeti.BinaryQuadraticForm.sum_ellipseLatticeCountMod_eq_sum_reprShell_filter`: summing `ellipseLatticeCountMod` over a residue set `S ⊆ (ZMod M)²` equals the sum of shell counts filtered by `S`.
- `TauCeti.BinaryQuadraticForm.isBigO_ellipseLatticeCountMod_sub`: `ellipseLatticeCountMod f M u₀ v₀ x - (2 π / (M² √(-Δ(f)))) x = O(√x)`.
- `TauCeti.BinaryQuadraticForm.isBigO_sum_reprCount_sub`: unrestricted ellipse lattice count `∑_{1 ≤ n ≤ x} r_f(n) - (2 π / √(-Δ(f))) x = O(√x)`.
- `TauCeti.BinaryQuadraticForm.isBigO_sum_reprCount_coprime_subset_sub`: subset-filtered ellipse count `O(√x)` asymptotic for any `S : Finset (ZMod M × ZMod M)`.
- `TauCeti.BinaryQuadraticForm.isBigO_sum_reprCount_coprime_sub`: coprime-filtered sum `∑_{1 ≤ n ≤ x, gcd(n, M) = 1} r_f(n)` with `O(√x)` error term.

**Literature-linked results**

- *theorem, close match* — Asymptotic π x / (M² √|D|) + O(√x) lattice-point count in binary quadratic ellipses under mod-M congruences. (8 declarations; Cox 2013; Davenport 1980)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Epstein Zeta Higher Moments and Convergence

`PaperLib.NumberTheory.QuadraticForm.MeanSquare.Epstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/Epstein.lean) · 5 public theorems · 2 definitions · 859 lines

This module defines the higher-moment Epstein zeta Dirichlet series `Z_{f, k}(s)` for positive- definite integral binary quadratic forms `f : TauCeti.BinaryQuadraticForm ℤ`, proves the universal divisor bound `f.reprCount n ≤ 24 * (-f.discrim).natAbs * n.divisors.card ^ 2`, establishes absolute convergence (`LSeriesSummable`) on the half-plane `1 < s.re` for every `k : ℕ`, and proves the punctured lattice double-sum identity at `k = 1`.

**Main declarations**

- `TauCeti.BinaryQuadraticForm.reprCount_le_mul_card_divisors_sq`: universal divisor bound `f.reprCount n ≤ 24 * (-f.discrim).natAbs * n.divisors.card ^ 2` for `n ≥ 1`.
- `TauCeti.BinaryQuadraticForm.epsteinZetaMoment`, `TauCeti.BinaryQuadraticForm.epsteinZeta`: the `k`-th Epstein zeta moment `Z_{f, k}(s)` and Epstein zeta function `Z_f(s) = Z_{f, 1}(s)`.
- `TauCeti.BinaryQuadraticForm.LSeriesSummable_reprCount_pow`: absolute convergence of `Z_{f, k}(s)` on `1 < s.re`.
- `TauCeti.BinaryQuadraticForm.epsteinZeta_eq_tsum_ne_zero`: punctured lattice double-series identity `Z_f(s) = ∑' p : {p : ℤ × ℤ // p ≠ 0}, (f.eval p.1.1 p.1.2 : ℂ) ^ (-s)` for `1 < s.re`.

**Literature-linked results**

- *theorem, close match* — Divisor-square upper bound on r_f(n) and absolute convergence of higher-moment Epstein zeta series for Re(s) > 1. (5 declarations; Müller 1992; Montgomery & Vaughan 2006)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Müller 1992](https://doi.org/10.1007/bf01303063), *The mean square of Dirichlet series associated with automorphic forms*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Hyperbola Mean-Square Bounds for Character-Twisted Divisor Functions

`PaperLib.NumberTheory.QuadraticForm.MeanSquare.HyperbolaBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/HyperbolaBounds.lean) · 5 public theorems · 1 definitions · 1,416 lines

This module proves under standard Lean axioms the Dirichlet hyperbola and partial-summation bounds needed to establish `O(x)` mean-square asymptotics for binary quadratic forms with character-twisted divisor representation numbers, together with the explicit `L(1, χ_{-4}) = π / 4` and `L(1, χ_{-3}) = π / (3 √3)` evaluations and bounded character-sum estimates.

**Main declarations**

- `ModularForm.lval_neg_four`: `Tendsto (fun K ↦ ∑ n ∈ Icc 1 K, quadCharArith (-4) n / n) atTop (𝓝 (π / 4))`.
- `ModularForm.lval_neg_three`: `Tendsto (fun K ↦ ∑ n ∈ Icc 1 K, quadCharArith (-3) n / n) atTop (𝓝 (π / (3 * √3)))`.
- `ModularForm.abs_summatory_quadChar_neg_four_le`, `ModularForm.abs_summatory_quadChar_neg_three_le`: uniform `≤ 1` character summatory bounds.
- `ModularForm.isBigO_summatory_pmul_zeta_mul_quadChar_sub`: `O(x)` error bound for `summatory ((ζ * χ_D).pmul (ζ * χ_D)) x - L^2 * (6 / (π^2 (1 + 1/p₀))) * x * log x`.

**Literature-linked results**

- *theorem, close match* — Dirichlet hyperbola and Abel partial-summation bounds for character-twisted divisor convolutions, plus L(1, χ_{-4}) and L(1, χ_{-3}). (5 declarations; Montgomery & Vaughan 2006; Müller 1992)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Müller 1992](https://doi.org/10.1007/bf01303063), *The mean square of Dirichlet series associated with automorphic forms*


### Hyperbola Mean-Square Engine, Square-Möbius Corrections, and Chebyshev Identity

`PaperLib.NumberTheory.QuadraticForm.MeanSquare.HyperbolaEngine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/HyperbolaEngine.lean) · 28 public theorems · 4 definitions · 1,386 lines

Flags: 1 formalization caveat

Self-contained analytic and algebraic engine under standard Lean axioms for Dirichlet convolution mean-square asymptotics of complex arithmetic functions:

1. **Discrete Abel summation and hyperbola mean-square asymptotics**: given a nonnegative majorant `a₁` with `S_{a₁}(x) = α x + O(√x)` and complex functions `f, g` dominated by `a₁`, proves `S_{f * g}(x) = α^2 x log x + O(x)` for two linear inputs, `S_{f * g}(x) = O(x)` when one factor is `O(√x)`, and convolution stability under rapidly convergent corrections.
2. **Square-Möbius and finite ramified corrections**: multiplicativity, prime-power values, Dirichlet series at `s = 1`, `O(x⁻¹/²)` tail bounds, and weighted absolute sum bounds for `sqMob S`, `ramFin R ε`, and `sqMob (C ∪ R) * ramFin R ε`.
3. **Local Rankin–Selberg Chebyshev identity**: decomposition of `U_k(α) U_k(β)` as a difference of convolutions of `U_j(α β⁻¹)` and `U_m(α β)`.

**Main declarations**

- `ModularForm.isBigO_summatory_mul_sub_of_linear_linear`, `ModularForm.isBigO_summatory_mul_of_sqrt_left`, `ModularForm.isBigO_summatory_mul_of_sqrt_right`, `ModularForm.isBigO_summatory_mul_corr_sub`, `ModularForm.isBigO_summatory_mul_corr_of_isBigO`
- `ModularForm.sqMob`, `ModularForm.isMultiplicative_sqMob`, `ModularForm.sqMob_prime_pow`, `ModularForm.norm_sqMob_le_one`, `ModularForm.hasSum_sqMob_div`, `ModularForm.isBigO_sum_sqMob_div_sub`, `ModularForm.exists_bound_sum_norm_sqMob_div`, `ModularForm.exists_bound_sum_norm_sqMob_mul_log_div`
- `ModularForm.ramFin`, `ModularForm.isMultiplicative_ramFin`, `ModularForm.ramFin_prime_pow`, `ModularForm.ramFin_eq_zero_of_gt_prod`, `ModularForm.sum_ramFin_div_eq_prod`, `ModularForm.exists_bound_sum_norm_sqMob_mul_ramFin_div`, `ModularForm.exists_bound_sum_norm_sqMob_mul_ramFin_mul_log_div`, `ModularForm.isBigO_sum_sqMob_mul_ramFin_div_sub`, `ModularForm.isBigO_sum_sqMob_mul_ramFin_one_div_sub`
- `ModularForm.chebyshevRankinSum`, `ModularForm.chebyshevRankinSum_mul_eq`

**Literature-linked results**

- *theorem, close match* — General hyperbola mean-square asymptotic engine and Chebyshev–Rankin local identity for degree-2 Euler factors. (28 declarations; Müller 1992; Davenport 1980)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Müller 1992](https://doi.org/10.1007/bf01303063), *The mean square of Dirichlet series associated with automorphic forms*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Representation-Ideal Bijection and Prime Splitting in Quadratic Orders

`PaperLib.NumberTheory.QuadraticForm.MeanSquare.IdealReprBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/IdealReprBijection.lean) · 6 public theorems · 0 definitions · 845 lines

This module establishes the exact correspondence between integer representations of positive integers coprime to the conductor by primitive positive-definite binary quadratic forms and ideals of the maximal order in a given Picard class of the quadratic order, together with the triviality of Picard classes of rational primes coprime to the conductor and the prime splitting trichotomy in quadratic number fields, under standard Lean axioms.

**Main declarations**

- `ModularForm.mem_integralIdealsPrimeTo_conductorModulus_iff_coprime`: a nonzero ideal of `𝓞 K` is coprime to the conductor modulus of the quadratic order of discriminant `D` if and only if its absolute norm is coprime to `D.conductorPart`.
- `ModularForm.absNorm_integralIdealsAwayConductorEquiv`: extending an ideal of an order coprime to the conductor to `𝓞 K` preserves its quotient cardinality (absolute norm).
- `TauCeti.BinaryQuadraticForm.reprCount_eq_orderUnitCount_mul_card_ideals`: for a primitive positive-definite binary quadratic form `f` of discriminant `-q` and any `n ≥ 1` coprime to `(-q).conductorPart`, `f.reprCount n` equals `orderUnitCount (-q)` times the number of nonzero ideals of `𝓞 K` of absolute norm `n` that are prime to the conductor and lie in the inverse Picard class of `f`.
- `ModularForm.span_natPrime_mem_integralIdealsPrimeTo_conductorModulus` and `ModularForm.picClass_span_natPrime`: for a rational prime `p` not dividing `D.conductorPart`, the ideal `p 𝓞 K` is prime to the conductor and has trivial Picard class in `Pic O`.
- `ModularForm.quadratic_prime_splitting_cases`: for a quadratic number field `K = QuadraticAlgebra ℚ (D : ℚ) 0` and a rational prime `p`, the ideal `p 𝓞 K` is split, inert, or ramified, with ramification occurring if and only if `p ∣ D.fundamentalDiscrPart`.

**Literature-linked results**

- *theorem, exact match* — Exact bijection between coprime representations by primitive reduced binary forms and maximal-order ideals in a Picard class. (6 declarations; Cox 2013; Cohen 1993)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### W. Müller's Mean-Square Theorem for Quadratic Form Representation Numbers

`PaperLib.NumberTheory.QuadraticForm.MeanSquare.MullerPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/MullerPillar.lean) · 10 public theorems · 0 definitions · 268 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module provides W. Müller's (1992) mean-square asymptotic theorem (*Monatsh. Math.* **113**, 121–159, Theorem 6.1) on canonical `Matrix (Fin m) (Fin m) ℤ` half-Gram carriers for primitive even positive-definite symmetric integer Gram matrices in `m ≥ 3` and `m = 2` variables, together with ergonomic corollaries for `Icc 0 ⌊x⌋₊` sums, asymptotic equivalences, and `TauCeti.BinaryQuadraticForm ℤ`.

**Megatheorems (literature results taken as axioms)**

- `muller_gramReprCount_sq_sum_higher` — W. Müller's mean-square theorem in dimension `m ≥ 3` [Müller 1992]

**Main declarations**

- `ModularForm.muller_gramReprCount_sq_sum_higher`: W. Müller's Theorem 6.1 (`m ≥ 3`) for primitive even positive-definite Gram matrices `Q : Matrix (Fin m) (Fin m) ℤ`, yielding `B > 0` with `∑_{1 ≤ n ≤ ⌊x⌋₊} r_Q(n)^2 = B x^(m - 1) + O(x^((m - 1)(4 m - 5) / (4 m - 3)))`.
- `ModularForm.muller_gramReprCount_sq_sum_binary`: unconditional proof of W. Müller's Theorem 6.1 (`m = 2`) for primitive even positive-definite Gram matrices `Q : Matrix (Fin 2) (Fin 2) ℤ`, yielding `∑_{1 ≤ n ≤ ⌊x⌋₊} r_Q(n)^2 = mullerBinaryConst Q.det.natAbs * x * log x + O(x)`.
- `ModularForm.muller_gramReprCount_sq_sum_Icc_zero_higher`, `ModularForm.muller_gramReprCount_sq_sum_Icc_zero_binary`: `Icc 0 ⌊x⌋₊` summatory corollaries.
- `ModularForm.muller_gramReprCount_sq_sum_isEquivalent_higher`, `ModularForm.muller_gramReprCount_sq_sum_isEquivalent_binary`, `ModularForm.tendsto_gramReprCount_sq_sum_div_higher`, `ModularForm.tendsto_gramReprCount_sq_sum_div_binary`: `Asymptotics.IsEquivalent` and `Tendsto` leading-order corollaries.
- `TauCeti.BinaryQuadraticForm.muller_reprCount_sq_sum`, `TauCeti.BinaryQuadraticForm.muller_reprCount_sq_sum_Icc_zero`, `TauCeti.BinaryQuadraticForm.muller_reprCount_sq_sum_isEquivalent`: unconditional corollaries for primitive positive-definite binary quadratic forms `f : TauCeti.BinaryQuadraticForm ℤ`.

**Literature-linked results**

- *theorem, exact match* — Wolfgang Müller's higher-dimensional mean-square asymptotic theorem for representation numbers of primitive even positive-definite symmetric integer Gram matrices in m ≥ 3 variables. (1 declaration; Müller 1992)
- *theorem, exact match* — Unified packaging and corollaries of W. Müller's mean-square theorem across m = 2 (B x log x + O(x)) and m ≥ 3 (B x^{m-1} + O(x^{(m-1)(4m-5)/(4m-3)})). (10 declarations; Müller 1992)

**Sources**: [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Müller 1992](https://doi.org/10.1007/bf01303063), *The mean square of Dirichlet series associated with automorphic forms*


### Picard-Character Ideal-Norm Coefficients and Global Rankin–Selberg Convolution

`PaperLib.NumberTheory.QuadraticForm.MeanSquare.RankinConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/RankinConvolution.lean) · 10 public theorems · 4 definitions · 940 lines

This module defines the Picard-group character-weighted ideal-norm arithmetic function `ModularForm.picCharCoeff` and its real nonnegative majorant `ModularForm.picTrivialCoeff` for a quadratic order `O = TauCeti.QuadraticOrder.numberFieldOrder D hD` (`D % 4 = 0 ∨ D % 4 = 1`, `[Fact (¬ IsSquare D)]`), establishes their multiplicativity and uniform majorization bounds, and proves the exact global Rankin–Selberg convolution identity for pointwise products of two Picard-character ideal-norm arithmetic functions under standard Lean axioms.

**Main declarations**

- `ModularForm.picCharCoeff`, `ModularForm.picCharCoeff_def`, `ModularForm.picCharCoeff_apply`, `ModularForm.picCharCoeff_eq_zero_of_not_coprime`, `ModularForm.isMultiplicative_picCharCoeff`: character-weighted ideal-norm arithmetic function supported on ideals prime to the conductor, together with vanishing at non-coprime norms and multiplicativity.
- `ModularForm.picTrivialCoeff`, `ModularForm.picTrivialCoeff_def`, `ModularForm.picTrivialCoeff_apply`, `ModularForm.picTrivialCoeff_nonneg`, `ModularForm.picCharCoeff_one`, `ModularForm.norm_picCharCoeff_le`: real nonnegative majorant counting ideals of norm `n` coprime to the conductor, its identification with the trivial character coefficient, and the bound `‖picCharCoeff D hD χ n‖ ≤ picTrivialCoeff D hD n`.
- `ModularForm.picCharCoeff_pmul_eq_convolution`: exact global Rankin–Selberg convolution identity expressing `(picCharCoeff D hD χ).pmul (picCharCoeff D hD ψ)` as the Dirichlet convolution of `picCharCoeff D hD (χ * ψ⁻¹) * picCharCoeff D hD (χ * ψ)` with the square-Möbius and finite ramified correction factors `sqMob (C₀ ∪ R₀) * ramFin R₀ ε`.

**Literature-linked results**

- *theorem, close match* — Multiplicativity, Ramanujan bounds, and global Rankin–Selberg convolution decomposition over Picard characters. (10 declarations; Müller 1992; Cohen 1993)

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Müller 1992](https://doi.org/10.1007/bf01303063), *The mean square of Dirichlet series associated with automorphic forms*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Hasse–Minkowski Isotropy, Meyer's Theorem, and Indefinite Integral Forms

`PaperLib.NumberTheory.QuadraticForm.Meyer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/Meyer.lean) · 33 public theorems · 3 definitions · 989 lines

This module proves ternary and full Hasse–Minkowski isotropy over number fields (`rk ≥ 3`) and `ℚ` (all ranks), Meyer's isotropy theorem over `ℚ` and `ℤ` (`rk ≥ 5`), arbitrarily negative primitive vectors in indefinite integral forms (`rk ≥ 2`, signature `(1, 1)`), and explicit rank-`5` non-vacuity and rank-`4` sharpness witnesses:

1. **Ternary Hasse–Minkowski & quaternion splitting**: isotropy of `⟨w₀, w₁, w₂⟩` iff `ℍ[K, -w₁/w₀, -w₂/w₀]` splits (`not_anisotropic_weightedSumSquares_ternary_iff_isSplittingField`) and ternary Hasse–Minkowski over `K : Type` and `ℚ`.
2. **Full Hasse–Minkowski isotropy**: rank `≥ 3` over number fields `K : Type` and all ranks over `ℚ` (`QuadraticForm.isLocallyIsotropic_iff_not_anisotropic_rat`).
3. **Meyer's theorem (`rk ≥ 5`, over `ℚ` and `ℤ`)**: indefinite rational forms of rank `≥ 5` are isotropic, and symmetric bilinear forms on finite free `ℤ`-modules of rank `≥ 5` whose real extension is indefinite (or satisfies `HasHodgeIndexAt`) admit nonzero primitive isotropic vectors.
4. **Arbitrarily negative primitive vectors (`rk ≥ 2`, signature `(1, 1)`)**: indefinite integral forms of rank `≥ 2` admit primitive vectors `x` with `B x x ≤ -N` for every `N : ℤ`.
5. **Non-vacuity & sharpness witnesses**: indefinite rank-`5` witnesses `meyerRankFiveFormRat` and `lorentzForm ℤ 4`, rank-`2` witness `lorentzForm ℤ 1`, and rank-`4` sharpness counterexample `sharpnessRankFourFormRat` (`⟨1, -2, 3, -6⟩`, locally anisotropic at `ℚ_3`).

**Main declarations**

- `QuadraticForm.not_anisotropic_weightedSumSquares_ternary_iff_isSplittingField`, `QuadraticForm.not_anisotropic_of_isLocallyIsotropic_ternary`, `QuadraticForm.not_anisotropic_of_isLocallyIsotropic_ternary_rat`, `QuadraticForm.not_anisotropic_of_isLocallyIsotropic_of_three_le_finrank`, `QuadraticForm.isLocallyIsotropic_iff_not_anisotropic_of_three_le_finrank`, `QuadraticForm.not_anisotropic_of_isLocallyIsotropic_rat`, `QuadraticForm.isLocallyIsotropic_iff_not_anisotropic_rat`.
- `QuadraticForm.exists_pos_neg_iff_exists_pos_neg_baseChange_real`, `QuadraticForm.not_anisotropic_atRealPlace_of_exists_pos_neg`, `QuadraticForm.not_anisotropic_of_five_le_finrank_of_forall_realPlace`, `QuadraticForm.not_anisotropic_of_five_le_finrank_of_indefinite`, `QuadraticForm.not_anisotropic_of_five_le_finrank_of_baseChange_real_indefinite`.
- `LinearMap.BilinForm.exists_pos_neg_iff_exists_pos_neg_baseChange_real`, `LinearMap.BilinForm.HasHodgeIndexAt.exists_pos_neg`, `LinearMap.BilinForm.exists_primitive_isotropic_of_five_le_finrank`, `LinearMap.BilinForm.exists_primitive_isotropic_of_five_le_finrank_of_hasHodgeIndexAt`, `LinearMap.BilinForm.exists_primitive_le_of_exists_neg`, `LinearMap.BilinForm.exists_primitive_le_of_indefinite`, `LinearMap.BilinForm.exists_primitive_le_of_hasHodgeIndexAt`.
- `QuadraticForm.meyerRankFiveFormRat`, `QuadraticForm.sharpnessRankFourFormRat`, `QuadraticForm.anisotropic_sharpnessRankFourFormRat_atFinitePlace`, `QuadraticForm.anisotropic_sharpnessRankFourFormRat`, `LinearMap.BilinForm.exists_primitive_isotropic_lorentzForm_four`, `LinearMap.BilinForm.exists_primitive_le_lorentzForm_one`.

**Literature-linked results**

- *theorem, exact match* — Meyer's isotropy theorem in rank ≥ 5 over ℚ and ℤ, rank-4 sharpness counterexample, and indefinite vector bounds. (33 declarations; Kitaoka 1993; Lam 2005)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*


### Atkin–Lehner Partial Dualization, Scaled Inverse Gram Matrices, and Lattice Characters

`PaperLib.NumberTheory.QuadraticForm.PartialDualLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/PartialDualLattice.lean) · 60 public theorems · 8 definitions · 779 lines

Flags: 1 formalization caveat

This module develops Atkin–Lehner partial dualization of integral symmetric lattices over `ℚ`, scaled adjugate inverse Gram matrices and their bridge to `TauCeti.IntegralLattice.level`, lower/upper-triangular determinant and adjugate certificates over domains, and quadratic Kronecker characters of integral lattices and Gram matrices:

1. **Prime-divisor-supported localization and partial dualization**: `Nat.IsPrimeDivisorSupported d k` characterizes positive multipliers `k` whose prime factors all divide `d`, inducing the localized `ℤ`-submodule `Submodule.localizeAtPrimes d M`, the partial dualization operator `TauCeti.IntegralLattice.partialDualAt L d M = L.dualCarrier ⊓ Submodule.localizeAtPrimes d M`, and the Atkin–Lehner partial dual carrier `TauCeti.IntegralLattice.partialDualCarrier L d`, satisfying the multiplicative composition law `L.partialDualAt d₂ (L.partialDualCarrier d₁) = L.partialDualCarrier (d₁ * d₂)`.
2. **Level multiples and scaled inverse Gram matrices**: `Matrix.IsLevelMultiple S N` and `Matrix.scaledInverseGram S N` give an integral-matrix criterion for `(N : ℚ) • S⁻¹` to be integral with even diagonal entries, bridged for every nondegenerate `L : TauCeti.IntegralLattice V` and carrier basis `b` via `(L.gramMatrix b).IsLevelMultiple N ↔ L.level ∣ N`.
3. **Triangular determinant and adjugate certificates**: `Matrix.det_eq_of_isLowerTriangular_mul_isUpperTriangular` and `Matrix.adjugate_eq_of_mul_eq_smul_one` certify determinants and adjugates over commutative domains without brute-force cofactor expansion.
4. **Quadratic Kronecker characters**: `TauCeti.IntegralLattice.quadraticChar` and `Matrix.latticeQuadraticChar`, together with square-factor invariance `TauCeti.kroneckerSym_sq_mul_left_of_coprime` and triviality on even half-rank square determinants.

**Main declarations**

- `Nat.IsPrimeDivisorSupported`, `Nat.exists_mul_isPrimeDivisorSupported`, `Nat.isPrimeDivisorSupported_mul_left_iff`, `Nat.isPrimeDivisorSupported_prime_iff`: positive integers supported on the prime divisors of `d` and their multiplicative factorization.
- `Submodule.localizeAtPrimes`, `TauCeti.IntegralLattice.partialDualAt`, `TauCeti.IntegralLattice.partialDualCarrier`, `TauCeti.IntegralLattice.partialDualAt_partialDualCarrier`: prime-divisor localization of `ℤ`-submodules, partial dualization of integral lattices, and multiplicative composition.
- `Matrix.IsLevelMultiple`, `Matrix.scaledInverseGram`, `Matrix.mul_scaledInverseGram`, `Matrix.scaledInverseGram_mul`, `TauCeti.IntegralLattice.isLevelMultiple_gramMatrix_iff`, `TauCeti.IntegralLattice.isLeast_isLevelMultiple_gramMatrix`: level multiples, scaled adjugate inverse Gram matrices, and equivalence with `L.level ∣ N`.
- `Matrix.det_eq_of_isLowerTriangular_mul_isUpperTriangular`, `Matrix.adjugate_eq_of_mul_eq_smul_one`: triangular determinant and adjugate certificates over commutative rings without zero divisors.
- `TauCeti.kroneckerSym_sq_mul_left_of_coprime`, `TauCeti.IntegralLattice.quadraticChar`, `Matrix.latticeQuadraticChar`, `TauCeti.IntegralLattice.quadraticChar_eq_one_of_sq`, `Matrix.latticeQuadraticChar_eq_one_of_sq`: quadratic Kronecker characters and triviality for square determinants at even half-rank.

**Literature-linked results**

- *theorem, close match* — Level-divisibility criteria, involutive duality of partial dualization, and determinant/character transformation laws. (60 declarations; O’Meara 1973; Voight 2021)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*


### Diagonal Ternary Quadratic Forms: Definitions, Identities, and Binary Refinements

`PaperLib.NumberTheory.QuadraticForm.TernaryDiagonal.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/TernaryDiagonal/Defs.lean) · 25 public theorems · 2 definitions · 372 lines

This module defines representation predicates and exceptional sets for positive-definite diagonal ternary quadratic forms $a x^2 + b y^2 + c z^2$, establishes the equivalence with `QuadraticMap.weightedSumSquares` over $\mathbb{Z}$, proves algebraic binary and Jacobi ternary identities over arbitrary commutative rings, and derives binary parity/coprimality refinements and Jacobi's odd-triple ternary refinement over $\mathbb{Z}$.

**Main declarations**

- `Nat.IsDiagTernaryRepr`, `Nat.isDiagTernaryRepr_def`, `Nat.isDiagTernaryRepr_iff`, `Nat.isDiagTernaryRepr_iff_nat`, `Nat.isDiagTernaryRepr_iff_weightedSumSquares`, `Nat.isDiagTernaryRepr_zero`, `Nat.IsDiagTernaryRepr.sq_mul`, `Nat.isDiagTernaryRepr_one_one_one_iff`, `Nat.diagTernaryExceptionalSet`, `Nat.diagTernaryExceptionalSet_def`, `Nat.mem_diagTernaryExceptionalSet_iff`: diagonal ternary representability and exceptional sets $E(a x^2 + b y^2 + c z^2)$.
- `four_mul_sq_add_three_mul_sq_eq_add`, `four_mul_sq_add_three_mul_sq_eq_sub`, `three_mul_sq_add_two_mul_sq`, `nine_mul_sq_add_two_mul_sq_sub`, `nine_mul_sq_add_two_mul_sq_add`, `twelve_mul_sq_add_sq_add_sq`: algebraic binary identities and Jacobi's ternary identity over commutative rings.
- `Int.exists_odd_sq_add_three_mul_sq_of_emod_eight_eq_four`, `Int.exists_gcd_six_eq_one_sq_add_three_mul_sq_of_odd`, `Int.exists_isCoprime_six_sq_add_three_mul_sq_of_odd`, `Int.exists_gcd_three_eq_one_sq_add_two_mul_sq`, `Int.exists_gcd_six_eq_one_sq_add_two_mul_sq_of_emod_eight_eq_three`, `Int.exists_odd_sq_add_two_mul_sq_add_six_mul_sq_of_odd`: binary parity/coprimality refinements and Jacobi's odd-triple ternary refinement.

**Literature-linked results**

- *theorem, close match* — Equivalence with weighted sums of squares, scaling/permutation symmetries, and binary specialization identities. (25 declarations; Dickson 1927; Kitaoka 1993)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Dickson 1927](https://doi.org/10.1090/s0002-9904-1927-04312-9), *Integers represented by positive ternary quadratic forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*


### Dickson's Exceptional Sets for Diagonal Ternary Quadratic Forms

`PaperLib.NumberTheory.QuadraticForm.TernaryDiagonal.Dickson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/TernaryDiagonal/Dickson.lean) · 14 public theorems · 0 definitions · 682 lines

This module determines the exact exceptional sets for the five positive-definite diagonal ternary quadratic forms $x^2 + y^2 + z^2$, $x^2 + y^2 + 2z^2$, $x^2 + 2y^2 + 3z^2$, $x^2 + 3y^2 + 3z^2$, and $x^2 + y^2 + 3z^2$, together with odd-tail parity refinements used in polygonal-number decompositions. The $(1, 1, 1)$, $(1, 1, 2)$, and $(1, 2, 3)$ cases follow from the Gauss–Legendre three-square theorem (`PaperLib.NumberTheory.QuadraticForm.ThreeSquares.GaussLegendre`), while the $(1, 1, 3)$ and $(1, 3, 3)$ cases combine bordered determinant-$3$ matrices, Dirichlet primes in arithmetic progressions, Jacobi reciprocity, and Hermite's determinant-$3$ reduction (`PaperLib.NumberTheory.QuadraticForm.TernaryDiagonal.Reduction`).

**Main declarations**

- `Nat.diagTernaryExceptionalSet_one_one_one`: $E(x^2 + y^2 + z^2) = \{4^k(8l + 7) \mid k, l \in \mathbb{N}\}$.
- `Nat.exists_odd_sq_add_two_mul_sq_add_six_mul_sq_eq_twenty_four_mul_add_nine`: representation of $24n + 9$ as $u^2 + 2v^2 + 6w^2$ with $u, v, w$ odd.
- `Nat.isDiagTernaryRepr_one_one_two_iff`, `Nat.isDiagTernaryRepr_one_two_three_iff`, `Nat.isDiagTernaryRepr_one_two_three_iff_six_mul`, `Nat.diagTernaryExceptionalSet_one_one_two`, `Nat.diagTernaryExceptionalSet_one_two_three`: reduction of $(1, 1, 2)$ and $(1, 2, 3)$ to three squares and their exact exceptional sets.
- `Nat.four_mul_isDiagTernaryRepr_one_one_three_iff`, `Nat.isDiagTernaryRepr_one_three_three_iff_three_mul`, `Nat.isDiagTernaryRepr_one_one_three_iff_three_mul`, `Nat.diagTernaryExceptionalSet_one_three_three`, `Nat.diagTernaryExceptionalSet_one_one_three`, `Nat.exists_odd_sq_add_sq_add_three_mul_sq_eq_four_mul`, `Nat.exists_odd_sq_add_sq_add_three_mul_sq_eq_twenty_four_mul_add_eight`: $4$-adic and $3$-adic reductions, Dickson's exceptional sets for $(1, 3, 3)$ and $(1, 1, 3)$, and odd-tail parity refinements for $x^2 + y^2 + 3z^2$.

**Literature-linked results**

- *theorem, exact match* — Dickson's exact exceptional-set classifications for (1,1,1), (1,1,2), (1,2,3), (1,3,3), and (1,1,3) diagonal ternary forms. (14 declarations; Dickson 1927; Kitaoka 1993)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Dickson 1927](https://doi.org/10.1090/s0002-9904-1927-04312-9), *Integers represented by positive ternary quadratic forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*


### Holzer's Theorem and Finite-Box Decidability for Diagonal Ternary Conics

`PaperLib.NumberTheory.QuadraticForm.TernaryDiagonal.Holzer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/TernaryDiagonal/Holzer.lean) · 13 public theorems · 8 definitions · 866 lines

This module formalizes Holzer's theorem (Mordell, *Diophantine Equations*, Chapter 7, Theorem 5) on small integer solutions to diagonal ternary quadratic equations $a X^2 + b Y^2 + c Z^2 = 0$, together with the resulting finite-box decision procedure over $\mathbb{Z}$ and its equivalence with isotropy of `QuadraticMap.weightedSumSquares ℤ ![a, b, c]`:

1. **Projective secant identities**: over any commutative ring $R$, the tangent-secant map $(X', Y', Z') = (x Q - 2 p_1 B, y Q - 2 p_2 B, z Q - 2 p_3 B)$ scales the diagonal form $\langle d, -b, -c \rangle$ by $Q^2$ and satisfies the divisibility relation $x X' + b(y p_1 - x p_2)^2 + c(z p_1 - x p_3)^2 = -p_1^2 \langle d, -b, -c \rangle(x, y, z)$.
2. **Holzer's theorem**: whenever $b, c > 0$ and $a X^2 + b Y^2 + c Z^2 = 0$ admits a nontrivial integer solution, it admits a nontrivial integer solution $(X_0, Y_0, Z_0)$ inside Mordell's box $X_0^2 \le b c$, $Y_0^2 \le |a| c$, $Z_0^2 \le |a| b$.
3. **Finite-box decidability**: reduction of nontrivial solvability of $a X^2 + b Y^2 + c Z^2 = 0$ for arbitrary $a, b, c \in \mathbb{Z}$ to a bounded search over `Finset.Icc`.

**Main declarations**

- `QuadraticMap.weightedSumSquares_ternary_secant`, `QuadraticMap.weightedSumSquares_ternary_secant_mul`: projective secant and divisibility identities for diagonal ternary quadratic forms over arbitrary commutative rings.
- `Int.mordellConicBounded`, `Int.mordellConicBounded_def`, `Int.mordellConicBounded_iff`: Mordell's coordinate bound $X^2 \le b c \wedge Y^2 \le |a| c \wedge Z^2 \le |a| b$.
- `Int.mordell_conic_bounded`, `Int.mordell_conic_bounded_iff_box`: Holzer's theorem and its equivalent `Finset.Icc` bounded-search formulation.
- `Int.hasNontrivialConicBox`, `Int.hasNontrivialConicBox_def`, `Int.hasNontrivialConicBox_apply`, `Int.hasNontrivialConicSol`, `Int.hasNontrivialConicSol_def`, `Int.hasNontrivialConicSol_apply`, `Int.hasNontrivialConicSol_eq_true_iff`: finite-step decision procedure for nontrivial integer solutions of $a X^2 + b Y^2 + c Z^2 = 0$ and its soundness and completeness.
- `Int.mordell_conic_bounded_weightedSumSquares`, `Int.hasNontrivialConicSol_eq_true_iff_weightedSumSquares`: bridges to `QuadraticMap.weightedSumSquares ℤ ![a, b, c]`.

**Literature-linked results**

- *theorem, exact match* — Holzer's height bound |z| ≤ √|ab| for nontrivial zeros of diagonal ternary conics and soundness/completeness of finite-box search. (13 declarations; Lam 2005; Kitaoka 1993)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*


### Hermite Determinant-$3$ Ternary Reduction

`PaperLib.NumberTheory.QuadraticForm.TernaryDiagonal.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/TernaryDiagonal/Reduction.lean) · 2 public theorems · 0 definitions · 307 lines

This module establishes Hermite's determinant-$3$ $\mathrm{SL}_3(\mathbb{Z})$ reduction: every positive-definite symmetric $3 \times 3$ integer matrix $A$ with $\det A = 3$ represents $1$, and if in addition $4 \mid u^\top A u$ for some vector $u \in \mathbb{Z}^3$ not entrywise divisible by $2$, then $A = R^\top \mathrm{diag}(1, 1, 3) R$ for some $R \in \mathrm{SL}_3(\mathbb{Z})$.

**Main declarations**

- `Matrix.exists_dotProduct_mulVec_eq_one_of_isSymm_det_eq_three`: existence of $v \in \mathbb{Z}^3$ with $v^\top A v = 1$ for positive-definite symmetric $A \in \mathrm{M}_3(\mathbb{Z})$ with $\det A = 3$.
- `Matrix.exists_transpose_mul_diagonal_one_one_three_mul_of_isSymm_det_eq_three`: $\mathrm{SL}_3(\mathbb{Z})$ Gram factorization $A = R^\top \mathrm{diag}(1, 1, 3) R$ under the dyadic primitivity hypothesis.

**Literature-linked results**

- *theorem, close match* — Hermite's SL₃(ℤ)-reduction of determinant-3 positive-definite symmetric integer matrices to diag(1, 1, 3). (2 declarations; Kitaoka 1993; Dickson 1927)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Dickson 1927](https://doi.org/10.1090/s0002-9904-1927-04312-9), *Integers represented by positive ternary quadratic forms*


### Integral Ternary Quadratic Forms

`PaperLib.NumberTheory.QuadraticForm.TernaryIntegral.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/TernaryIntegral/Basic.lean) · 77 public theorems · 31 definitions · 1,166 lines

Flags: 1 formalization caveat

Classical integral ternary quadratic forms `f(x, y, z) = a x^2 + b y^2 + c z^2 + r y z + s x z + t x y` bridged to `TauCeti.IntegralLattice (Fin 3 → ℚ)`: evaluations over `ℤ`, `ℚ`, `ℝ`, `ℚ_[p]`, Gram matrix `gramMatrix f`, primitivity, discriminant, cofactors, divisor, level, Layer 2 bridge (`toIntegralLattice`), Sylvester's criterion (`IsPosDef`), representation counts (`reprCount`), `GL_3(ℤ)`-equivalence (`Equiv`), automorphs (`Aut`), genus (`SameGenus`), local isotropy (`IsIsotropicAt`), finiteness of `GenusClassSet N d S`, and `sum_three_squares_witness`.

**Main declarations**

- `TernaryIntegral.TernaryForm`, `TernaryIntegral.TernaryForm.eval`, `TernaryIntegral.TernaryForm.evalRat`, `TernaryIntegral.TernaryForm.evalReal`, `TernaryIntegral.TernaryForm.evalPadic`, `TernaryIntegral.TernaryForm.gramMatrix`, `TernaryIntegral.TernaryForm.IsPrimitive`, `TernaryIntegral.TernaryForm.discriminant`, `TernaryIntegral.TernaryForm.divisor`, `TernaryIntegral.TernaryForm.level`.
- `TernaryIntegral.TernaryForm.toIntegralLattice`, `TernaryIntegral.TernaryForm.isEven_toIntegralLattice`, `TernaryIntegral.TernaryForm.toIntegralLattice_norm_carrier`, `TernaryIntegral.TernaryForm.toIntegralLattice_level`.
- `TernaryIntegral.TernaryForm.IsPosDef`, `TernaryIntegral.TernaryForm.isPosDef_iff_sylvester`, `TernaryIntegral.TernaryForm.isPosDef_iff_toIntegralLattice`, `TernaryIntegral.TernaryForm.reprCount`, `TernaryIntegral.TernaryForm.IsPosDef.finite_reprSet`.
- `TernaryIntegral.TernaryForm.Equiv`, `TernaryIntegral.TernaryForm.equiv_iff_nonempty_isometry`, `TernaryIntegral.TernaryForm.Aut`, `TernaryIntegral.TernaryForm.IsPosDef.finite_aut`.
- `TernaryIntegral.TernaryForm.SameGenus`, `TernaryIntegral.TernaryForm.sameGenus_iff_toIntegralLattice`, `TernaryIntegral.TernaryForm.IsIsotropicAt`, `TernaryIntegral.TernaryForm.SameGenus.isIsotropicAt_iff`, `TernaryIntegral.GenusClassSet`, `TernaryIntegral.finite_genusClassSet`.
- `TernaryIntegral.sumThreeSquaresForm`, `TernaryIntegral.sum_three_squares_witness`.

**Literature-linked results**

- *theorem, close match* — Bridge to 3-dimensional integral lattices, Sylvester's positive-definiteness criterion, GL₃(ℤ) discriminant invariance, and 2-adic obstruction on x² + y² + z². (77 declarations; Kitaoka 1993; Dickson 1927)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Dickson 1927](https://doi.org/10.1090/s0002-9904-1927-04312-9), *Integers represented by positive ternary quadratic forms*


### Primitive Genus Local–Global Principle for Integral Lattices and Ternary Forms

`PaperLib.NumberTheory.QuadraticForm.TernaryIntegral.GenusLocalGlobal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/TernaryIntegral/GenusLocalGlobal.lean) · 3 public theorems · 0 definitions · 696 lines

This module establishes the local–global principle for primitive representations by the genus of a nondegenerate integral lattice over `ℚ` and its specialization to integral ternary quadratic forms:

1. **Integral lattices (`TauCeti.IntegralLattice`)**: `TauCeti.IntegralLattice.exists_sameGenus_isPrimitive_integralNorm_eq` proves that if a nondegenerate integral lattice `L` represents a nonzero integer `k` over `ℝ` and primitively in `ℤ_[p] ⊗[ℤ] L` for every prime `p`, then some integral lattice `M` in the genus of `L` represents `k` at a primitive vector `w ∈ M`.
2. **Integral ternary quadratic forms (`TernaryIntegral.TernaryForm`)**: `TernaryIntegral.TernaryForm.Equiv.exists_primitive_eval_eq` establishes invariance of primitive integer representability under `GL_3(ℤ)`-equivalence, and `TernaryIntegral.TernaryForm.exists_sameGenus_primitive_eval_eq` specializes the lattice local–global theorem to any integral ternary quadratic form of nonzero discriminant.

**Main declarations**

- `TauCeti.IntegralLattice.exists_sameGenus_isPrimitive_integralNorm_eq`: primitive genus local–global principle for nondegenerate integral lattices.
- `TernaryIntegral.TernaryForm.Equiv.exists_primitive_eval_eq`: `GL_3(ℤ)`-invariance of primitive integer representations.
- `TernaryIntegral.TernaryForm.exists_sameGenus_primitive_eval_eq`: primitive genus local–global principle for integral ternary quadratic forms.

**Literature-linked results**

- *theorem, exact match* — Local-global principle asserting that an integer primitively represented everywhere locally by an integral ternary form is primitively represented by some form in its genus. (3 declarations; Kitaoka 1993; Lam 2005)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*


### The Determinant-225 Two-Class Genus of `3x² + 5y² + 15z²`

`PaperLib.NumberTheory.QuadraticForm.TernaryIntegral.ThreeFiveFifteen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/TernaryIntegral/ThreeFiveFifteen.lean) · 18 public theorems · 5 definitions · 845 lines

This module classifies the genus of the diagonal integral ternary quadratic form `diagThreeFiveFifteenForm` (`3x² + 5y² + 15z²`, whose halved Gram matrix has determinant `225`, giving ternary form discriminant `900` and even-lattice determinant `1800`), showing that it has class number `2` represented by `diagThreeFiveFifteenForm` and `genusMateForm` (`2x² + 8y² + 15z² - 2xy`), unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Invariants, genus equivalence, and non-equivalence**: `diagThreeFiveFifteenForm` and `genusMateForm` are primitive positive definite forms of discriminant `900`, divisor `60`, and level `60` that lie in the same genus (`diagThreeFiveFifteenForm_sameGenus_genusMateForm`) yet are inequivalent over `ℤ` (`not_diagThreeFiveFifteenForm_equiv_genusMateForm`).
2. **Exhaustiveness via Minkowski reduction**: Using `SameGenus.exists_eq_smul` to halve the Gram form, local `3`-adic and `5`-adic obstructions, an elementary `a b c ≤ 4 det H` Minkowski-reduction bound, and classification of the resulting determinant-`225` reduced matrices, `TernaryIntegral.equiv_diagThreeFiveFifteen_or_genusMate_of_sameGenus` proves that every form in the genus of `3x² + 5y² + 15z²` is equivalent to `diagThreeFiveFifteenForm` or `genusMateForm`. Combining this with the primitive genus local–global principle yields `TernaryIntegral.diagThreeFiveFifteen_or_genusMate_primitive_eval_eq`.

**Main definitions**

- `TernaryIntegral.diagThreeFiveFifteenForm`: the diagonal ternary form `3x² + 5y² + 15z²`.
- `TernaryIntegral.genusMateForm`: the genus companion `2x² + 8y² + 15z² - 2xy`.

**Main results**

- `TernaryIntegral.diagThreeFiveFifteenForm_sameGenus_genusMateForm`, `TernaryIntegral.not_diagThreeFiveFifteenForm_equiv_genusMateForm`: `SameGenus` and `GL_3(ℤ)`-inequivalence of `diagThreeFiveFifteenForm` and `genusMateForm`.
- `TernaryIntegral.equiv_diagThreeFiveFifteen_or_genusMate_of_sameGenus`: two-class genus exhaustion.
- `TernaryIntegral.diagThreeFiveFifteen_or_genusMate_primitive_eval_eq`: local-to-global primitive representation by `3x² + 5y² + 15z²` or `2x² + 8y² + 15z² - 2xy`.

**Literature-linked results**

- *theorem, close match* — Classification of the two-class determinant-225 genus of 3x² + 5y² + 15z² and separation of individual vs. genus representations. (18 declarations; Kitaoka 1993; Dickson 1927)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Dickson 1927](https://doi.org/10.1090/s0002-9904-1927-04312-9), *Integers represented by positive ternary quadratic forms*


### Three-Square Exceptional Numbers and the Dyadic Local Obstruction

`PaperLib.NumberTheory.QuadraticForm.ThreeSquares.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/ThreeSquares/Defs.lean) · 33 public theorems · 2 definitions · 291 lines

This module defines three-square exceptional natural numbers $n = 4^k (8l + 7)$ and representability as a sum of three squares over $\mathbb{N}$ and $\mathbb{Z}$, establishes the equivalence with `QuadraticMap.weightedSumSquares` for unit weights $(1, 1, 1)$ over $\mathbb{Z}$, and proves $4$-adic descent and the dyadic local obstruction preventing exceptional numbers from being sums of three squares.

**Main declarations**

- `Nat.IsThreeSquareExceptional`, `Nat.isThreeSquareExceptional_def`, `Nat.isThreeSquareExceptional_iff`, `Nat.isThreeSquareExceptional_of_mod_eight_eq_seven`, `Nat.isThreeSquareExceptional_iff_mod_eight_eq_seven`, `Nat.four_mul_isThreeSquareExceptional_iff`, `Nat.odd_sq_mul_isThreeSquareExceptional_iff`, `Nat.sq_mul_isThreeSquareExceptional_iff`, `Int.odd_sq_emod_eight`: three-square exceptional natural numbers $n = 4^k (8l + 7)$, their $2$-adic descent, congruence criteria modulo $4$ and $8$, and invariance under multiplication by nonzero squares.
- `Nat.IsSumThreeSquares`, `Nat.isSumThreeSquares_def`, `Nat.isSumThreeSquares_iff`, `Nat.isSumThreeSquares_iff_int`, `Nat.isSumThreeSquares_iff_weightedSumSquares`, `Nat.IsSumThreeSquares.sq_mul`, `Nat.four_mul_isSumThreeSquares_iff`, `Nat.IsThreeSquareExceptional.not_isSumThreeSquares`, `Int.not_exists_sq_add_sq_add_sq_of_isThreeSquareExceptional`: representability as $a^2 + b^2 + c^2 = n$ over $\mathbb{N}$ and $\mathbb{Z}$, equivalence with `QuadraticMap.weightedSumSquares` for unit weights $(1, 1, 1)$ over $\mathbb{Z}$, $4$-adic descent, and the dyadic local obstruction.

**Literature-linked results**

- *theorem, exact match* — 4-adic descent and necessity of n ≠ 4^k(8l + 7) for representation as a sum of three integer squares. (33 declarations; Kitaoka 1993; Conway & Sloane 1999)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### The Gauss–Legendre Three-Square Theorem

`PaperLib.NumberTheory.QuadraticForm.ThreeSquares.GaussLegendre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/ThreeSquares/GaussLegendre.lean) · 32 public theorems · 1 definitions · 544 lines

This module constructs determinant-$1$ bordered ternary integer matrices and combines Hermite's $\mathrm{SL}_3(\mathbb{Z})$ unimodular ternary Gram factorization (`PaperLib.NumberTheory.QuadraticForm.ThreeSquares.Reduction`) with Dirichlet's theorem on primes in arithmetic progressions and Jacobi reciprocity to prove the unconditional **Gauss–Legendre Three-Square Theorem** over $\mathbb{N}$ and $\mathbb{Z}$ together with its parity corollaries.

**Main declarations**

- `Matrix.ternaryBordered`, `Matrix.ternaryBordered_def`, `Matrix.isSymm_ternaryBordered`, `Matrix.det_ternaryBordered`, `Matrix.det_ternaryBordered_eq_one`, `Matrix.dotProduct_mulVec_ternaryBordered_pos`: bordered symmetric $3 \times 3$ integer matrices $\bigl(\begin{smallmatrix} a & c & 0 \\ c & b & 1 \\ 0 & 1 & m \end{smallmatrix}\bigr)$, their determinant identity $m(ab - c^2) - a$, and positive-definiteness criterion.
- `Int.exists_sq_add_sq_add_sq_of_mul_sub_eq_one`, `Nat.exists_prime_gt_and_emod_four_mul_eq`, `Nat.isSumThreeSquares_of_mod_four_eq_one`, `Nat.isSumThreeSquares_of_mod_four_eq_two`, `Nat.isSumThreeSquares_of_mod_eight_eq_three`, `Nat.isSumThreeSquares_of_not_isThreeSquareExceptional`: reduction of three-square representability to bordered determinant-$1$ matrices, Dirichlet prime selection, congruence cases modulo $4$ and $8$, and $4$-adic descent.
- `Nat.isSumThreeSquares_iff_not_isThreeSquareExceptional`, `Nat.isSumThreeSquares_tfae`, `Nat.exists_sq_add_sq_add_sq_iff`, `Int.exists_sq_add_sq_add_sq_natCast_iff`, `Int.exists_sq_add_sq_add_sq_iff`, `Int.exists_fin_three_sum_sq_tfae`, `Int.exists_fin_three_sum_sq_eq_iff_exists_sq_add_sq_add_sq`, `Int.exists_fin_three_sum_sq_eq_iff_isSumThreeSquares_toNat`, `Int.exists_fin_three_sum_sq_eq_iff_not_isThreeSquareExceptional_toNat`, `Int.exists_fin_three_sum_sq_eq_iff_nonneg_and_forall_ne_four_pow_mul`: the unconditional Gauss–Legendre Three-Square Theorem and equivalent characterizations over $\mathbb{N}$ and $\mathbb{Z}$.
- `Nat.exists_odd_sq_add_sq_add_sq_eq_eight_mul_add_three`, `Nat.exists_sq_add_sq_add_two_mul_sq_of_odd`: representation of $8n + 3$ as a sum of three odd squares and representation of odd natural numbers by $x^2 + y^2 + 2z^2$.

**Literature-linked results**

- *theorem, exact match* — Unconditional proof of the Gauss–Legendre theorem: n ∈ ℕ is a sum of three squares iff n is not of the form 4^k(8l + 7). (32 declarations; Kitaoka 1993; Ireland & Rosen 1990)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Hermite Unimodular Ternary Reduction

`PaperLib.NumberTheory.QuadraticForm.ThreeSquares.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/ThreeSquares/Reduction.lean) · 24 public theorems · 1 definitions · 550 lines

This module establishes Hermite's binary minimum bound, primitive column extension in $\mathrm{SL}_3(\mathbb{Z})$, first-row unitriangular shear reduction, and Hermite's $\mathrm{SL}_3(\mathbb{Z})$ Gram factorization $A = R^\top R$ for positive-definite symmetric unimodular $3 \times 3$ integer matrices.

**Main declarations**

- `Int.four_mul_sub_mul_ediv_sq_le`, `Int.exists_three_mul_sq_le_four_mul_sub_sq`: nearest-integer Euclidean remainder bound and Hermite's binary minimum inequality $3(ax_0^2 + 2bx_0y_0 + cy_0^2)^2 \le 4(ac - b^2)$.
- `Matrix.exists_det_eq_one_col_zero_eq`, `Matrix.exists_det_eq_one_entry_zero_zero`: extension of primitive vectors in $\mathbb{Z}^3$ to the first column of a matrix in $\mathrm{SL}_3(\mathbb{Z})$.
- `Matrix.firstRowShear`, `Matrix.det_firstRowShear`, `Matrix.transpose_firstRowShear_mul_self_zero_zero`, `Matrix.transpose_firstRowShear_mul_self_zero_ne`, `Matrix.transpose_firstRowShear_mul_self_ne_zero`: first-row unitriangular shear matrix clearing off-diagonal first-row and first-column entries.
- `Matrix.exists_dotProduct_mulVec_eq_one_of_isSymm_det_eq_one`, `Matrix.exists_transpose_mul_self_of_isSymm_det_eq_one`: existence of a unit vector $v^\top A v = 1$ and $\mathrm{SL}_3(\mathbb{Z})$ Gram factorization $A = R^\top R$ for positive-definite symmetric unimodular $3 \times 3$ integer matrices.

**Literature-linked results**

- *theorem, exact match* — Hermite's theorem proving every positive-definite symmetric unimodular 3 × 3 integer matrix factors as Rᵀ R over SL₃(ℤ). (24 declarations; Kitaoka 1993; Serre 1979)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Universal Mixed Sums and Binary Quadratic Norm Sums

`PaperLib.NumberTheory.QuadraticForm.UniversalMixedSums` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/UniversalMixedSums.lean) · 15 public theorems · 1 definitions · 1,036 lines

This module proves unconditional universality theorems for mixed sums of triangular numbers and squares, quaternary diagonal forms $x^2 + y^2 + z^2 + c w^2$ ($c \in \{5, 6\}$), sums of three binary norms $a^2 + ab + k b^2$ ($0 \le k \le 7$), and sums of two imaginary quadratic norms for $d \in \{1, 2, 3, 7, 11\}$.

**Main declarations**

- `Nat.exists_two_mul_triangular_add_sq_add_sq`, `Nat.exists_two_mul_triangular_add_two_mul_triangular_add_sq`, `Nat.exists_two_mul_sq_add_add_three_mul_sq_add_add_three_mul_sq_add`, `Nat.exists_sum_three_sq_add_five_mul_sq`, `Nat.exists_sum_three_sq_add_six_mul_sq`: universal mixed sums of triangular numbers and squares and universal diagonal forms $\langle 1, 1, 1, 5 \rangle$ and $\langle 1, 1, 1, 6 \rangle$.
- `Nat.exists_sum_three_quadNorm_of_le_seven`: every $n \in \mathbb{N}$ is a sum of three values of $a^2 + a b + k b^2$ for $k \le 7$.
- `Nat.exists_sum_two_norm_neg_one`, `Nat.exists_sum_two_norm_neg_two`, `Nat.exists_sum_two_norm_neg_three`: universal sums of two imaginary quadratic norms for $d \in \{1, 2, 3\}$.
- `Int.exists_sum_two_quadNorm_mul`: Cayley–Dickson multiplicativity of sums of two values of $a^2 + a b + k b^2$.
- `TernaryIntegral.TernaryForm.exists_eval_eq_one_of_discriminant_le_thirteen`, `TernaryIntegral.TernaryForm.exists_sum_two_norm_neg_seven_of_discriminant_eq_seven`, `TernaryIntegral.TernaryForm.exists_sum_two_norm_neg_eleven_of_discriminant_eq_eleven`: Hermite minimum theorem for positive-definite integral ternary forms of discriminant $\le 13$ and representation of all values of discriminant-$7$ and discriminant-$11$ forms by sums of two norms of discriminants $-7$ and $-11$.
- `Nat.exists_sum_two_norm_neg_seven`, `Nat.exists_sum_two_norm_neg_eleven`: universal sums of two binary norms of discriminants $-7$ and $-11$.

**Literature-linked results**

- *theorem, close match* — Unconditional universality of mixed triangular-square sums, quaternary forms x² + y² + z² + cw² (c ∈ {5, 6}), and binary quadratic norm sums. (15 declarations; Dickson 1927; Kitaoka 1993; Cox 2013)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Dickson 1927](https://doi.org/10.1090/s0002-9904-1927-04312-9), *Integers represented by positive ternary quadratic forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*


