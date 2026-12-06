# Division Ring

Area `PaperLib.Algebra.DivisionRing` of DeepMind's PaperLib: 15 modules, 532 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArtinSchreierHua` | 23 | Characteristic-Two Hua Unit Identity, Artin--Schreier Hua Polynomials, and Higher-Weight Vanishing |
| `BooleanPolarization` | 34 | Bounded-Degree Boolean Polynomials and Characteristic-Two Polarization |
| `CartanBrauerHua` | 31 | Degree-Zero Inversion Vanishing, Cartan--Brauer--Hua, and Characteristic-Zero Inversion Identities |
| `CentralizerDensity` | 27 | Centralizer Endomorphisms, Cyclic Vectors, and Jacobson Density on Division Rings |
| `CharNeTwo` | 37 | Odd-Characteristic and Non-Characteristic-Two Inversion Identities on Division Rings |
| `CharTwo` | 45 | Characteristic-Two Inversion Identities on Division Rings |
| `CyclicQuaternion` | 38 | The Characteristic-Two Cyclic Quaternion Division Algebra |
| `FrobeniusReal` | 15 | Frobenius's Theorem on Real Division Algebras and Rigidity of Positive Involutions |
| `GerstenhaberYang` | 15 | The Gerstenhaber–Yang Theorem, Niven–Jacobson Squares, and Matrix Square Factorizations |
| `HuaIdentity` | 83 | Hua's Identity, Inversion-Preserving Additive Maps, and Vukman's Theorem |
| `KaplanskyCentralPower` | 57 | Infinitude, Finite Exponent, and Kaplansky's Central-Power Theorem for Division Rings |
| `KrylovElimination` | 21 | Endomorphism Commutator Walks, Jacobson Density Lifting, and Krylov Matrix-Unit Elimination |
| `LocallyBoundedDegree` | 17 | Algebras of Locally Bounded Degree, Amitsur's Theorem, and Simple-Extension Trace |
| `PowerAdditivity` | 51 | Pointwise Torsion, Power-Map Additivity, and Frobenius Combinations on Division Rings |
| `RightAlgClosed` | 38 | Radicable and Right Algebraically Closed Division Rings |

### Characteristic-Two Hua Unit Identity, Artin--Schreier Hua Polynomials, and Higher-Weight Vanishing

`PaperLib.Algebra.DivisionRing.ArtinSchreierHua` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/ArtinSchreierHua.lean) · 23 public theorems · 3 definitions · 422 lines

This module develops the characteristic-$2$ Hua unit identity, the Artin--Schreier Hua compatibility expression $\Delta_n(y) = \Phi_n(y^2 + y) + \Phi_n(y) + \Phi_n(y)^2$ and its universal lift in $\mathbb{F}_2[X]$, the binary-weight trichotomy for positive exponents, and inversion vanishing for exponents of binary weight $\ge 3$ on noncommutative division rings of characteristic $2$.

**Main declarations**

- `DivisionRing.add_pow_two_pow`, `DivisionRing.huaPhi_mul_apply_one_eq_zero_of_charP_two`, `DivisionRing.add_apply_one_eq_zero_of_charP_two`
- `DivisionRing.huaDelta`, `DivisionRing.huaPhiPoly`, `DivisionRing.huaDeltaPoly`
- `DivisionRing.huaDelta_mul_apply_eq_zero_of_commute`, `DivisionRing.eval₂_huaDeltaPoly`, `DivisionRing.huaDeltaPoly_ne_zero_of_odd_weight_ge_three`, `DivisionRing.eq_zero_of_charP_two_of_odd_ge_three_of_apply_eq_pow_mul_self_inv`
- `DivisionRing.eq_two_pow_or_add_two_pow_or_exists_odd_ge_three`, `DivisionRing.huaDeltaPoly_seven_ne_zero`

