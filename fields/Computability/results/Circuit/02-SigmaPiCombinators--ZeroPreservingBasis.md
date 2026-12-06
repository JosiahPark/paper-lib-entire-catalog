# Circuit — SigmaPiCombinators – ZeroPreservingBasis

Area `PaperLib.Computability.Circuit` of DeepMind's PaperLib: 112 modules, 4,157 public theorems, 1,552 definitions. This file is part 2 of 2 (20 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SigmaPiCombinators` | 96 | Unbounded-Fan-In Circuit Combinators, Formula Translations, and General-Node Interpolation |
| `SmolenskyLowerBound` | 6 | Smolensky and Threshold Probabilistic Degree Lower Bounds |
| `SolvableWordProblem` | 70 | Solvable Group Word Problems in $\mathsf{ACC}^0$ |
| `SpectralThetaApprox` | 23 | Spectral Relaxation and Projected Subgradient Approximation of Lovász Theta |
| `SpiraBalancing` | 18 | Spira's Formula-Balancing Theorem and Pratt's Cubic Bound |
| `StackProgramEncoding` | 16 | Frandsen–Miltersen Stack-Program Circuit Encoding |
| `StraightLineProgram` | 116 | Algebraic Straight-Line Programs and Circuit Combinators |
| `SymmetricRootFormula` | 19 | Andrews--Wigderson Symmetric Polynomials of Rational Root Evaluations |
| `TardosSeparator` | 5 | Monotone Polynomial-Time Separation of Clique and Chromatic Number |
| `ThresholdCircuit` | 113 | Unbounded-Fan-In Threshold Circuits, Lookup-Table Synthesis, and `TC0` Closure |
| `ThresholdCircuitLearning` | 21 | Bounded-Depth Linear-Threshold Circuits and Polynomial-Time Weak PAC Learning |
| `TorusPolynomial` | 62 | Torus Polynomial Approximation of Boolean Functions and Linear-Programming Duality |
| `TruthTableGenerator` | 14 | Truth-Table and Prefix Truth-Table Generators for Circuit Lower Bounds |
| `Tseitin` | 47 | Bounded-Depth $\Sigma_1 / \Pi_1$ De Morgan Formulas and Tseitin $3$-$\mathrm{CNF}$ Compilation |
| `UnboundedFanIn` | 50 | Unbounded-Fan-In Circuits, Classes $\mathsf{AC}^0$ and $\mathsf{NC}^1$, and Parity |
| `UniformPrefixTable` | 2 | Uniform Polynomial-Time Construction of Prefix Truth-Table Circuits |
| `UnionDAG` | 21 | Binary Union Circuits (Union DAGs), Homomorphic Pullbacks, and Endpoint Counting |
| `WellBehavedArithmetic` | 28 | Well-Behaved Linear Arithmetic Circuits and Polynomial-Time Rational Evaluation |
| `WireHomomorphism` | 7 | Boolean Algebra Homomorphism Semantics for Iterated Wire Substitution |
| `ZeroPreservingBasis` | 14 | The Zero-Preserving Zhegalkin Boolean Basis `{⊕, ∧}` and Post's Clone `T₀` |

### Unbounded-Fan-In Circuit Combinators, Formula Translations, and General-Node Interpolation

`PaperLib.Computability.Circuit.SigmaPiCombinators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/SigmaPiCombinators.lean) · 96 public theorems · 30 definitions · 1,396 lines

This module develops reusable DAG combinators, degree bounds, formula translations, and general-node Lagrange interpolation operators for unbounded-fan-in arithmetic circuits (`SPCircuit`) and formulas (`SPFormula`) inside `namespace PaperLib.Computability.Circuit`:

1. **Large-characteristic predicate (`CharZeroOrGt`)**: unifies characteristic zero and positive characteristic exceeding `N`, supplying prime-subfield evaluation nodes and invertibility of factorials up to `N`.
2. **DAG combinators and unconditional degree bound for `SPCircuit`**: `wireSize`, `totalDegree_polynomial_le_wireSize_pow_productDepth`, and direct DAG composition combinators avoiding tree unfolding.
3. **Size-preserving translations `Formula (arithSignature K) ↔ SPFormula K`**: linear-size conversion (`nodeCount ≤ 5 * F.nodeCount`) independent of formula depth.
4. **General-node and scalar-node Lagrange interpolation**: univariate coefficient extraction, arbitrary-characteristic Hasse differentiation, and variable-subset homogenization/truncation.

**Main definitions**

- `PaperLib.Computability.Circuit.CharZeroOrGt`: `ringChar R = 0 ∨ N < ringChar R`.
- `PaperLib.Computability.Circuit.wireSize`: gate count plus total fan-in plus input count.
- `PaperLib.Computability.Circuit.arithFormulaToSPFormula`, `PaperLib.Computability.Circuit.spFormulaToArithFormula`: formula model translations.
- `PaperLib.Computability.Circuit.coeffLastNodesFormula`, `PaperLib.Computability.Circuit.hasseDerivLastNodesFormula`, `PaperLib.Computability.Circuit.subsetLowPartNodesFormula`, `PaperLib.Computability.Circuit.interpScalarFormula` (and `SPCircuit` counterparts).

**Main results**

- `PaperLib.Computability.Circuit.totalDegree_polynomial_le_wireSize_pow_productDepth`: total degree of `C.polynomial` is at most `(wireSize C) ^ C.productDepth`.
- `PaperLib.Computability.Circuit.nodeCount_spFormulaToArithFormula_le`: translating an `SPFormula` to a binary `Formula (arithSignature K)` uses at most `5 * F.nodeCount` nodes.
- `PaperLib.Computability.Circuit.lastVariableEquiv_hasseDerivLastNodesFormula`, `PaperLib.Computability.Circuit.polynomial_subsetLowPartNodesFormula`: correctness of Hasse derivatives and variable-subset low-degree truncations over arbitrary evaluation nodes.

**Sources**: [Limaye, Srinivasan & Tavenas 2024](https://doi.org/10.1145/3734215), *Superpolynomial Lower Bounds Against Low-Depth Algebraic Circuits*


### Smolensky and Threshold Probabilistic Degree Lower Bounds

`PaperLib.Computability.Circuit.SmolenskyLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/SmolenskyLowerBound.lean) · 6 public theorems · 1 definitions · 1,497 lines

Proves central-binomial and lower-tail bounds together with Smolensky's root-of-unity substitution lower bounds on probabilistic polynomial degree for Majority, modular counting, and general threshold Boolean functions over arbitrary fields:

**Main definitions**

- `PaperLib.BooleanCube.modResFun`: modular counting function `MOD_n^{b, i}(x) = (|x| ≡ i mod b)`.

**Main results**

- `PaperLib.BooleanCube.choose_half_ge_two_pow_div`: `C(n, ⌊n / 2⌋) ≥ 2^n / (2 √n)` for all `n ≥ 1`.
- `PaperLib.BooleanCube.choose_half_sub_ratio_bounds`: two-sided Gaussian exponential bounds on `C(n, ⌊n / 2⌋ - s) / C(n, ⌊n / 2⌋ - r)` for `0 ≤ r ≤ s ≤ n / 4`.
- `PaperLib.BooleanCube.smolensky_probDegree_majority`: Smolensky's `Ω(√(n log(1 / ε)))` probabilistic degree lower bound for `Maj_n` over any field.
- `PaperLib.BooleanCube.smolensky_probDegree_mod`: Smolensky's `Ω(√(n log(1 / (b ε))))` probabilistic degree lower bound for `MOD_n^{b, i}` over any field of characteristic `0` or coprime to `b`.
- `PaperLib.BooleanCube.probDegree_threshold_lower`: the `Ω(√(min(t, n + 1 - t) log(1 / ε)) + log(1 / ε))` probabilistic degree lower bound for `Thr_n^t` over any field.

