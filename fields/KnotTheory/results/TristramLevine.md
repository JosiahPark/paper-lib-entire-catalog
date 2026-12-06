# Tristram Levine

Area `PaperLib.KnotTheory.TristramLevine` of DeepMind's PaperLib: 9 modules, 405 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 54 | Unit-Circle Root Geometry and One-Sided Tristram--Levine Limits |
| `ClosedBraid/Basic` | 39 | Closed-Braid Tristram--Levine Invariants and Markov-Quotient Descent |
| `ClosedBraid/LoopSymmetry` | 11 | Word-Level Seifert Loop Equivalences and Matrix Symmetries |
| `ClosedBraid/Operations` | 42 | Closed-Braid Symmetries, Connected-Sum and Disjoint-Union Laws, and Loop-Rank Bounds |
| `Jump` | 55 | Semicontinuity, Tristram--Levine Signature Jumps, and the Trefoil Profile |
| `Nullity` | 96 | Hermitian Inertia Indices, Submatrix Interlacing, and Tristram--Levine Nullity |
| `PrimePower` | 68 | Prime-Power Roots of Unity, Vanishing Near `1`, and Tristram's Concordance Invariants |
| `TorusProfile/Diagonalization` | 15 | Canonical Seifert Matrix and Toeplitz Unitary Diagonalization of Two-Strand Torus Braids |
| `TorusProfile/Evaluations` | 25 | Exact Unit-Circle Evaluations, Jumps, and Averaged Signatures of Two-Strand Torus Braids |

### Unit-Circle Root Geometry and One-Sided Tristram--Levine Limits

`PaperLib.KnotTheory.TristramLevine.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TristramLevine/Basic.lean) · 54 public theorems · 3 definitions · 414 lines

Flags: 2 formalization caveats

This module provides shared unit-circle root and chord-geometry helpers in `namespace Circle` together with the foundational definitions and unconditional symmetries of the clockwise and counterclockwise one-sided Tristram--Levine signature limits (`tristramLevineLeftLim`, `tristramLevineRightLim`) and signature jump function (`tristramLevineJump`), their invariance under `S`-equivalence, and their continuity and jump vanishing at nonsingular parameters.

**Main declarations**

- `Circle.exp_ne_one_of_mem_Ioo`, `Circle.exp_ne_one_of_pos_of_lt_two_pi`, `Circle.re_eq_cos_iff`, `Circle.re_exp_pi_div_three`, `Circle.re_exp_two_pi_div_three`, `Circle.exp_pi_div_three_add_conj`, `Circle.exp_two_pi_div_three_add_conj`.
- `TauCeti.KnotTheory.tristramLevineLeftLim`, `TauCeti.KnotTheory.tristramLevineRightLim`, `TauCeti.KnotTheory.tristramLevineJump`, `TauCeti.KnotTheory.averagedTristramLevineSignature_eq_half_add`, `TauCeti.KnotTheory.tristramLevineRightLim_ratCast`, `TauCeti.KnotTheory.tristramLevineLeftLim_ratCast`, `TauCeti.KnotTheory.tristramLevineLeftLim_eq_of_eventually`, `TauCeti.KnotTheory.tristramLevineRightLim_eq_of_eventually`, `TauCeti.KnotTheory.tristramLevineJump_eq_of_eventually`.
- `TauCeti.KnotTheory.tristramLevineSignature_inv_mul_exp`, `TauCeti.KnotTheory.tristramLevineLeftLim_inv`, `TauCeti.KnotTheory.tristramLevineRightLim_inv`, `TauCeti.KnotTheory.tristramLevineJump_inv`, `TauCeti.KnotTheory.tristramLevineJump_one`, `TauCeti.KnotTheory.tristramLevineJump_neg_one`, `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.tristramLevineLeftLim_eq`, `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.tristramLevineRightLim_eq`, `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.tristramLevineJump_eq`.
- `TauCeti.KnotTheory.eventually_tristramLevineSignature_mul_exp_eq_of_det_ne_zero`, `TauCeti.KnotTheory.tristramLevineLeftLim_eq_of_det_ne_zero`, `TauCeti.KnotTheory.tristramLevineRightLim_eq_of_det_ne_zero`, `TauCeti.KnotTheory.tristramLevineJump_eq_zero_of_det_ne_zero`, `TauCeti.KnotTheory.tristramLevineLeftLim_eq_of_alexander_ne_zero`, `TauCeti.KnotTheory.tristramLevineRightLim_eq_of_alexander_ne_zero`, `TauCeti.KnotTheory.tristramLevineJump_eq_zero_of_alexander_ne_zero`.

**Literature-linked results**

- *theorem, close match* — S-equivalence invariance of the one-sided Tristram--Levine signature limits and jump function. (3 declarations; Levine 1969)
- *theorem, close match* — Local constancy of the Tristram--Levine signature and vanishing of signature jumps away from roots of the Alexander polynomial. (4 declarations; Tristram 1969)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Conway 2021](https://doi.org/10.1007/978-3-030-62497-2_2), *The Levine-Tristram Signature: A Survey*; [Matumoto 1977](https://doi.org/10.2969/jmsj/02910067), *On the signature invariants of a non-singular complex sesqui-linear form*; [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*; [Tristram 1969](https://doi.org/10.1017/s0305004100044947), *Some cobordism invariants for links*


### Closed-Braid Tristram--Levine Invariants and Markov-Quotient Descent

`PaperLib.KnotTheory.TristramLevine.ClosedBraid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TristramLevine/ClosedBraid/Basic.lean) · 39 public theorems · 12 definitions · 423 lines

