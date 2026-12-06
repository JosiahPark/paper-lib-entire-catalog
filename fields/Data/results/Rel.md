# Rel

Area `PaperLib.Data.Rel` of DeepMind's PaperLib: 4 modules, 579 public theorems, 90 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FreydAllegoryRiguet` | 173 | Freyd Tabular Division Allegories, Schröder–Dedekind Calculus, and Riguet's Theorem |
| `RelationKleeneCoinduction` | 97 | Tarski Relation Algebras, Kleene Algebra with Tests, and Stream Coinduction |
| `SchroderDedekindResidual` | 188 | Tarski Relation Algebras, Schröder–Dedekind Residuals, and Riguet Partial Equivalences |
| `TarskiDedekindSchroder` | 121 | Tarski Relation Algebras, Dedekind's Modular Law, and Canonical Extensions |

### Freyd Tabular Division Allegories, Schröder–Dedekind Calculus, and Riguet's Theorem

`PaperLib.Data.Rel.FreydAllegoryRiguet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Rel/FreydAllegoryRiguet.lean) · 173 public theorems · 30 definitions · 1,487 lines

This module develops the calculus of heterogeneous binary relations `Rel α β := α → β → Prop` together with its abstract categorical axiomatization via Freyd–Scedrov tabular division allegories and Riguet's 1948 structure theorem for difunctional relations. All proofs use only standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Data.Rel.FreydAllegoryRiguet.relToSetRel`, `PaperLib.Data.Rel.FreydAllegoryRiguet.setRelToRel`, `PaperLib.Data.Rel.FreydAllegoryRiguet.relEquivSetRel`: order-preserving equivalence between curried relations `Rel α β` and pair-set relations `SetRel α β`.
- `PaperLib.Data.Rel.FreydAllegoryRiguet.relId`, `PaperLib.Data.Rel.FreydAllegoryRiguet.relComp`, `PaperLib.Data.Rel.FreydAllegoryRiguet.relConv`, `PaperLib.Data.Rel.FreydAllegoryRiguet.relGraph`, `PaperLib.Data.Rel.FreydAllegoryRiguet.relDom`, `PaperLib.Data.Rel.FreydAllegoryRiguet.relCod`: identity, diagrammatic composition, converse, function graph, domain, and codomain for `Rel`.
- `PaperLib.Data.Rel.FreydAllegoryRiguet.relLeftRes`, `PaperLib.Data.Rel.FreydAllegoryRiguet.relRightRes`: left and right relational residuals.
- `PaperLib.Data.Rel.FreydAllegoryRiguet.IsUnivalentRel`, `PaperLib.Data.Rel.FreydAllegoryRiguet.IsTotalRel`, `PaperLib.Data.Rel.FreydAllegoryRiguet.IsInjectiveRel`, `PaperLib.Data.Rel.FreydAllegoryRiguet.IsSurjectiveRel`, `PaperLib.Data.Rel.FreydAllegoryRiguet.IsMapRel`, `PaperLib.Data.Rel.FreydAllegoryRiguet.IsBijectiveMapRel`: functional relation predicates on `Rel`.
- `PaperLib.Data.Rel.FreydAllegoryRiguet.FreydAllegory`, `PaperLib.Data.Rel.FreydAllegoryRiguet.DivisionAllegory`, `PaperLib.Data.Rel.FreydAllegoryRiguet.TabularDivisionAllegory`, `PaperLib.Data.Rel.FreydAllegoryRiguet.relTabularDivisionAllegory`: Freyd–Scedrov allegories, division allegories, tabulations, and the canonical concrete model on `Type u` and `Rel`.
- `PaperLib.Data.Rel.FreydAllegoryRiguet.IsDifunctionalRel`, `PaperLib.Data.Rel.FreydAllegoryRiguet.leftKernelRel`, `PaperLib.Data.Rel.FreydAllegoryRiguet.rightKernelRel`, `PaperLib.Data.Rel.FreydAllegoryRiguet.leftKernelSetoid`, `PaperLib.Data.Rel.FreydAllegoryRiguet.rightKernelSetoid`: difunctional relations and their domain and codomain kernel equivalences.

**Main results**

