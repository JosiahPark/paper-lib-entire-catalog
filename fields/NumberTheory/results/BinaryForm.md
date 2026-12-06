# Binary Form

Area `PaperLib.NumberTheory.BinaryForm` of DeepMind's PaperLib: 8 modules, 240 public theorems, 57 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BeanExtremal` | 55 | Bean's Extremal Binary Forms and Bean's Isoperimetric Conjecture |
| `CubicRecurrence` | 3 | Dyadic Skolem--Delone--Nagell Zero Bound for Companion Cubic Recurrences |
| `DeloneNagell` | 3 | Delone--Nagell Bound for Monic Irreducible Negative-Discriminant Cubic Equations |
| `DyadicMahlerSeries` | 4 | Dyadic Matrix Logarithm and Mahler Power-Series Interpolation |
| `FundamentalRegion` | 56 | Fundamental Regions, Classical Discriminants, and Bean's Invariant for Binary Forms |
| `ValueSet/Automorphisms` | 42 | Automorphism Groups, Isomorphism Cosets, and $\mathbf{D}_4$-Symmetry of Binary Forms |
| `ValueSet/Basic` | 48 | Binary Forms, Matrix Action, Discriminant Nonvanishing, and Value Sets |
| `ValueSet/Reduction` | 29 | Diagonal Preimage Lattices, Isomorphism Coset Coverings, and Degree-Two Sharpness |

### Bean's Extremal Binary Forms and Bean's Isoperimetric Conjecture

`PaperLib.NumberTheory.BinaryForm.BeanExtremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryForm/BeanExtremal.lean) · 55 public theorems · 6 definitions · 1,150 lines

Flags: states conjecture(s)

This module develops Bean's extremal binary form $F_n^*(X_0, X_1) = \prod_{k=1}^n (\sin(k\pi/n) X_0 - \cos(k\pi/n) X_1)$, Mosunov's scaled binary form $S_n(X_0, X_1) = 2^{n - 1 - \nu_2(n)} F_n^*(X_0, X_1)$, exact polar, discriminant, and area formulas, and the canonical open conjecture (`Polynomial.BeanConjectureAt` and `Polynomial.BeanConjecture`) asserting that $F_n^*$ maximizes Bean's $(\mathbb{C}^\times \times \mathrm{GL}_2(\mathbb{R}))$-invariant $Q_n(F)$ among degree-$n$ ($n \ge 3$) complex binary forms with nonzero discriminant, uniquely up to nonzero complex scaling and $\mathrm{GL}_2(\mathbb{R})$ coordinate substitution.

**Main declarations**

- `Polynomial.beanExtremalForm`, `Polynomial.scaledBeanForm`, `Polynomial.padicValNat_two_le_pred`, `Polynomial.scaledBeanForm_eq_zpow_smul`, `Polynomial.eval_beanExtremalForm_polar`, `Polynomial.abs_eval_beanExtremalForm_polar`, `Polynomial.abs_eval_beanExtremalForm_cot`.
- `Polynomial.binaryFormClassicDiscr_beanExtremalForm`, `Polynomial.norm_binaryFormClassicDiscr_beanExtremalForm`, `Polynomial.fundamentalRegionArea_beanExtremalForm`, `Polynomial.beanInvariant_beanExtremalForm`, `Polynomial.tendsto_beanInvariant_beanExtremalForm`, `Polynomial.fundamentalRegionArea_scaledBeanForm`, `Polynomial.tendsto_fundamentalRegionArea_scaledBeanForm`, `Polynomial.beanInvariant_scaledBeanForm`.
- `Polynomial.IsComplexScaleGL2REquiv`, `Polynomial.BeanConjectureAt`, `Polynomial.BeanConjecture`, `Polynomial.sSup_beanInvariant_of_beanConjectureAt`, `Polynomial.tendsto_sSup_beanInvariant_of_beanConjecture`, `Polynomial.volume_fundamentalRegion_beanExtremalForm_two`, `Polynomial.volume_fundamentalRegion_sum_sq_pos_lt_top`, `Polynomial.beanInvariant_chebyshev_T_three_eq_scaledBeanForm`, `Polynomial.beanInvariant_chebyshev_U_three_eq_scaledBeanForm`, `Polynomial.not_isComplexScaleGL2REquiv_beanExtremalForm_fermat_cubic`.

**Literature-linked results**

- *conjecture, close match* — Formalizes Bean's extremal area conjecture at degree n asserting that the Chebyshev-root cyclotomic binary form uniquely maximizes |Disc(F)|^(1/(n(n-1))) Area(|F| &lt;= 1) up to C^x x GL_2(R)-equivalence. (1 declaration; Mahler 1933; Birch & Merriman 1972; Kung & Rota 1984)
- *conjecture, close match* — Formalizes Bean's isoperimetric conjecture for complex binary forms of all degrees n >= 3. (1 declaration; Mahler 1933; Birch & Merriman 1972; Kung & Rota 1984)
- *theorem, close match* — Proves trigonometric polar factorizations, exact discriminant and fundamental-region area evaluations of F_n^*, and conditional supremum/limit consequences of Bean's conjecture. (55 declarations; Mahler 1933; Kung & Rota 1984; Birch & Merriman 1972)

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Mahler 1933](https://doi.org/10.1007/bf02393603), *Zur Approximation algebraischer Zahlen. III.: Über die mittlere Anzahl der Darstellungen grosser Zahlen durch binäre Formen*; [Birch & Merriman 1972](https://doi.org/10.1112/plms/s3-24.3.385), *Finiteness Theorems for Binary Forms with Given Discriminant*; [Kung & Rota 1984](https://doi.org/10.1090/s0273-0979-1984-15188-7), *The invariant theory of binary forms*


### Dyadic Skolem--Delone--Nagell Zero Bound for Companion Cubic Recurrences

`PaperLib.NumberTheory.BinaryForm.CubicRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryForm/CubicRecurrence.lean) · 3 public theorems · 18 definitions · 1,420 lines