Flags: 3 formalization caveats

This module lifts the defect-repaired Tristram--Levine nullity, reduced nullity, clockwise and counterclockwise one-sided signature limits, signature jumps, and averaged Tristram--Levine signatures to closed Artin braids (`TauCeti.MarkovBraid`), proves word independence and full Markov invariance, and descends all six invariants together with `tristramLevineSignature` to the Markov-equivalence quotient `TauCeti.MarkovQuotient`.

**Main declarations**

- `TauCeti.BraidWord.tristramLevineNullity_seifertMatrix_add_unused_eq_of_toBraid_eq`: word independence of the defect-repaired Seifert-matrix nullity away from `ω = 1`.
- `TauCeti.MarkovBraid.tristramLevineNullity`, `TauCeti.MarkovBraid.reducedTristramLevineNullity`, `TauCeti.MarkovBraid.tristramLevineLeftLim`, `TauCeti.MarkovBraid.tristramLevineRightLim`, `TauCeti.MarkovBraid.tristramLevineJump`, `TauCeti.MarkovBraid.averagedTristramLevineSignature`: closed-braid Tristram--Levine invariants on `MarkovBraid`, with `_def`, word-evaluation, eventually-constant evaluation, conjugation, and circle-inversion lemmas.
- `TauCeti.MarkovEquiv.tristramLevineNullity_eq`, `TauCeti.MarkovEquiv.tristramLevineLeftLim_eq`, `TauCeti.MarkovEquiv.tristramLevineRightLim_eq`, `TauCeti.MarkovEquiv.tristramLevineJump_eq`, `TauCeti.MarkovEquiv.averagedTristramLevineSignature_eq`: Markov invariance theorems.
- `TauCeti.MarkovQuotient.tristramLevineSignature`, `TauCeti.MarkovQuotient.tristramLevineNullity`, `TauCeti.MarkovQuotient.tristramLevineLeftLim`, `TauCeti.MarkovQuotient.tristramLevineRightLim`, `TauCeti.MarkovQuotient.tristramLevineJump`, `TauCeti.MarkovQuotient.averagedTristramLevineSignature`: quotient invariants on `MarkovQuotient`.

**Literature-linked results**

