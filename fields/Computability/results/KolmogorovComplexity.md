# Kolmogorov Complexity

Area `PaperLib.Computability.KolmogorovComplexity` of DeepMind's PaperLib: 27 modules, 1,209 public theorems, 308 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChainInequality` | 38 | Complexity Positivity, Chain Inequalities, Mutual Information, and Computation Conservation |
| `ChaitinChainRule` | 15 | Chaitin's Prefix-Free Chain Rule |
| `CubeFunction` | 42 | Type-2 Kolmogorov Complexity on the Unit Cube |
| `Function` | 38 | Prefix-Free Kolmogorov Complexity of Discrete Functions |
| `Incompleteness` | 54 | Chaitin's Incompleteness Theorem and Uncomputability of Kolmogorov Complexity |
| `Invariance` | 101 | Normalized Universal Machines, Kolmogorov Complexity, and Machine Invariance |
| `Kraft` | 25 | Canonical Minimal Programs, Sublevel Counting Bounds, and Kraft's Inequality |
| `LevinCoding` | 42 | Canonical Minimal Programs and Levin's Coding Theorem |
| `MutualInformation` | 31 | Conditional Prefix-Free Complexity Chaining, Mutual Information, and Information Distance |
| `OracleCubeFunction` | 28 | Oracle-Relativized Type-2 Kolmogorov Complexity on the Unit Cube |
| `OraclePrefix` | 50 | Relativized Prefix-Free Machines and Universal Oracle Prefix-Free Machine |
| `OraclePrefixBounds` | 31 | Relativized Prefix-Free Kolmogorov Complexity, Kraft's Inequality, and Monotonicity Bounds |
| `OracleSymmetry` | 14 | Relativized Kraft–Chaitin Theorem and Prefix Symmetry of Information |
| `PairCodec` | 33 | Prefix-Free Binary Pair Codecs and Product `Encodable` Combinators |
| `PointComplexity` | 59 | Point Kolmogorov Complexity, Dyadic Grid Equivalence, and Geometric Complexity Bounds |
| `PointToSet` | 24 | Point Symmetry of Information, Effective Hausdorff Dimension, and the Point-to-Set Principle |
| `PrefixCode` | 99 | Binary Word Encodings, Prefix-Free Codes, Kraft's Inequality, and Additive Asymptotics |
| `PrefixMachine` | 75 | Plain and Prefix-Free Machines, Effective Enumeration, and Stage Composition |
| `PrefixUniversalCoding` | 47 | Prefix-Free Universal Coding, Kraft--Chaitin Allocation, and Incompressibility |
| `PrimrecMachine` | 34 | Primitive Recursive Kolmogorov Machines and Uniform Description-Length Bounds |
| `SelfDelimitingCode` | 70 | Self-Delimiting Binary String and Natural-Number Prefix Codes |
| `StageApproximation` | 22 | Stage-Wise Computable Upper Approximation to Prefix-Free Kolmogorov Complexity |
| `Symmetry` | 35 | Kolmogorov–Levin Decomposition and Symmetry of Plain Algorithmic Information |
| `TotalComplexity` | 95 | Total Conditional Kolmogorov Complexity, Optimal Machines, and Step-Time Enumeration |
| `Uncomputability` | 46 | Uncomputability of Plain and Prefix-Free Kolmogorov Complexity |
| `UpperBound` | 19 | Subadditivity, Logarithmic Upper Bounds, and Randomness-Deficiency Comparison |
| `WordComplexity` | 42 | Multi-Alphabet Prefix-Free Machines and Word Complexity |

### Complexity Positivity, Chain Inequalities, Mutual Information, and Computation Conservation

`PaperLib.Computability.KolmogorovComplexity.ChainInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/ChainInequality.lean) · 38 public theorems · 6 definitions · 899 lines

This module establishes plain complexity positivity, conditional and unconditional chain inequalities for plain ($C$) and prefix-free ($K$) Kolmogorov complexity on binary words `List Bool`, bounds on prefix-free algorithmic mutual information, and information conservation under one- and two-argument partial recursive computations. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- Positivity of plain complexity values (`Computability.plainComplexityCond_pos`, `Computability.plainComplexity_pos`) arising from length normalization of `Computability.univPlainMachine`.
- Bounds and empty-context vanishing for prefix-free algorithmic mutual information `Computability.prefixMutualInfo` ($I_K(x : y) := K(y) - K(y \mid x)$) from `PaperLib.Computability.KolmogorovComplexity.MutualInformation`: $I_K(\varepsilon : y) = 0$, almost non-negativity, and an upper bound by $K(x)$ up to an additive constant.
- Sequential prefix-free stage chaining `Computability.chainPrefixStage` and `Computability.chainPrefixMachine`, yielding the conditional prefix-free chain inequalities $K(f(y, z) \mid x) \le K(y \mid x) + K(z \mid y) + c$ for any primitive recursive `f` (`Computability.prefixComplexityCond_chain_map₂_le`) and $K(y) \le K(x) + K(y \mid x) + c$ (`Computability.prefixComplexity_le_add_cond`), together with self-delimiting pair variants.
- Conditional plain Kolmogorov complexity chain inequalities $C(z \mid x) \le C(y \mid x) + C(z \mid y) + 2\lfloor \log_2 C(y \mid x) \rfloor + c$ (`Computability.plainComplexityCond_le_add_two_log2_cond`) and $C(z \mid x) \le 2\,C(y \mid x) + C(z \mid y) + c$ (`Computability.plainComplexityCond_le_two_mul_add_cond`).
- Information conservation under one-argument partial recursive maps (`Partrec f`) on both output and conditioning arguments (`Computability.plainComplexityCond_partrec_map_le`, `Computability.prefixComplexityCond_partrec_map_le`, `Computability.plainComplexityCond_le_partrec_cond`, `Computability.prefixComplexityCond_le_partrec_cond`), and two-input computation conservation (`Partrec₂ M`) via `Computability.compPairPrefixStage` and `Computability.compPairPrefixMachine` (`Computability.prefixComplexityCond_partrec₂_le`, `Computability.prefixComplexity_partrec₂_le`, `Computability.plainComplexityCond_partrec₂_le`, `Computability.plainComplexity_partrec₂_le`, `Computability.plainComplexityCond_partrec₂_log2_le`).

**Main declarations**

- `Computability.plainComplexityCond_pos`, `Computability.plainComplexity_pos`: positivity (`≥ 1`) of conditional and unconditional plain Kolmogorov complexities.
- `Computability.prefixMutualInfo_nil_left`, `Computability.neg_le_prefixMutualInfo`, `Computability.prefixMutualInfo_le_prefixComplexity_left`: empty-context vanishing and integer bounds for prefix-free algorithmic mutual information.
- `Computability.chainPrefixStage`, `Computability.chainPrefixMachine`, `Computability.isPrefixFreeMachine_chainPrefixMachine`, `Computability.prefixComplexityCond_chain_map₂_le`, `Computability.prefixComplexity_le_add_cond`, `Computability.prefixComplexityCond_pairStrings_le_add_cond`, `Computability.prefixComplexity_pairStrings_le_add_cond`: chained prefix-free composition and conditional/unconditional prefix-free chain inequalities.
- `Computability.plainComplexityCond_le_add_two_log2_cond`, `Computability.plainComplexityCond_le_two_mul_add_cond`: conditional plain chain inequalities.
- `Computability.plainComplexityCond_partrec_map_le`, `Computability.prefixComplexityCond_partrec_map_le`, `Computability.plainComplexityCond_le_partrec_cond`, `Computability.prefixComplexityCond_le_partrec_cond`, `Computability.compPairPrefixStage`, `Computability.compPairPrefixMachine`, `Computability.isPrefixFreeMachine_compPairPrefixMachine`, `Computability.prefixComplexityCond_partrec₂_le`, `Computability.prefixComplexity_partrec₂_le`, `Computability.plainComplexityCond_partrec₂_le`, `Computability.plainComplexity_partrec₂_le`, `Computability.plainComplexityCond_partrec₂_log2_le`: one- and two-argument partial recursive information conservation bounds.

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*


### Chaitin's Prefix-Free Chain Rule

`PaperLib.Computability.KolmogorovComplexity.ChaitinChainRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/ChaitinChainRule.lean) · 15 public theorems · 10 definitions · 812 lines

This module formalizes Chaitin's chain rule for prefix-free Kolmogorov complexity `Computability.prefixComplexity` on `List Bool` using `Computability.chaitinComplexityCond` and the pair-marginal form of Levin's coding theorem from `PaperLib.Computability.KolmogorovComplexity.LevinCoding`:

- Pair prefix-free complexity `Computability.prefixComplexityPair` ($K(x, y)$), projection bounds, and swap symmetry (`Computability.asymptoticEq_prefixComplexityPair_swap`).
- **Chaitin's Prefix-Free Chain Rule** (`Computability.abs_prefixComplexityPair_sub_add_le_chaitin`, `Computability.asymptoticEq_prefixComplexityPair_add_chaitin`).
- Logarithmic comparison between $K(y \mid x^*)$ and $K(y \mid x)$ (`Computability.abs_prefixComplexityCond_sub_chaitin_le_log2`) and the two-sided logarithmic chain rule (`Computability.abs_prefixComplexityPair_sub_add_le_log2`).

**Main declarations**

- `Computability.prefixComplexityPair`, `Computability.prefixComplexity_le_prefixComplexityPair_left`, `Computability.prefixComplexity_le_prefixComplexityPair_right`, `Computability.asymptoticEq_prefixComplexityPair_swap`: pair prefix-free complexity and symmetry.
- `Computability.prefixComplexityPair_le_add_chaitinComplexityCond`, `Computability.add_chaitinComplexityCond_le_prefixComplexityPair`, `Computability.chaitinComplexityCond_le_prefixComplexityPair_sub`, `Computability.abs_prefixComplexityPair_sub_add_le_chaitin`, `Computability.asymptoticEq_prefixComplexityPair_add_chaitin`: Chaitin's prefix-free chain rule.
- `Computability.exists_chaitinComplexityCond_le_prefixComplexityCond`, `Computability.exists_prefixComplexityCond_le_chaitinComplexityCond`, `Computability.abs_prefixComplexityCond_sub_chaitin_le_log2`, `Computability.prefixComplexityPair_le_add_prefixComplexityCond`, `Computability.abs_prefixComplexityPair_sub_add_le_log2`: logarithmic comparison and logarithmic prefix-free chain rule.

