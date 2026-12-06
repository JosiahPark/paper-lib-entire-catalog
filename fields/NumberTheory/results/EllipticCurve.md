# Elliptic Curve

Area `PaperLib.NumberTheory.EllipticCurve` of DeepMind's PaperLib: 27 modules, 890 public theorems, 127 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CongruentNumber/Basic` | 69 | Congruent Numbers, Reduced Side Representations, and Euclid $(P, Q)$ Parametrization |
| `CongruentNumber/CurveDuplication` | 60 | The Congruent-Number Elliptic Curve, Point Duplication, and Koblitz's Correspondence |
| `EllipticDivisibility/Apparition` | 14 | Zero Loci, Rank of Apparition, and Coprimality in Normalized Elliptic Divisibility Sequences |
| `EllipticDivisibility/ShiftProduct` | 18 | Modular Shift-Product Identities, Closed-Form Terms, and Constant Sequence Laws |
| `EllipticDivisibilitySequence/Complement` | 16 | Complement Subsequences and Cocycle Identities |
| `EllipticDivisibilitySequence/Curve` | 41 | Discriminant, Associated Weierstrass Curve, and Finite-Field Periodicity |
| `EllipticDivisibilitySequence/Divisibility` | 27 | Consecutive Coprimality, Rank of Apparition, and Strong Divisibility |
| `EllipticDivisibilitySequence/Scaling` | 42 | Gauge Symmetries, Homogeneity, and Degenerate Sequences |
| `EllipticPointDenominators/Asymptotics` | 7 | Asymptotic Point-Denominator Bounds and Rank-One Coordinate Inclusions |
| `EllipticPointDenominators/Basic` | 42 | Denominator Ideals and Point Denominators on Integral Weierstrass Curves |
| `EllipticPointDenominators/MordellWeilBounds` | 22 | Mordell–Weil Quadratic Height Bounds and Prime-Denominator Counting |
| `EllipticPointDenominators/PadicPointDenom` | 5 | `p`-Adic Valuation and Reduction-Kernel Filtration of Elliptic Point Denominators |
| `EllipticPointDenominators/SiegelHeightBound` | 3 | Siegel's Quantitative Height Bound on Rational Elliptic Curves |
| `EllipticPointDenominators/SilvermanSiegel` | 14 | Silverman's Primitive Prime Divisor Theorem and Denominator Finiteness Consequences |
| `FaltingsMordell/MordellLang` | 23 | Faltings's Subvariety Theorem and the Characteristic-Zero Mordell–Lang Theorem |
| `FaltingsMordell/Shafarevich` | 21 | Good Reduction of Abelian Varieties and Base/Sharpness Cases for Shafarevich Finiteness |
| `FaltingsMordell/TateIsogeny` | 50 | Tate–Zarhin–Faltings–Mori–de Jong Semisimplicity and Isogeny Theorems for Abelian Varieties |
| `FaltingsMordell/UniformMordell` | 16 | Albanese Point-Pullback Sets, Curve Base Change, and Uniform Mordell–Lang Sharpness |
| `FaltingsMordell/VojtaCone` | 34 | Vojta–Bombieri Cone Bounds, Uniform Large-Point Finiteness, and Abel–Jacobi Descent |
| `FormalGroupHondaInterop/WeierstrassHondaBridge` | 54 | Weierstrass Formal Group Expansions, Base Change, and Honda Formal Group Interoperability |
| `KodairaNeronReduction/MinimalWeierstrassTate` | 90 | Minimal Weierstrass Models, Reduction Types, and Potential Good Reduction |
| `MinimalNeronCurve/NodalWeierstrassModel` | 35 | Nodal Projective Weierstrass Models over General Commutative Rings |
| `MinimalNeronCurve/SurfaceNodeBlowup` | 16 | Iterated Node Blowup Over Two-Dimensional Regular Bases |
| `TorsionIntegralPoints/Denominator` | 50 | Coordinate Integrality, Pole Orders, and Non-Integral Torsion Denominators |
| `TorsionIntegralPoints/Multiples` | 32 | Relative Integral Point Sets and Integrality of Point Multiples |
| `TorsionIntegralPoints/TorsionBound` | 37 | Effective Lutz–Nagell Bounds, Doubly-Integral Points, and Doubling Escape |
| `WeilPairingHasseSupersing/WeilPairingHasse` | 52 | Elliptic Curve Division Polynomials, Weil Pairing, Hasse Bound, and Supersingularity |

### Congruent Numbers, Reduced Side Representations, and Euclid $(P, Q)$ Parametrization

`PaperLib.NumberTheory.EllipticCurve.CongruentNumber.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/CongruentNumber/Basic.lean) · 69 public theorems · 10 definitions · 1,382 lines

Flags: 3 formalization caveats

Elementary and Diophantine foundations of the congruent number problem:

1. **Rational right triangles and square-free reduction**: `PaperLib.Rat.IsRightTriangleWithArea` and `PaperLib.Nat.IsCongruentNumber` formalize positive rational right triangles $\alpha^2 + \beta^2 = \gamma^2$ of area $\alpha \beta / 2 = A$, leg distinctness $\alpha \neq \beta$ from irrationality of $\sqrt{2}$, homogeneous scaling, and invariance under square factors (`PaperLib.Nat.isCongruentNumber_mul_sq_iff`, `PaperLib.Nat.isCongruentNumber_sqfreeCore_iff`).
2. **Reduced perpendicular side representations**: `PaperLib.Nat.IsCongruentSideRep` encodes reduced rational legs $(\alpha_1 / \alpha_2, \beta_1 / \beta_2)$ of area $N$. For arbitrary $N > 0$ we prove $\alpha_2 \mid \beta_1$, $\beta_2 \mid \alpha_1$, $\gcd(\alpha_2, \beta_2) = 1$, and the numerator height identity $\max(\alpha_1, \alpha_2, \beta_1, \beta_2) = \max(\alpha_1, \beta_1)$. When $N$ is square-free we establish $\gcd(\alpha_1, \beta_1) = 1$, opposite parity of $\alpha_1$ and $\beta_1$, and primitivity of $(\alpha_1 \beta_2, \alpha_2 \beta_1, C)$.
3. **Euclid $(P, Q)$ parametrization and square-free factor divisibility**: `PaperLib.Nat.IsCongruentPQ` and the explicit map `PaperLib.Nat.congruentPQToSide` construct the bijection `PaperLib.Nat.congruentOddSideEquivPQ` (and `PaperLib.Nat.congruentOrderedRatSidesEquivPQ` on ordered rational legs) for square-free $N > 0$, together with the general divisibility $P.\mathrm{sqfreeCore} \cdot Q.\mathrm{sqfreeCore} \mid N$ for arbitrary $N > 0$.
4. **Fermat's non-congruence of $1$ and Fermat–Viète doubling**: Fermat's quartic obstruction shows that $0$, $1$, and all squares $k^2$ are non-congruent; `PaperLib.Rat.vieteDoubleTriangle` preserves area, strictly increases the reduced hypotenuse denominator for square-free $N$, and yields infinitely many rational right triangles for every congruent number $N$.

**Main declarations**

- `PaperLib.Rat.IsRightTriangleWithArea`, `PaperLib.Nat.IsCongruentNumber`, `PaperLib.Nat.isCongruentNumber_mul_sq_iff`, `PaperLib.Nat.isCongruentNumber_sqfreeCore_iff`.
- `PaperLib.Nat.IsCongruentSideRep`, `PaperLib.Nat.isCongruentSideRep_iff_rat`, `PaperLib.Rat.IsRightTriangleWithArea.isCongruentSideRep`, `PaperLib.Nat.isCongruentNumber_iff_exists_sideRep`, `PaperLib.Nat.IsCongruentSideRep.max_all_eq_max_num`, `PaperLib.Nat.IsCongruentSideRep.coprime_and_opposite_parity`, `PaperLib.Nat.IsCongruentSideRep.exists_isPosPrimitive`.
- `PaperLib.Nat.IsCongruentPQ`, `PaperLib.Nat.congruentPQToSide`, `PaperLib.Nat.congruentSideToPQ`, `PaperLib.Nat.IsCongruentPQ.isCongruentSideRep`, `PaperLib.Nat.congruentOddSideEquivPQ`, `PaperLib.Nat.congruentOrderedRatSidesEquivPQ`, `PaperLib.Nat.IsCongruentPQ.sqfreeCore_mul_dvd`, `PaperLib.Nat.IsCongruentPQ.exists_sqfree_mul_sq_dvd`.
- `PaperLib.Nat.not_isCongruentNumber_zero`, `PaperLib.Nat.not_isCongruentNumber_one`, `PaperLib.Nat.not_isCongruentNumber_sq`, `PaperLib.Rat.vieteDoubleTriangle`, `PaperLib.Rat.IsRightTriangleWithArea.vieteDouble`, `PaperLib.Rat.IsRightTriangleWithArea.den_lt_vieteDouble_den`, `PaperLib.Nat.infinite_rightTriangles_of_isCongruentNumber`, `PaperLib.Nat.isCongruentNumber_five`, `PaperLib.Nat.isCongruentNumber_six`.

**Literature-linked results**

- *theorem, exact match* — Definitions, arithmetic functions, and structures formalized in `PaperLib.NumberTheory.EllipticCurve.CongruentNumber.Basic` covering rational right triangles of area N, squarefree reduction, Euclidean (P, Q)-parametrization, Fermat's infinite-descent non-congruence of 1, 2, and 4, and Viete triangle doubling. (9 declarations; Tunnell 1983)
- *theorem, exact match* — Theorems, asymptotic bounds, and structural characterizations proved in `PaperLib.NumberTheory.EllipticCurve.CongruentNumber.Basic` covering rational right triangles of area N, squarefree reduction, Euclidean (P, Q)-parametrization, Fermat's infinite-descent non-congruence of 1, 2, and 4, and Viete triangle doubling. (69 declarations; Tunnell 1983)

**Sources**: [Koblitz 1993](https://doi.org/10.1007/978-1-4612-0909-6), *Introduction to Elliptic Curves and Modular Forms*; [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Tunnell 1983](https://doi.org/10.1007/bf01389327), *A classical Diophantine problem and modular forms of weight 3/2*


### The Congruent-Number Elliptic Curve, Point Duplication, and Koblitz's Correspondence

`PaperLib.NumberTheory.EllipticCurve.CongruentNumber.CurveDuplication` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/CongruentNumber/CurveDuplication.lean) · 60 public theorems · 9 definitions · 927 lines

Flags: 5 formalization caveats

For an element $N$ of a commutative ring $R$, the congruent-number Weierstrass curve is the short Weierstrass model $$E_N : y^2 = x^3 - N^2 x,$$ realized as `PaperLib.WeierstrassCurve.congruentCurve R N := WeierstrassCurve.shortCurve (-(N ^ 2)) 0`. This module develops the arithmetic and group-law infrastructure for $E_N$:

1. **Short Weierstrass model, discriminant, and nonsingularity**: coefficient, ring-map, and base-change simplifications, short normal form instance, affine equation equivalence $y^2 = x^3 - N^2 x$, discriminant $\Delta(E_N) = 64 N^6$, ellipticity over fields with $2 \neq 0$ and $N \neq 0$ (including a characteristic-zero `[NeZero N]` instance), and equivalence between nonsingularity and the affine curve equation.
2. **Exact $2$-torsion classification on $E_N(K)$**: for a nonsingular affine point $P = (x, y)$ over a field of characteristic different from $2$, $2 \cdot P = 0 \iff y = 0$; solutions with $y = 0$ satisfy $x \in \{0, N, -N\}$; and $2 \cdot P \neq 0$ holds if and only if $P$ is an affine point $(x, y)$ with $y \neq 0$.
3. **Point duplication and rational-square identities**: for $(x, y)$ on $E_N(K)$ with $2 \neq 0$ and $y \neq 0$, the duplicated abscissa $x(2 P) = -2 x + ((3 x^2 - N^2) / (2 y))^2$ equals the square $((x^2 + N^2) / (2 y))^2$, while $x(2 P) \pm N = ((x^2 \pm 2 N x - N^2) / (2 y))^2$, together with the projective representative `Point.xRep` of $2 \cdot P$ and cleared integer fraction duplication formulas (`congruentDupNum`, `congruentDupTau`, `congruentDupDen`).
4. **Koblitz's correspondence between rational right triangles of area $N$ and non-$2$-torsion rational points on $E_N(\mathbb{Q})$**: for $N \in \mathbb{N}$ with $N > 0$, non-vanishing of $x^2 \pm 2 N x - N^2$ on $\mathbb{Q}$ (via $\neg\,\mathrm{IsSquare}(2 : \mathbb{Q})$), positivity of $x(2 P) \pm N$, explicit rational side maps (`congruentPointAlpha`, `congruentPointBeta`, `congruentPointGamma`) with real square-root representations $\sqrt{x' + N} \mp \sqrt{x' - N}$, explicit inverse point maps (`congruentTrianglePointX`, `congruentTrianglePointY`) recovering $\min(\alpha, \beta)$, $\max(\alpha, \beta)$, and $\gamma$, the bidirectional existence equivalence `exists_rightTriangle_iff_exists_point_two_nsmul_ne_zero`, the $N = 5$ witness $(-4, 6) \mapsto (3/2, 20/3, 41/6)$, and failure of ellipticity at $N = 0$.

**Main declarations**

- `PaperLib.WeierstrassCurve.congruentCurve`, `PaperLib.WeierstrassCurve.instIsShortNFCongruentCurve`, `PaperLib.WeierstrassCurve.congruentCurve_equation_iff`, `PaperLib.WeierstrassCurve.congruentCurve_Δ`, `PaperLib.WeierstrassCurve.isElliptic_congruentCurve`, `PaperLib.WeierstrassCurve.instIsEllipticCongruentCurveOfCharZero`, `PaperLib.WeierstrassCurve.congruentCurve_nonsingular_iff`.
- `PaperLib.WeierstrassCurve.two_nsmul_congruentCurve_some_eq_zero_iff`, `PaperLib.WeierstrassCurve.congruentCurve_equation_y_eq_zero_iff`, `PaperLib.WeierstrassCurve.congruentCurve_nonsingular_y_eq_zero_iff`, `PaperLib.WeierstrassCurve.two_nsmul_congruentCurve_ne_zero_iff`.
- `PaperLib.WeierstrassCurve.congruentCurve_dblX_eq_sq`, `PaperLib.WeierstrassCurve.congruentCurve_dblX_add_eq_sq`, `PaperLib.WeierstrassCurve.congruentCurve_dblX_sub_eq_sq`, `PaperLib.WeierstrassCurve.xRep_two_nsmul_congruentCurve_some`, `PaperLib.WeierstrassCurve.exists_two_nsmul_congruentCurve_some_eq`, `PaperLib.WeierstrassCurve.congruentDupNum`, `PaperLib.WeierstrassCurve.congruentDupTau`, `PaperLib.WeierstrassCurve.congruentDupDen`, `PaperLib.WeierstrassCurve.congruentDupNum_eq_sq`, `PaperLib.WeierstrassCurve.congruentDup_div_eq`, `PaperLib.WeierstrassCurve.congruentDupNum_add_eq_sq`, `PaperLib.WeierstrassCurve.congruentDupNum_sub_eq_sq`.
- `PaperLib.WeierstrassCurve.congruentPointAlpha`, `PaperLib.WeierstrassCurve.congruentPointBeta`, `PaperLib.WeierstrassCurve.congruentPointGamma`, `PaperLib.WeierstrassCurve.congruentTrianglePointX`, `PaperLib.WeierstrassCurve.congruentTrianglePointY`, `PaperLib.WeierstrassCurve.congruentTrianglePoint_spec`, `PaperLib.WeierstrassCurve.exists_rightTriangle_iff_exists_point_two_nsmul_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Definitions, arithmetic functions, and structures formalized in `PaperLib.NumberTheory.EllipticCurve.CongruentNumber.CurveDuplication` covering the congruent-number elliptic curve E_N : y^2 = x^3 - N^2 x, explicit rational bijection with area-N right triangles, chord-tangent duplication versus Viete doubling, and infinite rational point generation. (9 declarations; Tunnell 1983)
- *theorem, exact match* — Theorems, asymptotic bounds, and structural characterizations proved in `PaperLib.NumberTheory.EllipticCurve.CongruentNumber.CurveDuplication` covering the congruent-number elliptic curve E_N : y^2 = x^3 - N^2 x, explicit rational bijection with area-N right triangles, chord-tangent duplication versus Viete doubling, and infinite rational point generation. (60 declarations; Tunnell 1983)

