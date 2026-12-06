# Arithmetic

Area `PaperLib.ModelTheory.Arithmetic` of DeepMind's PaperLib: 41 modules, 1,724 public theorems, 549 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArithmetizedCoding` | 50 | Arithmetized Coding, $\mathsf{PA}$-Provable Representability, and Parametric Diagonalization |
| `ArithmetizedCompleteness` | 4 | Arithmetized Completeness Theorem and End Extensions Refuting $\mathrm{Con}(\mathsf{PA})$ |
| `AxiomCoding` | 26 | Primitive-Recursive Coding of Logical Axioms and Peano Arithmetic Axioms |
| `CongruenceSemilinear` | 30 | Congruence Rays, Semilinear Projection Closure, and Frobenius Coin Semigroups |
| `CooperQE` | 88 | Cooper Quantifier Elimination and Discrete Multivariate Summation |
| `DisjointSemilinear` | 15 | Disjoint Proper Linear Decompositions of Semilinear Sets |
| `EndExtension` | 125 | End Extensions, Cofinal Embeddings, and Bounded-Quantifier Persistence |
| `FirstOrderProof` | 53 | Hilbert-Style First-Order Proof Calculus, Soundness, and Gödel's Completeness Theorem |
| `GalaxyOrder` | 63 | Archimedean Galaxies and Henkin's Countable Order-Type Theorem |
| `GodelCoding` | 42 | Gödel Numbering, Quine–Tarski Substitution, and $\Sigma_1$-Representability in Arithmetic |
| `GodelIncompleteness` | 27 | Semantic Independence, Tarski's Theorem, and Gödel's First Incompleteness Theorem |
| `HybridLinear` | 70 | Hybrid Linear Sets and Integer Linear Systems |
| `LindenbaumCompletion` | 30 | Definable Greedy Lindenbaum Completion and Pair-Vector Coding in $\mathsf{PA}$ |
| `LinearArithmetic` | 93 | Shoenfield's First-Order Linear Arithmetic with Predecessor |
| `LobIncompleteness` | 14 | HBL Derivability Condition 3, Löb's Theorem, and Gödel's Second Incompleteness Theorem |
| `NonstandardModel` | 43 | Nonstandard Models of Arithmetic, Ultrapowers, and Henkin's Order-Type Theorem |
| `NumeralEval` | 11 | Internalized Numeral Arithmetic and Closed-Term Evaluation |
| `OmegaConsistency` | 27 | $\omega$-Consistency, $\Pi_3$-Soundness, and Kreisel's False $\Sigma_3$ Sentence |
| `OpenInduction` | 18 | Shoenfield's Theorems on Open Induction and Linear Arithmetic |
| `ParametricCounting` | 9 | Parametric Presburger Counting and Woods' Theorem |
| `PartialTruth` | 10 | Bounded-Rank Formula Recognition and Partial Truth in $\mathsf{PA}$ |
| `PeanoTheory` | 52 | First-Order Peano Arithmetic $\mathsf{PA}$, Definable Extremal Principles, and Overspill |
| `PresburgerDecidability` | 36 | Decidability of Presburger Arithmetic and Executable Evaluation on `ℕ` |
| `PresburgerQE` | 68 | Cooper Quantifier Elimination and Completeness for Ordered Presburger Arithmetic |
| `PresburgerTheory` | 93 | Ordered Presburger Arithmetic, Modular Residues, and Semilinear Definability |
| `Provability` | 75 | Arithmetized Provability, Exactness over `ℕ`, and HBL Conditions 1 & 2 |
| `ProvabilityDeduction` | 17 | Arithmetized Deduction Theorem and Consistency-Refutability Equivalence |
| `Representability` | 10 | First-Order Arithmetic and $\Sigma_1$-Representability of R.E. Predicates |
| `RobinsonDiagonal` | 32 | Diagonalization in Weak Arithmetic, $\Sigma_1$ Normal Form, and Parameterized Provability |
| `RobinsonSemiring` | 75 | Discrete Ordered Semirings, Robinson's Base Theory $\mathsf{PA}^-$, and Kaye's Semiring |
| `SemilinearFiber` | 24 | Ultimately Periodic Sets, Minimal Periods, and Semilinear Fiber Periodicity |
| `SemiringLanguage` | 146 | First-Order Languages of Semirings and Ordered Arithmetic |
| `Sigma1Completeness` | 6 | Formalized $\Delta_0$- and $\Sigma_1$-Completeness in Peano Arithmetic |
| `SkolemClosure` | 38 | Definable Skolem Closure, Prime Models, and Superminimal Extensions in Arithmetic |
| `StandardCutNeutrality` | 11 | The Standard Cut and Kanovei's Neutrality Theorem in Models of Peano Arithmetic |
| `SubstCoding` | 38 | Explicit $\Sigma_1$ Numeral-Coding and Variable-Substitution Predicates |
| `SubstNumVec` | 44 | Iterated Numeral-Vector Substitution and Bound-Variable Transfer in $\mathsf{PA}$ |
| `SyntaxCoding` | 49 | Primitive-Recursive Syntax Coding for First-Order Arithmetic Proofs |
| `SyntaxDecoding` | 7 | Total Structural Decoding of Arithmetized Syntax Codes |
| `TermEvaluation` | 10 | Beta-Coded Assignments and Internalized Term Evaluation in $\mathsf{PA}$ |
| `WeakTheories` | 45 | Weak Arithmetics: $\mathrm{IOpen}$, $\mathsf{Q} + \mathrm{I}\Delta_0$, and Binary $\mathsf{Exp}$ |

### Arithmetized Coding, $\mathsf{PA}$-Provable Representability, and Parametric Diagonalization

`PaperLib.ModelTheory.Arithmetic.ArithmetizedCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/ArithmetizedCoding.lean) · 50 public theorems · 9 definitions · 1,481 lines

This module upgrades `PaperLib.ModelTheory.Arithmetic.GodelCoding` from semantic (`ℕ`) representability to $\mathsf{PA}$-provable representability across every model `M ⊨ peanoTheory`. It proves Euclidean division, bijectivity of Cantor pairing `pairFormula`, functionality of Gödel's $\beta$-function `betaFormula`, Bézout's identity, Euclid's lemma, the Chinese Remainder Theorem, and Gödel's $\beta$-sequence-extension lemma inside every compatible model `M ⊨ peanoTheory`. From these foundations it establishes $\mathsf{PA}$-provably total functional $\Sigma_1$-representability of all primitive recursive functions (`Primrec`), strong $\Sigma_1$-representability of primitive recursive and computable predicates (`PrimrecPred`, `ComputablePred`), the $\mathsf{PA}$-provable 0-ary and parametric 1-ary Gödel–Carnap Diagonal Lemmas (including $\Sigma_1$-preserving forms), and explicit provably functional formulas for syntactic code operations.

**Main declarations**

- `existsUnique_divMod_of_models_peanoTheory`, `existsUnique_pairFormula_of_models_peanoTheory`, `existsUnique_unpair_of_models_peanoTheory`, `existsUnique_betaFormula_of_models_peanoTheory`, `exists_betaFormula_base_of_models_peanoTheory`, `exists_betaFormula_extend_of_models_peanoTheory`: Euclidean division, Cantor pairing bijectivity, $\beta$-totality, and $\beta$-sequence extension in every `M ⊨ peanoTheory`.
- `IsProvablyFunctional`, `isProvablyFunctional_def`, `isProvablyFunctional_iff`, `IsProvablyFunctional.existsUnique`, `isProvablyFunctional_succ`, `not_isProvablyFunctional_top`, `exists_isOrderSigma1_provablyFunctional_of_natPrimrec`, `exists_isOrderSigma1_provablyFunctional_of_primrec`, `realize_provablyFunctional_natCast_iff`, `exists_isOrderSigma1_strong_of_primrecPred`, `exists_isOrderSigma1_strong_of_primrecRel`, `exists_isOrderSigma1_strong_of_computablePred`, `exists_isOrderSigma1_strong_of_computablePred₂`: provably functional $\Sigma_1$-representability of `Primrec` and strong representability.
- `substSecondNumeral`, `subSecondCode`, `diagSub1`, `exists_pa_diagonal_fixedPoint`, `exists_pa_diagonal_fixedPoint_isOrderSigma1`, `exists_pa_diagonal_fixedPoint₁`, `exists_pa_diagonal_fixedPoint₁_isOrderSigma1`: second-variable numeral substitution and $\mathsf{PA}$-provable 0-ary and parametric 1-ary Gödel–Carnap Diagonal Lemmas.
- `negCodeFormula`, `impCodeFormula`, `encodeNumeralFormula`, `subCodeFormula`: explicit $\Delta_0$ and $\Sigma_1$ provably functional formulas for syntactic code operations.

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Feferman 1960](https://doi.org/10.4064/fm-49-1-35-92), *Arithmetization of metamathematics in a general setting*; [Rosser 1936](https://doi.org/10.2307/2269028), *Extensions of some theorems of Gödel and Church*; [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*


### Arithmetized Completeness Theorem and End Extensions Refuting $\mathrm{Con}(\mathsf{PA})$

`PaperLib.ModelTheory.Arithmetic.ArithmetizedCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/ArithmetizedCompleteness.lean) · 4 public theorems · 19 definitions · 1,435 lines

This module proves the Hilbert–Bernays–Feferman–Kaye Arithmetized Completeness Theorem in end-extension form: given any arithmetical theory presentation `P : ArithTheoryPresentation` extending `peanoTheory` (`peanoTheory ⊆ P.theory`) and any model `M ⊨ peanoTheory` satisfying `M ⊨ P.conSentence`, the parameter-definable Skolem Henkin quotient of the greedy Lindenbaum completion `P.MemLindenbaum` inside `M` yields a model `N ⊨ P.theory` in the same universe together with a `Language.arithmetic` end extension `f : M ↪[Language.arithmetic] N`. Combining this with internalized Gödel's Second Incompleteness Theorem (`peanoPresentation.addSentence (∼peanoPresentation.conSentence)`) yields end extensions (and proper end extensions whenever `M ⊨ peanoPresentation.conSentence`, in particular for `M = ℕ`) of models of `peanoTheory` that refute `peanoPresentation.conSentence`.

**Main declarations**

- `FirstOrder.Arithmetic.ArithTheoryPresentation.exists_endExtension_models_of_conSentence`: if `peanoTheory ⊆ P.theory` and `M ⊨ peanoTheory` satisfies `M ⊨ P.conSentence`, then `M` admits a `Language.arithmetic` end extension `f : M ↪[Language.arithmetic] N` into a model `N ⊨ P.theory` in the same universe.
- `FirstOrder.Arithmetic.exists_endExtension_models_peanoTheory_not_conSentence`: every model `M ⊨ peanoTheory` admits an end extension `f : M ↪[Language.arithmetic] N` into a model `N ⊨ peanoTheory` refuting `peanoPresentation.conSentence`.
- `FirstOrder.Arithmetic.exists_properEndExtension_models_peanoTheory_not_conSentence`: every model `M ⊨ peanoTheory` satisfying `M ⊨ peanoPresentation.conSentence` admits a proper end extension `f : M ↪[Language.arithmetic] N` into a model `N ⊨ peanoTheory` refuting `peanoPresentation.conSentence`.
- `FirstOrder.Arithmetic.exists_nat_properEndExtension_not_conSentence`: specialization to the standard model `ℕ` yielding a proper end extension of `ℕ` (a nonstandard model of `peanoTheory`) refuting `peanoPresentation.conSentence`.

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Feferman 1960](https://doi.org/10.4064/fm-49-1-35-92), *Arithmetization of metamathematics in a general setting*; [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*


### Primitive-Recursive Coding of Logical Axioms and Peano Arithmetic Axioms

`PaperLib.ModelTheory.Arithmetic.AxiomCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/AxiomCoding.lean) · 26 public theorems · 13 definitions · 1,142 lines

This module proves that the Gödel-code recognizers `IsLogicalAxiomCode` (for Hilbert logical axioms `IsLogicalAxiom` in `Language.arithmetic`) and `IsPeanoAxiomCode` (for `peanoTheory` axioms) are primitive recursive, and exports their strong `IsOrderSigma1` arithmetical representations.

**Main declarations**

- `FirstOrder.Arithmetic.IsLogicalAxiomCode`, `FirstOrder.Arithmetic.primrecRel_isLogicalAxiomCode`: exact binary primitive-recursive recognizer for Hilbert logical axioms of arity `k` in `Language.arithmetic`.
- `FirstOrder.Arithmetic.IsPeanoAxiomCode`, `FirstOrder.Arithmetic.primrecPred_isPeanoAxiomCode`: exact unary primitive-recursive recognizer for `peanoTheory` axioms.
- `FirstOrder.Arithmetic.logicalAxiomFormula`, `FirstOrder.Arithmetic.peanoAxiomFormula`, `FirstOrder.Arithmetic.shiftFormulaCodeFormula`, `FirstOrder.Arithmetic.weakenZeroCodeFormula`: canonical `IsOrderSigma1` formulas in `Language.arithmetic` representing logical axioms, `peanoTheory` axioms, `shiftFormulaCode`, and `weakenZeroCode`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Feferman 1960](https://doi.org/10.4064/fm-49-1-35-92), *Arithmetization of metamathematics in a general setting*


### Congruence Rays, Semilinear Projection Closure, and Frobenius Coin Semigroups

`PaperLib.ModelTheory.Arithmetic.CongruenceSemilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/CongruenceSemilinear.lean) · 30 public theorems · 9 definitions · 772 lines

Flags: 3 formalization caveats

This module constructs explicit `Presburger.LinearSetRep ℕ` and `Presburger.HybridLinearRep ℕ` representations for univariate congruence-inequality solution sets over `ℕ`, proves Boolean and `Fin.snoc`-projection closure of semilinear sets together with semilinearity of quantifier-free Presburger formulas (`IntQFFormula` and `CooperFormula`) over `ℕ`, and analyzes the two-coin Frobenius semigroup `frobeniusCoinSet a b` via hybrid linear representations and Cooper quantifier elimination.

**Main definitions**

- `PaperLib.ModelTheory.Arithmetic.congrRayBase`, `PaperLib.ModelTheory.Arithmetic.congrRayLinearSetRep`, `PaperLib.ModelTheory.Arithmetic.congrModSolutionsHybridRep`: explicit linear and hybrid linear representations of `{x : ℕ | k ≤ x ∧ m ∣ x - r}` and `{x : ℕ | k ≤ x ∧ m ∣ a * x + c}` (with `_def`, `_base`, `_periods` lemmas).
- `PaperLib.ModelTheory.Arithmetic.frobeniusCoinSet`, `PaperLib.ModelTheory.Arithmetic.frobeniusThreeFiveHybridRep`, `PaperLib.ModelTheory.Arithmetic.intPresExNonneg`, `PaperLib.ModelTheory.Arithmetic.frobeniusCoinIntPresFormula`, `PaperLib.ModelTheory.Arithmetic.frobeniusCoinCooperFormula`: the two-coin Frobenius semigroup, its explicit `(3, 5)` hybrid representation, and its `IntPresFormula` and `CooperFormula` encodings (with `_def` and `mem_frobeniusCoinSet_iff` lemmas).

**Main results**

- **Univariate congruence-inequality representations**: `mem_congrRayLinearSetRep_iff`, `congrRayLinearSetRep_toSet_eq`, `mem_congrModSolutionsHybridRep_iff`, `linearSetRep_nonnegSolutions_hybrid`, `linearSet_nat_refine_period`, `linearSetRep_ge_nat`, and `not_mem_congrRayLinearSetRep_below`.
- **Semilinear closure and Cooper formula semilinearity**: `isSemilinearSet_snoc_proj`, `isSemilinearSet_castSucc_preimage`, `semilinearSet_booleanProjection_closed`, `isSemilinearSet_eval_intQFFormula_nat`, and `isSemilinearSet_eval_cooperFormula_nat`.
- **Frobenius two-coin semigroups**: `frobeniusCoinSet_eq_homoLinearSet`, `frobeniusCoinSet_isLinear_and_hybrid`, `frobeniusCoinSet_three_five_eq_hybrid`, `frobeniusCoinSet_three_five_threshold`, `eval_intPresExNonneg`, `eval_frobeniusCoinIntPresFormula`, and `eval_frobeniusCoinCooperFormula`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.ModelTheory.Arithmetic.CongruenceSemilinear`: Explicit linear and hybrid linear representations of univariate congruence-inequality solution sets over N, Boolean and projection closure of semilinear sets, semilinearity of quantifier-free Presburger and Cooper formulas, and Frobenius two-coin numerical semigroups. (30 declarations; Ginsburg & Spanier 1966; Chistikov & Haase 2016; Haase 2018; Ramírez Alfonsín 2005)

**Sources**: [Ginsburg & Spanier 1966](https://doi.org/10.2140/pjm.1966.16.285), *Semigroups, Presburger formulas, and languages*; [Chistikov & Haase 2016](https://doi.org/10.4230/lipics.icalp.2016.128), *The Taming of the Semi-Linear Set*; [Haase 2018](https://doi.org/10.1145/3242953.3242964), *A survival guide to presburger arithmetic*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*


### Cooper Quantifier Elimination and Discrete Multivariate Summation

`PaperLib.ModelTheory.Arithmetic.CooperQE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/CooperQE.lean) · 88 public theorems · 50 definitions · 1,334 lines