**Sources**: [Smolensky 2002](https://doi.org/10.1109/sfcs.1993.366874), *On representations by low-degree polynomials*; [Smolensky 1987](https://doi.org/10.1145/28395.28404), *Algebraic methods in the theory of lower bounds for Boolean circuit complexity*; [Blanc, Lange, Qiao & Tan 2021](https://doi.org/10.4230/lipics.approx/random.2021.45), *Decision Tree Heuristics Can Fail, Even in the Smoothed Setting*


### Solvable Group Word Problems in $\mathsf{ACC}^0$

`PaperLib.Computability.Circuit.SolvableWordProblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/SolvableWordProblem.lean) · 70 public theorems · 20 definitions · 1,470 lines

This module proves that the block-encoded word problem of every finite solvable group lies in non-uniform $\mathsf{ACC}^0$, complementing `PaperLib.Computability.Circuit.Barrington`, under standard Lean axioms:

- **Block prefix products** (`blockPrefixProd`, `blockPrefixEq`): monoid products over $b$-bit block prefixes, with zero, successor, and homomorphism laws.
- **Modular circuit combinators** (`ModGate.{castLE, shiftGates, toModulus}`, `ModCircuit.{toModulus, const, not, bank, bankWire, appendLayer, allFin, anyFin, appendConjModEq, modEq}`): constant-depth composition, circuit packing, and $\mathrm{MOD}_d$ residue tests.
- **Solvable word-problem bounds** (`solvable_prefixProdEq_inACC0`, `solvable_groupWordProblem_inACC0`, `abelian_groupWordProblem_inACC0`, `zmod_wordProblem_inACC0`): induction along the derived series via Schreier cocycles and finite abelian cyclic decomposition.
- **Concrete separations** (`zmod2Decoder`, `zmod2_wordProblem_inACC0_and_not_inAC0`, `perm3_wordProblem_inACC0`, `perm5Decoder`, `perm5_wordProblem_not_inAC0`, `exists_solvable_and_nonsolvable_wordProblem_acc0_vs_ac0`): separating $\mathsf{ACC}^0$ from $\mathsf{AC}^0$ via $\mathbb{Z}/2\mathbb{Z}$ parity and $S_3$ vs. $S_5$.

**Public declarations** (extracted from source; the module docstring lists none)

`blockPrefixProd`, `blockPrefixEq`, `castLE`, `shiftGates`, `toModulus`, `const`, `toModulus`, `appendLayer`, `not`, `bank`, `bankWire`, `allFin`, `anyFin`, `appendConjModEq`, `modEq`, `solvable_prefixProdEq_inACC0`, `solvable_groupWordProblem_inACC0`, `abelian_groupWordProblem_inACC0`, `zmod_wordProblem_inACC0`, `zmod2Decoder`, `zmod2_wordProblem_inACC0_and_not_inAC0`, `perm3_wordProblem_inACC0`, `perm5Decoder`, `perm5_wordProblem_not_inAC0`, `exists_solvable_and_nonsolvable_wordProblem_acc0_vs_ac0`

**Literature-linked results**

- *theorem, exact match* — Barrington–Thérien solvable word-problem theorem placing the word problem of every finite solvable group in ACC^0 via derived-series induction, contrasted with S_5 outside AC^0. (8 declarations; Barrington 1989; Barrington & Thérien 1988; Straubing 1994; Vollmer 1999)

**Sources**: Straubing 1994, *Finite Automata, Formal Logic, and Circuit Complexity*; [Vollmer 1999](https://doi.org/10.1007/978-3-662-07927-0), *Introduction to Circuit Complexity: A Uniform Approach*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Barrington 1989](https://doi.org/10.1016/0022-0000(89)90037-8), *Bounded-width polynomial-size branching programs recognize exactly those languages in NC^1*; [Barrington & Thérien 1988](https://doi.org/10.1145/48014.63138), *Finite monoids and the fine structure of NC^1*


### Spectral Relaxation and Projected Subgradient Approximation of Lovász Theta

`PaperLib.Computability.Circuit.SpectralThetaApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/SpectralThetaApprox.lean) · 23 public theorems · 11 definitions · 1,484 lines

This module develops a bounded spectral relaxation `PaperLib.Circuit.phiTheta` of the complementary Lovász theta function `ϑ(Hᶜ)` on finite simple graphs `H` over `Fin N`, together with a fully integer-arithmetic projected subgradient descent method using exact integer matrix-power iteration to approximate `phiTheta` to additive error `1 / (8 (N² + 1))` in polynomial time.

**Main definitions**

- `PaperLib.Circuit.feasibleMatrixSet`: the compact box of symmetric `N × N` real matrices pinned to `1` on the diagonal and edges of `H`, with entries in `[-N, N]`.
- `PaperLib.Circuit.lambdaMax`: the largest eigenvalue of a symmetric `N × N` real matrix.
- `PaperLib.Circuit.phiTheta`: the infimum of `lambdaMax` over `feasibleMatrixSet H`.
- `PaperLib.Circuit.truncDiv`, `PaperLib.Circuit.clampInt`: exact integer truncation division and clamping primitives.
- `PaperLib.Circuit.subgradParamS`, `subgradParamQ`, `subgradSteps`, `powerSteps`: explicit polynomial parameter schedules in `N`.

**Main results**

- `PaperLib.Circuit.phiTheta_mono`: monotonicity of `phiTheta` under adding edges.
- `PaperLib.Circuit.le_phiTheta_of_isNClique`: `k ≤ phiTheta hN H` whenever `H` has a `k`-clique.
- `PaperLib.Circuit.phiTheta_le_of_colorable`: `phiTheta hN H ≤ c` whenever `H` is `c`-colourable with `1 ≤ c ≤ N`.
- `PaperLib.Circuit.powerIter_rayleigh_ge`: exact shifted integer matrix power iteration produces a vector whose Rayleigh quotient is within `1 / subgradParamS N` of `lambdaMax`.
- `PaperLib.Circuit.subgradIter_approx_phiTheta`: `subgradSteps N` steps of integer-grid projected subgradient descent compute `phiTheta hN H` to within additive error `1 / (8 (N² + 1))`.

**Sources**: [Tardos 1988](https://doi.org/10.1007/bf02122563), *The gap between monotone and non-monotone circuit complexity is exponential*; [Lovász 1979](https://doi.org/10.1109/tit.1979.1055985), *On the Shannon capacity of a graph*


### Spira's Formula-Balancing Theorem and Pratt's Cubic Bound

`PaperLib.Computability.Circuit.SpiraBalancing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/SpiraBalancing.lean) · 18 public theorems · 18 definitions · 1,006 lines

This module formalizes Spira's $1/3$--$2/3$ tree-separator rebalancing theorem for both De Morgan ($U_2$) formulas (`BooleanCircuit.Formula`) and full binary-basis ($B_2$) formulas (`B2Formula`), together with Pratt's elementary cubic upper bound $L_{U_2}(f) \le L_{B_2}(f)^3$, under standard Lean axioms:

- **One-hole formula contexts and constant-propagating plugging**: `FormulaContext` and `B2Context` with exact additive leaf accounting and constant-eliminating Boolean substitution (`FormulaContext.plugBool`, `B2Context.plugBool`).
- **Spira's $1/3$--$2/3$ tree separator** (`exists_split_formula`, `exists_split_b2`): every $U_2$ or $B_2$ formula $\varphi$ with $2L < 3\,\mathrm{leafSize}(\varphi)$ ($L \ge 2$) contains a subformula $\gamma$ satisfying $L < 3\,\mathrm{leafSize}(\gamma) \le 2L$.
- **Spira's $O(\log L)$ depth rebalancing** (`spiraRebalanceFormula`, `spiraRebalanceB2`): every $U_2$ formula of leaf size $L$ has an equivalent $U_2$ formula of depth at most $6\,\lceil \log_2 L \rceil + 1$, and every $B_2$ formula of leaf size $L$ has an equivalent $B_2$ formula of depth at most $4\,\lceil \log_2 L \rceil + 1$.
- **Pratt's cubic upper bound** (`prattB2ToU2`, `minU2LeafSize_le_minB2LeafSize_cube`): every $B_2$ formula $\varphi$ has an equivalent $U_2$ formula $\psi$ satisfying simultaneously $\mathrm{leafSize}(\psi) \le \mathrm{leafSize}(\varphi)^3$ and $\mathrm{depth}(\psi) \le 6\,\lceil \log_2 \mathrm{leafSize}(\varphi) \rceil + 1$, yielding $L_{U_2}(f) \le L_{B_2}(f)^3$ for every Boolean function $f$ on a finite variable type.

**Main definitions**

- `PaperLib.Computability.FormulaContext`, `PaperLib.Computability.B2Context`: one-hole syntax contexts with constant-propagating substitution.
- `PaperLib.Computability.spiraRebalanceFormula`, `PaperLib.Computability.spiraRebalanceB2`: depth-balanced $U_2$ and $B_2$ formula transforms.
- `PaperLib.Computability.prattB2ToU2`: Pratt's $B_2$-to-$U_2$ balancing transform.

**Main results**

- `PaperLib.Computability.exists_split_formula`, `PaperLib.Computability.exists_split_b2`: Spira's $1/3$--$2/3$ tree-separator lemmas.
- `PaperLib.Computability.eval_spiraRebalanceFormula`, `PaperLib.Computability.depth_spiraRebalanceFormula_le`: Spira's $O(\log L)$ depth rebalancing for $U_2$ formulas.
- `PaperLib.Computability.eval_spiraRebalanceB2`, `PaperLib.Computability.depth_spiraRebalanceB2_le`: Spira's $O(\log L)$ depth rebalancing for $B_2$ formulas.
- `PaperLib.Computability.eval_prattB2ToU2`, `PaperLib.Computability.leafSize_prattB2ToU2_le`, `PaperLib.Computability.depth_prattB2ToU2_le`, `PaperLib.Computability.minU2LeafSize_le_minB2LeafSize_cube`: Pratt's cubic bound $L_{U_2}(f) \le L_{B_2}(f)^3$.

**Literature-linked results**

- *theorem, exact match* — Spira's 1/3-2/3 tree-separator lemma, O(log L) depth rebalancing for U_2 and B_2 formulas, and Pratt's cubic bound L_{U_2}(f) &lt;= L_{B_2}(f)^3. (10 declarations; Jukna 2012; Wegener 1987)

**Sources**: [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; Wegener 1987, *The Complexity of Boolean Functions*


### Frandsen–Miltersen Stack-Program Circuit Encoding

`PaperLib.Computability.Circuit.StackProgramEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/StackProgramEncoding.lean) · 16 public theorems · 17 definitions · 1,290 lines