**Sources**: [Koblitz 1993](https://doi.org/10.1007/978-1-4612-0909-6), *Introduction to Elliptic Curves and Modular Forms*; [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Tunnell 1983](https://doi.org/10.1007/bf01389327), *A classical Diophantine problem and modular forms of weight 3/2*


### Zero Loci, Rank of Apparition, and Coprimality in Normalized Elliptic Divisibility Sequences

`PaperLib.NumberTheory.EllipticCurve.EllipticDivisibility.Apparition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/EllipticDivisibility/Apparition.lean) · 14 public theorems · 0 definitions · 320 lines

This file develops Ward's zero-locus subgroup characterization, degenerate parameter vanishing, rational-prime divisibility via `rankOfApparition`, and the coprime-index and adjacent-term coprimality criteria in terms of `IsCoprime b c ∧ IsCoprime c d` for the canonical normalized elliptic divisibility sequence `normEDS b c d`.

**Main results**

- `PaperLib.EllipticDivisibility.two_le_of_pos_of_normEDS_eq_zero`, `PaperLib.EllipticDivisibility.normEDS_sub_one_ne_zero_of_min_zero`, `PaperLib.EllipticDivisibility.normEDS_add_one_ne_zero_of_eq_zero`: lower bound on positive zeros and neighbor nonvanishing for `normEDS b c d`.
- `PaperLib.EllipticDivisibility.normEDS_add_mul_eq_zero_iff_of_eq_zero`, `PaperLib.EllipticDivisibility.normEDS_eq_zero_iff_dvd_of_min_zero`: periodicity of vanishing and exact divisibility characterization by a minimal positive zero.
- `PaperLib.EllipticDivisibility.normEDS_zero_zero_of_two_le_natAbs`, `PaperLib.EllipticDivisibility.normEDS_zero_zero_right_of_three_le_natAbs`: degenerate vanishing when `b = c = 0` or `c = d = 0`.
- `PaperLib.EllipticDivisibility.normEDS_nondegenerate_iff`, `PaperLib.EllipticDivisibility.normEDS_sub_eq_zero_iff`, `PaperLib.EllipticDivisibility.normEDS_sub_mem_prime_iff`: iff characterizations of subtraction closure of the zero locus over integral domains and prime ideals, and equivalence with `c ≠ 0 ∨ d * b ≠ 0`.
- `PaperLib.EllipticDivisibility.int_prime_dvd_normEDS_iff_rankOfApparition_dvd`: prime divisibility of `normEDS b c d n` over `ℤ` characterized by `rankOfApparition` modulo `(p)`.
- `PaperLib.EllipticDivisibility.isCoprime_normEDS_of_isCoprime_pair`, `PaperLib.EllipticDivisibility.forall_isCoprime_normEDS_iff`, `PaperLib.EllipticDivisibility.forall_isCoprime_normEDS_add_one_iff`: coprime-index and adjacent-term coprimality criteria in terms of `IsCoprime b c ∧ IsCoprime c d` over any commutative ring.

**Sources**: [Ward 1948](https://doi.org/10.2307/2371930), *Memoir on elliptic divisibility sequences*; [Stange 2011](https://doi.org/10.2140/ant.2011.5.197), *Elliptic nets and elliptic curves*


### Modular Shift-Product Identities, Closed-Form Terms, and Constant Sequence Laws

`PaperLib.NumberTheory.EllipticCurve.EllipticDivisibility.ShiftProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/EllipticDivisibility/ShiftProduct.lean) · 18 public theorems · 0 definitions · 272 lines

Building on `Mathlib.NumberTheory.EllipticDivisibilitySequence`, `PaperLib.NumberTheory.EllipticCurve.EllipticDivisibilitySequence.{Complement,Scaling}`, and `TauCeti.NumberTheory.EllipticDivisibilitySequence.Six`, this module establishes:

- the three-term shift-product identity `W (m + n) * W (m - n) * W 1 ^ 2 = ...` for general elliptic sequences over an arbitrary commutative ring, together with its `W 1 = 1` specialisation, modular ideal-membership and zero-shift product laws, and corollaries for `normEDS`;
- the expanded polynomial sixth term `PaperLib.EllipticDivisibility.normEDS_six_eq` and the `0`-step `ℕ`-indexed complement evaluation `PaperLib.EllipticDivisibility.complEDS'_zero_left`;
- exact `c ^ 4 = 0` characterizations for constant elliptic nets, elliptic sequences, and elliptic divisibility sequences over arbitrary and reduced commutative rings.

**Main results**

- `PaperLib.IsEllipticSequence.mul_add_mul_sub_mul_one_sq`, `PaperLib.IsEllipticSequence.mul_add_mul_sub_of_one_eq_one`: three-term shift-product identity for elliptic sequences over any commutative ring and when `W 1 = 1`.
- `PaperLib.IsEllipticSequence.mul_add_mul_sub_mem_ideal`, `PaperLib.IsEllipticSequence.mul_add_mul_sub_mem_ideal_of_one_eq_one`, `PaperLib.IsEllipticSequence.mul_add_mul_sub_eq_of_eq_zero`, `PaperLib.IsEllipticSequence.mul_add_mul_sub_eq_zero_of_eq_zero`: modular ideal-membership and zero-shift product laws for arbitrary elliptic sequences.
- `PaperLib.EllipticDivisibility.normEDS_add_mul_sub_eq`, `PaperLib.EllipticDivisibility.normEDS_add_mul_sub_mem_ideal`, `PaperLib.EllipticDivisibility.normEDS_add_mul_sub_eq_of_eq_zero`: Ward's three-term recurrence, ideal-membership, and zero-shift laws for `normEDS`.
- `PaperLib.EllipticDivisibility.normEDS_six_eq`, `PaperLib.EllipticDivisibility.complEDS'_zero_left`: expanded polynomial sixth term of `normEDS` and `ℕ`-step evaluation of `complEDS'` at `k = 0`.
- `PaperLib.IsEllipticNet.rel_const`, `PaperLib.IsEllipticNet.const_iff`, `PaperLib.IsEllipticNet.const_iff_of_isReduced`, `PaperLib.IsEllipticSequence.const_iff`, `PaperLib.IsEllipticSequence.const_iff_of_isReduced`, `PaperLib.IsEllipticDvdSequence.const_iff`, `PaperLib.IsEllipticDvdSequence.const_iff_of_isReduced`: constant-sequence classifications.

**Sources**: [Ward 1948](https://doi.org/10.2307/2371930), *Memoir on elliptic divisibility sequences*; [Stange 2011](https://doi.org/10.2140/ant.2011.5.197), *Elliptic nets and elliptic curves*


### Complement Subsequences and Cocycle Identities

`PaperLib.NumberTheory.EllipticCurve.EllipticDivisibilitySequence.Complement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/EllipticDivisibilitySequence/Complement.lean) · 16 public theorems · 0 definitions · 344 lines

For a normalised elliptic divisibility sequence `W = normEDS b c d` over a commutative ring `R` and an integer step `k : ℤ`, the complement sequence `complEDS b c d k : ℤ → R` satisfies `W k * complEDS b c d k n = W (n * k)` for all `n : ℤ`. This module evaluates `complEDS` at small indices and boundary multipliers, proves nonvanishing of the universal complement sequences over `MvPolynomial NormEDSParam ℤ`, establishes Ward's subsequence re-normalisation identity identifying `complEDS b c d k` with the canonical normalised elliptic divisibility sequence on re-normalised parameters, and deduces the multiplicative cocycle and iterated complement laws.

**Main results**

- `PaperLib.EllipticDivisibilitySequence.complEDS_two`: the `k`-complement at `2` agrees with `complEDS₂ b c d k`.
- `PaperLib.EllipticDivisibilitySequence.complEDS_three`: explicit formula for the `k`-complement at `3`.
- `PaperLib.EllipticDivisibilitySequence.complEDS_four`: the `k`-complement at `4` factors as `complEDS₂ b c d (2 * k) * complEDS₂ b c d k`.
- `PaperLib.EllipticDivisibilitySequence.complEDS_zero_left`: the `0`-complement is the integer cast `n ↦ (n : R)`.
- `PaperLib.EllipticDivisibilitySequence.complEDS_one_left`: the `1`-complement agrees with `normEDS b c d`.
- `PaperLib.EllipticDivisibilitySequence.complEDS_neg_left`: the complement sequence is even in the step parameter `k`.
- `PaperLib.EllipticDivisibilitySequence.universalComplEDS₂_ne_zero`: nonvanishing of the universal `2`-complement at every `k : ℤ`.
- `PaperLib.EllipticDivisibilitySequence.universalComplEDS_ne_zero`: nonvanishing of the universal `k`-complement away from `n = 0`.
- `PaperLib.EllipticDivisibilitySequence.complEDS_eq_normEDS`: Ward's subsequence re-normalisation identity expressing `complEDS b c d k` as `normEDS (complEDS₂ b c d k) (complEDS b c d k 3) (complEDS₂ b c d (2 * k))`.
- `PaperLib.EllipticDivisibilitySequence.IsEllipticNet.complEDS`: every complement sequence `complEDS b c d k` is an elliptic net.
- `PaperLib.EllipticDivisibilitySequence.IsEllipticSequence.complEDS`: every complement sequence `complEDS b c d k` is an elliptic sequence.
- `PaperLib.EllipticDivisibilitySequence.IsDvdSequence.complEDS`: every complement sequence `complEDS b c d k` is a divisibility sequence.
- `PaperLib.EllipticDivisibilitySequence.IsEllipticDvdSequence.complEDS`: every complement sequence `complEDS b c d k` is an elliptic divisibility sequence.
- `PaperLib.EllipticDivisibilitySequence.complEDS_mul`: multiplicative cocycle identity for `complEDS` at a product index `n * m`.
- `PaperLib.EllipticDivisibilitySequence.complEDS_complEDS`: composition law for `complEDS` on re-normalised complement parameters.
- `PaperLib.EllipticDivisibilitySequence.complEDS₂_complEDS`: composition law for `complEDS₂` on re-normalised complement parameters.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Ward 1948](https://doi.org/10.2307/2371930), *Memoir on elliptic divisibility sequences*; [Stange 2011](https://doi.org/10.2140/ant.2011.5.197), *Elliptic nets and elliptic curves*; [Einsiedler, Everest & Ward 2001](https://doi.org/10.1112/s1461157000000772), *Primes in elliptic divisibility sequences*


### Discriminant, Associated Weierstrass Curve, and Finite-Field Periodicity

`PaperLib.NumberTheory.EllipticCurve.EllipticDivisibilitySequence.Curve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/EllipticDivisibilitySequence/Curve.lean) · 41 public theorems · 3 definitions · 489 lines

Every parameter triple `(b, c, d)` over a commutative ring `R` carries a polynomial discriminant `normEDSDisc b c d` and an explicit Weierstrass model `wardCurve b c d` passing through the affine origin `(0, 0)`. Evaluating the bivariate division polynomials of `wardCurve b c d` at `(0, 0)` realises `normEDS b c d` up to a quadratic gauge twist by `b * c`, identifying the vanishing indices of `normEDS b c d` over any field (with `b ≠ 0` and `c ≠ 0`) with the torsion multiples of the origin point `wardOriginPoint` and yielding Hasse's explicit upper bound over finite fields.

**Main definitions**

- `PaperLib.EllipticDivisibilitySequence.normEDSDisc`: the discriminant of a normalised elliptic divisibility sequence.
- `PaperLib.EllipticDivisibilitySequence.wardCurve`: Ward's associated Weierstrass model `E_{b, c, d}`.
- `PaperLib.EllipticDivisibilitySequence.wardOriginPoint`: the nonsingular origin `(0, 0)` in the Jacobian point group of `wardCurve b c d` over a field when `b ≠ 0` and `c ≠ 0`.

**Main results**

- `PaperLib.EllipticDivisibilitySequence.normEDSDisc_def`, `PaperLib.EllipticDivisibilitySequence.map_normEDSDisc`, `PaperLib.EllipticDivisibilitySequence.normEDSDisc_scale`, `PaperLib.EllipticDivisibilitySequence.normEDSDisc_chebyshev`, `PaperLib.EllipticDivisibilitySequence.normEDSDisc_two_three_two`, `PaperLib.EllipticDivisibilitySequence.normEDSDisc_one_one_one`, `PaperLib.EllipticDivisibilitySequence.exists_normEDSDisc_ne_zero_int`, `PaperLib.EllipticDivisibilitySequence.exists_normEDSDisc_eq_zero_int`: defining formula, ring-homomorphism functoriality, weight-`48` homogeneity, vanishing on the nodal and cuspidal families, evaluation at `(1, 1, 1)`, and integer witnesses for `normEDSDisc`.
- `PaperLib.EllipticDivisibilitySequence.wardCurve_def`, `PaperLib.EllipticDivisibilitySequence.wardCurve_a₁`, `PaperLib.EllipticDivisibilitySequence.wardCurve_a₂`, `PaperLib.EllipticDivisibilitySequence.wardCurve_a₃`, `PaperLib.EllipticDivisibilitySequence.wardCurve_a₄`, `PaperLib.EllipticDivisibilitySequence.wardCurve_a₆`, `PaperLib.EllipticDivisibilitySequence.map_wardCurve`, `PaperLib.EllipticDivisibilitySequence.wardCurve_b₂`, `PaperLib.EllipticDivisibilitySequence.wardCurve_b₄`, `PaperLib.EllipticDivisibilitySequence.wardCurve_b₆`, `PaperLib.EllipticDivisibilitySequence.wardCurve_b₈`, `PaperLib.EllipticDivisibilitySequence.wardCurve_delta`, `PaperLib.EllipticDivisibilitySequence.wardCurve_isUnit_delta_iff`, `PaperLib.EllipticDivisibilitySequence.wardCurve_isElliptic_iff`, `PaperLib.EllipticDivisibilitySequence.wardCurve_equation_zero`, `PaperLib.EllipticDivisibilitySequence.wardCurve_nonsingular_zero_iff`: coefficients, base change, Tate invariants, discriminant factorisation `b ^ 8 * c ^ 9 * normEDSDisc b c d`, ellipticity criterion, and nonsingularity of `(0, 0)` on `wardCurve b c d`.
- `PaperLib.EllipticDivisibilitySequence.evalEval_psi₂_wardCurve_zero`, `PaperLib.EllipticDivisibilitySequence.eval_Psi₃_wardCurve_zero`, `PaperLib.EllipticDivisibilitySequence.eval_prePsi₄_wardCurve_zero`, `PaperLib.EllipticDivisibilitySequence.evalEval_psi_wardCurve_zero`, `PaperLib.EllipticDivisibilitySequence.mul_evalEval_psi_wardCurve_zero`, `PaperLib.EllipticDivisibilitySequence.evalEval_psi_wardCurve_zero_of_ne_zero`: division-polynomial realisation of `normEDS b c d` at the origin of `wardCurve b c d`.
- `PaperLib.EllipticDivisibilitySequence.wardOriginPoint_def`, `PaperLib.EllipticDivisibilitySequence.wardOriginPoint_ne_zero`, `PaperLib.EllipticDivisibilitySequence.normEDS_eq_zero_iff_zsmul_wardOriginPoint_eq_zero`, `PaperLib.EllipticDivisibilitySequence.normEDS_eq_zero_iff_addOrderOf_wardOriginPoint_dvd`, `PaperLib.EllipticDivisibilitySequence.rankOfApparition_normEDS_eq_addOrderOf`, `PaperLib.EllipticDivisibilitySequence.two_le_addOrderOf_wardOriginPoint`, `PaperLib.EllipticDivisibilitySequence.addOrderOf_wardOriginPoint_dvd_card`, `PaperLib.EllipticDivisibilitySequence.addOrderOf_wardOriginPoint_le_hasse`, `PaperLib.EllipticDivisibilitySequence.two_le_rankOfApparition_normEDS`, `PaperLib.EllipticDivisibilitySequence.rankOfApparition_normEDS_dvd_card`, `PaperLib.EllipticDivisibilitySequence.rankOfApparition_normEDS_le_hasse`: geometric torsion characterisation of the zero locus and rank of apparition of `normEDS b c d`, together with Hasse's finite-field bound.

