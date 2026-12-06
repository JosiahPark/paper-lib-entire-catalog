# P Fun

Area `PaperLib.Data.PFun` of DeepMind's PaperLib: 4 modules, 397 public theorems, 102 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CockettLackRestriction/RestrictionPartialInverse` | 78 | Cockett–Lack Restriction Categories: Split Idempotents, Joins, Partial Isos, and Total Maps |
| `InverseSemigroupElgotIter/RestrictionElgot` | 150 | Restriction, Antidomain, Symmetric Inverse Monoid, and Conway–Elgot Iteration on `PFun` |
| `KleeneScottDomain/PartialFunctionDomain` | 83 | Flat Partial-Function Scott Domain, Kleene Least Fixed Points, and `while`-Loop Semantics |
| `WhileSemanticsBlumStep/WhileParkCoinduction` | 86 | Deterministic Partial While Semantics, Park Coinduction, KAT Laws, and Floyd--Hoare Logic |

### Cockett–Lack Restriction Categories: Split Idempotents, Joins, Partial Isos, and Total Maps

`PaperLib.Data.PFun.CockettLackRestriction.RestrictionPartialInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/PFun/CockettLackRestriction/RestrictionPartialInverse.lean) · 78 public theorems · 40 definitions · 1,388 lines

This module develops Cockett–Lack restriction categories on top of `CategoryTheory.RestrictionCategory`, `PaperLib.Data.StreamSeqPFunDomain.PFunLe`, `InverseSemigroup`, `SymmetricInverseMonoid`, `CategoryTheory.WideSubcategory`, and `CategoryTheory.CartesianMonoidalCategory`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.PointedRestrictionStore.IsRestrictionOperator`: `Prop`-valued Cockett–Lack axioms (R.1)–(R.4) characterizing `RestrictionCategory` structures.
- `PaperLib.Data.PointedRestrictionStore.RestrictionLe`, `PaperLib.Data.PointedRestrictionStore.RestrictionCompatible`, `PaperLib.Data.PointedRestrictionStore.IsRestrictionCompatibleSet`: natural restriction partial order and pairwise compatibility on hom-sets.
- `PaperLib.Data.PointedRestrictionStore.IsSplitRestrictionCategory`, `PaperLib.Data.PointedRestrictionStore.HasJoinRestriction`, `PaperLib.Data.PointedRestrictionStore.IsJoinRestrictionCategory`: split and join-restriction categories, with `restrictionIdempotentCompleteLattice` and `pfunRestrictionIdempotentOrderIsoSet`.
- `PaperLib.Data.PointedRestrictionStore.IsPartialInverse`, `PaperLib.Data.PointedRestrictionStore.IsPartialIso`, `PaperLib.Data.PointedRestrictionStore.PartialIsoEnd`: partial isomorphisms and their inverse semigroup of endomorphisms.
- `PaperLib.Data.PointedRestrictionStore.totalMorphismProperty`, `PaperLib.Data.PointedRestrictionStore.TotalSubcat`, `PaperLib.Data.PointedRestrictionStore.CartesianRestrictionCategory`: total-map wide subcategory and cartesian restriction category structure.

**Main results**

- `PaperLib.Data.PointedRestrictionStore.restrictionCategory_iff_exists_isRestrictionOperator`, `PaperLib.Data.PointedRestrictionStore.isRestrictionOperator_pfunDomId`, and negative sharpness witnesses (`not_isRestrictionOperator_pfunEmpty`, `not_isRestrictionOperator_of_res_id_eq_swapBool`).
- `PaperLib.Data.PointedRestrictionStore.pfun_restrictionIdempotent_domainLattice`: `PartialFun.{u}` is a split join-restriction category with `RestrictionIdempotent (PartialFun.of α) ≃o Set α` preserving complete-lattice operations.
- `PaperLib.Data.PointedRestrictionStore.restrictionPartialIso_inverseSemigroup`: idempotents of `PartialIsoEnd X` are restriction idempotents, faithful Wagner–Preston representation, `PartialIsoEnd (PartialFun.of α) ≃* SymmetricInverseMonoid α`, and a non-commutative `Fin 2` witness.
- `PaperLib.Data.PointedRestrictionStore.totalMaps_restrictionFixed_subcategory`: `CartesianMonoidalCategory (TotalSubcat C)` for cartesian restriction categories and product-preserving equivalence `TotalSubcat PartialFun.{u} ≌ Type u`.