- *theorem, close match* — Markov-equivalence (link isotopy) invariance of closed-braid Tristram--Levine nullity, one-sided signature limits, jumps, and averaged signature. (5 declarations; Tristram 1969)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Tristram 1969](https://doi.org/10.1017/s0305004100044947), *Some cobordism invariants for links*; [Kauffman & Taylor 1976](https://doi.org/10.1090/s0002-9947-1976-0388373-0), *Signature of Links*


### Word-Level Seifert Loop Equivalences and Matrix Symmetries

`PaperLib.KnotTheory.TristramLevine.ClosedBraid.LoopSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TristramLevine/ClosedBraid/LoopSymmetry.lean) · 11 public theorems · 4 definitions · 404 lines

This module establishes word-level bijections on Seifert loops and exact Seifert matrix identities for Artin braid words under strand inclusion (`BraidWord.strandIncl`), disjoint union (`BraidWord.disjointUnion`), reversed strand flip (`BraidWord.flip w.reverse`), and reversed mirror reflection (`BraidWord.mirror w.reverse`).

**Main declarations**

- `TauCeti.BraidWord.isSeifertLoop_strandIncl_iff`, `TauCeti.BraidWord.seifertLoopsStrandInclEquiv`: invariance of Seifert loops under `strandIncl`.
- `TauCeti.BraidWord.seifertLoopsDisjointUnionEquiv`, `TauCeti.BraidWord.submatrix_seifertMatrix_disjointUnion`: loop-basis bijection and block-diagonal Seifert matrix identity for `w₁.disjointUnion w₂`.
- `TauCeti.BraidWord.isSeifertLoop_flip_reverse_iff`, `TauCeti.BraidWord.seifertLoopsReverseFlipEquiv`, `TauCeti.BraidWord.submatrix_seifertMatrix_reverse_flip`: loop-basis bijection and transpose identity `V(flip w.reverse) ≅ V(w)ᵀ`.
- `TauCeti.BraidWord.isSeifertLoop_mirror_reverse_iff`, `TauCeti.BraidWord.seifertLoopsReverseMirrorEquiv`, `TauCeti.BraidWord.submatrix_seifertMatrix_reverse_mirror`: loop-basis bijection and negation identity `V(mirror w.reverse) ≅ -V(w)`.

**Literature-linked results**

- *theorem, close match* — Block-diagonalization under disjoint union, transposition under reversed strand flip, and negation under reversed mirror reflection for braid-word Seifert matrices. (3 declarations; Lickorish 1997)

**Sources**: Birman 1974, *Braids, Links, and Mapping Class Groups*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Closed-Braid Symmetries, Connected-Sum and Disjoint-Union Laws, and Loop-Rank Bounds

`PaperLib.KnotTheory.TristramLevine.ClosedBraid.Operations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TristramLevine/ClosedBraid/Operations.lean) · 42 public theorems · 1 definitions · 548 lines

This module develops word-evaluation formulas for one-sided limits and jumps, discrete braid symmetries (strand reversal, orientation reversal, group inversion, mirror reflection, and amphicheirality), connected-sum and disjoint-union laws for signature, nullity (with the `+ 1` shift for disjoint unions away from `ω = 1`), and, under nonzero Alexander polynomial hypotheses, one-sided limits, jumps, and averaged signature, Murasugi--Tristram loop-rank and word-length bounds, and the semigroup homomorphism `MarkovQuotient.tristramLevineSignatureMulHom`.

**Main declarations**