**Sources**: [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Stange 2011](https://doi.org/10.2140/ant.2011.5.197), *Elliptic nets and elliptic curves*; [Ward 1948](https://doi.org/10.2307/2371930), *Memoir on elliptic divisibility sequences*; [Everest, McLaren & Ward 2006](https://doi.org/10.1016/j.jnt.2005.08.002), *Primitive divisors of elliptic divisibility sequences*


### Consecutive Coprimality, Rank of Apparition, and Strong Divisibility

`PaperLib.NumberTheory.EllipticCurve.EllipticDivisibilitySequence.Divisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/EllipticDivisibilitySequence/Divisibility.lean) · 27 public theorems · 3 definitions · 752 lines

Flags: 1 formalization caveat

For a normalised elliptic divisibility sequence `W = normEDS b c d`, the nondegeneracy condition `c ≠ 0 ∨ d * b ≠ 0` over an integral domain (and its ideal-theoretic counterpart `IsCoprime c (d * b)` over an arbitrary commutative ring) governs the arithmetic of zero sets and greatest common divisors. This module introduces `rankOfApparition`, characterises consecutive nonvanishing over integral domains and consecutive coprimality over commutative rings, proves that the zero locus of `normEDS` in an integral domain (or modulo a prime ideal) is an additive subgroup of `ℤ` generated by the rank of apparition, establishes coprimality of the third and fourth complement terms, and deduces ideal-level and `GCDMonoid`-level strong divisibility.

**Main definitions**

- `PaperLib.EllipticDivisibilitySequence.rankOfApparition`: the rank of apparition of an integer-indexed sequence.
- `PaperLib.EllipticDivisibilitySequence.normEDSZeroAddSubgroup`: the additive subgroup of `ℤ` formed by vanishing indices of `normEDS b c d` over an integral domain.
- `PaperLib.EllipticDivisibilitySequence.normEDSPrimeAddSubgroup`: the additive subgroup of `ℤ` formed by indices where `normEDS b c d` lies in a prime ideal `P`.

**Main results**

- `PaperLib.EllipticDivisibilitySequence.rankOfApparition_def`, `PaperLib.EllipticDivisibilitySequence.rankOfApparition_zero`, `PaperLib.EllipticDivisibilitySequence.rankOfApparition_eq_zero_iff`, `PaperLib.EllipticDivisibilitySequence.rankOfApparition_pos_iff`, `PaperLib.EllipticDivisibilitySequence.apply_rankOfApparition_eq_zero`, `PaperLib.EllipticDivisibilitySequence.rankOfApparition_le`, `PaperLib.EllipticDivisibilitySequence.ne_zero_of_lt_rankOfApparition`, `PaperLib.EllipticDivisibilitySequence.eq_zero_iff_rankOfApparition_dvd_of_mem_iff`, `PaperLib.EllipticDivisibilitySequence.forall_eq_zero_iff_dvd_iff_eq_rankOfApparition`: basic properties and subgroup-generator characterisation of `rankOfApparition`.
- `PaperLib.EllipticDivisibilitySequence.normEDS_ne_zero_or_succ_ne_zero_iff`: over an integral domain, consecutive terms of `normEDS b c d` never both vanish if and only if `c ≠ 0 ∨ d * b ≠ 0`.
- `PaperLib.EllipticDivisibilitySequence.isCoprime_normEDS_succ`, `PaperLib.EllipticDivisibilitySequence.isCoprime_normEDS_succ_iff`: over a commutative ring, consecutive terms of `normEDS b c d` are coprime for every index if and only if `IsCoprime c (d * b)`.
- `PaperLib.EllipticDivisibilitySequence.mem_normEDSZeroAddSubgroup_iff`, `PaperLib.EllipticDivisibilitySequence.normEDS_eq_zero_iff_rankOfApparition_dvd`, `PaperLib.EllipticDivisibilitySequence.existsUnique_dvd_iff_normEDS_eq_zero`, `PaperLib.EllipticDivisibilitySequence.rankOfApparition_normEDS_ne_one`: additive subgroup structure of the zero locus of `normEDS` over an integral domain and characterisation by divisibility by `rankOfApparition`.
- `PaperLib.EllipticDivisibilitySequence.mem_normEDSPrimeAddSubgroup_iff`, `PaperLib.EllipticDivisibilitySequence.normEDS_mem_prime_iff_rankOfApparition_dvd`, `PaperLib.EllipticDivisibilitySequence.isCoprime_normEDS_of_isCoprime`: prime-ideal zero-locus subgroup over an arbitrary commutative ring and coprimality at coprime indices.
- `PaperLib.EllipticDivisibilitySequence.isCoprime_complEDS_three_four`: coprimality of `complEDS b c d g 3` and `complEDS b c d g 4` whenever `IsCoprime c (d * b)`.
- `PaperLib.EllipticDivisibilitySequence.span_normEDS_pair_eq`, `PaperLib.EllipticDivisibilitySequence.dvd_normEDS_and_dvd_normEDS_iff`, `PaperLib.EllipticDivisibilitySequence.gcd_normEDS_eq_normalize`, `PaperLib.EllipticDivisibilitySequence.int_gcd_normEDS`, `PaperLib.EllipticDivisibilitySequence.isStrongDvdSequence_natAbs_normEDS`: ideal-theoretic and arithmetic strong divisibility for `normEDS`.
- `PaperLib.EllipticDivisibilitySequence.rankOfApparition_normEDS_one_one_one`, `PaperLib.EllipticDivisibilitySequence.rankOfApparition_normEDS_two_three_two`: concrete rank-of-apparition values on `ℤ`.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ward 1948](https://doi.org/10.2307/2371930), *Memoir on elliptic divisibility sequences*; [Einsiedler, Everest & Ward 2001](https://doi.org/10.1112/s1461157000000772), *Primes in elliptic divisibility sequences*; [Everest, McLaren & Ward 2006](https://doi.org/10.1016/j.jnt.2005.08.002), *Primitive divisors of elliptic divisibility sequences*


### Gauge Symmetries, Homogeneity, and Degenerate Sequences

`PaperLib.NumberTheory.EllipticCurve.EllipticDivisibilitySequence.Scaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/EllipticDivisibilitySequence/Scaling.lean) · 42 public theorems · 1 definitions · 632 lines

This module develops the symmetry operations on elliptic nets and elliptic divisibility sequences, proves Ward's parameter-homogeneity scaling identities for `normEDS` and `complEDS₂`, and specialises the canonical normalised sequence to the cuspidal and nodal (Chebyshev--Vieta) degenerate families.

**Main definitions**

- `PaperLib.EllipticDivisibilitySequence.quadScale`: the quadratic gauge twist `n ↦ u ^ (n.natAbs ^ 2) * W n` of an integer-indexed sequence.

**Main results**

- `PaperLib.EllipticDivisibilitySequence.quadScale_def`, `PaperLib.EllipticDivisibilitySequence.quadScale_apply`, `PaperLib.EllipticDivisibilitySequence.quadScale_one_left`, `PaperLib.EllipticDivisibilitySequence.Commute.quadScale_mul_left`, `PaperLib.EllipticDivisibilitySequence.comp_quadScale`, `PaperLib.EllipticDivisibilitySequence.quadScale_mul_left`, `PaperLib.EllipticDivisibilitySequence.quadScale_odd`: algebraic and functorial properties of `quadScale`.
- `PaperLib.EllipticDivisibilitySequence.IsEllipticNet.rel_comp_mul_left`, `PaperLib.EllipticDivisibilitySequence.IsEllipticNet.comp_mul_left`, `PaperLib.EllipticDivisibilitySequence.IsEllipticNet.comp_mul_right`, `PaperLib.EllipticDivisibilitySequence.IsEllipticSequence.comp_mul_left`, `PaperLib.EllipticDivisibilitySequence.IsEllipticSequence.comp_mul_right`, `PaperLib.EllipticDivisibilitySequence.IsDvdSequence.comp_mul_left`, `PaperLib.EllipticDivisibilitySequence.IsDvdSequence.comp_mul_right`, `PaperLib.EllipticDivisibilitySequence.IsEllipticDvdSequence.comp_mul_left`, `PaperLib.EllipticDivisibilitySequence.IsEllipticDvdSequence.comp_mul_right`: preservation of elliptic nets, elliptic sequences, and divisibility sequences under index dilation.
- `PaperLib.EllipticDivisibilitySequence.IsEllipticNet.rel_quadScale`, `PaperLib.EllipticDivisibilitySequence.IsEllipticNet.quadScale`, `PaperLib.EllipticDivisibilitySequence.IsEllipticSequence.quadScale`, `PaperLib.EllipticDivisibilitySequence.IsEllipticSequence.zero_of_isReduced`, `PaperLib.EllipticDivisibilitySequence.pow_natAbs_sq_dvd_of_dvd`, `PaperLib.EllipticDivisibilitySequence.IsDvdSequence.pow_natAbs_sq`, `PaperLib.EllipticDivisibilitySequence.IsDvdSequence.pow_natAbs_sq_iff`, `PaperLib.EllipticDivisibilitySequence.IsDvdSequence.quadScale_of_isUnit`, `PaperLib.EllipticDivisibilitySequence.IsDvdSequence.quadScale_of_zero_eq_zero`, `PaperLib.EllipticDivisibilitySequence.IsDvdSequence.quadScale`, `PaperLib.EllipticDivisibilitySequence.IsEllipticDvdSequence.quadScale_of_zero_eq_zero`, `PaperLib.EllipticDivisibilitySequence.IsEllipticDvdSequence.quadScale_of_isUnit`, `PaperLib.EllipticDivisibilitySequence.IsEllipticDvdSequence.quadScale`, `PaperLib.EllipticDivisibilitySequence.IsEllipticDvdSequence.quadScale_of_isReduced`: preservation of the elliptic and divisibility properties under quadratic gauge twists and exactness at index zero.
- `PaperLib.EllipticDivisibilitySequence.preNormEDS_five`, `PaperLib.EllipticDivisibilitySequence.normEDS_five`, `PaperLib.EllipticDivisibilitySequence.normEDS_seven`: closed polynomial formulas for the fifth and seventh terms of a normalised elliptic divisibility sequence.
- `PaperLib.EllipticDivisibilitySequence.mul_normEDS_scale`, `PaperLib.EllipticDivisibilitySequence.normEDS_scale_of_ne_zero`, `PaperLib.EllipticDivisibilitySequence.complEDS₂_scale`: Ward's parameter-homogeneity scaling laws for `normEDS` and `complEDS₂`.
- `PaperLib.EllipticDivisibilitySequence.mul_normEDS_cuspidal`, `PaperLib.EllipticDivisibilitySequence.normEDS_cuspidal_of_ne_zero`: closed forms for the cuspidal parameters `(2 * u ^ 3, 3 * u ^ 8, 2 * u ^ 12)`.
- `PaperLib.EllipticDivisibilitySequence.IsEllipticNet.chebyshev_S`, `PaperLib.EllipticDivisibilitySequence.normEDS_chebyshev`, `PaperLib.EllipticDivisibilitySequence.complEDS₂_chebyshev`, `PaperLib.EllipticDivisibilitySequence.IsEllipticDvdSequence.chebyshev_S`: identification of the nodal parameters `(b, b ^ 2 - 1, b ^ 2 - 2)` with the rescaled Chebyshev polynomials `Polynomial.Chebyshev.S` and `Polynomial.Chebyshev.C`.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Stange 2011](https://doi.org/10.2140/ant.2011.5.197), *Elliptic nets and elliptic curves*; [Ward 1948](https://doi.org/10.2307/2371930), *Memoir on elliptic divisibility sequences*; [Einsiedler, Everest & Ward 2001](https://doi.org/10.1112/s1461157000000772), *Primes in elliptic divisibility sequences*


### Asymptotic Point-Denominator Bounds and Rank-One Coordinate Inclusions

`PaperLib.NumberTheory.EllipticCurve.EllipticPointDenominators.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/EllipticPointDenominators/Asymptotics.lean) · 7 public theorems · 0 definitions · 440 lines

Combining the Mordell–Weil quadratic height bounds (`MordellWeilBounds`) with Siegel's quantitative height bound (`SilvermanSiegel`), this module establishes the asymptotic point-denominator bounds on rational elliptic curves `E : WeierstrassCurve ℤ`:

1. **Two-sided exponential denominator comparison**: for any Mordell–Weil free basis `P : Fin R → E(ℚ)` (`R ≥ 1`), there exist `0 < c < C₀` and `N₂ ≥ 1` such that `exp (c ‖n‖²) < pointDenom E (n · P + S) < exp (C₀ ‖n‖²)` for all `‖n‖² > N₂` and `S ∈ T`.
2. **General-rank asymptotic counting bounds**: in every rank `R ≥ 0`, `denomCount E Z ≤ K (Real.log Z) ^ (R / 2)` for all `Z ≥ 3`, and when `R ≥ 1` a matching lower bound `c_R (Real.log Z) ^ (R / 2) ≤ denomCount E Z` holds for all `Z ≥ 3`.
3. **Rank-one quadratic coordinate inclusions and global minimality witness**: when `E(ℚ) ≃+ T × ℤ` (or `E(ℚ) ≃+ ℤ`), every point with `pointDenom E P ≤ Z` (`Z ≥ 3`) has free coordinate `|n| ≤ A √(Real.log Z)`, alongside global minimality of `TauCeti.WorkedExamples.curveX3SubXAddOne` (`y² = x³ - x + 1`).

**Main declarations**

- `PaperLib.WeierstrassCurve.exists_exp_lt_pointDenom_lt_exp_of_basis`, `PaperLib.WeierstrassCurve.exists_mordellWeil_basis_exp_lt_pointDenom_lt_exp`: two-sided exponential bounds on `pointDenom E (n · P + S)`.
- `PaperLib.WeierstrassCurve.exists_denomCount_le_mul_log_pow`, `PaperLib.WeierstrassCurve.exists_denomCount_ge_mul_log_pow_of_rank_pos`: general-rank upper and lower bounds `c_R (Real.log Z) ^ (R / 2) ≤ denomCount E Z ≤ K (Real.log Z) ^ (R / 2)`.
- `PaperLib.WeierstrassCurve.exists_rankOneWithTorsion_pointDenom_le_subset`, `PaperLib.WeierstrassCurve.exists_rankOne_pointDenom_le_subset_zsmul`: rank-one quadratic coordinate inclusions.
- `PaperLib.WeierstrassCurve.isGlobalMinimal_curveX3SubXAddOne`: global minimality of `y² = x³ - x + 1`.

**Sources**: [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Hindry & Silverman 1988](https://doi.org/10.1007/bf01394340), *The canonical height and integral points on elliptic curves*; [Silverman 1987](https://doi.org/10.1515/crll.1987.378.60), *A quantitative version of Siegel's theorem: integral points on elliptic curves and Catalan curves*


### Denominator Ideals and Point Denominators on Integral Weierstrass Curves

`PaperLib.NumberTheory.EllipticCurve.EllipticPointDenominators.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/EllipticPointDenominators/Basic.lean) · 42 public theorems · 5 definitions · 779 lines

For an integral Weierstrass model `E : WeierstrassCurve ℤ` and a rational point `P : (E.baseChange ℚ).toAffine.Point`, this module defines the canonical positive point denominator `pointDenom E P : ℕ` (taking `1` at infinity and the unique `d > 0` with `x.den = d²`, `y.den = d³` on affine points `P = (x, y)`) together with the reduced integer numerators `pointNumX E P` and `pointNumY E P`, establishing their lowest-terms Jacobian presentation, division-polynomial divisibility along scalar multiples, variable-change denominator comparisons, logarithmic height lower bounds, and explicit witnesses.

**Main declarations**

- `PaperLib.WeierstrassCurve.pointDenom`, `PaperLib.WeierstrassCurve.pointNumX`, `PaperLib.WeierstrassCurve.pointNumY`: canonical positive root denominator and reduced integer numerators of a rational point on `E : WeierstrassCurve ℤ`.
- `PaperLib.WeierstrassCurve.pointDenom_neg`, `PaperLib.WeierstrassCurve.pointDenom_eq_one_iff_mem_integralPointSet`, `PaperLib.WeierstrassCurve.pointDenom_eq_one_iff_mem_integralPoints`: negation invariance and characterization of integral points via `pointDenom E P = 1`.
- `PaperLib.WeierstrassCurve.coprime_pointNumX_pointDenom`, `PaperLib.WeierstrassCurve.coprime_pointNumY_pointDenom`, `PaperLib.WeierstrassCurve.eq_some_pointNumX_div_pointDenom_sq_cube`, `PaperLib.WeierstrassCurve.existsUnique_coprime_eq_div_sq_cube`: lowest-terms presentation `P = (X / Z², Y / Z³)` with `Z > 0` and `gcd(|X|, Z) = gcd(|Y|, Z) = 1`.
- `PaperLib.WeierstrassCurve.pointDenom_dvd_pointDenom_zsmul`, `PaperLib.WeierstrassCurve.pointDenom_dvd_pointDenom_nsmul`, `PaperLib.WeierstrassCurve.pointDenom_dvd_pointDenom_of_dvd`, `PaperLib.WeierstrassCurve.pointDenom_nsmul_dvd_of_dvd`: division-polynomial denominator divisibility `pointDenom E (r • P) ∣ pointDenom E (n • P)` whenever `r ∣ n` and `n • P ≠ 0`.
- `PaperLib.WeierstrassCurve.pointDenom_dvd_of_x_eq`, `PaperLib.WeierstrassCurve.pointDenom_dvd_mul_of_x_eq`, `PaperLib.WeierstrassCurve.pointEquivOfVariableChange`, `PaperLib.WeierstrassCurve.pointDenom_variableChange_dvd`, `PaperLib.WeierstrassCurve.pointDenom_dvd_mul_variableChange`, `PaperLib.WeierstrassCurve.pointDenom_pointEquivVariableChange`: denominator comparison under rational changes of variables with integral scaling and translation.
- `PaperLib.WeierstrassCurve.two_mul_log_pointDenom_le_naiveHeight`, `PaperLib.WeierstrassCurve.exists_two_mul_log_pointDenom_le_canonicalHeight_add`: logarithmic denominator lower bounds in terms of the naïve and canonical heights.
- `PaperLib.WeierstrassCurve.pointDenom_nonIntegralTwoTorsionPoint`, `PaperLib.WeierstrassCurve.pointDenom_curve37a1Point`, `PaperLib.WeierstrassCurve.pointDenom_two_nsmul_curve37a1Point`, `PaperLib.WeierstrassCurve.pointDenom_eight_nsmul_curve37a1Point`, `PaperLib.WeierstrassCurve.pointDenom_eight_nsmul_curve37a1Point_gt_one`: concrete witnesses on `nonIntegralTwoTorsionCurve` and `curve37a1`.

