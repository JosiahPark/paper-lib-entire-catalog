# Back And Forth

Area `PaperLib.ModelTheory.BackAndForth` of DeepMind's PaperLib: 21 modules, 983 public theorems, 345 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CountingLogic` | 55 | Counting First-Order Logic, Bijective EF Games, and Standard EF Games |
| `EFComonadBisim` | 5 | Ehrenfeucht–Fraïssé Comonad Paths and Open Pathwise-Embedding Bisimulation |
| `EFComonadEquiv` | 15 | Ehrenfeucht–Fraïssé Comonad Equivalences, Counting Logic, and Equality Collapse |
| `EPPA` | 35 | Extension Property for Partial Automorphisms (EPPA) and Coherent EPPA |
| `EhrenfeuchtFraisse` | 38 | Hintikka Formulas, the Ehrenfeucht–Fraïssé Theorem, and Finite-Vocabulary Sharpness |
| `EhrenfeuchtFraisseTheorem/CycleGraphConnectivity` | 7 | Simple-Graph Sum Composition, Cycle EF Equivalence, and Graph Connectivity Non-Definability |
| `EhrenfeuchtFraisseTheorem/EhrenfeuchtFraisseGame` | 54 | Finite Ehrenfeucht–Fraïssé Games, Partial-Isomorphism Systems, and Disjoint-Sum Composition |
| `EhrenfeuchtFraisseTheorem/OrderedSumThresholds` | 19 | Feferman–Vaught Ordered-Sum EF Composition and Finite Linear-Order Thresholds |
| `ExtensionFamily` | 96 | Forth Families, Extension Families, and Potential Embeddings |
| `Fraisse` | 31 | Ultrahomogeneous Extension Characterizations and Fraïssé's Amalgamation Theorem |
| `GameComonad` | 63 | Proper Factorisation on Structures and the Ehrenfeucht–Fraïssé Game Comonad |
| `GraphExpanded` | 21 | Graph-Expanded Carriers, Isomorphism Bijection, and Atomic-Type Correspondence |
| `ModalComonad` | 84 | The Modal Game Comonad `M_k` |
| `PartialIsomorphism` | 55 | Finite Partial Isomorphisms, Back-and-Forth Sequences, and Exact Karp Equivalence |
| `PebblingComonad` | 63 | The Pebbling Game Comonad `P_k` |
| `PosExistential` | 49 | Positive Existential Fragments and One-Sided Simulation Games |
| `QuantifierRank` | 47 | Finitary Quantifier Rank and Bounded-Rank Tuple Equivalence |
| `RelationalBridge` | 39 | Unnested Ehrenfeucht–Fraïssé Equivalence and General Karp Relationalization |
| `RelationalCategory` | 53 | Categories of First-Order Structures, Factorisation Data, and Equality Expansion |
| `UniversalPoset` | 81 | The Countable Universal Homogeneous Poset |
| `UnnestedFormula` | 73 | Unnested First-Order Formulas and Hodges's Unnesting Theorem |

### Counting First-Order Logic, Bijective EF Games, and Standard EF Games

`PaperLib.ModelTheory.BackAndForth.CountingLogic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/CountingLogic.lean) · 55 public theorems · 22 definitions · 981 lines

This module develops finite-rank counting first-order logic (`#FO_k`), Hella's bijective Ehrenfeucht–Fraïssé games, and standard `k`-round Ehrenfeucht–Fraïssé games with constants across arbitrary universes over first-order languages without positive-arity function symbols:

1. **Counting first-order logic (`#FO_k`) and bijective EF games (Hella's theorem)**: `CountingBoundedFormula`, `CountingSentence`, `CountingBoundedFormula.quantifierRank`, `CountingBoundedFormula.Realize`, `BoundedFormula.toCounting`, `CountingRankEquiv`, and `BijectiveEFEquiv`, with soundness over arbitrary structures and Hella's completeness theorem over finite structures for arbitrary signatures without positive-arity function symbols.
2. **Standard `k`-round Ehrenfeucht–Fraïssé games with constants** (`EFRoundEquiv`): soundness relative to `FirstOrder.Language.BoundedRankEquiv` over arbitrary structures, together with completeness both for arbitrary structures over finite signatures and for finite structures over arbitrary signatures (without positive-arity function symbols).
3. **Concrete non-vacuity and separation witnesses**: `Fin 2` versus `Fin 3` over the empty language separating `CountingRankEquiv 1` from `BoundedRankEquiv 1` and `EFRoundEquiv 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`CountingBoundedFormula`, `CountingSentence`, `not`, `top`, `inf`, `sup`, `ex`, `all`, `quantifierRank`, `quantifierRank_falsum`, `quantifierRank_equal`, `quantifierRank_rel`, `quantifierRank_imp`, `quantifierRank_existsGe`, `quantifierRank_not`, `quantifierRank_top`, `quantifierRank_inf`, `quantifierRank_sup`, `quantifierRank_ex`, `quantifierRank_all`, `Realize`, `realize_falsum`, `realize_equal`, `realize_rel`, `realize_imp`, `realize_existsGe`, `realize_not`, `realize_top`, `realize_inf`, `realize_sup`, `realize_ex`, `realize_all`, `listInf`, `quantifierRank_listInf_le`, `realize_listInf`, `BoundedFormula.toCounting`, `BoundedFormula.quantifierRank_toCounting`, `BoundedFormula.realize_toCounting`, `CountingRankEquiv`, `BijectiveEFEquiv` …

**Literature-linked results**

- *theorem, exact match* — Hella's theorem characterizing rank-k counting first-order equivalence over finite structures by k-round bijective Ehrenfeucht–Fraïssé games, with strict separation from standard EF equivalence. (6 declarations; Hella 1996; Cai, Fürer & Immerman 1992; Libkin 2004)
- *theorem, exact match* — Soundness and completeness of k-round Ehrenfeucht–Fraïssé games for bounded quantifier-rank equivalence over finite relational signatures with constants and over finite structures. (3 declarations; Ehrenfeucht 1961; Libkin 2004; Ebbinghaus & Flum 1995)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Hella 1996](https://doi.org/10.1006/inco.1996.0070), *Logical Hierarchies in PTIME*; [Cai, Fürer & Immerman 1992](https://doi.org/10.1007/bf01305232), *An optimal lower bound on the number of variables for graph identification*; [Ehrenfeucht 1961](https://doi.org/10.4064/fm-49-2-129-141), *An application of games to the completeness problem for formalized theories*


### Ehrenfeucht–Fraïssé Comonad Paths and Open Pathwise-Embedding Bisimulation

`PaperLib.ModelTheory.BackAndForth.EFComonadBisim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/EFComonadBisim.lean) · 5 public theorems · 27 definitions · 1,484 lines

Path subcategory of `(efComonad L k).Coalgebra`, equivalence with categorical abstract paths (`CategoryTheory.MorphismProperty.IsAbstractPath`), and comonadic bisimulation characterization of `k`-round Ehrenfeucht–Fraïssé games and bounded quantifier-rank equivalence `FO_k`. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`efCoalgebraEmbedding`, `efCoalgebraEmbedding_def`, `efCoalgebraEmbedding_iff`, `IsPath`, `isPath_def`, `isPath_iff`, `isPath_iff_total`

**Literature-linked results**

