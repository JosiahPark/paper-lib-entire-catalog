# Partrec

Area `PaperLib.Computability.Partrec` of DeepMind's PaperLib: 2 modules, 95 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KleeneRiceMyhill` | 69 | Kleene's Second Recursion Theorem, Rice–Shapiro Theorem, and Myhill's Isomorphism Theorem |
| `RogersBlumSpeedup` | 26 | Rogers's Isomorphism, Blum's Speedup, and Dekker's Hypersimple Theorem |

### Kleene's Second Recursion Theorem, Rice–Shapiro Theorem, and Myhill's Isomorphism Theorem

`PaperLib.Computability.Partrec.KleeneRiceMyhill` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Partrec/KleeneRiceMyhill.lean) · 69 public theorems · 10 definitions · 1,323 lines

This module develops four central structural theorems of classical computability theory over arbitrary acceptable unary numberings `φ : ℕ → ℕ →. ℕ` of the partial computable unary functions $\mathcal{P}^{(1)}$, proved entirely under standard Lean axioms on canonical `Mathlib` and `PaperLib` carriers:

1. **Acceptable unary numberings and Kleene's Second Recursion Theorem** (Kleene 1938): `IsAcceptableUnary φ` packages unary acceptability via `PaperLib.Computability.IsAcceptableNumbering 1`, instantiated by `stdUnary` (`Denumerable.ofNat Nat.Partrec.Code`). Using unary and binary $s$-$m$-$n$ parameterization, we construct an effective uniform fixed-point operator `fix : ℕ → ℕ` (`exists_uniform_kleene_fix`) satisfying $\varphi_{\mathrm{fix}(e)}(x) = \varphi_e(\mathrm{fix}(e)) \gg\!= (\lambda y,\, \varphi_y(x))$, yielding `kleene_secondRecursion_fixedPoint`, the parametric uniform family theorem `kleene_secondRecursion_parametric`, and the `Nat.Partrec.Code` specializations.
2. **Rice's Undecidability Theorem** (Rice 1953): For any acceptable unary numbering `φ` and extensional index set `IsExtensionalIndex φ A`, `rice_undecidable_of_nontrivial_extensional` deduces directly from `kleene_secondRecursion_fixedPoint` that every nontrivial extensional index set is undecidable, and `rice_computablePred_iff_empty_or_univ` characterizes decidable extensional index sets.
3. **The Full Rice–Shapiro Theorem** (Rice 1956, Shapiro 1956): Representing finite partial functions by association lists `finitePartFun L`, we prove monotonicity and finite compactness directly from `kleene_secondRecursion_fixedPoint` and step-bounded evaluation `Nat.Partrec.Code.evaln` (`riceShapiro_mono_and_compact`), establish the full bidirectional characterization `riceShapiro_ceIndexSet_finiteCompact_iff`, deduce the finite-domain formulation and classical non-c.e./c.e. index-set corollaries, and bridge to `Nat.Partrec.Code.indexSet`.
4. **Myhill's Creative / One-One Complete Isomorphism Theorem** (Myhill 1955): Using parametric Kleene recursion and program padding `Nat.Partrec.Code.pad`, we prove directly that every creative set `C : Set ℕ` is one-one complete (`isOneOneComplete_of_isCreative`), prove that the diagonal halting index set `haltingIndexSet φ` is creative and one-one complete, and combine this with the effective Cantor–Bernstein back-and-forth permutation `Equiv.myhillNat` to establish the four-way equivalence `myhill_creative_oneOneComplete_isomorphism` and computable isomorphism of any two creative or one-one complete subsets of `ℕ`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsAcceptableUnary`, `isAcceptableUnary_def`, `isAcceptableUnary_iff`, `IsAcceptableUnary.partrec`, `IsAcceptableUnary.exists_index`, `IsAcceptableUnary.partrec₂`, `exists_translation_of_isAcceptableUnary`, `stdUnary`, `stdUnary_apply`, `stdUnary_def`, `stdUnary_encode`, `isAcceptableUnary_stdUnary`, `not_isAcceptableUnary_const_zero`, `exists_unary_smn`, `exists_binary_smn`, `exists_uniform_kleene_fix`, `uniform_kleene_fix_eq_of_mem`, `kleene_secondRecursion_fixedPoint`, `kleene_secondRecursion_parametric`, `code_kleene_secondRecursion_fixedPoint`, `code_kleene_secondRecursion_parametric`, `IsExtensionalIndex`, `isExtensionalIndex_iff`, `isExtensionalIndex_def`, `IsExtensionalIndex.mem_iff`, `IsExtensionalIndex.compl`, `isExtensionalIndex_empty`, `isExtensionalIndex_univ`, `isExtensionalIndex_stdUnary_iff`, `isExtensionalIndex_stdUnary_indexSet`, `rice_undecidable_of_nontrivial_extensional`, `rice_computablePred_iff_empty_or_univ`, `exists_nontrivial_isExtensionalIndex`, `exists_not_isExtensionalIndex`, `finitePartFun`, `finitePartFun_apply`, `finitePartFun_def`, `finitePartFun_nil`, `mem_finitePartFun_iff`, `dom_finitePartFun_iff` …

**Literature-linked results**

