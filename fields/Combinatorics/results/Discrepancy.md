# Discrepancy

Area `PaperLib.Combinatorics.Discrepancy` of DeepMind's PaperLib: 37 modules, 1,402 public theorems, 207 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 153 | Hypercube Sign Vectors, Norm Unit-Ball Domains, and Online Prefix Discrepancy |
| `BeckFiala` | 43 | Beck--Fiala Linear-Algebraic Rounding and Set-System Discrepancy |
| `BeckSpencer` | 78 | Beck–Spencer Fractional Hypercube Rounding and Distance Avoidance |
| `BeckTransference` | 8 | Beck Transference and Cardinality-Controlled Thinning |
| `ColoringDiscrepancy` | 47 | Multi-Color Discrepancy, Relative Discrepancy, and Structural Bounds |
| `ComplexSpencer` | 21 | The Complex Spencer Conjecture and Unimodular Hadamard Lower Bounds |
| `CoordinateFiltering` | 43 | Beck--Fiala Discrepancy and Coordinate $\ell_1$-Filtering |
| `CosineGroundMeasure` | 25 | Dirichlet Cosine Ground-State Measure and Total-Variation Shift Bound |
| `CutColoringBridge` | 42 | Graph Cut Discrepancy, Coloring Discrepancy, and Finite-Sum Window Bridges |
| `FisherPartialColoring` | 19 | Online Partial Coloring and Iterated Full Coloring |
| `FractionalColoring` | 8 | Convex-Body Fractional Partial Coloring (Gluskin--Giannopoulos--Rothvoss) |
| `GaussianSlab` | 80 | Zero-Symmetric Bodies, Standard Gaussian Product Measures, and Coordinate Slabs |
| `GraphCut` | 34 | Graph Cut Discrepancy and the Erdős--Goldberg--Pach--Spencer Theorem |
| `Hadamard` | 35 | Sylvester `{0, 1}` Hadamard Matrices and Quadratic Discrepancy Energy Bounds |
| `IteratedThinning` | 8 | Independent Bernoulli Subset Measures and Iterated Thinning |
| `KomlosConjecture` | 13 | The Komlós Conjecture, Finite-Type Equivalence, and Unconditional Special Cases |
| `LinearDiscrepancy` | 34 | Spencer Matrix Subset Coloring, Linear Discrepancy, and $p$-Weighted Discrepancy |
| `MartonTransport` | 71 | Marton's Transportation-Entropy Inequality on the Binary Hypercube |
| `OnlinePartialColoring` | 7 | Online Fisher Partial Coloring via Cosine Ground-State Metropolis--Hastings |
| `OnlineVectorBalancing` | 66 | Stochastic Online Vector Balancing, Arrival Filtrations, and Prefix Crossings |
| `PartialColoring` | 39 | Finite Empirical Shannon Entropy and Matoušek–Spencer Partial Coloring |
| `PolarVolume` | 39 | Symmetric Polar Bodies, Coordinate Steiner Symmetrization, and Volume-Product Bounds |
| `SdpCovariance` | 38 | Spectral Sampling Probability Distributions and SDP Covariance Lemmas |
| `SdpMatrixExistence` | 18 | SDP Covariance Matrix Existence with Diagonal-Dominance Constraints |
| `SelfBalancingWalk` | 50 | Self-Balancing Walk for Online Vector Balancing |
| `SemidefiniteRelaxation` | 67 | Semidefinite Relaxation and Vector Balancing for Prefix Komlós Discrepancy |
| `SetSystem` | 70 | Combinatorial Set-System, Subset, and Hereditary Discrepancy |
| `SparseBinary` | 41 | Sparse Binary Indicator Vectors, Uniform Subset Measures, and Martingale Concentration |
| `SparseOnlineConjecture` | 8 | Altschuler--Tikhomirov Sparse Online Balancing Conjecture and Regime Dichotomy |
| `Spencer` | 16 | Spencer's Six-Standard-Deviations Discrepancy Theorem |
| `SubgaussianBalancing` | 50 | Sub-Gaussian Rademacher Prefix Concentration and Prefix Vector Balancing |
| `Supersaturation` | 23 | Spencer's Supersaturation Theorem for Matrix Discrepancy |
| `VectorBalancing` | 9 | Bárány--Grinberg Vector Balancing and Fractional Hypercube Rounding |
| `VectorSpencer` | 33 | Spencer's Six Standard Deviations Theorem and Vector Balancing via Marton Transport |
| `WalshSubmatrix` | 20 | Hadamard Submatrix Discrepancy, Lindsey's Lemma, and Walsh Matrix Constructibility |
| `WeightedColoring` | 39 | Weighted Partial Coloring and Iterated Weighted Discrepancy |
| `WeightedPartialColoring` | 7 | Paired-Coordinate Weighted Partial Coloring and Sparse $\ell_1$-Matrix $\ell_\infty$ Approximation |

### Hypercube Sign Vectors, Norm Unit-Ball Domains, and Online Prefix Discrepancy

`PaperLib.Combinatorics.Discrepancy.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/Basic.lean) · 153 public theorems · 17 definitions · 1,078 lines

Flags: 1 formalization caveat

This module develops the foundational objects, unit-ball vector domains, and infimum attainment theorems for combinatorial and geometric discrepancy theory over finite coordinate spaces.

**Main declarations**

- `Discrepancy.IsSignVector`, `Discrepancy.SignVec`, `Discrepancy.signVecOfBool`, `Discrepancy.signVecEquiv`, `Discrepancy.instFintypeSignVec`, `Discrepancy.card_signVec`: sign vectors in $\{-1, 1\}^\alpha$, Boolean equivalence, and cardinality $2^{|\alpha|}$.
- `Discrepancy.exists_forall_le_sInf_of_finite`: finite-choice infimum attainment for real bounds.
- `Discrepancy.komlosBall`, `Discrepancy.l1Ball_subset_komlosBall`, `Discrepancy.exists_mem_komlosBall_notMem_l1Ball`, `Discrepancy.IsBeckFialaSeq`, `Discrepancy.IsKomlosSeq`: Euclidean unit ball, strict $\ell_1 \subsetneq \ell_2$ separation, and unit-ball vector sequences.
- `Discrepancy.HasDiscrepancyAtMost`, `Discrepancy.HasPrefixDiscrepancyAtMost`, `Discrepancy.IsPrefixDiscrepancyBound`, `Discrepancy.prefixDiscrepancy`: classical and online prefix discrepancy predicates and optimal domain prefix discrepancy.
- `Discrepancy.IsBeckFialaBound`, `Discrepancy.IsPrefixBeckFialaBound`, `Discrepancy.IsPrefixKomlosBound`, `Discrepancy.prefixBeckFialaDiscrepancy`, `Discrepancy.prefixKomlosDiscrepancy`: Beck--Fiala and Komlós bounds and optimal discrepancies.

**Literature-linked results**

- *theorem, close match* — Basic norm comparisons, convexity and compactness of the Komlós ball, finite-choice infimum attainment, and monotonicity properties of prefix Beck-Fiala and Komlós discrepancy. (153 declarations; Beck & Fiala 1981; Beck & Spencer 1984; Banaszczyk 1998)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Beck & Fiala 1981](https://doi.org/10.1016/0166-218x(81)90022-6), *“Integer-making” theorems*; [Banaszczyk 1998](https://doi.org/10.1002/(sici)1098-2418(199807)12:4<351::aid-rsa3>3.0.co;2-s), *Balancing vectors and Gaussian measures of n-dimensional convex bodies*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Beck & Spencer 1984](https://doi.org/10.1007/bf02591800), *Integral approximation sequences*


### Beck--Fiala Linear-Algebraic Rounding and Set-System Discrepancy

`PaperLib.Combinatorics.Discrepancy.BeckFiala` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/BeckFiala.lean) · 43 public theorems · 6 definitions · 899 lines

Flags: 3 formalization caveats

This module proves the linear-algebraic Beck--Fiala discrepancy rounding theorem (Beck and Fiala,

**Main declarations**

- `Discrepancy.signedFloatingCoords`, `Discrepancy.signedBoundaryStep`: strictly fractional coordinates $\{j \in q \mid -1 < x_j < 1\}$ and step length to $\{-1, 1\}$.
- `Discrepancy.activeRows`, `Discrepancy.card_activeRows_lt_card`: rows $i \in m$ with $\sum_{j \in S} |F_{i,j}| > d$, satisfying $|\mathrm{activeRows}(F, d, S)| < |S|$ when $S \ne \emptyset$.
- `Discrepancy.exists_beckFiala_step`: single rank--nullity boundary-freezing step preserving $(F x)_i$ on all active rows while strictly shrinking `signedFloatingCoords`.
- `Discrepancy.beckFialaRoundStep`, `Discrepancy.beckFialaSteps`, `Discrepancy.beckFialaRound`: deterministic rounding step, exact step count ($\le |q|$), and well-founded rounding map.
- `Discrepancy.beckFialaRound_isSignVector`, `Discrepancy.beckFialaRound_abs_mulVec_sub_lt`, `Discrepancy.beckFialaRound_norm_mulVec_sub_le`, `Discrepancy.exists_isSignVector_norm_mulVec_sub_le_two_mul`, `Discrepancy.exists_isSignVector_norm_mulVec_le_two_mul`: full Beck--Fiala rounding theorems.
- `Discrepancy.IsBeckFialaSeq.hasDiscrepancyAtMost_two`, `Discrepancy.isBeckFialaBound_two`, `Discrepancy.hasSetDiscrepancyAtMost_two_mul_of_degree_le`, `Discrepancy.hasSetDiscrepancyAtMost_two_mul_sub_one_of_degree_le`: applications to classical $\ell_1$-unit-ball discrepancy and degree-bounded set systems.
- `Discrepancy.exists_beckFialaRound_two_by_three_witness`, `Discrepancy.not_exists_isSignVector_norm_mulVec_lt_one_unit`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Rank-nullity boundary-freezing iteration, the Beck-Fiala linear-algebraic rounding theorem, the uniform l1-unit-ball discrepancy bound of 2, and the bounded-degree set-system discrepancy bound. (43 declarations; Beck & Fiala 1981; Bárány 2008; Lovász, Spencer & Vesztergombi 1986)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Beck & Fiala 1981](https://doi.org/10.1016/0166-218x(81)90022-6), *“Integer-making” theorems*; [Bárány 2008](https://doi.org/10.1007/978-3-540-85221-6_1), *On the Power of Linear Dependencies*; [Lovász, Spencer & Vesztergombi 1986](https://doi.org/10.1016/s0195-6698(86)80041-5), *Discrepancy of Set-systems and Matrices*


### Beck–Spencer Fractional Hypercube Rounding and Distance Avoidance

`PaperLib.Combinatorics.Discrepancy.BeckSpencer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/BeckSpencer.lean) · 78 public theorems · 8 definitions · 943 lines

Flags: 2 formalization caveats

Given a finite coordinate index type `ι` and binary words `x, y : ι → Fin 2`, the Hamming distance `hammingDist x y` counts the coordinates on which `x` and `y` disagree. This module develops the Beck–Spencer fractional hypercube floating-variable rounding method (Beck–Spencer 1983; Alon 1992) on the canonical continuous unit hypercube `Set.Icc (0 : ι → ℝ) 1` and derives simultaneous Hamming distance-avoidance theorems over arbitrary finite coordinate index types `[Fintype ι]` as well as `Fin n`.

**Main declarations**

- `Discrepancy.bitToReal`, `Discrepancy.fracHammingWeight`, `Discrepancy.fracHammingDist`: real `{0, 1}` bit encoding, coordinatewise fractional Hamming weight, and fractional Hamming distance on `[Fintype ι]`.
- `Discrepancy.floatingCoords`, `Discrepancy.roundToBit`: finite set `{j : ι | 0 < z j ∧ z j < 1}` of floating coordinates and coordinatewise `{0, 1}` rounding on `ι → ℝ`.
- `Discrepancy.card_add_one_div_two_le_hammingDist_add_of_fracHammingDist_ge_half`, `Discrepancy.int_ceil_div_two_sub_le_hammingDist_of_fracHammingDist_ge_half`: clamping-free `ℕ` additive and `ℤ` ceiling fractional-to-integral Hamming distance comparisons.
- `Discrepancy.floatingConstraintLinearMap`, `Discrepancy.exists_floating_direction`, `Discrepancy.extendFromFinset`, `Discrepancy.boundaryStep`, `Discrepancy.exists_beck_spencer_rounding_step`: kernel-direction existence, zero-extension, hypercube boundary step size, and single floating-variable rounding step.
- `Discrepancy.exists_integral_extension_of_mem_Icc`, `Discrepancy.exists_integral_extension_int_ceil_of_mem_Icc`, `Discrepancy.exists_hammingDist_add_ge_div_two`, `Discrepancy.exists_int_ceil_div_two_sub_le_hammingDist`, `Discrepancy.exists_hammingDist_ge_of_le_div_two`, `Discrepancy.beck_spencer_hypercube_avoidance_fintype`, `Discrepancy.beck_spencer_hypercube_avoidance`: unconditional Beck–Spencer hypercube distance-avoidance theorems on `[Fintype ι]` and `Fin n`.

**Literature-linked results**

- *theorem, exact match* — Proof of the Beck-Spencer fractional hypercube rounding method on [0, 1]^ι and simultaneous Hamming distance-avoidance corollaries. (78 declarations; Beck & Spencer 1984; Beck & Fiala 1981; Bárány 2008)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Spencer 1994](https://doi.org/10.1137/1.9781611970074), *Ten Lectures on the Probabilistic Method*; [Beck & Spencer 1984](https://doi.org/10.1007/bf02591800), *Integral approximation sequences*; [Beck & Fiala 1981](https://doi.org/10.1016/0166-218x(81)90022-6), *“Integer-making” theorems*; [Bárány 2008](https://doi.org/10.1007/978-3-540-85221-6_1), *On the Power of Linear Dependencies*


### Beck Transference and Cardinality-Controlled Thinning

`PaperLib.Combinatorics.Discrepancy.BeckTransference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/BeckTransference.lean) · 8 public theorems · 1 definitions · 703 lines

This module formalizes expected-cardinality identities for independent Bernoulli subset measures, deterministic and cardinality-controlled vector thinning, and Beck transference from Bernoulli subset balancing to partial vector colorings:

1. **Expected cardinality of `Discrepancy.bernoulliSubsetMeasure`**: under the independent Bernoulli($p$) subset measure on $\mathrm{Finset}\,(\mathrm{Fin}\,N)$ ($0 \le p \le 1$), the expected subset size is $N p$, specializing at $p = 2^{-k}$ and $N = n \cdot 2^k$ to $n$.
2. **Deterministic and cardinality-controlled thinning**: assuming `Discrepancy.OnlineFisherPartialColoring`, extracts a deterministic subset $Q \subseteq \mathrm{Fin}\,(n \cdot 2^k)$ whose average $\frac{1}{n}\sum_{i \in Q} v_i$ approximates the global average $\frac{1}{N}\sum_{i \in \mathrm{Fin}\,N} v_i$ within $(C_{\mathrm{thin}}/n)(k/\delta + \log(2n))$ in $\ell_\infty$; lifting $v_i \in \mathbb{R}^D$ to $\tilde{v}_i = \frac{1}{\sqrt{2}}(v_i, 1) \in \mathbb{R}^{D+1}$ simultaneously controls $\bigl||Q| - n\bigr| \le \sqrt{2}\,C_{\mathrm{thin}}(k/\delta + \log(2n))$.
3. **Beck transference**: combines the expected overlap bound $\mathbb{E}|Q \cap S| \ge n(1 - \delta')$ and expected size $\mathbb{E}|S| = n$ at $\delta' = \delta^2 / 2^{k+2}$ to extract a pair $(S, Q)$ with $|S \setminus Q| \le n\delta$ and $|Q \cap S| \ge n(1 - \delta)$, transferring any $B$-bounded $\pm 1$ balancing of Bernoulli($2^{-k}$) subsets into a partial coloring $\chi \in \{-1, 0, 1\}^{\mathrm{Fin}\,N}$ supported on $Q$ that colors at least $n(1 - \delta)$ vectors with $\ell_\infty$ discrepancy at most $B + n\delta$ (including the $2^k$-fold replication of $n$ input vectors $u_0, \dots, u_{n-1}$).

**Main results**

- `PaperLib.Discrepancy.bernoulliSubsetMeasure_expected_card`, `PaperLib.Discrepancy.bernoulliSubsetMeasure_expected_card_half_pow`: expected subset size under `Discrepancy.bernoulliSubsetMeasure`.
- `PaperLib.Discrepancy.exists_iteratedThinning_subset_zero`, `PaperLib.Discrepancy.exists_iteratedThinning_subset`, `PaperLib.Discrepancy.exists_card_controlled_thinning_subset`: deterministic mean-preserving thinning and cardinality-controlled thinning subsets.
- `PaperLib.Discrepancy.exists_iteratedThinning_pair`, `PaperLib.Discrepancy.beck_transference_partial_coloring`, `PaperLib.Discrepancy.beck_transference_replicated_partial_coloring`: Beck transference from Bernoulli subset balancing to partial sign vectors supported on a thinning subset.

**Literature-linked results**

- *theorem, close match* — Expected cardinality bounds for Bernoulli subset measures, deterministic mean-preserving and cardinality-controlled thinning extraction, and Beck transference to partial vector colorings. (8 declarations; Beck 1981; Beck 1981; Banaszczyk 1998)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Beck 1981](https://doi.org/10.1007/bf02579452), *Roth’s estimate of the discrepancy of integer sequences is nearly sharp*; [Beck 1981](https://doi.org/10.1007/bf02579453), *Balanced two-colorings of finite sets in the square I*; [Banaszczyk 1998](https://doi.org/10.1002/(sici)1098-2418(199807)12:4<351::aid-rsa3>3.0.co;2-s), *Balancing vectors and Gaussian measures of n-dimensional convex bodies*


### Multi-Color Discrepancy, Relative Discrepancy, and Structural Bounds

`PaperLib.Combinatorics.Discrepancy.ColoringDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/ColoringDiscrepancy.lean) · 47 public theorems · 3 definitions · 948 lines

