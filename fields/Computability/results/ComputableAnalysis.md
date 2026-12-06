# Computable Analysis

Area `PaperLib.Computability.ComputableAnalysis` of DeepMind's PaperLib: 35 modules, 1,812 public theorems, 364 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BanachMazur` | 56 | Banach--Mazur Computability, Finite Indexed Products, and Effective Limits |
| `BanachSpace/Defs` | 54 | Computable Banach Spaces, Rational Combinations, and Cauchy Representations |
| `BanachSpace/Operations` | 16 | Computable Banach Vector Operations, Operator Combinations, and Witnesses |
| `BanachStructure` | 21 | Pour-El–Richards Axiomatic Computability Structures on Banach Spaces |
| `BishopReal/Arithmetic` | 109 | Constructive Ordered-Ring Operations on Bishop Reals |
| `BishopReal/Basic` | 63 | Constructive Bishop Real Numbers: Order, Equivalence, and Splitting |
| `BishopReal/Classical` | 64 | Classical Isomorphism of Bishop Reals with `ℝ` and Classical Omniscience Principles |
| `BishopReal/Omniscience` | 47 | Constructive Sequence Convergence, Omniscience Principles, and the Anti-Specker Property |
| `BishopReal/Rat` | 265 | Constructive Rational Fractions for Bishop Real Analysis |
| `BishopReal/Reciprocal` | 39 | Constructive Reciprocals, Powers, and Binary Series on Bishop Reals |
| `CauchyReal` | 51 | Admissible Cauchy Reals versus Naive Decimal Expansions |
| `ComputableRat` | 46 | Computable Rational Maps and Effective Integer Arithmetic |
| `ComputableReal` | 72 | Computable Real Numbers and Computable Sequences of Reals |
| `Continuity` | 22 | Topological Continuity and Partial Cartesian Pairing of Represented Maps |
| `EffectiveEncoding` | 76 | Effective Encodings, Binary Trees, and Enumerations for Computable Analysis |
| `ElementaryFunctions` | 16 | Computability of Trigonometric Functions, $\pi$, and Effective Root Finding |
| `EuclideanSets` | 106 | Computable Euclidean Sets, Rational Balls and Boxes, and Real Vector Functions |
| `LeftComputableReal` | 57 | Left- and Right-Computable Reals, Specker–Turing Halting Reals, and Semi-Computable Functions |
| `Omniscience/Hierarchy` | 29 | Reductions and Strict Separations in the Weihrauch Omniscience Hierarchy |
| `Omniscience/Parallelization` | 36 | Canonical Omniscience Problems and the Parallelization Equivalence for $\mathrm{WKL}$ |
| `OracleReal` | 104 | Dyadic Real Oracles, Oracle Turing Machines on Reals, and Continuity |
| `PACTree` | 35 | Computable Trees with Only Computable Paths and Isolated Path Listings |
| `PourElRichards/Bounded` | 12 | Closed Linear Operators and the Bounded Case of the Pour-El–Richards First Main Theorem |
| `PourElRichards/Equivalence` | 5 | Four-Way Equivalence and Separation Witnesses for the Pour-El–Richards First Main Theorem |
| `PourElRichards/Unbounded` | 1 | The Unbounded Case of the Pour-El–Richards First Main Theorem |
| `PowerSeries` | 43 | Computable Complex Representation and Effective Power Series Convergence |
| `RepresentedSpace` | 73 | Represented Spaces, Realizers, and Computable Maps |
| `SemiComputableReal` | 20 | Semi-Computable and Weakly Computable Real Numbers |
| `SolovayReducibility` | 42 | Solovay and S2a Reducibilities on Real Numbers |
| `SolvabilityComplexity` | 25 | Computational Problems, Oracle Algebraic Trees, and Solvability Complexity Index $1$ |
| `Trigonometric` | 16 | Computability of `π`, Trigonometric, and Logarithmic Functions |
| `WeihrauchDegree/Basic` | 34 | Partial Realizers and Computable Weihrauch Reducibility |
| `WeihrauchDegree/Lattice` | 33 | Join-Semilattice of Weihrauch Degrees and Parallelization Closure |
| `WordMachine` | 99 | Prefix-Monotone Word Machines and Type-2 Stream Computability |
| `ZhengWeihrauch` | 25 | The Zheng–Weihrauch Arithmetic Hierarchy of Real Numbers |

### Banach--Mazur Computability, Finite Indexed Products, and Effective Limits