- *theorem, exact match* — Characterization of path coalgebras via total prefix chains and categorical abstract paths, and equivalence of open pathwise-embedding bisimulation on equality expansions with k-round EF games and FO_k. (6 declarations; Abramsky & Shah 2021)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Abramsky & Shah 2021](https://doi.org/10.1093/logcom/exab048), *Relating structure and power: Comonadic semantics for computational resources*


### Ehrenfeucht–Fraïssé Comonad Equivalences, Counting Logic, and Equality Collapse

`PaperLib.ModelTheory.BackAndForth.EFComonadEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/EFComonadEquiv.lean) · 15 public theorems · 9 definitions · 1,391 lines

This module establishes the logical characterizations of co-Kleisli equivalence (`HomEquiv`) and co-Kleisli isomorphism (`CokleisliIso`) for the `k`-round Ehrenfeucht–Fraïssé game comonad `efComonad L k` on `Struc.{max u w} L`:

1. **One-sided simulation characterization**: homomorphisms `efObj L k A ⟶ B` correspond to `L.OneSidedEFSim false k Fin.elim0 Fin.elim0`, and homomorphisms between the equality-expanded structures `A.withEqRel` and `B.withEqRel` correspond to `L.OneSidedEFSim true k Fin.elim0 Fin.elim0`, across all signatures and cardinalities.
2. **Positive existential equivalences and constant-count dichotomy**: over finite relational signatures with constants, `(efComonad L k).HomEquiv A B` coincides with `L.EqFreePosExistentialEquiv k A B`, while `(efComonad L.withEqRel k).HomEquiv A.withEqRel B.withEqRel` coincides with `L.PosExistentialEquiv k A B`. When `[Subsingleton L.Constants]`, the two coincide sharply, whereas for `twoConstLanguage` (two constants), `HomEquiv` holds without `withEqRel` and fails with it.
3. **Bijective games, counting logic, and Cokleisli isomorphism**: across all signatures and structures, `(efComonad L.withEqRel k).CokleisliIso A.withEqRel B.withEqRel` is equivalent to `L.BijectiveEFEquiv k Fin.elim0 Fin.elim0`, and over finite structures to rank-`k` counting first-order equivalence `L.CountingRankEquiv k Fin.elim0 Fin.elim0`.
4. **Non-degenerate separation witness**: over `Language.empty` for `k = 1`, `Fin 2` and `Fin 3` are `HomEquiv`-equivalent for `efComonad Language.empty.withEqRel 1` but not `CokleisliIso`.

**Main declarations**

- `FirstOrder.Language.nonempty_efHom_iff_oneSidedEFSim`, `FirstOrder.Language.efComonad_homEquiv_iff_oneSidedEFSim`, `FirstOrder.Language.nonempty_efWithEqRelHom_iff_oneSidedEFSim`, `FirstOrder.Language.efComonad_withEqRel_homEquiv_iff_oneSidedEFSim`
- `FirstOrder.Language.eqFreePosExistentialEquiv_iff_efComonad_homEquiv`, `FirstOrder.Language.posExistentialEquiv_iff_efComonad_withEqRel_homEquiv`, `FirstOrder.Language.nonempty_efWithEqRelHom_of_efHom_of_subsingleton`, `FirstOrder.Language.efComonad_homEquiv_iff_withEqRel_of_subsingleton`, `FirstOrder.Language.posExistentialEquiv_iff_efComonad_homEquiv_of_subsingleton`, `FirstOrder.Language.posExistentialEquiv_iff_eqFreePosExistentialEquiv_of_subsingleton`
- `FirstOrder.Language.twoConst_efComonad_homEquiv`, `FirstOrder.Language.not_twoConst_efComonad_withEqRel_homEquiv`
- `FirstOrder.Language.efComonad_withEqRel_cokleisliIso_iff_bijectiveEFEquiv`, `FirstOrder.Language.countingRankEquiv_iff_efComonad_withEqRel_cokleisliIso`
- `FirstOrder.Language.finTwo_finThree_efComonad_homEquiv_not_cokleisliIso`

**Literature-linked results**

- *theorem, exact match* — Equivalence of co-Kleisli homomorphisms and mutual co-Kleisli equivalence for E_k with one-sided EF simulation and positive existential fragments, and of co-Kleisli isomorphism on equality expansions with bijective EF games and counting logic. (8 declarations; Abramsky & Shah 2021; Abramsky, Dawar & Wang 2017)
- *theorem, close match* — Constant-count equality collapse when the signature has at most one constant, sharpness over two constants, and finite separation between co-Kleisli equivalence and co-Kleisli isomorphism. (7 declarations; Abramsky & Shah 2021)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Abramsky & Shah 2021](https://doi.org/10.1093/logcom/exab048), *Relating structure and power: Comonadic semantics for computational resources*; [Abramsky, Dawar & Wang 2017](https://doi.org/10.1109/lics.2017.8005129), *The pebbling comonad in Finite Model Theory*


### Extension Property for Partial Automorphisms (EPPA) and Coherent EPPA

`PaperLib.ModelTheory.BackAndForth.EPPA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/EPPA.lean) · 35 public theorems · 16 definitions · 937 lines

This module develops the general first-order theory of the Extension Property for Partial Automorphisms (EPPA, also known as the Hrushovski property) and coherent EPPA across arbitrary languages and universes, together with the coherentisation criterion and constructions in Lean with standard axioms for finite pure sets and finite simple graphs:

1. **EPPA-Witnesses, Coherent EPPA-Witnesses, and Amalgamation**:
- Extension of a partial automorphism `p : A ≃ₚ[L] A` along an embedding `ι : A ↪[L] B` by an automorphism `g : B ≃[L] B` (`FirstOrder.Language.PartialEquiv.IsExtendedBy`), EPPA-witnesses (`FirstOrder.Language.IsEPPAWitness`), coherent extension maps (`FirstOrder.Language.IsCoherentEPPAMap`), and coherent EPPA-witnesses (`FirstOrder.Language.IsCoherentEPPAWitness`).
- Class-level properties `FirstOrder.Language.HasEPPA` and `FirstOrder.Language.HasCoherentEPPA`, isomorphism transfer along equivalences of source and target structures, and the general implication that joint embedding plus EPPA yields the amalgamation property (`FirstOrder.Language.Amalgamation.of_jointEmbedding_hasEPPA`).
2. **The Coherentisation Criterion**:
- If `ι : A ↪[L] B` is an EPPA-witness such that the automorphism group of every substructure `D : L.Substructure A` extends homomorphically to `B ≃[L] B`, then `ι` is a coherent EPPA-witness (`FirstOrder.Language.isCoherentEPPAWitness_of_substructure_hom`).
3. **Coherent EPPA for Finite Pure Sets and Finite Simple Graphs**:
- Every finite structure in `FirstOrder.Language.empty` is a coherent EPPA-witness for itself (`FirstOrder.Language.empty.isCoherentEPPAWitness_refl`), yielding `FirstOrder.Language.empty.hasCoherentEPPA_finite` and `FirstOrder.Language.empty.hasEPPA_finite`.
- For any vertex type `V`, the Hodkinson–Otto valuation graph `SimpleGraph.valuationGraph V` on `V × (V → ZMod 2)` with explicit automorphism action `SimpleGraph.valuationGraphAut` yields a canonical coherent EPPA-witness for every finite simple graph, establishing `FirstOrder.Language.graph.hasCoherentEPPA_finite_simpleGraph` and `FirstOrder.Language.graph.hasEPPA_finite_simpleGraph`.
4. **Non-Vacuity and Negative Witness**:
- The age of the nontrivial three-vertex path graph $P_3$ (`FirstOrder.Language.PathThreeVertex`) satisfies the joint embedding property but fails amalgamation, hence fails both EPPA (`FirstOrder.Language.not_hasEPPA_age_pathThreeVertex`) and coherent EPPA (`FirstOrder.Language.not_hasCoherentEPPA_age_pathThreeVertex`).

**Main declarations**

- `FirstOrder.Language.PartialEquiv.IsExtendedBy`
- `FirstOrder.Language.IsEPPAWitness`
- `FirstOrder.Language.IsCoherentEPPAMap`
- `FirstOrder.Language.IsCoherentEPPAWitness`
- `FirstOrder.Language.HasEPPA`
- `FirstOrder.Language.HasCoherentEPPA`
- `FirstOrder.Language.Amalgamation.of_jointEmbedding_hasEPPA`
- `FirstOrder.Language.isCoherentEPPAWitness_of_substructure_hom`
- `FirstOrder.Language.empty.isCoherentEPPAWitness_refl`
- `FirstOrder.Language.empty.hasCoherentEPPA_finite`
- `FirstOrder.Language.empty.hasEPPA_finite`
- `SimpleGraph.valuationGraph`
- `SimpleGraph.valuationGraphAut`
- `SimpleGraph.valuationGraphAut_trans`
- `FirstOrder.Language.graph.exists_isCoherentEPPAWitness_valuationGraph`
- `FirstOrder.Language.graph.hasCoherentEPPA_finite_simpleGraph`
- `FirstOrder.Language.graph.hasEPPA_finite_simpleGraph`
- `FirstOrder.Language.not_hasEPPA_age_pathThreeVertex`
- `FirstOrder.Language.not_hasCoherentEPPA_age_pathThreeVertex`

**Literature-linked results**

- *theorem, exact match* — Amalgamation from joint embedding and EPPA, the Siniora–Solecki coherentisation criterion from homomorphic substructure-automorphism extensions, and coherent EPPA for finite pure sets. (6 declarations; Siniora & Solecki 2019; Herwig & Lascar 1999)
- *theorem, exact match* — Hrushovski's theorem and Siniora–Solecki's coherent refinement establishing coherent EPPA for finite simple graphs via valuation graphs, together with failure of EPPA on the age of P_3. (5 declarations; Hrushovski 1992; Siniora & Solecki 2019)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Hrushovski 1992](https://doi.org/10.1007/bf01305233), *Extending partial isomorphisms of graphs*; [Herwig & Lascar 1999](https://doi.org/10.1090/s0002-9947-99-02374-0), *Extending partial automorphisms and the profinite topology on free groups*; [Siniora & Solecki 2019](https://doi.org/10.1017/jsl.2019.32), *COHERENT EXTENSION OF PARTIAL AUTOMORPHISMS, FREE AMALGAMATION AND AUTOMORPHISM GROUPS*


### Hintikka Formulas, the Ehrenfeucht–Fraïssé Theorem, and Finite-Vocabulary Sharpness

`PaperLib.ModelTheory.BackAndForth.EhrenfeuchtFraisse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/EhrenfeuchtFraisse.lean) · 38 public theorems · 17 definitions · 983 lines

This module develops inductive depth-`k` Hintikka codes and finitary Hintikka characteristic formulas (`FirstOrder.Language.HintikkaCode`, `FirstOrder.Language.hintikkaCode`, `FirstOrder.Language.hintikkaFormula`), establishes the four-way Ehrenfeucht–Fraïssé equivalence and universe-independent Hintikka disjunctive normal form over finite relational vocabularies, characterizes first-order elementary equivalence via level-`ω` back-and-forth equivalence and finite-round game families, and constructs the countable unary-predicate counterexample demonstrating sharpness of the finite-vocabulary hypothesis (`FirstOrder.Language.FinSuppBits` and `FirstOrder.Language.FinSuppBitsWithAllTrue`).

**Main declarations**

- `FirstOrder.Language.HintikkaCode`, `FirstOrder.Language.hintikkaCode`, `FirstOrder.Language.HintikkaCode.toFormula`, `FirstOrder.Language.hintikkaFormula`: depth-`k` Hintikka codes, exact classification of finite-depth `TauCeti.BFEquiv` (`FirstOrder.Language.hintikkaCode_eq_iff_bfEquiv`), finiteness of pointed tuple quotients (`FirstOrder.Language.instFiniteQuotientBfTupleSetoid`), and finitary Hintikka formulas.
- `FirstOrder.Language.ehrenfeucht_fraisse_tfae`, `FirstOrder.Language.bfEquiv_natCast_iff_boundedRankEquiv`, `FirstOrder.Language.nonempty_efStrategy_iff_boundedRankEquiv`, `FirstOrder.Language.exists_hintikkaCode_set_realize_iff_of_univ`, `FirstOrder.Language.exists_hintikkaCode_set_realize_iff`, `FirstOrder.Language.BoundedFormula.instFiniteQuotientSemanticSetoid`, `FirstOrder.Language.elementarilyEquivalent_iff_bfEquiv_omega0`, `FirstOrder.Language.elementarilyEquivalent_iff_nonempty_efStrategy_family`: the four-way Ehrenfeucht–Fraïssé theorem, universe-independent Hintikka disjunctive normal form, finiteness of bounded-rank semantic equivalence classes, and level-`ω` elementary equivalence.
- `FirstOrder.Language.boundedRankEquiv_empty_elim0_iff`, `FirstOrder.Language.boundedRankEquiv_two_fin_two_fin_three`, `FirstOrder.Language.not_boundedRankEquiv_three_fin_two_fin_three`: pure-set cardinality truncation characterization and `[Nontrivial]` separation witnesses on `Fin 2` vs `Fin 3`.
- `FirstOrder.Language.FinSuppBits`, `FirstOrder.Language.FinSuppBitsWithAllTrue`, `FirstOrder.Language.elementarilyEquivalent_finSuppBits_finSuppBitsWithAllTrue`, `FirstOrder.Language.not_bfEquiv_one_finSuppBits_finSuppBitsWithAllTrue`, `FirstOrder.Language.not_bfEquiv_omega0_finSuppBits_finSuppBitsWithAllTrue`: countably infinite elementarily equivalent `TauCeti.natPredicateLanguage`-structures failing depth-`1` and depth-`ω` back-and-forth equivalence.

**Literature-linked results**

- *theorem, exact match* — Four-way Ehrenfeucht–Fraïssé equivalence over finite relational vocabularies, Hintikka disjunctive normal form, and characterization of elementary equivalence by finite-round back-and-forth games. (9 declarations; Ehrenfeucht 1961; Fraïssé 1954; Hodges 1993; Ebbinghaus & Flum 1995)
- *theorem, close match* — Countable infinite-unary-vocabulary counterexample of elementarily equivalent structures that are not back-and-forth equivalent at depth 1. (3 declarations; Hodges 1993; Ebbinghaus & Flum 1995)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Ehrenfeucht 1961](https://doi.org/10.4064/fm-49-2-129-141), *An application of games to the completeness problem for formalized theories*; [Fraïssé 1954](https://doi.org/10.24033/asens.1027), *Sur l'extension aux relations de quelques propriétés des ordres*


### Simple-Graph Sum Composition, Cycle EF Equivalence, and Graph Connectivity Non-Definability

`PaperLib.ModelTheory.BackAndForth.EhrenfeuchtFraisseTheorem.CycleGraphConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/EhrenfeuchtFraisseTheorem/CycleGraphConnectivity.lean) · 7 public theorems · 12 definitions · 1,033 lines