**Sources**: [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*; [Hua 1949](https://doi.org/10.1073/pnas.35.7.386), *On the Automorphisms of a Sfield*; [Hua 1949](https://doi.org/10.1073/pnas.35.9.533), *Some Properties of a Sfield*; [Catalano 2018](https://doi.org/10.1080/00927872.2017.1412457), *On a certain functional identity involving inverses*


### Bounded-Degree Boolean Polynomials and Characteristic-Two Polarization

`PaperLib.Algebra.DivisionRing.BooleanPolarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/BooleanPolarization.lean) · 34 public theorems · 2 definitions · 776 lines

This module develops bounded-degree boolean polynomials on finite subset cubes and characteristic-$2$ multilinear boolean-cube polarization for associative semirings:

1. **Bounded-degree boolean polynomials** (`PaperLib.Algebra.BooleanPolarization.IsBoolPolyDegLe`): maps $F : \mathcal{P}(\mathrm{Fin}\, d) \to A$ into an additive commutative monoid $A$ expressible as subset-monomial sums $\sum_{I \subseteq U} c_I$ supported on $|I| \le k$, closed under pointwise congruence, degree monotonicity, addition, constants, subset-linear sums, additive monoid homomorphisms, semiring multiplication, powers, and binomial-tail decomposition.
2. **Characteristic-$2$ boolean-cube vanishing and word polarization**: vanishing of $\sum_{U \subseteq \mathrm{Fin}\, d} F(U)$ in characteristic $2$ whenever $k < d$ (`PaperLib.Algebra.BooleanPolarization.IsBoolPolyDegLe.sum_eq_zero`), together with ordered monoid word products `PaperLib.Algebra.BooleanPolarization.finWord` and symmetric polarization $\sum_{U \subseteq \mathrm{Fin}\, m} \prod_{i < m} (\sum_{r \in U} a_{i, r}) = \sum_{\sigma \in S_m} a_{0, \sigma(0)} \cdots a_{m-1, \sigma(m-1)}$ (`PaperLib.Algebra.BooleanPolarization.sum_bool_cube_finWord_eq_sum_perm`).
3. **Characteristic-$2$ power and anticommutator polarization**: general boolean-cube vanishing of $\sum_{U \subseteq \mathrm{Fin}\, m} \sum_{V \subseteq \mathrm{Fin}\, r} (u_U + x_V)^{2^i} \varphi(u_U + x_V)$ under boolean degree bounds ($2 \le m$, $2^{i-1} + 1 < m$ for $i \ge 1$, $1 \le r$ for $i = 0$), reduction of $(u_U + x_V)^{2 d} \varphi(u_U + x_V)$ to the polarized anticommutator sum over $S_{d+1} \times S_d$ (`PaperLib.Algebra.BooleanPolarization.sum_bool_cube_pow_two_mul_eq_sum_perm`), and vanishing for arbitrary lower-exponent $2$-power sums $\varphi(z^2) = \bigl(\sum_{i \in S} z^{2^i} + z^{2 d}\bigr) \varphi(z)$ (`PaperLib.Algebra.BooleanPolarization.sum_perm_derivation_eq_zero_of_apply_sq_eq_sum`).
4. **Two-term Frobenius-sum specialization**: specialization to $\varphi(z^2) = (z^{2^i} + z^{2^k}) \varphi(z)$ at $d = 2^{k - 1}$ (`PaperLib.Algebra.BooleanPolarization.sum_perm_derivation_eq_zero_of_apply_sq`).
5. **Concrete witnesses on $\mathbb{F}_2$**: positive and sharpness witnesses for `PaperLib.Algebra.BooleanPolarization.IsBoolPolyDegLe` and `PaperLib.Algebra.BooleanPolarization.IsBoolPolyDegLe.sum_eq_zero` on `ZMod 2`.

**Main declarations**

- `PaperLib.Algebra.BooleanPolarization.IsBoolPolyDegLe`, `PaperLib.Algebra.BooleanPolarization.IsBoolPolyDegLe.sum_eq_zero`
- `PaperLib.Algebra.BooleanPolarization.finWord`, `PaperLib.Algebra.BooleanPolarization.sum_bool_cube_finWord_eq_sum_perm`
- `PaperLib.Algebra.BooleanPolarization.sum_bool_cube_pow_two_pow_mul_eq_zero`, `PaperLib.Algebra.BooleanPolarization.sum_bool_cube_pow_two_mul_eq_sum_perm`, `PaperLib.Algebra.BooleanPolarization.sum_perm_derivation_eq_zero_of_apply_sq_eq_sum`
- `PaperLib.Algebra.BooleanPolarization.sum_perm_derivation_eq_zero_of_apply_sq`
- `PaperLib.Algebra.BooleanPolarization.isBoolPolyDegLe_one_sum_zmod_two`, `PaperLib.Algebra.BooleanPolarization.not_isBoolPolyDegLe_one_indicator_univ_zmod_two`

**Sources**: [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Brešar 1993](https://doi.org/10.1006/jabr.1993.1080), *Centralizing Mappings and Derivations in Prime Rings*; [Catalano 2018](https://doi.org/10.1080/00927872.2017.1412457), *On a certain functional identity involving inverses*


### Degree-Zero Inversion Vanishing, Cartan--Brauer--Hua, and Characteristic-Zero Inversion Identities

`PaperLib.Algebra.DivisionRing.CartanBrauerHua` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/CartanBrauerHua.lean) · 31 public theorems · 3 definitions · 440 lines

Flags: 1 formalization caveat

This module establishes degree-zero inversion vanishing in arbitrary characteristic, the Cartan--Brauer--Hua dichotomy and conjugation-invariant skew-kernel subfields, characteristic-zero degree-$n$ ($n \ne 2$) inversion vanishing, and non-torsion polynomial vanishing tools on division rings:

1. **Degree-zero inversion vanishing**: on any infinite (in particular, noncommutative) division ring $D$, additive maps $f, g : D \to+ M$ into an abelian group satisfying $f(x) = g(x^{-1})$ ($x \ne 0$) vanish identically.
2. **Cartan--Brauer--Hua theorem and skew-kernel subfields**: every conjugation-invariant subfield of $D$ is either central or equal to $\top$, every $2$-divisible inversion- and conjugation-closed additive subgroup containing $1$ forms a subfield, and any nonzero skew degree-$n$ additive map $h(x) + x^n h(x^{-1}) = 0$ ($2 \ne 0$) has central conjugation-invariant kernel subfield.
3. **Characteristic-zero degree-$n$ vanishing and non-torsion polynomials**: vanishing of $f(x) = x^n g(x^{-1})$ ($n \ne 2$) on any characteristic-$0$ division ring, together with central-value polynomial vanishing along powers of a non-torsion element over a finite center and degree-zero sharpness witnesses on `Quaternion ℝ` and `ZMod 3`.

**Main declarations**

- `DivisionRing.eq_zero_of_infinite_of_apply_eq_inv_left`, `DivisionRing.eq_zero_of_apply_eq_inv_left`, `DivisionRing.eq_zero_of_apply_eq_inv_right`
- `DivisionRing.subfield_le_center_or_eq_top_of_conj_mem`, `DivisionRing.subfieldOfInvAndConjMem`, `DivisionRing.skewConjAddHom`, `DivisionRing.skewInvKernelSubfield`, `DivisionRing.skewInvKernelSubfield_le_center_of_ne_zero`
- `DivisionRing.eq_zero_of_charZero_of_apply_eq_pow_mul_inv_left`, `DivisionRing.eq_zero_of_charZero_of_apply_eq_pow_mul_inv_right`
- `DivisionRing.eq_zero_of_sum_mul_pow_eq_zero_of_forall_pow_ne_one`, `DivisionRing.eq_zero_of_sum_mul_pow_mem_center_of_forall_pow_ne_one`
- `DivisionRing.quaternion_eq_zero_of_apply_eq_inv_left`, `DivisionRing.zmod_three_apply_eq_self_inv`, `DivisionRing.zmod_three_id_ne_zero`

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Brauer 1949](https://doi.org/10.1090/s0002-9904-1949-09264-9), *On a theorem of H. Cartan*; [Hua 1949](https://doi.org/10.1073/pnas.35.9.533), *Some Properties of a Sfield*; [Hua 1949](https://doi.org/10.1073/pnas.35.7.386), *On the Automorphisms of a Sfield*


### Centralizer Endomorphisms, Cyclic Vectors, and Jacobson Density on Division Rings

`PaperLib.Algebra.DivisionRing.CentralizerDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/CentralizerDensity.lean) · 27 public theorems · 4 definitions · 723 lines

This module develops characteristic-free operator-algebraic and polynomial-annihilator tools over centralizer subfields of division rings:

1. **Centralizer endomorphisms and Martindale's lemma**: left-multiplication and opposite right-multiplication ring homomorphisms over $E = C_D(\{t\})$, Martindale's lemma showing that $\sum_{j < n} t^j x b_j = 0$ and $\sum_{j < n} b_j x t^j = 0$ ($\forall x \in D$) force $b_j = 0$ for non-torsion $t$ over a finite center, and non-algebraicity of right multiplication by $t$ over $E$.
2. **Cyclic vectors for non-algebraic endomorphisms**: linear map extension from linearly independent families over a field, polynomial annihilator ideals in $K[X]$, and length-$N$ linearly independent Krylov orbits $v_0, f(v_0), \dots, f^{N-1}(v_0)$ when $P(f) \ne 0$ for all nonzero $P \in K[X]$.
3. **Jacobson density for centralizer bimultiplications**: simplicity over the subring of $\mathrm{End}_E(D)$ generated by left multiplications from $E$ and right multiplications from $D^{\mathrm{op}}$, yielding finite-set agreement of arbitrary $E$-endomorphisms with finite sums $\sum_i L_{c_i} R_{\mathrm{op}(d_i)}$.
4. **Characteristic-$2$ Krylov witness**: length-$N$ $\mathbb{F}_2$-linearly independent Krylov orbits for multiplication by $X$ on $\mathbb{F}_2[X]$.

**Main declarations**

- `DivisionRing.centralizerRightMul`, `DivisionRing.centralizerLeftMul`, `DivisionRing.centralizerBiMulSubring`
- `DivisionRing.eq_zero_of_sum_pow_mul_mul_eq_zero`, `DivisionRing.eq_zero_of_sum_mul_mul_pow_eq_zero`, `DivisionRing.aeval_centralizerRightMul_ne_zero`
- `DivisionRing.exists_end_apply_eq_of_linearIndependent`, `DivisionRing.endAnnihilator`, `DivisionRing.exists_linearIndependent_pow_apply_of_aeval_ne_zero`
- `DivisionRing.isSimpleModule_centralizerBiMulSubring`, `DivisionRing.exists_sum_leftMul_mul_rightMul_eq_on_finset`
- `DivisionRing.exists_linearIndependent_pow_mul_X_zmod_two`

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Martindale 1969](https://doi.org/10.1016/0021-8693(69)90029-5), *Prime rings satisfying a generalized polynomial identity*


### Odd-Characteristic and Non-Characteristic-Two Inversion Identities on Division Rings

`PaperLib.Algebra.DivisionRing.CharNeTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/CharNeTwo.lean) · 37 public theorems · 2 definitions · 1,013 lines

This module classifies additive maps $f, g : D \to+ D$ satisfying $f(x) = x^n g(x^{-1})$ ($x \ne 0$) on noncommutative division rings $D$ with $(2 : D) \ne 0$, eliminating non-Frobenius even exponents via shifted Hua binomials, symmetric and equal-exponent Frobenius sums via Frobenius additivity and $p$-th power centrality, and skew sums $n = p^i + p^k$ ($i < k$) via a twisted Brešar dichotomy.

**Main declarations**

- `DivisionRing.eq_zero_of_not_pow_add_pow_of_apply_eq_pow_mul_self_inv_of_two_ne_zero`, `DivisionRing.eq_zero_of_pow_char_pow_add_lt_of_add_pow_mul_inv_of_two_ne_zero`, `DivisionRing.commutator_pow_eq_zero_of_add_pow_eq`, `DivisionRing.ringHomOfSelfMulAndCenter`, `DivisionRing.exists_commute_self_mul_of_mul_apply_eq_apply_mul`
- `DivisionRing.eq_zero_of_two_ne_zero_of_add_pow_mul_inv`, `DivisionRing.eq_zero_of_two_ne_zero_of_apply_eq_pow_mul_self_inv`, `DivisionRing.apply_eq_mul_apply_one_of_two_ne_zero_of_apply_eq_pow_mul_self_inv`, `DivisionRing.eq_of_two_ne_zero_of_apply_eq_pow_mul_inv`, `DivisionRing.ratFuncZModThreeSkewAddHom`, `DivisionRing.ratFuncZModThreeSkewAddHom_ne_zero`

**Sources**: [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Catalano 2018](https://doi.org/10.1080/00927872.2017.1412457), *On a certain functional identity involving inverses*; [Brešar 1993](https://doi.org/10.1006/jabr.1993.1080), *Centralizing Mappings and Derivations in Prime Rings*; [Brešar & Vukman 1989](https://doi.org/10.1007/bf01840003), *On some additive mappings in rings with involution*; [Hua 1949](https://doi.org/10.1073/pnas.35.7.386), *On the Automorphisms of a Sfield*


### Characteristic-Two Inversion Identities on Division Rings

`PaperLib.Algebra.DivisionRing.CharTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/CharTwo.lean) · 45 public theorems · 2 definitions · 706 lines