**Sources**: [Chaitin 1987](https://doi.org/10.1017/cbo9780511608858), *Algorithmic Information Theory*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*


### Type-2 Kolmogorov Complexity on the Unit Cube

`PaperLib.Computability.KolmogorovComplexity.CubeFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/CubeFunction.lean) · 42 public theorems · 16 definitions · 729 lines

This module develops Type-2 prefix-free Kolmogorov complexity for real-valued functions `f : Computability.unitCube d → ℝ` on the $d$-dimensional unit cube $[0, 1]^d$:

- Unit cube geometry (`Computability.unitCube`, `Computability.isCompact_unitCube`, `Computability.convex_unitCube`, `Computability.dist_le_sqrt_of_mem_unitCube`), rational cube oracles (`Computability.IsCubeRatOracle`), Type-2 cube computability (`Computability.ComputesCubeWithCode`, `Computability.IsType2CubeComputable`), and Type-2 cube complexity (`Computability.type2CubeComplexityWRT`, `Computability.type2CubeComplexity`), including machine invariance, sublevel bounds, parametric oracle-evaluator upper bounds, and the continuity obstruction showing that the threshold step function $\mathbf{1}_{x > 1/2}$ is not Type-2 computable (`Computability.not_isType2CubeComputable_step`, `Computability.exists_not_isType2CubeComputable`).

**Main declarations**

- `Computability.unitCube`, `Computability.isCompact_unitCube`, `Computability.convex_unitCube`, `Computability.dist_le_sqrt_of_mem_unitCube`, `Computability.toEuclideanRat`, `Computability.IsCubeRatOracle`, `Computability.exists_isCubeRatOracle`, `Computability.encodeCubeOracle`, `Computability.constCode`, `Computability.ComputesCubeWithCode`, `Computability.IsType2CubeComputable`, `Computability.not_isType2CubeComputable_step`, `Computability.exists_not_isType2CubeComputable`, `Computability.Type2ComputesCubeOn`, `Computability.type2CubeComplexityWRT`, `Computability.type2CubeComplexity`, `Computability.type2CubeComplexityWRT_invariance`, `Computability.type2CubeComplexity_lt_top_iff`, `Computability.finite_type2CubeComplexity_le`, `Computability.natCard_type2CubeComplexity_le`, `Computability.exists_const_type2CubeComplexity_le_of_oracle_eval`.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*


### Prefix-Free Kolmogorov Complexity of Discrete Functions

`PaperLib.Computability.KolmogorovComplexity.Function` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/Function.lean) · 38 public theorems · 9 definitions · 536 lines

This module develops prefix-free Kolmogorov complexity for discrete functions `g : α → β` relative to universal prefix-free binary machines and effective encodings:

- Universal prefix-free machines (`Computability.IsUniversalPrefixMachine`), discrete function computation (`Computability.ComputesFunOn`), conditional-input prefix-free function complexity (`Computability.funPrefixComplexityWRT`, `Computability.funPrefixComplexity`), Solomonoff–Kolmogorov–Chaitin machine invariance (`Computability.funPrefixComplexityWRT_invariance`), and sublevel finiteness and cardinality bounds (`Computability.finite_funPrefixComplexity_le`, `Computability.natCard_funPrefixComplexity_le`, `Computability.natCard_funPrefixComplexity_le_two_pow_succ_sub_one`).
- Linear-length self-delimiting word-list coding (`Computability.encodeBitList`, `Computability.decodeBitList`) and parametric discrete evaluator upper bounds (`Computability.exists_const_funPrefixComplexity_le_of_parametric_list`, `Computability.exists_const_funPrefixComplexity_le_of_computable`, `Computability.exists_const_funPrefixComplexity_const_le`).

**Main declarations**

- `Computability.IsUniversalPrefixMachine`, `Computability.ComputesFunOn`, `Computability.funPrefixComplexityWRT`, `Computability.funPrefixComplexity`, `Computability.funPrefixComplexityWRT_invariance`, `Computability.finite_funPrefixComplexity_le`, `Computability.natCard_funPrefixComplexity_le`, `Computability.natCard_funPrefixComplexity_le_two_pow_succ_sub_one`.
- `Computability.encodeBitList`, `Computability.decodeBitList`, `Computability.exists_const_funPrefixComplexity_le_of_parametric_list`, `Computability.exists_const_funPrefixComplexity_le_of_computable`, `Computability.exists_const_funPrefixComplexity_const_le`.

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*


### Chaitin's Incompleteness Theorem and Uncomputability of Kolmogorov Complexity

`PaperLib.Computability.KolmogorovComplexity.Incompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/Incompleteness.lean) · 54 public theorems · 7 definitions · 743 lines

Flags: 1 formalization caveat

This module establishes prefix-free incompressibility at every binary word length, conditioning monotonicity under computable auxiliary transformations, the effective Berry stage-search construction and parameter-free universal Berry machines, Chaitin's Incompleteness Theorem (Chaitin 1975) in both quantitative Kleene-code form and computably enumerable relation form, uniform boundedness of every computable lower bound on plain or prefix-free Kolmogorov complexity, and the uncomputability of Kolmogorov complexity and optimal program selection (Kolmogorov 1965):

- Prefix-free incompressibility (`Computability.prefixComplexityCond_pos`, `Computability.exists_length_eq_and_le_prefixComplexityCond`, `Computability.exists_length_eq_and_le_prefixComplexity`), unboundedness of plain and prefix-free complexity (`Computability.exists_gt_plainComplexityCond`, `Computability.exists_gt_plainComplexity`, `Computability.exists_gt_prefixComplexityCond`, `Computability.exists_gt_prefixComplexity`), and conditioning monotonicity under computable maps (`Computability.plainComplexityCond_le_map_cond`, `Computability.prefixComplexityCond_le_map_cond`).
- Kleene-code binary encodings `Computability.codeToString` and `Computability.stringToCode`, Berry candidate extraction `Computability.berryCandidate`, stage evaluation `Computability.berryStage`, least-stage search `Computability.berrySearch`, and parameter-free universal Berry machines `Computability.univBerryPlainMachine` ($M_{\mathrm{B}}^C$) and `Computability.univBerryPrefixMachine` ($M_{\mathrm{B}}^K$).
- Chaitin's Incompleteness Theorem for Kleene codes (`Computability.exists_plain_chaitin_bound_code`, `Computability.exists_plain_chaitin_bound_code_uncond`, `Computability.exists_prefix_chaitin_bound_code`, `Computability.exists_prefix_chaitin_bound_code_uncond`), for computably enumerable relations (`Computability.exists_chaitin_bound_of_rePred_lt_plainComplexityCond`, `Computability.exists_chaitin_bound_of_rePred_lt_plainComplexity`, `Computability.exists_chaitin_bound_of_rePred_lt_prefixComplexityCond`, `Computability.exists_chaitin_bound_of_rePred_lt_prefixComplexity`), and finite-threshold non-vacuity (`Computability.exists_rePred_sound_plain_prefix_witness`).
- Uniform boundedness of computable lower bounds (`Computability.exists_bound_of_computable_le_plainComplexityCond`, `Computability.exists_bound_of_computable_le_plainComplexity`, `Computability.exists_bound_of_computable_le_prefixComplexityCond`, `Computability.exists_bound_of_computable_le_prefixComplexity`), uncomputability of plain and prefix-free Kolmogorov complexity (`Computability.not_computable_plainComplexityCond_of_chaitin`, `Computability.not_computable_plainComplexity_of_chaitin`, `Computability.not_computable_prefixComplexityCond_of_chaitin`, `Computability.not_computable_prefixComplexity_of_chaitin`, `Computability.not_partrec_plainComplexity`, `Computability.not_partrec_prefixComplexity`), and uncomputability of optimal program selection (`Computability.not_computable_of_length_eq_plainComplexityCond`, `Computability.not_computable_of_length_eq_plainComplexity`, `Computability.not_computable_of_length_eq_prefixComplexityCond`, `Computability.not_computable_of_length_eq_prefixComplexity`).

**Main declarations**

- `Computability.exists_length_eq_and_le_prefixComplexityCond`, `Computability.exists_length_eq_and_le_prefixComplexity`, `Computability.plainComplexityCond_le_map_cond`, `Computability.prefixComplexityCond_le_map_cond`: prefix-free incompressible words of every length and conditioning monotonicity under computable maps on the auxiliary input.
- `Computability.codeToString`, `Computability.stringToCode`, `Computability.berryCandidate`, `Computability.berryStage`, `Computability.berrySearch`, `Computability.univBerryPlainMachine`, `Computability.univBerryPrefixMachine`: effective Berry search and parameter-free universal Berry plain and prefix-free machines.
- `Computability.exists_plain_chaitin_bound_code`, `Computability.exists_prefix_chaitin_bound_code`, `Computability.exists_chaitin_bound_of_rePred_lt_plainComplexityCond`, `Computability.exists_chaitin_bound_of_rePred_lt_prefixComplexityCond`: Chaitin's Incompleteness Theorem in quantitative Kleene-code and c.e. relation forms.
- `Computability.exists_bound_of_computable_le_plainComplexityCond`, `Computability.exists_bound_of_computable_le_prefixComplexityCond`, `Computability.not_computable_plainComplexity_of_chaitin`, `Computability.not_computable_prefixComplexity_of_chaitin`, `Computability.not_computable_of_length_eq_plainComplexity`, `Computability.not_computable_of_length_eq_prefixComplexity`: boundedness of computable lower bounds and uncomputability of Kolmogorov complexity and optimal program selection.

