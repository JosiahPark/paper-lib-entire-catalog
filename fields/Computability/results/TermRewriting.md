# Term Rewriting

Area `PaperLib.Computability.TermRewriting` of DeepMind's PaperLib: 28 modules, 1,554 public theorems, 508 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ACMonomial` | 112 | Algebraic Rewriting Theory for Associative-Commutative Monomials |
| `ACPurification` | 56 | Term Purification and Modular Combined Rewrite Systems for Mixed AC Signatures |
| `ACSignature` | 98 | Mixed Associative-Commutative Signatures, Congruence Closure, and Monomial Bridge |
| `AbstractModulo` | 107 | Abstract Rewriting Modulo an Equivalence Relation |
| `AbstractRewriting` | 78 | Abstract Rewriting: Reduction Powers, Normalization, Commutation, and Postponement |
| `Basic` | 59 | First-Order Terms, Positions, Contexts, and Most General Unifiers |
| `CallByValue` | 55 | Call-by-Value Term Rewriting, Non-Ambiguity, and Normalization Theorems |
| `CanonicalFlatCC` | 32 | Canonical Flat Rewrite Systems and Commutative Disequation Inference |
| `Commutation` | 22 | Commutation, Hindley–Rosen Lattice Joins, and Postponement Extensions |
| `ConditionalPairs` | 58 | Conditional Pairs, Conditional Variable Pairs, and Logic-Based Conditional Critical Pairs |
| `ConfluenceCriticalPairs/NewmanKnuthBendixRpo` | 104 | Newman's Lemma, Hindley–Rosen, Critical Pairs, and Lexicographic Path Orders |
| `CostSizeProduct` | 22 | Extended Well-Founded Sets, Monotonic Function Spaces, and Cost-Size Products |
| `DerivationHeight` | 23 | Derivation Height and Complexity of Abstract Reduction Relations |
| `Diamond` | 48 | Random Descent, Diamond Consequences, Strong Bisimulation Transfer, and Coinductive Invariants |
| `DownConditionalPairs` | 37 | Down Conditional Pairs and Inner-Theory Semantics for EGTRSs |
| `EConfluenceCriteria` | 23 | Equational Confluence Criteria for EGTRSs via Conditional Critical Pairs and CVPs |
| `EGTRS` | 75 | Equational Generalized Term Rewriting Systems and First-Order Semantics |
| `EGTRSPositionalSteps` | 26 | Positional Step Decompositions, MGU Conditional Critical Pairs, and Variable-Peak Lifting |
| `EGTRSSemantics` | 9 | Core Equivalence Theorems and Fundamental Assumptions for EGTRSs |
| `GroundCongruence` | 105 | Ground Congruence Closure, Ground Birkhoff Completeness, Flat Terms, and Conservative Extensions |
| `HornTheory` | 46 | Definite Horn Theories, Term-Model Completeness, Feasibility, and Semantic Termination |
| `KnuthBendixCompare` | 68 | Knuth–Bendix Ordering, Dershowitz LPO, and Ground Term-Rewrite Comparators |
| `PSEConfluenceCriteria` | 7 | Peterson–Stickel Confluence Criteria for Equational Generalized Term Rewriting Systems |
| `PSPeakAnalysis` | 37 | Peterson--Stickel Peak Analysis for Equational Generalized Term Rewriting Systems |
| `Positions` | 101 | Positions, Replacement Maps, and Unification for First-Order Terms |
| `SimplificationKruskalOrder` | 77 | Simplification Orders, Kruskal Termination, LPO, and Knuth–Bendix Orders |
| `TermFlattening` | 32 | Signature Splitting and Recursive Term Flattening for Ground Equations |
| `UninterpretedCC` | 37 | Uninterpreted Congruence Closure via Canonical Ground Term Rewriting |

### Algebraic Rewriting Theory for Associative-Commutative Monomials

`PaperLib.Computability.TermRewriting.ACMonomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/ACMonomial.lean) · 112 public theorems · 14 definitions · 982 lines

Rewriting theory of associative-commutative (AC) monomials modeled as finite multisets `Multiset C` over `C : Type u`, built on `PaperLib.Logic.ProofTheory.Rewriting`, `Mathlib.Data.Multiset.DershowitzManna`, and `Mathlib.GroupTheory.Congruence.Defs` inside `namespace TermRewriting`.

**Main declarations**

- **Rules and congruences**: `TermRewriting.ACRule`, `TermRewriting.toEquations`, `TermRewriting.ACRewriteStep`, `TermRewriting.acCon`, `TermRewriting.acCon_eq_addConGen`, `TermRewriting.acRewriteStep_eqvGen_iff_congruence`.
- **Admissible orderings**: `TermRewriting.IsAdmissibleMonomialOrder`, `TermRewriting.IsConstantMinimalOrder`, `TermRewriting.IsOriented`, `TermRewriting.IsOriented.step_lt`, `TermRewriting.IsOriented.isTerminating`.
- **Concrete orderings**: `TermRewriting.pureLexLT`, `TermRewriting.pureLexLT_isAdmissible`, `TermRewriting.degLexLT`, `TermRewriting.degLexLT_isAdmissible`, `TermRewriting.degLexLT_isConstantMinimal`.
- **Critical pairs and interreduction**: `TermRewriting.acSuperposition`, `TermRewriting.acCriticalPair`, `TermRewriting.reduct_eq_add_acCriticalPair`, `TermRewriting.isLocallyConfluent_of_forall_acCriticalPair_joinable`, `TermRewriting.IsReducedACSystem`.
- **Witnesses**: `TermRewriting.exists_degLex_vs_pureLex_separation`, `TermRewriting.acCriticalPair_witness`, `TermRewriting.exists_isAdmissibleMonomialOrder_nat`, `TermRewriting.exists_isReducedACSystem_and_isTerminating`, `TermRewriting.exists_isReducedACSystem_and_not_isLocallyConfluent`.

**Sources**: [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; Dershowitz & Jouannaud 1990, *Rewrite systems*; [Bachmair, Tiwari & Vigneron 2003](https://doi.org/10.1023/b:jars.0000009518.26415.49), *Abstract congruence closure*; [Marché 1996](https://doi.org/10.1006/jsco.1996.0011), *Normalized Rewriting: an Alternative to Rewriting modulo a Set of Equations*; [Stickel 1981](https://doi.org/10.1145/322261.322262), *A unification algorithm for associative-commutative functions*; [Dershowitz & Manna 1979](https://doi.org/10.1145/359138.359142), *Proving termination with multiset orderings*


### Term Purification and Modular Combined Rewrite Systems for Mixed AC Signatures

`PaperLib.Computability.TermRewriting.ACPurification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/ACPurification.lean) · 56 public theorems · 13 definitions · 1,476 lines

Recursive flattening and purification of ground terms and equations over mixed associative-commutative (AC) and uninterpreted first-order signatures, conservative extension for purified equational presentations, modular component equivalence for combined rewrite systems, and concrete finite separation witnesses.

**Main declarations**

- **Purification auxiliary constants and monomial flattening**: `FirstOrder.Language.PurifyAux`, `FirstOrder.Language.purifyHead`, `FirstOrder.Language.acSummands`, `FirstOrder.Language.acMonomial`.
- **Recursive purification and finiteness**: `FirstOrder.Language.purifyTerm`, `FirstOrder.Language.purifyTerm_isFinite`, `FirstOrder.Language.purifyEquations`, `FirstOrder.Language.purifyEquations_isFinite`.
- **Purification conservative extension and zero-arity sharpness**: `FirstOrder.Language.purifyEquations_conservative_extension`, `FirstOrder.Language.exists_purifiedEquations_conservative_extension`, `FirstOrder.Language.not_exists_purifiedEquations_conservative_extension_of_zero_arity`.
- **Modular component equivalence for purified presentations**: `FirstOrder.Language.acConstPairs`, `FirstOrder.Language.flatConstPairs`, `FirstOrder.Language.PurifiedEquations.acCongruenceClosure_eq_of_components`, `FirstOrder.Language.PurifiedEquations.acCongruenceClosure_eq_of_acCon_components`.
- **Non-vacuity and separation witnesses**: `FirstOrder.Language.witnessPurifiedEquations`, `FirstOrder.Language.witnessCombinedPurified`, `FirstOrder.Language.witnessCombinedPurified_acCongruenceClosure_eq`, `FirstOrder.Language.witnessPurifiedEquations_acCongruenceClosure`, `FirstOrder.Language.witnessPurifiedEquations_not_groundCongruenceClosure`, `FirstOrder.Language.exists_finite_purified_component_ac_separation`.

**Sources**: [Bachmair, Tiwari & Vigneron 2003](https://doi.org/10.1023/b:jars.0000009518.26415.49), *Abstract congruence closure*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; Ohlebusch 2002, *Advanced Topics in Term Rewriting*; [Baader & Schulz 1996](https://doi.org/10.1006/jsco.1996.0009), *Unification in the Union of Disjoint Equational Theories: Combining Decision Procedures*; [Kapur 1997](https://doi.org/10.1007/3-540-62950-5_59), *Shostak's congruence closure as completion*


### Mixed Associative-Commutative Signatures, Congruence Closure, and Monomial Bridge

`PaperLib.Computability.TermRewriting.ACSignature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/ACSignature.lean) · 98 public theorems · 31 definitions · 1,479 lines

Algebraic and model-theoretic foundations for first-order ground signatures combining associative-commutative (AC) binary operators `F_AC`, uninterpreted function symbols `F_U` with arity map `ar : F_U → ℕ`, and constants `C` inside `namespace FirstOrder.Language`.

**Main declarations**

- **Mixed AC signature and terms**: `FirstOrder.Language.acUninterpArity`, `FirstOrder.Language.acUninterpLang`, `FirstOrder.Language.ACUninterpTerm`, `FirstOrder.Language.acConst`, `FirstOrder.Language.acUninterp`, `FirstOrder.Language.acBin`, `FirstOrder.Language.ACUninterpTerm.rec`, `FirstOrder.Language.ACUninterpTerm.casesOn`, `FirstOrder.Language.acExtendConstLHom`.
- **AC axioms and congruence closure**: `FirstOrder.Language.acCommEq`, `FirstOrder.Language.acAssocEq`, `FirstOrder.Language.acFinEquations`, `FirstOrder.Language.SatisfiesACAt`, `FirstOrder.Language.satisfies_acFinEquations_iff`, `FirstOrder.Language.acCongruenceClosure`, `FirstOrder.Language.acConstDefPairs`, `FirstOrder.Language.acCongruenceClosure_conservative_extension`.
- **Pure AC monomial terms and multiset equivalence**: `FirstOrder.Language.acListTerm`, `FirstOrder.Language.acListTerm_append`, `FirstOrder.Language.acListTerm_perm`, `FirstOrder.Language.acCongruenceClosure_empty_acListTerm_iff`, `FirstOrder.Language.acMultisetTerm`, `FirstOrder.Language.acCongruenceClosure_acMultisetTerm_eq_acListTerm`, `FirstOrder.Language.acCongruenceClosure_empty_acMultisetTerm_iff`, `FirstOrder.Language.acRuleTermPairs`, `FirstOrder.Language.acCon_iff_acCongruenceClosure`.
- **Flat embeddings and purified equational presentations**: `FirstOrder.Language.FlatApp.toACTerm`, `FirstOrder.Language.FlatEq.toACPair`, `FirstOrder.Language.PurifiedEquations`, `FirstOrder.Language.PurifiedEquations.toPairs`, `FirstOrder.Language.PurifiedEquations.IsFinite`, `FirstOrder.Language.PurifiedEquations.IsFinite.toPairs_finite`.

**Sources**: [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Bachmair, Tiwari & Vigneron 2003](https://doi.org/10.1023/b:jars.0000009518.26415.49), *Abstract congruence closure*; Dershowitz & Jouannaud 1990, *Rewrite systems*; [Birkhoff 1935](https://doi.org/10.1017/s0305004100013463), *On the Structure of Abstract Algebras*; [Stickel 1981](https://doi.org/10.1145/322261.322262), *A unification algorithm for associative-commutative functions*


### Abstract Rewriting Modulo an Equivalence Relation

`PaperLib.Computability.TermRewriting.AbstractModulo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/AbstractModulo.lean) · 107 public theorems · 24 definitions · 795 lines