**Sources**: [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Silverman & Tate 1992](https://doi.org/10.1007/978-1-4757-4252-7), *Rational Points on Elliptic Curves*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Hindry & Silverman 1988](https://doi.org/10.1007/bf01394340), *The canonical height and integral points on elliptic curves*


### Mordell–Weil Quadratic Height Bounds and Prime-Denominator Counting

`PaperLib.NumberTheory.EllipticCurve.EllipticPointDenominators.MordellWeilBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/EllipticPointDenominators/MordellWeilBounds.lean) · 22 public theorems · 6 definitions · 812 lines

Flags: states conjecture(s)

For an integral Weierstrass curve `E : WeierstrassCurve ℤ` whose rational base change `E.baseChange ℚ` is an elliptic curve, this module develops the Mordell–Weil lattice-theoretic and height-theoretic bounds governing the canonical point denominator `pointDenom E`:

1. **Denominator and prime-denominator counting functions (`denomCount`, `primeDenomCount`)**: cardinality of rational points `P` with `(pointDenom E P : ℝ) ≤ Z` (respectively, with `Nat.Prime (pointDenom E P)`), together with monotonicity and positivity bounds on finite sublevel sets.
2. **Canonical-height gap and Mordell–Weil free bases (`IsMordellWeilFreeBasis`)**: Northcott finiteness yields a strictly positive lower bound `δ > 0` for `P.canonicalHeight` on non-torsion points, the Mordell–Weil theorem yields a free `ℤ`-basis `P : Fin R → E(ℚ)` modulo torsion, and positive definiteness of the Néron–Tate Gram matrix together with compactness of the unit sphere yields two-sided quadratic bounds `c_h ‖n‖² ≤ canonicalHeight (n · P + S) ≤ C_h ‖n‖²`.
3. **Exponential denominator upper bound and rank-positive counting lower bound**: comparing the naïve and canonical heights yields `pointDenom E (n · P + S) < exp (C₀ ‖n‖²)` for `‖n‖ ≥ 1`, and when `1 ≤ rank E(ℚ)`, counting integer multiples along a free generator yields `c √(log Z) ≤ denomCount E Z` for all `Z ≥ 3`.
4. **Rank-one decomposition, open prime-denominator questions, and finite-group divergence**: equivalence `finrank ℤ E(ℚ) = 1 ↔ Nonempty (E(ℚ) ≃+ torsion E(ℚ) × ℤ)`, the canonical open prime-denominator density predicates `RankOneWithTorsionPrimeDenomBoundProp` and `SubLogLogPrimeDenomDensityProp`, and divergence to `+∞` of the `log log Z`-rescaled prime denominator ratio whenever `E(ℚ)` is finite and contains at least one prime-denominator point.

**Main declarations**

- `PaperLib.WeierstrassCurve.denomCount`, `PaperLib.WeierstrassCurve.primeDenomCount`, `PaperLib.WeierstrassCurve.denomCount_def`, `PaperLib.WeierstrassCurve.primeDenomCount_def`, `PaperLib.WeierstrassCurve.primeDenomCount_le_denomCount`, `PaperLib.WeierstrassCurve.denomCount_mono`, `PaperLib.WeierstrassCurve.one_le_denomCount`, `PaperLib.WeierstrassCurve.denomCount_pos`: point-denominator and prime-denominator counting functions and elementary inequalities.
- `PaperLib.WeierstrassCurve.exists_pos_canonicalHeight_gap`: strictly positive canonical-height lower bound on non-torsion rational points.
- `PaperLib.WeierstrassCurve.IsMordellWeilFreeBasis`, `PaperLib.WeierstrassCurve.isMordellWeilFreeBasis_iff`, `PaperLib.WeierstrassCurve.IsMordellWeilFreeBasis.not_isOfFinAddOrder_of_ne_zero`, `PaperLib.WeierstrassCurve.IsMordellWeilFreeBasis.injective_sum_zsmul`, `PaperLib.WeierstrassCurve.exists_isMordellWeilFreeBasis`: free generators of `E(ℚ)` modulo torsion.
- `PaperLib.WeierstrassCurve.exists_canonicalHeight_quadratic_bounds_of_basis`, `PaperLib.WeierstrassCurve.exists_pointDenom_lt_exp_of_basis`, `PaperLib.WeierstrassCurve.exists_mordellWeil_basis_pointDenom_lt_exp`, `PaperLib.WeierstrassCurve.exists_pos_sqrt_log_le_denomCount_of_rank_pos`: quadratic canonical-height bounds, exponential point-denominator upper bounds, and `√(log Z)` counting lower bound.
- `PaperLib.WeierstrassCurve.finrank_eq_one_iff_nonempty_addEquiv_torsion_prod_int`, `PaperLib.WeierstrassCurve.RankOneWithTorsionPrimeDenomBoundProp`, `PaperLib.WeierstrassCurve.rankOneWithTorsionPrimeDenomBoundProp_def`, `PaperLib.WeierstrassCurve.rankOneWithTorsionPrimeDenomBoundProp_iff`, `PaperLib.WeierstrassCurve.SubLogLogPrimeDenomDensityProp`, `PaperLib.WeierstrassCurve.subLogLogPrimeDenomDensityProp_def`, `PaperLib.WeierstrassCurve.subLogLogPrimeDenomDensityProp_iff`, `PaperLib.WeierstrassCurve.finite_primeDenom_set_of_finite`, `PaperLib.WeierstrassCurve.tendsto_primeDenom_ratio_mul_log_log_atTop_of_finite`: rank-one structure, open prime-denominator questions, and divergence in finite Mordell–Weil groups.

**Literature-linked results**

- *conjecture, exact match* — Open question (Rydin Myerson) asking whether rank-one elliptic curves over ℚ obey a uniform O((log log Z)⁻¹) upper bound on the proportion of bounded-height points having prime denominator. (1 declaration; Einsiedler, Everest & Ward 2001; Silverman 1988)
- *conjecture, exact match* — Open question (Rydin Myerson) asking whether elliptic curves over ℚ with infinitely many prime-denominator rational points have prime-denominator ratio o((log log Z)⁻¹) as height grows. (1 declaration; Einsiedler, Everest & Ward 2001; Silverman 1988)

**Sources**: [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Einsiedler, Everest & Ward 2001](https://doi.org/10.1112/s1461157000000772), *Primes in elliptic divisibility sequences*; [Silverman 1988](https://doi.org/10.1016/0022-314x(88)90019-4), *Wieferich's criterion and the abc-conjecture*; [Hindry & Silverman 1988](https://doi.org/10.1007/bf01394340), *The canonical height and integral points on elliptic curves*


### `p`-Adic Valuation and Reduction-Kernel Filtration of Elliptic Point Denominators

`PaperLib.NumberTheory.EllipticCurve.EllipticPointDenominators.PadicPointDenom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/EllipticPointDenominators/PadicPointDenom.lean) · 5 public theorems · 3 definitions · 927 lines

For an integral Weierstrass curve `E : WeierstrassCurve ℤ`, this module connects the `p`-adic valuation `padicValNat p (pointDenom E Q)` of rational point denominators to the local kernel of reduction at `(p)` and homogenized division polynomials:

1. **Kernel of reduction and prime divisibility**: pulling back the kernel of the `p`-adic nonsingular reduction homomorphism on `E(ℚ)` shows that `{Q | Q = 0 ∨ p ∣ pointDenom E Q}` is an additive subgroup of `(E.baseChange ℚ).toAffine.Point`.
2. **Prime-to-`p` invariance and `p`-multiple valuation steps**: multiplying a point `M` with `p ∣ pointDenom E M` by `q ≥ 1` with `p ∤ q` preserves `padicValNat p (pointDenom E ·)`, while multiplying by `p` increments `padicValNat p (pointDenom E ·)` by `1` whenever `p ≥ 3` or `2 ≤ padicValNat p (pointDenom E M)` (and yields `≥ 2` at `p = 2` when `2 • M ≠ 0`).
3. **Rank of apparition and non-primitive divisibility bound**: for a non-torsion point `P`, every prime `p` dividing some `pointDenom E (m • P)` has a unique minimal positive rank of apparition `r_p`, yielding the divisibility bound `pointDenom E (n • P) ∣ D₀ * ∏ q ∈ n.primeFactors, (q * pointDenom E ((n / q) • P))` whenever `n ≥ 2` and `pointDenom E (n • P)` has no primitive prime divisor.

**Main declarations**

- `PaperLib.WeierstrassCurve.padicValNat_pointDenom_nsmul_eq_of_not_dvd`: prime-to-`p` valuation preservation along multiples.
- `PaperLib.WeierstrassCurve.padicValNat_pointDenom_prime_nsmul_eq_succ`: exact `+ 1` valuation jump under multiplication by `p` when `3 ≤ p` or `2 ≤ padicValNat p (pointDenom E M)`.
- `PaperLib.WeierstrassCurve.two_le_padicValNat_pointDenom_two_nsmul`: lower bound `2 ≤ v_2(z(2 M))` when `2 ∣ z(M)` and `2 • M ≠ 0`.
- `PaperLib.WeierstrassCurve.exists_rankOfApparition_pointDenom`: existence and uniqueness of the rank of apparition `r_p` of a prime `p` dividing `pointDenom E (m • P)`.
- `PaperLib.WeierstrassCurve.pointDenom_nsmul_dvd_of_no_primitive_prime_divisor`: key divisibility bound when `pointDenom E (n • P)` lacks a primitive prime divisor.

**Sources**: [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Silverman 2004](https://doi.org/10.1007/s00208-004-0608-0), *p-adic properties of division polynomials and elliptic divisibility sequences*; [Everest, McLaren & Ward 2006](https://doi.org/10.1016/j.jnt.2005.08.002), *Primitive divisors of elliptic divisibility sequences*; [Ward 1948](https://doi.org/10.2307/2371930), *Memoir on elliptic divisibility sequences*


### Siegel's Quantitative Height Bound on Rational Elliptic Curves

`PaperLib.NumberTheory.EllipticCurve.EllipticPointDenominators.SiegelHeightBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/EllipticPointDenominators/SiegelHeightBound.lean) · 3 public theorems · 1 definitions · 1,113 lines

This module proves Siegel's quantitative height bound `Real.log |x(P)| ≤ ε * P.naiveHeight + C` for affine points `P = (x, y) ∈ E(ℚ)` with `x ≠ 0` on any elliptic curve `E : WeierstrassCurve ℚ`, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), via:

1. **Multiplicity bound**: using the division-polynomial Wronskian `Φ_m' ΨSq_m - Φ_m ΨSq_m' = m preΨ_{2m}` and separability of `preΨ_{2m}`, every complex root of `E.Φ m - C c * E.ΨSq m` and `E.ΨSq m` (`m ≥ 2`) has multiplicity at most `2`.
2. **Roth product lower bound**: applying Roth's theorem (`κ = 5 / 2`) to complex roots of multiplicity at most `2` gives `c * H(x) ^ (-5) ≤ |G(x)|` whenever `G(x) ≠ 0`.
3. **Mordell–Weil `m`-coset decomposition and symmetric `x`-addition**: writing `P = m • Q + R` with `R` in a finite coset system and `m` chosen so `20 / m² ≤ ε`, combining the leading-term estimate for large `|x(Q)|` with the Roth bound for bounded `|x(Q)|` yields `Real.log |x(P)| ≤ 10 * Q.naiveHeight + C_R ≤ ε * P.naiveHeight + C`.
4. **Sharpness and finite-group base case**: refutation of Siegel's bound on the singular cuspidal cubic `y² = x³` at `ε = 1 / 2`, and the elementary base case when `E(ℚ)` is finite.

**Main declarations**

- `PaperLib.WeierstrassCurve.siegel_log_abs_x_le_mul_naiveHeight`: Siegel's quantitative height bound for every `E : WeierstrassCurve ℚ` with `[E.IsElliptic]` and every `ε > 0`.
- `PaperLib.WeierstrassCurve.not_siegel_log_abs_x_le_mul_naiveHeight_cuspidal`: sharpness witness showing the necessity of `[E.IsElliptic]`.
- `PaperLib.WeierstrassCurve.siegel_log_abs_x_le_mul_naiveHeight_of_finite`: direct finite-group base case.

**Sources**: [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Silverman 1987](https://doi.org/10.1515/crll.1987.378.60), *A quantitative version of Siegel's theorem: integral points on elliptic curves and Catalan curves*; [Hindry & Silverman 1988](https://doi.org/10.1007/bf01394340), *The canonical height and integral points on elliptic curves*


### Silverman's Primitive Prime Divisor Theorem and Denominator Finiteness Consequences

`PaperLib.NumberTheory.EllipticCurve.EllipticPointDenominators.SilvermanSiegel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/EllipticPointDenominators/SilvermanSiegel.lean) · 14 public theorems · 0 definitions · 691 lines

Combining Siegel's quantitative height bound (`SiegelHeightBound`) with the `p`-adic valuation filtration and non-primitive divisibility bound (`PadicPointDenom`), this module proves Silverman's Primitive Prime Divisor Theorem on integral Weierstrass models of rational elliptic curves, together with its core arithmetic consequences and hypothesis-sharpness witnesses:

1. **Linear-logarithmic height bounds, Northcott finiteness, and Siegel's finiteness of integral points**: `P.naiveHeight ≤ 3 * log (pointDenom E P) + C`, `P.canonicalHeight ≤ 3 * log (pointDenom E P) + C'`, finiteness and coset-counting bounds for `{P | pointDenom E P ≤ Z}`, and finiteness of `integralPointSet E ℚ` and `E.integralPoints`.
2. **Silverman's Primitive Prime Divisor Theorem and variable-change invariance**: for any integral Weierstrass model `E : WeierstrassCurve ℤ` with `(E.baseChange ℚ).IsElliptic` and any non-torsion rational point `P`, `pointDenom E (n • P)` admits a primitive prime divisor for all sufficiently large `n`, together with explicit transfer of primitive prime divisors across rational variable changes to globally minimal models.
3. **Small-discriminant global minimality and torsion sharpness counterexample**: every integral model with `|Δ| < 4096` is globally minimal over `ℤ`; on `nonIntegralTwoTorsionCurve` (`Δ = 3025`), the `2`-torsion point `(-1/4, -3/8)` has `pointDenom = 2` on odd multiples and `1` on even multiples, demonstrating the necessity of the non-torsion hypothesis.

**Main declarations**

- **Height bounds, Northcott finiteness, and integral-point finiteness**: `PaperLib.WeierstrassCurve.naiveHeight_le_three_mul_log_pointDenom`, `PaperLib.WeierstrassCurve.canonicalHeight_le_three_mul_log_pointDenom`, `PaperLib.WeierstrassCurve.finite_pointDenom_le`, `PaperLib.WeierstrassCurve.finite_integralPointSet`, `PaperLib.WeierstrassCurve.finite_integralPoints`, `PaperLib.WeierstrassCurve.exists_ncard_pointDenom_le_bound`.
- **Silverman's Primitive Prime Divisor Theorem and variable-change transfer**: `PaperLib.WeierstrassCurve.silverman_primitive_prime_divisor`, `PaperLib.WeierstrassCurve.exists_reducedMinimalModel_variableChange`, `PaperLib.WeierstrassCurve.eventually_primitive_prime_divisor_of_variableChange`.
- **Global minimality and torsion sharpness witnesses**: `PaperLib.WeierstrassCurve.isGlobalMinimal_baseChange_of_natAbs_Δ_lt`, `PaperLib.WeierstrassCurve.isGlobalMinimal_nonIntegralTwoTorsionCurve`, `PaperLib.WeierstrassCurve.two_nsmul_nonIntegralTwoTorsionPoint`, `PaperLib.WeierstrassCurve.pointDenom_nsmul_nonIntegralTwoTorsionPoint`, `PaperLib.WeierstrassCurve.not_silverman_primitive_prime_divisor_of_torsion`.

**Sources**: [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Everest, McLaren & Ward 2006](https://doi.org/10.1016/j.jnt.2005.08.002), *Primitive divisors of elliptic divisibility sequences*; [Silverman 1987](https://doi.org/10.1515/crll.1987.378.60), *A quantitative version of Siegel's theorem: integral points on elliptic curves and Catalan curves*; [Silverman 2004](https://doi.org/10.1007/s00208-004-0608-0), *p-adic properties of division polynomials and elliptic divisibility sequences*


### Faltings's Subvariety Theorem and the Characteristic-Zero Mordell–Lang Theorem

`PaperLib.NumberTheory.EllipticCurve.FaltingsMordell.MordellLang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/FaltingsMordell/MordellLang.lean) · 23 public theorems · 0 definitions · 1,052 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