This module proves Feferman–Vaught disjoint-sum composition for simple graphs (`simpleGraphSum_efDuplicatorWins`, `simpleGraphSum_rankKElemEquiv`), `k`-round Ehrenfeucht–Fraïssé indistinguishability between a single long cycle `cycleGraph m` (`m ≥ (2 * k + 9) * 5 ^ k`) and a disjoint sum of two cycles (`cycleGraph_efDuplicatorWins_sum`, `cycleGraph_rankKElemEquiv_sum`), and first-order non-definability of graph connectivity (`not_firstOrder_definable_graphConnected`, `not_firstOrder_definable_graphConnected_fin`), all under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`simpleGraphSum_efDuplicatorWins`, `simpleGraphSum_rankKElemEquiv`, `cycleEFThreshold`, `cycleEFThreshold_def`, `cycleGraph_efDuplicatorWins_sum`, `cycleGraph_rankKElemEquiv_sum`, `not_firstOrder_definable_graphConnected`, `not_firstOrder_definable_graphConnected_fin`

**Literature-linked results**

- *theorem, exact match* — Disjoint-sum Ehrenfeucht–Fraïssé preservation for simple graphs, k-round indistinguishability between a long cycle and a disjoint union of two cycles, and non-definability of graph connectivity in first-order logic. (6 declarations; Feferman & Vaught 1959; Libkin 2004; Ebbinghaus & Flum 1995; Thomas 1993)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Feferman & Vaught 1959](https://doi.org/10.4064/fm-47-1-57-103), *The first order properties of products of algebraic systems*; [Thomas 1993](https://doi.org/10.1007/3-540-56610-4_89), *On the Ehrenfeucht-Fraïssé game in theoretical computer science*


### Finite Ehrenfeucht–Fraïssé Games, Partial-Isomorphism Systems, and Disjoint-Sum Composition

`PaperLib.ModelTheory.BackAndForth.EhrenfeuchtFraisseTheorem.EhrenfeuchtFraisseGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/EhrenfeuchtFraisseTheorem/EhrenfeuchtFraisseGame.lean) · 54 public theorems · 14 definitions · 910 lines

This module develops finite-round Ehrenfeucht–Fraïssé partial-isomorphism systems (`PaperLib.ModelTheory.HintikkaEFPreservation.IsPartialIsoSystem`), explicit winning game strategies (`PaperLib.ModelTheory.HintikkaEFPreservation.EFGameStrategy`), Duplicator victory (`PaperLib.ModelTheory.HintikkaEFPreservation.EFDuplicatorWins`), and rank-bounded elementary equivalence (`PaperLib.ModelTheory.HintikkaEFPreservation.RankKElemEquiv`) across arbitrary first-order languages and independent universe levels, under standard Lean axioms.

**Main declarations**

- **Partial-isomorphism systems and games**: `IsPartialIsoSystem`, `EFGameStrategy`, `EFDuplicatorWins`, `RankKElemEquiv`, arbitrary-signature sufficiency (`EFDuplicatorWins.rankKElemEquiv`), the six-way finite relational Ehrenfeucht–Fraïssé theorem (`ehrenfeuchtFraisse_tfae`, `ehrenfeuchtFraisse_iff_rankKElemEquiv`, `forall_efDuplicatorWins_iff_elementarilyEquivalent`), and the infinite-vocabulary sharpness witness (`exists_infiniteRelational_rankKElemEquiv_not_efDuplicatorWins`).
- **Feferman–Vaught disjoint-sum composition**: `DisjointSum`, `FinitePartialIso.disjointSum`, `efDuplicatorWins_prod`, `disjointSum_efDuplicatorWins`, and `disjointSum_rankKElemEquiv`.

**Literature-linked results**

- *theorem, exact match* — Six-way finite relational Ehrenfeucht–Fraïssé theorem equating Duplicator winning strategies, partial-isomorphism systems, Hintikka codes, and rank-k elementary equivalence, with infinite-vocabulary sharpness. (6 declarations; Ehrenfeucht 1961; Fraïssé 1954; Hodges 1993; Ebbinghaus & Flum 1995)
- *theorem, exact match* — Feferman–Vaught product and disjoint-sum preservation of k-round Ehrenfeucht–Fraïssé game equivalence. (3 declarations; Feferman & Vaught 1959; Hodges 1993; Libkin 2004)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Ehrenfeucht 1961](https://doi.org/10.4064/fm-49-2-129-141), *An application of games to the completeness problem for formalized theories*; [Fraïssé 1954](https://doi.org/10.24033/asens.1027), *Sur l'extension aux relations de quelques propriétés des ordres*; [Feferman & Vaught 1959](https://doi.org/10.4064/fm-47-1-57-103), *The first order properties of products of algebraic systems*


### Feferman–Vaught Ordered-Sum EF Composition and Finite Linear-Order Thresholds

`PaperLib.ModelTheory.BackAndForth.EhrenfeuchtFraisseTheorem.OrderedSumThresholds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/EhrenfeuchtFraisseTheorem/OrderedSumThresholds.lean) · 19 public theorems · 15 definitions · 1,089 lines

This module develops lexicographic ordered sums `OrderedSum` in `Language.strictOrder`, Feferman–Vaught ordered-sum composition for `k`-round Ehrenfeucht–Fraïssé games and rank-`k` elementary equivalence (`orderedSum_efDuplicatorWins`, `orderedSum_rankKElemEquiv`), the exact `finOrderThreshold k = 2 ^ k - 1` classification of finite strict and non-strict linear orders (`fin_strictOrder_efDuplicatorWins_iff`, `fin_strictOrder_rankKElemEquiv_iff`, `fin_order_rankKElemEquiv_iff`), and first-order non-definability of even cardinality (`not_firstOrder_definable_evenCardinality`), all proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`OrderedSum`, `inl`, `inr`, `toDisjoint_inl`, `toDisjoint_inr`, `inl_injective`, `inr_injective`, `inl_ne_inr`, `inr_ne_inl`, `orderedSum_relMap_inl_inl`, `orderedSum_relMap_inl_inr`, `orderedSum_relMap_inr_inl`, `orderedSum_relMap_inr_inr`, `FinitePartialIso.orderedSum`, `orderedSum_efDuplicatorWins`, `orderedSum_rankKElemEquiv`, `finOrderThreshold`, `finOrderThreshold_def`, `finOrderThreshold_zero`, `finOrderThreshold_succ`, `fin_strictOrder_efDuplicatorWins_iff`, `fin_strictOrder_rankKElemEquiv_iff`, `fin_order_rankKElemEquiv_iff`, `not_firstOrder_definable_evenCardinality`

**Literature-linked results**

