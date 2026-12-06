# Complexity — VertexCover – ZeroOneIP

Area `PaperLib.Computability.Complexity` of DeepMind's PaperLib: 510 modules, 12,079 public theorems, 6,129 definitions. This file is part 6 of 6 (6 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `VertexCover` | 42 | Canonical Vertex Cover, $\mathrm{NP}$-Completeness, and Restricted Graph Parameters |
| `WeightedIndependentSet` | 50 | Canonical Weighted Independent Set, Binary Weight Verification, and $\mathrm{NP}$-Completeness |
| `WordBlumMeasure` | 37 | Acceptable Word Numberings and Blum Complexity Measures |
| `XorLemma` | 32 | Yao's XOR Lemma |
| `ZeroOneILP` | 48 | 0–1 Integer Linear Programming Feasibility: $\mathrm{NP}$-Completeness and Polyhedral Isolation |
| `ZeroOneIP` | 40 | Zero-One Integer Programming Feasibility and Unconditional $\mathrm{NP}$-Completeness |

### Canonical Vertex Cover, $\mathrm{NP}$-Completeness, and Restricted Graph Parameters

`PaperLib.Computability.Complexity.VertexCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Complexity/VertexCover.lean) · 42 public theorems · 9 definitions · 460 lines

Formalizes the canonical Vertex Cover decision problem (`Computability.vertexCoverLanguage`) over `SimpleGraph.FinGraph × ℕ` with the row-major adjacency-plus-unary encoding `Computability.encodeIndependentSet`, proves the Gallai complement equivalence with `Computability.independentSetLanguage`, establishes bidirectional polynomial-time Karp reductions between Vertex Cover and Independent Set (`Computability.vertexCoverToIndependentSet`, `Computability.independentSetToVertexCover`) yielding $\mathrm{NP}$ membership and unconditional $\mathrm{NP}$-completeness (`Computability.vertexCoverLanguage_inNP`, `Computability.vertexCoverLanguage_isNPComplete`), and develops reusable subtype-encoding and Karp-transfer infrastructure (`Computability.RestrictedGraphParam`, `Computability.encodeRestrictedGraphParam`, `Computability.restrictGraphLanguage`) for graph-class-restricted parameterized decision problems under standard Lean axioms.

**Main declarations**

- **Vertex Cover language & Gallai complement duality**: `Computability.vertexCoverLanguage`, `Computability.mem_vertexCoverLanguage_iff_vertexCoverNum_le`, `Computability.mem_vertexCoverLanguage_iff_independentSet`, `Computability.mem_independentSetLanguage_iff_vertexCover`, `Computability.yesWitnessVertexCover`, `Computability.noWitnessVertexCover`, `Computability.exists_mem_and_not_mem_vertexCoverLanguage`.
- **Complement Karp reductions, $\mathrm{NP}$ membership, & $\mathrm{NP}$-completeness**: `Computability.vertexCoverToIndependentSet`, `Computability.independentSetToVertexCover`, `Computability.polyTimeManyOneReducible_vertexCover_independentSet`, `Computability.polyTimeManyOneReducible_independentSet_vertexCover`, `Computability.vertexCoverLanguage_inNP`, `Computability.polyTimeManyOneReducible_threeSAT_vertexCover`, `Computability.vertexCoverLanguage_isNPHard`, `Computability.vertexCoverLanguage_isNPComplete`, `Computability.inP_vertexCoverLanguage_iff_eq`.
- **Restricted graph-parameter subtype infrastructure**: `Computability.RestrictedGraphParam`, `Computability.encodeRestrictedGraphParam`, `Computability.encodeRestrictedGraphParam_injective`, `Computability.computableInPolyTime_subtypeVal_restrictedGraphParam`, `Computability.restrictGraphLanguage`, `Computability.InP.restrictGraphLanguage`, `Computability.InNP.restrictGraphLanguage`, `Computability.RestrictedGraphParam.mapPred`.

**Literature-linked results**

- *theorem, exact match* — Canonical Vertex Cover decision language and bidirectional complement reductions with Independent Set. (3 declarations; Karp 2009; Garey & Johnson 1979)
- *theorem, exact match* — Vertex-cover / independent-set complement duality, NP membership, Karp reductions, unconditional NP-completeness of Vertex Cover, and P = NP collapse criterion. (9 declarations; Karp 2009; Garey, Johnson & Stockmeyer 1976; Garey & Johnson 1979; Arora & Barak 2009)

**Sources**: Garey & Johnson 1979, *Computers and Intractability: A Guide to the Theory of NP-Completeness*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Karp 2009](https://doi.org/10.1007/978-3-540-68279-0_8), *Reducibility Among Combinatorial Problems*; [Garey, Johnson & Stockmeyer 1976](https://doi.org/10.1016/0304-3975(76)90059-1), *Some simplified NP-complete graph problems*


### Canonical Weighted Independent Set, Binary Weight Verification, and $\mathrm{NP}$-Completeness

`PaperLib.Computability.Complexity.WeightedIndependentSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Complexity/WeightedIndependentSet.lean) · 50 public theorems · 11 definitions · 789 lines

