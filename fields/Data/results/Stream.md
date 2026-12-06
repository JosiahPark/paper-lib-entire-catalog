# Stream

Area `PaperLib.Data.Stream` of DeepMind's PaperLib: 4 modules, 378 public theorems, 73 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `RationalStreamCalculus` | 132 | Coinductive Stream Calculus, Shuffle Product, and Rational Power Series |
| `RuttenHankelFliess` | 74 | Rutten's Stream Differential Calculus, Coinduction Up-To, and Carlyle–Paz–Fliess Rationality |
| `RuttenShuffleCalculus` | 107 | Rutten Coinductive Stream Calculus: Cauchy Units, Hurwitz Shuffle Rings, and Rational Streams |
| `StreamHadamardShuffle` | 65 | Stream Algebras, Kronecker Matrix-Rational Preservation, and Thue–Morse Cobham Theory |

### Coinductive Stream Calculus, Shuffle Product, and Rational Power Series

`PaperLib.Data.Stream.RationalStreamCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Stream/RationalStreamCalculus.lean) · 132 public theorems · 32 definitions · 1,367 lines

This module develops Rutten's coinductive stream calculus on `Stream' α`, including stream derivatives, coinduction up to equivalence and up to algebraic context, the Cauchy convolution, shuffle, and Hadamard semiring structures on `Stream' R`, the ring equivalence with `PowerSeries R`, and the theory of rational streams over a field `K`.

**Main definitions**

- `PaperLib.Data.Stream.streamDeriv`, `PaperLib.Data.Stream.streamIterDeriv`, `PaperLib.Data.Stream.streamCons`, `PaperLib.Data.Stream.streamUnfold`: coinductive stream operations on `Stream' α`.
- `PaperLib.Data.Stream.IsStreamBisim`, `PaperLib.Data.Stream.IsStreamBisimUpToEqv`, `PaperLib.Data.Stream.StreamContextClosure`, `PaperLib.Data.Stream.IsStreamBisimUpToContext`: bisimulation, bisimulation up to equivalence, and bisimulation up to context over a semiring `R`.
- `PaperLib.Data.Stream.streamCauchyConv`, `PaperLib.Data.Stream.streamShuffleMul`, `PaperLib.Data.Stream.streamHadamardMul`: Cauchy convolution, shuffle product, and Hadamard product on `Stream' R`, with explicit `CommSemiring` / `CommRing` structures and the ring equivalence `PaperLib.Data.Stream.streamEquivPowerSeries`.
- `PaperLib.Data.Stream.streamDerivSpan`, `PaperLib.Data.Stream.IsRationalStream`, `PaperLib.Data.Stream.EventuallyLinearRecurrence`, `PaperLib.Data.Stream.HasRationalGeneratingFunction`: rational streams and their equivalent algebraic characterizations over a field `K`.

**Main results**

- `PaperLib.Data.Stream.streamUpToContext_bisim_eq`: Rutten's coinduction up to context.
- `PaperLib.Data.Stream.streamShuffleMul_tail`, `PaperLib.Data.Stream.streamShuffleMulCommSemiring`: Leibniz derivative law and commutative semiring structure for the shuffle product, proved coinductively.
- `PaperLib.Data.Stream.isRationalStream_iff_eventuallyLinearRecurrence` and `PaperLib.Data.Stream.isRationalStream_iff_hasRationalGeneratingFunction`: equivalence of finite derivative span, eventual linear recurrence, and rational generating function.
- `PaperLib.Data.Stream.isRationalStream_cauchyConv`, `PaperLib.Data.Stream.isRationalStream_shuffle_closed`, and `PaperLib.Data.Stream.isRationalStream_hadamard_closed`: closure of rational streams under Cauchy convolution, shuffle product, and Hadamard product.
- Non-vacuity witnesses: rationality of geometric and Fibonacci streams, and irrationality of the triangular-number indicator stream over any field `K`.
- All results are proved under standard Lean axioms.