This module develops reusable definitions, unfolding API, basic closure lemmas, and sharpness witnesses for abstract reduction systems modulo an equivalence relation inside `namespace Relation`, working directly on canonical `Mathlib` relation closures (`Relation.Comp`, `Relation.TransGen`, `Relation.ReflTransGen`, `Relation.Join`) and `Relation.Joinable`, `Relation.HasNormalForm`, and `Relation.IsTerminating` from `PaperLib.Logic.ProofTheory.Rewriting`:

1. **Peaks and parameterized joinability (`Peak`, `JoinRel`, `JoinMod`)**: peaks $t' \leftarrow_r s \rightarrow_p t$, asymmetric joins $s \rightarrow_r u \leftarrow_p t$, and joinability modulo a relation $e$, with monotonicity, symmetry, and reflexivity bridges.
2. **Compact joinability variants (`LeftStrictJoinable`, `RightStrictJoinable`, `StrictJoinable`, `JoinableMod`, `LeftStrictJoinableMod`, `RightStrictJoinableMod`, `StrictJoinableMod`)**: one-sided and two-sided strict joinability, ordinary and strict joinability modulo $e$, and their monotonicity, symmetry, and implication hierarchy.
3. **Abstract rewriting modulo predicates (`RewriteMod`, `ConversionStep`, `IsTerminatingMod`, `IsNormalizing`, `IsConfluentMod`, `IsChurchRosserModWith`, `IsChurchRosserMod`, `IsLocallyConfluentModWith`, `IsLocallyCoherentMod`, `IsWeaklyLocallyCoherentMod`, `IsHuetConfluentMod`, `HasPropertyAlpha`, `HasPropertyGamma`, `FundamentalAssumption`)**: rewriting modulo $e$ ($e \circ r \circ e$), one-step conversion, termination modulo $e$, weak normalization, confluence and Church--Rosser properties modulo $e$, local confluence and (weak) local coherence modulo $e$, Huet confluence with properties $\alpha$ and $\gamma$, and the fundamental sandwich assumption $r \subseteq r_E \subseteq e \circ r \circ e$. All results are proved under standard Lean axioms.
4. **Non-vacuity and sharpness witnesses**: finite systems on `Fin 3` and `Bool` separating confluence modulo $e$ from ordinary confluence of `RewriteMod e r`, weak local coherence from local coherence, and normalization from termination.

**Main declarations**

- `Relation.Peak`, `Relation.JoinRel`, `Relation.JoinMod`: parameterized peaks, asymmetric joins, and joins modulo a binary relation.
- `Relation.LeftStrictJoinable`, `Relation.RightStrictJoinable`, `Relation.StrictJoinable`, `Relation.JoinableMod`, `Relation.LeftStrictJoinableMod`, `Relation.RightStrictJoinableMod`, `Relation.StrictJoinableMod`: strict and modulo joinability relations.
- `Relation.RewriteMod`, `Relation.ConversionStep`, `Relation.IsTerminatingMod`, `Relation.IsNormalizing`, `Relation.IsConfluentMod`, `Relation.IsChurchRosserModWith`, `Relation.IsChurchRosserMod`, `Relation.IsLocallyConfluentModWith`, `Relation.IsLocallyCoherentMod`, `Relation.IsWeaklyLocallyCoherentMod`, `Relation.IsHuetConfluentMod`, `Relation.HasPropertyAlpha`, `Relation.HasPropertyGamma`, `Relation.FundamentalAssumption`: abstract rewriting modulo predicates and basic closure facts.
- `Relation.exists_isConfluentMod_and_not_isConfluent_rewriteMod_fin3`, `Relation.exists_isWeaklyLocallyCoherentMod_and_not_isLocallyCoherentMod_bool`, `Relation.exists_isNormalizing_and_not_isTerminating_bool`: sharpness witnesses.

**Sources**: Terese 2003, *Term Rewriting Systems*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; Ohlebusch 2002, *Advanced Topics in Term Rewriting*; [Huet 1980](https://doi.org/10.1145/322217.322230), *Confluent reductions: Abstract properties and applications to term rewriting systems*; [Jouannaud & Kirchner 1986](https://doi.org/10.1137/0215084), *Completion of a set of rules modulo a set of equations*; [Bachmair & Dershowitz 1989](https://doi.org/10.1016/0304-3975(89)90003-0), *Completion for rewriting modulo a congruence*


### Abstract Rewriting: Reduction Powers, Normalization, Commutation, and Postponement

`PaperLib.Computability.TermRewriting.AbstractRewriting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/AbstractRewriting.lean) · 78 public theorems · 14 definitions · 742 lines

Extends `PaperLib.Logic.ProofTheory.Rewriting` in `namespace Relation` on universe-polymorphic carriers using standard Lean axioms: exact-length reduction powers (`RelPow`), proof-relevant reduction sequences (`ReductionSeq`, `LabeledSeq`), pointwise weak/strong normalization (`IsWeaklyNormalizing`, `IsStronglyNormalizing`), determinism and the Dal Lago–Martini diamond property (`IsDeterministic`, `IsDiamond`), commutation and the Hindley–Rosen lemma (`Commutes`, `StronglyCommutes`, `StrictlyStronglyCommutes`, `hindley_rosen`), quantitative and reflexive-transitive postponement, and postponement modulo a strong bisimulation (`IsStrongBisimulation`).

**Main declarations**

- `Relation.RelPow`, `Relation.reflTransGen_iff_exists_relPow`, `Relation.transGen_iff_exists_relPow`, `Relation.RelPow.eq_of_isNormalForm`
- `Relation.ReductionSeq`, `Relation.relPow_iff_nonempty_reductionSeq`, `Relation.LabeledSeq`, `Relation.LabeledSeq.countLabel`, `Relation.LabeledSeq.countLabel_add_countLabel_not`
- `Relation.IsWeaklyNormalizing`, `Relation.IsStronglyNormalizing`, `Relation.isTerminating_iff_forall_isStronglyNormalizing`, `Relation.isTerminating_of_measure`, `Relation.isStronglyNormalizing_of_bounded_steps`, `Relation.isStronglyNormalizing_iff_no_infinite_seq`
- `Relation.IsDeterministic`, `Relation.IsDiamond`, `Relation.IsDiamond.strip_relPow`, `Relation.IsDiamond.isConfluent`, `Relation.IsDiamond.length_eq_of_isNormalForm`, `Relation.IsDiamond.isWeaklyNormalizing_iff_isStronglyNormalizing`
- `Relation.Commutes`, `Relation.StronglyCommutes`, `Relation.StrictlyStronglyCommutes`, `Relation.StronglyCommutes.commutes`, `Relation.commutes_union_left`, `Relation.hindley_rosen`
- `Relation.linear_postponement_relPow`, `Relation.strong_postponement_relPow`, `Relation.postponement_reflTransGen`
- `Relation.IsStrongBisimulation`, `Relation.IsStrongBisimulation.postpone_relPow`

**Sources**: Terese 2003, *Term Rewriting Systems*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; [Rosen 1973](https://doi.org/10.1145/321738.321750), *Tree-manipulating systems and Church-Rosser theorems*; Hindley & Seldin 2008, *Lambda-Calculus and Combinators: An Introduction*; [Dal Lago & Martini 2008](https://doi.org/10.1016/j.tcs.2008.01.044), *The weak lambda calculus as a reasonable machine*


### First-Order Terms, Positions, Contexts, and Most General Unifiers

`PaperLib.Computability.TermRewriting.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/Basic.lean) · 59 public theorems · 22 definitions · 1,227 lines

This module develops foundational syntactic infrastructure for first-order term rewriting over Mathlib's `FirstOrder.Language.Term` (`L.Term V`), proved unconditionally under standard Lean axioms:

1. **Sizes, variable multiplicities, and linearity**: total symbol size `termSize`, variable occurrence multiplicity `varCount`, and term linearity `IsLinear`, together with monotonicity and substitution-scaling laws.
2. **Positions, subterm lookup, and single-hole contexts**: tree positions `List ℕ`, subterm retrieval `subtermAt`, subterm replacement `replaceAt`, inductive single-hole contexts `Context`, and the bridge identifying `replaceAt` with `Context.fill` as well as commutation of non-variable-position surgery with substitution.
3. **Substitutions and Robinson's Unification Theorem**: substitution composition `substComp`, single-variable updates `singleSubst`, relative generality `MoreGeneralOn`, unifiers `IsUnifier`, reproductive/most general unifiers `IsMGU`, occurs-check impossibility via `termSize`, and a terminating Martelli–Montanari / Robinson unification algorithm `unifyEqs` and `mgu` with full soundness, completeness, idempotence, and MGU universality.

**Main definitions**

- `PaperLib.TermRewriting.IsVar`, `PaperLib.TermRewriting.termSize`, `PaperLib.TermRewriting.varCount`, `PaperLib.TermRewriting.IsLinear`: syntactic shape, size, variable multiplicity, and linearity of first-order terms.
- `PaperLib.TermRewriting.subtermAt`, `PaperLib.TermRewriting.replaceAt`, `PaperLib.TermRewriting.Context`, `PaperLib.TermRewriting.Context.fill`, `PaperLib.TermRewriting.contextAt`: positions, subterm extraction/replacement, and single-hole contexts.
- `PaperLib.TermRewriting.substComp`, `PaperLib.TermRewriting.singleSubst`, `PaperLib.TermRewriting.MoreGeneralOn`, `PaperLib.TermRewriting.IsUnifier`, `PaperLib.TermRewriting.IsMGU`, `PaperLib.TermRewriting.unifyEqs`, `PaperLib.TermRewriting.mgu`: substitution algebra and computable most general unifiers.

**Main results**

- `PaperLib.TermRewriting.contextAt_fill_eq_replaceAt`, `PaperLib.TermRewriting.subtermAt_subst_of_not_isVar`, `PaperLib.TermRewriting.replaceAt_subst_of_not_isVar`: equivalence between position surgery and context filling, and commutation with substitution at non-variable positions.
- `PaperLib.TermRewriting.not_unifiable_of_mem_varFinset`: occurs-check obstruction for unifying a variable with a compound term properly containing it.
- `PaperLib.TermRewriting.mgu_isMGU_of_eq_some`, `PaperLib.TermRewriting.exists_mgu_of_isUnifier`, `PaperLib.TermRewriting.mgu_idempotent_of_eq_some`: Robinson's unification theorem yielding computable, idempotent, reproductive most general unifiers.