- `TauCeti.MarkovBraid.tristramLevineLeftLim_eq_of_toBraid_eq`, `TauCeti.MarkovBraid.tristramLevineRightLim_eq_of_toBraid_eq`, `TauCeti.MarkovBraid.tristramLevineJump_eq_of_toBraid_eq`: word evaluations of one-sided limits and signature jumps.
- `TauCeti.MarkovBraid.tristramLevineSignature_strandRev`, `TauCeti.MarkovBraid.tristramLevineNullity_strandRev`, `TauCeti.MarkovBraid.tristramLevineSignature_reverse`, `TauCeti.MarkovBraid.tristramLevineNullity_reverse`, `TauCeti.MarkovBraid.tristramLevineSignature_inv`, `TauCeti.MarkovBraid.tristramLevineNullity_inv`, `TauCeti.MarkovBraid.tristramLevineSignature_mirror`, `TauCeti.MarkovBraid.tristramLevineNullity_mirror`, `TauCeti.MarkovBraid.tristramLevineJump_mirror`, `TauCeti.MarkovBraid.averagedTristramLevineSignature_mirror`, `TauCeti.MarkovBraid.IsAmphicheiral.tristramLevineSignature_eq_zero`, `TauCeti.MarkovBraid.IsAmphicheiral.tristramLevineJump_eq_zero`, `TauCeti.MarkovBraid.IsAmphicheiral.averagedTristramLevineSignature_eq_zero`: discrete braid symmetries and amphicheirality vanishing theorems.
- `TauCeti.MarkovBraid.tristramLevineSignature_connectedSum`, `TauCeti.MarkovBraid.tristramLevineNullity_connectedSum`, `TauCeti.MarkovBraid.tristramLevineSignature_disjointUnion`, `TauCeti.MarkovBraid.tristramLevineNullity_disjointUnion_of_ne_one`, `TauCeti.MarkovBraid.tristramLevineLeftLim_connectedSum_of_alexander_ne_zero`, `TauCeti.MarkovBraid.tristramLevineRightLim_connectedSum_of_alexander_ne_zero`, `TauCeti.MarkovBraid.tristramLevineJump_connectedSum_of_alexander_ne_zero`, `TauCeti.MarkovBraid.averagedTristramLevineSignature_connectedSum_of_alexander_ne_zero`, `TauCeti.MarkovBraid.tristramLevineLeftLim_disjointUnion_of_alexander_ne_zero`, `TauCeti.MarkovBraid.tristramLevineRightLim_disjointUnion_of_alexander_ne_zero`, `TauCeti.MarkovBraid.tristramLevineJump_disjointUnion_of_alexander_ne_zero`, `TauCeti.MarkovBraid.averagedTristramLevineSignature_disjointUnion_of_alexander_ne_zero`: connected-sum and disjoint-union laws.
- `TauCeti.MarkovBraid.abs_tristramLevineSignature_add_nullity_seifertMatrix_le`, `TauCeti.MarkovBraid.abs_tristramLevineSignature_add_tristramLevineNullity_le`, `TauCeti.MarkovBraid.abs_tristramLevineSignature_add_tristramLevineNullity_le_of_usesAllLevels`: Murasugi--Tristram loop-rank and word-length bounds.
- `TauCeti.MarkovQuotient.tristramLevineSignatureMulHom`: semigroup homomorphism from `MarkovQuotient` to `Multiplicative ℤ`.

**Literature-linked results**