**Sources**: [Chaitin 1987](https://doi.org/10.1017/cbo9780511608858), *Algorithmic Information Theory*; [Kolmogorov 1968](https://doi.org/10.1080/00207166808803030), *Three approaches to the quantitative definition of information **; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*


### Normalized Universal Machines, Kolmogorov Complexity, and Machine Invariance

`PaperLib.Computability.KolmogorovComplexity.Invariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/Invariance.lean) · 101 public theorems · 19 definitions · 897 lines

This module constructs length-normalized optimal universal plain and prefix-free machines over binary strings `List Bool`, defines conditional and unconditional plain ($C$) and prefix-free ($K$) Kolmogorov complexities on binary words, natural numbers, and self-delimiting pairs, and proves well-definedness, attainment, exact constant-free length lower bounds, and Solomonoff–Kolmogorov–Chaitin machine invariance:

- Auxiliary prefix-free machines `Computability.selfDelimMachine` (decoding `Computability.selfDelim`) and `Computability.constNilMachine` (halting only on `[]` with a fixed output word), together with raw universal machines `Computability.rawUnivPlain` ($V_C$) and `Computability.rawUnivPrefix` ($V_K$) dispatching on `Computability.decodeWithIndex` ($0^e 1 p$).
- Length normalization `Computability.normalizeMachine`, reserving leading bit `false` for unary output length $0^{|z|}$ and `true` for direct simulation, yielding the normalized universal machines `Computability.univPlainMachine` ($U_C$) and `Computability.univPrefixMachine` ($U_K$) together with the chosen Kleene code `Computability.univPrefixCode`.
- Conditional and unconditional plain and prefix-free Kolmogorov complexities `Computability.plainComplexityCond`, `Computability.prefixComplexityCond`, `Computability.plainComplexity`, and `Computability.prefixComplexity`, their unary natural-number and self-delimiting pair specializations (`Computability.plainComplexityNat`, `Computability.prefixComplexityNat`, `Computability.plainComplexityNatCond`, `Computability.prefixComplexityNatCond`, `Computability.plainComplexityGivenNat`, `Computability.prefixComplexityGivenNat`, `Computability.prefixComplexityGivenPair`), and optimal program attainment and minimality characterizations.
- Exact zero-constant length lower bounds $C(|x| \mid y) \le C(x \mid y)$ and $K(|x| \mid y) \le K(x \mid y)$, Solomonoff–Kolmogorov–Chaitin machine invariance, uniform monotonicity under computable total maps, conditioning bounds, $C \le^+ K$, and $C(x) \le^+ |x|$.

**Main declarations**

- `Computability.selfDelimMachine`, `Computability.constNilMachine`: auxiliary prefix-free machines decoding self-delimiting binary words and constant empty-program outputs.
- `Computability.rawUnivPlain`, `Computability.rawUnivPrefix`, `Computability.normalizeMachine`, `Computability.univPlainMachine`, `Computability.univPrefixMachine`, `Computability.univPrefixCode`: raw and length-normalized universal plain and prefix-free machines optimal by prefix adjunction.
- `Computability.plainComplexityCond`, `Computability.prefixComplexityCond`, `Computability.plainComplexity`, `Computability.prefixComplexity`, `Computability.plainComplexityNat`, `Computability.prefixComplexityNat`, `Computability.plainComplexityNatCond`, `Computability.prefixComplexityNatCond`, `Computability.plainComplexityGivenNat`, `Computability.prefixComplexityGivenNat`, `Computability.prefixComplexityGivenPair`: conditional and unconditional plain and prefix-free Kolmogorov complexities on binary words, natural numbers, and self-delimiting pairs.
- `Computability.plainComplexityCond_length_le`, `Computability.prefixComplexityCond_length_le`, `Computability.plainComplexityCond_le_of_isPlainMachine`, `Computability.prefixComplexityCond_le_of_isPrefixFreeMachine`, `Computability.exists_complexity_map_le`, `Computability.asymptoticLe_plainComplexity_prefixComplexity`, `Computability.asymptoticLe_plainComplexity_length`: exact length lower bounds, machine invariance, computable post-composition bounds, and fundamental asymptotic comparisons.

**Sources**: [Kolmogorov 1968](https://doi.org/10.1080/00207166808803030), *Three approaches to the quantitative definition of information **; [Chaitin 1987](https://doi.org/10.1017/cbo9780511608858), *Algorithmic Information Theory*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*


### Canonical Minimal Programs, Sublevel Counting Bounds, and Kraft's Inequality

`PaperLib.Computability.KolmogorovComplexity.Kraft` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/Kraft.lean) · 25 public theorems · 5 definitions · 357 lines

This module extracts canonical minimal-length halting programs for plain ($C$) and prefix-free ($K$) Kolmogorov complexity on the normalized universal machines `Computability.univPlainMachine` ($U_C$) and `Computability.univPrefixMachine` ($U_K$), establishes finiteness and exponential counting bounds for complexity sublevel sets, proves Kraft's inequality for prefix-free Kolmogorov complexity in `ℝ≥0∞` and `ℝ`, and derives the existence of incompressible words of every length alongside the divergence of the plain Kraft series:

- Canonical minimal programs `Computability.minPlainProg` ($p_C^*(x \mid y)$) and `Computability.minPrefixProg` ($p_K^*(x \mid y)$) witnessing minimal halting program lengths for `Computability.plainComplexityCond` and `Computability.prefixComplexityCond`, together with injectivity of `x ↦ minPlainProg x y` and `x ↦ minPrefixProg x y` for every auxiliary word `y`.
- Sublevel finiteness and cardinality bounds `Nat.card {x | plainComplexityCond x y < r} ≤ 2 ^ r - 1` and `Nat.card {x | prefixComplexityCond x y ≤ r} ≤ 2 ^ r`, together with their unconditional specializations to `Computability.plainComplexity` and `Computability.prefixComplexity`.
- Kraft's inequality $\sum_x 2^{-K(x \mid y)} \le 1$ and $\sum_x 2^{-K(x)} \le 1$ in `ℝ≥0∞` and `ℝ`, together with `ℝ`-summability of $(2^{-K(x \mid y)})_x$ and $(2^{-K(x)})_x$.
- Existence of conditionally and unconditionally incompressible binary words of every length $n \in \mathbb{N}$ ($C(x \mid y) \ge n$ and $C(x) \ge n$ for some $x \in \{0, 1\}^n$), and non-summability in `ℝ` of $(2^{-C(x)})_x$.

**Main declarations**

- `Computability.minPlainProg`, `Computability.minPrefixProg`, `Computability.minPlainProg_injective`, `Computability.minPrefixProg_injective`: canonical minimal-length programs on $U_C$ and $U_K$ and their injectivity in the target word.
- `Computability.finite_plainComplexityCond_lt`, `Computability.finite_plainComplexity_lt`, `Computability.card_plainComplexityCond_lt`, `Computability.card_plainComplexity_lt`, `Computability.finite_prefixComplexityCond_le`, `Computability.finite_prefixComplexity_le`, `Computability.card_prefixComplexityCond_le`, `Computability.card_prefixComplexity_le`: finiteness and exponential `Nat.card` bounds for plain and prefix-free complexity sublevel sets.
- `Computability.tsum_two_inv_pow_prefixComplexityCond_le_one`, `Computability.tsum_two_inv_pow_prefixComplexity_le_one`, `Computability.summable_two_inv_pow_prefixComplexityCond`, `Computability.summable_two_inv_pow_prefixComplexity`, `Computability.tsum_real_two_inv_pow_prefixComplexityCond_le_one`, `Computability.tsum_real_two_inv_pow_prefixComplexity_le_one`: Kraft's inequality and summability for conditional and unconditional prefix-free Kolmogorov complexity.
- `Computability.exists_length_eq_and_le_plainComplexityCond`, `Computability.exists_length_eq_and_le_plainComplexity`, `Computability.not_summable_two_inv_pow_plainComplexity`: incompressible binary words of every length and divergence of $\sum_x 2^{-C(x)}$ in `ℝ`.

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Chaitin 1987](https://doi.org/10.1017/cbo9780511608858), *Algorithmic Information Theory*


### Canonical Minimal Programs and Levin's Coding Theorem

`PaperLib.Computability.KolmogorovComplexity.LevinCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/LevinCoding.lean) · 42 public theorems · 10 definitions · 941 lines

This module formalizes canonical minimal-length prefix-free programs, Chaitin's conditional prefix-free complexity `Computability.chaitinComplexityCond`, the universal a priori semimeasure `Computability.univPriorProb`, and Levin's coding theorem for lower semicomputable semimeasures:

- Canonical minimal-length prefix-free program `Computability.canonMinPrefixProg` ($x^*$), bidirectional partial-recursive maps `Computability.progToPairWithLen` and `Computability.pairToMinProg` between $x^*$ and $\langle x, 0^{K(x)} \rangle_{\mathrm{sd}}$, right-composition monotonicity (`Computability.prefixComplexityCond_comp_right_partrec`), and Chaitin's conditional complexity `Computability.chaitinComplexityCond` ($K(y \mid x^*)$).
- Universal a priori semimeasure `Computability.univPriorProb` ($Q(x)$), with `Computability.tsum_univPriorProb_le_one` and `Computability.two_inv_pow_prefixComplexity_le_univPriorProb`.
- **Levin's Coding Theorem** (`Computability.exists_prefixComplexity_le_of_computable_approx`, `Computability.exists_lsc_semimeasure_le_two_pow_prefixComplexity`), specialized to `Computability.univPriorProb` (`Computability.abs_prefixComplexity_add_logb_univPriorProb_le`) and to the pair marginal (`Computability.exists_tsum_univPriorProb_pairStrings_le`).

**Main declarations**

- `Computability.canonMinPrefixProg`, `Computability.progToPairWithLen`, `Computability.pairToMinProg`, `Computability.prefixComplexityCond_comp_right_partrec`, `Computability.chaitinComplexityCond`: canonical minimal prefix-free programs and Chaitin's conditional complexity.
- `Computability.univPriorProb`, `Computability.tsum_univPriorProb_le_one`, `Computability.two_inv_pow_prefixComplexity_le_univPriorProb`: universal a priori semimeasure.
- `Computability.exists_prefixComplexity_le_of_computable_approx`, `Computability.exists_prefixComplexity_le_of_lsc_semimeasure`, `Computability.exists_lsc_semimeasure_le_two_pow_prefixComplexity`, `Computability.stageHits`, `Computability.firstStageHits`, `Computability.stageProgApprox`, `Computability.univPriorApprox`, `Computability.abs_prefixComplexity_add_logb_univPriorProb_le`, `Computability.univPriorPairApprox`, `Computability.exists_tsum_univPriorProb_pairStrings_le`: Levin's coding theorem and applications.

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*; [Vitanyi & Li 2000](https://doi.org/10.1109/18.825807), *Minimum description length induction, Bayesianism, and Kolmogorov complexity*; [Chaitin 1987](https://doi.org/10.1017/cbo9780511608858), *Algorithmic Information Theory*


### Conditional Prefix-Free Complexity Chaining, Mutual Information, and Information Distance

`PaperLib.Computability.KolmogorovComplexity.MutualInformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/MutualInformation.lean) · 31 public theorems · 15 definitions · 550 lines

This module develops fundamental calculus properties of conditional prefix-free Kolmogorov complexity $K_U(x \mid y)$ on the universal prefix-free machine `Computability.univPrefixMachine`:

- **Strict positivity**: every halting program on `univPrefixMachine` is nonempty, giving $1 \le K_U(x \mid y)$ and $1 \le K_U(x)$.
- **Conditional triangle inequality**: sequential chaining of two prefix-free Kleene codes yields a uniform constant $c_{\mathrm{trans}} \in \mathbb{N}$ such that $K_U(x \mid z) \le K_U(x \mid y) + K_U(y \mid z) + c_{\mathrm{trans}}$ for all binary words $x, y, z \in \{0,1\}^*$.
- **Self-conditioning and pairing projection bounds**: $K_U(x \mid x) \le c_{\mathrm{self}}$, $K_U(y \mid \langle y, z \rangle_{\mathrm{sd}}) \le c_{\mathrm{fst}}$, $K_U(z \mid \langle y, z \rangle_{\mathrm{sd}}) \le c_{\mathrm{snd}}$, and monotonicity under conditioning on a self-delimiting pair.
- **Prefix algorithmic mutual information**: $I_K(x : y) := K_U(y) - K_U(y \mid x)$ (in $\mathbb{Z}$ and $\mathbb{R}$) and conditional mutual information $I_K(x : y \mid z) := K_U(y \mid z) - K_U(y \mid \langle z, x \rangle_{\mathrm{sd}})$, with upper/lower bounds, self-information lower bound, and telescoping decomposition.
- **Algorithmic information distance**: $E_K(x, y) := 0$ if $x = y$ and $\max(K_U(x \mid y), K_U(y \mid x))$ otherwise, satisfying $E_K(x, y) = 0 \iff x = y$, symmetry, and the approximate triangle inequality up to $c_{\mathrm{trans}}$.

**Main declarations**

- `Computability.one_le_prefixComplexityCond`, `Computability.one_le_prefixComplexity`
- `Computability.exists_prefixComplexityCond_trans`, `Computability.prefixTransConst`, `Computability.prefixComplexityCond_le_add_trans`
- `Computability.exists_prefixComplexityCond_self_le`, `Computability.prefixSelfConst`, `Computability.prefixComplexityCond_self_le`
- `Computability.prefixDropCondConst`, `Computability.prefixComplexityCond_le_prefixComplexity_add`, `Computability.prefixPairCondConst`, `Computability.prefixComplexityCond_pairStrings_le`
- `Computability.exists_prefixComplexityCond_fst_pairStrings_le`, `Computability.exists_prefixComplexityCond_snd_pairStrings_le`, `Computability.exists_prefixComplexityCond_pairStrings_le_left`, `Computability.exists_prefixComplexityCond_pairStrings_le_right`
- `Computability.prefixMutualInfo`, `Computability.prefixMutualInfoReal`, `Computability.prefixMutualInfoCondReal`
- `Computability.prefixInfoDist`, `Computability.prefixInfoDist_eq_zero_iff`, `Computability.prefixInfoDist_le_add_trans`

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Grünwald & Vitanyi 2004](https://doi.org/10.48550/arxiv.cs/0410002), *Shannon Information and Kolmogorov Complexity*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Oracle-Relativized Type-2 Kolmogorov Complexity on the Unit Cube

`PaperLib.Computability.KolmogorovComplexity.OracleCubeFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/OracleCubeFunction.lean) · 28 public theorems · 14 definitions · 926 lines