- *theorem, exact match* — Feferman–Vaught ordered-sum EF composition, exact 2^k - 1 classification of finite linear orders up to rank-k equivalence, and first-order non-definability of even cardinality. (6 declarations; Feferman & Vaught 1959; Rosenstein 1982; Thomas 1984; Libkin 2004)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Feferman & Vaught 1959](https://doi.org/10.4064/fm-47-1-57-103), *The first order properties of products of algebraic systems*; [Thomas 1984](https://doi.org/10.24033/msmf.309), *An application of the Ehrenfeucht-Fraisse game in formal language theory*


### Forth Families, Extension Families, and Potential Embeddings

`PaperLib.ModelTheory.BackAndForth.ExtensionFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/ExtensionFamily.lean) · 96 public theorems · 16 definitions · 1,063 lines

This module develops the algebraic and order-theoretic calculus of one-sided forth families, back families, two-sided back-and-forth extension families of finitely generated partial isomorphisms (`FirstOrder.Language.FGEquiv`), canonical maximal families, and potential embeddings between first-order structures across independent universes and arbitrary signatures (permitting empty carriers and nullary relation symbols). It establishes closure under inversion, nonempty unions, downward restriction, and compatible composition, proves the countably-generated Cantor embedding upgrade and forward/backward preservation of existential and universal formulas, and constructs explicit ordered witnesses separating mutual potential embeddability from potential isomorphism. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.FirstOrder.Language.IsForthFamily`, `PaperLib.FirstOrder.Language.IsBackFamily`, `PaperLib.FirstOrder.Language.IsExtensionFamily`: predicates characterizing nonempty sets of finitely generated partial equivalences closed under forth extensions, back extensions, or both.
- `PaperLib.FirstOrder.Language.maxForthFamily`, `PaperLib.FirstOrder.Language.maxExtensionFamily`: the canonical maximal forth family and maximal extension family obtained by taking the union of all witnessing families.
- `PaperLib.FirstOrder.Language.PotentialEmbedding`: potential embeddability via forth families.
- `PaperLib.FirstOrder.Language.FGEquiv.downClosure`, `PaperLib.FirstOrder.Language.FGEquiv.compFamily`: downward restriction closure and compatible relational composition of families of finitely generated partial equivalences.
- `PaperLib.FirstOrder.Language.hasTopElementOrderSentence`: the `∃∀`-sentence asserting a greatest element in `Language.order`.

**Main results**

- `PaperLib.FirstOrder.Language.potentialIso_iff_exists_isExtensionFamily`, `PaperLib.FirstOrder.Language.isBackFamily_iff_isForthFamily_image_symm`, `PaperLib.FirstOrder.Language.IsForthFamily.sUnion`, `PaperLib.FirstOrder.Language.IsExtensionFamily.sUnion`, `PaperLib.FirstOrder.Language.potentialEmbedding_iff_isForthFamily_maxForthFamily`: inversion duality, arbitrary nonempty union closure, maximal-family characterizations, and the bridge identifying `TauCeti.PotentialIso` with existence of an extension family.
- `PaperLib.FirstOrder.Language.IsForthFamily.downClosure`, `PaperLib.FirstOrder.Language.IsForthFamily.compFamily`, `PaperLib.FirstOrder.Language.IsExtensionFamily.compFamily`, `PaperLib.FirstOrder.Language.Embedding.potentialEmbedding`, `PaperLib.FirstOrder.Language.PotentialEmbedding.refl`, `PaperLib.FirstOrder.Language.PotentialEmbedding.trans`, `PaperLib.FirstOrder.Language.PotentialEmbedding.of_potentialIso`: closure under downward restriction and composition, preorder laws, and bridges from embeddings, extension pairs, and potential isomorphisms.
- `PaperLib.FirstOrder.Language.IsForthFamily.exists_le_embedding_of_cg`, `PaperLib.FirstOrder.Language.cg_potentialEmbedding_iff_nonempty_embedding`, `PaperLib.FirstOrder.Language.countable_potentialEmbedding_iff_nonempty_embedding`: countable-generation upgrade extending any member of a forth family to a global embedding.
- `PaperLib.FirstOrder.Language.PartialEquiv.realize_iff_of_isQF`, `PaperLib.FirstOrder.Language.IsForthFamily.realize_of_isExistential`, `PaperLib.FirstOrder.Language.IsForthFamily.realize_of_isUniversal`, `PaperLib.FirstOrder.Language.PotentialEmbedding.realize_sentence_of_isExistential`, `PaperLib.FirstOrder.Language.PotentialEmbedding.realize_sentence_of_isUniversal`: syntactic preservation of quantifier-free, existential, and universal formulas and sentences.
- `PaperLib.FirstOrder.Language.potentialEmbedding_rat_withTopRat`, `PaperLib.FirstOrder.Language.potentialEmbedding_withTopRat_rat`, `PaperLib.FirstOrder.Language.not_elementarilyEquivalent_rat_withTopRat`, `PaperLib.FirstOrder.Language.not_potentialIso_rat_withTopRat`, `PaperLib.FirstOrder.Language.not_potentialEmbedding_rat_int`: explicit ordered counterexamples and nontrivial witnesses over `Language.order` separating mutual potential embeddability from potential isomorphism.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Ultrahomogeneous Extension Characterizations and Fraïssé's Amalgamation Theorem

`PaperLib.ModelTheory.BackAndForth.Fraisse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/Fraisse.lean) · 31 public theorems · 20 definitions · 763 lines

This module develops the back-and-forth theory of ultrahomogeneous first-order structures and establishes Fraïssé's limit existence and amalgamation correspondence across arbitrary universes:

1. **Age Inclusion, Extension Pairs, and Universality**: minimal finitely generated partial isomorphisms from age inclusion (`FirstOrder.Language.nonempty_fgEquiv_of_age_subset`), the two-way characterization of `L.age N ⊆ L.age M` when `M` is ultrahomogeneous via extension pairs and nonempty `L.FGEquiv N M` (`FirstOrder.Language.IsUltrahomogeneous.isExtensionPair_and_nonempty_fgEquiv_iff_age_subset`), universality and partial-isomorphism extension for countably generated structures (`FirstOrder.Language.IsUltrahomogeneous.exists_le_embedding_of_cg_of_age_subset`, `FirstOrder.Language.IsUltrahomogeneous.nonempty_embedding_iff_age_subset_of_cg`), potential isomorphism of ultrahomogeneous structures of equal age in arbitrary cardinalities (`FirstOrder.Language.IsUltrahomogeneous.potentialIso_of_age_eq`), and isomorphism uniqueness for countably generated ultrahomogeneous structures of equal age (`FirstOrder.Language.IsUltrahomogeneous.nonempty_equiv_iff_age_eq_of_cg`).
2. **Fraïssé's Amalgamation and Limit Existence Theorem**: explicit directed-chain construction of the countable Fraïssé limit (`FirstOrder.Language.fraisseLimit`) in any universe $w$ over a language with countably many function symbols, its countability, ultrahomogeneity, and age (`FirstOrder.Language.instCountableFraisseLimit`, `FirstOrder.Language.fraisseLimit_isUltrahomogeneous`, `FirstOrder.Language.fraisseLimit_age`, `FirstOrder.Language.isFraisseLimit_fraisseLimit`), the equivalence between `IsFraisse K` and existence of a countable Fraïssé limit (`FirstOrder.Language.isFraisse_iff_exists_isFraisseLimit`), countable universality of Fraïssé limits (`FirstOrder.Language.IsFraisseLimit.nonempty_embedding_iff_age_subset`), and internal Scott rank $1$ for relational Fraïssé limits (`FirstOrder.Language.IsFraisseLimit.internalScottRank_eq_one`).
3. **Nontrivial Fraïssé Witnesses and Independence of Amalgamation**: positive witness on $(\mathbb{Q}, \le)$ in `FirstOrder.Language.order` (`FirstOrder.Language.isUltrahomogeneous_rat_order`, `FirstOrder.Language.isFraisseLimit_rat_order`, `FirstOrder.Language.isFraisse_age_rat_order`), and negative witness on the three-vertex path graph $P_3$ (`FirstOrder.Language.pathThreeGraph`, `FirstOrder.Language.PathThreeVertex`) in `FirstOrder.Language.graph`, whose age satisfies nonemptiness, finite generation, essential countability, the hereditary property, and the joint embedding property, yet fails amalgamation (`FirstOrder.Language.not_amalgamation_age_pathThreeVertex`) and is therefore not a Fraïssé class (`FirstOrder.Language.not_isFraisse_age_pathThreeVertex`).

**Main declarations**

- `FirstOrder.Language.nonempty_fgEquiv_of_age_subset`
- `FirstOrder.Language.IsUltrahomogeneous.isExtensionPair_of_age_subset`
- `FirstOrder.Language.IsExtensionPair.age_subset_of_nonempty_fgEquiv`
- `FirstOrder.Language.IsUltrahomogeneous.isExtensionPair_and_nonempty_fgEquiv_iff_age_subset`
- `FirstOrder.Language.IsUltrahomogeneous.exists_le_embedding_of_cg_of_age_subset`
- `FirstOrder.Language.IsUltrahomogeneous.nonempty_embedding_iff_age_subset_of_cg`
- `FirstOrder.Language.IsUltrahomogeneous.potentialIso_of_age_eq`
- `FirstOrder.Language.IsUltrahomogeneous.infEquivAt_of_age_eq`
- `FirstOrder.Language.IsUltrahomogeneous.infEquivW_of_age_eq`
- `FirstOrder.Language.IsUltrahomogeneous.elementarilyEquivalent_of_age_eq`
- `FirstOrder.Language.IsUltrahomogeneous.nonempty_equiv_iff_age_eq_of_cg`
- `FirstOrder.Language.fraisseLimit`
- `FirstOrder.Language.instCountableFraisseLimit`
- `FirstOrder.Language.fraisseLimit_isUltrahomogeneous`
- `FirstOrder.Language.fraisseLimit_age`
- `FirstOrder.Language.isFraisseLimit_fraisseLimit`
- `FirstOrder.Language.IsFraisse.exists_isFraisseLimit`
- `FirstOrder.Language.isFraisse_iff_exists_isFraisseLimit`
- `FirstOrder.Language.IsFraisseLimit.nonempty_embedding_iff_age_subset`
- `FirstOrder.Language.IsFraisseLimit.internalScottRank_eq_one`
- `FirstOrder.Language.isUltrahomogeneous_rat_order`
- `FirstOrder.Language.isFraisseLimit_rat_order`
- `FirstOrder.Language.isFraisse_age_rat_order`
- `FirstOrder.Language.pathThreeGraph`
- `FirstOrder.Language.PathThreeVertex`
- `FirstOrder.Language.not_amalgamation_age_pathThreeVertex`
- `FirstOrder.Language.not_isFraisse_age_pathThreeVertex`

**Literature-linked results**

- *theorem, exact match* — Back-and-forth universality and uniqueness of countably generated ultrahomogeneous structures, and Fraïssé's correspondence between amalgamation classes (HP, JEP, AP) and countable ultrahomogeneous limits. (14 declarations; Fraïssé 1954; Hodges 1993; Hodges 1997; Tent & Ziegler 2012)
- *theorem, close match* — Rational linear order as the Fraïssé limit of finite linear orders and failure of amalgamation on the age of the three-vertex path graph. (5 declarations; Fraïssé 1954; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Fraïssé 1954](https://doi.org/10.24033/asens.1027), *Sur l'extension aux relations de quelques propriétés des ordres*


### Proper Factorisation on Structures and the Ehrenfeucht–Fraïssé Game Comonad

`PaperLib.ModelTheory.BackAndForth.GameComonad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/GameComonad.lean) · 63 public theorems · 14 definitions · 1,162 lines