- *theorem, exact match* — s-m-n parameterization and Kleene Second Recursion Theorem in uniform fixed-point and parametric forms. (7 declarations; Kleene 1938)
- *theorem, exact match* — Rice Theorem: every nontrivial extensional index set in an acceptable numbering is undecidable. (2 declarations; Rice 1953)
- *theorem, exact match* — Rice-Shapiro Theorem characterizing computably enumerable extensional index sets via upward monotonicity and finite compactness, and non-c.e. index sets. (6 declarations; Odifreddi 1989)
- *theorem, exact match* — Creativity and 1-completeness of the halting index set and Myhill Isomorphism Theorem equating creative sets, 1-complete c.e. sets, and computable-permutation equivalence. (6 declarations; Myhill 1955)

**Sources**: [Kleene 1938](https://doi.org/10.2307/2267778), *On notation for ordinal numbers*; [Rice 1953](https://doi.org/10.1090/s0002-9947-1953-0053041-6), *Classes of Recursively Enumerable Sets and Their Decision Problems*; [Myhill 1955](https://doi.org/10.1002/malq.19550010205), *Creative sets*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*


### Rogers's Isomorphism, Blum's Speedup, and Dekker's Hypersimple Theorem

`PaperLib.Computability.Partrec.RogersBlumSpeedup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Partrec/RogersBlumSpeedup.lean) · 26 public theorems · 10 definitions · 1,337 lines

This module proves four classical pillars of computability theory and abstract complexity theory under standard Lean axioms:

1. **Padding Lemma and Rogers's Isomorphism Theorem** (`PaperLib.Computability.Partrec.rogersTheorem_acceptableNumberings_compIso`): every acceptable numbering admits an effective padding function avoiding any finite list of indices, whence any two acceptable numberings of the same arity are computably isomorphic via Myhill's back-and-forth construction.
2. **Blum Complexity Measures on Arbitrary Numberings** (`PaperLib.Computability.Partrec.IsBlumComplexityMeasure`): the abstract Blum axioms on a general unary numbering `φ : ℕ → ℕ →. ℕ`, transport along computable translations and permutations, equivalence with `Computability.IsBlumMeasure` on `Nat.Partrec.Code`, positive witness via `stepBlumMeasure`, and independent negative sharpness witnesses for each axiom.
3. **Blum Compression, Borodin Gap, and Blum Speedup** (`PaperLib.Computability.Partrec.blumCompression_borodinGap_speedup`): self-contained proof of Blum's Speedup Theorem via Kleene's Recursion Theorem and finite-patching diagonalization (both on `Code` and transported to arbitrary acceptable unary numberings), together with Borodin's Gap Theorem and Blum's Compression Theorem via McCreight–Meyer honesty.
4. **Dekker's Hypersimple Theorem** (`PaperLib.Computability.Partrec.dekker_hypersimple_inEveryNonzeroCEDegree`): every nonzero computably enumerable Turing degree contains a hypersimple set.

**Public declarations** (extracted from source; the module docstring lists none)

`padding_lemma_avoidList`, `exists_injective_computable_translation`, `rogersTheorem_acceptableNumberings_compIso`, `rogersTheorem_unary_acceptableNumberings_compIso`, `isAcceptableNumbering_unaryCodeNumbering`, `isAcceptableNumbering_comp_equiv`, `IsBlumComplexityMeasure`, `isBlumComplexityMeasure_def`, `isBlumComplexityMeasure_iff`, `IsBlumComplexityMeasure.dom_iff`, `IsBlumComplexityMeasure.computablePred_mem`, `IsBlumComplexityMeasure.comp_computable`, `IsBlumComplexityMeasure.comp_equiv`, `isBlumMeasure_iff_isBlumComplexityMeasure`, `isBlumComplexityMeasure_codeNumbering_iff`, `isBlumComplexityMeasure_stepBlumMeasure`, `not_isBlumComplexityMeasure_const_zero`, `not_isBlumComplexityMeasure_halting_assert`, `blum_speedup`, `blum_speedup_of_isBlumComplexityMeasure`, `blum_compression`, `borodin_gap`, `blumCompression_borodinGap_speedup`, `dekker_exists_hypersimple_turingEquivalent`, `dekker_hypersimple_inEveryNonzeroCEDegree`, `dekker_hypersimple_not_computablePred_inEveryNonzeroCEDegree`, `exists_hypersimple_ofSet_eq_halting`

**Literature-linked results**

- *theorem, exact match* — Padding Lemma, existence of injective computable translations, and Rogers Isomorphism Theorem for acceptable numberings. (4 declarations; Rogers 1958)
- *theorem, exact match* — Step-count Blum measure witness, Blum Speedup Theorem, Blum Compression Theorem, and Borodin Gap Theorem. (6 declarations; Odifreddi 1989)
- *theorem, exact match* — Dekker Theorem: every nonzero computably enumerable Turing degree contains a hypersimple (hence noncomputable) set. (4 declarations; Dekker 1954)

**Sources**: [Rogers 1958](https://doi.org/10.2307/2964292), *Gödel numberings of partial recursive functions*; [Dekker 1954](https://doi.org/10.1090/s0002-9939-1954-0063995-6), *A Theorem on Hypersimple Sets*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Odifreddi 1999](https://doi.org/10.1016/s0049-237x(99)x8037-2), *Classical Recursion Theory, Volume II*