Formalizes integer linear arithmetic syntax and semantics over `ℤ`, Cooper's 1D and full quantifier elimination (`FirstOrder.Presburger.IntQFFormula.elimLast`, `FirstOrder.Presburger.IntPresFormula.elimQuantifiers`) preserving `ℕ`-semantics for `FirstOrder.Language.presburger`, and discrete polynomial antiderivatives via descending Pochhammer polynomials (`FirstOrder.Presburger.discreteAntiDeriv`, `FirstOrder.Presburger.mvPolyToPolyLast`, `FirstOrder.Presburger.sumPolyLast`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `FirstOrder.Presburger.IntAffExpr`, `FirstOrder.Presburger.IntAffAtom`, `FirstOrder.Presburger.IntQFFormula`, `FirstOrder.Presburger.IntPresFormula`: integer affine expressions, divisibility and inequality atoms, quantifier-free NNF formulas, and full Presburger formulas with `FirstOrder.Presburger.IntPresFormula.ofPresburgerBoundedFormula` and `FirstOrder.Presburger.IntPresFormula.ofPresburgerFormula`.
- `FirstOrder.Presburger.IntQFFormula.lcmPos`, `FirstOrder.Presburger.IntQFFormula.scaleVar`, `FirstOrder.Presburger.IntQFFormula.isUnitLastCoeff`, `FirstOrder.Presburger.IntQFFormula.elimLastUnit`, `FirstOrder.Presburger.IntQFFormula.elimLast`, `FirstOrder.Presburger.IntPresFormula.elimQuantifiers`: variable scaling, unit-coefficient normalization, and Cooper's quantifier elimination procedure.
- `FirstOrder.Presburger.discreteAntiDeriv`, `FirstOrder.Presburger.mvPolyToPolyLast`, `FirstOrder.Presburger.sumPolyLast`: discrete antiderivatives via descending Pochhammer polynomials and `MvPolynomial` summation over affine integer intervals.

**Main results**

- `FirstOrder.Presburger.IntQFFormula.isUnitLastCoeff_scaleFormula`, `FirstOrder.Presburger.IntQFFormula.isUnitLastCoeff_scaleVar`, `FirstOrder.Presburger.IntQFFormula.scaleFormula_eval`, `FirstOrder.Presburger.IntQFFormula.dvdModuli_pos`: scaling correctness and modulus positivity.
- `FirstOrder.Presburger.IntQFFormula.eval_elimLast`, `FirstOrder.Presburger.eval_elimQuantifiers`, `FirstOrder.Presburger.eval_elimQuantifiers_ofPresburgerBoundedFormula`, `FirstOrder.Presburger.eval_elimQuantifiers_ofPresburgerFormula`, `FirstOrder.Presburger.IntQFFormula.decideEval_eq_true`: soundness of Cooper quantifier elimination over `ℤ` and `ℕ` and decidability of quantifier-free formulas.
- `FirstOrder.Presburger.discreteAntiDeriv_comp_X_add_one_sub`, `FirstOrder.Presburger.discreteAntiDeriv_eval_sub_eq_sum`, `FirstOrder.Presburger.eval_sumPolyLast`: discrete telescoping and affine interval summation for multivariate polynomials.

**Sources**: Marker 2002, *Model theory: An introduction*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Cooper 1972](https://zbmath.org/?q=an:0258.68046), *Theorem proving in arithmetic without multiplication*; [Woods 2015](https://doi.org/10.1017/jsl.2015.4), *Presburger arithmetic, rational generating functions, and quasi-polynomials*


### Disjoint Proper Linear Decompositions of Semilinear Sets

`PaperLib.ModelTheory.Arithmetic.DisjointSemilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/DisjointSemilinear.lean) · 15 public theorems · 21 definitions · 1,076 lines

In $\mathbb{N}^d$ (more generally `ι → ℕ` for `[Finite ι]`), every semilinear set decomposes into finitely many **pairwise-disjoint proper linear sets**, i.e., pairwise-disjoint cosets `a +ᵥ AddSubmonoid.closure B` with `ℕ`-linearly independent period sets `B`. The decomposition is proved via modular coset partitions and coordinate comparison charts.

**Main definitions**

- `AddSubsemigroup.FG`: finite generation predicate `IsAddFG S` for additive subsemigroups.

**Main results**

- `AddSubsemigroup.fg_def`, `AddSubsemigroup.fg_iff_finset`, `AddSubsemigroup.fg_iff`, `AddSubsemigroup.fg_closure_finset`, `AddSubsemigroup.fg_closure`: generating-set characterizations and closure properties for finitely generated additive subsemigroups.
- `AddSubsemigroup.coe_closure_eq_biUnion_vadd_addSubmonoidClosure`, `AddSubsemigroup.isSemilinearSet_of_fg`: coset union representation of additive subsemigroup closures and semilinearity of finitely generated additive subsemigroups in commutative monoids.
- `IsSemilinearSet.exists_fin_disjoint_vadd_closure`, `IsSemilinearSet.exists_pairwiseDisjoint_isProperLinearSet`, `AddSubmonoid.exists_pairwiseDisjoint_isProperLinearSet_of_fg`, `AddSubmonoid.exists_fin_disjoint_vadd_closure_of_fg`, `AddSubsemigroup.exists_pairwiseDisjoint_isProperLinearSet_of_fg`, `AddSubsemigroup.exists_fin_disjoint_vadd_closure_of_fg`: Ito's disjoint proper linear decomposition theorem for semilinear sets, finitely generated additive submonoids, and finitely generated additive subsemigroups of `ι → ℕ`.
- `IsSemilinearSet.not_isSemilinearSet_squares`, `IsSemilinearSet.coordAxes_eq_disjoint_union`: non-semilinearity of squares in `ℕ` and an explicit disjoint proper linear decomposition of the planar coordinate axes.

**Sources**: Eilenberg & Sch\"utzenberger 1969, *Rational sets in commutative monoids*; [Ginsburg & Spanier 1966](https://doi.org/10.2140/pjm.1966.16.285), *Semigroups, Presburger formulas, and languages*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Ito 1969](https://doi.org/10.1016/s0022-0000(69)80014-0), *Every semilinear set is a finite union of disjoint linear sets*


### End Extensions, Cofinal Embeddings, and Bounded-Quantifier Persistence

`PaperLib.ModelTheory.Arithmetic.EndExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/EndExtension.lean) · 125 public theorems · 18 definitions · 1,138 lines

Order-theoretic substructures and embeddings over ordered first-order languages (`FirstOrder.Language.IsOrdered`), together with bounded quantifiers and the ordered $\Delta_0 / \Sigma_1 / \Pi_1$ syntactic hierarchy on `FirstOrder.Language.BoundedFormula`.

**Main declarations**

- `Substructure.IsInitialSegment`, `Substructure.IsProperCut`, `Embedding.IsEndExtension`, `Embedding.IsProperEndExtension`, `Embedding.IsCofinal`, `ElementaryEmbedding.IsEndExtension`, `ElementaryEmbedding.IsProperEndExtension`, `ElementaryEmbedding.IsCofinal`, `Embedding.isEndExtension_and_isCofinal_iff_surjective`
- `Embedding.convexHullSet`, `Embedding.convexHullSubstructure`, `Embedding.toConvexHull`, `Embedding.isCofinal_codRestrict_and_isEndExtension_subtype_iff`
- `BoundedFormula.bdAllLe`, `BoundedFormula.bdExLe`, `BoundedFormula.bdAllLt`, `BoundedFormula.bdExLt`, `BoundedFormula.IsOrderDelta0`, `BoundedFormula.IsOrderSigma1`, `BoundedFormula.IsOrderPi1`, `Embedding.IsEndExtension.realize_isOrderDelta0_iff`, `Embedding.IsEndExtension.realize_of_isOrderSigma1`, `Embedding.IsEndExtension.realize_of_isOrderPi1`

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Wilkie & Paris 1989](https://doi.org/10.1016/s0049-237x(08)70042-9), *On the Existence of end Extensions of Models of Bounded Induction*


### Hilbert-Style First-Order Proof Calculus, Soundness, and Gödel's Completeness Theorem

`PaperLib.ModelTheory.Arithmetic.FirstOrderProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/FirstOrderProof.lean) · 53 public theorems · 23 definitions · 1,497 lines

This module defines a Hilbert-style proof calculus on `L.BoundedFormula Empty k` over any language `L` under standard Lean axioms, proves equivalence with linear proof sequences, the Deduction Theorem, derived rules, syntactic compactness, and soundness, and proves Gödel's Completeness Theorem (`Theory.isSyntacticallyConsistent_iff_isSatisfiable`, `Theory.hilbertProves_iff_models` in `PaperLib.FirstOrder.Language`) for arbitrary `L : Language.{u, v}` via Henkinization.

**Main declarations**

- `PaperLib.FirstOrder.Language.BoundedFormula`: `substBound_id`, `substBound_substBound`, `weakenLast`, `substLast`, `impOfFin`, and realization laws.
- `PaperLib.FirstOrder.Language.IsLogicalAxiom`: propositional (`propK`, `propS`, `propDN`), quantifier (`allDist`, `allVac`, `allNonempty`, `allInst`), and equality (`eqRefl`, `eqSymm`, `eqTrans`, `eqFunc`, `eqRel`) schemas; `onLHom`, `realize`.
- `PaperLib.FirstOrder.Language.Theory`: `HilbertProves`, `HilbertProofStep`, `HilbertProofSeq`, `hilbertProves_iff_exists_proofSeq`, `IsSyntacticallyConsistent`, derived rules, `hilbertProves_iff_exists_finset_subset`, `HilbertProves.sound`, `HilbertProves.models`, `IsSatisfiable.isSyntacticallyConsistent`, `isSyntacticallyConsistent_iff_isSatisfiable`, and `hilbertProves_iff_models`.

**Sources**: [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Hilbert & Bernays 1968](https://doi.org/10.1007/978-3-642-86894-8), *Grundlagen der Mathematik I*; [Gödel 1930](https://doi.org/10.1007/bf01696781), *Die Vollständigkeit der Axiome des logischen Funktionenkalküls*; [Henkin 1949](https://doi.org/10.2307/2267044), *The completeness of the first-order functional calculus*


### Archimedean Galaxies and Henkin's Countable Order-Type Theorem

`PaperLib.ModelTheory.Arithmetic.GalaxyOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/GalaxyOrder.lean) · 63 public theorems · 11 definitions · 948 lines

This module analyzes the global order structure of discrete canonically ordered commutative semirings (`[CommSemiring M] [LinearOrder M] [IsStrictOrderedRing M] [CanonicallyOrderedAdd M]` `[SuccAddOrder M]`), isolating parity division (`HasParityDivision`) as the exact algebraic hypothesis governing density and the absence of a minimum nonstandard galaxy in Henkin's `ℕ ⊕ₗ (ℚ ×ₗ ℤ)` order-type theorem.

**Main declarations**

- `FirstOrder.Arithmetic.ArchimedeanEquiv`, `FirstOrder.Arithmetic.archimedeanSetoid`: archimedean equivalence `∃ n : ℕ, a ≤ b + n ∧ b ≤ a + n` and its setoid on a preordered semiring.
- `FirstOrder.Arithmetic.IsNonstandardElem`, `FirstOrder.Arithmetic.NonstandardElem`, `FirstOrder.Arithmetic.nonstandardSetoid`, `FirstOrder.Arithmetic.NonstandardGalaxy`, `FirstOrder.Arithmetic.galaxyMk`: nonstandard elements outside `Set.range (Nat.cast : ℕ → M)`, the restricted archimedean setoid, and the nonstandard galaxy quotient with projection `galaxyMk`.
- `FirstOrder.Arithmetic.mem_range_natCast_of_le_natCast`, `FirstOrder.Arithmetic.natCast_lt_of_notMem_range`, `FirstOrder.Arithmetic.natCast_lt_nonstandard`: downward closure of standard numerals and strict domination by nonstandard elements.
- `FirstOrder.Arithmetic.ominusNat`, `FirstOrder.Arithmetic.galaxyShift`, `FirstOrder.Arithmetic.galaxyOrderIsoInt`: unique truncated subtraction of standard naturals on `NonstandardElem M`, the integer-shift map, and the `ℤ`-block order isomorphism `ℤ ≃o {x : M // ArchimedeanEquiv x a.1}`.
- `FirstOrder.Arithmetic.finite_Iic_iff_mem_range_natCast`, `FirstOrder.Arithmetic.finite_Icc_iff_archimedeanEquiv`: purely order-theoretic characterizations of standard elements via finite principal ideals and archimedean equivalence via finite closed intervals.
- `FirstOrder.Arithmetic.instLinearOrderNonstandardGalaxy`, `FirstOrder.Arithmetic.instNoMaxOrderNonstandardGalaxy`, `FirstOrder.Arithmetic.HasParityDivision`, `FirstOrder.Arithmetic.instNoMinOrderNonstandardGalaxy`, `FirstOrder.Arithmetic.instDenselyOrderedNonstandardGalaxy`: linear order without maximum on `NonstandardGalaxy M`, parity division, and induced `NoMinOrder` and `DenselyOrdered` instances.
- `FirstOrder.Arithmetic.nonstandardGalaxy_orderIso_rat`, `FirstOrder.Arithmetic.orderIso_nat_sumLex_prodLex_int_of_galaxyOrderIso`, `FirstOrder.Arithmetic.henkin_orderIso`: Cantor back-and-forth identification `NonstandardGalaxy M ≃o ℚ` and Henkin's countable order-type isomorphism `M ≃o ℕ ⊕ₗ (ℚ ×ₗ ℤ)`.
- `FirstOrder.Arithmetic.finite_Iic_henkinModel_iff`, `FirstOrder.Arithmetic.finite_Icc_henkinModel_inr_iff`, `FirstOrder.Arithmetic.nonempty_nonstandardGalaxy_orderIso_rat_of_henkin`, `FirstOrder.Arithmetic.noMinOrder_nonstandardGalaxy_of_henkin`, `FirstOrder.Arithmetic.isEmpty_henkin_orderIso_of_exists_isLeast_galaxy`: order-isomorphism descent from `M ≃o ℕ ⊕ₗ (ℚ ×ₗ ℤ)` to `NonstandardGalaxy M ≃o ℚ` and impossibility of Henkin's order type whenever `NonstandardGalaxy M` possesses a least element.

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Skolem 1934](https://doi.org/10.4064/fm-23-1-150-161), *Über die Nicht-charakterisierbarkeit der Zahlenreihe mittels endlich oder abzählbar unendlich vieler Aussagen mit ausschliesslich Zahlenvariablen*


### Gödel Numbering, Quine–Tarski Substitution, and $\Sigma_1$-Representability in Arithmetic

`PaperLib.ModelTheory.Arithmetic.GodelCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/GodelCoding.lean) · 42 public theorems · 10 definitions · 928 lines

This module develops closure of the ordered $\Delta_0 / \Sigma_1 / \Pi_1$ hierarchy under simultaneous bound-variable substitution `BoundedFormula.substBound`, introduces Quine–Tarski numeral substitution `FirstOrder.Arithmetic.substNumeral`, defines an explicit, total, injective Gödel numbering on `FirstOrder.Language.arithmetic` terms and bounded formulas via Cantor pairing `Nat.pair`, proves that numeral encoding and diagonal substitution are primitive recursive, and establishes $\Sigma_1$-representability of all primitive recursive functions `Primrec` and all computably enumerable predicates `REPred` on `ℕ` in `FirstOrder.Language.arithmetic` via Gödel's $\beta$-function (`Nat.beta` / `Nat.unbeta`).

**Main declarations**

- `FirstOrder.Language.BoundedFormula.IsOrderDelta0.substBound`, `FirstOrder.Language.BoundedFormula.IsOrderSigma1.substBound`, `FirstOrder.Language.BoundedFormula.IsOrderPi1.substBound`: closure of ordered $\Delta_0$, $\Sigma_1$, and $\Pi_1$ formulas under simultaneous term substitution for bound variables.
- `FirstOrder.Arithmetic.substNumeral`, `FirstOrder.Arithmetic.substNumeral_def`, `FirstOrder.Arithmetic.realize_substNumeral_iff`, `FirstOrder.Arithmetic.realize_substNumeral_nat_iff`, `FirstOrder.Arithmetic.isOrderSigma1_substNumeral`: Quine–Tarski numeral substitution $\exists x_0\,(x_0 = \overline{n} \wedge \varphi(x_0))$, its realization over compatible arithmetic structures and `ℕ`, and $\Sigma_1$-closure.
- `FirstOrder.Arithmetic.encodeTerm`, `FirstOrder.Arithmetic.encodeTerm_injective`, `FirstOrder.Arithmetic.encodeBoundedFormula`, `FirstOrder.Arithmetic.encodeBoundedFormula_injective`, `FirstOrder.Arithmetic.encodeSentence`, `FirstOrder.Arithmetic.encodeSentence_injective`, `FirstOrder.Arithmetic.encodeFormula1`, `FirstOrder.Arithmetic.encodeFormula1_injective`, `FirstOrder.Arithmetic.encodeNumeral`, `FirstOrder.Arithmetic.subCode`, `FirstOrder.Arithmetic.diagSub`, `FirstOrder.Arithmetic.primrec_encodeNumeral`, `FirstOrder.Arithmetic.primrec₂_subCode`, `FirstOrder.Arithmetic.primrec_diagSub`, `FirstOrder.Arithmetic.subCode_encodeFormula1`, `FirstOrder.Arithmetic.diagSub_encodeFormula1`: explicit injective Gödel coding on `Language.arithmetic` and primitive-recursive diagonal substitution.
- `FirstOrder.Arithmetic.pairFormula`, `FirstOrder.Arithmetic.isOrderDelta0_pairFormula`, `FirstOrder.Arithmetic.realize_pairFormula_iff`, `FirstOrder.Arithmetic.betaFormula`, `FirstOrder.Arithmetic.isOrderDelta0_betaFormula`, `FirstOrder.Arithmetic.realize_betaFormula_iff`, `FirstOrder.Arithmetic.exists_isOrderSigma1_graph_of_natPrimrec`, `FirstOrder.Arithmetic.exists_isOrderSigma1_graph_of_primrec`, `FirstOrder.Arithmetic.exists_isOrderSigma1_of_rePred`: $\Delta_0$-definability of Cantor pairing and Gödel's $\beta$-function, and $\Sigma_1$-representability of all `Primrec` functions and `REPred` predicates on `ℕ`.

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*


### Semantic Independence, Tarski's Theorem, and Gödel's First Incompleteness Theorem

`PaperLib.ModelTheory.Arithmetic.GodelIncompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/GodelIncompleteness.lean) · 27 public theorems · 2 definitions · 366 lines