Flags: 2 formalization caveats · states conjecture(s)

This module develops multi-color coloring discrepancy and relative coloring discrepancy for finite sets under maps $f : \alpha \to \kappa$ into a finite color type $\kappa$, bridges two-colorings to hypercube sign vectors (`Discrepancy.IsSignVector`, `Discrepancy.signVecOfBool`), establishes three structural invariance and perturbation properties for relative discrepancy, and states the open low-discrepancy tower problem in Ramsey and discrepancy theory.

**Main declarations**

- `Discrepancy.colorDiscrepancy`, `Discrepancy.relColorDiscrepancy`: absolute and relative coloring discrepancy of $f : \alpha \to \kappa$ on a finite set $A \subseteq \alpha$.
- `Discrepancy.colorDiscrepancy_bool_eq_half_abs_sum`, `Discrepancy.relColorDiscrepancy_bool_le_iff`, `Discrepancy.colorDiscrepancy_eq_half_abs_sum_of_sign`, `Discrepancy.IsSignVector.colorDiscrepancy_eq_half_abs_sum`: two-coloring sign-sum formulas.
- `Discrepancy.relColorDiscrepancy_le_of_forall_subset_card`, `Discrepancy.relColorDiscrepancy_le_of_powersetCard`: averaging bound over $m$-subsets.
- `Discrepancy.relColorDiscrepancy_biUnion_le`, `Discrepancy.relColorDiscrepancy_union_le`: invariance under pairwise-disjoint unions.
- `Discrepancy.colorDiscrepancy_le_add_card_sdiff`, `Discrepancy.relColorDiscrepancy_le_of_subset`, `Discrepancy.relColorDiscrepancy_lt_of_subset`: subset perturbation bounds.
- `Discrepancy.LowDiscrepancyTowerProblem`, `Discrepancy.lowDiscrepancyTowerProblem_iff`, `Discrepancy.lowDiscrepancyTowerProblem_iff_subtype`: open low-discrepancy tower problem.

**Literature-linked results**

- *theorem, close match* — Structural invariance, perturbation bounds, two-coloring sign-vector bridges, and concrete discrepancy witnesses for multi-color and relative discrepancy. (47 declarations; Doerr & Srivastav 2003; Conlon, Fox & Sudakov 2009; Lovász, Spencer & Vesztergombi 1986)
- *conjecture, exact match* — Canonical open problem asking whether base-2 tower-sized hypergraphs admit 2-colorings of k-subsets with arbitrarily small relative discrepancy on all 2k-element subsets. (1 declaration; Conlon, Fox & Sudakov 2009; Doerr & Srivastav 2003)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Doerr & Srivastav 2003](https://doi.org/10.1017/s0963548303005662), *Multicolour Discrepancies*; [Lovász, Spencer & Vesztergombi 1986](https://doi.org/10.1016/s0195-6698(86)80041-5), *Discrepancy of Set-systems and Matrices*; [Conlon, Fox & Sudakov 2009](https://doi.org/10.1090/s0894-0347-09-00645-6), *Hypergraph Ramsey numbers*


### The Complex Spencer Conjecture and Unimodular Hadamard Lower Bounds

`PaperLib.Combinatorics.Discrepancy.ComplexSpencer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/ComplexSpencer.lean) · 21 public theorems · 4 definitions · 456 lines

Flags: states conjecture(s)

This module defines the Complex Spencer Conjecture (Kobos--Varivoda 2026, Conjecture 1.2) as canonical Layer 3 `Prop` predicates (`Discrepancy.ComplexSpencerConjectureAt`, `Discrepancy.ComplexSpencerConjecture`) together with their `PiLp ⊤` norm reformulations, unconditional small-dimension base cases (`n = 0, 1, 2`), sharpness witnesses, and unconditional Parseval lower bounds for complex Hadamard matrices (`Matrix.IsHadamard`).

**Main declarations**

- `Discrepancy.ComplexSpencerConjectureAt`, `Discrepancy.ComplexSpencerConjecture`: canonical open conjecture predicates for complex unimodular vector balancing.
- `Discrepancy.complexSpencerConjectureAt_iff_piLp_top`, `Discrepancy.complexSpencerConjectureAt_iff_norm_toLp_top`: `PiLp ⊤` norm reformulations.
- `Discrepancy.complexSpencerConjectureAt_zero`, `Discrepancy.complexSpencerConjectureAt_one`, `Discrepancy.complexSpencerConjectureAt_two`: unconditional small-dimension theorems.
- `Discrepancy.complexSpencerConjectureAt_one_sharp`, `Discrepancy.not_complexSpencerConjectureAt_one_lt`: $n = 1$ sharpness witnesses.
- `Discrepancy.sum_norm_sq_eq_hadamard_complex`, `Discrepancy.hadamard_complex_discrepancy_ge_sqrt`: Parseval identity and $\sqrt{n}$ Hadamard discrepancy lower bound.

**Literature-linked results**

- *theorem, close match* — Infinity-norm reformulations, unconditional base cases in small dimensions, sharpness witnesses, and Parseval lower bounds for unimodular complex matrix balancing. (21 declarations; Spencer 1985; Spencer 1986; Charikar, Newman & Nikolov 2011)
- *conjecture, exact match* — Fixed-dimension open Complex Spencer Conjecture at dimension n asserting that every n×n complex matrix with entries of modulus at most 1 admits a unimodular vector x with all row inner products bounded by √n. (1 declaration; Spencer 1985; Spencer 1986)
- *conjecture, exact match* — Canonical open Complex Spencer Conjecture asserting that every n×n complex matrix with entries of modulus at most 1 admits a unimodular vector x with all row inner products bounded by √n. (1 declaration; Spencer 1985; Spencer 1986)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*; [Spencer 1986](https://doi.org/10.1007/bf02579409), *Balancing vectors in the max norm*; [Charikar, Newman & Nikolov 2011](https://doi.org/10.1137/1.9781611973082.124), *Tight Hardness Results for Minimizing Discrepancy*


### Beck--Fiala Discrepancy and Coordinate $\ell_1$-Filtering

`PaperLib.Combinatorics.Discrepancy.CoordinateFiltering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/CoordinateFiltering.lean) · 43 public theorems · 3 definitions · 477 lines

This module develops coordinate $\ell_1$-weights, Markov heavy-coordinate cardinality bounds, and $\ell_1$-filtering dimension reduction for classical and online prefix Beck--Fiala discrepancy over finite coordinate spaces.

**Main declarations**

- `Discrepancy.coordL1Weight`, `Discrepancy.heavyCoords`, `Discrepancy.heavyCoordRestrict`: coordinate $\ell_1$-weight $W_i(v) = \sum_j |v_{j,i}|$, heavy coordinate set $\{i \mid 1 < W_i(v)\}$, and zero-extended restriction to heavy coordinates.
- `Discrepancy.sum_abs_extend_eq`, `Discrepancy.norm_toLp_one_extend_eq`, `Discrepancy.sum_abs_extend_subtype_le`, `Discrepancy.norm_toLp_one_extend_subtype_le`, `Discrepancy.extend_subtype_mem_l1Ball`: $\ell_1$-norm preservation and subtype contraction for injective zero-extensions.
- `Discrepancy.abs_signedPrefixSum_le_one_of_notMem_heavyCoords`, `Discrepancy.abs_signedSum_le_one_of_notMem_heavyCoords`: automatic discrepancy bound $1$ on light coordinates for every sign vector.
- `Discrepancy.IsBeckFialaSeq.sum_coordL1Weight_le`, `Discrepancy.IsBeckFialaSeq.card_heavyCoords_le`, `Discrepancy.IsBeckFialaSeq.card_heavyCoords_lt`, `Discrepancy.IsBeckFialaSeq.card_heavyCoords_le_pred`: Fubini--Markov heavy-coordinate bounds.
- `Discrepancy.isPrefixBeckFialaBound_max_of_diag`, `Discrepancy.isBeckFialaBound_max_of_diag`, `Discrepancy.isPrefixBeckFialaBound_max_of_pred`, `Discrepancy.isBeckFialaBound_max_of_pred`, `Discrepancy.prefixBeckFialaDiscrepancy_le_max_diag`, `Discrepancy.prefixBeckFialaDiscrepancy_le_max_pred`: dimension reduction to $n$ and $n - 1$.

**Literature-linked results**

- *theorem, close match* — Seminorm bounds, Markov cardinality estimates on heavy coordinates, and l1-filtering dimension reduction for offline and online prefix Beck-Fiala discrepancy. (43 declarations; Beck & Fiala 1981; Banaszczyk 1998; Bansal, Jiang, Singla & Sinha 2020)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Beck & Fiala 1981](https://doi.org/10.1016/0166-218x(81)90022-6), *“Integer-making” theorems*; [Banaszczyk 1998](https://doi.org/10.1002/(sici)1098-2418(199807)12:4<351::aid-rsa3>3.0.co;2-s), *Balancing vectors and Gaussian measures of n-dimensional convex bodies*; [Bansal, Jiang, Singla & Sinha 2020](https://doi.org/10.1145/3357713.3384280), *Online vector balancing and geometric discrepancy*


### Dirichlet Cosine Ground-State Measure and Total-Variation Shift Bound

`PaperLib.Combinatorics.Discrepancy.CosineGroundMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/CosineGroundMeasure.lean) · 25 public theorems · 8 definitions · 753 lines

Flags: 2 formalization caveats

One-dimensional and tensorized Dirichlet cosine ground-state waves, densities, probability measures on $[-L, L]^D$, and the $L^2$ Fisher-information total-variation shift inequality.

**Main definitions**

- `PaperLib.Discrepancy.cosineGroundWave`, `PaperLib.Discrepancy.cosineGroundWaveDeriv`, `PaperLib.Discrepancy.cosineGroundDensity`: 1D cosine ground-state wave, derivative, and density.
- `PaperLib.Discrepancy.cosineCubeWave`, `PaperLib.Discrepancy.cosineCubeDensity`, `PaperLib.Discrepancy.cosineCubeMeasure`: product cosine ground-state wave, density, and measure.

**Main results**

- `PaperLib.Discrepancy.integral_cosineGroundDensity`, `PaperLib.Discrepancy.integral_cosineGroundWave_mul_deriv`, `PaperLib.Discrepancy.integral_cosineGroundWaveDeriv_sq`: $L^2$ normalization and gradient identities.
- `PaperLib.Discrepancy.integrable_cosineCubeDensity`, `PaperLib.Discrepancy.isProbabilityMeasure_cosineCubeMeasure`, `PaperLib.Discrepancy.tv_shift_cosineCubeDensity_le`: integrability, product ground-state probability measure, and total-variation shift bound.

**Literature-linked results**

- *theorem, close match* — Normalization, tensorization, and the L² Fisher-information total-variation shift inequality for the Dirichlet cosine ground-state measure. (25 declarations; Stam 1959; Zamir 1998; Otto & Villani 2000)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Stam 1959](https://doi.org/10.1016/s0019-9958(59)90348-1), *Some inequalities satisfied by the quantities of information of Fisher and Shannon*; [Zamir 1998](https://doi.org/10.1109/18.669301), *A proof of the Fisher information inequality via a data processing argument*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*


### Graph Cut Discrepancy, Coloring Discrepancy, and Finite-Sum Window Bridges

`PaperLib.Combinatorics.Discrepancy.CutColoringBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/CutColoringBridge.lean) · 42 public theorems · 5 definitions · 1,222 lines

This module bridges partition-based graph cut discrepancy (`SimpleGraph.steppedCount`, `SimpleGraph.cutDiscrepancy`), multi-color and two-coloring discrepancy (`Discrepancy.colorDiscrepancy`, `Discrepancy.relColorDiscrepancy`, `Discrepancy.HasSetDiscrepancyAtMost`, `Discrepancy.setDiscrepancy`), and finite-sum windows arising from Hindman's finite-sums theorem. All public declarations live in namespace `PaperLib.Combinatorics.GraphonCutColorDiscInterop`.

**Main definitions**

- `partUnionFamily`: Boolean algebra of vertex subsets formed as finite unions of parts of a vertex partition `P`.
- `signedCutDeviation`: bilinear `±1` signed edge deviation of a graph relative to a partition `P` and a two-coloring `c`.
- `finiteSumWindow`: depth-`n` finite-sum window of nonempty subset sums generated by a sequence `x : ℕ → ℕ`.
- `paleyLikeCycle5` and `cycle4BalancedGraph`: concrete `C_5` and `C_4` graphs on `Fin 5` and `Fin 4`.

**Main results**

- `steppedCount_biUnion_biUnion`, `abs_interedges_biUnion_sub_steppedCount_le`, `steppedCount_bipartition_eq_card_interedges`, `steppedCount_top_sub_orderedEdgeCount_abs`: disjoint-union bilinearity, exactness on part-union families and bipartitions, and quantitative comparison between the global stepped count and the empirical-density baseline.
- `steppedCount_colorFilter_sub_div_le`, `steppedCount_twoColoring_colorDiscrepancy_le`, `interedges_twoColoring_cutDiscrepancy_le`, `card_filter_true_mul_card_filter_false_eq`, `colorDiscrepancy_bipartiteCut_bound`, `abs_signedCutDeviation_le_four_mul_cutDiscrepancy`: coloring discrepancy bounds for stepped counts, bipartite cuts, the variance-deficit identity, and the `4 * G.cutDiscrepancy P` signed cut deviation bound.
- `hasSetDiscrepancyAtMost_iff_exists_bool_colorDiscrepancy_le`, `colorDiscrepancy_biUnion_le_sum`, `setDiscrepancy_partUnionFamily_le`, `setDiscrepancy_cutBipartite_bound`, `hindman_finiteSumWindow_relColorDiscrepancy`: set-system discrepancy characterization, partition-family bounds, and maximal relative coloring discrepancy `1 - 1 / |κ|` on Hindman finite-sum windows.

