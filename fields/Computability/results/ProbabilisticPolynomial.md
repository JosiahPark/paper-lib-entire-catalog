# Probabilistic Polynomial

Area `PaperLib.Computability.ProbabilisticPolynomial` of DeepMind's PaperLib: 18 modules, 454 public theorems, 233 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 82 | Probabilistic Polynomials over Commutative Rings, Multilinearization, and Exact Degree Bounds |
| `BatchNearestNeighbor` | 13 | Adaptive Metric Batch Reduction and Subquadratic Batch Hamming Nearest Neighbors |
| `BlockDisjunction` | 17 | Sparse Probabilistic Polynomials for Hamming Block Disjunction over $\mathbb{F}_2$ |
| `BlockDisjunctionSampler` | 19 | Fair-Coin-Flip De Morgan Coefficient Samplers for Thresholds and Block Disjunction |
| `ChainSampler` | 20 | Fair-Coin-Flip Subsampling Multiplexers and One-Hot Chain Decoders |
| `FineGrainedSETH` | 24 | Fine-Grained Time-Bounded Complexity, SETH, and Subquadratic Closest-Pair Refutations |
| `GridNearestNeighbor` | 13 | Isometric Unary Thermometer Embedding and Subquadratic Batch $\ell_1$ Nearest Neighbors |
| `HammingClosestPair` | 15 | Subquadratic Randomized Circuits for Bichromatic Hamming Closest and Furthest Pair |
| `InnerProductSimilarity` | 18 | Weight-Shell Reductions and Subquadratic Inner-Product and Jaccard Similarity Circuits |
| `MetricClosestPair` | 22 | Sparse Probabilistic Polynomial Reduction for Bichromatic Metric Closest Pair |
| `MobiusDisjunction` | 19 | Polynomial Disjunction, Sign-Free Möbius Inversion, and Binomial Absorption over $\mathbb{F}_2$ |
| `OrthogonalVectorsReduction` | 67 | Split-and-List CNF-SAT Reduction to Orthogonal Vectors and Bichromatic Hamming Closest Pair |
| `RandCircuit` | 34 | $\mathbb{F}_2$-Linear / Extension Gadgets and Fair-Coin-Flip Randomized Circuits |
| `RectPolyEval` | 20 | Zero-Crosstalk Subset Packing, Fast Rectangular Matrix Multiplication, and Batch Evaluation |
| `SchonhageMatrixMul` | 16 | Yates Kronecker Circuits and Approximate Bilinear Tensor Powers over $\mathbb{Z}/2\mathbb{Z}$ |
| `StreamingDriver` | 1 | Multi-Stack Streaming Turing Reduction Driver |
| `SymmInterpolation` | 27 | Triangular-Basis Vandermonde Determinants and Consecutive-Weight Symmetric Interpolation |
| `ThresholdSymmetric` | 27 | Optimal Probabilistic Polynomials for Threshold and Symmetric Functions |

### Probabilistic Polynomials over Commutative Rings, Multilinearization, and Exact Degree Bounds

`PaperLib.Computability.ProbabilisticPolynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/Basic.lean) · 82 public theorems · 16 definitions · 1,342 lines

Develops the foundational algebraic and probabilistic theory of probabilistic polynomials representing Boolean functions $f : (\iota \to \mathrm{Bool}) \to \mathrm{Bool}$ over arbitrary commutative semirings and commutative rings:

- **Boolean hypercube evaluation**: `Computability.boolBit`, `Computability.boolPoint`, `Computability.evalCube`, coordinate pullback via `MvPolynomial.rename`, ring homomorphism transfer via `MvPolynomial.map`, and Hamming-weight summation on $\{0, 1\}^\iota$.
- **Multilinear reduction and sparse multilinear polynomials**: `Computability.HasMultilinearSupport`, `Computability.multilinExp`, `Computability.multilinPoly`, hypercube evaluation invariance, total-degree non-increase, binomial monomial-count upper bound $\sum_{k=0}^d \binom{|\iota|}{k}$, constructive sparse multilinear representation `Computability.setMonomial` / `Computability.sparseToMvPoly` / `Computability.mulSparse`, and explicit monomial-operation bounds.
- **Probabilistic polynomials**: `Computability.IsProbabilisticPoly` over Mathlib's `PMF`, uniform finite-sample-space constructors `Computability.uniformPMF` and `Computability.uniformSamplePMF`, monotonicity, multilinearization, base-change along arbitrary ring homomorphisms $\varphi : R \to+* S$ (in particular $\mathbb{Z} \to+* R$, transferring integer probabilistic polynomials to every commutative ring and every field), Boolean negation, conjunction, zero-error characterization, and constant degree-$0$ coin-flip polynomials for $\varepsilon \ge 1 / 2$.
- **Exact cube interpolation and zero-error degree bounds**: exact indicator polynomials `Computability.cubeIndicatorPoly`, exact representation `Computability.exactCubePoly`, the coordinate-flip alternating hypercube identity, exact degree $|\iota|$ lower bound for Boolean conjunction over every nontrivial commutative ring, exact degree $2k + 1$ for odd majority over characteristic-zero commutative rings, and the sharp characteristic-$2$ separation showing three-variable majority over $\mathbb{Z}/2\mathbb{Z}$ has degree $2 < 3$.

**Main declarations**

- `Computability.boolBit`, `Computability.boolPoint`, `Computability.evalCube`
- `Computability.HasMultilinearSupport`, `Computability.multilinPoly`, `Computability.card_support_le_sum_choose_of_hasMultilinearSupport`
- `Computability.setMonomial`, `Computability.sparseToMvPoly`, `Computability.mulSparse`
- `Computability.uniformPMF`, `Computability.uniformSamplePMF`, `Computability.IsProbabilisticPoly`
- `Computability.IsProbabilisticPoly.mapRingHom`, `Computability.IsProbabilisticPoly.ofInt`, `Computability.IsProbabilisticPoly.multilin`, `Computability.IsProbabilisticPoly.compl`, `Computability.IsProbabilisticPoly.and_mul`, `Computability.isProbabilisticPoly_coinFlip`
- `Computability.exactCubePoly`, `Computability.isProbabilisticPoly_exactCubePoly`, `Computability.totalDegree_ge_card_of_evalCube_boolAll`, `Computability.totalDegree_ge_odd_of_evalCube_majority_charZero`, `Computability.majorityThreeZModTwoPoly`

**Literature-linked results**

- *theorem, exact match* — Exact real/characteristic-0 representation degree lower bounds for AND and MAJORITY. (3 declarations; Nisan & Szegedy 1992; Aspnes, Beigel, Furst & Rudich 1994; O'Donnell 2014)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Razborov 1987](https://doi.org/10.1007/bf01137685), *Lower bounds on the size of bounded depth circuits over a complete basis with logical addition*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*; [Nisan & Szegedy 1992](https://doi.org/10.1145/129712.129757), *On the degree of Boolean functions as real polynomials*; [Aspnes, Beigel, Furst & Rudich 1994](https://doi.org/10.1007/bf01215346), *The expressive power of voting polynomials*


### Adaptive Metric Batch Reduction and Subquadratic Batch Hamming Nearest Neighbors

`PaperLib.Computability.ProbabilisticPolynomial.BatchNearestNeighbor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/BatchNearestNeighbor.lean) · 13 public theorems · 11 definitions · 1,426 lines