This module develops general first-order semantic independence `FirstOrder.Language.Theory.IsSemanticallyIndependent` over arbitrary first-order languages `L` (with concrete positive and negative witnesses on `FirstOrder.Arithmetic.paMinusTheory`), proves the Gödel–Carnap Diagonal Lemma in `FirstOrder.Language.arithmetic` (including its $\Sigma_1$-preserving refinement), deduces Tarski's Undefinability of Truth and the Church–Tarski non-RE theorem for true arithmetic codes, and establishes Gödel's First Incompleteness Theorem for every sound theory `T : Language.arithmetic.Theory` whose theorem-code set `theoremCodes T` is computably enumerable (`REPred`).

**Main declarations**

- `FirstOrder.Language.Theory.IsSemanticallyIndependent`, `FirstOrder.Language.Theory.isSemanticallyIndependent_def`, `FirstOrder.Language.Theory.isSemanticallyIndependent_iff`, `FirstOrder.Language.Theory.isSemanticallyIndependent_iff_satisfiable_extensions`, `FirstOrder.Language.Theory.isSemanticallyIndependent_of_models_and_not_models`, `FirstOrder.Language.Theory.IsSemanticallyIndependent.isSatisfiable`, `FirstOrder.Language.Theory.IsSemanticallyIndependent.not_isComplete`, `FirstOrder.Language.Theory.IsSemanticallyIndependent.symm`, `FirstOrder.Language.Theory.isSemanticallyIndependent_not_iff`, `FirstOrder.Language.Theory.not_isSemanticallyIndependent_of_mem`, `FirstOrder.Language.Theory.not_isSemanticallyIndependent_top`, `FirstOrder.Language.Theory.not_isSemanticallyIndependent_bot`: general first-order semantic independence API.
- `FirstOrder.Arithmetic.paMinusTheory_isSemanticallyIndependent_paritySentence`, `FirstOrder.Arithmetic.not_paMinusTheory_isSemanticallyIndependent_top`: concrete positive and negative witnesses of semantic independence over `paMinusTheory`.
- `FirstOrder.Arithmetic.exists_diagonal_fixedPoint`, `FirstOrder.Arithmetic.exists_diagonal_fixedPoint_isOrderSigma1`: Gödel–Carnap Diagonal Lemma and its $\Sigma_1$-preserving refinement.
- `FirstOrder.Arithmetic.not_exists_truth_formula`, `FirstOrder.Arithmetic.not_rePred_trueArithmetic_codes`: Tarski's Undefinability of Truth and non-computable-enumerability of true arithmetic codes.
- `FirstOrder.Arithmetic.theoremCodes`, `FirstOrder.Arithmetic.theoremCodes_def`, `FirstOrder.Arithmetic.theoremCodes_iff`, `FirstOrder.Arithmetic.theoremCodes_encodeSentence_iff`, `FirstOrder.Arithmetic.theoremCodes_encodeSentence_top`, `FirstOrder.Arithmetic.not_theoremCodes_encodeSentence_bot`, `FirstOrder.Arithmetic.exists_godel_sentence_of_re_sound`, `FirstOrder.Arithmetic.godel_first_incompleteness_of_re_sound`, `FirstOrder.Arithmetic.not_isComplete_of_re_sound`, `FirstOrder.Arithmetic.not_rePred_theoremCodes_of_isComplete_sound`: Gödel's First Incompleteness Theorem for sound computably enumerable arithmetic theories.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Smoryński 1977](https://doi.org/10.1016/s0049-237x(08)71123-6), *The Incompleteness Theorems*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*


### Hybrid Linear Sets and Integer Linear Systems

`PaperLib.ModelTheory.Arithmetic.HybridLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/HybridLinear.lean) · 70 public theorems · 18 definitions · 683 lines

This module develops a universe-polymorphic theory of linear sets, homogeneous linear sets, and hybrid linear sets in an additive commutative monoid `M`, together with integer linear equality and inequality systems over `ℕ` and their slack-variable reduction. All results are proved under standard Lean axioms.

**Main declarations**

- `Presburger.linearSet`, `Presburger.homoLinearSet`, `Presburger.LinearSetRep`: finitely generated cosets `b +ᵥ AddSubmonoid.closure (P : Set M)`, homogeneous linear sets `linearSet 0 P`, and explicit `(base, periods)` representations, together with finitary `ℕ`-combination characterization (`Presburger.mem_linearSet_iff_exists_finsupp`), monotonicity, translation, and homomorphic image lemmas.
- `Presburger.HybridLinearRep`, `Presburger.IsHybridLinearSet`: hybrid linear sets `⋃ b ∈ B, linearSet b P` sharing a common finite period set `P`, their embedding between `IsLinearSet` and `IsSemilinearSet`, and closure under finite sets, translation, homomorphic images, and same-period unions.
- `Presburger.SatisfiesIntEq`, `Presburger.SatisfiesIntGe`, `Presburger.intEqSol`, `Presburger.intGeSol`, `Presburger.evalIntEqBool`, `Presburger.evalIntGeBool`, `Presburger.maxAbsEntry`, `Presburger.slackMatrix`: integer linear systems `A x = c` and `A x ≥ c` over `ℕ` stated directly on `A : Matrix (Fin m) (Fin n) ℤ` and `c : Fin m → ℤ`, with Boolean evaluators, homogeneous recession closure, entry-magnitude bounds, and the slack-variable reduction `Presburger.satisfiesIntGe_iff_exists_slack`.
- `Presburger.exampleMatrix`, `Presburger.exampleRhs`, `Presburger.exampleHybridRep`: concrete non-vacuity example for the two-variable system `x - 2 y = 1` (and `x - 2 y ≥ 1`) with explicit hybrid linear representations.

**Sources**: Eilenberg & Sch\"utzenberger 1969, *Rational sets in commutative monoids*; [Ginsburg & Spanier 1966](https://doi.org/10.2140/pjm.1966.16.285), *Semigroups, Presburger formulas, and languages*; [Liu & Weiner 1970](https://doi.org/10.1016/s0022-0000(70)80015-0), *A characterization of semilinear sets*


### Definable Greedy Lindenbaum Completion and Pair-Vector Coding in $\mathsf{PA}$

`PaperLib.ModelTheory.Arithmetic.LindenbaumCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/LindenbaumCompletion.lean) · 30 public theorems · 6 definitions · 1,428 lines

This module develops the definable greedy Lindenbaum completion `T*` of an arbitrary arithmetical theory presentation `P : ArithTheoryPresentation` inside any compatible model `M ⊨ peanoTheory`, together with reusable internalized `P`-provability helpers, iterated Cantor pair-vector coding `pairVecFormula`, and the bounded-formula least-number principle.

**Main declarations**

- `FirstOrder.Arithmetic.andCodeFormula`, `FirstOrder.Arithmetic.andCodeFormula_def`, `FirstOrder.Arithmetic.realize_andCodeFormula_iff`, `FirstOrder.Arithmetic.existsUnique_andCodeFormula`: ordered $\Delta_0$-formula defining conjunction Gödel codes `a ⊓ b` and its totality/uniqueness.
- `FirstOrder.Arithmetic.ArithTheoryPresentation.realize_provFormula_of_peanoModels`, `FirstOrder.Arithmetic.ArithTheoryPresentation.realize_provFormula_of_models_substNumVec`, `FirstOrder.Arithmetic.ArithTheoryPresentation.exists_provFormula_add_eq`, `FirstOrder.Arithmetic.ArithTheoryPresentation.exists_provFormula_mul_eq`, `FirstOrder.Arithmetic.ArithTheoryPresentation.exists_provFormula_le`, `FirstOrder.Arithmetic.ArithTheoryPresentation.exists_provFormula_not_le`, `FirstOrder.Arithmetic.ArithTheoryPresentation.realize_provFormula_pairFormula`: internalized `P`-provability of $\mathsf{PA}$ consequences, numeral arithmetic equations and inequalities, and Cantor pairing for presentations with `peanoTheory ⊆ P.theory`.
- `FirstOrder.Arithmetic.ArithTheoryPresentation.lindenbaumMemFormula`, `FirstOrder.Arithmetic.ArithTheoryPresentation.MemLindenbaum`, `FirstOrder.Arithmetic.ArithTheoryPresentation.memLindenbaum_def`, `FirstOrder.Arithmetic.ArithTheoryPresentation.realize_lindenbaumMemFormula_iff`: definable membership predicate `T*` for the greedy Lindenbaum completion of `P` in `M`.
- `FirstOrder.Arithmetic.ArithTheoryPresentation.not_memLindenbaum_of_provFormula_neg`, `FirstOrder.Arithmetic.ArithTheoryPresentation.memLindenbaum_of_provFormula`, `FirstOrder.Arithmetic.ArithTheoryPresentation.not_memLindenbaum_bot`, `FirstOrder.Arithmetic.ArithTheoryPresentation.memLindenbaum_neg_iff`, `FirstOrder.Arithmetic.ArithTheoryPresentation.memLindenbaum_imp_iff`, `FirstOrder.Arithmetic.ArithTheoryPresentation.memLindenbaum_substNumVec_imp_of_peanoModels`, `FirstOrder.Arithmetic.ArithTheoryPresentation.memLindenbaum_substNumVec_imp2_of_peanoModels`, `FirstOrder.Arithmetic.memLindenbaum_peanoPresentation_imp_bot_nat`, `FirstOrder.Arithmetic.not_memLindenbaum_peanoPresentation_bot_nat`: consistency, completeness, and propositional/$\mathsf{PA}$-closure of `T*` when `M ⊨ P.conSentence`, together with nontrivial positive and negative witnesses on `ℕ`.
- `FirstOrder.Arithmetic.substNumVec_relabel`, `FirstOrder.Arithmetic.pairVecFormula`, `FirstOrder.Arithmetic.pairVecFormula_zero_def`, `FirstOrder.Arithmetic.pairVecFormula_succ_def`, `FirstOrder.Arithmetic.realize_pairVecFormula_zero`, `FirstOrder.Arithmetic.realize_pairVecFormula_succ`, `FirstOrder.Arithmetic.existsUnique_pairVecFormula_pack`, `FirstOrder.Arithmetic.existsUnique_pairVecFormula_unpack`, `FirstOrder.Arithmetic.ArithTheoryPresentation.realize_provFormula_pairVecFormula`, `FirstOrder.Arithmetic.pa_exists_least_boundedFormula`: bound-variable relabeling for `SubstNumVec`, iterated Cantor pair-vector coding and its internalized `P`-provability, and the definable least-number principle for bounded formulas.

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Feferman 1960](https://doi.org/10.4064/fm-49-1-35-92), *Arithmetization of metamathematics in a general setting*


### Shoenfield's First-Order Linear Arithmetic with Predecessor

`PaperLib.ModelTheory.Arithmetic.LinearArithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/LinearArithmetic.lean) · 93 public theorems · 42 definitions · 915 lines

Develops `FirstOrder.Language.linearArithmetic` `(0, s, p, +)`, its `p`-free sublanguage `FirstOrder.Language.predFreeLinearArithmetic` `(0, s, +)`, Shoenfield's (1958) axiom systems and open/literal induction schemata, $\Sigma_1$-completeness of `shoenfieldBaseTheory`, derivability of `shoenfieldAlgTheory` from literal induction, and nonstandard countermodels.

**Main declarations**

- `FirstOrder.LinearArithmetic.FuncSym`, `FirstOrder.Language.linearArithmetic`, `FirstOrder.Language.predFreeLinearArithmetic`, `FirstOrder.Language.predFreeToLinearArithmetic`, `FirstOrder.Language.Term.IsPredFree`, `FirstOrder.Language.BoundedFormula.IsPredFree`.
- `FirstOrder.LinearArithmetic.CompatibleLinearArithmetic`, `FirstOrder.LinearArithmetic.numeral`, `FirstOrder.LinearArithmetic.nsmulTerm`, `FirstOrder.LinearArithmetic.shoenfieldBaseTheory`, `FirstOrder.LinearArithmetic.shoenfieldAlgTheory`, `FirstOrder.LinearArithmetic.openInductionTheory`, `FirstOrder.LinearArithmetic.literalInductionTheory`, `FirstOrder.LinearArithmetic.shoenfieldCompleteTheory`, `FirstOrder.LinearArithmetic.standardEmbedding`, `FirstOrder.LinearArithmetic.provable_of_isSigma_one_of_models_nat`, `FirstOrder.LinearArithmetic.provable_shoenfieldAlgTheory_of_mem`, `FirstOrder.LinearArithmetic.TorsionCountermodel`, `FirstOrder.LinearArithmetic.DivisibleCountermodel`.

**Sources**: [Shoenfield 1958](https://doi.org/10.2307/2964452), *Open sentences and the induction axiom*; Marker 2002, *Model theory: An introduction*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### HBL Derivability Condition 3, Löb's Theorem, and Gödel's Second Incompleteness Theorem

`PaperLib.ModelTheory.Arithmetic.LobIncompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/LobIncompleteness.lean) · 14 public theorems · 0 definitions · 366 lines

This module completes the arithmetized derivability and incompleteness hierarchy over `FirstOrder.Arithmetic.peanoTheory` for general `ArithTheoryPresentation`s extending Peano Arithmetic and for `peanoPresentation`:

1. **HBL Derivability Condition 3** (`ArithTheoryPresentation.models_provFormula_provFormula`, `models_peano_provFormula_provFormula`): internal $\Sigma_1$-completeness applied to the `IsOrderSigma1` sentence `substNumeral P.provFormula (encodeSentence σ)`.
2. **Formalized and External Löb's Theorem** (`ArithTheoryPresentation.models_provFormula_lob`, `ArithTheoryPresentation.models_of_models_provFormula_imp`, `models_peano_provFormula_lob`, `models_peanoTheory_of_models_provFormula_imp`): proved via the $\mathsf{PA}$-provable Gödel–Carnap Diagonal Lemma (`exists_pa_diagonal_fixedPoint`) and HBL Conditions 1–3.
3. **Gödel's Second Incompleteness Theorem and Independence of $\mathrm{Con}(\mathsf{PA})$** (`ArithTheoryPresentation.not_models_conSentence_of_consistent`, `ArithTheoryPresentation.not_models_conSentence_of_isSatisfiable`, `not_models_peano_conSentence`, `not_models_peano_not_conSentence`, `peanoTheory_isSemanticallyIndependent_conSentence`, `isSatisfiable_insert_conSentence_peanoTheory`, `isSatisfiable_insert_not_conSentence_peanoTheory`, `models_peano_conSentence_imp_conAdd_not_conSentence`).

**Main declarations**

