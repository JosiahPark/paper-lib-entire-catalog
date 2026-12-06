# SONC

Area `PaperLib.Optimization.SONC` of DeepMind's PaperLib: 11 modules, 297 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinomialSquares` | 8 | Rational-Exponent Sums of Binomial Squares (SOBS) and Circuit Characterization |
| `Circuit` | 77 | Sums of Nonnegative Circuit Polynomials (SONC): Trellises, Circuit Number, and Criterion |
| `CircuitMarkov` | 5 | Rational Barycentric Weights and Markov-Chain SOBS Construction |
| `Decomposition` | 4 | Cancellation-Free SONC Decompositions (Wang's Theorem) |
| `HadamardDenom` | 34 | Conic Lifts, Supported SONC Cones, and Hadamard Denominator Bounds |
| `MediatedSegment` | 48 | Rational Mediated Sets, Parity Preservation, and Line Segments |
| `MediatedSeq` | 33 | One-Dimensional Mediated Sequences and the `medSeq` Algorithm |
| `MediatedSet` | 5 | Simplex-to-Point Rational Mediated Sets and Odd-Denominator Parity Theorems |
| `PNPoly` | 24 | Odd-Power Substitution and PN-Polynomial Invariance |
| `RatSOBS` | 50 | Rational-Exponent Monoid Algebra and SOBS Forms |
| `SocLift` | 9 | Explicit Second-Order Cone Lifts for Supported SONC Cones |

### Rational-Exponent Sums of Binomial Squares (SOBS) and Circuit Characterization

`PaperLib.Optimization.SONC.BinomialSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SONC/BinomialSquares.lean) · 8 public theorems · 0 definitions · 1,002 lines

This module completes the rational-exponent sum of binomial squares (SOBS) characterization for nonnegative circuit polynomials and sums of nonnegative circuits (`Optimization.SONC.soncCone`), building on `RatSOBS`, `PNPoly`, and `CircuitMarkov`:

- `Optimization.SONC.circuitPoly_sobs_equiv` and `Optimization.SONC.circuitPoly_sobs_equiv_of_pos_d`: equivalence of nonnegativity, rational SOBS with trellis remainder, and `2 × 2` PSD quadratic forms for single circuit polynomials.
- `Optimization.SONC.mem_soncCone_iff_sobs` and `Optimization.SONC.IsPNPoly.mem_soncCone_iff_sobs`: global per-circuit SOBS characterization of `soncCone σ` (for odd-denominator and arbitrary rational mediated sets respectively).
- `Optimization.SONC.mem_soncCone_imp_isRationalSOBS`: every `f ∈ soncCone σ` lifts to `IsRationalSOBS`.
- `Optimization.SONC.motzkin_three_square_sobs` and `Optimization.SONC.motzkin_five_square_sobs`: concrete Motzkin polynomial benchmarks.

**Main declarations**

- `Optimization.SONC.circuitPoly_sobs_equiv`, `Optimization.SONC.circuitPoly_sobs_equiv_of_pos_d`.
- `Optimization.SONC.mem_soncCone_iff_sobs`, `Optimization.SONC.IsPNPoly.mem_soncCone_iff_sobs`, `Optimization.SONC.mem_soncCone_imp_isRationalSOBS`.
- `Optimization.SONC.motzkin_three_square_sobs`, `Optimization.SONC.motzkin_isRationalSOBS`, `Optimization.SONC.motzkin_five_square_sobs`.

**Literature-linked results**

- *theorem, close match* — Equivalence of nonnegative circuit polynomials and SONC membership with rational-exponent sums of binomial squares (SOBS), including explicit Motzkin decompositions. (6 declarations; Wang 2022)

**Sources**: [Wang 2022](https://doi.org/10.1137/20m1313969), *Nonnegative Polynomials and Circuit Polynomials*; [Iliman & de Wolff 2016](https://doi.org/10.1186/s40687-016-0052-2), *Amoebas, nonnegative polynomials and sums of squares supported on circuits*


### Sums of Nonnegative Circuit Polynomials (SONC): Trellises, Circuit Number, and Criterion

`PaperLib.Optimization.SONC.Circuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SONC/Circuit.lean) · 77 public theorems · 18 definitions · 994 lines