This module completes the classification of additive maps $f, g : D \to+ D$ satisfying $f(x) = x^n g(x^{-1})$ ($x \ne 0$) on noncommutative division rings $D$ of characteristic $2$, together with characteristic-$2$ sharpness and power-additivity witnesses:

1. **Pure powers of $2$ ($n = 2^k$)**: vanishing of $\Phi_{2^k}(y)$, central $2^k$-th powers away from $\ker w$ when $w(1) = 0$, unital-kernel vanishing over finite and infinite centers (`DivisionRing.eq_zero_of_charP_two_of_two_pow_mul_self_inv_of_apply_one_eq_zero`), degree-$2$ characterization $f(x) = x f(1)$ (`DivisionRing.apply_eq_mul_apply_one_of_charP_two_of_apply_eq_sq_mul_self_inv`), degree-$1$ vanishing, and higher $2$-power vanishing ($k \ge 2$).
2. **Two-term Frobenius sums ($n = 2^i + 2^k$, $i < k$)**: $\Phi_{2^i + 2^k}(y) = y^{2^i} + y^{2^k}$, vanishing at $1$, and vanishing over infinite and finite centers (`DivisionRing.eq_zero_of_charP_two_of_two_pow_add_of_apply_eq_pow_mul_self_inv`).
3. **Complete characteristic-$2$ classification and witnesses**: $f = g$, $f = g = 0$ ($n \ne 2$), and $f(x) = g(x) = x f(1)$ ($\forall n$), with sharpness and power-additivity witnesses on `CharTwoNoncommDivRing` and `RatFunc (ZMod 2)`.

**Main declarations**

- `DivisionRing.eq_zero_of_charP_two_of_two_pow_mul_self_inv_of_apply_one_eq_zero`, `DivisionRing.apply_eq_mul_apply_one_of_charP_two_of_apply_eq_sq_mul_self_inv`, `DivisionRing.eq_zero_of_charP_two_of_apply_eq_mul_self_inv`, `DivisionRing.eq_zero_of_charP_two_of_two_le_of_apply_eq_two_pow_mul_self_inv`
- `DivisionRing.eq_zero_of_charP_two_of_two_pow_add_of_infinite_center`, `DivisionRing.eq_zero_of_charP_two_of_two_pow_add_of_finite_center`, `DivisionRing.eq_zero_of_charP_two_of_two_pow_add_of_apply_eq_pow_mul_self_inv`
- `DivisionRing.eq_zero_of_charP_two_of_apply_eq_pow_mul_self_inv`, `DivisionRing.apply_eq_mul_apply_one_of_charP_two_of_apply_eq_pow_mul_self_inv`, `DivisionRing.eq_of_charP_two_of_apply_eq_pow_mul_inv`, `DivisionRing.eq_zero_of_charP_two_of_apply_eq_pow_mul_inv_left`, `DivisionRing.apply_eq_mul_apply_one_of_charP_two_of_apply_eq_pow_mul_inv_left`
- `DivisionRing.charTwoNoncommDivRing_eq_zero_of_apply_eq_pow_mul_inv_of_ne_two`, `DivisionRing.ratFuncZModTwoFrobSumAddHom`, `DivisionRing.ratFuncZModTwoPowFourAddHom`, `DivisionRing.exists_commute_forall_pow_ne_one_charTwoNoncommDivRing`