This module develops oracle-relativized Type-2 prefix-free Kolmogorov complexity for real-valued functions `g : Computability.unitCube d → ℝ` given black-box query access to a rational value oracle `O_f : List ℚ → ℕ → ℚ`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- Oracle multiplexing (`Computability.multiplexCubeOracle`) interleaving a point approximation oracle `φ : ℕ → (Fin d → ℚ)` on even indices and `O_f` on odd indices.
- Oracle-relativized cube computability (`Computability.ComputesCubeWithOracleCode`, `Computability.OracleType2ComputesCubeOn`) and prefix-free complexity (`Computability.oracleCubeComplexityWRT`, `Computability.oracleCubeComplexity`), machine invariance, comparison `oracleCubeComplexity O_f d g ≤ type2CubeComplexity d g + c`, and exponential sublevel finiteness and cardinality bounds (`≤ 2 ^ k` and `≤ 2 ^ (k + 1) - 1`).
- Parametric oracle-evaluator upper bounds (`Computability.exists_const_oracleCubeComplexity_le_of_oracle_eval`), rational value oracle existence (`Computability.toUnitCubePoint`, `Computability.IsCubeValOracle`, `Computability.exists_isCubeValOracle`), and a strict separation witness between oracle-relative and un-relativized Type-2 cube complexity.

**Main definitions**

- `Computability.multiplexCubeOracle`: single-oracle interleaving of a rational point oracle `φ` on even indices and a rational value oracle `O_f` on odd indices.
- `Computability.ComputesCubeWithOracleCode`: single-oracle Kleene computation of `g : unitCube d → ℝ` relative to `O_f`.
- `Computability.OracleType2ComputesCubeOn`: prefix-free universal machine realization of `ComputesCubeWithOracleCode` via self-delimiting `(e, w)` pairs.
- `Computability.oracleCubeComplexityWRT`, `Computability.oracleCubeComplexity`: machine-relative and canonical oracle-relativized Type-2 Kolmogorov complexity on `unitCube d`.
- `Computability.toUnitCubePoint`, `Computability.IsCubeValOracle`: coordinatewise clamping of rational lists to `[0, 1]^d` and rational value oracle specification for `f : unitCube d → ℝ`.

**Main results**

- `Computability.computesCubeWithOracleCode_unique`, `Computability.oracleType2ComputesCubeOn_unique`: extensional uniqueness of the real function computed by a code or program relative to `O_f`.
- `Computability.oracleCubeComplexityWRT_invariance`: Solomonoff–Kolmogorov–Chaitin machine invariance for `oracleCubeComplexityWRT` up to an additive constant.
- `Computability.oracleCubeComplexity_le_type2CubeComplexity`: uniform upper bound `oracleCubeComplexity O_f d g ≤ type2CubeComplexity d g + c`.
- `Computability.finite_oracleCubeComplexity_le`, `Computability.natCard_oracleCubeComplexity_le`, `Computability.natCard_oracleCubeComplexity_le_two_pow_succ_sub_one`: sublevel finiteness and `2 ^ k` / `2 ^ (k + 1) - 1` cardinality bounds.
- `Computability.exists_const_oracleCubeComplexity_le_of_oracle_eval`: parametric logarithmic upper bound `|w| + 2 ⌊log₂ |w|⌋ + c` for computable oracle-query evaluators.
- `Computability.exists_isCubeValOracle`, `Computability.exists_oracleCubeComplexity_lt_top_and_type2CubeComplexity_eq_top`: existence of rational value oracles for every `f : unitCube d → ℝ` and strict separation from un-relativized Type-2 cube complexity.

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; Weihrauch 2000, *Computable Analysis: An Introduction*


### Relativized Prefix-Free Machines and Universal Oracle Prefix-Free Machine

`PaperLib.Computability.KolmogorovComplexity.OraclePrefix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/OraclePrefix.lean) · 50 public theorems · 13 definitions · 1,044 lines

Flags: 2 formalization caveats

This module develops relativized plain and prefix-free machines over binary strings `List Bool` with respect to an arbitrary set oracle `A : Set ℕ`, proves uniform primitive-recursive stage compilation theorems for single-oracle codes, builds conflict-trimmed prefix-free oracle machines `Computability.evalOraclePrefixCode`, and constructs a uniform universal oracle prefix-free machine `Computability.univOraclePrefixMachine`.

**Main declarations**

- `Computability.exists_code_of_computable_nat`, `Computability.exists_code_oracleList`, `Computability.exists_code_rfindOpt_of_primrec`, `Computability.exists_code_machine_of_primrec_stage`, `Computability.exists_code_selfDelimMachine`: uniform single-oracle code compilers for computable functions, oracle-prefix table builders, and primitive-recursive stage evaluators.
- `Computability.evalOraclePlainCode`, `Computability.IsOraclePlainMachine`, `Computability.IsOraclePrefixFreeMachine`: relativized plain and prefix-free machines on `List Bool`.
- `Computability.evalOraclePlainStep`, `Computability.OracleStageConflicts`, `Computability.evalOraclePrefixStage`, `Computability.evalOraclePrefixCode`, `Computability.exists_code_evalOraclePrefixCode`, `Computability.isOraclePrefixFreeMachine_evalOraclePrefixCode`, `Computability.evalOraclePrefixCode_eq_evalOraclePlainCode`: bounded oracle evaluation and conflict-trimmed prefix-free stage enumeration.
- `Computability.univOraclePrefixMachine`, `Computability.univListPrefixStage`, `Computability.univOraclePrefixStage`, `Computability.isPrefixFree_dom_univOraclePrefixMachine`, `Computability.exists_code_univOraclePrefixMachine`, `Computability.isOraclePrefixFreeMachine_univOraclePrefixMachine`, `Computability.universal_univOraclePrefixMachine`, `Computability.universal_univOraclePrefixMachine_of_isOraclePrefixFreeMachine`, `Computability.exists_univOraclePrefixMachine_eq`: uniform universal oracle prefix-free machine and its stage enumeration.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*


### Relativized Prefix-Free Kolmogorov Complexity, Kraft's Inequality, and Monotonicity Bounds

`PaperLib.Computability.KolmogorovComplexity.OraclePrefixBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/OraclePrefixBounds.lean) · 31 public theorems · 11 definitions · 1,075 lines

This module defines conditional, unconditional, and pair relativized prefix-free Kolmogorov complexities `Computability.oraclePrefixComplexityCond` ($K^A(x \mid y)$), `Computability.oraclePrefixComplexity` ($K^A(x)$), and `Computability.oraclePrefixComplexityPair` ($K^A(\langle x, y \rangle_{\mathrm{sd}})$) relative to the uniform universal oracle prefix-free machine `Computability.univOraclePrefixMachine`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- Uniform machine invariance for single-oracle codes and arbitrary oracle prefix-free machines.
- Kraft's inequality in `ℝ≥0∞` and sublevel cardinality bounds (both non-strict `≤ 2^r` and strict `< 2^r`).
- Uniform additive upper bounds: conditioning monotonicity, unary and binary computable post-composition bounds, self-delimiting length and `Nat.bits` logarithmic bounds, and conditional/unconditional pair subadditivity.
- Oracle monotonicity under Turing reducibility `TuringReducible` and uniform Turing-join monotonicity (`Set.turingJoin`).
- Canonical function-oracle encoding `Computability.encodeFunOracle` with uniform logarithmic and fixed-width indexed lookup complexity bounds.

**Main definitions**

- `Computability.oraclePrefixComplexityCond`: conditional relativized prefix-free Kolmogorov complexity $K^A(x \mid y)$.
- `Computability.oraclePrefixComplexity`: unconditional relativized prefix-free Kolmogorov complexity $K^A(x) := K^A(x \mid \varepsilon)$.
- `Computability.oraclePrefixComplexityPair`: relativized pair complexity $K^A(\langle x, y \rangle_{\mathrm{sd}})$.
- `Computability.encodeFunOracle`: canonical set-oracle encoding of a function `ℕ → List Bool`.

**Main results**

- `Computability.oraclePrefixComplexityCond_le_of_evalOraclePrefixCode`, `Computability.oraclePrefixComplexityCond_le_of_isOraclePrefixFreeMachine`: machine invariance.
- `Computability.tsum_ennreal_two_inv_pow_oraclePrefixComplexityCond_le_one`, `Computability.tsum_ennreal_two_inv_pow_oraclePrefixComplexity_le_one`, `Computability.natCard_oraclePrefixComplexityCond_le`, `Computability.natCard_oraclePrefixComplexity_le`, `Computability.natCard_oraclePrefixComplexityCond_lt`: Kraft's inequality and sublevel counting.
- `Computability.oraclePrefixComplexityCond_le_oraclePrefixComplexity_add`, `Computability.oraclePrefixComplexityCond_map_le`, `Computability.oraclePrefixComplexityCond_map₂_le`, `Computability.oraclePrefixComplexityCond_selfDelim_le`, `Computability.oraclePrefixComplexity_nat_bits_le`, `Computability.oraclePrefixComplexityPair_le_add`, `Computability.oraclePrefixComplexityPair_le_add_uncond`: uniform complexity upper bounds.
- `Computability.oraclePrefixComplexityCond_mono_turingReducible`, `Computability.oraclePrefixComplexityCond_turingJoin_left_uniform`, `Computability.oraclePrefixComplexityCond_turingJoin_left`, `Computability.oraclePrefixComplexityCond_turingJoin_right_uniform`, `Computability.oraclePrefixComplexityCond_turingJoin_right`: oracle monotonicity and join bounds.
- `Computability.oraclePrefixComplexity_encodeFunOracle_le`, `Computability.oraclePrefixComplexity_encodeFunOracle_pair_le`: uniform function-oracle lookup bounds.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*


### Relativized Kraft–Chaitin Theorem and Prefix Symmetry of Information

`PaperLib.Computability.KolmogorovComplexity.OracleSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/OracleSymmetry.lean) · 14 public theorems · 20 definitions · 1,445 lines

This module proves the uniform relativized Kraft–Chaitin theorem via an online filtered dyadic block allocator, develops uniform conditional auxiliary-input change inequalities for relativized prefix-free Kolmogorov complexity $K^A(x \mid y)$, and establishes exact relativized prefix Symmetry of Information (both the $O(1)$ form conditioned on $\langle u, 0^{K^A(u)} \rangle$ and the $O(\log K^A(u))$ two-sided chain rule) with constants independent of the oracle `A : Set ℕ`.

**Main declarations**

- `Computability.exists_oraclePrefixComplexityCond_le_of_primrec_kraft_local`, `Computability.exists_oraclePrefixComplexityCond_le_of_primrec_kraft`: uniform relativized Kraft–Chaitin complexity bounds (per-`(A, y)` filtered form and global Kraft-sum form).
- `Computability.oraclePrefixComplexityCond_comp_aux_le`, `Computability.oraclePrefixComplexityCond_le_of_pair_aux`, `Computability.oraclePrefixComplexityCond_le_add_cond`, `Computability.oraclePrefixComplexityCond_le_cond_pair_nat`: uniform conditional auxiliary-input change and logarithmic drop bounds.
- `Computability.oraclePairWeight`, `Computability.tsum_oraclePairWeight_le_one`, `Computability.two_inv_pow_le_oraclePairWeight`, `Computability.two_inv_pow_oraclePrefixComplexityPair_le_oraclePairWeight`, `Computability.exists_oraclePairWeight_le_two_inv_pow`: relativized pair-program halting weight and its Kraft–Chaitin upper bound $P^A(u) \le 2^{-(K^A(u) - c_1)}$.
- `Computability.add_cond_pair_nat_le_oraclePrefixComplexityPair`, `Computability.add_le_oraclePrefixComplexityPair_add_log2`, `Computability.abs_oraclePrefixComplexityPair_sub_add_le_log2`: exact relativized prefix Symmetry of Information and two-sided logarithmic chain rule.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Lutz & Lutz 2018](https://doi.org/10.1145/3201783), *Algorithmic Information, Plane Kakeya Sets, and Conditional Dimension*


### Prefix-Free Binary Pair Codecs and Product `Encodable` Combinators

`PaperLib.Computability.KolmogorovComplexity.PairCodec` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/PairCodec.lean) · 33 public theorems · 9 definitions · 487 lines

This module builds logarithmic-overhead prefix-free binary pair codecs `logPairStrings` and universe-polymorphic product encoders `prefixPairEncode` together with streaming decoders, `Encodable (α × β)` constructors, and Kraft inequalities under standard Lean axioms.

**Main declarations**

- `PaperLib.logPairStrings`, `PaperLib.decodeLogPairStringsStep`, `PaperLib.decodeLogPairStrings`, `PaperLib.logPairStringsEquivRange`: logarithmic-overhead prefix-free pairing `logSelfDelim x ++ logSelfDelim y` with primitive recursive streaming and whole-word parsers and Kraft inequalities in `ℝ≥0∞` and `ℝ`.
- `PaperLib.prefixPairEncode`, `PaperLib.prefixPairDecodeStep`, `PaperLib.encodableOfPrefixPairCodec`: universe-polymorphic prefix-free product codec and constructive `Encodable (α × β)` combinator for left-invertible binary codecs.
- `PaperLib.logPairNatCodec`, `PaperLib.logPairNatCodecEncodable`: explicit logarithmic-overhead prefix-free binary pair code on `ℕ × ℕ`.

**Literature-linked results**

- *theorem, close match* — Logarithmic pair length bounds, prefix-freeness, primitive recursiveness, and Kraft sum inequalities for binary pair codecs. (5 declarations; Li & Vitányi 2019; Carneiro 2019)

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Point Kolmogorov Complexity, Dyadic Grid Equivalence, and Geometric Complexity Bounds

`PaperLib.Computability.KolmogorovComplexity.PointComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/PointComplexity.lean) · 59 public theorems · 38 definitions · 1,472 lines

