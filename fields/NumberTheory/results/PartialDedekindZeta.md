# Partial Dedekind Zeta

Area `PaperLib.NumberTheory.PartialDedekindZeta` of DeepMind's PaperLib: 2 modules, 85 public theorems, 13 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 59 | Partial Dedekind Zeta Functions, Quadratic Ideal-Basis Matrices, and Weight-$4$ Dedekind Sums |
| `RealQuadraticZeta` | 26 | Lang's Partial Zeta Formula and the Siegel–Zagier Formula at $s = -1$ |

### Partial Dedekind Zeta Functions, Quadratic Ideal-Basis Matrices, and Weight-$4$ Dedekind Sums

`PaperLib.NumberTheory.PartialDedekindZeta.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PartialDedekindZeta/Defs.lean) · 59 public theorems · 6 definitions · 947 lines

This module develops the meromorphic partial Dedekind zeta function $\zeta_K(s, A)$ of an ideal class $A \in \mathrm{Cl}(\mathcal{O}_K)$ of an arbitrary number field $K$, intrinsic quadratic conjugation and Lang's trace formulas for the multiplication matrix $M_\varepsilon(r_1, r_2)$ on a $\mathbb{Z}$-basis of an ideal in a quadratic number field, and closed-form rational evaluations of the weight-$4$ Apostol–Carlitz generalized Dedekind sums $s_{1,3}(\pm 1, m)$ and $s_{2,2}(\pm 1, m)$ under standard Lean axioms.

**Main declarations**

- `NumberField.partialDedekindZetaC`, `NumberField.partialDedekindZetaC_def`, `NumberField.meromorphicNFOn_partialDedekindZetaC`, `NumberField.meromorphic_partialDedekindZetaC`, `NumberField.rayClassCoeff_one_apply`, `NumberField.partialDedekindZetaC_eq_sum_heckeLFunctionC`, `NumberField.analyticOnNhd_partialDedekindZetaC_compl_one`, `NumberField.analyticAt_partialDedekindZetaC`, `NumberField.partialDedekindZetaC_eq_LSeries`, `NumberField.sum_partialDedekindZetaC_eq_dedekindZetaC`, `NumberField.partialDedekindZetaC_of_subsingleton`, `NumberField.partialDedekindZetaC_map_ringEquiv`, `NumberField.partialDedekindZetaC_inv_of_finrank_eq_two`: meromorphic continuation, Hecke character decomposition, holomorphicity on $\mathbb{C} \setminus \{1\}$, class summation, and quadratic class-inversion symmetry $\zeta_K(s, A^{-1}) = \zeta_K(s, A)$.
- `NumberField.quadraticTraceConj`, `NumberField.quadraticTraceConj_eq_quadraticConj`, `NumberField.quadraticBasisDelta`, `NumberField.quadraticTraceConj_quadraticBasisDelta`, `NumberField.trace_quadraticBasisDelta`, `NumberField.quadraticBasisDelta_ne_zero`, `NumberField.map_quadraticBasisDelta_ne_zero`, `NumberField.unitBasisMatrix`, `NumberField.unitBasisMatrix_zero_zero_eq_trace`, `NumberField.unitBasisMatrix_zero_one_eq_trace`, `NumberField.unitBasisMatrix_one_zero_eq_trace`, `NumberField.unitBasisMatrix_one_one_eq_trace`, `NumberField.det_unitBasisMatrix_eq_norm`, `NumberField.trace_unitBasisMatrix_eq_trace`, `NumberField.mul_offDiag_unitBasisMatrix_ne_zero`: presentation-free trace conjugation, skew-conjugate determinant $\delta(r_1, r_2)$, multiplication matrix $M_\varepsilon(r_1, r_2)$, Lang's trace formulas, norm/trace identities, and off-diagonal nonvanishing.
- `GaussSum.apostolCarlitzDedekindSum_one_three_one`, `GaussSum.apostolCarlitzDedekindSum_one_three_neg_one`, `GaussSum.apostolCarlitzDedekindSum_two_two_one`, `GaussSum.apostolCarlitzDedekindSum_two_two_neg_one`, `GaussSum.apostolDedekindSum_three_one`, `GaussSum.apostolDedekindSum_three_neg_one`: closed-form evaluations of $s_{1,3}(\pm 1, m)$, $s_{2,2}(\pm 1, m)$, and $s_3(\pm 1, m)$.

**Literature-linked results**

- *theorem, close match* — Hecke L-function decomposition, meromorphic continuation, Dirichlet series convergence, quadratic class-inversion symmetry of partial Dedekind zeta functions, and weight-4 Apostol-Carlitz Dedekind sum evaluations. (59 declarations; Shintani 1976; Zagier 1975; Siegel, Chandrasekharan & Maaß 1979)

**Sources**: [Shintani 1976](https://doi.org/10.15083/0002015340), *On evaluation of zeta functions of totally real algebraic number fields at non-positive integers*; [Zagier 1975](https://doi.org/10.1007/bf01343950), *A Kronecker limit formula for real quadratic fields*; [Siegel, Chandrasekharan & Maaß 1979](https://doi.org/10.1007/978-3-642-61867-3_7), *Berechnung von Zetafunktionen an ganzzahligen Stellen*; [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*


### Lang's Partial Zeta Formula and the Siegel–Zagier Formula at $s = -1$

`PaperLib.NumberTheory.PartialDedekindZeta.RealQuadraticZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PartialDedekindZeta/RealQuadraticZeta.lean) · 26 public theorems · 7 definitions · 1,420 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module defines H. Lang's rational partial-zeta expression `NumberField.langPartialZetaFormula` and the Siegel–Zagier divisor sum `NumberField.siegelZagierZetaFormula` for real quadratic number fields at $s = -1$, proves their unconditional symmetries, $\mathbb{Q}(\sqrt{2})$ evaluation, and normalization-sharpness counterexample under standard Lean axioms, proves the Siegel–Zagier divisor-sum formula `NumberField.dedekindZetaC_neg_one_eq_siegel_zagier` and its rational, class-sum, and even-discriminant consequences directly under standard Lean axioms via Zagier's reduced-form Shintani cone zeta decomposition, states H. Lang's (1968) partial zeta megatheorem, and derives its direct-class, rationality, and class-number-one `@[megatheorem_corollary]` consequences.