**Literature-linked results**

- *theorem, close match* — Defines stepped partition-union families, signed cut deviations, finite-sum Hindman index windows, and balanced C_5 and C_4 witness graphs bridging graphon cut discrepancy and color discrepancy. (5 declarations; Lovász & Szegedy 2006; Hindman 1974)
- *theorem, close match* — Proves bi-additivity of stepped edge counts, bounds color discrepancy on Hindman finite-sum windows via graphon cut discrepancy, and characterizes adjacency on balanced C_5 and C_4 graphs. (42 declarations; Lovász & Szegedy 2006; Hindman 1974)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*; [Hindman 1974](https://doi.org/10.1016/0097-3165(74)90023-5), *Finite sums from sequences within cells of a partition of N*


### Online Partial Coloring and Iterated Full Coloring

`PaperLib.Combinatorics.Discrepancy.FisherPartialColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/FisherPartialColoring.lean) · 19 public theorems · 4 definitions · 735 lines

This module formalizes the online Fisher partial-coloring interface and its iterated full-coloring consequence (Smirnov and Vershynin, 2026, *Discrepancy and Fisher information*):

1. **Product Rademacher measure on sign units (`Discrepancy.rademacherUnitsMeasure`, `Discrepancy.rademacherUnitsPi`)**: uniform Rademacher probability measure on $\mathbb{Z}^\times = \{-1, 1\}$ and its $m$-fold product $\mu_{\mathrm{Rad}}^{\otimes [m]}$ on $\mathrm{Fin}\,m \to \mathbb{Z}^\times$, pushing forward along unit coercion to `TauCeti.Probability.rademacherMeasure` and `Discrepancy.rademacherPiFin`.
2. **Online Fisher partial coloring (`Discrepancy.OnlineFisherPartialColoring`)**: the named domain proposition asserting that for every vector sequence $v : \mathrm{Fin}\,m \to \mathbb{R}^D$ and threshold $T > 0$, there exists a Markov kernel $\kappa$ from $\mathrm{Fin}\,m \to \mathbb{Z}^\times$ to $\mathrm{Finset}\,(\mathrm{Fin}\,m)$ keeping all accepted prefix sums within $[-T, T]^D$ almost surely while discarding each coordinate $i$ with joint probability at most $(\pi / T)\lVert v_i \rVert_2$, together with unconditional proofs in the four degenerate regimes $m = 0$, $D = 0$, $v = 0$, and $T \le \pi \lVert v_i \rVert_2$.
3. **Iterated full coloring (`Discrepancy.fullColoringLogConst`, `Discrepancy.exists_fullColoring_kernel`)**: assuming `Discrepancy.OnlineFisherPartialColoring`, iterating partial coloring at threshold $2\pi$ on the discarded set halves the residual size deterministically at each stage and produces a full-coloring Markov kernel with discrepancy at most $T + C_{\mathrm{fc}} \log(2m)$ ($C_{\mathrm{fc}} = 2\pi / \log 2$) and coordinate sign-flip probability at most $\pi / T$ when $\lVert v_i \rVert_2 \le 1$, plus the unconditional $m = 0$ case.

**Main declarations**

- `Discrepancy.rademacherUnitsMeasure`, `Discrepancy.rademacherUnitsPi`: uniform Rademacher probability measure on $\mathbb{Z}^\times$ and $\mathrm{Fin}\,m \to \mathbb{Z}^\times$.
- `Discrepancy.OnlineFisherPartialColoring`, `Discrepancy.onlineFisherPartialColoring_def`, `Discrepancy.onlineFisherPartialColoring_iff`, `Discrepancy.onlineFisherPartialColoring_zero_left`, `Discrepancy.onlineFisherPartialColoring_zero_right`, `Discrepancy.onlineFisherPartialColoring_zero_vec`, `Discrepancy.onlineFisherPartialColoring_of_le_pi_mul_norm`: online Fisher partial-coloring predicate and unconditional base cases.
- `Discrepancy.fullColoringLogConst`, `Discrepancy.fullColoringLogConst_pos`, `Discrepancy.exists_fullColoring_kernel_zero`, `Discrepancy.exists_fullColoring_kernel`: full-coloring constant $2\pi / \log 2$ and Markov kernel construction.

**Literature-linked results**

- *theorem, close match* — Degenerate base cases of the online partial-coloring interface and iterated halving reduction from online partial coloring to full coloring with logarithmic discrepancy overhead. (19 declarations; Banaszczyk 1998; Bansal, Jiang, Singla & Sinha 2020; Bansal, Dadush, Garg & Lovett 2018)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Banaszczyk 1998](https://doi.org/10.1002/(sici)1098-2418(199807)12:4<351::aid-rsa3>3.0.co;2-s), *Balancing vectors and Gaussian measures of n-dimensional convex bodies*; [Bansal, Jiang, Singla & Sinha 2020](https://doi.org/10.1145/3357713.3384280), *Online vector balancing and geometric discrepancy*; [Stam 1959](https://doi.org/10.1016/s0019-9958(59)90348-1), *Some inequalities satisfied by the quantities of information of Fisher and Shannon*; [Bansal, Dadush, Garg & Lovett 2018](https://doi.org/10.1145/3188745.3188850), *The Gram-Schmidt walk: a cure for the Banaszczyk blues*


### Convex-Body Fractional Partial Coloring (Gluskin--Giannopoulos--Rothvoss)

`PaperLib.Combinatorics.Discrepancy.FractionalColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/FractionalColoring.lean) · 8 public theorems · 0 definitions · 808 lines

This module proves the Gluskin--Giannopoulos--Rothvoss convex-body fractional partial coloring theorem under standard Lean axioms, using the coordinate-section volume lower bound and the Ball--Pajor symmetric polar volume-product upper bound from `PaperLib.Combinatorics.Discrepancy.PolarVolume`, together with a Hahn--Banach normal-cone decomposition of metric projections onto dilated symmetric convex bodies intersected with $[-1, 1]^m$.

**Main declarations**

- `Discrepancy.exists_fractional_coloring_pi_fintype`, `Discrepancy.exists_fractional_coloring_pi`, `Discrepancy.exists_fractional_coloring_fintype`, `Discrepancy.exists_fractional_coloring`: Gluskin--Giannopoulos--Rothvoss convex-body fractional partial coloring theorem on $\iota \to \mathbb{R}$ and `EuclideanSpace ℝ ι`.
- `Discrepancy.exists_fractional_coloring_neg_one_pi_fintype`, `Discrepancy.exists_fractional_coloring_neg_one_fintype`, `Discrepancy.exists_fractional_coloring_base_cube`, `Discrepancy.not_exists_fractional_coloring_without_volume_bound`: sign-flipped $-1$ corollaries, base-case witness at $c = 2$, and sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Proof of the Gluskin-Giannopoulos-Rothvoss convex-body fractional partial coloring theorem via metric projections, Hahn-Banach normal cones, and polar volume bounds. (8 declarations; Gluskin 1989; A. Giannopoulos 1997; Rothvoss 2017)

**Sources**: [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Gluskin 1989](https://doi.org/10.1070/sm1989v064n01abeh003295), *Extremal Properties of Orthogonal Parallelepipeds and Their Applications to the Geometry of Banach Spaces*; [A. Giannopoulos 1997](https://doi.org/10.4064/sm-122-3-225-234), *On some vector balancing problems*; [Rothvoss 2017](https://doi.org/10.1137/141000282), *Constructive Discrepancy Minimization for Convex Sets*


### Zero-Symmetric Bodies, Standard Gaussian Product Measures, and Coordinate Slabs

`PaperLib.Combinatorics.Discrepancy.GaussianSlab` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/GaussianSlab.lean) · 80 public theorems · 6 definitions · 849 lines

Flags: 1 formalization caveat

This module develops the geometric, topological, and probabilistic theory of $0$-symmetric sets, finite-dimensional standard Gaussian product measures, coordinate slabs, and symmetric hypercubes underlying combinatorial discrepancy and vector balancing.

**Main declarations**

- `Discrepancy.IsZeroSymmetric`, `Discrepancy.isZeroSymmetric_iff_neg_eq`, `Discrepancy.IsZeroSymmetric.inter`, `Discrepancy.isZeroSymmetric_iInter`, `Discrepancy.IsZeroSymmetric.preimage`, `Discrepancy.IsZeroSymmetric.image`, `Discrepancy.IsZeroSymmetric.smul`, `Discrepancy.isZeroSymmetric_Icc_neg`: $0$-symmetric sets and their algebraic and order-theoretic closure properties.
- `Discrepancy.gaussianPi`, `Discrepancy.gaussianPiFin`, `Discrepancy.instIsProbabilityMeasureGaussianPi`, `Discrepancy.gaussianPi_eq_withDensity`, `Discrepancy.measurePreserving_gaussianPi_piCongrLeft`, `Discrepancy.measurePreserving_eval_gaussianPi`: standard Gaussian product measure on $\iota \to \mathbb{R}$, joint Lebesgue density representation, and coordinate invariance.
- `Discrepancy.gaussianReal_real_Ioi_le`, `Discrepancy.gaussianReal_real_Iio_neg_le`, `Discrepancy.gaussianReal_real_abs_gt_le`, `Discrepancy.gaussianPi_real_abs_eval_gt_le`, `Discrepancy.setIntegral_exp_neg_sq_div_two_Icc_three_quarters_ge`, `Discrepancy.gaussianReal_real_Icc_three_quarters_gt_half`: one-dimensional and single-coordinate Gaussian tail bounds and explicit numerical interval lower bound on $[-3/4, 3/4]$.
- `Discrepancy.gaussianCoordSlab`, `Discrepancy.gaussianHypercube`, `Discrepancy.gaussianPi_real_coordSlab_eq`, `Discrepancy.gaussianReal_real_Icc_ge`, `Discrepancy.gaussianPi_real_coordSlab_ge`, `Discrepancy.gaussianHypercube_eq_closedBall`, `Discrepancy.gaussianPi_real_iInter_coordSlab_eq`, `Discrepancy.gaussianPi_real_iInter_coordSlab_eq_prod_coordSlab`, `Discrepancy.gaussianPi_real_gaussianHypercube_eq`: coordinate slabs, symmetric hypercubes, and exact Gaussian product-measure factorization.
- `Discrepancy.one_sub_exp_pow_le_gaussianPi_real_gaussianHypercube`, `Discrepancy.gaussianPi_real_gaussianHypercube_ge`, `Discrepancy.banaszczykHypercubeRadius`, `Discrepancy.gaussianPi_real_hypercube_banaszczykHypercubeRadius_ge`, `Discrepancy.one_half_le_gaussianPi_real_hypercube_banaszczykHypercubeRadius`, `Discrepancy.gaussianPiFin_real_hypercube_banaszczykHypercubeRadius_ge`, `Discrepancy.one_half_le_gaussianPiFin_real_hypercube_banaszczykHypercubeRadius`: multiplicative Šidák bound, additive union bound, and Gaussian concentration at the Banaszczyk threshold radius.

**Literature-linked results**

- *theorem, close match* — Closure properties of zero-symmetric sets, Gaussian tail bounds on coordinate slabs, and measure lower bounds for symmetric hypercubes. (80 declarations; Banaszczyk 1998; Banaszczyk 1993; A. Giannopoulos 1997)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Banaszczyk 1998](https://doi.org/10.1002/(sici)1098-2418(199807)12:4<351::aid-rsa3>3.0.co;2-s), *Balancing vectors and Gaussian measures of n-dimensional convex bodies*; [Banaszczyk 1993](https://doi.org/10.4064/sm-106-1-93-100), *Balancing vectors and convex bodies*; [Gluskin 1989](https://doi.org/10.1070/sm1989v064n01abeh003295), *Extremal Properties of Orthogonal Parallelepipeds and Their Applications to the Geometry of Banach Spaces*; [A. Giannopoulos 1997](https://doi.org/10.4064/sm-122-3-225-234), *On some vector balancing problems*


### Graph Cut Discrepancy and the Erdős--Goldberg--Pach--Spencer Theorem

`PaperLib.Combinatorics.Discrepancy.GraphCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/GraphCut.lean) · 34 public theorems · 11 definitions · 1,433 lines

Flags: 1 formalization caveat

This module develops ordered edge counts, empirical edge densities, the Rademacher fourth-moment Khintchine inequality over linear forms, and the Erdős--Goldberg--Pach--Spencer / Scott--Bollobás graph cut discrepancy theorem for finite simple graphs, together with non-vacuity and sharpness witnesses.

**Main declarations**

- `SimpleGraph.orderedEdgeCount`, `SimpleGraph.orderedEdgeCount_def`, `SimpleGraph.orderedEdgeCount_nonneg`, `SimpleGraph.orderedEdgeCount_univ_eq_two_mul_card`, `SimpleGraph.orderedEdgeCount_eq_two_mul_card_induce`: ordered adjacent-pair count on a finite vertex subset and its exact relation to induced edge cardinality.
- `SimpleGraph.empiricalEdgeDensity`, `SimpleGraph.empiricalEdgeDensity_def`, `SimpleGraph.empiricalEdgeDensity_nonneg`, `SimpleGraph.empiricalEdgeDensity_le_one`, `SimpleGraph.empiricalEdgeDensity_eq_card_div_choose`: empirical edge density of a finite simple graph and its $[0, 1]$ bounds.
- `Discrepancy.rademacherSign`, `Discrepancy.sum_rademacher_linear_sq`, `Discrepancy.sum_rademacher_linear_pow_four_le`, `Discrepancy.sum_abs_rademacher_linear_ge`: Rademacher sign function, exact second-moment isometry, fourth-moment Khintchine upper bound, and $L^1$ lower bound.
- `SimpleGraph.exists_finset_abs_orderedEdgeCount_sub_ge`, `SimpleGraph.exists_finset_abs_orderedEdgeCount_sub_ge_of_two_div_le`, `SimpleGraph.exists_finset_abs_orderedEdgeCount_sub_sq_ge`, `SimpleGraph.exists_finset_abs_orderedEdgeCount_sub_ge_fintype`, `SimpleGraph.exists_finset_abs_orderedEdgeCount_sub_sq_ge_fintype`: Erdős--Goldberg--Pach-- Spencer / Scott--Bollobás cut discrepancy theorem on `Fin N` and arbitrary `[Fintype V]`, in both falling-factorial and squared-size forms.
- `SimpleGraph.cycleGraph_four_cut_discrepancy_witness`, `SimpleGraph.completeBipartiteGraph_two_two_cut_discrepancy_witness`, `SimpleGraph.exists_balanced_eight_two_div_witness`, `SimpleGraph.bot_fin4_sharpness`, `SimpleGraph.exists_singleEdge_cut_discrepancy_refutation`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Rademacher fourth-moment Khintchine inequality for linear forms, the Erdős-Goldberg-Pach-Spencer graph cut discrepancy theorem, and sharpness witnesses. (34 declarations; Erdős, Goldberg, Pach & Spencer 1988; Bollobás & Scott 2006; Spencer 1985)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Erdős, Goldberg, Pach & Spencer 1988](https://doi.org/10.1002/jgt.3190120113), *Cutting a graph into two dissimilar halves*; [Bollobás & Scott 2006](https://doi.org/10.1007/978-3-540-32439-3_3), *Discrepancy in Graphs and Hypergraphs*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*


### Sylvester `{0, 1}` Hadamard Matrices and Quadratic Discrepancy Energy Bounds

`PaperLib.Combinatorics.Discrepancy.Hadamard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/Hadamard.lean) · 35 public theorems · 1 definitions · 486 lines

