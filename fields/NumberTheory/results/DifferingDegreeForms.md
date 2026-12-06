# Differing Degree Forms

Area `PaperLib.NumberTheory.DifferingDegreeForms` of DeepMind's PaperLib: 2 modules, 52 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrowningHeathBrown` | 9 | Browning--Heath-Brown Minor-Arc Subdivision for Differing-Degree Forms |
| `Defs` | 43 | Nonsingular Integer Forms, Two-Form Exponential Sums, and Torus Orthogonality |

### Browning--Heath-Brown Minor-Arc Subdivision for Differing-Degree Forms

`PaperLib.NumberTheory.DifferingDegreeForms.BrowningHeathBrown` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DifferingDegreeForms/BrowningHeathBrown.lean) · 9 public theorems · 0 definitions · 1,217 lines

This module proves the two-dimensional exponential-sum subdivision lemma of T. D. Browning and D. R. Heath-Brown (*Forms in many variables and differing degrees*, J. Eur. Math. Soc. 19 (2017), no. 2, 357--394, Lemma 6.1) for pairs of homogeneous integer polynomials $(F, G)$ of differing degrees $k > d \ge 2$ with $G$ nonsingular, together with an explicit diagonal base case, hypothesis-sharpness counterexamples, and ergonomic specializations:

- **Explicit diagonal base case** (`CircleMethod.pairBoxExpSum_subdivision_diagonal_zero_left`): when $G$ is a nondegenerate diagonal form of degree $d \ge 2$ and $\alpha_1 = 0$ ($q = 1, a = 0$), the full Browning--Heath-Brown subdivision dichotomy follows directly from coordinate factorization, Dirichlet's rational approximation theorem, and the Montgomery--Weyl inequality.
- **Hypothesis-sharpness counterexamples**:
1. `CircleMethod.not_pairExpSum_subdivision_singular_quad`: dropping nonsingularity of $G$ fails for the nonzero homogeneous quadratic $G(x) = x_0 x_1$ in $n = 5$ variables with $F = \sum x_i^3$ ($k = 3, d = 2, \kappa = 2$).
2. `CircleMethod.not_pairExpSum_subdivision_degree_one`: dropping $d \ge 2$ fails at $d = 1$ even when $G(x_0) = x_0$ satisfies `IsNonsingularIntForm 1 G` ($n = 1, k = 2, \kappa = 3/4$).
- **Main Browning--Heath-Brown subdivision theorem** (`CircleMethod.browningHeathBrown_pairBoxExpSum_subdivision`) and **specializations** (`CircleMethod.pairExpSum_subdivision`, `CircleMethod.pairBoxExpSum_subdivision_of_const`, `CircleMethod.pairExpSum_subdivision_of_const`, `CircleMethod.pairBoxExpSum_subdivision_of_norm_nsmul_le`, `CircleMethod.pairExpSum_subdivision_of_norm_nsmul_le`).

**Main declarations**