This module implements the post-order depth-first stack-program encoding of De Morgan Boolean circuits (Frandsen–Miltersen 2005), proves that every `n`-input size-`s` single-output circuit compiles to an equivalent stack program using at most `s` apply instructions and `s + 1` push instructions — serialized at wire width `b` in at most `(s + 1) * (5 + b)` bits, and in particular at most `(s + 1) * (5 + Nat.clog 2 (n + s))` bits at canonical width `Nat.clog 2 (n + s)` (fitting inside `2 ^ n - 1` bits when `s ≤ 2 ^ n / n` and `n ≥ 256`) — and establishes an explicit multi-tape Turing machine evaluator for stack programs, all under standard Lean axioms.

**Main definitions**

- `PaperLib.Circuit.StackInstr`: stack-program instructions (`push w` and `apply op`).
- `PaperLib.Circuit.evalStackInstrs`: operational semantics of a stack program on input bits `x`.
- `PaperLib.Circuit.encodeStackInstrs`, `PaperLib.Circuit.evalStackBits`: bitstring serialization and direct step-by-step bitstring evaluator for stack programs.
- `PaperLib.Circuit.compileCircuitStack`, `PaperLib.Circuit.encodeCircuitStackBits`: general post-order DFS compiler and `b`-bit wire-width bitstring serializer for any single-output De Morgan circuit.
- `PaperLib.Circuit.encodeCircuitStack`: fixed-length `(2 ^ n - 1)`-bit padded specialization at wire width `stackWireWidth n` (`n ≥ 256`, `c.size ≤ 2 ^ n / n`).

**Main results**

- `PaperLib.Circuit.length_encodeCircuitStackBits_le`, `PaperLib.Circuit.length_encodeCircuitStackBits_clog_le`: any single-output De Morgan circuit `c` on `n` inputs serializes at wire width `b` in at most `(c.size + 1) * (5 + b)` bits, and at canonical width `Nat.clog 2 (n + c.size)` in at most `(c.size + 1) * (5 + Nat.clog 2 (n + c.size))` bits.
- `PaperLib.Circuit.evalStackBits_encodeCircuitStackBits_append`, `PaperLib.Circuit.evalStackBits_encodeCircuitStackBits_clog`: for arbitrary `n`, circuit `c`, wire width `b` with `n + c.size ≤ 2 ^ b`, and trailing padding `pad`, evaluating `encodeCircuitStackBits b c ++ pad` on `List.ofFn x` recovers `c.eval Boolean.interpretation x 0`.
- `PaperLib.Circuit.stackBits_budget_lt_two_pow`, `PaperLib.Circuit.evalStackBits_encodeCircuitStack`: fixed-length `(2 ^ n - 1)`-bit padded corollaries for `n ≥ 256` and `c.size ≤ 2 ^ n / n`.
- `PaperLib.Circuit.computableInO_evalStackBits`: evaluating `evalStackBits b w x` runs on a multi-tape Turing machine in time `O((|w| + 1) * (|w| + (|x| + |w| + 1) * (b + 1) + (Nat.log 2 |w| + 1)^2 + 1))`.

**Sources**: [Frandsen & Miltersen 2005](https://doi.org/10.1016/j.ipl.2005.03.009), *Reviewing bounds on the circuit size of the hardest functions*; [Döring, Marx & Wellnitz 2024](https://doi.org/10.1145/3618260.3649644), *Counting Small Induced Subgraphs with Edge-Monotone Properties*


### Algebraic Straight-Line Programs and Circuit Combinators

`PaperLib.Computability.Circuit.StraightLineProgram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/StraightLineProgram.lean) · 116 public theorems · 29 definitions · 1,183 lines

This module develops a universe-polymorphic foundation for algebraic straight-line programs (division-free arithmetic circuits) over a commutative ring `K` in `n` variables, evaluated in arbitrary commutative `K`-algebras `A` and universally in `MvPolynomial (Fin n) K`:

- Elementary ring operations `Computability.ArithOp` (`add`, `sub`, `mul`), evaluation `ArithOp.eval`, and homomorphism naturality (`map_eval_ringHom`, `map_eval_algHom`).
- Instructions `Computability.SLPInstr K m` (`scalarOp`, `binaryOp`), evaluation `SLPInstr.eval`, `AlgHom` naturality `SLPInstr.algHom_eval`, and index maps (`mapIdx`, `shift`, `shiftVars`).
- Straight-line programs `Computability.StraightLineProgram K n L` built from `nil` and `snoc`, node indices (`varIdx`, `lastIdx`, `castLEIdx`), node evaluation `evalNodes`, symbolic node polynomials `polyNodes`, the universal evaluation theorem `evalNodes_eq_aeval_polyNodes`, and computation predicates `ComputesPoly` and `ComputesFamily`.
- Compositional combinators: affine variable translation (`translationPrefix`, `translate`), constant synthesis (`appendZero`, `appendConst`, `appendOne`), linear sums (`sumNodes`), inner products (`dotProductNodes`), circuit composition (`composeIdx`, `compose`), and sequential concatenation (`append`).

**Main declarations**

- `Computability.ArithOp`, `ArithOp.eval`, `ArithOp.map_eval_ringHom`, `ArithOp.map_eval_algHom`.
- `Computability.SLPInstr`, `SLPInstr.eval`, `SLPInstr.algHom_eval`, `SLPInstr.mapIdx`, `SLPInstr.shift`, `SLPInstr.shiftVars`.
- `Computability.StraightLineProgram`, `evalNodes`, `polyNodes`, `evalNodes_eq_aeval_polyNodes`, `ComputesPoly`, `ComputesFamily`.
- `Computability.StraightLineProgram.translate`, `appendZero`, `appendConst`, `appendOne`, `sumNodes`, `dotProductNodes`, `compose`, `append`.

**Literature-linked results**

- *theorem, exact match* — Universal K-algebra homomorphism naturality, specialization identity evalNodes = aeval polyNodes, and correctness of affine translation and SLP composition. (7 declarations; Bürgisser, Clausen & Shokrollahi 1997; Giusti, Heintz, Morais et al. 1998; Kaltofen 1988)

**Sources**: [Bürgisser, Clausen & Shokrollahi 1997](https://doi.org/10.1007/978-3-662-03338-8), *Algebraic Complexity Theory*; [Chen, Kayal & Wigderson 2010](https://doi.org/10.1561/9781601984814), *Partial Derivatives in Arithmetic Complexity and Beyond*; [Strassen 1973](https://doi.org/10.1515/crll.1973.264.184), *Vermeidung von Divisionen.*; [Giusti, Heintz, Morais et al. 1998](https://doi.org/10.1016/s0022-4049(96)00099-0), *Straight-line programs in geometric elimination theory*; [Kaltofen 1988](https://doi.org/10.1145/42267.45069), *Greatest common divisors of polynomials given by straight-line programs*


### Andrews--Wigderson Symmetric Polynomials of Rational Root Evaluations

`PaperLib.Computability.Circuit.SymmetricRootFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/SymmetricRootFormula.lean) · 19 public theorems · 14 definitions · 1,496 lines

