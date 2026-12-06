# Quantum Query

Area `PaperLib.Computability.QuantumQuery` of DeepMind's PaperLib: 17 modules, 426 public theorems, 148 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Adaptive` | 35 | Discrete $L_p$ Spaces and Coherent Adaptive Composition of Quantum Query Algorithms |
| `AdaptiveLasVegas` | 81 | Canonical Bit-Flip Quantum Queries and Adaptive Las Vegas Compilation |
| `AmplitudeEstimation` | 8 | Brassard–Høyer–Mosca–Tapp Quantum Amplitude Estimation |
| `Basic` | 92 | Heinrich's Quantum Query Model for Numerical Problems |
| `ComparisonSorting` | 10 | Høyer–Neerbek–Shi Quantum Comparison-Sorting Lower Bound |
| `Composition` | 35 | Composition, Reduction, and Median Amplification in Heinrich's Quantum Query Model |
| `ControlledGrover` | 23 | Controlled-Query Architecture and Work-Space Grover Evolution |
| `CriticalSummation` | 1 | Critical $L_2$ Discrete Quantum Summation Upper Bound |
| `DiscreteAdversary` | 8 | Weighted and Bipartite Ambainis Quantum Adversary Lower Bounds |
| `ExpectedGroverSearch` | 6 | Expected-Time Unknown-Count Quantum Search (Boyer–Brassard–Høyer–Tapp) |
| `Grover` | 15 | Randomized Grover Search and Multi-Element Finding |
| `PartialBitQuery` | 43 | Partial-Function Bit-Query Quantum Complexity and Oracle Simulations |
| `PhaseEstimation` | 19 | Quantum Fourier Transform, Grover Rotation Algebra, and Phase-Estimation Kernel |
| `ShellDecomposition` | 37 | Dyadic Shell Decomposition and Heavy-Element Evaluation for Quantum Summation |
| `SubquadraticSummation` | 1 | Heinrich's Subquadratic $L_p$ ($1 \le p < 2$) Discrete Quantum Summation Upper Bound |
| `SummationLower` | 5 | Quantum Query Lower Bounds for Discrete $L_p$ Summation |
| `SummationUpper` | 7 | Heinrich's Discrete $L_p$ Quantum Summation Upper Bounds ($2 < p \le \infty$ and Core Reductions) |

### Discrete $L_p$ Spaces and Coherent Adaptive Composition of Quantum Query Algorithms

`PaperLib.Computability.QuantumQuery.Adaptive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/Adaptive.lean) · 35 public theorems · 9 definitions · 744 lines

Flags: 1 formalization caveat

This module provides two foundational building blocks for quantum query algorithms on finite function classes in Heinrich's information-based complexity model:

1. Normalized discrete $L_p^{\mathcal{N}}$ norms, unit balls, and arithmetic mean summation (`discreteLpNorm`, `discreteLpBall`, `meanSum`), with monotonicity for $0 < p_1 \le p_2 \le \infty$.
2. Coherent deferred-measurement adaptive composition (`composeAdaptive`) combining a stage-1 single-measurement quantum algorithm with an outcome-indexed family of stage-2 algorithms sharing the same query oracle into a single-measurement quantum algorithm with additive query complexity and exact conditional output law.

**Main declarations**

- `QuantumQuery.discreteLpNorm`, `QuantumQuery.discreteLpBall`, `QuantumQuery.meanSum`: normalized discrete $L_p$ norm, unit ball, and arithmetic mean functional on a finite nonempty set, with `discreteLpNorm_mono`, `discreteLpBall_anti`, `abs_meanSum_le_discreteLpNorm`, and `abs_apply_le_of_mem_discreteLpBall`.
- `QuantumQuery.controlledRight`, `QuantumQuery.extendQuery`, `QuantumQuery.extendStateEquiv`, `QuantumQuery.castQubitHilbert`: unitary tensor/control and query-extension primitives.
- `QuantumQuery.composeAdaptive`, `QuantumQuery.composeAdaptive_query`, `QuantumQuery.composeAdaptive_numQueries`, `QuantumQuery.composeAdaptive_prob`, `QuantumQuery.composeAdaptive_prob_fintype`: coherent single-measurement adaptive composition.

**Literature-linked results**

- *theorem, close match* — Monotonicity, homogeneity, L_p ball antitone inclusions, and mean-to-L_p domination inequalities for discrete L_p spaces. (21 declarations; Heinrich 2002)
- *theorem, close match* — Additive query complexity and exact conditional output probability law for coherent adaptive composition of single-measurement quantum query algorithms. (14 declarations; Heinrich 2003)

**Sources**: [Heinrich 2002](https://doi.org/10.1006/jcom.2001.0629), *Quantum Summation with an Application to Integration*; [Heinrich 2003](https://doi.org/10.1016/s0885-064x(02)00008-0), *Quantum integration in Sobolev classes*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*


### Canonical Bit-Flip Quantum Queries and Adaptive Las Vegas Compilation

`PaperLib.Computability.QuantumQuery.AdaptiveLasVegas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/AdaptiveLasVegas.lean) · 81 public theorems · 36 definitions · 1,477 lines