This module establishes the surjective–strong-injective proper factorisation system on the category `FirstOrder.Language.Struc` of first-order `L`-structures, constructs the Ehrenfeucht–Fraïssé game comonad `FirstOrder.Language.efComonad` (`E_k`) on relational signatures with constants in Kleisli and endofunctor form, and lifts the proper factorisation system to `(efComonad L k).Coalgebra`.

**Main declarations**

- `FirstOrder.Language.isProperFactorizationSystem_struc`: `(surjectiveHom L, strongInjectiveHom L)` is a proper factorisation system on `Struc.{w} L`.
- `FirstOrder.Language.EFWord`, `FirstOrder.Language.EFCarr`, `FirstOrder.Language.efCounitFun`, `FirstOrder.Language.efStructure`, `FirstOrder.Language.efObj`, `FirstOrder.Language.efCounit`, `FirstOrder.Language.efWordTake`, `FirstOrder.Language.efCoextList`, `FirstOrder.Language.efCoextFun`, `FirstOrder.Language.efCoext`, `FirstOrder.Language.efKleisliComonad`, `FirstOrder.Language.efComonad`: the `k`-round Ehrenfeucht–Fraïssé comonad `E_k` on `Struc.{max u w} L`.
- `FirstOrder.Language.efComonad_preserves_strongInjective`, `FirstOrder.Language.isProperFactorizationSystem_efCoalgebra`: preservation of strong injective homomorphisms by `efComonad L k` and the lifted proper factorisation system on `(efComonad L k).Coalgebra`.
- `FirstOrder.Language.EFCoalgebra.IsNonConst`, `FirstOrder.Language.EFCoalgebra.Le`, `FirstOrder.Language.EFCoalgebra.le_refl`, `FirstOrder.Language.EFCoalgebra.le_trans`, `FirstOrder.Language.EFCoalgebra.le_antisymm`, `FirstOrder.Language.EFCoalgebra.le_total_of_le`, `FirstOrder.Language.EFCoalgebra.mem_iff_le`, `FirstOrder.Language.EFCoalgebra.hom_le_of_le`, `FirstOrder.Language.EFCoalgebra.cofree_le_iff`: the coalgebra forest partial order on non-constant elements and its compatibility with coalgebra morphisms.
- `FirstOrder.Language.efComonad_bool_witness`: concrete non-vacuity witness on a two-element `Bool`-carried relational structure for `k = 2`.

**Literature-linked results**

- *theorem, exact match* — Surjective–strong-injective proper factorisation on Struc L, preservation of strong injective morphisms by E_k, lifted proper factorisation on E_k-coalgebras, and forest-order Gaifman locality properties. (9 declarations; Abramsky & Shah 2021; Abramsky, Jakl & Paine 2022)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Abramsky & Shah 2021](https://doi.org/10.1093/logcom/exab048), *Relating structure and power: Comonadic semantics for computational resources*; [Abramsky, Jakl & Paine 2022](https://doi.org/10.1007/978-3-031-10736-8_2), *Discrete Density Comonads and Graph Parameters*


### Graph-Expanded Carriers, Isomorphism Bijection, and Atomic-Type Correspondence

`PaperLib.ModelTheory.BackAndForth.GraphExpanded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/GraphExpanded.lean) · 21 public theorems · 7 definitions · 302 lines

This module introduces the canonical carrier synonym `FirstOrder.Language.GraphExpanded` equipping any `L`-structure `M` with `TauCeti`'s relational `L.graphLanguage`-structure `FirstOrder.Language.graphExpansion L M`. It constructs the explicit bijection `FirstOrder.Language.equivGraphExpandedEquiv` between `L`-isomorphisms `M ≃[L] N` and `L.graphLanguage`-isomorphisms `L.GraphExpanded M ≃[L.graphLanguage] L.GraphExpanded N`, and characterizes `TauCeti.SameAtomicType` on graph expansions in terms of variable equations, flat function-graph equations, and base relations (`FirstOrder.Language.sameAtomicType_graphExpanded_iff`).

**Main declarations**

- `FirstOrder.Language.GraphExpanded`, `FirstOrder.Language.toGraphExpanded`, `FirstOrder.Language.ofGraphExpanded`, `FirstOrder.Language.instStructureGraphExpanded`, `FirstOrder.Language.indexCodingGraphExpanded`
- `FirstOrder.Language.Equiv.toGraphExpanded`, `FirstOrder.Language.Equiv.ofGraphExpanded`, `FirstOrder.Language.equivGraphExpandedEquiv`, `FirstOrder.Language.nonempty_equiv_graphExpanded_iff`
- `FirstOrder.Language.sameAtomicType_graphExpanded_iff`

**Literature-linked results**

- *theorem, close match* — Isomorphism invariance under relational graph expansion and characterization of atomic types in the graph language via flat function-graph equations and base relations. (4 declarations; Hodges 1993; Hodges 1997)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*


### The Modal Game Comonad `M_k`

`PaperLib.ModelTheory.BackAndForth.ModalComonad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/ModalComonad.lean) · 84 public theorems · 26 definitions · 1,445 lines

This module defines the pointed modal signature `FirstOrder.Language.modalLanguage` (a single root constant symbol, unary proposition symbols indexed by `P`, and a single binary accessibility relation), constructs the `k`-step modal game comonad `FirstOrder.Language.modalComonad` (`M_k`) on `Struc.{w} (modalLanguage P)` in Kleisli and endofunctor form, proves that `modalComonad` preserves strong injective homomorphisms and lifts the surjective–strong-injective proper factorisation system to `(modalComonad P k).Coalgebra`, establishes the rooted tree partial order `FirstOrder.Language.ModalCoalgebra.Le` on modal coalgebras, and exhibits a concrete two-state Kripke frame witness.

**Main declarations**

- `FirstOrder.Language.modalLanguage`, `FirstOrder.Language.modalLanguage.rootConst`, `FirstOrder.Language.modalLanguage.edgeRel`, `FirstOrder.Language.modalLanguage.propRel`, `FirstOrder.Language.modalLanguage.instIsRelationalWithConstants`, `FirstOrder.Language.modalLanguage.instFiniteRelations`: the pointed modal signature over a type `P` of atomic propositions.
- `FirstOrder.Language.modalRoot`, `FirstOrder.Language.modalEdge`, `FirstOrder.Language.modalProp`: semantic accessors for the root constant, accessibility edge, and atomic propositions in a `(modalLanguage P)`-structure.
- `FirstOrder.Language.ModalPath`, `FirstOrder.Language.ModalCarr`, `FirstOrder.Language.modalCounitFun`, `FirstOrder.Language.modalStructure`, `FirstOrder.Language.modalObj`, `FirstOrder.Language.modalCounit`, `FirstOrder.Language.modalCoextFun`, `FirstOrder.Language.modalCoext`, `FirstOrder.Language.modalKleisliComonad`, `FirstOrder.Language.modalComonad`: the `k`-step modal game comonad `M_k` on `Struc.{w} (modalLanguage P)`.
- `FirstOrder.Language.modalComonad_preserves_strongInjective`, `FirstOrder.Language.isProperFactorizationSystem_modalCoalgebra`: preservation of strong injective homomorphisms and the lifted proper factorisation system on `(modalComonad P k).Coalgebra`.
- `FirstOrder.Language.ModalCoalgebra.toList`, `FirstOrder.Language.ModalCoalgebra.IsNonRoot`, `FirstOrder.Language.ModalCoalgebra.Le`, `FirstOrder.Language.ModalCoalgebra.le_refl`, `FirstOrder.Language.ModalCoalgebra.le_trans`, `FirstOrder.Language.ModalCoalgebra.le_antisymm`, `FirstOrder.Language.ModalCoalgebra.mem_iff_le`, `FirstOrder.Language.ModalCoalgebra.root_le`, `FirstOrder.Language.ModalCoalgebra.le_total_of_le`, `FirstOrder.Language.ModalCoalgebra.le_of_edge`: the rooted tree partial order on modal coalgebras.
- `FirstOrder.Language.modalComonad_kripke_witness`: concrete non-vacuity witness on a two-state Kripke frame.