- *theorem, broader than source* — Generalizes Murasugi's classical signature (ω = -1) mirror negation, orientation invariance, amphicheirality vanishing, and connected-sum/disjoint-union additivity to all complex parameters ω. (5 declarations; Murasugi 1965)
- *theorem, close match* — Connected-sum and disjoint-union additivity laws for Tristram--Levine signature and nullity (including η_ω(L_1 ⊔ L_2) = η_ω(L_1) + η_ω(L_2) + 1 for ω ≠ 1) and loop-rank bounds. (5 declarations; Tristram 1969)
- *theorem, close match* — Mirror negation, amphicheiral vanishing, and connected-sum additivity of Tristram--Levine signature jumps and averaged signatures. (6 declarations; Levine 1969)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Conway 2021](https://doi.org/10.1007/978-3-030-62497-2_2), *The Levine-Tristram Signature: A Survey*; [Murasugi 1965](https://doi.org/10.1090/s0002-9947-1965-0171275-5), *On a Certain Numerical Invariant of Link Types*; [Tristram 1969](https://doi.org/10.1017/s0305004100044947), *Some cobordism invariants for links*; [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*


### Semicontinuity, Tristram--Levine Signature Jumps, and the Trefoil Profile

`PaperLib.KnotTheory.TristramLevine.Jump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TristramLevine/Jump.lean) · 55 public theorems · 0 definitions · 663 lines

Building on the core one-sided limits (`tristramLevineLeftLim`, `tristramLevineRightLim`), jump function (`tristramLevineJump`), unconditional symmetries, `S`-equivalence invariance, and nonsingular continuity defined in and re-exported from `PaperLib.KnotTheory.TristramLevine.Basic`, this module develops lower semicontinuity of Hermitian inertia indices over `RCLike` scalars, one-sided limits near `ω = 1`, punctured-neighborhood parity, evenness and jump--nullity bounds, block additivity, metabolic vanishing and algebraic concordance invariance, prime-power nullity and jump vanishing, and the complete unit-circle profile of the trefoil knot.

**Main declarations**

- `Matrix.IsHermitian.eventually_posInertia_le_of_continuousAt`, `Matrix.IsHermitian.eventually_negInertia_le_of_continuousAt`, `Matrix.IsHermitian.eventually_abs_signature_sub_le_nullity_sub_of_continuousAt`.
- `TauCeti.KnotTheory.even_tristramLevineJump`, `TauCeti.KnotTheory.abs_tristramLevineJump_le_two_mul_nullity`, `TauCeti.KnotTheory.abs_averagedTristramLevineSignature_sub_le_nullity`, `TauCeti.KnotTheory.tristramLevineJump_fromBlocks_zero`.
- `TauCeti.KnotTheory.IsMetabolicSeifertMatrix.tristramLevineJump_eq_zero`, `TauCeti.KnotTheory.IntegralSquareMatrix.IsAlgebraicallySlice.tristramLevineJump_eq_zero`, `TauCeti.KnotTheory.IntegralSquareMatrix.AlgebraicallyConcordant.tristramLevineJump_eq`, `TauCeti.KnotTheory.tristramLevineNullity_eq_zero_of_pow_prime_pow_eq_one`, `TauCeti.KnotTheory.tristramLevineJump_eq_zero_of_pow_prime_pow_eq_one`.
- `TauCeti.KnotTheory.tristramLevineSignature_trefoilSeifertMatrix`, `TauCeti.KnotTheory.tristramLevineNullity_trefoilSeifertMatrix`, `TauCeti.KnotTheory.tristramLevineJump_trefoilSeifertMatrix_exp_pi_div_three`, `TauCeti.KnotTheory.averagedTristramLevineSignature_trefoilSeifertMatrix`.

**Literature-linked results**

- *theorem, close match* — Evenness of Tristram--Levine signature jumps, jump--nullity bound |j_ω(V)| ≤ 2 η_ω(V), metabolic vanishing, and algebraic concordance invariance. (5 declarations; Levine 1969)
- *theorem, close match* — Deviation bounds between the pointwise Tristram--Levine signature, one-sided limits, and averaged signature controlled by the point nullity. (3 declarations; Matumoto 1977)
- *theorem, close match* — Vanishing of nullity and jumps at prime-power roots of unity and complete unit-circle signature profile of the trefoil. (4 declarations; Tristram 1969)
- *theorem, close match* — Lower semicontinuity of Hermitian positive and negative inertia indices under continuous matrix perturbations. (2 declarations; Horn & Johnson 1985)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Conway 2021](https://doi.org/10.1007/978-3-030-62497-2_2), *The Levine-Tristram Signature: A Survey*; [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*; [Matumoto 1977](https://doi.org/10.2969/jmsj/02910067), *On the signature invariants of a non-singular complex sesqui-linear form*; [Tristram 1969](https://doi.org/10.1017/s0305004100044947), *Some cobordism invariants for links*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*


### Hermitian Inertia Indices, Submatrix Interlacing, and Tristram--Levine Nullity

`PaperLib.KnotTheory.TristramLevine.Nullity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TristramLevine/Nullity.lean) · 96 public theorems · 5 definitions · 1,133 lines

Flags: 1 formalization caveat

This module develops matrix nullity over fields and `RCLike` scalars, Hermitian inertia indices and Sylvester's law of inertia, Cauchy interlacing and low-rank Hermitian perturbation bounds, and the Tristram--Levine nullity and reduced (Kauffman--Taylor) link nullity of Seifert matrices.

**Main declarations**