**Sources**: [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*; [Catalano 2018](https://doi.org/10.1080/00927872.2017.1412457), *On a certain functional identity involving inverses*; [Hua 1949](https://doi.org/10.1073/pnas.35.7.386), *On the Automorphisms of a Sfield*


### The Characteristic-Two Cyclic Quaternion Division Algebra

`PaperLib.Algebra.DivisionRing.CyclicQuaternion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/CyclicQuaternion.lean) · 38 public theorems · 8 definitions · 503 lines

This module constructs the noncommutative characteristic-$2$ cyclic quaternion division algebra $Q_2 = (\mathbb{F}_4(X)/\mathbb{F}_2(X), \sigma, X)$ inside $M_2(\mathbb{F}_4(X))$ and establishes its structural and centralizer witness properties:

1. **Coefficient field $\mathbb{F}_4$ and rational-function Frobenius involution**: irreducibility of $T^2 + T + 1 \in \mathbb{F}_2[T]$ (`CharTwoNoncommDivRing.irredPoly`), characteristic $2$ and involutive Frobenius endomorphism on $\mathbb{F}_4 = \mathbb{F}_2[T]/(T^2 + T + 1)$, and the degree-preserving coefficientwise Frobenius involution `CharTwoNoncommDivRing.ratFuncConj` on $\mathbb{F}_4(X)$ fixing $X$.
2. **Cyclic quaternion matrix subring and division ring structure**: $2 \times 2$ cyclic matrices `CharTwoNoncommDivRing.mkMatrix`, the matrix subring `CharTwoNoncommDivRing.matrixSubring`, reduced-norm parity nonvanishing (`CharTwoNoncommDivRing.norm_ne_zero`), and the carrier `CharTwoNoncommDivRing` with its canonical `DivisionRing` and `CharP _ 2` instances and injective matrix embedding `CharTwoNoncommDivRing.toMatrix`.
3. **Noncommutativity, Kaplansky, and centralizer-density witnesses**: the non-central diagonal generator `CharTwoNoncommDivRing.diagRoot`, the off-diagonal basis element `CharTwoNoncommDivRing.offDiag`, commutativity of the singleton centralizer subfield `Subfield.setCentralizer {diagRoot}` (`CharTwoNoncommDivRing.instIsMulCommutativeCentralizerDiagRoot`), and noncommutativity, infinitude, non-central $k$-th powers, and non-torsion powers on `CharTwoNoncommDivRing`.

**Main declarations**

- `CharTwoNoncommDivRing.irredPoly`, `CharTwoNoncommDivRing.ratFuncConj`: irreducible quadratic polynomial over `ZMod 2` and coefficientwise Frobenius involution on $\mathbb{F}_4(X)$.
- `CharTwoNoncommDivRing.mkMatrix`, `CharTwoNoncommDivRing.matrixSubring`, `CharTwoNoncommDivRing`, `CharTwoNoncommDivRing.instDivisionRing`, `CharTwoNoncommDivRing.toMatrix`, `CharTwoNoncommDivRing.instCharPTwo`: cyclic quaternion division ring of characteristic $2$ and its embedding into $M_2(\mathbb{F}_4(X))$.
- `CharTwoNoncommDivRing.diagRoot`, `CharTwoNoncommDivRing.offDiag`, `CharTwoNoncommDivRing.diagRoot_not_mem_center`, `CharTwoNoncommDivRing.instIsMulCommutativeCentralizerDiagRoot`: diagonal and off-diagonal generators and commutativity of the centralizer subfield of `diagRoot`.
- `CharTwoNoncommDivRing.not_isMulCommutative`, `CharTwoNoncommDivRing.infinite`, `CharTwoNoncommDivRing.not_forall_pow_mem_center`, `CharTwoNoncommDivRing.exists_ne_zero_pow_ne_one`: characteristic-$2$ noncommutativity, infinitude, central-power, and finite-exponent witnesses.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*


### Frobenius's Theorem on Real Division Algebras and Rigidity of Positive Involutions

`PaperLib.Algebra.DivisionRing.FrobeniusReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/FrobeniusReal.lean) · 15 public theorems · 3 definitions · 966 lines

This module classifies finite-dimensional associative division algebras over $\mathbb{R}$ and $\mathbb{C}$, and establishes rigidity of two-term positive involutions on $\mathbb{R}$, $\mathbb{C}$, and the Hamilton quaternions $\mathbb{H} = \mathbb{H}[\mathbb{R}]$, culminating in the $\star$-algebra classification of finite-dimensional real and complex division $\star$-algebras.

**Main declarations**

- `DivisionRing.exists_algEquiv_of_isAlgClosed`, `DivisionRing.exists_algEquiv_complex`: every finite-dimensional division algebra over an algebraically closed field $K$ (in particular $\mathbb{C}$) is isomorphic to $K$ as a $K$-algebra.
- `DivisionRing.pureImagSubmodule`: the $\mathbb{R}$-subspace $V = \{x \in D \mid \exists r \le 0,\, x^2 = r \cdot 1\}$ of pure imaginary elements of a finite-dimensional real division algebra $D$.
- `DivisionRing.exists_algEquiv_real_complex_or_quaternion`: **Frobenius's theorem** — every finite-dimensional associative division algebra over $\mathbb{R}$ is isomorphic as an $\mathbb{R}$-algebra to $\mathbb{R}$, $\mathbb{C}$, or $\mathbb{H}[\mathbb{R}]$.
- `DivisionRing.real_involution_eq_id`, `DivisionRing.complex_involution_eq_id_or_conj`, `DivisionRing.complex_involution_eq_conj_of_two_sum_eq_zero`, `DivisionRing.quaternion_involution_eq_star_of_two_sum_eq_zero`: rigidity of $\mathbb{R}$-linear involutions on $\mathbb{R}$, $\mathbb{C}$, and $\mathbb{H}[\mathbb{R}]$ under the two-term positivity condition $s(a) a + s(b) b = 0 \implies a = b = 0$.
- `DivisionRing.exists_starAlgEquiv_real_complex_or_quaternion`, `DivisionRing.exists_starAlgEquiv_complex`: $\star$-algebra classification over $\mathbb{R}$ (under two-term positivity) and over $\mathbb{C}$.
- `DivisionRing.real_two_sum_eq_zero`, `DivisionRing.complex_two_sum_eq_zero`, `DivisionRing.quaternion_two_sum_eq_zero`, `DivisionRing.exists_not_two_sum_eq_zero_complex_id`: positive witnesses on $\mathbb{R}$, $\mathbb{C}$, $\mathbb{H}[\mathbb{R}]$ and a negative witness showing that the trivial involution on $\mathbb{C}$ fails two-term positivity.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Palais 1968](https://doi.org/10.2307/2313414), *The Classification of Real Division Algebras*


### The Gerstenhaber–Yang Theorem, Niven–Jacobson Squares, and Matrix Square Factorizations

`PaperLib.Algebra.DivisionRing.GerstenhaberYang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/GerstenhaberYang.lean) · 15 public theorems · 2 definitions · 1,350 lines

This module proves three structural theorems on division rings and linear groups over real closed and algebraically closed fields:

1. **The Gerstenhaber–Yang theorem (1960)** (`DivisionRing.gerstenhaber_yang`, `DivisionRing.gerstenhaber_yang_center`, `DivisionRing.gerstenhaber_yang_algebra`): every division ring $D$ finite-dimensional over a (not necessarily central) real closed subfield $R$ is finite-dimensional over its center $Z = Z(D)$ (via Amitsur–Levitzki and Kaplansky's PI-theorem) and is isomorphic as a ring to $R$, to $\overline{R}$, or to the Hamilton quaternions $\mathbb{H}[Z]$ over a real closed field $Z$ with $\overline{Z} \cong \overline{R}$. When $R$ is central in $D$, this generalizes Frobenius's theorem to arbitrary real closed base fields: $D$ is $R$-algebra isomorphic to $R$, $\overline{R}$, or $\mathbb{H}[R]$.
2. **The Niven–Jacobson square theorem** (`Quaternion.exists_sq_eq_of_isRealClosed`): over any real closed field $R$, $\mathbb{H}[R]$ is a division ring in which every element is a square ($q = x^2$).
3. **Square and square-product factorizations in $\mathrm{GL}_n$ and $\mathrm{SL}_n$** (`Matrix.exists_sq_eq_of_isUpperTriangular`, `Matrix.GeneralLinearGroup.exists_sq_eq_of_isAlgClosed`, `Matrix.SpecialLinearGroup.exists_sq_mul_sq_of_isAlgClosed`, `Matrix.SpecialLinearGroup.exists_sq_mul_sq_of_isRealClosed`): triangular matrices with invertible square-root sums (in particular, unitriangular matrices where $2$ is a unit) have triangular square roots; over an algebraically closed field $F$ with $2 \ne 0$, every matrix in $\mathrm{GL}_n(F)$ is a single square via Jordan normal form; and over any real closed field $R$, Sourour-type unitriangular factorization implies that every matrix in $\mathrm{SL}_n(R)$ (and every commutator in $\mathrm{GL}_n(R)$) is a product of two squares in $\mathrm{GL}_n(R)$.

**Main declarations**

- `DivisionRing.centerAlgebra`, `DivisionRing.exists_algEquiv_real_or_quaternion_of_isRealClosed`, `DivisionRing.gerstenhaber_yang_center`, `DivisionRing.gerstenhaber_yang`, `DivisionRing.gerstenhaber_yang_algebra`: Frobenius classification over real closed fields and the Gerstenhaber–Yang theorem for non-central real closed subfields.
- `Quaternion.exists_sq_eq_of_isRealClosed`: universal square extraction on $\mathbb{H}[R]$ for any real closed field $R$.
- `Matrix.exists_sq_eq_of_isUpperTriangular`, `Matrix.exists_sq_eq_of_isLowerTriangular`, `Matrix.exists_sq_eq_of_unitriangular`, `Matrix.GeneralLinearGroup.exists_sq_eq_of_isAlgClosed`, `Matrix.SpecialLinearGroup.exists_sq_mul_sq_of_isAlgClosed`, `Matrix.GeneralLinearGroup.exists_sq_mul_sq_of_mem_commutator_of_isAlgClosed`, `Matrix.SpecialLinearGroup.exists_sq_mul_sq_of_isRealClosed`, `Matrix.GeneralLinearGroup.exists_sq_mul_sq_of_mem_commutator_of_isRealClosed`: triangular square extraction, single-square extraction in $\mathrm{GL}_n$ over algebraically closed fields, and $\mathrm{SL}_n \subseteq (\mathrm{GL}_n)^2 \cdot (\mathrm{GL}_n)^2$.
- `DivisionRing.hamilton_quaternion_real_witness`, `Matrix.SpecialLinearGroup.neg_diag_fin_two_real_witness`: concrete non-vacuity and sharpness witnesses.

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Gerstenhaber & Yang 1960](https://doi.org/10.1215/s0012-7094-60-02743-5), *Division rings containing a real closed field*; [Palais 1968](https://doi.org/10.2307/2313414), *The Classification of Real Division Algebras*; [Eilenberg & Niven 1944](https://doi.org/10.1090/s0002-9904-1944-08125-1), *The “fundamental theorem of algebra” for quaternions*; [Niven 1941](https://doi.org/10.1080/00029890.1941.11991158), *Equations in Quaternions*


### Hua's Identity, Inversion-Preserving Additive Maps, and Vukman's Theorem

`PaperLib.Algebra.DivisionRing.HuaIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/HuaIdentity.lean) · 83 public theorems · 5 definitions · 909 lines