This module formalizes the constant-depth algebraic construction of Andrews and Wigderson inside `namespace PaperLib.Computability.Circuit`: given polynomials $f, g, h$ with $\deg(f) = m$ and $\deg(g), \deg(h) \le d$, constant-depth polynomial-size formulas and circuits compute a numerator-denominator pair $(N_r, D_0)$ over the base field $\mathbb{F}$ (without taking the roots $\alpha_i \in \overline{\mathbb{F}}$ as inputs) such that $D_0 = f_m^{m d} \prod_{i=1}^m h(\alpha_i)$ and $N_r = D_0 \cdot \mathrm{esymm}_r(g(\alpha_1)/h(\alpha_1), \dots, g(\alpha_m)/h(\alpha_m))$ whenever $(m! : \mathbb{F}) \neq 0$.

**Main definitions**

- `PaperLib.Computability.Circuit.monicEsymmToPsumPoly`, `PaperLib.Computability.Circuit.esymmToPsumPoly`, `PaperLib.Computability.Circuit.psumToEsymmPoly`, `PaperLib.Computability.Circuit.awPhiPoly`: generating-function polynomials for power-sum and elementary symmetric conversions.
- `PaperLib.Computability.Circuit.awInputs`, `PaperLib.Computability.Circuit.awUniversalCost`, `PaperLib.Computability.Circuit.awUniversalFormula`, `PaperLib.Computability.Circuit.awGeneralFormula`, `PaperLib.Computability.Circuit.awGeneralCircuit`: universal and composed constant-depth realizations of Andrews--Wigderson rational root symmetric polynomials.

**Main results**

- `PaperLib.Computability.Circuit.coeff_monicEsymmToPsumPoly`, `PaperLib.Computability.Circuit.coeff_esymmToPsumPoly`, `PaperLib.Computability.Circuit.coeff_psumToEsymmPoly`, `PaperLib.Computability.Circuit.coeff_awPhiPoly_map`: exact algebraic identities for power sums, elementary symmetric polynomials, and rational root evaluations.
- `PaperLib.Computability.Circuit.polynomial_awGeneralFormula`, `PaperLib.Computability.Circuit.polynomial_awGeneralCircuit`, `PaperLib.Computability.Circuit.productDepth_awGeneralFormula_le`, `PaperLib.Computability.Circuit.nodeCount_awGeneralFormula_le`, `PaperLib.Computability.Circuit.productDepth_awGeneralCircuit_le`, `PaperLib.Computability.Circuit.depth_awGeneralCircuit_le`, `PaperLib.Computability.Circuit.wireSize_awGeneralCircuit_le`: correctness and complexity bounds.

**Sources**: [Diakonikolas, Kane & Liu 2024](https://doi.org/10.1145/3618260.3649657), *Testing Closeness of Multivariate Distributions via Ramsey Theory*


### Monotone Polynomial-Time Separation of Clique and Chromatic Number

`PaperLib.Computability.Circuit.TardosSeparator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/TardosSeparator.lean) · 5 public theorems · 21 definitions · 1,461 lines

Collects the Lovász theta monotonicity and sandwich separation properties for clique versus colouring, the unconditional `k = 2` base case in `P`, sharpness at `c = k`, and an unconditional proof of Tardos's (1988) theorem that a monotone polynomial-time computable function separates `k`-clique from `(k - 1)`-colourable graphs under standard Lean axioms.

**Main results**

- `PaperLib.Circuit.lovaszTheta_compl_embedding_le`: monotonicity of `Gᶜ.lovaszTheta` under induced subgraph embeddings.
- `PaperLib.Circuit.lovaszTheta_compl_separates_clique_colorable`: `ω(G) ≤ ϑ(Gᶜ) ≤ χ(G)` in clique/colouring form.
- `PaperLib.Circuit.exists_monotone_twoClique_oneColorable_in_P`: unconditional base case `k = 2` in `Cslib.Complexity.P Cslib.Complexity.encGraph`.
- `PaperLib.Circuit.not_exists_clique_color_separator_eq`: sharpness showing no separator exists for `c = k`.
- `PaperLib.Circuit.tardos_monotone_clique_coloring_in_P`: Tardos (1988) monotone polynomial-time clique-colouring separator in `Cslib.Complexity.P Cslib.Complexity.encCliqueInstance`.

**Sources**: [Tardos 1988](https://doi.org/10.1007/bf02122563), *The gap between monotone and non-monotone circuit complexity is exponential*; [Grötschel, Lovász & Schrijver 1981](https://doi.org/10.1007/bf02579273), *The ellipsoid method and its consequences in combinatorial optimization*; [Lovász 1979](https://doi.org/10.1109/tit.1979.1055985), *On the Shannon capacity of a graph*


### Unbounded-Fan-In Threshold Circuits, Lookup-Table Synthesis, and `TC0` Closure

`PaperLib.Computability.Circuit.ThresholdCircuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/ThresholdCircuit.lean) · 113 public theorems · 42 definitions · 1,360 lines

Flags: states conjecture(s)

This module develops unbounded-fan-in straight-line Boolean threshold circuits (`BooleanCircuit.ThresholdCircuit`) over `BooleanCircuit.Wire`, complexity class `Computability.InTC0`, formula characterization of `BooleanCircuit.InNC1`, the open separation conjecture `Computability.TC0EqNC1`, logarithmic-width lookup-table synthesis, and uniform constant-depth composition closure under standard Lean axioms.

**Main declarations**

- `BooleanCircuit.ThresholdGate`, `BooleanCircuit.ThresholdCircuit`, `BooleanCircuit.ThresholdCircuit.eval`, `BooleanCircuit.ThresholdCircuit.Computes`, `BooleanCircuit.ThresholdCircuit.depth`, `BooleanCircuit.ThresholdCircuit.wireCount`, `BooleanCircuit.ThresholdCircuit.totalSize`: threshold gates (`compl`, `atLeast`, derived `conj`, `disj`, `maj`) and straight-line threshold circuits with depth and wire-size bounds.
- `BooleanCircuit.ThresholdCircuit.const`, `BooleanCircuit.ThresholdCircuit.compl`, `BooleanCircuit.ThresholdCircuit.mapInput`, `BooleanCircuit.ThresholdCircuit.pack`, `BooleanCircuit.ThresholdCircuit.substWires`, `BooleanCircuit.ThresholdCircuit.composeFin`, `BooleanCircuit.Circuit.toThresholdCircuit`, `BooleanCircuit.Formula.toThresholdCircuit`: combinators and embeddings from `Circuit` and `Formula`.
- `BooleanCircuit.lookupTableCircuit`, `BooleanCircuit.exists_poly_totalSize_lookupTableCircuit`: depth-3 DNF lookup-table synthesis and uniform polynomial total-size bounds for logarithmic widths.
- `Computability.InTC0`, `Computability.TC0EqNC1`, `Computability.TC0NeNC1`, `Computability.inNC1_of_depth_le_clog`, `Computability.inNC1_iff_formula`, `Computability.InTC0.compl`, `Computability.InTC0.compose_fin`, `Computability.inTC0_lookupTable_comp`, `Computability.inTC0_andBool`, `Computability.not_computes_andBool_two_of_depth_eq_zero`: `TC0` class, `NC1` formula characterization, the $\mathrm{TC}^0 = \mathrm{NC}^1$ question, constant-depth closure, and `PaperLib.BooleanFunction.andBool` witnesses.