- `Matrix.nullity`, `Matrix.rank_add_nullity`, `Matrix.nullity_congr`, `Matrix.nullity_fromBlocks_zero`, `Matrix.nullity_realify`.
- `Matrix.IsHermitian.posInertia`, `Matrix.IsHermitian.negInertia`, `Matrix.IsHermitian.posInertia_congr`, `Matrix.IsHermitian.negInertia_congr`, `Matrix.IsHermitian.posInertia_submatrix_le`, `Matrix.IsHermitian.abs_signature_sub_submatrix_le`, `Matrix.IsHermitian.posInertia_add_le`, `Matrix.IsHermitian.abs_signature_add_sub_le`, `Matrix.IsHermitian.abs_signature_add_sub_eq_zero_or_two`.
- `TauCeti.KnotTheory.tristramLevineNullity`, `TauCeti.KnotTheory.reducedTristramLevineNullity`, `TauCeti.KnotTheory.tristramLevineNullity_eq_nullity_alexanderMatrix`, `TauCeti.KnotTheory.tristramLevineNullity_eq_zero_iff`, `TauCeti.KnotTheory.tristramLevineNullity_enlargeColumn_of_ne_one`, `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.tristramLevineNullity_eq`, `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.reducedTristramLevineNullity_eq`.

**Literature-linked results**

- *theorem, exact match* — Sylvester's law of inertia under congruence, Cauchy interlacing for principal submatrices, and Weyl/low-rank inertia inequalities for Hermitian matrices. (8 declarations; Horn & Johnson 1985)
- *theorem, broader than source* — Generalizes Murasugi's signature--nullity parity and genus-size inequalities from ω = -1 to arbitrary ω : ℂ. (2 declarations; Murasugi 1965)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Tristram 1969](https://doi.org/10.1017/s0305004100044947), *Some cobordism invariants for links*; [Kauffman & Taylor 1976](https://doi.org/10.1090/s0002-9947-1976-0388373-0), *Signature of Links*; [Murasugi 1965](https://doi.org/10.1090/s0002-9947-1965-0171275-5), *On a Certain Numerical Invariant of Link Types*


### Prime-Power Roots of Unity, Vanishing Near `1`, and Tristram's Concordance Invariants

`PaperLib.KnotTheory.TristramLevine.PrimePower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TristramLevine/PrimePower.lean) · 68 public theorems · 3 definitions · 911 lines

This module establishes local vanishing of `tristramLevineSignature` near `ω = 1`, prime-power cyclotomic divisibility in `ℤ[T;T⁻¹]`, and Tristram's prime-power concordance invariants:

1. **Desingularization near `ω = 1`**: `i (Vᵀ - V)` is Hermitian with signature `0`; when `(V - Vᵀ).det ≠ 0`, `desingularizedTristramLevineForm V` forces `tristramLevineSignature V z = 0` near `1` on `Circle` and `averagedTristramLevineSignature V 1 = 0`.
2. **Cyclotomic divisibility**: over any characteristic-zero domain `S`, `f : ℤ[T;T⁻¹]` vanishes at a primitive `p ^ k`-th root of unity (`1 ≤ k`) iff `(cyclotomic (p ^ k) ℤ).toLaurent ∣ f`, which implies `(p : ℤ) ∣ f(1)` and forbids roots of unity of order `p ^ m` when `¬ (p : ℤ) ∣ f(1)`.
3. **Tristram's prime-power theorem**: when `¬ (p : ℤ) ∣ (V - Vᵀ).det`, `alexander V` never vanishes at `p ^ m`-th roots of unity, `averagedTristramLevineSignature` equals `tristramLevineSignature`, and `tristramLevineSignature` vanishes on slice matrices and is invariant under concordance.
4. **Non-torsion and sharpness**: positive orthogonal multiples of `trefoilSeifertMatrix` are non-slice, while composite order `6` and `3`-divisible determinant give singular roots.

**Main declarations**

- `desingularizedTristramLevineForm`, `eventually_tristramLevineSignature_nhds_one_eq_zero`, `averagedTristramLevineSignature_one_of_det_sub_transpose_ne_zero`, `averagedTristramLevineSignature_one_matrix`: local vanishing near `1` and identity sharpness.
- `LaurentPolynomial.exists_eq_T_mul_toLaurent`, `LaurentPolynomial.eval₂_intCast_eq_zero_iff_cyclotomic_toLaurent_dvd`, `LaurentPolynomial.dvd_eval₂_one_of_isPrimitiveRoot_prime_pow`, `LaurentPolynomial.eval₂_ne_zero_of_pow_prime_pow_eq_one`: cyclotomic divisibility in `ℤ[T;T⁻¹]`.
- `eval₂_alexander_ne_zero_of_pow_prime_pow_eq_one`, `det_tristramLevineForm_ne_zero_of_pow_prime_pow_eq_one`, `averagedTristramLevineSignature_eq_of_pow_prime_pow_eq_one`, `IsMetabolicSeifertMatrix.tristramLevineSignature_eq_zero_of_pow_prime_pow_eq_one`, `IsAlgebraicallySlice.tristramLevineSignature_eq_zero_of_pow_prime_pow_eq_one`, `AlgebraicallyConcordant.tristramLevineSignature_eq_of_pow_prime_pow_eq_one`: Tristram's prime-power nonsingularity, slice vanishing, and concordance invariance.
- `IntegralSquareMatrix.orthogonalSumPow`, `not_isAlgebraicallySlice_orthogonalSumPow_trefoilSeifertMatrix`, `threeDivisibleSeifertMatrix`: infinite-order trefoil concordance witness and composite/`p`-divisible sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Tristram's prime-power theorem: knot Alexander polynomials never vanish at prime-power roots of unity, so unaveraged signatures at p^m-th roots of unity are algebraic concordance invariants vanishing on slice matrices. (4 declarations; Tristram 1969)
- *theorem, close match* — Local vanishing of the Tristram--Levine signature near ω = 1 when det(V - Vᵀ) ≠ 0 and infinite-order non-sliceness of positive orthogonal multiples of the trefoil. (3 declarations; Levine 1969)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Tristram 1969](https://doi.org/10.1017/s0305004100044947), *Some cobordism invariants for links*; [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*


### Canonical Seifert Matrix and Toeplitz Unitary Diagonalization of Two-Strand Torus Braids

`PaperLib.KnotTheory.TristramLevine.TorusProfile.Diagonalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TristramLevine/TorusProfile/Diagonalization.lean) · 15 public theorems · 5 definitions · 584 lines