- `FirstOrder.Arithmetic.ArithTheoryPresentation.models_provFormula_provFormula`, `FirstOrder.Arithmetic.models_peano_provFormula_provFormula`: HBL Derivability Condition 3.
- `FirstOrder.Arithmetic.ArithTheoryPresentation.models_provFormula_lob`, `FirstOrder.Arithmetic.models_peano_provFormula_lob`, `FirstOrder.Arithmetic.ArithTheoryPresentation.models_of_models_provFormula_imp`, `FirstOrder.Arithmetic.models_peanoTheory_of_models_provFormula_imp`: formalized and external Löb's Theorem.
- `FirstOrder.Arithmetic.ArithTheoryPresentation.not_models_conSentence_of_consistent`, `FirstOrder.Arithmetic.ArithTheoryPresentation.not_models_conSentence_of_isSatisfiable`, `FirstOrder.Arithmetic.not_models_peano_conSentence`, `FirstOrder.Arithmetic.not_models_peano_not_conSentence`, `FirstOrder.Arithmetic.peanoTheory_isSemanticallyIndependent_conSentence`, `FirstOrder.Arithmetic.isSatisfiable_insert_conSentence_peanoTheory`, `FirstOrder.Arithmetic.isSatisfiable_insert_not_conSentence_peanoTheory`, `FirstOrder.Arithmetic.models_peano_conSentence_imp_conAdd_not_conSentence`: Gödel's Second Incompleteness Theorem, semantic independence of `peanoPresentation.conSentence`, satisfiability of `PA + Con(PA)` and `PA + ¬Con(PA)`, and formalized Second Incompleteness `PA ⊨ Con(PA) ⟹ Con(PA + ¬Con(PA))`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Smoryński 1977](https://doi.org/10.1016/s0049-237x(08)71123-6), *The Incompleteness Theorems*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hilbert & Bernays 1968](https://doi.org/10.1007/978-3-642-86894-8), *Grundlagen der Mathematik I*; [Löb 1955](https://doi.org/10.2307/2266895), *Solution of a problem of Leon Henkin*; [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*; [Feferman 1960](https://doi.org/10.4064/fm-49-1-35-92), *Arithmetization of metamathematics in a general setting*


### Nonstandard Models of Arithmetic, Ultrapowers, and Henkin's Order-Type Theorem

`PaperLib.ModelTheory.Arithmetic.NonstandardModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/NonstandardModel.lean) · 43 public theorems · 3 definitions · 608 lines

This module develops true arithmetic `FirstOrder.Arithmetic.trueArithmetic` ($\mathrm{Th}_{\mathcal{L}_{\mathrm{arith}}}(\mathbb{N})$) and sound first-order arithmetic theories over `FirstOrder.Language.arithmetic` (`(0, 1, +, *, ≤)`), constructs proper elementary end extensions of `ℕ` via ultrapowers over nonprincipal ultrafilters extending `Filter.cofinite` (such as `Filter.hyperfilter ℕ`), applies downward and upward Löwenheim–Skolem to establish the existence of countable and arbitrary infinite-cardinality nonstandard models of `trueArithmetic` and `peanoTheory` (refuting $\aleph_0$-categoricity for `peanoTheory`, `trueArithmetic`, and every sound arithmetic theory), and proves Henkin's `ℕ ⊕ₗ (ℚ ×ₗ ℤ)` order-type theorem for countable nonstandard models of `paMinusTheory` + `paritySentence`, `peanoTheory`, and `trueArithmetic`.

**Main declarations**

- `FirstOrder.Arithmetic.trueArithmetic`, `FirstOrder.Arithmetic.mem_trueArithmetic_iff`, `FirstOrder.Arithmetic.trueArithmetic_isComplete`, `Nat.models_trueArithmetic`, `FirstOrder.Arithmetic.paMinusTheory_subset_trueArithmetic`, `FirstOrder.Arithmetic.peanoTheory_subset_trueArithmetic`, `FirstOrder.Arithmetic.instModelsPeanoOfModelsTrueArithmetic`, `FirstOrder.Arithmetic.paritySentence_mem_trueArithmetic`, `FirstOrder.Arithmetic.subset_trueArithmetic_of_nat_models`, `FirstOrder.Arithmetic.models_of_models_trueArithmetic`, `FirstOrder.Arithmetic.elementarilyEquivalent_nat_iff_models_trueArithmetic`: true arithmetic $\mathrm{Th}_{\mathcal{L}_{\mathrm{arith}}}(\mathbb{N})$, completeness, containment of `paMinusTheory`, `peanoTheory`, `paritySentence`, and arbitrary sound theories `[ℕ ⊨ T]`, and the elementary equivalence characterization `ℕ ≅[Language.arithmetic] M ↔ M ⊨ trueArithmetic`.
- `FirstOrder.Arithmetic.ultrapowerElementaryEmbedding`, `FirstOrder.Arithmetic.ultrapowerDiag`, `FirstOrder.Arithmetic.ultrapowerElementaryEmbedding_toEmbedding_eq_standardEmbedding`, `FirstOrder.Arithmetic.standardEmbedding_lt_ultrapowerDiag_of_le_cofinite`, `FirstOrder.Arithmetic.ultrapowerDiag_notMem_range_standardEmbedding_of_le_cofinite`, `FirstOrder.Arithmetic.isProperEndExtension_ultrapowerElementaryEmbedding_of_le_cofinite`, `FirstOrder.Arithmetic.isProperEndExtension_hyperfilter_nat`: canonical diagonal elementary embedding into `(u : Filter ℕ).Product (fun _ ↦ ℕ)`, agreement with `standardEmbedding`, the diagonal nonstandard witness `[id]_u`, strict dominance over standard numerals when `(u : Filter ℕ) ≤ Filter.cofinite`, and proper elementary end extension (including the `Filter.hyperfilter ℕ` specialization).
- `FirstOrder.Arithmetic.infinite_of_models_paMinus`, `FirstOrder.Arithmetic.isEmpty_equiv_nat_of_not_surjective_standardEmbedding`, `FirstOrder.Arithmetic.not_wellFoundedLT_of_not_surjective_standardEmbedding`, `FirstOrder.Arithmetic.exists_countable_nonstandard_model_trueArithmetic`, `FirstOrder.Arithmetic.not_aleph0_categorical_of_nat_models`, `FirstOrder.Arithmetic.not_aleph0_categorical_peanoTheory`, `FirstOrder.Arithmetic.not_aleph0_categorical_trueArithmetic`, `FirstOrder.Arithmetic.not_aleph0_categorical_paMinusTheory`: infinitude, non-isomorphism with `ℕ`, ill-foundedness of `<` on nonstandard models, countable nonstandard elementary models of `trueArithmetic` and `peanoTheory`, and failure of $\aleph_0$-categoricity for `peanoTheory`, `trueArithmetic`, and every sound arithmetic theory.
- `FirstOrder.Arithmetic.not_surjective_standardEmbedding_of_aleph0_lt_card`, `FirstOrder.Arithmetic.exists_nonstandard_model_trueArithmetic_card_eq`, `FirstOrder.Arithmetic.exists_nonstandard_model_peanoTheory_card_eq`, `FirstOrder.Arithmetic.exists_nonstandard_model_of_nat_models_card_eq`: automatic nonstandardness of uncountable models of `paMinusTheory` and existence of nonstandard models of `trueArithmetic` and `peanoTheory` in every infinite cardinality `κ ≥ ℵ₀` across all universes.
- `FirstOrder.Arithmetic.henkin_orderIso_of_compatible_paMinus_and_parity`, `FirstOrder.Arithmetic.henkin_orderIso_of_models_paMinus_and_parity`, `FirstOrder.Arithmetic.henkin_orderIso_of_compatible_peanoTheory`, `FirstOrder.Arithmetic.henkin_orderIso_of_models_peanoTheory`, `FirstOrder.Arithmetic.henkin_orderIso_of_models_trueArithmetic`: Henkin's countable order-type theorem `Nonempty (M ≃o ℕ ⊕ₗ (ℚ ×ₗ ℤ))` for compatible and abstract countable nonstandard models of `paMinusTheory` + `paritySentence`, `peanoTheory`, and `trueArithmetic` (re-exporting `FirstOrder.Arithmetic.hasParityDivision_of_models_paritySentence` from `PeanoTheory`).

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Skolem 1934](https://doi.org/10.4064/fm-23-1-150-161), *Über die Nicht-charakterisierbarkeit der Zahlenreihe mittels endlich oder abzählbar unendlich vieler Aussagen mit ausschliesslich Zahlenvariablen*


### Internalized Numeral Arithmetic and Closed-Term Evaluation

`PaperLib.ModelTheory.Arithmetic.NumeralEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/NumeralEval.lean) · 11 public theorems · 0 definitions · 1,407 lines

This module formalizes internalized equational reasoning, numeral arithmetic, and closed-term evaluation inside Peano arithmetic's provability predicate `peanoPresentation.provFormula`, in any compatible model `M ⊨ peanoTheory`.

**Main results**

- `realize_provFormula_eq_refl`, `realize_provFormula_eq_symm`, `realize_provFormula_eq_trans`: internalized reflexivity, symmetry, and transitivity of equality on closed term codes.
- `realize_provFormula_atom_cong`: internalized congruence of `=` and `≤` on closed term codes.
- `realize_provFormula_numeral_add`, `realize_provFormula_numeral_mul`: internalized proofs of `num(a) + num(b) = num(a + b)` and `num(a) * num(b) = num(a * b)` by PA induction in `M`.
- `realize_provFormula_term_eval`: internalized evaluation `t[num(xs)] = num(t.realize xs)` for every term `t`.
- `realize_provFormula_numeral_le`, `realize_provFormula_numeral_not_le`, `realize_provFormula_numeral_eq`, `realize_provFormula_numeral_ne`: internalized atomic completeness and refutation for numeral comparisons.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hilbert & Bernays 1968](https://doi.org/10.1007/978-3-642-86894-8), *Grundlagen der Mathematik I*


### $\omega$-Consistency, $\Pi_3$-Soundness, and Kreisel's False $\Sigma_3$ Sentence

`PaperLib.ModelTheory.Arithmetic.OmegaConsistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/OmegaConsistency.lean) · 27 public theorems · 8 definitions · 1,393 lines

This module develops syntactic $\omega$-consistency (`FirstOrder.Language.Theory.OmegaConsistent`) for theories in `Language.arithmetic`, proves $\Pi_3$-soundness for every $\omega$-consistent extension of Robinson's `robinsonQ`, and constructs Kreisel's false `IsArithSigma 3` sentence `kreiselSentence` for which `PA + K` remains $\omega$-consistent:

1. **$\omega$-Consistency API and Separations**: defines `Theory.OmegaConsistent` with unfolding lemmas (`omegaConsistent_def`, `omegaConsistent_iff`, `omegaConsistent_iff_all`, `omegaConsistent_iff_substBound`), proves `.isSyntacticallyConsistent`, `.isSatisfiable`, `.of_models_nat`, and `.mono`, and exhibits `insert (∼peanoPresentation.conSentence) peanoTheory` as a satisfiable (consistent) theory that is not $\omega$-consistent.
2. **$\Pi_3$-Soundness for $\omega$-Consistent Extensions of `robinsonQ`**: proves $\Sigma_1$- and $\Pi_1$-completeness over `theoryR`/`robinsonQ` for syntactic `IsArithSigma 1` and `IsArithPi 1` formulas, proves standard-numeral splitting of sums `x + y = evalNumeral M n` in every `M ⊨ robinsonQ`, lifts witness elimination to `IsArithSigma 2` and `IsArithPi 2`, reduces false `IsArithPi 3` sentences to false `IsArithSigma 2` sentences over `robinsonQ`, and deduces `realize_of_models_isArithPi_three_of_robinsonQ` (and its `peanoTheory` specialization `realize_of_models_isArithPi_three`).
3. **Arithmetized $\omega$-Consistency and Kreisel's False $\Sigma_3$ Sentence**: constructs `ArithTheoryPresentation.omegaConAddCodeFormula` (`IsArithPi 3`) expressing $\omega$-consistency of `P + a` over `ℕ`, diagonalizes its negation over `peanoTheory` to obtain `kreiselSentence` (`IsArithSigma 3`), and proves `¬ (ℕ ⊨ kreiselSentence)` while `(insert kreiselSentence peanoTheory).OmegaConsistent`.

**Main declarations**

- `FirstOrder.Language.Theory.OmegaConsistent`, `FirstOrder.Language.Theory.omegaConsistent_def`, `FirstOrder.Language.Theory.omegaConsistent_iff`, `FirstOrder.Language.Theory.omegaConsistent_iff_all`, `FirstOrder.Language.Theory.omegaConsistent_iff_substBound`, `FirstOrder.Language.Theory.OmegaConsistent.isSyntacticallyConsistent`, `FirstOrder.Language.Theory.OmegaConsistent.isSatisfiable`, `FirstOrder.Language.Theory.OmegaConsistent.of_models_nat`, `FirstOrder.Language.Theory.OmegaConsistent.mono`, `FirstOrder.Arithmetic.not_omegaConsistent_peano_not_conSentence`: $\omega$-consistency API and consistency-vs-$\omega$-consistency separation.
- `FirstOrder.Arithmetic.realize_of_models_isArithPi_three_of_robinsonQ`, `FirstOrder.Arithmetic.realize_of_models_isArithPi_three`: $\Pi_3$-soundness for $\omega$-consistent extensions of `robinsonQ` and `peanoTheory`.
- `FirstOrder.Arithmetic.ArithTheoryPresentation.omegaConAddCodeFormula`, `FirstOrder.Arithmetic.ArithTheoryPresentation.isArithPi_three_omegaConAddCodeFormula`, `FirstOrder.Arithmetic.kreiselSentence`, `FirstOrder.Arithmetic.isArithSigma_three_kreiselSentence`, `FirstOrder.Arithmetic.not_realize_kreiselSentence`, `FirstOrder.Arithmetic.omegaConsistent_insert_kreiselSentence_peanoTheory`: Kreisel's $\Sigma_3$ sentence separating $\omega$-consistency from soundness.

**Sources**: [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*; [Kreisel 1958](https://doi.org/10.2307/2964396), *Mathematical significance of consistency proofs*; [Smoryński 1977](https://doi.org/10.1016/s0049-237x(08)71123-6), *The Incompleteness Theorems*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### Shoenfield's Theorems on Open Induction and Linear Arithmetic

`PaperLib.ModelTheory.Arithmetic.OpenInduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/OpenInduction.lean) · 18 public theorems · 3 definitions · 1,067 lines

Formalizes Shoenfield's (1958) structural theorems for `FirstOrder.Language.linearArithmetic`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): elimination of open induction (`models_shoenfieldAlgTheory_iff_openInduction`, `provable_shoenfieldAlgTheory_iff_openInduction`, `provable_literalInduction_iff_openInduction`), independence of torsion-freeness and residue indivisibility over open induction, and universal / $\Pi_1$-completeness plus $\Sigma_1$/$\Pi_1$ decidability of `shoenfieldCompleteTheory`.

**Main results**

- `FirstOrder.LinearArithmetic.models_openInductionTheory_of_shoenfieldAlgTheory`, `FirstOrder.LinearArithmetic.models_shoenfieldAlgTheory_iff_openInduction`, `FirstOrder.LinearArithmetic.models_literalInduction_iff_openInduction`, `FirstOrder.LinearArithmetic.provable_shoenfieldAlgTheory_iff_openInduction`, `FirstOrder.LinearArithmetic.provable_literalInduction_iff_openInduction`, `FirstOrder.LinearArithmetic.provable_openInduction_of_isQF`: semantic and syntactic equivalence of `shoenfieldAlgTheory`, `shoenfieldBaseTheory ∪ literalInductionTheory`, and `shoenfieldBaseTheory ∪ openInductionTheory`.
- `FirstOrder.LinearArithmetic.not_provable_torsionFreeSentence_of_shoenfieldAlgTheory`, `FirstOrder.LinearArithmetic.not_provable_torsionFreeSentence_of_openInduction`, `FirstOrder.LinearArithmetic.not_provable_nonDivisibleSentence_of_shoenfieldAlgTheory`, `FirstOrder.LinearArithmetic.not_provable_nonDivisibleSentence_of_openInduction`: unprovability of torsion-freeness and residue indivisibility sentences over open induction.
- `FirstOrder.LinearArithmetic.models_shoenfieldCompleteTheory_alls_of_isQF`, `FirstOrder.LinearArithmetic.provable_shoenfieldCompleteTheory_alls_of_isQF`, `FirstOrder.LinearArithmetic.provable_shoenfieldCompleteTheory_alls_iff_models_nat`, `FirstOrder.LinearArithmetic.provable_shoenfieldCompleteTheory_of_isPi_one`, `FirstOrder.LinearArithmetic.provable_shoenfieldCompleteTheory_iff_models_nat_of_isPi_one`, `FirstOrder.LinearArithmetic.provable_shoenfieldCompleteTheory_iff_models_nat_of_isSigma_one`, `FirstOrder.LinearArithmetic.provable_or_provable_not_shoenfieldCompleteTheory_of_isPi_one`, `FirstOrder.LinearArithmetic.provable_or_provable_not_shoenfieldCompleteTheory_of_isSigma_one`: universal and $\Pi_1$-completeness of `shoenfieldCompleteTheory` and syntactic decidability of $\Sigma_1$ and $\Pi_1$ sentences.