Given the $\pm 1$ Sylvester Hadamard matrix $H_j \in M_{2^j \times 2^j}(\mathbb{R})$ (`Matrix.sylvesterMatrix j`), rescaling entries via $W_j = \frac{1}{2}(J_{2^j} + H_j)$ produces an explicit symmetric $\{0, 1\}$ incidence matrix (`Matrix.sylvesterZeroOne j`) of order $2^j$. This construction (Lovász--Spencer--Vesztergombi 1986; Chazelle 2000; Charikar--Newman--Nikolov 2011) is a foundational lower-bound gadget in combinatorial discrepancy theory: while a $\{0, 1\}$ matrix cannot uniformly amplify the initial coordinate $z_0$ against arbitrary cancellations, orthogonality of the rows and columns of $H_j$ together with all-ones normalization of its initial row and column forces $W_j$ to preserve at least $2^j / 4$ of the Euclidean energy across all remaining coordinates $k \neq 0$.

**Main declarations**

- `Matrix.sylvesterZeroOne`, `Matrix.sylvesterZeroOne_def`, `Matrix.sylvesterZeroOne_apply`, `Matrix.sylvesterZeroOne_entry_eq_zero_or_one`, `Matrix.sylvesterZeroOne_mem_Icc`, `Matrix.isSymm_sylvesterZeroOne`: Sylvester $\{0, 1\}$ Hadamard matrices of order $2^j$.
- `Matrix.sylvesterMatrix_zero_left`, `Matrix.sylvesterMatrix_zero_right`, `Matrix.sum_sylvesterMatrix_eq_ite`, `Matrix.sum_sylvesterMatrix_row_eq_ite`: all-ones initial row/column normalization and row/column sum orthogonality of `Matrix.sylvesterMatrix`.
- `Matrix.sum_sq_sylvesterZeroOne_mulVec_eq`: exact quadratic energy decomposition for `Matrix.sylvesterZeroOne j *ᵥ z`.
- `Matrix.mul_sum_sq_erase_zero_le_sum_sq_sylvesterZeroOne_mulVec`, `Matrix.mul_sum_sq_filter_ne_zero_le_sum_sq_sylvesterZeroOne_mulVec`, `Matrix.mul_sum_sq_succ_cast_le_sum_sq_sylvesterZeroOne_mulVec`, `Matrix.mul_pred_mul_sq_le_sum_sq_sylvesterZeroOne_mulVec`, `Matrix.exists_zeroOne_matrix_mulVec_sq_ge`, `Matrix.exists_zeroOne_matrix_mulVec_sq_ge_val_ne_zero`: $\{0, 1\}$ Hadamard quadratic energy lower bounds over $k \neq 0$.
- `Matrix.sylvesterZeroOne_one_sharp_witness`, `Matrix.exists_sylvesterZeroOne_one_sharp_witness`, `Matrix.sylvesterZeroOne_one_pos_witness`: concrete sharpness, $z_0$-exclusion necessity, and strict positivity witnesses at $j = 1$.

**Literature-linked results**

- *theorem, close match* — Exact quadratic energy identities and Euclidean lower bounds for Sylvester {0, 1} Hadamard matrices under sign and fractional inputs. (35 declarations; Lovász, Spencer & Vesztergombi 1986; Charikar, Newman & Nikolov 2011; Spencer 1985)

**Sources**: [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Lovász, Spencer & Vesztergombi 1986](https://doi.org/10.1016/s0195-6698(86)80041-5), *Discrepancy of Set-systems and Matrices*; [Charikar, Newman & Nikolov 2011](https://doi.org/10.1137/1.9781611973082.124), *Tight Hardness Results for Minimizing Discrepancy*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*


### Independent Bernoulli Subset Measures and Iterated Thinning

`PaperLib.Combinatorics.Discrepancy.IteratedThinning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/IteratedThinning.lean) · 8 public theorems · 13 definitions · 1,472 lines

This module formalizes independent Bernoulli subset measures and randomized Beck transference via iterated thinning (Smirnov and Vershynin, 2026, *Discrepancy and Fisher information*):

1. **Independent Bernoulli subset measure (`Discrepancy.bernoulliSubsetMeasure`)**: product Bernoulli law on $\mathrm{Finset}\,(\mathrm{Fin}\,N)$ including each coordinate $i \in \mathrm{Fin}\,N$ independently with probability $p \in [0, 1]$, realized at $p = 2^{-k}$ as the all-$+1$ survival set of $k$ independent Rademacher fate vectors.
2. **Iterated thinning (`Discrepancy.iteratedThinningConst`, `Discrepancy.exists_iteratedThinning_kernel_zero`, `Discrepancy.exists_iteratedThinning_kernel`)**: assuming `Discrepancy.OnlineFisherPartialColoring`, for $N = n 2^k$ ($n \ge 1$, $0 < \delta < 1$) and vectors $v_i \in \mathbb{R}^D$ with $\lVert v_i \rVert_2 \le 1$, constructs a Markov kernel $\kappa$ taking a Bernoulli($2^{-k}$) subset $S \subseteq \mathrm{Fin}\,N$ to $Q \subseteq \mathrm{Fin}\,N$ with $\mathbb{E}|Q \cap S| \ge n(1 - \delta)$ and $\lVert n^{-1}\sum_{i \in Q} v_i - N^{-1}\sum_{i \in \mathrm{Fin}\,N} v_i \rVert_\infty \le (C_{\mathrm{thin}} / n)(k / \delta + \log(2n))$ where $C_{\mathrm{thin}} = 2\pi + C_{\mathrm{fc}}$, plus the unconditional $k = 0$ case.

**Main declarations**

- `Discrepancy.bernoulliSubsetMeasure`, `Discrepancy.bernoulliSubsetMeasure_def`, `Discrepancy.instIsProbabilityMeasureBernoulliSubsetMeasure`, `Discrepancy.bernoulliSubsetMeasure_singleton`, `Discrepancy.bernoulliSubsetMeasure_real_singleton`, `Discrepancy.bernoulliSubsetMeasure_real_mem`: independent Bernoulli subset probability measure on $\mathrm{Finset}\,(\mathrm{Fin}\,N)$.
- `Discrepancy.iteratedThinningConst`, `Discrepancy.iteratedThinningConst_def`, `Discrepancy.iteratedThinningConst_pos`, `Discrepancy.exists_iteratedThinning_kernel_zero`, `Discrepancy.exists_iteratedThinning_kernel`: iterated-thinning constant $2\pi + 2\pi / \log 2$ and randomized transference Markov kernel.

**Literature-linked results**

- *theorem, close match* — Overlap, mean-preservation, and discrepancy estimates for multi-round randomized iterated thinning of Bernoulli subsets. (8 declarations; Beck 1981; Bansal, Jiang, Singla & Sinha 2020; Bansal, Dadush, Garg & Lovett 2018)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Beck 1981](https://doi.org/10.1007/bf02579452), *Roth’s estimate of the discrepancy of integer sequences is nearly sharp*; [Bansal, Jiang, Singla & Sinha 2020](https://doi.org/10.1145/3357713.3384280), *Online vector balancing and geometric discrepancy*; [Bansal, Dadush, Garg & Lovett 2018](https://doi.org/10.1145/3188745.3188850), *The Gram-Schmidt walk: a cure for the Banaszczyk blues*


### The Komlós Conjecture, Finite-Type Equivalence, and Unconditional Special Cases

`PaperLib.Combinatorics.Discrepancy.KomlosConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/KomlosConjecture.lean) · 13 public theorems · 1 definitions · 283 lines

Flags: states conjecture(s)

This module defines the canonical open-conjecture predicate `Discrepancy.KomlosConjecture` (J. Komlós, 1981; J. Spencer, *Six standard deviations suffice*, Trans. Amer. Math. Soc. 289 (1985), 679–706; W. Banaszczyk, *Balancing vectors and Gaussian measures of $n$-dimensional convex bodies*, Random Structures Algorithms 12 (1998), 351–360) under standard Lean axioms, proves its equivalence to the arbitrary finite-type formulation over `[Fintype α] [Fintype ι]`, and establishes unconditional special cases, lower-bound sharpness at $K \ge 1$, and non-vacuity and separation witnesses on $\mathrm{Fin}\,2$.

**Main declarations**

- `Discrepancy.KomlosConjecture`, `Discrepancy.komlosConjecture_def`, `Discrepancy.komlosConjecture_iff`: canonical open-conjecture predicate and unfolding lemmas.
- `Discrepancy.komlos_fintype_of_forall_fin`, `Discrepancy.komlosConjecture_iff_fintype`: equivalence between the $\mathrm{Fin}\,n \to \mathrm{Fin}\,m \to \mathbb{R}$ and arbitrary `[Fintype α] [Fintype ι]` formulations.
- `Discrepancy.IsKomlosSeq.hasDiscrepancyAtMost_one_of_card_le_one`, `Discrepancy.IsKomlosSeq.hasDiscrepancyAtMost_one_of_subsingleton`, `Discrepancy.IsKomlosSeq.hasDiscrepancyAtMost_one_dim_one`: unconditional classical discrepancy bound $1$ for $n \le 1$ and $|\iota| \le 1$.
- `Discrepancy.not_forall_isKomlosSeq_hasDiscrepancyAtMost_lt_one`, `Discrepancy.komlosConjecture_bound_witness_ge_one`, `Discrepancy.KomlosConjecture.one_le_bound`, `Discrepancy.KomlosConjecture.exists_isBeckFialaBound`: sharpness $1 \le K$ and Beck--Fiala implication.
- `Discrepancy.exists_ne_zero_isKomlosSeq_hasDiscrepancyAtMost_one`, `Discrepancy.exists_isKomlosSeq_not_hasDiscrepancyAtMost_one`: positive and negative witnesses on $\mathrm{Fin}\,2 \to \mathrm{Fin}\,2 \to \mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Finite-type equivalence, monotonicity, and unconditional small-dimension and special-case bounds for the Komlós conjecture. (13 declarations; Spencer 1985; Banaszczyk 1998; Bansal, Dadush & Garg 2019)
- *conjecture, exact match* — Canonical open Komlós Conjecture asserting a universal constant K > 0 such that every finite sequence of Euclidean unit vectors admits a ±1 signed sum of l∞-norm at most K. (1 declaration; Spencer 1985; Banaszczyk 1998; Bansal, Dadush & Garg 2016)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*; [Banaszczyk 1998](https://doi.org/10.1002/(sici)1098-2418(199807)12:4<351::aid-rsa3>3.0.co;2-s), *Balancing vectors and Gaussian measures of n-dimensional convex bodies*; [Bansal, Dadush & Garg 2019](https://doi.org/10.1137/17m1126795), *An Algorithm for Komlós Conjecture Matching Banaszczyk's Bound*; [Bansal, Dadush & Garg 2016](https://doi.org/10.1109/focs.2016.89), *An Algorithm for Komlós Conjecture Matching Banaszczyk's Bound*


### Spencer Matrix Subset Coloring, Linear Discrepancy, and $p$-Weighted Discrepancy

`PaperLib.Combinatorics.Discrepancy.LinearDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/LinearDiscrepancy.lean) · 34 public theorems · 2 definitions · 959 lines

Flags: 2 formalization caveats

Given a real matrix $A \in [-1, 1]^{n \times m}$ and a target point $z \in [0, 1]^m$ in the continuous unit hypercube, the *linear discrepancy* problem of Lovász, Spencer, and Vesztergombi (1986) asks for an integral binary vertex $x \in \{0, 1\}^m$ minimizing the $\ell_\infty$ rounding error $\lVert A(z - x) \rVert_\infty$. Specializing to the constant target $z = p \cdot \mathbf{1}$ for $p \in [0, 1]$ yields the *$p$-weighted discrepancy* $\mathrm{wdisc}_p(A)$ of Doerr and Srivastav (2003) and its $n$-row extremal supremum $\mathrm{exwdisc}_p(n) = \sup_m \sup_{A \in [0, 1]^{n \times m}} \mathrm{wdisc}_p(A)$.

**Main declarations**

- `Discrepancy.exists_isSignVectorOn_abs_sum_mul_le_spencer`, `Discrepancy.exists_isSignVector_abs_mulVec_le_spencer`: Spencer $160\sqrt{n}$ real-matrix subset and global sign-vector balancing when $|Y| \le n$ (respectively $m \le n$).
- `Discrepancy.exists_mulVec_eq_card_floatingCoords_le`: rank–nullity hypercube reduction to at most $n$ floating coordinates with $A z' = A z$.
- `Discrepancy.exists_bitVec_abs_mulVec_sub_le_of_card_floatingCoords_le`, `Discrepancy.exists_bitVec_abs_mulVec_sub_le`, `Discrepancy.exists_bitVec_norm_mulVec_sub_le`: Lovász–Spencer–Vesztergombi $161\sqrt{n}$ linear discrepancy upper bound over $[0, 1]^m$.
- `Discrepancy.weightedMatrixDiscrepancy`, `Discrepancy.exists_weightedMatrixDiscrepancy_eq`, `Discrepancy.weightedMatrixDiscrepancy_one_sub`, `Discrepancy.weightedMatrixDiscrepancy_le_of_abs_le_one`: $p$-weighted matrix discrepancy $\mathrm{wdisc}_p(A)$, attainment, complement symmetry, and $161\sqrt{n}$ bound.
- `Discrepancy.maxWeightedDiscrepancy`, `Discrepancy.bddAbove_weightedMatrixDiscrepancy_set`, `Discrepancy.maxWeightedDiscrepancy_mono`, `Discrepancy.maxWeightedDiscrepancy_one_sub`, `Discrepancy.maxWeightedDiscrepancy_le_lsvConst_mul_sqrt`, `Discrepancy.exists_ge_one_maxWeightedDiscrepancy_le`: extremal $p$-weighted discrepancy $\mathrm{exwdisc}_p(n)$ and its uniform $O(\sqrt{n})$ upper bound.

**Literature-linked results**

- *theorem, exact match* — Iterated geometric upgrading from weighted partial coloring to Spencer matrix subset coloring, the Lovász-Spencer-Vesztergombi linear discrepancy theorem, and p-weighted discrepancy bounds. (34 declarations; Lovász, Spencer & Vesztergombi 1986; Doerr & Srivastav 2003; Spencer 1985)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Lovász, Spencer & Vesztergombi 1986](https://doi.org/10.1016/s0195-6698(86)80041-5), *Discrepancy of Set-systems and Matrices*; [Doerr & Srivastav 2003](https://doi.org/10.1017/s0963548303005662), *Multicolour Discrepancies*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*


### Marton's Transportation-Entropy Inequality on the Binary Hypercube

`PaperLib.Combinatorics.Discrepancy.MartonTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/MartonTransport.lean) · 71 public theorems · 10 definitions · 1,179 lines

Flags: 3 formalization caveats

This module develops Marton's discrete transportation-entropy inequality on $\{0, 1\}^m$ equipped with the Hamming metric and derives its two-distribution and Hamming-diameter consequences: finite probability distributions (`Discrepancy.IsProbDist`, `Discrepancy.uniformBoolDist`, `Discrepancy.finsetProbDist`), finite couplings and Markov gluing (`Discrepancy.IsCoupling`, `Discrepancy.IsCoupling.comp`), binary KL divergence and the Bernoulli Pinsker inequality (`Discrepancy.bernoulliKL`, `Discrepancy.two_mul_sub_half_sq_le_bernoulliKL`), KL divergence to uniform on $\mathrm{Fin}\,m \to \mathrm{Bool}$ and its `Fin.cons` chain rule (`Discrepancy.klUniform`, `Discrepancy.klUniform_succ`), Marton's transportation-entropy inequality (`Discrepancy.exists_isCoupling_sum_hammingDist_le`), two-distribution and Hamming-diameter corollaries (`Discrepancy.exists_mem_hammingDist_le_of_isProbDist`, `Discrepancy.exists_mem_hammingDist_ge_of_exp_le_card`), and witnesses on $\mathrm{Fin}\,2 \to \mathrm{Bool}$ and $\mathrm{Fin}\,4 \to \mathrm{Bool}$.