**Literature-linked results**

- *conjecture, exact match* — Open circuit-complexity separation conjecture TC^0 != NC^1. (1 declaration; Vollmer 1999; Arora & Barak 2009; Jukna 2012)
- *theorem, close match* — Polynomial-size depth-3 threshold synthesis of logarithmic-width truth tables, equivalence of bounded-fan-in circuit NC^1 with polynomial-size logarithmic-depth formulas, and closure of TC^0 under complementation and composition. (6 declarations; Chandra, Stockmeyer & Vishkin 1984; Vollmer 1999; Savage 1998)

**Sources**: [Vollmer 1999](https://doi.org/10.1007/978-3-662-07927-0), *Introduction to Circuit Complexity: A Uniform Approach*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; Savage 1998, *Models of Computation: Exploring the Power of Computing*; [Chandra, Stockmeyer & Vishkin 1984](https://doi.org/10.1137/0213028), *Constant depth reducibility*


### Bounded-Depth Linear-Threshold Circuits and Polynomial-Time Weak PAC Learning

`PaperLib.Computability.Circuit.ThresholdCircuitLearning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/ThresholdCircuitLearning.lean) · 21 public theorems · 8 definitions · 1,107 lines

This module defines bounded-depth, bounded-size directed acyclic real-weight linear-threshold circuits with per-gate thresholds (`ThresholdCircuit`, `thresholdCircuitClass`), deterministic and probabilistic (PPT) polynomial-time weak PAC learnability (`IsWeaklyPolyTimePACLearnable`, `IsWeaklyPPTPACLearnable`), and the canonical cryptographic learning-hardness conjectures for constant-depth polynomial-size linear-threshold circuits (`TC0LearningHardnessConjecture` and `TC0PPTLearningHardnessConjecture`), proved strictly under standard Lean axioms.

**Main definitions**

- `PaperLib.Computability.ThresholdCircuit`: directed acyclic real-weight linear-threshold circuits over `{0, 1}^n` partitioned by topological layer, with per-gate real thresholds `threshold`.
- `PaperLib.Computability.ThresholdCircuit.gateVal`, `PaperLib.Computability.ThresholdCircuit.eval`: recursive gate evaluation and circuit output on bitstrings.
- `PaperLib.Computability.thresholdCircuitClass`: the Boolean concept class of `n`-input linear-threshold circuits of bounded depth and size.
- `PaperLib.Computability.IsWeaklyPolyTimePACLearnable`: deterministic multi-tape Turing machine polynomial-time weak PAC learnability of a parameterized Boolean concept family over `{0, 1}^n`.
- `PaperLib.Computability.IsWeaklyPPTPACLearnable`: probabilistic polynomial-time (PPT) weak PAC learnability of a parameterized Boolean concept family over `{0, 1}^n`, matching the standard randomized-learner formulation in cryptographic learning-hardness literature.
- `PaperLib.Computability.TC0LearningHardnessConjecture` and `PaperLib.Computability.TC0PPTLearningHardnessConjecture`: canonical cryptographic hardness conjectures asserting the existence of a constant depth `L ≥ 1` and polynomial size bound `p(n) = C_s * (n + 1)^k_s` such that depth-`L`, size-`p(n)` linear-threshold circuits are not weakly PAC learnable in deterministic polynomial time (respectively, in PPT).

**Main results**

- `PaperLib.Computability.ThresholdCircuit.gateVal_eq`: dense gate-evaluation recurrence summing over all internal gates.
- `PaperLib.Computability.halfspace_mem_thresholdCircuitClass`, `PaperLib.Computability.const_mem_thresholdCircuitClass`, `PaperLib.Computability.inter_halfspaces_mem_thresholdCircuitClass`: single-gate capture of all affine linear-threshold functions (and constants) in `thresholdCircuitClass n 1 1`, and depth-2 capture of intersections of `m` halfspaces in `thresholdCircuitClass n 2 (m + 1)`.
- `PaperLib.Computability.IsWeaklyPolyTimePACLearnable.mono`, `PaperLib.Computability.IsWeaklyPPTPACLearnable.mono`, `PaperLib.Computability.IsWeaklyPolyTimePACLearnable.to_ppt`: antitonicity of deterministic and PPT weak PAC learnability and lifting from deterministic learners to PPT learners.
- `PaperLib.Computability.isWeaklyPolyTimePACLearnable_const` and `PaperLib.Computability.isWeaklyPPTPACLearnable_const`: unconditional positive witnesses that the two-function constant Boolean class is weakly PAC learnable in deterministic polynomial time and in PPT.
- `PaperLib.Computability.not_isWeaklyPPTPACLearnable_univ` and `PaperLib.Computability.not_isWeaklyPolyTimePACLearnable_univ`: unconditional information-theoretic impossibility of weakly PAC learning the family of all Boolean functions in polynomial sample complexity (even for randomized learners).
- `PaperLib.Computability.tc0LearningHardnessConjecture_iff`, `PaperLib.Computability.tc0PPTLearningHardnessConjecture_iff`, `PaperLib.Computability.TC0PPTLearningHardnessConjecture.to_polyTime`, `PaperLib.Computability.TC0LearningHardnessConjecture.not_of_polyTime_reduction`, and `PaperLib.Computability.TC0PPTLearningHardnessConjecture.not_of_ppt_reduction`: unfolding characterizations, implication from PPT hardness to deterministic hardness, and generic reduction transfers.

**Sources**: [Krause & Lucks 2001](https://doi.org/10.1007/s000370100002), *Pseudorandom functions in $ \textit{TC}^{0} $ and cryptographic limitations to proving lower bounds*; [Klivans & Sherstov 2008](https://doi.org/10.1016/j.jcss.2008.07.008), *Cryptographic hardness for learning intersections of halfspaces*; [Valiant 1984](https://doi.org/10.1145/1968.1972), *A theory of the learnable*; [Naor & Reingold 2004](https://doi.org/10.1145/972639.972643), *Number-theoretic constructions of efficient pseudo-random functions*; [Kearns & Valiant 1994](https://doi.org/10.1145/3749740.3749747), *Cryptographic Limitations on Learning Boolean Formulae and Finite Automata*


### Torus Polynomial Approximation of Boolean Functions and Linear-Programming Duality

`PaperLib.Computability.Circuit.TorusPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/TorusPolynomial.lean) · 62 public theorems · 15 definitions · 1,257 lines

A real multivariate polynomial `P ∈ ℝ[X₁, …, Xₙ]` is a torus polynomial that `ε`-approximates a Boolean function `f : {0, 1}ⁿ → {0, 1}` if there exists an integer function `Z : {0, 1}ⁿ → ℤ` such that `|P(a) - f(a) / 2 - Z(a)| ≤ ε` for every Boolean input `a ∈ {0, 1}ⁿ`, meaning that `P(a)` approximates `f(a) / 2` in the additive torus `ℝ / ℤ`. The minimum total degree of such a polynomial is the torus approximation degree `torusDegree ε f`, and restricting `P` to symmetric polynomials gives the symmetric torus approximation degree `symTorusDegree ε f`.

**Main definitions**