This module proves under standard Lean axioms the uniform upper bound $\le 5$ on the number of zeros of any non-degenerate integer linear combination $$s_n = A_1 (C_{P, Q}^n)_{1, 0} + A_2 (C_{P, Q}^n)_{2, 0} \qquad (n \in \mathbb{N})$$ of the off-constant entries in the first column of powers of the unimodular cubic companion matrix $$C_{P, Q} = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & -Q \\ 0 & 1 & P \end{pmatrix} \in M_3(\mathbb{Z})$$ associated to the monic norm-one cubic polynomial $X^3 - P X^2 + Q X - 1$ ($P, Q \in \mathbb{Z}$), assuming that $A_1, A_2$ are not both even and that $s_{r + M q}$ does not vanish identically on $q \in \{0, 1, 2\}$ along any arithmetic progression $r + M \mathbb{N}$ ($M \ge 1$, $0 \le r < M$).

**Main declarations**

- `Matrix.cubicCompanion`: the $3 \times 3$ unimodular companion matrix $C_{P, Q}$ over $\mathbb{Z}$ for $X^3 - P X^2 + Q X - 1$.
- `Matrix.cubicCompanion_def`: entrywise formula for `Matrix.cubicCompanion`.
- `Matrix.pow_eq_cubicCompanion_col0_comb`: expansion of $x^n$ in the basis $\{1, x, x^2\}$ via the first column of `Matrix.cubicCompanion P Q ^ n` whenever $x^3 - P x^2 + Q x - 1 = 0$.
- `Matrix.card_cubicCompanion_zeros_le_five`: any finite set $T \subseteq \mathbb{N}$ of zeros of a primitive mod-$2$, progression-nondegenerate linear form $n \mapsto A_1 (C_{P, Q}^n)_{1, 0} + A_2 (C_{P, Q}^n)_{2, 0}$ satisfies $|T| \le 5$.