**Sources**: [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Robinson 1965](https://doi.org/10.1145/321250.321253), *A machine-oriented logic based on the resolution principle*; [Martelli & Montanari 1982](https://doi.org/10.1145/357162.357169), *An Efficient Unification Algorithm*


### Call-by-Value Term Rewriting, Non-Ambiguity, and Normalization Theorems

`PaperLib.Computability.TermRewriting.CallByValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/CallByValue.lean) · 55 public theorems · 14 definitions · 1,490 lines

This module develops the theory of first-order term rewrite systems (TRSs) under call-by-value (CBV) and value-erasing guarded evaluation, proved unconditionally under standard Lean axioms:

1. **Strong one-step sub-diamond calculus**: abstract binary relations satisfying `SubDiamond` (`r a b → r a c → b = c ∨ ∃ d, r b d ∧ r c d`) enjoy unique normal forms, identical lengths across all normalizing derivations (`SubDiamond.normalizing_eq_and_length_eq`), prefix bounds on arbitrary derivations from normalizable states (`SubDiamond.le_and_suffix_of_normalizing`), and strong normalization on every weakly normalizable state (`SubDiamond.sn_of_normalizing`).
2. **First-order rewrite rules, values, CBV rewriting, and guarded rewriting**: bundled arity-tagged symbols `Sym L`, rewrite rules `Rule L V`, defined-symbol sets `definedSyms`, ground constructor values `IsValue`, call-by-value one-step rewriting `CBVStepWith` / `CBVStep`, and guarded rewriting `GuardedStepWith` / `GuardedStep` requiring constructor values only for erased variables.
3. **Non-ambiguity, parallel-moves length invariance, and context/substitution decomposition**: pairwise non-overlapping rules `IsNonAmbiguous`, proof that every non-ambiguous CBV TRS satisfies `SubDiamond` (`cbvStepWith_subDiamond`), uniform normalizing derivation lengths (`cbv_normalizing_eq_and_length_eq`), and exact normalizing step decompositions across contexts (`cbv_context_decomp`) and substitutions (`cbv_subst_decomp`).
4. **Weak-to-strong normalization for guarded rewriting**: Tait-style computability proof (`sn_guardedStepWith_of_cbvNormalizable`) showing that in any non-ambiguous TRS whose closed normal forms are constructor values, every closed CBV-normalizable term is strongly normalizing under the broader relation `GuardedStepWith`.

**Main definitions**

- `PaperLib.TermRewriting.SubDiamond`: strong one-step sub-diamond property on binary relations.
- `PaperLib.TermRewriting.Sym`, `PaperLib.TermRewriting.rootSym`, `PaperLib.TermRewriting.TermVars`, `PaperLib.TermRewriting.Rule`, `PaperLib.TermRewriting.definedSyms`, `PaperLib.TermRewriting.IsValue`, `PaperLib.TermRewriting.IsConstructorPattern`: TRS syntax, defined symbols, ground constructor values, and open constructor patterns.
- `PaperLib.TermRewriting.CBVStepWith`, `PaperLib.TermRewriting.CBVStep`, `PaperLib.TermRewriting.GuardedStepWith`, `PaperLib.TermRewriting.GuardedStep`, `PaperLib.TermRewriting.IsNonAmbiguous`, `PaperLib.TermRewriting.IsLeftLinear`: call-by-value and erasing-guarded rewrite relations and structural orthogonality predicates.

**Main results**

- `PaperLib.TermRewriting.SubDiamond.normalizing_eq_and_length_eq`, `PaperLib.TermRewriting.SubDiamond.le_and_suffix_of_normalizing`, `PaperLib.TermRewriting.SubDiamond.sn_of_normalizing`: abstract uniform normalizing length and strong normalization from `SubDiamond`.
- `PaperLib.TermRewriting.cbvStepWith_subDiamond`, `PaperLib.TermRewriting.cbv_normalizing_eq_and_length_eq`: non-ambiguous CBV TRSs satisfy `SubDiamond` and all normalizing derivations of a term have equal normal form and equal length.
- `PaperLib.TermRewriting.cbv_context_decomp`, `PaperLib.TermRewriting.cbv_subst_decomp`: exact step-count factorizations of normalizing CBV derivations across contexts and substitutions.
- `PaperLib.TermRewriting.sn_guardedStepWith_of_cbvNormalizable`: Gramlich-style weak-CBV to strong-guarded normalization theorem for non-ambiguous closed-value-normalizing TRSs.

**Sources**: [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Gramlich 1995](https://doi.org/10.3233/fi-1995-24121), *ABSTRACT RELATIONS BETWEEN RESTRICTED TERMINATION AND CONFLUENCE PROPERTIES OF REWRITE SYSTEMS*


### Canonical Flat Rewrite Systems and Commutative Disequation Inference

`PaperLib.Computability.TermRewriting.CanonicalFlatCC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/CanonicalFlatCC.lean) · 32 public theorems · 8 definitions · 1,017 lines

Existence and uniqueness of the reduced canonical flat-and-constant rewrite system `R_κ` for a fixed total well-founded ordering on constants, normal-form decision of ground congruence closure, finiteness of `R_κ` for finite equational presentations, and disequation elimination for commutative binary function symbols inside `namespace FirstOrder.Language`, proved under standard Lean axioms.

**Main definitions**

- `FirstOrder.Language.constRep`: least constant in the congruence class of `c` under a well-founded linear order on constants.
- `FirstOrder.Language.canonicalFlatSystem`: canonical interreduced flat-and-constant rewrite system `R_κ` associated with ground congruence `κ`.
- `FirstOrder.Language.canonicalForm`: canonical normal form of a ground term under `canonicalFlatSystem κ`.
- `FirstOrder.Language.SatisfiesCommAt`: commutativity predicate for a binary function symbol in a first-order structure.

**Main results**

- `FirstOrder.Language.canonicalFlatSystem_isOrientedBy`, `FirstOrder.Language.canonicalFlatSystem_isTerminating`, `FirstOrder.Language.canonicalFlatSystem_isReduced`, `FirstOrder.Language.canonicalFlatSystem_isConfluent`, `FirstOrder.Language.canonicalFlatSystem_distinct_lhs`: orientation, termination, interreduction, confluence, and left-hand-side uniqueness of `canonicalFlatSystem κ`.
- `FirstOrder.Language.groundCongruenceClosure_canonicalFlatSystem_eq`, `FirstOrder.Language.groundCongruenceClosure_iff_canonicalForm_eq`: equivalence with ground congruence closure and canonical-form decision procedure for flat-and-constant presentations.
- `FirstOrder.Language.eq_canonicalFlatSystem_of_isReduced_of_isOriented`: uniqueness of the reduced oriented flat-and-constant system generating `κ`.
- `FirstOrder.Language.canonicalFlatSystem_finite`: finiteness of `canonicalFlatSystem κ` for finite constant and flat presentations.
- `FirstOrder.Language.comm_funMap_ne`, `FirstOrder.Language.semanticCongruenceClosure_comm_not_mem`: disequation inference for commutative binary function symbols.

**Sources**: [Bachmair, Tiwari & Vigneron 2003](https://doi.org/10.1023/b:jars.0000009518.26415.49), *Abstract congruence closure*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Kapur 1997](https://doi.org/10.1007/3-540-62950-5_59), *Shostak's congruence closure as completion*; [Nelson & Oppen 1980](https://doi.org/10.1145/322186.322198), *Fast decision procedures based on congruence closure*


### Commutation, Hindley–Rosen Lattice Joins, and Postponement Extensions

`PaperLib.Computability.TermRewriting.Commutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/Commutation.lean) · 22 public theorems · 2 definitions · 398 lines

This module extends `PaperLib.Computability.TermRewriting.AbstractRewriting` in `namespace Relation`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), with:

1. **Semi-commutation and strip equivalence**: single-step/multi-step semi-commutation (`Relation.IsSemiCommuting`), its equivalence with `Relation.Commutes` (`Relation.strip_commutation`, `Relation.commutes_iff_isSemiCommuting`), and symmetry (`Relation.commutes_symm`).
2. **Lattice-join Hindley–Rosen API**: `⊔`-join packaging (`Relation.Commutes.sup_right`, `Relation.Commutes.sup_left`, `Relation.Commutes.sup`, `Relation.isConfluent_sup_of_isConfluent_of_commutes`) over `Relation.commutes_union_left`, `Relation.commutes_union_right`, and `Relation.hindley_rosen`.
3. **Local postponement**: the bundled predicate `Relation.IsLocallyPostponing` and `⊔`/disjunction factorization (`Relation.relPostpone_of_isLocallyPostponing`, `Relation.relPostpone_or_of_isLocallyPostponing`) derived from `Relation.postponement_reflTransGen`.
4. **Invariant subtype restrictions**: transferring reflexive-transitive closure, commutation, strong commutation, and confluence between invariant subsets `S : Set α` and the ambient type.

**Main definitions**

- `Relation.IsSemiCommuting`: single-step `r₁` vs. multi-step `r₂` semi-commutation predicate.
- `Relation.IsLocallyPostponing`: Hindley's local postponement predicate for a pair `(r₁, r₂)`.

**Main results**

- `Relation.commutes_symm`, `Relation.strip_commutation`, `Relation.Commutes.isSemiCommuting`, `Relation.commutes_iff_isSemiCommuting`: symmetry and strip equivalence for `Relation.Commutes`.
- `Relation.Commutes.sup_right`, `Relation.Commutes.sup_left`, `Relation.Commutes.sup`, `Relation.isConfluent_sup_of_isConfluent_of_commutes`: lattice-join Hindley–Rosen theorems.
- `Relation.relPostpone_of_isLocallyPostponing`, `Relation.relPostpone_or_of_isLocallyPostponing`: strong postponement factorization for `r₁ ⊔ r₂` and disjunctions.
- `Relation.reflTransGen_subtype_iff`, `Relation.commutes_subtype_of`, `Relation.stronglyCommutes_subtype_of`, `Relation.isConfluent_of_confluent_subtype`: invariant subset restriction principles.
- `Relation.exists_stronglyCommutes_and_confluent_sup`, `Relation.exists_isLocallyPostponing_fin3`, `Relation.exists_weaklyCommuting_not_commutes_fin4`, `Relation.exists_commutes_not_sup_subset_comp_fin3`: finite examples and sharpness counterexamples.

**Sources**: Terese 2003, *Term Rewriting Systems*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; [Rosen 1973](https://doi.org/10.1145/321738.321750), *Tree-manipulating systems and Church-Rosser theorems*; Hindley & Seldin 2008, *Lambda-Calculus and Combinators: An Introduction*


### Conditional Pairs, Conditional Variable Pairs, and Logic-Based Conditional Critical Pairs

`PaperLib.Computability.TermRewriting.ConditionalPairs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/ConditionalPairs.lean) · 58 public theorems · 32 definitions · 1,089 lines

This module formalizes conditional pair conditions `CondAtom` (supporting both extended `EGTRSLanguage` relational atoms and oriented-equation steps `s →_{E↔} t`), general conditional pairs `⟨s, t⟩ ⇐ c`, syntactic triviality and symmetry, joinability and feasibility relative to an Equational Generalized Term Rewriting System (`EGTRS`), the joinability of trivial and infeasible conditional pairs, parametric Conditional Variable Pairs (`CVP`), and Logic-Based Conditional Critical Pairs (`LCCP`) with proper, improper, and root classifications, inside `namespace FirstOrder.Language`.

**Main declarations**

- `FirstOrder.Language.CondAtom`, `CondAtom.subst`, `CondAtom.relabel`, `CondAtom.varFinset`, `CondAtom.Satisfies`: atomic conditions for conditional pairs (extended FO atoms and oriented equation steps).
- `FirstOrder.Language.ConditionalPair`, `ConditionalPair.IsTrivial`, `ConditionalPair.IsSymmetric`, `ConditionalPair.SatisfiesCond`, `ConditionalPair.IsJoinableRel`, `ConditionalPair.IsFeasible`, `ConditionalPair.IsInfeasible`: general conditional pairs and their joinability and feasibility semantics.
- `FirstOrder.Language.EGTRS.cvpRewRel`, `EGTRS.cvpRewPSRel`, `cvpOrientedEqRel`, `RewriteRule.cvp`, `cvpSet`, `satisfiesCond_cvp_rewRM_iff`, `satisfiesCond_cvp_rewRMPS_iff`, `satisfiesCond_cvp_rewOrientedEq_iff`: parametric Conditional Variable Pairs and their exact semantic characterizations for `→_{R^{RM}}`, `→_{R^{RM}, E}`, and `→_{E↔}`.
- `FirstOrder.Language.RewriteRule.lccp`, `RewriteRule.VarDisjoint`, `RewriteRule.IsRenamingOf`, `lccpSet`, `satisfiesCond_lccp_iff`, `IsRootOverlap`, `IsImproperOverlap`, `IsImproperOverlap.isRootOverlap`: Logic-Based Conditional Critical Pairs and overlap classifications.
- `FirstOrder.Language.exists_conditionalPair_infeasible_and_cvp_lccp`: non-vacuity and separation witness.