Relativized Kolmogorov complexity for points in `EuclideanSpace ℝ (Fin d)` built on `Computability.oraclePrefixComplexityCond` and `Computability.oraclePrefixComplexity`: canonical Euclidean embeddings (`ratVecToEuclidean`, `realToEuclid1`, `pairEuclidean`), rational vector encodings (`encodeRat`/`decodeRat`, `encodeRatVecBits`/`decodeRatVecBits`), shifted dyadic approximations (`dyadicShift`, `dyadicApprox`), point complexities (`oraclePointComplexity`, `oraclePointComplexityGivenRat`, `oraclePointComplexityCond`, `oraclePointComplexityCondEq`), canonical point oracle (`pointOracle`), dyadic grid equivalence, dimension upper bounds, and geometric/arithmetic bounds for affine combinations $x + t z$ and dyadic reals.

**Public declarations** (extracted from source; the module docstring lists none)

`ratVecToEuclidean`, `realToEuclid1`, `encodeRat`, `decodeRat`, `encodeRatVecBits`, `decodeRatVecBits`, `pairEuclidean`, `dyadicShift`, `dyadicApprox`, `dist_dyadicApprox_lt`, `exists_ratVec_dist_lt`, `oraclePointComplexity`, `oraclePointComplexity_le`, `exists_ratVec_oraclePointComplexity_eq`, `oraclePointComplexity_mono_r`, `oraclePointComplexity_le_dyadic`, `oraclePointComplexityGivenRat`, `oraclePointComplexityGivenRat_le`, `exists_ratVec_oraclePointComplexityGivenRat_eq`, `oraclePointComplexityGivenRat_le_oraclePointComplexity_add`, `oraclePointComplexityCond`, `oraclePointComplexityCondEq`, `oraclePointComplexityGivenRat_le_cond`, `exists_ratVec_oraclePointComplexityCond_eq`, `oraclePointComplexityCond_le_of_forall`, `le_oraclePointComplexityCond_of_exists`, `pointOracle`, `oraclePointComplexity_pointOracle_self`, `oraclePointComplexity_mono_turingReducible`, `oraclePointComplexity_turingJoin_left`, `oraclePointComplexity_turingJoin_right`, `dyadicApprox_complexity_le_oraclePointComplexity_add_log`, `dyadic_cond_le_oraclePointComplexityCond`, `oraclePointComplexityCond_le_dyadic_cond`, `dyadicApprox_pair_complexity_le`, `oraclePointComplexity_pair_le_dyadicApprox_pair`, `dyadicApprox_of_finer_le`, `oraclePrefixComplexity_dyadicApprox_le`, `oraclePointComplexity_le_dim_mul_add_log`, `oraclePointComplexity_add_smul_le` …

**Sources**: [Lutz & Lutz 2018](https://doi.org/10.1145/3201783), *Algorithmic Information, Plane Kakeya Sets, and Conditional Dimension*; [Mayordomo 2002](https://doi.org/10.1016/s0020-0190(02)00343-5), *A Kolmogorov complexity characterization of constructive Hausdorff dimension*; [Lutz 2003](https://doi.org/10.1016/s0890-5401(03)00187-1), *The dimensions of individual strings and sequences*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*


### Point Symmetry of Information, Effective Hausdorff Dimension, and the Point-to-Set Principle

`PaperLib.Computability.KolmogorovComplexity.PointToSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/PointToSet.lean) · 24 public theorems · 2 definitions · 1,352 lines

This module establishes the relativized Point Symmetry of Information in Euclidean space `EuclideanSpace ℝ (Fin d)`, defines relativized effective Hausdorff dimension `effectiveDimH`, proves the Hausdorff null-set theorem and upper bound `dimH E ≤ ⨆ x ∈ E, effectiveDimH A x`, establishes the Lutz–Lutz Point-to-Set Principle `dimH E = ⨅ A : Set ℕ, ⨆ x ∈ E, effectiveDimH A x` (together with its 1-dimensional `ℝ` specialization via `realToEuclid1`), and develops the basic API for oracle-random points `IsOracleRandom`.

**Main declarations**

- `Computability.abs_pointComplexity_pair_sub_add_le_log`, `Computability.abs_pointComplexity_cond_self_sub_le_log`, `Computability.pointComplexity_cond_self_add_le`, `Computability.pointComplexity_le_cond_self_add`: relativized Point Symmetry of Information for pairs and multi-scale self-conditioning.
- `Computability.effectiveDimH`, `Computability.effectiveDimH_def`, `Computability.effectiveDimH_le_dim`, `Computability.effectiveDimH_mono_turingReducible`, `Computability.effectiveDimH_turingJoin_left`, `Computability.effectiveDimH_turingJoin_right`, `Computability.effectiveDimH_pointOracle_self`, `Computability.effectiveDimH_add_smul_le_of_complexity_bound`: relativized effective Hausdorff dimension and its basic bounds.
- `Computability.hausdorffMeasure_effectiveDimH_lt_eq_zero`, `Computability.dimH_le_iSup_effectiveDimH`, `Computability.volume_effectiveDimH_lt_eq_zero`: Hausdorff null-set theorem and dimension upper bound.
- `Computability.exists_oracle_iSup_effectiveDimH_le_dimH`, `Computability.exists_oracle_iSup_effectiveDimH_eq_dimH`, `Computability.pointToSet_dimH`, `Computability.dimH_realToEuclid1_image`, `Computability.exists_oracle_iSup_effectiveDimH_eq_dimH_real`, `Computability.pointToSet_dimH_real`: the Point-to-Set Principle in `EuclideanSpace ℝ (Fin d)` and `ℝ`.
- `Computability.IsOracleRandom`, `Computability.isOracleRandom_def`, `Computability.isOracleRandom_iff`, `Computability.IsOracleRandom.effectiveDimH_eq`, `Computability.IsOracleRandom.abs_cond_self_sub_le_log`: effective randomness in Euclidean space.

**Sources**: [Lutz & Lutz 2018](https://doi.org/10.1145/3201783), *Algorithmic Information, Plane Kakeya Sets, and Conditional Dimension*; [Mayordomo 2002](https://doi.org/10.1016/s0020-0190(02)00343-5), *A Kolmogorov complexity characterization of constructive Hausdorff dimension*; [Lutz 2003](https://doi.org/10.1016/s0890-5401(03)00187-1), *The dimensions of individual strings and sequences*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*


### Binary Word Encodings, Prefix-Free Codes, Kraft's Inequality, and Additive Asymptotics

`PaperLib.Computability.KolmogorovComplexity.PrefixCode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/PrefixCode.lean) · 99 public theorems · 13 definitions · 886 lines

This module develops the discrete coding, binary word enumeration, Kraft-sum, self-delimiting encoding, binary bit-decoding, and additive asymptotic infrastructure underlying plain and prefix-free Kolmogorov complexity over binary words `List Bool`:

- Unary representations `Computability.natAsString` (`0^n`), fixed-length and bounded-length binary word levels (`Computability.stringsOfLength`, `Computability.wordsOfLength`, `Computability.stringsLengthLt`), and maximum word length (`Computability.maxLenList`).
- Basic prefix-freeness criteria, non-vacuity and non-tautology witnesses, Kraft's inequality in `ℝ` and `ℝ≥0∞` for finite and arbitrary prefix-free sets of binary strings, cumulative `Finset.Icc` partial sum bounds, and the bounded-length cardinality bound `Nat.card {σ ∈ S | |σ| ≤ r} ≤ 2^r` extending Mathlib's `InformationTheory.IsPrefixFree`.
- Self-delimiting unary index prefixing `Computability.encodeWithIndex` (`0^e 1 p`) and its primitive recursive parser `Computability.decodeWithIndex`, self-delimiting word pairing `Computability.pairStrings` (`0^{|x|} 1 x y`), self-delimiting word encoding `Computability.selfDelim` (`0^{|s|} 1 s`) and its prefix-free parser `Computability.decodeSelfDelim`, and least-significant-bit binary decoding `Computability.ofBits`.
- Asymptotic inequality (`Computability.AsymptoticLe`, `≤⁺`) and asymptotic equality (`Computability.AsymptoticEq`, `=⁺`) up to an additive constant, together with preorder, equivalence, pointwise-addition, `ℕ`-to-`ℝ` cast, and nontrivial separation properties.

**Main declarations**

- `Computability.natAsString`, `Computability.stringsOfLength`, `Computability.wordsOfLength`, `Computability.maxLenList`, `Computability.stringsLengthLt`: unary binary words and finite sets and duplicate-free lists of binary words of prescribed or bounded length.
- `InformationTheory.isPrefixFree_empty`, `InformationTheory.isPrefixFree_singleton`, `InformationTheory.IsPrefixFree.of_length_eq`, `InformationTheory.IsPrefixFree.sum_two_inv_pow_length_le_one`, `InformationTheory.IsPrefixFree.sum_ennreal_two_inv_pow_length_le_one`, `InformationTheory.IsPrefixFree.summable_two_inv_pow_length`, `InformationTheory.IsPrefixFree.tsum_two_inv_pow_length_le_one`, `InformationTheory.IsPrefixFree.tsum_ennreal_two_inv_pow_length_le_one`, `InformationTheory.IsPrefixFree.sum_Icc_two_inv_pow_length_le_one`, `InformationTheory.IsPrefixFree.natCard_length_le`: prefix-freeness criteria, Kraft's inequality in `ℝ` and `ℝ≥0∞`, and prefix-free bounded-length cardinality bounds.
- `Computability.encodeWithIndex`, `Computability.decodeWithIndex`, `Computability.pairStrings`, `Computability.selfDelim`, `Computability.decodeSelfDelim`, `Computability.ofBits`: self-delimiting index, pair, and word encodings with primitive recursive parsers and binary bit-list evaluation.
- `Computability.AsymptoticLe`, `Computability.AsymptoticEq`: additive-constant asymptotic preorder and equivalence relations with scoped notations `≤⁺` and `=⁺` in `KolmogorovComplexity`.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*


### Plain and Prefix-Free Machines, Effective Enumeration, and Stage Composition