This module declares the canonical `megatheorem` pillar for subvarieties of abelian varieties — the full characteristic-zero Mordell–Lang Theorem for subgroups of finite rational rank (`mordellLang_charZero`, Faltings 1991/1994, Raynaud 1983, Hindry 1988, McQuillan 1995, Vojta

**Megatheorems (literature results taken as axioms)**

- `mordellLang_charZero` — Characteristic-Zero Mordell–Lang Theorem [Faltings 1991; Faltings 1994; Raynaud 1983; McQuillan 1995]

**Main results**

- All public declarations live in `namespace PaperLib.AlgebraicGeometry.AbelianVariety`.
- **Closure and special-locus helpers (under standard Lean axioms)**: `zariskiClosure_empty`, `zariskiClosure_iUnion`, `translateSubscheme_zeroSubscheme`, `zariskiClosure_singleton`, and `rationalPointsIn_translateSubscheme_subset_specialLocus`.
- **Megatheorem pillar**:
- `mordellLang_charZero`: finite abelian-coset decomposition and Zariski closure identity for `X(Ω) ∩ Γ` when `Ω` is algebraically closed of characteristic `0` and `Γ ≤ A(Ω)` has finite rational rank.
- **`@[megatheorem_corollary]` consequences**:
- Faltings's Subvariety Theorem over number fields: `faltings_abelianSubvariety`, deduced from `mordellLang_charZero`, `mordellWeil_fg`, and `isAbelianSubvariety_map_of_galois_invariant`.
- Division-subgroup Mordell–Lang: `mordellLang_charZero_divisionSubgroup`.
- Raynaud's Manin–Mumford theorem and coset-free torsion finiteness: `maninMumford_charZero`.
- Number-field special-locus, coset-free, base-change coset-free, simple, and geometrically simple finiteness: `faltings_abelianSubvariety_corollaries`.
- Characteristic-zero finite-rank special-locus, coset-free, and simple finiteness: `mordellLang_specialLocus_and_simple`.
- Base-change finite-rank and torsion finiteness for geometrically simple abelian varieties: `finite_baseChange_of_isGeometricallySimple_of_ne_bot`.
- **Base-case witnesses (under standard Lean axioms)**: `faltings_abelianSubvariety_of_finite`, `faltings_abelianSubvariety_top`, `faltings_abelianSubvariety_zeroSubscheme`, `exists_nontrivial_faltings_abelianSubvariety_zeroSubscheme`, `faltings_abelianSubvariety_trivial`, `mordellLang_charZero_of_finite`, `mordellLang_charZero_top`, `mordellLang_charZero_bot_subgroup`, and `mordellLang_charZero_zeroSubscheme`.
- **Hypothesis-sharpness counterexamples (under standard Lean axioms)**: `exists_rat_product_proper_subscheme_infinite_rationalPoints`, `exists_rat_geometricallySimple_infinite_rationalPoints`, and `exists_algClosed_proper_subscheme_infinite_torsion`.

**Literature-linked results**

- *theorem, exact match* — Statement of the characteristic-zero Mordell-Lang theorem characterizing intersections of closed subschemes of abelian varieties with finite-rational-rank subgroups. (1 declaration; Faltings 1991; Faltings 1994; Raynaud 1983; McQuillan 1995)
- *theorem, close match* — Zariski-closure and special-locus helpers, Faltings's Subvariety Theorem deduced via Mordell-Weil and Galois descent, division-subgroup Mordell-Lang, Raynaud's Manin-Mumford theorem, and special-locus, coset-free, and simple-variety finiteness corollaries. (11 declarations; Faltings 1991; Faltings 1994; Raynaud 1983; McQuillan 1995)
- *theorem, close match* — Unconditional base-case witnesses and hypothesis-sharpness counterexamples proved in Lean under standard Lean axioms. (12 declarations; Faltings 1991; Hindry & Silverman 2000; Lang 1983)

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Faltings 1991](https://doi.org/10.2307/2944319), *Diophantine Approximation on Abelian Varieties*; [Faltings 1994](https://doi.org/10.1016/b978-0-12-197270-7.50012-7), *The General Case of S. Lang's Conjecture*; [Raynaud 1983](https://doi.org/10.1007/bf01393342), *Courbes sur une variété abélienne et points de torsion*; [McQuillan 1995](https://doi.org/10.1007/bf01241125), *Division points on semi-abelian varieties*; [Vojta 1996](https://doi.org/10.1007/s002220050092), *Integral points on subvarieties of semiabelian varieties, I*


### Good Reduction of Abelian Varieties and Base/Sharpness Cases for Shafarevich Finiteness

`PaperLib.NumberTheory.EllipticCurve.FaltingsMordell.Shafarevich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/FaltingsMordell/Shafarevich.lean) · 21 public theorems · 2 definitions · 830 lines

This module develops good reduction for abelian varieties over discrete valuation rings and base rings, establishes closure under isomorphism, trivial abelian varieties, finite products, and iterated powers, proves elliptic-curve Weierstrass bridges to abelian-variety isomorphism and good reduction, and proves under standard Lean axioms unconditional base cases (`dim = 0`, `g = 0` with a rational point, `ℙ¹_K`, and `y² = x³ - x` away from `2`) together with hypothesis-sharpness counterexamples (necessity of finiteness of `S`, fixed dimension `g`, and fixed genus `g`) for Shafarevich finiteness.

**Main definitions**

- `PaperLib.AlgebraicGeometry.AbelianVariety.HasGoodReduction`: good reduction of an abelian variety `A` over `K` relative to `R → K`.
- `PaperLib.AlgebraicGeometry.AbelianVariety.pow`: iterated `d`-fold product power `Aᵈ`.

**Main results**

- `PaperLib.AlgebraicGeometry.AbelianVariety.hasGoodReduction_def`, `PaperLib.AlgebraicGeometry.AbelianVariety.hasGoodReduction_iff`, `PaperLib.AlgebraicGeometry.AbelianVariety.HasGoodReduction.of_iso`, `PaperLib.AlgebraicGeometry.AbelianVariety.hasGoodReduction_iff_of_iso`, `PaperLib.AlgebraicGeometry.AbelianVariety.hasGoodReduction_trivial`, `PaperLib.AlgebraicGeometry.AbelianVariety.HasGoodReduction.prod`, `PaperLib.AlgebraicGeometry.AbelianVariety.pow_zero`, `PaperLib.AlgebraicGeometry.AbelianVariety.pow_succ`, `PaperLib.AlgebraicGeometry.AbelianVariety.dim_pow`, `PaperLib.AlgebraicGeometry.AbelianVariety.HasGoodReduction.pow`: invariance and closure properties of good reduction and powers.
- `PaperLib.WeierstrassCurve.toAbelianVariety_iso_iff_exists_variableChange`, `PaperLib.WeierstrassCurve.j_eq_of_toAbelianVariety_iso`, `PaperLib.WeierstrassCurve.HasGoodReduction.hasGoodReduction_toAbelianVariety`: bridges between elliptic Weierstrass curves and `1`-dimensional abelian varieties.
- `PaperLib.AlgebraicGeometry.AbelianVariety.shafarevich_abelianVariety_dim_zero`, `PaperLib.AlgebraicGeometry.AbelianVariety.exists_rat_elliptic_goodReduction_away_from_two`, `not_shafarevich_abelianVariety_without_finite_bad_places`, and `not_shafarevich_abelianVariety_without_dim_bound` (in `PaperLib.AlgebraicGeometry.AbelianVariety`): abelian-variety base cases and sharpness counterexamples under standard Lean axioms.
- `PaperLib.AlgebraicGeometry.iso_projectiveLine_of_genus_zero_of_rationalPoint`, `PaperLib.AlgebraicGeometry.shafarevich_curve_genus_zero_of_rationalPoint`, `PaperLib.AlgebraicGeometry.hasGoodReduction_projectiveLine_everywhere`, `PaperLib.AlgebraicGeometry.not_shafarevich_curve_without_genus_bound`: curve base cases (`g = 0`, `ℙ¹_K`) and genus-unboundedness sharpness via Fermat curves.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in EllipticCurve.FaltingsMordell.Shafarevich (Faltings's Shafarevich Finiteness Theorems for Abelian Varieties and Algebraic Curves). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Neukirch 1999)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in EllipticCurve.FaltingsMordell.Shafarevich (Faltings's Shafarevich Finiteness Theorems for Abelian Varieties and Algebraic Curves). (6 declarations; Faltings 1986; Faltings & Wüstholz 1984; Neukirch 1999)

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Faltings 1986](https://doi.org/10.1007/978-1-4613-8655-1_2), *Finiteness Theorems for Abelian Varieties over Number Fields*; [Faltings & Wüstholz 1984](https://doi.org/10.1007/978-3-322-83918-3), *Rational Points*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Tate–Zarhin–Faltings–Mori–de Jong Semisimplicity and Isogeny Theorems for Abelian Varieties

`PaperLib.NumberTheory.EllipticCurve.FaltingsMordell.TateIsogeny` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/FaltingsMordell/TateIsogeny.lean) · 50 public theorems · 17 definitions · 1,178 lines

Flags: 10 results depend on megatheorems

Constructs the left Galois action of `L ≃ₐ[K] L` on `A(L)`, `T_ℓ(A, L)`, and `V_ℓ(A, L) = ℚ_[ℓ] ⊗_{ℤ_[ℓ]} T_ℓ(A, L)` of an abelian variety `A` over `K`, proves under standard Lean axioms functoriality, isogeny invariance of `V_ℓ`, and the elliptic-curve Tate module comparison, declares the unified semisimplicity and Tate isogeny theorem over arbitrary finitely generated fields (`tate_finitelyGeneratedField`, Tate 1966 / Zarhin 1975 / Faltings 1983 / Faltings–Wüstholz 1984 / de Jong 1998) as a canonical `megatheorem` pillar, deduces Faltings's number-field theorem `faltings_tate` (Satz 3–4, 1983), Satz 3, Satz 4, and the elliptic-curve isogeny equivalence as `@[megatheorem_corollary]` consequences, and gives base-case witnesses and hypothesis-sharpness counterexamples under standard Lean axioms.

**Main definitions**

- All public declarations live in `namespace PaperLib.AlgebraicGeometry.AbelianVariety`.
- `PaperLib.AlgebraicGeometry.AbelianVariety.specOver`, `PaperLib.AlgebraicGeometry.AbelianVariety.galoisPointAction`, `PaperLib.AlgebraicGeometry.AbelianVariety.galoisTateRepresentation`, `PaperLib.AlgebraicGeometry.AbelianVariety.rationalTateModule`, `PaperLib.AlgebraicGeometry.AbelianVariety.rationalGaloisTateRepresentation`: the left Galois action on `L`-points and the integral and rational `ℓ`-adic Galois representations.
- `PaperLib.AlgebraicGeometry.AbelianVariety.tateIntertwiningMap`, `PaperLib.AlgebraicGeometry.AbelianVariety.tateHomMap`, `PaperLib.AlgebraicGeometry.AbelianVariety.rationalTateIntertwiningMap`, `PaperLib.AlgebraicGeometry.AbelianVariety.IsIsogeny.rationalGaloisTateEquiv`, `PaperLib.AlgebraicGeometry.AbelianVariety.faltingsTateHomLinearEquiv`: equivariant maps on Tate modules, the `ℤ_[ℓ]`-linear Tate homomorphism comparison map, and isogeny invariance of `V_ℓ`.

**Main results**

- `PaperLib.AlgebraicGeometry.AbelianVariety.nonempty_linearEquiv_tateModule_toAbelianVariety`, `nonempty_linearEquiv_rationalTateModule_toAbelianVariety`, and `PaperLib.AlgebraicGeometry.AbelianVariety.isIsogeny_of_ne_one_toAbelianVariety`: rank-`2` Tate module comparison and the non-trivial homomorphism isogeny dichotomy for elliptic curves.
- `PaperLib.AlgebraicGeometry.AbelianVariety.tate_finitelyGeneratedField` (`megatheorem`, Tate 1966 / Zarhin 1975 / Faltings 1983 / Faltings–Wüstholz 1984 Ch. VI / de Jong 1998 Thm. 2.6), with `@[megatheorem_corollary]` consequences `PaperLib.AlgebraicGeometry.AbelianVariety.faltings_tate` (Faltings 1983 Satz 3–4), `PaperLib.AlgebraicGeometry.AbelianVariety.faltings_tate_semisimple`, `PaperLib.AlgebraicGeometry.AbelianVariety.faltings_tate_hom_bijective`, `PaperLib.AlgebraicGeometry.AbelianVariety.faltings_tate_hom_injective`, `PaperLib.AlgebraicGeometry.AbelianVariety.faltings_tate_hom_surjective`, `PaperLib.AlgebraicGeometry.AbelianVariety.faltingsTateHomLinearEquiv_apply`, `PaperLib.AlgebraicGeometry.AbelianVariety.faltings_tate_semisimple_elliptic`, `exists_isIsogeny_of_nonempty_rationalGaloisTateEquiv_elliptic`, and `exists_isIsogeny_iff_nonempty_rationalGaloisTateEquiv_elliptic`.
- Base cases (under standard Lean axioms): `PaperLib.AlgebraicGeometry.AbelianVariety.tateHomMap_bijective_of_dim_zero_left`, `PaperLib.AlgebraicGeometry.AbelianVariety.tateHomMap_bijective_of_dim_zero_right`, `isSemisimpleRepresentation_rationalGaloisTate_of_dim_zero`, `isSemisimpleRepresentation_rationalGaloisTate_of_isAlgClosed`, and `PaperLib.AlgebraicGeometry.AbelianVariety.exists_rat_elliptic_isogeny_rationalGaloisTateEquiv`.
- Sharpness counterexamples (under standard Lean axioms): `PaperLib.AlgebraicGeometry.AbelianVariety.not_surjective_tateHomMap_of_isAlgClosed_charZero`, `PaperLib.AlgebraicGeometry.AbelianVariety.not_bijective_tateHomMap_of_isAlgClosed_charZero`, `PaperLib.AlgebraicGeometry.AbelianVariety.not_surjective_tateHomMap_complex`, `PaperLib.AlgebraicGeometry.AbelianVariety.not_bijective_tateHomMap_complex`, `PaperLib.AlgebraicGeometry.AbelianVariety.not_exists_finset_subfieldClosure_eq_top_complex`, and `PaperLib.AlgebraicGeometry.AbelianVariety.not_isSemisimpleRepresentation_integral_tate_rat`.

**Literature-linked results**

- *theorem, exact match* — Statement of the unified Tate–Zarhin–Faltings–Mori–de Jong semisimplicity and Tate isogeny theorem for abelian varieties over arbitrary finitely generated fields at primes invertible in the base field. (1 declaration; Tate 1966; Zarhin 1974; Faltings 1983; Faltings & Wüstholz 1984)
- *theorem, exact match* — Faltings's semisimplicity and Tate isogeny theorems for l-adic Galois representations of abelian varieties over algebraic number fields, deduced from tate_finitelyGeneratedField. (1 declaration; Faltings 1986; Faltings & Wüstholz 1984)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.TateIsogeny (Faltings's Semisimplicity and Tate Isogeny Theorems for Abelian Varieties). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Neukirch 1999)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.TateIsogeny (Faltings's Semisimplicity and Tate Isogeny Theorems for Abelian Varieties). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Neukirch 1999)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.TateIsogeny (Faltings's Semisimplicity and Tate Isogeny Theorems for Abelian Varieties). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Neukirch 1999)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.TateIsogeny (Faltings's Semisimplicity and Tate Isogeny Theorems for Abelian Varieties). (4 declarations; Faltings 1986; Faltings & Wüstholz 1984; Neukirch 1999)

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Tate 1966](https://doi.org/10.1007/bf01404549), *Endomorphisms of abelian varieties over finite fields*; [Zarhin 1974](https://doi.org/10.1070/im1974v008n03abeh002116), *A remark on endomorphisms of abelian varieties over function fields of finite characteristic*; [Faltings 1983](https://doi.org/10.1007/bf01388432), *Endlichkeitssatze fur abelsche Varietaten uber Zahlkorpern*; [Faltings & Wüstholz 1984](https://doi.org/10.1007/978-3-322-83918-3), *Rational Points*; [Faltings 1986](https://doi.org/10.1007/978-1-4613-8655-1_2), *Finiteness Theorems for Abelian Varieties over Number Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Albanese Point-Pullback Sets, Curve Base Change, and Uniform Mordell–Lang Sharpness

`PaperLib.NumberTheory.EllipticCurve.FaltingsMordell.UniformMordell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/FaltingsMordell/UniformMordell.lean) · 16 public theorems · 5 definitions · 471 lines

This module develops the Albanese point-pullback set and curve-to-abelian-variety base-change infrastructure on canonical `TauCeti` and `PaperLib` carriers, and proves unconditional base-case cardinality bounds together with the genus-`1` sharpness counterexample for uniform Mordell–Lang bounds on curves.

**Main definitions**

- `PaperLib.NumberTheory.EllipticCurve.albanesePreimagePoints`: the set of `Ω`-rational sections of `X / Spec Ω` whose image under `a : X ⟶ J.toOver` lies in a subgroup `Γ ≤ J(Ω)`.
- `PaperLib.NumberTheory.EllipticCurve.albanesePreimagePointsIdEquiv`: canonical bijection between `albanesePreimagePoints (𝟙 J.toOver) Γ` and `Γ`.
- `PaperLib.NumberTheory.EllipticCurve.overPointEquivRationalPoint`: canonical equivalence between sections `𝟙_ (Over (Spec K)) ⟶ Over.mk (C ↘ Spec K)` and `K`-rational points `(C ↘ Spec K).RationalPoint K`.
- `PaperLib.NumberTheory.EllipticCurve.baseChangeCurveOverMorphism`: base change of a morphism `a : Over.mk (C ↘ Spec K) ⟶ J.toOver` along a field extension `K → Ω` to a morphism `C ×_K Ω ⟶ (J.baseChange Ω).toOver`.

**Main results**