**Sources**: Ohlebusch 2002, *Advanced Topics in Term Rewriting*; Terese 2003, *Term Rewriting Systems*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Kaplan 1984](https://doi.org/10.1016/0304-3975(84)90087-2), *Conditional rewrite rules*; [Bergstra & Klop 1986](https://doi.org/10.1016/0022-0000(86)90033-4), *Conditional rewrite rules: Confluence and termination*; [Jouannaud & Kirchner 1986](https://doi.org/10.1137/0215084), *Completion of a set of rules modulo a set of equations*; [Lucas 2002](https://doi.org/10.1016/s0890-5401(02)93176-7), *Context-sensitive rewriting strategies*


### Newman's Lemma, Hindley–Rosen, Critical Pairs, and Lexicographic Path Orders

`PaperLib.Computability.TermRewriting.ConfluenceCriticalPairs.NewmanKnuthBendixRpo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/ConfluenceCriticalPairs/NewmanKnuthBendixRpo.lean) · 104 public theorems · 32 definitions · 1,475 lines

This module develops a self-contained, universe-polymorphic theory of abstract reduction systems, first-order term rewriting, Robinson unification, Huet–Knuth–Bendix critical pairs, and lexicographic path orders (LPO/RPO) inside `namespace Computability.RewritingLambda`, built on `Mathlib`, `TauCeti`, and `PaperLib` under standard Lean axioms:

1. **Abstract reduction systems**: confluence, local confluence, semi-confluence, the Church–Rosser property, the diamond property, strong normalization, normal forms, joinability, commutation, Newman's Lemma (`newmanLemma_confluent_of_sn_local`), and the Hindley–Rosen commutation theorem (`hindleyRosen_commuting_union_confluent`), with finite sharpness witnesses.
2. **First-order term rewriting, contexts, and Robinson unification**: one-hole contexts `TermContext L V` over `FirstOrder.Language.Term`, one-step rewriting `TermRewriteStep R`, equivalence with context-filled root rewriting, closure under contexts and parallel substitutions, the occurs check, and existence of idempotent most general unifiers (`exists_mgu_of_unifiable`).
3. **Huet–Knuth–Bendix Critical Pair Lemma and Convergence Theorem**: variable-disjoint MGU critical pairs (`IsFirstOrderCriticalPair`, `AllFirstOrderCriticalPairsJoinable`), the bidirectional equivalence `firstOrderCriticalPairs_joinable_iff_local`, and the Knuth–Bendix convergence theorem `knuthBendix_confluent_iff_criticalPairs_of_sn`.
4. **Lexicographic Path Order (LPO/RPO) termination**: inductive definition `Lpo prec`, well-foundedness `wellFounded_lpo` for every well-founded precedence via `Acc` induction and `Relation.tupleLex_induction_on_wellFoundedPart`, transitivity, irreflexivity, context monotonicity, substitution stability, the RPO/LPO termination theorem `isStrongNormalizing_termRewriteStep_of_lpo`, and concrete TRS/MGU/critical-pair/LPO witnesses.

**Main declarations**

- `Computability.RewritingLambda.IsConfluent`, `IsLocallyConfluent`, `IsSemiConfluent`, `IsChurchRosser`, `IsDiamond`, `IsStrongNormalizing`, `IsNormalForm`, `HasNormalForm`, `Joinable`, `Commutes`, `StronglyCommutes`: abstract reduction system predicates.
- `Computability.RewritingLambda.newmanLemma_confluent_of_sn_local`: Newman's Lemma.
- `Computability.RewritingLambda.hindleyRosen_commuting_union_confluent`: Hindley–Rosen theorem.
- `Computability.RewritingLambda.TermContext`, `TermRewriteStep`, `IsUnifier`, `IsMGU`, `exists_mgu_of_unifiable`: first-order contexts, rewriting, and Robinson MGU unification.
- `Computability.RewritingLambda.IsFirstOrderCriticalPair`, `AllFirstOrderCriticalPairsJoinable`, `firstOrderCriticalPairs_joinable_iff_local`, `knuthBendix_confluent_iff_criticalPairs_of_sn`: Huet–Knuth–Bendix Critical Pair Lemma and convergence theorem.
- `Computability.RewritingLambda.Lpo`, `wellFounded_lpo`, `lpo_trans`, `lpo_context`, `lpo_subst`, `isStrongNormalizing_termRewriteStep_of_lpo`: lexicographic path order and RPO/LPO termination criterion.

**Sources**: [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; Terese 2003, *Term Rewriting Systems*; Dershowitz & Jouannaud 1990, *Rewrite systems*; [Newman 1942](https://doi.org/10.2307/1968867), *On Theories with a Combinatorial Definition of "Equivalence"*; [Rosen 1973](https://doi.org/10.1145/321738.321750), *Tree-manipulating systems and Church-Rosser theorems*; [Robinson 1965](https://doi.org/10.1145/321250.321253), *A machine-oriented logic based on the resolution principle*; [Knuth & Bendix 1970](https://zbmath.org/?q=an:0188.04902), *Simple word problems in universal algebras*; [Huet 1980](https://doi.org/10.1145/322217.322230), *Confluent reductions: Abstract properties and applications to term rewriting systems*; [Dershowitz 1982](https://doi.org/10.1016/0304-3975(82)90026-3), *Orderings for term-rewriting systems*


### Extended Well-Founded Sets, Monotonic Function Spaces, and Cost-Size Products

`PaperLib.Computability.TermRewriting.CostSizeProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/CostSizeProduct.lean) · 22 public theorems · 21 definitions · 452 lines

This module develops the order-theoretic semantic domains underlying cost-size tuple interpretations of term rewriting systems under standard Lean axioms: nonempty quasi-ordered sets (with optional minimum elements), extended well-founded sets pairing a terminating strict order `>` with a compatible quasi-order `≥`, spaces of weakly monotonic functions ordered pointwise, strongly monotonic maps, and Cartesian cost-size products.

**Main definitions**

- `PaperLib.TermRewriting.QuasiOrderedSet` and `PaperLib.TermRewriting.QuasiOrderedSetWithMin`: nonempty reflexive-transitive ordered sets, optionally equipped with a minimum element `bot`.
- `PaperLib.TermRewriting.ExtendedWellFoundedSet`: nonempty set equipped with a quasi-order `ge` and a compatible transitive terminating order `gt`.
- `PaperLib.TermRewriting.WeaklyMonotonicFun`: bundled weakly monotonic maps `A ⇒ B` equipped with `DFunLike` coercion and pointwise `QuasiOrderedSet` structure.
- `PaperLib.TermRewriting.IsStronglyMonotonic` and `PaperLib.TermRewriting.IsStronglyMonotonic₂`: strong monotonicity in one and two arguments.
- `PaperLib.TermRewriting.CostSizeProduct`: Cartesian cost-size tuple product `C × S` with named `cost` and `size` fields and induced relations `gt` (`≻`) and `ge` (`≽`).

**Main results**

- `PaperLib.TermRewriting.ExtendedWellFoundedSet.gt_irrefl` and `PaperLib.TermRewriting.ExtendedWellFoundedSet.gt_asymm`: irreflexivity and asymmetry of `gt`.
- `PaperLib.TermRewriting.WeaklyMonotonicFun.pointwiseQuasiOrderedSet` and `PaperLib.TermRewriting.WeaklyMonotonicFun.pointwiseQuasiOrderedSetWithMin`: weakly monotonic function spaces form quasi-ordered sets (inheriting a minimum from their codomain).
- `PaperLib.TermRewriting.CostSizeProduct.extendedWellFoundedSet` and `PaperLib.TermRewriting.CostSizeProduct.gt_of_ge_of_gt`: the Cartesian product of an extended well-founded cost set and a quasi-ordered size set is an extended well-founded set.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Extended Well-Founded Sets, Monotonic Function Spaces, and Cost-Size Products. (22 declarations; Kop & Vale 2021; Baader & Nipkow 1998)

**Sources**: [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Kop & Vale 2021](https://doi.org/10.4230/lipics.fscd.2021.31), *Tuple Interpretations for Higher-Order Complexity*


### Derivation Height and Complexity of Abstract Reduction Relations

`PaperLib.Computability.TermRewriting.DerivationHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/DerivationHeight.lean) · 23 public theorems · 2 definitions · 448 lines

This module develops the general theory of derivation height and size-indexed worst-case complexity functions for abstract binary reduction relations `r : α → α → Prop` under standard Lean axioms, building on `Relation.RelatesInSteps`, `Relation.Normal`, `Relation.SN`, and `Relation.Terminating` from `Cslib.Foundations.Relation`.

**Main definitions**

- `PaperLib.TermRewriting.derivationHeight`: the supremum in `ℕ∞` of lengths `n : ℕ` of reduction sequences `Relation.RelatesInSteps r a b n` starting at `a`.
- `PaperLib.TermRewriting.complexity`: the worst-case derivation height `⨆` in `ℕ∞` over all initial states `s ∈ T` of size `size s ≤ n`.

**Main results**

- `PaperLib.TermRewriting.exists_relatesInSteps_of_derivationHeight_eq_coe`: every finite derivation height `(m : ℕ∞)` is attained by an explicit `m`-step reduction sequence.
- `PaperLib.TermRewriting.derivationHeight_eq_zero_iff`: `derivationHeight r a = 0` if and only if `a` is a `Relation.Normal` form.
- `PaperLib.TermRewriting.derivationHeight_eq_iSup_succ`: dynamic-programming Bellman equation `derivationHeight r a = ⨆ b ∈ Relation.successors r a, (derivationHeight r b + 1)`.
- `PaperLib.TermRewriting.derivationHeight_lt_top_iff_sn`: König's lemma for finitely branching reduction relations (`derivationHeight r a < ⊤ ↔ Relation.SN r a`).
- `PaperLib.TermRewriting.terminating_of_wellFounded_measure`, `PaperLib.TermRewriting.derivationHeight_le_of_step_measure`, and `PaperLib.TermRewriting.complexity_le_of_step_measure`: termination from well-founded measures and quantitative upper bounds from strictly decreasing `ℕ`-valued step measures.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Derivation Height and Complexity of Abstract Reduction Relations. (23 declarations; Baader & Nipkow 1998; Terese 2003)

**Sources**: [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; Terese 2003, *Term Rewriting Systems*


### Random Descent, Diamond Consequences, Strong Bisimulation Transfer, and Coinductive Invariants

`PaperLib.Computability.TermRewriting.Diamond` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/Diamond.lean) · 48 public theorems · 5 definitions · 665 lines

This module extends `PaperLib.Computability.TermRewriting.AbstractRewriting` inside `namespace Relation` on universe-polymorphic carriers, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Additional `RelPow` algebra**: left-step splitting, additive concatenation decomposition, and normal-form absorption for exact-length reductions `RelPow r n a b`.
2. **Exact-length normal forms, random descent, and uniform normalization**: predicates `HasNormalFormN`, `HasRandomDescent`, and `IsUniformlyNormalizing`, together with step subtraction, strip property, Church–Rosser/local confluence, random descent, uniform normalization, and reduction-length bounds for `IsDiamond`.
3. **Strong bisimulation transfer and multi-step postponement**: one-step and multi-step simulation transfer, preservation of `wellFoundedPart (flip r)`, and multi-step postponement modulo a reflexive transitive strong bisimulation.
4. **Strong-normalization transfer, invariant subtypes, and coinductive safety**: equivalence between `wellFoundedPart (flip r)` and `IsStronglyNormalizing` / `TransGen`, simulation transfer, subtype invariance bridges, and the greatest coinductive safety invariant `CoindInvariant P r` via `OrderHom.gfp`.
5. **Non-vacuity and sharpness witnesses**: concrete finite separation witnesses on `Bool`, `Fin 3`, and `Fin 4`.

**Main definitions**

- `Relation.HasNormalFormN`, `Relation.HasRandomDescent`, `Relation.IsUniformlyNormalizing`: exact-length normal forms, random descent, and uniform normalization.
- `Relation.invariantOp`, `Relation.CoindInvariant`: monotone safety-step operator on `Set α` and its greatest coinductive invariant via `OrderHom.gfp`.

**Main results**

- `Relation.relPow_succ_iff`, `Relation.relPow_add`, `Relation.IsNormalForm.eq_of_relPow`, `Relation.IsNormalForm.zero_of_relPow`: exact-length `RelPow` splitting and normal-form absorption.
- `Relation.IsDiamond.relPow_sub_one`, `Relation.IsDiamond.step_reflTransGen`, `Relation.IsDiamond.isChurchRosser`, `Relation.IsDiamond.isLocallyConfluent`, `Relation.IsDiamond.hasRandomDescent`, `Relation.IsDiamond.acc_converse_of_hasNormalFormN`, `Relation.IsDiamond.isUniformlyNormalizing`, `Relation.IsDiamond.length_le_of_hasNormalFormN`: diamond consequences, random descent, uniform normalization, and reduction-length bounds.
- `Relation.IsStrongBisimulation.step_left`, `Relation.IsStrongBisimulation.step_right`, `Relation.IsStrongBisimulation.reflTransGen_left`, `Relation.IsStrongBisimulation.reflTransGen_right`, `Relation.IsStrongBisimulation.acc_converse_left`, `Relation.IsStrongBisimulation.acc_converse_right`, `Relation.IsStrongBisimulation.wellFoundedPart_iff`, `Relation.IsStrongBisimulation.postpone_reflTransGen`: strong bisimulation transfer and multi-step postponement.
- `Relation.mem_wellFoundedPart_flip_iff_isStronglyNormalizing`, `Relation.wellFoundedPart_flip_iff_forall`, `Relation.wellFoundedPart_flip_iff_transGen`, `Relation.wellFoundedPart_flip_of_sim`, `Relation.isDiamond_subtype_of`, `Relation.isLocallyConfluent_subtype_of`, `Relation.wellFoundedPart_flip_subtype_iff`, `Relation.isTerminating_subtype_of_forall_mem`: strong-normalization transfer and subtype invariance bridges.
- `Relation.coindInvariant_eq_invariantOp`, `Relation.mem_coindInvariant_iff`, `Relation.coindInvariant_iff_forall_reflTransGen`, `Relation.coindInvariant_coind`, `Relation.coindInvariant_step`: fixed-point unfolding, coinduction, and reachability characterization for `Relation.CoindInvariant`.
- `Relation.exists_isDiamond_uniformlyNormalizing_hasRandomDescent_fin4`, `Relation.exists_isLocallyConfluent_not_hasRandomDescent_fin4`, `Relation.exists_not_isUniformlyNormalizing_bool`, `Relation.exists_isStrongBisimulation_fin3`, `Relation.exists_coindInvariant_fin3`: finite non-vacuity and sharpness witnesses.

**Sources**: Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Down Conditional Pairs and Inner-Theory Semantics for EGTRSs

`PaperLib.Computability.TermRewriting.DownConditionalPairs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/DownConditionalPairs.lean) · 37 public theorems · 23 definitions · 1,085 lines