This module develops the canonical boolean bit-flip quantum query family `stdBitQuery`, single-measurement simulation combinators (`extendAncilla`, `liftExtend`, `padDummyQueries`, `simulateMap`, `simulateXor`), quantum compilation of deterministic and randomized classical decision trees (`ofDTree`, `ofRandDTree`), and finite-branching adaptive expected-time quantum query algorithms (`AdaptiveQuantumAlg`) with Markov truncation (`toBoundedSingleAlgRel`, `toBoundedSingleAlg`) under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`extendQuery_zero`, `extendQuery_m'`, `extendQuery_m''`, `extendQuery_Z`, `extendQuery_τ`, `extendQuery_β`, `extendQuery_extendQuery`, `QuantumAlgorithm.recastQuery`, `QuantumAlgorithm.recastQuery_query`, `QuantumAlgorithm.recastQuery_numQueries`, `QuantumAlgorithm.recastQuery_prob`, `QuantumAlgorithm.recastNumQueries`, `QuantumAlgorithm.recastNumQueries_query`, `QuantumAlgorithm.recastNumQueries_numQueries`, `QuantumAlgorithm.recastNumQueries_prob`, `QuantumAlgorithm.extendAncilla`, `QuantumAlgorithm.extendAncilla_query`, `QuantumAlgorithm.extendAncilla_numQueries`, `QuantumAlgorithm.extendAncilla_prob`, `QuantumAlgorithm.liftExtend`, `QuantumAlgorithm.liftExtend_query`, `QuantumAlgorithm.liftExtend_numQueries`, `QuantumAlgorithm.liftExtend_prob`, `stdBitQuery`, `stdBitQuery_m`, `stdBitQuery_m'`, `stdBitQuery_m''`, `stdBitQuery_β`, `val_stdBitQuery_β`, `bhmtQuery_eq_extendQuery_stdBitQuery`, `QuantumAlgorithm.padDummyQueries`, `QuantumAlgorithm.padDummyQueries_query`, `QuantumAlgorithm.padDummyQueries_numQueries`, `QuantumAlgorithm.padDummyQueries_prob`, `QuantumAlgorithm.simulateMap`, `QuantumAlgorithm.simulateMap_query`, `QuantumAlgorithm.simulateMap_numQueries`, `QuantumAlgorithm.simulateMap_prob`, `QuantumAlgorithm.simulateXor`, `QuantumAlgorithm.simulateXor_query` …

**Literature-linked results**

- *theorem, close match* — Probability, expectation, simulation laws, and Markov truncation converting expected-time Las Vegas quantum algorithms to bounded-error single-measurement algorithms. (45 declarations; Boyer, Brassard, Høyer & Tapp 1998)
- *theorem, close match* — Query-count and output-distribution preservation under ancilla extension, domain pullback, XOR simulation, and quantum compilation of classical decision trees. (36 declarations; Heinrich 2002)

**Sources**: [Boyer, Brassard, Høyer & Tapp 1998](https://doi.org/10.1002/(sici)1521-3978(199806)46:4/5<493::aid-prop493>3.0.co;2-p), *Tight Bounds on Quantum Searching*; [Heinrich 2002](https://doi.org/10.1006/jcom.2001.0629), *Quantum Summation with an Application to Integration*; [Buhrman & de Wolf 2002](https://doi.org/10.1016/s0304-3975(01)00144-x), *Complexity measures and decision tree complexity: a survey*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*


### Brassard–Høyer–Mosca–Tapp Quantum Amplitude Estimation

`PaperLib.Computability.QuantumQuery.AmplitudeEstimation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/AmplitudeEstimation.lean) · 8 public theorems · 1 definitions · 768 lines

Flags: 1 formalization caveat

This module constructs Brassard–Høyer–Mosca–Tapp (2000) quantum amplitude estimation as a single-measurement `QuantumQuery.QuantumAlgorithm` in Heinrich's quantum query model, and derives sharp upper bounds on `meanSum` for `[0, 1]`-valued, nonnegative bounded, and symmetric bounded functions.

**Main declarations**

- `QuantumQuery.qftInvPrefixUnitary`: embedding of the inverse $M$-point Quantum Fourier Transform into `EuclideanSpace ℂ (Fin (2 ^ t))` on the prefix `j < M`.
- `QuantumQuery.bhmt_circuit_exists`: exact $(4M - 2)$-query BHMT amplitude-estimation circuit realizing the Dirichlet-kernel measurement probabilities on `Fin M`.
- `QuantumQuery.amplitudeEstimation_unitInterval`: BHMT theorem for $[0, 1]$-valued functions with error $2\pi \sqrt{S_\iota(f)} / M + \pi^2 / M^2 + 2^{-m^*}$ and probability $\ge 8 / \pi^2$.
- `QuantumQuery.amplitudeEstimation_nonneg_bounded`: scaled BHMT bound for $0 \le f \le B$.
- `QuantumQuery.minQueryErrorStd_meanSum_bounded_le`: $262 B / n$ quantum summation upper bound on $\{f : \iota \to \mathbb{R} \mid \forall x, |f(x)| \le B\}$ for all $n \ge 1$.
- `QuantumQuery.minQueryErrorStd_meanSum_discreteLpBall_top_le`: specialization to the discrete $L_\infty$ unit ball `discreteLpBall ⊤`.

**Literature-linked results**

- *theorem, close match* — Existence of the (4M - 2)-query Brassard-Høyer-Mosca-Tapp quantum amplitude estimation circuit and its 8 / π^2 success-probability bounds on [0, 1]-valued and bounded nonnegative functions. (6 declarations; Brassard, Høyer, Mosca & Tapp 2002)
- *theorem, close match* — O(B / n) worst-case quantum query error upper bounds for arithmetic mean summation on uniformly bounded classes and the discrete L_∞ unit ball. (2 declarations; Heinrich 2002)

**Sources**: [Brassard, Høyer, Mosca & Tapp 2002](https://doi.org/10.1090/conm/305/05215), *Quantum amplitude amplification and estimation*; [Heinrich 2002](https://doi.org/10.1006/jcom.2001.0629), *Quantum Summation with an Application to Integration*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*


### Heinrich's Quantum Query Model for Numerical Problems

`PaperLib.Computability.QuantumQuery.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/Basic.lean) · 92 public theorems · 33 definitions · 1,466 lines

This module formalizes Heinrich's quantum query model for information-based complexity: the $m$-qubit Hilbert space `QuantumQuery.QubitHilbert`, the register-splitting bijection `QuantumQuery.registerEquiv`, bundled quantum queries `QuantumQuery` with their unitary oracle operators `QuantumQuery.unitary` and modular-negation inversion `QuantumQuery.negXRegisterUnitary`, single-measurement quantum algorithms `QuantumQuery.QuantumAlgorithm`, their output probability distributions `QuantumQuery.QuantumAlgorithm.prob`, and the $n$-th minimal worst-case quantum query error `QuantumQuery.minQueryError` and `QuantumQuery.minQueryErrorStd` valued in $\mathbb{R}_{\ge 0}^\infty$.

**Main declarations**

