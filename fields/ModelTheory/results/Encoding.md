# Encoding

Area `PaperLib.ModelTheory.Encoding` of DeepMind's PaperLib: 15 modules, 929 public theorems, 261 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BorelCompleteness/Defs` | 84 | Polish Coding Spaces of Countable Structures and Borel Completeness |
| `BorelCompleteness/GraphCompleteness` | 25 | Borel Completeness of Countable Simple Graphs (Friedman–Stanley) |
| `BorelCompleteness/NiceGraphCompleteness` | 34 | Borel Completeness of Countable Mekler-Nice and Nice Graphs |
| `ComputableLanguage` | 54 | Effective Gödel Numbering of Computable First-Order Languages |
| `IndexCodingFragmentInterop/FragmentIndexCoding` | 72 | Countable Fragments, Explicit Index Codings, and Barwise Downward Löwenheim–Skolem Reductions |
| `LogicAction/AckermanFreerPatel` | 26 | The Ackerman–Freer–Patel Characterization of Invariant Random Structures |
| `LogicAction/AlgebraicClosure` | 95 | Automorphism Algebraic Closure, Neumann Separation, and Orbit Completion |
| `LogicAction/CloneExtension` | 61 | Sequential Clone Extensions, Code Trajectories, and Limit Configurations |
| `LogicAction/OrbitPolish` | 40 | Polish Isomorphism Orbits of $R$-Ultrahomogeneous Structures and Orbit-Completion Bridges |
| `LogicAction/StructureSpace` | 121 | Polish Space of First-Order Structures and the Logic Action |
| `RelationalConfiguration/Cylinder` | 76 | Finite-Atom Cylinders, Carrier Equivalences, and Finitary Orbit Closures |
| `RelationalConfiguration/LopezEscobar` | 24 | Invariant Analytic Separation and the López–Escobar Definability Theorem |
| `RelationalConfiguration/ProjectiveClass` | 32 | Coded Projective Classes and the Vaught–Makkai Analytic Representation Theorem |
| `RelationalConfiguration/Scott` | 70 | Coded Scott Sentences, Borel Individual Orbits, Generic Ergodicity, and Smoothness |
| `ScottIsomorphismBarwiseFrag/ScottBarwiseMorley` | 115 | Scott Canonical Sentences, Barwise Fragments, and the Infinitary Morley Number |

### Polish Coding Spaces of Countable Structures and Borel Completeness

`PaperLib.ModelTheory.Encoding.BorelCompleteness.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/BorelCompleteness/Defs.lean) · 84 public theorems · 16 definitions · 1,009 lines

This module develops Polish and standard Borel coding spaces of first-order structures over arbitrary single-sorted signatures `L : FirstOrder.Language.{u, v}` (carrying function symbols, constants as `0`-ary function symbols, and relation symbols of all arities) together with the foundational theory of Friedman–Stanley Borel completeness for structure classes and equivalence relations.

**Main definitions**

- `PaperLib.FirstOrder.Language.StructureCode`, `PaperLib.FirstOrder.Language.StructureCode.toStructure`, `PaperLib.FirstOrder.Language.StructureCode.ofStructure`, `PaperLib.FirstOrder.Language.StructureCode.equivStructure`, `PaperLib.Equiv.encodeStructureCode`.
- `PaperLib.FirstOrder.Language.structureCodeIsoSetoid`, `PaperLib.FirstOrder.Language.classIsoSetoid`, `PaperLib.FirstOrder.Language.IsIsoInvariantSet`, `PaperLib.FirstOrder.Language.LEquiv.onStructureCode`, `PaperLib.FirstOrder.Language.StructureCode.toGraphLanguage`.
- `PaperLib.Setoid.IsBorelCompleteForStructures`, `PaperLib.FirstOrder.Language.IsBorelCompleteClass`, `PaperLib.Setoid.IsBorelComplete`.

**Main results**

- `PaperLib.FirstOrder.Language.structureCodeIsoSetoid_eq_orbitRel`, `PaperLib.FirstOrder.Language.borelReducible_structureCodeIsoSetoid_graphLanguage`, `PaperLib.FirstOrder.Language.polishSpace_subtype_of_isGδ`.
- `PaperLib.Setoid.isBorelCompleteForStructures_iff_univ`, `PaperLib.Setoid.isBorelCompleteForStructures_iff_relational`, `PaperLib.Setoid.IsBorelCompleteForStructures.borelReducible_classIsoSetoid`.
- `PaperLib.FirstOrder.Language.IsBorelCompleteClass.borelBireducible`, `PaperLib.FirstOrder.Language.IsBorelCompleteClass.of_borelReducible`, `PaperLib.FirstOrder.Language.isBorelComplete_classIsoSetoid_iff`.
- `PaperLib.Setoid.IsBorelCompleteForStructures.continuum_le_mk_quotient`, `PaperLib.Setoid.not_isBorelCompleteForStructures_bot_nat`, `PaperLib.Setoid.not_isBorelComplete_bot_nat`.

**Literature-linked results**

- *theorem, exact match* — Orbit-equivalence characterization of countable isomorphism, Borel reduction of functional signatures to relational graph languages, mutual Borel bireducibility of Borel-complete equivalence relations, and continuum quotient-cardinality lower bound. (8 declarations; Friedman & Stanley 1989; Gao 2008; Becker & Kechris 1996; Kechris 1995)

**Sources**: [Gao 2008](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*; [Becker & Kechris 1996](https://doi.org/10.1017/cbo9780511735264), *The Descriptive Set Theory of Polish Group Actions*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Friedman & Stanley 1989](https://doi.org/10.2307/2274750), *A Borel reducibility theory for classes of countable structures*


### Borel Completeness of Countable Simple Graphs (Friedman–Stanley)

`PaperLib.ModelTheory.Encoding.BorelCompleteness.GraphCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/BorelCompleteness/GraphCompleteness.lean) · 25 public theorems · 21 definitions · 904 lines

This module formalizes the Polish coding spaces of countable simple graphs on carrier `ℕ` and Friedman and Stanley's theorem that countable simple graph isomorphism is Borel complete.

**Main definitions**

- `PaperLib.FirstOrder.Language.countableGraphSet`, `PaperLib.SimpleGraph.countableGraphMatrixSet`, `PaperLib.SimpleGraph.CountableGraphSpace`, `PaperLib.SimpleGraph.CountableGraphSpace.toSimpleGraph`, `PaperLib.SimpleGraph.CountableGraphSpace.ofSimpleGraph`, `PaperLib.SimpleGraph.CountableGraphSpace.equivSimpleGraph`, `PaperLib.SimpleGraph.CountableGraphSpace.homeomorphCountableGraphSet`, `PaperLib.SimpleGraph.countableGraphIsoSetoid`.

**Main results**

- `PaperLib.FirstOrder.Language.isClosed_countableGraphSet`, `PaperLib.FirstOrder.Language.isGδ_countableGraphSet`, `PaperLib.FirstOrder.Language.isIsoInvariantSet_countableGraphSet`.
- `PaperLib.SimpleGraph.classIsoSetoid_homeomorphCountableGraphSet_iff`, `PaperLib.SimpleGraph.borelBireducible_countableGraphIsoSetoid_countableGraphSet`.
- `PaperLib.FirstOrder.Language.borelReducible_countableGraphIsoSetoid`, `PaperLib.FirstOrder.Language.isBorelCompleteClass_countableGraphSet`, `PaperLib.SimpleGraph.isBorelComplete_countableGraphIsoSetoid`, `PaperLib.SimpleGraph.isBorelCompleteForStructures_countableGraphIsoSetoid`.

**Literature-linked results**

- *theorem, exact match* — Friedman–Stanley's theorem proving Borel completeness of the isomorphism relation on countable simple graphs via continuous relational-structure gadget reductions. (6 declarations; Friedman & Stanley 1989; Gao 2008)