**Literature-linked results**

- *theorem, close match* — Proves via 2-adic Mahler interpolation and Strassmann's theorem that non-degenerate linear combinations of off-constant companion-matrix power entries have at most five zeros. (3 declarations; Smart 1998; Bennett 2000)

**Sources**: [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Smart 1998](https://doi.org/10.1017/cbo9781107359994), *The Algorithmic Resolution of Diophantine Equations*; [Bennett 2000](https://doi.org/10.1090/s0002-9947-00-02658-1), *On the representation of unity by binary cubic forms*


### Delone--Nagell Bound for Monic Irreducible Negative-Discriminant Cubic Equations

`PaperLib.NumberTheory.BinaryForm.DeloneNagell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryForm/DeloneNagell.lean) · 3 public theorems · 1 definitions · 887 lines

This module connects the $2$-adic companion-recurrence zero bound from `PaperLib.NumberTheory.BinaryForm.CubicRecurrence` to the arithmetic of cubic number fields of negative discriminant ($r_1 = 1$, $r_2 = 1$, Dirichlet unit rank $1$) and proves under standard Lean axioms that every monic irreducible binary cubic equation $$x^3 + b x^2 y + c x y^2 + d y^3 = 1 \qquad (b, c, d \in \mathbb{Z})$$ whose associated dehomogenized polynomial $X^3 - b X^2 + c X - d \in \mathbb{Z}[X]$ is irreducible over $\mathbb{Q}$ and has negative discriminant admits at most $5$ integer solutions $(x, y) \in \mathbb{Z}^2$.

**Main declarations**

- `NumberField.finite_and_ncard_zpow_ker_le_five`: for any field `K` over `ℚ` generated by a non-torsion unit `ε : Kˣ` of degree `3` satisfying `ε ^ 3 - P * ε ^ 2 + Q * ε - 1 = 0` (`P, Q : ℤ`) and any nonzero `φ : K →ₗ[ℚ] ℚ`, `{m : ℤ | φ ((ε : K) ^ m) = 0}` is finite of cardinality at most `5`.
- `NumberField.Units.rank_eq_one_of_finrank_eq_three_of_discr_lt_zero`: a cubic number field of negative discriminant has Dirichlet unit rank `1`.
- `Polynomial.finite_and_ncard_monic_cubic_thue_eq_one_le_five`: if `h = X ^ 3 - C b * X ^ 2 + C c * X - C d : ℤ[X]` has negative discriminant and is irreducible over `ℚ`, then `{p : ℤ × ℤ | p.1 ^ 3 + b * p.1 ^ 2 * p.2 + c * p.1 * p.2 ^ 2 + d * p.2 ^ 3 = 1}` is finite and has cardinality at most `5`.

**Literature-linked results**

- *theorem, exact match* — Proves the Delone–Nagell theorem that every monic irreducible binary cubic equation F(x, y) = 1 of negative discriminant has at most five integer solutions. (3 declarations; Bennett 2000; Evertse & Győry 2015)

**Sources**: [Smart 1998](https://doi.org/10.1017/cbo9781107359994), *The Algorithmic Resolution of Diophantine Equations*; [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Bennett 2000](https://doi.org/10.1090/s0002-9947-00-02658-1), *On the representation of unity by binary cubic forms*; [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*


### Dyadic Matrix Logarithm and Mahler Power-Series Interpolation

`PaperLib.NumberTheory.BinaryForm.DyadicMahlerSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryForm/DyadicMahlerSeries.lean) · 4 public theorems · 4 definitions · 876 lines

Flags: 1 formalization caveat