**Literature-linked results**

- *theorem, exact match* — Cockett–Lack restriction axioms (R.1)–(R.4), partial order and compatibility, join/split/cartesian restriction categories, and the total-map subcategory. (8 declarations; Cockett & Lack 2002; Cockett & Lack 2003; Cockett & Lack 2007)
- *theorem, close match* — Partial isomorphisms in restriction categories and the inverse semigroup of partial-iso endomorphisms, isomorphic to partial bijections on types. (6 declarations; Cockett & Lack 2002; Lawson 1998)

**Sources**: [Cockett & Lack 2002](https://doi.org/10.1016/s0304-3975(00)00382-0), *Restriction categories I: categories of partial maps*; [Cockett & Lack 2003](https://doi.org/10.1016/s0304-3975(01)00245-6), *Restriction categories II: partial map classification*; [Cockett & Lack 2007](https://doi.org/10.1017/s0960129507006056), *Restriction categories III: colimits, partial limits and extensivity*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*


### Restriction, Antidomain, Symmetric Inverse Monoid, and Conway–Elgot Iteration on `PFun`

`PaperLib.Data.PFun.InverseSemigroupElgotIter.RestrictionElgot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/PFun/InverseSemigroupElgotIter/RestrictionElgot.lean) · 150 public theorems · 27 definitions · 1,421 lines

Algebraic and fixed-point structures on `PFun` (`α →. β`) over `PaperLib.Data.StreamSeqPFunDomain.PFunLe`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.OptionPFunRelTarski.pfunSubId`, `pfunDom`, `pfunAntidom`, `pfunRan`, `pfunAntiran`, `PFunSubId`, `pfunSubIdOrderIso`, `pfunModalDiamond`, `pfunModalBox`: subidentity partial maps, domain/antidomain/range/antirange restriction operators, Boolean algebra isomorphism `PFunSubId α ≃o Set α`, and modal operators.
- `PaperLib.Data.OptionPFunRelTarski.IsInjectivePFun`, `pfunConvInv`, `InjectivePFun`, `injectivePFunEquivPartialPerm`, `injectivePFunIdempotentsOrderIso`, `wagnerPrestonPFunHom`: symmetric inverse monoid of injective partial self-maps and Wagner–Preston embedding.
- `PaperLib.Data.OptionPFunRelTarski.pfunElgotSeq`, `pfunElgotSumElim`, `pfunElgotSumMap`, `IsTotalPFun`, `pfunElgotIter`: diagrammatic Kleisli composition, sum combinators, totality, and Bloom–Ésik Conway/Elgot iteration on `PFun`.

**Main results**

- `PaperLib.Data.OptionPFunRelTarski.pfun_domainAntidomain_restrictionMonoid`: antidomain axioms (A1)–(A3), Cockett–Lack restriction axioms (D1)–(D4), `PFunSubId α ≃o Set α`, modal correspondence, `PaperLib.Semigroup.PFunMonoid` bridge, and negative right-ample witnesses.
- `PaperLib.Data.OptionPFunRelTarski.pfun_injectiveInverseSemigroup_wagnerPreston`: `InjectivePFun α ≃* PartialPerm α`, idempotent lattice isomorphism to `Set α`, natural order and two-sided ample laws, and faithful order-embedding Wagner–Preston representation.
- `PaperLib.Data.OptionPFunRelTarski.pfun_conwayElgotIteration_leastDefinedFix`: unfolding, `IsLeast`/Park induction, naturality, dinaturality, codiagonal, deterministic and partial uniformity, Bekič pairing, and countdown/divergent witnesses.

**Literature-linked results**

- *theorem, close match* — Boolean subidentity algebra, domain/antidomain/range restriction operators, modal diamond and box operators, and left-ample restriction monoid laws on PFun. (7 declarations; Desharnais, Möller & Struth 2006; Desharnais & Struth 2010; Cockett & Lack 2002)
- *theorem, exact match* — Symmetric inverse monoid of injective partial functions (PartialPerm) and the Wagner–Preston faithful representation theorem. (5 declarations; Lawson 1998; Petrich 1984; Howie 1995)
- *theorem, exact match* — Conway–Elgot iteration operator on partial functions realizing least defined fixed points and Bekić decomposition. (5 declarations; Elgot 1975; Bloom & Ésik 1993)

**Sources**: [Cockett & Lack 2002](https://doi.org/10.1016/s0304-3975(00)00382-0), *Restriction categories I: categories of partial maps*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; Petrich 1984, *Inverse Semigroups*; [Desharnais, Möller & Struth 2006](https://doi.org/10.1145/1183278.1183285), *Kleene algebra with domain*; [Desharnais & Struth 2010](https://doi.org/10.1016/j.scico.2010.05.007), *Internal axioms for domain semirings*; [Elgot 1975](https://doi.org/10.1016/s0049-237x(08)71949-9), *Monadic Computation And Iterative Algebraic Theories*; [Bloom & Ésik 1993](https://doi.org/10.1007/978-3-642-78034-9), *Iteration Theories*


### Flat Partial-Function Scott Domain, Kleene Least Fixed Points, and `while`-Loop Semantics

`PaperLib.Data.PFun.KleeneScottDomain.PartialFunctionDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/PFun/KleeneScottDomain/PartialFunctionDomain.lean) · 83 public theorems · 20 definitions · 1,074 lines

This module develops the domain-theoretic structure of partial functions `α →. β` (`Mathlib.Data.PFun`) under the graph-inclusion information order, culminating in Kleene's least fixed-point theorem, Scott/Park fixed-point induction, and denotational semantics of tail-recursive `while`-loops. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.StreamSeqPFunDomain.PFunLe`: graph-inclusion information ordering on `α →. β`.
- `PaperLib.Data.StreamSeqPFunDomain.pfunEmpty`: the everywhere-undefined bottom partial function.
- `PaperLib.Data.StreamSeqPFunDomain.pfunDomainOrder`: explicit `PartialOrder (α →. β)` (not an orphan global instance on `PFun`).
- `PaperLib.Data.StreamSeqPFunDomain.PFunConsistent` and `PaperLib.Data.StreamSeqPFunDomain.pfunConsistentSup`: pairwise consistency and exact directed/consistent suprema.
- `PaperLib.Data.StreamSeqPFunDomain.pfunDomainOmegaCPO`: explicit `OmegaCompletePartialOrder` structure on `α →. β` extending `pfunDomainOrder`.
- `PaperLib.Data.StreamSeqPFunDomain.IsCompactPFunElement`: domain-theoretic compact elements.
- `PaperLib.Data.StreamSeqPFunDomain.PFunScottContinuous` and `PaperLib.Data.StreamSeqPFunDomain.PFunOmegaContinuous`: Scott-continuous and `ω`-continuous functionals on `α →. β`.
- `PaperLib.Data.StreamSeqPFunDomain.pfunKleeneLeastFixedPoint`: Kleene's least fixed point as the `ω`-supremum of iterated approximants from `pfunEmpty`.
- `PaperLib.Data.StreamSeqPFunDomain.PFunAdmissible`: admissible predicates for Scott fixed-point induction.
- `PaperLib.Data.StreamSeqPFunDomain.whileLoopFunctional`, `PaperLib.Data.StreamSeqPFunDomain.whileLoopDenotation`, `PaperLib.Data.StreamSeqPFunDomain.whileLoopStep`, and `PaperLib.Data.StreamSeqPFunDomain.WhileLoopTerminatesIn`: denotational and step-indexed semantics of tail-recursive `while`-loops.

**Main results**

- `PaperLib.Data.StreamSeqPFunDomain.pfunDomainOrder_dcpo`: directed completeness of `(α →. β, pfunDomainOrder)`.
- `PaperLib.Data.StreamSeqPFunDomain.isCompactPFunElement_iff_dom_finite`: compact elements are precisely the partial functions with finite domain.
- `PaperLib.Data.StreamSeqPFunDomain.pfunScottContinuous_iff_finite_approx`: finite-approximation characterization of Scott continuity on `α →. β`.
- `PaperLib.Data.StreamSeqPFunDomain.pfunKleeneLeastFixedPoint_isLeast_fixedPt`: Kleene's least fixed-point theorem.
- `PaperLib.Data.StreamSeqPFunDomain.pfunScottFixedPointInduction` and `PaperLib.Data.StreamSeqPFunDomain.pfunParkInduction`: Scott and Park fixed-point induction principles.
- `PaperLib.Data.StreamSeqPFunDomain.whileLoopDenotation_eq_pfunFix`, `PaperLib.Data.StreamSeqPFunDomain.mem_whileLoopDenotation_iff_exists_steps`, `PaperLib.Data.StreamSeqPFunDomain.whileLoop_partialCorrectness`, and `PaperLib.Data.StreamSeqPFunDomain.whileLoop_terminates_of_wf`: equivalence with `PFun.fix`, step-indexed termination, Hoare partial correctness, and well-founded termination, together with concrete terminating and diverging loop witnesses.

**Literature-linked results**

- *theorem, exact match* — Graph-inclusion DCPO/omega-CPO structure on PFun α β, finite-domain characterization of compact elements, Kleene least fixed point theorem, and Scott/Park fixed-point induction. (8 declarations; Handbook of logic in computer science. V 1994; Gierz, Hofmann, Keimel et al. 1980; Davey & Priestley 2002; Cadiou & Manna 1972)
- *theorem, close match* — Denotational semantics of while loops as Kleene least fixed points, finite-step termination equivalence, partial correctness, and well-founded termination. (5 declarations; Winskel 1993; Cadiou & Manna 1972)

**Sources**: Handbook of logic in computer science. V 1994, *Handbook of logic in computer science. Vol. 3: Semantic structures*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; Winskel 1993, *The Formal Semantics of Programming Languages*; Gunter 1992, *Semantics of Programming Languages: Structures and Techniques*; [Cadiou & Manna 1972](https://doi.org/10.1145/942580.807072), *Recursive definitions of partial functions and their computations*


### Deterministic Partial While Semantics, Park Coinduction, KAT Laws, and Floyd--Hoare Logic

`PaperLib.Data.PFun.WhileSemanticsBlumStep.WhileParkCoinduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/PFun/WhileSemanticsBlumStep/WhileParkCoinduction.lean) · 86 public theorems · 15 definitions · 1,283 lines

Develops the denotational and step-indexed operational semantics of deterministic `while` loops over Mathlib's partial functions `PFun` (`α →. β`), together with Kleene--Kozen KAT-style loop identities, Park simulation and bisimulation coinduction, Rogers--Kleene tail-recursion elimination, and Floyd--Hoare partial and total correctness (soundness and completeness). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.BirkhoffSeparationWhile.pfunLe`, `PaperLib.Data.BirkhoffSeparationWhile.pfunSeq`, `PaperLib.Data.BirkhoffSeparationWhile.pfunIf`: refinement order, sequential composition, and conditional branching on `PFun`.
- `PaperLib.Data.BirkhoffSeparationWhile.pfunWhileStep`, `PaperLib.Data.BirkhoffSeparationWhile.pfunWhileFunctional`, `PaperLib.Data.BirkhoffSeparationWhile.pfunWhileLoop`: finite-step approximations, one-step loop functional, and `PFun.fix`-based `while` loop.
- `PaperLib.Data.BirkhoffSeparationWhile.HoarePartial`, `PaperLib.Data.BirkhoffSeparationWhile.HoareTotal`, `PaperLib.Data.BirkhoffSeparationWhile.pfunWlp`, `PaperLib.Data.BirkhoffSeparationWhile.pfunWp`: Floyd--Hoare partial and total correctness triples and Dijkstra weakest (liberal) preconditions.

**Main results**

- `PaperLib.Data.BirkhoffSeparationWhile.pfunWhile_leastFixedPoint_unfolding`: fixed-point unfolding, Park induction, `ω`-Scott continuity on `α → Part α`, and `ωSup` equivalence.
- `PaperLib.Data.BirkhoffSeparationWhile.pfunWhile_simulation`, `PaperLib.Data.BirkhoffSeparationWhile.pfunWhile_bisimulation`, `PaperLib.Data.BirkhoffSeparationWhile.pfunWhileLoop_unroll`, `PaperLib.Data.BirkhoffSeparationWhile.pfunWhileLoop_seq_self`, `PaperLib.Data.BirkhoffSeparationWhile.pfunWhileLoop_unroll_two`, `PaperLib.Data.BirkhoffSeparationWhile.pfunWhileLoop_seq_of_imp`, `PaperLib.Data.BirkhoffSeparationWhile.pfunWhileLoop_comm_of_comm`, `PaperLib.Data.BirkhoffSeparationWhile.pfunWhileLoop_sum_eq_fix`, `PaperLib.Data.BirkhoffSeparationWhile.pfunFix_eq_whileLoop`: simulation, bisimulation, KAT-style loop transformation laws, and Rogers--Kleene tail-recursion elimination.
- `PaperLib.Data.BirkhoffSeparationWhile.pfunWhile_hoarePartialCorrectness_soundComplete`, `PaperLib.Data.BirkhoffSeparationWhile.pfunWhile_hoareTotal_of_wellFounded`, `PaperLib.Data.BirkhoffSeparationWhile.pfunWhile_hoareTotal_iff_wellFounded_variant`: Floyd--Hoare partial and total correctness, `PFun.core`/`PFun.preimage` bridges, invariant completeness via weakest liberal preconditions, and well-founded variant completeness, together with terminating and diverging concrete loop witnesses.

**Literature-linked results**

- *theorem, close match* — While-loop least-fixed-point unfolding, simulation and bisimulation invariants, idempotence, and algebraic correspondence with Elgot fixpoint iteration. (6 declarations; Park 1981; Winskel 1993; Kozen 2000; Kozen & Smith 1997)
- *theorem, exact match* — Soundness and completeness of Floyd–Hoare partial correctness rules for while loops, Dijkstra weakest (liberal) preconditions, and well-founded variant criterion for total correctness. (6 declarations; Floyd 1967; Hoare 1969; Cook 1978; Dijkstra 1976)

**Sources**: Winskel 1993, *The Formal Semantics of Programming Languages*; Dijkstra 1976, *A Discipline of Programming*; Gunter 1992, *Semantics of Programming Languages: Structures and Techniques*; Handbook of logic in computer science. V 1994, *Handbook of logic in computer science. Vol. 3: Semantic structures*; [Park 1981](https://doi.org/10.1007/bfb0017309), *Concurrency and automata on infinite sequences*; [Kozen 2000](https://doi.org/10.1145/343369.343378), *On Hoare logic and Kleene algebra with tests*; [Kozen & Smith 1997](https://doi.org/10.1007/3-540-63172-0_43), *Kleene algebra with tests: Completeness and decidability*; [Floyd 1967](https://doi.org/10.1090/psapm/019/0235771), *Assigning meanings to programs*; [Hoare 1969](https://doi.org/10.1145/363235.363259), *An axiomatic basis for computer programming*; [Cook 1978](https://doi.org/10.1137/0207005), *Soundness and Completeness of an Axiom System for Program Verification*