- `PaperLib.Data.Rel.FreydAllegoryRiguet.schroder_cyclic_equiv`, `PaperLib.Data.Rel.FreydAllegoryRiguet.dedekindModularLaw_rel`, `PaperLib.Data.Rel.FreydAllegoryRiguet.dedekindModularLaw_rel_eq`: Schröder's cyclic equivalence and Dedekind's modular law for heterogeneous relations.
- `PaperLib.Data.Rel.FreydAllegoryRiguet.galoisConnection_relComp_relLeftRes`, `PaperLib.Data.Rel.FreydAllegoryRiguet.galoisConnection_relComp_relRightRes`: Galois connections for left and right relational residuals together with Schröder complement identities.
- `PaperLib.Data.Rel.FreydAllegoryRiguet.isMapRel_iff_exists_graph`, `PaperLib.Data.Rel.FreydAllegoryRiguet.isBijectiveMapRel_iff_exists_equiv`: characterizations of maps and bijective maps as graphs of functions and equivalences.
- `PaperLib.Data.Rel.FreydAllegoryRiguet.FreydAllegory.tabulation_unique_iso`: uniqueness of tabulations in any Freyd allegory up to unique allegory isomorphism.
- `PaperLib.Data.Rel.FreydAllegoryRiguet.riguet_difunctional_partialBijection_factor`, `PaperLib.Data.Rel.FreydAllegoryRiguet.isDifunctionalRel_iff_exists_univalent_factor`, `PaperLib.Data.Rel.FreydAllegoryRiguet.isDifunctionalRel_iff_exists_disjoint_rectangles`: Riguet's structure theorem for difunctional relations via partial quotient bijections, cospans of univalent relations, and disjoint rectangular block decompositions.