This module establishes two results on exact batch nearest-neighbor search:

1. **Adaptive black-box witness-oracle reduction** (`batchNearestNeighborFromOracle`): given any integer-valued dissimilarity `dist : X → X → ℕ` bounded by `maxDist` on `n` database points `D` and `n` query points `Q`, a Bichromatic Closest-Pair witness oracle invoked only on subset pairs `(R', B')` of cardinality at most `s` computes the exact minimum distance $\min_{i \in \mathrm{Fin}\ n} \mathrm{dist}(D_i, Q_j)$ for all $j \in \mathrm{Fin}\ n$ using at most $\mathrm{maxDist} \cdot (n + \lceil n / s \rceil^2)$ oracle calls (at most $10 \cdot \mathrm{maxDist} \cdot n$ calls on subsets of size at most $\lfloor \sqrt{n} \rfloor$).
2. **Subquadratic randomized multi-output De Morgan circuits for Batch Hamming Nearest Neighbors** (`exists_pure_subquadratic_batchHammingNearestNeighbor`): via $s$-stripe query repetition and rectangular polynomial evaluation, all $n$ exact nearest-neighbor distances in $\{0, 1\}^d$ for $d \le c \log n$ are computed simultaneously in $\lfloor n^{2 - 1 / (U c \log^2 c)} \rfloor_+$ gates with joint error probability at most $1 / n$.

**Main declarations**

- `Computability.IsClosestPairWitnessOracle` and `Computability.batchNearestNeighborFromOracle`: trace-verified black-box reduction from Batch Metric Nearest Neighbors to Bichromatic Closest Pair.
- `Computability.eval_batchNearestNeighborFromOracle`, `Computability.calls_batchNearestNeighborFromOracle_le`, and `Computability.calls_batchNearestNeighborFromOracle_sqrt_le`: exactness, subset-size bound, and $O(\mathrm{maxDist} \cdot (n + \lceil n / s \rceil^2))$ / $O(\mathrm{maxDist} \cdot n)$ call bounds.
- `Computability.hammingMinDist`, `Computability.batchHammingMinDistOneHot`, `Computability.exactMinDistFromAtMostCircuit`, `Computability.hasRandMultiCircuitSize_batchAtMost_of_sampler`, and `Computability.exists_pure_subquadratic_batchHammingNearestNeighbor`: exact Batch Hamming Nearest Neighbor multi-output circuit complexity.

**Literature-linked results**

- *theorem, close match* — Adaptive witness-oracle reduction and subquadratic n^{2 - 1/O(c log^2 c)} randomized circuit upper bound for Batch Hamming Nearest Neighbors. (6 declarations; Alman, Chan & Williams 2016)

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*


### Sparse Probabilistic Polynomials for Hamming Block Disjunction over $\mathbb{F}_2$

`PaperLib.Computability.ProbabilisticPolynomial.BlockDisjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/BlockDisjunction.lean) · 17 public theorems · 9 definitions · 948 lines

This module constructs the $\mathbb{F}_2$ probabilistic polynomial for the asymmetric and symmetric Hamming block-disjunction predicates, proves its deterministic downward-closed monomial-universe containment, and establishes the $O(\sqrt{d \log s})$ degree bound and $s^4 \binom{2 d}{\lfloor e_0 \sqrt{d \log s} \rfloor_+}$ monomial bound when $d > e_0^2 \log s$.

**Main declarations**

- `Computability.hammingPairBasePoly`, `Computability.blockDisjBaseDeg`, `Computability.blockDisjMonomialUniv`, `Computability.card_blockDisjMonomialUniv_symm_le`: pairwise Hamming-threshold base polynomial and deterministic downward-closed monomial universe.
- `Computability.hammingBlockDisjSample`, `Computability.hammingBlockDisjPMF`, `Computability.AllBlockPairsGood`, `Computability.card_bad_hammingBlockDisjSample_of_good`: multilinearized $\mathbb{Z}/2\mathbb{Z}$ block-disjunction sample and conditional $1/4$ error bound.
- `Computability.exists_probabilisticPoly_hammingBlockDisj`: sparse $\mathbb{F}_2$ probabilistic polynomial for $(s, s)$ Hamming block disjunction of degree $O(\sqrt{d \log s})$ and error at most $1 / 3$.

**Literature-linked results**

- *theorem, close match* — Sparse F_2 probabilistic polynomial of degree O(sqrt(d log s)) for Hamming block disjunction. (8 declarations; Alman, Chan & Williams 2016)

**Sources**: [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*; [Razborov 1987](https://doi.org/10.1007/bf01137685), *Lower bounds on the size of bounded depth circuits over a complete basis with logical addition*


### Fair-Coin-Flip De Morgan Coefficient Samplers for Thresholds and Block Disjunction

`PaperLib.Computability.ProbabilisticPolynomial.BlockDisjunctionSampler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/BlockDisjunctionSampler.lean) · 19 public theorems · 12 definitions · 1,019 lines

This module constructs the recursive $\mathbb{Z}/2\mathbb{Z}$ chain evaluator `chainEvalZModTwoCircuit` and sign-free Möbius coefficient samplers for both bounded-degree recursive threshold polynomials (`chainThresholdSamplerCircuit`) and Hamming block disjunction (`hammingBlockDisjSamplerCircuit`), establishing polynomial gate bounds in the monomial-universe cardinality $M$, exact multilinear coefficient recovery, and uniform fair-coin accuracy bounds.

**Main declarations**