- `PaperLib.NumberTheory.EllipticCurve.mem_albanesePreimagePoints_iff`, `PaperLib.NumberTheory.EllipticCurve.albanesePreimagePoints_mono`, `PaperLib.NumberTheory.EllipticCurve.albanesePreimagePoints_map_injective`, `PaperLib.NumberTheory.EllipticCurve.finite_albanesePreimagePoints_of_finite`, `PaperLib.NumberTheory.EllipticCurve.subsingleton_albanesePreimagePoints_bot`: basic membership, monotonicity, injectivity, finiteness, and trivial-subgroup subsingleton properties of `albanesePreimagePoints`.
- `PaperLib.NumberTheory.EllipticCurve.baseChangeCurveOverMorphism_comp_eqToHom_left_fst`, `PaperLib.NumberTheory.EllipticCurve.isClosedImmersion_baseChangeCurveOverMorphism_left`, `overPointEquivRationalPoint_symm_rationalPointPullbackEmbed_comp`: projection compatibility, preservation of closed immersions, and rational-point pullback compatibility under base change.
- `PaperLib.NumberTheory.EllipticCurve.uniform_mordellLang_base_case_bot`, `PaperLib.NumberTheory.EllipticCurve.uniform_mordellLang_base_case_trivial_abelianVariety`, `PaperLib.NumberTheory.EllipticCurve.uniform_mordellLang_base_case_empty_curve`: unconditional base cases of uniform Mordell–Lang bounds for `Γ = ⊥`, trivial abelian varieties, and curves with empty rational-point locus.
- `PaperLib.NumberTheory.EllipticCurve.not_uniform_mordellLang_genus_one`: sharpness counterexample showing that finiteness and uniform bounds on `albanesePreimagePoints` fail at genus `g = 1`, witnessed by `y² = x³ - x` over `AlgebraicClosure ℚ`.

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Faltings 1991](https://doi.org/10.2307/2944319), *Diophantine Approximation on Abelian Varieties*; [Raynaud 1983](https://doi.org/10.1007/bf01393342), *Courbes sur une variété abélienne et points de torsion*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*


### Vojta–Bombieri Cone Bounds, Uniform Large-Point Finiteness, and Abel–Jacobi Descent

`PaperLib.NumberTheory.EllipticCurve.FaltingsMordell.VojtaCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/FaltingsMordell/VojtaCone.lean) · 34 public theorems · 1 definitions · 827 lines

This module formalizes the Euclidean Diophantine-approximation cone bound introduced by Vojta (1991) and simplified by Bombieri (1990) (`PaperLib.NumberTheory.EllipticCurve.IsVojtaConeBounded`), proves Bombieri–Vojta uniform quantitative finiteness of large points without Northcott (`PaperLib.NumberTheory.EllipticCurve.exists_uniform_natCard_norm_ge_le`) and full finiteness under Northcott (`PaperLib.NumberTheory.EllipticCurve.IsMumfordSet.finite_of_isVojtaConeBounded`), exhibits the bounded-annulus sharpness witness showing that the Vojta cone bound alone cannot bound large points without Mumford's gap (`PaperLib.NumberTheory.EllipticCurve.vojta_large_point_infinite_without_mumford`), and deduces the Abel–Jacobi Mordell–Weil–Mumford–Vojta finiteness principle (`PaperLib.NumberTheory.EllipticCurve.finite_of_abel_jacobi`) by combining `PaperLib.NumberTheory.FaltingsMordell.CallSilverman` and `PaperLib.NumberTheory.FaltingsMordell.MumfordGap`.

**Main definitions**

- `PaperLib.NumberTheory.EllipticCurve.IsVojtaConeBounded`: `(γ, R₁, Λ)`-Vojta large-ratio cone bound on a subset `S` of a real inner product space `E`.

**Main results**

- `PaperLib.NumberTheory.EllipticCurve.isVojtaConeBounded_def`, `PaperLib.NumberTheory.EllipticCurve.isVojtaConeBounded_iff`, `PaperLib.NumberTheory.EllipticCurve.IsVojtaConeBounded.inner_lt`, `PaperLib.NumberTheory.EllipticCurve.IsVojtaConeBounded.norm_lt_mul`, `PaperLib.NumberTheory.EllipticCurve.isVojtaConeBounded_empty`, `PaperLib.NumberTheory.EllipticCurve.isVojtaConeBounded_of_subsingleton`, `PaperLib.NumberTheory.EllipticCurve.isVojtaConeBounded_singleton`, `PaperLib.NumberTheory.EllipticCurve.IsVojtaConeBounded.mono`, `PaperLib.NumberTheory.EllipticCurve.IsVojtaConeBounded.mono_params`, `PaperLib.NumberTheory.EllipticCurve.LinearIsometry.isVojtaConeBounded_image_iff`, `PaperLib.NumberTheory.EllipticCurve.IsVojtaConeBounded.image_linearIsometry`, `PaperLib.NumberTheory.EllipticCurve.IsVojtaConeBounded.preimage_linearIsometry`: characterizations, monotonicity, and linear-isometry invariance of `IsVojtaConeBounded`.
- `PaperLib.NumberTheory.EllipticCurve.exists_uniform_card_toFinset_norm_ge_max_le`, `PaperLib.NumberTheory.EllipticCurve.exists_uniform_threshold_card_toFinset_norm_ge_le`, `PaperLib.NumberTheory.EllipticCurve.exists_uniform_card_toFinset_norm_ge_le`, `PaperLib.NumberTheory.EllipticCurve.exists_uniform_natCard_norm_ge_max_le`, `PaperLib.NumberTheory.EllipticCurve.exists_uniform_threshold_natCard_norm_ge_le`, `PaperLib.NumberTheory.EllipticCurve.exists_uniform_natCard_norm_ge_le`, `PaperLib.NumberTheory.EllipticCurve.exists_natCard_norm_ge_le`: Bombieri–Vojta uniform quantitative finiteness of large points without Northcott, with uniform bound `K` depending solely on `(E, θ, γ, Λ)` and `S`-independent threshold `R_star > 0` (explicitly realized by `max (mumfordGapThreshold θ c γ) R₁`).
- `PaperLib.NumberTheory.EllipticCurve.IsMumfordSet.finite_of_isVojtaConeBounded`: full finiteness of `S` when `S` also has finite norm sublevel sets.
- `PaperLib.NumberTheory.EllipticCurve.isVojtaConeBounded_range_two_add_inv_two_pow_smul`, `PaperLib.NumberTheory.EllipticCurve.norm_ge_two_eq_self_range_two_add_inv_two_pow_smul`, `PaperLib.NumberTheory.EllipticCurve.infinite_range_two_add_inv_two_pow_smul`, `PaperLib.NumberTheory.EllipticCurve.not_isMumfordSet_zero_range_two_add_inv_two_pow_smul`, `PaperLib.NumberTheory.EllipticCurve.vojta_large_point_infinite_without_mumford`: necessity of Mumford's gap for large-point finiteness (`S₃ = {(2 + 2⁻ⁿ) e₀ | n ∈ ℕ}` in `EuclideanSpace ℝ (Fin 2)`).
- `PaperLib.NumberTheory.EllipticCurve.injective_of_inner_eq_abelianNeronTatePairing`, `PaperLib.NumberTheory.EllipticCurve.finite_norm_le_range_of_inner_eq_abelianNeronTatePairing` (and its subset-of-range variant), `PaperLib.NumberTheory.EllipticCurve.finite_set_of_abel_jacobi`, `PaperLib.NumberTheory.EllipticCurve.finite_of_abel_jacobi`, `PaperLib.NumberTheory.EllipticCurve.finite_of_abel_jacobi_finite_le`: Abel–Jacobi Mordell–Weil–Mumford–Vojta finiteness principle.
- `PaperLib.NumberTheory.EllipticCurve.exists_isVojtaConeBounded_euclideanSpace_fin_two`, `PaperLib.NumberTheory.EllipticCurve.not_isVojtaConeBounded_range_four_pow_smul`, `PaperLib.NumberTheory.EllipticCurve.exists_not_isVojtaConeBounded_euclideanSpace_fin_two`: `[Nontrivial]` positive and negative witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*


### Weierstrass Formal Group Expansions, Base Change, and Honda Formal Group Interoperability

`PaperLib.NumberTheory.EllipticCurve.FormalGroupHondaInterop.WeierstrassHondaBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/FormalGroupHondaInterop/WeierstrassHondaBridge.lean) · 54 public theorems · 0 definitions · 791 lines

This module bridges the formal group law of a Weierstrass curve (`WeierstrassCurve.formalGroup`, `WeierstrassCurve.formalW`, `WeierstrassCurve.formalU`, and `WeierstrassCurve.formalInverseDenom`) with Honda's canonical height-`h` `p`-typical formal group laws (`FormalGroup.hondaFormalGroup`):

1. **Low-degree Weierstrass `w`- and `u`-expansion coefficients (`PaperLib.NumberTheory.EllipticCurve.formalWCoeff_four` through `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_seven`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_leadingTerms_simp`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_short_eight`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_short_leadingTerms`, `PaperLib.NumberTheory.EllipticCurve.formalUCoeff_zero` through `PaperLib.NumberTheory.EllipticCurve.formalUCoeff_four`, `PaperLib.NumberTheory.EllipticCurve.coeff_formalInverseDenom_of_two_le`)**: explicit closed formulas for the leading coefficients of `w(z)` up to degree `7` in full generality, degree `8` when `a₁ = a₂ = 0` (for arbitrary `a₃, a₄, a₆`), and degree `9` in short Weierstrass form (`a₁ = a₂ = a₃ = 0`), where all five Weierstrass coefficients `a₁, a₂, a₃, a₄, a₆` appear explicitly, together with `u(z)` and `formalInverseDenom` expansions and power-series orders.
2. **Ring-homomorphism and algebra base-change invariance (`PaperLib.NumberTheory.EllipticCurve.weierstrassBaseChange_formalW_compat`, `PaperLib.NumberTheory.EllipticCurve.weierstrassBaseChange_honda_compat`)**: functoriality of `formalWCoeff`, `formalUCoeff`, `formalW`, `formalU`, `formalInverseDenom`, `formalInverse`, `wEquationRHS`, `formalGroup`, `nsmulSeries`, and `hasseInvariant` under ring homomorphisms, algebra base change, composition, and scalar towers, paired with `FormalGroup.map_hondaFormalGroup`.
3. **Finite-height and supersingular height-two Weierstrass–Honda comparison (`PaperLib.NumberTheory.EllipticCurve.weierstrass_height_eq_honda_tfae`, `PaperLib.NumberTheory.EllipticCurve.weierstrass_hasseInvariant_eq_honda_of_one_lt_height`, `PaperLib.NumberTheory.EllipticCurve.supersingularHeightTwo_profile_of_field`, `PaperLib.NumberTheory.EllipticCurve.supersingularHeightTwo_hondaComparison`)**: base-change permanence of formal-group height for Weierstrass curves, equivalence between height `h`, `[p]`-series order `p ^ h`, and formal group isomorphism to `FormalGroup.hondaFormalGroup p h K` over separably closed fields of characteristic `p`, Hasse invariant vanishing and Honda comparison for height `h > 1`, and the full supersingular height-two comparison package with Landweber height ideals.

**Main results**

- `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_four`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_five`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_six`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_seven`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_leadingTerms_simp`: general `w`-expansion coefficients in degrees `4` through `7`.
- `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_short_four`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_short_five`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_short_six`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_short_seven`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_short_eight`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_short_nine`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_short_leadingTerms`: vanishing and closed-form `w` coefficients up to degree `9` when low-weight Weierstrass coefficients vanish.
- `PaperLib.NumberTheory.EllipticCurve.formalUCoeff_zero`, `PaperLib.NumberTheory.EllipticCurve.formalUCoeff_one`, `PaperLib.NumberTheory.EllipticCurve.formalUCoeff_two`, `PaperLib.NumberTheory.EllipticCurve.formalUCoeff_three`, `PaperLib.NumberTheory.EllipticCurve.formalUCoeff_four`, `PaperLib.NumberTheory.EllipticCurve.coeff_formalW_leadingTerms`, `PaperLib.NumberTheory.EllipticCurve.coeff_formalU_leadingTerms`, `PaperLib.NumberTheory.EllipticCurve.order_formalU`, `PaperLib.NumberTheory.EllipticCurve.order_formalW`: unit-series coefficients and exact power-series orders.
- `PaperLib.NumberTheory.EllipticCurve.coeff_formalInverseDenom_of_two_le`, `PaperLib.NumberTheory.EllipticCurve.coeff_zero_formalInverseDenom`, `PaperLib.NumberTheory.EllipticCurve.coeff_one_formalInverseDenom`, `PaperLib.NumberTheory.EllipticCurve.coeff_two_formalInverseDenom`, `PaperLib.NumberTheory.EllipticCurve.coeff_three_formalInverseDenom`, `PaperLib.NumberTheory.EllipticCurve.coeff_four_formalInverseDenom`: coefficients of `W.formalInverseDenom`.
- `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_map`, `PaperLib.NumberTheory.EllipticCurve.formalUCoeff_map`, `PaperLib.NumberTheory.EllipticCurve.formalU_map`, `PaperLib.NumberTheory.EllipticCurve.formalW_baseChange`, `PaperLib.NumberTheory.EllipticCurve.formalU_baseChange`, `PaperLib.NumberTheory.EllipticCurve.formalWCoeff_baseChange`, `PaperLib.NumberTheory.EllipticCurve.formalUCoeff_baseChange`, `PaperLib.NumberTheory.EllipticCurve.formalGroup_baseChange`, `PaperLib.NumberTheory.EllipticCurve.weierstrassBaseChange_formalW_compat`, `PaperLib.NumberTheory.EllipticCurve.formalInverseDenom_baseChange`, `PaperLib.NumberTheory.EllipticCurve.formalInverse_baseChange`, `PaperLib.NumberTheory.EllipticCurve.wEquationRHS_baseChange`, `PaperLib.NumberTheory.EllipticCurve.formalW_map_comp`, `PaperLib.NumberTheory.EllipticCurve.formalGroup_map_comp`, `PaperLib.NumberTheory.EllipticCurve.formalW_baseChange_tower`, `PaperLib.NumberTheory.EllipticCurve.formalGroup_baseChange_tower`, `PaperLib.NumberTheory.EllipticCurve.nsmulSeries_formalGroup_baseChange`, `PaperLib.NumberTheory.EllipticCurve.hasseInvariant_formalGroup_baseChange`, `PaperLib.NumberTheory.EllipticCurve.weierstrassBaseChange_honda_compat`: ring-homomorphism, algebra base-change, composition, and scalar-tower functoriality.
- `PaperLib.NumberTheory.EllipticCurve.weierstrass_height_baseChange`, `PaperLib.NumberTheory.EllipticCurve.weierstrass_height_eq_iff_order_nsmulSeries_eq`, `PaperLib.NumberTheory.EllipticCurve.weierstrass_height_eq_honda_tfae`, `PaperLib.NumberTheory.EllipticCurve.weierstrass_not_isOrdinary_of_one_lt_height`, `PaperLib.NumberTheory.EllipticCurve.weierstrass_hasseInvariant_eq_zero_of_one_lt_height`, `PaperLib.NumberTheory.EllipticCurve.weierstrass_hasseInvariant_eq_honda_of_one_lt_height`, `PaperLib.NumberTheory.EllipticCurve.supersingularHeightTwo_profile_of_field`, `PaperLib.NumberTheory.EllipticCurve.supersingularHeightTwo_hondaComparison`: finite-height Weierstrass–Honda comparison, Hasse-invariant vanishing, and supersingular height-two profile.

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Honda 1970](https://doi.org/10.2969/jmsj/02220213), *On the theory of commutative formal groups*; [Lubin & Tate 1965](https://doi.org/10.2307/1970622), *Formal complex multiplication in local fields*; [Fröhlich 1968](https://doi.org/10.1007/bfb0074373), *Formal Groups*


### Minimal Weierstrass Models, Reduction Types, and Potential Good Reduction

`PaperLib.NumberTheory.EllipticCurve.KodairaNeronReduction.MinimalWeierstrassTate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/KodairaNeronReduction/MinimalWeierstrassTate.lean) · 90 public theorems · 15 definitions · 1,499 lines

Canonical theory of integral and minimal Weierstrass models of elliptic curves over the fraction field `K` of a discrete valuation ring `R` with residue field `k = IsLocalRing.ResidueField R`, built directly on Mathlib's `WeierstrassCurve`, `VariableChange`, `IsShortNF`, and `IsMinimal`, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. Additive DVR valuation (`dvrOrder`, `intOrder`, `natAddVal`) compatible with `addVal R` and `padicValInt p` on `ℤ_[p]`.
2. Invariant scaling laws `v(Δ') = v(Δ) - 12 v(u)`, `v(c₄') = v(c₄) - 4 v(u)`, `v(c₆') = v(c₆) - 6 v(u)`, `j`-invariance, and `v(j) + v(Δ) = 3 v(c₄)`.
3. Minimal models, Silverman criteria (`v(Δ) < 12`, `v(c₄) < 4`, `v(c₆) < 6`), uniqueness up to unique `VariableChange R`, invariance of `minimalDiscVal`, and functoriality of `reduction`.
4. `ReductionType` (`good`, `multiplicative`, `additive`), `FineReductionType`, smoothness over `ResidueField R`, tangent quadratic separability iff `c₄ ≠ 0`, and split multiplicative reduction iff `IsSquare (-c₆ / c₄)` in `char k ≠ 2`.
5. Potential good and potentially multiplicative reduction (Silverman VII.5.5) over ramified extensions in `char k ≠ 2, 3`.
6. Short Weierstrass normalization and exact minimality `¬ (ϖ ^ 4 ∣ A ∧ ϖ ^ 6 ∣ B)` for `2, 3 ∈ Rˣ`.

**Main definitions**

- `dvrOrder`, `intOrder`, `uOrder`, `natAddVal`, `minimalDiscVal`, `ReductionType`, `FineReductionType`, `reductionType`, `fineReductionType`, `tangentQuadratic`, `IsRamifiedExtension`, `shortWeierstrass`, `quadTwistShort`.

**Main results**

