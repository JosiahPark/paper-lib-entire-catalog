# Arithmetic

Area `PaperLib.Logic.Arithmetic` of DeepMind's PaperLib: 16 modules, 684 public theorems, 361 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AckermannUniformEncoding` | 62 | Ackermann Bit-Tree Coding, Self-Delimiting Elias Codes, and Gödel's β-Function |
| `ArithSyntax` | 123 | First-Order Arithmetic Syntax, Semantics, and Gödel Coding |
| `CantorNormalGoodsteinBeta/GoodsteinTermination` | 77 | Gödel's $\beta$-Function, Hereditary Base-$b$ Cantor Normal Form, and Goodstein Termination |
| `CodeEvaluation` | 12 | `Σ₁`-Definability of Universal Partial Recursive Evaluation |
| `CodingPrimrec` | 32 | Primitive Recursive Gödel Coding and Syntactic Operations on Arithmetic |
| `FastGrowingWainerKetSolov/WainerHydraHierarchy` | 52 | Wainer Fast-Growing Hierarchy, Bachmann Property, and Kirby--Paris Hydra Termination |
| `LobIncompleteness` | 18 | Diagonal Lemma, Tarski Undefinability, Gödel Incompleteness, and Löb's Theorem |
| `NaturalDeduction` | 41 | Classical First-Order Natural Deduction and Proof Trees for Arithmetic |
| `ParsonsISigma1Ackermann/ArithmeticHierarchy` | 51 | Induction and Collection Hierarchy and Ackermann–Péter Totality in $\mathrm{I}\Sigma_2$ |
| `ParsonsISigma1Ackermann/DialecticaSystemT0` | 39 | System $\mathsf{T}_0$ Dialectica Interpretation for First-Order Arithmetic |
| `ParsonsISigma1Ackermann/ParsonsAckermann` | 4 | Parsons' Theorem for $\mathrm{I}\Sigma_1$ and Ackermann Separation from $\mathrm{I}\Sigma_2$ |
| `ParsonsISigma1Ackermann/SystemT0Conservativity` | 16 | System $\mathsf{T}_0$ Normalization and Friedman's $\Pi^0_2$-Conservativity of |
| `ProofEnumeration` | 4 | Primitive Recursive Proof Checking and Recursive Enumerability of Provability |
| `Representability` | 7 | Arithmetical Representability of Recursive and Recursively Enumerable Relations |
| `RobinsonPeanoHierarchy/SigmaInductionOverspill` | 107 | Robinson's `Q`, the Bounded Arithmetic Hierarchy, Induction–Collection, and Overspill |
| `RobinsonQ` | 39 | Robinson Arithmetic `Q`, `Δ₀`-Completeness, and `Σ₁`-Completeness |

### Ackermann Bit-Tree Coding, Self-Delimiting Elias Codes, and Gödel's β-Function

`PaperLib.Logic.Arithmetic.AckermannUniformEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/AckermannUniformEncoding.lean) · 62 public theorems · 38 definitions · 1,328 lines

This module develops constructive uniform arithmetic codings under standard Lean axioms:

1. **Hereditarily finite trees and the Ackermann bijection**: `HereditarilyFiniteTree` is constructed as the quotient of rooted finite trees `RawHFTree` by extensional bisimulation `RawHFTree.ExtEq`, proved equivalent to equality of Ackermann binary codes. The constructive equivalence `ackermannCodeEquivNat : HereditarilyFiniteTree ≃ ℕ` translates membership to `Nat.testBit`, inclusion to bitwise conjunction, and set operations (`empty`, `singleton`, `union`, `inter`, `ofList`, `ofFinset`) to bitwise arithmetic. We also establish well-foundedness `mem_wf`, strong epsilon-induction, constructive `Encodable` and `Primcodable` instances, and primitive recursiveness of Ackermann membership.
2. **Prefix-free Elias gamma and Elias delta self-delimiting codes**: We define `eliasGammaEncode`, `eliasDeltaEncode`, pair and sequence codings `eliasGammaPairEncode`, `eliasGammaSeqEncode`, `eliasDeltaSeqEncode`, together with their streaming self-delimiting decoders, exact sharp bit-length formulas, linear sequence bounds, concatenation compatibility, the bijection `bitsEquivNat : List Bool ≃ ℕ`, the combinator `encodableOfPrefixCode`, and primitive recursiveness theorems.
3. **Gödel's β-function lemma**: We define `godelBeta c d i := c % (1 + (i + 1) * d)`, prove `godelBeta_primrec`, and prove `godelBeta_lemma` via `Nat.chineseRemainderOfList` on moduli `1 + (i + 1) * d` with `d = (max xs.length (xs.foldr max 0)).factorial`, together with `godelBeta_seq_exists` and concrete non-vacuity witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`RawHFTree`, `RawHFTree.code`, `RawHFTree.code_nil`, `RawHFTree.code_cons`, `RawHFTree.testBit_code_iff`, `RawHFTree.ExtEq`, `RawHFTree.ExtEq.node`, `RawHFTree.ExtEq.refl`, `RawHFTree.ExtEq.symm`, `RawHFTree.ExtEq.trans`, `RawHFTree.ExtEq.iff_code_eq`, `RawHFTree.setoid`, `HereditarilyFiniteTree`, `HereditarilyFiniteTree.Mem`, `HereditarilyFiniteTree.mem_def`, `ackermannCodeEquivNat`, `mem_iff_testBit`, `HereditarilyFiniteTree.ext`, `subset_iff_land`, `HereditarilyFiniteTree.empty`, `HereditarilyFiniteTree.singleton`, `HereditarilyFiniteTree.union`, `HereditarilyFiniteTree.inter`, `ackermannCodeEquivNat_empty`, `ackermannCodeEquivNat_singleton`, `ackermannCodeEquivNat_union`, `ackermannCodeEquivNat_inter`, `HereditarilyFiniteTree.not_mem_empty`, `HereditarilyFiniteTree.mem_singleton`, `HereditarilyFiniteTree.mem_union`, `HereditarilyFiniteTree.mem_inter`, `HereditarilyFiniteTree.ofList`, `HereditarilyFiniteTree.mem_ofList`, `HereditarilyFiniteTree.ofFinset`, `HereditarilyFiniteTree.mem_ofFinset`, `ackermannCode_lt_of_mem`, `mem_wf`, `HereditarilyFiniteTree.epsilonInduction`, `ackermannMemBit_primrec`, `hereditarilyFiniteTree_mem_primrec` …

**Literature-linked results**

- *theorem, close match* — Translation of membership to Nat.testBit, inclusion to bitwise AND, extensionality, well-foundedness, and primitive recursiveness under Ackermann coding. (6 declarations; Kaye & Wong 2007)
- *theorem, close match* — Exact streaming round-trip decoding, bit-length formulas, and prefix-freeness of Elias gamma and delta codes. (6 declarations; Li & Vitányi 2019)
- *theorem, exact match* — Primitive recursiveness of Gödel's beta function and Gödel's beta-function sequence coding lemma via the Chinese remainder theorem. (3 declarations; Kaye 1991)

**Sources**: [Odifreddi 1989](https://doi.org/10.2307/2274492), *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*; [Kaye & Wong 2007](https://doi.org/10.1305/ndjfl/1193667707), *On Interpretations of Arithmetic and Set Theory*; Li & Vitányi 2019, *An Introduction to Kolmogorov Complexity and Its Applications*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### First-Order Arithmetic Syntax, Semantics, and Gödel Coding

`PaperLib.Logic.Arithmetic.ArithSyntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/ArithSyntax.lean) · 123 public theorems · 36 definitions · 1,082 lines

