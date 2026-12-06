# Real

Area `PaperLib.Data.Real` of DeepMind's PaperLib: 3 modules, 226 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DescartesVincentFujiwara/DescartesFujiwaraMahler` | 41 | Descartes's Rule of Signs, VCA Möbius Isolation, Cauchy–Fujiwara Bounds, and Mahler Separation |
| `SignedDigitExactReal/RedundantSignedBinaryStreamExactRealAverage` | 83 | Redundant Signed-Binary Stream Exact Real Representation and Online Arithmetic |
| `SturmIntervalArithmetic/KaucherSturmRoots` | 102 | Moore–Kaucher Interval Arithmetic, Interval Newton, and Sturm–Budan–Fujiwara Roots |

### Descartes's Rule of Signs, VCA Möbius Isolation, Cauchy–Fujiwara Bounds, and Mahler Separation

`PaperLib.Data.Real.DescartesVincentFujiwara.DescartesFujiwaraMahler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Real/DescartesVincentFujiwara/DescartesFujiwaraMahler.lean) · 41 public theorems · 7 definitions · 1,189 lines

This module develops four classical pillars of real and complex polynomial root isolation and quantitative root location unconditionally under standard Lean axioms:

1. **Descartes's Rule of Signs (upper bound and parity)**: `PaperLib.Data.Real.Descartes.descartesSignVariations` counts coefficient sign variations of a real polynomial $p \in \mathbb{R}[X]$ via `List.signVariations`. We establish its algebraic invariance properties (negation, nonzero scaling, multiplication by $X^m$, coefficient reversal, degree bound, nonnegativity vanishing, and endpoint-sign parity) and prove `PaperLib.Data.Real.Descartes.descartes_posRealRoots_le_parity_signVariations`: the positive real root count with multiplicity satisfies $r_+(p) \le V(p)$ with $V(p) - r_+(p)$ even, together with the negative-root counterpart via $p(-X)$.
2. **Vincent–Collins–Akritas (VCA) Möbius interval transformation**: `PaperLib.Data.Real.Descartes.vcaMobiusPoly a b p` maps the open interval $(a, b)$ bijectively to $(0, \infty)$ via $t \mapsto (a + b t)/(1 + t)$, yielding the zero-variation exclusion certificate `PaperLib.Data.Real.Descartes.no_root_Ioo_of_vcaMobiusPoly_signVariations_eq_zero` and the one-variation simple-root isolation certificate: `PaperLib.Data.Real.Descartes.existsUnique_simple_root_Ioo_of_vcaMobiusPoly_signVariations_eq_one`.
3. **Cauchy and Fujiwara root-modulus upper bounds**: `PaperLib.Data.Real.Descartes.cauchyRootBound` over any normed field $K$, its proof `PaperLib.Data.Real.Descartes.norm_le_cauchyRootBound`, and the combined minimum bound `PaperLib.Data.Real.Descartes.cauchyFujiwara_rootModulus_upperBound` extending `Polynomial.fujiwaraBound`.
4. **Hadamard's inequality and Mahler's discriminant root-separation lower bound**: `PaperLib.Data.Real.Descartes.polyDiscriminant`, Hadamard's inequality `PaperLib.Data.Real.Descartes.hadamard_det_sq_le_prod_sum_norm_sq` via Euclidean Gram determinants (`TauCeti`), Mahler's separation bound `PaperLib.Data.Real.Descartes.mignotteMahler_minimumRootSeparation_lowerBound`, and Mignotte's $\ell^2$-norm corollary `PaperLib.Data.Real.Descartes.mignotte_l2_minimumRootSeparation_lowerBound`.

**Main definitions**

- `PaperLib.Data.Real.Descartes.descartesSignVariations`, `PaperLib.Data.Real.Descartes.posRealRootCount`, `PaperLib.Data.Real.Descartes.negRealRootCount`
- `PaperLib.Data.Real.Descartes.vcaMobiusPoly`
- `PaperLib.Data.Real.Descartes.cauchyRootBound`
- `PaperLib.Data.Real.Descartes.polyDiscriminant`

**Main results**

- `PaperLib.Data.Real.Descartes.descartes_posRealRoots_le_parity_signVariations`, `PaperLib.Data.Real.Descartes.descartes_negRealRoots_le_parity_signVariations`
- `PaperLib.Data.Real.Descartes.no_root_Ioo_of_vcaMobiusPoly_signVariations_eq_zero`, `PaperLib.Data.Real.Descartes.existsUnique_simple_root_Ioo_of_vcaMobiusPoly_signVariations_eq_one`
- `PaperLib.Data.Real.Descartes.norm_le_cauchyRootBound`, `PaperLib.Data.Real.Descartes.cauchyFujiwara_rootModulus_upperBound`
- `PaperLib.Data.Real.Descartes.hadamard_det_sq_le_prod_sum_norm_sq`, `PaperLib.Data.Real.Descartes.mignotteMahler_minimumRootSeparation_lowerBound`, `PaperLib.Data.Real.Descartes.mignotte_l2_minimumRootSeparation_lowerBound`

**Sources**: [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*


### Redundant Signed-Binary Stream Exact Real Representation and Online Arithmetic

`PaperLib.Data.Real.SignedDigitExactReal.RedundantSignedBinaryStreamExactRealAverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Real/SignedDigitExactReal/RedundantSignedBinaryStreamExactRealAverage.lean) · 83 public theorems · 19 definitions · 1,326 lines

