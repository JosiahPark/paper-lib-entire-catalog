# Lason Nullstellensatz

Area `PaperLib.Combinatorics.LasonNullstellensatz` of DeepMind's PaperLib: 1 modules, 18 public theorems, 2 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LasonNullstellensatz` | 18 | Lasoń's Generalized Combinatorial Nullstellensatz |

### Lasoń's Generalized Combinatorial Nullstellensatz

`PaperLib.Combinatorics.LasonNullstellensatz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LasonNullstellensatz.lean) · 18 public theorems · 2 definitions · 505 lines

This module formalizes Michał Lasoń's 2010 generalization of Alon's Combinatorial Nullstellensatz. Whereas Alon's theorem requires the monomial exponent `t : σ →₀ ℕ` with nonzero coefficient in `f : MvPolynomial σ R` to achieve the full total degree `f.totalDegree`, Lasoń observed that it suffices for `t` to be *maximal* in the support of `f` under the coordinatewise partial order on exponents (`t ≤ u`).

**Main declarations**

- `MvPolynomial.IsMaximalMonomial`, `MvPolynomial.isMaximalMonomial_def`, `MvPolynomial.isMaximalMonomial_iff`, `MvPolynomial.isMaximalMonomial_iff_mem_support`: coordinatewise maximality of an exponent `t : σ →₀ ℕ` in the support of `f`.
- `MvPolynomial.IsMaximalMonomial.coeff_ne_zero`, `MvPolynomial.IsMaximalMonomial.eq_of_le`, `MvPolynomial.IsMaximalMonomial.coeff_eq_zero_of_lt`, `MvPolynomial.IsMaximalMonomial.ne_zero`: basic projection and vanishing lemmas for maximal monomials.
- `MvPolynomial.isMaximalMonomial_of_totalDegree_eq`: any nonzero monomial attaining `f.totalDegree` is maximal.
- `MvPolynomial.isMaximalMonomial_rename_equiv`: invariance of `IsMaximalMonomial` under variable equivalences.
- `MvPolynomial.exists_eval_ne_zero_of_isMaximalMonomial`: **Lasoń's Generalized Combinatorial Nullstellensatz**: if `R` is an integral domain, `σ` is finite, `f.IsMaximalMonomial t`, and `t i < #(S i)` for every `i : σ`, then there exists `x : σ → R` with `x i ∈ S i` for all `i` and `eval x f ≠ 0`.
- `MvPolynomial.not_isMaximalMonomial_of_eval_eq_zero`: vanishing contrapositive of Lasoń's theorem.
- `MvPolynomial.exists_eval_ne_zero_of_totalDegree_eq`: recovery of Alon's Combinatorial Nullstellensatz as an immediate corollary.
- `MvPolynomial.isMaximalMonomial_finTwo_witness`, `MvPolynomial.totalDegree_finTwo_witness`, `MvPolynomial.exists_eval_ne_zero_finTwo_witness`, `MvPolynomial.not_isMaximalMonomial_finOne_witness`, `MvPolynomial.isMaximalMonomial_finOne_sharpness_witness`, `MvPolynomial.eval_eq_zero_finOne_witness`: concrete non-vacuity and sharpness witnesses separating Lasoń's theorem from Alon's criterion and demonstrating necessity of both maximality and the strict grid-size bound `t i < #(S i)`.

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Lasoń 2010](https://doi.org/10.37236/481), *A Generalization of Combinatorial Nullstellensatz*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*