Flags: 1 formalization caveat

Formalizes the maximum-weight independent set functional (`SimpleGraph.maxIndepSetWeight`) and the canonical binary-encoded Weighted Independent Set (equivalently, Weighted Stable Set) decision problem (`Computability.WeightedIndependentSetInstance`, `Computability.weightedIndependentSetLanguage`) under `Computability.encodeWeightedIndependentSet`. Establishes polynomial-time binary list indexing, unary-to-binary conversion, and instance extractors, proves unconditional $\mathrm{NP}$ membership (`Computability.weightedIndependentSetLanguage_inNP`) via deterministic polynomial-time multi-precision binary addition and comparison on `ArrayMachine`, constructs the unit-weight polynomial-time reduction `Computability.independentSetToWeighted` from unweighted Independent Set, and deduces unconditional $\mathrm{NP}$-hardness, $\mathrm{NP}$-completeness, and the $\mathrm{P} = \mathrm{NP}$ collapse criterion strictly under standard Lean axioms.

**Main declarations**

- **Maximum-weight independent set functional (`SimpleGraph.*`)**: `SimpleGraph.maxIndepSetWeight`, `SimpleGraph.IsIndepSet.sum_le_maxIndepSetWeight`, `SimpleGraph.exists_isIndepSet_sum_eq_maxIndepSetWeight`, `SimpleGraph.maxIndepSetWeight_le_iff`, `SimpleGraph.le_maxIndepSetWeight_iff`, `SimpleGraph.maxIndepSetWeight_zero`, `SimpleGraph.maxIndepSetWeight_one`, `SimpleGraph.maxIndepSetWeight_bot`.
- **Carrier, binary encoding, language, & witnesses (`Computability.*`)**: `Computability.WeightedIndependentSetInstance`, `Computability.WeightedIndependentSetInstance.toFinGraph`, `Computability.encodeWeightedIndependentSet`, `Computability.encodeWeightedIndependentSet_injective`, `Computability.length_encodeWeightedIndependentSet`, `Computability.weightedIndependentSetLanguage`, `Computability.mem_weightedIndependentSetLanguage_iff_le_maxIndepSetWeight`, `Computability.mem_weightedIndependentSetLanguage_of_target_eq_zero`, `Computability.yesWitnessWeightedIndependentSet`, `Computability.noWitnessWeightedIndependentSet`, `Computability.yesWitnessWeightedIndependentSet_beats_max_card`, `Computability.exists_mem_and_not_mem_weightedIndependentSetLanguage`.
- **Binary list extractors, unary-to-binary conversion, & $\mathrm{NP}$ membership**: `Computability.computableInPolyTime_getD_encodeBinaryNatList`, `Computability.computableInPolyTime_tail_encodeBinaryNatList`, `Computability.computableInPolyTime_unary_to_encodeBinaryNat`, `Computability.computableInPolyTime_toFinGraph_weightedIndependentSet`, `Computability.computableInPolyTime_numVertices_weightedIndependentSet`, `Computability.computableInPolyTime_weightList_weightedIndependentSet`, `Computability.computableInPolyTime_encodeBinaryWeights_weightedIndependentSet`, `Computability.computableInPolyTime_vertexWeights_weightedIndependentSet`, `Computability.computableInPolyTime_target_weightedIndependentSet`, `Computability.computableInPolyTime_weightAt_weightedIndependentSet`, `Computability.weightedIndependentSetLanguage_inNP`.
- **Karp reduction & unconditional $\mathrm{NP}$-completeness**: `Computability.independentSetToWeighted`, `Computability.independentSetToWeighted_mem_iff`, `Computability.computableInPolyTime_independentSetToWeighted`, `Computability.polyTimeManyOneReducible_independentSet_weightedIndependentSet`, `Computability.polyTimeManyOneReducible_threeSAT_weightedIndependentSet`, `Computability.weightedIndependentSetLanguage_isNPHard`, `Computability.weightedIndependentSetLanguage_isNPComplete`, `Computability.inP_weightedIndependentSetLanguage_iff_eq`, `Computability.independentSetToWeighted_yesWitness_mem`, `Computability.independentSetToWeighted_noWitness_not_mem`.