This module develops the Wiedmer-Boehm-Escardó exact real representation over redundant signed-binary digit streams `d : ℕ → {-1, 0, 1}` (`SignedDigitStream`) with evaluation map `ρ(d) = ∑' n, d_n * 2^{-(n + 1)} ∈ [-1, 1]`, formalized under standard Lean axioms.

**Main results**

- **Signed-digit streams, Cantor compactness, and surjectivity**: `SignedDigitStream`, `signedDigitRealize`, `signedDigitUnitRealize`, Cantor compactness (`signedDigitTopology_compactSpace`), uniform convergence continuity (`continuous_evalSignedDigit_cantor`), and surjectivity onto `[-1, 1]` and `unitInterval` (`signedDigitRealize_surjective_unitInterval`).
- **Baire ultrametric and Lipschitz continuity**: `signedDigitBaireDist` (`2⁻ⁿ` first-disagreement ultrametric), `signedDigitMetricSpace`, `CompactSpace`, `LipschitzWith 2` for `PaperLib.Real.evalSignedDigit`, `LipschitzWith 1` for `signedDigitUnitRealize`, and sharpness witness `lipschitzWith_evalSignedDigit_sharp`.
- **Classical binary carry-propagation discontinuity**: `evalBinaryStream`, `binOneThird`, `binTwoThirds`, and impossibility of bounded-lookahead (`not_exists_boundedLookahead_binaryAvg`) or continuous (`not_exists_continuous_binaryAvg`) midpoint averaging on `{0, 1}` streams.
- **Negation, half-shifts, and online lookahead-2 averaging**: `signedDigitNeg_involutive`, `signedDigitNeg_lipschitz`, `signedDigitHalfShift`, `signedDigitShiftOneHalf`, `coIAvgStream_boundedLookahead`, Baire `2`-Lipschitzness, and `signedDigit_midpointAverage_boundedLookahead_witness`.
- **Online lookahead-3 multiplication and affine half-shifts**: `coIMulStep`, `coIMulStream`, `evalSignedDigit_coIMulStream`, `coIMulStream_boundedLookahead`, `signedDigit_mul_lipschitz`, `signedDigitAffineHalfShift`, and non-vacuity/sharpness witnesses.
- All topological and metric structures on `PaperLib.Real.SignedDigit` and `SignedDigitStream` are provided explicitly rather than registered as global instances.

