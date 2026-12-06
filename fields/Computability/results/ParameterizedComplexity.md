# Parameterized Complexity

Area `PaperLib.Computability.ParameterizedComplexity` of DeepMind's PaperLib: 25 modules, 631 public theorems, 396 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AntimonotoneThreeSAT` | 48 | `WA3NS` (Weighted Antimonotone 3-Normalized Satisfiability) is `W[3]`-Complete |
| `BaseExpTime` | 21 | Base-Exponential Parameterized Time Bounds and Fine-Grained $q$-CSP-$B$ Hardness |
| `Basic` | 38 | Fixed-Parameter Tractability and FPT-Reductions |
| `Classes` | 24 | Parameterized Complexity Classes: `coW[t]`, `para-K`, `XNP`, and `#W[t]` |
| `EncodedTwoCSP` | 18 | Encoded Finite Binary CSP and `W[1]`-Completeness |
| `Gadgets` | 37 | Multicolored Clique, Exact Set Cover, Hypercube Partitions, and Universal Splitters |
| `HittingSet` | 53 | `HittingSet` and `WS[2]` are `W[2]`-Complete |
| `KernelCrownColorCoding/CrownSunflowerKernel` | 10 | Erdős–Rado Sunflower, König–Egerváry, Crown, and Nemhauser–Trotter Kernels |
| `KernelCrownColorCoding/FptKernelization` | 9 | Downey–Fellows–Cygan FPT–Kernelization Equivalence |
| `KernelCrownColorCoding/KernelColorCoding` | 17 | FPT–Kernelization Equivalence, Crown/Sunflower Kernels, and Alon–Yuster–Zwick Color-Coding |
| `KernelizationCrownTreewid/KernelizationTreewidth` | 27 | Parameterized Kernelization, Crown & Nemhauser–Trotter Reductions, and Treewidth DP |
| `KernelizationVertexCover/VertexCoverKernels` | 30 | FPT–Kernelization Equivalence and Classical Vertex-Cover Kernels |
| `LongestCommonSubsequence/Basic` | 14 | The Longest Common Subsequence Problem and Its `NP`-Completeness |
| `LongestCommonSubsequence/DynamicProgramming` | 6 | Exact Multi-String Dynamic Programming and `XP` Membership for `LCS` |
| `LongestCommonSubsequence/PinchedGadget` | 3 | Row-Template and Slot-Pinching Gadget for Longest Common Subsequence |
| `LongestCommonSubsequence/WHardness` | 6 | `W[2]`-Hardness of Longest Common Subsequence Parameterized by Number of Strings |
| `MulticoloredClique` | 23 | The Multicolored Clique Problem and Its `W[1]`-Hardness |
| `MultidimSubsetSum` | 12 | Multidimensional Subset Sum and W[1]-Hardness of Relaxed Subset Sum |
| `ParaSpace` | 19 | Parameterized Nondeterministic Logarithmic Space, $\mathrm{W}[1] \ne \mathrm{FPT}$, |
| `ParamTransform` | 11 | Polynomial Parameter Transformations and Compression Lower Bounds |
| `PromiseFPT` | 23 | Parameterized Promise Problems and FPT-Promise Reductions |
| `RedBlueDomination` | 12 | Red-Blue Dominating Set: Kernelization and Compression Lower Bound |
| `TwoCSP` | 38 | Binary Constraint Satisfaction Problems, List-Decoding Averaging, and Rectangular Relations |
| `WHierarchy` | 95 | The Parameterized Complexity W-Hierarchy |
| `WeftCertificate` | 37 | Bounded-Weft Circuit Certificates and Refutation Duality |

### `WA3NS` (Weighted Antimonotone 3-Normalized Satisfiability) is `W[3]`-Complete

`PaperLib.Computability.ParameterizedComplexity.AntimonotoneThreeSAT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/AntimonotoneThreeSAT.lean) · 48 public theorems · 30 definitions · 1,489 lines

An *antimonotone `3`-normalized* Boolean formula (`WA3NSFormula`) is a conjunction of subformulas in disjunctive normal form (DNF) whose literals are all negative (`¬x_v`). Identifying a truth assignment with the finite set `A ⊆ var(F)` of variables assigned `true`, `A` satisfies `F` when every DNF in `F` contains at least one conjunctive clause disjoint from `A`. The *Weighted Antimonotone `3`-Normalized Satisfiability* problem (`WA3NS`) asks whether `F` admits a satisfying assignment `A ⊆ var(F)` of exact Hamming weight `|A| = k`, parameterized by `k`.

**Main definitions**

- `PaperLib.ParameterizedComplexity.WA3NSFormula`, `WA3NSInstance`, `WA3NS`: antimonotone `3`-normalized formulas and weighted satisfiability.
- `PaperLib.ParameterizedComplexity.AntimonotoneCNFFormula`, `toWA3NSFormula`: antimonotone CNF formulas and their canonical embedding into `WA3NSFormula`.

**Main results**

- `PaperLib.ParameterizedComplexity.WA3NSFormula.Satisfies.anti_mono`: downward closure.
- `PaperLib.ParameterizedComplexity.WA3NS_mem_W`: `WA3NS ∈ W[3]`.
- `PaperLib.ParameterizedComplexity.fptReducible_WCS_WA3NS`: `WCS 3 d ≤_FPT WA3NS` for fixed `d`.
- `PaperLib.ParameterizedComplexity.WA3NS_wHard` & `W_three_eq_FPT_iff`: `W[3]`-completeness.

**Sources**: [Downey & Fellows 1999](https://doi.org/10.1007/978-1-4612-0515-9), *Parameterized Complexity*; [Downey & Fellows 1995](https://doi.org/10.1137/s0097539792228228), *Fixed-Parameter Tractability and Completeness I: Basic Results*


### Base-Exponential Parameterized Time Bounds and Fine-Grained $q$-CSP-$B$ Hardness

`PaperLib.Computability.ParameterizedComplexity.BaseExpTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/BaseExpTime.lean) · 21 public theorems · 16 definitions · 1,045 lines

This module formalizes parameterized running-time bounds of the form $\mathcal{O}^*(b^{\mu(x)}) = \mathcal{O}(\max(1, \max(0, b)^{\mu(x)}) \cdot (|x| + 1)^e)$ on multi-tape Turing machines (`PaperLib.Computability.DecidableInBaseExpTime`), establishes base monotonicity, logarithmic conversion to `Cslib.Complexity.DecidableInExpTime`, finite-intersection closure, and additive-parameter polynomial-time reduction transfers, and proves Lampis's (2020) fine-grained block-grouping reduction from $k$-SAT to $q$-CSP-$B$ under standard Lean axioms.

**Main definitions**

- `PaperLib.Computability.DecidableInBaseExpTime`: decision within time $\mathcal{O}(\max(1, \max(0, b)^{\mu(x)}) \cdot (|x| + 1)^e)$.
- `PaperLib.Computability.finTableSem`: explicit allowed-tuple table semantics over domain `Fin B` for `Cslib.Logic.PL.CSP (List (List ℕ)) ℕ`.
- `PaperLib.Computability.QCSPB`: the $q$-arity constraint satisfaction problem over alphabet size `B` (`Cslib.Logic.PL.CSP.KCSP q (finTableSem B)`).
- `PaperLib.Computability.encTableCSP`: framed binary encoding of explicit-table CSP instances.

**Main results**

- `PaperLib.Computability.decidableInBaseExpTime_iff_of_one_le`, `PaperLib.Computability.decidableInBaseExpTime_iff_decidableInExpTime_logb`: exact agreement with $b^{\mu(x)} \cdot (|x| + 1)^e$ and $2^{(\log_2 b) \mu(x)} \cdot (|x| + 1)^e$ for $b \ge 1$.
- `PaperLib.Computability.DecidableInBaseExpTime.mono`, `PaperLib.Computability.DecidableInBaseExpTime.inter`, `PaperLib.Computability.DecidableInBaseExpTime.iInter_fin`: base monotonicity and closure under finite intersections.
- `PaperLib.Computability.DecidableInBaseExpTime.of_addReduction`, `PaperLib.Computability.DecidableInBaseExpTime.of_linearReduction`: runtime transfer along polynomial-time reductions with additive ($\mu_B(f(x)) \le \mu_A(x) + c$) or linear parameter growth.
- `PaperLib.Computability.exists_ksat_to_qcspb_reduction`: unconditional block-grouping polynomial-time reduction from `KSAT k` to `QCSPB q B` compressing $n$ Boolean variables into $p \cdot (n / t + 1)$ base-$B$ variables whenever $2^t \le B^p$.
- `PaperLib.Computability.SETH.exists_not_decidableInBaseExpTime_qcspb`: under `Cslib.Complexity.SETH`, for every integer $B \ge 2$ and every real $\varepsilon > 0$, there exists $q \ge 2$ such that `QCSPB q B` is not decidable in time $\mathcal{O}^*((B - \varepsilon)^n)$ in the variable count $n = \mathrm{CSP.numVars}$.