**Main declarations**

- `Discrepancy.IsProbDist`, `Discrepancy.uniformBoolDist`, `Discrepancy.finsetProbDist`: finite probability distributions, uniform binary hypercube law, and `Finset`-supported uniform distribution.
- `Discrepancy.IsCoupling`, `Discrepancy.IsCoupling.comp`, `Discrepancy.IsCoupling.sum_comp_hammingDist_le`: finite couplings, gluing composition, and expected Hamming distance triangle inequality.
- `Discrepancy.bernoulliKL`, `Discrepancy.two_mul_sub_half_sq_le_bernoulliKL`: binary relative entropy to $\mathrm{Bernoulli}(1/2)$ and the Bernoulli Pinsker inequality.
- `Discrepancy.klUniform`, `Discrepancy.klUniform_nonneg`, `Discrepancy.klUniform_finsetProbDist`, `Discrepancy.condTailFalse`, `Discrepancy.condTailTrue`, `Discrepancy.klUniform_succ`: KL divergence to uniform, subset evaluation, conditional tails, and chain rule under `Fin.cons`.
- `Discrepancy.bitCoupling`, `Discrepancy.exists_isCoupling_sum_hammingDist_le`: optimal $1$-bit coupling and Marton's transportation-entropy inequality on $\{0, 1\}^m$.
- `Discrepancy.exists_mem_hammingDist_le_of_isProbDist`, `Discrepancy.exists_mem_hammingDist_ge_of_exp_le_card`: two-distribution Hamming proximity and large-subset Hamming diameter lower bound.

**Literature-linked results**

- *theorem, exact match* — Markov gluing of finite couplings, inductive proof of Marton's discrete transportation-entropy inequality on {0, 1}^m, and two-distribution Hamming-diameter consequences. (71 declarations; Marton 1986; Marton 1996; Marton 1996)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Marton 1986](https://doi.org/10.1109/tit.1986.1057176), *A simple proof of the blowing-up lemma*; [Marton 1996](https://doi.org/10.1214/aop/1039639365), *Bounding d̄-distance by informational divergence: a method to prove measure concentration*; [Marton 1996](https://doi.org/10.1007/bf02249263), *A measure concentration inequality for contracting Markov chains*


### Online Fisher Partial Coloring via Cosine Ground-State Metropolis--Hastings

`PaperLib.Combinatorics.Discrepancy.OnlinePartialColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/OnlinePartialColoring.lean) · 7 public theorems · 15 definitions · 891 lines

Flags: 1 formalization caveat

Unconditional proof of `Discrepancy.OnlineFisherPartialColoring` via the tensorized Dirichlet cosine ground-state measure on $[-T/2, T/2]^D$, the $L^2$ total-variation shift bound (`PaperLib.Combinatorics.Discrepancy.CosineGroundMeasure`), and a Metropolis--Hastings online sign-accepting Markov walk.

**Main definitions**

- `PaperLib.Discrepancy.acceptPred`, `PaperLib.Discrepancy.metropolisStep`, `PaperLib.Discrepancy.walkState`: Metropolis--Hastings acceptance rule, transition step, and online walk.

**Main results**

- `PaperLib.Discrepancy.cosineCubeMeasure_map_metropolisStep`, `PaperLib.Discrepancy.metropolis_reject_prob_le`, `PaperLib.Discrepancy.onlineFisherPartialColoring`: stationarity, rejection bound, and main theorem.

**Literature-linked results**

- *theorem, close match* — Prefix-sum confinement, discard-probability bounds via L² total-variation shift estimates, and unconditional construction of the online Fisher partial-coloring Markov kernel. (7 declarations; Hastings 1970; Bansal, Jiang, Singla & Sinha 2020; Otto & Villani 2000)

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Hastings 1970](https://doi.org/10.1093/biomet/57.1.97), *Monte Carlo Sampling Methods Using Markov Chains and Their Applications*; [Bansal, Jiang, Singla & Sinha 2020](https://doi.org/10.1145/3357713.3384280), *Online vector balancing and geometric discrepancy*; [Stam 1959](https://doi.org/10.1016/s0019-9958(59)90348-1), *Some inequalities satisfied by the quantities of information of Fisher and Shannon*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*


### Stochastic Online Vector Balancing, Arrival Filtrations, and Prefix Crossings

`PaperLib.Combinatorics.Discrepancy.OnlineVectorBalancing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/OnlineVectorBalancing.lean) · 66 public theorems · 11 definitions · 1,009 lines

This module develops the deterministic prefix-sum combinatorics and measure-theoretic stochastic foundations of online vector balancing over $\mathbb{R}^n$: prefix inner products and supports, unit-step upward crossings, arrival filtrations, stochastic online sign algorithms, future-block independence, horizon tail restriction, causal Borel policies, and optimal expected online discrepancy.

**Main definitions**

- `PaperLib.Discrepancy.prefixInner`, `PaperLib.Discrepancy.prefixSupport`: truncated prefix inner products and truncated prefix supports.
- `PaperLib.Discrepancy.onlineFiltration`, `PaperLib.Discrepancy.IsOnlineAlgorithm`: arrival filtrations and adapted stochastic online sign-balancing algorithms.
- `PaperLib.Discrepancy.onlinePrefixDiscrepancy`, `PaperLib.Discrepancy.terminalDiscrepancy`, `PaperLib.Discrepancy.optimalExpectedOnlineDiscrepancy`: online prefix discrepancy, terminal discrepancy, and optimal expected online discrepancy.
- `PaperLib.Discrepancy.diagonalStepMeasure`: uniform two-point benchmark arrival law on $\mathbb{R}^2$.

**Main results**

- `PaperLib.Discrepancy.abs_prefixInner_sub_le_two_mul_card`: binary sign-difference support bound for prefix inner products.
- `PaperLib.Discrepancy.ceil_add_floor_le_ceil`, `PaperLib.Discrepancy.natCeil_add_natFloor_le_natCeil`, `PaperLib.Discrepancy.exists_strictMono_upward_steps`: ceiling-floor subadditivity and unit-step upward crossings for integer walks.
- `PaperLib.Discrepancy.IsOnlineAlgorithm.map_future`, `PaperLib.Discrepancy.IsOnlineAlgorithm.indep_future`, `PaperLib.Discrepancy.IsOnlineAlgorithm.dropPrefix`, `PaperLib.Discrepancy.IsOnlineAlgorithm.ofCausalPolicy`: future-block distribution, future independence, horizon tail restriction, and causal Borel policy realization.
- `PaperLib.Discrepancy.terminalDiscrepancy_le_onlinePrefixDiscrepancy`, `PaperLib.Discrepancy.onlinePrefixDiscrepancy_le_iff`, `PaperLib.Discrepancy.Measurable.onlinePrefixDiscrepancy`, `PaperLib.Discrepancy.IsOnlineAlgorithm.integrable_onlinePrefixDiscrepancy`: discrepancy ordering, prefix-inner characterization, measurability, and integrability.
- `PaperLib.Discrepancy.optimalExpectedOnlineDiscrepancy_le_integral`, `PaperLib.Discrepancy.mul_le_optimalExpectedOnlineDiscrepancy`, `PaperLib.Discrepancy.one_le_optimalExpectedOnlineDiscrepancy_diagonalStepMeasure`, `PaperLib.Discrepancy.optimalExpectedOnlineDiscrepancy_diagonalStepMeasure_le_two`: witness upper bounds, Markov lower bounds, and the $\mathbb{R}^2$ two-step benchmark.

**Literature-linked results**

- *theorem, related* — Supporting lemmas for Stochastic Online Vector Balancing, Arrival Filtrations, and Prefix Crossings. (25 declarations; Spencer 1985; Lovett & Meka 2015; Bansal, Jiang, Singla & Sinha 2020)
- *theorem, related* — Supporting lemmas for Stochastic Online Vector Balancing, Arrival Filtrations, and Prefix Crossings. (21 declarations; Spencer 1985; Lovett & Meka 2015; Bansal, Jiang, Singla & Sinha 2020)
- *theorem, related* — Theorems proved under standard Lean axioms in Stochastic Online Vector Balancing, Arrival Filtrations, and Prefix Crossings. (20 declarations; Spencer 1985; Lovett & Meka 2015; Bansal, Jiang, Singla & Sinha 2020)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*; [Lovett & Meka 2015](https://doi.org/10.1137/130929400), *Constructive Discrepancy Minimization by Walking on the Edges*; [Bansal, Jiang, Singla & Sinha 2020](https://doi.org/10.1145/3357713.3384280), *Online vector balancing and geometric discrepancy*


### Finite Empirical Shannon Entropy and Matoušek–Spencer Partial Coloring

`PaperLib.Combinatorics.Discrepancy.PartialColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/PartialColoring.lean) · 39 public theorems · 3 definitions · 1,424 lines

Flags: 3 formalization caveats

This module develops finite empirical Shannon entropy over uniform finite probability spaces and proves the Matoušek–Spencer entropy partial-coloring theorem across all positive threshold scales, together with its large-deviation specialization and `Finset`-supported corollaries.

**Main declarations**

- `Discrepancy.uniformEntropy`, `Discrepancy.uniformEntropy_nonneg`, `Discrepancy.uniformEntropy_le_sum_log_of_sum_le`, `Discrepancy.uniformEntropy_pi_le`, `Discrepancy.exists_card_fiber_ge_mul_exp_neg_uniformEntropy`: empirical Shannon entropy of a map from a finite domain, Gibbs–Kraft inequality, product subadditivity, and collision lower bound.
- `Discrepancy.partialColoringGauge`, `Discrepancy.partialColoringGauge_antitoneOn`: Matoušek–Spencer entropy gauge and decreasing monotonicity on $(0, \infty)$.
- `Discrepancy.discrepancyBucket`, `Discrepancy.uniformEntropy_discrepancyBucket_le`: integer discrepancy bucket and uniform Rademacher bucket-entropy bound.
- `Discrepancy.card_hammingBall_lt_div_ten`, `Discrepancy.exists_partial_coloring_of_sum_gauge_le`, `Discrepancy.exists_partial_coloring_of_sum_exp_le`, `Discrepancy.exists_partial_coloring_on_finset_of_sum_gauge_le`, `Discrepancy.exists_partial_coloring_on_finset_of_sum_exp_le`: Matoušek–Spencer partial coloring theorems over `[Fintype α]` and arbitrary finite subsets `X : Finset α`.

**Literature-linked results**

- *theorem, exact match* — Gibbs-Kraft and subadditivity bounds for uniform empirical entropy, single-bucket Rademacher entropy estimates, Hamming-ball volume bounds, and the Matoušek-Spencer partial coloring theorem. (39 declarations; Spencer 1985; Matoušek 1995; Beck 1981)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*; [Matoušek 1995](https://doi.org/10.1007/bf02574066), *Tight upper bounds for the discrepancy of half-spaces*; [Beck 1981](https://doi.org/10.1007/bf02579452), *Roth’s estimate of the discrepancy of integer sequences is nearly sharp*


### Symmetric Polar Bodies, Coordinate Steiner Symmetrization, and Volume-Product Bounds

`PaperLib.Combinatorics.Discrepancy.PolarVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/PolarVolume.lean) · 39 public theorems · 6 definitions · 1,173 lines

This module develops the geometric and measure-theoretic prerequisites for the Gluskin--Giannopoulos--Rothvoss convex-body fractional partial coloring theorem:

1. **Polar bodies, coordinate sign-flips, and coordinate sections** (`Discrepancy.polarBody`, `Discrepancy.flipCoord`, `Discrepancy.coordZeroExtend`, `Discrepancy.coordSection`): closedness, convexity, $0$-symmetry, compactness when the primal $0$-symmetric body has positive Lebesgue volume, and stability of coordinate sections under convexity, compactness, and $0$-symmetry.
2. **Coordinate Steiner symmetrization and volume-product bound** (`Discrepancy.coordSteiner`, `Discrepancy.volume_real_le_two_pow_mul_volume_real_coordSection`, `Discrepancy.volume_real_mul_volume_real_polarBody_le_pi`, `Discrepancy.volume_real_mul_volume_real_polarBody_le`): algebraic coordinate Steiner symmetrization, preservation of convexity, compactness, $0$-symmetry, and Lebesgue volume, the Meyer--Pajor / Campi--Gronchi monotonicity of polar volume, the coordinate-section volume lower bound $\mathrm{vol}(K) \le 2^m \mathrm{vol}(K_J)$, and the Ball--Pajor Prékopa--Leindler proof of $\mathrm{vol}(L)\,\mathrm{vol}(L^\circ) \le (2 \pi e / d)^d \le (16 e / d)^d$.

**Main declarations**

- `Discrepancy.polarBody`, `Discrepancy.polarBody_def`, `Discrepancy.mem_polarBody_iff`, `Discrepancy.isCompact_polarBody`: polar body $K^\circ$ and its compactness.
- `Discrepancy.coordSteiner`, `Discrepancy.volume_coordSteiner`, `Discrepancy.volume_polarBody_le_coordSteiner`: coordinate Steiner symmetrization and polar monotonicity.
- `Discrepancy.coordZeroExtend`, `Discrepancy.coordSection`, `Discrepancy.volume_real_le_two_pow_mul_volume_real_coordSection`, `Discrepancy.pow_le_volume_real_coordSection`: coordinate sections and their volume lower bounds.
- `Discrepancy.volume_real_mul_volume_real_polarBody_le_pi`, `Discrepancy.volume_real_mul_volume_real_polarBody_le`, `Discrepancy.volume_real_mul_volume_real_polarBody_fintype_le`: symmetric polar volume-product upper bounds.

**Literature-linked results**

- *theorem, exact match* — Coordinate-section volume lower bounds, volume preservation under Steiner symmetrization, and the Ball-Pajor symmetric polar volume-product upper bound. (39 declarations; Ball & Pajor 1990; Lutwak & Zhang 1997; Bourgain & Milman 1987)

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Ball & Pajor 1990](https://doi.org/10.1090/s0002-9939-1990-1019270-8), *Convex bodies with few faces*; [Lutwak & Zhang 1997](https://doi.org/10.4310/jdg/1214460036), *Blaschke-Santaló inequalities*; [Bourgain & Milman 1987](https://doi.org/10.1007/bf01388911), *New volume ratio properties for convex symmetric bodies in ℝⁿ*


### Spectral Sampling Probability Distributions and SDP Covariance Lemmas

`PaperLib.Combinatorics.Discrepancy.SdpCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/SdpCovariance.lean) · 38 public theorems · 3 definitions · 950 lines

Flags: 1 formalization caveat

This module constructs the discrete spectral sampling probability mass function associated with a nonzero positive semidefinite matrix $U \in \mathbb{R}^{\iota \times \iota}$ and derives the Bansal--Jiang covariance existence theorems under standard Lean axioms.

**Main declarations**

- `Discrepancy.tsum_map_ofFintype`, `Discrepancy.integral_eq_tsum_of_support_finite`: finite-type `PMF.map` expectation transfer and finite-support Bochner integral identity.
- `Discrepancy.spectralWeights`, `Discrepancy.spectralSignedVec`, `Discrepancy.spectralSamplingPMF`: spectral sampling weights, signed eigenvectors, and pushforward `PMF` on $\mathbb{R}^\iota$.
- `Discrepancy.spectralSamplingPMF_unit_norm`, `Discrepancy.spectralSamplingPMF_mem_orthogonal`, `Discrepancy.spectralSamplingPMF_mean_zero_tsum`, `Discrepancy.spectralSamplingPMF_second_moment_eq`, `Discrepancy.spectralSamplingPMF_coord_cov_le`, `Discrepancy.spectralSamplingPMF_row_cov_le`: support geometry, zero mean, exact second-moment matrix formula, and coordinate/row-group covariance inequalities.
- `Discrepancy.exists_pmf_covariance_diag_dom`, `Discrepancy.exists_pmf_covariance_diag_dom_integral`, `Discrepancy.exists_pmf_covariance_tenth`, `Discrepancy.exists_pmf_covariance_tenth_integral`: general budget and tenth-space covariance distribution existence theorems.
- `Discrepancy.not_exists_unit_mem_orthogonal_top`, `Discrepancy.not_exists_pmf_unit_mem_orthogonal_top`, `Discrepancy.not_finrank_top_le_card_div_ten`, `Discrepancy.exists_pmf_covariance_tenth_nonvacuous_witness`: sharpness obstructions and non-vacuity witness on $\mathrm{Fin}\,10$.

**Literature-linked results**

- *theorem, close match* — Finite-sum and Bochner-integral expectation identities and diagonal-dominance covariance inequalities for spectral sampling distributions. (38 declarations; Bansal 2010; Bansal, Dadush & Garg 2016; Bansal, Dadush, Garg & Lovett 2018)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Bansal 2010](https://doi.org/10.1109/focs.2010.7), *Constructive Algorithms for Discrepancy Minimization*; [Bansal, Dadush & Garg 2016](https://doi.org/10.1109/focs.2016.89), *An Algorithm for Komlós Conjecture Matching Banaszczyk's Bound*; [Bansal, Dadush, Garg & Lovett 2018](https://doi.org/10.1145/3188745.3188850), *The Gram-Schmidt walk: a cure for the Banaszczyk blues*


### SDP Covariance Matrix Existence with Diagonal-Dominance Constraints

`PaperLib.Combinatorics.Discrepancy.SdpMatrixExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/SdpMatrixExistence.lean) · 18 public theorems · 1 definitions · 1,153 lines