**Literature-linked results**

- *theorem, exact match* — Preservation of strong injective morphisms by M_k, lifted proper factorisation on modal coalgebras, and rooted tree partial-order laws. (9 declarations; Abramsky & Shah 2021; Abramsky, Jakl & Paine 2022)

**Sources**: [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Abramsky & Shah 2021](https://doi.org/10.1093/logcom/exab048), *Relating structure and power: Comonadic semantics for computational resources*; [Abramsky, Jakl & Paine 2022](https://doi.org/10.1007/978-3-031-10736-8_2), *Discrete Density Comonads and Graph Parameters*


### Finite Partial Isomorphisms, Back-and-Forth Sequences, and Exact Karp Equivalence

`PaperLib.ModelTheory.BackAndForth.PartialIsomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/PartialIsomorphism.lean) · 55 public theorems · 19 definitions · 1,451 lines

This module develops finite partial `L`-isomorphisms (`FirstOrder.Language.FinitePartialIso`), ordinal-indexed back-and-forth sequences (`FirstOrder.Language.IsBackAndForthSeq`, `FirstOrder.Language.IsFiniteBackAndForthSeq`), exact-rank Karp equivalence for `L_{∞ω}` formulas and sentences across arbitrary signatures and independent universes, bridges to `TauCeti.BFEquiv`, and concrete ordinal-level sharpness witnesses, under standard Lean axioms.

**Main declarations**

- `FirstOrder.Language.BoundedFormulaInf.qrank_mapBound`
- `FirstOrder.Language.FinitePartialIso`, `FirstOrder.Language.PartialEquiv.finiteRestrict`
- `FirstOrder.Language.IsBackAndForthSeq`, `FirstOrder.Language.IsFiniteBackAndForthSeq`, `FirstOrder.Language.IsBackAndForthSeq.toFiniteBackAndForthSeq`
- `FirstOrder.Language.IsBackAndForthSeq.realize_iff_of_qrank_le`, `FirstOrder.Language.IsFiniteBackAndForthSeq.realize_iff_of_qrank_le`, `FirstOrder.Language.exists_isFiniteBackAndForthSeq_of_infEquiv_qrank_le`, `FirstOrder.Language.exists_isFiniteBackAndForthSeq_of_infEquiv_qrank_lt`
- `FirstOrder.Language.IsFiniteBackAndForthSeq.bfEquiv_graphExpansion`, `FirstOrder.Language.IsFiniteBackAndForthSeq.bfEquiv`, `FirstOrder.Language.exists_isFiniteBackAndForthSeq_of_bfEquiv`
- Sharpness witnesses: `Empty` vs `Unit` (`0` vs `1`) and `Fin 1` vs `Fin 2` (`1` vs `2`).

**Literature-linked results**

- *theorem, exact match* — Karp's exact-rank theorem characterizing L_{infty,omega} equivalence up to ordinal quantifier rank by ordinal-indexed back-and-forth sequences of finite partial isomorphisms. (6 declarations; Karp 1964; Keisler 1971; Hodges 1993)

**Sources**: [Karp 1964](https://doi.org/10.1016/s0049-237x(08)x7021-1), *Languages with Expressions of Infinite Length*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### The Pebbling Game Comonad `P_k`

`PaperLib.ModelTheory.BackAndForth.PebblingComonad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/PebblingComonad.lean) · 63 public theorems · 15 definitions · 1,269 lines

This module constructs the `k`-pebble game comonad `FirstOrder.Language.pebblingComonad` (`P_k`) on the category `Struc.{max u w} L` of first-order structures over any relational language with constants `L : Language.{u, v}`, establishes its Kleisli and endofunctor presentations, proves that `P_k` preserves strong injective homomorphisms and lifts the surjective–strong-injective proper factorisation system to `(pebblingComonad L k).Coalgebra`, develops the coalgebra forest partial order `FirstOrder.Language.PebblingCoalgebra.Le` on non-constant elements, and exhibits a concrete non-vacuity witness on a two-element `Bool`-carried structure with `k = 2` pebbles.

**Main declarations**

- `FirstOrder.Language.PebbleWord`, `FirstOrder.Language.PebbleCarr`, `FirstOrder.Language.pebbleCounitFun`, `FirstOrder.Language.pebbleStructure`, `FirstOrder.Language.pebbleObj`, `FirstOrder.Language.pebbleCounit`: carrier, counit map, relational structure with pebble-overwrite constraints, and bundled object `P_k(A)`.
- `FirstOrder.Language.pebbleWordTake`, `FirstOrder.Language.pebbleCoextList`, `FirstOrder.Language.pebbleCoextWord`, `FirstOrder.Language.pebbleCoextFun`, `FirstOrder.Language.pebbleCoext`, `FirstOrder.Language.pebblingKleisliComonad`, `FirstOrder.Language.pebblingComonad`: coextension operator, Kleisli triple, and endofunctor-form comonad `P_k`.
- `FirstOrder.Language.pebblingComonad_preserves_strongInjective`, `FirstOrder.Language.isProperFactorizationSystem_pebblingCoalgebra`: preservation of strong injective homomorphisms and the lifted proper factorisation system on `(pebblingComonad L k).Coalgebra`.
- `FirstOrder.Language.PebblingCoalgebra.IsNonConst`, `FirstOrder.Language.PebblingCoalgebra.Le`, `FirstOrder.Language.PebblingCoalgebra.le_refl`, `FirstOrder.Language.PebblingCoalgebra.le_trans`, `FirstOrder.Language.PebblingCoalgebra.le_antisymm`, `FirstOrder.Language.PebblingCoalgebra.le_total_of_le`, `FirstOrder.Language.PebblingCoalgebra.mem_map_snd_iff_le`, `FirstOrder.Language.PebblingCoalgebra.hom_le_of_le`, `FirstOrder.Language.PebblingCoalgebra.cofree_le_iff`: the coalgebra prefix order on non-constant elements and its compatibility with coalgebra morphisms.
- `FirstOrder.Language.pebblingComonad_bool_witness`: concrete non-vacuity witness on a two-element `Bool`-carried relational structure with `k = 2` pebbles.

**Literature-linked results**

- *theorem, exact match* — Preservation of strong injective morphisms by P_k, lifted proper factorisation on P_k-coalgebras, and tree-width-style forest comparability along active relations. (9 declarations; Abramsky, Dawar & Wang 2017; Abramsky, Jakl & Paine 2022)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Abramsky, Dawar & Wang 2017](https://doi.org/10.1109/lics.2017.8005129), *The pebbling comonad in Finite Model Theory*; [Abramsky & Shah 2021](https://doi.org/10.1093/logcom/exab048), *Relating structure and power: Comonadic semantics for computational resources*; [Abramsky, Jakl & Paine 2022](https://doi.org/10.1007/978-3-031-10736-8_2), *Discrete Density Comonads and Graph Parameters*


### Positive Existential Fragments and One-Sided Simulation Games

`PaperLib.ModelTheory.BackAndForth.PosExistential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/PosExistential.lean) · 49 public theorems · 20 definitions · 829 lines

This module develops atomic preservation and finite-rank one-sided Ehrenfeucht–Fraïssé simulation games across arbitrary universes over first-order languages without positive-arity function symbols (relational signatures with arbitrary constant symbols):

1. **Variable-or-constant terms and atomic relations**: `varOrConstTerm`, `evalVarOrConst`, `exists_eq_varOrConstTerm`, `AtomicPreserves`, and `AtomicEquiv`, together with order and equivalence laws.
2. **Positive existential fragments and one-sided simulation games**: `BoundedFormula.IsEqFreePositiveExistential`, `PosExistentialLe`, `PosExistentialEquiv`, `EqFreePosExistentialLe`, `EqFreePosExistentialEquiv`, and `OneSidedEFSim`, with soundness for arbitrary structures and finite-signature completeness for arbitrary (finite or infinite) structures via finite Hintikka-style positive existential characteristic conjunctions.
3. **Concrete non-vacuity and separation witnesses**: two `Bool`-carried structures over the two-constant language `twoConstLanguage` separating `EqFreePosExistentialEquiv` from `PosExistentialEquiv`.

**Public declarations** (extracted from source; the module docstring lists none)

`varOrConstTerm`, `varOrConstTerm_inl`, `varOrConstTerm_inr`, `evalVarOrConst`, `evalVarOrConst_inl`, `evalVarOrConst_inr`, `realize_varOrConstTerm`, `exists_eq_varOrConstTerm`, `AtomicPreserves`, `AtomicEquiv`, `atomicPreserves_iff`, `AtomicPreserves.refl`, `AtomicPreserves.trans`, `AtomicPreserves.of_true`, `atomicEquiv_iff`, `AtomicEquiv.refl`, `AtomicEquiv.symm`, `AtomicEquiv.trans`, `AtomicEquiv.atomicPreserves`, `atomicEquiv_iff_atomicPreserves`, `BoundedFormula.IsEqFreePositiveExistential`, `isEqFreePositiveExistential_bot`, `isEqFreePositiveExistential_top`, `IsEqFreePositiveExistential.isPositiveExistential`, `IsEqFreePositiveExistential.iInf`, `IsEqFreePositiveExistential.iSup`, `PosExistentialLe`, `PosExistentialEquiv`, `EqFreePosExistentialLe`, `EqFreePosExistentialEquiv`, `OneSidedEFSim`, `posExistentialLe_iff`, `PosExistentialLe.refl`, `PosExistentialLe.trans`, `PosExistentialLe.mono`, `posExistentialEquiv_iff`, `eqFreePosExistentialLe_iff`, `EqFreePosExistentialLe.refl`, `EqFreePosExistentialLe.trans`, `EqFreePosExistentialLe.mono` …

**Literature-linked results**

- *theorem, exact match* — Soundness and finite-signature completeness of one-sided k-round simulation games for rank-k positive existential and equality-free positive existential preservation, with two-constant separation. (8 declarations; Hodges 1993; Abramsky & Shah 2021; Atserias, Dawar & Kolaitis 2006)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Abramsky & Shah 2021](https://doi.org/10.1093/logcom/exab048), *Relating structure and power: Comonadic semantics for computational resources*; [Atserias, Dawar & Kolaitis 2006](https://doi.org/10.1145/1131342.1131344), *On preservation under homomorphisms and unions of conjunctive queries*


### Finitary Quantifier Rank and Bounded-Rank Tuple Equivalence

`PaperLib.ModelTheory.BackAndForth.QuantifierRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/QuantifierRank.lean) · 47 public theorems · 3 definitions · 529 lines