- `CircleMethod.pairBoxExpSum_subdivision_diagonal_zero_left`: explicit diagonal-$G$, $\alpha_1 = 0$ subdivision theorem.
- `CircleMethod.not_pairExpSum_subdivision_singular_quad`: singular-quadratic counterexample.
- `CircleMethod.not_pairExpSum_subdivision_degree_one`: linear-form ($d = 1$) counterexample.
- `CircleMethod.browningHeathBrown_pairBoxExpSum_subdivision`: Browning--Heath-Brown (2017), Lemma 6.1, proved via Weyl differencing, multidimensional Abel summation, symmetric-matrix geometry-of-numbers shrinking, and singular-locus counting.
- `CircleMethod.pairExpSum_subdivision`, `CircleMethod.pairBoxExpSum_subdivision_of_const`, `CircleMethod.pairExpSum_subdivision_of_const`, `CircleMethod.pairBoxExpSum_subdivision_of_norm_nsmul_le`, `CircleMethod.pairExpSum_subdivision_of_norm_nsmul_le`: symmetric-box, scaled-threshold, and unreduced major-arc corollaries.

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Davenport & Browning 2005](https://doi.org/10.1017/cbo9780511542893), *Analytic Methods for Diophantine Equations and Diophantine Inequalities*; [Browning & Heath-Brown 2017](https://doi.org/10.4171/jems/668), *Forms in many variables and differing degrees*; [Birch 1962](https://doi.org/10.1098/rspa.1962.0007), *Forms in many variables*


### Nonsingular Integer Forms, Two-Form Exponential Sums, and Torus Orthogonality

`PaperLib.NumberTheory.DifferingDegreeForms.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DifferingDegreeForms/Defs.lean) · 43 public theorems · 8 definitions · 486 lines

This module develops the foundational algebraic and harmonic-analytic objects for systems of two homogeneous integer forms $F, G \in \mathbb{Z}[X_0, \dots, X_{n-1}]$ of differing degrees studied via the two-dimensional Hardy--Littlewood circle method:

- Nonsingular homogeneous integer forms `MvPolynomial.IsNonsingularIntForm`, integer diagonal forms `MvPolynomial.diagonalIntForm`, the nonsingularity characterization for diagonal forms, and explicit positive and negative witnesses.
- The standard additive character `UnitAddCircle.stdExp` on $\mathbb{R}/\mathbb{Z}$, its group homomorphism laws, continuity, and character orthogonality with respect to Haar probability measure (`UnitAddCircle.integral_stdExp_zsmul`).
- Integer coordinate boxes `CircleMethod.intBoxFinset` and `CircleMethod.symmIntBox`, two-form exponential sums `CircleMethod.pairBoxExpSum` and `CircleMethod.pairExpSum`, the joint integer zero-counting function `CircleMethod.jointZeroCount`, and the two-dimensional torus orthogonality identity `CircleMethod.jointZeroCount_eq_integral_pairExpSum`.

**Main declarations**

- `MvPolynomial.IsNonsingularIntForm`, `MvPolynomial.IsNonsingularIntForm.ne_zero`, `MvPolynomial.IsNonsingularIntForm.totalDegree_eq`, `MvPolynomial.IsNonsingularIntForm.isAbsolutelyIrreducible_rat`: nonsingular homogeneous integer forms and their nonvanishing, total degree, and geometric irreducibility for $n \ge 3$.
- `MvPolynomial.diagonalIntForm`, `MvPolynomial.isNonsingularIntForm_diagonalIntForm`, `MvPolynomial.isNonsingularIntForm_diagonalIntForm_iff`, `MvPolynomial.isNonsingularIntForm_sum_pow`, `MvPolynomial.not_isNonsingularIntForm_X_zero_sq_fin_two`: integer diagonal forms, sharp nonsingularity criteria, and positive/singular witnesses.
- `UnitAddCircle.stdExp`, `UnitAddCircle.stdExp_coe`, `UnitAddCircle.continuous_stdExp`, `UnitAddCircle.integral_stdExp_zsmul`: additive character on `UnitAddCircle` and $1$-dimensional character orthogonality.
- `CircleMethod.intBoxFinset`, `CircleMethod.symmIntBox`, `CircleMethod.pairBoxExpSum`, `CircleMethod.pairExpSum`, `CircleMethod.jointZeroCount`, `CircleMethod.jointZeroCount_eq_integral_pairExpSum`: integer boxes, two-form exponential sums, and two-dimensional torus orthogonality.

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Browning 2009](https://doi.org/10.1007/978-3-0346-0129-0), *Quantitative Arithmetic of Projective Varieties*; [Browning & Heath-Brown 2017](https://doi.org/10.4171/jems/668), *Forms in many variables and differing degrees*; [Birch 1962](https://doi.org/10.1098/rspa.1962.0007), *Forms in many variables*; [Browning & Prendiville 2015](https://doi.org/10.1515/crelle-2014-0122), *Improvements in Birch's theorem on forms in many variables*