Develops the positional characterization of `EGTRS.InnerRewRM`, inner-theory satisfaction, feasibility, and joinability (`CondAtom.SatisfiesInner`, `ConditionalPair.SatisfiesInnerCond`, `ConditionalPair.IsInnerFeasible`, `ConditionalPair.IsInnerInfeasible`, `ConditionalPair.IsInnerJoinableRel`, `ConditionalPair.IsInnerJoinableMod`), Down Conditional Pairs (`RewriteRule.dcp`, `EGTRS.dcpSet`), their semantic characterization, and separation witnesses inside `namespace FirstOrder.Language`. All results use standard Lean axioms only.

**Public declarations** (extracted from source; the module docstring lists none)

`EGTRS.innerRewRM_isMuPropagating`, `hornDerives_innerRewClauses_iff_crTheoryClauses`, `EGTRS.innerRewRM_iff_exists_nonRoot_pos`, `EGTRS.innerRewRM_le_rewRM`, `SatisfiesInner`, `satisfiesInner_def`, `satisfiesInner_fo_iff`, `satisfiesInner_orientedEq_iff`, `satisfiesInner_fo_toRM_iff`, `satisfiesInner_fo_toEGTRS_iff`, `satisfiesInner_fo_innerRew_iff`, `satisfiesInner_iff_satisfies_of_ne_innerRew`, `SatisfiesInnerCond`, `satisfiesInnerCond_def`, `satisfiesInnerCond_iff`, `satisfiesInnerCond_iff_satisfiesCond_of_no_innerRew`, `IsInnerFeasible`, `isInnerFeasible_def`, `isInnerFeasible_iff`, `IsInnerInfeasible`, `isInnerInfeasible_def`, `isInnerInfeasible_iff`, `IsInnerJoinableRel`, `isInnerJoinableRel_def`, `isInnerJoinableRel_iff`, `IsInnerJoinableRel.mono`, `isInnerJoinableRel_of_isTrivial`, `isInnerJoinableRel_of_isInnerInfeasible`, `IsInnerJoinableMod`, `isInnerJoinableMod_def`, `isInnerJoinableMod_iff`, `IsInnerJoinableMod.mono`, `IsInnerJoinableMod.mono_eqv`, `isInnerJoinableMod_of_isTrivial`, `isInnerJoinableMod_of_isInnerInfeasible`, `isInnerJoinableMod_of_isInnerJoinableRel`, `RewriteRule.dcp`, `RewriteRule.dcp_def`, `EGTRS.dcpSet`, `EGTRS.dcpSet_def` …

**Sources**: Ohlebusch 2002, *Advanced Topics in Term Rewriting*; Terese 2003, *Term Rewriting Systems*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Peterson & Stickel 1981](https://doi.org/10.1145/322248.322251), *Complete sets of reductions for some equational theories*; [Jouannaud & Kirchner 1986](https://doi.org/10.1137/0215084), *Completion of a set of rules modulo a set of equations*; [Kaplan 1984](https://doi.org/10.1016/0304-3975(84)90087-2), *Conditional rewrite rules*; [Lucas 2002](https://doi.org/10.1016/s0890-5401(02)93176-7), *Context-sensitive rewriting strategies*


### Equational Confluence Criteria for EGTRSs via Conditional Critical Pairs and CVPs

`PaperLib.Computability.TermRewriting.EConfluenceCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/EConfluenceCriteria.lean) · 23 public theorems · 7 definitions · 1,488 lines

Develops Huet-style and Jouannaud--Kirchner equational confluence criteria for Equational Generalized Term Rewriting Systems (`EGTRS`) inside `namespace FirstOrder.Language`, reusing `EGTRSPositionalSteps` and `AbstractModulo`:

1. **Canonical conditional critical and variable pair sets** (`EGTRS.ccpRules`, `EGTRS.ccpEqRules`, `EGTRS.ccpRulesEq`, `EGTRS.cvpRulesRew`, `EGTRS.cvpEqRew`, `EGTRS.cvpRulesOrientedEq`).
2. **Exact characterizations of Huet's properties $\alpha$ and $\gamma$** (`EGTRS.hasPropertyAlpha_iff_ccp_cvp`, `EGTRS.hasPropertyGamma_iff_ccp_cvp`).
3. **$E$-confluence and non-$E$-confluence criteria** (`EGTRS.isChurchRosserModWith_rewRM_of_ccp_cvp_joinable`, `EGTRS.isEConfluent_of_ccp_cvp_joinable`, `EGTRS.not_isEConfluent_of_nonJoinable_ccp_or_cvp`).
4. **CVP joinability criteria and sharp $\mu$-left-linear criteria** (`EGTRS.cvpRulesRew_isModJoinable_of_muHom_muCompat`, `EGTRS.cvpEqRew_isModJoinable_of_muHom_muCompat`, `EGTRS.cvpRulesOrientedEq_isModJoinable_of_muLeftLinear_muHom_muCompat`, `EGTRS.isEConfluent_of_muLeftLinear_muHom_ccp_joinable`, `EGTRS.isEConfluent_of_top_leftLinear_ccp_joinable`).
5. **Sharpness counterexample** (`exists_muLeftLinear_muCompat_not_isEConfluent`), showing that left-$\mu$-homogeneity cannot be omitted when $\mu \ne \top$.

**Public declarations** (extracted from source; the module docstring lists none)

`ccpRules`, `ccpRules_def`, `mem_ccpRules_iff`, `ccpEqRules`, `ccpEqRules_def`, `mem_ccpEqRules_iff`, `ccpRulesEq`, `ccpRulesEq_def`, `mem_ccpRulesEq_iff`, `cvpRulesRew`, `cvpRulesRew_def`, `mem_cvpRulesRew_iff`, `cvpEqRew`, `cvpEqRew_def`, `mem_cvpEqRew_iff`, `cvpRulesOrientedEq`, `cvpRulesOrientedEq_def`, `mem_cvpRulesOrientedEq_iff`, `hasPropertyAlpha_iff_ccp_cvp`, `hasPropertyGamma_iff_ccp_cvp`, `isChurchRosserModWith_rewRM_of_ccp_cvp_joinable`, `isEConfluent_of_ccp_cvp_joinable`, `not_isEConfluent_of_nonJoinable_ccp_or_cvp`, `cvpRulesRew_isModJoinable_of_muHom_muCompat`, `cvpEqRew_isModJoinable_of_muHom_muCompat`, `cvpRulesOrientedEq_isModJoinable_of_muLeftLinear_muHom_muCompat`, `isEConfluent_of_muLeftLinear_muHom_ccp_joinable`, `isEConfluent_of_top_leftLinear_ccp_joinable`, `exists_muLeftLinear_muCompat_not_isEConfluent`

**Sources**: Ohlebusch 2002, *Advanced Topics in Term Rewriting*; Terese 2003, *Term Rewriting Systems*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Huet 1980](https://doi.org/10.1145/322217.322230), *Confluent reductions: Abstract properties and applications to term rewriting systems*; [Jouannaud & Kirchner 1986](https://doi.org/10.1137/0215084), *Completion of a set of rules modulo a set of equations*; [Kaplan 1984](https://doi.org/10.1016/0304-3975(84)90087-2), *Conditional rewrite rules*; [Lucas 2002](https://doi.org/10.1016/s0890-5401(02)93176-7), *Context-sensitive rewriting strategies*


### Equational Generalized Term Rewriting Systems and First-Order Semantics

`PaperLib.Computability.TermRewriting.EGTRS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/EGTRS.lean) · 75 public theorems · 62 definitions · 1,029 lines

Formalizes Equational Generalized Term Rewriting Systems (EGTRSs), conditional rewrite rules, `μ`-homogeneity, `μ`-compatibility, `μ`-left-linearity, extended first-order relational signatures, parametric Horn theories (`𝒯_Eq`, `𝒯_R`, `𝒯_{R,M}`, `𝒯_{R/M}`, `𝒯^{CR}_ℛ`), and the bridge to abstract rewriting modulo an equivalence relation in `namespace FirstOrder.Language`.

**Main declarations**