This module constructs the canonical `m`-letter braid word `BraidWord.torusBraidWord m` for the two-strand torus braid `MarkovBraid.twoStrand m = ⟨1, σ₀^m⟩`, identifies its `(m - 1) × (m - 1)` lower-bidiagonal Toeplitz Seifert matrix `BraidWord.torusTwoSeifertMatrix (m - 1)`, and diagonalizes its Hermitian Toeplitz tridiagonal Tristram--Levine form via phase-gauge conjugation and the discrete sine transform `MarkovBraid.torusTwoUnitary`.

**Main declarations**

- `TauCeti.BraidWord.torusBraidWord`, `TauCeti.BraidWord.usesAllLevels_torusBraidWord`, `TauCeti.BraidWord.isSeifertLoop_torusBraidWord_iff`, `TauCeti.BraidWord.seifertLoopsTorusBraidWordEquiv`, `TauCeti.BraidWord.torusTwoSeifertMatrix`, `TauCeti.BraidWord.submatrix_seifertMatrix_torusBraidWord`: canonical `m`-letter word `σ₀^m` and explicit `(m - 1) × (m - 1)` bidiagonal Toeplitz Seifert matrix.
- `TauCeti.MarkovBraid.tristramLevineSignature_twoStrand_one`: vanishing of the signature of `twoStrand m` at `ω = 1`.
- `TauCeti.MarkovBraid.torusTwoEigenvalue`, `TauCeti.MarkovBraid.torusTwoUnitary`, `TauCeti.MarkovBraid.conjTranspose_mul_torusTwoUnitary`, `TauCeti.MarkovBraid.isUnit_det_torusTwoUnitary`, `TauCeti.MarkovBraid.conjTranspose_torusTwoUnitary_mul_tristramLevineForm`: Toeplitz unitary diagonalization of `tristramLevineForm (torusTwoSeifertMatrix (m - 1))`.

**Literature-linked results**

- *theorem, narrower than source* — Explicit bidiagonal Toeplitz Seifert matrix, eigenvalues, and unitary diagonalization of the Tristram--Levine form for two-strand torus links (2, m), a special case of Litherland's torus-knot signature formulas. (3 declarations; Litherland 1979)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Litherland 1979](https://doi.org/10.1007/bfb0063191), *Signatures of iterated torus knots*