**Sources**: [Shoenfield 1958](https://doi.org/10.2307/2964452), *Open sentences and the induction axiom*; [Berarducci & Otero 1996](https://doi.org/10.2307/2275813), *A recursive nonstandard model of normal open induction*; [Macintyre & Marker 1989](https://doi.org/10.1016/0168-0072(89)90025-0), *Primes and their residue rings in models of open induction*


### Parametric Presburger Counting and Woods' Theorem

`PaperLib.ModelTheory.Arithmetic.ParametricCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/ParametricCounting.lean) · 9 public theorems · 12 definitions · 1,474 lines

Formalizes parametric cell decomposition for integer linear arithmetic formulas over `ℕ` and Woods' theorem: counting solutions in `ℕ^k` to quantifier-free integer linear formulas, first-order `Language.presburger` formulas, and semilinear sets parameterized by polynomials yields eventually quasi-polynomial sequences over `ℚ`, together with a boundedness-or-linear-growth dichotomy along exponential sequences `p ^ n`.

**Main declarations**

- `FirstOrder.Presburger.mvPoly_eval_polyParam_isQuasiPolynomial`, `FirstOrder.Presburger.IntQFFormula.eventuallyIsQuasiPolynomial_indicator`
- `FirstOrder.Presburger.IntQFFormula.eventuallyIsQuasiPolynomial_sum_fiber`, `FirstOrder.Presburger.IntQFFormula.eventuallyIsQuasiPolynomial_ncard_fiber`
- `FirstOrder.Language.presburger.eventuallyIsQuasiPolynomial_ncard_fiber`, `FirstOrder.Language.presburger.eventuallyIsQuasiPolynomial_ncard_fiber_id`, `IsSemilinearSet.eventuallyIsQuasiPolynomial_ncard_fiber`
- `EventuallyIsQuasiPolynomial.exists_linear_bound_on_powers`
- `FirstOrder.Presburger.pairsSumEqFormula`, `FirstOrder.Presburger.pairsSumEqFormula_eventuallyIsQuasiPolynomial`

**Sources**: [Woods 2015](https://doi.org/10.1017/jsl.2015.4), *Presburger arithmetic, rational generating functions, and quasi-polynomials*; [Ginsburg & Spanier 1966](https://doi.org/10.2140/pjm.1966.16.285), *Semigroups, Presburger formulas, and languages*; Marker 2002, *Model theory: An introduction*


### Bounded-Rank Formula Recognition and Partial Truth in $\mathsf{PA}$

`PaperLib.ModelTheory.Arithmetic.PartialTruth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/PartialTruth.lean) · 10 public theorems · 7 definitions · 1,025 lines

This module constructs primitive-recursive bounded-rank formula recognition and bounded-depth partial truth predicates for first-order Peano arithmetic (`FirstOrder.Arithmetic.peanoTheory`):

- **Bounded-rank formula recognition (`FirstOrder.Arithmetic.IsRankLeFormulaCode`, `FirstOrder.Arithmetic.isRankLeFormula`)**: for any fixed rank bound `k` and variable arity `m`, the predicate `IsRankLeFormulaCode k m c` recognizing Gödel codes `c = encodeBoundedFormula φ` with `φ.quantifierRank ≤ k` is primitive recursive and strongly represented in `peanoTheory` by an `IsOrderSigma1` formula `isRankLeFormula k m`.
- **Bounded-depth partial truth (`FirstOrder.Arithmetic.satDepth`)**: a family of `Language.arithmetic` formulas `satDepth k` (`&0 = c`, `&1 = m`, `&2 = s`) defining satisfaction for bounded formulas of quantifier rank `≤ k` relative to a $\beta$-coded assignment `s` across every compatible model `M ⊨ peanoTheory`.

**Main declarations**

- `FirstOrder.Arithmetic.IsRankLeFormulaCode`, `FirstOrder.Arithmetic.isRankLeFormulaCode_def`, `FirstOrder.Arithmetic.isRankLeFormulaCode_iff`, `FirstOrder.Arithmetic.primrecPred_isRankLeFormulaCode`, `FirstOrder.Arithmetic.isRankLeFormula`, `FirstOrder.Arithmetic.isOrderSigma1_isRankLeFormula`, `FirstOrder.Arithmetic.isRankLeFormula_natCast_iff`.
- `FirstOrder.Arithmetic.satDepthBody`, `FirstOrder.Arithmetic.satDepth`, `FirstOrder.Arithmetic.satDepth_zero`, `FirstOrder.Arithmetic.satDepth_succ`, `FirstOrder.Arithmetic.satDepth_realize_iff`, `FirstOrder.Arithmetic.satDepth_realize_nat_iff`, `FirstOrder.Arithmetic.not_satDepth_zero_all_self_eq`.

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Krajíček 1995](https://doi.org/10.1017/cbo9780511529948), *Bounded Arithmetic, Propositional Logic and Complexity Theory*; [Smoryński 1977](https://doi.org/10.1016/s0049-237x(08)71123-6), *The Incompleteness Theorems*


### First-Order Peano Arithmetic $\mathsf{PA}$, Definable Extremal Principles, and Overspill

`PaperLib.ModelTheory.Arithmetic.PeanoTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/PeanoTheory.lean) · 52 public theorems · 8 definitions · 880 lines

This module completes the sharpness analysis of parity division on Kaye's nonstandard polynomial semiring `NonnegIntPoly` ($\mathbb{Z}[X]_{\ge 0}$), axiomatizes first-order Peano arithmetic `FirstOrder.Arithmetic.peanoTheory` ($\mathsf{PA}$) by adjoining the parametric first-order induction schema to `paMinusTheory`, proves soundness on `ℕ` and parity division across all models of `peanoTheory` (separating `peanoTheory` from `paMinusTheory`), and establishes definable induction, the definable least-number and bounded-maximum principles, Robinson's strong overspill, undefinability of the standard cut over arbitrary parameter sets, and sharp underspill.

**Main declarations**

- `FirstOrder.Arithmetic.NonnegIntPoly.XElem`, `FirstOrder.Arithmetic.NonnegIntPoly.XGalaxy`, `FirstOrder.Arithmetic.NonnegIntPoly.XGalaxy_le`, `FirstOrder.Arithmetic.NonnegIntPoly.isLeast_XGalaxy`, `FirstOrder.Arithmetic.NonnegIntPoly.not_noMinOrder_nonstandardGalaxy`, `FirstOrder.Arithmetic.NonnegIntPoly.isEmpty_henkin_orderIso`: `[X]_arch` is the least nonstandard galaxy of `NonnegIntPoly`, ruling out `NoMinOrder` and `ℕ ⊕ₗ (ℚ ×ₗ ℤ)`.
- `FirstOrder.Language.BoundedFormula.substBound`, `FirstOrder.Arithmetic.substLastZero`, `FirstOrder.Arithmetic.substLastSucc`, `FirstOrder.Arithmetic.inductionSentence`, `FirstOrder.Arithmetic.peanoInductionSchema`, `FirstOrder.Arithmetic.peanoTheory`, `FirstOrder.Arithmetic.instModelsPaMinusOfPeano`: bound-variable substitution, parametric induction sentences, induction schema, and first-order Peano arithmetic $\mathsf{PA}$.
- `Nat.models_peanoTheory`, `FirstOrder.Arithmetic.realize_paritySentence_of_models_peanoTheory`, `FirstOrder.Arithmetic.hasParityDivision_of_models_paritySentence`, `FirstOrder.Arithmetic.hasParityDivision_of_models_peanoTheory`, `FirstOrder.Arithmetic.hasParityDivision_of_structure_peanoTheory`, `FirstOrder.Arithmetic.NonnegIntPoly.not_models_peanoTheory`, `FirstOrder.Arithmetic.peanoTheory_ne_paMinusTheory`, `FirstOrder.Arithmetic.not_entails_peanoTheory_paMinusTheory`: soundness of `peanoTheory` on `ℕ`, provability of `paritySentence`, and strict separation from `paMinusTheory`.
- `FirstOrder.Arithmetic.definable₁_induction`, `FirstOrder.Arithmetic.definable₁_eq_univ`, `FirstOrder.Arithmetic.definable₁_induction_of_structure`, `FirstOrder.Arithmetic.definable₁_exists_least`, `FirstOrder.Arithmetic.definable₁_exists_isLeast`, `FirstOrder.Arithmetic.definable₁_exists_least_of_structure`, `FirstOrder.Arithmetic.definable₁_exists_greatest_of_bddAbove`, `FirstOrder.Arithmetic.definable₁_exists_isGreatest_of_bddAbove`, `FirstOrder.Arithmetic.definable₁_exists_greatest_of_bddAbove_of_structure`: definable induction, least-number, and bounded-maximum principles over arbitrary parameter sets `A : Set M`.
- `FirstOrder.Arithmetic.finite_of_definable₁_subset_standard`, `FirstOrder.Arithmetic.finite_of_definable₁_subset_range_natCast`, `FirstOrder.Arithmetic.exists_nonstandard_of_definable₁_infinite`, `FirstOrder.Arithmetic.exists_nonstandard_of_definable₁_infinite_preimage`, `FirstOrder.Arithmetic.exists_nonstandard_of_definable₁_eventually`, `FirstOrder.Arithmetic.not_definable₁_range_standardEmbedding`, `FirstOrder.Arithmetic.not_definable₁_compl_range_standardEmbedding`, `FirstOrder.Arithmetic.underspill_of_definable₁`, `FirstOrder.Arithmetic.underspill_of_definable₁_compl_subset`: strong overspill, undefinability of the standard cut, and sharp underspill in nonstandard models of `peanoTheory`.

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*


### Decidability of Presburger Arithmetic and Executable Evaluation on `ℕ`

`PaperLib.ModelTheory.Arithmetic.PresburgerDecidability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/PresburgerDecidability.lean) · 36 public theorems · 13 definitions · 660 lines

Equips `FirstOrder.Language.presburger` and `FirstOrder.Language.orderedPresburger` with canonical `ComputableLanguage` instances, constructs executable Boolean evaluators for Presburger atoms, quantifier-free formulas, and bounded formulas over `ℕ` via Cooper quantifier elimination, establishes a deterministic recursively enumerable axiomatization `computableOrderedPresburgerTheory` semantically equivalent to `orderedPresburgerTheory`, and proves recursion-theoretic decidability (`Theory.IsDecidable`) of `orderedPresburgerTheory`, `Language.orderedPresburger.completeTheory ℕ`, and `Language.presburger.completeTheory ℕ`, together with concrete evaluation and separation witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `FirstOrder.Language.instComputableLanguagePresburger`, `FirstOrder.Language.instComputableLanguageOrderedPresburger`: canonical `ComputableLanguage` instances for `(0, 1, +)` and `(0, 1, +, ≤)`.
- `FirstOrder.OrderedPresburger.PresAtom.evalNat`, `FirstOrder.OrderedPresburger.PresQF.evalNat`, `FirstOrder.OrderedPresburger.evalBoundedFormulaNat`, `FirstOrder.Language.presburger.evalBoundedFormula`: executable Boolean evaluators on `ℕ`.
- `FirstOrder.OrderedPresburger.computableEuclideanDivSentence`, `FirstOrder.OrderedPresburger.computableOrderedPresburgerTheory`: deterministic Euclidean division sentence and recursively enumerable axiomatization of ordered Presburger arithmetic.

**Main results**

- `FirstOrder.OrderedPresburger.PresAtom.evalNat_eq_true_iff`, `FirstOrder.OrderedPresburger.PresQF.evalNat_eq_true_iff`, `FirstOrder.OrderedPresburger.evalBoundedFormulaNat_eq_true_iff`, `FirstOrder.Language.presburger.evalBoundedFormula_eq_true_iff`: exact semantic equivalences for executable evaluation on `ℕ`.
- `FirstOrder.OrderedPresburger.models_computableOrderedPresburgerTheory_iff`, `FirstOrder.OrderedPresburger.computableOrderedPresburgerTheory_isComplete`, `FirstOrder.OrderedPresburger.computableOrderedPresburgerTheory_isRE`, `FirstOrder.OrderedPresburger.computableOrderedPresburgerTheory_isDecidable`, `FirstOrder.OrderedPresburger.orderedPresburgerTheory_isDecidable`, `FirstOrder.OrderedPresburger.completeTheory_nat_isDecidable`, `FirstOrder.OrderedPresburger.completeTheory_nat_isRE`: decidability of ordered Presburger arithmetic and `Th(ℕ, 0, 1, +, ≤)`.
- `FirstOrder.Language.presburger.completeTheory_nat_isDecidable`, `FirstOrder.Language.presburger.completeTheory_nat_isRE`, `FirstOrder.OrderedPresburger.not_isUndecidable_orderedPresburgerTheory`, `FirstOrder.Language.presburger.not_isUndecidable_completeTheory_nat`, `FirstOrder.Language.presburger.evalBoundedFormula_exists_double_four`, `FirstOrder.Language.presburger.evalBoundedFormula_exists_double_three`, `FirstOrder.Language.presburger.exists_decidable_and_undecidable_satisfiable_theory`: Presburger's decidability theorem for `Th(ℕ, 0, 1, +)` and concrete evaluation and separation witnesses.

**Sources**: [Presburger & Jacquette 1991](https://doi.org/10.1080/014453409108837187), *On the completeness of a certain system of arithmetic of whole numbers in which addition occurs as the only operation*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; Marker 2002, *Model theory: An introduction*; [Cooper 1972](https://zbmath.org/?q=an:0258.68046), *Theorem proving in arithmetic without multiplication*


### Cooper Quantifier Elimination and Completeness for Ordered Presburger Arithmetic

`PaperLib.ModelTheory.Arithmetic.PresburgerQE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/PresburgerQE.lean) · 68 public theorems · 48 definitions · 1,465 lines

This module formalizes Cooper-style quantifier elimination for `FirstOrder.OrderedPresburger`'s first-order theory `orderedPresburgerTheory` ($\mathsf{Pr}_{\le}$) in the signature `(0, 1, +, ≤)`, decidability of $\mathsf{Pr}_{\le}$-sentences in every compatible model, canonical algebraic and order extraction from abstract models, completeness `orderedPresburgerTheory_isComplete`, and concrete semantic entailment witnesses.

**Main declarations**

- `FirstOrder.OrderedPresburger.LinExpr`, `FirstOrder.OrderedPresburger.LinExpr.eval`, `FirstOrder.OrderedPresburger.LinExpr.splitLast`, `FirstOrder.OrderedPresburger.LinExpr.substLast`, `FirstOrder.OrderedPresburger.LinExpr.ofTerm`: linear expressions, evaluation, and term compilation.
- `FirstOrder.OrderedPresburger.PresAtom`, `FirstOrder.OrderedPresburger.PresQF`, `FirstOrder.OrderedPresburger.PresQF.toNNF`, `FirstOrder.OrderedPresburger.PresQF.toDNF`: inequality and congruence atoms, quantifier-free formulas, NNF, and DNF.
- `FirstOrder.OrderedPresburger.elimExConjunction`, `FirstOrder.OrderedPresburger.elimExQF`, `FirstOrder.OrderedPresburger.qeBoundedFormula`, `FirstOrder.OrderedPresburger.evalPresQF0`: Cooper lower-bound existential elimination and closed sentence evaluation.
- `FirstOrder.OrderedPresburger.compatibleOrderedPresburgerOfStructure`, `FirstOrder.OrderedPresburger.linearOrderOfOrderedPresburger`, `FirstOrder.OrderedPresburger.addCommMonoidWithOneOfOrderedPresburger`, `FirstOrder.OrderedPresburger.orderedPresburgerTheory_isComplete`: abstract model extraction and completeness of `orderedPresburgerTheory`.

**Sources**: [Cooper 1972](https://zbmath.org/?q=an:0258.68046), *Theorem proving in arithmetic without multiplication*; [Presburger & Jacquette 1991](https://doi.org/10.1080/014453409108837187), *On the completeness of a certain system of arithmetic of whole numbers in which addition occurs as the only operation*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; Marker 2002, *Model theory: An introduction*


### Ordered Presburger Arithmetic, Modular Residues, and Semilinear Definability

`PaperLib.ModelTheory.Arithmetic.PresburgerTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/PresburgerTheory.lean) · 93 public theorems · 27 definitions · 1,038 lines

This module develops the ordered additive signature `FirstOrder.Language.orderedPresburger` (`(0, 1, +, ≤)`) of cardinality `4`, compatible structures (`FirstOrder.OrderedPresburger.CompatibleOrderedPresburger`), the theory `FirstOrder.OrderedPresburger.orderedPresburgerTheory` (`Pr_≤`), algebraic recovery, unique Euclidean division, modular residue homomorphisms `M →+ ZMod d` on models, and explicit `≤` elimination over `ℕ` yielding semilinearity, ultimate periodicity, and undefinability of multiplication, squares, and primes.

**Main declarations**