`PaperLib.Computability.ComputableAnalysis.BanachMazur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/BanachMazur.lean) · 56 public theorems · 8 definitions · 1,049 lines

This module develops finite indexed product representations, Banach--Mazur sequential computability between represented spaces, uniform effective convergence of single and double real sequences under the Cauchy representation `cauchyRepReal`, and the semi-decidability of strict rational order cuts:

- **Finite indexed product representations**: `Weihrauch.Representation.piFin` on `∀ i : Fin n, X i`, `Weihrauch.Representation.piEquivFin` along any bijection `e : ι ≃ Fin n`, and `Weihrauch.Representation.piFintype` on `∀ i : ι, X i` for arbitrary `[Fintype ι]` (requiring zero `[Encodable ι]` or `[DecidableEq ι]` structure), with reindexing computable equivalence and coordinate/point/map/sequence characterizations.
- **Banach--Mazur computability**: `Computability.IsBanachMazurComputable` for partial and total maps, implication from Borel--Turing computability, closure under identity, computable constants, and composition, computable-point preservation, representation-equivalence invariance, coordinatewise characterization into `Representation.piFintype`, equivalence with restriction to `{x : X // δX.IsComputablePoint x}`, and a continuous non-Banach--Mazur witness on `ℝ`.
- **Effective limits and semi-decidable rational cuts on `ℝ`**: effective convergence of single and double computable sequences (`isComputablePoint_cauchyRepReal_of_effective_limit`, `isComputableMap_nat_prod_cauchyRepReal_iff`, `isComputableMap_nat_cauchyRepReal_of_double_limit`, `isComputableMap_nat_cauchyRepReal_of_abs_sub_le`), and recursive enumerability (plus non-decidability sharpness) of strict rational cuts (`rePred_lt_rat_of_isComputableMap_nat_cauchyRepReal`, `rePred_rat_lt_of_isComputableMap_nat_cauchyRepReal`, `exists_computable_seq_not_computablePred_pos`).

**Main declarations**

- `Weihrauch.Representation.piFin`, `Weihrauch.Representation.piEquivFin`, `Weihrauch.Representation.piFintype`, `Weihrauch.Representation.computablyEquiv_piEquivFin`, `Computability.isComputableMap_eval_piFintype`, `Computability.isComputableMap_piFintype_lift_iff`, `Computability.isComputableMap_natRep_piFintype_iff`, `Computability.isComputablePoint_piFintype_iff`.
- `Computability.IsBanachMazurComputable`, `Computability.IsComputableMap.isBanachMazurComputable`, `Computability.IsBanachMazurComputable.comp`, `Computability.IsBanachMazurComputable.isComputablePoint_of_mem`, `Weihrauch.Representation.ComputablyEquiv.isBanachMazurComputable_congr`, `Computability.isBanachMazurComputable_piFintype_iff`, `Computability.isBanachMazurComputable_iff_restrict_isComputablePoint`, `Computability.exists_isContinuousMap_and_not_isBanachMazurComputable_cauchyRepReal`.
- `Computability.isComputablePoint_cauchyRepReal_of_effective_limit`, `Computability.isComputableMap_nat_prod_cauchyRepReal_iff`, `Computability.isComputableMap_nat_cauchyRepReal_of_double_limit`, `Computability.isComputableMap_nat_cauchyRepReal_of_abs_sub_le`, `Computability.rePred_lt_rat_of_isComputableMap_nat_cauchyRepReal`, `Computability.rePred_rat_lt_of_isComputableMap_nat_cauchyRepReal`, `Computability.exists_computable_seq_not_computablePred_pos`.

**Literature-linked results**

- *theorem, close match* — Banach–Mazur sequential computability on represented spaces, implication from Type-2 computability, restriction to computable points, finite-product closure, and existence of continuous non-Banach–Mazur maps on ℝ. (7 declarations; Hertling 2001)
- *theorem, close match* — Uniform effective convergence of single and double computable sequences of reals, recursive enumerability of strict rational cuts, and undecidability of positivity along computable real sequences. (7 declarations; Pour-El & Richards 1989)
- *theorem, close match* — Finite indexed product representations on Fin n and arbitrary Fintype index types, reindexing computable equivalence, and coordinatewise map/sequence/point characterizations. (5 declarations; Weihrauch 2000)

**Sources**: [Hertling 2001](https://doi.org/10.1007/3-540-45335-0_5), *Banach-Mazur Computable Functions on Metric Spaces*; [Pour-El & Richards 1989](https://doi.org/10.1007/978-3-662-21717-7), *Computability in Analysis and Physics*; Weihrauch 2000, *Computable Analysis: An Introduction*


### Computable Banach Spaces, Rational Combinations, and Cauchy Representations

`PaperLib.Computability.ComputableAnalysis.BanachSpace.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/BanachSpace/Defs.lean) · 54 public theorems · 12 definitions · 539 lines

This module defines the foundational algebraic and representational infrastructure for Type-2 Effectivity on separable real Banach spaces, building on `PaperLib.Computability.ComputableAnalysis.CauchyReal`:

- Formal rational linear combination evaluation `evalRatComb` on `List ℚ` over real modules, preserving `ratCombAdd`, `ratCombSMul`, `ratCombNeg`, `ratCombSub`, and `ratCombBasis`, together with the rational linear span `ratLinearSpan` and its identification with `Submodule.span ℚ (Set.range e)` under restriction of scalars.
- The canonical numbering `ratCombSeq` decoding `m : ℕ` via `Denumerable.ofNat (List ℚ) m`, accompanied by total computable index combinators `codeAdd`, `codeSMul`, `codeNeg`, `codeSub`, `codeBasis`, and `codeZero`.
- Effective generating sequences `IsEffectiveGeneratingSeq`, rapid Banach Cauchy streams `IsRapidCauchyBanach`, and the Banach Cauchy representation `banachCauchyRep` on complete real normed spaces, together with modulus error bounds and sufficient criteria.

**Main declarations**

- `Computability.evalRatComb`, `Computability.ratLinearSpan`, `Computability.ratLinearSpan_eq_span_rat`, `Computability.ratCombSeq`: formal rational linear combinations, the rational linear span, and the canonical numbering $\alpha_e : \mathbb{N} \to X$.
- `Computability.codeAdd`, `Computability.codeSMul`, `Computability.codeNeg`, `Computability.codeSub`, `Computability.codeBasis`, `Computability.codeZero`: computable index operations on `ratCombSeq` codes.
- `Computability.IsEffectiveGeneratingSeq`, `Computability.IsRapidCauchyBanach`, `Computability.banachCauchyRep`, `Computability.norm_sub_ratCombSeq_le_of_mem_banachCauchyRep`, `Computability.mem_banachCauchyRep_of_norm_sub_le`: effective generating sequences and the Banach Cauchy representation $\delta_X$.

**Literature-linked results**

- *theorem, close match* — Effective generating sequences in separable real Banach spaces, canonical rational linear combination numberings, rapid Cauchy streams, and the induced Banach Cauchy representation. (3 declarations; Pour-El & Richards 1989)
- *theorem, close match* — Computable index combinators for vector addition, rational scalar multiplication, negation, subtraction, basis elements, and zero on numbered dense rational spans. (5 declarations; Weihrauch 2000)

**Sources**: [Pour-El & Richards 1989](https://doi.org/10.1007/978-3-662-21717-7), *Computability in Analysis and Physics*; Weihrauch 2000, *Computable Analysis: An Introduction*; [Brattka, Hertling & Weihrauch 2008](https://doi.org/10.1007/978-0-387-68546-5_18), *A Tutorial on Computable Analysis*


### Computable Banach Vector Operations, Operator Combinations, and Witnesses

`PaperLib.Computability.ComputableAnalysis.BanachSpace.Operations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/BanachSpace/Operations.lean) · 16 public theorems · 5 definitions · 698 lines

This module establishes computability of Banach-space linear operations and formal rational combinations of computable sequences under `banachCauchyRep`, together with computable equivalence with `cauchyRepReal` on $\mathbb{R}$ and nontrivial positive and negative separation witnesses:

- Computability of `ratCombSeq`, generating basis sequences, and rational-span vectors under `banachCauchyRep`.
- Computability of vector negation, addition, subtraction, the norm map, and real scalar multiplication on computable Banach spaces.
- Computability of formal rational combinations `ratCombSeq z` and their norms for arbitrary computable sequences `z : ℕ → Y` in a computable Banach space.
- Positive and negative witnesses on $\mathbb{R}$ for `IsEffectiveGeneratingSeq` and `IsRapidCauchyBanach`, together with computable equivalence between `banachCauchyRep` for `fun _ ↦ (1 : ℝ)` and `cauchyRepReal`.

**Main declarations**

- `Computability.isComputableMap_ratCombSeq`, `Computability.isComputableMap_generatingSeq`, `Computability.isComputablePoint_of_mem_ratLinearSpan`, `Computability.isComputableMap_banachNeg`, `Computability.isComputableMap_banachAdd`, `Computability.isComputableMap_banachSub`, `Computability.isComputableMap_banachNorm`, `Computability.isComputableMap_banachSMul`, `Computability.isComputableMap_ratCombSeq_of_seq`, `Computability.isComputableMap_norm_ratCombSeq_of_seq`: computable Banach vector operations and operator combinations.
- `Computability.isEffectiveGeneratingSeq_const_one`, `Computability.computablyEquiv_banachCauchyRep_const_one`, `Computability.not_isEffectiveGeneratingSeq_const_zero`, `Computability.exists_dense_not_isEffectiveGeneratingSeq_real`, `Computability.exists_isRapidCauchyBanach_real`, `Computability.exists_not_isRapidCauchyBanach_real`: positive and negative witnesses on $\mathbb{R}$ and computable equivalence with `cauchyRepReal`.

**Literature-linked results**

- *theorem, close match* — Computability of vector addition, negation, subtraction, scalar multiplication, norm evaluation, and rational linear combinations of computable sequences in computable Banach spaces. (10 declarations; Pour-El & Richards 1989)
- *theorem, close match* — Computable equivalence between the Banach Cauchy representation on ℝ generated by 1 and cauchyRepReal, together with dense non-effective generating sequence witnesses. (6 declarations; Weihrauch 2000)

**Sources**: [Pour-El & Richards 1989](https://doi.org/10.1007/978-3-662-21717-7), *Computability in Analysis and Physics*; Weihrauch 2000, *Computable Analysis: An Introduction*


### Pour-El–Richards Axiomatic Computability Structures on Banach Spaces

`PaperLib.Computability.ComputableAnalysis.BanachStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/BanachStructure.lean) · 21 public theorems · 12 definitions · 630 lines

Axiomatic computability structures on real normed and Banach spaces in the sense of Pour-El and Richards (closure of computable sequences under effective finite linear combinations, effective uniform limits in norm, and norm evaluation), together with effective generating sets, effective separability, and the canonical computability structure induced by a dense generating sequence with computable finite-combination norms, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ComputableAnalysis.EffectivelyConvergesInNorm`: effective dyadic norm convergence `‖x - f n‖ < 2 ^ (-M)` for `n ≥ e M` in a normed space.
- `PaperLib.ComputableAnalysis.BanachComputabilityStructure`: a family `IsComputableSeq` of sequences in a real normed space satisfying the three Pour-El–Richards axioms (`linear_comb`, `effective_limit`, `norm_computable`).
- `PaperLib.ComputableAnalysis.BanachComputabilityStructure.IsComputable`: computable elements (elements whose constant sequence is computable).
- `PaperLib.ComputableAnalysis.BanachComputabilityStructure.IsEffectiveGeneratingSet`, `PaperLib.ComputableAnalysis.BanachComputabilityStructure.IsEffectivelySeparable`: effective generating sets and effective separability.
- `PaperLib.ComputableAnalysis.IsGenCombSeq`, `PaperLib.ComputableAnalysis.IsGenComputable`, `PaperLib.ComputableAnalysis.IsGenComputableSeq`, `PaperLib.ComputableAnalysis.BanachComputabilityStructure.ofGeneratingSeq`: computable finite linear combinations of a generating sequence `g : ℕ → B` and the canonical Pour-El–Richards computability structure they generate.

**Main results**

- `PaperLib.ComputableAnalysis.BanachComputabilityStructure.isComputableReal_norm`, `PaperLib.ComputableAnalysis.BanachComputabilityStructure.effectivelyConvergesTo_norm`: computability of `‖x‖` for every computable element `x` and effective convergence of `‖f n‖` to `‖x‖` whenever a computable sequence `f` effectively converges to `x`.
- `PaperLib.ComputableAnalysis.BanachComputabilityStructure.isComputable_ofGeneratingSeq_iff`: equivalence between single-element effective approximation by computable finite combinations and constant-sequence computability in `ofGeneratingSeq`.
- `PaperLib.ComputableAnalysis.BanachComputabilityStructure.isEffectivelySeparable_ofGeneratingSeq`: a dense generating sequence `g` forms an effective generating set for `ofGeneratingSeq`, making the space effectively separable.

**Sources**: [Pour‐El & Richards 2017](https://doi.org/10.1017/9781316717325), *Computability in Analysis and Physics*


### Constructive Ordered-Ring Operations on Bishop Reals

`PaperLib.Computability.ComputableAnalysis.BishopReal.Arithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/BishopReal/Arithmetic.lean) · 109 public theorems · 8 definitions · 1,181 lines

This module equips constructive Bishop real numbers `BishopReal` with constructive additive negation, shifted addition, subtraction, absolute value, and multiplication, proving congruence modulo `≈` and all ordered commutative ring laws under standard Lean axioms (without `Classical.choice`).

**Main declarations**

- `BishopReal.shiftScale`, `BishopReal.shiftScale_equiv`: monotone index shifts and equivalence invariance.
- `BishopReal.neg`, `BishopReal.add`, `BishopReal.sub`, `BishopReal.abs`: constructive negation, shifted addition, subtraction, and absolute value with congruence, ordered-group laws, `abs_le_iff`, `abs_lt_iff`, and `abs_pos_iff_apart_zero`.
- `BishopReal.mulBound`, `BishopReal.mulShift`, `BishopReal.mul`: constructive multiplication via explicit dyadic shift `mulShift x y`, together with commutative ring laws modulo `≈` and order compatibility (`mul_nonneg`, `mul_pos`, `mul_le_mul_of_nonneg_left`, `mul_lt_mul_of_pos_left`, `abs_mul_equiv`).
- `BishopReal.equiv_of_eventually_abs_sub_le_nat_mul_halfPow`, `BishopReal.abs_seq_mul_sub_mul_le`: quantitative dyadic convergence bounds for products.

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Bridges & Vîţă 2006](https://doi.org/10.1007/978-0-387-38147-3), *Techniques of Constructive Analysis*; [Bridges & Richman 1987](https://doi.org/10.1017/cbo9780511565663), *Varieties of Constructive Mathematics*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics: An Introduction*


### Constructive Bishop Real Numbers: Order, Equivalence, and Splitting

`PaperLib.Computability.ComputableAnalysis.BishopReal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/BishopReal/Basic.lean) · 63 public theorems · 7 definitions · 828 lines

This module defines constructive Bishop real numbers `BishopReal` as regular dyadic Cauchy sequences of constructive rational fractions `BishopReal.BishopRat` satisfying `|(x.seq m - x.seq n)| ≤ 2^{-m}` for all `m ≤ n`, under standard Lean axioms (without `Classical.choice`).

**Main declarations**

- `BishopReal`, `BishopReal.ofRat`, `BishopReal.ofRat_zero`, `BishopReal.ofRat_one`, `BishopReal.ofRat_natCast`, `BishopReal.ofRat_intCast`: regular dyadic Cauchy sequences and constant-sequence embeddings.
- `BishopReal.Equiv`, `BishopReal.instSetoidBishopReal`, `BishopReal.equiv_def`, `BishopReal.equiv_iff`, `BishopReal.equiv_refl`, `BishopReal.equiv_symm`, `BishopReal.equiv_trans`, `BishopReal.equiv_iff_forall_le_add`, `BishopReal.equiv_iff_eventually`: equality modulo dyadic approximation and cross-index / eventual characterizations.
- `BishopReal.lt`, `BishopReal.lt_def`, `BishopReal.lt_iff`, `BishopReal.lt_iff_exists_pos_gap`, `BishopReal.le`, `BishopReal.le_def`, `BishopReal.le_iff`, `BishopReal.not_lt_iff_le`, `BishopReal.Apart`, `BishopReal.apart_def`, `BishopReal.apart_iff`: strict order, weak order, and apartness.
- `BishopReal.lt_irrefl`, `BishopReal.lt_asymm`, `BishopReal.lt_trans`, `BishopReal.lt_of_lt_of_le`, `BishopReal.lt_of_le_of_lt`, `BishopReal.le_refl`, `BishopReal.le_trans`, `BishopReal.le_of_lt`, `BishopReal.le_iff_forall_sub_le`, `BishopReal.le_antisymm_equiv`, `BishopReal.equiv_iff_le_and_le`, `BishopReal.lt_equiv_congr`, `BishopReal.le_equiv_congr`, `BishopReal.apart_equiv_congr`, `BishopReal.cotrans`, `BishopReal.apart_cotrans`, `BishopReal.not_apart_iff_equiv`, `BishopReal.equiv_of_not_apart`: constructive order, invariance, tightness, and cotransitivity.
- `BishopReal.ofRat_equiv_ofRat_iff`, `BishopReal.ofRat_lt_ofRat_iff`, `BishopReal.ofRat_le_ofRat_iff`, `BishopReal.zero_lt_one`, `BishopReal.exists_ofRat_between`, `BishopReal.exists_natCast_gt`, `BishopReal.cotransSplit`: compatibility of rational embeddings, density, Archimedean upper bounds, and `Type`-valued constructive comparison splitting.

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Bridges & Vîţă 2006](https://doi.org/10.1007/978-0-387-38147-3), *Techniques of Constructive Analysis*; [Bridges & Richman 1987](https://doi.org/10.1017/cbo9780511565663), *Varieties of Constructive Mathematics*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics: An Introduction*


### Classical Isomorphism of Bishop Reals with `ℝ` and Classical Omniscience Principles

`PaperLib.Computability.ComputableAnalysis.BishopReal.Classical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/BishopReal/Classical.lean) · 64 public theorems · 4 definitions · 617 lines

This module bridges constructive Bishop real numbers `BishopReal` with Mathlib's classical real field `ℝ` under standard Lean axioms. We evaluate constructive rationals `BishopRat` and regular dyadic Cauchy sequences `BishopReal` in `ℝ`, construct an explicit dyadic floor section `ofReal : ℝ → BishopReal`, establish the canonical ring- and order-preserving quotient equivalence `Quotient instSetoidBishopReal ≃ ℝ`, and prove that `LimitedPrincipleOfOmniscience`, `MarkovPrinciple`, and `AntiSpeckerProperty` hold classically (with `AntiSpeckerProperty` deduced from sequential compactness of `[0, 1]` in `ℝ`).

**Main declarations**

- `BishopReal.BishopRat.toReal`: classical real evaluation `(q.num : ℝ) / (q.den : ℝ)` of constructive fractions, preserving ring operations, absolute value, powers, dyadic units, equivalence `≈ᵣ`, and strict/weak order.
- `BishopReal.cauchySeq_seq_toReal`, `BishopReal.exists_tendsto_seq_toReal`, `BishopReal.toReal`, `BishopReal.tendsto_seq_toReal`, `BishopReal.abs_seq_toReal_sub_toReal_le`: Cauchy convergence of rational approximations in `ℝ`, classical limit extraction, and the sharp rate bound `|(x.seq n).toReal - x.toReal| ≤ (1/2)^n`.
- `BishopReal.equiv_iff_toReal_eq`, `BishopReal.lt_iff_toReal_lt`, `BishopReal.le_iff_toReal_le`, `BishopReal.apart_iff_toReal_ne`, `BishopReal.convergesTo_iff_tendsto_toReal`: exact reflection and preservation of equivalence, order, apartness, and sequence convergence under `toReal`.
- `BishopReal.ofReal`, `BishopReal.toReal_ofReal`, `BishopReal.ofReal_toReal_equiv`, `BishopReal.quotEquivReal`: dyadic floor section `ℝ → BishopReal` and canonical equivalence `Quotient instSetoidBishopReal ≃ ℝ` preserving ring and order structure.
- `BishopReal.classical_limitedPrincipleOfOmniscience`, `BishopReal.classical_markovPrinciple`, `BishopReal.classical_antiSpeckerProperty`, `BishopReal.not_isSpeckerSeq_classical`: classical validity of `LPO`, `MP`, and `AS_[0,1]` via Bolzano–Weierstrass sequential compactness on `Set.Icc (0 : ℝ) 1`, refuting Specker sequences classically.

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Specker 1949](https://doi.org/10.2307/2267043), *Nicht konstruktiv beweisbare Sätze der Analysis*; [Bridges & Richman 1987](https://doi.org/10.1017/cbo9780511565663), *Varieties of Constructive Mathematics*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics: An Introduction*


### Constructive Sequence Convergence, Omniscience Principles, and the Anti-Specker Property

`PaperLib.Computability.ComputableAnalysis.BishopReal.Omniscience` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/BishopReal/Omniscience.lean) · 47 public theorems · 10 definitions · 687 lines

This module develops constructive sequence convergence, eventual separation, and the classical vs. intuitionistic calibration principles of Bishop-style constructive analysis (`BISH`) on `BishopReal`, under standard Lean axioms (without `Classical.choice`):

- **Convergence and boundedness away**: `ConvergesTo`, `IsConvergent`, `IsDecreasing`, `EventuallyBoundedAway`, `UniformlyEventuallyBoundedAwayIcc`, and `IsSpeckerSeq`, together with equivalence congruence, uniqueness of limits modulo `≈`, geometric-sequence convergence (`convergesTo_pow_zero`), and the constructive telescoping converse (`lt_one_of_pow_lt_one`).
- **Constructive principles**: the Limited Principle of Omniscience (`LimitedPrincipleOfOmniscience`, `LPO`), Markov's Principle (`MarkovPrinciple`, `MP`), and the Anti-Specker Property (`AntiSpeckerProperty`, `AS_[0,1]`), together with binary-sequence reformulations, constructive equivalences (`markovPrinciple_iff_apart_zero_of_not_equiv`, `markovPrinciple_iff_lt_of_not_le`), and positive-interval rescaling of `AntiSpeckerProperty`.

**Main declarations**

- `BishopReal.IsDecreasing`, `BishopReal.ConvergesTo`, `BishopReal.IsConvergent`: decreasing sequences, metric convergence on `BishopReal`, uniqueness of limits modulo `≈`, geometric-power convergence `convergesTo_pow_zero`, and `lt_one_of_pow_lt_one`.
- `BishopReal.EventuallyBoundedAway`, `BishopReal.UniformlyEventuallyBoundedAwayIcc`, `BishopReal.IsSpeckerSeq`: pointwise and uniform eventual separation and Specker sequences on `[0, 1]`.
- `BishopReal.LimitedPrincipleOfOmniscience`, `BishopReal.MarkovPrinciple`, `BishopReal.AntiSpeckerProperty`: canonical `Prop` formulations of `LPO`, `MP`, and `AS_[0,1]`, with `LimitedPrincipleOfOmniscience.markovPrinciple`, `BishopReal.markovPrinciple_iff_apart_zero_of_not_equiv`, `BishopReal.markovPrinciple_iff_lt_of_not_le`, and `BishopReal.AntiSpeckerProperty.uniformlyEventuallyBoundedAwayIcc_zero_of_pos`.

**Sources**: [Specker 1949](https://doi.org/10.2307/2267043), *Nicht konstruktiv beweisbare Sätze der Analysis*; [Berger & Bridges 2007](https://doi.org/10.1016/s0019-3577(07)00012-2), *A fan-theoretic equivalent of the antithesis of Specker's theorem*; [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Bridges & Richman 1987](https://doi.org/10.1017/cbo9780511565663), *Varieties of Constructive Mathematics*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics: An Introduction*


### Constructive Rational Fractions for Bishop Real Analysis

`PaperLib.Computability.ComputableAnalysis.BishopReal.Rat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/BishopReal/Rat.lean) · 265 public theorems · 19 definitions · 1,401 lines

Flags: 1 formalization caveat

This module defines constructive rational fractions `BishopReal.BishopRat` as integer-natural pairs `(num, denPred)` representing `num / (denPred + 1)`, avoiding division by zero and non-constructive choice principles. It develops decidable equivalence (`≈ᵣ`), decidable weak and strict orders (`≤`, `<`), constructive ring operations (`+`, `-`, `*`), absolute value (`abs`), dyadic units (`halfPow`, `twoMulHalfPow`), positive and totalized reciprocals (`invOfPos`, `inv`), natural powers (`pow`), constructive Archimedean bounds (`natCeilAbs`, `exists_halfPow_lt`), and full equivalence congruence and ordered-ring laws modulo `≈ᵣ`, under standard Lean axioms (without `Classical.choice`).

**Main declarations**

- `BishopReal.BishopRat`, `BishopReal.BishopRat.den`, `BishopReal.BishopRat.Equiv`, `BishopReal.BishopRat.instSetoidBishopRat`, `BishopReal.BishopRat.decidableEquiv`: fraction representation, positive integer denominator, cross-multiplication equivalence `≈ᵣ`, and decidability.
- `BishopReal.BishopRat.ofInt`, `BishopReal.BishopRat.ofNat`, `BishopReal.BishopRat.neg`, `BishopReal.BishopRat.add`, `BishopReal.BishopRat.sub`, `BishopReal.BishopRat.mul`, `BishopReal.BishopRat.abs`, `BishopReal.BishopRat.pow`, `BishopReal.BishopRat.invOfPos`, `BishopReal.BishopRat.inv`: embeddings, total constructive arithmetic, powers, and reciprocals.
- `BishopReal.BishopRat.le`, `BishopReal.BishopRat.lt`, `BishopReal.BishopRat.decidableLE`, `BishopReal.BishopRat.decidableLT`, `BishopReal.BishopRat.le_refl`, `BishopReal.BishopRat.le_trans`, `BishopReal.BishopRat.le_total`, `BishopReal.BishopRat.lt_iff_le_not_le`: decidable order relations and total preorder laws.
- `BishopReal.BishopRat.halfPow`, `BishopReal.BishopRat.twoMulHalfPow`, `BishopReal.BishopRat.natCeilAbs`, `BishopReal.BishopRat.exists_halfPow_lt`, `BishopReal.BishopRat.exists_twoMulHalfPow_lt`, `BishopReal.BishopRat.exists_nat_mul_halfPow_lt`, `BishopReal.BishopRat.midpoint`: dyadic units, Archimedean bounds, and rational midpoints.
- Congruence and algebraic laws modulo `≈ᵣ`: `BishopReal.BishopRat.add_comm_equiv`, `BishopReal.BishopRat.add_assoc_equiv`, `BishopReal.BishopRat.add_neg_cancel_equiv`, `BishopReal.BishopRat.mul_comm_equiv`, `BishopReal.BishopRat.mul_assoc_equiv`, `BishopReal.BishopRat.mul_add_equiv`, `BishopReal.BishopRat.abs_add_le`, `BishopReal.BishopRat.invOfPos_mul_equiv`, `BishopReal.BishopRat.add_equiv_congr`, `BishopReal.BishopRat.mul_equiv_congr`, `BishopReal.BishopRat.le_equiv_congr`, `BishopReal.BishopRat.lt_equiv_congr`.

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Bridges & Vîţă 2006](https://doi.org/10.1007/978-0-387-38147-3), *Techniques of Constructive Analysis*; [Bridges & Richman 1987](https://doi.org/10.1017/cbo9780511565663), *Varieties of Constructive Mathematics*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics: An Introduction*


### Constructive Reciprocals, Powers, and Binary Series on Bishop Reals

`PaperLib.Computability.ComputableAnalysis.BishopReal.Reciprocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/BishopReal/Reciprocal.lean) · 39 public theorems · 7 definitions · 763 lines

This module equips `BishopReal` with constructive reciprocals for strictly positive (`invOfPos`) and zero-apart (`invOfApart`) Bishop reals, natural-number powers (`pow`), and infinite dyadic binary series (`binarySeries`) in `[0, 1]`, under standard Lean axioms (without `Classical.choice`).

**Main declarations**

- `BishopReal.invOfPos`, `BishopReal.invOfApart`: constructive reciprocals for positive and zero-apart Bishop reals, with `invOfPos_pos`, `invOfPos_mul_equiv`, `mul_invOfPos_equiv`, `invOfApart_mul_equiv`, `mul_invOfApart_equiv`, `invOfApart_apart_zero`, congruence under `≈`, and compatibility with `ofRat`.
- `BishopReal.pow`: natural-number powers on `BishopReal` with `pow_add`, `pow_mul`, `mul_pow`, `pow_equiv_congr`, `pow_nonneg`, `pow_pos`, `pow_le_one`, `pow_le_pow_left`, `pow_lt_pow_left`, `pow_anti_right`, and `ofRat_pow_equiv`.
- `BishopReal.binaryPartialSum`, `BishopReal.binarySeries`: infinite dyadic binary series `∑ b_n 2^{-(n+1)}` in `[0, 1]`, with `binarySeries_shift`, `binarySeries_eq_zero_of_forall_false`, `binarySeries_eq_one_of_forall_true`, `halfPow_succ_le_binarySeries_of_true`, `binarySeries_pos_of_exists_true`, `exists_true_of_binarySeries_pos`, `abs_binarySeries_sub_partialSum_le`, and `abs_binarySeries_sub_le_of_eq_lt`.

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Bridges & Vîţă 2006](https://doi.org/10.1007/978-0-387-38147-3), *Techniques of Constructive Analysis*; [Bridges & Richman 1987](https://doi.org/10.1017/cbo9780511565663), *Varieties of Constructive Mathematics*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics: An Introduction*


### Admissible Cauchy Reals versus Naive Decimal Expansions

`PaperLib.Computability.ComputableAnalysis.CauchyReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/CauchyReal.lean) · 51 public theorems · 14 definitions · 1,147 lines

