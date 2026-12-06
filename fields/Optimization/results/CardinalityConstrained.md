# Cardinality Constrained

Area `PaperLib.Optimization.CardinalityConstrained` of DeepMind's PaperLib: 1 modules, 58 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 58 | Continuous Reformulations of Cardinality-Constrained Optimization |

### Continuous Reformulations of Cardinality-Constrained Optimization

`PaperLib.Optimization.CardinalityConstrained.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/CardinalityConstrained/Basic.lean) · 58 public theorems · 8 definitions · 940 lines

This module develops reusable Layer 3 infrastructure for continuous reformulations of cardinality-constrained optimization problems $\min \{f(x) : x \in \Omega,\ \|x\|_0 \le \alpha\}$ on `EuclideanSpace ℝ ι` (Burdakov–Kanzow–Schwartz 2016; Krulikovski–Ribeiro–Sachine 2021), introducing the Hadamard complementarity set, the continuous box-simplex relaxation, the mixed-integer binary formulation (reusing `Optimization.IsBinaryVec` from `PaperLib.Optimization.IntegerProgramming.BlockFixing`), their exact feasibility and global-optimality equivalences, and the Krulikovski–Ribeiro–Sachine active-cardinality characterization of local minimizers.

**Main declarations**

- `Optimization.hadamardProd`, `Optimization.hadamardZeroSet`, `Optimization.continuous_hadamardProd`, `Optimization.isClosed_hadamardZeroSet`, `Optimization.not_convex_hadamardZeroSet`, `Optimization.not_convex_hadamardZeroSet_fin2`: coordinatewise Hadamard product on `EuclideanSpace ℝ ι`, its closed nonconvex zero set `{(x, y) | x ∘ y = 0}`, and general and explicit `Fin 2` non-convexity witnesses.
- `Optimization.cardFeasibleSet`, `Optimization.isClosed_setOf_l0Norm_le`, `Optimization.isClosed_cardFeasibleSet`, `Optimization.isCompact_cardFeasibleSet`: cardinality-constrained feasible set $\{x \in \Omega : \|x\|_0 \le \alpha\}$ and its closedness and compactness properties.
- `Optimization.cardRelaxAuxSet`, `Optimization.cardRelaxBaseSet`, `Optimization.cardRelaxFeasibleSet`, `Optimization.cardBinaryFeasibleSet`, `Optimization.cardIndicatorAux`: auxiliary polyhedral set $\{y \in [0, 1]^\iota : \sum_i y_i \ge |\iota| - \alpha\}$, base product set, continuous relaxed feasible set, binary feasible set, canonical support-complement indicator vector, and their closedness, convexity, and compactness properties.
- `Optimization.l0Norm_le_of_mem_cardRelaxFeasibleSet`, `Optimization.mem_cardBinaryFeasibleSet_cardIndicatorAux`, `Optimization.mem_cardFeasibleSet_iff_exists_mem_cardRelaxFeasibleSet`, `Optimization.mem_cardFeasibleSet_iff_exists_mem_cardBinaryFeasibleSet`, `Optimization.isMinOn_cardRelaxFeasibleSet_iff`, `Optimization.isMinOn_cardFeasibleSet_iff_exists_isMinOn_cardRelaxFeasibleSet`: exact feasibility and global-minimizer equivalence between the cardinality-constrained problem, its binary reformulation, and its continuous relaxation.
- `Optimization.hadamardProd_eq_zero_iff_add_le_one_of_isBinaryVec`, `Optimization.inner_eq_zero_iff_hadamardProd_eq_zero`: linearized binary-MIP equivalence $x \circ y = 0 \iff x + y \le \mathbf{1}$ on $[0, 1]^\iota$ and inner-product characterization $\langle x, y \rangle = 0 \iff x \circ y = 0$ on nonnegative vectors.
- `Optimization.eq_cardIndicatorAux_of_l0Norm_eq`, `Optimization.isLocalMinOn_cardFeasibleSet_of_isLocalMinOn_cardRelaxFeasibleSet`, `Optimization.exists_ne_isLocalMinOn_cardRelaxFeasibleSet_of_l0Norm_lt`, `Optimization.l0Norm_eq_iff_unique_isLocalMinOn_cardRelaxFeasibleSet`, `Optimization.cardRelaxFeasibleSet_localMin_active_iff`: Krulikovski–Ribeiro–Sachine active-cardinality local-minimizer theorem characterizing $\|x\|_0 = \alpha$ by uniqueness of the local-minimizer auxiliary partner $y$.
- `Optimization.exists_fin_two_active_cardRelax_witness`, `Optimization.exists_fin_three_inactive_binary_cardRelax_witness`, `Optimization.exists_fin_two_card_lt_alpha_sharpness_witness`: concrete `Fin 2` and `Fin 3` witnesses illustrating active uniqueness, inactive non-uniqueness with a binary partner, and sharpness of the hypothesis $\alpha \le |\iota|$.

**Sources**: [Burdakov, Kanzow & Schwartz 2016](https://doi.org/10.1137/140978077), *Mathematical Programs with Cardinality Constraints: Reformulation by Complementarity-Type Conditions and a Regularization Method*; [Beck & Eldar 2013](https://doi.org/10.1137/120869778), *Sparsity Constrained Nonlinear Optimization: Optimality Conditions and Algorithms*; [Bertsimas & Shioda 2007](https://doi.org/10.1007/s10589-007-9126-9), *Algorithm for cardinality-constrained quadratic optimization*; [Luo, Pang & Ralph 1996](https://doi.org/10.1017/cbo9780511983658), *Mathematical Programs with Equilibrium Constraints*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