- `PaperLib.TorusPolynomial.setToBitString`, `PaperLib.TorusPolynomial.bitStringToSet`, `PaperLib.TorusPolynomial.finsetEquivBitString`: canonical equivalence between `Finset (Fin n)` and `Cslib.BitString n`.
- `PaperLib.TorusPolynomial.evalBool`: evaluation of `P : MvPolynomial (Fin n) ℝ` on a bit string.
- `PaperLib.TorusPolynomial.IsTorusApprox`, `PaperLib.TorusPolynomial.IsSymTorusApprox`: asymmetric and symmetric `ε`-torus polynomial approximation predicates.
- `PaperLib.TorusPolynomial.torusDegree`, `PaperLib.TorusPolynomial.symTorusDegree`: minimum total degree of an (asymmetric or symmetric) `ε`-torus polynomial approximating `f`.
- `PaperLib.TorusPolynomial.inclusionMatrix`: the `{S | #S ≤ d} × Finset (Fin n)` set-inclusion matrix `M(n, d)` with entries `1_{S ⊆ T}`.
- `PaperLib.TorusPolynomial.binomialMatrix`: the `Fin (d + 1) × Fin (n + 1)` binomial matrix `M̂(n, d)` with entries `Nat.choose i j`.

**Main results**

- `PaperLib.TorusPolynomial.exists_isTorusApprox_zero_lowWeight`: normalization eliminating the integer part `Z(a)` on all inputs of Hamming weight at most `d`.
- `PaperLib.TorusPolynomial.lt_torusDegree_iff`: LP-duality characterization of `d < torusDegree`.
- `PaperLib.TorusPolynomial.lt_symTorusDegree_iff`: LP-duality characterization of `d < symTorusDegree` for symmetric Boolean functions.
- `PaperLib.TorusPolynomial.lt_torusDegree_of_odd_int_ker`, `PaperLib.TorusPolynomial.lt_symTorusDegree_of_odd_int_ker`: odd-parity short integer nullspace witness criteria for torus degree lower bounds.

**Sources**: [Kupferman 2022](https://doi.org/10.1561/0400000083), *Multi-Valued Reasoning about Reactive Systems*; [Bhrushundi, Hosseini, Lovett & Karingula 2018](https://doi.org/10.4230/lipics.itcs.2019.13), *Torus Polynomials: An Algebraic Approach to ACC Lower Bounds*


### Truth-Table and Prefix Truth-Table Generators for Circuit Lower Bounds

`PaperLib.Computability.Circuit.TruthTableGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/TruthTableGenerator.lean) · 14 public theorems · 10 definitions · 1,206 lines

This module defines the uniform prefix truth-table generator `evalPtt` (backed by compact circuit encodings of length `compactLen s = 5 * s * Nat.log 2 s`) and the full exponential truth-table generator `evalTt` (backed by Frandsen–Miltersen stack programs of length `2 ^ n - 1`), proves that avoiding their ranges yields strict De Morgan circuit-size lower bounds, and establishes explicit multi-tape Turing machine time and space bounds for both generators, all under standard Lean axioms.

**Main definitions**

- `PaperLib.Circuit.evalPttPrefix`: evaluates a compact-encoded circuit on the first `M` binary inputs of length `n`.
- `PaperLib.Circuit.evalPtt`: prefix truth-table generator mapping `{0, 1}^{compactLen s}` to `{0, 1}^{compactLen s + 1}`.
- `PaperLib.Circuit.evalTt`: full truth-table generator mapping `{0, 1}^{2 ^ n - 1}` stack programs to `{0, 1}^{2 ^ n}`.

**Main results**

- `PaperLib.Circuit.evalPtt_avoid_implies_hard`: avoiding `evalPtt n s` implies circuit complexity strictly greater than `s` (for `12 ≤ n ≤ s` and `compactLen s + 1 ≤ 2 ^ n`).
- `PaperLib.Circuit.evalTt_avoid_implies_hard`: avoiding `evalTt n` implies circuit complexity strictly greater than `2 ^ n / n` (for `256 ≤ n`).
- `PaperLib.Circuit.computableInO_natAdd_linear`: linear-time binary addition on `encNat`.
- `PaperLib.Circuit.computableInO_fixedBits`: linear-time generation of `fixedBits n k`.
- `PaperLib.Circuit.computableInO_compactLen`: `O((log s + 1)^3)` computation of `compactLen s`.
- `PaperLib.Circuit.computableInO_evalPtt`: multi-tape TM evaluation of `evalPtt n s w` in time `O(s^3 (log s)^2)` on compact encodings of length `compactLen s` with `n ≤ s`.
- `PaperLib.Circuit.computableInO_evalTt`: multi-tape TM evaluation of `evalTt n w` in exponential time `2^{O(n)}` on length-`2 ^ n - 1` stack programs.

**Sources**: [Frandsen & Miltersen 2005](https://doi.org/10.1016/j.ipl.2005.03.009), *Reviewing bounds on the circuit size of the hardest functions*; [Korten 2022](https://doi.org/10.1109/focs52979.2021.00051), *The Hardest Explicit Construction*; [Döring, Marx & Wellnitz 2024](https://doi.org/10.1145/3618260.3649644), *Counting Small Induced Subgraphs with Edge-Monotone Properties*


### Bounded-Depth $\Sigma_1 / \Pi_1$ De Morgan Formulas and Tseitin $3$-$\mathrm{CNF}$ Compilation

`PaperLib.Computability.Circuit.Tseitin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/Tseitin.lean) · 47 public theorems · 15 definitions · 696 lines

Flags: 1 formalization caveat

This module formalizes variable support, list disjunctions and conjunctions, propositional tautologies, $\Sigma_1 / \Pi_1$ bounded-depth De Morgan formula classes, and linear-size $3$-$\mathrm{CNF}$ Tseitin formula compilation for `BooleanCircuit.Circuit`:

- **Formula variable support, list connectives, and tautologies**: `BooleanCircuit.Formula.vars`, `BooleanCircuit.Formula.disjList` (injective on `List (Formula α)`), `BooleanCircuit.Formula.conjList`, `BooleanCircuit.Formula.substBool`, and `BooleanCircuit.Formula.IsTautology`.
- **Bounded-depth $\Sigma_1 / \Pi_1$ De Morgan classes**: `BooleanCircuit.Formula.IsLiteral`, `BooleanCircuit.Formula.IsWidth3Clause`, `BooleanCircuit.Formula.IsWidth3Term`, `BooleanCircuit.Formula.IsPiDepthOne`, and `BooleanCircuit.Formula.IsSigmaDepthOne`, together with variable-renaming closure under `Formula.mapInput`.
- **Tseitin $3$-$\mathrm{CNF}$ circuit compilation**: `BooleanCircuit.tseitinEnv` and `BooleanCircuit.Circuit.tseitinFormula`, proving $\Pi$-depth-$1$ membership, variable-index bounds `< m + C.size`, linear gate-size bound `≤ 14 * C.size + 2`, deterministic gate-value uniqueness on satisfying assignments, and exact equisatisfiability.

**Main declarations**

- `BooleanCircuit.Formula.vars`, `BooleanCircuit.Formula.disjList`, `BooleanCircuit.Formula.disjList_injective`, `BooleanCircuit.Formula.conjList`, `BooleanCircuit.Formula.substBool`, `BooleanCircuit.Formula.IsTautology`: variable support, injective formal disjunction lists, conjunction lists, partial Boolean substitution, and propositional tautologies.
- `BooleanCircuit.Formula.IsLiteral`, `BooleanCircuit.Formula.IsWidth3Clause`, `BooleanCircuit.Formula.IsWidth3Term`, `BooleanCircuit.Formula.IsPiDepthOne`, `BooleanCircuit.Formula.IsSigmaDepthOne`: bounded-depth $\Sigma_1 / \Pi_1$ De Morgan classes.
- `BooleanCircuit.tseitinEnv`, `BooleanCircuit.Circuit.tseitinFormula`, `BooleanCircuit.Circuit.isPiDepthOne_tseitinFormula`, `BooleanCircuit.Circuit.vars_tseitinFormula_lt`, `BooleanCircuit.Circuit.gateSize_tseitinFormula_le`, `BooleanCircuit.Circuit.gateVal_eq_of_eval_tseitinFormula`, `BooleanCircuit.Circuit.eval_tseitinFormula_tseitinEnv`, `BooleanCircuit.Circuit.exists_eval_tseitinFormula_iff`: Tseitin $3$-$\mathrm{CNF}$ translation and equisatisfiability.

**Literature-linked results**