- `FirstOrder.Language.orderedPresburger`, `FirstOrder.card_orderedPresburger`, `FirstOrder.Language.presburgerToOrderedPresburgerLHom`: ordered Presburger signature `(0, 1, +, ≤)` of cardinality `4` and injective language map from `Language.presburger`.
- `FirstOrder.OrderedPresburger.CompatibleOrderedPresburger`, `FirstOrder.OrderedPresburger.compatibleOrderedPresburgerOf`, `FirstOrder.OrderedPresburger.instCompatibleOrderedPresburgerNat`, `FirstOrder.OrderedPresburger.swappedNatStructure`: compatibility class inducing `OrderedStructure` and `IsExpansionOn`, standard constructor, global `ℕ` instance, and non-compatible `ℕ` witness.
- `FirstOrder.OrderedPresburger.euclideanDivSentence`, `FirstOrder.OrderedPresburger.orderedPresburgerTheory`, `Nat.models_orderedPresburgerTheory`, `FirstOrder.OrderedPresburger.not_models_orderedPresburgerTheory_nnrat`: axiom sentences, theory `Pr_≤`, soundness on `ℕ`, and negative witness on `ℚ≥0`.
- `FirstOrder.OrderedPresburger.addCommMonoidWithOneOfModels`, `FirstOrder.OrderedPresburger.existsUnique_div_mod`, `FirstOrder.OrderedPresburger.divMod`, `FirstOrder.OrderedPresburger.quotient`, `FirstOrder.OrderedPresburger.remainder`, `FirstOrder.OrderedPresburger.modAddMonoidHom`, `FirstOrder.OrderedPresburger.modAddMonoidHom_eq_zero_iff`: algebraic recovery, unique Euclidean division, and bundled modular residue homomorphisms `M →+ ZMod d`.
- `FirstOrder.OrderedPresburger.elimOrderTerm`, `FirstOrder.OrderedPresburger.elimOrderBoundedFormula`, `FirstOrder.OrderedPresburger.realize_elimOrderBoundedFormula`, `FirstOrder.OrderedPresburger.definable_orderedPresburger_iff_definable_presburger`, `FirstOrder.OrderedPresburger.definable_orderedPresburger_iff_isSemilinearSet`, `FirstOrder.OrderedPresburger.definable₁_orderedPresburger_iff_ultimately_periodic`, `FirstOrder.OrderedPresburger.mul_not_definable_orderedPresburger`, `FirstOrder.OrderedPresburger.squares_not_definable₁_orderedPresburger`, `FirstOrder.OrderedPresburger.primes_not_definable₁_orderedPresburger`: explicit elimination of `≤` over `ℕ`, semilinear and ultimate-periodicity characterizations, and undefinability results.

**Sources**: [Presburger & Jacquette 1991](https://doi.org/10.1080/014453409108837187), *On the completeness of a certain system of arithmetic of whole numbers in which addition occurs as the only operation*; [Ginsburg & Spanier 1966](https://doi.org/10.2140/pjm.1966.16.285), *Semigroups, Presburger formulas, and languages*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; Marker 2002, *Model theory: An introduction*; [Michaux & Villemaire 1996](https://doi.org/10.1016/0168-0072(95)00022-4), *Presburger arithmetic and recognizability of sets of natural numbers by automata: New proofs of Cobham's and Semenov's theorems*


### Arithmetized Provability, Exactness over `ℕ`, and HBL Conditions 1 & 2

`PaperLib.ModelTheory.Arithmetic.Provability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/Provability.lean) · 75 public theorems · 18 definitions · 1,436 lines

This module constructs the arithmetized Hilbert proof predicate `prfFormula` and provability predicate `provFormula` for any arithmetically presented first-order theory `ArithTheoryPresentation` over `Language.arithmetic`. It proves exact correspondence with `HilbertProves` and `⊨ᵇ` over `ℕ`, the Hilbert–Bernays–Löb (HBL) derivability conditions 1 and 2, and monotonicity of provability and consistency in `peanoTheory`.

**Main declarations**

- `FirstOrder.Arithmetic.ArithTheoryPresentation`, `FirstOrder.Arithmetic.peanoPresentation`, `FirstOrder.Arithmetic.ArithTheoryPresentation.addSentence`: arithmetically $\Sigma_1$-presented theories over `Language.arithmetic`.
- `FirstOrder.Arithmetic.ArithTheoryPresentation.prfFormula`, `FirstOrder.Arithmetic.ArithTheoryPresentation.provFormula`, `FirstOrder.Arithmetic.ArithTheoryPresentation.conSentence`, `FirstOrder.Arithmetic.ArithTheoryPresentation.conAddSentence`: $\Sigma_1$ proof and provability formulas and $\Pi_1$ consistency sentences.
- `FirstOrder.Arithmetic.ArithTheoryPresentation.realize_provFormula_iff`, `FirstOrder.Arithmetic.ArithTheoryPresentation.realize_conSentence_iff`: exact equivalence with `HilbertProves` and `IsSyntacticallyConsistent` over `ℕ`.
- `FirstOrder.Arithmetic.ArithTheoryPresentation.models_provFormula_of_models` (HBL 1), `FirstOrder.Arithmetic.ArithTheoryPresentation.models_provFormula_mp` (HBL 2), `FirstOrder.Arithmetic.ArithTheoryPresentation.models_provFormula_mono`, `FirstOrder.Arithmetic.ArithTheoryPresentation.models_conSentence_mono`: HBL 1, HBL 2, and monotonicity.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Hilbert & Bernays 1968](https://doi.org/10.1007/978-3-642-86894-8), *Grundlagen der Mathematik I*; [Feferman 1960](https://doi.org/10.4064/fm-49-1-35-92), *Arithmetization of metamathematics in a general setting*; [Smoryński 1977](https://doi.org/10.1016/s0049-237x(08)71123-6), *The Incompleteness Theorems*; [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*; [Löb 1955](https://doi.org/10.2307/2266895), *Solution of a problem of Leon Henkin*


### Arithmetized Deduction Theorem and Consistency-Refutability Equivalence

`PaperLib.ModelTheory.Arithmetic.ProvabilityDeduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/ProvabilityDeduction.lean) · 17 public theorems · 3 definitions · 1,001 lines

This module proves the **Code-Level Internalized Deduction Theorem** inside arbitrary compatible models `M ⊨ peanoTheory`: if `P + a` proves `x` in `M` (at any possibly nonstandard sentence code `a : M`), then `P` proves `impCode(a, x)` in `M`. As corollaries, it establishes both the parameterized consistency-vs-refutability equivalence `M ⊨ Con(P + a) ↔ ¬ M ⊨ Prov_P(¬ a)` and the standard sentence form `peanoTheory ⊨ᵇ Con(P + σ) ⇔ ∼Prov_P(⌈∼σ⌉)`, together with internalized numeral universal instantiation `realize_provFormula_allInst_numeral`.

**Main declarations**