**Sources**: [Gao 2008](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*; [Becker & Kechris 1996](https://doi.org/10.1017/cbo9780511735264), *The Descriptive Set Theory of Polish Group Actions*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Friedman & Stanley 1989](https://doi.org/10.2307/2274750), *A Borel reducibility theory for classes of countable structures*


### Borel Completeness of Countable Mekler-Nice and Nice Graphs

`PaperLib.ModelTheory.Encoding.BorelCompleteness.NiceGraphCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/BorelCompleteness/NiceGraphCompleteness.lean) · 34 public theorems · 20 definitions · 932 lines

This module formalizes Mekler's refinement of Friedman–Stanley Borel completeness for countable Mekler-nice graphs and countable nice graphs (triangle-free, $4$-cycle-free, neighbor-separating).

**Main definitions**

- `PaperLib.SimpleGraph.IsNiceGraph`, `PaperLib.SimpleGraph.meklerNiceGraphSet`, `PaperLib.SimpleGraph.niceGraphSet`, `PaperLib.SimpleGraph.meklerNiceGraphIsoSetoid`, `PaperLib.SimpleGraph.niceGraphIsoSetoid`, `PaperLib.SimpleGraph.niceSubdivision`.
- `PaperLib.FirstOrder.Language.countableMeklerNiceGraphSet`, `PaperLib.FirstOrder.Language.countableNiceGraphSet`.

**Main results**

- `PaperLib.SimpleGraph.isNiceGraph_def`, `PaperLib.SimpleGraph.isNiceGraph_iff`, `PaperLib.SimpleGraph.no_four_cycle_iff_eq_of_common_adj`, `PaperLib.SimpleGraph.IsMeklerNice.isNiceGraph`, `PaperLib.SimpleGraph.Iso.isNiceGraph`, `PaperLib.SimpleGraph.Iso.isNiceGraph_iff`, `PaperLib.SimpleGraph.isMeklerNice_of_triangleFree_uniqueCommon_two_neighbors`.
- `PaperLib.SimpleGraph.isGδ_meklerNiceGraphSet`, `PaperLib.SimpleGraph.isGδ_niceGraphSet`, `PaperLib.SimpleGraph.instPolishSpaceMeklerNiceGraphSet`, `PaperLib.SimpleGraph.instPolishSpaceNiceGraphSet`.
- `PaperLib.SimpleGraph.continuous_niceSubdivision`, `PaperLib.SimpleGraph.isMeklerNice_niceSubdivision`, `PaperLib.SimpleGraph.isNiceGraph_niceSubdivision`, `PaperLib.SimpleGraph.niceSubdivision_iso_iff`, `PaperLib.SimpleGraph.borelBireducible_meklerNiceGraphIsoSetoid`, `PaperLib.SimpleGraph.borelBireducible_niceGraphIsoSetoid`, `PaperLib.SimpleGraph.isBorelComplete_meklerNiceGraphIsoSetoid`, `PaperLib.SimpleGraph.isBorelCompleteForStructures_meklerNiceGraphIsoSetoid`, `PaperLib.SimpleGraph.isBorelComplete_niceGraphIsoSetoid`, `PaperLib.SimpleGraph.isBorelCompleteForStructures_niceGraphIsoSetoid`.
- `PaperLib.FirstOrder.Language.isGδ_countableMeklerNiceGraphSet`, `PaperLib.FirstOrder.Language.isGδ_countableNiceGraphSet`, `PaperLib.FirstOrder.Language.isBorelCompleteClass_countableMeklerNiceGraphSet`, `PaperLib.FirstOrder.Language.isBorelCompleteClass_countableNiceGraphSet`.

**Literature-linked results**

- *theorem, close match* — G_delta Polishness of countable Mekler-nice and nice graphs and Borel completeness of their isomorphism relations via continuous 5-cycle subdivision from countable simple graphs. (11 declarations; Mekler 1981; Friedman & Stanley 1989; Hodges 1993; Gao 2008)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Gao 2008](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*; [Mekler 1981](https://doi.org/10.2307/2273227), *Stability of nilpotent groups of class 2 and prime exponent*; [Friedman & Stanley 1989](https://doi.org/10.2307/2274750), *A Borel reducibility theory for classes of countable structures*


### Effective Gödel Numbering of Computable First-Order Languages

`PaperLib.ModelTheory.Encoding.ComputableLanguage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/ComputableLanguage.lean) · 54 public theorems · 30 definitions · 1,481 lines

This module defines computable first-order languages (`PaperLib.FirstOrder.ComputableLanguage`) and constructs an injective, primitive recursive Gödel numbering of terms, bounded formulas, formulas, and sentences under standard Lean axioms, together with computable well-formedness predicates and primitive recursive code-level unary bound-variable substitution.

**Main definitions**

- `PaperLib.FirstOrder.ComputableLanguage`: typeclass equipping a `FirstOrder.Language.{0, 0}` with injective natural-number encodings of function and relation symbols whose arity-code ranges are computable predicates.
- `PaperLib.FirstOrder.Language.varCode`, `PaperLib.FirstOrder.Language.funcCode`, `PaperLib.FirstOrder.Language.falsumCode`, `PaperLib.FirstOrder.Language.equalCode`, `PaperLib.FirstOrder.Language.relCode`, `PaperLib.FirstOrder.Language.impCode`, `PaperLib.FirstOrder.Language.allCode`, `PaperLib.FirstOrder.Language.notCode`, `PaperLib.FirstOrder.Language.orCode`, `PaperLib.FirstOrder.Language.andCode`, `PaperLib.FirstOrder.Language.exCode`: primitive recursive Gödel code constructors.
- `PaperLib.FirstOrder.Language.encodeTerm`, `PaperLib.FirstOrder.Language.encodeBoundedFormula`, `PaperLib.FirstOrder.Language.encodeFormula`, `PaperLib.FirstOrder.Language.encodeSentence`: injective Gödel encodings of first-order syntax.
- `PaperLib.FirstOrder.Language.isTermCode`, `PaperLib.FirstOrder.Language.isBoundedFormulaCode`, `PaperLib.FirstOrder.Language.isSentenceCode`: well-formedness predicates on Gödel codes.
- `PaperLib.FirstOrder.Language.substTerm1Code`, `PaperLib.FirstOrder.Language.substBound1Code`: primitive recursive code-level instantiation of a unary bounded formula at a closed-term code.

**Main results**

- `PaperLib.FirstOrder.Language.encodeTerm_injective`, `PaperLib.FirstOrder.Language.encodeBoundedFormula_injective`, `PaperLib.FirstOrder.Language.encodeSentence_injective`: injectivity of Gödel encodings.
- `PaperLib.FirstOrder.Language.computablePred_isTermCode`, `PaperLib.FirstOrder.Language.computablePred_isBoundedFormulaCode`, `PaperLib.FirstOrder.Language.computablePred_isSentenceCode`: computability of well-formedness.
- `PaperLib.FirstOrder.Language.primrec₂_substBound1Code`, `PaperLib.FirstOrder.Language.substBound1Code_encodeFormula1`: primitive recursiveness and exact agreement of `substBound1Code` with `BoundedFormula.substBound`.

**Sources**: [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Troelstra & Schwichtenberg 2000](https://zbmath.org/?q=an%3A0957.03053), *Basic Proof Theory*


### Countable Fragments, Explicit Index Codings, and Barwise Downward Löwenheim–Skolem Reductions

`PaperLib.ModelTheory.Encoding.IndexCodingFragmentInterop.FragmentIndexCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/IndexCodingFragmentInterop/FragmentIndexCoding.lean) · 72 public theorems · 32 definitions · 1,373 lines

This module bridges `TauCeti.IndexCoding` (explicit injective encodings with left-inverse decoders) with countable `L_{ω₁,ω}`-fragments, relational graph translations, Morleyized first-order presentations, and downward Löwenheim–Skolem theorems in infinitary model theory.

**Main declarations**

- **Countability and cardinality via `IndexCoding`**:
- `countable_of_indexCoding_nat`, `countable_set_of_indexCoding_nat`, `card_le_aleph0_of_indexCoding_nat`, `indexCodingOfCountable`, `indexCodingSetOfCountable`, `indexCodingImage`, and `indexCodingGeneratedFragment`, which builds an explicit tree-path `IndexCoding` for `Fragment.generated S` from a coding `cS : TauCeti.IndexCoding S ℕ` using `cS.toEmbedding` and `List (ℕ × ℕ)`.
- `indexCoding_countableFragment_card_bound`: for any language `L` and any generator set `S` equipped with `TauCeti.IndexCoding S ℕ`, `Fragment.generated S` is countable and has cardinality at most `ℵ₀`.
- Companion bounds `indexCoding_negationClosure_card_bound` (`≤ ℵ₀`) and `indexCoding_formationClosure_card_bound` (`= ℵ₀`).
- **Explicit Gödel encodings of relationalized syntax and Morley presentations**:
- Computable encodings `graphRelationIndexCoding`, `graphTermIndexCoding`, `graphSigmaTermIndexCoding`, and structural tree/pair Gödel encoding `graphFinitaryFormulaIndexCoding` for `L.graphLanguage`, all with proved left-inverse decoders.
- `relationalizedFragmentIndexCoding`, `morleyTheoryIndexCoding`, `morleyTypesIndexCoding`, and their specializations to relationalized countable fragments.
- **Downward Löwenheim–Skolem reductions**:
- `indexCoding_witnessHull_of_indexCoding`, `downwardLS_countableFragment_of_indexCoding`, and `downwardLS_formationClosure_of_indexCoding` over countable function signatures.
- `downwardLS_relationalize_arbitraryLanguage`: for an arbitrary (possibly uncountable) language `L`, a nonempty `L`-structure `M`, and `IndexCoding`-coded `S` and `X ⊆ M`, passes to `L.graphLanguage` via `relationalize` and `graphAxiomsSentence`, extracts a countable elementary substructure `N` of `graphExpansion L M` containing `X`, and proves that `reconstructStructure L N` realizes every `φ ∈ S` at tuples from `N` (and every sentence in `S`) iff `M` does.
- `realize_relationalize_via_backTranslate`, `realize_congr_of_set_symbols`, `countable_model_of_indexCoding_theory`, and `entails_iff_indexCoding_countable_models`.
- **Non-degenerate witnesses**:
- Explicit Gödel-coding separation on `ltLanguage` (`Fin 2`, `ℕ`) and an infinite countable downward Löwenheim–Skolem substructure of `(ℤ, <)` containing `{0, 1}` with no maximum, together with a functional-language witness on `constantsOn ℕ`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Countable cardinality bounds for generated L_{ω₁,ω} fragments and Morley presentations together with Barwise downward Löwenheim–Skolem reductions across countable and arbitrary signatures. (9 declarations; Barwise 1975; Keisler 1971; Hodges 1993)

**Sources**: [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### The Ackerman–Freer–Patel Characterization of Invariant Random Structures

`PaperLib.ModelTheory.Encoding.LogicAction.AckermanFreerPatel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/LogicAction/AckermanFreerPatel.lean) · 26 public theorems · 7 definitions · 998 lines

Complete proof of the Ackerman–Freer–Patel theorem characterizing when the isomorphism orbit `M.isoClass ⊆ StructureSpace L V` of a structure on a countably infinite carrier `V` supports a `_root_.Equiv.Perm V`-invariant Borel probability measure (`exists_smulInvariantMeasure_isoClass_iff`, `ackerman_freer_patel_theorem`), together with finite-carrier sharpness and canonical examples `(ℕ, ∅)`, `(ℚ, <)`, and `(ℤ, S)`.

**Main declarations**

- `PaperLib.FirstOrder.Language.StructureSpace.toGraphSpace`, `PaperLib.FirstOrder.Language.StructureSpace.measurableEmbedding_toGraphSpace`, `PaperLib.FirstOrder.Language.hasNoAlgebraicity_graphExpansion_iff`
- `PaperLib.FirstOrder.Language.CloneCode.halfUnit`, `PaperLib.FirstOrder.Language.CloneCode.coinMeasure`, `PaperLib.FirstOrder.Language.CloneCode.measure`, `PaperLib.FirstOrder.Language.cloneSampleMeasure`, `PaperLib.FirstOrder.Language.cloneSampleMeasure_coinSeparated`, `PaperLib.FirstOrder.Language.cloneSampleMeasure_menuHit`, `PaperLib.FirstOrder.Language.cloneSampleMeasure_goodSample`
- `PaperLib.FirstOrder.Language.exists_smulInvariantMeasure_isoClass_iff`, `PaperLib.FirstOrder.Language.ackerman_freer_patel_theorem`
- `PaperLib.FirstOrder.Language.exists_smulInvariantMeasure_isoClass_of_finite`, `PaperLib.FirstOrder.Language.exists_smulInvariantMeasure_empty_nat`, `PaperLib.FirstOrder.Language.exists_smulInvariantMeasure_rat_order`, `PaperLib.FirstOrder.Language.intSuccStructure`, `PaperLib.FirstOrder.Language.not_exists_smulInvariantMeasure_int_succ`

**Literature-linked results**

- *theorem, exact match* — Measurable graph encoding embedding and Ackerman-Freer-Patel clone-sampling probability measure. (2 declarations; Ackerman, Freer & Patel 2016; Ackerman, Freer & Patel 2013)
- *theorem, exact match* — Ackerman-Freer-Patel theorem: isoClass(M) admits a Perm(V)-invariant Borel probability measure iff M has trivial algebraic closure (acl = identity), failing for (Z, S). (5 declarations; Ackerman, Freer & Patel 2016; Ackerman, Freer & Patel 2013)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Becker & Kechris 1996](https://doi.org/10.1017/cbo9780511735264), *The Descriptive Set Theory of Polish Group Actions*; [Ackerman, Freer & Patel 2016](https://doi.org/10.1017/fms.2016.15), *INVARIANT MEASURES CONCENTRATED ON COUNTABLE STRUCTURES*; [Ackerman, Freer & Patel 2013](https://openalex.org/W3100613408), *INVARIANT MEASURES CONCENTRATED ON COUNTABLE STRUCTURES*


### Automorphism Algebraic Closure, Neumann Separation, and Orbit Completion

`PaperLib.ModelTheory.Encoding.LogicAction.AlgebraicClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/LogicAction/AlgebraicClosure.lean) · 95 public theorems · 24 definitions · 1,454 lines

B. H. Neumann's orbit-separation lemma for group actions with infinite orbits, the automorphism-group algebraic closure $\mathrm{acl}_{\mathrm{Aut}}$ and no-algebraicity on first-order structures, quantifier-free types and $R$-ultrahomogeneity, and canonical orbit-completion expansions preserving the permutation automorphism group and algebraic closure.

**Main declarations**

- `PaperLib.MulAction.exists_disjoint_smul_of_infinite_orbit_on`, `PaperLib.MulAction.exists_disjoint_smul_of_forall_infinite_orbit`, `PaperLib.MulAction.exists_disjoint_smul_finset_of_forall_infinite_orbit`, `PaperLib.MulAction.exists_disjoint_smul_multiplicative_int`, `PaperLib.MulAction.not_exists_disjoint_smul_perm_fin2`: Neumann's orbit-separation lemma (per-element and global infinite-orbit forms), its `Finset` specialization, and positive/negative witnesses.
- `PaperLib.FirstOrder.Language.autFixingSubgroup`, `PaperLib.FirstOrder.Language.autOrbit`, `PaperLib.FirstOrder.Language.autAcl`, `PaperLib.FirstOrder.Language.tupleAutAcl`, `PaperLib.FirstOrder.Language.finitaryAutAcl`, `PaperLib.FirstOrder.Language.AutAction.instSMul`, `PaperLib.FirstOrder.Language.AutAction.instMulAction`: pointwise stabilizers, automorphism orbits, automorphism-group and finitary algebraic closure, and scoped `M ≃[L] M` action on `M`.
- `PaperLib.FirstOrder.Language.autAcl_union_of_finite`, `PaperLib.FirstOrder.Language.autAcl_union_autAcl_empty`, `PaperLib.FirstOrder.Language.finitaryAutAcl_eq_autAcl_of_finite`, `PaperLib.FirstOrder.Language.finitaryAutAcl_idempotent`, `PaperLib.FirstOrder.Language.funMap_mem_tupleAutAcl`, `PaperLib.FirstOrder.Language.Equiv.image_autAcl`, `PaperLib.FirstOrder.Language.autAcl_eq_of_aut_eq`, `PaperLib.FirstOrder.Language.infinite_orbit_of_not_mem_autAcl_empty`, `PaperLib.FirstOrder.Language.exists_disjoint_image_of_disjoint_autAcl_empty`: finite absorption, finitary closure, function-symbol inclusion, isomorphism/automorphism invariance, stabilization, and Neumann orbit separation outside a finite `autAcl L ∅`.
- `PaperLib.FirstOrder.Language.HasNoAlgebraicity`, `PaperLib.FirstOrder.Language.HasNoAlgebraicity.funMap_mem_range`, `PaperLib.FirstOrder.Language.HasNoAlgebraicity.isEmpty_functions_zero`, `PaperLib.FirstOrder.Language.hasNoAlgebraicity_iff_forall_tuple`, `PaperLib.FirstOrder.Language.hasNoAlgebraicity_iff_forall_infinite_orbit`, `PaperLib.FirstOrder.Language.hasNoAlgebraicity_empty_nat`, `PaperLib.FirstOrder.Language.hasNoAlgebraicity_rat_order`, `PaperLib.FirstOrder.Language.not_hasNoAlgebraicity_of_finite`, `PaperLib.FirstOrder.Language.exists_infinite_autAcl_empty_strict_subset`: no-algebraicity predicate, characterizations, positive/negative witnesses, and infinite-base sharpness witness.
- `PaperLib.FirstOrder.Language.SameQFType`, `PaperLib.FirstOrder.Language.isUltrahomogeneous_iff_sameQFType`, `PaperLib.FirstOrder.Language.CapturesQFType`, `PaperLib.FirstOrder.Language.IsRUltrahomogeneous`: quantifier-free type equivalence, characterization of `IsUltrahomogeneous` over arbitrary languages, and $R$-ultrahomogeneity.
- `PaperLib.FirstOrder.Language.tupleOrbitSetoid`, `PaperLib.FirstOrder.Language.orbitLanguage`, `PaperLib.FirstOrder.Language.orbitInclusion`, `PaperLib.FirstOrder.Language.orbitStructure`, `PaperLib.FirstOrder.Language.OrbitExpanded`, `PaperLib.FirstOrder.Language.autEquivOrbitExpanded`, `PaperLib.FirstOrder.Language.autAcl_orbitExpanded`, `PaperLib.FirstOrder.Language.isRUltrahomogeneous_orbitExpanded`: canonical orbit-completion expansion, exact automorphism-group and `autAcl` preservation, and unconditional $R$-ultrahomogeneity.

**Literature-linked results**

- *theorem, exact match* — B. H. Neumann's orbit-separation lemma for group actions without finite orbits. (2 declarations; Neumann 1954; Hodges 1993)
- *theorem, exact match* — Automorphism-group algebraic closure, no-algebraicity condition, R-ultrahomogeneity, and canonical orbit-completion expansion. (4 declarations; Ackerman, Freer & Patel 2016; Hodges 1993)
- *theorem, exact match* — Infinite-orbit characterization of trivial algebraic closure and ultrahomogeneity/acl preservation under orbit completion. (3 declarations; Ackerman, Freer & Patel 2016; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Becker & Kechris 1996](https://doi.org/10.1017/cbo9780511735264), *The Descriptive Set Theory of Polish Group Actions*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Ackerman, Freer & Patel 2016](https://doi.org/10.1017/fms.2016.15), *INVARIANT MEASURES CONCENTRATED ON COUNTABLE STRUCTURES*


### Sequential Clone Extensions, Code Trajectories, and Limit Configurations

`PaperLib.ModelTheory.Encoding.LogicAction.CloneExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/LogicAction/CloneExtension.lean) · 61 public theorems · 26 definitions · 1,240 lines