- `Computability.chainCombineStepCircuit`, `Computability.chainEvalZModTwoCircuit`, `Computability.size_chainEvalZModTwoCircuit_subsampleDepth_le`, `Computability.eval_chainEvalZModTwoCircuit`: $O((d + 1)^5)$-gate recursive De Morgan evaluator for `chainIntPoly` modulo $2$.
- `Computability.rsTwoDisjCombineCircuit`, `Computability.blockDisjPointEvalCircuit`, `Computability.decodeBlockDisjCoins`, `Computability.hammingBlockDisjSamplerCircuit`, `Computability.size_hammingBlockDisjSamplerCircuit_le`, `Computability.eval_hammingBlockDisjSamplerCircuit`, `Computability.card_bad_decodeBlockDisjCoins_le`: fair-coin De Morgan coefficient sampler and $1/3$ error bound for Hamming block disjunction.
- `Computability.degreeMonomialUniv`, `Computability.card_degreeMonomialUniv`, `Computability.chainThresholdSamplerCircuit`, `Computability.size_chainThresholdSamplerCircuit_le`, `Computability.eval_chainThresholdSamplerCircuit`: fair-coin De Morgan coefficient sampler for bounded-degree recursive threshold polynomials in $O(M^2 + M (n + 1)^5 + B (n + 1)^4)$ gates.

**Literature-linked results**

- *theorem, narrower than source* — Explicit De Morgan circuit samplers recovering multilinear F_2 coefficients for recursive threshold and block-disjunction probabilistic polynomials. (10 declarations; Alman, Chan & Williams 2016)

**Sources**: [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*


### Fair-Coin-Flip Subsampling Multiplexers and One-Hot Chain Decoders

`PaperLib.Computability.ProbabilisticPolynomial.ChainSampler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/ChainSampler.lean) · 20 public theorems · 16 definitions · 1,128 lines

This module constructs polynomial-size straight-line De Morgan circuits for symmetric weight functions, one-hot subsampling multiplexers, and modular fair-coin reduction decoders for recursive subsampling chains, establishing uniform-core total-variation distortion bounds.

**Main declarations**

- `Computability.prefixBoolVec`, `Computability.exactWeightIndicators`, `Computability.weightFuncCircuit`: canonical weight vectors and $O((n + 1)^2)$-gate De Morgan evaluators for arbitrary symmetric Boolean predicates.
- `Computability.muxSubsampleCircuit`: $5 m n$-gate one-hot subsampling multiplexer.
- `Computability.hornerCoinVal`, `Computability.modCoinCircuit`: $11 B L^2$-gate one-hot modular reduction automaton for fair coin bits.
- `Computability.decodeChainCoins`, `Computability.chainCoinOneHotCircuit`, `Computability.IsChainOneHot`, `Computability.card_bad_decodeChainCoins_le`: fair-coin chain decoder, one-hot circuit encoder, and total-variation probability distortion bound.

**Sources**: [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*


### Fine-Grained Time-Bounded Complexity, SETH, and Subquadratic Closest-Pair Refutations

`PaperLib.Computability.ProbabilisticPolynomial.FineGrainedSETH` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/FineGrainedSETH.lean) · 24 public theorems · 7 definitions · 1,077 lines

This module develops instance-wise deterministic multi-stack Turing machine step bounds (`Computability.DecidesWithinStepsOn`) restricted to domain subsets, formalizes both the width-$k$ Strong Exponential Time Hypothesis (`Computability.SETHFor`, `Computability.StrongExponentialTimeHypothesis`) and the linear-clause CNF Strong Exponential Time Hypothesis (`Computability.LinearClauseSETHFor`, `Computability.LinearClauseSETH`), establishes unconditional `Turing.FinTM2` boundary phase transitions at $\delta = 0$, and proves that genuinely subquadratic deterministic Bichromatic Hamming Closest Pair algorithms refute `LinearClauseSETH` on $O(\log N)$-dimensional point sets and refute `StrongExponentialTimeHypothesis` under polynomial dimension overhead.

**Main declarations**

- `Computability.DecidesWithinStepsOn`: deterministic `Turing.FinTM2` decision predicate on a domain subset `S` within an instance-wise step bound `B : α → ℕ`, together with `Computability.decidesWithinStepsOn_univ_iff_inDTIME`.
- `Computability.SETHFor`, `Computability.StrongExponentialTimeHypothesis`: width-$k$ $k$-SAT exponential-time lower-bound hypothesis at exponent $\delta$ and universal $\delta < 1$ form.
- `Computability.LinearClauseSETHFor`, `Computability.LinearClauseSETH`: linear-clause ($m \le c n$) CNF-SAT exponential-time lower-bound hypothesis at exponent $\delta$ and universal $\delta < 1$ form.
- `Computability.sethFor_of_nonpos`, `Computability.not_sethFor_zero`, `Computability.linearClauseSETHFor_of_nonpos`, `Computability.not_linearClauseSETHFor_zero`: sharp unconditional `Turing.FinTM2` boundary theorems at $\delta \le 0$ versus $\delta > 0$.
- `Computability.clauses_length_le_of_mem_kSATSet`: duplicate-free $k$-SAT clause-count bound `Φ.clauses.length ≤ (2 * Φ.numVars + 1) ^ k`.
- `Computability.not_linearClauseSETH_of_subquadratic_hammingClosestPair`, `Computability.not_strongExponentialTimeHypothesis_of_polyDim_hammingClosestPair`: conditional fine-grained refutations of `LinearClauseSETH` (under $2^{o(d)} \cdot N^{2 - \varepsilon}$ time on $d \le c_0 (\lfloor \log_2 N \rfloor + 1)$) and `StrongExponentialTimeHypothesis` (under $\mathrm{poly}(d) \cdot N^{2 - \varepsilon}$ time).

**Literature-linked results**

- *theorem, close match* — Linear-clause / sparse-CNF Strong Exponential Time Hypothesis. (2 declarations; Calabro, Impagliazzo & Paturi 2009)
- *theorem, exact match* — Fine-grained reduction showing subquadratic Bichromatic Hamming Closest Pair refutes LinearClauseSETH and width-k SETH. (4 declarations; Williams 2005; Alman, Chan & Williams 2016)

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Impagliazzo & Paturi 2001](https://doi.org/10.1006/jcss.2000.1727), *On the Complexity of k-SAT*; [Calabro, Impagliazzo & Paturi 2009](https://doi.org/10.1007/978-3-642-11269-0_6), *The complexity of satisfiability of small depth circuits*; [Williams 2005](https://doi.org/10.1016/j.tcs.2005.09.023), *A new algorithm for optimal 2-constraint satisfaction and its implications*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*


### Isometric Unary Thermometer Embedding and Subquadratic Batch $\ell_1$ Nearest Neighbors

`PaperLib.Computability.ProbabilisticPolynomial.GridNearestNeighbor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/GridNearestNeighbor.lean) · 13 public theorems · 12 definitions · 451 lines