- `FirstOrder.Arithmetic.ArithTheoryPresentation.realize_provFormula_allInst_numeral`: internalized universal instantiation at arbitrary `n : M` in `M ⊨ peanoTheory`.
- `FirstOrder.Arithmetic.ArithTheoryPresentation.realize_provFormula_imp_of_prfAddCode`: Code-Level Internalized Deduction Theorem in `M ⊨ peanoTheory`.
- `ArithTheoryPresentation.realize_conAddCodeFormula_iff_not_provFormula_negCode`: code-level consistency-vs-refutability equivalence `Con(P + a) ↔ ¬ Prov_P(¬ a)`.
- `FirstOrder.Arithmetic.ArithTheoryPresentation.realize_conAddSentence_iff_not_provFormula_not`, `FirstOrder.Arithmetic.ArithTheoryPresentation.models_conAddSentence_iff_not_provFormula_not`: sentence-level consistency-vs-refutability equivalence in `peanoTheory`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Feferman 1960](https://doi.org/10.4064/fm-49-1-35-92), *Arithmetization of metamathematics in a general setting*; [Hilbert & Bernays 1968](https://doi.org/10.1007/978-3-642-86894-8), *Grundlagen der Mathematik I*


### First-Order Arithmetic and $\Sigma_1$-Representability of R.E. Predicates

`PaperLib.ModelTheory.Arithmetic.Representability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/Representability.lean) · 10 public theorems · 7 definitions · 814 lines

This module defines the first-order language `PaperLib.FirstOrder.Language.arithmetic` of ordered semiring arithmetic `(0, 1, +, *, ≤)`, equips `ℕ` with its standard structure, defines the class `IsOrderSigma1` of bounded-universal existential arithmetic formulas, and proves Gödel's $\Sigma_1$-representability theorem for every recursively enumerable predicate (`REPred`) on `ℕ` under standard Lean axioms.

**Main definitions**

- `PaperLib.FirstOrder.semiringFunc`, `PaperLib.FirstOrder.Language.semiring`, `PaperLib.FirstOrder.Language.arithmetic`: function symbols `0, 1, +, *` and the ordered first-order arithmetic language `semiring.sum Language.order`.
- `PaperLib.FirstOrder.Arithmetic.IsOrderSigma1`: inductive class of $\Sigma_1$ formulas of `Language.arithmetic` built from atomic and negated-atomic formulas via `⊓`, `⊔`, `∃'`, and bounded universal quantification `∀ x, x + 1 ≤ t → φ`.
- `PaperLib.FirstOrder.Arithmetic.pairFormula`, `PaperLib.FirstOrder.Arithmetic.betaFormula`: explicit $\Sigma_1$ formulas representing `Nat.pair` and Gödel's `Nat.beta` function in `ℕ`.

**Main results**

- `PaperLib.FirstOrder.Arithmetic.realize_pairFormula_iff`, `PaperLib.FirstOrder.Arithmetic.realize_betaFormula_iff`: exact realization equivalences for `pairFormula` and `betaFormula` on `ℕ`.
- `PaperLib.FirstOrder.Arithmetic.exists_isOrderSigma1_of_natPartrec`: every `Nat.Partrec` partial function has a $\Sigma_1$-definable graph in `(ℕ, 0, 1, +, *, ≤)`.
- `PaperLib.FirstOrder.Arithmetic.exists_isOrderSigma1_of_rePred`: every `REPred` predicate on `ℕ` is represented by a unary `IsOrderSigma1` formula of `Language.arithmetic`.

**Sources**: [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Troelstra & Schwichtenberg 2000](https://zbmath.org/?q=an%3A0957.03053), *Basic Proof Theory*


### Diagonalization in Weak Arithmetic, $\Sigma_1$ Normal Form, and Parameterized Provability

`PaperLib.ModelTheory.Arithmetic.RobinsonDiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/RobinsonDiagonal.lean) · 32 public theorems · 6 definitions · 1,045 lines

This module bridges `PaperLib.ModelTheory.Arithmetic` and `PaperLib.ModelTheory.SequentialTheory` across three foundational developments:

1. **Diagonal Lemma over `theoryR`, `robinsonQ`, and `paMinusTheory` (including $\Sigma_n/\Pi_n$ preservation)**: proves the Gödel–Carnap Diagonal Lemma semantically entailed by Tarski–Mostowski–Robinson's `theoryR`, Robinson's `robinsonQ`, and `paMinusTheory`, together with bounded-minimization `IsArithSigma 1` strong representation of `diagSub` preserving `IsArithSigma n` and `IsArithPi n` for all `1 ≤ n`.
2. **$\mathsf{PA}$-provable $\Sigma_1$ normal form and `ArithTheoryPresentation.provSigma1Formula`**: proves that every `IsOrderSigma1` formula is `peanoTheory`-provably equivalent to `∃' Δ` for an `IsOrderDelta0` formula `Δ`, yielding a canonical syntactic `IsArithSigma 1` provability predicate `P.provSigma1Formula` for every `P : ArithTheoryPresentation` satisfying exactness over `ℕ`, HBL 1 over `theoryR` / `robinsonQ`, and HBL 2 and Löb's Theorem over `peanoTheory`.
3. **Parameterized single-axiom provability `P.provAddCodeFormula` and `P.provAddCodeSigma1Formula`**: equates `P.provAddCodeFormula` at `encodeSentence θ` with `(P.addSentence θ).provFormula` in every compatible structure (and hence over `paMinusTheory` and `ℕ`).

**Main declarations**

- `FirstOrder.Arithmetic.realize_substNumeral_evalNumeral_iff`: realization of `substNumeral` via `evalNumeral` in any `Language.arithmetic`-structure.
- `FirstOrder.Arithmetic.exists_theoryR_diagonal_fixedPoint`, `FirstOrder.Arithmetic.exists_robinsonQ_diagonal_fixedPoint`, `FirstOrder.Arithmetic.exists_paMinus_diagonal_fixedPoint`: Gödel–Carnap Diagonal Lemma over `theoryR`, `robinsonQ`, and `paMinusTheory`.
- `FirstOrder.Arithmetic.exists_theoryR_diagonal_fixedPoint_isArithSigma`, `FirstOrder.Arithmetic.exists_robinsonQ_diagonal_fixedPoint_isArithSigma`, `FirstOrder.Arithmetic.exists_pa_diagonal_fixedPoint_isArithSigma`, `FirstOrder.Arithmetic.exists_theoryR_diagonal_fixedPoint_isArithPi`, `FirstOrder.Arithmetic.exists_robinsonQ_diagonal_fixedPoint_isArithPi`, `FirstOrder.Arithmetic.exists_pa_diagonal_fixedPoint_isArithPi`: $\Sigma_n$- and $\Pi_n$-preserving Diagonal Lemmas for `1 ≤ n`.
- `FirstOrder.Arithmetic.isOrderSigma1_exists_isOrderDelta0_of_models_peanoTheory`: $\mathsf{PA}$-provable normal form reducing `IsOrderSigma1` to `∃' Δ` with `Δ.IsOrderDelta0`.
- `FirstOrder.Arithmetic.ArithTheoryPresentation.provSigma1Formula`, `FirstOrder.Arithmetic.ArithTheoryPresentation.isArithSigma_one_provSigma1Formula`, `FirstOrder.Arithmetic.ArithTheoryPresentation.isArithPi_one_not_provSigma1Formula`, `FirstOrder.Arithmetic.ArithTheoryPresentation.peanoTheory_models_provSigma1Formula_iff`, `FirstOrder.Arithmetic.ArithTheoryPresentation.realize_provSigma1Formula_iff`, `FirstOrder.Arithmetic.ArithTheoryPresentation.models_theoryR_provSigma1Formula_of_models`, `FirstOrder.Arithmetic.ArithTheoryPresentation.models_robinsonQ_provSigma1Formula_of_models`, `FirstOrder.Arithmetic.ArithTheoryPresentation.models_of_models_provSigma1Formula_imp`: syntactic `IsArithSigma 1` provability predicate and HBL/Löb interface.
- `FirstOrder.Arithmetic.ArithTheoryPresentation.provAddCodeFormula`, `FirstOrder.Arithmetic.ArithTheoryPresentation.provAddCodeSigma1Formula`, `FirstOrder.Arithmetic.ArithTheoryPresentation.realize_provAddCodeFormula_eq_addSentence`, `FirstOrder.Arithmetic.ArithTheoryPresentation.realize_provAddCodeFormula_iff`: parameterized provability for single-sentence extensions `P + θ`.

**Sources**: [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Smoryński 1977](https://doi.org/10.1016/s0049-237x(08)71123-6), *The Incompleteness Theorems*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Feferman 1960](https://doi.org/10.4064/fm-49-1-35-92), *Arithmetization of metamathematics in a general setting*


### Discrete Ordered Semirings, Robinson's Base Theory $\mathsf{PA}^-$, and Kaye's Semiring

`PaperLib.ModelTheory.Arithmetic.RobinsonSemiring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/RobinsonSemiring.lean) · 75 public theorems · 26 definitions · 974 lines

This module axiomatizes the finite first-order base theory `FirstOrder.Arithmetic.paMinusTheory` ($\mathsf{PA}^-$) in `FirstOrder.Language.arithmetic` (`(0, 1, +, *, ≤)`), characterizes its models algebraically as nontrivial strictly ordered, canonically ordered commutative semirings with successor `x ↦ x + 1`, constructs the canonical end-extension `ℕ ↪[Language.arithmetic] M` and resulting $\Delta_0$-absoluteness, $\Sigma_1$-completeness, and $\Pi_1$-reflection, and builds Kaye's nonstandard polynomial semiring `NonnegIntPoly` ($\mathbb{Z}[X]_{\ge 0}$) refuting `paritySentence`.

**Main declarations**

- `FirstOrder.Arithmetic.addAssocSentence`, `FirstOrder.Arithmetic.addCommSentence`, `FirstOrder.Arithmetic.addZeroSentence`, `FirstOrder.Arithmetic.mulAssocSentence`, `FirstOrder.Arithmetic.mulCommSentence`, `FirstOrder.Arithmetic.mulOneSentence`, `FirstOrder.Arithmetic.mulZeroSentence`, `FirstOrder.Arithmetic.leftDistribSentence`, `FirstOrder.Arithmetic.zeroNeOneSentence`, `FirstOrder.Arithmetic.addLtAddRightSentence`, `FirstOrder.Arithmetic.mulLtMulRightPosSentence`, `FirstOrder.Arithmetic.leIffExistsAddSentence`, `FirstOrder.Arithmetic.discreteArithSentence`, `FirstOrder.Arithmetic.paritySentence`, `FirstOrder.Arithmetic.paMinusTheory`, `FirstOrder.Arithmetic.paMinusTheory_finite`: first-order axiom sentences of $\mathsf{PA}^-$, parity sentence, and finite theory.
- `FirstOrder.Arithmetic.models_paMinusTheory_iff`, `FirstOrder.Arithmetic.models_paMinusTheory_of_discreteOrderedSemiring`, `Nat.models_paMinusTheory`, `FirstOrder.Arithmetic.commSemiringOfPaMinus`, `FirstOrder.Arithmetic.linearOrderOfPaMinus`, `FirstOrder.Arithmetic.isStrictOrderedRingOfPaMinus`, `FirstOrder.Arithmetic.canonicallyOrderedAddOfPaMinus`, `FirstOrder.Arithmetic.succAddOrderOfPaMinus`, `FirstOrder.Arithmetic.not_models_paMinusTheory_nnrat`: algebraic characterization, soundness on `ℕ`, canonical extractors on abstract models, and negative witness on `ℚ≥0`.
- `FirstOrder.Arithmetic.standardEmbeddingOfDiscrete`, `FirstOrder.Arithmetic.standardEmbedding`, `FirstOrder.Arithmetic.isEndExtension_standardEmbedding`, `FirstOrder.Arithmetic.nonempty_equiv_nat_iff_surjective_standardEmbedding`, `FirstOrder.Arithmetic.isCofinal_standardEmbedding_iff_surjective`: standard numeral end extension into discrete ordered semirings and abstract models of `paMinusTheory` (re-exporting `FirstOrder.Arithmetic.mem_range_natCast_of_le_natCast` and `FirstOrder.Arithmetic.natCast_lt_of_notMem_range` from `GalaxyOrder`).
- `FirstOrder.Arithmetic.realize_isOrderDelta0_standardEmbedding_iff`, `FirstOrder.Arithmetic.models_of_isOrderDelta0_iff`, `FirstOrder.Arithmetic.realize_isOrderSigma1_of_nat`, `FirstOrder.Arithmetic.models_of_isOrderSigma1`, `FirstOrder.Arithmetic.realize_nat_of_isOrderPi1`, `FirstOrder.Arithmetic.nat_models_of_isOrderPi1`: $\Delta_0$-absoluteness, $\Sigma_1$-completeness, and $\Pi_1$-reflection between `ℕ` and models of `paMinusTheory`.
- `FirstOrder.Arithmetic.nonnegIntPolySubsemiring`, `FirstOrder.Arithmetic.NonnegIntPoly`, `FirstOrder.Arithmetic.NonnegIntPoly.val`, `FirstOrder.Arithmetic.NonnegIntPoly.mk`, `FirstOrder.Arithmetic.NonnegIntPoly.X`, `FirstOrder.Arithmetic.NonnegIntPoly.models_paMinusTheory`, `FirstOrder.Arithmetic.NonnegIntPoly.natCast_lt_X`, `FirstOrder.Arithmetic.NonnegIntPoly.not_surjective_standardEmbedding`, `FirstOrder.Arithmetic.NonnegIntPoly.not_exists_even_or_odd_X`, `FirstOrder.Arithmetic.NonnegIntPoly.not_realize_paritySentence_nonnegIntPoly`: Kaye's nonstandard polynomial semiring $\mathbb{Z}[X]_{\ge 0}$ and independence of parity division.

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*


### Ultimately Periodic Sets, Minimal Periods, and Semilinear Fiber Periodicity

`PaperLib.ModelTheory.Arithmetic.SemilinearFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/SemilinearFiber.lean) · 24 public theorems · 3 definitions · 501 lines

Flags: 1 formalization caveat

This module develops combinatorial and model-theoretic infrastructure for ultimately periodic subsets of `ℕ` (`Set.IsUltimatelyPeriodic`), minimal positive eventual periods (`Set.minimalPeriod`), and uniform vertical fiber periodicity of two-dimensional linear and semilinear sets (`Set.verticalFiber`, `IsLinearSet.exists_uniform_verticalFiber_period`, `IsSemilinearSet.exists_uniform_verticalFiber_period`), yielding an effective unbounded fiber period obstruction to semilinearity and Presburger definability together with a separating constant-period non-semilinear witness.

**Main definitions**

- `Set.IsUltimatelyPeriodic`: ultimate periodicity predicate on `Set ℕ`.
- `Set.minimalPeriod`: minimal positive eventual period of an ultimately periodic subset of `ℕ` (with fallback value `0` on non-ultimately periodic sets).
- `Set.verticalFiber`: vertical fiber `{y | (x, y) ∈ S}` of a binary relation `S : Set (α × β)`.

**Main results**

- `Set.isSemilinearSet_iff_isUltimatelyPeriodic`, `Set.IsUltimatelyPeriodic.union`: equivalence between 1-dimensional semilinearity and ultimate periodicity, and closure under binary unions.
- `Set.minimalPeriod_pos`, `Set.exists_threshold_minimalPeriod`, `Set.minimalPeriod_le_of_period`, `Set.minimalPeriod_dvd_of_period`, `Set.minimalPeriod_eq_of_period`: positivity, attainment, minimality, and divisibility of every eventual period by `Set.minimalPeriod`.
- `IsLinearSet.exists_uniform_verticalFiber_period`, `IsSemilinearSet.exists_uniform_verticalFiber_period`: uniform eventual period bound across all vertical fibers of linear and semilinear subsets of `ℕ × ℕ`.
- `not_isSemilinearSet_of_unbounded_verticalFiber_period`, `not_definable_presburger_of_unbounded_verticalFiber_period`, `not_definable_orderedPresburger_of_unbounded_verticalFiber_period`: unbounded fiber period obstructions to semilinearity and definability in Presburger and ordered Presburger arithmetic.
- `not_isSemilinearSet_of_constant_verticalFiber_period_witness`: separating witness showing that uniformly bounded minimal fiber periods alone do not imply semilinearity.

**Sources**: [Ginsburg & Spanier 1966](https://doi.org/10.2140/pjm.1966.16.285), *Semigroups, Presburger formulas, and languages*; [Michaux & Villemaire 1996](https://doi.org/10.1016/0168-0072(95)00022-4), *Presburger arithmetic and recognizability of sets of natural numbers by automata: New proofs of Cobham's and Semenov's theorems*; Eilenberg & Sch\"utzenberger 1969, *Rational sets in commutative monoids*


### First-Order Languages of Semirings and Ordered Arithmetic

`PaperLib.ModelTheory.Arithmetic.SemiringLanguage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/SemiringLanguage.lean) · 146 public theorems · 46 definitions · 1,237 lines

This module defines the purely algebraic first-order language of semirings `FirstOrder.Language.semiring` (`(0, 1, +, *)`) and its relational expansion `FirstOrder.Language.arithmetic` (`(0, 1, +, *, ≤)`), together with commuting symbol-injective language homomorphisms, multivariate polynomial compilation of terms over `ℕ`, compatible structures and extractors, and bundled first-order isomorphism equivalences.

**Main declarations**

- `FirstOrder.semiringFunc`, `FirstOrder.Language.semiring`, `FirstOrder.Language.arithmetic`: semiring function symbols `(0, 1, +, *)`, the algebraic semiring language, and the ordered arithmetic language `Language.semiring.sum Language.order`.
- `FirstOrder.Language.card_semiring`, `FirstOrder.Language.card_arithmetic`, `FirstOrder.Language.presburgerToSemiringLHom`, `FirstOrder.Language.semiringToRingLHom`, `FirstOrder.Language.semiringToArithmeticLHom`, `FirstOrder.Language.presburgerToArithmeticLHom`, `FirstOrder.Language.arithmeticToOrderedRingLHom`: symbol cardinalities (`4` and `5`) and commuting symbol-injective language homomorphisms.
- `FirstOrder.Semiring.toMvPolynomial`, `FirstOrder.Semiring.ofMvPolynomial`, `FirstOrder.Arithmetic.toMvPolynomial`, `FirstOrder.Arithmetic.ofMvPolynomial`: right-invertible compilation `Term α → MvPolynomial α ℕ` and `Term.realize = MvPolynomial.aeval` evaluation.
- `FirstOrder.Semiring.CompatibleSemiring`, `FirstOrder.Arithmetic.CompatibleArithmetic`, `FirstOrder.Semiring.languageEquivEquivRingEquiv`, `FirstOrder.Arithmetic.languageEquivEquivOrderRingIso`, `FirstOrder.Arithmetic.embeddingOfOrderRingHom`: compatible structure classes, extractors, isomorphism bijections `(R ≃[L] S) ≃ (R ≃+* S)` / `(R ≃+*o S)`, and embeddings.

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*


### Formalized $\Delta_0$- and $\Sigma_1$-Completeness in Peano Arithmetic

`PaperLib.ModelTheory.Arithmetic.Sigma1Completeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/Sigma1Completeness.lean) · 6 public theorems · 0 definitions · 798 lines

This module proves formalized $\Delta_0$-completeness (both positive and negative) and formalized $\Sigma_1$-completeness inside Peano arithmetic's provability predicate `peanoPresentation.provFormula`, uniformly in every compatible model `M ⊨ peanoTheory`.

**Main results**

- `realize_provFormula_of_isOrderDelta0_vec`: simultaneous positive and negative formalized $\Delta_0$-completeness for arbitrary $k$-ary $\Delta_0$ formulas and vectors `xs : Fin k → M`.
- `realize_provFormula_of_isOrderSigma1_vec`: formalized $\Sigma_1$-completeness for arbitrary $k$-ary $\Sigma_1$ formulas and vectors `xs : Fin k → M`.
- `realize_provFormula_substNum_of_isOrderSigma1`: unary parametric $\Sigma_1$-completeness via `substNumVarFormula` at arbitrary (possibly nonstandard) elements `x : M`.
- `realize_provFormula_substNumeral_of_isOrderSigma1`: unary $\Sigma_1$-completeness at standard numerals `n : ℕ`.
- `models_provFormula_of_isOrderSigma1`: sentence-level $\Sigma_1$-completeness `peanoTheory ⊨ᵇ σ ⟹ Prov_PA(⌈σ⌉)`.
- `ArithTheoryPresentation.models_provFormula_of_isOrderSigma1`: sentence-level $\Sigma_1$-completeness for any presentation `P` provably extending `peanoPresentation`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Smoryński 1977](https://doi.org/10.1016/s0049-237x(08)71123-6), *The Incompleteness Theorems*; [Hilbert & Bernays 1968](https://doi.org/10.1007/978-3-642-86894-8), *Grundlagen der Mathematik I*


### Definable Skolem Closure, Prime Models, and Superminimal Extensions in Arithmetic

`PaperLib.ModelTheory.Arithmetic.SkolemClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/SkolemClosure.lean) · 38 public theorems · 10 definitions · 1,006 lines

This module develops definable closure under unary predicate expansions, pointwise definability criteria for prime models (`PaperLib.FirstOrder.Language.Theory.IsPrimeModel` on `L.completeTheory M`), superminimal elementary extensions over general first-order languages, and the arithmetic Skolem closure theory of models of first-order Peano arithmetic (`FirstOrder.Arithmetic.peanoTheory`). All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `FirstOrder.Language.ElementarySubstructure.IsSuperminimal`: superminimality predicate for an elementary substructure `S`, requiring `L.dcl M {b} = Set.univ` for every `b ∉ S`.
- `FirstOrder.Language.ElementaryEmbedding.IsSuperminimal`: superminimality predicate for an elementary embedding `f : M ↪ₑ[L] N`, defined as superminimality of its elementary range.
- `FirstOrder.Arithmetic.dclSubstructure`: the Skolem-closure elementary substructure of a model `M ⊨ peanoTheory` on carrier `Language.arithmetic.dcl M A`.

**Main results**

- `FirstOrder.Language.dcl_subset_withUnaryPred`, `FirstOrder.Language.definable_withUnaryPred_iff_of_definable₁`, `FirstOrder.Language.definable₁_withUnaryPred_iff_of_definable₁`, `FirstOrder.Language.dcl_withUnaryPred_eq_of_definable₁`, `FirstOrder.Language.dcl_withUnaryPred_empty`, `FirstOrder.Language.dcl_withUnaryPred_univ`, `FirstOrder.Language.definable_withUnaryPred_compl_iff`, `FirstOrder.Language.dcl_withUnaryPred_compl`: invariance of `Set.Definable` and `FirstOrder.Language.dcl` under definable unary predicate expansions and complementation.
- `FirstOrder.Language.nonempty_elementaryEmbedding_of_dcl_empty_eq_univ`, `FirstOrder.Language.isPrimeModel_completeTheory_of_dcl_empty_eq_univ`, `FirstOrder.Language.isPrimeModel_completeTheory_iff_dcl_empty_eq_univ_of_meetsDefinable`, `FirstOrder.Language.ElementarySubstructure.IsSuperminimal.eq_or_eq_top`: pointwise `∅`-definability criteria for prime models of complete theories and maximality of superminimal elementary substructures.
- `FirstOrder.Arithmetic.zero_mem_dcl`, `FirstOrder.Arithmetic.standardEmbedding_mem_dcl`, `FirstOrder.Arithmetic.dcl_empty_eq_dcl_singleton_zero`, `FirstOrder.Arithmetic.dcl_withUnaryPred_empty_eq_dcl_withUnaryPred_singleton_zero`, `FirstOrder.Arithmetic.meetsDefinable_dcl`, `FirstOrder.Arithmetic.coe_dclSubstructure`, `FirstOrder.Arithmetic.mem_dclSubstructure_iff`: standard numerals in definable closure and Tarski–Vaught closure of `Language.arithmetic.dcl M A` in models of `peanoTheory`.
- `FirstOrder.Arithmetic.dcl_pair_eq`, `FirstOrder.Arithmetic.dcl_withUnaryPred_pair_eq`, `FirstOrder.Arithmetic.exists_singleton_dcl_eq_of_finset`, `FirstOrder.Arithmetic.countable_dcl_singleton`, `FirstOrder.Arithmetic.countable_dcl_of_countable`, `FirstOrder.Arithmetic.countable_of_dcl_singleton_eq_univ`, `FirstOrder.Arithmetic.countable_of_isSuperminimal_of_ne_top`, `FirstOrder.Arithmetic.countable_of_isSuperminimal_of_not_surjective`: finite parameter coding via Cantor pairing and countability of definable closures and ambient superminimal extensions.
- `FirstOrder.Arithmetic.isPrimeModel_iff_dcl_empty_eq_univ`, `FirstOrder.Arithmetic.isPrimeModel_iff_forall_elementarySubstructure_eq_top`, `FirstOrder.Arithmetic.isPrimeModel_nat`, `FirstOrder.Arithmetic.nonstandard_of_not_isPrimeModel`, `FirstOrder.Arithmetic.isProperEndExtension_standardEmbedding_of_not_isPrimeModel`, `FirstOrder.Arithmetic.exists_countable_nonPrime_model_peanoTheory`: characterizations of prime models of Peano arithmetic, primality of `ℕ`, nonstandardness of non-prime models, and existence of countable non-prime models of `peanoTheory`.

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; Marker 2002, *Model theory: An introduction*


### The Standard Cut and Kanovei's Neutrality Theorem in Models of Peano Arithmetic

`PaperLib.ModelTheory.Arithmetic.StandardCutNeutrality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/StandardCutNeutrality.lean) · 11 public theorems · 6 definitions · 888 lines

This module formalizes the canonical standard cut (`FirstOrder.Arithmetic.standardCut`) of a model of $\mathsf{PA}^-$, unconditional standard-model neutrality, bounded-cut sharpness, and Kanovei's standard-cut neutrality theorem in arbitrary models `M ⊨ peanoTheory`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Standard cut (`FirstOrder.Arithmetic.standardCut`)**: the range of the canonical initial-segment embedding `standardEmbedding M : ℕ ↪[Language.arithmetic] M` in any model `M ⊨ paMinusTheory`, together with membership, surjectivity, standard-model (`standardCut ℕ = Set.univ`), and downward-closure (`isLowerSet_standardCut`) lemmas.
- **Unconditional standard-model base case (`standardCut_dcl_eq_of_surjective_standardEmbedding`, `nat_standardCut_dcl_eq`)**: whenever `standardEmbedding M` is surjective (in particular for `M = ℕ`), replacing atomic occurrences of the adjoined unary predicate by `⊤` eliminates the predicate syntactically and yields $\mathrm{dcl}^{(M, \omega)}(A) = \mathrm{dcl}^M(A)$.
- **Bounded-cut sharpness counterexample (`exists_bounded_cut_dcl_ne_peanoTheory`)**: neutrality fails if the standard cut is replaced by an arbitrary nonempty proper downward-closed initial segment $I \subset M$: in a model `M ⊨ peanoTheory` of cardinality $\aleph_1$, $\mathrm{dcl}^M(\emptyset)$ is countable, so choosing $c \notin \mathrm{dcl}^M(\emptyset)$ and $I = \{x \in M \mid x \le c\}$ produces a nonempty proper downward-closed cut whose maximum $c$ lies in $\mathrm{dcl}^{(M, I)}(\emptyset) \setminus \mathrm{dcl}^M(\emptyset)$.
- **Bounded-rank invariance and Kanovei's neutrality theorem (`lpaxRealize_iff_of_boundedRankEquiv`, `standardCut_dcl_eq`)**: in every model `M ⊨ peanoTheory` across any universe, tuples agreeing on `Language.arithmetic`-formulas of quantifier rank `≤ r` agree on `(Language.withUnaryPred Language.arithmetic)`-formulas of quantifier rank `≤ r` in `(M, standardCut M)` (via overspill over `satDepth`), and by underspill every singleton `A`-definable in `(M, standardCut M)` is already `A`-definable in `Language.arithmetic`, yielding $\mathrm{dcl}^{(M, \omega_M)}(A) = \mathrm{dcl}^M(A)$ for every `A : Set M`.

**Main definitions**

- `FirstOrder.Arithmetic.standardCut`: canonical standard cut $\omega_M \subseteq M$ of a model `M ⊨ paMinusTheory`.

**Main results**

- `FirstOrder.Arithmetic.standardCut_def`, `FirstOrder.Arithmetic.mem_standardCut_iff`, `FirstOrder.Arithmetic.standardEmbedding_mem_standardCut`, `FirstOrder.Arithmetic.standardCut_eq_univ_iff`, `FirstOrder.Arithmetic.standardCut_nat`, `FirstOrder.Arithmetic.isLowerSet_standardCut`: membership, standard-model exhaustion, and downward-closure properties of `standardCut`.
- `FirstOrder.Arithmetic.standardCut_dcl_eq_of_surjective_standardEmbedding`, `FirstOrder.Arithmetic.nat_standardCut_dcl_eq`: unconditional standard-model definable-closure neutrality.
- `FirstOrder.Arithmetic.exists_bounded_cut_dcl_ne_peanoTheory`: sharpness counterexample for bounded nonempty proper downward-closed cuts in uncountable models of `peanoTheory`.
- `FirstOrder.Arithmetic.lpaxRealize_iff_of_boundedRankEquiv`, `FirstOrder.Arithmetic.standardCut_dcl_eq`: bounded quantifier-rank invariance of `(M, standardCut M)` and Kanovei's standard-cut neutrality theorem for definable closure.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Explicit $\Sigma_1$ Numeral-Coding and Variable-Substitution Predicates

`PaperLib.ModelTheory.Arithmetic.SubstCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/SubstCoding.lean) · 38 public theorems · 6 definitions · 1,477 lines

This module constructs explicit `IsOrderSigma1` formulas in `Language.arithmetic` representing numeral Gödel-code generation (`numeralCodeFormula`), code-level term substitution (`substVarTermExplicit`), code-level formula substitution (`substVarFormulaExplicit`), and code-level numeral substitution (`substNumVarFormula`). Unlike opaque primitive-recursive graph predicates, these explicit $\beta$-table definitions satisfy $\mathsf{PA}$-provable totality, functionality, exactness over `ℕ`, and full structural recursion equations inside every compatible model `M ⊨ peanoTheory`, including at nonstandard elements.

**Main declarations**

- `FirstOrder.Arithmetic.lt_of_pairFormula_pos_left`, `FirstOrder.Arithmetic.exists_betaFormula_concat_of_models_peanoTheory`: Cantor-pair strict monotonicity and $\beta$-sequence concatenation inside arbitrary `M ⊨ peanoTheory`.
- `FirstOrder.Arithmetic.numeralCodeFormula`, `FirstOrder.Arithmetic.isOrderSigma1_numeralCodeFormula`, `FirstOrder.Arithmetic.existsUnique_numeralCodeFormula_of_models_peanoTheory`, `FirstOrder.Arithmetic.realize_numeralCodeFormula_iff`, `FirstOrder.Arithmetic.realize_numeralCodeFormula_zero`, `FirstOrder.Arithmetic.realize_numeralCodeFormula_succ`: explicit $\Sigma_1$ numeral-code graph.
- `FirstOrder.Arithmetic.substVarTermExplicit`, `FirstOrder.Arithmetic.isOrderSigma1_substVarTermExplicit`, `FirstOrder.Arithmetic.existsUnique_substVarTermExplicit_of_models_peanoTheory`, `FirstOrder.Arithmetic.realize_substVarTermExplicit_iff`: explicit $\Sigma_1$ term substitution with structural recursion lemmas in every `M ⊨ peanoTheory`.
- `FirstOrder.Arithmetic.substVarFormulaExplicit`, `FirstOrder.Arithmetic.isOrderSigma1_substVarFormulaExplicit`, `FirstOrder.Arithmetic.existsUnique_substVarFormulaExplicit_of_models_peanoTheory`, `FirstOrder.Arithmetic.realize_substVarFormulaExplicit_iff`: explicit $\Sigma_1$ formula substitution with structural recursion lemmas in every `M ⊨ peanoTheory`.
- `FirstOrder.Arithmetic.substNumVarFormula`, `FirstOrder.Arithmetic.isOrderSigma1_substNumVarFormula`, `FirstOrder.Arithmetic.existsUnique_substNumVarFormula_of_models_peanoTheory`, `FirstOrder.Arithmetic.realize_substNumVarFormula_iff`: explicit $\Sigma_1$ numeral substitution for formulas with full structural recursion equations in every `M ⊨ peanoTheory`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Feferman 1960](https://doi.org/10.4064/fm-49-1-35-92), *Arithmetization of metamathematics in a general setting*


### Iterated Numeral-Vector Substitution and Bound-Variable Transfer in $\mathsf{PA}$

`PaperLib.ModelTheory.Arithmetic.SubstNumVec` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/SubstNumVec.lean) · 44 public theorems · 3 definitions · 834 lines

This module develops iterated numeral-vector substitution (`TermSubstNumVec`, `SubstNumVec`) on term and formula Gödel codes inside arbitrary compatible models `M ⊨ peanoTheory`, together with bound-variable lifting, substitution commutation (`substLastZero`, `substLastSucc`), and internalized instantiation of universally quantified `peanoTheory` theorems.

**Main declarations**

- `FirstOrder.Arithmetic.TermSubstNumVec`, `FirstOrder.Arithmetic.SubstNumVec`: iterated numeral-vector substitution predicates on term and formula codes inside compatible models `M ⊨ peanoTheory`.
- `FirstOrder.Arithmetic.existsUnique_termSubstNumVec`, `FirstOrder.Arithmetic.existsUnique_substNumVec`: totality and functionality in `M ⊨ peanoTheory`.
- `FirstOrder.Arithmetic.termSubstNumVec_isTermCode0`: closedness of numeral-substituted term codes.
- `FirstOrder.Arithmetic.liftMidFormula`, `FirstOrder.Arithmetic.substNumVec_substBound_of_vars`, `FirstOrder.Arithmetic.substNumVec_substLastZero`, `FirstOrder.Arithmetic.substNumVec_substLastSucc`: bound-variable substitution commutation.
- `FirstOrder.Arithmetic.realize_provFormula_of_models_substNumVec`: internalized instantiation of universally quantified `peanoTheory` theorems at arbitrary numeral vectors in `M`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### Primitive-Recursive Syntax Coding for First-Order Arithmetic Proofs

`PaperLib.ModelTheory.Arithmetic.SyntaxCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/SyntaxCoding.lean) · 49 public theorems · 22 definitions · 1,110 lines