Flags: 4 formalization caveats

Recursive clone-extension tower (`cloneStage`) with sequential cloning automorphisms and fresh orbit menus, discrete code space `CloneCode`, stabilizing trajectories `trajVal`, measurable equivariant limit configurations `limitConfig`, deterministic menu-hit events `GoodSample`, and a back-and-forth isomorphism criterion under `HasNoAlgebraicity`.

**Main declarations**

- `PaperLib.FirstOrder.Language.InjTuple`, `PaperLib.FirstOrder.Language.injOrbitEnumeration`, `PaperLib.FirstOrder.Language.injOrbitEnumeration_surjective`: positive-length injective tuple enumeration on countable infinite carriers.
- `PaperLib.FirstOrder.Language.CloneStage`, `PaperLib.FirstOrder.Language.cloneStage`, `PaperLib.FirstOrder.Language.cloneMenuIdx`, `PaperLib.FirstOrder.Language.cloneMenuIdx_spec`: recursive clone-extension tower with sequential cloning automorphisms and fresh orbit menus.
- `PaperLib.FirstOrder.Language.CloneCode`, `PaperLib.FirstOrder.Language.trajVal`, `PaperLib.FirstOrder.Language.CoinSeparated`, `PaperLib.FirstOrder.Language.sepStage`: discrete sample space, stabilizing code trajectories, and eventual coin-separation threshold.
- `PaperLib.FirstOrder.Language.limitConfig`, `PaperLib.FirstOrder.Language.measurable_limitConfig`, `PaperLib.FirstOrder.Language.limitConfig_smul`: measurable `Equiv.Perm V`-equivariant limit configuration map.
- `PaperLib.FirstOrder.Language.MenuTriggered`, `PaperLib.FirstOrder.Language.MenuHit`, `PaperLib.FirstOrder.Language.GoodSample`, `PaperLib.FirstOrder.Language.goodSample_mem_isoClass`, `PaperLib.FirstOrder.Language.exists_goodSample_of_countable_infinite`: deterministic menu-hit events and back-and-forth isomorphism criterion on `GoodSample`.