- `FirstOrder.Language.RewriteRule`, `RewriteRule.IsLeftNonVar`, `RewriteRule.IsTwoRule`, `RewriteRule.IsCollapsing`, `RewriteRule.IsLeftMuHomogeneous`, `RewriteRule.IsMuCompatible`, `RewriteRule.IsMuLeftLinear`, `RewriteRule.orient`, `RewriteRule.definedSymbols`: conditional rewrite rules and their syntactic classifications.
- `FirstOrder.Language.EGTRS`, `EGTRS.orientEquations`, `EGTRS.DependsOnRules`, `EGTRS.IsMuLeftLinear`: Equational Generalized Term Rewriting Systems.
- `FirstOrder.Language.EGTRSRel`, `EGTRSLanguage`, `EGTRS.relToPS`, `EGTRS.relToRM`, `RelAtom.toEGTRS`, `RelAtom.toPS`, `RelAtom.toRM`, `HornClause.toEGTRS`, `HornClause.toPS`, `HornClause.toRM`, `RewriteRule.toEGTRS`, `RewriteRule.toPS`, `RewriteRule.toRM`: extended relational signature and predicate translations.
- `FirstOrder.Language.EGTRS.theoryEqClauses`, `EGTRS.theoryRClauses`, `EGTRS.theoryPSClauses`, `EGTRS.theoryModClauses`, `EGTRS.crTheoryClauses`, `EGTRS.innerRewClauses`: parametric Horn theories of an EGTRS.
- `FirstOrder.Language.EGTRS.EqMod`, `EGTRS.RewOrientedEq`, `EGTRS.Rew`, `EGTRS.RewPS`, `EGTRS.RewMod`, `EGTRS.RewRM`, `EGTRS.RewRMPS`, `EGTRS.InnerRewRM`, `EGTRS.IsEConfluent`, `EGTRS.IsETerminating`: induced rewriting relations and modulo confluence/termination.