**Megatheorems (literature results taken as axioms)**

- `partialDedekindZetaC_neg_one_eq_lang` — Lang's real quadratic partial zeta formula at $s = -1$ [Lang 1968]

**Main declarations**

- `NumberField.realSignRat`, `NumberField.realSignRat_def`, `NumberField.realSignRat_of_pos`, `NumberField.realSignRat_of_neg`, `NumberField.realSignRat_zero`, `NumberField.realSignRat_neg`, `NumberField.cast_realSignRat`: rational sign function on $\mathbb{R}$.
- `NumberField.langPartialZetaFormula`, `NumberField.langPartialZetaFormula_def`, `NumberField.siegelZagierZetaFormula`, `NumberField.siegelZagierZetaFormula_def`, `NumberField.siegelZagierZetaFormula_eq_sum_Icc`, `NumberField.siegelZagierZetaFormula_four_mul`, `NumberField.siegelZagierZetaFormula_four_mul_eq_sum_Icc`: Lang's partial zeta invariant $\mathcal{L}_K(\iota, \varepsilon, \mathfrak{a}, b) \in \mathbb{Q}$ and Siegel–Zagier's divisor sum $\mathcal{Z}(D) \in \mathbb{Q}$ with bounded `Finset.Icc` and $D = 4d$ reductions.
- `NumberField.langPartialZetaFormula_neg_unit`, `NumberField.langPartialZetaFormula_inv_unit`, `NumberField.siegelZagierZetaFormula_eight`, `NumberField.sqrtTwoRealEmbedding`, `NumberField.sqrtTwoRealEmbedding_apply`, `NumberField.sqrtTwoFundUnit`, `NumberField.sqrtTwoUnitIdealBasis`, `NumberField.closure_sqrtTwoFundUnit_sup_torsion_eq_top`, `NumberField.one_lt_abs_sqrtTwoRealEmbedding_sqrtTwoFundUnit`, `NumberField.langPartialZetaFormula_sqrt_two_eq_one_div_twelve`, `NumberField.not_forall_eq_langPartialZetaFormula_without_abs_gt_one`: torsion-sign invariance, unit-inversion antisymmetry, $D = 8$ ($\mathbb{Q}(\sqrt{2})$) witness and agreement $\mathcal{L} = \mathcal{Z}(8) = 1/12$, and sharpness of $|\iota(\varepsilon)| > 1$, all proved under standard Lean axioms.
- `NumberField.partialDedekindZetaC_neg_one_eq_lang`: canonical megatheorem for Lang's real quadratic partial zeta formula $\zeta_K(-1, A) = \mathcal{L}_K(\iota, \varepsilon, \mathfrak{a}, b)$.
- `NumberField.partialDedekindZetaC_neg_one_of_mk0_eq`, `NumberField.exists_rat_partialDedekindZetaC_neg_one`: `@[megatheorem_corollary]` direct-class formula for $\mathfrak{a} \in A$ and rationality $\zeta_K(-1, A) \in \mathbb{Q}$.
- `NumberField.dedekindZetaC_neg_one_eq_siegel_zagier`, `NumberField.dedekindZetaC_neg_one_eq_siegelZagierZetaFormula`, `NumberField.sum_partialDedekindZetaC_neg_one_eq_siegel_zagier`, `NumberField.dedekindZetaC_neg_one_of_discr_eq_four_mul`: Siegel–Zagier divisor-sum formula $\zeta_K(-1) = \mathcal{Z}(D)$ and its rational, class-group summation, and $D = 4d$ specializations, proved under standard Lean axioms.
- `NumberField.langPartialZetaFormula_eq_siegelZagierZetaFormula_of_subsingleton`: `@[megatheorem_corollary]` class-number-one equality $\mathcal{L}_K = \mathcal{Z}(D)$.