**Literature-linked results**

- *theorem, exact match* — Clone-extension construction, random trajectory code space, coin-separation stopping time, and good-sample isomorphism locus. (8 declarations; Ackerman, Freer & Patel 2016; Ackerman, Freer & Patel 2013)
- *theorem, exact match* — Existence and Perm(V)-orbit membership of limit structures on the full-measure GoodSample locus. (3 declarations; Ackerman, Freer & Patel 2016; Ackerman, Freer & Patel 2013)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Becker & Kechris 1996](https://doi.org/10.1017/cbo9780511735264), *The Descriptive Set Theory of Polish Group Actions*; [Ackerman, Freer & Patel 2016](https://doi.org/10.1017/fms.2016.15), *INVARIANT MEASURES CONCENTRATED ON COUNTABLE STRUCTURES*; [Ackerman, Freer & Patel 2013](https://openalex.org/W3100613408), *INVARIANT MEASURES CONCENTRATED ON COUNTABLE STRUCTURES*


### Polish Isomorphism Orbits of $R$-Ultrahomogeneous Structures and Orbit-Completion Bridges

`PaperLib.ModelTheory.Encoding.LogicAction.OrbitPolish` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/LogicAction/OrbitPolish.lean) · 40 public theorems · 6 definitions · 992 lines

This module establishes the descriptive set-theoretic regularity of $R$-ultrahomogeneous isomorphism orbits in `PaperLib.FirstOrder.Language.StructureSpace` and constructs the canonical `Equiv.Perm V`-equivariant Borel isomorphism between the isomorphism orbit of any countable first-order structure and that of its $R$-ultrahomogeneous orbit-completion expansion:

1. **Quantifier-free realization (`QuantifierFreeContinuity`).** Over discrete `V`, term evaluation `S ↦ t.realize v` on `StructureSpace L V` is locally constant (`continuous_term_realize`), and every quantifier-free formula has clopen satisfaction locus (`isClopen_setOf_realize_of_isQF`).
2. **$G_\delta$ Polish $R$-ultrahomogeneous orbits (`RUltrahomogeneousGDelta`).** On countable discrete Polish `V` in a countable vocabulary `L`, every $R$-ultrahomogeneous `S` has $G_\delta$ (`isGδ_isoClass_of_isRUltrahomogeneous`), Polish, and standard Borel isomorphism orbit.
3. **Orbit-completion Borel bridges (`OrbitCompletionBridge`).** Automorphism-preserving language reducts induce continuous `Equiv.Perm V`-equivariant bijections (`reductIsoClassEquiv`) and Lusin–Souslin Borel isomorphisms (`reductIsoClassMeasurableEquiv`) between isomorphism orbits, yielding `orbitReductIsoClassEquiv` and `orbitReductIsoClassMeasurableEquiv` on `S.orbitCompletion` while preserving `autAcl`, `tupleAutAcl`, `HasNoAlgebraicity`, and `SMulInvariantMeasure`, witnessed on `ℕ` over `unaryFuncLanguage`.

**Main declarations**

- `PaperLib.FirstOrder.Language.StructureSpace.continuous_term_realize`, `PaperLib.FirstOrder.Language.StructureSpace.isClopen_setOf_realize_boundedFormula_of_isQF`, `PaperLib.FirstOrder.Language.StructureSpace.isClopen_setOf_realize_of_isQF`
- `PaperLib.FirstOrder.Language.StructureSpace.isGδ_isoClass_of_isRUltrahomogeneous`, `PaperLib.FirstOrder.Language.StructureSpace.polishSpace_isoClass_of_isRUltrahomogeneous`
- `PaperLib.FirstOrder.Language.StructureSpace.instSMulPermIsoClass`, `PaperLib.FirstOrder.Language.StructureSpace.instMulActionPermIsoClass`, `PaperLib.FirstOrder.Language.StructureSpace.smul_eq_self_iff_exists_aut`, `PaperLib.FirstOrder.Language.StructureSpace.reductIsoClassEquiv`, `PaperLib.FirstOrder.Language.StructureSpace.reductIsoClassMeasurableEquiv`
- `PaperLib.FirstOrder.Language.StructureSpace.orbitCompletion`, `PaperLib.FirstOrder.Language.StructureSpace.reductStructureSpace_orbitCompletion`, `PaperLib.FirstOrder.Language.StructureSpace.isRUltrahomogeneous_orbitCompletion`, `PaperLib.FirstOrder.Language.StructureSpace.isGδ_isoClass_orbitCompletion`, `PaperLib.FirstOrder.Language.StructureSpace.instPolishSpaceIsoClassOrbitCompletion`, `PaperLib.FirstOrder.Language.StructureSpace.instStandardBorelSpaceIsoClassOrbitCompletion`, `PaperLib.FirstOrder.Language.StructureSpace.autAcl_orbitCompletion`, `PaperLib.FirstOrder.Language.StructureSpace.tupleAutAcl_orbitCompletion`, `PaperLib.FirstOrder.Language.StructureSpace.orbitReductIsoClassEquiv`, `PaperLib.FirstOrder.Language.StructureSpace.orbitReductIsoClassMeasurableEquiv`, `StructureSpace.smulInvariantMeasure_map_orbitReductIsoClassMeasurableEquiv`, `PaperLib.FirstOrder.Language.unarySuccSpace_orbitCompletion_polish_and_measurableEquiv`

**Literature-linked results**

- *theorem, exact match* — Canonical orbit completion in StructureSpace and Perm(V)-equivariant Borel isomorphism between orbits. (3 declarations; Becker & Kechris 1996; Kechris 1995)
- *theorem, exact match* — Clopenness of QF formulas, Scott/Becker-Kechris G_delta Polishness of R-ultrahomogeneous orbits, and equivariant measure pushforward. (5 declarations; Becker & Kechris 1996; Kechris 1995)