**Sources**: [Brattka, Hertling & Weihrauch 2008](https://doi.org/10.1007/978-0-387-68546-5_18), *A Tutorial on Computable Analysis*; [Berger 2011](https://doi.org/10.2168/lmcs-7(1:8)2011), *From coinductive proofs to exact real arithmetic: theory and applications*; [Boehm, Cartwright, Riggle & O'Donnell 1986](https://doi.org/10.1145/319838.319860), *Exact real arithmetic: a case study in higher order programming*; [Edalat 1997](https://doi.org/10.2307/421098), *Domains for Computation in Mathematics, Physics and Exact Real Arithmetic*


### Moore–Kaucher Interval Arithmetic, Interval Newton, and Sturm–Budan–Fujiwara Roots

`PaperLib.Data.Real.SturmIntervalArithmetic.KaucherSturmRoots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Real/SturmIntervalArithmetic/KaucherSturmRoots.lean) · 102 public theorems · 23 definitions · 1,464 lines

This module extends Mathlib's `NonemptyInterval`, `PaperLib.NumericalAnalysis.IntervalArithmetic`, and `PaperLib.NumericalAnalysis.RootFinding.IntervalNewton` with partial option-valued interval operations, Kaucher generalized directed intervals, univariate polynomial interval evaluation with Lipschitz width and interval Newton certification, and unified Descartes, Budan–Fourier, Sturm, and Cauchy–Fujiwara root-counting and radius-enclosure theorems.

**Main definitions**

- `PaperLib.NonemptyInterval.inv?`, `PaperLib.NonemptyInterval.div?`, `PaperLib.NonemptyInterval.interOption`, `PaperLib.NonemptyInterval.polyEval`: partial zero-avoiding reciprocal, division, intersection, and polynomial evaluation.
- `PaperLib.NonemptyInterval.polyNewtonStep`: polynomial interval Newton operator.
- `PaperLib.NonemptyInterval.rootEnclosureInterval`: global real-root enclosure interval from Fujiwara's bound.
- `PaperLib.IntervalArithmetic.KaucherInterval`, `PaperLib.IntervalArithmetic.KaucherRealInterval`, `PaperLib.IntervalArithmetic.KaucherInterval.dual`, `PaperLib.IntervalArithmetic.KaucherInterval.singleton`, `PaperLib.IntervalArithmetic.KaucherInterval.IsProper`, `PaperLib.IntervalArithmetic.KaucherInterval.IsImproper`, `PaperLib.IntervalArithmetic.KaucherInterval.meet`, `PaperLib.IntervalArithmetic.KaucherInterval.join`, `PaperLib.IntervalArithmetic.KaucherInterval.width`, `PaperLib.IntervalArithmetic.KaucherInterval.ofNonemptyInterval`, `PaperLib.IntervalArithmetic.KaucherInterval.toNonemptyInterval?`: Kaucher generalized directed intervals, order/lattice operations, directed width, and Moore embedding.

**Main results**

- `PaperLib.NonemptyInterval.eval_mem_polyEval`, `PaperLib.NonemptyInterval.polyEval_mono`, `PaperLib.NonemptyInterval.mul_add_le_add_mul`, `PaperLib.NonemptyInterval.intervalArithmetic_fundamentalInclusion`, `PaperLib.NonemptyInterval.length_polyEval_le`: polynomial interval evaluation, subdistributivity, fundamental inclusion, and Lipschitz width.
- `PaperLib.NonemptyInterval.polyNewtonStep_eq_some_mooreNewtonOp`, `PaperLib.NonemptyInterval.root_mem_polyNewtonStep`, `PaperLib.NonemptyInterval.polyNewton_uniqueRoot`: interval Newton bridge, root enclosure, and contraction / unique-root certification.
- `PaperLib.IntervalArithmetic.KaucherInterval.instPartialOrder`, `PaperLib.IntervalArithmetic.KaucherInterval.instAddCommGroup`, `PaperLib.IntervalArithmetic.KaucherInterval.add_neg_cancel`, `PaperLib.IntervalArithmetic.KaucherInterval.add_sub_cancel_kaucher`, `PaperLib.IntervalArithmetic.KaucherInterval.isProper_sub_iff`: Kaucher generalized inclusion order, additive group laws, and inner-difference properness.
- `PaperLib.Polynomial.descartesRuleOfSigns_parityBound`, `PaperLib.Polynomial.budanFourier_rootCountBound`, `PaperLib.Polynomial.sturmSequence_exactRootCount_on_Ioc`, `PaperLib.Polynomial.cauchyFujiwara_rootRadiusBound`, `PaperLib.NonemptyInterval.mem_rootEnclosureInterval`: Descartes, Budan–Fourier, Sturm exact root count on `(a, b]`, and Cauchy–Fujiwara bounds.

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Neumaier 1990](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Shary 1996](https://doi.org/10.1007/bf02388185), *Algebraic approach to the interval linear static identification, tolerance, and control problems, or one more application of kaucher arithmetic*; [Markov 1996](https://doi.org/10.1007/978-3-642-80350-5_43), *On directed interval arithmetic and its applications*; [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*