This module develops well-scoped first-order arithmetic over the signature `{0, S, +, *, ≤}` (`ArithTerm`, `ArithFormula`, `ArithSentence`), evaluation in the standard model `ℕ` (`ArithTerm.eval`, `ArithFormula.Holds`, `ArithSentence.TrueInNat`), and explicit injective Gödel numbering (`encodeTerm`, `encodeFormula`, `godelCode`) with fuel-bounded total decoders (`ofNatTerm`, `ofNatFormula`) under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.Arithmetic.ArithTerm`, `PaperLib.Logic.Arithmetic.ArithFormula`, `PaperLib.Logic.Arithmetic.ArithSentence`: well-scoped first-order arithmetic terms, formulas, and closed sentences.
- `PaperLib.Logic.Arithmetic.ArithTerm.eval`, `PaperLib.Logic.Arithmetic.ArithFormula.Holds`, `PaperLib.Logic.Arithmetic.ArithSentence.TrueInNat`: standard-model semantics in `ℕ`.
- `PaperLib.Logic.Arithmetic.encodeTerm`, `PaperLib.Logic.Arithmetic.encodeFormula`, `PaperLib.Logic.Arithmetic.godelCode`: injective Gödel coding into `ℕ`.

**Main results**

- `PaperLib.Logic.Arithmetic.ArithFormula.holds_subst`: simultaneous substitution lemma.
- `PaperLib.Logic.Arithmetic.encodeTerm_injective`, `PaperLib.Logic.Arithmetic.encodeFormula_injective`, `PaperLib.Logic.Arithmetic.godelCode_injective`: injectivity of Gödel coding.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Boolos, Burgess & Jeffrey 2007](https://doi.org/10.1017/cbo9780511804076), *Computability and Logic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### Gödel's $\beta$-Function, Hereditary Base-$b$ Cantor Normal Form, and Goodstein Termination

`PaperLib.Logic.Arithmetic.CantorNormalGoodsteinBeta.GoodsteinTermination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/CantorNormalGoodsteinBeta/GoodsteinTermination.lean) · 77 public theorems · 12 definitions · 1,138 lines

Flags: 4 formalization caveats

This module develops three interconnected pillars of formal arithmetic and ordinal analysis under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Gödel's $\beta$-Function Sequence Coding** (`GodelBeta`): We define `GodelBeta.modulus` and `GodelBeta.decode` with direct bridges to Mathlib's `Nat.beta` and `Nat.unbeta`, prove pairwise coprimality of the moduli `1 + (i + 1) * d` whenever `n! ∣ d`, deduce that every finite sequence of natural numbers (`List ℕ` and `Fin n → ℕ`) is encoded by some pair `(c, d)`, and exhibit explicit concrete witnesses.
2. **Hereditary Base-$b$ Expressions and Cantor Normal Form Ordinals below $\varepsilon_0$** (`Goodstein.HereditaryBaseExpr`): We define the inductive syntax tree `Goodstein.HereditaryBaseExpr` with base-$b$ evaluation `evalNat`, ordinal evaluation `evalOrdinal` into `Ordinal.{0}`, canonicalness `IsCanonical`, Cantor Normal Form list translation `toCNFList`, and prove that every tree evaluates strictly below `Ordinal.epsilon 0`, establish order-isomorphism between `evalNat b` and `evalOrdinal`, and connect directly to `Ordinal.CNF Ordinal.omega0`.
3. **Goodstein's Theorem** (`Goodstein`): We define the canonical hereditary base-$b$ decomposition `Goodstein.toHereditaryBase`, base-change bump `Goodstein.hereditaryBaseBump`, hereditary ordinal `Goodstein.hereditaryBaseOrdinal`, Goodstein step `Goodstein.step`, and Goodstein sequence `Goodstein.sequence`. We prove base-change ordinal invariance, strict ordinal descent on nonzero steps, unconditional termination `Goodstein.terminates_at_zero` via well-founded induction on `Ordinal.{0}`, and verify explicit termination witnesses for initial values `0, 1, 2, 3`.

**Main declarations**

- `GodelBeta.modulus`, `GodelBeta.decode`, `GodelBeta.decode_eq_natBeta`, `GodelBeta.natBeta_eq_decode`: Gödel moduli, decoding, and Cantor-pairing bridges to `Nat.beta`.
- `GodelBeta.encodes_list_pos`, `GodelBeta.encodes_list`, `GodelBeta.encodes_natUnbeta`, `GodelBeta.encodes_finFunction`, `GodelBeta.encodes_nil`: Gödel's $\beta$-function coding lemma for finite lists and finite functions.
- `Goodstein.HereditaryBaseExpr`, `Goodstein.HereditaryBaseExpr.evalNat`, `Goodstein.HereditaryBaseExpr.evalOrdinal`, `Goodstein.HereditaryBaseExpr.IsCanonical`, `Goodstein.HereditaryBaseExpr.toCNFList`: hereditary base-$b$ syntax trees and canonicalness.
- `Goodstein.HereditaryBaseExpr.evalOrdinal_lt_epsilon0`, `Goodstein.HereditaryBaseExpr.evalOrdinal_lt_iff_evalNat_lt`, `Goodstein.HereditaryBaseExpr.eq_of_evalOrdinal_eq`, `Goodstein.HereditaryBaseExpr.cnf_evalOrdinal_eq_toCNFList`: $\varepsilon_0$-boundedness, order-isomorphism, uniqueness, and `Ordinal.CNF` compatibility.
- `Goodstein.toHereditaryBase`, `Goodstein.hereditaryBaseBump`, `Goodstein.hereditaryBaseOrdinal`: canonical hereditary decomposition, base-change bump, and ordinal assignment.
- `Goodstein.step`, `Goodstein.sequence`, `Goodstein.strictOrdinalDescent`, `Goodstein.terminates_at_zero`: Goodstein sequences, strict ordinal descent, and Goodstein's termination theorem.