This module constructs the $2$-adic matrix logarithm $\mu = \log(I + Z)$ over $\mathbb{Q}_2$ for any finite-dimensional integer matrix perturbation $Z \in M_\iota(\mathbb{Z})$ whose powers satisfy $\|Z^k_{i, j}\|_2 \le 2^{-(k + \lfloor k / 3 \rfloor)}$ for $k \ge 1$, proves explicit $2$-adic truncation bounds for $Z \in 4 M_\iota(\mathbb{Z})$ and for $Z = 2 W$ with $W^3 \in 2 M_\iota(\mathbb{Z})$, and interpolates linear forms along arithmetic progressions $n = r + M q$ ($q \in \mathbb{N}$) by restricted power series in the Tate algebra $\mathbb{Q}_2\langle X \rangle$ whose Taylor coefficients are given by powers of $\mu$.

**Main declarations**

- `Matrix.dyadicLog`: the $2$-adic logarithm series $\sum_{k \ge 1} \frac{(-1)^{k + 1}}{k} Z^k \in M_\iota(\mathbb{Q}_2)$ of an integer matrix $Z$.
- `Matrix.dyadicLog_def`: explicit entrywise infinite-series unfolding of `Matrix.dyadicLog`.
- `Matrix.exists_isRestricted_evalAt_nat_and_coeff_dyadicLog`: Mahler falling-factorial interpolation in $\mathbb{Q}_2\langle X \rangle$ of a linear functional of $C^{r + M q}$, equating its $n$-th Taylor coefficient with $\frac{1}{n!}$ applied to $C^r \mu^n$.
- `Matrix.norm_dyadicLog_sub_le_eighth`: when $4 \mid Z_{i, j}$ entrywise, $\|(\mathrm{dyadicLog}\, Z)_{i, j} - Z_{i, j}\|_2 \le 1 / 8$.
- `Matrix.norm_half_dyadicLog_sub_le_fourth`: when $Z = 2 W$ and $2 \mid (W^3)_{i, j}$ entrywise, $\|\frac{1}{2} (\mathrm{dyadicLog}\, Z)_{i, j} - (W - W^2)_{i, j}\|_2 \le 1 / 4$.

**Literature-linked results**