- `QuantumQuery.QubitHilbert`: $2^m$-dimensional complex Hilbert space of an $m$-qubit system.
- `QuantumQuery.registerEquiv`: explicit register-splitting bijection $\mathrm{Fin}(2^m) \simeq \mathrm{Fin}(2^{m'}) \times \mathrm{Fin}(2^{m''}) \times \mathrm{Fin}(2^{m - m' - m''})$ for $m' + m'' \le m$.
- `QuantumQuery`: bundled quantum query $(m, m', m'', Z, \tau, \beta)$ with permutation `QuantumQuery.queryPerm` and unitary operator `QuantumQuery.unitary`.
- `QuantumQuery.negXRegisterUnitary`, `QuantumQuery.negXRegisterUnitary_conj_unitary`: modular negation on the output register conjugates $Q_f$ to $Q_f^{-1}$.
- `QuantumQuery.QuantumAlgorithm`: single-measurement quantum algorithm $(Q, (U_j)_{j=0}^n, b, \varphi)$ with evaluation operator `evalOp`, normalized final state `finalState`, output probability `prob`, and postprocessing `mapOutput`.
- `QuantumQuery.QuantumAlgorithm.funError`, `QuantumQuery.QuantumAlgorithm.algError`, `QuantumQuery.minQueryError`, `QuantumQuery.minQueryErrorStd`: individual, worst-case, and minimal $n$-query errors in $\mathbb{R}_{\ge 0}^\infty$, together with monotonicity, constant/bounded 0-query bounds, positive scaling (`minQueryError_smul`), and perturbation stability (`minQueryError_perturbation`).
- `QuantumQuery.boolEval_oneQuery_error_eq_zero`, `QuantumQuery.boolEval_zeroQuery_error_ge_half`: nontrivial 1-query upper bound and 0-query lower bound witnesses on `Bool → Bool`.

**Literature-linked results**

- *theorem, close match* — Unitary oracle semantics, modular-negation conjugation Q_f⁻¹ = V Q_f V, output probability measure laws, monotonicity of minimal worst-case quantum query error, and block-unitary composition identities. (92 declarations; Heinrich 2002)

**Sources**: [Heinrich 2002](https://doi.org/10.1006/jcom.2001.0629), *Quantum Summation with an Application to Integration*; [Novak 2001](https://doi.org/10.1006/jcom.2000.0566), *Quantum Complexity of Integration*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*


### Høyer–Neerbek–Shi Quantum Comparison-Sorting Lower Bound

`PaperLib.Computability.QuantumQuery.ComparisonSorting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/ComparisonSorting.lean) · 10 public theorems · 3 definitions · 745 lines

This module defines the pairwise comparison oracle `permCompOracle` and promise set `permCompSet` on permutations of `Fin n`, proves injectivity, and establishes the Høyer–Neerbek–Shi $\Omega(n \log n)$ bounded-error quantum query lower bound for comparison sorting together with $n = 1$ sharpness witnesses under standard Lean axioms.

**Main declarations**

- `QuantumQuery.permCompOracle`, `QuantumQuery.permCompSet`, `QuantumQuery.permCompOracle_injective`: pairwise comparison oracle and $n!$-element promise set.
- `QuantumQuery.quantum_sorting_lower_bound`, `QuantumQuery.quantum_sorting_log_lower_bound`, `QuantumQuery.quantum_sorting_bitQuery_log_lower_bound`: harmonic and $\Omega(n \log n)$ quantum query lower bounds for comparison sorting.
- `QuantumQuery.partialQueryComplexity_permCompSet_one`, `QuantumQuery.bitQueryComplexity_permCompSet_one`: $n = 1$ zero-query sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Injectivity of the pairwise comparison oracle, the Høyer-Neerbek-Shi Ω(n log n) bounded-error quantum query lower bound for comparison sorting, and n = 1 zero-query sharpness witnesses. (10 declarations; Høyer, Neerbek & Shi 2001)

**Sources**: [Høyer, Neerbek & Shi 2001](https://doi.org/10.1007/3-540-48224-5_29), *Quantum Complexities of Ordered Searching, Sorting, and Element Distinctness*; [Ambainis 2002](https://doi.org/10.1006/jcss.2002.1826), *Quantum lower bounds by quantum arguments*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*


### Composition, Reduction, and Median Amplification in Heinrich's Quantum Query Model

`PaperLib.Computability.QuantumQuery.Composition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/Composition.lean) · 35 public theorems · 15 definitions · 1,485 lines

Flags: 1 formalization caveat

This module proves the core composition and reduction theorems for Heinrich's quantum query model: query reduction / embedding (Heinrich 2003, Corollary 1), non-adaptive multi-measurement quantum algorithms and their factor-2 simulation by single-measurement algorithms, error subadditivity, median amplification and the sum-of-errors theorem (Heinrich 2003, Corollary 2), and uniform $m^*$-bit discretization with zero-error $k$-query evaluation of bounded $k$-point functionals.

**Main declarations**

- `QuantumQuery.minQueryError_le_of_queryReduction`, `QuantumQuery.minQueryErrorStd_le_of_queryReduction`
- `QuantumQuery.MultiQuantumAlgorithm`, `QuantumQuery.MultiQuantumAlgorithm.totalQueries`, `QuantumQuery.MultiQuantumAlgorithm.prob`, `QuantumQuery.multiMinQueryError`, `QuantumQuery.multiMinQueryErrorStd`
- `QuantumQuery.multiMinQueryError_le_minQueryError`, `QuantumQuery.minQueryError_two_mul_le_multiMinQueryError`, `QuantumQuery.multiMinQueryError_add_le`, `QuantumQuery.minQueryError_two_mul_add_le`
- `QuantumQuery.realMedian`, `QuantumQuery.abs_sub_realMedian_le_of_card_lt`, `QuantumQuery.chernoff_bad_count_le`, `QuantumQuery.multiMinQueryErrorStd_sum_le`, `QuantumQuery.minQueryErrorStd_two_mul_sum_le`
- `QuantumQuery.discretizeBeta`, `QuantumQuery.discretizeGamma`, `QuantumQuery.abs_sub_discretizeGamma_discretizeBeta_le`, `QuantumQuery.minQueryError_zero_of_finite_linear_eval`, `QuantumQuery.multiMinQueryError_zero_of_finite_linear_eval`

**Literature-linked results**

- *theorem, close match* — Factor-2 single-measurement simulation of multi-measurement quantum algorithms, additive error subadditivity, uniform m*-bit discretization bounds, and zero-error k-query evaluation of k-point functionals. (24 declarations; Heinrich 2002)
- *theorem, close match* — Query-reduction error transfer, Chernoff tail bounds for empirical medians, and Heinrich's sum-of-errors theorem via median amplification. (11 declarations; Heinrich 2003)

**Sources**: [Heinrich 2002](https://doi.org/10.1006/jcom.2001.0629), *Quantum Summation with an Application to Integration*; [Heinrich 2003](https://doi.org/10.1016/s0885-064x(02)00008-0), *Quantum integration in Sobolev classes*; [Heinrich & Novak 2002](https://doi.org/10.1007/978-3-642-56046-0_4), *Optimal Summation and Integration by Deterministic, Randomized, and Quantum Algorithms*


### Controlled-Query Architecture and Work-Space Grover Evolution

`PaperLib.Computability.QuantumQuery.ControlledGrover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/ControlledGrover.lean) · 23 public theorems · 12 definitions · 1,020 lines

This module provides the dyadic $[0, 1]$-discretization, prefix uniform superposition unitaries, flag-controlled quantum query embedding, and reusable controlled-Grover work-space evolution underlying Brassard–Høyer–Mosca–Tapp (2000) quantum amplitude estimation and Boyer–Brassard–Høyer–Tapp (1998) quantum search in Heinrich's quantum query model (`QuantumQuery`).

**Main declarations**

- `QuantumQuery.unitIntervalBeta`, `QuantumQuery.unitIntervalGamma`: $m^*$-bit dyadic discretization of $[0, 1]$ with pointwise underestimation (`unitIntervalGamma_beta_le`) and error at most $2^{-m^*}$ (`abs_sub_unitIntervalGamma_beta_le`).
- `QuantumQuery.prefixUniformVec`, `QuantumQuery.prefixUniformUnitary`: uniform superposition over the first $M$ basis states of `Fin (2 ^ k)` and the unitary preparing it from $|0\rangle$.
- `QuantumQuery.bhmtStateEquiv`, `QuantumQuery.bhmtQuery`, `QuantumQuery.bhmtWorkCtrlEquiv`, `QuantumQuery.bhmtWorkPerm`, `QuantumQuery.bhmtWorkQuery`, `QuantumQuery.bhmtQuery_unitary_conj`: flag-controlled query architecture splitting the register into work space $W$ and control register `Fin (2 ^ t)`.
- `QuantumQuery.workToggle`, `QuantumQuery.workNegX`, `QuantumQuery.buildWorkGroverChain`, `QuantumQuery.bhmtWorkEvolution`: controlled-Grover work-space circuit evolution shared by amplitude estimation and quantum search.

**Literature-linked results**

- *theorem, close match* — Flag-controlled query conjugation identities and exact controlled-Grover work-space evolution across control basis states. (16 declarations; Brassard, Høyer, Mosca & Tapp 2002)
- *theorem, close match* — Range bounds, pointwise underestimation, and 2^{-m*} uniform approximation error for dyadic [0, 1] discretization. (7 declarations; Heinrich 2002)

**Sources**: [Brassard, Høyer, Mosca & Tapp 2002](https://doi.org/10.1090/conm/305/05215), *Quantum amplitude amplification and estimation*; [Heinrich 2002](https://doi.org/10.1006/jcom.2001.0629), *Quantum Summation with an Application to Integration*; [Boyer, Brassard, Høyer & Tapp 1998](https://doi.org/10.1002/(sici)1521-3978(199806)46:4/5<493::aid-prop493>3.0.co;2-p), *Tight Bounds on Quantum Searching*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*


### Critical $L_2$ Discrete Quantum Summation Upper Bound

`PaperLib.Computability.QuantumQuery.CriticalSummation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/CriticalSummation.lean) · 1 public theorems · 0 definitions · 1,016 lines

This module proves Heinrich's critical $p = 2$ quantum query error upper bound for normalized arithmetic mean summation `meanSum` on the discrete $L_2$ unit ball `discreteLpBall 2` (Heinrich 2003), complementing the $2 < p \le \infty$ bound in `PaperLib.Computability.QuantumQuery.SummationUpper` and the $1 \le p < 2$ bound in `PaperLib.Computability.QuantumQuery.SubquadraticSummation`.

**Main declarations**

- `QuantumQuery.minQueryErrorStd_meanSum_discreteLpBall_two_le`: $O(n^{-1} \lambda(n, |\iota|)^{3/2} \log_2 \lambda(n, |\iota|))$ quantum summation upper bound for $p = 2$ and $2 < n \le |\iota|$.

**Literature-linked results**

- *theorem, close match* — Heinrich's critical p = 2 quantum query error upper bound O(n⁻¹ λ(n, |ι|)^{3/2} log₂ λ(n, |ι|)) for arithmetic mean summation on the discrete L₂ unit ball. (1 declaration; Heinrich 2003)

**Sources**: [Heinrich 2003](https://doi.org/10.1016/s0885-064x(02)00008-0), *Quantum integration in Sobolev classes*; [Heinrich 2002](https://doi.org/10.1006/jcom.2001.0629), *Quantum Summation with an Application to Integration*; [Brassard, Høyer, Mosca & Tapp 2002](https://doi.org/10.1090/conm/305/05215), *Quantum amplitude amplification and estimation*


### Weighted and Bipartite Ambainis Quantum Adversary Lower Bounds

`PaperLib.Computability.QuantumQuery.DiscreteAdversary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/DiscreteAdversary.lean) · 8 public theorems · 2 definitions · 687 lines

This module proves the general Høyer–Neerbek–Shi weighted quantum adversary theorem, its symmetric specialization, Ambainis' bipartite geometric-mean and unweighted quantum adversary lower bounds, and the optimal $\Omega(\sqrt{n})$ quantum query lower bound for $n$-bit Boolean disjunction under standard Lean axioms.

**Main declarations**

- `QuantumQuery.le_partialQueryComplexity_of_weightedAdversary`: general weighted quantum adversary lower bound.
- `QuantumQuery.le_partialQueryComplexity_of_symmWeightedAdversary`: symmetric weighted quantum adversary lower bound.
- `QuantumQuery.le_partialQueryComplexity_of_bipartiteGeomAdversary`: bipartite geometric-mean quantum adversary lower bound.
- `QuantumQuery.le_partialQueryComplexity_of_ambainisAdversary`: Ambainis' unweighted bipartite quantum adversary lower bound.
- `QuantumQuery.boolOr`, `QuantumQuery.quantum_or_lower_bound`, `QuantumQuery.partialQueryComplexity_boolOr_zero`: $n$-bit Boolean disjunction $\Omega(\sqrt{n})$ lower bound and $n = 0$ sharpness witness.

**Literature-linked results**

- *theorem, close match* — General and symmetric Høyer-Neerbek-Shi weighted quantum adversary lower bounds for bounded-error partial-function quantum query complexity. (2 declarations; Høyer, Neerbek & Shi 2001)
- *theorem, close match* — Ambainis' bipartite geometric-mean and unweighted quantum adversary theorems, the optimal Ω(√n) bounded-error quantum query lower bound for n-bit OR, and n = 0 sharpness. (6 declarations; Ambainis 2002)

**Sources**: [Høyer, Neerbek & Shi 2001](https://doi.org/10.1007/3-540-48224-5_29), *Quantum Complexities of Ordered Searching, Sorting, and Element Distinctness*; [Ambainis 2002](https://doi.org/10.1006/jcss.2002.1826), *Quantum lower bounds by quantum arguments*; [Boyer, Brassard, Høyer & Tapp 1998](https://doi.org/10.1002/(sici)1521-3978(199806)46:4/5<493::aid-prop493>3.0.co;2-p), *Tight Bounds on Quantum Searching*; [Lee, Mittal, Reichardt et al. 2011](https://doi.org/10.1109/focs.2011.75), *Quantum Query Complexity of State Conversion*


### Expected-Time Unknown-Count Quantum Search (Boyer–Brassard–Høyer–Tapp)

`PaperLib.Computability.QuantumQuery.ExpectedGroverSearch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/ExpectedGroverSearch.lean) · 6 public theorems · 6 definitions · 503 lines

This module formalizes the Boyer–Brassard–Høyer–Tapp (1998) zero-error Las Vegas adaptive quantum search algorithm `bbhtSearchAlg` on any finite nonempty domain `D`: without knowing the number $k = |\{d \in D \mid x(d) = \mathrm{true}\}| \ge 1$ of marked elements in advance, `bbhtSearchAlg` outputs a genuinely marked element with probability $1$ using at most $400 \sqrt{|D| / k}$ expected oracle queries under standard Lean axioms. Combining `bbhtSearchAlg` with Markov truncation (`AdaptiveQuantumAlg.toBoundedSingleAlgRel`) yields bounded-error single-measurement quantum search on `extendQuery (stdBitQuery D) d`.

**Main declarations**

- `QuantumQuery.bbhtWindow`: geometric BBHT Grover window schedule $\min(\lceil (6/5)^s \rceil, \lceil \sqrt{N} \rceil + 1)$ for stage $s \in \mathbb{N}$.
- `QuantumQuery.bbhtSearchAlg`: zero-error adaptive expected-time quantum search algorithm on `D → Bool` returning a marked coordinate `d : D`.
- `QuantumQuery.bbhtSearchAlg_spec`: whenever $k = |\{d \in D \mid x(d) = \mathrm{true}\}| \ge 1$, `bbhtSearchAlg` outputs a marked element with probability $1$ and makes at most $400 \sqrt{|D| / k}$ expected queries.
- `QuantumQuery.bbhtSearchAlg_unique_marked`, `QuantumQuery.bbhtSearchAlg_all_true`, `QuantumQuery.bbhtSingleSearch_exists`: specializations to a unique marked coordinate, all-true oracles ($O(1)$ expected queries independent of $|D|$), and bounded-error single-measurement compilation.

**Literature-linked results**

- *theorem, close match* — Exact probability-1 correctness and O(√(|D| / k)) expected query upper bound for unknown-count BBHT quantum search, with unique-marked, all-true, and single-measurement Markov specializations. (6 declarations; Boyer, Brassard, Høyer & Tapp 1998)

**Sources**: [Boyer, Brassard, Høyer & Tapp 1998](https://doi.org/10.1002/(sici)1521-3978(199806)46:4/5<493::aid-prop493>3.0.co;2-p), *Tight Bounds on Quantum Searching*; [Grover 1997](https://doi.org/10.1103/physrevlett.79.325), *Quantum Mechanics Helps in Searching for a Needle in a Haystack*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*


### Randomized Grover Search and Multi-Element Finding

`PaperLib.Computability.QuantumQuery.Grover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/Grover.lean) · 15 public theorems · 5 definitions · 1,432 lines

This module formalizes Boyer–Brassard–Høyer–Tapp (1998) unknown-count randomized Grover search and exhaustion-based multi-element finding inside Heinrich's quantum query model (`QuantumQuery.QuantumAlgorithm`), achieving query complexity $O(\sqrt{k_{\max} N})$ without logarithmic overhead via a dyadic Chernoff epoch schedule.

**Main declarations**

- `QuantumQuery.grover_trig_avg_eq`, `QuantumQuery.grover_trig_avg_ge_quarter`: exact BBHT trigonometric average identity and $\ge 1/4$ lower bound for uniform $j \in \{0, \dots, M - 1\}$.
- `QuantumQuery.grover_single_hit_verified`: $(4M - 2)$-query single-measurement quantum algorithm on `bhmtQuery` finding a verified marked element outside an excluded set $E$ with probability $\ge 1/4$ whenever $N \le M^2 |S \setminus E|$, and never returning a false positive.
- `QuantumQuery.iterQuery`, `QuantumQuery.doubleAlg`, `QuantumQuery.liftIterQuery`: iterated `extendQuery` doubling and probability-preserving lifting of quantum algorithms across adaptive composition stages.
- `QuantumQuery.grover_multi_find`: single-measurement `QuantumAlgorithm ι R (Finset ι)` finding the entire marked set $S = \{x \in \iota \mid P(\beta(f(x))) = \mathrm{true}\}$ with probability $\ge 7/8$ whenever $|S| \le k_{\max}$, using at most $2048 \lceil \sqrt{\max(k_{\max}, 1) N} \rceil$ queries.

**Literature-linked results**

- *theorem, close match* — Exact trigonometric average identity, ≥ 1/4 uniform rotation-count lower bound, and (4M - 2)-query verified single-hit randomized Grover search. (3 declarations; Boyer, Brassard, Høyer & Tapp 1998)
- *theorem, close match* — Query-count and output-distribution preservation for stage-lifted quantum algorithms and O(√(k_max N)) exhaustion-based multi-element quantum finding. (12 declarations; Heinrich 2002)

**Sources**: [Boyer, Brassard, Høyer & Tapp 1998](https://doi.org/10.1002/(sici)1521-3978(199806)46:4/5<493::aid-prop493>3.0.co;2-p), *Tight Bounds on Quantum Searching*; [Heinrich 2002](https://doi.org/10.1006/jcom.2001.0629), *Quantum Summation with an Application to Integration*; [Grover 1997](https://doi.org/10.1103/physrevlett.79.325), *Quantum Mechanics Helps in Searching for a Needle in a Haystack*; [Brassard, Høyer, Mosca & Tapp 2002](https://doi.org/10.1090/conm/305/05215), *Quantum amplitude amplification and estimation*


### Partial-Function Bit-Query Quantum Complexity and Oracle Simulations

`PaperLib.Computability.QuantumQuery.PartialBitQuery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/PartialBitQuery.lean) · 43 public theorems · 8 definitions · 739 lines

Flags: 2 formalization caveats

This module develops standard $1$-bit Boolean XOR quantum queries (`IsBitQuery`), domain pullbacks (`comapDomain`), discrete partial-function quantum query complexity (`partialQueryComplexity`) and bit-query complexity (`bitQueryComplexity`), bijective domain/output invariance, subset monotonicity, and coordinate-or-constant simulation reductions (`coordOrConstEmbed`, `le_bitQueryComplexity_of_simulation`) under standard Lean axioms.

**Main declarations**

- `QuantumQuery.boolBit`, `QuantumQuery.IsBitQuery`: standard $1$-bit Boolean encoding and bit-query predicate.
- `QuantumQuery.comapDomain`, `QuantumQuery.QuantumAlgorithm.comapDomain`, `QuantumQuery.constBitQuantumAlgorithm`: domain pullback and $0$-query constant bit-query algorithms.
- `QuantumQuery.partialQueryComplexity`, `QuantumQuery.bitQueryComplexity`: bounded-error quantum query complexities of partial functions $f : S \to O$.
- `QuantumQuery.exists_bitQuery_alg_of_fintype`, `QuantumQuery.exists_alg_of_finite_set`, `QuantumQuery.partialQueryComplexity_le_bitQueryComplexity`: full-oracle algorithms and comparison between general and bit-query complexity.
- `QuantumQuery.partialQueryComplexity_congr`, `QuantumQuery.bitQueryComplexity_congr`, `QuantumQuery.partialQueryComplexity_mono_subset`, `QuantumQuery.bitQueryComplexity_mono_subset`: invariance under equivalences and monotonicity under promise-set inclusion.
- `QuantumQuery.coordOrConstEmbed`, `QuantumQuery.le_bitQueryComplexity_of_simulation`: simulation under coordinate-or-constant oracle embeddings.
- `QuantumQuery.partialQueryComplexity_const`, `QuantumQuery.bitQueryComplexity_const`: $0$-query sharpness witnesses for constant partial functions.

**Literature-linked results**

- *theorem, close match* — Comparison between general and 1-bit quantum query complexity, domain/codomain bijection invariance, subset monotonicity, and coordinate-or-constant simulation lower-bound transfers. (33 declarations; Buhrman & de Wolf 2002)
- *theorem, close match* — Preservation of bit-query structure, query counts, final states, and output probabilities under domain pullbacks. (10 declarations; Heinrich 2002)

**Sources**: [Buhrman & de Wolf 2002](https://doi.org/10.1016/s0304-3975(01)00144-x), *Complexity measures and decision tree complexity: a survey*; [Heinrich 2002](https://doi.org/10.1006/jcom.2001.0629), *Quantum Summation with an Application to Integration*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Lee, Mittal, Reichardt et al. 2011](https://doi.org/10.1109/focs.2011.75), *Quantum Query Complexity of State Conversion*


### Quantum Fourier Transform, Grover Rotation Algebra, and Phase-Estimation Kernel

`PaperLib.Computability.QuantumQuery.PhaseEstimation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/PhaseEstimation.lean) · 19 public theorems · 7 definitions · 1,210 lines

This module provides the domain-agnostic unitary primitives and analytic Dirichlet/Fejér-kernel estimates underlying Brassard–Høyer–Mosca–Tapp (2000) quantum phase/amplitude estimation and Grover search inside Heinrich's quantum query model (`QuantumQuery`).

**Main declarations**

- `QuantumQuery.qftPhase`, `QuantumQuery.qftUnitary`: discrete Quantum Fourier Transform on `EuclideanSpace ℂ (Fin M)` for `M ≥ 1`, with orthogonality `sum_qftPhase_delta`.
- `QuantumQuery.planeRotation`, `QuantumQuery.reflectUnitVec`, `QuantumQuery.phaseFlip`, `QuantumQuery.unitaryFromZeroReal`: elementary 2D rotations, Householder reflections, and diagonal phase-flip unitaries.
- `QuantumQuery.grover_iterate_pow`: exact 2D invariant-subspace rotation formula for powers of the Grover iterate $G = (2|A_0\rangle\langle A_0| - I) S_\chi$.
- `QuantumQuery.bhmt_qpe_prob_ge`: exact $8 / \pi^2$ Dirichlet-kernel lower bound on the quantum phase-estimation success probability for arbitrary $M \ge 1$ and $\theta \in [0, \pi/2]$.

**Literature-linked results**

- *theorem, close match* — QFT character orthogonality, Grover 2D invariant-subspace rotation formula G^j = cos(2jθ) - sin(2jθ) R, and the universal 8 / π^2 Dirichlet-kernel success-probability bound for quantum phase estimation. (19 declarations; Brassard, Høyer, Mosca & Tapp 2002)

**Sources**: [Brassard, Høyer, Mosca & Tapp 2002](https://doi.org/10.1090/conm/305/05215), *Quantum amplitude amplification and estimation*; [Boyer, Brassard, Høyer & Tapp 1998](https://doi.org/10.1002/(sici)1521-3978(199806)46:4/5<493::aid-prop493>3.0.co;2-p), *Tight Bounds on Quantum Searching*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*


### Dyadic Shell Decomposition and Heavy-Element Evaluation for Quantum Summation

`PaperLib.Computability.QuantumQuery.ShellDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/ShellDecomposition.lean) · 37 public theorems · 8 definitions · 1,422 lines

This module provides the shared algorithmic and analytic building blocks for Heinrich's discrete $L_p$ quantum summation upper bounds (`PaperLib.Computability.QuantumQuery.SummationUpper`):

1. Coordinatewise dyadic shell decomposition (`shellCore`, `shellPos`, `shellNeg`, `shellTail`) of a real-valued function on a finite nonempty set, with pointwise identity, tail $L_p$ truncation bounds, and shell $L_p$ variance bounds.
2. Coordinatewise precomposition (`QuantumAlgorithm.precompVal`) preserving query count and enabling zero-overhead amplitude estimation on each dyadic shell.
3. Adaptive heavy-element summation (`heavySum_single_alg_exists`): given a threshold predicate on uniformly discretized values, combines `grover_multi_find` with deterministic `r`-query evaluation on an ancilla-extended `bhmtQuery` via `composeAdaptive` to compute the exact discretized heavy mean with failure probability at most `1 / 8`.
4. Unified multi-shell BHMT combiner (`minQueryErrorStd_heavy_plus_shellTrunc_le`) combining an optional zero-error heavy term, the bounded core, and `2 K` signed dyadic shells via `minQueryErrorStd_two_mul_sum_le`.

**Main declarations**

- `QuantumQuery.shellCore`, `QuantumQuery.shellPos`, `QuantumQuery.shellNeg`, `QuantumQuery.shellTail`: dyadic shell components with `shell_decomp_eq`, `shellTail_eq_zero_of_abs_le`, `meanSum_abs_rpow_le_one`, `abs_meanSum_shellTail_le`, `two_pow_mul_meanSum_shellPos_le_of_sum_le`, `two_pow_mul_meanSum_shellNeg_le_of_sum_le`, `sum_two_pow_mul_meanSum_shells_l2_le_of_sum_le`, `two_pow_mul_meanSum_shellPos_le`, `two_pow_mul_meanSum_shellNeg_le`, and `sum_two_pow_mul_meanSum_shells_l2_le`.
- `QuantumQuery.precompValQuery`, `QuantumQuery.QuantumAlgorithm.precompVal`: coordinatewise value-map precomposition of a quantum query and algorithm preserving `numQueries` and exact output probabilities (`QuantumAlgorithm.precompVal_prob`).
- `QuantumQuery.extendAlg`, `QuantumQuery.heavySum_single_alg_exists`: arbitrary-ancilla lifting and single-measurement heavy-element summation using `grover_multi_find` plus `r` queries.
- `QuantumQuery.minQueryErrorStd_eq_zero_of_prob_singleton`, `QuantumQuery.minQueryErrorStd_heavy_plus_shellTrunc_pointwise_le`, `QuantumQuery.minQueryErrorStd_heavy_plus_shellTrunc_le`: reusable multi-shell BHMT and heavy-light combination lemmas.

**Literature-linked results**

- *theorem, close match* — Pointwise dyadic shell reconstruction identity, discrete L_p tail truncation bounds, and dyadic shell L_p / L_2 variance bounds. (21 declarations; Heinrich 2003)
- *theorem, close match* — Discrete L_p moment bounds, adaptive Grover heavy-element exact evaluation, and unified multi-shell BHMT summation error upper bounds. (16 declarations; Heinrich 2002)

**Sources**: [Heinrich 2003](https://doi.org/10.1016/s0885-064x(02)00008-0), *Quantum integration in Sobolev classes*; [Heinrich 2002](https://doi.org/10.1006/jcom.2001.0629), *Quantum Summation with an Application to Integration*; [Heinrich & Novak 2002](https://doi.org/10.1007/978-3-642-56046-0_4), *Optimal Summation and Integration by Deterministic, Randomized, and Quantum Algorithms*; [Brassard, Høyer, Mosca & Tapp 2002](https://doi.org/10.1090/conm/305/05215), *Quantum amplitude amplification and estimation*


### Heinrich's Subquadratic $L_p$ ($1 \le p < 2$) Discrete Quantum Summation Upper Bound

`PaperLib.Computability.QuantumQuery.SubquadraticSummation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/SubquadraticSummation.lean) · 1 public theorems · 0 definitions · 1,151 lines

This module proves Heinrich's optimal quantum query error upper bound for normalized arithmetic mean summation `meanSum` on discrete $L_p$ unit balls `discreteLpBall p` in the subquadratic regime $1 \le p < 2$ (Heinrich 2002, 2003; Heinrich–Novak 2001).

**Main declarations**

- `QuantumQuery.minQueryErrorStd_meanSum_discreteLpBall_le_of_lt_two`: $O(\min(n^{-2(1 - 1/p)}, n^{-2/p} |\iota|^{2/p - 1}) \max(\log_2(n / \sqrt{|\iota|}), 1)^{2/p - 1})$ quantum summation upper bound for $1 \le p < 2$ and $2 < n$.

**Literature-linked results**

- *theorem, close match* — Heinrich's subquadratic 1 ≤ p &lt; 2 discrete L_p quantum summation upper bound via heavy-light Grover splitting and dyadic shell amplitude estimation. (1 declaration; Heinrich 2002)

**Sources**: [Heinrich 2002](https://doi.org/10.1006/jcom.2001.0629), *Quantum Summation with an Application to Integration*; [Heinrich 2003](https://doi.org/10.1016/s0885-064x(02)00008-0), *Quantum integration in Sobolev classes*; [Heinrich & Novak 2002](https://doi.org/10.1007/978-3-642-56046-0_4), *Optimal Summation and Integration by Deterministic, Randomized, and Quantum Algorithms*; [Brassard, Høyer, Mosca & Tapp 2002](https://doi.org/10.1090/conm/305/05215), *Quantum amplitude amplification and estimation*


### Quantum Query Lower Bounds for Discrete $L_p$ Summation

`PaperLib.Computability.QuantumQuery.SummationLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/SummationLower.lean) · 5 public theorems · 1 definitions · 1,138 lines

This module develops the Ambainis block-Hamming quantum adversary method in Heinrich's quantum query model and applies it to establish optimal lower bounds for normalized arithmetic mean summation `meanSum` on discrete $L_p$ unit balls `discreteLpBall p` ($1 \le p \le \infty$).

**Main declarations**

- `QuantumQuery.minQueryError_ge_of_blockHamming`, `QuantumQuery.minQueryErrorStd_ge_of_blockHamming`: Ambainis block-Hamming quantum adversary lower bounds for general failure probability $\theta \in [0, 1/2)$ and the standard threshold $\theta = 1/4$.
- `QuantumQuery.minQueryErrorStd_meanSum_discreteLpBall_ge_inv`: universal $n^{-1}$ quantum summation lower bound on `discreteLpBall p` for all $1 \le p \le \infty$ and $1 \le n \le \frac{1}{32} |\iota|$.
- `QuantumQuery.minQueryErrorStd_meanSum_discreteLpBall_ge_of_lt_two`: sharper $L_p$ quantum summation lower bound $\min(n^{-2(1 - 1/p)}, n^{-2/p} |\iota|^{2/p - 1})$ for $1 \le p < 2$ and $1 \le n \le \frac{1}{32} |\iota|$.
- `QuantumQuery.minQueryErrorStd_meanSum_discreteLpBall_eq_zero_of_card_le`: sharpness witness showing that `minQueryErrorStd n meanSum (discreteLpBall p) = 0` whenever $|\iota| \le n$, so a hypothesis of the form $n \le c |\iota|$ cannot be dropped from the lower bounds.

**Literature-linked results**

- *theorem, close match* — Block-Hamming quantum query lower bounds for approximating real-valued and metric-space functionals on finite domains. (2 declarations; Nayak & Wu 1999)
- *theorem, close match* — Optimal Ω(n⁻¹) and Ω(min(n^{-2(1 - 1/p)}, n^{-2/p} |ι|^{2/p - 1})) quantum query lower bounds for arithmetic mean summation on discrete L_p unit balls, together with |ι| ≤ n zero-error sharpness. (3 declarations; Heinrich 2002)

**Sources**: [Nayak & Wu 1999](https://doi.org/10.1145/301250.301349), *The quantum query complexity of approximating the median and related statistics*; [Heinrich 2002](https://doi.org/10.1006/jcom.2001.0629), *Quantum Summation with an Application to Integration*; [Novak 2001](https://doi.org/10.1006/jcom.2000.0566), *Quantum Complexity of Integration*; [Heinrich & Novak 2002](https://doi.org/10.1007/978-3-642-56046-0_4), *Optimal Summation and Integration by Deterministic, Randomized, and Quantum Algorithms*


### Heinrich's Discrete $L_p$ Quantum Summation Upper Bounds ($2 < p \le \infty$ and Core Reductions)

`PaperLib.Computability.QuantumQuery.SummationUpper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/QuantumQuery/SummationUpper.lean) · 7 public theorems · 2 definitions · 928 lines

This module establishes the shared analytic schedules, uniform-discretized heavy-light reduction (`QuantumQuery.heavy_light_discretized_split`), and optimal $O(n^{-1})$ quantum query error upper bound for normalized arithmetic mean summation `meanSum` on discrete $L_p$ unit balls `discreteLpBall p` in the superquadratic regime $2 < p \le \infty$ (Heinrich 2002, 2003; Heinrich–Novak 2001). The critical $p = 2$ and subquadratic $1 \le p < 2$ regimes are proved in `PaperLib.Computability.QuantumQuery.CriticalSummation` and `PaperLib.Computability.QuantumQuery.SubquadraticSummation`.

**Main declarations**

- `QuantumQuery.summationLambda`, `QuantumQuery.summationLambda_def`: auxiliary logarithmic factor $\lambda(n, N) = \log_2(N / n) + \log_2 \log_2(n + 1) + 2$ appearing in the critical $p = 2$ bound.
- `QuantumQuery.minQueryErrorStd_meanSum_discreteLpBall_le_one`: zero-query fallback showing `minQueryErrorStd n meanSum (discreteLpBall p) ≤ 1` for all `1 ≤ p` and `n : ℕ`.
- `QuantumQuery.zeroMeanAlg`, `QuantumQuery.zeroMeanAlg_def`, `QuantumQuery.zeroMeanAlg_numQueries`, `QuantumQuery.zeroMeanAlg_prob`: trivial zero-query constant-0 algorithm outputting `0` with probability `1`.
- `QuantumQuery.heavy_light_discretized_split`: uniform-discretized Grover heavy-element extraction and clamped light-part moment reduction for $1 \le p < \infty$.
- `QuantumQuery.minQueryErrorStd_meanSum_discreteLpBall_le_of_two_lt`: $O(n^{-1})$ quantum summation upper bound for $2 < p \le \infty$ and all $n > 0$.

**Literature-linked results**

- *theorem, close match* — Uniform-discretized Grover heavy-light L_p decomposition and Heinrich's optimal O(n⁻¹) quantum summation upper bound in the superquadratic regime 2 &lt; p ≤ ∞. (6 declarations; Heinrich 2002)
- *theorem, close match* — Definitional unfolding of the logarithmic factor summationLambda. (1 declaration; Heinrich 2003)

**Sources**: [Heinrich 2002](https://doi.org/10.1006/jcom.2001.0629), *Quantum Summation with an Application to Integration*; [Heinrich 2003](https://doi.org/10.1016/s0885-064x(02)00008-0), *Quantum integration in Sobolev classes*; [Heinrich & Novak 2002](https://doi.org/10.1007/978-3-642-56046-0_4), *Optimal Summation and Integration by Deterministic, Randomized, and Quantum Algorithms*; [Brassard, Høyer, Mosca & Tapp 2002](https://doi.org/10.1090/conm/305/05215), *Quantum amplitude amplification and estimation*