**Literature-linked results**

- *theorem, exact match* — Godel's beta-function coding arbitrary finite sequences of natural numbers via Chinese Remainder Theorem moduli 1 + (i + 1) d. (4 declarations; Shoenfield 1967; Hájek & Pudlák 1993)
- *theorem, exact match* — Hereditary base-b expressions, ordinal evaluation &lt; epsilon_0, base-bumping, and Goodstein step; totalized to 0 for b &lt;= 1 and n = 0. (5 declarations; Goodstein 1944; Kirby & Paris 1982)
- *theorem, exact match* — Strict ordinal descent below epsilon_0 and Goodstein's theorem that every Goodstein sequence reaches 0 in finitely many steps. (5 declarations; Goodstein 1944; Kirby & Paris 1982)

**Sources**: [Goodstein 1944](https://doi.org/10.2307/2268019), *On the restricted ordinal theorem*; [Kirby & Paris 1982](https://doi.org/10.1112/blms/14.4.285), *Accessible Independence Results for Peano Arithmetic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Shoenfield 1967](https://openalex.org/W2977904728), *Mathematical logic*


### `Σ₁`-Definability of Universal Partial Recursive Evaluation

`PaperLib.Logic.Arithmetic.CodeEvaluation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/CodeEvaluation.lean) · 12 public theorems · 17 definitions · 1,112 lines

This module constructs `Δ₀` formulas defining Cantor pairing (`Nat.pair`) and Gödel's `β`-function (`Nat.beta`), and builds an explicit Kleene normal-form `Δ₀` trace matrix (`codeEvalDelta0`) and `Σ₁` formula (`codeEvalFormula`) defining the graph `y ∈ c.eval x` of `Nat.Partrec.Code.eval` in the standard model `ℕ`.

**Main definitions**

- `PaperLib.Logic.Arithmetic.pairEqFormula`, `PaperLib.Logic.Arithmetic.betaEqFormula`, `PaperLib.Logic.Arithmetic.betaTripleFormula`: `Δ₀` formulas defining `Nat.pair` and `Nat.beta`.
- `PaperLib.Logic.Arithmetic.codeEvalDelta0`, `PaperLib.Logic.Arithmetic.codeEvalFormula`: Kleene normal-form `Δ₀` trace matrix and `Σ₁` evaluation formula for `Nat.Partrec.Code.eval`.

**Main results**

- `PaperLib.Logic.Arithmetic.holds_pairEqFormula`, `PaperLib.Logic.Arithmetic.holds_betaEqFormula`, `PaperLib.Logic.Arithmetic.holds_betaTripleFormula`: standard-model characterizations of pairing and `β`-decoding formulas.
- `PaperLib.Logic.Arithmetic.isDelta0_codeEvalDelta0`, `PaperLib.Logic.Arithmetic.isSigma1_codeEvalFormula`: syntactic hierarchy classification.
- `PaperLib.Logic.Arithmetic.holds_exists_codeEvalDelta0`, `PaperLib.Logic.Arithmetic.holds_codeEvalFormula`: exact equivalence between `codeEvalFormula` satisfaction in `ℕ` and `y ∈ c.eval x`.

**Sources**: [Kleene 1936](https://doi.org/10.1007/bf01565439), *General recursive functions of natural numbers*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### Primitive Recursive Gödel Coding and Syntactic Operations on Arithmetic

`PaperLib.Logic.Arithmetic.CodingPrimrec` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/CodingPrimrec.lean) · 32 public theorems · 19 definitions · 1,023 lines

This module establishes `Primcodable` instances on well-scoped first-order arithmetic terms (`ArithTerm n`) and formulas (`ArithFormula n`, including `ArithSentence`), and proves that numeral encoding, variable weakening, single-variable substitution, unary numeral instantiation, and diagonal self-instantiation on Gödel codes are primitive recursive.

**Main definitions**

- `PaperLib.Logic.Arithmetic.instPrimcodableArithTerm`, `PaperLib.Logic.Arithmetic.instPrimcodableArithFormula`: `Primcodable` instances for `ArithTerm n` and `ArithFormula n`.
- `PaperLib.Logic.Arithmetic.normTermCode`, `PaperLib.Logic.Arithmetic.normFormulaCode`, `PaperLib.Logic.Arithmetic.weakenFormulaCode`, `PaperLib.Logic.Arithmetic.subst0FormulaCode`: code-level normalizers, weakening, and bound-variable substitution across runtime arity `n`.
- `PaperLib.Logic.Arithmetic.encodeNumeral`: arity-independent Gödel code of numeral `k`.
- `PaperLib.Logic.Arithmetic.applyInst1Code`, `PaperLib.Logic.Arithmetic.diagCodeFn`: code-level unary instantiation and diagonal self-instantiation.

**Main results**

- `PaperLib.Logic.Arithmetic.primrec₂_normTermCode`, `PaperLib.Logic.Arithmetic.primrec₂_normFormulaCode`, `PaperLib.Logic.Arithmetic.primrec₂_weakenFormulaCode`, `PaperLib.Logic.Arithmetic.primrec_subst0FormulaCode`: primitive recursiveness of runtime-arity syntax operations on Gödel codes.
- `PaperLib.Logic.Arithmetic.primrec_ofNatFormula`, `PaperLib.Logic.Arithmetic.primrec_encodeNumeral`, `PaperLib.Logic.Arithmetic.primrec_weakenFormula`, `PaperLib.Logic.Arithmetic.primrec_subst0Formula`, `PaperLib.Logic.Arithmetic.primrec_inst1`, `PaperLib.Logic.Arithmetic.primrec_instParam`, `PaperLib.Logic.Arithmetic.primrec_impFormula`, `PaperLib.Logic.Arithmetic.primrec_allFormula`, `PaperLib.Logic.Arithmetic.primrec_eqFormula`, `PaperLib.Logic.Arithmetic.primrec_leFormula`, `PaperLib.Logic.Arithmetic.primrec_numeralTerm`, `PaperLib.Logic.Arithmetic.primrec_addTerm`, `PaperLib.Logic.Arithmetic.primrec_mulTerm`, `PaperLib.Logic.Arithmetic.primrec_substConstFormula`, `PaperLib.Logic.Arithmetic.primrec₂_applyInst1Code`, `PaperLib.Logic.Arithmetic.primrec_diagCodeFn`: primitive recursiveness of syntax decoders, constructors, and substitution operations.

**Sources**: [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### Wainer Fast-Growing Hierarchy, Bachmann Property, and Kirby--Paris Hydra Termination

`PaperLib.Logic.Arithmetic.FastGrowingWainerKetSolov.WainerHydraHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/FastGrowingWainerKetSolov/WainerHydraHierarchy.lean) · 52 public theorems · 16 definitions · 1,349 lines