- *theorem, exact match* — Tseitin's theorem: every size-s De Morgan circuit compiles into an equisatisfiable 3-CNF formula of linear size (&lt;= 14s + 2) whose satisfying assignments uniquely determine all internal gate values. (6 declarations; Tseitin 1968; Arora & Barak 2009; Jukna 2012)

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; Wegener 1987, *The Complexity of Boolean Functions*; [Tseitin 1968](https://zbmath.org/0205.00402), *On the complexity of derivation in propositional calculus*


### Unbounded-Fan-In Circuits, Classes $\mathsf{AC}^0$ and $\mathsf{NC}^1$, and Parity

`PaperLib.Computability.Circuit.UnboundedFanIn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/UnboundedFanIn.lean) · 50 public theorems · 22 definitions · 705 lines

This module formalizes straight-line Boolean circuits with unbounded-fan-in conjunction and disjunction gates, combinational and alternating depth measures, non-uniform circuit-family predicates for $\mathsf{AC}^0$ and $\mathsf{NC}^1$, the canonical inclusion of fan-in-$2$ De Morgan circuits into unbounded-fan-in circuits, and an explicit balanced binary exclusive-or tree placing global Boolean parity in $\mathsf{NC}^1$, under standard Lean axioms.

**Main declarations**

- `BooleanCircuit.UnboundedGate`, `BooleanCircuit.UnboundedCircuit`: unbounded-fan-in De Morgan gates (`compl`, finite `inf`, finite `sup`) and straight-line circuits over arbitrary input index types.
- `BooleanCircuit.UnboundedCircuit.eval`, `BooleanCircuit.UnboundedCircuit.Computes`, `BooleanCircuit.UnboundedCircuit.depth`, `BooleanCircuit.UnboundedCircuit.altDepth`: Boolean evaluation, function computation, full combinational depth, and negation-free alternating depth (`altDepth ≤ depth`).
- `BooleanCircuit.Circuit.toUnbounded`: size-, evaluation-, and depth-preserving inclusion of fan-in-$2$ `BooleanCircuit.Circuit` into `BooleanCircuit.UnboundedCircuit`.
- `BooleanCircuit.InAC0`, `BooleanCircuit.InNC1`: non-uniform bounded-depth unbounded-fan-in and logarithmic-depth bounded-fan-in polynomial-size Boolean function families on `Fin n → Bool`.
- `BooleanCircuit.parityCircuit`, `BooleanCircuit.parity_in_nc1`: explicit logarithmic-depth, quadratic-size fan-in-$2$ De Morgan circuit family computing `BooleanFunction.parity`.

**Literature-linked results**

- *theorem, exact match* — Alternating-depth bound, depth-preserving inclusion of fan-in-2 circuits into unbounded-fan-in circuits, and O(log n)-depth quadratic-size synthesis placing global Boolean parity in NC^1. (7 declarations; Furst, Saxe & Sipser 1984; Chandra, Stockmeyer & Vishkin 1984; Vollmer 1999; Savage 1998)

**Sources**: [Vollmer 1999](https://doi.org/10.1007/978-3-662-07927-0), *Introduction to Circuit Complexity: A Uniform Approach*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; Wegener 1987, *The Complexity of Boolean Functions*; [Furst, Saxe & Sipser 1984](https://doi.org/10.1007/bf01744431), *Parity, circuits, and the polynomial-time hierarchy*; [Chandra, Stockmeyer & Vishkin 1984](https://doi.org/10.1137/0213028), *Constant depth reducibility*; Savage 1998, *Models of Computation: Exploring the Power of Computing*


### Uniform Polynomial-Time Construction of Prefix Truth-Table Circuits

`PaperLib.Computability.Circuit.UniformPrefixTable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/UniformPrefixTable.lean) · 2 public theorems · 4 definitions · 1,095 lines

This module proves that the explicit prefix truth-table generator circuit family `pttCode` and `pttCircuit` defined in `PaperLib.Computability.Circuit.PrefixTruthTable` is uniformly constructible in polynomial time on a multi-tape Turing machine, under standard Lean axioms.

**Main results**

- `PaperLib.Circuit.computableInPolyTime_pttCode`: `(1^n, 1^s) ↦ pttCode n s` is computable in polynomial time.
- `PaperLib.Circuit.computableInPolyTime_pttCircuit_code`: for any polynomial-time unary-bounded `s : ℕ → ℕ`, `1^n ↦ (pttCircuit n (s n)).code` is computable in polynomial time.

**Sources**: [Korten 2022](https://doi.org/10.1109/focs52979.2021.00051), *The Hardest Explicit Construction*; [Döring, Marx & Wellnitz 2024](https://doi.org/10.1145/3618260.3649644), *Counting Small Induced Subgraphs with Edge-Monotone Properties*


### Binary Union Circuits (Union DAGs), Homomorphic Pullbacks, and Endpoint Counting

`PaperLib.Computability.Circuit.UnionDAG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/UnionDAG.lean) · 21 public theorems · 11 definitions · 843 lines

This module defines the free idempotent commutative semigroup interpretation (`finsetUnionInterp`) of `Cslib.Circuits.Prefix.prefixSignature` circuits on `Finset (Fin n)`, together with a compact binary union straight-line program representation (`UnionDAG n`) eliminating unary identity gates.

**Main definitions**

- `PaperLib.Computability.Circuit.finsetUnionInterp`: evaluation of `prefixSignature` gates on `Finset (Fin n)` by binary set union (`mul`) and identity (`id`), realizing the free idempotent commutative semigroup on `n` generators.
- `PaperLib.Computability.Circuit.UnionDAG`: binary union straight-line program on `n` singleton inputs.
- `PaperLib.Computability.Circuit.UnionDAG.eval`: wire evaluation of a `UnionDAG`.
- `PaperLib.Computability.Circuit.UnionDAG.ComputesRangeSet`: predicate asserting that a `UnionDAG` computes every interval `[a, b]` in a query set `Q`.
- `PaperLib.Computability.Circuit.preimageFinset`: preimage of a `Finset (Fin n)` under an embedding `f : Fin m ↪ Fin n`.
- `PaperLib.Computability.Circuit.UnionDAG.IsActive`, `PaperLib.Computability.Circuit.UnionDAG.IsInactiveHit`: active and inactive hitting gates with respect to an embedded subset.

**Main results**

- `PaperLib.Computability.Circuit.exists_unionDAG_of_program`: converts any `prefixSignature` program into a `UnionDAG` of size equal to its binary gate count.
- `PaperLib.Computability.Circuit.exists_pullback_unionDAG`: homomorphic pullback of a `UnionDAG` onto an embedded subset of size equal to the number of active gates.
- `PaperLib.Computability.Circuit.exists_restrict_unionDAG`: restriction of a `UnionDAG` to wires contained in an embedded subset.
- `PaperLib.Computability.Circuit.exists_inactiveHit_min'`, `PaperLib.Computability.Circuit.exists_inactiveHit_max'`: inactive hitting-gate witnesses for external minima and maxima of hitting wires.
- `PaperLib.Computability.Circuit.unionDAG_card_nonSingleton_le_size`: any `UnionDAG` computing a set `Q` of non-singleton ranges has size at least `Q.card`.

**Sources**: [Chazelle & Rosenberg 1991](https://doi.org/10.1142/s0218195991000049), *THE COMPLEXITY OF COMPUTING PARTIAL SUMS OFF-LINE*


### Well-Behaved Linear Arithmetic Circuits and Polynomial-Time Rational Evaluation

`PaperLib.Computability.Circuit.WellBehavedArithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/WellBehavedArithmetic.lean) · 28 public theorems · 29 definitions · 1,160 lines

This module formalizes linear/comparison arithmetic circuits over the gate set `{+, -, ×, max, min, >}` with scalar constants and proves that circuits of logarithmic multiplication depth can be evaluated in deterministic polynomial time on multi-tape Turing machines, under standard Lean axioms:

1. **Syntax and semantics**: `PaperLib.WellBehavedArithmetic.LinearArithOp` and `PaperLib.WellBehavedArithmetic.linearArithSignature` equip `Cslib.Circuits.Circuit` with binary operations `{add, sub, mul, max, min, gt}` and scalar constants `const c`. Over `ℚ` and `ℝ`, rational evaluation agrees identically with real evaluation on rational inputs (`PaperLib.WellBehavedArithmetic.eval_realInterpretation_ratCast`).
2. **Multiplication depth and common-denominator bit-length control**: Charging cost `1` to `mul` gates and `0` to `{add, sub, max, min, gt, const}` defines `mulDepth c = c.depthWith mulCost`. Along any computation of multiplication depth `≤ cap` over `t` gates, every intermediate wire is expressible with denominator `D ^ (2 ^ d)` and numerator bounded by `(2 ^ t * M₀ * D) ^ (2 ^ d)`, preventing exponential blow-up across arbitrarily deep linear/comparison subcircuits.
3. **Polynomial-time Turing machine evaluation**: For every fixed logarithmic multiplication-depth factor `c₀ : ℕ`, `PaperLib.WellBehavedArithmetic.evalWellBehavedOutputs` is computable in polynomial time (`Turing.MultiTapeTM.ComputableInPolyTime`) and agrees with exact circuit evaluation on every circuit satisfying `mulDepth c ≤ c₀ * (Nat.log 2 (c.size + 1) + 1)`.

**Main definitions**

- `PaperLib.WellBehavedArithmetic.LinearArithBinOp`: binary gate tags `add | sub | mul | max | min | gt`.
- `PaperLib.WellBehavedArithmetic.LinearArithOp`: gate operations (binary operations and constants).
- `PaperLib.WellBehavedArithmetic.linearArithSignature`: circuit signature for linear/comparison arithmetic circuits.
- `PaperLib.WellBehavedArithmetic.linearArithInterpretation`, `PaperLib.WellBehavedArithmetic.ratInterpretation`, `PaperLib.WellBehavedArithmetic.realInterpretation`: semantics over ordered rings, `ℚ`, and `ℝ`.
- `PaperLib.WellBehavedArithmetic.mulDepth`, `PaperLib.WellBehavedArithmetic.IsWellBehaved`: multiplication depth and logarithmic multiplication-depth predicate.
- `PaperLib.WellBehavedArithmetic.encLinearArithCircuit`: binary encoding of rational linear arithmetic circuits.
- `PaperLib.WellBehavedArithmetic.evalWellBehavedCode`, `PaperLib.WellBehavedArithmetic.evalWellBehavedOutputs`: bounded-multiplication-depth runtime evaluators.

**Main results**

- `PaperLib.WellBehavedArithmetic.eval_realInterpretation_ratCast`: exact compatibility between `ℚ` and `ℝ` circuit evaluation on rational inputs.
- `PaperLib.WellBehavedArithmetic.evalWellBehavedOutputs_eq_of_isWellBehaved`: exactness of the runtime evaluator on all `c₀`-well-behaved circuits.
- `PaperLib.WellBehavedArithmetic.computableInPolyTime_evalWellBehavedCode`, `PaperLib.WellBehavedArithmetic.computableInPolyTime_evalWellBehavedOutputs`, `PaperLib.WellBehavedArithmetic.computableInPolyTime_evalWellBehavedCircuit`: polynomial-time multi-tape Turing machine certificates.

**Sources**: [Allender, Bürgisser, Kjeldgaard-Pedersen & Miltersen 2009](https://doi.org/10.1137/070697926), *On the Complexity of Numerical Analysis*; [Etessami & Yannakakis 2010](https://doi.org/10.1137/080720826), *On the Complexity of Nash Equilibria and Other Fixed Points*; [Fearnley, Goldberg, Hollender & Savani 2022](https://doi.org/10.1145/3568163), *The Complexity of Gradient Descent: CLS = PPAD ∩ PLS*


### Boolean Algebra Homomorphism Semantics for Iterated Wire Substitution

`PaperLib.Computability.Circuit.WireHomomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/WireHomomorphism.lean) · 7 public theorems · 0 definitions · 185 lines

This module proves that bounded-lattice homomorphisms between Boolean algebras commute with two-stage wire substitution, two-stage gate substitution, multi-output circuit evaluation, and sequential multi-output circuit composition, together with associativity and three-stage size additivity of `BooleanCircuit.MultiCircuit.comp` under standard Lean axioms.

**Main declarations**

- `wireSubst_comp_evalVal_hom_gen`, `wireSubst_comp_evalVal_hom`, `gateSubst_comp_evalVal_hom`, `multiCircuit_eval_hom`, `multiCircuit_comp_eval_hom`, `multiCircuit_comp_assoc_eval`, and `multiCircuit_comp_size_add`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural properties for two-stage Boolean wire and De Morgan gate substitution homomorphisms and multi-output circuit composition. (7 declarations; Jukna 2012)

**Sources**: [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*


### The Zero-Preserving Zhegalkin Boolean Basis `{⊕, ∧}` and Post's Clone `T₀`

`PaperLib.Computability.Circuit.ZeroPreservingBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Circuit/ZeroPreservingBasis.lean) · 14 public theorems · 4 definitions · 462 lines

Develops the circuit and straight-line program theory of the constant-free algebraic Boolean basis `{⊕, ∧}` (`ZeroPreservingCircuit.Op`, binary exclusive-or and conjunction over `Bool`), proved unconditionally under standard Lean axioms:

1. **Zero-preservation invariant and incompleteness**: every wire in every `{⊕, ∧}`-program and every output of every `{⊕, ∧}`-circuit evaluates to `false` on the all-`false` input `fun _ ↦ false`. Consequently, `{⊕, ∧}` is not complete (`¬ interpretation.IsComplete`), and for `n = 0` no single-output `{⊕, ∧}`-circuit exists (`IsEmpty (Circuit signature 0 1)`).
2. **Exact Post-`T₀` / positive-Davio completeness criterion**: a single-output Boolean function `f : BooleanFunction n` is computed by a `{⊕, ∧}`-circuit (`ecomplexity interpretation (single f) ≠ ⊤`) if and only if `0 < n ∧ IsZeroPreserving f` (`f (fun _ ↦ false) = false`), with an explicit positive-Davio synthesis bound of at most `4 * 2 ^ (n - 1) - 3` gates.
3. **Simulation into `{1, ⊕, ∧}` and representation multiplicity**: `{1, ⊕, ∧}` simulates `{⊕, ∧}` with unit gate cost, and every computable Boolean function over `{⊕, ∧}` admits infinitely many distinct `{⊕, ∧}`-circuits of arbitrarily large gate counts.

**Main definitions**

- `PaperLib.ZeroPreservingCircuit.Op`, `PaperLib.ZeroPreservingCircuit.signature`, `PaperLib.ZeroPreservingCircuit.interpretation`: the constant-free Boolean basis `{⊕, ∧}`.
- `PaperLib.ZeroPreservingCircuit.IsZeroPreserving`: predicate `f (fun _ ↦ false) = false` defining Post's clone `T₀` of zero-preserving `n`-ary Boolean functions.

**Main results**

- `PaperLib.ZeroPreservingCircuit.program_eval_false`, `PaperLib.ZeroPreservingCircuit.circuit_eval_false`, `PaperLib.ZeroPreservingCircuit.isZeroPreserving_of_computes`, `PaperLib.ZeroPreservingCircuit.not_isComplete`: zero-preservation invariant and incompleteness of `{⊕, ∧}`.
- `PaperLib.ZeroPreservingCircuit.isEmpty_circuit_zero`: emptiness of `Circuit signature 0 1`.
- `PaperLib.ZeroPreservingCircuit.synthesis_of_isZeroPreserving`, `PaperLib.ZeroPreservingCircuit.exists_circuit_iff`, `PaperLib.ZeroPreservingCircuit.ecomplexity_ne_top_iff`: positive-Davio synthesis and exact characterization of functions computable over `{⊕, ∧}`.
- `PaperLib.ZeroPreservingCircuit.zhegalkin_simulatesWithCost`, `PaperLib.ZeroPreservingCircuit.exists_circuit_size_ge`: unit-cost embedding into Zhegalkin's `{1, ⊕, ∧}` basis and existence of arbitrarily large equivalent `{⊕, ∧}`-circuits.

**Sources**: [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Post 1942](https://doi.org/10.1515/9781400882366), *The Two-Valued Iterative Systems of Mathematical Logic. (AM-5)*