This module develops Hua's algebraic identities on division rings of arbitrary characteristic, Hua's dichotomy theorem for additive inversion-preserving maps between division rings, degree-$n$ commuting and shifted Hua recurrences for additive functional identities involving inversion, and Vukman's theorem characterizing degree-$2$ skew and two-map inversion identities on noncommutative division rings of characteristic different from $2$.

**Main declarations**

- `DivisionRing.hua_identity`, `DivisionRing.hua_identity_sub`, `DivisionRing.inv_one_sub_eq_one_add_inv`, `DivisionRing.inv_one_sub_eq_one_sub_inv`, `DivisionRing.inv_sub_sq_mul`: Hua's algebraic identity and partial-fraction specializations.
- `DivisionRing.map_ne_zero_of_map_inv`, `DivisionRing.map_mul_self_of_map_inv`, `DivisionRing.hua_theorem`, `DivisionRing.ringHomOfMapMul`, `DivisionRing.ringHomOfMapMulRev`, `DivisionRing.exists_ringHom_or_op_of_map_inv`: Hua's theorem in arbitrary characteristic.
- `DivisionRing.huaPhi`, `DivisionRing.hua_apply_sub_apply_mul_self`, `DivisionRing.apply_sq_mul_of_commute`, `DivisionRing.apply_sq_mul_of_add_pow_mul_inv_of_commute`, `DivisionRing.shifted_huaPhi_mul_of_commute`, `DivisionRing.two_mul_apply_eq_huaPhi_mul_apply_one`: Hua recurrences and parity identities.
- `DivisionRing.eq_zero_of_add_sq_mul_inv`, `DivisionRing.eq_of_apply_eq_sq_mul_inv`, `DivisionRing.apply_eq_mul_apply_one_of_apply_eq_sq_mul_inv`: Vukman's theorem and two-map degree-$2$ characterization in characteristic $\neq 2$.
- `DivisionRing.not_isMulCommutative_quaternion`, `DivisionRing.quaternion_mulRight_i_ne_zero`, `DivisionRing.quaternion_star_not_map_mul`, `DivisionRing.ratFuncDerivAddHom`, `DivisionRing.ratFuncDerivAddHom_rat_ne_zero`: quaternionic and rational-function witnesses.

