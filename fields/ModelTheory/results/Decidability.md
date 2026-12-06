# Decidability

Area `PaperLib.ModelTheory.Decidability` of DeepMind's PaperLib: 18 modules, 528 public theorems, 361 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EffectiveProof` | 7 | Effective Proof Verification, Enumerability of Consequences, and Post's Theorem |
| `EffectiveSyntax` | 116 | Effective First-Order Syntax and Theory Decidability |
| `ExistentialTheory` | 31 | Existential Theories and Existential Decidability |
| `FiniteModelDecidability` | 9 | Decidability of Complete Theories of Finite Structures and Obstructions to Undecidability |
| `FiniteValidity` | 17 | Finite Validity and Initial-Segment Arithmetic |
| `FormulaCoding` | 21 | Open-Formula Gödel Coding and Formula Decoding over Computable Languages |
| `HensonCriterion` | 12 | Henson's Undecidability Criterion for Rings of Algebraic Integers |
| `InterpretationTransfer` | 12 | Interpretation Transfer of Decidability and Undecidability |
| `Janiczak` | 72 | Janiczak's Theory, Canonical Models, and Configurations |
| `JaniczakDecidability` | 29 | Decidability, Oracle Reductions, and Essential Undecidability for Janiczak's Theory |
| `JaniczakElimination` | 39 | Constructive Quantifier Elimination for Janiczak's Theory |
| `PDivisibility` | 14 | `p`-Divisibility Arithmetic and the Language `{0, 1, +, ∣_p}` |
| `PDivisibilityCoding` | 3 | Existential Coding Transfer from `p`-Divisibility Arithmetic |
| `PositiveExistential` | 10 | Positive-Existential First-Order Theories and Effective Syntax |
| `ProofSystem` | 26 | Hilbert-Style First-Order Proof System and Gödel's Completeness Theorem |
| `RosserGuard` | 23 | Rosser-Guarded Representability in Strict Robinson Arithmetic $\mathsf{Q}_<$ |
| `StrictArithmetic` | 85 | Strict Presburger Arithmetic and Strict Robinson Arithmetic $\mathsf{Q}_<$ |
| `Trakhtenbrot` | 2 | Trakhtenbrot's Theorem on Finite First-Order Validity |

### Effective Proof Verification, Enumerability of Consequences, and Post's Theorem

`PaperLib.ModelTheory.Decidability.EffectiveProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/EffectiveProof.lean) · 7 public theorems · 10 definitions · 1,316 lines

Computable syntax transformations (`liftAt`, `substIdx`) on Gödel codes, a computable proof checker for the Hilbert-style first-order calculus `Theory.Provable`, computable enumerability of semantic consequences of RE theories (`Theory.isRE_consequenceCodes_of_isRE`), Post's theorem (`Theory.isDecidable_of_isComplete_of_isRE`), general `Theory.IsRE` closure lemmas, and computable reductions along language homomorphisms (`Theory.isDecidable_of_lhom`).

**Main declarations**

- `FirstOrder.Language.Theory.isRE_consequenceCodes_of_isRE`: semantic consequences of any RE theory over a computable language form a computably enumerable set of Gödel codes.
- `FirstOrder.Language.Theory.isDecidable_of_isComplete_of_isRE`: **Post's Theorem** — every complete, recursively enumerable first-order theory is decidable.
- `FirstOrder.Language.Theory.IsRE.of_finite`, `FirstOrder.Language.Theory.IsRE.union`, `FirstOrder.Language.Theory.IsRE.of_computable_range`: closure properties of RE theories.
- `FirstOrder.Language.Theory.isComplete_congr`, `FirstOrder.Language.Theory.isDecidable_of_lhom`: semantic invariance of completeness and decidability transfer along computable language homomorphisms.

**Literature-linked results**

- *theorem, exact match* — Computable enumerability of semantic consequences of recursively enumerable first-order theories and Post's theorem that every complete recursively enumerable theory is decidable. (2 declarations; Post 1944; Tarski, Mostowski & Robinson 1953; Enderton 2001; Soare 1987)
- *theorem, close match* — Closure properties of recursively enumerable theories, semantic invariance of completeness, and backward transfer of decidability along primitive-recursively coded language homomorphisms. (5 declarations; Enderton 2001; Tarski, Mostowski & Robinson 1953; Marker 2002)

**Sources**: [Post 1944](https://doi.org/10.1090/s0002-9904-1944-08111-1), *Recursively enumerable sets of positive integers and their decision problems*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


### Effective First-Order Syntax and Theory Decidability

`PaperLib.ModelTheory.Decidability.EffectiveSyntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/EffectiveSyntax.lean) · 116 public theorems · 41 definitions · 1,489 lines

Effective Gödel coding of first-order syntax over computable languages `ComputableLanguage`, computability of syntactic validity (`isTermCode`, `isBoundedFormulaCode`, `isSentenceCode`), decidability / RE / essential and hereditary undecidability for first-order theories (including finite-extension decidability, many-one computable reduction invariance, and the Tarski and Ershov–Lavrov finite-subtheory criteria), standard `ComputableLanguage` instances, and non-vacuity witnesses.

**Main declarations**

- `ComputableLanguage`, `funcRange`, `relRange`; code constructors `varCode`..`exCode` with `Primrec` witnesses and strict subcode descent inequalities.
- `encodeTerm`, `encodeBoundedFormula`, `encodeFormula`, `encodeSentence`, `theoryCodes`, `isTermCode`, `isBoundedFormulaCode`, `isSentenceCode` with `ComputablePred` witnesses.
- `Theory.IsDeductivelyClosed`, `Theory.consequenceCodes`, `Theory.IsDecidable`, `Theory.IsRE`, `Theory.IsUndecidable`, `Theory.IsEssentiallyUndecidable`, `Theory.IsHereditarilyUndecidable`, `Theory.IsDecidable.union_finite`, `Theory.isDecidable_of_computable_reduction`, `Theory.isHereditarilyUndecidable_of_finite_essentiallyUndecidable`, `Theory.isHereditarilyUndecidable_of_finite_axiomatization`.
- `ComputableLanguage` instances for `empty`, `order`, `ring`, `semiring`, `group`, `sum`, `arithmetic`, `constantsOn`, `withConstants`, and `ComputableLanguage.ofFinite`.
- Witnesses: `isDecidable_singleton_bot`, `isDecidable_completeTheory_punit`, `exists_isSatisfiable_isUndecidable`, `not_isDeductivelyClosed_empty`.

**Literature-linked results**