**Sources**: [Freyd & Scedrov 1990](https://doi.org/10.1016/s0924-6509(08)x7003-5), *Categories, Allegories*; [Riguet 1948](https://doi.org/10.24033/bsmf.1401), *Relations binaires, fermetures, correspondances de Galois*; [Tarski 1941](https://doi.org/10.2307/2268577), *On the calculus of relations*; [Givant 2017](https://doi.org/10.1007/978-3-319-65235-1), *Introduction to Relation Algebras*


### Tarski Relation Algebras, Kleene Algebra with Tests, and Stream Coinduction

`PaperLib.Data.Rel.RelationKleeneCoinduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Rel/RelationKleeneCoinduction.lean) · 97 public theorems · 17 definitions · 1,278 lines

This module develops three interconnected algebraic and coalgebraic calculi for binary relations, program verification, and infinite streams, proved completely under standard Lean axioms:

1. **Tarski relation algebra laws**: Extending `RelationAlgebra` and `FullRelAlgebra`, we prove the six-way Tarski--Schröder equivalence (`tarskiRelation_schroeder_equivs`), left and right Dedekind modular inequalities (`tarskiRelation_dedekind_left`, `tarskiRelation_dedekind_right`), the full Dedekind modular law (`tarskiRelation_dedekindSchroederLaw`), its specialization to binary relations `SetRel X X` (`setRel_dedekind_modular`), and a strictness witness on `Fin 2`.
2. **Kleene algebra star calculus and Kozen's Kleene algebra with tests (KAT)**: Over any `KleeneAlgebra`, we prove star unfolding, sliding (`kleeneStar_sliding`), denesting (`kleeneStar_denesting`), and the bisimulation transfer rule (`kleeneStar_bisim_rule`). We define Kozen's `KleeneAlgebraWithTests` typeclass, construct its canonical relational model on `FullRelAlgebra X` with tests `Set X` and reflexive-transitive closure star, encode partial correctness as `HoareTriple`, prove the Hoare rules (`hoareTriple_skip`, `hoareTriple_weaken`, `hoareTriple_seq`, `hoareTriple_cond`, `hoareTriple_while`), relate abstract KAT triples to relational partial correctness, and verify a concrete decrementing loop on `ℕ`.
3. **Rutten stream-coalgebra bisimulation coinduction and stream calculus**: On Mathlib's `Stream' α`, we define stream bisimulations (`IsStreamBisim`), prove coinductive extensionality (`streamBisim_coinduction_ext`) and characterization of greatest bisimilarity (`streamBisimilarity_eq_eq`), develop Rutten's stream derivative (`streamDerivative`) and convolution product (`streamConvolution`) satisfying the fundamental behavioral differential equation (`head_streamConvolution`, `streamDerivative_convolution`), prove up-to-context coinduction (`streamBisim_upToContext`) for congruence closure under equivalence, addition, scalar multiplication, and convolution, derive convolution ring laws and uniqueness of stream differential equations, and provide concrete geometric and Fibonacci stream witnesses.

**Main declarations**

- Tarski relation algebras: `tarskiRelation_schroeder_equivs`, `tarskiRelation_schroeder_left`, `tarskiRelation_schroeder_right`, `tarskiRelation_dedekind_left`, `tarskiRelation_dedekind_right`, `tarskiRelation_dedekindSchroederLaw`, `setRel_dedekind_modular`, `exists_fullRelAlgebra_fin2_dedekind_strict`.
- Kleene algebra and KAT: `kleeneStar_unfold_left`, `kleeneStar_unfold_right`, `kleeneStar_sliding`, `kleeneStar_denesting`, `kleeneStar_bisim_rule`, `KleeneAlgebraWithTests`, `fullRelKStar`, `fullRelTest`, `instKleeneAlgebraFullRelAlgebra`, `instKleeneAlgebraWithTestsFullRelAlgebra`, `HoareTriple`, `hoareTriple_iff_eq`, `hoareTriple_iff_le`, `hoareTriple_skip`, `hoareTriple_weaken`, `hoareTriple_seq`, `hoareTriple_cond`, `hoareTriple_while`, `fullRel_hoareTriple_iff`, `nat_even_dec2_loop_hoareTriple`.
- Stream coalgebras and calculus: `IsStreamBisim`, `streamBisim_coinduction_ext`, `streamBisimilarity`, `streamBisimilarity_eq_eq`, `streamBisim_upToEquiv`, `streamDerivative`, `streamZero`, `streamOne`, `streamAdd`, `streamSmul`, `streamConvolution`, `head_streamConvolution`, `streamDerivative_convolution`, `StreamContextClosure`, `streamBisim_upToContext`, `streamConvolution_assoc`, `streamConvolution_comm`, `streamConvolutionODE_unique`, `streamAffineODE_unique`, `geomStream`, `geomStream_unique`, `fibStream`, `fibStream_unique`.

**Sources**: [Tarski 1941](https://doi.org/10.2307/2268577), *On the calculus of relations*; [Givant 2017](https://doi.org/10.1007/978-3-319-65235-1), *Introduction to Relation Algebras*; [Kozen 1994](https://doi.org/10.1006/inco.1994.1037), *A Completeness Theorem for Kleene Algebras and the Algebra of Regular Events*; [Pous 2013](https://doi.org/10.1007/978-3-642-39634-2_15), *Kleene Algebra with Tests and Coq Tools for while Programs*; [Rutten 2008](https://doi.org/10.2168/lmcs-4(3:9)2008), *Rational streams coalgebraically*; [Bonchi, Petrişan, Pous & Rot 2014](https://doi.org/10.1145/2603088.2603149), *Coinduction up-to in a fibrational setting*; [Hansen, Kupke & Rutten 2017](https://doi.org/10.23638/lmcs-13(1:3)2017), *Stream Differential Equations: Specification Formats and Solution Methods*


### Tarski Relation Algebras, Schröder–Dedekind Residuals, and Riguet Partial Equivalences

`PaperLib.Data.Rel.SchroderDedekindResidual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Rel/SchroderDedekindResidual.lean) · 188 public theorems · 23 definitions · 1,386 lines

This module develops Tarski relation algebra theory on canonical `PaperLib.RelationAlgebra`, `RelationAlgebra.IsSimple`, and `FullRelAlgebra` (`PaperLib.Algebra.Universal.RelationAlgebra.Basic`), proving:

1. Minimal Schröder–Peirce axiomatization (`relationAlgebraOfSchroder`), three-way Peirce/Schröder equivalences, symmetric Dedekind modular laws, abstract residuals `tarskiLeftRes`/`tarskiRightRes` with Galois connections and currying, right-ideal & subidentity restriction laws, simplicity dichotomy, concrete model `relRelationAlgebra` and `relToFullRelOrderIso : Rel α α ≃o FullRelAlgebra α` with `[Nonempty α]` simplicity sharpness (`not_isSimple_fullRelAlgebra_empty`, `isSimple_bool`, `isSimple_fullRelAlgebra_fin2`), and bridges to `SetRel` and `twoBlockFin4SetRel`.
2. Heterogeneous `SetRel` Schröder–Dedekind laws (`setRel_schroder_left_iff`, `setRel_schroder_right_iff`, `rel_schroderEquivalences_dedekindModular`), left/right residuals, symmetric quotients, weakest liberal preconditions (`SetRel.core`), and Hoare triples (`rel_leftRightResidual_galoisDivision_simp`).
3. Functional/map classes and Riguet's difunctional theorem via explicit `PartialEquiv` quotient representations and finite witnesses (`rel_difunctionalRiguet_partialEquiv`). All proofs use only standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`relationAlgebraOfSchroder`, `relationAlgebraOfSchroder_ops`, `tarskiRel_peirce_iff`, `tarskiRel_schroder_le_iff`, `tarskiRel_top_mul_top`, `tarskiRel_dedekind_left`, `tarskiRel_dedekind_right`, `tarskiRel_dedekind_modular`, `tarskiRel_dedekind_modular_eq`, `tarskiLeftRes`, `tarskiLeftRes_def`, `tarskiRightRes`, `tarskiRightRes_def`, `tarskiRel_mul_le_iff_le_leftRes`, `tarskiRel_mul_le_iff_le_rightRes`, `tarskiRel_galoisConnection_leftRes`, `tarskiRel_galoisConnection_rightRes`, `tarskiLeftRes_one`, `tarskiRightRes_one`, `tarskiLeftRes_top`, `tarskiRightRes_top`, `tarskiLeftRes_bot_left`, `tarskiRightRes_bot_right`, `tarskiLeftRes_mul`, `tarskiRightRes_mul`, `tarskiLeftRes_rightRes_assoc`, `tarskiRel_star_leftRes`, `tarskiRel_star_rightRes`, `tarskiRel_le_mul_top`, `tarskiRel_le_top_mul`, `tarskiRel_mul_top_eq_bot_iff`, `tarskiRel_top_mul_eq_bot_iff`, `tarskiRel_rightIdeal_compl`, `tarskiRel_rightIdeal_inf_mul_top`, `tarskiRel_subid_mul_eq`, `tarskiRel_mul_subid_eq`, `tarskiRel_ideal_bot_or_top`, `tarskiRel_rightIdeal_mul_eq_bot_iff`, `relRelationAlgebra`, `relRelationAlgebra_ops` …

**Sources**: [Tarski 1941](https://doi.org/10.2307/2268577), *On the calculus of relations*; [Riguet 1948](https://doi.org/10.24033/bsmf.1401), *Relations binaires, fermetures, correspondances de Galois*; [Freyd & Scedrov 1990](https://doi.org/10.1016/s0924-6509(08)x7003-5), *Categories, Allegories*; [Hirsch & Hodkinson 2002](https://doi.org/10.1016/s0049-237x(02)x8001-x), *Relation Algebras by Games*; [Givant 2017](https://doi.org/10.1007/978-3-319-65235-1), *Introduction to Relation Algebras*


### Tarski Relation Algebras, Dedekind's Modular Law, and Canonical Extensions

`PaperLib.Data.Rel.TarskiDedekindSchroder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Rel/TarskiDedekindSchroder.lean) · 121 public theorems · 20 definitions · 1,432 lines

This module develops an explicit operation-parametrized calculus for Tarski's abstract relation algebras. Parametrizing `IsBooleanMonoidConv` and `IsTarskiRelationAlgebra` by explicit operations `(comp, conv, relId)` on a `BooleanAlgebra A` lets full set relations, atomic complex algebras, and Cayley group algebras coexist cleanly.

**Main declarations**

- `IsBooleanMonoidConv`, `IsTarskiRelationAlgebra`, `relDom`, `relCod`, `toRelationAlgebra`, `toRelAlg`: operation-parametrized Tarski relation algebra calculus and upstream bridges.
- `rel_dedekindModular_tfae`, `rel_dedekindModular_schroderCycle_iff`, `dualBool_not_tarskiRelationAlgebra`: Dedekind–Schröder–Tarski equivalences and 4-element witness.
- `setRel_isTarskiRelationAlgebra`, `fullRelAlgebra_isTarskiRelationAlgebra`: concrete full relation algebra on `SetRel α α` and bridge for `FullRelAlgebra α`.
- `IsUnivalentRel`, `IsTotalRel`, `IsInjectiveRel`, `IsSurjectiveRel`, `IsMappingRel`, `IsBijectiveRel`, `IsPreorderRel`, `IsEquivRel`, `IsDifunctionalRel`, `rel_functionalInjective_difunctional_char`, `setRel_fin2_separating_examples`: point-free and concrete `SetRel α α` relational predicate characterizations (including Riguet's rectangle rule).
- `atomicComplex_isTarskiRelationAlgebra`, `atomicComplex_relComp_sSup_left`, `atomicComplex_relComp_sSup_right`, `jonssonTarski_atomicRelAlg_canonicalExt`, `canonicalExtMap_bijective_complete`: Jónsson–Tarski complex algebra on `RelationAlgebra.ComplexAlgebra` (with full associativity and arbitrary join distributivity) and canonical extension.
- `cayleyGroupComp`, `cayleyGroupConv`, `cayleyGroupId`, `cayleyGroup_isTarskiRelationAlgebra`, `cayleyGroup_integral_and_simple`, `cayleyRep`, `cayleyGroup_proper_representation`, `cayleyGroup_perm_fin3_noncommutative`: Cayley's integral simple group relation algebra and proper representation.

**Sources**: [Tarski 1941](https://doi.org/10.2307/2268577), *On the calculus of relations*; [Riguet 1948](https://doi.org/10.24033/bsmf.1401), *Relations binaires, fermetures, correspondances de Galois*; [Hirsch & Hodkinson 2002](https://doi.org/10.1016/s0049-237x(02)x8001-x), *Relation Algebras by Games*; [Jónsson & Tarski 1951](https://doi.org/10.2307/2372123), *Boolean Algebras with Operators. Part I*; [Givant 2017](https://doi.org/10.1007/978-3-319-65235-1), *Introduction to Relation Algebras*; [Jónsson & Tarski 1952](https://doi.org/10.2307/2372074), *Boolean Algebras with Operators. Part II*