**Sources**: [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Brešar & Vukman 1989](https://doi.org/10.1007/bf01840003), *On some additive mappings in rings with involution*; [Vukman 1990](https://doi.org/10.1090/s0002-9939-1990-1007517-3), *Commuting and Centralizing Mappings in Prime Rings*; [Catalano 2018](https://doi.org/10.1080/00927872.2017.1412457), *On a certain functional identity involving inverses*; [Hua 1949](https://doi.org/10.1073/pnas.35.7.386), *On the Automorphisms of a Sfield*; [Hua 1949](https://doi.org/10.1073/pnas.35.9.533), *Some Properties of a Sfield*


### Infinitude, Finite Exponent, and Kaplansky's Central-Power Theorem for Division Rings

`PaperLib.Algebra.DivisionRing.KaplanskyCentralPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/KaplanskyCentralPower.lean) · 57 public theorems · 1 definitions · 911 lines

This module develops structural commutativity theorems and explicit characteristic-$0$ and commutative witnesses for division rings:

1. **Center and centralizer subfields, and infinitude of noncommutative division rings**: the subset centralizer subfield `Subfield.setCentralizer` (over `Subfield.center` from `PaperLib.Algebra.Field.Centralizer`), the commutative-subfield `Field` instance `Subfield.instFieldOfIsMulCommutative`, equivalence between `Subring.center R = ⊤` (`Subfield.center D = ⊤`) and `IsMulCommutative`, infinitude of noncommutative division rings via Wedderburn's little theorem (`DivisionRing.infinite_of_not_isMulCommutative`), and finite-set avoidance lemmas.
2. **The Herstein--Jacobson finite-exponent theorem**: finite cyclic normalizing subring extensions (`DivisionRing.exists_finite_subring_of_pow_eq_one`, built via `AddSubgroup.multiplierRing`), inner-derivation eigenvalues over finite subrings (`DivisionRing.exists_ne_zero_commutator_eq_mul_of_finite_subring`), and commutativity under $x^k = 1$ for $k \ge 1$ (`DivisionRing.isMulCommutative_of_pow_eq_one`).
3. **Non-torsion power sets and Kaplansky's central-power theorem**: injectivity and infinitude of powers of non-torsion elements, polynomial vanishing on infinite commuting sets (`DivisionRing.eq_zero_of_sum_mul_pow_eq_zero_of_infinite`), reduction from $x^k \in Z(D)$ to prime-power central exponents, elimination of prime-power exponents via powers of right inner derivations, and full commutativity (`DivisionRing.isMulCommutative_of_pow_mem_center`), along with `Subfield.center`, `Commute`, central-power `iff`, and prime-characteristic $(n,m)$-Engel and $n$-Engel corollaries.
4. **Characteristic-$0$ and commutative witnesses**: noncommutativity and central-power / bounded-exponent witness properties on `Quaternion ℝ`, alongside commutative witnesses on `ℚ` and `ZMod 2`.

**Main declarations**

- `Subfield.setCentralizer`, `Subfield.instFieldOfIsMulCommutative`, `Subring.center_eq_top_iff_isMulCommutative`, `Subfield.center_eq_top_iff_isMulCommutative`
- `DivisionRing.infinite_of_not_isMulCommutative`, `DivisionRing.exists_ne_zero_notMem_finset`, `DivisionRing.exists_add_ne_zero_and_mul_ne_one`
- `DivisionRing.isMulCommutative_of_pow_eq_one`, `DivisionRing.center_eq_top_of_pow_eq_one`, `DivisionRing.exists_ne_zero_pow_ne_one_of_not_isMulCommutative`
- `DivisionRing.pow_injective_of_forall_pow_ne_one`, `DivisionRing.infinite_range_pow_of_forall_pow_ne_one`, `DivisionRing.eq_zero_of_sum_mul_pow_eq_zero_of_infinite`
- `DivisionRing.isMulCommutative_of_pow_mem_center`, `DivisionRing.forall_pow_mem_center_iff_isMulCommutative`, `DivisionRing.isMulCommutative_of_mulRight_sub_mulLeft_pow_pow_apply_eq_zero`, `DivisionRing.exists_pow_notMem_center_of_not_isMulCommutative`
- `DivisionRing.not_isMulCommutative_quaternion_real`, `DivisionRing.isMulCommutative_rat`, `DivisionRing.pow_one_eq_one_zmod_two`

**Sources**: [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Herstein 1953](https://doi.org/10.2140/pjm.1953.3.121), *Finite multiplicative subgroups in division rings*; [Jacobson 1945](https://doi.org/10.2307/1969205), *Structure Theory for Algebraic Algebras of Bounded Degree*; [Kaplansky 1951](https://doi.org/10.4153/cjm-1951-033-7), *A Theorem on Division Rings*


### Endomorphism Commutator Walks, Jacobson Density Lifting, and Krylov Matrix-Unit Elimination

`PaperLib.Algebra.DivisionRing.KrylovElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/KrylovElimination.lean) · 21 public theorems · 2 definitions · 554 lines

This module lifts the symmetric inner-derivation polarization identity from elements of a characteristic-$2$ division ring $D$ to arbitrary centralizer-linear endomorphisms via Jacobson density and eliminates distinct-exponent normalized Frobenius sums over finite centers via Krylov matrix-unit testing, together with centralizer-density witnesses on `CharTwoNoncommDivRing`:

1. **Endomorphism commutator walks and Jacobson density lifting**: sequential endomorphism walks `DivisionRing.finWalk`, finite reachable test sets `DivisionRing.krylovReachSet`, multilinear expansion over bimultiplication sums (`DivisionRing.finWalk_commutator_bimul_eq_sum`), and vanishing of the $S_{d+1} \times S_d$ anticommutator walk sum for arbitrary $E$-linear endomorphisms (`DivisionRing.sum_perm_derivation_end_apply_eq_zero`).
2. **Krylov matrix-unit elimination over a finite center**: sparse $E$-linear shift operators along a linearly independent Krylov orbit of $R_{\mathrm{op}(t)}$ with base-$B$ exponent spacing (`DivisionRing.krylov_commutator_step`, `DivisionRing.krylov_finWalk_eq`), isolation of $(\sigma, \tau) = (1, 1)$ (`DivisionRing.krylov_term_eq_ite_eq_one`), and impossibility of $\varphi(z^2) = (z^{2^i} + z^{2^k}) \varphi(z)$ ($i < k$) normalized on $E$ over a finite center (`DivisionRing.not_apply_sq_eq_pow_add_mul_of_finite_center`).
3. **Characteristic-$2$ centralizer-density witnesses**: non-degeneracy and finite bimultiplication approximation of right multiplication by `CharTwoNoncommDivRing.offDiag` over the centralizer subfield of `CharTwoNoncommDivRing.diagRoot`.

**Main declarations**