**Literature-linked results**

- *theorem, exact match* — Heinrich Lang's (1968) closed formula expressing the partial Dedekind zeta value zeta_K(-1, A) of a real quadratic field K in terms of generalized Dedekind sums attached to the fundamental unit and an ideal basis. (1 declaration; Lang 1968)
- *theorem, exact match* — The Siegel-Zagier formula expressing zeta_K(-1) for a real quadratic field K of discriminant D as (1/60) times the finite sum of sigma_1((D - b^2)/4) over |b| &lt; sqrt(D) with b^2 = D (mod 4), proved under standard Lean axioms via Zagier's reduced-form Shintani cone zeta decomposition. (1 declaration; Siegel, Chandrasekharan & Maaß 1979; Zagier 1975; Cohen 1975; Zagier 1981)
- *theorem, close match* — Unit-orientation invariance, direct-class inversion, rationality of zeta_K(-1, A), class-group summation to the Siegel-Zagier formula, and the explicit evaluation zeta_{Q(sqrt 2)}(-1) = 1/12. (25 declarations; Lang 1968; Siegel, Chandrasekharan & Maaß 1979; Zagier 1975; Cohen 1975)

**Sources**: [Lang 1968](https://doi.org/10.1515/crll.1968.233.123), *Über eine Gattung elementar-arithmetischer Klasseninvarianten reell-quadratischer Zahlkörper*; [Siegel, Chandrasekharan & Maaß 1979](https://doi.org/10.1007/978-3-642-61867-3_7), *Berechnung von Zetafunktionen an ganzzahligen Stellen*; [Zagier 1975](https://doi.org/10.1007/bf01343950), *A Kronecker limit formula for real quadratic fields*; [Cohen 1975](https://doi.org/10.1007/bf01436180), *Sums involving the values at negative integers of L-functions of quadratic characters*; [Zagier 1981](https://doi.org/10.1007/978-3-642-61829-1), *Zetafunktionen und quadratische Körper*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