This module proves the Bansal--Jiang semidefinite programming (SDP) covariance matrix existence theorem under standard Lean axioms, combining spectral truncation on positive semidefinite dual multipliers, orthogonal projection matrices on `EuclideanSpace ℝ ι`, and Hahn--Banach separation in finite-dimensional product spaces.

**Main declarations**

- `Discrepancy.posSemidef_sq_entry_le_mul_diag`: Cauchy--Schwarz entry bound for real PSD matrices.
- `Discrepancy.exists_badSubspace_psd_bound`: spectral bad-subspace bound for normalized PSD matrices.
- `Discrepancy.exists_pullback_badSubspace_psd_bound`: pullback of the spectral bad-subspace bound along a linear map $E : \mathbb{R}^{\tau \times \iota}$.
- `Discrepancy.projMatrix`: matrix representation of the orthogonal projection onto a submodule of `EuclideanSpace ℝ ι`.
- `Discrepancy.exists_psdMatrix_diag_dom`: main Bansal--Jiang SDP covariance matrix existence theorem.
- `Discrepancy.trace_le_card_sub_finrank_of_annihilates`, `Discrepancy.not_exists_psdMatrix_diag_dom_top`, `Discrepancy.exists_psdMatrix_diag_dom_nonvacuous_witness`: trace sharpness bound, `W = ⊤` impossibility, and concrete non-vacuity witness.

**Literature-linked results**

- *theorem, close match* — Positive semidefinite Cauchy-Schwarz bounds, spectral bad-subspace dimension estimates, and Hahn-Banach separation existence of diagonally dominated SDP covariance matrices. (18 declarations; Bansal 2010; Bansal, Dadush & Garg 2016; Bansal, Dadush & Garg 2019)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Bansal 2010](https://doi.org/10.1109/focs.2010.7), *Constructive Algorithms for Discrepancy Minimization*; [Bansal, Dadush & Garg 2016](https://doi.org/10.1109/focs.2016.89), *An Algorithm for Komlós Conjecture Matching Banaszczyk's Bound*; [Weaver 2003](https://doi.org/10.1016/s0012-365x(03)00253-x), *The Kadison–Singer problem in discrepancy theory*; [Bansal, Dadush & Garg 2019](https://doi.org/10.1137/17m1126795), *An Algorithm for Komlós Conjecture Matching Banaszczyk's Bound*


### Self-Balancing Walk for Online Vector Balancing

`PaperLib.Combinatorics.Discrepancy.SelfBalancingWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/SelfBalancingWalk.lean) · 50 public theorems · 17 definitions · 1,456 lines

Flags: 2 formalization caveats

This module formalizes the self-balancing walk algorithm for online Komlós vector balancing and its potential-based martingale analysis (`[ALS21]` / `[LSS22]`):

1. **Real scalar clipping and two-point step distribution (`Discrepancy.clipReal`, `Discrepancy.selfBalancingStepPMF`)**: symmetric interval clipping $z \mapsto \max(-c, \min(c, z))$ and the two-point sign distribution on `Bool` with bias parameter $\delta \in \mathbb{R}$.
2. **Self-balancing walk distribution (`Discrepancy.selfBalancingWalkPrefixPMF`, `Discrepancy.selfBalancingWalkBoolPMF`, `Discrepancy.selfBalancingWalkPMF`)**: inductive prefix `PMF` construction on $\mathrm{Fin}\,t \to \mathrm{Bool}$, Boolean and real sign-vector walk distributions, and unconditional sign-vector support (`Discrepancy.selfBalancingWalk_ae_isSignVector`).
3. **Exact operation count (`Discrepancy.selfBalancingWalkOps`)**: step-by-step arithmetic operation count and input-sparsity bound `Discrepancy.selfBalancingWalkOps_le` ($6\,\mathrm{nnz}(w) + 4n$).
4. **Two-point Hoeffding inequality (`Discrepancy.two_point_hoeffding_le`)**: sharp quadratic exponential moment bound $((1 - \delta)/2) e^u + ((1 + \delta)/2) e^{-u} \le \exp(-\delta u + u^2 / 2)$ for all $|\delta| \le 1$ and $u \in \mathbb{R}$.
5. **Stopped exponential potential supermartingale (`Discrepancy.stoppedExp`, `Discrepancy.sum_selfBalancingWalk_stoppedExp_le`)**: backward-updated test vector potential $\Phi_t$ proving $\mathbb{E}[\exp(\lambda \langle S_n, \theta \rangle)\,\mathbf{1}_{G_n}] \le \exp(\lambda^2 c \|\theta\|_2^2 / 2)$ whenever $c \ge 1$ and $\|w_t\|_2 \le 1$.
6. **High-probability online Komlós balancing (`Discrepancy.selfBalancingWalk_discrepancy_prob_ge`, `Discrepancy.selfBalancingWalk_matrix_prob_ge`)**: with $c = 4\log(400n + 4)$, the self-balancing walk outputs a sign vector $\varepsilon \in \{-1, 1\}^n$ with $\|\sum_t \varepsilon_t w_t\|_\infty \le 4\sqrt{\log(400m + 4)\log(400n + 4)}$ with probability at least $99/100$, together with matrix specializations and a concrete non-vacuity witness on $\mathrm{Fin}\,2 \times \mathrm{Fin}\,4$.

**Main declarations**

- `Discrepancy.clipReal`, `Discrepancy.abs_clipReal_le`, `Discrepancy.clipReal_eq_self`, `Discrepancy.abs_clipReal_one_le`: symmetric clipping on $\mathbb{R}$.
- `Discrepancy.selfBalancingWalkPrefixPMF`, `Discrepancy.selfBalancingWalkBoolPMF`, `Discrepancy.selfBalancingWalkPMF`, `Discrepancy.selfBalancingWalk_ae_isSignVector`: self-balancing walk `PMF` construction and hypercube sign-vector support.
- `Discrepancy.selfBalancingWalkOps`, `Discrepancy.selfBalancingWalkOps_le`: exact arithmetic operation count and $6\,\mathrm{nnz}(w) + 4n$ bound.
- `Discrepancy.two_point_hoeffding_le`: two-point Hoeffding exponential inequality.
- `Discrepancy.stoppedExp`, `Discrepancy.sum_selfBalancingWalk_stoppedExp_le`: stopped exponential potential supermartingale inequality.
- `Discrepancy.selfBalancingWalk_discrepancy_prob_ge`, `Discrepancy.selfBalancingWalk_matrix_prob_ge`, `Discrepancy.selfBalancingWalk_scaledMatrix_prob_ge`, `Discrepancy.selfBalancingWalkWitnessMatrix`: main $99/100$ high-probability Komlós discrepancy theorem, matrix specializations, and $\mathrm{Fin}\,2 \times \mathrm{Fin}\,4$ non-vacuity witness.

**Literature-linked results**

- *theorem, exact match* — Two-point Hoeffding inequalities, supermartingale bounds for the hyperbolic-cosine potential, and high-probability discrepancy guarantees for the self-balancing walk. (50 declarations; Alweiss, Liu & Sawhney 2021; Alweiss, Liu & Sawhney 2024; Bansal, Jiang, Singla & Sinha 2020)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Alweiss, Liu & Sawhney 2021](https://doi.org/10.1145/3406325.3450994), *Discrepancy minimization via a self-balancing walk*; [Alweiss, Liu & Sawhney 2024](https://doi.org/10.1137/21m1442450), *Discrepancy Minimization via a Self-Balancing Walk*; [Bansal, Jiang, Singla & Sinha 2020](https://doi.org/10.1145/3357713.3384280), *Online vector balancing and geometric discrepancy*


### Semidefinite Relaxation and Vector Balancing for Prefix Komlós Discrepancy

`PaperLib.Combinatorics.Discrepancy.SemidefiniteRelaxation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/SemidefiniteRelaxation.lean) · 67 public theorems · 4 definitions · 820 lines

This module develops the Euclidean vector-balancing semidefinite programming (SDP) relaxation of online prefix discrepancy on `EuclideanSpace ℝ (Fin d)` together with isometric dimension reduction, sphere-product compactness, orthogonal-basis $\sqrt{n}$ Komlós balancing, rank-one combinatorial sign embeddings, and inductive greedy one-dimensional sign balancing. All constructions and theorems are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Discrepancy.IsSdpPrefixSolution`: unit-norm vector assignment `w : Fin n → EuclideanSpace ℝ (Fin d)` bounding every coordinate-prefix vector sum `∑ j ∈ Finset.Iic k, v j i • w j` in Euclidean norm by `C`.
- `PaperLib.Discrepancy.HasSdpPrefixDiscrepancyAtMost`: existence of an SDP prefix discrepancy solution for `v : Fin n → Fin m → ℝ` in dimension `d` with bound `C`.
- `PaperLib.Discrepancy.greedyPrefixSum`, `PaperLib.Discrepancy.greedyPrefixSign`: inductive one-dimensional greedy signed prefix sums and sign choices `∈ {-1, 1}`.

**Main results**

- `PaperLib.Discrepancy.HasSdpPrefixDiscrepancyAtMost.mono_dim`, `PaperLib.Discrepancy.HasSdpPrefixDiscrepancyAtMost.to_horizon`: dimension monotonicity and unconditional dimension reduction from any ambient dimension `d` to the horizon `n`.
- `PaperLib.Discrepancy.isClosed_setOf_isSdpPrefixSolution`, `PaperLib.Discrepancy.isCompact_setOf_isSdpPrefixSolution`, `PaperLib.Discrepancy.hasSdpPrefixDiscrepancyAtMost_of_forall_pos_add`, `PaperLib.Discrepancy.hasSdpPrefixDiscrepancyAtMost_of_forall_pos_mul`: closedness and compactness inside the product of unit spheres $(\mathbb{S}^{d-1})^{[n]}$ and additive/multiplicative perturbation limit theorems.
- `PaperLib.Discrepancy.norm_sq_prefixSum_single`, `PaperLib.Discrepancy.IsKomlosSeq.isSdpPrefixSolution_single`, `PaperLib.Discrepancy.IsKomlosSeq.hasSdpPrefixDiscrepancyAtMost_sqrt`: exact Pythagorean identity for the standard orthonormal basis and the unconditional $\sqrt{n}$ SDP prefix bound for every Komlós sequence.
- `PaperLib.Discrepancy.greedyPrefixSum_sq_le_sum_sq`, `PaperLib.Discrepancy.abs_greedyPrefixSum_le`, `PaperLib.Discrepancy.exists_isSignVector_abs_prefixSum_le`, `PaperLib.Discrepancy.hasPrefixDiscrepancyAtMost_of_abs_le_of_subsingleton`, `PaperLib.Discrepancy.IsKomlosSeq.hasSdpPrefixDiscrepancyAtMost_one`: quadratic and uniform bounds for greedy 1D sign balancing and exact bound `1` when `m ≤ 1` or `n ≤ 1`.

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*


### Combinatorial Set-System, Subset, and Hereditary Discrepancy

`PaperLib.Combinatorics.Discrepancy.SetSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/SetSystem.lean) · 70 public theorems · 8 definitions · 846 lines

Flags: 3 formalization caveats

This module develops partial sign vectors, subset-supported sign vectors, combinatorial set-system discrepancy, subset discrepancy, hereditary discrepancy, and iterated partial-to-full coloring combinators over general index types.

**Main declarations**

- `Discrepancy.IsPartialSignVector`, `Discrepancy.IsSignVectorOn`, `Discrepancy.extendFromSet`: partial sign vectors in $\{-1, 0, 1\}^\alpha$, subset-supported sign vectors on $X \subseteq \alpha$, and extension outside $X$.
- `Discrepancy.IsSignVector.isPartialSignVector_half_sub`, `Discrepancy.IsSignVector.abs_half_sub_eq_one_iff_ne`, `Discrepancy.IsSignVectorOn.sum_of_pairwiseDisjoint`: half-difference partial colorings and disjoint-partition gluing of subset sign vectors.
- `Discrepancy.HasSetDiscrepancyAtMost`, `Discrepancy.setDiscrepancy`, `Discrepancy.HasSubsetDiscrepancyAtMost`, `Discrepancy.subsetDiscrepancy`, `Discrepancy.hereditaryDiscrepancy`: combinatorial discrepancy, subset discrepancy, and hereditary discrepancy of a set family $\mathcal{A} \subseteq \mathrm{Finset}\,\alpha$.
- `Discrepancy.hasSetDiscrepancyAtMost_setDiscrepancy`, `Discrepancy.hasSubsetDiscrepancyAtMost_subsetDiscrepancy`, `Discrepancy.subsetDiscrepancy_univ`, `Discrepancy.setDiscrepancy_le_hereditaryDiscrepancy`, `Discrepancy.hereditaryDiscrepancy_le_iff`: finite-choice attainment, full-set reduction, and supremum characterization.
- `Discrepancy.hasSubsetDiscrepancyAtMost_of_partial_coloring`, `Discrepancy.hasSubsetDiscrepancyAtMost_of_partial_coloring_threshold`: iterated partial-coloring upgrading theorems.

**Literature-linked results**