Flags: 1 formalization caveat

This module develops the admissible Cauchy representation $\rho_C$ of $\mathbb{R}$ and contrasts it with the unsigned naive base-$10$ decimal representation $\rho_{10}$ on $[0, \infty)$:

- Rapid rational Cauchy streams `IsRapidCauchyRat` under $\nu_{\mathbb{Q}} = \mathrm{Denumerable.ofNat}\,\mathbb{Q}$, the Cauchy representation `cauchyRepReal` of $\mathbb{R}$, its subspace restriction `cauchyRepIci` to $[0, \infty)$, modulus bridges, the uniform rational approximation characterization `isComputableMap_nat_cauchyRepReal_iff` of computable real sequences, and positive and negative computable-point witnesses.
- Computability of rational inclusion, negation, addition, subtraction, multiplication, and scalar multiplication on `cauchyRepReal` and `cauchyRepIci`, together with `computableRealSubring`.
- Unsigned decimal streams `IsDecimalStream`, series evaluation `decimalStreamEval` with explicit `Summable` guards and surjectivity onto $[0, \infty)$, `decimalRepIci`, the two-name characterization of $1$, computability of $\mathrm{id}_{[0,\infty)}$ from `decimalRepIci` to `cauchyRepIci`, Turing's discontinuity theorem for $x \mapsto 3x$ on `decimalRepIci`, and non-equivalence of `decimalRepIci` and `cauchyRepIci`.

**Main declarations**

- `Computability.IsRapidCauchyRat`, `Computability.cauchyRepReal`, `Computability.cauchyRepIci`, `Computability.abs_sub_ofNat_le_of_mem_cauchyRepReal`, `Computability.mem_cauchyRepReal_of_abs_sub_le`, `Computability.isComputableMap_nat_cauchyRepReal_iff`.
- `Computability.isComputableMap_ratCast`, `Computability.isComputablePoint_cauchyRepReal_rat`, `Computability.exists_not_isComputablePoint_cauchyRepReal`, `Computability.isComputableMap_realNeg`, `Computability.isComputableMap_realAdd`, `Computability.isComputableMap_realSub`, `Computability.isComputableMap_realMul`, `Computability.computableRealSubring`, `Computability.isComputableMap_constMul`, `Computability.isComputableMap_constMul_cauchyRepIci`, `Computability.mulThreeIci`, `Computability.isComputableMap_mulThree_cauchyRepIci`.
- `Computability.IsDecimalStream`, `Computability.decimalStreamEval`, `Computability.IsDecimalStream.summable_decimalDigits`, `Computability.decimalRepIci`, `Computability.IsDecimalStream.decimalStreamEval_eq_one_iff`, `Computability.isComputableMap_id_decimalRepIci_cauchyRepIci`, `Computability.not_exists_continuous_subspace_decimal_mulThree`, `Computability.not_isContinuousMap_mulThree_decimalRepIci`, `Computability.not_isComputableMap_mulThree_decimalRepIci`, `Computability.not_isContinuousMap_id_cauchyRepIci_decimalRepIci`, `Computability.not_equiv_decimalRepIci_cauchyRepIci`, `Computability.not_computablyEquiv_decimalRepIci_cauchyRepIci`.

**Literature-linked results**

- *theorem, close match* — Inadequacy of naive unsigned base-10 decimal expansions for computable real arithmetic: x ↦ 3x fails to be continuous or computable on decimalRepIci because carry propagation stalls across infinite 333... prefixes. (8 declarations; Turing 1938)
- *theorem, close match* — Computable real numbers via rapidly converging rational approximations, subring closure of computable reals, and existence of uncomputable real numbers. (4 declarations; Turing 1937)
- *theorem, close match* — Type-2 computability of ring operations on the admissible Cauchy representation ρ_C of ℝ and contrast with the naive decimal representation ρ_10. (8 declarations; Weihrauch 2000)

**Sources**: [Turing 1938](https://doi.org/10.1112/plms/s2-43.6.544), *On Computable Numbers, with an Application to the Entscheidungsproblem. A Correction*; [Turing 1937](https://doi.org/10.1112/plms/s2-42.1.230), *On Computable Numbers, with an Application to the Entscheidungsproblem*; Weihrauch 2000, *Computable Analysis: An Introduction*


### Computable Rational Maps and Effective Integer Arithmetic

`PaperLib.Computability.ComputableAnalysis.ComputableRat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/ComputableRat.lean) · 46 public theorems · 7 definitions · 740 lines

Primitive recursive arithmetic on `ℕ` and `ℤ`, signed numerator/denominator computable rational maps in the sense of Turing and Pour-El–Richards, canonical Gödel numbering of `ℚ`, and effective algebraic, order, finite-sum, and finite-extremum closure under standard Lean axioms.

**Main definitions**

- `PaperLib.ComputableAnalysis.IsComputableRatMap`, `PaperLib.ComputableAnalysis.IsComputableRatMap₂`, `PaperLib.ComputableAnalysis.IsComputableRatSeq`: rational maps and sequences representable as `(-1) ^ s(x) * a(x) / b(x)` with total computable `a, b, s` and `b(x) ≠ 0`.
- `PaperLib.ComputableAnalysis.ratEncode`, `PaperLib.ComputableAnalysis.ratOfNat`: explicit canonical Gödel code `(q.num, q.den - 1)` of `q : ℚ` and its computable left-inverse surjection `ℕ → ℚ`.

**Main results**

- `PaperLib.ComputableAnalysis.primrec_int_ofNat`, `PaperLib.ComputableAnalysis.primrec_int_sub`, `PaperLib.ComputableAnalysis.primrecRel_int_le`, `PaperLib.ComputableAnalysis.primrecRel_int_lt`, `PaperLib.ComputableAnalysis.primrec_nat_gcd`, `PaperLib.ComputableAnalysis.primrec_nat_sqrt`, `PaperLib.ComputableAnalysis.primrec_nat_factorial`, `PaperLib.ComputableAnalysis.primrec_nat_pow`, `PaperLib.ComputableAnalysis.nat_find_mem_rfind`: primitive recursiveness of integer ring and order operations and natural-number `gcd`, floor square root, factorial, and exponentiation, plus the `Nat.find`/`Nat.rfind` bridge for total Boolean predicates.
- `PaperLib.ComputableAnalysis.isComputableRatMap_iff_num_den`, `PaperLib.ComputableAnalysis.isComputableRatMap_iff_ratEncode`: equivalence between `IsComputableRatMap`, computability of reduced numerator/denominator, and computability of `ratEncode`.
- `PaperLib.ComputableAnalysis.IsComputableRatMap.div`, `PaperLib.ComputableAnalysis.IsComputableRatMap.decide_le`, `PaperLib.ComputableAnalysis.IsComputableRatMap.sum_range`, `PaperLib.ComputableAnalysis.IsComputableRatMap.sup'_range`, `PaperLib.ComputableAnalysis.IsComputableRatMap.inf'_range`: effective field, lattice, power, order, finite-sum, and finite-extremum closure for computable rational maps.

**Sources**: [Turing 1937](https://doi.org/10.1112/plms/s2-42.1.230), *On Computable Numbers, with an Application to the Entscheidungsproblem*; Weihrauch 2000, *Computable Analysis: An Introduction*


### Computable Real Numbers and Computable Sequences of Reals

`PaperLib.Computability.ComputableAnalysis.ComputableReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/ComputableReal.lean) · 72 public theorems · 5 definitions · 961 lines

Classical Turing and Pour-El–Richards effective dyadic convergence, computable real numbers, and uniformly computable single and double sequences of real numbers under standard Lean axioms.

**Main definitions**

- `PaperLib.ComputableAnalysis.EffectivelyConvergesTo`: convergence of a real sequence with a computable dyadic error modulus `|L - x n| < 2 ^ (-M)` for `n ≥ e M`.
- `PaperLib.ComputableAnalysis.IsComputableReal`: computable real numbers, defined as effective limits of computable rational sequences.
- `PaperLib.ComputableAnalysis.computableRealSubfield`: the subfield of computable real numbers in `ℝ`.
- `PaperLib.ComputableAnalysis.IsComputableRealSeq`, `PaperLib.ComputableAnalysis.IsComputableRealDoubleSeq`: uniformly computable single and double sequences of real numbers.

**Main results**

- `PaperLib.ComputableAnalysis.mem_computableRealSubfield_iff`: computable real numbers form a subfield of `ℝ`, also closed under `|·|`, `max`, `min`, `Real.sqrt`, and effective limits.
- `PaperLib.ComputableAnalysis.IsComputableRealSeq.div`, `PaperLib.ComputableAnalysis.IsComputableRealSeq.sqrt`, `PaperLib.ComputableAnalysis.IsComputableRealDoubleSeq.sum_range`, `PaperLib.ComputableAnalysis.IsComputableRealDoubleSeq.sup'_range`, `PaperLib.ComputableAnalysis.IsComputableRealDoubleSeq.inf'_range`, `PaperLib.ComputableAnalysis.IsComputableRealDoubleSeq.effectiveLimit`: uniform field, lattice, square-root, power, finite-sum, finite-extremum, and effective-limit closure.

**Sources**: [Turing 1937](https://doi.org/10.1112/plms/s2-42.1.230), *On Computable Numbers, with an Application to the Entscheidungsproblem*; Weihrauch 2000, *Computable Analysis: An Introduction*


### Topological Continuity and Partial Cartesian Pairing of Represented Maps

`PaperLib.Computability.ComputableAnalysis.Continuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/Continuity.lean) · 22 public theorems · 2 definitions · 565 lines

This module completes the topological and Cartesian theory of Type-2 Effectivity and represented spaces on top of `PaperLib.Computability.ComputableAnalysis.WordMachine`, `PaperLib.Computability.ComputableAnalysis.RepresentedSpace`, and `PaperLib.Computability.Weihrauch.Admissibility`:

- Domain-subspace continuity (`IsPrefixMonotone.continuous_evalWordMachine`) and prefix-monotone word-machine extension (`exists_isPrefixMonotone_extending_continuous`) for subspace-continuous stream maps over discrete alphabets, yielding `isType2Continuous_lift_iff_continuous` on Baire space.
- Subspace-continuity characterizations of represented continuous partial and total maps (`isContinuousMap_iff_subspace_continuous`, `isContinuousMap_lift_iff_subspace_continuous`).
- Equivalence between represented continuous identity maps and canonical Weihrauch translations (`isContinuousMap_id_iff_translates`, `Weihrauch.Representation.equiv_iff_isContinuousMap`), invariance of represented continuous maps (`Weihrauch.Representation.Equiv.isContinuousMap_congr`), implication from computable equivalence (`Weihrauch.Representation.ComputablyEquiv.equiv`), and nontrivial Baire-space separation witnesses (`exists_equiv_and_not_computablyEquiv`, `exists_not_equiv`).
- Partial and total Cartesian pairing and product mapping (`IsType2Continuous.pair`, `IsRealizer.prodLift`, `IsContinuousMap.prodLift`, `IsComputableMap.prodLift`, `IsContinuousMap.prodMk_total`, `IsContinuousMap.prodMap`, `IsComputableMap.prodMap`, `isContinuousMap_prod_lift_iff`, `isComputableMap_prod_lift_iff`).

**Main declarations**

- `Computability.IsPrefixMonotone.continuous_evalWordMachine`, `Computability.exists_isPrefixMonotone_extending_continuous`, `Computability.isType2Continuous_lift_iff_continuous`: topological continuity and subspace extension of prefix-monotone word machines.
- `Computability.isContinuousMap_iff_subspace_continuous`, `Computability.isContinuousMap_lift_iff_subspace_continuous`: subspace-continuity criteria for represented continuous partial and total maps.
- `Computability.isContinuousMap_id_iff_translates`, `Weihrauch.Representation.equiv_iff_isContinuousMap`, `Weihrauch.Representation.ComputablyEquiv.equiv`, `Weihrauch.Representation.Equiv.isContinuousMap_congr`: bridge between represented continuous identity maps and `Weihrauch.Representation.Equiv`, plus invariance of continuous maps.
- `Computability.IsType2Continuous.pair`, `Computability.IsContinuousMap.prodLift`, `Computability.IsComputableMap.prodLift`, `Computability.IsContinuousMap.prodMk_total`, `Computability.IsContinuousMap.prodMap`, `Computability.IsComputableMap.prodMap`: Cartesian pairing and product closure of continuous and computable maps.

**Literature-linked results**

- *theorem, close match* — Topological characterization of prefix-monotone word machines as subspace-continuous partial stream maps on Baire space, continuous realizer characterizations, and topological translation equivalence of representations. (9 declarations; Kreitz & Weihrauch 1985)
- *theorem, close match* — Cartesian product pairing and universal product closure for represented continuous and computable maps, together with topological-versus-computable representation equivalence separations. (13 declarations; Weihrauch 2000)

**Sources**: [Kreitz & Weihrauch 1985](https://doi.org/10.1016/0304-3975(85)90208-7), *Theory of representations*; Weihrauch 2000, *Computable Analysis: An Introduction*


### Effective Encodings, Binary Trees, and Enumerations for Computable Analysis

`PaperLib.Computability.ComputableAnalysis.EffectiveEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/EffectiveEncoding.lean) · 76 public theorems · 21 definitions · 1,045 lines