This module develops three classical pillars of ordinal arithmetic below $\varepsilon_0$, subrecursive complexity, and unprovable termination in Peano arithmetic, verified under standard Lean axioms:

1. **Fundamental sequences below $\varepsilon_0$ and the Bachmann property**:
- Equivalence of `Ordinal.ksFundSeq α (n + 1)` with `Computability.schmitzFundSeq α n` for all limit ordinals $\alpha < \varepsilon_0$ (`ksFundSeq_succ_eq_schmitzFundSeq_of_isSuccLimit`).
- Equivalence of `Ordinal.KSStep b (n + 1) a` with `Computability.PointwiseOrdLt n a b` for $a < b < \varepsilon_0$ (`ksStep_succ_iff_pointwiseOrdLt`).
- Strict monotonicity of `Computability.schmitzFundSeq α` for limit $\alpha < \varepsilon_0$ (`schmitzFundSeq_strictMono_of_isSuccLimit`) and the Bachmann property (`fundamentalSeq_epsilon0_bachmannProperty`).
2. **Löb--Wainer fast-growing hierarchy $F_\alpha$ and primitive recursive majorization**:
- Level monotonicity and composition bounds for `Computability.fastGrowingHierarchy`.
- Eventual strict domination $\beta < \alpha < \varepsilon_0 \implies \exists N$, $\forall n \ge N,\, F_\beta(n) < F_\alpha(n)$ (`fastGrowingHierarchy_eventually_lt`).
- Majorization of all `Nat.Primrec g` by finite levels $F_k$ and eventual domination by $F_\omega$ (`fastGrowingHierarchy_primrec_bound`, `wainerFastGrowing_strictMonotone_majorizesPR`).
3. **Kirby--Paris hydra game and $\varepsilon_0$-termination**:
- Finite rooted tree representation `HydraTree` with Hessenberg ordinal assignment `HydraTree.toOrdinal` strictly below $\varepsilon_0$, chopping relation `HydraChopStep`, well-foundedness `hydraStep_wellFounded`, and universal termination (`kirbyParisHydra_allStrategies_terminateEps0`), plus a 3-level witness.

**Main declarations**

- `Logic.WainerVeltmanAssemblies.fundamentalSeq_epsilon0_bachmannProperty`
- `Logic.WainerVeltmanAssemblies.wainerFastGrowing_strictMonotone_majorizesPR`
- `Logic.WainerVeltmanAssemblies.kirbyParisHydra_allStrategies_terminateEps0`

**Literature-linked results**

- *theorem, exact match* — Equivalence of Ketonen-Solovay and Schmitz fundamental sequences below epsilon_0, strict monotonicity, and Bachmann property. (4 declarations; Ketonen & Solovay 1981; Schmidt 1977)
- *theorem, exact match* — Strict hierarchy monotonicity and eventual domination of all primitive recursive functions by F_{omega} in the Lob-Wainer fast-growing hierarchy. (4 declarations; Löb & Wainer 1970; Löb & Wainer 1970; Ketonen & Solovay 1981)
- *theorem, exact match* — Ordinal descent below epsilon_0 and termination of the Kirby-Paris Hydra game under arbitrary finite chopping strategies. (4 declarations; Kirby & Paris 1982)

**Sources**: [Löb & Wainer 1970](https://doi.org/10.1007/bf01967649), *Hierarchies of number-theoretic functions. I*; [Löb & Wainer 1970](https://doi.org/10.1007/bf01973616), *Hierarchies of number-theoretic functions II*; [Ketonen & Solovay 1981](https://doi.org/10.2307/2006985), *Rapidly Growing Ramsey Functions*; [Schmidt 1977](https://doi.org/10.1007/bf02007256), *Built-up systems of fundamental sequences and hierarchies of number-theoretic functions*; [Kirby & Paris 1982](https://doi.org/10.1112/blms/14.4.285), *Accessible Independence Results for Peano Arithmetic*


### Diagonal Lemma, Tarski Undefinability, Gödel Incompleteness, and Löb's Theorem

`PaperLib.Logic.Arithmetic.LobIncompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/LobIncompleteness.lean) · 18 public theorems · 14 definitions · 753 lines

This module proves the Carnap–Gödel syntactic diagonal lemma in arbitrary extensions `T ⊇ robinsonQ`, Tarski's undefinability of arithmetic truth, non-`REPred`-ness of standard-model truth, Gödel's first incompleteness theorem (both semantic-completeness form for arbitrary consistent `RE` theories and explicit Gödel fixed-point form), Löb's theorem (`HBLConditions`), pointwise and object-quantified uniform Löb theorems (`UniformHBLConditions`), and constructs an explicit sound, consistent, computably axiomatized extension `(reflexiveQ, reflexiveQProv)` of `robinsonQ` whose `Σ₁` provability predicate defines `Provable reflexiveQ` in `ℕ` and satisfies `UniformHBLConditions`.

**Main definitions**

- `PaperLib.Logic.Arithmetic.HBLConditions`: Hilbert–Bernays–Löb derivability conditions `D1`–`D3`.
- `PaperLib.Logic.Arithmetic.provInstFormula`: arithmetic formula representing `x ↦ Prov_T(⌈θ(x̄)⌉)`.
- `PaperLib.Logic.Arithmetic.UniformHBLConditions`: `HBLConditions` plus uniform `∀`-distribution `T ⊢ Prov_T(⌈∀ x, θ(x)⌉) → ∀ x, Prov_T(⌈θ(x)⌉)`.
- `PaperLib.Logic.Arithmetic.reflexiveQ`, `PaperLib.Logic.Arithmetic.reflexiveQProv`: sound, consistent, decidably axiomatized extension of `robinsonQ` with its exact `Σ₁` provability predicate satisfying `UniformHBLConditions`.

**Main results**

- `PaperLib.Logic.Arithmetic.diagonal_lemma`: Carnap–Gödel syntactic fixed-point lemma in `T ⊇ Q`.
- `PaperLib.Logic.Arithmetic.tarski_undefinability`, `PaperLib.Logic.Arithmetic.not_rePred_trueInNat`: Tarski's undefinability of truth and non-`RE`-ness of `ArithSentence.TrueInNat`.
- `PaperLib.Logic.Arithmetic.godel_first_incompleteness`, `PaperLib.Logic.Arithmetic.godel_sentence_unprovable`: Gödel's first incompleteness theorem.
- `PaperLib.Logic.Arithmetic.lob_theorem`, `PaperLib.Logic.Arithmetic.lob_pointwise`, `PaperLib.Logic.Arithmetic.lob_uniform`: Löb's theorem and its pointwise and uniform forms.
- `PaperLib.Logic.Arithmetic.robinsonQ_subset_reflexiveQ`, `PaperLib.Logic.Arithmetic.computablePred_reflexiveQ`, `PaperLib.Logic.Arithmetic.reflexiveQ_trueInNat`, `PaperLib.Logic.Arithmetic.consistent_reflexiveQ`, `PaperLib.Logic.Arithmetic.isSigma1_reflexiveQProv`, `PaperLib.Logic.Arithmetic.reflexiveQProv_trueInNat`, `PaperLib.Logic.Arithmetic.uniformHBL_reflexiveQ`: full verification of `(reflexiveQ, reflexiveQProv)`.

**Sources**: [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*; [Löb 1955](https://doi.org/10.2307/2266895), *Solution of a problem of Leon Henkin*


### Classical First-Order Natural Deduction and Proof Trees for Arithmetic

`PaperLib.Logic.Arithmetic.NaturalDeduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/NaturalDeduction.lean) · 41 public theorems · 5 definitions · 859 lines