This module establishes the exact isometry of the unary thermometer map from the discrete grid $(\{0, 1, \dots, m\}^d, \|\cdot\|_1)$ into the Hamming cube $(\{0, 1\}^{d m}, H)$ and lifts the subquadratic randomized multi-output circuit upper bound for Batch Hamming Nearest Neighbors to exact Batch $\ell_1$ Nearest Neighbors on binary-encoded grid batches.

**Main declarations**

- `Computability.l1GridDist` and `Computability.unaryThermometer`: exact $\ell_1$ grid distance on $\{0, 1, \dots, m\}^d$ and the unary thermometer map into $\{0, 1\}^{d m}$.
- `Computability.hammingCubeDist_unaryThermometer`: exact isometry $H(\mathrm{unaryThermometer}(x), \mathrm{unaryThermometer}(y)) = \|x - y\|_1$.
- `Computability.l1CoordBits`, `Computability.hornerBitsEquiv`, `Computability.decodeL1Coord`, `Computability.encodeL1Coord`, `Computability.decodeL1Batch`, `Computability.encodeL1Batch`, and `Computability.decodeL1Batch_encodeL1Batch`: binary wire representation of grid batches and exact right-inverse surjectivity onto $(\{0, \dots, m\}^d)^n \times (\{0, \dots, m\}^d)^n$.
- `Computability.l1MinDist`, `Computability.batchL1MinDistOneHot`, `Computability.shannonTruthCircuit`, `Computability.l1ToUnaryBatchCircuit`, and `Computability.exists_pure_subquadratic_batchL1NearestNeighbor`: deterministic binary-to-unary preprocessing circuit and subquadratic $\lfloor n^{2 - 1 / (U_{\ell_1} m c \log^2(m c))} \rfloor_+$ randomized multi-output circuit complexity for Batch $\ell_1$ Nearest Neighbors.

**Literature-linked results**

- *theorem, close match* — Unary thermometer isometry and subquadratic randomized circuit upper bound for Batch l_1 Nearest Neighbors. (8 declarations; Alman, Chan & Williams 2016)

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*


### Subquadratic Randomized Circuits for Bichromatic Hamming Closest and Furthest Pair

`PaperLib.Computability.ProbabilisticPolynomial.HammingClosestPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/HammingClosestPair.lean) · 15 public theorems · 4 definitions · 1,327 lines

This module constructs explicit pairwise Hamming-threshold and zero-padding circuits, bridges `hammingBlockDisjSamplerCircuit` to the multilinear rectangular evaluator for arbitrary `(s₁, s₂)` block sizes, and proves subquadratic $n^{2 - 1 / O(c \log^2 c)}$ randomized De Morgan circuit upper bounds for Bichromatic Hamming Closest Pair and Bichromatic Hamming Furthest Pair on $n$ vectors of logarithmic dimension $d \le c \log n$.

**Main declarations**

- `Computability.hammingDistLeCircuit` and `Computability.bruteForceHammingClosestCircuit`: deterministic pairwise and $n \times n$ brute-force Hamming-threshold circuits.
- `Computability.padZeroDimCircuit`: zero-gate isometric hypercube coordinate-padding circuit.
- `Computability.blockDisjSupportFamily` and `Computability.hammingBlockDisj_sampler_acc`: factored left/right monomial support family and fair-coin accuracy bridge for `(s₁, s₂)`.
- `Computability.exists_subquadratic_bichromaticHammingClosestPair` and `Computability.exists_pure_subquadratic_bichromaticHammingClosestPair`: subquadratic randomized circuit bounds for Bichromatic Hamming Closest Pair (uniform polylogarithmic-factor form for all $n \ge 2$ and pure-exponent $\lfloor n^{2 - 1 / (U_1 c \log^2 c)} \rfloor_+$ form).
- `Computability.exists_subquadratic_bichromaticHammingFurthestPair` and `Computability.exists_pure_subquadratic_bichromaticHammingFurthestPair`: corresponding subquadratic randomized circuit bounds for Bichromatic Hamming Furthest Pair.

**Literature-linked results**

- *theorem, close match* — Subquadratic n^{2 - 1/O(c log^2 c)} randomized circuit bounds for Bichromatic Hamming Closest and Furthest Pair. (6 declarations; Alman, Chan & Williams 2016; Abboud, Williams & Yu 2014)

**Sources**: [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*; [Abboud, Williams & Yu 2014](https://doi.org/10.1137/1.9781611973730.17), *More Applications of the Polynomial Method to Algorithm Design*


### Weight-Shell Reductions and Subquadratic Inner-Product and Jaccard Similarity Circuits

`PaperLib.Computability.ProbabilisticPolynomial.InnerProductSimilarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/InnerProductSimilarity.lean) · 18 public theorems · 8 definitions · 1,176 lines

Flags: 1 formalization caveat

This module establishes the Boolean hypercube weight-shell identity $H(u, v) + 2 \langle u, v \rangle = |u| + |v|$, proves exact $(d + 1)^2$ weight-bucket reductions from Bichromatic Minimum Inner Product, Orthogonal Vectors, and Maximum Inner Product to Bichromatic Hamming Furthest and Closest Pair over $0 \le I, J \le d$, constructs local $(3 d + 2)$-dimensional weight-tag gadgets yielding subquadratic $n^{2 - 1 / O(c \log^2 c)}$ randomized De Morgan circuits, and derives the corresponding subquadratic circuit bound for Bichromatic Maximum Jaccard Similarity on nonempty sets.

**Main declarations**

- `Computability.boolInnerProd` and `Computability.hammingCubeDist_add_two_mul_boolInnerProd`: Boolean inner product $|\{r \mid u_r = 1 \wedge v_r = 1\}|$ and exact weight-shell identity.
- `Computability.exists_boolInnerProd_le_iff_weight_buckets`, `Computability.exists_orthogonal_iff_weight_buckets`, and `Computability.exists_boolInnerProd_ge_iff_weight_buckets`: $(d + 1)^2$ weight-shell reductions in unchanged dimension $d$ covering weight-$0$ vectors ($0 \le I, J \le d$).
- `Computability.bichromaticMinInnerProdBool`, `Computability.bichromaticMaxInnerProdBool`, and `Computability.bichromaticOrthogonalVectorsBool`: Boolean decision problems with subquadratic randomized circuit upper bounds `Computability.exists_pure_subquadratic_bichromaticMinInnerProd` and `Computability.exists_pure_subquadratic_bichromaticMaxInnerProd`.
- `Computability.jaccardSim`, `Computability.jaccardSim_eq_of_card`, `Computability.jaccardSim_le_jaccardSim_iff`, and `Computability.exists_pure_subquadratic_bichromaticMaxJaccard`: Jaccard similarity identity, monotonicity in $|R \cap B|$ on fixed-cardinality buckets, and subquadratic circuit upper bound.