**Sources**: Ohlebusch 2002, *Advanced Topics in Term Rewriting*; Terese 2003, *Term Rewriting Systems*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Peterson & Stickel 1981](https://doi.org/10.1145/322248.322251), *Complete sets of reductions for some equational theories*; [Jouannaud & Kirchner 1986](https://doi.org/10.1137/0215084), *Completion of a set of rules modulo a set of equations*; [Kaplan 1984](https://doi.org/10.1016/0304-3975(84)90087-2), *Conditional rewrite rules*; [Lucas 2002](https://doi.org/10.1016/s0890-5401(02)93176-7), *Context-sensitive rewriting strategies*


### Positional Step Decompositions, MGU Conditional Critical Pairs, and Variable-Peak Lifting

`PaperLib.Computability.TermRewriting.EGTRSPositionalSteps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/EGTRSPositionalSteps.lean) · 26 public theorems · 5 definitions · 1,089 lines

Flags: 1 formalization caveat

Develops reusable positional rewriting foundations for Equational Generalized Term Rewriting Systems (EGTRSs) inside `namespace FirstOrder.Language` under standard Lean axioms: modulo joinability of conditional pairs (`ConditionalPair.IsModJoinable`), syntactic MGU conditional critical pairs and infinite-alphabet variable-disjoint renaming (`RewriteRule.mguCritPair`, `mguCritPairSet`, `Term.exists_termMGU_of_unifiable`, `RewriteRule.exists_fresh_var_of_infinite`, `RewriteRule.exists_varDisjoint_renaming_of_infinite`), `μ`-propagation and exact `μ`-active positional decompositions for `EGTRS.RewRM`, `EGTRS.RewRMPS`, `EGTRS.RewOrientedEq`, and `EGTRS.EqMod` together with `EGTRS.rewRMPS_le_comp_eqMod_rewRM`, and active-position dichotomy and variable-peak lifting (`Term.activePos_dichotomy`, `Term.subst_replaceAt_reflTransGen_of_muHom`, `Term.subst_replaceAt_transGen_of_two_activeVarPos`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsModJoinable`, `isModJoinable_def`, `isModJoinable_iff`, `IsModJoinable.mono`, `IsModJoinable.mono_eqv`, `isModJoinable_of_isTrivial`, `isModJoinable_of_isInfeasible`, `isModJoinable_of_isJoinableRel`, `RewriteRule.mguCritPair`, `RewriteRule.mguCritPair_def`, `mguCritPairSet`, `mguCritPairSet_def`, `mem_mguCritPairSet_iff`, `satisfiesCond_mguCritPair_iff`, `Term.exists_termMGU_of_unifiable`, `RewriteRule.exists_fresh_var_of_infinite`, `RewriteRule.exists_varDisjoint_renaming_of_infinite`, `isMuPropagating_rewRM`, `isMuPropagating_rewRMPS`, `isMuPropagating_rewOrientedEq`, `isMuPropagating_eqMod`, `satisfies_fo_toRM_iff_toEGTRS_of_not_dep`, `rewRM_iff_exists_activePos`, `rewRMPS_iff_exists_activePos`, `rewOrientedEq_iff_exists_activePos`, `rewRMPS_le_comp_eqMod_rewRM`, `Term.activePos_dichotomy`, `Term.subst_replaceAt_reflTransGen_of_muHom`, `Term.subst_replaceAt_transGen_of_two_activeVarPos`

**Sources**: Ohlebusch 2002, *Advanced Topics in Term Rewriting*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; Terese 2003, *Term Rewriting Systems*; [Huet 1980](https://doi.org/10.1145/322217.322230), *Confluent reductions: Abstract properties and applications to term rewriting systems*; [Jouannaud & Kirchner 1986](https://doi.org/10.1137/0215084), *Completion of a set of rules modulo a set of equations*; [Kaplan 1984](https://doi.org/10.1016/0304-3975(84)90087-2), *Conditional rewrite rules*; [Robinson 1965](https://doi.org/10.1145/321250.321253), *A machine-oriented logic based on the resolution principle*; [Lucas 2002](https://doi.org/10.1016/s0890-5401(02)93176-7), *Context-sensitive rewriting strategies*


### Core Equivalence Theorems and Fundamental Assumptions for EGTRSs

`PaperLib.Computability.TermRewriting.EGTRSSemantics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/EGTRSSemantics.lean) · 9 public theorems · 9 definitions · 1,415 lines

Proves the fundamental equivalence between `EGTRS.EqMod` and oriented-equation rewriting, the equivalence between `EGTRS.RewMod` and `Relation.RewriteMod EGTRS.EqMod EGTRS.RewRM`, the sandwich inclusions `EGTRS.RewRM ≤ EGTRS.RewRMPS ≤ EGTRS.RewMod` satisfying `Relation.FundamentalAssumption`, and a concrete finite separation witness.

**Main declarations**

- `FirstOrder.Language.EGTRS.rewOrientedEq_symm`, `EGTRS.instReflEqMod`, `EGTRS.instSymmEqMod`, `EGTRS.instTransEqMod`, `EGTRS.eqMod_equivalence`: symmetry of oriented-equation rewriting and equivalence-relation structure of `EGTRS.EqMod`.
- `FirstOrder.Language.EGTRS.eqMod_iff_reflTransGen_rewOrientedEq`: equivalence between `EqMod` and `(RewOrientedEq)^*` when `R.eqRel` does not depend on `R.rules`.
- `FirstOrder.Language.EGTRS.rewMod_eq_rewriteMod`, `EGTRS.rewRM_le_rewRMPS`, `EGTRS.rewRMPS_le_rewMod`, `EGTRS.fundamentalAssumption_rewRM`, `EGTRS.fundamentalAssumption_rewRMPS`: relational decomposition of `RewMod` and sandwich inclusions satisfying `Relation.FundamentalAssumption`.
- `FirstOrder.Language.exists_egtrs_petersonStickel_step`: non-vacuity and Peterson--Stickel separation witness.

**Sources**: [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; Terese 2003, *Term Rewriting Systems*; Ohlebusch 2002, *Advanced Topics in Term Rewriting*; [Peterson & Stickel 1981](https://doi.org/10.1145/322248.322251), *Complete sets of reductions for some equational theories*; [Jouannaud & Kirchner 1986](https://doi.org/10.1137/0215084), *Completion of a set of rules modulo a set of equations*; [Bachmair & Dershowitz 1989](https://doi.org/10.1016/0304-3975(89)90003-0), *Completion for rewriting modulo a congruence*


### Ground Congruence Closure, Ground Birkhoff Completeness, Flat Terms, and Conservative Extensions

`PaperLib.Computability.TermRewriting.GroundCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/GroundCongruence.lean) · 105 public theorems · 23 definitions · 1,027 lines

Uninterpreted and semantic ground congruence closure over arbitrary `FirstOrder.Language`, ground Birkhoff soundness, completeness, subsumption, equational-disequational satisfiability, flat applications, conservative constant extensions, and separation witnesses.

**Main declarations**

- `FirstOrder.Language.Congruence.groundCongruenceClosure`, `FirstOrder.Language.groundInstances`, `FirstOrder.Language.Congruence.semanticCongruenceClosure`
- `FirstOrder.Language.GroundModels`, `FirstOrder.Language.GroundEntails`, `FirstOrder.Language.semanticCongruenceClosure_iff_groundEntails`
- `FirstOrder.Language.GroundSat`, `FirstOrder.Language.groundSat_iff_not_mem_semanticCongruenceClosure`
- `FirstOrder.Language.FlatApp`, `FirstOrder.Language.constTerm`, `FirstOrder.Language.FlatApp.toTerm`, `FirstOrder.Language.FlatEq`
- `FirstOrder.Language.LHom.mapPair`, `FirstOrder.Language.LHom.mapFinEquation`, `FirstOrder.Language.ofArityInlLHom`, `FirstOrder.Language.constDefPairs`, `FirstOrder.Language.semanticCongruenceClosure_conservative_extension`
- `FirstOrder.Language.GroundWitnessSym`, `FirstOrder.Language.exists_groundCongruence_strictly_finer_than_semanticCongruence`, `FirstOrder.Language.exists_groundSat_separated_by_finEquations`

**Sources**: [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Bachmair, Tiwari & Vigneron 2003](https://doi.org/10.1023/b:jars.0000009518.26415.49), *Abstract congruence closure*; Terese 2003, *Term Rewriting Systems*; [Birkhoff 1935](https://doi.org/10.1017/s0305004100013463), *On the Structure of Abstract Algebras*; [Nelson & Oppen 1980](https://doi.org/10.1145/322186.322198), *Fast decision procedures based on congruence closure*


### Definite Horn Theories, Term-Model Completeness, Feasibility, and Semantic Termination

`PaperLib.Computability.TermRewriting.HornTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/HornTheory.lean) · 46 public theorems · 15 definitions · 693 lines

This module develops the syntax, model theory, proof theory, feasibility semantics, and semantic termination certificates of definite first-order Horn clauses over arbitrary first-order languages `L : Language.{u, v}` and variable types `α : Type w` inside `namespace FirstOrder.Language`, building on `Mathlib.ModelTheory` and `PaperLib.Logic.ProofTheory.Rewriting`.

**Main declarations**

- `FirstOrder.Language.RelAtom`, `RelAtom.toFormula`, `RelAtom.Realize`, `RelAtom.subst`, `RelAtom.relabel`, `RelAtom.varFinset`, `RelAtom.toBoundedFormula`: atomic relational formulas and their operations.
- `FirstOrder.Language.HornClause`, `HornClause.varFinset`, `HornClause.Realize`, `HornClause.toSentence`, `HornClause.realize_toSentence_iff`, `HornTheory`, `model_hornTheory_iff`: definite Horn clauses, universal closure sentences, and Horn theories.
- `FirstOrder.Language.HornDerives`, `HornDerives.mono`, `HornDerives.subst`, `HornDerives.sound`, `hornDerives_iff_models_atom`, `hornDerives_iff_of_rel_closed`: bottom-up Horn derivability, least term-model completeness, and predicate-dependency conservativity.
- `FirstOrder.Language.IsFeasible`, `IsInfeasible`, `isFeasible_hornTheory_iff`, `isInfeasible_of_model`, `isTerminating_of_wellFounded_model`: feasibility, semantic infeasibility, and semantic termination certificates.
- `FirstOrder.Language.exists_hornDerives_and_models_atom`, `exists_hornTheory_isInfeasible`, `exists_hornTheory_isTerminating`: non-vacuity witnesses.

**Sources**: Lloyd 1987, *Foundations of Logic Programming*; Ohlebusch 2002, *Advanced Topics in Term Rewriting*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [van Emden & Kowalski 1976](https://doi.org/10.1145/321978.321991), *The semantics of predicate logic as a programming language*; [Zantema 1994](https://doi.org/10.1006/jsco.1994.1003), *Termination of term rewriting: interpretation and type elimination*


### Knuth–Bendix Ordering, Dershowitz LPO, and Ground Term-Rewrite Comparators

`PaperLib.Computability.TermRewriting.KnuthBendixCompare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/KnuthBendixCompare.lean) · 68 public theorems · 13 definitions · 1,418 lines

Flags: 2 formalization caveats

Total decidable `Ordering`-valued term-rewrite comparators and polymorphic reduction orders on `FirstOrderTerm F ar V` and `GroundTerm F ar` under standard Lean axioms.

**Main definitions**

- `PaperLib.TermRewriting.KnuthBendixCompare.IsAdmissibleWeight`: admissibility of `(w0, w)` with respect to symbol arities and precedence.
- `PaperLib.TermRewriting.KnuthBendixCompare.termWeight`, `varMultiset`, `varCount`, `IsUnaryZeroPow`: structural term weight, variable multisets, and unary zero-weight powers.
- `PaperLib.TermRewriting.KnuthBendixCompare.KboLT`, `ReducesUnderKbo`: polymorphic Knuth–Bendix ordering and finite-TRS orientation predicate.
- `PaperLib.TermRewriting.KnuthBendixCompare.lexOrdFin`, `knuthBendixTermCompare`, `lpoTermCompare`: kernel-computable three-way ground comparators for KBO and LPO.

**Main results**

- `PaperLib.TermRewriting.KnuthBendixCompare.kboLT_isStrictOrder`, `KboLT.of_isSubterm`, `KboLT.func_congr_arg`, `KboLT.subst_lt`, `wellFounded_kboLT`: reduction-order and well-foundedness theorems for polymorphic KBO without finiteness assumptions on `F`.
- `PaperLib.TermRewriting.KnuthBendixCompare.isTerminating_rewriteStep_of_reducesUnderKbo`: strong normalization for finite TRSs oriented by an admissible well-founded KBO.
- `PaperLib.TermRewriting.KnuthBendixCompare.knuthBendixOrder_totalOnGround_rewriteOrder`, `lpoOrder_totalOnGround_rewriteOrder`: total ground reduction-order soundness for KBO and LPO.
- `PaperLib.TermRewriting.KnuthBendixCompare.lpoTermCompare_eq_lt_of_reducesUnderLpo_step`, `tupleLex_iff_listLex`, `distributivity_lpo_not_kbo`: Buchholz bridge, tuple/list lexicographic equivalence, and LPO–KBO distributivity separation.

**Literature-linked results**

- *theorem, close match* — Defines admissible weight functions with unary zero-weight exception, polymorphic Knuth-Bendix orderings on first-order terms, and three-way Ordering-valued ground comparators for KBO and LPO. (9 declarations; Knuth & Bendix 1970; Dershowitz 1982; Baader & Nipkow 1998)
- *theorem, close match* — Proves strict-order, subterm, context-monotonicity, substitution-stability, well-foundedness, and rewrite-termination theorems for KBO, ground totality of three-way KBO and LPO comparators, and distributivity separation between LPO and KBO. (11 declarations; Knuth & Bendix 1970; Dershowitz 1982; Baader & Nipkow 1998)

**Sources**: [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Knuth & Bendix 1970](https://zbmath.org/?q=an:0188.04902), *Simple word problems in universal algebras*; [Dershowitz 1982](https://doi.org/10.1016/0304-3975(82)90026-3), *Orderings for term-rewriting systems*


### Peterson–Stickel Confluence Criteria for Equational Generalized Term Rewriting Systems

`PaperLib.Computability.TermRewriting.PSEConfluenceCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/PSEConfluenceCriteria.lean) · 7 public theorems · 12 definitions · 1,033 lines

This module establishes abstract and positional Peterson–Stickel `E`-confluence criteria for Equational Generalized Term Rewriting Systems (EGTRSs) inside `namespace FirstOrder.Language`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Sufficient `E`-confluence with Down Conditional Pairs**: Church–Rosser modulo `E` for `R.RewRMPS` and `E`-confluence of an `E`-terminating EGTRS from modulo joinability of `R.lccpRules`, `R.cvpRulesPS`, `R.dcpSet`, `R.lccpEqRules`, and `R.cvpEqPS`.
2. **Necessary condition / non-`E`-confluence criterion**: any non-`R/E`-joinable pair in `R.lccpRules`, `R.cvpRulesPS`, or `R.dcpSet` refutes `R.IsEConfluent`.
3. **Sufficient `E`-confluence without Down Conditional Pairs**: eliminating Down Conditional Pairs by sliding local coherence along equational steps into root PS-r-up-peaks and closing via normal-form well-founded induction, plus an LCCP-only criterion under left-`μ`-homogeneity and `μ`-compatibility.
4. **Separating example**: a concrete `E`-terminating EGTRS (`a = b`, `f(x, x) → g(x)`, `μ = ⊤`) satisfying every hypothesis of the DCP-free criterion while failing Huet's property `γ` for `R.RewRM` modulo `R.RewOrientedEq`.

**Main results**

- `FirstOrder.Language.EGTRS.isChurchRosserModWith_rewRMPS_of_lccp_cvp_dcp`: Peterson–Stickel Church–Rosser criterion modulo `E` with Down Conditional Pairs.
- `FirstOrder.Language.EGTRS.isEConfluent_of_lccp_cvp_dcp`: Peterson–Stickel `E`-confluence criterion with Down Conditional Pairs.
- `FirstOrder.Language.EGTRS.not_isEConfluent_of_nonJoinable_lccp_cvp_or_dcp`: non-`E`-confluence criterion from a non-joinable pair in `R.lccpRules`, `R.cvpRulesPS`, or `R.dcpSet`.
- `FirstOrder.Language.EGTRS.isChurchRosserModWith_rewRMPS_without_dcp`: Peterson–Stickel Church–Rosser criterion modulo `E` without Down Conditional Pairs.
- `FirstOrder.Language.EGTRS.isEConfluent_without_dcp`: Peterson–Stickel `E`-confluence criterion without Down Conditional Pairs.
- `FirstOrder.Language.EGTRS.isEConfluent_without_dcp_of_muHom_muCompat`: LCCP-only `E`-confluence criterion under left-`μ`-homogeneity and `μ`-compatibility.
- `FirstOrder.Language.exists_eConfluent_without_dcp_witness`: separating `E`-confluent EGTRS failing Huet's property `γ`.

**Sources**: Ohlebusch 2002, *Advanced Topics in Term Rewriting*; Terese 2003, *Term Rewriting Systems*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Peterson & Stickel 1981](https://doi.org/10.1145/322248.322251), *Complete sets of reductions for some equational theories*; [Jouannaud & Kirchner 1986](https://doi.org/10.1137/0215084), *Completion of a set of rules modulo a set of equations*; [Bachmair & Dershowitz 1989](https://doi.org/10.1016/0304-3975(89)90003-0), *Completion for rewriting modulo a congruence*


### Peterson--Stickel Peak Analysis for Equational Generalized Term Rewriting Systems

`PaperLib.Computability.TermRewriting.PSPeakAnalysis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/PSPeakAnalysis.lean) · 37 public theorems · 24 definitions · 1,354 lines

Develops the peak analysis for Peterson--Stickel rewriting (`EGTRS.RewRMPS`) in Equational Generalized Term Rewriting Systems (EGTRSs) inside `namespace FirstOrder.Language`, under standard Lean axioms only:

1. **Canonical PS pair sets & non-collapsingness**: `EGTRS.lccpRules`, `EGTRS.lccpEqRules`, `EGTRS.cvpRulesPS`, `EGTRS.cvpEqPS`, `RewriteRule.IsNonCollapsingSet`.
2. **PS-r-peak analysis & local confluence modulo `E`**: disjoint/variable/critical/down peak theorems, root-symbol preservation and LCCP infeasibility with a collapsing sharpness counterexample, root PS-r-up-peak joinability, and full characterizations of `Relation.IsLocallyConfluentModWith R.EqMod R.RewRMPS R.RewRM`.
3. **PS-c-peak analysis & local coherence modulo `E`**: disjoint/root/down PS-c-peak right-strict joinability, ELCCP infeasibility with a non-root counterexample, equational PS CVP modulo joinability with a non-modulo counterexample, and characterizations of local coherence and weak local coherence of `R.RewRMPS` modulo `R.RewOrientedEq`.

**Public declarations** (extracted from source; the module docstring lists none)

`EGTRS.lccpRules`, `EGTRS.lccpRules_def`, `EGTRS.mem_lccpRules_iff`, `EGTRS.lccpEqRules`, `EGTRS.lccpEqRules_def`, `EGTRS.mem_lccpEqRules_iff`, `EGTRS.cvpRulesPS`, `EGTRS.cvpRulesPS_def`, `EGTRS.mem_cvpRulesPS_iff`, `EGTRS.cvpEqPS`, `EGTRS.cvpEqPS_def`, `EGTRS.mem_cvpEqPS_iff`, `RewriteRule.IsNonCollapsingSet`, `RewriteRule.isNonCollapsingSet_def`, `RewriteRule.isNonCollapsingSet_iff`, `disjoint_psRPeak_joinable`, `variable_psRUpPeak_leftStrictJoinable`, `variable_psRUpPeak_strictJoinable`, `cvpRulesPS_leftStrictJoinable`, `cvpRulesPS_strictJoinable`, `critical_psRUpPeak_iff_lccp`, `rootSymbol_eq_of_eqMod_of_nonCollapsing`, `lccp_infeasible_of_nonCollapsing_not_defined`, `psRDownPeak_iff_dcp`, `psRUpPeak_root_joinableMod_of_lccp_cvp`, `isLocallyConfluentModWith_rewRMPS_rewRM_iff`, `isLocallyConfluentModWith_rewRMPS_rewRM_iff_of_muHom_muCompat`, `disjoint_psCPeak_rightStrictJoinableMod`, `psCDownPeak_rightStrictJoinable`, `psCRootPeak_rightStrictJoinable`, `elccp_infeasible_of_nonCollapsing_rootNe`, `elccp_infeasible_of_nonCollapsing_rootPos`, `cvpEqPS_joinableMod_of_muHom_muCompat`, `cvpEqPS_leftStrictJoinableMod_of_two_pos`, `cvpEqPS_rightStrictJoinableMod_of_rhs_activeVar`, `isLocallyCoherentMod_rewRMPS_iff`, `isWeaklyLocallyCoherentMod_rewRMPS_iff`, `isLocallyCoherentMod_rewRMPS_iff_of_isETerminating`, `isLocallyCoherentMod_rewRMPS_iff_lccp_of_muHom_muCompat`, `exists_feasible_lccp_collapsing_counterexample` …

**Sources**: Ohlebusch 2002, *Advanced Topics in Term Rewriting*; Terese 2003, *Term Rewriting Systems*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Peterson & Stickel 1981](https://doi.org/10.1145/322248.322251), *Complete sets of reductions for some equational theories*; [Jouannaud & Kirchner 1986](https://doi.org/10.1137/0215084), *Completion of a set of rules modulo a set of equations*; [Kaplan 1984](https://doi.org/10.1016/0304-3975(84)90087-2), *Conditional rewrite rules*; [Lucas 2002](https://doi.org/10.1016/s0890-5401(02)93176-7), *Context-sensitive rewriting strategies*


### Positions, Replacement Maps, and Unification for First-Order Terms

`PaperLib.Computability.TermRewriting.Positions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/Positions.lean) · 101 public theorems · 29 definitions · 1,243 lines

Flags: 1 formalization caveat

This module develops the positional calculus of first-order terms over an arbitrary `FirstOrder.Language`, including subterm extraction, subterm replacement, context-sensitive replacement maps, active and frozen positions and variables, `μ`-linearity, `μ`-homogeneity, monotone propagation along active positions, and syntactic and equational unification.

**Main declarations**

- `FirstOrder.Language.TermPos`, `TermPos.Disjoint`: positions in a term and parallel disjointness.
- `FirstOrder.Language.ReplacementMap`, `ReplacementMap.top`, `ReplacementMap.bot`: context-sensitive replacement maps and their extreme elements.
- `FirstOrder.Language.RootSymbol`: tagged function symbols `Σ k, L.Functions k`.
- `FirstOrder.Language.Term.IsVar`, `Term.rootSymbol?`, `Term.subtermAt`, `Term.replaceAt`: basic positional operations on first-order terms.
- `FirstOrder.Language.Term.positions`, `Term.nonVarPositions`, `Term.subtermPositions`, `Term.varPositions`: position sets of a term.
- `FirstOrder.Language.Term.activePositions`, `Term.activeNonVarPositions`, `Term.activeVarPositions`, `Term.frozenPositions`, `Term.activeVars`, `Term.frozenVars`, `Term.IsMuHomogeneous`, `Term.IsMuLinear`, `Term.IsLinear`: context-sensitive positional predicates and variable classifications.
- `FirstOrder.Language.Term.IsUnifier`, `Term.IsMoreGeneral`, `Term.IsMGU`, `Term.IsEUnifier`, `Term.IsCompleteSetOfEUnifiers`: syntactic and equational unification predicates.
- `FirstOrder.Language.Term.IsMuPropagating`, `Term.replaceAt_rel_of_active`, `Term.subst_reflTransGen_of_not_frozen`, `Term.subst_transGen_of_active`, `Term.subst_replaceAt_eq_of_unique_varPos`: propagation and substitution-lifting theorems.

**Sources**: [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; Terese 2003, *Term Rewriting Systems*; Ohlebusch 2002, *Advanced Topics in Term Rewriting*; [Huet 1980](https://doi.org/10.1145/322217.322230), *Confluent reductions: Abstract properties and applications to term rewriting systems*; [Lucas 2002](https://doi.org/10.1016/s0890-5401(02)93176-7), *Context-sensitive rewriting strategies*; [Robinson 1965](https://doi.org/10.1145/321250.321253), *A machine-oriented logic based on the resolution principle*; [Stickel 1981](https://doi.org/10.1145/322261.322262), *A unification algorithm for associative-commutative functions*; [Baader & Schulz 1996](https://doi.org/10.1006/jsco.1996.0009), *Unification in the Union of Disjoint Equational Theories: Combining Decision Procedures*


### Simplification Orders, Kruskal Termination, LPO, and Knuth–Bendix Orders

`PaperLib.Computability.TermRewriting.SimplificationKruskalOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/SimplificationKruskalOrder.lean) · 77 public theorems · 28 definitions · 1,409 lines