**Sources**: [Becker & Kechris 1996](https://doi.org/10.1017/cbo9780511735264), *The Descriptive Set Theory of Polish Group Actions*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Polish Space of First-Order Structures and the Logic Action

`PaperLib.ModelTheory.Encoding.LogicAction.StructureSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/LogicAction/StructureSpace.lean) · 121 public theorems · 29 definitions · 1,337 lines

This module constructs the canonical topological and measurable space `StructureSpace L V` of all first-order `L`-structures on a fixed carrier `V` (allowing both relation and function symbols of arbitrary arity) and develops its invariant descriptive set theory under `Equiv.Perm V`:

1. **Carriers, topology, and Borel structure (`FuncAtom`, `StructureSpace`).** `FuncAtom L V` packages arity-tagged function symbols with argument tuples in `V`, and `StructureSpace L V` pairs `TauCeti.RelationalConfiguration L V` with `FuncAtom L V → V`. On countable Polish/Borel carriers in countable vocabularies, `StructureSpace L V` is second-countable, Polish, and Borel, with clopen and measurable atomic cylinders.
2. **Decoding, encoding, and relational specialization.** `toStructure` and `ofStructure` form `equivStructure : StructureSpace L V ≃ L.Structure V`, upgrading under `[L.IsRelational]` to `homeomorphRelationalConfiguration` and `measurableEquivRelationalConfiguration`.
3. **Logic action, carrier transport, isomorphism classes, and language reducts.** `Equiv.Perm V` acts jointly continuously on discrete carriers (`instContinuousSMulPerm`), intertwining `Equiv.inducedStructure`, carrier bijections (`mapEquiv`, `mapHomeomorph`, `mapMeasurableEquiv`), and language reducts (`LHom.reductStructureSpace`), with `isoSetoid` equal to `MulAction.orbitRel` and `S.isoClass = MulAction.orbit (Equiv.Perm V) S`.
4. **Graph-expansion embedding, Borel isomorphism classes, and analytic isomorphism.** `toGraphConfiguration` embeds `StructureSpace L V` equivariantly onto the `G_δ` Borel locus `funcGraphSet L V` in `TauCeti.RelationalConfiguration L.graphLanguage V` (`homeomorphFuncGraphSet`, `measurableEquivFuncGraphSet`), pulling back Borel orbits to prove `measurableSet_isoClass` alongside `analyticSet_setOf_isoSetoid`, witnessed on `ℕ` over `unaryFuncLanguage`.

**Main declarations**

- `PaperLib.FirstOrder.Language.FuncAtom`, `PaperLib.FirstOrder.Language.FuncAtom.mkAtom`, `PaperLib.FirstOrder.Language.FuncAtom.map`, `PaperLib.FirstOrder.Language.FuncAtom.induction_mkAtom`
- `PaperLib.FirstOrder.Language.StructureSpace`, `PaperLib.FirstOrder.Language.StructureSpace.relConfig`, `PaperLib.FirstOrder.Language.StructureSpace.funTable`, `PaperLib.FirstOrder.Language.StructureSpace.relEval`, `PaperLib.FirstOrder.Language.StructureSpace.funEval`, `PaperLib.FirstOrder.Language.StructureSpace.mkSpace`
- `PaperLib.FirstOrder.Language.StructureSpace.toStructure`, `PaperLib.FirstOrder.Language.StructureSpace.ofStructure`, `PaperLib.FirstOrder.Language.StructureSpace.equivStructure`, `PaperLib.FirstOrder.Language.StructureSpace.homeomorphRelationalConfiguration`, `PaperLib.FirstOrder.Language.StructureSpace.measurableEquivRelationalConfiguration`
- `PaperLib.FirstOrder.Language.StructureSpace.mapEquiv`, `PaperLib.FirstOrder.Language.StructureSpace.mapHomeomorph`, `PaperLib.FirstOrder.Language.StructureSpace.mapMeasurableEquiv`, `PaperLib.FirstOrder.Language.StructureSpace.isoSetoid`, `PaperLib.FirstOrder.Language.StructureSpace.isoClass`, `PaperLib.FirstOrder.Language.LHom.reductStructureSpace`
- `PaperLib.FirstOrder.Language.StructureSpace.toGraphConfiguration`, `PaperLib.FirstOrder.Language.StructureSpace.funcGraphSet`, `PaperLib.FirstOrder.Language.StructureSpace.ofFuncGraphSet`, `PaperLib.FirstOrder.Language.StructureSpace.homeomorphFuncGraphSet`, `PaperLib.FirstOrder.Language.StructureSpace.measurableEquivFuncGraphSet`, `PaperLib.FirstOrder.Language.StructureSpace.measurableSet_isoClass`, `PaperLib.FirstOrder.Language.StructureSpace.analyticSet_setOf_isoSetoid`
- `PaperLib.FirstOrder.Language.unaryFuncLanguage`, `PaperLib.FirstOrder.Language.unaryIdSpace`, `PaperLib.FirstOrder.Language.unarySuccSpace`, `PaperLib.FirstOrder.Language.not_isoSetoid_unaryIdSpace_unarySuccSpace`, `PaperLib.FirstOrder.Language.unaryIdSpace_isoClass_ne_unarySuccSpace_isoClass`

**Literature-linked results**

- *theorem, exact match* — Polish/Borel space L.StructureSpace V, isomorphism orbit setoid/class, and graph-configuration encoding of function symbols. (6 declarations; Becker & Kechris 1996; Kechris 1995)
- *theorem, exact match* — Borel measurability of countable isomorphism classes and Perm(V) orbits, and analyticity of the isomorphism relation. (3 declarations; Becker & Kechris 1996; Kechris 1995)

**Sources**: [Becker & Kechris 1996](https://doi.org/10.1017/cbo9780511735264), *The Descriptive Set Theory of Polish Group Actions*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Finite-Atom Cylinders, Carrier Equivalences, and Finitary Orbit Closures

`PaperLib.ModelTheory.Encoding.RelationalConfiguration.Cylinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/RelationalConfiguration/Cylinder.lean) · 76 public theorems · 7 definitions · 1,004 lines

This module develops the topological, measurable, and dynamical foundations of relational configuration spaces `TauCeti.RelationalConfiguration L V` over arbitrary first-order languages `L` and arbitrary vertex carriers `V`, extending `TauCeti.ModelTheory.RelationalConfiguration`:

1. **Finite-atom cylinders and centered cylinder slices**: clopen and measurable cylinders `cylinder J p` and centered slices `cylinderAt J c₀`, partition and disjointness identities, neighborhood-basis and topological-basis theorems without countability assumptions, general closure characterizations via centered cylinder slices, and finite-window closure characterizations on `ℕ` via `Fin.val : Fin n → ℕ`.
2. **Carrier bijections as equivariant homeomorphisms, measurable equivalences, and Borel bireducibilities**: explicit covariant transport `PaperLib.Equiv.configurationHomeomorph` and `PaperLib.Equiv.configurationMeasurableEquiv` along any bijection `e : V ≃ W`, compatibility with `ofStructure`, `toStructure`, `Equiv.encodeVia`, `Equiv.inducedStructure`, the permutation relabelling action, infinitary model classes `modelsOf`, isomorphism `isoSetoid`, and ordinal back-and-forth equivalence `bfEquivSetoid`, yielding unconditional Borel bireducibility across bijective carriers.
3. **Finitary permutation matching and orbit-closure equality**: closure preservation of `IsomorphismInvariant`, pointwise matching of any permutation relabelling on any finite set of atoms by `Equiv.Perm.finitary V`, unconditional equality of finitary and full permutation orbit closures on arbitrary carriers (and for `FinitaryPerm` on `ℕ`), and topological transitivity of `Equiv.Perm.finitary V` on every full-permutation orbit closure.
4. **Graph-language examples**: closed and non-closed orbit examples over `FirstOrder.Language.graph` on `ℕ`, together with an instance showing `FirstOrder.Language.graph` has finitely many relation symbols.

**Main definitions**

- `PaperLib.RelationalConfiguration.cylinder`, `PaperLib.RelationalConfiguration.cylinderAt`: finite-atom cylinders and centered cylinder slices on `RelationalConfiguration L V`.
- `PaperLib.Equiv.configurationHomeomorph`, `PaperLib.Equiv.configurationMeasurableEquiv`: covariant homeomorphism and measurable equivalence on configuration spaces induced by a carrier bijection `e : V ≃ W`.
- `PaperLib.RelationalConfiguration.graphEmptyConfig`, `PaperLib.RelationalConfiguration.graphZeroLoopConfig`: explicit empty and single-loop graph configurations over `FirstOrder.Language.graph` on `ℕ`.

**Main results**