**Literature-linked results**

- *theorem, close match* — Weight-shell reductions and subquadratic randomized circuit bounds for Min/Max Inner Product, Orthogonal Vectors, and Jaccard Similarity. (11 declarations; Alman, Chan & Williams 2016; Abboud, Williams & Yu 2014)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics: With Applications in Computer Science*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*; [Abboud, Williams & Yu 2014](https://doi.org/10.1137/1.9781611973730.17), *More Applications of the Polynomial Method to Algorithm Design*


### Sparse Probabilistic Polynomial Reduction for Bichromatic Metric Closest Pair

`PaperLib.Computability.ProbabilisticPolynomial.MetricClosestPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/MetricClosestPair.lean) · 22 public theorems · 11 definitions · 781 lines

This module formalizes Bichromatic Metric Closest Pair and Bichromatic Metric Furthest Pair on the Boolean hypercube, establishes exact blue-complement duality between Hamming Closest Pair and Hamming Furthest Pair, and proves the general fine-grained circuit reduction from fair-coin sparse multilinear polynomial samplers for `(s, s)` metric block disjunction to high-probability randomized De Morgan circuits for Bichromatic Metric Closest Pair.

**Main declarations**

- `Computability.bichromaticClosestPairBool` / `Computability.bichromaticFurthestPairBool`: Boolean decision functions for Bichromatic $M$-Metric Closest Pair and Furthest Pair.
- `Computability.bichromaticHammingClosestPairBool` / `Computability.bichromaticHammingFurthestPairBool`: Hamming specializations and blue-complement duality `Computability.bichromaticHammingFurthestPairBool_eq_flipBlue`.
- `Computability.firstTrueDefaultOneHot` and `Computability.groupSearchPostCircuit`: $O(g^2)$-gate 2D row-and-column witness selector and zero-false-positive brute-force group verifier.
- `Computability.hasRandCircuitSize_bichromaticClosestPair_of_sampler`: general reduction from a sparse polynomial sampler for `(s, s)` metric block disjunction to a high-probability randomized circuit for Bichromatic Metric Closest Pair.

**Literature-linked results**

- *theorem, close match* — Blue-complement Hamming closest/furthest pair duality and sparse-polynomial reduction for metric closest pair. (6 declarations; Alman, Chan & Williams 2016; Abboud, Williams & Yu 2014)

**Sources**: [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*; [Abboud, Williams & Yu 2014](https://doi.org/10.1137/1.9781611973730.17), *More Applications of the Polynomial Method to Algorithm Design*


### Polynomial Disjunction, Sign-Free Möbius Inversion, and Binomial Absorption over $\mathbb{F}_2$

`PaperLib.Computability.ProbabilisticPolynomial.MobiusDisjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/MobiusDisjunction.lean) · 19 public theorems · 7 definitions · 739 lines

This module develops Boolean cube Hamming distance, block-disjunction predicates, random-subset parity disjunction over $\mathbb{Z}/2\mathbb{Z}$, sign-free Möbius inversion recovering multilinear $\mathbb{Z}/2\mathbb{Z}$ coefficients on downward-closed subset families, and binomial absorption and subquadratic exponent bounds.

**Main declarations**

- `Computability.hammingCubeDist`, `Computability.BlockVar`, `Computability.metricBlockDisjBool`, `Computability.hammingBlockDisjBool`: Boolean cube Hamming distance and block-disjunction predicates.
- `Computability.zmodTwoDisjPoly`, `Computability.card_bad_zmodTwoDisjPoly`: random-subset parity disjunction over $\mathbb{Z}/2\mathbb{Z}$ with $2^{-t}$ error.
- `Computability.IsDownwardClosed`, `Computability.zmodTwo_mobius_coeff`: sign-free Boolean Möbius coefficient inversion on downward-closed subset families.
- `Computability.sum_choose_four_mul_le_choose_two_mul`, `Computability.subquadratic_binom_exponent_eq`, `Computability.exists_subquadratic_binom_param`: binomial tail-sum reduction, subquadratic exponent identity, and parameter selection.

**Literature-linked results**