Term-rewriting termination theory via rewrite orders, simplification orders, Kruskal's tree theorem, Dershowitz's theorem, lexicographic path orders (LPO), and Knuth–Bendix orders (KBO) under standard Lean axioms.

**Main definitions**

- `PaperLib.TermRewriting.SimplificationOrder.IsRewriteOrder`, `IsGroundSimplificationOrder`, `IsSimplificationOrder`: strict rewrite orders and ground / open simplification orders on `L.Term V`.
- `PaperLib.TermRewriting.SimplificationOrder.TermHomeoEmbed`: homeomorphic term embedding on `L.Term V`.
- `PaperLib.TermRewriting.SimplificationOrder.varCount`, `termWeight`, `iterateUnary`, `IsAdmissibleWeight`, `Kbo`: variable multiplicity, structural term weight, admissible weight functions, and Knuth–Bendix orders on `L.Term V`.
- `PaperLib.TermRewriting.SimplificationOrder.AckermannFn`, `ackermannLang`, `ackermannPrec`, `ackermannRules`: Ackermann signature, precedence, and term rewriting system.

**Main results**

- `PaperLib.TermRewriting.SimplificationOrder.exists_termHomeoEmbed_of_finite`: Kruskal's tree theorem for first-order terms over finite signatures and finite variables.
- `PaperLib.TermRewriting.SimplificationOrder.groundSimplificationOrder_finite_isWellFounded`, `simplificationOrder_finiteSig_isWellFounded`, `not_wellFounded_groundSimplification_infiniteVar`: Dershowitz's simplification-order well-foundedness theorem and sharpness without substitution stability.
- `PaperLib.TermRewriting.SimplificationOrder.lexPathOrder_isSimplificationOrder`, `lexPathOrder_ground_trichotomous`, `lexPathOrder_totalPrecedence_isSimplification`: LPO simplification-order and ground-totality theorems.
- `PaperLib.TermRewriting.SimplificationOrder.kbo_isSimplificationOrder`, `kbo_wellFounded`, `kbo_wellFounded_of_finite`, `knuthBendixOrder_admissibleWeight_groundTotal`: KBO simplification-order, well-foundedness, and ground-totality theorems.
- `PaperLib.TermRewriting.SimplificationOrder.ackermannRules_lpo_oriented`, `exists_nontrivial_kbo_admissible`, `not_groundTotal_of_incomparable_prec`: Ackermann LPO orientation and KBO admissibility / ground-totality sharpness results.

**Literature-linked results**

- *theorem, exact match* — Defines rewrite orders, ground and open simplification orders, homeomorphic term embedding, admissible weights and Knuth-Bendix orders, and the Ackermann term rewriting system. (8 declarations; Dershowitz 1982; Kruskal 1960; Knuth & Bendix 1970; Baader & Nipkow 1998)
- *theorem, exact match* — Proves Kruskal's tree WQO property for homeomorphic term embedding, Dershowitz's well-foundedness theorem for simplification orders over finite signatures, simplification-order and ground-totality theorems for LPO and KBO, and LPO orientation of Ackermann's rewrite rules. (11 declarations; Dershowitz 1982; Kruskal 1960; Nash-Williams 1963; Knuth & Bendix 1970)

**Sources**: [Dershowitz 1982](https://doi.org/10.1016/0304-3975(82)90026-3), *Orderings for term-rewriting systems*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Kruskal 1960](https://doi.org/10.1090/s0002-9947-1960-0111704-1), *Well-Quasi-Ordering, The Tree Theorem, and Vazsonyi's Conjecture*; [Nash-Williams 1963](https://doi.org/10.1017/s0305004100003844), *On well-quasi-ordering finite trees*; [Knuth & Bendix 1970](https://zbmath.org/?q=an:0188.04902), *Simple word problems in universal algebras*


### Signature Splitting and Recursive Term Flattening for Ground Equations

`PaperLib.Computability.TermRewriting.TermFlattening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/TermFlattening.lean) · 32 public theorems · 12 definitions · 752 lines

Signature decomposition into positive-arity function symbols and nullary constants, definitional constant extensions for DAG-shared subterms, and recursive flattening of uninterpreted ground equations and disequations inside `namespace FirstOrder.Language`.

**Main declarations**

- **Positive-arity and nullary signature splitting**: `FirstOrder.Language.PosSym`, `FirstOrder.Language.NullSym`, `FirstOrder.Language.ofAritySplitLHom`, `FirstOrder.Language.ofArityUnsplitLHom`, `FirstOrder.Language.ofAritySplit_conservative_extension`.
- **Definitional constant extensions**: `FirstOrder.Language.FlattenAux`, `FirstOrder.Language.extendConstFlatLHom`, `FirstOrder.Language.flatConstDefPairs`, `FirstOrder.Language.groundCongruenceClosure_extendConst_conservative_extension`.
- **Recursive term and equation flattening**: `FirstOrder.Language.flattenHead`, `FirstOrder.Language.flattenTermFlatEqs`, `FirstOrder.Language.flattenEquationsConstEqs`, `FirstOrder.Language.flattenEquationsFlatEqs`, `FirstOrder.Language.flattenEquations_finite`, `FirstOrder.Language.flattenEquations_conservative_extension`, `FirstOrder.Language.groundSat_flattenEquations_conservative_extension`.
- **Non-vacuity witness**: `FirstOrder.Language.exists_flattenEquations_witness`.

**Sources**: [Bachmair, Tiwari & Vigneron 2003](https://doi.org/10.1023/b:jars.0000009518.26415.49), *Abstract congruence closure*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Kapur 1997](https://doi.org/10.1007/3-540-62950-5_59), *Shostak's congruence closure as completion*; [Nelson & Oppen 1980](https://doi.org/10.1145/322186.322198), *Fast decision procedures based on congruence closure*; [Downey, Sethi & Tarjan 1980](https://doi.org/10.1145/322217.322228), *Variations on the common subexpression problem*


### Uninterpreted Congruence Closure via Canonical Ground Term Rewriting

`PaperLib.Computability.TermRewriting.UninterpretedCC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/UninterpretedCC.lean) · 37 public theorems · 12 definitions · 829 lines

This module develops the rewriting-theoretic foundations of uninterpreted congruence closure over first-order ground terms (`GroundTerm F ar`), including single-step ground term rewriting (`TermRewriteStep`), equivalence with uninterpreted ground congruence closure, interreduced systems (`IsReducedTermSystem`), flat and constant rewrite rules (`FlatOrConstRule`), termination via Dershowitz--Manna multiset orderings, and the diamond property and confluence for reduced flat-or-constant systems.

**Main declarations**

- **General ground term rewriting**: `FirstOrder.Language.TermRewriteStep`, `FirstOrder.Language.reflTransGen_func_congr`, `FirstOrder.Language.eqvGen_func_congr`, `FirstOrder.Language.eqvGen_termRewriteStep_iff_groundCongruenceClosure`, `FirstOrder.Language.IsReducedTermSystem`, `FirstOrder.Language.eq_of_eqvGen_of_isNormalForm_of_isConfluent_term`.
- **Flat and constant rewrite rules, termination, and confluence**: `FirstOrder.Language.FlatOrConstRule`, `FirstOrder.Language.FlatOrConstRule.lhs`, `FirstOrder.Language.FlatOrConstRule.rhsConst`, `FirstOrder.Language.FlatOrConstRule.rhs`, `FirstOrder.Language.FlatOrConstRule.toPair`, `FirstOrder.Language.FlatOrConstRule.toPairs`, `FirstOrder.Language.FlatOrConstRule.IsOrientedBy`, `FirstOrder.Language.IsFlatSystemOrientedBy`, `FirstOrder.Language.constMultiset`, `FirstOrder.Language.isTerminating_flatOrConst`, `FirstOrder.Language.hasDiamond_of_isReduced_flatOrConst`, `FirstOrder.Language.isConfluent_of_isReduced_flatOrConst`.

**Sources**: [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Bachmair, Tiwari & Vigneron 2003](https://doi.org/10.1023/b:jars.0000009518.26415.49), *Abstract congruence closure*; [Kapur 1997](https://doi.org/10.1007/3-540-62950-5_59), *Shostak's congruence closure as completion*; [Dershowitz & Manna 1979](https://doi.org/10.1145/359138.359142), *Proving termination with multiset orderings*; [Nelson & Oppen 1980](https://doi.org/10.1145/322186.322198), *Fast decision procedures based on congruence closure*; [Downey, Sethi & Tarjan 1980](https://doi.org/10.1145/322217.322228), *Variations on the common subexpression problem*