- *theorem, close match* — Injectivity of Gödel encodings and computability of syntactic validity for first-order terms, bounded formulas, and sentences. (7 declarations; Gödel 1931; Enderton 2001)
- *theorem, exact match* — Finite-extension preservation of decidability, many-one computable reduction transfer, and the Tarski–Mostowski–Robinson / Ershov–Lavrov finite-subtheory criteria for hereditary undecidability. (6 declarations; Tarski, Mostowski & Robinson 1953; Ershov, Lavrov, Taĭmanov & Taĭtslin 1965)

**Sources**: [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Ershov, Lavrov, Taĭmanov & Taĭtslin 1965](https://doi.org/10.1070/rm1965v020n04abeh001188), *Elementary theories*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*


### Existential Theories and Existential Decidability

`PaperLib.ModelTheory.Decidability.ExistentialTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/ExistentialTheory.lean) · 31 public theorems · 16 definitions · 824 lines

This module defines the existential theory `L.existentialTheory M` of an `L`-structure `M`—the set of existential sentences (`BoundedFormula.IsExistential`) satisfied by `M`—together with effective decidability and undecidability predicates (`IsExistentiallyDecidable`, `IsExistentiallyUndecidable`) over computable languages `ComputableLanguage L`.

**Main declarations**

- `FirstOrder.Language.existentialTheory`, `FirstOrder.Language.mem_existentialTheory_iff`, `FirstOrder.Language.existentialTheory_subset_completeTheory`, `FirstOrder.Language.models_existentialTheory`.
- `FirstOrder.Language.Embedding.existentialTheory_subset`, `FirstOrder.Language.Equiv.existentialTheory_eq`, `FirstOrder.Language.ElementarilyEquivalent.existentialTheory_eq`.
- `FirstOrder.Language.IsExistentiallyDecidable`, `FirstOrder.Language.IsExistentiallyUndecidable`, and invariance under `≃[L]` and `≡[L]`.
- `FirstOrder.Language.isQFBoundedFormulaCode`, `FirstOrder.Language.isExistentialBoundedFormulaCode`, `FirstOrder.Language.isExistentialSentenceCode`, and their `ComputablePred` witnesses.
- `FirstOrder.Language.Theory.IsDecidable.isExistentiallyDecidable`, `FirstOrder.Language.IsExistentiallyUndecidable.isUndecidable_completeTheory`.
- `FirstOrder.Language.IsExistentiallyDecidable.of_computable_reduction`, `FirstOrder.Language.IsExistentiallyUndecidable.of_computable_reduction`.
- `FirstOrder.Language.isExistentiallyDecidable_subsingleton`, `FirstOrder.Language.isExistentiallyDecidable_punit`, `FirstOrder.Language.exists_nontrivial_isExistentiallyUndecidable`.
- `def:ext_existential_theory`, `prop:ext_preservation`, `def:ext_existential_decidable`, `thm:ext_syntactic_codes_computable`, `thm:ext_complete_to_existential`, `thm:ext_computable_reduction`, `prop:ext_subsingleton_decidable` (cf. Hodges, *Model Theory*, Cambridge University Press, 1993, §2.4; Marker, *Model Theory: An Introduction*, Springer, 2002, §2.1).

**Literature-linked results**

- *theorem, close match* — Upward preservation of existential sentences along embeddings, invariance under isomorphism and elementary equivalence, computability of existential sentence codes, and reduction transfer between complete and existential decidability. (9 declarations; Hodges 1993; Marker 2002; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; Shlapentokh 2007, *Hilbert's Tenth Problem: Diophantine Classes and Extensions to Global Fields*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Decidability of Complete Theories of Finite Structures and Obstructions to Undecidability

`PaperLib.ModelTheory.Decidability.FiniteModelDecidability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/FiniteModelDecidability.lean) · 9 public theorems · 17 definitions · 903 lines