This module develops classical first-order natural deduction (`Derivable`, `Provable`, `Consistent`) over `ArithFormula`, proves derived classical propositional, quantifier, and equality congruence rules, establishes soundness and consistency with respect to the standard model `ℕ`, and proves equivalence with decidable finite proof-tree verification (`ProofTree`, `checkProofTree`) under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.Arithmetic.Derivable`, `PaperLib.Logic.Arithmetic.Provable`, `PaperLib.Logic.Arithmetic.Consistent`: classical first-order natural deduction, sentence provability, and consistency.
- `PaperLib.Logic.Arithmetic.ProofTree`, `PaperLib.Logic.Arithmetic.checkProofTree`: finite untyped proof trees and decidable proof-tree typechecking.

**Main results**

- `PaperLib.Logic.Arithmetic.Derivable.sound`, `PaperLib.Logic.Arithmetic.Provable.sound`, `PaperLib.Logic.Arithmetic.consistent_of_trueInNat`: standard-model soundness and consistency.
- `PaperLib.Logic.Arithmetic.derivable_iff_exists_proofTree`, `PaperLib.Logic.Arithmetic.provable_iff_exists_proofTree`: equivalence between `Derivable` / `Provable` and finite checked `ProofTree`s.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### Induction and Collection Hierarchy and Ackermann–Péter Totality in $\mathrm{I}\Sigma_2$

`PaperLib.Logic.Arithmetic.ParsonsISigma1Ackermann.ArithmeticHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/ParsonsISigma1Ackermann/ArithmeticHierarchy.lean) · 51 public theorems · 24 definitions · 1,360 lines

Develops the induction and collection hierarchy over `FirstOrder.Language.arithmetic` and proves totality of the Ackermann–Péter function in $\mathrm{I}\Sigma_2$ under standard Lean axioms:

1. **Induction and collection schemas**: `sigmaInductionSchema`, `piInductionSchema`, `iSigmaTheory`, `iPiTheory`, `collectionSentence`, `sigmaCollectionSchema`, `bSigmaTheory`, dual induction ($\mathrm{I}\Sigma_n \leftrightarrow \mathrm{I}\Pi_n$), $\mathrm{I}\Sigma_n \models \mathrm{B}\Sigma_n$ ($n \ge 1$), Hájek–Pudlák $\mathrm{B}\Sigma_2 \models \mathrm{I}\Sigma_1$, exponentiation in $\mathrm{I}\Sigma_1$, syntactic schema inclusions $\mathrm{I}\Delta_0 \subseteq \mathrm{B}\Sigma_1$, $\mathrm{I}\Sigma_1 \subseteq \mathrm{B}\Sigma_2 \models \mathrm{I}\Sigma_1$, $\mathrm{I}\Sigma_2 \models \mathrm{B}\Sigma_2$, and semantic separation $\mathrm{I}\Delta_0 \not\models \mathrm{I}\Sigma_1$.
2. **Ackermann–Péter totality in $\mathrm{I}\Sigma_2$**: `ackTraceFormula`, `ackGraphFormula`, `existsUnique_ackGraphFormula_of_models_iSigma2`, `ackGraphFormula_nat_iff`, `ackTotalSentence`, `ackDiagTotalSentence`, and `hilbertProves_ackDiagTotalSentence_iSigma2`.

**Public declarations** (extracted from source; the module docstring lists none)

`sigmaInductionSchema`, `sigmaInductionSchema_def`, `mem_sigmaInductionSchema_iff`, `piInductionSchema`, `piInductionSchema_def`, `mem_piInductionSchema_iff`, `iSigmaTheory`, `iSigmaTheory_def`, `mem_iSigmaTheory_iff`, `models_iSigmaTheory_iff`, `iPiTheory`, `iPiTheory_def`, `mem_iPiTheory_iff`, `models_iPiTheory_iff`, `sigmaInductionSchema_zero`, `sigmaInductionSchema_one`, `iSigmaTheory_zero`, `iSigmaTheory_one`, `sigmaInductionSchema_mono`, `iSigmaTheory_mono`, `iSigmaTheory_subset_peanoTheory`, `nat_models_iSigmaTheory`, `collectionSentence`, `collectionSentence_def`, `realize_collectionSentence`, `sigmaCollectionSchema`, `sigmaCollectionSchema_def`, `mem_sigmaCollectionSchema_iff`, `bSigmaTheory`, `bSigmaTheory_def`, `mem_bSigmaTheory_iff`, `models_bSigmaTheory_iff`, `iDelta0Theory_subset_bSigmaTheory`, `sigmaCollectionSchema_mono`, `bSigmaTheory_mono`, `iDelta0Theory_ne_bSigmaTheory_one`, `iSigma1Theory_ne_bSigmaTheory_two`, `models_iSigmaTheory_iff_models_iPiTheory`, `exists_normalForm_of_iDelta0`, `pi1CollectionSchema` …

**Literature-linked results**

