# Nonconvex Proximal

Area `PaperLib.Optimization.NonconvexProximal` of DeepMind's PaperLib: 1 modules, 61 public theorems, 11 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 61 | Nonconvex $\ell_q$ and Group $\ell_{2,p}$ Proximal Operators |

### Nonconvex $\ell_q$ and Group $\ell_{2,p}$ Proximal Operators

`PaperLib.Optimization.NonconvexProximal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonconvexProximal/Basic.lean) · 61 public theorems · 11 definitions · 1,381 lines

Flags: 1 formalization caveat

This module develops closed-form global optimality theory for the nonconvex $\ell_q$ ($0 \le q < 1$) scalar proximal operator and its separable matrix element-wise $\ell_q$ and row-wise $\ell_{2,p}$ extensions:

1. **Scalar $\ell_q$ penalty and threshold constants** (`Optimization.nonconvexLqPenalty`, `Optimization.nonconvexLqJumpValue`, `Optimization.nonconvexLqThreshold`, `Optimization.nonconvexLqStationaryRoot`): the $\ell_0$-consistent penalty `x ↦ if x = 0 then 0 else |x| ^ q`, jump magnitude $c(\lambda, q) = (2\lambda(1-q))^{1/(2-q)}$, threshold $\kappa(\lambda, q) = (2-q)\lambda^{1/(2-q)}(2(1-q))^{(1-q)/(q-2)}$, and the unique upper stationary root $\varpi_q(a) > c(\lambda, q)$ solving $x - a + \lambda q x^{q-1} = 0$ for $a > \kappa(\lambda, q)$.
2. **Closed-form scalar $\ell_q$ proximal characterization** (`Optimization.nonconvexLqProxObj`, `Optimization.nonconvexLqProxSet`, `Optimization.mem_nonconvexLqProxSet_iff`, `Optimization.nonconvexLqProxSet_nonempty`): complete three-regime characterization of global minimizers of $x \mapsto \lambda \|x\|_q^q + \frac{1}{2}(x - a)^2$ across $|a| < \kappa(\lambda, q)$, $|a| = \kappa(\lambda, q)$, and $|a| > \kappa(\lambda, q)$.
3. **Matrix element-wise $\ell_q$ and vector/row-wise $\ell_{2,p}$ extensions**: `Matrix.nonconvexEntryLqPenalty`, `Matrix.nonconvexRowL2pPenalty`, `Optimization.nonconvexVecL2pProxObj`, `Optimization.mem_nonconvexVecL2pProxSet_iff`, `Matrix.isMinOn_nonconvexEntryLqProxObj_of_mem`, and `Matrix.isMinOn_nonconvexRowL2pProxObj_of_mem`.
4. **Base cases and sharpness witnesses**: exact $q = 0$ hard-thresholding and $q = 1/2$ half-thresholding specializations, together with sharpness witnesses showing failure of the proximal characterization when $\lambda < 0$ or $q \ge 1$.

**Main declarations**

- `Optimization.nonconvexLqPenalty`, `Optimization.nonconvexLqJumpValue`, `Optimization.nonconvexLqThreshold`, `Optimization.nonconvexLqStationaryRoot`, `Optimization.existsUnique_nonconvexLqRoot`.
- `Optimization.nonconvexLqProxObj`, `Optimization.nonconvexLqProxSet`, `Optimization.mem_nonconvexLqProxSet_iff`, `Optimization.nonconvexLqProxSet_nonempty`.
- `Optimization.nonconvexVecL2pProxObj`, `Optimization.nonconvexVecL2pProxSet`, `Optimization.mem_nonconvexVecL2pProxSet_iff`.
- `Matrix.nonconvexEntryLqPenalty`, `Matrix.nonconvexRowL2pPenalty`, `Matrix.nonconvexEntryLqPenalty_zero`, `Matrix.nonconvexEntryLqPenalty_one`, `Matrix.nonconvexRowL2pPenalty_zero`, `Matrix.nonconvexRowL2pPenalty_one`, `Matrix.isMinOn_nonconvexEntryLqProxObj_of_mem`, `Matrix.isMinOn_nonconvexRowL2pProxObj_of_mem`.
- `Optimization.mem_nonconvexLqProxSet_zero_iff`, `Optimization.mem_nonconvexLqProxSet_half_iff`, `Optimization.exists_nonconvexLqProxSet_empty_of_neg_lam`, `Optimization.exists_nonconvexLqProx_ne_zero_of_ge_one`.

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Chartrand 2007](https://doi.org/10.1109/lsp.2007.898300), *Exact Reconstruction of Sparse Signals via Nonconvex Minimization*; [Bolte, Sabach & Teboulle 2013](https://doi.org/10.1007/s10107-013-0701-9), *Proximal alternating linearized minimization for nonconvex and nonsmooth problems*; [Beck & Teboulle 2009](https://doi.org/10.1137/080716542), *A Fast Iterative Shrinkage-Thresholding Algorithm for Linear Inverse Problems*