This module proves that the complete theory `L.completeTheory M` of any finite nonempty structure `M` over a finite computable first-order language `L` is decidable (by constructing a finite characteristic diagram sentence `finDiagSentence L M` characterizing `M` up to `L`-isomorphism and applying Post's theorem), and derives four finite-model obstructions:

1. No theory admitting a finite nonempty model can piecewise-interpret `theoryR` (`Theory.not_piecewiseInterprets_theoryR_of_finite_model`), nor interpret `theoryR` one-dimensionally (`Theory.not_interprets_of_finite_model`).
2. No finitely axiomatizable essentially undecidable theory over any computable language (even an infinite one) can admit a finite nonempty model (`Theory.not_isEssentiallyUndecidable_of_finite_model`), proved by collapsing unused symbols outside a finite subsignature into a finite computable language `LPlus`.
3. No theory admitting a finite nonempty model can piecewise-interpret an essentially undecidable theory over a finite computable language (`Theory.not_piecewiseInterprets_of_finite_model`).
4. Concrete nontrivial positive and negative witnesses on `Bool` equipped with `Language.orderStructure Bool`.

**Main declarations**

- `FirstOrder.Language.Theory.isDecidable_completeTheory_of_finite`: every finite nonempty structure over a finite computable language has a decidable complete theory.
- `FirstOrder.Language.Theory.not_piecewiseInterprets_theoryR_of_finite_model`, `FirstOrder.Language.Theory.not_interprets_of_finite_model`: no theory with a finite nonempty model can piecewise-interpret or interpret `theoryR`.
- `FirstOrder.Language.Theory.not_isEssentiallyUndecidable_of_finite_model`: no finitely axiomatizable essentially undecidable theory over a computable language admits a finite nonempty model.
- `FirstOrder.Language.Theory.not_piecewiseInterprets_of_finite_model`: no theory with a finite nonempty model can piecewise-interpret an essentially undecidable theory over a finite computable language.
- `FirstOrder.Language.Theory.isDecidable_completeTheory_bool_order`, `FirstOrder.Language.Theory.not_isEssentiallyUndecidable_completeTheory_bool_order`, `FirstOrder.Language.Theory.not_interprets_completeTheory_bool_order_theoryR`, `FirstOrder.Language.Theory.not_piecewiseInterprets_completeTheory_bool_order_theoryR`: concrete nontrivial witnesses on `Bool` with `Language.orderStructure Bool`.

**Literature-linked results**

- *theorem, exact match* — Decidability of the complete first-order theory of any finite nonempty structure over a finite computable signature. (2 declarations; Tarski, Mostowski & Robinson 1953; Enderton 2001; Hodges 1997)
- *theorem, exact match* — Finite-model obstructions to essential undecidability and to interpretability or piecewise interpretability of Robinson's R and essentially undecidable theories. (4 declarations; Tarski, Mostowski & Robinson 1953; Putnam 1957; Ershov, Lavrov, Taĭmanov & Taĭtslin 1965)

**Sources**: [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; Hodges 1997, *A Shorter Model Theory*; [Putnam 1957](https://doi.org/10.2307/2964057), *Decidability and essential undecidability*; [Ershov, Lavrov, Taĭmanov & Taĭtslin 1965](https://doi.org/10.1070/rm1965v020n04abeh001188), *Elementary theories*


### Finite Validity and Initial-Segment Arithmetic

`PaperLib.ModelTheory.Decidability.FiniteValidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/FiniteValidity.lean) · 17 public theorems · 20 definitions · 685 lines

Universe-invariant finite first-order validity (`FinitelyValid`), its Gödel-coded predicate (`finitelyValidCodes`) over computable languages, the finite purely relational arithmetic signature (`ArithRel`, `arithRelLang`) with standard finite initial-segment structures (`finArithStructure`), and the first-order initial-segment arithmetic axiom sentence (`segAxiomsSent`) with its model classification (`exists_equiv_fin_of_models_segAxiomsSent`) and finite satisfiability (`finArithStructure_models_segAxiomsSent`).

**Main declarations**

- `FinitelyValid`, `finitelyValid_def`, `finitelyValid_iff`, `FinitelyValid.realize`, `finitelyValid_iff_forall_universe`: finite validity of first-order sentences across all nonempty finite structures and its invariance under universe lifting.
- `finitelyValidCodes`, `finitelyValidCodes_def`, `finitelyValidCodes_iff`, `finitelyValidCodes_encodeSentence_iff`: predicate of Gödel codes of finitely valid sentences over a computable language.
- `finitelyValid_top`, `not_finitelyValid_bot`: basic logical boundary properties of finite validity.
- `ArithRel`, `arithRelLang`, `arithRelLang_def`, `instComputableLanguageArithRelLang`, `finArithStructure`, `finArithStructure_def`: purely relational arithmetic signature and its canonical finite initial-segment models on `Fin n`.
- `segAxiomsSent`, `segAxiomsSent_def`, `exists_equiv_fin_of_models_segAxiomsSent`, `finArithStructure_models_segAxiomsSent`: finite axiomatization of initial segments of natural-number arithmetic, canonical isomorphism of every finite nonempty model with `Fin (Nat.card M)`, and satisfaction on `Fin (B + 1)`.
- `fin_two_models_segAxiomsSent`, `exists_finitelyValid_arithRelLang`, `exists_not_finitelyValid_arithRelLang`: concrete finite model and separation witnesses.

**Literature-linked results**

- *theorem, close match* — Universe invariance of finite validity and categorical characterization of finite nonempty models of initial-segment relational arithmetic as standard initial segments Fin n. (3 declarations; Ebbinghaus & Flum 1995; Libkin 2004)

**Sources**: [Trakhtenbrot 1963](https://doi.org/10.1090/trans2/023/01), *Impossibility of an algorithm for the decision problem in finite classes*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*


### Open-Formula Gödel Coding and Formula Decoding over Computable Languages

`PaperLib.ModelTheory.Decidability.FormulaCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/FormulaCoding.lean) · 21 public theorems · 8 definitions · 664 lines

Flags: 1 formalization caveat

Extends the sentence-level Gödel coding in `PaperLib.ModelTheory.Decidability.EffectiveSyntax` to open terms and formulas with `n` free variables (`L.Term (Fin n ⊕ Fin k)`, `L.BoundedFormula (Fin n) k`, and `L.Formula (Fin n)`), proves computable syntactic validity for open formulas over any computable language `L`, and defines an effective total inverse decoder `ComputableLanguage.decodeFormula : ℕ → Σ n : ℕ, L.Formula (Fin n)`.

**Main declarations**

- `FirstOrder.Language.isFreeTermCode`, `FirstOrder.Language.isFreeBoundedFormulaCode`, `FirstOrder.Language.isFormulaCode`: syntactic validity predicates with explicit `n` free variables and their `ComputablePred` witnesses (`computablePred_isFreeTermCode`, `computablePred_isFreeBoundedFormulaCode`, `computablePred_isFormulaCode`).
- `FirstOrder.Language.ComputableLanguage.decodeFormula`: total surjection `ℕ → Σ n : ℕ, L.Formula (Fin n)` inverting `(n, encodeFormula φ) ↦ φ` on valid formula codes (`decodeFormula_fst`, `encodeFormula_bot`, `encodeFormula_decodeFormula_of_isFormulaCode`, `decodeFormula_of_not_isFormulaCode`, `encodeFormula_decodeFormula_eq`, `computable_encodeFormula_decodeFormula`, `decodeFormula_pair_encodeFormula`, `decodeFormula_surjective`).
- Separation witnesses: `FirstOrder.Language.isFormulaCode_encodeFormula_bot`, `FirstOrder.Language.isFreeTermCode_inl_varCode`, `FirstOrder.Language.not_isFreeTermCode_var_zero`, `FirstOrder.Language.not_isFormulaCode_invalid_tag`.

**Literature-linked results**

- *theorem, close match* — Computability of open-formula syntactic validity and left-inverse / surjectivity properties of total formula decoding over computable signatures. (7 declarations; Gödel 1931; Enderton 2001)

**Sources**: [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


### Henson's Undecidability Criterion for Rings of Algebraic Integers

`PaperLib.ModelTheory.Decidability.HensonCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/HensonCriterion.lean) · 12 public theorems · 42 definitions · 1,476 lines

Formalization of **Henson's Criterion** under standard Lean axioms: if an integral domain `R` of characteristic zero integral over `ℤ` admits a uniformly definable family of arbitrarily large finite subsets in `FirstOrder.Language.ring`, then `FirstOrder.Language.ring.completeTheory R` is undecidable.

**Main declarations**

- `FirstOrder.Ring.HasArbitrarilyLargeFiniteDefinableFamily` (`_def`, `_iff`, `of_formula`, `infinite`, `not_hasArbitrarilyLargeFiniteDefinableFamily_of_finite`).
- `FirstOrder.Ring.exists_not_isCoprime_iff_mem`, `FirstOrder.Ring.exists_not_isCoprime_pair_iff`, `FirstOrder.Ring.exists_not_isCoprime_triple_iff`: uniform coding of subsets, binary relations, and ternary relations on finite subsets of integral domains of algebraic integers.
- `FirstOrder.Ring.isUndecidable_completeTheory_of_hasArbitrarilyLargeFiniteDefinableFamily`: **Henson's Criterion** via Rosser's inseparable c.e. sets, DPRM, and initial-segment arithmetic.
- Witnesses: `FirstOrder.Ring.hasArbitrarilyLargeFiniteDefinableFamily_int`, `FirstOrder.Ring.isUndecidable_completeTheory_int`, `FirstOrder.Ring.not_hasArbitrarilyLargeFiniteDefinableFamily_zmod_two`.

**Literature-linked results**

- *theorem, close match* — Chinese-remainder coprimality coding of subsets and relations on finite sets of algebraic integers and the Robinson–Henson criterion for undecidability of the complete ring theory of integral domains integral over ℤ. (6 declarations; Robinson 1962; Robinson 1959; Shlapentokh 2007; Rosser 1936)

**Sources**: [Robinson 1962](https://zbmath.org/?q=an:0117.01204), *On the decision problem for algebraic rings*; [Robinson 1959](https://doi.org/10.1090/s0002-9939-1959-0112842-7), *The Undecidability of Algebraic Rings and Fields*; Shlapentokh 2007, *Hilbert's Tenth Problem: Diophantine Classes and Extensions to Global Fields*; [Rosser 1936](https://doi.org/10.2307/2269028), *Extensions of some theorems of Gödel and Church*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Interpretation Transfer of Decidability and Undecidability

`PaperLib.ModelTheory.Decidability.InterpretationTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/InterpretationTransfer.lean) · 12 public theorems · 8 definitions · 1,230 lines

This module proves that first-order sentence translation `SyntacticInterpretation.translateSentence` along a syntactic interpretation `I : L.SyntacticInterpretation L'` is computable on Gödel codes whenever the function-graph and relation-translation maps of `I` are computable on symbol codes (and unconditionally whenever `L'` has finitely many function and relation symbols). Consequently, interpretability (`SyntacticInterpretation.Interprets`) transfers decidability backward and undecidability forward between complete theories of structures (and more generally between theories related by faithful sentence translation).

**Main declarations**

- `FirstOrder.Language.SyntacticInterpretation.computable_encodeSentence_translateSentence`, `SyntacticInterpretation.computable_encodeSentence_translateSentence_of_finite`: computability of sentence translation `σ ↦ encodeSentence (I.translateSentence σ)`.
- `FirstOrder.Language.Theory.isDecidable_of_syntacticInterpretation`, `FirstOrder.Language.Theory.isUndecidable_of_syntacticInterpretation`, `FirstOrder.Language.Theory.isDecidable_completeTheory_of_interprets`, `FirstOrder.Language.Theory.isUndecidable_completeTheory_of_interprets`, `FirstOrder.Language.Theory.isDecidable_completeTheory_of_interprets_of_finite`, `FirstOrder.Language.Theory.isUndecidable_completeTheory_of_interprets_of_finite`: backward decidability transfer and forward undecidability transfer along syntactic interpretations.
- `FirstOrder.Language.Theory.isUndecidable_completeTheory_arithmetic_nat`, `FirstOrder.Language.Theory.isUndecidable_completeTheory_semiring_nat`, `FirstOrder.Language.Theory.not_interprets_arithmetic_nat_of_isDecidable`, `FirstOrder.Language.Theory.exists_nontrivial_not_interprets_of_decidable`: undecidability of `Language.arithmetic.completeTheory ℕ` and `Language.semiring.completeTheory ℕ`, universal non-interpretability of arithmetic in decidable structures, and a negative sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Computability of syntactic sentence translation along first-order interpretations, backward decidability and forward undecidability transfer, and undecidability of true ordered and semiring arithmetic. (11 declarations; Tarski, Mostowski & Robinson 1953; Hodges 1993; Enderton 2001; Ershov, Lavrov, Taĭmanov & Taĭtslin 1965)

**Sources**: [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Ershov, Lavrov, Taĭmanov & Taĭtslin 1965](https://doi.org/10.1070/rm1965v020n04abeh001188), *Elementary theories*


### Janiczak's Theory, Canonical Models, and Configurations

`PaperLib.ModelTheory.Decidability.Janiczak` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/Janiczak.lean) · 72 public theorems · 46 definitions · 1,493 lines

Flags: 2 formalization caveats

This module defines Janiczak's first-order theory `theoryJ` of an equivalence relation with at most one equivalence class of each finite size `n + 1` and at least `n` equivalence classes of size at least `n`, together with its extended quantifier-elimination language `langEquivExt` and expansion `theoryJExt`, effective enumerability of `theoryJ`, canonical countable models `JaniczakCarrier S` establishing mutual independence of the class-size sentences `sentA n` and satisfiability of disjoint Boolean extensions `janiczExt B C`, and finite base-`n` configurations `JaniczakConfig n k` with their restriction and canonical construction API.

**Main declarations**

- **Languages and theory**: `EquivRelSym`, `langEquiv`, `instComputableLanguageEquiv`, `equivAtom` (scoped `≈'`), `EquivExtRelSym`, `langEquivExt`, `langEquivToExt`, `structureExtOfStructure`, `classGeAt`, `classEqAt`, `formulaB`, `sentA`, `conjBits`, `hasClassGe`, `hasClassExact`, `j1Refl`, `j1Symm`, `j1Trans`, `j2Axiom`, `j3Axiom`, `theoryJ`, `theoryJExt`, `theoryJExt_reduct_spec`, `primrec_encodeSentence_sentA`, `theoryJ_isRE`, `janiczExt`, `model_janiczExt_iff`.
- **Countable canonical models & independence**: `JaniczakCarrier`, `janiczakCarrier_models_theoryJ`, `janiczakCarrier_realize_sentA_iff`, `janiczakCarrier_models_janiczExt`, `isSatisfiable_janiczExt`, `isSatisfiable_theoryJ_insert_conjBits`, `sentA_independent`, `janiczExt_models_conjBits_iff`.
- **Configurations**: `RawCfg`, `JaniczakConfig`, `JaniczakConfig.ext`, `JaniczakConfig.ofRelations`, `JaniczakConfig.allConfigs`, `JaniczakConfig.restrict`, `JaniczakConfig.classCount_le`, `JaniczakConfig.janiczakConfig_two_exact_one`.

**Literature-linked results**

- *theorem, exact match* — Recursive enumerability of Janiczak's theory and mutual independence of the finite class-size invariant sentences via canonical countable models. (6 declarations; Janiczak 1953; Ershov, Lavrov, Taĭmanov & Taĭtslin 1965)

**Sources**: [Janiczak 1953](https://doi.org/10.4064/fm-40-1-131-139), *Undecidability of some simple formalized theories*; [Ershov, Lavrov, Taĭmanov & Taĭtslin 1965](https://doi.org/10.1070/rm1965v020n04abeh001188), *Elementary theories*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*


### Decidability, Oracle Reductions, and Essential Undecidability for Janiczak's Theory

`PaperLib.ModelTheory.Decidability.JaniczakDecidability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/JaniczakDecidability.lean) · 29 public theorems · 14 definitions · 928 lines

Flags: 3 formalization caveats

This module completes the effective metamathematics of Janiczak's theory `theoryJ` and its disjoint Boolean extensions `janiczExt B C` (`PaperLib.ModelTheory.Decidability.Janiczak`, `PaperLib.ModelTheory.Decidability.JaniczakElimination`):

1. Primitive recursive Gödel coding of `JaniczakBoolExpr` (`encodeBoolExpr`, `isBoolExprCode`, `decodeBoolExpr`, `instPrimcodableJaniczakBoolExpr`) together with primitive recursive sentence translation `toSentenceCode`, atom upper bound `boundCode`, and bit-mask evaluator `evalMaskCode`.
2. An effective quantifier-elimination compiler `janiczCompile` (and `janiczCompileCode`) sending every `langEquiv`-sentence code to an equivalent `JaniczakBoolExpr` modulo `theoryJ`, proved computable via bounded search over `theoryJ.consequenceCodes`.
3. Decidability of `theoryJ` and all finite extensions `insert (conjBits n j) theoryJ`, relative decidability (Turing reducibility) of `(janiczExt B C).consequenceCodes` to any oracle computing `B` and `C`, recursive enumerability of `janiczExt B C` for RE `B, C`, and essential undecidability of `janiczExt B C` for computably inseparable `B, C`, yielding an explicit recursively enumerable, essentially undecidable theory of a single equivalence relation.

**Main declarations**

- **Boolean expression coding**: `FirstOrder.Language.encodeBoolExpr`, `FirstOrder.Language.encodeBoolExpr_injective`, `FirstOrder.Language.isBoolExprCode`, `FirstOrder.Language.decodeBoolExpr`, `FirstOrder.Language.instPrimcodableJaniczakBoolExpr`, `FirstOrder.Language.toSentenceCode`, `FirstOrder.Language.primrec_toSentenceCode`, `FirstOrder.Language.primrec_encodeSentence_toSentence`, `FirstOrder.Language.primrec_bound_janiczakBoolExpr`, `FirstOrder.Language.primrec₂_eval_testBit`.
- **Effective quantifier-elimination compiler**: `FirstOrder.Language.janiczCompile`, `FirstOrder.Language.janiczCompileCode`, `FirstOrder.Language.janiczCompile_spec`, `FirstOrder.Language.janiczCompile_encodeSentence`, `FirstOrder.Language.janiczCompile_none_iff`, `FirstOrder.Language.computable_janiczCompile`, `FirstOrder.Language.computable_janiczCompileCode`.
- **Decidability, Turing reductions, and essential undecidability**: `FirstOrder.Language.isDecidable_theoryJ_insert_conjBits`, `FirstOrder.Language.isDecidable_theoryJ`, `FirstOrder.Language.computableIn_consequenceCodes_janiczExt`, `FirstOrder.Language.turingReducible_consequenceCodes_janiczExt`, `FirstOrder.Language.isRE_janiczExt`, `FirstOrder.Language.isEssentiallyUndecidable_janiczExt_of_computablyInseparable`, `FirstOrder.Language.exists_isRE_isEssentiallyUndecidable_janiczExt`.

**Literature-linked results**

- *theorem, exact match* — Decidability of Janiczak's theory and its finite extensions, Turing reducibility of disjoint Boolean extensions to separating oracles, and existence of a recursively enumerable essentially undecidable theory of a single equivalence relation via computably inseparable sets. (8 declarations; Janiczak 1953; Rosser 1936; Putnam 1957; Soare 1987)

**Sources**: [Janiczak 1953](https://doi.org/10.4064/fm-40-1-131-139), *Undecidability of some simple formalized theories*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Rosser 1936](https://doi.org/10.2307/2269028), *Extensions of some theorems of Gödel and Church*; [Putnam 1957](https://doi.org/10.2307/2964057), *Decidability and essential undecidability*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*


### Constructive Quantifier Elimination for Janiczak's Theory

`PaperLib.ModelTheory.Decidability.JaniczakElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/JaniczakElimination.lean) · 39 public theorems · 16 definitions · 1,438 lines

This module develops constructive quantifier elimination for Janiczak's theory `theoryJ` of an equivalence relation (`PaperLib.ModelTheory.Decidability.Janiczak`): configuration formulas `JaniczakConfig.toFormula` and `JaniczakConfig.toExtFormula`, the configuration quantifier elimination lemmas (Facts 1–7), propositional Boolean combinations `JaniczakBoolExpr` over the class-size sentences `sentA n` with their semantic truth-table characterizations over `theoryJ` and `janiczExt B C`, extended-signature quantifier elimination `elimExt`, and Janiczak's quantifier elimination theorem `janicz`.

**Main declarations**

- **Configuration formulas**: `FirstOrder.Language.JaniczakConfig.toFormula`, `FirstOrder.Language.JaniczakConfig.toExtFormula`, `FirstOrder.Language.JaniczakConfig.realize_toFormula_iff`, `FirstOrder.Language.JaniczakConfig.isQF_toExtFormula`, `FirstOrder.Language.JaniczakConfig.theoryJExt_models_toExtFormula_iff`.
- **Configuration quantifier-elimination lemmas (Facts 1–7)**: `FirstOrder.Language.JaniczakConfig.allConfigs_disj_models`, `FirstOrder.Language.JaniczakConfig.not_inf_toFormula_models`, `FirstOrder.Language.JaniczakConfig.not_toFormula_iff_models`, `FirstOrder.Language.JaniczakConfig.evalQFOnConfig`, `FirstOrder.Language.JaniczakConfig.evalQFOnConfig_dichotomy`, `FirstOrder.Language.JaniczakConfig.elimQF`, `FirstOrder.Language.JaniczakConfig.elimQF_iff_models`, `FirstOrder.Language.JaniczakConfig.restrict_iff_ex_models`.
- **Boolean combinations and semantics**: `FirstOrder.Language.JaniczakBoolExpr` (`toSentence`, `eval`, `atoms`, `bound`, `mem_atoms_lt_bound`, `eval_congr_lt`), `FirstOrder.Language.exists_mask_testBit_eq`, `FirstOrder.Language.theoryJ_models_toSentence_iff`, `FirstOrder.Language.theoryJ_models_conjBits_imp_iff`, `FirstOrder.Language.janiczExt_models_iff`.
- **Extended-signature quantifier elimination**: `FirstOrder.Language.elimExt`, `FirstOrder.Language.isQF_elimExt`, `FirstOrder.Language.theoryJExt_models_elimExt`, `FirstOrder.Language.exists_isQF_ext_iff`, `FirstOrder.Language.janicz`.

**Literature-linked results**

- *theorem, exact match* — Constructive quantifier elimination in the expanded signature of Janiczak's theory and Janiczak's theorem reducing every sentence to a Boolean combination of finite class-size sentences. (10 declarations; Janiczak 1953; Ershov, Lavrov, Taĭmanov & Taĭtslin 1965; Hodges 1993)

**Sources**: [Janiczak 1953](https://doi.org/10.4064/fm-40-1-131-139), *Undecidability of some simple formalized theories*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Ershov, Lavrov, Taĭmanov & Taĭtslin 1965](https://doi.org/10.1070/rm1965v020n04abeh001188), *Elementary theories*; Hodges 1997, *A Shorter Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


### `p`-Divisibility Arithmetic and the Language `{0, 1, +, |_p}`

`PaperLib.ModelTheory.Decidability.PDivisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/PDivisibility.lean) · 14 public theorems · 11 definitions · 619 lines

This module formalizes the `p`-divisibility relation `Nat.PDvd p n m` (`∃ k : ℕ, m = n * p ^ k`), positive-existential definability of natural-number multiplication from `(0, 1, +, |_p)` for every prime `p` (following Pheidas 1987 and Denef 1979), and the computable first-order language `FirstOrder.Language.pDivisibility` (`{0, 1, +, |_p}`) together with its canonical `ℕ`-structure `FirstOrder.Language.pDivStructure p`.

**Main declarations**

- `Nat.PDvd`, `Nat.pDvd_def`, `Nat.pDvd_iff`, `Nat.pDvd_refl`, `Nat.PDvd.trans`, `Nat.PDvd.dvd`, `Nat.pDvd_one_left_iff`, `Nat.pDvd_zero_left_iff`, `Nat.PDvd.pos_of_pos`.
- `Nat.PDvdPowMul`, `Nat.pDvdPowMul_def`, `Nat.pDvdPowMul_iff`, `Nat.PDvdChooseTwo`, `Nat.pDvdChooseTwo_def`, `Nat.pDvdChooseTwo_iff`, `Nat.PDvdMulRel`, `Nat.pDvdMulRel_def`, `Nat.pDvdMulRel_iff`.
- `FirstOrder.PDivRel`, `FirstOrder.Language.pDivisibility`, `FirstOrder.Language.instComputableLanguagePDivisibility`, `FirstOrder.Language.pDivStructure`.

**Literature-linked results**

- *theorem, exact match* — Positive-existential definability of natural-number multiplication from addition and p-divisibility (0, 1, +, |_p) for every prime p. (6 declarations; Denef 1979; Pheidas 1987; Pheidas 1991; Shlapentokh 2007)

**Sources**: [Denef 1979](https://doi.org/10.1016/s0049-237x(08)71623-9), *The Diophantine Problem for Polynomial Rings of Positive Characteristic*; [Pheidas 1987](https://doi.org/10.1090/s0002-9939-1987-0891158-2), *An Undecidability Result for Power Series Rings of Positive Characteristic. II*; [Pheidas 1991](https://doi.org/10.1007/bf01239506), *Hilbert's Tenth Problem for fields of rational functions over finite fields*; Shlapentokh 2007, *Hilbert's Tenth Problem: Diophantine Classes and Extensions to Global Fields*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Existential Coding Transfer from `p`-Divisibility Arithmetic

`PaperLib.ModelTheory.Decidability.PDivisibilityCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/PDivisibilityCoding.lean) · 3 public theorems · 14 definitions · 1,117 lines

This module establishes the existential-coding undecidability transfer criterion `FirstOrder.Language.IsExistentiallyUndecidable.of_pDivisibility_coding`: any `L`-structure `M` over a computable language `L` that existentially defines `(ℕ, 0, 1, +, |_p)` along an injective map `ι : ℕ → M` (with `|_p` coded at least on positive natural numbers) is existentially undecidable. As a corollary, we obtain the Pheidas–Denef theorem that `(ℕ, 0, 1, +, |_p)` is existentially undecidable (and its complete theory is undecidable) for every prime `p`.

**Main declarations**

- `FirstOrder.Language.IsExistentiallyUndecidable.of_pDivisibility_coding`: existential coding transfer from `(ℕ, 0, 1, +, |_p)` to any `L`-structure `M`.
- `FirstOrder.Language.isExistentiallyUndecidable_nat_pDivisibility`: existential undecidability of `(ℕ, 0, 1, +, |_p)` for every prime `p`.
- `FirstOrder.Language.isUndecidable_completeTheory_nat_pDivisibility`: undecidability of the complete first-order theory of `(ℕ, 0, 1, +, |_p)` for every prime `p`.

**Literature-linked results**

- *theorem, exact match* — Existential-coding undecidability transfer from (ℕ, 0, 1, +, |_p) and the Pheidas–Denef theorem on existential and first-order undecidability of p-divisibility arithmetic for every prime p. (3 declarations; Denef 1979; Pheidas 1987; Pheidas 1991; Shlapentokh 2007)

**Sources**: [Denef 1979](https://doi.org/10.1016/s0049-237x(08)71623-9), *The Diophantine Problem for Polynomial Rings of Positive Characteristic*; [Pheidas 1987](https://doi.org/10.1090/s0002-9939-1987-0891158-2), *An Undecidability Result for Power Series Rings of Positive Characteristic. II*; [Pheidas 1991](https://doi.org/10.1007/bf01239506), *Hilbert's Tenth Problem for fields of rational functions over finite fields*; Shlapentokh 2007, *Hilbert's Tenth Problem: Diophantine Classes and Extensions to Global Fields*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*


### Positive-Existential First-Order Theories and Effective Syntax

`PaperLib.ModelTheory.Decidability.PositiveExistential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/PositiveExistential.lean) · 10 public theorems · 10 definitions · 647 lines

This module develops positive-existential first-order theories over arbitrary first-order languages together with effective Gödel syntax checking and decidability transfer for positive-existential fragments over any `ComputableLanguage`, proved under standard Lean axioms:

1. **Positive-existential theory (`FirstOrder.Language.posExistTheory`)**: definition, membership characterization, and inclusion into `FirstOrder.Language.completeTheory`.
2. **Effective positive-existential syntax (`isPosExistBoundedFormulaCode`, `isPosExistSentenceCode`)**: primitive-recursive characterization of positive-existential Gödel codes via bounded boolean recursion, proving `computablePred_isPosExistSentenceCode`.
3. **Decidability transfer**: `Theory.computablePred_posExistTheory_of_isDecidable` and `Theory.isUndecidable_completeTheory_of_not_computablePred_posExistTheory` for arbitrary nonempty structures over a computable language.

**Main declarations**

- `FirstOrder.Language.posExistTheory`, `FirstOrder.Language.posExistTheory_def`, `FirstOrder.Language.mem_posExistTheory_iff`, `FirstOrder.Language.posExistTheory_subset_completeTheory`.
- `FirstOrder.Language.isPosExistBoundedFormulaCode`, `FirstOrder.Language.isPosExistBoundedFormulaCode_def`, `FirstOrder.Language.isPosExistBoundedFormulaCode_iff`, `FirstOrder.Language.isPosExistSentenceCode`, `FirstOrder.Language.isPosExistSentenceCode_def`, `FirstOrder.Language.isPosExistSentenceCode_iff`, `FirstOrder.Language.computablePred_isPosExistSentenceCode`.
- `FirstOrder.Language.Theory.computablePred_posExistTheory_of_isDecidable`, `FirstOrder.Language.Theory.isUndecidable_completeTheory_of_not_computablePred_posExistTheory`.

**Literature-linked results**

- *theorem, close match* — Computability of positive-existential sentence codes and transfer of decidability from complete theories to positive-existential theories. (4 declarations; Shlapentokh 2007; Hodges 1993; Enderton 2001)

**Sources**: Shlapentokh 2007, *Hilbert's Tenth Problem: Diophantine Classes and Extensions to Global Fields*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*


### Hilbert-Style First-Order Proof System and Gödel's Completeness Theorem

`PaperLib.ModelTheory.Decidability.ProofSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/ProofSystem.lean) · 26 public theorems · 26 definitions · 1,484 lines

A standard Hilbert-style deductive calculus `FirstOrder.Language.Theory.Provable` for first-order logic with equality on `L.BoundedFormula Empty n` over an arbitrary first-order language `L : Language.{u, v}`, together with de Bruijn variable substitution (`BoundedFormula.substIdx`, `BoundedFormula.substIdxLast`), soundness (`Theory.Provable.models`), the deduction theorem (`Theory.provable_imp_iff_provable_insert`), finite support (`Theory.exists_finset_provable`), Henkin's model-existence construction (`Theory.isSatisfiable_of_not_provable_bot`), and Gödel's Soundness and Completeness Theorem (`Theory.provable_iff_models`).

**Main declarations**

- `FirstOrder.Language.Term.substIdx`, `FirstOrder.Language.BoundedFormula.substIdx`, `FirstOrder.Language.BoundedFormula.substIdxLast`, `FirstOrder.Language.BoundedFormula.realize_substIdxLast`, `FirstOrder.Language.BoundedFormula.liftSentence`: de Bruijn variable substitution and iterated sentence lifting.
- `FirstOrder.Language.Theory.Provable`, `FirstOrder.Language.Theory.Provable.mono`, `FirstOrder.Language.Theory.Provable.models`, `FirstOrder.Language.Theory.exists_finset_provable`, `FirstOrder.Language.Theory.provable_imp_iff_provable_insert`: Hilbert-style first-order proof system, soundness, finite support, and the deduction theorem.
- `FirstOrder.Language.Theory.isSatisfiable_of_not_provable_bot`, `FirstOrder.Language.Theory.isSatisfiable_iff_not_provable_bot`, `FirstOrder.Language.Theory.provable_iff_models`: Henkin model existence and Gödel's Completeness Theorem.
- Non-vacuity and separation witnesses: `Theory.provable_top`, `Theory.not_provable_bot_empty`, `Theory.provable_singleton_bot`.

**Literature-linked results**

- *theorem, exact match* — Soundness, finite-support compactness, the deduction theorem, Henkin's model-existence theorem, and Gödel's soundness and completeness theorem for first-order logic with equality. (7 declarations; Gödel 1930; Henkin 1949; Enderton 2001; Marker 2002)

**Sources**: [de Bruijn 1972](https://doi.org/10.1016/1385-7258(72)90034-0), *Lambda calculus notation with nameless dummies, a tool for automatic formula manipulation, with application to the Church-Rosser theorem*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Gödel 1930](https://doi.org/10.1007/bf01696781), *Die Vollständigkeit der Axiome des logischen Funktionenkalküls*; [Henkin 1949](https://doi.org/10.2307/2267044), *The completeness of the first-order functional calculus*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Rosser-Guarded Representability in Strict Robinson Arithmetic $\mathsf{Q}_<$

`PaperLib.ModelTheory.Decidability.RosserGuard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/RosserGuard.lean) · 23 public theorems · 10 definitions · 660 lines

Establishes normal-form existential $\Delta_0$-collapsing over `ℕ` for `IsOrderSigma1` formulas in `FirstOrder.Language.arithmetic` and constructs Rosser-guarded functional and strong representations (`FirstOrder.StrictArithmetic.rosserGraphFormula`) in `robinsonQLt` ($\mathsf{Q}_<$), including unconditional single-valuedness across all models `M ⊨ robinsonQLt`, partial c.e. single-valued functional representability, and computable/primitive-recursive total function and predicate representability.

**Main declarations**

- `FirstOrder.Language.BoundedFormula.IsOrderSigma1.exists_isOrderDelta0_ex_nat`, `FirstOrder.StrictArithmetic.exists_isOrderDelta0_ex_of_primrec`, `FirstOrder.StrictArithmetic.exists_isOrderDelta0_ex_of_rePred`, `FirstOrder.StrictArithmetic.exists_isOrderDelta0_ex_of_primrecPred`, `FirstOrder.StrictArithmetic.exists_isOrderDelta0_ex_of_rePred₂`, `FirstOrder.StrictArithmetic.arithToStrictBetaFormula`.
- `FirstOrder.StrictArithmetic.rosserGraphFormula`, `FirstOrder.StrictArithmetic.rosserGraphFormula_unique`, `FirstOrder.StrictArithmetic.realize_rosserGraphFormula_evalNumeral_iff`, `FirstOrder.StrictArithmetic.rePred₂GraphFormula`, `FirstOrder.StrictArithmetic.rePred₂GraphFormula_unique`, `FirstOrder.StrictArithmetic.realize_rePred₂GraphFormula_evalNumeral_iff`, `FirstOrder.StrictArithmetic.strongRep₁Formula`, `FirstOrder.StrictArithmetic.realize_strongRep₁Formula_evalNumeral_iff`, `FirstOrder.StrictArithmetic.strongRep₂Formula`, `FirstOrder.StrictArithmetic.realize_strongRep₂Formula_evalNumeral_iff`, `FirstOrder.StrictArithmetic.strongRep₃Formula`, `FirstOrder.StrictArithmetic.realize_strongRep₃Formula_evalNumeral_iff`, `FirstOrder.StrictArithmetic.exists_functional_rep_of_isOrderDelta0_graph`, `FirstOrder.StrictArithmetic.exists_functional_rep_of_rePred_partial`, `FirstOrder.StrictArithmetic.exists_functional_rep_robinsonQLt_of_computable`, `FirstOrder.StrictArithmetic.exists_strong_rep_of_primrec`, `FirstOrder.StrictArithmetic.exists_strong_rep_robinsonQLt_of_computablePred`, `FirstOrder.StrictArithmetic.exists_strong_rep₂_robinsonQLt_of_computablePred`, `FirstOrder.StrictArithmetic.exists_functional_rep₂_robinsonQLt_of_computable₂`, `FirstOrder.StrictArithmetic.exists_strong_rep₃_robinsonQLt_of_computablePred`, `FirstOrder.StrictArithmetic.provable_strong_rep_of_computablePred`.

**Literature-linked results**

- *theorem, exact match* — Single-existential Δ₀ normal form for Σ₁ formulas and Rosser-guarded unconditional functional and strong representability of computable functions and predicates across all models of Q_&lt;. (11 declarations; Rosser 1936; Tarski, Mostowski & Robinson 1953; Hájek & Pudlák 1993; Kaye 1991)

**Sources**: [Rosser 1936](https://doi.org/10.2307/2269028), *Extensions of some theorems of Gödel and Church*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### Strict Presburger Arithmetic and Strict Robinson Arithmetic $\mathsf{Q}_<$

`PaperLib.ModelTheory.Decidability.StrictArithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/StrictArithmetic.lean) · 85 public theorems · 32 definitions · 1,405 lines

Defines `FirstOrder.Language.strictPresburger` (`(0, 1, +, <)`) and `FirstOrder.Language.strictArithmetic` (`(0, 1, +, *, <)`) over `FirstOrder.Language.strictOrder`, proves `ComputableLanguage` instances, builds compatible structures, numeral terms, translation into `Language.orderedPresburger`, and decidability of `Language.strictPresburger.completeTheory ℕ`, axiomatizes `FirstOrder.StrictArithmetic.robinsonQLt` ($\mathsf{Q}_<$), proves numeral and order laws in `robinsonQLt`, and transfers $\Delta_0$-absoluteness and $\Sigma_1$-completeness from `Language.arithmetic`.

**Main declarations**

- `FirstOrder.Language`: `strictPresburger`, `card_strictPresburger`, `strictArithmetic`, `card_strictArithmetic`, `instComputableLanguageStrictOrder`, `instComputableLanguageStrictPresburger`, `instComputableLanguageStrictArithmetic`, `strictArithmeticFuncEquiv`, `strictArithmeticRelEquiv`, `instDecidableEqSigmaStrictArithmeticFunc`, `instDecidableEqSigmaStrictArithmeticRel`, `instPrimcodableSigmaStrictArithmeticFunc`, `instPrimcodableSigmaStrictArithmeticRel`.
- `FirstOrder.StrictPresburger`: `numeralTerm`, `evalNumeral`, `CompatibleStrictPresburger`, `strictPresburgerToOrderedTerm`/`Formula`/`Sentence`, `realize_strictPresburgerToOrderedFormula_iff`, `completeTheory_strictPresburger_nat_isDecidable`.
- `FirstOrder.StrictArithmetic`: `numeralTerm`, `evalNumeral`, `CompatibleStrictArithmetic`, `robinsonQLt`, `Nat.models_robinsonQLt`, `not_models_robinsonQLt_nnrat`, `evalNumeral_*`, `provable_numeralTerm_*`, `relMap_*`, `arithToStrictTerm`, `arithToStrictBoundedFormula`, `realize_arithToStrict_isOrderDelta0_evalNumeral_iff`, `realize_arithToStrict_isOrderSigma1_evalNumeral`.

**Literature-linked results**

- *theorem, exact match* — Presburger's theorem on the decidability of the complete first-order theory of natural-number addition with strict order (ℕ, 0, 1, +, &lt;). (2 declarations; Presburger 1930; Enderton 2001; Marker 2002)
- *theorem, exact match* — Numeral arithmetic, Δ₀-absoluteness, and Σ₁-completeness across all models of strict Robinson arithmetic Q_&lt;. (6 declarations; Tarski, Mostowski & Robinson 1953; Hájek & Pudlák 1993; Kaye 1991)

**Sources**: [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Presburger 1930](https://zbmath.org/?q=an:2566300), *Über die Vollständigkeit eines gewissen Systems der Arithmetik ganzer Zahlen, in welchem die Addition als einzige Operation hervortritt*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### Trakhtenbrot's Theorem on Finite First-Order Validity

`PaperLib.ModelTheory.Decidability.Trakhtenbrot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Decidability/Trakhtenbrot.lean) · 2 public theorems · 20 definitions · 715 lines

Non-computable enumerability and undecidability of the set of Gödel codes of finitely valid first-order sentences in the finite purely relational arithmetic signature `arithRelLang`, proved under standard Lean axioms via the DPRM theorem and finite initial-segment arithmetic.

**Main declarations**

- `not_rePred_finitelyValidCodes_arithRelLang`: Trakhtenbrot's theorem asserting that `finitelyValidCodes arithRelLang` is not computably enumerable (`¬ REPred`).
- `not_computablePred_finitelyValidCodes_arithRelLang`: undecidability corollary asserting that `finitelyValidCodes arithRelLang` is not computable (`¬ ComputablePred`).

**Literature-linked results**

- *theorem, exact match* — Trakhtenbrot's theorem: the set of Gödel codes of finitely valid first-order sentences over a finite relational signature is neither computably enumerable nor computable. (2 declarations; Trakhtenbrot 1963; Ebbinghaus & Flum 1995; Libkin 2004)

**Sources**: [Trakhtenbrot 1963](https://doi.org/10.1090/trans2/023/01), *Impossibility of an algorithm for the decision problem in finite classes*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*


