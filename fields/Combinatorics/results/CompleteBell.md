# Complete Bell

Area `PaperLib.Combinatorics.CompleteBell` of DeepMind's PaperLib: 1 modules, 18 public theorems, 2 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Symmetric` | 18 | Universal Complete Bell Polynomials, Power Sums, and Multiplicative Series |

### Universal Complete Bell Polynomials, Power Sums, and Multiplicative Series

`PaperLib.Combinatorics.CompleteBell.Symmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CompleteBell/Symmetric.lean) · 18 public theorems · 2 definitions · 334 lines

This module develops the universal polynomial and symmetric-function realizations of the complete exponential Bell polynomials together with the multiplicative generating series theorem:

1. **Universal complete Bell polynomials (`Combinatorics.CompleteBell.completeBellUniversal`)**: realizes $Y_n$ in $\mathbb{Z}[X_0, X_1, \dots]$ as a weighted-homogeneous polynomial of weight $n$ for weight $\mathrm{id} : \mathbb{N} \to \mathbb{N}$, specializing universally to `completeBellPoly n b` for any sequence `b : ℕ → R` over any commutative ring `R`.
2. **Power-sum specialization (`Combinatorics.CompleteBell.completeBellPowerSum`)**: substitutes $b_k = a_k p_k$ into $Y_n$ to obtain symmetric homogeneous polynomials of degree $n$ in `TauCeti.symmetricHomogeneousSubmodule (Fin m) R n`, compatible with evaluation and ring maps.
3. **Multiplicative generating series (`Combinatorics.CompleteBell.prod_rescale_eq_completeBellSeries`)**: over any commutative $\mathbb{Q}$-algebra `R`, proves that for any $G \in R[\![X]\!]$ with $G(0) = 1$ and $\log G = \sum_{k \ge 1} \frac{a_k}{k!} X^k$ and any finite family $(x_i)_{i \in \iota}$, $$\prod_{i \in \iota} G(x_i X) = \sum_{n \ge 0} \frac{Y_n\bigl(k \mapsto a_k \sum_{i \in \iota} x_i^k\bigr)}{n!} X^n,$$ along with its polynomial-ring power-sum EGF `Combinatorics.CompleteBell.exp_subst_expLogCoeffSeries_powerSum` and concrete non-vacuity witnesses.

**Main declarations**

- `Combinatorics.CompleteBell.completeBellUniversal`, `completeBellUniversal_def`, `completeBellUniversal_zero`, `aeval_completeBellUniversal`, `isWeightedHomogeneous_completeBellUniversal`: universal complete Bell polynomial in `MvPolynomial ℕ ℤ`.
- `Combinatorics.CompleteBell.completeBellPowerSum`, `completeBellPowerSum_def`, `completeBellPowerSum_zero`, `isSymmetric_completeBellPowerSum`, `isHomogeneous_completeBellPowerSum`, `mem_symmetricHomogeneousSubmodule_completeBellPowerSum`, `aeval_completeBellPowerSum`, `eval_completeBellPowerSum`, `map_completeBellPowerSum`: symmetric homogeneous power-sum specialization.
- `Combinatorics.CompleteBell.prod_rescale_eq_completeBellSeries`, `Combinatorics.CompleteBell.factorial_mul_coeff_prod_rescale`, `Combinatorics.CompleteBell.exp_subst_expLogCoeffSeries_powerSum`, `Combinatorics.CompleteBell.prod_rescale_X_eq_completeBellPowerSumSeries`: multiplicative generating series theorem and polynomial-ring power-sum specialization.
- `Combinatorics.CompleteBell.completeBellPoly_const_one_four`, `Combinatorics.CompleteBell.completeBellUniversal_four_ne_zero`: concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Newton-Waring determinant/Bell-polynomial identities expressing elementary and complete homogeneous symmetric polynomials in terms of power sums. (18 declarations; Bell 1934; Cvijović 2011; Rota 1964)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Bell 1934](https://doi.org/10.2307/1968431), *Exponential Polynomials*; [Cvijović 2011](https://doi.org/10.1016/j.aml.2011.03.043), *New identities for the partial Bell polynomials*; [Rota 1964](https://doi.org/10.1080/00029890.1964.11992270), *The Number of Partitions of a Set*