### Exact Unit-Circle Evaluations, Jumps, and Averaged Signatures of Two-Strand Torus Braids

`PaperLib.KnotTheory.TristramLevine.TorusProfile.Evaluations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TristramLevine/TorusProfile/Evaluations.lean) · 25 public theorems · 3 definitions · 774 lines

Using the Toeplitz unitary diagonalization from `PaperLib.KnotTheory.TristramLevine.TorusProfile.Diagonalization`, this module establishes the exact unit-circle step-function formulas for the Tristram--Levine signature and nullity of all two-strand torus braids `TauCeti.MarkovBraid.twoStrand m = ⟨1, σ₀^m⟩` (`1 ≤ m`), Murasugi specializations at `ω = -1`, complete classification of signature jumps on `Circle`, global agreement of averaged and unaveraged signatures for odd `m`, and the `-1 ≠ 0` parity separation at `ω = 1` for even `m`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.TristramLevine.torusTwoPosCount`, `PaperLib.KnotTheory.TristramLevine.torusTwoZeroCount`: strict and equality threshold counts `N_>^{(m)}(ω)` and `N_=^{(m)}(ω)` for `2 j < m` on `Circle`.
- `PaperLib.KnotTheory.TristramLevine.torusTwoRoot`: upper-semicircle Alexander roots `ω_j^+(m) = exp(i (m - 2j) π / m)` of `twoStrand m`.

**Main results**

- `PaperLib.KnotTheory.TristramLevine.torusTwoZeroCount_le_one`, `PaperLib.KnotTheory.TristramLevine.tristramLevineSignature_twoStrand_zero`, `PaperLib.KnotTheory.TristramLevine.tristramLevineNullity_twoStrand_of_ne_one`, `PaperLib.KnotTheory.TristramLevine.tristramLevineSignature_twoStrand_of_ne_one`, `PaperLib.KnotTheory.TristramLevine.tristramLevineNullity_twoStrand_neg_one`, `PaperLib.KnotTheory.TristramLevine.tristramLevineSignature_twoStrand_neg_one`: exact threshold step-function formulas on `Circle \ {1}` and Murasugi specializations at `ω = -1`.
- `PaperLib.KnotTheory.TristramLevine.re_torusTwoRoot`, `PaperLib.KnotTheory.TristramLevine.tristramLevineNullity_twoStrand_torusTwoRoot`, `PaperLib.KnotTheory.TristramLevine.tristramLevineSignature_twoStrand_torusTwoRoot`, `PaperLib.KnotTheory.TristramLevine.tristramLevineLeftLim_twoStrand_torusTwoRoot`, `PaperLib.KnotTheory.TristramLevine.tristramLevineRightLim_twoStrand_torusTwoRoot`, `PaperLib.KnotTheory.TristramLevine.tristramLevineJump_twoStrand_torusTwoRoot`, `PaperLib.KnotTheory.TristramLevine.averagedTristramLevineSignature_twoStrand_torusTwoRoot`, `PaperLib.KnotTheory.TristramLevine.tristramLevineJump_twoStrand_torusTwoRoot_inv`, `PaperLib.KnotTheory.TristramLevine.averagedTristramLevineSignature_twoStrand_torusTwoRoot_inv`, `PaperLib.KnotTheory.TristramLevine.tristramLevineJump_twoStrand_eq_zero_of_ne_torusTwoRoot`, `PaperLib.KnotTheory.TristramLevine.averagedTristramLevineSignature_twoStrand_eq_of_ne_one`, `PaperLib.KnotTheory.TristramLevine.tristramLevineRightLim_twoStrand_one`, `PaperLib.KnotTheory.TristramLevine.tristramLevineLeftLim_twoStrand_one`, `PaperLib.KnotTheory.TristramLevine.averagedTristramLevineSignature_twoStrand_one`, `PaperLib.KnotTheory.TristramLevine.averagedTristramLevineSignature_twoStrand_odd_eq`, `PaperLib.KnotTheory.TristramLevine.averagedTristramLevineSignature_twoStrand_even_one`: jump classification on `Circle`, parity split at `ω = 1`, global agreement for odd `m`, and `-1 ≠ 0` separation for even `m`.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