This module develops finitary first-order quantifier rank (`FirstOrder.Language.BoundedFormula.quantifierRank`), bound-variable relabelling (`FirstOrder.Language.BoundedFormula.mapBound`), and bounded-rank tuple equivalence (`FirstOrder.Language.BoundedRankEquiv`) across arbitrary universes and signatures, together with syntactic preservation identities, zero-rank quantifier-free equivalence, the ordinal embedding identity into `L_{∞ω}`, relational bridges to `TauCeti.BFEquiv` and `TauCeti.SameAtomicType`, and `[Nontrivial]` separation witnesses.

**Main declarations**

- `FirstOrder.Language.BoundedFormula.quantifierRank`: recursive finitary quantifier rank of a bounded formula, together with `@[simp, grind =]` syntactic laws, `FirstOrder.Language.BoundedFormula.mapBound`, `FirstOrder.Language.BoundedFormula.quantifierRank_mapBound`, `IsQF` zero-rank equivalence (`FirstOrder.Language.BoundedFormula.quantifierRank_eq_zero_iff_isQF`), and the exact ordinal embedding identity (`FirstOrder.Language.BoundedFormula.qrank_toInf_eq_natCast`).
- `FirstOrder.Language.BoundedRankEquiv`: agreement of `n`-tuples on finitary formulas of quantifier rank at most `k`, with equivalence/monotonicity/reindexing/isomorphism laws, elementary-equivalence characterization on empty tuples (`FirstOrder.Language.forall_boundedRankEquiv_elim0_iff_elementarilyEquivalent`), relational bridges (`TauCeti.BFEquiv.boundedRankEquiv`, `FirstOrder.Language.boundedRankEquiv_zero_iff_sameAtomicType`), and `[Nontrivial]` witnesses (`FirstOrder.Language.exists_nontrivial_boundedRankEquiv_witnesses`).

**Literature-linked results**

- *theorem, exact match* — Zero-rank characterization of quantifier-free formulas, compatibility with L_{infty,omega} ordinal quantifier rank, and characterization of elementary equivalence via bounded-rank equivalence at all finite depths. (6 declarations; Hodges 1993; Ebbinghaus & Flum 1995; Libkin 2004)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*


### Unnested Ehrenfeucht–Fraïssé Equivalence and General Karp Relationalization

`PaperLib.ModelTheory.BackAndForth.RelationalBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/RelationalBridge.lean) · 39 public theorems · 8 definitions · 877 lines

This module completes the relationalization bridge between arbitrary first-order languages (with function symbols and constants of any arity and cardinality) and `TauCeti`'s relational graph language (`FirstOrder.Language.graphLanguage`):

1. **Elementary Equivalence and Unnested Ehrenfeucht–Fraïssé Theorem**: invariance of first-order elementary equivalence under graph expansion (`FirstOrder.Language.elementarilyEquivalent_graphExpanded_iff`), finiteness of `L.graphLanguage.Relations` for finite signatures (`FirstOrder.Language.instFiniteRelationsGraphLanguage`), unnested rank-`k` tuple equivalence (`FirstOrder.Language.UnnestedBoundedRankEquiv`), the three-way unnested Ehrenfeucht–Fraïssé theorem (`FirstOrder.Language.unnested_ehrenfeucht_fraisse_tfae`), and the level-`ω` characterization of elementary equivalence over finite functional signatures (`FirstOrder.Language.elementarilyEquivalent_iff_bfEquiv_graphExpanded_omega0`).
2. **Necessity of Unnestedness at Fixed Finite Rank**: the finite unary-successor counterexample on `SuccModFour` (`ℤ/4ℤ`) versus `SuccModTwoPair` (`(ℤ/2ℤ) × Fin 2`), whose base `1`-tuples agree on all unnested rank-`0` formulas (`FirstOrder.Language.unnestedBoundedRankEquiv_zero_succModFour_succModTwoPair`) yet are separated by the nested rank-`0` equation `succ(succ(x₀)) = x₀` (`FirstOrder.Language.not_boundedRankEquiv_zero_succModFour_succModTwoPair`).
3. **Relationalization of Potential Isomorphism and General Karp Equivalence**: invariance of `TauCeti.PotentialIso` under graph expansion (`FirstOrder.Language.potentialIso_iff_graphExpanded`), carrier-polymorphic infinitary graph translation (`FirstOrder.Language.BoundedFormulaInf.toGraphFormulaInf`, `FirstOrder.Language.infEquivAt_iff_graphExpanded`), and Karp's theorem together with elementary equivalence, countable `L_{ω₁ω}` rigidity, and finite-structure potential-isomorphism rigidity for arbitrary languages with function symbols (`FirstOrder.Language.potentialIso_iff_infEquivAt`, `FirstOrder.Language.potentialIso_iff_infEquivW`, `TauCeti.PotentialIso.elementarilyEquivalent`, `FirstOrder.Language.countable_infEquivAt_nat_iff_nonempty_equiv`, `TauCeti.PotentialIso.finite_of_finite`, `FirstOrder.Language.finite_potentialIso_iff_nonempty_equiv`).

**Main declarations**

- `FirstOrder.Language.elementarilyEquivalent_graphExpanded_iff`, `FirstOrder.Language.instFiniteRelationsGraphLanguage`, `FirstOrder.Language.UnnestedBoundedRankEquiv`, `FirstOrder.Language.unnested_ehrenfeucht_fraisse_tfae`, `FirstOrder.Language.bfEquiv_graphExpanded_natCast_iff_unnestedBoundedRankEquiv`, `FirstOrder.Language.nonempty_efStrategy_graphExpanded_iff_unnestedBoundedRankEquiv`, `FirstOrder.Language.elementarilyEquivalent_iff_bfEquiv_graphExpanded_omega0`, `FirstOrder.Language.elementarilyEquivalent_iff_nonempty_efStrategy_graphExpanded_family`
- `FirstOrder.Language.SuccModTwoPair`, `FirstOrder.Language.bfEquiv_zero_graphExpanded_succModFour_succModTwoPair`, `FirstOrder.Language.unnestedBoundedRankEquiv_zero_succModFour_succModTwoPair`, `FirstOrder.Language.not_boundedRankEquiv_zero_succModFour_succModTwoPair`, `FirstOrder.Language.not_unnestedBoundedRankEquiv_one_succModFour_succModTwoPair`
- `FirstOrder.Language.potentialIso_iff_graphExpanded`, `FirstOrder.Language.BoundedFormulaInf.toGraphFormulaInf`, `FirstOrder.Language.infEquivAt_iff_graphExpanded`, `FirstOrder.Language.infEquivW_iff_graphExpanded`, `FirstOrder.Language.potentialIso_iff_infEquivAt`, `FirstOrder.Language.potentialIso_iff_infEquivW`, `TauCeti.PotentialIso.elementarilyEquivalent`, `FirstOrder.Language.countable_infEquivAt_nat_iff_nonempty_equiv`, `TauCeti.PotentialIso.finite_of_finite`, `FirstOrder.Language.finite_potentialIso_iff_nonempty_equiv`

**Literature-linked results**

- *theorem, exact match* — Hodges's unnested Ehrenfeucht–Fraïssé theorem over finite functional signatures via relational graph expansions, and sharpness of unnestedness at fixed finite quantifier rank. (6 declarations; Hodges 1993; Hodges 1997; Ehrenfeucht 1961)
- *theorem, exact match* — Karp's theorem for arbitrary functional signatures equating potential isomorphism with L_{infty,omega} equivalence, and isomorphism of countable L_{infty,omega}-equivalent structures. (6 declarations; Karp 1964; Keisler 1971; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Karp 1964](https://doi.org/10.1016/s0049-237x(08)x7021-1), *Languages with Expressions of Infinite Length*; [Ehrenfeucht 1961](https://doi.org/10.4064/fm-49-2-129-141), *An application of games to the completeness problem for formalized theories*


### Categories of First-Order Structures, Factorisation Data, and Equality Expansion

`PaperLib.ModelTheory.BackAndForth.RelationalCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/RelationalCategory.lean) · 53 public theorems · 26 definitions · 862 lines

This module develops the categorical infrastructure for first-order `L`-structures and relational languages with constants:

1. `FirstOrder.Language.IsRelationalWithConstants`: languages whose function symbols of positive arity are empty (allowing arbitrary constant symbols `L.Constants = L.Functions 0` and relation symbols of arbitrary arity).
2. `FirstOrder.Language.Struc`: the concrete category of `L`-structures in universe `w` with `L`-homomorphisms (`FirstOrder.Language.Struc.Hom`) as morphisms, together with its isomorphism equivalence to `L.Equiv`.
3. `FirstOrder.Language.IsStrongRelHom`, `FirstOrder.Language.IsStrongInjective`, `FirstOrder.Language.surjectiveHom`, and `FirstOrder.Language.strongInjectiveHom`: strong homomorphisms, their correspondence with `L.Embedding`, stability under isomorphisms and composition, epi/mono properties, image factorisation (`imageStruc`, `imageFactorE`, `imageFactorM`), and unique diagonal lifting (`existsUnique_lift_surjective_strongInjective`).
4. `FirstOrder.Language.withEqRel`: the universe-preserving expansion adjoining a binary equality relation symbol (`withEqRel.eqRel`), its canonical interpretation `withEqRelStructure`, the discrete translation functor `Struc.withEqRelFunctor`, the reduct functor `Struc.reductWithEqRel`, the characterization of strong homomorphisms on the expansion as strong injective homomorphisms on the base language, and a concrete witness on `Bool`.

**Main declarations**

- `FirstOrder.Language.IsRelationalWithConstants`, `FirstOrder.Language.isEmpty_functions_of_ne_zero`
- `FirstOrder.Language.Struc`, `FirstOrder.Language.Struc.of`, `FirstOrder.Language.Struc.Hom`, `FirstOrder.Language.Struc.toHom`, `FirstOrder.Language.Struc.ofHom`, `FirstOrder.Language.Struc.instCategory`, `FirstOrder.Language.Struc.instConcreteCategory`, `FirstOrder.Language.Struc.isoEquiv`
- `FirstOrder.Language.IsStrongRelHom`, `FirstOrder.Language.IsStrongInjective`, `FirstOrder.Language.Embedding.toHom_isStrongInjective`, `FirstOrder.Language.IsStrongInjective.toEmbedding`
- `FirstOrder.Language.surjectiveHom`, `FirstOrder.Language.strongInjectiveHom`, `FirstOrder.Language.imageStructure`, `FirstOrder.Language.imageStruc`, `FirstOrder.Language.imageFactorE`, `FirstOrder.Language.imageFactorM`, `FirstOrder.Language.existsUnique_lift_surjective_strongInjective`
- `FirstOrder.Language.withEqRel`, `FirstOrder.Language.withEqRel.eqRel`, `FirstOrder.Language.withEqRel.ofRel`, `FirstOrder.Language.withEqRelStructure`, `FirstOrder.Language.Struc.withEqRel`, `FirstOrder.Language.Struc.withEqRelFunctor`, `FirstOrder.Language.Struc.reductWithEqRel`, `FirstOrder.Language.Struc.homWithEqRelEquiv`, `FirstOrder.Language.isStrongRelHom_withEqRel_iff`

**Literature-linked results**

- *theorem, close match* — Surjective–strong-injective image factorisation, unique diagonal lifting, and characterization of strong homomorphisms on equality-expanded structures as strong injective morphisms. (8 declarations; Borceux 1994; Abramsky, Jakl & Paine 2022; Abramsky & Shah 2021)

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Abramsky & Shah 2021](https://doi.org/10.1093/logcom/exab048), *Relating structure and power: Comonadic semantics for computational resources*; [Abramsky, Jakl & Paine 2022](https://doi.org/10.1007/978-3-031-10736-8_2), *Discrete Density Comonads and Graph Parameters*


### The Countable Universal Homogeneous Poset

`PaperLib.ModelTheory.BackAndForth.UniversalPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/UniversalPoset.lean) · 81 public theorems · 19 definitions · 1,219 lines

Strong amalgamation for partially ordered sets, the Fraïssé class of finite partial orders in `FirstOrder.Language.order`, and the order-theoretic and model-theoretic theory of the countable universal homogeneous poset (the countable random poset):

1. **Strong Amalgamation of Arbitrary Posets**: explicit amalgamation carrier `Order.PosetAmalgam` gluing `B` and `C` along order embeddings `f : A ↪o B` and `g : A ↪o C` across arbitrary universes, preserving finiteness and countability and satisfying `inl b = inr c ↔ ∃ a, f a = b ∧ g a = c`.
2. **Order-Language Bridge and the Fraïssé Class of Finite Posets**: bundled equivalences identifying `M ↪[Language.order] N` with `M ↪o N` and `M ≃[Language.order] N` with `M ≃o N`, and `FirstOrder.Language.isFraisse_finite_partialOrder` in every universe.
3. **Homogeneous Posets, Strict Order Cuts, and Universal Homogeneous Posets**: definitions of `Order.IsHomogeneousPoset`, `Order.IsStrictOrderCut`, `Order.HasFiniteCutExtension`, and `Order.IsUniversalHomogeneousPoset`, equivalence with `FirstOrder.Language.IsUltrahomogeneous`, and universe-polymorphic finite universality and finite partial-automorphism extension.
4. **Existence, Cut-Extension Characterization, Countable Universality, and Uniqueness**: canonical carrier `Order.UniversalHomogeneousPoset : Type` with internal Scott rank `1`, equivalences with `FirstOrder.Language.IsFraisseLimit` and countable `Order.HasFiniteCutExtension`, countable universality, isomorphism uniqueness across universes, self-duality, density, incomparability, and absence of minimal and maximal elements.
5. **Independence of Universality and Homogeneity**: separation witnesses on `ℚ` and `Order.UniversalHomogeneousPoset ⊕ ℚ`.

**Main declarations**

- `Order.PosetAmalgam`, `Order.PosetAmalgam.inl`, `Order.PosetAmalgam.inr`, `Order.exists_strong_amalgamation_poset`
- `FirstOrder.Language.order.embeddingEquivOrderEmbedding`, `FirstOrder.Language.order.equivEquivOrderIso`, `FirstOrder.Language.isFraisse_finite_partialOrder`
- `Order.IsHomogeneousPoset`, `Order.isHomogeneousPoset_iff_isUltrahomogeneous`, `Order.IsStrictOrderCut`, `Order.HasFiniteCutExtension`, `Order.IsUniversalHomogeneousPoset`
- `Order.UniversalHomogeneousPoset`, `Order.isUniversalHomogeneousPoset_universalHomogeneousPoset`, `Order.internalScottRank_universalHomogeneousPoset`
- `Order.isUniversalHomogeneousPoset_iff_hasFiniteCutExtension`, `Order.isUniversalHomogeneousPoset_iff_isFraisseLimit`, `Order.IsUniversalHomogeneousPoset.exists_orderEmbedding_extending`, `Order.IsUniversalHomogeneousPoset.nonempty_orderEmbedding_of_countable`, `Order.IsUniversalHomogeneousPoset.nonempty_orderIso`, `Order.IsUniversalHomogeneousPoset.exists_lt`, `Order.IsUniversalHomogeneousPoset.exists_gt`
- `Order.isHomogeneousPoset_rat`, `Order.not_isUniversalHomogeneousPoset_rat`, `Order.not_isHomogeneousPoset_universalHomogeneousPoset_sum_rat`

**Literature-linked results**

- *theorem, exact match* — Strong amalgamation for posets, Fraïssé class of finite posets, existence and back-and-forth uniqueness of the countable universal homogeneous poset, finite cut-extension characterization, self-duality, and non-homogeneity of disjoint-sum extensions. (11 declarations; Schmerl 1979; Droste 1985; Fraïssé 1954; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Schmerl 1979](https://doi.org/10.1007/bf02488043), *Countable homogeneous partially ordered sets*; [Droste 1985](https://doi.org/10.1090/memo/0334), *Structure of partially ordered sets with transitive automorphism groups*; [Fraïssé 1954](https://doi.org/10.24033/asens.1027), *Sur l'extension aux relations de quelques propriétés des ordres*


### Unnested First-Order Formulas and Hodges's Unnesting Theorem

`PaperLib.ModelTheory.BackAndForth.UnnestedFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/BackAndForth/UnnestedFormula.lean) · 73 public theorems · 20 definitions · 1,032 lines

This module develops unnested atomic and unnested first-order bounded formulas over arbitrary signatures, establishes the rank-preserving syntactic correspondence with `TauCeti`'s relational graph language (`FirstOrder.Language.graphLanguage`), and proves Hodges's constructive unnesting theorem:

1. **Unnested Atomic and First-Order Formulas**: the inductive predicates `FirstOrder.Language.BoundedFormula.IsUnnestedAtomic` and `FirstOrder.Language.BoundedFormula.IsUnnested`, together with Boolean, quantifier, relabelling, and relational-language closure laws, plus `[Nontrivial]` positive and negative witnesses over the finite unary-successor language `FirstOrder.Language.succLanguage`.
2. **Rank-Preserving Graph Translation and Hodges's Unnesting Theorem**: the two-way rank-preserving syntactic correspondence (`FirstOrder.Language.BoundedFormula.fromGraphFormula`, `FirstOrder.Language.BoundedFormula.toGraphFormula`, `FirstOrder.Language.BoundedFormula.unnestedFormulaEquiv`), Hodges's constructive unnesting operator (`FirstOrder.Language.BoundedFormula.unnest`).

**Main declarations**

- `FirstOrder.Language.BoundedFormula.IsUnnestedAtomic`, `FirstOrder.Language.BoundedFormula.IsUnnested`
- `FirstOrder.Language.BoundedFormula.fromGraphFormula`, `FirstOrder.Language.BoundedFormula.toGraphFormula`, `FirstOrder.Language.BoundedFormula.unnestedFormulaEquiv`, `FirstOrder.Language.BoundedFormula.unnest`
- `FirstOrder.Language.succLanguage`, `FirstOrder.Language.SuccModFour`, `FirstOrder.Language.succFixedFormula`, `FirstOrder.Language.succTwiceEqFormula`

**Literature-linked results**

- *theorem, exact match* — Rank-preserving equivalence between unnested L-formulas and L.graphLanguage formulas, and Hodges's theorem that every first-order formula is logically equivalent to an unnested formula. (8 declarations; Hodges 1993; Hodges 1997)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*