Reusable effective-encoding, binary-tree compactness, and c.e.-enumeration infrastructure:

1. **Effective arithmetic**: primitive-recursive `ℤ` ring operations, computability of `ℚ` field/order/power operations under `Rat.instDenumerable`, and computable rational coefficient-list linear combinations.
2. **Dyadic binary words, König's lemma, and Cantor compactness**: primitive-recursive bijection `binaryWordEquiv : ℕ ≃ List Bool`, level words `allBinaryWords`, prefix-closed trees `IsBinaryTree`, path space `infinitePaths`, König's lemma, and uniform open-cover truncation.
3. **Injective computable enumerations**: every infinite c.e. subset of `ℕ` is the range of an injective computable sequence `ℕ → ℕ`, witnessed non-computably via Post's simple set.

**Main declarations**

- `primrec_intEquivNatSumNat`, `primrec_int_ofNat`, `primrec_int_negSucc`, `primrec_int_natAbs`, `primrec_int_neg`, `primrec_int_add`, `primrec_int_sub`, `primrec_int_mul`.
- `computable_rat_num`, `computable_rat_den`, `computable_divInt`, `computable_rat_ofInt`, `computable_rat_ofNat`, `computable_rat_neg`, `computable_rat_add`, `computable_rat_sub`, `computable_rat_mul`, `computable_rat_inv`, `computable_rat_div`, `computable_rat_abs`, `computable_rat_pow`, `computable_rat_zpow`, `computablePred_rat_le`, `computablePred_rat_lt`.
- `Computable.list_map`, `ratCombAdd`, `ratCombSMul`, `ratCombNeg`, `ratCombSub`, `ratCombBasis`, `computable_ratCombAdd`, `computable_ratCombSMul`, `computable_ratCombNeg`, `computable_ratCombSub`, `computable_ratCombBasis`.
- `binaryWordEquiv`, `primrec_binaryWordEquiv`, `primrec_binaryWordEquiv_symm`, `computable_binaryWordEquiv`, `computable_binaryWordEquiv_symm`, `allBinaryWords`, `mem_allBinaryWords_iff`, `primrec_allBinaryWords`.
- `IsBinaryTree`, `infinitePaths`, `IsBinaryTree.mem_of_infinite_extensions`, `IsBinaryTree.infinite_extensions_append_false_or_true`, `IsBinaryTree.forall_depth_exists_ext_of_infinite`, `exists_depth_no_ext_of_finite`, `IsBinaryTree.nonempty_infinitePaths`, `isClosed_infinitePaths`, `isCompact_infinitePaths`, `IsBinaryTree.exists_level_subset_of_infinitePaths_subset_isOpen`, `exists_isBinaryTree`, `exists_not_isBinaryTree`.
- `exists_computable_injective_range_of_rePred_infinite`, `exists_computable_injective_not_computablePred_range`.

**Literature-linked results**

- *theorem, close match* — Every infinite computably enumerable set of natural numbers is the range of an injective total computable function, and Post's simple set witnesses an injective computable enumeration whose range is not computable. (2 declarations; Post 1944)
- *theorem, close match* — König's infinity lemma for prefix-closed binary trees: every infinite binary tree admits an infinite path. (5 declarations; König 1936)
- *theorem, close match* — Closedness and Cantor-space compactness of the path space of a binary tree, together with uniform finite-depth truncation of open covers. (3 declarations; Simpson 2009)
- *theorem, close match* — Standard effective numberings and computable ring/field/order operations on ℤ, ℚ, finite rational coefficient lists, and dyadic binary words. (8 declarations; Weihrauch 2000)

**Sources**: [Post 1944](https://doi.org/10.1090/s0002-9904-1944-08111-1), *Recursively enumerable sets of positive integers and their decision problems*; [König 1936](https://openalex.org/W1571676662), *Theorie der endlichen und unendlichen Graphen : kombinatorische Topologie der Streckenkomplexe*; [Simpson 2009](https://doi.org/10.1017/cbo9780511581007), *Subsystems of Second Order Arithmetic*; Weihrauch 2000, *Computable Analysis: An Introduction*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*


### Computability of Trigonometric Functions, $\pi$, and Effective Root Finding

`PaperLib.Computability.ComputableAnalysis.ElementaryFunctions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/ElementaryFunctions.lean) · 16 public theorems · 8 definitions · 1,382 lines

This module extends computable real analysis over `cauchyRepReal` and dyadic real oracles (`PaperLib.Computability.ComputableAnalysis.CauchyReal` and `PaperLib.Computability.ComputableAnalysis.OracleReal`) with:

1. **Trigonometric functions and $\pi$**: uniform `(cauchyRepReal, cauchyRepReal)`-computability and uniform oracle computability of `Real.sin` and `Real.cos` on $\mathbb{R}$ and on arbitrary subsets $S \subseteq \mathbb{R}$, closure of uniform and pointwise oracle-computable functions under $\sin$ and $\cos$, and computability of $\pi$ under both `cauchyRepReal` and `IsOracleComputableReal` via Machin's identity $\frac{\pi}{4} = 4 \arctan \frac{1}{5} - \arctan \frac{1}{239}$.
2. **Effective trisection root-finding theorem (Weihrauch Intermediate Value Theorem)**: `exists_computable_root_of_strictAnti` and `exists_computablePoint_root_of_strictAnti`, producing a $(\nu_{\mathbb{N}}, \rho_C)$-computable root sequence $r_i \in (a_i, b_i)$ for any computable family of continuous, strictly antitone functions $F_i \colon [a_i, b_i] \to \mathbb{R}$ with $F_i(a_i) > 0 > F_i(b_i)$ and effective rational approximations $Q(i, q, s)$ within $2^{-s}$, instantiated on the Dottie constant $\cos x = x$ (`isComputablePoint_dottie`).
3. **Planar subspace computability under boundary guards and local Lipschitz bounds**: `isComputableMap_prod_subtype_real_of_approx` and `isComputableMap_prod_subtype_of_approx`, showing that maps on subsets $U \subseteq \mathbb{R}^2$ admitting a computable rational boundary-distance guard, a computable local Lipschitz exponent on guarded boxes, and a computable rational approximation are computable on `(cauchyRepReal.prod cauchyRepReal).subtype (· ∈ U)`, instantiated on a piecewise locally Lipschitz map away from $y = 0$ (`isComputableMap_planarDivSign`).

**Main declarations**

- `Computability.isComputableMap_realSin`, `Computability.isComputableMap_realCos`, `Computability.isOracleComputableOn_realSin`, `Computability.isOracleComputableOn_realCos`, `Computability.IsOracleComputableOn.sin`, `Computability.IsOracleComputableAt.sin`, `Computability.IsOracleComputableOn.cos`, `Computability.IsOracleComputableAt.cos`, `Computability.isComputablePoint_pi`, `Computability.isOracleComputableReal_pi`.
- `Computability.exists_computable_root_of_strictAnti`, `Computability.exists_computablePoint_root_of_strictAnti`, `Computability.isComputablePoint_dottie`.
- `Computability.isComputableMap_prod_subtype_real_of_approx`, `Computability.isComputableMap_prod_subtype_of_approx`, `Computability.isComputableMap_planarDivSign`.

**Literature-linked results**

- *theorem, close match* — Type-2 computability of sin, cos, and π, together with effective trisection root-finding (constructive Intermediate Value Theorem) for strictly monotone continuous real functions. (6 declarations; Weihrauch 2000)
- *theorem, close match* — Oracle real computability of trigonometric functions and π, and uniform computability of real functions on guarded planar domains with effective local Lipschitz moduli. (10 declarations; Ko 1991)

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; Ko 1991, *Complexity Theory of Real Functions*; [Brattka, Hertling & Weihrauch 2008](https://doi.org/10.1007/978-0-387-68546-5_18), *A Tutorial on Computable Analysis*


### Computable Euclidean Sets, Rational Balls and Boxes, and Real Vector Functions

`PaperLib.Computability.ComputableAnalysis.EuclideanSets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/EuclideanSets.lean) · 106 public theorems · 22 definitions · 1,460 lines

Flags: 1 formalization caveat