- *theorem, close match* — Establishes 2-adic convergence and truncation bounds for log(I + Z) and interpolates matrix-power linear forms along arithmetic progressions by restricted power series in Q_2&lt;X>. (4 declarations; Mahler 1958; Smart 1998)

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Mahler 1958](https://doi.org/10.1515/crll.1958.199.23), *An Interpolation Series for Continuous Functions of a p-adic Variable*; [Smart 1998](https://doi.org/10.1017/cbo9781107359994), *The Algorithmic Resolution of Diophantine Equations*


### Fundamental Regions, Classical Discriminants, and Bean's Invariant for Binary Forms

`PaperLib.NumberTheory.BinaryForm.FundamentalRegion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryForm/FundamentalRegion.lean) · 56 public theorems · 8 definitions · 1,155 lines

Flags: 1 formalization caveat

This module bridges homogeneous bivariate polynomials `F : MvPolynomial (Fin 2) R` to `PaperLib.RingTheory.Polynomial.BinaryDiscriminant` and develops fundamental regions, planar Lebesgue area, Mahler's finiteness theorem, Bean's integral formula, and Bean's $(\mathbb{C}^\times \times \mathrm{GL}_2(\mathbb{R}))$-invariant $Q(F)$:

1. **Bivariate polynomial ↔ binary-form bridge**: `Polynomial.mvPolyToBinaryForm` and `Polynomial.mvPolySubst` bridge homogeneous bivariate polynomials to `Polynomial.homogenize`, `AlgebraicGeometry.evalBinaryForm`, and `Polynomial.binaryFormSubst`.
2. **Classical normalized binary-form discriminant (`Polynomial.binaryFormClassicDiscr`)**: normalizes `Polynomial.binaryFormDiscr` over a field `K` to agree with `Polynomial.discr` on `homogenize p d` and `(Matrix.projVandermonde a b).det ^ 2 = ∏_{i < j} (a_i b_j - a_j b_i)^2` on linear-form products, with $(\mathrm{GL}_1 \times \mathrm{GL}_2)$-semi-invariance and a simple-root characterization over algebraically closed characteristic-zero fields.
3. **Fundamental regions, Bean's formula, Mahler finiteness, and Bean's invariant**: defines `Polynomial.fundamentalRegion`, `Polynomial.fundamentalRegionArea`, and `Polynomial.beanInvariant`, proves the Tonelli lintegral identity, Bean's integral formula, Mahler's finiteness theorem for `3 ≤ n` with `binaryFormClassicDiscr n F ≠ 0`, exact scaling and $\mathrm{GL}_2(\mathbb{R})$ transformation laws, and degree-$3$ witnesses ($X_0^3 + X_1^3$ vs $X_0^3$).

**Main declarations**

- `Polynomial.mvPolyToBinaryForm`, `Polynomial.mvPolySubst`, `Polynomial.binaryFormClassicDiscr`.
- `Polynomial.binaryFormClassicDiscr_homogenize`, `Polynomial.binaryFormClassicDiscr_prod_linear`, `Polynomial.binaryFormClassicDiscr_prod_linear_eq_prod`, `Polynomial.binaryFormClassicDiscr_smul`, `Polynomial.binaryFormClassicDiscr_mvPolySubst`, `Polynomial.binaryFormClassicDiscr_ne_zero_iff_roots_simple`.
- `Polynomial.fundamentalRegion`, `Polynomial.fundamentalRegionArea`, `Polynomial.beanInvariant`, `Polynomial.measurableSet_fundamentalRegion`, `Polynomial.fundamentalRegion_map_ofReal`, `Polynomial.volume_fundamentalRegion_eq_lintegral`, `Polynomial.volume_fundamentalRegion_lt_top_of_integrable`, `Polynomial.fundamentalRegionArea_eq_integral_of_integrable`, `Polynomial.integrable_rpow_fundamentalRegion_of_discr_ne_zero`, `Polynomial.volume_fundamentalRegion_lt_top_of_discr_ne_zero`, `Polynomial.fundamentalRegionArea_eq_integral`, `Polynomial.volume_fundamentalRegion_smul`, `Polynomial.fundamentalRegionArea_smul`, `Polynomial.volume_fundamentalRegion_mvPolySubst`, `Polynomial.fundamentalRegionArea_mvPolySubst`, `Polynomial.beanInvariant_smul`, `Polynomial.beanInvariant_mvPolySubst`.
- `Polynomial.binaryFormClassicDiscr_fermat_cubic`, `Polynomial.volume_fundamentalRegion_fermat_cubic_lt_top`, `Polynomial.fundamentalRegionArea_fermat_cubic_pos`, `Polynomial.beanInvariant_fermat_cubic_pos`, `Polynomial.binaryFormClassicDiscr_X_zero_cube`, `Polynomial.volume_fundamentalRegion_X_zero_cube`.

**Literature-linked results**

- *theorem, exact match* — Proves GL_2-covariance of classical discriminants and area, Mahler's finiteness theorem for the area of {|F(x, y)| &lt;= 1} when Disc(F) != 0, polar integral formulas, and C^x x GL_2(R)-invariance. (56 declarations; Mahler 1933; Birch & Merriman 1972; Lewis & Mahler 1961)

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Mahler 1933](https://doi.org/10.1007/bf02393603), *Zur Approximation algebraischer Zahlen. III.: Über die mittlere Anzahl der Darstellungen grosser Zahlen durch binäre Formen*; [Birch & Merriman 1972](https://doi.org/10.1112/plms/s3-24.3.385), *Finiteness Theorems for Binary Forms with Given Discriminant*; [Kung & Rota 1984](https://doi.org/10.1090/s0273-0979-1984-15188-7), *The invariant theory of binary forms*; [Lewis & Mahler 1961](https://doi.org/10.4064/aa-6-3-333-363), *On the representation of integers by binary forms*


### Automorphism Groups, Isomorphism Cosets, and $\mathbf{D}_4$-Symmetry of Binary Forms

`PaperLib.NumberTheory.BinaryForm.ValueSet.Automorphisms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryForm/ValueSet/Automorphisms.lean) · 42 public theorems · 7 definitions · 1,197 lines