- `DivisionRing.finWalk`, `DivisionRing.krylovReachSet`, `DivisionRing.sum_perm_derivation_end_apply_eq_zero`: sequential endomorphism walks, finite commutator-walk reachable sets, and Jacobson density lifting of polarized inner derivations.
- `DivisionRing.krylov_commutator_step`, `DivisionRing.krylov_term_eq_ite_eq_one`, `DivisionRing.not_apply_sq_eq_pow_add_mul_of_finite_center`: Krylov matrix-unit elimination of distinct-exponent Frobenius sums over division rings with finite center.
- `DivisionRing.centralizerRightMul_diagRoot_offDiag_ne_zero`, `DivisionRing.centralizerRightMul_diagRoot_offDiag_ne_one`, `DivisionRing.exists_sum_centralizerLeftMul_mul_centralizerRightMul_diagRoot`: concrete centralizer-density witnesses on `CharTwoNoncommDivRing`.

**Sources**: [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Martindale 1969](https://doi.org/10.1016/0021-8693(69)90029-5), *Prime rings satisfying a generalized polynomial identity*; [Brešar 1993](https://doi.org/10.1006/jabr.1993.1080), *Centralizing Mappings and Derivations in Prime Rings*


### Algebras of Locally Bounded Degree, Amitsur's Theorem, and Simple-Extension Trace

`PaperLib.Algebra.DivisionRing.LocallyBoundedDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/LocallyBoundedDegree.lean) · 17 public theorems · 4 definitions · 677 lines

Flags: 1 formalization caveat

Let `K` be a field and `A` be a (not necessarily commutative) associative unital `K`-algebra. An algebraic `K`-algebra `A` is *of locally bounded degree* (`Algebra.IsLocallyBoundedDegree K A`) if every finite subset `S : Finset A` spans a `K`-submodule on which minimal-polynomial degrees `(minpoly K x).natDegree` are uniformly bounded.

**Main declarations**

- `Algebra.IsLocallyBoundedDegree`, `Algebra.isLocallyBoundedDegree_iff`, `Algebra.IsLocallyBoundedDegree.exists_natDegree_minpoly_le_of_fg`, `Algebra.isLocallyBoundedDegree_iff_fg`
- `Algebra.IsLocallyBoundedDegree.of_injective_algHom`, `Algebra.IsLocallyBoundedDegree.subalgebra`, `Algebra.IsLocallyBoundedDegree.of_algEquiv`, `Algebra.isLocallyBoundedDegree_congr`
- `Algebra.IsLocallyBoundedDegree.of_finiteDimensional`, `Algebra.IsLocallyBoundedDegree.of_forall_finiteDimensional_adjoin`, `Algebra.IsLocallyBoundedDegree.of_commRing`, `Algebra.IsLocallyBoundedDegree.of_uncountable`
- `Algebra.elementTrace`, `Algebra.elementTrace_def`, `Algebra.finrank_adjoin_singleton_eq_natDegree_minpoly`, `Algebra.elementTrace_eq_neg_nextCoeff`, `Algebra.elementTrace_algebraMap`, `Algebra.elementTrace_zero`, `Algebra.elementTrace_one`, `Algebra.elementTrace_eq_sum_roots_algebraicClosure`, `Algebra.isIntegral_int_elementTrace_of_pow_eq_one`

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Chipchakov 1993](https://doi.org/10.1006/jabr.1993.1191), *On the Classification of Central Division Algebras of Linearly Bounded Degree over Global Fields and Local Fields*; [Amitsur 1956](https://doi.org/10.1090/s0002-9939-1956-0075933-2), *Algebras Over Infinite Fields*; [Jacobson 1945](https://doi.org/10.2307/1969205), *Structure Theory for Algebraic Algebras of Bounded Degree*


### Pointwise Torsion, Power-Map Additivity, and Frobenius Combinations on Division Rings

`PaperLib.Algebra.DivisionRing.PowerAdditivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/PowerAdditivity.lean) · 51 public theorems · 1 definitions · 840 lines

This module develops structural commutativity theorems, infinite-centralizer existence results, and additive power-map characterizations on division rings of arbitrary and prime characteristic:

1. **Pointwise torsion and infinite-centralizer elements**: Jacobson's pointwise torsion theorem showing that a division ring in which every nonzero element has a positive power equal to $1$ is multiplicatively commutative (`DivisionRing.isMulCommutative_of_exists_pow_eq_one`), and the infinite-centralizer theorem producing for every element $x$ of a noncommutative division ring a nonzero commuting element $t$ of infinite multiplicative order (`DivisionRing.exists_commute_forall_pow_ne_one_of_not_isMulCommutative`).
2. **Power-map additivity and central polynomials**: commutativity of any division ring admitting an additive power map $x \mapsto x^q$ for $q \ge 2$ (`DivisionRing.isMulCommutative_of_pow_map_add`) via Hua's theorem and Kaplansky's central-power theorem on the image subfield, together with the central polynomial theorem showing that any nonconstant polynomial with central coefficients and nonzero leading coefficient taking only central values forces commutativity (`DivisionRing.isMulCommutative_of_sum_mul_pow_mem_center`).
3. **Commutator-symmetric additive maps and Frobenius combinations**: bilinear commutator identities for additive maps satisfying $[\varphi(x), y] = [x, \varphi(y)]$, Brešar's dichotomy for self-commuting additive maps $\varphi(z) z = z \varphi(z)$ on division rings (`DivisionRing.forall_mem_center_or_exists_sub_mul_mem_center_of_commute_self`), commutativity of division rings on which $z \mapsto a z^m + b z^n$ ($1 \le m < n$, $a, b \in Z(D)$, $b \ne 0$) or $z \mapsto a z^{p^i} + b z^{p^k}$ ($i < k$) is additive, and characteristic-$p$ equivalences for $z \mapsto z^{p^n}$ ($n \ge 1$) and $z \mapsto z^{p^i} \pm z^{p^k}$ ($i \ne k$).
4. **Non-vacuity and sharpness witnesses**: concrete commuting non-torsion and power non-additivity witnesses on `Quaternion ℝ` (characteristic $0$), paired with commutative sharpness witnesses on `RatFunc (ZMod 2)` and `ZMod 2`.

**Main declarations**