- *theorem, exact match* — Induction/collection fragments of Peano arithmetic: ISigma_n &lt;-> IPi_n, ISigma_n |= BSigma_n, BSigma_2 |= ISigma_1, totality of exponentiation in ISigma_1, and separation of IDelta_0 from ISigma_1. (7 declarations; Paris & Kirby 1978; Hájek & Pudlák 1993; Kaye 1991)
- *theorem, exact match* — Sigma_1 graph definition and provable totality of the Ackermann-Peter function in ISigma_2. (4 declarations; Hájek & Pudlák 1993; Parsons 1970)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Paris & Kirby 1978](https://doi.org/10.1016/s0049-237x(08)72003-2), *∑n-Collection Schemas in Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Sieg 1985](https://doi.org/10.1016/0168-0072(85)90030-2), *Fragments of arithmetic*; [Parsons 1970](https://doi.org/10.1016/s0049-237x(08)70771-7), *On a Number Theoretic Choice Schema and its Relation to Induction*


### System $\mathsf{T}_0$ Dialectica Interpretation for First-Order Arithmetic

`PaperLib.Logic.Arithmetic.ParsonsISigma1Ackermann.DialecticaSystemT0` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/ParsonsISigma1Ackermann/DialecticaSystemT0.lean) · 39 public theorems · 32 definitions · 1,362 lines

Develops Gödel's Dialectica functional interpretation of `FirstOrder.Language.arithmetic` into System $\mathsf{T}_0$ (`DType`, `IsT0Def`, `arithDialMat`, `ArithDValid`) and proves soundness for full Hilbert-style first-order derivations (`arithDValid_of_provable`), modus ponens, universal generalization, and bounded minimization under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`DType`, `DType.eval`, `dArrowBase`, `dArrow`, `dApplyBase`, `dCurryBase`, `dApply`, `dCurry`, `dApply_dCurry`, `envHd`, `envTl`, `dCtxApp`, `dSplitRest`, `dSplitVal`, `IsT0Def`, `isT0Def_of_eq`, `isT0Def_weaken`, `isT0Def_lift`, `isT0Def_dVal`, `isT0Def_dApplyBase`, `isT0Def_dApply`, `isT0Def_dCurryBase`, `isT0Def_dCurry`, `isT0Def_rec0Nat`, `isT0Def_succ`, `isT0Def_cast`, `dFinCtx`, `dEnvToFin`, `isT0Def_pair`, `isT0Def_fst`, `isT0Def_snd`, `isT0Def_finVar`, `isT0Def_const`, `b2n`, `isT0Def_bNot`, `isT0Def_bOr`, `isT0Def_le`, `isT0Def_eq`, `boundedMin`, `boundedMin_le` …

**Literature-linked results**

- *theorem, narrower than source* — Finite-type functional hierarchy, System T_0 definability, bounded minimization, and Dialectica matrix for first-order arithmetic. (5 declarations; Gödel 1958; Kohlenbach 2008; Handbook of Proof Theory 1998)
- *theorem, exact match* — Soundness of Hilbert-style first-order arithmetic under the System T_0 Dialectica interpretation. (4 declarations; Gödel 1958; Kohlenbach 2008; Sieg 1985)

**Sources**: [Gödel 1958](https://doi.org/10.1111/j.1746-8361.1958.tb01464.x), *Über eine bisher noch nicht benützte Erweiterung des finiten Standpunktes*; [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; [Handbook of Proof Theory 1998](https://doi.org/10.1016/s0049-237x(98)x8014-6), *Handbook of Proof Theory*; [Parsons 1970](https://doi.org/10.1016/s0049-237x(08)70771-7), *On a Number Theoretic Choice Schema and its Relation to Induction*; [Sieg 1985](https://doi.org/10.1016/0168-0072(85)90030-2), *Fragments of arithmetic*


### Parsons' Theorem for $\mathrm{I}\Sigma_1$ and Ackermann Separation from $\mathrm{I}\Sigma_2$

`PaperLib.Logic.Arithmetic.ParsonsISigma1Ackermann.ParsonsAckermann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/ParsonsISigma1Ackermann/ParsonsAckermann.lean) · 4 public theorems · 18 definitions · 1,040 lines

Combines the System $\mathsf{T}_0$ Dialectica interpretation (`DialecticaSystemT0`), Friedman's $\Pi^0_2$-conservativity of $\mathrm{B}\Sigma_2$ (`SystemT0Conservativity`), and Ackermann–Péter totality in $\mathrm{I}\Sigma_2$ (`ArithmeticHierarchy`) under standard Lean axioms to prove:

- `Logic.ParsonsGLDialectica.parsons_iSigma1_pi2_primitiveRecursive`: every $\Pi^0_2$ sentence provable in $\mathrm{I}\Sigma_1$ is witnessed by a primitive recursive System $\mathsf{T}_0$ term.
- `Logic.ParsonsGLDialectica.parsons_bSigma2_pi2_primitiveRecursive`: the corresponding primitive recursive witness extraction theorem for $\mathrm{B}\Sigma_2$.
- `Logic.ParsonsGLDialectica.ackermannFunction_outgrows_primrec_iSigma2`: the diagonal Ackermann–Péter function is provably total in $\mathrm{I}\Sigma_2$, eventually dominates every primitive recursive function, and is not provably total in $\mathrm{I}\Sigma_1$.
- `Logic.ParsonsGLDialectica.parsons_nonvacuity_succ_witness`: concrete non-vacuity witness.

**Public declarations** (extracted from source; the module docstring lists none)

`parsons_iSigma1_pi2_primitiveRecursive`, `parsons_bSigma2_pi2_primitiveRecursive`, `ackermannFunction_outgrows_primrec_iSigma2`, `parsons_nonvacuity_succ_witness`

**Literature-linked results**

- *theorem, exact match* — Parsons' theorem for ISigma_1 and BSigma_2 via System T_0 Dialectica witness extraction, and independence of Ackermann totality from ISigma_1 vs provability in ISigma_2. (4 declarations; Parsons 1970; Sieg 1985; Hájek & Pudlák 1993)

**Sources**: [Parsons 1970](https://doi.org/10.1016/s0049-237x(08)70771-7), *On a Number Theoretic Choice Schema and its Relation to Induction*; [Sieg 1985](https://doi.org/10.1016/0168-0072(85)90030-2), *Fragments of arithmetic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Handbook of Proof Theory 1998](https://doi.org/10.1016/s0049-237x(98)x8014-6), *Handbook of Proof Theory*


### System $\mathsf{T}_0$ Normalization and Friedman's $\Pi^0_2$-Conservativity of

`PaperLib.Logic.Arithmetic.ParsonsISigma1Ackermann.SystemT0Conservativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/ParsonsISigma1Ackermann/SystemT0Conservativity.lean) · 16 public theorems · 38 definitions · 1,053 lines