This module develops the automorphism group $\mathrm{Aut}(F, K) \le \mathrm{GL}_2(K)$ and isomorphism sets $\mathrm{Isom}(F_1 \to F_2, K)$ of binary forms of degree $d$ over a field $K$, the dihedral subgroup $\mathbf{D}_4 \le \mathrm{GL}_2(R)$, the monomial-coefficient characterization of $\mathbf{D}_4 \subseteq \mathrm{Aut}(G, K)$, and the rigidity theorem showing that for $d \ge 3$ and $G \in \mathrm{Bin}(d, \mathbb{Q})$ with $\mathbf{D}_4 \subseteq \mathrm{Aut}(G, \mathbb{Q})$, we have $\mathrm{Aut}(G, \mathbb{Q}) = \mathbf{D}_4$ (and in particular $\mathrm{Aut}(X^4 + Y^4, \mathbb{Q}) = \mathbf{D}_4$).

**Main declarations**

- `NumberTheory.BinaryFormValueSet.autGroup`: the subgroup $\mathrm{Aut}(F, K) = \{\gamma \in \mathrm{GL}_2(K) : F \circ \gamma = F\}$.
- `NumberTheory.BinaryFormValueSet.autGroup_actMatrix`: the conjugation formula $\mathrm{Aut}(F \circ \lambda, K) = \lambda^{-1} \mathrm{Aut}(F, K) \lambda$.
- `NumberTheory.BinaryFormValueSet.isomSet`: the set $\mathrm{Isom}(F_1 \to F_2, K) = \{\phi \in \mathrm{GL}_2(K) : F_1 \circ \phi = F_2\}$, with left/right coset decompositions `isomSet_eq_left_coset`, `isomSet_eq_right_coset`, `isomSet_symm_eq_left_coset`, and `isomSet_symm_eq_right_coset`.
- `NumberTheory.BinaryFormValueSet.d4A1`, `NumberTheory.BinaryFormValueSet.d4A2`, `NumberTheory.BinaryFormValueSet.d4A3`, `NumberTheory.BinaryFormValueSet.dihedralD4`: the generators and order-$8$ dihedral subgroup $\mathbf{D}_4 \le \mathrm{GL}_2(R)$.
- `NumberTheory.BinaryFormValueSet.dihedralD4_le_autGroup_iff`: coefficient characterization $\mathbf{D}_4 \subseteq \mathrm{Aut}(G, K) \iff (\forall k\ \text{odd},\ a_k = 0) \land (\forall k,\ a_k = a_{d - k})$.
- `NumberTheory.BinaryFormValueSet.autGroup_eq_dihedralD4_of_le`: for $d \ge 3$ and $G \in \mathrm{Bin}(d, \mathbb{Q})$, $\mathbf{D}_4 \subseteq \mathrm{Aut}(G, \mathbb{Q})$ implies $\mathrm{Aut}(G, \mathbb{Q}) = \mathbf{D}_4$.
- `NumberTheory.BinaryFormValueSet.autGroup_sumPowForm_four`: $\mathrm{Aut}(X^4 + Y^4, \mathbb{Q}) = \mathbf{D}_4$.

**Literature-linked results**