`PaperLib.Computability.KolmogorovComplexity.PrefixMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/PrefixMachine.lean) · 75 public theorems · 14 definitions · 952 lines

Flags: 3 formalization caveats

This module develops the partial-recursive machine model underlying plain ($C$) and prefix-free ($K$) Kolmogorov complexity on binary strings `List Bool`, effective enumerations of all plain and prefix-free machines via Kleene partial-recursive codes `Nat.Partrec.Code` and stage-conflict trimming, and primitive-recursive stage compositions of prefix-free and plain machines.

**Main declarations**

- `List.primrecRel_isPrefix`: primitive recursiveness of `List.IsPrefix` (`· <+: ·`) over any `Primcodable` alphabet.
- `Computability.IsPlainMachine`, `Computability.IsPrefixFreeMachine`: plain and prefix-free conditional partial-recursive machines on `List Bool`, with existence and separation witnesses.
- `Computability.evalPlainCode`, `Computability.stageProg`, `Computability.evalPlainStep`, `Computability.StageConflicts`, `Computability.evalPrefixStage`, `Computability.evalPrefixCode`: effective Kleene-code evaluation of plain machines and conflict-trimmed stage enumeration of prefix-free machines.
- `Computability.seqPrefixCombine`, `Computability.seqPrefixStage`, `Computability.seqPrefixMachine`, `Computability.isPrefixFreeMachine_seqPrefixMachine`: sequential composition of two prefix-free codes via a binary combiner.
- `Computability.prefixLenPlainCombine`, `Computability.prefixLenPlainStage`, `Computability.prefixLenPlainMachine`, `Computability.isPrefixFreeMachine_prefixLenPlainMachine`: length-delimited composition of a prefix-free length code with a plain code.

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*


### Prefix-Free Universal Coding, Kraft--Chaitin Allocation, and Incompressibility

`PaperLib.Computability.KolmogorovComplexity.PrefixUniversalCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/PrefixUniversalCoding.lean) · 47 public theorems · 9 definitions · 1,123 lines

This module unifies self-delimiting prefix-free machines, `Encodable` prefix codes, infinite and finite Kraft inequalities, constructive Kraft--Chaitin allocation, Shannon--Fano and Lempel--Ziv prefix-free coding bounds, Levin universal prior optimality, pigeonhole incompressibility with sharp $2^n(1 - 2^{-c})$ density, and Levin--Kolmogorov--Chaitin symmetry of information under standard Lean axioms.

**Main definitions**

- `PaperLib.Computability.decoderDomain`, `PaperLib.Computability.encodablePrefixCode`, `PaperLib.Computability.encodablePrefixDecode`: prefix-free machine halting domains and self-delimiting `Encodable` prefix codes.
- `PaperLib.Computability.lzPrefixCode`, `PaperLib.Computability.lzDecodeStep`, `PaperLib.Computability.lzPrefixDecode`, `PaperLib.Computability.lzPrefixMachine`: self-delimiting Lempel--Ziv (LZ76) prefix code, primitive recursive decoder, and induced prefix-free machine.
- `PaperLib.Computability.incompressibleStrings`, `PaperLib.Computability.prefixIncompressibleStrings`: finite sets of plain and prefix `c`-incompressible binary words of length `n`.

**Main results**

- `PaperLib.Computability.isPrefixFree_decoderDomain`, `PaperLib.Computability.encodablePrefixDecode_encodablePrefixCode`, `PaperLib.Computability.isPrefixFree_range_encodablePrefixCode`, `PaperLib.Computability.length_encodablePrefixCode_le_two_mul_log2`: prefix-freeness of machine halting domains and correctness, prefix-freeness, and logarithmic length bounds for `Encodable` codes.
- `PaperLib.InformationTheory.exists_shannonFano_prefixCode_of_subprobability`: Shannon--Fano prefix-free code construction for finite positive subprobabilities.
- `PaperLib.Computability.primrec_lzDecodeStep`, `PaperLib.Computability.primrec_lzPrefixDecode`, `PaperLib.Computability.isPrefixFreeMachine_lzPrefixMachine`, `PaperLib.Computability.prefixComplexity_le_lzComplexity_log_overhead`, `PaperLib.Computability.prefixFreeDomain_kraftSum_leOne_optimalCode`: unified Kraft, finite Kraft allocation, Kraft--Chaitin, Shannon--Fano, Shannon entropy optimality, Lempel--Ziv, and Levin coding bundle.
- `PaperLib.Computability.sub_card_le_card_incompressibleStrings`, `PaperLib.Computability.sub_card_le_card_prefixIncompressibleStrings`, `PaperLib.Computability.incompressibleStrings_highDensity_twoPowSubC`, `PaperLib.Computability.incompressibleStrings_nonempty`, `PaperLib.Computability.prefixIncompressibleStrings_nonempty`: pigeonhole bounds, sharp $2^n (1 - 2^{-c})$ density lower bounds, and universal nonemptiness of incompressible strings.
- `PaperLib.Computability.prefixComplexity_symmetry_mutualInfo`, `PaperLib.Computability.prefixComplexity_symmetrySubadditivity_logOverhead`: Li--Vitányi invariance, pairing subadditivity, logarithmic overhead, and Levin--Chaitin symmetry of information.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Primitive Recursive Kolmogorov Machines and Uniform Description-Length Bounds

`PaperLib.Computability.KolmogorovComplexity.PrimrecMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/PrimrecMachine.lean) · 34 public theorems · 7 definitions · 549 lines

Flags: 1 formalization caveat

This module compiles `Nat.Primrec.Code` programs into plain and self-delimiting prefix-free Kolmogorov machines, establishes `μ`-free Kleene code realizations and Kraft inequalities for self-delimiting wrappers, constructs universal Polish code-tree prefix-free evaluators, and proves uniform additive-constant description-length bounds across all primitive recursive programs under standard Lean axioms.

**Main declarations**

- `PaperLib.primrecCodePlainMachine`, `PaperLib.isPlainMachine_primrecCodePlainMachine`, `PaperLib.exists_isMuFree_evalPlainCode_eq_primrecCodePlainMachine`, `PaperLib.not_isPrefixFreeMachine_primrecCodePlainMachine`, `PaperLib.primrecCodeCondPlainMachine`: plain-machine compilation of `Nat.Primrec.Code` programs, `μ`-free Kleene realization, and non-prefix-freeness of unguarded total machines.
- `PaperLib.prefixWrapMachine`, `PaperLib.primrecCodePrefixWrapper`, `PaperLib.exists_evalPrefixCode_eq_primrecCodePrefixWrapper`: self-delimiting prefix-free wrapper combinator, agreement between `evalPlainCode` and `evalPrefixCode`, and Kraft bounds on halting domains.
- `PaperLib.primrecCodeTreeCondMachine`, `PaperLib.primrecCodeTreeArgMachine`: universal conditional and unconditional prefix-free evaluators on Polish-serialized `Nat.Primrec.Code` programs.
- `PaperLib.exists_uniform_prefixComplexityNat_primrecCode_le`, `PaperLib.exists_uniform_prefixComplexityCond_primrecCode_le`, `PaperLib.exists_uniform_prefixComplexityNat_primrecCode_log_le`, `PaperLib.exists_uniform_plainComplexityNat_primrecCode_le`: uniform additive-constant Kolmogorov complexity bounds across all `c : Nat.Primrec.Code` and `n : ℕ`.

**Literature-linked results**

- *theorem, close match* — μ-free Kleene code realizations, prefix-freeness and Kraft bounds for self-delimiting wrappers, and uniform Kolmogorov complexity upper bounds across all primitive recursive programs. (8 declarations; Li & Vitányi 2019; Shen, Uspensky & Vereshchagin 2017)

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Self-Delimiting Binary String and Natural-Number Prefix Codes

`PaperLib.Computability.KolmogorovComplexity.SelfDelimitingCode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/SelfDelimitingCode.lean) · 70 public theorems · 13 definitions · 811 lines

Flags: 1 formalization caveat

This module constructs primitive recursive, self-delimiting binary prefix codes with unary and logarithmic length headers, streaming and whole-word decoders, constructive equivalences onto code ranges, and Kraft sum bounds under standard Lean axioms.

**Main declarations**

- `PaperLib.primrec_natBits`: `Nat.bits` is primitive recursive.
- `PaperLib.tsum_ennreal_two_inv_pow_length_le_one_of_injective`, `PaperLib.tsum_real_two_inv_pow_length_le_one_of_injective`, `PaperLib.summable_real_two_inv_pow_length_of_injective`: indexed Kraft inequalities and summability for injective prefix-free codeword maps.
- `PaperLib.natAsStringSelfDelim`, `PaperLib.decodeNatAsStringSelfDelim`, `PaperLib.natAsStringSelfDelimEquivRange`, `PaperLib.selfDelimRangeEquivListBool`: unary-header self-delimiting natural-number code `selfDelim (natAsString n)` ($0^n 1 0^n$), contrasted with `PaperLib.not_isPrefixFree_range_natAsString`.
- `PaperLib.logSelfDelim`, `PaperLib.decodeLogSelfDelimStep`, `PaperLib.decodeLogSelfDelim`, `PaperLib.logSelfDelimEquivRange`: logarithmic-overhead self-delimiting binary string code `pairStrings s.length.bits s` of bit-length at most `|s| + 2 ⌊log₂ |s|⌋ + 3`.
- `PaperLib.logNatPrefixCode`, `PaperLib.decodeLogNatStep`, `PaperLib.logNatEquivRange`: iterated-logarithmic natural-number prefix code `logSelfDelim n.bits`.
- `PaperLib.paddedPrefixWord`, `PaperLib.decodePaddedPrefixWordStep`: self-delimiting fixed-width binary-padded words `pairStrings k.bits (padBits k n)`.

**Literature-linked results**