- *theorem, close match* — Random-subset parity disjunction over F_2, sign-free Boolean Möbius coefficient inversion, and subquadratic binomial bounds. (7 declarations; Razborov 1987; Alman, Chan & Williams 2016)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics: With Applications in Computer Science*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Razborov 1987](https://doi.org/10.1007/bf01137685), *Lower bounds on the size of bounded depth circuits over a complete basis with logical addition*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*


### Split-and-List CNF-SAT Reduction to Orthogonal Vectors and Bichromatic Hamming Closest Pair

`PaperLib.Computability.ProbabilisticPolynomial.OrthogonalVectorsReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/OrthogonalVectorsReduction.lean) · 67 public theorems · 33 definitions · 1,270 lines

This module establishes the canonical bounded-variable CNF satisfiability and Bichromatic Hamming Closest Pair carriers with injective prefix-free bit-string encodings, bridges them to `Computability.CNFFormula` and `Computability.ThreeSATInstance`, and proves the split-and-list reduction from $n$-variable, $m$-clause CNF-SAT to Bichromatic Orthogonal Vectors on $N = 2^{\lceil n / 2 \rceil}$ points in $\{0, 1\}^m$, together with the $(m + 1)^2$ weight-shell reductions to Bichromatic Hamming Furthest Pair and Bichromatic Hamming Closest Pair.

**Main declarations**

- `Computability.BoundedCNFInstance`, `Computability.BoundedCNFInstance.Satisfies`, `Computability.BoundedCNFInstance.IsSatisfiable`, `Computability.clauseWidth`, `Computability.cnfSATLanguage`, `Computability.kSATSet`, and `Computability.linearClauseCNFSet`: canonical bounded-variable CNF carrier, width and linear-clause strata, and non-vacuity witnesses.
- `Computability.BoundedCNFInstance.ofCNFFormula`, `Computability.BoundedCNFInstance.satisfies_ofCNFFormula_iff`, `Computability.BoundedCNFInstance.ofThreeSAT`, `Computability.BoundedCNFInstance.isSatisfiable_ofThreeSAT_iff`, `Computability.encodeBoundedCNF`, and `Computability.encodeBoundedCNF_injective`: bridges to `CNFFormula` and `ThreeSATInstance` and injective prefix-free bit-string encoding.
- `Computability.BichromaticHammingInstance`, `Computability.BichromaticHammingInstance.HasClosePair`, `Computability.bichromaticClosestPairLanguage`, `Computability.encodeBichromaticHamming`, and `Computability.encodeBichromaticHamming_injective`: canonical Bichromatic Hamming Closest Pair decision carrier and injective prefix-free bit-string encoding.
- `Computability.cnfRedVec`, `Computability.cnfBlueVec`, `Computability.isSatisfiable_iff_exists_orthogonal_split`, `Computability.isSatisfiable_iff_weight_buckets_furthestPair`, `Computability.isSatisfiable_iff_weight_buckets_closestPair`, `Computability.cnfTaggedBucketInstance`, and `Computability.isSatisfiable_iff_exists_taggedBucket_hasClosePair`: split-and-list reduction to Orthogonal Vectors and $(m + 1)^2$ weight-shell reductions to Furthest/Closest Pair.

**Literature-linked results**

- *theorem, exact match* — Williams split-and-list reduction from CNF-SAT to Orthogonal Vectors and weight-bucket Hamming Closest Pair. (8 declarations; Williams 2005; Abboud, Williams & Yu 2014; Alman, Chan & Williams 2016)

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Williams 2005](https://doi.org/10.1016/j.tcs.2005.09.023), *A new algorithm for optimal 2-constraint satisfaction and its implications*; [Impagliazzo & Paturi 2001](https://doi.org/10.1006/jcss.2000.1727), *On the Complexity of k-SAT*; [Abboud, Williams & Yu 2014](https://doi.org/10.1137/1.9781611973730.17), *More Applications of the Polynomial Method to Algorithm Design*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*


### $\mathbb{F}_2$-Linear / Extension Gadgets and Fair-Coin-Flip Randomized Circuits

`PaperLib.Computability.ProbabilisticPolynomial.RandCircuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/RandCircuit.lean) · 34 public theorems · 13 definitions · 954 lines

This module develops explicit gate-size bounds for linear, bilinear, and finite-extension multiplication maps over $\mathbb{Z}/2\mathbb{Z}$, together with fair-coin-flip randomized multi-output De Morgan circuits (`HasRandMultiCircuitSize`, `HasPointwiseRandMultiCircuitSize`) and Chernoff--Hoeffding majority-vote amplification:

- Exact Boolean-to-$\mathbb{Z}/2\mathbb{Z}$ bit correspondence (`zmod2ToBool`), dot-product and matrix-vector circuits over $\mathbb{Z}/2\mathbb{Z}$ (`zmodTwoDotCircuit`, `zmodTwoLinearCircuit`, `zmodTwoBilinearCircuit`), and linear and multiplication circuits over any finite-dimensional $\mathbb{Z}/2\mathbb{Z}$-algebra with an explicit `Fin r`-basis (`algebraLinearCircuit`, `algebraMulCircuit`).
- Fair-coin-flip randomized multi-output De Morgan circuits (`HasRandMultiCircuitSize`, `HasPointwiseRandMultiCircuitSize`, `HasRandCircuitSize`), deterministic collapse at error $0$ (`hasRandMultiCircuitSize_zero_iff_hasMultiCircuitSize`), pre/post-composition with deterministic circuits, independent coin-block union bounds (`HasRandMultiCircuitSize.prod_union`, `HasRandMultiCircuitSize.finTuple_union`), and coordinatewise odd-majority amplification (`HasPointwiseRandMultiCircuitSize.amplify_majority`).

**Main declarations**

- `Computability.zmod2ToBool`, `Computability.zmodTwoDotCircuit`, `Computability.zmodTwoLinearCircuit`, `Computability.zmodTwoBilinearCircuit`, `Computability.algebraLinearCircuit`, `Computability.algebraMulCircuit`.
- `Computability.HasRandMultiCircuitSize`, `Computability.HasPointwiseRandMultiCircuitSize`, `Computability.HasRandCircuitSize`, `Computability.hasRandMultiCircuitSize_zero_iff_hasMultiCircuitSize`, `Computability.HasRandMultiCircuitSize.prod_union`, `Computability.HasRandMultiCircuitSize.finTuple_union`, `Computability.HasPointwiseRandMultiCircuitSize.amplify_majority`, `Computability.exists_hasRandCircuitSize_and_not`.

**Literature-linked results**

- *theorem, exact match* — Chernoff-Hoeffding majority-vote amplification for randomized circuits. (1 declaration; Hoeffding 1963; Arora & Barak 2009)

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Zero-Crosstalk Subset Packing, Fast Rectangular Matrix Multiplication, and Batch Evaluation