- *theorem, close match* — Monotonicity, finite infimum attainment, hereditary upper bounds, and iterated partial-to-full coloring combinators for finite set systems. (70 declarations; Lovász, Spencer & Vesztergombi 1986; Spencer 1985; Beck & Fiala 1981)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Lovász, Spencer & Vesztergombi 1986](https://doi.org/10.1016/s0195-6698(86)80041-5), *Discrepancy of Set-systems and Matrices*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*; [Beck & Fiala 1981](https://doi.org/10.1016/0166-218x(81)90022-6), *“Integer-making” theorems*


### Sparse Binary Indicator Vectors, Uniform Subset Measures, and Martingale Concentration

`PaperLib.Combinatorics.Discrepancy.SparseBinary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/SparseBinary.lean) · 41 public theorems · 4 definitions · 1,138 lines

Flags: 1 formalization caveat

Probability distributions and exact combinatorial moment identities for $d$-sparse $\{0, 1\}^n$ indicator vectors and random $n \times T$ sparse binary matrices, together with the offline row-sum parity lower bound and the Rademacher row-martingale maximal Bernstein inequality.

**Main definitions**

- `PaperLib.Discrepancy.sparseBinaryVec`: indicator vector $\mathbf{1}_S \in \{0, 1\}^n$ of a subset $S \subseteq \mathrm{Fin}\,n$.
- `PaperLib.Discrepancy.uniformSparseBinaryMeasure`: uniform probability measure on the $\binom{n}{d}$ $d$-sparse binary indicator vectors in $\mathbb{R}^n$ when $d \le n$.
- `PaperLib.Discrepancy.sparseBinaryMatrixMeasure`: probability distribution on $n \times T$ real matrices with i.i.d. columns distributed as `PaperLib.Discrepancy.uniformSparseBinaryMeasure n d`.

**Main results**

- `PaperLib.Discrepancy.measurePreserving_transpose_sparseBinaryMatrixMeasure`, `PaperLib.Discrepancy.measurePreserving_cols_sparseBinaryMatrixMeasure`, `PaperLib.Discrepancy.iIndepFun_col_sparseBinaryMatrixMeasure`: column-law preservation and mutual independence of columns.
- `PaperLib.Discrepancy.uniformSparseBinaryMeasure_real_coord_eq_one`, `PaperLib.Discrepancy.uniformSparseBinaryMeasure_real_pair_eq_one`, `PaperLib.Discrepancy.uniformSparseBinaryMeasure_real_disjoint`, `PaperLib.Discrepancy.uniformSparseBinaryMeasure_real_inter_subset`, `PaperLib.Discrepancy.uniformSparseBinaryMeasure_real_hit_mem_sdiff`, `PaperLib.Discrepancy.uniformSparseBinaryMeasure_real_unique_pair_hit`: exact hypergeometric inclusion, disjointness, union, and unique-pair-hit formulas.
- `PaperLib.Discrepancy.sparseBinaryMatrixMeasure_real_forall_sign_norm_ge_one`, `PaperLib.Discrepancy.sparseBinaryMatrix_rademacher_maximal_bernstein`, `PaperLib.Discrepancy.sparseBinary_benchmark_four_four_two`: offline row-sum parity lower bound, Rademacher row-martingale maximal Bernstein inequality, and concrete $(4, 4, 2)$ benchmark.

**Literature-linked results**

- *theorem, related* — Supporting lemmas for Sparse Binary Indicator Vectors, Uniform Subset Measures, and Martingale Concentration. (14 declarations; Bansal, Jiang, Singla & Sinha 2020; Bansal, Jiang, Meka et al. 2021; Spencer 1985)
- *theorem, related* — Theorems proved under standard Lean axioms in Sparse Binary Indicator Vectors, Uniform Subset Measures, and Martingale Concentration. (25 declarations; Bansal, Jiang, Singla & Sinha 2020; Bansal, Jiang, Meka et al. 2021; Spencer 1985)
- *theorem, related* — Theorems proved under standard Lean axioms in Sparse Binary Indicator Vectors, Uniform Subset Measures, and Martingale Concentration. (2 declarations; Bansal, Jiang, Singla & Sinha 2020; Bansal, Jiang, Meka et al. 2021; Spencer 1985)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Bansal, Jiang, Singla & Sinha 2020](https://doi.org/10.1145/3357713.3384280), *Online vector balancing and geometric discrepancy*; [Bansal, Jiang, Meka et al. 2021](https://doi.org/10.1137/1.9781611976465.169), *Online Discrepancy Minimization for Stochastic Arrivals*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*


### Altschuler--Tikhomirov Sparse Online Balancing Conjecture and Regime Dichotomy

`PaperLib.Combinatorics.Discrepancy.SparseOnlineConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/SparseOnlineConjecture.lean) · 8 public theorems · 1 definitions · 216 lines

Flags: states conjecture(s)

This module defines the paper-independent open conjecture `PaperLib.Discrepancy.SparseOnlineBalancingConjecture` and proves elementary iterated-logarithm bounds together with the conditional regime dichotomy.

**Main definitions**

- `PaperLib.Discrepancy.SparseOnlineBalancingConjecture`: open conjecture asserting $\mathrm{ondisc}(\mu_d, n) = \Theta(\max(\sqrt{d}, \log\log n))$ uniformly for $2 \le d \le n / 2$ and sufficiently large $n$.
- `PaperLib.Discrepancy.sparseOnlineBalancingConjecture_def`, `PaperLib.Discrepancy.sparseOnlineBalancingConjecture_iff`: definitional and `@[grind =]` unfolding lemmas for `PaperLib.Discrepancy.SparseOnlineBalancingConjecture`.

**Main results**

- `PaperLib.Discrepancy.one_lt_log_log_of_sixteen_le`, `PaperLib.Discrepancy.four_le_sq_div_log_of_one_lt`, `PaperLib.Discrepancy.four_le_ultraSparseThreshold_of_sixteen_le`: elementary iterated-logarithm bounds showing $\log\log n > 1$ and $4 \le (\log\log n)^2 / \log\log\log n$ for all $n \ge 16$.
- `PaperLib.Discrepancy.SparseOnlineBalancingConjecture.exists_ultraSparse_bounds`, `PaperLib.Discrepancy.SparseOnlineBalancingConjecture.exists_moderatelySparse_bounds`, `PaperLib.Discrepancy.SparseOnlineBalancingConjecture.tendsto_div_sqrt_atTop`: conditional regime dichotomy and fixed-sparsity divergence consequences of the conjecture.

**Literature-linked results**

- *conjecture, close match* — Altschuler-Tikhomirov conjecture on online vector balancing for sparse binary arrivals. (1 declaration; Bansal, Jiang, Singla & Sinha 2020; Bansal, Jiang, Meka et al. 2021; Spencer 1985)
- *theorem, close match* — Supporting lemmas for Altschuler--Tikhomirov Sparse Online Balancing Conjecture and Regime Dichotomy. (2 declarations; Bansal, Jiang, Singla & Sinha 2020; Bansal, Jiang, Meka et al. 2021; Spencer 1985)
- *theorem, close match* — Theorems proved under standard Lean axioms in Altschuler--Tikhomirov Sparse Online Balancing Conjecture and Regime Dichotomy. (6 declarations; Bansal, Jiang, Singla & Sinha 2020; Bansal, Jiang, Meka et al. 2021; Spencer 1985)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Bansal, Jiang, Singla & Sinha 2020](https://doi.org/10.1145/3357713.3384280), *Online vector balancing and geometric discrepancy*; [Bansal, Jiang, Meka et al. 2021](https://doi.org/10.1137/1.9781611976465.169), *Online Discrepancy Minimization for Stochastic Arrivals*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*


### Spencer's Six-Standard-Deviations Discrepancy Theorem

`PaperLib.Combinatorics.Discrepancy.Spencer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/Spencer.lean) · 16 public theorems · 2 definitions · 954 lines

This module proves Spencer's $O(\sqrt{T})$ discrepancy theorem for both finite set systems and signed $\{-1, 1\}$ vector families, building on the Matoušek--Spencer entropy partial-coloring theorem (`PaperLib.Combinatorics.Discrepancy.PartialColoring`), the iterated partial-to-full coloring combinator (`PaperLib.Combinatorics.Discrepancy.SetSystem`), and the Beck--Spencer fractional hypercube rounding machinery (`PaperLib.Combinatorics.Discrepancy.BeckSpencer`).

**Main declarations**

- `Discrepancy.spencerSetConst`, `Discrepancy.spencerSetConst_def`, `Discrepancy.spencerSetConst_pos`, `Discrepancy.spencerSetConst_nonneg`, `Discrepancy.spencerVecConst`, `Discrepancy.spencerVecConst_def`, `Discrepancy.spencerVecConst_pos`, `Discrepancy.spencerVecConst_nonneg`: explicit Spencer discrepancy constants and positivity API.
- `Discrepancy.exists_isSignVectorOn_discrepancy_le_sqrt`, `Discrepancy.hasSubsetDiscrepancyAtMost_sqrt_of_card_le`, `Discrepancy.hasSetDiscrepancyAtMost_sqrt_of_card_le`, `Discrepancy.setDiscrepancy_le_sqrt_of_card_le`: unweighted subset and combinatorial set-system Spencer theorems.
- `Discrepancy.exists_isSignVector_sum_mul_le_sqrt_fintype`, `Discrepancy.exists_isSignVector_sum_mul_le_sqrt`: $\pm 1$-matrix signed-vector Spencer theorem over finite index types and `Fin T → Fin m → ℝ`.
- `Discrepancy.exists_nontrivial_spencer_witness_fin_four`, `Discrepancy.not_exists_isSignVector_sum_mul_lt_two_fin_two`, `Discrepancy.not_exists_isSignVector_sum_mul_lt_one_fin_two`, `Discrepancy.exists_isSignVector_sum_mul_le_two_fin_two`: concrete attainment and sharpness witnesses on `Fin 4` and `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Proof of Spencer's O(√T) discrepancy theorem for finite set systems and {-1, 1}-vector families, with nontrivial witnesses and sharpness checks. (16 declarations; Spencer 1985; Matoušek 1995; Beck & Spencer 1984)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Spencer 1994](https://doi.org/10.1137/1.9781611970074), *Ten Lectures on the Probabilistic Method*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*; [Spencer 1977](https://doi.org/10.1016/0095-8956(77)90057-0), *Balancing games*; [Matoušek 1995](https://doi.org/10.1007/bf02574066), *Tight upper bounds for the discrepancy of half-spaces*; [Beck & Spencer 1984](https://doi.org/10.1007/bf02591800), *Integral approximation sequences*


### Sub-Gaussian Rademacher Prefix Concentration and Prefix Vector Balancing

`PaperLib.Combinatorics.Discrepancy.SubgaussianBalancing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/SubgaussianBalancing.lean) · 50 public theorems · 6 definitions · 815 lines

This module develops sub-Gaussian concentration under finite product Rademacher measures, unconditional prefix variance signed series bounds, row-$\ell_2$ and column-$\ell_2$ hypercube prefix balancing, the unconditional $m = n = 1$ refutation of unscaled Gaussian convex-body prefix balancing, and $O(\sqrt{n \log(nm)})$ prefix Komlós and prefix Beck--Fiala discrepancy bounds.

**Main declarations**

- `Discrepancy.rademacherPi`, `Discrepancy.rademacherPiFin`, `Discrepancy.instIsProbabilityMeasureRademacherPi`, `Discrepancy.measurePreserving_eval_rademacherPi`, `Discrepancy.iIndepFun_eval_rademacherPi`: product Rademacher probability measure and independent coordinate projections.
- `Discrepancy.signedPrefixSum`, `Discrepancy.prefixVarProxy`, `Discrepancy.prefixVarProxyNNReal`: signed prefix coordinate sums and prefix variance proxies.
- `Discrepancy.ae_isSignVector_rademacherPi`, `Discrepancy.hasSubgaussianMGF_id_rademacherMeasure`, `Discrepancy.hasSubgaussianMGF_eval_rademacherPi`, `Discrepancy.hasSubgaussianMGF_signedPrefixSum`, `Discrepancy.integral_signedPrefixSum_rademacherPi`, `Discrepancy.mgf_signedPrefixSum_le`, `Discrepancy.rademacherPi_real_abs_signedPrefixSum_ge_le`: sub-Gaussian MGF, zero expectation, and two-sided Chernoff tail bounds for signed prefix sums.
- `Discrepancy.exists_isSignVector_abs_signedPrefixSum_le_sqrt_prefixVarProxy_mul_banaszczyk`, `Discrepancy.exists_isSignVector_sum_mem_gaussianHypercube_of_row_mem_komlosBall`, `Discrepancy.exists_isSignVector_norm_sum_le_of_row_mem_komlosBall`, `Discrepancy.hasPrefixDiscrepancyAtMost_banaszczykHypercubeRadius_of_row_mem_komlosBall`, `Discrepancy.exists_isSignVector_sum_mem_gaussianHypercube_of_isKomlosSeq`, `Discrepancy.exists_isSignVector_norm_sum_le_of_isKomlosSeq`, `Discrepancy.IsKomlosSeq.hasPrefixDiscrepancyAtMost_sqrt_mul_banaszczykHypercubeRadius`: unconditional prefix variance signed series bound and row/column $\ell_2$ prefix balancing.
- `Discrepancy.UnscaledGaussianPrefixBalancing`, `Discrepancy.exists_counterexample_unscaledGaussianPrefixBalancing_one`, `Discrepancy.not_unscaledGaussianPrefixBalancing`: refutation of unscaled Gaussian prefix balancing.
- `Discrepancy.isPrefixKomlosBound_sqrt_mul_banaszczykHypercubeRadius`, `Discrepancy.prefixKomlosDiscrepancy_le_sqrt_mul_banaszczykHypercubeRadius`, `Discrepancy.isPrefixBeckFialaBound_sqrt_mul_banaszczykHypercubeRadius`, `Discrepancy.prefixBeckFialaDiscrepancy_le_sqrt_mul_banaszczykHypercubeRadius`, `Discrepancy.isPrefixBeckFialaBound_max_one_sqrt_mul_banaszczykHypercubeRadius`, `Discrepancy.prefixBeckFialaDiscrepancy_le_max_one_sqrt_mul_banaszczykHypercubeRadius`: unconditional $\sqrt{n}\sqrt{2\log(2nm)}$ prefix Komlós and Beck--Fiala bounds together with dimension-independent $\max(1, \sqrt{n}\sqrt{2\log(2n^2)})$ prefix Beck--Fiala bounds.

**Literature-linked results**

- *theorem, close match* — Sub-Gaussian Rademacher prefix concentration, row- and column-l2 prefix balancing bounds, explicit m = n = 1 refutation of unscaled Gaussian prefix balancing, and O(√(n log(nm))) prefix Komlós and Beck-Fiala bounds. (50 declarations; Banaszczyk 1998; Spencer 1977; Bansal, Jiang, Singla & Sinha 2020)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Massart 2007](https://doi.org/10.1007/978-3-540-48503-2), *Concentration Inequalities and Model Selection*; [Banaszczyk 1998](https://doi.org/10.1002/(sici)1098-2418(199807)12:4<351::aid-rsa3>3.0.co;2-s), *Balancing vectors and Gaussian measures of n-dimensional convex bodies*; [Spencer 1977](https://doi.org/10.1016/0095-8956(77)90057-0), *Balancing games*; [Bansal, Jiang, Singla & Sinha 2020](https://doi.org/10.1145/3357713.3384280), *Online vector balancing and geometric discrepancy*


### Spencer's Supersaturation Theorem for Matrix Discrepancy

`PaperLib.Combinatorics.Discrepancy.Supersaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/Supersaturation.lean) · 23 public theorems · 8 definitions · 1,450 lines

Flags: 2 formalization caveats

This module formalizes Spencer's Supersaturation Theorem (`[Spe85, Theorem 12]`), showing that for every $m \times n$ real matrix $A$ with entries in $[-1, 1]$ and every scale parameter $C > 0$, the number of binary sign vectors $b \in \{0, 1\}^n$ whose signed row sums satisfy $\bigl|\sum_{j=0}^{n-1} A_{i,j} \sigma(b)_j\bigr| \le C \sqrt{n \log(m / n + 2)}$ for all $i < m$ is at least $(2 - \delta(C))^n$, where $\delta(C) > 0$ tends to $0$ as $C \to \infty$ (and $\delta(C) < 1$ for all $C \ge 1100$).

**Main declarations**