- *theorem, close match* — Primitive recursiveness, prefix-freeness, |s| + 2 floor(log_2 |s|) + 3 length bound, and Kraft inequalities for self-delimiting codes. (6 declarations; Li & Vitányi 2019; Carneiro 2019)

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Vitanyi & Li 2000](https://doi.org/10.1109/18.825807), *Minimum description length induction, Bayesianism, and Kolmogorov complexity*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Stage-Wise Computable Upper Approximation to Prefix-Free Kolmogorov Complexity

`PaperLib.Computability.KolmogorovComplexity.StageApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/StageApproximation.lean) · 22 public theorems · 6 definitions · 454 lines

This module constructs a canonical primitive-recursive, stage-wise, monotonically non-increasing, program-backed upper approximation `Computability.prefixComplexityStageApprox` ($K_s(x)$) to prefix-free Kolmogorov complexity `Computability.prefixComplexity` ($K(x)$) over binary words `List Bool`, proves the stage-wise Kraft inequality and sublevel counting bounds at every stage, establishes eventual stabilization to $K(x)$, and proves that no computable monotonically non-decreasing approximation can converge pointwise to $K$. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Computability.prefixComplexityStageProg`: stage-`s` shortest halting program for `x` on `Computability.univPrefixMachine` up to stage `s`.
- `Computability.prefixComplexityStageApprox`: stage-`s` upper approximation $K_s(x)$ defined as the length of `Computability.prefixComplexityStageProg s x`.

**Main results**

- `Computability.prefixComplexityStageApprox_def`: definitional formula for `Computability.prefixComplexityStageApprox`.
- `Computability.primrec₂_prefixComplexityStageProg`, `Computability.primrec₂_prefixComplexityStageApprox`, `Computability.computable₂_prefixComplexityStageApprox`: primitive recursiveness and computability of the stage approximation.
- `Computability.mem_univPrefixMachine_prefixComplexityStageProg`, `Computability.prefixComplexityStageProg_injective`, `Computability.isPrefixFree_range_prefixComplexityStageProg`, `Computability.one_le_prefixComplexityStageApprox`: program soundness, injectivity, stage-wise prefix-freeness, and positive length lower bound.
- `Computability.sum_two_inv_pow_prefixComplexityStageApprox_le_one`, `Computability.summable_two_inv_pow_prefixComplexityStageApprox`, `Computability.tsum_two_inv_pow_prefixComplexityStageApprox_le_one`, `Computability.card_filter_finset_prefixComplexityStageApprox_le`, `Computability.card_filter_finset_prefixComplexityStageApprox_le_real`, `Computability.card_filter_prefixComplexityStageApprox_le`, `Computability.card_filter_prefixComplexityStageApprox_le_real`: stage-wise Kraft inequality and sublevel cardinality bounds over arbitrary finite sets and fixed-length binary words.
- `Computability.prefixComplexity_le_prefixComplexityStageApprox`, `Computability.prefixComplexityStageApprox_succ_le`, `Computability.prefixComplexityStageApprox_antitone`, `Computability.eventually_prefixComplexityStageApprox_eq`, `Computability.tendsto_prefixComplexityStageApprox`, `Computability.tendsto_real_prefixComplexityStageApprox`: upper-bound property, antitone monotonicity, eventual stabilization, and convergence in `ℕ` and `ℝ`.
- `Computability.not_exists_computable_monotone_tendsto_prefixComplexity`: impossibility of a computable monotonically non-decreasing approximation converging pointwise to $K$.

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*


### Kolmogorov–Levin Decomposition and Symmetry of Plain Algorithmic Information

`PaperLib.Computability.KolmogorovComplexity.Symmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/Symmetry.lean) · 35 public theorems · 17 definitions · 1,152 lines

This module develops the Kolmogorov–Levin chain rule (1967) for plain Kolmogorov complexity of self-delimiting pairs, establishes symmetry up to logarithmic additive terms of plain algorithmic mutual information, and proves that the $O(\log C(x, y))$ defect in both the chain rule and mutual-information symmetry is asymptotically sharp:

- Primitive-recursive pair unparsing `Computability.unpairStrings` inverting `Computability.pairStrings` (with `selfDelim x ++ y = pairStrings x y`), fixed-width least-significant-bit padding `Computability.padBits` recovering `n % 2 ^ k` under `Computability.ofBits`, and the plain logarithmic upper bound $C(n) \le^+ \lfloor \log_2 n \rfloor$ (`Computability.plainComplexityNat_le_log2`).
- Plain pair complexity `Computability.plainComplexityPair` ($C(x, y) := C(\langle x, y \rangle_{\mathrm{sd}})$), pair-conditioned plain complexity `Computability.plainComplexityGivenPair` ($C(x \mid y, z) := C(x \mid \langle y, z \rangle_{\mathrm{sd}})$), and integer-valued plain algorithmic mutual information `Computability.plainMutualInfo` ($I_C(x : y) := C(y) - C(y \mid x)$), together with projection, swap-symmetry, almost-nonnegativity, and length-prefixed upper chain-rule bounds (`Computability.plainComplexityPair_le_add_two_log2`, `Computability.plainComplexity_le_add_cond`, `Computability.plainComplexityPair_le_add_log2_pair`).
- Constructive stage-enumeration proof of the Kolmogorov–Levin lower bound $C(x) + C(y \mid x) \le C(x, y) + O(\log_2(C(x, y) + 2))$ (`Computability.add_le_plainComplexityPair_add_log2`), yielding the two-sided plain chain rule (`Computability.abs_plainComplexityPair_sub_add_le_log2`) and symmetry up to $O(\log_2(C(x, y) + 2))$ of plain mutual information (`Computability.abs_sub_plainMutualInfo_le_log2`).
- Logarithmic sharpness (`Computability.exists_plainComplexityPair_gap_log2`): infinitely many pairs $(x, y) = (0^m, w)$ at exponentially growing complexity scales satisfy both $C(x) + C(y \mid x) - C(x, y) \ge \lfloor \log_2(C(x, y) + 2) \rfloor - c$ and $|I_C(x : y) - I_C(y : x)| \ge \lfloor \log_2(C(x, y) + 2) \rfloor - c$.

**Main declarations**

- `Computability.unpairStrings`, `Computability.padBits`, `Computability.plainComplexityNat_le_log2`: primitive-recursive pair unparsing, fixed-width binary bit padding, and logarithmic plain complexity upper bound on `ℕ`.
- `Computability.plainComplexityPair`, `Computability.plainComplexityGivenPair`, `Computability.plainMutualInfo`, `Computability.plainComplexityPair_le_add_two_log2`, `Computability.plainComplexityPair_le_add_log2_pair`: plain pair complexity, mutual information, and upper chain-rule bounds.
- `Computability.add_le_plainComplexityPair_add_log2`, `Computability.abs_plainComplexityPair_sub_add_le_log2`, `Computability.abs_sub_plainMutualInfo_le_log2`: Kolmogorov–Levin decomposition and logarithmic symmetry of plain algorithmic mutual information.
- `Computability.exists_mem_Ico_and_le_plainComplexityNat`, `Computability.exists_plainComplexityPair_gap_log2`: dyadic incompressible integers and logarithmic sharpness of the plain chain-rule and mutual-information asymmetry defects.

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Grünwald & Vitanyi 2004](https://doi.org/10.48550/arxiv.cs/0410002), *Shannon Information and Kolmogorov Complexity*


### Total Conditional Kolmogorov Complexity, Optimal Machines, and Step-Time Enumeration

`PaperLib.Computability.KolmogorovComplexity.TotalComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/TotalComplexity.lean) · 95 public theorems · 15 definitions · 1,080 lines

This module develops machine-relative plain Kolmogorov complexity in `ℕ∞`, total programs and total conditional Kolmogorov complexity, optimality of plain and total universal machines, bounded-step runtime minimization for Kleene codes, lexicographic ordering on fixed-length binary words, and prefix-filtered free program lists under standard Lean axioms.

**Main definitions**

- `PaperLib.Computability.plainComplexityCondOn`, `PaperLib.Computability.plainComplexityOn`, `PaperLib.Computability.plainComplexityNatOn`: machine-relative conditional, unconditional, and natural-number plain Kolmogorov complexity in `ℕ∞` (taking `⊤` when no program halts with the target output).
- `PaperLib.Computability.IsTotalProgram`, `PaperLib.Computability.totalComplexityCondOn`, `PaperLib.Computability.totalComplexityOn`, `PaperLib.Computability.totalComplexityNatOn`, `PaperLib.Computability.totalComplexityCond`, `PaperLib.Computability.totalComplexity`, `PaperLib.Computability.totalComplexityNat`: total programs and machine-relative / universal total Kolmogorov complexity in `ℕ∞`.
- `PaperLib.Computability.IsOptimalPlainMachine`, `PaperLib.Computability.IsTotalOptimalMachine`: optimality predicates for plain and total universal machines.
- `PaperLib.Computability.codeStepTime`, `PaperLib.Computability.freeProgs`: minimal halting step-time for Kleene codes via `Nat.rfind` over `Computability.evalPlainStep` and primitive-recursive prefix-filtered free program enumerations.

**Main results**

- `PaperLib.Computability.plainComplexityCondOn_univPlainMachine`, `PaperLib.Computability.card_plainComplexityCondOn_lt`, `PaperLib.Computability.exists_length_eq_and_le_plainComplexityCondOn`: agreement with `Computability.plainComplexityCond` on `Computability.univPlainMachine`, unconditional sublevel counting bounds `≤ 2 ^ r - 1`, and existence of incompressible words of every length.
- `PaperLib.Computability.isOptimalPlainMachine_univPlainMachine`, `PaperLib.Computability.isTotalOptimalMachine_univPlainMachine`, `PaperLib.Computability.asymptoticEq_plainComplexityCondOn_of_isOptimalPlainMachine`, `PaperLib.Computability.asymptoticEq_totalComplexityCondOn_of_isTotalOptimalMachine`: prefix-adjunction optimality criteria, optimality of `Computability.univPlainMachine`, and finite-constant invariance of optimal machines.
- `PaperLib.Computability.totalComplexityCond_lt_top`, `PaperLib.Computability.totalComplexityCond_le_totalComplexityCondOn`, `PaperLib.Computability.totalComplexityCond_map_le`, `PaperLib.Computability.plainComplexityCond_le_totalComplexityCond`: finiteness, machine invariance, computable-map monotonicity, and comparison with plain complexity.
- `PaperLib.Computability.partrec_codeStepTime`, `PaperLib.Computability.mem_codeStepTime_iff`, `PaperLib.Computability.wordsOfLength_pairwise_lex`, `PaperLib.Computability.primrec_freeProgs`, `PaperLib.Computability.length_freeProgs`: partial recursiveness and minimality of `codeStepTime`, strict lexicographic ordering on `Computability.wordsOfLength`, and cardinality of `freeProgs`.

**Literature-linked results**

- *theorem, close match* — Optimality and O(1)-invariance of universal machines for both plain and total conditional Kolmogorov complexity, together with C(x | y) ≤ CT(x | y) and CT(x) ≤⁺ |x|. (6 declarations; Shen, Uspensky & Vereshchagin 2017; Li & Vitányi 2019)