`PaperLib.Computability.ProbabilisticPolynomial.RectPolyEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/RectPolyEval.lean) · 20 public theorems · 19 definitions · 1,248 lines

This module completes the fast rectangular matrix multiplication circuit over $\mathbb{Z}/2\mathbb{Z}$ and establishes combinatorial-rectangle batch polynomial evaluation:

- Zero-crosstalk subset packing (`supp3`, `packLeft`, `packRight`, `packOut`, `schonTargetKernel_prod_packOut_eq_one_iff`) embedding $(\lfloor \sqrt{\binom{s}{t_0}} \rfloor \cdot 3^{s - t_0}) \times 4^{t_0} \times (\lfloor \sqrt{\binom{s}{t_0}} \rfloor \cdot 3^{s - t_0})$ matrix multiplication over $\mathbb{Z}/2\mathbb{Z}$ into `schonTensorCircuit s` with zero extra De Morgan gates (`schonBlockMatMulCircuit`).
- Unimodal binomial maximization at $t_0 = \lfloor (s + 1) / 10 \rfloor$ (`binom_nine_pow_le_t0`, `ten_pow_le_succ_mul_t0`) and $4$-chunk inner tiling (`fastRectMatMulCircuit`, `hasMultiCircuitSize_rectMatMul`) multiplying any $n \times m$ and $m \times n$ matrices over $\mathbb{Z}/2\mathbb{Z}$ ($m^{10} \le n$) in $O((n + 1)^2 (\lfloor \log_2(n + 2) \rfloor + 3)^6)$ De Morgan gates.
- Combinatorial-rectangle batch polynomial evaluation: ring-level factorization (`rectEvalLeftMatrix`, `rectEvalRightMatrix`, `rectEvalMatrix_mul_apply`), variable-coefficient De Morgan circuit (`varPolyRectEvalCircuit`), and fixed sparse-polynomial De Morgan circuit (`fixedPolyRectEvalCircuit`).

**Main declarations**

- `Computability.supp3`, `Computability.packLeft`, `Computability.packRight`, `Computability.packOut`, `Computability.schonTargetKernel_prod_packOut_eq_one_iff`, `Computability.schonBlockMatMulCircuit`.
- `Computability.binom_nine_pow_le_t0`, `Computability.ten_pow_le_succ_mul_t0`, `Computability.fastRectMatMulCircuit`, `Computability.size_fastRectMatMulCircuit_le`, `Computability.eval_fastRectMatMulCircuit`, `Computability.hasMultiCircuitSize_rectMatMul`.
- `Computability.rectEvalLeftMatrix`, `Computability.rectEvalRightMatrix`, `Computability.rectEvalMatrix_mul_apply`, `Computability.varPolyRectEvalCircuit`, `Computability.fixedPolyRectEvalCircuit`.

**Literature-linked results**

- *theorem, close match* — Fast rectangular matrix multiplication over F_2 via Schönhage tensor powers and combinatorial-rectangle batch polynomial evaluation (Williams 2013/2014; Alman-Chan-Williams 2016). (13 declarations; Coppersmith 1982; Schönhage 1981; Williams 2013; Alman, Chan & Williams 2016)

**Sources**: [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Coppersmith 1982](https://doi.org/10.1137/0211037), *Rapid multiplication of rectangular matrices*; [Schönhage 1981](https://doi.org/10.1137/0210032), *Partial and total matrix multiplication*; [Williams 2013](https://doi.org/10.48550/arxiv.1312.6680), *Faster all-pairs shortest paths via circuit complexity*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*


### Yates Kronecker Circuits and Approximate Bilinear Tensor Powers over $\mathbb{Z}/2\mathbb{Z}$

`PaperLib.Computability.ProbabilisticPolynomial.SchonhageMatrixMul` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/SchonhageMatrixMul.lean) · 16 public theorems · 18 definitions · 935 lines

This module constructs deterministic straight-line De Morgan circuits evaluating the $s$-fold tensor power of the $\langle 3, 1, 3 \rangle \oplus \langle 1, 4, 1 \rangle$ direct-sum matrix multiplication kernel in $O((s + 1)^2 (\lfloor \log_2(4 s + 1) \rfloor + 1)^3 \cdot 10^s)$ gates:

- Nonsingular Vandermonde interpolation (`exists_vandermonde_coeff_extractor`) over any field $K$ extracting a target degree-$k$ coefficient from $D + 1$ point evaluations.
- Exact $1$-level approximate bilinear identity (`schon_one_level_vec`, `schon_one_level_poly`) and $s$-fold Kronecker polynomial identity (`schon_tensor_poly`) implementing the direct sum $\langle 3, 1, 3 \rangle \oplus \langle 1, 4, 1 \rangle$ in $10$ multiplications.
- Recursive coordinate-sweep Yates Kronecker circuits (`yatesKroneckerCircuit`) and $(4 s + 1)$-point Vandermonde coefficient extraction over $\mathrm{GF}(2^r)$ (`schonPointCircuit`, `schonTensorCircuit`).

**Main declarations**

- `Computability.exists_vandermonde_coeff_extractor`.
- `Computability.schonLeftMat`, `Computability.schonRightMat`, `Computability.schonDecMat`, `Computability.schonTargetKernel`, `Computability.schon_one_level_poly`, `Computability.schon_tensor_poly`.
- `Computability.yatesKroneckerCircuit`, `Computability.schonPointCircuit`, `Computability.schonTensorCircuit`, `Computability.size_schonTensorCircuit_le`, `Computability.eval_schonTensorCircuit`.

**Literature-linked results**

- *theorem, close match* — Schönhage's &lt;3,1,3> ⊕ &lt;1,4,1> approximate bilinear tensor power evaluated via Yates Kronecker transforms and GF(2^r) Vandermonde interpolation. (10 declarations; Schönhage 1981)

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Schönhage 1981](https://doi.org/10.1137/0210032), *Partial and total matrix multiplication*


### Multi-Stack Streaming Turing Reduction Driver

`PaperLib.Computability.ProbabilisticPolynomial.StreamingDriver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/StreamingDriver.lean) · 1 public theorems · 13 definitions · 980 lines

This module constructs a generic multi-stack Turing machine (`Turing.FinTM2`) splicing any polynomial-time streaming controller (`PaperLib.Computability.BitCtrlExec`) together with an arbitrary subroutine machine `M_sub : Turing.TM2ComputableAux Bool Bool` into a single deterministic decision machine (`Computability.exists_streaming_tm2`), bounding total execution time by a polynomial round-overhead factor in the maximum visited state length plus linear query-streaming and subroutine execution costs.

**Main declarations**

- `Computability.exists_streaming_tm2`: multi-stack `Turing.FinTM2` splicing theorem turning a polynomial-time controller `ctrl : List Bool → List Bool` and subroutine `M_sub` into a single `Turing.TM2ComputableAux Bool Bool`.

**Literature-linked results**