**Sources**: [Impagliazzo & Paturi 2001](https://doi.org/10.1006/jcss.2000.1727), *On the Complexity of k-SAT*; [Lampis 2020](https://doi.org/10.1137/19m1280326), *Finer Tight Bounds for Coloring on Clique-Width*; [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*


### Fixed-Parameter Tractability and FPT-Reductions

`PaperLib.Computability.ParameterizedComplexity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/Basic.lean) · 38 public theorems · 20 definitions · 1,102 lines

This module develops instance-dependent time complexity for multi-stack Turing machines (`Turing.FinTM2`), fixed-parameter tractable function computation (`Computability.ComputableInFPTTime`), the parameterized decision complexity class $\mathrm{FPT}$ (`Computability.InFPT`), and fixed-parameter tractable many-one reductions (`Computability.FPTReducible`).

**Main declarations**

- `Turing.TM2ComputableInParamTime`: multi-stack Turing machine computation with an instance-dependent step budget `T : α → ℕ`, together with monotone weakening (`mono`), syntactic output-length bounds (`length_output_le`), coercion from polynomial-time machines (`of_polyTime`), sequential splicing (`comp`), and Cartesian pairing (`prodMk`).
- `Computability.encodeParam`: canonical disjoint-sum encoding of parameterized pairs `α × ℕ` pairing an instance encoding `ea` with the binary encoding `encodeBinaryNat` of the parameter, together with length and injectivity theorems.
- `Computability.ComputableInFPTTime`: fixed-parameter tractable function computation in time $g(\kappa(x)) \cdot (|e_\alpha(x)| + 1)^c$ for computable $g : \mathbb{N} \to \mathbb{N}$ and constant $c : \mathbb{N}$, its polynomial-factor equivalence (`computableInFPTTime_iff_exists_poly`), inclusion from `ComputableInPolyTime`, output-length bounds, and closure under parameter-bounded composition and Cartesian pairing.
- `Computability.InFPT`: parameterized decision class $\mathrm{FPT}$, inclusion $\mathrm{P} \subseteq \mathrm{FPT}$ (`InP.inFPT`), Boolean closure (`empty`, `univ`, `compl`, `union`, `inter`), and downward closure under FPT-reductions (`of_fptReducible`).
- `Computability.FPTReducible`: parameterized many-one FPT-reductions, reflexivity, transitivity, coercion from polynomial-time reductions with computable parameter bounds, and standard `ParamLanguage` conveniences and non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Polynomial-factor equivalence of FPT time, inclusion P subseteq FPT, Boolean closure of FPT, and reflexivity/transitivity/FPT-closure of FPT-reductions. (8 declarations; Flum & Grohe 2006)

**Sources**: [Flum & Grohe 2006](https://doi.org/10.1007/3-540-29953-x), *Parameterized Complexity Theory*; [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*; [Abrahamson, Downey & Fellows 1995](https://doi.org/10.1016/0168-0072(94)00034-z), *Fixed-parameter tractability and completeness IV: On completeness for W[P] and PSPACE analogues*


### Parameterized Complexity Classes: `coW[t]`, `para-K`, `XNP`, and `#W[t]`

`PaperLib.Computability.ParameterizedComplexity.Classes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/Classes.lean) · 24 public theorems · 21 definitions · 694 lines

This module extends the parameterized complexity infrastructure of `Cslib.Complexity` (`FPT`, `XP`, `W`, `WP`, `FPTReducible`, `FPTHard`) with textbook parameterized decision and counting classes:

- **Complementary W-hierarchy** (`coW`, `coWHard`, `coWComplete`) and completeness definitions (`WComplete`, `WPComplete`).
- **Parameterized classical classes** (`Para`, `ParaHard`, `ParaComplete`) following Flum and Grohe (2003), together with the constant-slice hardness criterion.
- **Slicewise polynomial computability and `XNP`** (`ComputableInXPTime`, `XNP`), the nondeterministic counterpart of `XP` (de Haan and Szeider 2017; Flum and Grohe 2006).
- **Parameterized counting complexity** (`SharpWCS`, `SharpWeightedCircuitSAT`, `FPTParsimoniousReducible`, `FPTMetricReducible`, `SharpW`, `SharpWHard`, `SharpWComplete`, `SharpWMetric`, `SharpWMetricHard`, `ParaSharpPHard`, `ParaSharpPComplete`), together with the unconditional polynomial upper bound on `#WCS[t, d]` that rules out FPT parsimonious reductions from exponentially growing counting problems on bounded-parameter slices.

**Main definitions**

- `PaperLib.Complexity.coW`, `PaperLib.Complexity.coWHard`, `PaperLib.Complexity.coWComplete`, `PaperLib.Complexity.WComplete`, `PaperLib.Complexity.WPComplete`.
- `PaperLib.Complexity.Para`, `PaperLib.Complexity.ParaHard`, `PaperLib.Complexity.ParaComplete`.
- `PaperLib.Complexity.ComputableInXPTime`, `PaperLib.Complexity.XNP`.
- `PaperLib.Complexity.SharpWCS`, `PaperLib.Complexity.SharpWeightedCircuitSAT`, `PaperLib.Complexity.FPTParsimoniousReducible`, `PaperLib.Complexity.FPTMetricReducible`, `PaperLib.Complexity.SharpW`, `PaperLib.Complexity.SharpWHard`, `PaperLib.Complexity.SharpWComplete`, `PaperLib.Complexity.SharpWMetric`, `PaperLib.Complexity.SharpWMetricHard`, `PaperLib.Complexity.ParaSharpPHard`, `PaperLib.Complexity.ParaSharpPComplete`.

**Main results**

- `PaperLib.Complexity.FPTReducible.mem_coW`, `PaperLib.Complexity.FPT_subset_coW`, `PaperLib.Complexity.coW_subset_XP`: closure and inclusions for `coW[t]`.
- `PaperLib.Complexity.Para.mem_of_mem`, `PaperLib.Complexity.ParaHard.of_slice_hard`: membership inheritance and Flum–Grohe constant-slice hardness for `para-𝒞`.
- `PaperLib.Complexity.XP_subset_XNP`, `PaperLib.Complexity.NP_subset_XNP`: inclusions into `XNP`.
- `PaperLib.Complexity.sharpWCS_le_pow`, `PaperLib.Complexity.not_mem_sharpW_of_two_pow_le`, `PaperLib.Complexity.not_parsimonious_sharpWeightedCircuitSAT_of_two_pow_le`: polynomial upper bound on `#WCS[t, d]` and unconditional non-reducibility criteria.

**Sources**: [Haan & Szeider 2017](https://doi.org/10.1016/j.jcss.2017.02.002), *Parameterized complexity classes beyond para-NP*; [Flum & Grohe 2004](https://doi.org/10.1137/s0097539703427203), *The Parameterized Complexity of Counting Problems*; [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*; [Flum & Grohe 2006](https://doi.org/10.1007/3-540-29953-x), *Parameterized Complexity Theory*


### Encoded Finite Binary CSP and `W[1]`-Completeness

`PaperLib.Computability.ParameterizedComplexity.EncodedTwoCSP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/EncodedTwoCSP.lean) · 18 public theorems · 15 definitions · 838 lines

Canonical framed unary encoding (`FinTwoCSP`, `encFinTwoCSP`) for heterogeneous finite `2-CSP` instances, together with polynomial-time fpt-reductions to and from `Cslib.Complexity.Clique`, proving `W[1]`-completeness and the collapse equivalence `W_one_eq_FPT_iff_finTwoCSP`.

**Main definitions**

- `PaperLib.Computability.FinTwoCSPConstraint`, `PaperLib.Computability.encFinTwoCSPConstraint`.
- `PaperLib.Computability.FinTwoCSP`, `PaperLib.Computability.encFinTwoCSP`, `PaperLib.Computability.FinTwoCSP.toTwoCSP`, `PaperLib.Computability.FinTwoCSP.SatisfiableSet`.
- `PaperLib.Computability.FinTwoCSP.toClique`, `PaperLib.Computability.FinTwoCSP.ofClique`.

**Main results**

- `PaperLib.Computability.FinTwoCSP.toClique_mem_clique_iff`, `PaperLib.Computability.FinTwoCSP.computableInPolyTime_toClique`, `PaperLib.Computability.FinTwoCSP.fptReducible_finTwoCSP_clique`, `PaperLib.Computability.FinTwoCSP.finTwoCSP_mem_W_one`: membership in `W[1]`.
- `PaperLib.Computability.FinTwoCSP.ofClique_isSatisfiable_iff`, `PaperLib.Computability.FinTwoCSP.computableInPolyTime_ofClique`, `PaperLib.Computability.FinTwoCSP.fptReducible_clique_finTwoCSP`, `PaperLib.Computability.FinTwoCSP.finTwoCSP_wHard`, `PaperLib.Computability.FinTwoCSP.W_one_eq_FPT_iff_finTwoCSP`: `W[1]`-hardness and collapse equivalence.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Encoded Finite Binary CSP and `W[1]`-Completeness. (18 declarations; Cygan, Fomin, Kowalik et al. 2015)

**Sources**: [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*


### Multicolored Clique, Exact Set Cover, Hypercube Partitions, and Universal Splitters

`PaperLib.Computability.ParameterizedComplexity.Gadgets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/Gadgets.lean) · 37 public theorems · 23 definitions · 1,129 lines

Combinatorial carriers, gap promise problems, and explicit derandomization gadgets for parameterized complexity and hardness of approximation:

1. **Multicolored $k$-clique** (`MulticoloredCliqueInstance`): `k`-partite simple graphs with polynomial-time fpt-reductions to and from `FinTwoCSP` (`W[1]`-completeness).
2. **Exact set cover and gap problems** (`SetSystem.IsExactCover`, `GapExactCover`, `GapSetCoverParam`): exact partition covering predicates and `r`-gap promise problems built directly on `Cslib.Complexity.SetSystem`.
3. **$(\kappa, \rho)$-hypercube partition family** (`HypercubeUniverse`, `hypercubeSlice`): exact covering characterization showing that a collection of slices covers `Fin ρ → Fin κ` iff it contains a complete coordinate row.
4. **FKS and Bertrand–FKS universal binary splitters** (`IsUniversalBinarySplitter`, `fksPrimeFamily`, `nextPrimeGt`, `primeLinearHash`): explicit polynomial-time prime-finding and prime-linear disjoint-subset separation (`exists_primeLinear_disjoint_separator`).

**Main definitions**

- `PaperLib.Computability.MulticoloredCliqueInstance`, `PaperLib.Computability.encMulticoloredClique`, `PaperLib.Computability.MulticoloredCliqueInstance.toSimpleGraph`, `PaperLib.Computability.MulticoloredCliqueInstance.HasMulticoloredClique`, `PaperLib.Computability.MulticoloredCliqueInstance.HasCliqueOfCard`.
- `PaperLib.Computability.SetSystem.IsExactCover`, `PaperLib.Computability.SetSystem.HasExactCover`, `PaperLib.Computability.GapExactCover`, `PaperLib.Computability.GapSetCoverParam`.
- `PaperLib.Computability.HypercubeUniverse`, `PaperLib.Computability.hypercubeSlice`.
- `PaperLib.Computability.IsUniversalBinarySplitter`, `PaperLib.Computability.modIndicator`, `PaperLib.Computability.fksPrimeFamily`, `PaperLib.Computability.nextPrimeGt`, `PaperLib.Computability.primeLinearHash`.

**Main results**

- `PaperLib.Computability.MulticoloredCliqueInstance.hasMulticoloredClique_iff_hasCliqueOfCard`, `PaperLib.Computability.MulticoloredCliqueInstance.not_hasCliqueOfCard_iff_cliqueNum_lt`, `PaperLib.Computability.fptReducible_multicoloredClique_finTwoCSP`, `PaperLib.Computability.fptReducible_finTwoCSP_multicoloredClique`, `PaperLib.Computability.multicoloredClique_wHard`: multicolored $k$-clique characterization and `W[1]`-completeness.
- `PaperLib.Computability.biUnion_hypercubeSlice_eq_univ_iff`, `PaperLib.Computability.biUnion_hypercubeSlice_ne_univ_of_card_lt`: exact covering characterization of $(\kappa, \rho)$-hypercube partition slices.
- `PaperLib.Computability.exists_prime_mod_injOn_of_prod_gt`, `PaperLib.Computability.isUniversalBinarySplitter_fksPrimeFamily`: FKS prime-modulus splitter soundness.
- `PaperLib.Computability.prime_nextPrimeGt`, `PaperLib.Computability.lt_nextPrimeGt`, `PaperLib.Computability.nextPrimeGt_le`, `PaperLib.Computability.computableInPolyTime_nextPrimeGt`, `PaperLib.Computability.exists_primeLinearHash_injOn`, `PaperLib.Computability.exists_primeLinear_disjoint_separator`: constructive Bertrand prime finder and prime-linear disjoint-subset separator.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Multicolored Clique, Exact Set Cover, Hypercube Partitions, and Universal Splitters. (37 declarations; Cygan, Fomin, Kowalik et al. 2015; Fredman, Komlós & Szemerédi 1984)

**Sources**: [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*; [Fredman, Komlós & Szemerédi 1984](https://doi.org/10.1145/828.1884), *Storing a Sparse Table with 0 (1) Worst Case Access Time*


### `HittingSet` and `WS[2]` are `W[2]`-Complete

`PaperLib.Computability.ParameterizedComplexity.HittingSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/HittingSet.lean) · 53 public theorems · 31 definitions · 1,496 lines

The parameterized *Hitting Set* problem (`HittingSet`) asks whether a finite hypergraph `(V, E)` admits a hitting set `T ⊆ V` of exact cardinality `|T| = k`, parameterized by `k`. The *Weighted 2-Normalized Satisfiability* problem (`WS2`, equivalently weighted CNF satisfiability) asks whether a conjunctive normal form Boolean formula admits a satisfying assignment of Hamming weight `k`, parameterized by `k`.

**Main definitions**

- `PaperLib.ParameterizedComplexity.FinHypergraph`, `PaperLib.ParameterizedComplexity.HittingSetInstance`, `PaperLib.ParameterizedComplexity.HittingSet`: finite hypergraphs with non-empty vertex sets and the parameterized `k`-hitting-set decision problem.
- `PaperLib.ParameterizedComplexity.WS2Formula`, `PaperLib.ParameterizedComplexity.WS2Instance`, `PaperLib.ParameterizedComplexity.WS2`: CNF (`2`-normalized) Boolean formulas and weighted CNF satisfiability.

**Main results**

- `PaperLib.ParameterizedComplexity.fptReducible_HittingSet_WS2`: `HittingSet ≤_FPT WS2`.
- `PaperLib.ParameterizedComplexity.WS2_mem_W`, `PaperLib.ParameterizedComplexity.HittingSet_mem_W`: `WS2` and `HittingSet` belong to `W[2]`.
- `PaperLib.ParameterizedComplexity.fptReducible_WCS_HittingSet`: `WCS 2 d ≤_FPT HittingSet` for every fixed depth `d`.
- `PaperLib.ParameterizedComplexity.HittingSet_wHard`, `PaperLib.ParameterizedComplexity.WS2_wHard`: `HittingSet` and `WS2` are `W[2]`-hard.
- `PaperLib.ParameterizedComplexity.W_two_eq_FPT_iff`: `W[2] = FPT` if and only if `HittingSet ∈ FPT`.

**Sources**: [Downey & Fellows 1999](https://doi.org/10.1007/978-1-4612-0515-9), *Parameterized Complexity*; [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*


### Erdős–Rado Sunflower, König–Egerváry, Crown, and Nemhauser–Trotter Kernels

`PaperLib.Computability.ParameterizedComplexity.KernelCrownColorCoding.CrownSunflowerKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/KernelCrownColorCoding/CrownSunflowerKernel.lean) · 10 public theorems · 5 definitions · 847 lines

Formalizes classical combinatorial kernelization theorems under standard Lean axioms: (1) the Erdős–Rado sunflower kernel for `d`-Hitting Set; (2) the finite bipartite König–Egerváry theorem proved directly via Hall's marriage theorem; (3) the crown reduction rule and Crown Lemma; and (4) the Nemhauser–Trotter `2k`-vertex cover kernel via the bipartite double cover.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.DHittingSetInstance`, `PaperLib.Computability.SchaeferHolantKernel.HasHittingSet`, `PaperLib.Computability.SchaeferHolantKernel.dHittingSetSunflowerKernel`
- `PaperLib.Computability.SchaeferHolantKernel.IsCrown`, `PaperLib.Computability.SchaeferHolantKernel.NemhauserTrotterDecomp`

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.sunflower_hittingSet_kernel`
- `PaperLib.Computability.SchaeferHolantKernel.bipartite_exists_matching_eq_vertexCover`
- `PaperLib.Computability.SchaeferHolantKernel.IsCrown.vertexCover_reduction`
- `PaperLib.Computability.SchaeferHolantKernel.exists_isCrown_of_indep_lt`
- `PaperLib.Computability.SchaeferHolantKernel.nemhauserTrotter_crownVertexCover_twoK`

**Sources**: [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*; [Nemhauser & Trotter 1975](https://doi.org/10.1007/bf01580444), *Vertex packings: Structural properties and algorithms*; [Erdős & Rado 1960](https://doi.org/10.1112/jlms/s1-35.1.85), *Intersection Theorems for Systems of Sets*


### Downey–Fellows–Cygan FPT–Kernelization Equivalence

`PaperLib.Computability.ParameterizedComplexity.KernelCrownColorCoding.FptKernelization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/KernelCrownColorCoding/FptKernelization.lean) · 9 public theorems · 23 definitions · 935 lines

Formalizes the classical equivalence between fixed-parameter tractability and decidability plus polynomial-time kernelization over finite alphabets, proved constructively under standard Lean axioms via a clocked polynomial-time `FinTM2` simulator (forward direction) and a primitive recursive universal step simulator with unbounded minimization (converse direction).

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.IsFixedParameterTractable`
- `PaperLib.Computability.SchaeferHolantKernel.IsDecidableLanguage`
- `PaperLib.Computability.SchaeferHolantKernel.IsKernelization`

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.existsKernelization_of_inFPT`
- `PaperLib.Computability.SchaeferHolantKernel.inFPT_of_kernelization_of_decidable`
- `PaperLib.Computability.SchaeferHolantKernel.fpt_iff_decidable_existsKernelization`

**Sources**: [Downey & Fellows 2013](https://doi.org/10.1007/978-1-4471-5559-1), *Fundamentals of Parameterized Complexity*; [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*


### FPT–Kernelization Equivalence, Crown/Sunflower Kernels, and Alon–Yuster–Zwick Color-Coding

`PaperLib.Computability.ParameterizedComplexity.KernelCrownColorCoding.KernelColorCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/KernelCrownColorCoding/KernelColorCoding.lean) · 17 public theorems · 4 definitions · 637 lines

Synthesizes the four foundational pillars of parameterized complexity and kernelization under standard Lean axioms:

1. **Downey–Fellows–Cygan FPT–kernelization equivalence** (`FptKernelization`).
2. **Erdős–Rado sunflower `d`-Hitting Set kernel and Nemhauser–Trotter `2k` Vertex Cover crown kernel** (`CrownSunflowerKernel`).
3. **Alon–Yuster–Zwick color-coding for simple `k`-paths**: equivalence between `HasSimpleKPath` and `SimpleGraph.Walk.IsPath`, subset dynamic programming `colorfulPathDP` with `2^k * (#V)^2` transition-check bound, random coloring success probability `k! / k^k ≥ e^{-k}`, and derandomization via `k`-perfect hash families of size at most `e^k * (k * log #V + 1) + 1` (`alonYusterZwick_colorCoding_kPath`).
4. **Unified kernelization and color-coding synthesis**: reducing graph vertex cover to the `2`-Hitting Set sunflower kernel `edgeHittingSet`, extracting crowns from nonempty weight-`0` Nemhauser–Trotter parts, obstructing `k`-vertex covers via `(2k + 2)`-paths, and combining all four pillars in `parameterized_kernel_crown_colorCoding_synthesis`.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.HasSimpleKPath`, `PaperLib.Computability.SchaeferHolantKernel.HasColorfulPath`, `PaperLib.Computability.SchaeferHolantKernel.colorfulPathDP`, `PaperLib.Computability.SchaeferHolantKernel.edgeHittingSet`

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.colorfulPathDP_eq_true_iff`, `PaperLib.Computability.SchaeferHolantKernel.colorCoding_random_success_prob`, `PaperLib.Computability.SchaeferHolantKernel.alonYusterZwick_colorCoding_kPath`, `PaperLib.Computability.SchaeferHolantKernel.parameterized_kernel_crown_colorCoding_synthesis`

**Sources**: [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*; [Alon, Yuster & Zwick 1995](https://doi.org/10.1145/210332.210337), *Color-coding*


### Parameterized Kernelization, Crown & Nemhauser–Trotter Reductions, and Treewidth DP

`PaperLib.Computability.ParameterizedComplexity.KernelizationCrownTreewid.KernelizationTreewidth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/KernelizationCrownTreewid/KernelizationTreewidth.lean) · 27 public theorems · 10 definitions · 1,330 lines

Formalizes under standard Lean axioms: (1) `FPT ↔ Decidable + Kernel` (`Computability.isFPT_iff_decidableWithComputableKernel`); (2) finite bipartite König–Egerváry (`SimpleGraph.exists_bipartite_konigEgervary`), the Crown Lemma (`SimpleGraph.exists_isCrownDecomposition_of_card_neighbor_lt`), and the unified Buss `k^2 + k` and Nemhauser–Trotter `2k` vertex-cover kernelization bundle (`Computability.vertexCover_bussKernel_nemhauserTrotter2k`, `Computability.vertexCover_crownReduction_fpt_witness`); and (3) treewidth edge bounds, `k`-trees, and exact `WithBot ℕ` independent-set DP on nice tree decompositions (`SimpleGraph.niceTreeDecomposition_kTree_edgeUpperBound`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsTM2Decidable`, `IsTM2Decidable.computablePred`, `HasComputableKernel`, `inFPT_imp_isTM2Decidable_and_hasComputableKernel`, `isTM2Decidable_and_hasComputableKernel_imp_inFPT`, `isFPT_iff_decidableWithComputableKernel`, `vertexCover_bussKernel_nemhauserTrotter2k`, `exists_bipartite_konigEgervary`, `exists_isCrownDecomposition_of_card_neighbor_lt`, `card_edgeFinset_le_of_hasTreewidthLe`, `card_edgeFinset_le_treewidth_bound`, `isChordal_and_cliqueNum_of_isKTree`, `treewidth_eq_of_isKTree`, `joinIndepVal`, `niceTreeIndepDP`, `niceTreeIndepDP_base`, `niceTreeIndepDP_introduce`, `niceTreeIndepDP_forget`, `niceTreeIndepDP_join`, `niceTreeIndepDP_root_eq_indepNum`, `niceTreeDecomposition_kTree_edgeUpperBound`, `vertexCover_crownReduction_fpt_witness`

**Literature-linked results**

- *theorem, exact match* — Equivalence of fixed-parameter tractability with decidability plus existence of a computable kernel. (3 declarations; Cygan, Fomin, Kowalik et al. 2015)
- *theorem, exact match* — Finite bipartite Konig-Egervary duality between maximum matching and minimum vertex cover. (1 declaration; Diestel 2025)
- *theorem, exact match* — The Crown Lemma and crown-reduction FPT witness for Vertex Cover. (2 declarations; Cygan, Fomin, Kowalik et al. 2015)
- *theorem, close match* — Unified Buss k^2 + k and Nemhauser-Trotter 2k vertex-cover kernelization theorem. (1 declaration; Nemhauser & Trotter 1975)
- *theorem, exact match* — Edge-count upper bounds for graphs of bounded treewidth, chordality and clique number of k-trees, and exact treewidth of k-trees. (4 declarations; Bodlaender 1998)
- *theorem, exact match* — Correctness of exact maximum-independent-set dynamic programming on nice tree decompositions. (2 declarations; Cygan, Fomin, Kowalik et al. 2015)

**Sources**: [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*; [Flum & Grohe 2006](https://doi.org/10.1007/3-540-29953-x), *Parameterized Complexity Theory*; [Nemhauser & Trotter 1975](https://doi.org/10.1007/bf01580444), *Vertex packings: Structural properties and algorithms*; [Bodlaender 1998](https://doi.org/10.1016/s0304-3975(97)00228-4), *A partial k-arboretum of graphs with bounded treewidth*; [Robertson & Seymour 1986](https://doi.org/10.1016/0196-6774(86)90023-4), *Graph minors. II. Algorithmic aspects of tree-width*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### FPT–Kernelization Equivalence and Classical Vertex-Cover Kernels

`PaperLib.Computability.ParameterizedComplexity.KernelizationVertexCover.VertexCoverKernels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/KernelizationVertexCover/VertexCoverKernels.lean) · 30 public theorems · 16 definitions · 1,490 lines

Formalizes four pillars of parameterized complexity under standard Lean axioms (1-to-1 with `VertexCoverKernels.tex`): (1) Downey–Fellows FPT–Kernelization equivalence; (2) Buss's `k² + k` high-degree vertex-cover kernel; (3) Abu-Khzam–Fellows crown decomposition and `3k` kernel; (4) Nemhauser–Trotter half-integrality, persistence, and `2k` kernel; and (5) non-vacuity and sharpness witnesses.

**Main declarations**

- `IsFixedParameterTractable`, `IsDecidableParam`, `HasKernelization`, `fpt_iff_decidable_hasKernelization`
- `mem_of_isVertexCover_of_lt_degree`, `bussHighDegreeSet`, `bussReducedVerts`, `buss_vertexCover_reduction`, `buss_vertexCover_kernel`
- `IsCrownDecomposition`, `crown_vertexCover_reduction`, `crown_vertexCoverNum_eq`, `crownDecomposition_lemma`, `crown_vertexCover_3k_kernel`
- `IsFractionalVertexCover`, `nemhauserTrotter_halfIntegral_lpOpt`, `nemhauserTrotter_persistence`, `nemhauserTrotter_halfIntegral_vertexCoverKernel`

**Literature-linked results**

- *theorem, exact match* — Downey-Fellows equivalence between fixed-parameter tractability and decidability with a kernelization. (1 declaration; Cygan, Fomin, Kowalik et al. 2015)
- *theorem, exact match* — Buss high-degree vertex-cover reduction rule and k^2 + k kernelization. (3 declarations; Cygan, Fomin, Kowalik et al. 2015)
- *theorem, exact match* — Crown reduction soundness, Crown Decomposition Lemma, and 3k vertex-cover kernel. (4 declarations; Cygan, Fomin, Kowalik et al. 2015)
- *theorem, exact match* — Nemhauser-Trotter half-integrality of the fractional vertex cover LP, persistence into an optimal integral vertex cover, and 2k kernelization. (3 declarations; Nemhauser & Trotter 1975)

**Sources**: [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*; [Nemhauser & Trotter 1975](https://doi.org/10.1007/bf01580444), *Vertex packings: Structural properties and algorithms*; [Chlebík & Chlebíková 2007](https://doi.org/10.1016/j.dam.2007.03.026), *Crown reductions for the Minimum Weighted Vertex Cover problem*; [Flum & Grohe 2006](https://doi.org/10.1007/3-540-29953-x), *Parameterized Complexity Theory*


### The Longest Common Subsequence Problem and Its `NP`-Completeness

`PaperLib.Computability.ParameterizedComplexity.LongestCommonSubsequence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/LongestCommonSubsequence/Basic.lean) · 14 public theorems · 11 definitions · 653 lines

An instance of the *Longest Common Subsequence* (`LCS`) decision problem consists of a finite list of strings `T₁, …, T_r` over `ℕ` together with a target length `ℓ`, asking whether there exists a string `s` of length at least `ℓ` that is a subsequence (`List.Sublist`) of every `T_i` (Maier 1978; Bodlaender, Downey, Fellows, and Wareham 1995). Under standard Lean axioms, we formalize `LCSInstance` and `LongestCommonSubsequence`, give a linear-scan subsequence test `isSubseqBool`, and prove `NP`-membership and `NP`-completeness via a polynomial-time reduction from `Cslib.Complexity.IndependentSet`.

**Main definitions**

- `PaperLib.Complexity.LCSInstance`: an instance `(strings, targetLen)` of Longest Common Subsequence.
- `PaperLib.Complexity.encLCSInstance`: canonical binary encoding of `LCSInstance`.
- `PaperLib.Complexity.LongestCommonSubsequence`: the language of satisfiable `LCS` instances.
- `PaperLib.Complexity.subseqMatchedPrefix`, `PaperLib.Complexity.isSubseqBool`: greedy left-to-right Boolean test for `List.Sublist`.
- `PaperLib.Complexity.indepSetToLCS`: polynomial-time reduction from `IndependentSet` to `LongestCommonSubsequence`.

**Main results**

- `PaperLib.Complexity.isSubseqBool_eq_true_iff`: `isSubseqBool s t = true ↔ s <+ t`.
- `PaperLib.Complexity.LongestCommonSubsequence_mem_NP`: `LongestCommonSubsequence ∈ NP`.
- `PaperLib.Complexity.polyTimeReducible_IndependentSet_LCS`: `IndependentSet` reduces in polynomial time to `LongestCommonSubsequence`.
- `PaperLib.Complexity.LongestCommonSubsequence_npHard`, `PaperLib.Complexity.LongestCommonSubsequence_npComplete`: `LongestCommonSubsequence` is `NP`-complete (Maier 1978).

**Sources**: [Downey & Fellows 2013](https://doi.org/10.1007/978-1-4471-5559-1), *Fundamentals of Parameterized Complexity*; [Maier 1978](https://doi.org/10.1145/322063.322075), *The complexity of some problems on subsequences and supersequences*


### Exact Multi-String Dynamic Programming and `XP` Membership for `LCS`

`PaperLib.Computability.ParameterizedComplexity.LongestCommonSubsequence.DynamicProgramming` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/LongestCommonSubsequence/DynamicProgramming.lean) · 6 public theorems · 9 definitions · 1,279 lines

Given `r` strings `T₁, …, T_r` over `ℕ` of maximum length `< B` (`B = max_i |T_i| + 1`), dynamic programming over the `B ^ r` prefix-length tuples `(p₁, …, p_r) ∈ {0, …, B - 1}^r` computes a maximum-length common subsequence of `T₁, …, T_r` in time `O^*(B ^ r)`. Under standard Lean axioms, we formalize mixed-radix prefix-tuple encoding and decoding, the exact dynamic programming solver `longestCommonSubseqFuel` parameterized by a unary state-count budget `N`, its soundness and optimality whenever `N ≥ B ^ r`, its polynomial-time computability in `(strings, unary N)`, and slicewise polynomial-time (`XP`) membership of `LongestCommonSubsequence` parameterized by the number of strings `r = strings.length`.

**Main definitions**

- `PaperLib.Complexity.lcsRadixBase`: mixed-radix base `max_{t ∈ strings} |t| + 1`.
- `PaperLib.Complexity.decodeRadixTuple`, `PaperLib.Complexity.encodeRadixTuple`, `PaperLib.Complexity.encodeRadixTupleCap`: mixed-radix tuple unpacking and packing.
- `PaperLib.Complexity.lcsDPStepEntry`, `PaperLib.Complexity.lcsDPStep`, `PaperLib.Complexity.lcsDPTable`, `PaperLib.Complexity.longestCommonSubseqFuel`: exact multi-string `LCS` dynamic program.

**Main results**

- `PaperLib.Complexity.longestCommonSubseqFuel_sublist`: soundness of `longestCommonSubseqFuel`.
- `PaperLib.Complexity.length_le_longestCommonSubseqFuel`: length-maximality of `longestCommonSubseqFuel`.
- `PaperLib.Complexity.computableInPolyTime_longestCommonSubseqFuel`: polynomial-time computability given `(strings, unary N)`.
- `PaperLib.Complexity.LongestCommonSubsequence_mem_XP`: `LongestCommonSubsequence ∈ XP` for parameter `strings.length`.

**Sources**: [Downey & Fellows 2013](https://doi.org/10.1007/978-1-4471-5559-1), *Fundamentals of Parameterized Complexity*; [Maier 1978](https://doi.org/10.1145/322063.322075), *The complexity of some problems on subsequences and supersequences*


### Row-Template and Slot-Pinching Gadget for Longest Common Subsequence

`PaperLib.Computability.ParameterizedComplexity.LongestCommonSubsequence.PinchedGadget` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/LongestCommonSubsequence/PinchedGadget.lean) · 3 public theorems · 4 definitions · 728 lines

Bodlaender, Downey, Fellows, and Wareham (1995) construct reductions into `LongestCommonSubsequence` parameterized by the number of input strings by combining forward/reverse row-template strings with forward/reverse slot-pinching strings. Under standard Lean axioms, we formalize a self-contained, reusable `2 * M + 2`-string `LCS` gadget `pinchedLCS` over `2 * M + R` rows:

- `2` global template strings (`aFwd`, `aRev`) force any common subsequence of length `2 * M + R` to select exactly one symbol `Nat.pair row (ch row)` from each row `0 ≤ row < 2 * M + R`.
- `2 * M` slot strings (`m < M`, forward and reverse over candidate choices `u < slotCount m`) pinch header row `m` and footer row `M + R + m` to the same choice `u_m` and enforce compatibility `compat m u_m row (ch row) = true` on every intermediate row `m < row < M + R` (covering both later slots `m < m' < M` and all `R` body rows `M ≤ row < M + R`).

**Main definitions**

- `PaperLib.Complexity.pinchedRowCount`: option count in row `row < 2 * M + R`.
- `PaperLib.Complexity.pinchedAllowed`: Boolean filter of values permitted in row `row` inside candidate block `(m, u)`.
- `PaperLib.Complexity.pinchedBlock`: candidate block `D(m, u)` across all `2 * M + R` rows.
- `PaperLib.Complexity.pinchedLCS`: `LCSInstance` with `2 * M + 2` strings and target length `2 * M + R`.

**Main results**

- `PaperLib.Complexity.pinchedLCS_strings_length`: `(pinchedLCS ...).strings.length = 2 * M + 2`.
- `PaperLib.Complexity.pinchedLCS_mem_iff`: exact equivalence between common subsequences of length at least `2 * M + R` and slot/body choice functions satisfying all pairwise slot and slot-to-body compatibility constraints.
- `PaperLib.Complexity.computableInPolyTime_pinchedLCS`: polynomial-time computability of `pinchedLCS` from unary row/option bounds and a polynomial-time compatibility predicate.

**Sources**: [Downey & Fellows 2013](https://doi.org/10.1007/978-1-4471-5559-1), *Fundamentals of Parameterized Complexity*


### `W[2]`-Hardness of Longest Common Subsequence Parameterized by Number of Strings

`PaperLib.Computability.ParameterizedComplexity.LongestCommonSubsequence.WHardness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/LongestCommonSubsequence/WHardness.lean) · 6 public theorems · 10 definitions · 1,293 lines

Bodlaender, Downey, Fellows, and Wareham (1995) proved that `LongestCommonSubsequence` parameterized by the number of input strings `r = strings.length` is `W[2]`-hard (and hard for all `W[t]`). Under standard Lean axioms, we formalize an fpt-reduction `wcsTwoToLCS` from bounded-depth weft-`2` weighted circuit satisfiability `Cslib.Complexity.WCS 2 d` to `LongestCommonSubsequence` using `PaperLib.Complexity.pinchedLCS`, producing at most `2 * (k + 1) ^ 2 ^ (d + 1) + 4` strings and establishing `WHard 2 encLCSInstance (fun x ↦ x.strings.length) LongestCommonSubsequence`.

**Main definitions**

- `PaperLib.Complexity.topClaimsValid`, `PaperLib.Complexity.subClaimsValid`, `PaperLib.Complexity.topCerts`, `PaperLib.Complexity.subCerts`, `PaperLib.Complexity.bracketsFor`: candidate weft-2 top certificates, weft-1 check sub-certificates, and index-projected gap brackets.
- `PaperLib.Complexity.wcsTwoCore`, `PaperLib.Complexity.wcsTwoToLCS`: fpt-reduction from `WCS 2 d` to `LongestCommonSubsequence`.

**Main results**

- `PaperLib.Complexity.wcsTwoToLCS_strings_length_le`: parameter bound `(wcsTwoToLCS d x).strings.length ≤ 2 * (x.weight + 1) ^ 2 ^ (d + 1) + 4`.
- `PaperLib.Complexity.wcsTwoToLCS_mem_iff`: correctness of `wcsTwoToLCS`.
- `PaperLib.Complexity.computableInPolyTime_wcsTwoToLCS`: polynomial-time computability of `wcsTwoToLCS d` for each fixed depth `d`.
- `PaperLib.Complexity.fptReducible_WCS_two_LCS`: `WCS 2 d` fpt-reduces to `LongestCommonSubsequence` parameterized by `strings.length`.
- `PaperLib.Complexity.LongestCommonSubsequence_wTwoHard`: `LongestCommonSubsequence` is `W[2]`-hard for parameter `strings.length` (Bodlaender, Downey, Fellows, and Wareham 1995).

**Sources**: [Downey & Fellows 2013](https://doi.org/10.1007/978-1-4471-5559-1), *Fundamentals of Parameterized Complexity*


### The Multicolored Clique Problem and Its `W[1]`-Hardness

`PaperLib.Computability.ParameterizedComplexity.MulticoloredClique` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/MulticoloredClique.lean) · 23 public theorems · 12 definitions · 778 lines

In parameterized complexity theory, an instance of the *Multicolored Clique* problem consists of a finite simple graph `G` together with a partition of its vertex set into `κ` pairwise disjoint independent color classes `V₀, …, V_{κ - 1}`, asking whether `G` contains a clique of size `κ` (equivalently, a clique selecting exactly one vertex from each color class). We formalize `MulticoloredClique` over `Cslib.Complexity.Graph` under standard Lean axioms, prove the exact transversal characterization of multicolored cliques, establish `NP`-membership and `NP`-completeness, and prove `W[1]`-hardness with respect to the number of color classes `κ` via a polynomial-time parameterized reduction from `Cslib.Complexity.Clique`.

**Main definitions**

- `PaperLib.Complexity.MulticoloredCliqueInstance`: a graph paired with a list of vertex color classes.
- `PaperLib.Complexity.encMulticoloredCliqueInstance`: canonical binary encoding of multicolored clique instances.
- `PaperLib.Complexity.MulticoloredCliqueInstance.IsKPartite`: predicate stating that the color classes partition the vertex set into pairwise disjoint independent sets.
- `PaperLib.Complexity.MulticoloredClique`: the set of satisfiable `k`-partite multicolored clique instances.
- `PaperLib.Complexity.cliqueToMulticoloredClique`: polynomial-time parameterized reduction from `Clique` to `MulticoloredClique`.

**Main results**

- `PaperLib.Complexity.mem_MulticoloredClique_iff_exists_choice`: a `k`-partite instance belongs to `MulticoloredClique` if and only if there exists a transversal selecting one vertex from each color class whose vertices are pairwise adjacent.
- `PaperLib.Complexity.MulticoloredClique_mem_NP`: `MulticoloredClique` belongs to `NP`.
- `PaperLib.Complexity.fptReducible_Clique_MulticoloredClique`: `Clique` is FPT-reducible to `MulticoloredClique` with parameter equal to the number of color classes.
- `PaperLib.Complexity.MulticoloredClique_wHard`: `MulticoloredClique` is `W[1]`-hard for the number of color classes.
- `PaperLib.Complexity.MulticoloredClique_npComplete`: `MulticoloredClique` is `NP`-complete.

**Sources**: [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*; [Fellows, Hermelin, Rosamond & Vialette 2008](https://doi.org/10.1016/j.tcs.2008.09.065), *On the parameterized complexity of multiple-interval graph problems*


### Multidimensional Subset Sum and W[1]-Hardness of Relaxed Subset Sum

`PaperLib.Computability.ParameterizedComplexity.MultidimSubsetSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/MultidimSubsetSum.lean) · 12 public theorems · 24 definitions · 1,453 lines

Textbook definitions and parameterized hardness of Multidimensional Subset Sum (`MSS`) and Multidimensional Relaxed Subset Sum (`MRSS`) under standard Lean axioms, proving Ganian, Klute, and Ordyniak's (2020) theorem that `MRSS` parameterized by the combined parameter `k + k'` (dimension plus subset-size budget) is `W[1]`-hard even when all input integers are encoded in unary.

**Main definitions**

- `PaperLib.Computability.MSSInstance`, `PaperLib.Computability.encUnaryMSS`, `PaperLib.Computability.encMSS`, `PaperLib.Computability.MSS`: Multidimensional Subset Sum with unary and binary encodings.
- `PaperLib.Computability.MRSSInstance`, `PaperLib.Computability.encUnaryMRSS`, `PaperLib.Computability.encMRSS`, `PaperLib.Computability.MRSS`: Multidimensional Relaxed Subset Sum with unary and binary encodings.
- `PaperLib.Computability.cliqueToMRSS`: the polynomial-time FPT reduction from `Clique` to unary `MRSS`.

**Main results**

- `PaperLib.Computability.cliqueToMRSS_mem_iff`: exact correctness of `cliqueToMRSS`.
- `PaperLib.Computability.computableInPolyTime_cliqueToMRSS`: `cliqueToMRSS` runs in polynomial time into `encUnaryMRSS`.
- `PaperLib.Computability.fptReducible_clique_unaryMRSS`, `PaperLib.Computability.unaryMRSS_wHard`, `PaperLib.Computability.mrss_wHard`: `MRSS` parameterized by `dim + budget` is `W[1]`-hard under both unary and binary integer encodings.

**Sources**: [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*; [Ganian, Klute & Ordyniak 2020](https://doi.org/10.1007/s00453-020-00758-8), *On Structural Parameterizations of the Bounded-Degree Vertex Deletion Problem*


### Parameterized Nondeterministic Logarithmic Space, $\mathrm{W}[1] \ne \mathrm{FPT}$,

`PaperLib.Computability.ParameterizedComplexity.ParaSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/ParaSpace.lean) · 19 public theorems · 9 definitions · 1,258 lines

**Main declarations**

- `Computability.InParaNL`, `Computability.inParaNL_def`, `Computability.inParaNL_iff`, `Computability.InParaNL.mono`, `Computability.InParaNL.empty`, `Computability.InParaNL.univ`, `Computability.InParaNL.of_inNL_fst`, `Computability.InParaNL.of_fptSlice`: parameterized $\mathrm{NL}$ and its structural properties.
- `Computability.W1NeFPT`, `Computability.w1NeFPT_def`, `Computability.w1NeFPT_iff`, `Computability.w1NeFPT_iff_not_inFPT_wcsLanguage`: the $\mathrm{W}[1] \ne \mathrm{FPT}$ hypothesis and its $\mathrm{WCS}[1, d]$ characterisation.
- `Computability.IsRecursivelyEnumerable`, `Computability.isRecursivelyEnumerable_def`, `Computability.isRecursivelyEnumerable_iff`, `Computability.IsRecursivelyEnumerable.of_computablePred`, `Computability.isRecursivelyEnumerable_empty`, `Computability.isRecursivelyEnumerable_univ`: recursively enumerable sets over `[Primcodable α]`.
- `Computability.inParaNL_empty_witness`, `Computability.inParaNL_univ_witness`, `Computability.isRecursivelyEnumerable_evenNat_witness`, `Computability.exists_isRecursivelyEnumerable_and_not`: positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Monotonicity and classical-NL / FPT-slice embeddings into para-NL, and equivalence of W[1] != FPT with non-FPT membership of bounded-weft WCS[1, d]. (4 declarations; Flum & Grohe 2006)
- *theorem, exact match* — Every computable predicate defines a recursively enumerable set. (1 declaration; Soare 1987)

**Sources**: [Flum & Grohe 2006](https://doi.org/10.1007/3-540-29953-x), *Parameterized Complexity Theory*; [Flum & Grohe 2001](https://doi.org/10.1137/s0097539799360768), *Fixed-Parameter Tractability, Definability, and Model-Checking*; [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*


### Polynomial Parameter Transformations and Compression Lower Bounds

`PaperLib.Computability.ParameterizedComplexity.ParamTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/ParamTransform.lean) · 11 public theorems · 2 definitions · 225 lines

Textbook theory of polynomial parameter transformations (PPTs) between parameterized decision problems under standard Lean axioms, following Bodlaender, Thomassé, and Yeo (2011) and Fomin, Lokshtanov, Saurabh, and Zehavi (2019, Chapter 15).

**Main definitions**

- `PaperLib.Computability.IsPolyParamTransform`: a polynomial-time reduction `f` from `(A, κA)` to `(B, κB)` satisfying `κB (f a) ≤ g (κA a)`.
- `PaperLib.Computability.PolyParamTransformable`: existence of a polynomial parameter transformation with `PolynomiallyBounded g`.

**Main results**

- `PaperLib.Computability.PolyParamTransformable.refl`, `PaperLib.Computability.PolyParamTransformable.trans`: reflexivity and transitivity.
- `PaperLib.Computability.PolyParamTransformable.fptReducible`: every PPT is an FPT reduction.
- `PaperLib.Computability.PolyParamTransformable.hasPolyCompression`: pulling back a polynomial compression along a PPT.
- `PaperLib.Computability.PolyParamTransformable.not_hasPolyCompression`, `PaperLib.Computability.PolyParamTransformable.not_hasPolyKernel`: transferring compression and kernelization lower bounds along a PPT.
- `PaperLib.Computability.PolyParamTransformable.orCrossComposes`: composing an OR-cross-composition with a PPT.

**Sources**: [Bodlaender, Thomassé & Yeo 2011](https://doi.org/10.1016/j.tcs.2011.04.039), *Kernel bounds for disjoint cycles and disjoint paths*; [Fomin, Lokshtanov, Saurabh & Zehavi 2018](https://doi.org/10.1017/9781107415157), *Kernelization: Theory of Parameterized Preprocessing*


### Parameterized Promise Problems and FPT-Promise Reductions

`PaperLib.Computability.ParameterizedComplexity.PromiseFPT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/PromiseFPT.lean) · 23 public theorems · 4 definitions · 298 lines

This module lifts the fixed-parameter tractability classes and reductions of `CslibFrontier.Computability.Complexity.Parameterized` to promise problems via `Cslib.Complexity.promiseClass`.

**Main definitions**

- `PaperLib.Computability.PromiseFPT`: the lift `promiseClass (FPT enc κ)` of `FPT` to promise problems.
- `PaperLib.Computability.FPTPromiseReducible`: parameterized fpt-time reductions between promise problems mapping yes-instances to yes-instances and no-instances to no-instances while bounding the output parameter by a function of the input parameter.
- `PaperLib.Computability.FPTPromiseHard`: hardness of a parameterized promise problem for a parameterized decision class under `FPTPromiseReducible`.
- `PaperLib.Computability.W1PromiseHard`: `W[1]`-hardness of a parameterized promise problem.

**Main results**

- `PaperLib.Computability.computableInFPTTime_of_computableInPolyTime_pad`: any polynomial-time function on padded pairs `(a, 2 ^ ν a)` with `ν a ≤ h (κ a)` is computable in fpt time.
- `PaperLib.Computability.mem_promiseFPT_iff`: Goldreich-style characterization of `PromiseFPT` by fpt-time functions solving the promise problem.
- `PaperLib.Computability.FPTPromiseReducible.refl`, `.trans`, `.of_subset`, `.of_computableInPolyTime`, `.of_computableInPolyTime_pad`, `.mem_promiseFPT`: closure and composition properties of fpt-promise reductions.
- `PaperLib.Computability.FPTPromiseHard.subset_FPT`, `.not_mem_promiseFPT`: hardness transfer and separation consequences.
- `PaperLib.Computability.w1PromiseHard_of_fptPromiseReducible_clique`, `PaperLib.Computability.W1PromiseHard.not_mem_promiseFPT_of_W_one_ne_FPT`: `W[1]`-hardness via `Clique` and separation under `W[1] ≠ FPT`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Parameterized Promise Problems and FPT-Promise Reductions. (23 declarations; Cygan, Fomin, Kowalik et al. 2015; Goldreich 2006)

**Sources**: [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*; [Goldreich 2006](https://doi.org/10.1007/11685654_12), *On promise problems: a survey*


### Red-Blue Dominating Set: Kernelization and Compression Lower Bound

`PaperLib.Computability.ParameterizedComplexity.RedBlueDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/RedBlueDomination.lean) · 12 public theorems · 22 definitions · 1,170 lines

Textbook definition and compression lower bound for **Red-Blue Dominating Set** (`RBDS`) parameterized by the number of terminals `|T|`, under standard Lean axioms, following Dom, Lokshtanov, and Saurabh (2014) and Fomin, Lokshtanov, Saurabh, and Zehavi (2019, Theorem 15.18).

**Main definitions**

- `PaperLib.Computability.RBDSInstance`, `PaperLib.Computability.encRBDS`, `PaperLib.Computability.RBDS`: Red-Blue Dominating Set instances, encoding, and decision language.
- `PaperLib.Computability.RBDSInstance.terminalCard`: the terminal-count parameter `|T|`.
- `PaperLib.Computability.threeExactCoverToRBDS`: the OR-cross-composition from `ThreeExactCover` into `RBDS`.

**Main results**

- `PaperLib.Computability.orCrossComposes_threeExactCover_rbds`: `ThreeExactCover` OR-cross-composes into `(RBDS, terminalCard)`.
- `PaperLib.Computability.not_hasPolyCompression_rbds`, `PaperLib.Computability.not_hasPolyKernel_rbds`, `PaperLib.Computability.coNP_subset_NPPoly_of_hasPolyCompression_rbds`, `PaperLib.Computability.not_hasPolyCompression_rbds_of_PH_ne_SigmaP_three`: `RBDS` parameterized by `|T|` admits no polynomial compression or polynomial kernel unless `coNP ⊆ NP/poly` (and `PH = Σ₃^p`).

**Sources**: [Fomin, Lokshtanov, Saurabh & Zehavi 2018](https://doi.org/10.1017/9781107415157), *Kernelization: Theory of Parameterized Preprocessing*; [Bodlaender, Jansen & Kratsch 2014](https://doi.org/10.1137/120880240), *Kernelization Lower Bounds by Cross-Composition*; [Dom, Lokshtanov & Saurabh 2014](https://doi.org/10.1145/2650261), *Kernelization Lower Bounds Through Colors and IDs*


### Binary Constraint Satisfaction Problems, List-Decoding Averaging, and Rectangular Relations

`PaperLib.Computability.ParameterizedComplexity.TwoCSP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/TwoCSP.lean) · 38 public theorems · 31 definitions · 952 lines

Combinatorial foundations for heterogeneous binary constraint satisfaction problems (`2-CSP`):

1. **Abstract heterogeneous `2-CSP`** (`BinaryConstraint`, `TwoCSP`): total and partial assignments, induced sub-instances (`TwoCSP.SatisfiesOn`, `TwoCSP.HasSatisfiableSubsetOfCard`), worst-case and average $r$-list satisfiability (`TwoCSP.IsListSatisfiable`, `TwoCSP.IsAvgListSatisfiable`), and the $1/r^2$ list-decoding averaging theorem (`TwoCSP.exists_assignment_numSatisfied_ge_of_isListSatisfiable`).
2. **Rectangular binary relations** (`IsRectangularRel`): equivalence between equality-test factorization $\pi(a) = \sigma(b)$ and $2 \times 2$ combinatorial grid closure (`isRectangularRel_iff_forall_mem`), canonical active-rectangle decomposition (`activeRectangles`), diagonal cardinality lower bound (`card_le_of_diagRel_factor`), and computable minimum-element factorization (`listRectRowRep`, `listRectColRep`).

**Main definitions**

- `PaperLib.Computability.BinaryConstraint`, `PaperLib.Computability.TwoCSP`, `PaperLib.Computability.PartialAssignment`, `PaperLib.Computability.MultiAssignment`.
- `PaperLib.Computability.TwoCSP.Satisfies`, `PaperLib.Computability.TwoCSP.IsSatisfiable`, `PaperLib.Computability.TwoCSP.SatisfiesOn`, `PaperLib.Computability.TwoCSP.HasSatisfiableSubsetOfCard`.
- `PaperLib.Computability.TwoCSP.IsListSatisfiable`, `PaperLib.Computability.TwoCSP.IsAvgListSatisfiable`.
- `PaperLib.Computability.IsRectangularRel`, `PaperLib.Computability.activeRectangles`, `PaperLib.Computability.diagRel`, `PaperLib.Computability.listRectRowRep`, `PaperLib.Computability.listRectColRep`.

**Main results**

- `PaperLib.Computability.TwoCSP.exists_assignment_numSatisfied_ge_of_isListSatisfiable`, `PaperLib.Computability.TwoCSP.exists_assignment_numViolated_div_le_of_isListSatisfiable`: the $1/r^2$ list-decoding averaging theorem.
- `PaperLib.Computability.isRectangularRel_iff_forall_mem`: equivalence between factorization and $2 \times 2$ grid closure.
- `PaperLib.Computability.card_activeRectangles_le_min`, `PaperLib.Computability.card_le_of_diagRel_factor`, `PaperLib.Computability.listRectRowRep_eq_listRectColRep_iff`: active-rectangle bounds and computable rectangular factorization.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Binary Constraint Satisfaction Problems, List-Decoding Averaging, and Rectangular Relations. (38 declarations; Cygan, Fomin, Kowalik et al. 2015; Lokshtanov, Ramanujan, Saurabh & Zehavi 2019)

**Sources**: [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*; [Lokshtanov, Ramanujan, Saurabh & Zehavi 2019](https://doi.org/10.1137/1.9781611975994.134), *Parameterized Complexity and Approximability of Directed Odd Cycle Transversal*


### The Parameterized Complexity W-Hierarchy

`PaperLib.Computability.ParameterizedComplexity.WHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/WHierarchy.lean) · 95 public theorems · 33 definitions · 996 lines

This module develops Boolean circuits with small (bounded fan-in) and large (unbounded fan-in) gates, circuit depth and weft, the canonical parameterized Weighted Circuit Satisfiability problems $\mathrm{WCS}[t, d]$ (`Computability.wcsLanguage`), and the Downey--Fellows $\mathrm{W}$-hierarchy (`Computability.InW`, `Computability.IsWHard`, `Computability.IsWComplete`) over deterministic multi-stack Turing machines (`Turing.FinTM2`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Computability.BoolGate`, `Computability.BoolCircuit`: topological gate-array Boolean circuits with small (`not`, `and2`, `or2`) and large (`bigAnd`, `bigOr`) gates, well-formedness (`BoolGate.IsWellFormedAt`, `BoolCircuit.IsWellFormed`), evaluation (`BoolCircuit.evalGate`, `BoolCircuit.eval`), depth (`BoolCircuit.gateDepth`, `BoolCircuit.depth`), weft (`BoolCircuit.gateWeft`, `BoolCircuit.weft`), weighted satisfiability (`BoolCircuit.HasWeightSatisfyingAssignment`), and constant circuits (`BoolCircuit.constTrue`, `BoolCircuit.constFalse`).
- `Computability.WCSInstance`, `Computability.WCSBoundedInstance`, `Computability.encodeBoolGate`, `Computability.encodeWCS`, `Computability.encodeWCSBounded`, `Computability.wcsParam`, `Computability.wcsBoundedParam`, `Computability.wcsLanguage`, `Computability.embedWCS`, `Computability.wcsConstTrue`, `Computability.wcsConstFalse`: prefix-free binary encoding, canonical parameterizations, and monotone level inclusions for $\mathrm{WCS}[t, d]$.
- `Computability.InW`, `Computability.IsWHard`, `Computability.IsWComplete`: the parameterized complexity classes $\mathrm{W}[t]$, $\mathrm{W}[t]$-hardness, and $\mathrm{W}[t]$-completeness.

**Main results**

- `Computability.BoolCircuit.gateWeft_le_gateDepth`, `Computability.BoolCircuit.weft_le_depth`: weft is bounded above by depth at every gate and at the output gate.
- `Computability.encodeWCS_injective`, `Computability.encodeWCSBounded_injective`: injectivity of the canonical prefix-free binary encodings.
- `Computability.fptReducible_wcsLanguage_mono`: monotone FPT-reducibility $\mathrm{WCS}[t_1, d_1] \le_{\mathrm{FPT}} \mathrm{WCS}[t_2, d_2]$ for $t_1 \le t_2$ and $d_1 \le d_2$.
- `Computability.wcsLanguage_inW`, `Computability.InW.mono`, `Computability.InFPT.inW`, `Computability.InP.inW`, `Computability.InW.of_fptReducible`, `Computability.isWHard_iff_forall_inW`, `Computability.IsWHard.of_fptReducible`, `Computability.IsWHard.of_le`, `Computability.IsWComplete.inFPT_iff`, `Computability.IsWComplete.of_fptReducible`: structural closure, inclusions $\mathrm{P} \subseteq \mathrm{FPT} \subseteq \mathrm{W}[t]$, universal hardness characterization, and FPT-collapse criteria for the $\mathrm{W}$-hierarchy.
- `Computability.wcsConst_witness_0_0`, `Computability.wcs_witness_1_2`: concrete non-vacuity witnesses at levels $(0, 0)$ and $(1, 2)$.

**Literature-linked results**

- *theorem, exact match* — Weft bounded by depth, monotone FPT-embeddings of WCS[t, d], membership of WCS[t, d] in W[t], monotonicity of the W-hierarchy, inclusions P subseteq FPT subseteq W[t], and FPT-collapse via W[t]-complete problems. (9 declarations; Flum & Grohe 2006)

**Sources**: [Abrahamson, Downey & Fellows 1995](https://doi.org/10.1016/0168-0072(94)00034-z), *Fixed-parameter tractability and completeness IV: On completeness for W[P] and PSPACE analogues*; [Flum & Grohe 2006](https://doi.org/10.1007/3-540-29953-x), *Parameterized Complexity Theory*; [Cygan, Fomin, Kowalik et al. 2015](https://doi.org/10.1007/978-3-319-21275-3), *Parameterized Algorithms*


### Bounded-Weft Circuit Certificates and Refutation Duality

`PaperLib.Computability.ParameterizedComplexity.WeftCertificate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ParameterizedComplexity/WeftCertificate.lean) · 37 public theorems · 11 definitions · 1,285 lines

For an unbounded fan-in Boolean circuit of weft at most `t + 1` and depth at most `d`, any wire evaluation `(evalCode interpretation false x gates).getD w false = b` is characterized by a short list of at most `2 ^ d` wire-value claims whose Kleene evaluation under `WeftOne.overrideGates` determines `w` to `some b` and whose `WeftOne.claimChecks` all lie at weft at most `t` and depth at most `d`. Applying Boolean negation to the target value yields an alternating certificate/refutation duality across weft levels, culminating at weft `1` in bracket refutations (`WCS.ToClique.refutes`).

**Main definitions**

- `PaperLib.ParameterizedComplexity.cappedMax`, `PaperLib.ParameterizedComplexity.cappedDepths`, `PaperLib.ParameterizedComplexity.cappedWefts`: capped list maximum and capped wire depths and wefts of unbounded fan-in gate lists.
- `PaperLib.ParameterizedComplexity.validCertOne`, `PaperLib.ParameterizedComplexity.certsOne`: weft-`1` certificates for a wire taking value `b`.
- `PaperLib.ParameterizedComplexity.validCertSucc`, `PaperLib.ParameterizedComplexity.certsSucc`: weft-`(t + 1)` certificates for a wire taking value `b`, whose checks have weft at most `t` and depth at most `d`.
- `PaperLib.ParameterizedComplexity.selectedBits`: the weight-`kk` bitstring of length `n` determined by `kk` selected positions `u 0 < ⋯ < u (kk - 1)`.

**Main results**

- `PaperLib.ParameterizedComplexity.getD_cappedDepths_le_iff`, `PaperLib.ParameterizedComplexity.getD_cappedWefts_le_iff`: exact correspondence between capped wire depths/wefts and `depthInterpretation`.
- `PaperLib.ParameterizedComplexity.eval_eq_iff_exists_certsOne`, `PaperLib.ParameterizedComplexity.eval_eq_iff_forall_certsOne_not`: weft-`1` certificate characterization and refutation duality.
- `PaperLib.ParameterizedComplexity.eval_selectedBits_eq_iff_forall_certsOne_refutes`: weft-`1` evaluation on a selected weight-`kk` input via bracket refutations.
- `PaperLib.ParameterizedComplexity.eval_eq_iff_exists_certsSucc`, `PaperLib.ParameterizedComplexity.eval_eq_iff_forall_certsSucc_not`: weft-`(t + 1)` certificate characterization and refutation duality.
- `PaperLib.ParameterizedComplexity.computableInPolyTime_certsOne`, `PaperLib.ParameterizedComplexity.computableInPolyTime_certsSucc`, `PaperLib.ParameterizedComplexity.computableInPolyTime_brackets_poly`, `PaperLib.ParameterizedComplexity.computableInPolyTime_indexLists_poly`, `PaperLib.ParameterizedComplexity.computableInPolyTime_refutes_poly`: polynomial-time certificate enumeration and bracket refutation for fixed depth and weft bounds.

**Sources**: [Flum & Grohe 2006](https://doi.org/10.1007/3-540-29953-x), *Parameterized Complexity Theory*; [Downey & Fellows 1999](https://doi.org/10.1007/978-1-4612-0515-9), *Parameterized Complexity*