**Sources**: [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*


### Uncomputability of Plain and Prefix-Free Kolmogorov Complexity

`PaperLib.Computability.KolmogorovComplexity.Uncomputability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/Uncomputability.lean) · 46 public theorems · 0 definitions · 558 lines

This module formalizes Berry's paradox and Chaitin's uncomputability theorems for conditional and unconditional plain ($C$) and prefix-free ($K$) Kolmogorov complexity over binary words `List Bool`:

- **Unboundedness and infinite superlevel sets**: every superlevel set `{x : List Bool | m ≤ plainComplexityCond x y}`, `{x | m ≤ plainComplexity x}`, `{x | m ≤ prefixComplexityCond x y}`, and `{x | m ≤ prefixComplexity x}` is infinite (hence nonempty), so $C$ and $K$ (including on unary natural numbers `Computability.plainComplexityNat` and `Computability.prefixComplexityNat`) are unbounded above (`¬ BddAbove (Set.range ...)`).
- **Berry's paradox**: no computable sequence `g : ℕ → List Bool` can satisfy `m ≤ prefixComplexity (g m)` for all `m : ℕ` (nor the conditional or plain variants `m ≤ prefixComplexityCond (g m) y`, `m ≤ plainComplexity (g m)`, or `m ≤ plainComplexityCond (g m) y`), proved by comparing `prefixComplexity (g s.length)` at `s = natAsString m` against `2 * m.bits.length + c` and `4 * m.bits.length ≤ m + 8`.
- **No unbounded computable lower bound and uncomputability**: any computable function `B : List Bool → ℕ` everywhere bounded above by `prefixComplexity`, `prefixComplexityCond · y`, `plainComplexity`, or `plainComplexityCond · y` is bounded above (`BddAbove (Set.range B)`). Consequently, `Computability.prefixComplexity`, `Computability.plainComplexity`, `Computability.prefixComplexityCond`, `Computability.plainComplexityCond`, `Computability.prefixComplexityNat`, `Computability.plainComplexityNat`, and their strict and non-strict threshold predicates (`<`, `≤`) are uncomputable.
- **Positive contrast (computable upper bounds)**: unlike lower bounds, computable upper bounds on both `C` (`x.length + c`) and `K` (`2 * x.length + c`) do exist.

**Main declarations**

- `Computability.infinite_le_plainComplexityCond`, `Computability.infinite_le_plainComplexity`, `Computability.infinite_le_prefixComplexityCond`, `Computability.infinite_le_prefixComplexity`, `Computability.forall_exists_le_plainComplexityCond`, `Computability.forall_exists_le_plainComplexity`, `Computability.forall_exists_le_prefixComplexityCond`, `Computability.forall_exists_le_prefixComplexity`, `Computability.forall_exists_le_plainComplexityNat`, `Computability.forall_exists_le_prefixComplexityNat`, `Computability.not_bddAbove_plainComplexityCond`, `Computability.not_bddAbove_plainComplexity`, `Computability.not_bddAbove_prefixComplexityCond`, `Computability.not_bddAbove_prefixComplexity`: infinite superlevel sets and unboundedness of plain and prefix-free Kolmogorov complexity.
- `Computability.not_exists_computable_forall_le_prefixComplexity`, `Computability.not_exists_computable_forall_le_prefixComplexityCond`, `Computability.not_exists_computable_forall_le_plainComplexity`, `Computability.not_exists_computable_forall_le_plainComplexityCond`: Berry's paradox (no computable sequence can produce words of complexity exceeding every threshold).
- `Computability.exists_upper_bound_of_computable_le_prefixComplexity`, `Computability.bddAbove_of_computable_le_prefixComplexity`, `Computability.exists_upper_bound_of_computable_le_prefixComplexityCond`, `Computability.bddAbove_of_computable_le_prefixComplexityCond`, `Computability.exists_upper_bound_of_computable_le_plainComplexity`, `Computability.bddAbove_of_computable_le_plainComplexity`, `Computability.exists_upper_bound_of_computable_le_plainComplexityCond`, `Computability.bddAbove_of_computable_le_plainComplexityCond`: no unbounded computable lower bound exists for $K$ or $C$.
- `Computability.not_computable_prefixComplexity`, `Computability.not_computable_plainComplexity`, `Computability.not_computable_prefixComplexityCond`, `Computability.not_computable_plainComplexityCond`, `Computability.not_computable₂_prefixComplexityCond`, `Computability.not_computable₂_plainComplexityCond`, `Computability.not_computable_prefixComplexityNat`, `Computability.not_computable_plainComplexityNat`, `Computability.not_computablePred_prefixComplexity_lt`, `Computability.not_computablePred_plainComplexity_lt`, `Computability.not_computablePred_prefixComplexity_le`, `Computability.not_computablePred_plainComplexity_le`, `Computability.not_computablePred_prefixComplexityCond_lt`, `Computability.not_computablePred_plainComplexityCond_lt`, `Computability.not_computablePred_prefixComplexityCond_le`, `Computability.not_computablePred_plainComplexityCond_le`: uncomputability of $K$, $C$, their conditional and unary variants, and their threshold predicates.
- `Computability.exists_computable_ge_plainComplexity`, `Computability.exists_computable_ge_prefixComplexity`, `Computability.exists_computable₂_ge_plainComplexityCond`, `Computability.exists_computable₂_ge_prefixComplexityCond`: positive contrast showing existence of computable upper bounds on $C$ and $K$.

**Sources**: [Kolmogorov 1968](https://doi.org/10.1080/00207166808803030), *Three approaches to the quantitative definition of information **; [Chaitin 1987](https://doi.org/10.1017/cbo9780511608858), *Algorithmic Information Theory*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*


### Subadditivity, Logarithmic Upper Bounds, and Randomness-Deficiency Comparison

`PaperLib.Computability.KolmogorovComplexity.UpperBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/UpperBound.lean) · 19 public theorems · 0 definitions · 339 lines

This module establishes the standard subadditivity and logarithmic upper bounds for prefix-free Kolmogorov complexity $K$, together with the truncating-difference bound on $K(n \mathbin{\dot{-}} d)$ and the randomness-deficiency comparison between plain Kolmogorov complexity $C$ and prefix-free Kolmogorov complexity $K$ over binary words `List Bool`:

- Subadditivity of conditional and unconditional prefix-free Kolmogorov complexity under any primitive recursive binary operation `f : List Bool × List Bool → List Bool` (`Computability.prefixComplexityCond_map₂_le`, `Computability.prefixComplexity_map₂_le`), specializing to word concatenation (`Computability.prefixComplexity_append_le`) and self-delimiting pairing (`Computability.prefixComplexity_pairStrings_le`).
- Length-delimited upper bounds comparing $K(x \mid y)$ and $K(x)$ against $|x| + K(|x| \mid y)$ (`Computability.prefixComplexityCond_le_length_add_prefixComplexityNatCond`, `Computability.prefixComplexity_le_length_add_prefixComplexityNat`, `Computability.asymptoticLe_prefixComplexity_length_add_prefixComplexityNat`) and against $C(x \mid y) + K(C(x \mid y) \mid y)$ (`Computability.prefixComplexityCond_le_plainComplexityCond_add`, `Computability.prefixComplexity_le_plainComplexity_add_prefixComplexityNat`, `Computability.asymptoticLe_prefixComplexity_plainComplexity_add_prefixComplexityNat`).
- Binary bit-length and logarithmic upper bounds $K(n) \le 2\,|\mathrm{bits}(n)| + c$, $K(n) \le^+ 2\lfloor \log_2 n \rfloor$, and $K(x) \le^+ |x| + 2\lfloor \log_2 |x| \rfloor$ (`Computability.prefixComplexityNat_le_two_mul_length_bits`, `Computability.prefixComplexityNat_le_two_log`, `Computability.asymptoticLe_prefixComplexityNat_two_log`, `Computability.prefixComplexity_le_length_add_two_log`, `Computability.asymptoticLe_prefixComplexity_length_add_two_log`).
- The truncating-difference estimate $K(n \mathbin{\dot{-}} d) \le K(n) + 2\,|\mathrm{bits}(d)| + c$ (`Computability.prefixComplexityNat_sub_le`) and the natural-number and real-valued comparisons bounding the plain randomness deficiency $|x| - C(x)$ by twice the prefix-free randomness deficiency $2(|x| + K(|x|) - K(x))$ up to an additive constant (`Computability.length_sub_plainComplexity_add_two_mul_prefixComplexity_le`, `Computability.length_sub_plainComplexity_le_two_mul`, `Computability.asymptoticLe_length_sub_plainComplexity`).

**Main declarations**

- `Computability.prefixComplexityCond_map₂_le`, `Computability.prefixComplexity_map₂_le`, `Computability.prefixComplexity_append_le`, `Computability.prefixComplexity_pairStrings_le`: subadditivity of prefix-free Kolmogorov complexity under primitive recursive binary operations, concatenation, and self-delimiting pairing.
- `Computability.prefixComplexityCond_le_length_add_prefixComplexityNatCond`, `Computability.prefixComplexity_le_length_add_prefixComplexityNat`, `Computability.asymptoticLe_prefixComplexity_length_add_prefixComplexityNat`, `Computability.prefixComplexityCond_le_plainComplexityCond_add`, `Computability.prefixComplexity_le_plainComplexity_add_prefixComplexityNat`, `Computability.asymptoticLe_prefixComplexity_plainComplexity_add_prefixComplexityNat`: length-delimited upper bounds via word length and plain Kolmogorov complexity.
- `Computability.prefixComplexityNat_le_two_mul_length_bits`, `Computability.prefixComplexityNat_le_two_log`, `Computability.asymptoticLe_prefixComplexityNat_two_log`, `Computability.prefixComplexity_le_length_add_two_log`, `Computability.asymptoticLe_prefixComplexity_length_add_two_log`: binary bit-length and logarithmic upper bounds on $K(n)$ and $K(x)$.
- `Computability.prefixComplexityNat_sub_le`, `Computability.length_sub_plainComplexity_add_two_mul_prefixComplexity_le`, `Computability.length_sub_plainComplexity_le_two_mul`, `Computability.asymptoticLe_length_sub_plainComplexity`: truncating-difference bound and randomness-deficiency comparison between $C$ and $K$.

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*


### Multi-Alphabet Prefix-Free Machines and Word Complexity

`PaperLib.Computability.KolmogorovComplexity.WordComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/KolmogorovComplexity/WordComplexity.lean) · 42 public theorems · 10 definitions · 937 lines

This module develops prefix-free Turing machines with binary program words in `List Bool` and outputs in an arbitrary countable primitive-recursively codable domain `α` (`[Primcodable α]`, which in Mathlib includes `ℕ`, `Bool`, `Fin m` for all `m : ℕ` via `Primcodable.fin`, products, and word monoids `List α`), together with universal prefix-free Kolmogorov complexity, computable map invariance, word concatenation subadditivity, and the sharp base-$m$ block-coding upper bound over finite alphabets `Fin m` ($m \ge 2$):

- Typed prefix-free machines `PaperLib.Computability.IsTypedPrefixMachine` (`Partrec M` with prefix-free halting domain `{σ | (M σ).Dom}`), with nontrivial positive, non-prefix-free partial recursive, and non-recursive prefix-free separation witnesses over any nontrivial `Primcodable` domain.
- Complete effective enumeration `PaperLib.Computability.evalTypedPrefixMachine` built from `Computability.evalPrefixCode`, and the unary-header universal prefix-free machine `PaperLib.Computability.univTypedPrefixMachine` ($U_\alpha(1^e 0 \sigma) = M_e(\sigma)$, diverging on $1^e$).
- Machine-specific complexity `PaperLib.Computability.typedPrefixComplexityOf` in `ℕ∞` and universal prefix-free complexity `PaperLib.Computability.typedPrefixComplexity` in `ℕ`, with optimal program attainment, Solomonoff–Kolmogorov–Chaitin optimality, partial and total computable map bounds, partial-bijection invariance, $=^+$-equivalence on `List Bool` with `Computability.prefixComplexity`, and subadditivity under `Computable₂` operations and `List` concatenation.
- Base-$m$ numerical word encoding `PaperLib.Computability.wordToBaseNat` on `List (Fin m)` and the sharp block-coding upper bound `PaperLib.Computability.exists_typedPrefixComplexity_list_fin_le` proving $K(w) \le |w| \log_2 m + 4 \log_2(|w| + 2) + c$ for all $m \ge 2$ and $w \in (\mathrm{Fin}\; m)^*$.

**Main declarations**

- `PaperLib.Computability.IsTypedPrefixMachine`, `PaperLib.Computability.evalTypedPrefixMachine`, `PaperLib.Computability.univTypedPrefixMachine`: typed prefix-free partial recursive machines, complete index enumeration, and the unary-prefix universal prefix-free machine.
- `PaperLib.Computability.typedPrefixComplexityOf`, `PaperLib.Computability.typedPrefixComplexity`: machine-specific (`ℕ∞`) and universal (`ℕ`) typed prefix-free Kolmogorov complexities.
- `PaperLib.Computability.typedPrefixComplexity_le_of_isTypedPrefixMachine`, `PaperLib.Computability.typedPrefixComplexity_partMap_le`, `PaperLib.Computability.typedPrefixComplexity_map_le`, `PaperLib.Computability.exists_abs_typedPrefixComplexity_sub_le_of_partrec_inv`, `PaperLib.Computability.exists_abs_typedPrefixComplexity_sub_prefixComplexity_le`, `PaperLib.Computability.typedPrefixComplexity_map₂_le`, `PaperLib.Computability.typedPrefixComplexity_append_le`: machine optimality, functorial bounds, equivalence with binary prefix-free complexity, and concatenation subadditivity.
- `PaperLib.Computability.wordToBaseNat`, `PaperLib.Computability.exists_typedPrefixComplexity_list_fin_le`: base-$m$ word evaluation and finite-alphabet block-coding upper bound over `List (Fin m)` ($m \ge 2$).

**Literature-linked results**

- *theorem, exact match* — Levin-Chaitin invariance theorem for prefix-free Kolmogorov complexity, subadditivity under concatenation and computable maps, asymptotic agreement across encodings, and upper bound K(w) ≤ n log₂ m + O(log n) for words over Fin m. (7 declarations; Li & Vitányi 2019; Downey & Hirschfeldt 2010; Nies 2009)

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*