- `PaperLib.RelationalConfiguration.cylinder_nonempty`, `PaperLib.RelationalConfiguration.cylinder_eq_cylinder_iff`, `PaperLib.RelationalConfiguration.disjoint_cylinder_iff`, `PaperLib.RelationalConfiguration.iUnion_cylinder_eq_univ`: nonemptiness, pattern injectivity, disjointness, and finite-partition laws for cylinders.
- `PaperLib.RelationalConfiguration.isClopen_cylinder`, `PaperLib.RelationalConfiguration.measurableSet_cylinder`, `PaperLib.RelationalConfiguration.isTopologicalBasis_cylinder`, `PaperLib.RelationalConfiguration.mem_closure_iff_forall_cylinderAt`, `PaperLib.RelationalConfiguration.mem_closure_of_forall_restrict_val`, `PaperLib.RelationalConfiguration.mem_closure_iff_forall_restrict_val`: clopen/measurable regularity, topological basis, and closure characterizations on general carriers and on `ℕ`.
- `PaperLib.Equiv.configurationHomeomorph_ofStructure_eq_encodeVia`, `PaperLib.Equiv.toStructure_configurationHomeomorph`, `PaperLib.Equiv.configurationHomeomorph_perm_smul`, `PaperLib.Equiv.preimage_configurationHomeomorph_modelsOf`, `PaperLib.Equiv.image_configurationHomeomorph_modelsOf`, `PaperLib.Equiv.isoSetoid_configurationHomeomorph_iff`, `PaperLib.Equiv.bfEquivSetoid_configurationHomeomorph_iff`, `PaperLib.Equiv.borelBireducible_isoSetoid`, `PaperLib.Equiv.borelBireducible_bfEquivSetoid`: structural, equivariant, logical, and Borel-reducibility transport across carrier bijections.
- `PaperLib.RelationalConfiguration.IsomorphismInvariant.closure`, `PaperLib.RelationalConfiguration.exists_finitary_eval_smul_eq_on_finset`, `PaperLib.RelationalConfiguration.closure_orbit_finitary_eq_closure_orbit_perm`, `PaperLib.RelationalConfiguration.closure_orbit_finitaryPerm_eq_closure_orbit_perm`, `PaperLib.RelationalConfiguration.instIsTopologicallyTransitiveFinitaryClosureOrbit`: finitary matching, equality of finitary and full orbit closures, and topological transitivity of the finitary symmetric group on orbit closures.
- `PaperLib.RelationalConfiguration.isClosed_orbit_perm_graphEmptyConfig`, `PaperLib.RelationalConfiguration.orbit_ssubset_closure_orbit_graphZeroLoopConfig`, `PaperLib.RelationalConfiguration.not_isClosed_orbit_perm_graphZeroLoopConfig`, `PaperLib.RelationalConfiguration.not_isClosed_orbit_finitary_graphZeroLoopConfig`: closed and non-closed orbit results over `FirstOrder.Language.graph` on `ℕ`.

**Literature-linked results**

- *theorem, close match* — Clopen partition properties, topological basis theorem for finite-atom cylinders, and closure criteria (including finite-window characterization for finite relational vocabularies and sharpness for infinite vocabularies). (11 declarations; Kechris 1995; Becker & Kechris 1996; Gao 2008)
- *theorem, close match* — Equivariance under permutation conjugation, preservation of infinitary model classes, and Borel bireducibility of isomorphism and ordinal back-and-forth equivalence across bijective carriers. (7 declarations; Becker & Kechris 1996; Gao 2008)
- *theorem, close match* — Finite-atom matching by finitary permutations, unconditional equality of Sym_fin(V)- and Sym(V)-orbit closures, and topological transitivity of the finitary symmetric group on orbit closures. (6 declarations; Becker & Kechris 1996; Gao 2008; Kechris 1995)
- *theorem, narrower than source* — Explicit closed and non-closed orbit witnesses for the logic action on countable graphs. (4 declarations; Gao 2008)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Becker & Kechris 1996](https://doi.org/10.1017/cbo9780511735264), *The Descriptive Set Theory of Polish Group Actions*; [Gao 2008](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*


### Invariant Analytic Separation and the López–Escobar Definability Theorem

`PaperLib.ModelTheory.Encoding.RelationalConfiguration.LopezEscobar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/RelationalConfiguration/LopezEscobar.lean) · 24 public theorems · 1 definitions · 499 lines

This module establishes the invariant separation and Borel definability theorems for spaces of relational configurations `TauCeti.RelationalConfiguration L V`:

1. **Empty-carrier propositional Borel definability and general model-class invariance.** Every infinitary model class `modelsOf φ` is isomorphism invariant without countability assumptions. On an empty carrier `[IsEmpty V]`, every atom has arity `0` and every measurable subset of `RelationalConfiguration L V` is cut out by an `L_{ω₁ω}` sentence `θ : L.Sentenceω`, without any countability hypothesis on `L`.
2. **Invariant Lusin–López–Escobar separation of analytic sets.** Over a countable relational language `L` and a countable carrier `V`, combining the Vaught–Makkai projective representation (`pcMem_analyticAuxSentence_iff`) with Craig's `PC_{ω₁ω}` separation theorem (`FirstOrder.Language.pcSeparation_entails`) separates any two isomorphism-disjoint analytic sets `A, B` on `[Nonempty V]` by a single `L_{ω₁ω}` sentence `θ` uniformly across all universes. Together with Lusin separation and empty-carrier propositional definability when `IsEmpty V`, every pair of isomorphism-disjoint analytic sets on any countable carrier `V` is separated by `modelsOf θ`.
3. **The López–Escobar invariant Borel definability theorem.** Over a countable relational language `L` and any countable carrier `V`, a subset `B : Set (RelationalConfiguration L V)` is Borel (`MeasurableSet B`) and isomorphism invariant if and only if `B = modelsOf θ` for some `θ : L.Sentenceω`. Equivalently, the measurable sets of Mathlib's quotient σ-algebra on `Quotient (isoSetoid L V)` are precisely those whose preimages are `L_{ω₁ω}` model classes, and relatively invariant Borel/bianalytic subsets of analytic or model classes are cut out by intersecting with `modelsOf θ` (or conjoining `φ ⊓ θ`).
4. **Sharpness of both hypotheses and concrete witnesses.** The finitary sentence `simpleGraphSentence` cuts out `{c | IsSimpleGraph c}` on every carrier; dropping `IsomorphismInvariant` fails already for the clopen cylinder `{c | c.eval (adjAtom 0 1) = true}` on `Fin 2`; and dropping `MeasurableSet` fails on `ℕ` via non-smoothness of `isoSetoid Language.graph ℕ`.

**Main definitions**

- `PaperLib.RelationalConfiguration.simpleGraphSentence`: finitary first-order sentence over `FirstOrder.Language.graph` axiomatizing irreflexive symmetric binary relations.

**Main results**

- Inside `PaperLib.RelationalConfiguration`:
- `isomorphismInvariant_modelsOf`, `exists_modelsOf_eq_of_isEmpty`: unconditional model-class invariance and propositional `L_{ω₁ω}` Borel definability on empty carriers.
- `exists_sentence_separating_of_analyticSet`, `exists_modelsOf_separating_of_analyticSet`, `exists_modelsOf_separating_of_disjoint_quotientMk`: cross-universe and coded `L_{ω₁ω}` separation of isomorphism-disjoint analytic sets.
- `exists_modelsOf_eq_of_measurableSet`, `measurableSet_and_isomorphismInvariant_iff_exists_modelsOf`, `measurableSet_quotient_isoSetoid_iff_exists_modelsOf`: López–Escobar theorem on configurations and in the isomorphism quotient σ-algebra.
- `exists_modelsOf_inter_eq_of_analyticSet`, `exists_eq_inter_modelsOf_of_analyticSet`, `exists_modelsOf_inter_eq_of_measurableSet`, `exists_modelsOf_inf_eq_inter_of_measurableSet`, `exists_modelsOf_inf_eq_of_measurableSet`, `measurableSet_and_isomorphismInvariant_iff_exists_modelsOf_inf`: relativized López–Escobar definability inside analytic and `L_{ω₁ω}` model classes.
- `simpleGraphSentence_def`, `realize_simpleGraphSentence`, `modelsOf_simpleGraphSentence`, `modelsOf_simpleGraphSentence_nonempty`, `modelsOf_simpleGraphSentence_ne_univ`, `measurableSet_setOf_eval_adjAtom_zero_one`, `ne_modelsOf_setOf_eval_adjAtom_zero_one`, `exists_measurableSet_forall_ne_modelsOf_graph_fin_two`, `exists_isomorphismInvariant_not_measurableSet_graph_nat`, `exists_isomorphismInvariant_forall_ne_modelsOf_graph_nat`: finitary positive witness and sharpness of both `IsomorphismInvariant` and `MeasurableSet`.

**Literature-linked results**

- *theorem, close match* — Isomorphism invariance of infinitary model classes and empty-carrier propositional Borel definability by L_{ω₁ω} sentences. (2 declarations; Kechris 1995; Keisler 1971)
- *theorem, exact match* — Invariant Lusin-López-Escobar separation: any two isomorphism-disjoint analytic sets of configurations over a countable relational vocabulary and countable carrier are separated by an L_{ω₁ω} sentence. (3 declarations; López–Escobar 1965; Vaught 1974)
- *theorem, exact match* — López-Escobar invariant Borel definability theorem on configuration spaces and for the isomorphism-quotient σ-algebra. (3 declarations; López–Escobar 1965; Kechris 1995)
- *theorem, close match* — Relativized López-Escobar definability for relatively invariant bianalytic and Borel subsets of analytic sets and L_{ω₁ω} model classes. (6 declarations; López–Escobar 1965; Vaught 1974; Gao 2008)
- *theorem, narrower than source* — Positive simple-graph witness and sharpness witnesses showing neither isomorphism invariance nor Borel measurability can be dropped in López-Escobar's theorem. (5 declarations; López–Escobar 1965; Kechris 1995)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Gao 2008](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [López–Escobar 1965](https://doi.org/10.4064/fm-57-3-253-272), *An interpolation theorem for denumerably long formulas*; [Vaught 1974](https://doi.org/10.4064/fm-82-3-269-294), *Invariant sets in topology and logic*


### Coded Projective Classes and the Vaught–Makkai Analytic Representation Theorem

`PaperLib.ModelTheory.Encoding.RelationalConfiguration.ProjectiveClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/RelationalConfiguration/ProjectiveClass.lean) · 32 public theorems · 13 definitions · 914 lines