$\mathrm{B}\Sigma_2$

**Public declarations** (extracted from source; the module docstring lists none)

`T0Type`, `T0Type.eval`, `T0Var`, `T0Term`, `T0Env`, `envEmpty`, `envEmpty_def`, `T0Var.eval`, `T0Term.eval`, `T0Var.eval_vz`, `T0Var.eval_vs`, `T0Term.eval_var`, `T0Term.eval_zero`, `T0Term.eval_succ`, `T0Term.eval_lam`, `T0Term.eval_app`, `T0Term.eval_rec0`, `T0Ren`, `t0RenWk`, `t0RenEnv`, `t0RenEnv_cons_vs`, `t0RenEnv_wk`, `T0Term.ren`, `eval_renTerm`, `T0Term.subst0`, `T0BetaStep`, `T0BetaStep.eval_eq`, `isNormalAux`, `IsNeutral`, `IsBetaNormal`, `t0_beta_normalization`, `primrec_eval_of_t0Term`, `friedman_bSigma2_equiv_iSigma1_pi2Conserv`

**Literature-linked results**

- *theorem, exact match* — Beta normalization of System T_0 (recursor restricted to N) and extraction of primitive recursive N -> N functions. (4 declarations; Gödel 1958; Kohlenbach 2008; Handbook of Proof Theory 1998)
- *theorem, exact match* — Friedman's Pi^0_2-conservativity theorem: BSigma_2 proves the same Pi^0_2 sentences as ISigma_1. (1 declaration; Sieg 1985; Hájek & Pudlák 1993)

**Sources**: [Gödel 1958](https://doi.org/10.1111/j.1746-8361.1958.tb01464.x), *Über eine bisher noch nicht benützte Erweiterung des finiten Standpunktes*; [Sieg 1985](https://doi.org/10.1016/0168-0072(85)90030-2), *Fragments of arithmetic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; [Handbook of Proof Theory 1998](https://doi.org/10.1016/s0049-237x(98)x8014-6), *Handbook of Proof Theory*


### Primitive Recursive Proof Checking and Recursive Enumerability of Provability

`PaperLib.Logic.Arithmetic.ProofEnumeration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/ProofEnumeration.lean) · 4 public theorems · 37 definitions · 1,458 lines

This module constructs a total Gödel-number decoder and primitive recursive proof checker `checkProofNat` for first-order arithmetic natural-deduction proof trees (`ProofTree`), proves its exact soundness and completeness with respect to `Provable`, and deduces that `Provable T` is recursively enumerable (`REPred`) whenever `T : Set ArithSentence` is recursively enumerable (and uniformly across primitive recursively decidable theory families).

**Main definitions**

- `PaperLib.Logic.Arithmetic.packSummary`, `PaperLib.Logic.Arithmetic.summaryAxCodes`, `PaperLib.Logic.Arithmetic.summaryArity`, `PaperLib.Logic.Arithmetic.summaryCtxCodes`, `PaperLib.Logic.Arithmetic.summaryConclusion`: natural-number packing and projections for checked proof-tree summaries `(axCodes, n, Γc, φc)`.
- `PaperLib.Logic.Arithmetic.checkProofNat`: total natural-number proof checker returning `0` on invalid codes and a positive packed summary on valid proof codes.

**Main results**

- `PaperLib.Logic.Arithmetic.primrec_checkProofNat`: `checkProofNat` is primitive recursive.
- `PaperLib.Logic.Arithmetic.provable_iff_exists_checkProofNat`: `T ⊢ φ` holds iff there exist a proof code `k : ℕ` and encoded axiom list `axCodes` accepted by `checkProofNat` whose decoded sentences lie in `T`.
- `PaperLib.Logic.Arithmetic.rePred_provable`: `REPred (· ∈ T) → REPred (Provable T)`.
- `PaperLib.Logic.Arithmetic.rePred_provable_boolFamily`: uniform `REPred` of provability across any primitive recursively decidable family `B : ℕ → ArithSentence → Bool`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*


### Arithmetical Representability of Recursive and Recursively Enumerable Relations

`PaperLib.Logic.Arithmetic.Representability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/Representability.lean) · 7 public theorems · 3 definitions · 812 lines

This module proves Kleene normal form and positive `Σ₁`-representability of recursively enumerable predicates on `ℕ` and `ℕ × ℕ` in arbitrary extensions `T ⊇ robinsonQ`, Rosser strong numeralwise `Σ₁`-representability of computable predicates in `T ⊇ robinsonQ`, and functional representability of computable functions `f : ℕ → ℕ` in `T ⊇ robinsonQ`.

**Main definitions**

- `PaperLib.Logic.Arithmetic.RepresentsPred`, `PaperLib.Logic.Arithmetic.RepresentsPred2`: strong numeralwise representability of unary and binary predicates in `T`.
- `PaperLib.Logic.Arithmetic.FuncRepresents`: functional representability of `f : ℕ → ℕ` in `T`.

**Main results**

- `PaperLib.Logic.Arithmetic.rePred_delta0_matrix`, `PaperLib.Logic.Arithmetic.rePred_sigma1_representable`, `PaperLib.Logic.Arithmetic.rePred2_sigma1_representable`: Kleene normal form and positive `Σ₁`-representability of `REPred` in every `T ⊇ robinsonQ`.
- `PaperLib.Logic.Arithmetic.derivable_of_succ_le_numeral`: bounded case elimination below a standard numeral in `T ⊇ robinsonQ`.
- `PaperLib.Logic.Arithmetic.computablePred_representable`, `PaperLib.Logic.Arithmetic.computablePred2_representable`: strong numeralwise `Σ₁` representability of every `ComputablePred` in every `T ⊇ robinsonQ` via Rosser's trick.
- `PaperLib.Logic.Arithmetic.computable_funcRepresentable`: functional representability of every `Computable` function `f : ℕ → ℕ` in every `T ⊇ robinsonQ`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Rosser 1936](https://doi.org/10.2307/2269028), *Extensions of some theorems of Gödel and Church*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### Robinson's `Q`, the Bounded Arithmetic Hierarchy, Induction–Collection, and Overspill

`PaperLib.Logic.Arithmetic.RobinsonPeanoHierarchy.SigmaInductionOverspill` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/RobinsonPeanoHierarchy/SigmaInductionOverspill.lean) · 107 public theorems · 38 definitions · 1,391 lines