This module develops foundational computable analysis in finite-dimensional Euclidean spaces $\mathbb{R}^d$ (`Fin d → ℝ`, equipped with Mathlib's product $\ell_\infty$ sup-norm metric):

- Rational vector inclusion `ratCastVec`, sup-norm rational open and closed balls `ratOpenBall` and `ratClosedBall`, rational open and closed boxes `ratOpenBox` and `ratClosedBox`, and an effective finite open-ball grid cover `dyadicBoxGrid` of any rational closed box.
- The Cauchy representation `cauchyRepEuclidean` of $\mathbb{R}^d$ for all dimensions $d \in \mathbb{N}$ (including $d = 0$), its coordinatewise and sup-norm characterizations, computable real vector functions `IsComputableEuclideanFun` (with continuity on the domain), nested fast-converging rational-ball names `IsFastConvergingName`, and polynomial-time oracle computability `IsPolyTimeComputableEuclideanFun` in the sense of Ko (1991).
- Computably enumerable closed sets `IsCEClosed`, co-computably enumerable closed sets `IsCoCEClosed`, computable closed sets `IsComputableClosed`, computable compact sets `IsComputableCompact`, and plottable closed sets `IsPlottable` (Weihrauch; Brattka–Presser), together with compactness, union closure, computability and plottability of rational closed boxes, the implication from computable closedness to plottability, and positive and negative witnesses.

**Main declarations**

- `Computability.ratCastVec`, `Computability.ratOpenBall`, `Computability.ratClosedBall`, `Computability.ratOpenBox`, `Computability.ratClosedBox`, `Computability.dyadicBoxGrid`, `Computability.exists_finset_ratOpenBall_cover_ratClosedBox`.
- `Computability.cauchyRepVecApprox`, `Computability.IsRapidCauchyRatVec`, `Computability.cauchyRepEuclidean`, `Computability.isComputablePoint_cauchyRepEuclidean_iff`, `Computability.IsComputableEuclideanFun`, `Computability.IsComputableEuclideanFun.continuousOn`, `Computability.IsFastConvergingName`, `Computability.ratBallToNatList`, `Computability.encodeRatBall`, `Computability.encodeRatBallList`, `Computability.runOracleStep`, `Computability.IsPolyTimeComputableEuclideanFun`, `Computability.IsPolyTimeComputableEuclideanFun.continuousOn`.
- `Computability.IsCEClosed`, `Computability.IsCoCEClosed`, `Computability.IsComputableClosed`, `Computability.IsComputableCompact`, `Computability.IsPlottable`, `Computability.IsComputableCompact.isCompact`, `Computability.isComputableClosed_ratClosedBox`, `Computability.isComputableCompact_ratClosedBox`, `Computability.IsComputableClosed.isPlottable`, `Computability.isPlottable_ratClosedBox`, `Computability.isComputablePoint_of_isCEClosed_singleton`, `Computability.exists_not_isCEClosed_of_isClosed`.

**Literature-linked results**

- *theorem, close match* — Computably enumerable, co-c.e., computable closed, computable compact, and plottable closed subsets of Euclidean space ℝ^d, union closure, box computability, and implication from computable closedness to plottability. (11 declarations; Brattka & Presser 2003)
- *theorem, close match* — Fast-converging rational-ball oracle names and Ko's polynomial-time oracle computability for Euclidean vector functions, including domain continuity. (3 declarations; Ko 1991)
- *theorem, close match* — Sup-norm rational balls, boxes, finite grid covers, the Euclidean Cauchy representation on ℝ^d, and continuity of computable Euclidean vector functions. (3 declarations; Weihrauch 2000)

**Sources**: [Brattka & Presser 2003](https://doi.org/10.1016/s0304-3975(02)00693-x), *Computability on subsets of metric spaces*; Ko 1991, *Complexity Theory of Real Functions*; Weihrauch 2000, *Computable Analysis: An Introduction*


### Left- and Right-Computable Reals, Specker–Turing Halting Reals, and Semi-Computable Functions

`PaperLib.Computability.ComputableAnalysis.LeftComputableReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/LeftComputableReal.lean) · 57 public theorems · 16 definitions · 1,486 lines

This module develops the theory of one-sided computable real numbers, Specker–Turing halting reals, ascending real representations, and uniformly left-computable real functions:

- Left-computable (`IsLeftComputableReal`) and right-computable (`IsRightComputableReal`) real numbers, negation duality, strict-monotonicity and dyadic-rational characterizations, equivalence with computably enumerable Dedekind cuts, Post's two-sided characterization of `cauchyRepReal`- computable reals, and algebraic closure under addition, extrema, and nonnegative multiplication.
- Turing's ternary halting real `haltingTernaryReal P = ∑' n, 1_{P(n)} 3^{-(n+1)}` with explicit `Summable` guard and `[0, 1 / 2]` bounds, left-computability for every `REPred P`, the unconditional equivalence `cauchyRepReal.IsComputablePoint (haltingTernaryReal P) ↔ ComputablePred P`, and instantiation at `Nat.Partrec.diagonalHaltingSet` yielding Specker–Turing left-computable non-computable reals.
- The ascending representation `ascendingRealRep : Representation ℝ`, single-oracle uniform left- computability `IsLeftComputableOn f S` over dyadic rapid Cauchy oracles, the exact representation bridge `isLeftComputableOn_iff_isComputableMap`, closure under Cauchy-computable maps, domain restriction, constants, addition, nonnegative multiplication, `Finset.sum`, precomposition, and countable `tsum` of uniformly left-computable nonnegative families, evaluation at computable points, lower semicontinuity (`LowerSemicontinuousOn`), and nontrivial separation witnesses.

**Main declarations**

- `Computability.IsLeftComputableReal`, `Computability.isLeftComputableReal_iff_strictMono`, `Computability.isLeftComputableReal_iff_dyadic`, `Computability.isLeftComputableReal_iff_rePred_lt`, `Computability.IsRightComputableReal`, `Computability.isRightComputableReal_neg_iff`, `Computability.isLeftComputableReal_neg_iff`, `Computability.isComputablePoint_cauchyRepReal_iff_left_and_right`, `Computability.IsLeftComputableReal.add`, `Computability.IsLeftComputableReal.mul_of_nonneg`, `Computability.isLeftComputableReal_ratCast`.
- `Computability.haltingTernaryReal`, `Computability.summable_haltingTernaryReal`, `Computability.haltingTernaryReal_bounds`, `Computability.isLeftComputableReal_haltingTernaryReal`, `Computability.isComputablePoint_haltingTernaryReal_iff`, `Computability.exists_isLeftComputableReal_and_not_isComputablePoint`, `Computability.exists_isLeftComputableReal_and_not_isRightComputableReal`.
- `Computability.ascendingRealRep`, `Computability.isComputablePoint_ascendingRealRep_iff`, `Computability.IsLeftComputableOn`, `Computability.isLeftComputableOn_iff_isComputableMap`, `Computability.IsLeftComputableOn.of_isComputableMap`, `Computability.IsLeftComputableOn.mono`, `Computability.IsLeftComputableOn.add`, `Computability.IsLeftComputableOn.mul_of_nonneg`, `Computability.isLeftComputableOn_finset_sum`, `Computability.IsLeftComputableOn.comp_mapsTo`, `Computability.isLeftComputableOn_tsum_of_isComputableMap`, `Computability.isLeftComputableOn_tsum`, `Computability.IsLeftComputableOn.isLeftComputableReal_apply`, `Computability.IsLeftComputableOn.lowerSemicontinuousOn`.

**Literature-linked results**

- *theorem, close match* — Specker–Turing halting reals encoding computably enumerable predicates as monotone converging series, yielding left-computable real numbers that are neither computable nor right-computable. (6 declarations; Specker 1949)
- *theorem, close match* — Left- and right-computable (Σ⁰₁ / Π⁰₁) real numbers, equivalences between monotone rational limits, dyadic limits, and c.e. Dedekind cuts, algebraic closure, and two-sided characterization of computable reals. (6 declarations; Zheng & Weihrauch 2001)
- *theorem, close match* — The ascending rational representation ρ_&lt; of ℝ, equivalence between uniform left-computability and (ρ_C, ρ_&lt;)-computability, closure under countable nonnegative series, and lower semicontinuity. (6 declarations; Weihrauch 2000)

**Sources**: [Specker 1949](https://doi.org/10.2307/2267043), *Nicht konstruktiv beweisbare Sätze der Analysis*; [Zheng & Weihrauch 2001](https://doi.org/10.1002/1521-3870(200101)47:1<51::aid-malq51>3.0.co;2-w), *The Arithmetical Hierarchy of Real Numbers*; Weihrauch 2000, *Computable Analysis: An Introduction*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*


### Reductions and Strict Separations in the Weihrauch Omniscience Hierarchy

`PaperLib.Computability.ComputableAnalysis.Omniscience.Hierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/Omniscience/Hierarchy.lean) · 29 public theorems · 2 definitions · 781 lines

This module establishes the positive Weihrauch reductions, topological and recursion-theoretic non-reducibility separations, and strict Weihrauch degree inequalities among $\mathrm{id}_{\mathbb{N}^\mathbb{N}}$, $\mathrm{LLPO}$, $\mathrm{LPO}$, $\mathrm{WKL}$, and $\lim$ on top of `Omniscience.Parallelization`:

- Positive strong and ordinary Weihrauch reductions (`strongWeihrauchReducible_llpo_lpo`, `strongWeihrauchReducible_lpo_lim`, `strongWeihrauchReducible_parallelize_lim_lim`, `strongWeihrauchReducible_wkl_lim`, `strongWeihrauchReducible_llpo_wkl`, `weihrauchReducible_id_llpo`).
- Topological separations on canonical `Weihrauch.Problem.WeihrauchLe` (`not_weihrauchLe_lpo_wkl`, `not_weihrauchLe_llpo_id`, `not_weihrauchLe_wkl_llpo`) and recursion-theoretic halting separations (`not_weihrauchReducible_lim_lpo`, `not_weihrauchReducible_lim_wkl`).
- Strict Weihrauch orderings (`weihrauchStrictLt_id_llpo`, `weihrauchStrictLt_llpo_lpo`, `weihrauchStrictLt_lpo_lim`, `weihrauchStrictLt_llpo_wkl`, `weihrauchStrictLt_wkl_lim`) and the corresponding strict inequalities in `WeihrauchDegree`.

**Main declarations**

- `Computability.strongWeihrauchReducible_llpo_lpo`, `Computability.weihrauchReducible_llpo_lpo`, `Computability.strongWeihrauchReducible_lpo_lim`, `Computability.weihrauchReducible_lpo_lim`, `Computability.strongWeihrauchReducible_parallelize_lim_lim`, `Computability.strongWeihrauchReducible_wkl_lim`, `Computability.weihrauchReducible_wkl_lim`, `Computability.strongWeihrauchReducible_llpo_wkl`, `Computability.weihrauchReducible_llpo_wkl`, `Computability.weihrauchReducible_id_llpo`: positive Weihrauch reductions.
- `Computability.not_weihrauchLe_lpo_wkl`, `Computability.not_weihrauchReducible_lpo_wkl`, `Computability.not_weihrauchReducible_lpo_llpo`, `Computability.not_weihrauchReducible_lim_lpo`, `Computability.not_weihrauchReducible_lim_wkl`, `Computability.not_weihrauchLe_llpo_id`, `Computability.not_weihrauchReducible_llpo_id`, `Computability.not_weihrauchLe_wkl_llpo`, `Computability.not_weihrauchReducible_wkl_llpo`: topological and recursion-theoretic separations.
- `Computability.weihrauchStrictLt_id_llpo`, `Computability.weihrauchStrictLt_llpo_lpo`, `Computability.weihrauchStrictLt_lpo_lim`, `Computability.weihrauchStrictLt_llpo_wkl`, `Computability.weihrauchStrictLt_wkl_lim`, `Computability.idBaire_degree_lt_llpoProblem_degree`, `Computability.llpoProblem_degree_lt_lpoProblem_degree`, `Computability.lpoProblem_degree_lt_limProblem_degree`, `Computability.llpoProblem_degree_lt_wklProblem_degree`, `Computability.wklProblem_degree_lt_limProblem_degree`: strict Weihrauch separations and degree inequalities.

**Literature-linked results**

- *theorem, close match* — Reductions, topological and recursion-theoretic non-reducibilities, and strict Weihrauch degree separations among id, LLPO, LPO, WKL, and lim. (22 declarations; Brattka & Gherardi 2011)

**Sources**: [Brattka & Gherardi 2011](https://doi.org/10.2178/jsl/1294170993), *Weihrauch degrees, omniscience principles and weak computability*; [Brattka, Gherardi & Pauly 2021](https://doi.org/10.1007/978-3-030-59234-9_11), *Weihrauch Complexity in Computable Analysis*


### Canonical Omniscience Problems and the Parallelization Equivalence for $\mathrm{WKL}$

`PaperLib.Computability.ComputableAnalysis.Omniscience.Parallelization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/Omniscience/Parallelization.lean) · 36 public theorems · 19 definitions · 813 lines

This module defines the canonical omniscience, binary-tree compactness, and limit problems in the Weihrauch lattice and establishes the strong Weihrauch equivalence between countably parallelized Lesser Limited Omniscience and Weak König's Lemma on top of `EffectiveEncoding`, `Weihrauch.Problem`, and `WeihrauchDegree`:

- Bounded-prefix Type-2 computability criterion (`isType2Computable_of_bounded_prefix`) for total stream operators whose output coordinates depend computably on a computable prefix length of the input stream.
- Canonical computational problems (`lpoProblem`, `IsAtMostOneNonzero`, `llpoProblem`, `treeOfCantor`, `wklProblem`, `limProblem`) alongside `Weihrauch.Problem.idBaire`.
- Strong Weihrauch equivalence $\widehat{\mathrm{LLPO}} \equiv_{\mathrm{sW}} \mathrm{WKL}$ (`strongWeihrauchReducible_parallelize_llpo_wkl`, `strongWeihrauchReducible_wkl_parallelize_llpo`, `strongWeihrauchEquiv_parallelize_llpo_wkl`, `weihrauchEquiv_parallelize_llpo_wkl`, `parallelizeClosure_llpoProblem_degree`).

**Main declarations**

- `Computability.isType2Computable_of_bounded_prefix`: Type-2 computability of total stream operators reading a computably bounded prefix of the input stream.
- `Computability.lpoProblem`, `Computability.IsAtMostOneNonzero`, `Computability.llpoProblem`, `Computability.treeOfCantor`, `Computability.wklProblem`, `Computability.limProblem`: canonical computational problems on `Weihrauch.Problem`.
- `Computability.strongWeihrauchReducible_parallelize_llpo_wkl`, `Computability.strongWeihrauchReducible_wkl_parallelize_llpo`, `Computability.strongWeihrauchEquiv_parallelize_llpo_wkl`, `Computability.weihrauchEquiv_parallelize_llpo_wkl`, `Computability.parallelizeClosure_llpoProblem_degree`: parallelization equivalence between $\widehat{\mathrm{LLPO}}$ and $\mathrm{WKL}$.

**Literature-linked results**

- *theorem, close match* — Canonical Weihrauch problems LPO, LLPO, WKL, and lim, and the strong Weihrauch equivalence between countably parallelized LLPO and Weak König's Lemma (\widehat{LLPO} ≡_{sW} WKL). (5 declarations; Brattka & Gherardi 2011)
- *theorem, close match* — Type-2 computability of total stream operators whose output coordinates depend computably on a computably bounded prefix of the input stream. (1 declaration; Weihrauch 2000)

**Sources**: [Brattka & Gherardi 2011](https://doi.org/10.2178/jsl/1294170993), *Weihrauch degrees, omniscience principles and weak computability*; Weihrauch 2000, *Computable Analysis: An Introduction*; [Brattka, Gherardi & Pauly 2021](https://doi.org/10.1007/978-3-030-59234-9_11), *Weihrauch Complexity in Computable Analysis*


### Dyadic Real Oracles, Oracle Turing Machines on Reals, and Continuity

`PaperLib.Computability.ComputableAnalysis.OracleReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/OracleReal.lean) · 104 public theorems · 15 definitions · 1,420 lines

This module develops the oracle-Turing-machine model of real-number computability over dyadic rational approximations (`TauCeti.Oracle.Single.Code`) and bridges it to `cauchyRepReal`:

- Dyadic rationals `IsDyadicRat` (`dyadicRat`, subring closure, witnesses) and dyadic real oracles `IsDyadicOracle` (including strict half-modulus oracle existence for every `x : ℝ`).
- Real evaluation `ComputesRealAt` / `ComputesRealAtLe` via `encodeRatOracle`, pointwise/uniform computability `IsOracleComputableAt` / `IsOracleComputableOn`, and `IsOracleComputableReal`.
- Continuity (`IsOracleComputableOn.continuousOn`), equivalence with `IsComputableMap` on `cauchyRepReal.subtype`, and analytic closure (`abs`, `exp`, `log`, `rpow`, `inv`, `fract`, `floor` away from `ℤ`, and `Int.fract (1 / x)`).

**Main declarations**

- `Computability.dyadicRat`, `Computability.IsDyadicRat`, `Computability.IsDyadicOracle`, `Computability.exists_isDyadicOracle_half`, `Computability.exists_isDyadicOracle`.
- `Computability.encodeRatOracle`, `Computability.ComputesRealAt`, `Computability.ComputesRealAtLe`, `Computability.IsOracleComputableAt`, `Computability.IsOracleComputableOn`, `Computability.IsOracleComputableReal`, `Computability.IsOracleComputableAt_iff_le`, `Computability.isOracleComputableOn_iff_le`, `Computability.isOracleComputableReal_iff_isComputablePoint_cauchyRepReal`.
- `Computability.IsOracleComputableOn.continuousOn`, `Computability.isOracleComputableOn_iff_isComputableMap_cauchyRepReal`, `Computability.isComputableMap_realAbs`, `Computability.isComputableMap_realInv`, `Computability.isComputableMap_realExp`, `Computability.isComputableMap_realLog_Ioi`, `Computability.isComputableMap_fract`, `Computability.isOracleComputableOn_intFloor_compl`, `Computability.isOracleComputableOn_fract_one_div`.

**Literature-linked results**

- *theorem, close match* — Ko–Friedman dyadic-oracle Turing machine computability of real numbers and real functions, finite-use domain continuity, and equivalence with Type-2 Cauchy computability. (4 declarations; Ko & Friedman 1982)
- *theorem, close match* — Closure of oracle-computable and Cauchy-computable real functions under arithmetic, absolute value, reciprocal, exponential, logarithm, real powers, and floor/fractional-part away from jump discontinuities. (10 declarations; Ko 1991)

**Sources**: [Ko & Friedman 1982](https://doi.org/10.1016/0304-3975(82)90014-9), *Computational Complexity of Real Functions*; Ko 1991, *Complexity Theory of Real Functions*


### Computable Trees with Only Computable Paths and Isolated Path Listings

`PaperLib.Computability.ComputableAnalysis.PACTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/PACTree.lean) · 35 public theorems · 18 definitions · 1,497 lines

This module develops computable binary trees with no dead ends whose infinite paths are all computable (*PAC trees*), their isolated paths, guided path selection on Cantor space, density of isolated paths in PAC trees, and the Goncharov–Nurtazin–Millar–Hirschfeldt construction of a nonempty PAC tree whose isolated paths admit no computable listing.

**Main declarations**

- `PaperLib.Computability.HasNoDeadEnds`, `PaperLib.Computability.IsPACTree`, `PaperLib.Computability.IsIsolatedPath`, `PaperLib.Computability.isolatedPaths`, `PaperLib.Computability.IsComputableListing`, `PaperLib.Computability.HasComputableListing`: core definitions and `_def`/`_iff` APIs.
- `PaperLib.Computability.isIsolatedPath_iff_exists_unique_ext`, `PaperLib.Computability.IsBinaryTree.hasNoDeadEnds_isIsolatedPath_iff_no_splitting_above`, `PaperLib.Computability.countable_isolatedPaths`: characterizations and countability of isolated paths.
- `PaperLib.Computability.guidedPathStep`, `PaperLib.Computability.guidedNode`, `PaperLib.Computability.guidedPath`, `PaperLib.Computability.guidedNodeOfBits`, `PaperLib.Computability.computable_guidedNodeOfBits`, `PaperLib.Computability.guidedNodeOfBits_eq_guidedNode`, `PaperLib.Computability.continuous_guidedPath`, `PaperLib.Computability.IsPACTree.guidedPath_mem_isolatedPaths_of_not_computable`, `PaperLib.Computability.IsPACTree.exists_isolatedPath_mem_wordCylinder`, `PaperLib.Computability.IsPACTree.dense_isolatedPaths`: guided path selection and density of isolated paths in PAC trees.
- `PaperLib.Computability.exists_isPACTree_not_hasComputableListing`, `PaperLib.Computability.exists_isPACTree_hasComputableListing`, `PaperLib.Computability.exists_not_isPACTree`: the Goncharov–Nurtazin–Millar–Hirschfeldt theorem and separation witnesses.

**Literature-linked results**

- *theorem, close match* — Characterization of isolated paths via unique extension and absence of splitting, countability of isolated paths, and density of isolated paths in any PAC tree. (6 declarations; Jockusch & Soare 1972)
- *theorem, close match* — Existence of a nonempty computable binary tree with no dead ends whose infinite paths are all computable yet whose isolated paths admit no computable listing (Goncharov-Nurtazin-Millar-Hirschfeldt construction). (1 declaration; Goncharov & Nurtazin 1973)

**Sources**: [Jockusch & Soare 1972](https://doi.org/10.1090/s0002-9947-1972-0316227-0), *Π⁰₁ classes and degrees of theories*; [Goncharov & Nurtazin 1973](https://doi.org/10.1007/bf02219289), *Constructive models of complete solvable theories*; [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*; [Hirschfeldt 2014](https://doi.org/10.1142/9208), *Slicing the Truth*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*


### Closed Linear Operators and the Bounded Case of the Pour-El–Richards First Main Theorem

`PaperLib.Computability.ComputableAnalysis.PourElRichards.Bounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/PourElRichards/Bounded.lean) · 12 public theorems · 2 definitions · 443 lines

This module develops foundational tools for closed partially defined linear operators $T : X \to_{\mathrm{l.}} Y$ (`LinearPMap ℝ X Y`) between computable real Banach spaces and proves the bounded half of the Pour-El–Richards First Main Theorem:

- Sequential closedness `LinearPMap.isClosed_iff_seq` on first-countable topological vector spaces, partial-function lift `LinearPMap.toPFun` to `X →. Y`, domain inclusion `ratSpanMemDomain` and rational-combination linearity on `ratLinearSpan e`, and the rational-span boundedness predicate `IsBoundedOnRatSpan`.
- **Bounded case (`pour_el_richards_bounded_of_bound`, `pour_el_richards_bounded`)**: if a closed linear operator $T$ whose domain contains an effective generating sequence $e$ with computable image sequence $(T e_k)_{k \in \mathbb{N}}$ satisfies $\|T u\| \le M \|u\|$ on `ratLinearSpan e`, then $T.\mathrm{domain} = \top$, $T$ extends uniquely to a continuous linear operator $L : X \to_L[\mathbb{R}] Y$ with $\|L x\| \le M \|x\|$, both `T.toPFun` and `(L : X →. Y)` are $(\delta_X, \delta_Y)$-computable, and $T$ maps every computable vector to a computable vector.

**Main declarations**

- `LinearPMap.isClosed_iff_seq`, `LinearPMap.toPFun`: sequential closedness characterization and partial-function lift of `LinearPMap`.
- `Computability.ratSpanMemDomain`, `Computability.linearPMap_evalRatComb`, `Computability.linearPMap_ratCombSeq`, `Computability.IsBoundedOnRatSpan`, `Computability.not_isBoundedOnRatSpan_iff`: rational-span domain membership, linearity, and operator boundedness on `ratLinearSpan e`.
- `Computability.pour_el_richards_bounded_of_bound`, `Computability.pour_el_richards_bounded`: Pour-El–Richards First Main Theorem for bounded operators (preserving exact norm bound $M$).

**Literature-linked results**

- *theorem, close match* — Bounded direction of the Pour-El–Richards First Main Theorem: a closed linear operator bounded on the dense rational span of an effective generating sequence with computable images extends globally to a computable continuous linear operator. (7 declarations; Pour-El & Richards 1983)

**Sources**: [Pour-El & Richards 1983](https://doi.org/10.1090/s0002-9947-1983-0682717-1), *Computability and Noncomputability in Classical Analysis*; [Pour-El & Richards 1989](https://doi.org/10.1007/978-3-662-21717-7), *Computability in Analysis and Physics*


### Four-Way Equivalence and Separation Witnesses for the Pour-El–Richards First Main Theorem

`PaperLib.Computability.ComputableAnalysis.PourElRichards.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/PourElRichards/Equivalence.lean) · 5 public theorems · 2 definitions · 281 lines

This module combines the bounded and unbounded halves of the Pour-El–Richards First Main Theorem (`PaperLib.Computability.ComputableAnalysis.PourElRichards.Bounded` and `Unbounded`) into the full four-way equivalence (`List.TFAE`) and pairwise equivalences characterizing when a closed linear operator $T : X \to_{\mathrm{l.}} Y$ between computable real Banach spaces preserves computability, together with positive and negative separation witnesses on $\mathbb{R}$ and $\ell^\infty(\mathbb{N})$. All results in this module are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.Computability.ComputableAnalysis.pour_el_richards_tfae`: four-way `List.TFAE` equivalence between $(\delta_X, \delta_Y)$-computability of `T.toPFun`, computable-point preservation on `T.domain`, boundedness on `ratLinearSpan e`, and global domain $T.\mathrm{domain} = \top$ with a continuous linear representative $L : X \to_L[\mathbb{R}] Y$.
- `PaperLib.Computability.ComputableAnalysis.isComputableMap_toPFun_iff_isBoundedOnRatSpan`: pairwise equivalence between $(\delta_X, \delta_Y)$-computability of `T.toPFun` and boundedness on `ratLinearSpan e`.
- `PaperLib.Computability.ComputableAnalysis.forall_computablePoint_iff_isBoundedOnRatSpan`: pairwise equivalence between computable-point preservation on `T.domain` and boundedness on `ratLinearSpan e`.
- `PaperLib.Computability.ComputableAnalysis.exists_closed_isBoundedOnRatSpan_real`: positive non-vacuity witness on $\mathbb{R}$.
- `PaperLib.Computability.ComputableAnalysis.exists_closed_not_isBoundedOnRatSpan_lp`: negative non-tautology witness of an unbounded closed linear operator on $\ell^\infty(\mathbb{N})$.

**Literature-linked results**

- *theorem, close match* — Full four-way equivalence of the Pour-El–Richards First Main Theorem equating Type-2 computability, computable-point preservation, rational-span boundedness, and global continuous linear extension for closed linear operators on computable Banach spaces. (5 declarations; Pour-El & Richards 1989)
- *theorem, close match* — Original proof that a closed linear operator between Banach spaces with computability structures preserves computability if and only if it is bounded. (2 declarations; Pour-El & Richards 1983)

**Sources**: [Pour-El & Richards 1989](https://doi.org/10.1007/978-3-662-21717-7), *Computability in Analysis and Physics*; [Pour-El & Richards 1983](https://doi.org/10.1090/s0002-9947-1983-0682717-1), *Computability and Noncomputability in Classical Analysis*; Weihrauch 2000, *Computable Analysis: An Introduction*


### The Unbounded Case of the Pour-El–Richards First Main Theorem

`PaperLib.Computability.ComputableAnalysis.PourElRichards.Unbounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/PourElRichards/Unbounded.lean) · 1 public theorems · 0 definitions · 815 lines

This module proves the unbounded half of the Pour-El–Richards First Main Theorem under standard Lean axioms, building on `PaperLib.Computability.ComputableAnalysis.PourElRichards.Bounded`. Suppose $T : X \to_{\mathrm{l.}} Y$ is a closed partially defined linear operator between computable real Banach spaces whose domain contains an effective generating sequence $e$ with computable image sequence $(T e_k)_{k \in \mathbb{N}}$ in $Y$, and suppose $T$ is unbounded on the rational linear span `ratLinearSpan e`. The construction produces a computable vector $x \in T.\mathrm{domain}$ whose image $T x$ is noncomputable in $Y$ in four stages:

1. **Dovetailed injective enumeration**: fix a dovetailed injective computable enumeration $a : \mathbb{N} \to \mathbb{N}$ of a noncomputable computably enumerable subset $A \subseteq \mathbb{N}$.
2. **Rational norm-approximation search**: using computable rational approximations to $\|\alpha_e(c)\|_X$ and $\|T(\alpha_e(c))\|_Y$, unboundedness on `ratLinearSpan e` yields via unbounded search computable sequences of positive scaling factors $q_s > 0$ and basis-combination codes $c_s \in \mathbb{N}$ such that $u_s = q_s \alpha_e(c_s) \in T.\mathrm{domain}$ satisfies $\|q_s \alpha_e(c_s)\|_X \le 2^{-(s+3)}$ and $\frac{7}{8} 4^{-a(s)} \le \|T(q_s \alpha_e(c_s))\|_Y \le \frac{9}{8} 4^{-a(s)}$ for every $s \in \mathbb{N}$.
3. **Rapid Cauchy convergence and sequential closedness**: the partial sums $x_n = \sum_{s=0}^n u_s$ define a computable rapid Cauchy stream converging to $x = \sum_{s=0}^\infty u_s$, while $\sum_{s=0}^\infty T u_s$ converges absolutely in $Y$ to $y$; sequential closedness of $T$ places $x \in T.\mathrm{domain}$ with $T x = y$.
4. **Course-of-values tail-gap contradiction**: if $y = T x$ were computable in $Y$, computable rational approximations $\rho(N, 2m+5)$ to $\|y - T x_N\|_Y$ would separate $m \notin A$ from $m \in A$ across the threshold $\frac{7}{16} 4^{-m}$ once every $j < m$ in $A$ has appeared by stage $N$, yielding a course-of-values decision procedure for $A$ and contradicting the noncomputability of $A$.

**Main declarations**

- `Computability.pour_el_richards_unbounded`: Pour-El–Richards First Main Theorem for unbounded operators.

**Literature-linked results**

- *theorem, close match* — Unbounded direction of the Pour-El–Richards First Main Theorem: every closed linear operator unbounded on the rational span of an effective generating sequence maps some computable vector in its domain to a noncomputable vector. (1 declaration; Pour-El & Richards 1989)
- *theorem, close match* — Construction via an injective computable enumeration of a noncomputable c.e. set of a computable domain element whose image under an unbounded closed linear operator is noncomputable. (1 declaration; Pour-El & Richards 1983)

**Sources**: [Pour-El & Richards 1989](https://doi.org/10.1007/978-3-662-21717-7), *Computability in Analysis and Physics*; [Pour-El & Richards 1983](https://doi.org/10.1090/s0002-9947-1983-0682717-1), *Computability and Noncomputability in Classical Analysis*; Weihrauch 2000, *Computable Analysis: An Introduction*


### Computable Complex Representation and Effective Power Series Convergence

`PaperLib.Computability.ComputableAnalysis.PowerSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/PowerSeries.lean) · 43 public theorems · 5 definitions · 866 lines

This module develops Type-Two Effectivity over the complex numbers `ℂ`, complex power series convergence and Cauchy--Hadamard radius bridges, and the effective uniform convergence criterion for complex power series on closed disks and compact subsets, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Complex Cauchy representation**: `PaperLib.Computability.cauchyRepComplex` via `evenSubseq` and `oddSubseq` into `cauchyRepReal`, computability of real/imaginary parts, pairing, real embedding, rationals, imaginary unit `Complex.I`, negation, addition, subtraction, multiplication, and rational-approximation characterizations of single and double computable complex sequences.
- **Power series convergence and Cauchy--Hadamard radius bridges**: `PaperLib.Computability.powerSeriesPartialSum`, `PaperLib.Computability.PowerSeriesConvergesAt`, Cauchy-sequence and summability bridges, term-vanishing necessity, and convergence/divergence inside/outside `(FormalMultilinearSeries.ofScalars ℂ a).radius`.
- **Effective convergence and effective power series convergence criterion**: `PaperLib.Computability.EffectivelyConvergesTo`, `PaperLib.Computability.EffectivelyUniformlyConvergesOn`, computable-limit preservation under `cauchyRepReal` and `cauchyRepComplex`, and the Pour-El & Richards / Weihrauch effective convergence criterion on closed disks and compact subsets of the disk of radius `R`.

**Main definitions**

- `PaperLib.Computability.cauchyRepComplex`: standard Cauchy representation of `ℂ` via interleaved rapid rational Cauchy names for real and imaginary parts.
- `PaperLib.Computability.powerSeriesPartialSum`, `PaperLib.Computability.PowerSeriesConvergesAt`: partial sums and pointwise convergence of complex power series.
- `PaperLib.Computability.EffectivelyConvergesTo`, `PaperLib.Computability.EffectivelyUniformlyConvergesOn`: effective dyadic convergence for sequences and function sequences on pseudo-metric spaces.

**Main results**

- `PaperLib.Computability.isComputableMap_cauchyRepComplex_iff`, `PaperLib.Computability.isComputablePoint_cauchyRepComplex_iff`, `PaperLib.Computability.isComputableMap_nat_cauchyRepComplex_iff`, `PaperLib.Computability.isComputableMap_nat_prod_cauchyRepComplex_iff`: coordinatewise and rational-approximation characterizations of computable maps and sequences into `ℂ`.
- `PaperLib.Computability.isComputableMap_complexRe`, `PaperLib.Computability.isComputableMap_complexIm`, `PaperLib.Computability.isComputableMap_complexMk`, `PaperLib.Computability.isComputableMap_complexOfReal`, `PaperLib.Computability.isComputablePoint_cauchyRepComplex_rat`, `PaperLib.Computability.isComputablePoint_cauchyRepComplex_I`, `PaperLib.Computability.isComputablePoint_cauchyRepComplex_rat_add_mul_I`, `PaperLib.Computability.exists_not_isComputablePoint_cauchyRepComplex`, `PaperLib.Computability.isComputableMap_complexNeg`, `PaperLib.Computability.isComputableMap_complexAdd`, `PaperLib.Computability.isComputableMap_complexSub`, `PaperLib.Computability.isComputableMap_complexMul`: computability of complex field operations and non-computable complex witness.
- `PaperLib.Computability.powerSeriesConvergesAt_iff_cauchySeq`, `PaperLib.Computability.PowerSeriesConvergesAt.of_summable`, `PaperLib.Computability.PowerSeriesConvergesAt.tendsto_term_zero`, `PaperLib.Computability.PowerSeriesConvergesAt.le_radius`, `PaperLib.Computability.powerSeriesConvergesAt_of_lt_radius`, `PaperLib.Computability.not_powerSeriesConvergesAt_of_radius_lt`: Cauchy--Hadamard radius bridges for complex power series.
- `PaperLib.Computability.EffectivelyConvergesTo.isComputablePoint_cauchyRepReal`, `PaperLib.Computability.EffectivelyConvergesTo.isComputablePoint_cauchyRepComplex`, `PaperLib.Computability.EffectivelyUniformlyConvergesOn.tendstoUniformlyOn`, `PaperLib.Computability.effective_powerSeries_uniformConvergence_closedBall`, `PaperLib.Computability.effective_powerSeries_uniformConvergence_of_isCompact`: effective limit preservation and the effective uniform convergence criterion on closed disks and compact subsets.

**Literature-linked results**

- *theorem, close match* — Effective convergence of sequences and effective uniform convergence of computable complex power series on closed disks and compact subsets strictly inside the disk of convergence. (4 declarations; Pour-El & Richards 1989)
- *theorem, close match* — Admissible Cauchy representation of ℂ via interleaved real and imaginary rapid Cauchy streams, computable complex field arithmetic, and Cauchy–Hadamard radius convergence bridges. (12 declarations; Weihrauch 2000)

**Sources**: [Pour-El & Richards 1989](https://doi.org/10.1007/978-3-662-21717-7), *Computability in Analysis and Physics*; Weihrauch 2000, *Computable Analysis: An Introduction*


### Represented Spaces, Realizers, and Computable Maps

`PaperLib.Computability.ComputableAnalysis.RepresentedSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/RepresentedSpace.lean) · 73 public theorems · 8 definitions · 700 lines

This module develops Type-2 Effectivity over the canonical partial surjective representation type `Weihrauch.Representation` (`PaperLib.Computability.Weihrauch.Representation`) and the prefix- monotone word-machine framework (`PaperLib.Computability.ComputableAnalysis.WordMachine`):

- Computable points (`Weihrauch.Representation.IsComputablePoint`) and computable equivalence of representations (`Weihrauch.Representation.ComputablyEquiv`).
- Realizers (`Computability.IsRealizer`), represented continuous partial maps (`Computability.IsContinuousMap`), and represented computable partial maps (`Computability.IsComputableMap`).
- Closure under identities, constants, partial and total composition, preservation of computable points, and invariance of computable points and computable maps under computable equivalence.
- Computable-analysis representations (`Weihrauch.Representation.ofDenumerable`, `Weihrauch.Representation.bool`, `Weihrauch.Representation.cantor`), computability of projections, injections, and coordinate maps for the canonical `Weihrauch.Representation` constructions (`idBaire`, `natRep`, `prod`, `sum`, `piNat`, `subtype`), and the characterization `Computability.isComputableMap_natRep_iff` of computable sequences $\mathbb{N} \to Y$.
- Nontrivial positive and negative separation witnesses for `Weihrauch.Representation.IsComputablePoint`, `Computability.IsContinuousMap`, `Computability.IsComputableMap`, and `Weihrauch.Representation.ComputablyEquiv`.

**Main declarations**

- `Weihrauch.Representation.IsComputablePoint`, `Weihrauch.Representation.ComputablyEquiv`: computable points and computable equivalence on canonical `Weihrauch.Representation`.
- `Computability.IsRealizer`, `Computability.IsContinuousMap`, `Computability.IsComputableMap`: realizers, continuous maps, and computable maps between represented spaces.
- `Computability.IsComputableMap.comp`, `Computability.IsComputableMap.comp_total`, `Computability.IsComputableMap.isComputablePoint_of_mem`, `Weihrauch.Representation.ComputablyEquiv.isComputablePoint_iff`, `Weihrauch.Representation.ComputablyEquiv.isComputableMap_congr`: closure and invariance API.
- `Weihrauch.Representation.ofDenumerable`, `Weihrauch.Representation.bool`, `Weihrauch.Representation.cantor`, `Computability.isComputableMap_natRep_iff`: discrete/Cantor representations and computable-sequence characterization.

**Literature-linked results**

- *theorem, close match* — Foundational Type-2 Effectivity concepts on represented spaces: computable points, realizers, represented continuous and computable partial maps, composition closure, and computable equivalence of representations. (5 declarations; Kreitz & Weihrauch 1985)
- *theorem, close match* — Standard discrete, Boolean, Cantor, product, coproduct, countable sequence, and subspace representations, together with computable sequence characterization. (9 declarations; Weihrauch 2000)

**Sources**: [Kreitz & Weihrauch 1985](https://doi.org/10.1016/0304-3975(85)90208-7), *Theory of representations*; Weihrauch 2000, *Computable Analysis: An Introduction*; [Brattka, Hertling & Weihrauch 2008](https://doi.org/10.1007/978-0-387-68546-5_18), *A Tutorial on Computable Analysis*


### Semi-Computable and Weakly Computable Real Numbers

`PaperLib.Computability.ComputableAnalysis.SemiComputableReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/SemiComputableReal.lean) · 20 public theorems · 10 definitions · 1,219 lines

First level of the Zheng–Weihrauch arithmetic hierarchy of real numbers: computable (`Δ₁`), left-computable (`Σ₁`), right-computable (`Π₁`), semi-computable (`C₁ = Σ₁ ∪ Π₁`), and weakly computable / difference-of-left-computable (`C₂`) real numbers, including `Δ₁ = Σ₁ ∩ Π₁`, the Weihrauch–Zheng absolutely convergent computable-limit characterization of `C₂`, the Specker–Turing separation `Δ₁ ⊂neq Σ₁, Π₁`, and the Ambos-Spies–Weihrauch–Zheng finite-injury separation `Σ₁ ∪ Π₁ ⊂neq C₂`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ComputableAnalysis.ZhengWeihrauch.Delta1`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.Sigma1`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.Pi1`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.SemiComputable`: the classes `Δ₁`, `Σ₁`, `Π₁`, and `C₁ = Σ₁ ∪ Π₁`.
- `PaperLib.ComputableAnalysis.ZhengWeihrauch.WeaklyComputable`: the class `C₂` of weakly computable (d-c.e.) real numbers `{ a - b | a, b ∈ Σ₁ }`.

**Main results**

- `PaperLib.ComputableAnalysis.ZhengWeihrauch.delta1_eq_sigma1_inter_pi1`: `Δ₁ = Σ₁ ∩ Π₁`.
- `PaperLib.ComputableAnalysis.ZhengWeihrauch.mem_weaklyComputable_iff_summable_diff`: a real number belongs to `C₂` iff it is the limit of a computable sequence `(αₙ)` with `∑ |αₙ₊₁ - αₙ| < ∞`.
- `PaperLib.ComputableAnalysis.ZhengWeihrauch.exists_pos_mem_sigma1_not_mem_delta1`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.delta1_ssubset_sigma1`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.delta1_ssubset_pi1`: Specker–Turing halting-real separations `Δ₁ ⊂neq Σ₁` (with strictly positive witness) and `Δ₁ ⊂neq Π₁`.
- `PaperLib.ComputableAnalysis.ZhengWeihrauch.exists_mem_weaklyComputable_not_mem_semiComputable`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.semiComputable_ssubset_weaklyComputable`: Ambos-Spies–Weihrauch–Zheng finite-injury separation `Σ₁ ∪ Π₁ ⊂neq C₂`.

**Sources**: [Sommese & Verschelde 2000](https://doi.org/10.1006/jcom.2000.0554), *Numerical Homotopies to Compute Generic Points on Positive Dimensional Algebraic Sets*; [Weihrauch & Zheng 1998](https://doi.org/10.1007/bfb0055831), *A finite hierarchy of the recursively enumerable real numbers*; [Specker 1949](https://doi.org/10.2307/2267043), *Nicht konstruktiv beweisbare Sätze der Analysis*


### Solovay and S2a Reducibilities on Real Numbers

`PaperLib.Computability.ComputableAnalysis.SolovayReducibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/SolovayReducibility.lean) · 42 public theorems · 15 definitions · 1,132 lines

This module develops computably approximable real numbers ($\Delta^0_2$ reals), Solovay reducibility, and $S_{2a}$-reducibility over $\mathbb{R}$:

- **Computably approximable reals** (`IsComputablyApproximableReal`): real limits of computable sequences of rational numbers, containing all left- and right-computable reals and all rationals, closed under negation, addition, and subtraction, yet forming only a countable subset of $\mathbb{R}$ (and hence omitting reals in $[0, 1)$).
- **Solovay reducibility** (`IsSolovayReducibleWith`, `IsSolovayReducible`): existence of a partial recursive rational map $g : \mathbb{Q} \rightharpoonup \mathbb{Q}$ satisfying $0 < \alpha - g(q) < c(\beta - q)$ for all rationals $q < \beta$, with constant positivity, left-limit approximation, reflexivity, transitivity, and downward closure of `IsLeftComputableReal`.
- **$S_{2a}$-reducibility** (`IsS2aReducibleWith`, `IsS2aReducible`): synchronous computable rational approximations $a_n \to \alpha$ and $b_n \to \beta$ satisfying $|\alpha - a_n| \le c (|\beta - b_n| + 2^{-n})$ for all $n \in \mathbb{N}$, together with the implication from Solovay reducibility over computably approximable targets (for left-computable constants $c$, arbitrarily tight constants $c' > c$, and unparametrized reducibility) and the strict separation witnessing two computably approximable reals that are $S_{2a}$-reducible but not Solovay reducible.

**Main definitions**

- `Computability.IsComputablyApproximableReal`: real numbers obtained as limits of computable sequences of rational numbers.
- `Computability.IsSolovayReducibleWith`, `Computability.IsSolovayReducible`: Solovay reducibility with an explicit constant $c \in \mathbb{R}$ and unparametrized Solovay reducibility $\alpha \le_{\mathrm{S}} \beta$.
- `Computability.IsS2aReducibleWith`, `Computability.IsS2aReducible`: $S_{2a}$-reducibility with an explicit constant $c \in \mathbb{R}$ and unparametrized $S_{2a}$-reducibility $\alpha \le_{S_{2a}} \beta$.

**Main results**

- `Computability.IsLeftComputableReal.isComputablyApproximableReal`, `Computability.IsRightComputableReal.isComputablyApproximableReal`, `Computability.IsComputablyApproximableReal.neg`, `Computability.IsComputablyApproximableReal.add`, `Computability.IsComputablyApproximableReal.sub`, `Computability.exists_not_isComputablyApproximableReal_Ico`: closure properties and countability separation for computably approximable reals.
- `Computability.IsSolovayReducibleWith.pos_const`, `Computability.IsSolovayReducibleWith.tendsto_left`, `Computability.isSolovayReducible_refl`, `Computability.IsSolovayReducible.trans`, `Computability.IsLeftComputableReal.of_isSolovayReducibleWith`: preorder properties of Solovay reducibility and downward closure of left-computable reals.
- `Computability.isS2aReducibleWith_of_isSolovayReducibleWith`, `Computability.isS2aReducibleWith_of_isSolovayReducibleWith_lt`, `Computability.isS2aReducible_of_isSolovayReducible`: Solovay reducibility implies $S_{2a}$-reducibility on computably approximable targets.
- `Computability.exists_isS2aReducible_and_not_isSolovayReducible`: strict separation witnessing computably approximable reals with $\alpha \le_{S_{2a}} \beta$ and $\alpha \not\le_{\mathrm{S}} \beta$.

**Literature-linked results**

- *theorem, close match* — Solovay reducibility between real numbers via partial recursive rational left-translations with linear error bound, preorder laws, and downward closure of left-computable (c.e.) reals. (6 declarations; Calude, Hertling, Khoussainov & Wang 2001)
- *theorem, close match* — Computably approximable (Δ⁰₂) reals, S_{2a}-reducibility via synchronous rational approximations, implication from Solovay reducibility to S_{2a}-reducibility, and strict separation between S_{2a}- and Solovay reducibility. (9 declarations; Zheng & Rettinger 2004)

**Sources**: [Calude, Hertling, Khoussainov & Wang 2001](https://doi.org/10.1016/s0304-3975(99)00159-0), *Recursively enumerable reals and Chaitin Ω numbers*; [Zheng & Rettinger 2004](https://doi.org/10.1007/978-3-540-27798-9_39), *On the Extensions of Solovay-Reducibility*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*


### Computational Problems, Oracle Algebraic Trees, and Solvability Complexity Index $1$

`PaperLib.Computability.ComputableAnalysis.SolvabilityComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/SolvabilityComplexity.lean) · 25 public theorems · 40 definitions · 1,380 lines

Flags: 9 formalization caveats

This module develops the foundational framework of the Solvability Complexity Index (SCI):

1. **Computational problems**: `PaperLib.Computability.ComputationalProblem`, bundling an instance domain $\Omega$, target space $\mathcal{M}$, real-valued oracle family $\Lambda = \{f_i : \Omega \to \mathbb{R}\}_{i \in \iota}$, and problem map $\Xi : \Omega \to \mathcal{M}$, plus `PaperLib.Computability.ComputationalProblem.toSetProblem`.
2. **Finite-depth oracle algebraic computation trees**: `PaperLib.Computability.AlgTree`, `PaperLib.Computability.RealAlgTree`, and `PaperLib.Computability.FinsetRealAlgTree`, supporting oracle queries, field operations ($+, -, \times, /$), square roots ($\sqrt{\cdot}$), rational constants, and order comparisons ($<$), together with finite queried-oracle localization.
3. **General halting oracle algebraic computation trees and sequential search**: `PaperLib.Computability.OracleAlgTree`, `PaperLib.Computability.OracleRealAlgTree`, and `PaperLib.Computability.OracleFinsetAlgTree`, supporting finite-tree embeddings, finite-query localization on halting inputs, and sequential error-threshold search (`PaperLib.Computability.OracleAlgTree.seqSearch`).
4. **Solvability complexity index $1$ ($\Delta_1^A$)**: `PaperLib.Computability.HasSolvabilityComplexityOne`, the error-control equivalence `PaperLib.Computability.hasSolvabilityComplexityOne_iff_exists_errorBound`, finite-query fooling barrier `PaperLib.Computability.not_hasSolvabilityComplexityOne_of_fooling`, empty/unbounded-target exclusions (`PaperLib.Computability.not_hasSolvabilityComplexityOne_of_problemMap_empty`, `PaperLib.Computability.not_hasSolvabilityComplexityOne_of_not_isBounded`), and benchmark problems (`PaperLib.Computability.pointEvalProblem`, `PaperLib.Computability.singleTrueProblem`).

**Public declarations** (extracted from source; the module docstring lists none)

`ComputationalProblem`, `ComputationalProblem.mk_evalFn`, `ComputationalProblem.mk_problemMap`, `ComputationalProblem.evalAt`, `ComputationalProblem.evalAt_apply`, `ComputationalProblem.toSetProblem`, `ComputationalProblem.toSetProblem_evalFn`, `ComputationalProblem.toSetProblem_problemMap`, `AlgTree`, `RealAlgTree`, `FinsetRealAlgTree`, `AlgTree.evalWith`, `AlgTree.queriedOracleList`, `AlgTree.queriedOracles`, `AlgTree.queriedOracles_leaf`, `AlgTree.queriedOracles_oracle`, `AlgTree.evalWith_and_queriedOracleList_eq_of_eqOn`, `RealAlgTree.evalFrom`, `RealAlgTree.eval`, `RealAlgTree.queriedOracles`, `RealAlgTree.eval_eq_of_eqOn_queriedOracles`, `FinsetRealAlgTree.evalFinset`, `FinsetRealAlgTree.queriedOracles`, `FinsetRealAlgTree.evalFinset_eq_of_eqOn_queriedOracles`, `AlgStep`, `OracleAlgTree`, `OracleRealAlgTree`, `OracleFinsetAlgTree`, `ExecOutcome`, `OracleAlgTree.stepState`, `OracleAlgTree.execFrom`, `OracleAlgTree.exec`, `OracleAlgTree.HaltsOn`, `OracleAlgTree.outcome`, `OracleAlgTree.outcome_eq_of_exec_eq_some`, `OracleAlgTree.exec_eq_some_outcome`, `OracleAlgTree.queriedOracles`, `OracleRealAlgTree.eval`, `OracleFinsetAlgTree.evalFinset`, `OracleAlgTree.outcome_eq_of_eqOn_queriedOracles` …

**Sources**: [Hansen 2011](https://doi.org/10.1090/s0894-0347-2010-00676-5), *On the Solvability Complexity Index, the n-pseudospectrum and approximations of spectra of operators*; [Ben-Artzi, Hansen, Nevanlinna & Seidel 2015](https://doi.org/10.1016/j.crma.2015.08.002), *New barriers in complexity theory: On the solvability complexity index and the towers of algorithms*; [Colbrook & Hansen 2022](https://doi.org/10.4171/jems/1289), *The foundations of spectral computations via the Solvability Complexity Index hierarchy*; [Blum, Cucker, Shub & Smale 1998](https://doi.org/10.1007/978-1-4612-0701-6), *Complexity and Real Computation*


### Computability of `π`, Trigonometric, and Logarithmic Functions

`PaperLib.Computability.ComputableAnalysis.Trigonometric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/Trigonometric.lean) · 16 public theorems · 3 definitions · 590 lines

Uniform computability for Archimedes' constant `π`, the trigonometric functions `sin`, `cos`, and `tan`, and the real natural logarithm `Real.log` on positive computable reals and sequences, proved under standard Lean axioms.

**Main definitions**

- This module introduces no new public types; it extends the computable real and sequence predicates from `PaperLib.Computability.ComputableAnalysis.ComputableReal` to transcendental elementary functions.

**Main results**

- `PaperLib.ComputableAnalysis.isComputableReal_arctan_rat`, `PaperLib.ComputableAnalysis.isComputableReal_pi`, `PaperLib.ComputableAnalysis.isComputableReal_two_pi`, `PaperLib.ComputableAnalysis.isComputableReal_pi_and_irrational`: computability of rational arctangents on `[-1/2, 1/2]`, Machin-formula computability of `π` and `2π`, and irrationality of `π`.
- `PaperLib.ComputableAnalysis.IsComputableRealSeq.sin`, `PaperLib.ComputableAnalysis.IsComputableRealSeq.cos`, `PaperLib.ComputableAnalysis.IsComputableRealSeq.tan`, `PaperLib.ComputableAnalysis.IsComputableRealDoubleSeq.sin`, `PaperLib.ComputableAnalysis.IsComputableRealDoubleSeq.cos`, `PaperLib.ComputableAnalysis.IsComputableReal.sin`, `PaperLib.ComputableAnalysis.IsComputableReal.cos`, `PaperLib.ComputableAnalysis.IsComputableReal.tan`: uniform and pointwise computability of real sine, cosine, and tangent via Maclaurin truncation and global `1`-Lipschitz bounds.
- `PaperLib.ComputableAnalysis.isComputableReal_log_two`, `PaperLib.ComputableAnalysis.IsComputableRealSeq.log`, `PaperLib.ComputableAnalysis.IsComputableReal.log`, `PaperLib.ComputableAnalysis.isComputableRealSeq_log_nat_add_two`: computability of `log 2` and uniform computability of `Real.log` on positive computable sequences via dyadic range reduction and the hyperbolic arctangent series `log ((1 + u) / (1 - u))`.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*


### Partial Realizers and Computable Weihrauch Reducibility

`PaperLib.Computability.ComputableAnalysis.WeihrauchDegree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/WeihrauchDegree/Basic.lean) · 34 public theorems · 7 definitions · 516 lines

This module develops partial-operator realizers, computable Weihrauch and strong Weihrauch reducibility on canonical `Weihrauch.Problem` (`PaperLib.Computability.Weihrauch.Problem`), pointwise reduction criteria, boldface unification with `Weihrauch.Problem.WeihrauchLe`, and the preorder and equivalence laws:

- Partial-operator realizers `Weihrauch.Problem.IsPartialRealizer` on `Weihrauch.Problem`, compatibility with `Problem.ofPFun` and `Problem.ofFun`, Axiom-of-Choice realizer existence (`Weihrauch.Problem.exists_partialRealizer`, `Weihrauch.Problem.exists_partialRealizer_dom`), and single-point overrides (`Weihrauch.Problem.IsPartialRealizer.exists_override`).
- Universe-polymorphic computable `WeihrauchReducible`, `StrongWeihrauchReducible`, `WeihrauchEquiv`, `StrongWeihrauchEquiv`, and `WeihrauchStrictLt`.
- Exact pointwise criteria (`weihrauchReducible_iff_pointwise`, `strongWeihrauchReducible_iff_pointwise`), characterizations of `Weihrauch.Problem.WeihrauchLe` via Type-2 continuous partial operators (`weihrauchLe_iff_pointwise_isType2Continuous`, `weihrauchLe_iff_exists_isType2Continuous`, `WeihrauchReducible.weihrauchLe`), and preorder/equivalence laws.

**Main declarations**

- `Weihrauch.Problem.IsPartialRealizer`, `Weihrauch.Problem.isPartialRealizer_ofPFun_iff`, `Weihrauch.Problem.isPartialRealizer_ofFun_iff`, `Weihrauch.Problem.exists_partialRealizer`, `Weihrauch.Problem.exists_partialRealizer_dom`, `Weihrauch.Problem.IsPartialRealizer.exists_override`.
- `Computability.WeihrauchReducible`, `Computability.StrongWeihrauchReducible`, `Computability.WeihrauchEquiv`, `Computability.StrongWeihrauchEquiv`, `Computability.WeihrauchStrictLt`.
- `Computability.weihrauchReducible_iff_pointwise`, `Computability.strongWeihrauchReducible_iff_pointwise`, `Computability.weihrauchLe_iff_pointwise_isType2Continuous`, `Computability.weihrauchLe_iff_exists_isType2Continuous`, `Computability.StrongWeihrauchReducible.weihrauchReducible`, `Computability.WeihrauchReducible.weihrauchLe`, `Computability.StrongWeihrauchReducible.refl`, `Computability.StrongWeihrauchReducible.trans`, `Computability.WeihrauchReducible.refl`, `Computability.WeihrauchReducible.trans`.

**Literature-linked results**

- *theorem, close match* — Partial-operator realizers for multi-valued represented problems, computable and continuous (boldface) Weihrauch and strong Weihrauch reducibility, pointwise criteria, and preorder/equivalence laws. (9 declarations; Brattka & Gherardi 2011)

**Sources**: [Brattka & Gherardi 2011](https://doi.org/10.2178/jsl/1294170993), *Weihrauch degrees, omniscience principles and weak computability*; [Brattka, Gherardi & Pauly 2021](https://doi.org/10.1007/978-3-030-59234-9_11), *Weihrauch Complexity in Computable Analysis*


### Join-Semilattice of Weihrauch Degrees and Parallelization Closure

`PaperLib.Computability.ComputableAnalysis.WeihrauchDegree.Lattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/WeihrauchDegree/Lattice.lean) · 33 public theorems · 8 definitions · 780 lines

This module builds the binary coproduct, countable parallelization, Baire reflection, join-semilattice of computable Weihrauch degrees, parallelization closure operator, and strict separation witnesses on top of `PaperLib.Computability.ComputableAnalysis.WeihrauchDegree.Basic`:

- Binary coproduct `Problem.coprod` (`strongWeihrauchReducible_coprod_left`, `strongWeihrauchReducible_coprod_right`, `coprod_weihrauchReducible_iff`) and countable parallelization `Problem.infParallel` (`strongWeihrauchReducible_parallelize`, `WeihrauchReducible.parallelize`, `StrongWeihrauchReducible.parallelize`, `parallelize_parallelize_strongWeihrauchEquiv`).
- Canonical Baire reflection `Weihrauch.Problem.toBaire`, the quotient join-semilattice `WeihrauchDegree`, `Weihrauch.Problem.degree`, `parallelizeClosure : ClosureOperator WeihrauchDegree`, and strict separation witnesses (`exists_weihrauchStrictLt_baire`, `Nontrivial WeihrauchDegree`).

**Main declarations**

- `Computability.coprod_weihrauchReducible_iff`, `Computability.strongWeihrauchReducible_parallelize`, `Computability.WeihrauchReducible.parallelize`, `Computability.StrongWeihrauchReducible.parallelize`, `Computability.parallelize_parallelize_strongWeihrauchEquiv`.
- `Weihrauch.Problem.toBaire`, `Computability.computableWeihrauchPreorder`, `Computability.WeihrauchDegree`, `Weihrauch.Problem.degree`, `Weihrauch.Problem.degree_coprod`, `Computability.parallelizeClosure`, `Computability.parallelizeClosure_degree`, `Computability.exists_weihrauchStrictLt_baire`, `Computability.instNontrivialWeihrauchDegree`.

**Literature-linked results**

- *theorem, close match* — Algebraic structure of Weihrauch degrees: Baire-space reflection, coproduct join-semilattice structure, and countable parallelization as a closure operator on Weihrauch degrees. (11 declarations; Brattka & Pauly 2018)
- *theorem, close match* — Non-collapse and strict separation in the poset of computable Weihrauch degrees. (2 declarations; Brattka & Gherardi 2011)

**Sources**: [Brattka & Pauly 2018](https://doi.org/10.23638/lmcs-14(4:4)2018), *On the algebraic structure of Weihrauch degrees*; [Brattka & Gherardi 2011](https://doi.org/10.2178/jsl/1294170993), *Weihrauch degrees, omniscience principles and weak computability*; [Brattka, Gherardi & Pauly 2021](https://doi.org/10.1007/978-3-030-59234-9_11), *Weihrauch Complexity in Computable Analysis*


### Prefix-Monotone Word Machines and Type-2 Stream Computability

`PaperLib.Computability.ComputableAnalysis.WordMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/WordMachine.lean) · 99 public theorems · 15 definitions · 1,177 lines

This module develops prefix-monotone word machines and Type-2 continuity and computability on infinite streams over discrete alphabets and Baire space $\mathbb{N}^\mathbb{N}$:

- Finite prefix extraction `prefixWord` relating finite list prefixes `<+:` to Mathlib cylinders `PiNat.cylinder` and word cylinders `PiNat.wordCylinder`.
- Prefix-monotone word machines `IsPrefixMonotone` and the induced partial stream operator `evalWordMachine`, together with domain, evaluation, word-cylinder membership, and monadic composition laws (`IsPrefixMonotone.evalWordMachine_comp`).
- Prefix-consistent coordinatewise step functions `IsPrefixConsistent` and the bounded initial segment combinator `wordMachineOfStep`, preserving primitive recursiveness and computability.
- Type-2 continuous (`IsType2Continuous`) and Type-2 computable (`IsType2Computable`) partial operators on Baire space, topological continuity on the domain subtype, cylinder modulus existence, preservation of computable streams, and nontrivial separation witnesses.
- Canonical Baire-space stream operations: binary interleaving (`pairStream`, `fstStream`, `sndStream`), countable Cantor tupling (`tupleStream`, `untupleStream`), and tag dispatch (`prependTag`, `tailStream`, `requireTag`), together with their Type-2 computability proofs.

**Main declarations**

- `Computability.prefixWord`, `Computability.getD_prefixWord`, `Computability.computable_prefixWord`: finite prefix words of streams.
- `Computability.IsPrefixMonotone`, `Computability.IsPrefixMonotone.getElem?_eq_some`, `Computability.evalWordMachine`, `Computability.IsPrefixMonotone.mem_evalWordMachine_iff_exists_getElem?`, `Computability.IsPrefixMonotone.evalWordMachine_comp`: prefix-monotone word machines and their partial stream semantics and composition law.
- `Computability.IsPrefixConsistent`, `Computability.isPrefixConsistent_getElem?_comp`, `Computability.wordMachineOfStep`, `Computability.primrec_wordMachineOfStep`, `Computability.computable_wordMachineOfStep`: word machines synthesized from prefix-consistent coordinatewise step functions.
- `Computability.IsType2Continuous`, `Computability.IsType2Computable`, `Computability.IsType2Computable.of_req_out`, `Computability.isType2Computable_precomp`, `Computability.IsType2Continuous.continuous_dom`, `Computability.IsType2Continuous.exists_cylinder_eq_of_mem`, `Computability.IsType2Computable.computable_of_mem`: Type-2 stream continuity and computability.
- `Computability.pairStream`, `Computability.fstStream`, `Computability.sndStream`, `Computability.tupleStream`, `Computability.untupleStream`, `Computability.prependTag`, `Computability.tailStream`, `Computability.requireTag`: stream pairing, tupling, and tagging.

**Literature-linked results**

- *theorem, close match* — Prefix-monotone word machines, partial stream evaluation and composition, Type-2 continuous and computable Baire-space operators, and stream pairing, Cantor tupling, and tag dispatch. (6 declarations; Weihrauch 2000)
- *theorem, close match* — Cylinder modulus characterization of Type-2 continuous Baire-space operators and strict separations among arbitrary, Type-2 continuous, and Type-2 computable stream operators. (3 declarations; Kreitz & Weihrauch 1985)

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Kreitz & Weihrauch 1985](https://doi.org/10.1016/0304-3975(85)90208-7), *Theory of representations*; [Brattka, Hertling & Weihrauch 2008](https://doi.org/10.1007/978-0-387-68546-5_18), *A Tutorial on Computable Analysis*


### The Zheng–Weihrauch Arithmetic Hierarchy of Real Numbers

`PaperLib.Computability.ComputableAnalysis.ZhengWeihrauch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableAnalysis/ZhengWeihrauch.lean) · 25 public theorems · 8 definitions · 600 lines

Second level (`Δ₂`, `Σ₂`, `Π₂`) and general `n`-fold alternating `sup`/`inf` levels (`Sigma n`, `Pi n`, `Delta n`) of the Zheng–Weihrauch arithmetic hierarchy of real numbers, building on the first-level classes in `PaperLib.Computability.ComputableAnalysis.SemiComputableReal`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ComputableAnalysis.ZhengWeihrauch.Delta2`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.Sigma2`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.Pi2`: recursively approximable real numbers (`Δ₂`, limits of computable sequences) and the second-level classes `Σ₂` and `Π₂` defined via guarded extended-real `⨆ n, ⨅ k` and `⨅ n, ⨆ k` of computable double sequences.
- `PaperLib.ComputableAnalysis.ZhengWeihrauch.altSupInf`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.altInfSup`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.Sigma`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.Pi`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.Delta`: the complete Zheng–Weihrauch hierarchy `Σₙ`, `Πₙ`, and `Δₙ = Σₙ ∩ Πₙ` for all `n : ℕ`.

**Main results**

- `PaperLib.ComputableAnalysis.ZhengWeihrauch.mem_sigma2_iff_guarded_real`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.mem_sigma2_iff_exists_rat_double`: bounded-real and rational double-sequence characterizations of `Σ₂`.
- `PaperLib.ComputableAnalysis.ZhengWeihrauch.delta2_eq_sigma2_inter_pi2`: `Δ₂ = Σ₂ ∩ Π₂`.
- `PaperLib.ComputableAnalysis.ZhengWeihrauch.sigma_one_eq_sigma1`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.pi_one_eq_pi1`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.delta_one_eq_delta1`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.sigma_two_eq_sigma2`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.pi_two_eq_pi2`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.delta_two_eq_delta2`, `PaperLib.ComputableAnalysis.ZhengWeihrauch.delta_subset_delta_succ`: consistency of the general `n`-level hierarchy with levels `1` and `2` and monotonicity `Δₙ ⊆ Δₙ₊₁`.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Zheng & Weihrauch 2001](https://doi.org/10.1002/1521-3870(200101)47:1<51::aid-malq51>3.0.co;2-w), *The Arithmetical Hierarchy of Real Numbers*