- `Discrepancy.spencerThreshold`, `Discrepancy.spencerThreshold_def`, `Discrepancy.spencerThreshold_apply`, `Discrepancy.spencerThreshold_nonneg`, `Discrepancy.spencerThreshold_mono_C`, `Discrepancy.spencerThreshold_zero_right`: Spencer threshold function and basic monotonicity/nonnegativity API.
- `Discrepancy.spencerSignSet`, `Discrepancy.spencerSignSet_def`, `Discrepancy.mem_spencerSignSet_iff`, `Discrepancy.spencerSignSet_mono`: finite set of low-discrepancy sign tuples.
- `Discrepancy.spencerBody`, `Discrepancy.spencerBody_def`, `Discrepancy.mem_spencerBody_iff`, `Discrepancy.zero_mem_spencerBody`, `Discrepancy.spencerBody_mono`, `Discrepancy.convex_spencerBody`, `Discrepancy.isCompact_spencerBody`, `Discrepancy.signVecOfBool_mem_spencerBody_iff`: continuous Spencer discrepancy polytope, convexity, compactness, and sign-vector embedding.
- `Discrepancy.spencerSupersatDelta`, `Discrepancy.spencerSupersatDelta_def`, `Discrepancy.spencerSupersatDelta_pos`, `Discrepancy.spencerSupersatDelta_le_two`, `Discrepancy.spencerSupersatDelta_lt_one_of_le`, `Discrepancy.tendsto_spencerSupersatDelta`: explicit supersaturation base-deficit function and asymptotic decay.
- `Discrepancy.card_spencerSignSet_ge`: Spencer's Supersaturation Theorem.
- `Discrepancy.spencerSignSet_sylvesterOne_one_tenth_eq_empty`, `Discrepancy.exists_mem_spencerSignSet_of_le`: sharpness and non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Proof of Spencer's supersaturation theorem giving exponentially many low-discrepancy binary sign assignments for real [-1, 1]-valued matrices. (23 declarations; Spencer 1985; Spencer 1986; Marton 1996)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*; [Spencer 1986](https://doi.org/10.1007/bf02579409), *Balancing vectors in the max norm*; [Marton 1996](https://doi.org/10.1214/aop/1039639365), *Bounding d̄-distance by informational divergence: a method to prove measure concentration*


### Bárány--Grinberg Vector Balancing and Fractional Hypercube Rounding

`PaperLib.Combinatorics.Discrepancy.VectorBalancing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/VectorBalancing.lean) · 9 public theorems · 0 definitions · 514 lines

This module develops fractional hypercube rounding for linear combinations in finite-dimensional real vector spaces and proves the Bárány--Grinberg Euclidean vector-balancing theorem in arbitrary finite-dimensional real inner product spaces.

**Main declarations**

- `Discrepancy.exists_mem_Icc_sum_smul_eq_and_card_filter_lt_le_finrank`: fractional rounding preserving $\sum_{i \in s} \alpha_i v_i$ down to at most $\dim_{\mathbb{R}} E$ floating weights.
- `Discrepancy.exists_sign_sum_norm_sq_le_card_mul`: Bárány--Grinberg squared-norm balancing bound $\min(|s|, \dim_{\mathbb{R}} E)\,R^2$.
- `Discrepancy.exists_sign_sum_norm_le_sqrt_min`, `Discrepancy.exists_sign_sum_norm_le`: norm-form Bárány--Grinberg bounds in finite-dimensional real inner product spaces.
- `Discrepancy.exists_sign_sum_norm_le_euclideanSpace`: specialization to `EuclideanSpace ℝ (Fin d)`.
- `Discrepancy.norm_sum_smul_euclideanSpace_single_eq`, `Discrepancy.exists_orthonormal_sharpness_witness`, `Discrepancy.exists_three_vector_balancing_witness`, `Discrepancy.exists_unbounded_norm_counterexample`: sharpness, non-vacuity, and hypothesis necessity witnesses.

**Literature-linked results**

- *theorem, exact match* — Fractional hypercube rounding via linear dependence and proof of the Bárány-Grinberg Euclidean vector-balancing theorem in finite-dimensional real inner product spaces. (9 declarations; Bárány & Grinberg 1981; Bárány 2008; Beck & Fiala 1981)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Bárány & Grinberg 1981](https://doi.org/10.1016/0024-3795(81)90085-9), *On some combinatorial questions in finite-dimensional spaces*; [Bárány 2008](https://doi.org/10.1007/978-3-540-85221-6_1), *On the Power of Linear Dependencies*; [Beck & Fiala 1981](https://doi.org/10.1016/0166-218x(81)90022-6), *“Integer-making” theorems*


### Spencer's Six Standard Deviations Theorem and Vector Balancing via Marton Transport

`PaperLib.Combinatorics.Discrepancy.VectorSpencer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/VectorSpencer.lean) · 33 public theorems · 4 definitions · 1,435 lines

Flags: 2 formalization caveats

This module proves **Spencer's Six Standard Deviations Theorem** for real matrices (`Discrepancy.spencer_six_standard_deviations`) and derives its rectangular, `[Fintype]`, set-system, real Hadamard lower-bound, and complex-sign Hajela corollaries cleanly via Marton's transportation-entropy inequality (`Discrepancy.exists_mem_hammingDist_ge_of_exp_le_card`) and sub-Gaussian bucket entropy bounds.

**Main declarations**

- `Discrepancy.vecBucket`, `Discrepancy.abs_half_sub_le_of_vecBucket_eq`, `Discrepancy.card_filter_sum_mul_signVecOfBool_ge_le`: real vector discrepancy bucket and sub-Gaussian Rademacher tail bound.
- `Discrepancy.uniformEntropy_vecBucket_le`, `Discrepancy.spencer_entropy_coeff_le`: sub-Gaussian bucket entropy bound.
- `Discrepancy.spencerLam`, `Discrepancy.spencerDelta`, `Discrepancy.exists_partial_coloring_spencer`: Marton partial-coloring step on active subsets.
- `Discrepancy.spencer_six_standard_deviations`, `Discrepancy.spencer_six_standard_deviations_finset`, `Discrepancy.setDiscrepancy_le_six_sqrt`: Spencer's Six Standard Deviations Theorem and set-system consequences.
- `Discrepancy.hadamard_discrepancy_ge_sqrt`, `Discrepancy.hajela_complex_sign_discrepancy_le`: real Hadamard Parseval lower bound and Hajela's $12\sqrt{n}$ complex-matrix real-sign theorem.

**Literature-linked results**

- *theorem, exact match* — Proof of Spencer's six-standard-deviations theorem for real matrices via Marton's transportation-entropy inequality, with rectangular, set-system, real Hadamard, and complex-sign corollaries. (33 declarations; Spencer 1985; Marton 1996; Spencer 1986)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*; [Marton 1996](https://doi.org/10.1214/aop/1039639365), *Bounding d̄-distance by informational divergence: a method to prove measure concentration*; [Spencer 1986](https://doi.org/10.1007/bf02579409), *Balancing vectors in the max norm*


### Hadamard Submatrix Discrepancy, Lindsey's Lemma, and Walsh Matrix Constructibility

`PaperLib.Combinatorics.Discrepancy.WalshSubmatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/WalshSubmatrix.lean) · 20 public theorems · 5 definitions · 578 lines

This module proves Lindsey's submatrix discrepancy bound for row- and column-orthogonal real matrices and for `Matrix.IsHadamard`, deduces non-monochromatic submatrix bounds (including the Alon--Pudlák--Rödl--Savický `|A| = |B| > √n` lemma), constructs the `2 ^ m × 2 ^ m` Sylvester--Walsh Hadamard matrices `PaperLib.Discrepancy.Walsh.walshMatrix m`, and certifies deterministic multi-tape Turing machine constructibility of the flattened Boolean Walsh--Hadamard table in time polynomial in `N` (hence time `2 ^ O(m)` at `N = 2 ^ m`) under standard Lean axioms.

**Main definitions**

- `PaperLib.Discrepancy.Walsh.walshEntry`: binary inner-product parity `(-1) ^ ⟨i, j⟩₂` as a Boolean (`true` for `+1`, `false` for `-1`).
- `PaperLib.Discrepancy.Walsh.walshMatrix`: the `2 ^ m × 2 ^ m` real Sylvester--Walsh matrix with entries `if walshEntry i j then 1 else -1`.
- `PaperLib.Discrepancy.Walsh.walshTableBool`: flattened row-major `N × N` Boolean Walsh--Hadamard table.

**Main results**

- `PaperLib.Discrepancy.Walsh.lindsey_sq_le_of_rowOrtho`, `PaperLib.Discrepancy.Walsh.lindsey_sq_le_of_colOrtho`, `PaperLib.Discrepancy.Walsh.lindsey_sq_le_of_isHadamard`: Lindsey's submatrix sum bound `(∑_{i ∈ A} ∑_{j ∈ B} M i j)² ≤ n · |A| · |B|`.
- `PaperLib.Discrepancy.Walsh.exists_pos_and_neg_of_isHadamard`, `PaperLib.Discrepancy.Walsh.exists_pos_and_neg_of_isHadamard_disjoint_sqrt_lt`: every `A × B` submatrix of an `n × n` real Hadamard matrix with `n < |A| · |B|` (in particular, disjoint `A, B` with `|A| = |B| > √n`) contains both `+1` and `-1`.
- `PaperLib.Discrepancy.Walsh.isHadamard_walshMatrix`: `(walshMatrix m).IsHadamard` for every `m : ℕ`.
- `PaperLib.Discrepancy.Walsh.computableInPolyTime_walshEntry`, `PaperLib.Discrepancy.Walsh.computableInPolyTime_walshTableBool`, `PaperLib.Discrepancy.Walsh.exists_computableInO_walshTableBool_two_pow`: multi-tape polynomial-time and `2 ^ O(m)`-time constructibility of Walsh--Hadamard matrices.

**Sources**: [Pudlák, Rödl & Savický 1988](https://doi.org/10.1007/bf00279952), *Graph complexity*; [Alon 1986](https://doi.org/10.1007/bf02579382), *Eigenvalues, geometric expanders, sorting in rounds, and ramsey theory*; [Walsh 1923](https://doi.org/10.2307/2387224), *A Closed Set of Normal Orthogonal Functions*; [Alon 1986](https://doi.org/10.1007/bf02579166), *Eigenvalues and expanders*


### Weighted Partial Coloring and Iterated Weighted Discrepancy

`PaperLib.Combinatorics.Discrepancy.WeightedColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/WeightedColoring.lean) · 39 public theorems · 2 definitions · 1,142 lines

Flags: 1 formalization caveat

This module develops real-weighted linear discrepancy buckets, Rademacher second-moment and sub-Gaussian hyperbolic-cosine moment-generating bounds for weighted sums, the weighted Matoušek–Spencer entropy partial-coloring theorem across all positive threshold scales, its `Finset`-supported and $[-1, 1]$-bounded specializations, and iterated weighted partial-to-full coloring combinators.

**Main declarations**

- `Discrepancy.weightedSum`, `Discrepancy.weightedDiscrepancyBucket`, `Discrepancy.abs_half_sub_weightedSum_le_of_weightedDiscrepancyBucket_eq`, `Discrepancy.mul_le_abs_weightedSum_of_weightedDiscrepancyBucket_ne_zero`, `Discrepancy.natAbs_weightedDiscrepancyBucket_le_abs_div`: real-weighted finite sums, quantized discrepancy buckets, and bucket geometry bounds.
- `Discrepancy.sum_sq_weightedSum_signVecOfBool`, `Discrepancy.sum_abs_weightedSum_signVecOfBool_le`, `Discrepancy.sum_exp_mul_weightedSum_signVecOfBool`, `Discrepancy.sum_exp_mul_weightedSum_signVecOfBool_le`, `Discrepancy.uniformEntropy_weightedDiscrepancyBucket_of_sum_sq_eq_zero`, `Discrepancy.uniformEntropy_weightedDiscrepancyBucket_le`: weighted Rademacher moments, MGF, and single-bucket empirical Shannon entropy bounds.
- `Discrepancy.exists_weighted_partial_coloring_of_sum_gauge_le`, `Discrepancy.exists_weighted_partial_coloring_of_sum_exp_le`, `Discrepancy.exists_weighted_partial_coloring_of_abs_le_one`, `Discrepancy.exists_weighted_partial_coloring_on_finset_of_sum_gauge_le`, `Discrepancy.exists_weighted_partial_coloring_on_finset_of_sum_exp_le`, `Discrepancy.exists_weighted_partial_coloring_on_finset_of_abs_le_one`: weighted partial-coloring existence theorems on `[Fintype α]` and on `X : Finset α`.
- `Discrepancy.exists_isSignVectorOn_of_weighted_partial_coloring`, `Discrepancy.exists_isSignVector_of_weighted_partial_coloring`: iterated partial-to-full weighted coloring combinators.

**Literature-linked results**

- *theorem, exact match* — Rademacher second-moment and hyperbolic-cosine MGF bounds, weighted Matoušek-Spencer entropy partial coloring, and iterated weighted partial-to-full coloring theorems. (39 declarations; Spencer 1985; Lovász, Spencer & Vesztergombi 1986; Matoušek 1995)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*; [Lovász, Spencer & Vesztergombi 1986](https://doi.org/10.1016/s0195-6698(86)80041-5), *Discrepancy of Set-systems and Matrices*; [Matoušek 1995](https://doi.org/10.1007/bf02574066), *Tight upper bounds for the discrepancy of half-spaces*


### Paired-Coordinate Weighted Partial Coloring and Sparse $\ell_1$-Matrix $\ell_\infty$ Approximation

`PaperLib.Combinatorics.Discrepancy.WeightedPartialColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Discrepancy/WeightedPartialColoring.lean) · 7 public theorems · 4 definitions · 720 lines

This module builds on `PaperLib.Combinatorics.Discrepancy.WeightedColoring` to prove:

1. **Weighted signed sum convenience wrapper (`Discrepancy.weightedSignSum`, `Discrepancy.sum_exp_mul_weightedSignSum_le`)**: thin specialization of `Discrepancy.weightedSum` and `Discrepancy.sum_exp_mul_weightedSum_signVecOfBool_le` to Rademacher sign vectors $\sigma(b) : \alpha \to \{1, -1\}$.
2. **Paired-coordinate balanced partial coloring (`Discrepancy.exists_paired_partial_coloring`)**: for $n \ge 200$ and rows $v_i \in \mathbb{R}^n$ with $\|v_i\|_2 \le \sigma$, existence of $\eta \in \{-1, 0, 1\}^n$ with $\ge \lfloor n / 25 \rfloor$ entries equal to $-1$ and $\ge \lfloor n / 25 \rfloor$ equal to $1$, and $|\langle v_i, \eta \rangle| \le 20 \sigma \sqrt{1 + \max(0, \log(M / n))}$.
3. **Sparse $\ell_1$-matrix $\ell_\infty$ approximation (`Discrepancy.exists_sparse_l1_approx_linf`)**: universal constant $C > 0$ such that any $M \times N$ matrix $A$ with $|A_{i,k}| \le 1$, $x \in \mathbb{R}^N$, and $m \ge 1$ admits an $m$-sparse $y$ with $\|A(x - y)\|_\infty \le C \|x\|_1 m^{-1/2} \sqrt{1 + \max(0, \log(M / m))}$, plus impossibility at $m = 0$ and $2 \times 2$ sharpness.

**Public declarations** (extracted from source; the module docstring lists none)

`weightedSignSum`, `sum_exp_mul_weightedSignSum_le`, `exists_paired_partial_coloring`, `exists_sparse_l1_approx_linf`

**Literature-linked results**

- *theorem, close match* — Exponential moment bounds, paired-coordinate weighted partial coloring, and sparse l1-matrix l∞-approximation theorems. (7 declarations; Spencer 1985; Lovász, Spencer & Vesztergombi 1986; Doerr & Srivastav 2003)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six standard deviations suffice*; [Lovász, Spencer & Vesztergombi 1986](https://doi.org/10.1016/s0195-6698(86)80041-5), *Discrepancy of Set-systems and Matrices*; [Doerr & Srivastav 2003](https://doi.org/10.1017/s0963548303005662), *Multicolour Discrepancies*