**Sources**: [Rutten 2008](https://doi.org/10.2168/lmcs-4(3:9)2008), *Rational streams coalgebraically*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Basold, Hansen, Pin & Rutten 2019](https://doi.org/10.1017/s0960129517000159), *Newton series, coinductively: a comparative study of composition*; [Bonchi, Petrişan, Pous & Rot 2014](https://doi.org/10.1145/2603088.2603149), *Coinduction up-to in a fibrational setting*; [Hansen, Kupke & Rutten 2017](https://doi.org/10.23638/lmcs-13(1:3)2017), *Stream Differential Equations: Specification Formats and Solution Methods*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*


### Rutten's Stream Differential Calculus, Coinduction Up-To, and Carlyle–Paz–Fliess Rationality

`PaperLib.Data.Stream.RuttenHankelFliess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Stream/RuttenHankelFliess.lean) · 74 public theorems · 17 definitions · 1,288 lines

This module builds on `PaperLib.Data.Stream.RationalStreamCalculus` (`PaperLib.Data.Stream`), `PaperLib.Analysis.Approximation.PronyMethod.Hankel`, and `Mathlib.Algebra.LinearRecurrence` to formalize Rutten's stream fundamental theorem, convolution invertibility and quotient derivative rules, coinduction up-to linear and ring closures bridged to `PaperLib.Data.Stream.StreamContextClosure`, and the Carlyle–Paz–Fliess theorem with exact Hankel rank, minimal recurrence order, and `streamDerivSpan` dimension identities, verified under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.Stream.RuttenHankel.streamBrzozowskiDeriv`: abbreviation for `PaperLib.Data.Stream.streamDeriv`.
- `PaperLib.Data.Stream.RuttenHankel.streamConst`, `PaperLib.Data.Stream.RuttenHankel.streamSub`: embedded constant streams and entrywise subtraction.
- `PaperLib.Data.Stream.RuttenHankel.IsStreamConvolutionUnit`, `PaperLib.Data.Stream.RuttenHankel.streamInv`, `PaperLib.Data.Stream.RuttenHankel.streamDiv`: Cauchy convolution units, explicit convolution inverse, and convolution quotient.
- `PaperLib.Data.Stream.RuttenHankel.LinearStreamRelClosure`, `PaperLib.Data.Stream.RuttenHankel.IsBisimulationUpToLinear`, `PaperLib.Data.Stream.RuttenHankel.RingStreamRelClosure`, `PaperLib.Data.Stream.RuttenHankel.IsBisimulationUpToRing`: linear and ring up-to bisimulation congruence closures.
- `PaperLib.Data.Stream.RuttenHankel.IsStreamRational`, `PaperLib.Data.Stream.RuttenHankel.IsStreamLinearRecurrent`, `PaperLib.Data.Stream.RuttenHankel.HasFiniteHankelRank`, `PaperLib.Data.Stream.RuttenHankel.minRecurrenceOrder`, `PaperLib.Data.Stream.RuttenHankel.lacunaryStream`: stream rationality over commutative rings, global linear recurrence, finite Hankel rank, minimal recurrence order, and a lacunary stream.

**Main results**

- `PaperLib.Data.Stream.RuttenHankel.stream_fundamental_eq`, `PaperLib.Data.Stream.RuttenHankel.streamBrzozowskiDeriv_cauchyConv`: fundamental theorem of stream calculus and Cauchy convolution derivative rule.
- `PaperLib.Data.Stream.RuttenHankel.streamConvolution_inv_iff_headIsUnit`, `PaperLib.Data.Stream.RuttenHankel.streamBrzozowskiDeriv_streamInv`, `PaperLib.Data.Stream.RuttenHankel.streamBrzozowskiDeriv_streamDiv`: convolution invertibility criterion and inverse/quotient derivative rules.
- `PaperLib.Data.Stream.RuttenHankel.eq_of_isBisimulationUpToLinear`, `PaperLib.Data.Stream.RuttenHankel.eq_of_isBisimulationUpToRing`: coinduction up-to linear and ring congruences bridged to `PaperLib.Data.Stream.StreamContextClosure`.
- `PaperLib.Data.Stream.RuttenHankel.isStreamRational_iff_isStreamLinearRecurrent`, `PaperLib.Data.Stream.RuttenHankel.fliess_streamRational_iff_finiteHankelRank`, `PaperLib.Data.Stream.RuttenHankel.minRecurrenceOrder_eq_finrank_streamDerivSpan`, `PaperLib.Data.Stream.RuttenHankel.rank_hankel_eq_finrank_streamDerivSpan`, `PaperLib.Data.Stream.RuttenHankel.rank_hankel_eq_minRecurrenceOrder`: Carlyle–Paz–Fliess equivalence and exact Hankel rank, minimal recurrence order, and derivative-span dimension identities.

**Sources**: [Rutten 2008](https://doi.org/10.2168/lmcs-4(3:9)2008), *Rational streams coalgebraically*; [Berstel & Reutenauer 2011](https://doi.org/10.1017/cbo9780511760860), *Noncommutative Rational Series with Applications*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Bonchi, Petrişan, Pous & Rot 2014](https://doi.org/10.1145/2603088.2603149), *Coinduction up-to in a fibrational setting*; [Hansen, Kupke & Rutten 2017](https://doi.org/10.23638/lmcs-13(1:3)2017), *Stream Differential Equations: Specification Formats and Solution Methods*


### Rutten Coinductive Stream Calculus: Cauchy Units, Hurwitz Shuffle Rings, and Rational Streams

`PaperLib.Data.Stream.RuttenShuffleCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Stream/RuttenShuffleCalculus.lean) · 107 public theorems · 9 definitions · 1,170 lines

This module develops Rutten's coinductive stream differential calculus on `Stream' R` over a commutative ring `R` and field `K`, building directly on the coinductive primitives, bisimulation up to algebraic context, and rational power series framework in `PaperLib.Data.Stream.RationalStreamCalculus` (`PaperLib.Data.Stream`), verified under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.Stream.RuttenShuffle.streamConstPrefix`: the constant-head prefix stream `[r] = r :: 0`.
- `PaperLib.Data.Stream.RuttenShuffle.streamCauchyInv`: the recursive/coinductive Cauchy convolution inverse satisfying `a.head = r` and `a' = -r • (s' ×_C a)`.
- `PaperLib.Data.Stream.RuttenShuffle.streamShuffleCommRing`: explicit commutative ring structure on `Stream' R` with pointwise addition and Hurwitz shuffle multiplication (not registered as a global instance).
- `PaperLib.Data.Stream.RuttenShuffle.streamBasis`: the divided-power basis stream `X^{[n]}` taking value `1` at index `n` and `0` elsewhere.
- `PaperLib.Data.Stream.RuttenShuffle.streamShuffleExp`: the Hurwitz shuffle exponential satisfying `exp(s).head = 1` and `exp(s)' = s' ⊗ exp(s)`.
- `PaperLib.Data.Stream.RuttenShuffle.ofPolynomial`, `PaperLib.Data.Stream.RuttenShuffle.IsRationalCauchyStream`: polynomial coefficient embedding into `Stream' R` and rational Cauchy streams `s ×_C Q = P` with `IsUnit (Q.coeff 0)`.

**Main results**

- `PaperLib.Data.Stream.RuttenShuffle.stream_cauchyConvolution_commRing_unit_iff`: characterization of units in the Cauchy convolution ring `(Stream' R, +, ×_C)` as streams with unit head `IsUnit s.head`.
- `PaperLib.Data.Stream.RuttenShuffle.stream_hurwitzShuffle_derivLeibniz_commRing`: head, Leibniz product, negation, and power-rule derivative laws in the Hurwitz shuffle commutative ring.
- `PaperLib.Data.Stream.RuttenShuffle.stream_isRational_iff_finiteDerivSpan`: equivalence over a field `K` between Cauchy-rational streams and finite-dimensionality of `streamDerivSpan K s`.
- Explicit sharpness and rational/irrational stream examples (`not_isUnit_streamX_cauchy`, `isRationalCauchyStream_geom`, `isRationalCauchyStream_fib`, and `not_isRationalCauchyStream_triangularIndicator`).

**Sources**: [Rutten 2008](https://doi.org/10.2168/lmcs-4(3:9)2008), *Rational streams coalgebraically*; [Basold, Hansen, Pin & Rutten 2019](https://doi.org/10.1017/s0960129517000159), *Newton series, coinductively: a comparative study of composition*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Hansen, Kupke & Rutten 2017](https://doi.org/10.23638/lmcs-13(1:3)2017), *Stream Differential Equations: Specification Formats and Solution Methods*


### Stream Algebras, Kronecker Matrix-Rational Preservation, and Thue–Morse Cobham Theory

`PaperLib.Data.Stream.StreamHadamardShuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Stream/StreamHadamardShuffle.lean) · 65 public theorems · 15 definitions · 1,212 lines

Building on the canonical coinductive stream calculus operations and commutative semiring structures of `PaperLib.Data.Stream.RationalStreamCalculus`, this module equips `Stream' R` with commutative ring and `R`-algebra structures for the Cauchy convolution, Hadamard, and Hurwitz shuffle products, establishes Kronecker matrix-rational preservation and causal behavioral differential equation (BDE) synthesis, and proves the characteristic-`2` algebraicity, overlap/cube-freeness, and Cobham base independence of the Thue–Morse stream.

**Main declarations**

- **Stream algebra extensions and Rutten calculus**: `streamScalar`, `powerSeriesHadamard`, `stream_eq_scalar_head_add_X_cauchy_deriv`, `streamDeriv_streamCauchyConv`, `streamCauchyConvAlgebra`, `streamHadamardMulCommRing`, `streamHadamardMulAlgebra`.
- **Hurwitz shuffle ring, algebra, and Leibniz derivation**: `streamShuffleMulCommRing`, `streamShuffleMulAlgebra`, `streamDeriv_streamShuffle`, `streamDeriv_iterate_streamShuffle`, `streamShuffle_geom`, and `streamShuffle_leibnizDerivation_commRing`.
- **Kronecker matrix-rational streams and causal BDE synthesis**: `IsMatrixRationalStream`, `IsCFiniteStream`, `Matrix.kroneckerSum`, `kroneckerVec`, `kronecker_pow`, `kroneckerSum_pow`, `companionMatrix`, closure under `streamHadamardMul`/`streamShuffleMul`/`streamCauchyConv`, equivalence with C-finite streams, rational generating functions, and field-case rational streams (`isMatrixRationalStream_iff_isRationalStream`, `streamHadamard_rationalPreservation_matrix`), `IsCausalStreamOp` (with positive and negative witnesses `isCausalStreamOp_smul`, `isCausalStreamOp_const_add_smul`, `isCausalStreamOp_cauchyConv_left`, `existsUnique_causalBDE_geom`, and `not_isCausalStreamOp_streamDeriv`), `existsUnique_causalBDE`, and `isMatrixRationalStream_of_linearBDE`.
- **Thue–Morse stream, characteristic-2 algebraicity, and Cobham**: `thueMorseStream`, `thueMorseStream_algebraic_char_two`, `thueMorseStream_algebraic_zmod2`, `IsCubeFreeStream`, `isCubeFreeStream_of_isOverlapFreeInf`, `isOverlapFreeInf_thueMorseStream`, `isCubeFreeStream_thueMorseStream`, `not_isOverlapFreeInf_const_false`, and `thueMorseStream_overlapFree_cubeFree`.
- All results are proved under standard Lean axioms.

**Sources**: [Rutten 2008](https://doi.org/10.2168/lmcs-4(3:9)2008), *Rational streams coalgebraically*; [Basold, Hansen, Pin & Rutten 2019](https://doi.org/10.1017/s0960129517000159), *Newton series, coinductively: a comparative study of composition*; [Hansen, Kupke & Rutten 2017](https://doi.org/10.23638/lmcs-13(1:3)2017), *Stream Differential Equations: Specification Formats and Solution Methods*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Allouche & Shallit 1999](https://doi.org/10.1007/978-1-4471-0551-0_1), *The Ubiquitous Prouhet-Thue-Morse Sequence*; [Lothaire 1997](https://doi.org/10.1017/cbo9780511566097), *Combinatorics on Words*; [Christol, Kamae, Mendès France & Rauzy 1980](https://doi.org/10.24033/bsmf.1926), *Suites algébriques, automates et substitutions*