- `dvrOrder_variableChange_Δ`, `dvrOrder_variableChange_c₄`, `dvrOrder_variableChange_c₆`, `dvrOrder_j_add_Δ`, `pow_uniformizer_dvd_iff`, `integralModel_baseChange_R`, `isMinimal_iff_dvrOrder_le`, `isMinimal_of_dvrOrder_Δ_lt_twelve`, `isMinimal_of_dvrOrder_c₄_lt_four`, `isMinimal_of_dvrOrder_c₆_lt_six`, `existsUnique_variableChange_of_isMinimal`, `hasGoodReduction_iff_smooth_of_char_ne_two_three`, `separable_tangentQuadratic_iff_c₄_ne_zero`, `hasSplitMultiplicativeReduction_iff_isSquare`, `dvrOrder_j_nonneg_iff`, `dvrOrder_j_eq_neg_Δ_of_multiplicative`, `exists_good_reduction_of_dvrOrder_j_nonneg`, `exists_multiplicative_reduction_of_dvrOrder_j_neg`, `shortWeierstrass_isMinimal_iff_not_dvd`, `addVal_padicInt_eq_valuation`, `isUnit_intCast_padicInt_iff`.

**Sources**: [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Deligne 1975](https://mathscinet.ams.org/mathscinet-getitem?mr=0387292), *Courbes elliptiques: formulaire d'après J. Tate*


### Nodal Projective Weierstrass Models over General Commutative Rings

`PaperLib.NumberTheory.EllipticCurve.MinimalNeronCurve.NodalWeierstrassModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/MinimalNeronCurve/NodalWeierstrassModel.lean) · 35 public theorems · 27 definitions · 1,483 lines

Over an arbitrary commutative ring `R` (with no characteristic restriction, covering residue characteristics `p = 2` and `p = 3`, and with no DVR or Dedekind base hypothesis), this module develops the scheme-theoretic geometry of a projective Weierstrass model `W.projModel ⟶ Spec R`:

1. **Canonical nodal-shift variable change (`nodalShiftVarChange`, `nodalShiftCurve`)**: Whenever `IsUnit W.c₄`, an explicit translation `(1, r, 0, t) : VariableChange R` transforms `W` into `W'` satisfying the three universal identities over `ℤ` (paired with the universal discriminant relation `c₆_sq_eq_c₄_cube_sub_Δ`): `W'.a₃ = 0`, `W'.a₄ = -36 · c₄⁻² · W.Δ`, and `W'.a₆ = c₄⁻³ · W.c₆ · W.Δ`.
2. **Flatness and syntomicity of arbitrary projective Weierstrass models**: Every projective Weierstrass model `W.projModel` is covered by the two standard affine charts `D₊(Y)` (free of rank `3` over `R[Z]`) and `D₊(Z)` (free of rank `2` over `R[X]`), hence is flat, locally of finite presentation, and syntomic of relative dimension `1` over `Spec R`.
3. **Nodality and exact singular subscheme (`IsUnit W.c₄`)**: When `IsUnit W.c₄`, `D₊(Y)` of `nodalShiftCurve W hc₄` is smooth over `Spec R`, the Jacobian ideal on `D₊(Z)` is globally `(x, y, W.Δ)`, `W.projModelOver` is `AtWorstNodalOfRelativeDimensionOne`, and `(W.projModel.singularLocus R).subscheme` is canonically isomorphic over `Spec R` to `Spec (R ⧸ Ideal.span {W.Δ})`.
4. **Affine chart `D₊(Z)` negation pullback and nodal branch swap**: `chartTwoNegHom W` realizes `W.projModelNeg` on the affine chart `W.chartι 2` (`SpecMap_chartTwoNegHom_chartι`), and on any model with `a₃ = 0` (such as `nodalShiftCurve W hc₄`), swaps the two nodal tangent linear forms `y - α x` and `-(y - β x)` in `W.toProjective.ChartRing 2` (`chartTwoNegHom_exchanges_nodal_branches`).

**Public declarations** (extracted from source; the module docstring lists none)

`nodalShiftR`, `nodalShiftR_def`, `nodalShiftT`, `nodalShiftT_def`, `nodalShiftVarChange`, `nodalShiftVarChange_u`, `nodalShiftVarChange_r`, `nodalShiftVarChange_s`, `nodalShiftVarChange_t`, `nodalShiftCurve`, `nodalShiftCurve_eq_smul`, `nodalShiftCurve_a₁`, `nodalShiftCurve_c₄`, `nodalShiftCurve_c₆`, `nodalShiftCurve_Δ`, `nodalShiftCurve_a₃`, `nodalShiftCurve_a₄`, `nodalShiftCurve_a₆`, `c₆_sq_eq_c₄_cube_sub_Δ`, `nodalShiftCurve_b₂_sq`, `b₂_sq_mul_X_and_Y_mem_jacobian`, `neg_exchanges_nodal_tangent_forms`, `isStandardSyntomicOfRelativeDimension_chartRing_two`, `isStandardSyntomicOfRelativeDimension_chartRing_one`, `opensRange_chartι_one_sup_two`, `comap_fittingIdeal_one_planeQuot`, `weierstrassAffinePoly`, `weierstrassAffinePoly_def`, `pderiv_zero_weierstrassAffinePoly`, `pderiv_one_weierstrassAffinePoly`, `span_nodalShift_jacobian_eq_span_X_Y_Δ`, `smoothOfRelativeDimension_one_chartι_one_nodalShift`, `singularLocusIsoSpecQuotΔ`, `singularLocusIsoSpecQuotΔ_inv_comp`, `isClosedImmersion_singularLocus_projModelOver`, `atWorstNodalOfRelativeDimensionOne_projModelOver_of_isUnit_c₄`, `chartTwoNegHom`, `chartTwoNegHom_chartPoint`, `chartTwoNegHom_chartPoint_zero`, `chartTwoNegHom_chartPoint_one` …

**Sources**: [Deligne & Rapoport 1973](https://mathscinet.ams.org/mathscinet-getitem?mr=0337993), *Les schémas de modules de courbes elliptiques*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Liu & Erné 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Iterated Node Blowup Over Two-Dimensional Regular Bases

`PaperLib.NumberTheory.EllipticCurve.MinimalNeronCurve.SurfaceNodeBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/MinimalNeronCurve/SurfaceNodeBlowup.lean) · 16 public theorems · 5 definitions · 1,448 lines

For a nodal relative curve `X ⟶ Spec B` over a two-dimensional regular base `Spec B` (such as a smooth relative curve over `Spec ℤ[1/L]`) and a finitely generated radical divisor ideal `I_red : Ideal B`, this module develops the canonical iterated blowup engine resolving all thick nodes `u v = u₀ · πⁿ` (`n ≥ 2`) along `V(I_red)` while leaving smooth points and regular thickness-`1` nodes `u v = u₀ · π` untouched:

1. **Ideal-Sheaf Colon & Canonical Non-Regular Node Center**:
- Proves flat base change `(I.map φ).colon (J.map φ) = (I.colon J).map φ` for any finitely generated ideal `J`, and defines `idealSheafColonTop I J₀ hJ₀` commuting with all flat pullbacks;
- Defines `nonRegularNodeCenter B I_red hI X := Sing(X/B) ⊔ I_red·𝒪_X ⊔ (Sing(X/B) : I_red·𝒪_X)`, which commutes with all étale morphisms and flat base changes, equals `⊤` on smooth points and thickness-`1` nodes `u v = u₀ · π`, and equals `NodeAlgebra.originIdeal π (u₀ · πⁿ)` on every thick node `u v = u₀ · πⁿ` (`n ≥ 2`, `π ∈ nonZeroDivisors`).
2. **Étale Source Descent for Syntomic and Nodal Morphisms**:
- Proves `syntomicOfRelativeDimension_of_etale_surjective` and `atWorstNodalOfRelativeDimensionOne_of_etale_surjective` via standard-étale square-zero deformations and the Jacobi–Zariski conormal sequence.
3. **Bounded Node Thickness and Affine Blowup Comparison**:
- Defines `HasBoundedNodeThickness` for étale-local node charts `Spec (NodeAlgebra R' (u * π ^ k))` (`1 ≤ k ≤ n`) and constructs `blowupOfIdealTopIsoProj` identifying the ideal-sheaf blowup of `Spec A` with `Proj (reesAlgebra.grade J)`.

**Public declarations** (extracted from source; the module docstring lists none)

`ideal_colon_map_of_flat`, `idealSheafColonTop`, `idealSheafColonTop_ideal`, `idealSheafColonTop_comap_of_flat`, `isIso_blowupToBase_top`, `nonRegularNodeCenter`, `nonRegularNodeCenter_comap_of_etale_base`, `nonRegularNodeCenter_comap_of_etale`, `nonRegularNodeCenter_comap_of_isPullback`, `support_nonRegularNodeCenter_le_singularLocus`, `support_nonRegularNodeCenter_le_preimage`, `isIso_blowupToBase_nonRegularNodeCenter_restrict`, `nonRegularNodeCenter_nodeAlgebra_eq_top_of_le_one`, `nonRegularNodeCenter_nodeAlgebra_eq_originIdeal`, `syntomicOfRelativeDimension_of_etale_surjective`, `atWorstNodalOfRelativeDimensionOne_of_etale_surjective`, `atWorstNodalOfRelativeDimensionOne_comp_etale_spec`, `HasBoundedNodeThickness`, `blowupOfIdealTopIsoProj`, `blowupOfIdealTopIsoProj_hom_comp`

**Sources**: [Deligne & Rapoport 1973](https://mathscinet.ams.org/mathscinet-getitem?mr=0337993), *Les schémas de modules de courbes elliptiques*; [Liu & Erné 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Coordinate Integrality, Pole Orders, and Non-Integral Torsion Denominators

`PaperLib.NumberTheory.EllipticCurve.TorsionIntegralPoints.Denominator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/TorsionIntegralPoints/Denominator.lean) · 50 public theorems · 5 definitions · 879 lines

Let `W` be a Weierstrass curve with integral coefficients over a base ring `R`. While the Weierstrass equation is monic quadratic in `y` and monic cubic in `x`, `TauCeti` records only the forward coordinate integrality implication `x` integral `⟹` `y` integral and the powerfulness bound `q ∣ den x ⟹ q² ∣ den x`. This module completes the bidirectional integrality, valuation, denominator, and rational `2`-torsion structure theory on integral Weierstrass models:

1. **Bidirectional coordinate integrality**: Over an arbitrary commutative `R`-algebra `A`, a solution `(x, y)` of `(W.baseChange A).toAffine.Equation x y` has `x` integral over `R` if and only if `y` is integral over `R`, with the corresponding `IsLocalization.IsInteger` equivalence whenever `R` is integrally closed in `A`.
2. **Valuation symmetry and discrete `(2e, 3e)` pole orders**: For a field valuation `v` admitting an integral model of `W`, `v x ≤ 1 ↔ v y ≤ 1`; when `v : Valuation F ℤᵐ⁰` is discrete, every non-integral affine solution admits a unique `e > 0` with `v x = exp (2e)` and `v y = exp (3e)`.
3. **Squared and cubed denominators over UFDs and `ℚ`**: Over the fraction field `K` of a UFD `R`, `den x` and `den y` share the exact same prime divisors with `3 v_q(den x) = 2 v_q(den y)`, `(den x)³ ~ᵤ (den y)²`, and `den x ~ᵤ d²`, `den y ~ᵤ d³` for a nonzero `d : R`. Over `ℤ`/`ℚ`, `x.den = d²` and `y.den = d³` for a unique `d = pointRootDen W h > 0`.
4. **Exact structure and uniqueness of non-integral rational torsion points**: On any integral long Weierstrass model `W : WeierstrassCurve ℤ`, a rational torsion point failing integrality must have exact order `2`, `x.den = 4`, `y.den = 8`, `Odd W.a₁`, and an odd integer `u = 4x` solving `u³ + b₂ u² + 8 b₄ u + 16 b₆ = 0`. Consequently, when `Even W.a₁` every nonzero torsion point is integral, and on any integral model there is **at most one** non-integral rational torsion point. The elliptic curve `y² + xy + y = x³ + 2x² - 3x - 1` (`Δ = 3025`) realizes this unique non-integral `2`-torsion point at `(-1/4, -3/8)` alongside two integral `2`-torsion points `(1, -1)` and `(-3, 1)`.

**Main declarations**

- `PaperLib.WeierstrassCurve.isIntegral_x_of_equation_of_isIntegral_y`, `PaperLib.WeierstrassCurve.isIntegral_x_iff_isIntegral_y_of_equation`, `PaperLib.WeierstrassCurve.isInteger_x_of_equation_of_isInteger_y`, `PaperLib.WeierstrassCurve.isInteger_x_iff_isInteger_y_of_equation`: bidirectional coordinate integrality.
- `PaperLib.WeierstrassCurve.Affine.valuation_x_le_one_iff_valuation_y_le_one`, `PaperLib.WeierstrassCurve.Affine.existsUnique_pole_order_of_one_lt_valuation_x`, `PaperLib.WeierstrassCurve.Affine.valuation_le_one_or_existsUnique_pole_order`: valuation symmetry and unique `(2e, 3e)` discrete pole-order dichotomy.
- `PaperLib.WeierstrassCurve.prime_dvd_den_x_iff_dvd_den_y`, `PaperLib.WeierstrassCurve.three_mul_multiplicity_den_x_eq_two_mul_multiplicity_den_y`, `PaperLib.WeierstrassCurve.associated_den_x_cube_den_y_sq`, `PaperLib.WeierstrassCurve.exists_associated_den_sq_and_associated_den_cube`, `PaperLib.WeierstrassCurve.den_x_cube_eq_den_y_sq`, `PaperLib.WeierstrassCurve.existsUnique_pos_den_eq_sq_and_den_eq_cube`, `PaperLib.WeierstrassCurve.pointRootDen`: UFD and rational `(d², d³)` denominator structure.
- `PaperLib.WeierstrassCurve.non_isInteger_torsion_spec`, `PaperLib.WeierstrassCurve.isInteger_of_torsion_of_even_a₁`, `PaperLib.WeierstrassCurve.torsion_mem_integralPoints_of_even_a₁`, `PaperLib.WeierstrassCurve.eq_of_torsion_of_not_isInteger`, `PaperLib.WeierstrassCurve.subsingleton_torsion_diff_integralPoints`: exact characterization and uniqueness of non-integral rational torsion points.
- `PaperLib.WeierstrassCurve.nonIntegralTwoTorsionCurve`, `PaperLib.WeierstrassCurve.nonIntegralTwoTorsionPoint`, `PaperLib.WeierstrassCurve.integralTwoTorsionPoint`, `PaperLib.WeierstrassCurve.secondIntegralTwoTorsionPoint`, `PaperLib.WeierstrassCurve.exists_elliptic_torsion_notMem_integralPoints`: concrete elliptic curve witness exhibiting both non-integral and integral `2`-torsion points.

**Sources**: [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Silverman & Tate 1992](https://doi.org/10.1007/978-1-4757-4252-7), *Rational Points on Elliptic Curves*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Lutz 1937](https://doi.org/10.1515/crll.1937.177.238), *Sur l'équation y 2 = x 3 - Ax - B dans les corps p-adiques.*; [Ayad 1992](https://doi.org/10.1007/bf02567763), *Points S-entiers des courbes elliptiques*; [Ingram 2008](https://doi.org/10.1016/j.jnt.2008.08.001), *Multiples of integral points on elliptic curves*


### Relative Integral Point Sets and Integrality of Point Multiples

`PaperLib.NumberTheory.EllipticCurve.TorsionIntegralPoints.Multiples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/TorsionIntegralPoints/Multiples.lean) · 32 public theorems · 4 definitions · 670 lines

For a Weierstrass curve `W` over a commutative ring `R` and a field `K` equipped with an `R`-algebra structure, this module introduces the relative affine integral point set `integralPointSet W K : Set (W.baseChange K).toAffine.Point` consisting of nonsingular `K`-points whose affine coordinates both belong to the image of `algebraMap R K` (`IsLocalization.IsInteger`). When `R = ℤ` and `K = ℚ` on an elliptic model, `integralPointSet W ℚ` agrees with `TauCeti`'s `W.integralPoints`, while remaining defined over arbitrary commutative base rings and without any ellipticity assumption.

**Main declarations**