This module establishes primitive-recursive Gödel-code combinators, term/formula recognizers, and code-level variable shifting and substitution operations matching `weakenLast`, `substLast`, `substLastZero`, and `substLastSucc` in `Language.arithmetic`.

**Main declarations**

- `FirstOrder.Arithmetic.botCode`, `FirstOrder.Arithmetic.negCode`, `FirstOrder.Arithmetic.impCode`, `FirstOrder.Arithmetic.allCode`, `FirstOrder.Arithmetic.infCode`, `FirstOrder.Arithmetic.allsCode`: explicit primitive-recursive Gödel-code combinators matching `encodeBoundedFormula`.
- `FirstOrder.Arithmetic.covEval`, `FirstOrder.Arithmetic.mapTermCode`, `FirstOrder.Arithmetic.mapFormulaCode`: generic primitive-recursive course-of-values and term/formula-code homomorphisms on `ℕ`.
- `FirstOrder.Arithmetic.IsTermCode`, `FirstOrder.Arithmetic.IsFormulaCode`, `FirstOrder.Arithmetic.primrecRel_isTermCode`, `FirstOrder.Arithmetic.primrecRel_isFormulaCode`: exact primitive-recursive recognizers for terms and bounded formulas of `Language.arithmetic`.
- `FirstOrder.Arithmetic.shiftTermCode`, `FirstOrder.Arithmetic.shiftFormulaCode`, `FirstOrder.Arithmetic.substVarTermCode`, `FirstOrder.Arithmetic.substVarFormulaCode`, `FirstOrder.Arithmetic.substLastSuccTermCode`, `FirstOrder.Arithmetic.substLastSuccFormulaCode`, `FirstOrder.Arithmetic.weakenZeroCode`: primitive-recursive code-level substitution and weakening matching `weakenLast`, `substLast`, `substLastZero`, and `substLastSucc`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*


### Total Structural Decoding of Arithmetized Syntax Codes

`PaperLib.ModelTheory.Arithmetic.SyntaxDecoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/SyntaxDecoding.lean) · 7 public theorems · 1 definitions · 752 lines

Flags: 1 formalization caveat

This module defines a total structural decoder `FirstOrder.Arithmetic.decodePseudo` mapping any natural number `c` and bound-variable arity `k` to a bounded `Language.arithmetic` formula `BoundedFormula Empty k`. Valid formula codes decode to their exact syntactic originals, while `impCode`, `allCode`, `shiftFormulaCode` (weakening), and `substVarFormulaCode` with standard numerals commute cleanly with `decodePseudo` on arbitrary codes.

**Main declarations**

- `FirstOrder.Arithmetic.decodePseudo`: total structural decoding of `c : ℕ` into `Language.arithmetic.BoundedFormula Empty k`.
- `FirstOrder.Arithmetic.decodePseudo_encodeBoundedFormula`: `decodePseudo` is a left inverse to `encodeBoundedFormula`.
- `FirstOrder.Arithmetic.decodePseudo_impCode`, `FirstOrder.Arithmetic.decodePseudo_allCode`: homomorphism properties on implication and universal-quantifier codes.
- `FirstOrder.Arithmetic.decodePseudo_shiftFormulaCode_weakenLast`: commutation with `shiftFormulaCode` and `weakenLast`.
- `FirstOrder.Arithmetic.decodePseudo_substVarFormulaCode_numeral_substLast`: commutation with `substVarFormulaCode` at standard numerals and `substLast`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*


### Beta-Coded Assignments and Internalized Term Evaluation in $\mathsf{PA}$

`PaperLib.ModelTheory.Arithmetic.TermEvaluation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/TermEvaluation.lean) · 10 public theorems · 4 definitions · 653 lines

This module develops Gödel $\beta$-coded finite variable assignments and internalized term evaluation inside compatible models `M ⊨ peanoTheory`:

- **Variable-assignment coding (`FirstOrder.Arithmetic.EncodesVec`, `FirstOrder.Arithmetic.extendsBetaFormula`)**: predicates and bounded formulas asserting that a single element `s : M` $\beta$-encodes a finite tuple `xs : Fin m → M`, together with single-step extension `extendsBetaFormula ![s, m, y, s']` for existential and universal quantifier steps.
- **Internalized term evaluation (`FirstOrder.Arithmetic.termEvalFormula`)**: an explicit `Language.arithmetic` formula evaluating coded arithmetic terms against $\beta$-coded variable assignments via bottom-up $\beta$-tables, proved total and functional in every compatible model `M ⊨ peanoTheory` and exact on `encodeTerm t` whenever `s` encodes `xs : Fin m → M`.

**Main declarations**

- `FirstOrder.Arithmetic.EncodesVec`, `FirstOrder.Arithmetic.encodesVec_def`, `FirstOrder.Arithmetic.encodesVec_iff`, `FirstOrder.Arithmetic.exists_encodesVec`, `FirstOrder.Arithmetic.extendsBetaFormula`, `FirstOrder.Arithmetic.extendsBetaFormula_def`, `FirstOrder.Arithmetic.realize_extendsBetaFormula_iff`, `FirstOrder.Arithmetic.exists_extendsBetaFormula`, `FirstOrder.Arithmetic.EncodesVec.snoc_of_extendsBetaFormula`.
- `FirstOrder.Arithmetic.termEvalStepFormula`, `FirstOrder.Arithmetic.termEvalFormula`, `FirstOrder.Arithmetic.termEvalFormula_def`, `FirstOrder.Arithmetic.existsUnique_termEvalFormula_of_models_peanoTheory`, `FirstOrder.Arithmetic.realize_termEvalFormula_encodeTerm_iff`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### Weak Arithmetics: $\mathrm{IOpen}$, $\mathsf{Q} + \mathrm{I}\Delta_0$, and Binary $\mathsf{Exp}$

`PaperLib.ModelTheory.Arithmetic.WeakTheories` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Arithmetic/WeakTheories.lean) · 45 public theorems · 8 definitions · 1,004 lines

This module formalizes weak subsystems of first-order arithmetic over `FirstOrder.Language.arithmetic` (`(0, 1, +, *, ≤)`) on top of Robinson's $\mathsf{Q}$ (`FirstOrder.Arithmetic.robinsonQ`) and bounded arithmetic (`FirstOrder.Arithmetic.iDelta0Theory`, `FirstOrder.Arithmetic.iDelta0ExpTheory`):

- the quantifier-free open induction schema `FirstOrder.Arithmetic.iOpenSchema` ($\mathrm{IOpen}$) and `FirstOrder.Arithmetic.qIOpenTheory` ($\mathsf{Q} + \mathrm{IOpen}$);
- bounded arithmetic over $\mathsf{Q}$, `FirstOrder.Arithmetic.qIDelta0Theory` ($\mathsf{Q} + \mathrm{I}\Delta_0$), and its semantic equivalence with `iDelta0Theory` ($\mathsf{PA}^- + \mathrm{I}\Delta_0$);
- binary exponentiation `FirstOrder.Arithmetic.binaryExpWitnessFormula`, `FirstOrder.Arithmetic.binaryExpSentence` ($\mathsf{Exp}$), and `FirstOrder.Arithmetic.qIDelta0ExpTheory` ($\mathsf{Q} + \mathrm{I}\Delta_0 + \mathsf{Exp}$), together with the total binary exponential `FirstOrder.Arithmetic.binaryExpOp` ($b^x$) and its bridge to `FirstOrder.Arithmetic.iDelta0ExpTheory` and `FirstOrder.Arithmetic.pow2`.

**Main declarations**

- `FirstOrder.Arithmetic.iOpenSchema`, `FirstOrder.Arithmetic.qIOpenTheory`, `FirstOrder.Arithmetic.qIDelta0Theory`: open induction schema and $\mathsf{Q}$-based weak arithmetic theories.
- `FirstOrder.Arithmetic.binaryExpWitnessFormula`, `FirstOrder.Arithmetic.isOrderDelta0_binaryExpWitnessFormula`, `FirstOrder.Arithmetic.binaryExpSentence`, `FirstOrder.Arithmetic.qIDelta0ExpTheory`: $\Delta_0$ Gödel $\beta$-witness formula and totality axiom for binary exponentiation $b^x$.
- `FirstOrder.Arithmetic.models_paMinusTheory_of_models_qIOpenTheory`, `FirstOrder.Arithmetic.instModelsPaMinusOfQIOpen`, `FirstOrder.Arithmetic.exists_transition_of_isQF`, `FirstOrder.Arithmetic.exists_divMod_of_models_qIOpenTheory`, `FirstOrder.Arithmetic.existsUnique_divMod_of_models_qIOpenTheory`, `FirstOrder.Arithmetic.exists_root_floor_of_models_qIOpenTheory`, `FirstOrder.Arithmetic.existsUnique_root_floor_of_models_qIOpenTheory`: derivation of $\mathsf{PA}^-$, Euclidean division, and $k$-th root floors from $\mathsf{Q} + \mathrm{IOpen}$.
- `FirstOrder.Arithmetic.models_iDelta0Theory_iff_models_qIDelta0Theory`, `FirstOrder.Arithmetic.models_iDelta0ExpTheory_of_models_qIDelta0ExpTheory`, `FirstOrder.Arithmetic.binaryExpOp`, `FirstOrder.Arithmetic.binaryExpOp_zero`, `FirstOrder.Arithmetic.binaryExpOp_succ`, `FirstOrder.Arithmetic.binaryExpOp_add`, `FirstOrder.Arithmetic.binaryExpOp_two_eq_pow2`: hierarchy equivalences and binary exponentiation.
- `FirstOrder.Arithmetic.models_qIDelta0ExpTheory_of_models_peanoTheory`, `Nat.models_qIOpenTheory`, `Nat.models_binaryExpSentence`, `Nat.models_qIDelta0ExpTheory`, `FirstOrder.Arithmetic.NonnegIntPoly.models_robinsonQ`, `FirstOrder.Arithmetic.NonnegIntPoly.not_models_qIOpenTheory`: soundness and separation witnesses.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Krajíček 1995](https://doi.org/10.1017/cbo9780511529948), *Bounded Arithmetic, Propositional Logic and Complexity Theory*; [Parikh 1971](https://doi.org/10.2307/2269958), *Existence and feasibility in arithmetic*; [Shepherdson 1964](https://zbmath.org/?q=an:0132.24701), *A non-standard model for a free variable fragment of number theory*; [Macintyre & Marker 1989](https://doi.org/10.1016/0168-0072(89)90025-0), *Primes and their residue rings in models of open induction*