Flags: 1 formalization caveat

Foundational theory of Sums of Nonnegative Circuit Polynomials (SONC) over `MvPolynomial σ ℝ`: even exponents (`EvenExponent`), real/Euclidean embeddings (`expToReal`, `expToEuclidean`), trellises and circuit supports (`IsTrellis`, `IsCircuitSupport`, `IsProperCircuitSupport`), barycentric `circuitWeights`, `circuitPoly`, `circuitNumber`, the Iliman–de Wolff nonnegativity criterion (`circuitPoly_nonneg_iff`), `IsNonnegCircuit`, `soncCone`, support partitions (`posEvenSupport`, `negSupport`, `circuitFamilies`, `remainingPosEvenSupport`), and a `Fin 2` Motzkin benchmark witness. Cancellation-free SONC decomposition (Wang's theorem) is built on top of this module in `Optimization.SONC.Decomposition`.

**Main declarations**

- `MvPolynomial.EvenExponent`, `MvPolynomial.evenExponent_iff_exists_two_smul`.
- `Optimization.SONC.expToReal`, `Optimization.SONC.expToEuclidean`, `Optimization.SONC.IsTrellis`, `Optimization.SONC.IsCircuitSupport`, `Optimization.SONC.IsProperCircuitSupport`, `Optimization.SONC.isCircuitSupport_iff_mem_intrinsicInterior`, `Optimization.SONC.isProperCircuitSupport_iff_two_le_card`.
- `Optimization.SONC.circuitWeights`, `Optimization.SONC.circuitPoly`, `Optimization.SONC.circuitNumber`, `Optimization.SONC.circuitPoly_nonneg_iff`.
- `Optimization.SONC.IsNonnegCircuit`, `Optimization.SONC.soncCone`, `Optimization.SONC.posEvenSupport`, `Optimization.SONC.negSupport`, `Optimization.SONC.circuitFamilies`, `Optimization.SONC.remainingPosEvenSupport`.

**Literature-linked results**

- *theorem, close match* — Proper circuit-support properties and certification of the Motzkin polynomial inside the SONC cone. (4 declarations; Iliman & de Wolff 2016)

**Sources**: [Iliman & de Wolff 2016](https://doi.org/10.1186/s40687-016-0052-2), *Amoebas, nonnegative polynomials and sums of squares supported on circuits*; [Dressler, Iliman & de Wolff 2017](https://doi.org/10.1137/16m1086303), *A Positivstellensatz for Sums of Nonnegative Circuit Polynomials*


### Rational Barycentric Weights and Markov-Chain SOBS Construction

`PaperLib.Optimization.SONC.CircuitMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SONC/CircuitMarkov.lean) · 5 public theorems · 0 definitions · 1,268 lines

This module proves the existence of rational circuit weights, odd-denominator rational mediated sets with even parity away from `β`, Markov-chain hitting-time weights on mediated sets, and the forward SOBS / `2 × 2` PSD quadratic form decomposition for nonnegative circuit polynomials:

- `Optimization.SONC.IsCircuitSupport.exists_rat_circuitWeights`: rationality of barycentric circuit weights for integer-exponent circuit supports.
- `Optimization.SONC.IsProperCircuitSupport.exists_oddMedSet_evenExp`: existence of an odd-denominator rational mediated set `(M, v, w, r)` with `(r • u) c` even on `M \ {β}`.
- `Optimization.SONC.circuitPoly_sobs_equiv_forward`: forward SOBS and `2 × 2` PSD quadratic form decomposition via the Markov-chain balance weights.

**Main declarations**

- `Optimization.SONC.IsCircuitSupport.exists_rat_circuitWeights`, `Optimization.SONC.IsProperCircuitSupport.exists_oddMedSet_evenExp`, `Optimization.SONC.binomSq_mem_soncCone`, `Optimization.SONC.scaleRatPoly_ratQuadraticForm`, `Optimization.SONC.circuitPoly_sobs_equiv_forward`.

**Literature-linked results**

- *theorem, close match* — Existence of rational circuit weights and odd-denominator mediated sets, and forward construction of rational SOBS decompositions for nonnegative circuit polynomials. (5 declarations; Wang 2022)

**Sources**: [Wang 2022](https://doi.org/10.1137/20m1313969), *Nonnegative Polynomials and Circuit Polynomials*; [Reznick 1989](https://doi.org/10.1007/bf01442738), *Forms derived from the arithmetic-geometric inequality*


### Cancellation-Free SONC Decompositions (Wang's Theorem)

`PaperLib.Optimization.SONC.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SONC/Decomposition.lean) · 4 public theorems · 14 definitions · 1,476 lines

This module proves Wang's cancellation-free representation theorem for sums of nonnegative circuit polynomials (`Optimization.SONC.soncCone`), showing that every `f ∈ soncCone σ` admits a decomposition into nonnegative circuits supported on `(T, β)` (`β ∈ negSupport f`, `T ∈ circuitFamilies f β`) and nonnegative even-exponent monomials on `posEvenSupport f`, with no cancellation among monomials and preserving every coefficient on `remainingPosEvenSupport f`.

**Main declarations**

- `Optimization.SONC.mem_soncCone_iff_decomposition`: Wang's cancellation-free SONC decomposition theorem (`f ∈ soncCone σ` iff `f` decomposes over `negSupport f`, `circuitFamilies f β`, and `posEvenSupport f`, with `e α = f.coeff α` on `remainingPosEvenSupport f`).
- `Optimization.SONC.mem_soncCone_iff_remaining_decomposition`: reformulation separating the unattached positive even-exponent terms `remainingPosEvenSupport f`.

**Literature-linked results**

- *theorem, close match* — Wang's cancellation-free circuit decomposition theorem characterizing membership in the SONC cone without extraneous support cancellation. (4 declarations; Wang 2022)

**Sources**: [Wang 2022](https://doi.org/10.1137/20m1313969), *Nonnegative Polynomials and Circuit Polynomials*


### Conic Lifts, Supported SONC Cones, and Hadamard Denominator Bounds

`PaperLib.Optimization.SONC.HadamardDenom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SONC/HadamardDenom.lean) · 34 public theorems · 8 definitions · 1,079 lines

Foundational conic-lift and complexity infrastructure for sums of nonnegative circuit polynomials (SONC):

1. **Conic lifts via `2 × 2` symmetric PSD blocks and 3D rotated second-order cones**: `Optimization.SONC.HasPsdTwoLift`, `Optimization.SONC.HasRotatedSOCLift`, the canonical linear equivalence `Optimization.SONC.rotatedSOCToSymmTwo` mapping `((a, b), c)` to `[[2a, c], [c, b]]`, the $2 \times 2$ Sylvester characterization `Optimization.SONC.mem_psdCone_fin_two_iff`, and the equivalence `Optimization.SONC.hasPsdTwoLift_iff_hasRotatedSOCLift`.
2. **Supported SONC cones**: `Optimization.SONC.soncSupportedPoly` and the convex cone `Optimization.SONC.soncSupportedCone` of coefficient tuples representing supported SONC polynomials.
3. **Hadamard determinant and barycentric denominator bounds**: integer simplex-extension + Cramer's rule + Hadamard inequality proof of `Optimization.SONC.barycentric_denom_sq_le_hadamard` and `Optimization.SONC.barycentric_denom_le_hadamard`, combined with `Optimization.SONC.exists_medSet_of_posWeights` into `Optimization.SONC.exists_medSet_hadamard_bound`.
4. **Benchmark witnesses**: `Fin 2` witnesses for the `psdCone (Fin 2)` / rotated SOC correspondence, supported SONC membership, and the Motzkin simplex denominator bound `3 ^ 2 ≤ 73 ^ 3`.

**Main declarations**

- `Optimization.SONC.HasPsdTwoLift`, `Optimization.SONC.HasRotatedSOCLift`, `Optimization.SONC.rotatedSOCToSymmTwo`, `Optimization.SONC.mem_psdCone_fin_two_iff`, `Optimization.SONC.rotatedSOCToSymmTwo_mem_psdCone_iff`, `Optimization.SONC.hasPsdTwoLift_iff_hasRotatedSOCLift`.
- `Optimization.SONC.soncSupportedPoly`, `Optimization.SONC.soncSupportedCone`, `Optimization.SONC.mem_soncSupportedCone_iff`, `Optimization.SONC.zero_mem_soncSupportedCone`.
- `Optimization.SONC.IsTrellis.card_le_succ`, `Optimization.SONC.barycentric_denom_sq_le_hadamard`, `Optimization.SONC.barycentric_denom_le_hadamard`, `Optimization.SONC.exists_medSet_hadamard_bound`.

**Literature-linked results**

- *theorem, close match* — Hadamard determinant upper bounds on barycentric denominators and mediated-set sizes, and 2x2 PSD lift equivalence for rotated second-order cones. (5 declarations; Wang 2022)

**Sources**: [Wang 2022](https://doi.org/10.1137/20m1313969), *Nonnegative Polynomials and Circuit Polynomials*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Rational Mediated Sets, Parity Preservation, and Line Segments

`PaperLib.Optimization.SONC.MediatedSegment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SONC/MediatedSegment.lean) · 48 public theorems · 12 definitions · 962 lines

Reusable infrastructure for rational mediated sets over `σ →₀ ℚ` along affine segments supporting sums of binomial squares (SOBS) decompositions of sums of nonnegative circuit polynomials (SONC):

1. **Canonical integer embedding and rational mediated sets**: `Optimization.SONC.natVecToRat`, `Optimization.SONC.IsRatMediatedSet`, `Optimization.SONC.ratAvgSet`, and witness-triple lists `Optimization.SONC.IsRatMedTripleList` with append-resolution and cardinality bounds.
2. **Coordinate parity and denominator divisibility**: `Optimization.SONC.HasOddDenom`, `Optimization.SONC.HasEvenNum`, `exists_odd_common_denom`, and common-denominator divisibility along rational affine segments (`denom_dvd_of_aff_comb`).
3. **Line-segment rational mediated sets**: `Optimization.SONC.lMedTriples`, `Optimization.SONC.lMedSet`, `Optimization.SONC.oddLMedTriples`, and `Optimization.SONC.oddLMedSet`, with quadratic-logarithmic cardinality bounds and parity preservation away from `β`.

**Main declarations**

- `Optimization.SONC.natVecToRat`, `Optimization.SONC.IsRatMediatedSet`, `Optimization.SONC.ratAvgSet`, `Optimization.SONC.IsRatMedTripleList`.
- `Optimization.SONC.HasOddDenom`, `Optimization.SONC.HasEvenNum`, `Optimization.SONC.exists_odd_common_denom`, `Optimization.SONC.denom_dvd_of_aff_comb`.
- `Optimization.SONC.affPt`, `Optimization.SONC.lMedTriples`, `Optimization.SONC.lMedSet`, `Optimization.SONC.oddLMedTriples`, `Optimization.SONC.oddLMedSet`, `Optimization.SONC.oddLMedTriples_spec`, `Optimization.SONC.oddLMedSet_spec`.

**Literature-linked results**

- *theorem, close match* — Correctness, denominator divisibility, and odd-denominator parity preservation of rational mediated sets along line segments. (5 declarations; Wang 2022)

**Sources**: [Reznick 1989](https://doi.org/10.1007/bf01442738), *Forms derived from the arithmetic-geometric inequality*; [Wang 2022](https://doi.org/10.1137/20m1313969), *Nonnegative Polynomials and Circuit Polynomials*


### One-Dimensional Mediated Sequences and the `medSeq` Algorithm

`PaperLib.Optimization.SONC.MediatedSeq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SONC/MediatedSeq.lean) · 33 public theorems · 12 definitions · 1,226 lines

Flags: 1 formalization caveat · states conjecture(s)

Reusable infrastructure for one-dimensional integer `(s, p)`-mediated sequences supporting sums of binomial squares decompositions of sums of nonnegative circuit polynomials (SONC):

1. **One-dimensional mediated sequences**: `Optimization.SONC.IsMediatedSeq` on `Finset ℤ`, translation and reflection invariance (`isMediatedSeq_image_add_iff`, `isMediatedSeq_image_sub_iff`), minimal cardinality `Optimization.SONC.minMediatedSeqCard`, unconditional verification of the exact logarithmic formula `Nat.clog 2 p + 2` for `q = 1` (`minMediatedSeqCard_one`), and the canonical open conjecture `Optimization.SONC.MedSeqMinimalConjecture`, together with the concrete `(0, 11)` benchmark `minMediatedSeqCard_eleven_five`.
2. **Constructive `medSeq` algorithm**: `Optimization.SONC.medSeq` implementing the recursive dyadic-halving algorithm together with `IsMedTripleList` invariants, membership of `q`, and the strict quadratic logarithmic length bound `< (1 / 2) * (Real.logb 2 p + 3 / 2) ^ 2` (`medSeq_length_add_two_lt`, `exists_isMediatedSeq_card_lt`).

**Main declarations**

- `Optimization.SONC.IsMediatedSeq`, `Optimization.SONC.minMediatedSeqCard`, `Optimization.SONC.minMediatedSeqCard_one`, `Optimization.SONC.MedSeqMinimalConjecture`, `Optimization.SONC.minMediatedSeqCard_eleven_five`.
- `Optimization.SONC.IsMedTripleList`, `Optimization.SONC.splitTwo`, `Optimization.SONC.dyadicChainAux`, `Optimization.SONC.medSeqAux`, `Optimization.SONC.medSeq`, `Optimization.SONC.medSeq_isMedTripleList`, `Optimization.SONC.mem_map_fst_medSeq`, `Optimization.SONC.medSeq_length_add_two_lt`, `Optimization.SONC.exists_isMediatedSeq_card_lt`.

**Literature-linked results**

- *conjecture, exact match* — Open conjecture that for every coprime pair 0 &lt; q &lt; p, the minimal cardinality of a (0, p)-mediated sequence containing q equals ceil(log_2 p) + 2. (1 declaration; Wang 2022)
- *theorem, close match* — Correctness of the recursive medSeq algorithm and its strict quadratic-logarithmic cardinality upper bound. (6 declarations; Wang 2022)

**Sources**: [Wang 2022](https://doi.org/10.1137/20m1313969), *Nonnegative Polynomials and Circuit Polynomials*; [Reznick 1989](https://doi.org/10.1007/bf01442738), *Forms derived from the arithmetic-geometric inequality*


### Simplex-to-Point Rational Mediated Sets and Odd-Denominator Parity Theorems

`PaperLib.Optimization.SONC.MediatedSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SONC/MediatedSet.lean) · 5 public theorems · 2 definitions · 1,319 lines

Recursive constructions of rational mediated sets for rational convex combinations inside a simplex, with quadratic-logarithmic cardinality bounds, polynomial denominator bounds, and odd-denominator / even-numerator parity preservation for SOBS decompositions of SONC polynomials:

- `Optimization.SONC.medSetTriples`, `Optimization.SONC.medSet`: recursive simplex-to-point rational mediated set construction along `AffineIndependent ℚ α`.
- `Optimization.SONC.exists_medSet_of_posWeights`: proves `IsRatMediatedSet T (medSet α q)`, `β ∈ medSet α q`, cardinality `< ((m - 1) / 2) * (logb 2 p + 3 / 2) ^ 2`, coordinate denominators `≤ p ^ 2` for integer vertices, and nonnegativity preservation.
- `Optimization.SONC.exists_oddMedSet_of_posWeights` and `Optimization.SONC.exists_oddMedSet_evenExp_of_coprime`: constructs a parity-preserving `T`-rational mediated set `M` and witness triple list `L` together with a positive odd common denominator `r` clearing every coordinate of `M \ {β}` (and every pair of endpoints in `L`) to an even nonnegative integer.

**Public declarations** (extracted from source; the module docstring lists none)

`medSetTriples`, `medSet`, `exists_medSet_of_posWeights`, `exists_oddMedSet_of_posWeights`, `exists_oddMedSet_evenExp_of_coprime`, `motzkin_medSet_and_oddMedSet`, `evenTotalWeight_oddMedSet_benchmark`

**Literature-linked results**

- *theorem, close match* — Existence of rational and odd-denominator even-numerator mediated sets for interior simplex points with polynomial denominator and polylogarithmic size bounds. (4 declarations; Wang 2022)

**Sources**: [Wang 2022](https://doi.org/10.1137/20m1313969), *Nonnegative Polynomials and Circuit Polynomials*; [Reznick 1989](https://doi.org/10.1007/bf01442738), *Forms derived from the arithmetic-geometric inequality*


### Odd-Power Substitution and PN-Polynomial Invariance

`PaperLib.Optimization.SONC.PNPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SONC/PNPoly.lean) · 24 public theorems · 2 definitions · 806 lines

This module establishes the reduction from general polynomials to PN-polynomials (`pnPoly`, `IsPNPoly`) and odd-power exponent scaling invariance for the SONC cone (`soncCone`):

- `Optimization.SONC.pnPoly`, `Optimization.SONC.IsPNPoly`: PN-polynomial companion and predicate (`posEvenSupport` invariant, all remaining coefficients nonpositive).
- `Optimization.SONC.mem_soncCone_iff_pnPoly_mem_soncCone`: invariance of `soncCone` under replacing a polynomial by its PN companion `pnPoly f`.
- `Optimization.SONC.scaleMvPoly_mem_soncCone_iff_of_odd`: odd-power substitution invariance `f ∈ soncCone σ ↔ scaleMvPoly r f ∈ soncCone σ` for odd `r`.
- `Optimization.SONC.IsPNPoly.scaleMvPoly_mem_soncCone_iff_of_pos`: positive scaling invariance for PN-polynomials.

**Main declarations**

- `Optimization.SONC.pnPoly`, `Optimization.SONC.IsPNPoly`, `Optimization.SONC.mem_soncCone_iff_pnPoly_mem_soncCone`.
- `Optimization.SONC.scaleMvPoly_mem_soncCone_iff_of_odd`, `Optimization.SONC.IsPNPoly.scaleMvPoly_mem_soncCone_iff_of_pos`, `Optimization.SONC.IsProperCircuitSupport.circuitPoly_isPNPoly`.

**Literature-linked results**

- *theorem, close match* — Odd-power exponent scaling invariance of SONC membership and positive-power scaling invariance for PN-polynomials. (4 declarations; Wang 2022)

**Sources**: [Wang 2022](https://doi.org/10.1137/20m1313969), *Nonnegative Polynomials and Circuit Polynomials*


### Rational-Exponent Monoid Algebra and SOBS Forms

`PaperLib.Optimization.SONC.RatSOBS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SONC/RatSOBS.lean) · 50 public theorems · 7 definitions · 588 lines

This module develops the rational-exponent monoid algebra `AddMonoidAlgebra ℝ (σ →₀ ℚ)` and rational-exponent sum of binomial squares (SOBS) representations for SONC polynomials:

- `Optimization.SONC.mvToRatPoly`, `Optimization.SONC.scaleRatPoly`, `Optimization.SONC.scaleMvPoly`: embeddings and integer/rational exponent scalings.
- `Optimization.SONC.ratBinomSq`, `Optimization.SONC.ratQuadraticForm`: binomial squares and `2 × 2` quadratic forms indexed by `Matrix.SymmFrobenius (Fin 2)`.
- `Optimization.SONC.ratQuadraticForm_eq_add_ratBinomSq_of_mem_psdCone`: spectral decomposition of `2 × 2` PSD quadratic forms into two binomial squares.
- `Optimization.SONC.IsRationalSOBS` and `Optimization.SONC.evalRatSum`: the SOBS cone, `rpowProd_pos`, and positive-orthant evaluation compatibility lemmas.

**Main declarations**

- `Optimization.SONC.mvToRatPoly`, `Optimization.SONC.scaleRatPoly`, `Optimization.SONC.scaleMvPoly`.
- `Optimization.SONC.ratBinomSq`, `Optimization.SONC.ratQuadraticForm`, `Optimization.SONC.IsRationalSOBS`, `Optimization.SONC.evalRatSum`.

**Literature-linked results**

- *theorem, close match* — Injectivity of the rational-exponent embedding, SOBS representation of positive-semidefinite 2x2 binomial quadratic forms, and evaluation compatibility. (4 declarations; Wang 2022)

**Sources**: [Wang 2022](https://doi.org/10.1137/20m1313969), *Nonnegative Polynomials and Circuit Polynomials*


### Explicit Second-Order Cone Lifts for Supported SONC Cones

`PaperLib.Optimization.SONC.SocLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SONC/SocLift.lean) · 9 public theorems · 5 definitions · 1,027 lines

This module establishes the explicit `k`-block `2 × 2` symmetric positive semidefinite lift (`Optimization.SONC.HasPsdTwoLift`) and rotated second-order cone lift (`Optimization.SONC.HasRotatedSOCLift`) for any supported SONC cone `Optimization.SONC.soncSupportedCone A B₁ B₂`:

- `Optimization.SONC.supportCircuitFamilies`: the finset `C_A(β)` of proper circuit supports `T ⊆ A` with `β` in their relative interior.
- `Optimization.SONC.posEvenSupport_soncSupportedPoly_subset`, `Optimization.SONC.negSupport_soncSupportedPoly_subset`, `Optimization.SONC.circuitFamilies_soncSupportedPoly_subset`: support containment for polynomials in `soncSupportedCone A B₁ B₂`.
- `Optimization.SONC.soncSupportedCone_hasPsdTwoLift_of_medSets`: explicit `(S²_+)^k`-lift (and `K^k`-lift) of size `k = (∑ β ∈ B₁ ∪ B₂, ∑ T ∈ C_A(β), |M β T \ T|) + 2 * |A| + |B₁|` for any choice of odd-denominator, even-numerator-away-from-`β` rational mediated sets `(M, v, w, r)`, including `|B₁|` nonnegative slack blocks enforcing `d_β ≥ 0` on `B₁`.
- `Optimization.SONC.soncSupportedCone_exists_hasPsdTwoLift`: unconditional existential lift theorem without pre-supplied mediated sets.
- Concrete `Fin 2` benchmarks for the Motzkin cone and a mixed-parity `(A, B₁, B₂)` cone.

**Main declarations**

- `Optimization.SONC.supportCircuitFamilies`, `Optimization.SONC.mem_supportCircuitFamilies_iff`.
- `Optimization.SONC.soncSupportedCone_hasPsdTwoLift_of_medSets`, `Optimization.SONC.soncSupportedCone_exists_hasPsdTwoLift`.
- `Optimization.SONC.motzkin_supportedCone_hasLift`, `Optimization.SONC.mixedParity_supportedCone_hasLift`.

**Literature-linked results**

- *theorem, close match* — Explicit k-block 2x2 PSD (rotated second-order cone) lifts for arbitrary supported SONC cones and concrete Motzkin and mixed-parity lift witnesses. (4 declarations; Wang 2022)

**Sources**: [Wang 2022](https://doi.org/10.1137/20m1313969), *Nonnegative Polynomials and Circuit Polynomials*; [Dressler, Iliman & de Wolff 2017](https://doi.org/10.1137/16m1086303), *A Positivstellensatz for Sums of Nonnegative Circuit Polynomials*