- *theorem, narrower than source* — Multi-stack Turing machine splicing theorem combining a polynomial-time streaming controller with an oracle subroutine. (1 declaration; Williams 2005; Alman, Chan & Williams 2016)

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Williams 2005](https://doi.org/10.1016/j.tcs.2005.09.023), *A new algorithm for optimal 2-constraint satisfaction and its implications*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*


### Triangular-Basis Vandermonde Determinants and Consecutive-Weight Symmetric Interpolation

`PaperLib.Computability.ProbabilisticPolynomial.SymmInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/SymmInterpolation.lean) · 27 public theorems · 11 definitions · 457 lines

Develops the algebraic interpolation machinery on consecutive Hamming-weight slices of the Boolean hypercube $\{0, 1\}^\iota$ over arbitrary commutative rings:

- **Triangular-degree generalized Vandermonde determinant**: `Computability.polyEvalMatrix` and `Computability.det_polyEvalMatrix_eq_prod_coeff_mul_vandermonde`, proving that for any sequence of univariate polynomials $P_0, \dots, P_{r-1} \in R[X]$ with $\deg(P_j) \le j$ and evaluation nodes $x_0, \dots, x_{r-1} \in R$, $$\det\bigl(P_j(x_i)\bigr)_{0 \le i, j &lt; r} = \Bigl(\prod_{j=0}^{r-1} [X^j] P_j\Bigr) \prod_{0 \le i &lt; j &lt; r} (x_j - x_i).$$
- **Unimodular consecutive binomial matrices**: `Computability.intBinomShiftMatrix` and `Computability.binomShiftMatrix`, proving $\det\bigl(\binom{m + i}{j}\bigr)_{0 \le i, j < r} = 1$ over $\mathbb{Z}$ and hence over every commutative ring $R$, yielding explicit nonsingular inverses over $\mathbb{Z}$ and $R$.
- **Elementary symmetric hypercube evaluation**: `Computability.evalCube_esymm`, `Computability.totalDegree_esymm_le`, and sparse table `Computability.sparseEsymm`, establishing $e_j(x) = \binom{|x|}{j}$ on $\{0, 1\}^\iota$.
- **Consecutive Hamming-weight interpolation**: `Computability.weightIntervalPoly` and constructive sparse form `Computability.sparseWeightInterval`, constructing for any $k \in \mathbb{Z}$, $r \ge 1$, and target values $c : \mathbb{Z} \to R$ an $R$-linear combination of elementary symmetric polynomials of total degree at most $r - 1$ that evaluates to $c(|x|)$ at every $x \in \{0, 1\}^\iota$ with $k + 1 \le |x| \le k + r$, together with the specialized local threshold interpolant `Computability.localThresholdPoly`.

**Main declarations**

- `Computability.polyEvalMatrix`, `Computability.det_polyEvalMatrix_eq_prod_coeff_mul_vandermonde`
- `Computability.intBinomShiftMatrix`, `Computability.det_intBinomShiftMatrix`, `Computability.binomShiftMatrix`, `Computability.det_binomShiftMatrix`
- `Computability.evalCube_esymm`, `Computability.totalDegree_esymm_le`, `Computability.sparseEsymm`
- `Computability.weightIntervalPoly`, `Computability.evalCube_weightIntervalPoly`, `Computability.totalDegree_weightIntervalPoly_le`, `Computability.sparseWeightInterval`, `Computability.localThresholdPoly`, `Computability.evalCube_localThresholdPoly`

**Literature-linked results**

- *theorem, exact match* — Unimodular shifted binomial matrices and consecutive Hamming-weight elementary symmetric interpolation. (9 declarations; Alman, Chan & Williams 2016; Aspnes, Beigel, Furst & Rudich 1994)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics: With Applications in Computer Science*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*; [Aspnes, Beigel, Furst & Rudich 1994](https://doi.org/10.1007/bf01215346), *The expressive power of voting polynomials*


### Optimal Probabilistic Polynomials for Threshold and Symmetric Functions

`PaperLib.Computability.ProbabilisticPolynomial.ThresholdSymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticPolynomial/ThresholdSymmetric.lean) · 27 public theorems · 13 definitions · 1,326 lines

Establishes optimal-degree probabilistic polynomials for general real-threshold functions $\mathrm{TH}_\theta$ (in particular $\mathrm{MAJORITY} = \mathrm{TH}_{1/2}$) and for all symmetric Boolean functions on $n$ variables over arbitrary commutative rings:

- **Hoeffding binomial and uniform coordinate-subsampling concentration**: `Computability.hoeffding_binomial_upper_tail`, `Computability.hoeffding_binomial_lower_tail`, `Computability.subsample_lower_tail_card_le`, `Computability.subsample_upper_tail_card_le`, `Computability.subsample_abs_dev_card_le`, and `Computability.subsample_lower_tail_ten_le`.
- **Shared-chain recursive threshold polynomial construction**: `Computability.subsampleNextLen`, `Computability.ChainSpace`, `Computability.IsGoodChain`, and `Computability.chainIntPoly`, proving that a single subsampling chain $\omega$ succeeds with probability at least $1 - \varepsilon$ and, on every good chain, computes $\mathrm{TH}_\theta(x)$ with zero error **simultaneously for every real threshold $\theta \in \mathbb{R}$** at total degree $O(\sqrt{n \log(1/\varepsilon)})$, together with recursion-tree multiplication bounds.
- **Symmetric transition decomposition and general symmetric functions**: `Computability.IsSymmetricBool`, `Computability.upwardWeightTransitions`, `Computability.downwardWeightTransitions`, the signed threshold decomposition `Computability.symmetric_eq_upward_sub_downward_thresholds`, and optimal $O(\sqrt{n \log(1/\varepsilon)})$-degree probabilistic polynomials over every commutative ring $R$ for thresholds (`Computability.exists_probabilisticPoly_realThreshold`, `Computability.exists_probabilisticPoly_majority`) and arbitrary symmetric Boolean functions (`Computability.exists_probabilisticPoly_symmetric`).

**Main declarations**

- `Computability.hoeffding_binomial_upper_tail`, `Computability.hoeffding_binomial_lower_tail`
- `Computability.subsample_lower_tail_card_le`, `Computability.subsample_upper_tail_card_le`, `Computability.subsample_abs_dev_card_le`, `Computability.subsample_lower_tail_ten_le`
- `Computability.ChainSpace`, `Computability.IsGoodChain`, `Computability.chainIntPoly`, `Computability.evalCube_chainIntPoly_of_isGoodChain`, `Computability.totalDegree_chainIntPoly_le`, `Computability.badChain_card_le`
- `Computability.IsSymmetricBool`, `Computability.upwardWeightTransitions`, `Computability.downwardWeightTransitions`, `Computability.symmetric_eq_upward_sub_downward_thresholds`
- `Computability.thresholdDegreeBound`, `Computability.exists_probabilisticPoly_realThreshold`, `Computability.exists_probabilisticPoly_majority`, `Computability.exists_probabilisticPoly_symmetric`

**Literature-linked results**

- *theorem, exact match* — Optimal O(sqrt(n log(1/ε)))-degree probabilistic polynomials for real thresholds, MAJORITY, and all symmetric Boolean functions over arbitrary commutative rings. (11 declarations; Alman, Chan & Williams 2016; Razborov 1987)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*; [Alman, Chan & Williams 2016](https://doi.org/10.1109/focs.2016.57), *Polynomial Representations of Threshold Functions and Algorithmic Applications*; [Razborov 1987](https://doi.org/10.1007/bf01137685), *Lower bounds on the size of bounded depth circuits over a complete basis with logical addition*