- `DivisionRing.conjRingHom`, `DivisionRing.not_charZero_of_exists_pow_eq_one`, `DivisionRing.isMulCommutative_of_exists_pow_eq_one`, `DivisionRing.exists_ne_zero_forall_pow_ne_one_of_not_isMulCommutative`, `DivisionRing.exists_commute_forall_pow_ne_one_of_not_isMulCommutative`, `DivisionRing.infinite_centralizer_singleton_of_not_isMulCommutative`: Jacobson's pointwise torsion theorem and infinite-centralizer elements in noncommutative division rings.
- `DivisionRing.exists_pow_ringHom_of_pow_map_add`, `DivisionRing.isMulCommutative_of_pow_ringHom`, `DivisionRing.isMulCommutative_of_pow_map_add`, `DivisionRing.exists_add_pow_ne_of_not_isMulCommutative`: commutativity from additivity of $x \mapsto x^q$ ($q \ge 2$).
- `DivisionRing.isMulCommutative_of_sum_mul_pow_mem_center`, `DivisionRing.isMulCommutative_of_three_center_mul_pow_mem_center`, `DivisionRing.exists_sum_mul_pow_notMem_center_of_not_isMulCommutative`: central polynomial commutativity criteria on division rings.
- `DivisionRing.commutator_eq_of_commute_self`, `DivisionRing.commutator_map_mul_of_commutator_eq`, `DivisionRing.commutator_mul_add_eq_zero_of_commutator_eq`, `DivisionRing.forall_mem_center_or_exists_sub_mul_mem_center_of_commute_self`: commutator identities and Brešar's dichotomy for self-commuting additive maps.
- `DivisionRing.isMulCommutative_of_center_mul_pow_add_map_add`, `DivisionRing.isMulCommutative_of_center_mul_pow_char_pow_add_map_add`, `DivisionRing.isMulCommutative_of_pow_char_pow_add_map_add_of_lt`, `DivisionRing.isMulCommutative_of_pow_char_pow_sub_map_add_of_lt`, `DivisionRing.isMulCommutative_of_two_ne_zero_of_pow_char_pow_add_map_add`, `DivisionRing.isMulCommutative_iff_add_pow_char_pow`, `DivisionRing.isMulCommutative_iff_pow_char_pow_add_map_add_of_ne`: commutativity criteria and characteristic-$p$ equivalences for power-combination additivity.
- `DivisionRing.exists_commute_forall_pow_ne_one_quaternion_real`, `DivisionRing.add_sq_ratFunc_zmod_two`, `DivisionRing.exists_pow_eq_one_zmod_two`: characteristic $0$ and $2$ witnesses on `Quaternion ℝ`, `RatFunc (ZMod 2)`, and `ZMod 2`.

**Sources**: [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1945](https://doi.org/10.2307/1969205), *Structure Theory for Algebraic Algebras of Bounded Degree*; [Herstein 1953](https://doi.org/10.2140/pjm.1953.3.121), *Finite multiplicative subgroups in division rings*; [Hua 1949](https://doi.org/10.1073/pnas.35.7.386), *On the Automorphisms of a Sfield*; [Kaplansky 1951](https://doi.org/10.4153/cjm-1951-033-7), *A Theorem on Division Rings*; [Brešar 1993](https://doi.org/10.1006/jabr.1993.1080), *Centralizing Mappings and Derivations in Prime Rings*


### Radicable and Right Algebraically Closed Division Rings

`PaperLib.Algebra.DivisionRing.RightAlgClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DivisionRing/RightAlgClosed.lean) · 38 public theorems · 3 definitions · 652 lines

This module develops the structural theory of radicable division rings and extends the API for `PaperLib.DivisionRing.IsRightAlgClosed` and `PaperLib.DivisionRing.IsLeftAlgClosed` (defined in `PaperLib.Algebra.Polynomial.DivisionPolynomial.AlgClosed`) under standard Lean axioms, following T. Y. Lam, *A First Course in Noncommutative Rings*, §16, and M. Mahdavi-Hezavehi and M. Motiee (2011):

1. **Supplemental Left Polynomial Evaluation (`Polynomial.op_evalLeft`, etc.)**: explicit `Finsupp` and `Finset.range` expansions and opposite-ring duality complementing `PaperLib.Algebra.Polynomial.DivisionPolynomial.AlgClosed`.
2. **Radicable Division Rings (`DivisionRing.IsRadicable`)**: surjectivity of `x ↦ x ^ k` (`k ≥ 1`), equivalence with `RootableBy Dˣ ℕ`, and the finite `ZMod 2` dichotomy.
3. **Bridges for Right and Left Algebraically Closed Division Rings**: monic characterizations, opposite duality, radicability, infinitude, surjectivity, and field equivalence with `IsAlgClosed`.
4. **Non-Vanishing on Infinite Division Rings** (`DivisionRing.exists_eval_ne_zero_of_infinite`): no nonzero polynomial in `D[X]` vanishes identically on an infinite division ring `D`.
5. **Niven–Jacobson Radicability & Classification Corollaries**: `Quaternion.isRadicable_of_isRealClosed` and finite-dimensional classification corollaries derived from `PaperLib.DivisionRing.nivenJacobsonBaer_tfae`.

**Main declarations**

- `Polynomial.evalLeft_eq_sum`, `Polynomial.op_evalLeft`, `Polynomial.evalLeft_eq_sum_range`.
- `DivisionRing.IsRadicable`, `DivisionRing.isRadicable_iff_rootableBy_units_nat`, `DivisionRing.IsRadicable.nonempty_ringEquiv_zmod_two_of_finite`, `DivisionRing.IsRadicable.infinite_or_nonempty_ringEquiv_zmod_two`.
- `DivisionRing.isRightAlgClosed_iff_monic`, `DivisionRing.isLeftAlgClosed_iff_monic`, `DivisionRing.IsRightAlgClosed.isRadicable`, `DivisionRing.IsLeftAlgClosed.isRadicable`, `DivisionRing.IsRightAlgClosed.infinite`, `DivisionRing.IsLeftAlgClosed.infinite`, `DivisionRing.IsRightAlgClosed.eval_surjective`, `DivisionRing.eval_map_surjective`, `DivisionRing.isRightAlgClosed_iff_isAlgClosed`, `DivisionRing.isLeftAlgClosed_iff_isAlgClosed`.
- `DivisionRing.exists_eval_ne_zero_of_infinite`, `DivisionRing.eq_zero_of_forall_eval_eq_zero_of_infinite`, `DivisionRing.exists_evalLeft_ne_zero_of_infinite`.
- `Quaternion.isRadicable_of_isRealClosed`, `DivisionRing.classify_of_isRightAlgClosed_of_isCentral`, `DivisionRing.classify_of_isRightAlgClosed_of_finiteDimensional`, `DivisionRing.classify_center_of_isRightAlgClosed`, `DivisionRing.isRightAlgClosed_iff_isLeftAlgClosed_of_isCentral`, `DivisionRing.isRightAlgClosed_iff_isLeftAlgClosed_of_finiteDimensional`.
- `DivisionRing.not_isLeftAlgClosed_real`, `DivisionRing.zmod_two_isRadicable_not_isRightAlgClosed`.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*; [Mahdavi-Hezavehi & Motiee 2011](https://doi.org/10.1080/00927872.2010.517819), *Division Algebras with Radicable Multiplicative Groups*; [Lam & Leroy 2003](https://doi.org/10.1016/s0022-4049(03)00125-7), *Wedderburn polynomials over division rings, I*; [Eilenberg & Niven 1944](https://doi.org/10.1090/s0002-9904-1944-08125-1), *The “fundamental theorem of algebra” for quaternions*