- `PaperLib.WeierstrassCurve.integralPointSet`: set of nonsingular `K`-points of `W.baseChange K` with both affine coordinates integral over `R` (`IsLocalization.IsInteger R`).
- `PaperLib.WeierstrassCurve.neg_mem_integralPointSet_iff`: invariance of `integralPointSet W K` under group negation.
- `PaperLib.WeierstrassCurve.pointEquivVariableChange_mem_integralPointSet_iff`, `PaperLib.WeierstrassCurve.bijOn_pointEquivVariableChange_integralPointSet`: invariance and bijectivity under admissible variable changes `C : VariableChange R`.
- `PaperLib.WeierstrassCurve.some_mem_integralPointSet_iff_isInteger_x`: over `R` integrally closed in `K`, integrality of the `x`-coordinate suffices for membership in `integralPointSet W K`.
- `PaperLib.WeierstrassCurve.integralPointSet_rat_eq_integralPoints`: agreement `integralPointSet W ℚ = W.integralPoints` for `W : WeierstrassCurve ℤ` with `(W.baseChange ℚ).IsElliptic`.
- `PaperLib.WeierstrassCurve.exists_mem_integralPointSet_and_exists_notMem_integralPointSet`: concrete separation witness on $y^2 = x^3 + x + 1$ over `ℤ`/`ℚ`.
- `PaperLib.WeierstrassCurve.mem_integralPointSet_of_zsmul_mem`, `PaperLib.WeierstrassCurve.mem_integralPointSet_of_nsmul_mem`, `PaperLib.WeierstrassCurve.zsmul_mem_integralPointSet_of_dvd`, `PaperLib.WeierstrassCurve.nsmul_mem_integralPointSet_of_dvd`, `PaperLib.WeierstrassCurve.zsmul_notMem_integralPointSet_of_notMem`: unconditional division-closure and non-integrality propagation along scalar multiples.
- `PaperLib.WeierstrassCurve.zsmul_mem_integralPointSet_iff_eval_ΨSq_dvd_eval_Φ`, `PaperLib.WeierstrassCurve.zsmul_mem_integralPointSet_iff_sq_evalEval_ψ_dvd_eval_Φ`: Ayad's univariate and bivariate division-polynomial criteria for `n • P ∈ integralPointSet W K`.
- `PaperLib.WeierstrassCurve.two_nsmul_mem_integralPointSet_iff_sq_evalEval_ψ₂_dvd_eval_Ψ₃`, `PaperLib.WeierstrassCurve.sq_evalEval_ψ₂_dvd_four_mul_Δ_of_two_nsmul_mem_integralPointSet`, `PaperLib.WeierstrassCurve.sq_y_dvd_Δ_of_two_nsmul_mem_integralPointSet_of_isCharNeTwoNF`, `PaperLib.WeierstrassCurve.sq_y_dvd_Δ_of_two_nsmul_mem_integralPointSet`, `PaperLib.WeierstrassCurve.sq_y_dvd_Δ_of_two_nsmul_mem_integralPoints`, `PaperLib.WeierstrassCurve.exists_singular_two_nsmul_mem_integralPointSet`, `PaperLib.WeierstrassCurve.exists_two_nsmul_pointOfIntegralSolution_mem_integralPoints`: doubling criterion, discriminant divisibility without any torsion or ellipticity assumption, and active integral-double witnesses on singular $y^2 = x^3$ and elliptic $y^2 = x^3 + 1$.

**Sources**: [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Silverman & Tate 1992](https://doi.org/10.1007/978-1-4757-4252-7), *Rational Points on Elliptic Curves*; [Ingram 2008](https://doi.org/10.1016/j.jnt.2008.08.001), *Multiples of integral points on elliptic curves*; [Ayad 1992](https://doi.org/10.1007/bf02567763), *Points S-entiers des courbes elliptiques*; [Lutz 1937](https://doi.org/10.1515/crll.1937.177.238), *Sur l'équation y 2 = x 3 - Ax - B dans les corps p-adiques.*


### Effective Lutz–Nagell Bounds, Doubly-Integral Points, and Doubling Escape

`PaperLib.NumberTheory.EllipticCurve.TorsionIntegralPoints.TorsionBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/TorsionIntegralPoints/TorsionBound.lean) · 37 public theorems · 1 definitions · 782 lines

For a Weierstrass curve `W` over a commutative ring `R`, an explicit resultant combination in `R[X]` exhibits the discriminant `W.Δ` directly inside the ideal generated by `W.Ψ₂Sq` and `W.Ψ₃`, without any factor of `4`. Consequently, over any integrally closed domain `R` with fraction field `K`, every point `P ∈ integralPointSet W K` whose double `2 • P` also lies in `integralPointSet W K` satisfies the sharp unscaled divisibility `ψ₂(x₀, y₀)² ∣ W.Δ` in `R`, with no torsion hypothesis on `P`.

**Main declarations**

- `PaperLib.WeierstrassCurve.bezout_Δ_Ψ₂Sq_Ψ₃`, `PaperLib.WeierstrassCurve.bezout_eval_Δ_Ψ₂Sq_Ψ₃`, `PaperLib.WeierstrassCurve.dvd_Δ_of_dvd_Ψ₂Sq_of_dvd_Ψ₃`: universal unscaled polynomial and evaluation Bézout identities for `W.Δ` in terms of `W.Ψ₂Sq` and `W.Ψ₃`.
- `PaperLib.WeierstrassCurve.sq_evalEval_psi2_dvd_discr_of_two_nsmul_mem_integralPointSet`, `PaperLib.WeierstrassCurve.sq_evalEval_psi2_dvd_discr_of_two_nsmul_mem_integralPoints`: sharp unscaled doubling discriminant divisibility `ψ₂(x₀, y₀)² ∣ W.Δ`.
- `PaperLib.WeierstrassCurve.lutzNagellXBound`, `PaperLib.WeierstrassCurve.four_mul_abs_x_le_lutzNagellXBound_of_sq_evalEval_ψ₂_le`, `PaperLib.WeierstrassCurve.abs_x_le_lutzNagellXBound_of_sq_evalEval_ψ₂_le`: Lutz–Nagell abscissa bound and archimedean cubic-isolation inequality.
- `PaperLib.WeierstrassCurve.mem_boundedIntegralPoints_lutzNagellXBound_of_two_nsmul_mem`, `PaperLib.WeierstrassCurve.finite_integralPoints_and_two_nsmul_mem`, `PaperLib.WeierstrassCurve.ncard_integralPoints_and_two_nsmul_mem_le`: box containment and finiteness for doubly-integral points.
- `PaperLib.WeierstrassCurve.mem_boundedIntegralPoints_lutzNagellXBound_of_torsion`, `PaperLib.WeierstrassCurve.torsion_subset_insert_zero_boundedIntegralPoints_of_even_a₁`, `PaperLib.WeierstrassCurve.natCard_torsion_le_one_add_card_boundedIntegralPoints_of_even_a₁`, `PaperLib.WeierstrassCurve.natCard_torsion_le_two_add_card_boundedIntegralPoints`: box containment for integral torsion points and unconditional torsion subgroup cardinality bounds.
- `PaperLib.WeierstrassCurve.two_pow_succ_nsmul_notMem_integralPoints_of_not_isOfFinAddOrder`, `PaperLib.WeierstrassCurve.tfae_isOfFinAddOrder_two_pow_integralPoints`, `PaperLib.WeierstrassCurve.isOfFinAddOrder_iff_forall_two_pow_succ_eq_zero_or_mem_integralPoints`, and in `PaperLib.WeierstrassCurve`: `isOfFinAddOrder_iff_exists_le_two_pow_succ_eq_zero_or_mem_integralPoints`, `isOfFinAddOrder_iff_forall_two_pow_eq_zero_or_mem_integralPoints_of_even_a₁`, `isOfFinAddOrder_iff_forall_two_pow_eq_zero_or_mem_integralPoints`: quantitative doubling escape and dynamical characterizations of rational torsion.
- `PaperLib.WeierstrassCurve.odd_addOrderOf_torsion_spec`: odd-order torsion rigidity (`P ∈ integralPoints`, `ψ₂(x₀, y₀)² ∣ W.Δ`, and `4 * |x₀| ≤ lutzNagellXBound W`).
- `PaperLib.WeierstrassCurve.curve37a1Point_mem_integralPoints`, `PaperLib.WeierstrassCurve.two_nsmul_curve37a1Point_mem_integralPoints`, `PaperLib.WeierstrassCurve.four_nsmul_curve37a1Point_mem_integralPoints`, `PaperLib.WeierstrassCurve.eight_nsmul_curve37a1Point_notMem_integralPoints`, `PaperLib.WeierstrassCurve.two_pow_nsmul_curve37a1Point_notMem_integralPoints`, `PaperLib.WeierstrassCurve.curve37a1_doubling_escape_spec`: explicit doubling-escape witness on `37a1`.

**Sources**: [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Silverman & Tate 1992](https://doi.org/10.1007/978-1-4757-4252-7), *Rational Points on Elliptic Curves*; [Lutz 1937](https://doi.org/10.1515/crll.1937.177.238), *Sur l'équation y 2 = x 3 - Ax - B dans les corps p-adiques.*; [Ingram 2008](https://doi.org/10.1016/j.jnt.2008.08.001), *Multiples of integral points on elliptic curves*; [Ayad 1992](https://doi.org/10.1007/bf02567763), *Points S-entiers des courbes elliptiques*


### Elliptic Curve Division Polynomials, Weil Pairing, Hasse Bound, and Supersingularity

`PaperLib.NumberTheory.EllipticCurve.WeilPairingHasseSupersing.WeilPairingHasse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/WeilPairingHasseSupersing/WeilPairingHasse.lean) · 52 public theorems · 4 definitions · 1,390 lines

This module develops foundational arithmetic properties of elliptic curves over arbitrary fields and finite fields under standard Lean axioms, building on `WeierstrassCurve`, `TauCeti.Isogeny`, and `FormalGroup.verschiebungHom`:

1. **Division polynomials, torsion structure, and the Weil pairing**: separability and degree of division polynomials (`WeierstrassCurve.preΨ`, `WeierstrassCurve.ΨSq`), torsion cardinality `m ^ 2` and group structure `(ZMod m) × (ZMod m)`, the `G_K`-equivariant induced morphism `torsionCoeffMap`, and the full alternating, skew-symmetric, bilinear, nondegenerate, Galois-equivariant Weil pairing package for both `WeierstrassCurve.torsionCoeffWeilPairing` (over `SeparableClosure K`) and `TauCeti.Isogeny.weilPairing` / `TauCeti.Isogeny.rationalWeilPairing` (over arbitrary and Galois extensions `L / K`), together with dual-isogeny adjointness, degree scaling, and endomorphism determinants on `E[m]`.
2. **Cauchy–Schwarz on `Hom`, the Hasse bound, and Frobenius eigenvalues**: positive-definiteness, polar expansion, and Cauchy–Schwarz inequalities for the degree quadratic form `TauCeti.Isogeny.Hom.degreeForm`, applied to `-π + id` and the Frobenius quadratic form `q r² - a_q r s + s² ≥ 0` to establish Hasse's bound `|q + 1 - #E(𝔽_q)| ≤ 2√q`, together with the complex Frobenius eigenvalues `hasseWeilAlpha W, hasseWeilBeta W : ℂ` of absolute value `√q`, factorization of the Weil zeta-function numerator, the power-trace formula `frobeniusPowTrace r = α ^ r + β ^ r`, and the point-count formula over all finite extensions `E / F`.
3. **Formal-group Verschiebung, Hasse invariant, and supersingularity**: formal power series `X ^ p` of relative Frobenius, identification of the formal-group homomorphism of `TauCeti.Isogeny.verschiebungIsogeny` with `FormalGroup.verschiebungHom`, equality between `[X¹] V.formalSeries` and `W.formalGroup.hasseInvariant p`, Hasse-invariant and formal-group characterizations of supersingularity and ordinariness over arbitrary characteristic-`p` fields, the characteristic-`p` torsion bound `< p ^ 2`, and the four-way finite-field supersingularity equivalence (`List.TFAE`).

**Main definitions**

- `PaperLib.NumberTheory.EllipticCurve.torsionCoeffMap`: restriction of `f : Hom W₁.toAffine W₂.toAffine` to a `G_K`-equivariant homomorphism `W₁.TorsionCoeff m →+[AbsoluteGaloisGroup K] W₂.TorsionCoeff m`.
- `PaperLib.NumberTheory.EllipticCurve.frobeniusQuadraticForm`: the integer quadratic form `q * r ^ 2 - a_q * (r * s) + s ^ 2` attached to `W` over a finite field `F`.
- `PaperLib.NumberTheory.EllipticCurve.hasseWeilAlpha`, `PaperLib.NumberTheory.EllipticCurve.hasseWeilBeta`: the complex Frobenius eigenvalues of an elliptic curve `W` over a finite field `F`.

**Main results**

- `PaperLib.NumberTheory.EllipticCurve.preΨ_separable_and_natDegree`, `PaperLib.NumberTheory.EllipticCurve.eval_ΨSq_eq_zero_iff_torsion`, `PaperLib.NumberTheory.EllipticCurve.eval_preΨ_eq_zero_iff_torsion_of_odd`, `PaperLib.NumberTheory.EllipticCurve.torsionBy_natCard_eq_sq`, `PaperLib.NumberTheory.EllipticCurve.torsionBy_nonempty_addEquiv_prod`, `PaperLib.NumberTheory.EllipticCurve.nonempty_torsionCoeff_addEquiv_prod`, `PaperLib.NumberTheory.EllipticCurve.torsionCoeff_natCard_and_addEquiv_prod`.
- `PaperLib.NumberTheory.EllipticCurve.torsionCoeffWeilPairing_nondegenerate_right`, `PaperLib.NumberTheory.EllipticCurve.torsionCoeffWeilPairing_eq_dual`, `PaperLib.NumberTheory.EllipticCurve.torsionCoeffWeilPairing_degree_nsmul`, `PaperLib.NumberTheory.EllipticCurve.rationalWeilPairing_torsionGaloisAction`, `PaperLib.NumberTheory.EllipticCurve.rationalWeilPairing_alternatingBilinear_galoisEquiv`, `PaperLib.NumberTheory.EllipticCurve.weilPairing_eq_dual_and_det_degree`, `PaperLib.NumberTheory.EllipticCurve.weilPairing_alternatingBilinear_galoisEquiv`.
- `PaperLib.NumberTheory.EllipticCurve.degree_zsmul_add_zsmul`, `PaperLib.NumberTheory.EllipticCurve.polar_degree_sq_le_four_mul`, `PaperLib.NumberTheory.EllipticCurve.abs_polar_degree_le_two_mul_sqrt`, `PaperLib.NumberTheory.EllipticCurve.frobeniusQuadraticForm_eq_degree`, `PaperLib.NumberTheory.EllipticCurve.frobeniusQuadraticForm_nonneg`, `PaperLib.NumberTheory.EllipticCurve.abs_sub_pointCount_le_two_mul_sqrt`, `PaperLib.NumberTheory.EllipticCurve.abs_frobeniusTrace_le_two_mul_sqrt`, `PaperLib.NumberTheory.EllipticCurve.abs_card_point_sub_le_two_mul_sqrt`.
- `PaperLib.NumberTheory.EllipticCurve.hasseWeilAlpha_add_hasseWeilBeta`, `PaperLib.NumberTheory.EllipticCurve.hasseWeilAlpha_mul_hasseWeilBeta`, `PaperLib.NumberTheory.EllipticCurve.hasseWeilAlpha_sq_sub`, `PaperLib.NumberTheory.EllipticCurve.hasseWeilBeta_sq_sub`, `PaperLib.NumberTheory.EllipticCurve.norm_hasseWeilAlpha`, `PaperLib.NumberTheory.EllipticCurve.norm_hasseWeilBeta`, `PaperLib.NumberTheory.EllipticCurve.hasseWeil_zetaNumerator_factor`, `PaperLib.NumberTheory.EllipticCurve.zetaFunction_map_complex_mul_denom`, `PaperLib.NumberTheory.EllipticCurve.frobeniusPowTrace_eq_hasseWeil_pow_add`, `PaperLib.NumberTheory.EllipticCurve.pointCount_baseChange_eq_hasseWeil`, `PaperLib.NumberTheory.EllipticCurve.hasseBound_frobeniusQuadraticDegree_twoSqrtQ`.
- `PaperLib.NumberTheory.EllipticCurve.formalSeries_relativeFrobeniusIsogeny`, `PaperLib.NumberTheory.EllipticCurve.formalGroupHom_verschiebungIsogeny`, `PaperLib.NumberTheory.EllipticCurve.formalSeries_verschiebungIsogeny`, `PaperLib.NumberTheory.EllipticCurve.coeff_one_formalSeries_verschiebungIsogeny`, `PaperLib.NumberTheory.EllipticCurve.isSupersingular_iff_hasseInvariant_eq_zero`, `PaperLib.NumberTheory.EllipticCurve.isOrdinary_iff_formalGroup_isOrdinary`, `PaperLib.NumberTheory.EllipticCurve.natCard_torsionBy_le_and_lt_sq`, `PaperLib.NumberTheory.EllipticCurve.natCard_torsionBy_lt_sq`, `PaperLib.NumberTheory.EllipticCurve.isSupersingular_iff_traceDivByP_pTorsionZero`, `PaperLib.NumberTheory.EllipticCurve.isSupersingular_tfae`.

**Literature-linked results**

- *theorem, close match* — Division polynomial separability and roots, Z/mZ x Z/mZ torsion structure, alternating Galois-equivariant Weil pairing and dual-isogeny adjointness, Cauchy-Schwarz on Hom, Hasse trace bound, and zeta-function factorization. (42 declarations; Silverman 2009; Hasse 1936)
- *theorem, close match* — Relative Frobenius and Verschiebung formal series, Hasse invariant characterization of supersingularity and ordinariness, characteristic-p torsion bound &lt; p^2, and finite-field supersingularity equivalences. (10 declarations; Silverman 2009; Deuring 1941)

**Sources**: [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Washington 2008](https://openalex.org/W2501315966), *Elliptic Curves: Number Theory and Cryptography, Second Edition*; [Hasse 1936](https://doi.org/10.1515/crll.1936.175.193), *Zur Theorie der abstrakten elliptischen Funktionenkörper III. Die Struktur des Meromorphismenrings. Die Riemannsche Vermutung.*; [Deuring 1941](https://doi.org/10.1007/bf02940746), *Die Typen der Multiplikatorenringe elliptischer Funktionenkörper*