For a relational base language `L`, an expansion language `L'`, a language map `g : L →ᴸ L'`, and an infinitary sentence `Θ : L'.SentenceInf ι`, the **coded projective model class** `PaperLib.RelationalConfiguration.pcModelsOf g Θ` on `V` consists of those configurations `c` whose decoded structure `c.toStructure` expands along `g` on `V` to a model of `Θ`. At countable branching `ι = ℕ`, membership agrees with `FirstOrder.Language.LHom.PCMem` on `c.toStructure`.

**Main definitions**

- `PaperLib.RelationalConfiguration.pcModelsOf`: coded projective model class of an infinitary sentence along a language homomorphism `g : L →ᴸ L'`.
- `PaperLib.RelationalConfiguration.analyticAuxLanguage`: universal countable relational auxiliary vocabulary for Vaught–Makkai coding.
- `PaperLib.RelationalConfiguration.analyticAuxSentence`: `L_{ω₁ω}` sentence over `L.sum analyticAuxLanguage` representing the isomorphism class of an analytic set `A`.

**Main results**

- Inside `PaperLib.RelationalConfiguration`:
- `reductConfiguration_image_modelsOf`, `mem_pcModelsOf_iff_pcMem`, `mem_pcModelsOf_iff_of_equiv`, `isomorphismInvariant_pcModelsOf`, `pcModelsOf_id`, `pcModelsOf_bot`, `pcModelsOf_sumInl_top`, `pcModelsOf_comp`, `pcModelsOf_comp_onBoundedFormulaInf_subset`, `pcModelsOf_sumInl_inter`, `pcModelsOf_sumInl_union`, `analyticSet_pcModelsOf`: reduct-image characterization, isomorphism invariance, closure laws, and analyticity of coded projective classes.
- `pcMem_analyticAuxSentence_iff`, `exists_analyticAuxSentence_pcMem_iff`, `pcModelsOf_analyticAuxSentence`, `exists_analyticAuxSentence_pcModelsOf_eq_iUnion_smul`, `exists_analyticAuxSentence_pcModelsOf_eq_of_isomorphismInvariant`: universe-polymorphic Vaught–Makkai projective representation and orbit-saturation identities.
- `isomorphismInvariant_and_analyticSet_iff_exists_analyticAuxSentence`, `isomorphismInvariant_and_analyticSet_iff_exists_pcModelsOf`, `isomorphismInvariant_and_analyticSet_iff_exists_lhom_pcModelsOf`: exact `iff` characterizations of isomorphism-invariant analytic subsets of `RelationalConfiguration L V`.
- `exists_nontrivial_pcModelsOf_graph`, `exists_nontrivial_pcModelsOf_graph_nat`, `exists_nontrivial_pcModelsOf_graph_fin_two`, `not_isomorphismInvariant_setOf_eval_adjAtom_zero_one`, `ne_pcModelsOf_setOf_eval_adjAtom_zero_one`, `ne_pcModelsOf_setOf_eval_adjAtom_zero_one_nat`: nontrivial positive and negative witnesses over `FirstOrder.Language.graph` on `Fin 2` and `ℕ`.

**Literature-linked results**

- *theorem, close match* — Reduct-image representation, isomorphism invariance, finite intersection/union closure, and analyticity (Σ¹₁) of coded projective model classes. (6 declarations; Vaught 1974; Kechris 1995; Gao 2008)
- *theorem, exact match* — Vaught-Makkai analytic representation theorem: isomorphism saturations of analytic sets are coded PC_{ω₁ω} classes, characterizing isomorphism-invariant analytic subsets of RelationalConfiguration L V. (8 declarations; Vaught 1974; Vaught 1973; Makkai 1969; Makkai 1973)
- *theorem, narrower than source* — Nontrivial graph-language witness and non-invariance obstruction for coded projective classes. (3 declarations; Vaught 1974)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Gao 2008](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Vaught 1974](https://doi.org/10.4064/fm-82-3-269-294), *Invariant sets in topology and logic*; [Makkai 1969](https://doi.org/10.2307/2270908), *On the model theory of denumerably long formulas with finite strings of quantifiers*; [Vaught 1973](https://doi.org/10.1007/bfb0066791), *Descriptive set theory in L_{\omega_1\omega}*; [Makkai 1973](https://doi.org/10.1007/bfb0066794), *Vaught sentences and Lindström's regular relations*


### Coded Scott Sentences, Borel Individual Orbits, Generic Ergodicity, and Smoothness

`PaperLib.ModelTheory.Encoding.RelationalConfiguration.Scott` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/RelationalConfiguration/Scott.lean) · 70 public theorems · 8 definitions · 1,028 lines

This module develops the Scott analysis and invariant descriptive set theory of relational configurations `TauCeti.RelationalConfiguration L V`:

1. **Coded Scott ranks, canonical Scott sentences, and Borel individual orbits.** Each configuration `c` carries its internal stabilization ordinal `selfStabilizationOrdinal c` and internal Scott rank `internalScottRank c` decoded via `c.toStructure`. Both are invariant under `isoSetoid L V`, satisfy `1 ≤ internalScottRank c` and `selfStabilizationOrdinal c ≤ internalScottRank c ≤ selfStabilizationOrdinal c + 1` (with strict inequality on finite carriers), lie below `ω₁` on countable carriers, and isolate isomorphism at depth `internalScottRank c + ω`. In countable relational vocabularies on countable carriers, `scottSentence c : L.Sentenceω` cuts out `{d | isoSetoid L V c d}` — equivalently the orbit `MulAction.orbit (Equiv.Perm V) c` — as an `L_{ω₁ω}` model class, making every individual orbit Borel and standard Borel. On finite carriers `scottSentence c` characterizes `c` across all cardinalities, and in finite relational vocabularies `characteristicSentence c` does so in first-order logic.
2. **Generic ergodicity and comeagre-orbit dichotomy on invariant subspaces.** On an isomorphism-invariant subset `K` of configurations over a countable carrier `V` with a dense `Equiv.Perm.finitary V`-orbit, the restricted finitary action is topologically transitive, forcing every invariant Baire-measurable subset of `K` (and hence every isomorphism trace in `K` for countable vocabularies) to be meagre or comeagre in `K`. When `K` is closed and nonempty, at most one isomorphism class has comeagre trace in `K`; if every isomorphism trace in `K` is meagre, neither `(isoSetoid L V).comap Subtype.val` nor `isoSetoid L V` is smooth.
3. **Smoothness vs. non-smoothness dichotomy via `E₀`.** `isoSetoid L V` is smooth on finite carriers and whenever the (global or restricted) quotient is countable, witnessed on `[Nontrivial]` carriers by `isoSetoid Language.empty ℕ` and `isoSetoid Language.graph (Fin 2)`. Conversely, the continuous looped-ray family `eZeroGraphCode` on `Finset ℕ × ℕ`, transported to `ℕ` along a bijection, continuously reduces `TauCeti.eZero` (`E₀`) to `isoSetoid Language.graph ℕ`, proving non-smoothness and failure of countable quotient separation for countable graphs.

**Main definitions**

- `PaperLib.RelationalConfiguration.orbitRank`, `PaperLib.RelationalConfiguration.selfStabilizationOrdinal`, and `PaperLib.RelationalConfiguration.internalScottRank`: coded tuple orbit rank, internal stabilization ordinal, and internal Scott rank of a relational configuration.
- `PaperLib.RelationalConfiguration.scottSentenceAt`, `PaperLib.RelationalConfiguration.scottSentence`, and `PaperLib.RelationalConfiguration.characteristicSentence`: level-`α` and canonical coded Scott sentences in `L_{ω₁ω}` and first-order characteristic sentences on finite carriers.
- `PaperLib.RelationalConfiguration.eZeroGraphCode`: continuous looped-ray encoding of `E₀` into `RelationalConfiguration Language.graph (Finset ℕ × ℕ)`.

**Main results**