- *theorem, close match* — Proves coset structure of isomorphism sets, monomial characterizations of D_4-symmetric binary forms, and rigidity Aut(G, Q) = D_4 for degree d >= 3. (42 declarations; Birch & Merriman 1972; Lewis & Mahler 1961; Kung & Rota 1984)

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Birch & Merriman 1972](https://doi.org/10.1112/plms/s3-24.3.385), *Finiteness Theorems for Binary Forms with Given Discriminant*; [Lewis & Mahler 1961](https://doi.org/10.4064/aa-6-3-333-363), *On the representation of integers by binary forms*; [Kung & Rota 1984](https://doi.org/10.1090/s0273-0979-1984-15188-7), *The invariant theory of binary forms*


### Binary Forms, Matrix Action, Discriminant Nonvanishing, and Value Sets

`PaperLib.NumberTheory.BinaryForm.ValueSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryForm/ValueSet/Basic.lean) · 48 public theorems · 9 definitions · 673 lines

This module develops foundational infrastructure for binary forms of degree $d$ over commutative rings and fields, modeled as elements of `MvPolynomial.homogeneousSubmodule (Fin 2) R d`, together with evaluation on $R^2$, the right matrix action $(F \circ M)(X, Y) = F(aX + bY, cX + dY)$, discriminant nonvanishing via squarefreeness over an algebraic closure, $\mathrm{GL}_2(\mathbb{Z})$- equivalence, integral value sets $F(\mathbb{Z}^2)$, and extraordinary pairs and forms.

**Main declarations**

- `NumberTheory.BinaryFormValueSet.evalForm`: evaluation of a binary form at $(x, y) \in R^2$.
- `NumberTheory.BinaryFormValueSet.actMatrix`: right action $F \circ M$ of $M \in M_2(R)$ on binary forms of degree $d$, with `evalForm_actMatrix`, `actMatrix_one`, and `actMatrix_mul`.
- `NumberTheory.BinaryFormValueSet.coeffForm`: coefficient $a_k$ of $X^k Y^{d - k}$ for $k \in \mathrm{Fin}(d + 1)$, with `form_eq_sum_monomial` and `ext_coeffForm`.
- `NumberTheory.BinaryFormValueSet.NonzeroDiscriminant`: discriminant nonvanishing of a binary form over a field $K$, characterized via `nonzeroDiscriminant_iff_not_X_one_sq_dvd_and_separable` and shown $\mathrm{GL}_2(K)$-invariant in `nonzeroDiscriminant_actMatrix_iff`.
- `NumberTheory.BinaryFormValueSet.IsGL2ZEquiv`: equivalence of binary forms under right action by $\mathrm{GL}_2(\mathbb{Z})$.
- `NumberTheory.BinaryFormValueSet.valueSet`: the set $F(\mathbb{Z}^2)$ of values at integer pairs, with `valueSet_eq_of_isGL2ZEquiv`.
- `NumberTheory.BinaryFormValueSet.IsExtraordinaryPair`, `NumberTheory.BinaryFormValueSet.IsExtraordinaryForm`: pairs $(F_1, F_2)$ of nondegenerate binary forms with $F_1(\mathbb{Z}^2) = F_2(\mathbb{Z}^2)$ and $F_1 \not\sim_{\mathrm{GL}_2(\mathbb{Z})} F_2$.

**Literature-linked results**

- *theorem, close match* — Establishes right-action functoriality, invariance of integral value sets under GL_2(Z)-equivalence, and separability/non-degeneracy criteria. (48 declarations; Birch & Merriman 1972; Lewis & Mahler 1961; Baker 1968)

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Birch & Merriman 1972](https://doi.org/10.1112/plms/s3-24.3.385), *Finiteness Theorems for Binary Forms with Given Discriminant*; [Lewis & Mahler 1961](https://doi.org/10.4064/aa-6-3-333-363), *On the representation of integers by binary forms*; [Baker 1968](https://doi.org/10.1098/rsta.1968.0010), *Contributions to the theory of diophantine equations I. On the representation of integers by binary forms*


### Diagonal Preimage Lattices, Isomorphism Coset Coverings, and Degree-Two Sharpness

`PaperLib.NumberTheory.BinaryForm.ValueSet.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryForm/ValueSet/Reduction.lean) · 29 public theorems · 4 definitions · 634 lines

This module develops canonical diagonal matrices in $\mathrm{GL}_2(K)$, exact preimage lattice identifications and index formulas $[\mathbb{Z}^2 : L(\mathrm{diag}(a, b))] = \mathrm{den}(a)\,\mathrm{den}(b)$ for $a, b \in \mathbb{Q}$, unconditional coset-covering and automorphism-group conjugacy lemmas for binary forms, and degree-$2$ sharpness witnesses under standard Lean axioms:

- Exact preimage lattice $L(\mathrm{diag}(a, b)) = \mathrm{spanCols}(\mathrm{den}(a), 0, 0, \mathrm{den}(b))$ and index formula $[\mathbb{Z}^2 : L(\mathrm{diag}(a, b))] = \mathrm{den}(a)\,\mathrm{den}(b)$ for arbitrary $a, b \in \mathbb{Q}$, specializing to $L(\mathrm{diag}(m, k^{-1})) = \{(x_1, x_2) \in \mathbb{Z}^2 : x_2 \equiv 0 \pmod{k}\}$ of index $k$ for $m \in \mathbb{Z}$ and $k \ge 1$.
- Unconditional coset-covering equalities relating unions of preimage lattices over $\mathrm{Isom}(F_1 \to F_2, \mathbb{Q})$ to cosets of $\mathrm{Aut}(F_1, \mathbb{Q})$ and $\mathrm{Aut}(F_2, \mathbb{Q})$, together with $\mathrm{GL}_2(\mathbb{Q})$-conjugacy of automorphism groups and $\mathrm{GL}_2(\mathbb{Z})$-invariance of preimage lattices and indices.
- Degree-$2$ sharpness counterexamples demonstrating that `3 ≤ d` cannot be relaxed to `d = 2` in $\mathbf{D}_4$-rigidity or extraordinary-pair classification.

**Main declarations**

- `PaperLib.NumberTheory.BinaryForm.ValueSet.diagGL`: the diagonal matrix $\mathrm{diag}(a, b) \in \mathrm{GL}_2(K)$ for nonzero $a, b \in K$.
- `PaperLib.NumberTheory.BinaryForm.ValueSet.preimageLattice_diagonal`, `PaperLib.NumberTheory.BinaryForm.ValueSet.index_preimageLattice_diagonal`: exact identification and index formula $[\mathbb{Z}^2 : L(\mathrm{diag}(a, b))] = \mathrm{den}(a)\,\mathrm{den}(b)$.
- `PaperLib.NumberTheory.BinaryForm.ValueSet.iUnion_preimageLattice_isomSet_symm_eq_left_coset`, `PaperLib.NumberTheory.BinaryForm.ValueSet.isGL2Conjugate_autGroup_pair`: unconditional coset-covering and automorphism-conjugacy lemmas.
- `PaperLib.NumberTheory.BinaryForm.ValueSet.pythagoreanRotGL`, `PaperLib.NumberTheory.BinaryForm.ValueSet.eisensteinNormForm`, `PaperLib.NumberTheory.BinaryForm.ValueSet.subringNormForm`, `PaperLib.NumberTheory.BinaryForm.ValueSet.autGroup_sumPowForm_two_ne_dihedralD4`, `PaperLib.NumberTheory.BinaryForm.ValueSet.exists_extraordinaryPair_deg_two`: degree-$2$ sharpness witnesses and counterexamples under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proves exact diagonal sublattice index formulas [Z^2 : L(diag(a, b))] = den(a) den(b), unconditional isomSet coset covering and GL_2(Q)-conjugacy identities, GL_2(Z)-invariance, and degree-2 sharpness witnesses. (29 declarations; Birch & Merriman 1972; Lewis & Mahler 1961; Stewart 1991)

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Birch & Merriman 1972](https://doi.org/10.1112/plms/s3-24.3.385), *Finiteness Theorems for Binary Forms with Given Discriminant*; [Lewis & Mahler 1961](https://doi.org/10.4064/aa-6-3-333-363), *On the representation of integers by binary forms*; [Stewart 1991](https://doi.org/10.1090/s0894-0347-1991-1119199-x), *On the Number of Solutions of Polynomial Congruences and Thue Equations*