**Literature-linked results**

- *theorem, exact match* — Maximum-weight independent set functional, binary-weighted instance carrier, decision language, and unit-weight reduction from Independent Set. (4 declarations; Garey & Johnson 1979; Karp 2009)
- *theorem, exact match* — NP membership via binary multi-precision verification, unit-weight Karp reduction from Independent Set, NP-completeness of Weighted Independent Set, and P = NP equivalence. (8 declarations; Garey & Johnson 1979; Karp 2009; Arora & Barak 2009)

**Sources**: Garey & Johnson 1979, *Computers and Intractability: A Guide to the Theory of NP-Completeness*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Karp 2009](https://doi.org/10.1007/978-3-540-68279-0_8), *Reducibility Among Combinatorial Problems*


### Acceptable Word Numberings and Blum Complexity Measures

`PaperLib.Computability.Complexity.WordBlumMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Complexity/WordBlumMeasure.lean) · 37 public theorems · 9 definitions · 688 lines

This module develops acceptable Gödel numberings of the partial computable word functions `List α →. List α` over a `Primcodable` alphabet `α`, Blum complexity measures on such numberings, and their associated cofinite function and language complexity classes, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Computability.AcceptableNumbering`: Rogers-admissible Gödel numbering of `Partrec (List α →. List α)` equipped with universal partial recursiveness and computable index compilation from any uniformly partial recursive family.
- `PaperLib.Computability.stdWordNumbering`: canonical acceptable Gödel numbering of `List α →. List α` constructed from `Nat.Partrec.Code`.
- `PaperLib.Computability.WordBlumMeasure`: Blum complexity measure `Φ : ℕ → List α →. ℕ` over an acceptable word numbering `φ`, satisfying exact domain agreement with `φ` and total computability of the `{0, 1}`-valued graph indicator of `Φ(e, x) = m`.
- `PaperLib.Computability.stdWordFuelMeasure`: canonical Blum complexity measure on `stdWordNumbering α` given by the least `Nat.Partrec.Code.evaln` step budget producing a valid decoded word.
- `PaperLib.Computability.WordBlumMeasure.complexityClass`: Blum complexity class `C_Φ(t) = {φ_e ∣ Φ(e, x) ≤ t(|x|) for cofinite x}`.
- `PaperLib.Computability.wordCharFun`: two-symbol characteristic word map `χ_L : List α → List α` sending members of `L` to `[s₁]` and non-members to `[s₀]`.
- `PaperLib.Computability.WordBlumMeasure.langClass`: Blum language complexity class `L_Φ(t) = {L ⊆ List α ∣ χ_L ∈ C_Φ(t)}`.

**Main results**

- `PaperLib.Computability.AcceptableNumbering.partrec_iff_exists_index`, `PaperLib.Computability.AcceptableNumbering.exists_smn`: enumeration completeness and parametric s-m-n compilation for acceptable word numberings.
- `PaperLib.Computability.WordBlumMeasure.computablePred_mem_cost`, `PaperLib.Computability.WordBlumMeasure.computablePred_cost_le`, `PaperLib.Computability.WordBlumMeasure.partrec_cost`: decidability of exact and bounded cost predicates and partial recursiveness of every Blum complexity measure.
- `PaperLib.Computability.WordBlumMeasure.complexityClass_mono`, `PaperLib.Computability.WordBlumMeasure.complexityClass_congr`, `PaperLib.Computability.WordBlumMeasure.langClass_mono`, `PaperLib.Computability.WordBlumMeasure.langClass_congr`: monotonicity and almost-everywhere invariance of Blum function and language complexity classes over finite alphabets.
- `PaperLib.Computability.WordBlumMeasure.computablePred_of_mem_langClass`, `PaperLib.Computability.WordBlumMeasure.exists_computable_mem_langClass`: languages in Blum classes are decidable, and every decidable language belongs to some computable-bound Blum class.

**Sources**: [Blum 1967](https://doi.org/10.1145/321386.321395), *A machine-independent theory of the complexity of recursive functions*; [Borodin 1972](https://doi.org/10.1145/321679.321691), *Computational Complexity and the Existence of Complexity Gaps*; [Rogers 1958](https://doi.org/10.2307/2964292), *Gödel numberings of partial recursive functions*


### Yao's XOR Lemma

`PaperLib.Computability.Complexity.XorLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Complexity/XorLemma.lean) · 32 public theorems · 9 definitions · 1,210 lines

This module formalizes Yao's XOR Lemma (Yao 1982; Arora and Barak 2009, Chapter 19; Goldreich, Nisan, and Wigderson 2011) for straight-line De Morgan Boolean circuits (`BooleanCircuit.Circuit`) over arbitrary finite input alphabets `α`, deduced from Impagliazzo's Hard-Core Distribution Lemma (`PaperLib.Computability.Complexity.HardcoreLemma`):

1. **$k$-fold XOR composition**: `xorBoolFold` and `xorPow`, together with algebraic and coordinate-isolation laws (`xorBoolFold_update`, `xorPow_eq_xor_erase`, `xorPow_succ_eq_xor_succAbove`).
2. **Convex mixture decomposition of the uniform distribution**: `hardcoreDensity`, `complementDensity`, `prodCubeWeight`, the single-coordinate identity `uniform_eq_convex_hardcore_complement`, and the $k$-fold binomial mixture formula `uniform_expect_eq_mixture_prodCubeWeight`.
3. **Hybrid coordinate-fixing reduction**: `fixCoordInputs` built on `BooleanCircuit.Circuit.fixInputs` with $0$ gate overhead, yielding the two-sided conditional correlation bound `abs_prodCubeWeight_agreement_sub_half_le` on every nonempty hard-core subset `H ⊆ Fin k`.
4. **Yao's XOR Lemma**: `yao_xor_lemma_of_hardcore_measure` (and its two-sided correlation form `yao_xor_lemma_of_hardcore_measure_abs`), `yao_xor_lemma` (combining with `impagliazzo_hardcore_measure`), and the explicit $\Omega(\varepsilon^2 \delta^2 S)$ corollary `yao_xor_lemma_omega`, together with concrete witnesses on `Fin 2 → Bool` and `Fin 3 → Bool`.

**Main definitions**

- `PaperLib.Complexity.xorBoolFold`, `PaperLib.Complexity.xorPow`: iterated Boolean XOR fold and $k$-fold XOR composition `f^{⊕ k}` on `Fin k × α → Bool`.
- `PaperLib.Complexity.hardcoreDensity`, `PaperLib.Complexity.complementDensity`, `PaperLib.Complexity.prodCubeWeight`: normalized hard-core and complement densities and product weights on `Fin k × α → Bool`.
- `PaperLib.Complexity.fixCoordInputs`: input restriction map isolating coordinate `i₀ : Fin k`.

**Main results**

- `PaperLib.Complexity.uniform_eq_convex_hardcore_complement`, `PaperLib.Complexity.uniform_expect_eq_mixture_prodCubeWeight`: convex decomposition of the uniform distribution into a binomial mixture over hard-core coordinate subsets `H : Finset (Fin k)`.
- `PaperLib.Complexity.abs_prodCubeWeight_agreement_sub_half_le`: two-sided conditional correlation bound on nonempty hard-core subsets `H`.
- `PaperLib.Complexity.yao_xor_lemma_of_hardcore_measure`, `PaperLib.Complexity.yao_xor_lemma`, `PaperLib.Complexity.yao_xor_lemma_omega` (and `*_abs` variants): Yao's XOR Lemma from a hard-core measure, from Impagliazzo's hard-core lemma, and in explicit $\Omega(\varepsilon^2 \delta^2 S)$ form.

**Literature-linked results**

- *theorem, exact match* — Establishes the binomial convex mixture decomposition of the uniform cube distribution, the two-sided hybrid coordinate-fixing correlation bound on nonempty hard-core subsets, and Yao's XOR Lemma in hard-core-measure, Impagliazzo-combined, and explicit Ω(ε² δ² S) forms. (10 declarations; Arora & Barak 2009)

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### 0–1 Integer Linear Programming Feasibility: $\mathrm{NP}$-Completeness and Polyhedral Isolation

`PaperLib.Computability.Complexity.ZeroOneILP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Complexity/ZeroOneILP.lean) · 48 public theorems · 16 definitions · 1,434 lines

Formalizes Karp's 0–1 Integer Linear Programming Feasibility Problem (R. M. Karp, "Reducibility Among Combinatorial Problems", in *Complexity of Computer Computations*, Plenum Press, 1972, pp. 85–103), its $\mathrm{NP}$-completeness via 3-SAT and binary `Partition`, its $\mathrm{P} = \mathrm{NP}$ collapse characterization, unit-box augmentation, a quantitative continuous polyhedral isolation gap for infeasible integer linear systems, and tractable base cases with concrete separation witnesses.

**Main declarations**

- **Canonical carrier, feasibility & bridges**: `Computability.ZeroOneILPInstance`, `Computability.IsZeroOneILPSolution`, `Computability.zeroOneILPLanguage`, `Computability.isBinaryVec_iff_mem_intPoints_inter_Icc`, `Computability.isZeroOneILPSolution_iff_real_binaryVec`, `Computability.isZeroOneILPFeasible_iff_exists_real_binaryVec`, `Computability.isZeroOneILPFeasible_iff_exists_intPoints_Icc`.
- **Canonical finite-alphabet encoding**: `Computability.ZeroOneILPInstance.rowEntries`, `Computability.ZeroOneILPInstance.rowSigns`, `Computability.ZeroOneILPInstance.rowMags`, `Computability.ZeroOneILPAlphabet`, `Computability.encodeZeroOneILP`, `Computability.encodeZeroOneILP_injective`, `Computability.length_encodeZeroOneILP`.
- **$\mathrm{NP}$-membership, Karp reductions & $\mathrm{P} = \mathrm{NP}$ collapse**: `Computability.zeroOneILPLanguage_inNP`, `Computability.infeasibleZeroOneILP`, `Computability.threeSATToZeroOneILP`, `Computability.threeSATToZeroOneILP_mem_iff`, `Computability.computableInPolyTime_threeSATToZeroOneILP`, `Computability.polyTimeManyOneReducible_threeSAT_zeroOneILP`, `Computability.partitionToZeroOneILP`, `Computability.partitionToZeroOneILP_mem_iff`, `Computability.polyTimeManyOneReducible_partition_zeroOneILP`, `Computability.isNPHard_zeroOneILPLanguage`, `Computability.isNPComplete_zeroOneILPLanguage`, `Computability.inP_zeroOneILPLanguage_iff_eq`, `Computability.pEqNP_iff_inP_zeroOneILPLanguage`, `Computability.not_inP_zeroOneILPLanguage_of_not_pEqNP`.
- **Unit-box augmentation & polyhedral isolation gap**: `Computability.withUnitBox`, `Computability.mem_halfspacePolyhedron_withUnitBox_iff`, `Computability.exists_int_sol_withUnitBox_iff`, `Computability.mem_zeroOneILPLanguage_withUnitBox_iff`, `Computability.computableInPolyTime_withUnitBox`, `Computability.exists_abs_sub_round_ge_of_infeasible`, `Computability.exists_abs_sub_round_ge_withUnitBox`, `Computability.exists_abs_sub_round_ge_of_not_mem_zeroOneILPLanguage`.
- **Tractable base cases & witnesses**: `Computability.isZeroOneILPSolution_zero_iff`, `Computability.mem_zeroOneILPLanguage_of_nonneg_b`, `Computability.mem_zeroOneILPLanguage_of_d_eq_zero_iff`, `Computability.feasibleBenchmarkZeroOneILP`, `Computability.fractionalGapBenchmarkZeroOneILP`, `Computability.feasibleBenchmarkZeroOneILP_mem`, `Computability.fractionalGapBenchmarkZeroOneILP_not_mem`, `Computability.fractionalGapBenchmarkZeroOneILP_lp_feasible`, `Computability.exists_mem_and_not_mem_zeroOneILPLanguage`.

**Literature-linked results**

- *theorem, exact match* — 0-1 ILP feasibility instance, binary solution predicate, decision language, Karp reductions from 3-SAT and Partition, and unit-box inequality augmentation. (6 declarations; Karp 2009; Schrijver 1986; Garey & Johnson 1979)
- *theorem, exact match* — NP-completeness of 0-1 Integer Linear Programming feasibility (Karp 1972), P = NP collapse equivalence, and positive polyhedral integrality-isolation gap for infeasible systems. (8 declarations; Karp 2009; Schrijver 1986; Garey & Johnson 1979; Arora & Barak 2009)

**Sources**: Schrijver 1986, *Theory of Linear and Integer Programming*; Garey & Johnson 1979, *Computers and Intractability: A Guide to the Theory of NP-Completeness*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Karp 2009](https://doi.org/10.1007/978-3-540-68279-0_8), *Reducibility Among Combinatorial Problems*


### Zero-One Integer Programming Feasibility and Unconditional $\mathrm{NP}$-Completeness

`PaperLib.Computability.Complexity.ZeroOneIP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Complexity/ZeroOneIP.lean) · 40 public theorems · 21 definitions · 988 lines

Formalizes the canonical $0$-$1$ Integer Programming feasibility decision problem (`Computability.ZeroOneIPInstance`, `Computability.zeroOneIPLanguage`), establishes its exact bridge to real binary vectors (`PaperLib.UnitCommitment.IsBinaryVec`) and matrix-vector equality over `ℝ`, constructs a prefix-free unary-token encoding (`Computability.encodeZeroOneIP`) via signed-pair decompositions `z = (z.toNat : ℤ) - ((-z).toNat : ℤ)`, proves $\mathrm{NP}$ membership (`Computability.zeroOneIPLanguage_inNP`), constructs Karp's polynomial-time reduction `Computability.threeSATToZeroOneIP` from canonical 3-SAT, and proves unconditional $\mathrm{NP}$-hardness, $\mathrm{NP}$-completeness, and the $\mathrm{P} = \mathrm{NP}$ collapse criterion under standard Lean axioms.

**Main declarations**

- **Carrier, real bridge, & witnesses**: `ZeroOneIPInstance`, `ZeroOneIPInstance.IsFeasible`, `ZeroOneIPInstance.HasSol`, `zeroOneIPLanguage`, `ZeroOneIPInstance.hasSol_iff_binaryVec`, `yesWitnessZeroOneIP`, `noWitnessZeroOneIP`, `yesWitnessZeroOneIP_mem`, `noWitnessZeroOneIP_not_mem`, `exists_mem_and_not_mem_zeroOneIPLanguage`.
- **Unary encoding, extractors, & $\mathrm{NP}$**: `zeroOneIPTokens`, `encodeZeroOneIP`, `encodeZeroOneIP_injective`, `numVars_le_length_encodeZeroOneIP`, `numRows_le_length_encodeZeroOneIP`, `one_add_numRows_mul_numVars_le_length_encodeZeroOneIP`, `matrixPos`/`matrixNeg`/`rhsPos`/`rhsNeg` and their `ComputableInPolyTime` extractors, and `zeroOneIPLanguage_inNP`.
- **Karp reduction & $\mathrm{NP}$-completeness**: `threeSATToZeroOneIP`, `threeSATToZeroOneIP_mem_iff`, `computableInPolyTime_threeSATToZeroOneIP`, `polyTimeManyOneReducible_threeSAT_zeroOneIP`, `zeroOneIPLanguage_isNPHard`, `zeroOneIPLanguage_isNPComplete`, `inP_zeroOneIPLanguage_iff_eq`, `threeSATToZeroOneIP_satWitness_mem`, `threeSATToZeroOneIP_unsatWitness_not_mem`.

**Literature-linked results**

- *theorem, exact match* — 0-1 Integer Programming instance carrier, feasibility predicate, decision language, and Karp reduction from 3-SAT. (5 declarations; Karp 2009; Schrijver 1986; Garey & Johnson 1979)
- *theorem, exact match* — Real binary-vector bridge, NP membership, Karp reduction from 3-SAT, NP-completeness of 0-1 Integer Programming feasibility, and P = NP collapse criterion. (8 declarations; Karp 2009; Schrijver 1986; Garey & Johnson 1979; Arora & Barak 2009)

**Sources**: Schrijver 1986, *Theory of Linear and Integer Programming*; Garey & Johnson 1979, *Computers and Intractability: A Guide to the Theory of NP-Completeness*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Karp 2009](https://doi.org/10.1007/978-3-540-68279-0_8), *Reducibility Among Combinatorial Problems*