- `PaperLib.RelationalConfiguration.selfStabilizationOrdinal_eq_of_isoSetoid`, `PaperLib.RelationalConfiguration.internalScottRank_eq_of_isoSetoid`, and `PaperLib.RelationalConfiguration.bfEquivSetoid_internalScottRank_add_omega0_iff_isoSetoid`: isomorphism invariance and `ω`-step isolation of coded Scott ranks.
- `PaperLib.RelationalConfiguration.realize_scottSentence`, `PaperLib.RelationalConfiguration.modelsOf_scottSentence`, `PaperLib.RelationalConfiguration.modelsOf_scottSentence_eq_orbit`, `PaperLib.RelationalConfiguration.measurableSet_setOf_isoSetoid_left`, `PaperLib.RelationalConfiguration.measurableSet_orbit_perm`, and `PaperLib.RelationalConfiguration.standardBorelSpace_isoClass`: Scott's isomorphism theorem and Borelness and standard Borelness of individual isomorphism classes and orbits.
- `PaperLib.RelationalConfiguration.realize_scottSentence_of_finite`, `PaperLib.RelationalConfiguration.modelsOf_scottSentence_of_finite`, `PaperLib.RelationalConfiguration.modelsOf_scottSentence_eq_empty_of_finite_of_infinite`, and `PaperLib.RelationalConfiguration.modelsOf_characteristicSentence`: finite-carrier unconditional categoricity and first-order definability.
- `PaperLib.RelationalConfiguration.isMeagre_or_mem_residual_of_finitary_dense`, `PaperLib.RelationalConfiguration.isMeagre_or_mem_residual_isoClass_on`, `PaperLib.RelationalConfiguration.isoSetoid_of_mem_residual_on`, and `PaperLib.RelationalConfiguration.not_isSmooth_isoSetoid_of_forall_isMeagre_on`: generic ergodicity, comeagre-orbit uniqueness, and non-smoothness from meagre traces.
- `PaperLib.RelationalConfiguration.isSmooth_isoSetoid_of_finite`, `PaperLib.RelationalConfiguration.isSmooth_comap_isoSetoid_of_countable_quotient`, and `PaperLib.RelationalConfiguration.isSmooth_isoSetoid_of_countable_quotient`: smoothness on finite carriers and countable quotients.
- `PaperLib.RelationalConfiguration.continuous_eZeroGraphCode`, `PaperLib.RelationalConfiguration.eZero_iff_isoSetoid_eZeroGraphCode`, `PaperLib.RelationalConfiguration.borelReducible_eZero_isoSetoid_graph_nat`, `PaperLib.RelationalConfiguration.not_isSmooth_isoSetoid_graph_nat`, and `PaperLib.RelationalConfiguration.not_countablySeparated_quotient_isoSetoid_graph_nat`: continuous Borel reduction of `E₀` to countable graph isomorphism and non-smoothness.

**Literature-linked results**

- *theorem, close match* — Isomorphism invariance, countability (&lt; ω₁ on countable carriers), and back-and-forth stabilization of coded Scott ranks. (6 declarations; Scott 2014; Barwise 1975; Hodges 1993)
- *theorem, exact match* — Scott's isomorphism theorem on relational configuration spaces: every countable structure's isomorphism orbit is defined by an L_{ω₁ω} sentence and is therefore Borel and standard Borel (and first-order definable for finite structures over finite relational signatures). (12 declarations; Scott 2014; Kechris 1995; Gao 2008)
- *theorem, close match* — Baire-category topological 0-1 law (generic ergodicity), uniqueness of a comeagre isomorphism class, and non-smoothness when every orbit trace in a nonempty closed invariant subspace with a dense finitary orbit is meagre. (6 declarations; Becker & Kechris 1996; Gao 2008; Hjorth 1999)
- *theorem, close match* — Smoothness of isomorphism on finite carriers and countable quotients, contrasted with continuous Borel reduction E₀ ≤_B ≅_graph(ℕ) proving non-smoothness and failure of countable quotient separation for countable graphs. (9 declarations; Harrington, Kechris & Louveau 1990; Gao 2008; Hjorth 1999)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Gao 2008](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*; [Hjorth 1999](https://doi.org/10.1090/surv/075), *Classification and Orbit Equivalence Relations*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Scott 2014](https://doi.org/10.1016/b978-0-7204-2233-7.50036-8), *LOGIC WITH DENUMERABLY LONG FORMULAS AND FINITE STRINGS OF QUANTIFIERS**The author is very much indebted to Carol Karp, E. G. K. Lopez-Escobar, and Czeslaw Ryll-Nardzewski for much stimulating correspondence and many interesting conversations on the topic of this paper.*; [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*; [Montalbán 2015](https://doi.org/10.1090/proc/12669), *A robuster Scott rank*; [Becker & Kechris 1996](https://doi.org/10.1017/cbo9780511735264), *The Descriptive Set Theory of Polish Group Actions*; [Harrington, Kechris & Louveau 1990](https://doi.org/10.1090/s0894-0347-1990-1057041-5), *A Glimm-Effros dichotomy for Borel equivalence relations*


### Scott Canonical Sentences, Barwise Fragments, and the Infinitary Morley Number

`PaperLib.ModelTheory.Encoding.ScottIsomorphismBarwiseFrag.ScottBarwiseMorley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Encoding/ScottIsomorphismBarwiseFrag/ScottBarwiseMorley.lean) · 115 public theorems · 21 definitions · 1,382 lines

Flags: 2 formalization caveats

This module unifies the model-theoretic, syntactic, and descriptive-set-theoretic foundations of countably infinitary logic $\mathcal{L}_{\omega_1\omega}$ over canonical shared carriers, proved under standard Lean axioms:

1. **Ordinal Back-and-Forth Levels and Carol Karp's Theorem**: `tupleBFEquiv`, `potentialIsomorphic`, `infinitaryEquivAt`, and `infinitaryEquiv` establish quantifier-rank preservation, general-signature Karp's theorem (`karpTheorem_infinitaryEquiv_iff_backForth`), coded-carrier Karp equivalence, and countable isomorphism characterization.
2. **Tuple Orbit Ranks, Stabilization, and Scott Rank**: `tupleOrbitRank`, `scottStabilizationOrdinal`, `scottRank`, `scottHeight`, `piScottRank`, and `sigmaScottRank` provide universe-polymorphic isomorphism invariance, successor–limit dichotomy, finite-structure bounds, rank-$1$ extension-pair equivalence, and countable-ordinal bounds `< ω₁` (`scottRank_countableStructure_isCountableOrd`), reusing `FirstOrder.Language.IsScottSentence` and bridging positive $\Sigma/\Pi$ classes to the Lévy hierarchy.
3. **Dana Scott's Canonical Sentence and Scott's Isomorphism Theorem**: `canonicalScottSentence` constructs a canonical $\mathcal{L}_{\omega_1\omega}$ Scott sentence over any countable language, proving `scottIsomorphismTheorem_canonicalSentence_char`, quantifier-rank and Lévy $\Pi/\Sigma$ bounds, and the DLO rank-$1$ / uncountable separation witness.
4. **Barwise Fragments, Model Existence, Compactness Boundary, and Infinitary Morley Bounds**: Compactness for finitary theories in $\mathcal{L}_{\omega_1\omega}$ contrasts with countable fragment non-compactness; consistency properties and formation-closed fragments yield model existence and omitting types; López–Escobar Borel definability and Morley's dichotomy hold on `L.StructureSpace ℕ`; and countable well-orderings and $\beth_\alpha$ are cofinal across $\alpha < \omega_1$.

**Main declarations**

- `ModelTheory.ScottKPTCooper.karpTheorem_infinitaryEquiv_iff_backForth`
- `ModelTheory.ScottKPTCooper.scottRank_countableStructure_isCountableOrd`
- `ModelTheory.ScottKPTCooper.canonicalScottSentence`
- `ModelTheory.ScottKPTCooper.scottIsomorphismTheorem_canonicalSentence_char`
- `ModelTheory.ScottKPTCooper.theoryω_isCompact_of_finitary`
- `ModelTheory.ScottKPTCooper.countable_fragment_modelExistence`
- `ModelTheory.ScottKPTCooper.countable_fragment_omittingTypes`
- `ModelTheory.ScottKPTCooper.lopezEscobar_structureSpace_iff`
- `ModelTheory.ScottKPTCooper.morley_countableModelClasses_dichotomy`
- `ModelTheory.ScottKPTCooper.beth_lt_omega_one_cofinal`

**Literature-linked results**

- *theorem, exact match* — Karp's theorem characterizing L_{∞,ω}-equivalence by potential isomorphism and L_{ω₁,ω}-equivalence on countable structures by isomorphism. (3 declarations; Karp 1965; Karp 1964; Barwise 1975)
- *theorem, exact match* — Scott's isomorphism theorem via canonical L_{ω₁,ω} sentences, countable ordinal bounds on Scott rank, and Barwise's model-existence and omitting-types theorems on countable fragments. (5 declarations; Scott 1965; Keisler 1971; Barwise 1975)
- *theorem, exact match* — The López-Escobar invariant Borel definability theorem on Polish spaces of countable structures and Morley's theorem on the number of countable models of an L_{ω₁,ω} sentence. (5 declarations; López–Escobar 1965; Vaught 1974; Kechris 1995; Morley 1970)

**Sources**: [Karp 1965](https://zbmath.org/?q=an:0253.02052), *Finite-quantifier equivalence*; [Scott 1965](https://zbmath.org/?q=an:0166.26003), *Logic with denumerably long formulas and finite strings of quantifiers*; [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Karp 1964](https://doi.org/10.1016/s0049-237x(08)x7021-1), *Languages with Expressions of Infinite Length*; [López–Escobar 1965](https://doi.org/10.4064/fm-57-3-253-272), *An interpolation theorem for denumerably long formulas*; [Vaught 1974](https://doi.org/10.4064/fm-82-3-269-294), *Invariant sets in topology and logic*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Morley 1970](https://doi.org/10.1017/s0022481200092173), *The number of countable models*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