Foundational model theory and proof-theoretic hierarchy of first-order arithmetic in `{0, 1, +, *, ≤}` (with successor `S x = x + 1`) under standard Lean axioms:

- Syntax (`ArithTerm`, `ArithFormula`) and Kleene–Mostowski ranks (`sigmaRank`, `piRank`, `arithHierarchyRank`, `IsDelta0`, `IsSigma`, `IsPi`).
- Robinson's `Q` (`IsRobinsonQ`), `PA⁻` (`IsOrderedArithmetic`) over canonical `[Zero M] [One M] [Add M] [Mul M] [LE M]` carriers, initial end-extension `numeral : ℕ → M`, `Δ₀`/`Σ₁`/`Π₁` absoluteness, and `Σ₁`-completeness of `Q`.
- `IΣₙ`, `IΠₙ`, `LΣₙ`, `BΣₙ` (`SatisfiesISigma`, `SatisfiesIPi`, `SatisfiesLSigma`, `SatisfiesBSigma`), `IΣₙ ↔ IΠₙ ↔ LΣₙ`, and Parsons–Paris–Kirby `IΣ_{n+1} ⇒ BΣ_{n+1} ⇒ IΣₙ`.
- Proper cuts (`IsProperCut`, `standardCut`), Robinson's overspill and underspill (`robinsonOverspill_nonstandardCut`, `robinsonUnderspill_nonstandardCut`).
- Hyperfilter ultrapower `NonstandardNat`, Łoś's theorem (`los_theorem_nonstandardNat`), elementary equivalence with `ℕ`, full `IΣₙ`/`BΣₙ`, proper standard cut (`nonstandardOmega`), and concrete non-vacuity witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`ArithTerm`, `ArithFormula`, `sigmaRank`, `piRank`, `arithHierarchyRank`, `IsDelta0`, `IsSigma`, `IsPi`, `arithHierarchyRank_def`, `isDelta0_iff`, `isSigma_iff`, `isPi_iff`, `sigmaRank_eq`, `piRank_eq`, `sigmaRank_le`, `piRank_le`, `sigmaRank_neg`, `piRank_neg`, `sigmaRank_conj`, `piRank_conj`, `sigmaRank_disj`, `piRank_disj`, `sigmaRank_imp`, `piRank_imp`, `sigmaRank_bEx`, `piRank_bEx`, `sigmaRank_bAll`, `piRank_bAll`, `sigmaRank_ex`, `piRank_ex`, `sigmaRank_all`, `piRank_all`, `sigmaRank_le_piRank_succ`, `piRank_le_sigmaRank_succ`, `sigmaRank_eq_zero_iff_piRank_eq_zero`, `isDelta0_iff_piRank_zero`, `isDelta0_iff_arithHierarchyRank_zero`, `isSigma_mono`, `isPi_mono`, `isSigma_of_isPi` …

**Literature-linked results**

- *theorem, exact match* — Arithmetic hierarchy ranks (Delta_0, Sigma_n, Pi_n), Robinson's arithmetic Q, and weak ordered arithmetic PA^-. (7 declarations; Hájek & Pudlák 1993; Kaye 1991; Odifreddi 1989)
- *theorem, exact match* — Sigma_1-completeness of Robinson's Q, equivalence ISigma_n &lt;-> IPi_n &lt;-> LSigma_n, and Robinson's overspill and underspill lemmas for proper cuts. (5 declarations; Kaye 1991; Hájek & Pudlák 1993; Paris & Kirby 1978)
- *theorem, exact match* — Nonstandard ultrapower model of arithmetic, Los's theorem, elementary equivalence with N, and properness of the standard cut. (4 declarations; Kaye 1991; Shoenfield 1967; Tent & Ziegler 2012)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Paris & Kirby 1978](https://doi.org/10.1016/s0049-237x(08)72003-2), *∑n-Collection Schemas in Arithmetic*; [Shoenfield 1967](https://openalex.org/W2977904728), *Mathematical logic*; [Odifreddi 1989](https://doi.org/10.2307/2274492), *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Robinson Arithmetic `Q`, `Δ₀`-Completeness, and `Σ₁`-Completeness

`PaperLib.Logic.Arithmetic.RobinsonQ` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/RobinsonQ.lean) · 39 public theorems · 14 definitions · 816 lines

This module defines the finite axiom system of Robinson arithmetic `Q` (`robinsonQ`) over first-order arithmetic `{0, S, +, *, ≤}`, proves its soundness and consistency in the standard model `ℕ`, establishes ground term evaluation and numeral comparison derivations in arbitrary extensions `T ⊇ robinsonQ`, defines syntactic `Δ₀` (`IsDelta0`) and `Σ₁` (`IsSigma1`) formula hierarchies, and proves full `Δ₀`-completeness (both positive and negative) and `Σ₁`-completeness for every theory extending `robinsonQ`.

**Main definitions**

- `PaperLib.Logic.Arithmetic.qSuccNeZero` through `PaperLib.Logic.Arithmetic.qDichotomy`: the ten closed axioms of Robinson arithmetic `Q` with order.
- `PaperLib.Logic.Arithmetic.robinsonQList`, `PaperLib.Logic.Arithmetic.robinsonQ`: Robinson arithmetic `Q` as a finite list and as a theory `Set ArithSentence`.
- `PaperLib.Logic.Arithmetic.IsDelta0`, `PaperLib.Logic.Arithmetic.IsSigma1`: syntactic `Δ₀` (bounded-quantifier) and `Σ₁` formula classes.

**Main results**

- `PaperLib.Logic.Arithmetic.robinsonQ_trueInNat`, `PaperLib.Logic.Arithmetic.consistent_robinsonQ`: standard-model soundness and consistency of Robinson arithmetic `Q`.
- `PaperLib.Logic.Arithmetic.derivable_eval_term`, `PaperLib.Logic.Arithmetic.derivable_numeral_ne`, `PaperLib.Logic.Arithmetic.derivable_numeral_le`, `PaperLib.Logic.Arithmetic.derivable_numeral_not_le`, `PaperLib.Logic.Arithmetic.derivable_bAll_numeral`: numeral evaluation and bounded universal introduction in `T ⊇ robinsonQ`.
- `PaperLib.Logic.Arithmetic.delta0_complete`: `Δ₀`-completeness (positive and negative) for every theory `T ⊇ robinsonQ`.
- `PaperLib.Logic.Arithmetic.sigma1_complete`: `Σ₁`-completeness for every theory `T ⊇ robinsonQ`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


